"""
opencivil/verbindungen/druckstoss.py -- woraus ein Druckstoss zweier Hölzer für seine Nachweise besteht.

VERANTWORTUNG:
Die Flächen, an denen zwei Hölzer aufeinander drücken (:mod:`.mittel.querdruck`),
wie sie gerechnet werden, und die Ausklinkung eines Trägers darüber
(:mod:`.mittel.kerbe`). Davon lesen die Nachweise (:mod:`.nachweise_druck`).

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import NamedTuple, Optional, Tuple, Union

from opencivil.verbindungen.mittel.kerbe import Kerbe
from opencivil.verbindungen.mittel.querdruck import Druckflaeche, Stirnflaeche


@dataclass(frozen=True)
class Druckstoss:
    """Zwei Hölzer, die aufeinander drücken."""

    flaechen: Tuple[Union[Druckflaeche, Stirnflaeche], ...]
    anhang_c: bool
    groesser: bool
    """Ob sich das Holz stärker eindrücken darf."""

    abheben: str
    """Was gilt, wenn die Kraft abhebt statt drückt, ein Satz."""

    kerbe: Optional[Kerbe] = None


class Druckwirkung(NamedTuple):
    """Was eine Kombination bewirkt: die Kraft in der Fuge, Druck positiv, N."""

    F: float
