"""
opencivil/analytisch/rechnung.py -- das analytische Balkensystem gerechnet: genau und in Zeichen.

VERANTWORTUNG:
Aus einem System (:mod:`~opencivil.analytisch.modell`) die Unbekannten,
die Steifigkeitsmatrix und je Lastfall und Kombination die rechten Seiten
-- und nach dem genauen Loesen (:func:`opencivil.algebra.loese`) die
Verschiebungen, die Kraefte der Stabenden, die Lagerkraefte und die
Verlaeufe laengs der Staebe, alles als Formeln.

WIE IM BALKENSYSTEM:
Dieselben Regeln wie :mod:`opencivil.stabwerk.system`, nur eben und genau:

* Liegt ein Knoten auf einem Stab, nicht an dessen Ende, ist er mit ihm
  verbunden; der Stab wird dort geteilt. Staebe, die sich ohne Knoten
  kreuzen, sind nicht verbunden -- dazu ein Hinweis.
* Ein Gelenk gibt dem Stabende eine eigene Verdrehung als Unbekannte.
* Haelt nichts die Drehung eines Knotens -- kein starr angeschlossener
  Stab, keine Drehfeder, keine Einspannung --, ist sie gestrichen
  (:data:`~opencivil.stabwerk.system.UNBESTIMMT`), und ein Moment dort ist
  ein Fehler.
* Feste Richtungen sind keine Unbekannten; Federn kommen auf die Diagonale.
* Ein Lager, das sich verschiebt, gibt seine Verschiebung vor: je Teilstab
  ``-k·d₀`` auf der rechten Seite, an einer Feder ``k·u₀``.
* Die Lagerkraft ist, was die Staebe am Knoten abgeben, weniger seine Last.

OHNE EINHEITEN:
Gerechnet wird mit L = 1 und EI = 1. Was dann bleibt, sind reine Zahlen
und die Verhaeltnisse::

    α = EA·L²/EI      κ = k·L³/EI      κ_φ = k_φ·L/EI

-- Veraenderliche, solange sie allgemein bleiben, Zahlen, wo die
Vereinfachung sie festlegt (:class:`~opencivil.analytisch.modell.Vereinfachung`).
Ein Stab mit dem EI-Faktor ``c`` hat die Biegesteifigkeit ``c``, mit dem
EA-Faktor ``a`` die Dehnsteifigkeit ``a·α``; eine Feder mit dem Faktor
``c`` hat ``c·κ`` oder ``c·κ_φ``.

DIE ZEICHEN DER LASTEN:
Ein Ergebnis ist ein Bruch, in dem die Zeichen q, F und M linear stehen
(:class:`~opencivil.algebra.Quotient`); was ohne sie dasteht, kommt aus
dem Zwang der Lagerverschiebungen. Je Zeichen und Art steht es fuer::

    Art            q          F          M          Zwang
    Kraft          q·L        F          M/L        EI/L²
    Moment         q·L²       F·L        M          EI/L
    Verschiebung   q·L⁴/EI    F·L³/EI    M·L²/EI    L
    Verdrehung     q·L³/EI    F·L²/EI    M·L/EI     1

Ein Moment ``q/8`` ist also ``qL²/8``, eine Verschiebung ``5q/384`` ist
``5qL⁴/(384 EI)``. Geloest wird je Lastfall und Zeichen fuer sich, mit
einer rechten Seite aus reinen Zahlen: so bleibt die Rechnung in den
Verhaeltnissen allein, und die Zeichen kommen erst danach dazu.

UNENDLICH STEIF -- NACH VORGABE, NICHT NACHGESCHLAGEN:
Jedes ∞ -- EI oder EA eines Stabs -- ist dieselbe Veraenderliche Ω, und
jedes Ergebnis ist sein Grenzwert fuer Ω → ∞
(:func:`~opencivil.algebra.grenzwert`). So rechnet auch ein statisch
unbestimmter, dehnstarrer Rahmen ohne Zwangsbedingung. Die Kraefte der
Stabenden kommen dabei aus dem ungekuerzten Zaehler ueber der
Determinante: ``k·d`` mit ``k ∝ Ω`` und ``d → 0`` ist erst im Grenzwert
endlich. Sind starre Teile unter sich statisch unbestimmt, teilen sie die
Kraft, als waeren sie gleich steif.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
from typing import Dict, List, Mapping, Optional, Sequence, Tuple, Union

from opencivil.algebra import (
    EINS, NULL, NULLQ, Koeffizient, Loesung, Polynom, Quotient, Singulaer, Unendlich, ZuFein,
    ZuGross, als_quotient, geteilt, grenzwert, loese, wurzel,
)
from opencivil.analytisch.modell import (
    ZEICHEN_DER_LAST, Knoten, Knotenlast, Lagerverschiebung, Lastart, Lastfall, Lastrichtung, Stab,
    Stablast, System, Vereinfachung,
)
from opencivil.analytisch.verlauf import GenauesPolynom, Intervall, intervall, knotenlasten
from opencivil.core.sprache import T, aufgezaehlt, eingesetzt, verbunden
from opencivil.stabwerk import stab as st
from opencivil.stabwerk.matrix import nummerierung
from opencivil.stabwerk.modell import kombiniert
from opencivil.stabwerk.system import UNBESTIMMT, Meldung
from opencivil.stabwerk.verlauf import ebener_verlauf

__all__ = ["ALPHA", "EINHEIT_DER_ART", "EINHEIT_DER_ZEICHEN", "GRENZE", "KAPPA", "KAPPA_PHI",
           "OMEGA", "UNBESTIMMT", "ZEICHEN", "ZWANG", "Ergebnis", "Fall", "Ort", "Teilergebnis",
           "Teilstab", "anteil", "rechnen", "symbol", "zahlwert"]

#: Die Veraenderlichen: die Verhaeltnisse der Steifigkeiten und das Unendliche.
ALPHA, KAPPA, KAPPA_PHI, OMEGA = "α", "κ", "κ_φ", "Ω"

#: Das Zeichen des Zwangs aus Lagerverschiebungen: keines.
ZWANG = ""

#: Die Zeichen, je eine rechte Seite: die Lasten und der Zwang.
ZEICHEN = ("q", "F", "M", ZWANG)

#: So viele Glieder darf ein Ausdruck unterwegs haben -- mehr, und die Seite
#: wartete zu lange (:class:`~opencivil.algebra.ZuGross`).
GRENZE = 4000

#: Die Richtungen eines Knotens: Verschiebung in x und z, Drehung.
RICHTUNGEN = ("x", "z", "φ")

ZU_GROSS = T("Zu gross für allgemeine Formeln – unter «Vereinfachen» eine Bezugsgrösse wählen.")

Zahl_ = Union[int, Fraction, Koeffizient]


#: Je Zeichen, wofuer es ohne Einheiten steht: ``(Zeichen, Potenz von L,
#: Potenz von EI)`` -- q fuer q·L, M fuer M/L, der Zwang fuer EI/L² (DIE
#: ZEICHEN DER LASTEN).
EINHEIT_DER_ZEICHEN = {"q": ("q", 1, 0), "F": ("F", 0, 0), "M": ("M", -1, 0), ZWANG: ("", -2, 1)}

#: Je Art eines Ergebnisses, womit es aus einer Kraft wird: ``(Potenz von L, Potenz von EI)``.
EINHEIT_DER_ART = {"kraft": (0, 0), "moment": (1, 0), "verschiebung": (3, -1),
                   "verdrehung": (2, -1)}


def symbol(zeichen: str) -> Polynom:
    """Das Zeichen als Polynom -- der Zwang als 1."""
    return EINS if zeichen == ZWANG else Polynom.variable(zeichen)


def anteil(wert: Quotient, zeichen: str) -> Quotient:
    """
    Was ein Ergebnis im Zeichen ``zeichen`` hat -- ein Bruch in den
    Verhaeltnissen allein: der Faktor vor q, F oder M, oder was ohne sie
    dasteht, der Zwang.
    """
    return Quotient(_zaehler_im_zeichen(wert.zaehler, zeichen), wert.nenner)


def _zaehler_im_zeichen(zaehler: Polynom, zeichen: str) -> Polynom:
    """Der Teil eines Zaehlers im Zeichen ``zeichen`` -- die Zeichen stehen linear darin."""
    if zeichen == ZWANG:
        return zaehler.einsetzen({z: 0 for z in ZEICHEN if z != ZWANG})
    return zaehler.ableitung(zeichen)


def zahlwert(wert: Quotient, art: str, werte: Mapping[str, float]) -> float:
    """
    Ein Ergebnis der Art ``art`` (:data:`EINHEIT_DER_ART`) als Kommazahl, mit
    Werten fuer die Zeichen ``L``, ``EI``, ``EA``, ``k``, ``k_φ``, ``q``,
    ``F`` und ``M`` -- zum Zeichnen und fuer die Gegenprobe mit dem
    Balkensystem, nie fuer eine Rechnung.
    """
    L, EI = werte["L"], werte["EI"]
    verhaeltnisse = {ALPHA: werte.get("EA", 0.0) * L ** 2 / EI,
                     KAPPA: werte.get("k", 0.0) * L ** 3 / EI,
                     KAPPA_PHI: werte.get("k_φ", 0.0) * L / EI}
    potenz_L, potenz_EI = EINHEIT_DER_ART[art]
    nenner = wert.nenner.zahlwert(verhaeltnisse)
    summe = 0.0
    for z in ZEICHEN:
        teil = _zaehler_im_zeichen(wert.zaehler, z)
        if not teil:
            continue
        name, l, e = EINHEIT_DER_ZEICHEN[z]
        faktor = (werte[name] if name else 1.0) * L ** (l + potenz_L) * EI ** (e + potenz_EI)
        summe += teil.zahlwert(verhaeltnisse) / nenner * faktor
    return summe


# ===========================================================================
# Was gerechnet wird und was herauskommt
# ===========================================================================


@dataclass
class Ort:
    """Ein Knoten, an dem ein Stab haengt -- mit seinen Lagern und Unbekannten."""

    name: str
    x: Fraction
    z: Fraction
    fest: List[bool] = field(default_factory=lambda: [False, False, False])
    """Je Richtung (x, z, φ), ob ein Lager sie festhaelt."""

    feder: List[Fraction] = field(default_factory=lambda: [Fraction(0)] * 3)
    """Je Richtung die Feder: Vielfache von k, k und k_φ."""

    steif: bool = False
    """Ob ein starr angeschlossener Stab oder eine Drehfeder die Drehung haelt."""

    index: List[Optional[int]] = field(default_factory=lambda: [None, None, None])
    """Je Richtung die Nummer ihrer Unbekannten -- ``None``, wo keine ist."""

    @property
    def offen(self) -> bool:
        """Ob seine Drehung gestrichen ist: nichts haelt sie, auch kein Lager."""
        return not self.fest[2] and not self.steif

    @property
    def gehalten(self) -> bool:
        """Ob hier eine Lagerkraft entsteht: etwas Festes oder eine Feder."""
        return any(self.fest) or any(self.feder)


@dataclass
class Teilstab:
    """Ein Stueck eines Stabs zwischen zwei Orten, in Vielfachen von L."""

    stab: Stab
    nummer: int
    a: Ort
    b: Ort
    t0: Fraction
    t1: Fraction
    """Wo es auf dem Stab liegt, als Anteil seiner Laenge."""

    x0: Zahl_
    L: Zahl_
    c: Zahl_
    s: Zahl_
    """Die Richtung des Stabs im System: ``(cos, sin)``."""

    gelenk_a: bool = False
    gelenk_b: bool = False
    EA: Polynom = NULL
    EI: Polynom = NULL
    """Ohne Einheiten: ``a·α`` und ``c`` -- oder Ω fuer unendlich."""

    gelenkindex: Dict[str, int] = field(default_factory=dict)
    abbildung: List[List[Tuple[int, Zahl_]]] = field(default_factory=list)
    """Je Verschiebung eines Endes ``(u, v, θ)`` in seinen Achsen, wie sie an den Unbekannten haengt."""

    k: List[List[Polynom]] = field(default_factory=list)

    @property
    def x1(self) -> Zahl_:
        return self.x0 + self.L


@dataclass
class Teilergebnis:
    """Was ein Teilstab in einem Fall tut -- in seinen Achsen."""

    teil: Teilstab
    lasten: List[st.Teillast]
    """Seine Lasten, die Werte in den Zeichen."""

    s: List[Quotient]
    """Die Kraefte auf seine Enden: ``k·d − f``."""

    d: List[Quotient]
    """Die Verschiebungen seiner Enden."""


@dataclass
class Fall:
    """Ein Lastfall oder eine Kombination, gerechnet -- alles Formeln."""

    name: str
    kombination: bool
    verschiebungen: Dict[str, Tuple[Quotient, Quotient, Optional[Quotient]]]
    """Je Knoten ``(u_x, u_z, φ)``; ``φ`` ist ``None``, wo die Drehung gestrichen ist."""

    teile: List[Teilergebnis]
    verlaeufe: Dict[str, List[Intervall]]
    """Je Stab seine Intervalle, vom Anfang zum Ende."""

    lagerkraefte: Dict[str, Tuple[Quotient, Quotient, Quotient]]
    """Je gehaltenen Knoten ``(R_x, R_z, M)``, auf das Tragwerk wirkend."""

    lastsumme: Tuple[Quotient, Quotient, Quotient]
    gleichgewicht: Tuple[Quotient, Quotient, Quotient]
    """Was in den Summen der Kraefte und der Momente um den Ursprung bleibt -- genau null."""

    vorgegeben: Dict[str, Tuple[Fraction, Fraction, Fraction]] = field(default_factory=dict)
    """Je Knoten, dessen Lager sich verschiebt: ``(u_x, u_z, φ)`` in L und rad."""


@dataclass
class Ergebnis:
    vereinfachung: Vereinfachung
    meldungen: List[Meldung] = field(default_factory=list)
    orte: Dict[str, Ort] = field(default_factory=dict)
    teilstaebe: List[Teilstab] = field(default_factory=list)
    unbekannte: List[str] = field(default_factory=list)
    """Je Unbekannte ein Name, fuer die Herleitung: ``u_x(K1)``, ``φ(K2)``, ``φ(S3, Ende)``."""

    K: List[Dict[int, Polynom]] = field(default_factory=list)
    """Die Steifigkeitsmatrix ohne Einheiten, je Zeile duenn."""

    rechte_seiten: Dict[str, Dict[str, Dict[int, Quotient]]] = field(default_factory=dict)
    """Je Fall und Zeichen die rechte Seite, duenn."""

    nenner: Polynom = EINS
    """Die Determinante, bis auf einen Faktor: der Nenner jeder Loesung vor dem Kuerzen."""

    faelle: List[Fall] = field(default_factory=list)
    beweglich: List[str] = field(default_factory=list)
    """Was sich ohne Widerstand bewegt, wenn das System beweglich ist."""

    @property
    def gueltig(self) -> bool:
        return not any(m.haelt_an for m in self.meldungen)

    @property
    def unendlich(self) -> bool:
        """Ob ein Stab unendlich steif ist -- dann ist jedes Ergebnis ein Grenzwert."""
        return any(t.stab.biegestarr or t.stab.dehnstarr for t in self.teilstaebe)

    def fall(self, name: str) -> Fall:
        return next(f for f in self.faelle if f.name == name)

    def unbestimmt(self) -> List[str]:
        """Die Knoten, deren Drehung gestrichen ist."""
        return [o.name for o in self.orte.values() if o.offen]


def rechnen(system: System) -> Ergebnis:
    """Das System, gerechnet -- oder, wo das nicht geht, die Meldungen dazu."""
    return _Rechnung(system).ergebnis


# ===========================================================================
# Die Rechnung
# ===========================================================================


@dataclass
class _Rechts:
    """Was ein Fall auf die rechten Seiten gibt, und was die Auswertung davon wieder braucht."""

    fall: Lastfall
    kombination: bool
    F: Dict[str, Dict[int, Quotient]]
    """Je Zeichen die rechte Seite."""

    lasten: Dict[int, Dict[str, List[st.Teillast]]]
    """Je Teilstab (Nummer in der Liste) und Zeichen seine Lasten, die Werte Zahlen."""

    f: Dict[int, Dict[str, List[Quotient]]]
    """Ebenso ihre arbeitsgleichen Knotenkraefte."""

    d0: Dict[int, List[Zahl_]]
    """Je Teilstab, den ein Lager verschiebt, die Verschiebungen seiner Enden."""

    knotenlasten: Dict[str, Tuple[Quotient, Quotient, Quotient]]
    """Je Ort die Lasten in den Zeichen: ``(F_x, F_z, M)``."""

    vorgegeben: Dict[str, Tuple[Fraction, Fraction, Fraction]]


class _Rechnung:
    def __init__(self, system: System) -> None:
        self.system = system
        self.vereinfachung = system.vereinfachung
        self.ergebnis = Ergebnis(system.vereinfachung)
        self.meldungen = self.ergebnis.meldungen
        self.knoten = system.knoten_nach_name()
        self.staebe = {s.name: s for s in system.staebe}
        v = self.vereinfachung
        self.alpha = v.ea if v.steifigkeit_fest else Polynom.variable(ALPHA)
        self.kappa = v.k if v.steifigkeit_fest else Polynom.variable(KAPPA)
        self.kappa_phi = v.k_phi if v.steifigkeit_fest else Polynom.variable(KAPPA_PHI)
        if not self._pruefen():
            return
        self._orte_und_teile()
        self._halt()
        self._drehungen()
        self._unbekannte()
        self._zusammenbauen()
        faelle = [(f, False) for f in system.lastfaelle]
        faelle += [(kombiniert(system.lastfaelle, k), True) for k in system.kombinationen]
        # Eine Kombination traegt Lasten ihrer Lastfaelle: was an ihnen nicht
        # stimmt, ist dort schon gemeldet.
        rechte = [self._rechte_seite(fall, kombination) for fall, kombination in faelle]
        if not self.ergebnis.gueltig:
            return
        spalten: List[Dict[int, Quotient]] = []
        je_fall: List[Dict[str, int]] = []
        for rechts in rechte:
            nummern = {}
            for zeichen, F in rechts.F.items():
                nummern[zeichen] = len(spalten)
                spalten.append(F)
            je_fall.append(nummern)
            self.ergebnis.rechte_seiten[rechts.fall.name] = rechts.F
        try:
            self.loesung = loese(self.ergebnis.K, spalten, grenze=GRENZE)
        except Singulaer:
            self._beweglich()
            return
        except ZuGross:
            self._melden(ZU_GROSS)
            return
        self.ergebnis.nenner = self.loesung.nenner
        for rechts, nummern in zip(rechte, je_fall):
            try:
                self.ergebnis.faelle.append(self._auswerten(rechts, nummern))
            except Unendlich:
                self._melden(T("Fall «{fall}»: ein unendlich steifer Stab müsste sich verformen, "
                               "und eine Kraft würde unendlich. Dort EI oder EA mit einem Faktor "
                               "statt ∞ angeben.", fall=rechts.fall.name))
                self.ergebnis.faelle.clear()
                return

    # -- Pruefen ----------------------------------------------------------

    def _melden(self, text: str, *elemente: str, fehler: bool = True) -> None:
        self.meldungen.append(Meldung(text, tuple(elemente), fehler))

    def _pruefen(self) -> bool:
        tragende = []
        self.geometrie: Dict[str, _Geometrie] = {}
        for stab_ in self.system.staebe:
            a, b = self.knoten.get(stab_.a), self.knoten.get(stab_.b)
            if a is None or b is None:
                self._melden(T("{stab_.name}: der Knoten «{knoten}» fehlt.", stab_=stab_,
                               knoten=stab_.a if a is None else stab_.b), stab_.name)
                continue
            if a.x == b.x and a.z == b.z:
                self._melden(T("{stab_.name} hat die Länge null.", stab_=stab_), stab_.name)
                continue
            if any(f is not None and f <= 0 for f in (stab_.EI, stab_.EA)):
                self._melden(verbunden((stab_.name, T("Dehn- und Biegesteifigkeit müssen grösser "
                                                      "als null sein.")), ": "), stab_.name)
                continue
            try:
                self.geometrie[stab_.name] = _geometrie(a, b)
            except ZuFein:
                self._melden(T("{stab_.name}: seine Länge lässt sich nicht genau rechnen, weil "
                               "die Koordinaten seiner Knoten zu viele Stellen haben. Kürzere "
                               "Brüche angeben, etwa 1/3 statt 0.3333333333333333.", stab_=stab_),
                             stab_.name)
                continue
            tragende.append(stab_)
        if not tragende and self.ergebnis.gueltig:
            self.meldungen.append(Meldung(T("Kein Stab – es gibt nichts zu rechnen."),
                                          fehler=False, unfertig=True))
        self.tragende = tragende
        return self.ergebnis.gueltig

    # -- Orte und Teilstaebe ---------------------------------------------

    def _ort(self, name: str) -> Ort:
        orte = self.ergebnis.orte
        if name not in orte:
            k = self.knoten[name]
            orte[name] = Ort(name=name, x=k.x, z=k.z)
        return orte[name]

    def _orte_und_teile(self) -> None:
        for stab_ in self.tragende:
            a, b = self.knoten[stab_.a], self.knoten[stab_.b]
            L, c, s = self.geometrie[stab_.name]
            stellen = [(Fraction(0), self._ort(a.name)), (Fraction(1), self._ort(b.name))]
            for k in self.knoten.values():
                if k.name not in (a.name, b.name):
                    t = _stelle_auf(a, b, k)
                    if t is not None:
                        stellen.append((t, self._ort(k.name)))
            stellen.sort(key=lambda e: e[0])
            EA = Polynom.variable(OMEGA) if stab_.dehnstarr else stab_.EA * self.alpha
            EI = Polynom.variable(OMEGA) if stab_.biegestarr else stab_.EI
            for nummer, ((t0, o0), (t1, o1)) in enumerate(zip(stellen, stellen[1:])):
                self.ergebnis.teilstaebe.append(Teilstab(
                    stab=stab_, nummer=nummer, a=o0, b=o1, t0=t0, t1=t1, x0=t0 * L,
                    L=(t1 - t0) * L, c=c, s=s,
                    gelenk_a=stab_.gelenk_a and t0 == 0, gelenk_b=stab_.gelenk_b and t1 == 1,
                    EA=_polynom(EA), EI=_polynom(EI)))
        for i, s1 in enumerate(self.tragende):
            for s2 in self.tragende[i + 1:]:
                if _kreuzen(*(self.knoten[n] for n in (s1.a, s1.b, s2.a, s2.b))):
                    self._melden(T("{s1.name} und {s2.name} kreuzen sich ohne Knoten – sie sind "
                                   "dort nicht verbunden.", s1=s1, s2=s2),
                                 s1.name, s2.name, fehler=False)

    # -- Halt, Drehungen, Unbekannte -------------------------------------

    def _halt(self) -> None:
        for lager in self.system.lager:
            ort = self.ergebnis.orte.get(lager.knoten)
            if ort is None:
                self._melden(T("{lager.name} am Knoten {lager.knoten}: dort ist kein Stab – das "
                               "Lager hält nichts.", lager=lager), lager.name, fehler=False)
                continue
            for i, halt in enumerate((lager.x, lager.z, lager.phi)):
                ort.fest[i] = ort.fest[i] or halt.fest
                ort.feder[i] += halt.feder

    def _drehungen(self) -> None:
        for t in self.ergebnis.teilstaebe:
            for ort, gelenk in ((t.a, t.gelenk_a), (t.b, t.gelenk_b)):
                if not gelenk:
                    ort.steif = True
        for ort in self.ergebnis.orte.values():
            if ort.feder[2]:
                ort.steif = True

    def _unbekannte(self) -> None:
        orte = self.ergebnis.orte
        nachbarn: Dict[str, set] = {name: set() for name in orte}
        for t in self.ergebnis.teilstaebe:
            nachbarn[t.a.name].add(t.b.name)
            nachbarn[t.b.name].add(t.a.name)
        an_ort: Dict[str, List[Tuple[Teilstab, str]]] = {name: [] for name in orte}
        for t in self.ergebnis.teilstaebe:
            if t.gelenk_a:
                an_ort[t.a.name].append((t, "a"))
            if t.gelenk_b:
                an_ort[t.b.name].append((t, "b"))
        namen = self.ergebnis.unbekannte
        for name in nummerierung(list(orte), nachbarn):
            ort = orte[name]
            for i, richtung in enumerate(RICHTUNGEN):
                if ort.fest[i] or (i == 2 and ort.offen):
                    continue
                ort.index[i] = len(namen)
                namen.append(f"φ({name})" if i == 2 else f"u_{richtung}({name})")
            for t, ende in an_ort[name]:
                t.gelenkindex[ende] = len(namen)
                wort = T("Anfang") if ende == "a" else T("Ende")
                namen.append(eingesetzt(f"φ({t.stab.name}, @ende)", "@ende", wort))
        for t in self.ergebnis.teilstaebe:
            t.abbildung = [*_ende(t, "a"), *_ende(t, "b")]
            t.k = [[_polynom(w) for w in zeile] for zeile in st.steifigkeit(t.L, t.EA, t.EI)]

    def _zusammenbauen(self) -> None:
        K: List[Dict[int, Polynom]] = [{} for _ in self.ergebnis.unbekannte]
        for t in self.ergebnis.teilstaebe:
            for l in range(6):
                for m in range(6):
                    klm = t.k[l][m]
                    if not klm:
                        continue
                    for i, bi in t.abbildung[l]:
                        for j, bj in t.abbildung[m]:
                            K[i][j] = K[i].get(j, NULL) + klm * (bi * bj)
        for ort in self.ergebnis.orte.values():
            for i, steifigkeit in enumerate((self.kappa, self.kappa, self.kappa_phi)):
                j = ort.index[i]
                if j is not None and ort.feder[i]:
                    K[j][j] = K[j].get(j, NULL) + _polynom(steifigkeit) * ort.feder[i]
        self.ergebnis.K = [{j: w for j, w in zeile.items() if w} for zeile in K]

    # -- Lasten -------------------------------------------------------------

    def _rechte_seite(self, fall: Lastfall, kombination: bool) -> _Rechts:
        """
        Die rechten Seiten eines Falls, je Zeichen eine. Was ein Lager
        vorgibt, das sich verschiebt, geht als Zwang ein: je Teilstab ``-k·d₀``
        seiner Enden, und eine Feder, deren Fusspunkt wandert, zieht mit
        ``k·u₀``.
        """
        melde = (lambda *_, **__: None) if kombination else self._melden
        n = len(self.ergebnis.unbekannte)
        F: Dict[str, Dict[int, Quotient]] = {}

        def dazu(zeichen: str, i: Optional[int], wert) -> None:
            if i is not None and wert:
                spalte = F.setdefault(zeichen, {})
                spalte[i] = spalte.get(i, NULLQ) + wert

        je_stab = self._stablasten(fall, melde)
        lasten: Dict[int, Dict[str, List[st.Teillast]]] = {}
        f: Dict[int, Dict[str, List[Quotient]]] = {}
        for nr, t in enumerate(self.ergebnis.teilstaebe):
            for zeichen, stablasten in je_stab.get(t.stab.name, {}).items():
                teil = st.aufteilen(stablasten, t.x0, t.x1, ende=t.t1 == 1)
                if not teil:
                    continue
                lasten.setdefault(nr, {})[zeichen] = teil
                fz = knotenlasten(t.L, teil)
                f.setdefault(nr, {})[zeichen] = fz
                for l, eintrag in enumerate(t.abbildung):
                    for i, b in eintrag:
                        dazu(zeichen, i, fz[l] * b)
        vorgegeben = self._vorgegeben(fall, melde)
        d0: Dict[int, List[Zahl_]] = {}
        for nr, t in enumerate(self.ergebnis.teilstaebe):
            d = _vorgegeben_lokal(t, vorgegeben)
            if not any(d):
                continue
            d0[nr] = d
            for l, eintrag in enumerate(t.abbildung):
                kd = sum((t.k[l][m] * d[m] for m in range(6) if d[m]), NULL)
                for i, b in eintrag:
                    dazu(ZWANG, i, als_quotient(kd * (-b)))
        for name, werte in vorgegeben.items():
            ort = self.ergebnis.orte[name]
            for i, steifigkeit in enumerate((self.kappa, self.kappa, self.kappa_phi)):
                if ort.feder[i] and not ort.fest[i]:
                    dazu(ZWANG, ort.index[i], als_quotient(_polynom(steifigkeit) * (ort.feder[i] * werte[i])))
        knotenlasten_: Dict[str, Tuple[Quotient, Quotient, Quotient]] = {}
        for last in fall.lasten:
            if not isinstance(last, Knotenlast):
                continue
            ort = self.ergebnis.orte.get(last.knoten)
            if ort is None:
                melde(T("Knotenlast am Knoten {last.knoten} (Fall «{fall.name}»): dort ist kein "
                        "Stab, der sie aufnimmt.", last=last, fall=fall), last.knoten)
                continue
            if last.M and ort.offen:
                melde(T("Moment am Knoten {last.knoten} (Fall «{fall.name}»): alle Stäbe sind "
                        "dort gelenkig angeschlossen, nichts nimmt es auf.", last=last,
                        fall=fall), last.knoten)
                continue
            kraft, moment = self.vereinfachung.zeichen("F"), self.vereinfachung.zeichen("M")
            werte = ((kraft, last.Fx), (kraft, last.Fz), (moment, last.M))
            alt = knotenlasten_.get(ort.name, (NULLQ, NULLQ, NULLQ))
            knotenlasten_[ort.name] = tuple(
                a + Quotient(symbol(z) * (faktor * w)) for a, ((z, faktor), w) in zip(alt, werte))
            for i, ((z, faktor), w) in enumerate(werte):
                dazu(z, ort.index[i], als_quotient(faktor * w))
        return _Rechts(fall=fall, kombination=kombination, F=F, lasten=lasten, f=f, d0=d0,
                       knotenlasten=knotenlasten_, vorgegeben=vorgegeben)

    def _stablasten(self, fall: Lastfall, melde) -> Dict[str, Dict[str, List[st.Teillast]]]:
        """Je Stab und Zeichen seine Lasten in seinen Achsen, ueber die ganze Laenge gezaehlt."""
        je_stab: Dict[str, Dict[str, List[st.Teillast]]] = {}
        tragend = {s.name for s in self.tragende}
        for last in fall.lasten:
            if not isinstance(last, Stablast):
                continue
            stab_ = self.staebe.get(last.stab)
            if stab_ is None:
                melde(T("Eine Last im Fall «{fall.name}» liegt auf «{last.stab}», den es nicht "
                        "gibt.", fall=fall, last=last))
                continue
            if stab_.name not in tragend:
                continue
            teil = _lokal(last, self.geometrie[stab_.name], self.vereinfachung)
            if isinstance(teil, str):
                melde(T("{stab_.name}, Lastfall «{fall.name}»: {teil}", stab_=stab_, fall=fall,
                        teil=teil), stab_.name)
                continue
            zeichen, stuecke = teil
            je_stab.setdefault(stab_.name, {}).setdefault(zeichen, []).extend(stuecke)
        return je_stab

    def _vorgegeben(self, fall: Lastfall, melde) -> Dict[str, Tuple[Fraction, Fraction, Fraction]]:
        """
        Je Ort, wie weit seine Lager ihn in diesem Fall verschieben und drehen
        -- alle seine Lasten :class:`Lagerverschiebung` zusammen. Vorgeben kann
        das nur ein Lager, das in dieser Richtung haelt, fest oder mit einer
        Feder; sonst bliebe es ohne Wirkung, und es ist gemeldet.
        """
        heraus: Dict[str, Tuple[Fraction, Fraction, Fraction]] = {}
        for last in fall.lasten:
            if not isinstance(last, Lagerverschiebung):
                continue
            ort = self.ergebnis.orte.get(last.knoten)
            if ort is None:
                melde(T("Lagerverschiebung am Knoten {last.knoten} (Fall «{fall.name}»): dort "
                        "ist kein Stab, den sie verschiebt.", last=last, fall=fall), last.knoten)
                continue
            haelt = [ort.fest[i] or bool(ort.feder[i]) for i in range(3)]
            if (last.ux and not haelt[0]) or (last.uz and not haelt[1]):
                melde(T("Lagerverschiebung am Knoten {last.knoten} (Fall «{fall.name}»): dort "
                        "hält kein Lager in dieser Richtung, fest oder mit einer Feder.",
                        last=last, fall=fall), last.knoten)
                continue
            if last.phi and not haelt[2]:
                melde(T("Lagerverdrehung am Knoten {last.knoten} (Fall «{fall.name}»): dort "
                        "hält kein Lager die Drehung, fest oder mit einer Feder.",
                        last=last, fall=fall), last.knoten)
                continue
            alt = heraus.get(ort.name, (Fraction(0),) * 3)
            heraus[ort.name] = (alt[0] + last.ux, alt[1] + last.uz, alt[2] + last.phi)
        return heraus

    # -- Beweglich ----------------------------------------------------------

    def _beweglich(self) -> None:
        """
        Was sich ohne Widerstand bewegt: eine Loesung von ``K·x = 0`` -- mit
        Zahlen fuer die Verhaeltnisse, denn eine Bewegung ohne Widerstand
        haengt an der Verbindung, nicht an einer Zahl.
        """
        x = _bewegung(self.ergebnis.K, len(self.ergebnis.unbekannte), {
            ALPHA: 1, KAPPA: 1, KAPPA_PHI: 1, OMEGA: 1})
        bewegt: List[str] = []
        verschoben = False
        for ort in self.ergebnis.orte.values():
            indizes = [i for i in ort.index if i is not None]
            verschoben = verschoben or any(x[i] for i in ort.index[:2] if i is not None)
            if ort.name not in bewegt and any(x[i] for i in indizes):
                bewegt.append(ort.name)
        for t in self.ergebnis.teilstaebe:
            if t.stab.name not in bewegt and any(x[i] for i in t.gelenkindex.values()):
                bewegt.append(t.stab.name)
        self.ergebnis.beweglich = bewegt
        liste = aufgezaehlt(bewegt) if bewegt else T("ein Teil")
        rat = T("Es fehlt ein Lager, ein Stab oder ein Gelenk ist zu viel.")
        self._melden(
            T("Das System ist beweglich – die Steifigkeitsmatrix ist singulär und lässt sich "
              "nicht invertieren. Ohne Widerstand bewegen sich: {liste}. {rat}",
              liste=liste, rat=rat), *bewegt)

    # -- Auswerten ----------------------------------------------------------

    def _grenzwert(self, zaehler: Polynom, nenner: Polynom) -> Quotient:
        if OMEGA in zaehler.variablen or OMEGA in nenner.variablen:
            return grenzwert(zaehler, nenner, OMEGA)
        return Quotient(zaehler, nenner)

    def _auswerten(self, rechts: _Rechts, nummern: Dict[str, int]) -> Fall:
        """
        Alles, was ein Fall tut. Gerechnet wird mit den Zaehlern ueber der
        Determinante ``D``, die Zeichen schon dabei -- gekuerzt, und wo noetig
        der Grenzwert genommen, wird erst, was herauskommt: so je Wert einmal.
        """
        D = self.loesung.nenner
        y = {z: self.loesung.zaehler[nr] for z, nr in nummern.items()}
        zeichen = {z: symbol(z) for z in ZEICHEN}

        def unbekannte(i: int) -> Polynom:
            """Der Zaehler der Unbekannten ``i``, mit den Zeichen."""
            return sum((zeichen[z] * werte[i] for z, werte in y.items() if werte[i]), NULL)

        zaehler = [unbekannte(i) for i in range(len(self.ergebnis.unbekannte))]

        verschiebungen = {}
        for name, ort in self.ergebnis.orte.items():
            werte = []
            for i in range(3):
                if i == 2 and ort.offen:
                    werte.append(None)
                    continue
                w = zaehler[ort.index[i]] if ort.index[i] is not None else NULL
                if ort.fest[i] and name in rechts.vorgegeben:
                    w = w + D * rechts.vorgegeben[name][i]
                werte.append(self._grenzwert(w, D))
            verschiebungen[name] = tuple(werte)

        teile: List[Teilergebnis] = []
        kraefte: List[List[Polynom]] = []
        for nr, t in enumerate(self.ergebnis.teilstaebe):
            d = [sum((zaehler[i] * b for i, b in eintrag), NULL) for eintrag in t.abbildung]
            if nr in rechts.d0:
                d = [w + D * d0 for w, d0 in zip(d, rechts.d0[nr])]
            f = [NULL] * 6
            for z, fz in rechts.f.get(nr, {}).items():
                f = [w + zeichen[z] * c.konstante() for w, c in zip(f, fz)]
            s = [sum((t.k[l][m] * d[m] for m in range(6) if d[m] and t.k[l][m]), NULL) - D * f[l]
                 for l in range(6)]
            kraefte.append(s)
            lasten = [_mal(last, zeichen[z])
                      for z, stuecke in rechts.lasten.get(nr, {}).items() for last in stuecke]
            teile.append(Teilergebnis(teil=t, lasten=lasten,
                                      s=[self._grenzwert(w, D) for w in s],
                                      d=[self._grenzwert(w, D) for w in d]))

        verlaeufe: Dict[str, List[Intervall]] = {}
        for te in teile:
            t = te.teil
            stuecke = ebener_verlauf(
                L=t.L, x0=t.x0, s=te.s, d=te.d, lasten=te.lasten, EA=als_quotient(t.EA),
                EI=als_quotient(t.EI), art=GenauesPolynom, dehnstarr=t.stab.dehnstarr,
                biegestarr=t.stab.biegestarr)
            verlaeufe.setdefault(t.stab.name, []).extend(intervall(i, t.c, t.s) for i in stuecke)

        lagerkraefte, lastsumme, rest = self._gleichgewicht(rechts, teile, kraefte, D)
        return Fall(name=rechts.fall.name, kombination=rechts.kombination,
                    verschiebungen=verschiebungen, teile=teile, verlaeufe=verlaeufe,
                    lagerkraefte=lagerkraefte, lastsumme=lastsumme, gleichgewicht=rest,
                    vorgegeben=rechts.vorgegeben)

    def _gleichgewicht(self, rechts: _Rechts, teile: Sequence[Teilergebnis],
                       kraefte: Sequence[List[Polynom]], D: Polynom):
        """
        Die Lagerkraefte -- was die Staebe am Knoten abgeben, weniger seine
        Last --, die Summe der Lasten und was im Gleichgewicht bleibt: die
        Kraefte und die Momente um den Ursprung, genau null. Gerechnet mit
        den Zaehlern ueber ``D`` (``kraefte`` je Teilstab): das Gleichgewicht
        gilt schon dort, fuer jedes Ω.
        """
        summen: Dict[str, List[Polynom]] = {name: [NULL] * 3 for name in self.ergebnis.orte}
        lasten = [NULLQ] * 3
        for te, s in zip(teile, kraefte):
            t = te.teil
            for ort, o, gelenk in ((t.a, 0, t.gelenk_a), (t.b, 3, t.gelenk_b)):
                summe = summen[ort.name]
                summe[0] = summe[0] + s[o] * t.c - s[o + 1] * t.s
                summe[1] = summe[1] + s[o] * t.s + s[o + 1] * t.c
                if not gelenk:
                    summe[2] = summe[2] + s[o + 2]
            # Die Lasten des Teilstabs als Kraft und Moment um den Ursprung.
            x_a, z_a = t.a.x, t.a.z
            for last in te.lasten:
                if isinstance(last, st.Punkt):
                    fx, fz = _im_system(t, last.Px, last.Py)
                    x, z = x_a + t.c * last.a, z_a + t.s * last.a
                    _addiere(lasten, x, z, fx, fz, als_quotient(last.M))
                    continue
                px = GenauesPolynom.durch(last.a, last.px_a, last.b, last.px_b)
                py = GenauesPolynom.durch(last.a, last.py_a, last.b, last.py_b)
                m = GenauesPolynom.durch(last.a, last.m_a, last.b, last.m_b)
                gx, gz = px * t.c - py * t.s, px * t.s + py * t.c
                X = GenauesPolynom((x_a, t.c))
                Z = GenauesPolynom((z_a, t.s))
                lasten[0] = lasten[0] + gx.integral(last.a, last.b)
                lasten[1] = lasten[1] + gz.integral(last.a, last.b)
                lasten[2] = lasten[2] + (X * gz - Z * gx + m).integral(last.a, last.b)
        for name, (fx, fz, m) in rechts.knotenlasten.items():
            ort = self.ergebnis.orte[name]
            _addiere(lasten, ort.x, ort.z, fx, fz, m)
        # Eine Last hat nur Zahlen und Zeichen: ihr Nenner ist eine Zahl, und
        # die ist im Quotient immer 1 -- der Zaehler ist die ganze Last.
        rest = [D * w.zaehler for w in lasten]
        lager: Dict[str, Tuple[Quotient, Quotient, Quotient]] = {}
        for name, ort in self.ergebnis.orte.items():
            if not ort.gehalten:
                continue
            last = rechts.knotenlasten.get(name, (NULLQ, NULLQ, NULLQ))
            kraft = [a - D * b.zaehler for a, b in zip(summen[name], last)]
            lager[name] = tuple(self._grenzwert(w, D) for w in kraft)
            rest[0] = rest[0] + kraft[0]
            rest[1] = rest[1] + kraft[1]
            rest[2] = rest[2] + kraft[2] + kraft[1] * ort.x - kraft[0] * ort.z
        return lager, tuple(lasten), tuple(NULLQ if not w else Quotient(w, D) for w in rest)


# ===========================================================================
# Hilfen
# ===========================================================================


def _polynom(w) -> Polynom:
    return w if isinstance(w, Polynom) else Polynom.aus_koeffizient(w)


def _stelle_auf(a, b, p) -> Optional[Fraction]:
    """Wo ``p`` auf der Strecke a-b liegt, als Anteil ihrer Laenge -- ``None``, wenn daneben oder an einem Ende."""
    dx, dz = b.x - a.x, b.z - a.z
    wx, wz = p.x - a.x, p.z - a.z
    if dx * wz - dz * wx:
        return None
    t = (wx * dx + wz * dz) / (dx * dx + dz * dz)
    return t if 0 < t < 1 else None


def _kreuzen(p1, p2, q1, q2) -> bool:
    """Ob sich die Strecken p1-p2 und q1-q2 im Innern beider treffen -- genau."""
    rx, rz = p2.x - p1.x, p2.z - p1.z
    sx, sz = q2.x - q1.x, q2.z - q1.z
    nenner = rx * sz - rz * sx
    if not nenner:
        return False
    wx, wz = q1.x - p1.x, q1.z - p1.z
    t = (wx * sz - wz * sx) / nenner
    u = (wx * rz - wz * rx) / nenner
    return 0 < t < 1 and 0 < u < 1


def _richtung(richtung: Lastrichtung, c, s) -> Tuple[Zahl_, Zahl_]:
    """``(p_x, p_y)`` in den Achsen des Stabs (y links) je Einheit einer Last in dieser Richtung."""
    return {
        Lastrichtung.SENKRECHT: (-s, -c),
        Lastrichtung.WAAGRECHT: (c, -s),
        Lastrichtung.QUER: (0, -1),
        Lastrichtung.LAENGS: (1, 0),
    }[richtung]


#: Laenge und Richtung eines Stabs: ``(L, cos, sin)``, genau.
_Geometrie = Tuple[Koeffizient, Koeffizient, Koeffizient]


def _geometrie(a: Knoten, b: Knoten) -> _Geometrie:
    """
    Laenge und Richtung des Stabs von ``a`` nach ``b``, genau --
    :class:`~opencivil.algebra.zahl.ZuFein`, wo die Wurzel nicht geht.
    """
    dx, dz = b.x - a.x, b.z - a.z
    L = wurzel(dx * dx + dz * dz)
    return L, geteilt(dx, L), geteilt(dz, L)


def _lokal(last: Stablast, geometrie: _Geometrie,
           vereinfachung: Vereinfachung) -> Union[str, Tuple[str, List[st.Teillast]]]:
    """
    Eine Last in den Achsen ihres Stabs (``geometrie``), ueber seine ganze
    Laenge gezaehlt -- mit dem Zeichen, in dem sie gerechnet wird, die Werte
    Zahlen. Oder ein Satz, warum nicht.
    """
    zeichen = ZEICHEN_DER_LAST.get(last.art)
    if zeichen is None:
        return T("ein Linienmoment gibt es im Balkensystem analytisch nicht.")
    von, bis = last.von, Fraction(1) if last.bis is None else last.bis
    if last.art.verteilt:
        if not 0 <= von < bis <= 1:
            return T("die Last reicht von {von} bis {bis} der Stablänge; möglich ist 0 bis 1.",
                     von=von, bis=bis)
    elif not 0 <= von <= 1:
        return T("die Last steht bei {von} der Stablänge; möglich ist 0 bis 1.", von=von)
    L, c, s = geometrie
    zeichen, faktor = vereinfachung.zeichen(zeichen)
    wa = last.wert_a * faktor
    wb = wa if last.wert_b is None else last.wert_b * faktor
    x_a, x_b = von * L, bis * L
    if last.art is Lastart.MOMENT:
        return zeichen, [st.Punkt(x_a, 0, 0, wa)]
    ex, ey = _richtung(last.richtung, c, s)
    if last.art is Lastart.EINZELLAST:
        return zeichen, [st.Punkt(x_a, ex * wa, ey * wa, 0)]
    if last.projiziert and last.richtung.im_system:
        # Je Meter Projektion: senkrecht |cos α|, waagrecht |sin α| je Meter Stab.
        anteil = abs(c) if last.richtung is Lastrichtung.SENKRECHT else abs(s)
        ex, ey = ex * anteil, ey * anteil
    return zeichen, [st.Strecke(x_a, x_b, ex * wa, ex * wb, ey * wa, ey * wb, 0, 0)]


def _mal(last: st.Teillast, faktor: Polynom) -> st.Teillast:
    """Die Last mit ihrem Zeichen: jeder Wert mal ``faktor``."""
    q = Quotient(faktor)
    if isinstance(last, st.Punkt):
        return st.Punkt(last.a, q * last.Px, q * last.Py, q * last.M)
    return st.Strecke(last.a, last.b, *(q * w for w in (last.px_a, last.px_b, last.py_a, last.py_b,
                                                        last.m_a, last.m_b)))


def _ende(t: Teilstab, ende: str) -> List[List[Tuple[int, Zahl_]]]:
    """Wie ``u``, ``v`` und ``θ`` eines Stabendes an den Unbekannten haengen."""
    ort, gelenk = (t.a, t.gelenk_a) if ende == "a" else (t.b, t.gelenk_b)
    ix, iz, iphi = ort.index

    def anteile(*paare: Tuple[Optional[int], Zahl_]) -> List[Tuple[int, Zahl_]]:
        return [(i, b) for i, b in paare if i is not None and b]

    u = anteile((ix, t.c), (iz, t.s))
    v = anteile((ix, -t.s), (iz, t.c))
    if gelenk:
        theta = [(t.gelenkindex[ende], 1)]
    else:
        theta = anteile((iphi, 1))
    return [u, v, theta]


def _vorgegeben_lokal(t: Teilstab, vorgegeben: Dict[str, Tuple[Fraction, Fraction, Fraction]]) -> List[Zahl_]:
    """
    Die Verschiebungen seiner Enden, die die Lager vorgeben, in seinen Achsen
    -- nur was fest gehalten ist: eine Feder gibt ihren Fusspunkt vor, nicht
    den Ort. Ein Gelenkende dreht sich frei.
    """
    d0: List[Zahl_] = [0] * 6
    for ort, gelenk, o in ((t.a, t.gelenk_a, 0), (t.b, t.gelenk_b, 3)):
        if ort.name not in vorgegeben:
            continue
        ux, uz, phi = (w if ort.fest[i] else 0 for i, w in enumerate(vorgegeben[ort.name]))
        d0[o:o + 3] = [t.c * ux + t.s * uz, -t.s * ux + t.c * uz, 0 if gelenk else phi]
    return d0


def _im_system(t: Teilstab, su, sv):
    """Eine Kraft ``(s_u, s_v)`` in den Achsen des Stabs als ``(F_x, F_z)`` im System."""
    su, sv = als_quotient(su), als_quotient(sv)
    return su * t.c - sv * t.s, su * t.s + sv * t.c


def _addiere(summe: List[Quotient], x, z, fx, fz, m) -> None:
    """Kraft ``(fx, fz)`` am Punkt ``(x, z)`` und Moment ``m`` zur Summe: Kraft und Moment um den Ursprung."""
    summe[0] = summe[0] + fx
    summe[1] = summe[1] + fz
    summe[2] = summe[2] + m + fz * x - fx * z


def _bewegung(K: Sequence[Dict[int, Polynom]], n: int, werte: Dict[str, int]) -> List[Koeffizient]:
    """
    Ein ``x ≠ 0`` mit ``K·x = 0``, die Veraenderlichen eingesetzt -- genau,
    nach Gauss-Jordan: die erste Spalte ohne Pivot ist frei.
    """
    zeilen = [{j: w.wert(werte) for j, w in z.items()} for z in K]
    zeilen = [{j: w for j, w in z.items() if w} for z in zeilen]
    pivot_zeile: Dict[int, Dict[int, Koeffizient]] = {}
    frei = None
    for k in range(n):
        p = next((z for z in zeilen if k in z), None)
        if p is None:
            frei = k
            break
        zeilen.remove(p)
        a = p[k]
        p = {j: geteilt(w, a) for j, w in p.items()}
        for i, z in enumerate(zeilen):
            if k in z:
                f = z[k]
                neu = dict(z)
                for j, w in p.items():
                    neu[j] = neu.get(j, 0) - f * w
                zeilen[i] = {j: w for j, w in neu.items() if w}
        for q in pivot_zeile.values():
            if k in q:
                f = q[k]
                for j, w in p.items():
                    q[j] = q.get(j, 0) - f * w
                for j in [j for j, w in q.items() if not w]:
                    del q[j]
        pivot_zeile[k] = p
    x: List[Koeffizient] = [0] * n
    if frei is None:
        return x
    x[frei] = 1
    for k, p in pivot_zeile.items():
        x[k] = -p.get(frei, 0)
    return x
