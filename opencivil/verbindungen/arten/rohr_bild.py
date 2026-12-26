"""
opencivil/verbindungen/arten/rohr_bild.py -- Ansicht und Schnitt eines geschlitzten Rohrs am Knotenblech.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.rohr.Form` das Bild in den Wörtern von
:mod:`opencivil.verbindungen.zeichnung`: oben die Ansicht auf das Blech, das Rohr
darüber geschoben; darunter der Schnitt längs, von oben. Gerechnet wird hier nichts.

IM RAUM:
Das Rohr sind zwei Hälften, links und rechts des Blechs. So weit der Schlitz geht,
liegen sie auseinander, dahinter aneinander.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List

from opencivil.core.sprache import T
from opencivil.verbindungen.arten import blechform_bild
from opencivil.verbindungen.arten.fahnenblech_bild import UEBERSTAND
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Mass, Punkt, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.rohr import Form

#: Wie weit der Schlitz im Bild hinter dem Blech offen bleibt, mm, und in wie vielen Stücken eine Ecke rund ist.
OFFEN, STUECKE = 10.0, 6


def bild(f: "Form") -> List[Sicht]:
    """Die Ansicht und darunter der Schnitt."""
    return [_ansicht(f), _schnitt(f)]


def _ansicht(f: "Form") -> Sicht:
    mm = 1e3
    s = Sicht(T("Ansicht"))
    blechform_bild.in_der_ansicht(s, f)
    g, ende, halb, schenkel = f.g * mm, f.ende * mm, f.H * mm / 2.0, f.a_R * mm * math.sqrt(2.0)
    rechts = ende + 1.5 * UEBERSTAND
    s.rechteck(Rolle.TRAEGER, (g, rechts), (-halb, halb))
    for seite in (-1.0, 1.0):
        s.rechteck(Rolle.NAHT, (g, ende), (seite * halb, seite * (halb + schenkel)))
    s.linie(Rolle.VERDECKT, (g, -halb), (ende, -halb), (ende, halb), (g, halb))
    s.linie(Rolle.ACHSE, (0.0, 0.0), (rechts, 0.0))
    s.masse += [Mass("g", 0.0, g, False, 0), Mass("l_S", g, ende, False, 0), Mass("H", -halb, halb, True, 0),
                Mass("b_K", -f.b_K * mm / 2.0, f.b_K * mm / 2.0, True, 1)]
    return s


def _schnitt(f: "Form") -> Sicht:
    mm = 1e3
    s = Sicht(T("Schnitt längs, von oben"))
    dick, halb, aussen, t = f.t * mm / 2.0, f.s_R * mm / 2.0, f.B * mm / 2.0, f.t_R * mm
    g, ende = f.g * mm, f.ende * mm
    rechts = ende + 1.5 * UEBERSTAND
    blechform_bild.im_schnitt(s, f, dick)
    for seite in (-1.0, 1.0):
        s.rechteck(Rolle.TRAEGER, (g, rechts), (seite * (aussen - t), seite * aussen))
        s.linie(Rolle.VERDECKT, (g, seite * halb), (ende + OFFEN, seite * halb))
    s.linie(Rolle.VERDECKT, (ende + OFFEN, -halb), (ende + OFFEN, halb))
    s.masse += [Mass("s_R", -halb, halb, True, 0), Mass("B", -aussen, aussen, True, 1)]
    return s


def _haelfte(f: "Form", neben: float) -> List[Punkt]:
    """
    Die Rohrhälfte auf der Seite y > 0, ab ``neben`` der Mitte, als Fläche quer
    zum Stab: aussen von oben nach unten, innen zurück. In mm.
    """
    def rand(breit: float, hoch: float, r: float) -> List[Punkt]:
        oben = [(breit - r + r * math.sin(a), hoch - r + r * math.cos(a))
                for a in (math.pi / 2.0 * i / STUECKE for i in range(STUECKE + 1))]
        if breit - r < neben:
            # Rund: der Bogen beginnt erst neben dem Schlitz.
            oben = [(neben, math.sqrt(max(r * r - neben * neben, 0.0))), *(q for q in oben if q[0] > neben)]
        else:
            oben.insert(0, (neben, hoch))
        return [*oben, *((y, -z) for y, z in reversed(oben))]

    mm, m = 1e3, f.rohr.masse
    aussen, innen = (m["D"] / 2.0, m["D"] / 2.0 - m["t"]) if f.rund else (m["r_o"], m["r_i"])
    B, H, t = f.B * mm / 2.0, f.H * mm / 2.0, m["t"]
    return [*rand(B, H, aussen), *reversed(rand(B - t, H - t, innen))]


def raum(f: "Form") -> Raumbild:
    mm, r = 1e3, Raumbild()
    g, ende, halb, H = f.g * mm, f.ende * mm, f.t * mm / 2.0, f.H * mm / 2.0
    blechform_bild.im_raum(r, f, halb)
    geschlitzt, ganz = _haelfte(f, f.s_R * mm / 2.0), _haelfte(f, 0.0)
    for seite in (-1.0, 1.0):
        r.laengs(Rolle.TRAEGER, [(seite * y, z) for y, z in geschlitzt], (g, ende + OFFEN))
        r.laengs(Rolle.TRAEGER, [(seite * y, z) for y, z in ganz], (ende + OFFEN, ende + 1.5 * UEBERSTAND))
    schenkel = f.a_R * mm * math.sqrt(2.0)
    for seite in (-1.0, 1.0):
        for oben in (-1.0, 1.0):
            r.naht((g, seite * halb, oben * H), (ende - g, 0.0, 0.0), (0.0, seite * schenkel, 0.0),
                   (0.0, 0.0, oben * schenkel))
    return r
