"""
opencivil/verbindungen/uebersicht.py -- was über der Nachweistabelle einer Verbindung steht.

VERANTWORTUNG:
Ihre Masse aus den Werten der Lösung (:func:`angaben`) und je Kombination,
was in den Schrauben und an der Naht wirkt (:func:`krafttabelle`). Gerechnet
wird hier nichts: die Zahlen stehen im Befund.
"""

from __future__ import annotations

from typing import Dict, List

from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe, Zelle, angabe
from opencivil.core.protokoll import GleichungBlock, TabellenBlock
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.verbindungen.bauteil import Verbindung, Verbindungsbefund


#: Welche Masse über der Nachweistabelle stehen.
MASSE = ("t", "a", "g", "e_T", "p_1", "e_1")


def angaben(verbindung: Verbindung, werte: Dict[str, Wert]) -> GleichungBlock:
    """Die Masse, wie sie gerechnet wurden -- was fehlt, fehlt."""
    ids = [verbindung.definitionen[kurz].id for kurz in MASSE]
    return GleichungBlock(latex=r" \qquad ".join(angabe(werte[i]) for i in ids if i in werte),
                          titel=T("Angaben zur Verbindung"))


def krafttabelle(verbindung: Verbindung, befund: Verbindungsbefund) -> TabellenBlock:
    """Je Kombination eine Zeile: V und N, das Moment in den Schrauben und das an der Naht."""
    def zahl(si: float, stellen: int = 1) -> Zelle:
        return Mathe(fest(si / 1e3, stellen))

    zeilen: List[List[Zelle]] = []
    for k in verbindung.kombinationen:
        w = befund.wirkungen[k.kennung]
        zeilen.append([k.name, zahl(w.naht.V), zahl(w.naht.N), zahl(w.schrauben.M, 2),
                       zahl(w.naht.M, 2)])
    return TabellenBlock(
        kopf=[T("Kombination"), Mathe(r"V_{Ed}\ [\mathrm{kN}]"), Mathe(r"N_{Ed}\ [\mathrm{kN}]"),
              T("M in den Schrauben [kNm]"), T("M an der Naht [kNm]")],
        zeilen=zeilen, titel=T("Was wo wirkt"), ausrichtung="lrrrr")
