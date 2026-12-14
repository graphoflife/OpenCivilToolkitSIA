# Die Sätze aus web/js/einrichtung*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Das Programm ist umgezogen": "The program has moved",
    "Das Programm liegt in {paket}.": "The program is in {paket}.",
    "Fertig": "Done",
    "Für Claude Code, in einem Terminal:": "For Claude Code, in a terminal:",
    "Kopieren ging nicht – die Zeile von Hand markieren.":
        "Copying failed – select the line by hand.",
    "Kopiert – im Terminal einfügen.": "Copied – paste it in the terminal.",
    (
        "Soll sich das Programm auf diesem Rechner einrichten? Jeder Schalter wirkt sofort; ändern"
        " lässt es sich jederzeit unter Einstellungen, beim Zahnrad oben rechts."):
        (
            "Should the program set itself up on this computer? Each switch takes effect at once; "
            "it can be changed at any time in the settings, under the gear at the top right."),
    "Willkommen": "Welcome",
    "{wahl} – Klicken schaltet um": "{wahl} – click to switch",
}
