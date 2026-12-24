"""
opencivil/verbindungen/mittel/kerbe.py -- ein Träger aus Holz, am Auflager ausgeklinkt.

VERANTWORTUNG:
Was unter Querkraft von ihm übrig ist (:class:`Kerbe`), nach SIA 265:2012,
5.2.2 und Tabelle 12: neben dem Schub im Rest zählt, dass eine Ausklinkung auf
der Seite des Auflagers den Träger an ihrer Ecke quer zur Faser aufreisst.
Hält das eine Verstärkung, bekommt sie die Kraft nach Anhang D.3.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Die Grenzen der Tabelle 12 gelten hier auch mit einer Verstärkung.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from opencivil.material.holz import Holzart

TABELLE_12 = "SIA 265:2012, Tabelle 12, (58)"
REFERENZ_SCHUB = "SIA 265:2012, 5.2.2.1, (57)"
REFERENZ_QUERDRUCK = "SIA 265:2012, Tabelle 12, (60)"
REFERENZ_VERSTAERKT = "SIA 265:2012, Anhang D.3, (141)"

#: Δh_0 in Tabelle 12 in m, je Holzart -- für Laubholz nennt sie keines.
DELTA_H_0 = {Holzart.NADELHOLZ: 0.025, Holzart.BRETTSCHICHTHOLZ: 0.045}

#: Bis zu welcher Tiefe und welchem Abstand der Auflagerkraft Tabelle 12 gilt, bezogen auf h.
RESTHOEHE_AB = 0.5
ABSTAND_BIS = 0.4


@dataclass(frozen=True)
class Kerbe:
    """Eine rechtwinklige Ausklinkung am Auflager eines Trägers."""

    rolle: str
    b: float
    h: float
    tiefe: float
    c: float
    """Von der Auflagerkraft bis zur Ecke der Ausklinkung."""

    unten: bool
    """Auf der Seite des Auflagers: das reisst den Träger quer zur Faser auf."""

    verstaerkt: bool

    @property
    def h_ef(self) -> float:
        return self.h - self.tiefe

    @property
    def in_der_tabelle(self) -> bool:
        return (self.h_ef >= RESTHOEHE_AB * self.h - 1e-9 and self.c <= ABSTAND_BIS * self.h + 1e-9)

    def k_red(self, delta_h_0: float) -> float:
        a, v = self.h_ef / self.h, self.c / self.h
        return min(1.0, math.sqrt(delta_h_0 / self.h)
                   / (math.sqrt(a - a * a) + 0.8 * v * math.sqrt(1.0 / a - a * a)))

    @property
    def zuganteil(self) -> float:
        """Welcher Teil der Querkraft quer zur Faser reisst, für die Verstärkung (141)."""
        t = self.tiefe / self.h
        return 1.3 * (3.0 * t ** 2 - 2.0 * t ** 3)
