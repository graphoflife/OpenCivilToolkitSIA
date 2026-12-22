# Die Sätze aus web/js/balkensystem*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "+ Querschnitt": "+ [Querschnitt:Sg]",
    "+ eigenes Material": "+ custom [Material:sg]",
    "Analyse": "Analysis",
    "Art": "Type",
    "Bearbeiten: woher {kennwerte} kommen, Masse": "Edit: where {kennwerte} come from, dimensions",
    "Das E der Stäbe «gemäss Querschnitt»": "The E of the [Stab:pl] “from [Querschnitt:sg]”",
    "Der Kern nennt die Materialien, sobald die {bauteil} rechnet.":
        "The [Kern:sg] lists the [Material:pl] once the [Berechnung:sg] ({bauteil}) succeeds.",
    "Die Form des Querschnitts": "The shape of the [Querschnitt:sg]",
    "E-Modul": "E modulus",
    "Ein {art} aus dem Projekt": "{art} from the [Projekt:sg]",
    "Ein {art} des Projekts": "{art} of the [Projekt:sg]",
    "Gelenk Anfang": "[Gelenk:Sg] at start",
    "Gelenk Anfang, Ende": "[Gelenk:Pl] at start, end",
    "Gelenk Ende": "[Gelenk:Sg] at end",
    "Im Projekt gibt es {keinen} – anlegen in der App «Materialien»":
        "The [Projekt:sg] has {keinen} – create one in the “[Material:Pl]” app",
    "Im Projekt gibt es {keinen} – anlegen in der App «Materialien».":
        "The [Projekt:sg] has {keinen} – create one in the “[Material:Pl]” app.",
    "Je Stab Dichte mal g = 10 m/s² mal Fläche – beim Beton die Dichte des Stahlbetons":
        (
            "Per [Stab:sg]: density times g = 10 m/s² times area – for [Beton:sg], the density of "
            "[Stahlbeton:sg]"),
    "Material löschen": "Delete [Material:sg]",
    "Moment, bei dem E_eq gilt – {vorzeichen}": "[Moment:Sg] at which E_eq applies – {vorzeichen}",
    "Name": "Name",
    "Name des Materials – so steht es im Bericht":
        "Name of the [Material:sg] – as shown in the [Bericht:sg]",
    "Name des Querschnitts": "Name of the [Querschnitt:sg]",
    "Noch kein Material – ein Stab braucht eines.": "No [Material:sg] yet – a [Stab:sg] needs one.",
    "Noch kein Querschnitt.": "No [Querschnitt:sg] yet.",
    "Noch keine {bauteil} gewählt.": "No {bauteil} selected yet.",
    "Normalkraft, bei der E_eq gilt – Zug positiv":
        "[Normalkraft:Sg] at which E_eq applies – tension positive",
    (
        "Ob E₀ oder E_eq, wählt man hier, sobald ein Stab das Material «gemäss Querschnitt» nimmt "
        "– sonst gilt das E seines Materials."):
        (
            "E₀ or E_eq is chosen here as soon as a [Stab:sg] uses the [Material:sg] “from "
            "[Querschnitt:sg]” – otherwise the E of its [Material:sg] applies."),
    "Querschnitt löschen": "Delete [Querschnitt:sg]",
    "Rechenwerte wie in der Analyse": "Values as in the analysis",
    "Reihe": "Series",
    "Statik-Analyse": "Static analysis",
    "Tragwerk": "[Tragwerk:Sg]",
    "Um welche Achse sich das Profil im Rahmen biegt":
        "About which [Achse:sg] the [Profil:sg] bends in the [Rahmen:sg]",
    "Vom Material des Projekts – zu ändern in der App «Materialien»":
        "From the [Material:sg] of the [Projekt:sg] – edit in the “[Material:Pl]” app",
    "Vorzeichen": "Sign convention",
    "Woher {kennwerte} kommen": "Where {kennwerte} come from",
    "an {knoten}": "at {knoten}",
    "auf {stab}": "on {stab}",
    "bei {stelle} %": "at {stelle} %",
    "eigenes": "custom",
    "gemäss Querschnitt": "from [Querschnitt:sg]",
    "kein Diagramm": "no [Diagramm:sg]",
    "kein Material": "no [Material:sg]",
    "kein Querschnitt": "no [Querschnitt:sg]",
    "kein Stab": "no [Stab:sg]",
    "trägt": "used by",
    "trägt keinen Stab": "used by no [Stab:sg]",
    "trägt {staebe}": "used by {staebe}",
    "{achse} fest": "{achse} fixed",
    "{achse} gebettet": "{achse} on [Bettung:sg]",
    "{kennwerte} aus": "{kennwerte} from",
    "{kennwert} von Hand": "{kennwert} by hand",
    "{n} {n:Diagramm|Diagramme}": "{n} {n:[Diagramm:sg]|[Diagramm:pl]}",
    "{n} {n:Material|Materialien}": "{n} {n:[Material:sg]|[Material:pl]}",
    "{n} {n:Querschnitt|Querschnitte}": "{n} {n:[Querschnitt:sg]|[Querschnitt:pl]}",
    "{profil} · um {achse}": "{profil} · about {achse}",
    "«{name}» trägt noch {staebe}.": "“{name}” is still used by {staebe}.",
    "– nicht gewählt –": "– not selected –",
    "← alle Querschnitte": "← all [Querschnitt:pl]",
    "{wo}: –": "{wo}: –",
    "bei {stelle}": "at {stelle}",
    "noch ohne Wert": "no value yet",
}
