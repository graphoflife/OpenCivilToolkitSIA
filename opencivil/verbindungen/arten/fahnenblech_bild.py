"""
opencivil/verbindungen/arten/fahnenblech_bild.py -- Ansicht und Schnitt eines Fahnenblechs.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.fahnenblech.Form` das Bild in
den Wörtern von :mod:`opencivil.verbindungen.zeichnung`: oben die Ansicht
auf den Steg des Trägers, darunter der waagrechte Schnitt durch das Blech.
Das Blech liegt in der Ansicht vorn. Gerechnet wird hier nichts.

ACHSEN:
x wie in der Form: 0 an der Fläche, an der das Blech angeschweisst ist, zum
Träger hin. In der Ansicht 0 an der Achse des Trägers, im Schnitt 0 in der
Mitte seines Stegs.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List

from opencivil.core.sprache import T
from opencivil.verbindungen.zeichnung import Mass, Punkt, Rolle, Sicht, umriss

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.fahnenblech import Form
    from opencivil.verbindungen.arten.traegerende import Traegerende

#: Der Radius der Ecke einer Ausklinkung, nur fürs Bild, mm.
ECKRADIUS = 10.0

#: Wie weit der Träger über das Blech hinaus und das tragende Bauteil über den Träger steht, mm.
UEBERSTAND = 70.0

#: Kopf und Mutter einer Schraube, als Teile ihres Durchmessers: Breite und Dicke, nur fürs Bild.
KOPF, KOPFDICKE = 1.6, 0.7


def bild(f: "Form") -> List[Sicht]:
    """Die Ansicht und darunter der Schnitt."""
    return [_ansicht(f), _schnitt(f)]


def _ende(f: "Form") -> float:
    """Wo der Träger im Bild abbricht."""
    return max(f.b_p, f.g + f.ende.laenge) * 1e3 + UEBERSTAND


def traeger_von_der_seite(s: Sicht, traeger: "Traegerende", x: float, ende: float) -> None:
    """Der Träger ab ``x`` in der Ansicht, mit seinen Flanschen und seiner Ausklinkung, mm."""
    mm = 1e3
    h, t_f = traeger.h * mm, traeger.profil.masse["t_f"]
    bis = x + traeger.laenge * mm
    rand: List[Punkt] = []
    kanten = []
    for seite, tiefe in ((1.0, traeger.oben), (-1.0, traeger.unten)):
        aussen, flansch = seite * h / 2.0, seite * (h / 2.0 - t_f)
        ecke = [(x, aussen)]
        if tiefe is not None:
            innen = seite * (h / 2.0 - tiefe * mm)
            bogen = [(bis - ECKRADIUS * (1.0 - math.sin(w)),
                      innen + seite * ECKRADIUS * (1.0 - math.cos(w)))
                     for w in (i * math.pi / 8.0 for i in range(5))]
            ecke = [(x, innen), *bogen, (bis, aussen)]
        rand += [*ecke, (ende, aussen)] if seite > 0.0 else [(ende, aussen), *reversed(ecke)]
        kanten.append(((x if tiefe is None else bis, flansch), (ende, flansch)))
    s.flaeche(Rolle.TRAEGER, rand)
    for von, nach in kanten:
        s.linie(Rolle.KANTE, von, nach)
    s.linie(Rolle.ACHSE, (x, 0.0), (ende, 0.0))


def _schrauben_x(f: "Form") -> List[float]:
    return sorted({round((f.z + x) * 1e3, 6) for x, _ in f.bild.punkte()})


def _ansicht(f: "Form") -> Sicht:
    from opencivil.verbindungen.arten.fahnenblech import Anschluss

    mm = 1e3
    s = Sicht(T("Ansicht"))
    t, h, g, ende = f.tragend.masse, f.h * mm, f.g * mm, _ende(f)
    oben = h / 2.0 - f.oben * mm
    unten, h_p = oben - f.h_p * mm, f.h_p * mm

    # Das tragende Bauteil: der Hauptträger geschnitten, die Stütze von der Seite.
    hoch = h / 2.0 + UEBERSTAND
    vor = (t["b"] - t["t_w"]) / 2.0
    if f.anschluss is Anschluss.TRAEGERSTEG:
        # Ausgeklinkt sind beide Träger oben bündig, sonst liegt der Hauptträger um das Blech.
        mitte = (h - t["h"]) / 2.0 if f.ende.ausgeklinkt else (oben + unten) / 2.0
        s.flaeche(Rolle.TRAGEND, umriss(f.tragend.name, -t["t_w"] / 2.0, mitte))
    elif f.anschluss is Anschluss.STUETZENSTEG:
        s.rechteck(Rolle.TRAGEND, (-t["t_w"], 0.0), (-hoch, hoch))
        for x in (-t["t_w"] - vor, vor):
            s.linie(Rolle.VERDECKT, (x, -hoch), (x, hoch))
    else:
        s.rechteck(Rolle.TRAGEND, (-t["h"], 0.0), (-hoch, hoch))
        for x in (-t["h"] + t["t_f"], -t["t_f"]):
            s.linie(Rolle.KANTE, (x, -hoch), (x, hoch))

    # Der Träger, dann davor das Blech mit seiner Naht und den Schrauben.
    traeger_von_der_seite(s, f.ende, g, ende)
    s.rechteck(Rolle.BLECH, (0.0, f.b_p * mm), (unten, oben))
    s.rechteck(Rolle.NAHT, (0.0, f.a * mm * math.sqrt(2.0)), (unten, oben))
    mitte = (oben + unten) / 2.0
    for x, z in f.bild.punkte():
        s.kreis(Rolle.SCHRAUBE, (f.z * mm + x * mm, mitte + z * mm), f.schraube.d * mm / 2.0)

    # Die Masse: lotrecht rechts, waagrecht darunter.
    klein = {k: v * mm for k, v in f.zu_klein().items()}
    reihe = oben - f.e_1 * mm
    s.masse += [Mass("e_1", oben, reihe, True, 0, klein.get("e_1")),
                Mass("p_1", reihe, reihe - f.bild.p_1 * mm, True, 0, klein.get("p_1")),
                Mass("h_p", unten, unten + h_p, True, 1)]
    x = _schrauben_x(f)
    zwei = len(x) > 1
    # Nebeneinander liegende Masse in verschiedenen Stufen: ihre Zahlen sind breiter als sie.
    s.masse += [Mass("g", 0.0, g, False, 2), Mass("e_T", g, x[0], False, 0, klein.get("e_T"))]
    if zwei:
        s.masse.append(Mass("p_2", x[0], x[1], False, 1, klein.get("p_2")))
    s.masse += [Mass("e_2", x[-1], f.b_p * mm, False, 0 if zwei else 1, klein.get("e_2")),
                Mass("z", 0.0, f.z * mm, False, 3)]
    if f.ende.ausgeklinkt:
        s.masse.append(Mass("l_A", g, g + f.ende.laenge * mm, False, 4))
    return s


def _schnitt(f: "Form") -> Sicht:
    from opencivil.verbindungen.arten.fahnenblech import Anschluss

    mm = 1e3
    s = Sicht(T("Schnitt durch das Blech"))
    t, b, ende = f.tragend.masse, f.traeger.masse["b"], _ende(f)
    if f.anschluss is Anschluss.STUETZENFLANSCH:
        s.flaeche(Rolle.TRAGEND, umriss(f.tragend.name, -t["h"] / 2.0, 0.0, 90))
    elif f.anschluss is Anschluss.STUETZENSTEG:
        s.flaeche(Rolle.TRAGEND, umriss(f.tragend.name, -t["t_w"] / 2.0, 0.0))
    else:
        breit, vor = b / 2.0 + UEBERSTAND / 2.0, (t["b"] - t["t_w"]) / 2.0
        s.rechteck(Rolle.TRAGEND, (-t["t_w"], 0.0), (-breit, breit))
        for x in (-t["t_w"] - vor, vor):
            s.linie(Rolle.VERDECKT, (x, -breit), (x, breit))

    # Unter dem Schnitt der Flansch des Trägers, geschnitten sein Steg, daneben das Blech.
    g, w = f.g * mm, f.t_w * mm / 2.0
    s.linie(Rolle.VERDECKT, (ende, -b / 2.0), (g, -b / 2.0), (g, b / 2.0), (ende, b / 2.0))
    s.rechteck(Rolle.TRAEGER, (g, ende), (-w, w))
    y0, y1 = -w - f.t * mm, -w
    s.rechteck(Rolle.BLECH, (0.0, f.b_p * mm), (y0, y1))
    schenkel = f.a * mm * math.sqrt(2.0)
    for y, dy in ((y0, -schenkel), (y1, schenkel)):
        s.flaeche(Rolle.NAHT, [(0.0, y), (schenkel, y), (0.0, y + dy)])
    d = f.schraube.d * mm
    for x in _schrauben_x(f):
        s.rechteck(Rolle.SCHRAUBE, (x - d / 2.0, x + d / 2.0), (y0 - KOPFDICKE * d, w + KOPFDICKE * d))
        for y in (y0 - KOPFDICKE * d, w):
            s.rechteck(Rolle.SCHRAUBE, (x - KOPF * d / 2.0, x + KOPF * d / 2.0),
                       (y, y + KOPFDICKE * d))
    return s
