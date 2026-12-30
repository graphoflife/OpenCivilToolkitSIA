"""
opencivil/verbindungen/mittel/stabduebel.py -- Stabdübel und Bolzen im Holz.

VERANTWORTUNG:
Durchmesser und Mindestabstände eines Stifts -- Stabdübel oder Bolzen -- und
was er rechtwinklig zu seiner Achse im Holz trägt, nach SIA 265:2012, 6.1.4,
6.2 und 6.3: Lochleibungsfestigkeit (Tabelle 18), Fliessmoment (87), Beiwert
der Reihe (86), Hilfswert k_β je Scherfuge und Widerstand (88).
:class:`Stifttrag` rechnet, :func:`stifttrag_schreiben` schreibt dasselbe in
die Herleitung.

DIE LAGEN:
Wie Holz und Blech aufeinander folgen, bestimmt k_β: Bleche in Schlitzen
(:class:`Holzlagen`), je eines aussen (:class:`Aussenlagen`) oder Holz an Holz
(:mod:`.holz_an_holz`). Jede Lage nennt ihre Klasse von :class:`Stifttrag`.

DER HILFSWERT k_β:
Immer nach Anhang A.1, Tabelle 42: er enthält die vereinfachte Tabelle 19 und
ist nie ungünstiger. Eine Fuge am Seitenholz (A) hat den Knick bei t_1,1, eine
am Mittelholz (B) wächst geradlinig bis t_2,2.

MEHRERE BLECHE:
Die Norm gibt k_β nur, wo t_2 ≥ 2·t_1 (Fuge A) und t_1 ≥ 0.35·t_2 (Fuge B)
ist. Ausserhalb gilt er nur, wo beide Hölzer ihre volle Dicke haben: dann
versagt überall der Stahl, und k_β ist 2 (nach Vorgabe, nicht nachgeschlagen).
Sonst gibt es keinen Widerstand (:attr:`Stifttrag.ohne_formel`).

EIN STIFT ALLEIN IN SEINER REIHE:
(86) gibt für n = 1 weniger als eins, Tabelle 17 nennt 1.0: es gilt die Tabelle.

EINHEITEN:
Die Formeln der Norm sind an mm und N gebunden, die Rohdichte an kg/m³:
:class:`Stifttrag` rechnet in ihnen und gibt SI-Basis zurück.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, ClassVar, NamedTuple, Optional, Sequence, Tuple

from opencivil.core.einheiten import KG_PRO_M3, MM, NMM, N_PRO_MM2, Groesse, kleinstes
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, satzanfang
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
                 "innen": "SIA 265:2012, Tabelle 42, (131)",
                 "mitte": "SIA 265:2012, Tabelle 42, (128)"}

#: Der Beiwert k_α in (88): er enthält γ_M und η_M.
K_ALPHA = 0.73

#: k_β am Knick und bei voller Dicke, und die Beiwerte ihrer Holzdicken (Tabelle 42).
K_KNICK, K_VOLL = 1.2, 2.0
DICKE_KNICK, DICKE_VOLL = 0.89, 2.52

#: Dasselbe für ein Holz zwischen zwei Blechen: k_β bei voller Dicke, und deren Beiwert.
K_MITTE, DICKE_MITTE = math.sqrt(2.0), 1.78

#: Zwischen welchen Verhältnissen t_2/t_1 Tabelle 42 für mehrere Bleche gilt.
VERHAELTNIS_AB, VERHAELTNIS_BIS = 2.0, 1.0 / 0.35

#: Um so viel darf das Loch grösser sein als der Stift, m: im Blech (8.5.4) und
#: bei Bolzen auch im Holz (6.3.1.1).
LOCHSPIEL = 1e-3


class Stiftgroesse(Wahl):
    """Der Durchmesser eines Stifts -- die Norm lässt 6 bis 30 mm zu (6.2.1.1)."""

    @property
    def d(self) -> float:
        """In mm."""
        return float(self.value.lstrip("M"))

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


class Stabduebelgroesse(Stiftgroesse):
    """Ein Stabdübel, satt im Holz."""

    D8 = ("8", "⌀8")
    D10 = ("10", "⌀10")
    D12 = ("12", "⌀12")
    D16 = ("16", "⌀16")
    D20 = ("20", "⌀20")
    D24 = ("24", "⌀24")


class Bolzengroesse(Stiftgroesse):
    """Ein Bolzen mit Mutter und zwei Unterlagsscheiben: er trägt wie ein Stabdübel (6.3.1.2)."""

    M12 = "M12"
    M16 = "M16"
    M20 = "M20"
    M24 = "M24"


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
class Stift:
    """Ein Stabdübel oder Bolzen, wie er gewählt ist."""

    groesse: Stiftgroesse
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

    @property
    def d_holz(self) -> float:
        """Das Loch im Holz: ein Stabdübel sitzt satt darin, ein Bolzen mit Spiel."""
        return self.d_0 if isinstance(self.groesse, Bolzengroesse) else self.d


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

    @property
    def trag(self) -> "type[Stifttrag]":
        return Schlitztrag


@dataclass(frozen=True)
class Aussenlagen:
    """Ein Holz der Dicke ``dicke`` zwischen zwei Blechen, m."""

    dicke: float
    bleche: ClassVar[int] = 2
    fugen: ClassVar[int] = 2

    @property
    def trag(self) -> "type[Stifttrag]":
        return Aussentrag


@dataclass(frozen=True)
class Lochwand:
    """
    Ein Holz am Stift, unter einer Kraft im Winkel ``alpha`` (Grad) zu seiner
    Faser -- je Zwischenwert der Norm eine Eigenschaft, in mm und N/mm².
    """

    d: float
    rho_k: float
    laubholz: bool
    n: int
    """Wie viele Stifte in ihm hintereinander in Faserrichtung stehen."""

    a_1: float
    """Ihr Abstand, m."""

    alpha: float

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
    def k_red(self) -> float:
        if self.n == 1:
            return 1.0
        laengs = self.n ** -0.1 * (self.a_1 * 1e3 / (10.0 * self.d)) ** 0.25
        return min(1.0, laengs * (90.0 - self.alpha) / 90.0 + self.alpha / 90.0)


@dataclass(frozen=True)
class Stifttrag:
    """
    Was ein Stift trägt, für η_w = η_t = 1, in mm und N. Je Art der ``lagen``
    eine Klasse mit ihrem k_β.
    """

    stift: Stift
    lagen: Any
    waende: Tuple[Lochwand, ...]
    """Die Hölzer, das Seitenholz zuerst: seine Lochleibungsfestigkeit steht in (88)."""

    @property
    def d(self) -> float:
        return self.stift.groesse.d

    @property
    def f_h(self) -> float:
        return self.waende[0].f_h

    @property
    def M_u(self) -> float:
        return 0.3 * self.stift.f_uk / 1e6 * self.d ** 2.6

    @property
    def grunddicke(self) -> float:
        """√(f_u,k/f_h,k) · d^0.8: das Mass, in dem Tabelle 42 die Holzdicken zählt, mm."""
        return self.grunddicke_in(self.waende[0])

    def grunddicke_in(self, wand: Lochwand) -> float:
        return math.sqrt(self.stift.f_uk / 1e6 / wand.f_h) * self.d ** 0.8

    @property
    def k_summe(self) -> float:
        """p · k_β über alle Fugen."""
        raise NotImplementedError

    @property
    def duktil(self) -> bool:
        """Ob der Stift sich biegt, bevor das Holz bricht (Tabelle 16)."""
        raise NotImplementedError

    @property
    def ohne_formel(self) -> bool:
        """Ob die Norm für diese Lagen kein k_β gibt."""
        return False

    @property
    def k_red(self) -> float:
        """Der kleinste aller Hölzer (6.1.4.2)."""
        return min(wand.k_red for wand in self.waende)

    @property
    def R(self) -> float:
        """Der Widerstand eines Stifts, N."""
        return K_ALPHA * self.k_red * self.k_summe * math.sqrt(self.M_u * self.f_h * self.d)

    def hilfswerte_schreiben(self, p: Protokoll, w: Zwischenwerte, d: Wert, f_uk: Wert,
                             f_h: Sequence[Wert]) -> Wert:
        """Die Holzdicken und k_β je Fuge -- und ihre Summe p·k_β. ``f_h`` je Holz, wie ``waende``."""
        raise NotImplementedError

    def dicke_schreiben(self, p: Protokoll, w: Zwischenwerte, name: str, symbol: str,
                        beiwert: float, zahlen: Any, titel: str, stelle: str) -> Wert:
        """Eine Holzdicke der Tabelle 42: ``beiwert`` · :attr:`grunddicke`."""
        wert = w.laenge(name, symbol, beiwert * self.grunddicke * 1e-3)
        p.formel(wert, rf"{beiwert:.2f} \cdot \sqrt{{\frac{{@u}}{{@h}}}} \cdot "
                       r"\left(@d\right)^{0.8}", zahlen, titel=titel, referenz=stelle,
                 empirisch={"u": N_PRO_MM2, "h": N_PRO_MM2, "d": MM},
                 name=("Holzdicke, ab der ein Stabdübel sich biegt" if beiwert == DICKE_KNICK
                       else "Holzdicke für vollen Widerstand"))
        return wert


@dataclass(frozen=True)
class Schlitztrag(Stifttrag):
    """Mit Blechen in Schlitzen (:class:`Holzlagen`)."""

    lagen: Holzlagen

    @property
    def t_knick(self) -> float:
        """t_1,1: dünner versagt das Seitenholz nur auf Lochleibung."""
        return DICKE_KNICK * self.grunddicke

    @property
    def t_voll(self) -> float:
        """t_1,2 und t_2,2: ab hier fliesst der Stift, dickeres Holz bringt nichts mehr."""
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
        return (self.lagen.t_1 * 1e3 >= self.t_knick - 1e-6
                and (self.lagen.bleche == 1 or self.lagen.t_2 * 1e3 >= self.t_voll - 1e-6))

    @property
    def k_summe(self) -> float:
        """p · k_β über alle Fugen."""
        return 2.0 * self.k_aussen + self.lagen.fugen_innen * self.k_innen

    def hilfswerte_schreiben(self, p, w, d, f_uk, f_h) -> Wert:
        lagen = self.lagen
        aussen = REFERENZ_FUGE["einzeln" if lagen.bleche == 1 else "aussen"]
        zahlen = {"u": f_uk, "h": f_h[0], "d": d}
        t_1 = w.laenge("t_1", "t_1", lagen.t_1)
        voll = self.dicke_schreiben(p, w, "t_12", "t_{1,2}", DICKE_VOLL, zahlen,
                                    T("Ab dieser Dicke trägt das Seitenholz voll"), aussen)
        k_1 = w.zahl("k_1", r"k_{\beta,1}", self.k_aussen)
        if self.k_aussen >= K_VOLL:
            p.wert(k_1, titel=T("Das Seitenholz ist dick genug"), referenz=aussen)
        else:
            knick = self.dicke_schreiben(p, w, "t_11", "t_{1,1}", DICKE_KNICK, zahlen,
                                         T("Dünner bricht nur das Holz"), aussen)
            titel = T("Hilfswert je Fuge am Seitenholz")
            if lagen.t_1 * 1e3 <= self.t_knick:
                p.formel(k_1, r"1.2 \cdot \frac{@t}{@a}", {"t": t_1, "a": knick}, titel=titel,
                         referenz=aussen, name="Hilfswert eines dünnen Seitenholzes")
            else:
                p.formel(k_1, r"1.2 + 0.8 \cdot \frac{@t - @a}{@b - @a}",
                         {"t": t_1, "a": knick, "b": voll}, titel=titel, referenz=aussen,
                         name="Hilfswert eines Seitenholzes")
        summe = w.zahl("k_summe", r"\Sigma k_\beta", self.k_summe)
        if lagen.bleche == 1:
            p.formel(summe, r"2 \cdot @k", {"k": k_1}, titel=T("Zwei Scherfugen"),
                     referenz=REFERENZ_WIDERSTAND, name="Hilfswerte aller Scherfugen, ein Blech")
            return summe
        innen = REFERENZ_FUGE["innen"]
        t_2 = w.laenge("t_2", "t_2", lagen.t_2)
        k_2 = w.zahl("k_2", r"k_{\beta,2}", self.k_innen)
        voll_2 = self.dicke_schreiben(p, w, "t_22", "t_{2,2}", DICKE_VOLL, zahlen,
                                      T("Ab dieser Dicke trägt das Mittelholz voll"), innen)
        p.formel(k_2, r"2 \cdot \min\left(1;\ \frac{@t}{@v}\right)", {"t": t_2, "v": voll_2},
                 titel=T("Hilfswert je Fuge am Mittelholz"), referenz=innen,
                 name="Hilfswert eines Mittelholzes")
        p.formel(summe, r"2 \cdot @a + @n \cdot @b",
                 {"a": k_1, "n": w.zahl("p_B", "p_B", lagen.fugen_innen, stellen=0), "b": k_2},
                 titel=T("Zwei Fugen aussen, die übrigen innen"), referenz=REFERENZ_WIDERSTAND,
                 name="Hilfswerte aller Scherfugen, mehrere Bleche")
        return summe


@dataclass(frozen=True)
class Aussentrag(Stifttrag):
    """Zwischen zwei Blechen aussen (:class:`Aussenlagen`): k_β wächst geradlinig bis t_2,2."""

    lagen: Aussenlagen

    @property
    def t_voll(self) -> float:
        """t_2,2: ab hier fliesst der Stift, mm."""
        return DICKE_MITTE * self.grunddicke

    @property
    def duktil(self) -> bool:
        return self.lagen.dicke * 1e3 >= self.t_voll - 1e-6

    @property
    def k_summe(self) -> float:
        return 2.0 * K_MITTE * min(1.0, self.lagen.dicke * 1e3 / self.t_voll)

    def hilfswerte_schreiben(self, p, w, d, f_uk, f_h) -> Wert:
        stelle = REFERENZ_FUGE["mitte"]
        voll = self.dicke_schreiben(p, w, "t_22", "t_{2,2}", DICKE_MITTE,
                                    {"u": f_uk, "h": f_h[0], "d": d},
                                    T("Ab dieser Dicke trägt das Holz voll"), stelle)
        k = w.zahl("k_1", r"k_\beta", self.k_summe / 2.0)
        p.formel(k, r"\sqrt{2} \cdot \min\left(1;\ \frac{@t}{@v}\right)",
                 {"t": w.laenge("t_2", "t_2", self.lagen.dicke), "v": voll},
                 titel=T("Hilfswert je Scherfuge"), referenz=stelle,
                 name="Hilfswert eines Holzes zwischen zwei Blechen")
        summe = w.zahl("k_summe", r"\Sigma k_\beta", self.k_summe)
        p.formel(summe, r"2 \cdot @k", {"k": k}, titel=T("Zwei Scherfugen"),
                 referenz=REFERENZ_WIDERSTAND, name="Hilfswerte aller Scherfugen, ein Blech")
        return summe


def blechanteil(lagen: Any, je_winkel: Sequence[Stifttrag]) -> float:
    """
    Wie viel der ganzen Kraft das am stärksten belastete Blech bekommt: es
    zählen die Fugen an seinen beiden Seiten, je mit ihrem k_β. Aussen liegt
    eine Fuge A und eine B, innen zwei B; das Grösste aus ``je_winkel``.
    """
    if lagen.bleche <= 2:
        return 1.0 / lagen.bleche
    return max(max(t.k_aussen + t.k_innen, 2.0 * t.k_innen) / t.k_summe for t in je_winkel)


def verschiebungsmodul(d: float, rho_k: float, beiwert: int = 6) -> float:
    """
    K_ser längs der Faser je Stift und Fuge (Tabelle 21), N/mm; ``d`` in mm --
    der ``beiwert`` ist 6 bei Stahl–Holz und 3 bei Holz–Holz.
    """
    return beiwert * math.sqrt(rho_k) * d ** 1.7


class Wandwerte(NamedTuple):
    """Was die Herleitung zu einer :class:`Lochwand` braucht."""

    rho_k: Wert
    a_1: Optional[Wert]
    """Nur, wo mehrere Stifte hintereinander stehen."""

    ort: str
    """Welches Holz -- leer, wo es nur eines gibt."""

    alpha: Wert
    """Der Winkel der Kraft zu seiner Faser."""


def stifttrag_schreiben(p: Protokoll, w: Zwischenwerte, s: Stifttrag, *, d: Wert, f_uk: Wert,
                        werte: Sequence[Wandwerte], eta: Wert) -> Wert:
    """
    Der Widerstand eines Stifts mit seiner Herleitung, mit dem Beiwert
    ``eta`` des Holzes -- ``werte`` je Holz, wie :attr:`Stifttrag.waende`.
    """
    f_h = [_lochleibung_schreiben(p, w, wand, x, f"{i}," if len(werte) > 1 else "", d)
           for i, (wand, x) in enumerate(zip(s.waende, werte), 1)]
    M_u = w.wert("M_u", "M_{u,k}", Groesse(s.M_u, NMM), 0)
    p.formel(M_u, r"0.3 \cdot @f \cdot \left(@d\right)^{2.6}", {"f": f_uk, "d": d},
             empirisch={"f": N_PRO_MM2, "d": MM}, titel=T("Fliessmoment des Stifts"),
             referenz=REFERENZ_FLIESSMOMENT, name="Fliessmoment eines Stabdübels")
    summe = s.hilfswerte_schreiben(p, w, d, f_uk, f_h)
    wand, x = kleinstes(zip(s.waende, werte), lambda paar: paar[0].k_red)
    k_red = reihe_schreiben(p, w, s.k_red, wand.n, x, d)
    R = w.kraft("R_d", "R_d", s.R * eta.groesse.si, stellen=2)
    p.formel(R, r"0.73 \cdot @e \cdot @r \cdot @k \cdot \sqrt{@M \cdot @f \cdot @d}",
             {"e": eta, "r": k_red, "k": summe, "M": M_u, "f": f_h[0], "d": d},
             titel=T("Widerstand eines Stifts, alle Fugen zusammen"),
             referenz=REFERENZ_WIDERSTAND, name="Widerstand eines Stabdübels im Holz")
    return R


def reihe_schreiben(p: Protokoll, w: Zwischenwerte, wert: float, n: int, x: Wandwerte, d: Wert) -> Wert:
    """k_red von ``n`` Stiften hintereinander (6.1.4.2), mit seiner Herleitung: er gilt auch für Nägel."""
    k_red = w.zahl("k_red", "k_{red}", wert)
    if n == 1:
        p.wert(k_red, titel=T("Nur ein Stift in Faserrichtung"), referenz=REFERENZ_EINS)
    else:
        p.formel(k_red, r"\min\left(1;\ @n^{-0.1} \cdot \sqrt[4]{\frac{@a1}{10 \cdot @d}} \cdot "
                        r"\frac{90^{\circ} - @a}{90^{\circ}} + \frac{@a}{90^{\circ}}\right)",
                 {"n": w.zahl("n_0", "n", n, stellen=0), "a1": x.a_1, "d": d, "a": x.alpha},
                 titel=T("Mehrere hintereinander tragen je weniger"), referenz=REFERENZ_REIHE,
                 name="Beiwert mehrerer Stabdübel hintereinander")
    return k_red


def _lochleibung_schreiben(p: Protokoll, w: Zwischenwerte, s: Lochwand, x: Wandwerte, welches: str,
                           d: Wert) -> Wert:
    """f_h,α,k eines Holzes; ``welches`` ist im Index seine Nummer, etwa «1,»."""
    if x.ort:
        p.text(satzanfang(x.ort))
    f_0 = w.spannung(f"f_h_0{welches}", f"f_{{h,{welches}0,k}}", s.f_h_0 * 1e6, stellen=2)
    p.formel(f_0, r"0.082 \cdot \left(1 - 0.01 \cdot @d\right) \cdot @r", {"d": d, "r": x.rho_k},
             empirisch={"d": MM, "r": KG_PRO_M3},
             titel=T("Lochleibungsfestigkeit längs der Faser, vorgebohrt"), referenz=TABELLE_18,
             name="Lochleibungsfestigkeit längs der Faser")
    if s.alpha == 0.0:
        return f_0
    f_90 = w.spannung(f"f_h_90{welches}", f"f_{{h,{welches}90,k}}", s.f_h_90 * 1e6, stellen=2)
    p.formel(f_90, rf"\frac{{@f}}{{{s.quer:.2f} + 0.015 \cdot @d}}", {"f": f_0, "d": d},
             empirisch={"f": N_PRO_MM2, "d": MM}, titel=T("Quer zur Faser"), referenz=TABELLE_18,
             name=("Lochleibungsfestigkeit quer zur Faser, Laubholz" if s.laubholz
                   else "Lochleibungsfestigkeit quer zur Faser"))
    f_h = w.spannung(f"f_h{welches}", rf"f_{{h,{welches}\alpha,k}}", s.f_h * 1e6, stellen=2)
    p.formel(f_h, r"@l + \left(@q - @l\right) \cdot \frac{@a}{90^{\circ}}",
             {"l": f_0, "q": f_90, "a": x.alpha},
             titel=T("Schräg zur Faser, geradlinig dazwischen"), referenz=TABELLE_18,
             name="Lochleibungsfestigkeit schräg zur Faser")
    return f_h
