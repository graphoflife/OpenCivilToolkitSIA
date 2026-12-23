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
}
