# Die Sätze aus web/js/baum*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Entfernen": "Supprimer",
    "Kopieren": "Copier",
    "Kopieren – die Kopie ist ein gewöhnlicher Eintrag":
        "Copier – la copie est [Eintrag:un] ordinaire",
    "Projekt wird geladen …": "Chargement [Projekt:du] …",
    "Zum Ausprobieren – nicht im Bericht, nach jedem Laden der Seite neu":
        "Pour essayer – pas dans [Bericht:le], neuf à chaque chargement de la page",
    "Zurücksetzen – die Sandbox beginnt neu": "Réinitialiser – le bac à sable recommence à zéro",
    "Etwas darin ist nicht erfüllt oder falsch": "Un point n’y est pas satisfait ou est erroné",
}
