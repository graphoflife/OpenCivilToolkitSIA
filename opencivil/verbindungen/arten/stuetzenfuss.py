"""
opencivil/verbindungen/arten/stuetzenfuss.py -- eine Stahlstütze auf Beton.

VERANTWORTUNG:
Eine Fussplatte, an die Stütze geschweisst, auf einem Mörtelbett auf dem
Beton. Der Fuss trägt Druck und eine Querkraft, kein Moment. Die Querkraft
hält die Reibung oder eine Knagge: ein Stück I-Profil unter der Platte, in
einer Aussparung vergossen.

WAS DER BETON TRÄGT:
Das Kleinere von k_c · f_cd des Betons (SIA 262:2025, 4.2.1.11), k_c für die
ganze Platte als Teilfläche -- mit einer kleineren wäre er grösser --, und
0.6 · f_cd des Mörtels (4.3.4.3.2; Benutzer, 2026-12-22). Der Mörtel hat
dieselben Beiwerte wie der Beton. Welche Fläche drückt, sagt
:mod:`opencivil.verbindungen.fuss`.

DIE KRÄFTE:
N und V gelten an der Unterkante der Fussplatte. Eine Knagge gibt V um z_K
tiefer ab; das Moment V · z_K hält der Druck, indem er neben die Mitte rückt.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Der Reibbeiwert μ = 0.20 und alles, was :mod:`~opencivil.verbindungen.fuss`
und :mod:`~opencivil.verbindungen.nachweise_fuss` so nennen.

EINHEITEN:
SI-Basis; die Masse der Profile kommen in mm.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from types import SimpleNamespace
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import EINHEITSLOS, MM, N_PRO_MM2
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert
from opencivil.nachweis import oertliche_pressung
from opencivil.stahlprofile.tabelle import Profil
from opencivil.verbindungen import nachweise_fuss
from opencivil.verbindungen.arten import stuetzenfuss_bild
from opencivil.verbindungen.bauteil import (
    Kraftspalte, Verbindung, Verbindungsbefund, Verbindungskombination,
)
from opencivil.verbindungen.fuss import (
    Aufstand, Fuss, Fusswirkung, Knagge, Naht, ueberstand,
)
from opencivil.verbindungen.mittel import kehlnaht
from opencivil.verbindungen.zeichnung import Sicht

REFERENZ_MOERTEL = "SIA 262:2025, 4.3.4.3.2"
REFERENZ_FUGE = "SIA 262:2025, 5.5.5.5"
REFERENZ_EINLEITUNG = "SIA 263:2013, 6.8.1.3"

#: Wie viel seiner Druckfestigkeit der Mörtel in einer Fuge trägt (4.3.4.3.2).
K_MOERTEL = 0.6

#: Wie dick eine Mörtelfuge höchstens sein soll, bezogen auf ihre Breite (5.5.5.5).
FUGE_BIS = 0.15

#: Unter diesem Abstand gelten zwei Masse als gleich, m.
TOLERANZ = 1e-9


# ===========================================================================
# Die Wahlen
# ===========================================================================


class Schubweg(Wahl):
    """Was die Querkraft hält."""

    REIBUNG = ("reibung", beschriftung(T("Reibung")),
               T("Die Platte reibt auf dem Mörtel: es zählt nur der Druck, der gleichzeitig wirkt"))
    KNAGGE = ("knagge", beschriftung(T("Knagge")),
              T("Ein Stück I-Profil unter der Platte drückt gegen den Beton und hält V allein"))


class Querrichtung(Wahl):
    """In welcher Richtung die Querkraft wirkt."""

    STEG = ("steg", beschriftung(T("Längs des Stegs")), T("Die Stütze biegt sich um ihre starke Achse"))
    FLANSCH = ("flansch", beschriftung(T("Längs der Flansche")),
               T("Die Stütze biegt sich um ihre schwache Achse, etwa in einem Verband"))


class Druckweg(Wahl):
    """Wie der Druck in die Fussplatte geht."""

    NAHT = ("naht", beschriftung(T("Über die Naht")), T("Die Kehlnaht ringsum trägt den ganzen Druck"))
    KONTAKT = ("kontakt", beschriftung(T("Über Kontakt")),
               T("Das Ende der Stütze ist eben gesägt und liegt auf: die Naht hält nur noch quer"))


# ===========================================================================
# Die Vorgaben
# ===========================================================================


def _platte() -> List[Feld]:
    return [
        Feld("h_p", "h_p", MM, T("Länge der Fussplatte, in der Richtung des Stegs"), 0,
             beschriftung=T("Länge der Platte"), schritt=10, hinweis=T("In der Richtung des Stegs")),
        Feld("b_p", "b_p", MM, T("Breite der Fussplatte, in der Richtung der Flansche"), 0,
             beschriftung=T("Breite der Platte"), schritt=10,
             hinweis=T("In der Richtung der Flansche")),
        Feld("t", "t", MM, T("Dicke der Fussplatte", zusammenhang="stahl"), 0, beschriftung=T("Dicke der Platte"),
             schritt=5, hinweis=T("Je dicker, desto weiter drückt sie neben Flansch und Steg")),
        Feld("a", "a", MM, T("Dicke der Kehlnaht rings um die Stütze"), 0,
             beschriftung=T("Kehlnaht"), schritt=1, hinweis=T("Rings um die Stütze")),
        Feld("f_uE", "f_{uE}", N_PRO_MM2, T("Zugfestigkeit des Schweissguts"), 0,
             "SIA 263:2013, 6.3.2.2", beschriftung=T("Schweissgut"), schritt=10,
             hinweis=T("In der Regel 510 N/mm²; für S460 mindestens so viel wie der Stahl"))]


def _beton() -> List[Feld]:
    return [
        Feld("t_m", "t_m", MM, T("Dicke der Mörtelfuge"), 0, REFERENZ_FUGE,
             beschriftung=T("Mörtelfuge"), schritt=5,
             hinweis=T("Höchstens 15 % der kleineren Seite der Platte")),
        Feld("f_ckm", "f_{ck,m}", N_PRO_MM2, T("Druckfestigkeit des Mörtels, charakteristisch"), 0,
             REFERENZ_FUGE, beschriftung=T("Mörtelfestigkeit"), schritt=5,
             hinweis=T("Am Zylinder, aus dem Datenblatt; mindestens 20 N/mm²")),
        Feld("L", "L", MM, T("Länge des Betons unter der Stütze, in der Richtung des Stegs"), 0,
             beschriftung=T("Länge des Betons"), schritt=50,
             hinweis=T("In der Richtung des Stegs, die Stütze in der Mitte")),
        Feld("B", "B", MM, T("Breite des Betons unter der Stütze, in der Richtung der Flansche"), 0,
             beschriftung=T("Breite des Betons"), schritt=50,
             hinweis=T("In der Richtung der Flansche, die Stütze in der Mitte")),
        Feld("H", "H", MM, T("Höhe des Betons unter der Stütze"), 0,
             beschriftung=T("Höhe des Betons"), schritt=50)]


def _schub(schub: Schubweg) -> List[Feld]:
    if schub is Schubweg.REIBUNG:
        return [Feld("mu", r"\mu", EINHEITSLOS, T("Reibbeiwert zwischen Fussplatte und Mörtel"), 2,
                     "nach Vorgabe", beschriftung=T("Reibbeiwert"), schritt=0.05,
                     hinweis=T("Für Stahl auf Mörtel nennen SIA 262 und SIA 263 keinen Wert"))]
    return [
        Feld("l_K", "l_K", MM, T("Länge der Knagge ab der Fussplatte"), 0,
             beschriftung=T("Länge der Knagge"), schritt=10,
             hinweis=T("Der Mörtel gehört dazu, zählt aber nicht")),
        Feld("a_K", "a_K", MM, T("Dicke der Kehlnaht rings um die Knagge"), 0,
             beschriftung=T("Naht der Knagge"), schritt=1)]


VORGABEN = (
    Gruppe(T("Fussplatte", zusammenhang="stahl"), _platte),
    Gruppe(T("Mörtel und Beton"), _beton),
    Gruppe(T("Querkraft am Fuss"), _schub, nach=("schub",)),
)


# ===========================================================================
# Die Form
# ===========================================================================


@dataclass(frozen=True)
class Form:
    """Die Masse des Fusses in m -- die Profile in mm, wie die Tabelle sie gibt."""

    stuetze: Profil
    h_p: float
    b_p: float
    t: float
    a: float
    t_m: float
    L: float
    B: float
    H: float
    laengs: bool
    """Ob V längs des Stegs wirkt -- sonst längs der Flansche."""

    knagge: Optional[Profil] = None
    """``None``, wo die Reibung V hält."""

    l_K: float = 0.0
    a_K: float = 0.0
    c: Optional[float] = None
    """Der wirksame Überstand der Platte -- erst die Rechnung kennt ihn; dann zeigt ihn das Bild."""

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """Die Form aus den Wahlen (:attr:`Stuetzenfuss.WAHLEN`) und je Feld seiner Zahl in m."""
        w = SimpleNamespace(**wahlen)
        mit_knagge = w.schub is Schubweg.KNAGGE
        return cls(stuetze=w.stuetze, laengs=w.richtung is Querrichtung.STEG,
                   knagge=w.knagge if mit_knagge else None,
                   **{k: zahl(k) for k in ("h_p", "b_p", "t", "a", "t_m", "L", "B", "H",
                                           *(("l_K", "a_K") if mit_knagge else ()))})

    def mm(self, mass: str) -> float:
        """Ein Mass der Stütze in m."""
        return self.stuetze.masse[mass] * 1e-3

    @property
    def h_n(self) -> float:
        """Wie tief die Knagge im Beton steckt: ohne die Mörtelfuge."""
        return self.l_K - self.t_m

    @property
    def z_K(self) -> float:
        """Von der Unterkante der Fussplatte zur Mitte der Pressung vor der Knagge."""
        return self.t_m + self.h_n / 2.0

    def aufstand(self, c: float) -> Aufstand:
        """Flansche und Steg, ringsum um ``c`` breiter, soweit die Platte reicht."""
        h, b, t_w, t_f = (self.mm(k) for k in ("h", "b", "t_w", "t_f"))
        aussen, innen = min(c, (self.h_p - h) / 2.0), min(c, h / 2.0 - t_f)
        b_f = min(self.b_p, b + 2.0 * c)
        return Aufstand(b_f, aussen + t_f + innen, min(b_f, t_w + 2.0 * c),
                        h - 2.0 * t_f - 2.0 * innen)

    # -- Ob sie geht --------------------------------------------------------

    def zu_klein(self) -> Dict[str, float]:
        """Je Seite der Platte, neben der für die Naht kein Platz bleibt, wie lang sie sein muss."""
        naht = 2.0 * self.a * math.sqrt(2.0)
        return {kurz: ab for kurz, ist, ab in (
            ("h_p", self.h_p, self.mm("h") + naht), ("b_p", self.b_p, self.mm("b") + naht))
            if ist < ab - TOLERANZ}

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm = 1e3
        saetze = [T("Die Fussplatte ist zu klein: {zeichen} muss für {profil} und ihre Naht "
                    "mindestens {ab:.0f} mm sein.", zeichen=kurz, profil=self.stuetze.name,
                    ab=math.ceil(ab * mm - 1e-6)) for kurz, ab in self.zu_klein().items()]
        for kurz, beton, platte in (("L", self.L, self.h_p), ("B", self.B, self.b_p)):
            if beton < platte - TOLERANZ:
                saetze.append(T("Der Beton ist schmaler als die Fussplatte: {zeichen} muss "
                                "mindestens {ab:.0f} mm sein.", zeichen=kurz, ab=platte * mm))
        if self.knagge is None:
            return saetze
        if self.h_n <= TOLERANZ:
            saetze.append(T("Die Knagge steckt ganz im Mörtel: l_K muss mehr als {ab:.0f} mm sein.",
                            ab=self.t_m * mm))
        elif self.h_n >= self.H - TOLERANZ:
            saetze.append(T("Die Knagge geht durch den ganzen Beton: l_K muss weniger als {bis:.0f} "
                            "mm sein.", bis=(self.H + self.t_m) * mm))
        naht = 2.0 * self.a_K * math.sqrt(2.0)
        h_K, b_K = (self.knagge.masse[k] * 1e-3 + naht for k in ("h", "b"))
        in_V, quer = (self.h_p, self.b_p) if self.laengs else (self.b_p, self.h_p)
        if h_K > in_V + TOLERANZ or b_K > quer + TOLERANZ:
            saetze.append(T("Die Knagge {profil} hat mit ihrer Naht unter der Fussplatte keinen "
                            "Platz.", profil=self.knagge.name))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        """Was diese Verbindung nicht prüft, je ein Satz."""
        return (T("Die Anker: sie halten den Fuss beim Montieren und zählen hier nicht."),
                *self.auch_nicht_geprueft())

    def auch_nicht_geprueft(self) -> Sequence[str]:
        """Was an keinem Fuss geprüft ist, gelenkig oder eingespannt."""
        an_der_knagge = () if self.knagge is None else (
            T("Der Ausbruch der Betonkante vor der Knagge, und wie der Beton ihre Kraft weiter "
              "trägt."),
            T("Wie die Knagge die Fussplatte biegt."))
        return (T("Die Stütze selbst, auch ihr Knicken."),
                T("Das Fundament selbst: Biegung, Durchstanzen und die Bewehrung gegen den Querzug "
                  "unter der Platte."),
                *an_der_knagge,
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Grundriss."""
        return stuetzenfuss_bild.bild(self)


# ===========================================================================
# Das Bauteil
# ===========================================================================


def moertelfestigkeit(f_ck: float, eta_t: float, gamma_c: float) -> float:
    """f_cd des Mörtels in N/m², wie beim Beton (SIA 262:2025, 2.4.2.3, 4.2.1.2)."""
    return min(1.0, (40e6 / f_ck) ** (1.0 / 3.0)) * eta_t * f_ck / gamma_c


class Stuetzenfuss(Verbindung):
    """Eine Stütze auf Beton -- ``stoffe`` je Rolle: ``stuetze``, ``blech`` und ``beton``."""

    WAS = T("Stützenfuss")
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("stuetze", "schub", "richtung", "knagge")
    NACHWEISE = nachweise_fuss.NACHWEISE
    MASSE = ("h_p", "b_p", "t", "a", "t_m", "mu", "l_K", "a_K")
    KRAEFTE = (
        Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: w.N),
        Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.V),
        Kraftspalte(T("M aus der Knagge [kNm]"), lambda w: w.M, 2),
    )

    # Die Wahlen, wie die Grundlage sie setzt.
    stuetze: Profil
    knagge: Profil
    schub: Schubweg
    richtung: Querrichtung
    druckweg: Druckweg

    def pressung(self, f: Form) -> oertliche_pressung.Teilflaeche:
        return oertliche_pressung.rechteck(c_x=f.h_p, c_y=f.b_p, B_x=f.L, B_y=f.B, h=f.H)

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Form = b.form
        f_cd, f_yd = e.g("f_cd_beton").si, e.g("f_yd_blech").si
        moertel = K_MOERTEL * moertelfestigkeit(e.g("f_ckm").si, e.g("eta_t_beton").si,
                                                e.g("gamma_c_beton").si)
        unten = min(self.pressung(f).k_c * f_cd, moertel)
        c = ueberstand(f.t, f_yd, unten)
        knagge = None
        if f.knagge is not None:
            vorn = min(f_cd, moertel)
            m = {k: v * 1e-3 for k, v in f.knagge.masse.items()}
            knagge = Knagge(f.knagge, f.h_n, f.z_K, min(m["b"], m["t_w"] + 2.0 * ueberstand(
                m["t_f"], f_yd, vorn)), vorn)
        b.form = replace(f, c=c)
        b.bausteine = self.bausteine(b.form, dict(
            aufstand=f.aufstand(c), f=unten, laengs=f.laengs,
            kontakt=self.druckweg is Druckweg.KONTAKT, naht=Naht(f.stuetze), knagge=knagge))
        b.wirkungen = {k.kennung: self._wirkung(b.form, b.bausteine, k) for k in self.kombinationen}
        b.hinweise = self._hinweise(f)

    def bausteine(self, f: Form, teile: Dict[str, Any]) -> Fuss:
        """Die Bausteine der Nachweise, aus dem, was jeder Fuss hat."""
        return Fuss(**teile)

    def _wirkung(self, f: Form, fuss: Fuss, k: Verbindungskombination) -> Fusswirkung:
        V = abs(k.V.si)
        return Fusswirkung(k.N.si, V, 0.0 if f.knagge is None else V * f.z_K)

    def _hinweise(self, f: Form) -> List[str]:
        """Was auffällt, ohne ein Nachweis zu sein: die Dicke der Fuge und der Nähte."""
        saetze = []
        bis = FUGE_BIS * min(f.h_p, f.b_p)
        if f.t_m > bis + TOLERANZ:
            saetze.append(T("Eine Mörtelfuge soll höchstens 15 % ihrer Breite dick sein, hier "
                            "{bis:.0f} mm ({stelle}).", bis=bis * 1e3,
                            stelle=normstelle(REFERENZ_FUGE)))
        saetze += kehlnaht.hinweise(f.a, min(f.mm("t_w"), f.mm("t_f")), f.t)
        if f.knagge is not None:
            duenn = min(f.knagge.masse["t_w"], f.knagge.masse["t_f"]) * 1e-3
            saetze += [s for s in kehlnaht.hinweise(f.a_K, duenn, f.t) if s not in saetze]
        return saetze

    # -- Die Herleitung -----------------------------------------------------

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll,
                       w: Zwischenwerte) -> None:
        """Was der Beton trägt, welche Fläche drückt, und die Masse von Knagge und Nähten."""
        f: Form = b.form
        fuss: Fuss = b.bausteine
        p.text(self.lage(f, dict(stuetze=f.stuetze.name, h_p=f.h_p * 1e3, b_p=f.b_p * 1e3,
                                 t=f.t * 1e3, t_m=f.t_m * 1e3)))
        self._festigkeit_schreiben(f, fuss, e, p, w)
        self._flaeche_schreiben(f, fuss, e, p, w)
        self._naht_schreiben(f, fuss, p, w)
        if fuss.knagge is not None:
            self._knagge_schreiben(f, fuss.knagge, e, p, w)

    def lage(self, f: Form, masse: Dict[str, Any]) -> str:
        """Der erste Satz der Herleitung: was wo steht, und wo die Kräfte gelten."""
        return T("{stuetze} auf einer Fussplatte {h_p:.0f} × {b_p:.0f} × {t:.0f} mm, auf {t_m:.0f} "
                 "mm Mörtel. N und V gelten an der Unterkante der Platte.", **masse)

    def _festigkeit_schreiben(self, f: Form, fuss: Fuss, e: Eingaben, p: Protokoll,
                              w: Zwischenwerte) -> None:
        fl = self.pressung(f)
        _, k_c = oertliche_pressung.beiwert_schreiben(
            p, w, fl, seite=e["L"] if abs(fl.a - f.L) <= TOLERANZ else e["B"], h=e["H"],
            belastet=T("Fläche der Fussplatte"))
        if fl.k_c > 1.0:
            p.annahme(T("Die Querzugkräfte unter der Stütze nehmen Querdruck oder Bewehrung auf, "
                        "wie 4.2.1.11 es verlangt."))
        f_cdm = self._moertel_schreiben(e, p, w)
        p.formel(w.spannung("f_Rd", "f_{Rd}", fuss.f, stellen=2),
                 r"\min\left[@k \cdot @f;\ 0.6 \cdot @m\right]",
                 {"k": k_c, "f": e["f_cd_beton"], "m": f_cdm},
                 titel=T("Was unter der Platte drücken darf: Beton oder Mörtel"),
                 referenz=REFERENZ_MOERTEL, name="Druckfestigkeit unter einer Fussplatte")

    @staticmethod
    def _moertel_schreiben(e: Eingaben, p: Protokoll, w: Zwischenwerte) -> Wert:
        zahlen = {k: e[n] for k, n in (("f", "f_ckm"), ("t", "eta_t_beton"), ("g", "gamma_c_beton"))}
        f_cdm = w.spannung("f_cdm", "f_{cd,m}", moertelfestigkeit(
            *(zahlen[k].groesse.si for k in "ftg")), stellen=2)
        p.formel(f_cdm, r"\min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{@f}\right)^{1/3};\ "
                        r"1.0\right] \cdot \frac{@t \cdot @f}{@g}", zahlen,
                 titel=T("Druckfestigkeit des Mörtels, gerechnet wie Beton"),
                 referenz="SIA 262:2025, 2.4.2.3, (2)", name="Druckfestigkeit eines Fugenmörtels")
        return f_cdm

    @staticmethod
    def _flansch_schreiben(f: Form, fuss: Fuss, e: Eingaben, p: Protokoll,
                           w: Zwischenwerte) -> Dict[str, Wert]:
        """Der Streifen unter einem Flansch. Zurück kommen seine Masse und die der Stütze."""
        a = fuss.aufstand
        h, b, t_w, t_f = (w.laenge(k, k, f.mm(k)) for k in ("h", "b", "t_w", "t_f"))
        c = w.laenge("c", "c", f.c)
        p.formel(c, r"@t \cdot \sqrt{\frac{@y}{3 \cdot @f}}",
                 {"t": e["t"], "y": e["f_yd_blech"],
                  "f": w.spannung("f_Rd", "f_{Rd}", fuss.f, stellen=2)},
                 titel=T("So weit neben Flansch und Steg drückt die Platte, elastisch"),
                 referenz="nach Vorgabe", name="Wirksamer Überstand eines Blechs")
        b_f = w.laenge("b_f", "b_f", a.b_f)
        p.formel(b_f, r"\min\left[@p;\ @b + 2 \cdot @c\right]", {"p": e["b_p"], "b": b, "c": c},
                 titel=T("Streifen unter einem Flansch, Länge"), referenz="nach Vorgabe",
                 name="Länge des Streifens unter einem Flansch")
        d_f = w.laenge("d_f", "d_f", a.d_f)
        p.formel(d_f, r"@t + \min\left[@c;\ \frac{@p - @h}{2}\right] + "
                      r"\min\left[@c;\ \frac{@h}{2} - @t\right]",
                 {"t": t_f, "c": c, "p": e["h_p"], "h": h},
                 titel=T("Streifen unter einem Flansch, Tiefe"), referenz="nach Vorgabe",
                 name="Tiefe des Streifens unter einem Flansch")
        return {"h": h, "t_w": t_w, "t_f": t_f, "c": c, "b_f": b_f, "d_f": d_f}

    def _flaeche_schreiben(self, f: Form, fuss: Fuss, e: Eingaben, p: Protokoll,
                           w: Zwischenwerte) -> None:
        a = fuss.aufstand
        masse = self._flansch_schreiben(f, fuss, e, p, w)
        h, t_w, t_f, c, b_f, d_f = (masse[k] for k in ("h", "t_w", "t_f", "c", "b_f", "d_f"))
        b_s = w.laenge("b_s", "b_s", a.b_s)
        p.formel(b_s, r"\min\left[@f;\ @t + 2 \cdot @c\right]", {"f": b_f, "t": t_w, "c": c},
                 titel=T("Streifen unter dem Steg, Breite"), referenz="nach Vorgabe",
                 name="Breite des Streifens unter dem Steg")
        l_s = w.laenge("l_s", "l_s", a.l_s)
        p.formel(l_s, r"@h - 2 \cdot @t - 2 \cdot \min\left[@c;\ \frac{@h}{2} - @t\right]",
                 {"h": h, "t": t_f, "c": c},
                 titel=T("Streifen unter dem Steg, Länge zwischen den Flanschstreifen"),
                 referenz="nach Vorgabe", name="Länge des Streifens unter dem Steg")
        p.formel(w.flaeche("A_eff", "A_{eff}", a.A), r"2 \cdot @b \cdot @d + @s \cdot @l",
                 {"b": b_f, "d": d_f, "s": b_s, "l": l_s}, titel=T("Wirksame Fläche"),
                 referenz="nach Vorgabe", name="Wirksame Fläche unter einer Fussplatte")

    @staticmethod
    def _naht_schreiben(f: Form, fuss: Fuss, p: Protokoll, w: Zwischenwerte) -> None:
        masse = {k: w.laenge(k, k, f.mm(k)) for k in ("h", "b", "t_w", "t_f", "r")}
        if not fuss.kontakt:
            p.formel(w.laenge("U_w", "U_w", fuss.naht.umfang, stellen=0),
                     r"4 \cdot @b + 2 \cdot @h - 2 \cdot @s - \left(8 - 2 \cdot \pi\right) \cdot @r",
                     {"b": masse["b"], "h": masse["h"], "s": masse["t_w"], "r": masse["r"]},
                     titel=T("Naht rings um die Stütze"), name="Umfang eines I-Profils")
        l_V = w.laenge("l_V", "l_V", fuss.l_V, stellen=0)
        if fuss.laengs:
            p.formel(l_V, r"2 \cdot \left(@h - 2 \cdot @t - 2 \cdot @r\right)",
                     {"h": masse["h"], "t": masse["t_f"], "r": masse["r"]},
                     titel=T("Naht in der Richtung von V: beidseits des Stegs"),
                     name="Nähte am Steg eines I-Profils")
        else:
            p.formel(l_V, r"2 \cdot \left(2 \cdot @b - @s - 2 \cdot @r\right)",
                     {"b": masse["b"], "s": masse["t_w"], "r": masse["r"]},
                     titel=T("Naht in der Richtung von V: an beiden Flanschen"),
                     name="Nähte an beiden Flanschen eines I-Profils")

    @staticmethod
    def _knagge_schreiben(f: Form, k: Knagge, e: Eingaben, p: Protokoll,
                          w: Zwischenwerte) -> None:
        p.text(T("Darunter eine Knagge aus {profil}, ihr Steg in der Richtung von V, aus dem Stahl "
                 "der Platte.", profil=k.profil.name))
        h_n = w.laenge("h_n", "h_n", k.h_n)
        p.formel(h_n, r"@l - @t", {"l": e["l_K"], "t": e["t_m"]},
                 titel=T("Tiefe der Knagge im Beton, ohne den Mörtel"), referenz="nach Vorgabe",
                 name="Tiefe einer Knagge im Beton")
        p.formel(w.laenge("z_K", "z_K", k.z), r"@t + \frac{@h}{2}", {"t": e["t_m"], "h": h_n},
                 titel=T("Hebelarm bis zur Mitte des Drucks vor der Knagge"),
                 referenz="nach Vorgabe", name="Hebelarm einer Knagge")
        f_K = w.spannung("f_K", "f_{K,Rd}", k.f, stellen=2)
        p.formel(f_K, r"\min\left[@f;\ 0.6 \cdot @m\right]",
                 {"f": e["f_cd_beton"], "m": w.spannung("f_cdm", "f_{cd,m}", moertelfestigkeit(
                     e.g("f_ckm").si, e.g("eta_t_beton").si, e.g("gamma_c_beton").si), stellen=2)},
                 titel=T("Was vor der Knagge drücken darf: Beton oder Verguss, ohne Erhöhung"),
                 referenz=REFERENZ_MOERTEL, name="Druckfestigkeit vor einer Knagge")
        masse = {n: w.laenge(f"{n}_K", zeichen, k.profil.masse[n] * 1e-3)
                 for n, zeichen in (("b", "b_{K}"), ("t_w", "t_{w,K}"), ("t_f", "t_{f,K}"))}
        c_K = w.laenge("c_K", "c_K", ueberstand(masse["t_f"].groesse.si, e.g("f_yd_blech").si, k.f))
        p.formel(c_K, r"@t \cdot \sqrt{\frac{@y}{3 \cdot @f}}",
                 {"t": masse["t_f"], "y": e["f_yd_blech"], "f": f_K},
                 titel=T("So weit neben dem Steg drückt der Flansch der Knagge, elastisch"),
                 referenz="nach Vorgabe", name="Wirksamer Überstand eines Blechs")
        p.formel(w.laenge("b_eff", "b_{eff}", k.b_eff), r"\min\left[@b;\ @s + 2 \cdot @c\right]",
                 {"b": masse["b"], "s": masse["t_w"], "c": c_K},
                 titel=T("Wirksame Breite der Knagge"), referenz="nach Vorgabe",
                 name="Wirksame Breite einer Knagge")
        p.annahme(T("Die Aussparung um die Knagge ist mit dem Mörtel vergossen, und der Beton nimmt "
                    "ihre Kraft mit seiner Bewehrung auf ({stelle}).",
                    stelle=normstelle(REFERENZ_EINLEITUNG)))
