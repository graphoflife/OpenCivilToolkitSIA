# Die Sätze aus web/js/verbindung*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abstände": "Distances",
    "Angeschlossen an": "Assemblé à",
    "Bauteile": "[Bauteil:Pl]",
    "Der Durchmesser der Schrauben": "Le diamètre [Schraube:des]",
    "Der Stahl der Stütze oder des Hauptträgers": "L’acier [Stütze:du] ou [Träger:du] principale",
    "Der Stahl des Blechs": "L’acier [Blech:du]",
    "Der Stahl des Trägers": "L’acier [Träger:du]",
    "Die Festigkeitsklasse der Schrauben": "[Festigkeitsklasse:Le] [Schraube:des]",
    "Festigkeitsklasse": "[Festigkeitsklasse:Sg]",
    "Gelenk|fahnenblech": "[Gelenk:Sg]",
    "Lage am Träger": "Position sur [Träger:le]",
    "Lochreihen nebeneinander": "Files de trous côte à côte",
    "Welcher Teil der Schraube abschert": "Quelle partie [Schraube:du] est cisaillée",
    "Wie hoch das Blech am Träger sitzt": "À quelle hauteur [Blech:le] se trouve sur [Träger:le]",
    "Wie viele Schrauben nebeneinander stehen": "Combien de [Schraube:pl] se trouvent côte à côte",
    "Wo sich der Träger verdreht: danach tragen Schrauben, Naht oder beide das Moment V · z":
        (
            "Où [Träger:le] tourne : selon le cas, [Schraube:les], [Naht:le] ou les deux "
            "reprennent [Moment:le] V · z"),
    "Woran das Blech geschweisst ist": "Ce à quoi [Blech:le] est soudée",
    "{traeger} an {tragend}": "{traeger} sur {tragend}",
    "Übliche oder eigene Abstände": "Distances usuelles ou propres",
    "In der Scherfuge": "Dans le plan de [Schub:sg]",
    "Art der Verbindung": "Type d’assemblage",
    "Moment am Gelenk, mit Zug unten positiv":
        "[Moment:Sg] à [Gelenk:le], positif avec traction en bas",
    "Normalkraft, Zug positiv": "[Normalkraft:Sg], traction positive",
    "Querkraft am Gelenk": "[Querkraft:Sg] à [Gelenk:le]",
    "Was verbunden wird": "Ce qui est assemblé",
    "Was wird verbunden?": "Qu’est-ce qui est assemblé ?",
    "Wie?": "Comment ?",
    "Womit verbunden wird": "Comment on assemble",
    "Keine von Hand.": "Aucune saisie à la main.",
}
