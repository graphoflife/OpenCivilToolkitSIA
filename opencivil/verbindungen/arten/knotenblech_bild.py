"""
opencivil/verbindungen/arten/knotenblech_bild.py -- Ansicht und Schnitt eines Stabs am Knotenblech.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.knotenblech.Form` das Bild in
den Wörtern von :mod:`opencivil.verbindungen.zeichnung`: oben die Ansicht auf
das Blech, der Stab davor; darunter der Schnitt längs der Schrauben.
Gerechnet wird hier nichts.

ACHSEN:
x wie in der Form, längs des Stabs; in der Ansicht 0 auf der Systemlinie, im
Schnitt 0 in der Mitte des Blechs.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.arten.fahnenblech_bild import KOPF, KOPFDICKE, UEBERSTAND
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Mass, Punkt, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.knotenblech import Form

#: Wie dick der Gurt und wie weit er neben der Naht im Bild ist, mm.
GURT, GURT_NEBEN = 50.0, 40.0


def bild(f: "Form") -> List[Sicht]:
    """Die Ansicht und darunter der Schnitt."""
    return [_ansicht(f), _schnitt(f)]


def _ansicht(f: "Form") -> Sicht:
    mm = 1e3
    s = Sicht(T("Ansicht"))
    laengs, quer = (math.cos(f.alpha), math.sin(f.alpha)), (math.sin(f.alpha), -math.cos(f.alpha))

    def an_der_naht(von: float, bis: float, dicke: float) -> List[Punkt]:
        """Ein Streifen längs der Naht, ``dicke`` zum Blech hin."""
        return [(l * laengs[0] + d * quer[0], l * laengs[1] + d * quer[1])
                for l, d in ((von, 0.0), (bis, 0.0), (bis, dicke), (von, dicke))]

    anfang, schluss = (f.e_N - f.l_K / 2.0) * mm, (f.e_N + f.l_K / 2.0) * mm
    s.flaeche(Rolle.TRAGEND, an_der_naht(anfang - GURT_NEBEN, schluss + GURT_NEBEN, -GURT))
    s.vom_tragenden = len(s.teile)
    s.flaeche(Rolle.BLECH, [(x * mm, z * mm) for x, z in f.umriss])
    s.flaeche(Rolle.NAHT, an_der_naht(anfang, schluss, f.a * mm * math.sqrt(2.0)))

    g, rechts = f.g * mm, f.ende * mm + UEBERSTAND
    unten, oben = (z * mm for z in f.stab_z)
    s.rechteck(Rolle.TRAEGER, (g, rechts), (unten, oben))
    if f.winkel:
        s.linie(Rolle.KANTE, (g, unten + f.t_s * mm), (rechts, unten + f.t_s * mm))
    s.linie(Rolle.ACHSE, (0.0, 0.0), (rechts, 0.0))
    z_r = f.z_r * mm
    for x in f.schrauben_x:
        s.kreis(Rolle.SCHRAUBE, (x * mm, z_r), f.schraube.d * mm / 2.0)

    klein = {k: v * mm for k, v in f.zu_klein().items()}
    x, halb = [x * mm for x in f.schrauben_x], f.b_K * mm / 2.0
    s.masse += [Mass("g", 0.0, g, False, 0), Mass("e_1", g, x[0], False, 1, klein.get("e_1")),
                Mass("p_1", x[0], x[1], False, 0, klein.get("p_1")),
                Mass("e_K", x[-1], f.ende * mm, False, 1 if f.anzahl == 2 else 0,
                     klein.get("e_K")),
                Mass("w", unten, z_r, True, 0, klein.get("e_2")),
                Mass("b_K", z_r - halb, z_r + halb, True, 1)]
    return s


def _schnitt(f: "Form") -> Sicht:
    mm = 1e3
    s = Sicht(T("Schnitt durch die Schrauben"))
    halb, rechts = f.t * mm / 2.0, f.ende * mm + UEBERSTAND
    naht = f.z_r * mm / math.tan(f.alpha)
    schraeg = 1.0 / math.sin(f.alpha)
    breit = halb + UEBERSTAND
    s.rechteck(Rolle.TRAGEND, (naht - GURT * schraeg, naht), (-breit, breit))
    s.rechteck(Rolle.BLECH, (naht, f.ende * mm), (-halb, halb))
    schenkel = f.a * mm * math.sqrt(2.0)
    for seite in (-1.0, 1.0):
        s.flaeche(Rolle.NAHT, [(naht, seite * halb), (naht + schenkel * schraeg, seite * halb),
                               (naht, seite * (halb + schenkel))])
    seiten = (1.0,) if f.stabzahl == 1 else (1.0, -1.0)
    t_s, d = f.t_s * mm, f.schraube.d * mm

    def band(seite: float, von: float, bis: float) -> Tuple[float, float]:
        return seite * von, seite * bis

    for seite in seiten:
        if f.winkel:
            absteht = f.winkel.b if f.lang else f.winkel.h
            aussen = seite * (halb + absteht)
            s.linie(Rolle.VERDECKT, (rechts, aussen), (f.g * mm, aussen),
                    (f.g * mm, seite * (halb + t_s)))
        s.rechteck(Rolle.TRAEGER, (f.g * mm, rechts), band(seite, halb, halb + t_s))
    aussen = {1.0: halb + t_s, -1.0: halb + (t_s if f.stabzahl == 2 else 0.0)}
    for x in (x * mm for x in f.schrauben_x):
        s.rechteck(Rolle.SCHRAUBE, (x - d / 2.0, x + d / 2.0),
                   (-aussen[-1.0] - KOPFDICKE * d, aussen[1.0] + KOPFDICKE * d))
        for seite, y in aussen.items():
            s.rechteck(Rolle.SCHRAUBE, (x - KOPF * d / 2.0, x + KOPF * d / 2.0),
                       band(seite, y, y + KOPFDICKE * d))
    return s


def raum(f: "Form") -> Raumbild:
    mm, r = 1e3, Raumbild()
    laengs, quer = (math.cos(f.alpha), math.sin(f.alpha)), (math.sin(f.alpha), -math.cos(f.alpha))
    anfang, schluss = (f.e_N - f.l_K / 2.0) * mm, (f.e_N + f.l_K / 2.0) * mm
    halb, rechts, breit = f.t * mm / 2.0, f.ende * mm + UEBERSTAND, f.t * mm / 2.0 + UEBERSTAND

    def ort(l: float, d: float) -> Punkt:
        return l * laengs[0] + d * quer[0], l * laengs[1] + d * quer[1]

    r.quer(Rolle.TRAGEND, [ort(anfang - GURT_NEBEN, 0.0), ort(schluss + GURT_NEBEN, 0.0),
                           ort(schluss + GURT_NEBEN, -GURT), ort(anfang - GURT_NEBEN, -GURT)], (-breit, breit))
    r.quer(Rolle.BLECH, [(x * mm, z * mm) for x, z in f.umriss], (-halb, halb))
    schenkel, (x_0, z_0) = f.a * mm * math.sqrt(2.0), ort(anfang, 0.0)
    lang = schluss - anfang
    # Vorn, wo die Ansicht hinschaut, liegt der erste Stab.
    for seite in (-1.0, 1.0):
        r.naht((x_0, seite * halb, z_0), (lang * laengs[0], 0.0, lang * laengs[1]),
               (schenkel * quer[0], 0.0, schenkel * quer[1]), (0.0, seite * schenkel, 0.0))
    t_s, (unten, oben) = f.t_s * mm, (z * mm for z in f.stab_z)
    for seite in (-1.0, 1.0)[:f.stabzahl]:
        innen, aussen = seite * halb, seite * (halb + t_s)
        form = [(innen, unten), (innen, oben), (aussen, oben), (aussen, unten)]
        if f.winkel:
            weit = seite * (halb + (f.winkel.b if f.lang else f.winkel.h))
            form[3:] = [(aussen, unten + t_s), (weit, unten + t_s), (weit, unten)]
        r.laengs(Rolle.TRAEGER, form, (f.g * mm, rechts))
    for x in f.schrauben_x:
        r.schraube((x * mm, -halb - t_s, f.z_r * mm), (x * mm, halb + (t_s if f.stabzahl == 2 else 0.0), f.z_r * mm),
                   f.schraube.d * mm)
    return r
