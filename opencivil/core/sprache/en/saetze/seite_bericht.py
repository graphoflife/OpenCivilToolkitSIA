# Die Sätze aus web/js/bericht*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Darunter steht das Ergebnis zur Eingabe davor.":
        "Below is the [Ergebnis:sg] for the previous [Eingabe:sg].",
    "Diagramme – {name}": "[Diagramm:Pl] – {name}",
    "Die Sandboxen stehen nicht unter «Gesamt», nur unter «Aktuelle Seite».":
        "The sandboxes are not under “All”, only under “Current page”.",
    "Es fehlen:": "Missing:",
    "Fehlende Eingaben": "Missing [Eingabe:pl]",
    "Formel": "Formula",
    "Herleitung dieses Werts zeigen": "Show the [Herleitung:sg] of this value",
    "In der Formelsammlung: {seite}": "In the [Formelsammlung:sg]: {seite}",
    "Kein Bauteil gewählt.": "No [Bauteil:sg] selected.",
    "Kein Bauteil vorhanden.": "No [Bauteil:sg] present.",
    "Kurzform": "Short form",
    "Links Bestandteil wählen oder oben «Gesamt».":
        "Choose a component on the left or “All” at the top.",
    "Links {arten} wählen oder oben «Gesamt».": "Choose {arten} on the left or “All” at the top.",
    "Nicht gerechnet:": "Not computed:",
    "Nichts ausgewählt.": "Nothing selected.",
    "Nichts gerechnet für diesen Bestandteil.": "Nothing computed for this component.",
    "Noch nichts gerechnet.": "Nothing computed yet.",
    "Noch nichts zu zeichnen.": "Nothing to draw yet.",
    "Oben rechts der blaue Knopf «Rechnen».": "Top right, the blue “Compute” button.",
    "Spezifischen Nachweis zeigen": "Show the specific [Nachweis:sg]",
    "Warnung:": "[Warnung:Sg]:",
    "Werkstoffe": "[Werkstoff:Pl]",
    "Werkstoffgesetze": "[Werkstoffgesetz:Pl]",
    "Zusammenfassung – {name}": "Summary – {name}",
    "benötigt für: {pfad}": "needed for: {pfad}",
    "ganze Herleitung": "full [Herleitung:sg]",
    "ohne Bild": "without image",
    "{n} Rechenschritte": "{n} computation steps",
    "{wort}:": "{wort}:",
    "{wort}: {wert}": "{wort}: {wert}",
    "Zu «{name}»": "Go to “{name}”",
}
