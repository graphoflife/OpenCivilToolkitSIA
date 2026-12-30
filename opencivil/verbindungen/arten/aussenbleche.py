"""
opencivil/verbindungen/arten/aussenbleche.py -- ein Holz zwischen zwei Blechen, mit Bolzen.

VERANTWORTUNG:
Das Ende eines Holzes mit je einem gleichen Blech aussen und Bolzen, die
durch alles gehen. Jedes Blech bekommt die Hälfte. Was es mit dem
Schlitzblech teilt, auch wo die Kräfte gelten, steht in
:mod:`.holz_an_blech` und :mod:`.holzende`.
Unterlagsscheiben braucht nur eine Mutter, die auf Holz drückt: hier drückt
sie auf das Blech.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, List, Mapping

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import MM
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.verbindungen import hilfe, nachweise as am_blech, nachweise_holz as am_holz
from opencivil.verbindungen.arten import holz_bild
from opencivil.verbindungen.arten.holz_an_blech import Blechende, HolzAnBlech, randfelder
from opencivil.verbindungen.arten.holzende import holzfelder
from opencivil.verbindungen.arten.mit_bolzen import (
    REFERENZ_LOCHSPIEL, VORGABEN_BOLZEN, MitBolzen, bolzen,
)
from opencivil.verbindungen.mittel.stabduebel import Aussenlagen
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht


def _bleche() -> List[Feld]:
    return [Feld("t", "t", MM, T("Dicke eines Blechs"), 0, beschriftung=T("Blechdicke"), schritt=1),
            *randfelder()]


#: Die Zahlen des Holzes und der Bleche.
VORGABEN_ANSCHLUSS = (
    Gruppe(T("Holz"), holzfelder, nach=("lage", "verstaerkung")),
    Gruppe(T("Bleche aussen"), _bleche),
)


@dataclass(frozen=True)
class Form(Blechende):
    """Die Masse des Anschlusses in m."""

    lagen: Aussenlagen

    BLECH = T("Blech")

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """Die Form aus den Wahlen (:attr:`Aussenbleche.WAHLEN`) und je Feld seiner Zahl in SI."""
        w = SimpleNamespace(**wahlen)
        return cls(stift=bolzen(w), lagen=Aussenlagen(zahl("b")),
                   **cls.gemeinsam(w, zahl), u=zahl("u"))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Schnitt."""
        return holz_bild.bild_aussen(self)

    def raumbild(self) -> Raumbild:
        return holz_bild.raum_aussen(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "holz": hilfe.HOLZENDE,
    "bolzen": hilfe.BOLZEN,
    "abstaende": hilfe.STIFTABSTAENDE,
    "bleche": {
        "zeilen": [
            [T("Was"), T("zwei gleiche Bleche, je eines auf jeder Seite des Holzes. Jedes bekommt "
                         "die Hälfte")],
            [T("Üblich"), T("5 bis 10 mm dick; zusammen tragen sie meist viel mehr als das Holz")],
        ],
    },
    "kombinationen": hilfe.KOMBINATIONEN_AM_HOLZ,
}


class Aussenbleche(MitBolzen, HolzAnBlech):
    """Ein Holz zwischen zwei Blechen."""

    WAS = T("Bleche aussen")
    HILFE = HILFE
    VORGABEN = (*VORGABEN_BOLZEN, *VORGABEN_ANSCHLUSS)
    FORM = Form
    NACHWEISE = (*am_holz.MIT_BOLZEN, am_blech.Lochleibung, am_blech.Lochriss,
                 am_blech.Blechspannung)

    def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        p.text(T("{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Blechen von {t:.0f} mm, mit {n} "
                 "Bolzen {bolzen} {klasse}.", holz=self.stoffe["holz"].name, b=f.b * 1e3,
                 h=f.h * 1e3, t=f.t * 1e3, n=f.bild.anzahl, bolzen=f.stift.name,
                 klasse=self.klasse.value))
        self.schlupf_schreiben(p)

    def annahme(self) -> str:
        return T("Holz und Bleche sind miteinander gebohrt, das Loch ist überall 1 mm grösser als "
                 "der Bolzen ({stelle}), und in den Fugen liegt der glatte Schaft.",
                 stelle=normstelle(REFERENZ_LOCHSPIEL))
