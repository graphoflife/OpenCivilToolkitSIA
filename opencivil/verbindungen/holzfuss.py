"""
opencivil/verbindungen/holzfuss.py -- woraus ein Holz auf Beton für seine Nachweise besteht.

VERANTWORTUNG:
Eine Stütze oder eine Schwelle aus Holz drückt auf Mörtel und Beton, und etwas
hält sie gegen Schieben und Abheben (:class:`Holzfuss`). Davon lesen die
Nachweise (:mod:`.nachweise_holzfuss`).

WAS SIE HÄLT (:class:`Halt`):
Die Reibung mit dem Druck derselben Kombination, oder ein Produkt -- ein
Stützenschuh, ein Winkel, ein Anker --, dessen Widerstand aus dem Datenblatt
kommt. Was ein Anker aus dem Beton reisst, regeln SIA 262 und SIA 265 nicht;
darum rechnet hier nichts den Anker selbst.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import NamedTuple

from opencivil.core.sprache import T, beschriftung
from opencivil.core.wahl import Wahl


class Halt(Wahl):
    """Was das Holz gegen Schieben und Abheben hält."""

    REIBUNG = ("reibung", beschriftung(T("Reibung")),
               T("Nur der Druck, der gleichzeitig wirkt: für kleine Querkräfte, und nie gegen Abheben"))
    PRODUKT = ("produkt", beschriftung(T("Nach Datenblatt")),
               T("Ein Stützenschuh, ein Winkel oder ein Anker, mit seinem Widerstand vom Hersteller"))


@dataclass(frozen=True)
class Holzfuss:
    """Was ein Holz auf Beton trägt."""

    A_H: float
    """Die Fläche des Holzes, die drückt."""

    f_H: float
    """Was es dort trägt, ohne η."""

    laengs: bool
    """Ob es längs seiner Faser gedrückt ist -- eine Schwelle ist es quer dazu."""

    A_B: float
    """Die Fläche, die auf den Mörtel drückt."""

    f_B: float
    """Was Mörtel und Beton dort tragen."""

    halt: Halt
    V_R: float = 0.0
    """Der Widerstand aller Verbindungsmittel zusammen, nach Datenblatt."""

    Z_R: float = 0.0

    @property
    def R_B(self) -> float:
        """Was Mörtel und Beton unter der ganzen Fläche tragen."""
        return self.f_B * self.A_B


class Fusskraefte(NamedTuple):
    """Was eine Kombination bewirkt, N."""

    P: float
    """Der Druck auf den Beton -- negativ, wo es abhebt."""

    V: float

    @property
    def Z(self) -> float:
        """Was abhebt."""
        return max(-self.P, 0.0)
