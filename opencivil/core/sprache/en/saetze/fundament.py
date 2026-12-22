# Die Sätze aus opencivil/fundament/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abgehobene Fläche jenseits des Anschnitts, mit dem Gewicht unter γ_G,inf":
        "Lifted-off area beyond the face, with the weight under γ_G,inf",
    "Absatz": "Ledge",
    "Abstand des Schnitts vom Rand der Stütze":
        "Distance of the [Nachweisschnitt:sg] from the [Rand:sg] of the [Stütze:sg]",
    "Abstand des Schwerpunkts von der Unterkante":
        "Distance of the [Schwerpunkt:sg] from the underside",
    "Abstand ihres Schwerpunkts vom Anschnitt": "Distance of its [Schwerpunkt:sg] from the face",
    "Am Anschnitt, wo die Fuge klafft.": "At the face, where the base joint opens.",
    "Am Anschnitt.": "At the face of the [Stütze:sg] or [Wand:sg].",
    "An der Sohle, für das Kippen mit dem Gewicht günstig nach Typ 1, γ_G,inf:":
        (
            "At the [Fundamentsohle:sg], for overturning with the weight favourable according to "
            "type 1, γ_G,inf:"),
    "An der Sohle, im Gebrauch:": "At the [Fundamentsohle:sg], in service:",
    "An der Sohle, mit dem Gewicht günstig, γ_G,inf:":
        "At the [Fundamentsohle:sg], with the weight favourable, γ_G,inf:",
    "An der Sohle, mit dem Gewicht ungünstig, γ_G,sup:":
        "At the [Fundamentsohle:sg], with the weight unfavourable, γ_G,sup:",
    "Anzug": "Sloped top",
    "Auf der Schräge des Anzugs.": "On the sloping part of the top surface.",
    "Auflast über dem Fundament, ohne die Stütze":
        "[Auflast:Sg] above the [Fundament:sg], without the [Stütze:sg]",
    "Auflast: über dem Fundament und auf der Schräge bis zur Höhe an der Stütze":
        (
            "[Auflast:Sg]: above the [Fundament:sg] and on the sloping part, up to the height at "
            "the [Stütze:sg]"),
    "Ausgriff der geneigten Seite": "Overhang of the inclined side",
    "Ausmitte": "[Ausmitte:Sg]",
    "Ausmitte der Resultierenden an der Sohle.":
        "[Ausmitte:Sg] of the resultant at the [Fundamentsohle:sg].",
    "Ausmitte der Stützenlast zum Schwerpunkt des Schnitts":
        (
            "[Ausmitte:Sg] of the [Last:sg] of the [Stütze:sg] relative to the [Schwerpunkt:sg] of"
            " the [Nachweisschnitt:sg]"),
    "Beginn der Verankerung, von der Achse": "Start of the [Verankerung:sg], from the [Achse:sg]",
    "Beiwert der Ausmitte": "[Ausmitte:Sg] coefficient",
    "Beiwert der Rotation": "[Verdrehung:Sg] coefficient",
    "Beiwert der örtlichen Pressung": "Local pressure coefficient",
    "Belastete Fläche unter der Stütze": "Loaded area below the [Stütze:sg]",
    "Bewehrung gegen Risskraft": "[Bewehrung:Sg] against cracking force",
    "Bewehrung je Meter": "[Bewehrung:Sg] per metre",
    "Bewehrung über die ganze Breite der Sohle":
        "[Bewehrung:Sg] over the full width of the [Fundamentsohle:sg]",
    "Biegewiderstand": "[Biegewiderstand:Sg]",
    "Biegewiderstand am Schnitt, je Meter Breite":
        "[Biegewiderstand:Sg] at the [Schnitt:sg], per metre of width",
    "Biegewiderstand mindestens das Rissmoment":
        "[Biegewiderstand:Sg] at least the [Rissmoment:sg]",
    "Biegung oben": "[Biegung:Sg] with tension at the top",
    "Breite der Sohle": "Width of the [Fundamentsohle:sg]",
    "Breite der Stütze in x": "Width of the [Stütze:sg] in x",
    "Breite der Stütze in y": "Width of the [Stütze:sg] in y",
    "Breite x": "Width x",
    "Breite y": "Width y",
    "Dehnung der Bewehrung": "[Dehnung:Sg] of the [Bewehrung:sg]",
    "Dehnung der Bewehrung, Näherungsstufe 1":
        "[Dehnung:Sg] of the [Bewehrung:sg], [Näherung:sg] level 1",
    "Dehnung der Bewehrung: das Moment übersteigt den Biegewiderstand":
        "[Dehnung:Sg] of the [Bewehrung:sg]: the [Moment:sg] exceeds the [Biegewiderstand:sg]",
    "Der Absatz um die Stütze reicht bis an den Rand der Sohle.":
        "The ledge around the [Stütze:sg] reaches the [Rand:sg] of the [Fundamentsohle:sg].",
    "Der Querschnitt ist überbewehrt: Der Beton kann die Zugkraft der Bewehrung nicht aufnehmen.":
        (
            "The [Querschnitt:sg] is over-reinforced: the [Beton:sg] cannot resist the "
            "[Zugkraft:sg] of the [Bewehrung:sg]."),
    "Der Schnitt d_v/2 vom Anschnitt liegt jenseits des Rands: keine Querkraft.":
        "The [Schnitt:sg] at d_v/2 from the face lies beyond the [Rand:sg]: no [Querkraft:sg].",
    "Dicke der Bodenplatte": "Thickness of the base [Platte:sg]",
    "Die Bodenplatte muss dünner sein als das Fundament.":
        "The base [Platte:sg] must be thinner than the [Fundament:sg].",
    "Die Form des Fundaments lässt sich nicht rechnen – siehe oben.":
        "The shape of the [Fundament:sg] cannot be calculated – see above.",
    "Die Fuge klafft nicht: Oben zieht nichts.":
        "The base joint does not open: nothing pulls at the top.",
    (
        "Die Fuge klafft: Über dem abgehobenen Teil hängt das Gewicht am Fundament, und ohne obere"
        " Bewehrung trägt es nichts."):
        (
            "The base joint opens: above the lifted-off part, the weight hangs from the "
            "[Fundament:sg], and without top [Bewehrung:sg] nothing carries it."),
    (
        "Die Höhe am Rand muss grösser als null sein und höchstens so gross wie die Höhe an der "
        "Stütze."):
        (
            "The height at the [Rand:sg] must be greater than zero and at most equal to the height"
            " at the [Stütze:sg]."),
    "Die Neigung der Seiten muss grösser als 0° sein und höchstens 90°.":
        "The inclination of the sides must be greater than 0° and at most 90°.",
    (
        "Die Oberseite ist ein Walmdach: an jedem Punkt fällt sie in der Richtung, in der sie "
        "steiler ist."):
        (
            "The top surface is a hipped [Dach:sg]: at every point it descends in the direction in "
            "which it is steeper."),
    "Die Platte liegt auf der Seite +x, die Seite −x ist frei und senkrecht.":
        "The [Platte:sg] lies on side +x; side −x is free and vertical.",
    (
        "Die Querzugkräfte unter der Stütze nehmen Querdruck oder Bewehrung auf, wie 4.2.1.11 es "
        "verlangt."):
        (
            "Transverse compression or [Bewehrung:sg] takes up the transverse tension below the "
            "[Stütze:sg], as 4.2.1.11 requires."),
    (
        "Die Resultierende der Stützenlasten liegt nicht innerhalb der Sohle: Die Pressung unter "
        "dem Beton lässt sich so nicht bestimmen."):
        (
            "The resultant of the [Last:pl] of the [Stütze:sg] does not lie within the "
            "[Fundamentsohle:sg]: the contact pressure below the [Beton:sg] cannot be determined "
            "this way."),
    (
        "Die Resultierende liegt nicht innerhalb der Sohle: Das Fundament ist nicht im "
        "Gleichgewicht."):
        (
            "The resultant does not lie within the [Fundamentsohle:sg]: the [Fundament:sg] is not "
            "in [Gleichgewicht:sg]."),
    "Die Sohle und die Höhe des Fundaments müssen grösser als null sein.":
        (
            "The dimensions of the [Fundamentsohle:sg] and the height of the [Fundament:sg] must "
            "be greater than zero."),
    (
        "Die Stütze drückt nicht auf das Fundament: Den Beton rechnet dieser Nachweis nur unter "
        "Druck."):
        (
            "The [Stütze:sg] does not press on the [Fundament:sg]: this [Nachweis:sg] treats the "
            "[Beton:sg] only under compression."),
    "Die Stütze oder Wand ist so breit wie die Sohle oder breiter.":
        "The [Stütze:sg] or [Wand:sg] is as wide as the [Fundamentsohle:sg] or wider.",
    "Die Stütze oder Wand muss grösser als null sein.":
        "The dimensions of the [Stütze:sg] or [Wand:sg] must be greater than zero.",
    "Die Stütze zieht: Unter ihr drückt nichts.":
        "The [Stütze:sg] is in tension: nothing presses below it.",
    "Die Vertiefung ist so knapp um die Stütze, dass in der Platte kein Schnitt Platz hat.":
        (
            "The thickening fits so tightly around the [Stütze:sg] that there is no room in the "
            "[Platte:sg] for [Nachweisschnitt:a]."),
    "Druckzonenhöhe am Anschnitt, aus dem Spannungsblock der Biegung":
        "[Druckzonenhöhe:Sg] at the face, from the [Spannungsblock:sg] in [Biegung:sg]",
    "Druckzonenhöhe gegen ihre Grenze": "[Druckzonenhöhe:Sg] against its limit",
    "Durchmesser der Bewehrung oben": "Diameter of the top [Bewehrung:sg]",
    "Durchmesser der Bewehrung unten in der Bodenplatte":
        "Diameter of the bottom [Bewehrung:sg] in the base [Platte:sg]",
    "Durchmesser der Bewehrung unten in x": "Diameter of the bottom [Bewehrung:sg] in x",
    "Durchmesser der Bewehrung unten in y": "Diameter of the bottom [Bewehrung:sg] in y",
    "Durchmesser der Längsbewehrung unten": "Diameter of the bottom [Längsbewehrung:sg]",
    "Durchmesser der Querbewehrung unten": "Diameter of the bottom transverse [Bewehrung:sg]",
    "Durchmesser des Kreises gleicher Fläche": "Diameter of the circle of equal area",
    "Durchstanzen der Bodenplatte": "[Durchstanzen:Sg] of the base [Platte:sg]",
    "Durchstanzwiderstand der Platte": "[Durchstanzwiderstand:Sg] of the [Platte:sg]",
    "Ebene Oberseite ab der Achse": "Flat top surface from the [Achse:sg]",
    "Ebener Absatz um die Stütze oder Wand": "Flat ledge around the [Stütze:sg] or [Wand:sg]",
    "Erfüllungsgrad {thema}": "[Erfüllungsgrad:Sg] {thema}",
    "Erhöhte Druckfestigkeit": "Increased [Druckfestigkeit:sg]",
    "Fläche der Sohle": "Area of the [Fundamentsohle:sg]",
    "Fläche innerhalb des Schnitts": "Area inside the [Nachweisschnitt:sg]",
    "Fläche oben": "Area of the top surface",
    "Form und Gewicht": "Shape and weight",
    "Freistehend, die Oberseite fällt gegen den Rand":
        "Free-standing, the top surface descends towards the [Rand:sg]",
    "Freistehend, die Seiten geneigt, oben breiter als die Sohle":
        "Free-standing, the sides inclined, wider at the top than the [Fundamentsohle:sg]",
    "Freistehend, mit senkrechten Seiten": "Free-standing, with vertical sides",
    "Gedrückte Fläche": "Compressed area",
    "Gedrückte Fläche der Sohle": "Compressed area of the [Fundamentsohle:sg]",
    "Gegen Risse aus Zwang.": "Against [Riss:pl] under [Zwängung:sg].",
    "Gerade Länge bis vor den Rand": "Straight length up to just short of the [Rand:sg]",
    (
        "Geschnitten am Anschnitt und an {n} {n:Stelle|Stellen} auf der Schräge, je auf beiden Seiten; hier "
        "die massgebende."):
        (
            "[Schnitt:Pl] at the face and at {n} {n:position|positions} on the sloping part, each "
            "on both sides; the governing one is shown here."),
    (
        "Geschnitten d_v/2 um die Stütze und an {n} {n:Stelle|Stellen} weiter aussen auf der Schräge, je mit "
        "der kleinsten Höhe auf dem Schnitt; hier der massgebende."):
        (
            "[Nachweisschnitt:Pl] at d_v/2 around the [Stütze:sg] and at {n} "
            "{n:position|positions} further out on the sloping part, each with the smallest height"
            " along the [Nachweisschnitt:sg]; the governing one is shown here."),
    (
        "Geschnitten d_v/2 vom Anschnitt und an {n} {n:Stelle|Stellen} weiter aussen auf der Schräge, je auf "
        "beiden Seiten; hier die massgebende."):
        (
            "[Schnitt:Pl] at d_v/2 from the face and at {n} {n:position|positions} further out on "
            "the sloping part, each on both sides; the governing one is shown here."),
    "Gewicht an der Sohle": "Weight at the [Fundamentsohle:sg]",
    "Gewicht der Auflast": "Weight of the [Auflast:sg]",
    "Gewicht des Fundaments": "Weight of the [Fundament:sg]",
    "Gewicht von Fundament und Auflast, gleichmässig über die Sohle":
        "Weight of [Fundament:sg] and [Auflast:sg], uniform over the [Fundamentsohle:sg]",
    "Grenzzustand Typ 1": "Limit state type 1",
    "Grösste Pressung": "Maximum contact pressure",
    (
        "Grösste Pressung: die Fuge klafft zweiachsig – die Ebene hält N und beide Momente über "
        "der gedrückten Fläche"):
        (
            "Maximum contact pressure: the base joint opens in both directions – the plane "
            "balances N and both [Moment:pl] over the compressed area"),
    "Grösste Pressung: die Fuge klafft, ein Dreieck":
        "Maximum contact pressure: the base joint opens, a triangle",
    "Grösster Abstand der Stäbe": "Maximum spacing of the bars",
    "Höhe am Rand": "Height at the [Rand:sg]",
    "Höhe am Schnitt, auf der Schräge": "Height at the [Schnitt:sg], on the sloping part",
    "Höhe der Auflast über dem Fundament": "Height of the [Auflast:sg] above the [Fundament:sg]",
    "Höhe des Fundaments an der Stütze oder Wand":
        "Height of the [Fundament:sg] at the [Stütze:sg] or [Wand:sg]",
    (
        "Im Beton zählen nur die Lasten der Stütze: Gewicht und Auflast drücken gleichmässig und "
        "heben sich mit ihrer Pressung auf."):
        (
            "In the [Beton:sg], only the [Last:pl] of the [Stütze:sg] count: weight and "
            "[Auflast:sg] press uniformly and cancel out with their contact pressure."),
    "In einer Bodenplatte, oben bündig mit ihr": "In a base [Platte:sg], flush with its top",
    "Kippen des Fundaments": "Overturning of the [Fundament:sg]",
    "Kippen, γ_G,inf nach Typ 1": "Overturning, γ_G,inf according to type 1",
    "Kleinste Pressung": "Minimum contact pressure",
    "Last der Stütze": "[Last:Sg] of the [Stütze:sg]",
    "Last der Stütze oder Wand": "[Last:Sg] of the [Stütze:sg] or [Wand:sg]",
    "Lastbeiwert des Gewichts, günstig, für Grundbruch und Gleiten":
        "[Last:Sg] factor of the weight, favourable, for [Grundbruch:sg] and [Gleiten:sg]",
    "Lastbeiwert des Gewichts, günstig, für das Kippen":
        "[Last:Sg] factor of the weight, favourable, for overturning",
    "Lastbeiwert des Gewichts, ungünstig": "[Last:Sg] factor of the weight, unfavourable",
    "Lichter Abstand der Stäbe": "Clear spacing of the bars",
    "Länge der Schräge": "Length of the sloping part",
    "Länge der Sohle in x": "Length of the [Fundamentsohle:sg] in x",
    "Länge der Sohle in y": "Length of the [Fundamentsohle:sg] in y",
    "Länge x": "Length x",
    "Länge y": "Length y",
    "Massgebende Querkraft": "Governing [Querkraft:sg]",
    "Massgebende Rotation: die grössere": "Governing [Verdrehung:sg]: the larger",
    "Mindestbewehrung gegen Risse": "[Mindestbewehrung:Sg] against cracking",
    "Mit dem Gewicht unter γ_G,inf drückt das Fundament nicht auf den Boden: Es hebt ab.":
        (
            "With the weight under γ_G,inf, the [Fundament:sg] does not press on the [Boden:sg]: it "
            "lifts off."),
    (
        "Mit dem Gewicht unter γ_G,inf liegt die Resultierende nicht innerhalb der Sohle: Wie weit"
        " die Fuge klafft, lässt sich so nicht bestimmen."):
        (
            "With the weight under γ_G,inf, the resultant does not lie within the "
            "[Fundamentsohle:sg]: how far the base joint opens cannot be determined this way."),
    (
        "Mit den Bemessungswerten der Lasten: Biegung, Querkraft, Durchstanzen, Kippen und die "
        "Kräfte für Grundbruch und Gleiten."):
        (
            "With the [Bemessungswert:pl] of the [Last:pl]: [Biegung:sg], [Querkraft:sg], "
            "[Durchstanzen:sg], overturning and the forces for [Grundbruch:sg] and [Gleiten:sg]."),
    "Mittlere Dicke, Volumen durch Fläche der Sohle":
        "Mean thickness, volume divided by the area of the [Fundamentsohle:sg]",
    "Mittlere Pressung, für die Setzung": "Mean contact pressure, for the [Setzung:sg]",
    "Moment am Schnitt": "[Moment:Sg] at the [Schnitt:sg]",
    "Moment am Schnitt, je Meter Breite": "[Moment:Sg] at the [Schnitt:sg], per metre of width",
    "Moment an der Sohle": "[Moment:Sg] at the [Fundamentsohle:sg]",
    "Moment an der Sohle, mit dem Moment des Gewichts":
        "[Moment:Sg] at the [Fundamentsohle:sg], including the [Moment:sg] of the weight",
    "Moment aus der Pressung jenseits des Schnitts":
        "[Moment:Sg] from the contact pressure beyond the [Schnitt:sg]",
    "Moment gegen Biegewiderstand oben":
        "[Moment:Sg] against [Biegewiderstand:sg] with tension at the top",
    "Moment oben am Anschnitt": "[Moment:Sg] with tension at the top, at the face",
    "Neigung der Seiten gegen die Waagrechte": "Inclination of the sides to the horizontal",
    "Normalkraft an der Sohle": "[Normalkraft:Sg] at the [Fundamentsohle:sg]",
    "Normalkraft an der Sohle, Gewicht mit γ_G,inf nach Typ 1":
        "[Normalkraft:Sg] at the [Fundamentsohle:sg], weight with γ_G,inf according to type 1",
    "Normalkraft an der Sohle, im Gebrauch":
        "[Normalkraft:Sg] at the [Fundamentsohle:sg], in service",
    "Obere Bewehrung": "Top [Bewehrung:sg]",
    "Ohne Druck an der Sohle hebt das Fundament ab.":
        "Without compression at the [Fundamentsohle:sg], the [Fundament:sg] lifts off.",
    (
        "Ohne Durchstanzbewehrung nicht erfüllt: Es bräuchte eine Durchstanzbewehrung oder ein "
        "dickeres Fundament."):
        (
            "Not satisfied without [Durchstanzbewehrung:sg]: it would need "
            "[Durchstanzbewehrung:sg] or a thicker [Fundament:sg]."),
    "Ohne Durchstanzbewehrung.": "Without [Durchstanzbewehrung:sg].",
    "Ohne Moment der Stütze keine Ausmitte":
        "Without [Moment:a] at the [Stütze:sg], no [Ausmitte:sg]",
    "Ohne obere Bewehrung bleibt die Oberseite unbewehrt: Risse dort begrenzt nichts.":
        (
            "Without top [Bewehrung:sg], the top surface remains unreinforced: nothing limits "
            "[Riss:pl] there."),
    "Pressung gegen erhöhte Druckfestigkeit": "Pressure against increased [Druckfestigkeit:sg]",
    "Pressung innerhalb des Schnitts": "Contact pressure inside the [Nachweisschnitt:sg]",
    "Pressung unter der Stütze": "Pressure below the [Stütze:sg]",
    "Quader": "Block",
    "Quasi-ständig: die Resultierende im Kern und die Pressung für die Setzung.":
        (
            "Quasi-permanent: the resultant within the [Querschnittskern:sg] and the contact pressure for the "
            "[Setzung:sg]."),
    "Querkraft aus der Pressung jenseits des Schnitts":
        "[Querkraft:Sg] from the contact pressure beyond the [Schnitt:sg]",
    "Querkraft der Bodenplatte": "[Querkraft:Sg] of the base [Platte:sg]",
    "Querkraft gegen Widerstand": "[Querkraft:Sg] against [Widerstand:sg]",
    "Querkraftwiderstand über die ganze Breite": "[Querkraftwiderstand:Sg] over the full width",
    "Querschnitt des Fundaments": "[Querschnitt:Sg] of the [Fundament:sg]",
    "Raumlast der Auflast": "[Raumlast:Sg] of the [Auflast:sg]",
    "Relative Steifigkeit": "Relative [Steifigkeit:sg]",
    "Resultierende im Kern": "Resultant within the [Querschnittskern:sg]",
    "Rissaktive Dicke, höchstens 0.5 m": "Thickness active in cracking, at most 0.5 m",
    "Risskraft der gezogenen Hälfte, je Meter": "Cracking force of the half in tension, per metre",
    "Rissmoment": "[Rissmoment:Sg]",
    "Rissmoment, je Meter": "[Rissmoment:Sg], per metre",
    "Rotation in {k}, mit m_sd/m_Rd = 1": "[Verdrehung:Sg] in {k}, with m_sd/m_Rd = 1",
    "Schnitt am Anschnitt, auf der Seite +{r}": "[Schnitt:Sg] at the face, on side +{r}",
    "Schnitt am Anschnitt, auf der Seite −{r}": "[Schnitt:Sg] at the face, on side −{r}",
    "Schnitt auf der Schräge, auf der Seite +{r}": "[Schnitt:Sg] on the sloping part, on side +{r}",
    "Schnitt auf der Schräge, auf der Seite −{r}": "[Schnitt:Sg] on the sloping part, on side −{r}",
    "Schnitt d_v/2 vom Anschnitt, auf der Seite +{r}":
        "[Schnitt:Sg] at d_v/2 from the face, on side +{r}",
    "Schnitt d_v/2 vom Anschnitt, auf der Seite −{r}":
        "[Schnitt:Sg] at d_v/2 from the face, on side −{r}",
    "Schnitt in der Bodenplatte.": "[Schnitt:Sg] in the base [Platte:sg].",
    "Schnitt in der Platte, 0.5·d_v vor der einspringenden Ecke, von der Achse":
        (
            "[Schnitt:Sg] in the [Platte:sg], 0.5·d_v before the re-entrant [Ecke:sg], from the "
            "[Achse:sg]"),
    "Schwerpunkt des Blocks unter dem gedrückten Rand":
        "[Schwerpunkt:Sg] of the block below the compressed [Rand:sg]",
    "Seite der Verteilfläche": "Side of the distribution area",
    "Sohle – {name} ({art})": "[Fundamentsohle:Sg] – {name} ({art})",
    "Sohle, je Meter": "[Fundamentsohle:Sg], per metre",
    "Statische Höhe bis zur Mitte beider unteren Lagen":
        "[statische Höhe:Sg] to the middle of both bottom layers",
    "Statische Höhe der Bodenplatte, bis zur Mitte ihrer unteren Lagen":
        "[statische Höhe:Sg] of the base [Platte:sg], to the middle of its bottom layers",
    "Statische Höhe oben, bis zur Mitte beider Lagen":
        "Top [statische Höhe:sg], to the middle of both layers",
    "Statische Höhe, die Lage zuunterst": "[statische Höhe:Sg], the bottommost layer",
    "Statische Höhe, die Lage über der anderen": "[statische Höhe:Sg], the layer above the other",
    "Statische Höhe, die kleinste auf dem Schnitt":
        "[statische Höhe:Sg], the smallest along the [Nachweisschnitt:sg]",
    "Steifigkeit gegenüber dem Boden": "[Steifigkeit:Sg] relative to the [Boden:sg]",
    "Streifenfundament": "Strip [Fundament:sg]",
    "Teilung der Bewehrung oben": "[Teilung:Sg] of the top [Bewehrung:sg]",
    "Teilung der Bewehrung unten in x": "[Teilung:Sg] of the bottom [Bewehrung:sg] in x",
    "Teilung der Bewehrung unten in y": "[Teilung:Sg] of the bottom [Bewehrung:sg] in y",
    "Teilung der Längsbewehrung unten": "[Teilung:Sg] of the bottom [Längsbewehrung:sg]",
    "Teilung der Querbewehrung unten": "[Teilung:Sg] of the bottom transverse [Bewehrung:sg]",
    "Teilung längs": "Longitudinal [Teilung:sg]",
    "Teilung oben": "Top [Teilung:sg]",
    "Teilung quer": "Transverse [Teilung:sg]",
    "Teilung x": "[Teilung:Sg] x",
    "Teilung y": "[Teilung:Sg] y",
    "Tiefe des Spannungsblocks": "Depth of the [Spannungsblock:sg]",
    "Tiefe des Spannungsblocks, je Meter": "Depth of the [Spannungsblock:sg], per metre",
    (
        "Tiefe des Spannungsblocks: so tief, dass die Breite des Querschnitts oben die gedrückte "
        "Fläche deckt"):
        (
            "Depth of the [Spannungsblock:sg]: deep enough for the width of the [Querschnitt:sg] "
            "at the top to cover the compressed area"),
    (
        "Tiefe des Spannungsblocks: so tief, dass die Breite des Querschnitts unten die gedrückte "
        "Fläche deckt"):
        (
            "Depth of the [Spannungsblock:sg]: deep enough for the width of the [Querschnitt:sg] "
            "at the bottom to cover the compressed area"),
    "Trog": "Flared",
    "Trägheitsmoment des Querschnitts am Anschnitt":
        "[Trägheitsmoment:Sg] of the [Querschnitt:sg] at the face",
    (
        "Umfang des Schnitts, so weit er in der Sohle liegt; an Seiten über 3·d_v zählen je "
        "1.5·d_v von der Ecke"):
        (
            "Length of the [Nachweisschnitt:sg], as far as it lies within the [Fundamentsohle:sg];"
            " on sides longer than 3·d_v, only 1.5·d_v from each [Ecke:sg] counts"),
    "Umfang des Schnitts; an Seiten über 3·d_v zählen je 1.5·d_v von der Ecke":
        (
            "Length of the [Nachweisschnitt:sg]; on sides longer than 3·d_v, only 1.5·d_v from "
            "each [Ecke:sg] counts"),
    "Unter der Stütze oder Wand.": "Below the [Stütze:sg] or [Wand:sg].",
    "Verteilfläche, b_1 = b_0 + a_1 − a_0": "Distribution area, b_1 = b_0 + a_1 − a_0",
    "Vertiefung der Bodenplatte": "Thickening of the base [Platte:sg]",
    "Volumen des Fundaments": "Volume of the [Fundament:sg]",
    "Von der Achse bis zum Rand in {k}": "From the [Achse:sg] to the [Rand:sg] in {k}",
    "Was die Bewehrung unter der zulässigen Spannung trägt":
        "What the [Bewehrung:sg] carries at the admissible [Spannung:sg]",
    (
        "Wirksame statische Höhe, über die Breite gemittelt: die Oberseite fällt auch quer zum "
        "Schnitt"):
        (
            "[Schub:Sg]-resisting [statische Höhe:sg], averaged over the width: the top surface "
            "also descends transversely to the [Schnitt:sg]"),
    "Zugkraft der fliessenden Bewehrung": "[Zugkraft:Sg] of the yielding [Bewehrung:sg]",
    (
        "Zur Vertiefung zählt, was über ihrem Umriss an der Unterkante der Platte liegt, die "
        "Platte darüber eingeschlossen."):
        (
            "The thickening comprises what lies above its outline at the underside of the "
            "[Platte:sg], the [Platte:sg] above it included."),
    (
        "Zur Vertiefung zählt, was über ihrem Umriss an der Unterkante der Platte liegt; die "
        "Platte liegt auf der Seite +x."):
        (
            "The thickening comprises what lies above its outline at the underside of the "
            "[Platte:sg]; the [Platte:sg] lies on side +x."),
    "Zusammendrückungsmodul": "Constrained modulus",
    "Zusammendrückungsmodul des Baugrunds": "Constrained modulus of the [Baugrund:sg]",
    "auf beiden Seiten": "on both sides",
    "auf einer Seite": "on one side",
    "d_v/2 vom Anschnitt.": "d_v/2 from the face.",
    "für die Steifigkeit des Fundaments gegenüber dem Boden":
        "for the [Steifigkeit:sg] of the [Fundament:sg] relative to the [Boden:sg]",
    "geneigt": "inclined",
    "günstig, γ_G,inf": "favourable, γ_G,inf",
    "in beiden Richtungen derselbe": "the same in both directions",
    "rechteckig": "rectangular",
    "rund": "circular",
    "senkrecht": "vertical",
    "ungünstig, γ_G,sup": "unfavourable, γ_G,sup",
    "unten, {richtung}": "bottom, {richtung}",
    "von der Sohle bis zur Oberkante": "from the [Fundamentsohle:sg] to the top",
    "wo die Oberseite zu fallen beginnt, vom Rand der Stütze aus":
        "where the top surface begins to descend, measured from the [Rand:sg] of the [Stütze:sg]",
    "{was}: {name}": "{was}: {name}",
    "Örtliche Pressung": "Local pressure",
    "Ø längs": "Ø longitudinal",
    "Ø oben": "Ø top",
    "Ø quer": "Ø transverse",
    "Ø x": "Ø x",
    "Ø y": "Ø y",
    "Überdeckung am Rand, vor den Stabenden":
        "[Betonüberdeckung:Sg] at the [Rand:sg], beyond the bar ends",
    "Überdeckung seitlich": "Side [Betonüberdeckung:sg]",
    "Überdeckung unter der Lage": "[Betonüberdeckung:Sg] below the layer",
    "über der Oberkante an der Stütze; 0 ohne Auflast":
        "above the top at the [Stütze:sg]; 0 without [Auflast:sg]",
    "γ_G,inf": "γ_G,inf",
    "γ_G,inf Kippen": "γ_G,inf overturning",
    "γ_G,sup": "γ_G,sup",
    "Kippen|fundament": "Overturning",
    (
        "Die Lasten der Stütze nimmt der Nachweis, wie die Kombination sie gibt. Fürs Kippen "
        "gehören sie in eine Kombination nach Typ 1 ({stelle}): Mit Werten nach Typ 2, etwa N mit "
        "1.35·G, wäre die haltende Normalkraft zu gross."):
        (
            "The [Nachweis:sg] takes the [Last:pl] of the [Stütze:sg] as the combination gives "
            "them. For overturning, they belong in a combination according to type 1 ({stelle}): "
            "with values according to type 2, e.g. N with 1.35·G, the stabilising [Normalkraft:sg]"
            " would be too large."),
    "Raumlast": "[Raumlast:Sg]",
    "Kräfte und Pressung an der Sohle": "Forces and contact pressure at the [Fundamentsohle:sg]",
    "Abstand der Stäbe und Bewehrung quer zur anderen halten die Regeln ein.":
        (
            "[Teilung:Sg] and the [Bewehrung:sg] transverse to the other layer comply with the "
            "rules."),
    "Am Rand aufgebogen, so hoch es geht": "Bent up at the [Rand:sg], as high as possible",
    "Am Rand aufgebogen, so hoch es geht – oben mit der Überdeckung von unten":
        (
            "Bent up at the [Rand:sg], as high as possible – at the top with the bottom "
            "[Betonüberdeckung:sg]"),
    "Am Rand aufgebogen: Der lotrechte Schenkel bringt den Rest":
        "Bent up at the [Rand:sg]: the vertical leg provides the rest",
    "Auflast nur ausserhalb der Wand, auf der Seite ohne Platte":
        "[Auflast:Sg] only outside the [Wand:sg], on the side without [Platte:a]",
    (
        "Das Fundament ist gegenüber dem Boden nicht starr, K < {grenze} ({stelle}): Die Pressung "
        "ist nicht eben, und die Setzung rechnet schlaff, unter der Mitte."):
        (
            "The [Fundament:sg] is not rigid relative to the [Boden:sg], K < {grenze} ({stelle}): "
            "the contact pressure is not planar, and the [Setzung:sg] is computed as flexible, "
            "below the centre."),
    "Das Fundament ist starr, K ≥ {grenze} ({stelle}): Es drückt eben auf den Boden.":
        (
            "The [Fundament:sg] is rigid, K ≥ {grenze} ({stelle}): it presses on the [Boden:sg] "
            "with a planar contact pressure."),
    "Der Schnitt in der Platte liegt ausserhalb der Sohle: Durch ihn geht keine Pressung.":
        (
            "The [Schnitt:sg] in the [Platte:sg] lies outside the [Fundamentsohle:sg]: no contact "
            "pressure passes through it."),
    "Der Schnitt in der Platte umschliesst die ganze Sohle: Durch ihn geht keine Pressung.":
        (
            "The [Nachweisschnitt:sg] in the [Platte:sg] encloses the whole [Fundamentsohle:sg]: "
            "no contact pressure passes through it."),
    (
        "Die Bewehrung in {r} ist weniger als {anteil:.0f} % derjenigen in {q}: {a:.0f} gegen "
        "{b:.0f} mm²/m ({stelle})."):
        (
            "The [Bewehrung:sg] in {r} is less than {anteil:.0f} % of that in {q}: {a:.0f} against"
            " {b:.0f} mm²/m ({stelle})."),
    "Die Fuge klafft nur innerhalb des Anschnitts: Oben zieht nichts.":
        "The base joint opens only inside the face: nothing pulls at the top.",
    (
        "Die Längsbewehrung ist weniger als {anteil:.0f} % der Querbewehrung: {a:.0f} gegen "
        "{b:.0f} mm²/m ({stelle})."):
        (
            "The [Längsbewehrung:sg] is less than {anteil:.0f} % of the transverse [Bewehrung:sg]:"
            " {a:.0f} against {b:.0f} mm²/m ({stelle})."),
    (
        "Die Querbewehrung lässt sich im Fundament nicht ganz verankern: Auch aufgebogen und oben "
        "über die ganze Breite fehlen {fehlt:.0f} mm."):
        (
            "The transverse [Bewehrung:sg] cannot be fully anchored in the [Fundament:sg]: even "
            "bent up and continued along the top over the whole width, {fehlt:.0f} mm are missing."),
    "Die Stäbe enden gerade: Die Länge bis vor den Rand fasst l_bd.":
        "The bars end straight: the length up to the [Rand:sg] accommodates l_bd.",
    (
        "Die Stäbe in {r} lassen sich im Fundament nicht ganz verankern: Auch aufgebogen und oben "
        "über die ganze Breite fehlen {fehlt:.0f} mm."):
        (
            "The bars in {r} cannot be fully anchored in the [Fundament:sg]: even bent up and "
            "continued along the top over the whole width, {fehlt:.0f} mm are missing."),
    (
        "Die Stäbe liegen weiter auseinander, als die Norm vorsieht: {zeichen} = {s:.0f} mm, "
        "höchstens {s_max:.0f} mm ({stelle})."):
        (
            "The bars are spaced further apart than the [Norm:sg] provides: {zeichen} = {s:.0f} "
            "mm, at most {s_max:.0f} mm ({stelle})."),
    (
        "Die Vertiefung liegt im Gebäude: Über ihr liegt kein Boden, das Gewicht ist das des "
        "Fundaments."):
        (
            "The thickening lies inside the [Gebäude:sg]: there is no [Boden:sg] above it, and the"
            " weight is that of the [Fundament:sg]."),
    "Jeder Stab ist so lang, dass er f_yd verankert, auch wo er weniger trägt.":
        "Each bar is long enough to anchor f_yd, even where it carries less.",
    (
        "Moment des Gewichts um die Mitte der Sohle: Platte und Auflast liegen je nur auf einer "
        "Seite"):
        (
            "[Moment:Sg] of the weight about the centre of the [Fundamentsohle:sg]: [Platte:sg] "
            "and [Auflast:sg] each lie on one side only"),
    "Oben weitergeführt: der Rest": "Continued along the top: the rest",
    "Pressung unter der Sohle innerhalb des Schnitts":
        "Contact pressure below the [Fundamentsohle:sg] inside the [Nachweisschnitt:sg]",
    "Querkraft am Schnitt: die Pressung unter der Sohle jenseits von ihm":
        (
            "[Querkraft:Sg] at the [Schnitt:sg]: the contact pressure below the "
            "[Fundamentsohle:sg] beyond it"),
    "Querkraft durch den Schnitt: die Pressung unter der Sohle ausserhalb":
        (
            "[Querkraft:Sg] through the [Nachweisschnitt:sg]: the contact pressure below the "
            "[Fundamentsohle:sg] outside it"),
    "Regeln der Bewehrung": "Rules for the [Bewehrung:sg]",
    "Stabenden": "Bar ends",
    "Stabenden in {r}": "Bar ends in {r}",
    "ausserhalb der Wand, über der Oberkante; 0 ohne Auflast":
        "outside the [Wand:sg], above the top; 0 without [Auflast:sg]",
    "Ø unten": "Ø bottom",
    (
        "Das Fundament ist mit h = {h:g} m zu dünn: Überdeckung und Stäbe brauchen {tiefe:.3f} m. "
        "Es muss dicker sein."):
        (
            "The [Fundament:sg] is too thin with h = {h:g} m: cover and bars need {tiefe:.3f} m. "
            "It must be thicker."),
}
