# Die Sätze aus opencivil/analytisch/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Die Stelle {x} liegt nicht auf dem Stab.": "Position {x} does not lie on the [Stab:sg].",
    (
        "Fall «{fall}»: ein unendlich steifer Stab müsste sich verformen, und eine Kraft würde "
        "unendlich. Dort EI oder EA mit einem Faktor statt ∞ angeben."):
        (
            "Case “{fall}”: an infinitely stiff [Stab:sg] would have to deform, and a force would "
            "become infinite. There, give EI or EA as a factor instead of ∞."),
    "Kein Stab – es gibt nichts zu rechnen.": "No [Stab:sg] – there is nothing to calculate.",
    "Zu gross für allgemeine Formeln – unter «Vereinfachen» eine Bezugsgrösse wählen.":
        "Too large for general formulas – choose a reference quantity under “Simplify”.",
    "die Last reicht von {von} bis {bis} der Stablänge; möglich ist 0 bis 1.":
        (
            "the [Last:sg] runs from {von} to {bis} of the [Stab:sg] length; only 0 to 1 is "
            "possible."),
    "die Last steht bei {von} der Stablänge; möglich ist 0 bis 1.":
        "the [Last:sg] acts at {von} of the [Stab:sg] length; only 0 to 1 is possible.",
    "ein Linienmoment gibt es im Balkensystem analytisch nicht.":
        "there is no line [Moment:sg] in the analytical [Balkensystem:sg].",
}
