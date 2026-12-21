# Die Sätze aus opencivil/bericht/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Angaben zur Platte": "Dati [Platte:del]",
    "Bewehrung von oben nach unten": "[Bewehrung:Sg] dall’alto verso il basso",
    "Bezeichnung": "Designazione",
    "Höhe ab UK [mm]": "Altezza dal lembo inferiore [mm]",
    "Kein Nachweis geführt.": "[Nachweis:Nessun] eseguita.",
    "Kein Nachweis: {grund}.": "[Nachweis:Nessun]: {grund}.",
    "Kennzahl": "Indicatore",
    "Lastfall «{name}»: kein Schubfluss. {grund}":
        "[Lastfall:Sg] «{name}»: nessun [Schubfluss:sg]. {grund}",
    "Nachweise": "[Nachweis:Pl]",
    "{nachweis}: nicht erfüllt.": "{nachweis}: non soddisfatta.",
    "{nachweis}: nicht erfüllt. {begruendung}": "{nachweis}: non soddisfatta. {begruendung}",
    "{name}: nicht erfüllt (α_eff = {grad}), ausgeschaltet.":
        "{name}: non soddisfatta (α_eff = {grad}), disattivata.",
    "{name}: nicht erfüllt, ausgeschaltet.": "{name}: non soddisfatta, disattivata.",
    "Beton {name}": "[Beton:Sg] {name}",
    "Betonstahl {namen}": "[Betonstahl:Sg] {namen}",
    "Herkunft": "Origine",
    "Hinweise:": "Osservazioni:",
    "Nicht berechenbare Ziele:": "Obiettivi non calcolabili:",
    "Querkraftbewehrung": "[Querkraftbewehrung:Sg]",
    "Symbol": "Simbolo",
    "Variante «{bid}»: {grund}": "Variante «{bid}»: {grund}",
    "Verwendete Formeln": "Formule utilizzate",
    "{n} {n:Berechnung|Berechnungen} ausgeführt, {m} {m:Wert|Werte} bestimmt.":
        (
            "{n} {n:calcolo eseguito|calcoli eseguiti}, {m} {m:valore determinato|valori "
            "determinati}."),
    "{satz} – benötigt für {pfad}": "{satz} – necessario per {pfad}",
    "Damit weitergerechnet werden kann, werden gebraucht:":
        "Per proseguire [Berechnung:il] servono:",
    "PDF erzeugt mit {maschine}: {pfad}": "PDF creato con {maschine}: {pfad}",
    "LaTeX geschrieben: {pfad} ({meldung})": "LaTeX scritto: {pfad} ({meldung})",
    (
        "keine TeX-Maschine gefunden (gesucht wurde nach {maschinen}); das .tex lässt sich "
        "unverändert in Overleaf einfügen"):
        (
            "nessun motore TeX trovato (cercati: {maschinen}); il .tex si può incollare così com’è"
            " in Overleaf"),
    "{name} nicht ausführbar: {fehler}": "{name} non eseguibile: {fehler}",
    "{name} lieferte kein PDF: {zeile}": "{name} non ha prodotto alcun PDF: {zeile}",
    "{name} lieferte kein PDF: keine Ausgabe": "{name} non ha prodotto alcun PDF: nessun output",
    "PDF war nicht verlangt.": "Nessun PDF era richiesto.",
    "{n} {n:Eingabe fehlt|Eingaben fehlen}": "{n} {n:[Eingabe:sg] manca|[Eingabe:pl] mancano}",
    "{n} {n:Eintrag ist falsch|Einträge sind falsch}":
        "{n} {n:[Eintrag:sg] è errata|[Eintrag:pl] sono errate}",
    "{n} {n:Eintrag ist unvollständig|Einträge sind unvollständig}":
        "{n} {n:[Eintrag:sg] è incompleta|[Eintrag:pl] sono incomplete}",
}
