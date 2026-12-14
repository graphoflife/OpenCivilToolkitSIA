# Die Sätze aus web/js/lastfaelle*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "+ Kombination": "+ Combination",
    "+ Lastfall": "+ [Lastfall:Sg]",
    "Beiwert für «{name}» – 0: zählt nicht": "Factor for “{name}” – 0: not counted",
    "Der gewählte Fall ist gelöscht.": "The selected case has been deleted.",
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
    "{name} (Kombination)": "{name} (combination)",
    "{n} {n:Lastfall|Lastfälle}": "{n} {n:load case|load cases}",
    "– Fall wählen –": "– choose case –",
    "– gelöscht, einen Fall wählen –": "– deleted, choose a case –",
    "– kein Lastfall –": "– no [Lastfall:sg] –",
}
