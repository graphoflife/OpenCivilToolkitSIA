"""
opencivil/verbindungen/arten/rahmenknoten_bild.py -- Ansicht und Schnitt eines geschweissten Rahmenknotens.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.rahmenknoten.Form` das Bild in
den Wörtern von :mod:`opencivil.verbindungen.zeichnung`: oben die Ansicht auf
die Stege, darunter der Blick von oben auf den oberen Flansch des Trägers, die
Stütze geschnitten. Gerechnet wird hier nichts.

ACHSEN:
x wie in der Form, 0 an der Fläche der Stütze; lotrecht 0 an der Achse des
Trägers, im Schnitt an der Mitte der Stege.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List

from opencivil.core.sprache import T
from opencivil.verbindungen.arten.fahnenblech_bild import UEBERSTAND
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Mass, Punkt, Rolle, Sicht, umriss

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.rahmenknoten import Form

#: Wie viel vom Träger das Bild zeigt, mm.
TRAEGERSTUECK = 260.0

#: Wie weit ein Stegblech über die Flansche des Trägers geht, nur fürs Bild, mm.
BLECH_DARUEBER = 25.0


def bild(f: "Form") -> List[Sicht]:
    """Die Ansicht und darunter der Schnitt."""
    return [_ansicht(f), _schnitt(f)]


def _dreieck(s: Sicht, x: float, y: float, schenkel: float, seite: float) -> None:
    """Eine Kehlnaht in der Ecke (x, y), nach rechts und zur ``seite`` hin."""
    s.flaeche(Rolle.NAHT, [(x, y), (x + schenkel, y), (x, y + seite * schenkel)])


def _ansicht(f: "Form") -> Sicht:
    mm = 1e3
    s = Sicht(T("Ansicht"))
    t, c = f.stuetze.masse, f.traeger.masse
    halb, t_f = c["h"] / 2.0, c["t_f"]
    unten = -halb - UEBERSTAND
    oben = halb + (UEBERSTAND if f.c_o is None else f.c_o * mm)

    s.rechteck(Rolle.TRAGEND, (-t["h"], 0.0), (unten, oben))
    for x in (-t["h"] + t["t_f"], -t["t_f"]):
        s.linie(Rolle.KANTE, (x, unten), (x, oben))
    s.vom_tragenden = len(s.teile)
    if f.n_S:
        mitte, b = -t["h"] / 2.0, f.b_S * mm / 2.0
        s.rechteck(Rolle.BLECH, (mitte - b, mitte + b),
                   (-halb - BLECH_DARUEBER, min(oben, halb + BLECH_DARUEBER)))
        s.masse.append(Mass("b_S", mitte - b, mitte + b, False, 0))
    if f.mit_rippen:
        dicke = f.t_R * mm / 2.0
        for z in (halb - t_f / 2.0, -halb + t_f / 2.0):
            s.rechteck(Rolle.BLECH, (-t["h"] + t["t_f"], -t["t_f"]), (z - dicke, z + dicke))

    s.rechteck(Rolle.TRAEGER, (0.0, TRAEGERSTUECK), (-halb, halb))
    for seite in (-1.0, 1.0):
        s.linie(Rolle.KANTE, (0.0, seite * (halb - t_f)), (TRAEGERSTUECK, seite * (halb - t_f)))
        if f.a_f is not None:
            schenkel = f.a_f * mm * math.sqrt(2.0)
            _dreieck(s, 0.0, seite * halb, schenkel, seite)
            _dreieck(s, 0.0, seite * (halb - t_f), schenkel, -seite)
    s.rechteck(Rolle.NAHT, (0.0, f.a * mm * math.sqrt(2.0)), (-halb + t_f, halb - t_f))
    s.linie(Rolle.ACHSE, (0.0, 0.0), (TRAEGERSTUECK, 0.0))

    s.masse.append(Mass("z", -halb + t_f / 2.0, halb - t_f / 2.0, True, 0))
    if f.c_o:
        s.masse.append(Mass("c_o", halb, oben, True, 1))
    return s


def _rippe(f: "Form", seite: float) -> List[Punkt]:
    """Der Grundriss einer Rippe, an den Ecken zum Steg gebrochen."""
    t = f.stuetze.masse
    steg, ecke = t["t_w"] / 2.0, t["r"]
    aussen, links, rechts, innen = seite * (steg + f.b_R * 1e3), -t["h"] + t["t_f"], -t["t_f"], seite * steg
    return [(links, aussen), (rechts, aussen), (rechts, innen + seite * ecke), (rechts - ecke, innen),
            (links + ecke, innen), (links, innen + seite * ecke)]


def _schnitt(f: "Form") -> Sicht:
    mm = 1e3
    s = Sicht(T("Schnitt über dem Träger"))
    t, b = f.stuetze.masse, f.traeger.masse["b"] / 2.0
    s.flaeche(Rolle.TRAGEND, umriss(f.stuetze.name, -t["h"] / 2.0, 0.0, 90))
    steg = t["t_w"] / 2.0
    if f.mit_rippen:
        for seite in (-1.0, 1.0):
            s.flaeche(Rolle.BLECH, _rippe(f, seite))
        s.masse.append(Mass("b_R", steg, steg + f.b_R * mm, True, 0))
    if f.n_S:
        mitte, halb = -t["h"] / 2.0, f.b_S * mm / 2.0
        for seite in (1.0, -1.0)[:f.n_S]:
            s.rechteck(Rolle.BLECH, (mitte - halb, mitte + halb),
                       tuple(sorted((seite * steg, seite * (steg + f.t_S * mm)))))
    s.rechteck(Rolle.TRAEGER, (0.0, TRAEGERSTUECK), (-b, b))
    if f.a_f is not None:
        s.rechteck(Rolle.NAHT, (0.0, f.a_f * mm * math.sqrt(2.0)), (-b, b))
    w = f.traeger.masse["t_w"] / 2.0
    for y in (-w, w):
        s.linie(Rolle.VERDECKT, (0.0, y), (TRAEGERSTUECK, y))
    return s


def raum(f: "Form") -> Raumbild:
    mm, r = 1e3, Raumbild()
    t, c = f.stuetze.masse, f.traeger.masse
    halb, t_f, b, w, steg = c["h"] / 2.0, c["t_f"], c["b"] / 2.0, c["t_w"] / 2.0, t["t_w"] / 2.0
    oben = halb + (UEBERSTAND if f.c_o is None else f.c_o * mm)
    r.hoch(Rolle.TRAGEND, umriss(f.stuetze.name, -t["h"] / 2.0, 0.0, 90), (-halb - UEBERSTAND, oben))
    r.laengs(Rolle.TRAEGER, umriss(f.traeger.name, 0.0, 0.0), (0.0, TRAEGERSTUECK))
    if f.mit_rippen:
        dicke = f.t_R * mm / 2.0
        for z in (halb - t_f / 2.0, -halb + t_f / 2.0):
            for seite in (-1.0, 1.0):
                r.hoch(Rolle.BLECH, _rippe(f, seite), (z - dicke, z + dicke))
    mitte, breit = -t["h"] / 2.0, f.b_S * mm / 2.0 if f.n_S else 0.0
    for seite in (1.0, -1.0)[:f.n_S]:
        r.quader(Rolle.BLECH, (mitte - breit, mitte + breit), (seite * steg, seite * (steg + f.t_S * mm)),
                 (-halb - BLECH_DARUEBER, min(oben, halb + BLECH_DARUEBER)))
    am_steg = f.a * mm * math.sqrt(2.0)
    for seite in (-1.0, 1.0):
        r.naht((0.0, seite * w, -halb + t_f), (0.0, 0.0, 2.0 * (halb - t_f)), (am_steg, 0.0, 0.0),
               (0.0, seite * am_steg, 0.0))
        if f.a_f is not None:
            schenkel = f.a_f * mm * math.sqrt(2.0)
            for z, dz in ((seite * halb, seite), (seite * (halb - t_f), -seite)):
                r.naht((0.0, -b, z), (0.0, 2.0 * b, 0.0), (schenkel, 0.0, 0.0), (0.0, 0.0, dz * schenkel))
    return r
