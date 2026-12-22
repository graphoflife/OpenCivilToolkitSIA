# Die Sätze aus web/js/balkensystem*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "+ Querschnitt": "+ [Querschnitt:Sg]",
    "+ eigenes Material": "+ [Material:Sg] propre",
    "Analyse": "Analyse",
    "Art": "Type",
    "Bearbeiten: woher {kennwerte} kommen, Masse":
        "Modifier : provenance de {kennwerte}, dimensions",
    "Das E der Stäbe «gemäss Querschnitt»": "Le E [Stab:des] « selon [Querschnitt:le] »",
    "Der Kern nennt die Materialien, sobald die {bauteil} rechnet.":
        "[Kern:Le] indique [Material:les] dès que [Berechnung:le] ({bauteil}) aboutit.",
    "Die Form des Querschnitts": "La forme de [Querschnitt:le]",
    "E-Modul": "Module E",
    "Ein {art} aus dem Projekt": "{art} [Projekt:du]",
    "Ein {art} des Projekts": "{art} issu [Projekt:du]",
    "Gelenk Anfang": "[Gelenk:Sg] au début",
    "Gelenk Anfang, Ende": "[Gelenk:Pl] au début, à la fin",
    "Gelenk Ende": "[Gelenk:Sg] à la fin",
    "Im Projekt gibt es {keinen} – anlegen in der App «Materialien»":
        "Il n’y a {keinen} dans [Projekt:le] – à créer dans l’app « [Material:Pl] »",
    "Im Projekt gibt es {keinen} – anlegen in der App «Materialien».":
        "Il n’y a {keinen} dans [Projekt:le] – à créer dans l’app « [Material:Pl] ».",
    "Je Stab Dichte mal g = 10 m/s² mal Fläche – beim Beton die Dichte des Stahlbetons":
        (
            "Par [Stab:sg] : masse volumique fois g = 10 m/s² fois aire – pour [Beton:le], la "
            "masse volumique [Stahlbeton:du]"),
    "Material löschen": "Supprimer [Material:le]",
    "Moment, bei dem E_eq gilt – {vorzeichen}":
        "[Moment:Sg] pour lequel E_eq s’applique – {vorzeichen}",
    "Name": "Nom",
    "Name des Materials – so steht es im Bericht":
        "Nom [Material:du] – tel qu’il figure dans [Bericht:le]",
    "Name des Querschnitts": "Nom de [Querschnitt:le]",
    "Noch kein Material – ein Stab braucht eines.":
        "Pas encore [Material:de] – [Stab:un] en a besoin.",
    "Noch kein Querschnitt.": "Pas encore [Querschnitt:de].",
    "Noch keine {bauteil} gewählt.": "Pas encore choisi : {bauteil}.",
    "Normalkraft, bei der E_eq gilt – Zug positiv":
        "[Normalkraft:Sg] pour lequel E_eq s’applique – traction positive",
    (
        "Ob E₀ oder E_eq, wählt man hier, sobald ein Stab das Material «gemäss Querschnitt» nimmt "
        "– sonst gilt das E seines Materials."):
        (
            "Le choix entre E₀ et E_eq se fait ici dès qu’[Stab:un] prend [Material:le] « selon "
            "[Querschnitt:le] » – sinon, c’est le E de son [Material:sg] qui s’applique."),
    "Querschnitt löschen": "Supprimer [Querschnitt:le]",
    "Rechenwerte wie in der Analyse": "Valeurs comme dans l’analyse",
    "Reihe": "Série",
    "Statik-Analyse": "Analyse statique",
    "Tragwerk": "[Tragwerk:Sg]",
    "Um welche Achse sich das Profil im Rahmen biegt":
        "Autour de quel [Achse:sg] [Profil:le] fléchit dans [Rahmen:le]",
    "Vom Material des Projekts – zu ändern in der App «Materialien»":
        "Issu [Material:du] [Projekt:du] – à modifier dans l’app « [Material:Pl] »",
    "Vorzeichen": "Conventions de signe",
    "Woher {kennwerte} kommen": "Provenance de {kennwerte}",
    "an {knoten}": "en {knoten}",
    "auf {stab}": "sur {stab}",
    "bei {stelle} %": "à {stelle} %",
    "eigenes": "propre",
    "gemäss Querschnitt": "selon [Querschnitt:le]",
    "kein Diagramm": "[Diagramm:aucun]",
    "kein Material": "[Material:aucun]",
    "kein Querschnitt": "[Querschnitt:aucun]",
    "kein Stab": "[Stab:aucun]",
    "trägt": "utilisé par",
    "trägt keinen Stab": "utilisé par [Stab:aucun]",
    "trägt {staebe}": "utilisé par {staebe}",
    "{achse} fest": "{achse} fixe",
    "{achse} gebettet": "{achse} sur [Bettung:sg]",
    "{kennwerte} aus": "{kennwerte} depuis",
    "{kennwert} von Hand": "{kennwert} à la main",
    "{n} {n:Diagramm|Diagramme}": "{n} {n:[Diagramm:sg]|[Diagramm:pl]}",
    "{n} {n:Material|Materialien}": "{n} {n:[Material:sg]|[Material:pl]}",
    "{n} {n:Querschnitt|Querschnitte}": "{n} {n:[Querschnitt:sg]|[Querschnitt:pl]}",
    "{profil} · um {achse}": "{profil} · autour de {achse}",
    "«{name}» trägt noch {staebe}.": "« {name} » est encore utilisé par {staebe}.",
    "– nicht gewählt –": "– non choisi –",
    "← alle Querschnitte": "← toutes [Querschnitt:les]",
    "{wo}: –": "{wo} : –",
    "bei {stelle}": "à {stelle}",
    "noch ohne Wert": "encore sans valeur",
}
