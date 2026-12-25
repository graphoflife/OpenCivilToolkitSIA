"""
opencivil/verbindungen/arten/formteil_bild.py -- Formteile zwischen zwei Hölzern.

VERANTWORTUNG:
Aus der Form eines Balkenschuhs das Bild in den Wörtern von
:mod:`opencivil.verbindungen.zeichnung`: die Ansicht, der Hauptträger im
Schnitt, und der Blick auf die Fuge. Das Teil ist nur angedeutet: seine
Blechdicke und die genaue Lage der Nägel stehen im Datenblatt. Gerechnet wird
hier nichts.

ACHSEN:
In mm. Null ist die Fuge auf der Höhe der Unterkante des Nebenträgers.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from opencivil.core.sprache import T
from opencivil.verbindungen.zeichnung import Mass, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.balkenschuh import Form

#: Angedeutet: Dicke und Tiefe des Schuhs, die Breite seiner Lappen, ein Nagel und der Abstand der Reihen, mm.
BLECH, TIEFE, LAPPEN, NAGEL, REIHEN = 3.0, 80.0, 40.0, 4.0, 30.0

#: So weit ist ein Holz neben dem Teil weitergezeichnet, mm.
UEBERSTAND = 80.0


def reihen(von: float, bis: float) -> List[float]:
    """Nagelreihen dazwischen, die äusserste an beiden Enden."""
    n = max(round((bis - von) / REIHEN), 1) if bis > von else 0
    return [von + (bis - von) * i / n for i in range(n + 1)] if n else [von]


def balkenschuh(f: "Form") -> List[Sicht]:
    """Die Ansicht und darunter die Fuge."""
    mm = 1e3
    b, h, haupt = f.b * mm / 2.0, f.h * mm, (-f.unten * mm, (f.h + f.o) * mm)
    h_S, naegel = f.h_S * mm, reihen(f.z_u * mm, f.z_o * mm)

    a = Sicht(T("Ansicht"))
    a.rechteck(Rolle.LASCHE, (-f.b_2 * mm, 0.0), haupt)
    a.rechteck(Rolle.HOLZ, (0.0, TIEFE + UEBERSTAND), (0.0, h))
    a.rechteck(Rolle.BLECH, (0.0, TIEFE), (-BLECH, h_S))
    for z in naegel:
        for x in (TIEFE * 0.4, TIEFE * 0.75):
            a.kreis(Rolle.SCHRAUBE, (x, z), NAGEL / 2.0)
    a.masse = [Mass("h_S", 0.0, h_S, True), Mass("h", 0.0, h, True, 1), Mass("h_2", *haupt, True, 2),
               Mass("b_2", -f.b_2 * mm, 0.0, False)]
    if f.o > 0.0:
        a.masse.append(Mass("o", h, haupt[1], True))

    s = Sicht(T("Blick auf die Fuge"))
    weit = b + LAPPEN + UEBERSTAND
    s.rechteck(Rolle.LASCHE, (-weit, weit), haupt)
    s.rechteck(Rolle.BLECH, (-b - LAPPEN, b + LAPPEN), (0.0, h_S))
    s.rechteck(Rolle.BLECH, (-b - BLECH, b + BLECH), (-BLECH, 0.0))
    s.rechteck(Rolle.HOLZ, (-b, b), (0.0, h))
    for z in naegel:
        for y in (-b - LAPPEN / 2.0, b + LAPPEN / 2.0):
            s.kreis(Rolle.SCHRAUBE, (y, z), NAGEL / 2.0)
    s.masse = [Mass("b", -b, b, False), Mass("z_u", 0.0, f.z_u * mm, True), Mass("z_o", 0.0, f.z_o * mm, True, 1)]
    return [a, s]
