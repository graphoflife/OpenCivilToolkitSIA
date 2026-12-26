"""
opencivil/core/sprache/normstelle.py -- eine Normstelle in der Sprache der Seite.

VERANTWORTUNG:
Eine Normstelle, «SIA 262:2025, 4.2.1.4, Tabelle 8», steht im Code als
gewöhnlicher Text, so auch das Zusammenlegen mehrerer
(:func:`opencivil.core.kurzform.normstellen`). Wo sie den Kern verlässt --
an einer Formel, einem Wert, einer Kurve --, wird sie eine
:class:`Normstelle`: ein Satz, dessen Wörter am Ausgang aus einem festen
Wortschatz je Sprache kommen (``NORMSTELLE`` in ``<sprache>/woerter.py``).
Nummern, Normen, Namen und Titel (:data:`BLEIBT`) bleiben, wie sie sind:
die SIA-Normen haben auf Französisch und Italienisch dieselbe Gliederung,
und das Buch von Lang, Huder, Amann und Puzrin gibt es nur deutsch
(Benutzer, 2026-12-17). Aus «Tabelle 8» wird «tableau 8», aus «Kap.
9.1.3» «chap. 9.1.3».

Ein neues Wort in einer Normstelle kommt zuerst in den Wortschatz, in allen
Sprachen; ``tests/test_sprachen.py`` liest jede Normstelle im Code und
verlangt es (:func:`unbekannte_woerter`).
"""

from __future__ import annotations

import re
from functools import lru_cache
from typing import Dict, List, Pattern, Tuple

from opencivil.core.sprache.text import PRUEFSPRACHE, Satz, sprachmodul

#: Was in einer Normstelle in jeder Sprache bleibt: Titel und Namen.
BLEIBT: Tuple[str, ...] = (
    "Stahlbeton II, 7.2 Platten",   # das Skript von Kaufmann, ETH Zürich
    "He, Gilbert & Song",
    "Andreassen et al.",
    "Xia, Langelaar & Hendriks",
    "SIA",
    "SN EN",
    "ISO",
    "AISC",
)

#: Ein Wort einer Normstelle: zwei Buchstaben und mehr, mit einem Punkt
#: dahinter, wo er zur Abkürzung gehört («Kap.», «Gl.»). «A1», «B.4» und
#: Formelzeichen wie «f_yd» sind keine.
_WORT = re.compile(r"(?<![\w.])[^\W\d_]{2,}\.?(?![\w])")


class Normstelle(Satz):
    """
    Eine Normstelle, die am Ausgang ihre Wörter in der Sprache bekommt
    (:func:`normstelle_in`). Als ``str`` die deutsche.
    """

    __slots__ = ()

    def __new__(cls, text: str) -> "Normstelle":
        return super().__new__(cls, str.__str__(text))

    def _in(self, sprache: str) -> str:
        return normstelle_in(str.__str__(self), sprache)


def normstelle(text: str) -> str:
    """``text`` als :class:`Normstelle`; leer bleibt er gewöhnlicher Text."""
    return Normstelle(text) if text else text


def normstelle_in(text: str, sprache: str) -> str:
    """Die Normstelle ``text`` mit den Wörtern in ``sprache``."""
    if sprache == "de" or not text:
        return text
    muster, woerter = _wortschatz(sprache)
    return muster.sub(lambda m: woerter[m.group(0)], text)


@lru_cache(maxsize=None)
def _wortschatz(sprache: str) -> Tuple[Pattern[str], Dict[str, str]]:
    """
    Das Muster aller Wörter und Wendungen des Wortschatzes, die längsten
    zuerst -- «nach Vorgabe, nicht nachgeschlagen» vor «nach Vorgabe» --,
    und je eines seine Übersetzung. In der Prüfsprache steht es in ‹…›,
    auch was bleibt (:data:`BLEIBT`): es bleibt mit Absicht.
    """
    if sprache == PRUEFSPRACHE:
        woerter = {deutsch: f"‹{deutsch}›"
                   for deutsch in (*sprachmodul("en").NORMSTELLE, *BLEIBT)}
    else:
        woerter = sprachmodul(sprache).NORMSTELLE
    alle = "|".join(map(re.escape, sorted(woerter, key=len, reverse=True)))
    return re.compile(rf"(?<!\w)(?:{alle})(?!\w)"), woerter


def unbekannte_woerter(text: str, deutsch: "frozenset[str] | set[str]") -> List[str]:
    """
    Die Wörter von ``text``, die weder in ``deutsch`` (den Schlüsseln des
    Wortschatzes) noch in :data:`BLEIBT` stehen.
    """
    for wendung in sorted((*deutsch, *BLEIBT), key=len, reverse=True):
        text = re.sub(rf"(?<!\w){re.escape(wendung)}(?!\w)", " ", text)
    return _WORT.findall(text)
