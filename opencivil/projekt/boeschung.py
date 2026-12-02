"""
opencivil/projekt/boeschung.py -- eine Böschung, wie die Oberfläche sie beschreibt.

VERANTWORTUNG:
Der :class:`BoeschungEintrag`: eine Böschung im Schnitt, gezeichnet aus
Knoten -- ihre Schichten, je die Linie ihrer Oberkante mit den Werten ihres
Bodens, ihr Grundwasserspiegel, die Gleitkreise von Hand, je ein
Mittelpunkt mit seinem Radius, die Gleitpolygone von Hand, je ein
Polygonzug, und die Suchraster, je ein Viereck mit der Zahl seiner
Mittelpunkte und einem Bereich von Radien --, dazu das Verfahren der
Kreise, die Zahlen des Nachweises und das Wasser. Als speicherbare Datenklasse wie die Wand aus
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
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, List, Sequence, Union

from opencivil.boeschung.verfahren import KREISVERFAHREN, Lamellenverfahren
from opencivil.core.einheiten import GRAD, KN_PRO_M3, KPA, M
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt.eintraege import BauteilEintrag, Beschreibung
from opencivil.projekt.lesen import bereich, einer_von, lesen, materialfeld
from opencivil.projekt.netz import Netz, neue_kennung

#: Ein Ort im Baukasten: die Kennung eines Knotens oder ``(x, y)`` in m.
Ort = Union[str, Sequence[float]]

#: Womit die Kennungen der Teile einer Böschung beginnen.
VORSILBEN = {"schichten": "S", "grundwasser": "W", "gleitkreise": "G", "polygone": "P",
             "raster": "R"}

#: Wie viele Mittelpunkte je Richtung und Radien ein Suchraster höchstens hat -- siehe Dateikopf.
HOECHSTENS = 30


@dataclass
class BoeschungsknotenEintrag(Beschreibung):
    """Ein Punkt des Schnitts, in m."""

    kennung: str = ""
    x: float = bereich(0.0, heisst="x", einheit=M)
    y: float = bereich(0.0, heisst="y", einheit=M)


@dataclass
class BoeschungsschichtEintrag(Beschreibung):
    """Eine Schicht: die Linie ihrer Oberkante, von Rand zu Rand, und die Werte ihres Bodens."""

    kennung: str = ""
    knoten: List[str] = field(default_factory=list)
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
class GrundwasserEintrag(Beschreibung):
    """Der Grundwasserspiegel: eine Linie von Rand zu Rand."""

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
    knoten: List[BoeschungsknotenEintrag] = field(default_factory=list)
    schichten: List[BoeschungsschichtEintrag] = field(default_factory=list)
    grundwasser: List[GrundwasserEintrag] = field(default_factory=list)
    gleitkreise: List[GleitkreisEintrag] = field(default_factory=list)
    polygone: List[GleitpolygonEintrag] = field(default_factory=list)
    raster: List[SuchrasterEintrag] = field(default_factory=list)
    verfahren: Lamellenverfahren = einer_von(KREISVERFAHREN, Lamellenverfahren.BISHOP)
    """Wie ein Gleitkreis gerechnet wird -- ein Gleitpolygon nach Janbu."""
    gamma_phi: float = bereich(1.2, heisst="Partialfaktor γ_φ", ueber=0.0)
    gamma_c: float = bereich(1.5, heisst="Partialfaktor γ_c", ueber=0.0)
    gamma_cu: float = bereich(1.5, heisst="Partialfaktor γ_cu", ueber=0.0)
    gamma_R: float = bereich(1.0, heisst="Widerstandsbeiwert γ_R", ab=1.0)
    """Nie unter 1.0: Gl. (20) nennt 1.0 bis 1.2."""

    wasser: str = materialfeld("fluessigkeit")
    """Die Kennung des Grundwassers, einer Flüssigkeit -- nur mit Grundwasserspiegel gebraucht."""

    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    def lagen(self) -> dict:
        """Kennung -> ``(x, y)`` jedes Knotens, in m."""
        return {k.kennung: (k.x, k.y) for k in self.knoten}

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
