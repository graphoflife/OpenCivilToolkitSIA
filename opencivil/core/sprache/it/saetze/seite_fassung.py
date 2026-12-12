# Die Sätze aus web/js/fassung*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Fassung {nummer}": "Versione {nummer}",
    "Datenfassung {nummer}": "Versione dei dati {nummer}",
    "alle Fassungen": "tutte le versioni",
    (
        "Die Form, in der Projekte gespeichert werden. Eine Datei aus einer älteren Datenfassung "
        "geht auf; eine aus einer neueren braucht eine neuere Fassung des Werkzeugs."):
        (
            "La forma in cui vengono salvati [Projekt:i]. [Datei:Un] di una versione dei dati più "
            "vecchia si apre; uno di una più recente richiede una versione più recente dello "
            "strumento."),
    "Neu in Fassung {nummer}": "Novità nella versione {nummer}",
}
