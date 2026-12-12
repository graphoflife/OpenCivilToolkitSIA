# Die Sätze aus web/js/fassung*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Fassung {nummer}": "Version {nummer}",
    "Datenfassung {nummer}": "Version des données {nummer}",
    "alle Fassungen": "toutes les versions",
    (
        "Die Form, in der Projekte gespeichert werden. Eine Datei aus einer älteren Datenfassung "
        "geht auf; eine aus einer neueren braucht eine neuere Fassung des Werkzeugs."):
        (
            "La forme sous laquelle [Projekt:les] sont enregistrés. [Datei:Un] d’une version des "
            "données plus ancienne s’ouvre ; [Datei:un] d’une version plus récente demande une "
            "version plus récente de l’outil."),
    "Neu in Fassung {nummer}": "Nouveau dans la version {nummer}",
}
