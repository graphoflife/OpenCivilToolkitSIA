# Die Sätze aus web/js/balkensystem*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "+ Querschnitt": "+ [Querschnitt:Sg]",
    "+ eigenes Material": "+ [Material:Sg] proprio",
    "Analyse": "Analisi",
    "Art": "Tipo",
    "Bearbeiten: woher {kennwerte} kommen, Masse":
        "Modifica: provenienza di {kennwerte}, dimensioni",
    "Das E der Stäbe «gemäss Querschnitt»": "L’E [Stab:dei] «secondo [Querschnitt:il]»",
    "Der Kern nennt die Materialien, sobald die {bauteil} rechnet.":
        "[Kern:Il] indica [Material:i] non appena [Berechnung:il] ({bauteil}) riesce.",
    "Die Form des Querschnitts": "La forma [Querschnitt:del]",
    "E-Modul": "Modulo E",
    "Ein {art} aus dem Projekt": "{art} [Projekt:del]",
    "Ein {art} des Projekts": "{art} tratto [Projekt:dal]",
    "Gelenk Anfang": "[Gelenk:Sg] all’inizio",
    "Gelenk Anfang, Ende": "[Gelenk:Pl] all’inizio, alla fine",
    "Gelenk Ende": "[Gelenk:Sg] alla fine",
    "Im Projekt gibt es {keinen} – anlegen in der App «Materialien»":
        "Non c’è {keinen} [Projekt:nel] – da creare nell’app «[Material:Pl]»",
    "Im Projekt gibt es {keinen} – anlegen in der App «Materialien».":
        "Non c’è {keinen} [Projekt:nel] – da creare nell’app «[Material:Pl]».",
    "Je Stab Dichte mal g = 10 m/s² mal Fläche – beim Beton die Dichte des Stahlbetons":
        (
            "Per [Stab:sg]: densità per g = 10 m/s² per area – per [Beton:il], la densità "
            "[Stahlbeton:del]"),
    "Material löschen": "Elimina [Material:il]",
    "Moment, bei dem E_eq gilt – {vorzeichen}": "[Moment:Sg] per cui vale E_eq – {vorzeichen}",
    "Name": "Nome",
    "Name des Materials – so steht es im Bericht":
        "Nome [Material:del] – così compare [Bericht:nel]",
    "Name des Querschnitts": "Nome [Querschnitt:del]",
    "Noch kein Material – ein Stab braucht eines.":
        "Ancora [Material:nessun] – [Stab:un] ne ha bisogno.",
    "Noch kein Querschnitt.": "Ancora [Querschnitt:nessun].",
    "Noch keine {bauteil} gewählt.": "Non ancora scelto: {bauteil}.",
    "Normalkraft, bei der E_eq gilt – Zug positiv":
        "[Normalkraft:Sg] per cui vale E_eq – trazione positiva",
    (
        "Ob E₀ oder E_eq, wählt man hier, sobald ein Stab das Material «gemäss Querschnitt» nimmt "
        "– sonst gilt das E seines Materials."):
        (
            "La scelta tra E₀ ed E_eq si fa qui non appena [Stab:un] usa [Material:il] «secondo "
            "[Querschnitt:il]» – altrimenti vale l’E del suo [Material:sg]."),
    "Querschnitt löschen": "Elimina [Querschnitt:il]",
    "Rechenwerte wie in der Analyse": "Valori come nell’analisi",
    "Reihe": "Serie",
    "Statik-Analyse": "Analisi statica",
    "Tragwerk": "[Tragwerk:Sg]",
    "Um welche Achse sich das Profil im Rahmen biegt":
        "Attorno a quale [Achse:sg] [Profil:il] si flette [Rahmen:nel]",
    "Vom Material des Projekts – zu ändern in der App «Materialien»":
        "[Material:Dal] [Projekt:del] – da modificare nell’app «[Material:Pl]»",
    "Vorzeichen": "Convenzione dei segni",
    "Woher {kennwerte} kommen": "Provenienza di {kennwerte}",
    "an {knoten}": "in {knoten}",
    "auf {stab}": "su {stab}",
    "bei {stelle} %": "a {stelle} %",
    "eigenes": "proprio",
    "gemäss Querschnitt": "secondo [Querschnitt:il]",
    "kein Diagramm": "[Diagramm:nessun]",
    "kein Material": "[Material:nessun]",
    "kein Querschnitt": "[Querschnitt:nessun]",
    "kein Stab": "[Stab:nessun]",
    "trägt": "usato da",
    "trägt keinen Stab": "usato da [Stab:nessun]",
    "trägt {staebe}": "usato da {staebe}",
    "{achse} fest": "{achse} fisso",
    "{achse} gebettet": "{achse} su [Bettung:sg]",
    "{kennwerte} aus": "{kennwerte} da",
    "{kennwert} von Hand": "{kennwert} a mano",
    "{n} {n:Diagramm|Diagramme}": "{n} {n:[Diagramm:sg]|[Diagramm:pl]}",
    "{n} {n:Material|Materialien}": "{n} {n:[Material:sg]|[Material:pl]}",
    "{n} {n:Querschnitt|Querschnitte}": "{n} {n:[Querschnitt:sg]|[Querschnitt:pl]}",
    "{profil} · um {achse}": "{profil} · attorno a {achse}",
    "«{name}» trägt noch {staebe}.": "«{name}» è ancora usato da {staebe}.",
    "– nicht gewählt –": "– non scelto –",
    "← alle Querschnitte": "← tutte [Querschnitt:i]",
    "{wo}: –": "{wo}: –",
    "bei {stelle}": "a {stelle}",
    "noch ohne Wert": "ancora senza valore",
}
