"""
opencivil/verbindungen/frei/raum.py -- Rechnen im Raum: Punkte, Achsen eines Teils, Kräfte.

VERANTWORTUNG:
Vektoren, die eigenen Achsen eines Teils (:class:`Achsen`), Kraft und Moment um
einen Punkt (:class:`Kraft`) und wie sich beide elastisch auf Nähte oder
Schrauben verteilen (:class:`Verteilung`).

ACHSEN:
Im Knoten x nach rechts, y vom Betrachter weg, z nach oben. Ein Teil ohne Neigung
und Drehung liegt längs x, sein Steg oder Blech steht in der Ansicht. ``neigung``
hebt sein Ende, ``drehung`` schwenkt es um die Lotrechte, ``rolle`` dreht es um
seine eigene Achse.

EINHEITEN:
SI-Basis, Winkel in Grad.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import NamedTuple, Optional, Sequence, Tuple

from opencivil.core.einheiten import groesstes

Vektor = Tuple[float, float, float]
NULL: Vektor = (0.0, 0.0, 0.0)

#: Ein Tausendstel Millimeter: darunter liegen zwei Punkte am selben Ort.
GLEICH = 1e-6


def plus(*alle: Vektor) -> Vektor:
    return (sum(v[0] for v in alle), sum(v[1] for v in alle), sum(v[2] for v in alle))


def mal(s: float, v: Vektor) -> Vektor:
    return (s * v[0], s * v[1], s * v[2])


def minus(a: Vektor, b: Vektor) -> Vektor:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def punkt(a: Vektor, b: Vektor) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def kreuz(a: Vektor, b: Vektor) -> Vektor:
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def betrag(v: Vektor) -> float:
    return math.sqrt(punkt(v, v))


def _kreis(grad: float) -> Tuple[float, float]:
    """Kosinus und Sinus, bei 90° genau null: sonst läge ein Blech einen Hauch schief."""
    return round(math.cos(math.radians(grad)), 14), round(math.sin(math.radians(grad)), 14)


@dataclass(frozen=True)
class Achsen:
    """Wo ein Teil anfängt und wohin seine Achsen zeigen."""

    ursprung: Vektor
    e: Tuple[Vektor, Vektor, Vektor]
    """Längs des Teils, quer zu seinem Steg oder Blech, und in der Höhe seines Querschnitts."""

    @classmethod
    def aus(cls, ursprung: Vektor, neigung: float, drehung: float, rolle: float) -> "Achsen":
        (ca, sa), (cb, sb), (cr, sr) = _kreis(neigung), _kreis(drehung), _kreis(rolle)
        x: Vektor = (ca * cb, ca * sb, sa)
        y: Vektor = (-sb, cb, 0.0)
        z = kreuz(x, y)
        return cls(ursprung, (x, plus(mal(cr, y), mal(sr, z)), plus(mal(-sr, y), mal(cr, z))))

    def richtung(self, v: Vektor) -> Vektor:
        """Ein Vektor in den Achsen des Teils, in denen des Knotens."""
        return plus(*(mal(a, e) for a, e in zip(v, self.e)))

    def zerlegt(self, v: Vektor) -> Vektor:
        """Und zurück."""
        return (punkt(v, self.e[0]), punkt(v, self.e[1]), punkt(v, self.e[2]))

    def ort(self, p: Vektor) -> Vektor:
        """Ein Punkt des Teils im Knoten."""
        return plus(self.ursprung, self.richtung(p))

    def lokal(self, p: Vektor) -> Vektor:
        """Ein Punkt des Knotens im Teil."""
        return self.zerlegt(minus(p, self.ursprung))


@dataclass(frozen=True)
class Kraft:
    """Kraft ``F`` und Moment ``M`` um den Ursprung des Knotens."""

    F: Vektor = NULL
    M: Vektor = NULL

    @classmethod
    def am(cls, ort: Vektor, F: Vektor, M: Vektor = NULL) -> "Kraft":
        """Was an einem Ort angreift."""
        return cls(F, plus(M, kreuz(ort, F)))

    def um(self, ort: Vektor) -> Vektor:
        """Das Moment um einen anderen Ort."""
        return minus(self.M, kreuz(ort, self.F))

    def __add__(self, andere: "Kraft") -> "Kraft":
        return Kraft(plus(self.F, andere.F), plus(self.M, andere.M))

    def __neg__(self) -> "Kraft":
        return Kraft(mal(-1.0, self.F), mal(-1.0, self.M))


class Strecke(NamedTuple):
    """Ein gerades Stück Naht, oder eine Schraube: dann fallen ihre Enden zusammen."""

    von: Vektor
    bis: Vektor

    @property
    def laenge(self) -> float:
        return betrag(minus(self.bis, self.von))


Tensor = Tuple[Vektor, Vektor, Vektor]


@dataclass(frozen=True)
class Verteilung:
    """
    Kraft und Moment elastisch auf Nähte oder Schrauben verteilt: jedes Stück gibt in
    alle Richtungen gleich nach, die Teile dazwischen gar nicht. Eine Naht zählt mit
    ihrer Länge, eine Schraube mit eins.
    """

    strecken: Tuple[Strecke, ...]
    punkte: bool = False

    def _gewicht(self, s: Strecke) -> float:
        return 1.0 if self.punkte else s.laenge

    @property
    def groesse(self) -> float:
        """Die ganze Länge der Nähte, oder wie viele Schrauben es sind."""
        return sum(map(self._gewicht, self.strecken))

    @property
    def mitte(self) -> Vektor:
        return mal(1.0 / self.groesse, plus(*(mal(self._gewicht(s) / 2.0, plus(s.von, s.bis))
                                              for s in self.strecken)))

    def traegheit(self) -> Tensor:
        """``∫ (r² · 1 − r rᵀ) ds`` um die Mitte."""
        m = self.mitte
        summe = [[0.0] * 3 for _ in range(3)]
        for s in self.strecken:
            p, q, g = minus(s.von, m), minus(s.bis, m), self._gewicht(s)
            for i in range(3):
                for j in range(3):
                    summe[i][j] += g / 3.0 * (p[i] * p[j] + q[i] * q[j] + (p[i] * q[j] + q[i] * p[j]) / 2.0)
        spur = summe[0][0] + summe[1][1] + summe[2][2]
        zeilen = [tuple((spur if i == j else 0.0) - summe[i][j] for j in range(3)) for i in range(3)]
        return (zeilen[0], zeilen[1], zeilen[2])  # type: ignore[return-value]

    @property
    def achse(self) -> Optional[Vektor]:
        """Die Gerade, auf der alles liegt: um sie trägt nichts ein Moment -- ``None``, wo keine ist."""
        m = self.mitte
        weg = groesstes((minus(p, m) for s in self.strecken for p in s), betrag)
        if betrag(weg) < GLEICH:
            return None
        u = mal(1.0 / betrag(weg), weg)
        gerade = all(betrag(kreuz(u, minus(p, m))) < GLEICH for s in self.strecken for p in s)
        return u if gerade else None

    def drehung(self, M: Vektor) -> Optional[Vektor]:
        """``J⁻¹ · M`` -- ``None``, wo nichts das Moment aufnimmt: eine einzelne Schraube, oder um die eigene Achse."""
        klein = 1e-6
        if betrag(M) <= klein:
            return NULL
        J, u = self.traegheit(), self.achse
        spur = J[0][0] + J[1][1] + J[2][2]
        if spur < GLEICH ** 2:
            return None
        if u is not None:
            if abs(punkt(M, u)) > klein:
                return None
            J = tuple(plus(z, mal(spur * u[i], u)) for i, z in enumerate(J))  # type: ignore[assignment]
        neben = (kreuz(J[1], J[2]), kreuz(J[2], J[0]), kreuz(J[0], J[1]))
        det = punkt(J[0], neben[0])
        return mal(1.0 / det, plus(*(mal(M[i], neben[i]) for i in range(3))))

    def anteile(self, F: Vektor, M: Vektor) -> Optional[Tuple[Tuple[Vektor, Vektor], ...]]:
        """Je Ende jeder Strecke ihr Ort und was dort wirkt, je Länge oder je Schraube -- ``M`` um die Mitte."""
        phi, m = self.drehung(M), self.mitte
        if phi is None:
            return None
        gleich = mal(1.0 / self.groesse, F)
        return tuple((p, plus(gleich, kreuz(phi, minus(p, m)))) for s in self.strecken
                     for p in ((s.von,) if self.punkte else s))
