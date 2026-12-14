# Die Sätze aus web/js/einrichtung*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Das Programm ist umgezogen": "Il programma è stato spostato",
    "Das Programm liegt in {paket}.": "Il programma si trova in {paket}.",
    "Fertig": "Fatto",
    "Für Claude Code, in einem Terminal:": "Per Claude Code, in un terminale:",
    "Kopieren ging nicht – die Zeile von Hand markieren.":
        "Copia non riuscita – selezionare la riga a mano.",
    "Kopiert – im Terminal einfügen.": "Copiato – incollare nel terminale.",
    (
        "Soll sich das Programm auf diesem Rechner einrichten? Jeder Schalter wirkt sofort; ändern"
        " lässt es sich jederzeit unter Einstellungen, beim Zahnrad oben rechts."):
        (
            "Il programma deve installarsi su questo computer? Ogni interruttore agisce subito; si"
            " può cambiare in qualsiasi istante nelle impostazioni, sotto l’ingranaggio in alto a "
            "destra."),
    "Willkommen": "Benvenuto",
    "{wahl} – Klicken schaltet um": "{wahl} – clic per cambiare",
}
