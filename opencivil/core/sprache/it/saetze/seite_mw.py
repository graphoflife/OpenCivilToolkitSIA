# Die Sätze aus web/js/mw*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "+ Querlast": "+ [Querlast:Sg]",
    "Auflager {name} links": "[Auflager:Sg] {name} sinistro",
    "Auflager {name} rechts": "[Auflager:Sg] {name} destro",
    (
        "Ausmitte quer zur Wand, positiv zur Seite, von der aus man die Ansicht sieht – sie wirkt "
        "am Kopf der Pfeiler, die die Last tragen"):
        (
            "[Ausmitte:Sg] trasversale alla [Wand:sg], positiva verso il lato da cui si vede "
            "[Ansicht:il] – agisce in testa [Pfeiler:ai] che portano [Last:il]"),
    "Eine Querlast anlegen, von Hand oder aus dem Erdbeben":
        "Creare [Querlast:un], a mano o [Erdbeben:dal]",
    "Erdbeben, p_E = ±{p} kN/m²": "[Erdbeben:Sg], p_E = ±{p} kN/m²",
    "Fuss {halt}": "Piede {halt}",
    (
        "Ihre Ecken verschiebt man mit V. Mauerwerk, Dicke und Ränder stehen in den Kacheln unter "
        "der Zeichnung."):
        (
            "I suoi [Ecke:pl] si spostano con V. [Mauerwerk:Il], lo spessore e i [Rand:pl] si "
            "trovano nei riquadri sotto il [Zeichnung:sg]."),
    "In welchem Lastfall die Querlast wirkt": "In quale [Lastfall:sg] agisce [Querlast:il]",
    "Kopf {halt}": "Testa {halt}",
    "Linienlast {name}": "[Linienlast:Sg] {name}",
    (
        "Linienlast – waagrecht von Punkt zu Punkt, im gewählten Lastfall, etwa eine Decke auf der"
        " Wand"):
        (
            "[Linienlast:Sg] – orizzontale da punto a punto, [Lastfall:nel] scelto, per esempio "
            "[Decke:un] sulla [Wand:sg]"),
    "Links {halt}": "Sinistra {halt}",
    "Mit welchem q das Gebäude im Erdbeben rechnet":
        "Con quale q [Gebäude:il] viene calcolato per [Erdbeben:il]",
    "Noch keine Querlast – quer zur Wand wirkt nichts.":
        "Ancora [Querlast:nessun] – nulla agisce trasversalmente alla [Wand:sg].",
    "Pfeiler {name}": "[Pfeiler:Sg] {name}",
    "Pfeiler {name}: b = {b} m": "[Pfeiler:Sg] {name}: b = {b} m",
    "Punktlast {name}": "[Einzellast:Sg] {name}",
    "Punktlast – an einen Knoten oder eine freie Stelle, im gewählten Lastfall, etwa ein Träger":
        (
            "[Einzellast:Sg] – in [Knoten:un] o in un punto libero, [Lastfall:nel] scelto, per "
            "esempio [Träger:un]"),
    "Querlast löschen": "Eliminare [Querlast:il]",
    "Querlast {name}": "[Querlast:Sg] {name}",
    "Querlast {name}: {wert}": "[Querlast:Sg] {name}: {wert}",
    "Rechts {halt}": "Destra {halt}",
    "Sturz über {name}: {art}": "[Sturz:Sg] sopra {name}: {art}",
    "Sturz über {name}: {art}, h_St = {h} mm, a = {a} mm":
        "[Sturz:Sg] sopra {name}: {art}, h_St = {h} mm, a = {a} mm",
    "Sturz: {art}": "[Sturz:Sg]: {art}",
    "Verhaltensbeiwert q des Gebäudes": "[Verhaltensbeiwert:Sg] q [Gebäude:del]",
    (
        "Waagrecht in der Ebene der Wand, nach rechts positiv – nur über den Öffnungen, wo die "
        "Wand zusammenhält, etwa an der Decke"):
        (
            "Orizzontale parallela alla [Wand:sg], positiva verso destra – solo sopra le "
            "[Öffnung:pl], dove [Wand:il] è solidale, per esempio [Decke:al]"),
    "Wand {name}": "[Wand:Sg] {name}",
    "Wand – ihr Umriss in der Ansicht, ein Rechteck aus zwei Ecken":
        "[Wand:Sg] – il suo contorno in [Ansicht:sg], un rettangolo da due [Ecke:pl]",
    "Was über der Öffnung trägt": "Cosa porta sopra [Öffnung:il]",
    "Wie hoch der Sturz ist": "Altezza [Sturz:del]",
    "Wie weit der Sturz auf jeder Seite auf dem Mauerwerk liegt":
        "Quanto [Sturz:il] poggia sulla [Mauerwerk:sg] su ogni lato",
    "Woher die Querlast kommt": "Da dove viene [Querlast:il]",
    "bis zur Mitte der Wand": "fino al centro della [Wand:sg]",
    (
        "die Querlast trägt ein lotrechtes Gewölbe zwischen Kopf und Fuss, mit gehaltenen Rändern "
        "auch ein waagrechtes – das stärkere gilt"):
        (
            "[Querlast:Il] è portato da [Gewölbe:un] verticale tra testa e piede, con [Rand:pl] "
            "trattenuti anche da una orizzontale – vale la più forte"),
    "nicht geführt oder ohne Einwirkung": "non eseguita o senza [Einwirkung:sg]",
    "positiv zur Seite, von der aus man die Ansicht sieht":
        "positivo verso il lato da cui si vede [Ansicht:il]",
    (
        "quer zur Wand, gleichmässig über ihre ganze Ansicht, in einem Lastfall – mehrere im "
        "selben Lastfall zählen zusammen"):
        (
            "trasversale alla [Wand:sg], uniforme su tutta la sua [Ansicht:sg], in [Lastfall:un] –"
            " più di uno nello stesso [Lastfall:sg] si sommano"),
    "wie bei den Lasten der Zeichnung: die Kombinationen geben ihm seinen Beiwert":
        "come per i [Last:pl] del [Zeichnung:sg]: le combinazioni gli danno il suo coefficiente",
    "wie hoch das Gebäude über dem Fundament ist": "altezza [Gebäude:del] sopra [Fundament:il]",
    "wie hoch die Mitte der Wand über dem Fundament liegt – dort greift die Ersatzkraft an":
        "altezza del centro della [Wand:sg] sopra [Fundament:il] – lì agisce [Ersatzkraft:il]",
    "{n} {n:Querlast|Querlasten}": "{n} {n:[Querlast:sg]|[Querlast:pl]}",
    "Öffnung {name}": "[Öffnung:Sg] {name}",
    "Öffnung – eine Türe oder ein Fenster, ein Rechteck aus zwei Ecken; darüber liegt ihr Sturz":
        (
            "[Öffnung:Sg] – una porta o una finestra, un rettangolo da due [Ecke:pl]; sopra si "
            "trova la sua [Sturz:sg]"),
    "über dem Fundament": "sopra [Fundament:il]",
    "– Lastfall wählen –": "– scegliere [Lastfall:un] –",
    "→ p_E = {p} kN/m², in beiden Richtungen": "→ p_E = {p} kN/m², in entrambe le direzioni",
}
