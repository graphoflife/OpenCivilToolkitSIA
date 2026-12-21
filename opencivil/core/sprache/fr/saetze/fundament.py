# Die Sätze aus opencivil/fundament/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abgehobene Fläche jenseits des Anschnitts, mit dem Gewicht unter γ_G,inf":
        "Surface soulevée au-delà du nu, avec le poids sous γ_G,inf",
    "Absatz": "Méplat",
    "Abstand des Schnitts vom Rand der Stütze":
        "Distance de [Nachweisschnitt:le] [Rand:au] [Stütze:du]",
    "Abstand des Schwerpunkts von der Unterkante": "Distance [Schwerpunkt:du] à la face inférieure",
    "Abstand ihres Schwerpunkts vom Anschnitt": "Distance de son [Schwerpunkt:sg] au nu",
    "Am Anschnitt, wo die Fuge klafft.": "Au nu, là où le joint de la base s’ouvre.",
    "Am Anschnitt.": "Au nu [Stütze:du] ou [Wand:du].",
    "An der Sohle, für das Kippen mit dem Gewicht günstig nach Typ 1, γ_G,inf:":
        (
            "[Fundamentsohle:Au], pour le basculement avec le poids favorable selon le type 1, "
            "γ_G,inf :"),
    "An der Sohle, im Gebrauch:": "[Fundamentsohle:Au], en service :",
    "An der Sohle, mit dem Gewicht günstig, γ_G,inf:":
        "[Fundamentsohle:Au], avec le poids favorable, γ_G,inf :",
    "An der Sohle, mit dem Gewicht ungünstig, γ_G,sup:":
        "[Fundamentsohle:Au], avec le poids défavorable, γ_G,sup :",
    "Anzug": "Dessus incliné",
    "Auf der Schräge des Anzugs.": "Sur la partie inclinée de la face supérieure.",
    "Auflast über dem Fundament, ohne die Stütze":
        "[Auflast:Sg] au-dessus de [Fundament:le], sans [Stütze:le]",
    "Auflast: über dem Fundament und auf der Schräge bis zur Höhe an der Stütze":
        (
            "[Auflast:Sg] : au-dessus de [Fundament:le] et sur la partie inclinée, jusqu’à la "
            "hauteur au droit [Stütze:du]"),
    "Ausgriff der geneigten Seite": "Débord du côté incliné",
    "Ausmitte": "[Ausmitte:Sg]",
    "Ausmitte der Resultierenden an der Sohle.":
        "[Ausmitte:Sg] de la résultante [Fundamentsohle:au].",
    "Ausmitte der Stützenlast zum Schwerpunkt des Schnitts":
        (
            "[Ausmitte:Sg] de [Last:le] [Stütze:du], mesurée depuis [Schwerpunkt:le] de "
            "[Nachweisschnitt:le]"),
    "Beginn der Verankerung, von der Achse": "Début de [Verankerung:le], depuis [Achse:le]",
    "Beiwert der Ausmitte": "Coefficient d’[Ausmitte:sg]",
    "Beiwert der Rotation": "Coefficient de [Verdrehung:sg]",
    "Beiwert der örtlichen Pressung": "Coefficient de pression localisée",
    "Belastete Fläche unter der Stütze": "Surface chargée sous [Stütze:le]",
    "Bewehrung gegen Risskraft": "[Bewehrung:Sg] face à la force de fissuration",
    "Bewehrung je Meter": "[Bewehrung:Sg] par mètre",
    "Bewehrung über die ganze Breite der Sohle":
        "[Bewehrung:Sg] sur toute la largeur de [Fundamentsohle:le]",
    "Biegewiderstand": "[Biegewiderstand:Sg]",
    "Biegewiderstand am Schnitt, je Meter Breite":
        "[Biegewiderstand:Sg] dans [Schnitt:le], par mètre de largeur",
    "Biegewiderstand mindestens das Rissmoment":
        "[Biegewiderstand:Sg] au moins égale [Rissmoment:au]",
    "Biegung oben": "[Biegung:Sg] avec traction en haut",
    "Breite der Sohle": "Largeur de [Fundamentsohle:le]",
    "Breite der Stütze in x": "Largeur [Stütze:du] en x",
    "Breite der Stütze in y": "Largeur [Stütze:du] en y",
    "Breite x": "Largeur x",
    "Breite y": "Largeur y",
    "Dehnung der Bewehrung": "[Dehnung:Sg] de [Bewehrung:le]",
    "Dehnung der Bewehrung, Näherungsstufe 1":
        "[Dehnung:Sg] de [Bewehrung:le], niveau d’[Näherung:sg] 1",
    "Dehnung der Bewehrung: das Moment übersteigt den Biegewiderstand":
        "[Dehnung:Sg] de [Bewehrung:le] : [Moment:le] dépasse [Biegewiderstand:le]",
    "Der Absatz um die Stütze reicht bis an den Rand der Sohle.":
        "Le méplat autour [Stütze:du] atteint [Rand:le] de [Fundamentsohle:le].",
    "Der Querschnitt ist überbewehrt: Der Beton kann die Zugkraft der Bewehrung nicht aufnehmen.":
        (
            "[Querschnitt:Le] est surarmée : [Beton:le] ne peut pas reprendre [Zugkraft:le] de "
            "[Bewehrung:le]."),
    "Der Schnitt d_v/2 vom Anschnitt liegt jenseits des Rands: keine Querkraft.":
        "[Schnitt:Le] à d_v/2 du nu se trouve au-delà [Rand:du] : [Querkraft:aucun].",
    "Dicke der Bodenplatte": "Épaisseur du radier",
    "Die Bodenplatte muss dünner sein als das Fundament.":
        "Le radier doit être plus mince que [Fundament:le].",
    "Die Form des Fundaments lässt sich nicht rechnen – siehe oben.":
        "La forme [Fundament:du] ne peut pas être calculée – voir plus haut.",
    "Die Fuge klafft nicht: Oben zieht nichts.":
        "Le joint de la base ne s’ouvre pas : rien ne tire en haut.",
    (
        "Die Fuge klafft: Über dem abgehobenen Teil hängt das Gewicht am Fundament, und ohne obere"
        " Bewehrung trägt es nichts."):
        (
            "Le joint de la base s’ouvre : au-dessus de la partie soulevée, le poids est suspendu "
            "à [Fundament:le], et sans [Bewehrung:sg] supérieure rien ne le porte."),
    (
        "Die Höhe am Rand muss grösser als null sein und höchstens so gross wie die Höhe an der "
        "Stütze."):
        (
            "La hauteur [Rand:au] doit être supérieure à zéro et au plus égale à la hauteur au "
            "droit [Stütze:du]."),
    "Die Neigung der Seiten muss grösser als 0° sein und höchstens 90°.":
        "L’inclinaison des côtés doit être supérieure à 0° et au plus de 90°.",
    (
        "Die Oberseite ist ein Walmdach: an jedem Punkt fällt sie in der Richtung, in der sie "
        "steiler ist."):
        (
            "La face supérieure forme un toit en croupe : en chaque point, elle descend dans la "
            "direction où elle est la plus raide."),
    "Die Platte liegt auf der Seite +x, die Seite −x ist frei und senkrecht.":
        "Le radier se trouve du côté +x ; le côté −x est libre et vertical.",
    (
        "Die Querzugkräfte unter der Stütze nehmen Querdruck oder Bewehrung auf, wie 4.2.1.11 es "
        "verlangt."):
        (
            "Une compression transversale ou [Bewehrung:un] reprend les efforts de traction "
            "transversaux sous [Stütze:le], comme l’exige 4.2.1.11."),
    (
        "Die Resultierende der Stützenlasten liegt nicht innerhalb der Sohle: Die Pressung unter "
        "dem Beton lässt sich so nicht bestimmen."):
        (
            "La résultante [Last:des] [Stütze:du] ne se trouve pas à l’intérieur de "
            "[Fundamentsohle:le] : la pression sous [Beton:le] ne peut ainsi pas être déterminée."),
    (
        "Die Resultierende liegt nicht innerhalb der Sohle: Das Fundament ist nicht im "
        "Gleichgewicht."):
        (
            "La résultante ne se trouve pas à l’intérieur de [Fundamentsohle:le] : [Fundament:le] "
            "n’est pas en [Gleichgewicht:sg]."),
    "Die Sohle und die Höhe des Fundaments müssen grösser als null sein.":
        (
            "Les dimensions de [Fundamentsohle:le] et la hauteur [Fundament:du] doivent être "
            "supérieures à zéro."),
    (
        "Die Stütze drückt nicht auf das Fundament: Den Beton rechnet dieser Nachweis nur unter "
        "Druck."):
        (
            "[Stütze:Le] ne presse pas sur [Fundament:le] : cette [Nachweis:sg] ne traite "
            "[Beton:le] que sous compression."),
    "Die Stütze oder Wand ist so breit wie die Sohle oder breiter.":
        "[Stütze:Le] ou [Wand:le] est aussi large que [Fundamentsohle:le], voire plus large.",
    "Die Stütze oder Wand muss grösser als null sein.":
        "Les dimensions [Stütze:du] ou [Wand:du] doivent être supérieures à zéro.",
    "Die Stütze zieht: Unter ihr drückt nichts.":
        "[Stütze:Le] est en traction : rien ne presse en dessous.",
    "Die Vertiefung ist so knapp um die Stütze, dass in der Platte kein Schnitt Platz hat.":
        (
            "La surépaisseur entoure [Stütze:le] de si près que le radier n’offre pas de place "
            "pour [Nachweisschnitt:un]."),
    "Druckzonenhöhe am Anschnitt, aus dem Spannungsblock der Biegung":
        "[Druckzonenhöhe:Sg] au nu, d’après [Spannungsblock:le] en [Biegung:sg]",
    "Druckzonenhöhe gegen ihre Grenze": "[Druckzonenhöhe:Sg] face à sa limite",
    "Durchmesser der Bewehrung oben": "Diamètre de [Bewehrung:le] supérieure",
    "Durchmesser der Bewehrung unten in der Bodenplatte":
        "Diamètre de [Bewehrung:le] inférieure du radier",
    "Durchmesser der Bewehrung unten in x": "Diamètre de [Bewehrung:le] inférieure en x",
    "Durchmesser der Bewehrung unten in y": "Diamètre de [Bewehrung:le] inférieure en y",
    "Durchmesser der Längsbewehrung unten": "Diamètre de [Längsbewehrung:le] inférieure",
    "Durchmesser der Querbewehrung unten": "Diamètre de [Bewehrung:le] transversale inférieure",
    "Durchmesser des Kreises gleicher Fläche": "Diamètre du cercle de même aire",
    "Durchstanzen der Bodenplatte": "[Durchstanzen:Sg] du radier",
    "Durchstanzwiderstand der Platte": "[Durchstanzwiderstand:Sg] du radier",
    "Ebene Oberseite ab der Achse": "Face supérieure plane depuis [Achse:le]",
    "Ebener Absatz um die Stütze oder Wand": "Méplat autour [Stütze:du] ou [Wand:du]",
    "Erfüllungsgrad {thema}": "[Erfüllungsgrad:Sg] {thema}",
    "Erhöhte Druckfestigkeit": "[Druckfestigkeit:Sg] majorée",
    "Fläche der Sohle": "Aire de [Fundamentsohle:le]",
    "Fläche innerhalb des Schnitts": "Surface à l’intérieur de la [Nachweisschnitt:sg]",
    "Fläche oben": "Aire de la face supérieure",
    "Form und Gewicht": "Forme et poids",
    "Freistehend, die Oberseite fällt gegen den Rand":
        "Indépendante, la face supérieure descend vers [Rand:le]",
    "Freistehend, die Seiten geneigt, oben breiter als die Sohle":
        "Indépendante, les côtés inclinés, plus large en haut qu’[Fundamentsohle:au]",
    "Freistehend, mit senkrechten Seiten": "Indépendante, avec des côtés verticaux",
    "Gedrückte Fläche": "Surface comprimée",
    "Gedrückte Fläche der Sohle": "Surface comprimée de [Fundamentsohle:le]",
    "Gegen Risse aus Zwang.": "Contre [Riss:les] sous [Zwängung:sg].",
    "Gerade Länge bis vor den Rand": "Longueur droite jusque devant [Rand:le]",
    (
        "Geschnitten am Anschnitt und an {n} {n:Stelle|Stellen} auf der Schräge, je auf beiden Seiten; hier "
        "die massgebende."):
        (
            "[Schnitt:Pl] au nu et en {n} {n:endroit|endroits} sur la partie inclinée, chaque fois"
            " des deux côtés ; ici la déterminante."),
    (
        "Geschnitten d_v/2 um die Stütze und an {n} {n:Stelle|Stellen} weiter aussen auf der Schräge, je mit "
        "der kleinsten Höhe auf dem Schnitt; hier der massgebende."):
        (
            "[Nachweisschnitt:Pl] à d_v/2 autour [Stütze:du] et en {n} {n:endroit|endroits} plus à"
            " l’extérieur sur la partie inclinée, chacune avec la plus petite hauteur le long de "
            "[Nachweisschnitt:le] ; ici la déterminante."),
    (
        "Geschnitten d_v/2 vom Anschnitt und an {n} {n:Stelle|Stellen} weiter aussen auf der Schräge, je auf "
        "beiden Seiten; hier die massgebende."):
        (
            "[Schnitt:Pl] à d_v/2 du nu et en {n} {n:endroit|endroits} plus à l’extérieur sur la "
            "partie inclinée, chaque fois des deux côtés ; ici la déterminante."),
    "Gewicht an der Sohle": "Poids [Fundamentsohle:au]",
    "Gewicht der Auflast": "Poids de [Auflast:le]",
    "Gewicht des Fundaments": "Poids [Fundament:du]",
    "Gewicht von Fundament und Auflast, gleichmässig über die Sohle":
        "Poids de [Fundament:le] et de [Auflast:le], uniforme sur [Fundamentsohle:le]",
    "Grenzzustand Typ 1": "État limite de type 1",
    "Grösste Pressung": "Pression maximale",
    (
        "Grösste Pressung: die Fuge klafft zweiachsig – die Ebene hält N und beide Momente über "
        "der gedrückten Fläche"):
        (
            "Pression maximale : le joint de la base s’ouvre dans les deux directions – le plan "
            "reprend N et les deux [Moment:pl] sur la surface comprimée"),
    "Grösste Pressung: die Fuge klafft, ein Dreieck":
        "Pression maximale : le joint de la base s’ouvre, un triangle",
    "Grösster Abstand der Stäbe": "Entraxe maximal [Stab:des]",
    "Höhe am Rand": "Hauteur [Rand:au]",
    "Höhe am Schnitt, auf der Schräge": "Hauteur dans [Schnitt:le], sur la partie inclinée",
    "Höhe der Auflast über dem Fundament": "Hauteur de [Auflast:le] au-dessus de [Fundament:le]",
    "Höhe des Fundaments an der Stütze oder Wand":
        "Hauteur [Fundament:du] au droit [Stütze:du] ou [Wand:du]",
    (
        "Im Beton zählen nur die Lasten der Stütze: Gewicht und Auflast drücken gleichmässig und "
        "heben sich mit ihrer Pressung auf."):
        (
            "Dans [Beton:le], seules comptent [Last:les] [Stütze:du] : le poids et [Auflast:le] "
            "pressent uniformément et s’annulent avec leur pression."),
    "In einer Bodenplatte, oben bündig mit ihr": "Dans un radier, à fleur de sa face supérieure",
    "Kippen des Fundaments": "Basculement de [Fundament:le]",
    "Kippen, γ_G,inf nach Typ 1": "Basculement, γ_G,inf selon le type 1",
    "Kleinste Pressung": "Pression minimale",
    "Last der Stütze": "[Last:Sg] [Stütze:du]",
    "Last der Stütze oder Wand": "[Last:Sg] [Stütze:du] ou [Wand:du]",
    "Lastbeiwert des Gewichts, günstig, für Grundbruch und Gleiten":
        "Coefficient de [Last:sg] du poids, favorable, pour [Grundbruch:le] et [Gleiten:le]",
    "Lastbeiwert des Gewichts, günstig, für das Kippen":
        "Coefficient de [Last:sg] du poids, favorable, pour le basculement",
    "Lastbeiwert des Gewichts, ungünstig": "Coefficient de [Last:sg] du poids, défavorable",
    "Lichter Abstand der Stäbe": "Distance libre entre [Stab:les]",
    "Länge der Schräge": "Longueur de la partie inclinée",
    "Länge der Sohle in x": "Longueur de [Fundamentsohle:le] en x",
    "Länge der Sohle in y": "Longueur de [Fundamentsohle:le] en y",
    "Länge x": "Longueur x",
    "Länge y": "Longueur y",
    "Massgebende Querkraft": "[Querkraft:Sg] déterminant",
    "Massgebende Rotation: die grössere": "[Verdrehung:Sg] déterminante : la plus grande",
    "Mindestbewehrung gegen Risse": "[Mindestbewehrung:Sg] contre la fissuration",
    "Mit dem Gewicht unter γ_G,inf drückt das Fundament nicht auf den Boden: Es hebt ab.":
        "Avec le poids sous γ_G,inf, [Fundament:le] ne presse pas sur [Boden:le] : elle se soulève.",
    (
        "Mit dem Gewicht unter γ_G,inf liegt die Resultierende nicht innerhalb der Sohle: Wie weit"
        " die Fuge klafft, lässt sich so nicht bestimmen."):
        (
            "Avec le poids sous γ_G,inf, la résultante ne se trouve pas à l’intérieur de "
            "[Fundamentsohle:le] : on ne peut ainsi pas déterminer jusqu’où le joint de la base "
            "s’ouvre."),
    (
        "Mit den Bemessungswerten der Lasten: Biegung, Querkraft, Durchstanzen, Kippen und die "
        "Kräfte für Grundbruch und Gleiten."):
        (
            "Avec [Bemessungswert:les] [Last:des] : [Biegung:sg], [Querkraft:sg], "
            "[Durchstanzen:sg], basculement et les forces pour [Grundbruch:le] et [Gleiten:le]."),
    "Mittlere Dicke, Volumen durch Fläche der Sohle":
        "Épaisseur moyenne, volume divisé par l’aire de [Fundamentsohle:le]",
    "Mittlere Pressung, für die Setzung": "Pression moyenne, pour [Setzung:le]",
    "Moment am Schnitt": "[Moment:Sg] dans [Schnitt:le]",
    "Moment am Schnitt, je Meter Breite": "[Moment:Sg] dans [Schnitt:le], par mètre de largeur",
    "Moment an der Sohle": "[Moment:Sg] [Fundamentsohle:au]",
    "Moment an der Sohle, mit dem Moment des Gewichts":
        "[Moment:Sg] [Fundamentsohle:au], y compris [Moment:le] du poids",
    "Moment aus der Pressung jenseits des Schnitts":
        "[Moment:Sg] dû à la pression au-delà de [Schnitt:le]",
    "Moment gegen Biegewiderstand oben":
        "[Moment:Sg] face à [Biegewiderstand:le] avec traction en haut",
    "Moment oben am Anschnitt": "[Moment:Sg] avec traction en haut, au nu",
    "Neigung der Seiten gegen die Waagrechte": "Inclinaison des côtés sur l’horizontale",
    "Normalkraft an der Sohle": "[Normalkraft:Sg] [Fundamentsohle:au]",
    "Normalkraft an der Sohle, Gewicht mit γ_G,inf nach Typ 1":
        "[Normalkraft:Sg] [Fundamentsohle:au], poids avec γ_G,inf selon le type 1",
    "Normalkraft an der Sohle, im Gebrauch": "[Normalkraft:Sg] [Fundamentsohle:au], en service",
    "Obere Bewehrung": "[Bewehrung:Sg] supérieure",
    "Ohne Druck an der Sohle hebt das Fundament ab.":
        "Sans compression [Fundamentsohle:au], [Fundament:le] se soulève.",
    (
        "Ohne Durchstanzbewehrung nicht erfüllt: Es bräuchte eine Durchstanzbewehrung oder ein "
        "dickeres Fundament."):
        (
            "Non satisfaite sans [Durchstanzbewehrung:sg] : il faudrait [Durchstanzbewehrung:un] "
            "ou [Fundament:un] plus épaisse."),
    "Ohne Durchstanzbewehrung.": "Sans [Durchstanzbewehrung:sg].",
    "Ohne Moment der Stütze keine Ausmitte": "Sans [Moment:sg] [Stütze:du], pas d’[Ausmitte:sg]",
    "Ohne obere Bewehrung bleibt die Oberseite unbewehrt: Risse dort begrenzt nichts.":
        (
            "Sans [Bewehrung:sg] supérieure, la face supérieure reste non armée : rien n’y limite "
            "[Riss:les]."),
    "Pressung gegen erhöhte Druckfestigkeit": "Pression face à [Druckfestigkeit:le] majorée",
    "Pressung innerhalb des Schnitts": "Pression à l’intérieur de la [Nachweisschnitt:sg]",
    "Pressung unter der Stütze": "Pression sous [Stütze:le]",
    "Quader": "Bloc",
    "Quasi-ständig: die Resultierende im Kern und die Pressung für die Setzung.":
        (
            "Quasi permanent : la résultante dans [Querschnittskern:le] et la pression pour "
            "[Setzung:le]."),
    "Querkraft aus der Pressung jenseits des Schnitts":
        "[Querkraft:Sg] dû à la pression au-delà de [Schnitt:le]",
    "Querkraft der Bodenplatte": "[Querkraft:Sg] du radier",
    "Querkraft gegen Widerstand": "[Querkraft:Sg] face à [Widerstand:le]",
    "Querkraftwiderstand über die ganze Breite": "[Querkraftwiderstand:Sg] sur toute la largeur",
    "Querschnitt des Fundaments": "[Querschnitt:Sg] [Fundament:du]",
    "Raumlast der Auflast": "[Raumlast:Sg] de [Auflast:le]",
    "Relative Steifigkeit": "[Steifigkeit:Sg] relative",
    "Resultierende im Kern": "Résultante dans [Querschnittskern:le]",
    "Rissaktive Dicke, höchstens 0.5 m":
        "Épaisseur active vis-à-vis de la fissuration, au plus 0.5 m",
    "Risskraft der gezogenen Hälfte, je Meter":
        "Force de fissuration de la moitié tendue, par mètre",
    "Rissmoment": "[Rissmoment:Sg]",
    "Rissmoment, je Meter": "[Rissmoment:Sg], par mètre",
    "Rotation in {k}, mit m_sd/m_Rd = 1": "[Verdrehung:Sg] en {k}, avec m_sd/m_Rd = 1",
    "Schnitt am Anschnitt, auf der Seite +{r}": "[Schnitt:Sg] au nu, du côté +{r}",
    "Schnitt am Anschnitt, auf der Seite −{r}": "[Schnitt:Sg] au nu, du côté −{r}",
    "Schnitt auf der Schräge, auf der Seite +{r}":
        "[Schnitt:Sg] sur la partie inclinée, du côté +{r}",
    "Schnitt auf der Schräge, auf der Seite −{r}":
        "[Schnitt:Sg] sur la partie inclinée, du côté −{r}",
    "Schnitt d_v/2 vom Anschnitt, auf der Seite +{r}": "[Schnitt:Sg] à d_v/2 du nu, du côté +{r}",
    "Schnitt d_v/2 vom Anschnitt, auf der Seite −{r}": "[Schnitt:Sg] à d_v/2 du nu, du côté −{r}",
    "Schnitt in der Bodenplatte.": "[Schnitt:Sg] dans le radier.",
    "Schnitt in der Platte, 0.5·d_v vor der einspringenden Ecke, von der Achse":
        "[Schnitt:Sg] dans le radier, à 0.5·d_v avant [Ecke:le] rentrant, depuis [Achse:le]",
    "Schwerpunkt des Blocks unter dem gedrückten Rand":
        "[Schwerpunkt:Sg] du bloc sous [Rand:le] comprimé",
    "Seite der Verteilfläche": "Côté de la surface de répartition",
    "Sohle – {name} ({art})": "[Fundamentsohle:Sg] – {name} ({art})",
    "Sohle, je Meter": "[Fundamentsohle:Sg], par mètre",
    "Statische Höhe bis zur Mitte beider unteren Lagen":
        "[statische Höhe:Sg] jusqu’au milieu des deux nappes inférieures",
    "Statische Höhe der Bodenplatte, bis zur Mitte ihrer unteren Lagen":
        "[statische Höhe:Sg] du radier, jusqu’au milieu de ses nappes inférieures",
    "Statische Höhe oben, bis zur Mitte beider Lagen":
        "[statische Höhe:Sg] en haut, jusqu’au milieu des deux nappes",
    "Statische Höhe, die Lage zuunterst": "[statische Höhe:Sg], la nappe la plus basse",
    "Statische Höhe, die Lage über der anderen":
        "[statische Höhe:Sg], la nappe au-dessus de l’autre",
    "Statische Höhe, die kleinste auf dem Schnitt":
        "[statische Höhe:Sg], la plus petite le long de [Nachweisschnitt:le]",
    "Steifigkeit gegenüber dem Boden": "[Steifigkeit:Sg] vis-à-vis [Boden:du]",
    "Streifenfundament": "[Fundament:Sg] filante",
    "Teilung der Bewehrung oben": "[Teilung:Sg] de [Bewehrung:le] supérieure",
    "Teilung der Bewehrung unten in x": "[Teilung:Sg] de [Bewehrung:le] inférieure en x",
    "Teilung der Bewehrung unten in y": "[Teilung:Sg] de [Bewehrung:le] inférieure en y",
    "Teilung der Längsbewehrung unten": "[Teilung:Sg] de [Längsbewehrung:le] inférieure",
    "Teilung der Querbewehrung unten": "[Teilung:Sg] de [Bewehrung:le] transversale inférieure",
    "Teilung längs": "[Teilung:Sg] longitudinal",
    "Teilung oben": "[Teilung:Sg] supérieur",
    "Teilung quer": "[Teilung:Sg] transversal",
    "Teilung x": "[Teilung:Sg] x",
    "Teilung y": "[Teilung:Sg] y",
    "Tiefe des Spannungsblocks": "Hauteur [Spannungsblock:du]",
    "Tiefe des Spannungsblocks, je Meter": "Hauteur [Spannungsblock:du], par mètre",
    (
        "Tiefe des Spannungsblocks: so tief, dass die Breite des Querschnitts oben die gedrückte "
        "Fläche deckt"):
        (
            "Hauteur [Spannungsblock:du] : telle que la largeur de [Querschnitt:le] en haut couvre"
            " la surface comprimée"),
    (
        "Tiefe des Spannungsblocks: so tief, dass die Breite des Querschnitts unten die gedrückte "
        "Fläche deckt"):
        (
            "Hauteur [Spannungsblock:du] : telle que la largeur de [Querschnitt:le] en bas couvre "
            "la surface comprimée"),
    "Trog": "Évasé",
    "Trägheitsmoment des Querschnitts am Anschnitt":
        "[Trägheitsmoment:Sg] de [Querschnitt:le] au nu",
    (
        "Umfang des Schnitts, so weit er in der Sohle liegt; an Seiten über 3·d_v zählen je "
        "1.5·d_v von der Ecke"):
        (
            "Périmètre de [Nachweisschnitt:le], dans la mesure où elle se trouve à l’intérieur de "
            "[Fundamentsohle:le] ; sur les côtés de plus de 3·d_v, seuls comptent 1.5·d_v depuis "
            "chaque [Ecke:sg]"),
    "Umfang des Schnitts; an Seiten über 3·d_v zählen je 1.5·d_v von der Ecke":
        (
            "Périmètre de [Nachweisschnitt:le] ; sur les côtés de plus de 3·d_v, seuls comptent "
            "1.5·d_v depuis chaque [Ecke:sg]"),
    "Unter der Stütze oder Wand.": "Sous [Stütze:le] ou [Wand:le].",
    "Verteilfläche, b_1 = b_0 + a_1 − a_0": "Surface de répartition, b_1 = b_0 + a_1 − a_0",
    "Vertiefung der Bodenplatte": "Surépaisseur du radier",
    "Volumen des Fundaments": "Volume [Fundament:du]",
    "Von der Achse bis zum Rand in {k}": "De [Achse:le] [Rand:au] en {k}",
    "Was die Bewehrung unter der zulässigen Spannung trägt":
        "Ce que [Bewehrung:le] reprend sous [Spannung:le] admissible",
    (
        "Wirksame statische Höhe, über die Breite gemittelt: die Oberseite fällt auch quer zum "
        "Schnitt"):
        (
            "[statische Höhe:Sg] efficace, moyennée sur la largeur : la face supérieure descend "
            "aussi transversalement à [Schnitt:le]"),
    "Zugkraft der fliessenden Bewehrung": "[Zugkraft:Sg] de [Bewehrung:le] plastifiée",
    (
        "Zur Vertiefung zählt, was über ihrem Umriss an der Unterkante der Platte liegt, die "
        "Platte darüber eingeschlossen."):
        (
            "La surépaisseur comprend ce qui se trouve au-dessus de son contour à la face "
            "inférieure du radier, y compris le radier au-dessus."),
    (
        "Zur Vertiefung zählt, was über ihrem Umriss an der Unterkante der Platte liegt; die "
        "Platte liegt auf der Seite +x."):
        (
            "La surépaisseur comprend ce qui se trouve au-dessus de son contour à la face "
            "inférieure du radier ; le radier se trouve du côté +x."),
    "Zusammendrückungsmodul": "Module de compressibilité",
    "Zusammendrückungsmodul des Baugrunds": "Module de compressibilité [Baugrund:du]",
    "auf beiden Seiten": "des deux côtés",
    "auf einer Seite": "d’un seul côté",
    "d_v/2 vom Anschnitt.": "À d_v/2 du nu.",
    "für die Steifigkeit des Fundaments gegenüber dem Boden":
        "pour [Steifigkeit:le] [Fundament:du] vis-à-vis [Boden:du]",
    "geneigt": "inclinés",
    "günstig, γ_G,inf": "favorable, γ_G,inf",
    "in beiden Richtungen derselbe": "le même dans les deux directions",
    "rechteckig": "rectangulaire",
    "rund": "circulaire",
    "senkrecht": "verticaux",
    "ungünstig, γ_G,sup": "défavorable, γ_G,sup",
    "unten, {richtung}": "bas, {richtung}",
    "von der Sohle bis zur Oberkante": "de [Fundamentsohle:le] jusqu’à la face supérieure",
    "wo die Oberseite zu fallen beginnt, vom Rand der Stütze aus":
        "là où la face supérieure commence à descendre, mesuré depuis [Rand:le] [Stütze:du]",
    "{was}: {name}": "{was} : {name}",
    "Örtliche Pressung": "Pression localisée",
    "Ø längs": "Ø longitudinal",
    "Ø oben": "Ø supérieur",
    "Ø quer": "Ø transversal",
    "Ø x": "Ø x",
    "Ø y": "Ø y",
    "Überdeckung am Rand, vor den Stabenden":
        "[Betonüberdeckung:Sg] [Rand:au], devant les extrémités [Stab:des]",
    "Überdeckung seitlich": "[Betonüberdeckung:Sg] latéral",
    "Überdeckung unter der Lage": "[Betonüberdeckung:Sg] sous la nappe",
    "über der Oberkante an der Stütze; 0 ohne Auflast":
        "au-dessus de la face supérieure au droit [Stütze:du] ; 0 sans [Auflast:sg]",
    "γ_G,inf": "γ_G,inf",
    "γ_G,inf Kippen": "γ_G,inf basculement",
    "γ_G,sup": "γ_G,sup",
    "Kippen|fundament": "Basculement",
    (
        "Die Lasten der Stütze nimmt der Nachweis, wie die Kombination sie gibt. Fürs Kippen "
        "gehören sie in eine Kombination nach Typ 1 ({stelle}): Mit Werten nach Typ 2, etwa N mit "
        "1.35·G, wäre die haltende Normalkraft zu gross."):
        (
            "[Nachweis:Le] prend [Last:les] [Stütze:du] telles que la combinaison les donne. Pour "
            "le basculement, elles doivent figurer dans une combinaison selon le type 1 "
            "({stelle}) : avec des valeurs selon le type 2, par exemple N avec 1.35·G, "
            "[Normalkraft:le] stabilisant serait trop grand."),
    "Raumlast": "[Raumlast:Sg]",
    "Kräfte und Pressung an der Sohle": "Forces et pression [Fundamentsohle:au]",
    "Abstand der Stäbe und Bewehrung quer zur anderen halten die Regeln ein.":
        (
            "[Teilung:Le] [Stab:des] et [Bewehrung:le] transversale à l’autre nappe respectent les"
            " règles."),
    "Am Rand aufgebogen, so hoch es geht": "Relevé [Rand:au], aussi haut que possible",
    "Am Rand aufgebogen, so hoch es geht – oben mit der Überdeckung von unten":
        "Relevé [Rand:au], aussi haut que possible – en haut avec [Betonüberdeckung:le] du bas",
    "Am Rand aufgebogen: Der lotrechte Schenkel bringt den Rest":
        "Relevé [Rand:au] : le retour vertical apporte le reste",
    "Auflast nur ausserhalb der Wand, auf der Seite ohne Platte":
        "[Auflast:Sg] seulement à l’extérieur de [Wand:le], du côté sans radier",
    "Das Fundament ist starr, K ≥ {grenze} ({stelle}): Es drückt eben auf den Boden.":
        (
            "[Fundament:Le] est rigide, K ≥ {grenze} ({stelle}) : elle presse sur [Boden:le] selon"
            " une répartition plane."),
    "Der Schnitt in der Platte liegt ausserhalb der Sohle: Durch ihn geht keine Pressung.":
        (
            "[Schnitt:Le] dans le radier se trouve à l’extérieur de [Fundamentsohle:le] : aucune "
            "pression ne la traverse."),
    "Der Schnitt in der Platte umschliesst die ganze Sohle: Durch ihn geht keine Pressung.":
        (
            "[Nachweisschnitt:Le] dans le radier entoure toute [Fundamentsohle:le] : aucune "
            "pression ne la traverse."),
    (
        "Die Bewehrung in {r} ist weniger als {anteil:.0f} % derjenigen in {q}: {a:.0f} gegen "
        "{b:.0f} mm²/m ({stelle})."):
        (
            "[Bewehrung:Le] en {r} est inférieure à {anteil:.0f} % de celle en {q} : {a:.0f} "
            "contre {b:.0f} mm²/m ({stelle})."),
    "Die Fuge klafft nur innerhalb des Anschnitts: Oben zieht nichts.":
        "Le joint de la base ne s’ouvre qu’à l’intérieur du nu : rien ne tire en haut.",
    (
        "Die Längsbewehrung ist weniger als {anteil:.0f} % der Querbewehrung: {a:.0f} gegen "
        "{b:.0f} mm²/m ({stelle})."):
        (
            "[Längsbewehrung:Le] est inférieure à {anteil:.0f} % de [Bewehrung:le] transversale : "
            "{a:.0f} contre {b:.0f} mm²/m ({stelle})."),
    (
        "Die Querbewehrung lässt sich im Fundament nicht ganz verankern: Auch aufgebogen und oben "
        "über die ganze Breite fehlen {fehlt:.0f} mm."):
        (
            "[Bewehrung:Le] transversale ne peut pas être entièrement ancrée dans [Fundament:le] :"
            " même relevée et prolongée en haut sur toute la largeur, il manque {fehlt:.0f} mm."),
    "Die Stäbe enden gerade: Die Länge bis vor den Rand fasst l_bd.":
        "[Stab:Les] se terminent droit : la longueur jusqu’[Rand:au] suffit pour l_bd.",
    (
        "Die Stäbe in {r} lassen sich im Fundament nicht ganz verankern: Auch aufgebogen und oben "
        "über die ganze Breite fehlen {fehlt:.0f} mm."):
        (
            "[Stab:Les] en {r} ne peuvent pas être entièrement ancrées dans [Fundament:le] : même "
            "relevées et prolongées en haut sur toute la largeur, il manque {fehlt:.0f} mm."),
    (
        "Die Stäbe liegen weiter auseinander, als die Norm vorsieht: {zeichen} = {s:.0f} mm, "
        "höchstens {s_max:.0f} mm ({stelle})."):
        (
            "[Stab:Les] sont plus espacées que ne le prévoit [Norm:le] : {zeichen} = {s:.0f} mm, "
            "au plus {s_max:.0f} mm ({stelle})."),
    (
        "Die Vertiefung liegt im Gebäude: Über ihr liegt kein Boden, das Gewicht ist das des "
        "Fundaments."):
        (
            "La surépaisseur se trouve dans [Gebäude:le] : il n’y a pas de [Boden:sg] au-dessus, "
            "et le poids est celui de [Fundament:le]."),
    "Jeder Stab ist so lang, dass er f_yd verankert, auch wo er weniger trägt.":
        "Chaque [Stab:sg] est assez longue pour ancrer f_yd, même là où elle porte moins.",
    "Oben weitergeführt: der Rest": "Prolongé en haut : le reste",
    "Pressung unter der Sohle innerhalb des Schnitts":
        "Pression sous [Fundamentsohle:le] à l’intérieur de [Nachweisschnitt:le]",
    "Querkraft am Schnitt: die Pressung unter der Sohle jenseits von ihm":
        (
            "[Querkraft:Sg] dans [Schnitt:le] : la pression sous [Fundamentsohle:le] au-delà de "
            "celle-ci"),
    "Querkraft durch den Schnitt: die Pressung unter der Sohle ausserhalb":
        (
            "[Querkraft:Sg] à travers [Nachweisschnitt:le] : la pression sous [Fundamentsohle:le] "
            "à l’extérieur"),
    "Regeln der Bewehrung": "Règles de [Bewehrung:le]",
    "Stabenden": "Extrémités [Stab:des]",
    "Stabenden in {r}": "Extrémités [Stab:des] en {r}",
    "ausserhalb der Wand, über der Oberkante; 0 ohne Auflast":
        "à l’extérieur de [Wand:le], au-dessus de la face supérieure ; 0 sans [Auflast:sg]",
    "Ø unten": "Ø inférieur",
    (
        "Das Fundament ist gegenüber dem Boden nicht starr, K < {grenze} ({stelle}): Die Pressung "
        "ist nicht eben, und die Setzung rechnet schlaff, unter der Mitte."):
        (
            "[Fundament:Le] n’est pas rigide vis-à-vis [Boden:du], K < {grenze} ({stelle}) : la "
            "pression n’est pas plane, et [Setzung:le] se calcule comme souple, sous le centre."),
    (
        "Moment des Gewichts um die Mitte der Sohle: Platte und Auflast liegen je nur auf einer "
        "Seite"):
        (
            "[Moment:Sg] du poids autour du centre de [Fundamentsohle:le] : le radier et "
            "[Auflast:le] ne se trouvent chacun que d’un côté"),
    (
        "Das Fundament ist mit h = {h:g} m zu dünn: Überdeckung und Stäbe brauchen {tiefe:.3f} m. "
        "Es muss dicker sein."):
        (
            "[Fundament:le] est trop mince avec h = {h:g} m : [Betonüberdeckung:le] et [Stab:les] "
            "demandent {tiefe:.3f} m. L’épaisseur doit être plus grande."),
}
