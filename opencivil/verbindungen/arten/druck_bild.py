"""
opencivil/verbindungen/arten/druck_bild.py -- Ansicht und Schnitt, wo Holz auf Holz drückt.

VERANTWORTUNG:
Aus den Formen von :mod:`.schwelle`, :mod:`.holzauflager` und :mod:`.versatz` das
Bild in den Wörtern von :mod:`opencivil.verbindungen.zeichnung`: oben die Ansicht, darunter
der Schnitt durch die Fuge. Gerechnet wird hier nichts.

ACHSEN:
In mm. Die Fuge liegt auf der Höhe null.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.raumbild import Raumbild, Spanne
from opencivil.verbindungen.zeichnung import Mass, Punkt, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten import holzauflager, schwelle as _schwelle, versatz as _versatz

#: Wie weit ein Holz weitergezeichnet ist, das weitergeht, mal seiner Höhe.
WEITER = 1.2

#: Wie dick die Fläche gezeichnet ist, die drückt, mm.
FUGE = 6.0


def _fuge(s: Sicht, von: float, bis: float) -> None:
    s.rechteck(Rolle.WIRKSAM, (von, bis), (-FUGE / 2.0, FUGE / 2.0))


def schwelle(f: "_schwelle.Form") -> List[Sicht]:
    mm = 1e3
    b, h, b_2, h_2, v_l, v_r = (x * mm for x in (f.b, f.h, f.b_2, f.h_2, f.v_l, f.v_r))
    hoch = WEITER * h
    ansicht = Sicht(T("Ansicht"))
    ansicht.rechteck(Rolle.LASCHE, (-h / 2.0 - v_l, h / 2.0 + v_r), (-h_2, 0.0))
    ansicht.rechteck(Rolle.HOLZ, (-h / 2.0, h / 2.0), (0.0, hoch))
    _fuge(ansicht, -h / 2.0, h / 2.0)
    ansicht.linie(Rolle.ACHSE, (0.0, -h_2), (0.0, hoch))
    ansicht.masse = [Mass("h_2", -h_2, 0.0, True), Mass("h", -h / 2.0, h / 2.0, False),
                     *([Mass("v_l", -h / 2.0 - v_l, -h / 2.0, False)] if v_l else []),
                     *([Mass("v_r", h / 2.0, h / 2.0 + v_r, False)] if v_r else [])]
    schnitt = Sicht(T("Schnitt quer zur Schwelle"))
    schnitt.rechteck(Rolle.LASCHE, (-b_2 / 2.0, b_2 / 2.0), (-h_2, 0.0))
    schnitt.rechteck(Rolle.HOLZ, (-b / 2.0, b / 2.0), (0.0, hoch))
    _fuge(schnitt, -f.b_K * mm / 2.0, f.b_K * mm / 2.0)
    schnitt.masse = [Mass("b_2", -b_2 / 2.0, b_2 / 2.0, False), Mass("b", -b / 2.0, b / 2.0, False, 1)]
    return [ansicht, schnitt]


def _traeger(f: "holzauflager.Form") -> List[Punkt]:
    """Der Träger von der Seite, mit seiner Ausklinkung."""
    h, l, ue, dh, s = (x * 1e3 for x in (f.h, f.l, f.ue, f.dh, f.s))
    ende, ecke = l + s + WEITER * h, l + s
    if f.kerbe is None:
        return [(-ue, 0.0), (ende, 0.0), (ende, h), (-ue, h)]
    if f.kerbe.unten:
        return [(-ue, 0.0), (ecke, 0.0), (ecke, -dh), (ende, -dh), (ende, h - dh), (-ue, h - dh)]
    return [(-ue, 0.0), (ende, 0.0), (ende, h), (ecke, h), (ecke, h - dh), (-ue, h - dh)]


def auflager(f: "holzauflager.Form") -> List[Sicht]:
    mm = 1e3
    b, h, l, ue, dh, s = (x * mm for x in (f.b, f.h, f.l, f.ue, f.dh, f.s))
    ecke, kerbe = l + s, f.kerbe
    unterzug = f.b_S is None
    tief = f.h_2 * mm if unterzug else WEITER * h
    # Mit einer Ausklinkung unten hängt der Rest des Trägers unter die Fuge.
    unten = -dh if kerbe and kerbe.unten else 0.0
    oben = unten + h

    ansicht = Sicht(T("Ansicht"))
    # Der Unterzug darf breiter sein als das Auflager: der Rest steht unter dem Überstand vor.
    breit = f.b_2 * mm if unterzug else l
    ansicht.rechteck(Rolle.LASCHE, (l - breit, l), (-tief, 0.0))
    ansicht.flaeche(Rolle.HOLZ, _traeger(f))
    _fuge(ansicht, 0.0, l)
    # ü und s sind kurz: eine Reihe tiefer liegen ihre Zahlen nicht auf der von l.
    ansicht.masse = [Mass("h", unten, oben, True, 1 if kerbe else 0),
                     Mass("l", 0.0, l, False), *([Mass("ü", -ue, 0.0, False, 1)] if ue else [])]
    if kerbe:
        ansicht.masse.append(Mass("Δh", unten, 0.0, True) if kerbe.unten else
                             Mass("Δh", h - dh, h, True))
        if s:
            ansicht.masse.append(Mass("s", l, ecke, False, 1))
    if unterzug:
        ansicht.masse.append(Mass("h_2", -tief, 0.0, True, 2 if kerbe else 0))

    schnitt = Sicht(T("Schnitt quer zum Träger"))
    if unterzug:
        v_l, v_r = f.v_l * mm, f.v_r * mm
        schnitt.rechteck(Rolle.LASCHE, (-b / 2.0 - v_l, b / 2.0 + v_r), (-tief, 0.0))
        schnitt.masse = [*([Mass("v_l", -b / 2.0 - v_l, -b / 2.0, False)] if v_l else []),
                         *([Mass("v_r", b / 2.0, b / 2.0 + v_r, False)] if v_r else [])]
    else:
        b_S = f.b_S * mm
        schnitt.rechteck(Rolle.LASCHE, (-b_S / 2.0, b_S / 2.0), (-tief, 0.0))
        schnitt.masse = [Mass("b_S", -b_S / 2.0, b_S / 2.0, False, 1)]
    schnitt.rechteck(Rolle.HOLZ, (-b / 2.0, b / 2.0), (0.0, h - dh))
    _fuge(schnitt, -f.b_K * mm / 2.0, f.b_K * mm / 2.0)
    schnitt.masse.append(Mass("b", -b / 2.0, b / 2.0, False))
    return [ansicht, schnitt]


def _stirn(s: Sicht, von: Tuple[float, float], bis: Tuple[float, float]) -> None:
    """Eine schräge Fläche, die drückt, als Streifen."""
    lang = math.dist(von, bis)
    quer = [(von[1] - bis[1]) / lang * FUGE / 2.0, (bis[0] - von[0]) / lang * FUGE / 2.0]
    s.flaeche(Rolle.WIRKSAM, [(x + v * quer[0], y + v * quer[1])
                              for (x, y), v in ((von, 1), (bis, 1), (bis, -1), (von, -1))])


def _einschnitt(f: "_versatz.Form") -> Tuple[List[Punkt], List[Punkt]]:
    """Der Rand des Einschnitts von vorn nach hinten, und die ganze Strebe von der Seite."""
    mm, v, beta = 1e3, f.bausteine(), f.beta
    e = v.e * mm
    unten = [(0.0, 0.0), (v.t_1 * math.tan(beta / 2.0) * mm, -v.t_1 * mm)]
    if v.t_2 is not None:
        unten += [(e / 2.0, 0.0), (v.hinten * mm, -v.t_2 * mm)]
    unten.append((e, 0.0))
    dy = WEITER * f.h * mm
    dx = dy / math.tan(beta)
    return unten, [*unten, (e + dx, dy), (dx, dy)]


def versatz(f: "_versatz.Form") -> List[Sicht]:
    """Der Einschnitt beginnt bei null, die Oberkante des Gurts liegt auf null."""
    mm, v = 1e3, f.bausteine()
    b, b_2, h, a_v, e, beta = f.b * mm, f.b_2 * mm, f.h * mm, f.a_v * mm, v.e * mm, f.beta
    unten, strebe = _einschnitt(f)
    dx, dy = strebe[-1]

    ansicht = Sicht(T("Ansicht"))
    ansicht.rechteck(Rolle.LASCHE, (-a_v, e + WEITER * h), (-h, 0.0))
    ansicht.flaeche(Rolle.HOLZ, strebe)
    for i in range(0, len(unten) - 1, 2):
        _stirn(ansicht, unten[i], unten[i + 1])
    ansicht.linie(Rolle.ACHSE, (-a_v, -h / 2.0), (e + WEITER * h, -h / 2.0))
    # Die Achse der Strebe trifft die Oberkante in der Mitte ihrer Länge darauf.
    tief = h / 2.0 / math.tan(beta)
    ansicht.linie(Rolle.ACHSE, (e / 2.0 - tief, -h / 2.0), (e / 2.0 + dx, dy))
    tiefen = ("t_v",) if v.t_2 is None else ("t_1", "t_2")
    klein = {k: x * mm for k, x in f.zu_klein().items()}
    ansicht.masse = [Mass("a_v", -a_v, 0.0, False, mindestens=klein.get("a_v")),
                     Mass("h", -h, 0.0, True, len(tiefen)),
                     *(Mass(z, -t * mm, 0.0, True, i) for i, (z, t) in enumerate(zip(tiefen, v.tiefen)))]

    schnitt = Sicht(T("Schnitt quer zum Gurt"))
    schnitt.rechteck(Rolle.LASCHE, (-b_2 / 2.0, b_2 / 2.0), (-h, 0.0))
    schnitt.rechteck(Rolle.HOLZ, (-b / 2.0, b / 2.0), (-v.tiefst * mm, dy))
    schnitt.masse = [Mass("b_2", -b_2 / 2.0, b_2 / 2.0, False), Mass("b", -b / 2.0, b / 2.0, False, 1)]
    return [ansicht, schnitt]


def _druckt(r: Raumbild, x: Spanne, y: Spanne) -> None:
    """Die Fläche, die drückt, so weit vor dem Holz, dass man sie sieht."""
    r.quader(Rolle.WIRKSAM, (x[0] - 1.0, x[1] + 1.0), (y[0] - 1.0, y[1] + 1.0), (-FUGE / 2.0, FUGE / 2.0))


def schwelle_im_raum(f: "_schwelle.Form") -> Raumbild:
    mm, r = 1e3, Raumbild()
    b, h, b_2, b_K = (x * mm / 2.0 for x in (f.b, f.h, f.b_2, f.b_K))
    r.quader(Rolle.LASCHE, (-h - f.v_l * mm, h + f.v_r * mm), (-b_2, b_2), (-f.h_2 * mm, 0.0))
    r.quader(Rolle.HOLZ, (-h, h), (-b, b), (0.0, WEITER * f.h * mm))
    _druckt(r, (-h, h), (-b_K, b_K))
    return r


def auflager_im_raum(f: "holzauflager.Form") -> Raumbild:
    mm, r = 1e3, Raumbild()
    b, l, b_K = f.b * mm / 2.0, f.l * mm, f.b_K * mm / 2.0
    r.quer(Rolle.HOLZ, _traeger(f), (-b, b))
    if f.b_S is None:
        r.quader(Rolle.LASCHE, (l - f.b_2 * mm, l), (-b - f.v_l * mm, b + f.v_r * mm), (-f.h_2 * mm, 0.0))
    else:
        r.quader(Rolle.LASCHE, (0.0, l), (-f.b_S * mm / 2.0, f.b_S * mm / 2.0), (-WEITER * f.h * mm, 0.0))
    _druckt(r, (0.0, l), (-b_K, b_K))
    return r


def versatz_im_raum(f: "_versatz.Form") -> Raumbild:
    mm, r = 1e3, Raumbild()
    b, b_2, h, e = f.b * mm / 2.0, f.b_2 * mm / 2.0, f.h * mm, f.bausteine().e * mm
    unten, strebe = _einschnitt(f)
    von, bis = -f.a_v * mm, e + WEITER * h
    r.quer(Rolle.HOLZ, strebe, (-b, b))
    innen = min(b, b_2)
    r.quer(Rolle.LASCHE, [(von, -h), (bis, -h), (bis, 0.0), *reversed(unten), (von, 0.0)], (-innen, innen))
    if b_2 > b:
        # Neben der Strebe ist der Gurt nicht eingeschnitten.
        for seite in (-1.0, 1.0):
            r.quader(Rolle.LASCHE, (von, bis), (seite * b, seite * b_2), (-h, 0.0))
    return r
