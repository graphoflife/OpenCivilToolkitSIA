"""
opencivil/fundament/gemeinsam.py -- was die Nachweise eines Fundaments teilen.

VERANTWORTUNG:
Die Teile eines Nachweises (je Kombination, je Richtung, je Lage), seine
Grundlage :class:`Fundamentnachweis` -- auf :class:`Betonnachweis`, den auch
die Stützmauer nimmt (:mod:`opencivil.stuetzmauer.beton`) -- und die Stücke
der Herleitung, die mehrere Nachweise schreiben: Bewehrung, statische Höhe,
Breite, Biegewiderstand, Dehnung der Bewehrung, die Stelle eines Schnitts und
die Bodenplatte.

EINHEITEN:
SI-Basis; der Streifen je Meter.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, List, Optional, Sequence

from opencivil.core.berechnung import Ausfuehrung, Befundbezug, Eingaben
from opencivil.core.einheiten import KNM_PRO_M, M2, MM2, MM2_PRO_M, Groesse
from opencivil.core.nachweis import (
    NICHT_FUEHRBAR, OHNE_EINWIRKUNG, UNBESCHRAENKT, Fallausgang, Fallbefund, Teilnachweis,
    grade_je_fall,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.core.wert import Wert
from opencivil.fundament import schnitte
from opencivil.fundament.bauteil import Betonfundament, Fundamentbefund, Kombinationsart, Lastfall
from opencivil.fundament.geometrie import Querschnittsform, quer, richtungen
from opencivil.fundament.herleitung import kraft, meter, moment
from opencivil.nachweis.querkraft_ohne_buegel import (
    PLASTISCH, REFERENZ_DEHNUNG, REFERENZ_PLASTISCH, Widerstandspunkt, beiwert_k_g,
)
from opencivil.querschnitt.platte import Richtung
from opencivil.querschnitt.werkstoffgesetz import BLOCKANTEIL


#: Wo die Form nicht stimmt, rechnet kein Nachweis.
FORM_FEHLT = T("Die Form des Fundaments lässt sich nicht rechnen – siehe oben.")

REFERENZ_BIEGUNG = "SIA 262:2025, 4.2.1.5, Figur 12"
REFERENZ_PLATTE = "SIA 262:2025, 4.3.6.2.7, Figur 24c"


@dataclass(frozen=True)
class Teil:
    """Ein Teil eines Nachweises: eine Kombination, eine Richtung oder beides, eine Lage."""

    name: str
    kennung: str
    fall: Optional[str] = None
    richtung: Optional[Richtung] = None
    oben: bool = False


def richtungsname(f: Betonfundament, r: Richtung) -> str:
    """Wie eine Richtung im Urteil heisst -- beim Streifen quer und längs."""
    if f.streifen:
        return T("quer") if r is Richtung.X else T("längs")
    return r.beschriftung


def je_kombination(f: Betonfundament, art: Kombinationsart) -> List[Teil]:
    return [Teil(k.name, k.kennung, fall=k.name) for k in f.kombinationen if k.art is art]


def je_kombination_und_richtung(f: Betonfundament) -> List[Teil]:
    if f.streifen:
        return [Teil(k.name, k.kennung, fall=k.name, richtung=Richtung.X)
                for k in f.kombinationen if k.tragsicherheit]
    return [Teil(verbunden((k.name, r.value), " – "), f"{k.kennung}_{r.value}",
                 fall=k.name, richtung=r)
            for k in f.kombinationen if k.tragsicherheit for r in (Richtung.X, Richtung.Y)]


def je_richtung(f: Betonfundament) -> List[Teil]:
    return [Teil(richtungsname(f, r), r.value, richtung=r) for r in richtungen(f.streifen)]


def je_lage(f: Betonfundament) -> List[Teil]:
    """Die unteren Lagen je Richtung, dazu die obere, wo es eine gibt."""
    teile = [Teil(T("unten, {richtung}", richtung=richtungsname(f, r)), f"unten_{r.value}",
                  richtung=r) for r in (Richtung.X, Richtung.Y)]
    if f.oben:
        teile.append(Teil(T("oben"), "oben", oben=True))
    return teile


class Betonnachweis(Teilnachweis):
    """
    Ein Nachweis an einem Bauteil, das seine Rechnung in einer Prozedur führt
    (``bauteil.rechnung``): Teile, Erfüllungsgrade, Eingänge -- alle Vorgaben,
    die Kennwerte und der Befund der Prozedur --, Titel und Abschnitt.
    """

    FELD: str = ""
    MIT_K_G = False
    """Ob vor den Teilen k_g steht, der Beiwert des Grösstkorns: für Querkraft und Durchstanzen."""

    def __init__(self, bauteil: Any, teile: Sequence[Any]) -> None:
        self.bauteil = bauteil
        self.teile = list(teile)
        basis = f"{bauteil.id}.nachweis.{self.FELD}"
        self.d_ausnutzung = grade_je_fall(basis, self.teile, self.ART,
                                          T("Erfüllungsgrad {thema}", thema=self.THEMA))
        super().__init__(basis, ausgaben=list(self.d_ausnutzung.values()),
                         bezuege=bauteil.bezuege(),
                         befunde=[Befundbezug("bauteil", bauteil.rechnung.id)],
                         titel=verbunden((self.THEMA, bauteil.name), " – "),
                         abschnitt=bauteil.abschnitt)

    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        b = e.befund("bauteil")
        p.titel(self.THEMA)
        if not b.bereit:
            return self.je_teil(p, self.teile, lambda teil: Fallausgang(
                ausgang=NICHT_FUEHRBAR, begruendung=FORM_FEHLT))
        vorweg = self.vorweg(e, p, b)

        def ein_teil(teil: Any) -> Optional[Fallausgang]:
            p.titel(verbunden((self.THEMA, teil.name), " – "), ebene=3)
            w = Zwischenwerte(f"{self.id}.{teil.kennung}")
            erg = self.ein_teil(e, p, w, b, teil, vorweg)
            if erg is not None:
                erg.schluss(p, self.grad_des_teils(teil))
            return erg

        return self.je_teil(p, self.teile, ein_teil, befund=Fallbefund())

    def vorweg(self, e: Eingaben, p: Protokoll, b: Any) -> Any:
        """Was vor den Teilen für alle gilt -- etwa k_g."""
        return beiwert_k_g(p, self.id, e["D_max"], e["f_ck"]) if self.MIT_K_G else None

    def frage_des_teils(self, teil: Any) -> str:
        """Eine Frage: die Zusammenfassung zeigt nur den Teil, der entscheidet. Gerechnet wird jeder."""
        return ""

    def ein_teil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Any, teil: Any,
                 vorweg: Any) -> Optional[Fallausgang]:
        """
        Ein Teil, mit seiner Herleitung. ``None``: in diesem Befund stellt sich
        seine Frage nicht -- die obere Bewehrung, wo die Fuge nicht klafft --,
        und die Zusammenfassung zeigt keine Zeile; die Herleitung sagt warum.
        """
        raise NotImplementedError


class Fundamentnachweis(Betonnachweis):
    """Ein Nachweis eines Fundaments, je :class:`Teil`."""

    def frage_des_teils(self, teil: Teil) -> str:
        """
        Je Kombination eine Frage: die Zusammenfassung zeigt je Kombination
        die Richtung oder Lage, die entscheidet -- «Biegung, LK 1 – y» --,
        ohne Kombination nur eine Zeile. Gerechnet wird jede.
        """
        return teil.fall or ""


def fall_des_teils(b: Fundamentbefund, teil: Teil) -> Lastfall:
    return b.fall(teil.fall)


#: Wo die Stütze nicht auf das Fundament drückt.
STUETZE_ZIEHT = T("Die Stütze drückt nicht auf das Fundament: Den Beton rechnet dieser Nachweis "
                  "nur unter Druck.")

#: Wo die Lasten der Stütze allein ausserhalb der Sohle angreifen.
AUSSERHALB = T("Die Resultierende der Stützenlasten liegt nicht innerhalb der Sohle: Die Pressung "
               "unter dem Beton lässt sich so nicht bestimmen.")


#: Wo der Spannungsblock den Querschnitt sprengt.
UEBERBEWEHRT = T("Der Querschnitt ist überbewehrt: Der Beton kann die Zugkraft der Bewehrung nicht "
                 "aufnehmen.")


def ohne_druck(fall: Lastfall) -> Optional[Fallausgang]:
    """
    Was ein Nachweis im Beton sagt, wo die Pressung aus den Lasten der
    Stütze fehlt: ohne Last keinen Nachweis, unter Zug keinen, den dieser
    Kern rechnet, und keinen, wo die Resultierende ausserhalb der Sohle
    liegt. ``None``, wo es eine Pressung gibt.
    """
    if fall.beton is not None:
        return None
    if fall.N == 0.0 and fall.M_x == 0.0 and fall.M_y == 0.0:
        return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
    if fall.N <= 0.0:
        return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=STUETZE_ZIEHT)
    return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=AUSSERHALB)


def bewehrung_je_meter(p: Protokoll, w: Zwischenwerte, e: Eingaben, phi: str, s: str,
                        name: str, symbol: str) -> Wert:
    """``a_s = π·Ø²/(4·s)`` je Meter, mit ihrer Zeile."""
    durchmesser, teilung = e[phi], e[s]
    a_s = w.wert(name, symbol, Groesse.aus_si(
        math.pi * durchmesser.groesse.si ** 2 / 4.0 / teilung.groesse.si, MM2_PRO_M), 0)
    p.formel(a_s, r"\frac{\pi \cdot @phi^{2}}{4 \cdot @s}", {"phi": durchmesser, "s": teilung},
             titel=T("Bewehrung je Meter"), name="Bewehrung je Meter")
    return a_s


def a_s_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, r: Richtung) -> Wert:
    k = r.value
    return bewehrung_je_meter(p, w, e, f"phi_{k}", f"s_{k}", f"a_s{k}", f"a_{{s{k}}}")


def hoehe_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, h_s: float) -> Wert:
    """Die Höhe am Schnitt: h, wo sie volle Höhe hat, sonst ihr Wert auf der Schräge."""
    if abs(h_s - e.g("h").si) <= 1e-12:
        return e["h"]
    wert = meter(w, "h_s", "h_s", h_s)
    p.wert(wert, titel=T("Höhe am Schnitt, auf der Schräge"))
    return wert


def d_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund, r: Richtung,
       h: Wert) -> Wert:
    """Die statische Höhe der unteren Lage ``r`` bei der Höhe ``h``, mit ihrer Zeile."""
    k = r.value
    bew = b.bewehrung
    d = w.laenge(f"d_{k}", "d" if b.geometrie.streifen else f"d_{k}", bew.d(r, h.groesse.si),
                 stellen=0)
    if bew.zuunterst is r:
        p.formel(d, r"@h - @c_u - \frac{@phi}{2}", {"h": h, "c_u": e["c_u"], "phi": e[f"phi_{k}"]},
                 titel=T("Statische Höhe, die Lage zuunterst"), name="Statische Höhe")
    else:
        p.formel(d, r"@h - @c_u - @phi_u - \frac{@phi}{2}",
                 {"h": h, "c_u": e["c_u"], "phi_u": e[f"phi_{quer(r).value}"],
                  "phi": e[f"phi_{k}"]},
                 titel=T("Statische Höhe, die Lage über der anderen"), name="Statische Höhe")
    return d


def sohlbreite(e: Eingaben, b: Fundamentbefund, r: Richtung) -> Optional[Wert]:
    """Die Breite der Sohle quer zum Schnitt -- beim Streifen keine: er rechnet je Meter."""
    if b.geometrie.streifen:
        return None
    return e["B_y"] if r is Richtung.X else e["B_x"]


def biegewiderstand_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben,
                               form: Querschnittsform, wid: Optional[schnitte.Biegewiderstand],
                               a_s: Wert, d: Wert, breite: Optional[Wert], *,
                               oben: bool = False) -> Optional[Wert]:
    """
    Der Biegewiderstand ``wid`` im Spannungsblock (Figur 12) des
    Querschnitts ``form`` mit seinen Zeilen: F_s, die Tiefe des Blocks, x, z
    und M_Rd. ``breite`` ist die der Sohle -- ``None`` beim Streifen und an
    der Mauer, je Meter. ``None``, wo der Block den Querschnitt sprengt.
    """
    streifen = breite is None
    if streifen:
        A_s = a_s
    else:
        A_s = w.wert("A_s", "A_s", Groesse.aus_si(a_s.groesse.si * breite.groesse.si, MM2), 0)
        p.formel(A_s, r"@a_s \cdot @B", {"a_s": a_s, "B": breite},
                 titel=T("Bewehrung über die ganze Breite der Sohle"), name="Bewehrung über die Breite")
    F_s = kraft(w, "F_s", "F_s", A_s.groesse.si * e.g("f_yd").si, streifen)
    p.formel(F_s, r"@A_s \cdot @f_yd", {"A_s": A_s, "f_yd": e["f_yd"]},
             titel=T("Zugkraft der fliessenden Bewehrung"), name="Zugkraft der Bewehrung")
    if wid is None:
        p.hinweis(UEBERBEWEHRT)
        return None
    rechteck = form.rechteck is not None
    a = w.laenge("a", "a", wid.a)
    if rechteck and breite is not None:
        p.formel(a, r"\frac{@F_s}{@B \cdot @f_cd}", {"F_s": F_s, "B": breite, "f_cd": e["f_cd"]},
                 titel=T("Tiefe des Spannungsblocks"), referenz=REFERENZ_BIEGUNG,
                 name="Tiefe des Spannungsblocks")
    elif rechteck:
        p.formel(a, r"\frac{@F_s}{@f_cd}", {"F_s": F_s, "f_cd": e["f_cd"]},
                 titel=T("Tiefe des Spannungsblocks, je Meter"), referenz=REFERENZ_BIEGUNG,
                 name="Tiefe des Spannungsblocks")
    else:
        A_c = w.wert("A_c", "A_c", Groesse.aus_si(wid.A_c, M2), 4)
        p.formel(A_c, r"\frac{@F_s}{@f_cd}", {"F_s": F_s, "f_cd": e["f_cd"]},
                 titel=T("Gedrückte Fläche"), referenz=REFERENZ_BIEGUNG, name="Gedrückte Fläche")
        p.wert(a, titel=(T("Tiefe des Spannungsblocks: so tief, dass die Breite des Querschnitts "
                           "unten die gedrückte Fläche deckt") if oben else
                         T("Tiefe des Spannungsblocks: so tief, dass die Breite des Querschnitts "
                           "oben die gedrückte Fläche deckt")), referenz=REFERENZ_BIEGUNG)
    x = w.laenge("x", "x", wid.x)
    p.formel(x, rf"\frac{{@a}}{{{BLOCKANTEIL}}}", {"a": a}, titel=T("Druckzonenhöhe"),
             referenz=REFERENZ_BIEGUNG, name="Druckzonenhöhe aus dem Spannungsblock")
    z = w.laenge("z", "z", wid.z)
    if rechteck:
        p.formel(z, r"@d - \frac{@a}{2}", {"d": d, "a": a}, titel=T("Innerer Hebelarm"),
                 name="Innerer Hebelarm")
    else:
        tiefe = w.laenge("t_c", "t_c", wid.tiefe)
        p.wert(tiefe, titel=T("Schwerpunkt des Blocks unter dem gedrückten Rand"))
        p.formel(z, r"@d - @t", {"d": d, "t": tiefe}, titel=T("Innerer Hebelarm"),
                 name="Innerer Hebelarm")
    M_Rd = moment(w, "M_Rd", "M_{Rd}", wid.M_Rd, streifen)
    p.formel(M_Rd, r"@F_s \cdot @z", {"F_s": F_s, "z": z}, titel=T("Biegewiderstand"),
             referenz=REFERENZ_BIEGUNG, name="Biegewiderstand")
    return M_Rd


def dehnung_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, punkt: Widerstandspunkt, *,
                      M: float, m_Rd: float, streifen: bool) -> Wert:
    """
    ε_v der Querkraft ohne Bügel aus dem Moment ``M`` am Schnitt (39),
    plastisch (41) -- ``M`` und ``m_Rd`` je Meter.
    """
    eps = w.dehnung("eps_v", r"\varepsilon_v", punkt.eps_v)
    if punkt.plastisch:
        p.formel(eps, rf"{PLASTISCH} \cdot \frac{{@f_yd}}{{@E_s}}",
                 {"f_yd": e["f_yd"], "E_s": e["E_s"]},
                 titel=T("Dehnung der Bewehrung: das Moment übersteigt den Biegewiderstand"),
                 referenz=REFERENZ_PLASTISCH, name="Dehnung der Bewehrung, plastisch")
        return eps
    m = w.wert("m_Ed", "m_{Ed}", Groesse.aus_si(M, KNM_PRO_M), 1)
    widerstand = w.wert("m_Rd", "m_{Rd}", Groesse.aus_si(m_Rd, KNM_PRO_M), 1)
    if streifen:
        p.wert(m, titel=T("Moment am Schnitt"))
    else:
        p.wert(m, titel=T("Moment am Schnitt, je Meter Breite"))
    p.wert(widerstand, titel=T("Biegewiderstand am Schnitt, je Meter Breite"),
           referenz=REFERENZ_BIEGUNG)
    p.formel(eps, r"\frac{@f_yd}{@E_s} \cdot \frac{@m}{@m_Rd}",
             {"f_yd": e["f_yd"], "E_s": e["E_s"], "m": m, "m_Rd": widerstand},
             titel=T("Dehnung der Bewehrung"), referenz=REFERENZ_DEHNUNG,
             name="Dehnung der Bewehrung")
    return eps


def stelle_schreiben(p: Protokoll, w: Zwischenwerte, r: Richtung, s: float, seite: int,
                      anschnitt: bool) -> None:
    """Wo der Schnitt liegt: Abstand von der Achse und Seite."""
    lage = meter(w, "s", "s", s)
    if anschnitt:
        titel = (T("Schnitt am Anschnitt, auf der Seite +{r}", r=r.value) if seite > 0 else
                 T("Schnitt am Anschnitt, auf der Seite −{r}", r=r.value))
    else:
        titel = (T("Schnitt auf der Schräge, auf der Seite +{r}", r=r.value) if seite > 0 else
                 T("Schnitt auf der Schräge, auf der Seite −{r}", r=r.value))
    p.wert(lage, titel=titel)


def d_mittel_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund) -> Wert:
    """d_v bis zur Mitte beider unteren Lagen (4.3.6.2.1)."""
    bew = b.bewehrung
    d_v = w.laenge("d_v", "d_v", bew.d_mittel(b.geometrie.h), stellen=0)
    p.formel(d_v, r"@h - @c_u - \frac{3 \cdot @phi_u + @phi_o}{4}",
             {"h": e["h"], "c_u": e["c_u"], "phi_u": e[f"phi_{bew.zuunterst.value}"],
              "phi_o": e[f"phi_{quer(bew.zuunterst).value}"]},
             titel=T("Statische Höhe bis zur Mitte beider unteren Lagen"),
             referenz="SIA 262:2025, 4.3.6.2.1", name="Mittlere statische Höhe")
    return d_v


def d_der_platte(h_P: float, c_u: float, phi_P: float) -> float:
    """d der Bodenplatte bis zur Mitte ihrer beiden unteren Lagen, in m -- auch für die Zeichnung."""
    return h_P - c_u - phi_P


def d_platte_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben) -> Wert:
    """d der Platte bis zur Mitte ihrer beiden unteren Lagen."""
    d = w.laenge("d_P", "d_P", d_der_platte(e.g("h_P").si, e.g("c_u").si, e.g("phi_P").si),
                 stellen=0)
    p.formel(d, r"@h_P - @c_u - @phi_P", {"h_P": e["h_P"], "c_u": e["c_u"], "phi_P": e["phi_P"]},
             titel=T("Statische Höhe der Bodenplatte, bis zur Mitte ihrer unteren Lagen"),
             name="Statische Höhe der Bodenplatte")
    return d
