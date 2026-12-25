"""
opencivil/verbindungen/arten/kreuz_bild.py -- Ansicht und Schnitt zweier gekreuzter Hölzer.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.gekreuzt.Form` das Bild in den
Wörtern von :mod:`opencivil.verbindungen.zeichnung`: oben die Kreuzung von der
Seite, darunter der Schnitt längs des Stabs. Was hinten liegt, ist gestrichelt.
Gerechnet wird hier nichts.

ACHSEN:
Der Schnittpunkt der Achsen liegt bei null, x längs des Stabs von seinem
Hirnholz weg. In der Ansicht zeigt die zweite Achse nach oben, im Schnitt quer
durch die Hölzer.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.raumbild import Raumbild, Spanne
from opencivil.verbindungen.zeichnung import Mass, Punkt, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.gekreuzt import Form

#: Wie weit die Hölzer hinter der Kreuzung weitergehen, mm.
UEBERSTAND = 70.0

#: Wie weit ein Bolzen im Schnitt über das Holz hinausreicht, mal seinem Durchmesser.
MUTTER = 1.4


class _Masse:
    """Die Masse der Form in mm und die Ränder des zweiten Holzes."""

    def __init__(self, f: "Form") -> None:
        mm, winkel = 1e3, math.radians(f.gamma)
        self.u, self.h, self.halb = f.u * mm, f.h * mm / 2.0, f.h_2 * mm / 2.0
        self.c, self.q = math.cos(winkel), math.sin(winkel)
        self.breit = self.halb / self.q
        """Vom Schnittpunkt längs des Stabs bis zum Rand des zweiten Holzes."""

        self.lang = (self.h + self.halb * abs(self.c)) / self.q + UEBERSTAND
        """Vom Schnittpunkt bis dahin, wo das zweite Holz im Bild abbricht."""

        self.ende = self.rand(self.h, 1) if self.c >= 0.0 else self.rand(-self.h, 1)
        self.ende += UEBERSTAND
        self.orte = [(x * mm, (z + f.versatz) * mm) for x, z in f.bild.punkte()]
        self.r = f.stift.d * mm / 2.0

    def rand(self, z: float, seite: int) -> float:
        """Wo der linke (-1) oder rechte Rand des zweiten Holzes auf der Höhe z liegt."""
        return z * self.c / self.q + seite * self.breit

    def zweites(self) -> List[Punkt]:
        """Der Umriss des zweiten Holzes."""
        return [(a * self.c - b * self.q, a * self.q + b * self.c) for a, b in (
            (-self.lang, -self.halb), (self.lang, -self.halb), (self.lang, self.halb), (-self.lang, self.halb))]


def bild(f: "Form") -> List[Sicht]:
    """Die Ansicht und darunter der Schnitt."""
    m = _Masse(f)
    return [_ansicht(f, m), _schnitt(f, m)]


def _ansicht(f: "Form", m: _Masse) -> Sicht:
    s = Sicht(T("Ansicht"))
    vorne = not f.zweites_doppelt

    def stab() -> None:
        s.rechteck(Rolle.HOLZ, (m.u, m.ende), (-m.h, m.h))

    if not vorne:
        stab()
    s.flaeche(Rolle.LASCHE, m.zweites())
    if vorne:
        stab()
        for seite in (-1, 1):
            s.linie(Rolle.VERDECKT, (m.rand(-m.h, seite), -m.h), (m.rand(m.h, seite), m.h))
    else:
        links = {z: max(m.u, m.rand(z, -1)) for z in (-m.h, m.h)}
        for z, x in links.items():
            s.linie(Rolle.VERDECKT, (x, z), (m.rand(z, 1), z))
        if set(links.values()) == {m.u}:
            s.linie(Rolle.VERDECKT, (m.u, -m.h), (m.u, m.h))
    s.linie(Rolle.ACHSE, (m.u, 0.0), (m.ende, 0.0))
    s.linie(Rolle.ACHSE, (-m.lang * m.c, -m.lang * m.q), (m.lang * m.c, m.lang * m.q))
    for ort in m.orte:
        s.kreis(Rolle.SCHRAUBE, ort, m.r)

    # Die Masse: lotrecht rechts, waagrecht darunter.
    klein = {k: v * 1e3 for k, v in f.zu_klein().items()}
    reihen = sorted({round(z, 6) for _, z in m.orte}, reverse=True)
    spalten = sorted({round(x, 6) for x, _ in m.orte})
    s.masse.append(Mass("a_o", m.h, reihen[0], True, 0, klein.get("a_o")))
    if len(reihen) > 1:
        s.masse.append(Mass("a_2", reihen[0], reihen[1], True, 0, klein.get("a_2")))
    s.masse += [Mass("a_u", reihen[-1], -m.h, True, 0, klein.get("a_u")),
                Mass("h", -m.h, m.h, True, 1),
                Mass("a_3", m.u, spalten[0], False, 0, klein.get("a_3"))]
    if len(spalten) > 1:
        s.masse.append(Mass("a_1", spalten[0], spalten[1], False, 0, klein.get("a_1")))
    if f.gamma == 90.0:
        s.masse.append(Mass("h_2", -m.halb, m.halb, False, 1))
    return s


def _lagen(f: "Form") -> Tuple[List[Spanne], List[Spanne]]:
    """Wo quer durch die Verbindung der Stab liegt und wo das zweite Holz, mm."""
    b, b_2 = f.b * 1e3, f.b_2 * 1e3
    if f.lagen.fugen == 1:
        return [(0.0, b)], [(-b_2, 0.0)]
    innen, aussen = (b, b_2) if f.zweites_doppelt else (b_2, b)
    mitte = [(-innen / 2.0, innen / 2.0)]
    seiten = [(innen / 2.0, innen / 2.0 + aussen), (-innen / 2.0 - aussen, -innen / 2.0)]
    return (mitte, seiten) if f.zweites_doppelt else (seiten, mitte)


def _schnitt(f: "Form", m: _Masse) -> Sicht:
    s = Sicht(T("Schnitt durch die Bolzen"))
    stab, zweites = _lagen(f)
    for y in stab:
        s.rechteck(Rolle.HOLZ, (m.u, m.ende), y)
    for y in zweites:
        s.rechteck(Rolle.LASCHE, (-m.breit, m.breit), y)
    alle = [y for paar in (*stab, *zweites) for y in paar]
    kopf = 2.0 * m.r * MUTTER
    for x in sorted({x for x, _ in m.orte}):
        s.rechteck(Rolle.SCHRAUBE, (x - m.r, x + m.r), (min(alle) - kopf, max(alle) + kopf))
    s.masse += [Mass("b", stab[0][1], stab[0][0], True, 0), Mass("b_2", zweites[0][1], zweites[0][0],
                                                                  True, 0)]
    return s


def raum(f: "Form") -> Raumbild:
    m, r = _Masse(f), Raumbild()
    stab, zweites = _lagen(f)
    # Im Schnitt zeigt die zweite Achse zum Betrachter der Ansicht, im Raum von ihm weg.
    for y in stab:
        r.quader(Rolle.HOLZ, (m.u, m.ende), (-y[1], -y[0]), (-m.h, m.h))
    for y in zweites:
        r.quer(Rolle.LASCHE, m.zweites(), (-y[1], -y[0]))
    alle = [-y for paar in (*stab, *zweites) for y in paar]
    for x, z in m.orte:
        r.schraube((x, min(alle), z), (x, max(alle), z), 2.0 * m.r)
    return r
