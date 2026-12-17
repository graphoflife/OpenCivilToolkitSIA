"""
opencivil/mauerwerk/produkte.py -- was eine Wand aus Mauerwerk an Produkten braucht.

VERANTWORTUNG:
Die Stückliste einer Wand (:func:`stueckliste`): je Öffnung mit einem
vorfabrizierten Sturz die Sturzbretter, unter den Brüstungen eine
Lagerfugenbewehrung und an jedem gehaltenen Rand Anschlussanker -- je Zeile
das Produkt, wo es hinkommt, seine Masse, die Menge, das Gewicht und woher
die Zahlen stammen. Dazu, was an einer Zeile nicht aufgeht: rot, was eine
Regel des Herstellers verletzt, sonst grau. Einen Widerstand rechnet hier
nichts; die zulässigen Lasten der Anker stehen da, wie das Handbuch sie
nennt.

QUELLEN (am 2026-11-28 als Webseite gelesen):
- «AGZ»: AGZ, Stahlton Sturzbrett, Technische Daten (www.agz.ch) -- Breiten,
  Gewichte und Längen der Sturzbretter.
- «Handbuch»: Ziegelindustrie Schweiz, Mauerwerkshandbuch 02/2020
  (handbuch.ziegelindustrie.ch). S. 21: die Lagerlängen alle 20 cm, das
  Auflager mindestens 15 cm je Seite, statt eines Bretts von 200 oder
  250 mm in der Regel zwei schmale, darüber vollfugig gemauert und bis dahin
  höchstens alle 1.20 m unterstellt. S. 30: die Anschlussanker AM, AB und
  AS mit ihren zulässigen Lasten. S. 33 bis 35: Murfor und Murinox, Stäbe
  von 3.05 m, je Seite mindestens 15 mm Mörtel neben dem Stab. S. 67:
  mindestens drei Anker je Geschoss.
- «Ancotech»: Ancotech, MURINOX Lagerfugenbewehrung (www.ancotech.ch) --
  für Wände von 70 bis 280 mm.
- SIA 266:2015: in bewittertem Sichtmauerwerk rät 5.2.2.2 zu nicht
  rostendem Stahl; neben einer Lagerfugenbewehrung verlangt 5.2.2.3 bis zur
  Oberfläche mindestens 15 mm Mörtel; trägt das Mauerwerk über einem Sturz
  mit, sind seine Stossfugen dort nach 5.3.4 in der Regel vollfugig.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Wo die Lagerfugenbewehrung liegt -- in der Lagerfuge unter jeder Brüstung,
0.5 m beidseitig über die Öffnung hinaus, Brüstungen gleicher Höhe in einem
Zug, die Stäbe ohne Übergreifen gezählt --; dass eine Wand mit hoher
Anforderung im Gebrauch bewittert ist und darum Murinox bekommt; die Wand ein
Geschoss hoch, darum drei Anker je gehaltenem Rand; die Anker 180 mm lang;
zwei Bretter verschiedener Breite, wo zwei gleiche die Dicke schlechter
decken.

EINHEITEN:
In m und kg; in den Texten Millimeter.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

from opencivil.core.sprache import T, verbunden
from opencivil.mauerwerk.modell import TOLERANZ, Anforderung, Rechteck, Seitenrand, Sturzart, Wand
from opencivil.stabwerk.system import Meldung

AGZ = "AGZ"
HANDBUCH = "Handbuch"
ANCOTECH = "Ancotech"

#: Die Quellen, wie sie unter der Stückliste stehen -- die Zeilen nennen sie kurz.
QUELLEN: Dict[str, str] = {
    AGZ: "AGZ, Stahlton Sturzbrett, Technische Daten (www.agz.ch)",
    HANDBUCH: "Ziegelindustrie Schweiz, Mauerwerkshandbuch 02/2020 (handbuch.ziegelindustrie.ch)",
    ANCOTECH: "Ancotech, MURINOX Lagerfugenbewehrung (www.ancotech.ch)",
}

# -- Sturzbretter ------------------------------------------------------------

#: Wie hoch ein Sturzbrett ist (AGZ).
BRETTHOEHE = 0.065
#: Die kürzeste Lagerlänge (AGZ) und der Schritt bis zur längsten (Handbuch, S. 21).
KUERZESTE, SCHRITT = 1.0, 0.2
#: Wie weit ein Sturzbrett je Seite mindestens aufliegt (Handbuch, S. 21).
AUFLAGER = 0.15
#: Ab dieser Dicke zwei schmale Bretter statt eines breiten (Handbuch, S. 21).
ZWEI_BRETTER_AB = 0.2
#: Decken die Bretter die Wand um mehr als das schlechter, sagt es ein Hinweis.
LUECKE = 0.025
#: So weit liegen die Stützen höchstens auseinander, bis die Übermauerung trägt (Handbuch, S. 21).
UNTERSTELLEN = 1.2


@dataclass(frozen=True)
class Sturzbrett:
    """
    Ein Format des Stahlton-Sturzbretts (AGZ): die Breite in m, das Gewicht
    in kg/m, die längste Lagerlänge in m -- die Längen ab Lager laufen von
    :data:`KUERZESTE` im :data:`SCHRITT` bis zu ihr -- und die Längen, die es
    nur auf schriftliche Bestellung gibt.
    """

    breite: float
    gewicht: float
    bis: float
    bestellung: Tuple[float, ...] = ()

    @property
    def name(self) -> str:
        return f"{self.breite * 1e3:.0f}/{BRETTHOEHE * 1e3:.0f}"

    @property
    def lager(self) -> Tuple[float, ...]:
        n = round((self.bis - KUERZESTE) / SCHRITT)
        return tuple(round(KUERZESTE + i * SCHRITT, 3) for i in range(n + 1))


#: Die Formate nach AGZ. Die Bretter von 200 und 250 mm fehlen: statt ihrer
#: nimmt man in der Regel zwei schmale (Handbuch, S. 21).
STURZBRETTER: Tuple[Sturzbrett, ...] = (
    Sturzbrett(0.075, 10.0, 1.6),
    Sturzbrett(0.100, 13.0, 3.0, (4.0, 5.0)),
    Sturzbrett(0.125, 16.0, 3.0, (4.0, 5.0, 6.0)),
    Sturzbrett(0.150, 20.0, 3.0, (4.0, 5.0, 6.0)),
    Sturzbrett(0.175, 23.0, 3.0, (4.0, 5.0, 6.0)),
)

# -- Lagerfugenbewehrung -----------------------------------------------------

#: Wie lang ein Stab Murfor oder Murinox ist (Handbuch, S. 33 und 35; Ancotech).
STAB = 3.05
#: Wie viel Mörtel je Seite mindestens neben dem Stab liegt (SIA 266:2015, 5.2.2.3).
DECKUNG = 0.015
#: So weit reicht die Bewehrung beidseitig über die Öffnung hinaus -- nach Vorgabe.
UEBERSTAND = 0.5
#: Für welche Dicken der Wand es Murinox gibt, in m (Ancotech).
MURINOX_DICKEN = (0.070, 0.280)


@dataclass(frozen=True)
class Murfor:
    """
    Ein Typ Murfor, feuerverzinkt: Breite und Längsdraht in m, Gewicht in
    kg/m. Sein Name, «Murfor 5/100», steht im Satz der Stückliste.
    """

    breite: float
    draht: float
    gewicht: float


#: Die Typen nach dem Handbuch, S. 34; der Stahl fliesst bei 520 N/mm².
MURFOR: Tuple[Murfor, ...] = (
    Murfor(0.050, 0.004, 0.29), Murfor(0.080, 0.004, 0.29), Murfor(0.100, 0.004, 0.30),
    Murfor(0.050, 0.005, 0.40), Murfor(0.100, 0.005, 0.41), Murfor(0.150, 0.005, 0.42),
    Murfor(0.180, 0.005, 0.43), Murfor(0.250, 0.005, 0.45),
)

# -- Anschlussanker ----------------------------------------------------------

#: Anker je gehaltenem Rand: mindestens drei je Geschoss (Handbuch, S. 67).
ANKER_JE_RAND = 3
#: Die Länge der Anker in m: die längere der beiden (Handbuch, S. 30) -- nach Vorgabe.
ANKERLAENGE = 0.18
#: Je Typ, woran er anschliesst, und seine zulässigen Lasten V und Z in kN (Handbuch, S. 30).
ANKER: Tuple[Tuple[str, str, float, float], ...] = (
    ("AM", T("an Mauerwerk"), 1.0, 0.5),
    ("AB", T("an eine Betonwand, gedübelt"), 1.0, 1.0),
    ("AS", T("an eine Betonwand, die Schiene einbetoniert"), 1.0, 1.0),
)


@dataclass(frozen=True)
class Zeile:
    """Eine Zeile der Stückliste -- ``gewicht`` in kg, ``None``, wo keines veröffentlicht ist."""

    produkt: str
    ort: str
    masse: str
    menge: str
    gewicht: Optional[float]
    quelle: str


@dataclass
class Stueckliste:
    """Die Zeilen und was zu ihnen zu sagen ist -- siehe Dateikopf."""

    zeilen: List[Zeile] = field(default_factory=list)
    meldungen: List[Meldung] = field(default_factory=list)

    @property
    def quellen(self) -> List[str]:
        """Die Quellen, auf die eine Zeile verweist, ausgeschrieben."""
        return [text for kurz, text in QUELLEN.items()
                if any(kurz in z.quelle for z in self.zeilen)]


def stueckliste(wand: Wand, t: float) -> Stueckliste:
    """Die Stückliste der Wand mit der Dicke ``t`` in m -- leer, solange sie kein Rechteck ist."""
    liste = Stueckliste()
    flaeche = wand.flaeche
    if flaeche is None:
        return liste
    _sturzbretter(liste, wand, t)
    _lagerfugen(liste, wand, flaeche, t)
    _anker(liste, wand)
    return liste


def bretter(t: float) -> Tuple[Sturzbrett, ...]:
    """
    Welche Bretter nebeneinander die Dicke ``t`` am besten decken, ohne
    vorzustehen: unter 200 mm eines, sonst zwei -- bei gleicher Deckung zwei
    gleiche. Leer, wenn keines schmal genug ist.
    """
    if t < ZWEI_BRETTER_AB - 1e-9:
        passend = [b for b in STURZBRETTER if b.breite <= t + 1e-9]
        return (passend[-1],) if passend else ()
    paare = [(a, b) for a in STURZBRETTER for b in STURZBRETTER
             if b.breite <= a.breite and a.breite + b.breite <= t + 1e-9]
    return max(paare, key=lambda p: (round(p[0].breite + p[1].breite, 6),
                                     -round(p[0].breite - p[1].breite, 6)))


def laenge(formate: Sequence[Sturzbrett], erforderlich: float) -> Tuple[Optional[float], bool]:
    """
    Die kürzeste Länge, mindestens ``erforderlich``, die es in jedem der
    Formate gibt, und ob nur auf Bestellung -- ``None``: keine ist so lang.
    """
    lager = set.intersection(*(set(f.lager) for f in formate))
    alle = set.intersection(*(set(f.lager) | set(f.bestellung) for f in formate))
    for menge, bestellt in ((lager, False), (alle, True)):
        laengen = [x for x in sorted(menge) if x >= erforderlich - 1e-9]
        if laengen:
            return laengen[0], bestellt
    return None, False


def _sturzbretter(liste: Stueckliste, wand: Wand, t: float) -> None:
    """Je Öffnung mit einem vorfabrizierten Sturz die Bretter über ihr."""
    oeffnungen = [o for o in wand.oeffnungen
                  if o.sturz is Sturzart.VORFABRIZIERT and o.rechteck is not None]
    if not oeffnungen:
        return
    formate = bretter(t)
    if not formate:
        liste.meldungen.append(Meldung(
            T("Für t_w = {t:.0f} mm gibt es kein Sturzbrett: das schmalste ist "
              "{sturzbretter_breite:.0f} mm breit.",
              t=t * 1000.0, sturzbretter_breite=STURZBRETTER[0].breite * 1000.0), fehler=False))
        return
    gedeckt = sum(f.breite for f in formate)
    if t - gedeckt > LUECKE + 1e-9:
        liste.meldungen.append(Meldung(
            T("Die Sturzbretter decken {gedeckt:.0f} der {t:.0f} mm der Wand.",
              gedeckt=gedeckt * 1000.0, t=t * 1000.0),
            fehler=False))
    namen = [f.name for f in formate]
    produkt = T("Stahlton-Sturzbrett {formate}",
                formate=namen[0] if len(set(namen)) == 1 else " + ".join(namen))
    for o in oeffnungen:
        b = o.rechteck.breite
        if o.a < AUFLAGER - 1e-9:
            liste.meldungen.append(Meldung(
                T("{o.name}: Das Sturzbrett liegt je Seite nur a = {o_a:.0f} mm auf; verlangt "
                  "sind {auflager:.0f} mm (Handbuch, S. 21).",
                  o=o, o_a=o.a * 1000.0, auflager=AUFLAGER * 1000.0)))
        erforderlich = b + 2.0 * o.a
        L, bestellt = laenge(formate, erforderlich)
        if L is None:
            liste.meldungen.append(Meldung(
                T("{o.name}: Kein Sturzbrett ist {erforderlich:.2f} m lang – b + 2·a mit b = "
                  "{b:.2f} m.", o=o, erforderlich=erforderlich, b=b), fehler=False))
            continue
        if bestellt:
            liste.meldungen.append(Meldung(
                T("{o.name}: {L:.2f} m lang gibt es das Sturzbrett nur auf schriftliche "
                  "Bestellung (AGZ).", o=o, L=L), fehler=False))
        liste.zeilen.append(Zeile(
            produkt=produkt, ort=o.name, masse=f"L = {L:.2f} m",
            menge=T("{len_formate} Stück", len_formate=len(formate)),
                                  gewicht=sum(f.gewicht for f in formate) * L,
            quelle=T("AGZ; Handbuch, S. 21")))
    liste.meldungen.append(Meldung(
        T("Über den Sturzbrettern trägt das Mauerwerk mit: dort auch die Stossfugen voll "
          "vermörteln (SIA 266:2015, 5.3.4; Handbuch, S. 21) und die Bretter, bis die "
          "Übermauerung trägt, höchstens alle {UNTERSTELLEN:.2f} m unterstellen (Handbuch, S. "
          "21).", UNTERSTELLEN=UNTERSTELLEN), fehler=False))


def _strecken(wand: Wand, flaeche: Rechteck) -> List[Tuple[float, float, float, List[str]]]:
    """
    Wo die Lagerfugenbewehrung liegt: je Höhe einer Brüstung die Strecken
    ``(y, x0, x1, Öffnungen)`` -- über jede Öffnung hinaus, so weit die Wand
    reicht, und was sich überlappt, in einem Zug.
    """
    je_hoehe: Dict[float, List[Tuple[float, float, str]]] = {}
    for o in wand.oeffnungen:
        r = o.rechteck
        if r is not None and r.y0 > flaeche.y0 + TOLERANZ:
            je_hoehe.setdefault(round(r.y0, 4), []).append(
                (max(flaeche.x0, r.x0 - UEBERSTAND), min(flaeche.x1, r.x1 + UEBERSTAND), o.name))
    strecken: List[Tuple[float, float, float, List[str]]] = []
    for y in sorted(je_hoehe):
        for x0, x1, name in sorted(je_hoehe[y]):
            if strecken and strecken[-1][0] == y and x0 <= strecken[-1][2] + TOLERANZ:
                _, a, b, namen = strecken[-1]
                strecken[-1] = (y, a, max(b, x1), namen + [name])
            else:
                strecken.append((y, x0, x1, [name]))
    return strecken


def _lagerfugen(liste: Stueckliste, wand: Wand, flaeche: Rechteck, t: float) -> None:
    """Die Lagerfugenbewehrung unter den Brüstungen: Murfor, im Regen Murinox."""
    strecken = _strecken(wand, flaeche)
    if not strecken:
        return
    if wand.anforderung is Anforderung.HOCH:
        if not MURINOX_DICKEN[0] - 1e-9 <= t <= MURINOX_DICKEN[1] + 1e-9:
            liste.meldungen.append(Meldung(
                T("Murinox gibt es für Wände von {murinox_dicken:.0f} bis {murinox_dicken2:.0f} "
                  "mm (Ancotech), nicht für t_w = {t:.0f} mm.",
                  murinox_dicken=MURINOX_DICKEN[0] * 1000.0, murinox_dicken2=MURINOX_DICKEN[1] *
                  1000.0, t=t * 1000.0), fehler=False))
            return
        produkt, je_meter = T("MURINOX für {t:.0f} mm, Edelstahl", t=t * 1000.0), None
        quelle = T("Ancotech; Handbuch, S. 35")
        liste.meldungen.append(Meldung(
            T("Edelstahl, weil die Wand mit hoher Anforderung im Gebrauch als bewittert gilt – "
              "nach Vorgabe, nicht nachgeschlagen; dort rät SIA 266:2015, 5.2.2.2 zu nicht "
              "rostendem Stahl."), fehler=False))
    else:
        passend = [m for m in MURFOR if m.breite <= t - 2.0 * DECKUNG + 1e-9]
        if not passend:
            liste.meldungen.append(Meldung(
                T("Für t_w = {t:.0f} mm ist Murfor zu breit: neben dem Stab braucht es je Seite "
                  "{deckung:.0f} mm Mörtel (SIA 266:2015, 5.2.2.3).",
                  t=t * 1000.0, deckung=DECKUNG * 1000.0), fehler=False))
            return
        m = max(passend, key=lambda m: (m.breite, m.draht))
        produkt = T("Murfor {draht:.0f}/{breite:.0f}, feuerverzinkt", draht=m.draht * 1e3,
                    breite=m.breite * 1e3)
        je_meter = m.gewicht
        quelle = T("Handbuch, S. 33–34; SIA 266:2015, 5.2.2.3")
    for y, x0, x1, namen in strecken:
        stueck = math.ceil((x1 - x0) / STAB - 1e-9)
        liste.zeilen.append(Zeile(
            produkt=produkt, ort=T("unter {namen}", namen=verbunden(namen, ", ")),
            masse=f"L = {x1 - x0:.2f} m",
            menge=T("{stueck} {stueck:Stab|Stäbe} à {STAB:.2f} m", stueck=stueck, STAB=STAB),
            gewicht=None if je_meter is None else stueck * STAB * je_meter, quelle=quelle))
    liste.meldungen.append(Meldung(
        T("Die Lagerfugenbewehrung liegt in der Lagerfuge unter jeder Brüstung und reicht "
          "{UEBERSTAND:.1f} m beidseitig über die Öffnung hinaus, die Stäbe ohne Übergreifen "
          "gezählt – nach Vorgabe, nicht nachgeschlagen.", UEBERSTAND=UEBERSTAND), fehler=False))


def _anker(liste: Stueckliste, wand: Wand) -> None:
    """An jedem gehaltenen Rand die Anschlussanker."""
    raender = [seite for seite, rand in ((T("links"), wand.links), (T("rechts"), wand.rechts))
               if rand is Seitenrand.GEHALTEN]
    for seite in raender:
        liste.zeilen.append(Zeile(
            produkt=T("Anschlussanker AM, AB oder AS"), ort=T("Rand {seite}", seite=seite),
            masse=f"L = {ANKERLAENGE * 1e3:.0f} mm", menge=T("{ANKER_JE_RAND} Stück",
                                                             ANKER_JE_RAND=ANKER_JE_RAND),
            gewicht=None, quelle=T("Handbuch, S. 30 und 67")))
    if raender:
        typen = verbunden([T("{typ} {wo}, V = {v:.1f} kN, Z = {z:.1f} kN", typ=typ, wo=wo, v=v, z=z)
                           for typ, wo, v, z in ANKER], "; ")
        liste.meldungen.append(Meldung(
            T("Anker braucht ein Rand, der an eine schon stehende Wand oder Stütze stösst; ist er"
              " mit ihr im Verband gemauert, braucht es keine. Zulässig sind je Anker: {typen} – "
              "Lasten des Gebrauchs, kein Widerstand der Bemessung; die Anker sind nicht "
              "nachgewiesen.", typen=typen),
            fehler=False))
        liste.meldungen.append(Meldung(
            T("Je Rand {ANKER_JE_RAND} Anker, {ankerlaenge:.0f} mm lang, weil die Wand als ein "
              "Geschoss gilt – nach Vorgabe, nicht nachgeschlagen.",
              ANKER_JE_RAND=ANKER_JE_RAND, ankerlaenge=ANKERLAENGE * 1000.0), fehler=False))
