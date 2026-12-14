# Die Sätze aus opencivil/*.py, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Ergebnisse ersetzen keine Prüfung durch eine Fachperson. Die Verantwortung für "
        "Bemessung, Ausführung und Prüfung trägt, wer sie verwendet."):
        (
            "I [Ergebnis:pl] non sostituiscono il controllo da parte di una persona qualificata. "
            "La responsabilità [Bemessung:del], dell’esecuzione e del controllo spetta a chi li "
            "utilizza."),
    "Dies ist eine Übersetzung; massgebend ist der deutsche Text.":
        "Questa è una traduzione; fa fede il testo tedesco.",
    "Haftungsausschluss": "Esclusione di responsabilità",
    "Jede Haftung für Schäden aus der Nutzung ist ausgeschlossen, soweit das Gesetz es zulässt.":
        (
            "È esclusa ogni responsabilità per danni derivanti dall’uso, nella misura consentita "
            "dalla legge."),
    (
        "Massgebend sind die Normen und Quellen im Original; die Verweise im Werkzeug ersetzen sie"
        " nicht."):
        (
            "Fanno fede le [Norm:pl] e le fonti originali; i rimandi nello strumento non le "
            "sostituiscono."),
    (
        "OpenCivilToolkitSIA ist ein unentgeltlicher Prototyp und noch in Entwicklung. Für die "
        "Richtigkeit, die Vollständigkeit und die Aktualität seiner Ergebnisse gibt es keine "
        "Gewähr."):
        (
            "OpenCivilToolkitSIA è un prototipo gratuito, ancora in fase di elaborazione. Non si "
            "fornisce alcuna garanzia sulla correttezza, la completezza e l’attualità dei suoi "
            "[Ergebnis:pl]."),
    "OpenCivilToolkitSIA ist von {urheber}, erreichbar unter {adresse}.":
        "OpenCivilToolkitSIA è di {urheber}, raggiungibile all’indirizzo {adresse}.",
    (
        "Was man eingibt, verlässt den eigenen Rechner nicht: die Seite rechnet im Browser oder "
        "mit einem Server, den man selbst gestartet hat, und schickt nichts davon an fremde "
        "Server."):
        (
            "Ciò che inserite non lascia il vostro computer: la pagina calcola nel browser o con "
            "un server avviato da voi stessi, e non ne invia nulla a server di terzi."),
}
