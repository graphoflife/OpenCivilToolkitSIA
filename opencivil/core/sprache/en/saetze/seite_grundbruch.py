# Die Sätze aus web/js/grundbruch*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bezeichnung der Kombination": "Name of the combination",
    "Das Grundwasser: seine Raumlast ist γ_w": "The [Grundwasser:sg]: its [Raumlast:sg] is γ_w",
    "Einwirkungen": "[Einwirkung:Pl]",
    "Feinkörnig": "Fine-grained",
    "In der Sohle, zur Seite, auf der das Gelände abfällt":
        "In the [Fundamentsohle:sg], towards the side where the terrain falls away",
    "Kombination entfernen": "Remove combination",
    "Neigung der Sohle, positiv, wenn sie in Richtung von T ansteigt (Bild 9.2.15)":
        (
            "Inclination of the [Fundamentsohle:sg], positive if it rises in the direction of T "
            "(Figure 9.2.15)"),
    "Neigung des Geländes, positiv, wenn es auf der Seite von T abfällt":
        "Inclination of the terrain, positive if it falls away on the side of T",
    "Normal zur Sohle, Druck positiv": "Normal to the [Fundamentsohle:sg], compression positive",
    "ab Oberkante Terrain bis zum höchsten Grundwasserspiegel":
        "from the top of the terrain to the highest [Grundwasserspiegel:sg]",
    "ab Oberkante Terrain bis zur Sohle": "from the top of the terrain to the [Fundamentsohle:sg]",
    "arctan(tan φ'_k / γ_φ) nach SIA 267:2013, 5.3.2.1; γ_φ nach 5.3.2.2, Tabelle 1":
        "arctan(tan φ'_k / γ_φ) per SIA 267:2013, 5.3.2.1; γ_φ per 5.3.2.2, Table 1",
    "c'_k / γ_c – die Kohäsion nur, wo sie dauerhaft wirkt (SIA 267:2013, 8.5.1.6)":
        "c'_k / γ_c – the [Kohäsion:sg] only where it acts permanently (SIA 267:2013, 8.5.1.6)",
    (
        "drainiert: das Grundwasser, eine Flüssigkeit aus den Materialien; γ_w ist ihre Raumlast, "
        "beim Wasser 10 kN/m³"):
        (
            "drained: the [Grundwasser:sg], [Flüssigkeit:a] from the [Material:pl]; γ_w is its "
            "[Raumlast:sg], for water 10 kN/m³"),
    "in der Sohle, zur Seite, auf der das Gelände abfällt":
        "in the [Fundamentsohle:sg], towards the side where the terrain falls away",
    "k_δ · φ'_k, höchstens 35° (SIA 267:2013, 8.4.1.1)":
        "k_δ · φ'_k, at most 35° (SIA 267:2013, 8.4.1.1)",
    "keine Kombination": "no combination",
    (
        "kurzzeitig undrainiert, langfristig drainiert: je ein Grundbruch für beide (SIA 267:2013,"
        " 8.5.1.5, 8.5.1.6)"):
        (
            "undrained in the short term, drained in the long term: one [Grundbruch:sg] for each "
            "(SIA 267:2013, 8.5.1.5, 8.5.1.6)"),
    (
        "normal zur Sohle, Druck positiv; das günstige Eigengewicht von Fundament und "
        "Hinterfüllung mit γ_G,inf = 1.0 (SIA 267:2013, 8.5.2.4)"):
        (
            "normal to the [Fundamentsohle:sg], compression positive; the favourable "
            "[Eigengewicht:sg] of [Fundament:sg] and backfill with γ_G,inf = 1.0 (SIA 267:2013, "
            "8.5.2.4)"),
    "s_u,k / γ_cu, undrainiert; γ_cu nach SIA 267:2013, 5.3.2.2, Tabelle 1":
        "s_u,k / γ_cu, undrained; γ_cu per SIA 267:2013, 5.3.2.2, Table 1",
    "undrainiert": "undrained",
    "{n} {n:Kombination|Kombinationen}": "{n} {n:combination|combinations}",
    "· aus der Rechnung davor": "· from the previous [Berechnung:sg]",
    (
        "teilt beide Widerstände; in der Regel 1.0 bis 1.2, 1.0 nur bei bewährten, zuverlässigen "
        "Verfahren (SIA 267:2013, 8.5.2.1) – die Tragfähigkeitsformel ist eine Näherung (Kap. "
        "9.2.9)"):
        (
            "divides both [Widerstand:pl]; as a rule 1.0 to 1.2, 1.0 only for proven, reliable "
            "[Verfahren:pl] (SIA 267:2013, 8.5.2.1) – the formula with the "
            "[Tragfähigkeitsfaktor:pl] is [Näherung:a] (ch. 9.2.9)"),
    "Der Boden unter dem Fundament – seine Raumlasten und seine Festigkeit gelten hier":
        "The [Boden:sg] below the [Fundament:sg] – its [Raumlast:pl] and its strength apply here",
    (
        "die Raumlasten des Bodens über und unter dem Grundwasser; unter ihm zählt die gesättigte "
        "(Kap. 1.4)"):
        (
            "the [Raumlast:pl] of the [Boden:sg] above and below the [Grundwasser:sg]; below it, "
            "the saturated one counts (ch. 1.4)"),
    (
        "ein Boden aus den Materialien: seine Raumlasten und seine Festigkeit gelten unter dem "
        "Fundament"):
        (
            "[Boden:a] from the [Material:pl]: its [Raumlast:pl] and its strength apply below the "
            "[Fundament:sg]"),
    "Rechteck b × L, oder ein Streifen, gerechnet je Meter":
        "Rectangle b × L, or a strip, calculated per metre",
    "T_Ed ≤ T_Rd = N_Ed · tan δ_d / γ_R, undrainiert A' · s_u,d / γ_R (SIA 267:2013, 8.5.2.2)":
        "T_Ed ≤ T_Rd = N_Ed · tan δ_d / γ_R, undrained A' · s_u,d / γ_R (SIA 267:2013, 8.5.2.2)",
    "Um die Längsachse: schiebt die Last quer, e_b = M_b / N_Ed":
        "About the longitudinal [Achse:sg]: shifts the [Last:sg] transversely, e_b = M_b / N_Ed",
    "Um die Querachse: schiebt die Last längs, e_L = M_L / N_Ed":
        "About the transverse [Achse:sg]: shifts the [Last:sg] longitudinally, e_L = M_L / N_Ed",
    "Wie der Boden unter dem Fundament bricht": "How the [Boden:sg] fails below the [Fundament:sg]",
    (
        "b ist die kürzere Seite; die Masse des ganzen Fundaments – steht die Last ausmittig, "
        "rechnet das Werkzeug die wirksamen b' und L' aus den Momenten der Kombination"):
        (
            "b is the shorter side; the dimensions of the whole [Fundament:sg] – if the [Last:sg] "
            "is eccentric, the tool calculates the effective b' and L' from the [Moment:pl] of the"
            " combination"),
    (
        "gleitet das Fundament im Boden: T_Rd = A' · s_u,d / γ_R, Gl. (32), A' die wirksame Fläche"
        " – ohne Sohlreibung"):
        (
            "the [Fundament:sg] slides within the [Boden:sg]: T_Rd = A' · s_u,d / γ_R, Eq. (32), "
            "A' the effective area – without base friction"),
    "so lang, dass die Enden nicht zählen: ohne L, Kräfte und Momente je Meter (Kap. 9.2.11)":
        (
            "so long that the ends do not count: without L, forces and [Moment:pl] per metre (ch. "
            "9.2.11)"),
    (
        "|e| höchstens die Grenzausmitte, die doppelte Kernweite; ein Grenzzustand Typ 1 – die "
        "Kombination dafür nach Typ 1 bilden (SIA 267:2013, 8.5.3.6; SIA 260:2013, Tabelle 1)"):
        (
            "|e| at most the limit [Ausmitte:sg], twice the [Querschnittskern:sg] radius; a limit "
            "state of type 1 – form the combination for it according to type 1 (SIA 267:2013, "
            "8.5.3.6; SIA 260:2013, table 1)"),
    "örtliches Abscheren": "local [Schub:sg]",
    (
        "an der Sohle, um die Längs- und die Querachse: e = M / N_Ed schiebt die Last aus der "
        "Mitte, gerechnet wird auf b' = b − 2·|e_b| und L' = L − 2·|e_L| (SIA 267:2013, Figur 4; "
        "Kap. 9.2.11); am Streifen nur M_b"):
        (
            "at the [Fundamentsohle:sg], about the longitudinal and the transverse [Achse:sg]: e ="
            " M / N_Ed shifts the [Last:sg] off centre, the [Berechnung:sg] uses b' = b − 2·|e_b| "
            "and L' = L − 2·|e_L| (SIA 267:2013, Figure 4; ch. 9.2.11); for a strip only M_b"),
}
