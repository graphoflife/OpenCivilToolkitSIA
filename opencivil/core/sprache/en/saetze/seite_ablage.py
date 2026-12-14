# Die Sätze aus web/js/ablage*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Kein lesbares JSON ({meldung}).": "No readable JSON ({meldung}).",
    "Projekte {datum}": "[Projekt:Pl] {datum}",
    "unlesbar|datei": "unreadable",
    "vor-anpassung|datei": "before-adjustment",
    "«{name}» ist keine brauchbare Projektdatei: {grund}":
        "“{name}” is not a usable [Projekt:sg] [Datei:sg]: {grund}",
}
