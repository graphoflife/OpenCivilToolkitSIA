"""
opencivil/web/speicher.py -- was vom letzten Lauf noch gilt.

VERANTWORTUNG:
Behaelt je Bauteil die Loesung seines Laufs ueber Anfragen hinweg und gibt
sie zurueck, solange die Eingaben dieses Bauteils unveraendert sind. Wer eine
Zahl an Platte 2 aendert, soll nicht Platte 1 mitrechnen.

WARUM DAS NICHT DAS RECHENWERK MACHT:
Innerhalb eines Laufs ist es schon sparsam -- es rechnet nur, was die Ziele
brauchen, und jeden Wert einmal. Was ihm fehlt, ist das Gedaechtnis *zwischen*
zwei Laeufen, und das kann es sich nicht selbst geben: es sieht nur einen
fertigen Graphen und weiss nicht, welche Eingabe der Benutzer angefasst hat.
Das weiss nur, wer die Beschreibung entgegennimmt.

WORAN DIE GUELTIGKEIT HAENGT -- UND WARUM SO GROB:
Am **Abdruck** eines Bauteils: der JSON-Teil, aus dem es gebaut wird, plus die
Materialien, die es verwendet. Nicht feiner. Es waere verlockend, je Nachweis
zu pruefen und beim Aendern einer Einwirkung den Duktilitaetsnachweis stehen
zu lassen -- aber die Nachweise tragen ihre Lastfaelle im Bauch, nicht in
ihren Bezuegen. Ein Knickfall mit geaenderter Normalkraft haette denselben
Bezugsgraphen und dieselben Ausgabekennungen wie vorher; ein feiner Abdruck
saehe keinen Unterschied und gaebe ein falsches Ergebnis heraus, ohne dass
irgendwo etwas auffiele.

Die Regel ist deshalb: **lieber zu viel verwerfen als zu wenig.** Ein Abdruck,
der eine Aenderung uebersieht, liefert falsche Zahlen. Einer, der zu oft
verwirft, kostet Zeit. Von beiden Fehlern ist nur einer hinnehmbar.

WAS AUFBEWAHRT WIRD:
Die ganze :class:`~opencivil.core.rechenwerk.Loesung` des Bauteils: Werte,
Herleitung, Urteile und die Befunde -- Interaktionslinien, Fallergebnisse,
das Ergebnis eines Balkensystems. Die Bilder lesen dort, nicht an den
Rechenobjekten; die eines frischen Aufbaus taugen darum so gut wie die von
damals.

Daneben, in einem zweiten Speicher derselben Art, die Zeichendaten seiner
Spannung-Dehnung-Analysen, unter demselben Abdruck: sie lesen nur seinen
Eintrag, die Materialien und die Werte, die daraus folgen. Bis 2026-10-18
rechnete jede Rechnung alle Analysen neu, auch die unveraenderter Bauteile --
am Pruefprojekt «jeder Nachweis» zwei Drittel jeder Rechnung.

DIE BEFUNDE BEIM BAUEN:
Eine Querschnittsanalyse, die ihre Lastfaelle aus einem Balkensystem nimmt,
liest dessen Befund schon beim Bauen
(:meth:`~opencivil.projekt.aufbau.kern.Aufbau.befund_im_aufbau`), vor jeder
Loesung -- bis 2026-12-03 rechnete ihn darum jede Anfrage vor. Jetzt gibt
ihn ein Speicher derselben Art, unter dem Abdruck des Systems wie seine
Loesung (:class:`Befundvorrat`).

JE PROJEKT:
Ein Platz gehoert einem Bauteil eines Projekts, nach dem Namen des Projekts
und der Kennung -- in einer Mappe heisst jedes Projekt anders
(:class:`~opencivil.projekt.mappe.Mappe`). Nur nach der Kennung verwechselte
der Speicher nie etwas, das verhindert der Abdruck; aber zwei Projekte haben
oft dieselben Kennungen, jedes zaehlt von ``q1`` an, und jeder Wechsel
zwischen ihnen haette die Plaetze des anderen ueberschrieben und alles neu
gerechnet.
"""

from __future__ import annotations

import json
from typing import TYPE_CHECKING, Any, Callable, Dict, Generic, Mapping, Optional, Sequence, Tuple, TypeVar

from opencivil.projekt import BAUTEILE

if TYPE_CHECKING:
    from opencivil.projekt import Projekt

#: Was ein Speicher je Bauteil aufbewahrt -- eine Loesung oder Zeichendaten.
T = TypeVar("T")

#: Wie viele Bauteile hoechstens aufbewahrt werden. Ein Projekt mit mehr
#: Platten als das laeuft nicht langsamer als ohne Speicher -- es gewinnt nur
#: nichts mehr. Die Grenze ist gegen ein Gedaechtnis, das nie kleiner wird.
PLAETZE = 32


def abdruck(projekt_dict: Mapping[str, Any], kennung: str,
            bezuege: Sequence[str] = ()) -> str:
    """
    Der Fingerabdruck eines Bauteils: woran sich entscheidet, ob es noch gilt.

    Enthalten ist sein ganzer Eintrag und *alle* Materialien. Nicht nur die
    verwendeten: welches Material eine Lage benutzt, steht in derselben
    Beschreibung, und ein Vergleich, der erst herausfinden muss, welche
    Kennung wohin zeigt, waere genau die Stelle, an der man eines vergisst.
    Materialien sind ein paar Zeilen JSON; sie mitzuzaehlen kostet nichts.

    Dazu die Eintraege der Bauteile, deren Werte es liest (``bezuege``,
    :attr:`~opencivil.projekt.aufbau.Bauteil.bezuege`): ein Balkensystem
    rechnet mit der Dicke einer Platte, also gilt es nicht mehr, wenn sie
    sich aendert.
    """
    eintraege = {e.get("kennung"): e for art in BAUTEILE
                 for e in (projekt_dict.get(art.liste) or [])}
    return json.dumps(
        {"querschnitt": eintraege.get(kennung), "materialien": projekt_dict.get("materialien"),
         "bezuege": [eintraege.get(b) for b in bezuege]},
        sort_keys=True, ensure_ascii=False, default=str)


def abdruck_von(projekt: "Projekt", beschreibung: Mapping[str, Any], kennung: str) -> str:
    """
    Der :func:`abdruck` des Bauteils ``kennung`` -- mit den Bauteilen, deren
    Werte es liest, auch ueber mehrere Stufen
    (:meth:`~opencivil.projekt.projekt.Projekt.bezuege_von`).
    ``beschreibung`` ist ``projekt.als_dict()``, einmal gebildet.
    """
    return abdruck(beschreibung, kennung, projekt.bezuege_von(kennung))


class Ergebnisspeicher(Generic[T]):
    """
    Das Gedaechtnis zwischen zwei Anfragen.

    Ein Eintrag je Bauteil, geschluesselt nach Projekt und Kennung und nur
    gueltig, solange der Abdruck stimmt. Was darin liegt, sagt, wer ihn anlegt: die
    Loesung eines Laufs, der die Baustoffe mitgebracht bekam -- sie enthaelt
    nur, was das Bauteil selbst gerechnet hat --, oder die Zeichendaten
    seiner Analysen. Der Speicher liegt im Modul und damit im Prozess: beim
    Server ist das die laufende Sitzung, im Browser der offene Reiter. Eine
    Ablage auf der Platte waere ein zweiter Ort fuer dieselbe Wahrheit.
    """

    def __init__(self, plaetze: int = PLAETZE) -> None:
        self._eintraege: Dict[Tuple[str, str], Tuple[str, T]] = {}
        self._plaetze = plaetze
        self.treffer = 0
        self.fehlgriffe = 0

    def hole(self, projekt: str, kennung: str, stempel: str) -> Optional[T]:
        eintrag = self._eintraege.get((projekt, kennung))
        if eintrag is None or eintrag[0] != stempel:
            self.fehlgriffe += 1
            return None
        self.treffer += 1
        return eintrag[1]

    def merken(self, projekt: str, kennung: str, stempel: str, teil: T) -> None:
        platz = (projekt, kennung)
        if platz in self._eintraege:
            del self._eintraege[platz]
        elif len(self._eintraege) >= self._plaetze:
            # Der aelteste geht. Ein Wörterbuch behaelt seine Reihenfolge,
            # also ist das der erste Schluessel.
            del self._eintraege[next(iter(self._eintraege))]
        self._eintraege[platz] = (stempel, teil)

    def aufraeumen(self, projekt: str, kennungen) -> None:
        """Eintraege zu geloeschten Bauteilen des Projekts wegwerfen -- die anderer Projekte bleiben."""
        behalten = set(kennungen)
        for platz in [p for p in self._eintraege if p[0] == projekt and p[1] not in behalten]:
            del self._eintraege[platz]

    def leeren(self) -> None:
        self._eintraege.clear()
        self.treffer = self.fehlgriffe = 0

    @property
    def belegt(self) -> int:
        return len(self._eintraege)


class Befundvorrat:
    """
    Woher der Aufbau einer Anfrage die Befunde nimmt, die er schon beim Bauen
    braucht (:attr:`~opencivil.projekt.aufbau.kern.Aufbau.vorrat`): aus
    ``speicher``, solange der Abdruck des Bauteils derselbe ist, sonst
    gerechnet und dort gemerkt. Die Beschreibung bildet er erst, wenn einer
    fragt -- die meisten Projekte fragen nach keinem.
    """

    def __init__(self, speicher: Ergebnisspeicher[Any], projekt: "Projekt") -> None:
        self._speicher = speicher
        self._projekt = projekt
        self._beschreibung: Optional[Dict[str, Any]] = None

    def __call__(self, kennung: str, rechnen: Callable[[], Any]) -> Any:
        if self._beschreibung is None:
            self._beschreibung = self._projekt.als_dict()
        stempel = abdruck_von(self._projekt, self._beschreibung, kennung)
        befund = self._speicher.hole(self._projekt.name, kennung, stempel)
        if befund is None:
            befund = rechnen()
            self._speicher.merken(self._projekt.name, kennung, stempel, befund)
        return befund
