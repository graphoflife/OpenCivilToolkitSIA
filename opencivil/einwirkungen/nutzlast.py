"""
opencivil/einwirkungen/nutzlast.py -- Nutzlasten in Gebäuden nach SIA 261:2020, Kap. 8.

VERANTWORTUNG:
Wie eine Fläche genutzt wird, sagt zweierlei: wie viel auf ihr liegt
(:class:`Nutzung`, Tabelle 8) und mit welchem ψ diese Last neben anderen
zählt (:class:`Kategorie`, SIA 260:2013, Tabelle 2). Die Nutzung ist feiner:
Wohnraum, Balkon und Treppe haben je ihre Last, und alle drei die ψ der
Wohnflächen.

NICHT DABEI:
Lager- und Fabrikationsflächen haben keinen Tabellenwert (8.2.2), man gibt
ihn von Hand ein. Die Einzellast Q_k steht nur als Hinweis bei der Wahl:
wo sie steht, weiss nur, wer zeichnet. Die Abminderung über mehrere
Geschosse (8.3.3) fehlt; ohne sie liegt man auf der sicheren Seite.
"""

from __future__ import annotations

from typing import Tuple

from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl

SIA_WERTE = "SIA 261:2020, Tabelle 8"
SIA_LAGER = "SIA 261:2020, 8.2.2"
SIA_PSI = "SIA 260:2013, Tabelle 2"


class Kategorie(Wahl):
    """Wofür eine Fläche genutzt wird -- mit ihren Reduktionsbeiwerten ψ_0, ψ_1 und ψ_2."""

    A = "A", T("Wohnen"), T("Kategorie A: Wohnräume, Hotelzimmer, Balkone, Treppen")
    B = "B", T("Büro"), T("Kategorie B: Büroflächen")
    C = "C", T("Versammlung"), T("Kategorie C: Schulen, Restaurants, Säle, Sportflächen")
    D = "D", T("Verkauf"), T("Kategorie D: Läden und Warenhäuser")
    E = "E", T("Lager", zusammenhang="nutzung"), T("Kategorie E: Lager, Bibliotheken, Fabriken")
    F = "F", T("Autos"), T("Kategorie F: Fahrzeuge unter 3.5 t, Parkhäuser")
    G = "G", T("Lastwagen"), T("Kategorie G: Fahrzeuge von 3.5 t bis 16 t")
    H = "H", T("Dach"), T("Kategorie H: Dächer, die nur für den Unterhalt betreten werden")

    @property
    def psi(self) -> Tuple[float, float, float]:
        return _PSI[self]


#: Je Kategorie ψ_0, ψ_1 und ψ_2 (SIA 260:2013, Tabelle 2).
_PSI = {Kategorie.A: (0.7, 0.5, 0.3),
        Kategorie.B: (0.7, 0.5, 0.3),
        Kategorie.C: (0.7, 0.7, 0.6),
        Kategorie.D: (0.7, 0.7, 0.6),
        Kategorie.E: (1.0, 0.9, 0.8),
        Kategorie.F: (0.7, 0.7, 0.6),
        Kategorie.G: (0.7, 0.5, 0.3),
        Kategorie.H: (0.0, 0.0, 0.0)}


class Nutzung(Wahl):
    """Eine Zeile der Tabelle 8: ihre Flächenlast und die Einzellast, die man dazu prüft."""

    A1 = "A1", T("Wohnraum"), T("A1: Zimmer, Küchen, Hotel- und Krankenzimmer")
    A2 = "A2", T("Balkon"), T("A2: Balkone")
    A3 = "A3", T("Treppe"), T("A3: Treppen")
    B = "B", T("Büro"), T("B: Büroflächen")
    C1 = "C1", T("mit Tischen"), T("C1: Räume mit Tischen und Stühlen, etwa Restaurants")
    C2 = "C2", T("feste Sitze"), T("C2: Säle mit fester Bestuhlung")
    C3 = "C3", T("Menschen dicht"), T("C3: freie Flächen für viele Leute, Sport und Spiel")
    D = "D", T("Verkauf"), T("D: Läden und Warenhäuser")
    F = "F", T("Autos"), T("F: Fahrzeuge unter 3.5 t")
    G = "G", T("Lastwagen"), T("G: Fahrzeuge von 3.5 t bis 16 t")
    H = "H", T("Dach"), T("H: Dächer, die nur für den Unterhalt betreten werden")

    @property
    def q(self) -> float:
        """Die Flächenlast q_k in kN/m²."""
        return _WERTE[self][0]

    @property
    def Q(self) -> float:
        """Die Einzellast Q_k in kN."""
        return _WERTE[self][1]

    @property
    def kategorie(self) -> Kategorie:
        return Kategorie(self.value[0])

    @property
    def einzellast(self) -> str:
        """Was neben der Flächenlast zu prüfen bleibt (Tabelle 8, Fussnoten 1, 3 und 4)."""
        if self.kategorie in (Kategorie.F, Kategorie.G):
            return T("Gleichzeitig wirkt eine Achse mit {Q:g} kN: zwei Einzellasten zu {halb:g} kN im "
                     "Abstand von 1.8 m. Diese von Hand dazu eingeben.", Q=self.Q, halb=self.Q / 2)
        return T("Für sich allein, ohne die Flächenlast, zu prüfen: eine Einzellast von {Q:g} kN auf "
                 "50 × 50 mm.", Q=self.Q)


#: Je Nutzung q_k in kN/m² und Q_k in kN (SIA 261:2020, Tabelle 8).
_WERTE = {Nutzung.A1: (2.0, 2.0),
          Nutzung.A2: (3.0, 2.0),
          Nutzung.A3: (4.0, 2.0),
          Nutzung.B: (3.0, 2.0),
          Nutzung.C1: (3.0, 4.0),
          Nutzung.C2: (4.0, 4.0),
          Nutzung.C3: (5.0, 4.0),
          Nutzung.D: (5.0, 4.0),
          Nutzung.F: (2.0, 20.0),
          Nutzung.G: (5.0, 90.0),
          Nutzung.H: (0.4, 1.0)}
