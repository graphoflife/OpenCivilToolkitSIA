# Die Sätze aus opencivil/mcp/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "# Projekt «{name}» – {stand}": "# [Projekt:Sg] “{name}” – {stand}",
    "## Es fehlen Eingaben": "## Missing [Eingabe:pl]",
    "({titel}): {sorten}": "({titel}): {sorten}",
    "- {app} ({liste}): {eintraege}": "- {app} ({liste}): {eintraege}",
    "- {app}: Liste «{liste}», Felder «{felder}»": "- {app}: list “{liste}”, fields “{felder}”",
    "1 Nachweis, erfüllt": "1 [Nachweis:sg], satisfied",
    "Angelegt": "Created",
    "Angelegt und gewählt.": "Created and selected.",
    "Das Projekt rechnet weiterhin nicht: {fehler}":
        "The [Projekt:sg] still does not compute: {fehler}",
    "Datei {pfad}": "[Datei:Sg] {pfad}",
    "Den ganzen Eintrag löscht eintrag_loeschen.":
        "To delete the whole [Eintrag:sg], use eintrag_loeschen.",
    (
        "Die Apps – je mit ihrer Liste, so heisst «app» in den anderen Werkzeugen, und dem Namen "
        "ihrer Felder (felder):"):
        (
            "The apps – each with its list, which is what “app” means in the other tools, and the "
            "name of its fields (felder):"),
    "Die Argumente von {werkzeug} sind ein JSON-Objekt, nicht {argumente}.":
        "The arguments of {werkzeug} are a JSON object, not {argumente}.",
    (
        "Die Datei stammt aus einer älteren Fassung. Beim Öffnen angepasst – gespeichert wird in "
        "der heutigen Form, die alte Datei bleibt dann als Sicherung:"):
        (
            "The [Datei:sg] comes from an older version. Adjusted when opened – it is saved in "
            "today’s form, and the old [Datei:sg] is then kept as a backup:"),
    "Die Datei {ziel} gibt es nicht.": "The [Datei:sg] {ziel} does not exist.",
    "Die Datei {ziel} lässt sich nicht lesen: {fehler}.":
        "The [Datei:sg] {ziel} cannot be read: {fehler}.",
    (
        "Die offene Mappe hat Änderungen, die noch nicht gespeichert sind – zuerst "
        "datei_speichern, oder mit verwerfen: true ohne sie weiter."):
        (
            "The open binder has unsaved changes – first datei_speichern, or continue without them"
            " with verwerfen: true."),
    "Ein Material legt material_anlegen an – mit Art und Sorte.":
        "A [Material:sg] is created with material_anlegen – with type and [Sorte:sg].",
    "Ein Pfad beginnt mit «/»: '/{pfad}' statt '{pfad}'.":
        "A path starts with “/”: “/{pfad}” instead of “{pfad}”.",
    "Ein Projekt «{name}» gibt es in der Mappe nicht.":
        "There is no [Projekt:sg] “{name}” in the binder.",
    "Ein Werkzeug «{name}» gibt es nicht. Möglich sind: {namen}.":
        "There is no tool “{name}”. Possible: {namen}.",
    "Ein leerer Stapel ist keine Anfrage.": "An empty batch is not a request.",
    "Eine App «{app}» gibt es nicht. Möglich sind: {moeglich}.":
        "There is no app “{app}”. Possible: {moeglich}.",
    (
        "Eine Art «{art}» gibt es nicht – gemeint ist eine App (arten) oder eine Klasse, wie "
        "felder sie unter «klasse» nennt."):
        (
            "There is no kind “{art}” – meant is an app (arten) or a class as felder names it "
            "under “klasse”."),
    "Eine Methode «{methode}» kennt dieser Server nicht.": "This server does not know “{methode}”.",
    "Eine Nachricht ist ein Objekt mit «jsonrpc»: «2.0».":
        "A message is an object with “jsonrpc”: “2.0”.",
    "Einen Eintrag «{eintrag}» gibt es im Projekt «{projekt}» nicht.":
        "There is no [Eintrag:sg] “{eintrag}” in the [Projekt:sg] “{projekt}”.",
    "Einen Eintrag «{eintrag}» gibt es in {app} nicht.":
        "There is no [Eintrag:sg] “{eintrag}” in {app}.",
    "Ersetzt": "Replaced",
    "Gelöscht: {ort} ({kennung}).": "Deleted: {ort} ({kennung}).",
    "Gemeint ist vielleicht «{gemeint}»?": "Did you mean “{gemeint}”?",
    "Geschrieben: {ziel} ({n} Zeichen).": "Written: {ziel} ({n} characters).",
    "Gespeichert: {ziel}.": "Saved: {ziel}.",
    (
        "Gespeichert: {ziel}. Die Datei, die dort stand, stammt aus einer älteren Fassung; sie "
        "bleibt als Sicherung: {sicherung}."):
        (
            "Saved: {ziel}. The [Datei:sg] that was there comes from an older version; it is kept "
            "as a backup: {sicherung}."),
    "Geändert": "Changed",
    "Geöffnet. {ueberblick}": "Opened. {ueberblick}",
    "In {ziel} steht kein JSON: {fehler}.": "{ziel} does not contain JSON: {fehler}.",
    "Kein JSON: {fehler}.": "Not JSON: {fehler}.",
    "Kopiert": "Copied",
    "Mappe: {datei}. {n} {n:Projekt|Projekte}: {projekte}.":
        "Binder: {datei}. {n} {n:[Projekt:sg]|[Projekt:pl]}: {projekte}.",
    "Materialien legt material_anlegen an, je Art mit einer ihrer Sorten:":
        "[Material:Pl] are created by material_anlegen, each type with one of its [Sorte:pl]:",
    "Möglich sind: keine.": "Possible: none.",
    "Möglich sind: {namen}.": "Possible: {namen}.",
    "Neu angelegt. {ueberblick}": "Newly created. {ueberblick}",
    "Noch ist keine Projektdatei offen – zuerst datei_oeffnen oder datei_neu.":
        "No [Projekt:sg] [Datei:sg] is open yet – first datei_oeffnen or datei_neu.",
    "Ohne die Sandboxen gerechnet, wie der Bericht.":
        "Computed without the sandboxes, like the [Bericht:sg].",
    "Pfad '{pfad}'": "Path “{pfad}”",
    "Pfad '{pfad}': die Liste hat {n} Einträge, 0 bis {letzte}.":
        "Path “{pfad}”: the list has {n} [Eintrag:pl], 0 to {letzte}.",
    "Pfad '{pfad}': die Liste ist leer.": "Path “{pfad}”: the list is empty.",
    "Pfad '{pfad}': in einer Liste zählt eine Nummer ab 0, nicht «-» – «-» hängt nur an.":
        "Path “{pfad}”: in a list, a number counts from 0, not “-” – “-” only appends.",
    "Pfad '{pfad}': in einer Liste zählt eine Nummer ab 0, nicht «{teil}».":
        "Path “{pfad}”: in a list, a number counts from 0, not “{teil}”.",
    "Pfad '{pfad}': je Änderung entweder «wert» oder «entfernen: true».":
        "Path “{pfad}”: each change has either “wert” or “entfernen: true”.",
    "Pfad '{pfad}': vor «{teil}» steht ein einzelner Wert ({wert}), kein Objekt und keine Liste.":
        (
            "Path “{pfad}”: before “{teil}” there is a single value ({wert}), not an object or a "
            "list."),
    "Projekt «{name}»:": "[Projekt:Sg] “{name}”:",
    "Text": "text",
    "Unerwarteter Fehler in {werkzeug}: {art}: {text}":
        "Unexpected error in {werkzeug}: {art}: {text}",
    "Wohin? Die Mappe ist neu und hat noch keine Datei – pfad angeben.":
        "Where to? The binder is new and has no [Datei:sg] yet – give pfad.",
    "Zurückgesetzt": "Reset",
    "eine Liste": "a list",
    "noch keine": "none yet",
    "noch ohne Datei": "no [Datei:sg] yet",
    "rechnet nicht": "does not compute",
    "{datei}, ungespeichert": "{datei}, unsaved",
    "{name} ({kennung}, {art})": "{name} ({kennung}, {art})",
    "{name} ({kennung}, {art}, eigenes)": "{name} ({kennung}, {art}, custom)",
    "{n} Nachweise, alle erfüllt": "{n} [Nachweis:pl], all satisfied",
    "{n} nicht geführt": "{n} not carried out",
    "{n} von {gesamt} {gesamt:Nachweis|Nachweisen} nicht erfüllt":
        "{n} of {gesamt} {gesamt:[Nachweis:sg]|[Nachweis:pl]} not satisfied",
    "{n} von {gesamt} {gesamt:Nachweis|Nachweisen} nicht geführt":
        "{n} of {gesamt} {gesamt:[Nachweis:sg]|[Nachweis:pl]} not carried out",
    "{ort} rechnet nicht für sich: ein Material rechnet in den Bauteilen, die es nehmen.":
        (
            "{ort} does not compute on its own: a [Material:sg] is computed in the [Bauteil:pl] "
            "that use it."),
    "{ort} rechnet nicht für sich: ein Skript läuft in der Konsole der Seite, nicht hier.":
        "{ort} does not compute on its own: a script runs in the console of the page, not here.",
    "{was}: {ort} ({kennung}).": "{was}: {ort} ({kennung}).",
    "{wo} Nr. {i}": "{wo} no. {i}",
    "{wo} ist eines von {werte}, nicht «{wert}».": "{wo} is one of {werte}, not “{wert}”.",
    "{wo} ist {wort}, nicht {wert}.": "{wo} is {wort}, not {wert}.",
    "{wo}: die Kennung bleibt '{kennung}' – auf sie zeigen andere Einträge.":
        "{wo}: the ID stays “{kennung}” – other [Eintrag:pl] point to it.",
    "{wo}: ein Argument «{name}» gibt es nicht.": "{wo}: there is no argument “{name}”.",
    "{wo}: ein Eintrag ist ein JSON-Objekt, nicht {roh}.":
        "{wo}: an [Eintrag:sg] is a JSON object, not {roh}.",
    "{wo}: es fehlt «{name}» – {beschreibung}": "{wo}: “{name}” is missing – {beschreibung}",
    "{ziel} gibt es schon. Überschreiben nur mit ueberschreiben: true.":
        "{ziel} already exists. Overwrite only with ueberschreiben: true.",
    "«params» ist ein Objekt.": "“params” is an object.",
    (
        "«{eintrag}» heissen mehrere: {gefunden} – mit app oder der Kennung sagen, welcher gemeint"
        " ist."):
        "Several are called “{eintrag}”: {gefunden} – say which one with app or the ID.",
    "«{name}» (gewählt)": "“{name}” (selected)",
    "{name} ({kennung}, {herkunft}, nur lesen)":
        "{name} ({kennung}, {herkunft}, read-only)",
}
