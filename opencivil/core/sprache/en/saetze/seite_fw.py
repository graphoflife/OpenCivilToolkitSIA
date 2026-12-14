# Die Sätze aus web/js/fw*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Ein Lager an diesem Knoten": "A [Auflager:sg] at this [Knoten:sg]",
    "Ein Loch nimmt das Material in seinem Innern weg.":
        "A hole removes the [Material:sg] inside it.",
    "Eine Punktlast an diesem Knoten": "A [Einzellast:sg] at this [Knoten:sg]",
    "Hält": "Holds",
    "Ihre Ecken verschiebt man mit V; ein Loch zeichnet man darüber.":
        "Their [Ecke:pl] are moved with V; a hole is drawn on top.",
    "In welchen Richtungen das Lager die Scheibe hält":
        "In which directions the [Auflager:sg] holds the [Scheibe:sg]",
    "Lager {kennung}: {wie}": "[Auflager:Sg] {kennung}: {wie}",
    "Lager – an einen Knoten oder eine freie Stelle klicken, am Rand oder innen":
        "[Auflager:Sg] – click on a [Knoten:sg] or a free spot, on the [Rand:sg] or inside",
    "Last {kennung}: F_h = {fh} kN nach rechts, F_v = {fv} kN nach unten":
        "[Last:Sg] {kennung}: F_h = {fh} kN to the right, F_v = {fv} kN downwards",
    "Last – eine Punktlast an einen Knoten oder eine freie Stelle, in jeder Richtung":
        "[Last:Sg] – a [Einzellast:sg] at a [Knoten:sg] or a free spot, in any direction",
    "Loch {kennung}": "Hole {kennung}",
    "Loch – in seinem Innern ist kein Material, auf seinem Rand schon":
        "Hole – there is no [Material:sg] inside it, but there is on its [Rand:sg]",
    "Scheibe {kennung}": "[Scheibe:Sg] {kennung}",
    "Scheibe – ein Umriss aus Ecken; liegen mehrere da, ist Material, wo eine von ihnen ist":
        (
            "[Scheibe:Sg] – an outline made of [Ecke:pl]; if there are several, there is "
            "[Material:sg] wherever one of them is"),
    "Senkrecht, nach unten positiv": "Vertical, positive downwards",
    "Stab {nr}: Druck, N = {kraft} kN, l = {l} m":
        "[Stab:Sg] {nr}: compression, N = {kraft} kN, l = {l} m",
    "Stab {nr}: Zug, N = {kraft} kN, l = {l} m":
        "[Stab:Sg] {nr}: tension, N = {kraft} kN, l = {l} m",
    "Waagrecht, nach rechts positiv": "Horizontal, positive to the right",
    "am Stab N in kN, Druck negativ": "on the [Stab:sg] N in kN, compression negative",
    "am Stab N in kN, Druck negativ – wo der Platz fehlt, beim Darüberfahren":
        "on the [Stab:sg] N in kN, compression negative – where space is lacking, on hover",
    "die Form: je dunkler, desto voller": "the shape: the darker, the fuller",
    "fest in x und y": "fixed in x and y",
    "fest nur in x": "fixed only in x",
    "fest nur in y": "fixed only in y",
    "je dicker, desto grösser die Kraft": "the thicker, the greater the force",
}
