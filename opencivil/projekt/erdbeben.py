"""
opencivil/projekt/erdbeben.py -- ein Gebaeude im Erdbeben, wie die Oberflaeche es beschreibt.

VERANTWORTUNG:
Der Standort im Erdbeben, wie er gespeichert ist (:class:`Standortwerte`):
Zone, Baugrund und Bauwerksklasse, an einer Stelle fuer das Gebaeude, die
Boeschung und die Querlast einer Wand. Der :class:`ErdbebenEintrag`: sein
Standort, die
Verhaltensbeiwerte je Richtung, woher die Grundschwingzeit kommt, ob Grund-
und Aufriss regelmaessig sind -- dazu die Geschosse
(:class:`GeschossEintrag`, von unten), jedes mit seinem Kern: einer
Querschnittsanalyse des Projekts mit allen Waenden in x und in y (Benutzer,
2026-11-27). Gerechnet wird in :mod:`opencivil.erdbeben.ersatzkraft`.

Die Vorgaben der Felder sind gesetzt, damit sich gleich etwas rechnen
laesst, und stehen in keiner Quelle: Zone Z1b, Baugrundklasse C,
Bauwerksklasse I, q = 1.5 -- der kleinste Wert fuer Stahlbeton ohne
Duktilitaet (SIA 262:2025, Tabelle 14) --, Grund- und Aufriss regelmaessig,
ein Geschoss von 3 m ohne Last und ohne Kern. Ohne Last rechnet ein neues
Gebaeude nichts, wie ein neuer Lastfall. psi_2 = 0.3 gilt fuer Wohn- und
Bueroflaechen (SIA 260:2013, Anhang A, Tabelle 2), eta_EI = 0.5 ist nach
Vorgabe, nicht nachgeschlagen.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List

from opencivil.core.einheiten import KN, M, S
from opencivil.core.sprache import T
from opencivil.erdbeben.ersatzkraft import JE_GESCHOSS, VORGABEN, Schwingzeit
from opencivil.erdbeben.standort import Baugrundklasse, Bauwerksklasse, Erdbebenzone, Standort
from opencivil.projekt.eintraege import BauteilEintrag, Beschreibung
from opencivil.projekt.felder import bereich
from opencivil.projekt.namen import erster_name


@dataclass(kw_only=True)
class Standortwerte(Beschreibung):
    """
    Zone, Baugrund und Bauwerksklasse im Erdbeben, flach im Eintrag, wie sie
    gespeichert sind -- geerbt vom Gebaeude, von der Boeschung und von der
    Querlast einer Wand. Bis 2026-12-11 stand jedes der drei Felder dreimal da.
    Nur mit Namen anzugeben: sonst kaemen sie den Feldern der Erben in die Quere.
    """

    zone: Erdbebenzone = Erdbebenzone.Z1B
    baugrund: Baugrundklasse = Baugrundklasse.C
    bauwerksklasse: Bauwerksklasse = Bauwerksklasse.I

    @property
    def standort(self) -> Standort:
        """
        Der Standort, wie die Rechnung ihn nimmt
        (:class:`~opencivil.erdbeben.standort.Standort`).
        """
        return Standort(self.zone, self.baugrund, self.bauwerksklasse)


@dataclass
class GeschossEintrag(Beschreibung):
    """Ein Geschoss ueber der Einspannung, von unten gezaehlt: Hoehe, Lasten und sein Kern."""

    IM_ORT = T("Geschoss")
    VORGABEN = JE_GESCHOSS

    name: str
    h: float = bereich(3.0, heisst=T("Höhe h"), einheit=M, ueber=0.0)
    """Hoehe des Geschosses in m, von Decke zu Decke -- das unterste ab der Einspannung."""

    G_k: float = bereich(0.0, heisst=T("Ständige Last G_k"), einheit=KN, ab=0.0)
    """Die staendige Last, die mit der Decke des Geschosses schwingt, in kN."""

    Q_k: float = bereich(0.0, heisst=T("Nutzlast Q_k"), einheit=KN, ab=0.0)
    """Die Nutzlast des Geschosses in kN."""

    psi_2: float = bereich(0.3, heisst="ψ₂", ab=0.0, bis=1.0)
    """Der Beiwert fuer den quasi-staendigen Anteil der Nutzlast."""

    kern: str = ""
    """
    Die Kennung der Querschnittsanalyse seines Kerns -- leer, solange keine
    gewaehlt ist. Sie zeigt alle Waende in x und in y, wie im Grundriss: y der
    Analyse liegt in x des Gebaeudes.
    """

    eta_EI: float = bereich(0.5, heisst="η_EI", ueber=0.0, bis=1.0)
    """Der Anteil der ungerissenen Biegesteifigkeit seines Kerns, der gilt."""


@dataclass
class ErdbebenEintrag(Standortwerte, BauteilEintrag):
    """Ein Gebaeude im Erdbeben, nach dem Ersatzkraftverfahren (SIA 261:2020, 16.5.2)."""

    BEZEICHNUNG = T("Erdbeben")
    STAMM = T("Gebäude")
    VORGABEN = VORGABEN

    kennung: str
    name: str

    q_x: float = bereich(1.5, heisst=T("Verhaltensbeiwert q_x"), ab=1.0)
    q_y: float = bereich(1.5, heisst=T("Verhaltensbeiwert q_y"), ab=1.0)

    schwingzeit: Schwingzeit = Schwingzeit.KERN
    """Aus dem Kern (40) oder von Hand."""

    T1_x: float = bereich(0.5, heisst=T("Grundschwingzeit T₁ in x"), einheit=S, ueber=0.0)
    T1_y: float = bereich(0.5, heisst=T("Grundschwingzeit T₁ in y"), einheit=S, ueber=0.0)
    """Nur von Hand: die Grundschwingzeiten in s."""

    grundriss_regelmaessig: bool = True
    """Ob der Grundriss die Kriterien von 16.5.1.3 erfuellt -- das sagt der Benutzer."""

    aufriss_regelmaessig: bool = True
    """Ob der Aufriss die Kriterien von 16.5.1.4 erfuellt; das Gewicht prueft der Kern dazu."""

    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    geschosse: List[GeschossEintrag] = field(default_factory=list)
    """Von unten nach oben, ab der Einspannung."""

    @classmethod
    def neu(cls, kennung: str = "", name: str = "", *, sprache: str = "de") -> "ErdbebenEintrag":
        """Ein frisches Gebaeude, wie die Oberflaeche es anlegt: ein Geschoss ohne Kern."""
        return cls(kennung=kennung, name=name,
                   geschosse=[GeschossEintrag(name=erster_name(T("Geschoss"), sprache))])

    def bezuege(self) -> List[str]:
        """Die Querschnittsanalysen, die ein Geschoss als Kern nimmt."""
        return sorted({g.kern for g in self.geschosse if g.kern})

    def geschoss(self, name: str, *, h: float, G_k: float, Q_k: float = 0.0,
                 psi_2: float = 0.3, kern: str = "", eta_EI: float = 0.5) -> GeschossEintrag:
        """
        Ein Geschoss oben anfuegen -- h in m, Lasten in kN, ``kern`` die
        Kennung einer Querschnittsanalyse.
        """
        eintrag = GeschossEintrag(name=name, h=h, G_k=G_k, Q_k=Q_k, psi_2=psi_2, kern=kern,
                                  eta_EI=eta_EI)
        self.geschosse.append(eintrag)
        return eintrag
