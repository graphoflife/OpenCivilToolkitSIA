"""
opencivil/projekt/aufbau -- aus der Beschreibung ein Rechenwerk.

VERANTWORTUNG:
:func:`aufbauen` macht aus einem :class:`Projekt` Baustoffe, Querschnitte,
Nachweise, Balkensysteme und Decken und meldet sie in einem :class:`Rechenwerk` an.
Heraus kommt ein :class:`Aufbau` -- das Werk samt allen Nachweisobjekten und
Systemen, nach Bauteil und Art abgelegt, damit Schnittstelle,
Zwischenspeicher und Bewehrungssuche sie wiederfinden.

Die Beschreibung selbst rechnet nichts; hier wird sie zum ersten Mal
Rechnung. Darum stehen auch die Pruefungen hier, die erst beim Bauen
auffallen koennen -- ein Verweis auf ein geloeschtes Material, eine Platte
ohne Bewehrung.

DIE BAUTEILARTEN:
Platte, Querschnittsanalyse, Schnee und Wind, 2D- und 3D-Balkensystem, Balkensystem analytisch,
Decke, Durchstanzen, Fachwerkmodell, Verbindung, Mauerwerk, Grundbruch, Setzung, Einzel- und Streifenfundament, Pfahl, Böschung,
Erddruck, Stützmauer und Erdbeben haben je einen Steckbrief
(:class:`Bauteilart`) in :data:`BAUTEILE` -- Liste in der Datei, Klasse der
Eintraege, Vorsilbe der Kennungen, Namensraum, Baufunktion, die Felder ihrer
Nachweise. Wer alle Bauteile durchgeht, geht diese Liste durch, auch der
Bericht. Gebaut wird je Eintrag ein
:class:`Bauteil`, das seine Nachweise, Ziele und Bezuege selbst fuehrt.

Was Bericht und Oberflaeche je Art brauchen, kennt der Kern nicht; es steht
in ihren Schichten, je an einer Stelle: was ueber der Nachweistabelle steht
(:data:`~opencivil.bericht.zusammenfassung.ANGABEN`), was gezeichnet wird
(:data:`~opencivil.web.zeichendaten.ZEICHNUNGEN`), in der Oberflaeche ihr
Eintrag in arten.js und ihre Zeile in apps.js mit Editor und Karten. Fehlt
eine neue Art dort, meldet es sich -- beim Laden oder in
tests/test_bauteilarten.py; ihre Vorlage im Katalog entsteht von selbst.

WO WAS STEHT:
Hier der Steckbrief, die Liste der Arten und :func:`aufbauen`, das sie
durchgeht. Je Art ein Modul mit ihrer Baufunktion ``bauen``
(:mod:`~opencivil.projekt.aufbau.platte`,
:mod:`~opencivil.projekt.aufbau.querschnittsanalyse`,
:mod:`~opencivil.projekt.aufbau.schnee_wind`,
:mod:`~opencivil.projekt.aufbau.balkensystem`,
:mod:`~opencivil.projekt.aufbau.balkensystem3d`,
:mod:`~opencivil.projekt.aufbau.balkensystem_analytisch`,
:mod:`~opencivil.projekt.aufbau.decke`,
:mod:`~opencivil.projekt.aufbau.durchstanzen`,
:mod:`~opencivil.projekt.aufbau.fachwerkmodell`,
:mod:`~opencivil.projekt.aufbau.verbindung`,
:mod:`~opencivil.projekt.aufbau.mauerwerk`,
:mod:`~opencivil.projekt.aufbau.grundbruch`,
:mod:`~opencivil.projekt.aufbau.setzung`,
:mod:`~opencivil.projekt.aufbau.fundament`,
:mod:`~opencivil.projekt.aufbau.pfahl`,
:mod:`~opencivil.projekt.aufbau.boeschung`,
:mod:`~opencivil.projekt.aufbau.erddruck`,
:mod:`~opencivil.projekt.aufbau.stuetzmauer`,
:mod:`~opencivil.projekt.aufbau.erdbeben`); was mehr als eine braucht, im
Kern (:mod:`~opencivil.projekt.aufbau.kern`): der Aufbau, das Bauteil, die
Baustoffe, die Stahlspannungen und der Knickfall. Bis 2026-10-17 stand alles
in einer Datei von ueber tausend Zeilen.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType
from typing import TYPE_CHECKING, Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.rechenwerk import Rechenwerk
from opencivil.core.sprache import T
from opencivil.projekt.balkensystem import BalkensystemEintrag
from opencivil.projekt.balkensystem3d import Balkensystem3dEintrag
from opencivil.projekt.balkensystem_analytisch import BalkensystemAnalytischEintrag
from opencivil.projekt.boeschung import BoeschungEintrag
from opencivil.projekt.decke import DeckeEintrag
from opencivil.projekt.durchstanzen import DurchstanzEintrag
from opencivil.projekt.erdbeben import ErdbebenEintrag
from opencivil.projekt.erddruck import ErddruckEintrag
from opencivil.projekt.fachwerkmodell import FachwerkmodellEintrag
from opencivil.projekt.fundament import EinzelfundamentEintrag, StreifenfundamentEintrag
from opencivil.projekt.grundbruch import GrundbruchEintrag
from opencivil.projekt.mauerwerk import MauerwerkEintrag
from opencivil.projekt.pfahl import PfahlEintrag
from opencivil.projekt.platte import QuerschnittEintrag
from opencivil.projekt.querschnittsanalyse import QuerschnittsanalyseEintrag
from opencivil.projekt.schnee_wind import SchneeWindEintrag
from opencivil.projekt.setzung import SetzungEintrag
from opencivil.projekt.stuetzmauer import StuetzmauerEintrag
from opencivil.projekt.verbindung import VerbindungEintrag

from opencivil.projekt.aufbau import (
    balkensystem, balkensystem3d, balkensystem_analytisch, boeschung, decke, durchstanzen,
    erdbeben, erddruck, fachwerkmodell, fundament, grundbruch, mauerwerk, pfahl, platte,
    querschnittsanalyse, schnee_wind, setzung, stuetzmauer, verbindung,
)
from opencivil.projekt.aufbau.kern import (
    Aufbau, Bauteil, Befundquelle, baustoff_bauen, ueberschreibungen_setzen,
)
from opencivil.projekt.lesen import inhalt_pruefen
from opencivil.projekt.meldung import ProjektFehler, abbruch, ort_von

if TYPE_CHECKING:
    from opencivil.projekt.projekt import Projekt

__all__ = [
    "ANALYSE", "Aufbau", "BALKENSYSTEM", "BALKENSYSTEM3D", "BALKENSYSTEM_ANALYTISCH", "BAUTEILE",
    "Bauteil", "Bauteilart",
    "DECKE", "DURCHSTANZEN", "EINZELFUNDAMENT", "ERDBEBEN", "ERDDRUCK", "FACHWERKMODELL",
    "GRUNDBRUCH", "PFAHL", "PLATTE", "SCHNEE_WIND", "SETZUNG", "STREIFENFUNDAMENT",
    "STUETZMAUER", "VERBINDUNG", "aufbauen",
]


def aufbauen(projekt: "Projekt", *, schnell: bool = False,
             vorrat: Optional[Befundquelle] = None,
             gescheitert: Mapping[str, ProjektFehler] = MappingProxyType({})) -> Aufbau:
    """
    Baut aus der Beschreibung ein vollstaendiges Rechenwerk.

    Wirft :class:`~opencivil.projekt.meldung.ProjektFehler`, wenn die Form
    der Beschreibung nicht stimmt oder was alle teilen -- zwei Materialien
    mit demselben Namen. Was nur ein Material oder ein Bauteil betrifft,
    haelt nur dieses an (:meth:`Aufbau.unfertig`): ein Wert, den der Kern
    abweist, ein Verweis auf ein Material, das es nicht mehr gibt oder das
    selbst nicht rechnet, alles, was beim Bauen eines Bauteils scheitert
    (Benutzer, 2026-11-19: der Rest rechnet weiter).

    Mit ``schnell`` lassen Nachweise teure Nebenrechnungen weg, die das
    Urteil nicht aendern -- die Suche nach der Knickgrenzkraft und die
    genaue Resistenzlinie --, und ganz stille Nachweise entstehen gar
    nicht erst. Gedacht fuer das Bewehrungswerkzeug, das hundertfach
    rechnet und nur wissen muss, ob es aufgeht. Fuer eine Herleitung ist
    das nichts: dort soll die Zahl stehen, die auch in der Tabelle steht.

    Mit ``vorrat`` nimmt er Befunde, die ein frueherer Aufbau gerechnet hat
    (:attr:`Aufbau.vorrat`) -- der Dienst merkt sie sich zwischen zwei
    Anfragen. ``gescheitert`` sind die Bauteile, deren Rechnung in einem
    frueheren Aufbau abbrach, je Kennung mit dem Grund: sie gelten wie eines,
    dem etwas fehlt, und wer auf sie zeigt, hoert davon
    (:meth:`~opencivil.web.speicher.Lauf.ohne_gescheiterte`).

    Bricht schon das Bauen ab, haelt auch das nur dieses Bauteil an
    (:func:`~opencivil.projekt.meldung.abbruch`) -- ausser im schnellen
    Aufbau: die Bewehrungssuche soll einen Fehler des Programms nicht fuer
    ein Nein halten.
    """
    projekt.pruefen()
    inhalt_pruefen(projekt, T("Projekt"), ohne={"materialien", *(art.liste for art in BAUTEILE)})
    werk = Rechenwerk()
    aufbau = Aufbau(werk=werk, schnell=schnell, vorrat=vorrat)

    # Nur wenn mehrere Materialien derselben Art vorkommen, braucht es
    # Indizes an den Symbolen -- sonst waere f_{cd,C30/37} bloss Ballast.
    je_art: Dict[str, int] = {}
    for m in projekt.materialien:
        je_art[m.art] = je_art.get(m.art, 0) + 1
    for eintrag in projekt.materialien:
        index = eintrag.anzeigename if je_art[eintrag.art] > 1 else ""
        wo = ort_von(eintrag)
        try:
            aufbau.baustoffe[eintrag.kennung] = baustoff_bauen(eintrag, index, wo)
        except ProjektFehler as fehler:
            aufbau.unfertig("materialien", eintrag, wo, fehler,
                            raum=f"{eintrag.art}.{eintrag.kennung}")
    # Vor den Bauteilen, mit den Ueberschreibungen: so kann ein Bauteil schon
    # beim Bauen nach einem Kennwert fragen (:func:`~.kern.kennwert`) -- der
    # Grundbruch nach dem Gewicht seines Wassers.
    for baustoff in aufbau.baustoffe.values():
        baustoff.ins_rechenwerk(werk)
    ueberschreibungen_setzen(projekt, werk, aufbau)

    # Auch im schnellen Aufbau jedes Bauteil: die Formelsammlung entsteht aus
    # ihm. Die Bewehrungssuche loest nur Nachweisziele, ein System kostet sie
    # also nur das Anmelden.
    sandboxen = {e.kennung: e for e in projekt.bauteile() if projekt.ist_sandbox(e.kennung)}
    faengt = ProjektFehler if schnell else Exception
    for art in BAUTEILE:
        eintraege = getattr(projekt, art.liste)
        reihe = _worauf_sie_zeigen_zuerst(eintraege)
        for eintrag in reihe:
            wo = ort_von(eintrag)
            try:
                if eintrag.kennung in gescheitert:
                    raise gescheitert[eintrag.kennung]
                _vorab_pruefen(eintrag, wo, aufbau, sandboxen)
                aufbau.teile[eintrag.kennung] = art.bauen(art, eintrag, aufbau)
            except faengt as fehler:
                aufbau.unfertig(art.liste, eintrag, wo, abbruch(fehler), raum=_raum(art, eintrag))
        if any(a is not b for a, b in zip(reihe, eintraege)):
            # Wieder in der Folge des Projekts: so steht es im Bericht.
            for kennung in [e.kennung for e in eintraege if e.kennung in aufbau.teile]:
                aufbau.teile[kennung] = aufbau.teile.pop(kennung)
    # Der zweite Gang: was erst geht, wenn alle gebaut sind -- die Nachweise
    # einer Analyse, deren Lastfaelle aus einem Balkensystem kommen.
    for art in BAUTEILE:
        if art.danach is None:
            continue
        for eintrag in getattr(projekt, art.liste):
            teil = aufbau.teile.get(eintrag.kennung)
            if teil is None:
                continue
            wo = ort_von(eintrag)
            try:
                art.danach(art, eintrag, teil, aufbau)
            except faengt as fehler:
                del aufbau.teile[eintrag.kennung]
                aufbau.unfertig(art.liste, eintrag, wo, abbruch(fehler), raum=_raum(art, eintrag))
    # Die Hinweise in der Folge des Projekts, wie ohne den zweiten Gang: die
    # Materialien, dann die Bauteile, je Eintrag in der Folge ihres Entstehens,
    # hinter einem Fundament die Eintraege, die es bindet.
    folge = {raum: i for i, raum in enumerate(
        [f"{m.art}.{m.kennung}" for m in projekt.materialien]
        + [r for art in BAUTEILE for e in getattr(projekt, art.liste)
           for r in (_raum(art, e), *_gebundene_raeume(e, aufbau))])}
    aufbau.warnungen.sort(key=lambda w: folge.get(w.raum, len(folge)))
    return aufbau


def _worauf_sie_zeigen_zuerst(eintraege: Sequence[Any]) -> List[Any]:
    """
    Die Einträge einer Liste, jeder nach denen derselben Liste, auf die er
    zeigt -- ein Stahlknoten nach seinen Verbindungen --, sonst in ihrer Folge.
    """
    alle, heraus = {e.kennung: e for e in eintraege}, {}

    def dazu(e: Any, unterwegs: Tuple[str, ...]) -> None:
        for k in e.bezuege():
            if k in alle and k not in heraus and k not in unterwegs:
                dazu(alle[k], (*unterwegs, k))
        heraus.setdefault(e.kennung, e)

    for eintrag in eintraege:
        dazu(eintrag, (eintrag.kennung,))
    return list(heraus.values())


def _raum(art: "Bauteilart", eintrag: Any) -> str:
    """Der Namensraum eines Bauteils: «querschnittsanalyse.a1»."""
    return f"{art.raum}.{eintrag.kennung}"


def _gebundene_raeume(eintrag: Any, aufbau: Aufbau) -> List[str]:
    """Die Namensraeume der Eintraege, die ``eintrag`` bindet, wie der Aufbau sie fand."""
    arten = {art.liste: art for art in BAUTEILE}
    return [_raum(arten[g.liste], g.eintrag) for g in aufbau.gebunden.values()
            if g.besitzer is eintrag]


def _vorab_pruefen(eintrag: Any, wo: str, aufbau: Aufbau, sandboxen: Dict[str, Any]) -> None:
    """
    Was ein Bauteil aufhaelt, bevor es gebaut wird: ein Material, das selbst
    nicht rechnet, ein Wert, den der Kern abweist
    (:func:`~opencivil.projekt.lesen.inhalt_pruefen`), und der Querschnitt
    einer Sandbox (``sandboxen``, je Kennung der Eintrag) in einem Bauteil, das
    selbst keine ist: die Sandbox beginnt nach jedem Laden der Seite neu,
    und das Bauteil rechnete dann still mit anderem. Ein Verweis auf ein
    Material, das es nicht mehr gibt, meldet sich beim Bauen, mit dem, was
    darauf zeigt (:func:`~opencivil.projekt.aufbau.kern.material`).

    Bis 2026-11-19 hielt jedes davon das ganze Projekt an -- auch einen
    Verweis ins Leere erreichte die Bedienung: der Beton eines Pfahls, der
    als Mikropfahl keinen braucht und darum loeschen liess.
    """
    for kennung in eintrag.materialien():
        stoff = aufbau.unfertige.get(kennung)
        # Grau, auch wenn das Material falsch ist: rot steht es bei sich, und
        # die Kopfzeile zählte den einen Fehler sonst zweimal.
        if stoff is not None:
            raise ProjektFehler(T("das Material «{stoff.name}» rechnet nicht – warum, steht bei "
                                  "ihm.", stoff=stoff), wo=wo)
    if eintrag.kennung not in sandboxen:
        for bezug in eintrag.bezuege():
            sandbox = sandboxen.get(bezug)
            if sandbox is not None:
                if isinstance(sandbox, SchneeWindEintrag):
                    raise ProjektFehler(
                        T("eine Last kommt aus dem Gebäude «{sandbox.name}» der Sandbox. Es "
                          "beginnt nach jedem Laden der Seite neu, und hier rechnete es dann still "
                          "mit anderem – eine Kopie davon nehmen (⧉) und die wählen.",
                          sandbox=sandbox), wo=wo, falsch=True)
                if isinstance(sandbox, (BalkensystemEintrag, Balkensystem3dEintrag)):
                    raise ProjektFehler(
                        T("die Kräfte kommen aus dem Balkensystem «{sandbox.name}» der Sandbox. Es "
                          "beginnt nach jedem Laden der Seite neu, und hier rechnete es dann still "
                          "mit anderem – eine Kopie davon nehmen (⧉) und die wählen.",
                          sandbox=sandbox), wo=wo, falsch=True)
                if isinstance(sandbox, VerbindungEintrag):
                    raise ProjektFehler(
                        T("am Knoten sitzt die Verbindung «{sandbox.name}» der Sandbox. Sie "
                          "beginnt nach jedem Laden der Seite neu, und hier rechnete es dann still "
                          "mit anderem – eine Kopie davon nehmen (⧉) und die wählen.",
                          sandbox=sandbox), wo=wo, falsch=True)
                raise ProjektFehler(
                    T("ein Querschnitt nimmt die {art} «{sandbox.name}». Sie"
                      " beginnt nach jedem Laden der Seite neu, und hier rechnete es dann still "
                      "mit anderem – eine Kopie von ihr nehmen (⧉) und die wählen.",
                      art=type(sandbox).BEZEICHNUNG, sandbox=sandbox), wo=wo,
                    falsch=True)
    inhalt_pruefen(eintrag, wo)


# ===========================================================================
# Die Bauteilarten
# ===========================================================================


@dataclass(frozen=True)
class Bauteilart:
    """
    Der Steckbrief einer Bauteilart: was der Kern ausserhalb ihres Eintrags
    und ihrer Baufunktion von ihr wissen muss. Eine neue Art kommt in
    :data:`BAUTEILE` dazu -- und in die Verzeichnisse von Bericht und
    Oberflaeche, siehe Dateikopf.
    """

    name: str
    """Wie sie im Aufbau, im Bericht und in der Oberflaeche heisst: ``platte``."""

    liste: str
    """Ihre Liste im :class:`Projekt` und in der Datei: ``querschnitte``."""

    eintrag: type
    """Die Klasse ihrer Eintraege -- sie liest einen Eintrag aus der Datei."""

    vorsilbe: str
    """Womit ihre Kennungen beginnen: ``q`` fuer q1, q2 ..."""

    raum: str
    """Womit ihre Namensraeume beginnen: ``querschnitt`` fuer querschnitt.q1."""

    bereich: str
    """Wie ihr Abschnitt in der Formelsammlung heisst."""

    bauen: Callable[["Bauteilart", Any, Aufbau], Bauteil]
    """
    Aus dem Eintrag das Bauteil -- Objekt und Nachweise, angemeldet im Werk.
    Wo es nichts zu rechnen gibt, wirft sie einen :class:`ProjektFehler`
    mit dem Grund: eine Querschnittsanalyse, in der noch nichts gezeichnet
    ist. Bis 2026-11-20 gaben drei Baufunktionen dafuer ``None`` zurueck.
    """

    danach: Optional[Callable[["Bauteilart", Any, Bauteil, Aufbau], None]] = None
    """
    Was sie baut, wenn alle Bauteile gebaut sind -- oder nichts. Die
    Querschnittsanalyse baut hier ihre Nachweise: ein Balkensystem liest ihre
    Werte, und ihre Lastfaelle koennen aus ihm kommen
    (:func:`~opencivil.projekt.aufbau.querschnittsanalyse.danach`). Wirft sie
    einen :class:`ProjektFehler`, rechnet das Bauteil nicht, wie beim Bauen.
    """

    felder: Tuple[str, ...] = ()
    """
    Die Felder des :class:`Aufbau`, in denen ihre Nachweise stehen, in der
    Folge ihrer Herleitung: so rechnet ein Bauteil seine Nachweise
    (:attr:`Bauteil.nachweise`), so stehen sie in Herleitung und Bericht.
    Jedes Feld gehoert einer Art, und jeder Nachweis darin traegt
    ``d_ausnutzung``. Wer keine eigenen Nachweise fuehrt -- Balkensystem,
    Decke, Fachwerkmodell --, hat keine. Bis 2026-12-10 standen alle Felder in
    einer Liste im Aufbau, die Felder jeder neuen App hinten angehaengt; der
    Bericht folgte dieser Liste statt dem Baum.
    """


PLATTE = Bauteilart("platte", "querschnitte", QuerschnittEintrag, "q",
                    "querschnitt", "Platte", platte.bauen, felder=platte.FELDER)
ANALYSE = Bauteilart("querschnittsanalyse", "querschnittsanalysen",
                     QuerschnittsanalyseEintrag, "a", "querschnittsanalyse",
                     "Querschnittsanalyse", querschnittsanalyse.bauen,
                     danach=querschnittsanalyse.danach, felder=querschnittsanalyse.FELDER)
#: Die Kennungen v1, v2 ...: «s» tragen schon die Betonstaehle und «w» die Setzungen -- v wie
#: Verwehung. Sie führt keine Nachweise: ihre Lasten stehen als Kennzahlen unter ihr.
SCHNEE_WIND = Bauteilart("schnee_wind", "schnee_wind", SchneeWindEintrag, "v", "schnee_wind",
                         T("Schnee und Wind"), schnee_wind.bauen)
BALKENSYSTEM = Bauteilart("balkensystem", "balkensysteme", BalkensystemEintrag, "r",
                          "balkensystem", "Balkensysteme", balkensystem.bauen)
#: Die Kennungen u1, u2 ...: «r» tragen die Rahmen in der Ebene.
BALKENSYSTEM3D = Bauteilart("balkensystem3d", "balkensysteme3d", Balkensystem3dEintrag, "u",
                            "balkensystem3d", "3D-Balkensysteme", balkensystem3d.bauen)
#: Die Kennungen y1, y2 ...: «a» tragen die Analysen -- y, die Unbekannte einer Gleichung.
#: Ihr Abschnitt heisst wie ihr Titel in der Seite, eine Vorlage: die Sperrklinke
#: der Sprachen zaehlt keinen neuen deutschen Text.
BALKENSYSTEM_ANALYTISCH = Bauteilart("balkensystem_analytisch", "balkensysteme_analytisch",
                                     BalkensystemAnalytischEintrag, "y", "balkensystem_analytisch",
                                     T("Balkensysteme analytisch"), balkensystem_analytisch.bauen)
#: Die Kennungen e1, e2 ...: «d» tragen schon die Durchstanzstellen.
DECKE = Bauteilart("decke", "decken", DeckeEintrag, "e", "decke", "Decken", decke.bauen)
GRUNDBRUCH = Bauteilart("grundbruch", "grundbrueche", GrundbruchEintrag, "g",
                        "grundbruch", "Grundbruch", grundbruch.bauen,
                        felder=grundbruch.FELDER)
#: Die Kennungen w1, w2 ...: «s» tragen schon die Betonstaehle.
SETZUNG = Bauteilart("setzung", "setzungen", SetzungEintrag, "w", "setzung", "Setzung",
                     setzung.bauen, felder=setzung.FELDER)
DURCHSTANZEN = Bauteilart("durchstanzen", "durchstanzstellen", DurchstanzEintrag, "d",
                          "durchstanzen", "Durchstanzen", durchstanzen.bauen,
                          felder=durchstanzen.FELDER)
#: Die Kennungen f1, f2 ...: die Fluessigkeiten tragen «fl», das verwechselt sich nicht.
FACHWERKMODELL = Bauteilart("fachwerkmodell", "fachwerkmodelle", FachwerkmodellEintrag, "f",
                            "fachwerkmodell", "Fachwerkmodelle", fachwerkmodell.bauen)
#: Die Kennungen j1, j2 ...: «v» trägt schon Schnee und Wind -- j wie Joint.
VERBINDUNG = Bauteilart("verbindung", "verbindungen", VerbindungEintrag, "j", "verbindung",
                        T("Verbindungen", zusammenhang="stahlbau"), verbindung.bauen,
                        felder=verbindung.FELDER)
#: Die Kennungen m1, m2 ...: die Mauerwerke unter den Materialien tragen «mw», das
#: verwechselt sich nicht (:func:`~opencivil.projekt.netz.nummer`).
MAUERWERK = Bauteilart("mauerwerk", "mauerwerke", MauerwerkEintrag, "m", "mauerwerk",
                       "Mauerwerk", mauerwerk.bauen, felder=mauerwerk.FELDER)
#: Die Kennungen i1, i2 ...: «e» tragen die Decken, «f» die Fachwerkmodelle -- i aus
#: «Einzel». Ihr Abschnitt heisst wie ihr Titel in der Seite, eine Vorlage.
EINZELFUNDAMENT = Bauteilart("einzelfundament", "einzelfundamente", EinzelfundamentEintrag, "i",
                             "einzelfundament", T("Einzelfundamente"), fundament.bauen,
                             felder=fundament.felder("einzelfundament", False))
#: Die Kennungen l1, l2 ...: «s» tragen die Betonstaehle -- l wie Linie, die Wand darauf.
STREIFENFUNDAMENT = Bauteilart("streifenfundament", "streifenfundamente",
                               StreifenfundamentEintrag, "l", "streifenfundament",
                               T("Streifenfundamente"), fundament.bauen,
                               felder=fundament.felder("streifenfundament", True))
#: Die Kennungen t1, t2 ...: «p» tragen schon die Skripte.
PFAHL = Bauteilart("pfahl", "pfaehle", PfahlEintrag, "t", "pfahl", "Pfähle", pfahl.bauen,
                   felder=pfahl.FELDER)
#: Die Kennungen n1, n2 ...: «b» tragen schon die Betone -- n wie Neigung.
BOESCHUNG = Bauteilart("boeschung", "boeschungen", BoeschungEintrag, "n", "boeschung",
                       "Böschungen", boeschung.bauen, felder=boeschung.FELDER)
#: Die Kennungen k1, k2 ...: «e» tragen schon die Decken und «w» die Setzungen -- k wie Keil.
#: Ihr Abschnitt heisst wie ihr Titel in der Seite, eine Vorlage. Sie führt keine Nachweise:
#: ihre Bemessungswerte stehen als Kennzahlen unter ihr.
ERDDRUCK = Bauteilart("erddruck", "erddruecke", ErddruckEintrag, "k", "erddruck",
                      T("Erddruck"), erddruck.bauen)
#: Die Kennungen z1, z2 ...: «s» tragen schon die Betonstaehle -- z wie Zurückhalten.
STUETZMAUER = Bauteilart("stuetzmauer", "stuetzmauern", StuetzmauerEintrag, "z", "stuetzmauer",
                         T("Stützmauern"), stuetzmauer.bauen, felder=stuetzmauer.FELDER)
#: Die Kennungen h1, h2 ...: «e» tragen schon die Decken -- h wie Haus.
ERDBEBEN = Bauteilart("erdbeben", "erdbeben", ErdbebenEintrag, "h", "erdbeben", "Erdbeben",
                      erdbeben.bauen, felder=erdbeben.FELDER)

#: Die Bauteilarten, in der Reihenfolge von Baum, Bericht und Rechnung -- ein
#: Balkensystem liest Werte der Platten und Analysen, also kommt es nach
#: ihnen, das Erdbeben ebenso; die Nachweise einer Analyse koennen Stellen
#: eines Balkensystems lesen, darum baut sie sie im zweiten Gang
#: (:attr:`Bauteilart.danach`). Eine Verbindung kann Stabenden eines Balkensystems
#: lesen und kommt nach ihnen. Decke, Durchstanzen, Fachwerkmodell, Mauerwerk, Grundbruch, Setzung, Pfahl, Böschung und Erddruck lesen nichts von den anderen,
#: Schnee und Wind auch nicht -- sie stehen vor den Tragwerken, die ihre Lasten tragen.
#: Ein Fundament und eine Stützmauer binden einen Grundbruch und Setzungen; sie stehen gleich
#: hinter ihnen (:mod:`~opencivil.projekt.aufbau.bindung`), nach den freien.
#: Wer alle Bauteile durchgeht (Lesen, Kennungen, Aufbau, Zwischenspeicher,
#: Erkennen einer Datei), geht diese Liste durch.
BAUTEILE: Tuple[Bauteilart, ...] = (PLATTE, ANALYSE, SCHNEE_WIND, BALKENSYSTEM,
                                     BALKENSYSTEM3D, BALKENSYSTEM_ANALYTISCH, DECKE, DURCHSTANZEN, FACHWERKMODELL,
                                     VERBINDUNG, MAUERWERK, GRUNDBRUCH, SETZUNG, EINZELFUNDAMENT,
                                     STREIFENFUNDAMENT, PFAHL, BOESCHUNG, ERDDRUCK, STUETZMAUER,
                                     ERDBEBEN)
