# Die Sätze aus web/js/spannungsbild*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bewehrungslage": "[Bewehrungslage:Sg]",
    "Dehnung und Spannung über die Höhe": "[Dehnung:Sg] e [Spannung:sg] lungo l’altezza",
    "Dehnung ε [‰]": "[Dehnung:Sg] ε [‰]",
    "Druck im {werkstoff}": "Compressione in {werkstoff}",
    "Querschnitt aus {werkstoff} – ohne Beton reisst er nicht":
        "[Querschnitt:Sg] in {werkstoff} – senza [Beton:sg] non si formano [Riss:pl]",
    "Querschnitt: ungerissen bis zum Riss, darüber gerissen (ohne Zugversteifung)":
        (
            "[Querschnitt:Sg]: non fessurata fino alla [Riss:sg], fessurata oltre (senza "
            "irrigidimento a trazione)"),
    "Spannung σ [N/mm²]": "[Spannung:Sg] σ [N/mm²]",
    "Zug im {werkstoff}": "Trazione in {werkstoff}",
    "immer gerissen, ohne f_ct (II)": "sempre fessurata, senza f_ct (II)",
    "ungerissen (I), bis zum Riss": "non fessurata (I), fino alla [Riss:sg]",
    "z [mm]  (ab Rand {rand})": "z [mm]  ([Rand:dal] {rand})",
    "{n}. Lage": "Strato {n}",
    "{werkstoff} am Rand {rand}: {wert}": "{werkstoff} [Rand:al] {rand}: {wert}",
    "{zeichen}: Ende der Linie – eine Faser erreicht ihre Grenzdehnung":
        "{zeichen}: fine della curva – una fibra raggiunge la sua [Dehnung:sg] limite",
    (
        "{zeichen}: Ende der Linie, der Widerstand – wie in der Tragsicherheit, wenn sie gleich "
        "wählt"):
        (
            "{zeichen}: fine della curva, [Widerstand:il] – come [Tragsicherheit:nel], se sceglie "
            "allo stesso modo"),
    "{zeichen}_y: Fliessbeginn": "{zeichen}_y: inizio dello snervamento",
}
