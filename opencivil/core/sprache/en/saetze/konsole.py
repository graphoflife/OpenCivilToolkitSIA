# Die Sätze aus opencivil/konsole/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "{name} liegt bei, wird aber nur geladen, wenn ein Skript es mit «import {name}» einbindet.":
        "{name} is included, but is only loaded when a script imports it with “import {name}”.",
    "{befehl} geht hier nicht: es gibt keine Tastatur, die wartet. Werte bitte im Skript setzen.":
        (
            "{befehl} does not work here: there is no keyboard waiting. Please set values in the "
            "script."),
    (
        "{name} liegt hier nicht bei. Fremdpakete gibt es nur diese: {beiliegend}; dazu die "
        "Standardbibliothek, opencivil und «import zeichnen» für Diagramme."):
        (
            "{name} is not included here. The only third-party packages are: {beiliegend}; plus "
            "Python’s own library, opencivil and “import zeichnen” for [Diagramm:pl]."),
    "Das Formatzeichen '{zeichen}' in '{fmt}' kenne ich nicht.":
        "Unknown format character “{zeichen}” in “{fmt}”.",
    "Die Konsole kennt die Anfrage '{name}' nicht.":
        "The console does not know the request “{name}”.",
    "Die Linienart '{wunsch}' kenne ich nicht (möglich: {moeglich}).":
        "Unknown line style “{wunsch}” (possible: {moeglich}).",
    "Die Marke '{wunsch}' kenne ich nicht (möglich: {moeglich}).":
        "Unknown marker “{wunsch}” (possible: {moeglich}).",
    "<Darstellung fehlgeschlagen: {art}: {grund}>": "<display failed: {art}: {grund}>",
    "Eine Farbe als Tupel hat drei oder vier Anteile zwischen 0 und 1: {wert}.":
        "A colour as a tuple has three or four parts between 0 and 1: {wert}.",
    "Eine Farbe ist ein Name, «#rrggbb» oder (r, g, b), nicht {wert}.":
        "A colour is a name, “#rrggbb” or (r, g, b), not {wert}.",
    (
        "{befehl} gibt es hier nicht: das Bild steht in der Konsole, mit der rechten Maustaste "
        "lässt es sich speichern."):
        (
            "{befehl} does not exist here: the image is in the console, and the right mouse button"
            " saves it."),
    "{befehl}() braucht mindestens die y-Werte.": "{befehl}() needs at least the y values.",
    "{befehl}() braucht zwei Grenzen.": "{befehl}() needs two limits.",
    "{befehl}(): x hat {nx} {nx:Wert|Werte}, y hat {ny}.":
        "{befehl}(): x has {nx} {nx:value|values}, y has {ny}.",
    "{befehl}(): x mischt Namen und Zahlen.": "{befehl}(): x mixes names and numbers.",
    "{befehl}(): {name} darf höchstens {grenze:g} sein, nicht {zahl:g}.":
        "{befehl}(): {name} may be at most {grenze:g}, not {zahl:g}.",
    "{befehl}(): {name} darf nicht unter {grenze:g} liegen, nicht {zahl:g}.":
        "{befehl}(): {name} may not be below {grenze:g}, not {zahl:g}.",
    "{befehl}(): {name} muss eine Folge von Werten sein, nicht {art}.":
        "{befehl}(): {name} must be a sequence of values, not {art}.",
    "{befehl}(): {name} muss eine Zahl sein, nicht {wert}.":
        "{befehl}(): {name} must be a number, not {wert}.",
    "{befehl}(): {name} muss grösser als {grenze:g} sein, nicht {zahl:g}.":
        "{befehl}(): {name} must be greater than {grenze:g}, not {zahl:g}.",
}
