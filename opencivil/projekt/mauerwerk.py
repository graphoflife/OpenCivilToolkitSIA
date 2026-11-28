"""
opencivil/projekt/mauerwerk.py -- eine Mauerwerkswand, wie die Oberfläche sie beschreibt.

VERANTWORTUNG:
Der :class:`MauerwerkEintrag`: eine Wand in der Ansicht, gezeichnet aus
Knoten -- ihr Umriss, Türen und Fenster mit dem Sturz darüber, ihre Linien-
und Punktlasten --, ihre Querlasten, dazu ihr Mauerwerk, ihre Dicke, wie sie
gemauert ist und wie ihre Ränder gehalten sind, wie streng ihr Gebrauch
begrenzt ist, was die Regeln der Konstruktion brauchen -- Steine,
Überbindemasse und wie eine Decke auf ihr liegt --, welchen Feuerwiderstand
sie braucht, und ihre Lastfälle und Kombinationen wie in der Decke
(:mod:`opencivil.projekt.faelle`) -- eine Kombination gilt der
Tragsicherheit oder dem Gebrauch. Als speicherbare Datenklasse
wie das Fachwerkmodell (:mod:`opencivil.projekt.fachwerkmodell`), mit dem
Baukasten, der ohne Oberfläche zeichnet. Gerechnet wird in
:mod:`opencivil.mauerwerk`.

ALLES HÄNGT AN KNOTEN:
Der Umriss der Wand und jede Öffnung sind Umrisse aus Knoten. Liegen zwei
Ecken genau aufeinander, teilen sie einen Knoten
(:mod:`opencivil.projekt.netz`): wer ihn verschiebt, verschiebt beide.

KOORDINATEN UND EINHEITEN:
x nach rechts, y nach oben, in m -- wie in der Decke. Die Dicke der Wand,
die Masse eines Sturzes und die Ausmitten in mm, wie man sie auf dem Plan
liest; Lasten in kN/m und kN, nach unten positiv, eine Punktlast auch
waagrecht in der Ebene der Wand, nach rechts positiv. Eine Ausmitte ist
positiv zur Seite, von der aus man die Ansicht sieht, ebenso eine Querlast
von Hand, in kN/m². Umgerechnet wird beim Bauen.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, List, Sequence, Union

from opencivil.core.einheiten import KN, KN_PRO_M, KN_PRO_M2, M, MM
from opencivil.erdbeben.ersatzkraft import Baugrundklasse, Bauwerksklasse, Erdbebenzone
from opencivil.mauerwerk.modell import (
    Anforderung, Deckenauflager, Feuerwiderstand, Halterung, Kombinationsart, Mauerung,
    Querlastart, Raumabschluss, Seitenrand, Stossfugen, Sturzart, Verhaltensbeiwert, Verputz,
)
from opencivil.projekt.eintraege import BauteilEintrag, Beschreibung
from opencivil.projekt.faelle import (
    LastfallEintrag, LastkombinationEintrag, MitFaellen, kennung_von,
)
from opencivil.projekt.lesen import bereich, lesen, materialfeld
from opencivil.projekt.netz import Netz, neue_kennung

#: Ein Ort im Baukasten: die Kennung eines Knotens oder ``(x, y)`` in m.
Ort = Union[str, Sequence[float]]

#: Womit die Kennungen der Teile einer Wand beginnen -- die Lasten wie in der Decke.
VORSILBEN = {"waende": "W", "oeffnungen": "O", "linienlasten": "LL", "punktlasten": "PL",
             "querlasten": "QL"}

#: Der Beiwert der Nutzlast in der quasi-ständigen Kombination einer frischen Wand:
#: ψ_2 für Wohn- und Büroflächen, Kategorie A und B.
PSI_2 = 0.3
REFERENZ_PSI_2 = "SIA 260:2013, Anhang A, Tabelle 2"


@dataclass
class WandknotenEintrag(Beschreibung):
    """Ein Punkt der Wand, in m."""

    kennung: str = ""
    x: float = bereich(0.0, heisst="x", einheit=M)
    y: float = bereich(0.0, heisst="y", einheit=M)


@dataclass
class WandEintrag(Beschreibung):
    """Der Umriss der Wand in der Ansicht."""

    kennung: str = ""
    knoten: List[str] = field(default_factory=list)


@dataclass
class OeffnungEintrag(Beschreibung):
    """Eine Türe oder ein Fenster, mit dem Sturz darüber."""

    kennung: str = ""
    knoten: List[str] = field(default_factory=list)
    sturz: Sturzart = Sturzart.BETON
    h_St: float = bereich(200.0, heisst="Sturzhöhe h_St", einheit=MM, ueber=0.0)
    a: float = bereich(150.0, heisst="Auflagerlänge a", einheit=MM, ueber=0.0)
    """Wie weit der Sturz auf jeder Seite auf dem Mauerwerk liegt."""


@dataclass
class WandlinienlastEintrag(Beschreibung):
    """Eine waagrechte Linienlast von Knoten zu Knoten, in einem Lastfall: eine Decke darauf."""

    kennung: str = ""
    lastfall: str = ""
    von: str = ""
    bis: str = ""
    wert: float = bereich(10.0, heisst="q", einheit=KN_PRO_M)
    e: float = bereich(0.0, heisst="Ausmitte e", einheit=MM)


@dataclass
class WandpunktlastEintrag(Beschreibung):
    """
    Eine Einzellast an einem Knoten, in einem Lastfall -- ein Träger, der
    aufliegt, etwa, oder eine Decke, die die Wand waagrecht schiebt.
    """

    kennung: str = ""
    lastfall: str = ""
    knoten: str = ""
    wert: float = bereich(50.0, heisst="Q", einheit=KN)
    e: float = bereich(0.0, heisst="Ausmitte e", einheit=MM)
    H: float = bereich(0.0, heisst="H", einheit=KN)
    """Waagrecht in der Ebene der Wand, nach rechts positiv."""


@dataclass
class WandquerlastEintrag(Beschreibung):
    """
    Eine Last quer zur Wand, gleichmässig über ihre ganze Ansicht, in einem
    Lastfall: von Hand je m², etwa Wind, oder die Ersatzkraft des Erdbebens
    -- dann mit dem, was diese braucht.
    """

    kennung: str = ""
    lastfall: str = ""
    art: Querlastart = Querlastart.VON_HAND
    wert: float = bereich(1.0, heisst="Querlast p", einheit=KN_PRO_M2, zeichen="p")
    """Von Hand: positiv zur Seite, von der aus man die Ansicht sieht."""

    zone: Erdbebenzone = Erdbebenzone.Z1B
    baugrund: Baugrundklasse = Baugrundklasse.C
    bauwerksklasse: Bauwerksklasse = Bauwerksklasse.I
    q: Verhaltensbeiwert = Verhaltensbeiwert.Q_15
    """Mit welchem q das Gebäude im Erdbeben rechnet."""

    z_a: float = bereich(1.5, heisst="Höhe über dem Fundament z_a", einheit=M, ab=0.0,
                         bis_feld="h", zeichen="z_a")
    """Bis zur Mitte der Wand, wo die Ersatzkraft angreift."""

    h: float = bereich(3.0, heisst="Höhe des Gebäudes h", einheit=M, ueber=0.0, zeichen="h")


@dataclass
class WandkombinationEintrag(LastkombinationEintrag):
    """Eine Kombination der Wand: wie in der Decke, dazu wofür sie gilt."""

    art: Kombinationsart = Kombinationsart.TRAGSICHERHEIT


@dataclass
class MauerwerkEintrag(MitFaellen, BauteilEintrag):
    """
    Eine Wand aus Mauerwerk. Ohne Regeln, die das ganze Projekt aufhielten:
    was ihrer Zeichnung fehlt, steht in ihren Meldungen, und die anderen
    Bauteile rechnen weiter.
    """

    BEZEICHNUNG = "Mauerwerk"
    STAMM = "Wand"
    ERSTE_MATERIALIEN = {"material": "mauerwerk"}
    KOMBINATION = WandkombinationEintrag

    kennung: str
    name: str
    material: str = materialfeld("mauerwerk")
    t: float = bereich(150.0, heisst="Dicke t_w", einheit=MM, ueber=0.0)
    mauerung: Mauerung = Mauerung.EINSTEIN
    stossfugen: Stossfugen = Stossfugen.NICHT_VOLLFUGIG
    kopf: Halterung = Halterung.GELENKIG
    fuss: Halterung = Halterung.GELENKIG
    links: Seitenrand = Seitenrand.FREI
    rechts: Seitenrand = Seitenrand.FREI
    e_u: float = bereich(0.0, heisst="Ausmitte am Fuss e_u", einheit=MM)
    """Nur bei gelenkigem Fuss."""

    anforderung: Anforderung = Anforderung.NORMAL
    """Welche Spalte der Tabelle 8 den Gebrauch begrenzt."""

    h_0: float = bereich(200.0, heisst="Schichthöhe h_0", einheit=MM, ueber=0.0)
    """
    Wie hoch eine Lage ist, Stein und Lagerfuge: über sie summiert sich die
    Dehnung zur Rissbreite. 200 mm nach Vorgabe, nicht nachgeschlagen.
    """

    decke: Deckenauflager = Deckenauflager.INNEN
    a_D: float = bereich(120.0, heisst="Einbindetiefe a_D", einheit=MM, ueber=0.0)
    """Wie tief eine Decke, die teilweise aufliegt, von innen in die Aussenwand greift."""

    l_St: float = bereich(300.0, heisst="Steinlänge l_St", einheit=MM, ueber=0.0)
    ue: float = bereich(150.0, heisst="Überbindemass ü", einheit=MM, ab=0.0, bis_feld="l_St")
    ue_q: float = bereich(60.0, heisst="Überbindemass quer ü_q", einheit=MM, ab=0.0)
    """
    Nur im Verband. Steinlänge und Überbindemasse nach Vorgabe, nicht
    nachgeschlagen: ein Stein von 300 mm, halb versetzt.
    """

    feuerwiderstand: Feuerwiderstand = Feuerwiderstand.KEINER
    raumabschluss: Raumabschluss = Raumabschluss.NEIN
    verputz: Verputz = Verputz.OHNE

    knoten: List[WandknotenEintrag] = field(default_factory=list)
    waende: List[WandEintrag] = field(default_factory=list)
    oeffnungen: List[OeffnungEintrag] = field(default_factory=list)
    linienlasten: List[WandlinienlastEintrag] = field(default_factory=list)
    punktlasten: List[WandpunktlastEintrag] = field(default_factory=list)
    querlasten: List[WandquerlastEintrag] = field(default_factory=list)
    lastfaelle: List[LastfallEintrag] = field(default_factory=list)
    kombinationen: List[WandkombinationEintrag] = field(default_factory=list)
    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    def materialien(self) -> List[str]:
        return [self.material] if self.material else []

    def frische_faelle(self) -> WandkombinationEintrag:
        """
        Die Fälle einer frischen Wand: die eines frischen Bauteils
        (:meth:`~opencivil.projekt.faelle.MitFaellen.standardfaelle`) und
        dazu «GZG quasi-ständig» für den Gebrauch, mit Eigengewicht und
        Auflast je 1.0 und der Nutzlast mit ψ_2 (:data:`PSI_2`), nach
        SIA 260:2013, 4.4.4.4, Gl. (22). Zurück kommt diese.
        """
        self.standardfaelle()
        g, auflast, nutzlast = self.lastfaelle[:3]
        return self.kombination("GZG quasi-ständig", (g, 1.0), (auflast, 1.0), (nutzlast, PSI_2),
                                art=Kombinationsart.GEBRAUCH)

    def lagen(self) -> dict:
        """Kennung -> ``(x, y)`` jedes Knotens, in m."""
        return {k.kennung: (k.x, k.y) for k in self.knoten}

    # -- Zeichnen ohne Oberfläche -------------------------------------------

    def netz(self) -> Netz:
        return Netz(self, neu=lambda kennung, x, y: WandknotenEintrag(kennung, x, y),
                    achsen=("x", "y"))

    def _knoten(self, netz: Netz, ort: Ort) -> str:
        return ort if isinstance(ort, str) else netz.an(float(ort[0]), float(ort[1]))

    def _anlegen(self, liste: str, cls: type, felder: dict, wo: str) -> Any:
        eintrag = lesen(cls, felder, f"Mauerwerk '{self.name}': {wo}",
                        cls(kennung=neue_kennung(self, VORSILBEN[liste],
                                                 (e.kennung for e in getattr(self, liste)))))
        getattr(self, liste).append(eintrag)
        return eintrag

    def wand(self, ecken: Sequence[Ort]) -> WandEintrag:
        """Der Umriss der Wand mit diesen Ecken."""
        netz = self.netz()
        return self._anlegen("waende", WandEintrag,
                             {"knoten": [self._knoten(netz, e) for e in ecken]}, "Wand")

    def oeffnung(self, ecken: Sequence[Ort], **felder: Any) -> OeffnungEintrag:
        """Eine Öffnung mit diesen Ecken -- ``sturz``, ``h_St`` und ``a`` in mm als Stichwort."""
        netz = self.netz()
        return self._anlegen("oeffnungen", OeffnungEintrag,
                             {"knoten": [self._knoten(netz, e) for e in ecken], **felder},
                             "Öffnung")

    def linienlast(self, lastfall: Any, von: Ort, bis: Ort, **felder: Any) -> WandlinienlastEintrag:
        """
        Eine waagrechte Linienlast im Lastfall ``lastfall`` (Eintrag oder
        Kennung) -- ``wert`` in kN/m und ``e`` in mm als Stichwort.
        """
        netz = self.netz()
        return self._anlegen("linienlasten", WandlinienlastEintrag,
                             {"lastfall": kennung_von(lastfall), "von": self._knoten(netz, von),
                              "bis": self._knoten(netz, bis), **felder}, "Linienlast")

    def punktlast(self, lastfall: Any, ort: Ort, **felder: Any) -> WandpunktlastEintrag:
        """
        Eine Punktlast im Lastfall ``lastfall`` -- ``wert`` und ``H`` in kN,
        ``e`` in mm als Stichwort.
        """
        return self._anlegen("punktlasten", WandpunktlastEintrag,
                             {"lastfall": kennung_von(lastfall),
                              "knoten": self._knoten(self.netz(), ort), **felder}, "Punktlast")

    def querlast(self, lastfall: Any, **felder: Any) -> WandquerlastEintrag:
        """
        Eine Querlast im Lastfall ``lastfall`` -- ``art``, von Hand ``wert``
        in kN/m², aus dem Erdbeben ``zone``, ``baugrund``,
        ``bauwerksklasse``, ``q``, ``z_a`` und ``h`` in m als Stichwort.
        """
        return self._anlegen("querlasten", WandquerlastEintrag,
                             {"lastfall": kennung_von(lastfall), **felder}, "Querlast")

    # -- Die frische Anlage -------------------------------------------------------

    @classmethod
    def neu(cls, kennung: str, name: str) -> "MauerwerkEintrag":
        """
        Eine frische Wand, wie der Benutzer sie angelegt bekommt: ohne
        Zeichnung, mit ihren frischen Fällen (:meth:`frische_faelle`) -- das
        Eigengewicht kommt von selbst.
        """
        w = cls(kennung=kennung, name=name)
        w.frische_faelle()
        return w


def rechteck(x0: float, y0: float, x1: float, y1: float) -> List[Sequence[float]]:
    """Die vier Ecken eines Rechtecks, wie die Werkzeuge «Wand» und «Öffnung» sie setzen."""
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
