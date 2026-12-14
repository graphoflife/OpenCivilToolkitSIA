# Die Sätze aus web/js/bewehrungssuche*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Automatische Bewehrung": "[Bewehrung:Sg] automatica",
    "Bewehrung suchen": "Cercare [Bewehrung:il]",
    "Bügel mitsuchen": "Cercare anche [Bügel:i]",
    "Bügel: {meldung}": "[Bügel:Pl]: {meldung}",
    "Bügelteilungen": "[Teilung:Pl] [Bügel:dei]",
    "Dicke und Bewehrung suchen": "Cercare lo spessore e [Bewehrung:il]",
    "Dünner sucht die Dickenoptimierung keine Platte":
        "L’ottimizzazione dello spessore non cerca [Platte:un] più sottile",
    "Dünnste Platte suchen, Dicke und Bewehrung übernehmen":
        "Cercare [Platte:il] più sottile, adottare lo spessore e [Bewehrung:il]",
    "Einmal suchen, Ergebnis in die Lagen":
        "Cercare in un solo passaggio, [Ergebnis:il] scritto negli strati",
    "Grund + Zulage zusammen, in allen Modi; wie die Suche es verteilt, ist frei":
        (
            "[Grundbewehrung:Sg] + [Zulage:sg] insieme, in tutte le modalità; la ripartizione da "
            "parte della ricerca è libera"),
    "Grundbew. jeder Lage mindestens mit diesem ⌀; leer: Lage darf leer bleiben":
        "Arm. di base di ogni strato almeno con questo ⌀; vuoto: lo strato può restare vuoto",
    "Modus. Ohne Kräfte: Duktilität, sprödes Versagen, Riss unter Zwang":
        "Modalità. Senza forze: [Duktilität:sg], [Bruch:sg] fragile, [Riss:sg] per [Zwängung:sg]",
    "Obergrenze je Lage": "Limite superiore per strato",
    "Plattendicke optimieren": "Ottimizzare lo spessore [Platte:del]",
    "Teilung in mm": "[Teilung:Sg] in mm",
    "Teilungen": "[Teilung:Pl]",
    "an|schalter": "attivato",
    "die Längsbewehrung wird auch gegen die Querkraft gesucht, mit den Bügeln, wie sie liegen":
        (
            "[Längsbewehrung:il] viene cercata anche rispetto [Querkraft:al], con [Bügel:i] come "
            "sono posate"),
    "erst die Längsbewehrung ohne die Querkraft, dann die Bügel für sie – keine, wo es ohne geht":
        (
            "prima [Längsbewehrung:il] senza [Querkraft:il], poi [Bügel:i] per essa – nessuna dove"
            " si può farne a meno"),
    "mit Dicke": "con spessore",
    "mm, Raster quadratisch: s_x = s_y": "mm, griglia quadrata: s_x = s_y",
    "mm, durch Komma getrennt. Grund und Zulage einer Lage: gleiche Teilung":
        (
            "mm, separati da virgole. [Grundbewehrung:Il] e [Zulage:il] di uno strato: stesso "
            "[Teilung:sg]"),
    "sucht …": "ricerca …",
    "y-Grundbew. wie x": "Arm. di base y come x",
    "{grund}: «{alt}» bleibt.": "{grund}: «{alt}» rimane.",
    "«{wert}» ist keine Zahl": "«{wert}» non è un numero",
    "⌀ in mm; Grund und Zulage leer: keine Obergrenze":
        "⌀ in mm; [Grundbewehrung:il] e [Zulage:il] vuote: nessun limite superiore",
}
