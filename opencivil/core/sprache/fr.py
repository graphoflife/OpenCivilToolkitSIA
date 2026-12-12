"""
opencivil/core/sprache/fr.py -- die Sätze auf Französisch.

VERANTWORTUNG:
Zu jeder deutschen Vorlage die übersetzte, mit denselben Platzhaltern
(:class:`opencivil.core.sprache.text.T`), und zu jedem Begriff des Lexikons
sein Wort (:mod:`opencivil.core.sprache.lexikon`). Was hier fehlt, kommt
deutsch an. Ein Wort ohne Quelle ist noch nicht nachgeschlagen.
"""

from __future__ import annotations

from typing import Dict, FrozenSet

from opencivil.core.sprache.formen import Wort

#: Einzahl auch bei 0 und 1.5 (:data:`opencivil.core.sprache.text.EINZAHL`).
EINZAHL = "unter_zwei"

#: Die Wörter aus einem Buchstaben: am Satzanfang gross, kein Formelzeichen
#: (:func:`opencivil.core.sprache.text.satzanfang`).
EINBUCHSTABIG: FrozenSet[str] = frozenset({"à", "a", "y"})

#: Die Begriffe des Lexikons, je nach ihrer deutschen Einzahl.
WOERTER: Dict[str, Wort] = {
    "Beton": Wort("béton", "bétons", "m"),
    "Betonstahl": Wort("acier d’armature", "aciers d’armature", "m"),
    "Baustahl": Wort("acier de construction", "aciers de construction", "m"),
    "Spannstahl": Wort("acier de précontrainte", "aciers de précontrainte", "m"),
    "Holz": Wort("bois", "bois", "m"),
    "Profilblechstahl": Wort("acier pour tôles profilées", "aciers pour tôles profilées", "m"),
    "Flüssigkeit": Wort("liquide", "liquides", "m"),
    "Mauerwerk": Wort("maçonnerie", "maçonneries", "f"),
}

SAETZE: Dict[str, str] = {
    "und": "et",
    "oder": "ou",
    "{art:m=Neuer|f=Neue|n=Neues} {art}":
        "{art:m=Nouveau|m'=Nouvel|f=Nouvelle} {art}",
    "{art:m=Eigener|f=Eigene|n=Eigenes} {art}":
        "{art:Sg} {art:m=personnalisé|f=personnalisée}",
    "{art:einen}":
        "{art:un}",
    "{art:keinen}":
        "{art:aucun}",
    "{art:kein}":
        "{art:aucun}",
    "{arten:kein}":
        "{arten:aucun}",
}
