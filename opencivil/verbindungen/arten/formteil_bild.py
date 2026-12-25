"""
opencivil/verbindungen/arten/formteil_bild.py -- Formteile zwischen zwei Hölzern.

VERANTWORTUNG:
Aus der Form eines Balkenschuhs oder der Winkel zwischen zwei Hölzern das Bild
in den Wörtern von :mod:`opencivil.verbindungen.zeichnung`: die Ansicht, das
tragende Holz im Schnitt, und der Blick quer dazu. Das Teil ist nur angedeutet: seine
Blechdicke und die genaue Lage der Nägel stehen im Datenblatt. Gerechnet wird
hier nichts.

ACHSEN:
In mm. Null ist die Fuge: am Schuh auf der Höhe der Unterkante des
Nebenträgers, an den Winkeln in der Mitte des oberen Holzes.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Mass, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.balkenschuh import Form
    from opencivil.verbindungen.arten.winkelverbinder import Form as Winkelform

#: Angedeutet: Dicke und Tiefe des Schuhs, die Breite seiner Lappen, ein Nagel und der Abstand der Reihen, mm.
BLECH, TIEFE, LAPPEN, NAGEL, REIHEN = 3.0, 80.0, 40.0, 4.0, 30.0

#: So lang sind die Nägel eines Schuhs im räumlichen Bild, mm.
NAGELLAENGE = 40.0

#: So weit ist ein Holz neben dem Teil weitergezeichnet, mm.
UEBERSTAND = 80.0


def reihen(von: float, bis: float) -> List[float]:
    """Nagelreihen dazwischen, die äusserste an beiden Enden."""
    n = max(round((bis - von) / REIHEN), 1) if bis > von else 0
    return [von + (bis - von) * i / n for i in range(n + 1)] if n else [von]


def _winkel(f: "Winkelform") -> Tuple[float, float, List[float]]:
    """Wie weit die Schenkel eines Winkels reichen, seine halbe Breite und die Höhe der Nagelreihen, mm."""
    z_o = f.z_o * 1e3
    return (min(z_o + LAPPEN / 4.0, f.h * 1e3), min(LAPPEN, f.b_2 * 500.0),
            reihen(min(LAPPEN / 2.0, z_o), z_o))


def winkelverbinder(f: "Winkelform") -> List[Sicht]:
    """Die Ansicht des oberen Holzes, das untere im Schnitt, und darunter umgekehrt."""
    mm = 1e3
    b, b_2, h, unten = f.b * mm / 2.0, f.b_2 * mm / 2.0, f.h * mm, -f.h_2 * mm
    hoch, breit, naegel = _winkel(f)

    a = Sicht(T("Ansicht"))
    a.rechteck(Rolle.LASCHE, (-b_2, b_2), (unten, 0.0))
    a.rechteck(Rolle.HOLZ, (-b_2 - UEBERSTAND, b_2 + UEBERSTAND), (0.0, h))
    a.rechteck(Rolle.BLECH, (-breit, breit), (0.0, hoch))
    for z in naegel:
        for x in (-breit / 2.0, breit / 2.0):
            a.kreis(Rolle.SCHRAUBE, (x, z), NAGEL / 2.0)
    a.masse = [Mass("z_o", 0.0, f.z_o * mm, True), Mass("h", 0.0, h, True, 1), Mass("b_2", -b_2, b_2, False)]

    s = Sicht(T("Schnitt durch das obere Holz"))
    weit = b + hoch + UEBERSTAND
    s.rechteck(Rolle.LASCHE, (-weit, weit), (unten, 0.0))
    s.rechteck(Rolle.HOLZ, (-b, b), (0.0, h))
    for seite in ((1.0, -1.0) if f.n > 1 else (1.0,)):
        s.rechteck(Rolle.BLECH, tuple(sorted((seite * b, seite * (b + BLECH)))), (0.0, hoch))
        s.rechteck(Rolle.BLECH, tuple(sorted((seite * b, seite * (b + hoch)))), (0.0, BLECH))
        for y in (b + hoch * 0.4, b + hoch * 0.75):
            s.linie(Rolle.SCHRAUBE, (seite * y, BLECH), (seite * y, -f.z_u * mm))
    s.masse = [Mass("b", -b, b, False), Mass("z_u", -f.z_u * mm, 0.0, True), Mass("h_2", unten, 0.0, True, 1)]
    return [a, s]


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


def winkel_im_raum(f: "Winkelform") -> Raumbild:
    mm, r = 1e3, Raumbild()
    b, b_2, h, z_u = f.b * mm / 2.0, f.b_2 * mm / 2.0, f.h * mm, f.z_u * mm
    hoch, breit, naegel = _winkel(f)
    weit = b + hoch + UEBERSTAND
    r.quader(Rolle.LASCHE, (-b_2, b_2), (-weit, weit), (-f.h_2 * mm, 0.0))
    r.quader(Rolle.HOLZ, (-b_2 - UEBERSTAND, b_2 + UEBERSTAND), (-b, b), (0.0, h))
    # Der einzelne Winkel sitzt vorn, wo ihn die Ansicht zeigt.
    for seite in (-1.0, 1.0)[:f.n]:
        r.quader(Rolle.BLECH, (-breit, breit), (seite * b, seite * (b + BLECH)), (0.0, hoch))
        r.quader(Rolle.BLECH, (-breit, breit), (seite * (b + BLECH), seite * (b + hoch)), (0.0, BLECH))
        for x in (-breit / 2.0, breit / 2.0):
            for z in naegel:
                r.nagel((x, seite * max(b - z_u, 0.0), z), (x, seite * (b + BLECH), z), NAGEL)
            for y in (b + hoch * 0.4, b + hoch * 0.75):
                r.nagel((x, seite * y, -z_u), (x, seite * y, BLECH), NAGEL)
    return r


def schuh_im_raum(f: "Form") -> Raumbild:
    mm, r = 1e3, Raumbild()
    b, h_S = f.b * mm / 2.0, f.h_S * mm
    weit, lang = b + LAPPEN + UEBERSTAND, min(b, f.b_2 * mm, NAGELLAENGE)
    r.quader(Rolle.LASCHE, (-f.b_2 * mm, 0.0), (-weit, weit), (-f.unten * mm, (f.h + f.o) * mm))
    r.quader(Rolle.HOLZ, (0.0, TIEFE + UEBERSTAND), (-b, b), (0.0, f.h * mm))
    r.quader(Rolle.BLECH, (0.0, TIEFE), (-b - BLECH, b + BLECH), (-BLECH, 0.0))
    for seite in (-1.0, 1.0):
        r.quader(Rolle.BLECH, (0.0, TIEFE), (seite * b, seite * (b + BLECH)), (0.0, h_S))
        r.quader(Rolle.BLECH, (0.0, BLECH), (seite * (b + BLECH), seite * (b + LAPPEN)), (0.0, h_S))
        for z in reihen(f.z_u * mm, f.z_o * mm):
            for x in (TIEFE * 0.4, TIEFE * 0.75):
                r.nagel((x, seite * (b - lang), z), (x, seite * (b + BLECH), z), NAGEL)
            y = seite * (b + LAPPEN / 2.0)
            r.nagel((-lang, y, z), (BLECH, y, z), NAGEL)
    return r
