"""
opencivil/core/sprache/de.py -- Deutsch, die Sprache, in der jeder Satz
entsteht.

VERANTWORTUNG:
Jede Vorlage ist deutsch (:class:`opencivil.core.sprache.text.T`), darum
stehen hier keine Sätze: nur die Regel der Einzahl und die deutschen Wörter
des Lexikons (:mod:`opencivil.core.sprache.lexikon`), mit ihrem Geschlecht.
Massgebend ist die deutsche Fassung.

Bis 2026-12-12 trug jede Materialart ihr Geschlecht selbst
(:class:`opencivil.material.arten.Materialart`).
"""

from __future__ import annotations

from typing import Dict, FrozenSet

from opencivil.core.sprache.formen import Wort

#: Einzahl nur bei 1 (:data:`opencivil.core.sprache.text.EINZAHL`).
EINZAHL = "eins"

#: Kein deutsches Wort hat nur einen Buchstaben: einer allein ist ein
#: Formelzeichen (:func:`opencivil.core.sprache.text.satzanfang`).
EINBUCHSTABIG: FrozenSet[str] = frozenset()

#: Die Begriffe des Lexikons; ein Begriff heisst nach seiner Einzahl hier.
WOERTER: Dict[str, Wort] = {
    "Beton": Wort("Beton", "Betone", "m"),
    "Betonstahl": Wort("Betonstahl", "Betonstähle", "m"),
    "Baustahl": Wort("Baustahl", "Baustähle", "m"),
    "Spannstahl": Wort("Spannstahl", "Spannstähle", "m"),
    "Holz": Wort("Holz", "Hölzer", "n"),
    "Profilblechstahl": Wort("Profilblechstahl", "Profilblechstähle", "m"),
    "Flüssigkeit": Wort("Flüssigkeit", "Flüssigkeiten", "f"),
    "Mauerwerk": Wort("Mauerwerk", "Mauerwerke", "n"),
}
