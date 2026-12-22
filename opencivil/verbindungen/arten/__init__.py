"""
opencivil/verbindungen/arten -- je Art einer Verbindung ein Modul.

Eine Art sagt, welche Zahlen sie hat (``VORGABEN``), wie aus ihnen ihre Form
wird, welche Bausteine die Nachweise bekommen und was in ihnen wirkt.
:data:`ARTEN` gibt je :class:`Verbindungsart` ihre Klasse.
"""

from __future__ import annotations

from typing import Dict, Type

from opencivil.core.sprache import T, beschriftung
from opencivil.core.wahl import Wahl
from opencivil.verbindungen.arten.fahnenblech import Fahnenblech
from opencivil.verbindungen.bauteil import Verbindung


class Verbindungsart(Wahl):
    """Womit verbunden wird."""

    FAHNENBLECH = ("fahnenblech", beschriftung(T("Fahnenblech")),
                   T("Stahl–Stahl, gelenkig: ein Blech an Stütze oder Hauptträger geschweisst, "
                     "der Steg des Trägers daran geschraubt"))


#: Je Art ihre Klasse im Rechenwerk.
ARTEN: Dict[Verbindungsart, Type[Verbindung]] = {Verbindungsart.FAHNENBLECH: Fahnenblech}
