"""
opencivil/projekt/verbindung_beton.py -- eine Fuge zwischen zwei Betonen, wie die Oberfläche sie beschreibt.

VERANTWORTUNG:
Die Masse einer Betonierfuge und eines Bewehrungsanschlusses als speicherbare
Datenklassen (:class:`~opencivil.projekt.artteil.Artteil`): was beide haben
(:class:`Fugenteil`), und je was nur einer hat. Die Vorgaben nennt
:mod:`opencivil.projekt.verbindung`.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Dict, Tuple

from opencivil.core.einheiten import MM
from opencivil.core.sprache import T
from opencivil.projekt.artteil import Artteil
from opencivil.projekt.eintraege import Beschreibung
from opencivil.projekt.felder import bereich
from opencivil.verbindungen.arten import betonierfuge as unter_schub, bewehrungsanschluss as mit_moment
from opencivil.verbindungen.fuge import Fugenflaeche, Stabende, Stablage

if TYPE_CHECKING:
    from opencivil.projekt.verbindung import VerbindungEintrag


@dataclass
class Fugenteil(Artteil):
    """Ein Streifen einer Fuge mit Stäben ⌀12 alle 150 mm an beiden Seiten."""

    b: float = bereich(1000.0, heisst=T("Streifen b"), einheit=MM, ueber=0.0)
    d: float = bereich(250.0, heisst=T("Dicke d"), einheit=MM, ueber=0.0)
    flaeche: Fugenflaeche = Fugenflaeche.GLATT
    lage: Stablage = Stablage.BEIDSEITS
    D: float = bereich(12.0, heisst=T("Durchmesser ⌀"), einheit=MM, ab=6.0, bis=40.0)
    s: float = bereich(150.0, heisst=T("Teilung s"), einheit=MM, ueber=0.0)
    c: float = bereich(35.0, heisst=T("Überdeckung c"), einheit=MM, ueber=0.0)
    """Nur bei Stäben an beiden Seiten gebraucht."""

    l_u: float = bereich(450.0, heisst=T("Länge l_u"), einheit=MM, ueber=0.0)
    l_o: float = bereich(450.0, heisst=T("Länge l_o"), einheit=MM, ueber=0.0)
    ende: Stabende = Stabende.GERADE

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return (self,)

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {"flaeche": self.flaeche, "bewehrt": True, "lage": self.lage, "ende": self.ende}


@dataclass
class BetonierfugeEintrag(Fugenteil):
    """Eine Fuge unter Schub -- auch ohne Stäbe."""

    VORGABEN = unter_schub.VORGABEN

    bewehrt: bool = True

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {**super().wahlen(eintrag), "bewehrt": self.bewehrt}


@dataclass
class BewehrungsanschlussEintrag(Fugenteil):
    """Eine Wand auf ihrem Fundament: unten mit Haken, oben gestossen."""

    VORGABEN = mit_moment.VORGABEN

    l_u: float = bereich(300.0, heisst=T("Länge l_u"), einheit=MM, ueber=0.0)
    l_o: float = bereich(650.0, heisst=T("Länge l_o"), einheit=MM, ueber=0.0)
    ende: Stabende = Stabende.HAKEN
    H: float = bereich(500.0, heisst=T("Höhe H"), einheit=MM, ueber=0.0)
    plastisch: bool = True
    """Ob der Stahl an der Fuge fliessen könnte: dann hält der Stoss 1.2 · f_yd."""

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {**super().wahlen(eintrag), "plastisch": self.plastisch}
