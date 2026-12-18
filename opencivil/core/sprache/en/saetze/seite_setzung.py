# Die Sätze aus web/js/setzung*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bezeichnung der Schicht": "Name of the layer",
    "Modul der Erstbelastung – rechnet mit q_E": "Modulus for first loading – calculates with q_E",
    "Pressung aus Erstbelastung: was darüber hinausgeht":
        "Contact pressure from first loading: what goes beyond that",
    (
        "Pressung aus Wiederbelastung: bis zu der Spannung, die der Boden schon getragen hat – "
        "etwa bis zum Gewicht des Aushubs"):
        (
            "Contact pressure from reloading: up to the [Spannung:sg] the [Boden:sg] has already carried"
            " – e.g. up to the weight of the excavation"),
    "Starr: im Punkt K, die mittlere Setzung – schlaff: unter der Mitte, die grösste":
        "Rigid: at point K, the mean [Setzung:sg] – flexible: under the centre, the largest",
    "die Seiten der Lastfläche": "the sides of the loaded area",
    "gerechnet im Punkt K, 0.13 L und 0.13 B von einer Ecke (Bild 8.15): die mittlere Setzung":
        (
            "calculated at point K, 0.13 L and 0.13 B from [Ecke:a] (Figure 8.15): the mean "
            "[Setzung:sg]"),
    "jede Schicht wird in gleich dicke Teilschichten geteilt, höchstens so dick":
        "every layer is divided into sublayers of equal thickness, at most this thick",
    "schlaff": "flexible",
    "starr": "rigid",
    "von der Sohle an nach unten; unter der letzten gilt der Baugrund als unzusammendrückbar":
        (
            "from the [Fundamentsohle:sg] downwards; below the last one the [Baugrund:sg] is taken"
            " as incompressible"),
    "{nummer}. Schicht unter der Sohle": "Layer {nummer} below the [Fundamentsohle:sg]",
    "Modul der Wiederbelastung – rechnet mit q_W; grob das 8- bis 10-Fache von M_E (Kap. 5.3)":
        "Modulus for reloading – calculates with q_W; roughly 8 to 10 times M_E (ch. 5.3)",
    "gerechnet unter der Mitte: die grösste Setzung (Kap. 8.10)":
        "calculated under the centre: the largest [Setzung:sg] (ch. 8.10)",
    (
        "je Bauwerk festzulegen, eine allgemeine Zahl gibt es nicht (SIA 267:2013, 8.5.4.1; Kap. "
        "8.12)"):
        (
            "to be set per [Bauwerk:sg], there is no general figure (SIA 267:2013, 8.5.4.1; ch. "
            "8.12)"),
    "Der Boden der Schicht – seine M_E-Werte gelten für sie":
        "The [Boden:sg] of the layer – its M_E values apply to it",
    "je Schicht ein Boden aus den Materialien: seine M_E-Werte gelten für die Schicht":
        "per layer [Boden:a] from the [Material:pl]: its M_E values apply to the layer",
    "Rechteck L × B, oder ein Streifen ohne Länge": "Rectangle L × B, or a strip without length",
    (
        "so lang, dass die Enden nicht zählen: ohne L, der Einflussfaktor der Eckformel mit a → ∞ "
        "(Kap. 3.5)"):
        (
            "so long that the ends do not count: without L, the influence factor of the [Ecke:sg] "
            "formula with a → ∞ (ch. 3.5)"),
}
