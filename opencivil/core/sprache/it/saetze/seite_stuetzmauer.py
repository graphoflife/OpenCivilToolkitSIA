# Die Sätze aus web/js/stuetzmauer*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Der Beton der Mauer": "[Beton:Il] del muro",
    "Der Erddruck für Kippen, Gleiten und Grundbruch":
        "[Erddruck:Il] per il ribaltamento, [Gleiten:il] e [Grundbruch:il]",
    "Der Erddruck für die Resultierende im Kern und die Setzung":
        "[Erddruck:Il] per la risultante [Querschnittskern:nel] e per [Setzung:il]",
    "Für die Standsicherheit": "Per la stabilità",
    "Im Gebrauch": "In esercizio",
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
}
