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
    "T_Ed ≤ T_Rd = N_Ed · tan δ_d / γ_R, undrainiert b · L · s_u,d / γ_R (SIA 267:2013, 8.5.2.2)":
        (
            "T_Ed ≤ T_Rd = N_Ed · tan δ_d / γ_R, undrained b · L · s_u,d / γ_R (SIA 267:2013, "
            "8.5.2.2)"),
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
    "gleitet das Fundament im Boden: T_Rd = b · L · s_u,d / γ_R, Gl. (32) – ohne Sohlreibung":
        (
            "the [Fundament:sg] slides within the [Boden:sg]: T_Rd = b · L · s_u,d / γ_R, Eq. (32) – "
            "without base friction"),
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
    (
        "b ist die kürzere Seite; ein Streifenfundament ist ein sehr langes. Eine Ausmitte rechnet"
        " das Werkzeug nicht: bei ausmittiger Last die wirksamen Masse b − 2e und L − 2e eingeben "
        "(Kap. 9.2.11; SIA 267:2013, Figur 4)"):
        (
            "b is the shorter side; a strip [Fundament:sg] is a very long one. The tool does not "
            "calculate an [Ausmitte:sg]: for an eccentric [Last:sg], enter the effective "
            "dimensions b − 2e and L − 2e (ch. 9.2.11; SIA 267:2013, Figure 4)"),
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
}
