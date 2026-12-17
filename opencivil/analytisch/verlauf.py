"""
opencivil/analytisch/verlauf.py -- Polynome mit Formeln als Koeffizienten: Lasten und Verlaeufe eines Stabs.

VERANTWORTUNG:
Was laengs eines Stabs geschieht, genau: die arbeitsgleichen Knotenkraefte
seiner Lasten und die Verlaeufe von N, V, M, der Verschiebungen u und w,
der Verdrehung φ und der Verschiebungen u_x und u_z im System. Jeder
Verlauf ist ein Polynom in x (:class:`GenauesPolynom`), dessen
Koeffizienten Formeln sind -- Brueche in den Zeichen
(:class:`~opencivil.algebra.Quotient`). ``x`` zaehlt in Vielfachen von L
ab dem Anfang des Stabs.

DIESELBEN REGELN WIE MIT ZAHLEN:
Die Formfunktionen kommen aus :mod:`opencivil.stabwerk.stab`, die Regeln
der Verlaeufe -- ``dN/dx = -p_x``, ``dV/dx = p_y``, ``dM/dx = V - m``,
``u' = N/EA``, ``v'' = M/EI`` -- aus
:func:`opencivil.stabwerk.verlauf.ebener_verlauf`: beide rechnen hier mit
:class:`GenauesPolynom` statt mit Kommazahlen. Nur integriert wird anders:
das Balkensystem nach Gauss an drei Punkten, hier genau -- fuer eine
lineare Last ist beides dasselbe, und ein Test haelt es fest.

VORZEICHEN:
Wie im Balkensystem (:mod:`opencivil.stabwerk.verlauf`): ``N > 0`` ist
Zug, ``M > 0`` zieht an der gestrichelten Faser, ``w`` zeigt zu ihr hin,
``u`` laengs vom Anfang zum Ende, ``φ`` im Gegenuhrzeigersinn.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, List, Sequence, Tuple

from opencivil.algebra import NULLQ, Quotient, als_quotient
from opencivil.core.sprache import T
from opencivil.stabwerk import stab as st
from opencivil.stabwerk.verlauf import EbenesIntervall

__all__ = ["GenauesPolynom", "Intervall", "bei", "faser", "intervall", "knotenlasten"]


class GenauesPolynom:
    """
    ``k[0] + k[1]·x + k[2]·x² + …`` -- je Koeffizient ein
    :class:`~opencivil.algebra.Quotient`. Dieselbe Schnittstelle wie
    :class:`opencivil.stabwerk.verlauf.Polynom`.
    """

    __slots__ = ("k",)

    def __init__(self, k: Sequence[Any] = (0,)) -> None:
        koeffizienten = [als_quotient(c) for c in k] or [NULLQ]
        while len(koeffizienten) > 1 and not koeffizienten[-1]:
            koeffizienten.pop()
        self.k = tuple(koeffizienten)

    @classmethod
    def durch(cls, x0: Any, y0: Any, x1: Any, y1: Any) -> "GenauesPolynom":
        """Die Gerade durch zwei Punkte -- waagrecht, wo sie zusammenfallen."""
        y0, y1 = als_quotient(y0), als_quotient(y1)
        if x1 == x0:
            return cls((y0,))
        m = (y1 - y0) / (x1 - x0)
        return cls((y0 - m * x0, m))

    @staticmethod
    def toleranz(L: Any) -> int:
        """Genau: zwei Stellen sind nur dann eine, wenn sie gleich sind."""
        return 0

    @property
    def grad(self) -> int:
        return len(self.k) - 1

    def __call__(self, x: Any) -> Quotient:
        wert = NULLQ
        for c in reversed(self.k):
            wert = wert * x + c
        return wert

    # -- Rechnen ----------------------------------------------------------

    @staticmethod
    def _als(anderes: Any) -> "GenauesPolynom":
        return anderes if isinstance(anderes, GenauesPolynom) else GenauesPolynom((anderes,))

    def __add__(self, anderes: Any) -> "GenauesPolynom":
        o = GenauesPolynom._als(anderes)
        a, b = self.k, o.k
        if len(a) < len(b):
            a, b = b, a
        return GenauesPolynom([c + b[i] if i < len(b) else c for i, c in enumerate(a)])

    __radd__ = __add__

    def __neg__(self) -> "GenauesPolynom":
        return GenauesPolynom([-c for c in self.k])

    def __sub__(self, anderes: Any) -> "GenauesPolynom":
        return self + (-GenauesPolynom._als(anderes))

    def __rsub__(self, anderes: Any) -> "GenauesPolynom":
        return GenauesPolynom._als(anderes) - self

    def __mul__(self, anderes: Any) -> "GenauesPolynom":
        if isinstance(anderes, GenauesPolynom):
            k = [NULLQ] * (len(self.k) + len(anderes.k) - 1)
            for i, a in enumerate(self.k):
                if a:
                    for j, b in enumerate(anderes.k):
                        if b:
                            k[i + j] = k[i + j] + a * b
            return GenauesPolynom(k)
        return GenauesPolynom([c * anderes for c in self.k])

    __rmul__ = __mul__

    def __truediv__(self, anderes: Any) -> "GenauesPolynom":
        """Nur durch eine Formel ohne x."""
        return GenauesPolynom([c / anderes for c in self.k])

    def __eq__(self, anderes: object) -> bool:
        return isinstance(anderes, GenauesPolynom) and self.k == anderes.k

    def __hash__(self) -> int:
        return hash(self.k)

    def __repr__(self) -> str:
        return f"GenauesPolynom({', '.join(str(c) for c in self.k)})"

    # -- Integrieren, ableiten, schieben ------------------------------------

    def stammfunktion(self, ab: Any) -> "GenauesPolynom":
        """``∫_ab^x p(ξ) dξ`` -- null bei ``x = ab``."""
        roh = GenauesPolynom([NULLQ] + [c / (i + 1) for i, c in enumerate(self.k)])
        return roh - roh(ab)

    def integral(self, a: Any, b: Any) -> Quotient:
        """``∫_a^b p(x) dx``."""
        return self.stammfunktion(a)(b)

    def ableitung(self) -> "GenauesPolynom":
        return GenauesPolynom([c * i for i, c in enumerate(self.k)][1:] or [NULLQ])

    def verschoben(self, um: Any) -> "GenauesPolynom":
        """``q(x) = p(x - um)`` -- nach Horner, wie :meth:`opencivil.stabwerk.verlauf.Polynom.verschoben`."""
        k: List[Quotient] = []
        for c in reversed(self.k):
            neu = [NULLQ] + k
            for i, a in enumerate(k):
                neu[i] = neu[i] - a * um
            neu[0] = neu[0] + c
            k = neu
        return GenauesPolynom(k)


#: ``x`` selbst.
X = GenauesPolynom((0, 1))


def knotenlasten(L: Any, lasten: Sequence[st.Teillast]) -> List[Quotient]:
    """
    Die arbeitsgleichen Knotenkraefte (6) in den Achsen eines Stabs der
    Laenge ``L`` -- ``f_i = ∫ N_i·p + N_i'·m dx``, genau integriert, und die
    Einzellasten an ihren Stellen (:func:`opencivil.stabwerk.stab.knotenlasten`).
    """
    n1, n2, h1, h2, h3, h4 = st.formfunktionen(X, L)
    d1, d2, d3, d4 = st.ableitungen(X, L)
    f = [NULLQ] * 6
    for last in lasten:
        if isinstance(last, st.Punkt):
            a = last.a
            f[0] += n1(a) * last.Px
            f[3] += n2(a) * last.Px
            f[1] += h1(a) * last.Py + d1(a) * last.M
            f[2] += h2(a) * last.Py + d2(a) * last.M
            f[4] += h3(a) * last.Py + d3(a) * last.M
            f[5] += h4(a) * last.Py + d4(a) * last.M
            continue
        if not last.b > last.a:
            continue
        px = GenauesPolynom.durch(last.a, last.px_a, last.b, last.px_b)
        py = GenauesPolynom.durch(last.a, last.py_a, last.b, last.py_b)
        m = GenauesPolynom.durch(last.a, last.m_a, last.b, last.m_b)
        f[0] += (n1 * px).integral(last.a, last.b)
        f[3] += (n2 * px).integral(last.a, last.b)
        for i, h, d in ((1, h1, d1), (2, h2, d2), (4, h3, d3), (5, h4, d4)):
            f[i] += (h * py + d * m).integral(last.a, last.b)
    return f


@dataclass
class Intervall:
    """
    Ein Stueck eines Stabs ohne Laststelle: alles darauf Polynome in x ab
    dem Stabanfang, in Vielfachen von L. ``u`` laengs, ``w`` quer zur
    gestrichelten Faser, ``phi`` im Gegenuhrzeigersinn; ``ux`` und ``uz`` in
    den Achsen des Systems.
    """

    x0: Any
    x1: Any
    N: GenauesPolynom
    V: GenauesPolynom
    M: GenauesPolynom
    u: GenauesPolynom
    w: GenauesPolynom
    phi: GenauesPolynom
    ux: GenauesPolynom
    uz: GenauesPolynom


def bei(intervalle: Sequence[Intervall], x: Any, links: bool = False) -> Intervall:
    """Das Intervall an der Stelle ``x`` -- an einer Sprungstelle das rechte, mit ``links`` das linke."""
    kandidaten = [i for i in intervalle if i.x0 <= x <= i.x1]
    if not kandidaten:
        raise ValueError(T("Die Stelle {x} liegt nicht auf dem Stab.", x=x))
    return kandidaten[0] if links else kandidaten[-1]


def faser(c: Any, s: Any) -> Tuple[Any, Any]:
    """
    Wohin ``w`` zeigt, an einem Stab mit der Richtung ``(c, s)`` im System:
    zur gestrichelten Faser, rechts vom Stab, ``(s, −c)`` -- an einem Stab,
    der nach rechts laeuft, nach unten. Die Zeichnung legt die Faser dorthin
    (:func:`opencivil.web.analytischdaten.stabachsen`).
    """
    return s, -c


def intervall(i: EbenesIntervall, c: Any, s: Any) -> Intervall:
    """
    Ein Intervall der Regeln mit Zahlen (``v`` nach links, y des Stabs) als
    eines dieser App -- fuer einen Stab mit der Richtung ``(c, s)`` im System.
    """
    w = -i.v
    fx, fz = faser(c, s)
    return Intervall(i.x0, i.x1, N=i.N, V=i.V, M=i.M, u=i.u, w=w, phi=i.theta,
                     ux=i.u * c + w * fx, uz=i.u * s + w * fz)
