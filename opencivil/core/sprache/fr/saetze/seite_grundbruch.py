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
    "T_Ed ≤ T_Rd = N_Ed · tan δ_d / γ_R, undrainiert b · L · s_u,d / γ_R (SIA 267:2013, 8.5.2.2)":
        (
            "T_Ed ≤ T_Rd = N_Ed · tan δ_d / γ_R, non drainé b · L · s_u,d / γ_R (SIA 267:2013, "
            "8.5.2.2)"),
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
    "gleitet das Fundament im Boden: T_Rd = b · L · s_u,d / γ_R, Gl. (32) – ohne Sohlreibung":
        (
            "[Fundament:le] glisse dans [Boden:le] : T_Rd = b · L · s_u,d / γ_R, éq. (32) – sans "
            "frottement à la base"),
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
        "b ist die kürzere Seite; ein Streifenfundament ist ein sehr langes. Eine Ausmitte rechnet"
        " das Werkzeug nicht: bei ausmittiger Last die wirksamen Masse b − 2e und L − 2e eingeben "
        "(Kap. 9.2.11; SIA 267:2013, Figur 4)"):
        (
            "b est le côté le plus court ; une semelle filante en est une très longue. L’outil ne "
            "calcule pas [Ausmitte:de] : pour [Last:un] excentrée, saisir les dimensions "
            "effectives b − 2e et L − 2e (chap. 9.2.11 ; SIA 267:2013, figure 4)"),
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
}
