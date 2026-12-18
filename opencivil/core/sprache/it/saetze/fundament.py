# Die Sätze aus opencivil/fundament/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Ab hier gilt das Fundament als starr": "Da questo valore [Fundament:il] è considerata rigida",
    "Abgehobene Fläche jenseits des Anschnitts, mit dem Gewicht unter γ_G,inf":
        "Superficie sollevata oltre il filo, con il peso sotto γ_G,inf",
    "Absatz": "Risega",
    "Abstand der Stäbe.": "Distanza delle barre.",
    "Abstand des Schnitts vom Rand der Stütze":
        "Distanza [Nachweisschnitt:del] [Rand:dal] [Stütze:del]",
    "Abstand des Schwerpunkts von der Unterkante": "Distanza [Schwerpunkt:del] dall’intradosso",
    "Abstand ihres Schwerpunkts vom Anschnitt": "Distanza del suo [Schwerpunkt:sg] dal filo",
    "Abstand zum Momentennullpunkt, aus der Einzugsfläche":
        "Distanza dal punto di [Moment:sg] nullo, dall’area di influenza",
    "Am Anschnitt, wo die Fuge klafft.": "Al filo, dove il giunto alla base si apre.",
    "Am Anschnitt.": "Al filo [Stütze:del] o [Wand:del].",
    "Am Rand, {wie}.": "[Rand:Al], barre {wie}.",
    "An der Sohle, für das Kippen mit dem Gewicht günstig nach Typ 1, γ_G,inf:":
        (
            "[Fundamentsohle:Sul], per il ribaltamento con il peso favorevole secondo il tipo 1, "
            "γ_G,inf:"),
    "An der Sohle, im Gebrauch:": "[Fundamentsohle:Sul], in esercizio:",
    "An der Sohle, mit dem Gewicht günstig, γ_G,inf:":
        "[Fundamentsohle:Sul], con il peso favorevole, γ_G,inf:",
    "An der Sohle, mit dem Gewicht ungünstig, γ_G,sup:":
        "[Fundamentsohle:Sul], con il peso sfavorevole, γ_G,sup:",
    "Anzug": "Estradosso inclinato",
    "Auf der Schräge des Anzugs.": "Sulla parte inclinata dell’estradosso.",
    "Auflast über dem Fundament, ohne die Stütze":
        "[Auflast:Sg] sopra [Fundament:il], senza [Stütze:il]",
    "Auflast: über dem Fundament und auf der Schräge bis zur Höhe an der Stütze":
        (
            "[Auflast:Sg]: sopra [Fundament:il] e sulla parte inclinata, fino all’altezza in "
            "corrispondenza [Stütze:del]"),
    "Ausgriff der geneigten Seite": "Sporgenza del lato inclinato",
    "Ausmitte": "[Ausmitte:Sg]",
    "Ausmitte der Resultierenden an der Sohle.":
        "[Ausmitte:Sg] della risultante [Fundamentsohle:sul].",
    "Ausmitte der Stützenlast zum Schwerpunkt des Schnitts":
        "[Ausmitte:Sg] [Last:del] [Stütze:del] rispetto [Schwerpunkt:al] [Nachweisschnitt:del]",
    "Beginn der Verankerung, von der Achse": "Inizio [Verankerung:del], [Achse:dal]",
    "Beiwert der Ausmitte": "Coefficiente di [Ausmitte:sg]",
    "Beiwert der Rotation": "Coefficiente di [Verdrehung:sg]",
    "Beiwert der örtlichen Pressung": "Coefficiente di pressione localizzata",
    "Belastete Fläche unter der Stütze": "Superficie caricata sotto [Stütze:il]",
    "Belastete Länge jenseits des Schnitts": "Lunghezza caricata oltre [Schnitt:il]",
    "Bewehrung gegen Risskraft": "[Bewehrung:Sg] rispetto alla forza di fessurazione",
    "Bewehrung gegen ihr Minimum": "[Bewehrung:Sg] rispetto al suo minimo",
    "Bewehrung je Meter": "[Bewehrung:Sg] per metro",
    "Bewehrung über die ganze Breite der Sohle":
        "[Bewehrung:Sg] su tutta la larghezza [Fundamentsohle:del]",
    "Biegewiderstand": "[Biegewiderstand:Sg]",
    "Biegewiderstand am Schnitt, je Meter Breite":
        "[Biegewiderstand:Sg] [Schnitt:nel], per metro di larghezza",
    "Biegewiderstand mindestens das Rissmoment": "[Biegewiderstand:Sg] almeno pari [Rissmoment:al]",
    "Biegung oben": "[Biegung:Sg] con trazione in alto",
    "Breite der Sohle": "Larghezza [Fundamentsohle:del]",
    "Breite der Stütze in x": "Larghezza [Stütze:del] in x",
    "Breite der Stütze in y": "Larghezza [Stütze:del] in y",
    "Breite x": "Larghezza x",
    "Breite y": "Larghezza y",
    "Dehnung der Bewehrung": "[Dehnung:Sg] [Bewehrung:del]",
    "Dehnung der Bewehrung, Näherungsstufe 1":
        "[Dehnung:Sg] [Bewehrung:del], livello di [Näherung:sg] 1",
    "Dehnung der Bewehrung: das Moment übersteigt den Biegewiderstand":
        "[Dehnung:Sg] [Bewehrung:del]: [Moment:il] supera [Biegewiderstand:il]",
    "Der Absatz um die Stütze reicht bis an den Rand der Sohle.":
        "La risega attorno [Stütze:al] arriva fino [Rand:al] [Fundamentsohle:del].",
    "Der Querschnitt ist überbewehrt: Der Beton kann die Zugkraft der Bewehrung nicht aufnehmen.":
        (
            "[Querschnitt:Il] è sovrarmata: [Beton:il] non può assorbire [Zugkraft:il] "
            "[Bewehrung:del]."),
    "Der Schnitt d_v/2 vom Anschnitt liegt jenseits des Rands: keine Querkraft.":
        "[Schnitt:Il] a d_v/2 dal filo sta oltre [Rand:il]: [Querkraft:nessun].",
    "Dicke der Bodenplatte": "Spessore della platea",
    "Die Bodenplatte muss dünner sein als das Fundament.":
        "La platea deve essere più sottile [Fundament:del].",
    "Die Einzugsbreite endet vor dem Schnitt: Durch die Platte geht keine Querkraft.":
        (
            "La larghezza di influenza termina prima [Schnitt:del]: [Querkraft:nessun] attraversa "
            "la platea."),
    "Die Form des Fundaments lässt sich nicht rechnen – siehe oben.":
        "La forma [Fundament:del] non si può calcolare – vedi sopra.",
    "Die Fuge klafft nicht: Oben zieht nichts.":
        "Il giunto alla base non si apre: in alto non tira nulla.",
    "Die Fuge klafft nur innerhalb des Anschnitts.":
        "Il giunto alla base si apre solo all’interno del filo [Stütze:del] o [Wand:del].",
    (
        "Die Fuge klafft: Über dem abgehobenen Teil hängt das Gewicht am Fundament, und ohne obere"
        " Bewehrung trägt es nichts."):
        (
            "Il giunto alla base si apre: sopra la parte sollevata il peso è appeso "
            "[Fundament:al], e senza [Bewehrung:sg] superiore nulla lo sostiene."),
    (
        "Die Höhe am Rand muss grösser als null sein und höchstens so gross wie die Höhe an der "
        "Stütze."):
        (
            "L’altezza [Rand:al] deve essere maggiore di zero e al massimo pari all’altezza in "
            "corrispondenza [Stütze:del]."),
    "Die Neigung der Seiten muss grösser als 0° sein und höchstens 90°.":
        "L’inclinazione dei lati deve essere maggiore di 0° e al massimo di 90°.",
    (
        "Die Oberseite ist ein Walmdach: an jedem Punkt fällt sie in der Richtung, in der sie "
        "steiler ist."):
        (
            "L’estradosso è un tetto a padiglione: in ogni punto scende nella direzione in cui è "
            "più ripido."),
    "Die Platte liegt auf der Seite +x, die Seite −x ist frei und senkrecht.":
        "La platea si trova sul lato +x; il lato −x è libero e verticale.",
    (
        "Die Querzugkräfte unter der Stütze nehmen Querdruck oder Bewehrung auf, wie 4.2.1.11 es "
        "verlangt."):
        (
            "Una compressione trasversale o [Bewehrung:un] assorbe le trazioni trasversali sotto "
            "[Stütze:il], come richiede 4.2.1.11."),
    (
        "Die Resultierende der Stützenlasten liegt nicht innerhalb der Sohle: Die Pressung unter "
        "dem Beton lässt sich so nicht bestimmen."):
        (
            "La risultante [Last:dei] [Stütze:del] non sta all’interno [Fundamentsohle:del]: la "
            "pressione sotto [Beton:il] non si può così determinare."),
    (
        "Die Resultierende liegt nicht innerhalb der Sohle: Das Fundament ist nicht im "
        "Gleichgewicht."):
        (
            "La risultante non sta all’interno [Fundamentsohle:del]: [Fundament:il] non è in "
            "[Gleichgewicht:sg]."),
    "Die Sohle und die Höhe des Fundaments müssen grösser als null sein.":
        (
            "Le dimensioni [Fundamentsohle:del] e l’altezza [Fundament:del] devono essere maggiori"
            " di zero."),
    (
        "Die Stütze drückt nicht auf das Fundament: Den Beton rechnet dieser Nachweis nur unter "
        "Druck."):
        (
            "[Stütze:Il] non preme [Fundament:sul]: questa [Nachweis:sg] considera [Beton:il] solo"
            " a compressione."),
    "Die Stütze oder Wand ist so breit wie die Sohle oder breiter.":
        (
            "[Stütze:Il] o [Wand:il] ha una larghezza pari o superiore a quella "
            "[Fundamentsohle:del]."),
    "Die Stütze oder Wand muss grösser als null sein.":
        "Le dimensioni [Stütze:del] o [Wand:del] devono essere maggiori di zero.",
    "Die Stütze zieht: Unter ihr drückt nichts.":
        "[Stütze:Il] è in trazione: sotto non preme nulla.",
    "Die Verankerung beginnt erst am Rand: Dort braucht es aufgebogene Stäbe.":
        "[Verankerung:Il] inizia solo [Rand:al]: lì servono barre piegate verso l’alto.",
    "Die Verankerung beginnt erst am Rand: Gerade bleibt keine Länge.":
        "[Verankerung:Il] inizia solo [Rand:al]: non resta alcuna lunghezza diritta.",
    "Die Vertiefung ist so knapp um die Stütze, dass in der Platte kein Schnitt Platz hat.":
        (
            "L’ispessimento è così stretto attorno [Stütze:al] che nella platea non c’è posto per "
            "[Nachweisschnitt:un]."),
    "Druckzonenhöhe am Anschnitt, aus dem Spannungsblock der Biegung":
        "[Druckzonenhöhe:Sg] al filo, [Spannungsblock:dal] a [Biegung:sg]",
    "Druckzonenhöhe gegen ihre Grenze": "[Druckzonenhöhe:Sg] rispetto al suo limite",
    "Durchmesser der Bewehrung oben": "Diametro [Bewehrung:del] superiore",
    "Durchmesser der Bewehrung unten in der Bodenplatte":
        "Diametro [Bewehrung:del] inferiore della platea",
    "Durchmesser der Bewehrung unten in x": "Diametro [Bewehrung:del] inferiore in x",
    "Durchmesser der Bewehrung unten in y": "Diametro [Bewehrung:del] inferiore in y",
    "Durchmesser der Längsbewehrung unten": "Diametro [Längsbewehrung:del] inferiore",
    "Durchmesser der Querbewehrung unten": "Diametro [Bewehrung:del] trasversale inferiore",
    "Durchmesser des Kreises gleicher Fläche": "Diametro del cerchio di uguale area",
    "Durchstanzen der Bodenplatte": "[Durchstanzen:Sg] della platea",
    "Durchstanzwiderstand der Platte": "[Durchstanzwiderstand:Sg] della platea",
    "Ebene Oberseite ab der Achse": "Estradosso orizzontale [Achse:dal]",
    "Ebener Absatz um die Stütze oder Wand": "Risega orizzontale attorno [Stütze:al] o [Wand:al]",
    "Einzugsbreite": "Larghezza di influenza",
    "Einzugsbreite der Bodenplatte": "Larghezza di influenza della platea",
    "Einzugsfläche": "Area di influenza",
    "Einzugsfläche der Bodenplatte": "Area di influenza della platea",
    "Erfüllungsgrad {thema}": "[Erfüllungsgrad:Sg] {thema}",
    "Erhöhte Druckfestigkeit": "[Druckfestigkeit:Sg] maggiorata",
    "Fläche der Sohle": "Area [Fundamentsohle:del]",
    "Fläche innerhalb des Schnitts": "Superficie all’interno della [Nachweisschnitt:sg]",
    "Fläche oben": "Area dell’estradosso",
    "Form und Gewicht": "Forma e peso",
    "Freistehend, die Oberseite fällt gegen den Rand":
        "Indipendente, l’estradosso scende verso [Rand:il]",
    "Freistehend, die Seiten geneigt, oben breiter als die Sohle":
        "Indipendente, i lati inclinati, in alto più larga [Fundamentsohle:del]",
    "Freistehend, mit senkrechten Seiten": "Indipendente, con lati verticali",
    "Gedrückte Fläche": "Superficie compressa",
    "Gedrückte Fläche der Sohle": "Superficie compressa [Fundamentsohle:del]",
    "Gegen Risse aus Zwang.": "Contro [Riss:i] per [Zwängung:sg].",
    "Gerade Länge bis vor den Rand": "Lunghezza diritta fino a ridosso [Rand:del]",
    (
        "Geschnitten am Anschnitt und an {n} {n:Stelle|Stellen} auf der Schräge, je auf beiden Seiten; hier "
        "die massgebende."):
        (
            "[Schnitt:Pl] al filo e in {n} {n:punto|punti} sulla parte inclinata, ciascuna su "
            "entrambi i lati; qui quella determinante."),
    (
        "Geschnitten d_v/2 um die Stütze und an {n} {n:Stelle|Stellen} weiter aussen auf der Schräge, je mit "
        "der kleinsten Höhe auf dem Schnitt; hier der massgebende."):
        (
            "[Nachweisschnitt:Pl] a d_v/2 attorno [Stütze:al] e in {n} {n:punto|punti} più "
            "all’esterno sulla parte inclinata, ciascuna con l’altezza minima lungo "
            "[Nachweisschnitt:il]; qui quella determinante."),
    (
        "Geschnitten d_v/2 vom Anschnitt und an {n} {n:Stelle|Stellen} weiter aussen auf der Schräge, je auf "
        "beiden Seiten; hier die massgebende."):
        (
            "[Schnitt:Pl] a d_v/2 dal filo e in {n} {n:punto|punti} più all’esterno sulla parte "
            "inclinata, ciascuna su entrambi i lati; qui quella determinante."),
    "Gewicht an der Sohle": "Peso [Fundamentsohle:sul]",
    "Gewicht der Auflast": "Peso [Auflast:del]",
    "Gewicht des Fundaments": "Peso [Fundament:del]",
    "Gewicht von Fundament und Auflast, gleichmässig über die Sohle":
        "Peso [Fundament:del] e [Auflast:del], uniforme [Fundamentsohle:sul]",
    "Grenzzustand Typ 1": "Stato limite di tipo 1",
    "Grösste Pressung": "Pressione massima",
    (
        "Grösste Pressung: die Fuge klafft zweiachsig – die Ebene hält N und beide Momente über "
        "der gedrückten Fläche"):
        (
            "Pressione massima: il giunto alla base si apre in entrambe le direzioni – la "
            "distribuzione lineare equilibra N ed entrambi [Moment:i] sulla superficie compressa"),
    "Grösste Pressung: die Fuge klafft, ein Dreieck":
        "Pressione massima: il giunto alla base si apre, un triangolo",
    "Grösster Abstand der Stäbe": "Distanza massima delle barre",
    "Höhe am Rand": "Altezza [Rand:al]",
    "Höhe am Schnitt, auf der Schräge": "Altezza [Schnitt:nel], sulla parte inclinata",
    "Höhe der Auflast über dem Fundament": "Altezza [Auflast:del] sopra [Fundament:il]",
    "Höhe des Fundaments an der Stütze oder Wand":
        "Altezza [Fundament:del] in corrispondenza [Stütze:del] o [Wand:del]",
    (
        "Im Beton zählen nur die Lasten der Stütze: Gewicht und Auflast drücken gleichmässig und "
        "heben sich mit ihrer Pressung auf."):
        (
            "[Beton:Nel] contano solo [Last:i] [Stütze:del]: peso e [Auflast:sg] premono in modo "
            "uniforme e si annullano con la loro pressione."),
    "In einer Bodenplatte, oben bündig mit ihr": "In una platea, a filo con il suo estradosso",
    "Kippen des Fundaments": "Ribaltamento [Fundament:del]",
    "Kippen, γ_G,inf nach Typ 1": "Ribaltamento, γ_G,inf secondo il tipo 1",
    "Kleinste Pressung": "Pressione minima",
    "Kleinste Überdeckung: {untergrund}": "[Betonüberdeckung:Sg] minimo: {untergrund}",
    "Last der Stütze": "[Last:Sg] [Stütze:del]",
    "Last der Stütze oder Wand": "[Last:Sg] [Stütze:del] o [Wand:del]",
    "Lastbeiwert des Gewichts, günstig, für Grundbruch und Gleiten":
        "Coefficiente di [Last:sg] del peso, favorevole, per [Grundbruch:il] e [Gleiten:il]",
    "Lastbeiwert des Gewichts, günstig, für das Kippen":
        "Coefficiente di [Last:sg] del peso, favorevole, per il ribaltamento",
    "Lastbeiwert des Gewichts, ungünstig": "Coefficiente di [Last:sg] del peso, sfavorevole",
    "Lichter Abstand der Stäbe": "Distanza libera tra le barre",
    "Lotrechter Schenkel am Rand, zwischen den Überdeckungen":
        "Risvolto verticale [Rand:al], tra [Betonüberdeckung:i]",
    "Länge der Schräge": "Lunghezza della parte inclinata",
    "Länge der Sohle in x": "Lunghezza [Fundamentsohle:del] in x",
    "Länge der Sohle in y": "Lunghezza [Fundamentsohle:del] in y",
    "Länge x": "Lunghezza x",
    "Länge y": "Lunghezza y",
    "Massgebende Querkraft": "[Querkraft:Sg] determinante",
    "Massgebende Rotation: die grössere": "[Verdrehung:Sg] determinante: la maggiore",
    "Mindestbewehrung gegen Risse": "[Mindestbewehrung:Sg] contro la fessurazione",
    "Mindestens ein Fünftel der Bewehrung quer dazu":
        "Almeno un quinto [Bewehrung:del] nell’altra direzione",
    "Mit dem Gewicht unter γ_G,inf drückt das Fundament nicht auf den Boden: Es hebt ab.":
        "Con il peso sotto γ_G,inf, [Fundament:il] non preme [Boden:sul]: si solleva.",
    (
        "Mit dem Gewicht unter γ_G,inf liegt die Resultierende nicht innerhalb der Sohle: Wie weit"
        " die Fuge klafft, lässt sich so nicht bestimmen."):
        (
            "Con il peso sotto γ_G,inf, la risultante non sta all’interno [Fundamentsohle:del]: "
            "così non si può determinare fin dove si apre il giunto alla base."),
    (
        "Mit den Bemessungswerten der Lasten: Biegung, Querkraft, Durchstanzen, Kippen und die "
        "Kräfte für Grundbruch und Gleiten."):
        (
            "Con [Bemessungswert:i] [Last:dei]: [Biegung:sg], [Querkraft:sg], [Durchstanzen:sg], "
            "ribaltamento e le forze per [Grundbruch:il] e [Gleiten:il]."),
    "Mittlere Dicke, Volumen durch Fläche der Sohle":
        "Spessore medio, volume diviso per l’area [Fundamentsohle:del]",
    "Mittlere Pressung, für die Setzung": "Pressione media, per [Setzung:il]",
    "Moment am Schnitt": "[Moment:Sg] [Schnitt:nel]",
    "Moment am Schnitt, je Meter Breite": "[Moment:Sg] [Schnitt:nel], per metro di larghezza",
    "Moment an der Sohle": "[Moment:Sg] [Fundamentsohle:sul]",
    "Moment an der Sohle, mit dem Moment des Gewichts":
        "[Moment:Sg] [Fundamentsohle:sul], compreso [Moment:il] del peso",
    "Moment aus der Pressung jenseits des Schnitts":
        "[Moment:Sg] dovuto alla pressione oltre [Schnitt:il]",
    (
        "Moment des Gewichts um die Mitte der Sohle: die geneigte Seite und die Platte liegen nur "
        "auf einer Seite"):
        (
            "[Moment:Sg] del peso attorno al centro [Fundamentsohle:del]: il lato inclinato e la "
            "platea stanno su un solo lato"),
    "Moment gegen Biegewiderstand oben":
        "[Moment:Sg] rispetto [Biegewiderstand:al] con trazione in alto",
    "Moment oben am Anschnitt": "[Moment:Sg] con trazione in alto, al filo",
    "Neigung der Seiten gegen die Waagrechte": "Inclinazione dei lati rispetto all’orizzontale",
    "Normalkraft an der Sohle": "[Normalkraft:Sg] [Fundamentsohle:sul]",
    "Normalkraft an der Sohle, Gewicht mit γ_G,inf nach Typ 1":
        "[Normalkraft:Sg] [Fundamentsohle:sul], peso con γ_G,inf secondo il tipo 1",
    "Normalkraft an der Sohle, im Gebrauch": "[Normalkraft:Sg] [Fundamentsohle:sul], in esercizio",
    "Obere Bewehrung": "[Bewehrung:Sg] superiore",
    "Ohne Druck an der Sohle hebt das Fundament ab.":
        "Senza compressione [Fundamentsohle:sul], [Fundament:il] si solleva.",
    (
        "Ohne Durchstanzbewehrung nicht erfüllt: Es bräuchte eine Durchstanzbewehrung oder ein "
        "dickeres Fundament."):
        (
            "Non soddisfatta senza [Durchstanzbewehrung:sg]: servirebbe [Durchstanzbewehrung:un] o"
            " [Fundament:un] più spessa."),
    "Ohne Durchstanzbewehrung.": "Senza [Durchstanzbewehrung:sg].",
    "Ohne Moment der Stütze keine Ausmitte": "Senza [Moment:sg] [Stütze:del], [Ausmitte:nessun]",
    "Ohne obere Bewehrung bleibt die Oberseite unbewehrt: Risse dort begrenzt nichts.":
        (
            "Senza [Bewehrung:sg] superiore, l’estradosso resta non armato: lì nulla limita "
            "[Riss:i]."),
    "Pressung gegen erhöhte Druckfestigkeit": "Pressione rispetto [Druckfestigkeit:al] maggiorata",
    "Pressung innerhalb des Schnitts": "Pressione all’interno della [Nachweisschnitt:sg]",
    "Pressung unter der Stütze": "Pressione sotto [Stütze:il]",
    "Pressung, gleichmässig über die Einzugsbreite":
        "Pressione, uniforme sulla larghezza di influenza",
    "Pressung, gleichmässig über die Einzugsfläche": "Pressione, uniforme sull’area di influenza",
    "Quader": "Blocco",
    "Quasi-ständig: die Resultierende im Kern und die Pressung für die Setzung.":
        "Quasi permanente: la risultante [Querschnittskern:nel] e la pressione per [Setzung:il].",
    "Querbewehrung": "[Bewehrung:Sg] trasversale",
    "Querkraft am Schnitt": "[Querkraft:Sg] [Schnitt:nel]",
    "Querkraft aus der Pressung jenseits des Schnitts":
        "[Querkraft:Sg] dovuta alla pressione oltre [Schnitt:il]",
    "Querkraft der Bodenplatte": "[Querkraft:Sg] della platea",
    "Querkraft durch den Schnitt: die Pressung ausserhalb":
        "[Querkraft:Sg] attraverso [Nachweisschnitt:il]: la pressione all’esterno",
    "Querkraft gegen Widerstand": "[Querkraft:Sg] rispetto [Widerstand:al]",
    "Querkraftwiderstand über die ganze Breite": "[Querkraftwiderstand:Sg] su tutta la larghezza",
    "Querschnitt des Fundaments": "[Querschnitt:Sg] [Fundament:del]",
    "Raumlast der Auflast": "[Raumlast:Sg] [Auflast:del]",
    "Relative Steifigkeit": "[Steifigkeit:Sg] relativa",
    "Relative Steifigkeit des Fundaments.": "[Steifigkeit:Sg] relativa [Fundament:del].",
    "Resultierende im Kern": "Risultante [Querschnittskern:nel]",
    "Rissaktive Dicke, höchstens 0.5 m":
        "Spessore attivo ai fini della fessurazione, al massimo 0.5 m",
    "Risskraft der gezogenen Hälfte, je Meter": "Forza di fessurazione della metà tesa, per metro",
    "Rissmoment": "[Rissmoment:Sg]",
    "Rissmoment, je Meter": "[Rissmoment:Sg], per metro",
    "Rotation der Platte, mit m_sd/m_Rd = 1": "[Verdrehung:Sg] della platea, con m_sd/m_Rd = 1",
    "Rotation in {k}, mit m_sd/m_Rd = 1": "[Verdrehung:Sg] in {k}, con m_sd/m_Rd = 1",
    "Schnitt am Anschnitt, auf der Seite +{r}": "[Schnitt:Sg] al filo, sul lato +{r}",
    "Schnitt am Anschnitt, auf der Seite −{r}": "[Schnitt:Sg] al filo, sul lato −{r}",
    "Schnitt auf der Schräge, auf der Seite +{r}":
        "[Schnitt:Sg] sulla parte inclinata, sul lato +{r}",
    "Schnitt auf der Schräge, auf der Seite −{r}":
        "[Schnitt:Sg] sulla parte inclinata, sul lato −{r}",
    "Schnitt d_v/2 vom Anschnitt, auf der Seite +{r}":
        "[Schnitt:Sg] a d_v/2 dal filo, sul lato +{r}",
    "Schnitt d_v/2 vom Anschnitt, auf der Seite −{r}":
        "[Schnitt:Sg] a d_v/2 dal filo, sul lato −{r}",
    "Schnitt in der Bodenplatte.": "[Schnitt:Sg] nella platea.",
    "Schnitt in der Platte, 0.5·d_v vor der einspringenden Ecke, von der Achse":
        "[Schnitt:Sg] nella platea, 0.5·d_v prima [Ecke:del] rientrante, [Achse:dal]",
    "Schwerpunkt des Blocks unter dem gedrückten Rand":
        "[Schwerpunkt:Sg] del blocco sotto [Rand:il] compresso",
    "Seite der Verteilfläche": "Lato della superficie di ripartizione",
    "Sohle – {name} ({art})": "[Fundamentsohle:Sg] – {name} ({art})",
    "Sohle, je Meter": "[Fundamentsohle:Sg], per metro",
    "Stababstand": "[Teilung:Sg]",
    "Statische Höhe bis zur Mitte beider unteren Lagen":
        "[statische Höhe:Sg] fino a metà dei due strati inferiori",
    "Statische Höhe der Bodenplatte, bis zur Mitte ihrer unteren Lagen":
        "[statische Höhe:Sg] della platea, fino a metà dei suoi strati inferiori",
    "Statische Höhe oben, bis zur Mitte beider Lagen":
        "[statische Höhe:Sg] in alto, fino a metà dei due strati",
    "Statische Höhe, die Lage zuunterst": "[statische Höhe:Sg], lo strato più basso",
    "Statische Höhe, die Lage über der anderen": "[statische Höhe:Sg], lo strato sopra l’altro",
    "Statische Höhe, die kleinste auf dem Schnitt":
        "[statische Höhe:Sg], la minima lungo [Nachweisschnitt:il]",
    "Steif genug für eine ebene Pressung":
        "Abbastanza rigida per una distribuzione lineare della pressione",
    "Steifigkeit gegenüber dem Boden": "[Steifigkeit:Sg] rispetto [Boden:al]",
    "Streifenfundament": "[Fundament:Sg] continua",
    "Teilung der Bewehrung oben": "[Teilung:Sg] [Bewehrung:del] superiore",
    "Teilung der Bewehrung unten in x": "[Teilung:Sg] [Bewehrung:del] inferiore in x",
    "Teilung der Bewehrung unten in y": "[Teilung:Sg] [Bewehrung:del] inferiore in y",
    "Teilung der Längsbewehrung unten": "[Teilung:Sg] [Längsbewehrung:del] inferiore",
    "Teilung der Querbewehrung unten": "[Teilung:Sg] [Bewehrung:del] trasversale inferiore",
    "Teilung längs": "[Teilung:Sg] longitudinale",
    "Teilung oben": "[Teilung:Sg] superiore",
    "Teilung quer": "[Teilung:Sg] trasversale",
    "Teilung x": "[Teilung:Sg] x",
    "Teilung y": "[Teilung:Sg] y",
    "Tiefe des Spannungsblocks": "Altezza [Spannungsblock:del]",
    "Tiefe des Spannungsblocks, je Meter": "Altezza [Spannungsblock:del], per metro",
    (
        "Tiefe des Spannungsblocks: so tief, dass die Breite des Querschnitts oben die gedrückte "
        "Fläche deckt"):
        (
            "Altezza [Spannungsblock:del]: tale che la larghezza [Querschnitt:del] in alto copra "
            "la superficie compressa"),
    (
        "Tiefe des Spannungsblocks: so tief, dass die Breite des Querschnitts unten die gedrückte "
        "Fläche deckt"):
        (
            "Altezza [Spannungsblock:del]: tale che la larghezza [Querschnitt:del] in basso copra "
            "la superficie compressa"),
    "Trog": "Svasato",
    "Trägheitsmoment des Querschnitts am Anschnitt":
        "[Trägheitsmoment:Sg] [Querschnitt:del] al filo",
    (
        "Umfang des Schnitts, so weit er in der Sohle liegt; an Seiten über 3·d_v zählen je "
        "1.5·d_v von der Ecke"):
        (
            "Perimetro [Nachweisschnitt:del], per la parte che sta all’interno "
            "[Fundamentsohle:del]; sui lati più lunghi di 3·d_v contano solo 1.5·d_v da ogni "
            "[Ecke:sg]"),
    "Umfang des Schnitts; an Seiten über 3·d_v zählen je 1.5·d_v von der Ecke":
        (
            "Perimetro [Nachweisschnitt:del]; sui lati più lunghi di 3·d_v contano solo 1.5·d_v da"
            " ogni [Ecke:sg]"),
    "Unten, gegen den Boden.": "Sotto, contro [Boden:il].",
    "Unter der Stütze oder Wand.": "Sotto [Stütze:il] o [Wand:il].",
    "Verankerung": "[Verankerung:Sg]",
    "Verhältnis der beiden Lagen.": "Rapporto tra i due strati.",
    "Verteilfläche, b_1 = b_0 + a_1 − a_0": "Superficie di ripartizione, b_1 = b_0 + a_1 − a_0",
    "Vertiefung der Bodenplatte": "Ispessimento della platea",
    "Volumen des Fundaments": "Volume [Fundament:del]",
    "Von der Achse bis zum Rand in {k}": "[Achse:Dal] [Rand:al] in {k}",
    "Vorhandene Länge": "Lunghezza disponibile",
    "Vorhandene gegen nötige Verankerungslänge":
        "Lunghezza disponibile rispetto [Verankerungslänge:al] necessaria",
    "Was die Bewehrung unter der zulässigen Spannung trägt":
        "Ciò che [Bewehrung:il] porta con [Spannung:il] ammissibile",
    (
        "Wirksame statische Höhe, über die Breite gemittelt: die Oberseite fällt auch quer zum "
        "Schnitt"):
        (
            "[statische Höhe:Sg] efficace, mediata sulla larghezza: l’estradosso scende anche "
            "trasversalmente [Schnitt:al]"),
    "Zugkraft der fliessenden Bewehrung": "[Zugkraft:Sg] [Bewehrung:del] snervata",
    (
        "Zur Vertiefung zählt, was über ihrem Umriss an der Unterkante der Platte liegt, die "
        "Platte darüber eingeschlossen."):
        (
            "All’ispessimento appartiene ciò che sta sopra il suo contorno all’intradosso della "
            "platea, compresa la platea sovrastante."),
    (
        "Zur Vertiefung zählt, was über ihrem Umriss an der Unterkante der Platte liegt; die "
        "Platte liegt auf der Seite +x."):
        (
            "All’ispessimento appartiene ciò che sta sopra il suo contorno all’intradosso della "
            "platea; la platea si trova sul lato +x."),
    "Zusammendrückungsmodul": "Modulo di compressibilità",
    "Zusammendrückungsmodul des Baugrunds": "Modulo di compressibilità [Baugrund:del]",
    "auf beiden Seiten": "su entrambi i lati",
    "auf einer Seite": "su un solo lato",
    "d_v/2 vom Anschnitt.": "A d_v/2 dal filo.",
    "für die Steifigkeit des Fundaments gegenüber dem Boden":
        "per [Steifigkeit:il] [Fundament:del] rispetto [Boden:al]",
    "geneigt": "inclinati",
    "günstig, γ_G,inf": "favorevole, γ_G,inf",
    "in beiden Richtungen derselbe": "lo stesso in entrambe le direzioni",
    "rechteckig": "rettangolare",
    "rund": "circolare",
    "senkrecht": "verticali",
    "ungünstig, γ_G,sup": "sfavorevole, γ_G,sup",
    "unten, {richtung}": "sotto, {richtung}",
    "von der Sohle bis zur Oberkante": "[Fundamentsohle:dal] all’estradosso",
    "wo die Oberseite zu fallen beginnt, vom Rand der Stütze aus":
        "dove l’estradosso comincia a scendere, misurato [Rand:dal] [Stütze:del]",
    "{was}: {name}": "{was}: {name}",
    "Örtliche Pressung": "Pressione localizzata",
    "Ø Bodenplatte": "Ø platea",
    "Ø längs": "Ø longitudinale",
    "Ø oben": "Ø superiore",
    "Ø quer": "Ø trasversale",
    "Ø x": "Ø x",
    "Ø y": "Ø y",
    "Überdeckung am Rand, vor den Stabenden":
        "[Betonüberdeckung:Sg] [Rand:al], davanti alle estremità delle barre",
    "Überdeckung gegen ihr Minimum": "[Betonüberdeckung:Sg] rispetto al suo minimo",
    "Überdeckung seitlich": "[Betonüberdeckung:Sg] laterale",
    "Überdeckung unter der Lage": "[Betonüberdeckung:Sg] sotto lo strato",
    "über der Oberkante an der Stütze; 0 ohne Auflast":
        "sopra l’estradosso in corrispondenza [Stütze:del]; 0 senza [Auflast:sg]",
    "über diese Breite verteilt sich die Last gleichmässig":
        "[Last:il] si ripartisce uniformemente su questa larghezza",
    "über diese Fläche verteilt sich die Last gleichmässig":
        "[Last:il] si ripartisce uniformemente su questa superficie",
    "γ_G,inf": "γ_G,inf",
    "γ_G,inf Kippen": "γ_G,inf ribaltamento",
    "γ_G,sup": "γ_G,sup",
    "Kippen|fundament": "Ribaltamento",
    (
        "Die Lasten der Stütze nimmt der Nachweis, wie die Kombination sie gibt. Fürs Kippen "
        "gehören sie in eine Kombination nach Typ 1 ({stelle}): Mit Werten nach Typ 2, etwa N mit "
        "1.35·G, wäre die haltende Normalkraft zu gross."):
        (
            "[Nachweis:Il] prende [Last:i] [Stütze:del] così come li dà la combinazione. Per il "
            "ribaltamento vanno in una combinazione secondo il tipo 1 ({stelle}): con valori "
            "secondo il tipo 2, per esempio N con 1.35·G, [Normalkraft:il] stabilizzante sarebbe "
            "troppo grande."),
    "Raumlast": "[Raumlast:Sg]",
    "Kräfte und Pressung an der Sohle": "Forze e pressione [Fundamentsohle:sul]",
}
