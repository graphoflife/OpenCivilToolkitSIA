# Die Sätze aus web/js/cad*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Absolut": "Assoluto",
    "Abstand": "Distanza",
    "Alles zeigen (F)": "Mostra tutto (F)",
    "Anderer Startpunkt (D)": "Altro punto di partenza (D)",
    "Anfang und Ende tauschen": "Scambia inizio e fine",
    "Ansicht x-z: die Ebene bei einem y": "[Ansicht:Sg] x-z: la giacitura a un dato y",
    "Ansicht x-z: von vorne, aus −y": "[Ansicht:Sg] x-z: di fronte, da −y",
    "Ansicht y-z: die Ebene bei einem x": "[Ansicht:Sg] y-z: la giacitura a un dato x",
    "Ansicht y-z: von der Seite, aus +x": "[Ansicht:Sg] y-z: di lato, da +x",
    "Ansicht – drehen: mit der rechten Maustaste ziehen, oder mit der linken und Alt":
        (
            "[Ansicht:Sg] – ruotare: trascinare con il tasto destro del mouse, o con il sinistro e"
            " Alt"),
    "Bezugspunkt auf den gefangenen Punkt (R)": "Punto di riferimento sul punto agganciato (R)",
    "Bindung lösen (Esc)": "Sciogliere il vincolo (Esc)",
    "D anderer Startpunkt": "D altro punto di partenza",
    "Das ist keine Zahl.": "Questo non è un numero.",
    "Die Lage der Arbeitsebene auf der Achse {achse}":
        "La posizione della giacitura di lavoro [Achse:sul] {achse}",
    "Die Zeichnung ist nicht geprüft: {grund}": "[Zeichnung:Il] non è verificato: {grund}",
    "Diese Linie steht senkrecht auf der Arbeitsebene – darin gibt es keine Senkrechte zu ihr.":
        (
            "Questa linea è perpendicolare alla giacitura di lavoro – in essa non esiste una "
            "perpendicolare alla linea."),
    "Ecke {n}": "[Ecke:Sg] {n}",
    "Ein Punkt neben der Kante kommt senkrecht auf sie":
        "Un punto accanto [Kante:al] vi viene proiettato perpendicolarmente",
    "Einen Knoten in eine Kante einfügen": "Inserire [Knoten:un] in [Kante:un]",
    "Elemente und einzelne Ecken – verschieben mit V.":
        "Elementi e [Ecke:pl] singoli – spostare con V.",
    (
        "Enter oder ein Klick auf den letzten Punkt beendet den Linienzug · Esc oder Rücktaste "
        "nimmt den letzten Punkt zurück"):
        (
            "Invio o un clic sull’ultimo punto termina la polilinea · Esc o Backspace annulla "
            "l’ultimo punto"),
    "Entf": "Canc",
    "Entlang {achse} ({taste})": "Lungo {achse} ({taste})",
    "Ersten Punkt der Mitte klicken.": "Cliccare il primo punto del punto medio.",
    "Esc oder Rücktaste nimmt den letzten Punkt zurück · G Rechteck aus zwei Ecken":
        "Esc o Backspace annulla l’ultimo punto · G rettangolo da due [Ecke:pl]",
    (
        "Esc oder Rücktaste nimmt den letzten Punkt zurück · G wechselt zwischen Rechteck und Ecke"
        " um Ecke"):
        (
            "Esc o Backspace annulla l’ultimo punto · G passa tra rettangolo e [Ecke:sg] per "
            "[Ecke:sg]"),
    "Fang": "Aggancio",
    "Fang an Knoten, Linien und Raster (Alt hält ihn an)":
        "Aggancio [Knoten:ai], alle linee e alla griglia (Alt lo sospende)",
    "Gegenüberliegende Ecke des Rechtecks": "[Ecke:Sg] opposto del rettangolo",
    "Grundriss: die Ebene x-y in einer Höhe z": "[Grundriss:Sg]: la giacitura x-y a una quota z",
    "Grundriss: von oben": "[Grundriss:Sg]: dall’alto",
    "Höhe der Zeichnung ziehen": "Trascinare per regolare l’altezza [Zeichnung:del]",
    "Im Zeichenfenster wählen": "Selezionare nella finestra [Zeichnung:del]",
    "In der Mitte teilen: zwei Linien mit denselben Eigenschaften":
        "Dividere a metà: due linee con gli stessi attributi",
    "Klick wählt, noch ein Klick das darunter · Rahmen ziehen wählt mehrere · Mausrad zoomt":
        (
            "Il clic seleziona, un altro clic quello sotto · trascinare un riquadro ne seleziona "
            "più d’uno · la rotellina zooma"),
    (
        "Klick wählt, noch ein Klick das darunter · Rahmen ziehen wählt mehrere · Mausrad zoomt · "
        "rechte Maustaste dreht"):
        (
            "Il clic seleziona, un altro clic quello sotto · trascinare un riquadro ne seleziona "
            "più d’uno · la rotellina zooma · il tasto destro ruota"),
    "Knoten einfügen: Punkt auf der Kante": "Inserire [Knoten:un]: punto [Kante:sul]",
    "Kopieren: Startpunkt": "Copia: punto di partenza",
    "Kopieren: Zielpunkt": "Copia: punto di arrivo",
    "Linie anklicken, zu der parallel.": "Cliccare la linea a cui essere parallelo.",
    "Linie anklicken, zu der senkrecht.": "Cliccare la linea a cui essere perpendicolare.",
    "Länge und Winkel ab dem Bezugspunkt": "Lunghezza e inclinazione dal punto di riferimento",
    "Löschen": "Elimina",
    "Mitte zweier Punkte (M)": "Punto medio di due punti (M)",
    "Neu": "Nuovo",
    "Noch nichts gezeichnet: {werkzeuge}.": "Ancora nulla di disegnato: {werkzeuge}.",
    "Nur diese Ecke – was sonst an diesem Punkt liegt, bleibt.":
        "Solo questo [Ecke:sg] – il resto in questo punto rimane.",
    "Nur diese Ecken – was sonst an ihren Punkten liegt, bleibt.":
        "Solo questi [Ecke:pl] – il resto nei loro punti rimane.",
    "Parallel zu einer Linie (P)": "Parallelo a una linea (P)",
    "Punkt setzen (Enter)": "Inserire il punto (Invio)",
    "Punkt {n}": "Punto {n}",
    "Punkt {n} – oder Enter beendet": "Punto {n} – o Invio per terminare",
    "Punkt {n} – oder Enter schliesst": "Punto {n} – o Invio per chiudere",
    (
        "R Bezugspunkt · {achsen} Achse · E Ebene durch den Punkt · P/S parallel/senkrecht · M "
        "Mitte · Ziffern tippen · Esc zurück"):
        (
            "R punto di riferimento · {achsen} [Achse:sg] · E giacitura per il punto · P/S "
            "parallelo/perpendicolare · M punto medio · digitare un valore · Esc indietro"),
    (
        "R Bezugspunkt · {achsen} Achse · P/S parallel/senkrecht · M Mitte · Ziffern tippen · Esc "
        "zurück"):
        (
            "R punto di riferimento · {achsen} [Achse:sg] · P/S parallelo/perpendicolare · M punto"
            " medio · digitare un valore · Esc indietro"),
    "Raster in {einheit}": "Griglia in {einheit}",
    "Raster in {einheit}: daran fängt der Zeiger":
        "Griglia in {einheit}: il puntatore vi si aggancia",
    "Rechteck aus zwei Ecken (G)": "Rettangolo da due [Ecke:pl] (G)",
    "Relativ zum Bezugspunkt": "Relativo al punto di riferimento",
    "Rückgängig (Strg+Z)": "Annulla (Ctrl+Z)",
    "Schräg von oben": "Obliquo dall’alto",
    "Senkrecht zu einer Linie (S)": "Perpendicolare a una linea (S)",
    "Teilen": "Dividi",
    "Umkehren": "Inverti",
    "V verschieben · C kopieren · Entf löschen · Shift+Klick nimmt dazu · Esc wählt ab":
        "V sposta · C copia · Canc elimina · Maiusc+clic aggiunge · Esc deseleziona",
    "Verschieben": "Sposta",
    "Verschieben: Startpunkt": "Sposta: punto di partenza",
    "Verschieben: Zielpunkt": "Sposta: punto di arrivo",
    "Verschiedenes zugleich – verschieben mit V, löschen mit Entf.":
        "Selezione mista – spostare con V, eliminare con Canc.",
    "Vollbild": "Schermo intero",
    "Vollbild verlassen (Esc)": "Esci da schermo intero (Esc)",
    "Wiederholen (Strg+Y)": "Ripeti (Ctrl+Y)",
    "Wo ein Klick ins Leere hinzeigt – E legt sie durch den gefangenen Punkt":
        "Dove punta un clic nel vuoto – E lo fa passare per il punto agganciato",
    "Wählt, was die Meldung nennt": "Seleziona ciò che il messaggio indica",
    "Zeichnung": "[Zeichnung:Sg]",
    "Zeiger": "Puntatore",
    "Zum Zoomen ins Fenster klicken – oder Strg + Mausrad.":
        "Cliccare nella finestra per zoomare – o Ctrl + rotellina.",
    "Zweiten Punkt der Mitte klicken.": "Cliccare il secondo punto del punto medio.",
    "abs": "ass",
    "bei {achse}": "a {achse}",
    "entlang {achse}": "lungo {achse}",
    "ja": "sì",
    "nein": "no",
    "{n} Ecken": "{n} [Ecke:pl]",
    "{n} gewählt": "{n} selezionati",
    "{n} {teile}": "{n} {teile}",
    "{was}: Anfangspunkt": "{was}: punto iniziale",
    "{was}: Endpunkt": "{was}: punto finale",
    "{was}: Punkt setzen": "{was}: inserire il punto",
    "{was}: auf eine Linie oder einen Knoten klicken": "{was}: cliccare su una linea o [Knoten:un]",
    "{was}: erste Ecke des Rechtecks": "{was}: primo [Ecke:sg] del rettangolo",
    "{was}: erster Punkt": "{was}: primo punto",
}
