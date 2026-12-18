"""
opencivil/projekt/grundbruch.py -- ein Grundbruchnachweis, wie die Oberflaeche ihn beschreibt.

VERANTWORTUNG:
Der :class:`GrundbruchEintrag`: Boden, Fundament, Gelaende und Grundwasser
als Zahlen, dazu die Einwirkungskombinationen -- als speicherbare
Datenklasse. Gerechnet wird in :mod:`opencivil.geotechnik.fundament` und den
Nachweisen :mod:`~opencivil.geotechnik.grundbruch` und
:mod:`~opencivil.geotechnik.gleiten`.

Die Vorgaben der Felder hat der Benutzer genannt (2026-10-16): phi_k = 30°,
gamma_phi = 1.2, c = 0, gamma_c = 1.5, gamma = 21 und gamma_w = 10 kN/m³,
b = L = 1 m, t = t_1 = 0, N_Ed = 1000 kN, T_Ed = 200 kN, alpha = beta = 0.
delta_k/phi_k = 1 ist dazugekommen, damit sich T_Rd rechnen laesst: SIA
267:2013, 8.4.1.1, nennt 1 fuer eine raue Sohle mit dem Bruch im Boden und
1/2 bis 2/3 fuer eine glatte mit dem Bruch in der Fuge; das Buch etwa 2/3
bis 1 (Kap. 9.2.18).

Am 2026-11-19 der Schalter drainiert/undrainiert, wie beim Pfahl (Benutzer):
undrainiert mit s_u = 50 kPa, der Vorgabe des Pfahls, und gamma_cu = 1.5
nach SIA 267:2013, 5.3.2.2, Tabelle 1.

Seit 2026-11-27 ist das Wasser ein Material, eine Fluessigkeit
(:mod:`opencivil.material.fluessigkeit`): statt gamma_w = 10 kN/m³ waehlt der
Grundbruch das Wasser des Projekts. Ob der Boden schwerer ist als es, prueft
der Aufbau (:mod:`opencivil.projekt.aufbau.grundbruch`) -- nur er kennt das
Gewicht des Wassers.

Seit 2026-12-18 ist auch der Boden ein Material (:mod:`opencivil.material.boden`):
statt phi_k, c_k, s_u und gamma am Eintrag waehlt der Grundbruch einen Boden
des Projekts; das Verhalten und die Partialfaktoren bleiben hier. Unter dem
Wasser zaehlt seither die gesaettigte Raumlast, gamma' = gamma_g - gamma_w
(Kap. 1.4), statt gamma - gamma_w.

Ebenfalls seit 2026-12-18 die Form, Rechteck oder Streifen
(:class:`~opencivil.geotechnik.fundamentform.Fundamentform`), wie der
Boden bricht, allgemein oder oertlich
(:class:`~opencivil.geotechnik.tragfaehigkeit.Abscheren`), und je
Kombination die Momente M_b und M_L, aus denen der Kern die wirksamen Masse
b' und L' rechnet -- vorher gab man diese als b und L ein. Die Vorgaben
rechnen wie vorher: ein Rechteck, allgemein, ohne Moment. Am Streifen
gelten die Zahlen einer Kombination je Meter (:meth:`GrundbruchEintrag.last`),
und M_L zaehlt nicht.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterator, List

from opencivil.core.einheiten import GRAD, KN, KNM, KPA, M, Groesse
from opencivil.core.sprache import T
from opencivil.geotechnik.fundament import VORGABEN
from opencivil.geotechnik.fundamentform import Fundamentform
from opencivil.geotechnik.tragfaehigkeit import Abscheren
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt.boden import Bodenwahl
from opencivil.projekt.eintraege import BauteilEintrag, Beschreibung
from opencivil.projekt.fallnamen import Fallnamen
from opencivil.projekt.felder import als_groesse, bereich, bereiche_der_felder
from opencivil.projekt.materialfelder import materialfeld, wenn
from opencivil.projekt.meldung import ProjektFehler
from opencivil.projekt.namen import erster_name


@dataclass
class GrundbruchkombinationEintrag(Beschreibung):
    """
    Eine Einwirkung auf das Fundament: N normal zur Sohle, T in ihrer
    Richtung, in kN, und die Momente an der Sohle, in kNm -- am Streifen je
    Meter, in kN/m und kNm/m (:meth:`GrundbruchEintrag.last`).
    """

    IM_ORT = T("Kombination")

    name: str
    N_Ed: float = bereich(1000.0, heisst=T("Druckkraft N_Ed"), einheit=KN, ueber=0.0)
    T_Ed: float = bereich(200.0, heisst=T("T_Ed, in Richtung von Bild 9.2.15,"), einheit=KN,
                          ab=0.0)
    M_b: float = bereich(0.0, heisst=T("Moment M_b"), einheit=KNM)
    """
    Das Moment um die Längsachse an der Sohle, in kNm: es schiebt die Last
    quer, e_b = M_b/N_Ed. Nur sein Betrag zählt; positiv liegt die Last auf
    der Seite, zu der T zeigt. Bis 2026-12-18 gab es kein Moment.
    """
    M_L: float = bereich(0.0, heisst=T("Moment M_L"), einheit=KNM)
    """Das Moment um die Querachse, in kNm: es schiebt die Last längs -- nur am Rechteck."""
    aktiv: bool = True
    """Ob die Kombination gerechnet wird. Ausgeschaltet bleibt sie stehen."""


@dataclass
class GrundbruchEintrag(Bodenwahl, BauteilEintrag):
    """
    Ein Flachfundament auf seinem Baugrund, mit seinen Einwirkungen -- den
    Boden und wie er traegt, erbt es von :class:`~opencivil.projekt.boden.Bodenwahl`,
    wie Pfahl und Boeschung.
    """

    BEZEICHNUNG = T("Grundbruch")
    STAMM = T("Fundament")
    VORGABEN = VORGABEN

    kennung: str
    name: str

    form: Fundamentform = Fundamentform.RECHTECK
    """Rechteck b × L oder Streifen, je Meter -- bis 2026-12-18 immer ein Rechteck."""

    abscheren: Abscheren = Abscheren.ALLGEMEIN
    """
    Wie der Boden bricht, drainiert: allgemein oder oertlich, mit 2/3 von
    phi'_k und c'_k (Kap. 9.2.7) -- bis 2026-12-18 immer allgemein.
    """

    gamma_phi: float = bereich(1.2, heisst=T("Partialfaktor γ_φ"), ueber=0.0)
    """Partialfaktor des Reibungswinkels -- SIA 267:2013, 5.3.2.2."""

    gamma_c: float = bereich(1.5, heisst=T("Partialfaktor γ_c"), ueber=0.0)
    """
    Partialfaktor der Kohäsion. Sie zählt nur, wo sie dauerhaft wirkt
    (SIA 267:2013, 8.5.1.6).
    """

    gamma_cu: float = bereich(1.5, heisst=T("Partialfaktor γ_cu"), ueber=0.0)
    """
    Partialfaktor der undrainierten Scherfestigkeit -- SIA 267:2013, 5.3.2.2,
    Tabelle 1. Bis 2026-11-19 galt dafür gamma_c, mit demselben Wert.
    """

    wasser: str = materialfeld("fluessigkeit", wirkt=wenn("verhalten", Verhalten.DRAINIERT))
    """
    Die Kennung des Grundwassers, einer Fluessigkeit -- nur drainiert, fuer
    gamma': undrainiert gelten totale Spannungen, das Wasser wirkt dort
    nicht. Bis 2026-11-27 stand hier die Zahl gamma_w = 10 kN/m³.
    """

    q_Ed: float = bereich(0.0, heisst=T("Auflast q_Ed"), einheit=KPA, ab=0.0)
    """
    Auflast neben dem Fundament in kPa. Sie zählt nur, wenn sie dauernd und
    auf beiden Seiten mindestens über L_Gl liegt (Kap. 9.2.5); sie wirkt
    günstig.
    """

    b: float = bereich(1.0, heisst=T("Breite b"), einheit=M, ueber=0.0)
    """Breite des Fundaments in m -- am Rechteck die kürzere Seite."""

    L: float = bereich(1.0, heisst=T("Länge L"), einheit=M, ueber=0.0)
    """Länge des Fundaments in m -- der Streifen liest sie nicht."""

    t1: float = bereich(0.0, heisst=T("Tiefe t_1"), einheit=M, ab=0.0)
    """Tiefe des höchsten möglichen Grundwasserspiegels unter Terrain, in m."""

    t: float = bereich(0.0, heisst=T("Tiefe t"), einheit=M, ab=0.0)
    """Tiefe der Fundamentsohle unter Terrain, in m."""

    alpha: float = bereich(0.0, heisst="α", einheit=GRAD, ab=0.0, unter=90.0)
    """Neigung der Sohle in Grad, positiv gegen T ansteigend (Bild 9.2.15)."""

    beta: float = bereich(0.0, heisst="β", einheit=GRAD, ab=0.0, unter=90.0)
    """Neigung des Geländes in Grad, positiv vom Fundament weg abfallend."""

    delta_faktor: float = bereich(1.0, heisst="δ_k/φ'_k", ueber=0.0)
    """
    Sohlreibungswinkel im Verhältnis zum Reibungswinkel, delta_k/phi'_k
    (SIA 267:2013, 8.4.1.1).
    """

    gamma_R: float = bereich(1.2, heisst=T("Widerstandsbeiwert γ_R"), ab=1.0)
    """
    Teilt den Grundbruch- und den Gleitwiderstand -- SIA 267:2013, 8.5.2.1,
    (29), (30): in der Regel 1.0 bis 1.2, 1.0 nur bei bewährten,
    zuverlässigen Verfahren. Vorgabe 1.2, auf der sicheren Seite (Benutzer,
    2026-12-03); bis dahin galt fest 1.0.
    """

    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    kombinationen: List[GrundbruchkombinationEintrag] = field(default_factory=list)

    @classmethod
    def neu(cls, kennung: str = "", name: str = "", *, sprache: str = "de") -> "GrundbruchEintrag":
        """Ein frischer Grundbruch, wie die Oberflaeche ihn anlegt: mit einer Kombination."""
        return cls(kennung=kennung, name=name, kombinationen=[GrundbruchkombinationEintrag(
            name=erster_name(T("Kombination"), sprache))])

    def kombination(self, name: str, *, N_Ed: float, T_Ed: float = 0.0, M_b: float = 0.0,
                    M_L: float = 0.0) -> GrundbruchkombinationEintrag:
        """
        Eine Kombination anfügen -- N normal zur Sohle, T in ihrer Richtung,
        in kN, die Momente in kNm; am Streifen je Meter.
        """
        eintrag = GrundbruchkombinationEintrag(name=name, N_Ed=N_Ed, T_Ed=T_Ed, M_b=M_b, M_L=M_L)
        self.kombinationen.append(eintrag)
        return eintrag

    @property
    def drainiert(self) -> bool:
        return self.verhalten is Verhalten.DRAINIERT

    def last(self, kombination: GrundbruchkombinationEintrag, feld: str) -> Groesse:
        """
        Eine Zahl der Kombination als Groesse: in der Einheit ihres Feldes,
        am Streifen dieselbe je Meter -- kN/m statt kN, kNm/m statt kNm
        (:meth:`~opencivil.geotechnik.fundamentform.Fundamentform.einheit`).
        """
        einheit = als_groesse(kombination, feld).anzeige
        return Groesse(getattr(kombination, feld), self.form.einheit(einheit))

    def fallnamen(self) -> List[Fallnamen]:
        """Die Namen der Kombinationen muessen sich unterscheiden."""
        return [Fallnamen.aus("kombinationen", T("Kombination"), self.kombinationen)]

    def regeln(self, wo: str) -> Iterator[ProjektFehler]:
        """
        Haelt unmoegliche Zahlen und Namen auf, bevor daraus ein Widerstand
        wird -- was mehrere Felder zusammen betrifft; wo jede Zahl fuer sich
        liegt, steht an ihrem Feld. Vor dem Rechnen und nicht beim Oeffnen:
        eine abgelegte Datei mit b = 0 oder zwei gleich benannten
        Kombinationen soll sich oeffnen und korrigieren lassen.
        """
        if not self.form.streifen and self.L < self.b:
            yield ProjektFehler(
                T("b ist die kürzere Seite des Fundaments – die Länge L = {self.L:g} m muss "
                  "mindestens so gross sein wie die Breite b = {self.b:g} m.", self=self), wo=wo,
                                falsch=True)


def einheiten_der_kombination(form: Fundamentform) -> Dict[str, str]:
    """
    Fuer die Maske: je Zahl einer Kombination die Einheit, in der sie an
    einem Fundament dieser Form steht -- am Streifen je Meter
    (:meth:`GrundbruchEintrag.last`).
    """
    return {name: form.einheit(b.einheit).beschriftung
            for name, b in bereiche_der_felder(GrundbruchkombinationEintrag).items()}
