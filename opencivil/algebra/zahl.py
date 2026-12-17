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

__all__ = ["Koeffizient", "Zahl", "geteilt", "koeffizient", "vorzeichen", "wurzel"]

#: Ein Glied einer :class:`Zahl`: die quadratfreie Zahl unter der Wurzel und der Bruch davor.
Glied = Tuple[int, Fraction]


class Zahl:
    """
    ``Σ c·√m`` -- je Glied ein Bruch ``c`` ungleich null vor einer
    quadratfreien Zahl ``m``, nach ``m`` geordnet, mindestens ein ``m > 1``.
    Sie entsteht aus :func:`wurzel` und beim Rechnen; was dabei rational
    wird, ist ein Bruch.
    """

    __slots__ = ("glieder",)

    def __init__(self, glieder: Tuple[Glied, ...]) -> None:
        # Nur aus _aus: geordnet, ohne Null, mit einer Wurzel.
        self.glieder = glieder

    # -- Rechnen ----------------------------------------------------------

    def __add__(self, anderes):
        glieder = _glieder(anderes)
        if glieder is None:
            return NotImplemented
        summe: Dict[int, Fraction] = dict(self.glieder)
        for m, c in glieder:
            summe[m] = summe.get(m, 0) + c
        return _aus(summe)

    __radd__ = __add__

    def __neg__(self) -> "Zahl":
        return Zahl(tuple((m, -c) for m, c in self.glieder))

    def __pos__(self) -> "Zahl":
        return self

    def __sub__(self, anderes):
        glieder = _glieder(anderes)
        if glieder is None:
            return NotImplemented
        summe: Dict[int, Fraction] = dict(self.glieder)
        for m, c in glieder:
            summe[m] = summe.get(m, 0) - c
        return _aus(summe)

    def __rsub__(self, anderes):
        return (-self).__add__(anderes)

    def __mul__(self, anderes):
        glieder = _glieder(anderes)
        if glieder is None:
            return NotImplemented
        produkt: Dict[int, Fraction] = {}
        for m1, c1 in self.glieder:
            for m2, c2 in glieder:
                t = math.gcd(m1, m2)
                m = (m1 // t) * (m2 // t)
                produkt[m] = produkt.get(m, 0) + c1 * c2 * t
        return _aus(produkt)

    __rmul__ = __mul__

    def __truediv__(self, anderes):
        if isinstance(anderes, Zahl):
            return self * anderes.kehrwert()
        glieder = _glieder(anderes)
        if glieder is None:
            return NotImplemented
        if not glieder:
            raise ZeroDivisionError(T("Durch null geteilt."))
        return self * (1 / glieder[0][1])

    def __rtruediv__(self, anderes):
        if _glieder(anderes) is None:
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
        for b in _bausteine(m for m, _ in self.glieder):
            if not isinstance(nenner, Zahl):
                break
            konjugiert = nenner._konjugiert(b)
            zaehler, nenner = zaehler * konjugiert, nenner * konjugiert
        return geteilt(zaehler, nenner)

    def _konjugiert(self, b: int) -> "Zahl":
        """Dieselbe Zahl, das Vorzeichen jedes Glieds mit ``b`` unter der Wurzel gekehrt."""
        return Zahl(tuple((m, -c if m % b == 0 else c) for m, c in self.glieder))

    # -- Vergleichen ------------------------------------------------------

    def __eq__(self, anderes):
        if isinstance(anderes, Zahl):
            return self.glieder == anderes.glieder
        if isinstance(anderes, (int, Fraction, float)):
            return False  # eine Zahl ist nie rational
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self.glieder)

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
        return math.fsum(float(c) * math.sqrt(m) for m, c in self.glieder)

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
    """``√x`` eines Bruchs ``x ≥ 0`` -- ein Bruch, wo sie aufgeht: √(9/4) = 3/2, √(1/2) = √2/2."""
    x = koeffizient(x)
    if isinstance(x, Zahl):
        raise ValueError(T("Eine Wurzel geht hier nur aus einem Bruch, nicht aus {x}.", x=x))
    if x < 0:
        raise ValueError(T("Keine Wurzel aus der negativen Zahl {x}.", x=x))
    if not x:
        return 0
    s, m = _quadratfrei(x.numerator * x.denominator)
    return _aus({m: Fraction(s, x.denominator)})


def vorzeichen(x: Koeffizient) -> int:
    """−1, 0 oder 1 -- genau, auch mit Wurzeln."""
    if not isinstance(x, Zahl):
        return (x > 0) - (x < 0)
    genaehert = _vorzeichen_genaehert(x)
    if genaehert:
        return genaehert
    b = _bausteine(m for m, _ in x.glieder)[0]
    ohne = _aus({m: c for m, c in x.glieder if m % b})
    mit = _aus({m // b: c for m, c in x.glieder if m % b == 0})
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
        glieder = [float(c) * math.sqrt(m) for m, c in x.glieder]
    except OverflowError:
        return 0
    groesse = math.fsum(abs(g) for g in glieder)
    summe = math.fsum(glieder)
    if not 1e-250 < groesse < 1e250 or abs(summe) <= 1e-9 * groesse:
        return 0
    return 1 if summe > 0 else -1


def _glieder(x) -> Optional[Tuple[Glied, ...]]:
    """Die Glieder eines Koeffizienten oder einer ganzen Zahl -- None fuer alles andere."""
    if isinstance(x, Zahl):
        return x.glieder
    if isinstance(x, Fraction):
        return ((1, x),) if x else ()
    if isinstance(x, int):
        return ((1, Fraction(x)),) if x else ()
    return None


def _aus(glieder: Dict[int, Fraction]) -> Koeffizient:
    """Aus Wurzel → Bruch: ein Bruch oder eine ganze Zahl, wo keine Wurzel bleibt, sonst eine :class:`Zahl`."""
    rein = tuple(sorted((m, Fraction(c)) for m, c in glieder.items() if c))
    if not rein:
        return 0
    if rein[-1][0] == 1:
        return koeffizient(rein[0][1])
    return Zahl(rein)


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
def _quadratfrei(n: int) -> Tuple[int, int]:
    """
    ``n = s²·m`` mit ``m`` quadratfrei, fuer ``n ≥ 1``: ``(s, m)``. Geteilt
    wird durch jede Zahl p mit p³ hoechstens dem Rest -- was danach bleibt,
    hat hoechstens zwei Primfaktoren und ist ein Quadrat oder quadratfrei.
    """
    s, m, p = 1, 1, 2
    while p * p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            s *= p ** (e // 2)
            if e % 2:
                m *= p
        p += 1 if p == 2 else 2
    r = math.isqrt(n)
    if r * r == n:
        s *= r
    else:
        m *= n
    return s, m
