"""
opencivil/verbindungen/mittel/stabduebel.py -- Stabdübel im Holz mit Schlitzblechen.

VERANTWORTUNG:
Durchmesser und Mindestabstände eines Stabdübels und was er rechtwinklig zu
seiner Achse in einem Holz mit eingeschlitzten Blechen trägt, nach SIA
265:2012, 6.1.4 und 6.2: Lochleibungsfestigkeit (Tabelle 18), Fliessmoment
(87), Beiwert der Reihe (86), Hilfswert k_β je Scherfuge und Widerstand (88).
:func:`stifttrag` rechnet, :func:`stifttrag_schreiben` schreibt dasselbe in
die Herleitung.

DER HILFSWERT k_β:
Immer nach Anhang A.1, Tabelle 42: er enthält die vereinfachte Tabelle 19 und
ist nie ungünstiger. Eine Fuge am Seitenholz (A) hat den Knick bei t_1,1, eine
am Mittelholz (B) wächst geradlinig bis t_2,2.

MEHRERE BLECHE:
Die Norm gibt k_β nur, wo t_2 ≥ 2·t_1 (Fuge A) und t_1 ≥ 0.35·t_2 (Fuge B)
ist. Ausserhalb gilt er nur, wo beide Hölzer ihre volle Dicke haben: dann
versagt überall der Stahl, und k_β ist 2 (nach Vorgabe, nicht nachgeschlagen).
Sonst gibt es keinen Widerstand (:attr:`Stifttrag.ohne_formel`).

EIN STABDÜBEL ALLEIN IN SEINER REIHE:
(86) gibt für n = 1 weniger als eins, Tabelle 17 nennt 1.0: es gilt die Tabelle.

EINHEITEN:
Die Formeln der Norm sind an mm und N gebunden, die Rohdichte an kg/m³:
:class:`Stifttrag` rechnet in ihnen und gibt SI-Basis zurück.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, NamedTuple, Optional

from opencivil.core.einheiten import GRAD, KG_PRO_M3, MM, N_PRO_MM2, NMM, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert

TABELLE_18 = "SIA 265:2012, 6.1.4.3, Tabelle 18"
TABELLE_20 = "SIA 265:2012, 6.2.1.2, Tabelle 20"
TABELLE_21 = "SIA 265:2012, 6.2.1.4, Tabelle 21"
REFERENZ_FLIESSMOMENT = "SIA 265:2012, 6.1.4.4, (87)"
REFERENZ_REIHE = "SIA 265:2012, 6.1.4.2, (86)"
REFERENZ_EINS = "SIA 265:2012, 6.1.4.2, Tabelle 17"
REFERENZ_WIDERSTAND = "SIA 265:2012, 6.2.1.1, (88)"
REFERENZ_FUGE = {"einzeln": "SIA 265:2012, Tabelle 42, (129)",
                 "aussen": "SIA 265:2012, Tabelle 42, (130)",
                 "innen": "SIA 265:2012, Tabelle 42, (131)"}

#: Der Beiwert k_α in (88): er enthält γ_M und η_M.
K_ALPHA = 0.73

#: k_β am Knick und bei voller Dicke, und die Beiwerte ihrer Holzdicken (Tabelle 42).
K_KNICK, K_VOLL = 1.2, 2.0
DICKE_KNICK, DICKE_VOLL = 0.89, 2.52

#: Zwischen welchen Verhältnissen t_2/t_1 Tabelle 42 für mehrere Bleche gilt.
VERHAELTNIS_AB, VERHAELTNIS_BIS = 2.0, 1.0 / 0.35

#: Um so viel darf das Loch im Blech grösser sein als der Stabdübel, m (8.5.4).
LOCHSPIEL = 1e-3


class Stabduebelgroesse(Wahl):
    """Der Durchmesser eines Stabdübels -- die Norm lässt 6 bis 30 mm zu (6.2.1.1)."""

    D8 = ("8", "⌀8")
    D10 = ("10", "⌀10")
    D12 = ("12", "⌀12")
    D16 = ("16", "⌀16")
    D20 = ("20", "⌀20")
    D24 = ("24", "⌀24")

    @property
    def d(self) -> float:
        """In mm."""
        return float(self.value)

    @property
    def mindest(self) -> "Holzabstaende":
        """Die Mindestabstände in mm (Tabelle 20), Rand und Ende je als beansprucht."""
        return Holzabstaende(7.0 * self.d, 3.0 * self.d, max(7.0 * self.d, 80.0), 4.0 * self.d)

    @property
    def regel(self) -> "Holzabstaende":
        """
        Womit gerechnet wird, wo niemand eigene Abstände wählt, in mm: die
        Mindestabstände, quer zur Faser 4 statt 3 Durchmesser, auf 5 mm
        aufgerundet (nach Vorgabe, nicht nachgeschlagen).
        """
        m = self.mindest
        return Holzabstaende(*(math.ceil(a / 5.0 - 1e-9) * 5.0
                               for a in (m.a_1, m.a_4, m.a_3, m.a_4)))


class Holzabstaende(NamedTuple):
    """
    Abstände in mm: a_1 untereinander längs der Faser, a_2 quer dazu, a_3 zum
    Hirnholz, a_4 zum Rand quer zur Faser.
    """

    a_1: float
    a_2: float
    a_3: float
    a_4: float


@dataclass(frozen=True)
class Stabduebel:
    """Ein Stabdübel, wie er gewählt ist."""

    groesse: Stabduebelgroesse
    f_uk: float
    """Seine Zugfestigkeit, Pa."""

    @property
    def name(self) -> str:
        return self.groesse.beschriftung

    @property
    def d(self) -> float:
        return self.groesse.d * 1e-3

    @property
    def d_0(self) -> float:
        """Das Loch im Blech."""
        return self.d + LOCHSPIEL


@dataclass(frozen=True)
class Holzlagen:
    """Wie die Bleche ein Holz teilen: aussen zwei Seitenhölzer, dazwischen Mittelhölzer, m."""

    bleche: int
    t_1: float
    t_2: float
    """Die Dicke eines Mittelholzes -- 0 bei einem Blech."""

    @property
    def dicke(self) -> float:
        """Alles Holz zusammen, ohne die Schlitze."""
        return 2.0 * self.t_1 + (self.bleche - 1) * self.t_2

    @property
    def fugen(self) -> int:
        return 2 * self.bleche

    @property
    def fugen_innen(self) -> int:
        """Die Fugen B an den Mittelhölzern; die zwei äusseren sind die Fugen A."""
        return self.fugen - 2

    @property
    def im_bereich(self) -> bool:
        """Ob Tabelle 42 für diese Teilung k_β gibt."""
        if self.bleche == 1:
            return True
        return VERHAELTNIS_AB - 1e-6 <= self.t_2 / self.t_1 <= VERHAELTNIS_BIS + 1e-6


@dataclass(frozen=True)
class Stifttrag:
    """
    Was ein Stabdübel unter einer Kraft im Winkel ``alpha`` (Grad) zur Faser
    trägt, für η_w = η_t = 1 -- je Zwischenwert der Norm eine Eigenschaft, in
    mm und N.
    """

    stift: Stabduebel
    lagen: Holzlagen
    rho_k: float
    laubholz: bool
    n: int
    """Wie viele hintereinander in Faserrichtung stehen."""

    a_1: float
    """Ihr Abstand, m."""

    alpha: float

    @property
    def d(self) -> float:
        return self.stift.groesse.d

    @property
    def f_h_0(self) -> float:
        return 0.082 * (1.0 - 0.01 * self.d) * self.rho_k

    @property
    def quer(self) -> float:
        """Der Grundwert im Nenner von f_h,90,k: 0.90 bei Laubholz, sonst 1.35."""
        return 0.90 if self.laubholz else 1.35

    @property
    def f_h_90(self) -> float:
        return self.f_h_0 / (self.quer + 0.015 * self.d)

    @property
    def f_h(self) -> float:
        """Schräg zur Faser geradlinig zwischen beiden (Tabelle 18, Fussnote)."""
        return self.f_h_0 + (self.f_h_90 - self.f_h_0) * self.alpha / 90.0

    @property
    def M_u(self) -> float:
        return 0.3 * self.stift.f_uk / 1e6 * self.d ** 2.6

    @property
    def grunddicke(self) -> float:
        """√(f_u,k/f_h,k) · d^0.8: das Mass, in dem Tabelle 42 die Holzdicken zählt, mm."""
        return math.sqrt(self.stift.f_uk / 1e6 / self.f_h) * self.d ** 0.8

    @property
    def t_knick(self) -> float:
        """t_1,1: dünner versagt das Seitenholz nur auf Lochleibung."""
        return DICKE_KNICK * self.grunddicke

    @property
    def t_voll(self) -> float:
        """t_1,2 und t_2,2: ab hier fliesst der Stabdübel, dickeres Holz bringt nichts mehr."""
        return DICKE_VOLL * self.grunddicke

    @property
    def k_aussen(self) -> float:
        """k_β einer Fuge am Seitenholz."""
        t = self.lagen.t_1 * 1e3
        if t <= self.t_knick:
            return K_KNICK * t / self.t_knick
        return min(K_VOLL, K_KNICK + (K_VOLL - K_KNICK) * (t - self.t_knick)
                   / (self.t_voll - self.t_knick))

    @property
    def k_innen(self) -> float:
        """k_β einer Fuge an einem Mittelholz."""
        return K_VOLL * min(1.0, self.lagen.t_2 * 1e3 / self.t_voll)

    @property
    def ohne_formel(self) -> bool:
        """Ob die Norm für diese Teilung kein k_β gibt -- siehe Dateikopf."""
        voll = min(self.lagen.t_1, self.lagen.t_2) * 1e3 >= self.t_voll - 1e-6
        return not self.lagen.im_bereich and not voll

    @property
    def duktil(self) -> bool:
        """Ob der Stabdübel sich biegt, bevor das Holz bricht (Tabelle 16)."""
        return (self.lagen.t_1 * 1e3 >= self.t_knick - 1e-6
                and (self.lagen.bleche == 1 or self.lagen.t_2 * 1e3 >= self.t_voll - 1e-6))

    @property
    def k_summe(self) -> float:
        """p · k_β über alle Fugen."""
        return 2.0 * self.k_aussen + self.lagen.fugen_innen * self.k_innen

    @property
    def k_red(self) -> float:
        if self.n == 1:
            return 1.0
        laengs = self.n ** -0.1 * (self.a_1 * 1e3 / (10.0 * self.d)) ** 0.25
        return min(1.0, laengs * (90.0 - self.alpha) / 90.0 + self.alpha / 90.0)

    @property
    def R(self) -> float:
        """Der Widerstand eines Stabdübels, N."""
        return K_ALPHA * self.k_red * self.k_summe * math.sqrt(self.M_u * self.f_h * self.d)


def blechanteil(lagen: Holzlagen, je_winkel: List[Stifttrag]) -> float:
    """
    Wie viel der ganzen Kraft das am stärksten belastete Blech bekommt: es
    zählen die Fugen an seinen beiden Seiten, je mit ihrem k_β. Aussen liegt
    eine Fuge A und eine B, innen zwei B; das Grösste aus ``je_winkel``.
    """
    if lagen.bleche <= 2:
        return 1.0 / lagen.bleche
    return max(max(t.k_aussen + t.k_innen, 2.0 * t.k_innen) / t.k_summe for t in je_winkel)


def verschiebungsmodul(d: float, rho_k: float) -> float:
    """K_ser längs der Faser je Stabdübel und Fuge Stahl–Holz (Tabelle 21), N/mm; ``d`` in mm."""
    return 6.0 * math.sqrt(rho_k) * d ** 1.7


def stifttrag_schreiben(p: Protokoll, w: Zwischenwerte, s: Stifttrag, *, d: Wert, f_uk: Wert,
                        rho_k: Wert, a_1: Optional[Wert], eta: Wert) -> Wert:
    """
    Der Widerstand eines Stabdübels mit seiner Herleitung, mit dem Beiwert
    ``eta`` des Holzes -- ``a_1`` nur, wo mehrere hintereinander stehen.
    """
    alpha = w.wert("alpha", r"\alpha", Groesse(s.alpha, GRAD), 1)
    f_0 = w.spannung("f_h_0", "f_{h,0,k}", s.f_h_0 * 1e6, stellen=2)
    p.formel(f_0, r"0.082 \cdot \left(1 - 0.01 \cdot @d\right) \cdot @r", {"d": d, "r": rho_k},
             empirisch={"d": MM, "r": KG_PRO_M3},
             titel=T("Lochleibungsfestigkeit längs der Faser, vorgebohrt"), referenz=TABELLE_18,
             name="Lochleibungsfestigkeit längs der Faser")
    f_h = f_0
    if s.alpha > 0.0:
        f_90 = w.spannung("f_h_90", "f_{h,90,k}", s.f_h_90 * 1e6, stellen=2)
        p.formel(f_90, rf"\frac{{@f}}{{{s.quer:.2f} + 0.015 \cdot @d}}", {"f": f_0, "d": d},
                 empirisch={"f": N_PRO_MM2, "d": MM}, titel=T("Quer zur Faser"), referenz=TABELLE_18,
                 name=("Lochleibungsfestigkeit quer zur Faser, Laubholz" if s.laubholz
                       else "Lochleibungsfestigkeit quer zur Faser"))
        f_h = w.spannung("f_h", r"f_{h,\alpha,k}", s.f_h * 1e6, stellen=2)
        p.formel(f_h, r"@l + \left(@q - @l\right) \cdot \frac{@a}{90^{\circ}}",
                 {"l": f_0, "q": f_90, "a": alpha},
                 titel=T("Schräg zur Faser, geradlinig dazwischen"), referenz=TABELLE_18,
                 name="Lochleibungsfestigkeit schräg zur Faser")
    M_u = w.wert("M_u", "M_{u,k}", Groesse(s.M_u, NMM), 0)
    p.formel(M_u, r"0.3 \cdot @f \cdot \left(@d\right)^{2.6}", {"f": f_uk, "d": d},
             empirisch={"f": N_PRO_MM2, "d": MM}, titel=T("Fliessmoment des Stabdübels"), referenz=REFERENZ_FLIESSMOMENT,
             name="Fliessmoment eines Stabdübels")
    summe = _hilfswerte_schreiben(p, w, s, d, f_uk, f_h)
    k_red = w.zahl("k_red", "k_{red}", s.k_red)
    n = w.zahl("n_0", "n", s.n, stellen=0)
    if s.n == 1:
        p.wert(k_red, titel=T("Nur ein Stabdübel in Faserrichtung"), referenz=REFERENZ_EINS)
    else:
        p.formel(k_red, r"\min\left(1;\ @n^{-0.1} \cdot \sqrt[4]{\frac{@a1}{10 \cdot @d}} \cdot "
                        r"\frac{90^{\circ} - @a}{90^{\circ}} + \frac{@a}{90^{\circ}}\right)",
                 {"n": n, "a1": a_1, "d": d, "a": alpha},
                 titel=T("Mehrere hintereinander tragen je weniger"), referenz=REFERENZ_REIHE,
                 name="Beiwert mehrerer Stabdübel hintereinander")
    R = w.kraft("R_d", "R_d", s.R * eta.groesse.si, stellen=2)
    p.formel(R, r"0.73 \cdot @e \cdot @r \cdot @k \cdot \sqrt{@M \cdot @f \cdot @d}",
             {"e": eta, "r": k_red, "k": summe, "M": M_u, "f": f_h, "d": d},
             titel=T("Widerstand eines Stabdübels, alle Fugen zusammen"),
             referenz=REFERENZ_WIDERSTAND, name="Widerstand eines Stabdübels im Holz")
    return R


def _hilfswerte_schreiben(p: Protokoll, w: Zwischenwerte, s: Stifttrag, d: Wert, f_uk: Wert,
                          f_h: Wert) -> Wert:
    """Die Holzdicken und k_β je Fuge -- und ihre Summe p·k_β."""
    lagen, aussen = s.lagen, REFERENZ_FUGE["einzeln" if s.lagen.bleche == 1 else "aussen"]
    zahlen = {"u": f_uk, "h": f_h, "d": d}

    def dicke(name: str, symbol: str, beiwert: float, si: float, titel: str, stelle: str) -> Wert:
        wert = w.laenge(name, symbol, si * 1e-3)
        p.formel(wert, rf"{beiwert:.2f} \cdot \sqrt{{\frac{{@u}}{{@h}}}} \cdot "
                       r"\left(@d\right)^{0.8}", zahlen, titel=titel, referenz=stelle,
                 empirisch={"u": N_PRO_MM2, "h": N_PRO_MM2, "d": MM},
                 name=("Holzdicke, ab der ein Stabdübel sich biegt" if beiwert == DICKE_KNICK
                       else "Holzdicke für vollen Widerstand"))
        return wert

    t_1 = w.laenge("t_1", "t_1", lagen.t_1)
    voll = dicke("t_12", "t_{1,2}", DICKE_VOLL, s.t_voll,
                 T("Ab dieser Dicke trägt das Seitenholz voll"), aussen)
    k_1 = w.zahl("k_1", r"k_{\beta,1}", s.k_aussen)
    if s.k_aussen >= K_VOLL:
        p.wert(k_1, titel=T("Das Seitenholz ist dick genug"), referenz=aussen)
    else:
        knick = dicke("t_11", "t_{1,1}", DICKE_KNICK, s.t_knick,
                      T("Dünner bricht nur das Holz"), aussen)
        titel = T("Hilfswert je Fuge am Seitenholz")
        if s.lagen.t_1 * 1e3 <= s.t_knick:
            p.formel(k_1, r"1.2 \cdot \frac{@t}{@a}", {"t": t_1, "a": knick}, titel=titel,
                     referenz=aussen, name="Hilfswert eines dünnen Seitenholzes")
        else:
            p.formel(k_1, r"1.2 + 0.8 \cdot \frac{@t - @a}{@b - @a}",
                     {"t": t_1, "a": knick, "b": voll}, titel=titel, referenz=aussen,
                     name="Hilfswert eines Seitenholzes")
    summe = w.zahl("k_summe", r"\Sigma k_\beta", s.k_summe)
    if lagen.bleche == 1:
        p.formel(summe, r"2 \cdot @k", {"k": k_1}, titel=T("Zwei Scherfugen"),
                 referenz=REFERENZ_WIDERSTAND, name="Hilfswerte aller Scherfugen, ein Blech")
        return summe
    innen = REFERENZ_FUGE["innen"]
    t_2 = w.laenge("t_2", "t_2", lagen.t_2)
    k_2 = w.zahl("k_2", r"k_{\beta,2}", s.k_innen)
    voll_2 = dicke("t_22", "t_{2,2}", DICKE_VOLL, s.t_voll,
                   T("Ab dieser Dicke trägt das Mittelholz voll"), innen)
    p.formel(k_2, r"2 \cdot \min\left(1;\ \frac{@t}{@v}\right)", {"t": t_2, "v": voll_2},
             titel=T("Hilfswert je Fuge am Mittelholz"), referenz=innen,
             name="Hilfswert eines Mittelholzes")
    p.formel(summe, r"2 \cdot @a + @n \cdot @b",
             {"a": k_1, "n": w.zahl("p_B", "p_B", lagen.fugen_innen, stellen=0), "b": k_2},
             titel=T("Zwei Fugen aussen, die übrigen innen"), referenz=REFERENZ_WIDERSTAND,
             name="Hilfswerte aller Scherfugen, mehrere Bleche")
    return summe
