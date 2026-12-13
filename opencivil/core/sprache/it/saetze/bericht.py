# Die Sätze aus opencivil/bericht/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Angaben zur Platte": "Dati [Platte:del]",
    "Bewehrung von oben nach unten": "[Bewehrung:Sg] dall’alto verso il basso",
    "Bezeichnung": "Designazione",
    "Höhe ab UK [mm]": "Altezza dal lembo inferiore [mm]",
    "Kein Nachweis geführt.": "[Nachweis:Nessun] eseguita.",
    "Kein Nachweis: {grund}.": "[Nachweis:Nessun]: {grund}.",
    "Kennzahl": "Indicatore",
    "Lastfall «{name}»: kein Schubfluss. {grund}":
        "[Lastfall:Sg] «{name}»: nessun [Schubfluss:sg]. {grund}",
    "Nachweise": "[Nachweis:Pl]",
    "{nachweis}: nicht erfüllt.": "{nachweis}: non soddisfatta.",
    "{nachweis}: nicht erfüllt. {begruendung}": "{nachweis}: non soddisfatta. {begruendung}",
    "{name}: nicht erfüllt (α_eff = {grad}), ausgeschaltet.":
        "{name}: non soddisfatta (α_eff = {grad}), disattivata.",
    "{name}: nicht erfüllt, ausgeschaltet.": "{name}: non soddisfatta, disattivata.",
}
