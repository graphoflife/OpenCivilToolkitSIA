# Die Sätze aus web/js/fassung*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Fassung {nummer}": "Version {nummer}",
    "Datenfassung {nummer}": "Data version {nummer}",
    "alle Fassungen": "all versions",
    (
        "Die Form, in der Projekte gespeichert werden. Eine Datei aus einer älteren Datenfassung "
        "geht auf; eine aus einer neueren braucht eine neuere Fassung des Werkzeugs."):
        (
            "The form in which [Projekt:pl] are saved. [Datei:A] from an older data version opens;"
            " one from a newer one needs a newer version of the tool."),
    "Neu in Fassung {nummer}": "New in version {nummer}",
}
