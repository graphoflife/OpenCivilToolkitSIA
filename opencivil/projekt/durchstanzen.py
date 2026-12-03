"""
opencivil/projekt/durchstanzen.py -- ein Durchstanznachweis, wie die Oberflaeche ihn beschreibt.

VERANTWORTUNG:
Der :class:`DurchstanzEintrag`: Decke oder Bodenplatte, Plattendicke,
Überdeckung, Grösstkorn, die Biegebewehrung über der Stütze, Form, Masse und
Lage der gestützten Fläche, die Spannweiten für die Plattenrotation, die
Einwirkung, die Aussparungen und die Bereiche mit eigener Dicke -- als
speicherbare Datenklasse. Gerechnet wird in :mod:`opencivil.durchstanzen`.

KNOTEN, AUSSPARUNGEN UND BEREICHE:
Wie im gezeichneten Querschnitt tragen Aussparungen und Plattenbereiche
keine eigenen Koordinaten, sie verweisen auf Knoten
(:class:`GrundrissknotenEintrag`). Im Grundriss, in mm, mit der Achse der
Stütze im Ursprung: x nach rechts, y nach oben. Der Plattenrand einer
Randstütze liegt unten, an der Ecke dazu links
(:mod:`opencivil.durchstanzen.flaeche`). Ein Plattenbereich hat dazu seine
Dicke und die Seite seiner Stufe (:mod:`opencivil.durchstanzen.bereiche`).

DIE VORGABEN:
Eine neue Stelle bringt keine Einwirkung mit, wie ein neuer Lastfall
(Benutzer, 2026-10-19). Platte, Bewehrung und Stütze sind gesetzt, damit
sich gleich etwas rechnen lässt: 280 mm Decke, ⌀16 @ 150 in beiden
Richtungen, Stütze 300 × 300 mm, Spannweiten 7 m -- nicht vom Benutzer.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Sequence

from opencivil.core.einheiten import KN, KN_PRO_M2, KNM_PRO_M, M, MM
from opencivil.durchstanzen.bereiche import Seite, d_bei
from opencivil.durchstanzen.flaeche import Lage, Stuetzenform
from opencivil.durchstanzen.stelle import (
    KeArt, Naeherungsstufe, Plattenart, mittlere_hoehe, statische_hoehen,
)
from opencivil.durchstanzen.systeme import Durchstanzsystem
from opencivil.projekt.eintraege import BauteilEintrag, Beschreibung
from opencivil.projekt.lesen import ProjektFehler, bereich
from opencivil.projekt.netz import Netz, neue_kennung
from opencivil.querschnitt.platte import UEBERDECKUNG, Richtung


#: Wie die Kennungen der Polygone im Grundriss beginnen -- die Oberflaeche
#: liest sie aus dem Katalog (:func:`opencivil.web.durchstanzdaten.wahlen`).
VORSILBEN = {"aussparungen": "A", "plattenbereiche": "B"}


@dataclass
class GrundrissknotenEintrag(Beschreibung):
    """Ein Knoten im Grundriss, in mm, die Achse der Stütze im Ursprung."""

    kennung: str = ""
    x: float = bereich(0.0, heisst="x", einheit=MM)
    y: float = bereich(0.0, heisst="y", einheit=MM)


@dataclass
class AussparungEintrag(Beschreibung):
    """Eine Aussparung in der Platte: ihre Ecken als Kennungen von Knoten, der Reihe nach."""

    kennung: str = ""
    knoten: List[str] = field(default_factory=list)


@dataclass
class PlattenbereichEintrag(Beschreibung):
    """
    Ein Bereich der Platte mit eigener Dicke: seine Ecken als Kennungen von
    Knoten, seine Dicke und auf welcher Seite der Platte seine Stufe liegt.
    """

    kennung: str = ""
    knoten: List[str] = field(default_factory=list)
    h: float = bereich(360.0, heisst="Dicke h", einheit=MM, ueber=0.0, fragt=True)
    seite: Seite = Seite.STUETZE


@dataclass
class DurchstanzEintrag(BauteilEintrag):
    """Eine Durchstanzstelle -- siehe Dateikopf."""

    BEZEICHNUNG = "Durchstanzen"
    STAMM = "Stütze"
    ERSTE_MATERIALIEN = {"beton": "beton", "stahl": "betonstahl"}

    kennung: str
    name: str

    plattenart: Plattenart = Plattenart.DECKE
    """Decke: Zugbewehrung oben; Bodenplatte: unten, gegen die Bodenpressung."""

    beton: str = ""
    """Kennung des Betons."""

    stahl: str = ""
    """Kennung des Betonstahls der Biegebewehrung."""

    h: float = bereich(280.0, heisst="Plattendicke h", einheit=MM, ueber=0.0, fragt=True)
    c: float = bereich(UEBERDECKUNG, heisst="Überdeckung c_nom", einheit=MM, ab=0.0)
    """Die Überdeckung auf der Zugseite: oben bei der Decke, unten bei der Bodenplatte."""

    c_v: float = bereich(30.0, heisst="Abstand der Verankerung c_v", einheit=MM, ab=0.0)
    """
    Der Abstand der Verankerung der Durchstanzbewehrung -- der Köpfe der Anker,
    der Biegung der Bügel -- von der Oberfläche der Druckseite (SIA 262:2025,
    Figur 26).
    """

    system: Durchstanzsystem = Durchstanzsystem.ANCOPLUS
    """
    Woraus die Durchstanzbewehrung besteht, wo es eine braucht: ancoPLUS,
    HALFEN HDB oder Bügel.
    """

    D_max: float = bereich(32.0, heisst="Grösstkorn D_max", einheit=MM, ueber=0.0)

    phi_x: float = bereich(16.0, heisst="Stabdurchmesser ⌀_x", einheit=MM, ueber=0.0)
    s_x: float = bereich(150.0, heisst="Stababstand s_x", einheit=MM, ueber=0.0)
    phi_y: float = bereich(16.0, heisst="Stabdurchmesser ⌀_y", einheit=MM, ueber=0.0)
    s_y: float = bereich(150.0, heisst="Stababstand s_y", einheit=MM, ueber=0.0)
    aussen: Richtung = Richtung.X
    """Welche Lage der Zugbewehrung aussen liegt, näher am Plattenrand."""

    form: Stuetzenform = Stuetzenform.RECHTECK
    lage: Lage = Lage.INNEN
    b_x: float = bereich(300.0, heisst="Stütze b_x", einheit=MM, ueber=0.0)
    b_y: float = bereich(300.0, heisst="Stütze b_y", einheit=MM, ueber=0.0)
    D: float = bereich(300.0, heisst="Durchmesser D", einheit=MM, ueber=0.0)
    t: float = bereich(250.0, heisst="Wanddicke t", einheit=MM, ueber=0.0)
    a_x: float = bereich(0.0, heisst="Randabstand a_x", einheit=MM, ab=0.0)
    """Von der Stütze zum linken Plattenrand -- nur an der Ecke."""

    a_y: float = bereich(0.0, heisst="Randabstand a_y", einheit=MM, ab=0.0)
    """Von der Stütze zum unteren Plattenrand -- am Rand und an der Ecke."""

    stufe: Naeherungsstufe = Naeherungsstufe.ZWEI
    l_x: float = bereich(7.0, heisst="Spannweite l_x", einheit=M, ueber=0.0)
    l_y: float = bereich(7.0, heisst="Spannweite l_y", einheit=M, ueber=0.0)
    """Die grössere der angrenzenden Spannweiten je Richtung (4.3.6.4.4)."""

    r_sx: float = bereich(1.5, heisst="r_sx", einheit=M, ueber=0.0)
    r_sy: float = bereich(1.5, heisst="r_sy", einheit=M, ueber=0.0)
    m_sdx: float = bereich(0.0, heisst="m_sd,x", einheit=KNM_PRO_M, ab=0.0)
    m_sdy: float = bereich(0.0, heisst="m_sd,y", einheit=KNM_PRO_M, ab=0.0)
    """r_s und m_sd von Hand -- nur in Näherungsstufe 3."""

    V_d: float = bereich(0.0, heisst="Auflagerkraft V_d", einheit=KN, ab=0.0)
    q_d: float = bereich(0.0, heisst="Flächenlast q_d", einheit=KN_PRO_M2, ab=0.0)
    """Was innerhalb des Nachweisschnitts abgezogen wird: Eigengewicht und Nutzlast, bei der
    Bodenplatte die Bodenpressung -- je als Bemessungswert."""

    ke: KeArt = KeArt.NAEHERUNG
    e_x: float = bereich(0.0, heisst="Exzentrizität e_x", einheit=MM)
    e_y: float = bereich(0.0, heisst="Exzentrizität e_y", einheit=MM)
    """Wie weit die Auflagerkraft neben der Stützenachse angreift."""

    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    knoten: List[GrundrissknotenEintrag] = field(default_factory=list)
    aussparungen: List[AussparungEintrag] = field(default_factory=list)
    plattenbereiche: List[PlattenbereichEintrag] = field(default_factory=list)

    @classmethod
    def neu(cls, kennung: str, name: str) -> "DurchstanzEintrag":
        """Eine frische Stelle, wie die Oberflaeche sie anlegt -- die Materialien setzt sie."""
        return cls(kennung=kennung, name=name)

    def materialien(self) -> List[str]:
        """Die Materialien, auf die die Stelle zeigt: Beton und Betonstahl."""
        return [k for k in (self.beton, self.stahl) if k]

    def regeln(self, wo: str) -> None:
        """
        Die Platte und jeder Bereich sind dicker, als Überdeckung und Stäbe
        im Mittel brauchen: sonst läge d dort nicht über null, und heraus käme
        ein negativer Widerstand oder um die Stütze «erfüllt, ∞» (Benutzer,
        2026-12-03). Ein Bereich hat das d der Platte, verschoben um den
        Unterschied der Dicke (:func:`~opencivil.durchstanzen.bereiche.d_bei`):
        er braucht also so viel wie sie. Das ist falsch, nicht unfertig -- es
        steht rot. Die Felder der Dicke fragen danach schon, bevor sie eine
        Zahl nehmen (``fragt``, Benutzer, 2026-12-03); ändert man danach c
        oder einen Durchmesser, sagt es die Meldung.
        """
        d = mittlere_hoehe(statische_hoehen(
            self.h, self.c, {Richtung.X: self.phi_x, Richtung.Y: self.phi_y}, self.aussen))
        tiefe = self.h - d
        for name, h, er in (("die Platte", self.h, "Sie"),
                            *((f"Bereich {b.kennung}", b.h, "Er") for b in self.plattenbereiche)):
            d_h = d_bei(h, self.h, d)
            if d_h <= 0.0:
                raise ProjektFehler(
                    f"{name} ist mit h = {h:g} mm zu dünn – Überdeckung und Stäbe brauchen im "
                    f"Mittel {_mm(tiefe)} mm, d wäre {_mm(d_h)} mm. {er} muss dicker sein als "
                    f"{_mm(tiefe)} mm.", wo=wo, falsch=True)

    def netz(self) -> Netz:
        """Die Knoten, mit dem Zusammenführen gleicher Koordinaten -- wie im Zeichenfenster."""
        return Netz(self, lambda k, x, y: GrundrissknotenEintrag(kennung=k, x=x, y=y),
                    achsen=("x", "y"))

    def aussparung(self, punkte: Sequence[Sequence[float]]) -> AussparungEintrag:
        """Eine Aussparung aus ihren Ecken ``[x, y]`` in mm."""
        netz = self.netz()
        eintrag = AussparungEintrag(
            kennung=neue_kennung(self, VORSILBEN["aussparungen"],
                                 [a.kennung for a in self.aussparungen]),
            knoten=[netz.an(x, y) for x, y in punkte])
        self.aussparungen.append(eintrag)
        return eintrag

    def plattenbereich(self, punkte: Sequence[Sequence[float]], h: float,
                       seite: Seite = Seite.STUETZE) -> PlattenbereichEintrag:
        """Ein Plattenbereich aus seinen Ecken ``[x, y]`` und seiner Dicke, in mm."""
        netz = self.netz()
        eintrag = PlattenbereichEintrag(
            kennung=neue_kennung(self, VORSILBEN["plattenbereiche"],
                                 [b.kennung for b in self.plattenbereiche]),
            knoten=[netz.an(x, y) for x, y in punkte], h=h, seite=seite)
        self.plattenbereiche.append(eintrag)
        return eintrag


def _mm(laenge: float) -> str:
    """Eine Länge in mm auf eine Stelle, negativ mit «−»."""
    return f"{round(laenge, 1) + 0.0:g}".replace("-", "−")
