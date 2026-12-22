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

Was eine Huelle beisteuern darf, ist alles, was ihre Umgebung eigen hat -- das
Programm auf dem eigenen Rechner etwa den Arbeitsstand auf der Platte und das
Holen einer Fassung (:mod:`opencivil.programm`), der Browser das Ablegen des
Projekts im Speicher des Browsers. Gerechnet wird in beiden Faellen hier.

GEDAECHTNIS:
Was vom letzten Mal noch gilt, merkt sich :mod:`opencivil.web.speicher`; eine
Anfrage, die ein Projekt rechnet, geht ueber seinen
:class:`~opencivil.web.speicher.Lauf`. Hier steht nur, was die Anfragen
annehmen und zurueckgeben. Nach JSON wandelt eine Antwort der Umschlag
(:mod:`opencivil.web.umschlag`), und nur er: auch was nicht endlich ist, wird
erst dort ``null``.

SPRACHE:
Jede Antwort kommt in der Sprache, die der Aufruf nennt -- jeder Satz darin
erst am Ausgang uebersetzt (:func:`bearbeite`), auch der eines Fehlers. Eine
Anfrage nimmt die Sprache selbst nur, wo sie etwas setzt, das sich danach
nicht mehr uebersetzen laesst: Markdown und LaTeX (:func:`rechnen`,
:func:`bericht`).

EIGENSTAENDIG NUTZBAR::

    from opencivil.web.dienst import bearbeite
    antwort = bearbeite("rechnen", {"projekt": {...}})
    print(antwort.status, antwort.daten["werte"])
"""

from __future__ import annotations

import dataclasses
import json
import traceback
from dataclasses import dataclass, field
from typing import Any, Dict, Iterator, List, Mapping, Optional, Sequence

from opencivil import bewehrungssuche
from opencivil.algebra.text import Unlesbar, gekuerzt
from opencivil.bericht.latex_dokument import als_tex
from opencivil.bericht.markdown import als_markdown
from opencivil.core.berechnung import BerechnungsFehler
from opencivil.core.rechenwerk import Loesung, RechenwerkFehler
from opencivil.core.sprache import T, auf, gueltig, meldung_von, ohne_punkt, satzanfang
from opencivil.projekt import FachwerkmodellEintrag, Mappe, Projekt, ProjektFehler
from opencivil.projekt import beispielsammlung
from opencivil.projekt.blechdecken import BlechdeckeEintrag
from opencivil.projekt.boden import MitSchichten
from opencivil.projekt.faelle import MitFaellen
from opencivil.projekt.felder import art_von, typen_der_felder
from opencivil.projekt.fundament import Fundamenteintrag
from opencivil.projekt.lesen import inhalt_pruefen, widersprueche
from opencivil.projekt.meldung import abbruch, ort, ort_von
from opencivil.projekt.staebe import MitStabnetz, MitStaeben
from opencivil.querschnitt import profilblech, vorlagen
from opencivil.querschnitt.widerstandsflaeche import GROESSEN
from opencivil.stabwerk.umhuellende import Umfang
from opencivil.stahlprofile import lage as profillage
from opencivil.web import (
    balkendaten, fachwerkdaten, katalogdaten, loesungsdaten, speicher, zeichendaten, zeichengeometrie,
)
from opencivil.web.anfrage import Anfrage, DienstFehler, GenaueZahl, Sprache
from opencivil.web.umschlag import fehlerdaten, umschlag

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


@anfrage
def katalog(sprache: Sprache = "de") -> Dict[str, Any]:
    """Normsorten, Kennwertvorlagen und Einheiten -- alles, was fest steht."""
    return katalogdaten.katalog(sprache)


@anfrage
def beispiel(sprache: Sprache = "de") -> Dict[str, Any]:
    """
    Die Mappe, mit der eine leere Oberflaeche startet: das Beispielprojekt
    mit den Sandboxen, mit der Datenfassung von heute.
    """
    projekt = Projekt.beispiel()
    projekt.sandboxen_anlegen(sprache=sprache)
    return {"mappe": Mappe([projekt]).als_dict()}


@anfrage
def mappe_oeffnen(mappe: Any, frisch: bool = False, sprache: Sprache = "de") -> Dict[str, Any]:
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
        projekt.sandboxen_anlegen(frisch=frisch, sprache=sprache)
    return {"mappe": geoeffnet.als_dict(), "angepasst": angepasst}


# -- «+», ⧉, × und ↺ ---------------------------------------------------------
#
# Je eine Tat am Projekt, wie sie der Kern tut (:class:`Projekt`): zurueck
# kommt das Projekt danach und die Kennung, die danach gewaehlt ist
# (:func:`_danach`). Bis 2026-12-11 tat die Seite das selbst, in JavaScript:
# mit eigenen Kennungen und Namen und einer Vorlage aus dem Katalog, und «+»
# ohne Material wies sie ab («Zuerst Beton anlegen»). Jetzt legt «+» an, und
# was fehlt, sagt der Eintrag grau (Benutzer, 2026-12-10).


@anfrage
def eintrag_anlegen(projekt: Projekt, liste: str, sprache: Sprache = "de") -> Dict[str, Any]:
    """«+» einer App (:meth:`~opencivil.projekt.projekt.Projekt.eintrag_anlegen`)."""
    return _danach(projekt, projekt.eintrag_anlegen(liste, sprache).kennung)


@anfrage
def material_anlegen(projekt: Projekt, art: str, sorte: str,
                     eigen: bool = False) -> Dict[str, Any]:
    """«+» eines Materials: eine Normsorte oder, mit ``eigen``, ein eigenes nach ihr."""
    return _danach(projekt, projekt.material_anlegen(art, sorte, eigen=eigen).kennung)


@anfrage
def eintrag_kopieren(projekt: Projekt, kennung: str, sprache: Sprache = "de") -> Dict[str, Any]:
    """
    ⧉ an einem Eintrag oder Material
    (:meth:`~opencivil.projekt.projekt.Projekt.eintrag_kopieren`).
    """
    return _danach(projekt, projekt.eintrag_kopieren(kennung, sprache).kennung)


@anfrage
def eintrag_loeschen(projekt: Projekt, kennung: str) -> Dict[str, Any]:
    """
    × an einem Eintrag oder Material -- nicht, solange ein Bauteil auf ihn
    zeigt: dann sagt der Fehler, welche
    (:meth:`~opencivil.projekt.projekt.Projekt.eintrag_loeschen`).
    """
    projekt.eintrag_loeschen(kennung)
    return _danach(projekt, "")


@anfrage
def sandbox_zuruecksetzen(projekt: Projekt, liste: str, sprache: Sprache = "de"
                          ) -> Dict[str, Any]:
    """
    ↺ an der Sandbox einer App: frisch, mit ihrer Kennung, an ihrem Platz
    (:meth:`~opencivil.projekt.projekt.Projekt.sandbox_zuruecksetzen`).
    """
    return _danach(projekt, projekt.sandbox_zuruecksetzen(liste, sprache).kennung)


@anfrage
def lastfall_anlegen(projekt: Projekt, kennung: str, sprache: Sprache = "de") -> Dict[str, Any]:
    """
    «+ Lastfall» am Bauteil ``kennung``, der Balken, Decke oder Wand
    (:meth:`~opencivil.projekt.faelle.MitFaellen.lastfall_anlegen`).
    """
    _mit_faellen(projekt, kennung).lastfall_anlegen(sprache)
    return _danach(projekt, kennung)


@anfrage
def kombination_anlegen(projekt: Projekt, kennung: str, sprache: Sprache = "de"
                        ) -> Dict[str, Any]:
    """
    «+ Kombination» am Bauteil ``kennung``
    (:meth:`~opencivil.projekt.faelle.MitFaellen.kombination_anlegen`) --
    auch an einem Fundament, das keine Lastfaelle hat, nur Kombinationen
    (:meth:`~opencivil.projekt.fundament.Fundamenteintrag.kombination_anlegen`).
    """
    eintrag = projekt.bauteil(kennung)
    if isinstance(eintrag, Fundamenteintrag):
        eintrag.kombination_anlegen(sprache)
    else:
        _mit_faellen(projekt, kennung).kombination_anlegen(sprache)
    return _danach(projekt, kennung)


@anfrage
def kombination_uebernehmen(projekt: Projekt, kennung: str, name: str, art: str, faktoren: dict,
                            sprache: Sprache = "de") -> Dict[str, Any]:
    """
    ⧉ an einer Kombination, die sich am Bauteil ``kennung`` selbst bildete:
    wie die Zeichendaten sie geben, wird sie eine von Hand
    (:meth:`~opencivil.projekt.faelle.MitFaellen.kombination_uebernehmen`).
    """
    _mit_faellen(projekt, kennung).kombination_uebernehmen(name, faktoren, sprache, art=art)
    return _danach(projekt, kennung)


@anfrage
def fall_loeschen(projekt: Projekt, kennung: str, fall: str) -> Dict[str, Any]:
    """
    × am Lastfall oder an der Kombination ``fall`` des Bauteils ``kennung``
    -- einen Lastfall nicht, solange eine Last zu ihm gehoert
    (:meth:`~opencivil.projekt.faelle.MitFaellen.fall_loeschen`).
    """
    _mit_faellen(projekt, kennung).fall_loeschen(fall)
    return _danach(projekt, kennung)


@anfrage
def schicht_anlegen(projekt: Projekt, kennung: str, sprache: Sprache = "de") -> Dict[str, Any]:
    """
    «+ Schicht» am Bauteil ``kennung``, der Setzung, dem Pfahl oder dem
    Erddruck: unten angefuegt, mit dem ersten Boden des Projekts
    (:meth:`~opencivil.projekt.boden.MitSchichten.schicht_anlegen`). Bis
    2026-12-18 legte die Seite sie selbst an, ohne Boden.
    """
    eintrag = projekt.bauteil(kennung)
    if not isinstance(eintrag, MitSchichten):
        raise DienstFehler(400, T("{wo} hat keine Schichten.", wo=ort_von(eintrag)))
    eintrag.schicht_anlegen(projekt.materialien, sprache)
    return _danach(projekt, kennung)


def _mit_faellen(projekt: Projekt, kennung: str) -> MitFaellen:
    """Ein Bauteil mit Lastfaellen und Kombinationen -- ein Balkensystem, eine Decke, eine Wand."""
    eintrag = projekt.bauteil(kennung)
    if not isinstance(eintrag, MitFaellen):
        raise DienstFehler(400, T("{wo} hat keine Lastfälle.", wo=ort_von(eintrag)))
    return eintrag


def _danach(projekt: Projekt, kennung: str) -> Dict[str, Any]:
    """
    Das Projekt nach einer Tat -- ganz, mit den Zaehlern seiner Kennungen --
    und welcher Eintrag danach gewaehlt ist, leer: keiner. Bekam ein
    Fundament eine Kombination, bekommt ihre Setzung hier ihre Kennung
    (:meth:`~opencivil.projekt.projekt.Projekt.gebundene_vergeben`).
    """
    projekt.gebundene_vergeben()
    return {"projekt": projekt.als_dict(), "kennung": kennung}


@anfrage
def sandboxbeispiele(liste: str) -> Dict[str, Any]:
    """
    Die Beispiele der Sandbox einer App: ``{liste}`` hinein, je Beispiel
    Schluessel, Titel, Beschreibung und die Apps, deren Sandbox es mit fuellt, hinaus
    (:func:`~opencivil.projekt.beispielsammlung.angebot`).
    """
    return {"beispiele": beispielsammlung.angebot(liste)}


@anfrage
def sandboxbeispiel_laden(projekt: Projekt, liste: str, beispiel: str,
                          sprache: Sprache = "de") -> Dict[str, Any]:
    """
    Das Beispiel mit dem Schluessel ``beispiel`` in die Sandbox
    (:func:`~opencivil.projekt.beispielsammlung.laden`): das Projekt danach
    wie bei «+» (:func:`_danach`), dazu die Listen, deren Sandbox es
    fuellte, und die Namen der Materialien, die das Projekt dafuer neu
    bekam. Bis 2026-12-11 kamen Sandboxen, Materialien und Zaehler einzeln,
    und die Seite setzte sie ein.
    """
    geladen = beispielsammlung.laden(projekt, liste, beispiel, sprache)
    return {**_danach(projekt, geladen.sandboxen[liste].kennung),
            "sandboxen": list(geladen.sandboxen),
            "materialien": [m.anzeigename for m in geladen.materialien]}


@anfrage
def rechnen(projekt: Projekt, ziele: Sequence[str] = (), sprache: Sprache = "de") -> Dict[str, Any]:
    """
    Rechnet ein Projekt durch.

    Ohne ``ziele`` wird alles gerechnet, was die Nachweise brauchen. Mit
    ``ziele`` genau diese -- dann loest das Rechenwerk rueckwaerts auf und
    meldet, welche Eingabe fehlt; ``kurzform`` sind dann ihre Formeln in
    zwei, drei Zeilen (:mod:`opencivil.core.kurzform`).
    """
    lauf = speicher.Lauf(projekt)
    if ziele:
        unbekannt = [z for z in ziele if lauf.aufbau.werk.definition(z) is None]
        if unbekannt:
            # Welche, sagt die Antwort auch als Liste: daran erkennt die Seite
            # einen geloeschten Fall (``teillauf`` in app.js).
            raise DienstFehler(400, T("Unbekannte Ziele: {ziele}", ziele=", ".join(unbekannt)),
                               unbekannt=unbekannt)
        # Rueckverfolgung: genau diese Ziele, ohne Zwischenspeicher. Ein
        # Teillauf darf den Speicher weder fuellen noch benutzen -- er rechnet
        # absichtlich nicht alles, und ein halbes Ergebnis als ganzes
        # aufzubewahren waere der Weg zu Zahlen, die niemand erklaeren kann.
        # Aus demselben Grund keine Bilder und Tabellen: das Auge zeigt die
        # Herleitung, ihre Warnungen und darueber die Kurzform. Bis
        # 2026-12-10 rechnete er auch die Bilder, mit den Werten, die er
        # hatte, und eine Analyse ohne ihre Werte hiess «keine Bewehrung».
        loesung = lauf.aufbau.werk.loese(*ziele)
        return {**loesungsdaten.loesung_dict(loesung, sprache=sprache),
                "warnungen": loesungsdaten.warnungen(lauf.aufbau),
                "gebunden": loesungsdaten.gebunden(lauf.aufbau),
                "kurzform": loesungsdaten.kurzform_liste(loesung.protokoll, list(ziele), sprache)}

    loesung = lauf.alles()
    analysen = lauf.analysen(loesung)
    return {**loesungsdaten.loesung_dict(loesung, lauf.aufbau, spannungsanalysen=analysen,
                                         sprache=sprache),
            "stand": loesungsdaten.stand(projekt, lauf.aufbau, loesung),
            "obergrenzen": loesungsdaten.obergrenzen(projekt)}


@anfrage
def bericht(projekt: Projekt, nur: str = "", sprache: Sprache = "de") -> Dict[str, Any]:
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
    lauf = speicher.Lauf(projekt)

    def rechnen() -> Loesung:
        gewuenscht, werk = lauf.aufbau.berichtsziele(), lauf.aufbau.werk
        return werk.loese(*gewuenscht) if gewuenscht else werk.loese_alles()

    loesung, aufbau = lauf.ohne_gescheiterte(rechnen), lauf.aufbau

    untertitel = T("OpenCivilToolkitSIA – Berechnung nach den Normen des SIA")
    return {
        "tex": als_tex(loesung, titel=projekt.name, untertitel=untertitel,
                       aufbau=aufbau, sprache=sprache),
        "markdown": als_markdown(loesung, titel=projekt.name,
                                 untertitel=untertitel, aufbau=aufbau, sprache=sprache),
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

    def laengs_suchen(womit: Projekt):
        """Dicke, wenn sie gesucht ist, und Laengsbewehrung -- gefunden kommen sie in die Platte."""
        dicke = None
        if eintrag.automatik_dicke:
            dicke = bewehrungssuche.dicke_suchen(womit, kennung, modus=modus, **wie)
            ergebnis = dicke.suche or bewehrungssuche.Suchergebnis(modus=modus)
        else:
            ergebnis = bewehrungssuche.suche(womit, kennung, modus=modus, **wie)
        gefunden = ergebnis.gefunden and (dicke is None or dicke.gefunden)
        if gefunden:
            if dicke is not None:
                eintrag.h = dicke.h
            bewehrungssuche.uebernehmen(projekt, kennung, ergebnis.beste)
        return dicke, ergebnis, gefunden

    def buegel_suchen():
        """Die Buegel zur Laengsbewehrung, die jetzt in der Platte liegt."""
        buegel = bewehrungssuche.buegel_suchen(
            projekt, kennung, teilungen=eintrag.automatik_querkraft_teilungen)
        if buegel.gefunden:
            bewehrungssuche.buegel_uebernehmen(projekt, kennung, buegel)
        return buegel

    dicke, ergebnis, gefunden = laengs_suchen(laengs)
    # Die Buegel erst danach, gegen die Querkraft: sie haengen an der
    # Laengsbewehrung, weil die statische Hoehe in den Querkraftwiderstand
    # eingeht. Umgekehrt ziehen sie an ihr (SIA 262:2025, 4.3.3.4.11): reicht
    # sie mit den gefundenen nicht mehr, sucht die Laengssuche noch einmal,
    # mit ihnen, und die Buegelsuche zur neuen Laengsbewehrung.
    buegel = buegel_suchen() if eintrag.automatik_querkraft else None
    if (gefunden and buegel is not None and buegel.durchmesser
            and not bewehrungssuche.geht_auf(projekt, kennung)):
        dicke, ergebnis, gefunden = laengs_suchen(projekt)
        if gefunden:
            buegel = buegel_suchen()
    # Nur, was jemand liest: die Oberflaeche nimmt gefunden, Begruendung,
    # Duktilitaet, Buegel, Dicke und das fertige Projekt.
    antwort: Dict[str, Any] = {
        "gefunden": gefunden,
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
    if buegel is not None:
        antwort["buegel"] = {
            "gefunden": buegel.gefunden, "durchmesser": buegel.durchmesser,
            "teilung": buegel.teilung, "begruendung": buegel.begruendung,
        }
    antwort["projekt"] = projekt.als_dict()
    return antwort


@anfrage
def eintrag_pruefen(liste: str, alt: dict, neu: dict) -> Dict[str, Any]:
    """
    Was an einem Eintrag falsch wuerde, wenn ein Feld ihn so aenderte:
    ``{liste, alt, neu}`` hinein -- die Liste des Projekts, in der er steht
    (``querschnitte``, ``materialien`` …), der Eintrag, wie er ist, und wie
    er wuerde --, ``{grund}`` hinaus, leer, wenn nichts Neues. Ein Feld
    fragt so, bevor es eine Zahl nimmt, ebenso das Namensfeld eines Falls;
    die Regeln sind dieselben wie vor dem Rechnen
    (:func:`~opencivil.projekt.lesen.widersprueche`).

    Was nur fehlt, zaehlt nicht, nur ein Widerspruch (``falsch``), und nur
    einer mehr als vorher: eine Zahl, die einen schon falschen Eintrag nicht
    falscher macht, nimmt das Feld -- sonst kaeme man aus einem Widerspruch
    nicht Schritt fuer Schritt heraus, denn sein Satz nennt oft die Zahl, die
    sich gerade aendert. Ein neuer Name eines Falls sagt, wo der andere steht
    (:meth:`~opencivil.projekt.fallnamen.Fallnamen.grund`, Benutzer,
    2026-11-19).

    Das Projekt braucht es nicht: jede dieser Regeln liest nur den Eintrag.
    Bis 2026-12-11 las die Anfrage das ganze Projekt, im Pruefprojekt 27 ms
    je Feld, sah hinter einem Widerspruch, der schon dastand, keinen neuen,
    und fand kein Material; der Name eines Falls hatte eine eigene Anfrage.
    """
    klasse = _eintragsklasse(liste)
    vorher = klasse.aus_dict(alt, ort(klasse, alt))
    wo = ort_von(vorher)
    try:
        nachher = klasse.aus_dict(neu, wo)
    except ProjektFehler as fehler:
        return {"grund": satzanfang(fehler.grund_bei(wo))}
    if grund := next(_neue_fallnamen(vorher, nachher), ""):
        return {"grund": grund}
    alte, neue = _falsch(vorher, wo), _falsch(nachher, wo)
    if len(neue) <= len(alte):
        return {"grund": ""}
    return {"grund": next((g for g in neue if g not in alte), neue[-1])}


@anfrage
def genaue_zahl(text: str, unendlich: bool = False) -> Dict[str, Any]:
    """
    Eine getippte genaue Zahl, wie sie abgelegt wird
    (:func:`~opencivil.algebra.text.gekuerzt`): ``{text}`` -- «0.25» kommt
    als «1/4» zurueck --, oder ``{grund}``, warum sie keine ist. Das Feld
    einer genauen Zahl fragt so, bevor es sie nimmt; ob sie in ihren Bereich
    passt, fragt es danach wie jedes Feld (:func:`eintrag_pruefen`).
    """
    try:
        return {"text": gekuerzt(text, unendlich=unendlich)}
    except Unlesbar as fehler:
        # Ohne Punkt, wie jeder Grund eines Felds: die Seite haengt «– nicht übernommen.» an.
        return {"grund": satzanfang(ohne_punkt(fehler.grund))}


def _eintragsklasse(liste: str) -> type:
    """Die Klasse der Eintraege in der Liste ``liste`` des Projekts -- sonst die Anfrage falsch."""
    art, klasse = art_von(typen_der_felder(Projekt).get(liste))
    if art != "liste" or not dataclasses.is_dataclass(klasse):
        raise DienstFehler(400, T("Eine Liste von Einträgen «{liste}» hat ein Projekt nicht.",
                                  liste=liste))
    return klasse


def _neue_fallnamen(vorher: Any, nachher: Any) -> Iterator[str]:
    """Warum ein Fall, dessen Name neu ist, so nicht heissen darf -- je Liste der Faelle."""
    alte = {l.pfad: [name for name, _ in l.namen] for l in vorher.fallnamen()}
    for liste in nachher.fallnamen():
        bisher = alte.get(liste.pfad, [])
        for i, (name, _) in enumerate(liste.namen):
            if (i >= len(bisher) or bisher[i] != name) and (grund := liste.grund(i, name)):
                yield grund


def _falsch(eintrag: Any, wo: str) -> List[str]:
    """Womit sich ``eintrag`` widerspricht, je Grund ein Satz -- ohne, was ihm nur fehlt."""
    return [satzanfang(f.grund_bei(wo)) for f in widersprueche(eintrag, wo) if f.falsch]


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
    merkt er sich, solange Abdruck und Schnitt dieselben sind
    (:meth:`~opencivil.web.speicher.Lauf.diagramme`).
    """
    projekt.querschnittsanalyse(kennung)   # ob es sie gibt
    # Wo das Interaktionsdiagramm schneidet: welche Groesse fest ist und mit
    # welchem Wert, in kN bzw. kNm. Ohne Angabe bei M_z = 0.
    wahl = schnitt or {}
    fest = str(wahl.get("fest") or "M_z")
    if fest not in GROESSEN:
        raise DienstFehler(400, T("Geschnitten wird bei {groessen}, nicht bei '{fest}'.",
                                  groessen=", ".join(GROESSEN), fest=fest))
    try:
        wert = float(wahl.get("wert") or 0.0)
    except (TypeError, ValueError):
        raise DienstFehler(400, T("Der Wert des Schnitts ist keine Zahl: {wert!r}.",
                                  wert=wahl.get("wert"))) from None
    # Einer unfertigen Analyse sagt schon der Abdruck, was fehlt (Lauf.abdruck).
    return {"diagramme": speicher.Lauf(projekt).diagramme(kennung, (fest, wert))}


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
    lauf = speicher.Lauf(projekt)
    fehlt = lauf.aufbau.unfertige.get(kennung)
    if fehlt is not None and not fall:
        return {"zeichnung": zeichendaten.unfertig(fehlt), "im_fall": None}
    teil = lauf.aufbau.bauteil(kennung)
    loesung = lauf.loesung_von(kennung)
    art = zeichendaten.ZEICHNUNGEN[teil.art.name]
    daten = zeichendaten.zeichnung(lauf.aufbau, kennung, loesung)
    if not fall:
        return {"zeichnung": daten, "im_fall": None}
    if art.im_fall is None:
        raise DienstFehler(400, T("«{teil.eintrag.name}» hat keine Bilder je Fall.", teil=teil))
    befund = loesung.befunde.get(teil.objekt.rechnung.id)
    gerechnet = art.im_fall.faelle(befund)
    if not gerechnet:
        return {"zeichnung": daten, "im_fall": None}
    if fall not in gerechnet:
        raise DienstFehler(400, T("Einen Fall «{fall}» gibt es in «{teil.eintrag.name}» nicht. "
                                  "Gerechnet sind: {gerechnet}.", fall=fall, teil=teil,
                                  gerechnet=", ".join(gerechnet)))
    return {"zeichnung": daten, "im_fall": art.im_fall.bilder(teil, befund, fall)}


@anfrage
def umhuellende(projekt: Projekt, kennung: str, umfang: Umfang, groessen: Sequence[str] = (),
                auswahl: Sequence[str] = ()) -> Dict[str, Any]:
    """
    Der kleinste und der groesste Verlauf der ``groessen`` eines
    Balkensystems ueber mehrere Kombinationen, ``huelle``: die eines
    Grenzzustands oder die mit den Namen ``auswahl``
    (:func:`~opencivil.web.balkendaten.umhuellung`) -- ``None``, wo das
    System nicht rechnet. Fuer ein Bild, erst wenn jemand hinsieht.
    """
    if not isinstance(projekt.bauteil(kennung), MitStaeben):
        raise DienstFehler(400, T("Eine Umhüllende gibt es nur im Balkensystem und im 3D-Balkensystem."))
    lauf = speicher.Lauf(projekt)
    teil = lauf.aufbau.bauteil(kennung)
    befund = lauf.loesung_von(kennung).befunde.get(teil.objekt.rechnung.id)
    if not balkendaten.faelle(befund):
        return {"huelle": None}
    unbekannt = [g for g in groessen if g not in balkendaten.groessen(befund)]
    if unbekannt:
        raise DienstFehler(400, T("Eine Grösse «{groesse}» hat dieses System nicht. Möglich sind: {groessen}.",
                                  groesse=unbekannt[0], groessen=", ".join(balkendaten.groessen(befund))))
    return {"huelle": balkendaten.umhuellung(befund, umfang, groessen, auswahl)}


def _balkensystem(projekt: Projekt, kennung: str) -> MitStabnetz:
    """
    Ein Balkensystem, eben, im Raum oder analytisch -- alle bedienen dieselben
    Anfragen.
    """
    eintrag = projekt.bauteil(kennung)
    if not isinstance(eintrag, MitStabnetz):
        raise DienstFehler(400, T("'{kennung}' ist kein Balkensystem.", kennung=kennung))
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
    return fachwerkdaten.suchen(_fachwerkmodell(projekt, kennung), zustand, abschliessen)


def _fachwerkmodell(projekt: Projekt, kennung: str) -> FachwerkmodellEintrag:
    """Das Fachwerkmodell, das ``kennung`` nennt -- sonst ist die Anfrage falsch."""
    eintrag = projekt.bauteil(kennung)
    if not isinstance(eintrag, FachwerkmodellEintrag):
        raise DienstFehler(400, T("'{kennung}' ist kein Fachwerkmodell.", kennung=kennung))
    return eintrag


@anfrage
def balkensystem_bearbeiten(projekt: Projekt, kennung: str, aktion: str, linie: str = "",
                            stelle: Optional[float] = None, anteil: Optional[GenaueZahl] = None,
                            punkt: Optional[Sequence[GenaueZahl]] = None,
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
    der auf die Linie gelotet wird. Im Balkensystem analytisch sind Anteil
    und Punkt genaue Zahlen, gern als Text: «1/3»; eine Stelle in m hat es
    nicht.
    ``umkehren``: ``linien``, eine oder mehrere.
    """
    eintrag = _balkensystem(projekt, kennung)
    neu = []
    if aktion == "teilen":
        if punkt is not None:
            if len(punkt) != len(eintrag.ACHSEN):
                raise DienstFehler(400, T("Ein Punkt zum Teilen hat hier {soll} Zahlen, nicht "
                                          "{ist}.", soll=len(eintrag.ACHSEN), ist=len(punkt)))
            neu.append(eintrag.teilen_bei(linie, eintrag.anteil_auf(linie, tuple(punkt))).kennung)
        elif anteil is not None:
            neu.append(eintrag.teilen_bei(linie, eintrag._zahl(anteil)).kennung)
        elif stelle is not None and isinstance(eintrag, MitStaeben):
            neu.append(eintrag.teilen(linie, stelle).kennung)
        else:
            raise DienstFehler(400, T("Zum Teilen fehlt die Stelle: «stelle», «anteil» oder "
                                      "«punkt»."))
    elif aktion == "umkehren":
        for gewaehlt in linien:
            eintrag.umkehren(gewaehlt)
    else:
        raise DienstFehler(400, T("Ein Balkensystem lässt sich «teilen» oder «umkehren», nicht "
                                  "«{aktion}».", aktion=aktion))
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
        raise DienstFehler(400, T("Die Masse einer Vorlage müssen Zahlen sein.")) from None
    return {"masse": masse, "bewehrung": bool(wahl.get("bewehrung", True)),
            "schubwaende": bool(wahl.get("schubwaende", True))}


def _vorlage(wahl: Mapping[str, Any]) -> vorlagen.Vorlage:
    try:
        return vorlagen.vorlage(str(wahl.get("art") or ""))
    except ValueError as fehler:
        raise DienstFehler(400, meldung_von(fehler)) from None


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
        return {"fehler": meldung_von(fehler), "teile": None}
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
        raise DienstFehler(400, T("Ein Profil dreht sich um {drehungen} Grad.",
                                  drehungen=", ".join(map(str, profillage.DREHUNGEN))))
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
        raise DienstFehler(400, T("Der Einsetzpunkt muss zwei Zahlen haben."))
    # Das zweite Material, das eine Vorlage zur Wahl stellt -- der Aufbeton.
    stoffe = {str(k): str(v) for k, v in (wahl.get("stoffe") or {}).items()}
    try:
        neu = eintrag.vorlage_einsetzen(
            _vorlage(wahl).schluessel, material=material, stahl=stahl, stoffe=stoffe,
            ursprung=(ursprung[0], ursprung[1]), **_vorlagenwahl(wahl))
    except ValueError as fehler:
        raise DienstFehler(400, meldung_von(fehler)) from None
    d = eintrag.als_dict()
    listen = ("knoten", "flaechen", "staebe", "stablinien", "schubwaende", "hilfslinien")
    return {"neu": neu, "elemente": {liste: d[liste] for liste in listen}}


# ===========================================================================
# Einstieg
# ===========================================================================


def bearbeite(name: str, rumpf: Mapping[str, Any] | None = None,
              sprache: str = "de") -> Antwort:
    """
    Fuehrt eine Anfrage aus. Wirft nicht -- Fehler kommen als Antwort zurueck.

    Dass auch der Fehlerfall eine gewoehnliche Antwort ist, haelt die beiden
    Huellen duenn: keine muss sich ueberlegen, welche Ausnahme welchen Status
    verdient. Ein :class:`ProjektFehler` -- ein unbekanntes Bauteil, ein
    falscher Eintrag -- wird hier zur 400; die Anfragen fangen ihn darum
    nicht selbst (bis 2026-11-10 taten es vier, mit derselben Folge).

    Die Antwort kommt in ``sprache``, jeder Satz darin uebersetzt
    (:func:`~opencivil.core.sprache.auf`), auch der eines Fehlers. Eine
    Sprache, die das Werkzeug nicht kennt, ist eine falsche Anfrage.
    """
    try:
        gueltig(sprache)
    except ValueError as exc:
        return _fehler(400, str(exc))
    funktion = ANFRAGEN.get(name)
    if funktion is None:
        bekannt = ", ".join(sorted(ANFRAGEN))
        return _fehler(404, f"Unbekannte Anfrage: {name} (bekannt sind: {bekannt})")

    try:
        return Antwort(auf(funktion(rumpf or {}, sprache), sprache))
    except DienstFehler as exc:
        return _fehler(exc.status, auf(meldung_von(exc), sprache), **auf(exc.daten, sprache))
    except (ProjektFehler, RechenwerkFehler) as exc:
        # Erwartbare Bedienfehler -- ohne Stapelspur, dafuer mit klarer Meldung.
        return _fehler(400, auf(meldung_von(exc), sprache))
    except BerechnungsFehler as exc:
        # Ein einzelnes Bauteil oder Ziel: sein Grund, ohne die Kennung der Rechnung.
        return _fehler(500, auf(abbruch(exc).grund, sprache), traceback.format_exc())
    except Exception as exc:  # noqa: BLE001 -- Notnagel, damit nichts stumm bricht
        # Auch hier der Satz in der Sprache, wo die Ausnahme einen hat.
        return _fehler(500, f"{type(exc).__name__}: {auf(meldung_von(exc), sprache)}",
                       traceback.format_exc())


def _fehler(status: int, meldung: str, spur: str = "", **daten: Any) -> Antwort:
    return Antwort(fehlerdaten(meldung, spur, **daten), status)


def bearbeite_json(name: str, rumpf_json: str = "{}", sprache: str = "de") -> str:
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
            antwort = bearbeite(name, rumpf, sprache)

    return umschlag(antwort.status, antwort.daten)
