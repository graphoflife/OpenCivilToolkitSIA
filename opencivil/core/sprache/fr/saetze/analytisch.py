# Die Sätze aus opencivil/analytisch/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Die Stelle {x} liegt nicht auf dem Stab.": "La position {x} ne se trouve pas sur [Stab:le].",
    (
        "Fall «{fall}»: ein unendlich steifer Stab müsste sich verformen, und eine Kraft würde "
        "unendlich. Dort EI oder EA mit einem Faktor statt ∞ angeben."):
        (
            "Cas « {fall} » : [Stab:un] infiniment rigide devrait se déformer, et une force "
            "deviendrait infinie. Y indiquer EI ou EA par un facteur au lieu de ∞."),
    "Kein Stab – es gibt nichts zu rechnen.": "[Stab:Aucun] – il n’y a rien à calculer.",
    "Zu gross für allgemeine Formeln – unter «Vereinfachen» eine Bezugsgrösse wählen.":
        (
            "Trop grand pour des formules générales – choisir une grandeur de référence sous "
            "« Simplifier »."),
    "die Last reicht von {von} bis {bis} der Stablänge; möglich ist 0 bis 1.":
        (
            "[Last:le] va de {von} à {bis} de la longueur [Stab:du] ; seules les valeurs de 0 à 1 "
            "sont possibles."),
    "die Last steht bei {von} der Stablänge; möglich ist 0 bis 1.":
        (
            "[Last:le] se trouve à {von} de la longueur [Stab:du] ; seules les valeurs de 0 à 1 "
            "sont possibles."),
    "ein Linienmoment gibt es im Balkensystem analytisch nicht.":
        "il n’y a pas de [Moment:sg] linéique dans le [Balkensystem:sg] analytique.",
}
