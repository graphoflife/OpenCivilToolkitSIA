"""
opencivil/verbindungen/arten/aussenbleche.py -- ein Holz zwischen zwei Blechen, mit Bolzen.

VERANTWORTUNG:
Das Ende eines Holzes mit je einem gleichen Blech aussen und Bolzen, die
durch alles gehen. Jedes Blech bekommt die Hälfte. Was es mit dem
Schlitzblech teilt, auch wo die Kräfte gelten, steht in :mod:`.holzende`.

DIE BOLZEN:
Rechtwinklig zu ihrer Achse tragen sie wie Stabdübel (SIA 265:2012, 6.3.1.2).
Ihr Loch ist auch im Holz 1 mm grösser. Die Unterlagsscheiben braucht nur
eine Mutter, die auf Holz drückt: hier drückt sie auf das Blech. Dass ein
Bolzen selbst abschert, ist nie massgebend: vorher biegt er sich im Holz.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, List, Mapping

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import MM, N_PRO_MM2
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.verbindungen import nachweise as am_blech, nachweise_holz as am_holz
from opencivil.verbindungen.arten import schlitzblech_bild
from opencivil.verbindungen.arten.holzende import (
    Holzende, Holzverbindung, abstandsfelder, anzahlfelder, holzfelder, randfelder,
)
from opencivil.verbindungen.mittel.schraube import TABELLE_2, Festigkeitsklasse
from opencivil.verbindungen.mittel.stabduebel import Aussenlagen, Stift
from opencivil.verbindungen.zeichnung import Sicht

REFERENZ_LOCHSPIEL = "SIA 265:2012, 6.3.1.1"
REFERENZ_SCHLUPF = "SIA 265:2012, 6.3.1.4"


def _bleche() -> List[Feld]:
    return [Feld("t", "t", MM, T("Dicke eines Blechs"), 0, beschriftung=T("Blechdicke"), schritt=1),
            *randfelder()]


#: Die Zahlen der Bolzen, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
VORGABEN_BOLZEN = (
    Gruppe(T("Bolzen"), anzahlfelder),
    Gruppe(T("Abstände der Bolzen"), abstandsfelder, nach=("groesse", "abstaende")),
)

#: Die Zahlen des Holzes und der Bleche.
VORGABEN_ANSCHLUSS = (
    Gruppe(T("Holz"), holzfelder, nach=("lage", "verstaerkung")),
    Gruppe(T("Bleche aussen"), _bleche),
)


@dataclass(frozen=True)
class Form(Holzende):
    """Die Masse des Anschlusses in m."""

    lagen: Aussenlagen

    BLECH = T("Blech")

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """Die Form aus den Wahlen (:attr:`Aussenbleche.WAHLEN`) und je Feld seiner Zahl in SI."""
        w = SimpleNamespace(**wahlen)
        return cls(stift=Stift(w.groesse, w.klasse.f_ub * 1e6), lagen=Aussenlagen(zahl("b")),
                   **cls.gemeinsam(w, zahl))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Schnitt."""
        return schlitzblech_bild.bild_aussen(self)


class Aussenbleche(Holzverbindung):
    """Ein Holz zwischen zwei Blechen."""

    WAS = T("Bleche aussen")
    VORGABEN = (*VORGABEN_BOLZEN, *VORGABEN_ANSCHLUSS)
    FORM = Form
    WAHLEN = (*Holzverbindung.WAHLEN, "klasse")
    NACHWEISE = (*am_holz.MIT_BOLZEN, am_blech.Lochleibung, am_blech.Lochriss,
                 am_blech.Blechspannung)

    klasse: Festigkeitsklasse

    def beiwerte_anmelden(self) -> None:
        super().beiwerte_anmelden()
        self.beiwert_anmelden(Feld("f_uk", "f_{u,k}", N_PRO_MM2, T("Zugfestigkeit der Bolzen"), 0,
                                   TABELLE_2), self.klasse.f_ub)

    def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        p.text(T("{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Blechen von {t:.0f} mm, mit {n} "
                 "Bolzen {bolzen} {klasse}.", holz=self.stoffe["holz"].name, b=f.b * 1e3,
                 h=f.h * 1e3, t=f.t * 1e3, n=f.bild.anzahl, bolzen=f.stift.name,
                 klasse=self.klasse.value))
        p.text(T("Zur Verschiebung kommt der Schlupf dazu, das halbe bis ganze Lochspiel ({stelle}).",
                 stelle=normstelle(REFERENZ_SCHLUPF)))

    def annahme(self) -> str:
        return T("Holz und Bleche sind miteinander gebohrt, das Loch ist überall 1 mm grösser als "
                 "der Bolzen ({stelle}), und in den Fugen liegt der glatte Schaft.",
                 stelle=normstelle(REFERENZ_LOCHSPIEL))
