# Die Sätze aus web/js/apps*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Blechdecke h {h}": "[Blechverbunddecke:Sg] h {h}",
    "Die Sandbox beginnt neu.": "The sandbox starts afresh.",
    "Mate­rialien": "[Material:Pl]",
    "Nicht angelegt": "Not created",
    "Nicht gelöscht": "Not deleted",
    "Nicht kopiert": "Not copied",
    "Nicht zurückgesetzt": "Not reset",
    "Python-Skripte": "Python scripts",
    "Skript hinzufügen": "Add script",
    "Variablen": "Variables",
    "eigen": "own",
    "kein Skript": "no script",
    "leer": "empty",
    "mit Erdbeben": "with [Erdbeben:sg]",
    "ohne Polygon": "without polygon",
    "unendlich lang, α = {alpha}°, t = {tiefe} m": "infinitely long, α = {alpha}°, t = {tiefe} m",
    "{art} hinzufügen": "Add {art}",
    "{g} {g:Geschoss|Geschosse}, ohne Kern": "{g} {g:storey|storeys}, without [Kern:sg]",
    "{g} {g:Geschoss|Geschosse}, {n} {n:Kernquerschnitt|Kernquerschnitte}":
        "{g} {g:storey|storeys}, {n} {n:core cross-section|core cross-sections}",
    "{n} {n:Anker|Anker}": "{n} {n:anchor|anchors}",
    "{n} {n:Gleitkreis|Gleitkreise}": "{n} {n:slip circle|slip circles}",
    "{n} {n:Gleitpolygon|Gleitpolygone}": "{n} {n:slip polygon|slip polygons}",
    "{n} {n:Last|Lasten}": "{n} {n:load|loads}",
    "{n} {n:Platte|Platten}": "{n} {n:slab|slabs}",
    "{n} {n:Schicht|Schichten}": "{n} {n:layer|layers}",
    "{n} {n:Stab|Stäbe}": "{n} {n:member|members}",
    "{n} {n:Wand|Wände}": "{n} {n:wall|walls}",
    "{n} {n:Zeile|Zeilen}": "{n} {n:line|lines}",
    "{n} {n:Öffnung|Öffnungen}": "{n} {n:opening|openings}",
    (
        "{scheiben} {scheiben:Scheibe|Scheiben}, {lager} {lager:Lager|Lager}, {lasten} "
        "{lasten:Last|Lasten}"):
        (
            "{scheiben} {scheiben:diaphragm|diaphragms}, {lager} {lager:support|supports}, "
            "{lasten} {lasten:load|loads}"),
    "{wie}: {meldung}": "{wie}: {meldung}",
    "«{name}» angelegt, eine Kopie von {vorlage}.": "“{name}” created, a copy of {vorlage}.",
    "Eine Kopie als gewöhnlicher Eintrag – sie hängt nicht mehr am Fundament":
        "A copy as an ordinary [Eintrag:sg] – it no longer depends on the [Fundament:sg]",
    "Frei kopieren": "Copy as independent [Eintrag:sg]",
    "Zum Fundament «{name}»": "Go to the [Fundament:sg] “{name}”",
    "Allgemein": "General",
    "Baugrund und Fundamente": "[Baugrund:Sg] and [Fundament:pl]",
    "Querschnitte und Bauteile": "[Querschnitt:Pl] and [Bauteil:pl]",
    "Tragwerke": "[Tragwerk:Pl]",
}
