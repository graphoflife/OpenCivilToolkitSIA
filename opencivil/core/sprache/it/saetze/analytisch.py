# Die Sätze aus opencivil/analytisch/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Die Stelle {x} liegt nicht auf dem Stab.": "La posizione {x} non si trova [Stab:sul].",
    (
        "Fall «{fall}»: ein unendlich steifer Stab müsste sich verformen, und eine Kraft würde "
        "unendlich. Dort EI oder EA mit einem Faktor statt ∞ angeben."):
        (
            "Caso «{fall}»: [Stab:un] infinitamente rigida dovrebbe deformarsi, e una forza "
            "diventerebbe infinita. Lì indicare EI o EA con un fattore invece di ∞."),
    "Kein Stab – es gibt nichts zu rechnen.": "[Stab:Nessun] – non c’è nulla da calcolare.",
    "Zu gross für allgemeine Formeln – unter «Vereinfachen» eine Bezugsgrösse wählen.":
        (
            "Troppo grande per formule generali – scegliere una grandezza di riferimento in "
            "«Semplifica»."),
    "die Last reicht von {von} bis {bis} der Stablänge; möglich ist 0 bis 1.":
        (
            "[Last:il] va da {von} a {bis} della lunghezza [Stab:del]; sono possibili solo valori "
            "da 0 a 1."),
    "die Last steht bei {von} der Stablänge; möglich ist 0 bis 1.":
        (
            "[Last:il] si trova a {von} della lunghezza [Stab:del]; sono possibili solo valori da "
            "0 a 1."),
    "ein Linienmoment gibt es im Balkensystem analytisch nicht.":
        "[Balkensystem:nel] analitico non esiste [Moment:un] lineare.",
}
