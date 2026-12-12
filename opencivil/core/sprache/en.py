"""
opencivil/core/sprache/en.py -- die Sätze auf Englisch.

VERANTWORTUNG:
Zu jeder deutschen Vorlage die übersetzte, mit denselben Platzhaltern
(:class:`opencivil.core.sprache.text.T`), und zu jedem Begriff des Lexikons
sein Wort (:mod:`opencivil.core.sprache.lexikon`). Was hier fehlt, kommt
deutsch an. Ein Wort ohne Quelle ist noch nicht nachgeschlagen.
"""

from __future__ import annotations

from typing import Dict, FrozenSet

from opencivil.core.sprache.formen import Wort

#: Einzahl nur bei 1 (:data:`opencivil.core.sprache.text.EINZAHL`).
EINZAHL = "eins"

#: Die Wörter aus einem Buchstaben: am Satzanfang gross, kein Formelzeichen
#: (:func:`opencivil.core.sprache.text.satzanfang`).
EINBUCHSTABIG: FrozenSet[str] = frozenset({"a", "I"})

#: Die Begriffe des Lexikons, je nach ihrer deutschen Einzahl.
WOERTER: Dict[str, Wort] = {
    "Beton": Wort("concrete", "concretes", ""),
    "Betonstahl": Wort("reinforcing steel", "reinforcing steels", ""),
    "Baustahl": Wort("structural steel", "structural steels", ""),
    "Spannstahl": Wort("prestressing steel", "prestressing steels", ""),
    "Holz": Wort("timber", "timbers", ""),
    "Profilblechstahl": Wort("profiled sheet steel", "profiled sheet steels", ""),
    "Flüssigkeit": Wort("liquid", "liquids", ""),
    "Mauerwerk": Wort("masonry", "masonry", ""),
}

SAETZE: Dict[str, str] = {
    "und": "and",
    "oder": "or",
    "{art:m=Neuer|f=Neue|n=Neues} {art}":
        "New {art}",
    "{art:m=Eigener|f=Eigene|n=Eigenes} {art}":
        "Custom {art}",
    "{art:einen}":
        "{art:a}",
    "{art:keinen}":
        "no {art}",
    "{art:kein}":
        "no {art}",
    "{arten:kein}":
        "no {arten}",
}
