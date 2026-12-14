# Die Sätze aus web/js/mw*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "+ Querlast": "+ [Querlast:Sg]",
    "Auflager {name} links": "[Auflager:Sg] {name} gauche",
    "Auflager {name} rechts": "[Auflager:Sg] {name} droit",
    (
        "Ausmitte quer zur Wand, positiv zur Seite, von der aus man die Ansicht sieht – sie wirkt "
        "am Kopf der Pfeiler, die die Last tragen"):
        (
            "[Ausmitte:Sg] perpendiculaire à [Wand:le], positive du côté d’où l’on voit "
            "[Ansicht:le] – elle agit en tête [Pfeiler:des] qui portent [Last:le]"),
    "Eine Querlast anlegen, von Hand oder aus dem Erdbeben":
        "Créer [Querlast:un], à la main ou à partir [Erdbeben:du]",
    "Erdbeben, p_E = ±{p} kN/m²": "[Erdbeben:Sg], p_E = ±{p} kN/m²",
    "Fuss {halt}": "Pied {halt}",
    (
        "Ihre Ecken verschiebt man mit V. Mauerwerk, Dicke und Ränder stehen in den Kacheln unter "
        "der Zeichnung."):
        (
            "On déplace ses [Ecke:pl] avec V. [Mauerwerk:Le], l’épaisseur et [Rand:les] se "
            "trouvent dans les vignettes sous [Zeichnung:le]."),
    "In welchem Lastfall die Querlast wirkt": "Dans quel [Lastfall:sg] agit [Querlast:le]",
    "Kopf {halt}": "Tête {halt}",
    "Linienlast {name}": "[Linienlast:Sg] {name}",
    (
        "Linienlast – waagrecht von Punkt zu Punkt, im gewählten Lastfall, etwa eine Decke auf der"
        " Wand"):
        (
            "[Linienlast:Sg] – horizontale de point à point, dans [Lastfall:le] choisi, par "
            "exemple [Decke:un] sur [Wand:le]"),
    "Links {halt}": "Gauche {halt}",
    "Mit welchem q das Gebäude im Erdbeben rechnet":
        "Avec quel q [Gebäude:le] est calculé pour [Erdbeben:le]",
    "Noch keine Querlast – quer zur Wand wirkt nichts.":
        "Pas encore [Querlast:de] – rien n’agit perpendiculairement à [Wand:le].",
    "Pfeiler {name}": "[Pfeiler:Sg] {name}",
    "Pfeiler {name}: b = {b} m": "[Pfeiler:Sg] {name} : b = {b} m",
    "Punktlast {name}": "[Einzellast:Sg] {name}",
    "Punktlast – an einen Knoten oder eine freie Stelle, im gewählten Lastfall, etwa ein Träger":
        (
            "[Einzellast:Sg] – à [Knoten:un] ou en un point libre, dans [Lastfall:le] choisi, par "
            "exemple [Träger:un]"),
    "Querlast löschen": "Supprimer [Querlast:le]",
    "Querlast {name}": "[Querlast:Sg] {name}",
    "Querlast {name}: {wert}": "[Querlast:Sg] {name} : {wert}",
    "Rechts {halt}": "Droite {halt}",
    "Sturz über {name}: {art}": "[Sturz:Sg] au-dessus de {name} : {art}",
    "Sturz über {name}: {art}, h_St = {h} mm, a = {a} mm":
        "[Sturz:Sg] au-dessus de {name} : {art}, h_St = {h} mm, a = {a} mm",
    "Sturz: {art}": "[Sturz:Sg] : {art}",
    "Verhaltensbeiwert q des Gebäudes": "[Verhaltensbeiwert:Sg] q [Gebäude:du]",
    (
        "Waagrecht in der Ebene der Wand, nach rechts positiv – nur über den Öffnungen, wo die "
        "Wand zusammenhält, etwa an der Decke"):
        (
            "Horizontale dans le plan de [Wand:le], positive vers la droite – seulement au-dessus "
            "[Öffnung:des], là où [Wand:le] est solidaire, par exemple au niveau [Decke:du]"),
    "Wand {name}": "[Wand:Sg] {name}",
    "Wand – ihr Umriss in der Ansicht, ein Rechteck aus zwei Ecken":
        "[Wand:Sg] – son contour en [Ansicht:sg], un rectangle défini par deux [Ecke:pl]",
    "Was über der Öffnung trägt": "Ce qui porte au-dessus de [Öffnung:le]",
    "Wie hoch der Sturz ist": "Hauteur [Sturz:du]",
    "Wie weit der Sturz auf jeder Seite auf dem Mauerwerk liegt":
        "Longueur d’appui [Sturz:du] sur [Mauerwerk:le] de chaque côté",
    "Woher die Querlast kommt": "D’où vient [Querlast:le]",
    "bis zur Mitte der Wand": "jusqu’au milieu de [Wand:le]",
    (
        "die Querlast trägt ein lotrechtes Gewölbe zwischen Kopf und Fuss, mit gehaltenen Rändern "
        "auch ein waagrechtes – das stärkere gilt"):
        (
            "[Querlast:Le] est reprise par [Gewölbe:un] verticale entre tête et pied, avec des "
            "[Rand:pl] retenus aussi par une horizontale – la plus forte est déterminante"),
    "nicht geführt oder ohne Einwirkung": "non effectuée ou sans [Einwirkung:sg]",
    "positiv zur Seite, von der aus man die Ansicht sieht":
        "positive du côté d’où l’on voit [Ansicht:le]",
    (
        "quer zur Wand, gleichmässig über ihre ganze Ansicht, in einem Lastfall – mehrere im "
        "selben Lastfall zählen zusammen"):
        (
            "perpendiculaire à [Wand:le], uniforme sur toute sa [Ansicht:sg], dans [Lastfall:un] –"
            " plusieurs dans le même [Lastfall:sg] s’additionnent"),
    "wie bei den Lasten der Zeichnung: die Kombinationen geben ihm seinen Beiwert":
        "comme pour [Last:les] [Zeichnung:du] : les combinaisons lui donnent son coefficient",
    "wie hoch das Gebäude über dem Fundament ist":
        "hauteur [Gebäude:du] au-dessus de [Fundament:le]",
    "wie hoch die Mitte der Wand über dem Fundament liegt – dort greift die Ersatzkraft an":
        "hauteur du milieu de [Wand:le] au-dessus de [Fundament:le] – [Ersatzkraft:le] y agit",
    "{n} {n:Querlast|Querlasten}": "{n} {n:[Querlast:sg]|[Querlast:pl]}",
    "Öffnung {name}": "[Öffnung:Sg] {name}",
    "Öffnung – eine Türe oder ein Fenster, ein Rechteck aus zwei Ecken; darüber liegt ihr Sturz":
        (
            "[Öffnung:Sg] – une porte ou une fenêtre, un rectangle défini par deux [Ecke:pl] ; son"
            " [Sturz:sg] se trouve au-dessus"),
    "über dem Fundament": "au-dessus de [Fundament:le]",
    "– Lastfall wählen –": "– choisir [Lastfall:un] –",
    "→ p_E = {p} kN/m², in beiden Richtungen": "→ p_E = {p} kN/m², dans les deux sens",
}
