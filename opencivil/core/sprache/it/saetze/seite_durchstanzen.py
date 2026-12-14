# Die Sätze aus web/js/durchstanzen*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Aussen liegt": "All’esterno",
    "Biegebewehrung oben": "[Biegebewehrung:Sg] superiore",
    "Biegebewehrung unten": "[Biegebewehrung:Sg] inferiore",
    "Biege­bewehrung": "[Biegebewehrung:Sg]",
    "Decke: Zug oben – Bodenplatte: Zug unten, gegen die Bodenpressung":
        (
            "[Decke:Sg]: trazione in alto – platea: trazione in basso, contro la pressione sul "
            "terreno"),
    "Die Form der Stütze im Grundriss": "La forma [Stütze:del] in [Grundriss:sg]",
    (
        "Doppelkopfanker auf Leisten; Durchmesser nach dem Hersteller, Abstände nach Tabelle 21 "
        "wie bei Bügeln – in (70) die 2 der Norm, nicht die 3.5 des Herstellers"):
        (
            "Pioli a doppia testa su listelli; diametri secondo il produttore, distanze secondo la"
            " tabella 21 come per [Bügel:i] – in (70) il 2 [Norm:del], non il 3.5 del produttore"),
    "Doppelkopfanker auf Leisten; Typen, Höhen und Abstände nach dem Hersteller":
        "Pioli a doppia testa su listelli; tipi, altezze e distanze secondo il produttore",
    (
        "Durchmesser, Anzahl und Abstände wählt das Werkzeug selbst, wo es Durchstanzbewehrung "
        "braucht"):
        (
            "Diametri, numero e distanze li sceglie lo strumento stesso, dove serve "
            "[Durchstanzbewehrung:un]"),
    "Durchstanz­bewehrung": "[Durchstanzbewehrung:Sg]",
    (
        "Flächenlast, die innerhalb des Nachweisschnitts abgezogen wird: bei der Decke "
        "Eigengewicht und Nutzlast, bei der Bodenplatte die Bodenpressung – je als Bemessungswert"):
        (
            "[Flächenlast:Sg] dedotto all’interno [Nachweisschnitt:del]: per [Decke:il] "
            "[Eigengewicht:il] e [Nutzlast:il], per la platea la pressione sul terreno – ciascuno "
            "come [Bemessungswert:un]"),
    "Form": "Forma",
    "Grundriss, Aussparungen und Bereiche": "[Grundriss:Sg], [Aussparung:pl] e zone",
    "Lage|stuetze": "Posizione",
    "Näherungsstufe": "Livello di [Näherung:sg]",
    "Platten­rotation": "[Verdrehung:Sg] [Platte:del]",
    "Rand, Ecke": "[Rand:Sg], [Ecke:sg]",
    "Stufe 1": "Livello 1",
    "Stufe 2": "Livello 2",
    "Stufe 3": "Livello 3",
    "Welche Lage näher am Rand liegt": "Quale [Bewehrungslage:sg] si trova più vicino [Rand:al]",
    "Wo die gestützte Fläche in der Platte liegt":
        "Dove si trova la superficie appoggiata [Platte:nel]",
    "Woraus die Durchstanzbewehrung besteht, wo es eine braucht":
        "Di cosa è fatta [Durchstanzbewehrung:il], dove serve",
    "aussen": "all’esterno",
    "das Mittel der beiden Lagen; d_v = d, solange die Stütze nicht in die Platte reicht":
        (
            "la media dei due [Bewehrungslage:pl]; d_v = d finché [Stütze:il] non penetra "
            "[Platte:nel]"),
    "der Bemessungswert der Auflagerkraft": "[Bemessungswert:il] [Auflagerkraft:del]",
    (
        "der Plattenrand liegt unten, an der Ecke auch links; a ist der Abstand von der Stütze zum"
        " Rand"):
        (
            "[Plattenrand:il] si trova in basso, a [Ecke:un] anche a sinistra; a è la distanza "
            "[Stütze:dal] [Rand:al]"),
    "die Biegebewehrung auf der Zugseite über der Stütze":
        "[Biegebewehrung:il] sul lato teso sopra [Stütze:il]",
    "die Bodenpressung drückt von unten: die Zugbewehrung liegt unten":
        "la pressione sul terreno agisce dal basso: [Zugbewehrung:il] si trova in basso",
    (
        "die Momente im Stützstreifen aus V_d und e_u, Gleichungen (62) bis (65); ebenfalls nur "
        "mit 0.5 ≤ l_x/l_y ≤ 2"):
        (
            "[Moment:i] [Stützstreifen:nel] da V_d ed e_u, equazioni da (62) a (65); anche qui "
            "solo con 0.5 ≤ l_x/l_y ≤ 2"),
    "die Näherung gilt für regelmässige Flachdecken; sonst aus der Exzentrizität":
        "[Näherung:il] vale per [Platte:pl] piane regolari; altrimenti [Ausmitte:dal]",
    "die Wand läuft nach rechts weiter; gezählt werden 1.5·d_v entlang der Wand":
        "[Wand:il] prosegue verso destra; si contano 1.5·d_v lungo [Wand:il]",
    "die Zugbewehrung liegt über der Stütze oben":
        "[Zugbewehrung:il] si trova in alto sopra [Stütze:il]",
    "die grössere der angrenzenden Spannweiten; r_s = 0.22·l":
        "la maggiore delle [Spannweite:pl] adiacenti; r_s = 0.22·l",
    "die äussere Ecke zweier Wände, die nach rechts und oben laufen":
        "[Ecke:il] esterno di due [Wand:pl] che vanno verso destra e verso l’alto",
    "m_sd/m_Rd = 1, für regelmässige Flachdecken mit 0.5 ≤ l_x/l_y ≤ 2":
        "m_sd/m_Rd = 1, per [Platte:pl] piane regolari con 0.5 ≤ l_x/l_y ≤ 2",
    "r_s und m_sd aus einer Berechnung nach der Elastizitätstheorie; in ψ steht 1.2 statt 1.5":
        (
            "r_s e m_sd da [Berechnung:un] secondo la teoria dell’elasticità; in ψ figura 1.2 "
            "invece di 1.5"),
    "senkrechte Bügel um die Biegebewehrung; Durchmesser und Abstände nach Tabelle 21":
        (
            "[Bügel:pl] verticali attorno [Biegebewehrung:al]; diametri e distanze secondo la "
            "tabella 21"),
    "von der Oberfläche der Druckseite bis zum Kopf des Ankers oder zur Biegung des Bügels":
        (
            "dalla superficie del lato compresso fino alla testa del piolo o alla piegatura "
            "[Bügel:del]"),
    "welche Richtung näher am Rand liegt – sie hat das grössere d":
        "quale direzione si trova più vicino [Rand:al] – ha il d maggiore",
    "wie weit die Auflagerkraft neben der Stützenachse angreift":
        "a quale distanza [Achse:dal] [Stütze:del] agisce [Auflagerkraft:il]",
    "x nach rechts, y nach oben, mm": "x verso destra, y verso l’alto, mm",
}
