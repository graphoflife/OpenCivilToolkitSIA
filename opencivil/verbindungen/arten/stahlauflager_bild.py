"""
opencivil/verbindungen/arten/stahlauflager_bild.py -- Ansicht und Grundriss eines Stahlträgers auf Beton.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.stahlauflager.Form` das Bild in
den Wörtern von :mod:`opencivil.verbindungen.zeichnung`: oben die Ansicht,
darunter der Grundriss mit der Fläche, die unter der Platte drückt -- sobald
gerechnet ist, wie breit sie ist. Gerechnet wird hier nichts.

ACHSEN:
In mm; x längs des Trägers, 0 am hinteren Rand der Lagerplatte, das Feld
rechts. Die Oberfläche des Betons liegt auf der Höhe null.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Mass, Rolle, Sicht, umriss

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.stahlauflager import Form

#: Wie weit der Träger vor den Beton, wie weit der Beton neben die Platte und wie tief er unter sie
#: gezeichnet ist, höchstens, mm.
WEITER, DANEBEN, DARUNTER = 200.0, 150.0, 250.0


def _beton(f: "Form") -> Tuple[Tuple[float, float], float, float]:
    """Der Beton längs des Trägers, halb so breit und so tief, wie er gezeichnet ist."""
    vorn = (f.l_p + f.a_R) * 1e3
    return ((vorn - f.d * 1e3, vorn), min(f.B * 1e3 / 2.0, f.b_p * 1e3 / 2.0 + DANEBEN),
            min(f.H * 1e3, DARUNTER))


def _traeger(f: "Form") -> Tuple[Tuple[float, float], float]:
    """Von wo bis wo der Träger gezeichnet ist, und die Höhe seiner Unterkante."""
    return (-f.ue * 1e3, (f.l_p + f.a_R) * 1e3 + WEITER), (f.t_m + f.t) * 1e3


def bild(f: "Form") -> List[Sicht]:
    """Die Ansicht und darunter der Grundriss."""
    m, l_p, b_p, t_m = f.traeger.masse, f.l_p * 1e3, f.b_p * 1e3, f.t_m * 1e3
    beton, quer, tief = _beton(f)
    laengs, unten = _traeger(f)

    ansicht = Sicht(T("Ansicht"))
    ansicht.rechteck(Rolle.BETON, beton, (-tief, 0.0))
    ansicht.rechteck(Rolle.MOERTEL, (0.0, l_p), (0.0, t_m))
    ansicht.rechteck(Rolle.BLECH, (0.0, l_p), (t_m, unten))
    ansicht.rechteck(Rolle.TRAEGER, laengs, (unten, unten + m["h"]))
    for z in (m["t_f"], m["h"] - m["t_f"]):
        ansicht.linie(Rolle.KANTE, (laengs[0], unten + z), (laengs[1], unten + z))
    ansicht.masse = [Mass("t", t_m, unten, True, 0), Mass("t_m", 0.0, t_m, True, 1),
                     Mass("l_p", 0.0, l_p, False), Mass("d", *beton, False, 1),
                     *([Mass("a_R", l_p, beton[1], False)] if f.a_R else []),
                     *([Mass("ü", laengs[0], 0.0, False)] if f.ue else [])]

    grundriss = Sicht(T("Grundriss") if f.b_eff is None else T("Grundriss, mit der Fläche, die drückt"))
    grundriss.rechteck(Rolle.BETON, beton, (-quer, quer))
    grundriss.rechteck(Rolle.BLECH, (0.0, l_p), (-b_p / 2.0, b_p / 2.0))
    if f.b_eff is not None:
        halb = f.b_eff * 1e3 / 2.0
        grundriss.rechteck(Rolle.WIRKSAM, (l_p - f.l_eff * 1e3, l_p), (-halb, halb))
    for y in (-m["b"] / 2.0, -m["t_w"] / 2.0, m["t_w"] / 2.0, m["b"] / 2.0):
        grundriss.linie(Rolle.VERDECKT, (laengs[0], y), (laengs[1], y))
    grundriss.masse = [Mass("b_p", -b_p / 2.0, b_p / 2.0, True)]
    return [ansicht, grundriss]


def raum(f: "Form") -> Raumbild:
    r, l_p, b_p, t_m = Raumbild(), f.l_p * 1e3, f.b_p * 1e3 / 2.0, f.t_m * 1e3
    beton, quer, tief = _beton(f)
    laengs, unten = _traeger(f)
    r.quader(Rolle.BETON, beton, (-quer, quer), (-tief, 0.0))
    r.quader(Rolle.MOERTEL, (0.0, l_p), (-b_p, b_p), (0.0, t_m))
    r.quader(Rolle.BLECH, (0.0, l_p), (-b_p, b_p), (t_m, unten))
    r.laengs(Rolle.TRAEGER, umriss(f.traeger.name, 0.0, unten + f.traeger.masse["h"] / 2.0), laengs)
    return r
