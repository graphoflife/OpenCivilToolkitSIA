"""
opencivil/core/sprache/en.py -- die Sätze auf Englisch.

VERANTWORTUNG:
Zu jeder deutschen Vorlage die übersetzte, mit denselben Platzhaltern
(:class:`opencivil.core.sprache.text.T`). Was hier fehlt, kommt deutsch an.
"""

from __future__ import annotations

from typing import Dict

#: Einzahl nur bei 1 (:data:`opencivil.core.sprache.text.EINZAHL`).
EINZAHL = "eins"

SAETZE: Dict[str, str] = {
    "und": "and",
    "oder": "or",
}
