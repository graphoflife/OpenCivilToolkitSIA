"""
opencivil/web/boeschungsdaten.py -- was die Oberflaeche von einer Boeschung zeichnet.

VERANTWORTUNG:
Aus dem Befund einer Boeschung die Daten ihrer Zeichnung (:func:`uebersicht`):
ihre Meldungen, ob sie rechnet, die Flaechen ihrer Schichten -- wie weit
eine Schicht hinunter reicht, weiss der Kern
(:meth:`~opencivil.boeschung.modell.Boeschung.flaechen`); die Seite fuellt
sie nur -- und je Gleitkreis sein Gleitkoerper als Bogen mit den Grenzen
seiner Lamellen, F und der Erfuellungsgrad. Dazu der Teil des Katalogs, den
nur die Boeschung braucht (:func:`katalog`). Die Linien und Mittelpunkte
zeichnet die Oberflaeche nach dem Projekt.

EINHEITEN:
In m, wie im Zeichenfenster.
"""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional

from opencivil.boeschung.lamellen import bogen
from opencivil.boeschung.modell import WERTE, Boeschung
from opencivil.boeschung.verfahren import Kreisverfahren
from opencivil.boeschung.werk import Boeschungsbefund, Kreisergebnis
from opencivil.core.rechenwerk import Loesung
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt import Aufbau
from opencivil.projekt.boeschung import VORSILBEN

#: Wie weit das Bild die unterste Schicht unter den tiefsten Punkt der Zeichnung
#: füllt: ein Viertel ihrer Höhe, mindestens 2 m -- nur fürs Auge.
UNTEN_ANTEIL = 0.25
UNTEN_MINDESTENS = 2.0

#: Aus wie vielen Strecken das Bild einen Bogen zeichnet.
BOGENSTUECKE = 48


def zeichnung(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """Was die Zeichnung einer Böschung unter ihre Linien legt -- auch wenn sie nicht rechnet."""
    return uebersicht(loesung.befunde.get(aufbau.boeschungen[kennung].rechnung.id))


def uebersicht(befund: Optional[Boeschungsbefund]) -> Dict[str, Any]:
    """
    ``bereit``: ob die Böschung rechnet; ``meldungen`` je ``{text, elemente,
    fehler, unfertig}``, auch die der Kreise; ``flaechen`` je ``{schicht,
    ecken}`` mit den Ecken in m, gefüllt bis ``unten`` -- leer, solange sich
    die Linien nicht lesen lassen; ``kreise`` je Gleitkreis mit Gleitkörper
    (:func:`_kreis`). Ohne Befund ist alles leer.
    """
    if befund is None or not befund.gezeichnet:
        return {"bereit": False, "unten": None, "flaechen": [], "kreise": [],
                "meldungen": [m.als_dict() for m in befund.meldungen] if befund else []}
    unten = _unten(befund.boeschung)
    return {
        "bereit": befund.bereit,
        "meldungen": [m.als_dict() for m in befund.meldungen + befund.zu_kreisen],
        "unten": unten,
        "flaechen": [{"schicht": f.schicht, "ecken": [list(p) for p in f.ecken]}
                     for f in befund.boeschung.flaechen(unten)],
        "kreise": [_kreis(befund, k) for k in befund.kreise if k.koerper is not None],
    }


def _kreis(befund: Boeschungsbefund, k: Kreisergebnis) -> Dict[str, Any]:
    """
    Ein Gleitkreis mit Gleitkörper: ``name``; ``bogen``, die Gleitfläche als
    Linienzug von ihrem linken Ende zum rechten, in m; ``lamellen``, die
    Grenzen zwischen ihnen je ``[x, y unten, y oben]``; ``F`` nach dem
    Verfahren mit Bemessungswerten -- None, wo nichts treibt --,
    ``grad`` = F / γ_R und ob er ``erfuellt`` ist.
    """
    koerper, s = k.koerper, k.bemessung
    (xm, ym), r, b = k.kreis.mitte, k.kreis.r, befund.boeschung

    def winkel(x: float) -> float:
        # Beide Enden liegen auf dem unteren Halbkreis: der Winkel aus x allein.
        return -math.acos(max(-1.0, min(1.0, (x - xm) / r)))

    von, bis = winkel(koerper.ein[0]), winkel(koerper.aus[0])
    punkte = [[xm + r * math.cos(t), ym + r * math.sin(t)]
              for t in (von + (bis - von) * i / BOGENSTUECKE for i in range(BOGENSTUECKE + 1))]
    grenzen: List[List[float]] = []
    for l in koerper.lamellen[1:]:
        x = l.x - l.b / 2.0
        grenzen.append([x, bogen(k.kreis, x), b.gelaende(x)])
    endlich = not math.isinf(s.F)
    grad = s.F / befund.gamma_R if endlich else None
    return {"name": k.kreis.name, "bogen": punkte, "lamellen": grenzen,
            "F": s.F if endlich else None, "grad": grad,
            "erfuellt": grad is None or grad >= 1.0}


def _unten(b: Boeschung) -> float:
    """Bis wohin das Bild die unterste Schicht füllt, in m -- siehe :data:`UNTEN_ANTEIL`."""
    ys = [y for s in b.schichten for _, y in s.linie.punkte]
    ys += [y for w in b.grundwasser for _, y in w.punkte]
    return min(ys) - max(UNTEN_MINDESTENS, UNTEN_ANTEIL * (max(ys) - min(ys)))


def katalog() -> Dict[str, Any]:
    """
    Womit die Kennungen der Teile beginnen, je Liste, welche Werte ein Boden
    je Verhalten liest -- die Felder einer Schicht in der Seitenleiste -- und
    welche Verfahren es für einen Kreis gibt.
    """
    return {"vorsilben": dict(VORSILBEN),
            "boden": {v.value: list(WERTE[v]) for v in Verhalten},
            "verfahren": [{"wert": v.value, "beschriftung": v.beschriftung, "titel": v.erklaerung}
                          for v in Kreisverfahren]}
