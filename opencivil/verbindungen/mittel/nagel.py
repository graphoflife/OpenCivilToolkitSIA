"""
opencivil/verbindungen/mittel/nagel.py -- Nägel im Holz, durch ein Blech oder eine Lasche geschlagen.

VERANTWORTUNG:
Durchmesser, Abstände und Widerstand eines Nagels rechtwinklig zu seiner
Achse, nach SIA 265:2012, 6.4: ohne Vorbohrung (Tabellen 22 bis 25) und mit
(Tabellen 27 bis 29). :class:`Nageltrag` rechnet, :func:`nageltrag_schreiben`
schreibt dasselbe in die Herleitung.

EINE STELLE, ZWEI NÄGEL:
Ein Holz zwischen zwei Blechen oder Laschen hat an jeder Stelle des Bilds von
beiden Seiten je einen Nagel, der einmal abschert. Sie zählen zusammen, und jedes
Blech bekommt die Hälfte. Das geht nur, wo sich die Nägel nicht nahe kommen: von der
Spitze bis zur anderen Seite mehr als fünf Durchmesser (6.4.2.1.3).

DIE EINSCHLAGTIEFE:
Voll trägt ein Nagel ab 9 Durchmessern, bis 6 hinunter im Verhältnis weniger,
darunter nichts. Längs der Faser steigt der Widerstand bis 12 Durchmesser
weiter, wenn das Blech dick genug ist (Fussnote 3 der Tabellen). Auch eine Lasche
trägt erst ab 9 Durchmessern Dicke voll (Tabellen 23 und 28); sind Tiefe und
Dicke zu klein, zählt das kleinere Verhältnis.

DAS LOCH IM HOLZ:
Bis 5 mm und ohne Vorbohrung schwächt ein Nagel den Querschnitt nicht
(6.1.1.8), sonst zählt er wie ein Loch von seinem Durchmesser.

EINHEITEN:
Die Formeln der Norm sind an mm und N gebunden, die Rohdichte an kg/m³:
:class:`Nageltrag` rechnet in ihnen und gibt N zurück.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import ClassVar, NamedTuple, Sequence, Tuple

from opencivil.core.einheiten import KG_PRO_M3, MM, Groesse, N as NEWTON, kleinstes
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert
from opencivil.verbindungen.mittel.stabduebel import (
    Holzabstaende, Lochwand, Wandwerte, reihe_schreiben,
)

REFERENZ_NAGEL = "SIA 265:2012, 6.4.1.1"
REFERENZ_VERBINDUNG = "SIA 265:2012, 6.4.1.2, (98)"
REFERENZ_VORBOHREN = "SIA 265:2012, 6.4.1.3"
REFERENZ_UEBERGRIFF = "SIA 265:2012, 6.4.2.1.3"
REFERENZ_SCHLUPF = "SIA 265:2012, 6.4.2.1.4"
TABELLE_25 = "SIA 265:2012, 6.4.2.1.5, Tabelle 25"

#: Zugfestigkeit eines Nagels, mindestens, N/mm² (6.4.1.1).
F_UK = 600.0

#: Schwereres Holz ist vorzubohren, kg/m³ (6.4.1.3).
ROHDICHTE_BIS = 420.0

#: Einschlagtiefen in Durchmessern: ab hier trägt er, trägt er voll, steigt es nicht mehr.
TIEFE_AB, TIEFE_VOLL, TIEFE_MEHR = 6.0, 9.0, 12.0

#: So dick muss das Blech sein, damit es über 9 Durchmesser steigt: in Durchmessern und mm.
BLECH_AB = (0.5, 2.0)

#: Von der Spitze bis zur anderen Seite des Holzes, mehr als, in Durchmessern.
UEBERGRIFF = 5.0

#: Die grössten Abstände längs und quer zur Faser, in Durchmessern (6.4.2.1.3).
ABSTAND_BIS = (40.0, 20.0)

#: Bis zu diesem Durchmesser schwächt ein Nagel ohne Vorbohrung das Holz nicht, mm (6.1.1.8).
OHNE_SCHWAECHUNG_BIS = 5.0

#: Ab dieser Holzdicke darf ein Rand, den nichts beansprucht, 5 statt 10
#: Durchmesser haben, in Durchmessern (Tabelle 24, Fussnote 1).
RAND_KLEIN_AB = 14.0


class Nagelgroesse(Wahl):
    """Der Durchmesser eines Rillennagels für Bleche."""

    D4 = ("4", "⌀4")
    D6 = ("6", "⌀6")

    @property
    def d(self) -> float:
        """In mm."""
        return float(self.value)


class Drahtgroesse(Wahl):
    """Der Durchmesser eines Nagels von Holz zu Holz -- die üblichen (nach Vorgabe, nicht nachgeschlagen)."""

    D28 = ("2.8", "⌀2.8")
    D31 = ("3.1", "⌀3.1")
    D35 = ("3.5", "⌀3.5")
    D40 = ("4", "⌀4")
    D45 = ("4.5", "⌀4.5")
    D50 = ("5", "⌀5")
    D55 = ("5.5", "⌀5.5")
    D60 = ("6", "⌀6")

    @property
    def d(self) -> float:
        """In mm."""
        return float(self.value)


class Nagelart(Wahl):
    """Wie der Schaft eines Nagels ist."""

    GLATT = ("glatt", T("Glatt"), T("Der gewöhnliche Nagel"))
    RILLEN = ("rillen", T("Mit Rillen"), T("Hält besser: trägt längs der Faser etwas mehr"))


class Bohrung(Wahl):
    """Ob das Holz vorgebohrt ist."""

    OHNE = ("ohne", T("Ohne Vorbohrung"), T("Direkt eingeschlagen: üblich, bis ρ_k = 420 kg/m³"))
    MIT = ("mit", T("Vorgebohrt"), T("In schwererem Holz nötig: die Abstände dürfen kleiner sein"))

    @property
    def vorgebohrt(self) -> bool:
        return self is Bohrung.MIT

    @property
    def widerstand(self) -> str:
        """Wo der Widerstand eines Nagels steht."""
        return ("SIA 265:2012, 6.4.3.1.1, Tabelle 27" if self.vorgebohrt else
                "SIA 265:2012, 6.4.2.1.1, Tabelle 22")

    @property
    def abstandstabelle(self) -> str:
        return ("SIA 265:2012, 6.4.3.1.3, Tabelle 29" if self.vorgebohrt else
                "SIA 265:2012, 6.4.2.1.3, Tabelle 24")

    @property
    def dickentabelle(self) -> str:
        return ("SIA 265:2012, 6.4.3.1.2, Tabelle 28" if self.vorgebohrt else
                "SIA 265:2012, 6.4.2.1.2, Tabelle 23")

    def mindestdicke(self, d: float) -> float:
        """Wie dick jedes der Hölzer mindestens ist, in mm."""
        return max(4.0 * d, 24.0) if self.vorgebohrt else 7.0 * d


def mindestabstaende(d: float, bohrung: Bohrung, *, ende: bool = True, rand: bool = True,
                     dicke: float = 0.0) -> Holzabstaende:
    """
    Die Mindestabstände in mm, für ``d`` und die ``dicke`` des Holzes in mm --
    ``ende`` und ``rand``: ob eine Kraft das Hirnholz und den Rand beansprucht.
    """
    if bohrung.vorgebohrt:
        return Holzabstaende(7.0 * d, 4.0 * d, (12.0 if ende else 7.0) * d, (6.0 if rand else 4.0) * d)
    duenn = d <= 4.0
    frei = 5.0 if dicke >= RAND_KLEIN_AB * d - 1e-9 else 10.0
    return Holzabstaende((10.0 if duenn else 12.0) * d, 5.0 * d,
                         (15.0 if ende else 7.0 if duenn else 9.0) * d,
                         (10.0 if rand else frei) * d)


#: Das übliche Lochraster eines Lochblechs, mm (nach Vorgabe, nicht nachgeschlagen).
RASTER = 20.0


def regelabstaende(d: float, bohrung: Bohrung, raster: float = RASTER) -> Holzabstaende:
    """
    Womit gerechnet wird, wo niemand eigene Abstände wählt, in mm: die
    Mindestabstände, untereinander auf das Lochraster und zum Rand auf 5 mm
    aufgerundet (nach Vorgabe, nicht nachgeschlagen).
    """
    m = mindestabstaende(d, bohrung)

    def auf(a: float, stufe: float) -> float:
        return math.ceil(a / stufe - 1e-9) * stufe

    return Holzabstaende(auf(m.a_1, raster), auf(m.a_2, raster), auf(m.a_3, 5.0), auf(m.a_4, 5.0))


@dataclass(frozen=True)
class Nagel:
    """Ein Nagel, wie er gewählt ist, in m."""

    groesse: "Nagelgroesse | Drahtgroesse"
    l: float
    d_0: float
    """Das Loch im Blech -- ohne Blech sein eigener Durchmesser."""

    bohrung: Bohrung
    art: Nagelart = Nagelart.RILLEN

    @property
    def name(self) -> str:
        return f"{self.groesse.d:.1f} × {self.l * 1e3:.0f}"

    @property
    def d(self) -> float:
        return self.groesse.d * 1e-3

    @property
    def f_uk(self) -> float:
        return F_UK * 1e6

    @property
    def d_holz(self) -> float:
        """Um wie viel er das Holz schwächt."""
        klein = self.groesse.d <= OHNE_SCHWAECHUNG_BIS and not self.bohrung.vorgebohrt
        return 0.0 if klein else self.d


class Beiwerte(NamedTuple):
    """Was eine Zeile der Tabellen 22 und 27 vor d^1.7 stellt."""

    laengs: float
    quer: float
    mehr: float = math.nan
    """Längs der Faser bei 12 Durchmessern Einschlagtiefe -- nur mit einem Blech."""


#: Ein Rillennagel, der ein Blech am Holz hält: ohne Vorbohrung, und mit -- dort noch mal √ρ_k.
STAHL_HOLZ = {Bohrung.OHNE: Beiwerte(132.0, 109.0, 161.0), Bohrung.MIT: Beiwerte(6.9, 5.7, 8.4)}

#: Dasselbe von Holz zu Holz.
HOLZ_HOLZ = {
    (Nagelart.GLATT, Bohrung.OHNE): Beiwerte(92.0, 92.0),
    (Nagelart.RILLEN, Bohrung.OHNE): Beiwerte(104.0, 92.0),
    (Nagelart.GLATT, Bohrung.MIT): Beiwerte(6.0, 4.8),
    (Nagelart.RILLEN, Bohrung.MIT): Beiwerte(5.4, 4.8),
}


@dataclass(frozen=True)
class Nagellagen:
    """Ein Holz der Dicke ``dicke`` zwischen zwei Blechen, von jeder Seite genagelt, m."""

    dicke: float
    blech: float
    bleche: ClassVar[int] = 2
    fugen: ClassVar[int] = 2
    """Je Stelle: jeder der beiden Nägel schert einmal ab."""

    @property
    def trag(self) -> "type[Nageltrag]":
        return Nageltrag

    @property
    def davor(self) -> float:
        """Was ein Nagel durchquert, bis er im Holz steckt."""
        return self.blech


@dataclass(frozen=True)
class Nagellaschen:
    """Ein Holz der Dicke ``t_2`` zwischen zwei Laschen aus Holz von ``t_1``, von jeder Seite genagelt, m."""

    t_1: float
    t_2: float
    bleche: ClassVar[int] = 0
    fugen: ClassVar[int] = 2

    @property
    def trag(self) -> "type[Nageltrag]":
        return Laschennageltrag

    @property
    def davor(self) -> float:
        return self.t_1


@dataclass(frozen=True)
class Nageltrag:
    """Was die beiden Nägel einer Stelle zusammen tragen, für η_w = η_t = 1, in mm und N."""

    stift: Nagel
    lagen: "Nagellagen | Nagellaschen"
    waende: Tuple[Lochwand, ...]
    ohne_formel: ClassVar[bool] = False

    @property
    def d(self) -> float:
        return self.stift.groesse.d

    @property
    def s(self) -> float:
        """Wie tief ein Nagel im Holz steckt."""
        return (self.stift.l - self.lagen.davor) * 1e3

    @property
    def tief(self) -> float:
        """Dasselbe in Durchmessern."""
        return self.s / self.d

    @property
    def beiwerte(self) -> Beiwerte:
        return STAHL_HOLZ[self.stift.bohrung]

    @property
    def mehr(self) -> bool:
        """Ob der Widerstand längs der Faser über 9 Durchmesser hinaus steigt."""
        t = self.lagen.blech * 1e3
        return self.tief > TIEFE_VOLL + 1e-9 and t >= max(BLECH_AB[0] * self.d, BLECH_AB[1]) - 1e-9

    @property
    def beiwert_laengs(self) -> float:
        b = self.beiwerte
        if not self.mehr:
            return b.laengs
        anteil = (min(self.tief, TIEFE_MEHR) - TIEFE_VOLL) / (TIEFE_MEHR - TIEFE_VOLL)
        return b.laengs + (b.mehr - b.laengs) * anteil

    @property
    def grundwert(self) -> float:
        """Was die Beiwerte zu Kräften macht: d^1.7, mit Vorbohrung mal √ρ_k."""
        dichte = math.sqrt(self.waende[self.leichter].rho_k) if self.stift.bohrung.vorgebohrt else 1.0
        return dichte * self.d ** 1.7

    @property
    def leichter(self) -> int:
        """Welches der Hölzer die kleinere Rohdichte hat: sie zählt."""
        return kleinstes(range(len(self.waende)), lambda i: self.waende[i].rho_k)

    @property
    def R_0(self) -> float:
        return self.beiwert_laengs * self.grundwert

    @property
    def R_90(self) -> float:
        return self.beiwerte.quer * self.grundwert

    @property
    def R_alpha(self) -> float:
        """Schräg zur Faser geradlinig dazwischen (Fussnote 2)."""
        return self.R_0 + (self.R_90 - self.R_0) * self.waende[0].alpha / 90.0

    @property
    def k_tief(self) -> float:
        """Was bei kleiner Einschlagtiefe bleibt."""
        if self.tief < TIEFE_AB - 1e-9:
            return 0.0
        return min(1.0, self.tief / TIEFE_VOLL)

    @property
    def k_red(self) -> float:
        return min(wand.k_red for wand in self.waende)

    @property
    def duktil(self) -> bool:
        """Ob er voll trägt."""
        return self.k_tief >= 1.0 - 1e-9

    @property
    def R(self) -> float:
        """Der Widerstand beider Nägel einer Stelle, N."""
        return self.lagen.fugen * self.k_red * self.k_tief * self.R_alpha


@dataclass(frozen=True)
class Laschennageltrag(Nageltrag):
    """Dasselbe durch zwei Laschen aus Holz -- ``waende``: die Lasche und das Holz dazwischen."""

    @property
    def beiwerte(self) -> Beiwerte:
        return HOLZ_HOLZ[self.stift.art, self.stift.bohrung]

    @property
    def mehr(self) -> bool:
        return False

    @property
    def k_dicke(self) -> float:
        """Was bei einer dünnen Lasche bleibt."""
        return min(1.0, self.lagen.t_1 * 1e3 / (TIEFE_VOLL * self.d))

    @property
    def k_tief(self) -> float:
        return min(super().k_tief, self.k_dicke)


def nageltrag_schreiben(p: Protokoll, w: Zwischenwerte, n: Nageltrag, *, d: Wert, l: Wert, t: Wert,
                        waende: Sequence[Wandwerte], eta: Wert) -> Wert:
    """
    Der Widerstand der Nägel einer Stelle mit seiner Herleitung, mit dem Beiwert
    ``eta`` des Holzes; ``t`` ist, was ein Nagel vorher durchquert.
    """
    bohrung, b, werte = n.stift.bohrung, n.beiwerte, waende[n.leichter]
    stelle = bohrung.widerstand
    s = w.laenge("s", "s", n.s * 1e-3)
    p.formel(s, r"@l - @t", {"l": l, "t": t}, titel=T("So tief steckt ein Nagel im Holz"),
             name="Einschlagtiefe eines Nagels")

    dichte = {"r": werte.rho_k} if bohrung.vorgebohrt else {}
    mal = r"\sqrt{@r} \cdot " if bohrung.vorgebohrt else ""
    einheiten = {"d": MM, **({"r": KG_PRO_M3} if bohrung.vorgebohrt else {})}

    def grundwert(kurz: str, symbol: str, zahl: float, beiwert: float, stellen: int, titel: str,
                  name: str) -> Wert:
        wert = w.wert(kurz, symbol, Groesse(zahl, NEWTON), 0)
        p.formel(wert, rf"{beiwert:.{stellen}f} \cdot {mal}\left(@d\right)^{{1.7}}", {**dichte, "d": d},
                 empirisch=einheiten, titel=titel, referenz=stelle, name=name)
        return wert

    stellen = 1 if bohrung.vorgebohrt else 0
    alpha = n.waende[0].alpha
    R = None
    if alpha < 90.0 or b.quer == b.laengs:
        name = ("Widerstand eines vorgebohrten Nagels längs der Faser" if bohrung.vorgebohrt
                else "Widerstand eines Nagels längs der Faser")
        if n.mehr and n.tief < TIEFE_MEHR:
            R = w.wert("R_0", "R_{0,d}", Groesse(n.R_0, NEWTON), 0)
            p.formel(R, rf"\left({b.laengs:.{stellen}f} + {b.mehr - b.laengs:.{stellen}f} \cdot "
                        r"\frac{@s / @d - 9}{3}\right) \cdot " + mal + r"\left(@d\right)^{1.7}",
                     {**dichte, "s": s, "d": d}, empirisch={**einheiten, "s": MM},
                     titel=T("Längs der Faser: mit tiefen Nägeln und dickem Blech mehr"),
                     referenz=stelle, name=name)
        else:
            R = grundwert("R_0", "R_{0,d}", n.R_0, b.mehr if n.mehr else b.laengs, stellen,
                          T("Längs der Faser: ab 12 Durchmessern Tiefe, mit dickem Blech") if n.mehr
                          else T("In jeder Richtung zur Faser gleich") if b.quer == b.laengs
                          else T("Längs der Faser"), name)
    if alpha > 0.0 and b.quer != b.laengs:
        quer = grundwert("R_90", "R_{90,d}", n.R_90, b.quer, stellen, T("Quer zur Faser"),
                         "Widerstand eines vorgebohrten Nagels quer zur Faser" if bohrung.vorgebohrt
                         else "Widerstand eines Nagels quer zur Faser")
        if R is None:
            R = quer
        else:
            schraeg = w.wert("R_alpha", r"R_{\alpha,d}", Groesse(n.R_alpha, NEWTON), 0)
            p.formel(schraeg, r"@l + \left(@q - @l\right) \cdot \frac{@a}{90^{\circ}}",
                     {"l": R, "q": quer, "a": werte.alpha},
                     titel=T("Schräg zur Faser, geradlinig dazwischen"), referenz=stelle,
                     name="Widerstand eines Nagels schräg zur Faser")
            R = schraeg
    k_red = reihe_schreiben(p, w, n.k_red, n.waende[0].n, werte, d)
    zahlen = {"e": eta, "r": k_red, "R": R}
    muster = r"2 \cdot @e \cdot @r \cdot "
    if n.k_tief < 1.0:
        k = w.zahl("k_s", "k_s", n.k_tief)
        lasche = n.k_tief < n.tief / TIEFE_VOLL - 1e-9
        p.formel(k, r"\frac{@s}{9 \cdot @d}", {"s": t if lasche else s, "d": d},
                 titel=(T("Eine Lasche unter 9 Durchmessern Dicke: im Verhältnis weniger") if lasche else
                        T("Weniger als 9 Durchmesser tief: im Verhältnis weniger")),
                 referenz=bohrung.dickentabelle if lasche else stelle,
                 name="Beiwert der Einschlagtiefe")
        zahlen["k"], muster = k, muster + r"@k \cdot "
    ganz = w.kraft("R_d", "R_d", n.R * eta.groesse.si, stellen=2)
    p.formel(ganz, muster + "@R", zahlen,
             titel=T("Widerstand einer Stelle: zwei Nägel, von jeder Seite einer"),
             referenz=REFERENZ_VERBINDUNG, name="Widerstand zweier Nägel an einer Stelle")
    return ganz


#: Der Beiwert des Verschiebungsmoduls ohne Vorbohrung, je ob ein Blech dabei ist (Tabelle 25).
VERSCHIEBUNG = {True: 120.0, False: 60.0}


def verschiebungsmodul(d: float, blech: bool = True) -> float:
    """K_ser längs der Faser je Nagel und Fuge, ohne Vorbohrung, N/mm; ``d`` in mm."""
    return VERSCHIEBUNG[blech] * d ** 1.7


def lochleibung(d: float, rho_k: float, bohrung: Bohrung) -> float:
    """f_h,k längs der Faser, N/mm² (Tabelle 18), ``d`` in mm."""
    return 0.082 * rho_k * ((1.0 - 0.01 * d) if bohrung.vorgebohrt else d ** -0.3)


