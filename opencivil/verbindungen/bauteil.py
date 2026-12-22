"""
opencivil/verbindungen/bauteil.py -- eine Verbindung im Rechenwerk.

VERANTWORTUNG:
Was jede Verbindung gleich macht, welche Art sie auch ist: sie meldet ihre
Zahlen an und die Kennwerte ihrer Stähle, je Stahl unter seiner Rolle
(``f_y_blech``), und rechnet in einer Prozedur ihren Befund
(:class:`Verbindungsbefund`): die Form, die Bausteine der Nachweise
(:mod:`.bausteine`) und je Kombination, was in Schrauben und Naht wirkt. Eine
Art (:mod:`.arten`) erbt und sagt, wie ihre Form daraus wird.

EINHEITEN:
Die Vorgaben in den Einheiten ihrer Felder, sonst SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, ClassVar, Dict, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.berechnung import Ausfuehrung, Eingabebezug, Eingaben
from opencivil.core.einheiten import Groesse
from opencivil.core.protokoll import Abschnitt, Protokoll
from opencivil.core.rechenobjekt import Bauteilprozedur, Rechenobjekt
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Gruppe
from opencivil.core.wert import kennung_aus
from opencivil.material.basis import Baustoff
from opencivil.verbindungen.bausteine import Bausteine, Wirkung
from opencivil.verbindungen.nachweise import Verbindungsnachweis

#: Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
THEMA = T("Verbindungen", zusammenhang="stahlbau")

#: Was die Nachweise je Stahl lesen.
KENNWERTE = ("f_y", "tau_y", "f_u", "f_yd", "gamma_M1", "gamma_M2")


@dataclass(frozen=True)
class Verbindungskombination:
    """Was eine Verbindung überträgt, als Bemessungswerte: V und N, N als Zug positiv."""

    name: str
    V: Groesse
    N: Groesse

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
    bausteine: Optional[Bausteine] = None
    wirkungen: Dict[str, Wirkung] = field(default_factory=dict)
    """Je Kennung einer Kombination, was sie bewirkt."""

    biegt_den_steg: bool = False
    """Ob das Gelenk so liegt, dass die Naht ein Moment in den Steg bringen muss."""

    @property
    def bereit(self) -> bool:
        return not self.meldungen


class Verbindung(Rechenobjekt):
    """
    Eine Verbindung, fertig für das Rechenwerk. ``staehle`` je Rolle ihr
    Stahl, ``vorgaben`` je Feld der Vorgaben seine Zahl, wie sie eingegeben
    ist; ``wahlen`` die Wahlen, nach denen sich die Vorgaben richten, je unter
    ihrem Namen.
    """

    WAS = T("Verbindung", zusammenhang="stahlbau")
    VORGABEN: ClassVar[Tuple[Gruppe, ...]] = ()

    def __init__(self, *, name: str, kennung: str, praefix: str, staehle: Mapping[str, Baustoff],
                 kombinationen: Sequence[Verbindungskombination],
                 vorgaben: Mapping[str, Groesse], **wahlen: Any) -> None:
        super().__init__(name, kennung, praefix)
        self.staehle = dict(staehle)
        self.kombinationen = list(kombinationen)
        self.__dict__.update(wahlen)
        for gruppe in self.VORGABEN:
            for f in gruppe.fuer(self):
                self.anmelden(f.kurz, *f.vorgabe(self.id, self.abschnitt, gruppe.titel,
                                                 vorgaben[f.kurz]))
        self.rechnung = Bauteilprozedur(
            lambda e, p: Ausfuehrung({}, befund=self.rechnen_und_schreiben(e, p)),
            id=f"{self.id}.rechnung", ausgaben=[], bezuege=self.bezuege(), titel=self.WAS,
            abschnitt=self.abschnitt)
        """Die Prozedur, die sie rechnet -- ihr Befund ist der :class:`Verbindungsbefund`."""
        self.berechnungen.append(self.rechnung)

    @property
    def baustoffe(self) -> Sequence[Baustoff]:
        return tuple({id(s): s for s in self.staehle.values()}.values())

    @property
    def abschnitt(self) -> Abschnitt:
        return Abschnitt(T("{was}: {name}", was=self.WAS, name=self.name), self.id, thema=THEMA)

    def bezuege(self) -> List[Eingabebezug]:
        """Was die Rechnung und die Nachweise lesen: alle Vorgaben und je Rolle die Kennwerte."""
        return [*(Eingabebezug(k, d.id) for k, d in self.definitionen.items()),
                *(Eingabebezug(f"{k}_{rolle}", stahl.id_von(k))
                  for rolle, stahl in self.staehle.items() for k in KENNWERTE)]

    def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Verbindungsbefund:
        raise NotImplementedError

    def nachweise(self) -> List[Verbindungsnachweis]:
        """Die Nachweise dieser Art, in der Folge ihrer Herleitung."""
        raise NotImplementedError
