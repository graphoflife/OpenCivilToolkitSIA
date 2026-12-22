"""
opencivil/projekt/verbindung.py -- Verbindungen, wie die Oberflaeche sie beschreibt.

VERANTWORTUNG:
Der :class:`VerbindungEintrag` als speicherbare Datenklasse: was verbunden
wird -- die Profile und ihre Stähle --, die Art der Verbindung und die
Kombinationen. Die Masse je Art stehen in einem eigenen Teil unter dem Namen
der Art, die Schrauben darin in einem :class:`SchraubenbildEintrag`: ein
Wechsel der Art deutet so keine Zahl um, und eine Art kann mehrere
Schraubenbilder haben (Plan vom 2026-12-22). Gerechnet wird in
:mod:`opencivil.verbindungen`.

DIE VORGABEN (nach Vorgabe, nicht vom Benutzer):
Ein IPE 300 an einer HEA 200, ein Fahnenblech von 10 mm mit drei Schrauben
M20 8.8 in Regelabständen und Kehlnähten von 6 mm, das Gelenk «beides»
(Benutzer, 2026-12-22), V = 100 kN.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Iterator, List

from opencivil.core.einheiten import KN, MM, N_PRO_MM2, Groesse
from opencivil.core.sprache import T, ohne_punkt
from opencivil.projekt.eintraege import BauteilEintrag, Beschreibung, angehaengt
from opencivil.projekt.fallnamen import Fallnamen
from opencivil.projekt.felder import als_groesse, bereich, teil
from opencivil.projekt.materialfelder import materialfeld
from opencivil.projekt.meldung import ProjektFehler
from opencivil.projekt.namen import erster_name, naechster_name
from opencivil.stahlprofile.formen import I_PROFIL
from opencivil.stahlprofile.tabelle import profil
from opencivil.verbindungen.arten import Verbindungsart
from opencivil.verbindungen.arten.fahnenblech import (
    VORGABEN_BLECH, VORGABEN_SCHRAUBEN, Abstandswahl, Anschluss, Blechlage, Form, Gelenk, Spalten,
)
from opencivil.verbindungen.bauteil import Verbindungskombination
from opencivil.verbindungen.mittel.schraube import Festigkeitsklasse, Scherfuge, Schraubengroesse


@dataclass
class VerbindungskombinationEintrag(Beschreibung):
    """Was die Verbindung überträgt, als Bemessungswerte der Tragsicherheit."""

    IM_ORT = T("Kombination")

    name: str
    V: float = bereich(100.0, heisst=T("Querkraft V"), einheit=KN)
    N: float = bereich(0.0, heisst=T("Normalkraft N"), einheit=KN)
    """Zug ist positiv."""

    aktiv: bool = True
    """Ob die Kombination gerechnet wird. Ausgeschaltet bleibt sie stehen."""

    def fuer_den_kern(self) -> Verbindungskombination:
        return Verbindungskombination(self.name, als_groesse(self, "V"), als_groesse(self, "N"))


@dataclass
class SchraubenbildEintrag(Beschreibung):
    """Die Schrauben eines Anschlusses: welche, wie viele und wie sie stehen."""

    VORGABEN = VORGABEN_SCHRAUBEN

    groesse: Schraubengroesse = Schraubengroesse.M20
    klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8
    fuge: Scherfuge = Scherfuge.GEWINDE
    reihen: int = bereich(3, heisst=T("Schrauben übereinander"), ab=2, bis=12)
    spalten: Spalten = Spalten.EINE
    abstaende: Abstandswahl = Abstandswahl.REGEL
    p_1: float = bereich(60.0, heisst=T("Abstand p_1"), einheit=MM, ueber=0.0)
    p_2: float = bereich(60.0, heisst=T("Abstand p_2"), einheit=MM, ueber=0.0)
    e_1: float = bereich(40.0, heisst=T("Randabstand e_1"), einheit=MM, ueber=0.0)
    e_2: float = bereich(40.0, heisst=T("Randabstand e_2"), einheit=MM, ueber=0.0)
    e_T: float = bereich(40.0, heisst=T("Randabstand e_T"), einheit=MM, ueber=0.0)


@dataclass
class FahnenblechEintrag(Beschreibung):
    """Die Masse eines Fahnenblechs, mit seinen Schrauben."""

    VORGABEN = VORGABEN_BLECH

    anschluss: Anschluss = Anschluss.STUETZENFLANSCH
    gelenk: Gelenk = Gelenk.BEIDES
    lage: Blechlage = Blechlage.MITTE
    t: float = bereich(10.0, heisst=T("Dicke t"), einheit=MM, ueber=0.0, bis=30.0)
    """Bis 30 mm: so bleibt die Klemmdicke auch mit einer M12 unter 5 · d (SIA 263:2013, 6.2.6.3)."""

    g: float = bereich(10.0, heisst=T("Spalt g"), einheit=MM, ab=0.0)
    a: float = bereich(6.0, heisst=T("Kehlnaht a"), einheit=MM, ueber=0.0)
    a_o: float = bereich(50.0, heisst=T("Abstand a_o"), einheit=MM, ab=0.0)
    """Von der Oberkante des Trägers zum Blech -- nur mit eigener Lage gebraucht."""

    f_uE: float = bereich(510.0, heisst=T("Schweissgut f_uE"), einheit=N_PRO_MM2, ueber=0.0)
    schrauben: SchraubenbildEintrag = teil(SchraubenbildEintrag, heisst=T("Schrauben"))


@dataclass
class VerbindungEintrag(BauteilEintrag):
    """Eine Verbindung -- siehe Dateikopf."""

    BEZEICHNUNG = T("Verbindung", zusammenhang="stahlbau")
    STAMM = T("Verbindung", zusammenhang="stahlbau")

    kennung: str
    name: str

    art: Verbindungsart = Verbindungsart.FAHNENBLECH
    traeger: str = "IPE 300"
    """Das Profil des Trägers, der angeschlossen wird."""

    stahl_traeger: str = materialfeld("baustahl")
    tragend: str = "HEA 200"
    """Das Profil, das ihn trägt: die Stütze oder der Hauptträger."""

    stahl_tragend: str = materialfeld("baustahl")
    stahl_blech: str = materialfeld("baustahl")

    fahnenblech: FahnenblechEintrag = teil(FahnenblechEintrag, heisst=T("Fahnenblech"))
    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    kombinationen: List[VerbindungskombinationEintrag] = field(default_factory=list)

    def regeln(self, wo: str) -> Iterator[ProjektFehler]:
        """Beide Profile gibt es, und sie haben einen Steg zwischen zwei Flanschen."""
        for name in (self.traeger, self.tragend):
            try:
                form = profil(name).form
            except KeyError as grund:
                yield ProjektFehler(ohne_punkt(grund.args[0]), wo=wo, falsch=True)
                continue
            if form is not I_PROFIL:
                yield ProjektFehler(T("{profil} ist kein I-Profil – dieser Anschluss braucht einen "
                                      "Steg zwischen zwei Flanschen", profil=name), wo=wo,
                                    falsch=True)

    # -- Fuer den Kern --------------------------------------------------------

    def wahlen(self) -> Dict[str, Any]:
        """
        Die Wahlen des Fahnenblechs, wie der Kern sie nimmt -- mit Profilen,
        die es gibt (:meth:`regeln`).
        """
        f = self.fahnenblech
        s = f.schrauben
        return {"anschluss": f.anschluss, "gelenk": f.gelenk, "lage": f.lage,
                "traeger": profil(self.traeger), "tragend": profil(self.tragend),
                "groesse": s.groesse, "klasse": s.klasse, "fuge": s.fuge, "spalten": s.spalten,
                "abstaende": s.abstaende}

    def kernvorgaben(self) -> Dict[str, Groesse]:
        """Je Feld der Vorgaben, das gilt, seine Zahl -- eine feste kommt aus der Tabelle."""
        return {f.kurz: Groesse(f.bis, f.einheit) if f.fest else als_groesse(traeger, f.kurz)
                for traeger in (self.fahnenblech.schrauben, self.fahnenblech)
                for g in traeger.VORGABEN for f in g.fuer(traeger)}

    def form(self) -> Form:
        """Die Form aus den eingegebenen Zahlen -- für das Bild, auch wo nichts rechnet."""
        zahlen = self.kernvorgaben()
        return Form.aus(self.wahlen(), lambda kurz: zahlen[kurz].si)

    # -- Fuer die Oberflaeche -------------------------------------------------

    @classmethod
    def neu(cls, kennung: str = "", name: str = "", *,
            sprache: str = "de") -> "VerbindungEintrag":
        """Eine frische Verbindung, wie die Oberfläche sie anlegt: mit einer Kombination."""
        return cls(kennung=kennung, name=name, kombinationen=[
            VerbindungskombinationEintrag(name=erster_name(T("Kombination"), sprache=sprache))])

    def kombination_anlegen(self, sprache: str = "de") -> VerbindungskombinationEintrag:
        """«+ Kombination»: «Kombination 3» in ``sprache``, mit der Vorgabe ihrer Klasse."""
        name = naechster_name(T("Kombination"), (k.name for k in self.kombinationen),
                              sprache=sprache)
        return angehaengt(self.kombinationen, VerbindungskombinationEintrag(name=name))

    def fallnamen(self) -> List[Fallnamen]:
        """Die Namen der Kombinationen: jeder einmal, sonst träfen sich ihre Nachweise."""
        return [Fallnamen.aus("kombinationen", T("Kombination"), self.kombinationen)]

    # -- Fuer wer in Python baut (:mod:`opencivil.projekt.baukasten`) ------------

    def kombination(self, name: str, **felder: Any) -> VerbindungskombinationEintrag:
        """Eine Kombination: ``V`` und ``N`` in kN, Zug positiv."""
        return angehaengt(self.kombinationen, VerbindungskombinationEintrag(name=name, **felder))
