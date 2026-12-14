# Die Sätze aus web/js/cad*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Absolut": "Absolu",
    "Abstand": "Distance",
    "Alles zeigen (F)": "Tout afficher (F)",
    "Anderer Startpunkt (D)": "Autre point de départ (D)",
    "Anfang und Ende tauschen": "Échanger début et fin",
    "Ansicht x-z: die Ebene bei einem y": "[Ansicht:Sg] x-z : le plan à un y donné",
    "Ansicht x-z: von vorne, aus −y": "[Ansicht:Sg] x-z : de face, depuis −y",
    "Ansicht y-z: die Ebene bei einem x": "[Ansicht:Sg] y-z : le plan à un x donné",
    "Ansicht y-z: von der Seite, aus +x": "[Ansicht:Sg] y-z : de côté, depuis +x",
    "Ansicht – drehen: mit der rechten Maustaste ziehen, oder mit der linken und Alt":
        (
            "[Ansicht:Sg] – tourner : glisser avec le bouton droit de la souris, ou avec le gauche"
            " et Alt"),
    "Bezugspunkt auf den gefangenen Punkt (R)": "Point de référence sur le point accroché (R)",
    "Bindung lösen (Esc)": "Libérer le guidage (Esc)",
    "D anderer Startpunkt": "D autre point de départ",
    "Das ist keine Zahl.": "Ce n’est pas un nombre.",
    "Die Lage der Arbeitsebene auf der Achse {achse}":
        "La position du plan de travail sur [Achse:le] {achse}",
    "Die Zeichnung ist nicht geprüft: {grund}": "[Zeichnung:Le] n’est pas vérifié : {grund}",
    "Diese Linie steht senkrecht auf der Arbeitsebene – darin gibt es keine Senkrechte zu ihr.":
        (
            "Cette ligne est perpendiculaire au plan de travail – il n’y existe aucune "
            "perpendiculaire à elle."),
    "Ecke {n}": "[Ecke:Sg] {n}",
    "Ein Punkt neben der Kante kommt senkrecht auf sie":
        "Un point à côté de [Kante:le] y est projeté perpendiculairement",
    "Einen Knoten in eine Kante einfügen": "Insérer [Knoten:un] dans [Kante:un]",
    "Elemente und einzelne Ecken – verschieben mit V.":
        "Éléments et [Ecke:pl] isolés – déplacer avec V.",
    (
        "Enter oder ein Klick auf den letzten Punkt beendet den Linienzug · Esc oder Rücktaste "
        "nimmt den letzten Punkt zurück"):
        (
            "Enter ou un clic sur le dernier point termine la polyligne · Esc ou Retour arrière "
            "annule le dernier point"),
    "Entf": "Suppr",
    "Entlang {achse} ({taste})": "Selon {achse} ({taste})",
    "Ersten Punkt der Mitte klicken.": "Cliquer le premier point du milieu.",
    "Esc oder Rücktaste nimmt den letzten Punkt zurück · G Rechteck aus zwei Ecken":
        "Esc ou Retour arrière annule le dernier point · G rectangle par deux [Ecke:pl]",
    (
        "Esc oder Rücktaste nimmt den letzten Punkt zurück · G wechselt zwischen Rechteck und Ecke"
        " um Ecke"):
        (
            "Esc ou Retour arrière annule le dernier point · G bascule entre rectangle et "
            "[Ecke:sg] par [Ecke:sg]"),
    "Fang": "Accrochage",
    "Fang an Knoten, Linien und Raster (Alt hält ihn an)":
        "Accrochage [Knoten:aux], aux lignes et à la grille (Alt le suspend)",
    "Gegenüberliegende Ecke des Rechtecks": "[Ecke:Sg] opposé du rectangle",
    "Grundriss: die Ebene x-y in einer Höhe z": "[Grundriss:Sg] : le plan x-y à une hauteur z",
    "Grundriss: von oben": "[Grundriss:Sg] : d’en haut",
    "Höhe der Zeichnung ziehen": "Tirer pour régler la hauteur [Zeichnung:du]",
    "Im Zeichenfenster wählen": "Sélectionner dans la fenêtre [Zeichnung:du]",
    "In der Mitte teilen: zwei Linien mit denselben Eigenschaften":
        "Diviser au milieu : deux lignes avec les mêmes attributs",
    "Klick wählt, noch ein Klick das darunter · Rahmen ziehen wählt mehrere · Mausrad zoomt":
        (
            "Un clic sélectionne, un autre clic l’élément dessous · tracer un rectangle en "
            "sélectionne plusieurs · la molette zoome"),
    (
        "Klick wählt, noch ein Klick das darunter · Rahmen ziehen wählt mehrere · Mausrad zoomt · "
        "rechte Maustaste dreht"):
        (
            "Un clic sélectionne, un autre clic l’élément dessous · tracer un rectangle en "
            "sélectionne plusieurs · la molette zoome · le bouton droit fait tourner"),
    "Knoten einfügen: Punkt auf der Kante": "Insérer [Knoten:un] : point sur [Kante:le]",
    "Kopieren: Startpunkt": "Copier : point de départ",
    "Kopieren: Zielpunkt": "Copier : point d’arrivée",
    "Linie anklicken, zu der parallel.": "Cliquer la ligne à laquelle être parallèle.",
    "Linie anklicken, zu der senkrecht.": "Cliquer la ligne à laquelle être perpendiculaire.",
    "Länge und Winkel ab dem Bezugspunkt": "Longueur et inclinaison depuis le point de référence",
    "Löschen": "Supprimer",
    "Mitte zweier Punkte (M)": "Milieu de deux points (M)",
    "Neu": "Nouveau",
    "Noch nichts gezeichnet: {werkzeuge}.": "Rien de dessiné pour l’instant : {werkzeuge}.",
    "Nur diese Ecke – was sonst an diesem Punkt liegt, bleibt.":
        "Seulement cet [Ecke:sg] – le reste à ce point ne bouge pas.",
    "Nur diese Ecken – was sonst an ihren Punkten liegt, bleibt.":
        "Seulement ces [Ecke:pl] – le reste à leurs points ne bouge pas.",
    "Parallel zu einer Linie (P)": "Parallèle à une ligne (P)",
    "Punkt setzen (Enter)": "Placer le point (Enter)",
    "Punkt {n}": "Point {n}",
    "Punkt {n} – oder Enter beendet": "Point {n} – ou Enter pour terminer",
    "Punkt {n} – oder Enter schliesst": "Point {n} – ou Enter pour fermer",
    (
        "R Bezugspunkt · {achsen} Achse · E Ebene durch den Punkt · P/S parallel/senkrecht · M "
        "Mitte · Ziffern tippen · Esc zurück"):
        (
            "R point de référence · {achsen} [Achse:sg] · E plan par le point · P/S "
            "parallèle/perpendiculaire · M milieu · taper une valeur · Esc retour"),
    (
        "R Bezugspunkt · {achsen} Achse · P/S parallel/senkrecht · M Mitte · Ziffern tippen · Esc "
        "zurück"):
        (
            "R point de référence · {achsen} [Achse:sg] · P/S parallèle/perpendiculaire · M milieu"
            " · taper une valeur · Esc retour"),
    "Raster in {einheit}": "Grille en {einheit}",
    "Raster in {einheit}: daran fängt der Zeiger": "Grille en {einheit} : le pointeur s’y accroche",
    "Rechteck aus zwei Ecken (G)": "Rectangle par deux [Ecke:pl] (G)",
    "Relativ zum Bezugspunkt": "Relatif au point de référence",
    "Rückgängig (Strg+Z)": "Annuler (Ctrl+Z)",
    "Schräg von oben": "En biais d’en haut",
    "Senkrecht zu einer Linie (S)": "Perpendiculaire à une ligne (S)",
    "Teilen": "Diviser",
    "Umkehren": "Inverser",
    "V verschieben · C kopieren · Entf löschen · Shift+Klick nimmt dazu · Esc wählt ab":
        "V déplacer · C copier · Suppr supprimer · Maj+clic ajoute · Esc désélectionne",
    "Verschieben": "Déplacer",
    "Verschieben: Startpunkt": "Déplacer : point de départ",
    "Verschieben: Zielpunkt": "Déplacer : point d’arrivée",
    "Verschiedenes zugleich – verschieben mit V, löschen mit Entf.":
        "Sélection mixte – déplacer avec V, supprimer avec Suppr.",
    "Vollbild": "Plein écran",
    "Vollbild verlassen (Esc)": "Quitter le plein écran (Esc)",
    "Wiederholen (Strg+Y)": "Rétablir (Ctrl+Y)",
    "Wo ein Klick ins Leere hinzeigt – E legt sie durch den gefangenen Punkt":
        "Où pointe un clic dans le vide – E le fait passer par le point accroché",
    "Wählt, was die Meldung nennt": "Sélectionne ce que le message mentionne",
    "Zeichnung": "[Zeichnung:Sg]",
    "Zeiger": "Pointeur",
    "Zum Zoomen ins Fenster klicken – oder Strg + Mausrad.":
        "Cliquer dans la fenêtre pour zoomer – ou Ctrl + molette.",
    "Zweiten Punkt der Mitte klicken.": "Cliquer le deuxième point du milieu.",
    "abs": "abs",
    "bei {achse}": "à {achse}",
    "entlang {achse}": "selon {achse}",
    "ja": "oui",
    "nein": "non",
    "{n} Ecken": "{n} [Ecke:pl]",
    "{n} gewählt": "{n} sélectionnés",
    "{n} {teile}": "{n} {teile}",
    "{was}: Anfangspunkt": "{was} : point de départ",
    "{was}: Endpunkt": "{was} : point final",
    "{was}: Punkt setzen": "{was} : placer le point",
    "{was}: auf eine Linie oder einen Knoten klicken":
        "{was} : cliquer sur une ligne ou [Knoten:un]",
    "{was}: erste Ecke des Rechtecks": "{was} : premier [Ecke:sg] du rectangle",
    "{was}: erster Punkt": "{was} : premier point",
}
