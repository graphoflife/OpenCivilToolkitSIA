"""
opencivil/verbindungen/frei/bausteine.py -- woraus die Nachweise eines freien Knotens rechnen.

VERANTWORTUNG:
Die Teile und Fugen mit ihrem Netz (:class:`Freibausteine`): jeder Teil in Abschnitten,
ein Blech auch von Rand zu Rand, was davon nur aus dem Versatz zweier Bleche kommt, und
wie weit ein gedrücktes Blech frei ist. Dazu zwei Fragen an die Wände, die sich dort
berühren: auf welchen Streifen sich eine Kraft in der Ebene einer Wand ausbreitet
(:func:`streifen`), und wie ein Blech auf einer Wand steht (:func:`aufgesetzt`).

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, List, NamedTuple, Optional, Sequence, Set, Tuple

from opencivil.core.einheiten import groesstes
from opencivil.core.sprache import T
from opencivil.verbindungen.frei.fugen import Fuge, Naht, Schraubengruppe, bis_rand, normal
from opencivil.verbindungen.frei.kraftweg import Kraefte, Netz, Schnitte, Stelle
from opencivil.verbindungen.frei.raum import GLEICH, NULL, Kraft, Vektor, betrag, kreuz, mal, minus, plus, punkt
from opencivil.verbindungen.frei.teile import Loch, Schnittgroessen, Teil, Wand

#: Eine Kraft breitet sich in einem Blech unter 30° nach beiden Seiten aus (nach Vorgabe).
AUSBREITUNG = math.tan(math.radians(30.0))

#: Mindestens so weit reicht der Streifen neben die äusserste Schraube, in d_0 (nach Vorgabe): so viel
#: Rand braucht sie auch für ihre volle Lochleibung. Eine einzelne hätte sonst gar keinen Streifen.
NEBEN_DER_SCHRAUBE = 1.5

#: Ab hier zeigen zwei Richtungen dorthin, wohin sie sollen: gut 1° daneben.
GERADE = 0.9998


class Abschnitt(NamedTuple):
    """Ein Teil zwischen zwei Stellen, an denen etwas an ihm sitzt -- ein Blech längs und quer gelesen."""

    teil: int
    gelesen: Teil
    """Das Teil, seine Achse in der Richtung, in der dieser Abschnitt läuft (:meth:`Teil.quer`)."""

    quer: bool
    von: float
    bis: float
    wirkt: Optional[Tuple[Schnittgroessen, Schnittgroessen]]
    """An seinem Anfang und Ende -- ``None``, wo die Kraft zwei Wege hat."""

    halt: float
    """Von welcher Stelle der Achse aus das Teil gehalten ist."""


@dataclass(frozen=True)
class Freibausteine:
    """Der Knoten, wie ihn die Nachweise sehen."""

    teile: Tuple[Teil, ...]
    fugen: Tuple[Fuge, ...]
    netz: Netz
    schnitte: Schnitte

    def name(self, f: Fuge) -> str:
        """Wie eine Fuge heisst: nach den zwei Teilen, die sie verbindet."""
        a, b = f.teile
        return T("{teil} an {an}", teil=self.teile[a].name, an=self.teile[b].name)

    # -- Der Versatz zweier Bleche -------------------------------------------

    def _lose(self, n: int) -> Optional[Tuple[int, Set[Stelle], float]]:
        """Welche Seite der Fuge ``n`` lose ist, was dort hängt, und das Vorzeichen ihrer Kraft gegen die Summe dort."""
        s = self.schnitte.fugen[n]
        return None if s is None else (0 if s[0] else 1, s[1], 1.0 if s[0] else -1.0)

    def _mitte(self, f: Fuge, welches: int, n: Vektor) -> float:
        """Wo die Wand, an der eine Fuge sitzt, in Richtung ``n`` ihre Mitte hat."""
        w = dict(flach(self.teile, f))[welches]
        return punkt(self.teile[f.teile[welches]].achsen.ort((0.0, w.y, w.z)), n)

    def _aus_versatz(self, s: Kraefte, n: int, bis: Optional[float] = None) -> Vektor:
        """
        Welches Moment die lose Seite der Fuge ``n`` nur darum bringt, weil ihre Wand neben
        der anderen liegt -- oder neben ``bis``, einer Stelle in der Richtung der Fuge.
        """
        f, lose, kraft = self.fugen[n], self._lose(n), s.fugen[n]
        if lose is None or kraft is None or not flach(self.teile, f):
            return NULL
        r = normal(self.teile, f)
        weg = self._mitte(f, lose[0], r) - (self._mitte(f, 1 - lose[0], r) if bis is None else bis)
        return kreuz(mal(weg, r), mal(lose[2], kraft.F))

    def _versatz(self, s: Kraefte, lose: Set[Stelle], immer: bool = False) -> Vektor:
        """Dasselbe von allen Fugen zwischen losen Stellen, an denen etwas zieht -- ``immer`` auch, wo es drückt."""
        return plus(NULL, *(self._aus_versatz(s, n) for n, f in enumerate(self.fugen)
                            if self.netz.an(f, 0) in lose and self.netz.an(f, 1) in lose
                            and (immer or self.gezogen(f, s))))

    def gezogen(self, f: Fuge, s: Kraefte) -> bool:
        """Ob an einer Fuge in beiden Teilen nichts drückt."""
        for a in self._abschnitte(s):
            for welches in (0, 1):
                if a.teil == f.teile[welches] and (a.wirkt is None or min(g.N for g in a.wirkt) < -1.0):
                    orte = f.orte if a.quer else (f.verteilung.mitte,)
                    if any(a.von - GLEICH <= a.gelesen.achsen.lokal(o)[0] <= a.bis + GLEICH for o in orte):
                        return False
        return True

    def moment(self, f: Fuge, kraft: Kraft, s: Kraefte) -> Vektor:
        """
        Das Moment um die Mitte einer Fuge. Um die Kante eines stehenden Blechs, um eine einzelne Reihe
        Schrauben und an einer einzelnen Schraube fällt weg, was nur der Versatz gezogener Bleche bringt.
        """
        M, lose = kraft.um(f.verteilung.mitte), self._lose(self.fugen.index(f))
        if lose is None:
            return M
        weg = self._versatz(s, lose[1])
        if isinstance(f, Schraubengruppe):
            if not self.gezogen(f, s):
                return M
            weg = mal(lose[2], plus(weg, self._bis_zur_fuge(f, s)))
            u = f.verteilung.achse
            return minus(M, weg if len(f.orte) == 1 else NULL if u is None else mal(punkt(weg, u), u))
        a = aufgesetzt(self.teile, f)
        if a is None or punkt(kraft.F, a.n) <= 0.0:
            return M
        return minus(M, mal(lose[2] * punkt(weg, a.s), a.s))

    def eigenes(self, f: Fuge, kraft: Kraft, s: Kraefte) -> Vektor:
        """Das Moment um die Mitte einer Fuge ohne das, was aus dem Versatz der Wände kommt, gezogen oder gedrückt."""
        M, lose = kraft.um(f.verteilung.mitte), self._lose(self.fugen.index(f))
        if lose is None:
            return M
        return minus(M, mal(lose[2], plus(self._versatz(s, lose[1], immer=True), self._bis_zur_fuge(f, s))))

    def _bis_zur_fuge(self, f: Fuge, s: Kraefte) -> Vektor:
        return self._aus_versatz(s, self.fugen.index(f), punkt(f.verteilung.mitte, normal(self.teile, f)))

    # -- Die Abschnitte der Teile --------------------------------------------

    def abschnitte(self, s: Kraefte) -> List[Abschnitt]:
        """
        Jedes Teil zwischen seinen Fugen und Enden, ein Blech auch von Rand zu Rand. Zieht N an einem
        Blech, fehlt in seinem M_z, was nur aus dem Versatz gezogener Bleche kommt.
        """
        heraus = []
        zwei = {i for n, f in enumerate(self.fugen) if self._lose(n) is None and flach(self.teile, f) for i in f.teile}
        for a in self._abschnitte(s):
            if self.teile[a.teil].profil is None and a.wirkt is not None and min(g.N for g in a.wirkt) > 0.0:
                if a.teil in zwei:
                    heraus.append(a._replace(wirkt=None))  # Welcher Versatz zählt, weiss man nicht.
                    continue
                M_z = a.gelesen.achsen.zerlegt(self._lose_seite(a, s))[2]
                a = a._replace(wirkt=(a.wirkt[0]._replace(M_z=a.wirkt[0].M_z - M_z),
                                      a.wirkt[1]._replace(M_z=a.wirkt[1].M_z - M_z)))
            heraus.append(a)
        return heraus

    def _lose_seite(self, a: Abschnitt, s: Kraefte) -> Vektor:
        """Was der Versatz an einem Schnitt durch ``a`` bringt, gerichtet, wie das hintere Stück am vorderen zieht."""
        hinten = a.halt <= a.von + GLEICH
        weg = NULL
        for n, f in enumerate(self.fugen):
            lose = self._lose(n)
            if lose is None or f.teile[1 - lose[0]] != a.teil:
                continue  # Sie hält dieses Teil, oder sitzt nicht an ihm.
            x = a.gelesen.achsen.lokal(f.verteilung.mitte)[0]
            if (x >= a.bis - GLEICH) if hinten else (x <= a.von + GLEICH):
                weg = plus(weg, self._versatz(s, lose[1]), self._aus_versatz(s, n) if self.gezogen(f, s) else NULL)
        return weg if hinten else mal(-1.0, weg)

    def _halt(self, teil: int) -> Vektor:
        """Wo ein Teil gehalten ist: am Halt des Knotens, oder an der Fuge, durch die seine Kraft weitergeht."""
        i, stelle = self.netz.gehalten
        if i == teil:
            return self.teile[i].achsen.ort((self.netz.stellen[i][stelle], 0.0, 0.0))
        for n, f in enumerate(self.fugen):
            lose = self._lose(n)
            if lose is not None and f.teile[lose[0]] == teil:
                return f.verteilung.mitte
        return self.teile[teil].achsen.ursprung

    def _abschnitte(self, s: Kraefte) -> List[Abschnitt]:
        """Dieselben, mit allem, was das Gleichgewicht am unverformten Knoten verlangt."""
        heraus = []
        for stueck, wirkt in zip(self.netz.stuecke, s.stuecke):
            teil = self.teile[stueck.teil]
            heraus.append(Abschnitt(stueck.teil, teil, False, stueck.von, stueck.bis, wirkt,
                                    teil.achsen.lokal(self._halt(stueck.teil))[0]))
        for i, teil in enumerate(self.teile):
            if teil.profil is None:
                heraus += self._quer(i, teil.quer(), s)
        return heraus

    def _quer(self, i: int, blech: Teil, s: Kraefte) -> List[Abschnitt]:
        """
        Ein Blech von Rand zu Rand, zwischen seinen Fugen: nur wo eine Kraft an der einen herein- und
        an der andern hinausgeht. Was an seinem Ende wirkt, wirkt auf der ganzen Breite.
        """
        daran: List[Tuple[float, float, Optional[Kraft]]] = []
        for f, kraft in zip(self.fugen, s.fugen):
            for welches in (0, 1):
                if f.teile[welches] == i:
                    hoehen = [blech.achsen.lokal(o)[0] for o in f.orte]
                    daran.append((min(hoehen), max(hoehen),
                                  None if kraft is None else kraft if welches else -kraft))
        if len(daran) < 2:
            return []
        unklar = any(k is None for _, _, k in daran)
        rest = sum((k for _, _, k in daran if k is not None), Kraft())
        if not unklar and (betrag(rest.F) > 1.0 or betrag(rest.um(blech.achsen.ursprung)) > 1.0):
            return []
        daran.sort(key=lambda x: x[0])
        halt, heraus, bis = blech.achsen.lokal(self._halt(i))[0], [], daran[0][1]
        for n, (von, oben, _) in enumerate(daran):
            if von > bis + GLEICH:
                oberhalb = sum((k for _, _, k in daran[n:] if k is not None), Kraft())
                heraus.append(Abschnitt(i, blech, True, max(0.0, bis), min(blech.l, von), None if unklar else (
                    blech.schnittgroessen(bis, oberhalb), blech.schnittgroessen(von, oberhalb)), halt))
            bis = max(bis, oben)
        return heraus

    def lochreihen(self, a: Abschnitt) -> Dict[float, List[Loch]]:
        """Je Stelle in einem Abschnitt die Löcher, die ein Schnitt dort trifft."""
        reihen: Dict[float, List[Loch]] = {}
        for f in self.fugen:
            if isinstance(f, Schraubengruppe):
                for welches in (0, 1):
                    if f.teile[welches] == a.teil:
                        for x, loch in f.loecher(welches, a.gelesen):
                            if a.von - GLEICH <= x <= a.bis + GLEICH:
                                reihen.setdefault(next((y for y in reihen if abs(y - x) < GLEICH), x), []).append(loch)
        return reihen

    # -- Knicken -------------------------------------------------------------

    def gedrueckt(self, i: int, abschnitte: Sequence[Abschnitt]) -> List[Tuple[Abschnitt, float]]:
        """
        Je Richtung und Seite, nach der ein Blech von seinem Halt aus geht, der äusserste gedrückte Abschnitt
        und wie weit er reicht: was dazwischen lose an ihm hängt, hält es nicht.
        """
        heraus = []
        for quer in (False, True):
            for hinten in (True, False):
                gross = [(a, (a.bis - a.halt) if hinten else (a.halt - a.von)) for a in abschnitte
                         if a.teil == i and a.quer is quer and a.wirkt is not None and druck(a) > 1.0
                         and ((a.von >= a.halt - GLEICH) if hinten else (a.bis <= a.halt + GLEICH))]
                if gross:
                    heraus.append(groesstes(gross, lambda x: x[1]))
        return heraus

    def kette(self, i: int, abschnitte: Sequence[Abschnitt], s: Kraefte) -> float:
        """Wie lang die gedrückten Bleche sind, die in der Ebene eines Blechs anschliessen: sie knicken mit ihm."""
        def weit(j: int) -> float:
            return max((x for _, x in self.gedrueckt(j, abschnitte)), default=0.0)

        def nachbar(j: int, zum_halt: bool) -> List[int]:
            heraus = []
            for n, f in enumerate(self.fugen):
                lose = self._lose(n)
                if lose is not None and f.teile[lose[0] if zum_halt else 1 - lose[0]] == j:
                    anderes = f.teile[1 - lose[0] if zum_halt else lose[0]]
                    if in_einer_ebene(self.teile[j], self.teile[anderes]) and weit(anderes) and not self.gezogen(f, s):
                        heraus.append(anderes)
            return heraus

        def weiter(j: int, zum_halt: bool) -> float:
            return max((weit(k) + weiter(k, zum_halt) for k in nachbar(j, zum_halt)), default=0.0)

        return weiter(i, True) + weiter(i, False)


def druck(a: Abschnitt) -> float:
    """Die Kraft, die ein Blech drückte, stünde seine ganze Breite unter dem grössten Druck am Rand."""
    return max(6.0 * abs(g.M_y) / a.gelesen.b - g.N for g in a.wirkt or ())


def in_einer_ebene(a: Teil, b: Teil) -> bool:
    """Ob zwei Bleche gleich gerichtet liegen, das eine auf dem andern oder vor ihm."""
    return a.profil is None and b.profil is None and abs(punkt(a.achsen.e[1], b.achsen.e[1])) > GERADE


class Streifen(NamedTuple):
    """Wie weit sich eine Kraft in einer Wand ausgebreitet hat, dort, wo die letzte Schraube oder Naht sie abgibt."""

    w: float
    """Wie breit das Bild der Schrauben oder Nähte quer zur Kraft ist."""

    l: float
    """Und wie lang in ihrer Richtung."""

    b: float
    """Der Streifen, höchstens so breit wie die Wand dort."""

    n: int
    """Wie viele Löcher in ihm liegen."""

    e: float
    """Vom letzten Loch bis zum Rand, gegen den die Kraft drückt."""

    kurz: bool
    """Ob das Bild so kurz ist, dass :data:`NEBEN_DER_SCHRAUBE` gilt statt der 30°."""


def streifen(f: Fuge, welches: int, teil: Teil, w: Wand, r: Vektor, neben: Vektor) -> Streifen:
    """Der Streifen einer Kraft in Richtung ``r``, die an ``w`` angreift: sie kommt von der Gegenseite her."""
    entlang = [punkt(o, r) for o in f.orte]
    quer = [punkt(o, neben) for o in f.orte]
    lang, breit = max(entlang) - min(entlang), max(quer) - min(quer)
    hinten = f.orte[entlang.index(min(entlang))]
    mitte = plus(hinten, mal((max(quer) + min(quer)) / 2.0 - punkt(hinten, neben), neben))
    daneben = NEBEN_DER_SCHRAUBE * f.schraube.d_0 if isinstance(f, Schraubengruppe) else 0.0
    halb = breit / 2.0 + max(AUSBREITUNG * lang, daneben)
    b = sum(min(halb, bis_rand(teil, w, mitte, mal(s, neben))) for s in (1.0, -1.0))
    loecher = 0
    if isinstance(f, Schraubengruppe):
        loecher = sum(x - min(entlang) < GLEICH for x in entlang)
    e = min(bis_rand(teil, w, o, r) for o, x in zip(f.orte, entlang) if max(entlang) - x < GLEICH)
    return Streifen(breit, lang, b, loecher, e, AUSBREITUNG * lang < daneben)


def flach(teile: Sequence[Teil], f: Fuge) -> List[Tuple[int, Wand]]:
    """
    Die Wände, in deren Ebene eine Fuge ihre Kraft abgibt, je mit der Seite der Fuge:
    beide bei Schrauben, und bei Nähten dort, wo das erste Teil ein Blech ist und flach aufliegt.
    """
    if isinstance(f, Schraubengruppe):
        return [(0, f.waende[0]), (1, f.waende[1])]
    eines, x = teile[f.teile[0]], f.anlagen[0]
    liegt = eines.profil is None and abs(punkt(eines.achsen.e[1], normal(teile, f))) > GERADE
    return [(0, eines.waende[0]), (1, x.wand)] if liegt and x.seite == x.wand.quer else []


def stumpf(teile: Sequence[Teil], f: Naht) -> bool:
    """Ob ein Blech am Rand eines anderen anschliesst, das in derselben Ebene liegt."""
    x = f.anlagen[0]
    return x.seite != x.wand.quer and in_einer_ebene(teile[f.teile[0]], teile[f.teile[1]])


class Aufgesetzt(NamedTuple):
    """Ein Blech, das mit einer Kante auf einer Wand steht."""

    wand: Wand
    n: Vektor
    """Aus der Wand hinaus."""

    s: Vektor
    """Längs der Kante."""

    l: float
    t: float
    """Wie lang die Kante anliegt und wie dick das Blech ist."""

    laengs: bool
    """Ob die Kante längs des zweiten Teils läuft."""

    x: float
    """Wo ihre Mitte längs des zweiten Teils liegt."""

    neben: float
    """Wie weit sie neben der Mitte der Wand steht."""


def aufgesetzt(teile: Sequence[Teil], f: Naht) -> Optional[Aufgesetzt]:
    """Wie das erste Teil auf dem zweiten steht -- ``None``, wo es flach aufliegt oder kein Blech ist."""
    eines, anderes = teile[f.teile[0]], teile[f.teile[1]]
    laengste = groesstes(f.anlagen, lambda x: x.strecke.laenge)
    w, n = laengste.wand, normal(teile, f)
    s = mal(1.0 / laengste.strecke.laenge, minus(laengste.strecke.bis, laengste.strecke.von))
    if (eines.profil is not None or abs(punkt(eines.achsen.e[1], n)) > GERADE or laengste.seite != w.quer
            or any(betrag(kreuz(s, minus(x.strecke.bis, x.strecke.von))) > GLEICH or x.wand != w for x in f.anlagen)):
        return None
    x, y, z = anderes.achsen.lokal(f.verteilung.mitte)
    return Aufgesetzt(w, n, s, laengste.strecke.laenge, eines.t, abs(punkt(s, anderes.achsen.e[0])) > GERADE, x,
                      z - w.z if w.quer == 1 else y - w.y)
