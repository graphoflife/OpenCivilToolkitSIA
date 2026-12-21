# Die Sätze aus web/js/app*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abgelegter Stand nicht geöffnet:": "Stato conservato non aperto:",
    "Als Datei herunterladen": "Scaricare come [Datei:sg]",
    "Aus einer älteren Fassung, beim Öffnen angepasst:":
        "Da una versione precedente, adattato all’apertura:",
    (
        "Der Browser hat keinen Platz, ihn abzulegen – bis er heruntergeladen oder verworfen ist, "
        "legt die Seite nichts im Browser ab."):
        (
            "Il browser non ha spazio per conservarlo – finché non è scaricato o scartato, la "
            "pagina non conserva nulla nel browser."),
    "Der Stand davor ist aufbewahrt ({wann}), bis du speicherst oder ihn verwirfst.":
        "Lo stato precedente è conservato ({wann}) finché salvi o lo scarti.",
    "Einstellungen – hell oder dunkel, im Menü und in Claude, neue Fassungen, alles zurücksetzen":
        "Impostazioni – chiaro o scuro, nel menu e in Claude, nuove versioni, reimpostare tutto",
    "Er ist aufbewahrt ({wann}); gezeigt wird das Beispiel.":
        "È conservato ({wann}); viene mostrato [Beispiel:il].",
    "Fehler": "Errore",
    "Kern nicht bereit": "Motore non pronto",
    (
        "Speichern – alle Projekte als .json-Datei herunterladen (der Arbeitsstand liegt ohnehin "
        "in {ordner})"):
        (
            "Salvare – scaricare tutti [Projekt:i] come [Datei:sg] .json (lo stato di lavoro si "
            "trova comunque in {ordner})"),
    "Verwerfen": "Scartare",
    "geändert …": "modificato …",
    "rechnet …": "[Berechnung:sg] in corso …",
    "seit der letzten Datei geändert": "modificato dall’ultimo [Datei:sg]",
    "{name} gespeichert.": "{name} salvato.",
}
