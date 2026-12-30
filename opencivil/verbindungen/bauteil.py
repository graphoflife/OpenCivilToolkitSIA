"""
opencivil/verbindungen/bauteil.py -- eine Verbindung im Rechenwerk.

VERANTWORTUNG:
Was jede Verbindung gleich macht, welche Art sie auch ist: sie meldet ihre
Zahlen an und die Kennwerte ihrer Baustoffe, je Stoff unter seiner Rolle
(``f_y_blech``, ``f_v_d_holz``), und rechnet in einer Prozedur ihren Befund
(:class:`Verbindungsbefund`): die Form, die Bausteine der Nachweise
(:mod:`.bausteine`) und je Kombination, was in ihnen wirkt. Eine Art
(:mod:`.arten`) erbt und sagt, wie ihre Form daraus wird.

DIE FORM EINER ART:
Jede Art hat ihre eigene (:attr:`Verbindung.FORM`). Jede kann ``aus`` den
Wahlen und Zahlen entstehen, sich ``pruefen``, ihre ``zeichnung`` geben und sagen,
was an ihr ``nicht_geprueft`` ist -- so fragt sie, wer nur zeichnet.

EINHEITEN:
Die Vorgaben in den Einheiten ihrer Felder, sonst SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import (
    Any, Callable, ClassVar, Dict, List, Mapping, NamedTuple, Optional, Sequence, Tuple, Union,
)

from opencivil.core.berechnung import Ausfuehrung, Eingabebezug, Eingaben
from opencivil.core.einheiten import Groesse
from opencivil.core.latex import Zelle
from opencivil.core.protokoll import Abschnitt, Protokoll, Zwischenwerte
from opencivil.core.rechenobjekt import Bauteilprozedur, Rechenobjekt
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Gruppe
from opencivil.core.wert import kennung_aus
from opencivil.material.basis import Baustoff, Baustoffart
from opencivil.verbindungen.ankerplatte import Plattenkraefte
from opencivil.verbindungen.auflager import Auflager, Auflagerkraefte
from opencivil.verbindungen.bausteine import Bausteine, Wirkung
from opencivil.verbindungen.einspannung import Einspannwirkung
from opencivil.verbindungen.frei.bausteine import Freibausteine
from opencivil.verbindungen.frei.kraftweg import Kraefte
from opencivil.verbindungen.fuge import Fuge, Fugenwirkung
from opencivil.verbindungen.fuss import Fuss, Fusswirkung
from opencivil.verbindungen.nachweise import Verbindungsnachweis
from opencivil.verbindungen.koecher import Koecher, Koecherkraefte
from opencivil.verbindungen.stabwerk import Stabkraefte, Stabwerk
from opencivil.verbindungen.stoss import Stoss, Stosskraefte
from opencivil.verbindungen.stuetzenknoten import Knotenanschluss, Knotenbausteine, Knotenwirkung

#: Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
THEMA = T("Verbindungen", zusammenhang="stahlbau")

#: Was die Nachweise je Baustoff lesen, nach seiner Art.
KENNWERTE = {Baustoffart.BAUSTAHL: ("f_y", "tau_y", "f_u", "f_yd", "gamma_M1", "gamma_M2"),
             Baustoffart.BETON: ("f_cd", "f_ck", "eta_t", "gamma_c"),
             Baustoffart.BETONSTAHL: ("f_yk", "f_yd"),
             Baustoffart.HOLZ: ("rho_k", "f_t_0_d", "f_c_0_d", "f_m_d", "f_v_d")}


@dataclass(frozen=True)
class Verbindungskombination:
    """
    Was eine Verbindung überträgt, als Bemessungswerte: V, N als Zug positiv
    und, wo ihre Art eines trägt, M mit Zug unten positiv.
    """

    name: str
    V: Groesse
    N: Groesse
    M: Groesse
    stossartig: bool = False
    """Nur beim Holz: η_t = 1.4 (SIA 265:2012, 2.2.6)."""

    @property
    def kennung(self) -> str:
        return kennung_aus(self.name)


@dataclass
class Verbindungsbefund:
    """Was die Prozedur einer Verbindung findet -- ohne ``bausteine``, wo die Masse nicht passen."""

    form: Any
    meldungen: List[str] = field(default_factory=list)
    """Warum sie nicht rechnet."""

    hinweise: List[str] = field(default_factory=list)
    bausteine: Union[Auflager, Bausteine, Freibausteine, Fuss, Fuge, Knotenbausteine, Koecher, Stabwerk, Stoss,
                     None] = None
    wirkungen: Dict[str, Union[Auflagerkraefte, Wirkung, Fusswirkung, Einspannwirkung, Fugenwirkung,
                               Stabkraefte, Stosskraefte, Plattenkraefte, Koecherkraefte,
                               Knotenwirkung, Kraefte]] = field(default_factory=dict)
    """Je Kennung einer Kombination, was sie bewirkt."""

    je_blech: float = 1.0
    """Welcher Teil der Kräfte im am stärksten belasteten Blech wirkt -- eins, wo es nur eines gibt."""

    fehlt: str = ""
    """Was noch fehlt, ein Satzteil -- dann sind ``bausteine`` und ``wirkungen`` leer, und nichts ist nachgewiesen."""

    biegt_den_steg: bool = False
    """Ob das Gelenk so liegt, dass die Naht ein Moment in den Steg bringen muss."""

    @property
    def bereit(self) -> bool:
        return not self.meldungen


class Kraftspalte(NamedTuple):
    """Eine Spalte der Tabelle, was in einer Kombination wo wirkt."""

    kopf: Zelle
    kraft: Callable[[Any], float]
    """N oder Nm."""

    stellen: int = 1


class Verbindung(Rechenobjekt):
    """
    Eine Verbindung, fertig für das Rechenwerk. ``stoffe`` je Rolle ihr
    Baustoff, ``vorgaben`` je Feld der Vorgaben seine Zahl, wie sie eingegeben
    ist; ``wahlen`` die Wahlen, nach denen sich die Vorgaben richten, je unter
    ihrem Namen.
    """

    WAS = T("Verbindung", zusammenhang="stahlbau")
    VORGABEN: ClassVar[Tuple[Gruppe, ...]] = ()

    HILFE: ClassVar[Mapping[str, Mapping[str, Any]]] = {}
    """Je Kapitel ihrer Maske, was hinter dem Fragezeichen steht."""

    FORM: ClassVar[Any] = None
    """Die Klasse ihrer Form -- siehe Dateikopf."""

    WAHLEN: ClassVar[Tuple[str, ...]] = ()
    """Die Wahlen, aus denen mit den Zahlen die Form wird."""

    NACHWEISE: ClassVar[Tuple[type, ...]] = ()
    """Ihre Nachweise, in der Folge ihrer Herleitung."""

    MASSE: ClassVar[Tuple[str, ...]] = ()
    """Welche Masse über der Nachweistabelle stehen."""

    KRAEFTE: ClassVar[Tuple[Kraftspalte, ...]] = ()
    """Die Spalten der Krafttabelle neben dem Namen der Kombination."""

    NIMMT: ClassVar[Tuple[str, ...]] = ("V", "N")
    """Welche der Schnittgrössen V, N und M sie überträgt -- eine andere steht rot da."""

    AM_KNOTEN: ClassVar[bool] = False
    """Ob sie an einer Stütze aus Stahl sitzen kann, wie ein Stahlknoten sie zusammenfasst (:meth:`am_knoten`)."""

    STOSSARTIG: ClassVar[bool] = False
    """Ob eine Kombination stossartig sein kann: nur beim Holz ändert es etwas."""

    def __init__(self, *, name: str, kennung: str, praefix: str, stoffe: Mapping[str, Baustoff],
                 kombinationen: Sequence[Verbindungskombination],
                 vorgaben: Mapping[str, Groesse], **wahlen: Any) -> None:
        super().__init__(name, kennung, praefix)
        self.stoffe = dict(stoffe)
        self.kombinationen = list(kombinationen)
        self.__dict__.update(wahlen)
        for gruppe in self.VORGABEN:
            for f in gruppe.fuer(self):
                self.anmelden(f.kurz, *f.vorgabe(self.id, self.abschnitt, gruppe.titel,
                                                 vorgaben[f.kurz]))
        self.beiwerte_anmelden()
        self.rechnung = Bauteilprozedur(
            lambda e, p: Ausfuehrung({}, befund=self.rechnen_und_schreiben(e, p)),
            id=f"{self.id}.rechnung", ausgaben=[], bezuege=self.bezuege(), titel=self.WAS,
            abschnitt=self.abschnitt)
        """Die Prozedur, die sie rechnet -- ihr Befund ist der :class:`Verbindungsbefund`."""
        self.berechnungen.append(self.rechnung)

    @property
    def baustoffe(self) -> Sequence[Baustoff]:
        return tuple({id(s): s for s in self.stoffe.values()}.values())

    @property
    def abschnitt(self) -> Abschnitt:
        return Abschnitt(T("{was}: {name}", was=self.WAS, name=self.name), self.id, thema=THEMA)

    def bezuege(self) -> List[Eingabebezug]:
        """Was die Rechnung und die Nachweise lesen: alle Vorgaben und je Rolle die Kennwerte."""
        return [*(Eingabebezug(k, d.id) for k, d in self.definitionen.items()),
                *(Eingabebezug(f"{k}_{rolle}", stoff.id_von(k))
                  for rolle, stoff in self.stoffe.items() for k in KENNWERTE[stoff.art])]

    def beiwerte_anmelden(self) -> None:
        """Was sie neben den Vorgaben liest und aus einer Wahl folgt, etwa η_w."""

    def form(self, e: Eingaben) -> Any:
        """Die Form aus den Zahlen des Rechenwerks -- mit Überschreibungen."""
        return self.FORM.aus({w: getattr(self, w) for w in self.WAHLEN},
                             lambda kurz: e.g(kurz).si)

    def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Verbindungsbefund:
        form = self.form(e)
        befund = Verbindungsbefund(form, form.pruefen())
        if befund.bereit:
            self.fuellen(befund, e)
        if not p.still:
            self._schreiben(befund, e, p)
        return befund

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        """Bausteine, Wirkungen und Hinweise einer Form, deren Masse passen."""
        raise NotImplementedError

    def _schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll) -> None:
        """Die Herleitung der Prozedur: die Form, was nicht geprüft ist und was auffällt."""
        for satz in b.meldungen:
            p.warnung(satz)
        if not b.bereit:
            return
        p.titel(T("Form"), ebene=3)
        self.form_schreiben(b, e, p, Zwischenwerte(self.rechnung.id))
        p.titel(T("Nicht geprüft"), ebene=3)
        for satz in b.form.nicht_geprueft():
            p.text(satz)
        for satz in b.hinweise:
            p.hinweis(satz)

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll,
                       w: Zwischenwerte) -> None:
        """Was die Form rechnet, und wovon sie ausgeht."""
        raise NotImplementedError

    def legende(self, b: Verbindungsbefund) -> List[str]:
        """Die Sätze unter ihrem Bild, wo sie rechnet -- ihre Zahlen als Formeln."""
        raise NotImplementedError

    def am_knoten(self, b: Verbindungsbefund) -> Optional[Knotenanschluss]:
        """Wie sie an einer Stütze zieht (:mod:`.stuetzenknoten`) -- ``None``, wo sie an keiner sitzt."""
        return None

    def nachweise(self) -> List[Verbindungsnachweis]:
        """Die Nachweise dieser Verbindung, in der Folge ihrer Herleitung."""
        return [k(self, self.kombinationen) for k in self.NACHWEISE]
