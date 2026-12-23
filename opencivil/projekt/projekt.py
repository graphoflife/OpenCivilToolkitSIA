"""
opencivil/projekt/projekt.py -- das Projekt als Ganzes.

VERANTWORTUNG:
Das :class:`Projekt` haelt Materialien und Bauteile zusammen und ist das, was
gespeichert, geoeffnet und gerechnet wird. Hier stehen der Zugriff auf die
Teile, das Rechnen ohne Oberflaeche, die Pruefungen ueber mehrere Teile
hinweg (eindeutige Kennungen und Materialnamen), die Sandbox jeder App,
Speichern und Laden. Womit ein Skript Materialien und Bauteile anlegt, erbt
das Projekt vom :mod:`~opencivil.projekt.baukasten`. Das Beispiel, mit dem die Oberflaeche
startet, und das Pruefprojekt «Jeder Nachweis» baut
:mod:`opencivil.projekt.beispiele`.

Gebaut wird in :mod:`opencivil.projekt.aufbau`; :meth:`Projekt.aufbauen`
reicht nur weiter.
"""

from __future__ import annotations

import copy
import json
import warnings
from dataclasses import dataclass, field
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Dict, Iterator, List, Optional, Tuple

from opencivil.core.sprache import T, verbunden
from opencivil.ergebnis import Ergebnis
from opencivil.material.arten import MATERIALARTEN
from opencivil.projekt.baukasten import Baukasten
from opencivil.projekt.eintraege import Beschreibung, MaterialEintrag
from opencivil.projekt.balkensystem import BalkensystemEintrag
from opencivil.projekt.balkensystem3d import Balkensystem3dEintrag
from opencivil.projekt.balkensystem_analytisch import BalkensystemAnalytischEintrag
from opencivil.projekt.erdbeben import ErdbebenEintrag
from opencivil.projekt.erddruck import ErddruckEintrag
from opencivil.projekt.schnee_wind import SchneeWindEintrag
from opencivil.projekt.stuetzmauer import StuetzmauerEintrag
from opencivil.projekt.verbindung import VerbindungEintrag
from opencivil.projekt.grundbruch import GrundbruchEintrag
from opencivil.projekt.pfahl import PfahlEintrag
from opencivil.projekt.lesen import felder_pruefen, inhalt_pruefen
from opencivil.projekt.meldung import ProjektFehler, ort, ort_von
from opencivil.projekt.namen import kopie_name, naechster_name
from opencivil.projekt.netz import neue_kennung
from opencivil.projekt.platte import QuerschnittEintrag
from opencivil.projekt.skript import SkriptEintrag
from opencivil.projekt.querschnittsanalyse import QuerschnittsanalyseEintrag
from opencivil.projekt.setzung import SetzungEintrag
from opencivil.projekt.durchstanzen import DurchstanzEintrag
from opencivil.projekt.decke import DeckeEintrag
from opencivil.projekt.fachwerkmodell import FachwerkmodellEintrag
from opencivil.projekt.mauerwerk import MauerwerkEintrag
from opencivil.projekt.boeschung import BoeschungEintrag
from opencivil.projekt.fundament import EinzelfundamentEintrag, StreifenfundamentEintrag
from opencivil.projekt.aufbau import BAUTEILE, Aufbau, aufbauen
from opencivil.projekt.aufbau.kern import Befundquelle


#: Die Listen der Apps ausser den Materialien, je mit der Klasse ihrer
#: Eintraege und der Vorsilbe ihrer Kennungen: die Bauteilarten
#: (:data:`~opencivil.projekt.aufbau.BAUTEILE`) und die Skripte der App
#: «Python». Was «+» in ihnen anlegt, steht im Katalog (``neu``); jede hat
#: eine Sandbox.
APPLISTEN: Dict[str, Tuple[type, str]] = {
    **{art.liste: (art.eintrag, art.vorsilbe) for art in BAUTEILE},
    "skripte": (SkriptEintrag, "p"),
}

#: Wie die Sandbox jeder App heisst (Benutzer, 2026-11-20).
SANDBOX = "Sandbox"

#: Womit ein neues Projekt anfaengt: je Materialart eine Sorte, damit jede App
#: gleich rechnet (Plan vom 2026-11-27; bis dahin nur Beton und Betonstahl) --
#: die erste, die das Fenster «Neues Material» anbietet. Nur das Holz ist
#: GL24h, wie im Plan, nicht C24. Bis 2026-12-11 stand hier je Art ihre Sorte;
#: eine neue Art haette fehlen koennen.
NEUES_PROJEKT: Dict[str, str] = {
    **{name: art.anlegen[0] for name, art in MATERIALARTEN.items()}, "holz": "GL24h",
}


# ===========================================================================
# Projekt
# ===========================================================================

@dataclass
class Projekt(Baukasten, Beschreibung):
    """Die vollstaendige, speicherbare Beschreibung eines Projekts."""

    STAMM = T("Projekt")

    name: str = "Neues Projekt"
    materialien: List[MaterialEintrag] = field(default_factory=list)
    querschnitte: List[QuerschnittEintrag] = field(default_factory=list)
    querschnittsanalysen: List[QuerschnittsanalyseEintrag] = field(default_factory=list)
    """Gezeichnete Querschnitte: Polygone, Bewehrung, Schubwände."""

    schnee_wind: List[SchneeWindEintrag] = field(default_factory=list)
    """Gebäude an ihrem Ort, für ihre Lasten aus Schnee nach SIA 261."""

    balkensysteme: List[BalkensystemEintrag] = field(default_factory=list)
    """Ebene Rahmen: Knoten, Stäbe, Lager, Lasten, Lastfälle."""

    balkensysteme3d: List[Balkensystem3dEintrag] = field(default_factory=list)
    """Rahmen im Raum: wie die ebenen, mit x, y und z und Torsion."""

    balkensysteme_analytisch: List[BalkensystemAnalytischEintrag] = field(default_factory=list)
    """Ebene Rahmen in Zeichen -- Vielfache von L, EI, EA, q, F und M --, mit Formeln als Ergebnis."""

    decken: List[DeckeEintrag] = field(default_factory=list)
    """Stahlbetondecken nach der Streifenmethode: Platten, Lager, Stützen, Träger."""

    durchstanzstellen: List[DurchstanzEintrag] = field(default_factory=list)
    """Stützen und Wände, an denen das Durchstanzen nachgewiesen wird."""

    fachwerkmodelle: List[FachwerkmodellEintrag] = field(default_factory=list)
    """Scheiben mit Lagern und Lasten, für die ein Fachwerk gesucht wird -- eben, ohne Bemessung."""

    verbindungen: List[VerbindungEintrag] = field(default_factory=list)
    """Verbindungen: ein Träger an einer Stütze oder einem Hauptträger, ein Holz an Schlitzblechen."""

    mauerwerke: List[MauerwerkEintrag] = field(default_factory=list)
    """Wände aus unbewehrtem Mauerwerk, in der Ansicht mit Türen, Fenstern und Stürzen."""

    grundbrueche: List[GrundbruchEintrag] = field(default_factory=list)
    """Flachfundamente mit Grundbruch und Gleiten."""

    setzungen: List[SetzungEintrag] = field(default_factory=list)
    """Flachfundamente auf geschichtetem Baugrund, mit ihrer Setzung."""

    einzelfundamente: List[EinzelfundamentEintrag] = field(default_factory=list)
    """
    Einzelfundamente aus Stahlbeton unter einer Stütze, mit ihrem Baugrund --
    jedes bindet einen Grundbruch und Setzungen (:meth:`gebundene`).
    """

    streifenfundamente: List[StreifenfundamentEintrag] = field(default_factory=list)
    """Streifenfundamente aus Stahlbeton unter einer Wand, je Meter -- wie die Einzelfundamente."""

    pfaehle: List[PfahlEintrag] = field(default_factory=list)
    """Einzelpfähle: Bohr- und Mikropfähle mit äusserem und innerem Widerstand."""

    boeschungen: List[BoeschungEintrag] = field(default_factory=list)
    """Böschungen im Schnitt, aus Schichten und Grundwasser -- für ihre Stabilität."""

    erddruecke: List[ErddruckEintrag] = field(default_factory=list)
    """Wände mit dem Boden dahinter, für ihren Erddruck -- Schichten, Grundwasser und Auflast."""

    stuetzmauern: List[StuetzmauerEintrag] = field(default_factory=list)
    """Winkelstützmauern mit ihrem Boden, je Meter -- sie binden Grundbruch und Setzung."""

    erdbeben: List[ErdbebenEintrag] = field(default_factory=list)
    """Gebäude im Erdbeben, nach dem Ersatzkraftverfahren -- Geschosse, jedes mit seinem Kern."""

    skripte: List[SkriptEintrag] = field(default_factory=list)
    """Die Python-Skripte der App «Python» -- gespeichert, nicht gerechnet."""

    sandboxen: Dict[str, str] = field(default_factory=dict)
    """
    Je Liste einer App (:data:`APPLISTEN`) die Kennung ihrer Sandbox, des
    Eintrags zum Ausprobieren -- siehe :meth:`sandbox_zuruecksetzen`. Hier
    und nicht an den Eintraegen: so steht die Regel an einer Stelle, und
    eine Kopie der Sandbox ist von selbst ein gewoehnlicher Eintrag.
    """

    vergeben: Dict[str, int] = field(default_factory=dict)
    """
    Je Vorsilbe die hoechste Nummer, die das Projekt je vergeben hat -- an
    Materialien, Bauteile, Skripte: eine Kennung kommt nie wieder
    (:func:`~opencivil.projekt.netz.neue_kennung`).
    """

    # -- Zugriff ------------------------------------------------------------

    def material(self, kennung: str) -> MaterialEintrag:
        for m in self.materialien:
            if m.kennung == kennung:
                return m
        raise ProjektFehler(T("Material '{kennung}' gibt es im Projekt nicht.", kennung=kennung))

    def querschnitt(self, kennung: str) -> QuerschnittEintrag:
        for q in self.querschnitte:
            if q.kennung == kennung:
                return q
        raise ProjektFehler(T("Querschnitt '{kennung}' gibt es im Projekt nicht.", kennung=kennung))

    def querschnittsanalyse(self, kennung: str) -> QuerschnittsanalyseEintrag:
        for a in self.querschnittsanalysen:
            if a.kennung == kennung:
                return a
        raise ProjektFehler(T("Querschnittsanalyse '{kennung}' gibt es im Projekt nicht.",
                              kennung=kennung))

    def bauteile(self) -> List[Any]:
        """Alle Bauteile in der Reihenfolge der Beschreibung -- siehe :data:`BAUTEILE`."""
        return [eintrag for art in BAUTEILE for eintrag in getattr(self, art.liste)]

    def nur(self, kennung: str) -> "Projekt":
        """
        Eine Kopie, in der von den Bauteilen nur dieses eine steht -- mit
        denen, deren Querschnitt es nimmt (``bezuege``), auch ueber mehrere
        Stufen; die Materialien bleiben. So rechnet die Bewehrungssuche: die
        anderen Bauteile kann sie nicht beeinflussen, und ihre Urteile
        zaehlten sonst mit. Und so holt der MCP-Zugang die Herleitung eines
        Bauteils -- ein Stab, dessen Querschnitt eine Analyse ist, rechnete
        ohne sie nicht. Fuer einen gebundenen Eintrag bleibt sein Fundament:
        aus ihm entsteht er.
        """
        besitzer = self.gebundene().get(kennung)
        if besitzer is not None:
            kennung = besitzer.kennung
        behalten = {kennung, *self.bezuege_von(kennung)}
        kopie = copy.deepcopy(self)
        for art in BAUTEILE:
            setattr(kopie, art.liste,
                    [e for e in getattr(kopie, art.liste) if e.kennung in behalten])
        kopie.sandboxen = {liste: k for liste, k in kopie.sandboxen.items()
                           if any(e.kennung == k for e in getattr(kopie, liste))}
        return kopie

    def bezuege_von(self, kennung: str) -> List[str]:
        """
        Die Bauteile, deren Werte dieses liest, auch ueber mehrere Stufen --
        ohne es selbst, in der Folge der Bauteile. Eine Analyse, die die
        Stellen eines Systems nimmt, liest auch die Analysen, die seine Staebe
        als Querschnitt haben: aendert sich eine davon, gilt ihr Ergebnis
        nicht mehr. Ein Kreis endet, wo er sich schliesst -- eine Analyse kann
        die Stellen eines Systems nehmen, dessen Staebe sie selbst als
        Querschnitt haben. Die eine Stelle fuer diese Regel: fuer
        :meth:`nur` und fuer den Zwischenspeicher
        (:meth:`~opencivil.web.speicher.Lauf.abdruck`).
        """
        alle = {e.kennung: e for e in self.bauteile()}
        gefunden, offen = {kennung}, list(self.bauteil(kennung).bezuege())
        while offen:
            k = offen.pop()
            if k in alle and k not in gefunden:
                gefunden.add(k)
                offen.extend(alle[k].bezuege())
        return [k for k in alle if k in gefunden and k != kennung]

    def bauteil(self, kennung: str) -> Any:
        """Ein Bauteil gleich welcher Art -- eine Platte, eine Analyse, ein System."""
        for eintrag in self.bauteile():
            if eintrag.kennung == kennung:
                return eintrag
        raise ProjektFehler(T("Ein Bauteil '{kennung}' gibt es im Projekt nicht.", kennung=kennung))

    def freie_kennung(self, vorsilbe: str) -> str:
        """Eine Kennung, die es im Projekt nie gab -- siehe :func:`~opencivil.projekt.netz.neue_kennung`."""
        return neue_kennung(self, vorsilbe, [*(e.kennung for e in (*self.materialien,
                                                                   *self.bauteile(),
                                                                   *self.skripte)),
                                             *self.gebundene()])

    # -- Gebundene Eintraege --------------------------------------------------
    #
    # Ein Fundament bindet einen Grundbruch und je Kombination des Gebrauchs
    # eine Setzung (:mod:`opencivil.projekt.fundament`). Gespeichert wird nur
    # das Fundament mit ihren Kennungen; die Eintraege selbst baut jeder
    # Aufbau neu (:attr:`~opencivil.projekt.aufbau.kern.Aufbau.gebunden`), und
    # aendern laesst sich nur das Fundament.

    def gebundene(self) -> Dict[str, Any]:
        """Je Kennung eines gebundenen Eintrags der Eintrag, der ihn bindet."""
        return {kennung: e for e in self.bauteile() for kennung in e.gebunden()}

    def gebundene_vergeben(self) -> None:
        """
        Jedem gebundenen Eintrag, dem sie fehlt, eine Kennung -- nach jeder
        Tat am Projekt, wo die Sandboxen entstehen, und beim Anlegen
        (:meth:`~opencivil.projekt.fundament.Fundamenteintrag.gebundene_vergeben`).
        """
        for e in self.bauteile():
            e.gebundene_vergeben(self.kennung_fuer)

    def bauteilkennungen(self) -> List[str]:
        """Die Kennungen aller Bauteile, dazu die der gebundenen -- fuer die Zwischenspeicher."""
        return [*(e.kennung for e in self.bauteile()), *self.gebundene()]

    def kennung_fuer(self, liste: str) -> str:
        """Eine neue Kennung fuer einen Eintrag der App mit dieser Liste (:data:`APPLISTEN`)."""
        return self.freie_kennung(APPLISTEN[liste][1])

    def gebundener(self, kennung: str) -> Tuple[str, Any]:
        """
        Ein gebundener Eintrag, wie sein Fundament ihn heute bindet, mit der
        Liste seiner App -- gebaut aus dem Fundament allein. Rechnet es nicht,
        gibt es ihn nicht, und der Fehler sagt es am Fundament.
        """
        besitzer = self.gebundene()[kennung]
        gebunden = self.nur(besitzer.kennung).aufbauen().gebunden.get(kennung)
        if gebunden is None:
            raise ProjektFehler(T("das Fundament rechnet nicht – warum, steht bei ihm"),
                                wo=ort_von(besitzer))
        return gebunden.liste, gebunden.eintrag

    def _gebunden_kopieren(self, kennung: str, sprache: str) -> Any:
        """
        ⧉ an einem gebundenen Eintrag: er wird ein freier seiner App, mit den
        Zahlen, die das Fundament ihm heute gibt, am Ende ihrer Liste.
        """
        liste, eintrag = self.gebundener(kennung)
        eintraege = getattr(self, liste)
        kopie = copy.deepcopy(eintrag)
        kopie.kennung = self.kennung_fuer(liste)
        kopie.name = kopie_name(kopie.name, [e.name for e in eintraege], sprache)
        eintraege.append(kopie)
        return kopie

    def verweise(self, kennung: str) -> List[Any]:
        """
        Die Bauteile, die auf diese Kennung zeigen -- als Material oder als
        Querschnitt (:meth:`materialien` und :meth:`bezuege` jedes Eintrags).
        Solange hier etwas steht, loescht :meth:`eintrag_loeschen` sie nicht.

        Eine Sandbox haelt nichts fest: zeigt sie auf etwas Geloeschtes, sagt
        sie es selbst, und zurueckgesetzt nimmt sie wieder das erste Material.
        Sonst liesse sich der einzige Beton nicht loeschen, weil die Sandbox
        der Platten ihn nimmt.
        """
        return [e for e in self.bauteile() if not self.ist_sandbox(e.kennung)
                and (kennung in e.materialien() or kennung in e.bezuege())]

    def eigener_name(self, art: str) -> str:
        """
        Der erste freie Name eines eigenen Materials: BE1, BE2 ..., S1 ..., ST1 ...,
        SP1 ..., H1 ..., PB1 ... oder FL1 ...
        """
        return naechster_name(MATERIALARTEN[art].eigene,
                              (m.anzeigename for m in self.materialien), zwischen="")

    def rechnen(self) -> Ergebnis:
        """
        Alles rechnen, was die Oberflaeche auch rechnet -- ohne sie.

        Dieselben Ziele in derselben Reihenfolge (:meth:`Aufbau.alle_ziele`),
        also derselbe Bericht -- ohne die Sandboxen, wie dort
        (:meth:`ohne_sandboxen`). Ohne Zwischenspeicher: der lohnt sich erst,
        wenn man dieselbe Platte hundertmal rechnet.
        """
        aufbau = self.ohne_sandboxen().aufbauen()
        return Ergebnis(projekt=self, aufbau=aufbau,
                        loesung=aufbau.werk.loese(*aufbau.alle_ziele()))

    # -- Eintraege der Apps -------------------------------------------------
    #
    # Was «+», ⧉ und × in einer App tun -- fuer die Seite (die Anfragen
    # ``eintrag_anlegen``, ``eintrag_kopieren`` und ``eintrag_loeschen`` im
    # Dienst) wie fuer den MCP-Zugang (:mod:`opencivil.mcp`). Bis 2026-12-11
    # tat die Seite dasselbe noch einmal in JavaScript, ohne auf den Kern zu
    # warten, mit Vorlage, ersten Materialien und Stamm aus dem Katalog.

    def eintrag_anlegen(self, liste: str, sprache: str = "de") -> Any:
        """
        «+» einer App: ein frischer Eintrag nach der Vorlage seiner Klasse und
        mit dem ersten Material jeder Art, die er nimmt
        (:meth:`~opencivil.projekt.eintraege.Beschreibung.frisch`), unter einer
        Kennung, die es im Projekt nie gab, am Ende der Liste -- und mit dem
        Namen, den «+» gibt: «Platte 1» (:func:`naechster_name`). Fehlt ein
        Material, das er nimmt, rechnet er erst, wenn eines da ist, wie die
        Sandbox. Was das Werkzeug an ihm benennt, heisst in ``sprache``.
        """
        klasse, vorsilbe = self._app(liste)
        eintraege = getattr(self, liste)
        eintrag = klasse.frisch(self.materialien, sprache)
        eintrag.kennung = self.freie_kennung(vorsilbe)
        eintrag.name = naechster_name(klasse.STAMM, (e.name for e in eintraege), sprache=sprache)
        eintrag.gebundene_vergeben(self.kennung_fuer)
        eintraege.append(eintrag)
        return eintrag

    def eintrag_kopieren(self, kennung: str, sprache: str = "de") -> Any:
        """
        ⧉: eine Kopie gleich hinter dem Original, alles wie dort, nur Kennung
        und Name neu -- «Decke über EG (Kopie)» (:func:`kopie_name`), in
        ``sprache``. Die Kopie der Sandbox ist ein gewoehnlicher Eintrag und
        heisst wie ein neuer, «Platte 1».

        Die Kopie eines Materials ist immer ein eigenes (Benutzer,
        2026-10-19): eine Normsorte gibt es im Projekt nur einmal. Sie heisst
        wie jedes eigene, BE2, S3 … (:meth:`eigener_name`), und nimmt die
        Sorte des Originals als Vorlage und seine Abweichungen mit.

        Die Kopie eines Fundaments bindet eigene Eintraege, unter neuen
        Kennungen. Die Kopie eines gebundenen Eintrags ist ein freier seiner
        App (:meth:`_gebunden_kopieren`).
        """
        if kennung in self.gebundene():
            return self._gebunden_kopieren(kennung, sprache)
        liste, i = self._ort(kennung)
        eintraege = getattr(self, liste)
        kopie = copy.deepcopy(eintraege[i])
        if liste == "materialien":
            kopie.kennung = self.freie_kennung(MATERIALARTEN[kopie.art].kennung)
            kopie.name, kopie.eigenstaendig = self.eigener_name(kopie.art), True
        else:
            klasse, vorsilbe = APPLISTEN[liste]
            namen = [e.name for e in eintraege]
            kopie.kennung = self.freie_kennung(vorsilbe)
            kopie.name = (naechster_name(klasse.STAMM, namen, sprache=sprache)
                          if self.ist_sandbox(kennung) else kopie_name(kopie.name, namen, sprache))
            kopie.gebundene_vergeben(self.kennung_fuer, neu=True)
        eintraege.insert(i + 1, kopie)
        return kopie

    def eintrag_loeschen(self, kennung: str) -> Any:
        """
        ×: ein Eintrag einer App oder ein Material geht -- nicht die Sandbox,
        die nur zurueckgesetzt wird, nicht ein gebundener Eintrag, der zu
        seinem Fundament gehoert, und nicht, solange ein Bauteil auf ihn
        zeigt (:meth:`verweise`); der Fehler nennt dann die Bauteile. Gibt den
        geloeschten Eintrag zurueck.
        """
        besitzer = self.gebundene().get(kennung)
        if besitzer is not None:
            bindung = besitzer.gebunden()[kennung]
            raise ProjektFehler(besitzer.gehoert(), wo=ort(APPLISTEN[bindung.liste][0], {
                "name": bindung.name, "kennung": kennung}))
        liste, i = self._ort(kennung)
        eintrag = getattr(self, liste)[i]
        if self.ist_sandbox(kennung):
            raise ProjektFehler(T("die Sandbox lässt sich nicht löschen, nur zurücksetzen."),
                                wo=ort_von(eintrag))
        verweise = self.verweise(kennung)
        if verweise:
            raise ProjektFehler(T("bleibt, solange noch darauf zeigt: {verweise}.",
                                  verweise=verbunden([ort_von(v) for v in verweise], ", ")),
                                wo=ort_von(eintrag))
        del getattr(self, liste)[i]
        return eintrag

    def _app(self, liste: str) -> Tuple[type, str]:
        """Klasse und Vorsilbe der App mit dieser Liste (:data:`APPLISTEN`)."""
        if liste not in APPLISTEN:
            raise ProjektFehler(T("Eine App mit der Liste '{liste}' gibt es nicht. Möglich sind: "
                                  "{moeglich}.", liste=liste, moeglich=", ".join(APPLISTEN)))
        return APPLISTEN[liste]

    def _ort(self, kennung: str) -> Tuple[str, int]:
        """In welcher Liste der Eintrag steht -- der Materialien oder einer App -- und wo darin."""
        for liste in ("materialien", *APPLISTEN):
            for i, e in enumerate(getattr(self, liste)):
                if e.kennung == kennung:
                    return liste, i
        raise ProjektFehler(T("Einen Eintrag '{kennung}' gibt es im Projekt nicht.",
                              kennung=kennung))

    # -- Sandbox ------------------------------------------------------------
    #
    # In jeder App ein Eintrag zum Ausprobieren (Benutzer, 2026-11-20): immer
    # da, er heisst «Sandbox», laesst sich kopieren, aber nicht loeschen, und
    # beginnt nach jedem Laden der Seite neu. Zum Projekt, wie es im Bericht
    # steht, gehoert er nicht (:meth:`ohne_sandboxen`). Er haelt kein Material
    # und kein Bauteil fest (:meth:`verweise`), und auf ihn zeigt nur eine
    # Sandbox -- sonst rechnete ein Bauteil nach dem Laden der Seite still mit
    # anderem (:func:`~opencivil.projekt.aufbau.aufbauen`).

    def ist_sandbox(self, kennung: str) -> bool:
        """Ob dieser Eintrag die Sandbox seiner App ist."""
        return kennung in self.sandboxen.values()

    def sandbox_zuruecksetzen(self, liste: str, sprache: str = "de") -> Any:
        """
        Die Sandbox einer App, frisch: nach der Vorlage ihrer Klasse und mit
        dem ersten Material jeder Art, das sie nimmt, wie ein neuer Eintrag
        der Oberflaeche (:meth:`~opencivil.projekt.eintraege.Beschreibung.frisch`),
        in ``sprache``. Sie selbst heisst in jeder «Sandbox» (:data:`SANDBOX`).
        Eine vorhandene wird an ihrem Platz ersetzt und behaelt ihre Kennung
        -- wer auf sie zeigt, zeigt weiter auf sie. Eine fehlende kommt
        zuoberst in die Liste.
        """
        if liste not in APPLISTEN:
            raise ProjektFehler(T("Eine Sandbox hat jede App ausser den Materialien – eine Liste "
                                  "'{liste}' gibt es dafür nicht. Möglich sind: {moeglich}.",
                                  liste=liste, moeglich=", ".join(APPLISTEN)))
        klasse, vorsilbe = APPLISTEN[liste]
        eintraege = getattr(self, liste)
        alt = self.sandboxen.get(liste, "")
        sandbox = klasse.frisch(self.materialien, sprache)
        sandbox.kennung = alt or self.freie_kennung(vorsilbe)
        sandbox.name = SANDBOX
        kennungen = [e.kennung for e in eintraege]
        vorher = eintraege[kennungen.index(alt)] if alt in kennungen else None
        sandbox.gebundene_vergeben(self.kennung_fuer, vorher=vorher)
        if alt in kennungen:
            eintraege[kennungen.index(alt)] = sandbox
        else:
            eintraege.insert(0, sandbox)
        self.sandboxen[liste] = sandbox.kennung
        return sandbox

    def sandboxen_anlegen(self, *, frisch: bool = False, sprache: str = "de") -> None:
        """
        Jede Sandbox, die fehlt -- in einem neuen Projekt, in einer Datei, die
        noch keine kennt. Mit ``frisch`` beginnt auch jede vorhandene neu: so
        startet die Seite (Benutzer, 2026-11-20). Dazu die Kennungen der
        Eintraege, die ein Fundament bindet, wo sie fehlen
        (:meth:`gebundene_vergeben`).
        """
        for liste in APPLISTEN:
            if frisch or liste not in self.sandboxen:
                self.sandbox_zuruecksetzen(liste, sprache)
        self.gebundene_vergeben()

    def ohne_sandboxen(self) -> "Projekt":
        """Eine Kopie ohne die Sandboxen -- das Projekt, wie es im Bericht steht."""
        kopie = copy.deepcopy(self)
        for liste, kennung in self.sandboxen.items():
            setattr(kopie, liste, [e for e in getattr(kopie, liste) if e.kennung != kennung])
        kopie.sandboxen = {}
        return kopie

    # -- Pruefung -----------------------------------------------------------

    def pruefen(self) -> None:
        """
        Prueft die Form der Beschreibung -- vor jedem Rechnen und beim Oeffnen
        einer Datei: jedes Feld gegen das, was an ihm steht
        (:func:`~opencivil.projekt.lesen.felder_pruefen`), eine Kennung je
        Eintrag und die Sorte jedes Materials. Was in Python gebaut wurde,
        geht so durch dieselbe Tuer wie eine Datei.

        Den Inhalt -- Bereiche, die Regeln der Bauteile und Materialien, ihre
        Namen -- prueft erst das Rechnen
        (:func:`~opencivil.projekt.lesen.inhalt_pruefen`): ein abgelegtes
        Projekt mit zwei gleich benannten Materialien soll sich oeffnen und
        korrigieren lassen.
        """
        felder_pruefen(self, T("Projekt"))

        # Eine Kennung je Eintrag, ueber alle Arten -- an ihr haengen die
        # Werte im Rechenwerk und die Verweise. Zwei gleiche hiessen: der
        # spaetere ersetzt still den frueheren, und eine Platte rechnete mit
        # dem falschen Beton.
        vergeben: Dict[str, str] = {}

        def eine(eintrag: Any, wer: str) -> None:
            if eintrag.kennung in vergeben:
                raise ProjektFehler(
                    T("{erster} und {wer} haben dieselbe Kennung "
                      "'{eintrag.kennung}'. Jeder Eintrag braucht seine eigene.",
                      erster=vergeben[eintrag.kennung], wer=wer, eintrag=eintrag))
            vergeben[eintrag.kennung] = wer

        for eintrag in [*self.materialien, *self.bauteile(), *self.skripte]:
            eine(eintrag, ort(type(eintrag), {
                "name": getattr(eintrag, "anzeigename", eintrag.name), "kennung": eintrag.kennung}))
        # Die gebundenen Eintraege eines Fundaments: auch ihre Kennungen
        # gibt es nur einmal -- unter ihnen haengen ihre Werte im Rechenwerk.
        for eintrag in self.bauteile():
            for kennung, bindung in eintrag.gebunden().items():
                roh = {"name": bindung.name, "kennung": kennung}
                eine(SimpleNamespace(**roh), ort(APPLISTEN[bindung.liste][0], roh))

        # Je Sandbox: sie steht in ihrer Liste und heisst so. Geloescht oder
        # umbenannt wird sie nur in einer Datei von Hand -- die Oberflaeche
        # bietet beides nicht an.
        for liste, kennung in self.sandboxen.items():
            if liste not in APPLISTEN:
                raise ProjektFehler(T("eine Sandbox hat jede App ausser den Materialien – eine "
                                      "Liste '{liste}' hat keine.", liste=liste), wo=T("Projekt"))
            sandbox = next((e for e in getattr(self, liste) if e.kennung == kennung), None)
            if sandbox is None:
                raise ProjektFehler(T("die Sandbox ({app}) fehlt – eine Sandbox lässt"
                                      " sich nicht löschen, nur zurücksetzen.",
                                      app=APPLISTEN[liste][0].BEZEICHNUNG),
                                    wo=T("Projekt"))
            if sandbox.name != SANDBOX:
                raise ProjektFehler(T("die Sandbox heisst «{SANDBOX}», nicht «{sandbox.name}».",
                                      SANDBOX=SANDBOX, sandbox=sandbox),
                                    wo=ort_von(sandbox))

        for m in self.materialien:
            m.sorte_pruefen()

    def regeln(self, wo: str) -> Iterator[ProjektFehler]:
        """
        Die Namen der Materialien, vor dem Rechnen -- je Material einer. Die
        Meldung nennt nur den Namen: bis 2026-12-03 standen die Kennungen
        dabei, «(b77 und b78)», die der Benutzer nirgends sieht.
        """
        gesehen = set()
        for m in self.materialien:
            if m.anzeigename in gesehen:
                yield ProjektFehler(
                    T("Der Name «{m.anzeigename}» ist zweimal vergeben. Materialnamen müssen "
                      "eindeutig sein, sonst lässt sich im Bericht nicht erkennen, welches "
                      "gemeint ist.", m=m), falsch=True)
            gesehen.add(m.anzeigename)

    def inhalt_pruefen(self) -> None:
        """
        Prueft den Inhalt, vor jedem Rechnen und vor jeder Suche: Bereiche
        und Regeln jedes Eintrags (:func:`~opencivil.projekt.lesen.inhalt_pruefen`).
        Die Form prueft :meth:`pruefen`.
        """
        inhalt_pruefen(self, T("Projekt"))

    # -- Aufbau -------------------------------------------------------------

    def aufbauen(self, **wie: Any) -> Aufbau:
        """
        Baut aus der Beschreibung ein vollstaendiges Rechenwerk.

        Die Arbeit steht in :func:`opencivil.projekt.aufbau.aufbauen`, neben
        dem :class:`Aufbau`, der dabei herauskommt; ``wie`` sind deren
        Angaben, etwa ``schnell``. Fehlt einem gebundenen
        Eintrag die Kennung -- wer in Python baut, legt Kombinationen ohne an
        --, bekommt er sie zuerst (:meth:`gebundene_vergeben`): die Seite hat
        sie schon, jede Tat am Projekt vergibt sie.
        """
        self.gebundene_vergeben()
        return aufbauen(self, **wie)

    # -- Speichern ----------------------------------------------------------

    def speichern(self, pfad: str | Path) -> Path:
        """
        Schreibt das Projekt als Projektdatei, wie «Speichern» der
        Oberflaeche: eine Mappe mit ihm allein, mit ihrer Datenfassung
        (:mod:`~opencivil.projekt.datenfassung`) -- geprueft wie beim Lesen
        (:meth:`~opencivil.projekt.mappe.Mappe.pruefen`): was hier
        gespeichert ist, geht auch wieder auf. Geschrieben wie jede
        Projektdatei (:func:`~opencivil.projekt.datei.schreiben`): bricht
        etwas ab, bleibt die alte heil.
        """
        from opencivil.projekt.datei import als_text, schreiben
        from opencivil.projekt.mappe import Mappe

        mappe = Mappe([self])
        mappe.pruefen()
        ziel = Path(pfad)
        schreiben(ziel, als_text(mappe.als_dict()))
        return ziel

    @classmethod
    def laden(cls, pfad: str | Path) -> "Projekt":
        """
        Das Projekt einer Projektdatei mit einem einzigen, aus jeder
        Datenfassung (:meth:`~opencivil.projekt.mappe.Mappe.oeffnen`). Was
        dabei an einer aelteren angepasst ist, sagt eine Warnung; die Datei
        selbst bleibt, wie sie ist.
        """
        from opencivil.projekt.mappe import Mappe

        mappe, angepasst = Mappe.oeffnen(json.loads(Path(pfad).read_text(encoding="utf-8")))
        if len(mappe.projekte) > 1:
            raise ProjektFehler(T("In {pfad} stehen {anzahl} Projekte – Projekt.laden"
                                  " liest eine Datei mit einem; alle öffnet Mappe.oeffnen.",
                                  pfad=pfad, anzahl=len(mappe.projekte)))
        if angepasst:
            warnings.warn(f"{pfad} stammt aus einer älteren Fassung; beim Öffnen angepasst:\n"
                          + "\n".join(f"- {satz}" for satz in angepasst), stacklevel=2)
        return mappe.projekte[0]

    # -- Startpunkt ---------------------------------------------------------

    @classmethod
    def neu(cls, name: str = "", *, sprache: str = "de") -> "Projekt":
        """
        Ein neues Projekt, wie es «+» in der Oberflaeche anlegt: je
        Materialart eine Sorte (:data:`NEUES_PROJEKT`) und ohne Bauteile. So
        rechnet das erste Bauteil jeder App gleich. Die Sandboxen legt die
        Oberflaeche dazu an (:meth:`sandboxen_anlegen`); wer in Python
        rechnet, braucht sie nicht. Ohne ``name`` heisst es «Neues Projekt»,
        in ``sprache``.
        """
        projekt = cls(name=name or T("Neues Projekt").auf(sprache))
        for art, sorte in NEUES_PROJEKT.items():
            projekt.material_anlegen(art, sorte)
        return projekt

    @classmethod
    def beispiel(cls) -> "Projekt":
        """Das Beispiel, mit dem die Oberflaeche startet -- gebaut in :mod:`.beispiele`."""
        from opencivil.projekt.beispiele import beispiel
        return beispiel()

    @classmethod
    def jeder_nachweis(cls) -> "Projekt":
        """Jeder Nachweis einmal laut -- gebaut in :mod:`.beispiele`."""
        from opencivil.projekt.beispiele import jeder_nachweis
        return jeder_nachweis()
