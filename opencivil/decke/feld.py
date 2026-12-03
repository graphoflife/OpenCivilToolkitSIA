"""
opencivil/decke/feld.py -- die Schnittkräfte der Platte an einer Stelle.

VERANTWORTUNG:
Aus den Durchlaufträgern eines Falls, was an einer Stelle der Platte wirkt: die
Momente ``m_x``, ``m_y``, ``m_xy`` je Meter, die Querkräfte ``v_x``,
``v_y`` je Meter und daraus die erforderlichen Biegewiderstände. Dazu die
Lastverteilelemente über Stützen und unter Einzellasten.

WO BILDER UND BERICHT HINSEHEN:
An den Proben eines Falls (:func:`proben`): dem Schwerpunkt jeder Zelle der
Bilder (:func:`zellen_von`) und den Stellen, an denen ein Durchlaufträger springt
oder seine grössten Werte hat (:func:`stellen`). Dort sucht :func:`extrem`
den grössten und den kleinsten Wert -- für das Bild und den Bericht
derselbe. Wie sich die Werte über eine Zelle ändern, sagt
:func:`gefaelle`; damit verläuft die Farbe im Bild, statt in jeder Zelle
zu stehen (Benutzer, 2026-11-16).

VOM STREIFEN ZUR PLATTE:
Ein Streifen der Breite ``b`` in Richtung ``n`` trägt mit dem Moment ``M``
und der Querkraft ``V``; je Meter sind das ``m = M/b`` und ``v = V/b``, in
seiner Richtung ``n``. In den Achsen x, y wird daraus mit dem Winkel ``φ``
von ``n`` gegen x -- die Transformation der Stahlbeton II, 7.2 Platten,
Folie 14, rückwärts gelesen, mit ``m_n = m`` und ``m_t = m_nt = 0``::

    m_x  = m · cos²φ
    m_y  = m · sin²φ
    m_xy = m · sinφ · cosφ

Ein Streifen in x trägt also nur ``m_x``, einer in y nur ``m_y``; ein
schiefer Streifen trägt mit ``m_η`` auch ein Drillmoment ``m_xy``. An einer
Stelle zählen alle Streifen, die über sie gehen -- je Richtung ein
Feldstreifen und jeder Träger, in dessen Fläche sie liegt.

BIEGEWIDERSTÄNDE:
Nach der linearisierten Normalmomenten-Fliessbedingung, ``k = k' = 1``
(Folien 9 und 10) -- in der Norm SIA 262:2025, 4.3.2.6, (34), als Näherung
für Bewehrung in x und y und nicht zu grosse Drillmomente. Weicht die
Hauptbeanspruchung deutlich von der Bewehrung ab, etwa bei schiefen
Streifen, verlangt 4.3.2.5, das zu beachten::

    m_x,u  ≥  m_x + |m_xy|      m'_x,u ≥ −m_x + |m_xy|
    m_y,u  ≥  m_y + |m_xy|      m'_y,u ≥ −m_y + |m_xy|

Was negativ herauskommt, braucht keine Bewehrung: null.

LASTVERTEILELEMENTE (Folie 38):
Über einer Stütze tragen die Streifen in den Stützenbereich ``l_x × l_y``,
als läge dort eine gleichmässige Pressung. Damit die Stützenkraft ``Q``
als Punkt hineinpasst, braucht der Bereich zusätzlich::

    m'_x,u ≥ Q/8 · l_x/l_y          m_x,u ≥ (1/(2π) − 1/8) · Q · l_x/l_y
    m'_y,u ≥ Q/8 · l_y/l_x          m_y,u ≥ (1/(2π) − 1/8) · Q · l_y/l_x

Unter einer Einzellast gilt dasselbe mit vertauschten Seiten: die
gleichmässige Last ist dort, wo die Streifen sie tragen, und der Punkt,
wo die Last angreift.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, Dict, List, Sequence, Tuple

from opencivil.decke import geometrie as geo
from opencivil.decke.geometrie import Punkt
from opencivil.decke.modell import Punktlast
from opencivil.decke.rechnung import Ergebnis, Fallergebnis
from opencivil.decke.streifen import Streifen
from opencivil.decke.durchlauftraeger import wert
from opencivil.stabwerk.verlauf import vorderste_extreme

#: Der positive Widerstand je Last eins im Lastverteilelement: ``1/(2π) − 1/8``, auf der Folie 0.034.
POSITIV_JE_LAST = 1.0 / (2.0 * math.pi) - 1.0 / 8.0

#: Was ein Bild der Platte zeigen kann: je Name das Feld von :class:`Schnittkraefte`.
GROESSEN = {"m_x": "mx", "m_y": "my", "m_xy": "mxy", "v_x": "vx", "v_y": "vy", "v_0": "v0"}

#: Die erforderlichen Biegewiderstände (:func:`widerstaende`) als Grössen,
#: je das Feld von :class:`Widerstaende`: unten und oben, gestrichen.
WIDERSTANDSGROESSEN = {"m_xu": "mxu", "m_yu": "myu", "m_xu_oben": "mxu_oben", "m_yu_oben": "myu_oben"}

#: Was ein Bild der Platte zeigt: die Schnittkräfte und die erforderlichen Biegewiderstände.
BILDGROESSEN = (*GROESSEN, *WIDERSTANDSGROESSEN)

#: So weit innerhalb eines Stücks liegt die Stelle an seinem Ende, in m: weiter als
#: :data:`~opencivil.decke.durchlauftraeger.GLEICH`, so dass links und rechts eines Sprungs beide zählen.
INNEN = 1e-6

#: So viele Zellen hat ein Bild über die längere Seite der Decke mindestens --
#: breitere Streifen werden dafür geteilt. Mehr machten die Bilder gross: bei
#: 40 waren es für die Decke des Kolloquiums 4 (9 m, Streifen 0.25 m) 3168
#: Zellen und 330 kB.
ZELLEN = 24

#: So weit rückt eine Ecke einer Zelle zu ihrem Schwerpunkt, bevor dort gerechnet wird, in m:
#: weiter als :data:`~opencivil.decke.geometrie.TOLERANZ`, so dass sie in der Zelle liegt und
#: nicht auf dem Rand des Streifens oder Trägers daneben.
ECKE_INNEN = 1e-4

#: Eine Stelle der Platte mit ihren Schnittkräften.
Probe = Tuple[Punkt, "Schnittkraefte"]


@dataclass(frozen=True)
class Schnittkraefte:
    """An einer Stelle: Momente in Nm/m, Querkräfte in N/m."""

    mx: float = 0.0
    my: float = 0.0
    mxy: float = 0.0
    vx: float = 0.0
    vy: float = 0.0

    @property
    def v0(self) -> float:
        """Die Hauptquerkraft ``√(v_x² + v_y²)``."""
        return math.hypot(self.vx, self.vy)

    def groesse(self, name: str) -> float:
        """Die Grösse ``name`` aus :data:`GROESSEN` oder :data:`WIDERSTANDSGROESSEN`."""
        if name in WIDERSTANDSGROESSEN:
            return getattr(widerstaende(self), WIDERSTANDSGROESSEN[name])
        return getattr(self, GROESSEN[name])

    def __add__(self, andere: "Schnittkraefte") -> "Schnittkraefte":
        return Schnittkraefte(self.mx + andere.mx, self.my + andere.my, self.mxy + andere.mxy,
                              self.vx + andere.vx, self.vy + andere.vy)


@dataclass(frozen=True)
class Widerstaende:
    """Die erforderlichen Biegewiderstände in Nm/m: unten (positiv) und oben (gestrichen)."""

    mxu: float
    myu: float
    mxu_oben: float
    myu_oben: float


def in_xy(m: float, v: float, n: Punkt) -> Schnittkraefte:
    """Moment und Querkraft je Meter eines Streifens in Richtung ``n`` -- in den Achsen x, y."""
    c, s = n
    return Schnittkraefte(m * c * c, m * s * s, m * s * c, v * c, v * s)


def an_stelle(ergebnis: Ergebnis, fall: Fallergebnis, p: Punkt) -> Schnittkraefte:
    """
    Die Schnittkräfte an der Stelle ``p``: je Richtung der Feldstreifen, in
    dem sie liegt, und jeder Träger, in dessen Fläche sie liegt. An der
    Grenze zweier Feldstreifen zählt der mit dem grösseren ``τ``.
    """
    heraus = Schnittkraefte()
    zerlegung = ergebnis.zerlegung
    for r in zerlegung.richtungen:
        tau = geo.skalar(p, r.t)
        feld = zerlegung.feldstreifen(r)
        streifen = next((s for s in feld if s.von <= tau < s.bis), None)
        if streifen is None and feld and abs(tau - max(s.bis for s in feld)) <= geo.TOLERANZ:
            streifen = max(feld, key=lambda s: s.bis)
        if streifen is not None:
            heraus = heraus + _beitrag(fall, streifen, p)
    for u in zerlegung.traeger:
        if geo.innen(p, u.gebiet):
            heraus = heraus + _beitrag(fall, u, p)
    return heraus


def _beitrag(fall: Fallergebnis, streifen, p: Punkt) -> Schnittkraefte:
    s = geo.skalar(p, streifen.richtung.n)
    for t in streifen.durchlauftraeger:
        if t.s0 - geo.TOLERANZ <= s <= t.s1 + geo.TOLERANZ:
            ergebnis = fall.durchlauftraeger.get(t.name)
            if ergebnis is None:
                return Schnittkraefte()
            lokal = min(max(s - t.s0, 0.0), t.L)
            return in_xy(wert(ergebnis.stuecke, "M", lokal) / streifen.breite,
                         wert(ergebnis.stuecke, "V", lokal) / streifen.breite, streifen.richtung.n)
    return Schnittkraefte()


def widerstaende(k: Schnittkraefte) -> Widerstaende:
    """Die erforderlichen Biegewiderstände nach der linearisierten Fliessbedingung, ``k = 1``."""
    d = abs(k.mxy)
    return Widerstaende(max(0.0, k.mx + d), max(0.0, k.my + d), max(0.0, -k.mx + d), max(0.0, -k.my + d))


# ===========================================================================
# Proben: wo Bilder und Bericht hinsehen
# ===========================================================================


def zellen_von(ergebnis: Ergebnis) -> List[List[Punkt]]:
    """
    Die Zellen der Bilder: je Gruppe die Feldstreifen ihrer beiden
    Richtungen, die breiten geteilt (:data:`ZELLEN`), gekreuzt und mit den
    konvexen Stücken ihrer Platten geschnitten. So liegt jede Zelle in
    einem Streifen jeder Richtung, und ihr Wert gilt für sie ganz.
    """
    z = ergebnis.zerlegung
    ecken = [p for platte in ergebnis.decke.platten for p in platte.ecken]
    weite = max(max(p[0] for p in ecken) - min(p[0] for p in ecken),
                max(p[1] for p in ecken) - min(p[1] for p in ecken)) / ZELLEN
    heraus: List[List[Punkt]] = []
    for gruppe in z.gruppen:
        r1, r2 = gruppe.richtungen
        baender1, baender2 = (_baender(z.feldstreifen(r), weite) for r in (r1, r2))
        for stueck in gruppe.stuecke:
            for a1, b1 in baender1:
                band = geo.im_band(stueck, r1.t, a1, b1)
                for a2, b2 in baender2 if band else ():
                    zelle = geo.im_band(band, r2.t, a2, b2)
                    if zelle:
                        heraus.append(zelle)
    return heraus


def _baender(streifen: Sequence[Streifen], weite: float) -> List[Tuple[float, float]]:
    """Die Feldstreifen einer Richtung quer in Bänder, keines breiter als ``weite``."""
    heraus = []
    for s in streifen:
        n = max(1, math.ceil(s.breite / weite - 1e-9))
        heraus.extend((s.von + s.breite * i / n, s.von + s.breite * (i + 1) / n) for i in range(n))
    return heraus


def stellen(ergebnis: Ergebnis, fall: Fallergebnis) -> List[Punkt]:
    """
    Wo ein Durchlaufträger des Falls springt oder ein Extremum hat, auf der Mittellinie
    seines Streifens: an den Enden jedes Stücks -- knapp innerhalb
    (:data:`INNEN`) -- und wo die Querkraft oder die Last null wird. Wo nur
    ein Streifen trägt, liegen dort die grössten und kleinsten m und v genau;
    wo sich zwei überlagern, in der Nähe.
    """
    heraus: List[Punkt] = []
    for streifen in ergebnis.zerlegung.streifen:
        for t in streifen.durchlauftraeger:
            durchlauftraeger = fall.durchlauftraeger.get(t.name)
            for stueck in durchlauftraeger.stuecke if durchlauftraeger is not None else ():
                orte = [stueck.x0 + INNEN, stueck.x1 - INNEN] if stueck.x1 - stueck.x0 > 2.0 * INNEN else []
                orte += stueck.V.nullstellen(stueck.x0, stueck.x1) + stueck.p_y.nullstellen(stueck.x0, stueck.x1)
                heraus.extend(streifen.richtung.punkt(t.s0 + s, streifen.mitte) for s in orte)
    return heraus


def proben(ergebnis: Ergebnis, fall: Fallergebnis, zellen: Sequence[Sequence[Punkt]]) -> List[Probe]:
    """
    Wo Bilder und Bericht die Platte im Fall ansehen, je mit den
    Schnittkräften dort: zuerst die Schwerpunkte der ``zellen``
    (:func:`zellen_von`), in ihrer Folge, dann die Stellen
    (:func:`stellen`), die in einer Platte liegen.
    """
    platten = [list(p.ecken) for p in ergebnis.decke.platten]
    orte = [geo.schwerpunkt(z) for z in zellen]
    orte += [p for p in stellen(ergebnis, fall) if any(geo.innen(p, v) for v in platten)]
    return [(p, an_stelle(ergebnis, fall, p)) for p in orte]


def gefaelle(ergebnis: Ergebnis, fall: Fallergebnis, zelle: Sequence[Punkt],
             probe: Probe) -> Dict[str, Tuple[float, float]]:
    """
    Wie sich jede Grösse (:data:`BILDGROESSEN`) über eine Zelle ändert, je
    ``(∂/∂x, ∂/∂y)`` in ihrer Einheit je m: das Gefälle der Ebene durch den
    Wert der ``probe`` in ihrem Schwerpunkt, die die Werte an ihren Ecken --
    knapp innen, :data:`ECKE_INNEN` -- nach den kleinsten Quadraten am
    besten trifft. Nur für das Bild.

    In einer Zelle trägt je Richtung ein Streifen, und ein Träger deckt
    sie ganz oder gar nicht (:func:`zellen_von`): ihre Werte folgen dort je
    einem Polynom längs des Streifens. Auf einem Rechteck hat die Ebene
    dann das Gefälle der Sehne, bei einer Parabel gleich der Ableitung im
    Schwerpunkt, und Nachbarn im selben Streifen treffen sich an der
    gemeinsamen Kante bis auf die Krümmung über eine Zelle.
    """
    mitte, k = probe
    orte = [_nach_innen(p, mitte) for p in zelle]
    abstaende = [(x - mitte[0], y - mitte[1]) for x, y in orte]
    sxx = sum(dx * dx for dx, _ in abstaende)
    sxy = sum(dx * dy for dx, dy in abstaende)
    syy = sum(dy * dy for _, dy in abstaende)
    det = sxx * syy - sxy * sxy
    if det <= 1e-12 * (sxx + syy) ** 2:
        return {g: (0.0, 0.0) for g in BILDGROESSEN}
    ecken = [an_stelle(ergebnis, fall, p) for p in orte]
    heraus: Dict[str, Tuple[float, float]] = {}
    for g in BILDGROESSEN:
        mittig = k.groesse(g)
        dw = [e.groesse(g) - mittig for e in ecken]
        bx = sum(dx * w for (dx, _), w in zip(abstaende, dw))
        by = sum(dy * w for (_, dy), w in zip(abstaende, dw))
        heraus[g] = ((syy * bx - sxy * by) / det, (sxx * by - sxy * bx) / det)
    return heraus


def _nach_innen(p: Punkt, mitte: Punkt) -> Punkt:
    """``p``, um :data:`ECKE_INNEN` zur ``mitte`` gerückt -- höchstens um die Hälfte des Wegs."""
    d = math.hypot(p[0] - mitte[0], p[1] - mitte[1])
    if d <= 0.0:
        return p
    f = min(ECKE_INNEN, 0.5 * d) / d
    return (p[0] + (mitte[0] - p[0]) * f, p[1] + (mitte[1] - p[1]) * f)


def extrem(proben: Sequence[Probe],
           aus: Callable[[Schnittkraefte], float]) -> Tuple[Tuple[Punkt, float], Tuple[Punkt, float]]:
    """
    ``((Ort, kleinster), (Ort, grösster))`` dessen, was ``aus`` aus den
    Schnittkräften liest -- bei gleichen Werten die vordere Probe.
    """
    return vorderste_extreme([(p, aus(k)) for p, k in proben])


@dataclass(frozen=True)
class Bild:
    """
    Was ein Bild der Platte von einem Fall zeigt, in beiden Verfahren gleich:
    ``zellen``, je Zelle ihre Ecken; ``mitten``, je Zelle ihr Schwerpunkt mit
    den Schnittkräften dort; ``gefaelle``, je Zelle und Grösse
    ``(∂/∂x, ∂/∂y)`` in ihrer Einheit je m; ``proben``, wo der grösste und
    der kleinste Wert gesucht werden.
    """

    zellen: List[List[Punkt]]
    mitten: List[Probe]
    gefaelle: List[Dict[str, Tuple[float, float]]]
    proben: List[Probe]


def bild(ergebnis: Ergebnis, fall: Fallergebnis) -> Bild:
    """Das Bild der Streifenmethode: ihre Zellen (:func:`zellen_von`) und die Proben des Falls (:func:`proben`)."""
    zellen = zellen_von(ergebnis)
    alle = proben(ergebnis, fall, zellen)
    mitten = alle[:len(zellen)]
    return Bild(zellen, mitten, [gefaelle(ergebnis, fall, z, p) for z, p in zip(zellen, mitten)], alle)


# ===========================================================================
# Lastverteilelemente
# ===========================================================================


@dataclass(frozen=True)
class Lastverteilelement:
    """
    Ein Lastverteilelement ``lx × ly`` um ``ort``: was es zusätzlich an
    Biegewiderstand braucht, in Nm/m -- ``oben`` für negative, ``unten`` für
    positive Momente, je in x und y.
    """

    name: str
    art: str
    """``stuetze`` oder ``einzellast``."""

    ort: Punkt
    lx: float
    ly: float
    Q: float
    """Die Kraft, die es bündelt, in N: die Stützenkraft nach oben, die Einzellast nach unten positiv."""

    @property
    def ecken(self) -> List[Punkt]:
        return geo.achsrechteck(self.ort, self.lx, self.ly)

    def zusatz(self) -> Tuple[Tuple[float, float], Tuple[float, float]]:
        """
        ``((oben_x, unten_x), (oben_y, unten_y))``: das zusätzliche negative
        Moment (≤ 0) und das zusätzliche positive (≥ 0), je Richtung.
        """
        # Eine Einzellast ist eine Stütze, die nach unten zieht: oben und unten tauschen.
        gestuetzt = self.Q if self.art == "stuetze" else -self.Q
        heraus = []
        for verhaeltnis in (self.lx / self.ly, self.ly / self.lx):
            werte = (-gestuetzt * verhaeltnis / 8.0, POSITIV_JE_LAST * gestuetzt * verhaeltnis)
            heraus.append((min(werte), max(werte)))
        return heraus[0], heraus[1]


def lastverteilelemente(ergebnis: Ergebnis, fall: Fallergebnis) -> List[Lastverteilelement]:
    """Je Stütze mit Kraft und je Einzellast des Falls ein Lastverteilelement."""
    heraus: List[Lastverteilelement] = []
    for st in ergebnis.decke.stuetzen:
        Q = fall.stuetzenkraft(st.name)
        if not Q:
            continue
        lo_x, hi_x = geo.bereich(ergebnis.zerlegung.stuetzenbereiche[st.name], (1.0, 0.0))
        lo_y, hi_y = geo.bereich(ergebnis.zerlegung.stuetzenbereiche[st.name], (0.0, 1.0))
        heraus.append(Lastverteilelement(st.name, "stuetze", st.ort, hi_x - lo_x, hi_y - lo_y, Q))
    for last, faktor in _einzellasten(ergebnis, fall.name):
        heraus.append(Lastverteilelement(last.name, "einzellast", last.ort, last.lx, last.ly, faktor * last.wert))
    return heraus


def _einzellasten(ergebnis: Ergebnis, name: str) -> Sequence[Tuple[Punktlast, float]]:
    """Die Einzellasten eines Lastfalls oder einer Kombination, mit ihrem Beiwert."""
    decke = ergebnis.decke
    faelle = {lf.name: lf for lf in decke.lastfaelle}
    if name in faelle:
        anteile = {name: 1.0}
    else:
        kombination = next((k for k in decke.kombinationen if k.name == name), None)
        anteile = dict(kombination.faktoren) if kombination else {}
    return [(last, faktor) for lf_name, faktor in anteile.items() if faktor and lf_name in faelle
            for last in faelle[lf_name].lasten if isinstance(last, Punktlast)]
