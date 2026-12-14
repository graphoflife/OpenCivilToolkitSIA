# Die Sätze aus web/js/projekte*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Alles ersetzen": "Sostituire tutto",
    "Aus «{datei}» dazugekommen: {namen}.": "Aggiunto da «{datei}»: {namen}.",
    "Darin stehen {n} Projekte: {namen}.": "Contiene {n} [Projekt:pl]: {namen}.",
    "Darin steht ein Projekt: {namen}.": "Contiene [Projekt:un]: {namen}.",
    "Datei öffnen": "Aprire [Datei:un]",
    (
        "Die Datei stammt aus einer älteren Fassung; beim Öffnen angepasst – die Datei selbst "
        "bleibt, wie sie ist:"):
        (
            "[Datei:Il] proviene da una versione precedente; adattato all’apertura – [Datei:il] "
            "stesso resta com’è:"),
    "Hinter den Projekten hier. Ein Name, den es schon gibt, bekommt eine Nummer.":
        "Dopo [Projekt:i] presenti. Un nome già esistente riceve un numero.",
    "Hinzufügen": "Aggiungere",
    "Neues Projekt – mit {stoffe} und je App einer Sandbox":
        "Nuovo [Projekt:sg] – con {stoffe} e una sandbox per app",
    "Projekt entfernen": "Rimuovere [Projekt:il]",
    "Statt {namen}.": "Al posto di {namen}.",
    "Was seit dem letzten Speichern geändert ist, geht verloren.":
        "Ciò che è cambiato dall’ultimo salvataggio va perso.",
    "Zurück kommt es nur aus einer gespeicherten Datei.": "Può tornare solo da [Datei:un] salvato.",
    "«{datei}» geöffnet: {namen}.": "«{datei}» aperto: {namen}.",
    "«{name}» angelegt – den Namen ändert das Feld oben.":
        "«{name}» creato – il campo in alto cambia il nome.",
    "«{name}» entfernen": "Rimuovere «{name}»",
    "«{name}» entfernt.": "«{name}» rimosso.",
    "«{name}» geht weg, mit allem, was darin steht. Die anderen Projekte bleiben.":
        "«{name}» viene rimosso, con tutto ciò che contiene. Gli altri [Projekt:pl] restano.",
    "«{name}» heisst schon ein anderes Projekt": "Un altro [Projekt:sg] si chiama già «{name}»",
}
