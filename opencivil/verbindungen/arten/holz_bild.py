"""
opencivil/verbindungen/arten/holz_bild.py -- Ansicht und Schnitt eines Holzes mit Stiften.

VERANTWORTUNG:
Aus dem :class:`~opencivil.verbindungen.arten.holzende.Holzende` das Bild in
den Wörtern von :mod:`opencivil.verbindungen.zeichnung`: oben die Ansicht von
der Seite, darunter der waagrechte Schnitt durch eine Reihe Stifte. Bleche in
Schlitzen (:func:`bild`) sind in der Ansicht verdeckt, Bleche aussen
(:func:`bild_aussen`, :func:`bild_genagelt`) und Laschen (:func:`bild_laschen`) verdecken das Holz.
Gerechnet wird hier nichts.

ACHSEN:
x wie in der Form: 0 am Gelenk oder in der Mitte des Stosses, in das Holz hinein. In der Ansicht 0 an der
Achse des Holzes, im Schnitt 0 in der Mitte seiner Breite.
"""

from __future__ import annotations

from dataclasses import replace
from typing import TYPE_CHECKING, List, NamedTuple, Optional, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Mass, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.aussenbleche import Form as Aussenform
    from opencivil.verbindungen.arten.holz_an_blech import Blechende
    from opencivil.verbindungen.arten.holzende import Holzende
    from opencivil.verbindungen.arten.laschenstoss import Form as Stossform
    from opencivil.verbindungen.arten.lochblech import Form as Nagelform
    from opencivil.verbindungen.arten.schlitzblech import Form

#: Wie weit das Holz hinter dem Beschlag und der Beschlag vor dem Gelenk weitergehen, mm.
UEBERSTAND, VORNE = 70.0, 30.0

#: Wie weit ein Bolzen im Schnitt über Blech und Mutter hinausreicht, mal seinem Durchmesser.
MUTTER = 1.4

#: So weit steht ein bündiger Stabdübel im räumlichen Bild vor, mm.
VOR = 1.0


class Beschlag(NamedTuple):
    """Was das Holz in der Ansicht hält: ein Blech oder eine Lasche."""

    rolle: Rolle
    hoehe: float
    mitte: float
    """Seine Mitte über der Achse des Holzes, wie die Höhe in mm."""

    rand: float
    """Hinter der letzten Spalte, mm."""

    zeichen: str


def bild(f: "Form") -> List[Sicht]:
    """Die Ansicht und darunter der Schnitt."""
    return [_ansicht(f, _blech(f), vorne=False), _schnitt(f)]


def bild_aussen(f: "Aussenform") -> List[Sicht]:
    """Dasselbe mit den Blechen aussen."""
    return [_ansicht(f, _blech(f), vorne=True),
            _schnitt_aussen(f, _blech(f), Mass("t", 0.0, f.t * 1e3, True, 0))]


def bild_laschen(f: "Stossform", tief: Optional[float] = None) -> List[Sicht]:
    """
    Die eine Seite eines Stosses mit Laschen: so hoch wie das Holz, bis zu ihrem
    eigenen Hirnholz -- ``tief``: so weit stecken Nägel im Holz, m.
    """
    return [_ansicht(f, _lasche(f), vorne=True),
            _schnitt_aussen(f, _lasche(f), Mass("t_L", 0.0, f.lagen.t_1 * 1e3, True, 0),
                            None if tief is None else tief * 1e3)]


def bild_genagelt(f: "Nagelform") -> List[Sicht]:
    """Mit Blechen aussen und Nägeln, die von jeder Seite her im Holz stecken bleiben."""
    return [_ansicht(f, _blech(f), vorne=True),
            _schnitt_aussen(f, _blech(f), Mass("t", 0.0, f.t * 1e3, True, 0), f.eindringung * 1e3)]


def _blech(f: "Blechende") -> Beschlag:
    return Beschlag(Rolle.BLECH, f.h_p * 1e3, f.versatz * 1e3, f.e_x * 1e3, "e_x")


def _lasche(f: "Stossform") -> Beschlag:
    return Beschlag(Rolle.LASCHE, f.h * 1e3, 0.0, f.a_3 * 1e3, "a_3")


def _reihen(f: "Holzende") -> List[float]:
    """Die Höhe jeder Reihe über der Achse des Holzes, mm, von oben."""
    return [(f.versatz + f.bild.hoehe / 2.0 - j * f.bild.p_1) * 1e3 for j in range(f.bild.reihen)]


def _lagen(f: "Holzende", rand: float):
    """In mm: das Hirnholz, die Spalten, das Ende des Beschlags, das des Holzes im Bild."""
    u, x_1 = f.u * 1e3, (f.u + f.a_3) * 1e3
    spalten = [x_1 + i * f.bild.p_2 * 1e3 for i in range(f.bild.spalten)]
    ende = spalten[-1] + rand
    return u, spalten, ende, max(ende, spalten[-1]) + UEBERSTAND


def _ansicht(f: "Holzende", am: Beschlag, vorne: bool) -> Sicht:
    """Von der Seite -- ``vorne``: der Beschlag liegt vor dem Holz."""
    mm = 1e3
    s = Sicht(T("Ansicht"))
    u, spalten, ende, weit = _lagen(f, am.rand)
    h, mitte, halb = f.h * mm / 2.0, am.mitte, am.hoehe / 2.0
    if vorne:
        s.rechteck(Rolle.HOLZ, (u, weit), (-h, h))
        s.rechteck(am.rolle, (-VORNE, ende), (mitte - halb, mitte + halb))
    else:
        s.rechteck(am.rolle, (-VORNE, u), (mitte - halb, mitte + halb))
        s.rechteck(Rolle.HOLZ, (u, weit), (-h, h))
    s.linie(Rolle.ACHSE, (-VORNE, 0.0), (weit, 0.0))
    s.linie(Rolle.ACHSE, (0.0, -h), (0.0, h))
    if vorne:
        s.linie(Rolle.VERDECKT, (u, mitte + halb), (u, mitte - halb))
    else:
        s.linie(Rolle.VERDECKT, (u, mitte + halb), (ende, mitte + halb), (ende, mitte - halb),
                (u, mitte - halb))
    r = f.stift.d * mm / 2.0
    reihen = _reihen(f)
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
    s.masse += [Mass(am.zeichen, spalten[-1], ende, False, 0, klein.get(am.zeichen)),
                Mass("z", 0.0, f.z * mm, False, 2)]
    return s


def _schnitt(f: "Form") -> Sicht:
    mm = 1e3
    s = Sicht(T("Schnitt durch die Stabdübel"))
    u, spalten, ende, weit = _lagen(f, f.e_x * mm)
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


def _schnitt_aussen(f: "Holzende", am: Beschlag, dicke: Mass, tief: Optional[float] = None) -> Sicht:
    """
    Mit dem Beschlag auf beiden Seiten; ``dicke`` ist sein Mass, ab null. ``tief``:
    so weit stecken Nägel von jeder Seite her im Holz, mm -- sonst gehen Bolzen durch.
    """
    s = Sicht(T("Schnitt durch die Bolzen") if tief is None else T("Schnitt durch die Nägel"))
    u, spalten, ende, weit = _lagen(f, am.rand)
    b, t, d = f.b * 1e3 / 2.0, dicke.bis, f.stift.d * 1e3 / 2.0
    s.rechteck(Rolle.HOLZ, (u, weit), (-b, b))
    s.rechteck(am.rolle, (-VORNE, ende), (b, b + t))
    s.rechteck(am.rolle, (-VORNE, ende), (-b - t, -b))
    lang = b + t + 2.0 * d * MUTTER
    for x in spalten:
        if tief is None:
            s.rechteck(Rolle.SCHRAUBE, (x - d, x + d), (-lang, lang))
            continue
        for seite in (1.0, -1.0):
            s.rechteck(Rolle.SCHRAUBE, (x - d, x + d), tuple(sorted((seite * (b - tief), seite * (b + t)))))
            # Der Kopf liegt auf dem Blech oder der Lasche.
            s.rechteck(Rolle.SCHRAUBE, (x - 2.0 * d, x + 2.0 * d),
                       tuple(sorted((seite * (b + t), seite * (b + t + d)))))
    s.linie(Rolle.ACHSE, (0.0, -b), (0.0, b))
    s.masse += [replace(dicke, von=b + t, bis=b), Mass("b", -b, b, True, 1)]
    if tief is not None:
        s.masse.append(Mass("s", b, b - tief, True, 0))
    return s


def raum(f: "Form") -> Raumbild:
    """Das Holz in Scheiben, zwischen ihnen die Schlitze mit den Blechen."""
    mm, r, am = 1e3, Raumbild(), _blech(f)
    u, spalten, ende, weit = _lagen(f, am.rand)
    b, h, d = f.b * mm / 2.0, f.h * mm / 2.0, f.stift.d * mm
    raender = [-b, *(y * mm + seite * f.s * mm / 2.0 for y in sorted(f.blech_x) for seite in (-1.0, 1.0)), b]
    for von, bis in zip(raender[::2], raender[1::2]):
        r.quader(Rolle.HOLZ, (u, weit), (von, bis), (-h, h))
    for y in (y * mm for y in f.blech_x):
        r.quader(am.rolle, (-VORNE, ende), (y - f.t * mm / 2.0, y + f.t * mm / 2.0),
                 (am.mitte - am.hoehe / 2.0, am.mitte + am.hoehe / 2.0))
    for x in spalten:
        for z in _reihen(f):
            # Ein Stabdübel ist bündig: er steht nur so weit vor, dass man ihn sieht.
            r.stift((x, -b - VOR, z), (x, b + VOR, z), d)
    return r


def _raum_aussen(f: "Holzende", am: Beschlag, dicke: float, seiten: Tuple[float, ...] = (1.0,),
                 tief: Optional[float] = None) -> Raumbild:
    """
    Der Beschlag auf beiden Seiten, ``dicke`` und ``tief`` wie im Schnitt, mm.
    ``seiten``: das eine Holz, oder beide eines Stosses.
    """
    r = Raumbild()
    u, spalten, ende, weit = _lagen(f, am.rand)
    b, h, d = f.b * 1e3 / 2.0, f.h * 1e3 / 2.0, f.stift.d * 1e3
    anfang = -ende if len(seiten) == 2 else -VORNE
    for y in (-1.0, 1.0):
        r.quader(am.rolle, (anfang, ende), (y * b, y * (b + dicke)),
                 (am.mitte - am.hoehe / 2.0, am.mitte + am.hoehe / 2.0))
    for seite in seiten:
        r.quader(Rolle.HOLZ, (seite * u, seite * weit), (-b, b), (-h, h))
        for x in (seite * x for x in spalten):
            for z in _reihen(f):
                if tief is None:
                    r.schraube((x, -b - dicke, z), (x, b + dicke, z), d)
                    continue
                for y in (-1.0, 1.0):
                    r.nagel((x, y * (b - tief), z), (x, y * (b + dicke), z), d)
    return r


def raum_aussen(f: "Aussenform") -> Raumbild:
    return _raum_aussen(f, _blech(f), f.t * 1e3)


def raum_laschen(f: "Stossform", tief: Optional[float] = None) -> Raumbild:
    """Der ganze Stoss, mit beiden Hölzern."""
    return _raum_aussen(f, _lasche(f), f.lagen.t_1 * 1e3, (-1.0, 1.0), None if tief is None else tief * 1e3)


def raum_genagelt(f: "Nagelform") -> Raumbild:
    return _raum_aussen(f, _blech(f), f.t * 1e3, tief=f.eindringung * 1e3)
