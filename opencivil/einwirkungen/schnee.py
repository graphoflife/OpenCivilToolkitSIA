"""
opencivil/einwirkungen/schnee.py -- die Schneelast nach SIA 261:2020, Kap. 5.

VERANTWORTUNG:
Aus dem Ort (:class:`Schneeort`) und dem Dach (:class:`Dach`) die
charakteristische Schneelast: s_k auf waagrechtem Gelände, je Dachseite der
Dachformbeiwert und die Last q_k je m² Grundriss, gleichmässig (Lastmodell
1) und verweht (Lastmodell 2), dazu das Dreieck am Höhensprung zu einem
höheren Bau, der Überhang am Dachrand und die Reduktionsbeiwerte ψ
(:func:`rechne`). Was nicht geht, sagt der Befund als Meldung.

QUELLE:
SIA 261:2020, Kap. 5, am Seitenbild gelesen (S. 25 bis 28): Gl. (9) und (10),
C_e nach 5.2.4, μ_1 nach Figur 2 -- 0.8 bis 30°, von dort geradlinig bis null
bei 60° --, die Erhöhung grosser Dächer nach 5.3.5 und Figur 4, das Dreieck
nach 5.3.6 und Figur 5, der Überhang nach 5.3.7. Die ψ aus SIA 260:2013,
Tabelle 2 (S. 33). Den Zuschlag zur Meereshöhe liest man in der Karte des
Anhangs D ab; die Karte selbst steht nicht im Werkzeug.

WAS FEHLT:
Aneinandergereihte Satteldächer (μ_2) und Tonnendächer (μ_3) der Figur 3.

EINHEITEN:
Längen und Höhen in m, Winkel in Grad, Lasten in kN/m² je Grundrissfläche,
der Überhang in kN/m.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Optional, Tuple

from opencivil.core.sprache import T, normstelle
from opencivil.core.wahl import Wahl
from opencivil.stabwerk.system import Meldung

SIA = "SIA 261:2020"
SIA_GRENZEN = f"{SIA}, 5.1.4"
SIA_LAST = f"{SIA}, 5.2.2, Gl. (9)"
SIA_LAGE = f"{SIA}, 5.2.4"
SIA_THERMISCH = f"{SIA}, 5.2.5"
SIA_GELAENDE = f"{SIA}, 5.2.6, Gl. (10)"
SIA_KARTE = "SIA 261:2020, Anhang D"
SIA_DACHFORM = f"{SIA}, 5.2.3, Figur 2"
SIA_LASTMODELLE = f"{SIA}, 5.3.1, Figur 3"
SIA_PULT = f"{SIA}, 5.3.2"
SIA_SCHNEEFANG = f"{SIA}, 5.3.4"
SIA_GROSS = f"{SIA}, 5.3.5, Figur 4"
SIA_SPRUNG = f"{SIA}, 5.3.6, Figur 5"
SIA_UEBERHANG = f"{SIA}, 5.3.7"
SIA_PSI = "SIA 260:2013, Tabelle 2"

#: Über dieser Meereshöhe gelten die Bestimmungen nicht, in m (5.1.4).
HOECHSTE_LAGE = 2000.0
#: Die kleinste Schneelast auf dem Gelände, in kN/m² (Gl. (10)).
S_K_MINDESTENS = 0.9
#: μ_1 des flachen Dachs, und mit Schneefang bei jeder Neigung.
MU_FLACH = 0.8
#: Bis zu dieser Neigung gilt μ_1 ganz, ab der zweiten gleitet alles ab, in Grad.
NEIGUNG_VOLL, NEIGUNG_NULL = 30.0, 60.0
#: Ein Dach gilt bis zu dieser Neigung als fast waagrecht, in Grad (5.3.5).
NEIGUNG_WAAGRECHT = 10.0
#: Ist es länger und breiter als das Erste, wächst μ_1; vom Zweiten an ist es 1.0.
GROSS_AB, GROSS_VOLL = 20.0, 25.0
MU_GROSS = 1.0
#: Über dieser Meereshöhe hängt Schnee über den Dachrand, in m (5.3.7).
UEBERHANG_AB = 800.0
#: Die Raumlast, aus der die Schneehöhe auf dem Dach folgt, in kN/m³ (5.3.7).
RAUMLAST = 3.0
#: Je Reduktionsbeiwert die Höhe in 1 − h/h_0 (SIA 260:2013, Tabelle 2), in m.
PSI_HOEHEN = (60.0, 250.0, 1000.0)


class Hoehenzuschlag(Wahl):
    """Was die Karte des Anhangs D zur Meereshöhe gibt: h_0 − Meereshöhe."""

    MINUS_200 = "-200", "−200 m"
    NULL = "0", "±0 m"
    PLUS_200 = "+200", "+200 m"
    PLUS_400 = "+400", "+400 m"
    PLUS_500 = "+500", "+500 m"

    @property
    def meter(self) -> float:
        return float(self.value)


class Windlage(Wahl):
    """Wie der Wind das Dach trifft -- er gibt den Expositionsbeiwert C_e (5.2.4)."""

    NORMAL = "normal", T("normal", zusammenhang="windlage"), T("Normale Windexposition: C_e = 1.0")
    AUSGESETZT = ("ausgesetzt", T("ausgesetzt", zusammenhang="windlage"),
                  T("Dem Wind stark ausgesetzt – er bläst Schnee vom Dach: C_e = 0.8"))
    GESCHUETZT = ("geschuetzt", T("geschützt", zusammenhang="windlage"),
                  T("Vor dem Wind geschützt – der Schnee bleibt liegen: C_e = 1.2"))

    @property
    def C_e(self) -> float:
        return {Windlage.NORMAL: 1.0, Windlage.AUSGESETZT: 0.8, Windlage.GESCHUETZT: 1.2}[self]


class Dachform(Wahl):
    """Die Form des Dachs, im Schnitt quer zum First."""

    FLACH = "flach", T("Flachdach"), T("Ohne Neigung")
    SATTEL = "sattel", T("Satteldach"), T("Zwei Seiten, je mit ihrer Neigung, der First längs b")
    PULT = "pult", T("Pultdach"), T("Eine Seite, geneigt quer zu b")


class Schneefang(Wahl):
    """Ob der Schnee vom geneigten Dach gleiten kann (5.3.3, 5.3.4)."""

    OHNE = ("ohne", T("gleitet ab"),
            T("Nichts hält den Schnee: μ₁ nimmt von 30° an ab, von 60° an liegt keiner mehr"))
    MIT = ("mit", T("wird gehalten"),
           T("Schneefang, Schneestopper oder eine Brüstung am Rand: μ₁ = 0.8 bei jeder Neigung"))


class Hoehensprung(Wahl):
    """Ob das Dach an einen höheren Bau stösst (5.3.6)."""

    OHNE = ("ohne", T("ohne", zusammenhang="hoehensprung"), T("Das Dach steht für sich"))
    MIT = ("mit", T("mit", zusammenhang="hoehensprung"),
           T("Links steht ein höherer Bau: der Schnee gleitet oder weht von ihm herunter"))


@dataclass(frozen=True)
class Schneeort:
    """Wo das Gebäude steht."""

    hoehe: float
    """Meereshöhe in m."""

    zuschlag: Hoehenzuschlag = Hoehenzuschlag.NULL
    windlage: Windlage = Windlage.NORMAL
    C_T: float = 1.0

    @property
    def h_0(self) -> float:
        """Die Bezugshöhe in m (Anhang D)."""
        return self.hoehe + self.zuschlag.meter


@dataclass(frozen=True)
class Dach:
    """
    Das Dach im Grundriss b · d: b längs des Firsts, d quer dazu -- so
    liegt der Schnitt der Zeichnung. ``alpha`` je Seite von links.
    """

    form: Dachform
    b: float
    d: float
    alpha: Tuple[float, ...] = (0.0,)
    schneefang: Schneefang = Schneefang.OHNE
    delta_h: Optional[float] = None
    """Wie viel höher der Bau daneben ist, in m -- ``None``: es steht keiner da."""

    @property
    def first(self) -> Optional[float]:
        """Wo der First eines Satteldachs liegt, in m ab dem linken Rand -- die Traufen gleich hoch."""
        if self.form is not Dachform.SATTEL:
            return None
        links, rechts = (math.tan(math.radians(a)) for a in self.alpha)
        return self.d * (rechts / (links + rechts) if links + rechts > 0.0 else 0.5)

    @property
    def hoch(self) -> float:
        """Wie hoch das Dach selbst ist, von der tiefsten Traufe bis zum höchsten Punkt, in m."""
        weit = self.d if self.first is None else self.first
        return weit * math.tan(math.radians(self.alpha[0]))

    @property
    def fast_waagrecht(self) -> bool:
        return all(a < NEIGUNG_WAAGRECHT for a in self.alpha)

    @property
    def gross(self) -> bool:
        """Fast waagrecht, und länger und breiter als 20 m (5.3.5)."""
        return self.fast_waagrecht and min(self.b, self.d) > GROSS_AB


@dataclass(frozen=True)
class Dachseite:
    """Eine Seite des Dachs mit ihrer Last."""

    kurz: str
    """``dach``, wo es nur eine gibt, sonst ``links`` und ``rechts``."""

    name: str
    alpha: float
    mu: float
    q: float
    """Lastmodell 1, in kN/m² Grundriss."""

    @property
    def q_halb(self) -> float:
        """Die verwehte Seite im Lastmodell 2."""
        return self.q / 2.0


@dataclass(frozen=True)
class Sprung:
    """Das Dreieck am höheren Bau, zusätzlich zur Last der Seite an der Wand."""

    q_1: float
    """Lastmodell 1 der Dachseite an der Wand -- so viel kommt dort dazu."""

    l_s: float
    """Wie weit das Dreieck reicht, in m."""

    q_rand: float
    """Was vom Dreieck am freien Rand bleibt, wo es über das Dach hinausreichte -- sonst null."""

    @property
    def q_max(self) -> float:
        """Die Last an der Wand, mit dem Dreieck."""
        return 2.0 * self.q_1


@dataclass(frozen=True)
class Ueberhang:
    """Der Schnee, der über den Dachrand hängt."""

    h_S: float
    """Schneehöhe auf dem Dach, in m."""

    Q: float
    """Linienlast am Rand, in kN/m."""

    @property
    def a(self) -> float:
        """Höhe und Breite des Überhangs, in m."""
        return self.h_S / 2.0


@dataclass(frozen=True)
class Schneebefund:
    """Was die Rechnung fand -- ohne Lasten, wo eine Meldung sie anhält."""

    ort: Schneeort
    dach: Dach
    meldungen: Tuple[Meldung, ...] = ()
    s_k: float = 0.0
    psi: Tuple[float, ...] = ()
    seiten: Tuple[Dachseite, ...] = ()
    sprung: Optional[Sprung] = None
    ueberhang: Optional[Ueberhang] = None

    @property
    def gerechnet(self) -> bool:
        return bool(self.seiten)


def s_k(h_0: float) -> float:
    """Die Schneelast auf waagrechtem Gelände, in kN/m² (Gl. (10))."""
    return max((1.0 + (h_0 / 350.0) ** 2) * 0.4, S_K_MINDESTENS)


def psi(h_0: float) -> Tuple[float, ...]:
    """ψ_0, ψ_1 und ψ_2 des Schnees, nie unter null."""
    return tuple(max(1.0 - h / h_0, 0.0) for h in PSI_HOEHEN)


def mu_1(alpha: float, dach: Dach) -> float:
    """Der Dachformbeiwert einer Seite mit der Neigung ``alpha``."""
    if dach.gross:
        weg = (max(dach.b, dach.d) - GROSS_AB) / (GROSS_VOLL - GROSS_AB)
        return MU_FLACH + (MU_GROSS - MU_FLACH) * min(weg, 1.0)
    if dach.schneefang is Schneefang.MIT or alpha <= NEIGUNG_VOLL:
        return MU_FLACH
    return MU_FLACH * max(NEIGUNG_NULL - alpha, 0.0) / (NEIGUNG_NULL - NEIGUNG_VOLL)


def seitennamen(form: Dachform) -> Tuple[Tuple[str, str], ...]:
    """Je Seite des Dachs von links ihr Kurzname und wie sie heisst."""
    if form is Dachform.SATTEL:
        return ("links", T("Dach links")), ("rechts", T("Dach rechts"))
    return (("dach", T("Dach")),)


def pruefen(ort: Schneeort) -> List[Meldung]:
    """Warum der Ort keine Schneelast nach der Norm gibt."""
    if ort.hoehe > HOECHSTE_LAGE:
        return [Meldung(T("Über {grenze:g} m Meereshöhe gelten die Schneelasten der Norm nicht – "
                          "dort braucht es eine eigene Untersuchung des Orts ({stelle}).",
                          grenze=HOECHSTE_LAGE, stelle=normstelle(SIA_GRENZEN)), ())]
    if ort.h_0 <= 0.0:
        return [Meldung(T("Die Bezugshöhe h_0 = {h_0:g} m liegt nicht über null – Meereshöhe und "
                          "Zuschlag passen nicht zusammen.", h_0=ort.h_0), ())]
    return []


def rechne(ort: Schneeort, dach: Dach) -> Schneebefund:
    """Die Schneelasten auf dem Dach -- oder, warum es keine gibt."""
    meldungen = pruefen(ort)
    if meldungen:
        return Schneebefund(ort, dach, tuple(meldungen))
    gelaende = s_k(ort.h_0)
    seiten = tuple(
        Dachseite(kurz, name, a, mu_1(a, dach),
                  mu_1(a, dach) * ort.windlage.C_e * ort.C_T * gelaende)
        for (kurz, name), a in zip(seitennamen(dach.form), dach.alpha))
    return Schneebefund(ort, dach, (), gelaende, psi(ort.h_0), seiten,
                        _sprung(dach, seiten[0].q), _ueberhang(ort, max(s.q for s in seiten)))


def _sprung(dach: Dach, q: float) -> Optional[Sprung]:
    """An der Wand kommt ``q`` noch einmal dazu, nach l_s = 2 · Δh nichts mehr (5.3.6)."""
    if dach.delta_h is None or q <= 0.0:
        return None
    l_s = 2.0 * dach.delta_h
    return Sprung(q, l_s, q * max(1.0 - dach.d / l_s, 0.0))


def _ueberhang(ort: Schneeort, q: float) -> Optional[Ueberhang]:
    """Über 800 m Meereshöhe, aus der Schneehöhe der Seite mit der grössten Last ``q``."""
    if ort.hoehe <= UEBERHANG_AB or q <= 0.0:
        return None
    h_S = q / RAUMLAST
    return Ueberhang(h_S, (h_S / 2.0) ** 2 * RAUMLAST)
