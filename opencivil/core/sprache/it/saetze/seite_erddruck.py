# Die Sätze aus web/js/erddruck*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Danach richtet sich, welcher Erddruck auf die Wand wirkt":
        "Da ciò dipende quale [Erddruck:sg] agisce [Wand:sul]",
    "Der Boden der Schicht – seine Raumlasten und seine Festigkeit gelten für sie":
        (
            "[Boden:Il] dello strato – i suoi [Raumlast:pl] e la sua [Scherfestigkeit:sg] valgono "
            "per esso"),
    "Ob die Wand Reibung aufnimmt": "Se [Wand:il] assorbe attrito",
    "Ob hinter der Wand Grundwasser steht": "Se dietro [Wand:il] c’è [Grundwasser:sg]",
    "Was gilt, wo die Kohäsion den aktiven Erddruck rechnerisch unter null drückt":
        "Cosa vale dove [Kohäsion:il] porterebbe [Erddruck:il] attiva sotto zero",
    "Wie weit die Wand nachgibt": "Quanto cede [Wand:il]",
}
