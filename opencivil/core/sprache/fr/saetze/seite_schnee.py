# Die Sätze aus web/js/schnee*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Der Schnee auf dem Dach": "[Schnee:Le] sur [Dach:le]",
    "Die Form des Dachs im Schnitt": "La forme [Dach:du] en [Schnitt:sg]",
    "Höherer Bau daneben": "[Gebäude:Sg] plus haut à côté",
    "In der Karte der Norm, Anhang D, am Standort ablesen":
        "À lire sur la carte [Norm:du], annexe D, à l’endroit du site",
    "Ob das Dach an einen höheren Bau stösst": "Si [Dach:le] touche [Gebäude:un] plus haut",
    "Ob etwas den Schnee auf dem geneigten Dach hält":
        "Si quelque chose retient [Schnee:le] sur [Dach:le] en pente",
    "Wie der Wind das Dach trifft": "Comment [Wind:le] atteint [Dach:le]",
    "Zuschlag aus der Karte": "Supplément selon la carte",
    "Lage zum Wind": "Situation face [Wind:au]",
    "Beiwerte aus Tabelle": "Coefficients du tableau",
    "Gelände {gelaende}": "Terrain {gelaende}",
    "Geländekategorie": "[Geländekategorie:Sg]",
    "Ob zum Gebäude auch die Windlast gerechnet wird":
        "Si [Windlast:le] est aussi calculée pour [Gebäude:le]",
    "Staudruck aus der Karte, kN/m²": "[Staudruck:Sg] d’après la carte, kN/m²",
    "Welche Tabelle des Anhangs C gilt": "Quel tableau de l’annexe C est valable",
    "Wie rauh der Boden rundherum ist": "À quel point le terrain alentour est rugueux",
    "Wo Luft in das Gebäude dringt – danach richtet sich der Innendruck":
        "Par où l’air entre dans [Gebäude:le] – la pression intérieure en dépend",
    "In der Karte der Norm, Anhang E, am Standort ablesen":
        "À lire pour le site sur la carte [Norm:du], annexe E",
}
