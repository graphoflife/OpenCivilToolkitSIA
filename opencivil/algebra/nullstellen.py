"""
opencivil/algebra/nullstellen.py -- wo ein Polynom in einer Veraenderlichen null wird.

VERANTWORTUNG:
Ein Moment ist dort am groessten, wo die Querkraft null wird -- im
Balkensystem analytisch genau: x = L/2, x = L/√3. :func:`nullstellen` gibt
die Nullstellen eines Polynoms in einer Veraenderlichen in einem offenen
Intervall, je als :class:`Nullstelle`: genau, wo es geht, sonst zwischen
zwei Bruechen eingeschlossen und als Kommazahl.

WIE:
1. Mehrfache Nullstellen fallen weg: p durch ggT(p, p').
2. Die Sturmsche Kette zaehlt die Nullstellen in einem Intervall (u, o]:
   so viele, wie die Zeichenwechsel der Kette bei u die bei o
   uebersteigen. Halbiert, bis jede ihr eigenes Intervall hat -- ueber die
   ganze Zahlengerade, bis zur Schranke von Cauchy --, und darin weiter
   halbiert.
3. Ist eine Nullstelle rational, so ist sie der einfachste Bruch eines
   Intervalls, das eng genug ist: bei ganzen Koeffizienten teilt ihr
   Nenner den Leitkoeffizienten a, und zwei Brueche mit solchen Nennern
   liegen mindestens 1/a² auseinander. Mit Wurzeln in den Koeffizienten
   gibt es diese Schranke nicht; dort wird der einfachste Bruch eines
   sehr engen Intervalls bloss versucht. Jede rationale wird genau
   eingesetzt und abgeteilt.
4. Bleibt ein Teil vom ersten Grad, ist seine Nullstelle genau; bleibt
   einer vom zweiten, gibt die Formel seine beiden als Zahl mit Wurzel,
   (1 + √33)/16 -- wo die Wurzel der Diskriminante eine kurze ist
   (:func:`~opencivil.algebra.zahl.wurzel_kurz`): aus einem Bruch, wo ihr
   Radikand klein bleibt, aus a + b·√c, wo sie sich so entschachteln
   laesst. Mit EA = 1000·EI/L² haette die Diskriminante leicht zwanzig
   Stellen: sie zu zerlegen dauerte Minuten, und lesen koennte man die
   Wurzel nicht.
5. Was dann bleibt, ist eine Kommazahl mit Intervall, «≈ 0.4226».
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction
from typing import List, Optional, Sequence, Tuple

from opencivil.algebra.polynom import Polynom, ggt, rest_liste, teilen
from opencivil.algebra.zahl import Koeffizient, Zahl, geteilt, vorzeichen, wurzel_kurz
from opencivil.core.sprache import T

__all__ = ["Nullstelle", "nullstellen"]

#: So eng wird eine Nullstelle eingeschlossen, die nur genaehert ist -- gemessen am Intervall.
GENAUIGKEIT = Fraction(1, 2 ** 52)


@dataclass(frozen=True)
class Nullstelle:
    """Eine Nullstelle: ``genau``, wo es geht, sonst zwischen ``unten`` und ``oben``."""

    naeherung: float
    genau: Optional[Koeffizient] = None
    unten: Optional[Fraction] = None
    oben: Optional[Fraction] = None

    @property
    def ist_genau(self) -> bool:
        return self.genau is not None


def nullstellen(p: Polynom, name: str, von, bis) -> List[Nullstelle]:
    """
    Die Nullstellen von ``p`` in ``(von, bis)``, der Groesse nach -- jede
    einmal, auch wo sie mehrfach ist. ``p`` ist ein Polynom in ``name``
    allein, ``von`` und ``bis`` sind Brueche.
    """
    if p.variablen - {name}:
        raise ValueError(T("{p} ist kein Polynom in {name} allein.", p=p, name=name))
    von, bis = Fraction(von), Fraction(bis)
    if p.grad(name) < 1 or bis <= von:
        return []
    einfach = teilen(p, ggt(p, p.ableitung(name)))
    k = [c.konstante() for c in einfach.reihe(name)]
    k = [geteilt(c, k[-1]) for c in k]

    # Die rationalen Nullstellen auf der ganzen Geraden, dann abgeteilt.
    # Jede Nullstelle ist dem Betrag nach kleiner als die Schranke von Cauchy.
    schranke = 1 + max((_betrag_oben(c) for c in k[:-1]), default=Fraction(0))
    unten, oben = min(-schranke, von) - 1, max(schranke, bis) + 1
    kette, breite = _sturm(k), _rational_genug(k)
    rationale = []
    for u, o in _isoliert(kette, [unten, von, bis, oben]):
        kandidat = _einfachster(*_eingeengt(kette, u, o, breite))
        if not _wert(k, kandidat):
            rationale.append(kandidat)
    rest = k
    for r in rationale:
        rest = _durch_linear(rest, r)

    genaue: List[Koeffizient] = list(rationale)
    naeherungen: List[Nullstelle] = []
    zwei = _quadratisch(rest) if len(rest) == 3 else None
    if len(rest) == 2:
        genaue.append(geteilt(-rest[0], rest[1]))
    elif zwei is not None:
        genaue.extend(zwei)
    elif len(rest) > 2:
        kette = _sturm(rest)
        for u, o in _isoliert(kette, [von, bis]):
            u, o = _eingeengt(kette, u, o, GENAUIGKEIT * max(1, abs(von), abs(bis)))
            naeherungen.append(Nullstelle(naeherung=float((u + o) / 2), unten=u, oben=o))

    heraus = [Nullstelle(naeherung=float(r), genau=r) for r in genaue if von < r < bis]
    return sorted(heraus + naeherungen, key=lambda n: n.naeherung)


# ===========================================================================
# Polynome als Liste ihrer Koeffizienten, k[i] vor x^i
# ===========================================================================

def _wert(k: Sequence[Koeffizient], x: Fraction) -> Koeffizient:
    wert: Koeffizient = 0
    for c in reversed(k):
        wert = wert * x + c
    return wert


def _sturm(k: Sequence[Koeffizient]) -> List[List[Koeffizient]]:
    """Die Sturmsche Kette: p, p', dann je der negative Rest der beiden davor."""
    kette = [list(k), [i * c for i, c in enumerate(k)][1:]]
    while True:
        r = rest_liste(kette[-2], kette[-1])
        if not r:
            return kette
        kette.append([-c for c in r])


def _wechsel(kette: Sequence[Sequence[Koeffizient]], x: Fraction) -> int:
    """Wie oft das Vorzeichen der Kette bei ``x`` wechselt -- Nullen zaehlen nicht."""
    zeichen = [z for z in (vorzeichen(_wert(k, x)) for k in kette) if z]
    return sum(1 for a, b in zip(zeichen, zeichen[1:]) if a != b)


def _isoliert(kette, grenzen: Sequence[Fraction]) -> List[Tuple[Fraction, Fraction]]:
    """
    Intervalle ``(u, o]``, in jedem genau eine Nullstelle -- zwischen je zwei
    benachbarten ``grenzen``; keines reicht ueber eine Grenze.
    """
    heraus = []
    grenzen = [Fraction(g) for g in grenzen]
    stapel = [(u, o, _wechsel(kette, u), _wechsel(kette, o)) for u, o in zip(grenzen, grenzen[1:]) if o > u]
    while stapel:
        u, o, wu, wo = stapel.pop()
        if wu - wo == 1:
            heraus.append((u, o))
        elif wu - wo > 1:
            m = (u + o) / 2
            wm = _wechsel(kette, m)
            stapel.extend(((u, m, wu, wm), (m, o, wm, wo)))
    return sorted(heraus)


def _eingeengt(kette, u: Fraction, o: Fraction, breite: Fraction) -> Tuple[Fraction, Fraction]:
    """Das Intervall ``(u, o]`` einer Nullstelle, halbiert, bis es hoechstens ``breite`` hat."""
    p = kette[0]
    if not _wert(p, o):
        return o, o
    wu, wo = _wechsel(kette, u), _wechsel(kette, o)
    while o - u > breite:
        m = (u + o) / 2
        if not _wert(p, m):
            return m, m
        wm = _wechsel(kette, m)
        if wu - wm == 1:
            o, wo = m, wm
        else:
            u, wu = m, wm
    return u, o


def _rational_genug(k: Sequence[Koeffizient]) -> Fraction:
    """
    Wie eng ein Intervall sein muss, damit sein einfachster Bruch die
    Nullstelle ist, wo sie rational ist (WIE, 3.) -- mit Wurzeln in den
    Koeffizienten eine feste, sehr enge Breite.
    """
    if any(isinstance(c, Zahl) for c in k):
        return Fraction(1, 2 ** 64)
    nenner = math.lcm(*(c.denominator for c in k))
    ganz = [c * nenner for c in k]
    teiler = math.gcd(*(c.numerator for c in ganz))
    a = abs(ganz[-1].numerator // teiler)
    return Fraction(1, 2 * a * a)


def _einfachster(u: Fraction, o: Fraction) -> Fraction:
    """Der Bruch mit dem kleinsten Nenner in ``[u, o]`` -- ueber den Kettenbruch."""
    if u <= 0 <= o:
        return Fraction(0)
    if o < 0:
        return -_einfachster(-o, -u)
    ganz = math.floor(u)
    if ganz == u or ganz + 1 <= o:
        return Fraction(ganz if ganz == u else ganz + 1)
    return ganz + 1 / _einfachster(1 / (o - ganz), 1 / (u - ganz))


def _durch_linear(k: Sequence[Koeffizient], r: Fraction) -> List[Koeffizient]:
    """``k(x)/(x − r)`` fuer eine Nullstelle ``r`` -- nach Horner."""
    q: List[Koeffizient] = [0] * (len(k) - 1)
    rest = k[-1]
    for i in range(len(k) - 2, -1, -1):
        q[i] = rest
        rest = k[i] + rest * r
    return q


def _quadratisch(k: Sequence[Koeffizient]) -> Optional[List[Koeffizient]]:
    """
    Die beiden Nullstellen von ``k[0] + k[1]·x + k[2]·x²`` genau -- None, wo
    die Wurzel der Diskriminante keine kurze ist (:func:`_wurzel_genau`).
    Nur fuer reelle: die Nullstellen sind schon gezaehlt.
    """
    w = _wurzel_genau(k[1] * k[1] - 4 * k[0] * k[2])
    if w is None:
        return None
    return [geteilt(-k[1] + s * w, 2 * k[2]) for s in (-1, 1)]


def _wurzel_genau(d: Koeffizient) -> Optional[Koeffizient]:
    """
    ``√d`` fuer ``d > 0`` als Bruch oder Zahl, wo sie kurz ist
    (:func:`~opencivil.algebra.zahl.wurzel_kurz`) -- aus einem Bruch, und aus
    ``a + b·√c``, wo sie sich entschachteln laesst: mit ``e = √(a² − b²c)``
    rational ist sie ``√((a + e)/2) ± √((a − e)/2)``. Sonst None.
    """
    if not isinstance(d, Zahl):
        return wurzel_kurz(d)
    if len(d.glieder) != 2 or d.glieder[0][0] != 1:
        return None
    (_, a), (c, b) = d.glieder
    e2 = a * a - b * b * c
    if e2 < 0:
        return None
    e = wurzel_kurz(e2)
    if e is None or isinstance(e, Zahl) or a - e < 0:
        return None
    plus, minus = wurzel_kurz(geteilt(a + e, 2)), wurzel_kurz(geteilt(a - e, 2))
    if plus is None or minus is None:
        return None
    return plus + (1 if b > 0 else -1) * minus


def _betrag_oben(x: Koeffizient) -> Fraction:
    """Ein Bruch, der mindestens so gross ist wie ``|x|`` -- mit √m hoechstens isqrt(m) + 1."""
    if not isinstance(x, Zahl):
        return abs(x)
    return sum((abs(c) * (math.isqrt(m) + (m > 1)) for m, c in x.glieder), Fraction(0))
