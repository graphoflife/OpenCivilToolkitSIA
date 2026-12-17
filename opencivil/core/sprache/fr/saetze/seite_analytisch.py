# Die Sätze aus web/js/analytisch*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Allgemein behält jede Formel EI und EA; in EI oder in EA steht alles in diesem einen "
        "Zeichen"):
        (
            "Général garde EI et EA dans chaque formule ; en EI ou en EA, tout s’écrit dans ce "
            "seul symbole"),
    (
        "Allgemein behält jede Formel q, F und M; in q, F oder M steht jede Last in diesem einen "
        "Zeichen"):
        (
            "Général garde q, F et M dans chaque formule ; en q, F ou M, chaque [Last:sg] s’écrit "
            "dans ce seul symbole"),
    "Damit: {gleichungen}": "Ainsi : {gleichungen}",
    "Das Verhältnis {verhaeltnis} – eine genaue Zahl, etwa 1000 oder 1/2":
        "Le quotient {verhaeltnis} – un nombre exact, par exemple 1000 ou 1/2",
    "Die Formeln bleiben allgemein – diese Verhältnisse gelten nur für die Zeichnung:":
        "Les formules restent générales – ces quotients ne valent que pour [Zeichnung:le] :",
    "Die Formeln setzen diese Verhältnisse ein:": "Les formules utilisent ces quotients :",
    "Lasten in": "[Last:Pl] en",
    "Steifigkeiten in": "[Steifigkeit:Pl] en",
    "Vereinfachen": "Simplifier",
    "in {bezuege}": "en {bezuege}",
}
