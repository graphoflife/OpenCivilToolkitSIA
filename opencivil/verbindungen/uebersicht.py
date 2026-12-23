"""
opencivil/verbindungen/uebersicht.py -- was über der Nachweistabelle einer Verbindung steht.

VERANTWORTUNG:
Ihre Masse aus den Werten der Lösung (:func:`angaben`) und je Kombination,
was wo wirkt (:func:`krafttabelle`). Gerechnet
wird hier nichts: die Zahlen stehen im Befund.
"""

from __future__ import annotations

from typing import AbstractSet, Dict, List

from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe, Zelle, angabe
from opencivil.core.protokoll import GleichungBlock, TabellenBlock
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.verbindungen.bauteil import Verbindung, Verbindungsbefund


def angaben(verbindung: Verbindung, werte: Dict[str, Wert]) -> GleichungBlock:
    """Die Masse, wie sie gerechnet wurden -- was fehlt, fehlt."""
    ids = [verbindung.definitionen[kurz].id for kurz in verbindung.MASSE
           if kurz in verbindung.definitionen]
    return GleichungBlock(latex=r" \qquad ".join(angabe(werte[i]) for i in ids if i in werte),
                          titel=T("Angaben zur Verbindung"))


def krafttabelle(verbindung: Verbindung, befund: Verbindungsbefund,
                 ohne: AbstractSet[str] = frozenset()) -> TabellenBlock:
    """Je Kombination eine Zeile mit den Kräften, die ihre Art zeigt -- die ``ohne`` genannten nicht."""
    spalten = verbindung.KRAEFTE
    zeilen: List[List[Zelle]] = [
        [k.name, *(Mathe(fest(s.kraft(befund.wirkungen[k.kennung]) / 1e3, s.stellen))
                   for s in spalten)] for k in verbindung.kombinationen if k.name not in ohne]
    return TabellenBlock(kopf=[T("Kombination"), *(s.kopf for s in spalten)], zeilen=zeilen,
                         titel=T("Was wo wirkt"), ausrichtung="l" + "r" * len(spalten))
