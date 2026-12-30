"""
opencivil/verbindungen/arten/bewehrungsanschluss.py -- eine Wand auf ihrem Fundament, mit Anschlussbewehrung.

VERANTWORTUNG:
Die Fuge aus :mod:`.fuge` mit Stäben, die im älteren Beton verankert sind und
im neueren mit dessen Bewehrung übergreifen: sie trägt auch ein Moment. Für
jede Wand, Decke oder Stütze, die später an einen Beton anschliesst.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Die Bewehrung über der Fuge hat denselben Durchmesser und dieselbe Teilung und
liegt an den Stäben an.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, Dict, List, Sequence

from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.verbindungen import hilfe
from opencivil.verbindungen.arten import fuge
from opencivil.verbindungen.arten.druck import TOLERANZ, feld_mm
from opencivil.verbindungen.bauteil import Kraftspalte
from opencivil.verbindungen.fuge import Staebe
from opencivil.verbindungen.mittel import anker


def _fuge() -> List[Feld]:
    return [*fuge.masse_der_fuge(),
            feld_mm("H", "H", T("Höhe des Betons unter der Fuge"), T("Höhe des unteren Betons"), 50,
                    T("Etwa die Dicke des Fundaments"))]


VORGABEN = (Gruppe(T("Fuge"), _fuge),
            Gruppe(T("Stäbe durch die Fuge"), fuge.masse_der_staebe, nach=("lage",)))


@dataclass(frozen=True)
class Form(fuge.Form):
    """Die Fuge, ihre Stäbe oben gestossen."""

    H: float = 0.0

    @classmethod
    def eigene(cls, w: SimpleNamespace, zahl: Callable[[str], float]) -> Dict[str, Any]:
        return {"H": zahl("H")}

    def teilung_ab(self, s: Staebe) -> float:
        """Neben jedem Stab liegt der, mit dem er übergreift."""
        return 2.0 * s.D

    def pruefen(self) -> List[str]:
        saetze = super().pruefen()
        if self.staebe.l_u >= self.H - TOLERANZ:
            saetze.append(T("Die Stäbe gehen durch den ganzen unteren Beton: l_u muss weniger als {bis:.0f} mm "
                            "sein.", bis=self.H * 1e3))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Die Querbewehrung am Stoss ({stelle}), und wie der untere Beton den Zug der Stäbe "
                  "weiterträgt.", stelle=normstelle(anker.REFERENZ_QUER)),
                *self.auch_nicht_geprueft())


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "fuge": {"zeilen": hilfe.FUGE},
    "staebe": {
        "zeilen": [
            *hilfe.FUGENSTAEBE,
            [T("Länge oben"), T("dort übergreifen sie mit der Bewehrung der Wand: gerade, gleich dick und "
                                "gleich verteilt")],
            [T("Stahl könnte fliessen"), T("ja, wo sich im Tragwerk ein Fliessgelenk bilden darf oder man es "
                                           "nicht ausschliessen kann: der Stoss muss dann das 1.2-Fache halten")],
            [T("Unfallgefahr"), T("aus dem Fundament ragende Stäbe brauchen auf der Baustelle einen Schutz, etwa "
                                  "Haken oder Kappen")],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte für einen Streifen")],
            ["V", T("die Kraft in der Fuge; ihr Vorzeichen spielt keine Rolle")],
            ["N", T("die Kraft quer zur Fuge, Druck ist negativ. Druck hilft der Reibung: es braucht auch die "
                    "Kombination mit dem kleinsten")],
            ["M", T("das Moment um die Mitte der Dicke; sein Vorzeichen spielt keine Rolle, weil beide Lagen "
                    "gleich sind")],
        ],
    },
}


class Bewehrungsanschluss(fuge.Betonverbindung):
    """Eine Fuge unter V, N und M."""

    WAS = T("Bewehrungsanschluss")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    MASSE = ("b", "d", "H", "D", "s", "l_u", "l_o")
    NIMMT = ("V", "N", "M")
    KRAEFTE = (Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: w.N),
               Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.V),
               Kraftspalte(Mathe(r"M_{Ed}\ [\mathrm{kNm}]"), lambda w: w.M, 2))
    gestossen = True
    plastisch: bool

    def form_schreiben(self, b, e, p: Protokoll, w: Zwischenwerte) -> None:
        super().form_schreiben(b, e, p, w)
        p.annahme(T("Die Bewehrung über der Fuge ist gleich dick, gleich verteilt und liegt an den Stäben an."))
