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
from opencivil.core.berechnung import Ausfuehrung, Eingaben, Prozedur
from opencivil.core.protokoll import Abschnitt, Protokoll
from opencivil.core.rechenobjekt import Rechenobjekt
from opencivil.core.sprache import T
from opencivil.core.wert import WertDef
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

    def extreme(self, fall: str) -> Dict[str, Dict[str, Extreme]]:
        """Je Stab und Groesse die Extremwerte eines Falls -- einmal gerechnet."""
        if fall not in self._extreme:
            self._extreme[fall] = extreme_des_falls(self.ergebnis.fall(fall).verlaeufe)
        return self._extreme[fall]


class AnalytischeProzedur(Prozedur):
    """Das ganze System, genau gerechnet und aufgeschrieben."""

    THEMA = THEMA

    def __init__(self, system: "AnalytischesSystem", **kwargs) -> None:
        super().__init__(**kwargs)
        self.system = system

    def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        return self.system.rechnen_und_schreiben(p)


class AnalytischesSystem(Rechenobjekt):
    """Ein analytisches Balkensystem, fertig fuer das Rechenwerk."""

    WAS = T("Balkensystem analytisch")

    def __init__(self, *, name: str, kennung: str, praefix: str, system: System,
                 meldungen: Sequence[Meldung]) -> None:
        """``meldungen`` sind die der Beschreibung: zwei Faelle gleichen Namens, eine Last ohne Lastfall."""
        self.name = name
        self.kennung = kennung
        self.id = praefix
        self.system = system
        self.meldungen = list(meldungen)
        self.definitionen: Dict[str, WertDef] = {}
        self.rechnung = AnalytischeProzedur(
            self, id=f"{self.id}.rechnung", ausgaben=[], bezuege=[],
            titel=T("Balkensystem analytisch"), abschnitt=self.abschnitt())
        """Die Prozedur, die das System rechnet -- ihr Befund ist der :class:`AnalytischerBefund`."""
        self.berechnungen = [self.rechnung]

    def abschnitt(self) -> Abschnitt:
        return Abschnitt(T("Balkensystem analytisch: {name}", name=self.name), self.id, thema=THEMA)

    def ziele(self) -> List[str]:
        """Was ein Lauf rechnen muss: das System."""
        return [self.rechnung.id]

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
