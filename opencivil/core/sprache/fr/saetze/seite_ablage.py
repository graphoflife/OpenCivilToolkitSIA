# Die Sätze aus web/js/ablage*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Kein lesbares JSON ({meldung}).": "JSON illisible ({meldung}).",
    "Projekte {datum}": "[Projekt:Pl] {datum}",
    "unlesbar|datei": "illisible",
    "vor-anpassung|datei": "avant-adaptation",
    "«{name}» ist keine brauchbare Projektdatei: {grund}":
        "« {name} » n’est pas un [Datei:sg] de [Projekt:sg] utilisable : {grund}",
}
