"""
opencivil/verbindungen/stabwerk.py -- eine Last nahe an einem Rand: eine schräge Strebe und ein Zugband.

VERANTWORTUNG:
Eine kurze Konsole trägt nicht wie ein Balken: die Last geht in einer schrägen
Strebe nach unten in die Stütze, und oben hält sie ein Zugband. Was dazu gehört
(:class:`Stabwerk`), sein Zugband (:class:`Zugband`) und was darin wirkt
(:func:`gleichgewicht`). Davon lesen die Nachweise (:mod:`.nachweise_stabwerk`).

DAS GLEICHGEWICHT:
Unten in der Stütze drückt die Strebe auf die Breite ``a_1 = F/(b · f_c)`` und
auf die Höhe ``y``. Um diesen Knoten dreht die Last mit dem Hebelarm
``a = a_c + a_1/2 + h_a · H/F``: eine Kraft längs wirkt um h_a über dem Zugband
und schiebt die Last so weit hinaus. ``b · f_c · y · (d − y/2) = F · a`` gibt y,
und damit den Hebelarm ``z = d − y/2`` und das Zugband ``T = F · a/z + H``.

Am ausgeklinkten Ende eines Trägers (:class:`Ausklinkung`) steht dasselbe auf dem
Kopf: die Strebe endet oben an der Aufhängung, in der Mitte ihrer Bügel, und
``a = a_c + e_h + h_a · H/F``. Die Bügel tragen F nach unten; dort setzt die nächste
Strebe an, unter 45°, und zieht mit F an den Stäben unten.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Das Zugband hält mindestens 0.4 · F und die Kraft längs: eine Strebe, die
steiler als etwa 68° steht, breitet sich aus. Ist sie flacher als 45°
(:data:`FLACH`), ist es keine Konsole mehr, sondern ein Kragarm.

WAS DER BETON TRÄGT (SIA 262:2025, 4.2.1.7):
Unter der Last quert ihn das Zugband rechtwinklig, 0.8 · f_cd; die Strebe
queren Zugband und Bügel schief, 0.55 · f_cd.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import NamedTuple, Optional

from opencivil.verbindungen.fuge import Stabende

REFERENZ_BETON = "SIA 262:2025, 4.2.1.7"

#: Was vom Beton bleibt, den Bewehrung rechtwinklig oder schief zum Druck quert (4.2.1.7).
K_QUER, K_SCHIEF = 0.8, 0.55

#: So viel der Last hält das Zugband mindestens.
MINDESTENS = 0.4

#: Flacher steht die Strebe einer Konsole nicht: tan 45°.
FLACH = 1.0


@dataclass(frozen=True)
class Zugband:
    """Stäbe in einer Lage, quer verteilt."""

    n: int
    D: float
    c: float
    """Die Überdeckung, oben, zur Seite und vorn."""

    l_innen: float
    """Wie weit sie über den Anschnitt hinaus in das tragende Bauteil reichen."""

    ende: Stabende
    """Am Rand, hinter der Lagerplatte."""

    ende_innen: Stabende
    """Und im tragenden Bauteil."""

    @property
    def A_s(self) -> float:
        return self.n * math.pi * self.D ** 2 / 4.0

    def licht(self, b: float) -> float:
        """Der lichte Abstand der Stäbe in der Breite ``b``."""
        return (b - 2.0 * self.c - self.n * self.D) / (self.n - 1)


@dataclass(frozen=True)
class Stabwerk:
    """Die Masse, von denen die Nachweise lesen."""

    b: float
    h: float
    d: float
    a_c: float
    """Von der Last zum Anschnitt."""

    l_P: float
    b_P: float
    l_aussen: float
    """Vom inneren Rand der Lagerplatte bis zum Ende des Zugbands."""

    f_quer: float
    """Was der Beton unter der Last trägt."""

    f_c: float
    """Und in der Strebe."""

    zugband: Zugband

    @property
    def e_h(self) -> Optional[float]:
        """Vom Anschnitt zur Mitte der Aufhängung -- eine Konsole hat keine."""
        return None

    @property
    def h_a(self) -> float:
        """Vom Zugband zur Oberfläche, an der die Last steht."""
        return self.h - self.d

    @property
    def u(self) -> float:
        """Wie hoch der Knoten unter der Last ist: das Zugband in seiner Mitte."""
        return 2.0 * self.h_a

    @property
    def b_S(self) -> float:
        """Wie breit die Strebe unter der Last ist: über die Höhe des Knotens breitet sie sich 1 : 2 aus."""
        return min(self.b, self.b_P + self.u)


@dataclass(frozen=True)
class Aufhaengung:
    """Zweischnittige Bügel, die eine Kraft von oben nach unten tragen."""

    n: int
    D: float
    erster: float
    """Vom Anschnitt bis zur Achse des ersten."""

    s: float

    @property
    def A_s(self) -> float:
        return 2.0 * self.n * math.pi * self.D ** 2 / 4.0

    @property
    def e_h(self) -> float:
        """Vom Anschnitt zu ihrer Mitte."""
        return self.erster + (self.n - 1) * self.s / 2.0


@dataclass(frozen=True)
class Ausklinkung(Stabwerk):
    """Das Stabwerk im ausgeklinkten Ende eines Trägers."""

    aufhaengung: Aufhaengung
    unten: Zugband
    """Die Stäbe unten im Träger; ``l_innen`` zählt bei ihnen nicht."""

    @property
    def e_h(self) -> float:
        return self.aufhaengung.e_h

    @property
    def l_innen(self) -> float:
        """Was vom Zugband hinter der Aufhängung bleibt."""
        return self.zugband.l_innen - 2.0 * self.e_h

    @property
    def l_unten(self) -> float:
        """Von der Stirne bis hinter die Aufhängung, so weit reichen die Stäbe unten."""
        return 2.0 * self.e_h - self.unten.c


class Stabkraefte(NamedTuple):
    """Was eine Kombination bewirkt, N und m -- ohne ``y``, wo es kein Gleichgewicht gibt."""

    F: float
    """Die Last, nach unten positiv."""

    H: float
    """Die Kraft längs, immer vom tragenden Bauteil weg."""

    a_1: float = 0.0
    a: float = 0.0
    y: Optional[float] = None
    z: float = 0.0
    T: float = 0.0
    """Der Zug im Zugband."""

    @property
    def steigung(self) -> float:
        """tan θ der Strebe."""
        return self.z / self.a

    @property
    def D(self) -> float:
        """Der Druck in der Strebe."""
        return self.F * math.hypot(1.0, 1.0 / self.steigung)


def gleichgewicht(s: Stabwerk, F: float, H: float) -> Stabkraefte:
    """Siehe Dateikopf -- ohne Last gibt es keine Strebe."""
    if F <= 0.0:
        return Stabkraefte(F, H)
    a_1 = F / (s.b * s.f_c)
    a = s.a_c + (a_1 / 2.0 if s.e_h is None else s.e_h) + s.h_a * H / F
    wurzel = s.d ** 2 - 2.0 * F * a / (s.b * s.f_c)
    if wurzel <= 0.0:
        return Stabkraefte(F, H, a_1, a)
    y = s.d - math.sqrt(wurzel)
    z = s.d - y / 2.0
    return Stabkraefte(F, H, a_1, a, y, z, F * max(a / z, MINDESTENS) + H)


def strebenbreite(s: Stabwerk, k: Stabkraefte) -> float:
    """Wie dick die Strebe unter der Last ist, quer zu ihrer Richtung."""
    theta = math.atan(k.steigung)
    return s.l_P * math.sin(theta) + s.u * math.cos(theta)
