# Die Sätze aus web/js/kern*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abgebrochen.": "Aborted.",
    "Antwort des Rechenkerns unlesbar: {meldung}":
        "Response of the [Berechnung:sg] engine unreadable: {meldung}",
    "Faden nicht startbar": "Worker cannot start",
    "Python wird geladen …": "Loading Python …",
    "Rechenkern abgebrochen: {grund}": "[Berechnung:Sg] engine aborted: {grund}",
    "Rechenkern abgestürzt: {grund}": "[Berechnung:Sg] engine crashed: {grund}",
    "Rechenkern wird eingelesen …": "Reading in the [Berechnung:sg] engine …",
}
