"""
opencivil/projekt/boeschung.py -- eine Böschung, wie die Oberfläche sie beschreibt.

VERANTWORTUNG:
Der :class:`BoeschungEintrag`: eine Böschung im Schnitt, gezeichnet aus
Knoten -- ihre Schichten, je die Linie ihrer Oberkante mit den Werten ihres
Bodens, ihr Grundwasserspiegel und der Spiegel nach einer raschen
Absenkung, die Gleitkreise von Hand, je ein
Mittelpunkt mit seinem Radius, die Gleitpolygone von Hand, je ein
Polygonzug, die Suchraster, je ein Viereck mit der Zahl seiner
Mittelpunkte und einem Bereich von Radien, die Lasten auf dem Gelände, die
Wände und die Anker, je eine Strecke von Knoten zu Knoten --, oder, als
unendlich lange Böschung, ihr Hang (:class:`HangEintrag`), dazu das
Verfahren der Kreise, die Zahlen des Nachweises, das Wasser und das
Erdbeben. Als speicherbare Datenklasse wie die Wand aus
Mauerwerk (:mod:`opencivil.projekt.mauerwerk`), mit dem Baukasten, der ohne
Oberfläche zeichnet. Gerechnet wird in :mod:`opencivil.boeschung`.

ALLES HÄNGT AN KNOTEN:
Jede Linie ist ein Zug von Knoten. Liegen zwei Punkte genau aufeinander,
teilen sie einen Knoten (:mod:`opencivil.projekt.netz`): wer ihn
verschiebt, verschiebt beide -- etwa den Fuss der Böschung in zwei
Schichten zugleich.

KOORDINATEN UND EINHEITEN:
x nach rechts, y nach oben, in m. Raumlasten in kN/m³, Kohäsion und
Scherfestigkeit in kPa, der Reibungswinkel in Grad.

DER BODEN JE SCHICHT:
γ über dem Grundwasser, γ_g unter ihm, gesättigt -- statt γ_r im Plan vom
2026-11-27: so heisst die gesättigte Raumlast im Buch (Kap. 1.4), und unter
dem Wasser zählt γ' = γ_g − γ_w. Feucht wiegt ein Boden nie mehr als
gesättigt; das Feld γ weist eine grössere Zahl ab. Die Vorgaben wie beim
Pfahl -- γ = 20 kN/m³, drainiert mit φ'_k = 30° und c'_k = 0, undrainiert
mit s_u,k = 50 kPa --, γ_g = 21 kN/m³ eins darüber: nach Vorgabe, nicht
nachgeschlagen.

DER NACHWEIS:
Für Kreise Bishop als Vorgabe, Fellenius zum Vergleich; ein Gleitpolygon
rechnet nach Janbu, ohne Wahl. Die Partialfaktoren des Bodens
nach SIA 267:2013, Tabelle 1, wie beim Grundbruch, und γ_R = 1.0, die untere
Grenze von Gl. (20) (Plan vom 2026-11-27). Ein Gleitkreis von Hand hat r =
10 m, bis man ihn ändert -- nach Vorgabe, nicht nachgeschlagen. Das Wasser
ist eine Flüssigkeit des Projekts wie beim Grundbruch; es zählt nur, wo ein
Grundwasserspiegel gezeichnet ist.

DIE SUCHE:
Ein Suchraster hat 10 × 10 Mittelpunkte und je 11 Radien von 5 bis 15 m,
1100 Kreise; ein Gleitkörper zählt erst ab 0.5 m Tiefe -- nach Vorgabe,
nicht nachgeschlagen: flachere Rutschungen an der Oberfläche schützt man
anders, und ohne Kohäsion wäre der ungünstigste Körper sonst beliebig
flach. Höchstens 30 je Richtung und 30 Radien: die Seite rechnet jeden
Kreis nach jeder Änderung neu. Vom gefundenen Kreis aus sucht es ein
ungünstigeres Gleitpolygon, bis man das abschaltet -- nach Vorgabe, nicht
nachgeschlagen: in geschichtetem Boden lässt SIA 267:2013, 14.4.3.4 Kreise
allein nicht gelten. Ein Gleitkreis von Hand, der
ausschliesst, wird nicht nachgewiesen; sein Gleitkörper begrenzt die
Suche: jeder, der ganz oder zur Hälfte in ihm liegt, fällt weg (Plan vom
2026-11-27; die Hälfte nach Vorgabe, nicht nachgeschlagen -- siehe
opencivil/boeschung/suche.py).

LASTEN, WÄNDE UND ANKER:
Eine Last wirkt lotrecht auf das Gelände, zwischen den x ihrer Enden, mit
q = 10 kPa und veränderlich, bis man es ändert; veränderliche zählen
γ_Q = 1.30-fach (SIA 260:2013, 4.4.3.4, Tabelle 1, Typ 3). Eine Wand geht
von ihrem Kopf, dem oberen Ende, zum Fuss; ihr Widerstand ist gerechnet,
mit M_Rd = 300 kNm/m und V_Rd = 500 kN/m, oder von Hand, R_d = 100 kN/m.
Ein Anker geht von seinem Kopf bis zum Ende seines Verankerungskörpers,
mit P_0 = 300 kN, γ_A = 1.0, R_k = 600 kN, γ_M = 1.35 -- die untere
Grenze von Gl. (57) --, s = 2 m und l_v = 5 m. Die Zahlen ohne Normstelle
sind nach Vorgabe, nicht nachgeschlagen: ein Beispiel, das man ändert.

DIE RASCHE ABSENKUNG:
Ein zweiter Spiegel, auch eine Linie von Rand zu Rand: wo das Wasser nach
der Absenkung steht. Er zählt nur mit Grundwasserspiegel; wie, sagt
:mod:`opencivil.boeschung.modell`.

DIE UNENDLICH LANGE BÖSCHUNG:
Mit ``art`` «unendlich» rechnet statt der Zeichnung ein Hang: α = 20°, die
Gleitfläche t = 3 m tief, ohne Wasser -- und wo es hangparallel strömt, sein
Spiegel t_w = 1 m tief --, mit demselben Boden wie eine neue Schicht; nach
Vorgabe, nicht nachgeschlagen: ein Beispiel, das man ändert. Tiefen gelten
lotrecht, wie im Buch (Kap. 9.1.8). Was gezeichnet ist, bleibt und rechnet
wieder, sobald sie «beliebig» ist. Das Wasser zählt dort nur mit
hangparallelem Wasser.

DAS ERDBEBEN:
Bis man es einschaltet, rechnet die Böschung ohne Erdbeben. Dann wie die
Wand aus Mauerwerk mit Zone Z1b, Baugrundklasse C und Bauwerksklasse I,
dazu q_a = 1.5, der kleinere Wert für eine Böschung nach SIA 267:2013,
Tabelle 2, q_h = 1.5 für übliche Gleitkreise nach Tabelle 3 und ψ_2 = 0.6
für Verkehr bis 3.5 t nach SIA 260:2013, Anhang A, Tabelle 2 -- die
Auswahl nach Vorgabe, nicht nachgeschlagen: ein Beispiel, das man ändert.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, List, Sequence, Union

from opencivil.boeschung.erdbeben import Erdbeben, Verhaltensbeiwert
from opencivil.boeschung.modell import Boeschungsart, Lastart, Wandwiderstand
from opencivil.boeschung.unendlich import Hangwasser
from opencivil.boeschung.verfahren import KREISVERFAHREN, Lamellenverfahren
from opencivil.core.einheiten import GRAD, KN, KN_PRO_M, KN_PRO_M3, KNM_PRO_M, KPA, M
from opencivil.erdbeben.ersatzkraft import Baugrundklasse, Bauwerksklasse, Erdbebenzone
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt.eintraege import BauteilEintrag, Beschreibung
from opencivil.projekt.lesen import bereich, einer_von, lesen, materialfeld, teil
from opencivil.projekt.netz import Netz, neue_kennung

#: Ein Ort im Baukasten: die Kennung eines Knotens oder ``(x, y)`` in m.
Ort = Union[str, Sequence[float]]

#: Womit die Kennungen der Teile einer Böschung beginnen.
VORSILBEN = {"schichten": "S", "grundwasser": "W", "absenkung": "AS", "gleitkreise": "G", "polygone": "P",
             "raster": "R", "lasten": "L", "waende": "WA", "anker": "A"}

#: Wie viele Mittelpunkte je Richtung und Radien ein Suchraster höchstens hat -- siehe Dateikopf.
HOECHSTENS = 30


@dataclass
class BoeschungsknotenEintrag(Beschreibung):
    """Ein Punkt des Schnitts, in m."""

    kennung: str = ""
    x: float = bereich(0.0, heisst="x", einheit=M)
    y: float = bereich(0.0, heisst="y", einheit=M)


@dataclass
class Bodenwerte(Beschreibung):
    """Die Werte eines Bodens: einer Schicht, und eines Hangs -- an einer Stelle, für beide."""

    gamma: float = bereich(20.0, heisst="Raumlast γ", einheit=KN_PRO_M3, ueber=0.0,
                           bis_feld="gamma_g", zeichen="γ")
    """Über dem Grundwasser, feucht."""

    gamma_g: float = bereich(21.0, heisst="Raumlast gesättigt γ_g", einheit=KN_PRO_M3,
                             ueber=0.0, zeichen="γ_g")
    """Unter dem Grundwasser."""

    verhalten: Verhalten = Verhalten.DRAINIERT
    phi_k: float = bereich(30.0, heisst="Reibungswinkel φ'_k", einheit=GRAD, ab=0.0, unter=90.0,
                           zeichen="φ'_k")
    c_k: float = bereich(0.0, heisst="Kohäsion c'_k", einheit=KPA, ab=0.0, zeichen="c'_k")
    s_u: float = bereich(50.0, heisst="Scherfestigkeit s_u,k", einheit=KPA, ab=0.0,
                         zeichen="s_u,k")


@dataclass
class BoeschungsschichtEintrag(Bodenwerte):
    """Eine Schicht: die Linie ihrer Oberkante, von Rand zu Rand, und die Werte ihres Bodens."""

    kennung: str = ""
    knoten: List[str] = field(default_factory=list)


@dataclass
class HangEintrag(Bodenwerte):
    """
    Die unendlich lange Böschung: wie steil der Hang ist, wie tief die
    Gleitfläche liegt, ob und wie tief Wasser parallel zum Hang strömt, und
    sein Boden -- siehe Dateikopf.
    """

    alpha: float = bereich(20.0, heisst="Neigung α", einheit=GRAD, ueber=0.0, unter=90.0, zeichen="α")
    t: float = bereich(3.0, heisst="Tiefe der Gleitfläche t", einheit=M, ueber=0.0, zeichen="t")
    """Lotrecht unter dem Gelände."""

    grundwasser: Hangwasser = Hangwasser.OHNE
    t_w: float = bereich(1.0, heisst="Tiefe des Grundwasserspiegels t_w", einheit=M, ab=0.0, zeichen="t_w")
    """Lotrecht unter dem Gelände -- nur mit hangparallelem Wasser gebraucht."""


@dataclass
class GrundwasserEintrag(Beschreibung):
    """Der Grundwasserspiegel: eine Linie von Rand zu Rand."""

    kennung: str = ""
    knoten: List[str] = field(default_factory=list)


@dataclass
class AbsenkungEintrag(Beschreibung):
    """Der Spiegel nach einer raschen Absenkung: eine Linie von Rand zu Rand."""

    kennung: str = ""
    knoten: List[str] = field(default_factory=list)


@dataclass
class GleitkreisEintrag(Beschreibung):
    """
    Ein Gleitkreis von Hand: sein Mittelpunkt, ein Knoten, und sein Radius
    -- nachgewiesen oder, mit ``ausschliessen``, eine Grenze der Suche.
    """

    kennung: str = ""
    knoten: str = ""
    r: float = bereich(10.0, heisst="Radius r", einheit=M, ueber=0.0, zeichen="r")
    ausschliessen: bool = False
    """Ob sein Gleitkörper aus der Suche fällt, samt jedem, der zur Hälfte oder mehr in ihm liegt."""


@dataclass
class GleitpolygonEintrag(Beschreibung):
    """
    Ein Gleitpolygon von Hand: eine Gleitfläche als Polygonzug von Knoten,
    etwa längs einer weichen Schicht -- gerechnet nach Janbu.
    """

    kennung: str = ""
    knoten: List[str] = field(default_factory=list)


@dataclass
class SuchrasterEintrag(Beschreibung):
    """
    Ein Suchraster: sein Viereck, ein Zug von vier Knoten, die Zahl seiner
    Mittelpunkte je Richtung und der Bereich seiner Radien -- siehe Dateikopf.
    """

    kennung: str = ""
    knoten: List[str] = field(default_factory=list)
    n_x: int = bereich(10, heisst="Mittelpunkte in x", ab=1, bis=HOECHSTENS, zeichen="n_x")
    n_y: int = bereich(10, heisst="Mittelpunkte in y", ab=1, bis=HOECHSTENS, zeichen="n_y")
    r_min: float = bereich(5.0, heisst="Kleinster Radius r_min", einheit=M, ueber=0.0,
                           bis_feld="r_max", zeichen="r_min")
    r_max: float = bereich(15.0, heisst="Grösster Radius r_max", einheit=M, ueber=0.0,
                           zeichen="r_max")
    n_r: int = bereich(11, heisst="Radien je Mittelpunkt", ab=1, bis=HOECHSTENS, zeichen="n_r")
    t_min: float = bereich(0.5, heisst="Kleinste Tiefe eines Gleitkörpers t_min", einheit=M,
                           ab=0.0, zeichen="t_min")
    suchen: bool = True
    """Ob die Suche vom ungünstigsten Kreis des Rasters aus Mittelpunkt und Radius verschiebt."""

    polygon: bool = True
    """Ob vom gefundenen Kreis aus ein ungünstigeres Gleitpolygon gesucht wird, nach Janbu."""


@dataclass
class BoeschungslastEintrag(Beschreibung):
    """Eine Last auf dem Gelände, von Knoten zu Knoten: sie wirkt lotrecht zwischen den x der beiden."""

    kennung: str = ""
    von: str = ""
    bis: str = ""
    q: float = bereich(10.0, heisst="Last q", einheit=KPA, ab=0.0, zeichen="q")
    art: Lastart = Lastart.VERAENDERLICH


@dataclass
class BoeschungswandEintrag(Beschreibung):
    """
    Eine Wand, etwa ein Baugrubenabschluss, von Knoten zu Knoten -- welcher
    oben liegt, ist ihr Kopf. Ihr Widerstand gerechnet, aus M_Rd und V_Rd,
    oder von Hand, R_d.
    """

    kennung: str = ""
    von: str = ""
    bis: str = ""
    widerstand: Wandwiderstand = Wandwiderstand.GERECHNET
    M_Rd: float = bereich(300.0, heisst="Biegewiderstand M_Rd", einheit=KNM_PRO_M, ab=0.0,
                          zeichen="M_Rd")
    V_Rd: float = bereich(500.0, heisst="Querkraftwiderstand V_Rd", einheit=KN_PRO_M, ab=0.0,
                          zeichen="V_Rd")
    R_d: float = bereich(100.0, heisst="Widerstand R_d", einheit=KN_PRO_M, ab=0.0, zeichen="R_d")


@dataclass
class BoeschungsankerEintrag(Beschreibung):
    """
    Ein vorgespannter Anker, von seinem Kopf (``von``) bis zum Ende seines
    Verankerungskörpers (``bis``) -- im Schnitt eine Reihe, s auseinander.
    """

    kennung: str = ""
    von: str = ""
    bis: str = ""
    P_0: float = bereich(300.0, heisst="Festsetzkraft P_0", einheit=KN, ab=0.0, zeichen="P_0")
    gamma_A: float = bereich(1.0, heisst="Ankerkraftbeiwert γ_A", ueber=0.0, zeichen="γ_A")
    R_k: float = bereich(600.0, heisst="Tragwiderstand R_k", einheit=KN, ab=0.0, zeichen="R_k")
    gamma_M: float = bereich(1.35, heisst="Widerstandsbeiwert γ_M", ab=1.35, zeichen="γ_M")
    """Nie unter 1.35: Gl. (57)."""

    abstand: float = bereich(2.0, heisst="Abstand der Anker s", einheit=M, ueber=0.0, zeichen="s")
    l_v: float = bereich(5.0, heisst="Länge des Verankerungskörpers l_v", einheit=M, ueber=0.0,
                         zeichen="l_v")


@dataclass
class BoeschungEintrag(BauteilEintrag):
    """
    Eine Böschung im Schnitt. Ohne Regeln, die das ganze Projekt aufhielten:
    was ihrer Zeichnung fehlt, steht in ihren Meldungen, und die anderen
    Bauteile rechnen weiter.
    """

    BEZEICHNUNG = "Böschung"
    STAMM = "Böschung"
    ERSTE_MATERIALIEN = {"wasser": "fluessigkeit"}

    kennung: str
    name: str
    art: Boeschungsart = Boeschungsart.BELIEBIG
    """Gezeichnet oder unendlich lang -- was die andere Art braucht, bleibt und wartet."""

    knoten: List[BoeschungsknotenEintrag] = field(default_factory=list)
    schichten: List[BoeschungsschichtEintrag] = field(default_factory=list)
    grundwasser: List[GrundwasserEintrag] = field(default_factory=list)
    absenkung: List[AbsenkungEintrag] = field(default_factory=list)
    gleitkreise: List[GleitkreisEintrag] = field(default_factory=list)
    polygone: List[GleitpolygonEintrag] = field(default_factory=list)
    raster: List[SuchrasterEintrag] = field(default_factory=list)
    lasten: List[BoeschungslastEintrag] = field(default_factory=list)
    waende: List[BoeschungswandEintrag] = field(default_factory=list)
    anker: List[BoeschungsankerEintrag] = field(default_factory=list)
    hang: HangEintrag = teil(HangEintrag, heisst="Hang")
    """Die unendlich lange Böschung -- nur mit ``art`` «unendlich» gerechnet."""

    verfahren: Lamellenverfahren = einer_von(KREISVERFAHREN, Lamellenverfahren.BISHOP)
    """Wie ein Gleitkreis gerechnet wird -- ein Gleitpolygon nach Janbu."""
    gamma_phi: float = bereich(1.2, heisst="Partialfaktor γ_φ", ueber=0.0)
    gamma_c: float = bereich(1.5, heisst="Partialfaktor γ_c", ueber=0.0)
    gamma_cu: float = bereich(1.5, heisst="Partialfaktor γ_cu", ueber=0.0)
    gamma_Q: float = bereich(1.3, heisst="Lastbeiwert γ_Q", ueber=0.0)
    gamma_R: float = bereich(1.0, heisst="Widerstandsbeiwert γ_R", ab=1.0)
    """Nie unter 1.0: Gl. (20) nennt 1.0 bis 1.2."""

    wasser: str = materialfeld("fluessigkeit")
    """
    Die Kennung des Grundwassers, einer Flüssigkeit -- nur mit
    Grundwasserspiegel gebraucht, als unendlich lange Böschung nur mit
    hangparallelem Wasser (:meth:`mit_wasser`).
    """

    erdbeben: Erdbeben = Erdbeben.OHNE
    zone: Erdbebenzone = Erdbebenzone.Z1B
    baugrund: Baugrundklasse = Baugrundklasse.C
    bauwerksklasse: Bauwerksklasse = Bauwerksklasse.I
    q_a: Verhaltensbeiwert = Verhaltensbeiwert.Q_15
    q_h: float = bereich(1.5, heisst="Beiwert q_h", ab=1.0)
    """Nie unter 1.0: Tabelle 3 beginnt dort."""

    psi_2: float = bereich(0.6, heisst="Beiwert ψ_2", ab=0.0, bis=1.0)

    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    def lagen(self) -> dict:
        """Kennung -> ``(x, y)`` jedes Knotens, in m."""
        return {k.kennung: (k.x, k.y) for k in self.knoten}

    @property
    def mit_wasser(self) -> bool:
        """Ob sie Wasser braucht: gezeichnet mit Grundwasserspiegel, unendlich lang mit hangparallelem Wasser."""
        if self.art is Boeschungsart.UNENDLICH:
            return self.hang.grundwasser is Hangwasser.HANGPARALLEL
        return bool(self.grundwasser)

    # -- Zeichnen ohne Oberfläche -------------------------------------------

    def netz(self) -> Netz:
        return Netz(self, neu=lambda kennung, x, y: BoeschungsknotenEintrag(kennung, x, y),
                    achsen=("x", "y"))

    def _knoten(self, netz: Netz, ort: Ort) -> str:
        return ort if isinstance(ort, str) else netz.an(float(ort[0]), float(ort[1]))

    def _anlegen(self, liste: str, cls: type, felder: dict, wo: str) -> Any:
        eintrag = lesen(cls, felder, f"Böschung '{self.name}': {wo}",
                        cls(kennung=neue_kennung(self, VORSILBEN[liste],
                                                 (e.kennung for e in getattr(self, liste)))))
        getattr(self, liste).append(eintrag)
        return eintrag

    def unendlich_lang(self, **felder: Any) -> HangEintrag:
        """
        Die Böschung als unendlich langer Hang -- als Stichwort ``alpha`` in
        Grad, ``t`` und ``t_w`` in m, ``grundwasser``, ohne oder
        hangparallel, und die Werte seines Bodens wie bei :meth:`schicht`.
        Was gezeichnet ist, bleibt; es rechnet wieder mit ``art`` «beliebig».
        """
        self.hang = lesen(HangEintrag, felder, f"Böschung '{self.name}': Hang", self.hang)
        self.art = Boeschungsart.UNENDLICH
        return self.hang

    def schicht(self, punkte: Sequence[Ort], **felder: Any) -> BoeschungsschichtEintrag:
        """
        Eine Schicht, deren Oberkante durch diese Punkte geht -- die Werte
        ihres Bodens als Stichwort: ``gamma`` und ``gamma_g`` in kN/m³,
        ``verhalten``, ``phi_k`` in Grad, ``c_k`` und ``s_u`` in kPa.
        """
        netz = self.netz()
        return self._anlegen("schichten", BoeschungsschichtEintrag,
                             {"knoten": [self._knoten(netz, p) for p in punkte], **felder},
                             "Schicht")

    def grundwasserspiegel(self, punkte: Sequence[Ort]) -> GrundwasserEintrag:
        """Der Grundwasserspiegel durch diese Punkte."""
        netz = self.netz()
        return self._anlegen("grundwasser", GrundwasserEintrag,
                             {"knoten": [self._knoten(netz, p) for p in punkte]},
                             "Grundwasser")

    def absenkungsspiegel(self, punkte: Sequence[Ort]) -> AbsenkungEintrag:
        """Der Spiegel nach einer raschen Absenkung durch diese Punkte."""
        netz = self.netz()
        return self._anlegen("absenkung", AbsenkungEintrag,
                             {"knoten": [self._knoten(netz, p) for p in punkte]}, "Absenkung")

    def gleitkreis(self, mitte: Ort, r: float, ausschliessen: bool = False) -> GleitkreisEintrag:
        """
        Ein Gleitkreis um diesen Mittelpunkt mit dem Radius ``r`` in m -- mit
        ``ausschliessen`` keiner, der nachgewiesen wird, sondern eine Grenze
        der Suche.
        """
        netz = self.netz()
        return self._anlegen("gleitkreise", GleitkreisEintrag,
                             {"knoten": self._knoten(netz, mitte), "r": r,
                              "ausschliessen": ausschliessen}, "Gleitkreis")

    def gleitpolygon(self, punkte: Sequence[Ort]) -> GleitpolygonEintrag:
        """Ein Gleitpolygon durch diese Punkte, von einem Ende zum anderen."""
        netz = self.netz()
        return self._anlegen("polygone", GleitpolygonEintrag,
                             {"knoten": [self._knoten(netz, p) for p in punkte]}, "Gleitpolygon")

    def suchraster(self, ecken: Sequence[Ort], **felder: Any) -> SuchrasterEintrag:
        """
        Ein Suchraster im Viereck dieser Ecken, der Reihe nach -- zwei Orte
        ``(x, y)`` genügen für ein Rechteck aus zwei gegenüberliegenden
        Ecken. Die Felder als Stichwort: ``n_x``, ``n_y``, ``r_min`` und
        ``r_max`` in m, ``n_r``, ``t_min`` in m, ``suchen``, ``polygon``.
        """
        punkte = list(ecken)
        if len(punkte) == 2 and not any(isinstance(p, str) for p in punkte):
            (x0, y0), (x1, y1) = punkte
            punkte = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        netz = self.netz()
        return self._anlegen("raster", SuchrasterEintrag,
                             {"knoten": [self._knoten(netz, p) for p in punkte], **felder},
                             "Suchraster")

    def _strecke(self, liste: str, cls: type, von: Ort, bis: Ort, felder: dict, wo: str) -> Any:
        netz = self.netz()
        return self._anlegen(liste, cls, {"von": self._knoten(netz, von), "bis": self._knoten(netz, bis),
                                          **felder}, wo)

    def last(self, von: Ort, bis: Ort, **felder: Any) -> BoeschungslastEintrag:
        """
        Eine Last auf dem Gelände zwischen den x dieser Orte -- als
        Stichwort ``q`` in kPa und ``art``, ständig oder veränderlich.
        """
        return self._strecke("lasten", BoeschungslastEintrag, von, bis, felder, "Last")

    def wand(self, kopf: Ort, fuss: Ort, **felder: Any) -> BoeschungswandEintrag:
        """
        Eine Wand von ``kopf`` zu ``fuss`` -- als Stichwort ``widerstand``,
        gerechnet oder von Hand, ``M_Rd`` in kNm/m, ``V_Rd`` und ``R_d`` in kN/m.
        """
        return self._strecke("waende", BoeschungswandEintrag, kopf, fuss, felder, "Wand")

    def vorgespannter_anker(self, kopf: Ort, ende: Ort, **felder: Any) -> BoeschungsankerEintrag:
        """
        Ein Anker von ``kopf`` bis ``ende``, dem Ende seines
        Verankerungskörpers -- als Stichwort ``P_0`` und ``R_k`` in kN,
        ``gamma_A``, ``gamma_M``, ``abstand`` und ``l_v`` in m.
        """
        return self._strecke("anker", BoeschungsankerEintrag, kopf, ende, felder, "Anker")
