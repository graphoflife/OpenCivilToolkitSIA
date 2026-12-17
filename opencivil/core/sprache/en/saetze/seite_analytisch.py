# Die Sätze aus web/js/analytisch*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Allgemein behält jede Formel EI und EA; in EI oder in EA steht alles in diesem einen "
        "Zeichen"):
        (
            "General keeps EI and EA in every formula; in EI or in EA, everything is written in "
            "this one symbol"),
    (
        "Allgemein behält jede Formel q, F und M; in q, F oder M steht jede Last in diesem einen "
        "Zeichen"):
        (
            "General keeps q, F and M in every formula; in q, F or M, every [Last:sg] is written "
            "in this one symbol"),
    "Damit: {gleichungen}": "Thus: {gleichungen}",
    "Das Verhältnis {verhaeltnis} – eine genaue Zahl, etwa 1000 oder 1/2":
        "The ratio {verhaeltnis} – an exact number, for example 1000 or 1/2",
    "Die Formeln bleiben allgemein – diese Verhältnisse gelten nur für die Zeichnung:":
        "The formulas stay general – these ratios apply only to the [Zeichnung:sg]:",
    "Die Formeln setzen diese Verhältnisse ein:": "The formulas use these ratios:",
    "Lasten in": "[Last:Pl] in",
    "Steifigkeiten in": "[Steifigkeit:Pl] in",
    "Vereinfachen": "Simplify",
    "in {bezuege}": "in {bezuege}",
}
