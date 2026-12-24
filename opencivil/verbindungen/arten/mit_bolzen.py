"""
opencivil/verbindungen/arten/mit_bolzen.py -- was die Verbindungen mit Bolzen im Holz teilen.

VERANTWORTUNG:
Die Zahlen der Bolzen und ihrer Abstände, ihre Festigkeit im Rechenwerk und
was die Norm zu ihrem Loch sagt.

DIE BOLZEN:
Rechtwinklig zu ihrer Achse tragen sie wie Stabdübel (SIA 265:2012, 6.3.1.2).
Ihr Loch ist auch im Holz 1 mm grösser. Dass ein Bolzen selbst abschert, ist
nie massgebend: vorher biegt er sich im Holz.
"""

from __future__ import annotations

from types import SimpleNamespace

from opencivil.core.einheiten import N_PRO_MM2
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.verbindungen.arten.holzende import Holzverbindung, abstandsfelder, anzahlfelder
from opencivil.verbindungen.mittel.schraube import TABELLE_2, Festigkeitsklasse
from opencivil.verbindungen.mittel.stabduebel import Stift

REFERENZ_LOCHSPIEL = "SIA 265:2012, 6.3.1.1"
REFERENZ_SCHLUPF = "SIA 265:2012, 6.3.1.4"

#: Die Zahlen der Bolzen, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
VORGABEN_BOLZEN = (
    Gruppe(T("Bolzen"), anzahlfelder),
    Gruppe(T("Abstände der Bolzen"), abstandsfelder, nach=("groesse", "abstaende")),
)


def bolzen(w: SimpleNamespace) -> Stift:
    """Der Bolzen aus den Wahlen."""
    return Stift(w.groesse, w.klasse.f_ub * 1e6)


class MitBolzen(Holzverbindung):
    """Ein Holz an Bolzen einer Festigkeitsklasse."""

    WAHLEN = (*Holzverbindung.WAHLEN, "klasse")

    klasse: Festigkeitsklasse

    def beiwerte_anmelden(self) -> None:
        super().beiwerte_anmelden()
        self.beiwert_anmelden(Feld("f_uk", "f_{u,k}", N_PRO_MM2, T("Zugfestigkeit der Bolzen"), 0,
                                   TABELLE_2), self.klasse.f_ub)

    @staticmethod
    def schlupf_schreiben(p: Protokoll) -> None:
        p.text(T("Zur Verschiebung kommt der Schlupf dazu, das halbe bis ganze Lochspiel ({stelle}).",
                 stelle=normstelle(REFERENZ_SCHLUPF)))
