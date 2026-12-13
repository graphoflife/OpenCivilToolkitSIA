"""
Die Namen der Faelle eines Bauteils -- je Liste verschieden, auch als Kennung.

Die Nachweise legen ihre Ergebniswerte unter dem Fallnamen ab -- M-N,
Querkraft und Stahlspannung alle drei. Zwei Kombinationen gleichen Namens
fielen darum auf einen Eintrag zusammen: der zweite ueberschrieb den ersten,
und in der Tabelle fehlte eine Zeile. Kein Fehler, keine Warnung, eine Zahl
weniger.

Verschiedene Namen koennen dieselbe Kennung ergeben: «Wand A» und «Wand-A»
werden beide zu «Wand_A» (:func:`~opencivil.core.wert.kennung_aus`). Das
Rechenwerk wiese den zweiten zurueck, aber mit einer Meldung ueber Wert-IDs,
die an der Maske niemand versteht. Bis 2026-10-17 pruefte das nur drei der
neun Listen.

Gemeldet statt umbenannt: welcher der beiden gemeint war, weiss nur der
Benutzer, und ein von selbst angehaengtes «(2)» stuende danach in seinem
Bericht. Eine Regel, an zwei Orten gefragt:

* am Namensfeld, bevor es einen Namen uebernimmt (:meth:`Fallnamen.grund`,
  ``eintrag_pruefen`` im Dienst, fuer jeden Fall, dessen Name neu ist; bis
  2026-12-11 hatte es eine eigene Anfrage). Bis 2026-11-19 nahm das Feld
  jeden Namen, und erst das Bauteil sagte oben im Fenster, dass er doppelt
  ist -- die sechs Fenster der Spannung-Dehnung-Analysen teilen sich aber
  eine Liste, und der Doppelgaenger stand oft in einem, das nicht offen
  war. Darum sagt die Meldung, wo der andere steht (Benutzer, 2026-11-19);
* vor dem Rechnen (:meth:`Fallnamen.widersprueche`), fuer eine bearbeitete Datei.
  Nicht beim Oeffnen: ein Projekt, das sich wegen zweier gleicher Namen
  nicht mehr oeffnen liesse, waere schlimmer als eine Meldung.

Welche Listen ein Bauteil hat, sagt es selbst (``fallnamen()`` jedes
Eintrags, ohne eigene keine).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Iterable, Iterator, Tuple

from opencivil.core.sprache import T, verbunden
from opencivil.core.wert import kennung_aus
from opencivil.projekt.meldung import ProjektFehler

#: Ein Name und was die Meldung ueber seinen Ort sagt -- leer, wo alle Faelle
#: der Liste in einem Fenster stehen: «im Fenster «Momenten-Krümmungs-Linie»».
Benannt = Tuple[str, str]


@dataclass(frozen=True)
class Fallnamen:
    """Eine Liste von Faellen eines Bauteils, deren Namen sich unterscheiden muessen."""

    pfad: str
    """Wo die Liste im Bauteil steht, mit Punkten: ``knickfaelle``, ``verformung.faelle``."""

    was: str
    """Wie ein Fall der Liste in der Meldung heisst: «Knicknachweis»."""

    namen: Tuple[Benannt, ...]
    """Je Fall der Liste Name und Ort, in ihrer Reihenfolge."""

    vergeben: Tuple[Benannt, ...] = ()
    """
    Namen, die in der Liste schon gelten, ohne dass ein Fall darin sie
    traegt -- die aus der Tragsicherheit abgeleiteten Lastfaelle.
    """

    @classmethod
    def aus(cls, pfad: str, was: str, faelle: Iterable[Any],
            ort: Callable[[Any], str] = lambda fall: "",
            vergeben: Iterable[Benannt] = ()) -> Fallnamen:
        """Aus den Faellen selbst; ``ort`` sagt je Fall, wo er steht."""
        return cls(pfad, was, tuple((f.name, ort(f)) for f in faelle), tuple(vergeben))

    def grund(self, index: int, name: str) -> str:
        """
        Warum der Fall an ``index`` nicht ``name`` heissen darf -- leer, wenn
        er darf. Fuer das Namensfeld: der Name gegen jeden anderen der Liste.
        """
        return self._grund(name, (*self.vergeben, *self.namen[:index], *self.namen[index + 1:]))

    def widersprueche(self, wo: str) -> Iterator[ProjektFehler]:
        """
        Vor dem Rechnen: jeder Name gegen die vor ihm, je doppelter ein
        Fehler. ``wo`` nennt das Bauteil.
        """
        for i, (name, _) in enumerate(self.namen):
            grund = self._grund(name, (*self.vergeben, *self.namen[:i]))
            if grund:
                yield ProjektFehler(
                    T("{grund}. Die Nachweise legen ihre Ergebnisse unter dem Fallnamen ab – zwei"
                      " solche Namen ergäben eine Zeile statt zwei.", grund=grund),
                    wo=wo, falsch=True)

    def _grund(self, name: str, andere: Iterable[Benannt]) -> str:
        """«Feld» ist als Verformungsfall schon vergeben -- oder leer."""
        kennung = kennung_aus(name)
        for anderer, ort in andere:
            if kennung_aus(anderer) == kennung:
                grund = T("«{name}» ist als {was} schon vergeben", name=name, was=self.was)
                if ort:
                    grund = verbunden([grund, ort], ", ")
                if anderer != name:
                    grund = T("{grund}, als «{anderer}» – die beiden unterscheiden sich nur in "
                              "Satz- oder Leerzeichen", grund=grund, anderer=anderer)
                return grund
        return ""
