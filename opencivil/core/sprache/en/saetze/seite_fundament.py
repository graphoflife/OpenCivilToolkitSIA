# Die Sätze aus web/js/fundament*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Anforderung an die Rissbreite": "Requirement for the [Rissbreite:sg]",
    "Auf beiden Seiten der Wand oder nur auf einer":
        "On both sides of the [Wand:sg] or only on one",
    (
        "Bemessungswerte am Kopf: Biegung, Querkraft, Durchstanzen, Kippen und die Kräfte für "
        "Grundbruch und Gleiten"):
        (
            "[Bemessungswert:Pl] at the top: [Biegung:sg], [Querkraft:sg], [Durchstanzen:sg], "
            "overturning and the forces for [Grundbruch:sg] and [Gleiten:sg]"),
    (
        "Boden oder Belag über dem Fundament, von seiner Oberkante an; mit seinem Gewicht drückt "
        "er wie das Fundament auf die Sohle"):
        (
            "[Boden:Sg] or paving above the [Fundament:sg], from its top; its weight presses on "
            "the [Fundamentsohle:sg] like the [Fundament:sg]"),
    "Boden­platte": "Base [Platte:sg]",
    "Der Beton des Fundaments": "The [Beton:sg] of the [Fundament:sg]",
    "Der Betonstahl des Fundaments": "The [Betonstahl:sg] of the [Fundament:sg]",
    (
        "Der Boden der Schicht – seine Raumlasten, seine Festigkeit und seine M_E-Werte gelten für"
        " sie"):
        (
            "The [Boden:sg] of the layer – its [Raumlast:pl], its [Scherfestigkeit:sg] and its M_E"
            " values apply to it"),
    "Die Umgebung des Betons": "The environment of the [Beton:sg]",
    "Endausbildung": "Bar ends",
    "Expositionsklasse": "[Expositionsklasse:Sg]",
    "Freistehend oder als Vertiefung einer Bodenplatte":
        "Free-standing or as a thickening of a base [Platte:sg]",
    "Grundbruch «{name}» zeigen": "Show [Grundbruch:sg] “{name}”",
    "Grund­bruch und Setzung": "[Grundbruch:Sg] and [Setzung:sg]",
    "Kombinationen am Kopf": "Combinations at the top",
    "Moment je Meter um die Achse der Wand: erhöht die Pressung am Rand +x":
        (
            "[Moment:Sg] per metre about the [Achse:sg] of the [Wand:sg]: increases the contact "
            "pressure at the [Rand:sg] +x"),
    "Moment, das die Pressung am Rand +x erhöht – wie eine Last, die in +x neben der Achse steht":
        (
            "[Moment:Sg] that increases the contact pressure at the [Rand:sg] +x – like [Last:a] "
            "standing beside the [Achse:sg] in +x"),
    "Moment, das die Pressung am Rand +y erhöht":
        "[Moment:Sg] that increases the contact pressure at the [Rand:sg] +y",
    "Normal, erhöht oder hoch": "Normal, increased or high",
    "Normalkraft am Fuss der Stütze, Druck positiv":
        "[Normalkraft:Sg] at the foot of the [Stütze:sg], compression positive",
    "Normalkraft je Meter am Fuss der Wand, Druck positiv":
        "[Normalkraft:Sg] per metre at the foot of the [Wand:sg], compression positive",
    "Ob das Fundament oben eine Bewehrung hat": "Whether the [Fundament:sg] has top [Bewehrung:sg]",
    "Oben": "Top",
    "Ohne Schicht kein Baugrund.": "No layer, no [Baugrund:sg].",
    "Querkraft in +x am Fuss der Stütze; an der Sohle kommt V_x · h zum Moment":
        (
            "[Querkraft:Sg] in +x at the foot of the [Stütze:sg]; at the [Fundamentsohle:sg], V_x · h is added to the "
            "[Moment:sg]"),
    "Querkraft in +y am Fuss der Stütze; an der Sohle kommt V_y · h zum Moment":
        (
            "[Querkraft:Sg] in +y at the foot of the [Stütze:sg]; at the [Fundamentsohle:sg], V_y · h is added to the "
            "[Moment:sg]"),
    "Querkraft je Meter, quer zur Wand in +x; an der Sohle kommt V · h zum Moment":
        (
            "[Querkraft:Sg] per metre, across the [Wand:sg] in +x; at the [Fundamentsohle:sg], V ·"
            " h is added to the [Moment:sg]"),
    "Schichten ab Terrain": "Layers from the terrain down",
    "Seiten": "Sides",
    "Setzung «{name}» zeigen": "Show [Setzung:sg] “{name}”",
    "Tragsicherheit oder Gebrauch": "[Tragsicherheit:Sg] or [Gebrauchstauglichkeit:sg]",
    "Unten": "Bottom",
    "Untergrund": "Subgrade",
    "Vertiefung": "Thickening",
    "Welche Lage der unteren Bewehrung zuunterst liegt":
        "Which layer of the bottom [Bewehrung:sg] lies lowest",
    "Wie die Seiten der Vertiefung stehen": "How the sides of the thickening are oriented",
    "Wie die Stäbe am Rand enden": "How the bars end at the [Rand:sg]",
    "Worauf das Fundament betoniert wird – danach richtet sich die Überdeckung":
        "What the [Fundament:sg] is cast on – the [Betonüberdeckung:sg] depends on it",
    "Zuunterst": "Lowest",
    "bis zum höchsten Grundwasserspiegel; er zählt auch für die Spannung vor dem Aushub":
        (
            "to the highest [Grundwasserspiegel:sg]; it also applies to the [Spannung:sg] before "
            "excavation"),
    "das Gewicht im Kippen, einem Grenzzustand Typ 1 (SIA 260:2013, 4.4.3.2, Tabelle 1)":
        "the weight for overturning, a limit state of type 1 (SIA 260:2013, 4.4.3.2, Table 1)",
    (
        "das Gewicht von Fundament und Auflast ungünstig und günstig; je Kombination der "
        "Tragsicherheit rechnen Grundbruch und Gleiten mit beiden (SIA 267:2013, 8.5.2.4)"):
        (
            "the weight of the [Fundament:sg] and the [Auflast:sg], unfavourable and favourable; "
            "for each [Tragsicherheit:sg] combination, [Grundbruch:sg] and [Gleiten:sg] are "
            "calculated with both (SIA 267:2013, 8.5.2.4)"),
    "das Grundwasser, eine Flüssigkeit aus den Materialien":
        "the [Grundwasser:sg], a [Flüssigkeit:sg] from the [Material:pl]",
    "die Oberseite fällt vom Absatz a_A um die Stütze bis auf h_R am Rand":
        (
            "the top surface descends from the ledge a_A around the [Stütze:sg] down to h_R at the"
            " [Rand:sg]"),
    "freistehend, die Seiten senkrecht": "free-standing, the sides vertical",
    "freistehend, die Seiten um α geneigt: oben breiter als die Sohle":
        "free-standing, the sides inclined by α: wider at the top than the [Fundamentsohle:sg]",
    "in beiden Richtungen; zuunterst liegt die Lage mit dem grösseren d":
        "in both directions; the layer with the larger d lies lowest",
    (
        "in einer Bodenplatte, oben bündig mit ihr; unten ist sie etwas schmaler als an der "
        "Unterkante der Platte"):
        (
            "in a base [Platte:sg], flush with it at the top; at the bottom it is somewhat "
            "narrower than at the underside of the [Platte:sg]"),
    (
        "je Kombination des Gebrauchs mit der Pressung an der Sohle: bis zur Spannung vor dem "
        "Aushub als Wiederbelastung, darüber als Erstbelastung"):
        (
            "for each [Gebrauchstauglichkeit:sg] combination with the contact pressure at the "
            "[Fundamentsohle:sg]: up to the [Spannung:sg] before excavation as reloading, above it"
            " as first loading"),
    (
        "je Schicht ein Boden aus den Materialien: seine Raumlasten, seine Festigkeit und seine "
        "M_E-Werte gelten für sie"):
        (
            "per layer, a [Boden:sg] from the [Material:pl]: its [Raumlast:pl], its "
            "[Scherfestigkeit:sg] and its M_E values apply to it"),
    (
        "mit dem Boden unter der Sohle und je Kombination der Tragsicherheit den Kräften an der "
        "Sohle, einmal mit γ_G,sup und einmal mit γ_G,inf"):
        (
            "with the [Boden:sg] below the [Fundamentsohle:sg] and, for each [Tragsicherheit:sg] "
            "combination, the forces at the [Fundamentsohle:sg], once with γ_G,sup and once with "
            "γ_G,inf"),
    "nur, wo die Pressung klafft und das Gewicht darüber oben Zug erzeugt":
        "only where the base joint opens and the weight above it causes tension at the top",
    "prüft das Fundament selbst, nach Typ 1 – im Grundbruch steht es darum nicht ein zweites Mal":
        (
            "checked by the [Fundament:sg] itself, according to type 1 – that is why it does not "
            "appear a second time in the [Grundbruch:sg] check"),
    "quasi-ständig: die Resultierende im Kern und die Pressung für die Setzung":
        (
            "quasi-permanent: the resultant within the [Querschnittskern:sg] and the contact "
            "pressure for the [Setzung:sg]"),
    (
        "vom Terrain an nach unten; die Schicht unter der Sohle trägt den Grundbruch, die ab der "
        "Sohle gehen in die Setzung ein"):
        (
            "from the terrain downwards; the layer below the [Fundamentsohle:sg] is used for the "
            "[Grundbruch:sg] check, those from the [Fundamentsohle:sg] down enter into the "
            "[Setzung:sg]"),
    "von der Oberkante des Terrains bis zur Sohle":
        "from the top of the terrain to the [Fundamentsohle:sg]",
    "von der Sohle bis zur Oberkante an der Stütze oder Wand":
        "from the [Fundamentsohle:sg] to the top at the [Stütze:sg] or [Wand:sg]",
    (
        "wie die Stäbe am Rand enden – danach richtet sich die Verankerung hinter dem Schnitt der "
        "Biegung"):
        (
            "how the bars end at the [Rand:sg] – the [Verankerung:sg] beyond the [Schnitt:sg] for "
            "[Biegung:sg] depends on it"),
    "{nummer}. Schicht unter dem Terrain": "Layer {nummer} below the terrain",
}
