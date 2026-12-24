"""
opencivil/verbindungen/mittel/holz_an_holz.py -- Stifte, die nur durch Holz gehen (SIA 265:2012).

VERANTWORTUNG:
Der Hilfswert k_β je Fuge, wo Holz an Holz liegt (Anhang A.1, Tabelle 41).
Was ein Stift sonst braucht -- Lochleibung, Fliessmoment, Widerstand --,
steht in :mod:`.stabduebel`.

EINHEITEN:
Wie dort: d, Dicken und Festigkeiten sind mm und N/mm² beim Rechnen.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, ClassVar, Tuple

from opencivil.core.einheiten import MM, N_PRO_MM2
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.verbindungen.mittel.stabduebel import DICKE_VOLL, Stifttrag

REFERENZ_SEITE = "SIA 265:2012, Tabelle 41, (120)"
REFERENZ_MITTE = "SIA 265:2012, Tabelle 41, (121)"
REFERENZ_KLEINER = "SIA 265:2012, Anhang A.1, (118)"

#: Dasselbe, wo nur zwei Hölzer aneinander liegen.
REFERENZ_EINZELN = ("SIA 265:2012, Tabelle 41, (124)", "SIA 265:2012, Tabelle 41, (125)")

#: Die Beiwerte der Dicken eines Seitenholzes, und welcher Teil von
#: k_β am Knick da ist (Tabelle 41).
LASCHE_KNICK, LASCHE_VOLL, ANTEIL_KNICK = 0.44, 1.26, 0.6


@dataclass(frozen=True)
class Laschenlagen:
    """Ein Mittelholz zwischen zwei Seitenhölzern, je ihre Dicke, m."""

    t_1: float
    t_2: float
    bleche: ClassVar[int] = 0
    fugen: ClassVar[int] = 2

    @property
    def trag(self) -> "type[Stifttrag]":
        return Laschentrag


@dataclass(frozen=True)
class Einzellagen:
    """Zwei Hölzer aneinander, je ihre Dicke, m."""

    t_1: float
    t_2: float
    bleche: ClassVar[int] = 0
    fugen: ClassVar[int] = 1

    @property
    def trag(self) -> "type[Stifttrag]":
        return Einzeltrag


def _mit_knick(t: float, knick: float, voll: float) -> float:
    """Welcher Teil von k_β bei der Dicke ``t`` da ist, in Geraden über 0, ``knick`` und ``voll``."""
    if t <= knick:
        return ANTEIL_KNICK * t / knick
    return min(1.0, ANTEIL_KNICK + (1.0 - ANTEIL_KNICK) * (t - knick) / (voll - knick))


@dataclass(frozen=True)
class Holztrag(Stifttrag):
    """
    Zwei Hölzer an einer Fuge, Tabelle 41: das Seitenholz hat einen Knick, und
    es zählt der kleinere Hilfswert.
    """

    @property
    def beta(self) -> float:
        """f_h,2,k zu f_h,1,k."""
        return self.waende[1].f_h / self.waende[0].f_h

    @property
    def k_voll(self) -> float:
        return math.sqrt(4.0 * self.beta / (1.0 + self.beta))

    @property
    def dicke_aussen(self) -> float:
        """(√(β/(1 + β)) + 1) · √(f_u,k/f_h,1,k) · d^0.8, mm."""
        return (math.sqrt(self.beta / (1.0 + self.beta)) + 1.0) * self.grunddicke

    @property
    def t_knick(self) -> float:
        """t_1,1."""
        return LASCHE_KNICK * self.dicke_aussen

    @property
    def t_voll(self) -> float:
        """t_1,2."""
        return LASCHE_VOLL * self.dicke_aussen

    @property
    def k_aussen(self) -> float:
        return self.k_voll * _mit_knick(self.lagen.t_1 * 1e3, self.t_knick, self.t_voll)

    @property
    def k_innen(self) -> float:
        """Der Hilfswert am zweiten Holz."""
        raise NotImplementedError

    @property
    def k_summe(self) -> float:
        return self.lagen.fugen * min(self.k_aussen, self.k_innen)

    def hilfswerte_schreiben(self, p, w, d, f_uk, f_h) -> Wert:
        beta = w.zahl("beta", r"\beta_f", self.beta)
        stelle = self.STELLEN[0]
        p.formel(beta, r"\frac{@b}{@a}", {"b": f_h[1], "a": f_h[0]},
                 titel=self.VERHAELTNIS, referenz=stelle,
                 name="Verhältnis der Lochleibungsfestigkeiten zweier Hölzer")
        k_voll = w.zahl("k_voll", r"k_{\beta,0}", self.k_voll)
        p.formel(k_voll, r"\sqrt{\frac{4 \cdot @b}{1 + @b}}", {"b": beta},
                 titel=T("Hilfswert, wenn beide Hölzer dick genug sind"), referenz=stelle,
                 name="Hilfswert zweier dicker Hölzer")
        zahlen = {"b": beta, "u": f_uk, "h": f_h[0], "d": d}
        k_1 = self._mit_knick_schreiben(
            p, w, 1, k_voll, zahlen, r"\sqrt{\frac{@b}{1 + @b}} + 1",
            (self.lagen.t_1, self.t_knick, self.t_voll, self.k_aussen),
            (T("Ab dieser Dicke trägt das Seitenholz voll"), T("Das Seitenholz ist dick genug"),
             T("Hilfswert je Fuge am Seitenholz")),
            ("Seitenholz an Holz, ab dem der Stift sich biegt", "Seitenholz an Holz, volle Dicke"))
        k_2 = self.innen_schreiben(p, w, k_voll, {**zahlen, "h": f_h[1]})
        summe = w.zahl("k_summe", r"\Sigma k_\beta", self.k_summe)
        self.summe_schreiben(p, summe, {"a": k_1, "b": k_2})
        return summe

    #: Die Normstellen am ersten und am zweiten Holz.
    STELLEN: ClassVar[Tuple[str, str]]
    VERHAELTNIS: ClassVar[str]

    def innen_schreiben(self, p: Protokoll, w: Zwischenwerte, k_voll: Wert, zahlen: Any) -> Wert:
        """Der Hilfswert am zweiten Holz."""
        raise NotImplementedError

    def summe_schreiben(self, p: Protokoll, summe: Wert, zahlen: Any) -> None:
        """Der Hilfswert aller Fugen, aus denen ``a`` und ``b`` der beiden Hölzer."""
        raise NotImplementedError

    def _mit_knick_schreiben(self, p: Protokoll, w: Zwischenwerte, nummer: int, k_voll: Wert,
                             zahlen: Any, klammer: str, werte: Tuple[float, float, float, float],
                             titel: Tuple[str, str, str], namen: Tuple[str, str]) -> Wert:
        """
        Die Dicken mit Knick und der Hilfswert dazu am Holz ``nummer``:
        ``werte`` sind seine Dicke in m, Knick und volle Dicke in mm und k_β.
        """
        dicke, knick, voll, k = werte
        stelle, t = self.STELLEN[nummer - 1], w.laenge(f"t_{nummer}", f"t_{nummer}", dicke)

        def grenze(stufe: int, beiwert: float, mm: float, was: str, name: str) -> Wert:
            wert = w.laenge(f"t_{nummer}{stufe}", f"t_{{{nummer},{stufe}}}", mm * 1e-3)
            p.formel(wert, rf"{beiwert:.2f} \cdot \left({klammer}\right) "
                           r"\cdot \sqrt{\frac{@u}{@h}} \cdot \left(@d\right)^{0.8}",
                     zahlen, titel=was, referenz=stelle, name=name,
                     empirisch={"u": N_PRO_MM2, "h": N_PRO_MM2, "d": MM})
            return wert

        oben = grenze(2, LASCHE_VOLL, voll, titel[0], namen[1])
        wert = w.zahl(f"k_{nummer}", rf"k_{{\beta,{nummer}}}", k)
        if dicke * 1e3 >= voll:
            p.wert(wert, titel=titel[1], referenz=stelle)
            return wert
        unten = grenze(1, LASCHE_KNICK, knick, T("Dünner bricht nur das Holz"), namen[0])
        if dicke * 1e3 <= knick:
            p.formel(wert, r"0.6 \cdot @k \cdot \frac{@t}{@a}", {"k": k_voll, "t": t, "a": unten},
                     titel=titel[2], referenz=stelle, name="Hilfswert eines dünnen Seitenholzes an Holz")
        else:
            p.formel(wert, r"@k \cdot \left(0.6 + 0.4 \cdot \frac{@t - @a}{@b - @a}\right)",
                     {"k": k_voll, "t": t, "a": unten, "b": oben}, titel=titel[2],
                     referenz=stelle, name="Hilfswert eines Seitenholzes an Holz")
        return wert


@dataclass(frozen=True)
class Laschentrag(Holztrag):
    """Ein Holz zwischen zwei anderen (:class:`Laschenlagen`): das Mittelholz hat keinen Knick."""

    lagen: Laschenlagen
    STELLEN = (REFERENZ_SEITE, REFERENZ_MITTE)
    VERHAELTNIS = T("Mittelholz zu Seitenholz")

    @property
    def t_voll_innen(self) -> float:
        """t_2,2."""
        return DICKE_VOLL / math.sqrt(1.0 + self.beta) * self.grunddicke_in(self.waende[1])

    @property
    def k_innen(self) -> float:
        return self.k_voll * min(1.0, self.lagen.t_2 * 1e3 / self.t_voll_innen)

    @property
    def duktil(self) -> bool:
        return (self.lagen.t_1 * 1e3 >= self.t_knick - 1e-6
                and self.lagen.t_2 * 1e3 >= self.t_voll_innen - 1e-6)

    def innen_schreiben(self, p, w, k_voll, zahlen) -> Wert:
        voll = w.laenge("t_22", "t_{2,2}", self.t_voll_innen * 1e-3)
        p.formel(voll, r"\frac{2.52}{\sqrt{1 + @b}} \cdot \sqrt{\frac{@u}{@h}} \cdot "
                       r"\left(@d\right)^{0.8}", zahlen,
                 titel=T("Ab dieser Dicke trägt das Mittelholz voll"), referenz=REFERENZ_MITTE,
                 empirisch={"u": N_PRO_MM2, "h": N_PRO_MM2, "d": MM},
                 name="Mittelholz an Holz, volle Dicke")
        k = w.zahl("k_2", r"k_{\beta,2}", self.k_innen)
        p.formel(k, r"@k \cdot \min\left(1;\ \frac{@t}{@v}\right)",
                 {"k": k_voll, "t": w.laenge("t_2", "t_2", self.lagen.t_2), "v": voll},
                 titel=T("Hilfswert je Fuge am Mittelholz"), referenz=REFERENZ_MITTE,
                 name="Hilfswert eines Mittelholzes an Holz")
        return k

    def summe_schreiben(self, p, summe, zahlen) -> None:
        p.formel(summe, r"2 \cdot \min\left(@a;\ @b\right)", zahlen,
                 titel=T("Zwei Scherfugen, je mit dem kleineren Hilfswert"), referenz=REFERENZ_KLEINER,
                 name="Hilfswerte aller Scherfugen, Holz an Holz")


@dataclass(frozen=True)
class Einzeltrag(Holztrag):
    """Zwei Hölzer aneinander (:class:`Einzellagen`): beide haben den Knick eines Seitenholzes."""

    lagen: Einzellagen
    STELLEN = REFERENZ_EINZELN
    VERHAELTNIS = T("Zweites Holz zum ersten")

    @property
    def dicke_innen(self) -> float:
        """(1/√(1 + β) + 1) · √(f_u,k/f_h,2,k) · d^0.8, mm."""
        return (1.0 / math.sqrt(1.0 + self.beta) + 1.0) * self.grunddicke_in(self.waende[1])

    @property
    def k_innen(self) -> float:
        return self.k_voll * _mit_knick(self.lagen.t_2 * 1e3, LASCHE_KNICK * self.dicke_innen,
                                        LASCHE_VOLL * self.dicke_innen)

    @property
    def duktil(self) -> bool:
        return (self.lagen.t_1 * 1e3 >= self.t_knick - 1e-6
                and self.lagen.t_2 * 1e3 >= LASCHE_KNICK * self.dicke_innen - 1e-6)

    def innen_schreiben(self, p, w, k_voll, zahlen) -> Wert:
        return self._mit_knick_schreiben(
            p, w, 2, k_voll, zahlen, r"\frac{1}{\sqrt{1 + @b}} + 1",
            (self.lagen.t_2, LASCHE_KNICK * self.dicke_innen, LASCHE_VOLL * self.dicke_innen,
             self.k_innen),
            (T("Ab dieser Dicke trägt das zweite Holz voll"), T("Das zweite Holz ist dick genug"),
             T("Hilfswert am zweiten Holz")),
            ("Zweites Holz an Holz, ab dem der Stift sich biegt", "Zweites Holz an Holz, volle Dicke"))

    def summe_schreiben(self, p, summe, zahlen) -> None:
        p.formel(summe, r"\min\left(@a;\ @b\right)", zahlen,
                 titel=T("Eine Scherfuge, mit dem kleineren Hilfswert"), referenz=REFERENZ_KLEINER,
                 name="Hilfswert der Scherfuge zweier Hölzer")
