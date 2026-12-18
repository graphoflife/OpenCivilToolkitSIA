# Die Sätze aus web/js/fundament*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Anforderung an die Rissbreite": "Requisito per [Rissbreite:il]",
    "Auf beiden Seiten der Wand oder nur auf einer": "Su entrambi i lati [Wand:del] o su uno solo",
    (
        "Bemessungswerte am Kopf: Biegung, Querkraft, Durchstanzen, Kippen und die Kräfte für "
        "Grundbruch und Gleiten"):
        (
            "[Bemessungswert:Pl] in testa: [Biegung:sg], [Querkraft:sg], [Durchstanzen:sg], "
            "ribaltamento e le forze per [Grundbruch:il] e [Gleiten:il]"),
    (
        "Boden oder Belag über dem Fundament, von seiner Oberkante an; mit seinem Gewicht drückt "
        "er wie das Fundament auf die Sohle"):
        (
            "Terreno o pavimentazione sopra [Fundament:il], a partire dal suo estradosso; con il "
            "suo peso preme [Fundamentsohle:sul] come [Fundament:il]"),
    "Boden­platte": "Platea",
    "Der Beton des Fundaments": "[Beton:Il] [Fundament:del]",
    "Der Betonstahl des Fundaments": "[Betonstahl:Il] [Fundament:del]",
    (
        "Der Boden der Schicht – seine Raumlasten, seine Festigkeit und seine M_E-Werte gelten für"
        " sie"):
        (
            "[Boden:Il] dello strato – i suoi [Raumlast:pl], la sua [Scherfestigkeit:sg] e i suoi "
            "valori M_E valgono per esso"),
    "Die Umgebung des Betons": "L’ambiente [Beton:del]",
    "Endausbildung": "Estremità delle barre",
    "Expositionsklasse": "[Expositionsklasse:Sg]",
    "Freistehend oder als Vertiefung einer Bodenplatte":
        "Indipendente o come ispessimento di una platea",
    "Grundbruch «{name}» zeigen": "Mostrare [Grundbruch:il] «{name}»",
    "Grund­bruch und Setzung": "[Grundbruch:Sg] e [Setzung:sg]",
    "Kombinationen am Kopf": "Combinazioni in testa",
    "Moment je Meter um die Achse der Wand: erhöht die Pressung am Rand +x":
        "[Moment:Sg] per metro attorno [Achse:al] [Wand:del]: aumenta la pressione [Rand:al] +x",
    "Moment, das die Pressung am Rand +x erhöht – wie eine Last, die in +x neben der Achse steht":
        (
            "[Moment:Sg] che aumenta la pressione [Rand:al] +x – come [Last:un] posto accanto "
            "[Achse:al], in +x"),
    "Moment, das die Pressung am Rand +y erhöht":
        "[Moment:Sg] che aumenta la pressione [Rand:al] +y",
    "Normal, erhöht oder hoch": "Normale, accresciuta o elevata",
    "Normalkraft am Fuss der Stütze, Druck positiv":
        "[Normalkraft:Sg] al piede [Stütze:del], compressione positiva",
    "Normalkraft je Meter am Fuss der Wand, Druck positiv":
        "[Normalkraft:Sg] per metro al piede [Wand:del], compressione positiva",
    "Ob das Fundament oben eine Bewehrung hat": "Se [Fundament:il] ha [Bewehrung:un] superiore",
    "Oben": "Sopra",
    "Ohne Schicht kein Baugrund.": "Senza strato, [Baugrund:nessun].",
    "Querkraft in +x am Fuss der Stütze; an der Sohle kommt V_x · h zum Moment":
        (
            "[Querkraft:Sg] in +x al piede [Stütze:del]"
            "; [Fundamentsohle:sul] V_x · h si aggiunge [Moment:al]"),
    "Querkraft in +y am Fuss der Stütze; an der Sohle kommt V_y · h zum Moment":
        (
            "[Querkraft:Sg] in +y al piede [Stütze:del]"
            "; [Fundamentsohle:sul] V_y · h si aggiunge [Moment:al]"),
    "Querkraft je Meter, quer zur Wand in +x; an der Sohle kommt V · h zum Moment":
        (
            "[Querkraft:Sg] per metro, trasversale [Wand:al] in +x; [Fundamentsohle:sul] V · h si "
            "aggiunge [Moment:al]"),
    "Schichten ab Terrain": "Strati dalla superficie del terreno",
    "Seiten": "Lati",
    "Setzung «{name}» zeigen": "Mostrare [Setzung:il] «{name}»",
    "Tragsicherheit oder Gebrauch": "[Tragsicherheit:Sg] o [Gebrauchstauglichkeit:sg]",
    "Unten": "Sotto",
    "Untergrund": "Sottofondo",
    "Vertiefung": "Ispessimento",
    "Welche Lage der unteren Bewehrung zuunterst liegt":
        "Quale strato [Bewehrung:del] inferiore sta più in basso",
    "Wie die Seiten der Vertiefung stehen": "Come sono disposti i lati dell’ispessimento",
    "Wie die Stäbe am Rand enden": "Come terminano le barre [Rand:al]",
    "Worauf das Fundament betoniert wird – danach richtet sich die Überdeckung":
        "Su cosa viene gettata [Fundament:il] – [Betonüberdeckung:il] dipende da ciò",
    "Zuunterst": "Più in basso",
    "bis zum höchsten Grundwasserspiegel; er zählt auch für die Spannung vor dem Aushub":
        "fino [Grundwasserspiegel:al] più alto; vale anche per [Spannung:il] prima dello scavo",
    "das Gewicht im Kippen, einem Grenzzustand Typ 1 (SIA 260:2013, 4.4.3.2, Tabelle 1)":
        (
            "il peso per il ribaltamento, uno stato limite di tipo 1 (SIA 260:2013, 4.4.3.2, "
            "tabella 1)"),
    (
        "das Gewicht von Fundament und Auflast ungünstig und günstig; je Kombination der "
        "Tragsicherheit rechnen Grundbruch und Gleiten mit beiden (SIA 267:2013, 8.5.2.4)"):
        (
            "il peso [Fundament:del] e [Auflast:del], sfavorevole e favorevole; per ogni "
            "combinazione di [Tragsicherheit:sg], [Grundbruch:il] e [Gleiten:il] sono calcolati "
            "con entrambi (SIA 267:2013, 8.5.2.4)"),
    "das Grundwasser, eine Flüssigkeit aus den Materialien":
        "[Grundwasser:il], [Flüssigkeit:un] tra [Material:i]",
    "die Oberseite fällt vom Absatz a_A um die Stütze bis auf h_R am Rand":
        "l’estradosso scende dalla risega a_A attorno [Stütze:al] fino a h_R [Rand:al]",
    "freistehend, die Seiten senkrecht": "indipendente, i lati verticali",
    "freistehend, die Seiten um α geneigt: oben breiter als die Sohle":
        "indipendente, i lati inclinati di α: in alto più larga [Fundamentsohle:del]",
    "in beiden Richtungen; zuunterst liegt die Lage mit dem grösseren d":
        "in entrambe le direzioni; più in basso sta lo strato con d maggiore",
    (
        "in einer Bodenplatte, oben bündig mit ihr; unten ist sie etwas schmaler als an der "
        "Unterkante der Platte"):
        (
            "in una platea, a filo con essa in alto; in basso è un po’ più stretto che "
            "all’intradosso della platea"),
    (
        "je Kombination des Gebrauchs mit der Pressung an der Sohle: bis zur Spannung vor dem "
        "Aushub als Wiederbelastung, darüber als Erstbelastung"):
        (
            "per ogni combinazione di esercizio con la pressione [Fundamentsohle:sul]: fino alla "
            "[Spannung:sg] prima dello scavo come ricarico, oltre come primo [Last:sg]"),
    (
        "je Schicht ein Boden aus den Materialien: seine Raumlasten, seine Festigkeit und seine "
        "M_E-Werte gelten für sie"):
        (
            "per ogni strato un terreno tra [Material:i]: i suoi [Raumlast:pl], la sua "
            "[Scherfestigkeit:sg] e i suoi valori M_E valgono per esso"),
    (
        "mit dem Boden unter der Sohle und je Kombination der Tragsicherheit den Kräften an der "
        "Sohle, einmal mit γ_G,sup und einmal mit γ_G,inf"):
        (
            "con il terreno sotto [Fundamentsohle:il] e, per ogni combinazione di "
            "[Tragsicherheit:sg], le forze [Fundamentsohle:sul], sia con γ_G,sup sia con γ_G,inf"),
    "nur, wo die Pressung klafft und das Gewicht darüber oben Zug erzeugt":
        "solo dove il giunto alla base si apre e il peso soprastante produce trazione in alto",
    "prüft das Fundament selbst, nach Typ 1 – im Grundbruch steht es darum nicht ein zweites Mal":
        (
            "verificato [Fundament:dal] stessa, secondo il tipo 1 – per questo non compare di "
            "nuovo [Grundbruch:nel]"),
    "quasi-ständig: die Resultierende im Kern und die Pressung für die Setzung":
        "quasi permanente: la risultante [Querschnittskern:nel] e la pressione per [Setzung:il]",
    (
        "vom Terrain an nach unten; die Schicht unter der Sohle trägt den Grundbruch, die ab der "
        "Sohle gehen in die Setzung ein"):
        (
            "dalla superficie del terreno verso il basso; lo strato sotto [Fundamentsohle:il] "
            "serve per [Grundbruch:il], quelli a partire [Fundamentsohle:dal] entrano "
            "[Setzung:nel]"),
    "von der Oberkante des Terrains bis zur Sohle":
        "dalla superficie del terreno fino [Fundamentsohle:al]",
    "von der Sohle bis zur Oberkante an der Stütze oder Wand":
        "[Fundamentsohle:dal] fino all’estradosso in corrispondenza [Stütze:del] o [Wand:del]",
    (
        "wie die Stäbe am Rand enden – danach richtet sich die Verankerung hinter dem Schnitt der "
        "Biegung"):
        (
            "come terminano le barre [Rand:al] – da ciò dipende [Verankerung:il] oltre "
            "[Schnitt:il] di [Biegung:sg]"),
    "{nummer}. Schicht unter dem Terrain": "Strato {nummer} sotto la superficie del terreno",
}
