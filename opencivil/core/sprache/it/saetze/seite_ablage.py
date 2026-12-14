# Die Sätze aus web/js/ablage*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Kein lesbares JSON ({meldung}).": "JSON non leggibile ({meldung}).",
    "Projekte {datum}": "[Projekt:Pl] {datum}",
    "unlesbar|datei": "illeggibile",
    "vor-anpassung|datei": "prima-adattamento",
    "«{name}» ist keine brauchbare Projektdatei: {grund}":
        "«{name}» non è un [Datei:sg] di [Projekt:sg] utilizzabile: {grund}",
}
