"""
opencivil/algebra/quotient.py -- Brueche zweier Polynome, immer gekuerzt.

VERANTWORTUNG:
Was das Gleichungssystem des Balkensystems analytisch liefert, ist ein
Bruch zweier Polynome in den Verhaeltnissen der Steifigkeiten, etwa
(α + 12)/(α + 3). Ein :class:`Quotient` haelt ihn gekuerzt und in einer
festen Form (:func:`_normalform`): Zaehler und Nenner teilerfremd; ist der
Nenner konstant, ist er 1, sonst sind alle Koeffizienten ganz und zusammen
teilerfremd, der des Leitglieds im Nenner positiv -- mit Wurzeln ist er 1.
Null ist 0/1. Gleiche Brueche sind damit gleich geschrieben, und ``==``
vergleicht sie; und mit ganzen Koeffizienten rechnet es sich schnell.

KUERZEN, WO ES NOETIG IST:
Den ggT braucht nur, wer zwei verschiedene Nenner zusammenlegt oder einen
Zaehler gegen einen fremden Nenner haelt. a/b + c/d mit g = ggT(b, d) ist
(a·d/g + c·b/g)/(b·d/g), und kuerzen laesst es sich danach nur noch durch
einen Teiler von g. Beim Malnehmen kuerzt jeder Zaehler gegen den anderen
Nenner, und das Produkt ist gekuerzt.

GRENZWERT:
Ein unendlich steifer Stab rechnet mit Ω, am Ende Ω → ∞
(:meth:`Quotient.grenzwert`): der Bruch der Leitkoeffizienten, wo Zaehler
und Nenner in Ω gleich hoch sind, null, wo der Nenner hoeher ist. Ist der
Zaehler hoeher, waechst er ueber alle Grenzen (:class:`Unendlich`).

SICHERES VORZEICHEN:
Die Verhaeltnisse der Steifigkeiten sind positiv. Haben alle Koeffizienten
des Zaehlers ein Vorzeichen und alle des Nenners eines, steht das des
Bruchs fest (:meth:`Quotient.sicheres_vorzeichen`). Sonst heisst es None,
auch wo es feststuende: nur was sicher ist, wird ein Groesst- oder
Kleinstwert.
"""

from __future__ import annotations

from fractions import Fraction
from typing import FrozenSet, Mapping, Optional, Tuple

from opencivil.algebra.polynom import EINS, NULL, Polynom, ggt, normierer, teilen
from opencivil.algebra.zahl import Koeffizient, Zahl, geteilt
from opencivil.core.sprache import T

__all__ = ["Quotient", "Unendlich", "grenzwert"]


class Unendlich(ArithmeticError):
    """Ein Grenzwert waechst ueber alle Grenzen."""


class Quotient:
    """``zaehler/nenner`` -- gekuerzt, der Nenner normiert."""

    __slots__ = ("zaehler", "nenner")

    def __init__(self, zaehler=0, nenner=1) -> None:
        z, n = _polynom(zaehler), _polynom(nenner)
        if z is None or n is None:
            raise TypeError(T("Ein Bruch braucht Polynome oder Zahlen, nicht {z} und {n}.",
                              z=repr(zaehler), n=repr(nenner)))
        if not n:
            raise ZeroDivisionError(T("Durch null geteilt."))
        if not n.ist_konstant:
            g = ggt(z, n)
            if not g.ist_konstant:
                z, n = teilen(z, g), teilen(n, g)
        self.zaehler, self.nenner = _normalform(z, n)

    @classmethod
    def _roh(cls, zaehler: Polynom, nenner: Polynom) -> "Quotient":
        """Aus Zaehler und Nenner, die schon teilerfremd sind -- in die feste Form gebracht."""
        q = cls.__new__(cls)
        q.zaehler, q.nenner = _normalform(zaehler, nenner)
        return q

    # -- Rechnen ----------------------------------------------------------

    def __add__(self, anderes):
        o = _quotient(anderes)
        if o is None:
            return NotImplemented
        a, b, c, d = self.zaehler, self.nenner, o.zaehler, o.nenner
        if not a:
            return o
        if not c:
            return self
        if b == d:
            return Quotient._roh(a + c, b) if b.ist_konstant else Quotient(a + c, b)
        if d.ist_konstant:
            return Quotient._roh(a + c * b, b)
        if b.ist_konstant:
            return Quotient._roh(a * d + c, d)
        g = ggt(b, d)
        if g.ist_konstant:
            return Quotient._roh(a * d + c * b, b * d)
        b1, d1 = teilen(b, g), teilen(d, g)
        z, n = a * d1 + c * b1, b1 * d
        rest = ggt(z, g)
        if not rest.ist_konstant:
            z, n = teilen(z, rest), teilen(n, rest)
        return Quotient._roh(z, n)

    __radd__ = __add__

    def __neg__(self) -> "Quotient":
        return Quotient._roh(-self.zaehler, self.nenner)

    def __sub__(self, anderes):
        o = _quotient(anderes)
        if o is None:
            return NotImplemented
        return self + (-o)

    def __rsub__(self, anderes):
        o = _quotient(anderes)
        if o is None:
            return NotImplemented
        return o + (-self)

    def __mul__(self, anderes):
        o = _quotient(anderes)
        if o is None:
            return NotImplemented
        a, b, c, d = self.zaehler, self.nenner, o.zaehler, o.nenner
        if not a or not c:
            return NULLQ
        if not d.ist_konstant:
            g = ggt(a, d)
            if not g.ist_konstant:
                a, d = teilen(a, g), teilen(d, g)
        if not b.ist_konstant:
            g = ggt(c, b)
            if not g.ist_konstant:
                c, b = teilen(c, g), teilen(b, g)
        return Quotient._roh(a * c, b * d)

    __rmul__ = __mul__

    def __truediv__(self, anderes):
        o = _quotient(anderes)
        if o is None:
            return NotImplemented
        return self * o.kehrwert()

    def __rtruediv__(self, anderes):
        o = _quotient(anderes)
        if o is None:
            return NotImplemented
        return o * self.kehrwert()

    def __pow__(self, n):
        if not isinstance(n, int):
            return NotImplemented
        if n < 0:
            return self.kehrwert() ** -n
        return Quotient._roh(self.zaehler ** n, self.nenner ** n)

    def kehrwert(self) -> "Quotient":
        if not self.zaehler:
            raise ZeroDivisionError(T("Durch null geteilt."))
        return Quotient._roh(self.nenner, self.zaehler)

    # -- Vergleichen ------------------------------------------------------

    def __eq__(self, anderes):
        o = _quotient(anderes)
        if o is None:
            return NotImplemented
        return self.zaehler == o.zaehler and self.nenner == o.nenner

    def __hash__(self) -> int:
        return hash(self.zaehler) if self.nenner == EINS else hash((self.zaehler, self.nenner))

    def __bool__(self) -> bool:
        return bool(self.zaehler)

    # -- Gestalt ----------------------------------------------------------

    @property
    def variablen(self) -> FrozenSet[str]:
        return self.zaehler.variablen | self.nenner.variablen

    @property
    def ist_polynom(self) -> bool:
        return self.nenner == EINS

    @property
    def ist_konstant(self) -> bool:
        return self.nenner == EINS and self.zaehler.ist_konstant

    def konstante(self) -> Koeffizient:
        """Der Wert eines konstanten Bruchs."""
        if self.nenner != EINS:
            raise ValueError(T("{q} ist keine Konstante.", q=self))
        return self.zaehler.konstante()

    def groesse(self) -> int:
        """Wie viele Glieder Zaehler und Nenner zusammen haben -- das Mass der Grenze in :mod:`~opencivil.algebra.gauss`."""
        return len(self.zaehler.terme) + len(self.nenner.terme)

    def sicheres_vorzeichen(self) -> Optional[int]:
        """
        +1 oder −1, wenn es fuer jeden positiven Wert der Veraenderlichen gilt,
        0 fuer null -- sonst None (SICHERES VORZEICHEN).
        """
        oben = self.zaehler.sicheres_vorzeichen()
        if oben == 0:
            return 0
        unten = self.nenner.sicheres_vorzeichen()
        return None if oben is None or unten is None else oben * unten

    # -- Einsetzen, Grenzwert, ableiten -----------------------------------

    def einsetzen(self, werte: Mapping[str, object]) -> "Quotient":
        """Setzt Veraenderliche ein: je Name ein Koeffizient oder ein Polynom."""
        nenner = self.nenner.einsetzen(werte)
        if not nenner:
            raise ZeroDivisionError(T("Eingesetzt wird der Nenner von {q} null.", q=self))
        return Quotient(self.zaehler.einsetzen(werte), nenner)

    def wert(self, werte: Mapping[str, object]) -> Koeffizient:
        """Der genaue Wert, alle Veraenderlichen eingesetzt."""
        return self.einsetzen(werte).konstante()

    def zahlwert(self, werte: Mapping[str, float]) -> float:
        """Der Wert als Kommazahl -- zum Zeichnen, nie fuer eine Rechnung."""
        return self.zaehler.zahlwert(werte) / self.nenner.zahlwert(werte)

    def grenzwert(self, name: str) -> "Quotient":
        """Der Grenzwert fuer ``name`` → +∞ (GRENZWERT)."""
        return grenzwert(self.zaehler, self.nenner, name)

    def ableitung(self, name: str) -> "Quotient":
        z, n = self.zaehler, self.nenner
        if name not in n.variablen:
            return Quotient._roh(z.ableitung(name), n)
        return Quotient(z.ableitung(name) * n - z * n.ableitung(name), n * n)

    def stammfunktion(self, name: str) -> "Quotient":
        """Die Stammfunktion in ``name``, null bei ``name = 0`` -- nur, wo der Nenner ``name`` nicht enthaelt."""
        if name in self.nenner.variablen:
            raise ValueError(T("{q} hat {name} im Nenner.", q=self, name=name))
        return Quotient._roh(self.zaehler.stammfunktion(name), self.nenner)

    # -- Text -------------------------------------------------------------

    def __str__(self) -> str:
        if self.nenner == EINS:
            return str(self.zaehler)
        return f"({self.zaehler})/({self.nenner})"

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self})"


def _polynom(x) -> Optional[Polynom]:
    if isinstance(x, Polynom):
        return x
    if isinstance(x, (Fraction, Zahl, int)):
        return Polynom.aus_koeffizient(x)
    return None


def _quotient(x) -> Optional[Quotient]:
    if isinstance(x, Quotient):
        return x
    p = _polynom(x)
    return None if p is None else Quotient._roh(p, EINS)


def _normalform(z: Polynom, n: Polynom) -> Tuple[Polynom, Polynom]:
    """
    Zaehler und Nenner, teilerfremd, mal einem Faktor in der festen Form:
    ein konstanter Nenner ist 1, sonst normiert beide zusammen
    :func:`~opencivil.algebra.polynom.normierer` am Leitglied des Nenners.
    """
    if not z:
        return NULL, EINS
    if n.ist_konstant:
        c = n.konstante()
        return (z if c == 1 else z * geteilt(1, c)), EINS
    f = normierer([*z.terme.values(), *n.terme.values()], n.leitglied()[1])
    return (z, n) if f == 1 else (z * f, n * f)


def grenzwert(zaehler: Polynom, nenner: Polynom, name: str) -> Quotient:
    """
    Der Grenzwert von ``zaehler/nenner`` fuer ``name`` → +∞, gekuerzt -- die
    beiden muessen es nicht sein: ein gemeinsamer Teiler hebt sich in den
    Leitkoeffizienten auf (GRENZWERT).
    """
    if not nenner:
        raise ZeroDivisionError(T("Durch null geteilt."))
    if not zaehler:
        return NULLQ
    oben, unten = zaehler.grad(name), nenner.grad(name)
    if oben < unten:
        return NULLQ
    if oben > unten:
        raise Unendlich(T("{q} wächst für {name} → ∞ über alle Grenzen.",
                          q=f"({zaehler})/({nenner})", name=name))
    return Quotient(zaehler.leitkoeffizient(name), nenner.leitkoeffizient(name))


def als_quotient(x) -> Quotient:
    """``x`` als Quotient: ein Polynom, ein Bruch, eine Zahl mit Wurzel."""
    q = _quotient(x)
    if q is None:
        raise TypeError(T("Genau rechnet nur ein Bruch oder eine Wurzel, nicht {x}.", x=repr(x)))
    return q


NULLQ = Quotient._roh(NULL, EINS)
EINSQ = Quotient._roh(EINS, EINS)
