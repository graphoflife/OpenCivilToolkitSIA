"""
opencivil/web/zeichendaten.py -- was die Oberflaeche je Bauteil zeichnet, nach seiner Art.

VERANTWORTUNG:
Je Bauteilart (:data:`~opencivil.projekt.aufbau.BAUTEILE`) ihre
:class:`Zeichnung`: was aus Aufbau und Loesung die Zeichendaten eines
Eintrags macht, was sie zeigen, solange ihm noch etwas fehlt, und wo es sie
gibt, die Bilder in einem Fall. Die Bilder der Platte kommen anders, aus
den Linien und Kurven der Antwort und aus eigenen Anfragen -- sie bekommt
hier nur, was sie bei ihrer Bewehrung sagt; ebenso die Querschnittsanalyse
nur, was sie aus einem Balkensystem nimmt.

Die Rechnung legt die Zeichendaten jedes Bauteils unter seiner Kennung ab,
``zeichendaten[kennung]`` (:func:`zeichendaten`); ein Zeichenfenster fragt
nach jeder Aenderung nach seinen (:func:`opencivil.web.dienst.zeichnung`).
Beide Wege bringen dazu die Materialien des Bauteils (:func:`zeichnung`).
Fehlt hier eine Art, meldet sich das beim Laden -- nicht erst als leeres
Bild. Bis 2026-11-10 stand je Art ein eigener Schluessel in der Antwort,
bis 2026-12-10 hatte jedes Zeichenfenster seine eigene Anfrage, und nur
zwei davon zeigten grau, was fehlt.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Optional

from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T, satzanfang, verbunden
from opencivil.einwirkungen.kombinationen import Grenzzustand
from opencivil.projekt import Aufbau, Bauteil
from opencivil.projekt.aufbau import (
    ANALYSE, BALKENSYSTEM, BALKENSYSTEM3D, BALKENSYSTEM_ANALYTISCH, BAUTEILE, BOESCHUNG, DECKE,
    DURCHSTANZEN, EINZELFUNDAMENT, ERDBEBEN, ERDDRUCK, FACHWERKMODELL, GRUNDBRUCH, MAUERWERK, PFAHL,
    PLATTE, SCHNEE_WIND, SETZUNG, STREIFENFUNDAMENT, STUETZMAUER, VERBINDUNG,
)
from opencivil.projekt.aufbau.aus_system import AusDemSystem
from opencivil.projekt.aufbau.kern import SPANNUNGEN, Unfertiges
from opencivil.projekt.einwirkungen import MitEinwirkungen
from opencivil.stabwerk.stellen import aeusserste_stellen
from opencivil.stabwerk.system import Meldung
from opencivil.web import (
    analytischdaten, balkendaten, boeschungsdaten, deckendaten, durchstanzdaten, erdbebendaten,
    erddruckdaten, fachwerkdaten, falldaten, fundamentdaten, grundbruchdaten, mauerwerkdaten, pfahldaten,
    schneewinddaten, setzungsdaten, stuetzmauerdaten, verbindungsdaten,
)

#: Die Meldungen einer Zeichnung, je ``{text, elemente, fehler, unfertig}``.
Meldungen = List[Dict[str, Any]]


def _nur_meldungen(meldungen: Meldungen) -> Dict[str, Any]:
    return {"meldungen": meldungen}


@dataclass(frozen=True)
class Fallbilder:
    """
    Die Bilder eines Bauteils in einem Fall -- gross, und nur gebraucht,
    wenn jemand hinsieht. ``faelle``: aus seinem Befund, welche Faelle
    gerechnet sind, keiner, wenn es nicht rechnet; ``bilder``: die in einem
    davon.
    """

    faelle: Callable[[Any], List[str]]
    bilder: Callable[[Bauteil, Any, str], Dict[str, Any]]


@dataclass(frozen=True)
class Zeichnung:
    """
    Was die Oberflaeche von einem Bauteil einer Art zeichnet. ``daten``: aus
    Aufbau und Loesung, auch wenn es nicht rechnet. ``leer``: solange ihm
    etwas fehlt, ohne das es gar nicht gebaut wird, etwa ein Material --
    dieselben Schluessel, leer, darin nur die Meldungen, die das sagen
    (:func:`unfertig`). ``im_fall``: wo es sie gibt, die Bilder in einem Fall.
    ``trotzdem``: was aus dem Eintrag allein auch dann dasteht, wenn er nicht
    rechnet -- eine Verbindung, deren Abstände zu klein sind, zeigt welche.
    """

    daten: Callable[[Aufbau, str, Loesung], Dict[str, Any]]
    leer: Callable[[Meldungen], Dict[str, Any]] = _nur_meldungen
    im_fall: Optional[Fallbilder] = None
    trotzdem: Optional[Callable[[Any, Any], Dict[str, Any]]] = None


def _leer(uebersicht: Callable[[None], Dict[str, Any]]) -> Callable[[Meldungen], Dict[str, Any]]:
    """Die Uebersicht ohne Befund -- alles leer --, darin die Meldungen, warum."""
    return lambda meldungen: {**uebersicht(None), "meldungen": meldungen}


def _balkensystem(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """
    Eben wie im Raum: die knappe Uebersicht, je Querschnitt sein Umriss und
    die Achse, um die sich sein Profil biegt, und je Linie ihre Achsen, die
    die Oberflaeche nicht selbst legt -- auch wenn das System nicht rechnet --,
    und was die Lasten aus Schnee und Wind sind.
    """
    teil = aufbau.teile[kennung]
    system = teil.objekt
    return {"uebersicht": balkendaten.uebersicht(loesung.befunde.get(system.rechnung.id)),
            "umrisse": balkendaten.umrisse(system),
            "biegeachsen": balkendaten.biegeachsen(teil.eintrag),
            "achsen": balkendaten.stabachsen(system),
            "aus_schnee_wind": schneewinddaten.genommen(system.aus_schnee_wind)}


def _analytisch(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """
    Ein Balkensystem analytisch: die knappe Uebersicht und je Linie ihre
    Achsen und ihre Laenge -- auch wenn das System nicht rechnet.
    """
    teil = aufbau.teile[kennung]
    linien = analytischdaten.linien(teil.eintrag)
    return {"uebersicht": analytischdaten.uebersicht(loesung.befunde.get(teil.objekt.rechnung.id)),
            "achsen": {k: l["achsen"] for k, l in linien.items()},
            "laengen": {k: l["laenge"] for k, l in linien.items()}}


def _balkensystem_leer(meldungen: Meldungen) -> Dict[str, Any]:
    """
    Die Uebersicht eines Systems ohne Befund, darin die Meldungen. Ohne
    Achsen: das Fenster behaelt die der letzten Antwort, und die Faser
    springt nicht weg, solange etwa ein Material fehlt. Die Umrisse nimmt es
    aus der Rechnung.
    """
    return {"uebersicht": {**balkendaten.uebersicht(None), "meldungen": meldungen}}


#: Die Verlaeufe eines Balkensystems in einem Fall, eben wie im Raum.
_VERLAEUFE = Fallbilder(balkendaten.faelle,
                        lambda teil, befund, fall: balkendaten.verlauf(befund, fall))

#: Die Bilder eines Balkensystems analytisch in einem Fall.
_FORMELBILDER = Fallbilder(analytischdaten.faelle,
                           lambda teil, befund, fall: analytischdaten.verlauf(befund, fall))

#: Die Bilder einer Decke in einem Fall, auch laengs ihrer Schnitte.
_DECKENBILDER = Fallbilder(deckendaten.faelle, lambda teil, befund, fall: deckendaten.ergebnis(
    befund, fall, teil.eintrag.schnittlinien()))


def _platte(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """
    Was die Platte bei ihrer Bewehrung sagt, ``meldungen`` je ``{text,
    fehler}``: rot, was eine konstruktive Regel verletzt, grau, was die Norm
    nur mit Ausnahmen zulaesst
    (:mod:`~opencivil.nachweis.konstruktive_regeln`). Ausgeschaltet nichts --
    dann steht ein Mangel als stiller unter der Zusammenfassung.
    """
    regeln = aufbau.feld("konstruktion").get(kennung)
    if regeln is None or regeln.still or regeln.id not in loesung.befunde:
        return {"meldungen": []}
    befund = loesung.befund(regeln)
    return {"meldungen": [{"text": f.begruendung, "fehler": True}
                          for f in befund.ergebnisse if not f.erfuellt]
                         + [{"text": h, "fehler": False} for h in befund.hinweise]}


def _analyse(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """
    Was die Kachel «Aus dem Balkensystem» vom Kern braucht -- ``None`` ohne
    System: welches gerechnet ist (die Oberflaeche zeigt es nur, solange es
    das gewaehlte ist), welche Staebe sich waehlen lassen und welche zaehlen,
    die Saetze, die grau dastehen, und je Art der Kombination ihre Stellen
    (:mod:`~opencivil.projekt.aufbau.aus_system`): wie viele, und die
    aeussersten je mit Name, Grund und Werten als Lastfall, in kN und kNm.
    ``gebrauch`` sagt je Liste einer Stahlspannung, wie viele Stellen in sie
    gehen -- ``None``, wo das System die Art nicht hat und die Analyse
    schaetzt. Ihre Bilder holt die Analyse anders.
    """
    teil = aufbau.teile[kennung]
    aus = teil.aus_system
    if aus is None:
        return {"aus_system": None}
    return {"aus_system": {
        "system": teil.eintrag.aus_system.system, "name": aus.system,
        "kandidaten": [{"kennung": k, "querschnitt": q} for k, q in aus.kandidaten],
        "staebe": aus.staebe, "hinweise": aus.hinweise,
        "gruppen": [_stellengruppe(aus, art) for art, stellen in aus.stellen.items() if stellen],
        "gebrauch": {s.liste: len(aus.stellen[s.art]) if aus.gibt(s.art) else None
                     for s in SPANNUNGEN},
    }}


def _stellengruppe(aus: AusDemSystem, art: Grenzzustand) -> Dict[str, Any]:
    """Die Stellen einer Art: wie sie heisst, wie viele gerechnet sind, und die aeussersten."""
    felder = ("N_Ed", "V_y_Ed", "V_z_Ed", "T_Ed", "M_y_Ed", "M_z_Ed")
    stellen = aus.stellen[art]
    faelle = {l.name: l for l in aus.lastfaelle(art)}
    return {"art": art.value, "titel": art.titel, "anzahl": len(stellen),
            "stellen": [{"name": name, "gruende": verbunden(list(s.gruende), ", "),
                         **{f: getattr(faelle[name], f) for f in felder}}
                        for name, s in aeusserste_stellen(stellen)]}


#: Je Bauteilart, nach ihrem Namen, was die Oberflaeche von einem Eintrag
#: zeichnet. Bis 2026-12-03 stand bei der Platte ``None``: ihre Bilder kommen
#: anders, und gesagt hatte sie hier nichts.
ZEICHNUNGEN: Dict[str, Zeichnung] = {
    PLATTE.name: Zeichnung(_platte),
    ANALYSE.name: Zeichnung(_analyse),
    BALKENSYSTEM.name: Zeichnung(_balkensystem, _balkensystem_leer, _VERLAEUFE),
    BALKENSYSTEM3D.name: Zeichnung(_balkensystem, _balkensystem_leer, _VERLAEUFE),
    BALKENSYSTEM_ANALYTISCH.name: Zeichnung(_analytisch, _balkensystem_leer, _FORMELBILDER),
    DECKE.name: Zeichnung(deckendaten.zeichnung, _leer(deckendaten.uebersicht), _DECKENBILDER),
    DURCHSTANZEN.name: Zeichnung(durchstanzdaten.situation),
    FACHWERKMODELL.name: Zeichnung(fachwerkdaten.zeichnung, _leer(fachwerkdaten.uebersicht)),
    VERBINDUNG.name: Zeichnung(verbindungsdaten.situation, verbindungsdaten.leer,
                               trotzdem=verbindungsdaten.trotzdem),
    MAUERWERK.name: Zeichnung(mauerwerkdaten.zeichnung, _leer(mauerwerkdaten.uebersicht)),
    GRUNDBRUCH.name: Zeichnung(grundbruchdaten.situation),
    SETZUNG.name: Zeichnung(setzungsdaten.situation),
    EINZELFUNDAMENT.name: Zeichnung(fundamentdaten.situation, fundamentdaten.leer),
    STREIFENFUNDAMENT.name: Zeichnung(fundamentdaten.situation, fundamentdaten.leer),
    PFAHL.name: Zeichnung(pfahldaten.situation),
    BOESCHUNG.name: Zeichnung(boeschungsdaten.zeichnung,
                              _leer(lambda befund: boeschungsdaten.uebersicht(befund, {}))),
    SCHNEE_WIND.name: Zeichnung(schneewinddaten.situation, schneewinddaten.leer),
    ERDDRUCK.name: Zeichnung(erddruckdaten.situation, erddruckdaten.leer),
    STUETZMAUER.name: Zeichnung(stuetzmauerdaten.situation, stuetzmauerdaten.leer),
    ERDBEBEN.name: Zeichnung(erdbebendaten.ansicht),
}

_ohne = {a.name for a in BAUTEILE} - set(ZEICHNUNGEN)
if _ohne:
    raise RuntimeError(f"zeichendaten.py: fuer {', '.join(sorted(_ohne))} steht nicht, was "
                       f"gezeichnet wird.")


def zeichnung(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """
    Die Zeichendaten eines Bauteils nach seiner Art, dazu die Materialien,
    auf die es zeigt, wo sie wirken, wie der Kern sie zaehlt
    (``materialien``): fuer sie waehlt der Querschnitt eines Balkensystems
    seine Werte je Material, aus der Platte oder Analyse, aus der er kommt.
    Wo sich Kombinationen selbst bilden können, auch diese (``automatik``).
    Bis 2026-12-11 baute das Balkensystem dafuer das Zeichenfenster der
    Analyse, ungesehen, und schrieb die Regel der Platte selbst.
    """
    teil = aufbau.teile[kennung]
    return {**ZEICHNUNGEN[teil.art.name].daten(aufbau, kennung, loesung),
            "materialien": teil.eintrag.materialien(),
            **({"automatik": falldaten.automatik(teil.objekt.gebildet, teil.eintrag.AUTOMATISCH)}
               if isinstance(teil.eintrag, MitEinwirkungen) else {})}


def zeichendaten(aufbau: Aufbau, loesung: Loesung) -> Dict[str, Any]:
    """
    Je Bauteil, nach Kennung, seine Zeichendaten (:func:`zeichnung`) -- auch
    eines, das nicht rechnet und trotzdem etwas zeigt (:func:`unfertig`).
    """
    zeigen_trotzdem = {a.liste for a in BAUTEILE if ZEICHNUNGEN[a.name].trotzdem}
    return {**{kennung: zeichnung(aufbau, kennung, loesung) for kennung in aufbau.teile},
            **{kennung: unfertig(u) for kennung, u in aufbau.unfertige.items()
               if u.liste in zeigen_trotzdem}}


def unfertig(fehlt: Unfertiges) -> Dict[str, Any]:
    """
    Die Zeichendaten eines Bauteils, dem etwas fehlt, ohne das es nicht
    gebaut wird: leer, darin nur, was fehlt -- grau, rot, wo es sich
    widerspricht, etwa ein Beton als Wasser --, und was sein Eintrag
    allein schon zeigt (``trotzdem``).
    """
    art = next(a for a in BAUTEILE if a.liste == fehlt.liste)
    meldung = Meldung(T("{grund}.", grund=satzanfang(fehlt.grund)), fehler=fehlt.falsch, unfertig=not fehlt.falsch)
    zeichnung_der_art = ZEICHNUNGEN[art.name]
    trotzdem = zeichnung_der_art.trotzdem
    return {**zeichnung_der_art.leer([meldung.als_dict()]),
            **(trotzdem(fehlt.eintrag, fehlt.form) if trotzdem else {})}
