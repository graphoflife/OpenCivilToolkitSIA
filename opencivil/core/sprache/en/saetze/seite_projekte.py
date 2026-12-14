# Die Sätze aus web/js/projekte*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Alles ersetzen": "Replace everything",
    "Aus «{datei}» dazugekommen: {namen}.": "Added from “{datei}”: {namen}.",
    "Darin stehen {n} Projekte: {namen}.": "It contains {n} [Projekt:pl]: {namen}.",
    "Darin steht ein Projekt: {namen}.": "It contains one [Projekt:sg]: {namen}.",
    "Datei öffnen": "Open [Datei:sg]",
    (
        "Die Datei stammt aus einer älteren Fassung; beim Öffnen angepasst – die Datei selbst "
        "bleibt, wie sie ist:"):
        (
            "The [Datei:sg] comes from an older version; adjusted when opened – the [Datei:sg] "
            "itself stays as it is:"),
    "Hinter den Projekten hier. Ein Name, den es schon gibt, bekommt eine Nummer.":
        "After the [Projekt:pl] here. A name that already exists gets a number.",
    "Hinzufügen": "Add",
    "Neues Projekt – mit {stoffe} und je App einer Sandbox":
        "New [Projekt:sg] – with {stoffe} and one sandbox per app",
    "Projekt entfernen": "Remove [Projekt:sg]",
    "Statt {namen}.": "Instead of {namen}.",
    "Was seit dem letzten Speichern geändert ist, geht verloren.":
        "Whatever has changed since the last save is lost.",
    "Zurück kommt es nur aus einer gespeicherten Datei.":
        "It can only come back from a saved [Datei:sg].",
    "«{datei}» geöffnet: {namen}.": "“{datei}” opened: {namen}.",
    "«{name}» angelegt – den Namen ändert das Feld oben.":
        "“{name}” created – the field above changes the name.",
    "«{name}» entfernen": "Remove “{name}”",
    "«{name}» entfernt.": "“{name}” removed.",
    "«{name}» geht weg, mit allem, was darin steht. Die anderen Projekte bleiben.":
        "“{name}” goes, with everything in it. The other [Projekt:pl] stay.",
    "«{name}» heisst schon ein anderes Projekt": "Another [Projekt:sg] is already called “{name}”",
}
