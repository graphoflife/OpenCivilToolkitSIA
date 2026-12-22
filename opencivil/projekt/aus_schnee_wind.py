"""
opencivil/projekt/aus_schnee_wind.py -- eine Last, die aus der App «Schnee und Wind» oder aus der Nutzung kommt.

VERANTWORTUNG:
Woher eine Last ihren Wert hat (:class:`AusSchneeWindEintrag`): von Hand --
dann gilt der Wert, der an ihr steht -- oder aus einem Gebäude der App
«Schnee und Wind», mit der Wahl, welche seiner Lasten es ist, oder aus der
Nutzung der Fläche (:mod:`opencivil.einwirkungen.nutzlast`). An einem Stab
kommt die Einflussbreite dazu (:class:`StabAusSchneeWindEintrag`). Den Wert
rechnet der Aufbau, :mod:`opencivil.projekt.aufbau.aus_schnee_wind`; was sich
wählen lässt, sagt :mod:`opencivil.einwirkungen.lastwahl`.

NUR GLEICHMÄSSIGE:
Das Dreieck am Höhensprung und der Überhang am Dachrand kommen nicht mit: man
gibt sie von Hand ein (Benutzer, 2026-12-22).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable, List

from opencivil.core.einheiten import M
from opencivil.core.sprache import T
from opencivil.einwirkungen.lastwahl import (
    DACHFLAECHEN, Druckwahl, Lastbild, Lastquelle, Querachse, Seite, Windflaeche, Windrichtung,
)
from opencivil.einwirkungen.nutzlast import Nutzung
from opencivil.projekt.eintraege import Beschreibung
from opencivil.projekt.felder import bereich, einer_von


class MitHerkunft:
    """Eine Last, deren Wert nicht von Hand kommen muss -- woher, sagt das Feld ``aus``."""

    @property
    def aus_schnee_wind(self) -> bool:
        """Ob ihr Wert aus Schnee, Wind oder Nutzung kommt; sonst gilt der, der an ihr steht."""
        return self.aus.quelle is not Lastquelle.HAND


@dataclass
class AusSchneeWindEintrag(Beschreibung):
    """Woher eine Flächenlast ihren Wert hat -- auf einer Decke liegt nur, was auf das Dach wirkt."""

    quelle: Lastquelle = Lastquelle.HAND
    gebaeude: str = ""
    """Die Kennung eines Gebäudes der App «Schnee und Wind» (``v1``)."""

    lastbild: Lastbild = Lastbild.GLEICH
    seite: Seite = Seite.LINKS
    """Mit ``lastbild`` nur beim Schnee."""

    phi: Windrichtung = Windrichtung.W0
    flaeche: Windflaeche = einer_von(DACHFLAECHEN, Windflaeche.E)
    druck: Druckwahl = Druckwahl.GROESST
    """Mit ``phi`` und ``flaeche`` nur beim Wind."""

    nutzung: Nutzung = Nutzung.A1
    """Nur bei einer Nutzlast."""


@dataclass
class StabAusSchneeWindEintrag(AusSchneeWindEintrag):
    """Woher eine Linienlast ihren Wert hat: Flächenlast mal Einflussbreite."""

    flaeche: Windflaeche = Windflaeche.A
    breite: float = bereich(5.0, heisst=T("Einflussbreite"), einheit=M, ueber=0.0)
    umgekehrt: bool = False
    """
    Ob der Wind von der anderen Seite auf den Stab trifft als im Bild der
    App (:func:`~opencivil.einwirkungen.lastwahl.gegen_die_flaeche`).
    """


@dataclass
class RaumstabAusSchneeWindEintrag(StabAusSchneeWindEintrag):
    """Im Raum dazu, in welcher Achse des Stabs der Wind wirkt."""

    quer: Querachse = Querachse.SELBST


def gebaeude_der(lasten: Iterable[Any]) -> List[str]:
    """Die Gebäude, aus denen ``lasten`` ihren Wert haben -- jedes einmal."""
    return sorted({l.aus.gebaeude for l in lasten
                   if l.aus_schnee_wind and l.aus.quelle.aus_gebaeude and l.aus.gebaeude})
