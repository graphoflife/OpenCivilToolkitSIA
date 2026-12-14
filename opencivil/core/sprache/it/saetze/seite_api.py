# Die Sätze aus web/js/api*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Fehler {status}": "Errore {status}",
    "Kern: Python {fassung} im Browser": "Motore: Python {fassung} nel browser",
    "Kern: lokaler Server": "Motore: server locale",
    "Rechenkern nicht erreichbar.": "Motore di [Berechnung:sg] non raggiungibile.",
    "Rechenkern noch nicht bereit.": "Motore di [Berechnung:sg] non ancora pronto.",
    "Rechenkern wird gesucht …": "Ricerca del motore di [Berechnung:sg] …",
    "Unlesbare Antwort ({status})": "Risposta illeggibile ({status})",
}
