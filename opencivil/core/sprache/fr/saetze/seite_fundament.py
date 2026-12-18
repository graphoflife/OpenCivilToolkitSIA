# Die Sätze aus web/js/fundament*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Anforderung an die Rissbreite": "Exigence relative à [Rissbreite:le]",
    "Auf beiden Seiten der Wand oder nur auf einer": "Des deux côtés de [Wand:le] ou d’un seul",
    (
        "Bemessungswerte am Kopf: Biegung, Querkraft, Durchstanzen, Kippen und die Kräfte für "
        "Grundbruch und Gleiten"):
        (
            "[Bemessungswert:Pl] en tête : [Biegung:sg], [Querkraft:sg], [Durchstanzen:sg], "
            "basculement et les forces pour [Grundbruch:le] et [Gleiten:le]"),
    (
        "Boden oder Belag über dem Fundament, von seiner Oberkante an; mit seinem Gewicht drückt "
        "er wie das Fundament auf die Sohle"):
        (
            "[Boden:Sg] ou revêtement au-dessus de [Fundament:le], à partir de sa face "
            "supérieure ; par son poids, il presse sur [Fundamentsohle:le] comme [Fundament:le]"),
    "Boden­platte": "Radier",
    "Der Beton des Fundaments": "[Beton:Le] de [Fundament:le]",
    "Der Betonstahl des Fundaments": "[Betonstahl:Le] de [Fundament:le]",
    (
        "Der Boden der Schicht – seine Raumlasten, seine Festigkeit und seine M_E-Werte gelten für"
        " sie"):
        (
            "[Boden:Le] de la couche – ses [Raumlast:pl], sa [Scherfestigkeit:sg] et ses valeurs "
            "M_E valent pour elle"),
    "Die Umgebung des Betons": "L’environnement [Beton:du]",
    "Endausbildung": "Extrémités [Stab:des]",
    "Expositionsklasse": "[Expositionsklasse:Sg]",
    "Freistehend oder als Vertiefung einer Bodenplatte":
        "Indépendante ou comme surépaisseur d’un radier",
    "Grundbruch «{name}» zeigen": "Afficher [Grundbruch:le] « {name} »",
    "Grund­bruch und Setzung": "[Grundbruch:Sg] et [Setzung:sg]",
    "Kombinationen am Kopf": "Combinaisons en tête",
    "Moment je Meter um die Achse der Wand: erhöht die Pressung am Rand +x":
        (
            "[Moment:Sg] par mètre autour de [Achse:le] [Wand:du] : augmente la pression [Rand:au]"
            " +x"),
    "Moment, das die Pressung am Rand +x erhöht – wie eine Last, die in +x neben der Achse steht":
        (
            "[Moment:Sg] qui augmente la pression [Rand:au] +x – comme [Last:un] placée à côté de "
            "[Achse:le], en +x"),
    "Moment, das die Pressung am Rand +y erhöht":
        "[Moment:Sg] qui augmente la pression [Rand:au] +y",
    "Normal, erhöht oder hoch": "Normale, accrue ou élevée",
    "Normalkraft am Fuss der Stütze, Druck positiv":
        "[Normalkraft:Sg] au pied [Stütze:du], compression positive",
    "Normalkraft je Meter am Fuss der Wand, Druck positiv":
        "[Normalkraft:Sg] par mètre au pied [Wand:du], compression positive",
    "Ob das Fundament oben eine Bewehrung hat": "Si [Fundament:le] a [Bewehrung:un] supérieure",
    "Oben": "En haut",
    "Ohne Schicht kein Baugrund.": "Sans couche, pas [Baugrund:de].",
    "Querkraft in +x am Fuss der Stütze; an der Sohle kommt V_x · h zum Moment":
        (
            "[Querkraft:Sg] en +x au pied [Stütze:du]"
            " ; [Fundamentsohle:au], V_x · h s’ajoute [Moment:au]"),
    "Querkraft in +y am Fuss der Stütze; an der Sohle kommt V_y · h zum Moment":
        (
            "[Querkraft:Sg] en +y au pied [Stütze:du]"
            " ; [Fundamentsohle:au], V_y · h s’ajoute [Moment:au]"),
    "Querkraft je Meter, quer zur Wand in +x; an der Sohle kommt V · h zum Moment":
        (
            "[Querkraft:Sg] par mètre, perpendiculaire à [Wand:le], en +x ; [Fundamentsohle:au], V"
            " · h s’ajoute [Moment:au]"),
    "Schichten ab Terrain": "Couches depuis le terrain",
    "Seiten": "Côtés",
    "Setzung «{name}» zeigen": "Afficher [Setzung:le] « {name} »",
    "Tragsicherheit oder Gebrauch": "[Tragsicherheit:Sg] ou [Gebrauchstauglichkeit:sg]",
    "Unten": "En bas",
    "Untergrund": "Support",
    "Vertiefung": "Surépaisseur",
    "Welche Lage der unteren Bewehrung zuunterst liegt":
        "Quelle nappe de [Bewehrung:le] inférieure se trouve tout en bas",
    "Wie die Seiten der Vertiefung stehen": "Comment se présentent les côtés de la surépaisseur",
    "Wie die Stäbe am Rand enden": "Comment [Stab:les] se terminent [Rand:au]",
    "Worauf das Fundament betoniert wird – danach richtet sich die Überdeckung":
        "Sur quoi [Fundament:le] est bétonnée – [Betonüberdeckung:le] en dépend",
    "Zuunterst": "Tout en bas",
    "bis zum höchsten Grundwasserspiegel; er zählt auch für die Spannung vor dem Aushub":
        (
            "jusqu’[Grundwasserspiegel:au] le plus haut ; il compte aussi pour [Spannung:le] avant"
            " l’excavation"),
    "das Gewicht im Kippen, einem Grenzzustand Typ 1 (SIA 260:2013, 4.4.3.2, Tabelle 1)":
        (
            "le poids pour le basculement, un état limite de type 1 (SIA 260:2013, 4.4.3.2, "
            "tableau 1)"),
    (
        "das Gewicht von Fundament und Auflast ungünstig und günstig; je Kombination der "
        "Tragsicherheit rechnen Grundbruch und Gleiten mit beiden (SIA 267:2013, 8.5.2.4)"):
        (
            "le poids [Fundament:du] et [Auflast:du], défavorable et favorable ; pour chaque "
            "combinaison de [Tragsicherheit:sg], [Grundbruch:le] et [Gleiten:le] sont calculés "
            "avec les deux (SIA 267:2013, 8.5.2.4)"),
    "das Grundwasser, eine Flüssigkeit aus den Materialien":
        "[Grundwasser:le], [Flüssigkeit:un] parmi [Material:les]",
    "die Oberseite fällt vom Absatz a_A um die Stütze bis auf h_R am Rand":
        "la face supérieure descend du méplat a_A autour [Stütze:du] jusqu’à h_R [Rand:au]",
    "freistehend, die Seiten senkrecht": "indépendante, les côtés verticaux",
    "freistehend, die Seiten um α geneigt: oben breiter als die Sohle":
        "indépendante, les côtés inclinés de α : plus large en haut qu’[Fundamentsohle:au]",
    "in beiden Richtungen; zuunterst liegt die Lage mit dem grösseren d":
        "dans les deux directions ; la nappe ayant le plus grand d se trouve tout en bas",
    (
        "in einer Bodenplatte, oben bündig mit ihr; unten ist sie etwas schmaler als an der "
        "Unterkante der Platte"):
        (
            "dans un radier, affleurante avec lui en haut ; en bas, elle est un peu plus étroite "
            "qu’à la face inférieure du radier"),
    (
        "je Kombination des Gebrauchs mit der Pressung an der Sohle: bis zur Spannung vor dem "
        "Aushub als Wiederbelastung, darüber als Erstbelastung"):
        (
            "pour chaque combinaison de service avec la pression [Fundamentsohle:au] : jusqu’à "
            "[Spannung:le] avant l’excavation comme rechargement, au-delà comme premier chargement"),
    (
        "je Schicht ein Boden aus den Materialien: seine Raumlasten, seine Festigkeit und seine "
        "M_E-Werte gelten für sie"):
        (
            "par couche, [Boden:un] parmi [Material:les] : ses [Raumlast:pl], sa "
            "[Scherfestigkeit:sg] et ses valeurs M_E valent pour elle"),
    (
        "mit dem Boden unter der Sohle und je Kombination der Tragsicherheit den Kräften an der "
        "Sohle, einmal mit γ_G,sup und einmal mit γ_G,inf"):
        (
            "avec [Boden:le] sous [Fundamentsohle:le] et, pour chaque combinaison de "
            "[Tragsicherheit:sg], les forces [Fundamentsohle:au], une fois avec γ_G,sup et une "
            "fois avec γ_G,inf"),
    "nur, wo die Pressung klafft und das Gewicht darüber oben Zug erzeugt":
        (
            "seulement là où le joint de la base s’ouvre et où le poids au-dessus provoque de la "
            "traction en haut"),
    "prüft das Fundament selbst, nach Typ 1 – im Grundbruch steht es darum nicht ein zweites Mal":
        (
            "vérifié par [Fundament:le] elle-même, selon le type 1 – c’est pourquoi il ne figure "
            "pas une seconde fois dans [Grundbruch:le]"),
    "quasi-ständig: die Resultierende im Kern und die Pressung für die Setzung":
        (
            "quasi permanent : la résultante dans [Querschnittskern:le] et la pression pour "
            "[Setzung:le]"),
    (
        "vom Terrain an nach unten; die Schicht unter der Sohle trägt den Grundbruch, die ab der "
        "Sohle gehen in die Setzung ein"):
        (
            "depuis le terrain vers le bas ; la couche sous [Fundamentsohle:le] sert pour "
            "[Grundbruch:le], celles à partir [Fundamentsohle:du] entrent dans [Setzung:le]"),
    "von der Oberkante des Terrains bis zur Sohle":
        "depuis la surface du terrain jusqu’à [Fundamentsohle:le]",
    "von der Sohle bis zur Oberkante an der Stütze oder Wand":
        "depuis [Fundamentsohle:le] jusqu’à la face supérieure au droit [Stütze:du] ou [Wand:du]",
    (
        "wie die Stäbe am Rand enden – danach richtet sich die Verankerung hinter dem Schnitt der "
        "Biegung"):
        (
            "comment [Stab:les] se terminent [Rand:au] – [Verankerung:le] au-delà de [Schnitt:le] "
            "de [Biegung:sg] en dépend"),
    "{nummer}. Schicht unter dem Terrain": "Couche {nummer} sous le terrain",
}
