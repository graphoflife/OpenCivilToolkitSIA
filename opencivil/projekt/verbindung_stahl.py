"""
opencivil/projekt/verbindung_stahl.py -- biegesteife Stahlverbindungen, wie die Oberfläche sie beschreibt.

VERANTWORTUNG:
Die Masse des geschweissten Rahmenknotens und des Stosses mit Laschen, je als
speicherbare Datenklasse (:class:`~opencivil.projekt.artteil.Artteil`). Träger, Stütze und ihre Stähle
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
from opencivil.verbindungen.arten import (
    profilstoss as am_stoss, rahmenknoten as am_knoten, stuetzenstoss as an_der_stuetze,
)
from opencivil.verbindungen.arten.fahnenblech import Abstandswahl
from opencivil.verbindungen.mittel.schraube import Festigkeitsklasse, Scherfuge, Schraubengroesse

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


@dataclass
class TraegerstossEintrag(Artteil):
    """Zwei Stücke desselben Trägers, mit Laschen an Flanschen und Steg verschraubt."""

    VORGABEN = am_stoss.VORGABEN

    groesse: Schraubengroesse = Schraubengroesse.M20
    klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8
    fuge: Scherfuge = Scherfuge.GEWINDE
    n_f: int = bereich(3, heisst=T("Schrauben am Flansch hintereinander"), ab=1, bis=10)
    n_w: int = bereich(3, heisst=T("Schrauben am Steg übereinander"), ab=2, bis=12)
    m_w: int = bereich(2, heisst=T("Schrauben am Steg hintereinander"), ab=1, bis=4)
    abstaende: Abstandswahl = Abstandswahl.REGEL
    w: float = bereich(90.0, heisst=T("Abstand w"), einheit=MM, ueber=0.0)
    p_z: float = bereich(70.0, heisst=T("Abstand p_z"), einheit=MM, ueber=0.0)
    p_1: float = bereich(60.0, heisst=T("Abstand p_1"), einheit=MM, ueber=0.0)
    e_1: float = bereich(40.0, heisst=T("Randabstand e_1"), einheit=MM, ueber=0.0)
    g: float = bereich(10.0, heisst=T("Fuge g"), einheit=MM, ab=0.0, bis=50.0)
    laschen: am_stoss.Flanschlaschen = am_stoss.Flanschlaschen.AUSSEN
    momentweg: am_stoss.Momentweg = am_stoss.Momentweg.ALLE
    t_L: float = bereich(12.0, heisst=T("Dicke t_L"), einheit=MM, ueber=0.0, bis=40.0)
    b_L: float = bereich(150.0, heisst=T("Breite b_L"), einheit=MM, ueber=0.0)
    t_I: float = bereich(10.0, heisst=T("Dicke t_I"), einheit=MM, ueber=0.0, bis=40.0)
    """Nur gebraucht, wo auch innen Laschen liegen, wie b_I."""

    b_I: float = bereich(55.0, heisst=T("Breite b_I"), einheit=MM, ueber=0.0)
    t_S: float = bereich(8.0, heisst=T("Dicke t_S"), einheit=MM, ueber=0.0, bis=40.0)

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return (self,)

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        """Mit einem Profil, das es gibt (:meth:`regeln_der_art`)."""
        return {"traeger": profil(eintrag.traeger), "groesse": self.groesse, "klasse": self.klasse,
                "fuge": self.fuge, "abstaende": self.abstaende, "laschen": self.laschen,
                "momentweg": self.momentweg}

    def regeln_der_art(self, eintrag: "VerbindungEintrag", wo: str) -> Iterator[ProjektFehler]:
        return nur_i_profile((eintrag.traeger,), wo)

    def profil_des_stabs(self, eintrag: "VerbindungEintrag") -> str:
        return eintrag.traeger


@dataclass
class StuetzenstossEintrag(TraegerstossEintrag):
    """Zwei Stücke derselben Stütze -- mit den Massen eines Trägerstosses, dem Profil und dem Weg des Drucks."""

    VORGABEN = an_der_stuetze.VORGABEN

    n_w: int = bereich(2, heisst=T("Schrauben am Steg übereinander"), ab=2, bis=12)
    p_z: float = bereich(50.0, heisst=T("Abstand p_z"), einheit=MM, ueber=0.0)
    w: float = bereich(110.0, heisst=T("Abstand w"), einheit=MM, ueber=0.0)
    b_L: float = bereich(200.0, heisst=T("Breite b_L"), einheit=MM, ueber=0.0)
    b_I: float = bereich(75.0, heisst=T("Breite b_I"), einheit=MM, ueber=0.0)
    stuetze: str = "HEB 200"
    druckweg: an_der_stuetze.Druckweg = an_der_stuetze.Druckweg.KONTAKT

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        """Mit einem Profil, das es gibt (:meth:`regeln_der_art`)."""
        w = super().wahlen(eintrag)
        del w["traeger"]
        return {**w, "stuetze": profil(self.stuetze), "druckweg": self.druckweg}

    def regeln_der_art(self, eintrag: "VerbindungEintrag", wo: str) -> Iterator[ProjektFehler]:
        return nur_i_profile((self.stuetze,), wo)

    def profil_des_stabs(self, eintrag: "VerbindungEintrag") -> str:
        return self.stuetze
