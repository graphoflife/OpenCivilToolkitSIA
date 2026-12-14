# Die Sätze aus opencivil/*.py, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Ergebnisse ersetzen keine Prüfung durch eine Fachperson. Die Verantwortung für "
        "Bemessung, Ausführung und Prüfung trägt, wer sie verwendet."):
        (
            "Les [Ergebnis:pl] ne remplacent pas un contrôle par une personne qualifiée. La "
            "responsabilité [Bemessung:du], de l’exécution et du contrôle incombe à qui les "
            "utilise."),
    "Dies ist eine Übersetzung; massgebend ist der deutsche Text.":
        "Ceci est une traduction ; seul le texte allemand fait foi.",
    "Haftungsausschluss": "Exclusion de responsabilité",
    "Jede Haftung für Schäden aus der Nutzung ist ausgeschlossen, soweit das Gesetz es zulässt.":
        (
            "Toute responsabilité pour les dommages résultant de l’utilisation est exclue dans la "
            "mesure permise par la loi."),
    (
        "Massgebend sind die Normen und Quellen im Original; die Verweise im Werkzeug ersetzen sie"
        " nicht."):
        (
            "Les [Norm:pl] et les sources originales font foi ; les renvois dans l’outil ne les "
            "remplacent pas."),
    (
        "OpenCivilToolkitSIA ist ein unentgeltlicher Prototyp und noch in Entwicklung. Für die "
        "Richtigkeit, die Vollständigkeit und die Aktualität seiner Ergebnisse gibt es keine "
        "Gewähr."):
        (
            "OpenCivilToolkitSIA est un prototype gratuit, encore en cours d’élaboration. Aucune "
            "garantie n’est donnée quant à l’exactitude, l’exhaustivité et l’actualité de ses "
            "[Ergebnis:pl]."),
    "OpenCivilToolkitSIA ist von {urheber}, erreichbar unter {adresse}.":
        "OpenCivilToolkitSIA est l’œuvre de {urheber}, joignable à l’adresse {adresse}.",
    (
        "Was man eingibt, verlässt den eigenen Rechner nicht: die Seite rechnet im Browser oder "
        "mit einem Server, den man selbst gestartet hat, und schickt nichts davon an fremde "
        "Server."):
        (
            "Ce que vous saisissez ne quitte pas votre ordinateur : la page calcule dans le "
            "navigateur ou avec un serveur que vous avez lancé vous-même, et n’en envoie rien à "
            "des serveurs tiers."),
}
