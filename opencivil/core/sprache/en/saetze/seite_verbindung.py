# Die Sätze aus web/js/verbindung*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abstände": "Distances",
    "Angeschlossen an": "Connected to",
    "Bauteile": "[Bauteil:Pl]",
    "Der Durchmesser der Schrauben": "The diameter of the [Schraube:pl]",
    "Der Stahl der Stütze oder des Hauptträgers":
        "The steel of the [Stütze:sg] or of the main [Träger:sg]",
    "Der Stahl des Blechs": "The steel of the [Blech:sg]",
    "Der Stahl des Trägers": "The steel of the [Träger:sg]",
    "Die Festigkeitsklasse der Schrauben": "The [Festigkeitsklasse:sg] of the [Schraube:pl]",
    "Festigkeitsklasse": "[Festigkeitsklasse:Sg]",
    "Gelenk|fahnenblech": "[Gelenk:Sg]",
    "Lage am Träger": "Position on the [Träger:sg]",
    "Normalkraft im Träger, Zug positiv": "[Normalkraft:Sg] in the [Träger:sg], tension positive",
    "Querkraft am Ende des Trägers": "[Querkraft:Sg] at the end of the [Träger:sg]",
    "Welcher Teil der Schraube abschert": "Which part of the [Schraube:sg] shears",
    "Wie hoch das Blech am Träger sitzt": "How high the [Blech:sg] sits on the [Träger:sg]",
    "Wie viele Schrauben nebeneinander stehen": "How many [Schraube:pl] stand side by side",
    "Wo sich der Träger verdreht: danach tragen Schrauben, Naht oder beide das Moment V · z":
        (
            "Where the [Träger:sg] rotates: accordingly [Schraube:pl], [Naht:sg] or both carry the"
            " [Moment:sg] V · z"),
    "Woran das Blech geschweisst ist": "What the [Blech:sg] is welded to",
    "{traeger} an {tragend}": "{traeger} on {tragend}",
    "Übliche oder eigene Abstände": "Usual or own distances",
    "In der Scherfuge": "In the [Schub:sg] plane",
    "Lochreihen nebeneinander": "Lines of holes side by side",
}
