"""
opencivil/projekt/verbindung.py -- Verbindungen, wie die Oberflaeche sie beschreibt.

VERANTWORTUNG:
Der :class:`VerbindungEintrag` als speicherbare Datenklasse: was verbunden
wird -- die Profile und ihre Stähle, das Holz, der Beton --, die Art der Verbindung und
die Kombinationen. Die Masse je Art stehen in einem eigenen Teil unter dem
Namen der Art (:class:`Artteil`), die Schrauben oder Stabdübel darin in einem
weiteren: ein Wechsel der Art deutet so keine Zahl um, und eine Art kann
mehrere Schraubenbilder haben (Plan vom 2026-12-22). Gerechnet wird in
:mod:`opencivil.verbindungen`.

DIE VORGABEN (nach Vorgabe, nicht vom Benutzer):
Ein IPE 300 an einer HEA 200, ein Fahnenblech von 10 mm mit drei Schrauben
M20 8.8 in Regelabständen und Kehlnähten von 6 mm, das Gelenk «beides»
(Benutzer, 2026-12-22), V = 100 kN. Ein Holz von 160 × 240 mm an einem
Schlitzblech von 8 mm mit 3 × 4 Stabdübeln ⌀12 aus S235 in Regelabständen.
Eine HEB 200 auf einer Fussplatte 300 × 300 × 25 mm, 30 mm Mörtel mit
f_ck = 50 N/mm² und ein Beton von 1.2 × 1.2 × 0.5 m; die Reibung mit μ = 0.20
hält V, sonst eine Knagge HEB 100 von 130 mm. Ein L 80 × 80 × 8 mit drei M20
8.8 an einem Knotenblech von 10 mm, unter 45° zur Naht. Eine Stirnplatte von
10 mm mit 2 × 3 M20 8.8, 110 mm über den Steg, und Kehlnähten von 4 mm.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Iterable, Iterator, List, Tuple

from opencivil.core.einheiten import EINHEITSLOS, GRAD, KN, KNM, MM, N_PRO_MM2, Groesse
from opencivil.core.sprache import T, ohne_punkt
from opencivil.material.holz import Feuchteklasse
from opencivil.projekt.aus_system import VonStabendenEintrag
from opencivil.projekt.eintraege import BauteilEintrag, Beschreibung, angehaengt
from opencivil.projekt.fallnamen import Fallnamen
from opencivil.projekt.felder import als_groesse, bereich, teil
from opencivil.projekt.materialfelder import materialfeld, wenn
from opencivil.projekt.meldung import ProjektFehler
from opencivil.projekt.namen import erster_name, naechster_name
from opencivil.stahlprofile.formen import I_PROFIL
from opencivil.stahlprofile.tabelle import profil
from opencivil.stahlprofile.winkel import winkel
from opencivil.verbindungen.arten import (
    ARTEN, Verbindungsart, knotenblech as am_knoten, schlitzblech as im_holz,
    stirnplatte as am_ende, stuetzenfuss as am_fuss, traegerende, winkelanschluss as am_winkel,
)
from opencivil.verbindungen.arten.auflage import Auflage
from opencivil.verbindungen.arten.fahnenblech import (
    VORGABEN_BLECH, VORGABEN_SCHRAUBEN, Abstandswahl, Anschluss, Blechlage, Gelenk, Spalten,
)
from opencivil.verbindungen.arten.traegerende import Ausklinkung
from opencivil.verbindungen.bauteil import Verbindungskombination
from opencivil.verbindungen.mittel.schraube import Festigkeitsklasse, Scherfuge, Schraubengroesse
from opencivil.verbindungen.mittel.stabduebel import Stabduebelgroesse


@dataclass
class VerbindungskombinationEintrag(Beschreibung):
    """Was die Verbindung überträgt, als Bemessungswerte der Tragsicherheit."""

    IM_ORT = T("Kombination")

    name: str
    V: float = bereich(100.0, heisst=T("Querkraft V"), einheit=KN)
    N: float = bereich(0.0, heisst=T("Normalkraft N"), einheit=KN)
    """Zug ist positiv."""

    M: float = bereich(0.0, heisst=T("Moment M"), einheit=KNM)
    """Mit Zug unten positiv -- nur, wo die Art ein Moment trägt."""

    stossartig: bool = False
    """Nur beim Holz: ob die Einwirkung stossartig ist."""

    aktiv: bool = True
    """Ob die Kombination gerechnet wird. Ausgeschaltet bleibt sie stehen."""

    def fuer_den_kern(self) -> Verbindungskombination:
        return Verbindungskombination(self.name, als_groesse(self, "V"), als_groesse(self, "N"),
                                      als_groesse(self, "M"), self.stossartig)


class Artteil(Beschreibung):
    """Die Masse einer Art, mit ihren Schrauben oder Stabdübeln in einem Teil davon."""

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        """Die Teile, deren Felder die Vorgaben der Art sind."""
        raise NotImplementedError

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        """Die Wahlen der Art, wie der Kern sie nimmt."""
        raise NotImplementedError

    def regeln_der_art(self, eintrag: "VerbindungEintrag", wo: str) -> Iterator[ProjektFehler]:
        """Was am ganzen Eintrag nur für diese Art gilt -- ohne eigene Regel nichts."""
        return iter(())

    def laengs_des_stegs(self) -> bool:
        """Ob ihr V längs des Stegs wirkt -- sonst längs der Flansche."""
        return True

    def profil_des_stabs(self, eintrag: "VerbindungEintrag") -> str:
        """Das Stahlprofil des angeschlossenen Bauteils -- leer, wo es keines ist."""
        return ""


def nur_i_profile(namen: Iterable[str], wo: str) -> Iterator[ProjektFehler]:
    """Jedes Profil gibt es, und es hat einen Steg zwischen zwei Flanschen."""
    for name in namen:
        try:
            form = profil(name).form
        except KeyError as grund:
            yield ProjektFehler(ohne_punkt(grund.args[0]), wo=wo, falsch=True)
            continue
        if form is not I_PROFIL:
            yield ProjektFehler(T("{profil} ist kein I-Profil – dieser Anschluss braucht einen "
                                  "Steg zwischen zwei Flanschen", profil=name), wo=wo,
                                falsch=True)


def nur_winkel(name: str, wo: str) -> Iterator[ProjektFehler]:
    """Den Winkel gibt es."""
    try:
        winkel(name)
    except KeyError as grund:
        yield ProjektFehler(ohne_punkt(grund.args[0]), wo=wo, falsch=True)


@dataclass
class SchraubenbildEintrag(Beschreibung):
    """Die Schrauben eines Anschlusses: welche, wie viele und wie sie stehen."""

    VORGABEN = VORGABEN_SCHRAUBEN

    groesse: Schraubengroesse = Schraubengroesse.M20
    klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8
    fuge: Scherfuge = Scherfuge.GEWINDE
    reihen: int = bereich(3, heisst=T("Schrauben übereinander"), ab=2, bis=12)
    spalten: Spalten = Spalten.EINE
    abstaende: Abstandswahl = Abstandswahl.REGEL
    p_1: float = bereich(60.0, heisst=T("Abstand p_1"), einheit=MM, ueber=0.0)
    p_2: float = bereich(60.0, heisst=T("Abstand p_2"), einheit=MM, ueber=0.0)
    e_1: float = bereich(40.0, heisst=T("Randabstand e_1"), einheit=MM, ueber=0.0)
    e_2: float = bereich(40.0, heisst=T("Randabstand e_2"), einheit=MM, ueber=0.0)
    e_T: float = bereich(40.0, heisst=T("Randabstand e_T"), einheit=MM, ueber=0.0)


@dataclass
class TraegerendeEintrag(Beschreibung):
    """Was am Ende eines Trägers wegfällt."""

    VORGABEN = traegerende.VORGABEN

    ausklinkung: Ausklinkung = Ausklinkung.KEINE
    l_A: float = bereich(100.0, heisst=T("Länge l_A"), einheit=MM, ueber=0.0)
    h_o: float = bereich(40.0, heisst=T("Tiefe h_o"), einheit=MM, ueber=0.0)
    h_u: float = bereich(40.0, heisst=T("Tiefe h_u"), einheit=MM, ueber=0.0)
    """Nur gebraucht, wo auch unten ausgeklinkt ist."""


@dataclass
class FahnenblechEintrag(Artteil):
    """Die Masse eines Fahnenblechs, mit seinen Schrauben."""

    VORGABEN = VORGABEN_BLECH

    anschluss: Anschluss = Anschluss.STUETZENFLANSCH
    gelenk: Gelenk = Gelenk.BEIDES
    lage: Blechlage = Blechlage.MITTE
    t: float = bereich(10.0, heisst=T("Dicke t"), einheit=MM, ueber=0.0, bis=30.0)
    """Bis 30 mm: so bleibt die Klemmdicke auch mit einer M12 unter 5 · d (SIA 263:2013, 6.2.6.3)."""

    g: float = bereich(10.0, heisst=T("Spalt g"), einheit=MM, ab=0.0)
    a: float = bereich(6.0, heisst=T("Kehlnaht a"), einheit=MM, ueber=0.0)
    a_o: float = bereich(50.0, heisst=T("Abstand a_o"), einheit=MM, ab=0.0)
    """Von der Oberkante des Trägers zum Blech -- nur mit eigener Lage gebraucht."""

    f_uE: float = bereich(510.0, heisst=T("Schweissgut f_uE"), einheit=N_PRO_MM2, ueber=0.0)
    schrauben: SchraubenbildEintrag = teil(SchraubenbildEintrag, heisst=T("Schrauben"))
    traegerende: TraegerendeEintrag = teil(TraegerendeEintrag, heisst=T("Ende des Trägers"))

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return self.schrauben, self, self.traegerende

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        """Mit Profilen, die es gibt (:meth:`regeln_der_art`)."""
        s = self.schrauben
        return {"anschluss": self.anschluss, "gelenk": self.gelenk, "lage": self.lage,
                "traeger": profil(eintrag.traeger), "tragend": profil(eintrag.tragend),
                "groesse": s.groesse, "klasse": s.klasse, "fuge": s.fuge, "spalten": s.spalten,
                "abstaende": s.abstaende, "ausklinkung": self.traegerende.ausklinkung}

    def regeln_der_art(self, eintrag: "VerbindungEintrag", wo: str) -> Iterator[ProjektFehler]:
        return nur_i_profile((eintrag.traeger, eintrag.tragend), wo)

    def profil_des_stabs(self, eintrag: "VerbindungEintrag") -> str:
        return eintrag.traeger


@dataclass
class SchraubenpaareEintrag(Beschreibung):
    """Schrauben in zwei Spalten, beidseits eines Stegs."""

    VORGABEN = am_ende.VORGABEN_SCHRAUBEN

    groesse: Schraubengroesse = Schraubengroesse.M20
    klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8
    fuge: Scherfuge = Scherfuge.GEWINDE
    reihen: int = bereich(3, heisst=T("Schrauben übereinander"), ab=2, bis=12)
    abstaende: Abstandswahl = Abstandswahl.REGEL
    w: float = bereich(110.0, heisst=T("Abstand w"), einheit=MM, ueber=0.0)
    p_1: float = bereich(60.0, heisst=T("Abstand p_1"), einheit=MM, ueber=0.0)
    e_1: float = bereich(40.0, heisst=T("Randabstand e_1"), einheit=MM, ueber=0.0)
    e_2: float = bereich(40.0, heisst=T("Randabstand e_2"), einheit=MM, ueber=0.0)


@dataclass
class StirnplatteEintrag(Artteil):
    """Die Masse einer kurzen Stirnplatte, mit ihren Schrauben."""

    VORGABEN = am_ende.VORGABEN_PLATTE

    anschluss: Auflage = Auflage.STUETZENFLANSCH
    lage: Blechlage = Blechlage.MITTE
    t: float = bereich(10.0, heisst=T("Dicke t"), einheit=MM, ueber=0.0, bis=30.0)
    a: float = bereich(4.0, heisst=T("Kehlnaht a"), einheit=MM, ueber=0.0)
    a_o: float = bereich(50.0, heisst=T("Abstand a_o"), einheit=MM, ab=0.0)
    """Von der Oberkante des Trägers zur Platte -- nur mit eigener Lage gebraucht."""

    f_uE: float = bereich(510.0, heisst=T("Schweissgut f_uE"), einheit=N_PRO_MM2, ueber=0.0)
    schrauben: SchraubenpaareEintrag = teil(SchraubenpaareEintrag, heisst=T("Schrauben"))
    traegerende: TraegerendeEintrag = teil(TraegerendeEintrag, heisst=T("Ende des Trägers"))

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return self.schrauben, self, self.traegerende

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        """Mit Profilen, die es gibt (:meth:`regeln_der_art`)."""
        s = self.schrauben
        return {"anschluss": self.anschluss, "lage": self.lage,
                "traeger": profil(eintrag.traeger), "tragend": profil(eintrag.tragend),
                "groesse": s.groesse, "klasse": s.klasse, "fuge": s.fuge, "abstaende": s.abstaende,
                "ausklinkung": self.traegerende.ausklinkung}

    def regeln_der_art(self, eintrag: "VerbindungEintrag", wo: str) -> Iterator[ProjektFehler]:
        return nur_i_profile((eintrag.traeger, eintrag.tragend), wo)

    def profil_des_stabs(self, eintrag: "VerbindungEintrag") -> str:
        return eintrag.traeger


@dataclass
class SchraubenspalteEintrag(Beschreibung):
    """Schrauben übereinander, in jedem Schenkel eines Winkels dieselben."""

    VORGABEN = am_winkel.VORGABEN_SCHRAUBEN

    groesse: Schraubengroesse = Schraubengroesse.M20
    klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8
    fuge: Scherfuge = Scherfuge.GEWINDE
    reihen: int = bereich(3, heisst=T("Schrauben übereinander"), ab=2, bis=12)
    abstaende: Abstandswahl = Abstandswahl.REGEL
    p_1: float = bereich(60.0, heisst=T("Abstand p_1"), einheit=MM, ueber=0.0)
    e_1: float = bereich(40.0, heisst=T("Randabstand e_1"), einheit=MM, ueber=0.0)


@dataclass
class WinkelanschlussEintrag(Artteil):
    """Die Masse eines Winkelanschlusses, mit seinen Schrauben."""

    VORGABEN = am_winkel.VORGABEN_WINKEL

    anschluss: Auflage = Auflage.STUETZENFLANSCH
    winkel: str = "L 100 x 100 x 10"
    schenkel: am_winkel.Stegschenkel = am_winkel.Stegschenkel.LANG
    """Nur bei einem ungleichschenkligen Winkel gebraucht."""

    winkelzahl: am_winkel.Winkelzahl = am_winkel.Winkelzahl.ZWEI
    lage: Blechlage = Blechlage.MITTE
    w_1: float = bereich(55.0, heisst=T("Wurzelmass w_1"), einheit=MM, ueber=0.0)
    w_2: float = bereich(55.0, heisst=T("Wurzelmass w_2"), einheit=MM, ueber=0.0)
    g: float = bereich(10.0, heisst=T("Spalt g"), einheit=MM, ab=0.0)
    a_o: float = bereich(50.0, heisst=T("Abstand a_o"), einheit=MM, ab=0.0)
    """Von der Oberkante des Trägers zum Winkel -- nur mit eigener Lage gebraucht."""

    schrauben: SchraubenspalteEintrag = teil(SchraubenspalteEintrag, heisst=T("Schrauben"))
    traegerende: TraegerendeEintrag = teil(TraegerendeEintrag, heisst=T("Ende des Trägers"))

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return self.schrauben, self, self.traegerende

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        """Mit Profilen und einem Winkel, die es gibt (:meth:`regeln_der_art`)."""
        s = self.schrauben
        return {"anschluss": self.anschluss, "lage": self.lage,
                "traeger": profil(eintrag.traeger), "tragend": profil(eintrag.tragend),
                "winkel": winkel(self.winkel), "schenkel": self.schenkel,
                "winkelzahl": self.winkelzahl, "groesse": s.groesse, "klasse": s.klasse,
                "fuge": s.fuge, "abstaende": s.abstaende,
                "ausklinkung": self.traegerende.ausklinkung}

    def regeln_der_art(self, eintrag: "VerbindungEintrag", wo: str) -> Iterator[ProjektFehler]:
        yield from nur_i_profile((eintrag.traeger, eintrag.tragend), wo)
        yield from nur_winkel(self.winkel, wo)

    def profil_des_stabs(self, eintrag: "VerbindungEintrag") -> str:
        return eintrag.traeger


@dataclass
class SchraubenreiheEintrag(Beschreibung):
    """Eine Reihe Schrauben längs eines Stabs."""

    VORGABEN = am_knoten.VORGABEN_SCHRAUBEN

    groesse: Schraubengroesse = Schraubengroesse.M20
    klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8
    fuge: Scherfuge = Scherfuge.GEWINDE
    anzahl: int = bereich(3, heisst=T("Schrauben hintereinander"), ab=2, bis=10)
    """Ab zwei: um eine einzige dreht sich der Stab."""

    abstaende: Abstandswahl = Abstandswahl.REGEL
    p_1: float = bereich(60.0, heisst=T("Abstand p_1"), einheit=MM, ueber=0.0)
    e_1: float = bereich(40.0, heisst=T("Randabstand e_1"), einheit=MM, ueber=0.0)
    e_K: float = bereich(40.0, heisst=T("Randabstand e_K"), einheit=MM, ueber=0.0)


@dataclass
class KnotenblechEintrag(Artteil):
    """Ein Stab an seinem Knotenblech, mit den Schrauben."""

    VORGABEN = am_knoten.VORGABEN_BLECH

    stabform: am_knoten.Stabform = am_knoten.Stabform.WINKEL
    winkel: str = "L 80 x 80 x 8"
    schenkel: am_knoten.Schenkelwahl = am_knoten.Schenkelwahl.LANG
    """Nur bei einem ungleichschenkligen Winkel gebraucht."""

    stabzahl: am_knoten.Stabzahl = am_knoten.Stabzahl.EINER
    linie: am_knoten.Systemlinie = am_knoten.Systemlinie.SCHWERACHSE
    w: float = bereich(45.0, heisst=T("Wurzelmass w"), einheit=MM, ueber=0.0)
    b_s: float = bereich(80.0, heisst=T("Breite b_s"), einheit=MM, ueber=0.0)
    t_s: float = bereich(10.0, heisst=T("Dicke t_s"), einheit=MM, ueber=0.0, bis=40.0)
    t: float = bereich(10.0, heisst=T("Dicke t"), einheit=MM, ueber=0.0, bis=40.0)
    b_K: float = bereich(120.0, heisst=T("Breite b_K"), einheit=MM, ueber=0.0)
    alpha: float = bereich(45.0, heisst=T("Winkel α"), einheit=GRAD, ab=20.0, bis=160.0)
    g: float = bereich(60.0, heisst=T("Abstand g"), einheit=MM, ueber=0.0)
    l_K: float = bereich(260.0, heisst=T("Länge l_K"), einheit=MM, ueber=0.0)
    e_N: float = bereich(0.0, heisst=T("Versatz e_N"), einheit=MM)
    a: float = bereich(4.0, heisst=T("Kehlnaht a"), einheit=MM, ueber=0.0)
    f_uE: float = bereich(510.0, heisst=T("Schweissgut f_uE"), einheit=N_PRO_MM2, ueber=0.0)
    schrauben: SchraubenreiheEintrag = teil(SchraubenreiheEintrag, heisst=T("Schrauben"))

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return self.schrauben, self

    @property
    def ist_winkel(self) -> bool:
        return self.stabform is am_knoten.Stabform.WINKEL

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        """Mit einem Winkel, den es gibt (:meth:`regeln_der_art`) -- oder ohne, als Flachstahl."""
        s = self.schrauben
        return {"stabform": self.stabform, "winkel": winkel(self.winkel) if self.ist_winkel else None,
                "schenkel": self.schenkel, "stabzahl": self.stabzahl, "linie": self.linie,
                "groesse": s.groesse, "klasse": s.klasse, "fuge": s.fuge, "abstaende": s.abstaende}

    def regeln_der_art(self, eintrag: "VerbindungEintrag", wo: str) -> Iterator[ProjektFehler]:
        if self.ist_winkel:
            yield from nur_winkel(self.winkel, wo)


@dataclass
class StabduebelbildEintrag(Beschreibung):
    """Die Stabdübel eines Anschlusses: welche, wie viele und wie sie stehen."""

    VORGABEN = im_holz.VORGABEN_STABDUEBEL

    groesse: Stabduebelgroesse = Stabduebelgroesse.D12
    f_uk: float = bereich(360.0, heisst=T("Zugfestigkeit f_uk"), einheit=N_PRO_MM2, ueber=0.0,
                          bis=1000.0)
    reihen: int = bereich(3, heisst=T("Reihen übereinander"), ab=1, bis=20)
    spalten: int = bereich(4, heisst=T("Stabdübel hintereinander"), ab=1, bis=20)
    abstaende: im_holz.Abstandswahl = im_holz.Abstandswahl.REGEL
    a_1: float = bereich(85.0, heisst=T("Abstand a_1"), einheit=MM, ueber=0.0)
    a_2: float = bereich(50.0, heisst=T("Abstand a_2"), einheit=MM, ueber=0.0)
    a_3: float = bereich(85.0, heisst=T("Abstand a_3"), einheit=MM, ueber=0.0)


@dataclass
class SchlitzblechEintrag(Artteil):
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
    lage: im_holz.Duebellage = im_holz.Duebellage.MITTE
    a_o: float = bereich(60.0, heisst=T("Abstand a_o"), einheit=MM, ueber=0.0)
    """Von der Oberkante des Holzes zur obersten Reihe -- nur mit eigener Lage gebraucht."""

    verstaerkung: im_holz.Verstaerkung = im_holz.Verstaerkung.KEINE
    R_90: float = bereich(10.0, heisst=T("Widerstand R_90"), einheit=KN, ueber=0.0)
    datenblatt: str = ""
    """Woher der Widerstand der Verstärkung kommt, etwa Produkt und Datenblatt."""

    stabduebel: StabduebelbildEintrag = teil(StabduebelbildEintrag, heisst=T("Stabdübel"))

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return self.stabduebel, self

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        """Dazu, welche Ränder die Kombinationen beanspruchen: ohne eine zählen alle als beansprucht."""
        faelle = [k for k in eintrag.kombinationen if k.aktiv]
        quer = not faelle or any(
            k.V or k.M or (k.N and self.lage is im_holz.Duebellage.EIGENE) for k in faelle)
        return {"groesse": self.stabduebel.groesse, "abstaende": self.stabduebel.abstaende,
                "bleche": self.bleche, "teilung": self.teilung, "lage": self.lage,
                "verstaerkung": self.verstaerkung, "feuchteklasse": self.feuchteklasse,
                "datenblatt": self.datenblatt, "quer": quer, "zug": quer or any(k.N > 0.0 for k in faelle)}


@dataclass
class StuetzenfussEintrag(Artteil):
    """Eine Stütze auf ihrer Fussplatte, mit Mörtel, Beton und der Knagge."""

    VORGABEN = am_fuss.VORGABEN

    stuetze: str = "HEB 200"
    druckweg: am_fuss.Druckweg = am_fuss.Druckweg.NAHT
    h_p: float = bereich(300.0, heisst=T("Länge h_p"), einheit=MM, ueber=0.0)
    b_p: float = bereich(300.0, heisst=T("Breite b_p"), einheit=MM, ueber=0.0)
    t: float = bereich(25.0, heisst=T("Dicke t"), einheit=MM, ueber=0.0)
    a: float = bereich(5.0, heisst=T("Kehlnaht a"), einheit=MM, ueber=0.0)
    f_uE: float = bereich(510.0, heisst=T("Schweissgut f_uE"), einheit=N_PRO_MM2, ueber=0.0)
    t_m: float = bereich(30.0, heisst=T("Mörtelfuge t_m"), einheit=MM, ueber=0.0)
    f_ckm: float = bereich(50.0, heisst=T("Mörtelfestigkeit f_ck,m"), einheit=N_PRO_MM2, ab=20.0)
    """Mindestens 20 N/mm² (SIA 262:2025, 5.5.5.5)."""

    L: float = bereich(1200.0, heisst=T("Länge L"), einheit=MM, ueber=0.0)
    B: float = bereich(1200.0, heisst=T("Breite B"), einheit=MM, ueber=0.0)
    H: float = bereich(500.0, heisst=T("Höhe H"), einheit=MM, ueber=0.0)
    richtung: am_fuss.Querrichtung = am_fuss.Querrichtung.STEG
    schub: am_fuss.Schubweg = am_fuss.Schubweg.REIBUNG
    mu: float = bereich(0.2, heisst=T("Reibbeiwert μ"), einheit=EINHEITSLOS, ab=0.0, bis=1.0)
    knagge: str = "HEB 100"
    l_K: float = bereich(130.0, heisst=T("Länge l_K"), einheit=MM, ueber=0.0)
    a_K: float = bereich(5.0, heisst=T("Kehlnaht a_K"), einheit=MM, ueber=0.0)

    @property
    def mit_knagge(self) -> bool:
        return self.schub is am_fuss.Schubweg.KNAGGE

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return (self,)

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        """Mit Profilen, die es gibt (:meth:`regeln_der_art`) -- die Knagge nur, wo sie V hält."""
        return {"stuetze": profil(self.stuetze), "druckweg": self.druckweg,
                "schub": self.schub, "richtung": self.richtung,
                "knagge": profil(self.knagge) if self.mit_knagge else None}

    def regeln_der_art(self, eintrag: "VerbindungEintrag", wo: str) -> Iterator[ProjektFehler]:
        return nur_i_profile((self.stuetze, *([self.knagge] if self.mit_knagge else [])), wo)

    def laengs_des_stegs(self) -> bool:
        return self.richtung is am_fuss.Querrichtung.STEG

    def profil_des_stabs(self, eintrag: "VerbindungEintrag") -> str:
        return self.stuetze


@dataclass
class VerbindungEintrag(BauteilEintrag):
    """Eine Verbindung -- siehe Dateikopf."""

    BEZEICHNUNG = T("Verbindung", zusammenhang="stahlbau")
    STAMM = T("Verbindung", zusammenhang="stahlbau")

    kennung: str
    name: str

    art: Verbindungsart = Verbindungsart.FAHNENBLECH
    traeger: str = "IPE 300"
    """Das Profil des Trägers, der angeschlossen wird."""

    stahl_traeger: str = materialfeld("baustahl", wirkt=wenn(
        "art", Verbindungsart.FAHNENBLECH, Verbindungsart.STIRNPLATTE,
        Verbindungsart.WINKELANSCHLUSS))
    stahl_stab: str = materialfeld("baustahl", wirkt=wenn("art", Verbindungsart.KNOTENBLECH))
    tragend: str = "HEA 200"
    """Das Profil, das ihn trägt: die Stütze oder der Hauptträger."""

    stahl_tragend: str = materialfeld("baustahl", wirkt=wenn(
        "art", Verbindungsart.FAHNENBLECH, Verbindungsart.STIRNPLATTE,
        Verbindungsart.WINKELANSCHLUSS, Verbindungsart.KNOTENBLECH))
    stahl_blech: str = materialfeld("baustahl")
    holz: str = materialfeld("holz", wirkt=wenn("art", Verbindungsart.SCHLITZBLECH))
    stahl_stuetze: str = materialfeld("baustahl", wirkt=wenn("art", Verbindungsart.STUETZENFUSS))
    beton: str = materialfeld("beton", wirkt=wenn("art", Verbindungsart.STUETZENFUSS))

    fahnenblech: FahnenblechEintrag = teil(FahnenblechEintrag, heisst=T("Fahnenblech"))
    stirnplatte: StirnplatteEintrag = teil(StirnplatteEintrag, heisst=T("Kurze Stirnplatte"))
    winkelanschluss: WinkelanschlussEintrag = teil(WinkelanschlussEintrag,
                                                   heisst=T("Winkelanschluss"))
    knotenblech: KnotenblechEintrag = teil(KnotenblechEintrag, heisst=T("Stab an Knotenblech"))
    schlitzblech: SchlitzblechEintrag = teil(SchlitzblechEintrag, heisst=T("Schlitzblech"))
    stuetzenfuss: StuetzenfussEintrag = teil(StuetzenfussEintrag, heisst=T("Stützenfuss"))
    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    kombinationen: List[VerbindungskombinationEintrag] = field(default_factory=list)
    """Die von Hand -- die aus einem Balkensystem kommen im Aufbau dazu."""

    von_stabenden: VonStabendenEintrag = teil(VonStabendenEintrag, heisst=T("Aus dem Balkensystem"))

    def bezuege(self) -> List[str]:
        return self.von_stabenden.bezuege()

    @property
    def artteil(self) -> Artteil:
        """Die Masse der gewählten Art."""
        return getattr(self, self.art.value)

    def regeln(self, wo: str) -> Iterator[ProjektFehler]:
        """Was die Art verlangt -- und eine Querkraft oder ein Moment nur, wo sie es trägt."""
        yield from self.artteil.regeln_der_art(self, wo)
        nimmt = ARTEN[self.art].NIMMT
        for k in self.kombinationen:
            if k.aktiv and k.V and "V" not in nimmt:
                yield ProjektFehler(T("die Kombination «{name}» hat eine Querkraft von {V:g} kN – "
                                      "diese Verbindung trägt keine", name=k.name, V=k.V),
                                    wo=wo, falsch=True)
            if k.aktiv and k.M and "M" not in nimmt:
                yield ProjektFehler(T("die Kombination «{name}» hat ein Moment von {M:g} kNm – "
                                      "diese Verbindung trägt keines", name=k.name, M=k.M),
                                    wo=wo, falsch=True)

    # -- Fuer den Kern --------------------------------------------------------

    def wahlen(self) -> Dict[str, Any]:
        """Die Wahlen der Art, wie der Kern sie nimmt."""
        return self.artteil.wahlen(self)

    def kernvorgaben(self) -> Dict[str, Groesse]:
        """Je Feld der Vorgaben, das gilt, seine Zahl -- eine feste kommt aus der Tabelle."""
        return {f.kurz: Groesse(f.bis, f.einheit) if f.fest else als_groesse(traeger, f.kurz)
                for traeger in self.artteil.traeger_der_vorgaben()
                for g in traeger.VORGABEN for f in g.fuer(traeger)}

    def form(self) -> Any:
        """Die Form aus den eingegebenen Zahlen -- für das Bild, auch wo nichts rechnet."""
        zahlen = self.kernvorgaben()
        return ARTEN[self.art].FORM.aus(self.wahlen(), lambda kurz: zahlen[kurz].si)

    # -- Fuer die Oberflaeche -------------------------------------------------

    @classmethod
    def neu(cls, kennung: str = "", name: str = "", *,
            sprache: str = "de") -> "VerbindungEintrag":
        """Eine frische Verbindung, wie die Oberfläche sie anlegt: mit einer Kombination."""
        return cls(kennung=kennung, name=name, kombinationen=[
            VerbindungskombinationEintrag(name=erster_name(T("Kombination"), sprache=sprache))])

    def kombination_anlegen(self, sprache: str = "de") -> VerbindungskombinationEintrag:
        """
        «+ Kombination»: «Kombination 3» in ``sprache``, mit der Vorgabe ihrer
        Klasse -- wo die Art keine Querkraft trägt, zieht sie mit derselben Zahl.
        """
        name = naechster_name(T("Kombination"), (k.name for k in self.kombinationen),
                              sprache=sprache)
        neu = VerbindungskombinationEintrag(name=name)
        if "V" not in ARTEN[self.art].NIMMT:
            neu.V, neu.N = neu.N, neu.V
        return angehaengt(self.kombinationen, neu)

    def fallnamen(self) -> List[Fallnamen]:
        """Die Namen der Kombinationen: jeder einmal, sonst träfen sich ihre Nachweise."""
        return [Fallnamen.aus("kombinationen", T("Kombination"), self.kombinationen)]

    # -- Fuer wer in Python baut (:mod:`opencivil.projekt.baukasten`) ------------

    def kombination(self, name: str, **felder: Any) -> VerbindungskombinationEintrag:
        """Eine Kombination: ``V`` und ``N`` in kN, Zug positiv, ``M`` in kNm."""
        return angehaengt(self.kombinationen, VerbindungskombinationEintrag(name=name, **felder))
