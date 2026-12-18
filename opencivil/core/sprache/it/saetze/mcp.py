# Die Sätze aus opencivil/mcp/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "# Projekt «{name}» – {stand}": "# [Projekt:Sg] «{name}» – {stand}",
    "## Es fehlen Eingaben": "## Dati mancanti",
    "({titel}): {sorten}": "({titel}): {sorten}",
    "- {app} ({liste}): {eintraege}": "- {app} ({liste}): {eintraege}",
    "- {app}: Liste «{liste}», Felder «{felder}»": "- {app}: elenco «{liste}», campi «{felder}»",
    "1 Nachweis, erfüllt": "1 [Nachweis:sg], soddisfatta",
    "Angelegt": "Creato",
    "Angelegt und gewählt.": "Creato e selezionato.",
    "Das Projekt rechnet weiterhin nicht: {fehler}":
        "[Projekt:Il] continua a non calcolare: {fehler}",
    "Datei {pfad}": "[Datei:Sg] {pfad}",
    "Den ganzen Eintrag löscht eintrag_loeschen.":
        "Per eliminare [Eintrag:il] intera, usare eintrag_loeschen.",
    (
        "Die Apps – je mit ihrer Liste, so heisst «app» in den anderen Werkzeugen, und dem Namen "
        "ihrer Felder (felder):"):
        (
            "Le app – ciascuna con il suo elenco, così si chiama «app» negli altri strumenti, e il"
            " nome dei suoi campi (felder):"),
    "Die Argumente von {werkzeug} sind ein JSON-Objekt, nicht {argumente}.":
        "Gli argomenti di {werkzeug} sono un oggetto JSON, non {argumente}.",
    (
        "Die Datei stammt aus einer älteren Fassung. Beim Öffnen angepasst – gespeichert wird in "
        "der heutigen Form, die alte Datei bleibt dann als Sicherung:"):
        (
            "[Datei:Il] proviene da una versione precedente. Adattato all’apertura – si salva "
            "nella forma attuale, [Datei:il] vecchio rimane come copia di sicurezza:"),
    "Die Datei {ziel} gibt es nicht.": "[Datei:Il] {ziel} non esiste.",
    "Die Datei {ziel} lässt sich nicht lesen: {fehler}.":
        "[Datei:Il] {ziel} non si può leggere: {fehler}.",
    (
        "Die offene Mappe hat Änderungen, die noch nicht gespeichert sind – zuerst "
        "datei_speichern, oder mit verwerfen: true ohne sie weiter."):
        (
            "Il raccoglitore aperto ha modifiche non salvate – prima datei_speichern, oppure "
            "proseguire senza di esse con verwerfen: true."),
    "Ein Material legt material_anlegen an – mit Art und Sorte.":
        "Un [Material:sg] si crea con material_anlegen – con tipo e [Sorte:sg].",
    "Ein Pfad beginnt mit «/»: '/{pfad}' statt '{pfad}'.":
        "Un percorso inizia con «/»: «/{pfad}» invece di «{pfad}».",
    "Ein Projekt «{name}» gibt es in der Mappe nicht.":
        "Nel raccoglitore non c’è nessun [Projekt:sg] «{name}».",
    "Ein Werkzeug «{name}» gibt es nicht. Möglich sind: {namen}.":
        "Lo strumento «{name}» non esiste. Possibili: {namen}.",
    "Ein leerer Stapel ist keine Anfrage.": "Un lotto vuoto non è una richiesta.",
    "Eine App «{app}» gibt es nicht. Möglich sind: {moeglich}.":
        "L’app «{app}» non esiste. Possibili: {moeglich}.",
    (
        "Eine Art «{art}» gibt es nicht – gemeint ist eine App (arten) oder eine Klasse, wie "
        "felder sie unter «klasse» nennt."):
        (
            "Il tipo «{art}» non esiste – si intende un’app (arten) o un nome come lo indica "
            "felder sotto «klasse»."),
    "Eine Methode «{methode}» kennt dieser Server nicht.": "Questo server non conosce «{methode}».",
    "Eine Nachricht ist ein Objekt mit «jsonrpc»: «2.0».":
        "Un messaggio è un oggetto con «jsonrpc»: «2.0».",
    "Einen Eintrag «{eintrag}» gibt es im Projekt «{projekt}» nicht.":
        "Nel [Projekt:sg] «{projekt}» non c’è nessuna [Eintrag:sg] «{eintrag}».",
    "Einen Eintrag «{eintrag}» gibt es in {app} nicht.":
        "In {app} non c’è nessuna [Eintrag:sg] «{eintrag}».",
    "Ersetzt": "Sostituito",
    "Gelöscht: {ort} ({kennung}).": "Eliminato: {ort} ({kennung}).",
    "Gemeint ist vielleicht «{gemeint}»?": "Forse si intende «{gemeint}»?",
    "Geschrieben: {ziel} ({n} Zeichen).": "Scritto: {ziel} ({n} caratteri).",
    "Gespeichert: {ziel}.": "Salvato: {ziel}.",
    (
        "Gespeichert: {ziel}. Die Datei, die dort stand, stammt aus einer älteren Fassung; sie "
        "bleibt als Sicherung: {sicherung}."):
        (
            "Salvato: {ziel}. [Datei:Il] che c’era proviene da una versione precedente; rimane "
            "come copia di sicurezza: {sicherung}."),
    "Geändert": "Modificato",
    "Geöffnet. {ueberblick}": "Aperto. {ueberblick}",
    "In {ziel} steht kein JSON: {fehler}.": "{ziel} non contiene JSON: {fehler}.",
    "Kein JSON: {fehler}.": "Non è JSON: {fehler}.",
    "Kopiert": "Copiato",
    "Mappe: {datei}. {n} {n:Projekt|Projekte}: {projekte}.":
        "Raccoglitore: {datei}. {n} {n:[Projekt:sg]|[Projekt:pl]}: {projekte}.",
    "Materialien legt material_anlegen an, je Art mit einer ihrer Sorten:":
        (
            "I [Material:pl] si creano con material_anlegen, ciascun tipo con una delle sue "
            "[Sorte:pl]:"),
    "Möglich sind: keine.": "Possibili: nessuno.",
    "Möglich sind: {namen}.": "Possibili: {namen}.",
    "Neu angelegt. {ueberblick}": "Creato da zero. {ueberblick}",
    "Noch ist keine Projektdatei offen – zuerst datei_oeffnen oder datei_neu.":
        "Nessun [Datei:sg] di [Projekt:sg] è ancora aperto – prima datei_oeffnen o datei_neu.",
    "Ohne die Sandboxen gerechnet, wie der Bericht.":
        "Calcolato senza le sandbox, come [Bericht:il].",
    "Pfad '{pfad}'": "Percorso «{pfad}»",
    "Pfad '{pfad}': die Liste hat {n} Einträge, 0 bis {letzte}.":
        "Percorso «{pfad}»: l’elenco ha {n} [Eintrag:pl], da 0 a {letzte}.",
    "Pfad '{pfad}': die Liste ist leer.": "Percorso «{pfad}»: l’elenco è vuoto.",
    "Pfad '{pfad}': in einer Liste zählt eine Nummer ab 0, nicht «-» – «-» hängt nur an.":
        (
            "Percorso «{pfad}»: in un elenco un numero conta da 0, non «-» – «-» aggiunge solo in "
            "fondo."),
    "Pfad '{pfad}': in einer Liste zählt eine Nummer ab 0, nicht «{teil}».":
        "Percorso «{pfad}»: in un elenco un numero conta da 0, non «{teil}».",
    "Pfad '{pfad}': je Änderung entweder «wert» oder «entfernen: true».":
        "Percorso «{pfad}»: ogni modifica ha o «wert» o «entfernen: true».",
    "Pfad '{pfad}': vor «{teil}» steht ein einzelner Wert ({wert}), kein Objekt und keine Liste.":
        (
            "Percorso «{pfad}»: prima di «{teil}» c’è un valore singolo ({wert}), né oggetto né "
            "elenco."),
    "Projekt «{name}»:": "[Projekt:Sg] «{name}»:",
    "Text": "testo",
    "Unerwarteter Fehler in {werkzeug}: {art}: {text}":
        "Errore imprevisto in {werkzeug}: {art}: {text}",
    "Wohin? Die Mappe ist neu und hat noch keine Datei – pfad angeben.":
        "Dove? Il raccoglitore è nuovo e non ha ancora un [Datei:sg] – indicare pfad.",
    "Zurückgesetzt": "Reimpostato",
    "eine Liste": "un elenco",
    "noch keine": "ancora nessuna",
    "noch ohne Datei": "ancora senza [Datei:sg]",
    "rechnet nicht": "non calcola",
    "{datei}, ungespeichert": "{datei}, non salvato",
    "{name} ({kennung}, {art})": "{name} ({kennung}, {art})",
    "{name} ({kennung}, {art}, eigenes)": "{name} ({kennung}, {art}, personalizzato)",
    "{n} Nachweise, alle erfüllt": "{n} [Nachweis:pl], tutte soddisfatte",
    "{n} nicht geführt": "{n} non eseguita/e",
    "{n} von {gesamt} {gesamt:Nachweis|Nachweisen} nicht erfüllt":
        "{n} di {gesamt} {gesamt:[Nachweis:sg]|[Nachweis:pl]} non soddisfatte",
    "{n} von {gesamt} {gesamt:Nachweis|Nachweisen} nicht geführt":
        "{n} di {gesamt} {gesamt:[Nachweis:sg]|[Nachweis:pl]} non eseguite",
    "{ort} rechnet nicht für sich: ein Material rechnet in den Bauteilen, die es nehmen.":
        "{ort} non calcola da solo: un [Material:sg] si calcola negli [Bauteil:pl] che lo usano.",
    "{ort} rechnet nicht für sich: ein Skript läuft in der Konsole der Seite, nicht hier.":
        "{ort} non calcola da solo: uno script gira nella console della pagina, non qui.",
    "{was}: {ort} ({kennung}).": "{was}: {ort} ({kennung}).",
    "{wo} Nr. {i}": "{wo} n. {i}",
    "{wo} ist eines von {werte}, nicht «{wert}».": "{wo} è uno tra {werte}, non «{wert}».",
    "{wo} ist {wort}, nicht {wert}.": "{wo} è {wort}, non {wert}.",
    "{wo}: die Kennung bleibt '{kennung}' – auf sie zeigen andere Einträge.":
        "{wo}: l’identificativo resta «{kennung}» – altre [Eintrag:pl] vi fanno riferimento.",
    "{wo}: ein Argument «{name}» gibt es nicht.": "{wo}: l’argomento «{name}» non esiste.",
    "{wo}: ein Eintrag ist ein JSON-Objekt, nicht {roh}.":
        "{wo}: una [Eintrag:sg] è un oggetto JSON, non {roh}.",
    "{wo}: es fehlt «{name}» – {beschreibung}": "{wo}: manca «{name}» – {beschreibung}",
    "{ziel} gibt es schon. Überschreiben nur mit ueberschreiben: true.":
        "{ziel} esiste già. Sovrascrivere solo con ueberschreiben: true.",
    "«params» ist ein Objekt.": "«params» è un oggetto.",
    (
        "«{eintrag}» heissen mehrere: {gefunden} – mit app oder der Kennung sagen, welcher gemeint"
        " ist."):
        (
            "Più [Eintrag:pl] si chiamano «{eintrag}»: {gefunden} – indicare quale con app o "
            "l’identificativo."),
    "«{name}» (gewählt)": "«{name}» (selezionato)",
    "{name} ({kennung}, {herkunft}, nur lesen)":
        "{name} ({kennung}, {herkunft}, sola lettura)",
}
