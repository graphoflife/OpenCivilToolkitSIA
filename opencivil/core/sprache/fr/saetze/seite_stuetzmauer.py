# Die Sätze aus web/js/stuetzmauer*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Der Beton der Mauer": "[Beton:Le] du mur",
    "Der Erddruck für Kippen, Gleiten und Grundbruch":
        "[Erddruck:Le] pour le basculement, [Gleiten:le] et [Grundbruch:le]",
    "Für die Standsicherheit": "Pour la stabilité",
    (
        "Noch keine Schicht – die Schichten von der Oberkante der Mauer nach unten eingeben, bis "
        "unter die Sohle."):
        (
            "Pas encore de couche – saisir les couches depuis le haut du mur vers le bas, jusque "
            "sous [Fundamentsohle:le]."),
    "Ob der Boden vor dem Fuss gegen das Gleiten hilft":
        "Si [Boden:le] devant le pied aide contre [Gleiten:le]",
    "Ob hinter der Mauer Grundwasser steht": "S’il y a de l’eau souterraine derrière le mur",
    "keine Last": "[Last:aucun]",
    "mit Erdwiderstand": "avec [Erdwiderstand:sg]",
    "Der Stahl der Bewehrung": "L’acier de [Bewehrung:le]",
    "Für Beton und Gebrauch": "Pour [Beton:le] et le service",
    "Ob die Längseisen innerhalb oder ausserhalb der Eisen quer zur Mauer liegen":
        (
            "Si [Stab:les] longitudinales sont à l’intérieur ou à l’extérieur de celles "
            "perpendiculaires au mur"),
    "Platte {stab}": "Semelle {stab}",
    "Wand {stab}": "[Wand:Sg] {stab}",
    "Bauart": "Type de construction",
    "Der Erddruck für den Beton, die Resultierende im Kern und die Setzung":
        "[Erddruck:Le] pour [Beton:le], la résultante dans [Querschnittskern:le] et [Setzung:le]",
    "Wie rau die Oberfläche ist, auf die weiter betoniert wird":
        "Rugosité de la surface sur laquelle on continue de bétonner",
    "Womit die Mauer den Boden hält": "Par quoi le mur retient [Boden:le]",
}
