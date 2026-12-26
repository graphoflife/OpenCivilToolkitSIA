"""
opencivil/verbindungen/arten/stirnplatte_bild.py -- Ansicht und Schnitt einer kurzen Stirnplatte.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.stirnplatte.Form` das Bild in
den Wörtern von :mod:`opencivil.verbindungen.zeichnung`: oben die Ansicht
auf den Steg des Trägers, darunter der Blick auf die Platte, vom tragenden
Bauteil zum Träger hin. Gerechnet wird hier nichts.

ACHSEN:
In der Ansicht x wie in der Form, 0 an der Fläche des tragenden Bauteils; im
Blick auf die Platte liegt die Mitte des Stegs so, dass sie unter dem Träger
steht. Lotrecht 0 an der Achse des Trägers.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List

from opencivil.core.sprache import T
from opencivil.stahlprofile.tabelle import Profil
from opencivil.verbindungen.arten.fahnenblech_bild import (
    KOPF, KOPFDICKE, UEBERSTAND, traeger_im_raum, traeger_von_der_seite, tragendes_im_raum,
)
from opencivil.verbindungen.arten.auflage import Auflage
from opencivil.verbindungen.arten.traegerende import Traegerende
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Mass, Rolle, Sicht, umriss

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.stirnplatte import Form

#: Wie viel vom Träger die Ansicht zeigt, mm.
TRAEGERSTUECK = 260.0


def bild(f: "Form") -> List[Sicht]:
    """Die Ansicht und darunter der Blick auf die Platte."""
    return [_ansicht(f), _platte(f)]


def _reihen_z(f: "Form") -> List[float]:
    """Die Höhe jeder Reihe über der Achse des Trägers, mm, von oben."""
    return [(f.versatz + f.bild.hoehe / 2.0 - i * f.bild.p_1) * 1e3 for i in range(f.bild.reihen)]


def tragendes_von_der_seite(s: Sicht, anschluss: Auflage, tragend: Profil,
                            traeger: Traegerende) -> None:
    """Das tragende Bauteil in der Ansicht: der Hauptträger geschnitten, die Stütze von der Seite."""
    m, h = tragend.masse, traeger.h * 1e3
    hoch, vor = h / 2.0 + UEBERSTAND, (m["b"] - m["t_w"]) / 2.0
    if anschluss is Auflage.TRAEGERSTEG:
        s.flaeche(Rolle.TRAGEND, umriss(
            tragend.name, -m["t_w"] / 2.0, (h - m["h"]) / 2.0 if traeger.ausgeklinkt else 0.0))
        return
    steg = anschluss is Auflage.STUETZENSTEG
    s.rechteck(Rolle.TRAGEND, (-m["t_w" if steg else "h"], 0.0), (-hoch, hoch))
    kanten = (-m["t_w"] - vor, vor) if steg else (-m["h"] + m["t_f"], -m["t_f"])
    for x in kanten:
        s.linie(Rolle.VERDECKT if steg else Rolle.KANTE, (x, -hoch), (x, hoch))


def _ansicht(f: "Form") -> Sicht:
    mm = 1e3
    s = Sicht(T("Ansicht"))
    h, t = f.h * mm, f.t * mm
    ende = max(TRAEGERSTUECK, t + f.ende.laenge * mm + UEBERSTAND)
    oben = h / 2.0 - f.oben * mm
    unten = oben - f.h_p * mm

    tragendes_von_der_seite(s, f.anschluss, f.tragend, f.ende)
    s.vom_tragenden = len(s.teile)
    traeger_von_der_seite(s, f.ende, t, ende)
    s.rechteck(Rolle.BLECH, (0.0, t), (unten, oben))
    s.rechteck(Rolle.NAHT, (t, t + f.a * mm * math.sqrt(2.0)), (unten, oben))
    d, hinten = f.schraube.d * mm, -f.t_an * mm
    for z in _reihen_z(f):
        s.rechteck(Rolle.SCHRAUBE, (hinten - KOPFDICKE * d, t + KOPFDICKE * d),
                   (z - d / 2.0, z + d / 2.0))
        for x in (hinten - KOPFDICKE * d, t):
            s.rechteck(Rolle.SCHRAUBE, (x, x + KOPFDICKE * d),
                       (z - KOPF * d / 2.0, z + KOPF * d / 2.0))
    if f.ende.ausgeklinkt:
        s.masse.append(Mass("l_A", t, t + f.ende.laenge * mm, False, 0))
    return s


def _platte(f: "Form") -> Sicht:
    mm = 1e3
    s = Sicht(T("Blick auf die Platte"))
    h, halb_h = f.h * mm, f.h * mm / 2.0
    y = TRAEGERSTUECK / 2.0
    oben = halb_h - f.oben * mm
    unten, halb = oben - f.h_p * mm, f.b_p * mm / 2.0
    s.flaeche(Rolle.TRAEGER, umriss(f.traeger.name, y, 0.0))
    s.rechteck(Rolle.BLECH, (y - halb, y + halb), (unten, oben))
    t_w, naht = f.t_w * mm / 2.0, f.a * mm * math.sqrt(2.0)
    for seite in (-1.0, 1.0):
        s.linie(Rolle.VERDECKT, (y + seite * t_w, unten), (y + seite * t_w, oben))
        s.linie(Rolle.VERDECKT, (y + seite * (t_w + naht), unten), (y + seite * (t_w + naht), oben))
    w, d = f.w * mm / 2.0, f.schraube.d * mm
    reihen = _reihen_z(f)
    for z in reihen:
        for seite in (-1.0, 1.0):
            s.kreis(Rolle.SCHRAUBE, (y + seite * w, z), d / 2.0)
    klein = {k: v * mm for k, v in f.zu_klein().items()}
    if f.w < f.w_mindestens() - 1e-9:
        klein["w"] = f.w_mindestens() * mm
    s.masse += [Mass("w", y - w, y + w, False, 0, klein.get("w")),
                Mass("e_2", y + w, y + halb, False, 1, klein.get("e_2")),
                Mass("b_p", y - halb, y + halb, False, 2),
                Mass("e_1", oben, reihen[0], True, 0, klein.get("e_1")),
                Mass("p_1", reihen[0], reihen[1], True, 0, klein.get("p_1")),
                Mass("h_p", unten, oben, True, 1)]
    return s


def auflage_im_raum(r: Raumbild, anschluss: Auflage, tragend: Profil, traeger: Traegerende) -> None:
    """Dasselbe tragende Bauteil im Raum."""
    h = traeger.h * 1e3
    tragendes_im_raum(r, tragend, (anschluss is not Auflage.TRAEGERSTEG, anschluss is Auflage.STUETZENFLANSCH),
                      h / 2.0 + UEBERSTAND, traeger.profil.masse["b"] / 2.0 + UEBERSTAND,
                      (h - tragend.masse["h"]) / 2.0 if traeger.ausgeklinkt else 0.0)


def raum(f: "Form") -> Raumbild:
    mm, r = 1e3, Raumbild()
    t, w = f.t * mm, f.t_w * mm / 2.0
    oben = (f.h / 2.0 - f.oben) * mm
    unten, halb = oben - f.h_p * mm, f.b_p * mm / 2.0
    auflage_im_raum(r, f.anschluss, f.tragend, f.ende)
    traeger_im_raum(r, f.ende, t, max(TRAEGERSTUECK, t + f.ende.laenge * mm + UEBERSTAND))
    r.quader(Rolle.BLECH, (0.0, t), (-halb, halb), (unten, oben))
    schenkel = f.a * mm * math.sqrt(2.0)
    for seite in (-1.0, 1.0):
        r.naht((t, seite * w, unten), (0.0, 0.0, oben - unten), (schenkel, 0.0, 0.0), (0.0, seite * schenkel, 0.0))
        for z in _reihen_z(f):
            y = seite * f.w * mm / 2.0
            r.schraube((-f.t_an * mm, y, z), (t, y, z), f.schraube.d * mm)
    return r
