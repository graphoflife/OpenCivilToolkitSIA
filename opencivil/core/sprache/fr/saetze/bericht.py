# Die Sätze aus opencivil/bericht/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Angaben zur Platte": "Données de [Platte:le]",
    "Bewehrung von oben nach unten": "[Bewehrung:Sg] de haut en bas",
    "Bezeichnung": "Désignation",
    "Höhe ab UK [mm]": "Hauteur depuis la face inférieure [mm]",
    "Kein Nachweis geführt.": "[Nachweis:Aucun] effectuée.",
    "Kein Nachweis: {grund}.": "[Nachweis:Aucun] : {grund}.",
    "Kennzahl": "Indicateur",
    "Lastfall «{name}»: kein Schubfluss. {grund}":
        "[Lastfall:Sg] « {name} » : pas de [Schubfluss:sg]. {grund}",
    "Nachweise": "[Nachweis:Pl]",
    "{nachweis}: nicht erfüllt.": "{nachweis} : non satisfaite.",
    "{nachweis}: nicht erfüllt. {begruendung}": "{nachweis} : non satisfaite. {begruendung}",
    "{name}: nicht erfüllt (α_eff = {grad}), ausgeschaltet.":
        "{name} : non satisfaite (α_eff = {grad}), désactivée.",
    "{name}: nicht erfüllt, ausgeschaltet.": "{name} : non satisfaite, désactivée.",
}
