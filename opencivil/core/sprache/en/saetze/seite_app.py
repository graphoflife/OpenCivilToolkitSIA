# Die Sätze aus web/js/app*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abgelegter Stand nicht geöffnet:": "Stored state not opened:",
    "Als Datei herunterladen": "Download as [Datei:sg]",
    "Aus einer älteren Fassung, beim Öffnen angepasst:":
        "From an older version, adjusted when opened:",
    (
        "Der Browser hat keinen Platz, ihn abzulegen – bis er heruntergeladen oder verworfen ist, "
        "legt die Seite nichts im Browser ab."):
        (
            "The browser has no room to store it – until it is downloaded or discarded, the page "
            "stores nothing in the browser."),
    "Der Stand davor ist aufbewahrt ({wann}), bis du speicherst oder ihn verwirfst.":
        "The previous state is kept ({wann}) until you save or discard it.",
    "Einstellungen – hell oder dunkel, im Menü und in Claude, neue Fassungen, alles zurücksetzen":
        "Settings – light or dark, in the menu and in Claude, new versions, reset everything",
    "Er ist aufbewahrt ({wann}); gezeigt wird das Beispiel.":
        "It is kept ({wann}); the [Beispiel:sg] is shown.",
    "Fehler": "Error",
    "Kern nicht bereit": "Engine not ready",
    (
        "Speichern – alle Projekte als .json-Datei herunterladen (der Arbeitsstand liegt ohnehin "
        "in {ordner})"):
        (
            "Save – download all [Projekt:pl] as a .json [Datei:sg] (the working state is in "
            "{ordner} anyway)"),
    "Verwerfen": "Discard",
    "geändert …": "changed …",
    "rechnet …": "computing …",
    "seit der letzten Datei geändert": "changed since the last [Datei:sg]",
    "{name} gespeichert.": "{name} saved.",
}
