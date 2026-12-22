# Die Sätze aus web/js/stuetzmauer*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Der Beton der Mauer": "The [Beton:sg] of the retaining [Wand:sg]",
    "Der Erddruck für Kippen, Gleiten und Grundbruch":
        "The [Erddruck:sg] for overturning, [Gleiten:sg] and [Grundbruch:sg]",
    "Der Erddruck für die Resultierende im Kern und die Setzung":
        (
            "The [Erddruck:sg] for the resultant within the [Querschnittskern:sg] and the "
            "[Setzung:sg]"),
    "Für die Standsicherheit": "For stability",
    "Im Gebrauch": "In service",
    (
        "Noch keine Schicht – die Schichten von der Oberkante der Mauer nach unten eingeben, bis "
        "unter die Sohle."):
        (
            "No layer yet – enter the layers from the top of the retaining [Wand:sg] downwards, to"
            " below the [Fundamentsohle:sg]."),
    "Ob der Boden vor dem Fuss gegen das Gleiten hilft":
        "Whether the [Boden:sg] in front of the foot helps against [Gleiten:sg]",
    "Ob hinter der Mauer Grundwasser steht":
        "Whether there is [Grundwasser:sg] behind the retaining [Wand:sg]",
    "keine Last": "no [Last:sg]",
    "mit Erdwiderstand": "with [Erdwiderstand:sg]",
}
