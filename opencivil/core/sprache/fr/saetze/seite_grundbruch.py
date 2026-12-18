# Die Sätze aus web/js/grundbruch*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bezeichnung der Kombination": "Désignation de la combinaison",
    "Das Grundwasser: seine Raumlast ist γ_w": "[Grundwasser:Le] : sa [Raumlast:sg] est γ_w",
    "Einwirkungen": "[Einwirkung:Pl]",
    "Feinkörnig": "À grains fins",
    "In der Sohle, zur Seite, auf der das Gelände abfällt":
        "Dans [Fundamentsohle:le], vers le côté où le terrain descend",
    "Kombination entfernen": "Supprimer la combinaison",
    "Neigung der Sohle, positiv, wenn sie in Richtung von T ansteigt (Bild 9.2.15)":
        (
            "Inclinaison de [Fundamentsohle:le], positive si elle monte en direction de T (figure "
            "9.2.15)"),
    "Neigung des Geländes, positiv, wenn es auf der Seite von T abfällt":
        "Inclinaison du terrain, positive s’il descend du côté de T",
    "Normal zur Sohle, Druck positiv": "Normale à [Fundamentsohle:le], compression positive",
    "ab Oberkante Terrain bis zum höchsten Grundwasserspiegel":
        "depuis la surface du terrain jusqu’[Grundwasserspiegel:au] le plus haut",
    "ab Oberkante Terrain bis zur Sohle":
        "depuis la surface du terrain jusqu’à [Fundamentsohle:le]",
    "arctan(tan φ'_k / γ_φ) nach SIA 267:2013, 5.3.2.1; γ_φ nach 5.3.2.2, Tabelle 1":
        "arctan(tan φ'_k / γ_φ) selon SIA 267:2013, 5.3.2.1 ; γ_φ selon 5.3.2.2, tableau 1",
    "c'_k / γ_c – die Kohäsion nur, wo sie dauerhaft wirkt (SIA 267:2013, 8.5.1.6)":
        (
            "c'_k / γ_c – [Kohäsion:le] seulement là où elle agit durablement (SIA 267:2013, "
            "8.5.1.6)"),
    (
        "drainiert: das Grundwasser, eine Flüssigkeit aus den Materialien; γ_w ist ihre Raumlast, "
        "beim Wasser 10 kN/m³"):
        (
            "drainé : [Grundwasser:le], [Flüssigkeit:un] parmi [Material:les] ; γ_w est sa "
            "[Raumlast:sg], pour l’eau 10 kN/m³"),
    "in der Sohle, zur Seite, auf der das Gelände abfällt":
        "dans [Fundamentsohle:le], vers le côté où le terrain descend",
    "k_δ · φ'_k, höchstens 35° (SIA 267:2013, 8.4.1.1)":
        "k_δ · φ'_k, au plus 35° (SIA 267:2013, 8.4.1.1)",
    "keine Kombination": "aucune combinaison",
    (
        "kurzzeitig undrainiert, langfristig drainiert: je ein Grundbruch für beide (SIA 267:2013,"
        " 8.5.1.5, 8.5.1.6)"):
        (
            "non drainé à court terme, drainé à long terme : une [Grundbruch:sg] pour chacun (SIA "
            "267:2013, 8.5.1.5, 8.5.1.6)"),
    (
        "normal zur Sohle, Druck positiv; das günstige Eigengewicht von Fundament und "
        "Hinterfüllung mit γ_G,inf = 1.0 (SIA 267:2013, 8.5.2.4)"):
        (
            "normale à [Fundamentsohle:le], compression positive ; [Eigengewicht:le] favorable "
            "[Fundament:du] et du remblai avec γ_G,inf = 1.0 (SIA 267:2013, 8.5.2.4)"),
    "s_u,k / γ_cu, undrainiert; γ_cu nach SIA 267:2013, 5.3.2.2, Tabelle 1":
        "s_u,k / γ_cu, non drainé ; γ_cu selon SIA 267:2013, 5.3.2.2, tableau 1",
    "undrainiert": "non drainé",
    "{n} {n:Kombination|Kombinationen}": "{n} {n:combinaison|combinaisons}",
    "· aus der Rechnung davor": "· [Berechnung:du] précédent",
    (
        "teilt beide Widerstände; in der Regel 1.0 bis 1.2, 1.0 nur bei bewährten, zuverlässigen "
        "Verfahren (SIA 267:2013, 8.5.2.1) – die Tragfähigkeitsformel ist eine Näherung (Kap. "
        "9.2.9)"):
        (
            "divise les deux [Widerstand:pl] ; en général 1.0 à 1.2, 1.0 seulement pour des "
            "[Verfahren:pl] éprouvées et fiables (SIA 267:2013, 8.5.2.1) – la formule avec "
            "[Tragfähigkeitsfaktor:les] est [Näherung:un] (chap. 9.2.9)"),
    (
        "die Raumlasten des Bodens über und unter dem Grundwasser; unter ihm zählt die gesättigte "
        "(Kap. 1.4)"):
        (
            "[Raumlast:les] [Boden:du] au-dessus et au-dessous de [Grundwasser:le] ; en dessous, "
            "c’est la saturée qui compte (chap. 1.4)"),
    "Der Boden unter dem Fundament – seine Raumlasten und seine Festigkeit gelten hier":
        (
            "[Boden:Le] sous [Fundament:le] – ses [Raumlast:pl] et sa [Scherfestigkeit:sg] valent "
            "ici"),
    (
        "ein Boden aus den Materialien: seine Raumlasten und seine Festigkeit gelten unter dem "
        "Fundament"):
        (
            "[Boden:un] choisi parmi [Material:les] : ses [Raumlast:pl] et sa [Scherfestigkeit:sg]"
            " valent sous [Fundament:le]"),
    "Rechteck b × L, oder ein Streifen, gerechnet je Meter":
        "Rectangle b × L, ou une semelle filante, calculée par mètre",
    "T_Ed ≤ T_Rd = N_Ed · tan δ_d / γ_R, undrainiert A' · s_u,d / γ_R (SIA 267:2013, 8.5.2.2)":
        "T_Ed ≤ T_Rd = N_Ed · tan δ_d / γ_R, non drainé A' · s_u,d / γ_R (SIA 267:2013, 8.5.2.2)",
    "Um die Längsachse: schiebt die Last quer, e_b = M_b / N_Ed":
        (
            "Autour de [Achse:le] longitudinal : déplace [Last:le] transversalement, e_b = M_b / "
            "N_Ed"),
    "Um die Querachse: schiebt die Last längs, e_L = M_L / N_Ed":
        (
            "Autour de [Achse:le] transversal : déplace [Last:le] longitudinalement, e_L = M_L / "
            "N_Ed"),
    "Wie der Boden unter dem Fundament bricht": "Comment [Boden:le] rompt sous [Fundament:le]",
    (
        "b ist die kürzere Seite; die Masse des ganzen Fundaments – steht die Last ausmittig, "
        "rechnet das Werkzeug die wirksamen b' und L' aus den Momenten der Kombination"):
        (
            "b est le côté le plus court ; les dimensions de [Fundament:le] entière – si [Last:le]"
            " est excentrée, l’outil calcule les b' et L' efficaces à partir [Moment:des] de la "
            "combinaison"),
    (
        "gleitet das Fundament im Boden: T_Rd = A' · s_u,d / γ_R, Gl. (32), A' die wirksame Fläche"
        " – ohne Sohlreibung"):
        (
            "[Fundament:le] glisse dans [Boden:le] : T_Rd = A' · s_u,d / γ_R, éq. (32), A' la "
            "surface efficace – sans frottement à la base"),
    "so lang, dass die Enden nicht zählen: ohne L, Kräfte und Momente je Meter (Kap. 9.2.11)":
        (
            "si longue que les extrémités ne comptent pas : sans L, forces et [Moment:pl] par "
            "mètre (chap. 9.2.11)"),
    (
        "|e| höchstens die Grenzausmitte, die doppelte Kernweite; ein Grenzzustand Typ 1 – die "
        "Kombination dafür nach Typ 1 bilden (SIA 267:2013, 8.5.3.6; SIA 260:2013, Tabelle 1)"):
        (
            "|e| au plus [Ausmitte:le] limite, le double du rayon [Querschnittskern:du] ; un état "
            "limite de type 1 – former la combinaison selon le type 1 (SIA 267:2013, 8.5.3.6 ; SIA"
            " 260:2013, tableau 1)"),
    "örtliches Abscheren": "[Schub:sg] local",
    (
        "an der Sohle, um die Längs- und die Querachse: e = M / N_Ed schiebt die Last aus der "
        "Mitte, gerechnet wird auf b' = b − 2·|e_b| und L' = L − 2·|e_L| (SIA 267:2013, Figur 4; "
        "Kap. 9.2.11); am Streifen nur M_b"):
        (
            "[Fundamentsohle:au], autour [Achse:des] longitudinal et transversal : e = M / N_Ed "
            "déplace [Last:le] hors du centre, [Berechnung:le] se fait sur b' = b − 2·|e_b| et L' "
            "= L − 2·|e_L| (SIA 267:2013, figure 4 ; chap. 9.2.11) ; pour une semelle filante, "
            "seulement M_b"),
}
