"""
opencivil/verbindungen/fuge.py -- woraus eine Fuge zwischen zwei Betonen für ihre Nachweise besteht.

VERANTWORTUNG:
Ein Streifen einer Fuge mit den Stäben, die quer durch sie gehen
(:class:`Fuge`), und was N und M in ihm bewirken (:func:`gleichgewicht`).

DAS MODELL (nach Vorgabe, nicht nachgeschlagen):
Der Beton drückt in einem Block am Rand, mit f = 0.5 · f_cd, und zieht nie;
auf der anderen Seite zieht eine Lage der Stäbe, mit höchstens 0.8 · f_yd: die
Abminderungen für Fugen in zusammengesetzten Bauteilen (SIA 262:2025,
4.3.4.3.1). Hält der Druck das Moment allein, ziehen die Stäbe nichts; zieht N
so stark, dass nichts mehr drückt, ziehen beide Lagen. Gedrückte Stäbe zählen
nicht.

EINHEITEN:
SI-Basis, für den ganzen Streifen.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import NamedTuple, Optional

from opencivil.core.sprache import T, beschriftung
from opencivil.core.wahl import Wahl
from opencivil.stuetzmauer.fugen import Fugenflaeche

#: Womit f_yd in einer Fuge zählt (SIA 262:2025, 4.3.4.3.1).
K_F = 0.8

#: Unter dieser Kraft wirkt nichts, N.
NICHTS = 1e-6


class Stablage(Wahl):
    """Wo die Stäbe in der Dicke stehen."""

    BEIDSEITS = ("beidseits", beschriftung(T("An beiden Seiten")),
                 T("Zwei Lagen, je eine an jeder Seite, beide gleich"))
    MITTE = "mitte", beschriftung(T("In der Mitte")), T("Eine Lage in der Mitte der Dicke")


class Stabende(Wahl):
    """Wie die Stäbe unter der Fuge enden."""

    HAKEN = ("haken", beschriftung(T("Mit Haken")),
             T("Am Ende abgebogen: das spart 15 Durchmesser Länge"))
    GERADE = "gerade", beschriftung(T("Gerade")), T("Ohne Haken: die ganze Länge muss gerade Platz haben")


@dataclass(frozen=True)
class Staebe:
    """Die Stäbe quer durch die Fuge, Masse in m."""

    D: float
    s: float
    """Der Abstand von Stab zu Stab in einer Lage."""

    lage: Stablage
    c: float
    """Die Überdeckung zur Seite; in der Mitte bis zum Rand."""

    l_u: float
    """Wie weit sie unter der Fuge reichen."""

    l_o: float
    """Wie weit sie über der Fuge reichen."""

    ende: Stabende

    @property
    def lagen(self) -> int:
        return 2 if self.lage is Stablage.BEIDSEITS else 1


@dataclass(frozen=True)
class Fuge:
    """Die Bausteine eines Streifens, für alle Kombinationen dieselben."""

    b: float
    d: float
    flaeche: Fugenflaeche
    f_c: float
    """Was der Beton in der Fuge drückt, k_c · f_cd des schwächeren."""

    staebe: Optional[Staebe]
    f_s: float
    """Was die Stäbe ziehen, k_f · f_yd -- null ohne Stäbe."""

    gestossen: bool
    """Ob die Stäbe über der Fuge mit anderen übergreifen, statt für sich verankert zu sein."""

    plastisch: bool
    """Ob der Stoss mehr halten muss, weil der Stahl dort fliessen könnte."""

    @property
    def A_1(self) -> float:
        """Die Stäbe einer Lage."""
        s = self.staebe
        return 0.0 if s is None else math.pi * s.D ** 2 / 4.0 * self.b / s.s

    @property
    def A_s(self) -> float:
        return 0.0 if self.staebe is None else self.staebe.lagen * self.A_1

    @property
    def z_s(self) -> float:
        """Von der Mitte der Dicke zu einer Lage."""
        s = self.staebe
        return 0.0 if s is None or s.lagen == 1 else self.d / 2.0 - s.c - s.D / 2.0

    @property
    def d_s(self) -> float:
        """Vom gedrückten Rand zu den Stäben, die ziehen -- ohne Stäbe die Mitte."""
        return self.d / 2.0 + self.z_s


class Fugenwirkung(NamedTuple):
    """Was eine Kombination im Streifen bewirkt."""

    N: float
    V: float
    M: float
    Z: Optional[float]
    """Was die Stäbe für N und M zusammen ziehen -- ``None``, wo die Fuge N und M nicht trägt."""

    x: float
    """Wie breit die Fuge drückt: nur dort haften die Betone aneinander."""

    @property
    def P(self) -> float:
        """Der Druck, positiv."""
        return -self.N

    @property
    def offen(self) -> bool:
        """Ob N so zieht, dass nirgends mehr etwas drückt."""
        return self.Z is not None and self.Z > NICHTS and self.x <= 0.0


def gleichgewicht(f: Fuge, N: float, V: float, M: float) -> Fugenwirkung:
    """Wie sich N und M auf Beton und Stäbe verteilen, so breit gedrückt wie möglich -- ``M`` nie negativ."""
    P, k, F_1 = -N, f.b * f.f_c, f.A_1 * f.f_s
    nie = Fugenwirkung(N, V, M, None, 0.0)
    if P < -NICHTS and M <= -P * f.z_s + NICHTS:
        je_lage = -P if f.z_s <= 0.0 else (-P + M / f.z_s) / 2.0
        return Fugenwirkung(N, V, M, -P, 0.0) if je_lage <= F_1 * (1.0 + 1e-9) else nie
    if M <= NICHTS:
        return Fugenwirkung(N, V, M, 0.0, f.d) if P <= k * f.d else nie
    if P > NICHTS:
        x = f.d - 2.0 * M / P
        if x > 0.0 and k * x >= P:
            return Fugenwirkung(N, V, M, 0.0, x)
    wurzel = f.d_s ** 2 - 2.0 * (M + P * f.z_s) / k
    if wurzel < 0.0:
        return nie
    x = f.d_s - math.sqrt(wurzel)
    Z = k * x - P
    return Fugenwirkung(N, V, M, Z, x) if 0.0 <= Z <= F_1 * (1.0 + 1e-9) else nie

