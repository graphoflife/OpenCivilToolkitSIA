"""
opencivil/analytisch/werk.py -- das Balkensystem analytisch im Rechenwerk.

VERANTWORTUNG:
Was ein analytisches System im Rechenwerk anmeldet: eine Prozedur, die es
genau rechnet (:func:`~opencivil.analytisch.rechnung.rechnen`) und ihre
Herleitung schreibt (:mod:`~opencivil.analytisch.herleitung`). Werte mit
Einheit gibt es keine, also auch keine Definitionen; die Prozedur ist Ziel
unter ihrer ID.

DAS ERGEBNIS:
kommt als Befund in die Loesung (:class:`AnalytischerBefund`); die Bilder
und die Uebersicht lesen es dort (:mod:`opencivil.web.analytischdaten`).
Die Extremwerte eines Falls rechnet er einmal, wenn jemand sie braucht --
die Herleitung und die Bilder brauchen dieselben. Ein bewegliches System
ist ein Ergebnis mit Meldung und keine Ausnahme: der Rest des Projekts
rechnet weiter.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import Dict, List, Sequence

from opencivil.analytisch import herleitung
from opencivil.analytisch.extremwerte import Extreme, extreme_des_falls
from opencivil.analytisch.modell import System
from opencivil.analytisch.rechnung import Ergebnis, rechnen
from opencivil.core.berechnung import Ausfuehrung
from opencivil.core.protokoll import Abschnitt, Protokoll
from opencivil.core.rechenobjekt import Bauteilprozedur, Rechenobjekt
from opencivil.core.sprache import T
from opencivil.stabwerk.system import Meldung

__all__ = ["AnalytischerBefund", "AnalytischesSystem", "THEMA"]

#: Wo die Formeln in der Formelsammlung stehen.
THEMA = T("Balkensystem analytisch")


@dataclass
class AnalytischerBefund:
    """Was die Rechnung fand: das System, wie es gerechnet wurde, und sein Ergebnis."""

    system: System
    ergebnis: Ergebnis
    _extreme: Dict[str, Dict[str, Dict[str, Extreme]]] = field(default_factory=dict, repr=False)

    @property
    def meldungen(self) -> List[Meldung]:
        """Was die Rechnung zu sagen hat -- wie bei jedem Befund eines Bauteils."""
        return self.ergebnis.meldungen

    def extreme(self, fall: str) -> Dict[str, Dict[str, Extreme]]:
        """Je Stab und Groesse die Extremwerte eines Falls -- einmal gerechnet."""
        if fall not in self._extreme:
            self._extreme[fall] = extreme_des_falls(self.ergebnis.fall(fall).verlaeufe)
        return self._extreme[fall]


class AnalytischesSystem(Rechenobjekt):
    """Ein analytisches Balkensystem, fertig fuer das Rechenwerk."""

    WAS = T("Balkensystem analytisch")

    def __init__(self, *, name: str, kennung: str, praefix: str, system: System,
                 meldungen: Sequence[Meldung]) -> None:
        """``meldungen`` sind die der Beschreibung: zwei Faelle gleichen Namens, eine Last ohne Lastfall."""
        super().__init__(name, kennung, praefix)
        self.system = system
        self.meldungen = list(meldungen)
        self.rechnung = Bauteilprozedur(
            lambda e, p: self.rechnen_und_schreiben(p), id=f"{self.id}.rechnung", ausgaben=[],
            bezuege=[], titel=T("Balkensystem analytisch"), abschnitt=self.abschnitt())
        """Die Prozedur, die das System rechnet -- ihr Befund ist der :class:`AnalytischerBefund`."""
        self.berechnungen.append(self.rechnung)

    def abschnitt(self) -> Abschnitt:
        return Abschnitt(T("Balkensystem analytisch: {name}", name=self.name), self.id, thema=THEMA)

    def rechnen_und_schreiben(self, p: Protokoll) -> Ausfuehrung:
        """
        Das System gerechnet und die Herleitung geschrieben. Haelt eine
        Meldung der Beschreibung die Rechnung auf, bleibt es bei ihr.
        """
        if any(m.haelt_an for m in self.meldungen):
            ergebnis = Ergebnis(self.system.vereinfachung, meldungen=list(self.meldungen))
        else:
            gerechnet = rechnen(self.system)
            ergebnis = replace(gerechnet, meldungen=[*self.meldungen, *gerechnet.meldungen])
        befund = AnalytischerBefund(self.system, ergebnis)
        herleitung.schreiben(p, self.system, ergebnis, extreme=befund.extreme)
        return Ausfuehrung({}, befund=befund)
