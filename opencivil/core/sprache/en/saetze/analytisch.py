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
    (
        "Ein unendlich steifer Stab hat die Steifigkeit Ω, und jedes Ergebnis ist der Grenzwert "
        "für Ω → ∞ – dasselbe Ω für jeden solchen Stab. Sind starre Stäbe unter sich statisch "
        "unbestimmt, teilen sie die Kraft darum, als wären sie gleich steif."):
        (
            "An infinitely stiff [Stab:sg] has the [Steifigkeit:sg] Ω, and every [Ergebnis:sg] is "
            "the limit for Ω → ∞ – the same Ω for every such [Stab:sg]. Where rigid [Stab:pl] are "
            "statically indeterminate among themselves, they therefore share the force as if they "
            "were equally stiff."),
    "Extremwert": "extreme value",
    "Gesamtsteifigkeitsmatrix ohne Einheiten":
        "Global [Steifigkeit:sg] matrix without [Einheit:pl]",
    "Ohne Einheiten": "Without [Einheit:pl]",
    "Steifigkeitsmatrix eines Stabs der Länge ℓ, in seinen Achsen":
        "[Steifigkeit:Sg] matrix of a [Stab:sg] of length ℓ, in its [Achse:pl]",
    "Vereinfacht": "Simplified",
    (
        "Wo «–» steht, hängt die Stelle davon ab, wie die Zeichen zueinander stehen, etwa F zu qL "
        "oder EA zu EI. Unter «Vereinfachen» lassen sie sich festlegen."):
        (
            "Where “–” stands, the location depends on how the symbols relate to each other, such "
            "as F to qL or EA to EI. They can be fixed under “Simplify”."),
    (
        "Wo «⋯» steht, ist die Formel zu lang, um sie zu lesen. Unter «Vereinfachen» eine "
        "Bezugsgrösse wählen."):
        (
            "Where “⋯” stands, the formula is too long to read. Choose a reference quantity under "
            "“Simplify”."),
    "{stab}: {von} ≤ x ≤ {bis}": "{stab}: {von} ≤ x ≤ {bis}",
    "überall": "everywhere",
    (
        "Gerechnet wird ohne Einheiten, mit L = 1 und EI = 1. Allgemein bleiben nur Verhältnisse "
        "wie EA·L²/EI; danach bekommt jedes Ergebnis seine Einheiten zurück."):
        (
            "Everything is computed without [Einheit:pl], with L = 1 and EI = 1. Only ratios such "
            "as EA·L²/EI remain general; afterwards every [Ergebnis:sg] gets its [Einheit:pl] "
            "back."),
    (
        "Gleichgewicht am unverformten System (Theorie 1. Ordnung), ohne Schubverformung. "
        "Gerechnet wird genau, mit Brüchen und Wurzeln statt Kommazahlen."):
        (
            "[Gleichgewicht:Sg] on the undeformed system (first-order theory), without [Schub:sg] "
            "[Verformung:sg]. The values are exact, with fractions and roots instead of decimal "
            "numbers."),
    "Balkensystem analytisch": "Analytical [Balkensystem:sg]",
    "Balkensystem analytisch: {name}": "Analytical [Balkensystem:sg]: {name}",
    (
        "{stab_.name}: seine Länge lässt sich nicht genau rechnen, weil die Koordinaten seiner "
        "Knoten zu viele Stellen haben. Kürzere Brüche angeben, etwa 1/3 statt 0.3333333333333333."):
        (
            "{stab_.name}: its length cannot be computed exactly because the coordinates of its "
            "[Knoten:pl] have too many digits. Enter shorter fractions, for example 1/3 instead of"
            " 0.3333333333333333."),
}
