"""
opencivil/verbindungen/arten/schlitzblech_bild.py -- Ansicht und Schnitt eines Holzes an Blechen.

VERANTWORTUNG:
Aus dem :class:`~opencivil.verbindungen.arten.holzende.Holzende` das Bild in
den Wörtern von :mod:`opencivil.verbindungen.zeichnung`: oben die Ansicht von
der Seite, darunter der waagrechte Schnitt durch eine Reihe Stifte. Bleche in
Schlitzen (:func:`bild`) sind in der Ansicht verdeckt, Bleche aussen
(:func:`bild_aussen`) verdecken das Holz. Gerechnet wird hier nichts.

ACHSEN:
x wie in der Form: 0 am Gelenk, in das Holz hinein. In der Ansicht 0 an der
Achse des Holzes, im Schnitt 0 in der Mitte seiner Breite.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from opencivil.core.sprache import T
from opencivil.verbindungen.zeichnung import Mass, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.aussenbleche import Form as Aussenform
    from opencivil.verbindungen.arten.holzende import Holzende
    from opencivil.verbindungen.arten.schlitzblech import Form

#: Wie weit das Holz hinter den Blechen und die Bleche vor dem Gelenk weitergehen, mm.
UEBERSTAND, VORNE = 70.0, 30.0

#: Wie weit ein Bolzen im Schnitt über Blech und Mutter hinausreicht, mal seinem Durchmesser.
MUTTER = 1.4


def bild(f: "Form") -> List[Sicht]:
    """Die Ansicht und darunter der Schnitt."""
    return [_ansicht(f, vorne=False), _schnitt(f)]


def bild_aussen(f: "Aussenform") -> List[Sicht]:
    """Dasselbe mit den Blechen aussen."""
    return [_ansicht(f, vorne=True), _schnitt_aussen(f)]


def _lagen(f: "Holzende"):
    """In mm: das Hirnholz, die Spalten, das Ende der Bleche, das des Holzes im Bild."""
    u, x_1 = f.u * 1e3, (f.u + f.a_3) * 1e3
    spalten = [x_1 + i * f.bild.p_2 * 1e3 for i in range(f.bild.spalten)]
    ende = spalten[-1] + f.e_x * 1e3
    return u, spalten, ende, max(ende, spalten[-1]) + UEBERSTAND


def _ansicht(f: "Holzende", vorne: bool) -> Sicht:
    """Von der Seite -- ``vorne``: das Blech liegt vor dem Holz."""
    mm = 1e3
    s = Sicht(T("Ansicht"))
    u, spalten, ende, weit = _lagen(f)
    h, mitte, halb = f.h * mm / 2.0, f.versatz * mm, f.h_p * mm / 2.0
    if vorne:
        s.rechteck(Rolle.HOLZ, (u, weit), (-h, h))
        s.rechteck(Rolle.BLECH, (-VORNE, ende), (mitte - halb, mitte + halb))
    else:
        s.rechteck(Rolle.BLECH, (-VORNE, u), (mitte - halb, mitte + halb))
        s.rechteck(Rolle.HOLZ, (u, weit), (-h, h))
    s.linie(Rolle.ACHSE, (-VORNE, 0.0), (weit, 0.0))
    s.linie(Rolle.ACHSE, (0.0, -h), (0.0, h))
    if vorne:
        s.linie(Rolle.VERDECKT, (u, mitte + halb), (u, mitte - halb))
    else:
        s.linie(Rolle.VERDECKT, (u, mitte + halb), (ende, mitte + halb), (ende, mitte - halb),
                (u, mitte - halb))
    r = f.stift.d * mm / 2.0
    reihen = [mitte + f.bild.hoehe * mm / 2.0 - j * f.bild.p_1 * mm for j in range(f.bild.reihen)]
    for x in spalten:
        for z in reihen:
            s.kreis(Rolle.SCHRAUBE, (x, z), r)

    # Die Masse: lotrecht rechts, waagrecht darunter.
    klein = {k: v * mm for k, v in f.zu_klein().items()}
    s.masse.append(Mass("a_o", h, reihen[0], True, 0, klein.get("a_o")))
    if len(reihen) > 1:
        s.masse.append(Mass("a_2", reihen[0], reihen[1], True, 0, klein.get("a_2")))
    s.masse += [Mass("a_u", reihen[-1], -h, True, 0, klein.get("a_u")),
                Mass("h", -h, h, True, 1),
                Mass("u", 0.0, u, False, 1),
                Mass("a_3", u, spalten[0], False, 0, klein.get("a_3"))]
    if len(spalten) > 1:
        s.masse.append(Mass("a_1", spalten[0], spalten[1], False, 1, klein.get("a_1")))
    s.masse += [Mass("e_x", spalten[-1], ende, False, 0, klein.get("e_x")),
                Mass("z", 0.0, f.z * mm, False, 2)]
    return s


def _schnitt(f: "Form") -> Sicht:
    mm = 1e3
    s = Sicht(T("Schnitt durch die Stabdübel"))
    u, spalten, ende, weit = _lagen(f)
    b, t, schlitz, d = f.b * mm / 2.0, f.t * mm / 2.0, f.s * mm / 2.0, f.stift.d * mm / 2.0
    s.rechteck(Rolle.HOLZ, (u, weit), (-b, b))
    for y in (y * mm for y in f.blech_x):
        s.rechteck(Rolle.SCHLITZ, (u, weit), (y - schlitz, y + schlitz))
        s.rechteck(Rolle.BLECH, (-VORNE, ende), (y - t, y + t))
    for x in spalten:
        s.rechteck(Rolle.SCHRAUBE, (x - d, x + d), (-b, b))
    s.linie(Rolle.ACHSE, (0.0, -b), (0.0, b))
    s.masse.append(Mass("t_1", b, b - f.lagen.t_1 * mm, True, 0))
    if f.lagen.bleche > 1:
        oben = b - f.lagen.t_1 * mm - 2.0 * schlitz
        s.masse.append(Mass("t_2", oben, oben - f.lagen.t_2 * mm, True, 0))
    s.masse.append(Mass("b", -b, b, True, 1))
    return s


def _schnitt_aussen(f: "Aussenform") -> Sicht:
    mm = 1e3
    s = Sicht(T("Schnitt durch die Bolzen"))
    u, spalten, ende, weit = _lagen(f)
    b, t, d = f.b * mm / 2.0, f.t * mm, f.stift.d * mm / 2.0
    s.rechteck(Rolle.HOLZ, (u, weit), (-b, b))
    s.rechteck(Rolle.BLECH, (-VORNE, ende), (b, b + t))
    s.rechteck(Rolle.BLECH, (-VORNE, ende), (-b - t, -b))
    lang = b + t + 2.0 * d * MUTTER
    for x in spalten:
        s.rechteck(Rolle.SCHRAUBE, (x - d, x + d), (-lang, lang))
    s.linie(Rolle.ACHSE, (0.0, -b), (0.0, b))
    s.masse += [Mass("t", b + t, b, True, 0), Mass("b", -b, b, True, 1)]
    return s
