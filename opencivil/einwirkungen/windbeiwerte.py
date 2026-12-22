"""
opencivil/einwirkungen/windbeiwerte.py -- die Druck- und Kraftbeiwerte des Winds, SIA 261:2020, Anhang C.

VERANTWORTUNG:
Die Tabellen 31 bis 41 der geschlossenen Gebäude mit Flach-, Sattel- oder
Pultdach (:data:`TABELLEN`): je Tabelle die Form, an der gemessen ist
(h : b : d und die Neigungen), und je Windrichtung φ die Beiwerte. Und
welche einer Form am nächsten kommt (:func:`naechste`).

WIE GELESEN:
Jede Zahl am Seitenbild (S. 82 bis 87). Die Gegenprobe steht in
``tests/test_wind.py``: die Drücke der grossen Flächen, über das Gebäude der
Tabelle summiert, geben deren Kraftbeiwerte. Sie deckt eine Unstimmigkeit
auf: Tabelle 40 druckt bei φ = 90° für die Fläche A +0.55, ihr eigenes c_f1
= −0.18 verlangt −0.55 -- so steht es hier. Und Tabelle 40 und 41 drucken
bei φ = 0° für den Randstreifen o +1.0, wo alle anderen Sog zeigen: hier
gilt beides, ±1.0.

FLÄCHEN:
A ist die Wand links im Schnitt, B die rechts, C der Giebel hinten, D der
vorn; E und F die linke Hälfte des Dachs, hinten und vorn, G und H die
rechte. m und n sind Randstreifen des Dachs, o der einer Wand -- örtlich
höher beansprucht, nicht zu den grossen Flächen dazuzuzählen. φ = 0° trifft
A, φ = 90° trifft C.

NICHT DABEI:
Sheddächer, offene Hallen, Vordächer, Hochhäuser und die übrigen Tabellen.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import Dict, Tuple

#: Ein Beiwert oder ein Druck: sein grösster und sein kleinster Wert -- gleich, wo es nur einen gibt.
Paar = Tuple[float, float]

WAENDE = ("A", "B", "C", "D")
DACH = ("E", "F", "G", "H")
STREIFEN = ("m", "n", "o")
#: Wo die Undichtheit vorherrscht: nirgends -- gleichmässig verteilt --, oder in einer Wand.
UNDICHT = ("glm", *WAENDE)

#: So weit weicht eine Neigung ab, dass es zählt wie ein Verhältnis im Faktor e, in Grad.
#: Nach Vorgabe, nicht aus der Norm: sie sagt nicht, welche Tabelle die nächste ist.
NEIGUNGSMASS = 20.0

#: Links und rechts vertauscht, wie bei :meth:`Beiwerte.gespiegelt`.
_GEGENUEBER = {"A": "B", "B": "A", "E": "G", "G": "E", "F": "H", "H": "F"}


@dataclass(frozen=True)
class Beiwerte:
    """Eine Zeile einer Tabelle: alles für eine Windrichtung."""

    phi: float
    """Woher der Wind kommt, in Grad: 0 von links auf A, 90 von hinten auf C."""

    c_pe: Dict[str, Paar]
    """Aussendruck je Fläche A bis H und je Randstreifen."""

    c_pi: Dict[str, Paar]
    """Innendruck, je nachdem, wo die Undichtheit vorherrscht (:data:`UNDICHT`)."""

    c_f: Tuple[float, float, float]
    """Quer zum First nach rechts, längs nach vorn und lotrecht nach unten."""

    def gespiegelt(self) -> "Beiwerte":
        """Dasselbe Gebäude von der anderen Seite gesehen: links und rechts vertauscht."""
        def tauschen(je: Dict[str, Paar]) -> Dict[str, Paar]:
            return {k: je[_GEGENUEBER.get(k, k)] for k in je}
        return Beiwerte(180.0 - self.phi, tauschen(self.c_pe), tauschen(self.c_pi),
                        (-self.c_f[0], *self.c_f[1:]))


@dataclass(frozen=True)
class Tabelle:
    """Eine Tabelle des Anhangs C."""

    nummer: int
    h: Paar
    """Die Höhe zu d = 1 -- zwei Grenzen, wo die Tabelle für einen Bereich gilt."""

    b: float
    """Die Breite längs des Firsts zu d = 1."""

    neigung: Tuple[float, float]
    """Wie steil das Dach links steigt und rechts fällt, in Grad; links negativ, wo es fällt."""

    zeilen: Tuple[Beiwerte, ...]

    @property
    def gleichseitig(self) -> bool:
        return self.neigung[0] == self.neigung[1]

    def abstand(self, h: float, b: float, neigung: Tuple[float, float]) -> float:
        """Wie weit eine Form, je zu d = 1, von dieser weg ist -- null heisst gleich."""
        eigene = self.fuer(neigung).neigung
        tief, hoch = sorted(self.h)
        hoehe = math.log(h / min(max(h, tief), hoch))
        return math.hypot(hoehe, math.log(b / self.b),
                          *((x - y) / NEIGUNGSMASS for x, y in zip(neigung, eigene)))

    def fuer(self, neigung: Tuple[float, float]) -> "Tabelle":
        """
        Die Tabelle, wie sie zum Gebäude steht. Eine mit ungleichen Seiten
        gespiegelt, wo die steilere rechts liegt; einer mit gleichen fehlt
        der Wind von rechts, er ist der gespiegelte von links.
        """
        gespiegelt = tuple(z.gespiegelt() for z in reversed(self.zeilen))
        if self.gleichseitig:
            von_links = next(z for z in self.zeilen if z.phi == 0.0)
            return replace(self, zeilen=(*self.zeilen, von_links.gespiegelt()))
        if self.neigung[0] > 0.0 and neigung[1] > neigung[0] >= 0.0:
            return replace(self, neigung=self.neigung[::-1], zeilen=gespiegelt)
        return self


def _paar(text: str) -> Paar:
    """«-0.35», «±0.1» oder «0.15/-0.21»."""
    if text.startswith("±"):
        return float(text[1:]), -float(text[1:])
    oben, _, unten = text.partition("/")
    return float(oben), float(unten or oben)


def _lesen(nummer: int, h: Paar, b: float, neigung: Tuple[float, float], text: str) -> Tabelle:
    """Je Zeile φ, dann A bis H, m n o, c_pi gleichmässig und auf A bis D, c_f1 bis c_f3."""
    zeilen = []
    for zeile in text.strip().splitlines():
        phi, *rest = zeile.replace("|", " ").split()
        flaechen = (*WAENDE, *DACH, *STREIFEN)
        n = len(flaechen)
        zeilen.append(Beiwerte(
            float(phi), dict(zip(flaechen, map(_paar, rest[:n]), strict=True)),
            dict(zip(UNDICHT, map(_paar, rest[n:-3]), strict=True)),
            tuple(map(float, rest[-3:]))))
    return Tabelle(nummer, h, b, neigung, tuple(zeilen))


#: Die Tabellen 31 bis 41, je Zeile wie im Anhang C gedruckt.
TABELLEN: Dict[int, Tabelle] = {t.nummer: t for t in (
    _lesen(31, (0.05, 0.3), 1.0, (0.0, 0.0), """
      0 |  0.7 -0.25 -0.35 -0.35  -0.5  -0.5 -0.25 -0.25 |-0.85 -0.45  -0.8 |0.15/-0.21   0.7 -0.25 -0.35 -0.35 | 0.95     0 -0.38
     15 | 0.55 -0.25  -0.2 -0.35  -0.5 -0.55 -0.25  -0.3 |-0.85 -0.45  -1.0 |     ±0.15  0.55 -0.25  -0.2 -0.35 |  0.8  0.15  -0.4
     45 |  0.4  -0.4   0.4  -0.4 -0.45 -0.45 -0.45 -0.25 |-0.85 -0.85 -0.45 |      ±0.1   0.4  -0.4   0.4  -0.4 |  0.8   0.8  -0.4
     90 |-0.35 -0.35   0.7 -0.25  -0.5 -0.25  -0.5 -0.25 |-0.45 -0.85  0.45 |     ±0.15 -0.35 -0.35   0.7 -0.25 |    0  0.95 -0.38
    """),
    _lesen(32, (1.0, 1.0), 1.0, (0.0, 0.0), """
      0 | 0.75  -0.3 -0.75 -0.75 -1.05 -1.05 -0.45 -0.45 | -1.2  -1.2  -0.8 |     -0.35  0.75  -0.3  -0.8  -0.8 | 1.05     0 -0.75
     15 |  0.6 -0.35  -0.5 -0.55 -1.05  -0.8  -0.3  -0.4 | -1.2  -1.0  -0.9 |     -0.25   0.6 -0.35  -0.6 -0.35 | 0.95  0.05 -0.64
     45 | 0.35 -0.45  0.35 -0.45 -1.05  -0.6  -0.6 -0.25 | -1.5  -0.7 -0.65 |      ±0.1  0.35 -0.45  0.35 -0.45 |  0.8   0.8 -0.63
     90 |-0.75 -0.75  0.75  -0.3 -1.05 -0.45 -1.05 -0.45 | -1.8  -0.6  0.55 |     -0.35  -0.8  -0.8  0.75  -0.3 |    0  1.05 -0.75
    """),
    _lesen(33, (1.0, 1.0), 1.0, (10.0, 10.0), """
      0 | 0.75  -0.3 -0.75 -0.75 -1.05 -1.05  -0.4  -0.4 | -1.7  -1.7  -0.8 |      -0.3  0.75 -0.35 -0.75 -0.75 |  0.9     0 -0.73
     15 |  0.6  -0.4  -0.5 -0.55 -1.05  -0.9 -0.35  -0.4 | -1.7  -1.7 -0.85 |      -0.2  0.55  -0.4 -0.45 -0.55 | 0.86  0.05 -0.68
     45 |  0.4 -0.45   0.4 -0.45 -1.05  -0.6  -0.6 -0.35 | -1.9  -0.7 -0.65 |      ±0.1  0.45 -0.45  0.45 -0.45 | 0.74  0.85 -0.65
     90 |-0.75 -0.75  0.75  -0.3 -1.05  -0.4 -1.05  -0.4 | -1.7  -1.7 -0.55 |      -0.3 -0.75 -0.75  0.75 -0.35 |    0  1.05 -0.73
    """),
    _lesen(34, (2.5, 2.5), 1.0, (10.0, 10.0), """
      0 | 0.85  -0.5  -1.0  -1.0  -1.3  -1.3  -0.5  -0.5 |-1.55 -1.55  -1.2 |      -0.5  0.85  -0.5  -1.1  -1.1 | 1.27     0  -0.9
     15 |  0.6  -0.5  -0.7  -0.8 -1.05  -1.0 -0.45  -0.5 | -1.4  -1.5  -0.9 |      -0.4  0.65 -0.65 -0.75  -0.9 | 1.04   0.1 -0.75
     45 | 0.35  -0.6  0.35  -0.6  -1.5 -0.65 -0.75 -0.45 | -1.9  -1.1  -0.7 |     -0.15  0.35 -0.65  0.35 -0.65 |  0.9  0.95 -0.84
     90 | -1.0  -1.0  0.85  -0.5  -1.3  -0.7  -1.3  -0.7 |-1.55  -0.9  -1.2 |      -0.5  -1.1  -1.1  0.85  -0.5 |    0  1.35  -1.0
    """),
    _lesen(35, (1.5, 1.5), 2.0, (10.0, 10.0), """
      0 |  0.8  -0.4 -0.85 -0.85  -1.1  -1.1  -0.5  -0.5 | -1.3 -0.85  -0.9 |     -0.35   0.8  -0.4 -0.85 -0.85 | 1.09     0  -0.8
     15 | 0.55  -0.4  -0.8 -0.75 -1.05 -0.95  -0.5 -0.55 | -1.2  -0.7 -0.85 |     -0.35  0.55  -0.4  -0.8 -0.65 | 0.87 -0.05 -0.76
     45 | 0.35  -0.5  0.35 -0.55  -1.0  -0.7  -0.7  -0.4 | -1.3  -1.1 -0.65 |     -0.15  0.25 -0.55  0.35 -0.55 | 0.78   0.9  -0.7
     90 |-0.55 -0.55  0.85 -0.25 -1.05  -0.2 -1.05  -0.2 |-0.65  -1.2  -0.5 |      ±0.1  -0.3  -0.3  0.85 -0.25 |    0   1.1 -0.63
    """),
    _lesen(36, (0.5, 0.5), 2.0, (30.0, 30.0), """
      0 |  0.6 -0.35  -0.3  -0.3   0.3   0.3 -0.55 -0.55 |-0.65 -0.55  -0.9 |      ±0.1   0.6 -0.35  -0.3  -0.3 | 0.89     0 -0.13
     15 | 0.35 -0.35  -0.2  -0.3   0.3  ±0.2 -0.55 -0.55 |-0.85  -0.6  -1.0 |     -0.15   0.3  -0.4  -0.4  -0.3 | 0.76   0.1 -0.25
     45 |  0.3 -0.35   0.3 -0.35  ±0.2 -0.15  -0.8 -0.55 | -1.1 -0.95 -0.65 |      ±0.1  0.25 -0.25   0.3 -0.35 | 0.68  0.65 -0.43
     90 | -0.2  -0.2  0.65 -0.25 -0.45  -0.2 -0.45  -0.2 |-0.25  -1.2  -0.5 |      ±0.1  -0.1  -0.1  0.65 -0.25 |    0   0.9 -0.33
    """),
    _lesen(37, (2.5, 2.5), 2.0, (30.0, 30.0), """
      0 |  0.8  -0.7  -1.1  -1.1  -0.8  -0.8 -0.55 -0.55 | -1.0  -0.8  -1.3 |     -0.55   0.8  -0.7  -1.1  -1.1 |  1.3     0 -0.68
     15 |  0.6 -0.55  -0.9  -1.0 -0.75  -0.8 -0.55 -0.65 | -1.1  -0.7  -1.1 |      -0.5   0.6 -0.55  -0.9  -1.0 |  1.0   0.1 -0.69
     45 |  0.4 -0.55   0.5  -0.8 -0.45 -0.65  -0.7  -0.8 | -1.0  -0.5  -1.0 |      -0.1   0.4 -0.55   0.5  -0.8 | 0.86   1.3 -0.65
     90 | -0.6  -0.6  0.85  -0.3  -0.9  -0.3  -0.9  -0.3 | -1.0  -0.9  -0.5 |      -0.2  -0.6  -0.6  0.85  -0.3 |    0  1.15  -0.6
    """),
    _lesen(38, (2.0, 2.0), 2.5, (30.0, 30.0), """
      0 |  0.8  -0.6 -0.95 -0.95 -0.45 -0.45 -0.55 -0.55 |-0.65 -0.65  -0.9 |      -0.4   0.8 -0.65  -0.9  -0.9 | 1.21     0  -0.5
     15 |  0.6 -0.55 -0.65 -0.75 -0.25 -0.45 -0.55 -0.65 |-0.65 -0.65  -1.1 |      -0.3   0.6 -0.55 -0.85 -0.75 | 1.02   0.1 -0.48
     45 |  0.4 -0.55   0.4  -0.6  -0.3  -0.4  -0.8  -0.7 | -0.6 -0.75  -0.6 |       0.1   0.4 -0.55  0.35  -0.6 | 0.87   1.0 -0.55
     90 | -0.6  -0.6  0.85 -0.25  -0.8  -0.3  -0.8  -0.3 | -1.1  -1.1 -0.55 |     -0.15 -0.55 -0.55  0.85 -0.25 |    0   1.1 -0.55
    """),
    _lesen(39, (2.0, 2.0), 2.0, (50.0, 50.0), """
      0 |  0.8 -0.85 -0.95 -0.95   0.5   0.5  -0.6  -0.6 |  0.6  -0.3  -0.9 |      -0.5   0.8  -0.8  -1.0  -1.0 | 1.49     0 -0.05
     15 |  0.6  -0.7  -0.7  -0.8  0.55   0.4 -0.65  -0.6 | 0.65   0.5  -0.9 |     -0.35  0.55 -0.75  -0.8 -0.75 | 1.24   0.1 -0.08
     45 | 0.35 -0.65   0.3  -0.6   0.3  ±0.1  -0.6  -0.6 | 0.45  0.55  -0.9 |       0.1  0.35  -0.5   0.3  -0.6 | 0.94   0.9 -0.25
     90 |-0.55 -0.55  0.85 -0.25  -0.7  -0.3  -0.7  -0.3 |-0.75  -0.8  -0.5 |      -0.3 -0.55 -0.55  0.75  -0.2 |    0   1.1  -0.5
    """),
    _lesen(40, (1.0, 1.0), 4.0, (-30.0, 30.0), """
      0 |  0.8  -0.7  -0.8  -0.8 -0.65 -0.65 -0.75 -0.75 |-0.55  -0.7  ±1.0 |      -0.2   0.8  -0.7  -0.8  -0.8 | 1.50     0  -0.7
     45 |  0.4  -0.4  ±0.1  -0.4 -1.15  -0.6 -0.55 -0.65 | -1.4 -1.05  -1.0 |      ±0.1  0.35 -0.35  -0.1  -0.4 | 0.99   0.5 -0.74
     90 |-0.55 -0.25  0.65  -0.2  -0.2  -0.8  -0.3 -0.55 |-0.35  -0.7  -0.5 |      ±0.1 -0.15 -0.15   0.5  -0.2 |-0.18  0.85 -0.46
    180 | -0.5   0.6 -0.55 -0.55 -0.15 -0.15  0.35  0.35 |-0.25 -0.25  -0.5 |      ±0.1  -0.5   0.6 -0.55 -0.55 |-0.81     0   0.1
    """),
    _lesen(41, (1.5, 1.5), 4.0, (60.0, 30.0), """
      0 |  0.8  -0.7  -0.8  -0.8   0.5   0.5  -0.7  -0.7 | -0.7  -0.7  ±1.0 |      -0.2   0.8  -0.7  -0.8  -0.8 | 1.41     0 -0.40
     15 |  0.5 -0.55  -0.7  -0.8   0.5   0.4  -0.8  -0.8 | -0.9  -1.0  -1.1 |      -0.3   0.5 -0.55  -0.7  -0.7 | 1.11   0.1 -0.49
     45 |  0.3  -0.6   0.2  -0.4   0.3  -0.2  -0.8  -0.8 | -1.4 -1.05  -1.0 |      ±0.1   0.3  -0.6   0.2  -0.4 | 0.89   0.6 -0.59
     90 |-0.55 -0.55  0.65  -0.2  -0.2  -0.2  -0.2  -0.2 | -1.1  -0.4  -0.5 |      ±0.2  -0.2  -0.2  0.65  -0.2 |    0  0.85  -0.2
    180 |-0.85   0.6  -0.6  -0.6  -0.7  -0.7  ±0.2  ±0.2 | -0.3  -0.3  -0.5 |     -0.25 -0.85   0.6  -0.6  -0.6 |-1.29     0 -0.33
    """),
)}


def naechste(h: float, b: float, d: float, neigung: Tuple[float, float]) -> Tabelle:
    """Welche Tabelle einem Gebäude am nächsten kommt -- zwischen ihnen wird nicht gerechnet."""
    return min(TABELLEN.values(), key=lambda t: t.abstand(h / d, b / d, neigung))
