"""
opencivil/fundament/nachweise.py -- die Nachweise eines Fundaments aus Stahlbeton.

VERANTWORTUNG:
Je Frage ein Nachweis mit einem Erfüllungsgrad je Teil -- je Kombination,
je Richtung oder beides --, alle aus dem Befund der Prozedur
(:class:`~.bauteil.Fundamentbefund`). :func:`nachweise` gibt die, die für ein
Fundament gelten.

Am Baugrund (Ausmitte an der Sohle, :mod:`opencivil.geotechnik.ausmitte`):

- Kippen, je Kombination der Tragsicherheit, mit γ_G,inf nach Typ 1;
- Kern, je Kombination des Gebrauchs: die Fuge klafft nicht;
- Steifigkeit, je Richtung: nur ein steifes Fundament drückt eben.

Im Beton (SIA 262:2025), je Kombination der Tragsicherheit:

- Biegung je Richtung (:mod:`.schnitte`), dazu die obere Bewehrung, wo die
  Fuge klafft: sie trägt das Gewicht über dem abgehobenen Teil, mit
  γ_G,sup und gleichmässig verteilt (nach Vorgabe, nicht nachgeschlagen);
- Querkraft ohne Bügel je Richtung;
- Durchstanzen am Einzelfundament, ohne Durchstanzbewehrung, in einer
  Bodenplatte dazu der Schnitt in der Platte; am Streifen in einer
  Bodenplatte die Querkraft der Platte;
- örtliche Pressung unter der Stütze oder Wand.

Und je Richtung oder Lage, ohne Last: Druckzonenhöhe, sprödes Versagen,
Mindestbewehrung gegen Risse, Stababstand, Querbewehrung, Überdeckung und
Verankerung am Rand.

EINHEITEN:
SI-Basis; der Streifen je Meter.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, List, Optional, Sequence, Tuple

from opencivil.core.berechnung import Ausfuehrung, Befundbezug, Eingaben
from opencivil.core.einheiten import KN_PRO_M, KNM_PRO_M, M, M2, MM, MM2, MM2_PRO_M, Groesse
from opencivil.core.nachweis import (
    NICHT_FUEHRBAR, OHNE_EINWIRKUNG, UNBESCHRAENKT, VERFEHLT, Fallausgang, Fallbefund,
    NachweisUrteil, Teilnachweis, Vergleich, grade_je_fall,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.core.wert import Wert
from opencivil.durchstanzen.pruefung import beiwert_k_e, beiwert_k_r, kreisdurchmesser
from opencivil.durchstanzen.rotation import R_S
from opencivil.durchstanzen.schnitt import auswerten
from opencivil.durchstanzen.stelle import Naeherungsstufe
from opencivil.fundament import schnitte
from opencivil.fundament.bauteil import (
    Betonfundament, Fundamentbefund, Kombinationsart, Lastfaktor, Lastfall,
)
from opencivil.fundament.geometrie import Form, quer
from opencivil.fundament.herleitung import kraft, meter, moment, pressung, stuetze
from opencivil.fundament.pressung import REFERENZ_STEIFIGKEIT, STARR, momente, steifigkeit
from opencivil.geotechnik import ausmitte
from opencivil.nachweis import duktilitaet, konstruktive_regeln, oertliche_pressung, rissgroessen
from opencivil.nachweis import ueberdeckung, verankerung
from opencivil.nachweis.mindestbewehrung import (
    protokoll_zulaessige_stahlspannung, zulaessige_stahlspannung,
)
from opencivil.nachweis.querkraft_ohne_buegel import (
    PLASTISCH, REFERENZ_DEHNUNG, REFERENZ_PLASTISCH, beiwert_k_g, protokoll_ohne_buegel,
    tau_cd_wert,
)
from opencivil.nachweis.verankerung import Endausbildung
from opencivil.querschnitt.platte import Richtung
from opencivil.querschnitt.werkstoffgesetz import BLOCKANTEIL

#: Wo die Form nicht stimmt, rechnet kein Nachweis.
FORM_FEHLT = T("Die Form des Fundaments lässt sich nicht rechnen – siehe oben.")

REFERENZ_BIEGUNG = "SIA 262:2025, 4.2.1.5, Figur 12"
REFERENZ_SCHNITT_V = "SIA 262:2025, 4.3.3.2.1"
REFERENZ_DURCHSTANZEN = "SIA 262:2025, 4.3.6.3.1, (58)"
REFERENZ_K_R = "SIA 262:2025, 4.3.6.3.1, (59)"
REFERENZ_PSI = "SIA 262:2025, 4.3.6.4.1, (60)"
REFERENZ_K_E = "SIA 262:2025, 4.3.6.2.4, (57)"
REFERENZ_ABZUG = "SIA 262:2025, 4.3.6.2.6"
REFERENZ_SCHNITT_D = "SIA 262:2025, 4.3.6.2.2"
REFERENZ_PLATTE = "SIA 262:2025, 4.3.6.2.7, Figur 24c"
REFERENZ_SPROEDE = "SIA 262:2025, 4.3.1.2"
REFERENZ_ANKER = "SIA 262:2025, 5.5.3.7"


@dataclass(frozen=True)
class Teil:
    """Ein Teil eines Nachweises: eine Kombination, eine Richtung oder beides, eine Lage."""

    name: str
    kennung: str
    fall: Optional[str] = None
    richtung: Optional[Richtung] = None
    oben: bool = False


def _richtungen(f: Betonfundament) -> Sequence[Richtung]:
    return (Richtung.X,) if f.streifen else (Richtung.X, Richtung.Y)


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
    return [Teil(richtungsname(f, r), r.value, richtung=r) for r in _richtungen(f)]


def je_lage(f: Betonfundament) -> List[Teil]:
    """Die unteren Lagen je Richtung, dazu die obere, wo es eine gibt."""
    teile = [Teil(T("unten, {richtung}", richtung=richtungsname(f, r)), f"unten_{r.value}",
                  richtung=r) for r in (Richtung.X, Richtung.Y)]
    if f.oben:
        teile.append(Teil(T("oben"), "oben", oben=True))
    return teile


# ===========================================================================
# Was alle teilen
# ===========================================================================


class Fundamentnachweis(Teilnachweis):
    """
    Was die Nachweise des Fundaments gemeinsam haben: Teile, Erfüllungsgrade,
    Eingänge -- alle Vorgaben, die Kennwerte und der Befund der Prozedur --,
    Titel und Abschnitt.
    """

    FELD: str = ""

    def __init__(self, fundament: Betonfundament, teile: Sequence[Teil]) -> None:
        self.fundament = fundament
        self.teile = list(teile)
        basis = f"{fundament.id}.nachweis.{self.FELD}"
        self.d_ausnutzung = grade_je_fall(basis, self.teile, self.ART,
                                          T("Erfüllungsgrad {thema}", thema=self.THEMA))
        super().__init__(basis, ausgaben=list(self.d_ausnutzung.values()),
                         bezuege=fundament.bezuege(),
                         befunde=[Befundbezug("fundament", fundament.rechnung.id)],
                         titel=verbunden((self.THEMA, fundament.name), " – "),
                         abschnitt=fundament.abschnitt)

    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        b: Fundamentbefund = e.befund("fundament")
        p.titel(self.THEMA)
        if not b.bereit:
            return self.je_teil(p, self.teile, lambda teil: Fallausgang(
                ausgang=NICHT_FUEHRBAR, begruendung=FORM_FEHLT))
        vorweg = self.vorweg(e, p, b)

        def ein_teil(teil: Teil) -> Optional[Fallausgang]:
            p.titel(verbunden((self.THEMA, teil.name), " – "), ebene=3)
            w = Zwischenwerte(f"{self.id}.{teil.kennung}")
            erg = self.ein_teil(e, p, w, b, teil, vorweg)
            erg.schluss(p, self.grad_des_teils(teil))
            return erg

        return self.je_teil(p, self.teile, ein_teil, befund=Fallbefund())

    def vorweg(self, e: Eingaben, p: Protokoll, b: Fundamentbefund) -> Any:
        """Was vor den Teilen für alle gilt -- etwa k_g."""
        return None

    def urteil_des_teils(self, teil: Teil, erg: Fallausgang) -> NachweisUrteil:
        """
        Je Kombination und Richtung: die Richtung zum Namen des Nachweises,
        die Kombination als Fall -- «Biegung x – LK 1».
        """
        if teil.fall is None or teil.richtung is None or self.fundament.streifen:
            return super().urteil_des_teils(teil, erg)
        return self.urteil(self.grad_des_teils(teil), teil.fall, erg.ausgang, erg.begruendung,
                           langname=verbunden((self.langname, teil.richtung.value)))

    def ein_teil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Fundamentbefund,
                 teil: Teil, vorweg: Any) -> Fallausgang:
        raise NotImplementedError


def _fall(b: Fundamentbefund, teil: Teil) -> Lastfall:
    return b.fall(teil.fall)


#: Wo die Stütze nicht auf das Fundament drückt.
STUETZE_ZIEHT = T("Die Stütze drückt nicht auf das Fundament: Den Beton rechnet dieser Nachweis "
                  "nur unter Druck.")

#: Wo die Lasten der Stütze allein ausserhalb der Sohle angreifen.
AUSSERHALB = T("Die Resultierende der Stützenlasten liegt nicht innerhalb der Sohle: Die Pressung "
               "unter dem Beton lässt sich so nicht bestimmen.")


def _ohne_druck(fall: Lastfall) -> Optional[Fallausgang]:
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


def _bewehrung_je_meter(p: Protokoll, w: Zwischenwerte, e: Eingaben, phi: str, s: str,
                        name: str, symbol: str) -> Wert:
    """``a_s = π·Ø²/(4·s)`` je Meter, mit ihrer Zeile."""
    durchmesser, teilung = e[phi], e[s]
    a_s = w.wert(name, symbol, Groesse.aus_si(
        math.pi * durchmesser.groesse.si ** 2 / 4.0 / teilung.groesse.si, MM2_PRO_M), 0)
    p.formel(a_s, r"\frac{\pi \cdot @phi^{2}}{4 \cdot @s}", {"phi": durchmesser, "s": teilung},
             titel=T("Bewehrung je Meter"), name="Bewehrung je Meter")
    return a_s


def _a_s(p: Protokoll, w: Zwischenwerte, e: Eingaben, r: Richtung) -> Wert:
    k = r.value
    return _bewehrung_je_meter(p, w, e, f"phi_{k}", f"s_{k}", f"a_s{k}", f"a_{{s{k}}}")


def _hoehe(p: Protokoll, w: Zwischenwerte, e: Eingaben, h_s: float) -> Wert:
    """Die Höhe am Schnitt: h, wo sie volle Höhe hat, sonst ihr Wert auf der Schräge."""
    if abs(h_s - e.g("h").si) <= 1e-12:
        return e["h"]
    wert = meter(w, "h_s", "h_s", h_s)
    p.wert(wert, titel=T("Höhe am Schnitt, auf der Schräge"))
    return wert


def _d(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund, r: Richtung,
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


def _breite(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund,
            r: Richtung) -> Optional[Wert]:
    """Die Breite der Sohle quer zum Schnitt -- beim Streifen keine: er rechnet je Meter."""
    if b.geometrie.streifen:
        return None
    return e["B_y"] if r is Richtung.X else e["B_x"]


def _biegewiderstand_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund,
                               stelle: schnitte.Biegestelle, a_s: Wert, d: Wert,
                               breite: Optional[Wert], *, oben: bool = False) -> Optional[Wert]:
    """
    Der Biegewiderstand im Spannungsblock (Figur 12) mit seinen Zeilen:
    F_s, die Tiefe des Blocks, x, z und M_Rd. ``None``, wo der Block den
    Querschnitt sprengt.
    """
    streifen = b.geometrie.streifen
    wid = stelle.widerstand
    if breite is None:
        A_s = a_s
    else:
        A_s = w.wert("A_s", "A_s", Groesse.aus_si(a_s.groesse.si * breite.groesse.si, MM2), 0)
        p.formel(A_s, r"@a_s \cdot @B", {"a_s": a_s, "B": breite},
                 titel=T("Bewehrung über die ganze Breite der Sohle"), name="Bewehrung über die Breite")
    F_s = kraft(w, "F_s", "F_s", A_s.groesse.si * e.g("f_yd").si, streifen)
    p.formel(F_s, r"@A_s \cdot @f_yd", {"A_s": A_s, "f_yd": e["f_yd"]},
             titel=T("Zugkraft der fliessenden Bewehrung"), name="Zugkraft der Bewehrung")
    if wid is None:
        p.hinweis(T("Der Beton kann die Zugkraft der Bewehrung im Spannungsblock nicht "
                    "aufnehmen: Der Querschnitt ist überbewehrt."))
        return None
    rechteck = stelle.form.rechteck is not None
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
             referenz=REFERENZ_BIEGUNG, name="Druckzonenhöhe")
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


def _stelle_schreiben(p: Protokoll, w: Zwischenwerte, r: Richtung, s: float, seite: int,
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


# ===========================================================================
# Am Baugrund
# ===========================================================================


class Kippen(Fundamentnachweis):
    """
    Kippen als Grenzzustand Typ 1 (SIA 267:2013, 8.5.3.6): die Ausmitte an
    der Sohle höchstens die doppelte Kernweite -- mit dem Gewicht unter
    γ_G,inf nach Typ 1 (SIA 260:2013, Tabelle 1). Die Lasten der Stütze
    nimmt der Nachweis, wie die Kombination sie gibt.
    """

    THEMA = T("Kippen")
    LANGNAME = T("Kippen des Fundaments")
    ART = "KF"
    FELD = "kippen"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        s = _fall(b, teil).sohle[Lastfaktor.KIPPEN]
        return _ausmitte(p, w, e, b, s, ausmitte.kippen_schreiben,
                         T("Normalkraft an der Sohle, Gewicht mit γ_G,inf nach Typ 1"))


class Kern(Fundamentnachweis):
    """Im Gebrauch liegt die Resultierende im Kern (SIA 267:2013, 8.5.4.7): die Fuge klafft nicht."""

    THEMA = T("Resultierende im Kern")
    ART = "KW"
    FELD = "kern"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        s = _fall(b, teil).sohle[Lastfaktor.GEBRAUCH]
        return _ausmitte(p, w, e, b, s, ausmitte.kern_schreiben,
                         T("Normalkraft an der Sohle, im Gebrauch"))


def _ausmitte(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund, s, schreiben,
              titel: str) -> Fallausgang:
    """Die Ausmitte an der Sohle gegen ihre Grenze -- Kippen oder Kern."""
    streifen = b.geometrie.streifen
    N = kraft(w, "N_S", "N_S", s.N, streifen)
    p.wert(N, titel=titel)
    if s.N <= 0.0:
        return Fallausgang(ausgang=VERFEHLT,
                           begruendung=T("Ohne Druck an der Sohle hebt das Fundament ab."))
    M_x = moment(w, "M_xS", "M_S" if streifen else "M_{x,S}", s.M_x, streifen)
    p.wert(M_x, titel=T("Moment an der Sohle"))
    e_x = meter(w, "e_x", "e" if streifen else "e_x", s.M_x / s.N)
    p.formel(e_x, r"\frac{@M}{@N}", {"M": M_x, "N": N}, titel=T("Ausmitte"),
             name="Ausmitte an der Sohle")
    if streifen:
        v = schreiben(p, w, e_x=e_x, B_x=e["B_x"])
    else:
        M_y = moment(w, "M_yS", "M_{y,S}", s.M_y, streifen)
        p.wert(M_y, titel=T("Moment an der Sohle"))
        e_y = meter(w, "e_y", "e_y", s.M_y / s.N)
        p.formel(e_y, r"\frac{@M}{@N}", {"M": M_y, "N": N}, titel=T("Ausmitte"),
                 name="Ausmitte an der Sohle")
        v = schreiben(p, w, e_x=e_x, B_x=e["B_x"], e_y=e_y, B_y=e["B_y"])
    return Fallausgang(ausgang=v, begruendung=T("Ausmitte der Resultierenden an der Sohle."))


class Steifigkeit(Fundamentnachweis):
    """
    Ob das Fundament gegenüber dem Boden steif ist, je Richtung: K ≥ 0.1
    (Buch, Kap. 11.3). Nur dann gilt die ebene Pressung, mit der alles
    andere rechnet. Beim Anzug zählt die mittlere Dicke V_F/A (nach
    Vorgabe, nicht nachgeschlagen).
    """

    THEMA = T("Steifigkeit")
    LANGNAME = T("Steifigkeit gegenüber dem Boden")
    ART = "K"
    FELD = "steifigkeit"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        g = b.geometrie
        r = teil.richtung
        if g.form is Form.ANZUG:
            dicke = meter(w, "d_m", "d_m", b.V_F / g.A)
            p.wert(dicke, titel=T("Mittlere Dicke, Volumen durch Fläche der Sohle"))
        else:
            dicke = e["h"]
        laenge = e["B_x"] if r is Richtung.X else e["B_y"]
        K = w.zahl("K", "K", steifigkeit(E=e.g("E_cm").si, M_E=e.g("M_E").si,
                                         d=dicke.groesse.si, l=laenge.groesse.si), stellen=4)
        p.formel(K, r"\frac{1}{12} \cdot \frac{@E}{@M_E} \cdot \left(\frac{@d}{@l}\right)^{3}",
                 {"E": e["E_cm"], "M_E": e["M_E"], "d": dicke, "l": laenge},
                 titel=T("Relative Steifigkeit"), referenz=REFERENZ_STEIFIGKEIT,
                 name="Relative Steifigkeit")
        grenze = w.zahl("K_min", "K_{min}", STARR, stellen=1)
        p.wert(grenze, titel=T("Ab hier gilt das Fundament als starr"),
               referenz=REFERENZ_STEIFIGKEIT)
        v = Vergleich(grenze, K)
        v.bedingung(p, T("Steif genug für eine ebene Pressung"))
        return Fallausgang(ausgang=v, begruendung=T("Relative Steifigkeit des Fundaments."))


# ===========================================================================
# Biegung
# ===========================================================================


class Biegung(Fundamentnachweis):
    """
    Biegung am Anschnitt je Richtung, beim Anzug dazu auf der Schräge
    (:func:`.schnitte.biegung`): das Moment der Pressung jenseits des
    Schnitts gegen den Biegewiderstand der unteren Bewehrung.
    """

    THEMA = T("Biegung")
    ART = "M"
    FELD = "biegung"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        fall = _fall(b, teil)
        ohne = _ohne_druck(fall)
        if ohne is not None:
            return ohne
        g, bew, r = b.geometrie, b.bewehrung, teil.richtung
        stellen = schnitte.biegung(g, fall.beton, r, a_s=bew.a_s(r),
                                   d_von_h=lambda h_s: bew.d(r, h_s),
                                   f_yd=e.g("f_yd").si, f_cd=e.g("f_cd").si)
        stelle = schnitte.massgebend(stellen)
        if len(stellen) > 2:
            p.text(T("Geschnitten am Anschnitt und an {n} Stellen auf der Schräge, je auf beiden "
                     "Seiten; hier die massgebende.", n=len(stellen) // 2 - 1))
        _stelle_schreiben(p, w, r, stelle.s, stelle.seite, stelle.anschnitt)
        M_Ed = moment(w, "M_Ed", "M_{Ed}", stelle.M, g.streifen)
        p.wert(M_Ed, titel=T("Moment aus der Pressung jenseits des Schnitts"))
        if stelle.M <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
        h = _hoehe(p, w, e, stelle.h_s)
        d = _d(p, w, e, b, r, h)
        M_Rd = _biegewiderstand_schreiben(p, w, e, b, stelle, _a_s(p, w, e, r), d,
                                          _breite(p, w, e, b, r))
        if M_Rd is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=UEBERBEWEHRT)
        v = Vergleich(M_Ed, M_Rd)
        v.bedingung(p, T("Moment gegen Biegewiderstand"))
        return Fallausgang(ausgang=v, begruendung=(T("Am Anschnitt.") if stelle.anschnitt else
                                                   T("Auf der Schräge des Anzugs.")))


#: Wo der Spannungsblock den Querschnitt sprengt.
UEBERBEWEHRT = T("Der Querschnitt ist überbewehrt: Der Beton kann die Zugkraft der Bewehrung nicht "
                 "aufnehmen.")


class Druckzonenhoehe(Fundamentnachweis):
    """Die Druckzonenhöhe am Anschnitt je Richtung: x/d ≤ 0.35·435/f_yd (SIA 262:2025, 4.1.4.2.5)."""

    THEMA = T("Druckzonenhöhe")
    ART = "x/d"
    FELD = "druckzone"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        hindernis = duktilitaet.hindernis([self.fundament.stahl], e.g("f_ck").si)
        if hindernis:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=hindernis)
        g, bew, r = b.geometrie, b.bewehrung, teil.richtung
        s = g.anschnitt(r)
        breite = 1.0 if g.streifen else g.B(quer(r))
        d_si = bew.d(r, g.h)
        wid = schnitte.biegewiderstand(g.querschnitt(r, s), bew.a_s(r) * breite, e.g("f_yd").si,
                                       e.g("f_cd").si, d_si)
        d = _d(p, w, e, b, r, e["h"])
        if wid is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=UEBERBEWEHRT)
        x = w.laenge("x", "x", wid.x)
        p.wert(x, titel=T("Druckzonenhöhe am Anschnitt, aus dem Spannungsblock der Biegung"),
               referenz=REFERENZ_BIEGUNG)
        verhaeltnis = w.zahl("x_d", r"\frac{x}{d}", wid.x / d_si, stellen=3)
        p.formel(verhaeltnis, r"\frac{@x}{@d}", {"x": x, "d": d},
                 titel=T("Bezogene Druckzonenhöhe"), name="Bezogene Druckzonenhöhe")
        grenze = w.zahl("x_d_grenze", r"\left(\frac{x}{d}\right)_{max}",
                        duktilitaet.grenze(duktilitaet.BEIWERT, e.g("f_yd").si), stellen=3)
        p.formel(grenze, rf"{duktilitaet.BEIWERT} \cdot \frac{{435\,\mathrm{{N/mm^2}}}}{{@f_yd}}",
                 {"f_yd": e["f_yd"]}, titel=T("Grenze der Druckzonenhöhe"),
                 referenz=duktilitaet.REFERENZ, name="Grenze der Druckzonenhöhe")
        v = Vergleich(verhaeltnis, grenze)
        v.bedingung(p, T("Druckzonenhöhe gegen ihre Grenze"))
        return Fallausgang(ausgang=v, begruendung=T("Am Anschnitt."))


class ObereBewehrung(Fundamentnachweis):
    """
    Wo die Fuge klafft, hängt das Gewicht über dem abgehobenen Teil am
    Fundament: die obere Bewehrung trägt es als Kragarm vom Anschnitt, mit
    γ_G,sup, gleichmässig über die Sohle verteilt (nach Vorgabe, nicht
    nachgeschlagen). Die Fuge zählt mit dem Gewicht unter γ_G,inf, wo sie
    am weitesten klafft. Ohne obere Bewehrung ist der Nachweis nicht
    erfüllt.
    """

    THEMA = T("Obere Bewehrung")
    LANGNAME = T("Biegung oben")
    ART = "Mo"
    FELD = "oben"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        g, bew, r = b.geometrie, b.bewehrung, teil.richtung
        fall = _fall(b, teil)
        if fall.N < 0.0:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=STUETZE_ZIEHT)
        druck = fall.pressungen[Lastfaktor.INF]
        if druck is None and fall.sohle[Lastfaktor.INF].N <= 0.0:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Mit dem Gewicht unter γ_G,inf drückt das Fundament nicht auf den Boden: Es hebt "
                "ab."))
        if druck is None:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Mit dem Gewicht unter γ_G,inf liegt die Resultierende nicht innerhalb der Sohle: "
                "Wie weit die Fuge klafft, lässt sich so nicht bestimmen."))
        if not druck.klafft:
            return Fallausgang(ausgang=UNBESCHRAENKT,
                               begruendung=T("Die Fuge klafft nicht: Oben zieht nichts."))
        flaeche = schnitte.abgehoben(druck)
        s = g.anschnitt(r)
        seite, A, M_A = max(((seite, *schnitte.jenseits_flaeche(flaeche, r, s, seite))
                             for seite in (1, -1)), key=lambda t: t[2])
        if A <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT,
                               begruendung=T("Die Fuge klafft nur innerhalb des Anschnitts."))
        streifen = g.streifen
        _stelle_schreiben(p, w, r, s, seite, True)
        A_ab = w.wert("A_ab", "A_{ab}", Groesse.aus_si(A, M2), 3)
        p.wert(A_ab, titel=T("Abgehobene Fläche jenseits des Anschnitts, mit dem Gewicht unter "
                             "γ_G,inf"))
        g_m = pressung(w, "g_m", "g_m", b.G / g.A)
        G = kraft(w, "G", "G", b.G, streifen)
        p.formel(g_m, r"\frac{@G}{@A}" if not streifen else r"\frac{@G}{@B}",
                 {"G": G, "A": w.wert("A", "A", Groesse.aus_si(g.A, M2), 2)} if not streifen else
                 {"G": G, "B": e["B_x"]},
                 titel=T("Gewicht von Fundament und Auflast, gleichmässig über die Sohle"),
                 name="Gewicht je Fläche")
        hebel = meter(w, "a_ab", "a_{ab}", M_A / A)
        p.wert(hebel, titel=T("Abstand ihres Schwerpunkts vom Anschnitt"))
        gamma = e["gamma_G_sup"]
        M_Ed = moment(w, "M_Ed", "M_{Ed}", gamma.groesse.si * b.G / g.A * M_A, streifen)
        p.formel(M_Ed, r"@gamma \cdot @g_m \cdot @A \cdot @a", {"gamma": gamma, "g_m": g_m,
                                                               "A": A_ab, "a": hebel},
                 titel=T("Moment oben am Anschnitt"), name="Moment oben am Anschnitt")
        if not bew.oben:
            return Fallausgang(ausgang=VERFEHLT, begruendung=T(
                "Die Fuge klafft: Über dem abgehobenen Teil hängt das Gewicht am Fundament, und "
                "ohne obere Bewehrung trägt es nichts."))
        breite = 1.0 if streifen else g.B(quer(r))
        h_s = g.hoehe_im_schnitt(r, s)
        d_si = bew.d_oben(h_s)
        stelle = schnitte.Biegestelle(r, s, seite, True, M_A, h_s, d_si, g.querschnitt(r, s),
                                      breite, schnitte.biegewiderstand(
                                          g.querschnitt(r, s), bew.a_s_oben * breite,
                                          e.g("f_yd").si, e.g("f_cd").si, d_si, von_oben=False))
        d = w.laenge("d_o", "d_o", d_si, stellen=0)
        p.formel(d, r"@h - @c_o - @phi_o", {"h": e["h"], "c_o": e["c_o"], "phi_o": e["phi_o"]},
                 titel=T("Statische Höhe oben, bis zur Mitte beider Lagen"),
                 name="Statische Höhe oben")
        a_s = _bewehrung_je_meter(p, w, e, "phi_o", "s_o", "a_so", "a_{s,o}")
        M_Rd = _biegewiderstand_schreiben(p, w, e, b, stelle, a_s, d, _breite(p, w, e, b, r),
                                          oben=True)
        if M_Rd is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=UEBERBEWEHRT)
        v = Vergleich(M_Ed, M_Rd)
        v.bedingung(p, T("Moment gegen Biegewiderstand oben"))
        return Fallausgang(ausgang=v, begruendung=T("Am Anschnitt, wo die Fuge klafft."))


# ===========================================================================
# Querkraft
# ===========================================================================


class Querkraft(Fundamentnachweis):
    """
    Querkraft ohne Bügel je Richtung (SIA 262:2025, 4.3.3.2): der erste
    Schnitt d_v/2 vom Anschnitt, beim Anzug weitere bis zum Rand, je mit der
    Dehnung aus dem Moment am Schnitt (39).
    """

    THEMA = T("Querkraft")
    ART = "V"
    FELD = "querkraft"

    def vorweg(self, e, p, b) -> Wert:
        return beiwert_k_g(p, self.id, e["D_max"], e["f_ck"])

    def ein_teil(self, e, p, w, b, teil, k_g) -> Fallausgang:
        fall = _fall(b, teil)
        ohne = _ohne_druck(fall)
        if ohne is not None:
            return ohne
        g, bew, r = b.geometrie, b.bewehrung, teil.richtung
        stellen = schnitte.querkraft(g, fall.beton, r, a_s=bew.a_s(r),
                                     d_von_h=lambda h_s: bew.d(r, h_s), f_yd=e.g("f_yd").si,
                                     f_cd=e.g("f_cd").si, E_s=e.g("E_s").si,
                                     tau_cd=e.g("tau_cd").si, k_g=k_g.groesse.si)
        if not stellen:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T(
                "Der Schnitt d_v/2 vom Anschnitt liegt jenseits des Rands: keine Querkraft."))
        stelle = schnitte.massgebend(stellen)
        if len(stellen) > 2:
            p.text(T("Geschnitten d_v/2 vom Anschnitt und an {n} Stellen weiter aussen auf der "
                     "Schräge, je auf beiden Seiten; hier die massgebende.",
                     n=len(stellen) // 2 - 1))
        streifen = g.streifen
        lage = meter(w, "s", "s", stelle.s)
        p.wert(lage, titel=(T("Schnitt d_v/2 vom Anschnitt, auf der Seite +{r}", r=r.value)
                            if stelle.seite > 0 else
                            T("Schnitt d_v/2 vom Anschnitt, auf der Seite −{r}", r=r.value)),
               referenz=REFERENZ_SCHNITT_V)
        V_Ed = kraft(w, "V_Ed", "V_{Ed}", stelle.V, streifen)
        p.wert(V_Ed, titel=T("Querkraft aus der Pressung jenseits des Schnitts"))
        if stelle.V <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
        h = _hoehe(p, w, e, stelle.h_s)
        d = _d(p, w, e, b, r, h)
        if abs(stelle.d_v - stelle.d) > 1e-12:
            d_v = w.laenge("d_v", "d_v", stelle.d_v, stellen=0)
            p.wert(d_v, titel=T("Wirksame statische Höhe, über die Breite gemittelt: die "
                                "Oberseite fällt auch quer zum Schnitt"))
        else:
            d_v = d
        punkt = stelle.punkt
        if punkt.grund:
            p.hinweis(punkt.grund)
            return Fallausgang(ausgang=VERFEHLT, begruendung=punkt.grund)
        eps = self._dehnung(p, w, e, stelle, streifen)
        v_Rd = w.wert("v_Rd", "v_{Rd}", Groesse.aus_si(punkt.v_Rd, KN_PRO_M), 1)
        protokoll_ohne_buegel(p, w, v_Rd, k_d=punkt.k_d, eps_v=eps, d=d, d_v=d_v, k_g=k_g,
                              tau_cd=tau_cd_wert(w, e))
        if streifen:
            V_Rd = v_Rd
        else:
            V_Rd = kraft(w, "V_Rd", "V_{Rd}", stelle.V_Rd, False)
            p.formel(V_Rd, r"@v_Rd \cdot @B", {"v_Rd": v_Rd, "B": _breite(p, w, e, b, r)},
                     titel=T("Querkraftwiderstand über die ganze Breite"),
                     name="Querkraftwiderstand über die Breite")
        v = Vergleich(V_Ed, V_Rd)
        v.bedingung(p, T("Querkraft gegen Widerstand"))
        return Fallausgang(ausgang=v, begruendung=(T("d_v/2 vom Anschnitt.") if stelle.erster else
                                                   T("Auf der Schräge des Anzugs.")))

    @staticmethod
    def _dehnung(p: Protokoll, w: Zwischenwerte, e: Eingaben, stelle: schnitte.Querkraftstelle,
                 streifen: bool) -> Wert:
        """ε_v aus dem Moment am Schnitt (39), plastisch (41) -- mit den Momenten je Meter."""
        punkt = stelle.punkt
        eps = w.dehnung("eps_v", r"\varepsilon_v", punkt.eps_v)
        if punkt.plastisch:
            p.formel(eps, rf"{PLASTISCH} \cdot \frac{{@f_yd}}{{@E_s}}",
                     {"f_yd": e["f_yd"], "E_s": e["E_s"]},
                     titel=T("Dehnung der Bewehrung: das Moment übersteigt den Biegewiderstand"),
                     referenz=REFERENZ_PLASTISCH, name="Dehnung der Bewehrung, plastisch")
            return eps
        breite = stelle.breite
        m = w.wert("m_Ed", "m_{Ed}", Groesse.aus_si(stelle.M / breite, KNM_PRO_M), 1)
        m_Rd = w.wert("m_Rd", "m_{Rd}", Groesse.aus_si(stelle.m_Rd, KNM_PRO_M), 1)
        if streifen:
            p.wert(m, titel=T("Moment am Schnitt"))
        else:
            p.wert(m, titel=T("Moment am Schnitt, je Meter Breite"))
        p.wert(m_Rd, titel=T("Biegewiderstand am Schnitt, je Meter Breite"),
               referenz=REFERENZ_BIEGUNG)
        p.formel(eps, r"\frac{@f_yd}{@E_s} \cdot \frac{@m}{@m_Rd}",
                 {"f_yd": e["f_yd"], "E_s": e["E_s"], "m": m, "m_Rd": m_Rd},
                 titel=T("Dehnung der Bewehrung"), referenz=REFERENZ_DEHNUNG,
                 name="Dehnung der Bewehrung")
        return eps


# ===========================================================================
# Durchstanzen
# ===========================================================================


@dataclass(frozen=True)
class Durchstanzpunkt:
    """Ein Schnitt um die Stütze, gerechnet: was wirkt und was widersteht."""

    schnitt: schnitte.Rundschnitt
    abzug: float
    V_red: float
    e_u: float
    b: float
    k_e: float
    k_r: float
    V_Rd: float

    @property
    def grad(self) -> float:
        return math.inf if self.V_red <= 0.0 else self.V_Rd / self.V_red


class Durchstanzen(Fundamentnachweis):
    """
    Durchstanzen der Stütze durch das Einzelfundament, ohne
    Durchstanzbewehrung (SIA 262:2025, 4.3.6): der geschlossene Schnitt
    d_v/2 um die Stütze, beim Anzug dazu Schnitte weiter aussen. Die Pressung
    innerhalb des Schnitts zählt ab (4.3.6.2.6); e_u aus den Momenten der
    Stütze (57). ψ nach (60) mit r_s von der Achse bis zum Rand je Richtung
    und m_sd/m_Rd = 1, wie in Stufe 1 (nach Vorgabe, nicht nachgeschlagen).
    """

    THEMA = T("Durchstanzen")
    ART = "DS"
    FELD = "durchstanzen"

    def vorweg(self, e, p, b) -> Any:
        p.annahme(T("Angenommen, nicht nachgewiesen: Das Tragwerk ist gegen ein Versagen nach "
                    "dem Durchstanzen geschützt (4.3.6.1.3), und ψ bleibt unter 0.020 oder "
                    "braucht keine Durchstanzbewehrung (4.3.6.1.2)."))
        return beiwert_k_g(p, self.id, e["D_max"], e["f_ck"])

    def ein_teil(self, e, p, w, b, teil, k_g) -> Fallausgang:
        fall = _fall(b, teil)
        ohne = _ohne_druck(fall)
        if ohne is not None:
            return ohne
        psi, d_v = _psi_schreiben(p, w, e, b)
        punkte = self._punkte(e, b, fall, k_g.groesse.si, psi.groesse.si)
        punkt = min(punkte, key=lambda q: q.grad)
        if len(punkte) > 1:
            p.text(T("Geschnitten d_v/2 um die Stütze und an {n} Stellen weiter aussen auf der "
                     "Schräge, je mit der kleinsten Höhe auf dem Schnitt; hier der massgebende.",
                     n=len(punkte) - 1))
        return self._schreiben(p, w, e, b, fall, punkt, psi, k_g, d_v)

    def _punkte(self, e: Eingaben, b: Fundamentbefund, fall: Lastfall, k_g: float,
                psi: float) -> List[Durchstanzpunkt]:
        g, bew = b.geometrie, b.bewehrung
        tau_cd = e.g("tau_cd").si

        def d_v_bei(abstand: float) -> float:
            return bew.d_mittel(schnitte.kleinste_hoehe(g, abstand))

        erster = d_v_bei(0.0) / 2.0
        for _ in range(20):
            erster = d_v_bei(erster) / 2.0
        abstaende = (schnitte.abstaende_im_anzug(g, erster) if g.form is Form.ANZUG
                     else [erster])
        k = fall.kombination
        e_u = math.hypot(k.M_x.si, k.M_y.si) / fall.N if fall.N > 0.0 else 0.0
        punkte = []
        for abstand in abstaende:
            d_v = d_v_bei(abstand)
            if d_v <= 0.0:
                continue
            schnitt = schnitte.rundschnitt(g, abstand, d_v)
            abzug = fall.beton.ueber(schnitt.polygon)[0]
            b_kreis = kreisdurchmesser(schnitt.flaeche)
            k_e = beiwert_k_e(e_u, b_kreis)
            k_r = beiwert_k_r(psi, d_v, k_g)
            punkte.append(Durchstanzpunkt(schnitt, abzug, fall.N - abzug, e_u, b_kreis, k_e, k_r,
                                          k_r * tau_cd * d_v * k_e * schnitt.u))
        return punkte

    def _schreiben(self, p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund,
                   fall: Lastfall, q: Durchstanzpunkt, psi: Wert, k_g: Wert,
                   d_mittel: Wert) -> Fallausgang:
        k = fall.kombination
        abstand = meter(w, "a", "a", q.schnitt.abstand)
        p.wert(abstand, titel=T("Abstand des Schnitts vom Rand der Stütze"),
               referenz=REFERENZ_SCHNITT_D)
        if abs(q.schnitt.d_v - d_mittel.groesse.si) > 1e-12:
            d_v = w.laenge("d_v_a", "d_{v,a}", q.schnitt.d_v, stellen=0)
            p.wert(d_v, titel=T("Statische Höhe, die kleinste auf dem Schnitt"))
        else:
            d_v = d_mittel
        u = meter(w, "u", "u", q.schnitt.u)
        p.wert(u, titel=T("Umfang des Schnitts, so weit er in der Sohle liegt; an Seiten über "
                          "3·d_v zählen je 1.5·d_v von der Ecke"), referenz=REFERENZ_SCHNITT_D)
        A = w.wert("A_u", "A_u", Groesse.aus_si(q.schnitt.flaeche, M2), 3)
        p.wert(A, titel=T("Fläche innerhalb des Schnitts"))
        V_d = kraft(w, "V_d", "V_d", fall.N, False)
        p.wert(V_d, titel=T("Last der Stütze"))
        abzug = kraft(w, "V_p", r"\Delta V_d", q.abzug, False)
        p.wert(abzug, titel=T("Pressung innerhalb des Schnitts"), referenz=REFERENZ_ABZUG)
        V_red = kraft(w, "V_red", "V_{d,red}", q.V_red, False)
        p.formel(V_red, r"@V_d - @dV", {"V_d": V_d, "dV": abzug},
                 titel=T("Massgebende Querkraft"), referenz=REFERENZ_ABZUG,
                 name="Massgebende Querkraft beim Durchstanzen")
        if q.V_red <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
        k_e = _k_e_schreiben(p, w, k, V_d, A, q)
        k_r = w.zahl("k_r", "k_r", q.k_r, stellen=3)
        p.formel(k_r, r"\min\left[2;\ \frac{1}{0.45 + 0.18 \cdot @psi \cdot @d \cdot @k_g}\right]",
                 {"psi": psi, "d": d_v, "k_g": k_g}, empirisch={"d": MM},
                 titel=T("Beiwert der Rotation"), referenz=REFERENZ_K_R, name="Beiwert k_r")
        V_Rd = kraft(w, "V_Rd", "V_{Rd,c}", q.V_Rd, False)
        p.formel(V_Rd, r"@k_r \cdot @tau_cd \cdot @d_v \cdot @k_e \cdot @u",
                 {"k_r": k_r, "tau_cd": tau_cd_wert(w, e), "d_v": d_v, "k_e": k_e, "u": u},
                 titel=T("Durchstanzwiderstand ohne Durchstanzbewehrung"),
                 referenz=REFERENZ_DURCHSTANZEN, name="Durchstanzwiderstand")
        v = Vergleich(V_red, V_Rd)
        v.bedingung(p, T("Querkraft gegen Durchstanzwiderstand"))
        return Fallausgang(ausgang=v, begruendung=(
            T("Ohne Durchstanzbewehrung.") if v.erfuellt else
            T("Ohne Durchstanzbewehrung nicht erfüllt: Es bräuchte eine Durchstanzbewehrung "
              "oder ein dickeres Fundament.")))


def _d_mittel_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund) -> Wert:
    """d_v bis zur Mitte beider unteren Lagen (4.3.6.2.1)."""
    bew = b.bewehrung
    d_v = w.laenge("d_v", "d_v", bew.d_mittel(b.geometrie.h), stellen=0)
    p.formel(d_v, r"@h - @c_u - \frac{3 \cdot @phi_u + @phi_o}{4}",
             {"h": e["h"], "c_u": e["c_u"], "phi_u": e[f"phi_{bew.zuunterst.value}"],
              "phi_o": e[f"phi_{quer(bew.zuunterst).value}"]},
             titel=T("Statische Höhe bis zur Mitte beider unteren Lagen"),
             referenz="SIA 262:2025, 4.3.6.2.1", name="Mittlere statische Höhe")
    return d_v


def _psi_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben,
                   b: Fundamentbefund) -> Tuple[Wert, Wert]:
    """
    ψ je Richtung nach (60), r_s bis zum Rand, m_sd/m_Rd = 1; die grössere
    gilt. Zurück kommen ψ und d_v an der Stütze.
    """
    g = b.geometrie
    d = _d_mittel_schreiben(p, w, e, b)
    d_si = d.groesse.si
    faktor = Naeherungsstufe.EINS.faktor
    f_yd, E_s = e["f_yd"], e["E_s"]
    psis = []
    for r in (Richtung.X, Richtung.Y):
        k = r.value
        r_s = meter(w, f"r_s{k}", f"r_{{s{k}}}", g.B(r) / 2.0)
        p.formel(r_s, r"\frac{@B}{2}", {"B": e[f"B_{k}"]},
                 titel=T("Von der Achse bis zum Rand in {k}", k=k), name="Abstand bis zum Rand")
        psi = w.zahl(f"psi_{k}", rf"\psi_{k}", faktor * r_s.groesse.si / d_si * f_yd.groesse.si
                     / E_s.groesse.si, stellen=4)
        p.formel(psi, rf"{faktor} \cdot \frac{{@r_s}}{{@d}} \cdot \frac{{@f_yd}}{{@E_s}}",
                 {"r_s": r_s, "d": d, "f_yd": f_yd, "E_s": E_s},
                 titel=T("Rotation in {k}, mit m_sd/m_Rd = 1", k=k), referenz=REFERENZ_PSI,
                 name="Rotation des Fundaments")
        psis.append(psi)
    psi = w.zahl("psi", r"\psi", max(q.groesse.si for q in psis), stellen=4)
    p.formel(psi, r"\max\left[@psi_x;\ @psi_y\right]", {"psi_x": psis[0], "psi_y": psis[1]},
             titel=T("Massgebende Rotation: die grössere"), referenz="SIA 262:2025, 4.3.6.4.1",
             name="Massgebende Rotation")
    return psi, d


def _k_e_schreiben(p: Protokoll, w: Zwischenwerte, k, V_d: Wert, A: Wert,
                   q: Durchstanzpunkt) -> Wert:
    """k_e aus der Ausmitte der Stützenlast (57)."""
    if q.e_u == 0.0:
        k_e = w.zahl("k_e", "k_e", 1.0, stellen=3)
        p.wert(k_e, titel=T("Ohne Moment der Stütze keine Ausmitte"), referenz=REFERENZ_K_E)
        return k_e
    M_x = w.wert("M_x", "M_x", k.M_x, 1)
    M_y = w.wert("M_y", "M_y", k.M_y, 1)
    e_u = meter(w, "e_u", "e_u", q.e_u)
    p.formel(e_u, r"\frac{\sqrt{@M_x^{2} + @M_y^{2}}}{@V_d}", {"M_x": M_x, "M_y": M_y, "V_d": V_d},
             titel=T("Ausmitte der Stützenlast zum Schwerpunkt des Schnitts"),
             referenz=REFERENZ_K_E, name="Ausmitte der Stützenlast")
    b_kreis = meter(w, "b_u", "b", q.b)
    p.formel(b_kreis, r"\sqrt{\frac{4 \cdot @A}{\pi}}", {"A": A},
             titel=T("Durchmesser des Kreises gleicher Fläche"), referenz=REFERENZ_K_E,
             name="Durchmesser des flächengleichen Kreises")
    k_e = w.zahl("k_e", "k_e", q.k_e, stellen=3)
    p.formel(k_e, r"\frac{1}{1 + \frac{@e_u}{@b}}", {"e_u": e_u, "b": b_kreis},
             titel=T("Beiwert der Ausmitte"), referenz=REFERENZ_K_E, name="Beiwert k_e")
    return k_e


class DurchstanzenPlatte(Fundamentnachweis):
    """
    In einer Bodenplatte: der Schnitt in der Platte 0.5·d_v innerhalb der
    einspringenden Ecke (SIA 262:2025, Figur 24c). Die Last verteilt sich
    gleichmässig über die Einzugsfläche; durch den Schnitt geht, was
    ausserhalb liegt. ψ mit r_s = 0.22·√A_E und m_sd/m_Rd = 1 (nach Vorgabe,
    nicht nachgeschlagen).
    """

    THEMA = T("Durchstanzen der Bodenplatte")
    ART = "DSP"
    FELD = "durchstanzen_platte"

    def vorweg(self, e, p, b) -> Wert:
        return beiwert_k_g(p, self.id, e["D_max"], e["f_ck"])

    def ein_teil(self, e, p, w, b, teil, k_g) -> Fallausgang:
        fall = _fall(b, teil)
        ohne = _ohne_last(fall)
        if ohne is not None:
            return ohne
        g = b.geometrie
        d_P = _d_platte_schreiben(p, w, e)
        kandidat = schnitte.schnitt_in_der_platte(g, d_P.groesse.si)
        if kandidat is None:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Die Vertiefung ist so knapp um die Stütze, dass in der Platte kein Schnitt "
                "Platz hat."))
        auswertung = auswerten(kandidat, d_v=d_P.groesse.si, achse=(0.0, 0.0))
        A_E = e["A_E"]
        q = pressung(w, "q", "q", fall.N / A_E.groesse.si)
        V_d = kraft(w, "V_d", "V_d", fall.N, False)
        p.formel(q, r"\frac{@V_d}{@A_E}", {"V_d": V_d, "A_E": A_E},
                 titel=T("Pressung, gleichmässig über die Einzugsfläche"),
                 name="Pressung über die Einzugsfläche")
        A = w.wert("A_u", "A_u", Groesse.aus_si(auswertung.flaeche, M2), 3)
        p.wert(A, titel=T("Fläche innerhalb des Schnitts"), referenz=REFERENZ_PLATTE)
        aussen = max(0.0, A_E.groesse.si - auswertung.flaeche)
        V_red = kraft(w, "V_red", "V_{d,red}", fall.N / A_E.groesse.si * aussen, False)
        p.formel(V_red, r"@q \cdot \left(@A_E - @A\right)", {"q": q, "A_E": A_E, "A": A},
                 titel=T("Querkraft durch den Schnitt: die Pressung ausserhalb"),
                 name="Querkraft durch den Schnitt in der Platte")
        if aussen <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
        u = meter(w, "u", "u", auswertung.u)
        p.wert(u, titel=T("Umfang des Schnitts; an Seiten über 3·d_v zählen je 1.5·d_v von der "
                          "Ecke"), referenz=REFERENZ_PLATTE)
        r_s = meter(w, "r_s", "r_s", R_S * math.sqrt(A_E.groesse.si))
        p.formel(r_s, rf"{R_S} \cdot \sqrt{{@A_E}}", {"A_E": A_E},
                 titel=T("Abstand zum Momentennullpunkt, aus der Einzugsfläche"),
                 referenz="SIA 262:2025, 4.3.6.4.4", name="Abstand zum Momentennullpunkt")
        faktor = Naeherungsstufe.EINS.faktor
        f_yd, E_s = e["f_yd"], e["E_s"]
        psi = w.zahl("psi", r"\psi", faktor * r_s.groesse.si / d_P.groesse.si * f_yd.groesse.si
                     / E_s.groesse.si, stellen=4)
        p.formel(psi, rf"{faktor} \cdot \frac{{@r_s}}{{@d}} \cdot \frac{{@f_yd}}{{@E_s}}",
                 {"r_s": r_s, "d": d_P, "f_yd": f_yd, "E_s": E_s},
                 titel=T("Rotation der Platte, mit m_sd/m_Rd = 1"), referenz=REFERENZ_PSI,
                 name="Rotation der Platte")
        k_r = w.zahl("k_r", "k_r", beiwert_k_r(psi.groesse.si, d_P.groesse.si, k_g.groesse.si),
                     stellen=3)
        p.formel(k_r, r"\min\left[2;\ \frac{1}{0.45 + 0.18 \cdot @psi \cdot @d \cdot @k_g}\right]",
                 {"psi": psi, "d": d_P, "k_g": k_g}, empirisch={"d": MM},
                 titel=T("Beiwert der Rotation"), referenz=REFERENZ_K_R, name="Beiwert k_r")
        k = fall.kombination
        e_u = math.hypot(k.M_x.si, k.M_y.si) / fall.N if fall.N > 0.0 else 0.0
        b_kreis = kreisdurchmesser(auswertung.flaeche)
        punkt = Durchstanzpunkt(schnitte.Rundschnitt(0.0, d_P.groesse.si, auswertung), 0.0,
                                V_red.groesse.si, e_u, b_kreis, beiwert_k_e(e_u, b_kreis),
                                k_r.groesse.si, 0.0)
        k_e = _k_e_schreiben(p, w, k, V_d, A, punkt)
        V_Rd = kraft(w, "V_Rd", "V_{Rd,c}", k_r.groesse.si * e.g("tau_cd").si * d_P.groesse.si
                     * k_e.groesse.si * auswertung.u, False)
        p.formel(V_Rd, r"@k_r \cdot @tau_cd \cdot @d_v \cdot @k_e \cdot @u",
                 {"k_r": k_r, "tau_cd": tau_cd_wert(w, e), "d_v": d_P, "k_e": k_e, "u": u},
                 titel=T("Durchstanzwiderstand der Platte"), referenz=REFERENZ_DURCHSTANZEN,
                 name="Durchstanzwiderstand der Platte")
        v = Vergleich(V_red, V_Rd)
        v.bedingung(p, T("Querkraft gegen Durchstanzwiderstand"))
        return Fallausgang(ausgang=v, begruendung=T("Schnitt in der Bodenplatte."))


def _ohne_last(fall: Lastfall) -> Optional[Fallausgang]:
    """Was die Platte neben der Vertiefung sagt, wo die Stütze nicht drückt."""
    if fall.N > 0.0:
        return None
    if fall.N == 0.0:
        return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
    return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=STUETZE_ZIEHT)


def _d_platte_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben) -> Wert:
    """d der Platte bis zur Mitte ihrer beiden unteren Lagen."""
    d = w.laenge("d_P", "d_P", e.g("h_P").si - e.g("c_u").si - e.g("phi_P").si, stellen=0)
    p.formel(d, r"@h_P - @c_u - @phi_P", {"h_P": e["h_P"], "c_u": e["c_u"], "phi_P": e["phi_P"]},
             titel=T("Statische Höhe der Bodenplatte, bis zur Mitte ihrer unteren Lagen"),
             name="Statische Höhe der Bodenplatte")
    return d


class QuerkraftPlatte(Fundamentnachweis):
    """
    Am Streifen in einer Bodenplatte die Querkraft der Platte neben der
    Vertiefung, sinngemäss wie Figur 24c: der Schnitt 0.5·d_v innerhalb der
    einspringenden Ecke, die Last gleichmässig über die Einzugsbreite, ε_v
    nach Stufe 1 (38) (nach Vorgabe, nicht nachgeschlagen).
    """

    THEMA = T("Querkraft der Bodenplatte")
    ART = "VP"
    FELD = "querkraft_platte"

    def vorweg(self, e, p, b) -> Wert:
        return beiwert_k_g(p, self.id, e["D_max"], e["f_ck"])

    def ein_teil(self, e, p, w, b, teil, k_g) -> Fallausgang:
        fall = _fall(b, teil)
        ohne = _ohne_last(fall)
        if ohne is not None:
            return ohne
        g = b.geometrie
        d_P = _d_platte_schreiben(p, w, e)
        b_E = e["b_E"]
        rand = g.B_x / 2.0
        x_V = rand + g.u - 0.5 * d_P.groesse.si
        if g.seiten_mit_platte == 2:
            jenseits = b_E.groesse.si / 2.0 - x_V
        else:
            jenseits = -rand + b_E.groesse.si - x_V
        q = pressung(w, "q", "q", fall.N / b_E.groesse.si)
        N = kraft(w, "N_d", "N_d", fall.N, True)
        p.formel(q, r"\frac{@N}{@b_E}", {"N": N, "b_E": b_E},
                 titel=T("Pressung, gleichmässig über die Einzugsbreite"),
                 name="Pressung über die Einzugsbreite")
        lage = meter(w, "x_V", "x_V", x_V)
        p.wert(lage, titel=T("Schnitt in der Platte, 0.5·d_v vor der einspringenden Ecke, von "
                             "der Achse"), referenz=REFERENZ_PLATTE)
        if jenseits <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T(
                "Die Einzugsbreite endet vor dem Schnitt: Durch die Platte geht keine Querkraft."))
        laenge = meter(w, "l_V", "l_V", jenseits)
        p.wert(laenge, titel=T("Belastete Länge jenseits des Schnitts"))
        V_Ed = kraft(w, "V_Ed", "V_{Ed}", fall.N / b_E.groesse.si * jenseits, True)
        p.formel(V_Ed, r"@q \cdot @l", {"q": q, "l": laenge}, titel=T("Querkraft am Schnitt"),
                 name="Querkraft in der Platte")
        f_yd, E_s = e["f_yd"], e["E_s"]
        eps = w.dehnung("eps_v", r"\varepsilon_v", f_yd.groesse.si / E_s.groesse.si)
        p.formel(eps, r"\frac{@f_yd}{@E_s}", {"f_yd": f_yd, "E_s": E_s},
                 titel=T("Dehnung der Bewehrung, Näherungsstufe 1"),
                 referenz="SIA 262:2025, 4.3.3.2.2, (38)", name="Dehnung der Bewehrung")
        k_d = 1.0 / (1.0 + eps.groesse.si * d_P.groesse.si * 1e3 * k_g.groesse.si)
        v_Rd = w.wert("v_Rd", "v_{Rd}", Groesse.aus_si(k_d * e.g("tau_cd").si * d_P.groesse.si,
                                                       KN_PRO_M), 1)
        protokoll_ohne_buegel(p, w, v_Rd, k_d=k_d, eps_v=eps, d=d_P, d_v=d_P, k_g=k_g,
                              tau_cd=tau_cd_wert(w, e))
        v = Vergleich(V_Ed, v_Rd)
        v.bedingung(p, T("Querkraft gegen Widerstand"))
        return Fallausgang(ausgang=v, begruendung=T("Schnitt in der Bodenplatte."))


class OertlichePressung(Fundamentnachweis):
    """
    Die Pressung unter der Stütze oder Wand (SIA 262:2025, 4.2.1.11, (32)):
    N/A_c0 ≤ k_c·f_cd, mit dem Fundament als Bauteil unter ihr. Die Momente
    der Stütze zählen nicht (nach Vorgabe, nicht nachgeschlagen).
    """

    THEMA = T("Örtliche Pressung")
    ART = "kc"
    FELD = "oertliche_pressung"

    def vorweg(self, e, p, b) -> Any:
        p.annahme(T("Die Querzugkräfte unter der Stütze nehmen Querdruck oder Bewehrung auf, wie "
                    "4.2.1.11 es verlangt."))
        return None

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        fall = _fall(b, teil)
        g = b.geometrie
        if g.streifen:
            fl = oertliche_pressung.streifen(c=g.c_x, B=g.B_x, h=g.h)
        elif g.rund:
            fl = oertliche_pressung.kreis(D=g.c_x, B_x=g.B_x, B_y=g.B_y, h=g.h)
        else:
            fl = oertliche_pressung.rechteck(c_x=g.c_x, c_y=g.c_y, B_x=g.B_x, B_y=g.B_y, h=g.h)
        streifen = g.streifen
        A_c0 = w.wert("A_c0", "A_{c0}", Groesse.aus_si(fl.A_c0, M2), 3)
        A_c1 = w.wert("A_c1", "A_{c1}", Groesse.aus_si(fl.A_c1, M2), 3)
        a_1 = meter(w, "a_1", "a_1", fl.a_1)
        seite = e["B_x"] if abs(fl.a - g.B_x) <= 1e-12 else e["B_y"]
        p.formel(a_1, r"\min\left[@B;\ @h\right]", {"B": seite, "h": e["h"]},
                 titel=T("Seite der Verteilfläche"), referenz=oertliche_pressung.REFERENZ_FIGUR,
                 name="Seite der Verteilfläche")
        p.wert(A_c0, titel=T("Belastete Fläche unter der Stütze"))
        p.wert(A_c1, titel=T("Verteilfläche, b_1 = b_0 + a_1 − a_0"),
               referenz=oertliche_pressung.REFERENZ_FIGUR)
        k_c = w.zahl("k_c", "k_c", fl.k_c, stellen=3)
        p.formel(k_c, r"\min\left[3.0;\ \max\left[1;\ \sqrt{\frac{@A_c1}{@A_c0}}\right]\right]",
                 {"A_c1": A_c1, "A_c0": A_c0}, titel=T("Beiwert der örtlichen Pressung"),
                 referenz=oertliche_pressung.REFERENZ, name="Beiwert der örtlichen Pressung")
        N = kraft(w, "N_d", "N_d", fall.N, streifen)
        sigma = w.spannung("sigma_c", r"\sigma_c", fall.N / fl.A_c0, stellen=1)
        p.formel(sigma, r"\frac{@N}{@A}", {"N": N, "A": A_c0}, titel=T("Pressung unter der Stütze"),
                 name="Pressung unter der Stütze")
        grenze = w.spannung("f_cd_kc", r"k_c \cdot f_{cd}", fl.k_c * e.g("f_cd").si, stellen=1)
        p.formel(grenze, r"@k_c \cdot @f_cd", {"k_c": k_c, "f_cd": e["f_cd"]},
                 titel=T("Erhöhte Druckfestigkeit"), referenz=oertliche_pressung.REFERENZ,
                 name="Erhöhte Druckfestigkeit")
        if fall.N <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=(
                OHNE_EINWIRKUNG if fall.N == 0.0 else T("Die Stütze zieht: Unter ihr drückt nichts.")))
        v = Vergleich(sigma, grenze)
        v.bedingung(p, T("Pressung gegen erhöhte Druckfestigkeit"))
        return Fallausgang(ausgang=v, begruendung=T("Unter der Stütze oder Wand."))


# ===========================================================================
# Ohne Last: je Richtung oder Lage
# ===========================================================================


class SproedesVersagen(Fundamentnachweis):
    """
    Sprödes Versagen (SIA 262:2025, 4.3.1.2) je Richtung: der Biegewiderstand
    am Anschnitt mindestens das Rissmoment des Querschnitts dort, mit
    f_ct,eff nach (99), (100) und t = h/3.
    """

    THEMA = T("Sprödes Versagen")
    ART = "SV"
    FELD = "sproede"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        g, bew, r = b.geometrie, b.bewehrung, teil.richtung
        s = g.anschnitt(r)
        form = g.querschnitt(r, s)
        breite = 1.0 if g.streifen else g.B(quer(r))
        wid = schnitte.biegewiderstand(form, bew.a_s(r) * breite, e.g("f_yd").si,
                                       e.g("f_cd").si, bew.d(r, g.h))
        k_t = rissgroessen.beiwert_dicke(rissgroessen.rissaktive_dicke(h=g.h, zug=False))
        f_ct = rissgroessen.protokoll_zugfestigkeit(
            p, w, k_t=k_t, f_ct_eff=k_t * e.g("f_ctm").si, h=e["h"], f_ctm=e["f_ctm"],
            teiler=rissgroessen.MOMENTENTEILER)
        streifen = g.streifen
        if form.rechteck is not None:
            M_r = moment(w, "M_Riss", "M_{r}", f_ct.groesse.si * form.rechteck * g.h ** 2 / 6.0,
                         streifen)
            if streifen:
                p.formel(M_r, r"@f_ct \cdot \frac{@h^{2}}{6}", {"f_ct": f_ct, "h": e["h"]},
                         titel=T("Rissmoment, je Meter"), referenz=REFERENZ_SPROEDE,
                         name="Rissmoment")
            else:
                p.formel(M_r, r"@f_ct \cdot \frac{@B \cdot @h^{2}}{6}",
                         {"f_ct": f_ct, "B": _breite(p, w, e, b, r), "h": e["h"]},
                         titel=T("Rissmoment"), referenz=REFERENZ_SPROEDE, name="Rissmoment")
        else:
            I = w.wert("I", "I", Groesse.aus_si(form.traegheit, M2 * M2), 5)
            z_u = meter(w, "z_u", "z_u", form.schwerpunkt)
            p.wert(I, titel=T("Trägheitsmoment des Querschnitts am Anschnitt"))
            p.wert(z_u, titel=T("Abstand des Schwerpunkts von der Unterkante"))
            M_r = moment(w, "M_Riss", "M_{r}", f_ct.groesse.si * form.traegheit / form.schwerpunkt,
                         streifen)
            p.formel(M_r, r"@f_ct \cdot \frac{@I}{@z_u}", {"f_ct": f_ct, "I": I, "z_u": z_u},
                     titel=T("Rissmoment"), referenz=REFERENZ_SPROEDE, name="Rissmoment")
        stelle = schnitte.Biegestelle(r, s, 1, True, 0.0, g.h, bew.d(r, g.h), form, breite, wid)
        d = _d(p, w, e, b, r, e["h"])
        M_Rd = _biegewiderstand_schreiben(p, w, e, b, stelle, _a_s(p, w, e, r), d,
                                          _breite(p, w, e, b, r))
        if M_Rd is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=UEBERBEWEHRT)
        v = Vergleich(M_r, M_Rd)
        v.bedingung(p, T("Biegewiderstand mindestens das Rissmoment"))
        return Fallausgang(ausgang=v, begruendung=T("Am Anschnitt."))


class Mindestbewehrung(Fundamentnachweis):
    """
    Mindestbewehrung gegen Risse je Lage (SIA 262:2025, 4.4.2.3): die Kraft,
    die die gezogene Hälfte beim Reissen abgibt, mit der rissaktiven Dicke
    höchstens 0.5 m wie bei massigen Bauteilen (4.4.2.3.7), gegen die
    Bewehrung unter der zulässigen Spannung der Anforderung (Tabelle 17).
    """

    THEMA = T("Mindestbewehrung gegen Risse")
    ART = "MB"
    FELD = "mindestbewehrung"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        g = b.geometrie
        h_eff = rissgroessen.rissaktive_dicke(h=g.h, zug=True, begrenzt=True)
        risskraft = rissgroessen.risskraft_platte(h=g.h, b=1.0, f_ctm=e.g("f_ctm").si,
                                                  begrenzt=True)
        h_w = meter(w, "h_eff", "h_{eff}", h_eff)
        p.formel(h_w, rf"\min\left[@h;\ {rissgroessen.DICKENGRENZE}\,\mathrm{{m}}\right]",
                 {"h": e["h"]}, titel=T("Rissaktive Dicke, höchstens 0.5 m"),
                 referenz=rissgroessen.REFERENZ_RANDZONE, name="Rissaktive Dicke")
        f_ct = rissgroessen.protokoll_zugfestigkeit(
            p, w, k_t=risskraft.k_t, f_ct_eff=risskraft.f_ct_eff, h=h_w, f_ctm=e["f_ctm"],
            teiler=1)
        N_r = kraft(w, "N_Riss", "n_r", risskraft.N_Riss, True)
        p.formel(N_r, r"\frac{@h}{2} \cdot @f_ct", {"h": h_w, "f_ct": f_ct},
                 titel=T("Risskraft der gezogenen Hälfte, je Meter"),
                 referenz=rissgroessen.REFERENZ_RANDZONE, name="Risskraft")
        if teil.oben:
            a_s = _bewehrung_je_meter(p, w, e, "phi_o", "s_o", "a_so", "a_{s,o}")
            durchmesser = e["phi_o"]
        else:
            a_s = _a_s(p, w, e, teil.richtung)
            durchmesser = e[f"phi_{teil.richtung.value}"]
        anforderung = self.fundament.rissanforderung
        sigma_si = zulaessige_stahlspannung(anforderung=anforderung, f_yk=e.g("f_yk").si,
                                            E_s=e.g("E_s").si, f_ctm=e.g("f_ctm").si,
                                            durchmesser=durchmesser.groesse.si)
        sigma = w.spannung("sigma_s_adm", r"\sigma_{s,adm}", sigma_si)
        protokoll_zulaessige_stahlspannung(p, sigma, anforderung=anforderung, f_yk=e["f_yk"],
                                           E_s=e["E_s"], f_ctm=e["f_ctm"],
                                           durchmesser=durchmesser, basis=w.basis)
        R = kraft(w, "N_s", "n_s", a_s.groesse.si * sigma_si, True)
        p.formel(R, r"@a_s \cdot @sigma", {"a_s": a_s, "sigma": sigma},
                 titel=T("Was die Bewehrung unter der zulässigen Spannung trägt"),
                 name="Kraft der Bewehrung")
        v = Vergleich(N_r, R)
        v.bedingung(p, T("Bewehrung gegen Risskraft"))
        return Fallausgang(ausgang=v, begruendung=T("Gegen Risse aus Zwang."))

    def vorweg(self, e, p, b) -> Any:
        if not self.fundament.oben:
            p.hinweis(T("Ohne obere Bewehrung bleibt die Oberseite unbewehrt: Risse dort begrenzt "
                        "nichts."))
        return None


class Stababstand(Fundamentnachweis):
    """Der Abstand der Stäbe je Lage: höchstens 1.2·h und 300 mm (SIA 262:2025, 5.5.3.1)."""

    THEMA = T("Stababstand")
    ART = "s"
    FELD = "stababstand"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        s = e["s_o"] if teil.oben else e[f"s_{teil.richtung.value}"]
        grenze = w.laenge("s_max", "s_{max}", konstruktive_regeln.groesste_teilung(e.g("h").si),
                          stellen=0)
        p.formel(grenze, rf"\min\left[{konstruktive_regeln.TEILUNG_IN_DICKEN} \cdot @h;\ "
                         r"300\,\mathrm{mm}\right]", {"h": e["h"]},
                 titel=T("Grösster Abstand der Stäbe"), referenz=konstruktive_regeln.REFERENZ_TEILUNG,
                 name="Grösster Stababstand")
        v = Vergleich(s, grenze)
        v.bedingung(p, T("Abstand der Stäbe"))
        return Fallausgang(ausgang=v, begruendung=T("Abstand der Stäbe."))


class Querbewehrung(Fundamentnachweis):
    """
    Die Bewehrung quer zur anderen mindestens 20 % von ihr (SIA 262:2025,
    5.5.3.2) -- beim Streifen die Längsbewehrung gegen die Querbewehrung.
    """

    THEMA = T("Querbewehrung")
    ART = "q"
    FELD = "querbewehrung"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        r = teil.richtung
        a_s = _a_s(p, w, e, r)
        andere = _a_s(p, w, e, quer(r))
        mindestens = w.wert("a_s_min", "a_{s,min}", Groesse.aus_si(
            konstruktive_regeln.QUER_ANTEIL * andere.groesse.si, MM2_PRO_M), 0)
        p.formel(mindestens, rf"{konstruktive_regeln.QUER_ANTEIL} \cdot @a", {"a": andere},
                 titel=T("Mindestens ein Fünftel der Bewehrung quer dazu"),
                 referenz=konstruktive_regeln.REFERENZ_QUER, name="Mindestens quer")
        v = Vergleich(mindestens, a_s)
        v.bedingung(p, T("Bewehrung gegen ihr Minimum"))
        return Fallausgang(ausgang=v, begruendung=T("Verhältnis der beiden Lagen."))


class Ueberdeckung(Fundamentnachweis):
    """Die Überdeckung unten gegen den Boden (SIA 262:2025, 5.2.2.5; Tabelle 18)."""

    THEMA = T("Überdeckung")
    ART = "c"
    FELD = "ueberdeckung"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        f = self.fundament
        mindestens = w.laenge("c_min", "c_{nom,min}", ueberdeckung.kleinste_ueberdeckung(
            f.untergrund, f.expositionsklasse), stellen=0)
        p.wert(mindestens, titel=T("Kleinste Überdeckung: {untergrund}",
                                   untergrund=f.untergrund.beschriftung),
               referenz=ueberdeckung.referenz(f.untergrund))
        v = Vergleich(mindestens, e["c_u"])
        v.bedingung(p, T("Überdeckung gegen ihr Minimum"))
        return Fallausgang(ausgang=v, begruendung=T("Unten, gegen den Boden."))


class Verankerung(Fundamentnachweis):
    """
    Die Verankerung der unteren Bewehrung am Rand je Richtung: sie beginnt
    2.5·d_v jenseits des Nachweisschnitts des Durchstanzens, 3·d_v vom Rand
    der Stütze (SIA 262:2025, 5.5.3.7; beim Streifen sinngemäss, 4.3.2.2),
    und reicht bis vor den Rand. Nötig ist l_bd nach (108) mit σ_sd = f_yd,
    mit Endhaken 15·Ø weniger (5.2.5.8); aufgebogen zählt der lotrechte
    Schenkel dazu. Den Querdruck der Pressung rechnet der Nachweis nicht an
    (nach Vorgabe, nicht nachgeschlagen).
    """

    THEMA = T("Verankerung")
    ART = "lb"
    FELD = "verankerung"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        f = self.fundament
        g, bew, r = b.geometrie, b.bewehrung, teil.richtung
        k = r.value
        d_v = _d(p, w, e, b, r, e["h"]) if g.streifen else _d_mittel_schreiben(p, w, e, b)
        c = stuetze(e, r is Richtung.X)
        anfang_si = min(g.c(r) / 2.0 + 3.0 * d_v.groesse.si, g.B(r) / 2.0)
        anfang = meter(w, "x_A", "x_A", anfang_si)
        p.formel(anfang, r"\min\left[\frac{@c}{2} + 3 \cdot @d_v;\ \frac{@B}{2}\right]",
                 {"c": c, "d_v": d_v, "B": e[f"B_{k}"]},
                 titel=T("Beginn der Verankerung, von der Achse"), referenz=REFERENZ_ANKER,
                 name="Beginn der Verankerung")
        gerade_si = g.B(r) / 2.0 - bew.c_s - anfang_si
        if gerade_si > 0.0:
            gerade = w.laenge("l_g", "l_{g}", gerade_si, stellen=0)
            p.formel(gerade, r"\frac{@B}{2} - @c_s - @x_A",
                     {"B": e[f"B_{k}"], "c_s": e["c_s"], "x_A": anfang},
                     titel=T("Gerade Länge bis vor den Rand"), name="Gerade Länge der Verankerung")
        else:
            gerade_si = 0.0
            gerade = w.laenge("l_g", "l_{g}", gerade_si, stellen=0)
            p.wert(gerade, titel=T("Die Verankerung beginnt erst am Rand: Gerade bleibt keine "
                                   "Länge."))
        if f.endausbildung is Endausbildung.AUFGEBOGEN:
            h_rand = g.hoehe_im_schnitt(r, g.B(r) / 2.0)
            c_oben = bew.c_o if bew.oben else bew.c_u
            schenkel_si = max(0.0, h_rand - bew.c_u - c_oben)
            schenkel = w.laenge("l_s", "l_{s}", schenkel_si, stellen=0)
            p.wert(schenkel, titel=T("Lotrechter Schenkel am Rand, zwischen den Überdeckungen"))
            vorhanden = w.laenge("l_vorh", r"l_{b,vorh}", gerade_si + schenkel_si, stellen=0)
            p.formel(vorhanden, r"@l_g + @l_s", {"l_g": gerade, "l_s": schenkel},
                     titel=T("Vorhandene Länge"), name="Vorhandene Länge")
        else:
            vorhanden = gerade
        phi = e[f"phi_{k}"]
        c_s_licht = w.laenge("c_s_licht", "c_s", bew.s[r] - bew.phi[r], stellen=0)
        p.formel(c_s_licht, r"@s - @phi", {"s": e[f"s_{k}"], "phi": phi},
                 titel=T("Lichter Abstand der Stäbe"), name="Lichter Abstand")
        c_y = w.laenge("c_y", "c_y", bew.c_u + bew.davor(r), stellen=0)
        if bew.davor(r) > 0.0:
            p.formel(c_y, r"@c_u + @phi_u", {"c_u": e["c_u"], "phi_u": e[f"phi_{quer(r).value}"]},
                     titel=T("Überdeckung unter der Lage"), name="Überdeckung unter der Lage")
        else:
            c_y = e["c_u"]
        noetig = verankerung.schreiben(
            p, w, durchmesser=phi, sigma_sd=e["f_yd"], f_ck=e["f_ck"], c_s=c_s_licht,
            c_x=e["c_s"], c_y=c_y, haken=f.endausbildung is Endausbildung.HAKEN)
        v = Vergleich(noetig, vorhanden)
        v.bedingung(p, T("Vorhandene gegen nötige Verankerungslänge"))
        if vorhanden.groesse.si <= 0.0:
            return Fallausgang(ausgang=v, begruendung=T(
                "Die Verankerung beginnt erst am Rand: Dort braucht es aufgebogene Stäbe."))
        return Fallausgang(ausgang=v, begruendung=T("Am Rand, {wie}.",
                                                    wie=f.endausbildung.beschriftung))


# ===========================================================================
# Welche gelten
# ===========================================================================


def nachweise(f: Betonfundament) -> List[Fundamentnachweis]:
    """Die Nachweise eines Fundaments -- ohne die, für die es keinen Teil gibt."""
    ts = je_kombination(f, Kombinationsart.TRAGSICHERHEIT)
    gebrauch = je_kombination(f, Kombinationsart.GEBRAUCH)
    beide = je_kombination_und_richtung(f)
    richtungen = je_richtung(f)
    liste: List[Fundamentnachweis] = []

    def dazu(klasse, teile: Sequence[Teil]) -> None:
        if teile:
            liste.append(klasse(f, teile))

    dazu(Kippen, ts)
    dazu(Kern, gebrauch)
    dazu(Steifigkeit, richtungen)
    dazu(Biegung, beide)
    dazu(ObereBewehrung, beide)
    dazu(Querkraft, beide)
    if not f.streifen:
        dazu(Durchstanzen, ts)
    if f.form is Form.VERTIEFUNG:
        dazu(QuerkraftPlatte if f.streifen else DurchstanzenPlatte, ts)
    dazu(OertlichePressung, ts)
    dazu(Druckzonenhoehe, richtungen)
    dazu(SproedesVersagen, richtungen)
    dazu(Mindestbewehrung, je_lage(f))
    dazu(Stababstand, je_lage(f))
    dazu(Querbewehrung, [Teil(richtungsname(f, Richtung.Y), "y", richtung=Richtung.Y)]
         if f.streifen else richtungen)
    dazu(Ueberdeckung, [Teil(T("unten"), "unten")])
    dazu(Verankerung, richtungen)
    return liste
