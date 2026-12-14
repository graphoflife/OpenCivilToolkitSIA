# Die Sätze aus web/js/python*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Alle Variablen löschen": "Delete all variables",
    "Ausführen": "Run",
    "Befehl für die Konsole": "Command for the console",
    "Befehl, Enter führt aus": "Command, Enter runs it",
    "Das ganze Skript ausführen (Strg+Enter)": "Run the whole script (Ctrl+Enter)",
    "Die Ausgaben löschen – die Variablen bleiben": "Clear the output – the variables stay",
    "Hält an, was läuft – die Sitzung beginnt neu, die Variablen sind weg":
        "Stops what is running – the session starts afresh, the variables are gone",
    "Leeren": "Clear",
    "Läuft …": "Running …",
    "Name des Skripts": "Name of the script",
    "Neu starten": "Restart",
    "Noch nichts ausgeführt. Strg+Enter im Code führt das Skript aus.":
        "Nothing run yet. Ctrl+Enter in the code runs the script.",
    "Python im Browser": "Python in the browser",
    "Python-Code": "Python code",
    "gilt für alle Skripte": "applies to all scripts",
    (
        "numpy, pandas, die Standardbibliothek und opencivil lassen sich einbinden; Diagramme mit "
        "«import zeichnen as plt» – plot, scatter, bar, xlabel, legend … wie bei matplotlib."):
        (
            "numpy, pandas, Python’s built-in library and opencivil can be imported; [Diagramm:pl]"
            " with “import zeichnen as plt” – plot, scatter, bar, xlabel, legend … as in "
            "matplotlib."),
}
