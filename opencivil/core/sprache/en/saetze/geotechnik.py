# Die Sätze aus opencivil/geotechnik/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "1 bei rauer Sohle mit dem Bruch im Boden, ½ bis ⅔ bei glatter mit dem Bruch in der Fuge; "
        "δ_k höchstens 35°"):
        (
            "1 for a rough base with [Bruch:sg] in the [Boden:sg], ½ to ⅔ for a smooth one with "
            "[Bruch:sg] in the joint; δ_k at most 35°"),
    "Abstand {wer} von der Ecke, längs {laengs}":
        "Distance {wer} from the [Ecke:sg], along {laengs}",
    "Angaben zum Fundament": "[Fundament:Sg] data",
    "Auflast neben dem Fundament": "[Auflast:Sg] beside the [Fundament:sg]",
    "Boden": "[Boden:Sg]",
    "Breite des Fundaments": "Width of the [Fundament:sg]",
    "Dauernde Auflast neben dem Fundament": "Permanent [Auflast:sg] beside the [Fundament:sg]",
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
    "Raumlast des Bodens unter Auftrieb": "[Raumlast:Sg] of the [Boden:sg] under buoyancy",
    "Raumlast des Bodens, ohne Partialfaktor":
        "[Raumlast:Sg] of the [Boden:sg], without [Partialfaktor:sg]",
    "Raumlast des Grundwassers": "[Raumlast:Sg] of the [Grundwasser:sg]",
    "Reibung der Sohle": "Friction at the [Fundamentsohle:sg]",
    "Reibungswinkel, Bemessungswert": "[Reibungswinkel:Sg], [Bemessungswert:sg]",
    "Reibungswinkel, charakteristisch": "[Reibungswinkel:Sg], characteristic",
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
        "up to the [Spannung:sg] the [Boden:sg] has already carried",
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
        "what goes beyond it and acts on the [Boden:sg] for the first time",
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
    "Formfaktor der Kohäsion": "Shape factor for [Kohäsion:sg]",
    "Formfaktor der seitlichen Auflast": "Shape factor for the lateral [Auflast:sg]",
    "Formfaktor des Gleitkörpergewichts": "Shape factor for the weight of the [Gleitkörper:sg]",
    "Formfaktor, undrainiert": "Shape factor, undrained",
    "Tiefenfaktor der Kohäsion": "Depth factor for [Kohäsion:sg]",
    "Tiefenfaktor der seitlichen Auflast": "Depth factor for the lateral [Auflast:sg]",
    "Tiefenfaktor des Gleitkörpergewichts": "Depth factor for the weight of the [Gleitkörper:sg]",
    "Tiefenfaktor, undrainiert": "Depth factor, undrained",
    "Geländeneigungsfaktor der Kohäsion": "Terrain inclination factor for [Kohäsion:sg]",
    "Geländeneigungsfaktor, undrainiert": "Terrain inclination factor, undrained",
    "Sohlneigungsfaktor der Kohäsion": "Base inclination factor for [Kohäsion:sg]",
    "Sohlneigungsfaktor der seitlichen Auflast":
        "Base inclination factor for the lateral [Auflast:sg]",
    "Sohlneigungsfaktor des Gleitkörpergewichts":
        "Base inclination factor for the weight of the [Gleitkörper:sg]",
    "Sohlneigungsfaktor, undrainiert": "Base inclination factor, undrained",
    "Lastneigungsfaktor der Kohäsion": "[Last:Sg] inclination factor for [Kohäsion:sg]",
    "Lastneigungsfaktor der seitlichen Auflast":
        "[Last:Sg] inclination factor for the lateral [Auflast:sg]",
    "Lastneigungsfaktor des Gleitkörpergewichts":
        "[Last:Sg] inclination factor for the weight of the [Gleitkörper:sg]",
    "Lastneigungsfaktor, undrainiert": "[Last:Sg] inclination factor, undrained",
    "Tragfähigkeitsfaktor der Kohäsion": "[Tragfähigkeitsfaktor:Sg] for [Kohäsion:sg]",
    "Tragfähigkeitsfaktor der seitlichen Auflast":
        "[Tragfähigkeitsfaktor:Sg] for the lateral [Auflast:sg]",
    "Tragfähigkeitsfaktor des Gleitkörpergewichts":
        "[Tragfähigkeitsfaktor:Sg] for the weight of the [Gleitkörper:sg]",
    "Tiefenfaktor, undrainiert, t < b": "Depth factor, undrained, t < b",
    "Tiefenfaktor, undrainiert, t ≥ b": "Depth factor, undrained, t ≥ b",
    "Geländeneigungsfaktor der Auflast und des Gleitkörpers":
        "Terrain inclination factor for the [Auflast:sg] and the [Gleitkörper:sg]",
    "Abstand des Grundwassers unter der Sohle":
        "Distance of the [Grundwasser:sg] below the [Fundamentsohle:sg]",
    "Abstand des Grundwasserspiegels unter der Sohle":
        "Distance of the [Grundwasserspiegel:sg] below the [Fundamentsohle:sg]",
    (
        "Am Fuss der untersten Schicht, z = {z} m unter der Sohle, kommt noch J = {J} der Pressung"
        " an; darunter gilt der Baugrund als unzusammendrückbar ({kap})."):
        (
            "At the bottom of the lowest layer, z = {z} m below the [Fundamentsohle:sg], J = {J} "
            "of the contact pressure still arrives; below that, the [Baugrund:sg] is taken as "
            "incompressible ({kap})."),
    "Der Nachweis «{thema}» braucht mindestens eine Kombination.":
        "The [Nachweis:sg] “{thema}” needs at least one combination.",
    (
        "Die Kohäsion zählt in der Sohlfuge nicht: SIA 267:2013, 8.4.1.2, lässt sie nur zu, wo "
        "sicher ist, dass sie dauerhaft bleibt."):
        (
            "The [Kohäsion:sg] does not count in the base joint: SIA 267:2013, 8.4.1.2, permits it"
            " only where it is certain to remain permanently."),
    (
        "Die Kraft T in der Sohle muss die Sohlfuge aufnehmen: drainiert durch Reibung zwischen "
        "Fundament und Boden, undrainiert durch die Scherfestigkeit des Bodens. Ein Erdwiderstand "
        "vor dem Fundament wird nicht angesetzt."):
        (
            "The base joint must resist the force T at the [Fundamentsohle:sg]: drained through "
            "friction between [Fundament:sg] and [Boden:sg], undrained through the [Scherfestigkeit:sg] "
            "of the [Boden:sg]. No [Erdwiderstand:sg] in front of the [Fundament:sg] is considered."),
    "Die Setzung braucht mindestens eine Schicht.": "The [Setzung:sg] needs at least one layer.",
    (
        "Einflussfaktor nach Boussinesq in der Tiefe z: die vier Rechtecke, die sich im Punkt "
        "treffen"):
        (
            "Influence factor according to Boussinesq at depth z: the four rectangles meeting at "
            "the point"),
    "Einflussfaktor unter dem Punkt K": "Influence factor below point K",
    "Einflussfaktor unter der Mitte": "Influence factor below the centre",
    "Einwirkung in der Sohle": "[Einwirkung:Sg] at the [Fundamentsohle:sg]",
    "Form, Tiefe, Gelände und Sohle": "Shape, depth, terrain and base",
    "Für das Gleitkörpergewicht gilt derselbe Faktor: g_γ = g_q.":
        "The same factor applies to the weight of the [Gleitkörper:sg]: g_γ = g_q.",
    "Gleitkörper und Grundwasser": "[Gleitkörper:Sg] and [Grundwasser:sg]",
    "Gleitwiderstand, undrainiert": "[Gleiten:Sg] [Widerstand:sg], undrained",
    "Grundbruchwiderstand": "[Grundbruch:Sg] [Widerstand:sg]",
    (
        "Jede Schicht in gleich dicke Teilschichten von höchstens Δz_max = {dz} m; J an Ober- und "
        "Unterkante, gemittelt ({kap}). z ab der Sohle."):
        (
            "Each layer in sublayers of equal thickness of at most Δz_max = {dz} m; J at the top "
            "and bottom, averaged ({kap}). z from the [Fundamentsohle:sg]."),
    "Lage des Punktes längs {laengs}": "Position of the point along {laengs}",
    "Neigung der Last": "Inclination of the [Last:sg]",
    "Raumlast des Grundwassers, «{name}»": "[Raumlast:Sg] of the [Grundwasser:sg], “{name}”",
    "Raumlast im Gleitkörper": "[Raumlast:Sg] in the [Gleitkörper:sg]",
    "Raumlast im Gleitkörper, unter Wasser": "[Raumlast:Sg] in the [Gleitkörper:sg], below water",
    "Raumlast im Gleitkörper, über dem Wasser":
        "[Raumlast:Sg] in the [Gleitkörper:sg], above water",
    "Reichweite des Gleitkörpers": "Extent of the [Gleitkörper:sg]",
    "Reichweite des Gleitkörpers neben dem Fundament":
        "Extent of the [Gleitkörper:sg] beside the [Fundament:sg]",
    "Setzung aus Erstbelastung": "[Setzung:Sg] from first loading",
    "Setzung aus Wiederbelastung": "[Setzung:Sg] from reloading",
    "Setzung einer Teilschicht": "[Setzung:Sg] of a sublayer",
    "Setzung gegen zulässige Setzung": "[Setzung:Sg] against admissible [Setzung:sg]",
    "Setzung je Schicht": "[Setzung:Sg] per layer",
    "Setzung je Teilschicht": "[Setzung:Sg] per sublayer",
    "Sohlreibungswinkel, Bemessungswert": "Base friction angle, [Bemessungswert:sg]",
    "Sohlreibungswinkel, charakteristisch": "Base friction angle, characteristic",
    "Tiefe des Gleitkörpers": "Depth of the [Gleitkörper:sg]",
    "Tiefe des Gleitkörpers unter der Sohle":
        "Depth of the [Gleitkörper:sg] below the [Fundamentsohle:sg]",
    (
        "Unter der Last drückt sich das Korngerüst des Bodens zusammen. Je Teilschicht zählt die "
        "Zusatzspannung, die von der Pressung in der Sohle in ihrer Tiefe noch ankommt, und der "
        "M_E-Wert ihrer Schicht: was den Boden nur wieder so stark belastet, wie er schon einmal "
        "belastet war, mit dem Modul der Wiederbelastung M'_E, was darüber hinausgeht, mit dem der"
        " Erstbelastung M_E. Unter der untersten Schicht gilt der Baugrund als unzusammendrückbar."):
        (
            "Under the [Last:sg], the [Boden:sg] skeleton compresses. For each sublayer, what counts is "
            "the additional [Spannung:sg] that still arrives at its depth from the contact "
            "pressure at the [Fundamentsohle:sg], and the M_E value of its layer: whatever only "
            "reloads the [Boden:sg] to the level it has already carried, with the reloading modulus "
            "M'_E; whatever goes beyond that, with the first-loading modulus M_E. Below the lowest"
            " layer, the [Baugrund:sg] is taken as incompressible."),
    "Winkel der Einbindetiefe": "Angle of the [Einbindetiefe:sg]",
    "Winkel der Einbindetiefe, in Grad": "Angle of the [Einbindetiefe:sg], in degrees",
    (
        "Wird ein gesättigter Ton schnell belastet, kann das Porenwasser nicht entweichen: es gilt"
        " φ = 0, und an die Stelle der Kohäsion tritt die undrainierte Scherfestigkeit s_u. Die "
        "Korrekturen stehen dann nicht als Faktoren, sondern als Summanden in der Klammer."):
        (
            "If a saturated clay is loaded quickly, the pore water cannot escape: φ = 0 applies, "
            "and the undrained [Scherfestigkeit:sg] s_u takes the place of the [Kohäsion:sg]. The "
            "corrections then appear not as factors but as summands in the bracket."),
    "des Punktes K": "of point K",
    "Überlagerung auf Höhe der Sohle": "Overburden at the level of the [Fundamentsohle:sg]",
    "Überlagerung auf Höhe der Sohle, Grundwasser tiefer":
        "Overburden at the level of the [Fundamentsohle:sg], [Grundwasser:sg] deeper",
    "Überlagerung auf Höhe der Sohle, totale Spannung":
        "Overburden at the level of the [Fundamentsohle:sg], total [Spannung:sg]",
    "Überlagerung auf Höhe der Sohle, {lage}":
        "Overburden at the level of the [Fundamentsohle:sg], {lage}",
    (
        "σ_f ist negativ: die Formel gibt keinen Widerstand, N_Rd ist null (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "σ_f is negative: the formula gives no [Widerstand:sg], N_Rd is zero (by default, not "
            "looked up)."),
    "Bruchspannung in der Sohle": "[Bruch:Sg] [Spannung:sg] at the [Fundamentsohle:sg]",
    "Bruchspannung in der Sohle, undrainiert":
        "[Bruch:Sg] [Spannung:sg] at the [Fundamentsohle:sg], undrained",
    "Erweiterte Tragfähigkeitsformel": "Extended [Grundbruch:sg] formula",
    "Schlaffes Fundament: gerechnet wird unter der Mitte, wo die Setzungsmulde am tiefsten ist.":
        (
            "Flexible [Fundament:sg]: it is calculated below the centre, where the [Setzung:sg] "
            "trough is deepest."),
    (
        "Starres Fundament: gerechnet wird im kennzeichnenden Punkt K – dort setzt sich die "
        "schlaffe Last so stark, wie sich das starre Fundament im Mittel setzt."):
        (
            "Rigid [Fundament:sg]: it is calculated at the characteristic point K – there the "
            "flexible [Last:sg] settles as much as the rigid [Fundament:sg] settles on average."),
    "Tragfähigkeitsformel undrainiert": "[Grundbruch:Sg] formula, undrained",
    (
        "Unter der Sohle bildet sich beim Grundbruch ein Gleitkörper, der den Boden seitlich "
        "hinaus und nach oben drückt. Die erweiterte Tragfähigkeitsformel setzt seinen Widerstand "
        "aus drei Teilen zusammen: der Kohäsion, der seitlichen Auflast neben dem Fundament und "
        "dem Gewicht des Gleitkörpers – je mit einem Tragfähigkeitsfaktor und den Korrekturen für "
        "Form, Tiefe, Lastneigung, Geländeneigung und Sohlneigung."):
        (
            "In [Grundbruch:a], [Gleitkörper:a] forms below the [Fundamentsohle:sg] and pushes the"
            " [Boden:sg] sideways and upwards. The extended [Grundbruch:sg] formula composes its "
            "[Widerstand:sg] from three parts: the [Kohäsion:sg], the lateral [Auflast:sg] beside "
            "the [Fundament:sg] and the weight of the [Gleitkörper:sg] – each with "
            "[Tragfähigkeitsfaktor:a] and the corrections for shape, depth, [Last:sg] inclination,"
            " terrain inclination and base inclination."),
    (
        "γ_R = 1.0: SIA 267:2013 lässt das nur bei bewährten, zuverlässigen Verfahren zu "
        "(8.5.2.1), sonst gilt bis 1.2. Die Tragfähigkeitsformel nennt das Buch eine Näherung "
        "(Kap. 9.2.9)."):
        (
            "γ_R = 1.0: SIA 267:2013 permits this only for proven, reliable [Verfahren:pl] "
            "(8.5.2.1); otherwise up to 1.2 applies. The book calls the [Grundbruch:sg] formula "
            "[Näherung:a] (ch. 9.2.9)."),
    "Schicht {nummer}: {name}": "Layer {nummer}: {name}",
    (
        "Der Boden ist bis H_Gl unter der Sohle einheitlich, wie das Buch es voraussetzt (Kap. "
        "9.2.10). Bei Schichten erlaubt SIA 267:2013, 8.4.4.1, vorsichtig gemittelte Werte über "
        "die Schichten, die der Bruch erfasst."):
        (
            "The [Boden:sg] is uniform down to H_Gl below the [Fundamentsohle:sg], as the book assumes "
            "(ch. 9.2.10). For layered [Boden:sg], SIA 267:2013, 8.4.4.1, allows cautiously averaged "
            "values over the layers affected by the [Bruch:sg]."),
    "drainiert": "drained",
    "Ausmitte, bezogen auf den Kern": "[Ausmitte:Sg] relative to the [Querschnittskern:sg]",
    "Bezogene Ausmitte": "Relative [Ausmitte:sg]",
    "Die Fuge klafft höchstens bis zur Achse": "The base joint opens at most up to the [Achse:sg]",
    "Die Resultierende liegt im Kern": "The resultant lies within the [Querschnittskern:sg]",
    "Grenzausmitte: die doppelte Kernweite": "Limit [Ausmitte:sg]: twice the [Querschnittskern:sg] radius",
    "Grenze nach (39)": "Limit according to (39)",
    "Kernweite": "[Querschnittskern:Sg] radius",
    "Rand des Kerns": "[Rand:Sg] of the [Querschnittskern:sg]",
    "Wirksame Breite": "Effective width",
    (
        "Das Gelände fällt mit β = {beta:.1f}° steiler ab als φ'_k = {phi:.1f}°: der Erdwiderstand"
        " nach Coulomb verlangt β ≥ −φ'_k."):
        (
            "With β = {beta:.1f}°, the terrain surface falls more steeply than φ'_k = {phi:.1f}°: "
            "the [Erdwiderstand:sg] according to Coulomb requires β ≥ −φ'_k."),
    (
        "Das Gelände steigt mit β = {beta:.1f}° steiler an als φ'_k = {phi:.1f}°: der "
        "Ruhedruckbeiwert gilt nur für β ≤ φ'_k ({stelle})."):
        (
            "With β = {beta:.1f}°, the terrain surface rises more steeply than φ'_k = {phi:.1f}°: "
            "the coefficient of [Erddruck:sg] at rest applies only for β ≤ φ'_k ({stelle})."),
    (
        "Das Gelände steigt mit β = {beta:.1f}° steiler an als φ'_k = {phi:.1f}°: der aktive "
        "Erddruck nach Coulomb verlangt β ≤ φ'_k."):
        (
            "With β = {beta:.1f}°, the terrain surface rises more steeply than φ'_k = {phi:.1f}°: "
            "the active [Erddruck:sg] according to Coulomb requires β ≤ φ'_k."),
    (
        "Der Wandreibungswinkel δ = {delta:.1f}° ist dem Betrag nach grösser als φ'_k / 2 = "
        "{halb:.1f}°: mit ebener Gleitfläche überschätzt Coulomb dann den Erdwiderstand ({kap})."):
        (
            "The [Wand:sg] friction angle δ = {delta:.1f}° is larger in absolute value than φ'_k /"
            " 2 = {halb:.1f}°: with a plane [Gleitfläche:sg], Coulomb then overestimates the "
            "[Erdwiderstand:sg] ({kap})."),
    (
        "Eine Wand mit α = {alpha:.1f}° liegt flach – ihre Neigung gegen die Lotrechte muss unter "
        "90° bleiben."):
        (
            "[Wand:A] with α = {alpha:.1f}° lies flat – its inclination from the vertical must "
            "stay below 90°."),
    (
        "Mit α = {alpha:.1f}° und β = {beta:.1f}° schliessen Wand und Gelände keinen Keil ein – α "
        "+ β muss zwischen −90° und 90° liegen."):
        (
            "With α = {alpha:.1f}° and β = {beta:.1f}°, the [Wand:sg] and the terrain surface "
            "enclose no wedge – α + β must lie between −90° and 90°."),
    (
        "Mit δ = {delta:.1f}° und α = {alpha:.1f}° wirkt der Erddruck nicht gegen die Wand – |δ − "
        "α| muss unter 90° bleiben."):
        (
            "With δ = {delta:.1f}° and α = {alpha:.1f}°, the [Erddruck:sg] does not act against "
            "the [Wand:sg] – |δ − α| must stay below 90°."),
    (
        "Mit φ'_k = {phi:.1f}°, δ = {delta:.1f}°, α = {alpha:.1f}° und β = {beta:.1f}° gibt "
        "Coulomb keinen endlichen Erdwiderstand."):
        (
            "With φ'_k = {phi:.1f}°, δ = {delta:.1f}°, α = {alpha:.1f}° and β = {beta:.1f}°, "
            "Coulomb gives no finite [Erdwiderstand:sg]."),
    "Raumlast des Bodens unter dem Grundwasser, gesättigt":
        "[Raumlast:Sg] of the [Boden:sg] below the [Grundwasser:sg], saturated",
    "der Boden «{name}» hat keine undrainierte Scherfestigkeit s_u,k":
        "the [Boden:sg] “{name}” has no undrained [Scherfestigkeit:sg] s_u,k",
    (
        "der Boden «{name}» hat keinen Reibungswinkel φ'_k; ohne Reibung undrainiert rechnen, mit "
        "s_u,k"):
        (
            "the [Boden:sg] “{name}” has no [Reibungswinkel:sg] φ'_k; without friction, calculate "
            "undrained, with s_u,k"),
    "der Boden «{name}» hat weder Reibungswinkel φ'_k noch Kohäsion c'_k":
        "the [Boden:sg] “{name}” has neither [Reibungswinkel:sg] φ'_k nor [Kohäsion:sg] c'_k",
    "die Kohäsion zählt nur, wo sie dauerhaft wirkt ({stelle})":
        "the [Kohäsion:sg] only counts where it acts permanently ({stelle})",
    "{was}, «{boden}»": "{was}, “{boden}”",
    "Abstand {wer} vom Rand": "Distance {wer} from the [Rand:sg]",
    (
        "Allgemeines Abscheren. Unter Einzel- und Streifenfundamenten, schlaffen Platten und "
        "Bauwerken ohne genügende Steifigkeit rät das Buch, örtliches Abscheren anzunehmen oder "
        "mit einer Breite von etwa b/2 zu rechnen: der Boden kann dort auf beiden Seiten zugleich "
        "brechen ({stelle})."):
        (
            "General [Schub:sg]. Under pad and strip footings, flexible [Platte:pl] and "
            "[Bauwerk:pl] without sufficient [Steifigkeit:sg], the book advises assuming local "
            "[Schub:sg] or calculating with a width of about b/2: there the [Boden:sg] can fail on"
            " both sides at once ({stelle})."),
    "Breite und Länge zählen": "Width and length count",
    (
        "Den Gleitkörper misst der ganze Reibungswinkel: so ist er grösser, und das Grundwasser "
        "reicht eher in ihn hinein – auf der sicheren Seite (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "The full [Reibungswinkel:sg] sizes the [Gleitkörper:sg]: it is then larger, and the "
            "[Grundwasser:sg] reaches into it sooner – on the safe side (by default, not looked "
            "up)."),
    (
        "Die Kombination gilt für Grundbruch, Gleiten und Kippen zugleich. Fürs Kippen gehört sie "
        "nach Typ 1 gebildet ({stelle}): mit Werten nach Typ 2, etwa N mit 1.35·G, wäre die "
        "haltende Normalkraft zu gross."):
        (
            "The combination applies to [Grundbruch:sg], [Gleiten:sg] and overturning at once. For"
            " overturning it must be formed according to type 1 ({stelle}): with values according "
            "to type 2, e.g. N with 1.35·G, the stabilising [Normalkraft:sg] would be too large."),
    (
        "Die Resultierende liegt ausserhalb der Sohle: es bleibt keine wirksame Fläche – kein "
        "Widerstand."):
        (
            "The resultant lies outside the [Fundamentsohle:sg]: no effective area remains – no "
            "[Widerstand:sg]."),
    (
        "Einflussfaktor des Streifens: die Eckformel, wenn die Länge a gegen unendlich geht – je "
        "Seite des Punktes zwei Rechtecke, nach beiden Richtungen längs"):
        (
            "Influence factor of the strip: the [Ecke:sg] formula as the length a tends to "
            "infinity – on each side of the point two rectangles, extending lengthwise in both "
            "directions"),
    "Jede Kombination steht ausmittig: ihr Formfaktor folgt bei ihr, aus b' und L'.":
        "Every combination is eccentric: its shape factor follows with it, from b' and L'.",
    "Jede Kombination steht ausmittig: ihre Formfaktoren folgen bei ihr, aus b' und L'.":
        "Every combination is eccentric: its shape factors follow with it, from b' and L'.",
    (
        "Kippen ist ein Grenzzustand Typ 1: die Last muss so nahe bei der Mitte der Sohle stehen, "
        "dass die Fuge höchstens bis zur Achse des Fundaments klafft. Ihre Ausmitte ist darum "
        "höchstens die Grenzausmitte, die doppelte Kernweite."):
        (
            "Overturning is a limit state of type 1: the [Last:sg] must act so close to the centre"
            " of the [Fundamentsohle:sg] that the joint opens at most up to the [Achse:sg] of the "
            "[Fundament:sg]. Its [Ausmitte:sg] is therefore at most the limit [Ausmitte:sg], twice"
            " the [Querschnittskern:sg] radius."),
    "Kippen – {k.name}": "Overturning – {k.name}",
    "L − 2·|e_L| ist kürzer als b − 2·|e_b|: die kürzere Seite gilt als Breite b'.":
        "L − 2·|e_L| is shorter than b − 2·|e_b|: the shorter side counts as the width b'.",
    "Moment um die Längsachse, es schiebt die Last quer":
        "[Moment:Sg] about the longitudinal [Achse:sg]; it shifts the [Last:sg] transversely",
    "Moment um die Querachse, es schiebt die Last längs":
        "[Moment:Sg] about the transverse [Achse:sg]; it shifts the [Last:sg] longitudinally",
    "Ohne Moment steht die Last mittig → kein Nachweis.":
        "Without a [Moment:sg] the [Last:sg] is centred → no [Nachweis:sg].",
    "Reibungswinkel des Gleitkörpers": "[Reibungswinkel:Sg] of the [Gleitkörper:sg]",
    "Reibungswinkel des Gleitkörpers, ohne den Teil des örtlichen Abscherens":
        "[Reibungswinkel:Sg] of the [Gleitkörper:sg], without the reduction for local [Schub:sg]",
    "Schlaffer Streifen: gerechnet wird unter der Mitte, wo die Setzungsmulde am tiefsten ist.":
        "Flexible strip: calculated below the centre, where the [Setzung:sg] trough is deepest.",
    "So lang, dass die Enden nicht zählen: L geht gegen unendlich":
        "So long that the ends do not count: L tends to infinity",
    (
        "Starrer Streifen: gerechnet wird im kennzeichnenden Punkt K, 0.13 B vom Rand, wie am "
        "Rechteck, dessen Länge gegen unendlich geht."):
        (
            "Rigid strip: calculated at the characteristic point K, 0.13 B from the [Rand:sg], as "
            "for a rectangle whose length tends to infinity."),
    (
        "Steht die Last ausmittig, gilt im Tiefenfaktor und für den Gleitkörper weiter das ganze "
        "b: das Buch sagt nicht, welches. Mit b ist der Tiefenfaktor kleiner und der Gleitkörper "
        "grösser, so dass das Grundwasser eher in ihn reicht – beides auf der sicheren Seite (nach"
        " Vorgabe, nicht nachgeschlagen)."):
        (
            "If the [Last:sg] is eccentric, the full b still applies in the depth factor and for "
            "the [Gleitkörper:sg]: the book does not say which one. With b the depth factor is "
            "smaller and the [Gleitkörper:sg] larger, so that the [Grundwasser:sg] reaches into it"
            " sooner – both on the safe side (by default, not looked up)."),
    (
        "Steht die Last ausmittig, gilt im Tiefenfaktor weiter das ganze b: das Buch sagt nicht, "
        "welches. Mit b ist er kleiner – auf der sicheren Seite (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "If the [Last:sg] is eccentric, the full b still applies in the depth factor: the book"
            " does not say which one. With b it is smaller – on the safe side (by default, not "
            "looked up)."),
    "Streifen, je Meter": "Strip, per metre",
    "Streifen: L geht gegen unendlich und b/L gegen null – der Formfaktor ist null.":
        "Strip: L tends to infinity and b/L to zero – the shape factor is zero.",
    "Streifen: L geht gegen unendlich und b/L gegen null – die Formfaktoren sind 1.":
        "Strip: L tends to infinity and b/L to zero – the shape factors are 1.",
    (
        "T_Ed > s_u · b: die Last ist zu stark geneigt, der Lastneigungsfaktor ist nicht bestimmt "
        "– kein Grundbruchwiderstand."):
        (
            "T_Ed > s_u · b: the [Last:sg] is too strongly inclined, the [Last:sg] inclination "
            "factor is undefined – no [Widerstand:sg] against [Grundbruch:sg]."),
    "Wirksame Länge": "Effective length",
    (
        "Örtliches Abscheren: die Formel rechnet mit φ_eff und c_eff aus 2/3 von φ'_k und c'_k "
        "({stelle})."):
        (
            "Local [Schub:sg]: the formula uses φ_eff and c_eff from 2/3 of φ'_k and c'_k "
            "({stelle})."),
    "Streifen|fundament": "Strip",
    (
        "Die Last steht ausmittig: gerechnet wird auf der wirksamen Fläche, auf der sie mittig "
        "steht ({stelle})."):
        (
            "The [Last:sg] acts eccentrically: the [Berechnung:sg] uses the effective area on "
            "which it is centred ({stelle})."),
    "Ausmitte der Last an der Sohle": "[Ausmitte:Sg] of the [Last:sg] at the [Fundamentsohle:sg]",
    (
        "Der Gleitkörper reicht bis H_Gl = {H:.2f} m unter die Sohle, in den Boden «{name}», der "
        "{tiefe:.2f} m unter ihr beginnt. Gerechnet ist allein mit dem Boden unter der Sohle (nach"
        " Vorgabe, nicht nachgeschlagen): ist der andere weicher, liegt das auf der unsicheren "
        "Seite."):
        (
            "The [Gleitkörper:sg] reaches H_Gl = {H:.2f} m below the [Fundamentsohle:sg], into the"
            " [Boden:sg] “{name}”, which begins {tiefe:.2f} m below it. It is calculated solely "
            "with the [Boden:sg] below the [Fundamentsohle:sg] (by default, not looked up): if the"
            " other one is softer, this lies on the unsafe side."),
    (
        "Der Reibungswinkel liegt mit {phi}° so nahe bei 90°, dass die Formeln keine brauchbare "
        "Zahl mehr geben – φ'_k und γ_φ prüfen."):
        (
            "With {phi}°, the [Reibungswinkel:sg] is so close to 90° that the formulas no longer "
            "give a usable number – check φ'_k and γ_φ."),
}
