"""
opencivil/verbindungen/arten/stuetzenfuss_bild.py -- Ansicht und Grundriss eines Stützenfusses.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.stuetzenfuss.Form` das Bild in
den Wörtern von :mod:`opencivil.verbindungen.zeichnung`: oben die Ansicht mit
Platte, Mörtel, Beton und Knagge, darunter der Grundriss mit der Fläche, die
unter der Platte drückt -- sobald gerechnet ist, wie weit sie reicht.
Gerechnet wird hier nichts.

ACHSEN:
x in der Richtung der Querkraft, 0 in der Achse der Stütze. In der Ansicht 0
an der Oberfläche des Betons, im Grundriss in der Achse.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, Callable, List, Sequence

from opencivil.core.sprache import T
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Mass, Punkt, Rolle, Sicht, umriss

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.stuetzenfuss import Form

#: Wie hoch die Stütze über die Platte, wie weit der Beton neben sie und wie tief er unter die
#: Knagge reicht, höchstens, mm.
HOCH, DANEBEN, DARUNTER = 130.0, 90.0, 60.0


def bild(f: "Form") -> List[Sicht]:
    """Die Ansicht und darunter der Grundriss."""
    return [ansicht(f), grundriss(f, _wirksam)]


def _in_v(f: "Form", laengs_des_stegs: float, quer: float):
    """Zwei Masse, das erste in der Richtung von V."""
    return (laengs_des_stegs, quer) if f.laengs else (quer, laengs_des_stegs)


def _beton_x(f: "Form") -> float:
    """Wie weit der Beton im Bild neben die Achse reicht, in der Richtung von V."""
    platte, beton = _in_v(f, f.h_p, f.b_p)[0] * 1e3, _in_v(f, f.L, f.B)[0] * 1e3
    return min(beton / 2.0, platte / 2.0 + DANEBEN)


def _tief(f: "Form") -> float:
    """Wie tief der Beton im Bild unter die Fuge reicht."""
    return min(f.H * 1e3, max(DARUNTER * 2.0, (f.h_n if f.knagge else 0.0) * 1e3 + DARUNTER))


def ansicht(f: "Form") -> Sicht:
    mm = 1e3
    s = Sicht(T("Ansicht, in der Richtung von V"))
    m = f.stuetze.masse
    x_b, x_p = _beton_x(f), _in_v(f, f.h_p, f.b_p)[0] * mm / 2.0
    x_s = _in_v(f, m["h"], m["b"])[0] / 2.0
    unten, oben = f.t_m * mm, (f.t_m + f.t) * mm
    tief = _tief(f)
    s.rechteck(Rolle.BETON, (-x_b, x_b), (-tief, 0.0))
    if f.knagge is not None:
        k = f.knagge.masse
        s.rechteck(Rolle.TRAGEND, (-k["h"] / 2.0, k["h"] / 2.0), (-f.h_n * mm, unten))
        for x in (k["t_f"] - k["h"] / 2.0, k["h"] / 2.0 - k["t_f"]):
            s.linie(Rolle.KANTE, (x, -f.h_n * mm), (x, unten))
    _moertel(f, s, x_p, unten)
    s.rechteck(Rolle.BLECH, (-x_p, x_p), (unten, oben))
    s.rechteck(Rolle.TRAEGER, (-x_s, x_s), (oben, oben + HOCH))
    # Von der Seite sieht man die Flansche, von vorn liegt der Steg hinter dem Flansch.
    x_i = x_s - m["t_f"] if f.laengs else m["t_w"] / 2.0
    for x in (-x_i, x_i):
        s.linie(Rolle.KANTE if f.laengs else Rolle.VERDECKT, (x, oben), (x, oben + HOCH))
    s.linie(Rolle.ACHSE, (0.0, -tief), (0.0, oben + HOCH))
    _naehte(s, x_s, oben, f.a * mm)
    if f.knagge is not None:
        _naehte(s, f.knagge.masse["h"] / 2.0, unten, -f.a_K * mm)
    s.masse += [Mass("t", unten, oben, True, 0), Mass("t_m", 0.0, unten, True, 1)]
    if f.knagge is not None:
        s.masse.append(Mass("h_n", -f.h_n * mm, 0.0, True, 0))
        s.masse.append(Mass("l_K", -f.h_n * mm, unten, True, 2))
    return s


def _naehte(s: Sicht, x: float, y: float, a: float) -> None:
    """Die Kehlnähte beidseits eines Profils, bei negativem ``a`` unter der Platte."""
    schenkel = abs(a) * math.sqrt(2.0)
    for seite in (-1.0, 1.0):
        s.flaeche(Rolle.NAHT, [(seite * x, y), (seite * (x + schenkel), y),
                               (seite * x, y + math.copysign(schenkel, a))])


def _moertel(f: "Form", s: Sicht, x_p: float, unten: float) -> None:
    """Die Fuge unter der Platte, mit einer Lücke für die Knagge, die durch sie geht."""
    if f.knagge is None:
        s.rechteck(Rolle.MOERTEL, (-x_p, x_p), (0.0, unten))
        return
    x_k = f.knagge.masse["h"] / 2.0
    for seite in ((-x_p, -x_k), (x_k, x_p)):
        s.rechteck(Rolle.MOERTEL, seite, (0.0, unten))


def grundriss(f: "Form", wirksam: Callable[["Form"], Sequence[Sequence[Punkt]]]) -> Sicht:
    mm = 1e3
    s = Sicht(T("Grundriss") if f.c is None else T("Grundriss, mit der Fläche, die drückt"))
    x_p, y_p = (v * mm / 2.0 for v in _in_v(f, f.h_p, f.b_p))
    y_b = min(_in_v(f, f.L, f.B)[1] * mm / 2.0, y_p + DANEBEN / 2.0)
    s.rechteck(Rolle.BETON, (-_beton_x(f), _beton_x(f)), (-y_b, y_b))
    s.rechteck(Rolle.BLECH, (-x_p, x_p), (-y_p, y_p))
    if f.c is not None:
        for punkte in wirksam(f):
            s.flaeche(Rolle.WIRKSAM, punkte)
    s.flaeche(Rolle.TRAEGER, umriss(f.stuetze.name, 0.0, 0.0, 90 if f.laengs else 0))
    if f.knagge is not None:
        punkte = umriss(f.knagge.name, 0.0, 0.0, 90)
        s.linie(Rolle.VERDECKT, *punkte, punkte[0])

    klein = {k: v * mm for k, v in f.zu_klein().items()}
    laengs, quer = _in_v(f, "h_p", "b_p")
    s.masse += [Mass(quer, -y_p, y_p, True, 0, klein.get(quer)),
                Mass(laengs, -x_p, x_p, False, 0, klein.get(laengs))]
    return s


def _wirksam(f: "Form") -> List[List[Punkt]]:
    """Der Umriss der wirksamen Fläche, ein breites I."""
    a = f.aufstand(f.c)
    u_s, u = a.l_s / 2.0 * 1e3, (a.l_s / 2.0 + a.d_f) * 1e3
    v_s, v = a.b_s / 2.0 * 1e3, a.b_f / 2.0 * 1e3
    viertel = [(u, -v), (u, v), (u_s, v), (u_s, v_s)]
    punkte = [*viertel, *((-x, y) for x, y in reversed(viertel[1:])),
              (-u, -v), (-u_s, -v), (-u_s, -v_s), (u_s, -v_s), (u_s, -v)]
    return [punkte if f.laengs else [(y, x) for x, y in punkte]]


def raum(f: "Form") -> Raumbild:
    mm, r = 1e3, Raumbild()
    x_b, (x_p, y_p) = _beton_x(f), (v * mm / 2.0 for v in _in_v(f, f.h_p, f.b_p))
    y_b = min(_in_v(f, f.L, f.B)[1] * mm / 2.0, y_p + DANEBEN)
    unten, oben = f.t_m * mm, (f.t_m + f.t) * mm
    r.quader(Rolle.BETON, (-x_b, x_b), (-y_b, y_b), (-_tief(f), 0.0))
    r.quader(Rolle.MOERTEL, (-x_p, x_p), (-y_p, y_p), (0.0, unten))
    r.quader(Rolle.BLECH, (-x_p, x_p), (-y_p, y_p), (unten, oben))
    r.hoch(Rolle.TRAEGER, umriss(f.stuetze.name, 0.0, 0.0, 90 if f.laengs else 0), (oben, oben + HOCH))
    profile = [(f.stuetze.masse, f.laengs, oben, f.a * mm)]
    if f.knagge is not None:
        r.hoch(Rolle.TRAGEND, umriss(f.knagge.name, 0.0, 0.0, 90), (-f.h_n * mm, unten))
        profile.append((f.knagge.masse, True, unten, -f.a_K * mm))
    for m, laengs, z, a in profile:
        # Gezeichnet sind die Nähte aussen an den Flanschen.
        schenkel, halb, breit = abs(a) * math.sqrt(2.0), m["h"] / 2.0, m["b"] / 2.0
        for seite in (-1.0, 1.0):
            naht = [(seite * halb, -breit), (0.0, 2.0 * breit), (seite * schenkel, 0.0)]
            (x, y), (dx, dy), (sx, sy) = naht if laengs else [(q, p) for p, q in naht]
            r.naht((x, y, z), (dx, dy, 0.0), (sx, sy, 0.0), (0.0, 0.0, math.copysign(schenkel, a)))
    return r
