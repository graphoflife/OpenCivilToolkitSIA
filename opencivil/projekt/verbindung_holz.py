"""
opencivil/projekt/verbindung_holz.py -- die Verbindungen im Holz, wie die Oberfläche sie beschreibt.

VERANTWORTUNG:
Je Art einer Verbindung im Holz die Masse als speicherbare Datenklasse
(:class:`~opencivil.projekt.artteil.Artteil`), ihre Stabdübel oder Bolzen in
einem eigenen Teil darin. Die Vorgaben nennt :mod:`opencivil.projekt.verbindung`.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Dict, Tuple

from opencivil.core.einheiten import GRAD, KN, MM, N_PRO_MM2
from opencivil.core.sprache import T
from opencivil.material.holz import Feuchteklasse
from opencivil.projekt.artteil import Artteil
from opencivil.projekt.eintraege import Beschreibung
from opencivil.projekt.felder import bereich, teil
from opencivil.verbindungen.arten import (
    aussenbleche as aussen, balkenschuh as schuh, gekreuzt as kreuz, holzauflager as auflager, laschenstoss as stoss,
    lochblech as genagelt, mit_bolzen, nagelstoss, schlitzblech as im_holz, schwelle as auf_schwelle, versatz as am_gurt, vollgewinde as schraeg, winkelverbinder as halter,
)
from opencivil.verbindungen.arten.holzende import Abstandswahl, Stiftlage, Verstaerkung
from opencivil.verbindungen.mittel.formteil import Datenblattwert
from opencivil.verbindungen.mittel.nagel import Bohrung, Drahtgroesse, Nagelart, Nagelgroesse
from opencivil.verbindungen.mittel.querdruck import Eindrueckung, Verfahren
from opencivil.verbindungen.mittel.schraube import Festigkeitsklasse
from opencivil.verbindungen.mittel.stabduebel import Bolzengroesse, Stabduebelgroesse
from opencivil.verbindungen.mittel.vollgewinde import Gewindegroesse

if TYPE_CHECKING:
    from opencivil.projekt.verbindung import VerbindungEintrag


@dataclass
class StabduebelbildEintrag(Beschreibung):
    """Die Stabdübel eines Anschlusses: welche, wie viele und wie sie stehen."""

    VORGABEN = im_holz.VORGABEN_STABDUEBEL

    groesse: Stabduebelgroesse = Stabduebelgroesse.D12
    f_uk: float = bereich(360.0, heisst=T("Zugfestigkeit f_uk"), einheit=N_PRO_MM2, ueber=0.0,
                          bis=1000.0)
    reihen: int = bereich(3, heisst=T("Reihen übereinander"), ab=1, bis=20)
    spalten: int = bereich(4, heisst=T("Stabdübel hintereinander"), ab=1, bis=20)
    abstaende: Abstandswahl = Abstandswahl.REGEL
    a_1: float = bereich(85.0, heisst=T("Abstand a_1"), einheit=MM, ueber=0.0)
    a_2: float = bereich(50.0, heisst=T("Abstand a_2"), einheit=MM, ueber=0.0)
    a_3: float = bereich(85.0, heisst=T("Abstand a_3"), einheit=MM, ueber=0.0)


@dataclass
class BolzenbildEintrag(Beschreibung):
    """Die Bolzen eines Anschlusses: welche, wie viele und wie sie stehen."""

    VORGABEN = mit_bolzen.VORGABEN_BOLZEN

    groesse: Bolzengroesse = Bolzengroesse.M16
    klasse: Festigkeitsklasse = Festigkeitsklasse.K4_6
    reihen: int = bereich(2, heisst=T("Reihen übereinander"), ab=1, bis=20)
    spalten: int = bereich(3, heisst=T("Bolzen hintereinander"), ab=1, bis=20)
    abstaende: Abstandswahl = Abstandswahl.REGEL
    a_1: float = bereich(115.0, heisst=T("Abstand a_1"), einheit=MM, ueber=0.0)
    a_2: float = bereich(65.0, heisst=T("Abstand a_2"), einheit=MM, ueber=0.0)
    a_3: float = bereich(115.0, heisst=T("Abstand a_3"), einheit=MM, ueber=0.0)


@dataclass
class KreuzbolzenEintrag(BolzenbildEintrag):
    """Die Bolzen einer Kreuzung: ihre Abstände gelten in zwei Hölzern."""

    VORGABEN = kreuz.VORGABEN_BOLZEN

    groesse: Bolzengroesse = Bolzengroesse.M12
    spalten: int = bereich(2, heisst=T("Bolzen hintereinander"), ab=1, bis=20)
    abstaende: kreuz.Kreuzabstand = kreuz.Kreuzabstand.REGEL
    a_1: float = bereich(85.0, heisst=T("Abstand a_1"), einheit=MM, ueber=0.0)
    a_2: float = bereich(85.0, heisst=T("Abstand a_2"), einheit=MM, ueber=0.0)
    a_3: float = bereich(85.0, heisst=T("Abstand a_3"), einheit=MM, ueber=0.0)


class Holzteil(Artteil):
    """Was die Masse eines Holzes mit Stiften gemeinsam haben, womit auch immer es verbunden ist."""

    @property
    def stifte(self) -> Any:
        """Ihre Stabdübel oder Bolzen."""
        raise NotImplementedError

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return self.stifte, self

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        """Dazu, welche Ränder die Kombinationen beanspruchen: ohne eine zählen alle als beansprucht."""
        faelle = [k for k in eintrag.kombinationen if k.aktiv]
        quer = not faelle or any(
            k.V or k.M or (k.N and self.lage is Stiftlage.EIGENE) for k in faelle)
        return {"groesse": self.stifte.groesse, "abstaende": self.stifte.abstaende,
                "lage": self.lage, "verstaerkung": self.verstaerkung,
                "feuchteklasse": self.feuchteklasse, "datenblatt": self.datenblatt,
                "quer": quer, "zug": quer or any(k.N > 0.0 for k in faelle)}


@dataclass
class SchlitzblechEintrag(Holzteil):
    """Die Masse eines Holzes an Schlitzblechen, mit seinen Stabdübeln."""

    VORGABEN = im_holz.VORGABEN_ANSCHLUSS

    b: float = bereich(160.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    h: float = bereich(240.0, heisst=T("Höhe h"), einheit=MM, ueber=0.0)
    feuchteklasse: Feuchteklasse = Feuchteklasse.EINS
    u: float = bereich(20.0, heisst=T("Abstand u"), einheit=MM, ab=0.0)
    """Vom Gelenk bis zum Hirnholz."""

    bleche: im_holz.Blechzahl = im_holz.Blechzahl.EINS
    t: float = bereich(8.0, heisst=T("Dicke t"), einheit=MM, ueber=0.0, bis=30.0)
    s: float = bereich(10.0, heisst=T("Schlitz s"), einheit=MM, ueber=0.0)
    teilung: im_holz.Teilung = im_holz.Teilung.REGEL
    t_1: float = bereich(40.0, heisst=T("Seitenholz t_1"), einheit=MM, ueber=0.0)
    """Nur mit eigener Teilung gebraucht, ab zwei Blechen."""

    e_x: float = bereich(40.0, heisst=T("Randabstand e_x"), einheit=MM, ueber=0.0)
    e_z: float = bereich(40.0, heisst=T("Randabstand e_z"), einheit=MM, ueber=0.0)
    lage: Stiftlage = Stiftlage.MITTE
    a_o: float = bereich(60.0, heisst=T("Abstand a_o"), einheit=MM, ueber=0.0)
    """Von der Oberkante des Holzes zur obersten Reihe -- nur mit eigener Lage gebraucht."""

    verstaerkung: Verstaerkung = Verstaerkung.KEINE
    R_90: float = bereich(10.0, heisst=T("Widerstand R_90"), einheit=KN, ueber=0.0)
    datenblatt: str = ""
    """Woher der Widerstand der Verstärkung kommt, etwa Produkt und Datenblatt."""

    stabduebel: StabduebelbildEintrag = teil(StabduebelbildEintrag, heisst=T("Stabdübel"))

    @property
    def stifte(self) -> StabduebelbildEintrag:
        return self.stabduebel

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {**super().wahlen(eintrag), "bleche": self.bleche, "teilung": self.teilung}


@dataclass
class AussenblecheEintrag(Holzteil):
    """Die Masse eines Holzes zwischen zwei Blechen, mit seinen Bolzen."""

    VORGABEN = aussen.VORGABEN_ANSCHLUSS

    b: float = bereich(120.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    h: float = bereich(200.0, heisst=T("Höhe h"), einheit=MM, ueber=0.0)
    feuchteklasse: Feuchteklasse = Feuchteklasse.EINS
    u: float = bereich(20.0, heisst=T("Abstand u"), einheit=MM, ab=0.0)
    """Vom Gelenk bis zum Hirnholz."""

    t: float = bereich(8.0, heisst=T("Dicke t"), einheit=MM, ueber=0.0, bis=30.0)
    e_x: float = bereich(40.0, heisst=T("Randabstand e_x"), einheit=MM, ueber=0.0)
    e_z: float = bereich(40.0, heisst=T("Randabstand e_z"), einheit=MM, ueber=0.0)
    lage: Stiftlage = Stiftlage.MITTE
    a_o: float = bereich(65.0, heisst=T("Abstand a_o"), einheit=MM, ueber=0.0)
    """Von der Oberkante des Holzes zur obersten Reihe -- nur mit eigener Lage gebraucht."""

    verstaerkung: Verstaerkung = Verstaerkung.KEINE
    R_90: float = bereich(10.0, heisst=T("Widerstand R_90"), einheit=KN, ueber=0.0)
    datenblatt: str = ""
    """Woher der Widerstand der Verstärkung kommt, etwa Produkt und Datenblatt."""

    bolzen: BolzenbildEintrag = teil(BolzenbildEintrag, heisst=T("Bolzen"))

    @property
    def stifte(self) -> BolzenbildEintrag:
        return self.bolzen

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {**super().wahlen(eintrag), "klasse": self.bolzen.klasse}


@dataclass
class NagelbildEintrag(Beschreibung):
    """Die Nägel eines Anschlusses, auf jeder Seite dieselben: welche, wie viele und wie sie stehen."""

    VORGABEN = genagelt.VORGABEN_NAEGEL

    groesse: Nagelgroesse = Nagelgroesse.D4
    l: float = bereich(50.0, heisst=T("Länge l"), einheit=MM, ueber=0.0, bis=300.0)
    bohrung: Bohrung = Bohrung.OHNE
    reihen: int = bereich(5, heisst=T("Reihen übereinander"), ab=1, bis=40)
    spalten: int = bereich(4, heisst=T("Nägel hintereinander"), ab=1, bis=40)
    abstaende: genagelt.Nagelabstand = genagelt.Nagelabstand.REGEL
    a_1: float = bereich(40.0, heisst=T("Abstand a_1"), einheit=MM, ueber=0.0)
    a_2: float = bereich(20.0, heisst=T("Abstand a_2"), einheit=MM, ueber=0.0)
    a_3: float = bereich(60.0, heisst=T("Abstand a_3"), einheit=MM, ueber=0.0)


@dataclass
class LochblechEintrag(Holzteil):
    """Die Masse eines Holzes zwischen zwei Lochblechen, mit seinen Nägeln."""

    VORGABEN = genagelt.VORGABEN_ANSCHLUSS

    b: float = bereich(120.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    h: float = bereich(200.0, heisst=T("Höhe h"), einheit=MM, ueber=0.0)
    feuchteklasse: Feuchteklasse = Feuchteklasse.EINS
    u: float = bereich(5.0, heisst=T("Abstand u"), einheit=MM, ab=0.0)
    """Vom Gelenk bis zum Hirnholz: bei einem Stoss die halbe Fuge."""

    t: float = bereich(2.0, heisst=T("Dicke t"), einheit=MM, ueber=0.0, bis=6.0)
    d_0: float = bereich(5.0, heisst=T("Loch d_0"), einheit=MM, ueber=0.0, bis=20.0)
    raster: float = bereich(20.0, heisst=T("Lochraster"), einheit=MM, ueber=0.0)
    e_x: float = bereich(10.0, heisst=T("Randabstand e_x"), einheit=MM, ueber=0.0)
    e_z: float = bereich(10.0, heisst=T("Randabstand e_z"), einheit=MM, ueber=0.0)
    lage: Stiftlage = Stiftlage.MITTE
    a_o: float = bereich(60.0, heisst=T("Abstand a_o"), einheit=MM, ueber=0.0)
    """Von der Oberkante des Holzes zur obersten Reihe -- nur mit eigener Lage gebraucht."""

    verstaerkung: Verstaerkung = Verstaerkung.KEINE
    R_90: float = bereich(10.0, heisst=T("Widerstand R_90"), einheit=KN, ueber=0.0)
    datenblatt: str = ""
    """Woher der Widerstand der Verstärkung kommt, etwa Produkt und Datenblatt."""

    naegel: NagelbildEintrag = teil(NagelbildEintrag, heisst=T("Nägel"))

    @property
    def stifte(self) -> NagelbildEintrag:
        return self.naegel

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {**super().wahlen(eintrag), "bohrung": self.naegel.bohrung}


@dataclass
class LaschenstossEintrag(Holzteil):
    """Die Masse eines Stosses mit zwei Laschen aus Holz, mit den Bolzen einer Seite."""

    VORGABEN = stoss.VORGABEN_ANSCHLUSS

    b: float = bereich(120.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    h: float = bereich(200.0, heisst=T("Höhe h"), einheit=MM, ueber=0.0)
    feuchteklasse: Feuchteklasse = Feuchteklasse.EINS
    u: float = bereich(0.0, heisst=T("Abstand u"), einheit=MM, ab=0.0)
    """Von der Mitte des Stosses bis zum Hirnholz."""

    t_L: float = bereich(60.0, heisst=T("Dicke t_L"), einheit=MM, ueber=0.0)
    lage: Stiftlage = Stiftlage.MITTE
    a_o: float = bereich(65.0, heisst=T("Abstand a_o"), einheit=MM, ueber=0.0)
    """Von der Oberkante des Holzes zur obersten Reihe -- nur mit eigener Lage gebraucht."""

    verstaerkung: Verstaerkung = Verstaerkung.KEINE
    R_90: float = bereich(10.0, heisst=T("Widerstand R_90"), einheit=KN, ueber=0.0)
    """In jedem der Hölzer."""

    datenblatt: str = ""
    """Woher der Widerstand der Verstärkung kommt, etwa Produkt und Datenblatt."""

    bolzen: BolzenbildEintrag = teil(BolzenbildEintrag, heisst=T("Bolzen"))

    @property
    def stifte(self) -> BolzenbildEintrag:
        return self.bolzen

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {**super().wahlen(eintrag), "klasse": self.bolzen.klasse}


@dataclass
class StossnagelEintrag(Beschreibung):
    """Die Nägel einer Seite des Stosses, durch jede Lasche dieselben."""

    VORGABEN = nagelstoss.VORGABEN_NAEGEL

    art: Nagelart = Nagelart.GLATT
    groesse: Drahtgroesse = Drahtgroesse.D40
    l: float = bereich(100.0, heisst=T("Länge l"), einheit=MM, ueber=0.0, bis=300.0)
    bohrung: Bohrung = Bohrung.OHNE
    reihen: int = bereich(6, heisst=T("Reihen übereinander"), ab=1, bis=40)
    spalten: int = bereich(4, heisst=T("Nägel hintereinander"), ab=1, bis=40)
    abstaende: nagelstoss.Nagelabstand = nagelstoss.Nagelabstand.REGEL
    a_1: float = bereich(40.0, heisst=T("Abstand a_1"), einheit=MM, ueber=0.0)
    a_2: float = bereich(20.0, heisst=T("Abstand a_2"), einheit=MM, ueber=0.0)
    a_3: float = bereich(60.0, heisst=T("Abstand a_3"), einheit=MM, ueber=0.0)


@dataclass
class NagelstossEintrag(Holzteil):
    """Die Masse eines Stosses mit zwei genagelten Laschen, mit den Nägeln einer Seite."""

    VORGABEN = nagelstoss.VORGABEN_ANSCHLUSS

    b: float = bereich(100.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    h: float = bereich(200.0, heisst=T("Höhe h"), einheit=MM, ueber=0.0)
    feuchteklasse: Feuchteklasse = Feuchteklasse.EINS
    u: float = bereich(0.0, heisst=T("Abstand u"), einheit=MM, ab=0.0)
    """Von der Mitte des Stosses bis zum Hirnholz."""

    t_L: float = bereich(40.0, heisst=T("Dicke t_L"), einheit=MM, ueber=0.0)
    lage: Stiftlage = Stiftlage.MITTE
    a_o: float = bereich(65.0, heisst=T("Abstand a_o"), einheit=MM, ueber=0.0)
    """Von der Oberkante des Holzes zur obersten Reihe -- nur mit eigener Lage gebraucht."""

    verstaerkung: Verstaerkung = Verstaerkung.KEINE
    R_90: float = bereich(10.0, heisst=T("Widerstand R_90"), einheit=KN, ueber=0.0)
    """In jedem der Hölzer."""

    datenblatt: str = ""
    """Woher der Widerstand der Verstärkung kommt, etwa Produkt und Datenblatt."""

    naegel: StossnagelEintrag = teil(StossnagelEintrag, heisst=T("Nägel"))

    @property
    def stifte(self) -> StossnagelEintrag:
        return self.naegel

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {**super().wahlen(eintrag), "bohrung": self.naegel.bohrung, "nagelart": self.naegel.art}


@dataclass
class GekreuztEintrag(Holzteil):
    """Die Masse zweier Hölzer, die sich kreuzen, mit ihren Bolzen."""

    VORGABEN = kreuz.VORGABEN_ANSCHLUSS

    anordnung: kreuz.Anordnung = kreuz.Anordnung.ZANGE
    b: float = bereich(60.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    """Die des Stabs -- bei einer Zange die eines ihrer beiden Hölzer."""

    h: float = bereich(200.0, heisst=T("Höhe h"), einheit=MM, ueber=0.0)
    b_2: float = bereich(120.0, heisst=T("Breite b_2"), einheit=MM, ueber=0.0)
    h_2: float = bereich(200.0, heisst=T("Höhe h_2"), einheit=MM, ueber=0.0)
    gamma: float = bereich(90.0, heisst=T("Winkel γ"), einheit=GRAD, ab=kreuz.WINKEL_AB,
                           bis=kreuz.WINKEL_BIS)
    feuchteklasse: Feuchteklasse = Feuchteklasse.EINS
    lage: Stiftlage = Stiftlage.MITTE
    a_o: float = bereich(60.0, heisst=T("Abstand a_o"), einheit=MM, ueber=0.0)
    """Von der Oberkante des Stabs zur obersten Reihe -- nur mit eigener Lage gebraucht."""

    verstaerkung: Verstaerkung = Verstaerkung.KEINE
    R_90: float = bereich(10.0, heisst=T("Widerstand R_90"), einheit=KN, ueber=0.0)
    """In jedem der Hölzer."""

    datenblatt: str = ""
    """Woher der Widerstand der Verstärkung kommt, etwa Produkt und Datenblatt."""

    bolzen: KreuzbolzenEintrag = teil(KreuzbolzenEintrag, heisst=T("Bolzen"))

    @property
    def stifte(self) -> KreuzbolzenEintrag:
        return self.bolzen

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        """Dazu, ob ein Moment in die Bolzen kommt: ein einzelner trägt keines."""
        dreht = any(k.aktiv and (k.M or (k.N and self.lage is Stiftlage.EIGENE))
                    for k in eintrag.kombinationen)
        return {**super().wahlen(eintrag), "klasse": self.bolzen.klasse,
                "anordnung": self.anordnung, "dreht": dreht}


class Druckteil(Artteil):
    """Was die Masse gemeinsam haben, wo Holz auf Holz drückt."""

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return (self,)

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {"verfahren": self.verfahren, "eindrueckung": self.eindrueckung,
                "feuchteklasse": self.feuchteklasse}


@dataclass
class SchwelleEintrag(Druckteil):
    """Die Masse einer Stütze aus Holz und der Schwelle darunter."""

    VORGABEN = auf_schwelle.VORGABEN

    b: float = bereich(140.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    h: float = bereich(140.0, heisst=T("Tiefe h"), einheit=MM, ueber=0.0)
    b_2: float = bereich(140.0, heisst=T("Breite b_2"), einheit=MM, ueber=0.0)
    h_2: float = bereich(140.0, heisst=T("Höhe h_2"), einheit=MM, ueber=0.0)
    v_l: float = bereich(200.0, heisst=T("Vorholz v_l"), einheit=MM, ab=0.0)
    v_r: float = bereich(200.0, heisst=T("Vorholz v_r"), einheit=MM, ab=0.0)
    l_1: float = bereich(2000.0, heisst=T("Abstand l_1"), einheit=MM, ueber=0.0)
    """Bis zur nächsten Stütze -- nur mit dem Anhang C gebraucht."""

    verfahren: Verfahren = Verfahren.TABELLE
    eindrueckung: Eindrueckung = Eindrueckung.KLEIN
    feuchteklasse: Feuchteklasse = Feuchteklasse.EINS


@dataclass
class HolzauflagerEintrag(Druckteil):
    """Die Masse eines Trägers aus Holz, seines Auflagers und seiner Ausklinkung."""

    VORGABEN = auflager.VORGABEN

    b: float = bereich(140.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    h: float = bereich(240.0, heisst=T("Höhe h"), einheit=MM, ueber=0.0)
    l: float = bereich(140.0, heisst=T("Auflagerlänge l"), einheit=MM, ueber=0.0)
    ue: float = bereich(0.0, heisst=T("Überstand ü"), einheit=MM, ab=0.0)
    unterlage: auflager.Unterlage = auflager.Unterlage.UNTERZUG
    b_S: float = bereich(140.0, heisst=T("Breite b_S"), einheit=MM, ueber=0.0)
    """Die der Stütze -- die übrigen Masse der Unterlage gelten für den Unterzug."""

    b_2: float = bereich(140.0, heisst=T("Breite b_2"), einheit=MM, ueber=0.0)
    h_2: float = bereich(280.0, heisst=T("Höhe h_2"), einheit=MM, ueber=0.0)
    v_l: float = bereich(400.0, heisst=T("Vorholz v_l"), einheit=MM, ab=0.0)
    v_r: float = bereich(400.0, heisst=T("Vorholz v_r"), einheit=MM, ab=0.0)
    l_1: float = bereich(3000.0, heisst=T("Abstand l_1"), einheit=MM, ueber=0.0)
    """Bis zur nächsten Kontaktfläche am Träger -- mit ``l_2`` nur mit dem Anhang C gebraucht."""

    l_2: float = bereich(500.0, heisst=T("Abstand l_2"), einheit=MM, ueber=0.0)
    ausklinkung: auflager.Kerblage = auflager.Kerblage.KEINE
    dh: float = bereich(40.0, heisst=T("Tiefe Δh"), einheit=MM, ueber=0.0)
    s: float = bereich(10.0, heisst=T("Abstand s"), einheit=MM, ab=0.0)
    """Vom Rand des Auflagers bis zur Ecke der Ausklinkung."""

    verstaerkung: Verstaerkung = Verstaerkung.KEINE
    """Nur mit einer Ausklinkung unten gebraucht."""

    R_90: float = bereich(10.0, heisst=T("Widerstand R_90"), einheit=KN, ueber=0.0)
    datenblatt: str = ""
    """Woher der Widerstand der Verstärkung kommt, etwa Produkt und Datenblatt."""

    verfahren: Verfahren = Verfahren.TABELLE
    eindrueckung: Eindrueckung = Eindrueckung.KLEIN
    feuchteklasse: Feuchteklasse = Feuchteklasse.EINS

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {**super().wahlen(eintrag), "unterlage": self.unterlage,
                "ausklinkung": self.ausklinkung, "verstaerkung": self.verstaerkung,
                "datenblatt": self.datenblatt}


@dataclass
class VersatzEintrag(Artteil):
    """Die Masse einer Strebe, des Gurts und des Einschnitts darin."""

    VORGABEN = am_gurt.VORGABEN

    b: float = bereich(140.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    d: float = bereich(160.0, heisst=T("Höhe d"), einheit=MM, ueber=0.0)
    beta: float = bereich(45.0, heisst=T("Winkel β"), einheit=GRAD, ab=15.0, bis=75.0)
    b_2: float = bereich(140.0, heisst=T("Breite b_2"), einheit=MM, ueber=0.0)
    h: float = bereich(200.0, heisst=T("Höhe h"), einheit=MM, ueber=0.0)
    a_v: float = bereich(250.0, heisst=T("Vorholz a_v"), einheit=MM, ueber=0.0)
    versatz: am_gurt.Versatzform = am_gurt.Versatzform.EINFACH
    t_v: float = bereich(40.0, heisst=T("Tiefe t_v"), einheit=MM, ueber=0.0)
    t_1: float = bereich(25.0, heisst=T("Tiefe t_1"), einheit=MM, ueber=0.0)
    """Mit ``t_2`` nur beim doppelten Versatz gebraucht, ``t_v`` nur beim einfachen."""

    t_2: float = bereich(45.0, heisst=T("Tiefe t_2"), einheit=MM, ueber=0.0)
    feuchteklasse: Feuchteklasse = Feuchteklasse.EINS

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return (self,)

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {"versatz": self.versatz, "feuchteklasse": self.feuchteklasse}


@dataclass
class VollgewindeEintrag(Artteil):
    """Die Masse zweier Träger und der schrägen Schrauben zwischen ihnen."""

    VORGABEN = schraeg.VORGABEN

    b: float = bereich(140.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    h: float = bereich(200.0, heisst=T("Höhe h"), einheit=MM, ueber=0.0)
    b_2: float = bereich(140.0, heisst=T("Breite b_2"), einheit=MM, ueber=0.0)
    h_2: float = bereich(240.0, heisst=T("Höhe h_2"), einheit=MM, ueber=0.0)
    o: float = bereich(0.0, heisst=T("Abstand o"), einheit=MM, ab=0.0)
    groesse: Gewindegroesse = Gewindegroesse.D8
    stellung: schraeg.Schraubenstellung = schraeg.Schraubenstellung.GEKREUZT
    alpha: float = bereich(30.0, heisst=T("Winkel α"), einheit=GRAD, ab=30.0, bis=60.0)
    """Ab 30°: flacher gilt eine andere Gleichung der Norm."""

    l_1: float = bereich(190.0, heisst=T("Gewinde l_1"), einheit=MM, ueber=0.0)
    l_2: float = bereich(150.0, heisst=T("Gewinde l_2"), einheit=MM, ueber=0.0)
    spalten: int = bereich(1, heisst=T("Schrauben nebeneinander", zusammenhang="holz"), ab=1, bis=10)
    a_y: float = bereich(60.0, heisst=T("Abstand a_y"), einheit=MM, ueber=0.0)
    c: float = bereich(60.0, heisst=T("Abstand c"), einheit=MM, ab=0.0)
    """Nur gebraucht, wo sich die Schrauben kreuzen."""

    reihen: int = bereich(1, heisst=T("Schrauben übereinander", zusammenhang="holz"), ab=1, bis=10)
    a_z: float = bereich(70.0, heisst=T("Abstand a_z"), einheit=MM, ueber=0.0)
    produkt: schraeg.Schraubenprodukt = schraeg.Schraubenprodukt.NORM
    R_t: float = bereich(12.0, heisst=T("Zugwiderstand R_t"), einheit=KN, ueber=0.0)
    """Mit den nächsten vier nur nach Datenblatt gebraucht."""

    R_k: float = bereich(7.0, heisst=T("Knickwiderstand R_k"), einheit=KN, ueber=0.0)
    a_x: float = bereich(12.0, heisst=T("Mindestabstand a_x"), einheit=MM, ab=0.0)
    a_e: float = bereich(40.0, heisst=T("Mindestabstand a_e"), einheit=MM, ab=0.0)
    datenblatt: str = ""
    """Woher die Widerstände der Schraube und der Verstärkung kommen, etwa Produkt und Datenblatt."""

    verstaerkung: Verstaerkung = Verstaerkung.KEINE
    R_90: float = bereich(10.0, heisst=T("Widerstand R_90"), einheit=KN, ueber=0.0)
    """Der der Verstärkung quer zur Faser, in jedem der beiden Hölzer."""

    feuchteklasse: Feuchteklasse = Feuchteklasse.EINS

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return (self,)

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {"groesse": self.groesse, "stellung": self.stellung, "produkt": self.produkt,
                "datenblatt": self.datenblatt, "verstaerkung": self.verstaerkung,
                "feuchteklasse": self.feuchteklasse}


@dataclass
class BalkenschuhEintrag(Artteil):
    """Die Masse zweier Träger und des Balkenschuhs zwischen ihnen."""

    VORGABEN = schuh.VORGABEN

    b: float = bereich(100.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    h: float = bereich(200.0, heisst=T("Höhe h"), einheit=MM, ueber=0.0)
    b_2: float = bereich(140.0, heisst=T("Breite b_2"), einheit=MM, ueber=0.0)
    h_2: float = bereich(240.0, heisst=T("Höhe h_2"), einheit=MM, ueber=0.0)
    o: float = bereich(0.0, heisst=T("Abstand o"), einheit=MM, ab=0.0)
    h_S: float = bereich(150.0, heisst=T("Höhe h_S"), einheit=MM, ueber=0.0)
    z_o: float = bereich(130.0, heisst=T("Abstand z_o"), einheit=MM, ueber=0.0)
    z_u: float = bereich(20.0, heisst=T("Abstand z_u"), einheit=MM, ueber=0.0)
    wert: Datenblattwert = Datenblattwert.KENNZEICHNEND
    R_ab: float = bereich(20.0, heisst=T("Widerstand nach unten"), einheit=KN, ab=0.0)
    R_auf: float = bereich(0.0, heisst=T("Widerstand nach oben"), einheit=KN, ab=0.0)
    R_N: float = bereich(0.0, heisst=T("Widerstand längs"), einheit=KN, ab=0.0)
    datenblatt: str = ""
    """Woher die Widerstände des Schuhs und der Verstärkung kommen, etwa Produkt und Datenblatt."""

    verstaerkung: Verstaerkung = Verstaerkung.KEINE
    R_90: float = bereich(10.0, heisst=T("Widerstand R_90"), einheit=KN, ueber=0.0)
    """Der der Verstärkung quer zur Faser, in jedem der beiden Hölzer."""

    feuchteklasse: Feuchteklasse = Feuchteklasse.EINS

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return (self,)

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {"wert": self.wert, "datenblatt": self.datenblatt, "verstaerkung": self.verstaerkung,
                "feuchteklasse": self.feuchteklasse}


@dataclass
class WinkelverbinderEintrag(Artteil):
    """Die Masse zweier Hölzer, die sich kreuzen, und der Winkel in der Ecke zwischen ihnen."""

    VORGABEN = halter.VORGABEN

    b: float = bereich(100.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    h: float = bereich(200.0, heisst=T("Höhe h"), einheit=MM, ueber=0.0)
    b_2: float = bereich(140.0, heisst=T("Breite b_2"), einheit=MM, ueber=0.0)
    h_2: float = bereich(200.0, heisst=T("Höhe h_2"), einheit=MM, ueber=0.0)
    anzahl: halter.Winkelzahl = halter.Winkelzahl.ZWEI
    z_o: float = bereich(80.0, heisst=T("Abstand z_o"), einheit=MM, ueber=0.0)
    z_u: float = bereich(60.0, heisst=T("Abstand z_u"), einheit=MM, ueber=0.0)
    wert: Datenblattwert = Datenblattwert.KENNZEICHNEND
    R_auf: float = bereich(6.0, heisst=T("Widerstand nach oben"), einheit=KN, ab=0.0)
    R_H: float = bereich(4.0, heisst=T("Widerstand längs"), einheit=KN, ab=0.0)
    """Beide je Winkel."""

    datenblatt: str = ""
    """Woher die Widerstände der Winkel und der Verstärkung kommen, etwa Produkt und Datenblatt."""

    verstaerkung: Verstaerkung = Verstaerkung.KEINE
    R_90: float = bereich(10.0, heisst=T("Widerstand R_90"), einheit=KN, ueber=0.0)
    """Der der Verstärkung quer zur Faser, in jedem der beiden Hölzer."""

    feuchteklasse: Feuchteklasse = Feuchteklasse.EINS

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return (self,)

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {"wert": self.wert, "anzahl": self.anzahl, "datenblatt": self.datenblatt,
                "verstaerkung": self.verstaerkung, "feuchteklasse": self.feuchteklasse}
