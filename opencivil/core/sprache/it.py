"""
opencivil/core/sprache/it.py -- die Sätze auf Italienisch.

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
EINBUCHSTABIG: FrozenSet[str] = frozenset({"a", "e", "è", "i", "o"})

#: Die Begriffe des Lexikons, je nach ihrer deutschen Einzahl.
WOERTER: Dict[str, Wort] = {
    "Beton": Wort("calcestruzzo", "calcestruzzi", "m"),
    "Betonstahl": Wort("acciaio d’armatura", "acciai d’armatura", "m"),
    "Baustahl": Wort("acciaio da costruzione", "acciai da costruzione", "m"),
    "Spannstahl": Wort("acciaio da precompressione", "acciai da precompressione", "m"),
    "Holz": Wort("legno", "legni", "m"),
    "Profilblechstahl": Wort("acciaio per lamiere grecate", "acciai per lamiere grecate", "m"),
    "Flüssigkeit": Wort("liquido", "liquidi", "m"),
    "Mauerwerk": Wort("muratura", "murature", "f"),
}

SAETZE: Dict[str, str] = {
    "und": "e",
    "oder": "o",
    "{art:m=Neuer|f=Neue|n=Neues} {art}":
        "{art:m=Nuovo|f=Nuova} {art}",
    "{art:m=Eigener|f=Eigene|n=Eigenes} {art}":
        "{art:Sg} {art:m=personalizzato|f=personalizzata}",
    "{art:einen}":
        "{art:un}",
    "{art:keinen}":
        "{art:nessun}",
    "{art:kein}":
        "{art:nessun}",
    "{arten:kein}":
        "{arten:nessun}",
}
