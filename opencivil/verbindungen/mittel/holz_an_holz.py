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
from typing import ClassVar

from opencivil.core.einheiten import MM, N_PRO_MM2
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.verbindungen.mittel.stabduebel import DICKE_VOLL, Stifttrag

REFERENZ_SEITE = "SIA 265:2012, Tabelle 41, (120)"
REFERENZ_MITTE = "SIA 265:2012, Tabelle 41, (121)"
REFERENZ_KLEINER = "SIA 265:2012, Anhang A.1, (118)"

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
class Laschentrag(Stifttrag):
    """
    Ein Holz zwischen zwei anderen (:class:`Laschenlagen`), Tabelle 41: das
    Seitenholz hat einen Knick, das Mittelholz wächst geradlinig, und es zählt
    der kleinere Hilfswert.
    """

    lagen: Laschenlagen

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
    def t_voll_innen(self) -> float:
        """t_2,2."""
        return DICKE_VOLL / math.sqrt(1.0 + self.beta) * self.grunddicke_in(self.waende[1])

    @property
    def k_aussen(self) -> float:
        t = self.lagen.t_1 * 1e3
        if t <= self.t_knick:
            return ANTEIL_KNICK * self.k_voll * t / self.t_knick
        return self.k_voll * min(1.0, ANTEIL_KNICK + (1.0 - ANTEIL_KNICK) * (t - self.t_knick)
                                 / (self.t_voll - self.t_knick))

    @property
    def k_innen(self) -> float:
        return self.k_voll * min(1.0, self.lagen.t_2 * 1e3 / self.t_voll_innen)

    @property
    def duktil(self) -> bool:
        return (self.lagen.t_1 * 1e3 >= self.t_knick - 1e-6
                and self.lagen.t_2 * 1e3 >= self.t_voll_innen - 1e-6)

    @property
    def k_summe(self) -> float:
        return self.lagen.fugen * min(self.k_aussen, self.k_innen)

    def hilfswerte_schreiben(self, p, w, d, f_uk, f_h) -> Wert:
        lagen, aussen, innen = self.lagen, REFERENZ_SEITE, REFERENZ_MITTE
        beta = w.zahl("beta", r"\beta_f", self.beta)
        p.formel(beta, r"\frac{@b}{@a}", {"b": f_h[1], "a": f_h[0]},
                 titel=T("Mittelholz zu Seitenholz"), referenz=aussen,
                 name="Verhältnis der Lochleibungsfestigkeiten zweier Hölzer")
        k_voll = w.zahl("k_voll", r"k_{\beta,0}", self.k_voll)
        p.formel(k_voll, r"\sqrt{\frac{4 \cdot @b}{1 + @b}}", {"b": beta},
                 titel=T("Hilfswert, wenn beide Hölzer dick genug sind"), referenz=aussen,
                 name="Hilfswert zweier dicker Hölzer")
        einheiten = {"u": N_PRO_MM2, "h": N_PRO_MM2, "d": MM}

        def seite(name: str, symbol: str, beiwert: float, dicke: float, titel: str) -> Wert:
            wert = w.laenge(name, symbol, dicke * 1e-3)
            p.formel(wert, rf"{beiwert:.2f} \cdot \left(\sqrt{{\frac{{@b}}{{1 + @b}}}} + 1\right) "
                           r"\cdot \sqrt{\frac{@u}{@h}} \cdot \left(@d\right)^{0.8}",
                     {"b": beta, "u": f_uk, "h": f_h[0], "d": d}, titel=titel, referenz=aussen,
                     empirisch=einheiten,
                     name=("Seitenholz an Holz, ab dem der Stift sich biegt"
                           if beiwert == LASCHE_KNICK else "Seitenholz an Holz, volle Dicke"))
            return wert

        t_1, t_2 = w.laenge("t_1", "t_1", lagen.t_1), w.laenge("t_2", "t_2", lagen.t_2)
        voll = seite("t_12", "t_{1,2}", LASCHE_VOLL, self.t_voll,
                     T("Ab dieser Dicke trägt das Seitenholz voll"))
        k_1 = w.zahl("k_1", r"k_{\beta,1}", self.k_aussen)
        if lagen.t_1 * 1e3 >= self.t_voll:
            p.wert(k_1, titel=T("Das Seitenholz ist dick genug"), referenz=aussen)
        else:
            knick = seite("t_11", "t_{1,1}", LASCHE_KNICK, self.t_knick,
                          T("Dünner bricht nur das Holz"))
            titel = T("Hilfswert je Fuge am Seitenholz")
            if lagen.t_1 * 1e3 <= self.t_knick:
                p.formel(k_1, r"0.6 \cdot @k \cdot \frac{@t}{@a}", {"k": k_voll, "t": t_1, "a": knick},
                         titel=titel, referenz=aussen, name="Hilfswert eines dünnen Seitenholzes an Holz")
            else:
                p.formel(k_1, r"@k \cdot \left(0.6 + 0.4 \cdot \frac{@t - @a}{@b - @a}\right)",
                         {"k": k_voll, "t": t_1, "a": knick, "b": voll}, titel=titel,
                         referenz=aussen, name="Hilfswert eines Seitenholzes an Holz")
        voll_2 = w.laenge("t_22", "t_{2,2}", self.t_voll_innen * 1e-3)
        p.formel(voll_2, r"\frac{2.52}{\sqrt{1 + @b}} \cdot \sqrt{\frac{@u}{@h}} \cdot "
                         r"\left(@d\right)^{0.8}", {"b": beta, "u": f_uk, "h": f_h[1], "d": d},
                 titel=T("Ab dieser Dicke trägt das Mittelholz voll"), referenz=innen,
                 empirisch=einheiten, name="Mittelholz an Holz, volle Dicke")
        k_2 = w.zahl("k_2", r"k_{\beta,2}", self.k_innen)
        p.formel(k_2, r"@k \cdot \min\left(1;\ \frac{@t}{@v}\right)",
                 {"k": k_voll, "t": t_2, "v": voll_2}, titel=T("Hilfswert je Fuge am Mittelholz"),
                 referenz=innen, name="Hilfswert eines Mittelholzes an Holz")
        summe = w.zahl("k_summe", r"\Sigma k_\beta", self.k_summe)
        p.formel(summe, r"2 \cdot \min\left(@a;\ @b\right)", {"a": k_1, "b": k_2},
                 titel=T("Zwei Scherfugen, je mit dem kleineren Hilfswert"), referenz=REFERENZ_KLEINER,
                 name="Hilfswerte aller Scherfugen, Holz an Holz")
        return summe
