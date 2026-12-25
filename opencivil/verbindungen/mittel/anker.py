"""
opencivil/verbindungen/mittel/anker.py -- Anker im Beton, die eine Fussplatte auf Zug halten.

VERANTWORTUNG:
Wie ein Anker seinen Zug an den Beton abgibt (:class:`Verankerung`), eine Reihe
von ihnen (:class:`Ankerreihe`), was ihr Gewinde trägt
(:func:`gewinde_schreiben`) und wie lang ein gerippter Stab im Beton sein muss
(:func:`stoss_schreiben`).

DER STAHL (SIA 263:2013, Tabelle 16, (77)):
Der Zugwiderstand einer Schraube, um 25 % kleiner wie bei einer Zugstange
(6.2.1.4). Das Gewinde eines Betonstahls gehört zu keiner genormten
Festigkeitsklasse: dazu 0.85 (6.2.2.7). Seine Zugfestigkeit ist mindestens
1.05 · f_yk (SIA 262:2025, Tabelle 5, der kleinste Wert aller Sorten).

DER BETON:
Was eine Ankerschraube aus dem Beton reisst, steht weder in SIA 262 noch in
SIA 263 (6.8.2.3 verweist auf SIA 179). Nachweisbar ist ein gerippter Stab, der
mit der Bewehrung des Fundaments übergreift: l_sd = 1.2 · l_bd ≥ 15 · Ø
(SIA 262:2025, 5.2.6.6), um den Achsabstand länger, wo die Stäbe weit
auseinander liegen (5.2.6.3). Verankert wird f_yd, nicht nur die Kraft: der
Schaft muss fliessen, bevor er aus dem Beton reisst (SIA 263:2013, 6.8.2.1).
Das ist auch mehr als das 1.2-fache dessen, was sein Gewinde trägt, wie 5.2.6.6
es bei plastischen Verformungen will. Ein Haken zählt nicht: l_sd gilt für
gerade Stäbe.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from opencivil.core.berechnung import Eingaben
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert
from opencivil.nachweis import verankerung
from opencivil.verbindungen.mittel.schraube import TABELLE_2, Festigkeitsklasse, Schraubengroesse

REFERENZ_ZUG = "SIA 263:2013, Tabelle 16, (77); 6.2.1.4"
REFERENZ_ZUG_STAB = "SIA 263:2013, Tabelle 16, (77); 6.2.1.4; 6.2.2.7"
REFERENZ_STAB = "SIA 262:2025, 3.2.2.3, Tabelle 5"
REFERENZ_FLIESSEN = "SIA 263:2013, 6.8.2.1"
REFERENZ_STOSS = "SIA 262:2025, 5.2.6.6"
REFERENZ_AUSEINANDER = "SIA 262:2025, 5.2.6.3"
REFERENZ_QUER = "SIA 262:2025, 5.2.6.2"

#: Was vom Zugwiderstand einer Schraube bei einer Zugstange bleibt (6.2.1.4).
ZUGSTANGE = 0.75

#: Was dazu bei einem geschnittenen Gewinde ausserhalb der genormten Klassen bleibt (6.2.2.7).
GESCHNITTEN = 0.85

#: Zugfestigkeit zu Fliessgrenze eines Betonstahls, mindestens (SIA 262:2025, Tabelle 5).
F_T_ZU_F_Y = 1.05

#: Stosslänge zu Verankerungslänge, und wie viele Durchmesser sie mindestens hat (5.2.6.6).
STOSS, STOSS_AB = 1.2, 15.0

#: Ab diesem lichten Abstand liegen gestossene Stäbe auseinander: 50 mm oder 4 · Ø (5.2.6.3).
LICHT_BIS, LICHT_BIS_D = 0.050, 4.0


class Verankerung(Wahl):
    """Wie ein Anker seinen Zug an den Beton abgibt."""

    STOSS = ("stoss", beschriftung(T("Gerippter Stab")),
             T("Ein Betonstahl mit Gewinde, der mit der Bewehrung des Fundaments übergreift"))
    PRODUKT = ("produkt", beschriftung(T("Nach Datenblatt")),
               T("Ein Produkt mit seinem Widerstand im Beton, als Bemessungswert vom Hersteller"))
    KOPF = ("kopf", beschriftung(T("Ankerschraube")),
            T("Mit Kopf oder Ankerplatte im Beton: was der Beton hält, bleibt offen"))


@dataclass(frozen=True)
class Ankerreihe:
    """Die Anker auf einer Seite der Stütze -- auf der anderen stehen gleich viele."""

    groesse: Schraubengroesse
    verankerung: Verankerung
    n: int
    klasse: Optional[Festigkeitsklasse] = None
    """Nur bei einer Ankerschraube."""

    e: float = 0.0
    """Vom Rand der Platte in der Richtung des Moments."""

    p: float = 0.0
    """Der Abstand untereinander, quer dazu."""

    D: float = 0.0
    """Der Durchmesser eines gerippten Stabs unter seinem Gewinde."""

    l_v: float = 0.0
    """Wie tief er im Beton steckt."""

    s: float = 0.0
    """Lichter Abstand zum Stab im Fundament, an den er seinen Zug abgibt."""

    @property
    def d(self) -> float:
        return self.groesse.d * 1e-3

    @property
    def breite(self) -> float:
        """Von der ersten zur letzten Achse."""
        return (self.n - 1) * self.p

    @property
    def liegt_auseinander(self) -> bool:
        """Ob die gestossenen Stäbe weiter auseinander liegen als 50 mm oder 4 · Ø."""
        return self.s > min(LICHT_BIS, LICHT_BIS_D * self.D) + 1e-9


def gewinde_schreiben(p: Protokoll, w: Zwischenwerte, a: Ankerreihe, e: Eingaben) -> Wert:
    """Was das Gewinde eines Ankers auf Zug trägt."""
    A_s = w.flaeche("A_s", "A_s", a.groesse.A_s * 1e-6, stellen=1)
    p.wert(A_s, titel=T("Spannungsquerschnitt {groesse}", groesse=a.groesse.value),
           referenz="ISO 898-1")
    gamma = e["gamma_M2_blech"]
    if a.verankerung is Verankerung.STOSS:
        f_yk = e["f_yk_betonstahl"]
        f_u = w.spannung("f_ub", "f_{ub}", F_T_ZU_F_Y * f_yk.groesse.si)
        p.formel(f_u, r"1.05 \cdot @f", {"f": f_yk}, titel=T("Zugfestigkeit des Betonstahls, mindestens"),
                 referenz=REFERENZ_STAB, name="Zugfestigkeit eines Betonstahls")
        faktor, vorlage = GESCHNITTEN * ZUGSTANGE, r"0.85 \cdot 0.75 \cdot 0.9 \cdot \frac{@f \cdot @A}{@g}"
        name, referenz = "Zugwiderstand eines Ankers aus Betonstahl", REFERENZ_ZUG_STAB
    else:
        f_u = w.spannung("f_ub", "f_{ub}", a.klasse.f_ub * 1e6)
        p.wert(f_u, titel=T("Zugfestigkeit der Schraube, Klasse {klasse}", klasse=a.klasse.value),
               referenz=TABELLE_2)
        faktor, vorlage = ZUGSTANGE, r"0.75 \cdot 0.9 \cdot \frac{@f \cdot @A}{@g}"
        name, referenz = "Zugwiderstand einer Ankerschraube", REFERENZ_ZUG
    F = w.kraft("F_t_Rd", "F_{t,Rd}", faktor * 0.9 * f_u.groesse.si * A_s.groesse.si / gamma.groesse.si)
    p.formel(F, vorlage, {"f": f_u, "A": A_s, "g": gamma}, titel=T("Was das Gewinde eines Ankers trägt"),
             referenz=referenz, name=name)
    return F


def lichter_abstand_schreiben(p: Protokoll, w: Zwischenwerte, teilung: Wert, D: Wert) -> Wert:
    """Der lichte Abstand zweier Stösse nebeneinander, die gestossenen Stäbe gleich dick."""
    c_s = w.laenge("c_s", "c_s", teilung.groesse.si - 2.0 * D.groesse.si)
    p.formel(c_s, r"@p - 2 \cdot @D", {"p": teilung, "D": D},
             titel=T("Lichter Abstand der Stösse, beide Stäbe gleich dick"),
             referenz="SIA 262:2025, 5.2.6.4, Figur 39", name="Lichter Abstand zweier Stösse")
    return c_s


def stosslaenge_schreiben(p: Protokoll, w: Zwischenwerte, l_bd: Wert, D: Wert, titel: str) -> Wert:
    """Wie lang ein gerader Stab übergreift, der allein die Länge ``l_bd`` braucht."""
    l_sd = w.laenge("l_sd", "l_{sd}", max(STOSS * l_bd.groesse.si, STOSS_AB * D.groesse.si), stellen=0)
    p.formel(l_sd, r"\max\left[1.2 \cdot @l;\ 15 \cdot @D\right]", {"l": l_bd, "D": D}, titel=titel,
             referenz=REFERENZ_STOSS, name="Stosslänge nach Näherungsstufe 2")
    return l_sd


def stoss_schreiben(p: Protokoll, w: Zwischenwerte, a: Ankerreihe, e: Eingaben, *, c_x: float,
                    c_y: float) -> Wert:
    """Wie lang ein gerippter Stab mit der Bewehrung übergreifen muss, damit er vorher fliesst."""
    D = e["D_A"]
    l_bd = verankerung.schreiben(
        p, w, durchmesser=D, sigma_sd=e["f_yd_betonstahl"], f_ck=e["f_ck_beton"],
        c_s=lichter_abstand_schreiben(p, w, e["p_A"], D),
        c_x=w.laenge("c_x", "c_x", c_x), c_y=w.laenge("c_y", "c_y", c_y))
    l_sd = stosslaenge_schreiben(p, w, l_bd, D, T("Stosslänge mit der Bewehrung des Fundaments"))
    if not a.liegt_auseinander:
        return l_sd
    weit = w.laenge("l_sd_s", "l_{sd,s}", l_sd.groesse.si + a.s + a.D, stellen=0)
    p.formel(weit, r"@l + @s + @D", {"l": l_sd, "s": e["s_A"], "D": D},
             titel=T("Die Stäbe liegen auseinander: um ihren Achsabstand länger"),
             referenz=REFERENZ_AUSEINANDER, name="Stosslänge weit auseinander liegender Stäbe")
    return weit
