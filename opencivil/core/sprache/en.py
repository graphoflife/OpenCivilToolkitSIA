"""
opencivil/core/sprache/en.py -- die Sätze auf Englisch.

VERANTWORTUNG:
Zu jeder deutschen Vorlage die übersetzte, mit denselben Platzhaltern
(:class:`opencivil.core.sprache.text.T`), und zu jedem Begriff des Lexikons
sein Wort (:mod:`opencivil.core.sprache.lexikon`). Was hier fehlt, kommt
deutsch an. Ein Wort ohne Quelle ist noch nicht nachgeschlagen.
"""

from __future__ import annotations

from typing import Dict, FrozenSet

from opencivil.core.sprache.formen import Wort

#: Einzahl nur bei 1 (:data:`opencivil.core.sprache.text.EINZAHL`).
EINZAHL = "eins"

#: Die Wörter aus einem Buchstaben: am Satzanfang gross, kein Formelzeichen
#: (:func:`opencivil.core.sprache.text.satzanfang`).
EINBUCHSTABIG: FrozenSet[str] = frozenset({"a", "I"})

#: Die Begriffe des Lexikons, je nach ihrer deutschen Einzahl.
WOERTER: Dict[str, Wort] = {
    "Beton": Wort("concrete", "concretes", ""),
    "Betonstahl": Wort("reinforcing steel", "reinforcing steels", ""),
    "Baustahl": Wort("structural steel", "structural steels", ""),
    "Spannstahl": Wort("prestressing steel", "prestressing steels", ""),
    "Holz": Wort("timber", "timbers", ""),
    "Profilblechstahl": Wort("profiled sheet steel", "profiled sheet steels", ""),
    "Flüssigkeit": Wort("liquid", "liquids", ""),
    "Mauerwerk": Wort("masonry", "masonry", ""),
}

SAETZE: Dict[str, str] = {
    "und": "and",
    "oder": "or",
    "{art:m=Neuer|f=Neue|n=Neues} {art}":
        "New {art}",
    "{art:m=Eigener|f=Eigene|n=Eigenes} {art}":
        "Custom {art}",
    "{art:einen}":
        "{art:a}",
    "{art:keinen}":
        "no {art}",
    "{art:kein}":
        "no {art}",
    "{arten:kein}":
        "no {arten}",

    # Die Seite: die Einstellungen und die Fassung (web/js/einstellungen.js, fassung.js).
    "Einstellungen":
        "Settings",
    "Fassung":
        "Version",
    "Fassung {nummer}":
        "Version {nummer}",
    "Datenfassung {nummer}":
        "Data version {nummer}",
    "alle Fassungen":
        "all versions",
    (
        "Die Form, in der Projekte gespeichert werden. Eine Datei aus einer älteren Datenfassung "
        "geht auf; eine aus einer neueren braucht eine neuere Fassung des Werkzeugs."):
        (
            "The form in which projects are saved. A file from an older data version opens; one "
            "from a newer one needs a newer version of the tool."),
    "Neu in Fassung {nummer}":
        "New in version {nummer}",
    "Sprache":
        "Language",
    "In dieser Sprache spricht die Seite, und in ihr schreibt sie die Berichte.":
        "The page speaks this language, and writes its reports in it.",
    "Auch Claude antwortet in ihr.":
        "Claude answers in it too.",
    "Ein Wechsel lädt die Seite neu; dein Stand bleibt.":
        "Switching reloads the page; your work stays.",
    "Massgebend ist die deutsche Fassung; die anderen Sprachen sind Übersetzungen.":
        "The German version is authoritative; the other languages are translations.",
    "Die Sprache der Seite – ein Wechsel lädt sie neu":
        "The language of the page – switching reloads it",
    "Sprache wechseln":
        "Switch language",
    (
        "Der jetzige Stand lässt sich in diesem Browser nicht ablegen. Was nicht als Datei "
        "gespeichert ist, wäre nach dem Wechsel weg."):
        (
            "The current state cannot be stored in this browser. Whatever is not saved as a file "
            "would be gone after switching."),
    "Trotzdem wechseln":
        "Switch anyway",
    "Die Seite lädt neu, in der gewählten Sprache.":
        "The page reloads in the chosen language.",
    "Dieser Browser kann sich keine Wahl merken – die Sprache bleibt.":
        "This browser cannot remember a choice – the language stays.",
    "Darstellung":
        "Appearance",
    "Die Seite hell oder dunkel. Die Wahl bleibt in diesem Browser, bis du sie änderst.":
        "The page light or dark. The choice stays in this browser until you change it.",
    "hell":
        "light",
    "dunkel":
        "dark",
    "Die Seite hell oder dunkel – Klicken schaltet um":
        "The page light or dark – click to switch",
    "Programm":
        "Program",
    "Updates":
        "Updates",
    "Alles zurücksetzen":
        "Reset everything",
    (
        "Was die Seite für den Betrieb ohne Netz geladen hat, bleibt. Wer etwas behalten will, "
        "speichert es vorher als Datei; «Öffnen» holt es zurück."):
        (
            "What the page has loaded for working offline stays. Whoever wants to keep something "
            "saves it as a file first; “Open” brings it back."),
    "Alle Projekte speichern":
        "Save all projects",
    "Alles zurücksetzen …":
        "Reset everything …",
    "«{name}»":
        "“{name}”",
    "alle Projekte mit ihren Sandboxen":
        "all projects with their sandboxes",
    "das Projekt {name} mit seinen Sandboxen":
        "the project {name} with its sandboxes",
    "die {n} Projekte {namen} mit ihren Sandboxen":
        "the {n} projects {namen} with their sandboxes",
    "einen aufbewahrten Stand":
        "one kept state",
    "{n} aufbewahrte Stände":
        "{n} kept states",
    (
        "die Einstellungen der Oberfläche, etwa die Darstellung, wo die Werkzeuge im "
        "Zeichenfenster stehen und welche Bereiche zugeklappt sind"):
        (
            "the settings of the interface, such as the appearance, where the tools sit in the "
            "drawing window and which sections are collapsed"),
    (
        "Löscht den Arbeitsstand in {datei}: {projekte}. Dazu alles, was diese Seite in deinem "
        "Browser abgelegt hat: {rest}."):
        (
            "Deletes the working state in {datei}: {projekte}. Also everything this page has "
            "stored in your browser: {rest}."),
    "Löscht alles, was diese Seite in deinem Browser abgelegt hat: {alles}.":
        "Deletes everything this page has stored in your browser: {alles}.",
    "Danach beginnt die Seite wie beim ersten Besuch, hell und mit dem Beispiel.":
        "After that the page starts as on the first visit, light and with the example.",
    (
        "Der jetzige Stand ist noch nicht als Datei gespeichert. Zurücksetzen lässt sich nicht "
        "zurücknehmen."):
        "The current state is not yet saved as a file. Resetting cannot be undone.",
    "Zurücksetzen lässt sich nicht zurücknehmen.":
        "Resetting cannot be undone.",
    "Zurücksetzen":
        "Reset",
    "Der Arbeitsstand und alles im Browser gehen weg; die Seite beginnt neu, mit dem Beispiel.":
        (
            "The working state and everything in the browser go away; the page starts over, with "
            "the example."),
    "Alles im Browser geht weg; die Seite beginnt neu, mit dem Beispiel.":
        "Everything in the browser goes away; the page starts over, with the example.",
}

#: Die deutschen Sätze, deren Übersetzung nochmals zu lesen ist: ihr deutscher
#: Satz hat sich geändert, und die Übersetzung zog mit
#: (``werkzeug/sprache_nachziehen.py``). Sie gilt weiter; fertig ist die
#: Sprache erst, wenn hier nichts mehr steht.
ZU_PRUEFEN: FrozenSet[str] = frozenset()
