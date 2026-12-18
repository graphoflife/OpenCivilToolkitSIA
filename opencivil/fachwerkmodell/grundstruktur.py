"""
opencivil/fachwerkmodell/grundstruktur.py -- die Knoten und die möglichen Stäbe einer Scheibe.

VERANTWORTUNG:
Die Grundstruktur des Verfahrens Ground Structure (He, Gilbert & Song
2019): Knoten in einem Raster, soweit sie im Material liegen
(:func:`grundstruktur`). Zwischen je zwei Knoten ein möglicher Stab, wenn
er ganz im Material liegt -- auf dem Rand eines Lochs zählt, quer durch
sein Inneres nicht; ein Stück auf einem Rand nur, wo auf einer Seite
Material ist: unter einer Türe, deren Schwelle auf dem Rand der Scheibe
liegt, ist keines. Liefe ein Stab über einen dritten Knoten, fällt er weg:
aus zwei kürzeren ist er schon da, und doppelt trüge er dieselbe Kraft auf
zwei Wegen.

DAS RASTER:
Seine Linien liegen alle h, von der Ecke unten links des Rechtecks um die
Scheiben an. Dazu geht durch jedes Lager, jede Last und jede Ecke an einem
waagrechten oder senkrechten Rand eine waagrechte und eine senkrechte
Linie (:func:`_besondere`, :func:`_linien`). Knoten ist jeder
Schnittpunkt zweier Linien im Material, mit den genauen Koordinaten des
Lagers, der Last oder der Ecke, die dort liegt; die Ecken zwischen zwei
schrägen Rändern sind Knoten für sich.

Warum: mit «Zug nur waagrecht und senkrecht» trägt ein Zugband nur
waagrecht oder senkrecht von Knoten zu Knoten -- wie eine Bewehrung, die
längs der Ränder einer Öffnung liegt und an Lagern und Lasten verankert
ist. Bis 2026-12-17 waren Lager, Lasten und Ecken einzelne Knoten neben dem
Raster: lag eine Ecke der Türe neben seinen Linien, hatte sie dort keinen
Nachbarn, und kein Band liess sich um die Türe herum verankern. Die
Wandscheibe mit Türe ging so im Raster von 1 m nicht auf -- bei (6, 0)
blieben 158.3 kN offen --, bei 0.75 m schon und bei 0.8 m wieder nicht: je
nachdem, ob die Linien zufällig die Kanten der Türe trafen. Ohne den
Schalter ging es immer auf, aber das Fachwerk hing ebenso am Zufall der
Rasterweite. Eine Ecke zwischen zwei schrägen Rändern bekommt keine
Linien: an ihren Rändern liegt ohnehin kein Zugband, und ein rundes Loch,
als Vieleck mit 32 Ecken gezeichnet, gäbe sonst schon im Raster von 1 m
über 800 Knoten. Beides ist nach Vorgabe, nicht nachgeschlagen.

DAS GLEICHGEWICHT:
Je Knoten zwei Richtungen, x und y; wo ein Lager hält, fällt die Richtung
weg -- dort nimmt es die Kraft. Die übrigen sind die Zeilen des
Gleichgewichts (:attr:`Grundstruktur.zeilen`): an jeder ist die Summe der
Stabkräfte gleich der Last, mit umgekehrtem Vorzeichen
(:meth:`Grundstruktur.spalte`).

DIE GRENZE:
Mehr als :data:`HOECHSTENS_KNOTEN` Knoten sucht das Werkzeug nicht: die
möglichen Stäbe wachsen mit dem Quadrat der Knoten, bei 300 Knoten sind es
gegen 17 000. Die Grenze ist nach Vorgabe, nicht nachgeschlagen.
"""

from __future__ import annotations

import bisect
import math
from dataclasses import dataclass
from functools import cached_property
from typing import Callable, Dict, List, Optional, Sequence, Tuple

from opencivil.core.sprache import T
from opencivil.decke import geometrie as geo
from opencivil.decke.geometrie import Punkt
from opencivil.fachwerkmodell.modell import Modell
from opencivil.fachwerkmodell.optimierung import Spalte

#: Wie viele Knoten die Grundstruktur höchstens hat -- nach Vorgabe, nicht nachgeschlagen.
HOECHSTENS_KNOTEN = 600

#: Ab wie vielen Punkten im Rechteck um die Scheibe das Raster gar nicht erst gelegt wird.
HOECHSTENS_RASTERPUNKTE = 200_000

#: Wie weit neben einem Stück auf einem Rand nach Material gesucht wird, in m:
#: weit über der Rundung der Geometrie, weit unter jedem Mass einer Scheibe.
NEBEN_DEM_RAND = 100 * geo.TOLERANZ

#: Wie weit ein waagrechter oder senkrechter Stab von seiner Richtung abweichen
#: darf, bezogen auf seine Länge -- nur so weit, wie Rundung reicht (nach Vorgabe).
ACHSPARALLEL = 1e-9


class ZuVieleKnoten(Exception):
    """Das Raster ist zu fein: der Satz sagt, wie viele Knoten es gäbe und was zu tun ist."""


@dataclass(frozen=True)
class Grundstruktur:
    """Knoten, mögliche Stäbe und die Zeilen des Gleichgewichts einer Scheibe."""

    modell: Modell
    knoten: Tuple[Punkt, ...]
    """In m: Zeile um Zeile des Rasters von unten, dann die Ecken zwischen zwei schrägen Rändern."""

    staebe: Tuple[Tuple[int, int], ...]
    """Je möglicher Stab seine zwei Knoten."""

    laengen: Tuple[float, ...]
    zeilen: Dict[Tuple[int, int], int]
    """``(knoten, richtung)`` -> Zeile des Gleichgewichts; Richtung 0 ist x, 1 ist y."""

    last: Tuple[float, ...]
    """Je Zeile die Last in N."""

    weite: float
    aufschlag: Tuple[float, ...] = ()
    """
    Je Stab, wie viel mal mehr er in der Optimierung kostet, als seine Länge
    sagt -- leer, wenn jeder nur seine Länge kostet. Das Verfahren SIMP
    verteuert so, was neben seiner Form liegt
    (:mod:`~opencivil.fachwerkmodell.skelett`).
    """

    @cached_property
    def kosten(self) -> Tuple[float, ...]:
        """Je Stab, was er je Einheit Kraft in der Optimierung kostet: seine Länge, mit dem Aufschlag."""
        if not self.aufschlag:
            return self.laengen
        return tuple(l * a for l, a in zip(self.laengen, self.aufschlag))

    @cached_property
    def spalten(self) -> Tuple[Spalte, ...]:
        """
        Je Stab, was er mit der Kraft 1 (Zug) zu den Zeilen gibt: an seinem
        ersten Knoten seine Richtung zum zweiten negativ, am zweiten positiv --
        dort, wo kein Lager hält.
        """
        spalten = []
        for (a, b), l in zip(self.staebe, self.laengen):
            pa, pb = self.knoten[a], self.knoten[b]
            cx, cy = (pb[0] - pa[0]) / l, (pb[1] - pa[1]) / l
            spalten.append(tuple(
                (self.zeilen[(k, r)], w)
                for (k, r), w in (((a, 0), -cx), ((a, 1), -cy), ((b, 0), cx), ((b, 1), cy))
                if (k, r) in self.zeilen))
        return tuple(spalten)

    @cached_property
    def achsparallel(self) -> Tuple[bool, ...]:
        """Je Stab, ob er waagrecht oder senkrecht liegt (:func:`liegt_achsparallel`)."""
        return tuple(liegt_achsparallel(self.knoten[a], self.knoten[b]) for a, b in self.staebe)

    def knoten_bei(self, p: Punkt) -> Optional[int]:
        """Der Knoten an ``p`` -- ein Lager oder eine Last steht genau auf einem."""
        return next((k for k, q in enumerate(self.knoten) if _gleich(p, q)), None)


def grundstruktur(modell: Modell, weite: float, drin: Optional[Callable[[Punkt], bool]] = None,
                  liegt: Optional[Callable[[Punkt, Punkt], bool]] = None) -> Grundstruktur:
    """
    Die Grundstruktur der Scheibe mit der Rasterweite ``weite`` in m. Das
    Modell ist geprüft (:func:`~opencivil.fachwerkmodell.pruefen.pruefen`):
    es hat eine Scheibe, Lager und Lasten, alle im Material.
    Wirft :class:`ZuVieleKnoten`, wenn das Raster zu fein ist.

    ``drin`` sagt, wo ein Knoten liegen darf, ``liegt``, ob ein Stab von
    einem Punkt zum andern -- ohne beide im Material.
    """
    umrisse = [u.ecken for u in (*modell.scheiben, *modell.loecher)]
    drin = drin or modell.im_material
    knoten, platz, linien = _knoten(modell, weite, drin)
    staebe = _staebe(knoten, platz, linien, liegt or (lambda a, b: im_material(modell, umrisse, a, b)))
    return aus_staeben(modell, knoten, staebe, weite)


def aus_staeben(modell: Modell, knoten: Sequence[Punkt], staebe: Sequence[Tuple[int, int]],
                weite: float, aufschlag: Sequence[float] = ()) -> Grundstruktur:
    """
    Eine Grundstruktur aus gegebenen Knoten und Stäben -- so liest auch das
    Verfahren SIMP sein Fachwerk (:mod:`~opencivil.fachwerkmodell.skelett`),
    mit einem ``aufschlag`` je Stab (:attr:`Grundstruktur.aufschlag`).
    Jedes Lager und jede Last steht genau auf einem Knoten.
    """
    laengen = tuple(math.dist(knoten[a], knoten[b]) for a, b in staebe)
    halt: Dict[int, Tuple[bool, bool]] = {}
    for lager in modell.lager:
        k = _bei(knoten, lager.ort)
        hx, hy = halt.get(k, (False, False))
        halt[k] = (hx or lager.halt.x, hy or lager.halt.y)
    zeilen: Dict[Tuple[int, int], int] = {}
    for k in range(len(knoten)):
        for r in (0, 1):
            if not halt.get(k, (False, False))[r]:
                zeilen[(k, r)] = len(zeilen)
    last = [0.0] * len(zeilen)
    for f in modell.lasten:
        k = _bei(knoten, f.ort)
        for r, wert in ((0, f.F_x), (1, f.F_y)):
            if (k, r) in zeilen:
                last[zeilen[(k, r)]] += wert
    return Grundstruktur(modell=modell, knoten=tuple(knoten), staebe=tuple(map(tuple, staebe)),
                         laengen=laengen, zeilen=zeilen, last=tuple(last), weite=weite,
                         aufschlag=tuple(aufschlag))


def liegt_achsparallel(p: Punkt, q: Punkt) -> bool:
    """Ob ein Stab von ``p`` nach ``q`` waagrecht oder senkrecht liegt -- bis auf :data:`ACHSPARALLEL`."""
    dx, dy = abs(q[0] - p[0]), abs(q[1] - p[1])
    return min(dx, dy) <= ACHSPARALLEL * math.hypot(dx, dy)


def _gleich(p: Punkt, q: Punkt) -> bool:
    return abs(p[0] - q[0]) <= geo.TOLERANZ and abs(p[1] - q[1]) <= geo.TOLERANZ


def _bei(knoten: Sequence[Punkt], p: Punkt) -> int:
    return next(k for k, q in enumerate(knoten) if _gleich(p, q))


def _besondere(modell: Modell, drin: Callable[[Punkt], bool]) -> Tuple[List[Punkt], List[Punkt]]:
    """
    Die Punkte, durch die Linien des Rasters gehen -- Lager, Lasten und die
    Ecken an einem waagrechten oder senkrechten Rand -- und die übrigen
    Ecken, je soweit im Material.
    """
    durch = [l.ort for l in modell.lager] + [f.ort for f in modell.lasten]
    fuer_sich: List[Punkt] = []
    for umriss in (*modell.scheiben, *modell.loecher):
        e = umriss.ecken
        for k, p in enumerate(e):
            gerade = liegt_achsparallel(e[k - 1], p) or liegt_achsparallel(p, e[(k + 1) % len(e)])
            (durch if gerade else fuer_sich).append(p)
    return [p for p in durch if drin(p)], [p for p in fuer_sich if drin(p)]


def _linien(anfang: float, weite: float, felder: int, besondere: Sequence[float]) -> List[float]:
    """
    Die Linien des Rasters in einer Richtung, aufsteigend: alle ``weite`` ab
    ``anfang``, ``felder`` Felder weit, dazu eine durch jeden Wert in
    ``besondere``. Näher als :data:`geo.TOLERANZ` an einem besonderen Wert
    fällt eine Linie der Weite weg; besondere so nahe beieinander teilen
    sich eine, die des kleinsten.
    """
    werte = sorted(besondere)
    linien: List[float] = []
    for wert in werte:
        if not linien or wert - linien[-1] > geo.TOLERANZ:
            linien.append(wert)
    for i in range(felder + 1):
        wert = anfang + i * weite
        k = bisect.bisect_left(werte, wert)
        if all(abs(wert - werte[m]) > geo.TOLERANZ for m in (k - 1, k) if 0 <= m < len(werte)):
            linien.append(wert)
    return sorted(linien)


Linien = Tuple[List[float], List[float]]


def _platz_von(linien: Linien, p: Punkt) -> Optional[Tuple[int, int]]:
    """Der Platz ``(i, j)`` im Raster, auf dem ``p`` liegt, bis auf :data:`geo.TOLERANZ` -- sonst ``None``."""
    platz = []
    for s in (0, 1):
        k = bisect.bisect_left(linien[s], p[s])
        m = min((m for m in (k - 1, k) if 0 <= m < len(linien[s])),
                key=lambda m: abs(linien[s][m] - p[s]))
        if abs(linien[s][m] - p[s]) > geo.TOLERANZ:
            return None
        platz.append(m)
    return platz[0], platz[1]


def _netz(modell: Modell, weite: float, drin: Callable[[Punkt], bool]
          ) -> Optional[Tuple[List[Punkt], Dict[Tuple[int, int], int], Linien]]:
    """
    Die Knoten -- Zeile um Zeile des Rasters von unten, dann die Ecken für
    sich --, je Platz ``(i, j)`` im Raster sein Knoten und die Linien des
    Rasters in x und in y; ``None``, wenn das Raster mehr als
    :data:`HOECHSTENS_RASTERPUNKTE` Punkte hätte. Ein Lager, eine Last oder
    eine Ecke gibt ihrem Knoten ihre genauen Koordinaten.
    """
    xs = [p[0] for s in modell.scheiben for p in s.ecken]
    ys = [p[1] for s in modell.scheiben for p in s.ecken]
    x0, y0 = min(xs), min(ys)
    nx = int(math.floor((max(xs) - x0) / weite + 1e-9))
    ny = int(math.floor((max(ys) - y0) / weite + 1e-9))
    if (nx + 1) * (ny + 1) > HOECHSTENS_RASTERPUNKTE:
        return None
    durch, fuer_sich = _besondere(modell, drin)
    linien = (_linien(x0, weite, nx, [p[0] for p in durch]),
              _linien(y0, weite, ny, [p[1] for p in durch]))
    if len(linien[0]) * len(linien[1]) > HOECHSTENS_RASTERPUNKTE:
        return None
    genau: Dict[Tuple[int, int], Punkt] = {}
    for p in durch + fuer_sich:
        r = _platz_von(linien, p)
        if r is not None:
            genau.setdefault(r, p)
    knoten: List[Punkt] = []
    platz: Dict[Tuple[int, int], int] = {}
    for j, y in enumerate(linien[1]):
        for i, x in enumerate(linien[0]):
            p = genau.get((i, j))
            if p is not None or drin((x, y)):
                platz[(i, j)] = len(knoten)
                knoten.append(p or (x, y))
    for p in fuer_sich:
        if _platz_von(linien, p) is None and not any(_gleich(p, q) for q in knoten[len(platz):]):
            knoten.append(p)
    return knoten, platz, linien


def _knoten(modell: Modell, weite: float, drin: Callable[[Punkt], bool]
            ) -> Tuple[List[Punkt], Dict[Tuple[int, int], int], Linien]:
    """:func:`_netz` -- oder :class:`ZuVieleKnoten`, wenn es mehr als :data:`HOECHSTENS_KNOTEN` gäbe."""
    netz = _netz(modell, weite, drin)
    if netz is None:
        raise ZuVieleKnoten(_zu_viele(modell, weite, drin, T("weit über {HOECHSTENS_KNOTEN}",
                                                             HOECHSTENS_KNOTEN=HOECHSTENS_KNOTEN)))
    if len(netz[0]) > HOECHSTENS_KNOTEN:
        raise ZuVieleKnoten(_zu_viele(modell, weite, drin, str(len(netz[0]))))
    return netz


def _passt(modell: Modell, weite: float, drin: Callable[[Punkt], bool]) -> bool:
    """Ob das Raster der Weite ``weite`` höchstens :data:`HOECHSTENS_KNOTEN` Knoten hat."""
    netz = _netz(modell, weite, drin)
    return netz is not None and len(netz[0]) <= HOECHSTENS_KNOTEN


def _zu_viele(modell: Modell, weite: float, drin: Callable[[Punkt], bool], anzahl: str) -> str:
    """
    Der Satz, wenn das Raster zu fein ist -- mit der feinsten Rasterweite
    auf 5 cm, die passt: ab der, die die Fläche der Scheiben gibt, Schritt
    um Schritt gröber. Passt auch ein Raster nicht, das nur seine Ränder
    hätte, liegt es an den Linien durch Lager, Lasten und Ecken.
    """
    xs = [p[0] for s in modell.scheiben for p in s.ecken]
    ys = [p[1] for s in modell.scheiben for p in s.ecken]
    groesste = math.ceil(20.0 * max(max(xs) - min(xs), max(ys) - min(ys))) / 20.0 + 0.05
    if not _passt(modell, groesste, drin):
        return T("Mit der Rasterweite {weite:g} m lägen {anzahl} Knoten in der Scheibe – mehr als "
                 "{HOECHSTENS_KNOTEN} sucht das Werkzeug nicht. Auch ein gröberes Raster hilft "
                 "nicht: seine Linien gehen durch jedes Lager, jede Last und jede Ecke an einem "
                 "waagrechten oder senkrechten Rand, und das sind zu viele.",
                 weite=weite, anzahl=anzahl, HOECHSTENS_KNOTEN=HOECHSTENS_KNOTEN)
    flaeche = sum(abs(geo.flaeche(s.ecken)) for s in modell.scheiben)
    passt = max(math.ceil(20.0 * math.sqrt(flaeche / HOECHSTENS_KNOTEN)) / 20.0,
                math.floor(20.0 * weite + 1e-9) / 20.0 + 0.05)
    while passt < groesste and not _passt(modell, passt, drin):
        passt = round(passt + 0.05, 2)
    return T("Mit der Rasterweite {weite:g} m lägen {anzahl} Knoten in der Scheibe – mehr als "
             "{HOECHSTENS_KNOTEN} sucht das Werkzeug nicht. Bitte die Rasterweite mindestens "
             "{passt:g} m wählen.", weite=weite, anzahl=anzahl, HOECHSTENS_KNOTEN=HOECHSTENS_KNOTEN,
             passt=min(passt, groesste))


def _staebe(knoten: Sequence[Punkt], platz: Dict[Tuple[int, int], int], linien: Linien,
            liegt: Callable[[Punkt, Punkt], bool]) -> List[Tuple[int, int]]:
    """Je zwei Knoten ein Stab, wenn kein dritter auf ihm liegt und er ganz im Material ist (``liegt``)."""
    # Je Knoten und Richtung die Linien des Rasters unter und über ihm: die
    # unter ihm sind linien[s][:unter], die über ihm linien[s][ueber:].
    unter = [[bisect.bisect_left(linien[s], p[s] - geo.TOLERANZ) for s in (0, 1)] for p in knoten]
    ueber = [[bisect.bisect_right(linien[s], p[s] + geo.TOLERANZ) for s in (0, 1)] for p in knoten]
    fuer_sich = range(len(platz), len(knoten))
    staebe = []
    for a in range(len(knoten)):
        for b in range(a + 1, len(knoten)):
            pa, pb = knoten[a], knoten[b]
            zwischen: List[Optional[Tuple[int, int]]] = []
            for s in (0, 1):
                k, m = (a, b) if pa[s] <= pb[s] else (b, a)
                vorwaerts = abs(pb[s] - pa[s]) > geo.TOLERANZ
                zwischen.append((ueber[k][s], unter[m][s]) if vorwaerts else None)
            if zwischen == [None, None] or _auf_dem_raster(knoten, platz, linien, pa, pb, zwischen) \
                    or any(_auf_innen(knoten[k], pa, pb) for k in fuer_sich if k not in (a, b)):
                continue
            if liegt(pa, pb):
                staebe.append((a, b))
    return staebe


def _auf_dem_raster(knoten: Sequence[Punkt], platz: Dict[Tuple[int, int], int], linien: Linien,
                    a: Punkt, b: Punkt, zwischen: Sequence[Optional[Tuple[int, int]]]) -> bool:
    """
    Ob ein Knoten des Rasters auf der Strecke ``a → b`` liegt, nicht an
    ihren Enden. Er läge auf einer Linie zwischen den Enden: gesucht wird,
    wo die Strecke die Linien der Richtung kreuzt, in der weniger zwischen
    ihren Enden liegen -- ``zwischen`` sagt je Richtung, welche, ``None``
    in der Richtung, in der die Strecke nicht vorankommt.
    """
    s = min((s for s in (0, 1) if zwischen[s] is not None),
            key=lambda s: zwischen[s][1] - zwischen[s][0])
    quer = linien[1 - s]
    for m in range(*zwischen[s]):
        kreuzt = a[1 - s] + (linien[s][m] - a[s]) / (b[s] - a[s]) * (b[1 - s] - a[1 - s])
        n = bisect.bisect_left(quer, kreuzt)
        for r in (n - 1, n):
            k = platz.get((m, r) if s == 0 else (r, m)) if 0 <= r < len(quer) else None
            if k is not None and _auf_innen(knoten[k], a, b):
                return True
    return False


def _auf_innen(p: Punkt, a: Punkt, b: Punkt) -> bool:
    """Ob ``p`` auf der Strecke ``a → b`` liegt, nicht an ihren Enden."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    l2 = dx * dx + dy * dy
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / l2
    if not 0.0 < t < 1.0:
        return False
    return abs((p[0] - a[0]) * dy - (p[1] - a[1]) * dx) / math.sqrt(l2) <= geo.TOLERANZ \
        and min(math.dist(p, a), math.dist(p, b)) > geo.TOLERANZ


def im_material(modell: Modell, umrisse: Sequence[Sequence[Punkt]], a: Punkt, b: Punkt) -> bool:
    """
    Ob die Strecke ``a → b`` ganz im Material liegt: geteilt, wo sie einen
    Rand trifft, liegt jedes Stück ganz innen, ganz aussen oder auf einem
    Rand -- seine Mitte sagt, welches. Ein Stück auf einem Rand braucht
    Material auf einer Seite, :data:`NEBEN_DEM_RAND` daneben.
    """
    stellen = {0.0, 1.0}
    for ecken in umrisse:
        stellen.update(geo.schnittstellen(a, b, ecken))
    folge = sorted(stellen)
    dx, dy = b[0] - a[0], b[1] - a[1]
    quer = NEBEN_DEM_RAND / math.hypot(dx, dy)
    for t0, t1 in zip(folge, folge[1:]):
        if t1 - t0 < 1e-12:
            continue
        t = 0.5 * (t0 + t1)
        m = (a[0] + t * dx, a[1] + t * dy)
        if not modell.im_material(m):
            return False
        if any(geo.auf_rand(m, ecken) for ecken in umrisse) and not any(
                modell.im_material((m[0] - s * quer * dy, m[1] + s * quer * dx)) for s in (1, -1)):
            return False
    return True
