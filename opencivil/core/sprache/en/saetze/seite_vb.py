# Die Sätze aus web/js/vb*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Ansicht und Schnitt": "[Ansicht:Sg] and [Schnitt:sg]",
    "Ansicht und Schnitt der Verbindung {name}":
        "[Ansicht:Sg] and [Schnitt:sg] of the connection {name}",
    "Masse in mm.": "Dimensions in mm.",
    "Anzahl Bleche": "Number of [Blech:pl]",
    "Das Holz, das angeschlossen wird": "The [Holz:sg] that is connected",
    "Der Durchmesser der Stabdübel": "The diameter of the [Stabdübel:pl]",
    "Der Stahl der Bleche": "The steel of the [Blech:pl]",
    "Gegen Querzug": "Against [Querzug:sg]",
    "Lage der Stabdübel": "Position of the [Stabdübel:pl]",
    "Produkt und Datenblatt, aus denen der Widerstand kommt":
        "Product and data sheet from which the [Widerstand:sg] is taken",
    "Was das Holz gegen Aufreissen quer zur Faser hält":
        "What holds the [Holz:sg] against splitting perpendicular to the grain",
    "Wie hoch die Stabdübel im Holz sitzen": "How high the [Stabdübel:pl] sit in the [Holz:sg]",
    "Wie viele Bleche im Holz stecken": "How many [Blech:pl] are in the [Holz:sg]",
    "Wo die Schlitze in der Breite liegen": "Where the slots lie across the width",
}
