# Die Sätze aus web/js/durchstanzen*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Aussen liegt": "Outer layer",
    "Biegebewehrung oben": "[Biegebewehrung:Sg], top",
    "Biegebewehrung unten": "[Biegebewehrung:Sg], bottom",
    "Biege­bewehrung": "[Biegebewehrung:Sg]",
    "Decke: Zug oben – Bodenplatte: Zug unten, gegen die Bodenpressung":
        (
            "[Decke:Sg]: tension at the top – base [Platte:sg]: tension at the bottom, against the"
            " [Boden:sg] pressure"),
    "Die Form der Stütze im Grundriss": "The shape of the [Stütze:sg] in [Grundriss:sg]",
    (
        "Doppelkopfanker auf Leisten; Durchmesser nach dem Hersteller, Abstände nach Tabelle 21 "
        "wie bei Bügeln – in (70) die 2 der Norm, nicht die 3.5 des Herstellers"):
        (
            "Double-headed studs on rails; diameters from the manufacturer, spacings from Table 21"
            " as for [Bügel:pl] – in (70) the 2 of the [Norm:sg], not the 3.5 of the manufacturer"),
    "Doppelkopfanker auf Leisten; Typen, Höhen und Abstände nach dem Hersteller":
        "Double-headed studs on rails; types, heights and spacings from the manufacturer",
    (
        "Durchmesser, Anzahl und Abstände wählt das Werkzeug selbst, wo es Durchstanzbewehrung "
        "braucht"):
        (
            "Diameters, number and spacings are chosen by the tool itself where "
            "[Durchstanzbewehrung:sg] is needed"),
    "Durchstanz­bewehrung": "[Durchstanzbewehrung:Sg]",
    (
        "Flächenlast, die innerhalb des Nachweisschnitts abgezogen wird: bei der Decke "
        "Eigengewicht und Nutzlast, bei der Bodenplatte die Bodenpressung – je als Bemessungswert"):
        (
            "[Flächenlast:Sg] deducted inside the [Nachweisschnitt:sg]: for a [Decke:sg] "
            "[Eigengewicht:sg] and [Nutzlast:sg], for a base [Platte:sg] the [Boden:sg] pressure – each "
            "as a [Bemessungswert:sg]"),
    "Form": "Shape",
    "Grundriss, Aussparungen und Bereiche": "[Grundriss:Sg], [Aussparung:pl] and regions",
    "Lage|stuetze": "Position",
    "Näherungsstufe": "Level of [Näherung:sg]",
    "Platten­rotation": "[Platte:Sg] [Verdrehung:sg]",
    "Rand, Ecke": "[Rand:Sg], [Ecke:sg]",
    "Stufe 1": "Level 1",
    "Stufe 2": "Level 2",
    "Stufe 3": "Level 3",
    "Welche Lage näher am Rand liegt": "Which [Bewehrungslage:sg] lies closer to the [Rand:sg]",
    "Wo die gestützte Fläche in der Platte liegt":
        "Where the supported area lies in the [Platte:sg]",
    "Woraus die Durchstanzbewehrung besteht, wo es eine braucht":
        "What the [Durchstanzbewehrung:sg] consists of, where one is needed",
    "aussen": "outer",
    "das Mittel der beiden Lagen; d_v = d, solange die Stütze nicht in die Platte reicht":
        (
            "the mean of the two [Bewehrungslage:pl]; d_v = d as long as the [Stütze:sg] does not "
            "reach into the [Platte:sg]"),
    "der Bemessungswert der Auflagerkraft": "the [Bemessungswert:sg] of the [Auflagerkraft:sg]",
    (
        "der Plattenrand liegt unten, an der Ecke auch links; a ist der Abstand von der Stütze zum"
        " Rand"):
        (
            "the [Plattenrand:sg] lies at the bottom, at a [Ecke:sg] also on the left; a is the "
            "distance from the [Stütze:sg] to the [Rand:sg]"),
    "die Biegebewehrung auf der Zugseite über der Stütze":
        "the [Biegebewehrung:sg] on the tension side above the [Stütze:sg]",
    "die Bodenpressung drückt von unten: die Zugbewehrung liegt unten":
        "the [Boden:sg] pressure acts from below: the [Zugbewehrung:sg] lies at the bottom",
    (
        "die Momente im Stützstreifen aus V_d und e_u, Gleichungen (62) bis (65); ebenfalls nur "
        "mit 0.5 ≤ l_x/l_y ≤ 2"):
        (
            "the [Moment:pl] in the [Stützstreifen:sg] from V_d and e_u, equations (62) to (65); "
            "likewise only with 0.5 ≤ l_x/l_y ≤ 2"),
    "die Näherung gilt für regelmässige Flachdecken; sonst aus der Exzentrizität":
        "the [Näherung:sg] applies to regular flat [Platte:pl]; otherwise from the [Ausmitte:sg]",
    "die Wand läuft nach rechts weiter; gezählt werden 1.5·d_v entlang der Wand":
        "the [Wand:sg] continues to the right; 1.5·d_v along the [Wand:sg] are counted",
    "die Zugbewehrung liegt über der Stütze oben":
        "the [Zugbewehrung:sg] lies at the top above the [Stütze:sg]",
    "die grössere der angrenzenden Spannweiten; r_s = 0.22·l":
        "the larger of the adjacent [Spannweite:pl]; r_s = 0.22·l",
    "die äussere Ecke zweier Wände, die nach rechts und oben laufen":
        "the outer [Ecke:sg] of two [Wand:pl] running to the right and upwards",
    "m_sd/m_Rd = 1, für regelmässige Flachdecken mit 0.5 ≤ l_x/l_y ≤ 2":
        "m_sd/m_Rd = 1, for regular flat [Platte:pl] with 0.5 ≤ l_x/l_y ≤ 2",
    "r_s und m_sd aus einer Berechnung nach der Elastizitätstheorie; in ψ steht 1.2 statt 1.5":
        (
            "r_s and m_sd from [Berechnung:a] according to the theory of elasticity; ψ uses 1.2 "
            "instead of 1.5"),
    "senkrechte Bügel um die Biegebewehrung; Durchmesser und Abstände nach Tabelle 21":
        (
            "vertical [Bügel:pl] around the [Biegebewehrung:sg]; diameters and spacings from Table"
            " 21"),
    "von der Oberfläche der Druckseite bis zum Kopf des Ankers oder zur Biegung des Bügels":
        (
            "from the surface on the compression side to the head of the stud or the bend of the "
            "[Bügel:sg]"),
    "welche Richtung näher am Rand liegt – sie hat das grössere d":
        "which direction lies closer to the [Rand:sg] – it has the larger d",
    "wie weit die Auflagerkraft neben der Stützenachse angreift":
        "how far from the [Achse:sg] of the [Stütze:sg] the [Auflagerkraft:sg] acts",
    "x nach rechts, y nach oben, mm": "x to the right, y upwards, mm",
}
