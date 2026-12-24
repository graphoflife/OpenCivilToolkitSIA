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
Spannung-Dehnung-Analysen, unter demselben Abdruck ohne die Lastfaelle: sie
lesen nur seinen Eintrag, die Materialien und die Werte, die daraus folgen. Bis 2026-10-18
rechnete jede Rechnung alle Analysen neu, auch die unveraenderter Bauteile --
am Pruefprojekt «jeder Nachweis» zwei Drittel jeder Rechnung.

DIE BEFUNDE BEIM BAUEN:
Eine Querschnittsanalyse, die ihre Lastfaelle aus einem Balkensystem nimmt,
liest dessen Befund schon beim Bauen
(:meth:`~opencivil.projekt.aufbau.kern.Aufbau.befund_im_aufbau`), vor jeder
Loesung -- bis 2026-12-03 rechnete ihn darum jede Anfrage vor. Jetzt gibt
ihn ein Speicher derselben Art, unter dem Abdruck des Systems wie seine
Loesung (:meth:`Lauf.befund`).

DER LAUF:
Eine Anfrage an ein Projekt geht ueber einen :class:`Lauf`: er baut das
Projekt, bildet seine Beschreibung einmal und nimmt aus den Speichern, was
noch gilt. Bis 2026-12-11 stand das im Dienst (:mod:`opencivil.web.dienst`),
in fuenf Funktionen, denen jede Anfrage Projekt, Aufbau und Beschreibung
einzeln reichte, und zwei davon bildeten die Beschreibung noch einmal.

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
from typing import (
    TYPE_CHECKING, Any, Callable, Collection, Dict, Generic, Iterable, Mapping, Optional, Sequence,
    Tuple, TypeVar,
)

from opencivil.core.berechnung import BerechnungsFehler
from opencivil.core.rechenwerk import Loesung
from opencivil.projekt import BAUTEILE
from opencivil.projekt.meldung import ProjektFehler, abbruch
from opencivil.spannungsanalyse.analysen import LIEST_NICHT
from opencivil.web import diagrammdaten

if TYPE_CHECKING:
    from opencivil.projekt import Aufbau, Projekt

#: Was ein Speicher je Bauteil aufbewahrt -- eine Loesung oder Zeichendaten.
Gemerkt = TypeVar("Gemerkt")

#: Wie viele Bauteile ein Speicher wenigstens aufbewahrt -- und hoechstens,
#: bis :meth:`Ergebnisspeicher.aufraeumen` ihn auf die Bauteile eines
#: Projekts einstellt: dann haben alle Platz. Bis 2026-12-03 blieb es bei
#: dieser Zahl, und ein Projekt mit mehr Bauteilen verdraengte bei jeder
#: Rechnung eines das naechste und traf nie: «Jeder Nachweis einmal», 63
#: Bauteile mit Nachweisen, rechnete warm 12.6 s statt 0.4 s (Benutzer:
#: «So viele wie Bauteile»). Eine Grenze bleibt, gegen ein Gedaechtnis, das
#: nie kleiner wird: was ein verlassenes Projekt zuruecklaesst. Zwei Projekte
#: in der Groesse des Beispiels haben nebeneinander Platz, sonst rechnete
#: jeder Wechsel alles neu: mit der Schwergewichtsmauer waren es 38, und
#: die 32 Plaetze von vorher reichten nicht mehr (2026-12-22), mit dem
#: Versatz 66 und die 64 nicht (2026-12-24). Je Beispiel sind es rund 15 MB.
PLAETZE = 128


def abdruck(projekt_dict: Mapping[str, Any], kennung: str,
            bezuege: Sequence[str] = (), ohne: Collection[str] = ()) -> str:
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

    ``ohne`` nennt Felder des Eintrags, die nicht zaehlen -- nur fuer eine
    Rechnung, die sie nachweislich nicht liest
    (:data:`~opencivil.spannungsanalyse.analysen.LIEST_NICHT`).
    """
    eintraege = {e.get("kennung"): e for art in BAUTEILE
                 for e in (projekt_dict.get(art.liste) or [])}
    eigen = {feld: w for feld, w in (eintraege.get(kennung) or {}).items() if feld not in ohne}
    return json.dumps(
        {"querschnitt": eigen, "materialien": projekt_dict.get("materialien"),
         "bezuege": [eintraege.get(b) for b in bezuege]},
        sort_keys=True, ensure_ascii=False, default=str)


def abdruck_von(projekt: "Projekt", beschreibung: Mapping[str, Any], kennung: str,
                ohne: Collection[str] = ()) -> str:
    """
    Der :func:`abdruck` des Bauteils ``kennung`` -- mit den Bauteilen, deren
    Werte es liest, auch ueber mehrere Stufen
    (:meth:`~opencivil.projekt.projekt.Projekt.bezuege_von`).
    ``beschreibung`` ist ``projekt.als_dict()``, einmal gebildet. Ein
    gebundener Eintrag steht in keiner Liste: er gilt, solange sein
    Fundament gilt, aus dem er entsteht.
    """
    besitzer = projekt.gebundene().get(kennung)
    if besitzer is not None:
        kennung = besitzer.kennung
    return abdruck(beschreibung, kennung, projekt.bezuege_von(kennung), ohne)


class Ergebnisspeicher(Generic[Gemerkt]):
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
        self._eintraege: Dict[Tuple[str, str], Tuple[str, Gemerkt]] = {}
        self._mindestens = self._plaetze = plaetze
        self.treffer = 0
        self.fehlgriffe = 0

    def hole(self, projekt: str, kennung: str, stempel: str) -> Optional[Gemerkt]:
        eintrag = self._eintraege.get((projekt, kennung))
        if eintrag is None or eintrag[0] != stempel:
            self.fehlgriffe += 1
            return None
        self.treffer += 1
        return eintrag[1]

    def hole_oder_rechne(self, projekt: str, kennung: str, stempel: str,
                         rechnen: Callable[[], Gemerkt]) -> Gemerkt:
        """Was :meth:`hole` gibt -- sonst ``rechnen()``, und das gemerkt (:meth:`merken`)."""
        teil = self.hole(projekt, kennung, stempel)
        if teil is None:
            teil = rechnen()
            self.merken(projekt, kennung, stempel, teil)
        return teil

    def merken(self, projekt: str, kennung: str, stempel: str, teil: Gemerkt) -> None:
        platz = (projekt, kennung)
        self._eintraege.pop(platz, None)
        # Die aeltesten gehen, bis er Platz hat -- nach einem grossen Projekt
        # mehr als einer. Ein Woerterbuch behaelt seine Reihenfolge, also ist
        # das der erste Schluessel.
        while len(self._eintraege) >= self._plaetze:
            del self._eintraege[next(iter(self._eintraege))]
        self._eintraege[platz] = (stempel, teil)

    def aufraeumen(self, projekt: str, kennungen: Iterable[str]) -> None:
        """
        Stellt den Speicher auf die Bauteile ``kennungen`` des Projekts ein:
        die Eintraege geloeschter wirft er weg -- die anderer Projekte
        bleiben --, und er macht Platz fuer alle, nie fuer weniger, als er
        bei seiner Geburt hatte. Wer ihn je Rechnung fuer alle Bauteile
        fuellt, ruft das vorher; sonst verdraengte eines das andere.
        """
        behalten = set(kennungen)
        for platz in [p for p in self._eintraege if p[0] == projekt and p[1] not in behalten]:
            del self._eintraege[platz]
        self._plaetze = max(self._mindestens, len(behalten))

    def leeren(self) -> None:
        self._eintraege.clear()
        self.treffer = self.fehlgriffe = 0

    @property
    def belegt(self) -> int:
        return len(self._eintraege)


#: Die Loesung je Bauteil, mit Herleitung: daraus setzt die Rechnung des
#: ganzen Projekts ihr Protokoll zusammen (:meth:`Lauf.alles`).
LOESUNGEN: Ergebnisspeicher[Loesung] = Ergebnisspeicher()

#: Die Zeichendaten der Spannung-Dehnung-Analysen eines Bauteils, unter
#: seinem Abdruck ohne die Lastfaelle (:meth:`Lauf.analysen`).
ANALYSEN: Ergebnisspeicher[list] = Ergebnisspeicher()

#: Die Loesung eines Bauteils ohne Herleitung (:meth:`Lauf.loesung_von`):
#: Zeichnung und Bilder fragen nach einer Aenderung nacheinander nach
#: demselben Bauteil, oft bevor das ganze Projekt gerechnet ist. Wenige
#: Plaetze -- gefragt wird nach dem, das gerade offen ist.
OHNE_HERLEITUNG: Ergebnisspeicher[Loesung] = Ergebnisspeicher(plaetze=4)

#: Die Diagramme einer Querschnittsanalyse, unter ihrem Abdruck und dem
#: Schnitt (:meth:`Lauf.diagramme`). Die Oberflaeche fragt nach jeder
#: Aenderung am Projekt neu, gleich wo; ob sich fuer diese Analyse etwas
#: geaendert hat, entscheidet erst der Abdruck.
DIAGRAMME: Ergebnisspeicher[dict] = Ergebnisspeicher()

#: Der Befund eines Balkensystems, den eine Querschnittsanalyse schon beim
#: Bauen liest, unter dem Abdruck des Systems (:meth:`Lauf.befund`).
BEFUNDE: Ergebnisspeicher[Any] = Ergebnisspeicher()


class Lauf:
    """
    Eine Anfrage an ein Projekt: sein Aufbau, und was davon vom letzten Mal
    noch gilt. Die Beschreibung des Projekts, aus der jeder Abdruck liest,
    bildet er einmal und erst, wenn einer fragt -- ein Aufbau aendert sie
    nicht, das zeigten am 2026-12-11 alle Beispiele.
    """

    def __init__(self, projekt: "Projekt") -> None:
        self.projekt = projekt
        self._beschreibung: Optional[Dict[str, Any]] = None
        self._befunde_eingestellt = False
        self._gescheitert: Dict[str, ProjektFehler] = {}
        self.aufbau: "Aufbau" = projekt.aufbauen(vorrat=self.befund)

    def ohne_gescheiterte(self, rechnen: Callable[[], Loesung]) -> Loesung:
        """
        ``rechnen()`` -- und wo die Rechnung eines Bauteils abbricht, noch
        einmal ohne dieses. Es haelt mit seinem Grund an wie eines, dem etwas
        fehlt (:func:`~opencivil.projekt.meldung.abbruch`), und der Rest
        rechnet weiter: was schon gerechnet ist, liegt im Speicher. Bis
        2026-12-21 fiel das ganze Projekt aus, mit einer Meldung aus dem Code.
        Ein gebundener Eintrag haelt sein Fundament an, aus dem er entsteht.
        """
        while True:
            try:
                return rechnen()
            except BerechnungsFehler as fehler:
                kennung = next((k for k, teil in self.aufbau.teile.items()
                                if fehler.berechnung_id.startswith(f"{teil.raum}.")), None)
                besitzer = self.projekt.gebundene().get(kennung)
                kennung = besitzer.kennung if besitzer is not None else kennung
                if kennung is None or kennung in self._gescheitert:
                    raise
                self._gescheitert[kennung] = abbruch(fehler)
                self.aufbau = self.projekt.aufbauen(vorrat=self.befund,
                                                    gescheitert=self._gescheitert)

    @property
    def beschreibung(self) -> Dict[str, Any]:
        """``projekt.als_dict()``, einmal gebildet."""
        if self._beschreibung is None:
            self._beschreibung = self.projekt.als_dict()
        return self._beschreibung

    def abdruck(self, kennung: str, ohne: Collection[str] = ()) -> str:
        """
        Der Fingerabdruck des Bauteils ``kennung`` (:func:`abdruck_von`).
        Einem Bauteil, dem noch etwas fehlt, sagt der Fehler, was
        (:meth:`~opencivil.projekt.aufbau.kern.Aufbau.bauteil`).
        """
        self.aufbau.bauteil(kennung)
        return abdruck_von(self.projekt, self.beschreibung, kennung, ohne)

    def alles(self) -> Loesung:
        """
        Das ganze Projekt gerechnet -- aber nur, was sich geaendert hat.

        Zuerst die Baustoffe: sie stehen am Anfang jeder Herleitung, und
        jedes Bauteil braucht sie. Dann Bauteil fuer Bauteil, jedes in einem
        eigenen Lauf des Rechenwerks, der die schon bekannten Werte
        mitbekommt und sie darum weder erneut rechnet noch erneut herleitet.
        Ein Bauteil, dessen Abdruck seit dem letzten Mal derselbe ist, wird
        gar nicht erst angefasst; sein Beitrag kommt fertig aus
        :data:`LOESUNGEN`. Ohne einen Nachweis wenigstens alle
        Materialkennwerte.

        Die Reihenfolge ist dieselbe wie ohne Speicher -- erst die Baustoffe,
        dann die Bauteile in der Reihenfolge der Beschreibung --, und daran
        haengt der Aufbau des Protokolls. Ein Zwischenspeicher, der die
        Reihenfolge verschoebe, aenderte den Bericht, und das waere keine
        Beschleunigung mehr, sondern eine andere Ausgabe.
        """
        return self.ohne_gescheiterte(self._alles)

    def _alles(self) -> Loesung:
        werk = self.aufbau.werk
        if not self.aufbau.alle_ziele():
            return werk.loese_alles()
        LOESUNGEN.aufraeumen(self.projekt.name, self.projekt.bauteilkennungen())
        gesamt = werk.loese(*self.aufbau.materialziele())
        bekannt = dict(gesamt.werte)
        for kennung, eigene in self.aufbau.ziele_je_bauteil():
            if eigene:
                teil = LOESUNGEN.hole_oder_rechne(
                    self.projekt.name, kennung, self.abdruck(kennung),
                    lambda: werk.loese(*eigene, bekannt=bekannt))   # noqa: B023 -- gleich gerufen
                gesamt.anhaengen(teil)
                bekannt.update(teil.werte)
        return gesamt

    def analysen(self, loesung: Loesung) -> Dict[str, list]:
        """
        Die Zeichendaten der Spannung-Dehnung-Analysen zu ``loesung``, je
        Bauteil -- aus :data:`ANALYSEN`, solange sein Abdruck ohne die
        Einwirkungen seiner Nachweise derselbe ist: eine Analyse liest nur den
        Eintrag ihres Bauteils, die Materialien und die Werte, die daraus
        folgen, und keinen Lastfall
        (:data:`~opencivil.spannungsanalyse.analysen.LIEST_NICHT`). Gerechnet
        werden nur die uebrigen, in einem Lauf. Bis 2026-10-18 rechnete jede
        Rechnung alle Analysen neu, auch die unveraenderter Bauteile -- am
        Pruefprojekt «jeder Nachweis» zwei Drittel jeder Rechnung.
        """
        faelle = self.aufbau.spannungsfaelle
        ANALYSEN.aufraeumen(self.projekt.name, faelle)
        stempel = {k: self.abdruck(k, LIEST_NICHT) for k in faelle}
        daten = {k: ANALYSEN.hole(self.projekt.name, k, s) for k, s in stempel.items()}
        neu = diagrammdaten.spannungsanalysen(
            self.aufbau, loesung, nur={k for k, d in daten.items() if d is None})
        for kennung, d in neu.items():
            ANALYSEN.merken(self.projekt.name, kennung, stempel[kennung], d)
        return {**daten, **neu}

    def loesung_von(self, kennung: str) -> Loesung:
        """
        Das eine Bauteil gerechnet: aus einem Speicher, wenn er es zu genau
        dieser Beschreibung noch hat -- nach einer Rechnung oder einer
        Anfrage hier --, sonst dieses eine, ohne Herleitung: wer hier fragt,
        will Werte und Bilder, und die Zeichnung fragt nach jeder Eingabe.
        In :data:`LOESUNGEN` kommt es nicht: daraus setzt die Rechnung das
        Protokoll zusammen, und dem fehlte dann die Herleitung.
        """
        stempel = self.abdruck(kennung)
        teil = LOESUNGEN.hole(self.projekt.name, kennung, stempel)
        if teil is not None:
            return teil
        aufbau = self.aufbau
        return OHNE_HERLEITUNG.hole_oder_rechne(
            self.projekt.name, kennung, stempel,
            lambda: aufbau.werk.loese(*aufbau.materialziele(), *aufbau.ziele_von(kennung),
                                      ohne_herleitung=True))

    def diagramme(self, kennung: str, schnitt: Tuple[str, float]) -> Dict[str, Any]:
        """
        Die Diagramme der Querschnittsanalyse ``kennung``, geschnitten, wo
        ``schnitt`` sagt: welche Groesse fest ist und ihr Wert
        (:func:`~opencivil.web.diagrammdaten.analyse`) -- aus
        :data:`DIAGRAMME`, solange Abdruck und Schnitt dieselben sind.
        """
        fest, wert = schnitt
        return DIAGRAMME.hole_oder_rechne(
            self.projekt.name, kennung, f"{self.abdruck(kennung)}|{fest}|{wert!r}",
            lambda: diagrammdaten.analyse(self.aufbau, self.loesung_von(kennung), kennung, schnitt))

    def befund(self, kennung: str, rechnen: Callable[[], Any]) -> Any:
        """
        Der Befund, den der Aufbau schon beim Bauen liest
        (:attr:`~opencivil.projekt.aufbau.kern.Aufbau.vorrat`): aus
        :data:`BEFUNDE`, solange der Abdruck des Bauteils derselbe ist, sonst
        gerechnet und dort gemerkt. Beim ersten stellt er den Speicher auf
        das Projekt ein (:meth:`Ergebnisspeicher.aufraeumen`); die meisten
        Projekte fragen nach keinem. Gefragt wird, bevor der Aufbau fertig
        ist -- darum ohne :meth:`abdruck`, der ihn liest. Bis 2026-12-11 tat
        das eine eigene Klasse, mit einer eigenen Beschreibung des Projekts.
        """
        if not self._befunde_eingestellt:
            BEFUNDE.aufraeumen(self.projekt.name, self.projekt.bauteilkennungen())
            self._befunde_eingestellt = True
        stempel = abdruck_von(self.projekt, self.beschreibung, kennung)
        return BEFUNDE.hole_oder_rechne(self.projekt.name, kennung, stempel, rechnen)
