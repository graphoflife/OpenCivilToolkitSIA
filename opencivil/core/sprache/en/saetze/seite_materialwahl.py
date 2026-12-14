# Die Sätze aus web/js/materialwahl*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Kennwerte einer Sorte als Vorlage, danach frei änderbar. Das Material heisst {name} "
        "und trägt keine Sorte."):
        (
            "The [Kennwert:pl] of a [Sorte:sg] as [Vorlage:a], then freely changeable. The "
            "[Material:sg] is called {name} and carries no [Sorte:sg]."),
    "Sorte": "[Sorte:Sg]",
    "Vorlage der Kennwerte": "[Vorlage:Sg] for the [Kennwert:pl]",
    (
        "{grundlage}. Das Material heisst wie die Sorte und lässt sich danach nicht mehr ändern – "
        "auch die Sorte nicht."):
        (
            "{grundlage}. The [Material:sg] is named after the [Sorte:sg] and cannot be changed "
            "afterwards – not even the [Sorte:sg]."),
    "{name} anlegen": "Create {name}",
    "«{name}» angelegt, nach {sorte}.": "“{name}” created, based on {sorte}.",
}
