"""
opencivil/fundament/pressung.py -- die Sohlpressung eines steifen Fundaments: eben, mit klaffender Fuge.

VERANTWORTUNG:
Aus N und den Momenten an der Sohle die Pressung, eben über der Sohle --
bei steifen, gedrungenen Fundamenten gleichmässig oder trapezförmig (SIA
267:2013, 8.4.4.5; Lang, Huder, Amann, Puzrin, Kap. 11.4). Wo die Ebene
negativ würde, klafft die Fuge: es trägt nur der Teil der Sohle, auf dem
sie positiv ist, und sie muss dort allein N und beide Momente halten. Dazu
die Kraft und die Momente der Pressung über einem Teil der Sohle -- jenseits
eines Schnitts, innerhalb eines Nachweisschnitts --, genau über Vielecke
integriert.

DIE PRESSUNG (:class:`Pressung`):
``σ(x, y) = σ_0 + k_x · x + k_y · y``, wo das positiv ist, sonst null. Die
Sohle ist das Rechteck B_x × B_y um die Achse, beim Streifen B × 1 m.
``M_x = N · e_x`` erhöht die Pressung am Rand +x, ``M_y`` am Rand +y.

GERECHNET (:func:`sohlpressung`):
- Liegt die Resultierende im Kern (``|e_x|/B_x + |e_y|/B_y ≤ 1/6``), trägt
  die ganze Sohle: ``σ = N/A + M_x · x/I_y + M_y · y/I_x``.
- Ausserhalb, auf einer Achse, das Dreieck des Buchs: die Länge
  ``3 · (B/2 − |e|)``, am Rand ``2 · N / (3 · B_quer · (B/2 − |e|))``.
- Sonst, zweiachsig: die drei Gleichungen des Gleichgewichts
  (``∫σ = N``, ``∫x·σ = M_x``, ``∫y·σ = M_y`` über der gedrückten Fläche)
  mit Newton gelöst. Weil σ am Rand der gedrückten Fläche null ist, hat
  die Jacobi-Matrix keine Randglieder: sie ist die Matrix der Flächen-
  momente der gedrückten Fläche, und ein Schritt ist das lineare Problem
  auf der gedrückten Fläche des letzten. Jede Fläche ist ein Vieleck, ihre
  Momente sind genau.
Ohne Druck (N ≤ 0) oder mit der Resultierenden ausserhalb der Sohle gibt
es kein Gleichgewicht: ``None``.

EINHEITEN:
SI-Basis: m, N, Pa.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Optional, Sequence, Tuple

from opencivil.core import ebene
from opencivil.core.ebene import Punkt
from opencivil.querschnitt.platte import Richtung

#: Wie genau das Gleichgewicht stehen muss, bezogen auf N und N·B.
GENAU = 1e-10

#: Wie oft Newton höchstens rechnet.
SCHRITTE = 200

#: Ab dieser relativen Steifigkeit K gilt ein Fundament als starr (Kap. 11.3 des Buchs):
#: dann darf die Pressung eben angenommen werden.
STARR = 0.1

REFERENZ_STEIFIGKEIT = "Kap. 11.3"
REFERENZ_EBEN = "SIA 267:2013, 8.4.4.5; Kap. 11.4"


@dataclass(frozen=True)
class Momente:
    """Die Flächenmomente eines Vielecks: ∫1, ∫x, ∫y, ∫x², ∫x·y, ∫y² über seine Fläche."""

    A: float = 0.0
    S_x: float = 0.0
    S_y: float = 0.0
    I_xx: float = 0.0
    I_xy: float = 0.0
    I_yy: float = 0.0


def momente(punkte: Sequence[Punkt]) -> Momente:
    """Die Flächenmomente eines Vielecks gegen den Uhrzeigersinn (Green) -- leer: null."""
    if len(punkte) < 3:
        return Momente()
    A = S_x = S_y = I_xx = I_xy = I_yy = 0.0
    for (x1, y1), (x2, y2) in ebene.kanten(punkte):
        k = x1 * y2 - x2 * y1
        A += k
        S_x += (x1 + x2) * k
        S_y += (y1 + y2) * k
        I_xx += (x1 * x1 + x1 * x2 + x2 * x2) * k
        I_yy += (y1 * y1 + y1 * y2 + y2 * y2) * k
        I_xy += (x1 * y2 + 2.0 * x1 * y1 + 2.0 * x2 * y2 + x2 * y1) * k
    return Momente(A / 2.0, S_x / 6.0, S_y / 6.0, I_xx / 12.0, I_xy / 24.0, I_yy / 12.0)


def rechteck(x0: float, x1: float, y0: float, y1: float) -> List[Punkt]:
    """Ein Rechteck gegen den Uhrzeigersinn."""
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


@dataclass(frozen=True)
class Pressung:
    """Die Pressung unter der Sohle -- siehe Dateikopf. In Pa, m."""

    sigma_0: float
    k_x: float
    k_y: float
    B_x: float
    B_y: float

    @property
    def sohle(self) -> List[Punkt]:
        return rechteck(-self.B_x / 2.0, self.B_x / 2.0, -self.B_y / 2.0, self.B_y / 2.0)

    def ebene(self, x: float, y: float = 0.0) -> float:
        """Die Ebene, auch wo sie negativ ist."""
        return self.sigma_0 + self.k_x * x + self.k_y * y

    def sigma(self, x: float, y: float = 0.0) -> float:
        """Die Pressung am Punkt -- null, wo die Fuge klafft."""
        return max(0.0, self.ebene(x, y))

    def gedrueckt(self, punkte: Optional[Sequence[Punkt]] = None) -> List[Punkt]:
        """Was von ``punkte`` -- ohne: von der Sohle -- gedrückt ist: wo die Ebene nicht negativ ist."""
        punkte = self.sohle if punkte is None else punkte
        if self.k_x == 0.0 and self.k_y == 0.0:
            return list(punkte) if self.sigma_0 >= 0.0 else []
        return ebene.halbebene(punkte, (-self.k_x, -self.k_y), self.sigma_0)

    @property
    def ecken(self) -> List[float]:
        """Die Ebene an den vier Ecken der Sohle."""
        return [self.ebene(x, y) for x, y in self.sohle]

    @property
    def maximum(self) -> float:
        return max(self.ecken)

    @property
    def minimum(self) -> float:
        """Die kleinste Pressung -- null, wo die Fuge klafft."""
        return max(0.0, min(self.ecken))

    @property
    def klafft(self) -> bool:
        return min(self.ecken) < -1e-9 * max(1.0, abs(self.maximum))

    @property
    def A_gedrueckt(self) -> float:
        return momente(self.gedrueckt()).A

    def ueber(self, punkte: Sequence[Punkt]) -> Tuple[float, float, float]:
        """
        Über dem Vieleck ``punkte`` (gegen den Uhrzeigersinn): die Kraft ∫σ und
        die Momente ∫x·σ, ∫y·σ der Pressung -- nur wo sie drückt.
        """
        m = momente(self.gedrueckt(punkte))
        s0, kx, ky = self.sigma_0, self.k_x, self.k_y
        return (s0 * m.A + kx * m.S_x + ky * m.S_y,
                s0 * m.S_x + kx * m.I_xx + ky * m.I_xy,
                s0 * m.S_y + kx * m.I_xy + ky * m.I_yy)

    def jenseits(self, r: Richtung, s: float, seite: int) -> Tuple[float, float]:
        """
        Kraft und Moment der Pressung jenseits des Schnitts quer zu ``r`` im
        Abstand ``s`` von der Achse, auf der Seite ``seite`` (+1 oder −1): die
        Querkraft am Schnitt und das Moment um ihn, über die ganze Breite.
        """
        bx, by = self.B_x / 2.0, self.B_y / 2.0
        if r is Richtung.X:
            teil = rechteck(s, bx, -by, by) if seite > 0 else rechteck(-bx, -s, -by, by)
        else:
            teil = rechteck(-bx, bx, s, by) if seite > 0 else rechteck(-bx, bx, -by, -s)
        if s >= (bx if r is Richtung.X else by):
            return 0.0, 0.0
        F, Mx, My = self.ueber(teil)
        erstes = Mx if r is Richtung.X else My
        # Der Hebel ist der Abstand vom Schnitt: seite·x − s.
        return F, seite * erstes - s * F


def _linear(N: float, M_x: float, M_y: float, B_x: float, B_y: float) -> Pressung:
    """Die ganze Sohle trägt: σ = N/A + M_x·x/I_y + M_y·y/I_x."""
    A = B_x * B_y
    return Pressung(N / A, 12.0 * M_x / (B_y * B_x ** 3), 12.0 * M_y / (B_x * B_y ** 3), B_x, B_y)


def _dreieck(N: float, M: float, B: float, B_quer: float, r: Richtung,
             B_x: float, B_y: float) -> Pressung:
    """Die Fuge klafft, die Resultierende liegt auf einer Achse: das Dreieck des Buchs."""
    e = M / N
    rest = B / 2.0 - abs(e)
    laenge = 3.0 * rest
    spitze = 2.0 * N / (3.0 * B_quer * rest)
    vorzeichen = 1.0 if e >= 0.0 else -1.0
    k = vorzeichen * spitze / laenge
    # Null bei vorzeichen·x = B/2 − laenge.
    sigma_0 = -spitze * (B / 2.0 - laenge) / laenge
    if r is Richtung.X:
        return Pressung(sigma_0, k, 0.0, B_x, B_y)
    return Pressung(sigma_0, 0.0, k, B_x, B_y)


def _newton(N: float, M_x: float, M_y: float, B_x: float, B_y: float) -> Optional[Pressung]:
    """Die klaffende Fuge, zweiachsig: Newton über die gedrückte Fläche -- siehe Dateikopf."""
    p = _linear(N, M_x, M_y, B_x, B_y)
    ziel = (N, M_x, M_y)
    massstab = (N, N * B_x, N * B_y)
    for _ in range(SCHRITTE):
        m = momente(p.gedrueckt())
        if m.A <= 0.0:
            return None
        matrix = ((m.A, m.S_x, m.S_y), (m.S_x, m.I_xx, m.I_xy), (m.S_y, m.I_xy, m.I_yy))
        neu = _loesen(matrix, ziel)
        if neu is None:
            return None
        p = Pressung(neu[0], neu[1], neu[2], B_x, B_y)
        F, Mx, My = p.ueber(p.sohle)
        rest = (F - N, Mx - M_x, My - M_y)
        if all(abs(r) <= GENAU * s for r, s in zip(rest, massstab)):
            return p
    return None


def _loesen(a: Tuple[Tuple[float, ...], ...], b: Tuple[float, ...]) -> Optional[Tuple[float, ...]]:
    """Ein lineares System 3 × 3 nach Cramer -- ``None``, wo es singulär ist."""
    def det(m: Sequence[Sequence[float]]) -> float:
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    D = det(a)
    if abs(D) <= 1e-300:
        return None
    loesung = []
    for spalte in range(3):
        m = [list(zeile) for zeile in a]
        for i in range(3):
            m[i][spalte] = b[i]
        loesung.append(det(m) / D)
    return tuple(loesung)


def sohlpressung(N: float, M_x: float, M_y: float, B_x: float, B_y: float) -> Optional[Pressung]:
    """
    Die Pressung unter der Sohle B_x × B_y aus N (Druck positiv) und den
    Momenten -- ``None`` ohne Gleichgewicht: ohne Druck oder mit der
    Resultierenden auf oder ausserhalb des Rands der Sohle.
    """
    if N <= 0.0:
        return None
    e_x, e_y = M_x / N, M_y / N
    if abs(e_x) >= B_x / 2.0 or abs(e_y) >= B_y / 2.0:
        return None
    if abs(e_x) / B_x + abs(e_y) / B_y <= 1.0 / 6.0 + 1e-15:
        return _linear(N, M_x, M_y, B_x, B_y)
    if M_y == 0.0:
        return _dreieck(N, M_x, B_x, B_y, Richtung.X, B_x, B_y)
    if M_x == 0.0:
        return _dreieck(N, M_y, B_y, B_x, Richtung.Y, B_x, B_y)
    return _newton(N, M_x, M_y, B_x, B_y)


def streifenpressung(N: float, M: float, B: float) -> Optional[Pressung]:
    """Die Pressung unter einem Streifen der Breite B, je Meter: N in N/m, M in Nm/m."""
    return sohlpressung(N, M, 0.0, B, 1.0)


def steifigkeit(*, E: float, M_E: float, d: float, l: float) -> float:
    """
    Die relative Steifigkeit ``K = (1/12) · (E/M_E) · (d/l)³`` des Buchs
    (Kap. 11.3): ``E`` des Fundaments, ``M_E`` des Bodens, ``d`` die Dicke,
    ``l`` die Länge in der Richtung, um die es geht.
    """
    return E / M_E * (d / l) ** 3 / 12.0


def pohl_w(e_x_bezogen: float, e_y_bezogen: float) -> Optional[float]:
    """
    Der Beiwert w der Tabelle G des Buchs: die grösste Pressung, bezogen auf
    N/A, bei der Ausmitte ``e_x/B_x``, ``e_y/B_y`` -- für die Probe.
    """
    p = sohlpressung(1.0, e_x_bezogen, e_y_bezogen, 1.0, 1.0)
    return None if p is None else p.maximum
