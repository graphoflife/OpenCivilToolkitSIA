"""
opencivil/analytisch/extremwerte.py -- wo ein Verlauf am groessten und am kleinsten ist, wenn das feststeht.

VERANTWORTUNG:
Je Stab und Groesse -- N, V, M, u_x, u_z, φ -- die Stellen des groessten
und des kleinsten Werts, mit dem Wert als Formel: beim einfachen Balken
mit Gleichlast M = qL²/8 bei x = L/2. Nur, wo die Stelle nicht davon
abhaengt, wie die Zeichen zueinander stehen.

WANN DIE STELLE FESTSTEHT:
Ein Verlauf ist je Intervall ein Polynom in x, seine Koeffizienten
Formeln. Stehen alle Koeffizienten aller Intervalle eines Stabs im
Verhaeltnis reiner Zahlen zueinander, ist der Verlauf S·P(x): S eine
Formel, P ein Polynom mit Zahlen. Dann liegen Groesst- und Kleinstwert,
wo P am groessten und am kleinsten ist. Haengt ein Verhaeltnis von einer
Veraenderlichen ab -- etwa F/(qL) beim Balken mit Gleichlast und
Einzellast, oder EA·L²/EI --, wandert die Stelle mit ihr: dann keine.
Unter «Vereinfachen» legt man die Verhaeltnisse fest, und die Stelle steht.

KANDIDATEN:
Die Enden jedes Intervalls -- an einer Sprungstelle beide Seiten -- und
die Nullstellen von P' darin (:func:`~opencivil.algebra.nullstellen`):
genau, wo es geht, sonst «≈». Gerechnet wird in t = x/ℓ, dem Anteil der
Stablaenge ℓ: dessen Grenzen sind Brueche, auch bei einem schraegen Stab.

GROESST UND KLEINST:
heissen die beiden nur, wo das Vorzeichen von S feststeht
(:meth:`~opencivil.algebra.Quotient.sicheres_vorzeichen`: jedes Zeichen
und jedes Verhaeltnis gilt als positiv). Sonst sind es zwei Extremwerte,
ohne dass feststeht, welcher der groessere ist.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple, Union

from opencivil.algebra import Koeffizient, Polynom, Quotient, Zahl, geteilt, nullstellen
from opencivil.analytisch.verlauf import Intervall
from opencivil.core.sprache import T

__all__ = ["EXTREM", "GROESSEN", "GROESST", "KLEINST", "UEBERALL", "Extreme", "Extremwert",
           "Stelle", "extreme", "extreme_des_falls"]

#: Die Groessen eines Verlaufs: ``(Feld des Intervalls, Art, LaTeX)``.
GROESSEN: Tuple[Tuple[str, str, str], ...] = (
    ("N", "kraft", "N"), ("V", "kraft", "V"), ("M", "moment", "M"),
    ("ux", "verschiebung", "u_x"), ("uz", "verschiebung", "u_z"), ("phi", "verdrehung", r"\varphi"),
)

#: Was ein Extremwert ist.
GROESST, KLEINST, EXTREM, UEBERALL = "groesst", "kleinst", "extrem", "ueberall"

#: Die Veraenderliche, in der gesucht wird: der Anteil der Stablaenge.
_T = "t"

Faktor = Union[Koeffizient, float]
"""P an einer Stelle: genau, oder eine Kommazahl, wo die Stelle nur genaehert ist."""


@dataclass(frozen=True)
class Stelle:
    """Wo auf dem Stab: ``x`` in Vielfachen von L ab dem Anfang -- genau, oder nur ``naeherung``."""

    x: Optional[Koeffizient]
    naeherung: float

    @property
    def genau(self) -> bool:
        return self.x is not None


@dataclass(frozen=True)
class Extremwert:
    """
    Ein groesster, kleinster oder sonst extremer Wert: ``form·faktor`` an
    seinen Stellen -- oder ueberall derselbe.
    """

    art: str
    stellen: Tuple[Stelle, ...]
    form: Quotient
    faktor: Faktor

    @property
    def genau(self) -> bool:
        return not isinstance(self.faktor, float)

    @property
    def wert(self) -> Optional[Quotient]:
        """Der Wert als Formel -- None, wo er nur genaehert ist."""
        return self.form * self.faktor if self.genau else None

    @property
    def heisst(self) -> str:
        """Wie er heisst: grösst, kleinst, Extremwert oder überall."""
        return {GROESST: T("grösst"), KLEINST: T("kleinst"), EXTREM: T("Extremwert"),
                UEBERALL: T("überall")}[self.art]


@dataclass(frozen=True)
class Extreme:
    """Die Extremwerte einer Groesse auf einem Stab -- keine, wo die Stelle nicht feststeht."""

    werte: Tuple[Extremwert, ...] = ()
    unklar: bool = False
    """Die Stelle haengt davon ab, wie die Zeichen zueinander stehen (WANN DIE STELLE FESTSTEHT)."""

    null: bool = False
    """Der Verlauf ist ueberall null."""


def extreme(intervalle: Sequence[Intervall], feld: str) -> Extreme:
    """Die Extremwerte von ``feld`` (:data:`GROESSEN`) auf einem Stab aus seinen Intervallen."""
    stuecke = [(i.x0, i.x1, getattr(i, feld)) for i in intervalle]
    koeffizienten = [c for _, _, p in stuecke for c in p.k if c]
    if not koeffizienten:
        return Extreme(null=True)
    form = _primitiv(koeffizienten[0])
    laenge = stuecke[-1][1]
    in_t = []
    for x0, x1, p in stuecke:
        zahlen = [_vielfaches(c, form) if c else 0 for c in p.k]
        if any(z is None for z in zahlen):
            return Extreme(unklar=True)
        # P(ℓ·t): der Koeffizient vor t^j ist der vor x^j mal ℓ^j.
        in_t.append((_rational(geteilt(x0, laenge)), _rational(geteilt(x1, laenge)),
                     [z * laenge ** j for j, z in enumerate(zahlen)]))
    kandidaten = _kandidaten(in_t)
    return Extreme(werte=_einordnen(kandidaten, form, laenge))


def extreme_des_falls(verlaeufe: Dict[str, List[Intervall]]) -> Dict[str, Dict[str, Extreme]]:
    """Je Stab und Groesse seine Extremwerte."""
    return {stab: {feld: extreme(intervalle, feld) for feld, _, _ in GROESSEN}
            for stab, intervalle in verlaeufe.items()}


# ===========================================================================
# S und P
# ===========================================================================


def _primitiv(c: Quotient) -> Quotient:
    """``c`` ohne die Zahl, die alle Koeffizienten seines Zaehlers teilen -- der erste positiv."""
    zahlen = list(c.zaehler.terme.values())
    _, leit = c.zaehler.leitglied()
    inhalt = _inhalt(zahlen, leit)
    return c / inhalt if inhalt != 1 else c


def _inhalt(zahlen: Sequence[Koeffizient], leit: Koeffizient) -> Koeffizient:
    """Ein Bruch, der alle ganz laesst, mit dem Vorzeichen von ``leit`` -- mit Wurzeln ``leit``."""
    if any(isinstance(z, Zahl) for z in zahlen):
        return leit
    brueche = [Fraction(z) for z in zahlen]
    g = Fraction(math.gcd(*(b.numerator for b in brueche)), math.lcm(*(b.denominator for b in brueche)))
    return -g if leit < 0 else g


def _vielfaches(a: Quotient, b: Quotient) -> Optional[Koeffizient]:
    """Die Zahl λ mit ``a = λ·b`` -- None, wo es keine gibt. Ohne ggT: ueber Kreuz malgenommen."""
    links, rechts = a.zaehler * b.nenner, b.zaehler * a.nenner
    if links.terme.keys() != rechts.terme.keys():
        return None
    monom, c = links.leitglied()
    lam = geteilt(c, rechts.terme[monom])
    return lam if not (links - rechts * lam) else None


def _rational(t: Koeffizient) -> Fraction:
    """Eine Stelle als Anteil der Stablaenge -- ein Bruch, so liegen Knoten und Lasten."""
    if isinstance(t, Zahl):
        raise ValueError(t)
    return Fraction(t)


# ===========================================================================
# Kandidaten
# ===========================================================================


def _wert(k: Sequence[Koeffizient], t):
    """``Σ k_j·t^j`` nach Horner -- genau bei einer genauen Stelle, sonst als Kommazahl."""
    if isinstance(t, float):
        k = [float(c) for c in k]
    heraus = k[-1] if k else 0
    for c in reversed(k[:-1]):
        heraus = heraus * t + c
    return heraus


def _kandidaten(in_t) -> List[Tuple[object, Faktor]]:
    """Je Kandidat ``(t, P(t))`` -- t genau oder als Kommazahl (KANDIDATEN)."""
    heraus: List[Tuple[object, Faktor]] = []
    for a, b, k in in_t:
        heraus.append((a, _wert(k, a)))
        heraus.append((b, _wert(k, b)))
        if any(k[2:]):
            # Erst ab dem zweiten Grad kann P' im Innern null werden.
            t_ = Polynom.variable(_T)
            ableitung = sum((j * c * t_ ** (j - 1) for j, c in enumerate(k) if j and c), Polynom())
            for n in nullstellen(ableitung, _T, a, b):
                t = n.genau if n.ist_genau else n.naeherung
                heraus.append((t, _wert(k, t)))
    return heraus


def _einordnen(kandidaten: List[Tuple[object, Faktor]], form: Quotient,
               laenge: Koeffizient) -> Tuple[Extremwert, ...]:
    """Groesster und kleinster Wert von P mit ihren Stellen, benannt nach dem Vorzeichen von S."""
    groesster = max(kandidaten, key=lambda k: float(k[1]))[1]
    kleinster = min(kandidaten, key=lambda k: float(k[1]))[1]
    if _gleich(groesster, kleinster):
        return (Extremwert(UEBERALL, (), form, groesster),)
    s = form.sicheres_vorzeichen()
    namen = {1: (GROESST, KLEINST), -1: (KLEINST, GROESST)}.get(s, (EXTREM, EXTREM))
    werte = [Extremwert(namen[0], _stellen(kandidaten, groesster, laenge), form, groesster),
             Extremwert(namen[1], _stellen(kandidaten, kleinster, laenge), form, kleinster)]
    if s == -1:
        werte.reverse()
    return tuple(werte)


def _gleich(a: Faktor, b: Faktor) -> bool:
    """Genau gleich -- mit einer Kommazahl dabei bis auf ihre Genauigkeit."""
    if isinstance(a, float) or isinstance(b, float):
        return math.isclose(float(a), float(b), rel_tol=1e-12, abs_tol=1e-15)
    return a == b


def _stellen(kandidaten, wert: Faktor, laenge: Koeffizient) -> Tuple[Stelle, ...]:
    """Die Stellen, an denen P ``wert`` hat -- jede einmal, der Lage nach."""
    stellen: List[Stelle] = []
    for t, w in kandidaten:
        if not _gleich(w, wert):
            continue
        if isinstance(t, float):
            stelle = Stelle(None, t * float(laenge))
        else:
            x = t * laenge
            stelle = Stelle(x, float(x))
        if not any(_gleich(stelle.naeherung, s.naeherung) for s in stellen):
            stellen.append(stelle)
    return tuple(sorted(stellen, key=lambda s: s.naeherung))
