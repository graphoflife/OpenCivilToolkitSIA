# Die Sätze aus web/js/eb*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Am Fuss, je Teil des Kerns: sein Anteil an I, Querkraft und Moment":
        "Al piede, per parte [Kern:del]: la sua quota di I, [Querkraft:sg] e [Moment:sg]",
    "Anteil {richtung}": "Quota {richtung}",
    "Ersatzkräfte des Gebäudes {name}": "[Ersatzkraft:Pl] [Gebäude:del] {name}",
    "Kern, Querkraft und Moment": "[Kern:Sg], [Querkraft:sg] e [Moment:sg]",
    "Kern, Querkraft und Moment des Gebäudes {name}":
        "[Kern:Sg], [Querkraft:sg] e [Moment:sg] [Gebäude:del] {name}",
    "Richtung {richtung}": "Direzione {richtung}",
}
