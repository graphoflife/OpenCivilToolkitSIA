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
    (
        "Ein unendlich steifer Stab hat die Steifigkeit Ω, und jedes Ergebnis ist der Grenzwert "
        "für Ω → ∞ – dasselbe Ω für jeden solchen Stab. Sind starre Stäbe unter sich statisch "
        "unbestimmt, teilen sie die Kraft darum, als wären sie gleich steif."):
        (
            "[Stab:Un] infinitamente rigida ha [Steifigkeit:sg] Ω, e ogni [Ergebnis:sg] è il "
            "limite per Ω → ∞ – lo stesso Ω per ogni [Stab:sg] di questo tipo. Se [Stab:pl] rigide"
            " sono iperstatiche tra loro, si ripartiscono quindi la forza come se fossero "
            "ugualmente rigide."),
    "Extremwert": "valore estremo",
    "Gesamtsteifigkeitsmatrix ohne Einheiten":
        "Matrice di [Steifigkeit:sg] globale senza [Einheit:pl]",
    "Ohne Einheiten": "Senza [Einheit:pl]",
    "Steifigkeitsmatrix eines Stabs der Länge ℓ, in seinen Achsen":
        "Matrice di [Steifigkeit:sg] di [Stab:un] di lunghezza ℓ, nei suoi [Achse:pl]",
    "Vereinfacht": "Semplificato",
    (
        "Wo «–» steht, hängt die Stelle davon ab, wie die Zeichen zueinander stehen, etwa F zu qL "
        "oder EA zu EI. Unter «Vereinfachen» lassen sie sich festlegen."):
        (
            "Dove figura «–», la posizione dipende dal rapporto tra i simboli, per esempio tra F e"
            " qL o tra EA ed EI. Si possono fissare in «Semplifica»."),
    (
        "Wo «⋯» steht, ist die Formel zu lang, um sie zu lesen. Unter «Vereinfachen» eine "
        "Bezugsgrösse wählen."):
        (
            "Dove figura «⋯», la formula è troppo lunga per essere letta. Scegliere una grandezza "
            "di riferimento in «Semplifica»."),
    "{stab}: {von} ≤ x ≤ {bis}": "{stab}: {von} ≤ x ≤ {bis}",
    "überall": "ovunque",
    (
        "Gerechnet wird ohne Einheiten, mit L = 1 und EI = 1. Allgemein bleiben nur Verhältnisse "
        "wie EA·L²/EI; danach bekommt jedes Ergebnis seine Einheiten zurück."):
        (
            "Si lavora senza [Einheit:pl], con L = 1 e EI = 1. Restano generali solo rapporti come"
            " EA·L²/EI; poi ogni [Ergebnis:sg] riprende le sue [Einheit:pl]."),
    (
        "Gleichgewicht am unverformten System (Theorie 1. Ordnung), ohne Schubverformung. "
        "Gerechnet wird genau, mit Brüchen und Wurzeln statt Kommazahlen."):
        (
            "[Gleichgewicht:Sg] sul sistema indeformato (teoria del 1° ordine), senza "
            "[Verformung:sg] a [Schub:sg]. I valori sono esatti, con frazioni e radici invece di "
            "numeri decimali."),
    "Balkensystem analytisch": "[Balkensystem:Sg] analitico",
    "Balkensystem analytisch: {name}": "[Balkensystem:Sg] analitico: {name}",
    (
        "{stab_.name}: seine Länge lässt sich nicht genau rechnen, weil die Koordinaten seiner "
        "Knoten zu viele Stellen haben. Kürzere Brüche angeben, etwa 1/3 statt 0.3333333333333333."):
        (
            "{stab_.name}: la sua lunghezza non si può calcolare esattamente perché le coordinate "
            "dei suoi [Knoten:pl] hanno troppi decimali. Inserire frazioni più brevi, ad esempio "
            "1/3 invece di 0.3333333333333333."),
}
