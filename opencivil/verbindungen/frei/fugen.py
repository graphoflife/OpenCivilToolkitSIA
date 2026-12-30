"""
opencivil/verbindungen/frei/fugen.py -- was die Teile eines freien Knotens zusammenhält.

VERANTWORTUNG:
Eine Fuge verbindet zwei Teile, mit Kehlnähten (:class:`Naht`) oder mit Schrauben
(:class:`Schraubengruppe`). Wo sie wirklich ist, folgt aus der Lage der Teile:

- eine Naht läuft an den gewählten Kanten des ersten Teils, und nur, wo dort das
  zweite anliegt (:func:`naht`);
- eine Schraube geht durch die Wand des ersten Teils und durch die des zweiten,
  die an ihr anliegt (:func:`schraubengruppe`).

Berühren sich die Teile dort nicht, gibt es die Fuge nicht, und sie sagt, warum.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, NamedTuple, Optional, Sequence, Tuple, Union

from opencivil.core.einheiten import groesstes
from opencivil.core.sprache import T, beschriftung
from opencivil.core.wahl import Wahl
from opencivil.verbindungen.frei.raum import GLEICH, Strecke, Vektor, Verteilung, betrag, mal, minus, plus, punkt
from opencivil.verbindungen.frei.teile import Kante, Loch, Teil, Wand
from opencivil.verbindungen.mittel.kehlnaht import LAENGE_AB
from opencivil.verbindungen.mittel.schraube import Schraube

#: So weit dürfen zwei Teile auseinander liegen, die sich berühren sollen, m.
LUFT = 0.5e-3


class Fugenart(Wahl):
    """Womit eine Fuge hält."""

    NAHT = ("naht", beschriftung(T("Naht")), T("Kehlnähte an den Kanten eines Teils"))
    SCHRAUBEN = ("schrauben", beschriftung(T("Schrauben")), T("Schrauben durch beide Teile"))


class Bohrung(Wahl):
    """In welcher Richtung die Schrauben durch das erste Teil gehen."""

    QUER = ("quer", beschriftung(T("Durch Steg oder Blech")),
            T("Quer zum Steg eines Profils oder zur Fläche eines Blechs"))
    HOCH = ("hoch", beschriftung(T("Durch einen Flansch")), T("In der Höhe des Profils"))


def bis_rand(teil: Teil, w: Wand, ort: Vektor, r: Vektor) -> float:
    """Wie weit es in der Ebene einer Wand von ``ort`` in Richtung ``r`` bis zu ihrem Rand ist."""
    p, d = teil.achsen.lokal(ort), teil.achsen.zerlegt(r)
    q = 2 if w.quer == 1 else 1
    mitte = w.z if q == 2 else w.y
    weiten = [math.inf]
    for lage, richtung, von, bis in ((p[0], d[0], 0.0, teil.l),
                                     (p[q], d[q], mitte - w.breite / 2.0, mitte + w.breite / 2.0)):
        if abs(richtung) > GLEICH:
            weiten.append(max(0.0, ((bis if richtung > 0.0 else von) - lage) / richtung))
    return min(weiten)


class Anlage(NamedTuple):
    """Ein Stück einer Linie, an dem ein Teil anliegt."""

    strecke: Strecke
    wand: Wand
    seite: int
    """Welche Fläche der Wand es ist: 0 ihr Ende, sonst quer dazu in y (1) oder z (2)."""


@dataclass(frozen=True)
class Naht:
    """Die Kehlnähte zwischen zwei Teilen."""

    teile: Tuple[int, int]
    a: float
    anlagen: Tuple[Anlage, ...]
    dicken: Tuple[float, ...]
    """Je Anlage, wie dick das erste Teil dort ist."""

    raster: Tuple[Vektor, Vektor]
    """Längs des ersten Teils und quer dazu, in seiner Ebene."""

    ganz: bool = True
    """Ob das erste Teil mit jeder gewählten Kante ganz anliegt."""

    @property
    def verteilung(self) -> Verteilung:
        return Verteilung(tuple(x.strecke for x in self.anlagen))

    @property
    def orte(self) -> Tuple[Vektor, ...]:
        """Die Enden aller Nähte."""
        return tuple(p for x in self.anlagen for p in x.strecke)


@dataclass(frozen=True)
class Schraubengruppe:
    """Die Schrauben zwischen zwei Teilen."""

    teile: Tuple[int, int]
    schraube: Schraube
    orte: Tuple[Vektor, ...]
    """Wo sie die Fläche zwischen beiden Teilen treffen."""

    achse: Vektor
    """Ihre Richtung, vom zweiten Teil zum ersten: so zieht das erste an ihnen."""

    waende: Tuple[Wand, Wand]
    p: Optional[float]
    """Der kleinste Abstand zweier Schrauben -- ``None`` bei einer einzigen."""

    raster: Tuple[Vektor, Vektor]
    """Die Richtungen ihres Bilds: längs des ersten Teils und quer dazu."""

    @property
    def verteilung(self) -> Verteilung:
        return Verteilung(tuple(Strecke(o, o) for o in self.orte), punkte=True)

    def loecher(self, welches: int, teil: Teil) -> List[Tuple[float, Loch]]:
        """Je Schraube, wo sie in einem der beiden Teile längs sitzt und was sie ihm nimmt."""
        w = self.waende[welches]
        heraus = []
        for o in self.orte:
            x, y, z = teil.achsen.lokal(o)
            heraus.append((x, Loch(w.y if w.quer == 1 else y, w.z if w.quer == 2 else z, w.quer, w.t,
                                   self.schraube.d_0)))
        return heraus

    def rand(self, welches: int, teil: Teil) -> float:
        """Der kleinste Abstand zu einem Rand der Wand."""
        q = teil.achsen.e[2 if self.waende[welches].quer == 1 else 1]
        return min(bis_rand(teil, self.waende[welches], o, mal(s, r)) for o in self.orte
                   for r in (teil.achsen.e[0], q) for s in (1.0, -1.0))

    def abstand(self, richtung: int) -> Optional[float]:
        """Der kleinste Abstand zweier Schrauben in einer Richtung des Rasters -- ``None``, wo keine zweite steht."""
        r, neben = self.raster[richtung], self.raster[1 - richtung]
        weiten = [abs(punkt(minus(a, b), r)) for i, a in enumerate(self.orte) for b in self.orte[:i]
                  if abs(punkt(minus(a, b), neben)) < GLEICH]
        return min(weiten, default=None)


Fuge = Union[Naht, Schraubengruppe]


def _ausschnitt(teil: Teil, w: Wand, s: Strecke) -> Optional[Anlage]:
    """Wo eine Linie an einer Wand liegt -- ``None``, wo sie sie nicht berührt oder in ihr steckt."""
    p, q = teil.achsen.lokal(s.von), teil.achsen.lokal(s.bis)
    mitte = (teil.l / 2.0, w.y, w.z)
    halb = (teil.l / 2.0, w.b_y / 2.0, w.b_z / 2.0)
    von, bis = 0.0, 1.0
    for i in range(3):
        a, b = p[i] - mitte[i], q[i] - mitte[i]
        grenze = halb[i] + LUFT
        if abs(b - a) < GLEICH:
            if abs(a) > grenze:
                return None
            continue
        t_1, t_2 = sorted(((-grenze - a) / (b - a), (grenze - a) / (b - a)))
        von, bis = max(von, t_1), min(bis, t_2)
    if bis <= von:
        return None
    m = plus(p, mal((von + bis) / 2.0, minus(q, p)))
    tief = [halb[i] - abs(m[i] - mitte[i]) for i in range(3)]
    if min(tief) > LUFT:
        return None
    weg = minus(s.bis, s.von)
    return Anlage(Strecke(plus(s.von, mal(von, weg)), plus(s.von, mal(bis, weg))), w, tief.index(min(tief)))


def naht(teile: Sequence[Teil], paar: Tuple[int, int], kanten: Sequence[Kante], a: float) -> Union[Naht, str]:
    """Die Naht an den ``kanten`` des ersten Teils -- oder ein Satz, warum es keine gibt."""
    eines, anderes = teile[paar[0]], teile[paar[1]]
    if not kanten:
        return T("«{teil}»: noch keine Kante für die Naht gewählt.", teil=eines.name)
    if eines.profil is not None and (Kante.OBEN in kanten or Kante.UNTEN in kanten):
        return T("«{teil}» ist ein Stab: Nähte längs «Oben» und «Unten» gibt es nur an einem Blech.", teil=eines.name)
    anlagen: List[Anlage] = []
    dicken: List[float] = []
    ganz = True
    for kante in kanten:
        gefunden = 0
        for linie, t in eines.linien(kante):
            moegliche = [x for x in (_ausschnitt(anderes, w, linie) for w in anderes.waende) if x is not None]
            beste = groesstes(moegliche, lambda x: x.strecke.laenge, default=None)
            if beste is not None and beste.strecke.laenge >= LAENGE_AB - GLEICH:
                anlagen.append(beste)
                dicken.append(t)
                gefunden += 1
                ganz = ganz and beste.strecke.laenge > linie.laenge - 2.0 * LUFT
            else:
                ganz = False
        if not gefunden:
            return T("«{teil}» liegt mit seiner Kante «{kante}» nicht an «{an}» an: dort braucht eine Naht mindestens "
                     "{ab:.0f} mm.", teil=eines.name, kante=kante.beschriftung, an=anderes.name, ab=LAENGE_AB * 1e3)
    e = eines.achsen.e
    return Naht(paar, a, tuple(anlagen), tuple(dicken), (e[0], e[2]), ganz)


def _treffer(teil: Teil, ort: Vektor, achse: Vektor) -> List[Tuple[Wand, float, float]]:
    """Durch welche Wände eine Bohrung geht: je Wand, wo entlang der Bohrung sie anfängt und aufhört."""
    p, r = teil.achsen.lokal(ort), teil.achsen.zerlegt(achse)
    heraus = []
    for w in teil.waende:
        if abs(r[w.quer]) < 1.0 - 1e-6 or not -GLEICH <= p[0] <= teil.l + GLEICH:
            continue
        neben = abs(p[2] - w.z) if w.quer == 1 else abs(p[1] - w.y)
        if neben <= w.breite / 2.0 + GLEICH:
            bis_mitte = ((w.y if w.quer == 1 else w.z) - p[w.quer]) * r[w.quer]
            heraus.append((w, bis_mitte - w.t / 2.0, bis_mitte + w.t / 2.0))
    return heraus


def schraubengruppe(teile: Sequence[Teil], paar: Tuple[int, int], s: Schraube, bohrung: Bohrung, *, x: float,
                    neben: float, reihen: int, spalten: int, p_1: float, p_2: float) -> Union[Schraubengruppe, str]:
    """
    Schrauben durch das erste Teil und das zweite, das an ihm anliegt: ihre Mitte ``x``
    längs und ``neben`` der Achse des ersten, ``reihen`` längs, ``spalten`` quer dazu --
    oder ein Satz, warum es sie nicht gibt.
    """
    eines, anderes = teile[paar[0]], teile[paar[1]]
    quer = 1 if bohrung is Bohrung.QUER else 2
    achse = eines.achsen.e[quer]
    orte, paare = [], []
    for i in range(reihen):
        for j in range(spalten):
            l, q = x + (i - (reihen - 1) / 2.0) * p_1, neben + (j - (spalten - 1) / 2.0) * p_2
            ort = eines.achsen.ort((l, 0.0, q) if quer == 1 else (l, q, 0.0))
            hier, dort = _treffer(eines, ort, achse), _treffer(anderes, ort, achse)
            if not hier:
                return T("Schrauben an «{teil}»: eine liegt neben seiner Wand.", teil=eines.name)
            if not dort:
                return T("Schrauben an «{teil}»: eine trifft «{an}» nicht, oder schräg.", teil=eines.name,
                         an=anderes.name)
            # Die zwei Wände, zwischen denen am wenigsten Luft ist, und auf welcher Seite die zweite liegt.
            luft, a, b, seite = min(((abs(b[1] - a[2]), a, b, 1.0) if b[1] + b[2] > a[1] + a[2] else
                                     (abs(a[1] - b[2]), a, b, -1.0) for a in hier for b in dort),
                                    key=lambda k: k[0])
            if luft > LUFT:
                return T("Schrauben an «{teil}»: «{an}» liegt dort nicht an, sondern {luft:.1f} mm daneben.",
                         teil=eines.name, an=anderes.name, luft=luft * 1e3)
            paare.append((a[0], b[0], seite))
            orte.append(plus(ort, mal(a[2] if seite > 0.0 else a[1], achse)))
    if any(p != paare[0] for p in paare):
        return T("Schrauben an «{teil}»: nicht alle gehen durch dieselben Wände.", teil=eines.name)
    wand_1, wand_2, seite = paare[0]
    abstaende = [betrag(minus(p, q)) for i, p in enumerate(orte) for q in orte[:i]]
    return Schraubengruppe(paar, s, tuple(orte), mal(-seite, achse), (wand_1, wand_2), min(abstaende, default=None),
                           (eines.achsen.e[0], eines.achsen.e[2 if quer == 1 else 1]))


def zu_nah(g: Schraubengruppe, teile: Sequence[Teil]) -> List[str]:
    """Wo die Schrauben unter den Mindestabständen der Tabelle 17 stehen, je ein Satz."""
    m, saetze = g.schraube.groesse.mindest, []
    if g.p is not None and g.p < m.p * 1e-3 - GLEICH:
        saetze.append(T("Die Schrauben stehen {ist:.0f} mm auseinander; {groesse} braucht mindestens {soll:.0f} mm.",
                        ist=g.p * 1e3, groesse=g.schraube.groesse.value, soll=m.p))
    for welches, i in enumerate(g.teile):
        rand = g.rand(welches, teile[i])
        if rand < m.e_1 * 1e-3 - GLEICH:
            saetze.append(T("In «{teil}» sind die Schrauben {ist:.0f} mm vom Rand; {groesse} braucht mindestens "
                            "{soll:.0f} mm.", teil=teile[i].name, ist=rand * 1e3, groesse=g.schraube.groesse.value,
                            soll=m.e_1))
    return saetze


def normal(teile: Sequence[Teil], f: Fuge) -> Vektor:
    """Die Richtung, in der das erste Teil vom zweiten weg zieht."""
    if isinstance(f, Schraubengruppe):
        return f.achse
    return aus_der_flaeche(teile, f, f.anlagen[0])


def aus_der_flaeche(teile: Sequence[Teil], f: Naht, x: Anlage) -> Vektor:
    """Wohin die Fläche zeigt, an der eine Naht anliegt: aus dem zweiten Teil hinaus."""
    teil, w = teile[f.teile[1]], x.wand
    m = teil.achsen.lokal(mal(0.5, plus(x.strecke.von, x.strecke.bis)))
    mitte = (teil.l / 2.0, w.y, w.z)
    return mal(math.copysign(1.0, m[x.seite] - mitte[x.seite]), teil.achsen.e[x.seite])
