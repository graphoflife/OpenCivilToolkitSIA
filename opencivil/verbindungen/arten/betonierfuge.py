"""
opencivil/verbindungen/arten/betonierfuge.py -- eine Betonierfuge unter Schub, mit oder ohne Stäbe.

VERANTWORTUNG:
Die Fuge aus :mod:`.fuge`, die V überträgt und dazu Druck oder Zug: Haftung,
Reibung und die Stäbe, die sie zusammenhalten, auf beiden Seiten für sich
verankert. Ein Moment braucht einen Bewehrungsanschluss
(:mod:`.bewehrungsanschluss`).

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Sequence

from opencivil.core.latex import Mathe
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.verbindungen import hilfe
from opencivil.verbindungen.arten import fuge
from opencivil.verbindungen.bauteil import Kraftspalte
from opencivil.verbindungen.fuge import Stablage


def _staebe(bewehrt: bool, lage: Stablage) -> List[Feld]:
    return fuge.masse_der_staebe(lage) if bewehrt else []


VORGABEN = (Gruppe(T("Fuge"), fuge.masse_der_fuge),
            Gruppe(T("Stäbe durch die Fuge"), _staebe, nach=("bewehrt", "lage"),
                   stellungen=(("bewehrt", (True, False)),)))


@dataclass(frozen=True)
class Form(fuge.Form):
    """Die Fuge, ihre Stäbe auf beiden Seiten verankert."""

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Ein Moment in der Fuge: dafür gibt es den Bewehrungsanschluss."),
                *self.auch_nicht_geprueft())


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "fuge": {"zeilen": hilfe.FUGE},
    "staebe": {
        "zeilen": [
            *hilfe.FUGENSTAEBE,
            [T("Ohne"), T("dann halten nur Haftung und Druck. Das bricht ohne Vorwarnung: nur für kleine "
                          "Kräfte")],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte für einen Streifen")],
            ["V", T("die Kraft in der Fuge; ihr Vorzeichen spielt keine Rolle")],
            ["N", T("die Kraft quer zur Fuge, Druck ist negativ. Druck hilft der Reibung: es braucht auch die "
                    "Kombination mit dem kleinsten")],
        ],
    },
}


class Betonierfuge(fuge.Betonverbindung):
    """Eine Fuge unter V und N."""

    WAS = T("Betonierfuge")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    MASSE = ("b", "d", "D", "s", "l_u", "l_o")
    NIMMT = ("V", "N")
    KRAEFTE = (Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: w.N),
               Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.V))
