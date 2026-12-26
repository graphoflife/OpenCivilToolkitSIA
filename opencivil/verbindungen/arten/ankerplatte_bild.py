"""
opencivil/verbindungen/arten/ankerplatte_bild.py -- Schnitt und Ansicht einer Ankerplatte.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.ankerplatte.Form` das Bild in den
Wörtern von :mod:`opencivil.verbindungen.zeichnung`: der Schnitt längs des Blechs,
daneben die Platte von vorn. Gerechnet wird hier nichts.

ACHSEN:
In mm; x von der Oberfläche des Betons weg, z ab der Mitte der Platte nach oben.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Mass, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.ankerplatte import Form

#: Wie viel Beton um die Platte höchstens gezeichnet ist, und wie weit das Blech über die Kraft hinaus geht, mm.
RUNDUM, WEITER = 150.0, 40.0


def _beton(f: "Form") -> Tuple[float, float, float]:
    """Wie weit der Beton nach oben, nach unten und zur Seite gezeichnet ist."""
    p, aussen = f.bolzen.p * 500.0, f.seitlich[-1] * 1e3
    hoch, breit = f.h_P * 500.0 + RUNDUM, f.b_P * 500.0 + RUNDUM
    return (max(f.h_P * 500.0, min(p + f.rand.oben * 1e3, hoch)), max(f.h_P * 500.0, min(p + f.rand.unten * 1e3, hoch)),
            max(f.b_P * 500.0, min(aussen + f.rand.seite * 1e3, breit)))


def bild(f: "Form") -> List[Sicht]:
    s, h_P, b_P, t_P = f.bolzen.bolzen, f.h_P * 500.0, f.b_P * 500.0, f.t_P * 1e3
    d, d_K, k, h, p = s.d * 500.0, s.d_K * 500.0, s.k * 1e3, s.h * 1e3, f.bolzen.p * 500.0
    oben, unten, seite = _beton(f)
    vorn = f.e * 1e3 + WEITER

    schnitt = Sicht(T("Schnitt längs des Blechs"))
    schnitt.rechteck(Rolle.BETON, (-f.rand.dicke * 1e3, 0.0), (-unten, oben))
    schnitt.rechteck(Rolle.BLECH, (-t_P, 0.0), (-h_P, h_P))
    schnitt.rechteck(Rolle.BLECH, (0.0, vorn), (-f.h_B * 500.0, f.h_B * 500.0))
    for z in (p, -p):
        schnitt.rechteck(Rolle.SCHRAUBE, (-t_P - h + k, -t_P), (z - d, z + d))
        schnitt.rechteck(Rolle.SCHRAUBE, (-t_P - h, -t_P - h + k), (z - d_K, z + d_K))
    schnitt.linie(Rolle.ACHSE, (f.e * 1e3, f.h_B * 500.0 + 30.0), (f.e * 1e3, -f.h_B * 500.0 - 30.0))
    schnitt.masse = [Mass("e", 0.0, f.e * 1e3, False), Mass("h", -t_P - h, -t_P, False),
                     Mass("d_W", -f.rand.dicke * 1e3, 0.0, False, 1),
                     Mass("h_B", -f.h_B * 500.0, f.h_B * 500.0, True)]

    ansicht = Sicht(T("Ansicht von vorn"))
    ansicht.rechteck(Rolle.BETON, (-seite, seite), (-unten, oben))
    ansicht.rechteck(Rolle.BLECH, (-b_P, b_P), (-h_P, h_P))
    ansicht.rechteck(Rolle.BLECH, (-f.t_B * 500.0, f.t_B * 500.0), (-f.h_B * 500.0, f.h_B * 500.0))
    stellen = [y * 1e3 for y in f.seitlich]
    for z in (p, -p):
        for y in stellen:
            ansicht.kreis(Rolle.SCHRAUBE, (y, z), d)
    ansicht.masse = [Mass("g", stellen[0], stellen[1], False), Mass("b_P", -b_P, b_P, False, 1),
                     Mass("p", -p, p, True), Mass("h_P", -h_P, h_P, True, 1)]
    return [schnitt, ansicht]


def raum(f: "Form") -> Raumbild:
    r, s, h_P, b_P, t_P = Raumbild(), f.bolzen.bolzen, f.h_P * 500.0, f.b_P * 500.0, f.t_P * 1e3
    oben, unten, seite = _beton(f)
    r.quader(Rolle.BETON, (-f.rand.dicke * 1e3, 0.0), (-seite, seite), (-unten, oben))
    r.quader(Rolle.BLECH, (-t_P, 0.0), (-b_P, b_P), (-h_P, h_P))
    halb, h_B, a = f.t_B * 500.0, f.h_B * 500.0, f.a * 1e3 * 2.0 ** 0.5
    r.quader(Rolle.BLECH, (0.0, f.e * 1e3 + WEITER), (-halb, halb), (-h_B, h_B))
    for seite_ in (-1.0, 1.0):
        r.naht((0.0, seite_ * halb, -h_B), (0.0, 0.0, 2.0 * h_B), (a, 0.0, 0.0), (0.0, seite_ * a, 0.0))
    kopf = -t_P - (s.h - s.k) * 1e3
    for z in (f.bolzen.p * 500.0, -f.bolzen.p * 500.0):
        for y in (y * 1e3 for y in f.seitlich):
            r.stift((kopf, y, z), (-t_P, y, z), s.d * 1e3)
            r.stift((kopf - s.k * 1e3, y, z), (kopf, y, z), s.d_K * 1e3)
    return r
