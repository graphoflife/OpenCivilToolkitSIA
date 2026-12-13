# Die Sätze aus opencivil/verbund/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Knicklänge L_K,{achse} = {L_K:.2f} m ist länger als die Stütze, L = {fall.L:.2f} m: "
        "unverschieblich gehalten, wie (24) es verlangt, ist sie höchstens so lang (5.3.4.1). Die "
        "Länge der Stütze angeben."):
        (
            "[Knicklänge:Le] L_K,{achse} = {L_K:.2f} m dépasse la longueur de [Stütze:le], L = "
            "{fall.L:.2f} m : maintenue de façon indéplaçable, comme l’exige (24), elle n’est pas "
            "plus longue que celle-ci (5.3.4.1). Indiquer la longueur de [Stütze:le]."),
    "Einfeld": "[Feld:Sg] unique",
    "Einfeld auf zwei Auflagern: gerechnet wird mit der Spannweite L.":
        "[Feld:Sg] unique sur deux [Auflager:pl] : [Berechnung:le] utilise [Spannweite:le] L.",
    "Endfeld": "[Feld:Sg] de rive",
    "Endfeld einer durchlaufenden Decke: gerechnet wird mit 0.9 L.":
        "[Feld:Sg] de rive [Decke:du] continu : [Berechnung:le] utilise 0.9 L.",
    "Gleichmässig über die ganze Spannweite verteilt: die Schublänge ist L/4.":
        "Uniformément répartie sur toute [Spannweite:le] : [Spannweite:le] [Schub:de] vaut L/4.",
    "Innenfeld": "[Feld:Sg] intermédiaire",
    "Innenfeld einer durchlaufenden Decke: gerechnet wird mit 0.8 L.":
        "[Feld:Sg] intermédiaire [Decke:du] continu : [Berechnung:le] utilise 0.8 L.",
    (
        "Zwei gleiche Einzellasten, symmetrisch im Feld: die Schublänge ist ihr Abstand a vom "
        "nächsten Auflager."):
        (
            "Deux [Einzellast:pl] égales, symétriques dans [Feld:le] : [Spannweite:le] [Schub:de] "
            "est leur distance a [Auflager:au] le plus proche."),
    "gleichmässig": "uniforme",
    "zwei Einzellasten": "deux [Einzellast:pl]",
    (
        "λ̄_{k.achse} = {k.lam:.2f} liegt über {LAMBDA_BIS:g}: dort endet das vereinfachte "
        "Verfahren der Norm (5.3.2.1), ein anderes rechnet das Werkzeug nicht."):
        (
            "λ̄_{k.achse} = {k.lam:.2f} dépasse {LAMBDA_BIS:g} : [Verfahren:le] simplifiée "
            "[Norm:du] s’arrête là (5.3.2.1), et l’outil n’en calcule pas d’autre."),
}
