# Die Sätze aus web/js/lastfaelle*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "+ Kombination": "+ Combination",
    "+ Lastfall": "+ [Lastfall:Sg]",
    "Beiwert für «{name}» – 0: zählt nicht": "Factor for “{name}” – 0: not counted",
    "Dessen Lasten zeigt und bearbeitet die Zeichnung":
        "The [Zeichnung:sg] shows and edits its [Last:pl]",
    "Diagramm löschen": "Delete [Diagramm:sg]",
    "Eine Punktlast an diesem Knoten im Lastfall «{name}»":
        "A [Einzellast:sg] at this [Knoten:sg] in [Lastfall:sg] “{name}”",
    "Für Lasten zuerst unter «Lastfälle» einen Lastfall anlegen.":
        "For [Last:pl], first create a [Lastfall:sg] under “[Lastfall:Pl]”.",
    "Für eine Last zuerst oben in der Leiste einen Lastfall wählen.":
        "For a [Last:sg], first choose a [Lastfall:sg] in the bar at the top.",
    "Kein Fall gewählt.": "No case selected.",
    "Kein Lastfall gewählt – oben in der Leiste einen wählen.":
        "No [Lastfall:sg] selected – choose one in the bar at the top.",
    "Kombination löschen": "Delete combination",
    "Lastfall löschen": "Delete [Lastfall:sg]",
    "Lastfall «{name}»": "[Lastfall:Sg] “{name}”",
    "Lastkombinationen": "[Lastkombination:Pl]",
    "Lastkombi­nationen": "[Lastkombination:Pl]",
    "Name des Lastfalls – so steht er im Bericht":
        "Name of the [Lastfall:sg] – as it appears in the [Bericht:sg]",
    "Nicht angelegt: {meldung}": "Not created: {meldung}",
    "Nicht gelöscht: {meldung}": "Not deleted: {meldung}",
    "Noch keine Kombination.": "No combination yet.",
    "Was das Diagramm zeigt": "What the [Diagramm:sg] shows",
    "Welcher Lastfall oder welche Kombination": "Which [Lastfall:sg] or combination",
    "Wofür die Kombination gilt": "What the combination applies to",
    "Zuerst einen Lastfall anlegen.": "Create a [Lastfall:sg] first.",
    "von selbst, {formel}": "automatic, {formel}",
    "von selbst, {formel} · dazu {n} {n:Last|Lasten}":
        "automatic, {formel} · plus {n} {n:load|loads}",
    "{n} {n:Lastfall|Lastfälle}": "{n} {n:load case|load cases}",
    "– Fall wählen –": "– choose case –",
    "– kein Lastfall –": "– no [Lastfall:sg] –",
    (
        "Alle Kombinationen bilden sich selbst, aus der Einwirkung jedes Lastfalls. Die von Hand "
        "zählen dazu."):
        (
            "All combinations form by themselves, from the [Einwirkung:sg] of each [Lastfall:sg]. "
            "Those made by hand count as well."),
    "Als eigene Kombination übernehmen, zum Ändern":
        "Take over as an own combination, to be changed",
    "Automatisch nach SIA 260": "Automatic per SIA 260",
    "Automatisch, {gruppe}: {n}": "Automatic, {gruppe}: {n}",
    "Den gewählten Fall gibt es nicht mehr.": "The chosen case no longer exists.",
    "Der gewählte Fall ist noch nicht gerechnet.": "The chosen case has not been calculated yet.",
    "Kategorie": "Category",
    "Noch wählen, welche Einwirkung es ist.": "Still to choose: which [Einwirkung:sg] it is.",
    "Sie bilden sich, sobald das Bauteil rechnet.":
        "They form as soon as the [Bauteil:sg] is calculated.",
    "Von Hand": "By hand",
    "Welche Einwirkung der Lastfall ist": "Which [Einwirkung:sg] the [Lastfall:sg] is",
    "Wofür die Fläche genutzt wird": "What the area is used for",
    "– gibt es nicht mehr, einen Fall wählen –": "– no longer exists, choose a case –",
    "Umhüllende": "Envelope",
    "Aus der Wahl nehmen": "Remove from the selection",
    "Welcher Lastfall, welche Kombination oder welche Umhüllende":
        "Which [Lastfall:sg], combination or envelope",
    "{n} {n:gewählte Kombination gibt es|gewählte Kombinationen gibt es} nicht mehr.":
        "{n} {n:selected combination no longer exists|selected combinations no longer exist}.",
}
