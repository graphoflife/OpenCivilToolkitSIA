# Die Sätze aus opencivil/algebra/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Die Gleichungen bestimmen die Unbekannte {nummer} nicht.":
        "The equations do not determine unknown {nummer}.",
    "Durch null geteilt.": "Division by zero.",
    "Ein Bruch braucht Polynome oder Zahlen, nicht {z} und {n}.":
        "A fraction needs polynomials or numbers, not {z} and {n}.",
    "Eine Wurzel geht hier nur aus einem Bruch, nicht aus {x}.":
        "Here a square root can only be taken of a fraction, not of {x}.",
    "Eingesetzt wird der Nenner von {q} null.":
        "With these values the denominator of {q} becomes zero.",
    "Exponenten gehen nur bis {grenze}.": "Exponents only go up to {grenze}.",
    "Für {n} lässt sich {w} nicht einsetzen.": "{w} cannot be substituted for {n}.",
    "Genau rechnet nur ein Bruch oder eine Wurzel, nicht {x}.":
        "Exact arithmetic takes only fractions and square roots, not {x}.",
    "Keine Wurzel aus der negativen Zahl {x}.": "No square root of the negative number {x}.",
    "{b} geht in {a} nicht auf.": "{b} does not divide {a}.",
    "{p} ist kein Polynom in {name} allein.": "{p} is not a polynomial in {name} alone.",
    "{p} ist keine Konstante.": "{p} is not a constant.",
    "{q} hat {name} im Nenner.": "{q} has {name} in its denominator.",
    "{q} ist keine Konstante.": "{q} is not a constant.",
    "{q} wächst für {name} → ∞ über alle Grenzen.": "{q} grows without bound as {name} → ∞.",
    (
        "Die Formeln werden zu gross: ein Ausdruck unterwegs hat {glieder} Glieder, erlaubt sind "
        "{grenze}."):
        (
            "The formulas grow too large: an intermediate expression has {glieder} terms, only "
            "{grenze} are allowed."),
    "noch keine Zahl.": "no number yet.",
    "unendlich («∞») geht hier nicht.": "infinity (“∞”) is not allowed here.",
    "«{text}» ist keine Zahl – möglich sind etwa 2, 0.25, 1/3 oder 1/3 + 1/4.":
        "“{text}” is not a number – possible are, for example, 2, 0.25, 1/3 or 1/3 + 1/4.",
    "«{text}» teilt durch null.": "“{text}” divides by zero.",
    (
        "Die Wurzel aus {x} lässt sich nicht vereinfachen: die Suche nach ihren Teilern dauerte zu"
        " lange."):
        (
            "The square root of {x} cannot be simplified: searching for its divisors would take "
            "too long."),
}
