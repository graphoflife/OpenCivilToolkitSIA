"""
opencivil/verbindungen/arten/winkelanschluss_bild.py -- Ansicht und Schnitt eines Winkelanschlusses.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.winkelanschluss.Form` das Bild
in den Wörtern von :mod:`opencivil.verbindungen.zeichnung`: oben die Ansicht
auf den Steg des Trägers, darunter der waagrechte Schnitt durch die Winkel.
Gerechnet wird hier nichts.

ACHSEN:
x wie in der Form: 0 an der Fläche des tragenden Bauteils, zum Träger hin. In
der Ansicht 0 an der Achse des Trägers, im Schnitt 0 in der Mitte seines Stegs.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from opencivil.core.sprache import T
from opencivil.verbindungen.arten.fahnenblech_bild import (
    KOPF, KOPFDICKE, UEBERSTAND, traeger_im_raum, traeger_von_der_seite,
)
from opencivil.verbindungen.arten.stirnplatte_bild import auflage_im_raum, tragendes_von_der_seite
from opencivil.verbindungen.arten.auflage import Auflage
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Mass, Rolle, Sicht, umriss

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.winkelanschluss import Form


def bild(f: "Form") -> List[Sicht]:
    """Die Ansicht und darunter der Schnitt."""
    return [_ansicht(f), _schnitt(f)]


def _ende(f: "Form") -> float:
    """Wo der Träger im Bild abbricht."""
    return max(f.b_1, f.g + f.ende.laenge) * 1e3 + UEBERSTAND


def _ansicht(f: "Form") -> Sicht:
    mm = 1e3
    s = Sicht(T("Ansicht"))
    g, ende = f.g * mm, _ende(f)
    oben = (f.ende.h / 2.0 - f.oben) * mm
    unten, x = oben - f.h_W * mm, f.w_1 * mm
    tragendes_von_der_seite(s, f.anschluss, f.tragend, f.ende)
    s.vom_tragenden = len(s.teile)
    traeger_von_der_seite(s, f.ende, g, ende)
    s.rechteck(Rolle.BLECH, (0.0, f.b_1 * mm), (unten, oben))
    s.linie(Rolle.KANTE, (f.t * mm, unten), (f.t * mm, oben))
    d, hinten = f.schraube.d * mm, -f.anschluss.dicke(f.tragend) * mm
    reihen = [oben - (f.e_1 + i * f.bild.p_1) * mm for i in range(f.bild.reihen)]
    for z in reihen:
        # Am Trägersteg von vorn, am tragenden Bauteil von der Seite.
        s.kreis(Rolle.SCHRAUBE, (x, z), d / 2.0)
        s.rechteck(Rolle.SCHRAUBE, (hinten - KOPFDICKE * d, f.t * mm + KOPFDICKE * d),
                   (z - d / 2.0, z + d / 2.0))
        for kopf in (hinten - KOPFDICKE * d, f.t * mm):
            s.rechteck(Rolle.SCHRAUBE, (kopf, kopf + KOPFDICKE * d),
                       (z - KOPF * d / 2.0, z + KOPF * d / 2.0))
    klein = {k: v * mm for k, v in f.zu_klein().items()}
    s.masse += [Mass("e_1", oben, reihen[0], True, 0, klein.get("e_1")),
                Mass("p_1", reihen[0], reihen[1], True, 0, klein.get("p_1")),
                Mass("h_W", unten, oben, True, 1),
                Mass("g", 0.0, g, False, 1), Mass("e_T", g, x, False, 0, klein.get("e_T")),
                Mass("e_S", x, f.b_1 * mm, False, 1, klein.get("e_S")),
                Mass("w_1", 0.0, x, False, 2, klein.get("w_1"))]
    if f.ende.ausgeklinkt:
        s.masse.append(Mass("l_A", g, g + f.ende.laenge * mm, False, 3))
    return s


def _schnitt(f: "Form") -> Sicht:
    mm = 1e3
    s = Sicht(T("Schnitt durch die Winkel"))
    t, b, ende = f.tragend.masse, f.traeger.masse["b"], _ende(f)
    if f.anschluss is Auflage.STUETZENFLANSCH:
        s.flaeche(Rolle.TRAGEND, umriss(f.tragend.name, -t["h"] / 2.0, 0.0, 90))
    elif f.anschluss is Auflage.STUETZENSTEG:
        s.flaeche(Rolle.TRAGEND, umriss(f.tragend.name, -t["t_w"] / 2.0, 0.0))
    else:
        breit = max(b / 2.0, f.b_2 * mm) + UEBERSTAND / 2.0
        vor = (t["b"] - t["t_w"]) / 2.0
        s.rechteck(Rolle.TRAGEND, (-t["t_w"], 0.0), (-breit, breit))
        for x in (-t["t_w"] - vor, vor):
            s.linie(Rolle.VERDECKT, (x, -breit), (x, breit))

    # Unter dem Schnitt der Flansch des Trägers, geschnitten sein Steg, daneben die Winkel.
    g, w, dicke = f.g * mm, f.ende.t_w * mm / 2.0, f.t * mm
    s.linie(Rolle.VERDECKT, (ende, -b / 2.0), (g, -b / 2.0), (g, b / 2.0), (ende, b / 2.0))
    s.rechteck(Rolle.TRAEGER, (g, ende), (-w, w))
    seiten = (-1.0, 1.0)[:f.anzahl]
    for seite in seiten:
        s.flaeche(Rolle.BLECH, [(y if f.lang else x, seite * (w + (x if f.lang else y)))
                                for x, y in f.winkel.umriss()])

    # Die Schrauben: durch den Trägersteg quer, durch das tragende Bauteil längs.
    d, hinten = f.schraube.d * mm, -f.anschluss.dicke(f.tragend) * mm
    x, kopf = f.w_1 * mm, KOPFDICKE * d
    y0, y1 = -w - dicke, w + (dicke if f.anzahl == 2 else 0.0)
    s.rechteck(Rolle.SCHRAUBE, (x - d / 2.0, x + d / 2.0), (y0 - kopf, y1 + kopf))
    for y in (y0 - kopf, y1):
        s.rechteck(Rolle.SCHRAUBE, (x - KOPF * d / 2.0, x + KOPF * d / 2.0), (y, y + kopf))
    for seite in seiten:
        y = seite * (w + f.w_2 * mm)
        s.rechteck(Rolle.SCHRAUBE, (hinten - kopf, dicke + kopf), (y - d / 2.0, y + d / 2.0))
        for x_k in (hinten - kopf, dicke):
            s.rechteck(Rolle.SCHRAUBE, (x_k, x_k + kopf), (y - KOPF * d / 2.0, y + KOPF * d / 2.0))
    klein = {k: v * mm for k, v in f.zu_klein().items()}
    aussen = -w - f.b_2 * mm
    s.masse += [Mass("w_2", -w - f.w_2 * mm, -w, True, 0, klein.get("w_2")),
                Mass("e_A", aussen, -w - f.w_2 * mm, True, 0, klein.get("e_A"))]
    return s


def raum(f: "Form") -> Raumbild:
    mm, r = 1e3, Raumbild()
    w, dicke, d = f.ende.t_w * mm / 2.0, f.t * mm, f.schraube.d * mm
    oben = (f.ende.h / 2.0 - f.oben) * mm
    unten, hinten = oben - f.h_W * mm, -f.anschluss.dicke(f.tragend) * mm
    auflage_im_raum(r, f.anschluss, f.tragend, f.ende)
    traeger_im_raum(r, f.ende, f.g * mm, _ende(f))
    seiten = (-1.0, 1.0)[:f.anzahl]
    for seite in seiten:
        r.hoch(Rolle.BLECH, [(y if f.lang else x, seite * (w + (x if f.lang else y)))
                             for x, y in f.winkel.umriss()], (unten, oben))
    for z in (oben - (f.e_1 + i * f.bild.p_1) * mm for i in range(f.bild.reihen)):
        r.schraube((f.w_1 * mm, -w - dicke, z), (f.w_1 * mm, w + (dicke if f.anzahl == 2 else 0.0), z), d)
        for seite in seiten:
            y = seite * (w + f.w_2 * mm)
            r.schraube((hinten, y, z), (dicke, y, z), d)
    return r
