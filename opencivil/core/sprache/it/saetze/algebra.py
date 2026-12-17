# Die Sätze aus opencivil/algebra/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Die Gleichungen bestimmen die Unbekannte {nummer} nicht.":
        "Le equazioni non determinano l’incognita {nummer}.",
    "Durch null geteilt.": "Divisione per zero.",
    "Ein Bruch braucht Polynome oder Zahlen, nicht {z} und {n}.":
        "Una frazione richiede polinomi o numeri, non {z} e {n}.",
    "Eine Wurzel geht hier nur aus einem Bruch, nicht aus {x}.":
        "Qui una radice si estrae solo da una frazione, non da {x}.",
    "Eingesetzt wird der Nenner von {q} null.":
        "Con questi valori il denominatore di {q} diventa zero.",
    "Exponenten gehen nur bis {grenze}.": "Gli esponenti arrivano solo fino a {grenze}.",
    "Für {n} lässt sich {w} nicht einsetzen.": "{w} non si può sostituire a {n}.",
    "Keine Wurzel aus der negativen Zahl {x}.": "Nessuna radice del numero negativo {x}.",
    "{b} geht in {a} nicht auf.": "{b} non divide {a}.",
    "{p} ist kein Polynom in {name} allein.": "{p} non è un polinomio solo in {name}.",
    "{p} ist keine Konstante.": "{p} non è una costante.",
    "{q} hat {name} im Nenner.": "{q} ha {name} al denominatore.",
    "{q} ist keine Konstante.": "{q} non è una costante.",
    "{q} wächst für {name} → ∞ über alle Grenzen.": "{q} cresce senza limite per {name} → ∞.",
    (
        "Die Formeln werden zu gross: ein Ausdruck unterwegs hat {glieder} Glieder, erlaubt sind "
        "{grenze}."):
        (
            "Le formule diventano troppo grandi: un’espressione intermedia ha {glieder} termini, "
            "ne sono ammessi al massimo {grenze}."),
    "Genau rechnet nur ein Bruch oder eine Wurzel, nicht {x}.":
        "Per restare esatti servono una frazione o una radice, non {x}.",
    "noch keine Zahl.": "ancora nessun numero.",
    "unendlich («∞») geht hier nicht.": "l’infinito («∞») qui non è ammesso.",
    "«{text}» ist keine Zahl – möglich sind etwa 2, 0.25, 1/3 oder 1/3 + 1/4.":
        "«{text}» non è un numero – sono possibili ad esempio 2, 0.25, 1/3 o 1/3 + 1/4.",
    "«{text}» teilt durch null.": "«{text}» divide per zero.",
    (
        "Die Wurzel aus {x} lässt sich nicht vereinfachen: die Suche nach ihren Teilern dauerte zu"
        " lange."):
        (
            "La radice quadrata di {x} non si può semplificare: cercarne i divisori richiederebbe "
            "troppo tempo."),
}
