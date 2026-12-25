"""
opencivil/projekt/verbindung_holz_beton.py -- ein Holz auf Beton, wie die Oberfläche es beschreibt.

VERANTWORTUNG:
Die Masse einer Holzstütze und einer Schwelle auf Beton als speicherbare
Datenklassen (:class:`~opencivil.projekt.artteil.Artteil`): was beide haben
(:class:`Holzfussteil`), und je was nur eine hat. Die Vorgaben nennt
:mod:`opencivil.projekt.verbindung`.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Dict, Tuple

from opencivil.core.einheiten import EINHEITSLOS, KN, MM, N_PRO_MM2
from opencivil.core.sprache import T
from opencivil.material.holz import Feuchteklasse
from opencivil.projekt.artteil import Artteil
from opencivil.projekt.eintraege import Beschreibung
from opencivil.projekt.felder import bereich
from opencivil.verbindungen.arten import holzstuetze as auf_platte, schwellebeton as auf_moertel
from opencivil.verbindungen.holzfuss import Halt

if TYPE_CHECKING:
    from opencivil.projekt.verbindung import VerbindungEintrag


@dataclass
class Holzfussteil(Artteil):
    """Was jedes Holz auf Beton hat: das Mörtelbett, und was es hält."""

    b: float = bereich(140.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    h: float = bereich(140.0, heisst=T("Höhe h"), einheit=MM, ueber=0.0)
    t_m: float = bereich(20.0, heisst=T("Mörtelfuge t_m"), einheit=MM, ueber=0.0)
    f_ckm: float = bereich(50.0, heisst=T("Mörtelfestigkeit f_ck,m"), einheit=N_PRO_MM2, ab=20.0)
    halt: Halt = Halt.REIBUNG
    mu: float = bereich(0.20, heisst=T("Reibbeiwert μ"), einheit=EINHEITSLOS, ab=0.0, bis=1.0)
    """Nur gebraucht, wo die Reibung hält -- die nächsten drei nur mit einem Produkt."""

    V_R: float = bereich(10.0, heisst=T("Widerstand V_R"), einheit=KN, ueber=0.0)
    Z_R: float = bereich(10.0, heisst=T("Widerstand Z_R"), einheit=KN, ab=0.0)
    datenblatt: str = ""
    """Woher die Widerstände kommen, etwa Produkt und Datenblatt."""

    feuchteklasse: Feuchteklasse = Feuchteklasse.EINS

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return (self,)

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {"halt": self.halt, "datenblatt": self.datenblatt, "feuchteklasse": self.feuchteklasse}


@dataclass
class HolzstuetzeEintrag(Holzfussteil):
    """Eine Stütze aus Holz auf einer Stahlplatte auf Beton."""

    VORGABEN = auf_platte.VORGABEN

    h: float = bereich(140.0, heisst=T("Tiefe h"), einheit=MM, ueber=0.0)
    b_p: float = bereich(180.0, heisst=T("Breite b_p"), einheit=MM, ueber=0.0)
    h_p: float = bereich(180.0, heisst=T("Länge h_p"), einheit=MM, ueber=0.0)
    t: float = bereich(15.0, heisst=T("Dicke t"), einheit=MM, ueber=0.0, bis=100.0)
    B: float = bereich(500.0, heisst=T("Breite B"), einheit=MM, ueber=0.0)
    L: float = bereich(500.0, heisst=T("Länge L"), einheit=MM, ueber=0.0)
    H: float = bereich(500.0, heisst=T("Höhe H"), einheit=MM, ueber=0.0)


@dataclass
class SchwelleBetonEintrag(Holzfussteil):
    """Ein Streifen einer Schwelle auf Beton."""

    VORGABEN = auf_moertel.VORGABEN

    h: float = bereich(100.0, heisst=T("Höhe h"), einheit=MM, ueber=0.0)
    l: float = bereich(1000.0, heisst=T("Streifen l"), einheit=MM, ueber=0.0)
    s_A: float = bereich(600.0, heisst=T("Abstand s_A"), einheit=MM, ueber=0.0)
    """Von Anker zu Anker -- nur mit einem Produkt gebraucht."""
