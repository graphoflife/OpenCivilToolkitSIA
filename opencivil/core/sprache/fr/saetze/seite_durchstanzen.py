# Die Sätze aus web/js/durchstanzen*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Aussen liegt": "À l’extérieur",
    "Biegebewehrung oben": "[Biegebewehrung:Sg] supérieure",
    "Biegebewehrung unten": "[Biegebewehrung:Sg] inférieure",
    "Biege­bewehrung": "[Biegebewehrung:Sg]",
    "Decke: Zug oben – Bodenplatte: Zug unten, gegen die Bodenpressung":
        "[Decke:Sg] : traction en haut – radier : traction en bas, contre la pression [Boden:du]",
    "Die Form der Stütze im Grundriss": "La forme de [Stütze:le] en [Grundriss:sg]",
    (
        "Doppelkopfanker auf Leisten; Durchmesser nach dem Hersteller, Abstände nach Tabelle 21 "
        "wie bei Bügeln – in (70) die 2 der Norm, nicht die 3.5 des Herstellers"):
        (
            "Goujons à double tête sur rails ; diamètres selon le fabricant, [Teilung:pl] selon le"
            " tableau 21 comme pour [Bügel:les] – dans (70) le 2 de [Norm:le], pas le 3.5 du "
            "fabricant"),
    "Doppelkopfanker auf Leisten; Typen, Höhen und Abstände nach dem Hersteller":
        "Goujons à double tête sur rails ; types, hauteurs et [Teilung:pl] selon le fabricant",
    (
        "Durchmesser, Anzahl und Abstände wählt das Werkzeug selbst, wo es Durchstanzbewehrung "
        "braucht"):
        (
            "L’outil choisit lui-même diamètres, nombre et [Teilung:pl] là où "
            "[Durchstanzbewehrung:un] est nécessaire"),
    "Durchstanz­bewehrung": "[Durchstanzbewehrung:Sg]",
    (
        "Flächenlast, die innerhalb des Nachweisschnitts abgezogen wird: bei der Decke "
        "Eigengewicht und Nutzlast, bei der Bodenplatte die Bodenpressung – je als Bemessungswert"):
        (
            "[Flächenlast:Sg] déduite à l’intérieur de [Nachweisschnitt:le] : pour [Decke:un] "
            "[Eigengewicht:le] et [Nutzlast:le], pour un radier la pression [Boden:du] – chaque fois "
            "comme [Bemessungswert:un]"),
    "Form": "Forme",
    "Grundriss, Aussparungen und Bereiche": "[Grundriss:Sg], [Aussparung:pl] et zones",
    "Lage|stuetze": "Position",
    "Näherungsstufe": "Niveau d’[Näherung:sg]",
    "Platten­rotation": "[Verdrehung:Sg] de [Platte:sg]",
    "Rand, Ecke": "[Rand:Sg], [Ecke:sg]",
    "Stufe 1": "Niveau 1",
    "Stufe 2": "Niveau 2",
    "Stufe 3": "Niveau 3",
    "Welche Lage näher am Rand liegt": "Quelle [Bewehrungslage:sg] se trouve plus près [Rand:du]",
    "Wo die gestützte Fläche in der Platte liegt":
        "Où se trouve la surface appuyée dans [Platte:le]",
    "Woraus die Durchstanzbewehrung besteht, wo es eine braucht":
        "En quoi consiste [Durchstanzbewehrung:le], là où il en faut une",
    "aussen": "à l’extérieur",
    "das Mittel der beiden Lagen; d_v = d, solange die Stütze nicht in die Platte reicht":
        (
            "la moyenne des deux [Bewehrungslage:pl] ; d_v = d tant que [Stütze:le] ne pénètre pas"
            " dans [Platte:le]"),
    "der Bemessungswert der Auflagerkraft": "[Bemessungswert:le] de [Auflagerkraft:le]",
    (
        "der Plattenrand liegt unten, an der Ecke auch links; a ist der Abstand von der Stütze zum"
        " Rand"):
        (
            "[Plattenrand:le] se trouve en bas, à [Ecke:un] aussi à gauche ; a est la distance de "
            "[Stütze:le] [Rand:au]"),
    "die Biegebewehrung auf der Zugseite über der Stütze":
        "[Biegebewehrung:le] du côté tendu au-dessus de [Stütze:le]",
    "die Bodenpressung drückt von unten: die Zugbewehrung liegt unten":
        "la pression [Boden:du] agit par en dessous : [Zugbewehrung:le] se trouve en bas",
    (
        "die Momente im Stützstreifen aus V_d und e_u, Gleichungen (62) bis (65); ebenfalls nur "
        "mit 0.5 ≤ l_x/l_y ≤ 2"):
        (
            "[Moment:les] dans [Stützstreifen:le] à partir de V_d et e_u, équations (62) à (65) ; "
            "également seulement avec 0.5 ≤ l_x/l_y ≤ 2"),
    "die Näherung gilt für regelmässige Flachdecken; sonst aus der Exzentrizität":
        (
            "[Näherung:le] vaut pour [Platte:des] plates régulières ; sinon à partir de "
            "[Ausmitte:le]"),
    "die Wand läuft nach rechts weiter; gezählt werden 1.5·d_v entlang der Wand":
        "[Wand:le] se poursuit vers la droite ; on compte 1.5·d_v le long de [Wand:le]",
    "die Zugbewehrung liegt über der Stütze oben":
        "[Zugbewehrung:le] se trouve en haut au-dessus de [Stütze:le]",
    "die grössere der angrenzenden Spannweiten; r_s = 0.22·l":
        "la plus grande des [Spannweite:pl] adjacentes ; r_s = 0.22·l",
    "die äussere Ecke zweier Wände, die nach rechts und oben laufen":
        "[Ecke:le] extérieur de deux [Wand:pl] qui vont vers la droite et vers le haut",
    "m_sd/m_Rd = 1, für regelmässige Flachdecken mit 0.5 ≤ l_x/l_y ≤ 2":
        "m_sd/m_Rd = 1, pour [Platte:des] plates régulières avec 0.5 ≤ l_x/l_y ≤ 2",
    "r_s und m_sd aus einer Berechnung nach der Elastizitätstheorie; in ψ steht 1.2 statt 1.5":
        (
            "r_s et m_sd issus d’[Berechnung:un] selon la théorie de l’élasticité ; dans ψ figure "
            "1.2 au lieu de 1.5"),
    "senkrechte Bügel um die Biegebewehrung; Durchmesser und Abstände nach Tabelle 21":
        (
            "[Bügel:pl] verticaux autour de [Biegebewehrung:le] ; diamètres et [Teilung:pl] selon "
            "le tableau 21"),
    "von der Oberfläche der Druckseite bis zum Kopf des Ankers oder zur Biegung des Bügels":
        "de la surface du côté comprimé jusqu’à la tête du goujon ou au pliage [Bügel:du]",
    "welche Richtung näher am Rand liegt – sie hat das grössere d":
        "quelle direction se trouve plus près [Rand:du] – elle a le plus grand d",
    "wie weit die Auflagerkraft neben der Stützenachse angreift":
        "à quelle distance de [Achse:le] de [Stütze:le] agit [Auflagerkraft:le]",
    "x nach rechts, y nach oben, mm": "x vers la droite, y vers le haut, mm",
}
