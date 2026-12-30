"""
opencivil/einwirkungen/wind.py -- die Windlast nach SIA 261:2020, Kap. 6.

VERANTWORTUNG:
Aus dem Ort (:class:`Windort`) und dem Gebäude der Staudruck q_p am höchsten
Punkt; mit den Beiwerten einer Tabelle des Anhangs C
(:mod:`.windbeiwerte`) daraus je Windrichtung der Druck auf jede Fläche,
aussen und innen, und die Kräfte auf das ganze Gebäude (:func:`rechne`).

QUELLE:
SIA 261:2020, am Seitenbild gelesen (S. 29 bis 33): Gl. (11) bis (15),
Tabelle 4; q_p gilt über die ganze Höhe (6.2.2.3); c_red nach 6.3.2 und
6.3.3, c_d nach 6.3.5. Figur 9 gibt c_red nur als Kurven: :data:`KURVEN`
ist im Bild ausgemessen, auf etwa 0.003 genau, dazwischen gilt die Gerade
-- über β im Logarithmus. Die ψ aus SIA 260:2013, Tabelle 2.

VORZEICHEN:
Druck drückt auf die Fläche und ist positiv, Sog zieht und ist negativ
(6.2.2.5); innen ebenso, gegen die Innenseite. Aussen weniger innen ist,
was auf die Wand wirkt. Q_1 wirkt quer zum First nach rechts, Q_2 längs
nach vorn, Q_3 nach unten.

EINHEITEN:
Längen in m, Winkel in Grad, Drücke in kN/m², Kräfte in kN.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

from opencivil.core.einheiten import groesstes
from opencivil.core.sprache import T, normstelle
from opencivil.core.wahl import Wahl
from opencivil.einwirkungen.schnee import SIA, Dach, Dachform
from opencivil.einwirkungen.windbeiwerte import TABELLEN, Beiwerte, Paar, Tabelle, naechste
from opencivil.stabwerk.system import Meldung

SIA_STAUDRUCK = f"{SIA}, 6.2.1.1, Gl. (11)"
SIA_PROFIL = f"{SIA}, 6.2.1.2, Gl. (12), Tabelle 4"
SIA_WINDKARTE = "SIA 261:2020, Anhang E"
SIA_DRUCK = f"{SIA}, 6.2.2.1, Gl. (13)"
SIA_HOEHE = f"{SIA}, 6.2.2.3"
SIA_KRAFT = f"{SIA}, 6.2.3.2, Gl. (15)"
SIA_EXZENTRISCH = f"{SIA}, 6.2.3.4"
SIA_C_RED = f"{SIA}, 6.3.3, Figur 9"
SIA_C_D = f"{SIA}, 6.3.5"
SIA_ANHANG_C = "SIA 261:2020, Anhang C"

#: ψ_0, ψ_1 und ψ_2 des Winds (SIA 260:2013, Tabelle 2).
PSI = (0.6, 0.5, 0.0)
#: Ab dieser Höhe gilt in der Kategorie IV das Profil der Kategorie III, in m.
STADT_BIS = 30.0
#: Bis zu dieser Höhe ist c_d = 1.0, und mit Wänden oder Rahmen bis zur zweiten, in m (6.3.5) --
#: diese nur, solange das Gebäude nicht höher ist als viermal seine Länge im Wind.
C_D_BIS, C_D_WAENDE_BIS, C_D_SCHLANK = 15.0, 100.0, 4.0
#: Weicht ein Verhältnis um mehr als diesen Faktor von der Tabelle ab oder eine Neigung um mehr
#: Grad, sagt es ein Hinweis. Nach Vorgabe, nicht aus der Norm.
FORM_FAKTOR, FORM_NEIGUNG = 2.0, 15.0

#: c_red aus Figur 9: je β = b/h oder d/h die Punkte (h in m, c_red).
KURVEN = {
    0.1: ((5.5, 0.966), (7.5, 0.958), (10.7, 0.945), (15.7, 0.930), (20.7, 0.917), (30.7, 0.898),
          (40.7, 0.882), (60.7, 0.859), (80.7, 0.841), (99.0, 0.827)),
    0.2: ((5.5, 0.957), (7.5, 0.948), (10.7, 0.935), (15.7, 0.918), (20.7, 0.903), (30.7, 0.881),
          (40.7, 0.864), (60.7, 0.839), (80.7, 0.820), (99.0, 0.806)),
    0.5: ((5.5, 0.938), (7.5, 0.927), (10.7, 0.909), (15.7, 0.889), (20.7, 0.871), (30.7, 0.846),
          (40.7, 0.826), (60.7, 0.798), (80.7, 0.778), (99.0, 0.763)),
    1.0: ((5.5, 0.914), (7.5, 0.900), (10.7, 0.879), (15.7, 0.854), (20.7, 0.835), (30.7, 0.806),
          (40.7, 0.785), (60.7, 0.756), (80.7, 0.735), (99.0, 0.721)),
    2.0: ((5.5, 0.879), (7.5, 0.862), (10.7, 0.836), (15.7, 0.808), (20.7, 0.786), (30.7, 0.755),
          (40.7, 0.733), (60.7, 0.704), (80.7, 0.685), (99.0, 0.673)),
    5.0: ((5.5, 0.814), (7.5, 0.791), (10.7, 0.761), (15.7, 0.729), (20.7, 0.705), (30.7, 0.675),
          (40.7, 0.655), (60.7, 0.632), (80.7, 0.618), (99.0, 0.610)),
    10.0: ((5.5, 0.749), (7.5, 0.724), (10.7, 0.693), (15.7, 0.661), (20.7, 0.639), (30.7, 0.613),
           (40.7, 0.597), (50.7, 0.587)),
    30.0: ((5.5, 0.631), (7.5, 0.606), (10.7, 0.578), (15.7, 0.553), (20.7, 0.539), (25.7, 0.530)),
}


class Windrechnen(Wahl):
    """Ob zum Gebäude auch die Windlast gerechnet wird."""

    MIT = "mit", T("mit", zusammenhang="wind"), T("Staudruck, Drücke je Fläche und Gesamtkräfte")
    OHNE = "ohne", T("ohne", zusammenhang="wind"), T("Nur die Schneelast")


class Staudruck(Wahl):
    """Der Referenzwert q_p0 aus der Karte des Anhangs E, in kN/m²."""

    Q09 = "0.9", "0.9"
    Q11 = "1.1", "1.1"
    Q13 = "1.3", "1.3"
    EIGEN = ("eigen", T("anderer", zusammenhang="staudruck"),
             T("Selbst eingeben – auf Kämmen, in Übergangszonen und an windigen Hängen"))


class Gelaende(Wahl):
    """Die Geländekategorie: wie rauh der Boden rundherum ist (Tabelle 4)."""

    SEE = "II", "II", T("Am Ufer eines Sees")
    EBENE = "IIa", "IIa", T("In einer grossen Ebene")
    LAND = "III", "III", T("In Ortschaften und im freien Feld")
    STADT = "IV", "IV", T("Mitten in einem grossen Stadtgebiet")

    @property
    def z_g(self) -> float:
        """Die Gradientenhöhe in m."""
        return _PROFIL[self][0]

    @property
    def alpha_r(self) -> float:
        """Der Exponent der Bodenrauigkeit."""
        return _PROFIL[self][1]

    @property
    def z_min(self) -> float:
        """Darunter bleibt der Staudruck gleich, in m."""
        return _PROFIL[self][2]


_PROFIL = {Gelaende.SEE: (300.0, 0.16, 5.0), Gelaende.EBENE: (380.0, 0.19, 5.0),
           Gelaende.LAND: (450.0, 0.23, 5.0), Gelaende.STADT: (526.0, 0.30, 10.0)}


class Undichtheit(Wahl):
    """Wo Luft in das Gebäude drückt oder aus ihm zieht -- danach richtet sich der Innendruck."""

    GLEICH = "glm", T("überall gleich"), T("Keine Wand ist deutlich undichter als die anderen")
    LINKS = "A", T("links"), T("Tore oder Öffnungen vor allem in der Wand links")
    RECHTS = "B", T("rechts"), T("Tore oder Öffnungen vor allem in der Wand rechts")
    HINTEN = "C", T("hinten"), T("Tore oder Öffnungen vor allem im Giebel hinten")
    VORN = "D", T("vorn"), T("Tore oder Öffnungen vor allem im Giebel vorn")


def _form(nummer: int) -> Tuple[str, str, str]:
    """Die Stellung einer Tabelle: ihre Nummer, dazu im Titel, für welche Form sie gilt."""
    t = TABELLEN[nummer]
    h = f"{t.h[0]:g}–{t.h[1]:g}" if t.h[0] != t.h[1] else f"{t.h[0]:g}"
    links, rechts = t.neigung
    masse = {"h": h, "b": t.b}
    if links < 0.0:
        satz = T("h : b : d = {h} : {b:g} : 1, Pultdach {neigung:g}°", neigung=rechts, **masse)
    elif links == rechts == 0.0:
        satz = T("h : b : d = {h} : {b:g} : 1, Flachdach", **masse)
    elif links == rechts:
        satz = T("h : b : d = {h} : {b:g} : 1, Satteldach {neigung:g}°", neigung=links, **masse)
    else:
        satz = T("h : b : d = {h} : {b:g} : 1, Satteldach {links:g}° und {rechts:g}°",
                 links=links, rechts=rechts, **masse)
    return str(nummer), str(nummer), satz


class Beiwertwahl(Wahl):
    """Aus welcher Tabelle des Anhangs C die Beiwerte kommen."""

    NAECHSTE = ("naechste", T("die nächste"),
                T("Die Tabelle, deren Form dem Gebäude am nächsten kommt"))
    T31 = _form(31)
    T32 = _form(32)
    T33 = _form(33)
    T34 = _form(34)
    T35 = _form(35)
    T36 = _form(36)
    T37 = _form(37)
    T38 = _form(38)
    T39 = _form(39)
    T40 = _form(40)
    T41 = _form(41)


@dataclass(frozen=True)
class Windort:
    """Was der Wind am Standort findet."""

    q_p0: float
    """Der Referenzwert des Staudrucks, in kN/m²."""

    gelaende: Gelaende = Gelaende.LAND


@dataclass(frozen=True)
class Windbild:
    """Der Wind aus einer Richtung."""

    beiwerte: Beiwerte
    q_e: Dict[str, Paar]
    """Aussendruck je Fläche und Randstreifen, in kN/m²."""

    q_i: Paar
    """Innendruck, je nachdem, wo das Gebäude undicht ist."""

    c_red: float
    """Für Q_1 und Q_2; Q_3 wirkt auf das Dach, dort ist er 1.0."""

    Q: Tuple[float, float, float]
    """Q_1, Q_2 und Q_3, in kN."""

    @property
    def phi(self) -> float:
        return self.beiwerte.phi

    def netto(self, flaeche: str) -> Paar:
        """Aussen weniger innen: der grösste und der kleinste Druck auf eine Fläche."""
        aussen = self.q_e[flaeche]
        return aussen[0] - self.q_i[1], aussen[1] - self.q_i[0]


@dataclass(frozen=True)
class Windbefund:
    """Was die Rechnung fand -- ohne Bilder, wo eine Meldung sie anhält."""

    ort: Windort
    dach: Dach
    h: float
    c_d: float
    undichtheit: Undichtheit
    meldungen: Tuple[Meldung, ...] = ()
    c_h: float = 0.0
    q_p: float = 0.0
    tabelle: Optional[Tabelle] = None
    """Wie sie zum Gebäude steht, siehe :meth:`~.windbeiwerte.Tabelle.fuer`."""

    bilder: Tuple[Windbild, ...] = ()

    @property
    def gerechnet(self) -> bool:
        return bool(self.bilder)

    @property
    def A_ref(self) -> Tuple[float, float, float]:
        """Die Bezugsflächen von Q_1, Q_2 und Q_3, in m²."""
        return bezugsflaechen(self.dach, self.h)

    def groesste(self, i: int) -> Windbild:
        """Bei welchem Wind die Kraft Q_i, ``i`` ab null, am grössten ist."""
        return groesstes(self.bilder, lambda bild: abs(bild.Q[i]))


def profil(gelaende: Gelaende, z: float) -> Tuple[Gelaende, float]:
    """Welches Profil in der Höhe ``z`` gilt und für welche Höhe man es liest."""
    if gelaende is Gelaende.STADT and z > STADT_BIS:
        gelaende = Gelaende.LAND
    return gelaende, max(z, gelaende.z_min)


def c_h(gelaende: Gelaende, z: float) -> float:
    """Der Profilbeiwert in der Höhe ``z`` (Gl. (12))."""
    gelaende, z = profil(gelaende, z)
    return 1.6 * ((z / gelaende.z_g) ** gelaende.alpha_r + 0.375) ** 2


def _zwischen(punkte: Tuple[Tuple[float, float], ...], x: float) -> float:
    """Geradlinig zwischen den Punkten, ausserhalb der Wert am Ende."""
    if x <= punkte[0][0]:
        return punkte[0][1]
    for (x_0, y_0), (x_1, y_1) in zip(punkte, punkte[1:]):
        if x <= x_1:
            return y_0 + (y_1 - y_0) * (x - x_0) / (x_1 - x_0)
    return punkte[-1][1]


def c_red(h: float, breite: float) -> float:
    """Der Reduktionsfaktor eines Gebäudes, das quer zum Wind ``breite`` lang ist (Figur 9)."""
    return _zwischen(tuple((math.log(beta), _zwischen(kurve, h))
                           for beta, kurve in KURVEN.items()), math.log(breite / h))


def c_red_bei(phi: float, dach: Dach, h: float) -> float:
    """
    Längs einer Achse zählt die Wand, die der Wind trifft; von 15° an der
    ungünstigere Wert der beiden (6.3.3).
    """
    quer, laengs = c_red(h, dach.b), c_red(h, dach.d)
    return {0.0: quer, 180.0: quer, 90.0: laengs}.get(phi, max(quer, laengs))


def bezugsflaechen(dach: Dach, h: float) -> Tuple[float, float, float]:
    """b · h, der Giebel und der Grundriss; am Giebel fehlt, was neben dem Dach frei ist."""
    return dach.b * h, dach.d * (h - dach.hoch / 2.0), dach.b * dach.d


def neigungen(dach: Dach) -> Tuple[float, float]:
    """Wie steil das Dach links steigt und rechts fällt, wie bei :class:`~.windbeiwerte.Tabelle`."""
    if dach.form is Dachform.SATTEL:
        return dach.alpha
    return (-dach.alpha[0], dach.alpha[0])


def rechne(ort: Windort, dach: Dach, h: float, c_d: float = 1.0,
           undichtheit: Undichtheit = Undichtheit.GLEICH,
           wahl: Beiwertwahl = Beiwertwahl.NAECHSTE) -> Windbefund:
    """Drücke und Kräfte je Windrichtung -- oder, warum es keine gibt."""
    if h <= dach.hoch:
        return Windbefund(ort, dach, h, c_d, undichtheit, (Meldung(T(
            "Die Höhe h = {h:g} m reicht nicht bis unter das Dach: Mit seiner Neigung ist es "
            "allein {hoch:.2f} m hoch. h zählt vom Boden bis zum höchsten Punkt.",
            h=h, hoch=dach.hoch), ()),))
    neigung = neigungen(dach)
    tabelle = (naechste(h, dach.b, dach.d, neigung) if wahl is Beiwertwahl.NAECHSTE
               else TABELLEN[int(wahl)]).fuer(neigung)
    beiwert = c_h(ort.gelaende, h)
    q_p = beiwert * ort.q_p0
    flaechen = bezugsflaechen(dach, h)

    def bild(z: Beiwerte) -> Windbild:
        faktor = c_red_bei(z.phi, dach, h)
        return Windbild(
            z, {f: (c[0] * q_p, c[1] * q_p) for f, c in z.c_pe.items()},
            tuple(c * q_p for c in z.c_pi[undichtheit]), faktor,
            tuple(r * c_d * c * q_p * A for r, c, A in zip((faktor, faktor, 1.0), z.c_f, flaechen)))

    return Windbefund(ort, dach, h, c_d, undichtheit, tuple(_hinweise(dach, h, c_d, tabelle)),
                      beiwert, q_p, tabelle, tuple(bild(z) for z in tabelle.zeilen))


def c_d_ist_eins(dach: Dach, h: float) -> bool:
    """Ob 6.3.5 für ein Gebäude mit Wänden oder Rahmen c_d = 1.0 gibt, in beiden Richtungen."""
    return h <= C_D_BIS or h <= min(C_D_WAENDE_BIS, C_D_SCHLANK * min(dach.b, dach.d))


def _hinweise(dach: Dach, h: float, c_d: float, tabelle: Tabelle) -> List[Meldung]:
    """Wo die Tabelle nicht gut passt, und wo c_d nicht 1.0 sein darf."""
    hinweise = []
    tief, hoch = sorted(tabelle.h)
    h_d, b_d = h / dach.d, dach.b / dach.d
    weit = max(h_d / hoch, tief / h_d, b_d / tabelle.b, tabelle.b / b_d) > FORM_FAKTOR
    steil = max(abs(x - y) for x, y in zip(neigungen(dach), tabelle.neigung)) > FORM_NEIGUNG
    if weit or steil:
        hinweise.append(Meldung(T(
            "Die Form passt nicht gut zu Tabelle {nummer}: Das Gebäude hat h : b : d = "
            "{h_d:.2f} : {b_d:.2f} : 1, die Tabelle {form}. Die Beiwerte sind darum nur eine "
            "Näherung ({stelle}).", nummer=tabelle.nummer, h_d=h_d, b_d=b_d,
            form=Beiwertwahl(str(tabelle.nummer)).erklaerung,
            stelle=normstelle(SIA_ANHANG_C)), (), fehler=False))
    if c_d == 1.0 and not c_d_ist_eins(dach, h):
        hinweise.append(Meldung(T(
            "Für ein so hohes und schlankes Gebäude ist c_d nicht ohne Weiteres 1.0 ({stelle}): "
            "Der Wind kann es zum Schwingen bringen. Den Wert nach SIA 261/1 ermitteln und "
            "eingeben.", stelle=normstelle(SIA_C_D)), (), fehler=False))
    return hinweise
