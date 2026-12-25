"""
opencivil/verbindungen/arten/nebentraeger.py -- ein Nebenträger, der stirnseitig an einem Hauptträger hängt.

VERANTWORTUNG:
Was schräge Schrauben (:mod:`.vollgewinde`) und ein Balkenschuh
(:mod:`.balkenschuh`) gleich haben: die Masse der beiden Hölzer und wie hoch
sie zueinander liegen.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from typing import List, Tuple

from opencivil.core.einheiten import KN
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld
from opencivil.verbindungen.arten.druck import feld_mm
from opencivil.verbindungen.arten.holzende import Verstaerkung


def nebentraegerfelder(verstaerkung: Verstaerkung) -> List[Feld]:
    felder = [feld_mm("b", "b", T("Breite des Nebenträgers"), T("Breite")),
              feld_mm("h", "h", T("Höhe des Nebenträgers"), T("Höhe"))]
    if verstaerkung is Verstaerkung.EIGENE:
        felder.append(Feld("R_90", "R_{90,d}", KN,
                           T("Widerstand der Verstärkung gegen Querzug, als Bemessungswert"), 1,
                           beschriftung=T("Widerstand quer"), schritt=1))
    return felder


def haupttraegerfelder() -> List[Feld]:
    return [feld_mm("b_2", "b_2", T("Breite des Hauptträgers"), T("Breite")),
            feld_mm("h_2", "h_2", T("Höhe des Hauptträgers"), T("Höhe")),
            feld_mm("o", "o", T("Von der Oberkante des Hauptträgers bis zur Oberkante des Nebenträgers"),
                    T("Nebenträger tiefer um"), 10)]


class ZweiTraeger:
    """Die Höhen dazu -- vor oder in einer Form mit den Massen in m."""

    h: float
    h_2: float
    o: float

    def raender(self, erstes: bool) -> Tuple[float, float]:
        """Von der halben Höhe des Nebenträgers zu seiner Ober- und Unterkante oder zu der des Hauptträgers."""
        oben = self.h / 2.0
        return (oben, oben) if erstes else (oben + self.o, self.h_2 - oben - self.o)
