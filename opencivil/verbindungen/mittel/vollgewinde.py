"""
opencivil/verbindungen/mittel/vollgewinde.py -- schräge Vollgewindeschrauben, in ihrer Achse belastet.

VERANTWORTUNG:
Was eine Schraube im Holz auf Ausziehen und Eindrücken trägt (:func:`f_ax_k`,
:func:`f_v_alpha`), ihre Mindestabstände (:class:`Gewindegroesse`) und wie sich
Querkraft und Normalkraft auf die Schrauben einer Fuge verteilen
(:class:`Schraubenanschluss`): gekreuzt als Fachwerk aus Zug- und
Druckschrauben, oder alle auf Zug und der Rest über den Druck in der Fuge. Nach
SIA 265:2012, 6.5.3.

DIE GRUPPE:
n Schrauben tragen n^0.9-mal so viel wie eine, (103). Verschieden belastete
Schrauben stehen darum je gegen n^-0.1 des Widerstands einer einzigen; n zählt
alle Schrauben der Verbindung, auch die gekreuzten der anderen Richtung.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Die Norm nennt keinen Abstand für Schrauben, die sich kreuzen: es gilt der für
gleich gerichtete. Kleinere kommen aus dem Datenblatt.

EINHEITEN:
SI-Basis; die Gleichungen der Norm in mm und N/mm².
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import NamedTuple, Optional, Tuple

from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl

REFERENZ_GRUPPE = "SIA 265:2012, 6.5.3.5, (103)"
REFERENZ_FESTIGKEIT = "SIA 265:2012, 6.5.3.6, (104)"
REFERENZ_AUSZIEHEN = "SIA 265:2012, 6.5.3.7, (106)"
REFERENZ_ABSTAENDE = "SIA 265:2012, Tabelle 36"
REFERENZ_GEWINDE = "SIA 265:2012, 6.5.3.4"
REFERENZ_HIRNHOLZ = "SIA 265:2012, 6.5.3.1"
REFERENZ_VERSAGEN = "SIA 265:2012, 6.5.3.2"

#: Der Beiwert k_α in (104): er enthält γ_M und η_M.
K_ALPHA = 0.62

#: Der Exponent, um den eine Gruppe weniger trägt als ihre Schrauben einzeln.
GRUPPE = -0.1

#: Ab welchem Winkel zwischen Kraft und Faser (104) gilt, in Grad.
WINKEL_AB = 30.0

#: Durch das Hirnholz: so viel Gewinde braucht es mindestens, in m und mal d.
HIRNHOLZ_AB, HIRNHOLZ_D = 0.100, 8.0


class Gewindegroesse(Wahl):
    """Der Nenndurchmesser einer Vollgewindeschraube -- (106) gilt von 6 bis 12 mm."""

    D6 = ("6", "⌀6")
    D8 = ("8", "⌀8")
    D10 = ("10", "⌀10")
    D12 = ("12", "⌀12")

    @property
    def d(self) -> float:
        """In mm."""
        return float(self.value)

    @property
    def abstand(self) -> float:
        """a_1 der Tabelle 36 in m: rechtwinklig zu den Schrauben, in einer Ebene längs der Faser."""
        return 7e-3 * self.d

    @property
    def ende(self) -> float:
        """a_1,CG: vom Hirnholz bis zum Schwerpunkt des Gewindes, m."""
        return 10e-3 * self.d

    @property
    def rand(self) -> float:
        """a_2,CG: vom Rand bis zum Schwerpunkt des Gewindes, m."""
        return 4e-3 * self.d

    @property
    def dicke(self) -> float:
        """Ab welcher Holzdicke die Tabelle 36 gilt, m."""
        return 12e-3 * self.d

    @property
    def gewinde_ab(self) -> float:
        """Das kürzeste Gewinde auf der Seite der Spitze, m."""
        return 6e-3 * self.d

    @property
    def im_hirnholz_ab(self) -> float:
        """Das kürzeste Gewinde in einem Holz, in das sie durch das Hirnholz geht, m."""
        return max(HIRNHOLZ_AB, HIRNHOLZ_D * self.d * 1e-3)


def f_ax_k(d: float, l: float, rho_k: float) -> float:
    """(106), rechtwinklig zur Faser, N/mm² -- d und l in mm, ρ_k in kg/m³."""
    return 0.52 * d ** -0.5 * l ** -0.1 * rho_k ** 0.8 * min(d / 8.0, 1.0)


def f_v_alpha(f_ax: float, alpha: float) -> float:
    """(104), N/mm² -- ``alpha`` zwischen Schraube und Faser in Grad, ab 30°."""
    a = math.radians(alpha)
    return K_ALPHA * f_ax / (math.pi * (math.sin(a) ** 2 + 1.2 * math.cos(a) ** 2))


@dataclass(frozen=True)
class Gewinde:
    """Das Stück jeder Schraube in einem der beiden Hölzer."""

    rolle: str
    ort: str
    laenge: str
    """Wie das Feld der Vorgaben heisst, das ``l`` angibt."""

    l: float
    zur_faser: float
    """Der Winkel zwischen Schraube und Faser, Grad."""

    hoehe: str
    """Wie das Feld der Höhe dieses Holzes heisst."""

    h: float
    oben: float
    """Von der Oberkante des Holzes bis zum obersten Schwerpunkt eines Gewindes, m."""

    unten: float
    """Von der Unterkante bis zum untersten."""


class Eigenwiderstand(NamedTuple):
    """Was die Schraube selbst aushält, als Bemessungswerte aus ihrem Datenblatt, N."""

    zug: float
    knicken: float
    quelle: str


class Schraegkraefte(NamedTuple):
    """Was eine Kombination in der Fuge bewirkt, N."""

    V: float
    N: float
    zugschraube: float
    """In einer Schraube, die unter V nach unten Zug bekommt -- negativ: Druck."""

    druckschraube: float
    """In einer, die sie kreuzt -- null, wo es keine gibt."""

    kontakt: float
    """Was die Hölzer aneinander drückt; negativ, wo es sie trennte."""

    @property
    def zug(self) -> float:
        """Der grösste Zug in einer Schraube."""
        return max(self.zugschraube, self.druckschraube, 0.0)

    @property
    def druck(self) -> float:
        return max(-self.zugschraube, -self.druckschraube, 0.0)


@dataclass(frozen=True)
class Schraubenanschluss:
    """Ein Nebenträger, der stirnseitig mit schrägen Schrauben an einem Hauptträger hängt."""

    d: float
    alpha: float
    """Wie steil die Schrauben gegen die Achse des Nebenträgers stehen, rad."""

    je_richtung: int
    """Wie viele Schrauben gleich gerichtet sind."""

    gekreuzt: bool
    gewinde: Tuple[Gewinde, Gewinde]
    """Im Nebenträger, dann im Hauptträger."""

    kontakt: Tuple[float, float]
    """Die Fläche, auf der die Hölzer aneinander drücken, wo die Schrauben nur ziehen: b und h, m."""

    verstaerkt: bool
    eigen: Optional[Eigenwiderstand]
    """``None``: gerechnet ist nur nach der Norm."""

    @property
    def n(self) -> int:
        """Alle Schrauben der Verbindung."""
        return self.je_richtung * (2 if self.gekreuzt else 1)

    def kraefte(self, V: float, N: float) -> Schraegkraefte:
        """V nach unten positiv am Nebenträger, N als Zug positiv."""
        n, hoch, quer = self.je_richtung, math.sin(self.alpha), math.cos(self.alpha)
        if self.gekreuzt:
            aus_V, aus_N = V / (2.0 * n * hoch), N / (2.0 * n * quer)
            return Schraegkraefte(V, N, aus_V + aus_N, aus_N - aus_V, 0.0)
        return Schraegkraefte(V, N, V / (n * hoch), 0.0, V * quer / hoch - N)


#: Warum eine Verbindung nur aus Zugschrauben etwas nicht trägt.
HEBT_AB = T("Die Querkraft hebt den Nebenträger an: Schrauben, die alle auf Zug stehen, halten nur nach "
            "unten. Gekreuzte Schrauben tragen in beide Richtungen.")
KLAFFT = T("Der Zug zieht die Hölzer auseinander: Schrauben, die alle auf Zug stehen, brauchen Druck in der "
           "Fuge. Gekreuzte Schrauben tragen auch Zug.")
