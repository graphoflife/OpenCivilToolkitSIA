"""
opencivil/verbindungen/raumbild.py -- woraus die drehbare Ansicht einer Verbindung besteht.

VERANTWORTUNG:
Wie :mod:`opencivil.verbindungen.zeichnung` für die ebenen Bilder die Wörter
für das räumliche: Prismen und runde oder eckige Stifte, je mit ihrer Rolle.
Die Oberfläche zeichnet und dreht sie und kennt keine Art. Löcher haben die
Körper keine: eine Schraube steckt im Blech, und das sieht gleich aus.

EINHEITEN UND ACHSEN:
mm; x wie in der Ansicht nach rechts, z nach oben, y vom Betrachter der
Ansicht weg. Ein waagrechter Schnitt der ebenen Bilder zeigt darum x und y.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any, Dict, List, Sequence, Tuple

from opencivil.verbindungen.zeichnung import Punkt, Rolle

Ort = Tuple[float, float, float]
Spanne = Tuple[float, float]

#: Kopf und Mutter einer Schraube, als Teile ihres Durchmessers: Breite und Dicke, nur fürs Bild.
KOPF, KOPFDICKE = 1.6, 0.7

#: Ein Sechskant, über seine Ecken statt über seine Flächen gemessen.
UEBER_ECK = 2.0 / math.sqrt(3.0)


def rechteck(a: Spanne, b: Spanne) -> List[Punkt]:
    return [(a[0], b[0]), (a[1], b[0]), (a[1], b[1]), (a[0], b[1])]


def zwischen(umriss: Sequence[Punkt], unten: float, oben: float) -> List[Punkt]:
    """Der Teil eines Umrisses, dessen zweite Koordinate zwischen ``unten`` und ``oben`` liegt."""
    teil = list(umriss)
    for grenze, seite in ((unten, 1.0), (oben, -1.0)):
        heraus: List[Punkt] = []
        for (x0, z0), (x1, z1) in zip(teil, teil[1:] + teil[:1]):
            d0, d1 = seite * (z0 - grenze), seite * (z1 - grenze)
            if d0 >= 0.0:
                heraus.append((x0, z0))
            if d0 * d1 < 0.0:
                heraus.append((x0 + (x1 - x0) * d0 / (d0 - d1), grenze))
        teil = heraus
    return teil


@dataclass
class Raumbild:
    """Die Körper einer Verbindung."""

    koerper: List[Dict[str, Any]] = field(default_factory=list)

    def prisma(self, rolle: Rolle, grund: Sequence[Ort], weg: Ort) -> None:
        """Eine Fläche, wo immer sie im Raum liegt, und wohin sie sich streckt."""
        self.koerper.append({"rolle": rolle.value, "grund": [list(p) for p in grund], "weg": list(weg)})

    def quer(self, rolle: Rolle, xz: Sequence[Punkt], y: Spanne) -> None:
        """Eine Fläche der Ansicht, quer durch das Bild."""
        self.prisma(rolle, [(x, y[0], z) for x, z in xz], (0.0, y[1] - y[0], 0.0))

    def laengs(self, rolle: Rolle, yz: Sequence[Punkt], x: Spanne) -> None:
        """Ein Querschnitt, längs x."""
        self.prisma(rolle, [(x[0], y, z) for y, z in yz], (x[1] - x[0], 0.0, 0.0))

    def hoch(self, rolle: Rolle, xy: Sequence[Punkt], z: Spanne) -> None:
        """Ein Grundriss, in die Höhe."""
        self.prisma(rolle, [(x, y, z[0]) for x, y in xy], (0.0, 0.0, z[1] - z[0]))

    def quader(self, rolle: Rolle, x: Spanne, y: Spanne, z: Spanne) -> None:
        self.hoch(rolle, rechteck(x, y), z)

    def stift(self, von: Ort, bis: Ort, d: float, ecken: int = 0) -> None:
        """Ein runder Stab -- mit ``ecken`` ein Vieleck, ``d`` über Eck."""
        self.koerper.append({"rolle": Rolle.SCHRAUBE.value, "von": list(von), "bis": list(bis),
                             "r": d / 2.0, "ecken": ecken})

    def schraube(self, von: Ort, bis: Ort, d: float) -> None:
        """Eine Schraube, die von ``von`` bis ``bis`` klemmt, aussen Kopf und Mutter."""
        lang = math.dist(von, bis)
        n = [(b - a) / lang * KOPFDICKE * d for a, b in zip(von, bis)]
        vor: Ort = (von[0] - n[0], von[1] - n[1], von[2] - n[2])
        nach: Ort = (bis[0] + n[0], bis[1] + n[1], bis[2] + n[2])
        self.stift(von, bis, d)
        self.stift(vor, von, KOPF * d * UEBER_ECK, 6)
        self.stift(bis, nach, KOPF * d * UEBER_ECK, 6)

    def nagel(self, spitze: Ort, kopf: Ort, d: float) -> None:
        """Ein Nagel mit seinem Kopf aussen auf dem, was er hält."""
        lang = math.dist(spitze, kopf)
        aussen: Ort = (kopf[0] + (kopf[0] - spitze[0]) / lang * d / 2.0,
                       kopf[1] + (kopf[1] - spitze[1]) / lang * d / 2.0,
                       kopf[2] + (kopf[2] - spitze[2]) / lang * d / 2.0)
        self.stift(spitze, kopf, d)
        self.stift(kopf, aussen, 2.0 * d)

    def naht(self, ecke: Ort, laengs: Ort, erster: Ort, zweiter: Ort) -> None:
        """Eine Kehlnaht: von ``ecke`` aus ihre zwei Schenkel, und wohin sie läuft."""
        self.prisma(Rolle.NAHT, [ecke, (ecke[0] + erster[0], ecke[1] + erster[1], ecke[2] + erster[2]),
                                  (ecke[0] + zweiter[0], ecke[1] + zweiter[1], ecke[2] + zweiter[2])], laengs)

    def als_liste(self) -> List[Dict[str, Any]]:
        """Für die Oberfläche: auf einen Tausendstel Millimeter, mehr sieht niemand."""
        def rund(wert: Any) -> Any:
            if isinstance(wert, float):
                return round(wert, 3)
            return [rund(w) for w in wert] if isinstance(wert, list) else wert

        return [{k: rund(w) for k, w in teil.items()} for teil in self.koerper]

    def aufrecht(self) -> "Raumbild":
        """Dasselbe, gekippt: was längs x lag, steht."""
        def ort(p: Sequence[float]) -> List[float]:
            return [p[2], p[1], p[0]]

        return Raumbild([{k: [ort(p) for p in w] if k == "grund" else ort(w) if k in ("weg", "von", "bis") else w
                          for k, w in teil.items()} for teil in self.koerper])
