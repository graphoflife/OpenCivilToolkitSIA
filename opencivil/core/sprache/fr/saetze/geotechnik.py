# Die Sätze aus opencivil/geotechnik/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "1 bei rauer Sohle mit dem Bruch im Boden, ½ bis ⅔ bei glatter mit dem Bruch in der Fuge; "
        "δ_k höchstens 35°"):
        (
            "1 pour une base rugueuse avec [Bruch:sg] dans [Boden:le], ½ à ⅔ pour une base lisse avec "
            "[Bruch:sg] dans le joint ; δ_k au plus 35°"),
    "Abstand {wer} von der Ecke, längs {laengs}": "Distance {wer} à [Ecke:le], le long de {laengs}",
    "Angaben zum Fundament": "Données [Fundament:du]",
    "Auflast neben dem Fundament": "[Auflast:Sg] à côté [Fundament:du]",
    "Boden": "[Boden:Sg]",
    "Breite des Fundaments": "Largeur [Fundament:du]",
    "Dauernde Auflast neben dem Fundament": "[Auflast:Sg] permanente à côté [Fundament:du]",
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
    "Raumlast des Bodens unter Auftrieb": "[Raumlast:Sg] [Boden:du] déjaugé",
    "Raumlast des Bodens, ohne Partialfaktor": "[Raumlast:Sg] [Boden:du], sans [Partialfaktor:sg]",
    "Raumlast des Grundwassers": "[Raumlast:Sg] [Grundwasser:du]",
    "Reibung der Sohle": "Frottement à [Fundamentsohle:le]",
    "Reibungswinkel, Bemessungswert": "[Reibungswinkel:Sg], [Bemessungswert:sg]",
    "Reibungswinkel, charakteristisch": "[Reibungswinkel:Sg], caractéristique",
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
        "jusqu’à [Spannung:le] que [Boden:le] a déjà supportée",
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
        "ce qui va au-delà et sollicite [Boden:le] pour la première fois",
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
    "Formfaktor der Kohäsion": "Facteur de forme [Kohäsion:du]",
    "Formfaktor der seitlichen Auflast": "Facteur de forme [Auflast:du] latérale",
    "Formfaktor des Gleitkörpergewichts": "Facteur de forme du poids [Gleitkörper:du]",
    "Formfaktor, undrainiert": "Facteur de forme, non drainé",
    "Tiefenfaktor der Kohäsion": "Facteur de profondeur [Kohäsion:du]",
    "Tiefenfaktor der seitlichen Auflast": "Facteur de profondeur [Auflast:du] latérale",
    "Tiefenfaktor des Gleitkörpergewichts": "Facteur de profondeur du poids [Gleitkörper:du]",
    "Tiefenfaktor, undrainiert": "Facteur de profondeur, non drainé",
    "Geländeneigungsfaktor der Kohäsion": "Facteur d’inclinaison du terrain [Kohäsion:du]",
    "Geländeneigungsfaktor, undrainiert": "Facteur d’inclinaison du terrain, non drainé",
    "Sohlneigungsfaktor der Kohäsion": "Facteur d’inclinaison de la base [Kohäsion:du]",
    "Sohlneigungsfaktor der seitlichen Auflast":
        "Facteur d’inclinaison de la base [Auflast:du] latérale",
    "Sohlneigungsfaktor des Gleitkörpergewichts":
        "Facteur d’inclinaison de la base du poids [Gleitkörper:du]",
    "Sohlneigungsfaktor, undrainiert": "Facteur d’inclinaison de la base, non drainé",
    "Lastneigungsfaktor der Kohäsion": "Facteur d’inclinaison [Last:de] [Kohäsion:du]",
    "Lastneigungsfaktor der seitlichen Auflast":
        "Facteur d’inclinaison [Last:de] [Auflast:du] latérale",
    "Lastneigungsfaktor des Gleitkörpergewichts":
        "Facteur d’inclinaison [Last:de] du poids [Gleitkörper:du]",
    "Lastneigungsfaktor, undrainiert": "Facteur d’inclinaison [Last:de], non drainé",
    "Tragfähigkeitsfaktor der Kohäsion": "[Tragfähigkeitsfaktor:Sg] [Kohäsion:du]",
    "Tragfähigkeitsfaktor der seitlichen Auflast":
        "[Tragfähigkeitsfaktor:Sg] [Auflast:du] latérale",
    "Tragfähigkeitsfaktor des Gleitkörpergewichts":
        "[Tragfähigkeitsfaktor:Sg] du poids [Gleitkörper:du]",
    "Tiefenfaktor, undrainiert, t < b": "Facteur de profondeur, non drainé, t < b",
    "Tiefenfaktor, undrainiert, t ≥ b": "Facteur de profondeur, non drainé, t ≥ b",
    "Geländeneigungsfaktor der Auflast und des Gleitkörpers":
        "Facteur d’inclinaison du terrain [Auflast:du] et [Gleitkörper:du]",
    "Abstand des Grundwassers unter der Sohle":
        "Distance [Grundwasser:du] sous [Fundamentsohle:le]",
    "Abstand des Grundwasserspiegels unter der Sohle":
        "Distance [Grundwasserspiegel:du] sous [Fundamentsohle:le]",
    (
        "Am Fuss der untersten Schicht, z = {z} m unter der Sohle, kommt noch J = {J} der Pressung"
        " an; darunter gilt der Baugrund als unzusammendrückbar ({kap})."):
        (
            "Au pied de la couche la plus basse, z = {z} m sous [Fundamentsohle:le], il parvient "
            "encore J = {J} de la pression ; en dessous, [Baugrund:le] est considéré comme "
            "incompressible ({kap})."),
    (
        "Die Kohäsion zählt in der Sohlfuge nicht: SIA 267:2013, 8.4.1.2, lässt sie nur zu, wo "
        "sicher ist, dass sie dauerhaft bleibt."):
        (
            "[Kohäsion:Le] ne compte pas dans le joint de la base : SIA 267:2013, 8.4.1.2, ne "
            "l’admet que là où il est certain qu’elle subsiste durablement."),
    (
        "Die Kraft T in der Sohle muss die Sohlfuge aufnehmen: drainiert durch Reibung zwischen "
        "Fundament und Boden, undrainiert durch die Scherfestigkeit des Bodens. Ein Erdwiderstand "
        "vor dem Fundament wird nicht angesetzt."):
        (
            "Le joint de la base doit reprendre la force T sur [Fundamentsohle:le] : en conditions"
            " drainées par frottement entre [Fundament:le] et [Boden:le], en conditions non drainées "
            "par [Scherfestigkeit:le] [Boden:du]. [Erdwiderstand:Le] devant [Fundament:le] n’est pas "
            "prise en compte."),
    "Die Setzung braucht mindestens eine Schicht.": "[Setzung:Le] nécessite au moins une couche.",
    (
        "Einflussfaktor nach Boussinesq in der Tiefe z: die vier Rechtecke, die sich im Punkt "
        "treffen"):
        (
            "Facteur d’influence selon Boussinesq à la profondeur z : les quatre rectangles qui se"
            " rejoignent au point"),
    "Einflussfaktor unter dem Punkt K": "Facteur d’influence sous le point K",
    "Einflussfaktor unter der Mitte": "Facteur d’influence sous le centre",
    "Einwirkung in der Sohle": "[Einwirkung:Sg] sur [Fundamentsohle:le]",
    "Erweiterte Tragfähigkeitsformel": "Formule de capacité portante étendue",
    "Form, Tiefe, Gelände und Sohle": "Forme, profondeur, terrain et base",
    "Für das Gleitkörpergewicht gilt derselbe Faktor: g_γ = g_q.":
        "Le même facteur s’applique au poids [Gleitkörper:du] : g_γ = g_q.",
    "Gleitkörper und Grundwasser": "[Gleitkörper:Sg] et [Grundwasser:sg]",
    "Gleitwiderstand, undrainiert": "[Widerstand:Sg] au [Gleiten:sg], non drainé",
    "Grundbruchwiderstand": "[Widerstand:Sg] à [Grundbruch:le]",
    (
        "Jede Schicht in gleich dicke Teilschichten von höchstens Δz_max = {dz} m; J an Ober- und "
        "Unterkante, gemittelt ({kap}). z ab der Sohle."):
        (
            "Chaque couche en sous-couches d’égale épaisseur d’au plus Δz_max = {dz} m ; J aux "
            "limites supérieure et inférieure, moyenné ({kap}). z à partir de [Fundamentsohle:le]."),
    "Lage des Punktes längs {laengs}": "Position du point le long de {laengs}",
    "Neigung der Last": "Inclinaison de [Last:le]",
    "Raumlast im Gleitkörper": "[Raumlast:Sg] dans [Gleitkörper:le]",
    "Raumlast im Gleitkörper, unter Wasser": "[Raumlast:Sg] dans [Gleitkörper:le], sous l’eau",
    "Raumlast im Gleitkörper, über dem Wasser":
        "[Raumlast:Sg] dans [Gleitkörper:le], au-dessus de l’eau",
    "Reichweite des Gleitkörpers": "Étendue [Gleitkörper:du]",
    "Reichweite des Gleitkörpers neben dem Fundament":
        "Étendue [Gleitkörper:du] à côté [Fundament:du]",
    "Setzung aus Erstbelastung": "[Setzung:Sg] dû au premier chargement",
    "Setzung aus Wiederbelastung": "[Setzung:Sg] dû au rechargement",
    "Setzung einer Teilschicht": "[Setzung:Sg] d’une sous-couche",
    "Setzung gegen zulässige Setzung": "[Setzung:Sg] face au [Setzung:sg] admissible",
    "Setzung je Schicht": "[Setzung:Sg] par couche",
    "Setzung je Teilschicht": "[Setzung:Sg] par sous-couche",
    "Tiefe des Gleitkörpers": "Profondeur [Gleitkörper:du]",
    "Tiefe des Gleitkörpers unter der Sohle":
        "Profondeur [Gleitkörper:du] sous [Fundamentsohle:le]",
    "Tragfähigkeitsformel undrainiert": "Formule de capacité portante, non drainé",
    (
        "Unter der Last drückt sich das Korngerüst des Bodens zusammen. Je Teilschicht zählt die "
        "Zusatzspannung, die von der Pressung in der Sohle in ihrer Tiefe noch ankommt, und der "
        "M_E-Wert ihrer Schicht: was den Boden nur wieder so stark belastet, wie er schon einmal "
        "belastet war, mit dem Modul der Wiederbelastung M'_E, was darüber hinausgeht, mit dem der"
        " Erstbelastung M_E. Unter der untersten Schicht gilt der Baugrund als unzusammendrückbar."):
        (
            "Sous [Last:le], le squelette granulaire [Boden:du] se comprime. Pour chaque sous-couche "
            "comptent [Spannung:le] supplémentaire qui parvient encore à sa profondeur depuis la "
            "pression sur [Fundamentsohle:le], et la valeur M_E de sa couche : ce qui ne recharge "
            "[Boden:le] que jusqu’au niveau qu’il a déjà supporté, avec le module de rechargement "
            "M'_E ; ce qui va au-delà, avec celui du premier chargement M_E. Sous la couche la "
            "plus basse, [Baugrund:le] est considéré comme incompressible."),
    (
        "Unter der Sohle bildet sich beim Grundbruch ein Gleitkörper, der den Boden seitlich "
        "hinaus und nach oben drückt. Die erweiterte Tragfähigkeitsformel setzt seinen Widerstand "
        "aus drei Teilen zusammen: der Kohäsion, der seitlichen Auflast neben dem Fundament und "
        "dem Gewicht des Gleitkörpers – je mit einem Tragfähigkeitsfaktor und den Korrekturen für "
        "Form, Tiefe, Lastneigung, Geländeneigung und Sohlneigung."):
        (
            "Lors [Grundbruch:du], [Gleitkörper:un] se forme sous [Fundamentsohle:le] et repousse "
            "[Boden:le] latéralement et vers le haut. La formule de capacité portante étendue compose "
            "sa [Widerstand:sg] de trois parties : [Kohäsion:le], [Auflast:le] latérale à côté "
            "[Fundament:du] et le poids [Gleitkörper:du] – chacune avec [Tragfähigkeitsfaktor:un] "
            "et les corrections de forme, de profondeur, d’inclinaison [Last:de], d’inclinaison du"
            " terrain et d’inclinaison de la base."),
    (
        "Wird ein gesättigter Ton schnell belastet, kann das Porenwasser nicht entweichen: es gilt"
        " φ = 0, und an die Stelle der Kohäsion tritt die undrainierte Scherfestigkeit s_u. Die "
        "Korrekturen stehen dann nicht als Faktoren, sondern als Summanden in der Klammer."):
        (
            "Si une argile saturée est chargée rapidement, l’eau interstitielle ne peut pas "
            "s’échapper : φ = 0, et [Scherfestigkeit:le] non drainée s_u remplace [Kohäsion:le]. "
            "Les corrections ne figurent alors pas comme facteurs, mais comme termes de la somme "
            "entre parenthèses."),
    "des Punktes K": "du point K",
    (
        "γ_R = 1.0: SIA 267:2013 lässt das nur bei bewährten, zuverlässigen Verfahren zu "
        "(8.5.2.1), sonst gilt bis 1.2. Die Tragfähigkeitsformel nennt das Buch eine Näherung "
        "(Kap. 9.2.9)."):
        (
            "γ_R = 1.0 : SIA 267:2013 ne l’admet que pour [Verfahren:des] éprouvées et fiables "
            "(8.5.2.1) ; sinon, jusqu’à 1.2. Le livre qualifie la formule de capacité portante "
            "d’approximation (chap. 9.2.9)."),
    (
        "σ_f ist negativ: die Formel gibt keinen Widerstand, N_Rd ist null (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "σ_f est négatif : la formule ne donne [Widerstand:aucun], N_Rd est nul (par défaut, "
            "non vérifié dans [Norm:le])."),
    "Bruchspannung in der Sohle": "[Spannung:Sg] de [Bruch:sg] sur [Fundamentsohle:le]",
    "Bruchspannung in der Sohle, undrainiert":
        "[Spannung:Sg] de [Bruch:sg] sur [Fundamentsohle:le], non drainé",
    "Der Nachweis «{thema}» braucht mindestens eine Kombination.":
        "[Nachweis:Le] « {thema} » nécessite au moins une combinaison.",
    "Raumlast des Grundwassers, «{name}»": "[Raumlast:Sg] [Grundwasser:du], « {name} »",
    "Schlaffes Fundament: gerechnet wird unter der Mitte, wo die Setzungsmulde am tiefsten ist.":
        (
            "[Fundament:Sg] souple : on calcule sous le centre, là où la cuvette de [Setzung:sg] "
            "est la plus profonde."),
    "Sohlreibungswinkel, Bemessungswert": "Frottement à la base, [Bemessungswert:sg]",
    (
        "Starres Fundament: gerechnet wird im kennzeichnenden Punkt K – dort setzt sich die "
        "schlaffe Last so stark, wie sich das starre Fundament im Mittel setzt."):
        (
            "[Fundament:Sg] rigide : on calcule au point caractéristique K – là, [Last:le] souple "
            "tasse autant que [Fundament:le] rigide tasse en moyenne."),
    "Winkel der Einbindetiefe": "Mesure angulaire de [Einbindetiefe:le]",
    "Winkel der Einbindetiefe, in Grad": "Mesure angulaire de [Einbindetiefe:le], en degrés",
    "Sohlreibungswinkel, charakteristisch": "Frottement à la base, [charakteristischer Wert:sg]",
    "Überlagerung auf Höhe der Sohle":
        "Poids des terres sus-jacentes au niveau de [Fundamentsohle:le]",
    "Überlagerung auf Höhe der Sohle, Grundwasser tiefer":
        (
            "Poids des terres sus-jacentes au niveau de [Fundamentsohle:le], [Grundwasser:sg] plus"
            " profonde"),
    "Überlagerung auf Höhe der Sohle, totale Spannung":
        "Poids des terres sus-jacentes au niveau de [Fundamentsohle:le], [Spannung:sg] totale",
    "Überlagerung auf Höhe der Sohle, {lage}":
        "Poids des terres sus-jacentes au niveau de [Fundamentsohle:le], {lage}",
    "Schicht {nummer}: {name}": "Couche {nummer} : {name}",
    (
        "Der Boden ist bis H_Gl unter der Sohle einheitlich, wie das Buch es voraussetzt (Kap. "
        "9.2.10). Bei Schichten erlaubt SIA 267:2013, 8.4.4.1, vorsichtig gemittelte Werte über "
        "die Schichten, die der Bruch erfasst."):
        (
            "[Boden:Le] est homogène jusqu’à H_Gl sous [Fundamentsohle:le], comme le suppose le livre "
            "(chap. 9.2.10). En présence de couches, SIA 267:2013, 8.4.4.1, admet des valeurs "
            "moyennées avec prudence sur les couches que touche [Bruch:le]."),
    "drainiert": "drainé",
    "Ausmitte, bezogen auf den Kern": "[Ausmitte:Sg] rapportée [Querschnittskern:au]",
    "Bezogene Ausmitte": "[Ausmitte:Sg] relative",
    "Die Fuge klafft höchstens bis zur Achse":
        "Le joint de la base s’ouvre au plus jusqu’à [Achse:le]",
    "Die Resultierende liegt im Kern": "La résultante se trouve dans [Querschnittskern:le]",
    "Grenzausmitte: die doppelte Kernweite":
        "[Ausmitte:Sg] limite : le double du rayon [Querschnittskern:du]",
    "Grenze nach (39)": "Limite selon (39)",
    "Kernweite": "Rayon [Querschnittskern:du]",
    "Rand des Kerns": "[Rand:Sg] [Querschnittskern:du]",
    "Wirksame Breite": "Largeur efficace",
    (
        "Das Gelände fällt mit β = {beta:.1f}° steiler ab als φ'_k = {phi:.1f}°: der Erdwiderstand"
        " nach Coulomb verlangt β ≥ −φ'_k."):
        (
            "Avec β = {beta:.1f}°, le terrain descend plus fortement que φ'_k = {phi:.1f}° : "
            "[Erdwiderstand:le] selon Coulomb exige β ≥ −φ'_k."),
    (
        "Das Gelände steigt mit β = {beta:.1f}° steiler an als φ'_k = {phi:.1f}°: der "
        "Ruhedruckbeiwert gilt nur für β ≤ φ'_k ({stelle})."):
        (
            "Avec β = {beta:.1f}°, le terrain monte plus fortement que φ'_k = {phi:.1f}° : le "
            "coefficient de [Erddruck:sg] au repos ne vaut que pour β ≤ φ'_k ({stelle})."),
    (
        "Das Gelände steigt mit β = {beta:.1f}° steiler an als φ'_k = {phi:.1f}°: der aktive "
        "Erddruck nach Coulomb verlangt β ≤ φ'_k."):
        (
            "Avec β = {beta:.1f}°, le terrain monte plus fortement que φ'_k = {phi:.1f}° : "
            "[Erddruck:le] active selon Coulomb exige β ≤ φ'_k."),
    (
        "Der Wandreibungswinkel δ = {delta:.1f}° ist dem Betrag nach grösser als φ'_k / 2 = "
        "{halb:.1f}°: mit ebener Gleitfläche überschätzt Coulomb dann den Erdwiderstand ({kap})."):
        (
            "Le frottement de [Wand:sg] δ = {delta:.1f}° dépasse en valeur absolue φ'_k / 2 = "
            "{halb:.1f}° : avec [Gleitfläche:un] plane, Coulomb surestime alors [Erdwiderstand:le]"
            " ({kap})."),
    (
        "Eine Wand mit α = {alpha:.1f}° liegt flach – ihre Neigung gegen die Lotrechte muss unter "
        "90° bleiben."):
        (
            "[Wand:Un] avec α = {alpha:.1f}° est couchée – son inclinaison sur la verticale doit "
            "rester sous 90°."),
    (
        "Mit α = {alpha:.1f}° und β = {beta:.1f}° schliessen Wand und Gelände keinen Keil ein – α "
        "+ β muss zwischen −90° und 90° liegen."):
        (
            "Avec α = {alpha:.1f}° et β = {beta:.1f}°, [Wand:le] et le terrain n’enferment aucun "
            "coin – α + β doit se situer entre −90° et 90°."),
    (
        "Mit δ = {delta:.1f}° und α = {alpha:.1f}° wirkt der Erddruck nicht gegen die Wand – |δ − "
        "α| muss unter 90° bleiben."):
        (
            "Avec δ = {delta:.1f}° et α = {alpha:.1f}°, [Erddruck:le] n’agit pas contre [Wand:le] "
            "– |δ − α| doit rester sous 90°."),
    (
        "Mit φ'_k = {phi:.1f}°, δ = {delta:.1f}°, α = {alpha:.1f}° und β = {beta:.1f}° gibt "
        "Coulomb keinen endlichen Erdwiderstand."):
        (
            "Avec φ'_k = {phi:.1f}°, δ = {delta:.1f}°, α = {alpha:.1f}° et β = {beta:.1f}°, "
            "Coulomb ne donne [Erdwiderstand:aucun] finie."),
    "Raumlast des Bodens unter dem Grundwasser, gesättigt":
        "[Raumlast:Sg] [Boden:du] sous [Grundwasser:le], saturé",
    "der Boden «{name}» hat keine undrainierte Scherfestigkeit s_u,k":
        "[Boden:le] « {name} » n’a pas de [Scherfestigkeit:sg] non drainée s_u,k",
    (
        "der Boden «{name}» hat keinen Reibungswinkel φ'_k; ohne Reibung undrainiert rechnen, mit "
        "s_u,k"):
        (
            "[Boden:le] « {name} » n’a pas [Reibungswinkel:de] φ'_k ; sans frottement, calculer en"
            " non drainé, avec s_u,k"),
    "der Boden «{name}» hat weder Reibungswinkel φ'_k noch Kohäsion c'_k":
        "[Boden:le] « {name} » n’a ni [Reibungswinkel:sg] φ'_k ni [Kohäsion:sg] c'_k",
    "die Kohäsion zählt nur, wo sie dauerhaft wirkt ({stelle})":
        "[Kohäsion:le] ne compte que là où elle agit durablement ({stelle})",
    "{was}, «{boden}»": "{was}, « {boden} »",
    "Abstand {wer} vom Rand": "Distance {wer} [Rand:au]",
    (
        "Allgemeines Abscheren. Unter Einzel- und Streifenfundamenten, schlaffen Platten und "
        "Bauwerken ohne genügende Steifigkeit rät das Buch, örtliches Abscheren anzunehmen oder "
        "mit einer Breite von etwa b/2 zu rechnen: der Boden kann dort auf beiden Seiten zugleich "
        "brechen ({stelle})."):
        (
            "[Schub:Sg] généralisé. Sous les semelles isolées et filantes, [Platte:les] souples et"
            " [Bauwerk:les] sans [Steifigkeit:sg] suffisante, le livre conseille d’admettre un "
            "[Schub:sg] local ou de calculer avec une largeur d’environ b/2 : [Boden:le] peut y "
            "rompre des deux côtés à la fois ({stelle})."),
    "Breite und Länge zählen": "La largeur et la longueur comptent",
    (
        "Die Kombination gilt für Grundbruch, Gleiten und Kippen zugleich. Fürs Kippen gehört sie "
        "nach Typ 1 gebildet ({stelle}): mit Werten nach Typ 2, etwa N mit 1.35·G, wäre die "
        "haltende Normalkraft zu gross."):
        (
            "La combinaison vaut à la fois pour [Grundbruch:le], [Gleiten:le] et le basculement. "
            "Pour le basculement, elle doit être formée selon le type 1 ({stelle}) : avec des "
            "valeurs selon le type 2, par exemple N avec 1.35·G, [Normalkraft:le] stabilisant "
            "serait trop grand."),
    (
        "Die Resultierende liegt ausserhalb der Sohle: es bleibt keine wirksame Fläche – kein "
        "Widerstand."):
        (
            "La résultante se trouve hors de [Fundamentsohle:le] : il ne reste aucune surface "
            "efficace – [Widerstand:aucun]."),
    (
        "Einflussfaktor des Streifens: die Eckformel, wenn die Länge a gegen unendlich geht – je "
        "Seite des Punktes zwei Rechtecke, nach beiden Richtungen längs"):
        (
            "Facteur d’influence de la semelle filante : la formule [Ecke:du] lorsque la longueur "
            "a tend vers l’infini – de chaque côté du point deux rectangles, en long dans les deux"
            " directions"),
    "Jede Kombination steht ausmittig: ihr Formfaktor folgt bei ihr, aus b' und L'.":
        (
            "Chaque combinaison est excentrée : son facteur de forme suit avec elle, à partir de "
            "b' et L'."),
    "Jede Kombination steht ausmittig: ihre Formfaktoren folgen bei ihr, aus b' und L'.":
        (
            "Chaque combinaison est excentrée : ses facteurs de forme suivent avec elle, à partir "
            "de b' et L'."),
    (
        "Kippen ist ein Grenzzustand Typ 1: die Last muss so nahe bei der Mitte der Sohle stehen, "
        "dass die Fuge höchstens bis zur Achse des Fundaments klafft. Ihre Ausmitte ist darum "
        "höchstens die Grenzausmitte, die doppelte Kernweite."):
        (
            "Le basculement est un état limite de type 1 : [Last:le] doit agir si près du centre "
            "[Fundamentsohle:du] que le joint s’ouvre au plus jusqu’à [Achse:le] [Fundament:du]. "
            "Son [Ausmitte:sg] est donc au plus [Ausmitte:le] limite, le double du rayon "
            "[Querschnittskern:du]."),
    "Kippen – {k.name}": "Basculement – {k.name}",
    "L − 2·|e_L| ist kürzer als b − 2·|e_b|: die kürzere Seite gilt als Breite b'.":
        (
            "L − 2·|e_L| est plus court que b − 2·|e_b| : le côté le plus court compte comme "
            "largeur b'."),
    "Moment um die Längsachse, es schiebt die Last quer":
        "[Moment:Sg] autour de [Achse:le] longitudinal ; il déplace [Last:le] transversalement",
    "Moment um die Querachse, es schiebt die Last längs":
        "[Moment:Sg] autour de [Achse:le] transversal ; il déplace [Last:le] longitudinalement",
    "Ohne Moment steht die Last mittig → kein Nachweis.":
        "Sans [Moment:sg], [Last:le] est centrée → pas [Nachweis:de].",
    "Reibungswinkel des Gleitkörpers": "[Reibungswinkel:Sg] [Gleitkörper:du]",
    "Reibungswinkel des Gleitkörpers, ohne den Teil des örtlichen Abscherens":
        "[Reibungswinkel:Sg] [Gleitkörper:du], sans la réduction due au [Schub:sg] local",
    "So lang, dass die Enden nicht zählen: L geht gegen unendlich":
        "Si longue que les extrémités ne comptent pas : L tend vers l’infini",
    "Streifen, je Meter": "Semelle filante, par mètre",
    "Streifen: L geht gegen unendlich und b/L gegen null – der Formfaktor ist null.":
        "Semelle filante : L tend vers l’infini et b/L vers zéro – le facteur de forme est nul.",
    "Streifen: L geht gegen unendlich und b/L gegen null – die Formfaktoren sind 1.":
        (
            "Semelle filante : L tend vers l’infini et b/L vers zéro – les facteurs de forme "
            "valent 1."),
    (
        "T_Ed > s_u · b: die Last ist zu stark geneigt, der Lastneigungsfaktor ist nicht bestimmt "
        "– kein Grundbruchwiderstand."):
        (
            "T_Ed > s_u · b : [Last:le] est trop inclinée, le facteur d’inclinaison [Last:de] "
            "n’est pas défini – [Widerstand:aucun] à [Grundbruch:le]."),
    "Wirksame Länge": "Longueur efficace",
    (
        "Örtliches Abscheren: die Formel rechnet mit φ_eff und c_eff aus 2/3 von φ'_k und c'_k "
        "({stelle})."):
        (
            "[Schub:Sg] local : la formule utilise φ_eff et c_eff issus de 2/3 de φ'_k et c'_k "
            "({stelle})."),
    "Streifen|fundament": "Semelle filante",
    (
        "Den Gleitkörper misst der ganze Reibungswinkel: so ist er grösser, und das Grundwasser "
        "reicht eher in ihn hinein – auf der sicheren Seite (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "[Gleitkörper:Le] est dimensionnée avec [Reibungswinkel:le] entier : elle est ainsi "
            "plus grande, et [Grundwasser:le] y pénètre plus tôt – du côté de la sécurité (par "
            "défaut, non vérifié dans [Norm:le])."),
    (
        "Die Last steht ausmittig: gerechnet wird auf der wirksamen Fläche, auf der sie mittig "
        "steht ({stelle})."):
        (
            "[Last:Le] est excentrée : [Berechnung:le] se fait sur la surface efficace sur "
            "laquelle elle est centrée ({stelle})."),
    "Schlaffer Streifen: gerechnet wird unter der Mitte, wo die Setzungsmulde am tiefsten ist.":
        (
            "Semelle filante souple : [Berechnung:sg] sous le centre, là où la cuvette de "
            "[Setzung:sg] est la plus profonde."),
    (
        "Starrer Streifen: gerechnet wird im kennzeichnenden Punkt K, 0.13 B vom Rand, wie am "
        "Rechteck, dessen Länge gegen unendlich geht."):
        (
            "Semelle filante rigide : [Berechnung:sg] au point caractéristique K, à 0.13 B "
            "[Rand:du], comme pour un rectangle dont la longueur tend vers l’infini."),
    (
        "Steht die Last ausmittig, gilt im Tiefenfaktor und für den Gleitkörper weiter das ganze "
        "b: das Buch sagt nicht, welches. Mit b ist der Tiefenfaktor kleiner und der Gleitkörper "
        "grösser, so dass das Grundwasser eher in ihn reicht – beides auf der sicheren Seite (nach"
        " Vorgabe, nicht nachgeschlagen)."):
        (
            "Si [Last:le] est excentrée, le b entier continue de valoir dans le facteur de "
            "profondeur et pour [Gleitkörper:le] : le livre ne dit pas lequel. Avec b, le facteur "
            "de profondeur est plus petit et [Gleitkörper:le] plus grande, de sorte que "
            "[Grundwasser:le] y pénètre plus tôt – les deux du côté de la sécurité (par défaut, "
            "non vérifié dans [Norm:le])."),
    (
        "Steht die Last ausmittig, gilt im Tiefenfaktor weiter das ganze b: das Buch sagt nicht, "
        "welches. Mit b ist er kleiner – auf der sicheren Seite (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "Si [Last:le] est excentrée, le b entier continue de valoir dans le facteur de "
            "profondeur : le livre ne dit pas lequel. Avec b, il est plus petit – du côté de la "
            "sécurité (par défaut, non vérifié dans [Norm:le])."),
    "Ausmitte der Last an der Sohle": "[Ausmitte:Sg] [Last:de] à [Fundamentsohle:le]",
    (
        "Der Gleitkörper reicht bis H_Gl = {H:.2f} m unter die Sohle, in den Boden «{name}», der "
        "{tiefe:.2f} m unter ihr beginnt. Gerechnet ist allein mit dem Boden unter der Sohle (nach"
        " Vorgabe, nicht nachgeschlagen): ist der andere weicher, liegt das auf der unsicheren "
        "Seite."):
        (
            "[Gleitkörper:Le] atteint H_Gl = {H:.2f} m sous [Fundamentsohle:le], dans [Boden:le] "
            "« {name} », qui commence {tiefe:.2f} m sous elle. On calcule uniquement avec "
            "[Boden:le] sous [Fundamentsohle:le] (par défaut, non vérifié dans [Norm:le]) : si "
            "l’autre est plus mou, on est du côté de l’insécurité."),
    (
        "Der Reibungswinkel liegt mit {phi}° so nahe bei 90°, dass die Formeln keine brauchbare "
        "Zahl mehr geben – φ'_k und γ_φ prüfen."):
        (
            "Avec {phi}°, [Reibungswinkel:le] est si proche de 90° que les formules ne donnent "
            "plus de nombre utilisable – vérifier φ'_k et γ_φ."),
}
