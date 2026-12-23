# Die Sätze aus web/js/vb*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Ansicht und Schnitt": "[Ansicht:Sg] e [Schnitt:sg]",
    "Ansicht und Schnitt der Verbindung {name}":
        "[Ansicht:Sg] e [Schnitt:sg] del collegamento {name}",
    "Masse in mm.": "Dimensioni in mm.",
    "Anzahl Bleche": "Numero di [Blech:pl]",
    "Das Holz, das angeschlossen wird": "[Holz:Il] che viene collegato",
    "Der Durchmesser der Stabdübel": "Il diametro [Stabdübel:dei]",
    "Der Stahl der Bleche": "L’acciaio [Blech:dei]",
    "Gegen Querzug": "Contro [Querzug:il]",
    "Lage der Stabdübel": "Posizione [Stabdübel:dei]",
    "Produkt und Datenblatt, aus denen der Widerstand kommt":
        "Prodotto e scheda tecnica da cui proviene [Widerstand:il]",
    "Was das Holz gegen Aufreissen quer zur Faser hält":
        "Ciò che impedisce [Holz:al] di fendersi perpendicolarmente alla fibratura",
    "Wie hoch die Stabdübel im Holz sitzen": "A quale altezza [Stabdübel:i] si trovano [Holz:nel]",
    "Wie viele Bleche im Holz stecken": "Quante [Blech:pl] si trovano [Holz:nel]",
    "Wo die Schlitze in der Breite liegen": "Dove si trovano gli intagli nella larghezza",
    "Der Beton unter der Stütze": "[Beton:Il] sotto [Stütze:il]",
    "Der Stahl der Fussplatte und der Knagge": "L’acciaio [Fussplatte:del] e [Knagge:del]",
    "Der Stahl der Stütze": "L’acciaio [Stütze:del]",
    "Druck in die Platte": "Compressione [Fussplatte:nel]",
    "In welcher Richtung die Querkraft wirkt": "In quale direzione agisce [Querkraft:il]",
    "Richtung von V": "Direzione di V",
    "Was V hält": "Che cosa tiene V",
    "Wie der Druck der Stütze in die Fussplatte geht":
        "Come la compressione [Stütze:del] passa [Fussplatte:nel]",
    "Wie die Querkraft in den Beton kommt": "Come [Querkraft:il] passa [Beton:nel]",
}
