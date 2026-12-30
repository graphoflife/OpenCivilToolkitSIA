"""
opencivil/stabwerk/felder.py -- die Felder, ueber die sich ein Balken durchbiegt.

VERANTWORTUNG:
Von wo bis wo eine Durchbiegung gemessen wird. Die Norm misst gegenueber den
Auflagern (SIA 262:2025, 4.4.3.1.1), beim Kragarm ueber die doppelte Laenge
(SIA 260:2013, 1.2.2); ein Stab des Systems ist aber nur, was zwischen zwei
Knoten gezeichnet wurde. Bis 2026-12-22 mass jeder Stab gegen die Gerade
zwischen seinen Enden: ein Balken von 6 m mit einem Knoten in der Mitte zeigte
1.60 statt 7.44 mm, und am Kragarm fiel die Spitze weg.

DIE FLUCHT:
Teilstaebe, die an einem Ort in einer Flucht stossen, sind ein Balken, auch
durch ein Gelenk (:func:`fluchten`). Ein Knick beendet die Flucht: ein Bogen
aus geraden Stuecken misst jedes Stueck fuer sich.

WO EIN FELD ENDEN KANN (nach Vorgabe, nicht nachgeschlagen):
An einem Lager, das quer haelt, und an einem Knoten, an dem noch ein anderer
Stab haengt. Ob der traegt oder getragen wird, sieht man ihm nicht an: eine
Stuetze unter dem Balken und eine, die auf ihm steht, sind derselbe Strich.
Darum kommen mehrere Felder in Frage, auch ueber solche Knoten hinweg, aber
nie ueber ein festes Lager. Es gilt das mit dem kleinsten ``L/|f|``, also die
strengste Lesart: unter einer Stuetze, die traegt, das Feld bis zu ihr, unter
einer, die nur lastet, das ganze.

DER KRAGARM:
Haelt das Ende einer Flucht nichts -- kein Lager, und auch ueber die anderen
Staebe kommt man von dort zu keinem --, zaehlt die Verschiebung gegenueber dem
letzten Halt, samt dessen Drehung, und ``L`` ist die doppelte Laenge. Auf
einer Bettung kragt nichts aus.

Haelt eine Flucht gar nichts, etwa auf einer Bettung, gilt wie zuvor die
Gerade zwischen ihren Enden, ohne ``L/|f|``.
"""

from __future__ import annotations

import math
from collections import defaultdict
from dataclasses import dataclass
from typing import Any, Dict, List, Mapping, Optional, Sequence, Set, Tuple

from opencivil.core.einheiten import glatt
from opencivil.stabwerk.raum import Vektor, im_system, mal, minus, plus, projektion, skalar
from opencivil.stabwerk.verlauf import QUER, Bezug, Polynom, massgebender

#: Wie weit zwei Staebe von einer Geraden abweichen duerfen, um noch in einer
#: Flucht zu liegen: ein Zehntel Grad, als Cosinus.
FLUCHT = math.cos(math.radians(0.1))

#: Ab welchem Anteil seiner Richtung quer zum Balken ein Lager ihn haelt, und
#: ab welchem kein Feld ueber es hinweg reicht -- unter 45 Grad.
HAELT, TRENNT = 0.1, 0.7

#: Ueber wie viele Abschnitte ein Feld hoechstens reicht, ausser dem ganzen
#: Balken zwischen zwei Lagern -- damit ein langer Fachwerkgurt nicht jedes
#: Paar seiner Knoten durchrechnet.
ABSCHNITTE = 6

#: Proben je Intervall, um die Felder zu vergleichen. Die Durchbiegung selbst
#: kommt danach genau, aus den Polynomen.
PROBEN = 6

#: Unter dieser Durchbiegung in m ist ``L/|f|`` nur Rundung.
KEINE = 1e-9

#: Unter dieser Durchbiegung in m steht ein Feld nicht in der Tabelle -- sie
#: zeigte 0.00 mm.
ZEIGT = 5e-6


@dataclass(frozen=True)
class Feld:
    """Von wo bis wo gemessen wird."""

    staebe: Tuple[str, ...]
    """Die Staebe, ueber die es reicht, der Reihe nach."""

    laenge: float
    """Die Laenge, auf die sich ``L/|f|`` bezieht, in m -- beim Kragarm die doppelte. Null: keine."""

    kragarm: bool = False

    @property
    def name(self) -> str:
        """«S1» oder «S1–S3» -- der erste und der letzte Stab."""
        return self.staebe[0] if len(self.staebe) == 1 else f"{self.staebe[0]}–{self.staebe[-1]}"

    def verhaeltnis(self, f: float) -> Optional[float]:
        """``L/|f|`` -- ``None`` ohne Laenge oder ohne Durchbiegung."""
        return self.laenge / abs(f) if self.laenge and abs(f) > KEINE else None


@dataclass
class Halt:
    """Ein Ort der Flucht, an dem ein Feld enden kann."""

    s: float
    ort: Any
    traegt: bool
    """Ob er fuer sich haelt: ein Lager, oder ein Stab, ueber den man zu einem kommt."""

    trennt: bool
    """Ob kein Feld ueber ihn hinweg reicht."""


@dataclass
class Glied:
    """Ein Teilstab in seiner Flucht: von ``s0`` bis ``s1``, gegen sie gezeichnet mit ``umgekehrt``."""

    teil: Any
    s0: float
    s1: float
    umgekehrt: bool

    def x(self, s: float) -> float:
        """Die Stelle ``s`` der Flucht, in x des Stabs."""
        return self.teil.x1 - (s - self.s0) if self.umgekehrt else self.teil.x0 + (s - self.s0)


@dataclass
class Flucht:
    """Ein gerader Balken aus Teilstaeben, der Reihe nach."""

    glieder: List[Glied]
    quer: Tuple[Vektor, ...]
    """Die Richtungen, in denen er sich durchbiegt: y und z seines ersten Stabs."""

    halte: Tuple[List[Halt], ...] = ()
    """Je Richtung, wo ein Feld enden kann."""

    @property
    def L(self) -> float:
        return self.glieder[-1].s1


# ===========================================================================
# Die Fluchten eines Systems
# ===========================================================================

def _richtung_weg(teil: Any, ort: Any) -> Vektor:
    """Die Richtung des Teilstabs von diesem seiner Enden weg."""
    return teil.achsen[0] if teil.a is ort else mal(-1.0, teil.achsen[0])


def _nachbarn(teile: Sequence[Any]) -> Dict[Tuple[int, str], int]:
    """
    Je Teilstab und Ort der, der dort in seiner Flucht weitergeht -- zuerst
    der desselben Stabs, sonst der geradeste.
    """
    am_ort: Dict[str, List[int]] = defaultdict(list)
    for i, t in enumerate(teile):
        am_ort[t.a.name].append(i)
        am_ort[t.b.name].append(i)
    heraus: Dict[Tuple[int, str], int] = {}
    for name, hier in am_ort.items():
        paare = []
        for n, i in enumerate(hier):
            ort = teile[i].a if teile[i].a.name == name else teile[i].b
            for j in hier[n + 1:]:
                gerade = -skalar(_richtung_weg(teile[i], ort), _richtung_weg(teile[j], ort))
                if gerade >= FLUCHT:
                    derselbe = teile[i].stab.name == teile[j].stab.name
                    paare.append((not derselbe, -round(gerade, 12), i, j))
        for _, _, i, j in sorted(paare):
            if (i, name) not in heraus and (j, name) not in heraus:
                heraus[(i, name)], heraus[(j, name)] = j, i
    return heraus


def fluchten(teile: Sequence[Any]) -> List[Flucht]:
    """Die geraden Balken eines Systems, aus seinen Teilstaeben -- fuer jeden Fall dieselben."""
    weiter = _nachbarn(teile)
    gesehen: Set[int] = set()
    heraus = []
    for start in range(len(teile)):
        if start in gesehen:
            continue
        # Zurueck bis zum Anfang, von dort vorwaerts.
        i, ort = start, teile[start].a
        while (i, ort.name) in weiter:
            i = weiter[(i, ort.name)]
            ort = teile[i].b if teile[i].a is ort else teile[i].a
        glieder: List[Glied] = []
        nummern: List[int] = []
        s = 0.0
        while True:
            t = teile[i]
            glieder.append(Glied(t, s, s + t.L, umgekehrt=t.b is ort))
            nummern.append(i)
            s += t.L
            ort = t.a if t.b is ort else t.b
            if (i, ort.name) not in weiter:
                break
            i = weiter[(i, ort.name)]
        gesehen.update(nummern)
        flucht = Flucht(glieder, quer=glieder[0].teil.achsen[1:])
        flucht.halte = _halte(flucht, teile, set(nummern))
        heraus.append(flucht)
    return heraus


def _orte(flucht: Flucht) -> List[Tuple[float, Any]]:
    """Die Orte der Flucht mit ihrer Stelle, der Reihe nach."""
    def ende(g: Glied, hinten: bool) -> Any:
        return g.teil.b if hinten is not g.umgekehrt else g.teil.a

    return ([(0.0, ende(flucht.glieder[0], False))]
            + [(g.s1, ende(g, True)) for g in flucht.glieder])


def _anteil(ort: Any, n: Vektor) -> float:
    """Wie sehr ein Ort in der Richtung ``n`` festgehalten ist, 0 bis 1."""
    fest = projektion(n, ort.fest)
    return math.sqrt(skalar(fest, fest))


def _halte(flucht: Flucht, teile: Sequence[Any], eigene: Set[int]) -> Tuple[List[Halt], ...]:
    """Je Richtung quer die Orte, an denen ein Feld enden kann."""
    orte = _orte(flucht)
    auf_ihr = {ort.name for _, ort in orte}
    andere: Dict[str, List[Any]] = defaultdict(list)
    for i, t in enumerate(teile):
        if i not in eigene:
            andere[t.a.name].append(t)
            andere[t.b.name].append(t)

    def kommt_zu_einem_lager(ort: Any) -> bool:
        """Ueber die anderen Staebe, ohne die Flucht wieder zu betreten."""
        offen, gesehen = [ort], {ort.name}
        while offen:
            hier = offen.pop()
            for t in andere.get(hier.name, ()):
                dort = t.b if t.a.name == hier.name else t.a
                if dort.name in gesehen or dort.name in auf_ihr:
                    continue
                if dort.fest or any(dort.feder):
                    return True
                gesehen.add(dort.name)
                offen.append(dort)
        return False

    ueber_staebe = {ort.name: kommt_zu_einem_lager(ort) for _, ort in orte if ort.name in andere}
    heraus = []
    for n in flucht.quer:
        halte = []
        for s, ort in orte:
            fest = _anteil(ort, n)
            lager = fest >= HAELT or any(k and abs(a) >= HAELT for k, a in zip(ort.feder, n))
            if lager or ort.name in andere:
                halte.append(Halt(s, ort, traegt=lager or ueber_staebe.get(ort.name, False),
                                  trennt=fest >= TRENNT))
        heraus.append(halte)
    return tuple(heraus)


# ===========================================================================
# Die Felder eines Falls
# ===========================================================================

@dataclass
class _Kandidat:
    """Ein Feld, das in Frage kommt: gemessen gegen die Gerade von ``ua`` nach ``ub``."""

    s0: float
    s1: float
    ua: Vektor
    ub: Vektor
    laenge: float
    kragarm: bool = False

    def bezug(self, s: float) -> Vektor:
        return plus(self.ua, mal((s - self.s0) / (self.s1 - self.s0), minus(self.ub, self.ua)))


def _bewegung(verlauf: Any, teil: Any, x: float) -> Vektor:
    """Die Verschiebung eines Stabs an der Stelle ``x`` im System."""
    i = next((i for i in verlauf.intervalle if i.x0 <= x <= i.x1 and i.x1 > teil.x0 and i.x0 < teil.x1),
             None)
    if i is None:
        i = min(verlauf.intervalle, key=lambda i: min(abs(i.x0 - x), abs(i.x1 - x)))
    return im_system(teil.achsen, (i.u(x), i.v(x), i.w(x)))


def _in_frage(flucht: Flucht, halte: Sequence[Halt], bei: Mapping[float, Vektor]) -> List[_Kandidat]:
    """Die Felder, die in dieser Richtung in Frage kommen."""
    heraus = []
    letzter = len(halte) - 1
    for i, von in enumerate(halte):
        for j in range(i + 1, len(halte)):
            bis = halte[j]
            am_rand = (i == 0 or von.trennt) and (j == letzter or bis.trennt)
            if j - i <= ABSCHNITTE or am_rand:
                heraus.append(_Kandidat(von.s, bis.s, bei[von.s], bei[bis.s], bis.s - von.s))
            if bis.trennt:
                break
    tragende = [h for h in halte if h.traegt]
    if tragende:
        gebettet = any(g.teil.k_y or g.teil.k_z for g in flucht.glieder)
        for halt, a, b in ((tragende[0], 0.0, tragende[0].s), (tragende[-1], tragende[-1].s, flucht.L)):
            if b > a and not gebettet:
                heraus.append(_Kandidat(a, b, bei[halt.s], bei[halt.s], 2.0 * (b - a), kragarm=True))
    return heraus


def _gewaehlt(kandidaten: List[_Kandidat], proben: Sequence[Tuple[float, float]], n: Vektor,
              L: float) -> List[_Kandidat]:
    """
    Aus den Feldern die, die gelten: das strengste zuerst, dann das strengste
    von denen, die daneben noch Platz haben. Wo sich keines durchbiegt, das
    kuerzeste.
    """
    def strenge(k: _Kandidat) -> Tuple[float, float, float]:
        a, b = skalar(k.ua, n), skalar(k.ub, n)
        f = max((abs(u - a - (b - a) * (s - k.s0) / (k.s1 - k.s0))
                 for s, u in proben if k.s0 <= s <= k.s1), default=0.0)
        # Gerundet, damit bei gleichen Werten die Laenge entscheidet und nicht das Rauschen.
        return (float(f"{k.laenge / f:.6g}") if f > KEINE else math.inf, k.s1 - k.s0, k.s0)

    toleranz = 1e-9 * L
    heraus: List[_Kandidat] = []
    for k in sorted(kandidaten, key=strenge):
        if all(k.s1 <= g.s0 + toleranz or k.s0 >= g.s1 - toleranz for g in heraus):
            heraus.append(k)
    return heraus


def felder_messen(alle: Sequence[Flucht], verlaeufe: Mapping[str, Any]) -> None:
    """
    Setzt in jedem Intervall der Verlaeufe, wogegen die Durchbiegung in y und
    in z zaehlt (:class:`~opencivil.stabwerk.verlauf.Bezug`), und ihr Feld.
    """
    for flucht in alle:
        stellen: List[Tuple[float, Vektor]] = []
        for g in flucht.glieder:
            v = verlaeufe[g.teil.stab.name]
            for i in v.intervalle:
                a, b = max(i.x0, g.teil.x0), min(i.x1, g.teil.x1)
                if b - a <= Polynom.toleranz(v.L):
                    continue
                for k in range(PROBEN + 1):
                    x = a + (b - a) * k / PROBEN
                    s = g.s0 + (g.teil.x1 - x if g.umgekehrt else x - g.teil.x0)
                    stellen.append((s, im_system(g.teil.achsen, (i.u(x), i.v(x), i.w(x)))))
        bei = {}
        for g in flucht.glieder:
            v = verlaeufe[g.teil.stab.name]
            for s in (g.s0, g.s1):
                bei.setdefault(s, _bewegung(v, g.teil, g.x(s)))
        gelten = []
        for n, halte in zip(flucht.quer, flucht.halte):
            proben = [(s, skalar(u, n)) for s, u in stellen]
            felder = _gewaehlt(_in_frage(flucht, halte, bei), proben, n, flucht.L)
            felder.sort(key=lambda k: k.s0)
            gelten.append(_aufgefuellt(felder, flucht, bei))
        for g in flucht.glieder:
            v = verlaeufe[g.teil.stab.name]
            mitte = 0.5 * (g.s0 + g.s1)
            for groesse, achse in (("v", g.teil.achsen[1]), ("w", g.teil.achsen[2])):
                # y und z dieses Stabs koennen gegen die des ersten gedreht sein.
                richtung = max(range(len(flucht.quer)),
                               key=lambda r: abs(skalar(flucht.quer[r], achse)))
                k, feld_ = next((k, f) for k, f in gelten[richtung] if k.s0 <= mitte <= k.s1)
                xa, xb = g.teil.x0, g.teil.x1
                sa, sb = (g.s1, g.s0) if g.umgekehrt else (g.s0, g.s1)
                gerade = Polynom.durch(xa, skalar(k.bezug(sa), achse), xb, skalar(k.bezug(sb), achse))
                for i in v.intervalle:
                    if xa <= 0.5 * (i.x0 + i.x1) <= xb:
                        i.bezug[groesse] = Bezug(gerade, feld_)


def _aufgefuellt(felder: List[_Kandidat], flucht: Flucht, bei: Mapping[float, Vektor]
                 ) -> List[Tuple[_Kandidat, Feld]]:
    """Die Felder mit ihren Staeben -- und was keines deckt, gegen die Gerade zwischen seinen Enden."""
    luecken, s = [], 0.0
    for k in [*felder, None]:
        bis = k.s0 if k else flucht.L
        if bis - s > 1e-9 * flucht.L:
            luecken.append(_Kandidat(s, bis, bei[s], bei[bis], 0.0))
        s = k.s1 if k else s
    heraus = []
    for k in sorted([*felder, *luecken], key=lambda k: k.s0):
        staebe = tuple(dict.fromkeys(g.teil.stab.name for g in flucht.glieder
                                     if k.s0 < 0.5 * (g.s0 + g.s1) < k.s1))
        heraus.append((k, Feld(staebe, k.laenge, k.kragarm)))
    return heraus


# ===========================================================================
# Was je Feld herauskommt
# ===========================================================================

@dataclass(frozen=True)
class Feldwert:
    """Die groesste Durchbiegung eines Felds: in welcher Groesse, an welchem Stab, wo und wie gross."""

    feld: Feld
    groesse: str
    """``f_y`` oder ``f_z``."""

    stab: str
    x: float
    wert: float

    @property
    def verhaeltnis(self) -> Optional[float]:
        return self.feld.verhaeltnis(self.wert)


def feldwerte(verlaeufe: Mapping[str, Any], groessen: Sequence[str]) -> List[Feldwert]:
    """
    Je Feld und Durchbiegung ihr groesster Wert, die strengste Schlankheit
    zuerst -- ohne die Felder, die sich kaum durchbiegen (:data:`ZEIGT`).
    """
    werte: Dict[Tuple[str, Feld], List[Tuple[Tuple[str, float], float]]] = defaultdict(list)
    for groesse in groessen:
        for name, v in verlaeufe.items():
            je_feld: Dict[Feld, List[Any]] = defaultdict(list)
            for i in v.intervalle:
                bezug = i.bezug.get(QUER[groesse])
                if bezug is not None:
                    je_feld[bezug.feld].append(i)
            for feld_, teile in je_feld.items():
                x, wert = v.extrem(groesse, teile).massgebend
                werte[(groesse, feld_)].append(((name, x), wert))
    heraus = []
    for (groesse, feld_), liste in werte.items():
        (stab, x), wert = massgebender(liste)
        if abs(wert) >= ZEIGT:
            heraus.append(Feldwert(feld_, groesse, stab, x, wert))
    return sorted(heraus, key=lambda f: glatt(f.verhaeltnis or math.inf, 6))
