"""
opencivil/core/sprache/it.py -- die Sätze auf Italienisch.

VERANTWORTUNG:
Zu jeder deutschen Vorlage die übersetzte, mit denselben Platzhaltern
(:class:`opencivil.core.sprache.text.T`), und zu jedem Begriff des Lexikons
sein Wort (:mod:`opencivil.core.sprache.lexikon`). Was hier fehlt, kommt
deutsch an. Ein Wort ohne Quelle ist noch nicht nachgeschlagen.
"""

from __future__ import annotations

from typing import Dict, FrozenSet

from opencivil.core.sprache.formen import Wort

#: Einzahl nur bei 1 (:data:`opencivil.core.sprache.text.EINZAHL`).
EINZAHL = "eins"

#: Die Wörter aus einem Buchstaben: am Satzanfang gross, kein Formelzeichen
#: (:func:`opencivil.core.sprache.text.satzanfang`).
EINBUCHSTABIG: FrozenSet[str] = frozenset({"a", "e", "è", "i", "o"})

#: Die Begriffe des Lexikons, je nach ihrer deutschen Einzahl.
WOERTER: Dict[str, Wort] = {
    "Beton": Wort("calcestruzzo", "calcestruzzi", "m"),
    "Betonstahl": Wort("acciaio d’armatura", "acciai d’armatura", "m"),
    "Baustahl": Wort("acciaio da costruzione", "acciai da costruzione", "m"),
    "Spannstahl": Wort("acciaio da precompressione", "acciai da precompressione", "m"),
    "Holz": Wort("legno", "legni", "m"),
    "Profilblechstahl": Wort("acciaio per lamiere grecate", "acciai per lamiere grecate", "m"),
    "Flüssigkeit": Wort("liquido", "liquidi", "m"),
    "Mauerwerk": Wort("muratura", "murature", "f"),
}

SAETZE: Dict[str, str] = {
    "und": "e",
    "oder": "o",
    "{art:m=Neuer|f=Neue|n=Neues} {art}":
        "{art:m=Nuovo|f=Nuova} {art}",
    "{art:m=Eigener|f=Eigene|n=Eigenes} {art}":
        "{art:Sg} {art:m=personalizzato|f=personalizzata}",
    "{art:einen}":
        "{art:un}",
    "{art:keinen}":
        "{art:nessun}",
    "{art:kein}":
        "{art:nessun}",
    "{arten:kein}":
        "{arten:nessun}",

    # Die Seite: die Einstellungen und die Fassung (web/js/einstellungen.js, fassung.js).
    "Einstellungen":
        "Impostazioni",
    "Fassung":
        "Versione",
    "Fassung {nummer}":
        "Versione {nummer}",
    "Datenfassung {nummer}":
        "Versione dei dati {nummer}",
    "alle Fassungen":
        "tutte le versioni",
    (
        "Die Form, in der Projekte gespeichert werden. Eine Datei aus einer älteren Datenfassung "
        "geht auf; eine aus einer neueren braucht eine neuere Fassung des Werkzeugs."):
        (
            "La forma in cui vengono salvati i progetti. Un file di una versione dei dati più "
            "vecchia si apre; uno di una più recente richiede una versione più recente dello "
            "strumento."),
    "Neu in Fassung {nummer}":
        "Novità nella versione {nummer}",
    "Sprache":
        "Lingua",
    "In dieser Sprache spricht die Seite, und in ihr schreibt sie die Berichte.":
        "La pagina parla questa lingua e vi scrive i rapporti.",
    "Auch Claude antwortet in ihr.":
        "Anche Claude risponde in essa.",
    "Ein Wechsel lädt die Seite neu; dein Stand bleibt.":
        "Un cambio ricarica la pagina; il tuo lavoro resta.",
    "Massgebend ist die deutsche Fassung; die anderen Sprachen sind Übersetzungen.":
        "Fa fede la versione tedesca; le altre lingue sono traduzioni.",
    "Die Sprache der Seite – ein Wechsel lädt sie neu":
        "La lingua della pagina – un cambio la ricarica",
    "Sprache wechseln":
        "Cambiare lingua",
    (
        "Der jetzige Stand lässt sich in diesem Browser nicht ablegen. Was nicht als Datei "
        "gespeichert ist, wäre nach dem Wechsel weg."):
        (
            "Lo stato attuale non può essere conservato in questo browser. Ciò che non è salvato "
            "in un file andrebbe perso dopo il cambio."),
    "Trotzdem wechseln":
        "Cambiare comunque",
    "Die Seite lädt neu, in der gewählten Sprache.":
        "La pagina si ricarica nella lingua scelta.",
    "Dieser Browser kann sich keine Wahl merken – die Sprache bleibt.":
        "Questo browser non può ricordare una scelta – la lingua resta.",
    "Darstellung":
        "Aspetto",
    "Die Seite hell oder dunkel. Die Wahl bleibt in diesem Browser, bis du sie änderst.":
        "La pagina chiara o scura. La scelta resta in questo browser finché non la cambi.",
    "hell":
        "chiaro",
    "dunkel":
        "scuro",
    "Die Seite hell oder dunkel – Klicken schaltet um":
        "La pagina chiara o scura – un clic la cambia",
    "Programm":
        "Programma",
    "Updates":
        "Aggiornamenti",
    "Alles zurücksetzen":
        "Ripristinare tutto",
    (
        "Was die Seite für den Betrieb ohne Netz geladen hat, bleibt. Wer etwas behalten will, "
        "speichert es vorher als Datei; «Öffnen» holt es zurück."):
        (
            "Ciò che la pagina ha caricato per funzionare senza rete resta. Chi vuole tenere "
            "qualcosa lo salva prima in un file; «Apri» lo riporta."),
    "Alle Projekte speichern":
        "Salvare tutti i progetti",
    "Alles zurücksetzen …":
        "Ripristinare tutto …",
    "«{name}»":
        "«{name}»",
    "alle Projekte mit ihren Sandboxen":
        "tutti i progetti con le loro sandbox",
    "das Projekt {name} mit seinen Sandboxen":
        "il progetto {name} con le sue sandbox",
    "die {n} Projekte {namen} mit ihren Sandboxen":
        "i {n} progetti {namen} con le loro sandbox",
    "einen aufbewahrten Stand":
        "uno stato conservato",
    "{n} aufbewahrte Stände":
        "{n} stati conservati",
    (
        "die Einstellungen der Oberfläche, etwa die Darstellung, wo die Werkzeuge im "
        "Zeichenfenster stehen und welche Bereiche zugeklappt sind"):
        (
            "le impostazioni dell’interfaccia, ad esempio l’aspetto, dove stanno gli strumenti "
            "nella finestra di disegno e quali sezioni sono chiuse"),
    (
        "Löscht den Arbeitsstand in {datei}: {projekte}. Dazu alles, was diese Seite in deinem "
        "Browser abgelegt hat: {rest}."):
        (
            "Cancella lo stato di lavoro in {datei}: {projekte}. Inoltre tutto ciò che questa "
            "pagina ha conservato nel tuo browser: {rest}."),
    "Löscht alles, was diese Seite in deinem Browser abgelegt hat: {alles}.":
        "Cancella tutto ciò che questa pagina ha conservato nel tuo browser: {alles}.",
    "Danach beginnt die Seite wie beim ersten Besuch, hell und mit dem Beispiel.":
        "Poi la pagina ricomincia come alla prima visita, chiara e con l’esempio.",
    (
        "Der jetzige Stand ist noch nicht als Datei gespeichert. Zurücksetzen lässt sich nicht "
        "zurücknehmen."):
        "Lo stato attuale non è ancora salvato in un file. Il ripristino non si può annullare.",
    "Zurücksetzen lässt sich nicht zurücknehmen.":
        "Il ripristino non si può annullare.",
    "Zurücksetzen":
        "Ripristinare",
    "Der Arbeitsstand und alles im Browser gehen weg; die Seite beginnt neu, mit dem Beispiel.":
        (
            "Lo stato di lavoro e tutto ciò che è nel browser spariscono; la pagina ricomincia, "
            "con l’esempio."),
    "Alles im Browser geht weg; die Seite beginnt neu, mit dem Beispiel.":
        "Tutto ciò che è nel browser sparisce; la pagina ricomincia, con l’esempio.",
}

#: Die deutschen Sätze, deren Übersetzung nochmals zu lesen ist: ihr deutscher
#: Satz hat sich geändert, und die Übersetzung zog mit
#: (``werkzeug/sprache_nachziehen.py``). Sie gilt weiter; fertig ist die
#: Sprache erst, wenn hier nichts mehr steht.
ZU_PRUEFEN: FrozenSet[str] = frozenset()
