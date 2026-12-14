# Die Sätze aus web/js/ds*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Auf welcher Seite der Platte die Stufe liegt":
        "On which side of the [Platte:sg] the step lies",
    (
        "Ausgezogen, was von den Schnitten zählt; gestrichelt, was nicht zählt. Die Schnitte "
        "kommen aus der letzten Rechnung."):
        (
            "Solid: what counts of the [Schnitt:pl]; dashed: what does not count. The [Schnitt:pl]"
            " come from the last [Berechnung:sg]."),
    (
        "Aussparung: die Ecken der Reihe nach – Enter oder ein Klick auf die erste schliesst; G "
        "für ein Rechteck aus zwei Ecken"):
        (
            "[Aussparung:Sg]: the [Ecke:pl] one after another – Enter or a click on the first one "
            "closes; G for a rectangle from two [Ecke:pl]"),
    "Die Dicke der Platte im Bereich": "The thickness of the [Platte:sg] in the region",
    "Durchstanzbewehrung in der Ansicht": "[Durchstanzbewehrung:Sg] in elevation",
    "Eine Ecke verschiebt man, indem man auf sie klickt; den ganzen Bereich mit V. Entf löscht.":
        "To move a [Ecke:sg], click on it; the whole region with V. Del deletes.",
    (
        "Eine Ecke verschiebt man, indem man auf sie klickt; die ganze Aussparung mit V. Entf "
        "löscht."):
        "To move a [Ecke:sg], click on it; the whole [Aussparung:sg] with V. Del deletes.",
    "Grundriss": "[Grundriss:Sg]",
    "Hilfspunkt": "Auxiliary point",
    "Hilfspunkt: ein Knoten ohne Aussparung, zum Fangen":
        "Auxiliary point: a [Knoten:sg] without [Aussparung:sg], for snapping",
    "Plattenbereich": "[Platte:Sg] region",
    (
        "Plattenbereich mit eigener Dicke: die Ecken der Reihe nach – G für ein Rechteck aus zwei "
        "Ecken"):
        (
            "[Platte:Sg] region with its own thickness: the [Ecke:pl] one after another – G for a "
            "rectangle from two [Ecke:pl]"),
    "Plattenbereich, h = {h} mm": "[Platte:Sg] region, h = {h} mm",
    "Stufe|platte": "Step",
    "Verschieben mit V, kopieren mit C, löschen mit Entf.":
        "Move with V, copy with C, delete with Del.",
}
