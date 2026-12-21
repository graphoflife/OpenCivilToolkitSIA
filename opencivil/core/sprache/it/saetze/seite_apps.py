# Die Sätze aus web/js/apps*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Blechdecke h {h}": "[Blechverbunddecke:Sg] h {h}",
    "Die Sandbox beginnt neu.": "La sandbox ricomincia da capo.",
    "Mate­rialien": "[Material:Pl]",
    "Nicht angelegt": "Non creato",
    "Nicht gelöscht": "Non eliminato",
    "Nicht kopiert": "Non copiato",
    "Nicht zurückgesetzt": "Non reimpostato",
    "Python-Skripte": "Script Python",
    "Skript hinzufügen": "Aggiungere uno script",
    "Variablen": "Variabili",
    "eigen": "proprio",
    "kein Skript": "nessuno script",
    "leer": "vuota",
    "mit Erdbeben": "con [Erdbeben:sg]",
    "ohne Polygon": "senza poligono",
    "unendlich lang, α = {alpha}°, t = {tiefe} m":
        "infinitamente lunga, α = {alpha}°, t = {tiefe} m",
    "{art} hinzufügen": "Aggiungere {art}",
    "{g} {g:Geschoss|Geschosse}, ohne Kern": "{g} {g:piano|piani}, senza [Kern:sg]",
    "{g} {g:Geschoss|Geschosse}, {n} {n:Kernquerschnitt|Kernquerschnitte}":
        "{g} {g:piano|piani}, {n} {n:sezione del nucleo|sezioni del nucleo}",
    "{n} {n:Anker|Anker}": "{n} {n:tirante|tiranti}",
    "{n} {n:Gleitkreis|Gleitkreise}": "{n} {n:cerchio di scorrimento|cerchi di scorrimento}",
    "{n} {n:Gleitpolygon|Gleitpolygone}": "{n} {n:poligono di scorrimento|poligoni di scorrimento}",
    "{n} {n:Last|Lasten}": "{n} {n:carico|carichi}",
    "{n} {n:Platte|Platten}": "{n} {n:piastra|piastre}",
    "{n} {n:Schicht|Schichten}": "{n} {n:strato|strati}",
    "{n} {n:Stab|Stäbe}": "{n} {n:asta|aste}",
    "{n} {n:Wand|Wände}": "{n} {n:parete|pareti}",
    "{n} {n:Zeile|Zeilen}": "{n} {n:riga|righe}",
    "{n} {n:Öffnung|Öffnungen}": "{n} {n:apertura|aperture}",
    (
        "{scheiben} {scheiben:Scheibe|Scheiben}, {lager} {lager:Lager|Lager}, {lasten} "
        "{lasten:Last|Lasten}"):
        (
            "{scheiben} {scheiben:lastra|lastre}, {lager} {lager:appoggio|appoggi}, {lasten} "
            "{lasten:carico|carichi}"),
    "{wie}: {meldung}": "{wie}: {meldung}",
    "«{name}» angelegt, eine Kopie von {vorlage}.": "«{name}» creato, una copia di {vorlage}.",
    "Eine Kopie als gewöhnlicher Eintrag – sie hängt nicht mehr am Fundament":
        "Una copia come [Eintrag:sg] normale – non dipende più [Fundament:dal]",
    "Frei kopieren": "Copiare come [Eintrag:sg] indipendente",
    "Zum Fundament «{name}»": "Andare [Fundament:al] «{name}»",
    "Allgemein": "Generale",
    "Baugrund und Fundamente": "[Baugrund:Sg] e [Fundament:pl]",
    "Querschnitte und Bauteile": "[Querschnitt:Pl] e [Bauteil:pl]",
    "Tragwerke": "[Tragwerk:Pl]",
}
