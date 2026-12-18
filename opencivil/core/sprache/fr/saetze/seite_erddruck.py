# Die Sätze aus web/js/erddruck*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Danach richtet sich, welcher Erddruck auf die Wand wirkt":
        "Cela détermine quelle [Erddruck:sg] agit sur [Wand:le]",
    "Der Boden der Schicht – seine Raumlasten und seine Festigkeit gelten für sie":
        "[Boden:Le] de la couche – ses [Raumlast:pl] et sa [Scherfestigkeit:sg] valent pour elle",
    "Ob die Wand Reibung aufnimmt": "Si [Wand:le] reprend du frottement",
    "Ob hinter der Wand Grundwasser steht": "S’il y a [Grundwasser:du] derrière [Wand:le]",
    "Was gilt, wo die Kohäsion den aktiven Erddruck rechnerisch unter null drückt":
        "Ce qui s’applique là où [Kohäsion:le] ferait passer [Erddruck:le] active sous zéro",
    "Wie weit die Wand nachgibt": "Dans quelle mesure [Wand:le] cède",
}
