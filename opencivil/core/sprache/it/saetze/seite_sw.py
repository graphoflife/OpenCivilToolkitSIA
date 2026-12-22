# Die Sätze aus web/js/sw*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Lastmodell {name}": "Schema di [Last:sg] {name}",
    "Schneelasten auf {name}": "[Schneelast:Pl] su {name}",
    "Schnee|last": "[Schnee:Sg]",
    "Grundriss, Wind {richtung}": "[Grundriss:Sg], [Wind:sg] {richtung}",
    "Schnitt, hintere Hälfte · h = {h} {einheit}":
        "[Schnitt:Sg], metà posteriore · h = {h} {einheit}",
    "Winddrücke auf {name}": "Pressioni [Wind:del] su {name}",
    "Wind|last": "[Wind:Sg]",
    "Woher der Wind kommt": "Da dove viene [Wind:il]",
    "innen": "interno",
    "Achse": "[Achse:Sg]",
    "Auf welche Fläche des Gebäudes der Wind drückt":
        "Su quale superficie [Gebäude:del] preme [Wind:il]",
    "Dachseite": "Lato [Dach:del]",
    "Das Gebäude aus der App «Schnee und Wind», von dem die Last kommt":
        "[Gebäude:Il] dell’app «[Schnee:Sg] e [Wind:sg]» da cui viene [Last:il]",
    (
        "Ein Druck zeigt ins Gebäude, wenn das System steht wie das Bild der App: links Wand links"
        " – steht es andersherum, hier umkehren"):
        (
            "La pressione è diretta verso l’interno [Gebäude:del] se il sistema è posto come "
            "nell’immagine dell’app: [Wand:sg] sinistra a sinistra – se è posto al contrario, "
            "invertire qui"),
    "Ein Gebäude legt man in der App «Schnee und Wind» an.":
        "Si crea [Gebäude:un] nell’app «[Schnee:Sg] e [Wind:sg]».",
    "Einflussbreite": "[Einflussbreite:Sg]",
    "In welcher Achse des Stabs der Wind wirkt":
        "Lungo quale [Achse:sg] [Stab:del] agisce [Wind:il]",
    "Innen kann der Wind drücken oder ziehen; darum gibt es je Fläche zwei Werte":
        (
            "All’interno [Wind:il] può premere o aspirare; per questo ci sono due valori per "
            "superficie"),
    "Lastbild": "Disposizione [Last:del]",
    "Links und rechts wie im Bild der App": "Sinistra e destra come nell’immagine dell’app",
    "Verschiedene Quellen – ihre Werte einzeln bearbeiten.":
        "Origini diverse – modificare i loro valori uno per uno.",
    "Wie der Schnee auf dem Dach liegt": "Come è distribuita [Schnee:il] sul [Dach:sg]",
    "Windrichtung": "Direzione [Wind:del]",
    "Woher der Wind kommt, wie im Bild der App":
        "Da dove viene [Wind:il], come nell’immagine dell’app",
    "umgekehrt": "invertito",
    "{q} kN/m² · {breite} m = {wert} kN/m": "{q} kN/m² · {breite} m = {wert} kN/m",
    "Wie breit der Streifen ist, der seine Last auf den Stab abgibt – bei Bindern ihr Abstand":
        (
            "Larghezza della fascia che trasmette [Last:il] all’[Stab:sg] – per le capriate, la "
            "distanza tra loro"),
    "Den Wert selbst eingeben, aus der App «Schnee und Wind» oder aus der Nutzung nehmen":
        (
            "Inserire il valore da sé, oppure prenderlo dall’app «[Schnee:Sg] e [Wind:sg]» o "
            "dall’uso"),
    "Lager und Fabriken: den Wert von Hand eingeben, die Norm gibt keinen vor.":
        "Depositi e fabbriche: inserire il valore a mano, [Norm:il] non ne prescrive.",
    "Nutzung": "Uso",
}
