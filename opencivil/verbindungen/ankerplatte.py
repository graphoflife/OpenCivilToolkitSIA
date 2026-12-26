"""
opencivil/verbindungen/ankerplatte.py -- woraus eine Ankerplatte für ihre Nachweise besteht.

VERANTWORTUNG:
Das angeschweisste Blech mit seinen Nähten wie an jedem Blech
(:class:`~opencivil.verbindungen.bausteine.Bausteine`), dazu die Platte, ihre
Kopfbolzen und der Beton (:class:`Ankerplatte`), und wie sich V, N und das Moment
aus der Ausmitte auf Bolzen und Druck verteilen (:func:`gleichgewicht`).

DAS MODELL (nach Vorgabe, nicht nachgeschlagen):
Die Platte dreht sich um das Ende des Blechs auf der einen Seite. Dort drückt ein
Streifen: so breit wie das Blech und beidseits so weit, wie die Platte elastisch
trägt, und von dort zur Mitte hin so hoch, wie es das Gleichgewicht braucht, mit
f_cd. Auf der anderen Seite zieht eine Reihe Bolzen. Drückt nichts, ziehen beide
Reihen. V teilen sich alle Bolzen; Reibung zählt nicht.

SEITEN:
Zeigt V nach unten, zieht es oben und drückt es unten; der untere Rand des Betons
ist dann der, zu dem V hin drückt. Zeigt V nach oben, ist es umgekehrt.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import NamedTuple, Optional, Tuple

from opencivil.verbindungen.bausteine import Bausteine
from opencivil.verbindungen.gruppe import Schnittkraefte
from opencivil.verbindungen.mittel.kopfbolzen import Betonrand, Bolzenbild


@dataclass(frozen=True, kw_only=True)
class Ankerplatte(Bausteine):
    """Die Bausteine einer Ankerplatte mit zwei Reihen Kopfbolzen."""

    bolzen: Bolzenbild
    rand: Betonrand
    m: float
    """Vom Blech zu den nächsten Bolzen: so weit kragt die Platte aus."""

    hebel: float
    """Die Hebelarme der Bolzen einer Seite, zusammengezählt."""

    b_t: float
    """Wie breit die Platte neben dem Blech den Zug einer Reihe trägt."""

    c: float
    """Wie weit die Platte neben dem Blech noch drückt."""

    b_c: float
    """Wie breit der gedrückte Streifen ist."""

    r_c: float
    """Von der Mitte der Platte bis zum äusseren Ende des Drucks."""

    f_cd: float


class Plattenkraefte(NamedTuple):
    """Was eine Kombination in der Platte und an ihrem Blech bewirkt."""

    N: float
    V: float
    """Ohne Vorzeichen; wohin es zeigt, sagt :attr:`nach_unten`."""

    M: float
    """Aus der Ausmitte von V."""

    nach_unten: bool
    T: float
    """Der Zug der stärker gezogenen Reihe."""

    T_2: float
    """Der Zug der anderen Reihe -- null, wo dort die Platte drückt."""

    C: float
    y: float
    """Wie hoch der gedrückte Streifen ist."""

    y_max: float
    """Wie hoch er höchstens sein darf."""

    schrauben: Tuple[Schnittkraefte, ...] = ()

    @property
    def geht_auf(self) -> bool:
        """Ob der Druck Platz hat."""
        return math.isfinite(self.y)

    @property
    def naht(self) -> Schnittkraefte:
        return Schnittkraefte(self.N, self.V, self.M)

    @property
    def schnitte(self) -> Tuple[Schnittkraefte, ...]:
        return (self.naht,)

    @property
    def zug(self) -> float:
        """Der Zug aller Bolzen zusammen."""
        return self.T + self.T_2

    @property
    def e_N(self) -> float:
        """Wie weit neben der Mitte beider Reihen ihr Zug wirkt."""
        return self.M / self.N if self.T_2 > 0.0 else 0.0


def _druckhoehe(b: Ankerplatte, R: float) -> Optional[float]:
    """Aus F · y · (D − y/2) = R, mit D vom Zug bis zum äusseren Ende des Drucks -- ``None``: es geht nicht auf."""
    D = b.bolzen.p / 2.0 + b.r_c
    unter_wurzel = D ** 2 - 2.0 * R / (b.f_cd * b.b_c)
    return None if unter_wurzel < 0.0 else D - math.sqrt(unter_wurzel)


def gleichgewicht(b: Ankerplatte, V: float, N: float, e: float) -> Plattenkraefte:
    """Wie sich eine Kombination verteilt -- ``N`` als Zug positiv."""
    M, z_t, unten = abs(V) * e, b.bolzen.p / 2.0, V >= 0.0
    if M <= N * z_t:
        return Plattenkraefte(N, abs(V), M, unten, N / 2.0 + M / (2.0 * z_t), N / 2.0 - M / (2.0 * z_t), 0.0, 0.0,
                              b.r_c)
    y = _druckhoehe(b, M - N * z_t)
    if y is None:
        return Plattenkraefte(N, abs(V), M, unten, math.nan, 0.0, math.nan, math.inf, b.r_c)
    C = b.f_cd * b.b_c * y
    if C + N > 0.0:
        return Plattenkraefte(N, abs(V), M, unten, C + N, 0.0, C, y, b.r_c)
    # Der Druck hält das Moment allein: seine Mitte liegt dort, wo N und M zusammen wirken.
    return Plattenkraefte(N, abs(V), M, unten, 0.0, 0.0, -N, -N / (b.f_cd * b.b_c), 2.0 * (b.r_c + M / N))
