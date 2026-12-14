# Die Sätze aus opencivil/programm/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "An GitHub geht nur die Frage nach den Fassungen, keine Projektdaten; GitHub sieht dabei "
        "die IP-Adresse dieses Rechners."):
        (
            "Only the question about versions goes to GitHub, no [Projekt:sg] data; GitHub sees "
            "the IP address of this computer."),
    "Ausgetragen.": "Removed.",
    "Ausgetragen: {datei} ist gelöscht.": "Removed: {datei} is deleted.",
    "Bei GitHub fehlt {was}.": "{was} is missing on GitHub.",
    "Beim nächsten Start läuft Fassung {nummer}.": "Version {nummer} runs at the next start.",
    "Claude Desktop ganz beenden und neu starten, damit es gilt.":
        "Quit Claude Desktop completely and restart it for this to take effect.",
    "Claude Desktop ist auf diesem Rechner nicht eingerichtet.":
        "Claude Desktop is not set up on this computer.",
    "Claude Desktop kennt das Programm nicht.": "Claude Desktop does not know the program.",
    "Claude Desktop kennt dieses Programm nicht – die Einstellungen bleiben, wie sie sind.":
        "Claude Desktop does not know this program – the settings stay as they are.",
    "Claude Desktop mit dem Programm rechnen lassen, über MCP":
        "Let Claude Desktop compute with the program, via MCP",
    "Claude Desktop rechnet mit dem Programm, auch wenn kein Fenster offen ist.":
        "Claude Desktop computes with the program, even when no window is open.",
    (
        "Das Programm der Fassung {nummer} kam anders an, als seine Prüfsumme sagt – nichts "
        "geändert. Später nochmals."):
        (
            "The program of version {nummer} arrived differently from what its checksum says – "
            "nothing changed. Try again later."),
    (
        "Das Programm läuft aus dem Quellcode und holt keine Fassungen: im Ordner des Codes mit "
        "«git pull» aktualisieren."):
        (
            "The program runs from the source code and does not fetch versions: update with “git "
            "pull” in the code folder."),
    (
        "Das Programm läuft aus dem Quellcode. Ins Menü und in Claude Desktop trägt sich das Paket"
        " des Programms ein; Claude Code findet es im Repo über .mcp.json."):
        (
            "The program runs from the source code. It is the program’s package that adds itself "
            "to the menu and to Claude Desktop; Claude Code finds it in the repo via .mcp.json."),
    "Das Programm wäre ausgepackt grösser als erwartet.":
        "Unpacked, the program would be larger than expected.",
    "Das Programm {wo} eintragen": "Add the program {wo}",
    "Das Zip des Programms ist beschädigt, bei «{name}».":
        "The program’s zip is damaged, at “{name}”.",
    "Das Zip des Programms ist beschädigt.": "The program’s zip is damaged.",
    "Der Eintrag {wo} zeigt jetzt hierher; das Programm lag vorher in {ziel}.":
        "The [Eintrag:sg] {wo} now points here; the program used to be in {ziel}.",
    "Der Eintrag {wo} zeigt noch auf {ziel}: {fehler}":
        "The [Eintrag:sg] {wo} still points to {ziel}: {fehler}",
    "Der Zugang für Claude Desktop zeigt jetzt hierher; das Programm lag vorher in {ziel}.":
        "The connection for Claude Desktop now points here; the program used to be in {ziel}.",
    "Der Zugang für Claude Desktop zeigt noch auf {ziel}: {fehler}":
        "The connection for Claude Desktop still points to {ziel}: {fehler}",
    "Die Anfrage «{name}» nimmt ein Objekt.": "The request “{name}” takes an object.",
    "Die Einstellungen von vorher liegen in «{datei}».": "The previous settings are in “{datei}”.",
    "Eben holt schon jemand eine Fassung – gleich nochmals.":
        "A version is already being fetched – try again shortly.",
    "Eingetragen in {datei}.": "Added in {datei}.",
    "Eingetragen.": "Added.",
    "Es läuft Fassung {laeuft}.": "Version {laeuft} is running.",
    "Es läuft Fassung {laeuft}; beim nächsten Start Fassung {startet}.":
        "Version {laeuft} is running; at the next start, version {startet}.",
    "Fassung {name}": "Version {name}",
    "Fassung {nummer} braucht ein neues Paket: {grund}.":
        "Version {nummer} needs a new package: {grund}.",
    (
        "Fassung {nummer} ist da, braucht aber ein neues Paket: {grund}. Das ganze Paket neu "
        "laden, von der Seite der Freigaben."):
        (
            "Version {nummer} is available but needs a new package: {grund}. Download the whole "
            "package again from the releases page."),
    (
        "Fassung {nummer} ist geholt. Sie läuft, sobald das Programm neu startet: alle seine "
        "Fenster schliessen und es wieder öffnen."):
        (
            "Version {nummer} has been fetched. It runs as soon as the program restarts: close all"
            " its windows and open it again."),
    "Fassung {nummer} liegt nicht im Paket.": "Version {nummer} is not in the package.",
    "Fassung {nummer} lässt sich nicht ins Paket legen: {grund}.":
        "Version {nummer} cannot be put into the package: {grund}.",
    "Fassung {nummer} wird eben geholt …": "Version {nummer} is being fetched …",
    (
        "Fragt GitHub beim Start, höchstens einmal am Tag, und holt eine neue Fassung von selbst; "
        "sie läuft ab dem nächsten Start."):
        (
            "Asks GitHub at start, at most once a day, and fetches a new version by itself; it "
            "runs from the next start."),
    (
        "Fragt GitHub beim Start, höchstens einmal am Tag, und sagt eine neue Fassung einmal an; "
        "geholt wird sie erst auf Klick."):
        (
            "Asks GitHub at start, at most once a day, and announces a new version once; it is "
            "fetched only on a click."),
    "Fragt GitHub nie von selbst, nur mit «Jetzt prüfen».":
        "Never asks GitHub by itself, only with “Check now”.",
    "Gefragt {wann} – {fehler}": "Asked {wann} – {fehler}",
    "Gefragt {wann}: Fassung {nummer} ist da.": "Asked {wann}: version {nummer} is available.",
    "Gefragt {wann}: Fassung {nummer} ist die neueste.":
        "Asked {wann}: version {nummer} is the latest.",
    "Gefragt {wann}: noch keine Fassung freigegeben.": "Asked {wann}: no version released yet.",
    "GitHub antwortet nicht mit der Liste der Freigaben.":
        "GitHub does not answer with the list of releases.",
    "GitHub ist nicht erreichbar: {grund}.": "GitHub cannot be reached: {grund}.",
    (
        "GitHub nimmt von diesem Rechner gerade keine Fragen an – es sind höchstens 60 je Stunde. "
        "Später nochmals."):
        (
            "GitHub is not accepting questions from this computer right now – at most 60 per hour."
            " Try again later."),
    "Im Menü der Programme": "In the program menu",
    "Im Ordner Programme": "In the Applications folder",
    "Im Startmenü": "In the Start menu",
    "Im Zip der Fassung {nummer} liegt nicht Fassung {nummer} – nichts geändert.":
        "The zip of version {nummer} does not contain version {nummer} – nothing changed.",
    "Im Zip liegt etwas, das nicht ins Programm gehört: «{name}».":
        "The zip contains something that does not belong in the program: “{name}”.",
    "Im Zip liegt kein Programm.": "The zip contains no program.",
    "In Claude Desktop heisst schon ein Zugang «{name}»: {zeile}. «ja» lässt ihn hierher zeigen.":
        (
            "Claude Desktop already has a connection called “{name}”: {zeile}. “yes” makes it "
            "point here."),
    (
        "In {datei} steht nicht, was Claude Desktop dort erwartet – das Programm ändert die Datei "
        "nicht."):
        (
            "{datei} does not contain what Claude Desktop expects there – the program does not "
            "change the [Datei:sg]."),
    "In «{summen}» fehlt die Prüfsumme von «{name}».":
        "The checksum of “{name}” is missing in “{summen}”.",
    "Mit Claude Desktop": "With Claude Desktop",
    "Nicht {wo}.": "Not {wo}.",
    "Noch nicht nach neuen Fassungen gefragt.": "Not asked about new versions yet.",
    (
        "Sie kennt Datenfassung {eigene}: was eine neuere Fassung schon in Datenfassung {hoechste}"
        " gespeichert hat, öffnet sie nicht. Eine Datei, die beim Umschreiben daneben gesichert "
        "wurde, schon."):
        (
            "It knows data version {eigene}: what a newer version has already saved in data "
            "version {hoechste}, it does not open. A [Datei:sg] backed up alongside during "
            "conversion, it does."),
    "Von einer Fassung {nummer} weiss das Programm nichts – zuerst «Jetzt prüfen».":
        "The program knows nothing of a version {nummer} – first “Check now”.",
    "am {tag}.{monat}.{jahr} um {zeit}": "on {tag}.{monat}.{jahr} at {zeit}",
    "aus": "off",
    "das Zertifikat liess sich nicht prüfen ({grund})":
        "the certificate could not be verified ({grund})",
    "die Liste der Freigaben": "the list of releases",
    "die Verbindung brach ab": "the connection broke off",
    "die Verbindung wurde abgewiesen": "the connection was refused",
    "eine Umleitung weg von https, nach {newurl}": "a redirect away from https, to {newurl}",
    "heute um {zeit}": "today at {zeit}",
    "im Menü der Programme": "in the program menu",
    "im Ordner Programme": "in the Applications folder",
    "im Startmenü": "in the Start menu",
    "kein Netz – der Name des Servers lässt sich nicht auflösen":
        "no network – the server name cannot be resolved",
    "keine Antwort innert {s:.0f} s": "no answer within {s:.0f} s",
    "nur melden": "only notify",
    "sie braucht für die App «Python» ein anderes Pyodide, als im Paket liegt":
        "for the app “Python” it needs a different Pyodide from the one in the package",
    "sie rechnet mit Python {braucht}, im Paket ist Python {python}":
        "it computes with Python {braucht}, the package has Python {python}",
    "sie rechnet mit Python {braucht}, im Paket ist keines genannt":
        "it computes with Python {braucht}, the package names none",
    "{datei} lässt sich nicht anlegen: {grund}.": "{datei} cannot be created: {grund}.",
    "{datei} lässt sich nicht lesen: {grund}.": "{datei} cannot be read: {grund}.",
    "{datei} lässt sich nicht löschen: {grund}.": "{datei} cannot be deleted: {grund}.",
    "{datei} lässt sich nicht schreiben: {grund}.": "{datei} cannot be written: {grund}.",
    "{pfad} lässt sich nicht lesen: {grund}.": "{pfad} cannot be read: {grund}.",
    "{pfad} lässt sich nicht löschen: {grund}.": "{pfad} cannot be deleted: {grund}.",
    "{was} ist grösser als erwartet – mehr als {mb} MB.":
        "{was} is larger than expected – more than {mb} MB.",
    "{was} ist grösser als erwartet.": "{was} is larger than expected.",
    "{was} ist kein Text.": "{was} is not text.",
    "{was} kam nicht ganz an – die Verbindung brach ab.":
        "{was} did not arrive completely – the connection broke off.",
    "{was} kam nicht ganz an – die Verbindung brach ab: {grund}.":
        "{was} did not arrive completely – the connection broke off: {grund}.",
    "{was} kam nicht: GitHub antwortet mit Fehler {code}.":
        "{was} did not arrive: GitHub answers with error {code}.",
    "{wo} steht das Programm aus {ziel}; «ja» lässt den Eintrag hierher zeigen.":
        "{wo} there is the program from {ziel}; “yes” makes the [Eintrag:sg] point here.",
    "{wo} steht dieses Programm nicht – der Eintrag bleibt, wie er ist.":
        "This program is not {wo} – the [Eintrag:sg] stays as it is.",
    "{ziel} liegt im Weg und lässt sich nicht löschen.":
        "{ziel} is in the way and cannot be deleted.",
    "«{name}» steht {wo}.": "“{name}” is {wo}.",
}
