"""
opencivil/fundament/schnitte.py -- die Schnitte im Fundament: Biegung, Querkraft, Durchstanzen.

VERANTWORTUNG:
Wo das Fundament geschnitten wird und was dort wirkt und widersteht, in
Zahlen -- die Herleitung schreiben die Nachweise (:mod:`.nachweise`).

- **Biegung**: am Anschnitt, am Rand der Stütze oder Wand, in x und y, je
  Seite; beim Anzug auch am Beginn der Schräge und auf ihr, wo die Höhe
  abnimmt. Die Bewehrung liegt über die ganze Breite der Sohle (nach
  Vorgabe, nicht nachgeschlagen); der Beton drückt oben über die Breite, die
  der Querschnitt dort hat, im Spannungsblock (SIA 262:2025, 4.2.1.5,
  Figur 12): Tiefe 0.85·x, Spannung f_cd.
- **Querkraft** ohne Bügel: der erste Schnitt d_v/2 vom Anschnitt
  (4.3.3.2.1), beim Anzug weitere bis zum Rand, je mit der Höhe am Schnitt.
  d gilt in der Mitte, für k_d, und d_v gemittelt über die Breite, für den
  Widerstand. Die geneigte Oberseite hilft nicht (4.3.3.1.4).
- **Durchstanzen** beim Einzelfundament: der geschlossene Schnitt d_v/2 um
  die Stütze (4.3.6.2.2), beim Anzug dazu Schnitte weiter aussen mit der
  kleinsten Höhe auf ihnen (Figur 24b); in einer Bodenplatte der Schnitt
  0.5·d_v der Platte vor der einspringenden Ecke, innerhalb des Umrisses der
  Vertiefung (Figur 24c).

Die Lasten im Beton kommen aus der Pressung der Stützenlasten allein
(:attr:`.bauteil.Lastfall.beton`).

EINHEITEN:
SI-Basis: m, N, Pa. Beim Streifen je Meter.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Optional, Sequence, Tuple

from opencivil.core import ebene
from opencivil.core.ebene import Punkt
from opencivil.durchstanzen.schnitt import (
    ECKENBEREICH, Auswertung, Halbebene, Kandidat, Stuetzenflaeche, auswerten,
    kandidat_polygon, kandidaten_stuetze,
)
from opencivil.fundament.geometrie import Form, Geometrie, Querschnittsform, quer
from opencivil.fundament.pressung import Pressung
from opencivil.nachweis.querkraft_ohne_buegel import Widerstandspunkt, widerstand
from opencivil.querschnitt.platte import Richtung
from opencivil.querschnitt.werkstoffgesetz import BLOCKANTEIL

#: So viele Schnitte legt die Rechnung auf die Schräge eines Anzugs.
AUF_DER_SCHRAEGE = 8


# ===========================================================================
# Biegung
# ===========================================================================


@dataclass(frozen=True)
class Biegewiderstand:
    """Der Spannungsblock und was er trägt: A_s·f_yd am Hebel z."""

    A_s: float
    F_s: float
    A_c: float
    """Die gedrückte Fläche, F_s/f_cd."""
    a: float
    """Die Tiefe des Blocks."""
    tiefe: float
    """Wie tief sein Schwerpunkt vom gedrückten Rand liegt."""
    x: float
    z: float
    M_Rd: float


def biegewiderstand(form: Querschnittsform, A_s: float, f_yd: float, f_cd: float, d: float, *,
                    von_oben: bool = True) -> Optional[Biegewiderstand]:
    """
    Der Biegewiderstand der Bewehrung ``A_s`` bei der statischen Höhe ``d``
    -- ``None``, wo der Block den Querschnitt sprengt oder über die Bewehrung
    reicht.
    """
    F_s = A_s * f_yd
    A_c = F_s / f_cd
    block = form.block(A_c, von_oben=von_oben)
    if block is None:
        return None
    a, tiefe = block
    z = d - tiefe
    if z <= 0.0:
        return None
    return Biegewiderstand(A_s, F_s, A_c, a, tiefe, a / BLOCKANTEIL, z, F_s * z)


@dataclass(frozen=True)
class Biegestelle:
    """Ein Schnitt der Biegung quer zu ``richtung``, ``s`` von der Achse, auf der Seite ``seite``."""

    richtung: Richtung
    s: float
    seite: int
    anschnitt: bool
    M: float
    """Das Moment der Pressung jenseits, um den Schnitt -- über die ganze Breite."""
    h_s: float
    d: float
    form: Querschnittsform
    breite: float
    """Die Breite der Sohle quer zum Schnitt: über sie liegt die Bewehrung."""
    widerstand: Optional[Biegewiderstand]

    @property
    def grad(self) -> float:
        if self.widerstand is None:
            return 0.0
        return math.inf if self.M <= 0.0 else self.widerstand.M_Rd / self.M


def biegestellen(g: Geometrie, r: Richtung) -> List[Tuple[float, bool]]:
    """
    Wo die Biegung geschnitten wird, als Abstand von der Achse und ob es der
    Anschnitt ist: dort immer, beim Anzug dazu am Beginn der Schräge und auf
    ihr.
    """
    stellen = [(g.anschnitt(r), True)]
    if g.form is Form.ANZUG:
        anfang = g.c(r) / 2.0 + g.a_A
        rand = g.B(r) / 2.0
        if anfang > g.anschnitt(r) + 1e-9:
            stellen.append((anfang, False))
        schritt = (rand - anfang) / (AUF_DER_SCHRAEGE + 1)
        stellen += [(anfang + i * schritt, False) for i in range(1, AUF_DER_SCHRAEGE + 1)]
    return stellen


def biegung(g: Geometrie, druck: Pressung, r: Richtung, *, a_s: float, d_von_h, f_yd: float,
            f_cd: float) -> List[Biegestelle]:
    """
    Je Stelle und Seite das Moment und der Widerstand; ``d_von_h`` gibt die
    statische Höhe zur Höhe am Schnitt.
    """
    breite = g.B(quer(r)) if not g.streifen else 1.0
    ergebnis = []
    for s, anschnitt in biegestellen(g, r):
        h_s = g.hoehe_im_schnitt(r, s)
        d = d_von_h(h_s)
        form = g.querschnitt(r, s)
        wid = biegewiderstand(form, a_s * breite, f_yd, f_cd, d)
        for seite in (1, -1):
            _, M = druck.jenseits(r, s, seite)
            ergebnis.append(Biegestelle(r, s, seite, anschnitt, M, h_s, d, form, breite, wid))
    return ergebnis


def massgebend(stellen: Sequence) -> object:
    """Die Stelle mit dem kleinsten Grad -- bei gleichem die erste."""
    return min(stellen, key=lambda s: s.grad)


def abgehoben(druck: Pressung) -> List[Punkt]:
    """Der Teil der Sohle, unter dem die Fuge klafft: wo die Ebene nicht positiv ist."""
    if druck.k_x == 0.0 and druck.k_y == 0.0:
        return [] if druck.sigma_0 > 0.0 else druck.sohle
    return ebene.halbebene(druck.sohle, (druck.k_x, druck.k_y), -druck.sigma_0)


def jenseits_flaeche(punkte: Sequence[Punkt], r: Richtung, s: float,
                     seite: int) -> Tuple[float, float]:
    """
    Was vom Vieleck ``punkte`` jenseits des Schnitts quer zu ``r`` im
    Abstand ``s`` liegt: seine Fläche und deren Moment um den Schnitt.
    """
    from opencivil.fundament.pressung import momente

    if len(punkte) < 3:
        return 0.0, 0.0
    n = (-float(seite), 0.0) if r is Richtung.X else (0.0, -float(seite))
    teil = ebene.halbebene(punkte, n, -s)
    m = momente(teil)
    erstes = m.S_x if r is Richtung.X else m.S_y
    return m.A, seite * erstes - s * m.A


# ===========================================================================
# Querkraft
# ===========================================================================


@dataclass(frozen=True)
class Querkraftstelle:
    """Ein Schnitt der Querkraft: was wirkt und was widersteht, über die ganze Breite."""

    richtung: Richtung
    s: float
    seite: int
    erster: bool
    V: float
    M: float
    h_s: float
    d: float
    d_v: float
    breite: float
    m_Rd: float
    punkt: Widerstandspunkt

    @property
    def V_Rd(self) -> float:
        return self.punkt.v_Rd * self.breite

    @property
    def grad(self) -> float:
        if self.V <= 0.0:
            return math.inf
        return self.V_Rd / self.V


def erster_schnitt(anschnitt: float, d_v_bei) -> float:
    """
    ``s`` mit ``s − Anschnitt = d_v(s)/2`` (SIA 262:2025, 4.3.3.2.1) -- die
    Höhe kann am Schnitt schon abnehmen.
    """
    s = anschnitt + d_v_bei(anschnitt) / 2.0
    for _ in range(20):
        neu = anschnitt + d_v_bei(s) / 2.0
        if abs(neu - s) < 1e-12:
            break
        s = neu
    return s


def d_v_im_schnitt(g: Geometrie, r: Richtung, s: float, d_von_h) -> float:
    """d_v am Schnitt ``s``: d zur Höhe dort, weniger, was die mittlere Höhe längs des Schnitts fehlt."""
    h_s = g.hoehe_im_schnitt(r, s)
    return d_von_h(h_s) - (h_s - g.mittlere_hoehe(r, s))


def querkraftstellen(g: Geometrie, r: Richtung, d_von_h) -> List[float]:
    """
    Wo die Querkraft geschnitten wird, als Abstand von der Achse: d_v/2 vom
    Anschnitt, beim Anzug dazu weitere auf der Schräge bis zum Rand -- leer,
    wo der erste jenseits des Rands liegt. Die Zeichnung legt sie ebenso.
    """
    rand = g.B(r) / 2.0
    erster = erster_schnitt(g.anschnitt(r), lambda s: d_v_im_schnitt(g, r, s, d_von_h))
    if erster >= rand:
        return []
    stellen = [erster]
    if g.form is Form.ANZUG:
        schritt = (rand - erster) / (AUF_DER_SCHRAEGE + 1)
        stellen += [erster + i * schritt for i in range(1, AUF_DER_SCHRAEGE + 1)]
    return stellen


def querkraft(g: Geometrie, druck: Pressung, r: Richtung, *, a_s: float, d_von_h,
              f_yd: float, f_cd: float, E_s: float, tau_cd: float,
              k_g: float) -> List[Querkraftstelle]:
    """Je Schnitt und Seite Querkraft und Widerstand -- leer, wo der erste Schnitt jenseits des Rands liegt."""
    breite = g.B(quer(r)) if not g.streifen else 1.0
    stellen = querkraftstellen(g, r, d_von_h)
    ergebnis = []
    for s in stellen:
        h_s = g.hoehe_im_schnitt(r, s)
        d = d_von_h(h_s)
        d_v = d_v_im_schnitt(g, r, s, d_von_h)
        wid = biegewiderstand(g.querschnitt(r, s), a_s * breite, f_yd, f_cd, d)
        m_Rd = 0.0 if wid is None else wid.M_Rd / breite
        for seite in (1, -1):
            V, M = druck.jenseits(r, s, seite)
            punkt = widerstand(M_Ed=M / breite, N_Ed=0.0, h=h_s, d=d, d_v=d_v, tau_cd=tau_cd,
                               f_yd=f_yd, E_s=E_s, k_g=k_g, m_Rd=m_Rd)
            ergebnis.append(Querkraftstelle(r, s, seite, s == stellen[0], V, M, h_s, d, d_v,
                                            breite, m_Rd, punkt))
    return ergebnis


# ===========================================================================
# Durchstanzen
# ===========================================================================


@dataclass(frozen=True)
class Rundschnitt:
    """Ein Nachweisschnitt um die Stütze: ``abstand`` von ihrem Rand, mit seinem d_v."""

    abstand: float
    d_v: float
    auswertung: Auswertung

    @property
    def u(self) -> float:
        return self.auswertung.u

    @property
    def flaeche(self) -> float:
        return self.auswertung.flaeche

    @property
    def polygon(self) -> List[Punkt]:
        return ebene.gegen_uhrzeiger(list(self.auswertung.kandidat.umschlossen))


def stuetzenflaeche(g: Geometrie) -> Stuetzenflaeche:
    """Die Stütze um die Achse: ein Rechteck mit Radius null, rund ein Punkt mit dem halben Durchmesser."""
    if g.rund:
        return Stuetzenflaeche(((0.0, 0.0),), g.c_x / 2.0)
    a, b = g.c_x / 2.0, g.c_y / 2.0
    return Stuetzenflaeche(((-a, -b), (a, -b), (a, b), (-a, b)))


def raender(g: Geometrie) -> Tuple[Halbebene, ...]:
    """Die vier Ränder der Sohle: was jenseits liegt, zählt nicht."""
    bx, by = g.B_x / 2.0, g.B_y / 2.0
    return (Halbebene((1.0, 0.0), bx), Halbebene((-1.0, 0.0), bx),
            Halbebene((0.0, 1.0), by), Halbebene((0.0, -1.0), by))


def rundschnitt(g: Geometrie, abstand: float, d_v: float) -> Rundschnitt:
    """
    Der geschlossene Schnitt im Abstand ``abstand`` um die Stütze: was über
    die Sohle hinausreicht, zählt nicht. Ein Schnitt, der zum Rand läuft
    (Figur 22d), gilt hier nicht: unter einem Fundament ist der Rand frei und
    die Pressung drückt von unten (nach Vorgabe, nicht nachgeschlagen).
    """
    kandidaten = kandidaten_stuetze(stuetzenflaeche(g), abstand, ECKENBEREICH * d_v, raender(g))
    geschlossen: Kandidat = next(k for k in kandidaten if k.raender == 0)
    return Rundschnitt(abstand, d_v, auswerten(geschlossen, d_v=d_v, achse=(0.0, 0.0)))


def rundschnitte(g: Geometrie, d_mittel) -> List[Rundschnitt]:
    """
    Die Nachweisschnitte um die Stütze: d_v/2 von ihrem Rand, beim Anzug
    dazu weitere bis kurz vor den Rand der Sohle, je mit dem d_v der
    kleinsten Höhe auf ihnen (Figur 24b). ``d_mittel`` gibt d_v zu einer
    Höhe. Die Zeichnung legt sie ebenso.
    """
    def d_v_bei(abstand: float) -> float:
        return d_mittel(kleinste_hoehe(g, abstand))

    erster = d_v_bei(0.0) / 2.0
    for _ in range(20):
        erster = d_v_bei(erster) / 2.0
    abstaende = abstaende_im_anzug(g, erster) if g.form is Form.ANZUG else [erster]
    return [rundschnitt(g, a, d_v_bei(a)) for a in abstaende if d_v_bei(a) > 0.0]


def abstaende_im_anzug(g: Geometrie, erster: float) -> List[float]:
    """
    Beim Anzug die Abstände der Schnitte vom Rand der Stütze: der erste,
    dann bis kurz vor den Rand der Sohle.
    """
    grenze = min(g.B_x - g.c_x, g.B_y - g.c_y) / 2.0
    if erster >= grenze:
        return [erster]
    schritt = (grenze - erster) / (AUF_DER_SCHRAEGE + 1)
    return [erster + i * schritt for i in range(AUF_DER_SCHRAEGE + 1)]


def kleinste_hoehe(g: Geometrie, abstand: float) -> float:
    """Die kleinste Höhe auf dem Schnitt ``abstand`` vom Rand der Stütze: wo der Anzug steiler fällt."""
    if g.form is not Form.ANZUG:
        return g.h
    return min(g.hoehe_im_schnitt(Richtung.X, g.c_x / 2.0 + abstand),
               g.hoehe_im_schnitt(Richtung.Y, g.c_y / 2.0 + abstand))


def schnitt_der_platte_am_streifen(g: Geometrie, d_vP: float) -> float:
    """
    Am Streifen in einer Bodenplatte: der Schnitt der Querkraft in der
    Platte, 0.5·d_v vor der einspringenden Ecke, als Abstand von der Achse.
    """
    return g.B_x / 2.0 + g.u - 0.5 * d_vP


def schnitt_in_der_platte(g: Geometrie, d_vP: float) -> Optional[Kandidat]:
    """
    Der Schnitt in der Bodenplatte (Figur 24c): 0.5·d_v der Platte innerhalb
    des Umrisses der Vertiefung an der Unterkante der Platte, wo die Platte
    einspringt -- ``None``, wo neben der Stütze kein 0.5·d_v Platz bleibt.
    """
    halb_x = g.breite_oben(Richtung.X) / 2.0 - 0.5 * d_vP
    halb_y = g.breite_oben(Richtung.Y) / 2.0 - 0.5 * d_vP
    if halb_x < g.c_x / 2.0 + 0.5 * d_vP or halb_y < g.c_y / 2.0 + 0.5 * d_vP:
        return None
    ecken = [(-halb_x, -halb_y), (halb_x, -halb_y), (halb_x, halb_y), (-halb_x, halb_y)]
    return kandidat_polygon("platte", ecken, ECKENBEREICH * d_vP)
