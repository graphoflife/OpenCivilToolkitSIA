# Die Sätze aus web/js/bewehrungssuche*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Automatische Bewehrung": "Automatic [Bewehrung:sg]",
    "Bewehrung suchen": "Find [Bewehrung:sg]",
    "Bügel mitsuchen": "Also find [Bügel:pl]",
    "Bügel: {meldung}": "[Bügel:Pl]: {meldung}",
    "Bügelteilungen": "[Bügel:Sg] spacings",
    "Dicke und Bewehrung suchen": "Find thickness and [Bewehrung:sg]",
    "Dünner sucht die Dickenoptimierung keine Platte":
        "The thickness optimisation does not look for a thinner [Platte:sg]",
    "Dünnste Platte suchen, Dicke und Bewehrung übernehmen":
        "Find the thinnest [Platte:sg], apply thickness and [Bewehrung:sg]",
    "Einmal suchen, Ergebnis in die Lagen": "Search once, write the [Ergebnis:sg] to the layers",
    "Grund + Zulage zusammen, in allen Modi; wie die Suche es verteilt, ist frei":
        (
            "[Grundbewehrung:Sg] + [Zulage:sg] together, in all modes; how the search distributes "
            "it is free"),
    "Grundbew. jeder Lage mindestens mit diesem ⌀; leer: Lage darf leer bleiben":
        "Basic reinf. of each layer at least with this ⌀; empty: layer may stay empty",
    "Modus. Ohne Kräfte: Duktilität, sprödes Versagen, Riss unter Zwang":
        (
            "Mode. Without forces: [Duktilität:sg], brittle [Bruch:sg], [Riss:sg] under "
            "[Zwängung:sg]"),
    "Obergrenze je Lage": "Upper limit per layer",
    "Plattendicke optimieren": "Optimise [Platte:sg] thickness",
    "Teilung in mm": "Spacing in mm",
    "Teilungen": "Spacings",
    "an|schalter": "on",
    "die Längsbewehrung wird auch gegen die Querkraft gesucht, mit den Bügeln, wie sie liegen":
        (
            "the [Längsbewehrung:sg] is also designed for the [Querkraft:sg], with the [Bügel:pl] "
            "as placed"),
    "erst die Längsbewehrung ohne die Querkraft, dann die Bügel für sie – keine, wo es ohne geht":
        (
            "first the [Längsbewehrung:sg] without the [Querkraft:sg], then the [Bügel:pl] for it "
            "– none where it works without"),
    "mit Dicke": "with thickness",
    "mm, Raster quadratisch: s_x = s_y": "mm, square grid: s_x = s_y",
    "mm, durch Komma getrennt. Grund und Zulage einer Lage: gleiche Teilung":
        "mm, separated by commas. [Grundbewehrung:Sg] and [Zulage:sg] of a layer: same spacing",
    "sucht …": "searching …",
    "y-Grundbew. wie x": "y basic reinf. as x",
    "{grund}: «{alt}» bleibt.": "{grund}: “{alt}” remains.",
    "«{wert}» ist keine Zahl": "“{wert}” is not a number",
    "⌀ in mm; Grund und Zulage leer: keine Obergrenze":
        "⌀ in mm; [Grundbewehrung:sg] and [Zulage:sg] empty: no upper limit",
}
