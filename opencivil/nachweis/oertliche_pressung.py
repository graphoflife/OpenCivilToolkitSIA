"""
opencivil/nachweis/oertliche_pressung.py -- die örtliche Pressung unter einer Teilfläche (SIA 262:2025, 4.2.1.11).

VERANTWORTUNG:
Um wie viel f_cd unter einer gleichmässig belasteten Teilfläche steigen
darf: ``k_c = √(A_c1/A_c0) ≤ 3.0`` (32). A_c0 ist die Teilfläche a_0 × b_0
auf einem Bauteil a × b der Höhe h, so gelegt, dass ``a − a_0 ≤ b − b_0``;
A_c1 die Fläche, über die sich die Last verteilt, mit ``a_1 = min(a; h)``
und ``b_1 = b_0 + a_1 − a_0`` (Figur 15). Eine Kreisfläche sinngemäss: ihr
Durchmesser wächst auf ``min(a; h)``. Unter einem langen Streifen, je Meter,
wächst nur die Breite: ``k_c = √(a_1/a_0)``.

Ein k_c unter eins erhöht nichts: dann gilt f_cd. Die Herleitung davon schreibt
:func:`beiwert_schreiben`, für das Fundament wie für den Stützenfuss.

EINHEITEN:
SI-Basis: m.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Tuple

from opencivil.core.einheiten import M2, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.nachweis.groessen import meter

REFERENZ = "SIA 262:2025, 4.2.1.11, (32)"
REFERENZ_FIGUR = "SIA 262:2025, 4.2.1.11, Figur 15"

#: Höchstens so viel (32).
HOECHSTENS = 3.0


@dataclass(frozen=True)
class Teilflaeche:
    """
    Die Teilfläche und die Fläche, über die sich ihre Last verteilt.
    ``rund``: a_0 und a_1 sind Durchmesser; ``streifen``: je Meter, ohne b.
    """

    a_0: float
    b_0: float
    a: float
    """Die Seite des Bauteils parallel zu a_0."""
    a_1: float
    b_1: float
    rund: bool = False
    streifen: bool = False

    @property
    def A_c0(self) -> float:
        if self.rund:
            return math.pi * self.a_0 ** 2 / 4.0
        return self.a_0 * (1.0 if self.streifen else self.b_0)

    @property
    def A_c1(self) -> float:
        if self.rund:
            return math.pi * self.a_1 ** 2 / 4.0
        return self.a_1 * (1.0 if self.streifen else self.b_1)

    @property
    def k_c(self) -> float:
        """``√(A_c1/A_c0)``, zwischen eins und drei."""
        return min(HOECHSTENS, max(1.0, math.sqrt(self.A_c1 / self.A_c0)))


def rechteck(*, c_x: float, c_y: float, B_x: float, B_y: float, h: float) -> Teilflaeche:
    """Die Teilfläche c_x × c_y auf dem Bauteil B_x × B_y × h, so gedreht, dass a − a_0 ≤ b − b_0."""
    if B_x - c_x <= B_y - c_y:
        a_0, b_0, a = c_x, c_y, B_x
    else:
        a_0, b_0, a = c_y, c_x, B_y
    a_1 = min(a, h)
    return Teilflaeche(a_0, b_0, a, a_1, b_0 + a_1 - a_0)


def kreis(*, D: float, B_x: float, B_y: float, h: float) -> Teilflaeche:
    """Ein Kreis vom Durchmesser D: er wächst sinngemäss auf ``min(a; h)``, a die kürzere Seite."""
    a = min(B_x, B_y)
    a_1 = min(a, h)
    return Teilflaeche(D, D, a, a_1, a_1, rund=True)


def streifen(*, c: float, B: float, h: float) -> Teilflaeche:
    """Ein Streifen der Breite c auf einem Bauteil der Breite B, je Meter."""
    return Teilflaeche(c, 1.0, B, min(B, h), 1.0, streifen=True)


def beiwert_schreiben(p: Protokoll, w: Zwischenwerte, fl: Teilflaeche, *, seite: Wert, h: Wert,
                      belastet: str) -> Tuple[Wert, Wert]:
    """
    Die Herleitung von k_c: ``seite`` ist die Seite des Bauteils parallel zu
    a_0, ``h`` seine Höhe, ``belastet`` sagt, was die Teilfläche ist. Zurück
    kommen A_c0 und k_c.
    """
    A_c0 = w.wert("A_c0", "A_{c0}", Groesse.aus_si(fl.A_c0, M2), 3)
    A_c1 = w.wert("A_c1", "A_{c1}", Groesse.aus_si(fl.A_c1, M2), 3)
    p.formel(meter(w, "a_1", "a_1", fl.a_1), r"\min\left[@B;\ @h\right]", {"B": seite, "h": h},
             titel=T("Seite der Verteilfläche"), referenz=REFERENZ_FIGUR,
             name="Seite der Verteilfläche")
    p.wert(A_c0, titel=belastet)
    p.wert(A_c1, titel=T("Verteilfläche, b_1 = b_0 + a_1 − a_0"), referenz=REFERENZ_FIGUR)
    k_c = w.zahl("k_c", "k_c", fl.k_c, stellen=3)
    p.formel(k_c, r"\min\left[3.0;\ \max\left[1;\ \sqrt{\frac{@A_c1}{@A_c0}}\right]\right]",
             {"A_c1": A_c1, "A_c0": A_c0}, titel=T("Beiwert der örtlichen Pressung"),
             referenz=REFERENZ, name="Beiwert der örtlichen Pressung")
    return A_c0, k_c
