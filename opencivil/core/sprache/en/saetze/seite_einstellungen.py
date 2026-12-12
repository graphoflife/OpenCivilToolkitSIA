# Die Sätze aus web/js/einstellungen*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Einstellungen": "Settings",
    "Fassung": "Version",
    "Sprache": "Language",
    "In dieser Sprache spricht die Seite, und in ihr schreibt sie die Berichte.":
        "The page speaks this language, and writes its [Bericht:pl] in it.",
    "Auch Claude antwortet in ihr.": "Claude answers in it too.",
    "Ein Wechsel lädt die Seite neu; dein Stand bleibt.":
        "Switching reloads the page; your work stays.",
    "Massgebend ist die deutsche Fassung; die anderen Sprachen sind Übersetzungen.":
        "The German version is authoritative; the other languages are translations.",
    "Die Sprache der Seite – ein Wechsel lädt sie neu":
        "The language of the page – switching reloads it",
    "Sprache wechseln": "Switch language",
    (
        "Der jetzige Stand lässt sich in diesem Browser nicht ablegen. Was nicht als Datei "
        "gespeichert ist, wäre nach dem Wechsel weg."):
        (
            "The current state cannot be stored in this browser. Whatever is not saved as "
            "[Datei:a] would be gone after switching."),
    "Trotzdem wechseln": "Switch anyway",
    "Die Seite lädt neu, in der gewählten Sprache.": "The page reloads in the chosen language.",
    "Dieser Browser kann sich keine Wahl merken – die Sprache bleibt.":
        "This browser cannot remember a choice – the language stays.",
    "Darstellung": "Appearance",
    "Die Seite hell oder dunkel. Die Wahl bleibt in diesem Browser, bis du sie änderst.":
        "The page light or dark. The choice stays in this browser until you change it.",
    "hell": "light",
    "dunkel": "dark",
    "Die Seite hell oder dunkel – Klicken schaltet um": "The page light or dark – click to switch",
    "Programm": "Program",
    "Updates": "Updates",
    "Alles zurücksetzen": "Reset everything",
    (
        "Was die Seite für den Betrieb ohne Netz geladen hat, bleibt. Wer etwas behalten will, "
        "speichert es vorher als Datei; «Öffnen» holt es zurück."):
        (
            "What the page has loaded for working offline stays. Whoever wants to keep something "
            "saves it as [Datei:a] first; “Open” brings it back."),
    "Alle Projekte speichern": "Save all [Projekt:pl]",
    "Alles zurücksetzen …": "Reset everything …",
    "«{name}»": "“{name}”",
    "alle Projekte mit ihren Sandboxen": "all [Projekt:pl] with their sandboxes",
    "das Projekt {name} mit seinen Sandboxen": "the [Projekt:sg] {name} with its sandboxes",
    "die {n} Projekte {namen} mit ihren Sandboxen":
        "the {n} [Projekt:pl] {namen} with their sandboxes",
    "einen aufbewahrten Stand": "one kept state",
    "{n} aufbewahrte Stände": "{n} kept states",
    (
        "die Einstellungen der Oberfläche, etwa die Darstellung, wo die Werkzeuge im "
        "Zeichenfenster stehen und welche Bereiche zugeklappt sind"):
        (
            "the settings of the interface, such as the appearance, where the tools sit in the "
            "[Zeichnung:sg] window and which panels are collapsed"),
    (
        "Löscht den Arbeitsstand in {datei}: {projekte}. Dazu alles, was diese Seite in deinem "
        "Browser abgelegt hat: {rest}."):
        (
            "Deletes the working state in {datei}: {projekte}. Also everything this page has "
            "stored in your browser: {rest}."),
    "Löscht alles, was diese Seite in deinem Browser abgelegt hat: {alles}.":
        "Deletes everything this page has stored in your browser: {alles}.",
    "Danach beginnt die Seite wie beim ersten Besuch, hell und mit dem Beispiel.":
        "After that the page starts as on the first visit, light and with the [Beispiel:sg].",
    (
        "Der jetzige Stand ist noch nicht als Datei gespeichert. Zurücksetzen lässt sich nicht "
        "zurücknehmen."):
        "The current state is not yet saved as [Datei:a]. Resetting cannot be undone.",
    "Zurücksetzen lässt sich nicht zurücknehmen.": "Resetting cannot be undone.",
    "Zurücksetzen": "Reset",
    "Der Arbeitsstand und alles im Browser gehen weg; die Seite beginnt neu, mit dem Beispiel.":
        (
            "The working state and everything in the browser go away; the page starts over, with "
            "the [Beispiel:sg]."),
    "Alles im Browser geht weg; die Seite beginnt neu, mit dem Beispiel.":
        "Everything in the browser goes away; the page starts over, with the [Beispiel:sg].",
}
