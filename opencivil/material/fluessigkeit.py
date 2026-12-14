"""
opencivil/material/fluessigkeit.py -- Fluessigkeiten: das Wasser und eigene.

VERANTWORTUNG:
Eine Fluessigkeit traegt nichts, sie wiegt nur. Ihr Kennwert ist die
Dichte ``rho_fl``; daraus folgt ihre Raumlast ``gamma_fl = rho_fl · g``,
eine gewoehnliche, einzeln ueberschreibbare Berechnung wie jeder Kennwert
(:mod:`opencivil.material.basis`). Grundbruch und Pfahl nehmen aus ihr die
Raumlast des Grundwassers (:mod:`opencivil.geotechnik.wasser`); bis
2026-11-27 stand dort je ein Feld γ_w = 10 kN/m³.

DIE SORTEN:
Nur das Wasser, mit 1000 kg/m³ -- nach Vorgabe, nicht nachgeschlagen. SIA
261:2020 rechnet den Wasserdruck mit der Raumlast des Wassers γ_w,k (4.4.2.1,
Gl. (8)), nennt dafuer aber keine Zahl; die fluessigen Stoffe in Anhang A,
Tabelle 30 sind Lagergueter, das Wasser steht nicht darunter. Eine andere
Fluessigkeit -- eine Bentonitsuspension, Salzwasser -- legt man als eigene
mit ihrer Dichte an.

g:
10 m/s² wie beim Eigengewicht (:data:`~opencivil.material.basis.ERDBESCHLEUNIGUNG`):
so wiegt das Wasser 10 kN/m³.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict

from opencivil.core.einheiten import KG_PRO_M3, KN_PRO_M3, M_PRO_S2, Groesse
from opencivil.core.sprache import T
from opencivil.material.basis import (
    ERDBESCHLEUNIGUNG, Baustoff, Baustoffart, KennwertVorlage, Sorte, erzeuge,
)


@dataclass(frozen=True)
class Fluessigkeitssorte(Sorte):
    """Eine Fluessigkeit: ihre Dichte in kg/m³."""

    rho_fl: float

    def werte(self) -> Dict[str, Groesse]:
        return {"rho_fl": Groesse(self.rho_fl, KG_PRO_M3)}


#: Die Fluessigkeiten, die das Werkzeug kennt -- siehe Dateikopf.
FLUESSIGKEITSSORTEN: Dict[str, Fluessigkeitssorte] = {
    "Wasser": Fluessigkeitssorte(1000.0),
}

#: Wie eine Sorte heisst, wo ihr Name ein Wort ist: in jeder Sprache ihres
#: -- «Eau», «Acqua». In der Datei steht weiter der Schluessel, «Wasser».
SORTENNAMEN: Dict[str, str] = {"Wasser": T("Wasser")}

#: Womit eine neue Fluessigkeit anfaengt.
ERSTE_FLUESSIGKEIT = "Wasser"


FLUESSIGKEIT_VORLAGEN: tuple[KennwertVorlage, ...] = (
    KennwertVorlage(kurzname="rho_fl", symbol=r"\rho_{fl}", einheit=KG_PRO_M3,
                    beschreibung=T("Dichte der Flüssigkeit"), stellen=0),
    KennwertVorlage(kurzname="g", symbol="g", einheit=M_PRO_S2,
                    beschreibung=T("Erdbeschleunigung"), stellen=0,
                    festwert=ERDBESCHLEUNIGUNG),
    KennwertVorlage(
        kurzname="gamma_fl",
        symbol=r"\gamma_{fl}",
        einheit=KN_PRO_M3,
        beschreibung=T("Raumlast der Flüssigkeit"),
        stellen=1,
        eingaben=("rho_fl", "g"),
        vorlage_latex=r"@rho_fl \cdot @g",
        funktion=lambda rho_fl, g: rho_fl * g,
    ),
)


def fluessigkeit(sorte: str = ERSTE_FLUESSIGKEIT, **angaben: Any) -> Baustoff:
    """
    Eine Flüssigkeit aus :data:`FLUESSIGKEITSSORTEN`, etwa ``'Wasser'`` --
    Name, Namensraum, Abweichungen und Index wie bei
    :func:`~opencivil.material.basis.erzeuge`; abweichen darf bei einer
    eigenen Flüssigkeit ihre Dichte.
    """
    return erzeuge(Baustoffart.FLUESSIGKEIT, FLUESSIGKEITSSORTEN, FLUESSIGKEIT_VORLAGEN, sorte,
                   **angaben)
