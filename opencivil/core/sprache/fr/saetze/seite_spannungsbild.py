# Die Sätze aus web/js/spannungsbild*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bewehrungslage": "[Bewehrungslage:Sg]",
    "Dehnung und Spannung über die Höhe": "[Dehnung:Sg] et [Spannung:sg] sur la hauteur",
    "Dehnung ε [‰]": "[Dehnung:Sg] ε [‰]",
    "Druck im {werkstoff}": "Compression dans {werkstoff}",
    "Querschnitt aus {werkstoff} – ohne Beton reisst er nicht":
        "[Querschnitt:Sg] en {werkstoff} – sans [Beton:sg], pas de [Riss:pl]",
    "Querschnitt: ungerissen bis zum Riss, darüber gerissen (ohne Zugversteifung)":
        (
            "[Querschnitt:Sg] : non fissurée jusqu’à la [Riss:sg], fissurée au-delà (sans "
            "raidissement en traction)"),
    "Spannung σ [N/mm²]": "[Spannung:Sg] σ [N/mm²]",
    "Zug im {werkstoff}": "Traction dans {werkstoff}",
    "immer gerissen, ohne f_ct (II)": "toujours fissurée, sans f_ct (II)",
    "ungerissen (I), bis zum Riss": "non fissurée (I), jusqu’à la [Riss:sg]",
    "z [mm]  (ab Rand {rand})": "z [mm]  (depuis [Rand:le] {rand})",
    "{n}. Lage": "Nappe {n}",
    "{werkstoff} am Rand {rand}: {wert}": "{werkstoff} [Rand:au] {rand} : {wert}",
    "{zeichen}: Ende der Linie – eine Faser erreicht ihre Grenzdehnung":
        "{zeichen} : fin de la courbe – une fibre atteint sa [Dehnung:sg] limite",
    (
        "{zeichen}: Ende der Linie, der Widerstand – wie in der Tragsicherheit, wenn sie gleich "
        "wählt"):
        (
            "{zeichen} : fin de la courbe, [Widerstand:le] – comme pour [Tragsicherheit:le], si "
            "elle fait le même choix"),
    "{zeichen}_y: Fliessbeginn": "{zeichen}_y : début de l’écoulement",
}
