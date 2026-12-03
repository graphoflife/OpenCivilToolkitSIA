"""
opencivil/durchstanzen/pruefung.py -- was der Durchstanznachweis rechnet, ohne Herleitung.

VERANTWORTUNG:
Die Rechnung an einem Nachweisschnitt (:class:`Schnittlast`,
:class:`Schnittpruefung`) und mit einer
Durchstanzbewehrung (:class:`Leistenpruefung`), je einmal. Die Suche nach
der Bewehrung und dem Stahlpilz fragt ihre Ergebnisse
(:mod:`.mit_bewehrung`), die Herleitung schreibt dieselben Zahlen
(:mod:`.herleitung`). Bis 2026-11-09 stand jede Bedingung zweimal, stumm für
die Suche und laut für die Herleitung, und der Schnitt um die Stütze, um die
Leisten und um den Pilz hatte je sein eigenes Werkzeug.

DIE REGEL FÜR k_e (:class:`KeRegel`):
Näherung (4.3.6.2.5) oder (57) wird an der Stelle einmal gewählt, und jede
Schnittprüfung fragt die Regel nach ihrem k_e; die Herleitung schreibt, was
sie gibt. Bis 2026-11-19 stand die Wahl viermal, und die Eingänge von (57)
stellten Suche und Herleitung je selbst zusammen.

DIE GLEICHUNGEN (SIA 262:2025)::

    u        = k_e · u_red                                  4.3.6.2.3
    k_e      = 1 / (1 + e_u / b)                            (57)
    V_d,red  = V_d − q_d · A                                4.3.6.2.6
    V_Rd,c   = k_r · τ_cd · d_v · u                         (58)
    V_Rd,max = η · min[k_sys · k_r; 3.5] · τ_cd · d_v · u   (70), 4.3.6.5.9
    V_Rd,s   = η · ΣA_sw · k_e · σ_sd ≥ V_d − V_Rd,c        (66), (68)
    σ_sd     = E_s·ψ/6 · (1 + f_ctm/f_yd · d/⌀_sw) ≤ f_yd   (69)
    ΣA_sw · k_e · f_yd ≥ V_d / 2                            (67)

Im äusseren Schnitt (4.3.6.5.10) gilt (58) mit d_v,out = d − c_v; geht er
durch Plattenbereiche, je Stelle mit ihrem d (:func:`widerstand_der_stellen`,
nach Vorgabe, nicht nachgeschlagen). Die Anker stehen
senkrecht, sin β = 1. η ist 1, solange die Köpfe auf der Druckseite
höchstens d_v/6 tief liegen, sonst 0.7 (5.5.3.11). k_e nach (57) gilt je
Schnitt, mit dessen Fläche und Schwerpunkt; die Näherung nach 4.3.6.2.5
gilt für die gestützte Fläche und damit für jeden ihrer Schnitte. f_yd und
E_s in (67) und (69) sind die des Stahls der Anker (4.3.6.5.4).

TABELLE 21 (5.5.3.8, 5.5.3.12):
Die Grenzen für den Durchmesser und den Abstand s_1 der Reihen hält die
Prüfung nicht fest: die Abstände des Produkts weichen bei einigen d davon
ab, und ob das Gutachten das nach 4.3.6.5.6 deckt, ist offen (TODO). Die
Herleitung sagt, wo es so ist.

EINHEITEN:
SI-Basis; Kräfte in N.
"""

from __future__ import annotations

import math
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional, Sequence, Tuple

from opencivil.durchstanzen import produkte
from opencivil.durchstanzen.bereiche import Anteil
from opencivil.durchstanzen.bewehrung import Vorschlag
from opencivil.durchstanzen.produkte import Stahlpilz
from opencivil.durchstanzen.schnitt import Auswertung, Nachweisschnitt, Punkt


#: Obere Grenze von k_r (SIA 262:2025, Gleichung (59)).
K_R_GRENZE = 2.0

#: Höchstens so tief liegen die Köpfe der Durchstanzbewehrung auf der
#: Druckseite, in Teilen von d_v; tiefer tragen (68) und (70) 30 % weniger
#: (SIA 262:2025, 5.5.3.11).
C_V_GRENZE = 1.0 / 6.0
C_V_MINDERUNG = 0.7

#: SIA 262:2025, Tabelle 21: bis zu dieser statischen Höhe d in mm höchstens
#: dieser Durchmesser in mm und der Abstand s_1 = Faktor · d + Zuschlag; unter
#: 140 mm keine Durchstanzbewehrung.
TABELLE_21: Tuple[Tuple[float, float, float, float], ...] = (
    (160.0, 12.0, 0.6, 0.0), (180.0, 14.0, 0.66, 0.0), (220.0, 16.0, 0.75, 0.0),
    (260.0, 18.0, 0.75, 0.0), (340.0, 20.0, 0.75, 0.0), (600.0, 26.0, 1.0 / 6.0, 200.0),
    (math.inf, 30.0, 1.0 / 6.0, 200.0),
)
TABELLE_21_AB = 140.0


@dataclass(frozen=True)
class Grenzen:
    """Was Tabelle 21 bei einer statischen Höhe zulässt -- in m."""

    durchmesser: float
    s_1: float


def tabelle_21(d: float) -> Optional[Grenzen]:
    """Die Grenzen nach Tabelle 21 bei dieser statischen Höhe -- ``None`` unter 140 mm."""
    mm = d * 1e3
    if mm < TABELLE_21_AB:
        return None
    _, phi, faktor, zuschlag = next(z for z in TABELLE_21 if mm <= z[0] + 1e-6)
    return Grenzen(phi * 1e-3, (faktor * mm + zuschlag) * 1e-3)


def minderung(c_v: float, d_v: float) -> float:
    """η auf (68) und (70): 1, solange c_v ≤ d_v/6, sonst 0.7 (5.5.3.11)."""
    return 1.0 if c_v <= C_V_GRENZE * d_v + 1e-12 else C_V_MINDERUNG


def beiwert_k_r(psi: float, d: float, k_g: float) -> float:
    """Gleichung (59): ``d`` in m, die Gleichung rechnet es in mm."""
    return min(K_R_GRENZE, 1.0 / (0.45 + 0.18 * psi * d * 1e3 * k_g))


def kreisdurchmesser(flaeche: float) -> float:
    """b in (57): der Durchmesser des Kreises mit der Fläche im Nachweisschnitt (4.3.6.2.4)."""
    return math.sqrt(4.0 * flaeche / math.pi)


def beiwert_k_e(e_u: float, b: float) -> float:
    """Gleichung (57)."""
    return 1.0 / (1.0 + e_u / b)


def exzentrizitaet(resultierende: Punkt, a: Auswertung) -> Tuple[float, float]:
    """
    e_u (4.3.6.2.4): vom Schwerpunkt der zählenden Teile eines Schnitts zur
    Resultierenden der Auflagerkraft -- je Komponente, in m.
    """
    return (resultierende[0] - a.schwerpunkt[0], resultierende[1] - a.schwerpunkt[1])


class KeRegel(ABC):
    """
    Wie k_e an den Schnitten einer Stelle bestimmt wird: einmal gewählt
    (:meth:`.nachweis.Durchstanzen.pruefe`), gefragt von jeder
    :class:`Schnittpruefung` -- um die Stütze, um die Anker und um den Pilz.
    """

    @property
    @abstractmethod
    def hoechstens(self) -> float:
        """Das grösste k_e, das die Regel an einem Schnitt gibt -- für die rasche Auslese der Pilze."""

    @abstractmethod
    def k_e(self, a: Auswertung) -> float:
        """k_e am Schnitt ``a``."""


@dataclass(frozen=True)
class KeNaeherung(KeRegel):
    """
    Die Näherung nach 4.3.6.2.5: ein Wert der gestützten Fläche, bestimmt am
    Schnitt um sie (:meth:`.flaeche.GestuetzteFlaeche.k_e_naeherung`), und
    darum derselbe an jedem ihrer Schnitte.
    """

    wert: float
    titel: str
    """Wie die Herleitung die Näherung nennt."""

    @property
    def hoechstens(self) -> float:
        return self.wert

    def k_e(self, a: Auswertung) -> float:
        return self.wert


@dataclass(frozen=True)
class KeExzentrizitaet(KeRegel):
    """(57) an jedem Schnitt, mit dessen Fläche und dem Schwerpunkt seiner zählenden Teile."""

    resultierende: Punkt
    """Wo die Auflagerkraft angreift: in der Stützenachse, verschoben um e_x, e_y."""

    @property
    def hoechstens(self) -> float:
        """Bei e_u = 0."""
        return 1.0

    def e_u(self, a: Auswertung) -> Tuple[float, float]:
        return exzentrizitaet(self.resultierende, a)

    def k_e(self, a: Auswertung) -> float:
        return beiwert_k_e(math.hypot(*self.e_u(a)), kreisdurchmesser(a.flaeche))


def widerstand(k_r: float, tau_cd: float, d_v: float, u: float) -> float:
    """Gleichung (58)."""
    return k_r * tau_cd * d_v * u


def widerstand_der_stellen(anteile: Sequence[Anteil], *, psi: float, k_g: float, tau_cd: float,
                           k_e: float, c_v: float = 0.0) -> float:
    """
    (58) über einen Schnitt durch verschiedene Dicken: je Stelle k_r (59)
    mit ihrem d und d_v = d − ``c_v`` -- am Schnitt durch verschiedene Dicken
    d_v = d (:mod:`.weg`), im äusseren Schnitt der Leisten d_v,out
    (Figur 26). k_e gilt für den ganzen Schnitt.
    """
    return sum((widerstand(beiwert_k_r(psi, a.d, k_g), tau_cd, a.d - c_v, k_e * a.u_red)
                for a in anteile), 0.0)


def druckdiagonale(k_sys: float, k_r: float, tau_cd: float, d_v: float, u: float) -> float:
    """Gleichung (70), mit dem Faktor des Produkts anstelle der 2 (4.3.6.5.9)."""
    return min(k_sys * k_r, produkte.GRENZE) * tau_cd * d_v * u


def spannung(E_s: float, psi: float, f_ctm: float, f_yd: float, d: float, phi: float) -> float:
    """σ_sd nach Gleichung (69)."""
    return min(E_s * psi / 6.0 * (1.0 + f_ctm / f_yd * d / phi), f_yd)


@dataclass(frozen=True)
class Schnittlast:
    """
    Ein Nachweisschnitt und die Querkraft, die ihn kreuzt: was von ihm zählt,
    k_e, der wirksame Umfang und die Fläche darin -- alles, was nicht von d_v
    abhängt. Den Widerstand rechnet :class:`Schnittpruefung` mit dem d_v des
    Schnitts; ein Schnitt durch verschiedene Dicken je Stelle mit ihrem
    (:mod:`.weg`).
    """

    schnitt: Nachweisschnitt
    regel: KeRegel
    V_d: float
    """Die Auflagerkraft."""

    q_d: float
    """Die Flächenlast, die innerhalb des Schnitts abgezogen wird."""

    @property
    def auswertung(self) -> Auswertung:
        return self.schnitt.massgebend

    @property
    def k_e(self) -> float:
        """k_e an diesem Schnitt, nach der Regel der Stelle."""
        return self.regel.k_e(self.auswertung)

    @property
    def u_red(self) -> float:
        """Was vom Schnitt zählt (Figur 23)."""
        return self.schnitt.u

    @property
    def u(self) -> float:
        """Der wirksame Umfang."""
        return self.k_e * self.u_red

    @property
    def flaeche(self) -> float:
        """Die Fläche innerhalb des Schnitts, ohne Aussparungen."""
        return self.auswertung.flaeche_ohne_aussparungen

    @property
    def abzug(self) -> float:
        """Die Flächenlast innerhalb des Schnitts -- ΔV (4.3.6.2.6)."""
        return self.q_d * self.flaeche

    @property
    def V_d_red(self) -> float:
        """Die Querkraft, die den Schnitt kreuzt."""
        return self.V_d - self.abzug


@dataclass(frozen=True)
class Schnittpruefung(Schnittlast):
    """
    Ein Nachweisschnitt mit einem d_v und den Widerständen an ihm -- derselbe
    um die Stütze, an den Stufen der Plattenbereiche (:mod:`.stufen`), um die
    äussersten Anker (Figur 26, mit d_v,out) und um einen Stahlpilz
    (4.3.6.6.2, mit seinem d_v).
    """

    d_v: float

    def V_Rd_c(self, k_r: float, tau_cd: float) -> float:
        return widerstand(k_r, tau_cd, self.d_v, self.u)

    def V_Rd_max(self, k_sys: float, k_r: float, tau_cd: float) -> float:
        return druckdiagonale(k_sys, k_r, tau_cd, self.d_v, self.u)


@dataclass(frozen=True)
class Leistenpruefung:
    """
    Eine Durchstanzbewehrung an ihrem Ort und die Nachweise mit ihr
    (4.3.6.5.1): ``innen`` ist der Schnitt um die gestützte Fläche -- Stütze,
    Pilz oder Stufe --, ``aussen`` der um die äussersten Anker, mit d_v,out,
    wo die Leisten stehen: in diesem Abstand liegt er um sie.
    """

    vorschlag: Vorschlag
    innen: Schnittpruefung
    aussen: Schnittpruefung
    anteile: Tuple[Anteil, ...]
    """Was vom äusseren Schnitt je Stelle zählt, mit ihrem d -- ohne Plattenbereiche eine."""

    k_r: float
    psi: float
    k_g: float
    tau_cd: float
    c_v: float
    """Wie tief die Anker auf der Druckseite verankert sind: aussen gilt d_v,out = d − c_v."""

    sigma_sd: float
    f_yd: float
    """Die Fliessgrenze der Anker (4.3.6.5.4)."""

    k_sys: float
    eta: float
    """η auf (68) und (70) -- siehe :func:`minderung`."""

    @property
    def A_sw(self) -> float:
        return self.vorschlag.A_sw

    @property
    def V_Rd_c(self) -> float:
        return self.innen.V_Rd_c(self.k_r, self.tau_cd)

    @property
    def V_d_s(self) -> float:
        """Worauf die Bewehrung bemessen wird (66)."""
        return self.innen.V_d_red - self.V_Rd_c

    @property
    def V_Rd_s(self) -> float:
        """Was sie trägt (68)."""
        return self.eta * self.A_sw * self.innen.k_e * self.sigma_sd

    @property
    def V_halb(self) -> float:
        return self.innen.V_d_red / 2.0

    @property
    def V_Rd_v(self) -> float:
        """Die Bewehrung an der Fliessgrenze (67)."""
        return self.A_sw * self.innen.k_e * self.f_yd

    @property
    def V_Rd_max(self) -> float:
        return self.eta * self.innen.V_Rd_max(self.k_sys, self.k_r, self.tau_cd)

    @property
    def V_Rd_c_aussen(self) -> float:
        """(58) im äusseren Schnitt, je Stelle mit k_r und d_v,out = d − c_v ihres d (4.3.6.5.10)."""
        return widerstand_der_stellen(self.anteile, psi=self.psi, k_g=self.k_g,
                                      tau_cd=self.tau_cd, k_e=self.aussen.k_e, c_v=self.c_v)

    @property
    def traegt(self) -> bool:
        """(66) und (67): die Bewehrung trägt, was der Beton nicht trägt, und fliessend die Hälfte."""
        return self.V_Rd_s >= self.V_d_s and self.V_Rd_v >= self.V_halb

    @property
    def aussen_reicht(self) -> bool:
        return self.V_Rd_c_aussen >= self.aussen.V_d_red

    @property
    def diagonale_haelt(self) -> bool:
        return self.V_Rd_max >= self.innen.V_d_red

    @property
    def reicht(self) -> bool:
        """Was mehr oder längere Leisten erreichen können -- die Druckdiagonale nicht."""
        return self.traegt and self.aussen_reicht


@dataclass(frozen=True)
class Pilzbefund:
    """Ein Stahlpilz, seine gestützte Fläche bis an die Enden der Stege und der Schnitt um sie."""

    pilz: Stahlpilz
    umriss: Tuple[Punkt, ...]
    pruefung: Schnittpruefung
    V_Rd_c: float
    """Der Widerstand um den Pilz, ohne Bewehrung."""

    @property
    def reicht(self) -> bool:
        return self.V_Rd_c >= self.pruefung.V_d_red
