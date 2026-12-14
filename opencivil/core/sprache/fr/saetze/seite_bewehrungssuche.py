# Die Sätze aus web/js/bewehrungssuche*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Automatische Bewehrung": "[Bewehrung:Sg] automatique",
    "Bewehrung suchen": "Chercher [Bewehrung:le]",
    "Bügel mitsuchen": "Chercher aussi [Bügel:les]",
    "Bügel: {meldung}": "[Bügel:Pl] : {meldung}",
    "Bügelteilungen": "[Teilung:Pl] [Bügel:des]",
    "Dicke und Bewehrung suchen": "Chercher l’épaisseur et [Bewehrung:le]",
    "Dünner sucht die Dickenoptimierung keine Platte":
        "L’optimisation de l’épaisseur ne cherche pas [Platte:de] plus mince",
    "Dünnste Platte suchen, Dicke und Bewehrung übernehmen":
        "Chercher [Platte:le] la plus mince, reprendre l’épaisseur et [Bewehrung:le]",
    "Einmal suchen, Ergebnis in die Lagen":
        "Chercher une fois, [Ergebnis:le] écrit dans les nappes",
    "Grund + Zulage zusammen, in allen Modi; wie die Suche es verteilt, ist frei":
        (
            "[Grundbewehrung:Sg] + [Zulage:sg] ensemble, dans tous les modes ; la répartition par "
            "la recherche est libre"),
    "Grundbew. jeder Lage mindestens mit diesem ⌀; leer: Lage darf leer bleiben":
        "Arm. de base de chaque nappe au moins avec ce ⌀ ; vide : la nappe peut rester vide",
    "Modus. Ohne Kräfte: Duktilität, sprödes Versagen, Riss unter Zwang":
        "Mode. Sans forces : [Duktilität:sg], [Bruch:sg] fragile, [Riss:sg] sous [Zwängung:sg]",
    "Obergrenze je Lage": "Limite supérieure par nappe",
    "Plattendicke optimieren": "Optimiser l’épaisseur [Platte:du]",
    "Teilung in mm": "[Teilung:Sg] en mm",
    "Teilungen": "[Teilung:Pl]",
    "an|schalter": "activé",
    "die Längsbewehrung wird auch gegen die Querkraft gesucht, mit den Bügeln, wie sie liegen":
        (
            "[Längsbewehrung:le] est aussi cherchée vis-à-vis [Querkraft:du], avec [Bügel:les] "
            "tels qu’ils sont posés"),
    "erst die Längsbewehrung ohne die Querkraft, dann die Bügel für sie – keine, wo es ohne geht":
        (
            "d’abord [Längsbewehrung:le] sans [Querkraft:le], puis [Bügel:les] pour celui-ci – "
            "aucun là où cela fonctionne sans"),
    "mit Dicke": "avec épaisseur",
    "mm, Raster quadratisch: s_x = s_y": "mm, trame carrée : s_x = s_y",
    "mm, durch Komma getrennt. Grund und Zulage einer Lage: gleiche Teilung":
        (
            "mm, séparés par des virgules. [Grundbewehrung:Le] et [Zulage:le] d’une nappe : même "
            "[Teilung:sg]"),
    "sucht …": "recherche …",
    "y-Grundbew. wie x": "Arm. de base y comme x",
    "{grund}: «{alt}» bleibt.": "{grund} : « {alt} » reste.",
    "«{wert}» ist keine Zahl": "« {wert} » n’est pas un nombre",
    "⌀ in mm; Grund und Zulage leer: keine Obergrenze":
        "⌀ en mm ; [Grundbewehrung:le] et [Zulage:le] vides : pas de limite supérieure",
}
