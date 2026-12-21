# Die Sätze aus web/js/apps*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Blechdecke h {h}": "[Blechverbunddecke:Sg] h {h}",
    "Die Sandbox beginnt neu.": "Le bac à sable recommence à zéro.",
    "Mate­rialien": "[Material:Pl]",
    "Nicht angelegt": "Non créé",
    "Nicht gelöscht": "Non supprimé",
    "Nicht kopiert": "Non copié",
    "Nicht zurückgesetzt": "Non réinitialisé",
    "Python-Skripte": "Scripts Python",
    "Skript hinzufügen": "Ajouter un script",
    "Variablen": "Variables",
    "eigen": "propre",
    "kein Skript": "aucun script",
    "leer": "vide",
    "mit Erdbeben": "avec [Erdbeben:sg]",
    "ohne Polygon": "sans polygone",
    "unendlich lang, α = {alpha}°, t = {tiefe} m": "infiniment long, α = {alpha}°, t = {tiefe} m",
    "{art} hinzufügen": "Ajouter {art}",
    "{g} {g:Geschoss|Geschosse}, ohne Kern": "{g} {g:étage|étages}, sans [Kern:sg]",
    "{g} {g:Geschoss|Geschosse}, {n} {n:Kernquerschnitt|Kernquerschnitte}":
        "{g} {g:étage|étages}, {n} {n:section de noyau|sections de noyau}",
    "{n} {n:Anker|Anker}": "{n} {n:tirant|tirants}",
    "{n} {n:Gleitkreis|Gleitkreise}": "{n} {n:cercle de glissement|cercles de glissement}",
    "{n} {n:Gleitpolygon|Gleitpolygone}": "{n} {n:polygone de glissement|polygones de glissement}",
    "{n} {n:Last|Lasten}": "{n} {n:charge|charges}",
    "{n} {n:Platte|Platten}": "{n} {n:dalle|dalles}",
    "{n} {n:Schicht|Schichten}": "{n} {n:couche|couches}",
    "{n} {n:Stab|Stäbe}": "{n} {n:barre|barres}",
    "{n} {n:Wand|Wände}": "{n} {n:paroi|parois}",
    "{n} {n:Zeile|Zeilen}": "{n} {n:ligne|lignes}",
    "{n} {n:Öffnung|Öffnungen}": "{n} {n:ouverture|ouvertures}",
    (
        "{scheiben} {scheiben:Scheibe|Scheiben}, {lager} {lager:Lager|Lager}, {lasten} "
        "{lasten:Last|Lasten}"):
        (
            "{scheiben} {scheiben:voile|voiles}, {lager} {lager:appui|appuis}, {lasten} "
            "{lasten:charge|charges}"),
    "{wie}: {meldung}": "{wie} : {meldung}",
    "«{name}» angelegt, eine Kopie von {vorlage}.": "« {name} » créé, une copie de {vorlage}.",
    "Eine Kopie als gewöhnlicher Eintrag – sie hängt nicht mehr am Fundament":
        "Une copie comme [Eintrag:sg] ordinaire – elle ne dépend plus de [Fundament:le]",
    "Frei kopieren": "Copier comme [Eintrag:sg] indépendante",
    "Zum Fundament «{name}»": "Aller à [Fundament:le] « {name} »",
    "Allgemein": "Général",
    "Baugrund und Fundamente": "[Baugrund:Sg] et [Fundament:pl]",
    "Querschnitte und Bauteile": "[Querschnitt:Pl] et [Bauteil:pl]",
    "Tragwerke": "[Tragwerk:Pl]",
}
