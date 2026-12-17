# Die Sätze aus opencivil/konsole/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "{name} liegt bei, wird aber nur geladen, wenn ein Skript es mit «import {name}» einbindet.":
        "{name} è incluso, ma viene caricato solo se uno script lo importa con «import {name}».",
    "Das Formatzeichen '{zeichen}' in '{fmt}' kenne ich nicht.":
        "Carattere di formato «{zeichen}» sconosciuto in «{fmt}».",
    "Die Konsole kennt die Anfrage '{name}' nicht.":
        "La console non conosce la richiesta «{name}».",
    "Die Linienart '{wunsch}' kenne ich nicht (möglich: {moeglich}).":
        "Stile di linea «{wunsch}» sconosciuto (possibili: {moeglich}).",
    "Die Marke '{wunsch}' kenne ich nicht (möglich: {moeglich}).":
        "Marcatore «{wunsch}» sconosciuto (possibili: {moeglich}).",
    "{befehl} geht hier nicht: es gibt keine Tastatur, die wartet. Werte bitte im Skript setzen.":
        (
            "{befehl} qui non funziona: non c’è nessuna tastiera in attesa. Impostare i valori "
            "nello script."),
    (
        "{name} liegt hier nicht bei. Fremdpakete gibt es nur diese: {beiliegend}; dazu die "
        "Standardbibliothek, opencivil und «import zeichnen» für Diagramme."):
        (
            "{name} qui non è incluso. Gli unici pacchetti di terzi sono: {beiliegend}; inoltre la"
            " libreria standard, opencivil e «import zeichnen» per [Diagramm:i]."),
    "<Darstellung fehlgeschlagen: {art}: {grund}>":
        "<visualizzazione non riuscita: {art}: {grund}>",
    "Eine Farbe als Tupel hat drei oder vier Anteile zwischen 0 und 1: {wert}.":
        "Un colore come tupla ha tre o quattro componenti tra 0 e 1: {wert}.",
    "Eine Farbe ist ein Name, «#rrggbb» oder (r, g, b), nicht {wert}.":
        "Un colore è un nome, «#rrggbb» o (r, g, b), non {wert}.",
    (
        "{befehl} gibt es hier nicht: das Bild steht in der Konsole, mit der rechten Maustaste "
        "lässt es sich speichern."):
        (
            "{befehl} qui non esiste: l’immagine è nella console, con il tasto destro del mouse la"
            " si può salvare."),
    "{befehl}() braucht mindestens die y-Werte.": "{befehl}() richiede almeno i valori y.",
    "{befehl}() braucht zwei Grenzen.": "{befehl}() richiede due estremi.",
    "{befehl}(): x hat {nx} {nx:Wert|Werte}, y hat {ny}.":
        "{befehl}(): x ha {nx} {nx:valore|valori}, y ne ha {ny}.",
    "{befehl}(): x mischt Namen und Zahlen.": "{befehl}(): x mescola nomi e numeri.",
    "{befehl}(): {name} darf höchstens {grenze:g} sein, nicht {zahl:g}.":
        "{befehl}(): {name} può valere al massimo {grenze:g}, non {zahl:g}.",
    "{befehl}(): {name} darf nicht unter {grenze:g} liegen, nicht {zahl:g}.":
        "{befehl}(): {name} non può essere inferiore a {grenze:g}, non {zahl:g}.",
    "{befehl}(): {name} muss eine Folge von Werten sein, nicht {art}.":
        "{befehl}(): {name} deve essere una sequenza di valori, non {art}.",
    "{befehl}(): {name} muss eine Zahl sein, nicht {wert}.":
        "{befehl}(): {name} deve essere un numero, non {wert}.",
    "{befehl}(): {name} muss grösser als {grenze:g} sein, nicht {zahl:g}.":
        "{befehl}(): {name} deve essere maggiore di {grenze:g}, non {zahl:g}.",
}
