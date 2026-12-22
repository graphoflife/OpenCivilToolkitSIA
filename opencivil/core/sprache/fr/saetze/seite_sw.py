# Die Sätze aus web/js/sw*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Lastmodell {name}": "Schéma [Last:de] {name}",
    "Schneelasten auf {name}": "[Schneelast:Pl] sur {name}",
    "Schnee|last": "[Schnee:Sg]",
    "Grundriss, Wind {richtung}": "[Grundriss:Sg], [Wind:sg] {richtung}",
    "Schnitt, hintere Hälfte · h = {h} {einheit}":
        "[Schnitt:Sg], moitié arrière · h = {h} {einheit}",
    "Winddrücke auf {name}": "Pressions [Wind:du] sur {name}",
    "Wind|last": "[Wind:Sg]",
    "Woher der Wind kommt": "D’où vient [Wind:le]",
    "innen": "intérieur",
    "Achse": "[Achse:Sg]",
    "Auf welche Fläche des Gebäudes der Wind drückt":
        "Sur quelle surface [Gebäude:du] [Wind:le] appuie",
    "Dachseite": "Côté [Dach:du]",
    "Das Gebäude aus der App «Schnee und Wind», von dem die Last kommt":
        "[Gebäude:Le] de l’app « [Schnee:Sg] et [Wind:sg] » d’où vient [Last:le]",
    (
        "Ein Druck zeigt ins Gebäude, wenn das System steht wie das Bild der App: links Wand links"
        " – steht es andersherum, hier umkehren"):
        (
            "La pression est dirigée vers l’intérieur [Gebäude:du] si le système est placé comme "
            "sur l’image de l’app : [Wand:sg] gauche à gauche – s’il est placé dans l’autre sens, "
            "inverser ici"),
    "Ein Gebäude legt man in der App «Schnee und Wind» an.":
        "On crée [Gebäude:un] dans l’app « [Schnee:Sg] et [Wind:sg] ».",
    "Einflussbreite": "[Einflussbreite:Sg]",
    "In welcher Achse des Stabs der Wind wirkt": "Selon quel [Achse:sg] [Stab:du] [Wind:le] agit",
    "Innen kann der Wind drücken oder ziehen; darum gibt es je Fläche zwei Werte":
        (
            "À l’intérieur, [Wind:le] peut pousser ou aspirer ; c’est pourquoi il y a deux valeurs"
            " par surface"),
    "Lastbild": "Disposition [Last:de]",
    "Links und rechts wie im Bild der App": "Gauche et droite comme sur l’image de l’app",
    "Verschiedene Quellen – ihre Werte einzeln bearbeiten.":
        "Origines différentes – modifier leurs valeurs une par une.",
    "Wie der Schnee auf dem Dach liegt": "Comment [Schnee:le] est répartie sur [Dach:le]",
    "Windrichtung": "Direction [Wind:du]",
    "Woher der Wind kommt, wie im Bild der App": "D’où vient [Wind:le], comme sur l’image de l’app",
    "umgekehrt": "inversé",
    "{q} kN/m² · {breite} m = {wert} kN/m": "{q} kN/m² · {breite} m = {wert} kN/m",
    "Wie breit der Streifen ist, der seine Last auf den Stab abgibt – bei Bindern ihr Abstand":
        (
            "Largeur de la bande qui transmet [Last:le] à [Stab:le] – pour des fermes, leur "
            "écartement"),
    "Den Wert selbst eingeben, aus der App «Schnee und Wind» oder aus der Nutzung nehmen":
        (
            "Saisir la valeur soi-même, ou la prendre dans l’app « [Schnee:Sg] et [Wind:sg] » ou "
            "de l’utilisation"),
    "Lager und Fabriken: den Wert von Hand eingeben, die Norm gibt keinen vor.":
        "Entrepôts et usines : saisir la valeur à la main, [Norm:le] n’en fixe aucune.",
    "Nutzung": "Utilisation",
}
