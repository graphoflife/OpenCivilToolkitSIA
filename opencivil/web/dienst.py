"""
opencivil/web/dienst.py -- Der Rechendienst, unabhaengig vom Transportweg.

VERANTWORTUNG:
Nimmt eine Anfrage als gewoehnliches ``dict`` entgegen und gibt die Antwort als
``dict`` zurueck. Von HTTP weiss dieser Baustein nichts, vom Dateisystem auch
nichts, und einen Unterprozess startet er nie.

WARUM DAS WICHTIG IST:
Die Oberflaeche laeuft auf zwei Wegen -- auf dem Rechner ueber
:mod:`opencivil.web.server` mit CPython, im Browser ueber ``web/js/kern.js`` mit
Pyodide. Beide Wege sind bloss duenne Huellen um genau dieses Modul. Damit ist
baulich ausgeschlossen, dass im Browser etwas *nachgebaut* wird: es gibt nur
eine einzige Rechenimplementierung, und die ist Python.

Was eine Huelle beisteuern darf, ist alles, was ihre Umgebung eigen hat -- der
Server etwa die Uebersetzung des Berichts zu PDF, der Browser das Ablegen des
Projekts im Speicher des Browsers. Gerechnet wird in beiden Faellen hier.

EIGENSTAENDIG NUTZBAR::

    from opencivil.web.dienst import bearbeite
    antwort = bearbeite("rechnen", {"projekt": {...}})
    print(antwort.status, antwort.daten["werte"])
"""

from __future__ import annotations

import json
import traceback
from dataclasses import dataclass, field
from typing import Any, Dict, Mapping, Optional, Sequence

from opencivil import bewehrungssuche
from opencivil.bericht.latex_dokument import als_tex
from opencivil.bericht.markdown import als_markdown
from opencivil.core.rechenwerk import Loesung, RechenwerkFehler
from opencivil.core.sprache import satzanfang
from opencivil.projekt import Aufbau, FachwerkmodellEintrag, Mappe, Projekt, ProjektFehler
from opencivil.projekt import beispielsammlung
from opencivil.projekt.blechdecken import BlechdeckeEintrag
from opencivil.projekt.lesen import inhalt_pruefen
from opencivil.projekt.meldung import ort_von
from opencivil.projekt.staebe import MitStaeben
from opencivil.querschnitt import profilblech, vorlagen
from opencivil.querschnitt.widerstandsflaeche import GROESSEN
from opencivil.stahlprofile import lage as profillage
from opencivil.web import (
    diagrammdaten, fachwerkdaten, katalogdaten, loesungsdaten, speicher, zeichendaten,
    zeichengeometrie,
)
from opencivil.web.anfrage import Anfrage, DienstFehler
from opencivil.web.umschlag import endlich, fehlerdaten, umschlag

#: Das Gedaechtnis zwischen zwei Anfragen -- siehe :mod:`opencivil.web.speicher`.
#: Im Modul und damit im Prozess: beim Server die laufende Sitzung, im Browser
#: der offene Reiter.
SPEICHER: speicher.Ergebnisspeicher[Loesung] = speicher.Ergebnisspeicher()

#: Dasselbe fuer die Zeichendaten der Spannung-Dehnung-Analysen, je Bauteil
#: unter demselben Abdruck wie seine Loesung (:func:`_analysen`).
ANALYSEN: speicher.Ergebnisspeicher[list] = speicher.Ergebnisspeicher()

#: Und fuer die Loesung eines Bauteils ohne Herleitung (:func:`_bauteil_rechnen`):
#: Zeichnung und Bilder fragen nach einer Aenderung nacheinander nach demselben
#: Bauteil, oft bevor das ganze Projekt gerechnet ist. Wenige Plaetze -- gefragt
#: wird nach dem, das gerade offen ist.
OHNE_HERLEITUNG: speicher.Ergebnisspeicher[Loesung] = speicher.Ergebnisspeicher(plaetze=4)

#: Und fuer die Diagramme einer Querschnittsanalyse, unter ihrem Abdruck und
#: dem Schnitt (:func:`analysediagramme`). Die Oberflaeche fragt nach jeder
#: Aenderung am Projekt neu, gleich wo; ob sich fuer diese Analyse etwas
#: geaendert hat, entscheidet erst der Abdruck hier.
DIAGRAMME: speicher.Ergebnisspeicher[dict] = speicher.Ergebnisspeicher()

#: Und fuer den Befund eines Balkensystems, den eine Querschnittsanalyse schon
#: beim Bauen liest, unter dem Abdruck des Systems (:func:`_aufbauen`).
BEFUNDE: speicher.Ergebnisspeicher[Any] = speicher.Ergebnisspeicher()


@dataclass(frozen=True)
class Antwort:
    """Was der Dienst zurueckgibt: Nutzlast plus Status nach HTTP-Art."""

    daten: Dict[str, Any] = field(default_factory=dict)
    status: int = 200

    @property
    def ist_fehler(self) -> bool:
        return self.status >= 400


# ===========================================================================
# Die einzelnen Anfragen
# ===========================================================================


#: Name der Anfrage -> Anfrage. Diese Namen sind der ganze Vertrag zwischen
#: Oberflaeche und Kern; beide Huellen reichen sie unveraendert durch.
ANFRAGEN: Dict[str, Anfrage] = {}


def anfrage(funktion) -> Anfrage:
    """
    Macht ``funktion`` zu einer Anfrage des Dienstes, unter ihrem Namen: ihre
    Parameter sind die Felder des Rumpfs (:class:`~opencivil.web.anfrage.Anfrage`).
    """
    ANFRAGEN[funktion.__name__] = gelesen = Anfrage.aus(funktion)
    return gelesen


def _aufbauen(projekt: Projekt) -> Aufbau:
    """Der Aufbau einer Anfrage, mit dem Gedaechtnis fuer die Befunde beim Bauen (:data:`BEFUNDE`)."""
    return projekt.aufbauen(vorrat=speicher.Befundvorrat(BEFUNDE, projekt))


@anfrage
def katalog() -> Dict[str, Any]:
    """Normsorten, Kennwertvorlagen und Einheiten -- alles, was fest steht."""
    return katalogdaten.katalog()


@anfrage
def beispiel() -> Dict[str, Any]:
    """
    Die Mappe, mit der eine leere Oberflaeche startet: das Beispielprojekt
    mit den Sandboxen, mit der Datenfassung von heute.
    """
    projekt = Projekt.beispiel()
    projekt.sandboxen_anlegen()
    return {"mappe": Mappe([projekt]).als_dict()}


@anfrage
def mappe_oeffnen(mappe: Any, frisch: bool = False) -> Dict[str, Any]:
    """
    Eine Mappe, wie die Oberflaeche sie zeigt -- die Projekte, die sie im
    Browser ablegt, speichert und oeffnet: geprueft, aufgeraeumt und in jedem
    Projekt mit allen Sandboxen. Mit ``frisch`` beginnt jede Sandbox neu, wie
    beim Laden der Seite; sonst stehen sie da, wie gespeichert (Benutzer,
    2026-11-20). Eine Datei einer aelteren Datenfassung kommt in der Form
    von heute zurueck, und ``angepasst`` sagt, was dabei angepasst ist
    (:meth:`~opencivil.projekt.mappe.Mappe.oeffnen`).
    """
    geoeffnet, angepasst = Mappe.oeffnen(mappe)
    for projekt in geoeffnet.projekte:
        projekt.sandboxen_anlegen(frisch=frisch)
    return {"mappe": geoeffnet.als_dict(), "angepasst": angepasst}


@anfrage
def sandbox_zuruecksetzen(projekt: Projekt, liste: str) -> Dict[str, Any]:
    """
    ↺ an der Sandbox einer App: ``{projekt, liste}`` hinein, die frische
    Sandbox hinaus -- mit ihrer Kennung, an ihrem Platz
    (:meth:`~opencivil.projekt.projekt.Projekt.sandbox_zuruecksetzen`).
    """
    return {"eintrag": projekt.sandbox_zuruecksetzen(liste).als_dict()}


@anfrage
def sandboxbeispiele(liste: str) -> Dict[str, Any]:
    """
    Die Beispiele der Sandbox einer App: ``{liste}`` hinein, je Beispiel
    Titel, Beschreibung und die Apps, deren Sandbox es mit fuellt, hinaus
    (:func:`~opencivil.projekt.beispielsammlung.angebot`).
    """
    return {"beispiele": beispielsammlung.angebot(liste)}


@anfrage
def sandboxbeispiel_laden(projekt: Projekt, liste: str, titel: str) -> Dict[str, Any]:
    """
    Ein Beispiel in die Sandbox: ``{projekt, liste, titel}`` hinein; je App
    ihre neue Sandbox, die Materialien, die das Projekt dafuer neu bekam, und
    die vergebenen Nummern hinaus (:func:`~opencivil.projekt.beispielsammlung.laden`).
    """
    geladen = beispielsammlung.laden(projekt, liste, titel)
    return {"sandboxen": {app: e.als_dict() for app, e in geladen.sandboxen.items()},
            "materialien": [m.als_dict() for m in geladen.materialien],
            "vergeben": projekt.vergeben}


@anfrage
def rechnen(projekt: Projekt, ziele: Sequence[str] = ()) -> Dict[str, Any]:
    """
    Rechnet ein Projekt durch.

    Ohne ``ziele`` wird alles gerechnet, was die Nachweise brauchen. Mit
    ``ziele`` genau diese -- dann loest das Rechenwerk rueckwaerts auf und
    meldet, welche Eingabe fehlt; ``kurzform`` sind dann ihre Formeln in
    zwei, drei Zeilen (:mod:`opencivil.core.kurzform`).
    """
    aufbau = _aufbauen(projekt)
    if ziele:
        unbekannt = [z for z in ziele if aufbau.werk.definition(z) is None]
        if unbekannt:
            # Welche, sagt die Antwort auch als Liste: daran erkennt die Seite
            # einen geloeschten Fall (``teillauf`` in app.js).
            raise DienstFehler(400, f"Unbekannte Ziele: {', '.join(unbekannt)}",
                               unbekannt=unbekannt)
        # Rueckverfolgung: genau diese Ziele, ohne Zwischenspeicher. Ein
        # Teillauf darf den Speicher weder fuellen noch benutzen -- er rechnet
        # absichtlich nicht alles, und ein halbes Ergebnis als ganzes
        # aufzubewahren waere der Weg zu Zahlen, die niemand erklaeren kann.
        # Aus demselben Grund keine Bilder und Tabellen: das Auge zeigt die
        # Herleitung, ihre Warnungen und darueber die Kurzform. Bis
        # 2026-12-10 rechnete er auch die Bilder, mit den Werten, die er
        # hatte, und eine Analyse ohne ihre Werte hiess «keine Bewehrung».
        loesung = aufbau.werk.loese(*ziele)
        return {**loesungsdaten.loesung_dict(loesung), "warnungen": loesungsdaten.warnungen(aufbau),
                "kurzform": loesungsdaten.kurzform_liste(loesung.protokoll, list(ziele))}

    beschreibung = projekt.als_dict()
    if not aufbau.alle_ziele():
        # Kein Nachweis vorhanden -- dann wenigstens alle Materialkennwerte.
        loesung = aufbau.werk.loese_alles()
    else:
        loesung = _stromabwaerts(projekt, aufbau, beschreibung)
    analysen = _analysen(projekt, beschreibung, aufbau, loesung)
    return {**loesungsdaten.loesung_dict(loesung, aufbau, spannungsanalysen=analysen),
            "obergrenzen": loesungsdaten.obergrenzen(projekt)}


def _stromabwaerts(projekt: Projekt, aufbau, beschreibung: Mapping[str, Any]) -> Loesung:
    """
    Alles rechnen -- aber nur, was sich geaendert hat.

    Zuerst die Baustoffe: sie stehen am Anfang jeder Herleitung und jede
    Platte braucht sie. Dann Platte fuer Platte, jede in einem eigenen Lauf,
    der die schon bekannten Werte mitbekommt und sie darum weder erneut
    rechnet noch erneut herleitet. Eine Platte, deren Abdruck seit dem letzten
    Mal derselbe ist, wird gar nicht erst angefasst; ihr Beitrag kommt
    fertig aus dem Speicher.

    Die Reihenfolge ist dieselbe wie vorher -- erst die Baustoffe, dann die
    Bauteile in der Reihenfolge der Beschreibung --, und daran haengt der
    Aufbau des Protokolls. Ein Zwischenspeicher, der die Reihenfolge
    verschoebe, aenderte den Bericht, und das waere keine Beschleunigung mehr,
    sondern eine andere Ausgabe.
    """
    SPEICHER.aufraeumen(projekt.name, [e.kennung for e in projekt.bauteile()])

    materialziele = aufbau.materialziele()
    gesamt = aufbau.werk.loese(*materialziele)
    bekannt = dict(gesamt.werte)

    for kennung, eigene in aufbau.ziele_je_bauteil():
        if not eigene:
            continue
        stempel = _abdruck(projekt, beschreibung, aufbau, kennung)
        teil = SPEICHER.hole(projekt.name, kennung, stempel)
        if teil is None:
            teil = aufbau.werk.loese(*eigene, bekannt=bekannt)
            SPEICHER.merken(projekt.name, kennung, stempel, teil)
        gesamt.anhaengen(teil)
        bekannt.update(teil.werte)
    return gesamt


def _analysen(projekt: Projekt, beschreibung: Mapping[str, Any], aufbau,
              loesung: Loesung) -> Dict[str, list]:
    """
    Die Zeichendaten der Spannung-Dehnung-Analysen, je Bauteil -- aus dem
    Speicher, solange sein Abdruck derselbe ist wie bei seiner Loesung: eine
    Analyse liest nur den Eintrag ihres Bauteils, die Materialien und die
    Werte, die daraus folgen. Gerechnet werden nur die uebrigen, in einem
    Lauf. Bis 2026-10-18 rechnete jede Rechnung alle Analysen neu, auch die
    unveraenderter Bauteile -- am Pruefprojekt «jeder Nachweis» zwei Drittel
    jeder Rechnung.
    """
    ANALYSEN.aufraeumen(projekt.name, aufbau.spannungsfaelle)
    stempel = {k: _abdruck(projekt, beschreibung, aufbau, k) for k in aufbau.spannungsfaelle}
    daten = {k: ANALYSEN.hole(projekt.name, k, s) for k, s in stempel.items()}
    neu = diagrammdaten.spannungsanalysen(
        aufbau, loesung, nur={k for k, d in daten.items() if d is None})
    for kennung, d in neu.items():
        ANALYSEN.merken(projekt.name, kennung, stempel[kennung], d)
    return {**daten, **neu}


def _abdruck(projekt: Projekt, beschreibung: Mapping[str, Any], aufbau, kennung: str) -> str:
    """
    Der Fingerabdruck eines Bauteils (:func:`~opencivil.web.speicher.abdruck_von`).
    Einem Bauteil, dem noch etwas fehlt, sagt der Fehler, was (:meth:`Aufbau.bauteil`).
    """
    aufbau.bauteil(kennung)
    return speicher.abdruck_von(projekt, beschreibung, kennung)


def _bauteil_rechnen(projekt: Projekt, aufbau, kennung: str) -> Loesung:
    """
    Ein Bauteil gerechnet: aus einem Zwischenspeicher, wenn er es zu genau
    dieser Beschreibung noch hat -- nach einer Rechnung oder einer Anfrage
    hier --, sonst dieses eine, ohne Herleitung: wer hier fragt, will Werte
    und Bilder, und die Zeichnung fragt nach jeder Eingabe. In
    :data:`SPEICHER` kommt es nicht: daraus setzt die Rechnung das Protokoll
    zusammen, und dem fehlte dann die Herleitung.
    """
    stempel = _abdruck(projekt, projekt.als_dict(), aufbau, kennung)
    for vorrat in (SPEICHER, OHNE_HERLEITUNG):
        teil = vorrat.hole(projekt.name, kennung, stempel)
        if teil is not None:
            return teil
    teil = aufbau.werk.loese(*aufbau.materialziele(), *aufbau.ziele_von(kennung),
                             ohne_herleitung=True)
    OHNE_HERLEITUNG.merken(projekt.name, kennung, stempel, teil)
    return teil


@anfrage
def bericht(projekt: Projekt, nur: str = "") -> Dict[str, Any]:
    """
    Baut den Bericht als LaTeX-Dokument und als Markdown, beide als
    Zeichenkette.

    Geschrieben wird hier nichts: wohin der Bericht kommt, sagt, wer fragt --
    der Zugang fuer Claude (:func:`opencivil.mcp.werkzeuge.bericht`).

    Mit ``nur``, der Kennung eines Bauteils, steht nur dieses darin, mit den
    Materialien (:meth:`~opencivil.projekt.projekt.Projekt.nur`) -- auch eine
    Sandbox: wer nach ihr fragt, meint sie. So holt der MCP-Zugang die
    Herleitung eines Eintrags.
    """
    # Sonst ohne die Sandboxen: sie sind zum Ausprobieren da (Benutzer, 2026-11-20).
    projekt = projekt.nur(nur) if nur else projekt.ohne_sandboxen()
    aufbau = _aufbauen(projekt)
    gewuenscht = aufbau.berichtsziele()
    loesung = (aufbau.werk.loese(*gewuenscht) if gewuenscht
               else aufbau.werk.loese_alles())

    untertitel = "OpenCivilToolkitSIA – Berechnung nach den Normen des SIA"
    return {
        "tex": als_tex(loesung, titel=projekt.name, untertitel=untertitel,
                       aufbau=aufbau),
        "markdown": als_markdown(loesung, titel=projekt.name,
                                 untertitel=untertitel, aufbau=aufbau),
        "dateiname": dateiname(projekt.name),
    }


def dateiname(name: str) -> str:
    """Macht aus einem Projektnamen einen brauchbaren Dateinamen."""
    gesaeubert = "".join(z if z.isalnum() or z in "-_" else "_" for z in name)
    return gesaeubert.strip("_") or "bericht"


@anfrage
def bewehrung_suchen(projekt: Projekt, kennung: str) -> Dict[str, Any]:
    """
    Sucht zu einer Platte die kleinste Bewehrung und gibt sie zurueck -- mit
    «Plattendicke optimieren» auch die duennste Platte dazu.

    Gerechnet, nicht gesetzt: zurueck kommt das gefundene Projekt, und ob die
    Oberflaeche es uebernimmt, entscheidet sie. So bleibt der Knopf ein
    einzelner Schritt, den man sieht und rueckgaengig machen kann -- und
    nicht eine Bewehrung, die sich bei jeder Eingabe im Hintergrund aendert.

    Wie gesucht wird, steht an der Platte und nur dort. Frueher liess sich
    jede Einstellung mit dem Rumpf uebersteuern, per ``rumpf.get(...) or
    eintrag...`` -- und das ``or`` las eine Null als «nicht angegeben»: ein
    Mindestdurchmesser 0, also «kein Minimum», wurde still zur Vorgabe der
    Platte. Zwei Quellen fuer dieselbe Zahl, und die Oberflaeche benutzte die
    zweite ohnehin nie.
    """
    eintrag = projekt.querschnitt(kennung)
    # Der Modus ist beim Lesen geprueft. Die Teilungen prueft ihr Feld, vor
    # jeder Suche (:func:`~opencivil.bewehrungssuche.bewertung.vorab_pruefen`);
    # bis 2026-11-20 tat es hier ein zweites Mal ein eigener Satz.
    modus = eintrag.automatik_modus

    wie = {"teilungen": eintrag.automatik_teilungen,
           "mindestdurchmesser": eintrag.automatik_mindestdurchmesser}
    # Mit «Bügel mitsuchen» tragen die Querkraft die Buegel, die die
    # Buegelsuche danach findet: die Laengssuche prueft sie nicht (Benutzer,
    # 2026-11-19), auch ohne Buegel nicht -- sonst hinge ihr Ergebnis daran,
    # ob vorher welche lagen. Bis dahin scheiterte sie bei V_Ed = 400 kN/m an
    # der Querkraft, mit den alten Buegeln ⌀10@200 wie ohne, und erst ein
    # zweiter Klick fand die Laengsbewehrung zu den neuen.
    laengs = projekt
    if eintrag.automatik_querkraft:
        laengs = projekt.nur(kennung)
        laengs.querschnitt(kennung).ohne_querkraft()
    dicke = None
    if eintrag.automatik_dicke:
        dicke = bewehrungssuche.dicke_suchen(laengs, kennung, modus=modus, **wie)
        ergebnis = dicke.suche or bewehrungssuche.Suchergebnis(modus=modus)
    else:
        ergebnis = bewehrungssuche.suche(laengs, kennung, modus=modus, **wie)
    # Nur, was jemand liest: die Oberflaeche nimmt gefunden, Begruendung,
    # Duktilitaet, Buegel, Dicke und das fertige Projekt.
    antwort: Dict[str, Any] = {
        "gefunden": ergebnis.gefunden and (dicke is None or dicke.gefunden),
        "begruendung": (dicke or ergebnis).begruendung,
        # Gesucht wird ohne Duktilitaet -- sie wird durch mehr Stahl
        # schlechter. Verschwiegen wird sie darum nicht; ``None``: nichts
        # zu sagen.
        "duktilitaet": ergebnis.duktilitaet,
        "duktilitaet_erfuellt": ergebnis.duktilitaet_erfuellt,
    }
    if dicke is not None:
        antwort["dicke"] = {
            "h": dicke.h,
            "versuche": [{"h": v.h, "geht": v.geht} for v in dicke.versuche],
        }
    if antwort["gefunden"]:
        if dicke is not None:
            eintrag.h = dicke.h
        bewehrungssuche.uebernehmen(projekt, kennung, ergebnis.beste)

    # Die Buegel erst danach, gegen die Querkraft: sie haengen an der
    # Laengsbewehrung, weil die statische Hoehe in den Querkraftwiderstand
    # eingeht.
    if eintrag.automatik_querkraft:
        buegel = bewehrungssuche.buegel_suchen(
            projekt, kennung, teilungen=eintrag.automatik_querkraft_teilungen)
        antwort["buegel"] = {
            "gefunden": buegel.gefunden, "durchmesser": buegel.durchmesser,
            "teilung": buegel.teilung, "begruendung": buegel.begruendung,
        }
        if buegel.gefunden:
            bewehrungssuche.buegel_uebernehmen(projekt, kennung, buegel)

    antwort["projekt"] = projekt.als_dict()
    return antwort


@anfrage
def verweise(projekt: Projekt, kennung: str) -> Dict[str, Any]:
    """
    Wer auf einen Eintrag zeigt: ``{projekt, kennung}`` hinein, die Bauteile
    mit Kennung und Name hinaus (:meth:`~opencivil.projekt.projekt.Projekt.verweise`).
    Die Oberflaeche fragt, bevor sie ein Material oder Bauteil loescht --
    eine eigene Liste dort kannte den Buegelstahl nicht.
    """
    return {"verweise": [{"kennung": e.kennung, "name": e.name}
                         for e in projekt.verweise(kennung)]}


@anfrage
def fallname(projekt: Projekt, kennung: str, pfad: str, index: int, name: str) -> Dict[str, Any]:
    """
    Ob ein Fall so heissen darf: ``{projekt, kennung, pfad, index, name}``
    hinein -- das Bauteil, die Liste darin (``knickfaelle``,
    ``verformung.faelle``), der Fall und der neue Name --, ``{grund}`` hinaus,
    leer, wenn er darf. Das Namensfeld fragt, bevor es einen Namen
    uebernimmt; die Regel ist dieselbe wie vor dem Rechnen
    (:mod:`~opencivil.projekt.fallnamen`).
    """
    bauteil = projekt.bauteil(kennung)
    for liste in bauteil.fallnamen():
        if liste.pfad == pfad and 0 <= index < len(liste.namen):
            return {"grund": liste.grund(index, name)}
    raise DienstFehler(400, f"Einen Fall {index + 1} unter '{pfad}' hat {bauteil.name} nicht.")


@anfrage
def eintrag_pruefen(projekt: Projekt, eintrag: dict) -> Dict[str, Any]:
    """
    Was sich an einem Bauteil widerspräche, wenn ein Feld es so änderte:
    ``{projekt, eintrag}`` hinein -- das Projekt, wie es ist, und das
    Bauteil mit der neuen Zahl --, ``{grund}`` hinaus, leer, wenn nichts
    Neues. Was nur fehlt, zählt nicht, nur ein Widerspruch (``falsch``), und
    nur einer, den die Änderung bringt: stand derselbe schon vorher da, sagt
    ihn die Meldung am Ort. Ein Feld, das fragt (``fragt`` in
    :func:`~opencivil.projekt.feldkatalog.feldangaben`), nimmt seine Zahl erst
    danach; die Regel ist dieselbe wie vor dem Rechnen
    (:func:`~opencivil.projekt.lesen.inhalt_pruefen`), wie beim Namen eines
    Falls (:func:`fallname`).
    """
    alt = projekt.bauteil(str(eintrag.get("kennung") or ""))
    wo = ort_von(alt)
    try:
        neu = type(alt).aus_dict(eintrag, wo)
    except ProjektFehler as fehler:
        return {"grund": satzanfang(fehler.grund_bei(wo))}
    grund = _widerspruch(neu, wo)
    return {"grund": "" if grund == _widerspruch(alt, wo) else grund}


def _widerspruch(eintrag: Any, wo: str) -> str:
    """Womit sich ``eintrag`` widerspricht -- leer, wenn nichts, auch wenn ihm nur etwas fehlt."""
    try:
        inhalt_pruefen(eintrag, wo)
    except ProjektFehler as fehler:
        return satzanfang(fehler.grund_bei(wo)) if fehler.falsch else ""
    return ""


@anfrage
def geometrie(projekt: Projekt, kennung: str) -> Dict[str, Any]:
    """
    Was das Zeichenfenster einer Querschnittsanalyse zeigt -- ohne Nachweise.

    Stablagen und tatsaechliche Teilungen, Schwerpunkt, Zellen der
    Schubwaende und jede Meldung zur Zeichnung, am Element, das sie betrifft.
    Schnell genug fuer jede Aenderung: gerechnet wird nur Geometrie.
    """
    return zeichengeometrie.geometrie(projekt.querschnittsanalyse(kennung), projekt)


@anfrage
def analysediagramme(projekt: Projekt, kennung: str,
                     schnitt: Optional[dict] = None) -> Dict[str, Any]:
    """
    Die Diagramme einer Querschnittsanalyse -- erst, wenn jemand sie sehen will.

    Die M_y-M_z-Kurven brauchen je Lastfall siebzig Bruchzustaende, die kein
    Nachweis braucht. Mit jeder Rechnung mitgeliefert, machten sie jede
    Eingabe langsamer, auch bei geschlossenem Reiter. Darum eine eigene
    Anfrage, wie die M-V-Kurven.

    Die Nachweise selbst rechnen nicht noch einmal, wenn der Zwischenspeicher
    sie zu genau dieser Beschreibung noch hat -- nach einer Rechnung ist das
    der Fall. Sonst wird das eine Bauteil gerechnet. Die Diagramme selbst
    kommen aus :data:`DIAGRAMME`, solange Abdruck und Schnitt dieselben sind.
    """
    projekt.querschnittsanalyse(kennung)   # ob es sie gibt
    # Wo das Interaktionsdiagramm schneidet: welche Groesse fest ist und mit
    # welchem Wert, in kN bzw. kNm. Ohne Angabe bei M_z = 0.
    wahl = schnitt or {}
    fest = str(wahl.get("fest") or "M_z")
    if fest not in GROESSEN:
        raise DienstFehler(400, f"Geschnitten wird bei {', '.join(GROESSEN)}, nicht bei '{fest}'.")
    try:
        wert = float(wahl.get("wert") or 0.0)
    except (TypeError, ValueError):
        raise DienstFehler(400, f"Der Wert des Schnitts ist keine Zahl: {wahl.get('wert')!r}.") from None
    aufbau = _aufbauen(projekt)
    # Einer unfertigen Analyse sagt schon der Abdruck, was fehlt (Aufbau.bauteil).
    stempel = f"{_abdruck(projekt, projekt.als_dict(), aufbau, kennung)}|{fest}|{wert!r}"
    daten = DIAGRAMME.hole(projekt.name, kennung, stempel)
    if daten is None:
        loesung = _bauteil_rechnen(projekt, aufbau, kennung)
        daten = endlich(diagrammdaten.analyse(aufbau, loesung, kennung, (fest, wert)))
        DIAGRAMME.merken(projekt.name, kennung, stempel, daten)
    return {"diagramme": daten}


@anfrage
def zeichnung(projekt: Projekt, kennung: str, fall: str = "") -> Dict[str, Any]:
    """
    Was ein Zeichenfenster nach jeder Aenderung unter seine Teile legt: die
    Zeichendaten des Bauteils ``kennung``, wie sie auch die Rechnung bringt
    (:mod:`opencivil.web.zeichendaten`) -- ohne auf die Rechnung des ganzen
    Projekts zu warten. Gerechnet wird das eine Bauteil, aus dem
    Zwischenspeicher, wenn er es zu dieser Beschreibung noch hat.

    Fehlt ihm etwas, ohne das es gar nicht gebaut wird -- ein Material --,
    ist das keine falsche Anfrage: dann ist die Zeichnung leer, und ihre
    Meldung sagt es, grau, rot, wo es sich widerspricht
    (:func:`~opencivil.web.zeichendaten.unfertig`). Bis 2026-12-10 hatte
    jedes Zeichenfenster seine eigene Anfrage; die der Decke, des
    Fachwerkmodells und des Balkensystems antworteten dann mit einem
    Fehler, und er stand rot.

    Mit ``fall`` kommen die Bilder in diesem Fall dazu, ``im_fall`` -- gross,
    und nur gebraucht, wenn jemand hinsieht: die Verlaeufe eines
    Balkensystems, Schnittkraefte und Lager einer Decke. Rechnet das Bauteil
    nicht, gibt es keine. Einen Fall, den es nicht gibt, weist die Anfrage
    ab, ebenso einen Fall bei einem Bauteil, das gar nicht gebaut ist: das
    Bild sagt dann, warum.
    """
    projekt.bauteil(kennung)   # ob es das Bauteil gibt
    aufbau = _aufbauen(projekt)
    fehlt = aufbau.unfertige.get(kennung)
    if fehlt is not None and not fall:
        return {"zeichnung": zeichendaten.unfertig(fehlt), "im_fall": None}
    teil = aufbau.bauteil(kennung)
    loesung = _bauteil_rechnen(projekt, aufbau, kennung)
    art = zeichendaten.ZEICHNUNGEN[teil.art.name]
    daten = endlich(art.daten(aufbau, kennung, loesung))
    if not fall:
        return {"zeichnung": daten, "im_fall": None}
    if art.im_fall is None:
        raise DienstFehler(400, f"«{teil.eintrag.name}» hat keine Bilder je Fall.")
    befund = loesung.befunde.get(teil.objekt.rechnung.id)
    gerechnet = art.im_fall.faelle(befund)
    if not gerechnet:
        return {"zeichnung": daten, "im_fall": None}
    if fall not in gerechnet:
        raise DienstFehler(400, f"Einen Fall «{fall}» gibt es in «{teil.eintrag.name}» nicht. "
                                f"Gerechnet sind: {', '.join(gerechnet)}.")
    return {"zeichnung": daten, "im_fall": endlich(art.im_fall.bilder(teil, befund, fall))}


def _balkensystem(projekt: Projekt, kennung: str) -> MitStaeben:
    """Ein Balkensystem, eben oder im Raum -- beide bedienen dieselben Anfragen."""
    eintrag = projekt.bauteil(kennung)
    if not isinstance(eintrag, MitStaeben):
        raise DienstFehler(400, f"'{kennung}' ist kein Balkensystem.")
    return eintrag


@anfrage
def fachwerk_suchen(projekt: Projekt, kennung: str, zustand: Optional[dict] = None,
                    abschliessen: bool = False) -> Dict[str, Any]:
    """
    Eine Runde der Suche nach einem Fachwerk (:func:`fachwerkdaten.suchen`):
    der Zustand der letzten Runde hinein, der naechste, das Fachwerk und der
    Stand heraus -- gleich fuer Server und Pyodide. Die Seite fragt Runde um
    Runde an, bis die Suche fertig ist oder jemand anhaelt; sie rechnet
    dabei nichts. Ohne ``zustand`` beginnt die Suche von vorn, ebenso, wenn
    er zu einem anderen Stand des Modells gehoert. Mit ``abschliessen``
    liest das Verfahren SIMP sein Fachwerk aus der Form, wie sie ist.
    """
    return endlich(fachwerkdaten.suchen(_fachwerkmodell(projekt, kennung), zustand,
                                        abschliessen))


def _fachwerkmodell(projekt: Projekt, kennung: str) -> FachwerkmodellEintrag:
    """Das Fachwerkmodell, das ``kennung`` nennt -- sonst ist die Anfrage falsch."""
    eintrag = projekt.bauteil(kennung)
    if not isinstance(eintrag, FachwerkmodellEintrag):
        raise DienstFehler(400, f"'{kennung}' ist kein Fachwerkmodell.")
    return eintrag


@anfrage
def balkensystem_bearbeiten(projekt: Projekt, kennung: str, aktion: str, linie: str = "",
                            stelle: Optional[float] = None, anteil: Optional[float] = None,
                            punkt: Optional[Sequence[float]] = None,
                            linien: Sequence[str] = ()) -> Dict[str, Any]:
    """
    Teilt eine Linie oder kehrt Linien um -- im Kern, weil dabei Lastwerte
    entstehen: der Wert einer Trapezlast am Schnitt, gespiegelte Stellen.
    Zurueck kommt das ganze System und die Kennung einer neuen Linie; die
    Oberflaeche uebernimmt es in einem Schritt, den man rueckgaengig machen
    kann.

    ``teilen``: ``linie`` und die Stelle -- ``stelle`` in m ab dem Anfang,
    ein ``anteil`` der Laenge (0.5: in der Mitte) oder ein ``punkt`` mit
    einer Koordinate je Achse -- [x, z] in der Ebene, [x, y, z] im Raum --,
    der auf die Linie gelotet wird.
    ``umkehren``: ``linien``, eine oder mehrere.
    """
    eintrag = _balkensystem(projekt, kennung)
    neu = []
    if aktion == "teilen":
        if punkt is not None:
            if len(punkt) != len(eintrag.ACHSEN):
                raise DienstFehler(400, f"Ein Punkt zum Teilen hat hier {len(eintrag.ACHSEN)} "
                                        f"Zahlen, nicht {len(punkt)}.")
            stelle = eintrag.stelle_auf(linie, tuple(punkt))
        elif anteil is not None:
            stelle = anteil * eintrag.laenge(eintrag.linie_von(linie))
        elif stelle is None:
            raise DienstFehler(400, "Zum Teilen fehlt die Stelle: «stelle», «anteil» oder «punkt».")
        neu.append(eintrag.teilen(linie, stelle).kennung)
    elif aktion == "umkehren":
        for gewaehlt in linien:
            eintrag.umkehren(gewaehlt)
    else:
        raise DienstFehler(400, f"Ein Balkensystem lässt sich «teilen» oder «umkehren», "
                                f"nicht «{aktion}».")
    return {"balkensystem": eintrag.als_dict(), "neu": neu}


def _vorlagenwahl(wahl: Mapping[str, Any]) -> Dict[str, Any]:
    """
    Was die Oberflaeche zu einer Vorlage eingestellt hat: die Masse -- auch
    Ueberdeckung, Lagen und Buegel -- und die zwei Schalter.
    """
    try:
        masse = {str(k): float(v) for k, v in (wahl.get("masse") or {}).items()
                 if v is not None and v != ""}
    except (TypeError, ValueError):
        raise DienstFehler(400, "Die Masse einer Vorlage müssen Zahlen sein.") from None
    return {"masse": masse, "bewehrung": bool(wahl.get("bewehrung", True)),
            "schubwaende": bool(wahl.get("schubwaende", True))}


def _vorlage(wahl: Mapping[str, Any]) -> vorlagen.Vorlage:
    try:
        return vorlagen.vorlage(str(wahl.get("art") or ""))
    except ValueError as fehler:
        raise DienstFehler(400, str(fehler)) from None


@anfrage
def vorlage(wahl: dict) -> Dict[str, Any]:
    """
    Die Teile einer Vorlage zu den eingestellten Massen -- fuer die Skizze,
    waehrend man tippt. Passen die Masse nicht zueinander, steht der Grund in
    ``fehler`` und es gibt keine Teile: das ist keine falsche Anfrage, nur
    eine unfertige Eingabe. Beim Stahlprofil das Profil (:func:`_profilskizze`),
    bei der Blechverbunddecke die Decke (:func:`_deckenskizze`).
    """
    if wahl.get("art") == profillage.VORLAGE:
        return _profilskizze(wahl)
    if wahl.get("art") == profilblech.VORLAGE:
        return _deckenskizze(wahl)
    try:
        teile = _vorlage(wahl).bauen(**_vorlagenwahl(wahl))
    except ValueError as fehler:
        return {"fehler": str(fehler), "teile": None}
    return {"fehler": None, "teile": teile.als_dict()}


def _profilskizze(wahl: Mapping[str, Any]) -> Dict[str, Any]:
    """
    Die Skizze eines Stahlprofils, gedreht und gespiegelt, mit seinen zwei
    Massen von aussen -- und ob Drehen und Spiegeln es aendern: sonst zeigt
    das Fenster die Schalter dafuer nicht. Eingesetzt wird es von der
    Oberflaeche, wie jedes Element eines Werkzeugs: es ist ein Eintrag an
    einem Knoten.
    """
    name = str(wahl.get("profil") or "")
    drehung = wahl.get("drehung", 0)
    if drehung not in profillage.DREHUNGEN:
        raise DienstFehler(400, f"Ein Profil dreht sich um "
                                f"{', '.join(map(str, profillage.DREHUNGEN))} Grad.")
    try:
        teile = profillage.skizze(name, drehung, bool(wahl.get("gespiegelt")))
    except KeyError as grund:
        return {"fehler": grund.args[0], "teile": None}
    return {"fehler": None, "teile": teile.als_dict(), "drehbar": profillage.drehbar(name),
            "spiegelbar": profillage.spiegelbar(name)}


#: Was die Skizze einer Blechverbunddecke von ihrer Wahl liest: ihre Masse.
BLECHMASSE = ("h", "rippen", "h_p", "b_s", "b_o", "b_u", "A_p")


def _deckenskizze(wahl: Mapping[str, Any]) -> Dict[str, Any]:
    """
    Die Skizze einer Blechverbunddecke zu den eingestellten Massen: die ganze
    Decke in ``teile``, eine Rippe mit ihren Massen in ``rippe``
    (:func:`~opencivil.querschnitt.profilblech.skizze`). Passen die Masse
    nicht zueinander, sagt ``fehler`` es mit den Worten der Felder. Eingesetzt
    wird sie von der Oberflaeche, wie ein Profil: sie ist ein Eintrag an
    einem Knoten.
    """
    wo = "Vorlage «Blechverbunddecke»"
    masse = {k: v for k, v in wahl.items() if k in BLECHMASSE}
    try:
        decke = BlechdeckeEintrag.aus_dict(masse, wo)
        inhalt_pruefen(decke, wo)
    except ProjektFehler as fehler:
        return {"fehler": fehler.grund, "teile": None}
    form = decke.form((0.0, 0.0))
    return {"fehler": None, "teile": profilblech.skizze(form).als_dict(),
            "rippe": profilblech.rippenskizze(form).als_dict()}


@anfrage
def vorlage_einsetzen(projekt: Projekt, kennung: str, wahl: dict,
                      ursprung: Sequence[float] = (0.0, 0.0), material: str = "",
                      stahl: str = "") -> Dict[str, Any]:
    """
    Setzt eine Vorlage in eine Querschnittsanalyse ein, mit dem Baukasten
    des Kerns (:meth:`QuerschnittsanalyseEintrag.vorlage_einsetzen`). Zurueck
    kommen ihre Elementlisten und die Kennungen der neuen Elemente -- die
    Oberflaeche uebernimmt sie in einem Schritt, den man rueckgaengig machen
    kann.
    """
    eintrag = projekt.querschnittsanalyse(kennung)
    if len(ursprung) != 2:
        raise DienstFehler(400, "Der Einsetzpunkt muss zwei Zahlen haben.")
    # Das zweite Material, das eine Vorlage zur Wahl stellt -- der Aufbeton.
    stoffe = {str(k): str(v) for k, v in (wahl.get("stoffe") or {}).items()}
    try:
        neu = eintrag.vorlage_einsetzen(
            _vorlage(wahl).schluessel, material=material, stahl=stahl, stoffe=stoffe,
            ursprung=(ursprung[0], ursprung[1]), **_vorlagenwahl(wahl))
    except ValueError as fehler:
        raise DienstFehler(400, str(fehler)) from None
    d = eintrag.als_dict()
    listen = ("knoten", "flaechen", "staebe", "stablinien", "schubwaende", "hilfslinien")
    return {"neu": neu, "elemente": {liste: d[liste] for liste in listen}}


# ===========================================================================
# Einstieg
# ===========================================================================


def bearbeite(name: str, rumpf: Mapping[str, Any] | None = None) -> Antwort:
    """
    Fuehrt eine Anfrage aus. Wirft nicht -- Fehler kommen als Antwort zurueck.

    Dass auch der Fehlerfall eine gewoehnliche Antwort ist, haelt die beiden
    Huellen duenn: keine muss sich ueberlegen, welche Ausnahme welchen Status
    verdient. Ein :class:`ProjektFehler` -- ein unbekanntes Bauteil, ein
    falscher Eintrag -- wird hier zur 400; die Anfragen fangen ihn darum
    nicht selbst (bis 2026-11-10 taten es vier, mit derselben Folge).
    """
    funktion = ANFRAGEN.get(name)
    if funktion is None:
        bekannt = ", ".join(sorted(ANFRAGEN))
        return _fehler(404, f"Unbekannte Anfrage: {name} (bekannt sind: {bekannt})")

    try:
        return Antwort(funktion(rumpf or {}))
    except DienstFehler as exc:
        return _fehler(exc.status, str(exc), **exc.daten)
    except (ProjektFehler, RechenwerkFehler) as exc:
        # Erwartbare Bedienfehler -- ohne Stapelspur, dafuer mit klarer Meldung.
        return _fehler(400, str(exc))
    except Exception as exc:  # noqa: BLE001 -- Notnagel, damit nichts stumm bricht
        return _fehler(500, f"{type(exc).__name__}: {exc}", traceback.format_exc())


def _fehler(status: int, meldung: str, spur: str = "", **daten: Any) -> Antwort:
    return Antwort(fehlerdaten(meldung, spur, **daten), status)


def bearbeite_json(name: str, rumpf_json: str = "{}") -> str:
    """
    Dasselbe wie :func:`bearbeite`, aber mit JSON hinein und heraus.

    Der Weg fuer den Browser. Dass hier dieselbe Wandlung nach JSON laeuft wie
    im Server, ist kein Zufall: so trifft die Oberflaeche auf beiden Wegen
    genau dieselben Daten, bis aufs Zeichen.

    Zurueck kommt ein Umschlag ``{"status": …, "daten": …}``; der Status
    entspricht dem, was der Server ueber HTTP melden wuerde.
    """
    try:
        rumpf = json.loads(rumpf_json or "{}")
    except json.JSONDecodeError as exc:
        antwort = _fehler(400, f"Ungültiges JSON: {exc}")
    else:
        if not isinstance(rumpf, dict):
            antwort = _fehler(400, "Der Rumpf der Anfrage muss ein Objekt sein.")
        else:
            antwort = bearbeite(name, rumpf)

    return umschlag(antwort.status, antwort.daten)
