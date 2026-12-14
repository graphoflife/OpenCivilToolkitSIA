# Die Sätze aus web/js/standort*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Baugrundklasse": "[Baugrundklasse:Sg]",
    "Bauwerksklasse": "[Bauwerksklasse:Sg]",
    "Die Klasse des Baugrunds am Standort": "The [Baugrundklasse:sg] at the site",
    "Die Zone des Standorts": "The zone of the site",
    "Erdbebenzone": "[Erdbebenzone:Sg]",
    "Wie wichtig das Gebäude nach einem Beben ist":
        "How important the [Gebäude:sg] is after an [Erdbeben:sg]",
    "Zone {zone}, Baugrund {baugrund}, BWK {klasse}":
        "Zone {zone}, [Baugrundklasse:sg] {baugrund}, [Bauwerksklasse:sg] {klasse}",
}
