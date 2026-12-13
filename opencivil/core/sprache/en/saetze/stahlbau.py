# Die Sätze aus opencivil/stahlbau/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Kurve, die Figur 7 dem Profil zuweist – nur für einen Querschnitt aus einem einzigen "
        "Profil"):
        (
            "The curve that Figure 7 assigns to the [Profil:sg] – only for a [Querschnitt:sg] made"
            " of a single [Profil:sg]"),
    "Kurve {self.value}: α_K = {alpha_k_self_value:.2f} (Tabelle 8)":
        "Curve {self.value}: α_K = {alpha_k_self_value:.2f} (Table 8)",
    "Querkraft in {self.richtung}": "[Querkraft:Sg] in {self.richtung}",
    "aus dem Profil": "from the [Profil:sg]",
    "gewählt": "chosen",
    "resultierende Querkraft": "resultant [Querkraft:sg]",
}
