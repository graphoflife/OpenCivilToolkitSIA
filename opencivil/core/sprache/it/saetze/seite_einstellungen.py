# Die Sätze aus web/js/einstellungen*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Einstellungen": "Impostazioni",
    "Fassung": "Versione",
    "Sprache": "Lingua",
    "In dieser Sprache spricht die Seite, und in ihr schreibt sie die Berichte.":
        "La pagina parla questa lingua e vi scrive [Bericht:i].",
    "Auch Claude antwortet in ihr.": "Anche Claude risponde in essa.",
    "Ein Wechsel lädt die Seite neu; dein Stand bleibt.":
        "Un cambio ricarica la pagina; il tuo lavoro resta.",
    "Massgebend ist die deutsche Fassung; die anderen Sprachen sind Übersetzungen.":
        "Fa fede la versione tedesca; le altre lingue sono traduzioni.",
    "Die Sprache der Seite – ein Wechsel lädt sie neu":
        "La lingua della pagina – un cambio la ricarica",
    "Sprache wechseln": "Cambiare lingua",
    (
        "Der jetzige Stand lässt sich in diesem Browser nicht ablegen. Was nicht als Datei "
        "gespeichert ist, wäre nach dem Wechsel weg."):
        (
            "Lo stato attuale non può essere conservato in questo browser. Ciò che non è salvato "
            "in [Datei:un] andrebbe perso dopo il cambio."),
    "Trotzdem wechseln": "Cambiare comunque",
    "Die Seite lädt neu, in der gewählten Sprache.": "La pagina si ricarica nella lingua scelta.",
    "Dieser Browser kann sich keine Wahl merken – die Sprache bleibt.":
        "Questo browser non può ricordare una scelta – la lingua resta.",
    "Darstellung": "Aspetto",
    "Die Seite hell oder dunkel. Die Wahl bleibt in diesem Browser, bis du sie änderst.":
        "La pagina chiara o scura. La scelta resta in questo browser finché non la cambi.",
    "hell": "chiaro",
    "dunkel": "scuro",
    "Die Seite hell oder dunkel – Klicken schaltet um":
        "La pagina chiara o scura – un clic la cambia",
    "Programm": "Programma",
    "Updates": "Aggiornamenti",
    "Alles zurücksetzen": "Ripristinare tutto",
    (
        "Was die Seite für den Betrieb ohne Netz geladen hat, bleibt. Wer etwas behalten will, "
        "speichert es vorher als Datei; «Öffnen» holt es zurück."):
        (
            "Ciò che la pagina ha caricato per funzionare senza rete resta. Chi vuole tenere "
            "qualcosa lo salva prima in [Datei:un]; «Apri» lo riporta."),
    "Alle Projekte speichern": "Salvare tutti [Projekt:i]",
    "Alles zurücksetzen …": "Ripristinare tutto …",
    "«{name}»": "«{name}»",
    "alle Projekte mit ihren Sandboxen": "tutti [Projekt:i] con le loro sandbox",
    "das Projekt {name} mit seinen Sandboxen": "[Projekt:il] {name} con le sue sandbox",
    "die {n} Projekte {namen} mit ihren Sandboxen":
        "i {n} [Projekt:pl] {namen} con le loro sandbox",
    "einen aufbewahrten Stand": "uno stato conservato",
    "{n} aufbewahrte Stände": "{n} stati conservati",
    (
        "die Einstellungen der Oberfläche, etwa die Darstellung, wo die Werkzeuge im "
        "Zeichenfenster stehen und welche Bereiche zugeklappt sind"):
        (
            "le impostazioni dell’interfaccia, ad esempio l’aspetto, dove stanno gli strumenti "
            "nella finestra di [Zeichnung:sg] e quali parti sono chiuse"),
    (
        "Löscht den Arbeitsstand in {datei}: {projekte}. Dazu alles, was diese Seite in deinem "
        "Browser abgelegt hat: {rest}."):
        (
            "Cancella lo stato di lavoro in {datei}: {projekte}. Inoltre tutto ciò che questa "
            "pagina ha conservato nel tuo browser: {rest}."),
    "Löscht alles, was diese Seite in deinem Browser abgelegt hat: {alles}.":
        "Cancella tutto ciò che questa pagina ha conservato nel tuo browser: {alles}.",
    "Danach beginnt die Seite wie beim ersten Besuch, hell und mit dem Beispiel.":
        "Poi la pagina ricomincia come alla prima visita, chiara e con [Beispiel:il].",
    (
        "Der jetzige Stand ist noch nicht als Datei gespeichert. Zurücksetzen lässt sich nicht "
        "zurücknehmen."):
        (
            "Lo stato attuale non è ancora salvato in [Datei:un]. Il ripristino non si può "
            "annullare."),
    "Zurücksetzen lässt sich nicht zurücknehmen.": "Il ripristino non si può annullare.",
    "Zurücksetzen": "Ripristinare",
    "Der Arbeitsstand und alles im Browser gehen weg; die Seite beginnt neu, mit dem Beispiel.":
        (
            "Lo stato di lavoro e tutto ciò che è nel browser spariscono; la pagina ricomincia, "
            "con [Beispiel:il]."),
    "Alles im Browser geht weg; die Seite beginnt neu, mit dem Beispiel.":
        "Tutto ciò che è nel browser sparisce; la pagina ricomincia, con [Beispiel:il].",
}
