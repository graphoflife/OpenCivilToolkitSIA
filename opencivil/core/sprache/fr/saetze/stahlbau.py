# Die Sätze aus opencivil/stahlbau/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Kurve, die Figur 7 dem Profil zuweist – nur für einen Querschnitt aus einem einzigen "
        "Profil"):
        (
            "La courbe que la figure 7 attribue [Profil:au] – uniquement pour [Querschnitt:un] "
            "composée d’un seul [Profil:sg]"),
    "Kurve {self.value}: α_K = {alpha_k_self_value:.2f} (Tabelle 8)":
        "Courbe {self.value} : α_K = {alpha_k_self_value:.2f} (tableau 8)",
    "Querkraft in {self.richtung}": "[Querkraft:Sg] selon {self.richtung}",
    "aus dem Profil": "[Profil:du]",
    "gewählt": "choisie",
    "resultierende Querkraft": "[Querkraft:sg] résultant",
}
