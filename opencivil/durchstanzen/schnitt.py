"""
opencivil/durchstanzen/schnitt.py -- der Nachweisschnitt um die gestützte Fläche.

VERANTWORTUNG:
Aus der gestützten Fläche -- einer Stütze oder dem Ende oder der Ecke einer
Wand --, ihrer Lage in der Platte, den Aussparungen und dem Abstand des
Schnitts der Nachweisschnitt nach SIA 262:2025, 4.3.6.2.2 und 4.3.6.2.3:
welche Teile von ihm zählen, seine wirksame Länge u, die Fläche, die er
umschliesst, und der Schwerpunkt seiner zählenden Teile. Mit der Fläche
zieht der Nachweis die Lasten darin ab (4.3.6.2.6) und rechnet ``b`` für k_e
(4.3.6.2.4), mit dem Schwerpunkt die Exzentrizität e_u. Die Abminderung für
Momente selbst, k_e, ist Sache des Nachweises.

DER SCHNITT (Figur 22):
Im Abstand ``a`` um die gestützte Fläche -- ``d_v/2``, beim äusseren Schnitt
``d_v,out/2`` --, um ihre konvexe Hülle: bei konkaver Geometrie ist der
Umfang zu minimieren (Figur 22c). Eine Stütze ist ein konvexer Kern mit
einem Radius (:class:`Stuetzenflaeche`): ein Rechteck hat den Radius null,
eine Rundstütze einen Punkt als Kern. Ihr Schnitt besteht aus Strecken
parallel zu den Seiten des Kerns und Bögen um seine Ecken (:func:`rundum`).
An einem Wandende und einer Wandecke läuft er um das Ende bzw. um die
äussere Ecke (Figur 23b und c).

WAS NICHT ZÄHLT (Figur 23), kumulativ:

- An grossen gestützten Flächen zählt von einer geraden Strecke des Schnitts
  nur, was höchstens 1.5·d_v von einer Ecke entfernt liegt (Figur 23a bis c).
  Eine Strecke weiss darum, wie weit sie von jedem Ende her zählt
  (:class:`Strecke`); wo eine Wand weiterläuft, zählt sie von dort her nicht.
- Am Plattenrand endet der Schnitt, wenn er dadurch kürzer wird (Figur
  22d). Gerechnet werden die möglichen Schnitte -- der geschlossene und die,
  die zu einem oder zu beiden Rändern laufen --, und es gilt der kürzeste
  (:func:`nachweisschnitt`). Was ausserhalb der Platte liegt, zählt nie.
- Hinter einer Aussparung, die näher als 5·d_v am Schnitt liegt, zählt nicht,
  was zwischen den beiden Strahlen von der Stützenachse an ihr vorbei liegt
  (Figur 23d).

GERECHNET:
Mit Teilstücken von höchstens :data:`TEILSTUECK`, dazu geteilt an jeder
Grenze: wo das Zählen neben einer Ecke aufhört, an jedem Plattenrand und an
den beiden Strahlen, die einen Schatten begrenzen. Jedes Teilstück liegt so
ganz auf einer Seite jeder Grenze und zählt ganz oder gar nicht, je nach
seiner Mitte. Die Länge u ist damit genau, auch wo Rand, Ecke und Aussparung
zusammentreffen, und kein Fall braucht eine eigene Formel. Bis 2026-12-11
zählte am Plattenrand und hinter einer Aussparung ein Teilstück von 1 mm
ganz oder gar nicht, je Grenze bis 0.5 mm zu viel oder zu wenig.

Ist gesagt, wessen d an einem Punkt gilt (``stelle`` in :func:`auswerten`),
teilt der Schnitt auch an der Grenze zweier Dicken: gesucht durch Halbieren
(:func:`_wechsel`), weil nur ``stelle`` weiss, wo sie liegt -- ein Bereich,
der auf der Gegenseite dicker ist, gilt erst d/2 innerhalb seines Rands. Bis 2026-12-11
entschied dort die Mitte eines Teilstücks, auf 0.5 mm genau.

EINHEITEN:
m und rad.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any, Callable, Iterable, Iterator, List, Optional, Sequence, Tuple, Union

from opencivil.core import ebene
from opencivil.core.ebene import (
    Punkt, abstand_zur_strecke, flaeche, gegen_uhrzeiger, konvexe_huelle, naechster_auf_strecke,
)
from opencivil.core.einheiten import groesstes
from opencivil.querschnitt.geometrie import TOLERANZ

#: Wie lang ein Teilstück des Schnitts höchstens ist, in m.
TEILSTUECK = 1e-3

#: In so viele Teilstücke zerfällt ein Stück höchstens: ab 50 m werden sie länger,
#: sonst rechnete ein Tippfehler in einem Mass Minuten.
HOECHSTENS_TEILE = 50_000

#: Wie genau :func:`_wechsel` die Grenze zweier Dicken auf dem Schnitt sucht, in m.
WECHSEL_GENAU = 1e-12

#: In wie viele Schritte ein Viertelkreis zerfällt, wo eine Fläche gerechnet wird.
FEIN = 64

#: Wie weit von einer Ecke eine gerade Strecke des Schnitts zählt, in d_v
#: (SIA 262:2025, 4.3.6.2.3, Figur 23a bis c).
ECKENBEREICH = 1.5

#: Wie nahe eine Aussparung dem Schnitt sein muss, damit sie ihn mindert, in
#: d_v (SIA 262:2025, 4.3.6.2.3, Figur 23d).
AUSSPARUNGSABSTAND = 5.0


# ===========================================================================
# Die Stücke des Schnitts
# ===========================================================================


#: Ein Teilstück des Schnitts: Anfang, Ende, ob es zählt, und seine Länge.
Teilstueck = Tuple[Punkt, Punkt, bool, float]


@dataclass(frozen=True)
class Strecke:
    """
    Ein gerades Stück des Schnitts, von ``a`` nach ``b``. Es zählt, was
    höchstens ``zaehlt_a`` von ``a`` oder ``zaehlt_b`` von ``b`` entfernt
    liegt: neben einer Ecke 1.5·d_v (Figur 23), wo eine Wand weiterläuft
    null, sonst unbegrenzt.
    """

    a: Punkt
    b: Punkt
    zaehlt_a: float = math.inf
    zaehlt_b: float = math.inf

    @property
    def laenge(self) -> float:
        return math.dist(self.a, self.b)

    def zaehlt_bei(self, s: float, L: Optional[float] = None) -> bool:
        """Ob die Strecke ``s`` von ``a`` her zählt -- ``L`` ihre Länge, wo sie schon bekannt ist."""
        return s <= self.zaehlt_a or (self.laenge if L is None else L) - s <= self.zaehlt_b

    def bei(self, s: float) -> Punkt:
        """Der Punkt ``s`` von ``a`` her."""
        L = self.laenge
        return _auf(self.a, self.b, s / L if L else 0.0)

    def kreuzungen(self, n: Punkt, c: float) -> List[float]:
        """
        Wo die Strecke die Gerade ``n · p = c`` kreuzt, von ``a`` her -- wo sie
        sie nur berührt, nirgends.
        """
        fa = n[0] * self.a[0] + n[1] * self.a[1] - c
        fb = n[0] * self.b[0] + n[1] * self.b[1] - c
        return [self.laenge * fa / (fa - fb)] if fa * fb < 0.0 else []

    def teile(self, grenzen: Iterable[float] = ()) -> Iterator[Teilstueck]:
        """
        Die Teilstücke, je mit Anfang, Ende, ob es neben einer Ecke liegt und
        darum zählt, und seiner Länge -- geteilt auch, wo das Zählen neben
        einer Ecke aufhört, und an den ``grenzen``, von ``a`` her: neben einer
        Ecke zählen genau 1.5·d_v. Bis 2026-12-10 zählte ein Teilstück dort
        ganz oder gar nicht, und am Wandende war der Schnitt 0.6 mm länger als
        seine Formel.
        """
        L = self.laenge
        for s0, s1 in _paare(L, (self.zaehlt_a, L - self.zaehlt_b, *grenzen)):
            yield (_auf(self.a, self.b, s0 / L), _auf(self.a, self.b, s1 / L),
                   self.zaehlt_bei(0.5 * (s0 + s1), L), s1 - s0)

    def punkte(self) -> List[Punkt]:
        return [self.a, self.b]


@dataclass(frozen=True)
class Bogen:
    """Ein Kreisbogen um ``mitte``, gegen den Uhrzeigersinn von ``von`` bis ``bis`` (rad)."""

    mitte: Punkt
    radius: float
    von: float
    bis: float

    @property
    def laenge(self) -> float:
        return self.radius * (self.bis - self.von)

    def punkt(self, winkel: float) -> Punkt:
        return (self.mitte[0] + self.radius * math.cos(winkel),
                self.mitte[1] + self.radius * math.sin(winkel))

    def bei(self, s: float) -> Punkt:
        """Der Punkt ``s`` längs des Bogens von ``von`` her."""
        return self.punkt(self.von + s / self.radius)

    def kreuzungen(self, n: Punkt, c: float) -> List[float]:
        """Wo der Bogen die Gerade ``n · p = c`` kreuzt, längs des Bogens von ``von`` her."""
        rest = c - n[0] * self.mitte[0] - n[1] * self.mitte[1]
        r = self.radius * math.hypot(n[0], n[1])
        if abs(rest) >= r:
            return []
        richtung, halb = math.atan2(n[1], n[0]), math.acos(rest / r)
        winkel = ((richtung + vz * halb - self.von) % (2.0 * math.pi) for vz in (1.0, -1.0))
        return [self.radius * w for w in winkel if 0.0 < w < self.bis - self.von]

    def teile(self, grenzen: Iterable[float] = ()) -> Iterator[Teilstueck]:
        """
        Die Sehnen des Bogens, geteilt auch an den ``grenzen``, längs des
        Bogens von ``von`` her -- jede zählt mit der Länge ihres Bogens, nicht
        ihrer eigenen.
        """
        for s0, s1 in _paare(self.laenge, grenzen):
            yield self.bei(s0), self.bei(s1), True, s1 - s0

    def punkte(self, schritte: int = 16) -> List[Punkt]:
        n = max(1, math.ceil(schritte * (self.bis - self.von) / (math.pi / 2)))
        return [self.punkt(self.von + (self.bis - self.von) * i / n) for i in range(n + 1)]


Stueck = Union[Strecke, Bogen]


def _auf(a: Punkt, b: Punkt, t: float) -> Punkt:
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def _paare(laenge: float, grenzen: Iterable[float]) -> List[Tuple[float, float]]:
    """
    Die Teilstücke eines Stücks der Länge ``laenge``, je von--bis: höchstens
    :data:`TEILSTUECK` lang, bis :data:`HOECHSTENS_TEILE` reichen, und an jeder
    Grenze dazwischen geteilt, damit jedes ganz auf einer Seite jeder Grenze
    liegt.
    """
    n = max(1, min(HOECHSTENS_TEILE, math.ceil(laenge / TEILSTUECK)))
    stellen = sorted({laenge * i / n for i in range(n + 1)}
                     | {s for s in grenzen if 0.0 < s < laenge})
    return list(zip(stellen, stellen[1:]))


def zaehlt_bei(stuecke: Sequence[Stueck], p: Punkt) -> bool:
    """
    Ob der Schnitt dort zählt, wo er ``p`` am nächsten kommt: auf einer
    Strecke nach ihrer Eckenregel (Figur 23), auf einem Bogen immer.
    """
    naechst, zaehlt = math.inf, True
    for st in stuecke:
        if isinstance(st, Strecke):
            q = naechster_auf_strecke(p, st.a, st.b)
            abstand, hier = math.dist(p, q), st.zaehlt_bei(math.dist(st.a, q))
        else:
            w = (math.atan2(p[1] - st.mitte[1], p[0] - st.mitte[0]) - st.von) % (2.0 * math.pi)
            abstand = (abs(math.dist(p, st.mitte) - st.radius) if w <= st.bis - st.von
                       else min(math.dist(p, st.punkt(st.von)), math.dist(p, st.punkt(st.bis))))
            hier = True
        if abstand < naechst:
            naechst, zaehlt = abstand, hier
    return zaehlt


@dataclass(frozen=True)
class Halbebene:
    """Die Seite einer Geraden, auf der die Platte liegt: ``n · p <= c``."""

    n: Punkt
    c: float

    def enthaelt(self, p: Punkt) -> bool:
        return self.n[0] * p[0] + self.n[1] * p[1] <= self.c + TOLERANZ


# ===========================================================================
# Die gestützte Fläche
# ===========================================================================


@dataclass(frozen=True)
class Stuetzenflaeche:
    """
    Eine Stütze: ein konvexer Kern -- Polygon gegen den Uhrzeigersinn, Strecke
    oder Punkt -- mit einem Radius darum. Ein Rechteck ist sein eigener Kern
    mit Radius null; eine Rundstütze ein Punkt mit dem halben Durchmesser.
    """

    kern: Tuple[Punkt, ...]
    radius: float = 0.0

    @property
    def achse(self) -> Punkt:
        """
        Die Stützenachse: der Schwerpunkt des Kerns -- eines Punkts er
        selbst, einer Strecke ihre Mitte.
        """
        return ebene.schwerpunkt(self.kern, TOLERANZ)

    def umriss(self, schritte: int = 16) -> List[Punkt]:
        """Der Umriss der Stütze als Polygon -- fürs Bild und für Prüfungen."""
        return _polygon(rundum(self.kern, self.radius), schritte)

    def grenzen(self) -> Tuple[float, float, float, float]:
        """``(x_min, y_min, x_max, y_max)`` der Stütze."""
        xs = [p[0] for p in self.kern]
        ys = [p[1] for p in self.kern]
        r = self.radius
        return min(xs) - r, min(ys) - r, max(xs) + r, max(ys) + r


def rundum(kern: Sequence[Punkt], radius: float,
           zaehlt: Callable[[Punkt, Punkt], Tuple[float, float]] = lambda p, q: (math.inf, math.inf),
           ) -> List[Stueck]:
    """
    Der Rand des Kerns, um ``radius`` nach aussen gerückt: je Seite eine
    Strecke, je Ecke ein Bogen, gegen den Uhrzeigersinn. Ein Punkt gibt einen
    Kreis, eine Strecke zwei Strecken und zwei Halbkreise. ``zaehlt`` sagt je
    Seite ``p → q`` des Kerns, wie weit ihre Strecke von jedem Ende her zählt.
    """
    kern = list(kern)
    if len(kern) == 1:
        return [Bogen(kern[0], radius, 0.0, 2.0 * math.pi)]
    stuecke: List[Stueck] = []
    n = len(kern)
    for i in range(n):
        p, q, r = kern[i], kern[(i + 1) % n], kern[(i + 2) % n]
        n1, n2 = _normale(p, q), _normale(q, r)
        za, zb = zaehlt(p, q)
        stuecke.append(Strecke((p[0] + radius * n1[0], p[1] + radius * n1[1]),
                               (q[0] + radius * n1[0], q[1] + radius * n1[1]), za, zb))
        von = math.atan2(n1[1], n1[0])
        bis = math.atan2(n2[1], n2[0])
        while bis < von - 1e-12:
            bis += 2.0 * math.pi
        if bis - von > 1e-12:
            stuecke.append(Bogen(q, radius, von, bis))
    return stuecke


def _normale(p: Punkt, q: Punkt) -> Punkt:
    """Die Normale der Seite ``p → q`` nach aussen, für ein Polygon gegen den Uhrzeigersinn."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    return (dy / L, -dx / L)


def _polygon(stuecke: Sequence[Stueck], schritte: int = 16) -> List[Punkt]:
    """Die Stücke als geschlossenes Polygon -- die Endpunkte, Bögen in feinen Schritten."""
    punkte: List[Punkt] = []
    for s in stuecke:
        neu = s.punkte(schritte) if isinstance(s, Bogen) else s.punkte()
        for q in neu:
            if not punkte or math.dist(punkte[-1], q) > 1e-12:
                punkte.append(q)
    if len(punkte) > 1 and math.dist(punkte[0], punkte[-1]) <= 1e-12:
        punkte.pop()
    return punkte


# ===========================================================================
# Die Kandidaten: der geschlossene Schnitt und die zum Rand
# ===========================================================================


@dataclass(frozen=True)
class Kandidat:
    """
    Ein möglicher Schnitt: seine Stücke, die Platte, in der er gilt, das
    Polygon der Fläche, die er umschliesst, und wie er heisst.
    """

    name: str
    stuecke: Tuple[Stueck, ...]
    platte: Tuple[Halbebene, ...]
    umschlossen: Tuple[Punkt, ...]
    raender: int = 0
    """Zu wie vielen Plattenrändern er läuft."""


def kandidaten_stuetze(stuetze: Stuetzenflaeche, abstand: float, eckenbereich: float,
                       raender: Sequence[Halbebene] = (), *,
                       nur_geschlossen: bool = False) -> List[Kandidat]:
    """
    Die möglichen Schnitte um eine Stütze im Abstand ``abstand``: der
    geschlossene und, je Teilmenge der Plattenränder, der Schnitt, der zu
    diesen Rändern läuft (Figur 22d); mit ``nur_geschlossen`` nur der
    geschlossene. Zum Rand verlängert wird der Kern: er reicht dann bis
    über den Rand hinaus, und was jenseits liegt, zählt nicht.

    Eine Strecke entlang einer Seite der Stütze zählt ``eckenbereich`` von
    jeder Ecke her (1.5·d_v, Figur 23a); eine, die zum Rand läuft, ganz --
    am freien Rand ballt sich keine Querkraft.
    """
    R = stuetze.radius + abstand
    raender = tuple(raender)
    eigene = set(stuetze.kern)

    def zaehlt(p: Punkt, q: Punkt) -> Tuple[float, float]:
        if p in eigene and q in eigene:
            return eckenbereich, eckenbereich
        return math.inf, math.inf

    ergebnis: List[Kandidat] = []
    teilmengen = [()] + [tuple(r for j, r in enumerate(raender) if maske & (1 << j))
                         for maske in range(1, 1 << len(raender)) if not nur_geschlossen]
    for zum_rand in teilmengen:
        kern = list(stuetze.kern)
        for h in zum_rand:
            # Der Kern rückt weit über den Rand hinaus: was jenseits liegt,
            # zählt nicht, und so kommt kein Bogen mehr in die Platte.
            weit = _abstand_zum_rand(stuetze, h) + R + 1.0
            kern = kern + [(p[0] + weit * h.n[0], p[1] + weit * h.n[1]) for p in kern]
        stuecke = rundum(konvexe_huelle(kern), R, zaehlt)
        name = ("geschlossen" if not zum_rand
                else "zum Rand" if len(zum_rand) == 1 else "zu beiden Rändern")
        umschlossen = _abschneiden(_polygon(stuecke, FEIN), raender)
        ergebnis.append(Kandidat(name, tuple(stuecke), raender, tuple(umschlossen),
                                 len(zum_rand)))
    return ergebnis


def _abstand_zum_rand(stuetze: Stuetzenflaeche, h: Halbebene) -> float:
    """Wie weit die Stütze vom Rand entfernt ist -- in Richtung seiner Normalen."""
    return max(0.0, min(h.c - (h.n[0] * p[0] + h.n[1] * p[1]) for p in stuetze.kern)
               - stuetze.radius)


def kandidat_wandende(dicke: float, abstand: float, d_v: float) -> Kandidat:
    """
    Der Schnitt um das Ende einer Wand der Dicke ``dicke`` (Figur 23b): das
    Ende liegt bei x = 0, die Wand läuft nach +x weiter. Entlang der Wand zählt
    er 1.5·d_v vom Ende her, um das Ende ganz.
    """
    a, t = abstand, dicke
    L = ECKENBEREICH * d_v
    lang = L + 2.0 * d_v
    stuecke = (
        Strecke((lang, -t / 2 - a), (0.0, -t / 2 - a), zaehlt_a=0.0, zaehlt_b=L),
        Bogen((0.0, -t / 2), a, math.pi, 1.5 * math.pi) if a > 0 else None,
        Strecke((-a, -t / 2), (-a, t / 2)),
        Bogen((0.0, t / 2), a, 0.5 * math.pi, math.pi) if a > 0 else None,
        Strecke((0.0, t / 2 + a), (lang, t / 2 + a), zaehlt_a=L, zaehlt_b=0.0),
    )
    stuecke = tuple(s for s in stuecke if s is not None)
    umschlossen = _polygon([
        Strecke((L, -t / 2 - a), (0.0, -t / 2 - a)),
        *([Bogen((0.0, -t / 2), a, math.pi, 1.5 * math.pi)] if a > 0 else []),
        Strecke((-a, -t / 2), (-a, t / 2)),
        *([Bogen((0.0, t / 2), a, 0.5 * math.pi, math.pi)] if a > 0 else []),
        Strecke((0.0, t / 2 + a), (L, t / 2 + a)),
    ], FEIN)
    return Kandidat("um das Wandende", stuecke, (), tuple(gegen_uhrzeiger(umschlossen)))


def kandidat_wandecke(dicke: float, abstand: float, d_v: float) -> Kandidat:
    """
    Der Schnitt um die äussere Ecke zweier Wände der Dicke ``dicke`` (Figur
    23c): die Ecke liegt im Ursprung, die Wände laufen nach +x und nach +y,
    die Platte liegt aussen. Entlang jeder Wand zählt er 1.5·d_v von der Ecke.
    """
    a = abstand
    L = ECKENBEREICH * d_v
    lang = L + 2.0 * d_v
    stuecke = tuple(s for s in (
        Strecke((-a, lang), (-a, 0.0), zaehlt_a=0.0, zaehlt_b=L),
        Bogen((0.0, 0.0), a, math.pi, 1.5 * math.pi) if a > 0 else None,
        Strecke((0.0, -a), (lang, -a), zaehlt_a=L, zaehlt_b=0.0),
    ) if s is not None)
    umschlossen = _polygon([
        Strecke((L, 0.0), (0.0, 0.0)),
        Strecke((0.0, 0.0), (0.0, L)),
        Strecke((0.0, L), (-a, L)),
        Strecke((-a, L), (-a, 0.0)),
        *([Bogen((0.0, 0.0), a, math.pi, 1.5 * math.pi)] if a > 0 else []),
        Strecke((0.0, -a), (L, -a)),
    ], FEIN)
    return Kandidat("um die Wandecke", stuecke, (), tuple(gegen_uhrzeiger(umschlossen)))


def kandidat_ring(name: str, stuecke: Sequence[Strecke],
                  raender: Sequence[Halbebene] = ()) -> Kandidat:
    """
    Ein Schnitt aus Strecken, die gegen den Uhrzeigersinn einen Ring um die
    Stützenachse schliessen -- der Schnitt durch verschiedene Dicken
    (:mod:`.weg`). Er umschliesst, was in ihm liegt, soweit es in der Platte
    liegt; konvex ist er nicht.
    """
    stuecke = tuple(stuecke)
    return Kandidat(name, stuecke, tuple(raender),
                    tuple(_abschneiden([s.a for s in stuecke], raender)))


def kandidat_polygon(name: str, ecken: Sequence[Punkt], eckenbereich: float,
                     raender: Sequence[Halbebene] = ()) -> Kandidat:
    """
    Ein Schnitt längs eines konvexen Polygons gegen den Uhrzeigersinn, mit
    scharfen Ecken: jede Gerade zählt ``eckenbereich`` von ihren Ecken her
    (Figur 23a) -- der Schnitt innerhalb einer Stufe auf der Gegenseite
    (:mod:`.stufen`). Was jenseits eines Plattenrands liegt, zählt nicht.
    """
    ecken = list(ecken)
    stuecke = tuple(Strecke(a, b, eckenbereich, eckenbereich)
                    for a, b in zip(ecken, ecken[1:] + ecken[:1]))
    return Kandidat(name, stuecke, tuple(raender), tuple(_abschneiden(ecken, raender)))


def _abschneiden(polygon: Sequence[Punkt], halbebenen: Sequence[Halbebene]) -> List[Punkt]:
    """Das Polygon, auf die Halbebenen beschnitten (:func:`ebene.halbebene`)."""
    ergebnis = list(polygon)
    for h in halbebenen:
        if not ergebnis:
            break
        ergebnis = ebene.halbebene(ergebnis, h.n, h.c)
    return ergebnis


# ===========================================================================
# Aussparungen
# ===========================================================================


@dataclass(frozen=True)
class Schatten:
    """
    Was eine Aussparung vom Schnitt wegnimmt: der Winkelbereich zwischen den
    beiden Strahlen von der Stützenachse an ihr vorbei (Figur 23d), gegen den
    Uhrzeigersinn von ``von`` bis ``bis``.
    """

    von: float
    bis: float

    def enthaelt(self, winkel: float) -> bool:
        w = (winkel - self.von) % (2.0 * math.pi)
        return w <= (self.bis - self.von) + 1e-12


def schatten(aussparung: Sequence[Punkt], achse: Punkt) -> Schatten:
    """
    Der Winkelbereich, den die Aussparung von der Achse aus verdeckt: der
    kleinste Bogen, der die Richtungen zu allen ihren Ecken enthält.
    """
    winkel = sorted(math.atan2(p[1] - achse[1], p[0] - achse[0]) % (2.0 * math.pi)
                    for p in aussparung)
    # Die grösste Lücke zwischen zwei Richtungen liegt ausserhalb.
    luecken = [(winkel[(i + 1) % len(winkel)] - w) % (2.0 * math.pi) for i, w in enumerate(winkel)]
    i = groesstes(range(len(luecken)), lambda j: luecken[j])
    von = winkel[(i + 1) % len(winkel)]
    bis = von + (2.0 * math.pi - luecken[i])
    return Schatten(von, bis)


def schatten_am_schnitt(aussparungen: Sequence[Sequence[Punkt]], stuecke: Sequence[Stueck], *,
                        d_v: float, achse: Punkt) -> List[Schatten]:
    """
    Die Schatten der Aussparungen, die näher als 5·d_v am Schnitt liegen --
    nur sie mindern ihn (Figur 23d). Dort zählt auch keine
    Durchstanzbewehrung (:mod:`.bewehrung`).
    """
    return [schatten(a, achse) for a in aussparungen
            if abstand_zum_schnitt(a, stuecke) < AUSSPARUNGSABSTAND * d_v]


def abstand_zum_schnitt(aussparung: Sequence[Punkt], stuecke: Sequence[Stueck]) -> float:
    """Der kleinste Abstand zwischen der Aussparung und dem Schnitt -- auf 1 cm genau genügt."""
    kanten = list(zip(aussparung, list(aussparung[1:]) + list(aussparung[:1])))
    bester = math.inf
    for s in stuecke:
        punkte = s.punkte(64) if isinstance(s, Bogen) else [
            _auf(s.a, s.b, i / max(1, math.ceil(s.laenge / 0.01)))
            for i in range(max(1, math.ceil(s.laenge / 0.01)) + 1)]
        for p in punkte:
            for a, b in kanten:
                bester = min(bester, abstand_zur_strecke(p, a, b))
    return bester


# ===========================================================================
# Auswerten
# ===========================================================================


@dataclass(frozen=True)
class Linienzug:
    """Ein Stück des Schnitts fürs Bild: seine Punkte und ob es zählt."""

    punkte: Tuple[Punkt, ...]
    zaehlt: bool


@dataclass(frozen=True)
class Auswertung:
    """
    Was ein Kandidat ergibt. Längen in m: in der Platte, was davon an Ecken
    grosser Flächen und hinter Aussparungen nicht zählt, und die wirksame
    Länge ``u``. Dazu die umschlossene Fläche, ohne Aussparungen, der
    Schwerpunkt der zählenden Teile, die Linien fürs Bild und je Stück, wie
    viel von ihm zählt -- in der Reihe der Stücke.
    """

    kandidat: Kandidat
    in_der_platte: float
    an_ecken: float
    hinter_aussparungen: float
    flaeche: float
    flaeche_ohne_aussparungen: float
    schwerpunkt: Punkt
    linien: Tuple[Linienzug, ...]
    je_stueck: Tuple[float, ...] = ()
    je_stelle: Tuple[Tuple[Any, float], ...] = ()
    """
    Wo :func:`auswerten` gesagt ist, wessen d an einem Punkt gilt: die
    zählenden Teile der Reihe nach, je mit ihrer Stelle und Länge -- eine
    Stelle kann mehrmals vorkommen (:meth:`.bereiche.Dicken.anteile`).
    """

    @property
    def u(self) -> float:
        return self.in_der_platte - self.an_ecken - self.hinter_aussparungen


def auswerten(kandidat: Kandidat, *, d_v: float, achse: Punkt,
              aussparungen: Sequence[Sequence[Punkt]] = (),
              stelle: Optional[Callable[[Punkt], Any]] = None) -> Auswertung:
    """
    Welche Teile des Kandidaten zählen -- in der Platte, neben einer Ecke und
    nicht hinter einer Aussparung, die näher als 5·d_v liegt. ``stelle`` sagt,
    wessen d an einem Punkt gilt (:meth:`.bereiche.Dicken.an`): dann steht in
    :attr:`Auswertung.je_stelle`, wie viel wo zählt.
    """
    schatten_ = schatten_am_schnitt(aussparungen, kandidat.stuecke, d_v=d_v, achse=achse)
    in_platte = an_ecken = hinter = 0.0
    sx = sy = s_l = 0.0
    linien: List[Linienzug] = []
    je_stueck: List[float] = []
    laeufe: List[List[Any]] = []
    for stueck in kandidat.stuecke:
        lauf: List[Punkt] = []
        zaehlt_lauf: Optional[bool] = None
        gezaehlt = 0.0
        grenzen = _grenzen(stueck, kandidat.platte, schatten_, achse)
        if stelle is not None:
            grenzen += _wechsel(stueck, stelle)
        for p, q, neben_ecke, l in stueck.teile(grenzen):
            m = (0.5 * (p[0] + q[0]), 0.5 * (p[1] + q[1]))
            drin = all(h.enthaelt(m) for h in kandidat.platte)
            verdeckt = drin and neben_ecke and any(
                s.enthaelt(math.atan2(m[1] - achse[1], m[0] - achse[0])) for s in schatten_)
            if drin:
                in_platte += l
                if not neben_ecke:
                    an_ecken += l
                elif verdeckt:
                    hinter += l
            zaehlt = drin and neben_ecke and not verdeckt
            if zaehlt:
                sx += l * m[0]
                sy += l * m[1]
                s_l += l
                gezaehlt += l
                if stelle is not None:
                    wo = stelle(m)
                    if laeufe and laeufe[-1][0] is wo:
                        laeufe[-1][1] += l
                    else:
                        laeufe.append([wo, l])
            if not drin:
                if lauf:
                    linien.append(Linienzug(tuple(lauf), bool(zaehlt_lauf)))
                lauf, zaehlt_lauf = [], None
                continue
            if zaehlt_lauf is None or zaehlt_lauf != zaehlt:
                if lauf:
                    linien.append(Linienzug(tuple(lauf + [p]), bool(zaehlt_lauf)))
                lauf, zaehlt_lauf = [p], zaehlt
            lauf.append(q)
        if lauf:
            linien.append(Linienzug(tuple(_vereinfacht(lauf)), bool(zaehlt_lauf)))
        je_stueck.append(gezaehlt)
    A = abs(flaeche(kandidat.umschlossen)) if len(kandidat.umschlossen) >= 3 else 0.0
    ohne = A - sum(_ueberlappung(a, kandidat.umschlossen) for a in aussparungen)
    schwerpunkt = (sx / s_l, sy / s_l) if s_l > 0.0 else achse
    return Auswertung(kandidat, in_platte, an_ecken, hinter, A, max(0.0, ohne), schwerpunkt,
                      tuple(Linienzug(tuple(_vereinfacht(l.punkte)), l.zaehlt) for l in linien),
                      tuple(je_stueck), tuple((wo, l) for wo, l in laeufe))


def _grenzen(stueck: Stueck, platte: Sequence[Halbebene], schatten_: Sequence[Schatten],
             achse: Punkt) -> List[float]:
    """
    Wo das Stück einen Plattenrand kreuzt oder einen der beiden Strahlen von
    der Achse, die einen Schatten begrenzen -- von seinem Anfang her. Dort
    geteilt, liegt jedes Teilstück ganz in der Platte oder ganz ausserhalb,
    ganz im Schatten oder ganz daneben.
    """
    grenzen = [s for h in platte for s in stueck.kreuzungen(h.n, h.c)]
    for sch in schatten_:
        for w in (sch.von, sch.bis):
            r = (math.cos(w), math.sin(w))
            n = (-r[1], r[0])
            for s in stueck.kreuzungen(n, n[0] * achse[0] + n[1] * achse[1]):
                p = stueck.bei(s)
                # Die Gerade läuft durch die Achse; Grenze ist nur ihr Strahl.
                if r[0] * (p[0] - achse[0]) + r[1] * (p[1] - achse[1]) > 0.0:
                    grenzen.append(s)
    return grenzen


def _wechsel(stueck: Stueck, stelle: Callable[[Punkt], Any]) -> List[float]:
    """
    Wo sich auf dem Stück ändert, wessen d gilt -- von seinem Anfang her.
    Gefragt wird ``stelle`` am Ende jedes Teilstücks; wo die Antwort eine
    andere ist als am Ende des vorigen, wird dazwischen halbiert, bis auf
    :data:`WECHSEL_GENAU`. Ein Bereich, der den Schnitt auf weniger als einem
    Teilstück streift, bleibt so ungesehen.
    """
    wechsel: List[float] = []
    vorher = stelle(stueck.bei(0.0))
    for s0, s1 in _paare(stueck.laenge, ()):
        jetzt = stelle(stueck.bei(s1))
        if jetzt is not vorher:
            unten, oben = s0, s1
            while oben - unten > WECHSEL_GENAU:
                mitte = 0.5 * (unten + oben)
                if stelle(stueck.bei(mitte)) is vorher:
                    unten = mitte
                else:
                    oben = mitte
            wechsel.append(oben)
        vorher = jetzt
    return wechsel


def _vereinfacht(punkte: Sequence[Punkt], toleranz: float = 2e-4) -> List[Punkt]:
    """
    Fast gerade Folgen von Punkten auf ihre Ecken gekürzt -- fürs Bild genügt
    das. Nach Douglas und Peucker: kein weggelassener Punkt liegt weiter als
    ``toleranz`` von der Linie, die bleibt. Bis 2026-10-30 wurde nur mit dem
    nächsten Punkt verglichen, und ein Bogen wurde zum Vieleck.
    """
    punkte = list(punkte)
    if len(punkte) <= 2:
        return punkte
    behalten = [False] * len(punkte)
    behalten[0] = behalten[-1] = True
    offen = [(0, len(punkte) - 1)]
    while offen:
        a, b = offen.pop()
        weitester, j = toleranz, None
        for i in range(a + 1, b):
            d = abstand_zur_strecke(punkte[i], punkte[a], punkte[b])
            if d > weitester:
                weitester, j = d, i
        if j is not None:
            behalten[j] = True
            offen += [(a, j), (j, b)]
    return [p for p, ja in zip(punkte, behalten) if ja]


def _ueberlappung(aussparung: Sequence[Punkt], umschlossen: Sequence[Punkt]) -> float:
    """
    Wie viel der Aussparung in der umschlossenen Fläche liegt -- für jedes
    einfache Polygon, auch ein nicht konvexes: ein Fächer von Dreiecken um
    seine erste Ecke, jedes mit dem Vorzeichen seines Umlaufs, deckt jeden
    Punkt darin genau einmal mehr, als es ihn abzieht. Bis 2026-11-28 galt
    das Polygon als konvex; um eine Wandecke ist es das nicht.
    """
    umschlossen = gegen_uhrzeiger(umschlossen)
    if len(umschlossen) < 3:
        return 0.0
    o = umschlossen[0]
    summe = 0.0
    for p, q in zip(umschlossen[1:], umschlossen[2:]):
        umlauf = (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])
        if abs(umlauf) <= 1e-18:
            continue
        dreieck = [o, p, q] if umlauf > 0.0 else [o, q, p]
        halbebenen = []
        for a, b in zip(dreieck, dreieck[1:] + dreieck[:1]):
            nx, ny = _normale(a, b)
            halbebenen.append(Halbebene((nx, ny), nx * a[0] + ny * a[1]))
        teil = _abschneiden(list(aussparung), halbebenen)
        flaeche_teil = abs(flaeche(teil)) if len(teil) >= 3 else 0.0
        summe += flaeche_teil if umlauf > 0.0 else -flaeche_teil
    return max(0.0, summe)


@dataclass(frozen=True)
class Nachweisschnitt:
    """Der massgebende Schnitt -- der kürzeste der Kandidaten -- und alle, die gerechnet wurden."""

    massgebend: Auswertung
    alle: Tuple[Auswertung, ...] = field(default_factory=tuple)

    @property
    def u(self) -> float:
        return self.massgebend.u


def nachweisschnitt(kandidaten: Sequence[Kandidat], *, d_v: float, achse: Punkt,
                    aussparungen: Sequence[Sequence[Punkt]] = (),
                    stelle: Optional[Callable[[Punkt], Any]] = None) -> Nachweisschnitt:
    """
    Alle Kandidaten ausgewertet; es gilt der mit der kleinsten wirksamen Länge
    (Figur 22d). Sind zwei gleich lang -- die Stütze steht am Rand --, heisst
    er nach dem, der zum Rand läuft. ``stelle`` wie in :func:`auswerten`.
    """
    alle = tuple(auswerten(k, d_v=d_v, achse=achse, aussparungen=aussparungen, stelle=stelle)
                 for k in kandidaten)
    kuerzeste = min(a.u for a in alle)
    massgebend = max((a for a in alle if a.u <= kuerzeste + 1e-6), key=lambda a: a.kandidat.raender)
    return Nachweisschnitt(massgebend, alle)
