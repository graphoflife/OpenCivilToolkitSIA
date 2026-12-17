# Die Sätze aus opencivil/algebra/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Die Gleichungen bestimmen die Unbekannte {nummer} nicht.":
        "Les équations ne déterminent pas l’inconnue {nummer}.",
    "Durch null geteilt.": "Division par zéro.",
    "Ein Bruch braucht Polynome oder Zahlen, nicht {z} und {n}.":
        "Une fraction demande des polynômes ou des nombres, pas {z} et {n}.",
    "Eine Wurzel geht hier nur aus einem Bruch, nicht aus {x}.":
        "Ici, une racine ne se tire que d’une fraction, pas de {x}.",
    "Eingesetzt wird der Nenner von {q} null.":
        "Avec ces valeurs, le dénominateur de {q} devient nul.",
    "Exponenten gehen nur bis {grenze}.": "Les exposants ne vont que jusqu’à {grenze}.",
    "Für {n} lässt sich {w} nicht einsetzen.": "{w} ne peut pas être substitué à {n}.",
    "Keine Wurzel aus der negativen Zahl {x}.": "Pas de racine du nombre négatif {x}.",
    "{b} geht in {a} nicht auf.": "{b} ne divise pas {a}.",
    "{p} ist kein Polynom in {name} allein.": "{p} n’est pas un polynôme en {name} seul.",
    "{p} ist keine Konstante.": "{p} n’est pas une constante.",
    "{q} hat {name} im Nenner.": "{q} a {name} au dénominateur.",
    "{q} ist keine Konstante.": "{q} n’est pas une constante.",
    "{q} wächst für {name} → ∞ über alle Grenzen.": "{q} croît sans limite quand {name} → ∞.",
    (
        "Die Formeln werden zu gross: ein Ausdruck unterwegs hat {glieder} Glieder, erlaubt sind "
        "{grenze}."):
        (
            "Les formules deviennent trop grandes : une expression intermédiaire a {glieder} "
            "termes, {grenze} au plus sont admis."),
    "Genau rechnet nur ein Bruch oder eine Wurzel, nicht {x}.":
        "Pour rester exact, il faut une fraction ou une racine, pas {x}.",
    "noch keine Zahl.": "pas encore de nombre.",
    "unendlich («∞») geht hier nicht.": "l’infini (« ∞ ») n’est pas admis ici.",
    "«{text}» ist keine Zahl – möglich sind etwa 2, 0.25, 1/3 oder 1/3 + 1/4.":
        "« {text} » n’est pas un nombre – possibles sont par exemple 2, 0.25, 1/3 ou 1/3 + 1/4.",
    "«{text}» teilt durch null.": "« {text} » divise par zéro.",
    (
        "Die Wurzel aus {x} lässt sich nicht vereinfachen: die Suche nach ihren Teilern dauerte zu"
        " lange."):
        (
            "La racine carrée de {x} ne peut pas être simplifiée : chercher ses diviseurs "
            "prendrait trop de temps."),
}
