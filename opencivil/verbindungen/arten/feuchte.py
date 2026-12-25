"""
opencivil/verbindungen/arten/feuchte.py -- eine Verbindung im Holz, die η_w und f_c,90,d braucht.

VERANTWORTUNG:
Den Beiwert der Holzfeuchte anmelden und zu den Kennwerten der Hölzer ihre
Festigkeit quer zur Faser: was Fugen (:mod:`.druck`) und schräge Schrauben
(:mod:`.vollgewinde`) gleich brauchen.
"""

from __future__ import annotations

from typing import List

from opencivil.core.berechnung import Eingabebezug
from opencivil.core.einheiten import EINHEITSLOS, Groesse
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld
from opencivil.material.basis import Baustoffart
from opencivil.material.holz import TABELLE_4, Feuchteklasse
from opencivil.verbindungen.bauteil import Verbindung


class ImHolz(Verbindung):
    """Siehe Dateikopf."""

    STOSSARTIG = True

    feuchteklasse: Feuchteklasse

    def beiwerte_anmelden(self) -> None:
        feld = Feld("eta_w", r"\eta_w", EINHEITSLOS, T("Beiwert der Holzfeuchte"), 2, TABELLE_4)
        self.anmelden(feld.kurz, *feld.vorgabe(self.id, self.abschnitt, T("Beiwerte"),
                                               Groesse(self.feuchteklasse.eta_w, feld.einheit)))

    def bezuege(self) -> List[Eingabebezug]:
        """Dazu die Festigkeit der Hölzer quer zur Faser: nur hier zählt sie."""
        return [*super().bezuege(), *(Eingabebezug(f"f_c_90_d_{rolle}", stoff.id_von("f_c_90_d"))
                                      for rolle, stoff in self.stoffe.items()
                                      if stoff.art is Baustoffart.HOLZ)]
