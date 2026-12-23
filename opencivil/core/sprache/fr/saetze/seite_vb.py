# Die Sätze aus web/js/vb*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Ansicht und Schnitt": "[Ansicht:Sg] et [Schnitt:sg]",
    "Ansicht und Schnitt der Verbindung {name}":
        "[Ansicht:Sg] et [Schnitt:sg] de l’assemblage {name}",
    "Masse in mm.": "Dimensions en mm.",
    "Anzahl Bleche": "Nombre de [Blech:pl]",
    "Das Holz, das angeschlossen wird": "[Holz:Le] qui est assemblé",
    "Der Durchmesser der Stabdübel": "Le diamètre [Stabdübel:des]",
    "Der Stahl der Bleche": "L’acier [Blech:des]",
    "Gegen Querzug": "Contre [Querzug:le]",
    "Lage der Stabdübel": "Position [Stabdübel:des]",
    "Produkt und Datenblatt, aus denen der Widerstand kommt":
        "Produit et fiche technique d’où vient [Widerstand:le]",
    "Was das Holz gegen Aufreissen quer zur Faser hält":
        "Ce qui empêche [Holz:le] de se fendre perpendiculairement au fil",
    "Wie hoch die Stabdübel im Holz sitzen":
        "À quelle hauteur [Stabdübel:les] se trouvent dans [Holz:le]",
    "Wie viele Bleche im Holz stecken": "Combien de [Blech:pl] se trouvent dans [Holz:le]",
    "Wo die Schlitze in der Breite liegen": "Où les fentes se trouvent dans la largeur",
    "Der Beton unter der Stütze": "[Beton:Le] sous [Stütze:le]",
    "Der Stahl der Fussplatte und der Knagge": "L’acier [Fussplatte:du] et [Knagge:du]",
    "Der Stahl der Stütze": "L’acier [Stütze:du]",
    "Druck in die Platte": "Compression dans [Fussplatte:le]",
    "In welcher Richtung die Querkraft wirkt": "Dans quelle direction agit [Querkraft:le]",
    "Richtung von V": "Direction de V",
    "Was V hält": "Ce qui tient V",
    "Wie der Druck der Stütze in die Fussplatte geht":
        "Comment la compression [Stütze:du] passe dans [Fussplatte:le]",
    "Wie die Querkraft in den Beton kommt": "Comment [Querkraft:le] passe dans [Beton:le]",
}
