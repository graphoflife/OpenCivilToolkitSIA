"""
opencivil/querschnitt/analyse.py -- der gezeichnete Querschnitt als Bauteil im Rechenwerk.

VERANTWORTUNG:
Aus der Beschreibung einer Querschnittsanalyse wird hier ein Bauteil wie die
Platte (:class:`~opencivil.querschnitt.platte.Plattenquerschnitt`): mit
Namensraum, Ueberschrift, Werten und einer Herleitung des Querschnitts --
Polygone, Bruttoquerschnitt, Bewehrung, Schubwaende. Dazu, fuer sich,
``I_T`` (:mod:`~opencivil.querschnitt.torsion`): es braucht nur ein Stab
im Raum, und das Rechenwerk rechnet nur, was ein Ziel braucht. Die Nachweise bekommen
das Bauteil und lesen daraus die Geometrie; seine Zahlen beziehen sie ueber
das Rechenwerk, damit jede rueckverfolgbar bleibt.

DIE ZEICHNUNG WIRD HIER GEPRUEFT:
Kreuzt sich ein Polygon, ueberlappen sich zwei, liegt ein Stab nicht ganz im
Beton oder eine Wand ausserhalb -- dann entsteht kein Bauteil, sondern ein
:class:`~opencivil.querschnitt.geometrie.GeometrieFehler` mit dem Element,
das nicht stimmt. Ebenso, wenn die Baustoffe zusammen keine Bauweise sind
(:mod:`~opencivil.querschnitt.bauweise`): ein Polygon ist aus Beton,
Baustahl oder Holz, Bewehrung liegt nur im Beton. Erst hier und nicht beim Oeffnen der Datei: eine Analyse
mit einem verunglueckten Polygon soll sich oeffnen und korrigieren lassen.

KOORDINATEN UND EINHEITEN:
Die Beschreibung zeichnet in Millimetern, y nach rechts, z nach oben. Die
Tabellen der Herleitung bleiben in Millimetern; fuer die Nachweise wird
einmal in Meter umgerechnet (:meth:`Querschnittsanalyse.geometrie`).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.berechnung import (
    Berechnung, Eingabebezug, Eingaben, Prozedur, Vorgabe,
)
from opencivil.core.einheiten import EINHEITSLOS, GRAD, MIO_MM4, MM, MM2, Groesse
from opencivil.core.latex import Mathe, als_text
from opencivil.core.protokoll import (
    Abschnitt, GleichungBlock, Protokoll, TabellenBlock, Zwischenwerte,
)
from opencivil.core.rechenobjekt import Rechenobjekt
from opencivil.core.wert import WertDef, kennung_aus
from opencivil.material.basis import Baustoff, Baustoffart
from opencivil.querschnitt import geometrie as geo
from opencivil.querschnitt.bauweise import BEWEHRT, Bauweise, Mischung, bauweise
from opencivil.querschnitt.bewehrungselemente import Bewehrungselement, aus_linie, aus_stab
from opencivil.querschnitt.biegung import SCHIEF, Biegung
from opencivil.querschnitt.geometrie import GeometrieFehler, Linienart, Punkt
from opencivil.querschnitt.interaktion import Bewehrung, Querschnitt, Teil, Werkstoff
from opencivil.querschnitt.fachwerk import REFERENZ_ALPHA_MAX, REFERENZ_ALPHA_MIN, REFERENZ_K_C
from opencivil.querschnitt.schubwaende import Wand
from opencivil.querschnitt.schubwaende import zellen as zellen_finden
from opencivil.querschnitt.fasern import FASERN
from opencivil.querschnitt.gesetzwahl import Rechenwahl, betongesetz, holzgesetz
from opencivil.querschnitt.spannglieder import Spannglied, Spannglieder
from opencivil.querschnitt.torsion import torsion
from opencivil.querschnitt.werkstoffgesetz import (
    Baustahlgesetz, Gesetz, Profilblechgesetz, Stahlgesetz,
)
from opencivil.querschnitt.zugseite import Zugseite
from opencivil.stahlprofile import lage as profillage
from opencivil.stahlprofile.lage import Profillage

#: Die Kennwerte, die die Nachweise eines Werkstoffs lesen -- je Art alle, die
#: eine der Wahlen braucht. Das Rechenwerk rechnet sie ohnehin. Aus ``E_cm``
#: entsteht der Beiwert der Parabel, wie bei der Platte, beim Knicken aus
#: ``E_cd``; der Gebrauchszustand rechnet mit ``E_cm/(1+phi)``.
KENNWERTE = {
    Baustoffart.BETON: ("f_ck", "f_cd", "eps_c1d", "eps_c2d", "f_ctm", "E_cm", "E_cd"),
    Baustoffart.BETONSTAHL: ("f_yk", "f_yd", "f_yk_druck", "f_yd_druck", "E_s", "eps_ud"),
    Baustoffart.SPANNSTAHL: ("f_pk", "f_p01k", "f_pd", "E_p", "E_p_litze", "eps_ud"),
    Baustoffart.BAUSTAHL: ("f_y", "f_yd", "E_a", "eps_ud"),
    Baustoffart.HOLZ: ("f_t_0_d", "f_c_0_d", "E_0_mean", "eps_cu"),
    Baustoffart.PROFILBLECH: ("f_yp", "f_ypd", "E_a", "eps_ud"),
}


def _zehntel(x: float) -> str:
    """Eine Zahl auf eine Stelle -- mit ``+ 0.0``: ein Profil um die Mitte hat sonst y_S = -0.0."""
    return f"{round(x, 1) + 0.0:.1f}"


def werkstoff(stoff: Baustoff, wert: Callable[[str], float], wahl: Rechenwahl, *,
              ungerissen: bool = False) -> Werkstoff:
    """
    Ein Baustoff als Werkstoff der Interaktion -- die eine Stelle, die ihn
    baut, fuer den gezeichneten Querschnitt und den Pfahl. ``wert`` liefert
    zu einer Wert-ID die Zahl in SI.

    Beton: das Gesetz seiner Rechenart, gebaut wie bei der Platte
    (:func:`~opencivil.querschnitt.gesetzwahl.betongesetz`), der Beiwert der
    Parabel also aus ``E_cm/(1+phi)`` -- oder, ``ungerissen``, linear in
    Druck und Zug mit demselben Modul, aus derselben Stelle; gedrueckt bis
    ``-eps_c2d`` samt Punkt C, verdraengt von den Staeben. Betonstahl: bilinear,
    ``±eps_ud``. Baustahl: elastisch-plastisch, in Zug und Druck gleich,
    ``±eps_ud``. Holz: in Faserrichtung linear bis zum Bruch oder, wie die
    Wahl es sagt, auf Druck elastisch-plastisch bis ``-eps_cu``
    (:func:`~opencivil.querschnitt.gesetzwahl.holzgesetz`). Der Wertesatz
    bestimmt, wo die Plateaus liegen (``f_cd`` oder ``f_ck``, ``f_yd`` oder
    ``f_yk``, beim Baustahl ``f_yd`` oder ``f_y``); Moduln und
    Dehnungsgrenzen bleiben
    (:class:`~opencivil.querschnitt.gesetzwahl.Werkstoffsatz`). Das Holz hat
    keinen: SIA 265:2012 nennt nur Bemessungswerte. Welche Kennwerte ein
    Gesetz nimmt, sagt :meth:`~opencivil.querschnitt.gesetzwahl.Rechenwahl.kennwerte`.
    Jeder Werkstoff traegt das Wort seiner Art, fuer die Namen seiner Grenzen.

    Bis 2026-10-16 baute die Spannung-Dehnung-Analyse ihre Werkstoffe
    selbst, und der Bruchzustand nahm den Beiwert der Parabel aus ``E_cd``.
    """
    w = lambda k: abs(wert(stoff.id_von(k)))
    satz = wahl.satz(stoff)
    if stoff.art is Baustoffart.BETON:
        eps_c1d, eps_c2d = w("eps_c1d"), w("eps_c2d")
        gesetz = betongesetz(wahl, wahl.art_von(stoff), f_c=w(satz.beton), E_c=w(wahl.modul),
                             eps_c1d=eps_c1d, eps_c2d=eps_c2d, ungerissen=ungerissen)
        return Werkstoff(stoff.name, gesetz, -eps_c2d, math.inf,
                         c_punkt=(eps_c1d, eps_c2d), verdraengbar=True, wort=stoff.art.beschriftung)
    k = wahl.kennwerte(stoff)
    if stoff.art in (Baustoffart.BAUSTAHL, Baustoffart.PROFILBLECH):
        art = Baustahlgesetz if stoff.art is Baustoffart.BAUSTAHL else Profilblechgesetz
        gesetz = art.gleich(E_a=w(k["E_s"]), f_yd=w(k["f_s"]), eps_ud=w(k["eps_ud"]))
        return Werkstoff(stoff.name, gesetz, -gesetz.eps_ud, gesetz.eps_ud,
                         wort=stoff.art.beschriftung)
    if stoff.art is Baustoffart.HOLZ:
        gesetz = holzgesetz(wahl.holz_von(stoff), E=w(k["E"]), f_t=w(k["f_t"]), f_c=w(k["f_c"]),
                            eps_cu=w(k["eps_cu"]))
        return Werkstoff(stoff.name, gesetz, -gesetz.grenzstauchung, gesetz.eps_t,
                         wort=stoff.art.beschriftung)
    gesetz = Stahlgesetz(E_s=w("E_s"), f_yd=w(satz.stahl),
                         f_yd_druck=w(satz.stahl_druck), eps_ud=w("eps_ud"))
    return Werkstoff(stoff.name, gesetz, -gesetz.eps_ud, gesetz.eps_ud)


def gesetz_protokollieren(p: Protokoll, e: Eingaben, stoff: Baustoff, gesetz: Gesetz,
                          wahl: Rechenwahl, basis: str) -> None:
    """
    Das Gesetz eines Baustoffs in die Herleitung, mit den Kennwerten, aus
    denen es gebaut ist (:func:`werkstoff`) -- gelesen aus ``e`` unter
    :meth:`~opencivil.material.basis.Baustoff.eingabename`.
    """
    satz = wahl.satz(stoff)
    gesetz.protokoll(p, {rolle: e[stoff.eingabename(name)]
                         for rolle, name in wahl.kennwerte(stoff).items()},
                     titel=f"Werkstoffgesetz {stoff.name}, {satz.beschriftung}",
                     basis=f"{basis}.{kennung_aus(stoff.id)}")


@dataclass(frozen=True)
class Lastfall:
    """
    Ein Lastfall der Analyse, in SI-Basis: N in N, Momente in Nm.

    Vorzeichen wie in der Beschreibung: N > 0 Zug, M_y > 0 zieht unten, M_z > 0
    links, V_y und V_z in Achsrichtung, T im Gegenuhrzeigersinn.
    """

    name: str
    N: float = 0.0
    M_y: float = 0.0
    M_z: float = 0.0
    V_y: float = 0.0
    V_z: float = 0.0
    T: float = 0.0

    @property
    def kennung(self) -> str:
        return kennung_aus(self.name)


@dataclass(frozen=True)
class Flaechenteil:
    """Ein Polygon der Zeichnung -- Ecken in mm, ohne Material eine Aussparung."""

    name: str
    kennung: str
    punkte: Tuple[Punkt, ...]
    stoff: Optional[Baustoff]
    profil: Optional[Profillage] = None
    """Beim Umriss eines Stahlprofils seine Lage -- daraus kennt der Stahlbau seine Bleche."""

    @property
    def herkunft(self) -> str:
        """Was es ist, wenn mehr als ein Polygon: beim Stahlprofil «HEB 300» -- so steht es im Bericht."""
        return self.profil.beschreibung if self.profil is not None else ""


@dataclass(frozen=True)
class Wandangabe:
    """Eine Schubwand, wie gezeichnet: Achse in mm, Bügel, und der Beton, in dem sie liegt."""

    name: str
    kennung: str
    von: Punkt
    bis: Punkt
    dicke: float
    durchmesser: float
    teilung: float
    schnitte: int
    stahl: Optional[Baustoff]
    beton: Baustoff

    @property
    def laenge(self) -> float:
        return math.dist(self.von, self.bis)

    @property
    def a_sw_s(self) -> float:
        """Buegelquerschnitt je Laenge, in mm²/mm (:func:`~opencivil.querschnitt.geometrie.buegelgehalt`)."""
        return geo.buegelgehalt(self.schnitte, self.durchmesser, self.teilung)


@dataclass(frozen=True)
class Meldung:
    """
    Was an der Zeichnung nicht stimmt, und welche Elemente es betrifft. Der
    Text nennt sie beim Namen, ``elemente`` traegt ihre Kennungen.
    """

    text: str
    elemente: Tuple[str, ...]
    fehler: bool = True
    """
    Ob etwas nicht stimmt -- sonst fehlt nur etwas, und die Zeichnung ist
    unfertig: «Es gibt kein Polygon mit Material» bei Bewehrung allein.
    """


class Zeichnung:
    """
    Die Zeichnung einer Analyse, geprueft -- in mm und ohne Rechenwerk.

    Sammelt jede Meldung, statt bei der ersten abzubrechen: das Zeichenfenster
    zeigt sie alle auf einmal, jede an ihrem Element. Das Bauteil
    (:class:`Querschnittsanalyse`) baut darauf und bricht bei der ersten ab --
    gerechnet wird nur, was ganz stimmt. Dieselben Pruefungen an einer Stelle.

    Jedes Element ist ein Woerterbuch mit ``name`` und ``kennung``, wie sie
    :meth:`QuerschnittsanalyseEintrag.elemente` vergibt -- benannt wird hier
    nichts. ``polygone`` tragen ``punkte``, ``traegt`` (ohne Material ist
    es eine Aussparung), ``beton``: ob Bewehrung in ihm liegen darf
    (:data:`~opencivil.querschnitt.bauweise.BEWEHRT`), und ``profil``: beim
    Umriss eines Stahlprofils seine Lage, sonst ``None`` -- ein Polygon mit
    Material darin ersetzte seinen Stahl und ist ein Fehler, im Loch eines
    Rohrs dagegen fuellt es das Rohr. ``staebe`` ``lage``
    und ``durchmesser``, ``linien`` und ``waende`` die Felder der
    Beschreibung, ``spannglieder`` wie die Staebe, mit dem Durchmesser ihrer
    Flaeche.
    """

    def __init__(self, *, polygone: Sequence[Mapping], staebe: Sequence[Mapping],
                 linien: Sequence[Mapping], waende: Sequence[Mapping],
                 spannglieder: Sequence[Mapping] = ()) -> None:
        self.punkte = [tuple(tuple(p) for p in f["punkte"]) for f in polygone]
        self.traegt = [bool(f["traegt"]) for f in polygone]
        self.beton = [bool(f["beton"]) for f in polygone]
        self.namen = [f["name"] for f in polygone]
        self.kennungen = [f["kennung"] for f in polygone]
        self.profil = [f.get("profil") is not None for f in polygone]
        # Die Geometrie nennt ein Polygon beim Namen; gemeldet wird die Kennung.
        self._kennung_von = dict(zip(self.namen, self.kennungen))
        self.meldungen: List[Meldung] = []
        self.eltern: Optional[Tuple[Optional[int], ...]] = None
        self.brutto: Optional[geo.Flaechenwerte] = None
        # Noch nichts gezeichnet: so beginnt jede Analyse, und es fehlt nichts,
        # was eine Meldung wert waere (QuerschnittsanalyseEintrag.leer).
        self._leer = not (polygone or staebe or linien or waende or spannglieder)
        self._polygone_pruefen()
        self.staebe = [self._stab(s) for s in staebe]
        self.spannglieder = [self._stab(s, "Ein Spannglied muss") for s in spannglieder]
        self.linien = [self._linie(l) for l in linien]
        self.waende = [self._wand(w) for w in waende]
        self.zellen = self._zellen(waende) if all(self.waende) else []

    @property
    def gueltig(self) -> bool:
        return not self.meldungen

    def _melden(self, text: str, *elemente: str, fehler: bool = True) -> None:
        self.meldungen.append(Meldung(text=text, elemente=tuple(elemente), fehler=fehler))

    def _geometriefehler(self, fehler: GeometrieFehler) -> None:
        self._melden(str(fehler), *(self._kennung_von.get(n, n) for n in fehler.elemente))

    # -- Polygone -------------------------------------------------------------------

    def _polygone_pruefen(self) -> None:
        if not any(self.traegt) and not self._leer:
            self._melden("Es gibt kein Polygon mit Material – nichts, was trägt.", fehler=False)
        gut = True
        for name, ecken in zip(self.namen, self.punkte):
            try:
                geo.polygon_pruefen(ecken, name)
            except GeometrieFehler as fehler:
                self._geometriefehler(fehler)
                gut = False
        if not gut or not self.punkte:
            return
        try:
            self.eltern = geo.verschachteln(self.punkte, self.namen)
        except GeometrieFehler as fehler:
            self._geometriefehler(fehler)
            return
        for i, eltern in enumerate(self.eltern):
            if not self.traegt[i] and (eltern is None or not self.traegt[eltern]):
                self._melden(f"{self.namen[i]} liegt in keinem Polygon mit Material. "
                             f"Eine Aussparung nimmt Fläche weg – sie muss in "
                             f"einer liegen.", self.kennungen[i])
            elif self.traegt[i] and eltern is not None and self.profil[eltern]:
                self._melden(f"{self.namen[i]} liegt auf dem Stahl von {self.namen[eltern]} und "
                             f"ersetzte ihn dort. Beton, der ein Rohr füllt, liegt ganz in "
                             f"seinem Loch.", self.kennungen[i], self.kennungen[eltern])
        if any(self.traegt) and not self.meldungen:
            self.brutto = geo.summe([(self.gewicht(i), geo.flaechenwerte(p))
                                     for i, p in enumerate(self.punkte)
                                     if self.gewicht(i) != 0.0])

    def gewicht(self, i: int) -> float:
        """+1 fuer ein Polygon mit Material, -1 fuer eine Aussparung darin, sonst 0."""
        eltern = self.eltern[i]
        fremd = eltern is not None and self.traegt[eltern]
        return float(self.traegt[i]) - float(fremd)

    def _im_beton(self, p: Punkt, durchmesser: float) -> bool:
        return geo.stab_liegt_in(p, durchmesser / 2.0, self.punkte, self.beton)

    def innerstes(self, p: Punkt) -> Optional[int]:
        return geo.innerstes(p, self.punkte)

    # -- Bewehrung ----------------------------------------------------------------------

    def _stab(self, s: Mapping, wer: str = "Bewehrung muss") -> bool:
        name, kennung = s["name"], s["kennung"]
        lage, durchmesser = tuple(s["lage"]), s["durchmesser"]
        if durchmesser <= 0:
            self._melden(f"{name}: der Durchmesser muss grösser als null sein.", kennung)
            return False
        if self.eltern is None:
            return False
        if not self._im_beton(lage, durchmesser):
            self._melden(f"{name} (y = {lage[0]:g}, z = {lage[1]:g} mm) liegt nicht ganz "
                         f"im Beton. {wer} im Beton liegen.", kennung)
            return False
        return True

    def _linie(self, l: Mapping) -> Optional[geo.Stablinie]:
        """Die aufgeloeste Linie -- auch wenn ein Stab danebenliegt, fuer die Zeichnung."""
        name, kennung = l["name"], l["kennung"]
        art = Linienart(l["art"])
        if art is Linienart.FLAECHE and l["verschmiert"] == "staebe":
            for feld, was in (("durchmesser", "der Durchmesser"), ("teilung", "die Teilung")):
                if l[feld] <= 0:
                    self._melden(f"{name}: {was} der verschmierten Stäbe muss grösser als "
                                 f"null sein.", kennung)
                    return None
            if l["laenge"] is not None and l["laenge"] <= 0:
                self._melden(f"{name}: die Länge der verschmierten Stäbe muss grösser als "
                             f"null sein – leer gilt die der Linie.", kennung)
                return None
        laenge = math.hypot(l["bis"][0] - l["von"][0], l["bis"][1] - l["von"][1])
        wert = {Linienart.FLAECHE: geo.linienflaeche(l, laenge, 0), Linienart.ANZAHL: l["anzahl"],
                Linienart.TEILUNG: l["teilung"]}[art]
        try:
            linie = geo.stablinie(tuple(l["von"]), tuple(l["bis"]), art, wert,
                                  starteisen=l["starteisen"], endeisen=l["endeisen"])
        except GeometrieFehler as fehler:
            self._melden(f"{name}: {fehler}", kennung)
            return None
        if art is not Linienart.FLAECHE and l["durchmesser"] <= 0:
            self._melden(f"{name}: der Durchmesser muss grösser als null sein.", kennung)
            return linie
        if self.eltern is None:
            return linie
        if art is Linienart.FLAECHE:
            if not geo.strecke_liegt_in(linie.von, linie.bis, self.punkte, self.beton):
                self._melden(f"{name} liegt nicht ganz im Beton.", kennung)
            return linie
        for k, p in enumerate(linie.punkte, start=1):
            if not self._im_beton(p, l["durchmesser"]):
                self._melden(f"{name}, {k}. Stab (y = {p[0]:.1f}, z = {p[1]:.1f} mm) "
                             f"liegt nicht ganz im Beton.", kennung)
                break
        return linie

    # -- Schubwaende -------------------------------------------------------------------

    def _wand(self, w: Mapping) -> bool:
        name, kennung = w["name"], w["kennung"]
        von, bis = tuple(w["von"]), tuple(w["bis"])
        if math.hypot(bis[0] - von[0], bis[1] - von[1]) <= geo.TOLERANZ:
            self._melden(f"{name} hat keine Länge.", kennung)
            return False
        gut = True
        if w["dicke"] <= 0:
            self._melden(f"{name}: die Dicke muss grösser als null sein.", kennung)
            gut = False
        if w["durchmesser"] > 0 and w["teilung"] <= 0:
            self._melden(f"{name}: die Bügelteilung muss grösser als null sein.", kennung)
            gut = False
        if self.eltern is not None and not geo.strecke_liegt_in(
                von, bis, self.punkte, self.beton):
            self._melden(f"{name} liegt nicht ganz im Beton. Eine Schubwand wird von "
                         f"Gurt zu Gurt im Beton gezeichnet.", kennung)
            gut = False
        return gut

    def _zellen(self, waende: Sequence[Mapping]) -> List[Tuple[List[Punkt], float]]:
        """
        Die geschlossenen Flaechen der Wandachsen, als Umriss und Flaeche, in mm.

        Gesucht wird in Metern, wie im Nachweis: die Toleranz, ab der zwei
        Wandenden ein Knoten sind, ist eine Laenge. In Millimetern gesucht,
        hiesse sie hier etwas anderes als dort -- und das Fenster zeigte eine
        Zelle nicht, mit der gerechnet wird.
        """
        if not waende:
            return []
        m = 1e-3
        achsen = [Wand(name="", von=(w["von"][0] * m, w["von"][1] * m),
                       bis=(w["bis"][0] * m, w["bis"][1] * m), b_w=1.0,
                       a_sw_s=0.0, f_yd=0.0, f_cd=0.0, k_c=0.0) for w in waende]
        modell = zellen_finden(achsen)
        umrisse = []
        for zelle in modell.zellen:
            ecken = [(modell.waende[e].von if r > 0 else modell.waende[e].bis)
                     for e, r in zelle.rand]
            umrisse.append(([(y / m, z / m) for y, z in ecken], zelle.flaeche / (m * m)))
        return umrisse


class Herleitungsteil(Prozedur):
    """Ein Teil der Herleitung des Querschnitts -- die Analyse schreibt ihn selbst."""

    def __init__(self, schreiben: Callable[[Protokoll], Mapping[str, Groesse]],
                 **kwargs) -> None:
        super().__init__(**kwargs)
        self.schreiben = schreiben

    def rechne(self, e: Eingaben, p: Protokoll) -> Mapping[str, Groesse]:
        return self.schreiben(p)


class Querschnittsanalyse(Rechenobjekt):
    """Ein gezeichneter Querschnitt, fertig fuer das Rechenwerk und die Nachweise."""

    WAS = "Querschnittsanalyse"

    def __init__(
        self, *, name: str, praefix: str,
        flaechen: Sequence[Flaechenteil],
        staebe: Sequence[Mapping],
        linien: Sequence[Mapping],
        waende: Sequence[Mapping],
        alpha_min: int, alpha_max: int, k_c: float,
        wahl: Rechenwahl, biegung: Biegung = SCHIEF,
        spannglieder: Sequence[Spannglied] = (),
        bleche: Sequence[Bewehrungselement] = (),
    ) -> None:
        """
        ``staebe``, ``linien`` und ``waende`` wie bei :class:`Zeichnung`, je
        mit ``name``, ``kennung`` und dem Stahl als :class:`Baustoff` (eine
        Wand ohne Buegel: ``None``); die Spannglieder fertig
        (:func:`~opencivil.querschnitt.spannglieder.aus_glied`), ebenso die
        Profilbleche (:func:`~opencivil.querschnitt.profilblech.aus_form`) --
        ihr Beton steht unter den Flaechen, die Zeichnung prueft ihn dort.
        """
        self.name = name
        self.id = praefix
        self.biegung = biegung
        """
        Ob die Nulllinie unter reiner Biegung kippt oder «einachsig» waagrecht
        bleibt -- und was davon abhaengt (:mod:`~opencivil.querschnitt.biegung`).
        Die Spannung-Dehnung-Analyse und jeder Nachweis lesen es hier, der
        Bruttoquerschnitt traegt es weiter
        (:func:`~opencivil.nachweis.rissgroessen.bruttoquerschnitt`).
        """
        self.wahl = wahl
        """
        Die Wahl im Bruchzustand: je Baustoff sein Wertesatz, je Beton seine
        Rechenart -- ohne Kriechen. Bis 2026-11-25 hielt die Analyse je
        Baustoff eine eigene Wahl; die Rechenart je Beton kennt seither jede
        Wahl.
        """
        self.flaechen = tuple(flaechen)
        self.definitionen: Dict[str, WertDef] = {}
        self.berechnungen: List[Berechnung] = []
        self._interaktionen: Dict[tuple, Tuple[Querschnitt, List[str]]] = {}

        self.zeichnung = Zeichnung(
            polygone=[{"punkte": f.punkte, "traegt": f.stoff is not None,
                       "beton": f.stoff is not None and f.stoff.art is BEWEHRT,
                       "name": f.name, "kennung": f.kennung, "profil": f.profil}
                      for f in self.flaechen],
            staebe=staebe, linien=linien, waende=waende,
            spannglieder=[{"name": g.name, "kennung": g.kennung, "lage": g.von,
                           "durchmesser": g.durchmesser} for g in spannglieder])
        if not self.zeichnung.gueltig:
            # Was falsch ist, vor dem, was nur fehlt: so nennt das Bauteil den
            # Widerspruch, rot, und nicht das fehlende Polygon davor.
            meldungen = self.zeichnung.meldungen
            erste = next((m for m in meldungen if m.fehler), meldungen[0])
            raise GeometrieFehler(erste.text, erste.elemente, falsch=erste.fehler)
        self.eltern = self.zeichnung.eltern
        self.brutto = self.zeichnung.brutto
        self.bewehrungselemente: List[Bewehrungselement] = (
            [aus_stab(s) for s in staebe]
            + [aus_linie(l, linie) for l, linie in zip(linien, self.zeichnung.linien)]
            + list(bleche))
        self.bleche: Tuple[Bewehrungselement, ...] = tuple(bleche)
        """Die Profilbleche, fuer sich -- die Blechverbunddecke liest ihre Form."""
        self.spannglieder: Tuple[Spannglied, ...] = tuple(spannglieder)
        """
        Die Spannglieder, fuer sich: was nur dem Betonstahl gilt, fragt die
        Bewehrungselemente. Im Querschnitt kommen sie nach ihnen
        (:meth:`geometrie`), je mit eigenem Werkstoff (:meth:`werkstoffe`).
        """
        self.glieder: Optional[Spannglieder] = None
        """Ihre Werte und ihre Herleitung -- ``None`` ohne Spannglied."""
        self.waende: List[Wandangabe] = self._waende(waende)
        try:
            self.bauweise: Bauweise = bauweise((s.art, s.name) for s in self.baustoffe)
            """
            Woraus der Querschnitt besteht (:mod:`~opencivil.querschnitt.bauweise`)
            -- danach richten sich seine Nachweise. Eine gueltige Zeichnung hat
            ein Polygon mit Material, also immer eine.
            """
        except Mischung as mischung:
            raise GeometrieFehler(str(mischung)) from None
        self._aufbauen(alpha_min, alpha_max, k_c)

    # -- Aus der Zeichnung --------------------------------------------------------------

    def _gewicht(self, i: int) -> float:
        return self.zeichnung.gewicht(i)

    def beton_an(self, p: Punkt) -> Optional[Baustoff]:
        """Der Werkstoff des innersten Polygons an dieser Stelle."""
        innen = self.zeichnung.innerstes(p)
        return None if innen is None else self.flaechen[innen].stoff

    def _waende(self, waende) -> List[Wandangabe]:
        ergebnis: List[Wandangabe] = []
        for w in waende:
            von, bis = tuple(w["von"]), tuple(w["bis"])
            mitte = ((von[0] + bis[0]) / 2.0, (von[1] + bis[1]) / 2.0)
            ergebnis.append(Wandangabe(
                name=w["name"], kennung=w["kennung"], von=von, bis=bis, dicke=w["dicke"],
                durchmesser=w["durchmesser"], teilung=w["teilung"],
                schnitte=w["schnitte"], stahl=w["stahl"], beton=self.beton_an(mitte)))
        return ergebnis

    @property
    def zugseiten(self) -> Tuple[Zugseite, ...]:
        """Die Seiten, die je ein Nachweis ziehen laesst (:attr:`Biegung.zugseiten`)."""
        return self.biegung.zugseiten

    # -- Rechenwerk -----------------------------------------------------------

    @property
    def abschnitt(self) -> Abschnitt:
        return Abschnitt(f"Querschnittsanalyse: {self.name}", self.id,
                         thema="Querschnittsanalyse")

    def _def(self, kurzname: str, symbol: str, einheit, beschreibung: str,
             stellen: int = 1, referenz: str = "") -> WertDef:
        d = WertDef(id=f"{self.id}.{kurzname}", symbol=symbol, einheit=einheit,
                    beschreibung=beschreibung, referenz=referenz, stellen=stellen)
        self.definitionen[kurzname] = d
        return d

    def _aufbauen(self, alpha_min: int, alpha_max: int, k_c: float) -> None:
        self.d_brutto = {
            "A": self._def("A", "A", MM2, "Fläche des Bruttoquerschnitts", 0),
            "y_S": self._def("y_S", "y_S", MM, "Schwerpunkt, y", 1),
            "z_S": self._def("z_S", "z_S", MM, "Schwerpunkt, z", 1),
            "I_y": self._def("I_y", "I_y", MIO_MM4, "Trägheitsmoment um y", 1),
            "I_z": self._def("I_z", "I_z", MIO_MM4, "Trägheitsmoment um z", 1),
            "I_yz": self._def("I_yz", "I_{yz}", MIO_MM4, "Deviationsmoment", 1),
            "A_s": self._def("A_s", r"A_{s,tot}", MM2, "Stahlfläche der Bewehrung", 0),
        }
        abschnitt = self.abschnitt
        self.berechnungen.append(Herleitungsteil(
            self.aufbau_protokollieren, id=f"{self.id}.aufbau",
            ausgaben=list(self.d_brutto.values()), titel="Querschnitt", abschnitt=abschnitt))
        self.d_torsion = self._def("I_T", "I_T", MIO_MM4,
                                   "Torsionsträgheitsmoment nach St. Venant", 1)
        self.berechnungen.append(Herleitungsteil(
            self.torsion_protokollieren, id=f"{self.id}.torsion", ausgaben=[self.d_torsion],
            titel="Torsion", abschnitt=abschnitt))
        if self.spannglieder:
            self.glieder = Spannglieder(self.spannglieder, basis=self.id, abschnitt=abschnitt)
            self.berechnungen.append(self.glieder)

        gruppe = "Schubwände"
        for kurzname, symbol, einheit, groesse, beschreibung, stellen, referenz in (
                ("alpha_min", r"\alpha_{min}", GRAD, Groesse(alpha_min, GRAD),
                 "Kleinste Neigung der Druckdiagonalen", 0, REFERENZ_ALPHA_MIN),
                ("alpha_max", r"\alpha_{max}", GRAD, Groesse(alpha_max, GRAD),
                 "Grösste Neigung der Druckdiagonalen", 0, REFERENZ_ALPHA_MAX),
                ("k_c", "k_c", EINHEITSLOS, Groesse(k_c, EINHEITSLOS),
                 "Abminderung der Betondruckfestigkeit in der Druckdiagonalen", 2,
                 REFERENZ_K_C)):
            d = self._def(kurzname, symbol, einheit, beschreibung, stellen, referenz)
            self.berechnungen.append(Vorgabe(
                id=d.id, ausgabe=d, groesse=groesse, abschnitt=abschnitt,
                gruppe=gruppe, stumm=True))

    @property
    def baustoffe(self) -> List[Baustoff]:
        """
        Jeder Baustoff, den die Analyse benutzt: erst die der Flaechen, dann
        die Staehle, zuletzt der Spannstahl.
        """
        gesehen: Dict[str, Baustoff] = {}
        for stoff in ([f.stoff for f in self.flaechen]
                      + [g.stahl for g in self.bewehrungselemente]
                      + [w.stahl for w in self.waende]
                      + [g.stahl for g in self.spannglieder]):
            if stoff is not None:
                gesehen.setdefault(stoff.id, stoff)
        return list(gesehen.values())

    @property
    def baustoffe_mit_werkstoff(self) -> List[Baustoff]:
        """
        Die Baustoffe mit je einem Werkstoff im Querschnitt -- alle ausser dem
        Spannstahl: jedes Spannglied hat seinen eigenen, nach diesen
        (:meth:`werkstoffe`).
        """
        return [s for s in self.baustoffe if s.art is not Baustoffart.SPANNSTAHL]

    # -- Herleitung des Querschnitts -------------------------------------------

    def aufbau_protokollieren(self, p: Protokoll) -> Dict[str, Groesse]:
        p.erklaerung(
            "Der Querschnitt ist gezeichnet: Polygone, jedes mit seinem Material. "
            "Liegt ein Polygon ganz in einem anderen, ersetzt es dieses dort – "
            "eine Aussparung nimmt die Fläche weg. y zeigt nach rechts, z nach "
            "oben; alle Masse in Millimetern.")
        if any(f.herkunft for f in self.flaechen):
            p.erklaerung(profillage.IM_BERICHT)
        p.ansatz(
            r"A = \frac{1}{2} \sum_i c_i \qquad "
            r"y_S = \frac{1}{6A} \sum_i (y_i + y_{i+1})\, c_i \qquad "
            r"z_S = \frac{1}{6A} \sum_i (z_i + z_{i+1})\, c_i \qquad "
            r"c_i = y_i\, z_{i+1} - y_{i+1}\, z_i",
            titel="Fläche und Schwerpunkt eines Polygons (Satz von Gauss)")
        p.ansatz(
            r"I_y = \frac{1}{12} \sum_i (z_i^2 + z_i z_{i+1} + z_{i+1}^2)\, c_i - A\, z_S^2"
            r"\qquad I_z = \frac{1}{12} \sum_i (y_i^2 + y_i y_{i+1} + y_{i+1}^2)\, c_i"
            r" - A\, y_S^2",
            titel="Trägheitsmomente eines Polygons, bezogen auf den Schwerpunkt")

        zeilen = []
        for i, f in enumerate(self.flaechen):
            w = geo.flaechenwerte(f.punkte)
            zeilen.append([
                f"{f.name} ({f.herkunft})" if f.herkunft else f.name,
                f.stoff.name if f.stoff is not None else "–",
                self.flaechen[self.eltern[i]].name if self.eltern[i] is not None else "–",
                Mathe(f"{len(f.punkte)}"),
                Mathe(f"{self._gewicht(i) * w.A:.0f}"),
                Mathe(_zehntel(w.y_S)), Mathe(_zehntel(w.z_S)),
            ])
        p.tabelle(
            kopf=["Polygon", "Material", "liegt in", "Ecken",
                  Mathe(r"\pm A\ [\mathrm{mm}^2]"), Mathe(r"y_S\ [\mathrm{mm}]"),
                  Mathe(r"z_S\ [\mathrm{mm}]")],
            zeilen=zeilen, titel="Polygone des Querschnitts", ausrichtung="lllrrrr")

        b = self.brutto
        werte = {
            "A": Groesse(b.A, MM2), "y_S": Groesse(b.y_S, MM), "z_S": Groesse(b.z_S, MM),
            "I_y": Groesse.aus_si(b.I_y * 1e-12, MIO_MM4),
            "I_z": Groesse.aus_si(b.I_z * 1e-12, MIO_MM4),
            "I_yz": Groesse.aus_si(b.I_yz * 1e-12, MIO_MM4),
        }
        for kurz, groesse in werte.items():
            p.wert(self.d_brutto[kurz].belegen(groesse), gruppe="Bruttoquerschnitt")

        a_s = self._bewehrung_protokollieren(p)
        werte["A_s"] = Groesse(a_s, MM2)
        p.wert(self.d_brutto["A_s"].belegen(werte["A_s"]))
        if self.waende:
            self._waende_protokollieren(p)
        return {self.d_brutto[k].id: g for k, g in werte.items()}

    def torsion_protokollieren(self, p: Protokoll) -> Dict[str, Groesse]:
        """
        ``I_T`` nach St. Venant, numerisch -- mit den beiden Gittern, aus denen
        es kommt. Unter eigener Ueberschrift: gerechnet wird es, wenn es einer
        braucht, oft nach den Nachweisen.
        """
        z = self.zeichnung
        t = torsion(z.punkte, z.traegt, z.eltern)
        p.titel("Torsionsträgheitsmoment")
        p.erklaerung(
            "Für ein beliebiges Polygon gibt es keine Formel für I_T. Gerechnet wird mit der "
            "Spannungsfunktion φ von Prandtl, auf einem Gitter: seine Linien laufen durch jede "
            "waagrechte und lotrechte Kante, je Zelle gibt es einen Wert, und eine schräge "
            "Kante wird zwischen zwei Zellmitten genau geschnitten. Am Rand eines Hohlraums "
            "ist φ fest, und hinaus fliesst so viel, wie der Hohlraum Fläche hat. Der Fehler "
            "fällt mit dem Quadrat der Zellgrösse; ein zweites Gitter, jede Zelle halbiert, "
            "hebt ihn heraus.")
        p.annahme("I_T nach St. Venant am Bruttoquerschnitt, ungerissen und ohne Bewehrung, "
                  "numerisch aus der Spannungsfunktion von Prandtl (nach Vorgabe, nicht "
                  "nachgeschlagen).")
        p.ansatz(r"\nabla^2 \phi = -2 \qquad \phi = 0 \ \text{am Rand} \qquad "
                 r"\oint_k \frac{\partial \phi}{\partial n}\, ds = -2\, A_k",
                 titel="Spannungsfunktion von Prandtl; am Rand des Hohlraums k ist φ = φ_k",
                 name="Spannungsfunktion von Prandtl")
        p.ansatz(r"I_T = 2 \int_A \phi\, dA + 2 \sum_k \phi_k\, A_k",
                 titel="Torsionsträgheitsmoment aus der Spannungsfunktion")
        p.tabelle(
            kopf=["Gitter", "Zellen", "mit Material", Mathe(r"A_k\ [\mathrm{mm}^2]"),
                  Mathe(r"I_T\ [10^6\,\mathrm{mm}^4]")],
            zeilen=[[name, Mathe(rf"{lauf.spalten} \times {lauf.zeilen}"),
                     Mathe(f"{lauf.zellen}"),
                     Mathe(", ".join(f"{a:.0f}" for a in lauf.hohlraeume))
                     if lauf.hohlraeume else "–",
                     Mathe(f"{lauf.I_T * 1e-6:.1f}")]
                    for name, lauf in (("grob", t.grob), ("fein", t.fein))],
            titel="Die beiden Gitter", ausrichtung="lrrrr")
        werte = Zwischenwerte(self.d_torsion.id)
        grob, fein = (werte.wert(name, rf"I_{{T,{name}}}",
                                 Groesse.aus_si(lauf.I_T * 1e-12, MIO_MM4))
                      for name, lauf in (("grob", t.grob), ("fein", t.fein)))
        groesse = Groesse.aus_si(t.I_T * 1e-12, MIO_MM4)
        p.formel(self.d_torsion.belegen(groesse), r"\frac{4 \cdot @fein - @grob}{3}",
                 {"fein": fein, "grob": grob},
                 titel="Torsionsträgheitsmoment, nach Richardson aus beiden Gittern")
        return {self.d_torsion.id: groesse}

    def _bewehrung_protokollieren(self, p: Protokoll) -> float:
        """Die Bewehrung als Tabelle, das Profilblech fuer sich -- zurueck ihre Stahlflaeche."""
        if self.bleche:
            p.tabelle(kopf=["Element", "Blech", "Stahl", Mathe(r"A_p\ [\mathrm{mm}^2]")],
                      zeilen=[[g.name, g.menge, g.stahl.name, Mathe(f"{g.flaeche:.0f}")]
                              for g in self.bleche],
                      titel="Profilblech", ausrichtung="lllr")
        staebe = [g for g in self.bewehrungselemente if g not in self.bleche]
        if not staebe:
            p.text("Kein Betonstahl gezeichnet." if self.spannglieder or self.bleche
                   else "Keine Bewehrung gezeichnet.")
            return 0.0
        p.ansatz(r"s = \frac{L}{m} \qquad m = \mathrm{runde}\left(\frac{L}{s_{gewählt}}\right)",
                 titel="Teilung einer Stablinie: gleiche Felder, auf die Länge gerundet")
        if any(g.verschmiert and not g.fiktiv for g in staebe):
            p.ansatz(r"A_s = \frac{L}{s} \cdot \frac{\pi\, \varnothing^2}{4}",
                     titel="Verschmierte Stäbe: ⌀ im Abstand s über die Länge L",
                     name="Verschmierte Stahlfläche aus Stäben")
        zeilen = [[g.name, g.lage, g.menge, g.stahl.name, Mathe(f"{g.flaeche:.0f}")]
                  for g in staebe]
        p.tabelle(kopf=["Element", Mathe(r"\text{Lage}\ [\mathrm{mm}]"), "Bewehrung",
                        "Stahl", Mathe(r"A_s\ [\mathrm{mm}^2]")],
                  zeilen=zeilen, titel="Bewehrung", ausrichtung="lllr" + "r")
        return sum(g.flaeche for g in staebe)

    def _waende_protokollieren(self, p: Protokoll) -> None:
        p.ansatz(r"\frac{A_{sw}}{s} = \frac{n \cdot \pi\, \varnothing^2 / 4}{s}",
                 titel="Bügelquerschnitt je Länge einer Schubwand (n Schnitte)")
        zeilen = []
        for w in self.waende:
            zeilen.append([
                w.name,
                Mathe(f"({w.von[0]:g};\\ {w.von[1]:g}) \\rightarrow ({w.bis[0]:g};\\ {w.bis[1]:g})"),
                Mathe(f"{w.laenge:.0f}"), Mathe(f"{w.dicke:g}"),
                Mathe(rf"{w.schnitte} \times \varnothing {w.durchmesser:g}\ @\ {w.teilung:g}")
                if w.durchmesser > 0 else "keine",
                Mathe(f"{w.a_sw_s * 1000.0:.0f}"),
            ])
        p.tabelle(kopf=["Wand", Mathe(r"\text{Achse}\ [\mathrm{mm}]"),
                        Mathe(r"l\ [\mathrm{mm}]"), Mathe(r"b_w\ [\mathrm{mm}]"), "Bügel",
                        Mathe(r"A_{sw}/s\ [\mathrm{mm}^2/\mathrm{m}]")],
                  zeilen=zeilen, titel="Schubwände", ausrichtung="llrrlr")

    # -- Fuer die Zusammenfassung -------------------------------------------------

    def angaben(self) -> Tuple[GleichungBlock, Optional[TabellenBlock]]:
        """
        Was ueber der Nachweistabelle steht: die Werkstoffe der Flaechen,
        Flaeche, Schwerpunkt; die Bewehrung -- ohne Stab, Spannglied und Wand,
        etwa beim Stahl, keine Tabelle.
        """
        stoffe = sorted({f.stoff.name for f in self.flaechen if f.stoff is not None})
        b = self.brutto
        latex = (rf"{als_text(', '.join(stoffe))} \qquad A = {b.A:.0f}\,\mathrm{{mm}}^2"
                 rf" \qquad y_S = {_zehntel(b.y_S)}\,\mathrm{{mm}} \qquad "
                 rf"z_S = {_zehntel(b.z_S)}\,\mathrm{{mm}}")
        kopf = GleichungBlock(latex=latex, titel="Angaben zum Querschnitt")
        zeilen = [[g.name, g.kurzmenge, g.stahl.name]
                  for g in (*self.bewehrungselemente, *self.spannglieder)]
        for w in self.waende:
            zeilen.append([w.name, Mathe(
                rf"b_w = {w.dicke:g},\ {w.schnitte} \times \varnothing {w.durchmesser:g}"
                rf"\ @\ {w.teilung:g}") if w.durchmesser > 0 else "ohne Bügel",
                w.stahl.name if w.stahl is not None else "–"])
        tabelle = TabellenBlock(kopf=["Element", "Bewehrung", "Stahl"], zeilen=zeilen,
                                titel="Bewehrung und Schubwände", ausrichtung="lll")
        return kopf, tabelle if zeilen else None

    # -- Fuer die Nachweise: Werkstoffe ---------------------------------------------

    def werkstoffbezuege(self) -> List[Eingabebezug]:
        """Die Kennwerte jedes Baustoffs der Analyse, als Eingaben der Nachweise."""
        return [stoff.bezug(k) for stoff in self.baustoffe for k in KENNWERTE[stoff.art]]

    def stoff_von_werkstoff(self, w: int) -> Baustoff:
        """
        Der Baustoff hinter einem Werkstoff des Querschnitts (:meth:`werkstoffe`)
        -- bei dem eines Spannglieds sein Spannstahl.
        """
        stoffe = self.baustoffe_mit_werkstoff
        return stoffe[w] if w < len(stoffe) else self.spannglieder[w - len(stoffe)].stahl

    def kennwert(self, e: Eingaben, stoff: Baustoff, kennwert: str) -> float:
        return e.g(stoff.eingabename(kennwert)).si

    def werkstoffe(self, wert: Callable[[str], float], wahl: Rechenwahl, *,
                   ungerissen: bool = False,
                   ) -> Tuple[List[Werkstoff], Callable[[Baustoff], int]]:
        """
        Die Werkstoffe des Querschnitts, je Baustoff einer (:func:`werkstoff`),
        danach je Spannglied seiner
        (:meth:`~opencivil.querschnitt.spannglieder.Spannglieder.werkstoffe`).
        ``wert`` liefert zu einer Wert-ID die Zahl in SI; ``wahl`` ist die
        Rechenwahl: im Bruchzustand die der Analyse (:attr:`wahl`), fuer
        Spannungen und Knicken die des Kapitels.
        """
        liste: List[Werkstoff] = []
        index: Dict[str, int] = {}
        for stoff in self.baustoffe_mit_werkstoff:
            liste.append(werkstoff(stoff, wert, wahl, ungerissen=ungerissen))
            index[stoff.id] = len(liste) - 1
        if self.glieder is not None:
            liste += self.glieder.werkstoffe(wert, wahl)
        return liste, (lambda stoff: index[stoff.id])

    def querschnitt(self, wert: Callable[[str], float], wahl: Rechenwahl, *,
                    ungerissen: bool = False,
                    ) -> Tuple[Querschnitt, List[Bewehrungselement], Dict[int, Stahlgesetz]]:
        """
        Der Querschnitt mit den Gesetzen einer Rechenwahl -- dazu je
        Bewehrung ihr Element und je Stahl sein Gesetz,
        nach dem Index des Werkstoffs. ``wert`` liefert zu einer Wert-ID die
        Zahl in SI. Zerlegt in so viele Streifen, wie die Platte Fasern hat
        (:data:`~opencivil.querschnitt.fasern.FASERN`).
        """
        werkstoffe, index = self.werkstoffe(wert, wahl, ungerissen=ungerissen)
        teile, bewehrung, herkunft = self.geometrie(index)
        q = Querschnitt(werkstoffe=werkstoffe, teile=teile, bewehrung=bewehrung,
                        bezug=(wert(self.id_von("y_S")), wert(self.id_von("z_S"))),
                        streifen=FASERN)
        staehle = {i: w.gesetz for i, w in enumerate(werkstoffe) if w.c_punkt is None}
        return q, herkunft, staehle

    def werkstoffe_protokollieren(self, p: Protokoll, e: Eingaben, basis: str) -> None:
        """
        Die Gesetze, mit denen gerechnet wird, je Material mit seiner Wahl --
        jedes schreibt sich selbst, mit den Werten darin. Ohne Kriechen: die
        Parabel haengt hier an ``E_cm``.
        """
        werkstoffe, index = self.werkstoffe(e.si_nach_id(), self.wahl)
        for stoff in self.baustoffe_mit_werkstoff:
            gesetz_protokollieren(p, e, stoff, werkstoffe[index(stoff)].gesetz,
                                  self.wahl, basis)
        self.gliedgesetze_protokollieren(
            p, e, werkstoffe, self.wahl, basis=basis,
            titel=lambda g: f"Werkstoffgesetz {g.name}, {self.wahl.satz(g.stahl).beschriftung}")

    def gliedgesetze_protokollieren(self, p: Protokoll, e: Eingaben,
                                    werkstoffe: Sequence[Werkstoff], wahl: Rechenwahl, *,
                                    titel: Callable[[Spannglied], str], basis: str) -> None:
        """Die Gesetze der Spannglieder -- ``werkstoffe`` die von :meth:`werkstoffe`."""
        if self.glieder is not None:
            self.glieder.gesetze_protokollieren(
                p, e, wahl, werkstoffe[len(self.baustoffe_mit_werkstoff):], titel=titel,
                basis=basis)

    def grundbezuege(self) -> List[Eingabebezug]:
        """
        Was jeder Nachweis der Analyse liest: den Schwerpunkt, die Werkstoffe
        und die Spannung und Vordehnung jedes Spannglieds.
        """
        return ([Eingabebezug("y_S", self.id_von("y_S")),
                 Eingabebezug("z_S", self.id_von("z_S"))]
                + self.werkstoffbezuege()
                + (self.glieder.gliedbezuege() if self.glieder is not None else []))

    def interaktion(self, e: Eingaben) -> Tuple[Querschnitt, List[Bewehrungselement]]:
        """
        Der Querschnitt im Bruchzustand, mit den gewaehlten Werkstoffgesetzen
        und dem Schwerpunkt aus dem Rechenwerk als Bezugspunkt -- dazu je
        Bewehrung das Element, aus dem sie stammt.
        """
        # Einmal je Satz von Werten: die Nachweise der Analyse teilen sich den
        # Querschnitt und mit ihm alles, was er schon gesucht hat.
        schluessel = tuple(e.g(b.name).si for b in self.grundbezuege())
        if schluessel not in self._interaktionen:
            werkstoffe, index = self.werkstoffe(e.si_nach_id(), self.wahl)
            teile, bewehrung, herkunft = self.geometrie(index)
            self._interaktionen[schluessel] = (Querschnitt(
                werkstoffe=werkstoffe, teile=teile, bewehrung=bewehrung,
                bezug=(e.g("y_S").si, e.g("z_S").si)), herkunft)
        return self._interaktionen[schluessel]

    # -- Fuer die Nachweise: Geometrie in Metern ------------------------------------

    def geometrie(self, index_von: Callable[[Baustoff], int],
                  ) -> Tuple[List[Teil], List[Bewehrung], List[Bewehrungselement]]:
        """
        Polygone und Bewehrung in Metern, mit den Werkstoffen als Index --
        dazu je Bewehrung das Element, aus dem sie stammt: sein Name steht in
        der Probe, sein Durchmesser bestimmt die Rissbreite. Die Spannglieder
        kommen zuletzt, je mit ihrem eigenen Werkstoff, der nach denen der
        Baustoffe steht (:meth:`werkstoffe`): so bleibt jede Stelle des
        Betonstahls dort, wo sie ohne Spannglied waere.
        """
        mm = MM.faktor   # was in mm steht, in m
        teile = [Teil(punkte=tuple((y * mm, z * mm) for y, z in f.punkte),
                      werkstoff=index_von(f.stoff) if f.stoff is not None else None,
                      eltern=self.eltern[i])
                 for i, f in enumerate(self.flaechen)]

        def verdraengt(p: Punkt) -> Optional[int]:
            beton = self.beton_an(p)
            return index_von(beton) if beton is not None else None

        bewehrung: List[Bewehrung] = []
        herkunft: List[Bewehrungselement] = []
        erstes_glied = len(self.baustoffe_mit_werkstoff)
        for g, stahl in ([(g, index_von(g.stahl)) for g in self.bewehrungselemente]
                         + [(g, erstes_glied + i) for i, g in enumerate(self.spannglieder)]):
            stuecke = g.als_bewehrung(stahl, verdraengt)
            bewehrung += stuecke
            herkunft += [g] * len(stuecke)
        return teile, bewehrung, herkunft

    def schubwaende(self, f_yd: Callable[[Wandangabe], float],
                    f_cd: Callable[[Wandangabe], float], k_c: float) -> List[Wand]:
        """Die Schubwaende in Metern, mit den Festigkeiten, die der Nachweis waehlt."""
        mm = MM.faktor   # was in mm steht, in m
        return [Wand(name=w.name, von=(w.von[0] * mm, w.von[1] * mm),
                     bis=(w.bis[0] * mm, w.bis[1] * mm), b_w=w.dicke * mm,
                     a_sw_s=w.a_sw_s * mm, f_yd=f_yd(w), f_cd=f_cd(w), k_c=k_c)
                for w in self.waende]

    def schubwaende_mit(self, e: Eingaben) -> List[Wand]:
        """
        Die Schubwaende mit den Festigkeiten ihrer Werkstoffe, wie deren
        Rechenwahl sie waehlt: ``f_yd`` der Buegel -- ohne Buegel null --,
        ``f_cd`` des Betons, in dem die Wand liegt. Der Nachweis der Waende
        und die Kennzahlen lesen sie hier.
        """
        def f_yd(w: Wandangabe) -> float:
            if w.stahl is None:
                return 0.0
            return abs(self.kennwert(e, w.stahl, self.wahl.satz(w.stahl).stahl))

        def f_cd(w: Wandangabe) -> float:
            return abs(self.kennwert(e, w.beton, self.wahl.satz(w.beton).beton))

        return self.schubwaende(f_yd=f_yd, f_cd=f_cd, k_c=e.g("k_c").si)

    def neigungsgrenzen(self, e: Eingaben) -> Tuple[int, int]:
        """``α_min`` und ``α_max`` der Druckdiagonalen, ganzgradig."""
        return (int(round(e.g("alpha_min").si * 180.0 / math.pi)),
                int(round(e.g("alpha_max").si * 180.0 / math.pi)))

    def schubbezuege(self) -> List[Eingabebezug]:
        """Was die Schubwaende ausser den Werkstoffen lesen: die Neigungsgrenzen und k_c."""
        return [Eingabebezug(k, self.id_von(k)) for k in ("alpha_min", "alpha_max", "k_c")]

    @property
    def beton_ecken(self) -> List[Tuple[Punkt, Baustoff]]:
        """Jede Ecke eines Polygons mit Material -- fuer das Rissmoment, in mm."""
        return [(p, f.stoff) for f in self.flaechen if f.stoff is not None for p in f.punkte]
