# Die Sätze aus web/js/ds*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Auf welcher Seite der Platte die Stufe liegt":
        "De quel côté de [Platte:le] se trouve le ressaut",
    (
        "Ausgezogen, was von den Schnitten zählt; gestrichelt, was nicht zählt. Die Schnitte "
        "kommen aus der letzten Rechnung."):
        (
            "En trait plein, ce qui compte des [Schnitt:pl] ; en tirets, ce qui ne compte pas. "
            "[Schnitt:Les] proviennent du dernier [Berechnung:sg]."),
    (
        "Aussparung: die Ecken der Reihe nach – Enter oder ein Klick auf die erste schliesst; G "
        "für ein Rechteck aus zwei Ecken"):
        (
            "[Aussparung:Sg] : [Ecke:les] l’un après l’autre – Enter ou un clic sur le premier "
            "ferme ; G pour un rectangle à partir de deux [Ecke:pl]"),
    "Die Dicke der Platte im Bereich": "L’épaisseur de [Platte:le] dans la zone",
    "Durchstanzbewehrung in der Ansicht": "[Durchstanzbewehrung:Sg] en élévation",
    "Eine Ecke verschiebt man, indem man auf sie klickt; den ganzen Bereich mit V. Entf löscht.":
        "On déplace [Ecke:un] en cliquant dessus ; la zone entière avec V. Suppr efface.",
    (
        "Eine Ecke verschiebt man, indem man auf sie klickt; die ganze Aussparung mit V. Entf "
        "löscht."):
        "On déplace [Ecke:un] en cliquant dessus ; [Aussparung:le] entier avec V. Suppr efface.",
    "Grundriss": "[Grundriss:Sg]",
    "Hilfspunkt": "Point auxiliaire",
    "Hilfspunkt: ein Knoten ohne Aussparung, zum Fangen":
        "Point auxiliaire : [Knoten:un] sans [Aussparung:sg], pour l’accrochage",
    "Plattenbereich": "Zone de [Platte:sg]",
    (
        "Plattenbereich mit eigener Dicke: die Ecken der Reihe nach – G für ein Rechteck aus zwei "
        "Ecken"):
        (
            "Zone de [Platte:sg] avec sa propre épaisseur : [Ecke:les] l’un après l’autre – G pour"
            " un rectangle à partir de deux [Ecke:pl]"),
    "Plattenbereich, h = {h} mm": "Zone de [Platte:sg], h = {h} mm",
    "Stufe|platte": "Ressaut",
    "Verschieben mit V, kopieren mit C, löschen mit Entf.":
        "Déplacer avec V, copier avec C, effacer avec Suppr.",
}
