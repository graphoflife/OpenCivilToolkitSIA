"""
opencivil/web/boeschungsdaten.py -- was die Oberflaeche von einer Boeschung zeichnet.

VERANTWORTUNG:
Aus dem Befund einer Boeschung die Daten ihrer Zeichnung (:func:`uebersicht`):
ihre Meldungen, ob sie rechnet, und die Flaechen ihrer Schichten -- wie weit
eine Schicht hinunter reicht, weiss der Kern
(:meth:`~opencivil.boeschung.modell.Boeschung.flaechen`); die Seite fuellt
sie nur. Dazu der Teil des Katalogs, den nur die Boeschung braucht
(:func:`katalog`). Die Linien zeichnet die Oberflaeche nach dem Projekt.

EINHEITEN:
In m, wie im Zeichenfenster.
"""

from __future__ import annotations

from typing import Any, Dict, Optional

from opencivil.boeschung.modell import WERTE, Boeschung
from opencivil.boeschung.werk import Boeschungsbefund
from opencivil.core.rechenwerk import Loesung
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt import Aufbau
from opencivil.projekt.boeschung import VORSILBEN

#: Wie weit das Bild die unterste Schicht unter den tiefsten Punkt der Zeichnung
#: füllt: ein Viertel ihrer Höhe, mindestens 2 m -- nur fürs Auge.
UNTEN_ANTEIL = 0.25
UNTEN_MINDESTENS = 2.0


def zeichnung(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """Was die Zeichnung einer Böschung unter ihre Linien legt -- auch wenn sie nicht rechnet."""
    return uebersicht(loesung.befunde.get(aufbau.boeschungen[kennung].rechnung.id))


def uebersicht(befund: Optional[Boeschungsbefund]) -> Dict[str, Any]:
    """
    ``bereit``: ob die Böschung rechnet; ``meldungen`` je ``{text, elemente,
    fehler, unfertig}``; ``flaechen`` je ``{schicht, ecken}`` mit den Ecken
    in m, gefüllt bis ``unten`` -- leer, solange sich die Linien nicht lesen
    lassen. Ohne Befund ist alles leer.
    """
    if befund is None or not befund.gezeichnet:
        return {"bereit": False, "unten": None, "flaechen": [],
                "meldungen": [m.als_dict() for m in befund.meldungen] if befund else []}
    unten = _unten(befund.boeschung)
    return {
        "bereit": befund.bereit,
        "meldungen": [m.als_dict() for m in befund.meldungen],
        "unten": unten,
        "flaechen": [{"schicht": f.schicht, "ecken": [list(p) for p in f.ecken]}
                     for f in befund.boeschung.flaechen(unten)],
    }


def _unten(b: Boeschung) -> float:
    """Bis wohin das Bild die unterste Schicht füllt, in m -- siehe :data:`UNTEN_ANTEIL`."""
    ys = [y for s in b.schichten for _, y in s.linie.punkte]
    ys += [y for w in b.grundwasser for _, y in w.punkte]
    return min(ys) - max(UNTEN_MINDESTENS, UNTEN_ANTEIL * (max(ys) - min(ys)))


def katalog() -> Dict[str, Any]:
    """
    Womit die Kennungen der Teile beginnen, je Liste, und welche Werte ein
    Boden je Verhalten liest -- die Felder einer Schicht in der Seitenleiste.
    """
    return {"vorsilben": dict(VORSILBEN),
            "boden": {v.value: list(WERTE[v]) for v in Verhalten}}
