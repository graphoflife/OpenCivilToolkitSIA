# Die Sätze aus web/js/api*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Fehler {status}": "Erreur {status}",
    "Kern: Python {fassung} im Browser": "Moteur : Python {fassung} dans le navigateur",
    "Kern: lokaler Server": "Moteur : serveur local",
    "Rechenkern nicht erreichbar.": "Moteur de [Berechnung:sg] injoignable.",
    "Rechenkern noch nicht bereit.": "Moteur de [Berechnung:sg] pas encore prêt.",
    "Rechenkern wird gesucht …": "Recherche du moteur de [Berechnung:sg] …",
    "Unlesbare Antwort ({status})": "Réponse illisible ({status})",
}
