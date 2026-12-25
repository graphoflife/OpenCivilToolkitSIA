"""
opencivil/verbindungen/arten/gewinde_bild.py -- schräge Schrauben zwischen zwei Trägern.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.vollgewinde.Form` das Bild in den
Wörtern von :mod:`opencivil.verbindungen.zeichnung`: oben die Ansicht des
Nebenträgers mit dem Hauptträger im Schnitt, darunter der Blick auf die Fuge
mit den Schrauben, die durch sie gehen. Gerechnet wird hier nichts.

ACHSEN:
In mm. Die Mitte der Schrauben in der Fuge liegt bei null; in der Ansicht geht
x in den Nebenträger hinein, auf der Fuge quer zu ihm.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Mass, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.vollgewinde import Form

#: Wie weit ein Holz hinter den Schrauben weitergezeichnet ist, mm.
UEBERSTAND = 80.0


def bild(f: "Form") -> List[Sicht]:
    """Die Ansicht und darunter die Fuge."""
    mm = 1e3
    oben = f.h * mm / 2.0
    return [_ansicht(f, oben, _haupt(f)), _fuge(f, oben, _haupt(f))]


def _haupt(f: "Form") -> Tuple[float, float]:
    """Die Unter- und die Oberkante des Hauptträgers."""
    oben = (f.h / 2.0 + f.o) * 1e3
    return oben - f.h_2 * 1e3, oben


def _spalten(f: "Form") -> List[float]:
    return [(i * f.a_y - f.breit / 2.0) * 1e3 for i in range(f.spalten)]


def _reihen(f: "Form") -> List[float]:
    return [(i * f.a_z - f.hoch) * 1e3 for i in range(f.reihen)]


def _ansicht(f: "Form", oben: float, haupt: Tuple[float, float]) -> Sicht:
    mm, s = 1e3, Sicht(T("Ansicht"))
    b_2 = f.b_2 * mm
    s.rechteck(Rolle.LASCHE, (-b_2, 0.0), haupt)
    s.rechteck(Rolle.HOLZ, (0.0, f.reicht(f.l_1) * mm + UEBERSTAND), (-oben, oben))
    c, q, r = math.cos(f.alpha), math.sin(f.alpha), f.groesse.d / 2.0
    for z in _reihen(f):
        # Die erste fällt zum Nebenträger hin und bekommt Zug, die zweite steigt.
        for fall in (-1.0, 1.0) if f.gekreuzt else (-1.0,):
            s.flaeche(Rolle.SCHRAUBE, [(x * c - v * r * fall * q, z + x * fall * q + v * r * c)
                                       for x, v in ((-f.l_2 * mm, 1), (f.l_1 * mm, 1), (f.l_1 * mm, -1),
                                                    (-f.l_2 * mm, -1))])
    s.masse = [Mass("h", -oben, oben, True), Mass("h_2", *haupt, True, 1),
               Mass("b_2", -b_2, 0.0, False)]
    if f.o > 0.0:
        s.masse.append(Mass("o", oben, haupt[1], True))
    return s


def _fuge(f: "Form", oben: float, haupt: Tuple[float, float]) -> Sicht:
    mm, s = 1e3, Sicht(T("Blick auf die Fuge"))
    halb = f.b * mm / 2.0
    s.rechteck(Rolle.LASCHE, (-halb - UEBERSTAND, halb + UEBERSTAND), haupt)
    s.rechteck(Rolle.HOLZ, (-halb, halb), (-oben, oben))
    reihen = _reihen(f)
    spalten = _spalten(f)
    c = f.c * mm
    for z in reihen:
        for y in spalten:
            for x in (y, y + c) if f.gekreuzt else (y,):
                s.kreis(Rolle.SCHRAUBE, (x, z), f.groesse.d / 2.0)
    klein = {k: ab * mm for k, ab in f.zu_klein().items()}
    s.masse = [Mass("b", -halb, halb, False, 1)]
    if f.gekreuzt:
        s.masse.append(Mass("c", spalten[-1], spalten[-1] + c, False, 0, klein.get("c")))
    if len(spalten) > 1:
        s.masse.append(Mass("a_y", spalten[0], spalten[1], False, 2 if f.gekreuzt else 0, klein.get("a_y")))
    if len(reihen) > 1:
        s.masse.append(Mass("a_z", reihen[0], reihen[1], True, 0, klein.get("a_z")))
    return s


def raum(f: "Form") -> Raumbild:
    mm, r, oben, halb = 1e3, Raumbild(), f.h * 500.0, f.b * 500.0
    r.quader(Rolle.LASCHE, (-f.b_2 * mm, 0.0), (-halb - UEBERSTAND, halb + UEBERSTAND), _haupt(f))
    r.quader(Rolle.HOLZ, (0.0, f.reicht(f.l_1) * mm + UEBERSTAND), (-halb, halb), (-oben, oben))
    x_1, x_2, z_1, z_2 = (g(l) * mm for g in (f.reicht, f.steigt) for l in (f.l_1, f.l_2))
    for z in _reihen(f):
        for y in _spalten(f):
            for quer, fall in ((0.0, -1.0), (f.c * mm, 1.0)) if f.gekreuzt else ((0.0, -1.0),):
                r.stift((-x_2, y + quer, z - fall * z_2), (x_1, y + quer, z + fall * z_1), f.groesse.d)
    return r
