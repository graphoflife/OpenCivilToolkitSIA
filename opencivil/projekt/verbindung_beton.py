"""
opencivil/projekt/verbindung_beton.py -- Beton an Beton, wie die Oberfläche ihn beschreibt.

VERANTWORTUNG:
Die Masse einer Betonierfuge und eines Bewehrungsanschlusses als speicherbare
Datenklassen (:class:`~opencivil.projekt.artteil.Artteil`): was beide haben
(:class:`Fugenteil`), und je was nur einer hat. Dazu die einer Konsole, eines
ausgeklinkten Auflagers und eines Köchers. Die Vorgaben nennt
:mod:`opencivil.projekt.verbindung`.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Dict, Tuple

from opencivil.core.einheiten import EINHEITSLOS, MM, N_PRO_MM2
from opencivil.core.sprache import T
from opencivil.projekt.artteil import Artteil
from opencivil.projekt.eintraege import Beschreibung
from opencivil.projekt.felder import bereich
from opencivil.verbindungen.arten import (
    betonauflager, betonierfuge as unter_schub, bewehrungsanschluss as mit_moment, koecher, konsole,
)
from opencivil.verbindungen.fuge import Fugenflaeche, Stabende, Stablage
from opencivil.verbindungen.koecher import Schalung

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


@dataclass
class KonsoleEintrag(Artteil):
    """Eine Konsole an einer Stütze 300 × 400 mm, das Zugband 4 ⌀14 mit Haken."""

    VORGABEN = konsole.VORGABEN

    l_K: float = bereich(300.0, heisst=T("Auskragung l_K"), einheit=MM, ueber=0.0)
    h: float = bereich(400.0, heisst=T("Höhe h"), einheit=MM, ueber=0.0)
    h_v: float = bereich(250.0, heisst=T("Höhe vorn h_v"), einheit=MM, ueber=0.0)
    b: float = bereich(300.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    h_S: float = bereich(400.0, heisst=T("Dicke der Stütze h_S"), einheit=MM, ueber=0.0)
    a_c: float = bereich(150.0, heisst=T("Abstand der Last a_c"), einheit=MM, ueber=0.0)
    l_P: float = bereich(150.0, heisst=T("Länge l_P"), einheit=MM, ueber=0.0)
    b_P: float = bereich(200.0, heisst=T("Breite b_P"), einheit=MM, ueber=0.0)
    n: int = bereich(4, heisst=T("Anzahl Stäbe"), einheit=EINHEITSLOS, ab=2, bis=20)
    D: float = bereich(14.0, heisst=T("Durchmesser ⌀"), einheit=MM, ab=6.0, bis=40.0)
    c: float = bereich(35.0, heisst=T("Überdeckung c"), einheit=MM, ueber=0.0)
    l_S: float = bereich(350.0, heisst=T("Länge in der Stütze l_S"), einheit=MM, ueber=0.0)
    ende: Stabende = Stabende.HAKEN

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return (self,)

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {"ende": self.ende}


@dataclass
class BetonauflagerEintrag(Artteil):
    """Ein Träger 300 × 650 mm mit einer Nase von 350 mm, dahinter vier Bügel ⌀10."""

    VORGABEN = betonauflager.VORGABEN

    h_T: float = bereich(650.0, heisst=T("Höhe des Trägers h_T"), einheit=MM, ueber=0.0)
    b: float = bereich(300.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    h: float = bereich(350.0, heisst=T("Höhe der Nase h"), einheit=MM, ueber=0.0)
    l_K: float = bereich(260.0, heisst=T("Länge der Nase l_N"), einheit=MM, ueber=0.0)
    a_c: float = bereich(100.0, heisst=T("Abstand des Lagers a_c"), einheit=MM, ueber=0.0)
    l_P: float = bereich(100.0, heisst=T("Länge l_P"), einheit=MM, ueber=0.0)
    b_P: float = bereich(200.0, heisst=T("Breite b_P"), einheit=MM, ueber=0.0)
    n: int = bereich(4, heisst=T("Anzahl Stäbe"), einheit=EINHEITSLOS, ab=2, bis=20)
    D: float = bereich(14.0, heisst=T("Durchmesser ⌀"), einheit=MM, ab=6.0, bis=40.0)
    c: float = bereich(35.0, heisst=T("Überdeckung c"), einheit=MM, ueber=0.0)
    l_S: float = bereich(650.0, heisst=T("Länge im Träger l_S"), einheit=MM, ueber=0.0)
    ende: Stabende = Stabende.HAKEN
    """Vorn in der Nase; im Träger sind die Stäbe gerade."""

    n_h: int = bereich(4, heisst=T("Anzahl Bügel"), einheit=EINHEITSLOS, ab=1, bis=20)
    D_h: float = bereich(10.0, heisst=T("Durchmesser ⌀_h"), einheit=MM, ab=6.0, bis=40.0)
    e_1: float = bereich(40.0, heisst=T("Erster Bügel e_1"), einheit=MM, ueber=0.0)
    s_h: float = bereich(50.0, heisst=T("Abstand der Bügel s_h"), einheit=MM, ueber=0.0)
    n_u: int = bereich(3, heisst=T("Anzahl Stäbe unten"), einheit=EINHEITSLOS, ab=2, bis=20)
    D_u: float = bereich(16.0, heisst=T("Durchmesser ⌀_u"), einheit=MM, ab=6.0, bis=40.0)
    ende_unten: Stabende = Stabende.HAKEN

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return (self,)

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {"ende": self.ende, "ende_unten": self.ende_unten}


@dataclass
class KoecherEintrag(Artteil):
    """Eine Stütze 400 × 400 mm, 950 mm tief in einem Köcher mit glatten Flächen."""

    VORGABEN = koecher.VORGABEN

    h: float = bereich(400.0, heisst=T("Höhe der Stütze h"), einheit=MM, ueber=0.0)
    b: float = bereich(400.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    schalung: Schalung = Schalung.GLATT
    t: float = bereich(950.0, heisst=T("Tiefe t"), einheit=MM, ueber=0.0)
    d_w: float = bereich(250.0, heisst=T("Wanddicke d_w"), einheit=MM, ueber=0.0)
    t_m: float = bereich(75.0, heisst=T("Verguss t_m"), einheit=MM, ueber=0.0)
    f_ckm: float = bereich(30.0, heisst=T("Festigkeit des Vergusses f_ck,m"), einheit=N_PRO_MM2, ab=20.0)
    n_o: int = bereich(4, heisst=T("Ringe oben n_o"), einheit=EINHEITSLOS, ab=1, bis=20)
    n_u: int = bereich(4, heisst=T("Ringe unten n_u"), einheit=EINHEITSLOS, ab=1, bis=20)
    """Nur bei glatter Schalung gebraucht."""

    D_r: float = bereich(14.0, heisst=T("Durchmesser ⌀_r"), einheit=MM, ab=6.0, bis=40.0)
    c: float = bereich(35.0, heisst=T("Überdeckung c"), einheit=MM, ueber=0.0)
    n_v: int = bereich(6, heisst=T("Senkrechte Stäbe n_v"), einheit=EINHEITSLOS, ab=2, bis=40)
    D_v: float = bereich(14.0, heisst=T("Durchmesser ⌀_v"), einheit=MM, ab=6.0, bis=40.0)

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return (self,)

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        return {"schalung": self.schalung}
