# Die Sätze aus opencivil/*.py, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Ergebnisse ersetzen keine Prüfung durch eine Fachperson. Die Verantwortung für "
        "Bemessung, Ausführung und Prüfung trägt, wer sie verwendet."):
        (
            "The [Ergebnis:pl] do not replace a check by a qualified professional. Whoever uses "
            "them bears the responsibility for [Bemessung:sg], execution and checking."),
    "Dies ist eine Übersetzung; massgebend ist der deutsche Text.":
        "This is a translation; the German text is authoritative.",
    "Haftungsausschluss": "Disclaimer",
    "Jede Haftung für Schäden aus der Nutzung ist ausgeschlossen, soweit das Gesetz es zulässt.":
        "Any liability for damage arising from use is excluded to the extent permitted by law.",
    (
        "Massgebend sind die Normen und Quellen im Original; die Verweise im Werkzeug ersetzen sie"
        " nicht."):
        (
            "The [Norm:pl] and sources in their original form are authoritative; the references in"
            " the tool do not replace them."),
    (
        "OpenCivilToolkitSIA ist ein unentgeltlicher Prototyp und noch in Entwicklung. Für die "
        "Richtigkeit, die Vollständigkeit und die Aktualität seiner Ergebnisse gibt es keine "
        "Gewähr."):
        (
            "OpenCivilToolkitSIA is a free prototype and still under development. No warranty is "
            "given for the correctness, completeness or currency of its [Ergebnis:pl]."),
    "OpenCivilToolkitSIA ist von {urheber}, erreichbar unter {adresse}.":
        "OpenCivilToolkitSIA is by {urheber}, reachable at {adresse}.",
    (
        "Was man eingibt, verlässt den eigenen Rechner nicht: die Seite rechnet im Browser oder "
        "mit einem Server, den man selbst gestartet hat, und schickt nichts davon an fremde "
        "Server."):
        (
            "What you enter does not leave your own computer: the page calculates in the browser "
            "or with a server you started yourself, and sends none of it to third-party servers."),
}
