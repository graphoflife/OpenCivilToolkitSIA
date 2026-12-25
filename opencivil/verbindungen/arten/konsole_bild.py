"""
opencivil/verbindungen/arten/konsole_bild.py -- Ansicht und Grundriss einer Konsole aus Beton.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.konsole.Form` das Bild in den
Wörtern von :mod:`opencivil.verbindungen.zeichnung`: die Ansicht mit dem Zugband
und der Achse der Strebe, darunter der Grundriss mit den Stäben. Gerechnet wird
hier nichts.

ACHSEN:
In mm; x von der Stütze weg, 0 am Anschnitt. Die Höhe null ist die Oberfläche
der Konsole.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.fuge import Stabende
from opencivil.verbindungen.raumbild import Raumbild, rechteck
from opencivil.verbindungen.zeichnung import Mass, Punkt, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.konsole import Form

#: Wie weit die Stütze über und unter der Konsole gezeichnet ist, mm.
DARUEBER, DARUNTER = 200.0, 200.0

#: Wie dick die Lagerplatte gezeichnet ist, mm, und wie lang ein Haken, in Durchmessern.
PLATTE, HAKEN = 15.0, 8.0


def _umriss(f: "Form") -> List[Punkt]:
    l_K, h, h_v = f.l_K * 1e3, f.h * 1e3, f.h_v * 1e3
    return [(0.0, 0.0), (l_K, 0.0), (l_K, -h_v), (0.0, -h)]


def _stab(f: "Form") -> Tuple[float, float, float]:
    """Wo ein Stab hinten und vorn endet, und die Höhe seiner Achse."""
    band = f.zugband
    return -band.l_innen * 1e3, (f.l_K - band.c) * 1e3, (f.d - f.h) * 1e3


def _reihe(f: "Form") -> List[float]:
    """Wo die Stäbe in der Breite liegen."""
    band = f.zugband
    aussen = (f.b / 2.0 - band.c - band.D / 2.0) * 1e3
    return [aussen * (2.0 * i / (band.n - 1) - 1.0) for i in range(band.n)]


def _platte(f: "Form") -> Tuple[float, float]:
    return (f.a_c - f.l_P / 2.0) * 1e3, (f.a_c + f.l_P / 2.0) * 1e3


def bild(f: "Form") -> List[Sicht]:
    h_S, h, b, D = f.h_S * 1e3, f.h * 1e3, f.b * 1e3 / 2.0, f.zugband.D * 1e3
    hinten, vorn, achse = _stab(f)
    a_c, platte = f.a_c * 1e3, _platte(f)

    ansicht = Sicht(T("Ansicht"))
    ansicht.rechteck(Rolle.BETON, (-h_S, 0.0), (-h - DARUNTER, DARUEBER))
    ansicht.flaeche(Rolle.BETON, _umriss(f))
    ansicht.rechteck(Rolle.BLECH, platte, (0.0, PLATTE))
    ansicht.rechteck(Rolle.SCHRAUBE, (hinten, vorn), (achse - D / 2.0, achse + D / 2.0))
    if f.zugband.ende is Stabende.HAKEN:
        for x in ((hinten, hinten + D), (vorn - D, vorn)):
            ansicht.rechteck(Rolle.SCHRAUBE, x, (achse - HAKEN * D, achse + D / 2.0))
    ansicht.linie(Rolle.ACHSE, (a_c, DARUEBER / 2.0), (a_c, achse), (0.0, -h))
    ansicht.masse = [Mass("a_c", 0.0, a_c, False), Mass("l_K", 0.0, f.l_K * 1e3, False, 1),
                     Mass("h_S", -h_S, 0.0, False, 1), Mass("h", -h, 0.0, True, 1),
                     Mass("h_v", -f.h_v * 1e3, 0.0, True, 0)]

    grundriss = Sicht(T("Grundriss"))
    grundriss.rechteck(Rolle.BETON, (-h_S, 0.0), (-b, b))
    grundriss.rechteck(Rolle.BETON, (0.0, f.l_K * 1e3), (-b, b))
    grundriss.rechteck(Rolle.BLECH, platte, (-f.b_P * 1e3 / 2.0, f.b_P * 1e3 / 2.0))
    for y in _reihe(f):
        grundriss.rechteck(Rolle.SCHRAUBE, (hinten, vorn), (y - D / 2.0, y + D / 2.0))
    grundriss.masse = [Mass("l_P", *platte, False), Mass("l_S", hinten, 0.0, False),
                       Mass("b_P", -f.b_P * 1e3 / 2.0, f.b_P * 1e3 / 2.0, True, 0), Mass("b", -b, b, True, 1)]
    return [ansicht, grundriss]


def raum(f: "Form") -> Raumbild:
    r, h_S, h, b, D = Raumbild(), f.h_S * 1e3, f.h * 1e3, f.b * 1e3 / 2.0, f.zugband.D * 1e3
    hinten, vorn, achse = _stab(f)
    r.quer(Rolle.BETON, rechteck((-h_S, 0.0), (-h - DARUNTER, DARUEBER)), (-b, b))
    r.quer(Rolle.BETON, _umriss(f), (-b, b))
    r.quader(Rolle.BLECH, _platte(f), (-f.b_P * 1e3 / 2.0, f.b_P * 1e3 / 2.0), (0.0, PLATTE))
    for y in _reihe(f):
        r.stift((hinten, y, achse), (vorn, y, achse), D)
        if f.zugband.ende is Stabende.HAKEN:
            for x in (hinten + D / 2.0, vorn - D / 2.0):
                r.stift((x, y, achse), (x, y, achse - HAKEN * D), D)
    return r
