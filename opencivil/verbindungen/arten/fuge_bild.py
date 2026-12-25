"""
opencivil/verbindungen/arten/fuge_bild.py -- Schnitt und Aufsicht einer Fuge zwischen zwei Betonen.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.fuge.Form` das Bild in den
Wörtern von :mod:`opencivil.verbindungen.zeichnung`: der Schnitt durch die
Dicke mit den Stäben und, wo sie gestossen sind, der Bewehrung daneben;
darunter die Fuge von oben. Gerechnet wird hier nichts.

ACHSEN:
x in der Richtung von V, 0 in der Mitte der Dicke. Im Schnitt 0 in der Fuge.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.fuge import Stabende
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Mass, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.fuge import Form

#: Wie weit der Beton über die Stäbe hinaus und neben die Wand reicht, mm.
DARUEBER, DANEBEN = 100.0, 150.0

#: Wie hoch der Beton über und unter einer Fuge ohne Stäbe gezeichnet ist, mm.
OHNE_STAEBE = 250.0

#: Wie lang ein Haken gezeichnet ist, in Durchmessern.
HAKEN = 8.0


def bild(f: "Form") -> List[Sicht]:
    return [_schnitt(f), _aufsicht(f)]


def _achsen(f: "Form") -> List[float]:
    """Wo in der Dicke eine Lage steht, mm."""
    s = f.staebe
    if s is None:
        return []
    aussen = (f.d / 2.0 - s.c - s.D / 2.0) * 1e3
    return [-aussen, aussen] if s.lagen > 1 else [0.0]


def _koerper(f: "Form") -> Tuple[float, float, float]:
    """Wie hoch der Beton über der Fuge gezeichnet ist, wie tief darunter und wie weit unten neben der Mitte, mm."""
    s, mm, H = f.staebe, 1e3, getattr(f, "H", 0.0) * 1e3
    return (OHNE_STAEBE if s is None else s.l_o * mm + DARUEBER,
            H or (OHNE_STAEBE if s is None else s.l_u * mm + DARUEBER),
            f.d * mm / 2.0 + (DANEBEN if H else 0.0))


def _reihe(f: "Form") -> List[float]:
    """Wo im Streifen b die Stäbe einer Lage stehen, mm."""
    if f.staebe is None:
        return []
    n = max(1, int(f.b / f.staebe.s + 1e-6))
    return [(i - (n - 1) / 2.0) * f.staebe.s * 1e3 for i in range(n)]


def _schnitt(f: "Form") -> Sicht:
    bild, x_w, s, mm = Sicht(T("Schnitt durch die Fuge")), f.d * 500.0, f.staebe, 1e3
    H = getattr(f, "H", 0.0) * mm
    oben, unten, x_u = _koerper(f)
    bild.rechteck(Rolle.BETON, (-x_u, x_u), (-unten, 0.0))
    bild.rechteck(Rolle.BETON, (-x_w, x_w), (0.0, oben))
    for x in _achsen(f):
        D = s.D * mm
        aussen = -1.0 if x < 0.0 else 1.0
        if H:
            # Die Bewehrung über der Fuge, auf der Innenseite daneben.
            neben = x - aussen * D
            bild.linie(Rolle.VERDECKT, (neben, 0.0), (neben, oben))
        bild.rechteck(Rolle.SCHRAUBE, (x - D / 2.0, x + D / 2.0), (-s.l_u * mm, s.l_o * mm))
        if s.ende is Stabende.HAKEN:
            a, b = sorted((x - aussen * D / 2.0, x + aussen * HAKEN * D))
            bild.rechteck(Rolle.SCHRAUBE, (a, b), (-s.l_u * mm, (D - s.l_u * mm)))
    bild.linie(Rolle.KANTE, (-x_w, 0.0), (x_w, 0.0))
    bild.masse.append(Mass("d", -x_w, x_w, False, 0))
    if s is not None:
        bild.masse += [Mass("l_u", -s.l_u * mm, 0.0, True, 0), Mass("l_o", 0.0, s.l_o * mm, True, 0)]
    if H:
        bild.masse.append(Mass("H", -H, 0.0, True, 1))
    return bild


def _aufsicht(f: "Form") -> Sicht:
    bild, mm = Sicht(T("Die Fuge von oben, ein Streifen b")), 1e3
    x_w, y_b, s = f.d * mm / 2.0, f.b * mm / 2.0, f.staebe
    bild.rechteck(Rolle.BETON, (-x_w, x_w), (-y_b, y_b))
    bild.masse.append(Mass("b", -y_b, y_b, True, 0))
    if s is None:
        return bild
    reihe = _reihe(f)
    for x in _achsen(f):
        for y in reihe:
            bild.kreis(Rolle.SCHRAUBE, (x, y), s.D * mm / 2.0)
    if len(reihe) > 1:
        bild.masse.append(Mass("s", reihe[0], reihe[1], True, 1))
    if s.lagen > 1:
        bild.masse.append(Mass("c", x_w - s.c * mm, x_w, False, 0))
    return bild


def raum(f: "Form") -> Raumbild:
    r, x_w, y_b, s, mm = Raumbild(), f.d * 500.0, f.b * 500.0, f.staebe, 1e3
    oben, unten, x_u = _koerper(f)
    r.quader(Rolle.BETON, (-x_u, x_u), (-y_b, y_b), (-unten, 0.0))
    r.quader(Rolle.BETON, (-x_w, x_w), (-y_b, y_b), (0.0, oben))
    for x in _achsen(f):
        for y in _reihe(f):
            D, tief = s.D * mm, -s.l_u * mm
            r.stift((x, y, tief), (x, y, s.l_o * mm), D)
            if s.ende is Stabende.HAKEN:
                r.stift((x, y, tief + D / 2.0), (x + (-1.0 if x < 0.0 else 1.0) * HAKEN * D, y, tief + D / 2.0), D)
    return r
