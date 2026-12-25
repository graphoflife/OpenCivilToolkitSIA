"""
opencivil/verbindungen/arten/betonauflager_bild.py -- Ansicht und Schnitt eines ausgeklinkten Trägerendes.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.betonauflager.Form` das Bild in den
Wörtern von :mod:`opencivil.verbindungen.zeichnung`: die Ansicht mit dem Zugband,
der Aufhängung und den Stäben unten, daneben der Schnitt durch die Aufhängung.
Gerechnet wird hier nichts.

ACHSEN:
In mm; x zum Ende des Trägers hin, 0 an der Ausklinkung. Die Höhe null ist die
Oberfläche des Trägers.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.fuge import Stabende
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.stabwerk import Zugband
from opencivil.verbindungen.zeichnung import Mass, Punkt, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.betonauflager import Form

#: Wie weit der Träger hinter dem Zugband weitergeht, mm.
WEITER = 150.0

#: Wie dick die Lagerplatte gezeichnet ist, mm, und wie lang ein Haken, in Durchmessern.
PLATTE, HAKEN = 15.0, 8.0


def _hinten(f: "Form") -> float:
    return -f.zugband.l_innen * 1e3 - WEITER


def _umriss(f: "Form") -> List[Punkt]:
    x, l_N, h, h_T = _hinten(f), f.l_K * 1e3, f.h * 1e3, f.h_T * 1e3
    return [(x, 0.0), (l_N, 0.0), (l_N, -h), (0.0, -h), (0.0, -h_T), (x, -h_T)]


def _reihe(f: "Form", staebe: Zugband) -> List[float]:
    """Wo die Stäbe einer Lage in der Breite liegen."""
    aussen = (f.b / 2.0 - staebe.c - staebe.D / 2.0) * 1e3
    return [aussen * (2.0 * i / (staebe.n - 1) - 1.0) for i in range(staebe.n)]


def _lagen(f: "Form") -> List[Tuple[Zugband, float, float, float]]:
    """Je Lage ihre Stäbe, wo sie hinten und vorn enden, und die Höhe ihrer Achse."""
    band, unten = f.zugband, f.unten
    return [(band, -band.l_innen * 1e3, (f.l_K - band.c) * 1e3, -f.d * 1e3),
            (unten, _hinten(f), -unten.c * 1e3, (unten.c + unten.D / 2.0 - f.h_T) * 1e3)]


def _buegel(f: "Form") -> Tuple[List[float], float, Tuple[float, float]]:
    """Wo die Bügel stehen, wie dick sie sind, und von wo bis wo sie reichen."""
    a, c = f.aufhaengung, f.zugband.c * 1e3
    return ([-(a.erster + i * a.s) * 1e3 for i in range(a.n)], a.D * 1e3,
            (c - f.h_T * 1e3 - a.D * 1e3, a.D * 1e3 - c))


def _platte(f: "Form") -> Tuple[float, float]:
    return (f.a_c - f.l_P / 2.0) * 1e3, (f.a_c + f.l_P / 2.0) * 1e3


def bild(f: "Form") -> List[Sicht]:
    h, h_T, b, l_N, a_c = f.h * 1e3, f.h_T * 1e3, f.b * 1e3 / 2.0, f.l_K * 1e3, f.a_c * 1e3
    stellen, D_h, hoch = _buegel(f)

    ansicht = Sicht(T("Ansicht"))
    ansicht.flaeche(Rolle.BETON, _umriss(f))
    ansicht.rechteck(Rolle.BLECH, _platte(f), (-h - PLATTE, -h))
    for x in stellen:
        ansicht.rechteck(Rolle.SCHRAUBE, (x - D_h / 2.0, x + D_h / 2.0), hoch)
    for staebe, hinten, vorn, achse in _lagen(f):
        D = staebe.D * 1e3
        ansicht.rechteck(Rolle.SCHRAUBE, (hinten, vorn), (achse - D / 2.0, achse + D / 2.0))
        if staebe.ende is Stabende.HAKEN:
            ansicht.rechteck(Rolle.SCHRAUBE, (vorn - D, vorn), (achse - D / 2.0, achse + HAKEN * D))
    e_h = f.aufhaengung.e_h * 1e3
    ansicht.linie(Rolle.ACHSE, (a_c, -h - 100.0), (a_c, -f.d * 1e3), (-e_h, hoch[1]))
    ansicht.masse = [Mass("a_c", 0.0, a_c, False), Mass("l_K", 0.0, l_N, False, 1),
                     Mass("l_S", -f.zugband.l_innen * 1e3, 0.0, False, 1),
                     Mass("h", -h, 0.0, True, 0), Mass("h_T", -h_T, 0.0, True, 1)]

    schnitt = Sicht(T("Schnitt durch die Aufhängung"))
    schnitt.rechteck(Rolle.BETON, (-b, b), (-h_T, 0.0))
    seite = b - f.zugband.c * 1e3
    for y in ((-seite - D_h, -seite), (seite, seite + D_h)):
        schnitt.rechteck(Rolle.SCHRAUBE, y, hoch)
    for z in ((hoch[0], hoch[0] + D_h), (hoch[1] - D_h, hoch[1])):
        schnitt.rechteck(Rolle.SCHRAUBE, (-seite, seite), z)
    for staebe, _, _, achse in _lagen(f):
        for y in _reihe(f, staebe):
            schnitt.kreis(Rolle.SCHRAUBE, (y, achse), staebe.D * 1e3 / 2.0)
    schnitt.masse = [Mass("b", -b, b, False)]
    return [ansicht, schnitt]


def raum(f: "Form") -> Raumbild:
    r, b, h = Raumbild(), f.b * 1e3 / 2.0, f.h * 1e3
    stellen, D_h, hoch = _buegel(f)
    r.quer(Rolle.BETON, _umriss(f), (-b, b))
    r.quader(Rolle.BLECH, _platte(f), (-f.b_P * 1e3 / 2.0, f.b_P * 1e3 / 2.0), (-h - PLATTE, -h))
    seite, unten, oben = b - f.zugband.c * 1e3 + D_h / 2.0, hoch[0] + D_h / 2.0, hoch[1] - D_h / 2.0
    for x in stellen:
        ecken = [(x, -seite, unten), (x, seite, unten), (x, seite, oben), (x, -seite, oben)]
        for von, nach in zip(ecken, ecken[1:] + ecken[:1]):
            r.stift(von, nach, D_h)
    for staebe, hinten, vorn, achse in _lagen(f):
        D = staebe.D * 1e3
        for y in _reihe(f, staebe):
            r.stift((hinten, y, achse), (vorn, y, achse), D)
            if staebe.ende is Stabende.HAKEN:
                r.stift((vorn - D / 2.0, y, achse), (vorn - D / 2.0, y, achse + HAKEN * D), D)
    return r
