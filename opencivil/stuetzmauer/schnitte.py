"""
opencivil/stuetzmauer/schnitte.py -- die Schnitte in Wand und Fussplatte einer Winkelstützmauer.

VERANTWORTUNG:
Wo Wand und Fussplatte geschnitten werden und was dort wirkt und widersteht,
in Zahlen -- die Herleitung schreiben die Nachweise (:mod:`.beton`). Dazu die
Bewehrung (:class:`Bewehrung`), je Lage und längs.

DIE DREI KRAGARME (:class:`Kragarm`), je mit der Lage, die er sonst zieht:
- die Wand, eingespannt an der Oberseite der Fussplatte: hinten zieht es;
- die Fussplatte vorn, eingespannt an der Vorderseite der Wand: die Pressung
  hebt sie, unten zieht es;
- die Fussplatte hinten, eingespannt an der Rückseite der Wand: der Boden
  darauf drückt sie nieder, oben zieht es.
Dreht ein Moment das Vorzeichen, zieht die andere Lage, und sie zählt.

WAS WIRKT (nach Vorgabe, dem Benutzer am 2026-12-22 vorgeschlagen):
- Im Beton gilt der Erddruck des Gebrauchs, in der Regel der erhöhte aktive,
  weil hinter der Mauer verdichtet wird (SIA 267:2013, 12.4.3.3, 12.4.3.6),
  mit den Lastbeiwerten der Tragsicherheit.
- Auf die Wand wirkt er auf ihre Rückseite, von der Oberkante der Mauer an,
  parallel zum Gelände wie an der gedachten Ebene; dazu das Wasser hinten und
  was am Kopf wirkt, alles ungünstig. Was vorn stützt -- Boden und Wasser vor
  der Wand --, zählt nicht. Auch die Normalkraft zählt nicht: sie drückt und
  hilft der Biegung und der Querkraft.
- Auf die Fussplatte wirken von oben ihr Gewicht, der Boden darauf und die
  Auflast, am hinteren Ende die lotrechte Komponente des Erddrucks, von unten
  die Pressung und der Auftrieb. Ihre Fälle (:class:`Plattenfall`): das
  Gewicht ungünstig und günstig, je mit jeder Auswahl der veränderlichen
  lotrechten Lasten; Pressung und Lasten tragen im selben Fall dieselben
  Beiwerte. Die waagrechten Kräfte in der Platte zählen nicht: vorn drückt
  die Reibung sie zusammen, hinten greift sie unten an, beim Druck.

WO GESCHNITTEN WIRD:
- Biegung: am Anschnitt und an :data:`WEITERE` Stellen bis zum freien Ende.
- Querkraft ohne Bügel: der erste Schnitt d_v/2 vom Anschnitt (SIA 262:2025,
  4.3.3.2.1), dann ebenso weiter. Die Platte hinten hängt an der Wand, statt
  auf ihr zu lagern: dort liegt der erste Schnitt am Anschnitt selbst (nach
  Vorgabe, nicht nachgeschlagen).

WAS GEWÄHLT IST STATT NACHGEWIESEN (:func:`regeln`): der Abstand der Stäbe
(SIA 262:2025, 5.5.3.1) und die Längseisen gegenüber der Bewehrung quer dazu
(5.5.3.2), je ein Hinweis, wo die Regel nicht eingehalten ist.

EINHEITEN:
Kräfte und Momente je Meter: die Posten in kN und kNm wie :mod:`.kraefte`,
Schnitte und Widerstände in SI.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import Dict, List, Optional, Sequence, Tuple

from opencivil.core.sprache import T, beschriftung, normstelle, verbunden
from opencivil.core.wahl import Wahl
from opencivil.erddruck import wand as erddruck
from opencivil.fundament.geometrie import Querschnittsform
from opencivil.fundament.schnitte import Biegewiderstand, biegewiderstand, erster_schnitt
from opencivil.nachweis import konstruktive_regeln
from opencivil.nachweis.querkraft_ohne_buegel import Widerstandspunkt, widerstand
from opencivil.querschnitt.platte import Richtung
from opencivil.stuetzmauer import geometrie
from opencivil.stuetzmauer.geometrie import TOLERANZ, Form, Koerper
from opencivil.stuetzmauer.kraefte import (
    TRAGSICHERHEIT, Befund, Einwirkung, Gruppe, Mauer, Sohle, auswahlen, beiwert, nur, rueckseite,
    summe_an_der_sohle,
)

#: So viele Schnitte legt die Rechnung ausser dem ersten auf einen Kragarm.
WEITERE = 8


# ===========================================================================
# Die Bewehrung
# ===========================================================================


class Lage(Wahl):
    """Eine Lage der Bewehrung quer zur Mauer."""

    WAND_HINTEN = "wh", beschriftung(T("Wand hinten"))
    WAND_VORN = "wv", beschriftung(T("Wand vorn"))
    PLATTE_OBEN = "po", beschriftung(T("Fussplatte oben"))
    PLATTE_UNTEN = "pu", beschriftung(T("Fussplatte unten"))

    @property
    def wand(self) -> bool:
        return self in (Lage.WAND_HINTEN, Lage.WAND_VORN)

    @property
    def ueberdeckung(self) -> str:
        """Das Feld ihrer Überdeckung."""
        return {Lage.PLATTE_OBEN: "c_o", Lage.PLATTE_UNTEN: "c_u"}.get(self, "c_W")

    @property
    def index(self) -> str:
        """Ihr Index in einem Formelzeichen, in jeder Sprache derselbe."""
        return {Lage.WAND_HINTEN: "W,h", Lage.WAND_VORN: "W,v", Lage.PLATTE_OBEN: "F,o",
                Lage.PLATTE_UNTEN: "F,u"}[self]


class Laengslage(Wahl):
    """Ob die Längseisen innerhalb oder ausserhalb der Eisen quer zur Mauer liegen."""

    INNEN = ("innen", T("innen", zusammenhang="laengseisen"),
             T("Die Eisen quer zur Mauer liegen aussen: ihre statische Höhe ist grösser."))
    AUSSEN = ("aussen", T("aussen", zusammenhang="laengseisen"),
              T("Die Längseisen liegen aussen: das hält Risse aus Zwang feiner."))


@dataclass(frozen=True)
class Bewehrung:
    """Die Bewehrung in m, je Lage Durchmesser, Teilung und Überdeckung, dazu die Längseisen."""

    phi: Dict[Lage, float]
    s: Dict[Lage, float]
    c: Dict[Lage, float]
    phi_l: float
    s_l: float
    laengs: Laengslage = Laengslage.INNEN

    def a_s(self, lage: Lage) -> float:
        return math.pi * self.phi[lage] ** 2 / 4.0 / self.s[lage]

    @property
    def a_s_laengs(self) -> float:
        """Die Längseisen einer Seite."""
        return math.pi * self.phi_l ** 2 / 4.0 / self.s_l

    def d(self, lage: Lage, h: float) -> float:
        """Die statische Höhe der Lage bei der Dicke ``h``."""
        davor = self.phi_l if self.laengs is Laengslage.AUSSEN else 0.0
        return h - self.c[lage] - davor - self.phi[lage] / 2.0

    def pruefen(self, form: Form) -> List[str]:
        """Ob beide Lagen mit ihren Längseisen in Wand und Platte passen, sonst je ein Satz."""
        def braucht(wand: bool) -> float:
            return sum(self.c[lage] + self.phi[lage] + self.phi_l
                       for lage in Lage if lage.wand is wand)

        saetze = []
        if braucht(True) > form.d_o:
            saetze.append(T("Die Wand ist mit d_o = {d_o:g} m zu dünn: Überdeckung und Stäbe "
                            "beider Seiten brauchen {tiefe:.3f} m.",
                            d_o=form.d_o, tiefe=braucht(True)))
        if braucht(False) > form.h_F:
            saetze.append(T("Die Fussplatte ist mit h_F = {h_F:g} m zu dünn: Überdeckung und Stäbe "
                            "beider Seiten brauchen {tiefe:.3f} m.",
                            h_F=form.h_F, tiefe=braucht(False)))
        return saetze


# ===========================================================================
# Was wirkt
# ===========================================================================


class Kragarm(Wahl):
    """Ein Teil der Mauer, der auskragt -- siehe Dateikopf."""

    WAND = "wand", beschriftung(T("Wand"))
    VORN = "vorn", beschriftung(T("Fussplatte vorn"))
    HINTEN = "hinten", beschriftung(T("Fussplatte hinten"))

    @property
    def lage(self) -> Lage:
        """Die Lage, die sonst zieht."""
        return {Kragarm.WAND: Lage.WAND_HINTEN, Kragarm.VORN: Lage.PLATTE_UNTEN,
                Kragarm.HINTEN: Lage.PLATTE_OBEN}[self]

    @property
    def andere(self) -> Lage:
        """Die Lage gegenüber: sie zieht, wo das Moment sein Vorzeichen dreht."""
        return {Kragarm.WAND: Lage.WAND_VORN, Kragarm.VORN: Lage.PLATTE_OBEN,
                Kragarm.HINTEN: Lage.PLATTE_UNTEN}[self]

    def laenge(self, form: Form) -> float:
        return {Kragarm.WAND: form.h_W, Kragarm.VORN: form.l_V, Kragarm.HINTEN: form.l_H}[self]

    def dicke(self, form: Form, s: float) -> float:
        """Die Dicke im Abstand ``s`` vom Anschnitt."""
        return form.dicke(form.h_W - s) if self is Kragarm.WAND else form.h_F


@dataclass(frozen=True)
class Plattenfall:
    """Mit welchen Beiwerten die Fussplatte gerechnet wird, und die Summe an der Sohle."""

    sohle: Sohle
    dazu: Tuple[str, ...]
    """Welche veränderlichen lotrechten Lasten zählen."""

    @property
    def name(self) -> str:
        fall = self.sohle.fall.beschriftung
        if not self.dazu:
            return T("{fall}, ohne veränderliche lotrechte Last", fall=fall)
        return T("{fall}, mit: {lasten}", fall=fall, lasten=verbunden(self.dazu, ", "))

    def gamma(self, gruppe: Gruppe, name: str = "") -> float:
        """Der Beiwert einer Gruppe -- bei den veränderlichen lotrechten Lasten der Last ``name``."""
        for e, gamma in self.sohle.posten:
            if e.gruppe is gruppe and (not name or e.name == name):
                return gamma
        return 0.0


@dataclass(frozen=True)
class Posten:
    """
    Was eine Einwirkung an einem Schnitt gibt, charakteristisch, in kN/m und
    kNm/m -- positiv, wo sie an der Lage zieht, die sonst zieht --, und ihr
    Beiwert.
    """

    name: str
    V: float
    M: float
    gamma: float


@dataclass(frozen=True)
class Schnitt:
    """Ein Schnitt durch einen Kragarm, ``s`` vom Anschnitt; V und M in SI, als Beträge."""

    arm: Kragarm
    s: float
    h: float
    posten: Tuple[Posten, ...]
    fall: Optional[Plattenfall]
    """Der Fall der Fussplatte -- ``None`` an der Wand, dort gibt es nur einen."""

    @property
    def V(self) -> float:
        return abs(1e3 * sum(p.gamma * p.V for p in self.posten))

    @property
    def M_mit_vorzeichen(self) -> float:
        return 1e3 * sum(p.gamma * p.M for p in self.posten)

    @property
    def M(self) -> float:
        return abs(self.M_mit_vorzeichen)

    @property
    def lage(self) -> Lage:
        """Die Lage, die an diesem Schnitt zieht."""
        return self.arm.lage if self.M_mit_vorzeichen >= 0.0 else self.arm.andere


@dataclass(frozen=True)
class Betonbefund:
    """Was in Wand und Fussplatte zu rechnen ist: die Bewehrung und was auf beide wirkt."""

    mauer: Mauer
    bewehrung: Bewehrung
    koerper: Tuple[Koerper, ...]
    E_v: float
    """Der Erddruck lotrecht am Ende der Fussplatte, charakteristisch, in kN/m."""

    wanddruck: erddruck.Befund
    """Der Erddruck auf die Rückseite der Wand."""

    faelle: Tuple[Plattenfall, ...]
    """Die Fälle der Fussplatte -- siehe Dateikopf."""

    @property
    def ohne_pressung(self) -> Optional[Plattenfall]:
        """Ein Fall, dessen Resultierende die Sohle verlässt -- ``None``, wo es keinen gibt."""
        return next((f for f in self.faelle if f.sohle.pressung is None), None)


def beton(b: Befund, bewehrung: Bewehrung) -> Betonbefund:
    """Wand und Fussplatte einer gerechneten Mauer."""
    return Betonbefund(
        b.mauer, bewehrung, tuple(b.koerper),
        sum(e.N for e in b.einwirkungen_gebrauch
            if e.gruppe in (Gruppe.ERDDRUCK, Gruppe.ERDDRUCK_Q)),
        erddruck.rechne(rueckseite(b.mauer)), tuple(_faelle(b.mauer, b.einwirkungen_gebrauch)))


def _faelle(m: Mauer, einwirkungen: Sequence[Einwirkung]) -> List[Plattenfall]:
    """Die Fälle der Fussplatte -- siehe Dateikopf. Der Erdwiderstand zählt in keinem."""
    alle = [e for e in einwirkungen if e.gruppe is not Gruppe.WIDERSTAND]
    faelle = []
    for fall in TRAGSICHERHEIT:
        posten = [(e, m.beiwerte.gamma_Q if e.gruppe is Gruppe.AUFLAST
                   else beiwert(m, fall, e.gruppe)) for e in alle]
        faelle += [Plattenfall(summe_an_der_sohle(m, fall, nur(posten, auswahl)),
                               tuple(alle[i].name for i in auswahl))
                   for auswahl in auswahlen(posten)]
    return faelle


def _in_der_wand(b: Betonbefund, s: float) -> List[Posten]:
    """Was in der Wand ``s`` über der Fussplatte wirkt: alles von der Oberkante bis dorthin."""
    m, z = b.mauer, b.mauer.form.h_W - s
    k = erddruck.je_ursache(_bis(b.wanddruck.strecken, z), 0.0)
    g = m.beiwerte
    posten = [Posten(name, r.h, r.h * (z - r.z_h) if r.z_h is not None else 0.0, gamma)
              for name, r, gamma in (
                  (T("Erddruck aus Boden und ständiger Auflast"), k.boden, g.gamma_GQ),
                  (T("Erddruck aus veränderlicher Auflast"), k.auflast, g.gamma_GQ),
                  (T("Wasserdruck hinten"), k.wasser, g.gamma_W))]
    posten += [Posten(name, H, H * z + M, gamma) for name, H, M, gamma in (
        (T("Ständige Kraft und Moment am Kopf"), m.kopf.H_G, m.kopf.M_G, g.gamma_G_sup),
        (T("Veränderliche Kraft und Moment am Kopf"), m.kopf.H_Q, m.kopf.M_Q, g.gamma_Q))]
    return posten


def _bis(strecken: Sequence[erddruck.Strecke], z: float) -> List[erddruck.Strecke]:
    """Der Verlauf von oben bis in die Tiefe ``z``: die letzte Strecke dort abgeschnitten."""
    heraus = []
    for s in strecken:
        if s.unten <= z + TOLERANZ:
            heraus.append(s)
        elif s.oben < z - TOLERANZ:
            teil = (z - s.oben) / s.laenge
            heraus.append(replace(s, unten=z, **{
                n: (getattr(s, n)[0], getattr(s, n)[0] + teil * (getattr(s, n)[1] - getattr(s, n)[0]))
                for n in ("sigma_v", "u", "e_h", "e_v", "e_h_q", "e_v_q", "w")}))
    return heraus


def _in_der_platte(b: Betonbefund, fall: Plattenfall, arm: Kragarm, s: float) -> List[Posten]:
    """
    Was auf dem Teil der Fussplatte jenseits des Schnitts wirkt, ``s`` vom
    Anschnitt: die Gewichte mit γ_G, was die Sohle drückt, schon bemessen.
    """
    m, form = b.mauer, b.mauer.form
    vorn = arm is Kragarm.VORN
    L = arm.laenge(form) - s
    # Vorn zieht es unten, wo die Pressung hebt; hinten oben, wo das Gewicht drückt.
    nieder = -1.0 if vorn else 1.0

    def gleichmaessig(name: str, q: float, gamma: float) -> Posten:
        return Posten(name, nieder * q * L, nieder * q * L * L / 2.0, gamma)

    gamma_G = fall.gamma(Gruppe.GEWICHT)
    posten = [gleichmaessig(T("Gewicht der Fussplatte"), m.gamma_beton * form.h_F, gamma_G)]
    if vorn:
        posten.append(gleichmaessig(
            T("Boden auf der Fussplatte vorn"),
            geometrie.last_vorn(form, m.schichten, m.t, m.spiegel_vorn), gamma_G))
    else:
        G = {k.kurz: k.G for k in b.koerper}
        posten.append(gleichmaessig(T("Boden auf der Fussplatte hinten"),
                                    G["boden"] / form.l_H, gamma_G))
        # Der Keil unter geneigtem Gelände: q(t) = a · t, t ab der Rückseite der Wand.
        a, l = 2.0 * G.get("keil", 0.0) / form.l_H ** 2, form.l_H
        posten.append(Posten(T("Boden über der Oberkante der Mauer"), a * (l * l - s * s) / 2.0,
                             a * (l ** 3 / 3.0 - s * l * l / 2.0 + s ** 3 / 6.0), gamma_G))
        posten.append(gleichmaessig(T("Ständige Auflast auf der Fussplatte"), m.q_G, gamma_G))
        name = T("Veränderliche Auflast auf der Fussplatte")
        posten.append(gleichmaessig(name, m.q_Q, fall.gamma(Gruppe.AUFLAST, name)))
        posten.append(Posten(T("Erddruck lotrecht am Ende der Fussplatte"), b.E_v, b.E_v * L,
                             m.beiwerte.gamma_GQ))
    if m.wasser is not None:
        u_v, u_h = (m.wasser.gamma_w * max(0.0, form.H - spiegel)
                    for spiegel in (m.spiegel_vorn, m.spiegel_hinten))
        x = form.l_V - s if vorn else form.x_R + s
        u_s = u_v + (u_h - u_v) * x / form.B
        u_r = u_v if vorn else u_h
        posten.append(Posten(T("Auftrieb unter der Sohle"), -nieder * (u_s + u_r) / 2.0 * L,
                             -nieder * L * L * (u_s + 2.0 * u_r) / 6.0,
                             fall.gamma(Gruppe.AUFTRIEB)))
    mitte = form.B / 2.0
    F, M = fall.sohle.pressung.jenseits(
        Richtung.X, mitte - form.l_V + s if vorn else form.x_R + s - mitte, 1 if vorn else -1)
    posten.append(Posten(T("Pressung unter der Sohle, bemessen"), -nieder * F / 1e3,
                         -nieder * M / 1e3, 1.0))
    return posten


def stellen(arm: Kragarm, form: Form, erster: float = 0.0) -> List[float]:
    """Wo geschnitten wird, als Abstand vom Anschnitt -- leer, wo der erste jenseits des Endes liegt."""
    L = arm.laenge(form)
    if L - erster <= TOLERANZ:
        return []
    return [erster + i * (L - erster) / (WEITERE + 1) for i in range(WEITERE + 1)]


def schnitte(b: Betonbefund, arm: Kragarm, s: float) -> List[Schnitt]:
    """Der Schnitt ``s`` vom Anschnitt: an der Wand einer, an der Platte je Fall."""
    h = arm.dicke(b.mauer.form, s)
    if arm is Kragarm.WAND:
        return [Schnitt(arm, s, h, _ohne_leere(_in_der_wand(b, s)), None)]
    return [Schnitt(arm, s, h, _ohne_leere(_in_der_platte(b, fall, arm, s)), fall)
            for fall in b.faelle]


def _ohne_leere(posten: Sequence[Posten]) -> Tuple[Posten, ...]:
    return tuple(p for p in posten if p.gamma and (abs(p.V) > TOLERANZ or abs(p.M) > TOLERANZ))


# ===========================================================================
# Was widersteht
# ===========================================================================


def streifen(h: float) -> Querschnittsform:
    """Der Querschnitt je Meter: ein Rechteck der Höhe ``h``."""
    return Querschnittsform(((0.0, 1.0), (h, 1.0)))


@dataclass(frozen=True)
class Biegestelle:
    """Ein Schnitt mit dem Biegewiderstand der Lage, die dort zieht."""

    schnitt: Schnitt
    d: float
    widerstand: Optional[Biegewiderstand]

    @property
    def grad(self) -> float:
        if self.widerstand is None:
            return 0.0
        return math.inf if self.schnitt.M <= TOLERANZ else self.widerstand.M_Rd / self.schnitt.M


@dataclass(frozen=True)
class Querkraftstelle:
    """Ein Schnitt mit dem Querkraftwiderstand ohne Bügel."""

    schnitt: Schnitt
    d: float
    m_Rd: float
    punkt: Widerstandspunkt

    @property
    def grad(self) -> float:
        return math.inf if self.schnitt.V <= TOLERANZ else self.punkt.v_Rd / self.schnitt.V


def biegung(b: Betonbefund, arm: Kragarm, *, f_yd: float, f_cd: float) -> List[Biegestelle]:
    """Je Stelle und Fall das Moment und der Widerstand -- leer, wo nichts auskragt."""
    return [_mit_biegewiderstand(b, schnitt, f_yd, f_cd)
            for s in stellen(arm, b.mauer.form) for schnitt in schnitte(b, arm, s)]


def widerstand_der_lage(bew: Bewehrung, lage: Lage, h: float, *, f_yd: float,
                        f_cd: float) -> Optional[Biegewiderstand]:
    """Der Biegewiderstand einer Lage je Meter bei der Dicke ``h`` -- ``None``, wo er überbewehrt ist."""
    return biegewiderstand(streifen(h), bew.a_s(lage), f_yd, f_cd, bew.d(lage, h))


def _mit_biegewiderstand(b: Betonbefund, schnitt: Schnitt, f_yd: float, f_cd: float) -> Biegestelle:
    bew, lage, h = b.bewehrung, schnitt.lage, schnitt.h
    return Biegestelle(schnitt, bew.d(lage, h),
                       widerstand_der_lage(bew, lage, h, f_yd=f_yd, f_cd=f_cd))


def erster_querkraftschnitt(b: Betonbefund, arm: Kragarm) -> float:
    """Wo die Querkraft zuerst geschnitten wird -- siehe Dateikopf. Die Zeichnung liest es auch."""
    if arm is Kragarm.HINTEN:
        return 0.0
    form = b.mauer.form
    return erster_schnitt(0.0, lambda s: b.bewehrung.d(arm.lage, arm.dicke(form, s)))


def querkraft(b: Betonbefund, arm: Kragarm, *, f_yd: float, f_cd: float, E_s: float, tau_cd: float,
              k_g: float) -> List[Querkraftstelle]:
    """Je Stelle und Fall Querkraft und Widerstand -- leer, wo der erste Schnitt jenseits des Endes liegt."""
    heraus = []
    for s in stellen(arm, b.mauer.form, erster_querkraftschnitt(b, arm)):
        for schnitt in schnitte(b, arm, s):
            stelle = _mit_biegewiderstand(b, schnitt, f_yd, f_cd)
            m_Rd = 0.0 if stelle.widerstand is None else stelle.widerstand.M_Rd
            punkt = widerstand(M_Ed=schnitt.M, N_Ed=0.0, h=schnitt.h, d=stelle.d, d_v=stelle.d,
                               tau_cd=tau_cd, f_yd=f_yd, E_s=E_s, k_g=k_g, m_Rd=m_Rd)
            heraus.append(Querkraftstelle(schnitt, stelle.d, m_Rd, punkt))
    return heraus


# ===========================================================================
# Was gewählt ist
# ===========================================================================


def regeln(b: Betonbefund) -> List[str]:
    """Welche Regel der Bewehrung nicht eingehalten ist, je ein Satz -- siehe Dateikopf."""
    bew, form = b.bewehrung, b.mauer.form
    saetze = []

    def abstand(was: str, s: float, h: float) -> None:
        s_max = konstruktive_regeln.groesste_teilung(h)
        if s > s_max + TOLERANZ:
            saetze.append(T("{was}: die Stäbe liegen {s:.0f} mm auseinander, die Norm sieht "
                            "höchstens {s_max:.0f} mm vor ({stelle}).", was=was, s=s * 1e3,
                            s_max=s_max * 1e3,
                            stelle=normstelle(konstruktive_regeln.REFERENZ_TEILUNG)))

    for lage in Lage:
        abstand(lage.beschriftung, bew.s[lage], form.d_u if lage.wand else form.h_F)
    abstand(T("Längseisen"), bew.s_l, min(form.d_u, form.h_F))
    staerkste = max(Lage, key=bew.a_s)
    anteil = konstruktive_regeln.QUER_ANTEIL
    if bew.a_s_laengs < anteil * bew.a_s(staerkste) - 1e-12:
        saetze.append(T("Die Längseisen sind weniger als {anteil:.0f} % der Bewehrung quer dazu: "
                        "{a:.0f} gegen {b:.0f} mm²/m ({stelle}).", anteil=anteil * 100,
                        a=bew.a_s_laengs * 1e6, b=bew.a_s(staerkste) * 1e6,
                        stelle=normstelle(konstruktive_regeln.REFERENZ_QUER)))
    return saetze
