"""
opencivil/durchstanzen/bewehrung.py -- wo die Durchstanzbewehrung liegt, und welche reicht.

VERANTWORTUNG:
Die Leisten um die gestützte Fläche und ihre Anker (:func:`leisten_anordnen`),
der äussere Nachweisschnitt um die äussersten Anker (:func:`aeussere_kandidaten`,
Figur 26) und die Suche nach der kleinsten Bewehrung des gewählten Systems
(:mod:`.systeme`), die alle Bedingungen erfüllt (:func:`bemessen`). Hier
steht keine Herleitung: der Nachweis (:mod:`.nachweis`) schreibt sie für die
Bewehrung, die hier gefunden wird.

DIE ANORDNUNG:
Die Leisten stehen senkrecht auf dem Rand der gestützten Fläche, an Ecken und
Rundungen radial. Ihre zweiten Anker liegen auf der Linie im Abstand r_2 um
die gestützte Fläche; entlang dieser Linie stehen zwei Leisten höchstens
e_max = 1.5·d_v auseinander (SIA 262:2025, 5.5.3.9), als Sehne gemessen. Auf
jeder geraden Seite steht an beiden Enden eine Leiste und dazwischen
gleichmässig so viele wie nötig, auf den Rundungen ebenso. Das ist der
Grundriss der Herstellerunterlagen, für Bügel ebenso; die Abstände der
Elemente sind die des Systems (:mod:`.systeme`). Wo hier «Anker» steht, ist
jedes Element gemeint, auch ein Bügelschenkel.

WELCHE LEISTEN ZÄHLEN (Gleichung (68)):
An einer langen Seite der gestützten Fläche zählt der Nachweisschnitt nur
1.5·d_v von jeder Ecke her (Figur 23a). Ebenso zählt in (68) nur eine
Leiste, die ihn dort quert, wo er zählt (:func:`vor_dem_schnitt`; Benutzer,
2026-12-03). Die übrigen stehen trotzdem: zwei Leisten stehen höchstens
e_max auseinander (5.5.3.9). Bis dahin zählten alle.

AN RÄNDERN UND AUSSPARUNGEN (:func:`setzen`):
Eine Leiste ist ein Stahlstück vom Rand der gestützten Fläche bis zu ihrem
letzten Anker: sie darf weder über den Plattenrand noch durch eine
Aussparung laufen, auch zwischen zwei Ankern nicht, und hält zu beiden die
Überdeckung c_nom (nach Vorgabe, nicht nachgeschlagen). Stösst sie an, endet
sie mit dem letzten Anker davor; behält sie die angerechneten Anker nicht
(Gleichung (68)), fällt sie weg. Ebenso fällt eine Leiste weg, deren
angerechnete Anker im Schatten einer Aussparung liegen, die näher als 5·d_v
am Nachweisschnitt ist: dort zählt der Schnitt nicht (Figur 23d), und
Bewehrung, die ihn quert, trägt nichts zur Stütze. Bis 2026-11-09 zählten nur
die Anker selbst, und eine Leiste konnte durch eine Aussparung laufen
(Benutzer).

AN STUFEN VON PLATTENBEREICHEN (:mod:`.bereiche`):
Eine Leiste hat eine Höhe; über eine Stufe kann sie nicht laufen. Sie bleibt
in den Bereichen, in denen ihr Ansatz liegt, und ausserhalb der anderen, je
mit c_nom von der Stufe -- wie von einer Aussparung (nach Vorgabe, nicht
nachgeschlagen).

DER ÄUSSERE SCHNITT (Figur 26):
Er läuft im Abstand 0.5·d_v,out um die äussersten Anker; von einer geraden
Strecke zwischen zwei äussersten Ankern zählen höchstens 1.5·d_v,out von
jedem Ende her. Das ist die Regel der Ecken grosser Stützen (Figur 23a), mit
den äussersten Ankern als Ecken -- gebaut wird er darum wie der Schnitt um
eine Stütze, deren Kern die konvexe Hülle der äussersten Anker und der
Stütze ist (:func:`~.schnitt.kandidaten_stuetze`). Am Plattenrand endet er
wie der innere, wenn er so kürzer wird.

EINHEITEN:
SI-Basis, Längen in m, Kräfte in N.
"""

from __future__ import annotations

import math
from collections import Counter
from dataclasses import dataclass, replace
from itertools import accumulate
from typing import TYPE_CHECKING, Any, Callable, List, Optional, Sequence, Tuple

from opencivil.durchstanzen import produkte
from opencivil.durchstanzen.schnitt import (
    Bogen, Halbebene, Kandidat, Nachweisschnitt, Punkt, Schatten, Strecke, Stuetzenflaeche,
    Stueck, kandidaten_stuetze, nachweisschnitt, zaehlt_bei,
)
from opencivil.core.ebene import konvexe_huelle
from opencivil.querschnitt.geometrie import abstand_strecke_polygon, abstand_strecke_rand, lage

if TYPE_CHECKING:
    from opencivil.durchstanzen.pruefung import Leistenpruefung
    from opencivil.durchstanzen.systeme import System

#: Angerechnet wird die Durchstanzbewehrung zwischen 0.35·d_v und d_v vom Rand
#: der gestützten Fläche (SIA 262:2025, 4.3.6.5.4, Gleichung (68)).
BEREICH_VON = 0.35

#: Von einer Strecke des äusseren Schnitts zwischen zwei äussersten Ankern
#: zählen höchstens 1.5·d_v,out von jedem Ende (SIA 262:2025, Figur 26).
ECKENBEREICH_AUSSEN = 1.5

#: Wie dicht die Suche die Leisten stellt, in Teilen von e_max: erst so weit
#: wie erlaubt, dann enger, wenn kein Durchmesser reicht.
DICHTEN = (1.0, 0.75, 0.5)


@dataclass(frozen=True)
class Leiste:
    """
    Eine Leiste: wo sie am Rand der gestützten Fläche ansetzt, wohin sie läuft
    und wie viele Anker sie trägt -- null heisst: so viele, wie es Abstände gibt.
    """

    wurzel: Punkt
    richtung: Punkt
    anzahl: int = 0
    zaehlt: bool = True
    """Ob sie den inneren Schnitt quert, wo er zählt -- nur dann zählt sie in (68)."""

    def bei(self, r: float) -> Punkt:
        """Wo sie im Abstand ``r`` vom Rand der gestützten Fläche liegt."""
        return (self.wurzel[0] + r * self.richtung[0], self.wurzel[1] + r * self.richtung[1])

    def anker(self, radien: Sequence[float]) -> List[Punkt]:
        """Die Anker im Abstand ``radien`` vom Rand der gestützten Fläche, so viele sie trägt."""
        return [self.bei(r) for r in (radien[:self.anzahl] if self.anzahl else radien)]


def _normale(a: Punkt, b: Punkt) -> Punkt:
    """Nach aussen, für einen Rand gegen den Uhrzeigersinn."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy)
    return (dy / L, -dx / L)


def leisten_anordnen(stuecke: Sequence[Stueck], r_2: float, e_max: float) -> List[Leiste]:
    """
    Die Leisten um eine gestützte Fläche -- ``stuecke`` ist der geschlossene
    Schnitt im Abstand ``r_2`` um sie (siehe Dateikopf).
    """
    orte: List[Tuple[Punkt, Punkt]] = []
    for st in stuecke:
        if isinstance(st, Strecke):
            n = max(1, math.ceil(st.laenge / e_max - 1e-9))
            richtung = _normale(st.a, st.b)
            orte += [((st.a[0] + (st.b[0] - st.a[0]) * i / n, st.a[1] + (st.b[1] - st.a[1]) * i / n),
                      richtung) for i in range(n + 1)]
        elif isinstance(st, Bogen):
            # So viele Teile, dass die Sehne zwischen zwei Leisten höchstens e_max ist.
            schritt = 2.0 * math.asin(min(1.0, e_max / (2.0 * st.radius)))
            n = max(1, math.ceil((st.bis - st.von) / schritt - 1e-9))
            for i in range(n + 1):
                w = st.von + (st.bis - st.von) * i / n
                orte.append((st.punkt(w), (math.cos(w), math.sin(w))))
    leisten: List[Leiste] = []
    gesehen: List[Punkt] = []
    for p, r in orte:
        if any(math.dist(p, q) < 1e-6 for q in gesehen):
            continue
        gesehen.append(p)
        leisten.append(Leiste((p[0] - r_2 * r[0], p[1] - r_2 * r[1]), r))
    return leisten


def vor_dem_schnitt(leisten: Sequence[Leiste], innen: Sequence[Stueck],
                    abstand: float) -> List[Leiste]:
    """
    Die Leisten, je mit ``zaehlt``: ob sie den inneren Schnitt ``innen``, der
    ``abstand`` vor dem Rand der gestützten Fläche liegt, dort queren, wo er
    zählt (siehe Dateikopf).
    """
    return [replace(l, zaehlt=zaehlt_bei(innen, l.bei(abstand))) for l in leisten]


def setzen(leisten: Sequence[Leiste], radien: Sequence[float], angerechnet: int, *,
           raender: Sequence[Halbebene], aussparungen: Sequence[Sequence[Punkt]],
           schatten: Sequence[Schatten], achse: Punkt, ueberdeckung: float,
           hindernisse: Sequence[Sequence[Punkt]] = (),
           innerhalb: Sequence[Sequence[Punkt]] = ()) -> List[Leiste]:
    """
    Die Leisten, wie sie liegen dürfen (siehe Dateikopf): jede so lang, wie sie
    die Überdeckung zum Plattenrand, zu jeder Aussparung und zu jeder Stufe
    hält -- mit ihren Ankern und mit dem Stahl dazwischen. ``hindernisse``
    sind die Bereiche, ausserhalb derer sie bleibt, ``innerhalb`` die, in
    denen sie bleibt. Wer nicht wenigstens die ersten ``angerechnet`` Anker
    behält oder mit ihnen im Schatten einer Aussparung liegt (Figur 23d),
    fällt weg.
    """
    def frei(p: Punkt, wurzel: Punkt) -> bool:
        return (all(h.n[0] * p[0] + h.n[1] * p[1] <= h.c - ueberdeckung for h in raender)
                and all(abstand_strecke_polygon(wurzel, p, a) >= ueberdeckung - 1e-9
                        for a in (*aussparungen, *hindernisse))
                and all(lage(p, b) > 0
                        and abstand_strecke_rand(wurzel, p, b) >= ueberdeckung - 1e-9
                        for b in innerhalb))

    def verdeckt(p: Punkt) -> bool:
        return any(s.enthaelt(math.atan2(p[1] - achse[1], p[0] - achse[0])) for s in schatten)

    gesetzt: List[Leiste] = []
    for l in leisten:
        anker = l.anker(radien)
        anzahl = 0
        for p in anker:
            if not frei(p, l.wurzel):
                break
            anzahl += 1
        if anzahl < angerechnet or any(verdeckt(p) for p in anker[:angerechnet]):
            continue
        gesetzt.append(replace(l, anzahl=anzahl))
    return gesetzt


def aeussere_kandidaten(leisten: Sequence[Leiste], radien: Sequence[float],
                        umriss: Sequence[Punkt], raender: Sequence[Halbebene],
                        d_v_out: float) -> List[Kandidat]:
    """Die Kandidaten des äusseren Schnitts (Figur 26) -- siehe Dateikopf."""
    aussen = [l.anker(radien)[-1] for l in leisten]
    huelle = konvexe_huelle(list(aussen) + list(umriss))
    return kandidaten_stuetze(Stuetzenflaeche(tuple(huelle)), 0.5 * d_v_out,
                              ECKENBEREICH_AUSSEN * d_v_out, raender)


# ===========================================================================
# Die Suche
# ===========================================================================


@dataclass(frozen=True)
class Vorschlag:
    """
    Eine Durchstanzbewehrung: System, Element, Höhe, Abstände, die Leisten und
    der äussere Schnitt um sie. Ob sie reicht, sagt ihre Prüfung
    (:class:`~.pruefung.Leistenpruefung`).
    """

    system: "System"
    typ: produkte.Element
    h_A: float
    abstaende: Tuple[float, ...]
    leisten: Tuple[Leiste, ...]
    anrechenbar: int
    """Wie viele Anker je Leiste zwischen 0.35·d_v und d_v liegen (Gleichung (68))."""

    aussen: Nachweisschnitt
    """Der äussere Schnitt um die äussersten Anker (Figur 26), mit d_v,out."""

    @property
    def radien(self) -> Tuple[float, ...]:
        """Die Abstände der Anker vom Rand der gestützten Fläche."""
        return tuple(accumulate(self.abstaende))

    @property
    def zaehlend(self) -> int:
        """Wie viele Leisten den inneren Schnitt queren, wo er zählt -- nur sie zählen in (68)."""
        return sum(1 for l in self.leisten if l.zaehlt)

    @property
    def A_sw(self) -> float:
        """Die anrechenbare Durchstanzbewehrung: zählende Leisten mal Anker im Bereich mal Fläche."""
        return self.zaehlend * self.anrechenbar * self.typ.flaeche

    @property
    def gruppen(self) -> List[Tuple[int, int]]:
        """Je Länge der Leisten -- Anker je Leiste -- wie viele es sind; die längsten zuerst."""
        return sorted(Counter(len(l.anker(self.radien)) for l in self.leisten).items(),
                      reverse=True)

    @property
    def name(self) -> str:
        """
        Wie das System ihn nennt: «12 × ancoPLUS DA3-0215», «12 × HDB ⌀14 mit
        3 Ankern», «12 × 3 Bügelschenkel ⌀10».
        """
        return self.system.name(self)


def anrechenbar(radien: Sequence[float], d_v: float) -> int:
    """Die Anker zwischen 0.35·d_v und d_v vom Rand der gestützten Fläche (Gleichung (68))."""
    return sum(1 for r in radien if BEREICH_VON * d_v - 1e-9 <= r <= d_v + 1e-9)


def mindestens(radien: Sequence[float], d_v: float, kuerzeste: int) -> int:
    """
    So viele Anker muss eine Leiste behalten: bis zum letzten angerechneten,
    und wenigstens so viele, wie die kürzeste Leiste des Systems hat.
    """
    bis = max((i + 1 for i, r in enumerate(radien) if r <= d_v + 1e-9), default=0)
    return max(bis, kuerzeste)


def bemessen(*, system: "System", d: float, d_v: float, d_v_out: float, h_A: float,
             r_2_zu: Callable[[float], Sequence[Stueck]], umriss: Sequence[Punkt],
             innen: Sequence[Stueck],
             raender: Sequence[Halbebene], aussparungen: Sequence[Sequence[Punkt]],
             schatten: Sequence[Schatten], achse: Punkt, ueberdeckung: float,
             pruefen: Callable[[Vorschlag], "Leistenpruefung"],
             hindernisse: Sequence[Sequence[Punkt]] = (),
             innerhalb: Sequence[Sequence[Punkt]] = (),
             stelle: Optional[Callable[[Punkt], Any]] = None) -> Optional["Leistenpruefung"]:
    """
    Die kleinste Bewehrung des Systems, die reicht, mit ihrer Prüfung: der
    kleinste Durchmesser, mit dem die Bewehrung trägt (66, 67), und dazu die
    kleinste Zahl Anker je Leiste, mit der der äussere Schnitt hält. Erst wenn
    kein Durchmesser trägt, stehen die Leisten dichter (:data:`DICHTEN`).
    ``pruefen`` rechnet die Prüfung eines Vorschlags (:mod:`.mit_bewehrung`);
    ``r_2_zu(r)`` gibt den geschlossenen Schnitt im Abstand r um die gestützte
    Fläche, ``innen`` den inneren Nachweisschnitt, 0.5·d_v vor ihr -- vor
    welchen seiner Teile eine Leiste zählt (:func:`vor_dem_schnitt`);
    ``schatten`` sind die Schatten der Aussparungen am inneren Schnitt
    (:func:`~.schnitt.schatten_am_schnitt`); ``hindernisse`` und
    ``innerhalb`` die Bereiche, ausserhalb und innerhalb derer die Leisten
    bleiben (:func:`setzen`); ``stelle`` sagt, wessen d an einem Punkt gilt
    -- damit zählt der äussere Schnitt je Stelle (:meth:`.bereiche.Dicken.an`).

    Reicht nichts, kommt der stärkste Versuch zurück -- die dichtesten Leisten
    mit dem grössten Durchmesser und neun Ankern --, und seine Prüfung sagt,
    was fehlt. ``None`` nur, wo das System nichts bietet: die Platte ist zu
    dünn, keine Höhe ist lieferbar, oder keine Leiste findet Platz.
    """
    typen = system.elemente(d, h_A)
    if not typen:
        return None
    r_2 = sum(system.abstaende(d, d_v, 2))

    # Der äussere Schnitt hängt nur an den Leisten, nicht am Durchmesser: einmal je Anordnung.
    gerechnet: dict = {}

    def aussen(leisten: Tuple[Leiste, ...], radien: Tuple[float, ...]) -> Nachweisschnitt:
        schluessel = (leisten, radien)
        if schluessel not in gerechnet:
            gerechnet[schluessel] = nachweisschnitt(
                aeussere_kandidaten(leisten, radien, umriss, raender, d_v_out),
                d_v=d_v_out, achse=achse, aussparungen=aussparungen, stelle=stelle)
        return gerechnet[schluessel]

    def versuch(alle: Sequence[Leiste], typ: produkte.Element,
                anzahl: int) -> Optional["Leistenpruefung"]:
        folge = system.abstaende(d, d_v, anzahl)
        radien = tuple(accumulate(folge))
        behalten = mindestens(radien, d_v, system.ANZAHLEN[0])
        leisten = tuple(setzen(alle, radien, behalten, raender=raender,
                               aussparungen=aussparungen, schatten=schatten, achse=achse,
                               ueberdeckung=ueberdeckung, hindernisse=hindernisse,
                               innerhalb=innerhalb))
        if not leisten:
            return None
        return pruefen(Vorschlag(system, typ, h_A, folge, leisten, anrechenbar(radien, d_v),
                                 aussen(leisten, radien)))

    def anordnen(dichte: float) -> List[Leiste]:
        return vor_dem_schnitt(leisten_anordnen(r_2_zu(r_2), r_2,
                                                dichte * produkte.TANGENTIAL * d_v),
                               innen, 0.5 * d_v)

    bester = None
    for dichte in DICHTEN:
        alle = anordnen(dichte)
        for typ in typen:
            for anzahl in system.ANZAHLEN:
                pruefung = versuch(alle, typ, anzahl)
                if pruefung is None or not pruefung.traegt:
                    # Mehr Anker heben den Bereich nicht -- der nächste Durchmesser.
                    break
                if pruefung.aussen_reicht:
                    return pruefung
                bester = pruefung
    if bester is not None:
        return bester
    return versuch(anordnen(DICHTEN[-1]), typen[-1], system.ANZAHLEN[-1])
