"""
opencivil/boeschung/modell.py -- eine Böschung im Schnitt: ihre Schichten und ihr Grundwasser.

VERANTWORTUNG:
Die Böschung, wie sie gezeichnet ist (:class:`Boeschung`): ihre Schichten,
je mit der Linie ihrer Oberkante und ihrem Boden (:class:`Schicht`,
:class:`Boden`), ihr Grundwasserspiegel, auch eine Linie (:class:`Linie`),
der Spiegel nach einer raschen Absenkung, die Gleitkreise von Hand (:class:`Gleitkreis`), die Gleitpolygone von Hand
-- Gleitflächen als Polygonzug, wieder Linien --, die Raster, in denen die
Suche beginnt (:class:`Suchraster`), die Kreise, deren Gleitkörper sie
ausschliesst, die Lasten auf dem Gelände (:class:`Last`), die Wände
(:class:`Wand`) und die Anker (:class:`Anker`). Daraus, was jede
Rechnung an ihr braucht: das Gelände, auch als Linienzug, die Säule der
Schichten über einem Punkt, die Schicht an einem Punkt, die Stellen, an
denen eine Linie knickt, zwei sich kreuzen oder eine Last beginnt oder
endet -- und die Flächen, mit denen das Bild die Schichten füllt.

DIE SCHICHTEN:
Jede Schicht ist eine Linie über die ganze Breite des Schnitts, ihre
Oberkante. Sie reicht von ihrer Linie hinunter bis zur nächsten Linie
darunter, die unterste ohne Ende. Das Gelände ist, was von allen Linien am
höchsten liegt. Eine Reihenfolge der Schichten braucht es so nicht, und
eine Linie darf eine andere kreuzen: wo sie über ihr liegt, liegt auch ihre
Schicht darüber -- so keilt eine Schicht aus.

Eine Linie geht von einem Rand zum anderen, von links oder von rechts
gezeichnet. Senkrecht springen darf sie -- an einer Wand, einer Stufe --,
zurück laufen nicht: einen Überhang rechnet das Werkzeug nicht
(:mod:`~opencivil.boeschung.pruefen`).

DIE RASCHE ABSENKUNG:
Sinkt das Wasser vor einer Böschung rasch, etwa in einem Stausee, bleibt
der Boden gesättigt, und sein Porenwasser fliesst nicht so schnell ab. Der
Spiegel bleibt darum im Hang, wo er vor der Absenkung war, und sinkt nur
dort, wo zuvor Wasser über dem Gelände stand: bis auf das Gelände, oder
bis auf den Spiegel nach der Absenkung, wo dieser noch darüber liegt. So
fällt mit dem Wasser über dem Gelände auch der Porenwasserdruck darunter um
sein Gewicht (:meth:`Boeschung.wasserspiegel`) -- nach Vorgabe, nicht
nachgeschlagen: das Buch nennt die rasche Absenkung als Ursache eines
Porenwasserüberdrucks (Kap. 9.1.4), ohne zu sagen, wie man ihn rechnet; so
gerechnet, liegt er auf der sicheren Seite. Gerechnet wird nur der Zustand
nach der Absenkung; den davor rechnet dieselbe Böschung ohne sie.

LASTEN, WÄNDE UND ANKER:
Eine Last liegt lotrecht und gleichmässig auf dem Gelände, zwischen den x
ihrer Enden, wo immer sie gezeichnet sind -- ständig oder veränderlich.
Eine Wand und ein Anker sind Strecken: die Wand von ihrem Kopf, dem oberen
Ende, zu ihrem Fuss; der Anker von seinem Kopf bis zum Ende seines
Verankerungskörpers. Was sie einem Gleitkörper entgegenhalten, rechnet
:mod:`~opencivil.boeschung.halt`. Was eine Wand wiegt, zählt wie der Boden,
den sie verdrängt -- nach Vorgabe, nicht nachgeschlagen.

KOORDINATEN UND EINHEITEN:
x nach rechts, y nach oben, in m. Raumlasten in kN/m³, Kohäsion und
Scherfestigkeit in kPa, der Reibungswinkel in Grad -- die Einheiten der
Geotechnik; mit ihnen rechnet auch die Suche, ohne Umweg über Grössen.
"""

from __future__ import annotations

import math
from bisect import bisect_left, bisect_right
from dataclasses import dataclass
from functools import cached_property
from itertools import combinations
from typing import Dict, Iterator, List, Optional, Sequence, Tuple

from opencivil.core import ebene
from opencivil.core.ebene import Punkt
from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl
from opencivil.geotechnik.verhalten import Verhalten

#: Wie nah zwei Lagen sein müssen, um gleich zu gelten -- in m, ein Zehntel Millimeter.
TOLERANZ = 1e-4


@dataclass(frozen=True)
class Boden:
    """Was eine Schicht wiegt und trägt -- welche Werte gelten, sagt ihr :attr:`verhalten`."""

    gamma: float
    """Raumlast über dem Grundwasser, feucht, in kN/m³."""

    gamma_g: float
    """Raumlast unter dem Grundwasser, gesättigt, in kN/m³ (Kap. 1.4 des Buches)."""

    verhalten: Verhalten = Verhalten.DRAINIERT
    phi_k: float = 0.0
    """Reibungswinkel, charakteristisch, in Grad -- drainiert."""

    c_k: float = 0.0
    """Kohäsion, charakteristisch, in kPa -- drainiert."""

    s_u: float = 0.0
    """Undrainierte Scherfestigkeit, charakteristisch, in kPa -- undrainiert."""

    name: str = ""
    """
    Der Name des Bodens, eines Materials -- für die Tabelle der Herleitung
    und die Meldungen. Seit 2026-12-18; bis dahin hatte jede Schicht ihre
    Zahlen selbst.
    """


#: Welche Werte eines Bodens gelten, je Verhalten -- für Maske, Prüfung und Herleitung:
#: die Raumlasten und, womit er so trägt (:attr:`Verhalten.festigkeiten`).
WERTE: Dict[Verhalten, Tuple[str, ...]] = {
    v: ("gamma", "gamma_g", *v.festigkeiten) for v in Verhalten}


@dataclass(frozen=True)
class Linie:
    """Eine Linie des Schnitts, wie gezeichnet: Oberkante einer Schicht, Grundwasserspiegel, Gleitpolygon."""

    name: str
    punkte: Tuple[Punkt, ...]

    @cached_property
    def geordnet(self) -> Tuple[Punkt, ...]:
        """Die Punkte von links nach rechts -- umgekehrt, wenn sie von rechts gezeichnet ist."""
        p = self.punkte
        return tuple(reversed(p)) if len(p) >= 2 and p[-1][0] < p[0][0] else tuple(p)

    @cached_property
    def _xs(self) -> Tuple[float, ...]:
        return tuple(x for x, _ in self.geordnet)

    @property
    def x0(self) -> float:
        return self.geordnet[0][0]

    @property
    def x1(self) -> float:
        return self.geordnet[-1][0]

    def ruecklauf(self) -> Optional[Punkt]:
        """Der Punkt, an dem die Linie zurück zu laufen beginnt -- None, wenn nirgends."""
        p = self.geordnet
        return next((a for a, b in zip(p, p[1:]) if b[0] < a[0] - TOLERANZ), None)

    def hoehe(self, x: float, rechts: bool = False) -> Optional[float]:
        """
        Wo die Linie bei ``x`` liegt, in m -- None neben ihr. An einem
        senkrechten Sprung gilt die Seite links von ihm, mit ``rechts`` die
        rechts von ihm. Gilt nur für eine Linie, die nicht zurück läuft.
        """
        xs, p = self._xs, self.geordnet
        if len(p) < 2 or x < xs[0] - TOLERANZ or x > xs[-1] + TOLERANZ:
            return None
        i = bisect_right(xs, x) if rechts else bisect_left(xs, x)
        if i <= 0:
            return p[0][1]
        if i >= len(p):
            return p[-1][1]
        (xa, ya), (xb, yb) = p[i - 1], p[i]
        if xb <= xa:
            return ya
        return ya + (x - xa) / (xb - xa) * (yb - ya)


@dataclass(frozen=True)
class Schicht:
    """Eine Schicht: die Linie ihrer Oberkante, die ihr den Namen gibt, und ihr Boden."""

    linie: Linie
    boden: Boden

    @property
    def name(self) -> str:
        return self.linie.name


@dataclass(frozen=True)
class Gleitkreis:
    """Ein Gleitkreis: sein Mittelpunkt und sein Radius, in m."""

    name: str
    mitte: Punkt
    r: float

    def hoehe(self, x: float) -> float:
        """Wo seine Gleitfläche, der untere Halbkreis, bei ``x`` liegt, in m."""
        (xm, ym), r = self.mitte, self.r
        return ym - math.sqrt(max(0.0, r * r - (x - xm) ** 2))


@dataclass(frozen=True)
class Suchraster:
    """
    Ein Raster von Mittelpunkten mit einem Bereich von Radien: wo die Suche
    nach dem ungünstigsten Gleitkreis beginnt (:mod:`~opencivil.boeschung.suche`).
    Gezeichnet als Viereck, meist ein Rechteck; die Mittelpunkte teilen es
    gleichmässig, die Ecken mitgezählt -- ist nur einer verlangt, liegt er in
    der Mitte, ebenso ein einziger Radius.
    """

    name: str
    ecken: Tuple[Punkt, ...]
    """Die Ecken des Vierecks, der Reihe nach -- vier, sonst meldet die Prüfung."""

    n_x: int
    """Wie viele Mittelpunkte längs der Seiten, die waagrechter liegen."""

    n_y: int
    """Wie viele längs der anderen beiden."""

    r_min: float
    r_max: float
    """Der Bereich der Radien, in m."""

    n_r: int
    """Wie viele Radien je Mittelpunkt, r_min und r_max mitgezählt."""

    t_min: float = 0.0
    """Wie tief ein Gleitkörper mindestens reicht, damit er in der Suche zählt, in m."""

    suchen: bool = True
    """Ob die Suche vom ungünstigsten Kreis des Rasters aus weitergeht."""

    polygon: bool = True
    """Ob vom gefundenen Kreis aus ein ungünstigeres Gleitpolygon gesucht wird."""

    @property
    def polygonfall(self) -> str:
        """Wie das Gleitpolygon heisst, das seine Suche findet -- im Nachweis ein eigener Fall."""
        return T("{self.name}, Polygon", self=self)

    def mittelpunkte(self) -> List[List[Punkt]]:
        """
        Die Mittelpunkte, Reihe um Reihe: ``[j][i]``, i längs der Seiten, die
        waagrechter liegen -- bilinear zwischen den Ecken, so dass auch ein
        schiefes Viereck sein Raster hat.
        """
        a, b, c, d = self.ecken
        if _steiler((b[0] - a[0], b[1] - a[1]), (d[0] - a[0], d[1] - a[1])):
            b, d = d, b
        n_i, n_j = self.n_x, self.n_y
        return [[_bilinear(a, b, c, d, s, t) for s in _teilung(n_i)] for t in _teilung(n_j)]

    def radien(self) -> List[float]:
        """Die Radien je Mittelpunkt, aufsteigend, in m."""
        return [self.r_min + (self.r_max - self.r_min) * s for s in _teilung(self.n_r)]


def _teilung(n: int) -> List[float]:
    """n Stellen von 0 bis 1, beide Enden mitgezählt -- eine allein in der Mitte."""
    return [i / (n - 1) for i in range(n)] if n > 1 else [0.5]


def _steiler(u: Punkt, v: Punkt) -> bool:
    """Ob die Richtung u steiler liegt als v."""
    return abs(u[0]) * math.hypot(*v) < abs(v[0]) * math.hypot(*u)


def _bilinear(a: Punkt, b: Punkt, c: Punkt, d: Punkt, s: float, t: float) -> Punkt:
    """Der Punkt bei (s, t) im Viereck a, b, c, d: s von a nach b, t von a nach d."""
    return tuple((1 - s) * (1 - t) * pa + s * (1 - t) * pb + s * t * pc + (1 - s) * t * pd
                 for pa, pb, pc, pd in zip(a, b, c, d))


@dataclass(frozen=True)
class Flaeche:
    """Ein Stück einer Schicht im Bild: ein Viereck in einem Streifen des Schnitts."""

    schicht: str
    ecken: Tuple[Punkt, ...]


class Boeschungsart(Wahl):
    """
    Wie eine Böschung beschrieben ist: gezeichnet, im Schnitt mit allem, was
    dazugehört, oder als unendlich lange Böschung, ein Hang aus einer Neigung
    und einer Tiefe (:mod:`~opencivil.boeschung.unendlich`).
    """

    BELIEBIG = "beliebig"
    UNENDLICH = "unendlich"

    @property
    def beschriftung(self) -> str:
        return {Boeschungsart.BELIEBIG: T("beliebig"), Boeschungsart.UNENDLICH: T("unendlich lang")}[self]

    @property
    def erklaerung(self) -> str:
        return {Boeschungsart.BELIEBIG: T("Im Schnitt gezeichnet: Schichten, Wasser, Gleitkreise "
                                          "und Gleitpolygone, Suchraster, Lasten, Wände und Anker"),
                Boeschungsart.UNENDLICH: T("Ein Hang, der sich ohne Ende gleich fortsetzt: eine "
                                           "Neigung, eine Gleitfläche parallel dazu und ein Boden – "
                                           "eine Lamelle genügt")}[self]


class Lastart(Wahl):
    """Wie lange eine Last auf dem Gelände liegt -- und so, wie sie zählt."""

    STAENDIG = "staendig"
    VERAENDERLICH = "veraenderlich"

    @property
    def beschriftung(self) -> str:
        return {Lastart.STAENDIG: T("ständig"), Lastart.VERAENDERLICH: T("veränderlich")}[self]

    @property
    def erklaerung(self) -> str:
        return {Lastart.STAENDIG: T("Liegt immer, etwa eine Aufschüttung: zählt 1.0-fach wie das "
                                    "Gewicht des Bodens"),
                Lastart.VERAENDERLICH: T("Liegt nicht immer, etwa Verkehr: zählt γ_Q-fach – oder "
                                         "gar nicht, wo der Gleitkörper ohne sie ungünstiger "
                                         "ist")}[self]


@dataclass(frozen=True)
class Last:
    """Eine Last auf dem Gelände: lotrecht, gleichmässig von x0 bis x1, je m² Grundriss."""

    name: str
    x0: float
    x1: float
    q: float
    """In kPa."""

    art: Lastart = Lastart.VERAENDERLICH

    @property
    def veraenderlich(self) -> bool:
        return self.art is Lastart.VERAENDERLICH

    def auf(self, a: float, b: float) -> float:
        """Was von ihr auf dem Stück des Geländes von ``a`` bis ``b`` liegt, in kN/m."""
        return self.q * max(0.0, min(b, self.x1) - max(a, self.x0))


class Wandwiderstand(Wahl):
    """Woher der Widerstand einer Wand gegen einen Gleitkörper kommt."""

    GERECHNET = "gerechnet"
    VON_HAND = "von_hand"

    @property
    def beschriftung(self) -> str:
        return {Wandwiderstand.GERECHNET: T("gerechnet"), Wandwiderstand.VON_HAND: T("von Hand")}[self]

    @property
    def erklaerung(self) -> str:
        return {Wandwiderstand.GERECHNET: T("Als Dübel unter der Gleitfläche, wie ein Pfahl quer "
                                            "zu seiner Achse: aus dem Erdwiderstand und dem "
                                            "Biegewiderstand M_Rd, höchstens V_Rd"),
                Wandwiderstand.VON_HAND: T("Was sie einem Gleitkörper entgegenhält, den sie "
                                           "kreuzt, je Meter eingegeben")}[self]


#: Welche Werte einer Wand gelten, je Widerstand -- für Maske und Herleitung.
WANDWERTE: Dict[Wandwiderstand, Tuple[str, ...]] = {
    Wandwiderstand.GERECHNET: ("M_Rd", "V_Rd"),
    Wandwiderstand.VON_HAND: ("R_d",),
}


@dataclass(frozen=True)
class Wand:
    """
    Eine Wand, etwa ein Baugrubenabschluss: eine Strecke von ihrem Kopf, dem
    oberen Ende, zu ihrem Fuss -- je Meter gerechnet.
    """

    name: str
    kopf: Punkt
    fuss: Punkt
    widerstand: Wandwiderstand = Wandwiderstand.GERECHNET
    M_Rd: float = 0.0
    """Ihr Biegewiderstand, in kNm/m -- gerechnet."""

    V_Rd: float = 0.0
    """Ihr Querkraftwiderstand, in kN/m -- gerechnet."""

    R_d: float = 0.0
    """Was sie hält, in kN/m -- von Hand."""

    @property
    def laenge(self) -> float:
        """Wie lang sie ist, vom Kopf bis zum Fuss, in m."""
        return math.dist(self.kopf, self.fuss)


@dataclass(frozen=True)
class Anker:
    """
    Ein vorgespannter Anker: eine Strecke von seinem Kopf bis zum Ende seines
    Verankerungskörpers, so gezeichnet -- dieser ist ihr letztes Stück, l_v lang.
    """

    name: str
    kopf: Punkt
    ende: Punkt
    P_0: float
    """Die Festsetzkraft, in kN."""

    gamma_A: float
    """Der Ankerkraftbeiwert."""

    R_k: float
    """Sein Tragwiderstand, charakteristisch, in kN -- der kleinere von innerem und äusserem."""

    gamma_M: float
    abstand: float
    """Wie weit die Anker einer Reihe auseinander liegen, quer zum Schnitt, in m."""

    l_v: float
    """Die Länge seines Verankerungskörpers, in m."""

    @property
    def laenge(self) -> float:
        """Wie lang er ist, vom Kopf bis zum Ende, in m."""
        return math.dist(self.kopf, self.ende)

    @property
    def ueberlastet(self) -> bool:
        """Ob γ_A · P_0 mehr ist als R_k / γ_M -- Gl. (60) verlangt es nicht mehr."""
        return self.gamma_A * self.P_0 > self.R_k / self.gamma_M

    @property
    def R_d(self) -> float:
        """Was er hält, in kN: γ_A · P_0, höchstens R_k / γ_M -- siehe :mod:`~opencivil.boeschung.halt`."""
        return min(self.gamma_A * self.P_0, self.R_k / self.gamma_M)

    @property
    def je_meter(self) -> float:
        """Was er hält, je Meter Böschung, in kN/m."""
        return self.R_d / self.abstand


@dataclass(frozen=True)
class Boeschung:
    """Die Böschung im Schnitt: ihre Schichten und ihr Grundwasser, wie gezeichnet."""

    schichten: Tuple[Schicht, ...] = ()
    grundwasser: Tuple[Linie, ...] = ()
    """Der Grundwasserspiegel -- einer, oder keiner; mehr meldet die Prüfung."""

    gleitkreise: Tuple[Gleitkreis, ...] = ()
    """Die Gleitkreise von Hand, die nachgewiesen werden."""

    raster: Tuple[Suchraster, ...] = ()
    ausschluesse: Tuple[Gleitkreis, ...] = ()
    """
    Die Kreise, deren Gleitkörper die Suche ausschliesst: jeder Gleitkörper,
    der zur Hälfte oder mehr in einem von ihnen liegt, fällt weg.
    """

    polygone: Tuple[Linie, ...] = ()
    """Die Gleitpolygone von Hand, die nachgewiesen werden: Gleitflächen als Polygonzug."""

    lasten: Tuple[Last, ...] = ()
    waende: Tuple[Wand, ...] = ()
    anker: Tuple[Anker, ...] = ()
    absenkung: Tuple[Linie, ...] = ()
    """Der Spiegel nach einer raschen Absenkung -- einer, oder keiner; nur mit Grundwasserspiegel."""

    @property
    def mit_kreisen(self) -> bool:
        """Ob ein Kreis nachgewiesen wird: von Hand oder von einem Suchraster gefunden."""
        return bool(self.gleitkreise or self.raster)

    @property
    def mit_polygonen(self) -> bool:
        """Ob ein Gleitpolygon nachgewiesen wird: von Hand oder von einem Suchraster gefunden."""
        return bool(self.polygone) or any(r.polygon for r in self.raster)

    @property
    def mit_veraenderlichen(self) -> bool:
        """Ob eine veränderliche Last auf dem Gelände liegt: dann rechnet jeder Gleitkörper auch ohne sie."""
        return any(l.veraenderlich for l in self.lasten)

    @property
    def breite(self) -> Optional[Tuple[float, float]]:
        """Von wo bis wo der Schnitt reicht, in m: so weit wie die Schichten -- None ohne."""
        linien = [s.linie for s in self.schichten if len(s.linie.punkte) >= 2]
        if not linien:
            return None
        return min(li.x0 for li in linien), max(li.x1 for li in linien)

    def hoehen(self, x: float, rechts: bool = False) -> List[Tuple[float, Schicht]]:
        """Wo die Linien der Schichten bei ``x`` liegen, von oben nach unten, je mit Schicht."""
        liste = [(h, s) for s in self.schichten if (h := s.linie.hoehe(x, rechts)) is not None]
        liste.sort(key=lambda e: -e[0])
        return liste

    def gelaende(self, x: float, rechts: bool = False) -> Optional[float]:
        """Wo das Gelände bei ``x`` liegt: die höchste Linie dort -- None neben dem Schnitt."""
        h = self.hoehen(x, rechts)
        return h[0][0] if h else None

    def wasserspiegel(self, x: float) -> Optional[float]:
        """
        Wo das Grundwasser bei ``x`` steht, wie es zählt, in m -- None ohne
        Grundwasserspiegel. Nach einer raschen Absenkung bleibt es, wo es
        war, ausser wo es über dem Gelände stand: dort sinkt es bis auf das
        Gelände, höchstens bis auf den Spiegel nach der Absenkung -- siehe
        Dateikopf.
        """
        if not self.grundwasser:
            return None
        vorher = self.grundwasser[0].hoehe(x)
        nachher = self.absenkung[0].hoehe(x) if self.absenkung else None
        gelaende = self.gelaende(x)
        if None in (vorher, nachher, gelaende):
            return vorher
        return min(vorher, max(nachher, gelaende))

    @cached_property
    def gelaendelinie(self) -> Tuple[Punkt, ...]:
        """
        Das Gelände als Linienzug von Rand zu Rand: ein Punkt an jeder Stelle,
        an der eine Linie knickt oder zwei sich kreuzen, zwei übereinander, wo
        es senkrecht springt. Leer ohne Schicht.
        """
        breite = self.breite
        if breite is None:
            return ()
        xs = {x for s in self.schichten for x, _ in s.linie.punkte}
        xs |= set(kreuzungen([s.linie for s in self.schichten])) | set(breite)
        punkte: List[Punkt] = []
        for x in sorted(x for x in xs if breite[0] <= x <= breite[1]):
            links, rechts = self.gelaende(x), self.gelaende(x, rechts=True)
            punkte.append((x, links))
            if abs(rechts - links) > TOLERANZ:
                punkte.append((x, rechts))
        return tuple(punkte)

    @cached_property
    def stellen(self) -> Tuple[float, ...]:
        """
        Wo eine Linie knickt oder zwei sich kreuzen, Schichten, Grundwasser
        und Absenkung, und wo eine Last beginnt oder endet: x jeder solchen
        Stelle, in m, aufsteigend -- zwischen zwei von ihnen ist jede Linie
        gerade, auch der Spiegel, wie er zählt, und die Last gleich.
        """
        linien = [s.linie for s in self.schichten] + list(self.grundwasser) + list(self.absenkung)
        xs = {x for li in linien for x, _ in li.punkte} | set(kreuzungen(linien))
        xs |= {x for l in self.lasten for x in (l.x0, l.x1)}
        return tuple(sorted(xs))

    def schicht_bei(self, x: float, y: float) -> Optional[Schicht]:
        """Die Schicht am Punkt (x, y): die der nächsten Linie darüber -- None über dem Gelände."""
        darueber = [s for h, s in self.hoehen(x) if h >= y - TOLERANZ]
        return darueber[-1] if darueber else None

    def saeule(self, x: float, unten: float,
               rechts: bool = False) -> List[Tuple[Schicht, float, float]]:
        """
        Die Schichten über dem Punkt (x, unten), vom Gelände hinab: je
        Schicht, von welcher Höhe bis zu welcher sie dort reicht, in m. Leer,
        wenn der Punkt über dem Gelände liegt.
        """
        h = self.hoehen(x, rechts)
        teile = []
        for i, (oben, s) in enumerate(h):
            if oben <= unten:
                break
            bis = max(h[i + 1][0], unten) if i + 1 < len(h) else unten
            if oben > bis:
                teile.append((s, oben, bis))
        return teile

    def flaechen(self, unten: float) -> List[Flaeche]:
        """
        Die Flächen der Schichten für das Bild, bis ``unten`` hinab: der
        Schnitt in Streifen zwischen allen Knicken und Kreuzungen der Linien,
        in jedem je Schicht ein Viereck von ihrer Linie bis zur nächsten
        darunter -- so wie :meth:`schicht_bei` sie sieht.
        """
        breite = self.breite
        if breite is None:
            return []
        stellen = {x for s in self.schichten for x, _ in s.linie.punkte}
        stellen |= set(kreuzungen([s.linie for s in self.schichten]))
        xs = sorted(x for x in stellen | set(breite) if breite[0] <= x <= breite[1])
        flaechen = []
        for xa, xb in zip(xs, xs[1:]):
            if xb - xa < TOLERANZ:
                continue
            reihe = [s.linie for _, s in self.hoehen((xa + xb) / 2)]
            for i, linie in enumerate(reihe):
                darunter = reihe[i + 1] if i + 1 < len(reihe) else None
                ya, yb = linie.hoehe(xa, rechts=True), linie.hoehe(xb)
                ua, ub = ((darunter.hoehe(xa, rechts=True), darunter.hoehe(xb)) if darunter
                          else (unten, unten))
                if None in (ya, yb, ua, ub) or (ya - ua) + (yb - ub) <= TOLERANZ:
                    continue
                flaechen.append(Flaeche(linie.name, ((xa, ya), (xb, yb), (xb, ub), (xa, ua))))
        return flaechen


def kreuzungen(linien: Sequence[Linie], mit: Optional[Linie] = None) -> Iterator[float]:
    """
    Wo sich zwei der Linien kreuzen: x jeder Kreuzung, in m -- mit ``mit``
    nur, wo diese eine Linie eine von ihnen kreuzt.
    """
    paare = combinations(linien, 2) if mit is None else ((mit, li) for li in linien)
    for l1, l2 in paare:
        for a, b in zip(l1.geordnet, l1.geordnet[1:]):
            for c, d in zip(l2.geordnet, l2.geordnet[1:]):
                x = _kreuzung(a, b, c, d)
                if x is not None:
                    yield x


def _kreuzung(a: Punkt, b: Punkt, c: Punkt, d: Punkt) -> Optional[float]:
    """
    x des Punktes, in dem sich die Strecken a–b und c–d kreuzen -- None,
    wenn nicht (:func:`ebene.kreuzung`).
    """
    anteile = ebene.kreuzung(a, b, c, d)
    if anteile is None or not all(0.0 <= t <= 1.0 for t in anteile):
        return None
    return a[0] + anteile[0] * (b[0] - a[0])
