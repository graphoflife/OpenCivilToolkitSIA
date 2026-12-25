"""
opencivil/verbindungen/mittel/querdruck.py -- was Holz quer zur Faser und an seiner Stirn drücken darf.

VERANTWORTUNG:
Eine Fläche, die quer zur Faser gedrückt wird (:class:`Druckflaeche`), und was
sie trägt, nach einem der beiden Verfahren der SIA 265:2012:

- :class:`Verfahren` ``TABELLE``: (11) mit den Werten der Tabellen 6 und 7, die
  mit einem Vorholz oder an einem Endauflager höher sind;
- ``ANHANG_C``: (137) bis (139) mit den Werten der Tabellen 45 und 46, einer
  Fläche, die in der Faser bis 30 mm weiter reicht, und dem Beiwert k_c,90.

Dazu die Stirn einer Stütze (:class:`Stirnflaeche`): gegen Holz trägt sie das
0.8-Fache ihrer Druckfestigkeit (6.9.1.1), gegen Stahl oder Beton die ganze
(6.9.1.3).

NACH VORGABE, NICHT NACHGESCHLAGEN:
Eine Schwelle, die an ihrem Ende gedrückt wird, bekommt den allgemeinen Wert:
die Zeile «Endauflagerung» gilt hier nur für das Auflager eines Trägers.

EINHEITEN:
SI-Basis; die Tafeln in N/mm².
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, NamedTuple, Optional, Tuple

from opencivil.core.sprache import T, beschriftung
from opencivil.core.wahl import Wahl
from opencivil.material.holz import HOLZSORTEN, Holzart

TABELLE_6 = "SIA 265:2012, Tabelle 6"
TABELLE_7 = "SIA 265:2012, Tabelle 7"
TABELLE_45 = "SIA 265:2012, Tabelle 45"
TABELLE_46 = "SIA 265:2012, Tabelle 46"
REFERENZ_QUER = "SIA 265:2012, 4.2.2.2, (11)"
REFERENZ_ANHANG = "SIA 265:2012, Anhang C, (137)"
REFERENZ_FLAECHE = "SIA 265:2012, Anhang C, (138)"
REFERENZ_LAENGE = "SIA 265:2012, Anhang C, (139)"
REFERENZ_BEIWERT = "SIA 265:2012, Anhang C"
REFERENZ_STIRN = "SIA 265:2012, 6.9.1.1"
REFERENZ_STIRN_STEIF = "SIA 265:2012, 6.9.1.3"

#: So viel Vorholz braucht es beidseits für den höheren Wert der Tabellen 6 und 7, m.
VORHOLZ_AB = 0.100

#: So weit reicht die wirksame Fläche in der Faser höchstens über die Kontaktfläche hinaus, m.
UEBERSTAND = 0.030

#: Was die Stirn eines Holzes trägt, das gegen Holz stösst, bezogen auf f_c,0,d.
STIRN = 0.8


class Verfahren(Wahl):
    """Womit der Querdruck gerechnet wird -- beide stehen in der Norm."""

    TABELLE = ("tabelle", beschriftung(T("Mit den Tabellen 6 und 7")),
               T("Die Kontaktfläche mit einer Festigkeit, die vom Vorholz abhängt"))
    ANHANG_C = ("anhang_c", beschriftung(T("Mit dem Anhang C")),
                T("Eine Fläche, die in der Faser bis 30 mm weiter reicht, mit einem Beiwert"))


class Eindrueckung(Wahl):
    """Ob sich das Holz sichtbar eindrücken darf."""

    KLEIN = ("klein", beschriftung(T("Klein halten")), T("Mit den gewöhnlichen Werten"))
    GROESSER = ("groesser", beschriftung(T("Darf grösser sein")),
                T("Mit den höheren Werten: nur, wo nachgewiesen ist, dass grössere Eindrückungen "
                  "dem Tragwerk nicht schaden"))


class Tafelwerte(NamedTuple):
    """f_c,90,d einer Sorte in N/mm²; wo es keinen höheren gibt, steht derselbe."""

    vorholz: float
    vorholz_groesser: float
    ende: float
    ende_groesser: float
    anhang: float
    """Tabelle 45 oder 46."""


#: Neben dem allgemeinen Wert, den das Material selbst hat, je Sorte die übrigen.
TAFEL: Dict[str, Tafelwerte] = {
    "C16": Tafelwerte(2.0, 2.6, 1.5, 2.6, 1.3),
    "C24": Tafelwerte(2.3, 2.9, 1.8, 2.9, 1.5),
    "C30": Tafelwerte(2.7, 3.3, 2.0, 3.3, 1.7),
    "D30": Tafelwerte(7.0, 7.0, 5.3, 5.3, 4.9),
    "GL24k": Tafelwerte(2.5, 4.0, 2.5, 4.0, 1.5),
    "GL24h": Tafelwerte(2.5, 4.0, 2.5, 4.0, 1.7),
    "GL28k": Tafelwerte(2.7, 4.3, 2.7, 4.3, 1.7),
    "GL28h": Tafelwerte(2.7, 4.3, 2.7, 4.3, 1.8),
    "GL32k": Tafelwerte(2.8, 4.4, 2.8, 4.4, 1.8),
    "GL32h": Tafelwerte(2.8, 4.4, 2.8, 4.4, 2.0),
    "GL36k": Tafelwerte(3.0, 4.7, 3.0, 4.7, 2.0),
    "GL36h": Tafelwerte(3.0, 4.7, 3.0, 4.7, 2.2),
}


@dataclass(frozen=True)
class Druckflaeche:
    """Wo ein Holz quer zur Faser gedrückt wird."""

    rolle: str
    ort: str
    b: float
    """Quer zur Faser."""

    l: float
    """Längs der Faser."""

    vorholz: Tuple[float, ...]
    """Wie weit das Holz links und rechts weitergeht, in der Faser -- wo es weit genug ist, fehlt die Seite."""

    l_1: float
    """Der lichte Abstand zur nächsten Kontaktfläche -- nur für den Anhang C."""

    h: float
    auflager: bool
    """Ob das Holz als Träger aufliegt oder belastet ist -- sonst liegt es wie eine Schwelle auf."""

    traegerende: bool = False
    """Ob hier ein Träger endet: dann gilt ohne Vorholz der Wert für Endauflager."""

    # -- Tabellen 6 und 7 ---------------------------------------------------

    @property
    def mit_vorholz(self) -> bool:
        return min(self.vorholz) >= VORHOLZ_AB - 1e-9

    def tafelwert(self, sorte: str, groesser: bool) -> Optional[float]:
        """f_c,90,d für diese Lage in N/mm² -- ``None``: der allgemeine des Materials gilt."""
        t = TAFEL[sorte]
        if self.mit_vorholz:
            return t.vorholz_groesser if groesser else t.vorholz
        if self.traegerende:
            return t.ende_groesser if groesser else t.ende
        return None

    # -- Anhang C -----------------------------------------------------------

    @property
    def l_ef(self) -> float:
        """Die Länge, die mitträgt (139): beidseits kommt dazu, was Vorholz und Nachbar zulassen."""
        rest = min(UEBERSTAND, self.l, self.l_1 / 2.0)
        return self.l + sum(min(v, rest) for v in self.vorholz) + (2 - len(self.vorholz)) * rest

    @property
    def weit(self) -> bool:
        """Ob die nächste Kontaktfläche weit genug weg ist, dass k_c,90 über eins sein darf."""
        return self.l_1 >= 2.0 * self.h - 1e-9

    def k_c90(self, art: Holzart, groesser: bool) -> float:
        if not groesser or not self.weit or art is Holzart.LAUBHOLZ:
            return 1.0
        brettschicht = art is Holzart.BRETTSCHICHTHOLZ
        return (1.75 if brettschicht else 1.5) if self.auflager else (1.5 if brettschicht else 1.25)


@dataclass(frozen=True)
class Stirnflaeche:
    """Die Stirn einer Stütze, die gegen ein Holz stösst."""

    rolle: str
    ort: str
    b: float
    l: float


def tabelle_von(sorte: str, anhang: bool) -> str:
    """Die Tabelle, aus der f_c,90,d einer Sorte kommt."""
    if HOLZSORTEN[sorte].art is Holzart.BRETTSCHICHTHOLZ:
        return TABELLE_46 if anhang else TABELLE_7
    return TABELLE_45 if anhang else TABELLE_6
