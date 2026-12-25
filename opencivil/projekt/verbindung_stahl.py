"""
opencivil/projekt/verbindung_stahl.py -- biegesteife Stahlverbindungen, wie die Oberfläche sie beschreibt.

VERANTWORTUNG:
Die Masse des geschweissten Rahmenknotens als speicherbare Datenklasse
(:class:`~opencivil.projekt.artteil.Artteil`). Träger, Stütze und ihre Stähle
stehen am Eintrag (:mod:`opencivil.projekt.verbindung`).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Dict, Iterator, Tuple

from opencivil.core.einheiten import EINHEITSLOS, MM, N_PRO_MM2
from opencivil.core.sprache import T
from opencivil.projekt.artteil import Artteil, nur_i_profile
from opencivil.projekt.eintraege import Beschreibung
from opencivil.projekt.felder import bereich
from opencivil.projekt.meldung import ProjektFehler
from opencivil.stahlprofile.tabelle import profil
from opencivil.verbindungen.arten import rahmenknoten as am_knoten

if TYPE_CHECKING:
    from opencivil.projekt.verbindung import VerbindungEintrag


@dataclass
class RahmenknotenEintrag(Artteil):
    """Ein Träger, an den Flansch einer Stütze geschweisst, mit Rippen und Stegblechen, wo es sie braucht."""

    VORGABEN = am_knoten.VORGABEN

    stuetzenende: am_knoten.Stuetzenende = am_knoten.Stuetzenende.DURCH
    flanschnaht: am_knoten.Nahtart = am_knoten.Nahtart.KEHLNAHT
    rippen: am_knoten.Rippenwahl = am_knoten.Rippenwahl.KEINE
    verstaerkung: am_knoten.Verstaerkung = am_knoten.Verstaerkung.KEINE
    a_f: float = bereich(6.0, heisst=T("Kehlnaht a_f"), einheit=MM, ueber=0.0)
    """Nur gebraucht, wo die Flansche Kehlnähte haben."""

    a: float = bereich(4.0, heisst=T("Kehlnaht a_w"), einheit=MM, ueber=0.0)
    f_uE: float = bereich(510.0, heisst=T("Schweissgut f_uE"), einheit=N_PRO_MM2, ueber=0.0)
    c_o: float = bereich(20.0, heisst=T("Überstand c_o"), einheit=MM, ab=0.0)
    """Nur gebraucht, wo die Stütze endet."""

    eta_S: float = bereich(1.0, heisst=T("Druckspannung η_S"), einheit=EINHEITSLOS, ab=0.0, bis=1.0)
    t_R: float = bereich(10.0, heisst=T("Dicke t_R"), einheit=MM, ueber=0.0, bis=40.0)
    b_R: float = bereich(90.0, heisst=T("Breite b_R"), einheit=MM, ueber=0.0)
    a_R: float = bereich(5.0, heisst=T("Kehlnaht a_R"), einheit=MM, ueber=0.0)
    t_S: float = bereich(8.0, heisst=T("Dicke t_S"), einheit=MM, ueber=0.0, bis=40.0)
    b_S: float = bereich(130.0, heisst=T("Breite b_S"), einheit=MM, ueber=0.0)
    a_S: float = bereich(5.0, heisst=T("Kehlnaht a_S"), einheit=MM, ueber=0.0)

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return (self,)

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        """Mit Profilen, die es gibt (:meth:`regeln_der_art`)."""
        return {"traeger": profil(eintrag.traeger), "tragend": profil(eintrag.tragend),
                "stuetzenende": self.stuetzenende, "flanschnaht": self.flanschnaht,
                "rippen": self.rippen, "verstaerkung": self.verstaerkung}

    def regeln_der_art(self, eintrag: "VerbindungEintrag", wo: str) -> Iterator[ProjektFehler]:
        return nur_i_profile((eintrag.traeger, eintrag.tragend), wo)

    def profil_des_stabs(self, eintrag: "VerbindungEintrag") -> str:
        return eintrag.traeger
