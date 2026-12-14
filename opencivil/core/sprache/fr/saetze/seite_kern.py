# Die Sätze aus web/js/kern*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abgebrochen.": "Interrompu.",
    "Antwort des Rechenkerns unlesbar: {meldung}":
        "Réponse du moteur de [Berechnung:sg] illisible : {meldung}",
    "Faden nicht startbar": "Le fil d’exécution ne peut pas démarrer",
    "Python wird geladen …": "Chargement de Python …",
    "Rechenkern abgebrochen: {grund}": "Moteur de [Berechnung:sg] interrompu : {grund}",
    "Rechenkern abgestürzt: {grund}": "Moteur de [Berechnung:sg] arrêté brutalement : {grund}",
    "Rechenkern wird eingelesen …": "Lecture du moteur de [Berechnung:sg] …",
}
