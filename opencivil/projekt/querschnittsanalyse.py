"""
opencivil/projekt/querschnittsanalyse.py -- ein gezeichneter Querschnitt, wie die Oberflaeche ihn beschreibt.

VERANTWORTUNG:
Der :class:`QuerschnittsanalyseEintrag`: Knoten, Polygone mit Material,
Stahlprofile (:mod:`opencivil.projekt.profile`), Blechverbunddecken
(:mod:`opencivil.projekt.blechdecken`), Staebe und Stablinien,
Spannglieder (:mod:`opencivil.projekt.spannglieder`), Schubwaende,
Hilfslinien, die Schnitte und Faelle des Schubflusses
(:mod:`opencivil.projekt.schubfluss`), die Wahl der Werkstoffgesetze, die
Lastfaelle (:mod:`opencivil.projekt.qa_lastfaelle`), die Faelle von Knicken und Kippen bei Stahl und Holz
(:mod:`opencivil.projekt.stabilitaet`), beim Holz seine Feuchteklasse und die
Schalter der Nachweise -- als eine speicherbare
Datenklasse, wie die Platte in :mod:`opencivil.projekt.platte`. Dazu die
Vorlage einer frischen Analyse und ein Baukasten, der ohne Oberflaeche
zeichnet (:meth:`QuerschnittsanalyseEintrag.polygon` und folgende).

KNOTEN:
Die Elemente tragen keine eigenen Koordinaten, sie verweisen auf Knoten --
ein Polygon auf seine Ecken, ein Stab auf seine Lage, ein Profil auf seine
Mitte, eine Blechverbunddecke auf ihre Ecke links unten, eine Linie auf
Anfang und Ende. Wer einen Knoten verschiebt, verschiebt alles, was an ihm
haengt. Jedes Element hat eine Kennung, die nie wiederkommt
(:mod:`opencivil.projekt.netz`): K fuer Knoten, F fuer Flaechen, R fuer
Stahlprofile, B fuer Blechverbunddecken, S fuer Staebe, P fuer Spannglieder,
L fuer alle Linien, auch die Schnitte.

KOORDINATEN UND EINHEITEN:
y nach rechts, z nach oben, alles in Millimetern -- so, wie gezeichnet und
eingetippt wird. Schnittgroessen in kN und kNm. Umgerechnet wird beim Bauen.

VORZEICHEN DER LASTFAELLE:
Stehen bei den Faellen (:mod:`opencivil.projekt.qa_lastfaelle`).

WAS HIER NICHT GEPRUEFT WIRD:
Ob die Polygone sich ueberlappen, ob ein Stab im Beton liegt: das prueft der
Aufbau. Eine abgelegte Analyse mit einem verunglueckten Polygon soll sich
oeffnen und korrigieren lassen -- dasselbe Vorgehen wie bei den Abmessungen
der Platte (:meth:`QuerschnittEintrag.regeln`).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, ClassVar, Dict, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.sprache import T
from opencivil.querschnitt.gesetzwahl import Rechenart, Werkstoffsatz
from opencivil.nachweis.rechenwahl import FASERARTEN
from opencivil.querschnitt import vorlagen
from opencivil.querschnitt.zugseite import Zugseite
from opencivil.projekt.eintraege import (
    HAEUFIG_ANTEIL, QUASISTAENDIG_ANTEIL, Gebrauchsliste, Gebrauchswahl, JeMaterial, KnickEintrag,
    Querschnittsangaben, SpannungsfallEintrag, groesste_neigung, kleinste_neigung, knickspalten,
    spannungsfallnamen,
)
from opencivil.projekt.fallnamen import Fallnamen
from opencivil.core.einheiten import MM, N_PRO_MM2, M
from opencivil.material.holz import Feuchteklasse
from opencivil.projekt.felder import bereich, je_material, teil
from opencivil.projekt.meldung import ProjektFehler, ort_unter, ort_von
from opencivil.projekt.aus_system import AusSystemEintrag
from opencivil.projekt.blechdecken import BlechdeckeEintrag
from opencivil.projekt.netz import Netz, Ort, neue_kennung
from opencivil.projekt.profile import ProfilEintrag
from opencivil.projekt import qa_elemente
from opencivil.projekt.qa_elemente import (
    VORSILBEN, Elemente, FlaecheEintrag, HilfslinieEintrag, KnotenEintrag, SchubwandEintrag,
    StabEintrag, StablinieEintrag,
)
from opencivil.projekt.qa_lastfaelle import QAGebrauchsfallEintrag, QALastfallEintrag
from opencivil.projekt.schubfluss import SchnittEintrag, SchubflussfallEintrag
from opencivil.projekt.spannglieder import SpanngliedEintrag
from opencivil.projekt.stabilitaet import QAStabilitaetEintrag
from opencivil.stahlbau.stabilitaet import Knickkurve, Stabfall
from opencivil.stahlprofile import tabelle as profiltabelle
from opencivil.verbund import blechdecke as bd
from opencivil.verbund import duebel as vd

def _punkt(roh: Any, wo: str) -> List[float]:
    """Ein Punkt ``[y, z]`` -- zwei Zahlen, sonst ein Satz, was fehlt."""
    try:
        y, z = roh
        return [float(y), float(z)]
    except (TypeError, ValueError):
        raise ProjektFehler(T("ein Punkt muss aus zwei Zahlen bestehen, nicht {roh!r}.", roh=roh),
                            wo=wo) from None


# ===========================================================================
# Wahlen und Faelle, wie die Analyse sie fuehrt
# ===========================================================================


@dataclass
class QAGebrauchswahl(Gebrauchswahl):
    """Die Stahlspannungen am gezeichneten Querschnitt: nur ueber die Fasern, ohne Handrechnung."""

    rechenarten: Dict[str, Rechenart] = je_material(Rechenart.PARABEL, FASERARTEN)


@dataclass
class QAGebrauchsliste(Gebrauchsliste):
    """
    Die Lastfaelle einer Stahlspannung am gezeichneten Querschnitt: dieselbe
    Liste wie bei der Platte, mit N, M_y und M_z je Fall, abgeleitet aus den
    Lastfaellen der Tragsicherheit. Gerechnet wird ueber die Fasern -- eine
    Handrechnung gibt es hier nicht.
    """

    FALL = QAGebrauchsfallEintrag
    BAUTEIL = T("Querschnitt")

    faelle: List[QAGebrauchsfallEintrag] = field(default_factory=list)
    wahl: QAGebrauchswahl = teil(QAGebrauchswahl, heisst=T("Rechenwahl"))


@dataclass
class QAKnickEintrag(KnickEintrag):
    """
    Ein Knicknachweis des gezeichneten Querschnitts -- wie bei der Platte,
    dazu die Zugseite: die Seite, zu der sich der Stab biegt und die das
    Moment 1. Ordnung zieht (:class:`~opencivil.querschnitt.zugseite.Zugseite`).
    """

    richtung: Zugseite = Zugseite.UNTEN


# Die Spalten eines Knickfalls hier: das Moment zieht die gewaehlte Zugseite.
QAKnickEintrag.VORGABEN = knickspalten(richtung="", druck="negativ",
                                       moment=T("es zieht die gewählte Seite"))


@dataclass
class QASpannungsfallEintrag(SpannungsfallEintrag):
    """
    Eine Spannung-Dehnung-Analyse des gezeichneten Querschnitts -- dieselben
    Felder wie bei der Platte. Die Richtung ist hier die Zugseite: die Seite,
    die ein positives Moment zieht (:class:`~opencivil.querschnitt.zugseite.Zugseite`).
    """

    richtung: Zugseite = Zugseite.UNTEN


# ===========================================================================
# Die Analyse
# ===========================================================================


@dataclass
class QuerschnittsanalyseEintrag(Querschnittsangaben, JeMaterial):
    """
    Ein gezeichneter Querschnitt mit Bewehrung, Schubwaenden und Lastfaellen.
    Was er mit der Platte gleich angibt, steht in der Grundlage
    (:class:`~opencivil.projekt.eintraege.Querschnittsangaben`).
    """

    BEZEICHNUNG = T("Querschnittsanalyse")
    STAMM = T("Querschnitt")

    knoten: List[KnotenEintrag] = field(default_factory=list)
    flaechen: List[FlaecheEintrag] = field(default_factory=list)
    profile: List[ProfilEintrag] = field(default_factory=list)
    blechdecken: List[BlechdeckeEintrag] = field(default_factory=list)
    """Hoechstens eine: die Nachweise der Decke gelten ihr allein (:meth:`elemente`)."""

    staebe: List[StabEintrag] = field(default_factory=list)
    stablinien: List[StablinieEintrag] = field(default_factory=list)
    spannglieder: List[SpanngliedEintrag] = field(default_factory=list)
    schubwaende: List[SchubwandEintrag] = field(default_factory=list)
    hilfslinien: List[HilfslinieEintrag] = field(default_factory=list)
    schnitte: List[SchnittEintrag] = field(default_factory=list)
    """Die Schnitte des Schubflusses -- gerechnet wird mit ihnen nur er."""

    werkstoffsaetze: Dict[str, Werkstoffsatz] = je_material(Werkstoffsatz.BEMESSUNG)
    """
    Je Material die Werte der Tragsicherheit: Bemessungs- oder
    charakteristische -- das legt fest, wo die Plateaus liegen (``f_cd`` oder
    ``f_ck``, ``f_yd`` oder ``f_yk``). Duktilitaet und sproedes Versagen
    rechnen am selben Querschnitt.
    """

    rechenarten: Dict[str, Rechenart] = je_material(Rechenart.PARABEL, FASERARTEN)
    """
    Je Beton die Rechenart der Tragsicherheit: praezise mit der
    Parabel-Rechteck-Beziehung oder mit dem vereinfachten Spannungsblock
    0.85·x. Bis 2026-11-25 hiess das Feld ``betongesetze``, als einziges
    je Beton.
    """

    #: Die Tragsicherheit rechnet ohne Kriechen (:meth:`JeMaterial.wahl`).
    kriechzahl: ClassVar[float] = 0.0

    lastfaelle: List[QALastfallEintrag] = field(default_factory=list)

    einachsig: bool = False
    """
    Nur Biegung um y: die Nulllinie bleibt waagrecht, M_z und V_y zaehlen
    nicht, und Duktilitaet und sproedes Versagen gibt es nur in y. Torsion
    bleibt. Bei einem unsymmetrischen Querschnitt ist das eine Naeherung --
    dasselbe, was die Platte immer tut.
    """

    alpha_min: int = kleinste_neigung()
    alpha_max: int = groesste_neigung()
    """Die Grenzen der Druckfeldneigung in den Schubwaenden -- wie bei den Buegeln der Platte."""

    laengszugkraft: bool = False
    """
    Ob die Laengszugkraft aus Querkraft und Torsion in den M-N-Nachweis
    eingeht: das Druckfeld jeder Schubwand braucht in Laengsrichtung Zug.
    """

    quasistaendig: QAGebrauchsliste = teil(
        lambda: QAGebrauchsliste(anteil=QUASISTAENDIG_ANTEIL), heisst="Stahlspannung quasi-ständig")
    """Die quasi-staendigen Lastfaelle -- fuer die Rissbreite."""

    haeufig: QAGebrauchsliste = teil(lambda: QAGebrauchsliste(anteil=HAEUFIG_ANTEIL),
                                     heisst="Fliessen häufig")
    """Die haeufigen Lastfaelle -- gegen das Fliessen, bei erhoehter und hoher Anforderung."""

    knickfaelle: List[QAKnickEintrag] = field(default_factory=list)
    """Knicknachweise, je in einer Richtung; leer heisst: keiner."""

    stabilitaetsfaelle: List[QAStabilitaetEintrag] = field(default_factory=list)
    """Knicken und Kippen eines Stabs aus Stahl (SIA 263) oder Holz (SIA 265); leer: keiner."""

    knickkurve_y: Knickkurve = Knickkurve.PROFIL
    knickkurve_z: Knickkurve = Knickkurve.PROFIL
    """
    Die Knickspannungskurven um y und um z: die, die Figur 7 dem Profil
    zuweist -- nur fuer einen Querschnitt aus einem einzigen Profil -- oder
    eine gewaehlte. Sie gelten fuer alle Faelle: die Kurve gehoert zum
    Querschnitt, nicht zum Fall.
    """

    feuchteklasse: Feuchteklasse = Feuchteklasse.EINS
    """
    Beim Holz: wie feucht es im Bauwerk ist (SIA 265:2012, 3.2.1.2) -- einmal
    fuer die ganze Analyse. Ihr η_w mindert jeden Nachweis; die
    Spannung-Dehnung-Analysen rechnen ohne (nach Vorgabe, nicht
    nachgeschlagen).
    """

    verduebelung: vd.Verduebelung = vd.Verduebelung.VOLL
    """
    Im Verbund: ob Stahl und Beton voll verduebelt angenommen sind oder mit
    Kopfbolzenduebeln gerechnet wird (:mod:`opencivil.verbund.duebel`) --
    der Duebel einmal fuer die ganze Analyse, seine Zahl je Lastfall.
    """

    duebel_d: float = bereich(19.0, heisst=T("Durchmesser d"), einheit=MM, ab=vd.D_AB, bis=vd.D_BIS,
                              bis_feld="duebel_h", bis_faktor=1.0 / vd.LAENGE_IN_D)
    """Der Schaftdurchmesser der Kopfbolzenduebel in mm -- hoechstens ein Viertel ihrer Laenge."""

    duebel_h: float = bereich(100.0, heisst=T("Länge h_D"), einheit=MM, ueber=0.0)
    duebel_f_u: float = bereich(vd.F_U_VORGABE, heisst=T("Zugfestigkeit f_u"), einheit=N_PRO_MM2,
                                ueber=0.0)
    """Ueber 500 N/mm² zaehlt sie in (31) mit 500 -- die Zahl bleibt, wie eingegeben."""

    stuetze_kriechzahl: float = bereich(0.0, heisst=T("Kriechzahl φ"), ab=0.0)
    """
    Im Verbund: ``φ(t,t_0)`` des Betons fuer die Verbundstuetze (SIA 264:2014,
    (19)) -- einmal fuer die Analyse, der staendige Anteil je Fall. Null
    rechnet ohne Kriechen.
    """

    blech_m: Optional[float] = bereich(None, heisst=T("Beiwert m"), einheit=N_PRO_MM2, ueber=0.0)
    blech_k: Optional[float] = bereich(None, heisst="Beiwert k", einheit=N_PRO_MM2)
    """
    Bei einer Blechverbunddecke: ``m`` und ``k`` der m-k-Methode aus dem
    Datenblatt des Blechs (SIA 264:2014, (28)) -- ``k`` darf negativ sein.
    Leer: noch keine Zahl, der Laengsschub fehlt grau.
    """

    blech_L: Optional[float] = bereich(None, heisst=T("Spannweite L"), einheit=M, ueber=0.0)
    """Bei einer Blechverbunddecke: die Spannweite ihres Felds in m -- fuer (28) und ``L/d_p``."""

    blech_feld: bd.Feld = bd.Feld.EINFELD
    blech_last: bd.Belastung = bd.Belastung.GLEICHMAESSIG
    blech_a: Optional[float] = bereich(None, heisst=T("Abstand a"), einheit=M, ueber=0.0,
                                       bis_feld="blech_L", bis_faktor=0.5)
    """Mit zwei Einzellasten: ihr Abstand vom naechsten Auflager in m, hoechstens L/2."""

    @property
    def laengsschub(self) -> bd.Laengsschub:
        """Was der Laengsschub einer Blechverbunddecke ausser ihrem Querschnitt braucht."""
        return bd.Laengsschub(m=self.blech_m, k=self.blech_k, L=self.blech_L,
                              feld=self.blech_feld, last=self.blech_last, a=self.blech_a)

    spannungsfaelle: List[QASpannungsfallEintrag] = field(default_factory=list)
    """Die Spannung-Dehnung-Analysen -- kein Nachweis, ein Blick in den Querschnitt."""

    schubflussfaelle: List[SchubflussfallEintrag] = field(default_factory=list)
    """Die Lastfaelle des Schubflusses -- je Schnitt v und τ, kein Nachweis."""

    aus_system: AusSystemEintrag = teil(AusSystemEintrag, heisst="Aus dem Balkensystem")
    """Das Balkensystem, dessen massgebende Stellen weitere Lastfaelle sind -- oder keines."""

    def bezuege(self) -> List[str]:
        return self.aus_system.bezuege()

    @property
    def leer(self) -> bool:
        """
        Ob noch nichts gezeichnet ist, was traegt: keine Flaeche, kein Profil,
        keine Decke, kein Stab, keine Stablinie, kein Spannglied, keine Schubwand. Knoten
        und Hilfslinien allein sind Bauhilfen. So beginnt eine neue Analyse
        (Benutzer, 2026-10-19), und so gibt es nichts zu rechnen -- aber auch
        keinen Fehler.
        """
        return not (self.flaechen or self.profile or self.blechdecken or self.staebe
                    or self.stablinien or self.spannglieder or self.schubwaende)

    def elemente(self) -> Elemente:
        """Die Elemente mit Name und Kennung, Koordinaten in mm (:func:`.qa_elemente.elemente`)."""
        return qa_elemente.elemente(self)

    # -- Zeichnen ohne Oberflaeche -------------------------------------------

    def netz(self) -> Netz:
        """Die Knoten zum Weiterzeichnen: gleiche Koordinaten sind ein Knoten."""
        return Netz(self, neu=lambda kennung, y, z: KnotenEintrag(kennung, y, z))

    def _knoten(self, netz: Netz, ort: Ort) -> str:
        """Ein Knoten aus einem Punkt ``[y, z]`` -- oder die Kennung, wenn schon eine dasteht."""
        if isinstance(ort, str):
            return ort
        y, z = _punkt(ort, ort_von(self))
        return netz.an(y, z)

    def _kennung(self, liste: str) -> str:
        """
        Die naechste Kennung eines Elements der Liste ``liste``. Listen mit
        derselben Vorsilbe zaehlen gemeinsam: alle Linien, ob Bewehrung, Wand,
        Hilfslinie oder Schnitt (:data:`.qa_elemente.VORSILBEN`).
        """
        vorsilbe = VORSILBEN[liste]
        return neue_kennung(self, vorsilbe, (e.kennung for andere, v in VORSILBEN.items()
                                             if v == vorsilbe for e in getattr(self, andere)))

    def polygon(self, punkte: Sequence[Ort], material: str = "") -> FlaecheEintrag:
        """Ein Polygon aus Ecken ``[y, z]`` in mm; ohne Material eine Aussparung."""
        netz = self.netz()
        eintrag = FlaecheEintrag(kennung=self._kennung("flaechen"),
                                 knoten=[self._knoten(netz, p) for p in punkte],
                                 material=material)
        self.flaechen.append(eintrag)
        return eintrag

    def profil(self, y: float, z: float, profil: str, **felder: Any) -> ProfilEintrag:
        """
        Ein Stahlprofil, «HEB 300» oder aus Vollstahl «FL 100 x 10», die Mitte
        bei ``(y, z)``; die Felder wie :class:`ProfilEintrag`. Einen Namen, der
        nicht geht, sagt ein :class:`ProjektFehler` -- wie im Balkensystem.
        """
        try:
            profiltabelle.profil(profil)
        except KeyError as fehler:
            raise ProjektFehler(fehler.args[0]) from None
        eintrag = ProfilEintrag.aus_dict(
            {"kennung": self._kennung("profile"), "knoten": self._knoten(self.netz(), (y, z)),
             "profil": profil, **felder}, ort_unter(ort_von(self), "profile"))
        self.profile.append(eintrag)
        return eintrag

    def blechdecke(self, y: float, z: float, **felder: Any) -> BlechdeckeEintrag:
        """
        Eine Blechverbunddecke, die Ecke links unten bei ``(y, z)``; die
        Felder wie :class:`BlechdeckeEintrag`.
        """
        eintrag = BlechdeckeEintrag.aus_dict(
            {"kennung": self._kennung("blechdecken"), "knoten": self._knoten(self.netz(), (y, z)),
             **felder}, ort_unter(ort_von(self), "blechdecken"))
        self.blechdecken.append(eintrag)
        return eintrag

    def stab(self, y: float, z: float, **felder: Any) -> StabEintrag:
        """Ein einzelner Stab bei ``(y, z)`` -- ``durchmesser``, ``stahl``."""
        eintrag = StabEintrag.aus_dict(
            {"kennung": self._kennung("staebe"), "knoten": self._knoten(self.netz(), (y, z)),
             **felder}, ort_unter(ort_von(self), "staebe"))
        self.staebe.append(eintrag)
        return eintrag

    def spannglied(self, y: float, z: float, **felder: Any) -> SpanngliedEintrag:
        """Ein Spannglied bei ``(y, z)``; die Felder wie :class:`SpanngliedEintrag`."""
        eintrag = SpanngliedEintrag.aus_dict(
            {"kennung": self._kennung("spannglieder"), "knoten": self._knoten(self.netz(), (y, z)),
             **felder}, ort_unter(ort_von(self), "spannglieder"))
        self.spannglieder.append(eintrag)
        return eintrag

    def stablinie(self, von: Ort, bis: Ort, **felder: Any) -> StablinieEintrag:
        """Eine Stablinie; die Felder wie :class:`StablinieEintrag`."""
        netz = self.netz()
        eintrag = StablinieEintrag.aus_dict(
            {"kennung": self._kennung("stablinien"), "von": self._knoten(netz, von),
             "bis": self._knoten(netz, bis), **felder}, ort_unter(ort_von(self), "stablinien"))
        self.stablinien.append(eintrag)
        return eintrag

    def schubwand(self, von: Ort, bis: Ort, **felder: Any) -> SchubwandEintrag:
        """Eine Schubwand; die Felder wie :class:`SchubwandEintrag`."""
        netz = self.netz()
        eintrag = SchubwandEintrag.aus_dict(
            {"kennung": self._kennung("schubwaende"), "von": self._knoten(netz, von),
             "bis": self._knoten(netz, bis), **felder}, ort_unter(ort_von(self), "schubwaende"))
        self.schubwaende.append(eintrag)
        return eintrag

    def hilfslinie(self, von: Ort, bis: Ort) -> HilfslinieEintrag:
        """Eine Hilfslinie -- nur zum Konstruieren, gerechnet wird mit ihr nicht."""
        netz = self.netz()
        eintrag = HilfslinieEintrag(kennung=self._kennung("hilfslinien"),
                                    von=self._knoten(netz, von),
                                    bis=self._knoten(netz, bis))
        self.hilfslinien.append(eintrag)
        return eintrag

    def schnitt(self, von: Ort, bis: Ort, seite: str = "links") -> SchnittEintrag:
        """Ein Schnitt, der Pfeil ``links`` oder ``rechts`` von ihm, in seiner Richtung gesehen."""
        netz = self.netz()
        eintrag = SchnittEintrag.aus_dict(
            {"kennung": self._kennung("schnitte"), "von": self._knoten(netz, von),
             "bis": self._knoten(netz, bis), "seite": seite}, ort_unter(ort_von(self), "schnitte"))
        self.schnitte.append(eintrag)
        return eintrag

    def lage(self, kennung: str) -> Optional[Tuple[float, float]]:
        """Wo ein Knoten liegt, in mm -- ``None``, wenn es ihn nicht gibt."""
        return self.netz().lage(kennung)

    def vorlage_einsetzen(self, schluessel: str, *, material: str, stahl: str,
                          masse: Optional[Mapping[str, float]] = None,
                          bewehrung: bool = True,
                          schubwaende: bool = True,
                          stoffe: Optional[Mapping[str, str]] = None,
                          ursprung: Tuple[float, float] = (0.0, 0.0)) -> List[str]:
        """
        Setzt eine Vorlage ein (:mod:`opencivil.querschnitt.vorlagen`) mit
        ihren ``masse`` -- auch Ueberdeckung, Lagen und Buegel; was fehlt,
        nach Vorgabe. Passen die Masse nicht zueinander, ein ``ValueError``
        mit dem Grund. Eingesetzt wird wie mit :meth:`teile_einsetzen`.
        """
        teile = vorlagen.vorlage(schluessel).bauen(masse, bewehrung, schubwaende)
        return self.teile_einsetzen(teile, material=material, stahl=stahl, stoffe=stoffe,
                                    ursprung=ursprung)

    def teile_einsetzen(self, teile: vorlagen.Teile, *, material: str, stahl: str,
                        stoffe: Optional[Mapping[str, str]] = None,
                        ursprung: Tuple[float, float] = (0.0, 0.0)) -> List[str]:
        """
        Setzt die Teile einer Vorlage ein -- dazu, nicht anstatt: was schon
        gezeichnet ist, bleibt, und wo ein Punkt genau auf einem Knoten
        liegt, haengen sie an ihm. ``ursprung`` ist, wohin ihre Ecke unten
        links kommt; die Lagen auf einen Millionstel Millimeter wie im
        Zeichenfenster, damit die Summe keinen Rundungsrest behaelt. Gibt
        die Kennungen der neuen Elemente zurueck. ``material`` ist das der
        Flaechen -- Beton, Baustahl oder Holz --, ``stoffe`` je zweites
        Material das seine, sonst auch ``material`` (der Aufbeton einer
        Platte); ``stahl`` ist der der Bewehrung.
        """
        dy, dz = float(ursprung[0]), float(ursprung[1])

        def an(p: Sequence[float]) -> List[float]:
            return [round(p[0] + dy, 6), round(p[1] + dz, 6)]

        neu: List[str] = []
        for f in teile.polygone:
            stoff = "" if f["aussparung"] else (stoffe or {}).get(f["stoff"]) or material
            neu.append(self.polygon([an(p) for p in f["punkte"]], material=stoff).kennung)
        for s in teile.staebe:
            neu.append(self.stab(*an(s["lage"]), durchmesser=s["durchmesser"], stahl=stahl).kennung)
        for l in teile.stablinien:
            felder = {k: v for k, v in l.items() if k not in ("von", "bis")}
            neu.append(self.stablinie(an(l["von"]), an(l["bis"]), stahl=stahl, **felder).kennung)
        for w in teile.schubwaende:
            felder = {k: v for k, v in w.items() if k not in ("von", "bis")}
            neu.append(self.schubwand(an(w["von"]), an(w["bis"]), stahl=stahl, **felder).kennung)
        return neu

    def fallnamen(self) -> List[Fallnamen]:
        """Die Listen, deren Namen sich unterscheiden muessen -- wie bei der Platte."""
        return [
            Fallnamen.aus("lastfaelle", T("Lastfall"), self.lastfaelle),
            self.haeufig.namensliste("haeufig", self.lastfaelle, T("häufiger Lastfall")),
            self.quasistaendig.namensliste("quasistaendig", self.lastfaelle,
                                           T("quasi-ständiger Lastfall")),
            spannungsfallnamen(self.spannungsfaelle),
            Fallnamen.aus("knickfaelle", T("Knicknachweis"), self.knickfaelle),
            Fallnamen.aus("stabilitaetsfaelle", T("Stabilitätsnachweis"), self.stabilitaetsfaelle),
            Fallnamen.aus("schubflussfaelle", T("Lastfall des Schubflusses"),
                          self.schubflussfaelle),
        ]

    def lastfall(self, name: str, **werte: float) -> QALastfallEintrag:
        """Einen Lastfall anfuegen, ohne Oberflaeche -- kN und kNm."""
        eintrag = QALastfallEintrag.aus_dict({"name": name, **werte},
                                             ort_unter(ort_von(self), "lastfaelle"))
        self.lastfaelle.append(eintrag)
        return eintrag

    def knickfall(self, name: str, *, N_Ed: float, M_Ed_1: float = 0.0,
                  laenge: float = 3.0, knicklaenge: Optional[float] = None,
                  richtung: str = Zugseite.UNTEN.value) -> QAKnickEintrag:
        """Ein Knicknachweis -- N_Ed in kN (Druck negativ), Längen in m, die Zugseite."""
        eintrag = QAKnickEintrag.aus_dict(
            {"name": name, "N_Ed": N_Ed, "M_Ed_1": M_Ed_1, "laenge": laenge,
             "knicklaenge": laenge if knicklaenge is None else knicklaenge,
             "richtung": richtung}, ort_unter(ort_von(self), "knickfaelle"))
        self.knickfaelle.append(eintrag)
        return eintrag

    @property
    def knickkurven(self) -> Dict[str, Knickkurve]:
        """Die Wahl der Knickspannungskurven, je Achse."""
        return {"y": self.knickkurve_y, "z": self.knickkurve_z}

    def stabfaelle(self) -> List[Stabfall]:
        """Die eingeschalteten Faelle von Knicken und Kippen, in SI."""
        return [f.stabfall() for f in self.stabilitaetsfaelle if f.aktiv]

    def stabilitaetsfall(self, name: str, **werte: float) -> QAStabilitaetEintrag:
        """
        Ein Fall von Knicken und Kippen -- N_Ed in kN (Druck negativ), die
        Momente in kNm, die Laengen in m; die Felder wie
        :class:`QAStabilitaetEintrag`.
        """
        eintrag = QAStabilitaetEintrag.aus_dict({"name": name, **werte},
                                                ort_unter(ort_von(self), "stabilitaetsfaelle"))
        self.stabilitaetsfaelle.append(eintrag)
        return eintrag

    def spannungsfall(self, name: str, *, art: str = "schnittgroessen",
                      **felder: Any) -> QASpannungsfallEintrag:
        """
        Eine Spannung-Dehnung-Analyse -- Felder wie bei der Platte, die
        Richtung als Zugseite (``unten``, ``oben``, ``links``, ``rechts``).
        Gelesen wie aus einer Datei, also mit denselben Pruefungen.
        """
        eintrag = QASpannungsfallEintrag.aus_dict(
            {"name": name, "art": art, **felder}, ort_unter(ort_von(self), "spannungsfaelle"))
        self.spannungsfaelle.append(eintrag)
        return eintrag

    def schubflussfall(self, name: str, **felder: Any) -> SchubflussfallEintrag:
        """Ein Lastfall des Schubflusses -- N_Ed, V_z_Ed in kN, M_y_Ed in kNm, die Rechenwahl."""
        eintrag = SchubflussfallEintrag.aus_dict({"name": name, **felder},
                                                 ort_unter(ort_von(self), "schubflussfaelle"))
        self.schubflussfaelle.append(eintrag)
        return eintrag

    @classmethod
    def neu(cls, kennung: str = "", name: str = "", *,
            sprache: str = "de") -> "QuerschnittsanalyseEintrag":
        """
        Eine frische Analyse, wie der Benutzer sie angelegt bekommt: leer,
        nichts gezeichnet und kein Lastfall (Benutzer, 2026-10-19). Bis dahin
        kam sie als Rechteck 300 × 600 mm mit fuenf Staeben und einem
        Feldmoment; das Rechteck gibt es als Vorlage im Zeichenfenster.
        """
        return cls(kennung=kennung, name=name)
