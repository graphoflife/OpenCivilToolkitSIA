# Die Sätze aus web/js/einrichtung*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Das Programm ist umgezogen": "Le programme a été déplacé",
    "Das Programm liegt in {paket}.": "Le programme se trouve dans {paket}.",
    "Fertig": "Terminé",
    "Für Claude Code, in einem Terminal:": "Pour Claude Code, dans un terminal :",
    "Kopieren ging nicht – die Zeile von Hand markieren.":
        "La copie a échoué – sélectionner la ligne à la main.",
    "Kopiert – im Terminal einfügen.": "Copié – coller dans le terminal.",
    (
        "Soll sich das Programm auf diesem Rechner einrichten? Jeder Schalter wirkt sofort; ändern"
        " lässt es sich jederzeit unter Einstellungen, beim Zahnrad oben rechts."):
        (
            "Le programme doit-il s’installer sur cet ordinateur ? Chaque bouton agit "
            "immédiatement ; on peut le modifier à tout instant dans les réglages, sous la roue "
            "dentée en haut à droite."),
    "Willkommen": "Bienvenue",
    "{wahl} – Klicken schaltet um": "{wahl} – cliquer pour basculer",
}
