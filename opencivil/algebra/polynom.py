"""
opencivil/algebra/polynom.py -- Polynome in mehreren Veraenderlichen, exakt.

VERANTWORTUNG:
Was das Balkensystem analytisch rechnet, haengt an wenigen Veraenderlichen:
der Stelle ξ laengs eines Stabs, den Verhaeltnissen der Steifigkeiten wie
α = EA·L²/EI und Ω fuer eine unendliche. Ein :class:`Polynom` ist eine
Summe von Koeffizienten (:mod:`~opencivil.algebra.zahl`) mal Potenzen
davon; jede Veraenderliche ist ein Name.

DIE MONOME:
Ein Monom ist eine ganze Zahl: je Veraenderliche ein Feld von 16 Bit mit
ihrem Exponenten, die Felder in der Folge, in der die Namen zuerst
vorkamen; 0 ist die Eins. Malnehmen ist dann Addieren, und ob ein Monom in
einem anderen aufgeht, sagt eine Subtraktion: das oberste Bit jedes Felds
ist ein Waechter, den ein negativer Exponent loescht. Ein Exponent geht
darum nur bis :data:`HOECHSTER_EXPONENT`; was darueber kaeme, meldet ein
Fehler, statt still ins naechste Feld zu laufen.

DIE ORDNUNG:
Das Leitglied ist das lexikographisch groesste: zuerst zaehlt der Exponent
des im Alphabet ersten Namens, dann der des naechsten. Das ist eine
Monomordnung -- das Leitglied eines Produkts ist das Produkt der
Leitglieder. :meth:`Polynom.normiert` macht ein Polynom zum Vertreter
aller seiner Vielfachen: ganze, teilerfremde Koeffizienten, der des
Leitglieds positiv; mit Wurzeln ist er eins. Zwei normierte Teiler, die
einander teilen, sind gleich. Nach dem Alphabet, nicht nach der Folge der
Felder: sonst haenge eine Formel davon ab, was vorher gerechnet wurde.

GENAU TEILEN:
:func:`teilen` teilt, wo es aufgeht, und sagt es sonst (:class:`NichtTeilbar`).
Geht b in a auf, dann in jedem Rest a − q·b, und das Leitglied von b teilt
das des Rests. Teilt es das nicht, geht b nicht auf. Hier gilt die Ordnung
der Monome als Zahlen -- auch eine Monomordnung, und eine schnelle; der
Quotient ist derselbe.

DER GROESSTE GEMEINSAME TEILER:
:func:`ggt` rekursiv in den Veraenderlichen. Ein Polynom in x, mit
Koeffizienten in den uebrigen, hat einen Inhalt -- den ggT dieser
Koeffizienten -- und einen primitiven Teil. Der ggT zweier Polynome ist
der ggT ihrer Inhalte mal dem ihrer primitiven Teile, und diesen gibt die
Subresultantenfolge: Pseudoreste, je durch einen Faktor geteilt, der
sicher aufgeht, bis einer null ist; der davor ist er, primitiv gemacht.
Vorher faellt weg, was alle Glieder gemeinsam haben, ein Monom -- oft ist
das schon alles.

ERST DIE PROBE:
Meist haben zwei Polynome keinen gemeinsamen Teiler, und die Restfolge
braucht lange, das zu zeigen. Schneller geht es an Bildern
(:func:`_teilerfremd`): je Veraenderliche x die uebrigen durch ganze
Zahlen ersetzt, bleiben zwei Polynome in x allein. Ein gemeinsamer Teiler
mit Grad in x teilte beide Bilder, mit demselben Grad, solange kein
Leitkoeffizient verschwindet -- haben die Bilder keinen, hat der Teiler den
Grad null in x. Gilt das fuer jede Veraenderliche, ist er eine Zahl:
sicher, nicht nur wahrscheinlich. Teilen die Bilder einander doch, sagt die
Probe nichts, und die Restfolge rechnet.

IN EINER VERAENDERLICHEN:
rechnen Produkt, Teilen und ggT dicht, auf Listen der Koeffizienten: dort
liegt fast die ganze Zeit eines allgemeinen Gleichungssystems. Der ggT
laeuft dann auf ganzen Zahlen, je Schritt durch ihren ggT geteilt -- ohne
das wuechsen sie mit jedem Schritt um ein Vielfaches.
"""

from __future__ import annotations

import heapq
import math
from fractions import Fraction
from typing import Callable, Dict, FrozenSet, Iterable, List, Mapping, Optional, Sequence, Tuple

from opencivil.algebra.zahl import Koeffizient, Zahl, geteilt, koeffizient, vorzeichen
from opencivil.core.sprache import T

__all__ = ["EINS", "HOECHSTER_EXPONENT", "Monom", "NULL", "NichtTeilbar", "Polynom",
           "ggt", "inhalt", "teilen"]

#: Ein Monom (DIE MONOME): je Veraenderliche ein Feld mit ihrem Exponenten.
Monom = int

_BITS = 16
_FELD = (1 << _BITS) - 1
#: Der groesste Exponent einer Veraenderlichen -- das oberste Bit des Felds ist der Waechter.
HOECHSTER_EXPONENT = (1 << (_BITS - 1)) - 1

_NAMEN: List[str] = []              # je Feld sein Name
_VERSCHIEBUNG: Dict[str, int] = {}  # je Name, wo sein Feld beginnt, in Bit
_WAECHTER = 0                       # je Feld sein oberstes Bit


def _feld(name: str) -> int:
    """Wo das Feld von ``name`` beginnt -- ein neuer Name bekommt das naechste."""
    global _WAECHTER
    s = _VERSCHIEBUNG.get(name)
    if s is None:
        s = _VERSCHIEBUNG[name] = _BITS * len(_NAMEN)
        _NAMEN.append(name)
        _WAECHTER |= 1 << (s + _BITS - 1)
    return s


def _zu_gross() -> ValueError:
    return ValueError(T("Exponenten gehen nur bis {grenze}.", grenze=HOECHSTER_EXPONENT))


def _monom(exponenten: Iterable[Tuple[str, int]]) -> Monom:
    m = 0
    for n, k in exponenten:
        if not 0 <= k <= HOECHSTER_EXPONENT:
            raise _zu_gross()
        if k:
            m += k << _feld(n)
    return m


def _exponenten(m: Monom) -> List[Tuple[str, int]]:
    """``(Name, Exponent)`` je Veraenderliche des Monoms, nach Namen geordnet."""
    heraus = []
    i = 0
    while m:
        k = m & _FELD
        if k:
            heraus.append((_NAMEN[i], k))
        m >>= _BITS
        i += 1
    heraus.sort()
    return heraus


def _namen_in(o: int) -> List[str]:
    """Die Namen der Felder, die in ``o`` nicht null sind."""
    heraus = []
    i = 0
    while o:
        if o & _FELD:
            heraus.append(_NAMEN[i])
        o >>= _BITS
        i += 1
    return heraus


def _ordnung(namen: Iterable[str]) -> Callable[[Monom], Tuple[int, ...]]:
    """Der Schluessel DER ORDNUNG: die Exponenten nach dem Alphabet der Namen."""
    verschiebungen = [_VERSCHIEBUNG[n] for n in sorted(namen)]
    return lambda m: tuple((m >> s) & _FELD for s in verschiebungen)


def _monom_ggt(a: Monom, b: Monom) -> Monom:
    """Je Feld der kleinere Exponent."""
    g, s = 0, 0
    while a and b:
        ka, kb = a & _FELD, b & _FELD
        g |= (ka if ka < kb else kb) << s
        a >>= _BITS
        b >>= _BITS
        s += _BITS
    return g


class NichtTeilbar(ArithmeticError):
    """Ein Polynom geht in einem anderen nicht auf."""


class Polynom:
    """
    ``Σ c·m`` -- je Monom ``m`` ein Koeffizient ``c`` ungleich null.
    Unveraenderlich: jede Rechnung gibt ein neues.
    """

    __slots__ = ("terme", "_hash")

    def __init__(self, terme: Optional[Mapping[Tuple[Tuple[str, int], ...], object]] = None) -> None:
        """Aus Monom → Koeffizient, je Monom ein Tupel aus ``(Name, Exponent)``; ``()`` ist die Eins."""
        self.terme: Dict[Monom, Koeffizient] = {}
        for m, c in (terme or {}).items():
            c = koeffizient(c)
            if c:
                m = _monom(m)
                alt = self.terme.get(m)
                c = c if alt is None else koeffizient(alt + c)
                if c:
                    self.terme[m] = c
                else:
                    del self.terme[m]
        self._hash: Optional[int] = None

    @classmethod
    def _roh(cls, terme: Dict[Monom, Koeffizient]) -> "Polynom":
        """Aus Termen, die schon stimmen: keine Null."""
        p = cls.__new__(cls)
        p.terme = terme
        p._hash = None
        return p

    @classmethod
    def aus_koeffizient(cls, c) -> "Polynom":
        """Das konstante Polynom ``c``."""
        c = koeffizient(c)
        return cls._roh({0: c} if c else {})

    @classmethod
    def variable(cls, name: str, exponent: int = 1) -> "Polynom":
        return cls._roh({_monom(((name, exponent),)): 1})

    # -- Rechnen ----------------------------------------------------------

    def __add__(self, anderes):
        b = _polynom(anderes)
        if b is None:
            return NotImplemented
        return _summe(self, b, 1)

    __radd__ = __add__

    def __sub__(self, anderes):
        b = _polynom(anderes)
        if b is None:
            return NotImplemented
        return _summe(self, b, -1)

    def __rsub__(self, anderes):
        b = _polynom(anderes)
        if b is None:
            return NotImplemented
        return _summe(b, self, -1)

    def __neg__(self) -> "Polynom":
        return Polynom._roh({m: -c for m, c in self.terme.items()})

    def __mul__(self, anderes):
        if isinstance(anderes, Polynom):
            return _produkt(self, anderes)
        c = _skalar(anderes)
        if c is None:
            return NotImplemented
        if not c:
            return NULL
        if c == 1:
            return self
        return Polynom._roh({m: a * c for m, a in self.terme.items()})

    __rmul__ = __mul__

    def __truediv__(self, anderes):
        """Nur durch einen Koeffizienten; ein Polynom teilt :func:`teilen`, ein Bruch ist ein Quotient."""
        c = _skalar(anderes)
        if c is None:
            return NotImplemented
        return self * geteilt(1, c)

    def __pow__(self, n):
        if not isinstance(n, int) or n < 0:
            return NotImplemented
        if n > 1 and max((k for m in self.terme for _, k in _exponenten(m)), default=0) * n > HOECHSTER_EXPONENT:
            raise _zu_gross()
        ergebnis, basis = EINS, self
        while n:
            if n & 1:
                ergebnis = ergebnis * basis
            n >>= 1
            if n:
                basis = basis * basis
        return ergebnis

    # -- Vergleichen ------------------------------------------------------

    def __eq__(self, anderes):
        b = _polynom(anderes)
        if b is None:
            return NotImplemented
        return self.terme == b.terme

    def __hash__(self) -> int:
        if self._hash is None:
            # Eine Konstante wie ihr Koeffizient: Polynom(2) == 2.
            self._hash = (hash(self.konstante()) if self.ist_konstant
                          else hash(frozenset(self.terme.items())))
        return self._hash

    def __bool__(self) -> bool:
        return bool(self.terme)

    # -- Gestalt ----------------------------------------------------------

    @property
    def variablen(self) -> FrozenSet[str]:
        o = 0
        for m in self.terme:
            o |= m
        return frozenset(_namen_in(o))

    @property
    def ist_konstant(self) -> bool:
        return not any(self.terme)

    def konstante(self) -> Koeffizient:
        """Der Wert eines konstanten Polynoms."""
        if not self.ist_konstant:
            raise ValueError(T("{p} ist keine Konstante.", p=self))
        return self.terme.get(0, 0)

    def grad(self, name: Optional[str] = None) -> int:
        """Der Grad in ``name`` -- ohne Namen der ganze; −1 fuer null."""
        if not self.terme:
            return -1
        if name is None:
            return max(sum(k for _, k in _exponenten(m)) for m in self.terme)
        s = _VERSCHIEBUNG.get(name)
        return 0 if s is None else max((m >> s) & _FELD for m in self.terme)

    def reihe(self, name: str) -> List["Polynom"]:
        """``[p_0, p_1, …]`` mit ``p = Σ p_k·name^k`` -- die p_k ohne ``name``; leer fuer null."""
        if not self.terme:
            return []
        s = _VERSCHIEBUNG.get(name)
        if s is None:
            return [self]
        teile: Dict[int, Dict[Monom, Koeffizient]] = {}
        for m, c in self.terme.items():
            k = (m >> s) & _FELD
            teile.setdefault(k, {})[m - (k << s)] = c
        return [Polynom._roh(teile.get(k, {})) for k in range(max(teile) + 1)]

    @staticmethod
    def aus_reihe(name: str, reihe: Sequence["Polynom"]) -> "Polynom":
        """``Σ reihe[k]·name^k``, die ``reihe[k]`` ohne ``name`` -- die Umkehrung von :meth:`reihe`."""
        if len(reihe) - 1 > HOECHSTER_EXPONENT:
            raise _zu_gross()
        s = _feld(name)
        terme: Dict[Monom, Koeffizient] = {}
        for k, p in enumerate(reihe):
            for m, c in p.terme.items():
                terme[m + (k << s)] = c
        return Polynom._roh(terme)

    def leitkoeffizient(self, name: str) -> "Polynom":
        """Der Koeffizient der hoechsten Potenz von ``name`` -- ein Polynom in den uebrigen."""
        reihe = self.reihe(name)
        return reihe[-1] if reihe else NULL

    def glieder(self) -> List[Tuple[Dict[str, int], Koeffizient]]:
        """Je Glied seine Exponenten nach Namen und sein Koeffizient -- zum Schreiben."""
        return [(dict(_exponenten(m)), c) for m, c in self.terme.items()]

    def leitglied(self) -> Tuple[Monom, Koeffizient]:
        """Das lexikographisch groesste Glied (DIE ORDNUNG)."""
        schluessel = _ordnung(self.variablen)
        return max(self.terme.items(), key=lambda t: schluessel(t[0]))

    def normiert(self) -> "Polynom":
        """
        Der Vertreter aller Vielfachen (DIE ORDNUNG): mal einem Bruch, so
        dass die Koeffizienten ganz und teilerfremd sind, der des Leitglieds
        positiv -- mit Wurzeln durch diesen geteilt. Null bleibt null.
        """
        if not self.terme:
            return self
        return self * normierer(self.terme.values(), self.leitglied()[1])

    def sicheres_vorzeichen(self) -> Optional[int]:
        """
        +1, wenn alle Koeffizienten positiv sind, −1, wenn alle negativ, 0
        fuer null: so ist das Polynom fuer jeden positiven Wert seiner
        Veraenderlichen. Sonst None, auch wo es feststuende.
        """
        zeichen = {vorzeichen(c) for c in self.terme.values()}
        if not zeichen:
            return 0
        return zeichen.pop() if len(zeichen) == 1 else None

    # -- Einsetzen, ableiten ----------------------------------------------

    def einsetzen(self, werte: Mapping[str, object]) -> "Polynom":
        """Setzt Veraenderliche ein: je Name ein Koeffizient oder ein Polynom."""
        ersatz = {n: _polynom(w) for n, w in werte.items()}
        for n, p in ersatz.items():
            if p is None:
                raise TypeError(T("Für {n} lässt sich {w} nicht einsetzen.", n=n, w=repr(werte[n])))
        vorhanden = self.variablen
        felder = {n: _VERSCHIEBUNG[n] for n in ersatz if n in vorhanden}
        if not felder:
            return self
        if all(ersatz[n].ist_konstant for n in felder):
            return self._zahlen_einsetzen({n: ersatz[n].konstante() for n in felder}, felder)
        potenzen: Dict[Tuple[str, int], Polynom] = {}
        summe = NULL
        for m, c in self.terme.items():
            faktor, rest = EINS, m
            for n, s in felder.items():
                k = (m >> s) & _FELD
                if k:
                    if (n, k) not in potenzen:
                        potenzen[n, k] = ersatz[n] ** k
                    faktor = faktor * potenzen[n, k]
                    rest -= k << s
            summe = summe + faktor * Polynom._roh({rest: c})
        return summe

    def _zahlen_einsetzen(self, werte: Mapping[str, Koeffizient], felder: Mapping[str, int]) -> "Polynom":
        potenzen: Dict[Tuple[str, int], Koeffizient] = {}
        terme: Dict[Monom, Koeffizient] = {}
        for m, c in self.terme.items():
            rest = m
            for n, s in felder.items():
                k = (m >> s) & _FELD
                if k:
                    if (n, k) not in potenzen:
                        potenzen[n, k] = werte[n] ** k
                    c = c * potenzen[n, k]
                    rest -= k << s
            if c:
                alt = terme.get(rest)
                terme[rest] = c if alt is None else alt + c
        return Polynom._roh({m: koeffizient(c) for m, c in terme.items() if c})

    def wert(self, werte: Mapping[str, object]) -> Koeffizient:
        """Der genaue Wert, alle Veraenderlichen eingesetzt."""
        return self.einsetzen(werte).konstante()

    def zahlwert(self, werte: Mapping[str, float]) -> float:
        """Der Wert als Kommazahl -- zum Zeichnen, nie fuer eine Rechnung."""
        summe = 0.0
        for m, c in self.terme.items():
            w = float(c)
            for n, k in _exponenten(m):
                w *= werte[n] ** k
            summe += w
        return summe

    def ableitung(self, name: str) -> "Polynom":
        s = _VERSCHIEBUNG.get(name)
        if s is None:
            return NULL
        terme: Dict[Monom, Koeffizient] = {}
        for m, c in self.terme.items():
            k = (m >> s) & _FELD
            if k:
                terme[m - (1 << s)] = c * k
        return Polynom._roh(terme)

    def stammfunktion(self, name: str) -> "Polynom":
        """Die Stammfunktion in ``name``, null bei ``name = 0``."""
        s = _feld(name)
        terme: Dict[Monom, Koeffizient] = {}
        for m, c in self.terme.items():
            k = (m >> s) & _FELD
            if k >= HOECHSTER_EXPONENT:
                raise _zu_gross()
            terme[m + (1 << s)] = geteilt(c, k + 1)
        return Polynom._roh(terme)

    # -- Text -------------------------------------------------------------

    def __str__(self) -> str:
        if not self.terme:
            return "0"
        schluessel = _ordnung(self.variablen)
        teile = []
        for m, c in sorted(self.terme.items(), key=lambda t: schluessel(t[0]), reverse=True):
            monom = "·".join(n if k == 1 else f"{n}^{k}" for n, k in _exponenten(m))
            if not monom:
                teile.append(str(c))
            elif c == 1:
                teile.append(monom)
            elif c == -1:
                teile.append(f"-{monom}")
            else:
                teile.append(f"({c})·{monom}" if isinstance(c, Zahl) else f"{c}·{monom}")
        return " + ".join(teile).replace("+ -", "- ")

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self})"


NULL = Polynom._roh({})
EINS = Polynom._roh({0: 1})


def normierer(koeffizienten: Iterable[Koeffizient], leit: Koeffizient) -> Koeffizient:
    """
    Der Faktor, der Koeffizienten ganz und teilerfremd macht, ``leit``
    positiv -- mit einer Wurzel darunter ``1/leit`` (DIE ORDNUNG).
    """
    koeffizienten = list(koeffizienten)
    if any(isinstance(c, Zahl) for c in koeffizienten):
        return geteilt(1, leit)
    faktor = koeffizient(Fraction(math.lcm(*(c.denominator for c in koeffizienten)),
                                  math.gcd(*(c.numerator for c in koeffizienten))))
    return -faktor if leit < 0 else faktor


# ===========================================================================
# Rechnen
# ===========================================================================

def _skalar(x) -> Optional[Koeffizient]:
    if isinstance(x, (int, Fraction, Zahl)):
        return koeffizient(x)
    return None


def _polynom(x) -> Optional[Polynom]:
    if isinstance(x, Polynom):
        return x
    c = _skalar(x)
    return None if c is None else Polynom.aus_koeffizient(c)


def _summe(a: Polynom, b: Polynom, vz: int) -> Polynom:
    """``a + b`` oder ``a − b``."""
    if not b.terme:
        return a
    if not a.terme:
        return b if vz > 0 else -b
    terme = dict(a.terme)
    for m, c in b.terme.items():
        alt = terme.get(m)
        if alt is None:
            terme[m] = c if vz > 0 else -c
        else:
            s = alt + c if vz > 0 else alt - c
            if s:
                terme[m] = s
            else:
                del terme[m]
    return Polynom._roh(terme)


def _produkt(a: Polynom, b: Polynom) -> Polynom:
    x = _einzige(a, b)
    if x is not None and len(a.terme) > 2 and len(b.terme) > 2:
        ka, kb = _dicht(a, x), _dicht(b, x)
        k: List[Koeffizient] = [0] * (len(ka) + len(kb) - 1)
        for i, ci in enumerate(ka):
            if ci:
                for j, cj in enumerate(kb):
                    if cj:
                        k[i + j] += ci * cj
        return _aus_dicht(k, x)
    if len(a.terme) > len(b.terme):
        a, b = b, a
    terme: Dict[Monom, Koeffizient] = {}
    hole = terme.get
    glieder = list(b.terme.items())
    for m1, c1 in a.terme.items():
        for m2, c2 in glieder:
            m = m1 + m2
            terme[m] = hole(m, 0) + c1 * c2
    o = 0
    for m in terme:
        o |= m
    if o & _WAECHTER:
        raise _zu_gross()
    return Polynom._roh({m: c for m, c in terme.items() if c})


def teilen(a: Polynom, b: Polynom) -> Polynom:
    """
    ``a/b``, wo b in a aufgeht -- sonst :class:`NichtTeilbar` (GENAU
    TEILEN). Der Rest liegt in einem Haufen nach der Ordnung der Monome als
    Zahlen: sein Leitglied ist immer das oberste.
    """
    if not b.terme:
        raise ZeroDivisionError(T("Durch null geteilt."))
    if not a.terme:
        return NULL
    w = _WAECHTER
    if len(b.terme) == 1:
        ((mb, cb),) = b.terme.items()
        terme = {}
        for m, c in a.terme.items():
            t = (m | w) - mb
            if t & w != w:
                raise NichtTeilbar(T("{b} geht in {a} nicht auf.", a=a, b=b))
            terme[t ^ w] = geteilt(c, cb)
        return Polynom._roh(terme)
    x = _einzige(a, b)
    if x is not None:
        q = _teilen_dicht(_dicht(a, x), _dicht(b, x))
        if q is None:
            raise NichtTeilbar(T("{b} geht in {a} nicht auf.", a=a, b=b))
        return _aus_dicht(q, x)
    m_b = max(b.terme)
    c_b = b.terme[m_b]
    andere = [(m, c) for m, c in b.terme.items() if m != m_b]
    rest = dict(a.terme)
    haufen = [-m for m in rest]
    heapq.heapify(haufen)
    quotient: Dict[Monom, Koeffizient] = {}
    while haufen:
        m = -heapq.heappop(haufen)
        c = rest.pop(m, None)
        if c is None:
            continue
        t = (m | w) - m_b
        if t & w != w:
            raise NichtTeilbar(T("{b} geht in {a} nicht auf.", a=a, b=b))
        d = t ^ w
        f = geteilt(c, c_b)
        quotient[d] = f
        for mm, cc in andere:
            mm += d
            alt = rest.get(mm)
            if alt is None:
                rest[mm] = -f * cc
                heapq.heappush(haufen, -mm)
            else:
                neu = alt - f * cc
                if neu:
                    rest[mm] = neu
                else:
                    del rest[mm]
    return Polynom._roh(quotient)


# ===========================================================================
# Groesster gemeinsamer Teiler
# ===========================================================================

def ggt(a: Polynom, b: Polynom) -> Polynom:
    """Der groesste gemeinsame Teiler, normiert -- ``ggt(0, 0)`` ist null."""
    if not a.terme:
        return b.normiert()
    if not b.terme:
        return a.normiert()
    return _ggt(a, b).normiert()


def inhalt(p: Polynom, name: str) -> Polynom:
    """Der ggT der Koeffizienten von ``p`` in ``name``, normiert -- ein Polynom in den uebrigen."""
    if not p.terme:
        return NULL
    return _inhalt(p.reihe(name)).normiert()


def ggt_aller(polynome: Iterable[Polynom]) -> Polynom:
    """Der ggT vieler Polynome, normiert -- null, wo alle null sind."""
    return _inhalt(list(polynome)).normiert()


def _ggt(a: Polynom, b: Polynom) -> Polynom:
    """
    Der ggT zweier Polynome ungleich null, bis auf einen konstanten Faktor.
    Er enthaelt nur Veraenderliche, die beide haben: hat eines welche, die
    dem anderen fehlen, teilt er jeden seiner Koeffizienten nach ihnen --
    so wird aus einem ggT in vielen Veraenderlichen einer in wenigen.
    """
    if a.ist_konstant or b.ist_konstant:
        return EINS
    if a == b:
        return a
    va, vb = a.variablen, b.variablen
    if va != vb:
        teile = [*_koeffizienten(a, va - vb), *_koeffizienten(b, vb - va)]
        return _inhalt(teile)
    ma, a = _ohne_monom(a)
    mb, b = _ohne_monom(b)
    m = _monom_ggt(ma, mb)
    if a.ist_konstant or b.ist_konstant or _teilerfremd(a, b):
        g = EINS
    else:
        g = _ggt_primitiv(a, b)
    return g * Polynom._roh({m: 1}) if m else g


#: Was :func:`_teilerfremd` fuer die uebrigen Veraenderlichen einsetzt, nach dem Alphabet.
_PUNKT = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73)


def _teilerfremd(a: Polynom, b: Polynom) -> bool:
    """
    True, wo sicher ist, dass ``a`` und ``b`` keinen gemeinsamen Teiler
    haben (ERST DIE PROBE) -- False, wo es offen bleibt.
    """
    gemeinsam = sorted(a.variablen & b.variablen)
    if len(gemeinsam) < 2 or len(gemeinsam) > len(_PUNKT):
        return False  # in einer Veraenderlichen rechnet der ggT schon dicht
    werte = dict(zip(gemeinsam, _PUNKT))
    for x in gemeinsam:
        bilder = []
        for p in (a, b):
            bild = _bild(p, x, werte)
            if bild is None:
                return False
            bilder.append(bild)
        if len(_ggt_einer(*bilder)) > 1:
            return False
    return True


def _bild(p: Polynom, x: str, werte: Mapping[str, int]) -> Optional[List[Koeffizient]]:
    """
    ``p`` als Polynom in ``x`` allein, jede andere Veraenderliche durch ihren
    Wert ersetzt, eine ohne Wert durch 1 -- None, wo sein Grad in ``x`` dabei
    sinkt.
    """
    sx = _VERSCHIEBUNG[x]
    loeschen = ~(_FELD << sx)
    felder = [werte.get(n, 1) for n in _NAMEN]
    potenzen: Dict[Tuple[int, int], int] = {}
    dicht: Dict[int, Koeffizient] = {}
    for m, c in p.terme.items():
        e = (m >> sx) & _FELD
        rest = m & loeschen
        i = 0
        while rest:
            k = rest & _FELD
            if k:
                v = potenzen.get((i, k))
                if v is None:
                    v = potenzen[(i, k)] = felder[i] ** k
                c = c * v
            rest >>= _BITS
            i += 1
        dicht[e] = dicht.get(e, 0) + c
    grad = max((m >> sx) & _FELD for m in p.terme)
    if not dicht.get(grad):
        return None
    return [dicht.get(i, 0) for i in range(grad + 1)]


def _koeffizienten(p: Polynom, namen: Iterable[str]) -> List[Polynom]:
    """
    Die Koeffizienten von ``p`` nach den Veraenderlichen ``namen`` -- je
    Potenzprodukt in ihnen eines, ein Polynom in den uebrigen. Ohne Namen
    ``p`` selbst.
    """
    maske = 0
    for n in namen:
        maske |= _FELD << _VERSCHIEBUNG[n]
    if not maske:
        return [p]
    gruppen: Dict[Monom, Dict[Monom, Koeffizient]] = {}
    for m, c in p.terme.items():
        schluessel = m & maske
        gruppen.setdefault(schluessel, {})[m - schluessel] = c
    return [Polynom._roh(terme) for terme in gruppen.values()]


def _ohne_monom(p: Polynom) -> Tuple[Monom, Polynom]:
    """Das Monom, das jedes Glied teilt, und was nach ihm bleibt."""
    g: Optional[Monom] = None
    for m in p.terme:
        g = m if g is None else _monom_ggt(g, m)
        if not g:
            return 0, p
    # g geht in jedem Monom auf: abziehen borgt nirgends.
    return g, Polynom._roh({m - g: c for m, c in p.terme.items()})


def _ggt_primitiv(a: Polynom, b: Polynom) -> Polynom:
    """
    Der ggT in der Veraenderlichen x, die im Alphabet zuletzt kommt, mit
    Koeffizienten in den uebrigen: der ggT der Inhalte mal dem der
    primitiven Teile, diesen ueber die Subresultantenfolge (Collins, 1967).
    Sie teilt jeden Pseudorest durch g·h^δ, genau, statt durch seinen Inhalt
    -- der kostete je Schritt einen ggT in den uebrigen Veraenderlichen. In
    einer Veraenderlichen allein dicht (:func:`_ggt_einer`).
    """
    x = _einzige(a, b)
    if x is not None:
        return _aus_dicht(_ggt_einer(_dicht(a, x), _dicht(b, x)), x)
    x = max(a.variablen | b.variablen)
    pa, pb = a.reihe(x), b.reihe(x)
    ca, cb = _inhalt(pa), _inhalt(pb)
    c = _ggt(ca, cb)
    pa, pb = _primitiv(pa, ca), _primitiv(pb, cb)
    if len(pa) < len(pb):
        pa, pb = pb, pa
    g = h = EINS
    while len(pb) > 1:
        delta = len(pa) - len(pb)
        r = _pseudorest(pa, pb)
        if not r:
            return c * Polynom.aus_reihe(x, _primitiv(pb, _inhalt(pb)))
        if len(r) == 1:
            return c
        teiler = g * h ** delta
        pa, pb = pb, [teilen(k, teiler) for k in r]
        g = pa[-1]
        h = h if delta == 0 else g if delta == 1 else teilen(g ** delta, h ** (delta - 1))
    return c


def _inhalt(reihe: Sequence[Polynom]) -> Polynom:
    """Der ggT der Glieder einer Reihe, bis auf einen Faktor -- die kleinsten zuerst."""
    g: Optional[Polynom] = None
    for k in sorted((k for k in reihe if k), key=lambda p: len(p.terme)):
        g = k if g is None else _ggt(g, k)
        if g.ist_konstant:
            return EINS
    return g if g is not None else NULL


def _primitiv(reihe: Sequence[Polynom], inhalt_: Polynom) -> List[Polynom]:
    """
    Die Reihe durch ihren Inhalt geteilt und dann normiert (DIE ORDNUNG) --
    sonst wuechsen die Koeffizienten der Restfolge mit jedem Schritt um ein
    Vielfaches.
    """
    if not inhalt_.ist_konstant:
        reihe = [teilen(k, inhalt_) for k in reihe]
    faktor = normierer((c for k in reihe for c in k.terme.values()), reihe[-1].leitglied()[1])
    return list(reihe) if faktor == 1 else [k * faktor for k in reihe]


def _pseudorest(a: List[Polynom], b: List[Polynom]) -> List[Polynom]:
    """
    Der Pseudorest von a durch b, beide als Reihe in x: der Rest von
    ``lc(b)^(δ+1)·a``, δ der Unterschied der Grade -- ohne zu teilen. Leer,
    wo er null ist.
    """
    r = list(a)
    n = len(b) - 1
    lc = b[-1]
    fehlt = len(a) - len(b) + 1
    while r and len(r) - 1 >= n:
        lr, k = r[-1], len(r) - 1 - n
        r = [lc * c for c in r]
        for j, bj in enumerate(b):
            r[j + k] = r[j + k] - lr * bj
        while r and not r[-1]:
            r.pop()
        fehlt -= 1
    if r and fehlt > 0:
        f = lc ** fehlt
        r = [f * c for c in r]
    return r


# ===========================================================================
# In einer Veraenderlichen: Listen ihrer Koeffizienten, k[i] vor x^i
# ===========================================================================

def _einzige(a: Polynom, b: Polynom) -> Optional[str]:
    """Die eine Veraenderliche beider -- None, wo es keine oder mehrere sind."""
    o = 0
    for m in a.terme:
        o |= m
    for m in b.terme:
        o |= m
    if not o:
        return None
    i = (o.bit_length() - 1) // _BITS
    return None if o & ((1 << (_BITS * i)) - 1) else _NAMEN[i]


def _dicht(p: Polynom, x: str) -> List[Koeffizient]:
    """Die Koeffizienten eines Polynoms in ``x`` allein, ``k[i]`` vor ``x^i``."""
    if not p.terme:
        return []
    s = _VERSCHIEBUNG[x]
    k: List[Koeffizient] = [0] * ((max(p.terme) >> s) + 1)
    for m, c in p.terme.items():
        k[m >> s] = c
    return k


def _aus_dicht(k: Sequence[Koeffizient], x: str) -> Polynom:
    if len(k) - 1 > HOECHSTER_EXPONENT:
        raise _zu_gross()
    s = _feld(x)
    return Polynom._roh({i << s: koeffizient(c) for i, c in enumerate(k) if c})


def _teilen_dicht(a: Sequence[Koeffizient], b: Sequence[Koeffizient]) -> Optional[List[Koeffizient]]:
    """``a/b``, wo es aufgeht -- None sonst."""
    r = list(a)
    n = len(b) - 1
    if len(r) - 1 < n:
        return None
    q: List[Koeffizient] = [0] * (len(r) - n)
    for i in range(len(r) - 1 - n, -1, -1):
        c = r[i + n]
        if c:
            f = geteilt(c, b[-1])
            q[i] = f
            for j in range(n):
                if b[j]:
                    r[i + j] = r[i + j] - f * b[j]
    return None if any(r[:n]) else q


def _ggt_einer(a: List[Koeffizient], b: List[Koeffizient]) -> List[Koeffizient]:
    """
    Der ggT zweier Polynome in einer Veraenderlichen, bis auf einen Faktor
    (IN EINER VERAENDERLICHEN): rational die primitive Restfolge auf ganzen
    Zahlen, mit Wurzeln euklidisch.
    """
    if any(isinstance(c, Zahl) for c in a + b):
        while b:
            a, b = b, rest_liste(a, b)
        return a
    ga, gb = _ganz(a), _ganz(b)
    if len(ga) < len(gb):
        ga, gb = gb, ga
    while len(gb) > 1:
        r = _pseudorest_ganz(ga, gb)
        if not r:
            return gb
        ga, gb = gb, _ganz(r)
    return [1]


def _ganz(k: Sequence[Koeffizient]) -> List[int]:
    """Mal einem Bruch: ganze, teilerfremde Koeffizienten, der oberste positiv."""
    faktor = normierer(k, k[-1])
    return [int(c * faktor) for c in k]


def _pseudorest_ganz(a: List[int], b: List[int]) -> List[int]:
    """Ein ganzzahliges Vielfaches des Rests von a durch b -- leer, wo er null ist."""
    r = list(a)
    n = len(b) - 1
    while r and len(r) - 1 >= n:
        g = math.gcd(b[-1], r[-1])
        f, h, k = b[-1] // g, r[-1] // g, len(r) - 1 - n
        r = [f * c for c in r]
        for j, bj in enumerate(b):
            r[j + k] -= h * bj
        while r and not r[-1]:
            r.pop()
    return r


def rest_liste(a: Sequence[Koeffizient], b: Sequence[Koeffizient]) -> List[Koeffizient]:
    """Der Rest von a durch b, beide als Liste ihrer Koeffizienten -- leer, wo er null ist."""
    r = list(a)
    while len(r) >= len(b):
        f = geteilt(r[-1], b[-1])
        k = len(r) - len(b)
        for i, c in enumerate(b):
            r[k + i] = r[k + i] - f * c
        r.pop()
        while r and not r[-1]:
            r.pop()
    return r
