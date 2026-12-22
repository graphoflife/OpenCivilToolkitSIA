# Die Sätze aus web/js/sw*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Lastmodell {name}": "[Last:Sg] model {name}",
    "Schneelasten auf {name}": "[Schneelast:Pl] on {name}",
    "Schnee|last": "[Schnee:Sg]",
    "Grundriss, Wind {richtung}": "[Grundriss:Sg], [Wind:sg] {richtung}",
    "Schnitt, hintere Hälfte · h = {h} {einheit}": "[Schnitt:Sg], rear half · h = {h} {einheit}",
    "Winddrücke auf {name}": "[Wind:Sg] pressures on {name}",
    "Wind|last": "[Wind:Sg]",
    "Woher der Wind kommt": "Where the [Wind:sg] comes from",
    "innen": "inside",
}
