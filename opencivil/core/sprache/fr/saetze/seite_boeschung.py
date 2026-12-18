# Die Sätze aus web/js/boeschung*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Achsen": "[Achse:Pl]",
    "Auskeilen": "Biseautage",
    "Ausschliessen": "Exclure",
    "Das Grundwasser: seine Raumlast γ_w gibt den Porenwasserdruck":
        "[Grundwasser:Le] : sa [Raumlast:sg] γ_w donne la pression interstitielle",
    "Das Wasser wählt man hier, sobald ein Grundwasserspiegel gezeichnet ist.":
        "L’eau se choisit ici dès qu’[Grundwasserspiegel:un] est dessiné.",
    "Das Wasser wählt man hier, sobald es im Hang hangparallel strömt.":
        "L’eau se choisit ici dès qu’elle s’écoule parallèlement au versant.",
    "Ersatzkraft": "[Ersatzkraft:Sg]",
    "Farbfeld": "Champ de couleurs",
    "Gelände": "Terrain",
    (
        "Grenzzustand Typ 3 nach SIA 267, 5.2.1: was den Gleitkörper treibt, E_d, gegen den "
        "Widerstand längs seiner Gleitfläche, R_d"):
        (
            "État limite de type 3 selon SIA 267, 5.2.1 : ce qui entraîne [Gleitkörper:le], E_d, "
            "face à [Widerstand:le] le long de sa [Gleitfläche:sg], R_d"),
    "Im Schnitt gezeichnet – oder ein Hang, der sich ohne Ende gleich fortsetzt":
        "Dessiné en [Schnitt:sg] – ou un versant qui se prolonge à l’identique sans fin",
    "Noch keine Schicht.": "Pas encore de couche.",
    "Ob die Böschung auch in der Bemessungssituation Erdbeben nachgewiesen wird":
        "Si [Böschung:le] est aussi vérifié dans la situation de [Bemessung:sg] [Erdbeben:sg]",
    "Partialfaktoren": "[Partialfaktor:Pl]",
    "Polygon {wert}": "Polygone {wert}",
    "SIA 267, Tabelle 1: tan φ' durch γ_φ, c' durch γ_c, s_u durch γ_cu":
        "SIA 267, tableau 1 : tan φ' divisé par γ_φ, c' par γ_c, s_u par γ_cu",
    "SIA 267, Tabelle 2: je nachdem, wie weit sich Böschung oder Wand verschieben dürfen":
        (
            "SIA 267, tableau 2 : selon la distance dont [Böschung:le] ou [Wand:le] peuvent se "
            "déplacer"),
    "SIA 267, Tabelle 3: je nach Grösse des Bruchkörpers":
        "SIA 267, tableau 3 : selon la taille du corps de [Bruch:sg]",
    "Sprung": "Saut",
    "Standort": "Site",
    "Wie die Sicherheit eines Gleitkreises gerechnet wird – ein Gleitpolygon rechnet nach Janbu":
        (
            "Comment la sécurité d’un cercle de [Gleiten:sg] est calculée – un polygone de "
            "[Gleiten:sg] se calcule selon Janbu"),
    "Wie wichtig das Bauwerk nach einem Beben ist, das die Böschung trägt oder schützt":
        "Importance de [Bauwerk:le] que [Böschung:le] porte ou protège, après [Erdbeben:un]",
    "Wände und Anker": "[Wand:Pl] et [Anker:pl]",
    "Zeichnen im Fenster mit «Schicht».": "Dessiner dans la fenêtre avec « Couche ».",
    "Zone, Baugrund und Bauwerksklasse wie im Erdbeben eines Gebäudes, nach SIA 261":
        (
            "Zone, [Baugrund:sg] et [Bauwerksklasse:sg] comme pour [Erdbeben:le] d’[Gebäude:un], "
            "selon SIA 261"),
    "ausgeschlossen": "exclu",
    "der Schnitt quer zum Hang: x nach rechts, y nach oben, in m":
        "[Schnitt:le] transversale au versant : x vers la droite, y vers le haut, en m",
    (
        "der Spiegel nach einer raschen Absenkung, ebenso von Rand zu Rand und nirgends höher als "
        "das Grundwasser: das freie Wasser sinkt bis dorthin, im Boden folgt es nicht so rasch – "
        "der Porenwasserdruck gilt dort vom Gelände an, höchstens vom Grundwasserspiegel; "
        "gerechnet wird nur der Zustand danach"):
        (
            "le niveau après un abaissement rapide, de même de [Rand:sg] en [Rand:sg] et nulle "
            "part plus haut que [Grundwasser:le] : l’eau libre descend jusque-là, dans [Boden:le] elle"
            " ne suit pas aussi vite – la pression interstitielle y vaut depuis le terrain, au "
            "plus depuis [Grundwasserspiegel:le] ; seul l’état après est calculé"),
    "der Spiegel, ebenso von Rand zu Rand": "le niveau, de même de [Rand:sg] en [Rand:sg]",
    (
        "die Linie ihrer Oberkante, Punkt um Punkt von einem Rand des Schnitts zum anderen – Enter"
        " beendet sie; die Schicht reicht von ihr hinunter bis zur nächsten Linie, die unterste "
        "ohne Ende"):
        (
            "la ligne de sa limite supérieure, point par point d’[Rand:un] de [Schnitt:le] à "
            "l’autre – la touche Enter la termine ; la couche s’étend d’elle jusqu’à la ligne "
            "suivante, la plus basse sans fin"),
    "die oberste Linie an jeder Stelle": "la ligne la plus haute en chaque point",
    (
        "ein Klick setzt seinen Mittelpunkt, den Radius r gibt die Leiste; der Kreis zählt, wo er "
        "unter dem Gelände liegt – sein Gleitkörper ist der Boden zwischen ihm und dem Gelände"):
        (
            "un clic place son centre, le panneau latéral donne le rayon r ; le cercle compte là "
            "où il est sous le terrain – sa [Gleitkörper:sg] est [Boden:le] entre lui et le terrain"),
    (
        "ein Kreis, der ausschliesst, wird nicht nachgewiesen: jeder Gleitkörper, der zur Hälfte "
        "oder mehr in seinem liegt, fällt aus der Suche – so steht der nächste ungünstigste da; "
        "den gefundenen schliesst ein Knopf in der Leiste des Rasters aus"):
        (
            "un cercle qui exclut n’est pas vérifié : toute [Gleitkörper:sg] située pour moitié ou"
            " plus dans la sienne sort de la recherche – ainsi apparaît la suivante la plus "
            "défavorable ; un bouton dans le panneau latéral de la grille exclut celle trouvée"),
    (
        "ein Viereck aus zwei Ecken, darin n_x × n_y Mittelpunkte; je Mittelpunkt n_r Radien von "
        "r_min bis r_max – jeder Kreis wird gerechnet, ein Gleitkörper zählt ab der Tiefe t_min"):
        (
            "un rectangle défini par deux [Ecke:pl], dans lequel n_x × n_y centres ; par centre "
            "n_r rayons de r_min à r_max – chaque cercle est calculé, [Gleitkörper:un] compte dès "
            "la profondeur t_min"),
    (
        "eine Gleitfläche Punkt um Punkt, etwa längs einer weichen Schicht – Enter beendet sie; "
        "beide Enden auf oder über dem Gelände, nach unten gewölbt muss sie nicht sein; gerechnet "
        "nach Janbu"):
        (
            "[Gleitfläche:un] point par point, par exemple le long d’une couche molle – la touche "
            "Enter la termine ; les deux extrémités sur ou au-dessus du terrain, elle n’a pas "
            "besoin d’être bombée vers le bas ; calculée selon Janbu"),
    (
        "eine Lamelle genügt, denn die Kräfte zwischen den Lamellen heben sich auf – ein Verfahren"
        " braucht es nicht: F ist ihr Scherwiderstand R durch das, was sie treibt, T"):
        (
            "une [Lamelle:sg] suffit, car les forces entre [Lamelle:les] s’annulent – aucune "
            "[Verfahren:sg] n’est nécessaire : F est sa [Widerstand:sg] [Schub:au] R divisée par "
            "ce qui la pousse, T"),
    (
        "eine Schicht endet, wo ihre Linie auf die der nächsten trifft und mit ihr weiterläuft, "
        "durch dieselben Knoten – kreuzt sie diese, liegt sie dahinter über ihr"):
        (
            "une couche se termine là où sa ligne rencontre celle de la suivante et continue avec "
            "elle, par des [Knoten:pl] communs – si elle la croise, elle se trouve au-delà "
            "au-dessus d’elle"),
    (
        "eine Strecke von einem Ende zum anderen: sie liegt lotrecht auf dem Gelände zwischen den "
        "x ihrer Enden, gleichmässig je m² Grundriss – ständig zählt sie 1.0-fach wie das Gewicht "
        "des Bodens, veränderlich γ_Q-fach"):
        (
            "un segment d’une extrémité à l’autre : elle agit verticalement sur le terrain entre "
            "les x de ses extrémités, uniforme par m² de [Grundriss:sg] – permanente, elle compte "
            "1.0 fois comme le poids [Boden:du], variable γ_Q fois"),
    (
        "etwa ein Baugrubenabschluss, als Strecke von Knoten zu Knoten, ihr oberes Ende ist ihr "
        "Kopf; kreuzt eine Gleitfläche sie, hält ihr Teil darunter als Dübel – gerechnet aus dem "
        "Erdwiderstand vor ihr und M_Rd, höchstens V_Rd, oder von Hand mit R_d"):
        (
            "par exemple une enceinte de fouille, en segment de [Knoten:sg] à [Knoten:sg], son "
            "extrémité supérieure est sa tête ; si [Gleitfläche:un] la croise, sa partie "
            "inférieure retient comme un goujon – calculée à partir de [Erdwiderstand:le] devant "
            "elle et de M_Rd, au plus V_Rd, ou à la main avec R_d"),
    (
        "für jedes Gleitpolygon: das Gleichgewicht der Kräfte waagrecht, die Lamellen stützen "
        "einander waagrecht wie bei Bishop; F folgt in Schritten aus sich selbst – ohne den "
        "Korrekturfaktor f_0, auf der sicheren Seite"):
        (
            "pour chaque polygone de [Gleiten:sg] : [Gleichgewicht:le] horizontal des forces, "
            "[Lamelle:les] s’appuient horizontalement les unes sur les autres comme chez Bishop ; "
            "F découle de lui-même par itérations – sans le facteur de correction f_0, du côté de "
            "la sécurité"),
    (
        "gehen zwei Linien durch denselben Punkt, teilen sie ihn: wer ihn verschiebt, verschiebt "
        "beide"):
        (
            "si deux lignes passent par le même point, elles le partagent : qui le déplace déplace"
            " les deux"),
    (
        "je Lamelle waagrecht A = k_h · G, in der Richtung, in die der Gleitkörper rutscht, mit "
        "k_h = γ_f · a_gd · S / (g · q_a · q_h) nach SIA 267, Gl. (23); den lotrechten Anteil "
        "lässt das Werkzeug weg"):
        (
            "par [Lamelle:sg] horizontalement A = k_h · G, dans la direction où glisse "
            "[Gleitkörper:le], avec k_h = γ_f · a_gd · S / (g · q_a · q_h) selon SIA 267, éq. "
            "(23) ; l’outil omet la composante verticale"),
    (
        "je Mittelpunkt das kleinste F seiner Radien, kräftig, wo es am kleinsten ist, dazu die "
        "Linien gleichen F"):
        (
            "par centre le plus petit F de ses rayons, intense là où il est le plus petit, avec "
            "les lignes d’égal F"),
    (
        "je Schicht drainiert mit φ'_k und c'_k oder undrainiert mit s_u,k, dazu γ über und γ_g "
        "unter dem Grundwasser – in der Leiste neben der Zeichnung, wenn ihre Linie gewählt ist"):
        (
            "par couche drainé avec φ'_k et c'_k ou non drainé avec s_u,k, plus γ au-dessus et γ_g"
            " au-dessous de [Grundwasser:le] – dans le panneau latéral à côté [Zeichnung:du], "
            "lorsque sa ligne est sélectionnée"),
    (
        "jede Lamelle für sich, ohne Kräfte zwischen ihnen – F ohne Schritte, meist etwas kleiner;"
        " das Ergebnis des anderen Verfahrens steht zum Vergleich in der Herleitung"):
        (
            "chaque [Lamelle:sg] pour elle-même, sans forces entre elles – F sans itérations, en "
            "général un peu plus petit ; [Ergebnis:le] de l’autre [Verfahren:sg] figure pour "
            "comparaison dans [Herleitung:le]"),
    (
        "jeder Gleitkörper rechnet auch in der Bemessungssituation Erdbeben, mit denselben "
        "Partialfaktoren und demselben γ_R (SIA 267, 7.5.3.1) – das kleinste F aller Lastfälle "
        "zählt"):
        (
            "chaque [Gleitkörper:sg] est aussi calculée dans la situation de [Bemessung:sg] "
            "[Erdbeben:sg], avec les mêmes [Partialfaktor:pl] et le même γ_R (SIA 267, 7.5.3.1) – "
            "le plus petit F de tous [Lastfall:les] compte"),
    (
        "nur mit Grundwasserspiegel, beim unendlich langen Hang nur mit hangparallelem Wasser: "
        "eine Flüssigkeit aus den Materialien, ihre Raumlast γ_w gibt den Porenwasserdruck"):
        (
            "seulement avec [Grundwasserspiegel:un], pour le versant infiniment long seulement "
            "avec de l’eau parallèle au versant : [Flüssigkeit:un] parmi [Material:les], sa "
            "[Raumlast:sg] γ_w donne la pression interstitielle"),
    "quer zum Hang, x nach rechts, y nach oben, m":
        "transversale au versant, x vers la droite, y vers le haut, m",
    (
        "senkrecht springen darf eine Linie, etwa an einer Mauer; zurück laufen darf sie nicht – "
        "einen Überhang rechnet das Werkzeug nicht"):
        (
            "une ligne peut sauter verticalement, par exemple à un mur ; elle ne peut pas revenir "
            "en arrière – l’outil ne calcule pas de surplomb"),
    (
        "so zählen die veränderlichen Lasten im Erdbeben (SIA 260, Anhang A); wo es welche gibt, "
        "rechnet jeder Gleitkörper auch ohne sie"):
        (
            "ainsi comptent [Last:les] variables en cas de [Erdbeben:sg] (SIA 260, annexe A) ; là "
            "où il y en a, chaque [Gleitkörper:sg] est aussi calculée sans elles"),
    (
        "ständige 1.0-fach, veränderliche γ_Q-fach (SIA 260, Tabelle 1); ist ein Gleitkörper ohne "
        "die veränderlichen ungünstiger, etwa wo sie auf seinem Fuss liegen, gilt das – ein "
        "zweiter Lastfall ohne sie"):
        (
            "permanentes 1.0 fois, variables γ_Q fois (SIA 260, tableau 1) ; si [Gleitkörper:un] "
            "est plus défavorable sans les variables, par exemple là où elles reposent sur son "
            "pied, c’est ce qui vaut – un second [Lastfall:sg] sans elles"),
    (
        "um diesen Faktor liessen sich die Bemessungswerte der Festigkeit noch abmindern, bis der "
        "Gleitkörper rutscht – nachgewiesen ist der Erfüllungsgrad F / γ_R ≥ 1"):
        (
            "de ce facteur, on pourrait encore réduire [Bemessungswert:les] [Scherfestigkeit:du] "
            "jusqu’à ce que [Gleitkörper:le] glisse – est vérifié [Erfüllungsgrad:le] F / γ_R ≥ 1"),
    "unendlich lang, Tiefen lotrecht, m": "infiniment long, profondeurs verticales, m",
    "vereinfacht: die Lamellen stützen einander waagrecht; F folgt in Schritten aus sich selbst":
        (
            "simplifiée : [Lamelle:les] s’appuient horizontalement les unes sur les autres ; F "
            "découle de lui-même par itérations"),
    (
        "vom Kreis, den die Suche fand, geht das Werkzeug zu einem Polygonzug durch dieselben "
        "Enden und 6 Punkte auf seinem Bogen und verschiebt diese, solange der Zug nach unten "
        "gewölbt bleibt und F nach Janbu kleiner wird – in geschichtetem Boden lässt SIA 267, "
        "14.4.3.4 Kreise allein nicht gelten; der Polygonzug steht als eigener Nachweis da"):
        (
            "à partir du cercle trouvé par la recherche, l’outil passe à une ligne polygonale par "
            "les mêmes extrémités et 6 points sur son arc et les déplace tant que la ligne reste "
            "bombée vers le bas et que F selon Janbu diminue – dans [Boden:un] stratifié, SIA 267, "
            "14.4.3.4 n’admet pas les cercles seuls ; la ligne polygonale figure comme "
            "[Nachweis:sg] propre"),
    (
        "vom ungünstigsten Kreis des Rasters aus verschiebt das Werkzeug Mittelpunkt und Radius "
        "gemeinsam, bis kein Kreis daneben ungünstiger ist; liegt jener am Rand des Rasters oder "
        "reicht der gefundene Gleitkörper bis an ein Ende der Schichten, sagt es das"):
        (
            "à partir du cercle le plus défavorable de la grille, l’outil déplace ensemble centre "
            "et rayon jusqu’à ce qu’aucun cercle voisin ne soit plus défavorable ; si celui-là se "
            "trouve [Rand:au] de la grille ou si [Gleitkörper:le] trouvée atteint une extrémité "
            "des couches, il le signale"),
    "von {von} bis {bis}": "de {von} à {bis}",
    (
        "vor einer Wand rechnet das Werkzeug ihn wie ohne Erdbeben, obwohl er dann kleiner ist "
        "(SIA 267, 7.5.3.4) – ein grauer Hinweis an der Wand sagt es"):
        (
            "devant [Wand:un], l’outil la calcule comme sans [Erdbeben:sg], bien qu’elle soit "
            "alors plus faible (SIA 267, 7.5.3.4) – [Hinweis:un] grise à [Wand:le] le signale"),
    (
        "vorgespannt, als Strecke vom Kopf bis zum Ende seines Verankerungskörpers, dieser die "
        "letzten l_v; er hält mit R_d = γ_A · P_0, höchstens R_k / γ_M, je Meter durch den Abstand"
        " s – einen Gleitkörper, an dem sein Kopf liegt und dessen Gleitfläche ihn kreuzt: ganz "
        "vor dem Verankerungskörper, in ihm linear weniger"):
        (
            "précontraint, en segment de la tête jusqu’à la fin de son bulbe [Verankerung:de], "
            "celui-ci étant les derniers l_v ; il retient avec R_d = γ_A · P_0, au plus R_k / γ_M,"
            " par mètre divisé par l’écartement s – [Gleitkörper:un] contre laquelle se trouve sa "
            "tête et dont [Gleitfläche:le] le croise : entièrement devant le bulbe "
            "[Verankerung:de], linéairement moins dans celui-ci"),
    (
        "was sie halten, ΔR_d, zieht sich vom Treiben ab: F = Σ R_i / (E − ΔR_d), nachgewiesen ist"
        " E_d − ΔR_d ≤ R_d"):
        (
            "ce qu’ils retiennent, ΔR_d, se déduit de la force motrice : F = Σ R_i / (E − ΔR_d), "
            "est vérifié E_d − ΔR_d ≤ R_d"),
    "{nx} × {ny} Mittelpunkte, {nr} {nr:Radius|Radien}":
        "{nx} × {ny} centres, {nr} {nr:rayon|rayons}",
    "{n} {n:Punkt|Punkte}": "{n} {n:point|points}",
}
