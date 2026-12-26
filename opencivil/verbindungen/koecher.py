"""
opencivil/verbindungen/koecher.py -- eine Stütze, die in einem Köcher aus Beton steckt.

VERANTWORTUNG:
Was dazu gehört (:class:`Koecher`), was darin wirkt (:func:`gleichgewicht`) und
wie tief die Stütze stecken soll (:func:`tiefenbeiwert`). Davon lesen die
Nachweise (:mod:`.nachweise_koecher`).

DAS GLEICHGEWICHT:
Die Stütze will sich im Köcher drehen. Oben drückt sie auf der einen Seite gegen
die Wand, unten auf der anderen: ``H_o · z`` hält M und die Querkraft V, ``H_u``
ist der Unterschied zu V. Der Druck oben verteilt sich auf ``t/3``, seine Mitte
liegt also ``t/6`` unter dem Rand.

- **Glatte Schalung:** unten dasselbe, die Mitte ``t/6`` über dem Fuss; ``z = 2/3 · t``.
- **Raue Schalung:** die Stütze, der Verguss und der Köcher wirken zusammen, und
  die untere Kraft geht am Fuss in die Fundamentplatte; ``z = 5/6 · t``.

Die Kraft oben hebt der Köcher in seinen zwei Längswänden ab: liegende Ringe
ziehen sie zur anderen Seite, eine schräge Strebe bringt sie nach unten, und
senkrechte Stäbe halten sie dort: ``Z_v = H_o · tan α``.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Alles hier ist nach Leonhardt und Mönnig, Teil 3, gelesen im Handbuch des
Programms FD+ von FRILO; keine Norm des SIA regelt den Köcher.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import NamedTuple, Optional

from opencivil.core.sprache import T, beschriftung
from opencivil.core.wahl import Wahl

#: Bis zu dieser Ausmitte M/(N · h) reicht die kleine Tiefe, ab der zweiten braucht es die grosse.
AUSMITTEN = (0.15, 2.0)

#: Die Tiefe dazu, bezogen auf die Höhe h der Stütze.
TIEFEN = (1.5, 2.0)

#: Um so viel tiefer steckt sie in einer glatten Schalung.
GLATT_TIEFER = 1.4

#: So tief steckt eine Stütze mindestens, m.
TIEFE_AB = 0.500

#: Wo in der Breite a_0 des Köchers die Strebe unten drückt, von der gezogenen Seite aus.
HEBEL = 0.85


class Schalung(Wahl):
    """Wie die Flächen der Stütze und des Köchers sind, die am Verguss liegen."""

    GLATT = ("glatt", beschriftung(T("Glatt")),
             T("Im Zweifel: der Verguss gibt nur Druck weiter, oben und unten braucht es Ringe"))
    RAU = ("rau", beschriftung(T("Rau")),
           T("Beide Flächen sind verzahnt, etwa mit einem Wellblech geschalt: Stütze und Köcher wirken zusammen"))


@dataclass(frozen=True)
class Koecher:
    """Die Masse, von denen die Nachweise lesen, und was die Betone tragen."""

    h: float
    """Die Stütze in der Richtung von V."""

    b: float
    t: float
    """Wie tief sie steckt."""

    d_w: float
    t_m: float
    schalung: Schalung
    n_o: int
    n_u: int
    """Ringe oben und unten; unten nur bei glatter Schalung."""

    D_r: float
    c: float
    n_v: int
    """Senkrechte Stäbe auf der gezogenen Seite."""

    D_v: float
    f_m: float = 0.0
    """Was im Verguss drücken darf: er selbst oder der Beton."""

    f_cd: float = 0.0
    f_c: float = 0.0
    """Und der Beton in der Strebe."""

    @property
    def glatt(self) -> bool:
        return self.schalung is Schalung.GLATT

    @property
    def a_0(self) -> float:
        """Der Köcher aussen, in der Richtung von V."""
        return self.h + 2.0 * (self.t_m + self.d_w)

    @property
    def b_0(self) -> float:
        """Und quer dazu."""
        return self.b + 2.0 * (self.t_m + self.d_w)

    @property
    def h_o(self) -> float:
        """Auf dieser Höhe drückt die Stütze oben."""
        return self.t / 3.0

    @property
    def z(self) -> float:
        return self.t * (2.0 / 3.0 if self.glatt else 5.0 / 6.0)

    @property
    def z_h(self) -> float:
        """Der Hebelarm der senkrechten Stäbe."""
        return HEBEL * self.a_0 - self.d_w / 2.0

    @property
    def tan_alpha(self) -> float:
        """Wie steil die Strebe steht."""
        return self.z / self.z_h

    @staticmethod
    def flaeche(D: float) -> float:
        return math.pi * D ** 2 / 4.0

    @property
    def d_r(self) -> float:
        """Von innen bis zum Ring, aussen in der Querwand."""
        return self.d_w - self.c - self.D_r / 2.0

    def ringabstand(self, n: int) -> float:
        """Der Abstand der Achsen von ``n`` Ringen auf der Höhe, auf der sie wirken."""
        return (self.h_o - self.c) / n


class Koecherkraefte(NamedTuple):
    """Was in einer Kombination wirkt, N und Nm."""

    N: float
    """Druck positiv."""

    V: float
    M: float
    H_o: float
    H_u: float
    Z_v: float


def gleichgewicht(k: Koecher, N: float, V: float, M: float) -> Koecherkraefte:
    """``N`` als Druck positiv; V und M drehen im gleichen Sinn, was ungünstig ist."""
    V, M = abs(V), abs(M)
    H_o = (M + V * (k.t * 5.0 / 6.0 if k.glatt else k.t)) / k.z
    return Koecherkraefte(N, V, M, H_o, H_o - V, H_o * k.tan_alpha)


def ausmitte(k: Koecher, w: Koecherkraefte) -> Optional[float]:
    """M/(N · h) -- nichts, wo keine Normalkraft drückt und doch etwas dreht."""
    if w.M <= 0.0 and w.V <= 0.0:
        return 0.0
    return w.M / (w.N * k.h) if w.N > 0.0 else None


def tiefenbeiwert(k: Koecher, e: Optional[float]) -> float:
    """Wie tief die Stütze stecken soll, bezogen auf h."""
    (von, bis), (klein, gross) = AUSMITTEN, TIEFEN
    anteil = 1.0 if e is None else min(1.0, max(0.0, (e - von) / (bis - von)))
    return (klein + (gross - klein) * anteil) * (GLATT_TIEFER if k.glatt else 1.0)
