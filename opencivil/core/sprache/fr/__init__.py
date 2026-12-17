"""
opencivil/core/sprache/fr/ -- die Sätze auf Französisch.

VERANTWORTUNG:
Zu jeder deutschen Vorlage die übersetzte, mit denselben Platzhaltern
(:class:`opencivil.core.sprache.text.T`), und zu jedem Begriff des Lexikons
sein Wort (:mod:`opencivil.core.sprache.fr.woerter`). Was hier fehlt, kommt
deutsch an.

Die Sätze stehen je Gebiet des Codes in einem Teil unter ``saetze/``
(:mod:`opencivil.core.sprache.teile`); hier liegen sie zusammen, dazu die
Regeln der Sprache und was noch zu prüfen ist. Bis 2026-12-12 stand alles
in einer Datei, ``fr.py``.
"""

from __future__ import annotations

from typing import Dict, FrozenSet

from opencivil.core.sprache.fr.woerter import NORMSTELLE, WOERTER
from opencivil.core.sprache.teile import saetze_aus

#: Einzahl auch bei 0 und 1.5 (:data:`opencivil.core.sprache.text.EINZAHL`).
EINZAHL = "unter_zwei"

#: Die Wörter aus einem Buchstaben: am Satzanfang gross, kein Formelzeichen
#: (:func:`opencivil.core.sprache.text.satzanfang`).
EINBUCHSTABIG: FrozenSet[str] = frozenset({"à", "a", "y"})

#: Je deutsche Vorlage ihre Übersetzung, aus allen Teilen.
SAETZE: Dict[str, str] = saetze_aus(__name__)

#: Die deutschen Sätze, deren Übersetzung nochmals zu lesen ist: ihr deutscher
#: Satz hat sich geändert, und die Übersetzung zog mit
#: (``werkzeug/sprache_nachziehen.py``). Sie gilt weiter; fertig ist die
#: Sprache erst, wenn hier nichts mehr steht.
ZU_PRUEFEN: FrozenSet[str] = frozenset()

__all__ = ["EINBUCHSTABIG", "EINZAHL", "NORMSTELLE", "SAETZE", "WOERTER", "ZU_PRUEFEN"]
