"""
opencivil/core/sprache.py -- wie das Werkzeug Woerter in einen Satz setzt.

VERANTWORTUNG:
«A, B und C», «Beton, Baustahl oder Holz»: die eine Stelle, an der eine
Aufzaehlung zum Satzteil wird. Bis 2026-11-27 stand dieselbe Zeile an fuenf
Stellen, zweimal als eigene Hilfe. Dazu ein Satzteil am Satzanfang.
"""

from __future__ import annotations

from typing import Sequence


def aufgezaehlt(teile: Sequence[str], wort: str = "und") -> str:
    """«A», «A und B», «A, B und C» -- mit ``wort`` «oder»: «A, B oder C»."""
    return f" {wort} ".join(filter(None, (", ".join(teile[:-1]), teile[-1])))


def satzanfang(text: str) -> str:
    """
    Der Satzteil mit grossem Anfang: «an der Stufe von …» -- «An der Stufe
    von …». Ein Formelzeichen am Anfang bleibt, wie es ist (:func:`ist_zeichen`):
    aus η_a wuerde sonst Η_a, aus h ein H -- ein anderes Zeichen. Bis
    2026-12-11 wurde jedes gross, und am Feld stand «Η_a = 0.8 liegt über 0.7».
    """
    if ist_zeichen(text.split(maxsplit=1)[0].rstrip(",.;:") if text.strip() else ""):
        return text
    return text[:1].upper() + text[1:]


def ist_zeichen(wort: str) -> bool:
    """
    Ob ``wort`` ein Formelzeichen ist, kein Wort: ein einzelner Buchstabe
    (h, b), eines mit Index (f_ck, α_min) oder eines mit einem griechischen
    Buchstaben (γ, Δt).
    """
    return len(wort) == 1 or "_" in wort or any("\u0370" <= z <= "\u03ff" for z in wort)
