"""
opencivil/fachwerkmodell/verfahren.py -- wie ein Fachwerk gesucht wird.

VERANTWORTUNG:
Die zwei Verfahren eines Fachwerkmodells (:class:`Verfahren`) und ihre
Zahlen (:data:`VORGABEN`) -- in der Maske die Kachel «Verfahren», in der
Herleitung ein Kasten:

- Ground Structure (:mod:`~opencivil.fachwerkmodell.suche`): Knoten in
  einem Raster, je zwei ein möglicher Stab; eine lineare Optimierung wählt
  das leichteste Fachwerk im Gleichgewicht, Runde um Runde mit mehr Stäben.
- SIMP (:mod:`~opencivil.fachwerkmodell.form`): das Material verteilt sich
  Schritt um Schritt zur steifsten Form; aus ihr liest das Werkzeug ein
  Fachwerk, dessen Kräfte dieselbe Optimierung bestimmt.

Beide teilen das Gewicht des Zugs gegenüber dem Druck und die kleinste
Stabkraft, die stehen bleibt.
"""

from __future__ import annotations

from typing import Tuple

from opencivil.core.einheiten import EINHEITSLOS, M, PROZENT
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.fachwerkmodell.grundstruktur import HOECHSTENS_KNOTEN
from opencivil.fachwerkmodell.simp import HOECHSTENS_ELEMENTE


class Verfahren(Wahl):
    """Wie ein Fachwerk gesucht wird -- siehe Dateikopf."""

    GROUND_STRUCTURE = "ground_structure"
    SIMP = "simp"

    @property
    def beschriftung(self) -> str:
        return {Verfahren.GROUND_STRUCTURE: T("Ground Structure"), Verfahren.SIMP: "SIMP"}[self]

    @property
    def erklaerung(self) -> str:
        return {
            Verfahren.GROUND_STRUCTURE: T("Knoten in einem Raster, je zwei ein möglicher Stab – "
                                          "eine lineare Optimierung wählt das leichteste Fachwerk"),
            Verfahren.SIMP: T("Das Material verteilt sich zur steifsten Form – aus ihr liest das "
                              "Werkzeug ein Fachwerk"),
        }[self]


def _felder(verfahren: Verfahren) -> Tuple[Feld, ...]:
    """Die Zahlen des Verfahrens: zuerst, was nur es hat, dann, was beide teilen."""
    if verfahren is Verfahren.SIMP:
        eigene = (
            Feld("netzweite", "h", M, T("Seite eines Elements"), 2, beschriftung=T("Netzweite"),
                 schritt=0.05, hinweis=T("feiner gibt eine klarere Form und rechnet länger – mehr"
                                         " als {HOECHSTENS_ELEMENTE} Elemente rechnet das "
                                         "Werkzeug nicht",
                                         HOECHSTENS_ELEMENTE=HOECHSTENS_ELEMENTE)),
            Feld("volumen", r"\bar{\rho}", PROZENT, T("Anteil des Materials an der Fläche der "
                                                      "Scheibe"),
                 0, beschriftung=T("Anteil Material"), schritt=5,
                 hinweis=T("so viel der Scheibe bekommt die Form – weniger gibt schlankere Stäbe")),
        )
    else:
        eigene = (
            Feld("rasterweite", "h", M, T("Abstand der Knoten im Raster"), 2,
                 beschriftung=T("Raster"
                                                                                          "weite"),
                 schritt=0.05, hinweis=T("feiner sucht genauer und länger – mehr als "
                                         "{HOECHSTENS_KNOTEN} Knoten sucht das Werkzeug nicht",
                                         HOECHSTENS_KNOTEN=HOECHSTENS_KNOTEN)),
        )
    return (*eigene,
            Feld("w_Z", "w_Z", EINHEITSLOS, T("Gewicht des Zugs gegenüber dem Druck"), 2,
                 beschriftung=T("Zug : Druck"), schritt=0.1,
                 hinweis=T("1: beide zählen gleich – grösser: das Fachwerk meidet Zug, kleiner: "
                           "Druck")),
            Feld("N_min", "N_{min}", PROZENT, T("Kleinste Stabkraft, bezogen auf die grösste"), 1,
                 beschriftung=T("Kleinste Stabkraft"), schritt=0.5,
                 hinweis=T("dünnere Stäbe fallen weg, dann sucht die Optimierung das "
                           "Gleichgewicht neu")))


#: Die Zahlen der Verfahren, in der Maske eine Kachel, in der Herleitung ein Kasten.
VORGABEN = (Gruppe(T("Verfahren"), _felder, nach=("verfahren",)),)
