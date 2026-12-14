# Die Sätze aus web/js/mw*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "+ Querlast": "+ [Querlast:Sg]",
    "Auflager {name} links": "[Auflager:Sg] {name} left",
    "Auflager {name} rechts": "[Auflager:Sg] {name} right",
    (
        "Ausmitte quer zur Wand, positiv zur Seite, von der aus man die Ansicht sieht – sie wirkt "
        "am Kopf der Pfeiler, die die Last tragen"):
        (
            "[Ausmitte:Sg] transverse to the [Wand:sg], positive towards the side from which the "
            "[Ansicht:sg] is seen – it acts at the top of the [Pfeiler:pl] that carry the "
            "[Last:sg]"),
    "Eine Querlast anlegen, von Hand oder aus dem Erdbeben":
        "Create [Querlast:a], by hand or from the [Erdbeben:sg]",
    "Erdbeben, p_E = ±{p} kN/m²": "[Erdbeben:Sg], p_E = ±{p} kN/m²",
    "Fuss {halt}": "Base {halt}",
    (
        "Ihre Ecken verschiebt man mit V. Mauerwerk, Dicke und Ränder stehen in den Kacheln unter "
        "der Zeichnung."):
        (
            "Its [Ecke:pl] are moved with V. [Mauerwerk:Sg], thickness and [Rand:pl] are in the "
            "tiles below the [Zeichnung:sg]."),
    "In welchem Lastfall die Querlast wirkt": "In which [Lastfall:sg] the [Querlast:sg] acts",
    "Kopf {halt}": "Top {halt}",
    "Linienlast {name}": "[Linienlast:Sg] {name}",
    (
        "Linienlast – waagrecht von Punkt zu Punkt, im gewählten Lastfall, etwa eine Decke auf der"
        " Wand"):
        (
            "[Linienlast:Sg] – horizontal from point to point, in the selected [Lastfall:sg], e.g."
            " [Decke:a] on the [Wand:sg]"),
    "Links {halt}": "Left {halt}",
    "Mit welchem q das Gebäude im Erdbeben rechnet":
        "The q with which the [Gebäude:sg] is computed for [Erdbeben:sg]",
    "Noch keine Querlast – quer zur Wand wirkt nichts.":
        "No [Querlast:sg] yet – nothing acts transverse to the [Wand:sg].",
    "Pfeiler {name}": "[Pfeiler:Sg] {name}",
    "Pfeiler {name}: b = {b} m": "[Pfeiler:Sg] {name}: b = {b} m",
    "Punktlast {name}": "[Einzellast:Sg] {name}",
    "Punktlast – an einen Knoten oder eine freie Stelle, im gewählten Lastfall, etwa ein Träger":
        (
            "[Einzellast:Sg] – at [Knoten:a] or a free point, in the selected [Lastfall:sg], e.g. "
            "[Träger:a]"),
    "Querlast löschen": "Delete [Querlast:sg]",
    "Querlast {name}": "[Querlast:Sg] {name}",
    "Querlast {name}: {wert}": "[Querlast:Sg] {name}: {wert}",
    "Rechts {halt}": "Right {halt}",
    "Sturz über {name}: {art}": "[Sturz:Sg] over {name}: {art}",
    "Sturz über {name}: {art}, h_St = {h} mm, a = {a} mm":
        "[Sturz:Sg] over {name}: {art}, h_St = {h} mm, a = {a} mm",
    "Sturz: {art}": "[Sturz:Sg]: {art}",
    "Verhaltensbeiwert q des Gebäudes": "[Verhaltensbeiwert:Sg] q of the [Gebäude:sg]",
    (
        "Waagrecht in der Ebene der Wand, nach rechts positiv – nur über den Öffnungen, wo die "
        "Wand zusammenhält, etwa an der Decke"):
        (
            "Horizontal in the plane of the [Wand:sg], positive to the right – only above the "
            "[Öffnung:pl], where the [Wand:sg] holds together, e.g. at the [Decke:sg]"),
    "Wand {name}": "[Wand:Sg] {name}",
    "Wand – ihr Umriss in der Ansicht, ein Rechteck aus zwei Ecken":
        "[Wand:Sg] – its outline in [Ansicht:sg], a rectangle from two [Ecke:pl]",
    "Was über der Öffnung trägt": "What carries above the [Öffnung:sg]",
    "Wie hoch der Sturz ist": "How high the [Sturz:sg] is",
    "Wie weit der Sturz auf jeder Seite auf dem Mauerwerk liegt":
        "How far the [Sturz:sg] rests on the [Mauerwerk:sg] on each side",
    "Woher die Querlast kommt": "Where the [Querlast:sg] comes from",
    "bis zur Mitte der Wand": "to the centre of the [Wand:sg]",
    (
        "die Querlast trägt ein lotrechtes Gewölbe zwischen Kopf und Fuss, mit gehaltenen Rändern "
        "auch ein waagrechtes – das stärkere gilt"):
        (
            "the [Querlast:sg] is carried by a vertical [Gewölbe:sg] between top and base, with "
            "restrained [Rand:pl] also by a horizontal one – the stronger governs"),
    "nicht geführt oder ohne Einwirkung": "not performed or without [Einwirkung:sg]",
    "positiv zur Seite, von der aus man die Ansicht sieht":
        "positive towards the side from which the [Ansicht:sg] is seen",
    (
        "quer zur Wand, gleichmässig über ihre ganze Ansicht, in einem Lastfall – mehrere im "
        "selben Lastfall zählen zusammen"):
        (
            "transverse to the [Wand:sg], uniform over its whole [Ansicht:sg], in one "
            "[Lastfall:sg] – several in the same [Lastfall:sg] add up"),
    "wie bei den Lasten der Zeichnung: die Kombinationen geben ihm seinen Beiwert":
        "as for the [Last:pl] of the [Zeichnung:sg]: the combinations give it its factor",
    "wie hoch das Gebäude über dem Fundament ist":
        "how high the [Gebäude:sg] is above the [Fundament:sg]",
    "wie hoch die Mitte der Wand über dem Fundament liegt – dort greift die Ersatzkraft an":
        (
            "how high the centre of the [Wand:sg] lies above the [Fundament:sg] – the "
            "[Ersatzkraft:sg] acts there"),
    "{n} {n:Querlast|Querlasten}": "{n} {n:[Querlast:sg]|[Querlast:pl]}",
    "Öffnung {name}": "[Öffnung:Sg] {name}",
    "Öffnung – eine Türe oder ein Fenster, ein Rechteck aus zwei Ecken; darüber liegt ihr Sturz":
        (
            "[Öffnung:Sg] – a door or a window, a rectangle from two [Ecke:pl]; its [Sturz:sg] "
            "lies above it"),
    "über dem Fundament": "above the [Fundament:sg]",
    "– Lastfall wählen –": "– choose [Lastfall:sg] –",
    "→ p_E = {p} kN/m², in beiden Richtungen": "→ p_E = {p} kN/m², in both directions",
}
