# Die Sätze aus opencivil/bericht/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Angaben zur Platte": "[Platte:Sg] data",
    "Bewehrung von oben nach unten": "[Bewehrung:Sg] from top to bottom",
    "Bezeichnung": "Designation",
    "Höhe ab UK [mm]": "Height above the underside [mm]",
    "Kein Nachweis geführt.": "No [Nachweis:sg] carried out.",
    "Kein Nachweis: {grund}.": "No [Nachweis:sg]: {grund}.",
    "Kennzahl": "Key figure",
    "Lastfall «{name}»: kein Schubfluss. {grund}":
        "[Lastfall:Sg] “{name}”: no [Schubfluss:sg]. {grund}",
    "Nachweise": "[Nachweis:Pl]",
    "{nachweis}: nicht erfüllt.": "{nachweis}: not satisfied.",
    "{nachweis}: nicht erfüllt. {begruendung}": "{nachweis}: not satisfied. {begruendung}",
    "{name}: nicht erfüllt (α_eff = {grad}), ausgeschaltet.":
        "{name}: not satisfied (α_eff = {grad}), switched off.",
    "{name}: nicht erfüllt, ausgeschaltet.": "{name}: not satisfied, switched off.",
}
