# Die Sätze aus opencivil/konsole/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "{name} liegt bei, wird aber nur geladen, wenn ein Skript es mit «import {name}» einbindet.":
        "{name} est fourni, mais n’est chargé que si un script l’importe avec « import {name} ».",
    "Das Formatzeichen '{zeichen}' in '{fmt}' kenne ich nicht.":
        "Caractère de format « {zeichen} » inconnu dans « {fmt} ».",
    "Die Konsole kennt die Anfrage '{name}' nicht.":
        "La console ne connaît pas la requête « {name} ».",
    "Die Linienart '{wunsch}' kenne ich nicht (möglich: {moeglich}).":
        "Style de ligne « {wunsch} » inconnu (possibles : {moeglich}).",
    "Die Marke '{wunsch}' kenne ich nicht (möglich: {moeglich}).":
        "Marqueur « {wunsch} » inconnu (possibles : {moeglich}).",
    "{befehl} geht hier nicht: es gibt keine Tastatur, die wartet. Werte bitte im Skript setzen.":
        (
            "{befehl} ne fonctionne pas ici : aucun clavier n’attend. Veuillez fixer les valeurs "
            "dans le script."),
    (
        "{name} liegt hier nicht bei. Fremdpakete gibt es nur diese: {beiliegend}; dazu die "
        "Standardbibliothek, opencivil und «import zeichnen» für Diagramme."):
        (
            "{name} n’est pas fourni ici. Les seuls paquets tiers sont : {beiliegend} ; s’y "
            "ajoutent la bibliothèque standard, opencivil et « import zeichnen » pour "
            "[Diagramm:les]."),
    "<Darstellung fehlgeschlagen: {art}: {grund}>": "<affichage échoué : {art} : {grund}>",
    "Eine Farbe als Tupel hat drei oder vier Anteile zwischen 0 und 1: {wert}.":
        "Une couleur sous forme de tuple a trois ou quatre composantes entre 0 et 1 : {wert}.",
    "Eine Farbe ist ein Name, «#rrggbb» oder (r, g, b), nicht {wert}.":
        "Une couleur est un nom, « #rrggbb » ou (r, g, b), pas {wert}.",
    (
        "{befehl} gibt es hier nicht: das Bild steht in der Konsole, mit der rechten Maustaste "
        "lässt es sich speichern."):
        (
            "{befehl} n’existe pas ici : l’image est dans la console, le bouton droit de la souris"
            " permet de l’enregistrer."),
    "{befehl}() braucht mindestens die y-Werte.": "{befehl}() a besoin au moins des valeurs y.",
    "{befehl}() braucht zwei Grenzen.": "{befehl}() a besoin de deux bornes.",
    "{befehl}(): x hat {nx} {nx:Wert|Werte}, y hat {ny}.":
        "{befehl}() : x a {nx} {nx:valeur|valeurs}, y en a {ny}.",
    "{befehl}(): x mischt Namen und Zahlen.": "{befehl}() : x mélange noms et nombres.",
    "{befehl}(): {name} darf höchstens {grenze:g} sein, nicht {zahl:g}.":
        "{befehl}() : {name} vaut au plus {grenze:g}, pas {zahl:g}.",
    "{befehl}(): {name} darf nicht unter {grenze:g} liegen, nicht {zahl:g}.":
        "{befehl}() : {name} ne peut pas être inférieur à {grenze:g}, pas {zahl:g}.",
    "{befehl}(): {name} muss eine Folge von Werten sein, nicht {art}.":
        "{befehl}() : {name} doit être une suite de valeurs, pas {art}.",
    "{befehl}(): {name} muss eine Zahl sein, nicht {wert}.":
        "{befehl}() : {name} doit être un nombre, pas {wert}.",
    "{befehl}(): {name} muss grösser als {grenze:g} sein, nicht {zahl:g}.":
        "{befehl}() : {name} doit être supérieur à {grenze:g}, pas {zahl:g}.",
}
