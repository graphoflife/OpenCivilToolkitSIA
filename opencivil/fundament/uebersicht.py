"""
opencivil/fundament/uebersicht.py -- was über der Nachweistabelle eines Fundaments steht.

VERANTWORTUNG:
Die Angaben zum Fundament, aus den Werten der Lösung (:func:`angaben`), und
je Kombination die Kräfte an der Sohle mit der grössten und kleinsten
Pressung (:func:`sohltabelle`). Gerechnet wird hier nichts: die Zahlen
stehen im Befund.
"""

from __future__ import annotations

from typing import Dict, List, Optional

from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe, Zelle, als_text, angabe, formeltext
from opencivil.core.protokoll import GleichungBlock, TabellenBlock
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.fundament.bauteil import Betonfundament, Fundamentbefund
from opencivil.fundament.pressung import Pressung


def angaben(fundament: Betonfundament, werte: Dict[str, Wert]) -> GleichungBlock:
    """Die Form und ihre Masse, wie sie gerechnet wurden -- was fehlt, fehlt."""
    teile = [als_text(fundament.form.beschriftung)]
    for kurz in ("B_x", "B_y", "h"):
        d = fundament.definitionen.get(kurz)
        if d is not None and d.id in werte:
            teile.append(angabe(werte[d.id]))
    return GleichungBlock(latex=formeltext(teile, r" \qquad "), titel=T("Angaben zum Fundament"))


def sohltabelle(fundament: Betonfundament, befund: Fundamentbefund) -> Optional[TabellenBlock]:
    """
    Je Kombination und Beiwert des Gewichts eine Zeile: N und die Momente an
    der Sohle, mit dem Gewicht, und die Pressung am Rand -- «–», wo die
    Resultierende die Sohle verlässt. Beim Streifen je Meter, ohne M_y.
    """
    if not befund.bereit or not befund.faelle:
        return None
    streifen = fundament.STREIFEN
    kraft, moment = (r"\mathrm{kN/m}", r"\mathrm{kNm/m}") if streifen else (r"\mathrm{kN}",
                                                                           r"\mathrm{kNm}")

    def zahl(si: float, stellen: int = 0) -> Zelle:
        return Mathe(fest(si / 1e3, stellen))

    def rand(pressung: Optional[Pressung], groesste: bool) -> Zelle:
        if pressung is None:
            return "–"
        return zahl(pressung.maximum if groesste else pressung.minimum)

    zeilen: List[List[Zelle]] = []
    for fall in befund.faelle:
        for faktor, s in fall.sohle.items():
            p = fall.pressungen.get(faktor)
            zeile: List[Zelle] = [fall.name, faktor.beschriftung, zahl(s.N), zahl(s.M_x)]
            if not streifen:
                zeile.append(zahl(s.M_y))
            zeilen.append([*zeile, rand(p, True), rand(p, False)])
    kopf: List[Zelle] = [T("Kombination"), T("Gewicht"), Mathe(rf"N\ [{kraft}]"),
                         Mathe(rf"M_x\ [{moment}]")]
    if not streifen:
        kopf.append(Mathe(rf"M_y\ [{moment}]"))
    kopf += [Mathe(r"\sigma_{max}\ [\mathrm{kN/m^2}]"), Mathe(r"\sigma_{min}\ [\mathrm{kN/m^2}]")]
    return TabellenBlock(kopf=kopf, zeilen=zeilen, titel=T("Kräfte und Pressung an der Sohle"),
                         ausrichtung="ll" + "r" * (len(kopf) - 2))
