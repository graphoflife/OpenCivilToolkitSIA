# Die Sätze aus web/js/standort*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Baugrundklasse": "[Baugrundklasse:Sg]",
    "Bauwerksklasse": "[Bauwerksklasse:Sg]",
    "Die Klasse des Baugrunds am Standort": "[Baugrundklasse:Il] del sito",
    "Die Zone des Standorts": "La zona del sito",
    "Erdbebenzone": "[Erdbebenzone:Sg]",
    "Wie wichtig das Gebäude nach einem Beben ist": "Importanza [Gebäude:del] dopo [Erdbeben:un]",
    "Zone {zone}, Baugrund {baugrund}, BWK {klasse}":
        "Zona {zone}, [Baugrundklasse:sg] {baugrund}, [Bauwerksklasse:sg] {klasse}",
}
