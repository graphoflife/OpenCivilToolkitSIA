# Die Sätze aus web/js/beispiele*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Auch neu: die {n:Sandbox|Sandboxen} von {apps}.":
        "Nuovo anche: {n:la sandbox|le sandbox} di {apps}.",
    "Beispiel laden …": "Caricare [Beispiel:un] …",
    "Beispiel «{titel}» in der Sandbox.": "[Beispiel:Sg] «{titel}» nella sandbox.",
    "Beispiele – {titel}": "[Beispiel:Pl] – {titel}",
    "Ein Beispiel in die Sandbox laden – zu jedem steht, was es zeigt":
        "Caricare [Beispiel:un] nella sandbox – per ciascuno è indicato cosa mostra",
    "Keine Beispiele: {meldung}": "[Beispiel:Nessun]: {meldung}",
    "Laden": "Caricare",
    "Laden ersetzt, was jetzt in der Sandbox steht":
        "Il caricamento sostituisce ciò che ora è nella sandbox",
    "Lädt auch in die {n:Sandbox|Sandboxen} von {apps}.":
        "Carica anche {n:nella sandbox|nelle sandbox} di {apps}.",
    "Neu im Projekt: {namen}.": "Nuovo [Projekt:nel]: {namen}.",
    "Sandbox:": "Sandbox:",
    (
        "zum Ausprobieren. Sie steht nicht im Bericht und beginnt nach jedem Laden der Seite neu –"
        " was bleiben soll, kopieren (⧉)."):
        (
            "per provare. Non compare [Bericht:nel] e ricomincia da capo a ogni caricamento della "
            "pagina – copiare ciò che deve restare (⧉)."),
    "«{titel}» in die Sandbox laden": "Caricare «{titel}» nella sandbox",
    "«{titel}» nicht geladen: {meldung}": "«{titel}» non caricato: {meldung}",
}
