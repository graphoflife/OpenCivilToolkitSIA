# Die Sätze aus opencivil/geotechnik/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "1 bei rauer Sohle mit dem Bruch im Boden, ½ bis ⅔ bei glatter mit dem Bruch in der Fuge; "
        "δ_k höchstens 35°"):
        (
            "1 pour une base rugueuse avec [Bruch:sg] dans le sol, ½ à ⅔ pour une base lisse avec "
            "[Bruch:sg] dans le joint ; δ_k au plus 35°"),
    "Abstand {wer} von der Ecke, längs {laengs}": "Distance {wer} à [Ecke:le], le long de {laengs}",
    "Angaben zum Fundament": "Données [Fundament:du]",
    "Auflast neben dem Fundament": "[Auflast:Sg] à côté [Fundament:du]",
    "Boden": "Sol",
    "Breite des Fundaments": "Largeur [Fundament:du]",
    "Dauernde Auflast neben dem Fundament": "[Auflast:Sg] permanente à côté [Fundament:du]",
    (
        "Der Boden ist bis H_Gl unter der Sohle einheitlich, wie das Buch es voraussetzt (Kap. "
        "9.2.10). Bei Schichten erlaubt SIA 267:2013, 8.4.4.1, vorsichtig gemittelte Werte über "
        "die Schichten, die der Bruch erfasst."):
        (
            "Le sol est homogène jusqu’à H_Gl sous [Fundamentsohle:le], comme le suppose le livre "
            "(Kap. 9.2.10). En présence de couches, SIA 267:2013, 8.4.4.1, admet des valeurs "
            "moyennées avec prudence sur les couches que touche [Bruch:le]."),
    (
        "Der Grundwasserspiegel liegt im Gleitkörper (T < H). Das Kapitel verlangt dafür eine "
        "Stabilitätsberechnung; gerechnet wird mit γ' wie in Lage 2, auf der sicheren Seite."):
        (
            "[Grundwasserspiegel:Le] se trouve dans [Gleitkörper:le] (T < H). Le chapitre exige "
            "pour cela [Berechnung:un] de stabilité ; on calcule avec γ' comme dans le cas 2, du "
            "côté de la sécurité."),
    "Einwirkung normal zur Sohle": "[Einwirkung:Sg] normale à [Fundamentsohle:le]",
    "Erfüllungsgrad Setzung": "[Erfüllungsgrad:Sg] [Setzung:du]",
    "Erfüllungsgrad {self.THEMA}": "[Erfüllungsgrad:Sg] {self.THEMA}",
    "Erstbelastung": "Premier chargement",
    "Gelände und Grundwasser": "Terrain et [Grundwasser:sg]",
    "Geländeneigung": "Pente du terrain",
    "Gewicht Gleitkörper": "Poids [Gleitkörper:du]",
    "Gleiten – {k.name}": "[Gleiten:Sg] – {k.name}",
    "Gleitwiderstand": "[Widerstand:Sg] au [Gleiten:sg]",
    "Grundbruch – {k.name}": "[Grundbruch:Sg] – {k.name}",
    "Grundwasser": "[Grundwasser:Sg]",
    "Grundwasser im Gleitkörper, unter der Sohle":
        "[Grundwasser:Sg] dans [Gleitkörper:le], sous [Fundamentsohle:le]",
    "Grundwasser ohne Einfluss: undrainiert, totale Spannungen":
        "[Grundwasser:Sg] sans influence : non drainé, [Spannung:pl] totales",
    "Grösste Dicke einer Teilschicht": "Épaisseur maximale d’une sous-couche",
    (
        "Ist die Klammer eines Lastneigungsfaktors kleiner als null, gilt null: die Last ist so "
        "stark geneigt, dass die Auflast oder das Gewicht des Gleitkörpers nichts mehr trägt."):
        (
            "Si la parenthèse d’un facteur d’inclinaison de [Last:le] est inférieure à zéro, on "
            "prend zéro : [Last:le] est si fortement inclinée que [Auflast:le] ou le poids "
            "[Gleitkörper:du] ne porte plus rien."),
    "Kap. 8.10, Bild 8.15": "Kap. 8.10, figure 8.15",
    "Kohäsion": "[Kohäsion:Sg]",
    "Kohäsion, Bemessungswert": "[Kohäsion:Sg], [Bemessungswert:sg]",
    "Kohäsion, charakteristisch": "[Kohäsion:Sg], caractéristique",
    "Lage 1: Grundwasser über der Sohle":
        "Cas 1 : [Grundwasser:sg] au-dessus de [Fundamentsohle:le]",
    "Lage 2: Grundwasser auf Höhe der Sohle":
        "Cas 2 : [Grundwasser:sg] au niveau de [Fundamentsohle:le]",
    "Lage 3: Grundwasser tiefer als der Gleitkörper":
        "Cas 3 : [Grundwasser:sg] plus bas que [Gleitkörper:le]",
    "Länge des Fundaments": "Longueur [Fundament:du]",
    "Mitte": "Centre",
    "Neigung der Sohle": "Inclinaison de [Fundamentsohle:le]",
    "Neigung des Geländes": "Inclinaison du terrain",
    "Oberkante Terrain bis Unterkante Fundament":
        "Du niveau du terrain à la face inférieure [Fundament:du]",
    "Partialfaktor": "[Partialfaktor:Sg]",
    "Pressung aus Erstbelastung": "Pression due au premier chargement",
    "Pressung aus Wiederbelastung": "Pression due au rechargement",
    "Pressung in der Sohle": "Pression sur [Fundamentsohle:le]",
    "Punkt K": "Point K",
    "Raumlast Boden": "[Raumlast:Sg] du sol",
    "Raumlast des Bodens unter Auftrieb": "[Raumlast:Sg] du sol déjaugé",
    "Raumlast des Bodens, ohne Partialfaktor": "[Raumlast:Sg] du sol, sans [Partialfaktor:sg]",
    "Raumlast des Grundwassers": "[Raumlast:Sg] [Grundwasser:du]",
    "Reibung der Sohle": "Frottement à [Fundamentsohle:le]",
    "Reibungswinkel": "[Reibungswinkel:Sg]",
    "Reibungswinkel, Bemessungswert": "[Reibungswinkel:Sg], [Bemessungswert:sg]",
    "Reibungswinkel, charakteristisch": "[Reibungswinkel:Sg], caractéristique",
    "Scherfestigkeit": "[Scherfestigkeit:Sg]",
    "Seitliche Auflast": "[Auflast:Sg] latérale",
    "Setzung – {fundament.name}": "[Setzung:Sg] – {fundament.name}",
    "Sohlneigung": "Inclinaison de la base",
    "Sohlreibung": "Frottement à la base",
    "Sohlreibungswinkel im Verhältnis zum Reibungswinkel, δ_k/φ'_k":
        "Frottement à la base rapporté à [Reibungswinkel:le], δ_k/φ'_k",
    "Teilschichten": "Sous-couches",
    "Teilschichten höchstens": "Sous-couches au plus",
    "Tiefe der Sohle": "Profondeur de [Fundamentsohle:le]",
    "Tiefe der Sohle unter Terrain": "Profondeur de [Fundamentsohle:le] sous le terrain",
    "Tiefe des höchsten Grundwasserspiegels unter Terrain":
        "Profondeur [Grundwasserspiegel:du] le plus haut sous le terrain",
    "Totale Spannungen, mit der undrainierten Scherfestigkeit s_u,k":
        "[Spannung:Pl] totales, avec [Scherfestigkeit:le] non drainée s_u,k",
    "Tragfähigkeitsfaktoren": "[Tragfähigkeitsfaktor:Pl]",
    "Undrainierte Scherfestigkeit, Bemessungswert":
        "[Scherfestigkeit:Sg] non drainée, [Bemessungswert:sg]",
    "Undrainierte Scherfestigkeit, charakteristisch":
        "[Scherfestigkeit:Sg] non drainée, caractéristique",
    "Widerstandsbeiwert des Grundbruchs und des Gleitens":
        "[Widerstandsbeiwert:Sg] pour [Grundbruch:le] et [Gleiten:le]",
    "Wiederbelastung": "Rechargement",
    "Wirksame Spannungen, mit dem Reibungswinkel φ'_k und der Kohäsion c'_k":
        "[Spannung:Pl] effectives, avec [Reibungswinkel:le] φ'_k et [Kohäsion:le] c'_k",
    "Zulässige Setzung": "[Setzung:Sg] admissible",
    "Zulässige Setzung, je Bauwerk festzulegen":
        "[Setzung:Sg] admissible, à fixer pour chaque [Bauwerk:sg]",
    "auf beiden Seiten mindestens über L_Gl; sie wirkt günstig":
        "des deux côtés, au moins sur L_Gl ; elle agit favorablement",
    (
        "b_γ mit tan φ wie in Tabelle 9.2.18 – im Text des Kapitels steht tan α; die Tabelle und "
        "die Formel für b_q rechnen mit tan φ."):
        (
            "b_γ avec tan φ comme dans le tableau 9.2.18 – le texte du chapitre indique tan α ; le"
            " tableau et la formule de b_q utilisent tan φ."),
    "bis zu der Spannung, die der Boden schon getragen hat":
        "jusqu’à [Spannung:le] que le sol a déjà supportée",
    "der Mitte": "du centre",
    "die kürzere Seite": "le petit côté",
    "jede Schicht wird in gleich dicke Teilschichten geteilt":
        "chaque couche est divisée en sous-couches d’égale épaisseur",
    "positiv, wenn das Gelände auf der Seite von T abfällt":
        "positif si le terrain descend du côté de T",
    "positiv, wenn die Sohle in Richtung von T ansteigt":
        "positif si [Fundamentsohle:le] monte dans la direction de T",
    "schlaff – Mitte": "souple – centre",
    "starr – Punkt K": "rigide – point K",
    "was darüber hinausgeht und den Boden zum ersten Mal belastet":
        "ce qui va au-delà et sollicite le sol pour la première fois",
    "M_E-Wert der #, Erstbelastung": "Valeur M_E de #, premier chargement",
    "M_E-Wert der #, Wiederbelastung": "Valeur M_E de #, rechargement",
    (
        "T_Ed > s_u · b · L: die Last ist zu stark geneigt, der Lastneigungsfaktor ist nicht "
        "bestimmt – kein Grundbruchwiderstand."):
        (
            "T_Ed > s_u · b · L : [Last:le] est trop inclinée, le facteur d’inclinaison [Last:de] "
            "n’est pas défini – [Widerstand:aucun] à [Grundbruch:le]."),
    (
        "teilt den Grundbruch- und den Gleitwiderstand; in der Regel 1.0 bis 1.2, 1.0 nur bei "
        "bewährten, zuverlässigen Verfahren"):
        (
            "divise [Widerstand:les] à [Grundbruch:le] et [Gleiten:au] ; en général 1.0 à 1.2, 1.0"
            " seulement pour [Verfahren:des] éprouvées et fiables"),
    "schlaff, Mitte": "souple, centre",
    "starr, Punkt K": "rigide, point K",
    "Grundbruch: {name}": "[Grundbruch:Sg] : {name}",
    "Setzung: {name}": "[Setzung:Sg] : {name}",
}
