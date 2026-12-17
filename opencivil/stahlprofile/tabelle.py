"""
opencivil/stahlprofile/tabelle.py -- welche Stahlprofile es gibt, mit ihren Massen.

VERANTWORTUNG:
Die Reihen der Walzprofile, Rohre und des Vollstahls und je Groesse ihre
Masse in mm, gelesen aus den Zeilen der Tabelle
(:mod:`opencivil.stahlprofile.zeilen`). Was daraus gerechnet wird, sagt die
Form der Reihe (:mod:`opencivil.stahlprofile.formen`); gesucht wird ein
Profil nach seinem Namen (:func:`profil`).

VOLLSTAHL -- MASSE FREI (Benutzer, 2026-11-27):
Vierkant-, Rund- und Flachstahl haben keine Tabelle: ihr Name sagt ihre
Masse in mm, «VKT 40», «RND 25», «FL 100 x 10» -- die Reihe, dann die
Zahlen mit « x » dazwischen, wie bei den Rohren (:func:`_name`).
:func:`profil` liest sie daraus; welche es sind und wie weit sie gehen,
sagt die Reihe (:attr:`Profilreihe.frei`). Jede Zahl steht so kurz, wie
sie genau bleibt: «FL 100 x 10», nicht «FL 100.0 x 10». Ein Flachstahl
liegt: ``b`` ist seine Breite, ``h`` seine Dicke.

QUELLE:
Woher die Masse kommen, sagt :mod:`opencivil.stahlprofile.zeilen`.

NACH VORGABE, NICHT NACHGESCHLAGEN:
* RRK: die Radien aus der Wanddicke, wie in der Tabelle -- bis t = 6 mm
  r_o = 2t und r_i = t, bis 10 mm 2.5t und 1.5t, darueber 3t und 2t.
* RRW: r_o = 1.5t und r_i = t, wie ueblich fuer warmgefertigte Rohre -- der
  Katalog nennt keine Radien, und EN 10210-2 liegt nicht vor. Damit hat das
  RRW 200 x 100 x 8 A = 44.75 cm² und I_y = 2234 cm⁴.
* UNP: bis h = 300 mm sind die Flansche um 8 % geneigt, und t_f gilt bei
  b/2; darueber 5 %, und t_f gilt in der Mitte des Flanschs, (b + t_w)/2.
  Damit trifft die Rechnung die Werte der Tabelle, die keine Formeln hat.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Callable, Dict, List, Mapping, Sequence, Tuple, Union

from opencivil.core.sprache import T, aufgezaehlt
from opencivil.querschnitt.vorlagen import Mass
from opencivil.stahlprofile import zeilen
from opencivil.stahlprofile.formen import (
    I_PROFIL, RECHTECKROHR_GERUNDET, RUNDROHR, U_GENEIGT, U_PARALLEL, VOLLKREIS, VOLLRECHTECK,
    Profilform,
)


@dataclass(frozen=True)
class Profil:
    """Eine Groesse einer Reihe: ihr Name und die Masse ihrer Form."""

    name: str
    reihe: str
    masse: Mapping[str, float]

    @property
    def form(self) -> Profilform:
        return _REIHEN[self.reihe].form


@dataclass(frozen=True)
class Profilreihe:
    kurz: str
    """Wie die Reihe heisst und womit jeder ihrer Namen beginnt: «IPE»."""

    beschreibung: str
    form: Profilform
    profile: Tuple[Profil, ...]
    """Die Groessen der Tabelle -- bei Vollstahl nur die eine, mit der die Reihe beginnt."""

    frei: Tuple[Mass, ...] = ()
    """
    Bei Vollstahl die Masse, die man frei eingibt, in der Folge des Namens
    (Dateikopf) -- leer bei einer Reihe der Tabelle.
    """

    zur_form: Callable[..., Dict[str, float]] = dict
    """Aus den freien Massen die der Form -- beim Vierkant ``b`` und ``h`` aus ``a``."""


def _zahlen(text: str) -> List[List[str]]:
    return [zeile.split() for zeile in text.strip().splitlines()]


def _z(zahl: Union[str, float]) -> str:
    """
    Eine Zahl, wie sie im Namen steht: 21.3, 400 -- so kurz, wie sie genau
    bleibt, wie ``String`` in JavaScript (profilwahl.js).
    """
    text = repr(float(zahl))
    return text[:-2] if text.endswith(".0") else text


def _name(kurz: str, *zahlen: Union[str, float]) -> str:
    """Ein Name: die Reihe, dann die Zahlen mit « x » dazwischen -- «RRK 200 x 100 x 8»."""
    return f"{kurz} {' x '.join(_z(z) for z in zahlen)}"


def _unp(h: float, b: float, t_w: float, t_f: float, r_1: float, r_2: float) -> Dict[str, float]:
    """Die Masse eines UNP -- Neigung p in % und die Stelle c von t_f nach der Hoehe."""
    p, c = (8.0, b / 2) if h <= 300.0 else (5.0, (b + t_w) / 2)
    return dict(h=h, b=b, t_w=t_w, t_f=t_f, r_1=r_1, r_2=r_2, p=p, c=c)


def _rrk(h: float, b: float, t: float) -> Dict[str, float]:
    """Die Masse eines RRK -- die Radien aus der Wanddicke."""
    r_o, r_i = (2.0 * t, t) if t <= 6.0 else (2.5 * t, 1.5 * t) if t <= 10.0 else (3.0 * t, 2.0 * t)
    return dict(h=h, b=b, t=t, r_o=r_o, r_i=r_i)


def _rrw(text: str) -> Tuple[Profil, ...]:
    """Die RRW einer Zeile «h b t t t» nach der anderen -- die Radien aus der Wanddicke."""
    return tuple(Profil(_name("RRW", h, b, t), "RRW",
                        dict(h=float(h), b=float(b), t=float(t), r_o=1.5 * float(t), r_i=float(t)))
                 for h, b, *dicken in _zahlen(text) for t in dicken)


def _benannt(kurz: str, text: str, masse: Callable[..., Dict[str, float]]) -> Tuple[Profil, ...]:
    """Die Zeilen einer Reihe, deren Name vorne steht: «IPE 80  80  46 ...»."""
    return tuple(Profil(f"{z[0]} {z[1]}", kurz, masse(*map(float, z[2:])))
                 for z in _zahlen(text) if z[0] == kurz)


def _i(h: float, b: float, t_w: float, t_f: float, r: float) -> Dict[str, float]:
    return dict(h=h, b=b, t_w=t_w, t_f=t_f, r=r)


def _vollstahl(kurz: str, beschreibung: str, form: Profilform, frei: Tuple[Mass, ...],
               zur_form: Callable[..., Dict[str, float]] = dict) -> Profilreihe:
    """Eine Reihe aus Vollstahl -- ihr eines Profil aus den Vorgaben ihrer Masse (Dateikopf)."""
    erstes = Profil(_name(kurz, *(m.vorgabe for m in frei)), kurz,
                    zur_form(**{m.schluessel: m.vorgabe for m in frei}))
    return Profilreihe(kurz, beschreibung, form, (erstes,), frei, zur_form)


PROFILREIHEN: Tuple[Profilreihe, ...] = (
    *(Profilreihe(kurz, beschreibung, I_PROFIL, _benannt(kurz, zeilen.I_PROFILE, _i))
      for kurz, beschreibung in (("IPE", T("I-Träger, schmale Flansche")),
                                 ("HEA", T("Breitflanschträger, leichte Reihe")),
                                 ("HEB", T("Breitflanschträger")),
                                 ("HEM", T("Breitflanschträger, verstärkte Reihe")))),
    Profilreihe("UPE", T("U-Profil mit parallelen Flanschen"), U_PARALLEL,
                _benannt("UPE", zeilen.UPE, _i)),
    Profilreihe("UNP", T("U-Profil mit geneigten Flanschen"), U_GENEIGT,
                _benannt("UNP", zeilen.UNP, _unp)),
    Profilreihe("RRK", T("Rechteckrohr, kaltgefertigt"), RECHTECKROHR_GERUNDET, tuple(
        Profil(_name("RRK", h, b, t), "RRK", _rrk(float(h), float(b), float(t)))
        for h, b, t in _zahlen(zeilen.RRK))),
    Profilreihe("RRW", T("Rechteckrohr, warmgefertigt"), RECHTECKROHR_GERUNDET, _rrw(zeilen.RRW)),
    Profilreihe("ROR", T("Rundrohr"), RUNDROHR, tuple(
        Profil(_name("ROR", D, t), "ROR", dict(D=float(D), t=float(t)))
        for D, t in _zahlen(zeilen.ROR))),
    _vollstahl("VKT", T("Vierkantstahl"), VOLLRECHTECK, (Mass("a", "a", T("Seite"), 40.0,
                                                              pfeil=1.0),),
               lambda a: dict(a=a, b=a, h=a)),
    _vollstahl("RND", T("Rundstahl"), VOLLKREIS, (Mass("d", "d", T("Durchmesser"), 40.0, pfeil=1.0),
                                                  )),
    _vollstahl("FL", T("Flachstahl"), VOLLRECHTECK, (Mass("b", "b", T("Breite"), 100.0, pfeil=1.0),
                                                   Mass("h", "h", T("Dicke"), 10.0, pfeil=1.0))),
)

#: Jedes Profil nach seinem Namen -- «HEB 300», «RRK 200 x 100 x 8».
PROFILE: Dict[str, Profil] = {p.name: p for r in PROFILREIHEN for p in r.profile}

_REIHEN: Dict[str, Profilreihe] = {r.kurz: r for r in PROFILREIHEN}


def reihe(kurz: str) -> Profilreihe:
    return _REIHEN[kurz]


#: Eine Zahl im Namen eines Profils aus Vollstahl: ohne Vorzeichen und Exponent, 12 oder 12.5.
_ZAHL = re.compile(r"\d+(\.\d+)?")


def profil(name: str) -> Profil:
    """
    Das Profil dieses Namens: aus der Tabelle oder, bei Vollstahl, aus den
    Zahlen im Namen (Dateikopf). Was nicht geht, sagt ein ``KeyError`` mit
    dem Grund, als Satz.
    """
    if name in PROFILE:
        return PROFILE[name]
    kurz, _, zahlen = name.partition(" ")
    r = _REIHEN.get(kurz)
    if r is None or not r.frei:
        raise KeyError(T("Ein Profil «{name}» gibt es nicht.", name=name))
    return _aus_vollstahl(r, name, zahlen.split(" x "))


def _aus_vollstahl(r: Profilreihe, name: str, teile: Sequence[str]) -> Profil:
    """Ein Profil aus Vollstahl aus den Zahlen seines Namens, ``teile`` -- siehe :func:`profil`."""
    if len(teile) != len(r.frei) or not all(_ZAHL.fullmatch(t) for t in teile):
        raise KeyError(T("Ein Profil «{name}» gibt es nicht – ein {reihe} heisst wie "
                         "«{beispiel}», mit {masse} in mm.", name=name, reihe=r.beschreibung,
                         beispiel=r.profile[0].name,
                         masse=aufgezaehlt([m.heisst for m in r.frei])))
    werte = {m.schluessel: float(t) for m, t in zip(r.frei, teile)}
    richtig = _name(r.kurz, *werte.values())
    if richtig != name:
        raise KeyError(T("Ein Profil «{name}» gibt es nicht – es heisst «{richtig}».",
                         name=name, richtig=richtig))
    for m in r.frei:
        grund = m.grund(werte[m.schluessel])
        if grund:
            raise KeyError(T("Das Profil «{name}» geht nicht: {grund}", name=name, grund=grund))
    return Profil(name, r.kurz, r.zur_form(**werte))
