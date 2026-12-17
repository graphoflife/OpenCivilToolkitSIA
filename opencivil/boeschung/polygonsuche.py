"""
opencivil/boeschung/polygonsuche.py -- vom gefundenen Kreis zu einem ungünstigeren Gleitpolygon.

VERANTWORTUNG:
Vom Gleitkörper des Kreises aus, den ein Suchraster fand, ein Gleitpolygon,
das nach Janbu ungünstiger ist (:func:`polygon_suchen`): in geschichtetem
Boden lässt SIA 267:2013, 14.4.3.4 Kreise allein nicht gelten (Plan vom
2026-11-27).

DER START -- nach Vorgabe, nicht nachgeschlagen:
Ein Polygonzug durch die Enden des Kreises im Gelände und sechs Punkte auf
seinem Bogen dazwischen, gleich weit auseinander (:data:`ECKEN`).

DIE SUCHE -- nach Vorgabe, nicht nachgeschlagen:
Der Simplex der Kreissuche (:func:`~opencivil.boeschung.suche.kleinstes`)
verschiebt beide Enden längs des Geländes und die Punkte dazwischen
lotrecht; diese bleiben gleich weit auseinander. Er beginnt je um ein
Zehntel der Länge des Gleitkörpers neben dem Start, die Punkte um ein
Zwanzigstel, und rechnet höchstens :data:`HOECHSTENS` Polygonzüge. Einer
zählt wie ein Kreis -- mit einem Gleitkörper, mindestens t_min tief, nicht
zur Hälfte oder mehr in einem ausgeschlossenen -- und nur, wo er nach
unten gewölbt bleibt wie der Kreis: seine Neigung nimmt von links nach
rechts nie ab. Ein Knick nach oben gäbe einen Körper, der sich nicht als
Ganzes bewegen kann.

EINHEITEN:
Orte in m.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Optional, Sequence

from opencivil.boeschung.lamellen import Gleitkoerper
from opencivil.boeschung.modell import TOLERANZ, Boeschung, Linie
from opencivil.boeschung.rechner import Rechner
from opencivil.boeschung.suche import Bewertung, kleinstes
from opencivil.boeschung.verfahren import Lamellenverfahren
from opencivil.core.sprache import T

#: Wie viele Punkte das Gleitpolygon zwischen seinen Enden hat -- siehe Dateikopf.
ECKEN = 6

#: Wie viele Polygonzüge die Suche höchstens rechnet: im Hang des Prüfprojekts
#: hielte sie nach 1935 von selbst an, F nur 0.01 % tiefer.
HOECHSTENS = 1500


@dataclass
class Polygonsuche:
    """Was die Polygonsuche fand: von welchem Polygonzug sie ausging und wohin sie kam."""

    start: Linie
    """Der Polygonzug durch den Kreis -- siehe Dateikopf."""

    F_start: Optional[float]
    """F des Starts nach Janbu -- ∞, wo nichts treibt; None, wo er nicht zählt."""

    grund_start: str
    """Warum der Start nicht zählt, als Satzteil -- leer, wo er zählt."""

    gefunden: Linie
    F: float
    gerechnet: int
    """Wie viele Polygonzüge sie rechnete, den Start mitgezählt."""

    zaehlt: bool
    """Ob der gefundene zählt -- keiner tut es nur, wo schon der Start nicht zählt und kein anderer."""

    @property
    def angehalten(self) -> bool:
        """Ob sie bei :data:`HOECHSTENS` anhielt, ehe der Simplex sich zusammenzog."""
        return self.gerechnet >= HOECHSTENS


def polygon_suchen(rechner: Rechner, koerper: Gleitkoerper, name: str, t_min: float,
                   aussen: Sequence[Gleitkoerper]) -> Polygonsuche:
    """
    Vom Gleitkörper ``koerper`` eines Kreises aus das ungünstigste
    Gleitpolygon nach Janbu, gerechnet wie jeder Gleitkörper des
    ``rechner`` -- siehe Dateikopf. ``name`` gibt dem Polygonzug den Namen,
    ``aussen`` sind die Gleitkörper der ausgeschlossenen Kreise.
    """
    b = rechner.b
    (xa, _), (xb, _) = koerper.ein, koerper.aus
    start = (xa, xb, *(koerper.unten(x) for x in _innen(xa, xb)))
    bewerten = Bewertung(rechner, Lamellenverfahren.JANBU, t_min, aussen)

    def F(p: Sequence[float]) -> Optional[float]:
        zug = _zug(b, name, p)
        return bewerten(zug) if zug is not None and _gewoelbt(zug) else None

    wert = F(start)
    grund = "" if wert is not None else _grund(bewerten)
    laenge = xb - xa
    schritte = [laenge / 10.0] * 2 + [laenge / 20.0] * ECKEN
    punkt, F_min, gerechnet = kleinstes(F, start, math.inf if wert is None else wert, schritte,
                                        hoechstens=HOECHSTENS)
    # Ob er zählt, sagt F nicht: auch einer, den nichts treibt, hat F = ∞.
    return Polygonsuche(_zug(b, name, start), wert, grund, _zug(b, name, punkt), F_min, gerechnet,
                        zaehlt=F(punkt) is not None)


def _grund(bewerten: Bewertung) -> str:
    """Warum der Start nicht zählt, als Satzteil -- die Bewertung zählt jeden Grund."""
    if bewerten.zu_flach:
        return T("denn er reicht nicht t_min = {t_min:.2f} m tief", t_min=bewerten.t_min)
    if bewerten.ausgeschlossen:
        return T("denn er liegt in einem ausgeschlossenen Gleitkörper")
    return T("denn er schneidet keinen Gleitkörper aus")


def _innen(xa: float, xb: float) -> List[float]:
    """Wo die Punkte zwischen den Enden liegen: gleich weit auseinander, in m."""
    return [xa + (xb - xa) * i / (ECKEN + 1) for i in range(1, ECKEN + 1)]


def _zug(b: Boeschung, name: str, p: Sequence[float]) -> Optional[Linie]:
    """
    Der Polygonzug zu den Zahlen ``p`` der Suche: x seiner Enden, die auf dem
    Gelände liegen, und y der Punkte dazwischen -- None, wo ein Ende neben
    dem Schnitt liegt oder das rechte nicht rechts vom linken.
    """
    xa, xb, *ys = p
    if xb - xa <= TOLERANZ:
        return None
    ya, yb = b.gelaende(xa, rechts=True), b.gelaende(xb)
    if ya is None or yb is None:
        return None
    return Linie(name, ((xa, ya), *zip(_innen(xa, xb), ys), (xb, yb)))


def _gewoelbt(zug: Linie) -> bool:
    """Ob der Zug nach unten gewölbt ist: seine Neigung nimmt von links nach rechts nie ab."""
    p = zug.punkte
    steigungen = [(q[1] - a[1]) / (q[0] - a[0]) for a, q in zip(p, p[1:])]
    return all(k2 >= k1 - 1e-9 for k1, k2 in zip(steigungen, steigungen[1:]))
