"""
opencivil/querschnitt/zeichnung.py -- die Zeichnung einer Querschnittsanalyse, geprueft.

VERANTWORTUNG:
Ob eine Zeichnung stimmt, in mm und ohne Rechenwerk (:class:`Zeichnung`),
und was nicht stimmt, je Element (:class:`Meldung`). Kreuzt sich ein
Polygon, ueberlappen sich zwei, liegt ein Stab nicht ganz im Beton oder eine
Wand ausserhalb -- dann sagt es eine Meldung mit dem Element, das nicht
stimmt. Das Zeichenfenster zeigt alle (:mod:`opencivil.web.zeichengeometrie`);
das Bauteil (:class:`~opencivil.querschnitt.analyse.Querschnittsanalyse`)
rechnet nur mit einer Zeichnung ohne Meldung und nennt sonst die erste,
als :class:`~opencivil.querschnitt.geometrie.GeometrieFehler`.

Geprueft wird erst hier und nicht beim Oeffnen der Datei: eine Analyse mit
einem verunglueckten Polygon soll sich oeffnen und korrigieren lassen. Bis
2026-12-11 stand die Zeichnung in analyse.py, mit dem Bauteil und seinen
Herleitungen.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Mapping, Optional, Sequence, Tuple

from opencivil.core.sprache import T, meldung_von, verbunden
from opencivil.querschnitt import geometrie as geo
from opencivil.querschnitt.geometrie import GeometrieFehler, Linienart, Punkt
from opencivil.querschnitt.schubwaende import Wandachse
from opencivil.querschnitt.schubwaende import zellen as zellen_finden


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
    (:class:`~opencivil.querschnitt.analyse.Querschnittsanalyse`) baut darauf
    und bricht bei der ersten ab -- gerechnet wird nur, was ganz stimmt.
    Dieselben Pruefungen an einer Stelle.

    Jedes Element ist ein Woerterbuch mit ``name`` und ``kennung``, wie sie
    :func:`~opencivil.projekt.qa_elemente.elemente` vergibt -- benannt wird hier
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
        self.spannglieder = [self._stab(s, spannglied=True) for s in spannglieder]
        self.linien = [self._linie(l) for l in linien]
        self.waende = [self._wand(w) for w in waende]
        self.zellen = self._zellen(waende) if all(self.waende) else []

    @property
    def gueltig(self) -> bool:
        return not self.meldungen

    def _melden(self, text: str, *elemente: str, fehler: bool = True) -> None:
        self.meldungen.append(Meldung(text=text, elemente=tuple(elemente), fehler=fehler))

    def _geometriefehler(self, fehler: GeometrieFehler) -> None:
        self._melden(meldung_von(fehler), *(self._kennung_von.get(n, n) for n in fehler.elemente))

    # -- Polygone -------------------------------------------------------------------

    def _polygone_pruefen(self) -> None:
        if not any(self.traegt) and not self._leer:
            self._melden(T("Es gibt kein Polygon mit Material – nichts, was trägt."), fehler=False)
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
                self._melden(T("{name} liegt in keinem Polygon mit Material. Eine "
                               "Aussparung nimmt Fläche weg – sie muss in einer liegen.",
                               name=self.namen[i]), self.kennungen[i])
            elif self.traegt[i] and eltern is not None and self.profil[eltern]:
                self._melden(T("{name} liegt auf dem Stahl von {stahl} und ersetzte ihn dort. "
                               "Beton, der ein Rohr füllt, liegt ganz in seinem Loch.",
                               name=self.namen[i], stahl=self.namen[eltern]),
                             self.kennungen[i], self.kennungen[eltern])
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

    def _stab(self, s: Mapping, spannglied: bool = False) -> bool:
        name, kennung = s["name"], s["kennung"]
        lage, durchmesser = tuple(s["lage"]), s["durchmesser"]
        if durchmesser <= 0:
            self._melden(T("{name}: der Durchmesser muss grösser als null sein.", name=name),
                         kennung)
            return False
        if self.eltern is None:
            return False
        if not self._im_beton(lage, durchmesser):
            y, z = lage
            self._melden(T("{name} (y = {y:g}, z = {z:g} mm) liegt nicht ganz im Beton. Ein "
                           "Spannglied muss im Beton liegen.", name=name, y=y, z=z) if spannglied
                         else T("{name} (y = {y:g}, z = {z:g} mm) liegt nicht ganz im Beton. "
                                "Bewehrung muss im Beton liegen.", name=name, y=y, z=z), kennung)
            return False
        return True

    def _linie(self, l: Mapping) -> Optional[geo.Stablinie]:
        """Die aufgeloeste Linie -- auch wenn ein Stab danebenliegt, fuer die Zeichnung."""
        name, kennung = l["name"], l["kennung"]
        art = Linienart(l["art"])
        if art is Linienart.FLAECHE and l["verschmiert"] == "staebe":
            for feld, satz in (
                    ("durchmesser", T("{name}: der Durchmesser der verschmierten Stäbe muss "
                                      "grösser als null sein.", name=name)),
                    ("teilung", T("{name}: die Teilung der verschmierten Stäbe muss grösser als "
                                  "null sein.", name=name))):
                if l[feld] <= 0:
                    self._melden(satz, kennung)
                    return None
            if l["laenge"] is not None and l["laenge"] <= 0:
                self._melden(T("{name}: die Länge der verschmierten Stäbe muss grösser als null "
                               "sein – leer gilt die der Linie.", name=name), kennung)
                return None
        laenge = math.hypot(l["bis"][0] - l["von"][0], l["bis"][1] - l["von"][1])
        wert = {Linienart.FLAECHE: geo.linienflaeche(l, laenge, 0), Linienart.ANZAHL: l["anzahl"],
                Linienart.TEILUNG: l["teilung"]}[art]
        try:
            linie = geo.stablinie(tuple(l["von"]), tuple(l["bis"]), art, wert,
                                  starteisen=l["starteisen"], endeisen=l["endeisen"])
        except GeometrieFehler as fehler:
            self._melden(verbunden((name, meldung_von(fehler)), ": "), kennung)
            return None
        if art is not Linienart.FLAECHE and l["durchmesser"] <= 0:
            self._melden(T("{name}: der Durchmesser muss grösser als null sein.", name=name),
                         kennung)
            return linie
        if self.eltern is None:
            return linie
        if art is Linienart.FLAECHE:
            if not geo.strecke_liegt_in(linie.von, linie.bis, self.punkte, self.beton):
                self._melden(T("{name} liegt nicht ganz im Beton.", name=name), kennung)
            return linie
        for k, p in enumerate(linie.punkte, start=1):
            if not self._im_beton(p, l["durchmesser"]):
                self._melden(T("{name}, {k}. Stab (y = {y:.1f}, z = {z:.1f} mm) liegt nicht ganz "
                               "im Beton.", name=name, k=k, y=p[0], z=p[1]), kennung)
                break
        return linie

    # -- Schubwaende -------------------------------------------------------------------

    def _wand(self, w: Mapping) -> bool:
        name, kennung = w["name"], w["kennung"]
        von, bis = tuple(w["von"]), tuple(w["bis"])
        if math.hypot(bis[0] - von[0], bis[1] - von[1]) <= geo.TOLERANZ:
            self._melden(T("{name} hat keine Länge.", name=name), kennung)
            return False
        gut = True
        if w["dicke"] <= 0:
            self._melden(T("{name}: die Dicke muss grösser als null sein.", name=name), kennung)
            gut = False
        if w["durchmesser"] > 0 and w["teilung"] <= 0:
            self._melden(T("{name}: die Bügelteilung muss grösser als null sein.", name=name),
                         kennung)
            gut = False
        if self.eltern is not None and not geo.strecke_liegt_in(
                von, bis, self.punkte, self.beton):
            self._melden(T("{name} liegt nicht ganz im Beton. Eine Schubwand wird von Gurt zu "
                           "Gurt im Beton gezeichnet.", name=name), kennung)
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
        modell = zellen_finden([Wandachse(name="", von=(w["von"][0] * m, w["von"][1] * m),
                                          bis=(w["bis"][0] * m, w["bis"][1] * m))
                                for w in waende])
        umrisse = []
        for zelle in modell.zellen:
            ecken = [(modell.waende[e].von if r > 0 else modell.waende[e].bis)
                     for e, r in zelle.rand]
            umrisse.append(([(y / m, z / m) for y, z in ecken], zelle.flaeche / (m * m)))
        return umrisse
