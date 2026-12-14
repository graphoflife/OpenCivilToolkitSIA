# Die Sätze aus web/js/fw*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Ein Lager an diesem Knoten": "[Auflager:Un] a questo [Knoten:sg]",
    "Ein Loch nimmt das Material in seinem Innern weg.":
        "Un buco toglie [Material:il] al suo interno.",
    "Eine Punktlast an diesem Knoten": "[Einzellast:Un] a questo [Knoten:sg]",
    "Hält": "Trattiene",
    "Ihre Ecken verschiebt man mit V; ein Loch zeichnet man darüber.":
        "I loro [Ecke:pl] si spostano con V; un buco si disegna sopra.",
    "In welchen Richtungen das Lager die Scheibe hält":
        "In quali direzioni [Auflager:il] trattiene [Scheibe:il]",
    "Lager {kennung}: {wie}": "[Auflager:Sg] {kennung}: {wie}",
    "Lager – an einen Knoten oder eine freie Stelle klicken, am Rand oder innen":
        "[Auflager:Sg] – cliccare su [Knoten:un] o su un punto libero, [Rand:sul] o all’interno",
    "Last {kennung}: F_h = {fh} kN nach rechts, F_v = {fv} kN nach unten":
        "[Last:Sg] {kennung}: F_h = {fh} kN verso destra, F_v = {fv} kN verso il basso",
    "Last – eine Punktlast an einen Knoten oder eine freie Stelle, in jeder Richtung":
        "[Last:Sg] – [Einzellast:un] a [Knoten:un] o in un punto libero, in ogni direzione",
    "Loch {kennung}": "Buco {kennung}",
    "Loch – in seinem Innern ist kein Material, auf seinem Rand schon":
        "Buco – al suo interno non c’è [Material:sg], sul suo [Rand:sg] sì",
    "Scheibe {kennung}": "[Scheibe:Sg] {kennung}",
    "Scheibe – ein Umriss aus Ecken; liegen mehrere da, ist Material, wo eine von ihnen ist":
        (
            "[Scheibe:Sg] – un contorno fatto di [Ecke:pl]; se ce ne sono più, c’è [Material:sg] "
            "dove si trova una di esse"),
    "Senkrecht, nach unten positiv": "Verticale, positiva verso il basso",
    "Stab {nr}: Druck, N = {kraft} kN, l = {l} m":
        "[Stab:Sg] {nr}: compressione, N = {kraft} kN, l = {l} m",
    "Stab {nr}: Zug, N = {kraft} kN, l = {l} m":
        "[Stab:Sg] {nr}: trazione, N = {kraft} kN, l = {l} m",
    "Waagrecht, nach rechts positiv": "Orizzontale, positiva verso destra",
    "am Stab N in kN, Druck negativ": "sull’[Stab:sg] N in kN, compressione negativa",
    "am Stab N in kN, Druck negativ – wo der Platz fehlt, beim Darüberfahren":
        (
            "sull’[Stab:sg] N in kN, compressione negativa – dove manca lo spazio, al passaggio "
            "del mouse"),
    "die Form: je dunkler, desto voller": "la forma: più è scura, più è piena",
    "fest in x und y": "fisso in x e y",
    "fest nur in x": "fisso solo in x",
    "fest nur in y": "fisso solo in y",
    "je dicker, desto grösser die Kraft": "più è spesso, più la forza è grande",
}
