# Die Sätze aus web/js/fw*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Ein Lager an diesem Knoten": "[Auflager:Un] à ce [Knoten:sg]",
    "Ein Loch nimmt das Material in seinem Innern weg.":
        "Un trou enlève [Material:le] à l’intérieur.",
    "Eine Punktlast an diesem Knoten": "[Einzellast:Un] à ce [Knoten:sg]",
    "Hält": "Retient",
    "Ihre Ecken verschiebt man mit V; ein Loch zeichnet man darüber.":
        "On déplace leurs [Ecke:pl] avec V ; un trou se dessine par-dessus.",
    "In welchen Richtungen das Lager die Scheibe hält":
        "Dans quelles directions [Auflager:le] retient [Scheibe:le]",
    "Lager {kennung}: {wie}": "[Auflager:Sg] {kennung} : {wie}",
    "Lager – an einen Knoten oder eine freie Stelle klicken, am Rand oder innen":
        (
            "[Auflager:Sg] – cliquer sur [Knoten:un] ou un emplacement libre, [Rand:au] ou à "
            "l’intérieur"),
    "Last {kennung}: F_h = {fh} kN nach rechts, F_v = {fv} kN nach unten":
        "[Last:Sg] {kennung} : F_h = {fh} kN vers la droite, F_v = {fv} kN vers le bas",
    "Last – eine Punktlast an einen Knoten oder eine freie Stelle, in jeder Richtung":
        (
            "[Last:Sg] – [Einzellast:un] à [Knoten:un] ou à un emplacement libre, dans toute "
            "direction"),
    "Loch {kennung}": "Trou {kennung}",
    "Loch – in seinem Innern ist kein Material, auf seinem Rand schon":
        "Trou – il n’y a pas [Material:de] à l’intérieur, mais sur son [Rand:sg] oui",
    "Scheibe {kennung}": "[Scheibe:Sg] {kennung}",
    "Scheibe – ein Umriss aus Ecken; liegen mehrere da, ist Material, wo eine von ihnen ist":
        (
            "[Scheibe:Sg] – un contour défini par [Ecke:des] ; s’il y en a plusieurs, il y a "
            "[Material:du] là où se trouve l’un d’eux"),
    "Senkrecht, nach unten positiv": "Verticale, positive vers le bas",
    "Stab {nr}: Druck, N = {kraft} kN, l = {l} m":
        "[Stab:Sg] {nr} : compression, N = {kraft} kN, l = {l} m",
    "Stab {nr}: Zug, N = {kraft} kN, l = {l} m":
        "[Stab:Sg] {nr} : traction, N = {kraft} kN, l = {l} m",
    "Waagrecht, nach rechts positiv": "Horizontale, positive vers la droite",
    "am Stab N in kN, Druck negativ": "sur [Stab:le] N en kN, compression négative",
    "am Stab N in kN, Druck negativ – wo der Platz fehlt, beim Darüberfahren":
        "sur [Stab:le] N en kN, compression négative – faute de place, au survol",
    "die Form: je dunkler, desto voller": "la forme : plus c’est foncé, plus c’est plein",
    "fest in x und y": "fixe en x et y",
    "fest nur in x": "fixe seulement en x",
    "fest nur in y": "fixe seulement en y",
    "je dicker, desto grösser die Kraft": "plus c’est épais, plus la force est grande",
}
