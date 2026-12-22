"""
opencivil/querschnitt/wanddicke.py -- wie dick die duennste Wand eines Querschnitts ist.

VERANTWORTUNG:
Die kleinste Dicke des Betons in seinem gezogenen Teil -- der Steg eines
Plattenbalkens, die Platte eines Hohlkastens (:class:`Waende`). Gebraucht
fuer die rissaktive Dicke: massgebend ist die kleinste Abmessung des
Zuggurts (SIA 262:2025, 4.4.1.3).

WO ES KEINE WAND GIBT:
Ein voller Querschnitt ohne einspringende Ecke -- Rechteck, Trapez, Kreis --
hat keine Waende, und :func:`waende` gibt ``None``: seine Dicke ist seine
Hoehe oder Breite. Kerben unter :data:`KERBE` der Flaeche zaehlen nicht.

WIE GEMESSEN WIRD:
Jede Randkante wird geteilt, wo ihr eine Ecke gegenueberliegt, und aus der
Mitte jedes Stuecks geht es senkrecht durch den Beton bis zum naechsten Rand.
So trifft es auch die Platte neben dem Steg. Unter Biegung zaehlen die
Stuecke, die nicht ganz gedrueckt sind. Der Rand ist der des Bauteils
(:func:`~opencivil.querschnitt.randzone.randkanten`): wo zwei Betone
aneinandergrenzen, geht es weiter.

EINHEITEN:
Die der Punkte, wie in :mod:`opencivil.querschnitt.geometrie`.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from functools import lru_cache
from typing import Callable, Iterator, List, Optional, Sequence, Tuple

from opencivil.querschnitt.geometrie import (
    TOLERANZ, Punkt, flaeche, innerstes, konvexe_huelle,
)
from opencivil.querschnitt.randzone import Kante, randkanten

#: Um so viel darf der Beton kleiner sein als seine konvexe Huelle und gilt noch als voll.
KERBE = 0.01

#: Was naeher liegt, gilt als am selben Ort.
NAHE = 1e3 * TOLERANZ

Spannung = Callable[[Punkt], float]
"""Eine Spannung ueber den Querschnitt, linear, Zug positiv."""


@dataclass(frozen=True)
class Waende:
    """Ein Querschnitt mit Waenden: sein Rand in Stuecken, je mit der Dicke des Betons dahinter."""

    stuecke: Tuple[Tuple[Kante, float], ...]

    def duennste(self, spannung: Optional[Spannung] = None) -> float:
        """Die kleinste Dicke -- mit ``spannung`` nur die im gezogenen Teil."""
        return min((dicke for kante, dicke in self.stuecke
                    if spannung is None or any(spannung(p) > 0.0 for p in kante)),
                   default=math.inf)


@lru_cache(maxsize=64)
def waende(polygone: Tuple[Tuple[Punkt, ...], ...], eltern: Tuple[Optional[int], ...],
           traegt: Tuple[bool, ...]) -> Optional[Waende]:
    """
    Die Waende eines Querschnitts aus Polygonen, wie
    :func:`~opencivil.querschnitt.randzone.flaechen_am_rand` sie nimmt --
    ``None``, wenn er voll ist.
    """
    beton = sum(_eigene_flaeche(i, polygone, eltern) for i, t in enumerate(traegt) if t)
    huelle = konvexe_huelle([p for poly, t in zip(polygone, traegt) if t for p in poly])
    if beton >= (1.0 - KERBE) * abs(flaeche(huelle)):
        return None
    rand = randkanten(polygone, eltern, traegt)
    ecken = [p for kante in rand for p in kante]
    stuecke = []
    for kante in rand:
        for a, b in _geteilt(kante, ecken):
            m = ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0)
            laenge = math.dist(a, b)
            r = (-(b[1] - a[1]) / laenge, (b[0] - a[0]) / laenge)
            # Knapp neben der Kante: auf welcher Seite steht Beton?
            i = innerstes((m[0] + NAHE * r[0], m[1] + NAHE * r[1]), polygone)
            if i is None or not traegt[i]:
                r = (-r[0], -r[1])
            weiten = [t for t in (_treffer(m, r, c, d) for c, d in rand) if t is not None]
            if weiten:
                stuecke.append(((a, b), min(weiten)))
    return Waende(tuple(stuecke))


def _eigene_flaeche(i: int, polygone: Sequence[Sequence[Punkt]],
                    eltern: Sequence[Optional[int]]) -> float:
    """Die Flaeche eines Polygons ohne die, die in ihm liegen."""
    return abs(flaeche(polygone[i])) - sum(abs(flaeche(polygone[c]))
                                           for c, e in enumerate(eltern) if e == i)


def _geteilt(kante: Kante, ecken: Sequence[Punkt]) -> Iterator[Kante]:
    """Die Stuecke einer Kante zwischen den Stellen, denen eine Ecke gegenueberliegt."""
    (ay, az), (by, bz) = kante
    ry, rz = by - ay, bz - az
    l2 = ry * ry + rz * rz
    if l2 <= NAHE * NAHE:
        return
    stellen: List[float] = [0.0]
    for t in sorted([*(((y - ay) * ry + (z - az) * rz) / l2 for y, z in ecken), 1.0]):
        if t <= 1.0 and (t - stellen[-1]) * math.sqrt(l2) > 10.0 * NAHE:
            stellen.append(t)
    punkte = [(ay + t * ry, az + t * rz) for t in stellen]
    yield from zip(punkte, punkte[1:])


def _treffer(p: Punkt, r: Punkt, a: Punkt, b: Punkt) -> Optional[float]:
    """Der Weg von ``p`` in Richtung ``r`` bis zur Kante a–b -- nichts, wenn er sie verfehlt."""
    ey, ez = b[0] - a[0], b[1] - a[1]
    nenner = r[0] * ez - r[1] * ey
    if abs(nenner) <= 1e-12 * math.hypot(ey, ez):
        return None
    wy, wz = a[0] - p[0], a[1] - p[1]
    t = (wy * ez - wz * ey) / nenner
    u = (wy * r[1] - wz * r[0]) / nenner
    return t if t > NAHE and -1e-9 <= u <= 1.0 + 1e-9 else None
