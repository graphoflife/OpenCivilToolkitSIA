# Die Sätze aus opencivil/programm/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "An GitHub geht nur die Frage nach den Fassungen, keine Projektdaten; GitHub sieht dabei "
        "die IP-Adresse dieses Rechners."):
        (
            "A GitHub va solo la domanda sulle versioni, nessun dato di [Projekt:sg]; GitHub vede "
            "l’indirizzo IP di questo computer."),
    "Ausgetragen.": "Rimosso.",
    "Ausgetragen: {datei} ist gelöscht.": "Rimosso: {datei} è eliminato.",
    "Bei GitHub fehlt {was}.": "Su GitHub manca {was}.",
    "Beim nächsten Start läuft Fassung {nummer}.": "Al prossimo avvio gira la versione {nummer}.",
    "Claude Desktop ganz beenden und neu starten, damit es gilt.":
        "Chiudere del tutto Claude Desktop e riavviarlo perché abbia effetto.",
    "Claude Desktop ist auf diesem Rechner nicht eingerichtet.":
        "Claude Desktop non è installato su questo computer.",
    "Claude Desktop kennt das Programm nicht.": "Claude Desktop non conosce il programma.",
    "Claude Desktop kennt dieses Programm nicht – die Einstellungen bleiben, wie sie sind.":
        "Claude Desktop non conosce questo programma – le impostazioni restano come sono.",
    "Claude Desktop mit dem Programm rechnen lassen, über MCP":
        "Far calcolare Claude Desktop con il programma, tramite MCP",
    "Claude Desktop rechnet mit dem Programm, auch wenn kein Fenster offen ist.":
        "Claude Desktop calcola con il programma, anche quando nessuna finestra è aperta.",
    (
        "Das Programm der Fassung {nummer} kam anders an, als seine Prüfsumme sagt – nichts "
        "geändert. Später nochmals."):
        (
            "Il programma della versione {nummer} è arrivato diverso da quanto dice la sua somma "
            "di controllo – nulla è cambiato. Riprovare più tardi."),
    (
        "Das Programm läuft aus dem Quellcode und holt keine Fassungen: im Ordner des Codes mit "
        "«git pull» aktualisieren."):
        (
            "Il programma gira dal codice sorgente e non scarica versioni: aggiornare con «git "
            "pull» nella cartella del codice."),
    (
        "Das Programm läuft aus dem Quellcode. Ins Menü und in Claude Desktop trägt sich das Paket"
        " des Programms ein; Claude Code findet es im Repo über .mcp.json."):
        (
            "Il programma gira dal codice sorgente. È il pacchetto del programma che si registra "
            "nel menu e in Claude Desktop; Claude Code lo trova nel repository tramite .mcp.json."),
    "Das Programm wäre ausgepackt grösser als erwartet.":
        "Decompresso, il programma sarebbe più grande del previsto.",
    "Das Programm {wo} eintragen": "Registrare il programma {wo}",
    "Das Zip des Programms ist beschädigt, bei «{name}».":
        "Lo zip del programma è danneggiato, in «{name}».",
    "Das Zip des Programms ist beschädigt.": "Lo zip del programma è danneggiato.",
    "Der Eintrag {wo} zeigt jetzt hierher; das Programm lag vorher in {ziel}.":
        "[Eintrag:Il] {wo} ora punta qui; prima il programma si trovava in {ziel}.",
    "Der Eintrag {wo} zeigt noch auf {ziel}: {fehler}":
        "[Eintrag:Il] {wo} punta ancora a {ziel}: {fehler}",
    "Der Zugang für Claude Desktop zeigt jetzt hierher; das Programm lag vorher in {ziel}.":
        "L’accesso per Claude Desktop ora punta qui; prima il programma si trovava in {ziel}.",
    "Der Zugang für Claude Desktop zeigt noch auf {ziel}: {fehler}":
        "L’accesso per Claude Desktop punta ancora a {ziel}: {fehler}",
    "Die Anfrage «{name}» nimmt ein Objekt.": "La richiesta «{name}» prende un oggetto.",
    "Die Einstellungen von vorher liegen in «{datei}».":
        "Le impostazioni precedenti si trovano in «{datei}».",
    "Eben holt schon jemand eine Fassung – gleich nochmals.":
        "Una versione è già in fase di scaricamento – riprovare tra un attimo.",
    "Eingetragen in {datei}.": "Registrato in {datei}.",
    "Eingetragen.": "Registrato.",
    "Es läuft Fassung {laeuft}.": "Gira la versione {laeuft}.",
    "Es läuft Fassung {laeuft}; beim nächsten Start Fassung {startet}.":
        "Gira la versione {laeuft}; al prossimo avvio la versione {startet}.",
    "Fassung {name}": "Versione {name}",
    "Fassung {nummer} braucht ein neues Paket: {grund}.":
        "La versione {nummer} ha bisogno di un nuovo pacchetto: {grund}.",
    (
        "Fassung {nummer} ist da, braucht aber ein neues Paket: {grund}. Das ganze Paket neu "
        "laden, von der Seite der Freigaben."):
        (
            "La versione {nummer} è disponibile, ma ha bisogno di un nuovo pacchetto: {grund}. "
            "Scaricare di nuovo l’intero pacchetto dalla pagina delle pubblicazioni."),
    (
        "Fassung {nummer} ist geholt. Sie läuft, sobald das Programm neu startet: alle seine "
        "Fenster schliessen und es wieder öffnen."):
        (
            "La versione {nummer} è scaricata. Gira appena il programma si riavvia: chiudere tutte"
            " le sue finestre e riaprirlo."),
    "Fassung {nummer} liegt nicht im Paket.": "La versione {nummer} non è nel pacchetto.",
    "Fassung {nummer} lässt sich nicht ins Paket legen: {grund}.":
        "La versione {nummer} non si può mettere nel pacchetto: {grund}.",
    "Fassung {nummer} wird eben geholt …": "La versione {nummer} è in fase di scaricamento …",
    (
        "Fragt GitHub beim Start, höchstens einmal am Tag, und holt eine neue Fassung von selbst; "
        "sie läuft ab dem nächsten Start."):
        (
            "Chiede a GitHub all’avvio, al massimo ogni giorno, e scarica da sé una nuova "
            "versione; gira dal prossimo avvio."),
    (
        "Fragt GitHub beim Start, höchstens einmal am Tag, und sagt eine neue Fassung einmal an; "
        "geholt wird sie erst auf Klick."):
        (
            "Chiede a GitHub all’avvio, al massimo ogni giorno, e annuncia una nuova versione "
            "senza ripetersi; viene scaricata solo con un clic."),
    "Fragt GitHub nie von selbst, nur mit «Jetzt prüfen».":
        "Non chiede mai a GitHub da sé, solo con «Controlla ora».",
    "Gefragt {wann} – {fehler}": "Chiesto {wann} – {fehler}",
    "Gefragt {wann}: Fassung {nummer} ist da.":
        "Chiesto {wann}: la versione {nummer} è disponibile.",
    "Gefragt {wann}: Fassung {nummer} ist die neueste.":
        "Chiesto {wann}: la versione {nummer} è la più recente.",
    "Gefragt {wann}: noch keine Fassung freigegeben.":
        "Chiesto {wann}: ancora nessuna versione pubblicata.",
    "GitHub antwortet nicht mit der Liste der Freigaben.":
        "GitHub non risponde con l’elenco delle pubblicazioni.",
    "GitHub ist nicht erreichbar: {grund}.": "GitHub non è raggiungibile: {grund}.",
    (
        "GitHub nimmt von diesem Rechner gerade keine Fragen an – es sind höchstens 60 je Stunde. "
        "Später nochmals."):
        (
            "GitHub attualmente non accetta domande da questo computer – al massimo 60 all’ora. "
            "Riprovare più tardi."),
    "Im Menü der Programme": "Nel menu dei programmi",
    "Im Ordner Programme": "Nella cartella Applicazioni",
    "Im Startmenü": "Nel menu Start",
    "Im Zip der Fassung {nummer} liegt nicht Fassung {nummer} – nichts geändert.":
        "Lo zip della versione {nummer} non contiene la versione {nummer} – nulla è cambiato.",
    "Im Zip liegt etwas, das nicht ins Programm gehört: «{name}».":
        "Lo zip contiene qualcosa che non appartiene al programma: «{name}».",
    "Im Zip liegt kein Programm.": "Lo zip non contiene alcun programma.",
    "In Claude Desktop heisst schon ein Zugang «{name}»: {zeile}. «ja» lässt ihn hierher zeigen.":
        "Claude Desktop ha già un accesso chiamato «{name}»: {zeile}. «sì» lo fa puntare qui.",
    (
        "In {datei} steht nicht, was Claude Desktop dort erwartet – das Programm ändert die Datei "
        "nicht."):
        (
            "{datei} non contiene ciò che Claude Desktop vi si aspetta – il programma non modifica"
            " [Datei:il]."),
    "In «{summen}» fehlt die Prüfsumme von «{name}».":
        "In «{summen}» manca la somma di controllo di «{name}».",
    "Mit Claude Desktop": "Con Claude Desktop",
    "Nicht {wo}.": "Non {wo}.",
    "Noch nicht nach neuen Fassungen gefragt.": "Non ancora chiesto se ci sono nuove versioni.",
    (
        "Sie kennt Datenfassung {eigene}: was eine neuere Fassung schon in Datenfassung {hoechste}"
        " gespeichert hat, öffnet sie nicht. Eine Datei, die beim Umschreiben daneben gesichert "
        "wurde, schon."):
        (
            "Conosce la versione dei dati {eigene}: ciò che una versione più recente ha già "
            "salvato nella versione dei dati {hoechste} non lo apre. Un [Datei:sg] salvato accanto"
            " durante la conversione, sì."),
    "Von einer Fassung {nummer} weiss das Programm nichts – zuerst «Jetzt prüfen».":
        "Il programma non sa nulla di una versione {nummer} – prima «Controlla ora».",
    "am {tag}.{monat}.{jahr} um {zeit}": "il {tag}.{monat}.{jahr} alle {zeit}",
    "aus": "disattivato",
    "das Zertifikat liess sich nicht prüfen ({grund})":
        "il certificato non si è potuto verificare ({grund})",
    "die Liste der Freigaben": "l’elenco delle pubblicazioni",
    "die Verbindung brach ab": "il trasferimento si è interrotto",
    "die Verbindung wurde abgewiesen": "il server ha rifiutato la richiesta",
    "eine Umleitung weg von https, nach {newurl}":
        "un reindirizzamento fuori da https, verso {newurl}",
    "heute um {zeit}": "oggi alle {zeit}",
    "im Menü der Programme": "nel menu dei programmi",
    "im Ordner Programme": "nella cartella Applicazioni",
    "im Startmenü": "nel menu Start",
    "kein Netz – der Name des Servers lässt sich nicht auflösen":
        "nessuna rete – il nome del server non si può risolvere",
    "keine Antwort innert {s:.0f} s": "nessuna risposta entro {s:.0f} s",
    "nur melden": "solo segnalare",
    "sie braucht für die App «Python» ein anderes Pyodide, als im Paket liegt":
        "per l’app «Python» ha bisogno di un Pyodide diverso da quello nel pacchetto",
    "sie rechnet mit Python {braucht}, im Paket ist Python {python}":
        "calcola con Python {braucht}, nel pacchetto c’è Python {python}",
    "sie rechnet mit Python {braucht}, im Paket ist keines genannt":
        "calcola con Python {braucht}, il pacchetto non ne indica nessuno",
    "{datei} lässt sich nicht anlegen: {grund}.": "{datei} non si può creare: {grund}.",
    "{datei} lässt sich nicht lesen: {grund}.": "{datei} non si può leggere: {grund}.",
    "{datei} lässt sich nicht löschen: {grund}.": "{datei} non si può eliminare: {grund}.",
    "{datei} lässt sich nicht schreiben: {grund}.": "{datei} non si può scrivere: {grund}.",
    "{pfad} lässt sich nicht lesen: {grund}.": "{pfad} non si può leggere: {grund}.",
    "{pfad} lässt sich nicht löschen: {grund}.": "{pfad} non si può eliminare: {grund}.",
    "{was} ist grösser als erwartet – mehr als {mb} MB.":
        "{was} è più grande del previsto – più di {mb} MB.",
    "{was} ist grösser als erwartet.": "{was} è più grande del previsto.",
    "{was} ist kein Text.": "{was} non è testo.",
    "{was} kam nicht ganz an – die Verbindung brach ab.":
        "{was} non è arrivato per intero – il trasferimento si è interrotto.",
    "{was} kam nicht ganz an – die Verbindung brach ab: {grund}.":
        "{was} non è arrivato per intero – il trasferimento si è interrotto: {grund}.",
    "{was} kam nicht: GitHub antwortet mit Fehler {code}.":
        "{was} non è arrivato: GitHub risponde con l’errore {code}.",
    "{wo} steht das Programm aus {ziel}; «ja» lässt den Eintrag hierher zeigen.":
        "{wo} c’è il programma da {ziel}; «sì» fa puntare qui [Eintrag:il].",
    "{wo} steht dieses Programm nicht – der Eintrag bleibt, wie er ist.":
        "Questo programma non è {wo} – [Eintrag:il] resta com’è.",
    "{ziel} liegt im Weg und lässt sich nicht löschen.":
        "{ziel} è d’intralcio e non si può eliminare.",
    "«{name}» steht {wo}.": "«{name}» è {wo}.",
}
