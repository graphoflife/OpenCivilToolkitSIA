"""
opencivil/projekt/aus_system.py -- was ein Bauteil aus einem Balkensystem nimmt.

VERANTWORTUNG:
Das ebene oder raeumliche Balkensystem einer Querschnittsanalyse und seine
Staebe (:class:`AusSystemEintrag`): alle, deren Querschnitt diese Analyse
ist, oder gewaehlte (:class:`Stabwahl`). Je Kombination werden ihre
massgebenden Stellen Lastfaelle der Nachweise, fuer die sie gilt (Plan vom 2026-11-27, Schritt
12) -- gebaut in :mod:`opencivil.projekt.aufbau.aus_system`, gewaehlt in
:mod:`opencivil.stabwerk.stellen`.

Ebenso eine Verbindung (:class:`VonStabendenEintrag`): je Kombination der
Tragsicherheit die Kraefte an den gewaehlten Stabenden -- gebaut in
:mod:`opencivil.projekt.aufbau.von_stabenden`.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List

from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl
from opencivil.projekt.eintraege import Beschreibung


class Stabwahl(Wahl):
    """Welche Staebe des Systems zaehlen."""

    MIT_QUERSCHNITT = ("mit_querschnitt", T("alle mit diesem Querschnitt"),
                       T("Jeder Stab des Systems, dessen Querschnitt diese "
                         "Querschnittsanalyse ist – auch einer, der später "
                         "dazukommt"))
    GEWAEHLT = ("gewaehlt", T("gewählte"),
                T("Nur die Stäbe, die hier gewählt sind – mit welchem Querschnitt "
                  "auch immer"))


@dataclass
class AusSystemEintrag(Beschreibung):
    """
    Das Balkensystem einer Analyse und seine Staebe -- ohne System keines:
    dann hat die Analyse nur ihre eigenen Lastfaelle.
    """

    system: str = ""
    """Die Kennung eines ebenen (``r1``) oder raeumlichen (``u1``) Balkensystems; leer: keines."""

    stabwahl: Stabwahl = Stabwahl.MIT_QUERSCHNITT
    staebe: List[str] = field(default_factory=list)
    """Mit :attr:`Stabwahl.GEWAEHLT` die Kennungen der Linien (``L3``); sonst ohne Belang."""

    def bezuege(self) -> List[str]:
        """Das System, dessen Schnittgroessen die Analyse liest -- oder keines."""
        return [self.system] if self.system else []


@dataclass
class VonStabendenEintrag(Beschreibung):
    """
    Das Balkensystem einer Verbindung und die Stabenden, die sie anschliesst
    -- ohne System keines: dann hat sie nur ihre eigenen Kombinationen.
    Mehrere, wo derselbe Anschluss mehrmals vorkommt.
    """

    system: str = ""
    """Die Kennung eines ebenen (``r1``) oder raeumlichen (``u1``) Balkensystems; leer: keines."""

    anfaenge: List[str] = field(default_factory=list)
    """Die Kennungen der Linien (``L3``), an deren Anfang die Verbindung sitzt."""

    enden: List[str] = field(default_factory=list)
    """Die Kennungen der Linien, an deren Ende sie sitzt."""

    def bezuege(self) -> List[str]:
        """Das System, dessen Kraefte die Verbindung liest -- oder keines."""
        return [self.system] if self.system else []
