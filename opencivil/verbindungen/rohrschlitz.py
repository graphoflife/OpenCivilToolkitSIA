"""
opencivil/verbindungen/rohrschlitz.py -- das geschlitzte Ende eines Rohrs an einem Blech.

VERANTWORTUNG:
Was die Nachweise (:mod:`.nachweise_rohr`) von einem Rohr lesen, das geschlitzt
über ein Blech geschoben und mit vier Nähten daran geschweisst ist.

DER SCHUBVERZUG:
Nur die Wände am Blech geben ihre Kraft direkt ab; die übrigen müssen sie erst
dorthin leiten. Ist die Naht kurz, trägt der Querschnitt am Ende des Schlitzes
darum nicht ganz. Die SIA 263 verlangt, das zu berücksichtigen (4.3.5.3), und gibt
keine Formel. Der Beiwert hier folgt der AISC 360, aus zweiter Hand gelesen in
zwei Aufsätzen des Engineering Journal (nicht an der Norm nachgeschlagen):

* Rechteckrohr: U = 1 - x/l, mit x vom Blech zum Schwerpunkt der Rohrhälfte, aus den
  Aussenmassen (Dowswell, 3/2021, (3) und (4)) -- er zeigt, dass das vorsichtig ist;
* Rundrohr: dasselbe mit x = D/π; ab l = 1.3 · D kein Abzug (Cheng und Kulak, 4/2000).

Beide verlangen eine Naht, die mindestens so lang ist, wie das Rohr in der Ebene des
Blechs breit ist. Darunter gibt es keinen Beiwert.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional

#: Ab dieser Länge der Naht, bezogen auf D, trägt ein Rundrohr am Schlitz voll.
VOLL_AB = 1.3


@dataclass(frozen=True)
class Rohrschlitz:
    """Ein geschlitztes Rohr mit seinen vier Nähten und dem Blech darin."""

    A: float
    H: float
    """Seine Breite in der Ebene des Blechs: so weit liegen die Nähte auseinander."""

    B: float
    t_R: float
    s: float
    """Wie breit der Schlitz ist."""

    l: float
    """Wie lang jede Naht ist."""

    t: float
    """Die Dicke des Blechs."""

    rund: bool

    @property
    def A_net(self) -> float:
        """Ohne die beiden Schlitze."""
        return self.A - 2.0 * self.s * self.t_R

    @property
    def x(self) -> float:
        """Von der Mitte des Blechs zum Schwerpunkt der Rohrhälfte."""
        if self.rund:
            return self.H / math.pi
        return (self.B ** 2 + 2.0 * self.B * self.H) / (4.0 * (self.B + self.H))

    @property
    def voll(self) -> bool:
        """Ob die Naht so lang ist, dass nichts abgeht."""
        return self.rund and self.l >= VOLL_AB * self.H - 1e-9

    @property
    def U(self) -> Optional[float]:
        """Welcher Teil des Querschnitts am Ende des Schlitzes trägt -- ``None``: dafür gibt es keinen Beiwert."""
        if self.l < self.H - 1e-9:
            return None
        return 1.0 if self.voll else 1.0 - self.x / self.l
