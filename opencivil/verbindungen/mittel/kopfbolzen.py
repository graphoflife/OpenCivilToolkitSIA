"""
opencivil/verbindungen/mittel/kopfbolzen.py -- Kopfbolzen im Beton, auf Zug und auf Schub.

VERANTWORTUNG:
Ein Kopfbolzen (:class:`Bolzen`), zwei Reihen von ihnen (:class:`Bolzenbild`),
wo der Beton aufhört (:class:`Betonrand`), und was sie tragen, je mit ihrer
Herleitung: der Stahl, der Kopf, der Kegel, den sie aus dem Beton reissen, und die
Kante, zu der V sie drückt.

WOHER DIE REGELN KOMMEN:
Der Schub eines Bolzens steht in SIA 264:2014, 6.1.2.1, auf die SIA 263, 6.8.1.4,
verweist. Was der Beton auf Zug und an der Kante hält, regelt keine der Normen des
SIA; es steht in SN EN 1992-4. Diese Norm liegt nicht vor: die Formeln und Zahlen
stammen aus zweiter Hand (Notizbuch, «Unterlagen Verbindungen», «Aus dem Netz»)
und heissen im Werkzeug auch so.

VEREINFACHT, AUF DER SICHEREN SEITE (nach Vorgabe):
- h_ef zählt ab der Unterseite der Platte, nicht ab der Oberfläche des Betons;
- der seitliche Rand gilt auf beiden Seiten;
- an der Kante trägt nur die nächste Reihe, und sie die ganze Kraft;
- wo mehr als zwei Ränder nahe sind, bleibt h_ef, wie es ist;
- der Druck unter der Platte hilft dem Kegel nicht, und Bügel auch nicht.

EINHEITEN:
SI-Basis; die Formeln selbst gelten in N und mm.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import NamedTuple, Optional, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import MM, N_PRO_MM2
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert
from opencivil.verbund.duebel import F_U_HOECHSTENS, REFERENZ_P_RD, Kopfbolzen

#: Woher eine Regel des Betons kommt: die Ziffer, wie die gelesene Quelle sie nennt.
REFERENZ_STAHL = "SN EN 1992-4, 7.2.1.3, aus zweiter Hand"
REFERENZ_KEGEL = "SN EN 1992-4, 7.2.1.4, aus zweiter Hand"
REFERENZ_KOPF = "SN EN 1992-4, 7.2.1.5, aus zweiter Hand"
REFERENZ_SEITLICH = "SN EN 1992-4, 7.2.1.8, aus zweiter Hand"
REFERENZ_RUECKWAERTS = "SN EN 1992-4, 7.2.2.4, aus zweiter Hand"
REFERENZ_KANTE = "SN EN 1992-4, 7.2.2.5, aus zweiter Hand"
REFERENZ_BEIDES = "SN EN 1992-4, 7.2.3, aus zweiter Hand"

#: Ab dieser Tiefe reisst der Kegel nach hinten erst bei der doppelten Kraft aus, m.
TIEF_AB = 0.060

#: So viele h_ef oder d entfernt zählt eine Kante nicht mehr.
WEIT_H_EF, WEIT_D = 10.0, 60.0

#: Wo V längs einer Kante wirkt statt zu ihr hin.
LAENGS_DER_KANTE = 2.0


class Betonzustand(Wahl):
    """Ob der Beton um die Bolzen Risse haben kann."""

    GERISSEN = ("gerissen", beschriftung(T("Gerissen")),
                T("Im Zweifel: der Beton kann dort, wo die Bolzen sitzen, einen Riss haben"))
    UNGERISSEN = ("ungerissen", beschriftung(T("Ungerissen")),
                  T("Nur, wo der Beton in jedem Zustand gedrückt bleibt"))

    @property
    def beiwerte(self) -> Tuple[float, float, float]:
        """k_1 des Kegels, k_2 des Kopfs und k_9 der Kante."""
        return (8.9, 7.5, 1.7) if self is Betonzustand.GERISSEN else (12.7, 10.5, 2.4)


@dataclass(frozen=True)
class Bolzen:
    """Ein Kopfbolzen; Masse in m, Festigkeiten in N/m²."""

    d: float
    h: float
    d_K: float
    k: float
    f_u: float
    f_y: float

    @property
    def h_ef(self) -> float:
        """Bis unter den Kopf."""
        return self.h - self.k

    @property
    def c_cr(self) -> float:
        """So weit neben ihm bricht der Beton aus: ein Rand, der weiter weg ist, schadet nicht."""
        return 1.5 * self.h_ef

    @property
    def A_s(self) -> float:
        return math.pi * self.d ** 2 / 4.0

    @property
    def A_h(self) -> float:
        """Womit der Kopf auf den Beton drückt."""
        return math.pi * (self.d_K ** 2 - self.d ** 2) / 4.0

    @property
    def gamma_Ms(self) -> float:
        return max(1.2 * self.f_u / self.f_y, 1.4)


@dataclass(frozen=True)
class Bolzenbild:
    """Zwei Reihen zu ``n`` Bolzen, ``g`` nebeneinander, ``p`` übereinander."""

    bolzen: Bolzen
    n: int
    g: float
    p: float

    @property
    def anzahl(self) -> int:
        return 2 * self.n


@dataclass(frozen=True)
class Betonrand:
    """Wie weit es von den äussersten Bolzen zum Rand ist, und wie dick der Beton ist."""

    oben: float
    unten: float
    seite: float
    dicke: float

    @property
    def kleinster(self) -> float:
        return min(self.oben, self.unten, self.seite)


class Kegel(NamedTuple):
    """Ein Ausbruch aus dem Beton: seine Fläche und was er trägt, charakteristisch."""

    hoehe: float
    breite: float
    N_0: float
    A_0: float
    rand: float
    """Zum nächsten Rand."""

    e_N: float
    """Wie weit der Zug neben der Mitte der Bolzen sitzt."""

    psi_s: float
    psi_re: float
    psi_ec: float

    @property
    def N_Rk(self) -> float:
        return self.N_0 * self.hoehe * self.breite / self.A_0 * self.psi_s * self.psi_re * self.psi_ec


def kegel(b: Bolzenbild, r: Betonrand, zustand: Betonzustand, f_ck: float, *, reihen: int, nach_unten: bool = True,
          e_N: float = 0.0) -> Kegel:
    """Der Kegel einer Reihe oder beider; ``nach_unten`` sagt, dass die obere zieht."""
    h_ef = b.bolzen.h_ef
    c_cr, s_cr = b.bolzen.c_cr, 3.0 * h_ef
    c_z, c_d = (r.oben, r.unten) if nach_unten else (r.unten, r.oben)
    if reihen == 2:
        hoehe = min(c_z, c_cr) + min(b.p, s_cr) + min(c_d, c_cr)
        rand = r.kleinster
    else:
        hoehe = min(c_z, c_cr) + min(c_d + b.p, c_cr)
        rand = min(c_z, c_d + b.p, r.seite)
    return Kegel(hoehe, 2.0 * min(r.seite, c_cr) + (b.n - 1) * min(b.g, s_cr),
                 zustand.beiwerte[0] * math.sqrt(f_ck / 1e6) * (h_ef * 1e3) ** 1.5, s_cr ** 2,
                 rand, e_N, min(1.0, 0.7 + 0.3 * rand / c_cr), min(1.0, 0.5 + h_ef * 1e3 / 200.0),
                 1.0 / (1.0 + 2.0 * e_N / s_cr))


class Kante(NamedTuple):
    """Ein Ausbruch der Kante, zu der oder längs der V wirkt."""

    c_1: float
    c_2: float
    """Zum näheren Rand quer dazu."""

    dicke: float
    breite: float
    hoehe: float
    alpha: float
    beta: float
    l_f: float
    V_0: float
    psi_s: float
    psi_h: float
    psi_V: float

    @property
    def A_0(self) -> float:
        return 4.5 * self.c_1 ** 2

    @property
    def V_Rk(self) -> float:
        return self.V_0 * self.breite * self.hoehe / self.A_0 * self.psi_s * self.psi_h * self.psi_V


def kante(b: Bolzenbild, r: Betonrand, zustand: Betonzustand, f_ck: float, *, nach_unten: bool,
          laengs: bool = False) -> Optional[Kante]:
    """Die Kante, zu der V hin drückt, oder, ``laengs``, die seitliche -- ``None``, wo sie weit weg ist."""
    d, h_ef = b.bolzen.d, b.bolzen.h_ef
    c_1 = r.seite if laengs else (r.unten if nach_unten else r.oben)
    if c_1 > max(WEIT_H_EF * h_ef, WEIT_D * d):
        return None
    if laengs:
        breite = min(r.oben, 1.5 * c_1) + min(b.p, 3.0 * c_1) + min(r.unten, 1.5 * c_1)
        c_2 = min(r.oben, r.unten)
    else:
        breite, c_2 = 2.0 * min(r.seite, 1.5 * c_1) + (b.n - 1) * min(b.g, 3.0 * c_1), r.seite
    l_f = min(h_ef, 12.0 * d)
    alpha, beta = 0.1 * math.sqrt(l_f / c_1), 0.1 * (d / c_1) ** 0.2
    V_0 = (zustand.beiwerte[2] * (d * 1e3) ** alpha * (l_f * 1e3) ** beta * math.sqrt(f_ck / 1e6)
           * (c_1 * 1e3) ** 1.5)
    return Kante(c_1, c_2, r.dicke, breite, min(1.5 * c_1, r.dicke), alpha, beta, l_f, V_0,
                 min(1.0, 0.7 + 0.3 * c_2 / (1.5 * c_1)), max(1.0, math.sqrt(1.5 * c_1 / r.dicke)),
                 LAENGS_DER_KANTE if laengs else 1.0)


# ===========================================================================
# Die Herleitungen
# ===========================================================================


def stahl_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Bolzen) -> Tuple[Wert, Wert]:
    """Was der Schaft eines Bolzens trägt: auf Zug und auf Schub."""
    A = w.flaeche("A_s", "A_s", b.A_s)
    p.formel(A, r"\frac{\pi \cdot \left(@d\right)^{2}}{4}", {"d": e["d_B"]}, titel=T("Querschnitt eines Bolzens"),
             name="Querschnitt eines Kopfbolzens")
    gamma = w.zahl("gamma_Ms", r"\gamma_{Ms}", b.gamma_Ms, stellen=2)
    p.formel(gamma, r"\max\left[1.2 \cdot \frac{@u}{@y};\ 1.4\right]", {"u": e["f_uB"], "y": e["f_yB"]},
             titel=T("Widerstandsbeiwert des Bolzens auf Zug"), referenz=REFERENZ_STAHL,
             name="Widerstandsbeiwert eines Kopfbolzens auf Zug")
    N = w.kraft("N_Rd_s", "N_{Rd,s}", b.A_s * b.f_u / b.gamma_Ms)
    p.formel(N, r"\frac{@A \cdot @f}{@g}", {"A": A, "f": e["f_uB"], "g": gamma},
             titel=T("Was der Schaft auf Zug trägt"), referenz=REFERENZ_STAHL, name="Zugwiderstand eines Kopfbolzens")
    V = w.kraft("V_Rd_s", "V_{Rd,s}", _nach_sia(b).schaft())
    f_u = w.spannung("f_u_wirksam", "f_{u}", min(b.f_u, F_U_HOECHSTENS * 1e6))
    p.formel(V, r"\frac{0.8 \cdot @f \cdot @A}{1.25}", {"f": f_u, "A": A}, titel=T("Was der Schaft auf Schub trägt"),
             referenz=REFERENZ_P_RD, name="Schubwiderstand eines Kopfbolzens, Schaft")
    return N, V


def _nach_sia(b: Bolzen) -> Kopfbolzen:
    return Kopfbolzen(b.d * 1e3, b.h * 1e3, b.f_u / 1e6)


def stauchung_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Bolzen) -> Wert:
    """Was der Beton vor einem Bolzen auf Schub trägt."""
    f_ck, E_cm = e["f_ck_beton"], e["E_cm_beton"]
    P = w.kraft("P_Rd_c", "P_{Rd,c}", _nach_sia(b).betonstauchung(f_ck.groesse.si / 1e6, E_cm.groesse.si / 1e6))
    p.formel(P, r"\frac{0.29 \cdot \left(@d\right)^{2} \cdot \sqrt{@f \cdot @E}}{1.25}",
             {"d": e["d_B"], "f": f_ck, "E": E_cm}, titel=T("Was der Beton vor einem Bolzen auf Schub trägt"),
             referenz=REFERENZ_P_RD, name="Schubwiderstand eines Kopfbolzens, Beton")
    return P


def kopf_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Bolzen, zustand: Betonzustand) -> Wert:
    """Bei welchem Zug der Kopf den Beton über sich zerdrückt."""
    A = w.flaeche("A_h", "A_h", b.A_h)
    p.formel(A, r"\frac{\pi}{4} \cdot \left(\left(@K\right)^{2} - \left(@d\right)^{2}\right)",
             {"K": e["d_K"], "d": e["d_B"]}, titel=T("Womit der Kopf auf den Beton drückt"),
             referenz=REFERENZ_KOPF, name="Druckfläche unter dem Kopf eines Bolzens")
    k_2 = w.zahl("k_2", "k_2", zustand.beiwerte[1], stellen=1)
    N = w.kraft("N_Rd_p", "N_{Rd,p}", k_2.groesse.si * b.A_h * e.g("f_ck_beton").si / e.g("gamma_c_beton").si)
    p.formel(N, r"\frac{@k \cdot @A \cdot @f}{@g}",
             {"k": k_2, "A": A, "f": e["f_ck_beton"], "g": e["gamma_c_beton"]},
             titel=T("Bis der Kopf durch den Beton zieht"), referenz=REFERENZ_KOPF,
             name="Herausziehen eines Kopfbolzens")
    return N


def kegel_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Bolzenbild, k: Kegel, zustand: Betonzustand, *,
                    rueckwaerts: bool = False) -> Wert:
    """Was der Kegel der Bolzen trägt, als Bemessungswert -- auf Zug oder nach hinten, von V."""
    h_ef = w.laenge("h_ef", "h_{ef}", b.bolzen.h_ef)
    p.formel(h_ef, r"@h - @k", {"h": e["h_D"], "k": e["k_K"]}, titel=T("Tiefe der Bolzen, bis unter den Kopf"),
             referenz="nach Vorgabe", name="Wirksame Tiefe eines Kopfbolzens")
    N_0 = w.kraft("N_0", "N^{0}_{Rk,c}", k.N_0)
    p.formel(N_0, r"@k \cdot \sqrt{@f} \cdot \left(@h\right)^{1.5}",
             {"k": w.zahl("k_1", "k_1", zustand.beiwerte[0], stellen=1), "f": e["f_ck_beton"], "h": h_ef},
             empirisch={"f": N_PRO_MM2, "h": MM}, titel=T("Der Kegel eines Bolzens allein, in N und mm"), referenz=REFERENZ_KEGEL,
             name="Betonausbruch eines Kopfbolzens")
    A_0 = w.flaeche("A_0", "A^{0}_{c,N}", k.A_0)
    p.formel(A_0, r"\left(3 \cdot @h\right)^{2}", {"h": h_ef}, titel=T("Seine Fläche an der Oberfläche"),
             referenz=REFERENZ_KEGEL, name="Fläche des Kegels eines Kopfbolzens")
    A = w.flaeche("A_cN", "A_{c,N}", k.hoehe * k.breite)
    p.formel(A, r"@h \cdot @b", {"h": w.laenge("h_A", "h_A", k.hoehe, stellen=0),
                                "b": w.laenge("b_A", "b_A", k.breite, stellen=0)},
             titel=T("Die Fläche aller zusammen, bis zu den Rändern des Betons"), referenz=REFERENZ_KEGEL,
             name="Fläche der Kegel mehrerer Kopfbolzen")
    psi_s = w.zahl("psi_s", r"\psi_s", k.psi_s, stellen=2)
    p.formel(psi_s, r"\min\left[0.7 + 0.3 \cdot \frac{@c}{1.5 \cdot @h};\ 1\right]",
             {"c": w.laenge("c_min", "c", k.rand, stellen=0), "h": h_ef}, titel=T("Beiwert für einen nahen Rand"),
             referenz=REFERENZ_KEGEL, name="Beiwert ψ_s des Betonausbruchs")
    psi_re = w.zahl("psi_re", r"\psi_{re}", k.psi_re, stellen=2)
    p.formel(psi_re, r"\min\left[0.5 + \frac{@h}{200\,\mathrm{mm}};\ 1\right]", {"h": h_ef},
             titel=T("Beiwert für kurze Bolzen in dichter Bewehrung"), referenz=REFERENZ_KEGEL,
             name="Beiwert ψ_re des Betonausbruchs")
    zahlen = {"N": N_0, "A": A, "B": A_0, "s": psi_s, "r": psi_re, "g": e["gamma_c_beton"]}
    vorlage = r"@N \cdot \frac{@A}{@B} \cdot @s \cdot @r"
    if k.psi_ec < 1.0:
        zahlen["e"] = w.zahl("psi_ec", r"\psi_{ec}", k.psi_ec, stellen=2)
        p.formel(zahlen["e"], r"\frac{1}{1 + \frac{2 \cdot @e}{3 \cdot @h}}",
                 {"e": w.laenge("e_N", "e_N", k.e_N), "h": h_ef},
                 titel=T("Beiwert, weil eine Reihe mehr zieht als die andere"), referenz=REFERENZ_KEGEL,
                 name="Beiwert ψ_ec des Betonausbruchs")
        vorlage += r" \cdot @e"
    if not rueckwaerts:
        N = w.kraft("N_Rd_c", "N_{Rd,c}", k.N_Rk / e.g("gamma_c_beton").si)
        p.formel(N, rf"\frac{{1}}{{@g}} \cdot {vorlage}", zahlen, titel=T("Bis der Beton mit den Bolzen ausbricht"),
                 referenz=REFERENZ_KEGEL, name="Betonausbruch mehrerer Kopfbolzen")
        return N
    k_8 = w.zahl("k_8", "k_8", rueckwaerts_beiwert(b), stellen=0)
    V = w.kraft("V_Rd_cp", "V_{Rd,cp}", k_8.groesse.si * k.N_Rk / e.g("gamma_c_beton").si)
    p.formel(V, rf"\frac{{@k}}{{@g}} \cdot {vorlage}", {**zahlen, "k": k_8},
             titel=T("Bis die Bolzen den Beton nach hinten ausbrechen"), referenz=REFERENZ_RUECKWAERTS,
             name="Rückwärtiger Betonausbruch von Kopfbolzen")
    return V


def rueckwaerts_beiwert(b: Bolzenbild) -> float:
    """k_8: tiefe Bolzen brechen den Beton nach hinten erst bei der doppelten Kraft aus."""
    return 2.0 if b.bolzen.h_ef >= TIEF_AB else 1.0


def kante_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, k: Kante, zustand: Betonzustand) -> Wert:
    """Was eine Kante des Betons trägt, als Bemessungswert."""
    c_1, l_f = w.laenge("c_1", "c_1", k.c_1, stellen=0), w.laenge("l_f", "l_f", k.l_f, stellen=0)
    alpha, beta = w.zahl("alpha_V", r"\alpha", k.alpha), w.zahl("beta_V", r"\beta", k.beta)
    p.formel(alpha, r"0.1 \cdot \sqrt{\frac{@l}{@c}}", {"l": l_f, "c": c_1}, titel=T("Hochzahl zum Durchmesser"),
             referenz=REFERENZ_KANTE, name="Hochzahl α des Kantenbruchs")
    p.formel(beta, r"0.1 \cdot \left(\frac{@d}{@c}\right)^{0.2}", {"d": e["d_B"], "c": c_1},
             titel=T("Hochzahl zur Länge"), referenz=REFERENZ_KANTE, name="Hochzahl β des Kantenbruchs")
    V_0 = w.kraft("V_0", "V^{0}_{Rk,c}", k.V_0)
    p.formel(V_0, r"@k \cdot \left(@d\right)^{@a} \cdot \left(@l\right)^{@b} \cdot \sqrt{@f} "
                  r"\cdot \left(@c\right)^{1.5}",
             {"k": w.zahl("k_9", "k_9", zustand.beiwerte[2], stellen=1), "d": e["d_B"], "a": alpha, "l": l_f,
              "b": beta, "f": e["f_ck_beton"], "c": c_1},
             titel=T("Der Ausbruch der Kante vor einem Bolzen allein, in N und mm"), referenz=REFERENZ_KANTE,
             name="Kantenbruch vor einem Kopfbolzen")
    A = w.flaeche("A_cV", "A_{c,V}", k.breite * k.hoehe)
    p.formel(A, r"@b \cdot @h", {"b": w.laenge("b_V", "b_V", k.breite, stellen=0),
                                "h": w.laenge("h_V", "h_V", k.hoehe, stellen=0)},
             titel=T("Seine Fläche in der Kante, bis zu den Rändern des Betons"), referenz=REFERENZ_KANTE,
             name="Fläche des Kantenbruchs mehrerer Kopfbolzen")
    psi_s = w.zahl("psi_sV", r"\psi_{s,V}", k.psi_s, stellen=2)
    psi_h = w.zahl("psi_hV", r"\psi_{h,V}", k.psi_h, stellen=2)
    p.formel(psi_s, r"\min\left[0.7 + 0.3 \cdot \frac{@b}{1.5 \cdot @c};\ 1\right]",
             {"b": w.laenge("c_2", "c_2", k.c_2, stellen=0), "c": c_1},
             titel=T("Beiwert für einen zweiten nahen Rand"), referenz=REFERENZ_KANTE,
             name="Beiwert ψ_s des Kantenbruchs")
    p.formel(psi_h, r"\max\left[\sqrt{\frac{1.5 \cdot @c}{@d}};\ 1\right]", {"c": c_1, "d": e["d_W"]},
             titel=T("Beiwert für dünnen Beton"), referenz=REFERENZ_KANTE, name="Beiwert ψ_h des Kantenbruchs")
    psi_V = w.zahl("psi_aV", r"\psi_{\alpha,V}", k.psi_V, stellen=2)
    p.wert(psi_V, titel=T("Beiwert für die Richtung von V zur Kante"), referenz=REFERENZ_KANTE)
    V = w.kraft("V_Rd_c", "V_{Rd,c}", k.V_Rk / e.g("gamma_c_beton").si)
    p.formel(V, r"\frac{@V}{@g} \cdot \frac{@A}{4.5 \cdot \left(@c\right)^{2}} \cdot @s \cdot @h \cdot @r",
             {"V": V_0, "g": e["gamma_c_beton"], "A": A, "c": c_1, "s": psi_s, "h": psi_h, "r": psi_V},
             titel=T("Bis die Kante des Betons ausbricht"), referenz=REFERENZ_KANTE,
             name="Kantenbruch vor mehreren Kopfbolzen")
    return V
