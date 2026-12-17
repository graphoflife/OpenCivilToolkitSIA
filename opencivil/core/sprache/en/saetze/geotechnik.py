# Die Sätze aus opencivil/geotechnik/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "1 bei rauer Sohle mit dem Bruch im Boden, ½ bis ⅔ bei glatter mit dem Bruch in der Fuge; "
        "δ_k höchstens 35°"):
        (
            "1 for a rough base with [Bruch:sg] in the soil, ½ to ⅔ for a smooth one with "
            "[Bruch:sg] in the joint; δ_k at most 35°"),
    "Abstand {wer} von der Ecke, längs {laengs}":
        "Distance {wer} from the [Ecke:sg], along {laengs}",
    "Angaben zum Fundament": "[Fundament:Sg] data",
    "Auflast neben dem Fundament": "[Auflast:Sg] beside the [Fundament:sg]",
    "Boden": "Soil",
    "Breite des Fundaments": "Width of the [Fundament:sg]",
    "Dauernde Auflast neben dem Fundament": "Permanent [Auflast:sg] beside the [Fundament:sg]",
    (
        "Der Boden ist bis H_Gl unter der Sohle einheitlich, wie das Buch es voraussetzt (Kap. "
        "9.2.10). Bei Schichten erlaubt SIA 267:2013, 8.4.4.1, vorsichtig gemittelte Werte über "
        "die Schichten, die der Bruch erfasst."):
        (
            "The soil is uniform down to H_Gl below the [Fundamentsohle:sg], as the book assumes "
            "(Kap. 9.2.10). For layered soil, SIA 267:2013, 8.4.4.1, allows cautiously averaged "
            "values over the layers affected by the [Bruch:sg]."),
    (
        "Der Grundwasserspiegel liegt im Gleitkörper (T < H). Das Kapitel verlangt dafür eine "
        "Stabilitätsberechnung; gerechnet wird mit γ' wie in Lage 2, auf der sicheren Seite."):
        (
            "The [Grundwasserspiegel:sg] lies within the [Gleitkörper:sg] (T < H). For this, the "
            "chapter requires a stability [Berechnung:sg]; the [Berechnung:sg] uses γ' as in case "
            "2, on the safe side."),
    "Einwirkung normal zur Sohle": "[Einwirkung:Sg] normal to the [Fundamentsohle:sg]",
    "Erfüllungsgrad Setzung": "[Erfüllungsgrad:Sg] for [Setzung:sg]",
    "Erfüllungsgrad {self.THEMA}": "[Erfüllungsgrad:Sg] {self.THEMA}",
    "Erstbelastung": "First loading",
    "Gelände und Grundwasser": "Terrain and [Grundwasser:sg]",
    "Geländeneigung": "Terrain inclination",
    "Gewicht Gleitkörper": "Weight of the [Gleitkörper:sg]",
    "Gleiten – {k.name}": "[Gleiten:Sg] – {k.name}",
    "Gleitwiderstand": "[Gleiten:Sg] [Widerstand:sg]",
    "Grundbruch – {k.name}": "[Grundbruch:Sg] – {k.name}",
    "Grundwasser": "[Grundwasser:Sg]",
    "Grundwasser im Gleitkörper, unter der Sohle":
        "[Grundwasser:Sg] in the [Gleitkörper:sg], below the [Fundamentsohle:sg]",
    "Grundwasser ohne Einfluss: undrainiert, totale Spannungen":
        "[Grundwasser:Sg] without influence: undrained, total [Spannung:pl]",
    "Grösste Dicke einer Teilschicht": "Maximum thickness of a sublayer",
    (
        "Ist die Klammer eines Lastneigungsfaktors kleiner als null, gilt null: die Last ist so "
        "stark geneigt, dass die Auflast oder das Gewicht des Gleitkörpers nichts mehr trägt."):
        (
            "If the bracket of a [Last:sg] inclination factor is less than zero, zero applies: the"
            " [Last:sg] is so strongly inclined that the [Auflast:sg] or the weight of the "
            "[Gleitkörper:sg] no longer carries anything."),
    "Kap. 8.10, Bild 8.15": "Kap. 8.10, Figure 8.15",
    "Kohäsion": "[Kohäsion:Sg]",
    "Kohäsion, Bemessungswert": "[Kohäsion:Sg], [Bemessungswert:sg]",
    "Kohäsion, charakteristisch": "[Kohäsion:Sg], characteristic",
    "Lage 1: Grundwasser über der Sohle": "Case 1: [Grundwasser:sg] above the [Fundamentsohle:sg]",
    "Lage 2: Grundwasser auf Höhe der Sohle":
        "Case 2: [Grundwasser:sg] at the level of the [Fundamentsohle:sg]",
    "Lage 3: Grundwasser tiefer als der Gleitkörper":
        "Case 3: [Grundwasser:sg] below the [Gleitkörper:sg]",
    "Länge des Fundaments": "Length of the [Fundament:sg]",
    "Mitte": "Centre",
    "Neigung der Sohle": "Inclination of the [Fundamentsohle:sg]",
    "Neigung des Geländes": "Inclination of the terrain",
    "Oberkante Terrain bis Unterkante Fundament":
        "Top of terrain to underside of the [Fundament:sg]",
    "Partialfaktor": "[Partialfaktor:Sg]",
    "Pressung aus Erstbelastung": "Contact pressure from first loading",
    "Pressung aus Wiederbelastung": "Contact pressure from reloading",
    "Pressung in der Sohle": "Contact pressure at the [Fundamentsohle:sg]",
    "Punkt K": "Point K",
    "Raumlast Boden": "[Raumlast:Sg] of the soil",
    "Raumlast des Bodens unter Auftrieb": "[Raumlast:Sg] of the soil under buoyancy",
    "Raumlast des Bodens, ohne Partialfaktor":
        "[Raumlast:Sg] of the soil, without [Partialfaktor:sg]",
    "Raumlast des Grundwassers": "[Raumlast:Sg] of the [Grundwasser:sg]",
    "Reibung der Sohle": "Friction at the [Fundamentsohle:sg]",
    "Reibungswinkel": "[Reibungswinkel:Sg]",
    "Reibungswinkel, Bemessungswert": "[Reibungswinkel:Sg], [Bemessungswert:sg]",
    "Reibungswinkel, charakteristisch": "[Reibungswinkel:Sg], characteristic",
    "Scherfestigkeit": "[Scherfestigkeit:Sg]",
    "Seitliche Auflast": "Lateral [Auflast:sg]",
    "Setzung – {fundament.name}": "[Setzung:Sg] – {fundament.name}",
    "Sohlneigung": "Base inclination",
    "Sohlreibung": "Base friction",
    "Sohlreibungswinkel im Verhältnis zum Reibungswinkel, δ_k/φ'_k":
        "Base friction angle relative to the [Reibungswinkel:sg], δ_k/φ'_k",
    "Teilschichten": "Sublayers",
    "Teilschichten höchstens": "Sublayers at most",
    "Tiefe der Sohle": "Depth of the [Fundamentsohle:sg]",
    "Tiefe der Sohle unter Terrain": "Depth of the [Fundamentsohle:sg] below terrain",
    "Tiefe des höchsten Grundwasserspiegels unter Terrain":
        "Depth of the highest [Grundwasserspiegel:sg] below terrain",
    "Totale Spannungen, mit der undrainierten Scherfestigkeit s_u,k":
        "Total [Spannung:pl], with the undrained [Scherfestigkeit:sg] s_u,k",
    "Tragfähigkeitsfaktoren": "[Tragfähigkeitsfaktor:Pl]",
    "Undrainierte Scherfestigkeit, Bemessungswert":
        "Undrained [Scherfestigkeit:sg], [Bemessungswert:sg]",
    "Undrainierte Scherfestigkeit, charakteristisch":
        "Undrained [Scherfestigkeit:sg], characteristic",
    "Widerstandsbeiwert des Grundbruchs und des Gleitens":
        "[Widerstandsbeiwert:Sg] for [Grundbruch:sg] and [Gleiten:sg]",
    "Wiederbelastung": "Reloading",
    "Wirksame Spannungen, mit dem Reibungswinkel φ'_k und der Kohäsion c'_k":
        "Effective [Spannung:pl], with the [Reibungswinkel:sg] φ'_k and the [Kohäsion:sg] c'_k",
    "Zulässige Setzung": "Permissible [Setzung:sg]",
    "Zulässige Setzung, je Bauwerk festzulegen":
        "Permissible [Setzung:sg], to be specified for each [Bauwerk:sg]",
    "auf beiden Seiten mindestens über L_Gl; sie wirkt günstig":
        "on both sides over at least L_Gl; it acts favourably",
    (
        "b_γ mit tan φ wie in Tabelle 9.2.18 – im Text des Kapitels steht tan α; die Tabelle und "
        "die Formel für b_q rechnen mit tan φ."):
        (
            "b_γ with tan φ as in Table 9.2.18 – the text of the chapter says tan α; the table and"
            " the formula for b_q use tan φ."),
    "bis zu der Spannung, die der Boden schon getragen hat":
        "up to the [Spannung:sg] the soil has already carried",
    "der Mitte": "of the centre",
    "die kürzere Seite": "the shorter side",
    "jede Schicht wird in gleich dicke Teilschichten geteilt":
        "each layer is divided into sublayers of equal thickness",
    "positiv, wenn das Gelände auf der Seite von T abfällt":
        "positive if the terrain falls away on the side of T",
    "positiv, wenn die Sohle in Richtung von T ansteigt":
        "positive if the [Fundamentsohle:sg] rises in the direction of T",
    "schlaff – Mitte": "flexible – centre",
    "starr – Punkt K": "rigid – point K",
    "was darüber hinausgeht und den Boden zum ersten Mal belastet":
        "what goes beyond it and acts on the soil for the first time",
    "M_E-Wert der #, Erstbelastung": "M_E value of #, first loading",
    "M_E-Wert der #, Wiederbelastung": "M_E value of #, reloading",
    (
        "T_Ed > s_u · b · L: die Last ist zu stark geneigt, der Lastneigungsfaktor ist nicht "
        "bestimmt – kein Grundbruchwiderstand."):
        (
            "T_Ed > s_u · b · L: the [Last:sg] is too strongly inclined, the [Last:sg] inclination"
            " factor is undefined – no [Widerstand:sg] against [Grundbruch:sg]."),
    (
        "teilt den Grundbruch- und den Gleitwiderstand; in der Regel 1.0 bis 1.2, 1.0 nur bei "
        "bewährten, zuverlässigen Verfahren"):
        (
            "divides the [Widerstand:pl] against [Grundbruch:sg] and against [Gleiten:sg]; usually"
            " 1.0 to 1.2, 1.0 only for proven, reliable [Verfahren:pl]"),
    "schlaff, Mitte": "flexible, centre",
    "starr, Punkt K": "rigid, point K",
    "Grundbruch: {name}": "[Grundbruch:Sg]: {name}",
    "Setzung: {name}": "[Setzung:Sg]: {name}",
}
