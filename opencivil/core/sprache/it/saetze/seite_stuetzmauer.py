# Die Sätze aus web/js/stuetzmauer*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Der Beton der Mauer": "[Beton:Il] del muro",
    "Der Erddruck für Kippen, Gleiten und Grundbruch":
        "[Erddruck:Il] per il ribaltamento, [Gleiten:il] e [Grundbruch:il]",
    "Für die Standsicherheit": "Per la stabilità",
    (
        "Noch keine Schicht – die Schichten von der Oberkante der Mauer nach unten eingeben, bis "
        "unter die Sohle."):
        (
            "Ancora nessuno strato – inserire gli strati dalla sommità del muro verso il basso, "
            "fin sotto [Fundamentsohle:il]."),
    "Ob hinter der Mauer Grundwasser steht": "Se dietro il muro c’è [Grundwasser:sg]",
    "keine Last": "[Last:nessun]",
    "mit Erdwiderstand": "con [Erdwiderstand:sg]",
    "Ob der Boden vor dem Fuss gegen das Gleiten hilft":
        "Se [Boden:il] davanti al piede aiuta contro [Gleiten:il]",
    "Der Stahl der Bewehrung": "L’acciaio [Bewehrung:del]",
    "Für Beton und Gebrauch": "Per [Beton:il] e l’esercizio",
    "Ob die Längseisen innerhalb oder ausserhalb der Eisen quer zur Mauer liegen":
        (
            "Se le barre longitudinali stanno all’interno o all’esterno di quelle trasversali al "
            "muro"),
    "Platte {stab}": "Soletta {stab}",
    "Wand {stab}": "[Wand:Sg] {stab}",
    "Bauart": "Tipo di costruzione",
    "Der Erddruck für den Beton, die Resultierende im Kern und die Setzung":
        "[Erddruck:Il] per [Beton:il], la risultante [Querschnittskern:nel] e [Setzung:il]",
    "Wie rau die Oberfläche ist, auf die weiter betoniert wird":
        "Quanto è ruvida la superficie su cui si continua a gettare",
    "Womit die Mauer den Boden hält": "Con che cosa il muro trattiene [Boden:il]",
}
