# Die Sätze aus opencivil/geotechnik/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "1 bei rauer Sohle mit dem Bruch im Boden, ½ bis ⅔ bei glatter mit dem Bruch in der Fuge; "
        "δ_k höchstens 35°"):
        (
            "1 per base ruvida con [Bruch:sg] nel terreno, da ½ a ⅔ per base liscia con [Bruch:sg]"
            " nel giunto; δ_k al massimo 35°"),
    "Abstand {wer} von der Ecke, längs {laengs}": "Distanza {wer} [Ecke:dal], lungo {laengs}",
    "Angaben zum Fundament": "Dati [Fundament:del]",
    "Auflast neben dem Fundament": "[Auflast:Sg] accanto [Fundament:al]",
    "Boden": "Terreno",
    "Breite des Fundaments": "Larghezza [Fundament:del]",
    "Dauernde Auflast neben dem Fundament": "[Auflast:Sg] permanente accanto [Fundament:al]",
    (
        "Der Boden ist bis H_Gl unter der Sohle einheitlich, wie das Buch es voraussetzt (Kap. "
        "9.2.10). Bei Schichten erlaubt SIA 267:2013, 8.4.4.1, vorsichtig gemittelte Werte über "
        "die Schichten, die der Bruch erfasst."):
        (
            "Il terreno è omogeneo fino a H_Gl sotto [Fundamentsohle:il], come presuppone il libro"
            " (Kap. 9.2.10). In presenza di strati, SIA 267:2013, 8.4.4.1, ammette valori mediati "
            "con prudenza sugli strati interessati [Bruch:dal]."),
    (
        "Der Grundwasserspiegel liegt im Gleitkörper (T < H). Das Kapitel verlangt dafür eine "
        "Stabilitätsberechnung; gerechnet wird mit γ' wie in Lage 2, auf der sicheren Seite."):
        (
            "[Grundwasserspiegel:Il] si trova [Gleitkörper:nel] (T < H). Il capitolo richiede per "
            "questo [Berechnung:un] di stabilità; si calcola con γ' come nel caso 2, a favore di "
            "sicurezza."),
    "Einwirkung normal zur Sohle": "[Einwirkung:Sg] normale [Fundamentsohle:al]",
    "Erfüllungsgrad Setzung": "[Erfüllungsgrad:Sg] [Setzung:del]",
    "Erfüllungsgrad {self.THEMA}": "[Erfüllungsgrad:Sg] {self.THEMA}",
    "Erstbelastung": "Primo [Last:sg]",
    "Gelände und Grundwasser": "Terreno e [Grundwasser:sg]",
    "Geländeneigung": "Pendenza del terreno",
    "Gewicht Gleitkörper": "Peso [Gleitkörper:del]",
    "Gleiten – {k.name}": "[Gleiten:Sg] – {k.name}",
    "Gleitwiderstand": "[Widerstand:Sg] allo [Gleiten:sg]",
    "Grundbruch – {k.name}": "[Grundbruch:Sg] – {k.name}",
    "Grundwasser": "[Grundwasser:Sg]",
    "Grundwasser im Gleitkörper, unter der Sohle":
        "[Grundwasser:Sg] [Gleitkörper:nel], sotto [Fundamentsohle:il]",
    "Grundwasser ohne Einfluss: undrainiert, totale Spannungen":
        "[Grundwasser:Sg] senza influenza: non drenato, [Spannung:pl] totali",
    "Grösste Dicke einer Teilschicht": "Spessore massimo di uno strato parziale",
    (
        "Ist die Klammer eines Lastneigungsfaktors kleiner als null, gilt null: die Last ist so "
        "stark geneigt, dass die Auflast oder das Gewicht des Gleitkörpers nichts mehr trägt."):
        (
            "Se la parentesi di un fattore di inclinazione [Last:del] è minore di zero, vale zero:"
            " [Last:il] è così inclinato che [Auflast:il] o il peso [Gleitkörper:del] non porta "
            "più nulla."),
    "Kap. 8.10, Bild 8.15": "Kap. 8.10, figura 8.15",
    "Kohäsion": "[Kohäsion:Sg]",
    "Kohäsion, Bemessungswert": "[Kohäsion:Sg], [Bemessungswert:sg]",
    "Kohäsion, charakteristisch": "[Kohäsion:Sg], caratteristica",
    "Lage 1: Grundwasser über der Sohle": "Caso 1: [Grundwasser:sg] sopra [Fundamentsohle:il]",
    "Lage 2: Grundwasser auf Höhe der Sohle":
        "Caso 2: [Grundwasser:sg] al livello [Fundamentsohle:del]",
    "Lage 3: Grundwasser tiefer als der Gleitkörper":
        "Caso 3: [Grundwasser:sg] più in basso [Gleitkörper:del]",
    "Länge des Fundaments": "Lunghezza [Fundament:del]",
    "Mitte": "Centro",
    "Neigung der Sohle": "Inclinazione [Fundamentsohle:del]",
    "Neigung des Geländes": "Inclinazione del terreno",
    "Oberkante Terrain bis Unterkante Fundament":
        "Dalla quota del terreno all’intradosso [Fundament:del]",
    "Partialfaktor": "[Partialfaktor:Sg]",
    "Pressung aus Erstbelastung": "Pressione da primo [Last:sg]",
    "Pressung aus Wiederbelastung": "Pressione da ricarico",
    "Pressung in der Sohle": "Pressione [Fundamentsohle:sul]",
    "Punkt K": "Punto K",
    "Raumlast Boden": "[Raumlast:Sg] del terreno",
    "Raumlast des Bodens unter Auftrieb": "[Raumlast:Sg] del terreno immerso",
    "Raumlast des Bodens, ohne Partialfaktor":
        "[Raumlast:Sg] del terreno, senza [Partialfaktor:sg]",
    "Raumlast des Grundwassers": "[Raumlast:Sg] [Grundwasser:del]",
    "Reibung der Sohle": "Attrito [Fundamentsohle:sul]",
    "Reibungswinkel": "[Reibungswinkel:Sg]",
    "Reibungswinkel, Bemessungswert": "[Reibungswinkel:Sg], [Bemessungswert:sg]",
    "Reibungswinkel, charakteristisch": "[Reibungswinkel:Sg], caratteristico",
    "Scherfestigkeit": "[Scherfestigkeit:Sg]",
    "Seitliche Auflast": "[Auflast:Sg] laterale",
    "Setzung – {fundament.name}": "[Setzung:Sg] – {fundament.name}",
    "Sohlneigung": "Inclinazione della base",
    "Sohlreibung": "Attrito alla base",
    "Sohlreibungswinkel im Verhältnis zum Reibungswinkel, δ_k/φ'_k":
        "Attrito alla base rispetto [Reibungswinkel:al], δ_k/φ'_k",
    "Teilschichten": "Strati parziali",
    "Teilschichten höchstens": "Strati parziali al massimo",
    "Tiefe der Sohle": "Profondità [Fundamentsohle:del]",
    "Tiefe der Sohle unter Terrain": "Profondità [Fundamentsohle:del] sotto il terreno",
    "Tiefe des höchsten Grundwasserspiegels unter Terrain":
        "Profondità [Grundwasserspiegel:del] più alto sotto il terreno",
    "Totale Spannungen, mit der undrainierten Scherfestigkeit s_u,k":
        "[Spannung:Pl] totali, con [Scherfestigkeit:il] non drenata s_u,k",
    "Tragfähigkeitsfaktoren": "[Tragfähigkeitsfaktor:Pl]",
    "Undrainierte Scherfestigkeit, Bemessungswert":
        "[Scherfestigkeit:Sg] non drenata, [Bemessungswert:sg]",
    "Undrainierte Scherfestigkeit, charakteristisch":
        "[Scherfestigkeit:Sg] non drenata, caratteristica",
    "Widerstandsbeiwert des Grundbruchs und des Gleitens":
        "[Widerstandsbeiwert:Sg] per [Grundbruch:il] e [Gleiten:il]",
    "Wiederbelastung": "Ricarico",
    "Wirksame Spannungen, mit dem Reibungswinkel φ'_k und der Kohäsion c'_k":
        "[Spannung:Pl] efficaci, con [Reibungswinkel:il] φ'_k e [Kohäsion:il] c'_k",
    "Zulässige Setzung": "[Setzung:Sg] ammissibile",
    "Zulässige Setzung, je Bauwerk festzulegen":
        "[Setzung:Sg] ammissibile, da stabilire per ogni [Bauwerk:sg]",
    "auf beiden Seiten mindestens über L_Gl; sie wirkt günstig":
        "su entrambi i lati almeno su L_Gl; agisce in modo favorevole",
    (
        "b_γ mit tan φ wie in Tabelle 9.2.18 – im Text des Kapitels steht tan α; die Tabelle und "
        "die Formel für b_q rechnen mit tan φ."):
        (
            "b_γ con tan φ come nella tabella 9.2.18 – il testo del capitolo riporta tan α; la "
            "tabella e la formula di b_q usano tan φ."),
    "bis zu der Spannung, die der Boden schon getragen hat":
        "fino [Spannung:al] che il terreno ha già sopportato",
    "der Mitte": "del centro",
    "die kürzere Seite": "il lato corto",
    "jede Schicht wird in gleich dicke Teilschichten geteilt":
        "ogni strato è suddiviso in strati parziali di uguale spessore",
    "positiv, wenn das Gelände auf der Seite von T abfällt":
        "positivo se il terreno scende dal lato di T",
    "positiv, wenn die Sohle in Richtung von T ansteigt":
        "positivo se [Fundamentsohle:il] sale in direzione di T",
    "schlaff – Mitte": "flessibile – centro",
    "starr – Punkt K": "rigida – punto K",
    "was darüber hinausgeht und den Boden zum ersten Mal belastet":
        "ciò che va oltre e costituisce un primo [Last:sg] del terreno",
    "M_E-Wert der #, Erstbelastung": "Valore M_E di #, primo [Last:sg]",
    "M_E-Wert der #, Wiederbelastung": "Valore M_E di #, ricarico",
    (
        "T_Ed > s_u · b · L: die Last ist zu stark geneigt, der Lastneigungsfaktor ist nicht "
        "bestimmt – kein Grundbruchwiderstand."):
        (
            "T_Ed > s_u · b · L: [Last:il] è troppo inclinato, il fattore d’inclinazione "
            "[Last:del] non è definito – [Widerstand:nessun] [Grundbruch:al]."),
    (
        "teilt den Grundbruch- und den Gleitwiderstand; in der Regel 1.0 bis 1.2, 1.0 nur bei "
        "bewährten, zuverlässigen Verfahren"):
        (
            "divide [Widerstand:i] [Grundbruch:al] e [Gleiten:al]; di regola da 1.0 a 1.2, 1.0 "
            "solo per [Verfahren:pl] collaudati e affidabili"),
    "schlaff, Mitte": "flessibile, centro",
    "starr, Punkt K": "rigida, punto K",
    "Grundbruch: {name}": "[Grundbruch:Sg]: {name}",
    "Setzung: {name}": "[Setzung:Sg]: {name}",
}
