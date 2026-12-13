# Die Sätze aus opencivil/stahlbau/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Kurve, die Figur 7 dem Profil zuweist – nur für einen Querschnitt aus einem einzigen "
        "Profil"):
        (
            "La curva che la figura 7 assegna [Profil:al] – solo per [Querschnitt:un] composta da "
            "un solo [Profil:sg]"),
    "Kurve {self.value}: α_K = {alpha_k_self_value:.2f} (Tabelle 8)":
        "Curva {self.value}: α_K = {alpha_k_self_value:.2f} (tabella 8)",
    "Querkraft in {self.richtung}": "[Querkraft:Sg] in {self.richtung}",
    "aus dem Profil": "[Profil:dal]",
    "gewählt": "scelta",
    "resultierende Querkraft": "[Querkraft:sg] risultante",
}
