"""
opencivil/web/zeichendaten.py -- was die Oberflaeche je Bauteil zeichnet, nach seiner Art.

VERANTWORTUNG:
Je Bauteilart (:data:`~opencivil.projekt.aufbau.BAUTEILE`) die Funktion,
die aus Aufbau und Loesung die Zeichendaten eines Eintrags macht. Die
Bilder der Platte kommen anders, aus den Linien und Kurven der Antwort und
aus eigenen Anfragen -- sie bekommt hier nur, was sie bei ihrer Bewehrung
sagt; ebenso die Querschnittsanalyse nur, was sie aus einem Balkensystem
nimmt. Die
Schnittstelle legt sie unter einem Schluessel ab, ``zeichendaten[kennung]``
(:func:`zeichendaten`). Fehlt hier eine Art, meldet sich das beim Laden --
nicht erst als leeres Bild. Bis 2026-11-10 stand je Art ein eigener
Schluessel in der Antwort.
"""

from __future__ import annotations

from typing import Any, Callable, Dict

from opencivil.core.rechenwerk import Loesung
from opencivil.projekt import Aufbau
from opencivil.projekt.aufbau import (
    ANALYSE, BALKENSYSTEM, BALKENSYSTEM3D, BAUTEILE, BOESCHUNG, DECKE, DURCHSTANZEN, ERDBEBEN,
    FACHWERKMODELL, GRUNDBRUCH, MAUERWERK, PFAHL, PLATTE, SETZUNG,
)
from opencivil.web import (
    balkendaten, boeschungsdaten, deckendaten, durchstanzdaten, erdbebendaten, fachwerkdaten,
    grundbruchdaten, mauerwerkdaten, pfahldaten, setzungsdaten,
)


def _balkensystem(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """
    Eben wie im Raum: die knappe Uebersicht, je Querschnitt sein Umriss und
    die Achse, um die sich sein Profil biegt, und je Linie ihre Achsen, die
    die Oberflaeche nicht selbst legt -- auch wenn das System nicht rechnet.
    """
    teil = aufbau.teile[kennung]
    system = teil.objekt
    return {"uebersicht": balkendaten.uebersicht(loesung.befunde.get(system.rechnung.id)),
            "umrisse": balkendaten.umrisse(system, loesung),
            "biegeachsen": balkendaten.biegeachsen(teil.eintrag),
            "achsen": balkendaten.stabachsen(system)}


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
    die Saetze, die grau dastehen, und je Stelle ihr Name, wofuer sie
    massgebend ist und ihre Werte als Lastfall, in kN und kNm
    (:mod:`~opencivil.projekt.aufbau.aus_system`). Ihre Bilder holt die
    Analyse anders.
    """
    teil = aufbau.teile[kennung]
    aus = teil.aus_system
    if aus is None:
        return {"aus_system": None}
    felder = ("N_Ed", "V_y_Ed", "V_z_Ed", "T_Ed", "M_y_Ed", "M_z_Ed")
    return {"aus_system": {
        "system": teil.eintrag.aus_system.system, "name": aus.system,
        "kandidaten": [{"kennung": k, "querschnitt": q} for k, q in aus.kandidaten],
        "staebe": aus.staebe, "hinweise": aus.hinweise,
        "stellen": [{"name": l.name, "gruende": ", ".join(s.gruende),
                     **{f: getattr(l, f) for f in felder}}
                    for (_, s), l in zip(aus.stellen, aus.lastfaelle)],
    }}


#: Je Bauteilart, nach ihrem Namen, was die Oberflaeche von einem Eintrag
#: zeichnet. Bis 2026-12-03 stand bei der Platte ``None``: ihre Bilder kommen
#: anders, und gesagt hatte sie hier nichts.
ZEICHENDATEN: Dict[str, Callable[[Aufbau, str, Loesung], Any]] = {
    PLATTE.name: _platte,
    ANALYSE.name: _analyse,
    BALKENSYSTEM.name: _balkensystem,
    BALKENSYSTEM3D.name: _balkensystem,
    DECKE.name: deckendaten.zeichnung,
    DURCHSTANZEN.name: durchstanzdaten.situation,
    FACHWERKMODELL.name: fachwerkdaten.zeichnung,
    MAUERWERK.name: mauerwerkdaten.zeichnung,
    GRUNDBRUCH.name: grundbruchdaten.situation,
    SETZUNG.name: setzungsdaten.situation,
    PFAHL.name: pfahldaten.situation,
    BOESCHUNG.name: boeschungsdaten.zeichnung,
    ERDBEBEN.name: erdbebendaten.ansicht,
}

_ohne = {a.name for a in BAUTEILE} - set(ZEICHENDATEN)
if _ohne:
    raise RuntimeError(f"zeichendaten.py: fuer {', '.join(sorted(_ohne))} steht nicht, was "
                       f"gezeichnet wird.")


def zeichendaten(aufbau: Aufbau, loesung: Loesung) -> Dict[str, Any]:
    """Je Bauteil, nach Kennung, seine Zeichendaten."""
    return {kennung: ZEICHENDATEN[teil.art.name](aufbau, kennung, loesung)
            for kennung, teil in aufbau.teile.items()}
