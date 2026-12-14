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
    "Eine Eingabe fehlt": "Manca [Eingabe:un]",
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
    "alle Nachweise erfüllt": "tutte le [Nachweis:pl] soddisfatte",
    "ein Bauteil": "[Bauteil:un]",
    "ein Bauteil ist falsch": "[Bauteil:un] è errato",
    "ein Material": "[Material:un]",
    "ein Material ist falsch": "[Material:un] è errato",
    "ein Nachweis nicht erfüllt": "[Nachweis:un] non soddisfatta",
    "ein Nachweis nicht geführt": "[Nachweis:un] non eseguita",
    "einem Bauteil": "[Bauteil:un]",
    "einem Bauteil fehlt noch etwas": "a [Bauteil:un] manca ancora qualcosa",
    "einem Material": "[Material:un]",
    "einem Material fehlt noch etwas": "a [Material:un] manca ancora qualcosa",
    "geändert …": "modificato …",
    "rechnet …": "[Berechnung:sg] in corso …",
    "seit der letzten Datei geändert": "modificato dall’ultimo [Datei:sg]",
    "{name} gespeichert.": "{name} salvato.",
    "{n} Bauteile": "{n} [Bauteil:pl]",
    "{n} Bauteile sind falsch": "{n} [Bauteil:pl] sono errati",
    "{n} Bauteilen": "{n} [Bauteil:pl]",
    "{n} Bauteilen fehlt noch etwas": "a {n} [Bauteil:pl] manca ancora qualcosa",
    "{n} Eingaben fehlen": "mancano {n} [Eingabe:pl]",
    "{n} Materialien": "{n} [Material:pl]",
    "{n} Materialien fehlt noch etwas": "a {n} [Material:pl] manca ancora qualcosa",
    "{n} Materialien sind falsch": "{n} [Material:pl] sono errati",
    "{n} Nachweise nicht erfüllt": "{n} [Nachweis:pl] non soddisfatte",
    "{n} Nachweise nicht geführt": "{n} [Nachweis:pl] non eseguite",
    "{n} Werte bestimmt": "{n} valori determinati",
    "{teile} und {stoffe} fehlt noch etwas": "a {teile} e a {stoffe} manca ancora qualcosa",
    "{teile} und {stoffe} sind falsch": "{teile} e {stoffe} sono errati",
}
