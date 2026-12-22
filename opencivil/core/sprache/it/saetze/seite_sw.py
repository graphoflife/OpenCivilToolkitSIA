# Die Sätze aus web/js/sw*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Lastmodell {name}": "Schema di [Last:sg] {name}",
    "Schneelasten auf {name}": "[Schneelast:Pl] su {name}",
    "Schnee|last": "[Schnee:Sg]",
    "Grundriss, Wind {richtung}": "[Grundriss:Sg], [Wind:sg] {richtung}",
    "Schnitt, hintere Hälfte · h = {h} {einheit}":
        "[Schnitt:Sg], metà posteriore · h = {h} {einheit}",
    "Winddrücke auf {name}": "Pressioni [Wind:del] su {name}",
    "Wind|last": "[Wind:Sg]",
    "Woher der Wind kommt": "Da dove viene [Wind:il]",
    "innen": "interno",
}
