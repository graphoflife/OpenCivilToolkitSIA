# Die Sätze aus opencivil/bericht/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Angaben zur Platte": "[Platte:Sg] data",
    "Bewehrung von oben nach unten": "[Bewehrung:Sg] from top to bottom",
    "Bezeichnung": "Designation",
    "Höhe ab UK [mm]": "Height above the underside [mm]",
    "Kein Nachweis geführt.": "No [Nachweis:sg] carried out.",
    "Kein Nachweis: {grund}.": "No [Nachweis:sg]: {grund}.",
    "Kennzahl": "Key figure",
    "Lastfall «{name}»: kein Schubfluss. {grund}":
        "[Lastfall:Sg] “{name}”: no [Schubfluss:sg]. {grund}",
    "Nachweise": "[Nachweis:Pl]",
    "{nachweis}: nicht erfüllt.": "{nachweis}: not satisfied.",
    "{nachweis}: nicht erfüllt. {begruendung}": "{nachweis}: not satisfied. {begruendung}",
    "{name}: nicht erfüllt (α_eff = {grad}), ausgeschaltet.":
        "{name}: not satisfied (α_eff = {grad}), switched off.",
    "{name}: nicht erfüllt, ausgeschaltet.": "{name}: not satisfied, switched off.",
    "Beton {name}": "[Beton:Sg] {name}",
    "Betonstahl {namen}": "[Betonstahl:Sg] {namen}",
    "Herkunft": "Origin",
    "Nicht berechenbare Ziele:": "Targets that cannot be calculated:",
    "Querkraftbewehrung": "[Querkraftbewehrung:Sg]",
    "Symbol": "Symbol",
    "Variante «{bid}»: {grund}": "Variant “{bid}”: {grund}",
    "Verwendete Formeln": "Formulas used",
    "{n} {n:Berechnung|Berechnungen} ausgeführt, {m} {m:Wert|Werte} bestimmt.":
        "{n} {n:calculation|calculations} carried out, {m} {m:value|values} determined.",
    "{satz} – benötigt für {pfad}": "{satz} – needed for {pfad}",
    "Hinweise:": "[Hinweis:Pl]:",
    "Damit weitergerechnet werden kann, werden gebraucht:":
        "To continue the [Berechnung:sg], these are needed:",
    "PDF erzeugt mit {maschine}: {pfad}": "PDF created with {maschine}: {pfad}",
    "LaTeX geschrieben: {pfad} ({meldung})": "LaTeX written: {pfad} ({meldung})",
    (
        "keine TeX-Maschine gefunden (gesucht wurde nach {maschinen}); das .tex lässt sich "
        "unverändert in Overleaf einfügen"):
        (
            "no TeX engine found (looked for {maschinen}); the .tex can be pasted into Overleaf as"
            " it is"),
    "{name} nicht ausführbar: {fehler}": "{name} cannot be run: {fehler}",
    "{name} lieferte kein PDF: {zeile}": "{name} produced no PDF: {zeile}",
    "{name} lieferte kein PDF: keine Ausgabe": "{name} produced no PDF: no output",
    "PDF war nicht verlangt.": "No PDF was requested.",
    "{n} {n:Eingabe fehlt|Eingaben fehlen}": "{n} {n:[Eingabe:sg]|[Eingabe:pl]} missing",
    "{n} {n:Eintrag ist falsch|Einträge sind falsch}":
        "{n} {n:[Eintrag:sg] is|[Eintrag:pl] are} wrong",
    "{n} {n:Eintrag ist unvollständig|Einträge sind unvollständig}":
        "{n} {n:[Eintrag:sg] is|[Eintrag:pl] are} incomplete",
}
