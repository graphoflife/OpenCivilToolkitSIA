# Die Sätze aus web/js/ds*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Auf welcher Seite der Platte die Stufe liegt":
        "Su quale lato [Platte:del] si trova il gradino",
    (
        "Ausgezogen, was von den Schnitten zählt; gestrichelt, was nicht zählt. Die Schnitte "
        "kommen aus der letzten Rechnung."):
        (
            "A tratto continuo ciò che conta [Schnitt:dei]; tratteggiato ciò che non conta. "
            "[Schnitt:I] provengono dall’ultimo [Berechnung:sg]."),
    (
        "Aussparung: die Ecken der Reihe nach – Enter oder ein Klick auf die erste schliesst; G "
        "für ein Rechteck aus zwei Ecken"):
        (
            "[Aussparung:Sg]: [Ecke:i] uno dopo l’altro – Invio o un clic sul primo chiude; G per "
            "un rettangolo da due [Ecke:pl]"),
    "Die Dicke der Platte im Bereich": "Lo spessore [Platte:del] nella zona",
    "Durchstanzbewehrung in der Ansicht": "[Durchstanzbewehrung:Sg] in prospetto",
    "Eine Ecke verschiebt man, indem man auf sie klickt; den ganzen Bereich mit V. Entf löscht.":
        "Si sposta [Ecke:un] cliccandoci sopra; l’intera zona con V. Canc elimina.",
    (
        "Eine Ecke verschiebt man, indem man auf sie klickt; die ganze Aussparung mit V. Entf "
        "löscht."):
        "Si sposta [Ecke:un] cliccandoci sopra; l’intero [Aussparung:sg] con V. Canc elimina.",
    "Grundriss": "[Grundriss:Sg]",
    "Hilfspunkt": "Punto ausiliario",
    "Hilfspunkt: ein Knoten ohne Aussparung, zum Fangen":
        "Punto ausiliario: [Knoten:un] senza [Aussparung:sg], per l’aggancio",
    "Plattenbereich": "Zona [Platte:del]",
    (
        "Plattenbereich mit eigener Dicke: die Ecken der Reihe nach – G für ein Rechteck aus zwei "
        "Ecken"):
        (
            "Zona [Platte:del] con spessore proprio: [Ecke:i] uno dopo l’altro – G per un "
            "rettangolo da due [Ecke:pl]"),
    "Plattenbereich, h = {h} mm": "Zona [Platte:del], h = {h} mm",
    "Stufe|platte": "Gradino",
    "Verschieben mit V, kopieren mit C, löschen mit Entf.":
        "Spostare con V, copiare con C, eliminare con Canc.",
}
