# Die Sätze aus web/js/beispiele*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Auch neu: die {n:Sandbox|Sandboxen} von {apps}.":
        "Also new: the {n:sandbox|sandboxes} of {apps}.",
    "Beispiel laden …": "Open [Beispiel:a] …",
    "Beispiel «{titel}» in der Sandbox.": "[Beispiel:Sg] “{titel}” in the sandbox.",
    "Beispiele – {titel}": "[Beispiel:Pl] – {titel}",
    "Ein Beispiel in die Sandbox laden – zu jedem steht, was es zeigt":
        "Open [Beispiel:a] in the sandbox – each one says what it shows",
    "Keine Beispiele: {meldung}": "No [Beispiel:pl]: {meldung}",
    "Laden": "Open",
    "Laden ersetzt, was jetzt in der Sandbox steht": "Loading replaces what is in the sandbox now",
    "Lädt auch in die {n:Sandbox|Sandboxen} von {apps}.":
        "Also goes into the {n:sandbox|sandboxes} of {apps}.",
    "Neu im Projekt: {namen}.": "New in the [Projekt:sg]: {namen}.",
    "Sandbox:": "Sandbox:",
    (
        "zum Ausprobieren. Sie steht nicht im Bericht und beginnt nach jedem Laden der Seite neu –"
        " was bleiben soll, kopieren (⧉)."):
        (
            "for trying things out. It is not in the [Bericht:sg] and starts afresh after each "
            "reload of the page – copy what should stay (⧉)."),
    "«{titel}» in die Sandbox laden": "Open “{titel}” in the sandbox",
    "«{titel}» nicht geladen: {meldung}": "“{titel}” not loaded: {meldung}",
}
