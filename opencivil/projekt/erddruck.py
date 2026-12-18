"""
opencivil/projekt/erddruck.py -- der Erddruck auf eine Wand, wie die Oberfläche ihn beschreibt.

VERANTWORTUNG:
Der :class:`ErddruckEintrag`: die Wand mit Höhe und Neigung, das Gelände
dahinter mit seiner Neigung und der Auflast, ständig und veränderlich, die
Schichten von oben nach unten (:class:`ErddruckschichtEintrag`, je mit
Dicke, Boden und Verhalten), das Grundwasser -- eine Flüssigkeit des
Projekts und die Tiefe ihres Spiegels --, die Art des Erddrucks mit μ, die
Wandreibung, die Zugzone und die Beiwerte der Bemessung. Als speicherbare
Datenklasse. Gerechnet wird in :mod:`opencivil.erddruck`.

DIE VORGABEN:
Die Zahlen der Beiwerte und μ kommen aus dem Kern
(:mod:`opencivil.erddruck.wand`): γ_G,Q = 1.35 und γ_W = 1.20 nach SIA
260:2013, Tabelle 1, Typ 2, γ_M = 1.4 nach SIA 267:2013, Gl. (13), (14),
μ = 0.5 nach Vorgabe, nicht nachgeschlagen. Eine neue Wand ist 3 m hoch,
lotrecht, hinter ihr waagrechtes Gelände ohne Auflast und ohne Grundwasser
und eine Schicht von 3 m im ersten Boden des Projekts -- gesetzt, damit
sich gleich etwas rechnen lässt, aus keiner Quelle; ein Spiegel liegt
zuerst 1.5 m tief. Gerechnet wird zuerst der aktive Erddruck an einer
rauen Wand, die Zugzone mit mindestens 5 kN/m².
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any, Iterator, List

from opencivil.core.einheiten import GRAD, KN_PRO_M2, M
from opencivil.core.sprache import T
from opencivil.erddruck.wand import (
    GAMMA_ERDDRUCK, GAMMA_WASSER, MU, Erddruckart, Wandreibung, Zugzone,
)
from opencivil.erddruck.werk import JE_SCHICHT, VORGABEN, Grundwasser
from opencivil.geotechnik import erddruck as regeln
from opencivil.projekt.boden import Bodenwahl, MitSchichten
from opencivil.projekt.eintraege import BauteilEintrag
from opencivil.projekt.felder import bereich
from opencivil.projekt.lesen import lesen
from opencivil.projekt.materialfelder import materialfeld, wenn
from opencivil.projekt.meldung import ProjektFehler
from opencivil.projekt.namen import erster_name


@dataclass
class ErddruckschichtEintrag(Bodenwahl):
    """
    Eine Schicht hinter der Wand, vom Kopf an nach unten: ihre Dicke, ihr
    Boden und womit er trägt -- geerbt von
    :class:`~opencivil.projekt.boden.Bodenwahl`, wie beim Pfahl.
    """

    IM_ORT = T("Schicht")
    VORGABEN = JE_SCHICHT

    name: str
    d: float = bereich(3.0, heisst=T("Dicke d"), einheit=M, ueber=0.0)
    """Dicke der Schicht in m."""


@dataclass
class ErddruckEintrag(MitSchichten, BauteilEintrag):
    """Eine Wand mit dem Boden dahinter -- siehe Dateikopf."""

    BEZEICHNUNG = T("Erddruck")
    STAMM = T("Wand")
    VORGABEN = VORGABEN
    SCHICHT = ErddruckschichtEintrag

    kennung: str
    name: str

    H: float = bereich(3.0, heisst=T("Höhe der Wand H"), einheit=M, ueber=0.0)
    """Lotrecht vom Kopf bis zum Fuss, in m."""

    alpha: float = bereich(0.0, heisst=T("Neigung der Wand α"), einheit=GRAD, ueber=-90.0,
                           unter=90.0)
    """Gegen die Lotrechte, in Grad -- positiv, wo der Kopf über den Boden hängt."""

    beta: float = bereich(0.0, heisst=T("Neigung des Geländes β"), einheit=GRAD, ueber=-90.0,
                          unter=90.0)
    """In Grad -- positiv, wo das Gelände von der Wand weg steigt."""

    q_G: float = bereich(0.0, heisst=T("Ständige Auflast q_G"), einheit=KN_PRO_M2, ab=0.0)
    q_Q: float = bereich(0.0, heisst=T("Veränderliche Auflast q_Q"), einheit=KN_PRO_M2, ab=0.0)

    grundwasser: Grundwasser = Grundwasser.OHNE
    t_w: float = bereich(1.5, heisst=T("Tiefe des Grundwassers t_w"), einheit=M, ab=0.0)
    """Ab dem Kopf der Wand, in m -- nur mit Grundwasser gebraucht."""

    wasser: str = materialfeld("fluessigkeit", wirkt=wenn("grundwasser", Grundwasser.MIT))
    """Die Kennung des Grundwassers, einer Flüssigkeit -- nur mit Grundwasser."""

    art: Erddruckart = Erddruckart.AKTIV
    mu: float = bereich(MU, heisst=T("Anteil des Ruhedrucks μ"), ab=0.0, bis=1.0)
    """Nur erhöht aktiv: e = e_a + μ · (e_0 − e_a)."""

    wandreibung: Wandreibung = Wandreibung.RAU
    zugzone: Zugzone = Zugzone.MINDESTDRUCK

    gamma_GQ: float = bereich(GAMMA_ERDDRUCK, heisst=T("Lastbeiwert γ_G,Q"), ueber=0.0)
    gamma_W: float = bereich(GAMMA_WASSER, heisst=T("Lastbeiwert γ_W"), ueber=0.0)
    gamma_M: float = bereich(regeln.GAMMA_M, heisst=T("Widerstandsbeiwert γ_M"), ueber=0.0)

    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    schichten: List[ErddruckschichtEintrag] = field(default_factory=list)
    """Vom Kopf der Wand an nach unten; die unterste reicht mindestens bis zu ihrem Fuss."""

    @classmethod
    def neu(cls, kennung: str = "", name: str = "", *, sprache: str = "de") -> "ErddruckEintrag":
        """Eine frische Wand, wie die Oberfläche sie anlegt: mit einer Schicht, so tief wie sie."""
        return cls(kennung=kennung, name=name,
                   schichten=[ErddruckschichtEintrag(name=erster_name(T("Schicht"), sprache))])

    def schicht(self, name: str, **felder: Any) -> ErddruckschichtEintrag:
        """
        Eine Schicht unten anfügen -- den Boden als Kennung eines Materials,
        ``boden="bo1"``, die Dicke in m, ``verhalten`` als Wort, wie in der
        Datei: ``verhalten="undrainiert"``.
        """
        eintrag = lesen(ErddruckschichtEintrag, {"name": name, **felder},
                        T("Schicht '{name}'", name=name))
        self.schichten.append(eintrag)
        return eintrag

    def regeln(self, wo: str) -> Iterator[ProjektFehler]:
        """
        Was Wand und Gelände zusammen unmöglich machen: schliessen sie keinen
        Keil ein, gibt es keinen Erddruck. Die Regel steht im Kern
        (:func:`~opencivil.geotechnik.erddruck.grenze_wand`); hier weist sie
        schon das Feld ab.
        """
        grund = regeln.grenze_wand(math.radians(self.alpha), math.radians(self.beta))
        if grund is not None:
            yield ProjektFehler(grund, wo=wo, falsch=True)
