# Die Sätze aus web/js/kern*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abgebrochen.": "Interrotto.",
    "Antwort des Rechenkerns unlesbar: {meldung}":
        "Risposta del motore di [Berechnung:sg] illeggibile: {meldung}",
    "Faden nicht startbar": "Il thread non può avviarsi",
    "Python wird geladen …": "Caricamento di Python …",
    "Rechenkern abgebrochen: {grund}": "Motore di [Berechnung:sg] interrotto: {grund}",
    "Rechenkern abgestürzt: {grund}": "Motore di [Berechnung:sg] bloccato: {grund}",
    "Rechenkern wird eingelesen …": "Lettura del motore di [Berechnung:sg] …",
}
