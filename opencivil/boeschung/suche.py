"""
opencivil/boeschung/suche.py -- der ungünstigste Gleitkreis eines Suchrasters.

VERANTWORTUNG:
Je Suchraster (:class:`~opencivil.boeschung.modell.Suchraster`) jeder seiner
Kreise -- jeder Mittelpunkt mit jedem Radius --, in Lamellen geschnitten und
nur bis zur Zahl F gerechnet, im ungünstigeren Lastfall und mit dem, was
Wände und Anker halten (:meth:`~opencivil.boeschung.rechner.Rechner.zahl`);
der ungünstigste davon und, wo verlangt, von ihm aus die Suche nach einem
noch ungünstigeren (:func:`raster_rechnen`). Die Herleitung mit allen
Lamellen entsteht danach nur für den Kreis, den die Suche fand
(:mod:`~opencivil.boeschung.werk`).

WAS ZÄHLT:
Ein Kreis zählt, wenn er einen Gleitkörper schneidet
(:mod:`~opencivil.boeschung.lamellen`), der mindestens t_min tief reicht --
gemessen in der Mitte seiner tiefsten Lamelle -- und der nicht zur Hälfte
oder mehr in einem ausgeschlossenen liegt (:func:`anteil_in`, :data:`ANTEIL`).
Die Hälfte ist nach Vorgabe, nicht nachgeschlagen: wer nur fallen liesse,
was ganz im ausgeschlossenen liegt, fände gleich daneben fast denselben
Körper wieder, ein paar Zentimeter länger -- so aber einen, der sich
wirklich unterscheidet. Was ganz in ihm liegt, fällt ohnehin.

DIE SUCHE -- nach Vorgabe, nicht nachgeschlagen:
Vom ungünstigsten Kreis des Rasters aus sucht ein Simplex nach Nelder und
Mead (:func:`kleinstes`): vier Kreise, der erste der des Rasters, die
anderen je um den Abstand der Mittelpunkte in x und y oder der Radien
daneben. Der ungünstigste der vier -- der mit dem grössten F -- wird
immer wieder ersetzt: an der Mitte der anderen gespiegelt, weiter
gestreckt, wo das hilft, sonst gestaucht; hilft nichts, rücken alle zum
besten hin. Liegen die vier weniger als 5 mm auseinander, beginnt sie beim
besten noch einmal, halb so weit, und endet, wo das nichts mehr bringt
oder sie 400 Kreise gerechnet hat -- dann sagt es ein grauer Hinweis
(:attr:`Rasterergebnis.angehalten`). Ein Kreis, der nicht zählt, ist für sie
keiner. Warum kein Schritt Richtung um Richtung: der ungünstigste Kreis
geht oft genau durch den Fuss der Böschung, und dort hat F einen Knick --
wer nur x, y oder r allein ändert, verlässt diese Kreise und findet nichts
Besseres, obwohl Mittelpunkt und Radius gemeinsam noch weiter könnten. Am
Hang des Buchs blieb eine solche Suche bei F = 1.159 stehen; der Simplex
findet 1.147, aus jedem Raster. Er findet den tiefsten Punkt der Mulde,
in der der Kreis des Rasters liegt -- eine andere Mulde nicht: die zeigt
das Raster.

AM RAND:
Liegt der ungünstigste Kreis des Rasters an dessen Rand -- sein Mittelpunkt
auf einer Seite des Vierecks, sein Radius der kleinste oder der grösste --,
kann draussen ein ungünstigerer liegen; das sagt :attr:`Rasterergebnis.am_rand`.

AM RAND DES SCHNITTS:
Reicht der Gleitkörper, den die Suche fand, bis an den Rand des Schnitts
(:func:`am_schnittrand`), kann dahinter ein ungünstigerer liegen: dort
endet der Schnitt, nicht der Boden.

AUSSCHLIESSEN:
Wer den gefundenen Kreis ausschliesst, bekommt einen Gleitkreis mit
Mittelpunkt und Radius auf den Zentimeter, wie im Zeichenfenster
(:func:`ausschliessend`). Er gilt nur, wenn der gefundene Körper zur
Hälfte oder mehr in seinem liegt -- dann fällt der gefundene aus der
nächsten Suche. Reicht der gefundene bis an den Rand des Schnitts, kann
der gerundete darüber hinaus ragen und schneidet keinen Gleitkörper mehr:
dann nimmt es ihn einen, notfalls zwei Zentimeter kleiner. Taugt keiner,
gibt es keinen.

EINHEITEN:
Orte und Radien in m.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Sequence, Tuple

from opencivil.boeschung.lamellen import Gleitflaeche, Gleitkoerper, gleitkoerper
from opencivil.boeschung.modell import Boeschung, Gleitkreis, Punkt, Suchraster
from opencivil.boeschung.rechner import Rechner
from opencivil.boeschung.verfahren import Lamellenverfahren
from opencivil.core.sprache import T

#: Ab welchem Anteil seiner Fläche in einem ausgeschlossenen ein Gleitkörper wegfällt.
ANTEIL = 0.5

#: Wie fein die Suche zuletzt schreitet, in m, und wie viele Kreise sie höchstens rechnet.
FEIN = 0.005
HOECHSTENS = 400

#: Auf wie viele Stellen nach dem Komma, in m, ein Kreis zum Ausschliessen gerundet wird.
STELLEN = 2

#: Wie nahe ein Gleitkörper dem Rand des Schnitts kommt, ehe er als dort gilt, in m.
SCHNITTRAND = 0.01

#: Was am Rand des Rasters liegen kann, je als Satzteil.
RAND_MITTE = T("sein Mittelpunkt auf einer Seite des Rasters")
RAND_KLEIN = T("sein Radius der kleinste")
RAND_GROSS = T("sein Radius der grösste")


@dataclass
class Rasterergebnis:
    """Was ein Suchraster ergab: jeder Mittelpunkt, der ungünstigste Kreis, die Suche."""

    raster: Suchraster
    mittelpunkte: List[List[Punkt]]
    """Wie :meth:`~opencivil.boeschung.modell.Suchraster.mittelpunkte`, ``[j][i]``."""

    radien: List[float]
    werte: List[List[Optional[float]]]
    """
    Je Mittelpunkt das kleinste F seiner Radien, ``[j][i]`` -- None, wo keiner
    zählt, ∞, wo nichts treibt.
    """

    anzahl: int = 0
    ohne_koerper: int = 0
    """Wie viele Kreise keinen Gleitkörper schneiden."""

    zu_flach: int = 0
    """Wie viele einen schneiden, der weniger tief reicht als t_min."""

    ausgeschlossen: int = 0
    """Wie viele einen schneiden, der ganz in einem ausgeschlossenen liegt."""

    bester: Optional[Gleitkreis] = None
    """Der ungünstigste Kreis des Rasters -- None, wo keiner zählt."""

    F_raster: float = math.inf
    am_rand: Tuple[str, ...] = ()
    """Woran der ungünstigste Kreis am Rand des Rasters liegt, je als Satzteil -- siehe Dateikopf."""

    gefunden: Optional[Gleitkreis] = None
    """Der ungünstigste Kreis nach der Suche -- ohne Suche der des Rasters."""

    F: float = math.inf
    gerechnet: int = 0
    """Wie viele Kreise die Suche rechnete, den ersten mitgezählt."""

    @property
    def zaehlen(self) -> int:
        """Wie viele Kreise des Rasters zählen."""
        return self.anzahl - self.ohne_koerper - self.zu_flach - self.ausgeschlossen

    @property
    def angehalten(self) -> bool:
        """Ob die Suche bei :data:`HOECHSTENS` anhielt, ehe der Simplex sich zusammenzog."""
        return self.gerechnet >= HOECHSTENS


def beschreibung(raster: Suchraster) -> str:
    """Was ein Raster rechnet, als Satzteil: «10 × 10 Mittelpunkte, je 11 Radien von 5.00 bis 15.00 m: 1100 Kreise»."""
    radien, n = raster.radien(), raster.n_x * raster.n_y
    mitten = T("ein Mittelpunkt") if n == 1 else T("{raster.n_x} × {raster.n_y} Mittelpunkte",
                                                raster=raster)
    je = (T("je ein Radius von {radius:.2f} m", radius=radien[0]) if len(radien) == 1
          else T("je {len_radien} Radien von {radien[0]:.2f} bis {radien2:.2f} m",
                 len_radien=len(radien), radien=radien, radien2=radien[-1]))
    kreise = n * len(radien)
    return T("{mitten}, {je}: {kreise} {kreise:Kreis|Kreise}", mitten=mitten, je=je, kreise=kreise)


def gruende(erg: Rasterergebnis) -> List[str]:
    """Warum Kreise des Rasters nicht zählen, je Grund wie viele: «489 schneiden keinen Gleitkörper»."""
    return [satz for n, satz in (
        (erg.ohne_koerper, T("{n} schneiden keinen Gleitkörper", n=erg.ohne_koerper)),
        (erg.zu_flach, T("{n} reichen weniger tief als t_min = {t_min:.2f} m", n=erg.zu_flach,
                         t_min=erg.raster.t_min)),
        (erg.ausgeschlossen, T("{n} liegen zur Hälfte oder mehr in einem ausgeschlossenen",
                               n=erg.ausgeschlossen))) if n]


def anteil_in(k: Gleitkoerper, aussen: Gleitkoerper) -> float:
    """
    Welcher Teil der Fläche des Gleitkörpers ``k`` in ``aussen`` liegt,
    Lamelle um Lamelle in ihrer Mitte: beide reichen bis zum Gelände, also
    liegt dort im anderen, was über der tieferen der beiden Gleitflächen steht.
    """
    von, bis = aussen.ein[0], aussen.aus[0]
    flaeche = drin = 0.0
    for l in k.lamellen:
        flaeche += l.b * l.h
        if von <= l.x <= bis:
            drin += l.b * max(0.0, min(l.h, l.y + l.h - aussen.unten(l.x)))
    return drin / flaeche if flaeche > 0.0 else 0.0


def ausschliessend(b: Boeschung, k: Gleitkoerper, gamma_w: float) -> Optional[Gleitkreis]:
    """
    Ein Gleitkreis, der den Gleitkörper ``k`` in der Böschung ``b``
    ausschliesst, auf :data:`STELLEN` gerundet -- siehe Dateikopf. None, wo
    keiner taugt.
    """
    kreis, eins = k.flaeche, 10.0 ** -STELLEN
    mitte = (round(kreis.mitte[0], STELLEN), round(kreis.mitte[1], STELLEN))
    for weniger in range(3):
        aus = Gleitkreis(kreis.name, mitte, round(kreis.r - weniger * eins, STELLEN))
        aussen = gleitkoerper(b, aus, gamma_w)
        if not isinstance(aussen, str) and anteil_in(k, aussen) >= ANTEIL:
            return aus
    return None


def am_schnittrand(b: Boeschung, k: Gleitkoerper) -> bool:
    """Ob der Gleitkörper ``k`` bis an den Rand des Schnitts reicht, bis auf :data:`SCHNITTRAND`."""
    links, rechts = b.breite or (k.ein[0], k.aus[0])
    return k.ein[0] <= links + SCHNITTRAND or k.aus[0] >= rechts - SCHNITTRAND


class Bewertung:
    """
    F einer Gleitfläche, wie die Suche es braucht -- eines Kreises oder eines
    Polygonzugs: None, wo sie nicht zählt -- und je Grund, wie oft
    (:attr:`ohne_koerper`, :attr:`zu_flach`, :attr:`ausgeschlossen`).
    """

    def __init__(self, rechner: Rechner, verfahren: Lamellenverfahren, t_min: float,
                 aussen: Sequence[Gleitkoerper]) -> None:
        self.rechner, self.verfahren = rechner, verfahren
        self.t_min, self.aussen = t_min, list(aussen)
        self.ohne_koerper = self.zu_flach = self.ausgeschlossen = 0

    def __call__(self, flaeche: Gleitflaeche) -> Optional[float]:
        k = self.rechner.koerper(flaeche)
        if isinstance(k, str):
            self.ohne_koerper += 1
            return None
        if max(l.h for l in k.lamellen) < self.t_min:
            self.zu_flach += 1
            return None
        if any(anteil_in(k, a) >= ANTEIL for a in self.aussen):
            self.ausgeschlossen += 1
            return None
        return self.rechner.zahl(k, self.verfahren)


def raster_rechnen(rechner: Rechner, raster: Suchraster, verfahren: Lamellenverfahren,
                   aussen: Sequence[Gleitkoerper] = ()) -> Rasterergebnis:
    """
    Jeder Kreis des Rasters ``raster`` in der Böschung des ``rechner``, der
    ungünstigste und die Suche von ihm aus -- siehe Dateikopf. ``aussen``
    sind die Gleitkörper der ausgeschlossenen Kreise.
    """
    mitten, radien = raster.mittelpunkte(), raster.radien()
    bewerten = Bewertung(rechner, verfahren, raster.t_min, aussen)
    werte: List[List[Optional[float]]] = []
    bestes: Tuple[float, Optional[Tuple[int, int, int]]] = (math.inf, None)
    for j, reihe in enumerate(mitten):
        werte.append([])
        for i, mitte in enumerate(reihe):
            kleinstes: Optional[float] = None
            for n, r in enumerate(radien):
                F = bewerten(Gleitkreis(raster.name, mitte, r))
                if F is None:
                    continue
                kleinstes = F if kleinstes is None else min(kleinstes, F)
                if bestes[1] is None or F < bestes[0]:
                    bestes = (F, (i, j, n))
            werte[-1].append(kleinstes)
    erg = Rasterergebnis(raster, mitten, radien, werte, anzahl=len(radien) * sum(map(len, mitten)),
                         ohne_koerper=bewerten.ohne_koerper, zu_flach=bewerten.zu_flach,
                         ausgeschlossen=bewerten.ausgeschlossen)
    if bestes[1] is None:
        return erg
    i, j, n = bestes[1]
    erg.bester = Gleitkreis(raster.name, mitten[j][i], radien[n])
    erg.F_raster = erg.F = bestes[0]
    erg.gefunden = erg.bester
    erg.am_rand = _am_rand(raster, i, j, n)
    if raster.suchen and math.isfinite(erg.F):
        _weiter(erg, Bewertung(rechner, verfahren, raster.t_min, aussen))
    return erg


def _am_rand(raster: Suchraster, i: int, j: int, n: int) -> Tuple[str, ...]:
    """Woran der Kreis ``(i, j, n)`` am Rand des Rasters liegt -- siehe Dateikopf."""
    rand = []
    if (raster.n_x > 1 and i in (0, raster.n_x - 1)) or (raster.n_y > 1 and j in (0, raster.n_y - 1)):
        rand.append(RAND_MITTE)
    if raster.n_r > 1 and n == 0:
        rand.append(RAND_KLEIN)
    if raster.n_r > 1 and n == raster.n_r - 1:
        rand.append(RAND_GROSS)
    return tuple(rand)


def _weiter(erg: Rasterergebnis, bewerten: Bewertung) -> None:
    """Die Suche vom ungünstigsten Kreis des Rasters aus -- siehe Dateikopf."""
    raster, kreis = erg.raster, erg.bester
    xs = [x for x, _ in raster.ecken]
    ys = [y for _, y in raster.ecken]
    schritte = [(max(xs) - min(xs)) / max(1, raster.n_x - 1),
                (max(ys) - min(ys)) / max(1, raster.n_y - 1),
                (raster.r_max - raster.r_min) / max(1, raster.n_r - 1)]
    # Wo das Raster in einer Richtung keine Weite hat, beginnt sie dort wie in der weitesten.
    schritte = [s if s > FEIN else max(max(schritte), 10 * FEIN) for s in schritte]

    def F(p: Sequence[float]) -> Optional[float]:
        return bewerten(Gleitkreis(raster.name, (p[0], p[1]), p[2])) if p[2] > 0.0 else None

    punkt, wert, gerechnet = kleinstes(F, (*kreis.mitte, kreis.r), erg.F, schritte, hoechstens=HOECHSTENS)
    erg.gefunden = Gleitkreis(raster.name, (punkt[0], punkt[1]), punkt[2])
    erg.F, erg.gerechnet = wert, gerechnet


#: Eine Ecke des Simplex: die Stelle und f dort.
Ecke = Tuple[Tuple[float, ...], float]


def kleinstes(f: Callable[[Sequence[float]], Optional[float]], start: Sequence[float],
              wert: float, schritte: Sequence[float], fein: float = FEIN,
              hoechstens: int = HOECHSTENS) -> Tuple[Tuple[float, ...], float, int]:
    """
    Wo ``f`` von ``start`` aus am kleinsten wird -- mit einem Simplex nach
    Nelder und Mead, die Ecken zu Beginn je um ``schritte`` neben dem Start,
    und von seinem besten Punkt aus noch einmal halb so weit, solange das
    etwas bringt (siehe Dateikopf); höchstens ``hoechstens`` Stellen.
    ``wert`` ist f am Start; None heisst, an einer Stelle gilt f nicht. Gibt
    die Stelle, ihren Wert und wie viele Stellen gerechnet wurden.
    """
    gesehen: Dict[Tuple[float, ...], float] = {tuple(round(v, 9) for v in start): wert}
    # Auch wie oft gefragt wurde: kommt der Simplex nur noch an Stellen, die er
    # schon kennt, endet er trotzdem.
    gefragt = [0]

    def an(p: Tuple[float, ...]) -> float:
        gefragt[0] += 1
        schluessel = tuple(round(v, 9) for v in p)
        if schluessel not in gesehen:
            w = f(p)
            gesehen[schluessel] = math.inf if w is None else w
        return gesehen[schluessel]

    def weiter() -> bool:
        return len(gesehen) < hoechstens and gefragt[0] < 10 * hoechstens

    beste: Ecke = (tuple(start), wert)
    weite = list(schritte)
    while weiter():
        neu = _simplex(an, beste, weite, fein, weiter)
        if not neu[1] < beste[1]:
            break
        beste, weite = neu, [s / 2.0 for s in weite]
    return beste[0], beste[1], len(gesehen)


def _simplex(an: Callable[[Tuple[float, ...]], float], start: Ecke, weite: Sequence[float],
             fein: float, weiter: Callable[[], bool]) -> Ecke:
    """Ein Lauf des Simplex von ``start`` aus, bis seine Ecken näher als ``fein`` beisammen liegen."""
    n = len(start[0])
    ecken: List[Ecke] = [start]
    for d in range(n):
        p = start[0][:d] + (start[0][d] + weite[d],) + start[0][d + 1:]
        ecken.append((p, an(p)))
    while weiter():
        ecken.sort(key=lambda e: e[1])
        bester, (schlecht, w_schlecht) = ecken[0], ecken[-1]
        if max(abs(a - b) for p, _ in ecken[1:] for a, b in zip(p, bester[0])) < fein:
            break
        mitte = [sum(p[d] for p, _ in ecken[:-1]) / n for d in range(n)]

        def entlang(t: float) -> Ecke:
            p = tuple(m + t * (m - s) for m, s in zip(mitte, schlecht))
            return p, an(p)

        gespiegelt = entlang(1.0)
        if gespiegelt[1] < bester[1]:
            gestreckt = entlang(2.0)
            ecken[-1] = gestreckt if gestreckt[1] < gespiegelt[1] else gespiegelt
        elif gespiegelt[1] < ecken[-2][1]:
            ecken[-1] = gespiegelt
        else:
            gestaucht = entlang(0.5 if gespiegelt[1] < w_schlecht else -0.5)
            if gestaucht[1] < min(gespiegelt[1], w_schlecht):
                ecken[-1] = gestaucht
            else:
                ecken = [bester] + [_zu(an, bester[0], p) for p, _ in ecken[1:]]
    return min(ecken, key=lambda e: e[1])


def _zu(an: Callable[[Tuple[float, ...]], float], ziel: Tuple[float, ...], p: Tuple[float, ...]) -> Ecke:
    """Die Ecke ``p``, halb zum ``ziel`` gerückt."""
    q = tuple(z + 0.5 * (a - z) for z, a in zip(ziel, p))
    return q, an(q)
