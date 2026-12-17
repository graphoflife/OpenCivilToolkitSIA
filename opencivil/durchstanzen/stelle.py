"""
opencivil/durchstanzen/stelle.py -- die Durchstanzstelle: Platte, gestützte Fläche, Bewehrung, Last.

VERANTWORTUNG:
Was einen Durchstanznachweis beschreibt, als Vorgaben im Rechenwerk
(:class:`Durchstanzstelle`), und die Wahlen dazu: Decke oder Bodenplatte
(:class:`Plattenart`), die Näherungsstufe der Plattenrotation
(:class:`Naeherungsstufe`) und wie k_e bestimmt wird (:class:`KeArt`). Was
Lage und Form der gestützten Fläche heissen, steht in :mod:`.flaeche`.
Welche Felder der Nachweis liest, sagt :func:`eingaben_fuer` -- dieselben Teile
bekommt die Maske über den Katalog, damit sie nichts davon nachbaut. Die
Felder selbst, mit Zeichen und Beschreibung, stehen in :data:`VORGABEN`: die
Herleitung zeigt ihre Gruppen als Kästen, die Maske verteilt sie auf ihre
Tafeln.

DER STAHL DER DURCHSTANZBEWEHRUNG:
Die Durchstanzbewehrung hat ihren eigenen Stahl, den ihres Systems
(:attr:`.systeme.System.STAHL`): in (67) und (69) gilt dessen Fliessgrenze
(SIA 262:2025, 4.3.6.5.4). Er steht als Baustoff neben der Stelle, mit dem
Index «sw» an seinen Zeichen; alle Stellen mit demselben System teilen ihn.
Bis 2026-11-14 rechneten die Anker mit dem Stahl der Biegebewehrung -- mit
B700B um 40 % zu günstig. Welches System die Stelle nimmt, ancoPLUS, HALFEN
HDB oder Bügel, wählt der Benutzer (:class:`.systeme.Durchstanzsystem`); was
c_v heisst, richtet sich danach.

DECKE UND BODENPLATTE:
Bei einer Decke liegt die Zugbewehrung über der Stütze oben, bei einer
Bodenplatte unten -- die Bodenpressung drückt sie von unten gegen die Stütze.
Gerechnet wird gleich; anders heisst nur, was an Flächenlast innerhalb des
Nachweisschnitts abgezogen wird (4.3.6.2.6): bei der Decke Eigengewicht und
Nutzlast, bei der Bodenplatte die Bodenpressung.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Mapping, Sequence, Tuple

from opencivil.core.berechnung import Berechnung
from opencivil.core.einheiten import KN, KN_PRO_M2, KNM_PRO_M, M, MM, Groesse
from opencivil.core.protokoll import Abschnitt
from opencivil.core.rechenobjekt import Rechenobjekt
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.core.wert import WertDef
from opencivil.durchstanzen.bereiche import Plattenbereich
from opencivil.durchstanzen.flaeche import GestuetzteFlaeche
from opencivil.durchstanzen.schnitt import Punkt
from opencivil.durchstanzen.systeme import Durchstanzsystem
from opencivil.material.basis import Baustoff
from opencivil.material.betonstahl import betonstahl
from opencivil.querschnitt.platte import Richtung

#: Der Namensraum des Stahls der Durchstanzbewehrung -- einer je System, für alle Stellen.
ANKERSTAHL = "produkt.{}"

#: Was der Nachweis an jeder Stelle liest -- vor den Massen der gestützten Fläche und danach.
VOR_DEN_MASSEN = ("h", "c", "c_v", "D_max", "phi_x", "s_x", "phi_y", "s_y")
NACH_DEN_MASSEN = ("V_d", "q_d")


class Plattenart(Wahl):
    """Decke oder Bodenplatte -- siehe Dateikopf."""

    DECKE = "decke"
    BODENPLATTE = "bodenplatte"

    @property
    def beschriftung(self) -> str:
        return T("Decke") if self is Plattenart.DECKE else T("Bodenplatte")

    @property
    def last(self) -> str:
        """Was an Flächenlast im Nachweisschnitt abgezogen wird (4.3.6.2.6)."""
        return (T("Eigengewicht und Nutzlast") if self is Plattenart.DECKE
                else T("Bodenpressung"))

    @property
    def zugseite(self) -> str:
        """Wo die Zugbewehrung über der gestützten Fläche liegt."""
        return (T("oben", zusammenhang="platte") if self is Plattenart.DECKE
                else T("unten", zusammenhang="platte"))

    @property
    def druckseite(self) -> str:
        """Die andere Seite -- von ihr aus misst c_v die Verankerung der Durchstanzbewehrung."""
        return T("unten") if self is Plattenart.DECKE else T("oben")

    @property
    def umgeschaltet(self) -> str:
        """
        Was nach dem Umschalten auf diese Art zu pruefen ist: die Zahlen
        bleiben stehen, aber Zug- und Druckseite wechseln, und mit ihnen, was
        c, c_v, q_d und die Biegebewehrung meinen (Benutzer, 2026-11-19).
        """
        return T("c, c_v, q_d und die Biegebewehrung gelten jetzt für die {self.beschriftung} – "
                 "prüfen.", self=self)


class Naeherungsstufe(Wahl):
    """Wie die Plattenrotation geschätzt wird (SIA 262:2025, 4.3.6.4.2)."""

    EINS = "1"
    ZWEI = "2"
    DREI = "3"

    @property
    def beschriftung(self) -> str:
        return T("Näherungsstufe {self.value}", self=self)

    @property
    def faktor(self) -> float:
        """Der Vorfaktor in Gleichung (60): 1.5, in Stufe 3 mit Momenten aus der Elastizitätstheorie 1.2."""
        return 1.2 if self is Naeherungsstufe.DREI else 1.5

    @property
    def eingaben(self) -> Tuple[str, ...]:
        """
        Was die Stufe liest: die Spannweiten, in Stufe 2 dazu die Exzentrizität
        für die Momente im Stützstreifen, in Stufe 3 statt beidem r_s und m_sd.
        """
        return {Naeherungsstufe.EINS: ("l_x", "l_y"),
                Naeherungsstufe.ZWEI: ("l_x", "l_y", "e_x", "e_y"),
                Naeherungsstufe.DREI: ("r_sx", "r_sy", "m_sdx", "m_sdy")}[self]


class KeArt(Wahl):
    """Woher k_e kommt: aus der Näherung (4.3.6.2.5) oder aus der Exzentrizität (57)."""

    NAEHERUNG = "naeherung"
    EXZENTRIZITAET = "exzentrizitaet"

    @property
    def beschriftung(self) -> str:
        return (T("Näherung nach 4.3.6.2.5") if self is KeArt.NAEHERUNG
                else T("aus der Exzentrizität, Gleichung (57)"))

    @property
    def eingaben(self) -> Tuple[str, ...]:
        return ("e_x", "e_y") if self is KeArt.EXZENTRIZITAET else ()


def wirksame_stufe(flaeche: GestuetzteFlaeche, stufe: Naeherungsstufe) -> Naeherungsstufe:
    """
    Die Stufe, mit der gerechnet wird: Stufe 2 braucht die Momente im
    Stützstreifen -- wo 4.3.6.4.7 keine nennt, an Wänden, rechnet sie wie
    Stufe 1.
    """
    return Naeherungsstufe.EINS if stufe is Naeherungsstufe.ZWEI and not flaeche.momente else stufe


def eingaben_fuer(flaeche: GestuetzteFlaeche, stufe: Naeherungsstufe, ke: KeArt) -> Tuple[str, ...]:
    """
    Die Kurznamen, die der Nachweis liest: die Masse der gestützten Fläche,
    was die wirksame Stufe liest und was k_e liest -- je ohne Doppel.
    """
    return tuple(dict.fromkeys((*VOR_DEN_MASSEN, *flaeche.masse, *NACH_DEN_MASSEN,
                                *wirksame_stufe(flaeche, stufe).eingaben, *ke.eingaben)))


def statische_hoehen(h: float, c: float, phi: Mapping[Richtung, float],
                     aussen: Richtung) -> Dict[Richtung, float]:
    """
    Die statischen Höhen der beiden Lagen der Zugbewehrung (SIA 262:2025,
    4.3.6.2.1): die äussere liegt c und ihren halben Durchmesser tief, die
    innere dazu um den ganzen der äusseren -- in der Einheit, die alle Längen
    teilen. Die Herleitung schreibt die Formeln dazu
    (:meth:`.nachweis.Durchstanzen._statische_hoehe`); die Beschreibung
    prüft mit denselben Zahlen, dass d über null liegt
    (:meth:`opencivil.projekt.durchstanzen.DurchstanzEintrag.regeln`).
    """
    return {r: h - c - (0.0 if r is aussen else phi[aussen]) - phi[r] / 2.0 for r in Richtung}


def mittlere_hoehe(lagen: Mapping[Richtung, float]) -> float:
    """d, das Mittel der statischen Höhen der beiden Lagen (4.3.6.2.1)."""
    return (lagen[Richtung.X] + lagen[Richtung.Y]) / 2.0


# ===========================================================================
# Die Vorgaben
# ===========================================================================


def _platte(plattenart: Plattenart) -> Tuple[Feld, ...]:
    """Was c meint, hängt an der Art: bei der Bodenplatte zieht die Unterseite."""
    return (
        Feld("h", "h", MM, T("Plattendicke"), 0, schritt=10),
        Feld("c", "c_{nom}", MM, T("Überdeckung der Zugbewehrung {plattenart.zugseite}",
                                   plattenart=plattenart), 0,
             beschriftung=T("Überdeckung {plattenart.zugseite}", plattenart=plattenart), schritt=5),
        Feld("D_max", "D_{max}", MM, T("Grösstkorndurchmesser"), 0, beschriftung=T("Grösstkorn")),
    )


def _durchstanzbewehrung(plattenart: Plattenart, system: Durchstanzsystem) -> Tuple[Feld, ...]:
    """c_v misst von der Druckseite bis zur Verankerung -- den Köpfen der Anker, den Bügeln."""
    regeln = system.regeln
    return (
        Feld("c_v", "c_v", MM, T("Abstand der Verankerung der Durchstanzbewehrung von der "
                                 "Druckseite, {plattenart.druckseite}", plattenart=plattenart), 0,
             beschriftung=T("{verankerung} von {seite}", verankerung=regeln.VERANKERUNG,
                            seite=plattenart.druckseite), schritt=5,
             hinweis=T("gemessen ab ihrer Oberfläche (SIA 262:2025, Figur 26); über d_v/6 tragen "
                       "die {regeln.ELEMENT} 30 % weniger (5.5.3.11)", regeln=regeln)),
    )


def _einwirkung(plattenart: Plattenart) -> Tuple[Feld, ...]:
    """Was im Nachweisschnitt abgezogen wird, hängt an der Art (4.3.6.2.6)."""
    return (
        Feld("V_d", "V_d", KN, T("Bemessungswert der Auflagerkraft"), 1,
             beschriftung=T("Auflagerkraft"), schritt=10),
        Feld("q_d", "q_d", KN_PRO_M2, T("Flächenlast im Nachweisschnitt: {plattenart.last}",
                                        plattenart=plattenart), 1,
             beschriftung=plattenart.last,
             hinweis=T("Bemessungswert, abgezogen innerhalb des Nachweisschnitts")),
    )


#: Die Vorgaben des Durchstanzens, je Kasten der Herleitung und Gruppe der
#: Maske (:mod:`opencivil.core.vorgaben`). Welche davon eine Stelle liest,
#: sagt :func:`eingaben_fuer`: die Masse ihrer Lage und Form, die Felder ihrer
#: Näherungsstufe, die Exzentrizität für Stufe 2 oder k_e.
VORGABEN = (
    Gruppe(T("Platte"), _platte, nach=("plattenart",)),
    Gruppe(T("Biegebewehrung"), lambda: (
        Feld("phi_x", r"\varnothing_x", MM, T("Stabdurchmesser in x"), 0, schritt=2),
        Feld("s_x", "s_x", MM, T("Stababstand in x"), 0, schritt=10),
        Feld("phi_y", r"\varnothing_y", MM, T("Stabdurchmesser in y"), 0, schritt=2),
        Feld("s_y", "s_y", MM, T("Stababstand in y"), 0, schritt=10),
    )),
    Gruppe(T("Gestützte Fläche"), lambda: (
        Feld("b_x", "b_x", MM, T("Abmessung der Stütze in x"), 0, beschriftung=T("Abmessung in x"),
             schritt=10),
        Feld("b_y", "b_y", MM, T("Abmessung der Stütze in y"), 0, beschriftung=T("Abmessung in y"),
             schritt=10),
        Feld("D", "D", MM, T("Durchmesser der Stütze"), 0, beschriftung=T("Durchmesser"),
             schritt=10),
        Feld("t", "t", MM, T("Dicke der Wand"), 0, beschriftung=T("Wanddicke"), schritt=10),
        Feld("a_x", "a_x", MM, T("Abstand vom linken Plattenrand"), 0,
             beschriftung=T("Abstand vom linken Rand"), schritt=10),
        Feld("a_y", "a_y", MM, T("Abstand vom unteren Plattenrand"), 0,
             beschriftung=T("Abstand vom unteren Rand"), schritt=10),
    )),
    Gruppe(T("Plattenrotation"), lambda: (
        Feld("r_sx", "r_{sx}", M, T("Abstand zum Momentennullpunkt in x"), 2,
             beschriftung=T("Momentennullpunkt in x"), schritt=0.1),
        Feld("r_sy", "r_{sy}", M, T("Abstand zum Momentennullpunkt in y"), 2,
             beschriftung=T("Momentennullpunkt in y"), schritt=0.1),
        Feld("m_sdx", "m_{sd,x}", KNM_PRO_M, T("Mittleres Moment im Stützstreifen, x"), 1,
             beschriftung=T("Moment im Stützstreifen in x"), schritt=5),
        Feld("m_sdy", "m_{sd,y}", KNM_PRO_M, T("Mittleres Moment im Stützstreifen, y"), 1,
             beschriftung=T("Moment im Stützstreifen in y"), schritt=5),
        Feld("l_x", "l_x", M, T("Spannweite in x"), 2, schritt=0.1),
        Feld("l_y", "l_y", M, T("Spannweite in y"), 2, schritt=0.1),
    )),
    Gruppe(T("Einwirkung"), _einwirkung, nach=("plattenart",)),
    Gruppe(T("Exzentrizität der Auflagerkraft"), lambda: (
        Feld("e_x", "e_x", MM, T("Exzentrizität der Auflagerkraft in x"), 0, beschriftung=T("in x"),
             schritt=10),
        Feld("e_y", "e_y", MM, T("Exzentrizität der Auflagerkraft in y"), 0, beschriftung=T("in y"),
             schritt=10),
    )),
    Gruppe(T("Durchstanzbewehrung"), _durchstanzbewehrung, nach=("plattenart", "system")),
)


@dataclass
class Durchstanzstelle(Rechenobjekt):
    """
    Platte, gestützte Fläche, Bewehrung und Einwirkung eines Durchstanznachweises
    -- als Vorgaben im Rechenwerk. Die Masse der gestützten Fläche, die für die
    Form und die Lage nicht gelten, gehen nicht ein: eine Rundstütze hat kein
    b_x, eine Innenstütze keinen Randabstand.
    """

    WAS = T("Durchstanzstelle")

    name: str
    praefix: str
    plattenart: Plattenart
    system: Durchstanzsystem
    """Woraus die Durchstanzbewehrung besteht, wo es eine braucht."""

    beton: Baustoff
    stahl: Baustoff
    """Der Stahl der Biegebewehrung."""

    h: Groesse
    c: Groesse
    """Die Überdeckung auf der Zugseite."""

    c_v: Groesse
    """
    Der Abstand der Verankerung der Durchstanzbewehrung von der Oberfläche
    der Druckseite (SIA 262:2025, Figur 26) -- bei ancoPLUS bis zu den Köpfen,
    bei Bügeln bis zu ihrer Biegung um die Bewehrung.
    """

    D_max: Groesse
    phi_x: Groesse
    s_x: Groesse
    phi_y: Groesse
    s_y: Groesse
    aussen: Richtung
    """Welche Lage der Zugbewehrung aussen liegt, näher am Rand."""

    flaeche: GestuetzteFlaeche
    b_x: Groesse
    b_y: Groesse
    D: Groesse
    t: Groesse
    """Die Dicke der Wand -- an Wandende und Wandecke."""

    a_x: Groesse
    """Der Abstand der Stütze vom linken Plattenrand -- nur an der Ecke."""

    a_y: Groesse
    """Der Abstand der Stütze vom unteren Plattenrand -- am Rand und an der Ecke."""

    l_x: Groesse
    l_y: Groesse
    stufe: Naeherungsstufe
    r_sx: Groesse
    r_sy: Groesse
    m_sdx: Groesse
    m_sdy: Groesse
    """``r_s`` und ``m_sd`` von Hand -- nur in Näherungsstufe 3."""

    V_d: Groesse
    q_d: Groesse
    """Die Flächenlast, die im Nachweisschnitt abgezogen wird (4.3.6.2.6)."""

    ke: KeArt
    e_x: Groesse
    e_y: Groesse
    """Die Exzentrizität der Auflagerkraft gegenüber der Stützenachse."""

    aussparungen: Sequence[Sequence[Punkt]] = ()
    """Je Aussparung ihre Ecken, in m."""

    bereiche: Sequence[Plattenbereich] = ()
    """Die Bereiche der Platte mit eigener Dicke (:mod:`.bereiche`)."""

    definitionen: Dict[str, WertDef] = field(default_factory=dict, init=False)
    berechnungen: List[Berechnung] = field(default_factory=list, init=False)
    anker: Baustoff = field(init=False)
    """Der Stahl der Durchstanzbewehrung -- siehe Dateikopf."""

    def __post_init__(self) -> None:
        self.id = self.praefix
        self.aussparungen = tuple(tuple(map(tuple, a)) for a in self.aussparungen)
        self.bereiche = tuple(self.bereiche)
        regeln = self.system.regeln
        self.anker = betonstahl(regeln.STAHL, name=f"{regeln.NAME}, {regeln.STAHL}",
                                praefix=ANKERSTAHL.format(self.system.value), symbol_index="sw")
        self._aufbauen()

    @property
    def baustoffe(self) -> Tuple[Baustoff, ...]:
        """Der Stahl der Durchstanzbewehrung -- Beton und Biegebewehrung meldet das Projekt an."""
        return (self.anker,)

    @property
    def abschnitt(self) -> Abschnitt:
        return Abschnitt(T("Durchstanzen: {name}", name=self.name), self.id, thema=T("Durchstanzen"))

    def eingaben(self) -> Tuple[str, ...]:
        """Die Kurznamen, die der Nachweis liest -- siehe :func:`eingaben_fuer`."""
        return eingaben_fuer(self.flaeche, self.stufe, self.ke)

    def _aufbauen(self) -> None:
        # Je Gruppe ein Kasten in der Herleitung, mit den Feldern, die der Nachweis liest.
        gelesen = self.eingaben()
        for gruppe in VORGABEN:
            for f in gruppe.fuer(self):
                if f.kurz in gelesen:
                    d, vorgabe = f.vorgabe(self.id, self.abschnitt, gruppe.titel,
                                           getattr(self, f.kurz))
                    self.definitionen[f.kurz] = d
                    self.berechnungen.append(vorgabe)
