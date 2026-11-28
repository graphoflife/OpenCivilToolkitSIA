"""
opencivil/boeschung/isolinien.py -- Linien gleichen Werts über einem Raster.

VERANTWORTUNG:
Wo ein Wert, gegeben an den Punkten eines Rasters, eine Stufe kreuzt
(:func:`isolinien`) -- je Stufe ihre Linien als Linienzüge --, und welche
Stufen ein Bild zeigt (:func:`stufen`). Gebraucht für das Farbfeld der
Suchraster: je Mittelpunkt das kleinste F seiner Radien. Gerechnet wird
hier, nicht in der Seite: sie zeichnet nur.

DAS VERFAHREN (Marching Squares):
Jede Zelle zwischen vier benachbarten Punkten wird für sich betrachtet. Wo
der Wert längs einer ihrer Seiten die Stufe kreuzt, liegt ein Punkt der
Linie, linear zwischen den beiden Ecken; zwei solche Punkte verbindet eine
Strecke. Kreuzt die Linie alle vier Seiten -- die Ecken liegen über Kreuz
höher und tiefer --, entscheidet der Mittelwert der Ecken, welche Paare
zusammengehören. Eine Zelle mit einer Ecke ohne Wert bleibt leer. Danach
werden die Strecken an ihren Enden zu Linienzügen verbunden.

EINHEITEN:
Die Orte in den Einheiten des Rasters, die Werte und Stufen in denen der Werte.
"""

from __future__ import annotations

import math
from typing import Dict, List, Optional, Sequence, Tuple

#: Ein Punkt, ``(x, y)``.
Punkt = Tuple[float, float]

#: Die Abstände der Stufen, die ein Bild nimmt: diese mal einer Zehnerpotenz.
SCHRITTE = (1.0, 2.0, 2.5, 5.0)


def stufen(von: float, bis: float, hoechstens: int = 8) -> List[float]:
    """
    Runde Stufen zwischen ``von`` und ``bis``, beide ausgenommen: im
    kleinsten Abstand aus :data:`SCHRITTE`, der höchstens ``hoechstens`` gibt.
    """
    if not (math.isfinite(von) and math.isfinite(bis)) or bis <= von:
        return []
    for schritt in sorted(s * 10.0 ** e for e in range(-4, 5) for s in SCHRITTE):
        erste, letzte = math.floor(von / schritt) + 1, math.ceil(bis / schritt) - 1
        if letzte - erste + 1 <= hoechstens:
            return [w for k in range(erste, letzte + 1) if von < (w := round(k * schritt, 10)) < bis]
    return []


def isolinien(punkte: Sequence[Sequence[Punkt]], werte: Sequence[Sequence[Optional[float]]],
              stufe: float) -> List[List[Punkt]]:
    """
    Die Linien, auf denen der Wert gleich ``stufe`` ist: ``punkte[j][i]`` die
    Orte des Rasters, ``werte[j][i]`` der Wert dort -- None oder ∞, wo es
    keinen gibt.
    """
    strecken: List[Tuple[Punkt, Punkt]] = []
    for j in range(len(punkte) - 1):
        for i in range(len(punkte[j]) - 1):
            ecken = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            w = [werte[b][a] for a, b in ecken]
            if any(x is None or not math.isfinite(x) for x in w):
                continue
            strecken += _zelle([punkte[b][a] for a, b in ecken], w, stufe)
    return _verbinden(strecken)


def _zelle(ecken: List[Punkt], w: List[float], stufe: float) -> List[Tuple[Punkt, Punkt]]:
    """Die Strecken der Linie in einer Zelle -- siehe Dateikopf."""
    ueber = [x >= stufe for x in w]
    kreuzungen = []
    for k in range(4):
        a, b = k, (k + 1) % 4
        if ueber[a] != ueber[b]:
            t = (stufe - w[a]) / (w[b] - w[a])
            kreuzungen.append((k, (ecken[a][0] + t * (ecken[b][0] - ecken[a][0]),
                                   ecken[a][1] + t * (ecken[b][1] - ecken[a][1]))))
    if len(kreuzungen) == 2:
        return [(kreuzungen[0][1], kreuzungen[1][1])]
    if len(kreuzungen) == 4:
        # Über Kreuz: liegt die Mitte auf der Seite der Ecke 0, trennt die Linie
        # die Ecken 1 und 3 von ihr ab -- sonst die Ecken 0 und 2.
        p = [q for _, q in kreuzungen]
        mitte_ueber = sum(w) / 4.0 >= stufe
        if mitte_ueber == ueber[0]:
            return [(p[0], p[1]), (p[2], p[3])]
        return [(p[3], p[0]), (p[1], p[2])]
    return []


def _verbinden(strecken: List[Tuple[Punkt, Punkt]]) -> List[List[Punkt]]:
    """Die Strecken, an ihren Enden zu Linienzügen verbunden."""

    def schluessel(p: Punkt) -> Tuple[float, float]:
        return round(p[0], 9), round(p[1], 9)

    an: Dict[Tuple[float, float], List[int]] = {}
    for n, (p, q) in enumerate(strecken):
        an.setdefault(schluessel(p), []).append(n)
        an.setdefault(schluessel(q), []).append(n)
    frei = set(range(len(strecken)))
    zuege: List[List[Punkt]] = []

    def weiter(zug: List[Punkt]) -> None:
        while True:
            naechste = [n for n in an.get(schluessel(zug[-1]), []) if n in frei]
            if not naechste:
                return
            n = naechste[0]
            frei.discard(n)
            p, q = strecken[n]
            zug.append(q if schluessel(p) == schluessel(zug[-1]) else p)

    # Zuerst von offenen Enden aus, dann die geschlossenen Ringe.
    enden = [n for n in range(len(strecken))
             if any(len(an[schluessel(p)]) == 1 for p in strecken[n])]
    for n in enden + sorted(frei):
        if n not in frei:
            continue
        frei.discard(n)
        p, q = strecken[n]
        if len(an[schluessel(q)]) == 1:
            p, q = q, p
        zug = [p, q]
        weiter(zug)
        zuege.append(zug)
    return zuege
