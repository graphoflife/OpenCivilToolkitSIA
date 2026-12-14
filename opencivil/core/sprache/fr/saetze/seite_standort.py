# Die Sätze aus web/js/standort*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Baugrundklasse": "[Baugrundklasse:Sg]",
    "Bauwerksklasse": "[Bauwerksklasse:Sg]",
    "Die Klasse des Baugrunds am Standort": "[Baugrundklasse:Le] du site",
    "Die Zone des Standorts": "La zone du site",
    "Erdbebenzone": "[Erdbebenzone:Sg]",
    "Wie wichtig das Gebäude nach einem Beben ist": "Importance [Gebäude:du] après [Erdbeben:un]",
    "Zone {zone}, Baugrund {baugrund}, BWK {klasse}":
        "Zone {zone}, [Baugrundklasse:sg] {baugrund}, [Bauwerksklasse:sg] {klasse}",
}
