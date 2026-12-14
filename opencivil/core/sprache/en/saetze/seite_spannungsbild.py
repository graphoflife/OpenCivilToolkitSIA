# Die Sätze aus web/js/spannungsbild*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bewehrungslage": "[Bewehrungslage:Sg]",
    "Dehnung und Spannung über die Höhe": "[Dehnung:Sg] and [Spannung:sg] over the height",
    "Dehnung ε [‰]": "[Dehnung:Sg] ε [‰]",
    "Druck im {werkstoff}": "Compression in {werkstoff}",
    "Querschnitt aus {werkstoff} – ohne Beton reisst er nicht":
        "[Querschnitt:Sg] of {werkstoff} – without [Beton:sg] no [Riss:pl] form",
    "Querschnitt: ungerissen bis zum Riss, darüber gerissen (ohne Zugversteifung)":
        (
            "[Querschnitt:Sg]: uncracked up to the [Riss:sg], cracked beyond (without tension "
            "stiffening)"),
    "Spannung σ [N/mm²]": "[Spannung:Sg] σ [N/mm²]",
    "Zug im {werkstoff}": "Tension in {werkstoff}",
    "immer gerissen, ohne f_ct (II)": "always cracked, without f_ct (II)",
    "ungerissen (I), bis zum Riss": "uncracked (I), up to the [Riss:sg]",
    "z [mm]  (ab Rand {rand})": "z [mm]  (from [Rand:sg] {rand})",
    "{n}. Lage": "Layer {n}",
    "{werkstoff} am Rand {rand}: {wert}": "{werkstoff} at [Rand:sg] {rand}: {wert}",
    "{zeichen}: Ende der Linie – eine Faser erreicht ihre Grenzdehnung":
        "{zeichen}: end of the curve – a fibre reaches its limit [Dehnung:sg]",
    (
        "{zeichen}: Ende der Linie, der Widerstand – wie in der Tragsicherheit, wenn sie gleich "
        "wählt"):
        (
            "{zeichen}: end of the curve, the [Widerstand:sg] – as in [Tragsicherheit:sg] if it "
            "makes the same choice"),
    "{zeichen}_y: Fliessbeginn": "{zeichen}_y: onset of yielding",
}
