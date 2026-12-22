# Die Sätze aus web/js/platte*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Ausserhalb von α_min und α_max ist die Kurve blass gezeichnet.":
        "Outside α_min and α_max the curve is drawn faded.",
    "Betonstahl der Platte – aller Lagen und der Bügel":
        "[Betonstahl:Sg] of the [Platte:sg] – of all layers and the [Bügel:pl]",
    "Bügel-⌀ in mm; leer oder 0: keine Bügel": "[Bügel:Sg] ⌀ in mm; empty or 0: no [Bügel:pl]",
    "Bügelteilung x in mm": "[Bügel:Sg] spacing x in mm",
    "Bügelteilung y in mm": "[Bügel:Sg] spacing y in mm",
    "Bügelzahl je b": "Number of [Bügel:pl] per b",
    "Erfüllungsgrad α_eff = {grad} ({massstab})": "[Erfüllungsgrad:Sg] α_eff = {grad} ({massstab})",
    "Für k_g der Querkraft ohne Bügel und den lichten Abstand der Stäbe":
        "For k_g of the [Querkraft:sg] without [Bügel:pl] and the clear distance between bars",
    "Geometrie fehlt.": "Geometry missing.",
    "Gilt für N_Ed = {n}, gezeigt ist {gezeigt}.": "Applies to N_Ed = {n}, shown is {gezeigt}.",
    "Gleiche Oberkante, der dünnere Stab rückt nach oben": "Tops flush, the thinner bar moves up",
    "Gleiche Oberkante, jeder um seinen Halbmesser eingerückt":
        "Tops flush, each set in by its radius",
    "Gleiche Unterkante, der dünnere Stab rückt nach unten":
        "Bottoms flush, the thinner bar moves down",
    "Gleiche Unterkante, jeder um seinen Halbmesser eingerückt":
        "Bottoms flush, each set in by its radius",
    "Grundbewehrung der {nummer}. Lage entfernen": "Remove [Grundbewehrung:sg] of layer {nummer}",
    "Grösstkorn → k_g der Querkraft ohne Bügel, lichter Abstand der Stäbe":
        (
            "[Grösstkorn:Sg] → k_g of the [Querkraft:sg] without [Bügel:pl], clear distance "
            "between bars"),
    "K: {name}": "B: {name}",
    "Kein Momentenwiderstand bei diesem N → keine Kurve.":
        "No [Biegewiderstand:sg] at this N → no curve.",
    "Kein Neigungsbereich.": "No inclination range.",
    "Keine Resistenzlinie.": "No interaction curve.",
    "Knicken – {name}": "[Knicken:Sg] – {name}",
    "Knicken: {linie}": "[Knicken:Sg]: {linie}",
    "M-N-Interaktionsdiagramm": "M-N interaction [Diagramm:sg]",
    (
        "N in {einheit}, Zug positiv; leer: die des ersten Falls. Nur Punkte mit genau diesem N "
        "liegen auf der Kurve."):
        (
            "N in {einheit}, tension positive; empty: that of the first case. Only points with "
            "exactly this N lie on the curve."),
    "N_Rd = {n} bei M = {m}": "N_Rd = {n} at M = {m}",
    "Nachweise und Analysen": "[Nachweis:Pl] and analyses",
    (
        "Normalzug: α_min = {alpha} – unter Zug mindestens 40°. Ausserhalb der Grenzen ist die "
        "Kurve blass gezeichnet."):
        (
            "Axial tension: α_min = {alpha} – under tension at least 40°. Outside the limits the "
            "curve is drawn faded."),
    "OK|kante": "Top",
    "Plattenquerschnitt": "[Platte:Sg] [Querschnitt:sg]",
    "Querkraft über Moment – {name}": "[Querkraft:Sg] versus [Moment:sg] – {name}",
    "Querkraft über Neigung – {name}": "[Querkraft:Sg] versus inclination – {name}",
    "Querkraftbewehrung (Abstand wie Teilung y)": "[Querkraftbewehrung:Sg] (spacing as in y)",
    "Querkraftbewehrung entfernen": "Remove [Querkraftbewehrung:sg]",
    "Querkraftwiderstand über dem Moment": "[Querkraftwiderstand:Sg] versus [Moment:sg]",
    "Querkraftwiderstand über der Neigung der Druckdiagonalen":
        "[Querkraftwiderstand:Sg] versus inclination of the [Druckdiagonale:pl]",
    "Resistenzlinie: {linie} (massgebend)": "Interaction curve: {linie} (governing)",
    "Stabzahl je b": "Number of bars per b",
    "Stk": "pcs",
    "Streifen in x: A_s, M und N je b. y: je 1000 mm":
        "Strip in x: A_s, M and N per b. y: per 1000 mm",
    "Teilung in mm oder Stabzahl je b – Klicken schaltet um":
        "Spacing in mm or number of bars per b – click to switch",
    (
        "Tragrichtung der {nummer}. Lage – die {partner}. bekommt die Gegenrichtung. Klicken "
        "schaltet um."):
        (
            "Spanning direction of layer {nummer} – layer {partner} gets the other direction. "
            "Click to switch."),
    "UK|kante": "Bot.",
    "V_Ed = {v} bei α = {alpha}": "V_Ed = {v} at α = {alpha}",
    "V_Rd,c (Druckdiagonale)": "V_Rd,c ([Druckdiagonale:sg])",
    "V_Rd,s (Bügel)": "V_Rd,s ([Bügel:pl])",
    "Wie Grund und Zulage dieser Lage zueinander liegen":
        "How [Grundbewehrung:sg] and [Zulage:sg] of this layer lie relative to each other",
    "Zug oben": "Tension at top",
    "Zug unten": "Tension at bottom",
    "Zulage zur Grundbewehrung": "[Zulage:Sg] relative to [Grundbewehrung:sg]",
    "Zulagebewehrung der {nummer}. Lage entfernen": "Remove [Zulage:sg] of layer {nummer}",
    "blasser = Zulage": "fainter = [Zulage:sg]",
    "gilt für N_Ed =": "applies to N_Ed =",
    "günstig": "favourable",
    "ungünstig": "unfavourable",
    "v_Rd bei {m}": "v_Rd at {m}",
    "v_Rd nach Fliessbeginn": "v_Rd after onset of yielding",
    "von unten nach oben": "from bottom to top",
    "x-Richtung (angeschnitten)": "x direction (cut)",
    "y-Richtung (durchgezogen, in der Schnittebene)":
        "y direction (continuous, in the plane of the [Schnitt:sg])",
    "{lage}. Grund {menge} ({richtung})": "{lage}. [Grundbewehrung:Sg] {menge} ({richtung})",
    "{lage}. Zulage {menge} ({richtung})": "{lage}. [Zulage:Sg] {menge} ({richtung})",
    "{linie} (nur Vergleich)": "{linie} (comparison only)",
    "{nummer}. Lage": "Layer {nummer}",
    "{zeichen} – Neigung der Druckdiagonalen [{einheit}]":
        "{zeichen} – inclination of the [Druckdiagonale:pl] [{einheit}]",
    "– – –  gemessener Weg zur Linie": "– – –  measured path to the curve",
    "⌀ in mm; leer oder 0: keine Bewehrung": "⌀ in mm; empty or 0: no [Bewehrung:sg]",
    "dazu ΔN = {zug} aus der Querkraft → N = {n}":
        "plus ΔN = {zug} from the [Querkraft:sg] → N = {n}",
}
