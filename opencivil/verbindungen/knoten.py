"""
opencivil/verbindungen/knoten.py -- woraus ein geschweisster Rahmenknoten für seine Nachweise besteht.

VERANTWORTUNG:
Was jeder Flansch des Trägers an der Stütze trägt (:class:`Stelle`), was dazu
der Steg, das Schubfeld und die Nähte (:class:`Knoten`), und wie sich N, V und
M darauf verteilen (:meth:`Knoten.wirkung`). Davon lesen die Nachweise
(:mod:`.nachweise_knoten`).

DAS MODELL (SIA 263:2013, 6.6.2):
Das Moment geht als Kräftepaar durch die beiden Flansche und mit dem Teil, den
der Steg elastisch trägt. N geht je zur Hälfte durch die Flansche, V durch den
Steg. Wie viel vom Moment der Steg nimmt, steht im gleichen Verhältnis zu
seinem Widerstand wie M zu M_Rd: so ist jeder Teil gleich stark ausgenützt.

DAS SCHUBFELD (6.6.3):
Das Kräftepaar M/z, dazu N/2: so viel ist es höchstens, wenn die Stütze über
oder unter dem Knoten keine Querkraft hat. Die Querkraft der Stütze selbst
entlastet das Schubfeld in der Regel; abgezogen wird sie nicht (nach Vorgabe).

EINHEITEN:
SI-Basis; N als Zug positiv, M mit Zug unten positiv.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import NamedTuple, Optional, Tuple

from opencivil.stahlbau.schub import Schubwiderstand
from opencivil.verbindungen.bausteine import Nahtpaar
from opencivil.verbindungen.gruppe import Schnittkraefte
from opencivil.verbindungen.mittel.krafteinleitung import Ausweichen, Rippenknicken


@dataclass(frozen=True)
class Stelle:
    """Wo ein Flansch des Trägers auf die Stütze trifft, und was dort trägt, N."""

    kurz: str
    """Der Index -- leer, wo beide Flansche gleich viel tragen."""

    b_w: float
    """Die Breite, auf der der Steg der Stütze mitträgt."""

    F_w: float
    """Was er dort trägt, mit den Rippen zusammen."""

    b_f: float
    """Die Breite, auf der der Flansch des Trägers mitträgt."""

    F_f: float
    druck: Tuple[Optional[Ausweichen], Optional[Rippenknicken]]
    """Wann der Steg ausweicht oder, mit Rippen, wann sie knicken."""

    @property
    def F_D(self) -> float:
        """Was unter Druck stabil bleibt."""
        frei, rippe = self.druck
        return rippe.N if rippe else frei.F

    def H(self, druck: bool) -> float:
        """Was der Flansch hier überträgt."""
        return min(self.F_w, self.F_f, *([self.F_D] if druck else []))


class Knotenkraefte(NamedTuple):
    """Was eine Kombination im Knoten bewirkt, N und Nm."""

    N: float
    V: float
    M: float
    M_Rd: float
    """Der Biegewiderstand mit diesem N -- null, wo N allein schon zu viel ist."""

    M_w: float
    """Der Teil des Moments im Steg des Trägers."""

    H: float
    """Die Kraft im stärker belasteten Flansch."""

    V_Kn: float
    """Der Schub im Schubfeld."""

    @property
    def naht(self) -> Schnittkraefte:
        """Was die Naht am Steg des Trägers überträgt."""
        return Schnittkraefte(0.0, self.V, self.M_w)


@dataclass(frozen=True)
class Flanschnaht:
    """Kehlnähte an einem Flansch des Trägers, aussen durchgehend, innen neben Steg und Ausrundung."""

    b: float
    """Die Breite, auf der er mitträgt: so lang zählt eine Naht höchstens."""

    t_w: float
    r: float

    @property
    def laenge(self) -> float:
        return 2.0 * self.b - self.t_w - 2.0 * self.r


@dataclass(frozen=True)
class Rippe:
    """Ein Rippenpaar und seine Nähte."""

    A: float
    """Was von beiden am Flansch der Stütze aufsteht."""

    anteil: float
    """Welchen Teil einer Flanschkraft das Paar nimmt -- den Rest der Steg."""

    l_f: float
    """Die Länge einer Naht am Flansch der Stütze."""

    l_w: float
    """Die am Steg."""


@dataclass(frozen=True)
class Stegbleche:
    """Bleche, auf den Steg der Stütze geschweisst."""

    n: int
    t: float
    b: float
    V: float
    """Was sie zum Schubfeld beitragen."""


@dataclass(frozen=True)
class Knoten:
    """Was ein Rahmenknoten trägt."""

    z: float
    """Zwischen den Achsen der Flansche des Trägers."""

    M_w: float
    """Was der Steg des Trägers vom Moment trägt."""

    oben: Stelle
    unten: Stelle
    schub: Schubwiderstand
    """Der Steg der Stütze, in mm und N/mm²."""

    V_S: float
    """Was er im Schubfeld trägt."""

    naht: Nahtpaar
    """Die Naht am Steg des Trägers."""

    flanschnaht: Optional[Flanschnaht] = None
    """Ohne, wo die Flansche durchgeschweisst sind."""

    rippe: Optional[Rippe] = None
    bleche: Optional[Stegbleche] = None

    @property
    def V_Rd(self) -> float:
        return self.V_S + (self.bleche.V if self.bleche else 0.0)

    @property
    def stellen(self) -> Tuple[Stelle, ...]:
        """Je verschiedene Stelle eine."""
        return (self.unten,) if self.oben.kurz == self.unten.kurz else (self.oben, self.unten)

    def flansche(self, M: float) -> Tuple[Stelle, Stelle]:
        """Der gezogene und der gedrückte Flansch unter ``M``."""
        return (self.unten, self.oben) if M > 0.0 else (self.oben, self.unten)

    def fuer_das_moment(self, N: float, M: float) -> Tuple[float, float]:
        """Was dem gezogenen und dem gedrückten Flansch bleibt, nachdem jeder die Hälfte von N hat."""
        zug, druck = self.flansche(M)
        return zug.H(False) - N / 2.0, druck.H(True) + N / 2.0

    def ohne_moment(self, N: float) -> float:
        """Was der schwächere Flansch trägt, wenn nur ``N`` wirkt."""
        return min(s.H(N < 0.0) for s in (self.oben, self.unten))

    def M_Rd(self, N: float, M: float) -> float:
        """
        Der Biegewiderstand (6.6.2.3) neben ``N`` -- null, wo schon ``N`` zu viel
        ist. Der plastische Widerstand des Trägers, die Grenze der Norm, liegt
        immer darüber: die Flansche tragen höchstens ganz, der Steg nur elastisch.
        """
        H = min(self.fuer_das_moment(N, M))
        return H * self.z + self.M_w if H > 0.0 else 0.0

    def wirkung(self, N: float, V: float, M: float) -> Knotenkraefte:
        M_Rd, betrag = self.M_Rd(N, M), abs(M)
        M_w = self.M_w * min(1.0, betrag / M_Rd) if M_Rd > 0.0 else 0.0
        return Knotenkraefte(N, V, M, M_Rd, M_w, (betrag - M_w) / self.z + abs(N) / 2.0,
                             betrag / self.z + abs(N) / 2.0)
