"""
opencivil/verbindungen/arten/profilstoss_bild.py -- Ansicht, Blick von oben und Schnitt eines Stosses mit Laschen.

VERANTWORTUNG:
Aus der :class:`~opencivil.verbindungen.arten.profilstoss.Form` das Bild in
den Wörtern von :mod:`opencivil.verbindungen.zeichnung`: oben die Ansicht auf
den Steg, darunter der Blick auf den oberen Flansch, zuunterst der Schnitt
durch die Schrauben. Gerechnet wird hier nichts.

ACHSEN:
x wie in der Form, 0 in der Mitte des Stosses; lotrecht 0 an der Achse des
Trägers, im Blick von oben an der Mitte des Stegs.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.gruppe import Schraubenbild
from opencivil.verbindungen.raumbild import KOPF, KOPFDICKE, Raumbild
from opencivil.verbindungen.zeichnung import Mass, Rolle, Sicht, umriss

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.profilstoss import Form

#: Wie weit der Träger neben den Laschen weitergeht, nur fürs Bild, mm.
WEITER = 60.0

SEITEN = (-1.0, 1.0)


def bild(f: "Form") -> List[Sicht]:
    """Die Ansicht, darunter der Blick von oben und der Schnitt."""
    ende = max(f.laenge(f.am_flansch), f.laenge(f.am_steg)) * 1e3 / 2.0 + WEITER
    return [_ansicht(f, ende), _auf_den_flansch(f, ende), _schnitt(f)]


def aufrecht(f: "Form") -> List[Sicht]:
    """Dieselben Bilder einer Stütze: Ansicht und Blick auf den Flansch stehend."""
    ansicht, flansch, schnitt = bild(f)
    flansch.titel = T("Blick auf den Flansch")
    return [ansicht.aufrecht(), flansch.aufrecht(), schnitt]


def _spalten(f: "Form", bild_: Schraubenbild) -> List[float]:
    """Wie weit jede Spalte einer Seite von der Mitte des Stosses weg ist, mm."""
    return [(f.x_1 + i * bild_.p_2) * 1e3 for i in range(bild_.spalten)]


def _schraube_lotrecht(s: Sicht, d: float, x: float, unten: float, oben: float) -> None:
    """Eine Schraube von der Seite: der Schaft von ``unten`` nach ``oben``, mit Kopf und Mutter."""
    s.rechteck(Rolle.SCHRAUBE, (x - d / 2.0, x + d / 2.0), (unten - KOPFDICKE * d, oben + KOPFDICKE * d))
    for z in (unten - KOPFDICKE * d, oben):
        s.rechteck(Rolle.SCHRAUBE, (x - KOPF * d / 2.0, x + KOPF * d / 2.0), (z, z + KOPFDICKE * d))


def _flanschlagen(f: "Form", seite: float) -> Tuple[float, float]:
    """Wo die Schrauben eines Flanschs beginnen und enden, mm, von unten nach oben."""
    halb = f.mass("h") * 1e3 / 2.0
    aussen, innen = halb + f.t_L * 1e3, halb - (f.mass("t_f") + f.t_I) * 1e3
    return (innen, aussen) if seite > 0.0 else (-aussen, -innen)


def _ansicht(f: "Form", ende: float) -> Sicht:
    mm = 1e3
    s = Sicht(T("Ansicht"))
    halb, t_f, fuge = f.mass("h") * mm / 2.0, f.mass("t_f") * mm, f.g * mm / 2.0
    for seite in SEITEN:
        s.rechteck(Rolle.TRAEGER, tuple(sorted((seite * fuge, seite * ende))), (-halb, halb))
        for z in (halb - t_f, -halb + t_f):
            s.linie(Rolle.KANTE, (seite * fuge, z), (seite * ende, z))
    lang, kurz = f.laenge(f.am_flansch) * mm / 2.0, f.laenge(f.am_steg) * mm / 2.0
    for oben in SEITEN:
        s.rechteck(Rolle.BLECH, (-lang, lang), tuple(sorted((oben * halb, oben * (halb + f.t_L * mm)))))
        if f.innen:
            s.rechteck(Rolle.BLECH, (-lang, lang),
                       tuple(sorted((oben * (halb - t_f), oben * (halb - t_f - f.t_I * mm)))))
    h_S = f.h_S * mm / 2.0
    s.rechteck(Rolle.BLECH, (-kurz, kurz), (-h_S, h_S))
    d = f.schraube.d * mm
    reihen = [(f.am_steg.hoehe / 2.0 - j * f.am_steg.p_1) * mm for j in range(f.am_steg.reihen)]
    for seite in SEITEN:
        for x in _spalten(f, f.am_flansch):
            for oben in SEITEN:
                _schraube_lotrecht(s, d, seite * x, *_flanschlagen(f, oben))
        for x in _spalten(f, f.am_steg):
            for z in reihen:
                s.kreis(Rolle.SCHRAUBE, (seite * x, z), d / 2.0)
    klein = {k: v * mm for k, v in f.zu_klein().items()}
    x = _spalten(f, f.am_steg)
    if fuge:
        s.masse.append(Mass("g", -fuge, fuge, False, 0))
    s.masse += [Mass("e_1", x[-1], kurz, False, 0, klein.get("e_1")),
                Mass("p_z", reihen[0], reihen[1], True, 0, klein.get("p_z")),
                Mass("h_S", -h_S, h_S, True, 1)]
    if f.am_steg.spalten > 1:
        s.masse.append(Mass("p_1", x[0], x[1], False, 1, klein.get("p_1")))
    return s


def _auf_den_flansch(f: "Form", ende: float) -> Sicht:
    mm = 1e3
    s = Sicht(T("Blick auf den oberen Flansch"))
    halb, fuge, t_w = f.mass("b") * mm / 2.0, f.g * mm / 2.0, f.mass("t_w") * mm / 2.0
    lang = f.laenge(f.am_flansch) * mm / 2.0
    for seite in SEITEN:
        s.rechteck(Rolle.TRAEGER, tuple(sorted((seite * fuge, seite * ende))), (-halb, halb))
    s.rechteck(Rolle.BLECH, (-lang, lang), (-f.b_L * mm / 2.0, f.b_L * mm / 2.0))
    for y in (-t_w, t_w):
        for seite in SEITEN:
            s.linie(Rolle.VERDECKT, (seite * fuge, y), (seite * ende, y))
    if f.innen:
        for y in (halb - f.b_I * mm, -halb + f.b_I * mm):
            s.linie(Rolle.VERDECKT, (-lang, y), (lang, y))
    d, w = f.schraube.d * mm, f.w * mm / 2.0
    x = _spalten(f, f.am_flansch)
    for seite in SEITEN:
        for a in x:
            for y in (-w, w):
                s.kreis(Rolle.SCHRAUBE, (seite * a, y), d / 2.0)
    klein = {k: v * mm for k, v in f.zu_klein().items()}
    eng = f.w_mindestens() * mm if f.w < f.w_mindestens() - 1e-9 else None
    s.masse += [Mass("e_1", x[-1], lang, False, 0, klein.get("e_1")), Mass("w", -w, w, True, 0, eng),
                Mass("e_2", w, f.b_L * mm / 2.0, True, 1, klein.get("e_2")),
                Mass("b_L", -f.b_L * mm / 2.0, f.b_L * mm / 2.0, True, 2)]
    if len(x) > 1:
        s.masse.append(Mass("p_1", x[0], x[1], False, 0, klein.get("p_1")))
    return s


def _schnitt(f: "Form") -> Sicht:
    mm = 1e3
    s = Sicht(T("Schnitt durch die Schrauben"))
    halb, t_f, b = f.mass("h") * mm / 2.0, f.mass("t_f") * mm, f.mass("b") * mm / 2.0
    s.flaeche(Rolle.TRAEGER, umriss(f.profil.name, 0.0, 0.0))
    steg, h_S, d = f.mass("t_w") * mm / 2.0, f.h_S * mm / 2.0, f.schraube.d * mm
    for seite in SEITEN:
        s.rechteck(Rolle.BLECH, (-f.b_L * mm / 2.0, f.b_L * mm / 2.0),
                   tuple(sorted((seite * halb, seite * (halb + f.t_L * mm)))))
        s.rechteck(Rolle.BLECH, tuple(sorted((seite * steg, seite * (steg + f.t_S * mm)))), (-h_S, h_S))
        if f.innen:
            for y in SEITEN:
                s.rechteck(Rolle.BLECH, tuple(sorted((seite * b, seite * (b - f.b_I * mm)))),
                           tuple(sorted((y * (halb - t_f), y * (halb - t_f - f.t_I * mm)))))
        for y in SEITEN:
            _schraube_lotrecht(s, d, y * f.w * mm / 2.0, *_flanschlagen(f, seite))
    aussen = steg + f.t_S * mm
    for j in range(f.am_steg.reihen):
        z = (f.am_steg.hoehe / 2.0 - j * f.am_steg.p_1) * mm
        s.rechteck(Rolle.SCHRAUBE, (-aussen - KOPFDICKE * d, aussen + KOPFDICKE * d), (z - d / 2.0, z + d / 2.0))
        for y in (-aussen - KOPFDICKE * d, aussen):
            s.rechteck(Rolle.SCHRAUBE, (y, y + KOPFDICKE * d), (z - KOPF * d / 2.0, z + KOPF * d / 2.0))
    s.masse.append(Mass("z", -halb + t_f / 2.0, halb - t_f / 2.0, True, 0))
    return s


def raum(f: "Form", stehend: bool = False) -> Raumbild:
    """Der Stoss eines Trägers -- ``stehend``: einer Stütze, x wird zur Höhe."""
    mm, r = 1e3, Raumbild()
    lang, kurz = f.laenge(f.am_flansch) * mm / 2.0, f.laenge(f.am_steg) * mm / 2.0
    ende, fuge, d = max(lang, kurz) + WEITER, f.g * mm / 2.0, f.schraube.d * mm
    halb, t_f, b, steg = (f.mass("h") * mm / 2.0, f.mass("t_f") * mm, f.mass("b") * mm / 2.0,
                          f.mass("t_w") * mm / 2.0)
    b_L, t_S, h_S, w = f.b_L * mm / 2.0, f.t_S * mm, f.h_S * mm / 2.0, f.w * mm / 2.0
    for seite in SEITEN:
        r.laengs(Rolle.TRAEGER, umriss(f.profil.name, 0.0, 0.0), (seite * fuge, seite * ende))
        r.quader(Rolle.BLECH, (-lang, lang), (-b_L, b_L), (seite * halb, seite * (halb + f.t_L * mm)))
        r.quader(Rolle.BLECH, (-kurz, kurz), (seite * steg, seite * (steg + t_S)), (-h_S, h_S))
        if f.innen:
            for y in SEITEN:
                r.quader(Rolle.BLECH, (-lang, lang), (y * b, y * (b - f.b_I * mm)),
                         (seite * (halb - t_f), seite * (halb - t_f - f.t_I * mm)))
        for x in _spalten(f, f.am_flansch):
            for oben in SEITEN:
                unten_z, oben_z = _flanschlagen(f, oben)
                for y in (-w, w):
                    r.schraube((seite * x, y, unten_z), (seite * x, y, oben_z), d)
        for x in _spalten(f, f.am_steg):
            for j in range(f.am_steg.reihen):
                z = (f.am_steg.hoehe / 2.0 - j * f.am_steg.p_1) * mm
                r.schraube((seite * x, -steg - t_S, z), (seite * x, steg + t_S, z), d)
    return r.aufrecht() if stehend else r
