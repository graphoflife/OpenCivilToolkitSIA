"""
opencivil/verbindungen/mittel/schraube.py -- Schrauben im Stahlbau: Tabellen und Widerstände.

VERANTWORTUNG:
Grösse, Festigkeitsklasse und Lage der Scherfuge einer Schraube, mit den
Zahlen der Tabellen, und was sie nach SIA 263:2013, Tabelle 16 trägt:
Abscheren (73) bis (75) mit der Abminderung langer Anschlüsse (6.2.2.2)
und Lochleibung (76). Jeder Widerstand schreibt seine Herleitung.

DIE ZAHLEN:
f_yb und f_ub aus SIA 263:2013, Tabelle 2; Loch, Regel- und Mindestabstände
aus Tabelle 17. Den Spannungsquerschnitt A_s beschreibt die Norm nur mit
Flanken- und Kerndurchmesser; die Zahlen sind die des Regelgewindes nach
ISO 898-1. Zur Wahl stehen die Klassen 4.6, 8.8 und 10.9 und M12 bis M30
(Benutzer, 2026-12-22).

LOCHLEIBUNG BEI SCHRÄGER KRAFT:
(76) kennt eine Kraftrichtung. Eine schräge Kraft wird in die zwei
Richtungen des Schraubenbilds zerlegt, je mit ihrem eigenen Rand- und
Lochabstand, und beide zusammen quadratisch verglichen (nach Vorgabe, nicht
nachgeschlagen).

EINHEITEN:
SI-Basis; die Tabellen in mm, mm² und N/mm².
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, NamedTuple, Optional

from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert

TABELLE_2 = "SIA 263:2013, 3.4.2, Tabelle 2"
TABELLE_17 = "SIA 263:2013, 6.2.6.2, Tabelle 17"
REFERENZ_LANG = "SIA 263:2013, 6.2.2.2, Figur 25"
REFERENZ_LOCHLEIBUNG = "SIA 263:2013, Tabelle 16, (76)"
REFERENZ_ZUG = "SIA 263:2013, Tabelle 16, (77)"
REFERENZ_ZUG_UND_SCHUB = "SIA 263:2013, 6.2.2.6, (78)"

#: Ab dem Wievielfachen des Durchmessers ein Anschluss als lang gilt (6.2.2.2).
LANG_AB = 15.0

REFERENZ_KLEMMDICKE = "SIA 263:2013, 6.2.6.3"

#: So viele Durchmesser dick darf sein, was eine nicht vorgespannte Schraube klemmt.
KLEMMDICKE_BIS = 5.0


class Abstaende(NamedTuple):
    """Loch- und Randabstände in mm: p in und quer zur Kraft, e_1 in ihrer Richtung, e_2 quer dazu."""

    p: float
    e_1: float
    e_2: float


class Schraubengroesse(Wahl):
    """Das Gewinde einer Schraube, mit den Zahlen der Tabellen."""

    M12 = "M12"
    M16 = "M16"
    M20 = "M20"
    M24 = "M24"
    M27 = "M27"
    M30 = "M30"

    @property
    def d(self) -> float:
        """Der Schaftdurchmesser in mm."""
        return float(self.value[1:])

    @property
    def d_0(self) -> float:
        """Der Lochdurchmesser in mm (Tabelle 17)."""
        return _TAFEL[self][0]

    @property
    def A_s(self) -> float:
        """Der Spannungsquerschnitt in mm² -- siehe Dateikopf."""
        return _TAFEL[self][1]

    @property
    def regel(self) -> Abstaende:
        """Die Regelabstände (Tabelle 17)."""
        return _TAFEL[self][2]

    @property
    def mindest(self) -> Abstaende:
        """Die Mindestabstände (Tabelle 17)."""
        return _TAFEL[self][3]


#: Je Grösse Loch, A_s, Regel- und Mindestabstände.
_TAFEL = {
    Schraubengroesse.M12: (14.0, 84.3, Abstaende(40, 25, 20), Abstaende(35, 20, 15)),
    Schraubengroesse.M16: (18.0, 157.0, Abstaende(50, 35, 25), Abstaende(40, 25, 20)),
    Schraubengroesse.M20: (22.0, 245.0, Abstaende(60, 40, 30), Abstaende(45, 30, 25)),
    Schraubengroesse.M24: (26.0, 353.0, Abstaende(70, 50, 40), Abstaende(55, 35, 30)),
    Schraubengroesse.M27: (30.0, 459.0, Abstaende(80, 55, 45), Abstaende(65, 40, 35)),
    Schraubengroesse.M30: (33.0, 561.0, Abstaende(90, 60, 50), Abstaende(70, 45, 40)),
}


class Festigkeitsklasse(Wahl):
    """Die Festigkeitsklasse einer Schraube (Tabelle 2)."""

    K4_6 = "4.6"
    K8_8 = "8.8"
    K10_9 = "10.9"

    @property
    def f_yb(self) -> float:
        """Die Streckgrenze in N/mm²."""
        return {"4.6": 240.0, "8.8": 640.0, "10.9": 900.0}[self.value]

    @property
    def f_ub(self) -> float:
        """Die Zugfestigkeit in N/mm²."""
        return {"4.6": 400.0, "8.8": 800.0, "10.9": 1000.0}[self.value]


class Scherfuge(Wahl):
    """Was von der Schraube in der Scherfuge liegt."""

    GEWINDE = ("gewinde", beschriftung(T("Gewinde")),
               T("Das Gewinde reicht bis in die Fuge: der Spannungsquerschnitt trägt"))
    SCHAFT = ("schaft", beschriftung(T("Schaft")),
              T("In der Fuge liegt der glatte Schaft: der volle Querschnitt trägt"))


@dataclass(frozen=True)
class Schraube:
    """Eine Schraube, wie sie gewählt ist."""

    groesse: Schraubengroesse
    klasse: Festigkeitsklasse
    fuge: Scherfuge = Scherfuge.GEWINDE

    @property
    def name(self) -> str:
        return f"{self.groesse.value} {self.klasse.value}"

    @property
    def d(self) -> float:
        return self.groesse.d * 1e-3

    @property
    def d_0(self) -> float:
        return self.groesse.d_0 * 1e-3

    @property
    def flaeche(self) -> float:
        """Der Querschnitt in der Scherfuge, m²."""
        if self.fuge is Scherfuge.GEWINDE:
            return self.groesse.A_s * 1e-6
        return math.pi * self.d ** 2 / 4.0

    @property
    def faktor(self) -> float:
        """Der Anteil von f_ub auf Abscheren: 0.6, mit dem Gewinde einer 10.9 in der Fuge 0.5."""
        sproede = self.klasse is Festigkeitsklasse.K10_9 and self.fuge is Scherfuge.GEWINDE
        return 0.5 if sproede else 0.6

    @property
    def referenz(self) -> str:
        """Die Gleichung der Tabelle 16, die gilt."""
        if self.fuge is Scherfuge.SCHAFT:
            return "SIA 263:2013, Tabelle 16, (75)"
        if self.klasse is Festigkeitsklasse.K10_9:
            return "SIA 263:2013, Tabelle 16, (74)"
        return "SIA 263:2013, Tabelle 16, (73)"


def klemmhinweis(s: Schraube, dicke: float) -> List[str]:
    """Ob eine Schraube mehr klemmt, als eine nicht vorgespannte soll -- dann ein Satz."""
    if dicke <= KLEMMDICKE_BIS * s.d + 1e-9:
        return []
    return [T("Die Schrauben klemmen {dicke:.0f} mm, mehr als fünfmal ihren Durchmesser: dann "
              "braucht es vorgespannte hochfeste ({stelle}).", dicke=dicke * 1e3,
              stelle=normstelle(REFERENZ_KLEMMDICKE))]


def beta_lang(L_j: float, d: float) -> float:
    """Die Abminderung eines Anschlusses der Länge ``L_j`` (6.2.2.2) -- 1.0, solange er nicht lang ist."""
    return min(1.0, max(0.75, 1.0 - (L_j - LANG_AB * d) / (200.0 * d)))


def abscheren_schreiben(p: Protokoll, w: Zwischenwerte, s: Schraube, gamma_M2: Wert,
                        L_j: float) -> Wert:
    """Der Scherwiderstand je Fuge, mit der Abminderung eines langen Anschlusses."""
    gewinde = s.fuge is Scherfuge.GEWINDE
    f_ub = w.spannung("f_ub", "f_{ub}", s.klasse.f_ub * 1e6)
    p.wert(f_ub, titel=T("Zugfestigkeit der Schraube, Klasse {klasse}", klasse=s.klasse.value),
           referenz=TABELLE_2)
    if gewinde:
        A = w.flaeche("A_s", "A_s", s.flaeche, stellen=1)
        p.wert(A, titel=T("Spannungsquerschnitt {groesse}", groesse=s.groesse.value),
               referenz="ISO 898-1")
    else:
        d = w.laenge("d", "d", s.d, stellen=0)
        A = w.flaeche("A", "A", s.flaeche)
        p.formel(A, r"\frac{\pi \cdot \left(@d\right)^{2}}{4}", {"d": d},
                 titel=T("Querschnitt des Schafts"), name="Querschnitt des Schafts")
    F_v = w.kraft("F_v_Rd", "F_{v,Rd}", s.faktor * s.flaeche * s.klasse.f_ub * 1e6
                  / gamma_M2.groesse.si)
    vorlage = (r"0.5 \cdot \frac{@f \cdot @A}{@g}" if s.faktor == 0.5
               else r"0.6 \cdot \frac{@f \cdot @A}{@g}")
    p.formel(F_v, vorlage, {"f": f_ub, "A": A, "g": gamma_M2}, referenz=s.referenz,
             titel=T("Scherwiderstand einer Schraube, je Fuge"),
             name=("Scherwiderstand einer Schraube 10.9" if s.faktor == 0.5
                   else "Scherwiderstand einer Schraube"))
    beta = beta_lang(L_j, s.d)
    if beta >= 1.0:
        return F_v
    d = w.laenge("d", "d", s.d, stellen=0)
    laenge = w.laenge("L_j", "L_j", L_j, stellen=0)
    b = w.zahl("beta_Lf", r"\beta_{Lf}", beta)
    p.formel(b, r"1 - \frac{@L - 15 \cdot @d}{200 \cdot @d}", {"L": laenge, "d": d},
             titel=T("Der Anschluss ist länger als 15 · d"), referenz=REFERENZ_LANG,
             name="Abminderung eines langen Schraubenanschlusses")
    F_red = w.kraft("F_v_Rd_red", "F_{v,Rd,red}", beta * F_v.groesse.si)
    p.formel(F_red, r"@b \cdot @F", {"b": b, "F": F_v}, referenz=REFERENZ_LANG,
             titel=T("Scherwiderstand, abgemindert"), name="Scherwiderstand, abgemindert")
    return F_red


def zug(s: Schraube, gamma_M2: float) -> float:
    """Der Zugwiderstand einer Schraube (77), N -- immer im Gewinde."""
    return 0.9 * s.klasse.f_ub * s.groesse.A_s / gamma_M2


def zug_schreiben(p: Protokoll, w: Zwischenwerte, s: Schraube, gamma_M2: Wert) -> Wert:
    """:func:`zug` mit seiner Herleitung."""
    A = w.flaeche("A_s", "A_s", s.groesse.A_s * 1e-6, stellen=1)
    if s.fuge is not Scherfuge.GEWINDE:
        p.wert(A, titel=T("Spannungsquerschnitt {groesse}", groesse=s.groesse.value), referenz="ISO 898-1")
    F = w.kraft("F_t_Rd", "F_{t,Rd}", zug(s, gamma_M2.groesse.si))
    p.formel(F, r"0.9 \cdot \frac{@f \cdot @A}{@g}",
             {"f": w.spannung("f_ub", "f_{ub}", s.klasse.f_ub * 1e6), "A": A, "g": gamma_M2},
             titel=T("Zugwiderstand einer Schraube"), referenz=REFERENZ_ZUG, name="Zugwiderstand einer Schraube")
    return F


def massgebender_rand(e: Optional[float], p: Optional[float], d_0: float) -> Optional[float]:
    """
    Der Abstand, der in (76) eingeht: der Rand e_1, oder p_1 - d_0/2, wo die
    Löcher näher beieinander liegen. ``None``: kein Rand und kein zweites
    Loch in dieser Richtung, es gilt die obere Grenze.
    """
    if p is not None and (e is None or p < e + d_0 / 2.0):
        return p - d_0 / 2.0
    return e


def lochleibung(*, e: Optional[float], p: Optional[float], d: float, d_0: float, t: float,
                f_u: float, gamma_M2: float) -> float:
    """Der Widerstand auf Lochleibung in einer Richtung (76), N."""
    rand = massgebender_rand(e, p, d_0)
    beiwert = 2.4 if rand is None else min(0.85 * rand / d_0, 2.4)
    return beiwert * f_u / gamma_M2 * d * t


def lochleibung_schreiben(p: Protokoll, w: Zwischenwerte, *, index: str, s: Schraube, t: Wert,
                          f_u: Wert, gamma_M2: Wert, e: Optional[float], abstand: Optional[float],
                          titel: str) -> Wert:
    """
    :func:`lochleibung` in einer Richtung, mit ihrer Herleitung -- ``index``
    steht an ihren Zeichen, ``titel`` nennt Bauteil und Richtung.
    """
    zahlen = dict(d=s.d, d_0=s.d_0, t=t.groesse.si, f_u=f_u.groesse.si, gamma_M2=gamma_M2.groesse.si)
    F = w.kraft(f"F_b_{index}", rf"F_{{b,Rd,{index}}}", lochleibung(e=e, p=abstand, **zahlen))
    d = w.laenge("d", "d", s.d, stellen=0)
    d_0 = w.laenge("d_0", "d_0", s.d_0, stellen=0)
    gemeinsam = {"f": f_u, "g": gamma_M2, "d": d, "t": t}
    rand = massgebender_rand(e, abstand, s.d_0)
    if rand is None or 0.85 * rand / s.d_0 >= 2.4:
        p.formel(F, r"2.4 \cdot \frac{@f}{@g} \cdot @d \cdot @t", gemeinsam, titel=titel,
                 referenz=REFERENZ_LOCHLEIBUNG, name="Lochleibungswiderstand, obere Grenze")
        return F
    if rand == e:
        weg = w.laenge(f"e_1_{index}", rf"e_{{1,{index}}}", e)
        p.formel(F, r"0.85 \cdot \frac{@e}{@l} \cdot \frac{@f}{@g} \cdot @d \cdot @t",
                 {"e": weg, "l": d_0, **gemeinsam}, titel=titel, referenz=REFERENZ_LOCHLEIBUNG,
                 name="Lochleibungswiderstand")
    else:
        weg = w.laenge(f"p_1_{index}", rf"p_{{1,{index}}}", abstand)
        p.formel(F, r"0.85 \cdot \frac{@p - @l / 2}{@l} \cdot \frac{@f}{@g} \cdot @d \cdot @t",
                 {"p": weg, "l": d_0, **gemeinsam}, titel=titel, referenz=REFERENZ_LOCHLEIBUNG,
                 name="Lochleibungswiderstand bei kleinem Lochabstand")
    return F
