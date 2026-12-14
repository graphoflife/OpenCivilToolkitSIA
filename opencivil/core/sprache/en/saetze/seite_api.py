# Die Sätze aus web/js/api*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Fehler {status}": "Error {status}",
    "Kern: Python {fassung} im Browser": "Engine: Python {fassung} in the browser",
    "Kern: lokaler Server": "Engine: local server",
    "Rechenkern nicht erreichbar.": "[Berechnung:Sg] engine not reachable.",
    "Rechenkern noch nicht bereit.": "[Berechnung:Sg] engine not ready yet.",
    "Rechenkern wird gesucht …": "Looking for the [Berechnung:sg] engine …",
    "Unlesbare Antwort ({status})": "Unreadable response ({status})",
}
