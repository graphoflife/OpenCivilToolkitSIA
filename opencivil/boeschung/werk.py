"""
opencivil/boeschung/werk.py -- eine Böschung im Rechenwerk.

VERANTWORTUNG:
Was eine Böschung im Rechenwerk anmeldet: eine Prozedur, die ihre
Zeichnung prüft (:mod:`~opencivil.boeschung.pruefen`) und die Herleitung
schreibt (:mod:`~opencivil.boeschung.herleitung`).

DAS ERGEBNIS:
kommt als Befund in die Lösung (:class:`Boeschungsbefund`); Zeichnung und
Zusammenfassung lesen es dort. Eine Böschung, der etwas fehlt, ist ein
Befund mit Meldung und keine Ausnahme: der Rest des Projekts rechnet weiter.

NOCH OHNE GLEITKREISE:
Gleitkreise und Nachweise kommen in den nächsten Schritten (Plan vom
2026-11-27, Schritt 15 b–g). Bis dahin rechnet die Böschung ihre Form.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Sequence

from opencivil.boeschung import herleitung
from opencivil.boeschung.modell import Boeschung
from opencivil.boeschung.pruefen import boden_pruefen, zeichnung_pruefen
from opencivil.core.berechnung import Ausfuehrung, Eingaben, Prozedur
from opencivil.core.protokoll import Abschnitt, Protokoll
from opencivil.core.rechenobjekt import Rechenobjekt
from opencivil.stabwerk.system import Meldung

#: Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
THEMA = "Böschung"


@dataclass
class Boeschungsbefund:
    """Was die Rechnung fand: die Böschung und ihre Meldungen."""

    boeschung: Boeschung
    meldungen: List[Meldung]
    """Was an der Zeichnung und am Boden falsch ist oder fehlt -- die der Beschreibung zuerst."""

    gezeichnet: bool = False
    """Ob sich ihre Linien lesen lassen: keine Meldung zur Zeichnung hält sie auf."""

    @property
    def bereit(self) -> bool:
        """Ob die Böschung rechnet: keine Meldung hält sie auf."""
        return not any(m.haelt_an for m in self.meldungen)


class BoeschungsProzedur(Prozedur):
    """Die ganze Böschung, geprüft und aufgeschrieben."""

    def __init__(self, boeschung: "Boeschungsobjekt", **kwargs) -> None:
        super().__init__(**kwargs)
        self.boeschung = boeschung

    def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        return self.boeschung.rechnen_und_schreiben(e, p)


class Boeschungsobjekt(Rechenobjekt):
    """Eine Böschung, fertig für das Rechenwerk."""

    WAS = "Böschung"

    def __init__(self, *, name: str, kennung: str, praefix: str, boeschung: Boeschung,
                 meldungen: Sequence[Meldung] = ()) -> None:
        """``meldungen`` sind die der Beschreibung: ein Verweis ins Leere, eine doppelte Kennung."""
        self.name = name
        self.kennung = kennung
        self.id = praefix
        self.boeschung = boeschung
        self.meldungen = list(meldungen)
        self.definitionen = {}
        self.rechnung = BoeschungsProzedur(
            self, id=f"{self.id}.rechnung", ausgaben=[], bezuege=[], titel="Böschung",
            abschnitt=self.abschnitt())
        """Die Prozedur, die die Böschung rechnet -- ihr Befund: :class:`Boeschungsbefund`."""
        self.berechnungen = [self.rechnung]

    def abschnitt(self) -> Abschnitt:
        return Abschnitt(f"Böschung: {self.name}", self.id, thema=THEMA)

    def ziele(self) -> List[str]:
        """Was ein Lauf rechnen muss: die Böschung."""
        return [self.rechnung.id]

    def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        """
        Die Böschung geprüft, die Herleitung geschrieben. Stimmt schon ihre
        Beschreibung nicht -- ein Verweis ins Leere, eine doppelte Kennung --,
        sagt sie nur das: eine halb gebaute Zeichnung zu prüfen, führte in die
        Irre, etwa mit «noch keine Schicht», wo eine gezeichnet ist.
        """
        zeichnung = self.meldungen or zeichnung_pruefen(self.boeschung)
        befund = Boeschungsbefund(self.boeschung, zeichnung + boden_pruefen(self.boeschung),
                                  gezeichnet=not any(m.haelt_an for m in zeichnung))
        herleitung.schreiben(p, befund)
        return Ausfuehrung({}, befund=befund)
