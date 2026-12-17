# Die Sätze aus web/js/analytisch*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Allgemein behält jede Formel EI und EA; in EI oder in EA steht alles in diesem einen "
        "Zeichen"):
        (
            "Generale mantiene EI e EA in ogni formula; in EI o in EA tutto si scrive in "
            "quest’unico simbolo"),
    (
        "Allgemein behält jede Formel q, F und M; in q, F oder M steht jede Last in diesem einen "
        "Zeichen"):
        (
            "Generale mantiene q, F e M in ogni formula; in q, F o M ogni [Last:sg] si scrive in "
            "quest’unico simbolo"),
    "Damit: {gleichungen}": "Quindi: {gleichungen}",
    "Das Verhältnis {verhaeltnis} – eine genaue Zahl, etwa 1000 oder 1/2":
        "Il rapporto {verhaeltnis} – un numero esatto, ad esempio 1000 o 1/2",
    "Die Formeln bleiben allgemein – diese Verhältnisse gelten nur für die Zeichnung:":
        "Le formule restano generali – questi rapporti valgono solo per [Zeichnung:il]:",
    "Die Formeln setzen diese Verhältnisse ein:": "Le formule usano questi rapporti:",
    "Lasten in": "[Last:Pl] in",
    "Steifigkeiten in": "[Steifigkeit:Pl] in",
    "Vereinfachen": "Semplifica",
    "in {bezuege}": "in {bezuege}",
}
