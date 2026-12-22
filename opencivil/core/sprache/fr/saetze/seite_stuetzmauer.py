# Die Sätze aus web/js/stuetzmauer*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Der Beton der Mauer": "[Beton:Le] du mur",
    "Der Erddruck für Kippen, Gleiten und Grundbruch":
        "[Erddruck:Le] pour le basculement, [Gleiten:le] et [Grundbruch:le]",
    "Der Erddruck für die Resultierende im Kern und die Setzung":
        "[Erddruck:Le] pour la résultante dans [Querschnittskern:le] et pour [Setzung:le]",
    "Für die Standsicherheit": "Pour la stabilité",
    "Im Gebrauch": "En service",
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
}
