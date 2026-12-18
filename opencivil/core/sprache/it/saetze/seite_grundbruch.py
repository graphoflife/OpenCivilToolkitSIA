# Die Sätze aus web/js/grundbruch*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bezeichnung der Kombination": "Designazione della combinazione",
    "Das Grundwasser: seine Raumlast ist γ_w": "[Grundwasser:Il]: il suo [Raumlast:sg] è γ_w",
    "Einwirkungen": "[Einwirkung:Pl]",
    "Feinkörnig": "A grana fine",
    "In der Sohle, zur Seite, auf der das Gelände abfällt":
        "[Fundamentsohle:Nel], verso il lato in cui il terreno scende",
    "Kombination entfernen": "Rimuovere la combinazione",
    "Neigung der Sohle, positiv, wenn sie in Richtung von T ansteigt (Bild 9.2.15)":
        "Inclinazione [Fundamentsohle:del], positiva se sale in direzione di T (figura 9.2.15)",
    "Neigung des Geländes, positiv, wenn es auf der Seite von T abfällt":
        "Inclinazione del terreno, positiva se scende dal lato di T",
    "Normal zur Sohle, Druck positiv": "Normale [Fundamentsohle:al], compressione positiva",
    "T_Ed ≤ T_Rd = N_Ed · tan δ_d / γ_R, undrainiert b · L · s_u,d / γ_R (SIA 267:2013, 8.5.2.2)":
        (
            "T_Ed ≤ T_Rd = N_Ed · tan δ_d / γ_R, non drenato b · L · s_u,d / γ_R (SIA 267:2013, "
            "8.5.2.2)"),
    "ab Oberkante Terrain bis zum höchsten Grundwasserspiegel":
        "dalla superficie del terreno fino [Grundwasserspiegel:al] più alto",
    "ab Oberkante Terrain bis zur Sohle": "dalla superficie del terreno fino [Fundamentsohle:al]",
    "arctan(tan φ'_k / γ_φ) nach SIA 267:2013, 5.3.2.1; γ_φ nach 5.3.2.2, Tabelle 1":
        "arctan(tan φ'_k / γ_φ) secondo SIA 267:2013, 5.3.2.1; γ_φ secondo 5.3.2.2, tabella 1",
    "c'_k / γ_c – die Kohäsion nur, wo sie dauerhaft wirkt (SIA 267:2013, 8.5.1.6)":
        "c'_k / γ_c – [Kohäsion:il] solo dove agisce in modo permanente (SIA 267:2013, 8.5.1.6)",
    (
        "drainiert: das Grundwasser, eine Flüssigkeit aus den Materialien; γ_w ist ihre Raumlast, "
        "beim Wasser 10 kN/m³"):
        (
            "drenato: [Grundwasser:il], [Flüssigkeit:un] tra [Material:i]; γ_w è il suo "
            "[Raumlast:sg], per l’acqua 10 kN/m³"),
    "gleitet das Fundament im Boden: T_Rd = b · L · s_u,d / γ_R, Gl. (32) – ohne Sohlreibung":
        (
            "[Fundament:il] scivola nel terreno: T_Rd = b · L · s_u,d / γ_R, eq. (32) – senza "
            "attrito alla base"),
    "in der Sohle, zur Seite, auf der das Gelände abfällt":
        "[Fundamentsohle:nel], verso il lato in cui il terreno scende",
    "k_δ · φ'_k, höchstens 35° (SIA 267:2013, 8.4.1.1)":
        "k_δ · φ'_k, al massimo 35° (SIA 267:2013, 8.4.1.1)",
    "keine Kombination": "nessuna combinazione",
    (
        "kurzzeitig undrainiert, langfristig drainiert: je ein Grundbruch für beide (SIA 267:2013,"
        " 8.5.1.5, 8.5.1.6)"):
        (
            "non drenato a breve termine, drenato a lungo termine: una [Grundbruch:sg] per "
            "ciascuno (SIA 267:2013, 8.5.1.5, 8.5.1.6)"),
    (
        "normal zur Sohle, Druck positiv; das günstige Eigengewicht von Fundament und "
        "Hinterfüllung mit γ_G,inf = 1.0 (SIA 267:2013, 8.5.2.4)"):
        (
            "normale [Fundamentsohle:al], compressione positiva; [Eigengewicht:il] favorevole "
            "[Fundament:del] e del rinterro con γ_G,inf = 1.0 (SIA 267:2013, 8.5.2.4)"),
    "s_u,k / γ_cu, undrainiert; γ_cu nach SIA 267:2013, 5.3.2.2, Tabelle 1":
        "s_u,k / γ_cu, non drenato; γ_cu secondo SIA 267:2013, 5.3.2.2, tabella 1",
    "undrainiert": "non drenato",
    "{n} {n:Kombination|Kombinationen}": "{n} {n:combinazione|combinazioni}",
    "· aus der Rechnung davor": "· [Berechnung:dal] precedente",
    (
        "teilt beide Widerstände; in der Regel 1.0 bis 1.2, 1.0 nur bei bewährten, zuverlässigen "
        "Verfahren (SIA 267:2013, 8.5.2.1) – die Tragfähigkeitsformel ist eine Näherung (Kap. "
        "9.2.9)"):
        (
            "divide entrambe le [Widerstand:pl]; di regola da 1.0 a 1.2, 1.0 solo per "
            "[Verfahren:pl] collaudati e affidabili (SIA 267:2013, 8.5.2.1) – la formula con "
            "[Tragfähigkeitsfaktor:i] è [Näherung:un] (cap. 9.2.9)"),
    (
        "b ist die kürzere Seite; ein Streifenfundament ist ein sehr langes. Eine Ausmitte rechnet"
        " das Werkzeug nicht: bei ausmittiger Last die wirksamen Masse b − 2e und L − 2e eingeben "
        "(Kap. 9.2.11; SIA 267:2013, Figur 4)"):
        (
            "b è il lato più corto; [Fundament:un] nastriforme ne è una molto lunga. Lo strumento "
            "non calcola [Ausmitte:il]: con [Last:un] eccentrico inserire le dimensioni efficaci b"
            " − 2e e L − 2e (cap. 9.2.11; SIA 267:2013, figura 4)"),
    (
        "die Raumlasten des Bodens über und unter dem Grundwasser; unter ihm zählt die gesättigte "
        "(Kap. 1.4)"):
        (
            "[Raumlast:i] [Boden:del] sopra e sotto [Grundwasser:il]; al di sotto conta quello "
            "saturo (cap. 1.4)"),
    "Der Boden unter dem Fundament – seine Raumlasten und seine Festigkeit gelten hier":
        (
            "[Boden:Il] sotto [Fundament:il] – i suoi [Raumlast:pl] e la sua [Scherfestigkeit:sg] "
            "valgono qui"),
    (
        "ein Boden aus den Materialien: seine Raumlasten und seine Festigkeit gelten unter dem "
        "Fundament"):
        (
            "[Boden:un] scelto tra [Material:i]: i suoi [Raumlast:pl] e la sua "
            "[Scherfestigkeit:sg] valgono sotto [Fundament:il]"),
}
