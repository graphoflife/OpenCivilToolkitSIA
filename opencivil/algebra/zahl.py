"""
opencivil/algebra/zahl.py -- exakte Zahlen: Brueche und Quadratwurzeln.

VERANTWORTUNG:
Die Knoten des Balkensystems analytisch liegen auf Bruechen von L; ein
schraeger Stab ist darum √(Δx² + Δz²) lang, unter 45° √2·L, und sein Sinus
ist 1/√2. Eine :class:`Zahl` ist eine Summe von Bruechen mal Wurzeln
quadratfreier ganzer Zahlen, etwa ``3/2 + √2/4``: + − × ÷ gehen damit
genau, und das Vorzeichen ist sicher (:func:`vorzeichen`).

EIN BRUCH BLEIBT EIN BRUCH:
Was rational ist, ist ein ``Fraction`` oder, wo es ganz
ist, ein ``int`` -- nie eine Zahl: eine Zahl traegt immer eine Wurzel. So
rechnet ein System ohne schraege Staebe mit Bruechen allein, meist mit
ganzen Zahlen, und die rechnet Python zwanzigmal schneller als einen Bruch.
Gleiche Werte sind gleich, wie immer sie entstanden sind: ``2 ==
Fraction(2)``. Ein :data:`Koeffizient` ist eines der drei; eine Kommazahl
nie, auch nicht als Eingabe (:func:`koeffizient`). Geteilt wird darum nur
mit :func:`geteilt` -- ``1 / 2`` gaebe eine Kommazahl.

UNTER DER WURZEL:
steht eine quadratfreie ganze Zahl: √12 ist 2·√3, und √6·√10 = 2·√15.
Sie zu finden heisst, die Zahl in Primfaktoren zu zerlegen, und bei einer
grossen dauerte das Stunden. Gesucht wird darum nur bis zu einer Grenze:
:func:`wurzel` bis :data:`SUCHE` -- weiter, und sie meldet :class:`ZuFein`
--, :func:`wurzel_kurz` bis :data:`KURZ`, und dort gibt sie auch auf, wo
mehr als KURZ unter der Wurzel bliebe: eine Wurzel mit neunstelligem
Radikanden liest ohnehin niemand. Ein Quadrat erkennt die Suche sofort,
wie gross es auch ist: √(Δz²) eines senkrechten Stabs geht immer.

GANZE ZAHLEN UEBER EINEM NENNER:
Gespeichert sind ganze Zahlen vor den Wurzeln und ein gemeinsamer Nenner,
``(6 + √2)/4`` statt ``3/2 + √2/4``. Ein Bruch kuerzte nach jedem Schritt
fuer sich; so wird nach Mal und Plus einmal gekuerzt, und ganze Zahlen
rechnet Python um ein Vielfaches schneller. Die Glieder als Brueche gibt
:attr:`Zahl.glieder`.

KEHRWERT UND VORZEICHEN:
Beide ueber die Konjugierten. Die Zahlen unter den Wurzeln werden dafuer
nicht in Primzahlen zerlegt, nur in teilerfremde Bausteine
(:func:`_bausteine`): aus √6 und √10 werden 2, 3 und 5. Zu einem Baustein
b kehrt die Konjugierte das Vorzeichen jedes Glieds, unter dessen Wurzel b
steht; malgenommen mit ihr faellt b weg, denn (a + c·√b)·(a − c·√b) =
a² − c²·b. Nach allen Bausteinen bleibt ein Bruch, und der Kehrwert ist
das Produkt der Konjugierten durch ihn.

Das Vorzeichen von a + c·√b, a und c ohne b: haben a und c dasselbe, ist
es das; sonst entscheidet a² − c²·b, rekursiv. Vorher die Kommazahl: liegt
sie weit genug von null, steht es schon fest.
"""

from __future__ import annotations

import math
from fractions import Fraction
from functools import lru_cache
from typing import Dict, Iterable, List, Optional, Tuple, Union

from opencivil.core.sprache import T

__all__ = ["KURZ", "Koeffizient", "SUCHE", "Zahl", "ZuFein", "geteilt", "koeffizient",
           "vorzeichen", "wurzel", "wurzel_kurz"]

#: Der groesste Radikand einer kurzen Wurzel (:func:`wurzel_kurz`): √9973
#: liest man noch, √144072009 nicht mehr.
KURZ = 10_000

#: Bis zu diesem Teiler sucht :func:`wurzel` -- eine halbe Million Divisionen,
#: eine Zehntelsekunde. Damit geht die Wurzel aus jeder Zahl unter 10¹⁸ und
#: aus jeder, deren Teiler ueber der Grenze ein Quadrat bilden.
SUCHE = 1_000_000


class ZuFein(ArithmeticError):
    """Die Wurzel aus ``x`` liesse sich nur mit Teilern ueber :data:`SUCHE` vereinfachen."""

    def __init__(self, x) -> None:
        super().__init__(T("Die Wurzel aus {x} lässt sich nicht vereinfachen: die Suche nach "
                           "ihren Teilern dauerte zu lange.", x=x))
        self.x = x

#: Ein Glied einer :class:`Zahl`: die quadratfreie Zahl unter der Wurzel und der Bruch davor.
Glied = Tuple[int, Fraction]

#: Die Teile einer :class:`Zahl`: je quadratfreie Zahl unter der Wurzel die ganze Zahl davor.
Teile = Tuple[Tuple[int, int], ...]


class Zahl:
    """
    ``(Σ n·√m)/d`` -- je Teil eine ganze Zahl ``n`` ungleich null vor einer
    quadratfreien Zahl ``m``, nach ``m`` geordnet, mindestens ein ``m > 1``;
    darunter der Nenner ``d > 0``, mit allen ``n`` zusammen teilerfremd. So
    hat jeder Wert genau eine Form. Sie entsteht aus :func:`wurzel` und beim
    Rechnen; was dabei rational wird, ist ein Bruch.
    """

    __slots__ = ("teile", "nenner")

    def __init__(self, teile: Teile, nenner: int) -> None:
        # Nur aus _gekuerzt: geordnet, ohne Null, mit einer Wurzel, gekuerzt.
        self.teile = teile
        self.nenner = nenner

    @property
    def glieder(self) -> Tuple[Glied, ...]:
        """Je Wurzel der Bruch davor, ``((m, c), …)``, nach ``m`` geordnet."""
        return tuple((m, Fraction(n, self.nenner)) for m, n in self.teile)

    # -- Rechnen ----------------------------------------------------------

    def __add__(self, anderes):
        return self._summe(anderes, 1)

    __radd__ = __add__

    def __sub__(self, anderes):
        return self._summe(anderes, -1)

    def __rsub__(self, anderes):
        return (-self)._summe(anderes, 1)

    def _summe(self, anderes, vz: int):
        o = _teile(anderes)
        if o is None:
            return NotImplemented
        teile, d2 = o
        d1 = self.nenner
        if d1 == d2:
            summe = dict(self.teile)
            for m, n in teile:
                summe[m] = summe.get(m, 0) + vz * n
            return _gekuerzt(summe, d1)
        summe = {m: n * d2 for m, n in self.teile}
        for m, n in teile:
            summe[m] = summe.get(m, 0) + vz * n * d1
        return _gekuerzt(summe, d1 * d2)

    def __neg__(self) -> "Zahl":
        return Zahl(tuple((m, -n) for m, n in self.teile), self.nenner)

    def __pos__(self) -> "Zahl":
        return self

    def __mul__(self, anderes):
        o = _teile(anderes)
        if o is None:
            return NotImplemented
        teile, d2 = o
        if not teile:
            return 0
        produkt: Dict[int, int] = {}
        for m1, n1 in self.teile:
            for m2, n2 in teile:
                if m1 == 1 or m2 == 1:
                    m, n = m1 * m2, n1 * n2
                elif m1 == m2:
                    m, n = 1, n1 * n2 * m1
                else:
                    t = math.gcd(m1, m2)
                    m, n = (m1 // t) * (m2 // t), n1 * n2 * t
                produkt[m] = produkt.get(m, 0) + n
        return _gekuerzt(produkt, self.nenner * d2)

    __rmul__ = __mul__

    def __truediv__(self, anderes):
        if isinstance(anderes, Zahl):
            return self * anderes.kehrwert()
        o = _teile(anderes)
        if o is None:
            return NotImplemented
        teile, q = o
        if not teile:
            raise ZeroDivisionError(T("Durch null geteilt."))
        p = teile[0][1]  # durch p/q heisst mal q/p, der Nenner positiv
        if p < 0:
            p, q = -p, -q
        return _gekuerzt({m: n * q for m, n in self.teile}, self.nenner * p)

    def __rtruediv__(self, anderes):
        if _teile(anderes) is None:
            return NotImplemented
        return self.kehrwert() * anderes

    def __pow__(self, n):
        if not isinstance(n, int):
            return NotImplemented
        if n < 0:
            return self.kehrwert() ** -n
        ergebnis: Koeffizient = 1
        basis: Koeffizient = self
        while n:
            if n & 1:
                ergebnis = ergebnis * basis
            n >>= 1
            if n:
                basis = basis * basis
        return ergebnis

    def kehrwert(self) -> "Koeffizient":
        """``1/x`` -- das Produkt der Konjugierten durch den Bruch, der mit ihnen bleibt."""
        zaehler: Koeffizient = 1
        nenner: Koeffizient = self
        for b in _bausteine(m for m, _ in self.teile):
            if not isinstance(nenner, Zahl):
                break
            konjugiert = nenner._konjugiert(b)
            zaehler, nenner = zaehler * konjugiert, nenner * konjugiert
        return geteilt(zaehler, nenner)

    def _konjugiert(self, b: int) -> "Zahl":
        """Dieselbe Zahl, das Vorzeichen jedes Teils mit ``b`` unter der Wurzel gekehrt."""
        return Zahl(tuple((m, -n if m % b == 0 else n) for m, n in self.teile), self.nenner)

    # -- Vergleichen ------------------------------------------------------

    def __eq__(self, anderes):
        if isinstance(anderes, Zahl):
            return self.teile == anderes.teile and self.nenner == anderes.nenner
        if isinstance(anderes, (int, Fraction, float)):
            return False  # eine Zahl ist nie rational
        return NotImplemented

    def __hash__(self) -> int:
        return hash((self.teile, self.nenner))

    def __bool__(self) -> bool:
        return True

    def _vergleich(self, anderes) -> Optional[int]:
        differenz = self.__sub__(anderes)
        return None if differenz is NotImplemented else vorzeichen(differenz)

    def __lt__(self, anderes):
        s = self._vergleich(anderes)
        return NotImplemented if s is None else s < 0

    def __le__(self, anderes):
        s = self._vergleich(anderes)
        return NotImplemented if s is None else s <= 0

    def __gt__(self, anderes):
        s = self._vergleich(anderes)
        return NotImplemented if s is None else s > 0

    def __ge__(self, anderes):
        s = self._vergleich(anderes)
        return NotImplemented if s is None else s >= 0

    def __abs__(self) -> "Zahl":
        return -self if vorzeichen(self) < 0 else self

    def __float__(self) -> float:
        # n/d teilt ganze Zahlen beliebiger Groesse auf die naechste Kommazahl.
        return math.fsum(n / self.nenner * math.sqrt(m) for m, n in self.teile)

    def __str__(self) -> str:
        teile = []
        for m, c in self.glieder:
            if m == 1:
                teile.append(str(c))
            elif c == 1:
                teile.append(f"√{m}")
            elif c == -1:
                teile.append(f"-√{m}")
            else:
                teile.append(f"{c}·√{m}")
        return " + ".join(teile).replace("+ -", "- ")

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self})"


#: Ein Koeffizient eines Polynoms: eine ganze Zahl, ein Bruch oder eine :class:`Zahl` mit Wurzel.
Koeffizient = Union[int, Fraction, Zahl]


def koeffizient(x) -> Koeffizient:
    """
    ``x`` als Koeffizient: ein ganzer Bruch als ``int``. Eine Kommazahl
    nicht -- genau rechnet nur, was genau gegeben ist.
    """
    if isinstance(x, Fraction):
        return x.numerator if x.denominator == 1 else x
    if isinstance(x, (int, Zahl)):
        return x
    raise TypeError(T("Genau rechnet nur ein Bruch oder eine Wurzel, nicht {x}.", x=repr(x)))


def geteilt(a: Koeffizient, b: Koeffizient) -> Koeffizient:
    """``a/b`` genau: ganz, wo es aufgeht, sonst ein Bruch oder eine Zahl -- nie eine Kommazahl."""
    if isinstance(a, int) and isinstance(b, int):
        if not b:
            raise ZeroDivisionError(T("Durch null geteilt."))
        q, r = divmod(a, b)
        return Fraction(a, b) if r else q
    q = a / b
    return q.numerator if isinstance(q, Fraction) and q.denominator == 1 else q


def wurzel(x) -> Koeffizient:
    """
    ``√x`` eines Bruchs ``x ≥ 0`` -- ein Bruch, wo sie aufgeht: √(9/4) = 3/2,
    √(1/2) = √2/2. :class:`ZuFein`, wo die Suche bis :data:`SUCHE` nicht reicht.
    """
    w = _wurzel(x, SUCHE)
    if w is None:
        raise ZuFein(x)
    return w


def wurzel_kurz(x) -> Optional[Koeffizient]:
    """
    ``√x`` wie :func:`wurzel`, aber nur, wo sie kurz ist: der Radikand nach
    dem Kuerzen hoechstens :data:`KURZ` -- sonst None. Gesucht wird nur bis
    dorthin; √(3·10007²) ist 10007·√3 und kurz.
    """
    return _wurzel(x, KURZ, hoechstens=KURZ)


def _wurzel(x, suche: int, hoechstens: Optional[int] = None) -> Optional[Koeffizient]:
    """
    ``√x`` mit Teilern bis ``suche`` und einem Radikanden hoechstens
    ``hoechstens`` -- None, wo eines nicht reicht.
    """
    x = koeffizient(x)
    if isinstance(x, Zahl):
        raise ValueError(T("Eine Wurzel geht hier nur aus einem Bruch, nicht aus {x}.", x=x))
    if x < 0:
        raise ValueError(T("Keine Wurzel aus der negativen Zahl {x}.", x=x))
    if not x:
        return 0
    zerlegt = _quadratfrei(x.numerator * x.denominator, suche)
    if zerlegt is None or (hoechstens is not None and zerlegt[1] > hoechstens):
        return None
    s, m = zerlegt
    return _gekuerzt({m: s}, x.denominator)


def vorzeichen(x: Koeffizient) -> int:
    """−1, 0 oder 1 -- genau, auch mit Wurzeln."""
    if not isinstance(x, Zahl):
        return (x > 0) - (x < 0)
    genaehert = _vorzeichen_genaehert(x)
    if genaehert:
        return genaehert
    # Der Nenner ist positiv: das Vorzeichen ist das der Teile.
    b = _bausteine(m for m, _ in x.teile)[0]
    ohne = _gekuerzt({m: n for m, n in x.teile if m % b}, 1)
    mit = _gekuerzt({m // b: n for m, n in x.teile if m % b == 0}, 1)
    s_ohne, s_mit = vorzeichen(ohne), vorzeichen(mit)
    if s_mit == 0 or s_ohne == s_mit:
        return s_ohne
    if s_ohne == 0:
        return s_mit
    return s_ohne if vorzeichen(ohne * ohne - mit * mit * b) > 0 else s_mit


def _vorzeichen_genaehert(x: Zahl) -> int:
    """
    Das Vorzeichen der Kommazahl, wo die Rundung es nicht kippen kann -- 0
    sonst. Jedes Glied ist auf rund 3·10⁻¹⁶ seines Betrags genau, die Summe
    (``fsum``) noch genauer; ein Milliardstel der Summe der Betraege ist
    weit darueber.
    """
    try:
        glieder = [n / x.nenner * math.sqrt(m) for m, n in x.teile]
    except OverflowError:
        return 0
    groesse = math.fsum(abs(g) for g in glieder)
    summe = math.fsum(glieder)
    if not 1e-250 < groesse < 1e250 or abs(summe) <= 1e-9 * groesse:
        return 0
    return 1 if summe > 0 else -1


def _teile(x) -> Optional[Tuple[Teile, int]]:
    """Teile und Nenner eines Koeffizienten oder einer ganzen Zahl -- None fuer alles andere."""
    if isinstance(x, Zahl):
        return x.teile, x.nenner
    if isinstance(x, int):
        return (((1, x),) if x else ()), 1
    if isinstance(x, Fraction):
        return (((1, x.numerator),) if x else ()), x.denominator
    return None


def _gekuerzt(teile: Dict[int, int], nenner: int) -> Koeffizient:
    """
    ``(Σ n·√m)/nenner``, ``nenner > 0``, in seiner einen Form: ein Bruch oder
    eine ganze Zahl, wo keine Wurzel bleibt, sonst eine gekuerzte :class:`Zahl`.
    """
    rein = sorted((m, n) for m, n in teile.items() if n)
    if not rein:
        return 0
    if rein[-1][0] == 1:
        return geteilt(rein[0][1], nenner)
    g = math.gcd(nenner, *(n for _, n in rein))
    if g > 1:
        return Zahl(tuple((m, n // g) for m, n in rein), nenner // g)
    return Zahl(tuple(rein), nenner)


def _bausteine(zahlen: Iterable[int]) -> List[int]:
    """
    Teilerfremde Zahlen groesser als eins, aus denen jede der gegebenen --
    quadratfrei -- ein Produkt ist: aus 6 und 10 werden 2, 3 und 5. Ein
    gemeinsamer Teiler g von b und n teilt b in g und b/g, n in g und n/g;
    was von n bleibt, hat mit keinem einen gemeinsam.
    """
    basis: List[int] = []
    for n in zahlen:
        neu: List[int] = []
        for b in basis:
            g = math.gcd(b, n)
            if g > 1:
                n //= g
                if b // g > 1:
                    neu.append(b // g)
                neu.append(g)
            else:
                neu.append(b)
        if n > 1:
            neu.append(n)
        basis = neu
    return sorted(basis)


@lru_cache(maxsize=None)
def _quadratfrei(n: int, suche: int) -> Optional[Tuple[int, int]]:
    """
    ``n = s²·m`` mit ``m`` quadratfrei, fuer ``n ≥ 1``: ``(s, m)`` -- None,
    wo Teiler bis ``suche`` nicht reichen, es zu entscheiden.

    Ist der Rest ein Quadrat, ist es entschieden; so endet es bei einem
    Quadrat sofort. Sonst wird durch jede Zahl p mit p³ hoechstens dem Rest
    geteilt: was danach bleibt, hat hoechstens zwei Primfaktoren und ist,
    weil kein Quadrat, quadratfrei. Ueber ``suche`` hinaus koennte im Rest
    noch ein Quadrat stecken, und es bleibt offen.
    """
    s, m, p = 1, 1, 2
    r = math.isqrt(n)
    while r * r != n:
        if p * p * p > n:
            return s, m * n
        if p > suche:
            return None
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            s *= p ** (e // 2)
            if e % 2:
                m *= p
            r = math.isqrt(n)
        p += 1 if p == 2 else 2
    return s * r, m
