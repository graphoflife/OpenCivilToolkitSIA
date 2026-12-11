"""
opencivil/core/sprache/fr.py -- die Sätze auf Französisch.

VERANTWORTUNG:
Zu jeder deutschen Vorlage die übersetzte, mit denselben Platzhaltern
(:class:`opencivil.core.sprache.text.T`). Was hier fehlt, kommt deutsch an.
"""

from __future__ import annotations

from typing import Dict

#: Einzahl auch bei 0 und 1.5 (:data:`opencivil.core.sprache.text.EINZAHL`).
EINZAHL = "unter_zwei"

SAETZE: Dict[str, str] = {
    "und": "et",
    "oder": "ou",
}
