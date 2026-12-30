"""
opencivil/projekt/verbindung.py -- Verbindungen, wie die Oberflaeche sie beschreibt.

VERANTWORTUNG:
Der :class:`VerbindungEintrag` als speicherbare Datenklasse: was verbunden
wird -- die Profile und ihre Stähle, das Holz, der Beton --, die Art der Verbindung und
die Kombinationen. Die Masse je Art stehen in einem eigenen Teil unter dem
Namen der Art (:class:`~opencivil.projekt.artteil.Artteil`), die Schrauben oder Stabdübel darin in einem
weiteren: ein Wechsel der Art deutet so keine Zahl um, und eine Art kann
mehrere Schraubenbilder haben (Plan vom 2026-12-22). Gerechnet wird in
:mod:`opencivil.verbindungen`.

DIE VORGABEN (nach Vorgabe, nicht vom Benutzer):
Ein IPE 300 an einer HEA 200, ein Fahnenblech von 10 mm mit drei Schrauben
M20 8.8 in Regelabständen und Kehlnähten von 6 mm, das Gelenk «beides»
(Benutzer, 2026-12-22), V = 100 kN. Ein Holz von 160 × 240 mm an einem
Schlitzblech von 8 mm mit 3 × 4 Stabdübeln ⌀12 aus S235 in Regelabständen, eines
von 120 × 200 mm zwischen zwei Blechen von 8 mm mit 2 × 3 Bolzen M16 4.6.
Eine HEB 200 auf einer Fussplatte 300 × 300 × 25 mm, 30 mm Mörtel mit
f_ck = 50 N/mm² und ein Beton von 1.2 × 1.2 × 0.5 m; die Reibung mit μ = 0.20
hält V, sonst eine Knagge HEB 100 von 130 mm. Ein L 80 × 80 × 8 mit drei M20
8.8 an einem Knotenblech von 10 mm, unter 45° zur Naht. Eine Stirnplatte von
10 mm mit 2 × 3 M20 8.8, 110 mm über den Steg, und Kehlnähten von 4 mm.
Dieselbe HEB 200 eingespannt: eine Platte 400 × 300 × 30 mm auf einem Beton von
1.5 × 1.5 × 1.0 m und je Seite zwei gerippte Stäbe ⌀20 mit M20, 900 mm im Beton.
Derselbe IPE 300 auf einer Lagerplatte 150 × 200 × 20 mm, 40 mm hinter der Kante einer
Wand von 250 mm.
Eine Holzstütze 140 × 140 auf einer Platte 180 × 180 × 15 mm und eine Schwelle
140 × 100 auf 20 mm Mörtel, beide durch Reibung mit μ = 0.20 gehalten.
Derselbe IPE 300, biegesteif an die HEA 200 geschweisst: Kehlnähte von 6 mm an den
Flanschen und 4 mm am Steg, ohne Rippen und Stegbleche; sonst Rippen 90 × 10 und
ein Blech von 130 × 8 mm.
Ein Meter einer glatten Fuge von 250 mm Dicke mit ⌀12 alle 150 mm an beiden
Seiten; als Anschluss einer Wand unten mit Haken, oben gestossen. Eine Konsole von
300 × 400 mm Höhe, 300 mm vor der Stütze, die Last 150 mm vor ihr, mit vier ⌀14.
Ein Träger 300 × 650 mit einer Nase von 350 mm Höhe, darin vier ⌀14, dahinter vier
Bügel ⌀10 alle 50 mm und unten drei ⌀16.
Eine Ankerplatte 260 × 200 × 20 mit zwei mal zwei Kopfbolzen 22 × 150, daran ein Blech
von 220 × 12 mm, V in 60 mm Abstand, weit weg von jedem Rand.
Eine Stütze 400 × 400, 950 mm tief in einem Köcher mit glatten Flächen, Wänden von
250 mm und 75 mm Verguss mit f_ck = 30 N/mm²; oben und unten je vier Ringe ⌀14, auf jeder
Seite sechs senkrechte ⌀14.
Ein Stahlknoten beginnt ohne Anschluss, an einer Stütze, die weitergeht, ein freier Knoten ohne Teil.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Iterator, List, Tuple, Type

from opencivil.core.einheiten import GRAD, KN, KNM, MM, N_PRO_MM2, Groesse
from opencivil.core.sprache import T, ohne_punkt
from opencivil.projekt.artteil import Artteil, nur_i_profile
from opencivil.projekt.aus_system import VonStabendenEintrag
from opencivil.projekt.eintraege import BauteilEintrag, Beschreibung, angehaengt
from opencivil.projekt.fallnamen import Fallnamen
from opencivil.projekt.felder import als_groesse, bereich, teil
from opencivil.projekt.materialfelder import Wenn, materialfeld, wenn
from opencivil.projekt.meldung import ProjektFehler
from opencivil.projekt.namen import erster_name, naechster_name
from opencivil.projekt.verbindung_beton import (
    BetonauflagerEintrag, BetonierfugeEintrag, BewehrungsanschlussEintrag, KoecherEintrag, KonsoleEintrag,
)
from opencivil.projekt.verbindung_fuss import (
    AnkerplatteEintrag, EinspannungEintrag, StahlauflagerEintrag, StuetzenfussEintrag,
)
from opencivil.projekt.verbindung_frei import FreierKnotenEintrag
from opencivil.projekt.verbindung_holz_beton import HolzstuetzeEintrag, SchwelleBetonEintrag
from opencivil.projekt.verbindung_holz import (
    AussenblecheEintrag, BalkenschuhEintrag, GekreuztEintrag, HolzauflagerEintrag, LaschenstossEintrag, LochblechEintrag, NagelstossEintrag, SchlitzblechEintrag,
    SchwelleEintrag, VersatzEintrag, VollgewindeEintrag, WinkelverbinderEintrag,
)
from opencivil.projekt.verbindung_stahl import (
    RahmenknotenEintrag, RohranschlussEintrag, StahlknotenEintrag, StuetzenstossEintrag, TraegerstossEintrag,
)
from opencivil.stahlprofile.tabelle import profil
from opencivil.stahlprofile.winkel import winkel
from opencivil.verbindungen.arten import (
    Paarung, Verbindungsart, knotenblech as am_knoten, stirnplatte as am_ende,
    traegerende, winkelanschluss as am_winkel,
)
from opencivil.verbindungen.arten.auflage import Auflage
from opencivil.verbindungen.arten.fahnenblech import (
    VORGABEN_BLECH, VORGABEN_SCHRAUBEN, Abstandswahl, Anschluss, Blechlage, Gelenk, Spalten,
)
from opencivil.verbindungen.arten.rahmenknoten import Rippenwahl, Verstaerkung
from opencivil.verbindungen.arten.traegerende import Ausklinkung
from opencivil.verbindungen.bauteil import Verbindungskombination
from opencivil.verbindungen.mittel.anker import Verankerung
from opencivil.verbindungen.mittel.schraube import Festigkeitsklasse, Scherfuge, Schraubengroesse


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


def masse(klasse: Type[Artteil], art: Verbindungsart) -> Any:
    """Der Teil des Eintrags mit den Massen einer Art: er heisst wie sie."""
    return teil(klasse, heisst=art.klasse.WAS)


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
        Verbindungsart.WINKELANSCHLUSS, Verbindungsart.RAHMENKNOTEN, Verbindungsart.TRAEGERSTOSS,
        Verbindungsart.STAHLAUFLAGER))
    stahl_stab: str = materialfeld("baustahl", wirkt=wenn(
        "art", Verbindungsart.KNOTENBLECH, Verbindungsart.ROHRANSCHLUSS, Verbindungsart.FREIERKNOTEN))
    tragend: str = "HEA 200"
    """Das Profil, das ihn trägt: die Stütze oder der Hauptträger."""

    stahl_tragend: str = materialfeld("baustahl", wirkt=wenn(
        "art", Verbindungsart.FAHNENBLECH, Verbindungsart.STIRNPLATTE,
        Verbindungsart.WINKELANSCHLUSS, Verbindungsart.KNOTENBLECH, Verbindungsart.ROHRANSCHLUSS,
        Verbindungsart.RAHMENKNOTEN,
        Verbindungsart.STAHLKNOTEN))
    stahl_blech: str = materialfeld("baustahl", wirkt=Wenn((
        {"art": tuple(a for a in Verbindungsart if a.paarung not in (Paarung.HOLZ_HOLZ, Paarung.BETON_BETON)
                      and a not in (Verbindungsart.SCHWELLE_BETON, Verbindungsart.RAHMENKNOTEN,
                                     Verbindungsart.STAHLKNOTEN))},
        {"art": (Verbindungsart.RAHMENKNOTEN,), "rahmenknoten/rippen": (Rippenwahl.BEIDE,)},
        {"art": (Verbindungsart.RAHMENKNOTEN,),
         "rahmenknoten/verstaerkung": (Verstaerkung.EIN_BLECH, Verstaerkung.ZWEI_BLECHE)})))
    holz: str = materialfeld("holz", wirkt=wenn(
        "art", *Paarung.STAHL_HOLZ.arten,
        *Paarung.HOLZ_HOLZ.arten, *Paarung.HOLZ_BETON.arten))
    holz_2: str = materialfeld("holz", wirkt=wenn("art", *Paarung.HOLZ_HOLZ.arten))
    """Das zweite Holz: das der Laschen, das, an dem der Stab endet, oder das, worauf er drückt."""

    stahl_stuetze: str = materialfeld("baustahl", wirkt=wenn(
        "art", Verbindungsart.STUETZENFUSS, Verbindungsart.EINSPANNUNG, Verbindungsart.STUETZENSTOSS))
    beton: str = materialfeld("beton", wirkt=wenn(
        "art", *Paarung.STAHL_BETON.arten, *Paarung.HOLZ_BETON.arten, *Paarung.BETON_BETON.arten))
    beton_2: str = materialfeld("beton", wirkt=wenn(
        "art", Verbindungsart.BETONIERFUGE, Verbindungsart.BEWEHRUNGSANSCHLUSS))
    """Der zweite Beton: der neuere, über der Fuge."""

    betonstahl: str = materialfeld("betonstahl", wirkt=Wenn((
        {"art": (Verbindungsart.EINSPANNUNG,), "einspannung/verankerung": (Verankerung.STOSS,)},
        {"art": (Verbindungsart.BETONIERFUGE,), "betonierfuge/bewehrt": (True,)},
        {"art": (Verbindungsart.BEWEHRUNGSANSCHLUSS, Verbindungsart.KONSOLE, Verbindungsart.BETONAUFLAGER,
                 Verbindungsart.KOECHER)})))
    """Der Betonstahl der Stäbe: der Anker, wo sie gerippt sind, der durch eine Fuge, eines Zugbands oder Köchers."""

    fahnenblech: FahnenblechEintrag = masse(FahnenblechEintrag, Verbindungsart.FAHNENBLECH)
    stirnplatte: StirnplatteEintrag = masse(StirnplatteEintrag, Verbindungsart.STIRNPLATTE)
    winkelanschluss: WinkelanschlussEintrag = masse(WinkelanschlussEintrag, Verbindungsart.WINKELANSCHLUSS)
    knotenblech: KnotenblechEintrag = masse(KnotenblechEintrag, Verbindungsart.KNOTENBLECH)
    rohranschluss: RohranschlussEintrag = masse(RohranschlussEintrag, Verbindungsart.ROHRANSCHLUSS)
    rahmenknoten: RahmenknotenEintrag = masse(RahmenknotenEintrag, Verbindungsart.RAHMENKNOTEN)
    traegerstoss: TraegerstossEintrag = masse(TraegerstossEintrag, Verbindungsart.TRAEGERSTOSS)
    stuetzenstoss: StuetzenstossEintrag = masse(StuetzenstossEintrag, Verbindungsart.STUETZENSTOSS)
    stahlknoten: StahlknotenEintrag = masse(StahlknotenEintrag, Verbindungsart.STAHLKNOTEN)
    freierknoten: FreierKnotenEintrag = masse(FreierKnotenEintrag, Verbindungsart.FREIERKNOTEN)
    schlitzblech: SchlitzblechEintrag = masse(SchlitzblechEintrag, Verbindungsart.SCHLITZBLECH)
    aussenbleche: AussenblecheEintrag = masse(AussenblecheEintrag, Verbindungsart.AUSSENBLECHE)
    lochblech: LochblechEintrag = masse(LochblechEintrag, Verbindungsart.LOCHBLECH)
    laschenstoss: LaschenstossEintrag = masse(LaschenstossEintrag, Verbindungsart.LASCHENSTOSS)
    nagelstoss: NagelstossEintrag = masse(NagelstossEintrag, Verbindungsart.NAGELSTOSS)
    gekreuzt: GekreuztEintrag = masse(GekreuztEintrag, Verbindungsart.GEKREUZT)
    schwelle: SchwelleEintrag = masse(SchwelleEintrag, Verbindungsart.SCHWELLE)
    holzauflager: HolzauflagerEintrag = masse(HolzauflagerEintrag, Verbindungsart.HOLZAUFLAGER)
    versatz: VersatzEintrag = masse(VersatzEintrag, Verbindungsart.VERSATZ)
    vollgewinde: VollgewindeEintrag = masse(VollgewindeEintrag, Verbindungsart.VOLLGEWINDE)
    balkenschuh: BalkenschuhEintrag = masse(BalkenschuhEintrag, Verbindungsart.BALKENSCHUH)
    winkelverbinder: WinkelverbinderEintrag = masse(WinkelverbinderEintrag, Verbindungsart.WINKELVERBINDER)
    stuetzenfuss: StuetzenfussEintrag = masse(StuetzenfussEintrag, Verbindungsart.STUETZENFUSS)
    einspannung: EinspannungEintrag = masse(EinspannungEintrag, Verbindungsart.EINSPANNUNG)
    stahlauflager: StahlauflagerEintrag = masse(StahlauflagerEintrag, Verbindungsart.STAHLAUFLAGER)
    ankerplatte: AnkerplatteEintrag = masse(AnkerplatteEintrag, Verbindungsart.ANKERPLATTE)
    holzstuetze: HolzstuetzeEintrag = masse(HolzstuetzeEintrag, Verbindungsart.HOLZSTUETZE)
    schwellebeton: SchwelleBetonEintrag = masse(SchwelleBetonEintrag, Verbindungsart.SCHWELLE_BETON)
    betonierfuge: BetonierfugeEintrag = masse(BetonierfugeEintrag, Verbindungsart.BETONIERFUGE)
    bewehrungsanschluss: BewehrungsanschlussEintrag = masse(BewehrungsanschlussEintrag, Verbindungsart.BEWEHRUNGSANSCHLUSS)
    konsole: KonsoleEintrag = masse(KonsoleEintrag, Verbindungsart.KONSOLE)
    betonauflager: BetonauflagerEintrag = masse(BetonauflagerEintrag, Verbindungsart.BETONAUFLAGER)
    koecher: KoecherEintrag = masse(KoecherEintrag, Verbindungsart.KOECHER)
    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    kombinationen: List[VerbindungskombinationEintrag] = field(default_factory=list)
    """Die von Hand -- die aus einem Balkensystem kommen im Aufbau dazu."""

    von_stabenden: VonStabendenEintrag = teil(VonStabendenEintrag, heisst=T("Aus dem Balkensystem"))

    def bezuege(self) -> List[str]:
        """Das System und der Knoten, deren Kräfte sie nimmt, und die Verbindungen, die ein Knoten zusammenfasst."""
        return [*self.von_stabenden.bezuege(), *self.artteil.bezuege()]

    @property
    def artteil(self) -> Artteil:
        """Die Masse der gewählten Art."""
        return getattr(self, self.art.value)

    def regeln(self, wo: str) -> Iterator[ProjektFehler]:
        """Was die Art verlangt -- und V, N und M nur, wo sie es trägt."""
        yield from self.artteil.regeln_der_art(self, wo)
        nimmt = self.art.klasse.NIMMT
        for k in self.kombinationen:
            if k.aktiv and k.V and "V" not in nimmt:
                yield ProjektFehler(T("die Kombination «{name}» hat eine Querkraft von {V:g} kN – "
                                      "diese Verbindung trägt keine", name=k.name, V=k.V),
                                    wo=wo, falsch=True)
            if k.aktiv and k.N and "N" not in nimmt:
                yield ProjektFehler(T("die Kombination «{name}» hat eine Normalkraft von {N:g} kN – "
                                      "diese Verbindung trägt keine", name=k.name, N=k.N),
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
        return self.art.klasse.FORM.aus(self.wahlen(), lambda kurz: zahlen[kurz].si)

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
        if "V" not in self.art.klasse.NIMMT:
            neu.V, neu.N = neu.N, neu.V
        return angehaengt(self.kombinationen, neu)

    def fallnamen(self) -> List[Fallnamen]:
        """Die Namen der Kombinationen: jeder einmal, sonst träfen sich ihre Nachweise."""
        return [Fallnamen.aus("kombinationen", T("Kombination"), self.kombinationen)]

    # -- Fuer wer in Python baut (:mod:`opencivil.projekt.baukasten`) ------------

    def kombination(self, name: str, **felder: Any) -> VerbindungskombinationEintrag:
        """Eine Kombination: ``V`` und ``N`` in kN, Zug positiv, ``M`` in kNm."""
        return angehaengt(self.kombinationen, VerbindungskombinationEintrag(name=name, **felder))
