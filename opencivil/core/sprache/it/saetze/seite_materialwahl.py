# Die Sätze aus web/js/materialwahl*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Kennwerte einer Sorte als Vorlage, danach frei änderbar. Das Material heisst {name} "
        "und trägt keine Sorte."):
        (
            "[Kennwert:I] di una [Sorte:sg] come [Vorlage:sg], poi liberamente modificabili. "
            "[Material:Il] si chiama {name} e non porta alcuna [Sorte:sg]."),
    "Sorte": "[Sorte:Sg]",
    "Vorlage der Kennwerte": "[Vorlage:Sg] [Kennwert:dei]",
    (
        "{grundlage}. Das Material heisst wie die Sorte und lässt sich danach nicht mehr ändern – "
        "auch die Sorte nicht."):
        (
            "{grundlage}. [Material:Il] prende il nome della [Sorte:sg] e poi non si può più "
            "modificare – nemmeno la [Sorte:sg]."),
    "{name} anlegen": "Creare {name}",
    "«{name}» angelegt, nach {sorte}.": "«{name}» creato, in base a {sorte}.",
}
