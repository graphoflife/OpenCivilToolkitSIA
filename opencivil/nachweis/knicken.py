"""
opencivil/nachweis/knicken.py -- Nachweis am verformten System.

VERANTWORTUNG:
Prueft je Knickfall, ob sich unter der Druckkraft ueberhaupt eine
Gleichgewichtslage einstellt -- und wenn ja, ob der Querschnitt das dabei
entstehende Moment aufnimmt.

DAS VERFAHREN::

    alpha_i = min[ max(0.01/sqrt(l); 1/300) ; 1/200 ]      Schiefstellung
    e_0d    = max( d/30 ; alpha_i * l_cr/2 )               ungewollte Ausmitte
    e_1d    = |M_Ed,1 / N_Ed|                              gewollte Ausmitte
    e_2d    = |chi| * l_cr^2 / pi^2                        Ausmitte 2. Ordnung

    wiederhole:
        M_ziel = |N| * (e_0d + e_1d + e_2d)
        (eps_m, chi) = Gleichgewicht zu (N, M_ziel)
        e_2d neu aus chi
    bis M_ziel sich nicht mehr aendert

Die Kruemmung haengt am Moment, das Moment an der Ausmitte und die Ausmitte
wieder an der Kruemmung. Es gibt dafuer keine geschlossene Loesung; gesucht
wird der Fixpunkt. Laeuft die Folge ein, gibt es eine Gleichgewichtslage.
Waechst sie, kippt das System -- und zwar nicht wegen einer ueberschrittenen
Spannung, sondern weil es gar kein Gleichgewicht gibt. Genau das ist Knicken.

DER ERFUELLUNGSGRAD IST EIN VERHAELTNIS VON NORMALKRAEFTEN::

    N_Rd = groesste Druckkraft, die der Stab noch traegt
    alpha_eff = N_Rd / |N_Ed|

Gesucht wird ``N_Rd`` durch Halbieren: zu jeder Probekraft laeuft das
Verfahren oben, und getragen ist sie, wenn die Folge einlaeuft *und* der
Querschnitt das dabei entstehende Moment aufnimmt. Die gewollte Ausmitte
``e_1d`` bleibt dabei fest -- sie ist eine Eigenschaft des Systems, nicht der
Last; ``M_Ed,1`` waechst also mit. ``e_0d`` ist rein geometrisch und aendert
sich ohnehin nicht.

Ueber ``M_Rd`` zu vergleichen waere das naechstliegende gewesen und ist
trotzdem falsch: beim Knicken gibt es Faelle, in denen gar kein Moment mehr
herauskommt, weil die Folge davonlaeuft. Dann steht da kein Widerstand,
sondern nichts -- und ein Nachweis ohne Zahl sagt nicht, wie weit er daneben
liegt. Die Normalkraft dagegen hat immer einen Grenzwert.

ZWEI WAHLEN:
Womit gerechnet wird, waehlt das Kapitel zweimal (:class:`Rechenwahl`):

* **Verformung (e_2d)** -- die Gesetze des Loesers, der zu jedem Moment die
  Kruemmung sucht. Immer praezise ohne Vereinfachung, gewaehlt werden
  Kriechzahl und Werte (Vorgabe Bemessungswerte); die Kriechzahl weicht den
  Beton auf, und ein weicher Beton verformt sich mehr. Den Spannungsblock
  gibt es hier nicht mehr (:data:`~opencivil.nachweis.rechenwahl.VERFORMUNGSARTEN`,
  Benutzer, 2026-10-15): mit ihm hat das Moment ueber der Kruemmung flache
  Stuecke, und die Ausmitte ist nahe der Grenzkraft nicht eindeutig.
* **Widerstand (N_Rd)** -- die Resistenzlinie, die sagt, ob der Querschnitt
  das Moment am verformten System aufnimmt. Vorgabe die
  0.85·x-Vereinfachung mit Bemessungswerten. Waehlt das Kapitel dasselbe wie
  die Tragsicherheit, ist es deren Linie; sonst baut es eine eigene, mit
  eigener Herleitung (:class:`~opencivil.nachweis.biegung_normalkraft.Linienquelle`).

Die Handrechnung steht bei keiner der beiden zur Wahl
(:data:`~opencivil.nachweis.rechenwahl.FASERARTEN`): beim Knicken zaehlt
die Normalkraft genau, Ebene fuer Ebene, und ein Polygon aus Eckpunkten
waere hier nur eine schlechtere Vereinfachung. Bis 2026-10-12 war sie die
Vorgabe des Widerstands.

NUR IN X-RICHTUNG:
Ein Knicknachweis braucht eine Knicklaenge, und die gehoert zu einer
Tragrichtung. Gerechnet wird darum nur mit der Bewehrung in x -- in y waere
die Breite der Platte die Laenge, und die ist keine Stuetze.

DER LOESER:
Die Iteration und die Suche nach N_Rd folgen sich in hunderten Ebenen mit
wenig verschiedenen Schnittgroessen. Gesucht werden sie darum mit Illinois,
von der zuletzt gefundenen Ebene aus
(:class:`~opencivil.nachweis.querschnittsloeser.Faserloeser` mit
:data:`~opencivil.core.suche.ILLINOIS`):
an den Pruefprojekten ein Drittel der Faserdurchlaeufe, dieselben
Grenzkraefte auf 0.01 kN. Wo ein Gesetz springt, halbiert der Loeser wie
vorher -- dort ist die Ebene nicht eindeutig; die Verformung rechnet seit
2026-10-15 ohnehin nur noch praezise.

DAS VERFAHREN GEHOERT KEINEM QUERSCHNITT:
Die Iteration und die Suche nach ``N_Rd`` brauchen vom Stab nur dreierlei:
die Ebene zu N und M, den Momentenwiderstand bei N und die statische Hoehe
(:class:`Knickstab`). Sie stehen darum in :class:`Knickverfahren`; die
Platte (:class:`Knicken`) und der gezeichnete Querschnitt
(:class:`~opencivil.nachweis.qa_knicken.KnickenQA`) sagen, woher die drei
kommen.

WAS IN DIE MITSCHRIFT GEHOERT:
Die Iteration Durchlauf fuer Durchlauf -- sie *ist* hier das Verfahren und
nicht bloss eine Nullstellensuche, die man auch anders haette machen koennen.
Dazu die Probe, dass die gefundene Dehnungsebene genau diese Schnittgroessen
erzeugt, und die Suche nach ``N_Rd`` als Verfahren beschrieben: von der
laeuft nur das Ergebnis mit, sonst stuenden vierzig Iterationstabellen da.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field, replace
from typing import Callable, List, Optional, Sequence

from opencivil.core.berechnung import Ausfuehrung, Befundbezug, Eingabebezug, Eingaben
from opencivil.core.nachweis import (
    UNBESCHRAENKT, Fallausgang, NachweisUrteil, Teilnachweis, Vergleich, grade_je_fall,
)
from opencivil.core.einheiten import KN, KNM, M, Groesse
from opencivil.core.latex import Mathe, angabe, bedingung
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.suche import ILLINOIS, Suche
from opencivil.core.wert import Wert, kennung_aus
from opencivil.nachweis.biegung_normalkraft import Linienquelle
from opencivil.nachweis.querschnittsloeser import (
    Faserloeser, protokoll_verfahren, protokoll_wirksamer_modul,
)
from opencivil.nachweis.rechenwahl import (
    Betonkennwerte, betonbezuege, gesetze, lagenbezuege, protokoll_gesetze,
    protokoll_rechenwahl, stahllagen,
)
from opencivil.querschnitt.gesetzwahl import Rechenart, Rechenarten, Rechenwahl
from opencivil.nachweis.resistenzlinie import SCHRITTE, SCHRITTE_SUCHE, Widerstandslinie
from opencivil.querschnitt.platte import Richtung

#: Wo der Nachweis am verformten System steht -- fuer ihn als Ganzes und
#: fuer den Erfuellungsgrad jedes Falls.
REFERENZ = "SIA 262:2025, 4.3.7"

#: Die Kriechzahl der Verformung, wo nichts anderes gewählt ist (Benutzer,
#: 2026-12-03): SIA 262:2025, 4.3.7.2 verlangt das Kriechen beim Druckglied.
#: Bis dahin galt φ = 0, auf der unsicheren Seite. Was zum Kriechen gilt,
#: sagt die Herleitung immer (:data:`KRIECHEN`).
KRIECHZAHL = 2.0

#: Die Vorgaben der beiden Wahlen -- siehe Dateikopf.
VERFORMUNG = Rechenwahl(kriechzahl=KRIECHZAHL, arten=Rechenarten.alle(Rechenart.PARABEL))
WIDERSTAND = Rechenwahl(arten=Rechenarten.alle(Rechenart.BLOCK))

#: Was hinter dem Fragezeichen des Kapitels «Knicken» steht, bei Platte und
#: Querschnittsanalyse gleich; jedes Bauteil fuegt seine Zeilen an
#: (``katalog.knicken.hilfe``). Die Vorgaben nennt sie aus :data:`VERFORMUNG`
#: und :data:`WIDERSTAND`. Bis 2026-12-11 stand sie in web/js/nachweise.js
#: und schrieb sie ab.
HILFE = {
    "zeilen": [
        ["Weg", T("verformtes System: e_0d + e_1d + e_2d, iteriert über die Krümmung")],
        ["N_Rd", T("grösste Druckkraft mit Gleichgewichtslage")],
        [T("Verformung"), T("e_2d immer {VERFORMUNG.arten.vorgabe.kurz}; φ und Werte nach Wahl, "
                         "Vorgabe {VERFORMUNG.saetze.vorgabe.mit_kennwerten}",
                         VERFORMUNG=VERFORMUNG)],
        [T("Widerstand"), T("Rechenwahl für N_Rd(M_Ed = N_Ed·e_tot), ohne Handrechnung; Vorgabe "
                         "{WIDERSTAND.arten.vorgabe.kurz}, {WIDERSTAND.saetze.vorgabe.kurz}",
                         WIDERSTAND=WIDERSTAND)],
        ["φ", T("je Wahl, nur {Rechenart.PARABEL.kurz} → E_c,eff = E_cd / (1 + φ) in der "
                 "Verformung, E_cm / (1 + φ) im Widerstand", Rechenart=Rechenart)],
    ],
    "formel": "α_eff = N_Rd / |N_Ed|",
}

#: Groesste Zahl an Durchlaeufen der Ausmitten-Iteration.
DURCHLAEUFE = 40

#: Wann die Iteration als eingelaufen gilt -- Aenderung des Moments.
SCHRANKE = 1e-4

#: Durchlaeufe der Halbierung, die N_Rd sucht. Das Fenster ist so breit wie
#: die getragene Kraft selbst; 14 Schritte bringen es auf deren
#: Sechzehntausendstel, bei 2000 kN also auf ein Zehntel Kilonewton. Jeder
#: weitere Schritt kostet eine vollstaendige Ausmitten-Iteration und aendert
#: nichts mehr an der Zahl, die in der Tabelle steht.
HALBIERUNGEN = 14

#: Wie weit die Suche nach oben gehen darf, als Vielfaches von |N_Ed|. Wer
#: einen Stab mit alpha_eff > 64 baut, hat kein Knickproblem.
OBERGRENZE = 64.0

#: Riegel der Schiefstellung, SIA 262:2025, 4.1.3.2.3, (17).
ALPHA_UNTEN = 1.0 / 300.0
ALPHA_OBEN = 1.0 / 200.0

def verformungswahl(wahl: Rechenwahl) -> Rechenwahl:
    """
    Die Wahl der Verformung, mit ``E_cd = E_cm / gamma_cE``: ein Druckglied
    mit Einfluessen 2. Ordnung verformt sich mit dem Bemessungswert des
    Moduls (SIA 262:2025, 4.2.1.17, Regelwert gamma_cE = 1.2). Bis 2026-11-14
    rechnete es mit ``E_cm``, also 20 % zu steif.
    """
    return replace(wahl, modul="E_cd")


#: Was beim Knicken zum Kriechen dasteht -- immer, mit oder ohne (Benutzer,
#: 2026-12-03: Vorgabe φ = 2, «aber mit Hinweis so oder so»). Dieselben Sätze
#: in der Herleitung (:meth:`Knickverfahren.protokoll_kriechen`) und grau im
#: Fenster des Knickens (``katalog.knicken.kriechen``). SIA 262:2025, 4.3.7.2,
#: 3.1.2.5.1 und 3.1.2.6.2 am Scan geprüft.
KRIECHEN = {
    "ohne": (T("Ohne Kriechen gerechnet, φ = 0: SIA 262:2025, 4.3.7.2 verlangt beim Druckglied "
               "Kriechen und Schwinden – φ = 0 heisst, die Last wirkt nur kurz.")),
    "mit": (T("Die Kriechzahl φ ist eine Annahme, Vorgabe {KRIECHZAHL:g}: sie hängt von Feuchte, "
              "Abmessungen, Betonfestigkeit und dem Alter bei Belastung ab (SIA 262:2025, "
              "3.1.2.5.1; 3.1.2.6.2, (13)) – prüfen, ob sie zum Bauteil passt. Das Schwinden "
              "rechnet das Werkzeug nicht.", KRIECHZAHL=KRIECHZAHL)),
}


def kriechsatz(kriechzahl: float) -> str:
    """Der Satz zum Kriechen beim Knicken, je nachdem, ob es angesetzt ist."""
    return KRIECHEN["mit" if kriechzahl > 0.0 else "ohne"]


#: Warum die Wahl der Verformung zaehlt -- fuer jeden Knicknachweis derselbe Satz.
VERFORMUNG_NACH_WAHL = (
    T("Die Verformung rechnet präzise, mit der Parabel und mit dem Bemessungswert des "
      "Elastizitätsmoduls E_cd = E_cm/γ_cE: für Druckglieder mit Einflüssen 2. Ordnung nennt SIA "
      "262:2025, 4.2.1.17 als Regelwert γ_cE = 1.2. Kriechzahl und Werte wählt das Kapitel. Das "
      "Kriechen weicht den Beton auf: er verformt sich mehr, die Ausmitte zweiter Ordnung wächst,"
      " und der Stab knickt früher – φ = 0 läge dann auf der unsicheren Seite. Im Bereich der "
      "Gebrauchslasten unterscheidet sich die Parabel kaum vom linearen Gesetz, in der Nähe der "
      "Grenzlast erheblich, und genau dort entscheidet sich, ob es noch eine Gleichgewichtslage "
      "gibt. Den Spannungsblock gibt es hier nicht: mit ihm trüge auf flachen Stücken jede "
      "Krümmung dasselbe Moment, und die Ausmitte wäre nicht eindeutig.")
)


@dataclass(frozen=True)
class Knickfall:
    """Eine zu pruefende Kombination aus Druckkraft und Moment 1. Ordnung."""

    name: str
    N_Ed: Groesse
    """Druck negativ -- wie ueberall in diesem Werkzeug."""

    M_Ed_1: Groesse
    laenge: Groesse
    knicklaenge: Groesse

    @property
    def kennung(self) -> str:
        return kennung_aus(self.name)


@dataclass(frozen=True)
class Durchlauf:
    """Ein Schritt der Ausmitten-Iteration -- eine Zeile der Mitschrift."""

    nummer: int
    e_2d_vorher: float
    """Ausmitte, mit der dieser Durchlauf begonnen hat -- im ersten null."""

    M_ziel: float
    """Moment am verformten System, aus ``e_2d_vorher``."""

    chi: float
    """Kruemmung im Gleichgewicht dazu. ``nan``, wenn es keine gibt."""

    e_2d: float
    """Ausmitte, die aus ``chi`` folgt -- der Start des naechsten Durchlaufs."""


@dataclass
class Gleichgewicht:
    """Was bei einer Probekraft herauskommt."""

    traegt: bool = False
    stabil: bool = False
    """Ob die Ausmitten-Iteration eingelaufen ist."""

    e_2d: float = 0.0
    M_ges: float = 0.0
    M_Rd: float = 0.0
    eps_m: float = 0.0
    chi: float = 0.0
    N_int: float = 0.0
    M_int: float = 0.0
    schritte: List[Durchlauf] = field(default_factory=list)


@dataclass
class Knickergebnis(Fallausgang):
    """
    Alle Zwischenwerte eines Knickfalls. Sein Ausgang: |N_Ed| gegen N_Rd --
    ohne Druck gibt es nichts zu begrenzen.
    """

    fall: Knickfall
    alpha_i: float = 0.0
    d: float = 0.0
    """Statische Hoehe der untersten x-Lage, in m -- fuer die Mindestausmitte."""

    e_0d: float = 0.0
    e_1d: float = 0.0
    e_2d: float = 0.0
    M_ges: float = 0.0
    """Moment am verformten System, in Nm."""

    eps_m: float = 0.0
    chi: float = 0.0
    N_int: float = 0.0
    M_int: float = 0.0
    stabil: bool = False
    M_Rd: float = 0.0
    """Momentenwiderstand bei dieser Normalkraft, in Nm."""

    N_Rd: float = 0.0
    """Groesste Druckkraft mit Gleichgewicht, als Betrag in N."""

    M_bei_N_Rd: float = 0.0
    """
    Das Moment am verformten System bei ``N_Rd``, in Nm.

    Dort liegt der Stab an seiner Grenze, also ist es zugleich sein
    Momentenwiderstand bei dieser Normalkraft -- der Punkt sitzt damit auf
    der Interaktionslinie. Im M-N-Diagramm ist das der Widerstandspunkt des
    Knicknachweises.
    """

    schritte: List[Durchlauf] = field(default_factory=list)
    """Die Ausmitten-Iteration bei N_Ed -- Zeile fuer Zeile."""

    hinweis: str = ""


@dataclass
class Knickbefund:
    """
    Was der Knicknachweis festhaelt: die Linie seines Widerstands, je Fall
    die Zwischenwerte und den Loeser -- wer nachrechnen will, was bei einer
    anderen Druckkraft herauskaeme, braucht denselben. Steht nach dem Lauf in
    der Loesung, nicht am Nachweis.
    """

    linie: Widerstandslinie
    """
    Die Linie des Widerstands: die eigene, oder mit derselben Wahl die der
    Tragsicherheit -- dasselbe Objekt, einmal gerechnet.
    """

    loeser: Faserloeser
    ergebnisse: List[Knickergebnis] = field(default_factory=list)


def schiefstellung(laenge: float) -> float:
    """``alpha_i = min[ max(0.01/sqrt(l); 1/300) ; 1/200 ]``, ``l`` in m."""
    if laenge <= 0.0:
        return ALPHA_OBEN
    return min(max(0.01 / math.sqrt(laenge), ALPHA_UNTEN), ALPHA_OBEN)


@dataclass(frozen=True)
class Knickstab:
    """Was das Verfahren vom Stab wissen muss -- siehe Dateikopf."""

    loeser: Faserloeser
    """Die Ebene zu einer Normalkraft und einem Moment, fuer die Verformung."""

    moment_bei: Callable[[float, bool], Optional[float]]
    """
    Der Momentenwiderstand bei der Druckkraft ``N`` (Betrag) -- auf der
    Seite des positiven Moments oder der anderen. ``None``, wo es keinen gibt.
    """

    d: float
    """Die statische Hoehe in m, fuer die Mindestausmitte."""


class Knickverfahren(Teilnachweis):
    """
    Nachweis am verformten System, je Knickfall -- das Verfahren, ohne zu
    sagen, woher der Stab kommt (:class:`Knickstab`).

    Der Nachweis ist erfüllt, wenn die Ausmitten-Iteration einläuft **und**
    der Querschnitt das Moment zweiter Ordnung aufnimmt.
    """

    THEMA = T("Knicken")
    ART = "K"

    def protokoll_kriechen(self, p: Protokoll) -> None:
        """Was zum Kriechen gilt -- als Annahme, ob es angesetzt ist oder nicht."""
        p.annahme(kriechsatz(self.verformung.kriechzahl))

    def __init__(self, bauteil, faelle: Sequence[Knickfall], *, verformung: Rechenwahl,
                 widerstand: Rechenwahl, schnell: bool, bezuege: Sequence[Eingabebezug],
                 befunde: Sequence[Befundbezug] = ()) -> None:
        """
        Was jeder Knicknachweis beim Anlegen tut, an der Platte wie am
        gezeichneten Querschnitt -- ``bauteil`` gibt Kennung, Name und
        Abschnitt: die Faelle pruefen, die Verformung mit ``E_cd`` rechnen
        lassen (:func:`verformungswahl`) und je Fall einen Erfuellungsgrad
        anlegen. Bis 2026-11-21 schrieb jeder der beiden das selbst ab.
        """
        if not faelle:
            raise ValueError(T("Der Knicknachweis braucht mindestens einen Fall."))
        self.faelle = list(faelle)
        self.verformung = verformungswahl(verformung)
        self.widerstand = widerstand
        self.schnell = schnell
        """
        Ob die Suche nach N_Rd uebersprungen wird.

        Sie kostet rund fuenfzehn vollstaendige Ausmitten-Iterationen und ist
        damit das Teuerste im ganzen Werkzeug. Fuer das *Urteil* ist sie
        entbehrlich: ``N_Rd >= |N_Ed|`` gilt genau dann, wenn der Querschnitt
        bei ``N_Ed`` das Moment zweiter Ordnung aufnimmt -- erfuellt oder
        nicht kommt also gleich heraus. Nur die Zahl daneben ist eine andere,
        naemlich das Verhaeltnis der Momente statt der Kraefte.

        Eingeschaltet wird das vom Bewehrungswerkzeug, das hunderte Male
        rechnet und nur wissen muss, ob es aufgeht.
        """
        basis = f"{bauteil.id}.nachweis.knicken"
        self.d_ausnutzung = grade_je_fall(basis, self.faelle, "eff,K", T("Erfüllungsgrad Knicken"),
                                          REFERENZ)
        super().__init__(basis, ausgaben=list(self.d_ausnutzung.values()), bezuege=bezuege,
                         befunde=befunde, titel=T("Knicknachweis – {bauteil.name}", bauteil=bauteil),
                         referenz=REFERENZ, abschnitt=bauteil.abschnitt)

    # -- Was das Bauteil sagt -----------------------------------------------

    def _m_rd_symbol(self, erg: "Knickergebnis") -> str:
        """Das Zeichen des Momentenwiderstands bei N_Ed in der Herleitung."""
        return f"M_{{{self.widerstand.index}}}(N_{{Ed}})"

    def _falltitel(self, fall: Knickfall) -> str:
        return T("Knicken – {fall.name}", fall=fall)

    # -- Rechnen ------------------------------------------------------------

    def _einen_fall(self, stab: Knickstab, fall: Knickfall) -> Knickergebnis:
        erg = Knickergebnis(fall=fall)
        N_Ed = fall.N_Ed.si
        l_cr = fall.knicklaenge.si

        if N_Ed >= 0.0:
            erg.ausgang = UNBESCHRAENKT
            erg.begruendung = T("N_Ed ≥ 0, kein Druck → kein Knicknachweis.")
            return erg

        # Die statische Hoehe -- daraus die Mindestausmitte.
        erg.d = stab.d
        erg.alpha_i = schiefstellung(fall.laenge.si)
        erg.e_0d = max(erg.d / 30.0, erg.alpha_i * l_cr / 2.0)
        # Die gewollte Ausmitte ist eine Eigenschaft des Systems und bleibt
        # bei der Suche nach N_Rd fest -- M_Ed,1 waechst mit der Last.
        erg.e_1d = abs(fall.M_Ed_1.si / N_Ed)

        bei_N_Ed = self._gleichgewicht(stab, abs(N_Ed), erg, l_cr)
        erg.schritte = bei_N_Ed.schritte
        erg.stabil = bei_N_Ed.stabil
        erg.e_2d = bei_N_Ed.e_2d
        erg.M_ges = bei_N_Ed.M_ges
        erg.M_Rd = bei_N_Ed.M_Rd
        erg.eps_m, erg.chi = bei_N_Ed.eps_m, bei_N_Ed.chi
        erg.N_int, erg.M_int = bei_N_Ed.N_int, bei_N_Ed.M_int

        if self.schnell:
            # Dasselbe Ja oder Nein, nur ohne die Suche: getragen ist N_Ed
            # genau dann, wenn M_Rd fuer M_Ed,II reicht.
            verhaeltnis = (bei_N_Ed.M_Rd / abs(bei_N_Ed.M_ges)
                           if bei_N_Ed.stabil and bei_N_Ed.M_ges else 0.0)
            erg.N_Rd = abs(N_Ed) * verhaeltnis
            erg.M_bei_N_Rd = bei_N_Ed.M_Rd
        else:
            erg.N_Rd = self._grenzkraft(stab, abs(N_Ed), erg, l_cr,
                                        traegt=bei_N_Ed.traegt)
            # Bei N_Rd steht der Stab an seiner Grenze: das Moment am
            # verformten System *ist* dort der Widerstand.
            grenze = self._gleichgewicht(stab, erg.N_Rd, erg, l_cr)
            erg.M_bei_N_Rd = abs(grenze.M_ges) if grenze.stabil else grenze.M_Rd
        # Getragen ist N_Ed genau dann, wenn N_Rd mindestens so gross ist: die
        # Suche beginnt bei N_Ed, oben, wenn es traegt, sonst darunter.
        erg.ausgang = Vergleich(self._n_ed(erg), self._n_rd(erg))
        erg.begruendung = self._begruendung(erg, bei_N_Ed)
        if not bei_N_Ed.stabil:
            erg.hinweis = (
                T("N_Ed = {fall_n_ed_formatiert_kn} kN: keine Gleichgewichtslage → knickt. "
                  "N_{self.widerstand.index} = grösste Druckkraft, bei der der Stab steht.",
                  fall_n_ed_formatiert_kn=fall.N_Ed.formatiert(1, KN), self=self))
        return erg

    def _begruendung(self, erg: Knickergebnis, gg: Gleichgewicht) -> str:
        idx = self.widerstand.index
        grenze = (f"N_{idx} = {erg.N_Rd / 1e3:.1f} kN "
                  f"{'≥' if erg.erfuellt else '<'} "
                  f"|N_Ed| = {abs(erg.fall.N_Ed.si) / 1e3:.1f} kN.")
        if not gg.stabil:
            return T("Ausmitte läuft nicht ein → knickt. {grenze}", grenze=grenze)
        return (T("Stabil nach {len_gg_schritte} Durchläufen: e_0d + e_1d + e_2d = {erg_e_0d:.1f}"
                  " + {erg_e_1d:.1f} + {erg_e_2d:.1f} mm → M_Ed,II = {erg_m_ges:.1f} kNm, M_{idx}"
                  " = {erg_m_rd:.1f} kNm. {grenze}",
                  len_gg_schritte=len(gg.schritte), erg_e_0d=erg.e_0d * 1000.0, erg_e_1d=erg.e_1d *
                  1000.0, erg_e_2d=erg.e_2d * 1000.0, erg_m_ges=erg.M_ges /
                  1000.0, idx=idx, erg_m_rd=erg.M_Rd / 1000.0, grenze=grenze))

    # -- Gleichgewicht bei einer Probekraft ---------------------------------

    def _gleichgewicht(self, stab: Knickstab, N: float, erg: Knickergebnis,
                       l_cr: float) -> Gleichgewicht:
        """
        Die Ausmitten-Iteration bei der Druckkraft ``N`` (Betrag).

        Getragen ist ``N``, wenn die Folge einlaeuft **und** der Querschnitt
        das Moment am verformten System aufnimmt. Beides gehoert zusammen: ein
        Stab, der kippt, ist so wenig nachgewiesen wie einer, dessen
        Querschnitt aufreisst.
        """
        gg = Gleichgewicht()
        e_2d = 0.0
        vorher: Optional[float] = None
        for nummer in range(1, DURCHLAEUFE + 1):
            M_ziel = N * (erg.e_0d + erg.e_1d + e_2d)
            ebene = stab.loeser.loese(N_Ed=-N, M_Ed=M_ziel)
            if not ebene.konvergiert:
                # Kein Gleichgewicht zu dieser Ausmitte: der Querschnitt
                # nimmt das Moment nicht mehr auf, die Folge waechst weiter.
                gg.schritte.append(
                    Durchlauf(nummer, e_2d, M_ziel, float("nan"), float("nan")))
                return gg
            neu = abs(ebene.chi) * l_cr * l_cr / (math.pi ** 2)
            gg.schritte.append(Durchlauf(nummer, e_2d, M_ziel, ebene.chi, neu))
            e_2d = neu
            eingelaufen = vorher is not None and abs(M_ziel - vorher) <= (
                SCHRANKE * max(abs(M_ziel), 1.0))
            if eingelaufen:
                gg.stabil = True
                gg.e_2d, gg.M_ges = e_2d, M_ziel
                gg.eps_m, gg.chi = ebene.eps_m, ebene.chi
                gg.N_int, gg.M_int = ebene.N_int, ebene.M_int
                break
            vorher = M_ziel
        else:
            return gg

        # Der Querschnitt muss das Moment am verformten System aufnehmen.
        gg.M_Rd = stab.moment_bei(N, gg.M_ges >= 0) or 0.0
        gg.traegt = gg.M_Rd >= abs(gg.M_ges)
        return gg

    def _grenzkraft(self, stab: Knickstab, N_Ed: float, erg: Knickergebnis,
                    l_cr: float, *, traegt: bool) -> float:
        """
        Die groesste getragene Druckkraft, durch Halbieren.

        Bei ``N = 0`` traegt der Stab immer: mit der Last verschwindet auch
        das Moment, denn ``e_1d`` ist fest. Das ist die untere Schranke, die
        das Halbieren braucht -- sie muss nicht gesucht werden.
        """
        def traegt_bei(N: float) -> bool:
            return self._gleichgewicht(stab, N, erg, l_cr).traegt

        if traegt:
            # Oben suchen: verdoppeln, bis es nicht mehr traegt.
            unten, oben = N_Ed, N_Ed * 2.0
            while oben <= N_Ed * OBERGRENZE and traegt_bei(oben):
                unten, oben = oben, oben * 2.0
            if oben > N_Ed * OBERGRENZE:
                # So weit ueber der Last, dass die Zahl nichts mehr aussagt.
                return unten
        else:
            unten, oben = 0.0, N_Ed

        for _ in range(HALBIERUNGEN):
            mitte = 0.5 * (unten + oben)
            if traegt_bei(mitte):
                unten = mitte
            else:
                oben = mitte
        return unten

    def _faelle(self, p: Protokoll, stab: Callable[[Knickfall], Knickstab], *,
                befund: Optional[Knickbefund] = None) -> Ausfuehrung:
        """Je Fall der Nachweis am Stab, den ``stab`` fuer ihn gibt -- samt Herleitung."""
        def ein_teil(fall: Knickfall) -> Knickergebnis:
            erg = self._einen_fall(stab(fall), fall)
            self._protokoll_fall(p, erg)
            return erg

        return self.je_teil(p, self.faelle, ein_teil, befund=befund)

    def urteil_des_teils(self, fall: Knickfall, erg: Knickergebnis) -> NachweisUrteil:
        return self.urteil(self.grad_des_teils(fall), self.teilname(fall), erg.ausgang,
                           erg.begruendung, hinweis=erg.hinweis)

    def _n_ed(self, erg: Knickergebnis) -> Wert:
        """
        Die Druckkraft -- die Einwirkung in Tabelle und Herleitung.

        Verglichen werden Normalkraefte: N_Rd ist die groesste Druckkraft, die
        noch eine Gleichgewichtslage hat. Das Moment zweiter Ordnung steht in
        der Herleitung -- in der Tabelle waere es die Groesse, die beim Knicken
        gerade verschwindet. Beide als Betrag: ein Widerstand mit umgekehrtem
        Vorzeichen neben seiner Einwirkung liest sich wie ein Fehler.
        """
        return Zwischenwerte(f"{self.id}.{erg.fall.kennung}").kraft(
            "N_Ed", "N_{Ed}", abs(erg.fall.N_Ed.si), T("Einwirkung"))

    def _n_rd(self, erg: Knickergebnis) -> Wert:
        """Die Grenzkraft -- der Widerstand in Tabelle und Herleitung."""
        return Zwischenwerte(f"{self.id}.{erg.fall.kennung}").kraft(
            "N_Rd", f"N_{{{self.widerstand.index},K}}", erg.N_Rd, T("Widerstand"))

    # -- Mitschrift ---------------------------------------------------------

    def _protokoll_verfahren(self, p: Protokoll) -> None:
        """Was jeder Knicknachweis vorweg schreibt: das Verfahren und seine Ausmitten."""
        p.titel(T("Knicken"))
        p.erklaerung(
            T("Nachgewiesen wird am verformten System. Die Ausmitte zweiter Ordnung hängt von der"
              " Krümmung ab, die Krümmung vom Moment und das Moment wieder von der Ausmitte – "
              "also wird die Folge so lange durchlaufen, bis sie einläuft. Läuft sie nicht ein, "
              "gibt es keine Gleichgewichtslage: das System knickt.")
        )
        p.erklaerung(
            T("Der Erfüllungsgrad ist ein Verhältnis von Normalkräften: N_Rd ist die grösste "
              "Druckkraft, unter der der Stab noch steht. Über Momente zu vergleichen ginge nur, "
              "solange es ein Gleichgewicht gibt – beim Knicken ist gerade das der Fall, der "
              "fehlt.")
        )
        p.ansatz(
            r"\alpha_i = \min\left[\max\left(\frac{0.01}{\sqrt{l}};\ "
            rf"\frac{{1}}{{300}}\right);\ \frac{{1}}{{200}}\right] \qquad "
            r"e_{0d} = \max\left(\frac{d}{30};\ "
            r"\frac{\alpha_i \cdot l_{cr}}{2}\right)",
            titel=T("Ungewollte Ausmitte – allgemein"),
            referenz="SIA 262:2025, 4.1.3.2.3, (17); 4.3.7.5, (75)")
        p.ansatz(
            r"e_{1d} = \left|\frac{M_{Ed,1}}{N_{Ed}}\right| \qquad "
            r"e_{2d} = \left|\chi\right| \cdot \frac{l_{cr}^{2}}{\pi^{2}} "
            r"\qquad M_{Ed,II} = \left|N_{Ed}\right| \cdot "
            r"\left(e_{0d} + e_{1d} + e_{2d}\right)",
            titel=T("Gewollte Ausmitte und Ausmitte 2. Ordnung – allgemein"),
            referenz="SIA 262:2025, 4.3.7.6, (76); 4.3.7.7, (77); 4.3.7.12, (81); "
                     "4.3.7.3, (73); 4.3.7.4, (74)")

    def _protokoll_fall(self, p: Protokoll, erg: Knickergebnis) -> None:
        fall = erg.fall
        p.titel(self._falltitel(fall), ebene=3)
        p.gleichung(
            rf"N_{{Ed}} = {fall.N_Ed.als_latex(1, KN)} \qquad "
            rf"M_{{Ed,1}} = {fall.M_Ed_1.als_latex(1, KNM)} \qquad "
            rf"l = {fall.laenge.als_latex(2)} \qquad "
            rf"l_{{cr}} = {fall.knicklaenge.als_latex(2)}",
            titel=T("Einwirkung und System"))

        if fall.N_Ed.si >= 0.0:
            p.text(erg.begruendung)
            return

        werte = Zwischenwerte(f"{self.id}.{fall.kennung}")
        # Empirisch: die Norm setzt die Hoehe des Druckglieds in Metern ein.
        alpha_i = werte.zahl("alpha_i", r"\alpha_i", erg.alpha_i, stellen=5)
        p.formel(alpha_i,
                 r"\min\left[\max\left(\frac{0.01}{\sqrt{@l}};\ \frac{1}{300}\right);\ "
                 r"\frac{1}{200}\right]",
                 {"l": werte.wert("l", "l", fall.laenge, 2)},
                 titel=T("Schiefstellung"), referenz="SIA 262:2025, 4.1.3.2.3, (17)",
                 empirisch={"l": M})
        p.formel(werte.laenge("e_0d", "e_{0d}", erg.e_0d),
                 r"\max\left(\frac{@d}{30};\ \frac{@alpha_i \cdot @l_cr}{2}\right)",
                 {"d": werte.laenge("d", "d", erg.d), "alpha_i": alpha_i,
                  "l_cr": werte.wert("l_cr", "l_{cr}", fall.knicklaenge, 2)},
                 titel=T("Ungewollte Ausmitte"), referenz="SIA 262:2025, 4.3.7.5, (75)")
        p.formel(werte.laenge("e_1d", "e_{1d}", erg.e_1d),
                 r"\left|\frac{@M_Ed_1}{@N_Ed}\right|",
                 {"M_Ed_1": werte.moment("M_Ed_1", "M_{Ed,1}", fall.M_Ed_1.si),
                  "N_Ed": werte.kraft("N_Ed", "N_{Ed}", fall.N_Ed.si)},
                 titel=T("Gewollte Ausmitte"), referenz="SIA 262:2025, 4.3.7.6, (76)")

        self._protokoll_iteration(p, erg)

        if not erg.stabil:
            p.text(T("Folge läuft nicht ein → keine Gleichgewichtslage unter dieser Druckkraft."))
        else:
            p.gleichung(
                r" \qquad ".join([
                    angabe(werte.dehnung("eps_m", r"\varepsilon_m", erg.eps_m, stellen=4)),
                    angabe(werte.kruemmung("chi", r"\chi", erg.chi)),
                    angabe(werte.kraft("N_int", "N_{int}", erg.N_int)) + r" \;\checkmark",
                    angabe(werte.moment("M_int", "M_{int}", erg.M_int)) + r" \;\checkmark",
                ]),
                titel=T("Probe: die gefundene Ebene erzeugt die Schnittgrössen"))
            p.gleichung(
                bedingung(angabe(werte.moment("M_Rd", self._m_rd_symbol(erg), erg.M_Rd)),
                          r"\ge",
                          angabe(werte.moment("M_II", "M_{Ed,II}", abs(erg.M_ges))),
                          erg.M_Rd >= abs(erg.M_ges)),
                titel=T("Querschnitt am verformten System"))

        self._protokoll_grenzkraft(p, erg)

    def _protokoll_iteration(self, p: Protokoll, erg: Knickergebnis) -> None:
        """
        Die Ausmitten-Iteration, Durchlauf fuer Durchlauf.

        Anders als bei den Nullstellensuchen im Faserloeser steht sie hier
        vollstaendig da: sie ist nicht ein Weg zum Ergebnis, sondern das
        Verfahren selbst. Dass die Folge einlaeuft, *ist* die Aussage des
        Nachweises -- und das sieht man nur, wenn man die Folge sieht.
        """
        N = abs(erg.fall.N_Ed.si)
        p.ansatz(
            r"e_{2d}^{(k)} = \left|\chi^{(k)}\right| \cdot "
            r"\frac{l_{cr}^{2}}{\pi^{2}} \qquad "
            r"M_{Ed,II}^{(k)} = \left|N_{Ed}\right| \cdot \left(e_{0d} + "
            r"e_{1d} + e_{2d}^{(k-1)}\right)",
            titel=T("Das Verfahren"),
            referenz="SIA 262:2025, 4.3.7.2; 4.3.7.3, (73); 4.3.7.4, (74); 4.3.7.7, (77); "
                     "4.3.7.12, (81)",
            name="Iteration der Ausmitte 2. Ordnung")
        p.erklaerung(
            T("Zu jedem Moment wird die Dehnungsebene gesucht, die es im Gleichgewicht hält; aus "
              "deren Krümmung folgt die nächste Ausmitte. Begonnen wird mit e_2d = 0, also ohne "
              "Verformung.")
        )
        zeilen = []
        for s in erg.schritte:
            gibts = s.chi == s.chi   # nan ist mit sich selbst nicht gleich
            zeilen.append([
                Mathe(str(s.nummer)),
                Mathe(f"{s.e_2d_vorher * 1e3:.2f}"),
                Mathe(f"{s.M_ziel / 1e3:.2f}"),
                Mathe(f"{s.chi:.5f}") if gibts else T("kein Gleichgewicht"),
                Mathe(f"{s.e_2d * 1e3:.2f}") if gibts else "–",
            ])
        p.tabelle(
            kopf=[Mathe("k"), Mathe(r"e_{2d}^{(k-1)}\ [\mathrm{mm}]"),
                  Mathe(r"M_{Ed,II}^{(k)}\ [\mathrm{kNm}]"),
                  Mathe(r"\chi^{(k)}\ [\mathrm{m}^{-1}]"),
                  Mathe(r"e_{2d}^{(k)}\ [\mathrm{mm}]")],
            zeilen=zeilen,
            titel=T("Ausmitten-Iteration bei N_Ed = {n:.1f} kN", n=N / 1000.0),
            ausrichtung="rrrrr",
        )

    def _protokoll_grenzkraft(self, p: Protokoll, erg: Knickergebnis) -> None:
        """
        Der Erfuellungsgrad -- und wie N_Rd gefunden wurde.

        Von der Halbierung steht nur das Verfahren da. Jede Probekraft zieht
        eine eigene Ausmitten-Iteration nach sich; die alle abzudrucken hiesse,
        dreissig Tabellen fuer eine einzige Zahl zu zeigen.
        """
        p.erklaerung(
            T("Gesucht wird die grösste Druckkraft mit Gleichgewichtslage. Die gewollte Ausmitte "
              "e_1d bleibt dabei fest – sie gehört zum System und nicht zur Last, M_Ed,1 wächst "
              "also mit. Bei N = 0 trägt der Stab immer; von dort aus wird das Fenster halbiert, "
              "bis getragene und nicht getragene Kraft zusammenfallen.")
        )
        # In der Herleitung mit Betragsstrichen: darueber steht N_Ed mit Vorzeichen.
        v = erg.ausgang.benannt(einwirkung=Zwischenwerte(f"{self.id}.{erg.fall.kennung}").kraft(
            "N_Ed_betrag", r"\left|N_{Ed}\right|", erg.ausgang.einwirkung.groesse.si))
        p.gleichung(bedingung(angabe(v.widerstand), r"\ge", angabe(v.einwirkung), v.erfuellt),
                    titel=T("Grenzkraft des Stabes"))
        v.zeile(p, self.d_ausnutzung[erg.fall.name])


class Knicken(Knickverfahren):
    """
    Nachweis am verformten System, je Knickfall -- an der Platte, nur in
    x-Richtung: die Iteration rechnet mit ihrem Loeser, der Widerstand kommt
    aus ihrer Resistenzlinie.
    """

    def __init__(
        self,
        querschnitt,
        faelle: Sequence[Knickfall],
        mn_nachweis,
        *,
        verformung: Rechenwahl = VERFORMUNG,
        widerstand: Rechenwahl = WIDERSTAND,
        schnell: bool = False,
    ) -> None:
        self.posten = querschnitt.posten_in_richtung(Richtung.X)
        if not self.posten:
            raise ValueError(
                T("Querschnitt '{querschnitt.name}': ohne Bewehrung in x-Richtung ist kein "
                  "Knicknachweis möglich.", querschnitt=querschnitt))

        self.querschnitt = querschnitt
        self.richtung = Richtung.X
        self.mn = mn_nachweis
        self.linienquelle = Linienquelle(widerstand, mn_nachweis, querschnitt, self.posten,
                                         self.richtung)
        """Woher das Knicken die Resistenzlinie seines Widerstands nimmt."""
        bezuege = self.linienquelle.bezuege([
            Eingabebezug("h", querschnitt.id_von("h")),
            Eingabebezug("b", querschnitt.id_breite(self.richtung)),
        ] + betonbezuege(verformung.satz(querschnitt.beton), querschnitt.beton,
                         modul=verformungswahl(verformung).modul)
            + lagenbezuege(self.posten, verformung))
        super().__init__(querschnitt, faelle, verformung=verformung, widerstand=widerstand,
                         schnell=schnell, bezuege=bezuege, befunde=self.linienquelle.befunde)

    def _m_rd_symbol(self, erg: "Knickergebnis") -> str:
        return f"M_{{{self.widerstand.index},x}}(N_{{Ed}})"

    @staticmethod
    def stab(loeser: Faserloeser, linie: Widerstandslinie) -> Knickstab:
        """
        Die Platte als Stab: ihr Loeser, ihre Resistenzlinie und die statische
        Hoehe der untersten x-Lage. Aus dem Befund wieder zu bauen, wer
        nachrechnen will (``befund.loeser``, ``befund.linie``).
        """
        return Knickstab(
            loeser=loeser, moment_bei=lambda N, positiv: linie.moment_bei(-N, positiv=positiv),
            d=max(l.z for l in loeser.lagen))

    # -- Rechnen ------------------------------------------------------------

    def pruefe(self, e: Eingaben, p: Protokoll):
        h = e.g("h").si
        b = e.g("b").si
        wahl = self.verformung
        w = Betonkennwerte.aus_eingaben(e, wahl, self.querschnitt.beton)

        # Jede Lage mit ihrem Stahl; das Fenster reicht im Zug bis zur
        # kleinsten Bruchdehnung der Lagen, an beiden Raendern.
        lagen = stahllagen(self.posten, wahl, e.si_nach_id())
        # Kriechen weicht den Beton auf; das Gesetz rechnet mit dem wirksamen
        # Modul aus E_cd. eps_c1d und eps_c2d bleiben, wie die Norm sie angibt.
        g = gesetze(wahl, w)
        # Gesucht mit Illinois, von der zuletzt gefundenen Ebene aus: die
        # Iteration und die Suche nach N_Rd folgen sich in hunderten Ebenen
        # mit wenig verschiedenen Schnittgroessen.
        loeser = g.loeser(h=h, b=b, lagen=lagen, suche=ILLINOIS)

        self._protokoll_ansatz(p, e, eps_c2d=w.eps_c2d,
                               verdraengt=g.verdraengt, suche=loeser.suche)
        # Schnell rechnet die eigene Linie mit den Schritten der Suche, wie die
        # der Tragsicherheit: sonst zahlte die Bewehrungssuche fuer jede Platte
        # mit Knickfall eine ganze genaue Linie, seit die Handrechnung hier
        # nicht mehr zur Wahl steht.
        linie = self.linienquelle.linie(
            e, p, basis=f"{self.id}.widerstand", vorsatz=T("Widerstand"),
            wahltitel=T("Rechenwahl – Widerstand (N_Rd)"), wenn_geteilt=self._protokoll_geteilt,
            schritte=SCHRITTE_SUCHE if self.schnell else SCHRITTE)
        stab = self.stab(loeser, linie)
        return self._faelle(p, lambda _: stab, befund=Knickbefund(linie=linie, loeser=loeser))

    # -- Mitschrift ---------------------------------------------------------

    def _protokoll_geteilt(self, p: Protokoll) -> None:
        """Mit der Linie der Tragsicherheit: was das Knicken waehlt und woher sein Widerstand kommt."""
        p.titel(T("Widerstand"), ebene=3)
        protokoll_rechenwahl(p, self.widerstand, f"{self.id}.widerstand",
                             self.querschnitt.baustoffe, titel=T("Rechenwahl – Widerstand (N_Rd)"))
        p.text(T("Dieselbe Wahl wie die Tragsicherheit: der Momentenwiderstand bei der Druckkraft"
                 " kommt aus deren Resistenzlinie."))

    def _protokoll_ansatz(self, p: Protokoll, e: Eingaben, *, eps_c2d: float,
                          verdraengt: bool, suche: Suche) -> None:
        self._protokoll_verfahren(p)
        p.titel(T("Verformung"), ebene=3)
        wahl, basis = self.verformung, f"{self.id}.verformung"
        beton = self.querschnitt.beton
        phi = protokoll_rechenwahl(p, wahl, basis, self.querschnitt.baustoffe,
                                   titel=T("Rechenwahl – Verformung (e_2d)"))
        if wahl.arten.mit_kriechzahl:
            protokoll_wirksamer_modul(p, e[wahl.modul], phi, basis,
                                      titel=T("Steifigkeit des Betons"),
                                      nachsatz=rf"\qquad {angabe(e[wahl.satz(beton).beton])}")
        protokoll_gesetze(p, wahl, e, basis, titel=T("Werkstoffgesetze der Verformung"),
                          beton=beton, posten=self.posten)
        p.erklaerung(VERFORMUNG_NACH_WAHL)
        self.protokoll_kriechen(p)
        p.titel(T("Wie die Dehnungsebene gefunden wird"), ebene=3)
        protokoll_verfahren(p, eps_c2d=eps_c2d, verdraengt=verdraengt, suche=suche)
        p.erklaerung(
            T("Die Ausmitten-Iteration darüber steht dagegen vollständig da, Durchlauf für "
              "Durchlauf: sie ist das Verfahren selbst, und dass sie einläuft, ist die Aussage "
              "des Nachweises.")
        )
