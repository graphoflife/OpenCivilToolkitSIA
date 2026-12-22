"""
opencivil/nachweis/groessen.py -- Kraft, Moment und Länge als Zwischenwert einer Herleitung.

VERANTWORTUNG:
Je Grösse die Einheit und die Stellen, mit denen eine Herleitung sie zeigt --
am Fundament, an der Stützmauer und an der Verbindung dieselben. Je Meter,
wo ein Streifen gerechnet wird. Bis 2026-12-22 standen sie in der Herleitung
des Fundaments.

EINHEITEN:
Die Zahlen kommen in SI-Basis.
"""

from __future__ import annotations

from typing import Tuple

from opencivil.core.einheiten import KN, KN_PRO_M, KNM, KNM_PRO_M, M, Groesse
from opencivil.core.protokoll import Zwischenwerte
from opencivil.core.wert import Wert


def einheiten(streifen: bool) -> Tuple:
    """Kraft und Moment: beim Streifen je Meter."""
    return (KN_PRO_M, KNM_PRO_M) if streifen else (KN, KNM)


def kraft(w: Zwischenwerte, name: str, symbol: str, si: float, streifen: bool = False,
          stellen: int = 1) -> Wert:
    return w.wert(name, symbol, Groesse.aus_si(si, einheiten(streifen)[0]), stellen)


def moment(w: Zwischenwerte, name: str, symbol: str, si: float, streifen: bool = False,
           stellen: int = 1) -> Wert:
    return w.wert(name, symbol, Groesse.aus_si(si, einheiten(streifen)[1]), stellen)


def meter(w: Zwischenwerte, name: str, symbol: str, si: float, stellen: int = 3) -> Wert:
    return w.wert(name, symbol, Groesse.aus_si(si, M), stellen)
