"""
opencivil/ergebnis.py -- ein gerechnetes Projekt, wie man es ohne Oberflaeche braucht.

VERANTWORTUNG:
Buendelt, was :meth:`Projekt.rechnen` liefert -- die Beschreibung, den Aufbau
und die Loesung -- und die drei Arten, sie anzusehen: die Zusammenfassung,
den vollstaendigen Bericht und das LaTeX-Dokument.

KEINE EIGENE RECHNUNG, KEINE EIGENE DARSTELLUNG:
Alles hier ruft auf, was Oberflaeche und Berichte auch benutzen. Ein zweiter
Weg zu denselben Zahlen waere ein zweiter Ort, an dem sie auseinanderlaufen.

SPRACHE:
Jede Art, es anzusehen, nimmt ``sprache`` ("de", "en", "fr", "it"). Ohne
gilt die Vorgabe (:func:`opencivil.core.sprache.vorgabe`): in der App
«Python» die Sprache der Seite, sonst Deutsch.

    from opencivil import Projekt

    p = Projekt("Decke über EG")
    p.beton("C30/37")
    p.stahl("B500B")
    q = p.platte("Decke", h=300, x=[18, 12], y=[12, 12])
    q.einwirkung("Feld", M_Ed=100)
    ergebnis = p.rechnen()
    print(ergebnis.zusammenfassung())
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Dict, List, Optional

from opencivil import spannungsanalyse
from opencivil.bericht import konsole
from opencivil.bericht.latex_dokument import Ausgabeergebnis, schreibe
from opencivil.bericht.markdown import als_markdown
from opencivil.bericht.zusammenfassung import zusammenfassen
from opencivil.core.nachweis import NachweisUrteil
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import gueltig, vorgabe
from opencivil.core.wert import Wert
from opencivil.spannungsanalyse import Analyse

if TYPE_CHECKING:
    from opencivil.projekt import Aufbau, Projekt
    from opencivil.stabwerk.rechnung import Systembefund


@dataclass
class Ergebnis:
    """Ein gerechnetes Projekt."""

    projekt: "Projekt"
    aufbau: "Aufbau"
    loesung: Loesung

    # -- Urteile ------------------------------------------------------------

    @property
    def erfuellt(self) -> bool:
        """Ob alle gefuehrten Nachweise aufgehen -- die ausgeschalteten zaehlen nicht."""
        return self.loesung.alle_nachweise_erfuellt

    @property
    def urteile(self) -> List[NachweisUrteil]:
        """Die gefuehrten Urteile, so wie sie in der Zusammenfassung stehen."""
        return self.loesung.gefuehrte_urteile

    @property
    def stille_maengel(self) -> List[NachweisUrteil]:
        """Was ausgeschaltet ist und trotzdem nicht aufgeht."""
        return self.loesung.stille_maengel

    @property
    def warnungen(self) -> List[str]:
        """Was beim Aufbau aufgefallen ist -- etwa eine Platte ohne Einwirkung."""
        return [w.text for w in self.aufbau.warnungen]

    def urteile_von(self, bauteil: str) -> List[NachweisUrteil]:
        """Die gefuehrten Urteile einer Platte oder Analyse -- nach Name oder Kennung."""
        for b in self.aufbau.bauteile():
            if bauteil in (b.kennung, b.name):
                return self.aufbau.urteile_von(b.kennung, self.urteile)
        namen = ", ".join(f"'{b.name}'" for b in self.aufbau.bauteile())
        raise KeyError(f"Ein Bauteil '{bauteil}' gibt es nicht. Vorhanden: {namen}.")

    def wert(self, wert_id: str) -> Wert:
        """Ein einzelner gerechneter Wert, mit Einheit, Herkunft und Norm."""
        return self.loesung.wert(wert_id)

    def balkensystem(self, bauteil: str) -> "Systembefund":
        """
        Ein gerechnetes Balkensystem, eben oder im Raum -- nach Name oder
        Kennung: sein Ergebnis (``ergebnis``: Meldungen, Faelle mit
        Verschiebungen und Lagerkraeften) und je Fall die Verlaeufe der
        Schnittgroessen (``verlaeufe("Eigengewicht")``), in SI.
        """
        systeme = {**self.aufbau.balkensysteme, **self.aufbau.balkensysteme3d}
        for kennung, system in systeme.items():
            if bauteil in (kennung, system.name):
                return self.loesung.befund(system.rechnung)
        namen = ", ".join(f"'{s.name}'" for s in systeme.values())
        raise KeyError(f"Ein Balkensystem '{bauteil}' gibt es nicht. Vorhanden: {namen or 'keines'}.")

    def analysen(self) -> Dict[str, List[Analyse]]:
        """
        Die Spannung-Dehnung-Analysen je Platte -- Bilder, keine Nachweise.

        Dieselben, die die Oberflaeche zeichnet: je Fall das Querschnittsbild
        (Dehnungsebene, Spannungen, Schnittgroessen) oder die
        Momenten-Kruemmungs-Linie, in SI.
        """
        return spannungsanalyse.analysen(self.aufbau, self.loesung)

    # -- Ansehen ------------------------------------------------------------

    def zusammenfassung(self, sprache: Optional[str] = None) -> str:
        """Je Platte eine Tabelle der Nachweise -- wie in der Oberflaeche."""
        return konsole.zusammenfassung(zusammenfassen(self.aufbau, self.loesung),
                                       _sprache(sprache))

    def bericht(self, sprache: Optional[str] = None) -> str:
        """Der vollstaendige Bericht mit Herleitung, als Text."""
        return konsole.als_text(self.loesung, titel=self.projekt.name,
                                aufbau=self.aufbau, sprache=_sprache(sprache))

    def markdown(self, pfad: Optional[str | Path] = None, sprache: Optional[str] = None) -> str:
        """
        Der Bericht als Markdown, mit den Formeln als LaTeX-Mathe.

        Mit ``pfad`` auch als ``.md``-Datei abgelegt; zurueck kommt der Text
        in jedem Fall.
        """
        text = als_markdown(self.loesung, titel=self.projekt.name,
                            aufbau=self.aufbau, sprache=_sprache(sprache))
        if pfad is not None:
            datei = Path(pfad).with_suffix(".md")
            datei.parent.mkdir(parents=True, exist_ok=True)
            datei.write_text(text, encoding="utf-8")
        return text

    def latex(self, pfad: str | Path, *, pdf: bool = False,
              sprache: Optional[str] = None) -> Ausgabeergebnis:
        """
        Das LaTeX-Dokument, auf Wunsch auch als PDF.

        ``pdf`` ist aus, solange niemand es verlangt: uebersetzt wird mit dem,
        was auf dem Rechner an TeX liegt, und das ist nicht ueberall etwas.
        """
        return schreibe(self.loesung, pfad, titel=self.projekt.name, pdf=pdf,
                        aufbau=self.aufbau, sprache=_sprache(sprache))

    def __str__(self) -> str:
        return self.zusammenfassung()


def _sprache(sprache: Optional[str]) -> str:
    """Die genannte Sprache, geprueft -- ohne die Vorgabe (siehe Dateikopf)."""
    return vorgabe() if sprache is None else gueltig(sprache)
