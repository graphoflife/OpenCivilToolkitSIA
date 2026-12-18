# Die Sätze aus web/js/erddruck*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Danach richtet sich, welcher Erddruck auf die Wand wirkt":
        "This decides which [Erddruck:sg] acts on the [Wand:sg]",
    "Der Boden der Schicht – seine Raumlasten und seine Festigkeit gelten für sie":
        "The [Boden:sg] of the layer – its [Raumlast:pl] and its strength apply to it",
    "Ob die Wand Reibung aufnimmt": "Whether the [Wand:sg] takes up friction",
    "Ob hinter der Wand Grundwasser steht":
        "Whether there is [Grundwasser:sg] behind the [Wand:sg]",
    "Was gilt, wo die Kohäsion den aktiven Erddruck rechnerisch unter null drückt":
        "What applies where the [Kohäsion:sg] would push the active [Erddruck:sg] below zero",
    "Wie weit die Wand nachgibt": "How far the [Wand:sg] yields",
}
