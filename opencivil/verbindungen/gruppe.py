"""
opencivil/verbindungen/gruppe.py -- ein Schraubenbild: wo die Schrauben stehen und wie sie sich die Kraft teilen.

Stabdübel sind hier dasselbe wie Schrauben.

VERANTWORTUNG:
Ein rechteckiges Bild aus Reihen und Spalten (:class:`Schraubenbild`) und
die Verteilung von N, V und M auf seine Schrauben (:meth:`~Schraubenbild.kraefte`).

DIE VERTEILUNG:
Elastisch um den Schwerpunkt: N und V zu gleichen Teilen, M nach dem Abstand
r_i, F_i = M · r_i / Σ r². Die SIA 263 verlangt ein Gleichgewicht (6.6.3.1),
nennt aber kein Verfahren; dieses ist üblich und liegt auf der sicheren Seite
(nach Vorgabe, nicht nachgeschlagen; Benutzer, 2026-12-22).

ACHSEN:
x in Richtung von N, vom tragenden Bauteil weg, z nach oben, der Ursprung im
Schwerpunkt. Die Kräfte sind die, welche der angeschlossene Träger auf die
Schrauben ausübt: V drückt sie nach unten, in -z. M ist das Moment im Träger
an dieser Stelle, positiv mit Zug unten, wie V es am Hebelarm rechts vom
Gelenk macht. Reihen liegen übereinander, längs z, Spalten nebeneinander,
längs x.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, NamedTuple, Tuple

from opencivil.core.einheiten import groesstes


class Schnittkraefte(NamedTuple):
    """Was in einem Schnitt wirkt: N als Zug positiv, V und M, N und Nm."""

    N: float
    V: float
    M: float


class Schraubenkraft(NamedTuple):
    """Eine Schraube und was sie bekommt."""

    x: float
    z: float
    F_x: float
    F_z: float

    @property
    def F(self) -> float:
        return math.hypot(self.F_x, self.F_z)


@dataclass(frozen=True)
class Schraubenbild:
    """``reihen`` Schrauben längs V im Abstand ``p_1``, ``spalten`` längs N im Abstand ``p_2``."""

    reihen: int
    spalten: int
    p_1: float
    p_2: float

    @property
    def anzahl(self) -> int:
        return self.reihen * self.spalten

    @property
    def hoehe(self) -> float:
        """Zwischen den äussersten Reihen."""
        return (self.reihen - 1) * self.p_1

    @property
    def breite(self) -> float:
        """Zwischen den äussersten Spalten."""
        return (self.spalten - 1) * self.p_2

    def punkte(self) -> List[Tuple[float, float]]:
        """Die Orte (x, z), Spalte um Spalte von oben nach unten."""
        return [(i * self.p_2 - self.breite / 2.0, self.hoehe / 2.0 - j * self.p_1)
                for i in range(self.spalten) for j in range(self.reihen)]

    @property
    def I_p(self) -> float:
        """Die Summe der Abstandsquadrate Σ r², m²."""
        return sum(x * x + z * z for x, z in self.punkte())

    def kraefte(self, s: Schnittkraefte) -> List[Schraubenkraft]:
        """Je Schraube ihre Kraft -- siehe Dateikopf."""
        n = self.anzahl
        je_r = s.M / self.I_p if s.M else 0.0
        return [Schraubenkraft(x, z, s.N / n - je_r * z, -s.V / n + je_r * x)
                for x, z in self.punkte()]

    def groesste(self, s: Schnittkraefte) -> Schraubenkraft:
        """Die Schraube mit der grössten Kraft."""
        return groesstes(self.kraefte(s), lambda k: k.F)
