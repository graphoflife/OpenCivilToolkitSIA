# Die Sätze aus web/js/cad*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Absolut": "Absolute",
    "Abstand": "Distance",
    "Alles zeigen (F)": "Show all (F)",
    "Anderer Startpunkt (D)": "Other start point (D)",
    "Anfang und Ende tauschen": "Swap start and end",
    "Ansicht x-z: die Ebene bei einem y": "[Ansicht:Sg] x-z: the plane at a given y",
    "Ansicht x-z: von vorne, aus −y": "[Ansicht:Sg] x-z: from the front, from −y",
    "Ansicht y-z: die Ebene bei einem x": "[Ansicht:Sg] y-z: the plane at a given x",
    "Ansicht y-z: von der Seite, aus +x": "[Ansicht:Sg] y-z: from the side, from +x",
    "Ansicht – drehen: mit der rechten Maustaste ziehen, oder mit der linken und Alt":
        "[Ansicht:Sg] – rotate: drag with the right mouse button, or with the left and Alt",
    "Bezugspunkt auf den gefangenen Punkt (R)": "Reference point to the snapped point (R)",
    "Bindung lösen (Esc)": "Release constraint (Esc)",
    "D anderer Startpunkt": "D other start point",
    "Das ist keine Zahl.": "That is not a number.",
    "Die Lage der Arbeitsebene auf der Achse {achse}":
        "The position of the working plane on the [Achse:sg] {achse}",
    "Die Zeichnung ist nicht geprüft: {grund}": "The [Zeichnung:sg] has not been checked: {grund}",
    "Diese Linie steht senkrecht auf der Arbeitsebene – darin gibt es keine Senkrechte zu ihr.":
        (
            "This line is perpendicular to the working plane – there is no perpendicular to it "
            "within the plane."),
    "Ecke {n}": "[Ecke:Sg] {n}",
    "Ein Punkt neben der Kante kommt senkrecht auf sie":
        "A point beside the [Kante:sg] is projected perpendicularly onto it",
    "Einen Knoten in eine Kante einfügen": "Insert [Knoten:a] into [Kante:a]",
    "Elemente und einzelne Ecken – verschieben mit V.":
        "Elements and single [Ecke:pl] – move with V.",
    (
        "Enter oder ein Klick auf den letzten Punkt beendet den Linienzug · Esc oder Rücktaste "
        "nimmt den letzten Punkt zurück"):
        (
            "Enter or a click on the last point finishes the polyline · Esc or Backspace removes "
            "the last point"),
    "Entf": "Del",
    "Entlang {achse} ({taste})": "Along {achse} ({taste})",
    "Ersten Punkt der Mitte klicken.": "Click the first point of the midpoint.",
    "Esc oder Rücktaste nimmt den letzten Punkt zurück · G Rechteck aus zwei Ecken":
        "Esc or Backspace removes the last point · G rectangle from two [Ecke:pl]",
    (
        "Esc oder Rücktaste nimmt den letzten Punkt zurück · G wechselt zwischen Rechteck und Ecke"
        " um Ecke"):
        (
            "Esc or Backspace removes the last point · G switches between rectangle and [Ecke:sg] "
            "by [Ecke:sg]"),
    "Fang": "Snap",
    "Fang an Knoten, Linien und Raster (Alt hält ihn an)":
        "Snap to [Knoten:pl], lines and grid (Alt suspends it)",
    "Gegenüberliegende Ecke des Rechtecks": "Opposite [Ecke:sg] of the rectangle",
    "Grundriss: die Ebene x-y in einer Höhe z": "[Grundriss:Sg]: the plane x-y at a height z",
    "Grundriss: von oben": "[Grundriss:Sg]: from above",
    "Höhe der Zeichnung ziehen": "Drag the height of the [Zeichnung:sg]",
    "Im Zeichenfenster wählen": "Select in the [Zeichnung:sg] window",
    "In der Mitte teilen: zwei Linien mit denselben Eigenschaften":
        "Split at the middle: two lines with the same attributes",
    "Klick wählt, noch ein Klick das darunter · Rahmen ziehen wählt mehrere · Mausrad zoomt":
        (
            "Click selects, another click the one underneath · drag a box to select several · "
            "mouse wheel zooms"),
    (
        "Klick wählt, noch ein Klick das darunter · Rahmen ziehen wählt mehrere · Mausrad zoomt · "
        "rechte Maustaste dreht"):
        (
            "Click selects, another click the one underneath · drag a box to select several · "
            "mouse wheel zooms · right mouse button rotates"),
    "Knoten einfügen: Punkt auf der Kante": "Insert [Knoten:sg]: point on the [Kante:sg]",
    "Kopieren: Startpunkt": "Copy: start point",
    "Kopieren: Zielpunkt": "Copy: target point",
    "Linie anklicken, zu der parallel.": "Click the line to be parallel to.",
    "Linie anklicken, zu der senkrecht.": "Click the line to be perpendicular to.",
    "Länge und Winkel ab dem Bezugspunkt": "Length and angle from the reference point",
    "Löschen": "Delete",
    "Mitte zweier Punkte (M)": "Midpoint of two points (M)",
    "Neu": "New",
    "Noch nichts gezeichnet: {werkzeuge}.": "Nothing drawn yet: {werkzeuge}.",
    "Nur diese Ecke – was sonst an diesem Punkt liegt, bleibt.":
        "Only this [Ecke:sg] – anything else at this point stays.",
    "Nur diese Ecken – was sonst an ihren Punkten liegt, bleibt.":
        "Only these [Ecke:pl] – anything else at their points stays.",
    "Parallel zu einer Linie (P)": "Parallel to a line (P)",
    "Punkt setzen (Enter)": "Set point (Enter)",
    "Punkt {n}": "Point {n}",
    "Punkt {n} – oder Enter beendet": "Point {n} – or Enter finishes",
    "Punkt {n} – oder Enter schliesst": "Point {n} – or Enter closes",
    (
        "R Bezugspunkt · {achsen} Achse · E Ebene durch den Punkt · P/S parallel/senkrecht · M "
        "Mitte · Ziffern tippen · Esc zurück"):
        (
            "R reference point · {achsen} [Achse:sg] · E plane through the point · P/S "
            "parallel/perpendicular · M midpoint · type digits · Esc back"),
    (
        "R Bezugspunkt · {achsen} Achse · P/S parallel/senkrecht · M Mitte · Ziffern tippen · Esc "
        "zurück"):
        (
            "R reference point · {achsen} [Achse:sg] · P/S parallel/perpendicular · M midpoint · "
            "type digits · Esc back"),
    "Raster in {einheit}": "Grid in {einheit}",
    "Raster in {einheit}: daran fängt der Zeiger": "Grid in {einheit}: the pointer snaps to it",
    "Rechteck aus zwei Ecken (G)": "Rectangle from two [Ecke:pl] (G)",
    "Relativ zum Bezugspunkt": "Relative to the reference point",
    "Rückgängig (Strg+Z)": "Undo (Ctrl+Z)",
    "Schräg von oben": "Oblique from above",
    "Senkrecht zu einer Linie (S)": "Perpendicular to a line (S)",
    "Teilen": "Split",
    "Umkehren": "Reverse",
    "V verschieben · C kopieren · Entf löschen · Shift+Klick nimmt dazu · Esc wählt ab":
        "V move · C copy · Del delete · Shift+click adds · Esc deselects",
    "Verschieben": "Move",
    "Verschieben: Startpunkt": "Move: start point",
    "Verschieben: Zielpunkt": "Move: target point",
    "Verschiedenes zugleich – verschieben mit V, löschen mit Entf.":
        "Mixed selection – move with V, delete with Del.",
    "Vollbild": "Full screen",
    "Vollbild verlassen (Esc)": "Exit full screen (Esc)",
    "Wiederholen (Strg+Y)": "Redo (Ctrl+Y)",
    "Wo ein Klick ins Leere hinzeigt – E legt sie durch den gefangenen Punkt":
        "Where a click into empty space points – E puts it through the snapped point",
    "Wählt, was die Meldung nennt": "Selects what the message names",
    "Zeichnung": "[Zeichnung:Sg]",
    "Zeiger": "Pointer",
    "Zum Zoomen ins Fenster klicken – oder Strg + Mausrad.":
        "Click into the window to zoom – or Ctrl + mouse wheel.",
    "Zweiten Punkt der Mitte klicken.": "Click the second point of the midpoint.",
    "abs": "abs",
    "bei {achse}": "at {achse}",
    "entlang {achse}": "along {achse}",
    "ja": "yes",
    "nein": "no",
    "{n} Ecken": "{n} [Ecke:pl]",
    "{n} gewählt": "{n} selected",
    "{n} {teile}": "{n} {teile}",
    "{was}: Anfangspunkt": "{was}: start point",
    "{was}: Endpunkt": "{was}: end point",
    "{was}: Punkt setzen": "{was}: set point",
    "{was}: auf eine Linie oder einen Knoten klicken": "{was}: click on a line or [Knoten:a]",
    "{was}: erste Ecke des Rechtecks": "{was}: first [Ecke:sg] of the rectangle",
    "{was}: erster Punkt": "{was}: first point",
}
