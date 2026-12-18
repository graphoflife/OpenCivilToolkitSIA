# Die Sätze aus web/js/bo*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Absenkung {name}": "Abaissement {name}",
    (
        "Absenkung – der Spiegel nach einer raschen Absenkung, Punkt um Punkt von Rand zu Rand, "
        "nirgends höher als das Grundwasser"):
        (
            "Abaissement – le niveau après un abaissement rapide, point par point de [Rand:sg] en "
            "[Rand:sg], nulle part plus haut que [Grundwasser:le]"),
    "Anker {name}: {werte}": "[Anker:Sg] {name} : {werte}",
    "Anker – vom Kopf bis zum Ende seines Verankerungskörpers; seine Werte gibt die Leiste":
        (
            "[Anker:Sg] – de la tête jusqu’à la fin de son bulbe [Verankerung:de] ; le panneau "
            "latéral donne ses valeurs"),
    "Anker, kräftig sein Verankerungskörper": "[Anker:Sg], son bulbe [Verankerung:de] en gras",
    "Boden: {boden}": "[Boden:Sg] : {boden}",
    "Das ungünstigste Gleitpolygon vom Kreis des Suchrasters {name} aus, nach Janbu":
        (
            "Le polygone de [Gleiten:sg] le plus défavorable à partir du cercle de la grille de "
            "recherche {name}, selon Janbu"),
    "Das ungünstigste Gleitpolygon von dort aus, nach Janbu: {urteil}":
        "Le polygone de [Gleiten:sg] le plus défavorable à partir de là, selon Janbu : {urteil}",
    "Den Mittelpunkt verschiebt man mit V.": "Le centre se déplace avec V.",
    "Der Kreis wird nachgewiesen": "Le cercle est vérifié",
    (
        "Der Kreis wird nicht nachgewiesen: jeder Gleitkörper eines Suchrasters, der zur Hälfte "
        "oder mehr in seinem liegt, fällt aus der Suche"):
        (
            "Le cercle n’est pas vérifié : toute [Gleitkörper:sg] d’une grille de recherche située"
            " pour moitié ou plus dans la sienne sort de la recherche"),
    "Der Radius um den Mittelpunkt": "Le rayon autour du centre",
    "Der Tragwiderstand, charakteristisch – der kleinere von innerem und äusserem":
        "[Widerstand:Le] caractéristique – la plus petite de l’interne et de l’externe",
    "Der ungünstigste Kreis des Suchrasters {name}, r = {r} m":
        "Le cercle le plus défavorable de la grille de recherche {name}, r = {r} m",
    "Der ungünstigste Kreis: Mittelpunkt ({x}, {y}), r = {r} m. {urteil}":
        "Le cercle le plus défavorable : centre ({x}, {y}), r = {r} m. {urteil}",
    "Die Ecken verschiebt man mit V.": "[Ecke:Les] se déplacent avec V.",
    "Die Festsetzkraft, mit der der Anker vorgespannt wird":
        "La force de blocage avec laquelle [Anker:le] est précontraint",
    "Diesen Kreis ausschliessen": "Exclure ce cercle",
    (
        "Er hält einen Gleitkörper, an dem sein Kopf liegt und dessen Gleitfläche ihn kreuzt: ganz"
        " vor dem Verankerungskörper, in ihm linear weniger. Die Enden verschiebt man mit V."):
        (
            "Il retient [Gleitkörper:un] contre laquelle se trouve sa tête et dont "
            "[Gleitfläche:le] le croise : entièrement devant le bulbe [Verankerung:de], "
            "linéairement moins dans celui-ci. Les extrémités se déplacent avec V."),
    "F je Mittelpunkt eines Suchrasters: {von}": "F par centre d’une grille de recherche : {von}",
    "Gerechnet nach Janbu. Die Punkte verschiebt man mit V.":
        "Calculé selon Janbu. Les points se déplacent avec V.",
    "Gezeichnetes": "Éléments dessinés",
    "Gleitfläche, parallel zum Gelände": "[Gleitfläche:Sg], parallèle au terrain",
    "Gleitfläche, {urteil}": "[Gleitfläche:Sg], {urteil}",
    "Gleitkreis {name}, r = {r} m": "Cercle de [Gleiten:sg] {name}, r = {r} m",
    "Gleitkreis – seinen Mittelpunkt setzen; den Radius gibt das Feld r in der Leiste":
        (
            "Cercle de [Gleiten:sg] – placer son centre ; le champ r du panneau latéral donne le "
            "rayon"),
    "Gleitkörper ausgeschlossen": "[Gleitkörper:Sg] exclue",
    "Gleitpolygon {name}, nach Janbu": "Polygone de [Gleiten:sg] {name}, selon Janbu",
    (
        "Gleitpolygon – die Gleitfläche Punkt um Punkt, etwa längs einer weichen Schicht; "
        "gerechnet nach Janbu. Beide Enden auf oder über dem Gelände"):
        (
            "Polygone de [Gleiten:sg] – [Gleitfläche:le] point par point, par exemple le long "
            "d’une couche molle ; calculé selon Janbu. Les deux extrémités sur ou au-dessus du "
            "terrain"),
    "Grundwasser nach der raschen Absenkung": "[Grundwasser:Sg] après l’abaissement rapide",
    "Grundwasser – der Spiegel, Punkt um Punkt von einem Rand des Schnitts zum anderen":
        "[Grundwasser:Sg] – le niveau, point par point d’[Rand:un] de [Schnitt:le] à l’autre",
    "Grundwasserspiegel {name}": "[Grundwasserspiegel:Sg] {name}",
    "Grundwasserspiegel, hangparallel strömend":
        "[Grundwasserspiegel:Sg], écoulement parallèle au versant",
    "Hier kreuzt die Gleitfläche eine Wand oder einen Anker, der hält, mit ΔR_d":
        "Ici [Gleitfläche:le] croise [Wand:un] ou [Anker:un] qui retient, avec ΔR_d",
    "Hält keinen der gerechneten Gleitkörper – dazu muss eine Gleitfläche sie kreuzen.":
        (
            "Ne retient aucune des [Gleitkörper:pl] calculées – pour cela, [Gleitfläche:un] doit "
            "la croiser."),
    (
        "Hält keinen der gerechneten Gleitkörper – dazu muss sein Kopf an einem liegen und dessen "
        "Gleitfläche ihn kreuzen."):
        (
            "Ne retient aucune des [Gleitkörper:pl] calculées – pour cela, sa tête doit se trouver"
            " contre l’une d’elles et sa [Gleitfläche:sg] doit le croiser."),
    "Hält {liste}.": "Retient {liste}.",
    (
        "Ihr oberes Ende ist ihr Kopf. Kreuzt eine Gleitfläche sie, hält ihr Teil darunter. Die "
        "Enden verschiebt man mit V."):
        (
            "Son extrémité supérieure est sa tête. Si [Gleitfläche:un] la croise, sa partie "
            "inférieure retient. Les extrémités se déplacent avec V."),
    (
        "In der Regel 0.8 bis 1.1 (SIA 267, Gl. (59)): wie viel von P_0 im Grenzzustand im Anker "
        "steckt"):
        (
            "En général 0.8 à 1.1 (SIA 267, éq. (59)) : quelle part de P_0 se trouve dans "
            "[Anker:le] à l’état limite"),
    "Last auf dem Gelände": "[Last:Sg] sur le terrain",
    "Last {name}: {wort}": "[Last:Sg] {name} : {wort}",
    (
        "Last – von einem Ende zum anderen; sie liegt lotrecht auf dem Gelände zwischen ihnen, q "
        "und ihre Art gibt die Leiste"):
        (
            "[Last:Sg] – d’une extrémité à l’autre ; elle agit verticalement sur le terrain entre "
            "elles, le panneau latéral donne q et son type"),
    (
        "Legt einen Gleitkreis an, der ausschliesst: der nächste ungünstigste Kreis des Rasters "
        "steht da"):
        (
            "Crée un cercle de [Gleiten:sg] qui exclut : le cercle suivant le plus défavorable de "
            "la grille apparaît"),
    "Lotrecht, gleichmässig verteilt, je m² Grundriss":
        "Verticale, uniformément répartie, par m² de [Grundriss:sg]",
    (
        "Nach einer raschen Absenkung steht das freie Wasser bis hier; im Boden darüber folgt es "
        "nicht so rasch, der Porenwasserdruck gilt dort vom Gelände an. Ihre Punkte verschiebt man"
        " mit V."):
        (
            "Après un abaissement rapide, l’eau libre arrive jusqu’ici ; dans [Boden:le] au-dessus, "
            "elle ne suit pas aussi vite, la pression interstitielle y vaut depuis le terrain. Ses"
            " points se déplacent avec V."),
    (
        "Nicht nachgewiesen: jeder Gleitkörper eines Suchrasters, der zur Hälfte oder mehr in "
        "seinem liegt, fällt aus der Suche."):
        (
            "Non vérifié : toute [Gleitkörper:sg] d’une grille de recherche située pour moitié ou "
            "plus dans la sienne sort de la recherche."),
    "Nie unter 1.35 (SIA 267, Gl. (57))": "Jamais inférieur à 1.35 (SIA 267, éq. (57))",
    "Noch kein Ergebnis: der Hang rechnet, sobald nichts mehr fehlt.":
        "Pas encore de [Ergebnis:sg] : le versant se calcule dès que plus rien ne manque.",
    "Ob Wasser im Hang strömt – und wenn, parallel zu ihm":
        "Si de l’eau s’écoule dans le versant – et si oui, parallèlement à celui-ci",
    "Ob der Kreis nachgewiesen wird oder die Suche der Suchraster begrenzt":
        "Si le cercle est vérifié ou limite la recherche des grilles de recherche",
    (
        "Ob vom ungünstigsten Kreis aus auch ein Gleitpolygon gesucht wird, nach Janbu – in "
        "geschichtetem Boden lässt SIA 267, 14.4.3.4 Kreise allein nicht gelten"):
        (
            "Si un polygone de [Gleiten:sg] selon Janbu est aussi recherché à partir du cercle le "
            "plus défavorable – dans [Boden:un] stratifié, SIA 267, 14.4.3.4 n’admet pas les cercles "
            "seuls"),
    (
        "Ob vom ungünstigsten Kreis des Rasters aus Mittelpunkt und Radius verschoben werden, bis "
        "kein Kreis daneben ungünstiger ist"):
        (
            "Si le centre et le rayon sont déplacés à partir du cercle le plus défavorable de la "
            "grille jusqu’à ce qu’aucun cercle voisin ne soit plus défavorable"),
    "Rechnung": "[Berechnung:Sg]",
    "Schicht {name}: {boden}": "Couche {name} : {boden}",
    (
        "Schicht – die Linie ihrer Oberkante, Punkt um Punkt von einem Rand des Schnitts zum "
        "anderen; die oberste ist das Gelände"):
        (
            "Couche – la ligne de sa limite supérieure, point par point d’[Rand:un] de "
            "[Schnitt:le] à l’autre ; la plus haute est le terrain"),
    "Schliesst aus: nicht nachgewiesen, begrenzt die Suche":
        "Exclut : non vérifié, limite la recherche",
    (
        "Sie liegt auf dem Gelände zwischen den x ihrer Enden, wo immer diese stehen. Die Enden "
        "verschiebt man mit V."):
        (
            "Elle agit sur le terrain entre les x de ses extrémités, où qu’elles se trouvent. Les "
            "extrémités se déplacent avec V."),
    "Suchraster {name}": "Grille de recherche {name}",
    "Suchraster {name}: je Mittelpunkt das kleinste F seiner Radien":
        "Grille de recherche {name} : par centre le plus petit F de ses rayons",
    (
        "Suchraster – ein Viereck aus zwei Ecken, darin die Mittelpunkte der Kreise; ihre Zahl und"
        " die Radien gibt die Leiste"):
        (
            "Grille de recherche – un rectangle défini par deux [Ecke:pl], contenant les centres "
            "des cercles ; le panneau latéral donne leur nombre et les rayons"),
    "Unter dem Spiegel zählt jede Schicht gesättigt, mit γ_g. Seine Punkte verschiebt man mit V.":
        (
            "Sous le niveau, chaque couche compte comme saturée, avec γ_g. Ses points se déplacent"
            " avec V."),
    "Wand {name}, Widerstand {widerstand}: {werte}":
        "[Wand:Sg] {name}, [Widerstand:sg] {widerstand} : {werte}",
    "Wand – etwa ein Baugrubenabschluss, vom Kopf zum Fuss; ihren Widerstand gibt die Leiste":
        (
            "[Wand:Sg] – par exemple une enceinte de fouille, de la tête au pied ; le panneau "
            "latéral donne sa [Widerstand:sg]"),
    "Wie lang sein Verankerungskörper ist: das letzte Stück des Ankers":
        "Longueur de son bulbe [Verankerung:de] : la dernière partie [Anker:du]",
    "Wie lange die Last liegt – und so, wie sie zählt":
        "Combien de temps [Last:le] agit – et donc comment elle compte",
    "Wie weit die Anker einer Reihe auseinander liegen, quer zum Schnitt":
        "Écart entre [Anker:les] d’une rangée, perpendiculairement à [Schnitt:le]",
    "Woher der Widerstand der Wand gegen einen Gleitkörper kommt":
        "D’où vient [Widerstand:le] de [Wand:le] contre [Gleitkörper:un]",
    "Zweck": "But",
    "ausschliessen": "exclure",
    (
        "die Kräfte zwischen den Lamellen heben sich auf: eine Lamelle genügt, und ein Verfahren "
        "braucht es nicht – F ist ihr Scherwiderstand R durch das, was sie treibt, T"):
        (
            "les forces entre [Lamelle:les] s’annulent : une [Lamelle:sg] suffit, et aucune "
            "[Verfahren:sg] n’est nécessaire – F est sa [Widerstand:sg] [Schub:au] R divisée par "
            "ce qui la pousse, T"),
    (
        "drainiert mit φ'_k und c'_k oder undrainiert mit s_u,k, dazu γ über und γ_g unter dem "
        "Grundwasser – wie bei einer Schicht"):
        (
            "drainé avec φ'_k et c'_k ou non drainé avec s_u,k, plus γ au-dessus et γ_g au-dessous"
            " de [Grundwasser:le] – comme pour une couche"),
    (
        "ein Hang, der sich nach beiden Seiten ohne Ende gleich fortsetzt, mit einer Gleitfläche "
        "parallel zum Gelände – etwa eine lange, flache Rutschung; Lasten, Wände und Anker hat er "
        "keine"):
        (
            "un versant qui se prolonge à l’identique sans fin des deux côtés, avec "
            "[Gleitfläche:un] parallèle au terrain – par exemple un long [Gleiten:sg] de terrain "
            "peu profond ; il n’a ni [Last:pl], ni [Wand:pl], ni [Anker:pl]"),
    "nachweisen": "vérifier",
    (
        "ohne, oder parallel zum Hang strömend, sein Spiegel t_w lotrecht unter dem Gelände; liegt"
        " er nicht über der Gleitfläche, zählt er nicht"):
        (
            "sans, ou s’écoulant parallèlement au versant, son niveau t_w verticalement sous le "
            "terrain ; s’il ne se trouve pas au-dessus de [Gleitfläche:le], il ne compte pas"),
    (
        "was im Schnitt gezeichnet ist, bleibt und rechnet wieder, sobald die Böschung «beliebig» "
        "ist"):
        (
            "ce qui est dessiné en [Schnitt:sg] reste et est recalculé dès que [Böschung:le] est "
            "« quelconque »"),
    "wie steil Gelände und Gleitfläche sind": "inclinaison du terrain et de [Gleitfläche:le]",
    "wie tief die Gleitfläche liegt, lotrecht unter dem Gelände":
        "profondeur de [Gleitfläche:le], verticalement sous le terrain",
    "{bis} und mehr": "{bis} et plus",
    "{koerper} mit ΔR_d = {delta} kN/m": "{koerper} avec ΔR_d = {delta} kN/m",
    "{name} · ausgeschlossen": "{name} · exclu",
    "{name}: {boden}": "{name} : {boden}",
    "{teil} {koerper} mit ΔR_d = {delta} kN/m": "{teil} {koerper} avec ΔR_d = {delta} kN/m",
    "{wort} – so viel hält {teil} dem Gleitkörper {koerper} entgegen":
        "{wort} – voilà ce que {teil} oppose à [Gleitkörper:le] {koerper}",
    "{name}: ΔR_d = {wert} kN/m": "{name} : ΔR_d = {wert} kN/m",
    "Der Boden – seine Raumlasten und seine Festigkeit stehen am Material":
        (
            "[Boden:Le] – ses [Raumlast:pl] et sa [Scherfestigkeit:sg] sont définies dans "
            "[Material:le]"),
}
