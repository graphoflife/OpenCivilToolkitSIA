# Die Sätze aus web/js/beispiele*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Auch neu: die {n:Sandbox|Sandboxen} von {apps}.":
        "Nouveau aussi : {n:le bac à sable|les bacs à sable} de {apps}.",
    "Beispiel laden …": "Charger [Beispiel:un] …",
    "Beispiel «{titel}» in der Sandbox.": "[Beispiel:Sg] « {titel} » dans le bac à sable.",
    "Beispiele – {titel}": "[Beispiel:Pl] – {titel}",
    "Ein Beispiel in die Sandbox laden – zu jedem steht, was es zeigt":
        "Charger [Beispiel:un] dans le bac à sable – chacun indique ce qu’il montre",
    "Keine Beispiele: {meldung}": "[Beispiel:Aucun] : {meldung}",
    "Laden": "Charger",
    "Laden ersetzt, was jetzt in der Sandbox steht":
        "Le chargement remplace ce qui se trouve maintenant dans le bac à sable",
    "Lädt auch in die {n:Sandbox|Sandboxen} von {apps}.":
        "Est aussi chargé dans {n:le bac à sable|les bacs à sable} de {apps}.",
    "Neu im Projekt: {namen}.": "Nouveau dans [Projekt:le] : {namen}.",
    "Sandbox:": "Bac à sable :",
    (
        "zum Ausprobieren. Sie steht nicht im Bericht und beginnt nach jedem Laden der Seite neu –"
        " was bleiben soll, kopieren (⧉)."):
        (
            "pour essayer. Il ne figure pas dans [Bericht:le] et recommence à zéro à chaque "
            "chargement de la page – copier ce qui doit rester (⧉)."),
    "«{titel}» in die Sandbox laden": "Charger « {titel} » dans le bac à sable",
    "«{titel}» nicht geladen: {meldung}": "« {titel} » non chargé : {meldung}",
}
