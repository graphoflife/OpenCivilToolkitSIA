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
    (
        "Ein unendlich steifer Stab hat die Steifigkeit Ω, und jedes Ergebnis ist der Grenzwert "
        "für Ω → ∞ – dasselbe Ω für jeden solchen Stab. Sind starre Stäbe unter sich statisch "
        "unbestimmt, teilen sie die Kraft darum, als wären sie gleich steif."):
        (
            "[Stab:Un] infiniment rigide a pour [Steifigkeit:sg] Ω, et chaque [Ergebnis:sg] est la"
            " limite pour Ω → ∞ – le même Ω pour chacune de ces [Stab:pl]. Si des [Stab:pl] "
            "rigides sont hyperstatiques entre elles, elles se partagent donc la force comme si "
            "elles étaient également rigides."),
    "Extremwert": "valeur extrême",
    "Gesamtsteifigkeitsmatrix ohne Einheiten":
        "Matrice de [Steifigkeit:sg] globale sans [Einheit:pl]",
    "Ohne Einheiten": "Sans [Einheit:pl]",
    "Steifigkeitsmatrix eines Stabs der Länge ℓ, in seinen Achsen":
        "Matrice de [Steifigkeit:sg] d’[Stab:un] de longueur ℓ, dans ses [Achse:pl]",
    "Vereinfacht": "Simplifié",
    (
        "Wo «⋯» steht, ist die Formel zu lang, um sie zu lesen. Unter «Vereinfachen» eine "
        "Bezugsgrösse wählen."):
        (
            "Là où figure « ⋯ », la formule est trop longue pour être lue. Choisir une grandeur de"
            " référence sous « Simplifier »."),
    "{stab}: {von} ≤ x ≤ {bis}": "{stab} : {von} ≤ x ≤ {bis}",
    "überall": "partout",
    (
        "Gerechnet wird ohne Einheiten, mit L = 1 und EI = 1. Allgemein bleiben nur Verhältnisse "
        "wie EA·L²/EI; danach bekommt jedes Ergebnis seine Einheiten zurück."):
        (
            "On travaille sans [Einheit:pl], avec L = 1 et EI = 1. Seuls des quotients comme "
            "EA·L²/EI restent généraux ; ensuite, chaque [Ergebnis:sg] retrouve ses [Einheit:pl]."),
    (
        "Gleichgewicht am unverformten System (Theorie 1. Ordnung), ohne Schubverformung. "
        "Gerechnet wird genau, mit Brüchen und Wurzeln statt Kommazahlen."):
        (
            "[Gleichgewicht:Sg] sur le système non déformé (théorie du 1er ordre), sans "
            "[Verformung:sg] [Schub:de]. Les valeurs sont exactes, avec des fractions et des "
            "racines au lieu de nombres décimaux."),
    (
        "Wo «–» steht, hängt die Stelle davon ab, wie die Zeichen zueinander stehen, etwa F zu qL "
        "oder EA zu EI. Unter «Vereinfachen» lassen sie sich festlegen."):
        (
            "Là où figure « – », la position dépend de la relation entre les symboles, par exemple"
            " entre F et qL ou entre EA et EI. On peut les fixer sous « Simplifier »."),
    "Balkensystem analytisch": "[Balkensystem:Sg] analytique",
    "Balkensystem analytisch: {name}": "[Balkensystem:Sg] analytique : {name}",
    (
        "{stab_.name}: seine Länge lässt sich nicht genau rechnen, weil die Koordinaten seiner "
        "Knoten zu viele Stellen haben. Kürzere Brüche angeben, etwa 1/3 statt 0.3333333333333333."):
        (
            "{stab_.name} : sa longueur ne peut pas être calculée exactement, car les coordonnées "
            "de ses [Knoten:pl] ont trop de décimales. Saisir des fractions plus courtes, par "
            "exemple 1/3 au lieu de 0.3333333333333333."),
}
