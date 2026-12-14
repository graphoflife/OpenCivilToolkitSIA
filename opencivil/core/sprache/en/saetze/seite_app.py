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
    "Eine Eingabe fehlt": "One [Eingabe:sg] missing",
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
    "alle Nachweise erfüllt": "all [Nachweis:pl] satisfied",
    "ein Bauteil": "[Bauteil:a]",
    "ein Bauteil ist falsch": "[Bauteil:a] is wrong",
    "ein Material": "[Material:a]",
    "ein Material ist falsch": "[Material:a] is wrong",
    "ein Nachweis nicht erfüllt": "[Nachweis:a] not satisfied",
    "ein Nachweis nicht geführt": "[Nachweis:a] not performed",
    "einem Bauteil": "[Bauteil:a]",
    "einem Bauteil fehlt noch etwas": "[Bauteil:a] still lacks something",
    "einem Material": "[Material:a]",
    "einem Material fehlt noch etwas": "[Material:a] still lacks something",
    "geändert …": "changed …",
    "rechnet …": "computing …",
    "seit der letzten Datei geändert": "changed since the last [Datei:sg]",
    "{name} gespeichert.": "{name} saved.",
    "{n} Bauteile": "{n} [Bauteil:pl]",
    "{n} Bauteile sind falsch": "{n} [Bauteil:pl] are wrong",
    "{n} Bauteilen": "{n} [Bauteil:pl]",
    "{n} Bauteilen fehlt noch etwas": "{n} [Bauteil:pl] still lack something",
    "{n} Eingaben fehlen": "{n} [Eingabe:pl] missing",
    "{n} Materialien": "{n} [Material:pl]",
    "{n} Materialien fehlt noch etwas": "{n} [Material:pl] still lack something",
    "{n} Materialien sind falsch": "{n} [Material:pl] are wrong",
    "{n} Nachweise nicht erfüllt": "{n} [Nachweis:pl] not satisfied",
    "{n} Nachweise nicht geführt": "{n} [Nachweis:pl] not performed",
    "{n} Werte bestimmt": "{n} values determined",
    "{teile} und {stoffe} fehlt noch etwas": "{teile} and {stoffe} still lack something",
    "{teile} und {stoffe} sind falsch": "{teile} and {stoffe} are wrong",
}
