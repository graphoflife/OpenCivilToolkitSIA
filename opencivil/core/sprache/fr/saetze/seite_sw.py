# Die Sätze aus web/js/sw*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Lastmodell {name}": "Schéma [Last:de] {name}",
    "Schneelasten auf {name}": "[Schneelast:Pl] sur {name}",
    "Schnee|last": "[Schnee:Sg]",
    "Grundriss, Wind {richtung}": "[Grundriss:Sg], [Wind:sg] {richtung}",
    "Schnitt, hintere Hälfte · h = {h} {einheit}":
        "[Schnitt:Sg], moitié arrière · h = {h} {einheit}",
    "Winddrücke auf {name}": "Pressions [Wind:du] sur {name}",
    "Wind|last": "[Wind:Sg]",
    "Woher der Wind kommt": "D’où vient [Wind:le]",
    "innen": "intérieur",
}
