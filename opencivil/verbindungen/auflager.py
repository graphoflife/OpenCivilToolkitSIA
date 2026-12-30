"""
opencivil/verbindungen/auflager.py -- woraus das Auflager eines Stahlträgers auf Beton für seine Nachweise besteht.

VERANTWORTUNG:
Ein I-Profil liegt an seinem Ende auf einer Lagerplatte, die Platte auf Mörtel
und Beton (:class:`Auflager`). Davon lesen die Nachweise
(:mod:`.nachweise_auflager`).

WO DIE PLATTE DRÜCKT (nach Vorgabe, nicht nachgeschlagen):
Quer zum Träger biegt sie sich neben dem Steg weg. Unter dem Flansch halten
Flansch und Platte zusammen, beide elastisch und ohne Verbund:
``f · c²/2 = (t_f² · f_yd,T + t² · f_yd,P)/6``. Neben dem Flansch hält nur die
Platte (:func:`~opencivil.verbindungen.fuss.ueberstand`).

Längs des Trägers verdreht sich sein Ende und drückt vorn mehr als hinten.
Gerechnet ist mit einer Pressung, die von der Vorderkante nach hinten bis auf
null abnimmt; das Gleichgewicht hält derselbe Druck gleichmässig auf den
vorderen zwei Dritteln (:data:`VORN`).

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import NamedTuple

from opencivil.verbindungen.mittel.krafteinleitung import Ausweichen

#: Auf welchem Teil ihrer Länge die Lagerplatte drückt, von vorn gemessen.
VORN = 2.0 / 3.0


def mit_flansch(t_f: float, f_T: float, t: float, f_P: float, f: float) -> float:
    """Wie weit neben dem Steg Flansch und Platte zusammen die Pressung ``f`` elastisch halten."""
    return math.sqrt((t_f ** 2 * f_T + t ** 2 * f_P) / (3.0 * f))


@dataclass(frozen=True)
class Auflager:
    """Was unter dem Träger drückt, und was sein Steg darüber trägt."""

    l_eff: float
    b_eff: float
    f: float
    """Was Mörtel und Beton dort tragen."""

    F_w: float
    """Was der Steg einleitet, bis er fliesst."""

    druck: Ausweichen
    """Und bis er ausweicht."""

    @property
    def R_P(self) -> float:
        """Was die Fläche trägt, die unter der Platte drückt."""
        return self.l_eff * self.b_eff * self.f

    @property
    def F_steg(self) -> float:
        """Was der Steg ohne Rippen einleitet: er fliesst oder weicht aus."""
        return min(self.F_w, self.druck.F)


class Auflagerkraefte(NamedTuple):
    """Was eine Kombination bewirkt, N."""

    A: float
    """Die Auflagerkraft, nach unten positiv -- negativ, wo der Träger abhebt."""

    H: float
    """Die Kraft längs des Trägers, ohne Vorzeichen."""
