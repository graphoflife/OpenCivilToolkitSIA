"""
opencivil/stuetzmauer/uebersicht.py -- was über der Nachweistabelle einer Stützmauer steht.

VERANTWORTUNG:
Die Masse der Mauer, aus den Werten der Lösung (:func:`angaben`), und je
Sohlfall die Kräfte an der Sohle mit Ausmitte und Pressung
(:func:`sohltabelle`). Gerechnet wird hier nichts: die Zahlen stehen im
Befund.
"""

from __future__ import annotations

from typing import Dict, List, Optional

from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe, Zelle, angabe
from opencivil.core.protokoll import GleichungBlock, TabellenBlock
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.stuetzmauer.bauteil import Stuetzmauer
from opencivil.stuetzmauer.geometrie import Bauart
from opencivil.stuetzmauer.kraefte import Befund


#: Welche Masse über der Nachweistabelle stehen, je Bauart.
MASSE = {Bauart.WINKEL: ("H", "l_V", "d_u", "l_H", "h_F", "t"),
         Bauart.GEWICHT: ("H", "d_o", "a_V", "a_H", "t")}


def angaben(mauer: Stuetzmauer, werte: Dict[str, Wert]) -> GleichungBlock:
    """Die Masse der Mauer und die Tiefe der Sohle, wie sie gerechnet wurden -- was fehlt, fehlt."""
    ids = [mauer.definitionen[kurz].id for kurz in MASSE[mauer.bauart]]
    return GleichungBlock(latex=r" \qquad ".join(angabe(werte[i]) for i in ids if i in werte),
                          titel=T("Angaben zur Stützmauer"))


def sohltabelle(befund: Befund) -> Optional[TabellenBlock]:
    """
    Je Sohlfall eine Zeile, je Meter: N, T und M an der Sohle, die Ausmitte
    nach vorn und die Pressung an der Vorder- und Hinterkante -- «–», wo die
    Resultierende die Sohle verlässt.
    """
    if not befund.bereit:
        return None
    rand = befund.mauer.form.B / 2.0

    def zahl(wert: Optional[float], stellen: int = 0) -> Zelle:
        return "–" if wert is None else Mathe(fest(wert, stellen))

    zeilen: List[List[Zelle]] = []
    for fall, s in befund.sohlen.items():
        p = s.pressung
        zeilen.append([fall.beschriftung, zahl(s.N), zahl(s.H), zahl(s.M), zahl(s.e, 2),
                       zahl(None if p is None else p.sigma(rand, 0.0) / 1e3),
                       zahl(None if p is None else p.sigma(-rand, 0.0) / 1e3)])
    return TabellenBlock(
        kopf=[T("Beiwerte"), Mathe(r"N\ [\mathrm{kN/m}]"), Mathe(r"T\ [\mathrm{kN/m}]"),
              Mathe(r"M\ [\mathrm{kNm/m}]"), Mathe(r"e\ [\mathrm{m}]"),
              Mathe(r"\sigma_{vorn}\ [\mathrm{kN/m^2}]"),
              Mathe(r"\sigma_{hinten}\ [\mathrm{kN/m^2}]")],
        zeilen=zeilen, titel=T("Kräfte und Pressung an der Sohle"), ausrichtung="lrrrrrr")
