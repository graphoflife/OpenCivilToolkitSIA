# Die Sätze aus web/js/sw*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Lastmodell {name}": "[Last:Sg] model {name}",
    "Schneelasten auf {name}": "[Schneelast:Pl] on {name}",
    "Schnee|last": "[Schnee:Sg]",
    "Grundriss, Wind {richtung}": "[Grundriss:Sg], [Wind:sg] {richtung}",
    "Schnitt, hintere Hälfte · h = {h} {einheit}": "[Schnitt:Sg], rear half · h = {h} {einheit}",
    "Winddrücke auf {name}": "[Wind:Sg] pressures on {name}",
    "Wind|last": "[Wind:Sg]",
    "Woher der Wind kommt": "Where the [Wind:sg] comes from",
    "innen": "inside",
    "Achse": "[Achse:Sg]",
    "Auf welche Fläche des Gebäudes der Wind drückt":
        "Which area of the [Gebäude:sg] the [Wind:sg] pushes on",
    "Dachseite": "[Dach:Sg] side",
    "Das Gebäude aus der App «Schnee und Wind», von dem die Last kommt":
        "The [Gebäude:sg] from the “[Schnee:Sg] and [Wind:sg]” app that the [Last:sg] comes from",
    (
        "Ein Druck zeigt ins Gebäude, wenn das System steht wie das Bild der App: links Wand links"
        " – steht es andersherum, hier umkehren"):
        (
            "Pressure points into the [Gebäude:sg] if the system stands as in the picture of the "
            "app: left [Wand:sg] on the left – if it stands the other way round, reverse it here"),
    "Ein Gebäude legt man in der App «Schnee und Wind» an.":
        "[Gebäude:A] is created in the “[Schnee:Sg] and [Wind:sg]” app.",
    "Einflussbreite": "[Einflussbreite:Sg]",
    "In welcher Achse des Stabs der Wind wirkt":
        "Along which [Achse:sg] of the [Stab:sg] the [Wind:sg] acts",
    "Innen kann der Wind drücken oder ziehen; darum gibt es je Fläche zwei Werte":
        "Inside, the [Wind:sg] can push or pull; that is why there are two values per area",
    "Lastbild": "[Last:Sg] pattern",
    "Links und rechts wie im Bild der App": "Left and right as in the picture of the app",
    "Verschiedene Quellen – ihre Werte einzeln bearbeiten.":
        "Different sources – edit their values one by one.",
    "Wie der Schnee auf dem Dach liegt": "How the [Schnee:sg] lies on the [Dach:sg]",
    "Windrichtung": "[Wind:Sg] direction",
    "Woher der Wind kommt, wie im Bild der App":
        "Where the [Wind:sg] comes from, as in the picture of the app",
    "umgekehrt": "reversed",
    "{q} kN/m² · {breite} m = {wert} kN/m": "{q} kN/m² · {breite} m = {wert} kN/m",
    "Wie breit der Streifen ist, der seine Last auf den Stab abgibt – bei Bindern ihr Abstand":
        (
            "How wide the strip is that passes its [Last:sg] to the [Stab:sg] – for the bays of a "
            "hall, the width of one bay"),
    "Den Wert selbst eingeben, aus der App «Schnee und Wind» oder aus der Nutzung nehmen":
        (
            "Enter the value yourself, or take it from the app “[Schnee:Sg] and [Wind:sg]” or from"
            " the use"),
    "Lager und Fabriken: den Wert von Hand eingeben, die Norm gibt keinen vor.":
        "Storage and factories: enter the value by hand, the [Norm:sg] gives none.",
    "Nutzung": "Use",
}
