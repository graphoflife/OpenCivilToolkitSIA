# Die Sätze aus web/js/materialwahl*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Kennwerte einer Sorte als Vorlage, danach frei änderbar. Das Material heisst {name} "
        "und trägt keine Sorte."):
        (
            "[Kennwert:Les] d’une [Sorte:sg] comme [Vorlage:sg], puis librement modifiables. "
            "[Material:Le] s’appelle {name} et ne porte aucune [Sorte:sg]."),
    "Sorte": "[Sorte:Sg]",
    "Vorlage der Kennwerte": "[Vorlage:Sg] des [Kennwert:pl]",
    (
        "{grundlage}. Das Material heisst wie die Sorte und lässt sich danach nicht mehr ändern – "
        "auch die Sorte nicht."):
        (
            "{grundlage}. [Material:Le] porte le nom de la [Sorte:sg] et ne peut plus être modifié"
            " ensuite – pas même la [Sorte:sg]."),
    "{name} anlegen": "Créer {name}",
    "«{name}» angelegt, nach {sorte}.": "« {name} » créé, d’après {sorte}.",
}
