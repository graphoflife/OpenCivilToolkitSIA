"""
opencivil/projekt/stuetzmauer.py -- eine Stützmauer, wie die Oberfläche sie beschreibt.

VERANTWORTUNG:
Der :class:`StuetzmauerEintrag` als speicherbare Datenklasse: die Bauart
(:class:`~opencivil.stuetzmauer.geometrie.Bauart`) und die Masse der Mauer, Gelände und Auflast, die Schichten ab der Oberkante der Mauer -- je
mit Dicke, Boden und Verhalten, wie beim Erddruck --, das Grundwasser hinten
und vorn, die Lasten am Kopf, welcher Erddruck gilt, die Bewehrung je Lage
und längs oder, unbewehrt, wie rau die Betonierfugen sind, und die Beiwerte, dazu die des Grundbruchs und s_zul der Setzung, wie beim Fundament. Kombinationen
gibt es keine: der Kern bildet sie (:mod:`opencivil.stuetzmauer.kraefte`).

DIE GEBUNDENEN EINTRÄGE:
Ein Grundbruch und eine Setzung, wie beim Streifenfundament
(:mod:`opencivil.projekt.fundament`): sie entstehen bei jedem Aufbau neu aus
der Mauer, gespeichert sind nur ihre Kennungen.

WOMIT DER BODEN TRÄGT:
Je Schicht ihr Verhalten für den Erddruck, und ``verhalten`` für den Boden
unter der Sohle, für Grundbruch und Gleiten: gleich nach dem Bau trägt ein
Ton unter der Sohle undrainiert, die Hinterfüllung aus Kies nicht.

DIE VORGABEN (nach Vorgabe, nicht nachgeschlagen):
4.0 m hoch, die Wand 0.30 m und die Fussplatte 0.40 m dick, 0.70 m nach vorn
und 2.40 m nach hinten, die Sohle 0.80 m unter dem Gelände vorn, dahinter
waagrechtes Gelände mit q_Q = 10 kN/m² und eine Schicht von 10 m im ersten
Boden des Projekts, ohne Grundwasser: die Mauer, deren Handrechnung die
Tests nachrechnen. Der Erddruck aktiv für die Standsicherheit, erhöht aktiv
für den Beton und im Gebrauch; die Beiwerte aus dem Kern. Die Bewehrung so,
dass diese Mauer hält, die Längseisen innen, die Rissanforderung normal.
Eine Schwergewichtsmauer lädt unten vorn 1.80 m und hinten 0.60 m aus, ihre
Betonierfugen sind glatt.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Callable, Dict, Iterator, List, Optional

from opencivil.core.einheiten import GRAD, KN_PRO_M, KN_PRO_M2, KNM_PRO_M, M, MM
from opencivil.core.sprache import T, ohne_punkt
from opencivil.erddruck.wand import MU
from opencivil.erddruck.werk import Grundwasser
from opencivil.geotechnik import erddruck as regeln
from opencivil.geotechnik.tragfaehigkeit import Abscheren
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.nachweis.rissanforderung import Rissanforderung
from opencivil.projekt.boden import MitSchichten
from opencivil.projekt.eintraege import BauteilEintrag
from opencivil.projekt.erddruck import ErddruckschichtEintrag
from opencivil.projekt.felder import bereich
from opencivil.projekt.fundament import GRUNDBRUCH_UND_SETZUNG, Bindung
from opencivil.projekt.materialfelder import materialfeld
from opencivil.projekt.meldung import ProjektFehler
from opencivil.stuetzmauer.bauteil import FORM, VORGABEN
from opencivil.stuetzmauer.fugen import Fugenflaeche
from opencivil.stuetzmauer.geometrie import Bauart, Form, pruefen
from opencivil.stuetzmauer.kraefte import Beiwerte, Mauerdruck
from opencivil.stuetzmauer.schnitte import Laengslage

#: Die Lastbeiwerte des Kerns: eine neue Mauer beginnt mit ihnen.
_BEIWERTE = Beiwerte()


@dataclass
class StuetzmauerEintrag(MitSchichten, BauteilEintrag):
    """Eine Stützmauer mit ihrem Boden, je Meter -- siehe Dateikopf."""

    BEZEICHNUNG = T("Stützmauer")
    STAMM = T("Stützmauer")
    VORGABEN = (*VORGABEN, GRUNDBRUCH_UND_SETZUNG)
    SCHICHT = ErddruckschichtEintrag

    kennung: str
    name: str

    beton: str = materialfeld("beton")
    stahl: str = materialfeld("betonstahl")
    """Nur für die Winkelstützmauer gebraucht."""

    bauart: Bauart = Bauart.WINKEL

    H: float = bereich(4.0, heisst=T("Höhe H"), einheit=M, ueber=0.0)
    d_o: float = bereich(0.3, heisst=T("Dicke der Wand oben d_o"), einheit=M, ueber=0.0)
    d_u: float = bereich(0.3, heisst=T("Dicke der Wand unten d_u"), einheit=M, ueber=0.0)
    h_F: float = bereich(0.4, heisst=T("Dicke der Fussplatte h_F"), einheit=M, ueber=0.0)
    l_V: float = bereich(0.7, heisst=T("Fussplatte vorn l_V"), einheit=M, ab=0.0)
    l_H: float = bereich(2.4, heisst=T("Fussplatte hinten l_H"), einheit=M, ab=0.0)
    a_V: float = bereich(1.8, heisst=T("Ausladung vorn a_V"), einheit=M, ab=0.0)
    a_H: float = bereich(0.6, heisst=T("Ausladung hinten a_H"), einheit=M)
    """Negativ, wo sich die Rückseite an den Boden lehnt."""

    fuge: Fugenflaeche = Fugenflaeche.GLATT
    """Wie rau die Betonierfugen einer Schwergewichtsmauer sind."""

    beta: float = bereich(0.0, heisst=T("Neigung des Geländes β"), einheit=GRAD, ab=0.0,
                          unter=90.0)
    q_G: float = bereich(0.0, heisst=T("Ständige Auflast q_G"), einheit=KN_PRO_M2, ab=0.0)
    q_Q: float = bereich(10.0, heisst=T("Veränderliche Auflast q_Q"), einheit=KN_PRO_M2, ab=0.0)
    t: float = bereich(1.0, heisst=T("Tiefe der Sohle t"), einheit=M, ueber=0.0)

    grundwasser: Grundwasser = Grundwasser.OHNE
    t_w: float = bereich(2.0, heisst=T("Spiegel hinten t_w"), einheit=M, ab=0.0)
    """Ab der Oberkante der Mauer, in m -- nur mit Grundwasser gebraucht."""

    t1: float = bereich(0.5, heisst=T("Spiegel vorn t_1"), einheit=M, ab=0.0)
    """Ab dem Gelände vorn, in m -- nur mit Grundwasser gebraucht."""

    wasser: str = materialfeld("fluessigkeit")
    """Die Kennung des Grundwassers -- auch ohne: der Grundbruch rechnet mit einem Spiegel an der Sohle."""

    N_G: float = bereich(0.0, heisst=T("Normalkraft N_G"), einheit=KN_PRO_M, ab=0.0)
    H_G: float = bereich(0.0, heisst=T("Waagrechte Kraft H_G"), einheit=KN_PRO_M, ab=0.0)
    M_G: float = bereich(0.0, heisst=T("Moment M_G"), einheit=KNM_PRO_M, ab=0.0)
    N_Q: float = bereich(0.0, heisst=T("Normalkraft N_Q"), einheit=KN_PRO_M, ab=0.0)
    H_Q: float = bereich(0.0, heisst=T("Waagrechte Kraft H_Q"), einheit=KN_PRO_M, ab=0.0)
    M_Q: float = bereich(0.0, heisst=T("Moment M_Q"), einheit=KNM_PRO_M, ab=0.0)

    druck: Mauerdruck = Mauerdruck.AKTIV
    """Der Erddruck für Kippen, Gleiten und Grundbruch."""

    druck_gebrauch: Mauerdruck = Mauerdruck.ERHOEHT
    """Der Erddruck für den Beton und im Gebrauch, für den Kern und die Setzung."""

    mu: float = bereich(MU, heisst=T("Anteil des Ruhedrucks μ"), ab=0.0, bis=1.0)
    erdwiderstand: bool = False
    """Ob der Boden vor dem Fuss gegen das Gleiten zählt."""

    c_W: float = bereich(40.0, heisst=T("Überdeckung der Wand c_W"), einheit=MM, ab=0.0)
    c_o: float = bereich(40.0, heisst=T("Überdeckung oben c_o"), einheit=MM, ab=0.0)
    c_u: float = bereich(50.0, heisst=T("Überdeckung unten c_u"), einheit=MM, ab=0.0)
    phi_wh: float = bereich(18.0, heisst=T("Durchmesser Wand hinten ⌀_W,h"), einheit=MM,
                            ueber=0.0, unter_feld="s_wh")
    s_wh: float = bereich(150.0, heisst=T("Teilung Wand hinten s_W,h"), einheit=MM, ueber=0.0)
    phi_wv: float = bereich(14.0, heisst=T("Durchmesser Wand vorn ⌀_W,v"), einheit=MM,
                            ueber=0.0, unter_feld="s_wv")
    s_wv: float = bereich(150.0, heisst=T("Teilung Wand vorn s_W,v"), einheit=MM, ueber=0.0)
    phi_po: float = bereich(18.0, heisst=T("Durchmesser Platte oben ⌀_F,o"), einheit=MM,
                            ueber=0.0, unter_feld="s_po")
    s_po: float = bereich(150.0, heisst=T("Teilung Platte oben s_F,o"), einheit=MM, ueber=0.0)
    phi_pu: float = bereich(14.0, heisst=T("Durchmesser Platte unten ⌀_F,u"), einheit=MM,
                            ueber=0.0, unter_feld="s_pu")
    s_pu: float = bereich(150.0, heisst=T("Teilung Platte unten s_F,u"), einheit=MM, ueber=0.0)
    phi_l: float = bereich(14.0, heisst=T("Durchmesser längs ⌀_l"), einheit=MM, ueber=0.0,
                           unter_feld="s_l")
    s_l: float = bereich(150.0, heisst=T("Teilung längs s_l"), einheit=MM, ueber=0.0)
    laengs: Laengslage = Laengslage.INNEN
    """Ob die Längseisen innerhalb oder ausserhalb der Eisen quer zur Mauer liegen."""

    rissanforderung: Rissanforderung = Rissanforderung.NORMAL

    gamma_G_sup: float = bereich(_BEIWERTE.gamma_G_sup, heisst=T("Lastbeiwert γ_G,sup"), ueber=0.0)
    gamma_G_inf: float = bereich(_BEIWERTE.gamma_G_inf, heisst=T("Lastbeiwert γ_G,inf"), ueber=0.0)
    gamma_G_kipp: float = bereich(_BEIWERTE.gamma_G_kipp,
                                  heisst=T("Lastbeiwert γ_G,inf für das Kippen"), ueber=0.0)
    gamma_Q: float = bereich(_BEIWERTE.gamma_Q, heisst=T("Lastbeiwert γ_Q"), ueber=0.0)
    gamma_GQ: float = bereich(_BEIWERTE.gamma_GQ, heisst=T("Lastbeiwert γ_G,Q"), ueber=0.0)
    gamma_W: float = bereich(_BEIWERTE.gamma_W, heisst=T("Lastbeiwert γ_W"), ueber=0.0)
    gamma_W_inf: float = bereich(_BEIWERTE.gamma_W_inf, heisst=T("Lastbeiwert γ_W,inf"), ueber=0.0)
    gamma_W_kipp: float = bereich(_BEIWERTE.gamma_W_kipp,
                                  heisst=T("Lastbeiwert γ_W für das Kippen"), ueber=0.0)
    gamma_M: float = bereich(_BEIWERTE.gamma_M, heisst=T("Widerstandsbeiwert γ_M"), ueber=0.0)
    psi: float = bereich(_BEIWERTE.psi, heisst=T("Anteil ψ im Gebrauch"), ab=0.0, bis=1.0)
    D_max: float = bereich(32.0, heisst=T("Grösstkorn D_max"), einheit=MM, ueber=0.0)

    verhalten: Verhalten = Verhalten.DRAINIERT
    """Womit der Boden unter der Sohle trägt, für Grundbruch und Gleiten."""

    abscheren: Abscheren = Abscheren.ALLGEMEIN
    gamma_phi: float = bereich(1.2, heisst=T("Partialfaktor γ_φ"), ueber=0.0)
    gamma_c: float = bereich(1.5, heisst=T("Partialfaktor γ_c"), ueber=0.0)
    gamma_cu: float = bereich(1.5, heisst=T("Partialfaktor γ_cu"), ueber=0.0)
    delta_faktor: float = bereich(1.0, heisst="δ_k/φ'_k", ueber=0.0)
    gamma_R: float = bereich(1.2, heisst=T("Widerstandsbeiwert γ_R"), ab=1.0)
    s_zul: float = bereich(20.0, heisst=T("Zulässige Setzung s_zul"), einheit=MM, ueber=0.0)

    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    grundbruch: str = ""
    """Die Kennung ihres Grundbruchs, eines gebundenen Eintrags (Dateikopf)."""

    setzung: str = ""
    """Die Kennung ihrer Setzung, eines gebundenen Eintrags."""

    schichten: List[ErddruckschichtEintrag] = field(default_factory=list)
    """Von der Oberkante der Mauer an nach unten, bis unter die Sohle."""

    @classmethod
    def neu(cls, kennung: str = "", name: str = "", *,
            sprache: str = "de") -> "StuetzmauerEintrag":
        """Eine frische Mauer, wie die Oberfläche sie anlegt: ihre Schicht reicht bis unter die Sohle."""
        eintrag = super().neu(kennung, name, sprache=sprache)
        eintrag.schichten[0].d = 10.0
        return eintrag

    def form(self) -> Form:
        """Die Masse der Mauer, wie der Kern sie nimmt."""
        return FORM[self.bauart](**{f.kurz: getattr(self, f.kurz)
                                    for f in VORGABEN[0].fuer(self)})

    def regeln(self, wo: str) -> Iterator[ProjektFehler]:
        """Was die Masse zusammen und Wand und Gelände unmöglich machen -- die Regeln stehen im Kern."""
        form = self.form()
        saetze = pruefen(form, self.t)
        gelaende = regeln.grenze_wand(math.radians(form.alpha), math.radians(self.beta))
        for satz in (*saetze, *([] if gelaende is None else [gelaende])):
            yield ProjektFehler(ohne_punkt(satz), wo=wo, falsch=True)

    # -- Die gebundenen Einträge ----------------------------------------------

    def gebunden(self) -> Dict[str, Bindung]:
        """Ihr Grundbruch und ihre Setzung, je Kennung -- die sie schon vergeben hat."""
        return {kennung: Bindung(liste, self.name)
                for kennung, liste in ((self.grundbruch, "grundbrueche"),
                                       (self.setzung, "setzungen")) if kennung}

    def gebundene_vergeben(self, vergeben: Callable[[str], str], *, neu: bool = False,
                           vorher: Optional["StuetzmauerEintrag"] = None) -> None:
        """Wie :meth:`~opencivil.projekt.fundament.Fundamenteintrag.gebundene_vergeben`."""
        for feld, liste in (("grundbruch", "grundbrueche"), ("setzung", "setzungen")):
            alt = "" if neu else getattr(self, feld)
            setattr(self, feld, alt or getattr(vorher, feld, "") or vergeben(liste))

    def gehoert(self) -> str:
        """Was ein gebundener Eintrag sagt, den jemand ändern will: wo es geht."""
        return T("gehört zur Stützmauer «{name}» – dort ändern", name=self.name)

    def marke(self) -> str:
        """Woher ein gebundener Eintrag kommt, kurz -- an ihm in der Liste der Seite."""
        return T("aus Stützmauer «{name}»", name=self.name)

    def herkunft(self) -> str:
        """Der erste Satz der Herleitung eines gebundenen Eintrags: woher er kommt."""
        return T("Gehört zur Stützmauer «{name}»: entsteht bei jeder Rechnung neu aus ihr und "
                 "lässt sich nur dort ändern.", name=self.name)

    def aus(self) -> str:
        """Der Titel über der Herkunft eines gebundenen Eintrags."""
        return T("Aus der Stützmauer «{name}»", name=self.name)
