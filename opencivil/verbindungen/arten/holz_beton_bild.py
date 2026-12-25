"""
opencivil/verbindungen/arten/holz_beton_bild.py -- Ansicht und Grundriss eines Holzes auf Beton.

VERANTWORTUNG:
Aus den Formen von :mod:`.holzstuetze` und :mod:`.schwellebeton` das Bild in
den Wörtern von :mod:`opencivil.verbindungen.zeichnung`: eine Stütze in Ansicht
und Grundriss, eine Schwelle im Schnitt und in der Ansicht mit ihren Ankern.
Ein Stützenschuh ist nicht gezeichnet: seine Form kennt nur sein Datenblatt.
Gerechnet wird hier nichts.

ACHSEN:
In mm. Die Oberfläche des Betons liegt auf der Höhe null.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from opencivil.core.sprache import T
from opencivil.verbindungen.raumbild import KOPF, KOPFDICKE, UEBER_ECK, Raumbild
from opencivil.verbindungen.zeichnung import Mass, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten import holzstuetze, schwellebeton

#: Wie weit ein Holz weitergezeichnet ist, das weitergeht, mal seiner Tiefe.
WEITER = 1.2

#: Wie weit der Beton neben und wie tief er unter das Holz gezeichnet ist, höchstens, mm.
DANEBEN, DARUNTER = 100.0, 150.0

#: Wie dick und wie lang im Beton ein Anker gezeichnet ist, mm.
ANKER, TIEF = 12.0, 100.0


def stuetze(f: "holzstuetze.Form") -> List[Sicht]:
    mm = 1e3
    b, h, b_p, h_p, t, t_m = (x * mm for x in (f.b, f.h, f.b_p, f.h_p, f.t, f.t_m))
    x_b, y_b = (min(beton * mm / 2.0, platte / 2.0 + DANEBEN) for beton, platte in ((f.L, h_p), (f.B, b_p)))
    fuss, tief, oben = t_m + t, min(f.H * mm, DARUNTER), t_m + t + WEITER * h
    ansicht = Sicht(T("Ansicht"))
    ansicht.rechteck(Rolle.BETON, (-x_b, x_b), (-tief, 0.0))
    ansicht.rechteck(Rolle.MOERTEL, (-h_p / 2.0, h_p / 2.0), (0.0, t_m))
    ansicht.rechteck(Rolle.BLECH, (-h_p / 2.0, h_p / 2.0), (t_m, fuss))
    ansicht.rechteck(Rolle.HOLZ, (-h / 2.0, h / 2.0), (fuss, oben))
    ansicht.linie(Rolle.ACHSE, (0.0, -tief), (0.0, oben))
    ansicht.masse = [Mass("h", -h / 2.0, h / 2.0, False), Mass("t", t_m, fuss, True),
                     Mass("t_m", 0.0, t_m, True, 1)]

    grundriss = Sicht(T("Grundriss") if f.c is None else T("Grundriss, mit der Fläche, die drückt"))
    grundriss.rechteck(Rolle.BETON, (-x_b, x_b), (-y_b, y_b))
    grundriss.rechteck(Rolle.BLECH, (-h_p / 2.0, h_p / 2.0), (-b_p / 2.0, b_p / 2.0))
    if f.c is not None:
        breit, lang = (x * mm for x in f.wirksam)
        grundriss.rechteck(Rolle.WIRKSAM, (-lang / 2.0, lang / 2.0), (-breit / 2.0, breit / 2.0))
    grundriss.rechteck(Rolle.HOLZ, (-h / 2.0, h / 2.0), (-b / 2.0, b / 2.0))
    klein = {k: x * mm for k, x in f.zu_klein().items()}
    grundriss.masse = [Mass("b", -b / 2.0, b / 2.0, True),
                       Mass("b_p", -b_p / 2.0, b_p / 2.0, True, 1, klein.get("b_p")),
                       Mass("h_p", -h_p / 2.0, h_p / 2.0, False, 0, klein.get("h_p"))]
    return [ansicht, grundriss]


def _anker(f: "schwellebeton.Form") -> List[float]:
    """Wo im Streifen l die Anker sitzen, mm -- keiner, wo Reibung hält."""
    n = max(1, int(f.l / f.s_A + 1e-6)) if f.s_A else 0
    return [(i - (n - 1) / 2.0) * f.s_A * 1e3 for i in range(n)]


def schwelle(f: "schwellebeton.Form") -> List[Sicht]:
    mm = 1e3
    l, b, h, t_m = (x * mm for x in (f.l, f.b, f.h, f.t_m))
    oben, x_b = t_m + h, b / 2.0 + DANEBEN
    reihe = _anker(f)

    schnitt = Sicht(T("Schnitt quer zur Schwelle"))
    schnitt.rechteck(Rolle.BETON, (-x_b, x_b), (-DARUNTER, 0.0))
    schnitt.masse = [Mass("b", -b / 2.0, b / 2.0, False), Mass("t_m", 0.0, t_m, True),
                     Mass("h", t_m, oben, True)]
    ansicht = Sicht(T("Ansicht, ein Streifen l"))
    ansicht.rechteck(Rolle.BETON, (-l / 2.0, l / 2.0), (-DARUNTER, 0.0))
    ansicht.masse = [Mass("l", -l / 2.0, l / 2.0, False, 1 if len(reihe) > 1 else 0)]
    if len(reihe) > 1:
        ansicht.masse.append(Mass("s_A", reihe[0], reihe[1], False))
    for sicht, halb, anker in ((schnitt, b / 2.0, reihe[:1] and [0.0]), (ansicht, l / 2.0, reihe)):
        sicht.rechteck(Rolle.MOERTEL, (-halb, halb), (0.0, t_m))
        sicht.rechteck(Rolle.HOLZ, (-halb, halb), (t_m, oben))
        for x in anker:
            sicht.rechteck(Rolle.SCHRAUBE, (x - ANKER / 2.0, x + ANKER / 2.0), (-TIEF, oben + ANKER))
    return [schnitt, ansicht]


def stuetze_im_raum(f: "holzstuetze.Form") -> Raumbild:
    mm, r = 1e3, Raumbild()
    b, h, b_p, h_p = (x * mm / 2.0 for x in (f.b, f.h, f.b_p, f.h_p))
    t_m, fuss = f.t_m * mm, (f.t_m + f.t) * mm
    x_b, y_b = min(f.L * mm / 2.0, h_p + DANEBEN), min(f.B * mm / 2.0, b_p + DANEBEN)
    r.quader(Rolle.BETON, (-x_b, x_b), (-y_b, y_b), (-min(f.H * mm, DARUNTER), 0.0))
    r.quader(Rolle.MOERTEL, (-h_p, h_p), (-b_p, b_p), (0.0, t_m))
    r.quader(Rolle.BLECH, (-h_p, h_p), (-b_p, b_p), (t_m, fuss))
    r.quader(Rolle.HOLZ, (-h, h), (-b, b), (fuss, fuss + WEITER * f.h * mm))
    return r


def schwelle_im_raum(f: "schwellebeton.Form") -> Raumbild:
    """Wie die Ansicht: x längs der Schwelle."""
    mm, r = 1e3, Raumbild()
    l, b, t_m = f.l * mm / 2.0, f.b * mm / 2.0, f.t_m * mm
    oben = t_m + f.h * mm
    r.quader(Rolle.BETON, (-l, l), (-b - DANEBEN, b + DANEBEN), (-DARUNTER, 0.0))
    r.quader(Rolle.MOERTEL, (-l, l), (-b, b), (0.0, t_m))
    r.quader(Rolle.HOLZ, (-l, l), (-b, b), (t_m, oben))
    for x in _anker(f):
        r.stift((x, 0.0, -TIEF), (x, 0.0, oben + ANKER), ANKER)
        r.stift((x, 0.0, oben), (x, 0.0, oben + ANKER * KOPFDICKE), ANKER * KOPF * UEBER_ECK, 6)
    return r
