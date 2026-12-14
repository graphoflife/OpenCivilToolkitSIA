# Die Sätze aus opencivil/programm/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "An GitHub geht nur die Frage nach den Fassungen, keine Projektdaten; GitHub sieht dabei "
        "die IP-Adresse dieses Rechners."):
        (
            "Seule la question des versions part chez GitHub, aucune donnée de [Projekt:sg] ; "
            "GitHub voit l’adresse IP de cet ordinateur."),
    "Ausgetragen.": "Retiré.",
    "Ausgetragen: {datei} ist gelöscht.": "Retiré : {datei} est supprimé.",
    "Bei GitHub fehlt {was}.": "{was} manque sur GitHub.",
    "Beim nächsten Start läuft Fassung {nummer}.":
        "La version {nummer} tournera au prochain démarrage.",
    "Claude Desktop ganz beenden und neu starten, damit es gilt.":
        "Quitter complètement Claude Desktop et le relancer pour que cela s’applique.",
    "Claude Desktop ist auf diesem Rechner nicht eingerichtet.":
        "Claude Desktop n’est pas installé sur cet ordinateur.",
    "Claude Desktop kennt das Programm nicht.": "Claude Desktop ne connaît pas le programme.",
    "Claude Desktop kennt dieses Programm nicht – die Einstellungen bleiben, wie sie sind.":
        "Claude Desktop ne connaît pas ce programme – les réglages restent tels quels.",
    "Claude Desktop mit dem Programm rechnen lassen, über MCP":
        "Laisser Claude Desktop calculer avec le programme, via MCP",
    "Claude Desktop rechnet mit dem Programm, auch wenn kein Fenster offen ist.":
        "Claude Desktop calcule avec le programme, même quand aucune fenêtre n’est ouverte.",
    (
        "Das Programm der Fassung {nummer} kam anders an, als seine Prüfsumme sagt – nichts "
        "geändert. Später nochmals."):
        (
            "Le programme de la version {nummer} est arrivé autrement que ne l’indique sa somme de"
            " contrôle – rien n’a changé. Réessayer plus tard."),
    (
        "Das Programm läuft aus dem Quellcode und holt keine Fassungen: im Ordner des Codes mit "
        "«git pull» aktualisieren."):
        (
            "Le programme tourne depuis le code source et ne télécharge pas de versions : mettre à"
            " jour avec « git pull » dans le dossier du code."),
    (
        "Das Programm läuft aus dem Quellcode. Ins Menü und in Claude Desktop trägt sich das Paket"
        " des Programms ein; Claude Code findet es im Repo über .mcp.json."):
        (
            "Le programme tourne depuis le code source. C’est le paquet du programme qui s’inscrit"
            " dans le menu et dans Claude Desktop ; Claude Code le trouve dans le dépôt via "
            ".mcp.json."),
    "Das Programm wäre ausgepackt grösser als erwartet.":
        "Décompressé, le programme serait plus grand que prévu.",
    "Das Programm {wo} eintragen": "Inscrire le programme {wo}",
    "Das Zip des Programms ist beschädigt, bei «{name}».":
        "Le zip du programme est endommagé, à « {name} ».",
    "Das Zip des Programms ist beschädigt.": "Le zip du programme est endommagé.",
    "Der Eintrag {wo} zeigt jetzt hierher; das Programm lag vorher in {ziel}.":
        "L’inscription {wo} pointe maintenant ici ; le programme se trouvait avant dans {ziel}.",
    "Der Eintrag {wo} zeigt noch auf {ziel}: {fehler}":
        "L’inscription {wo} pointe encore vers {ziel} : {fehler}",
    "Der Zugang für Claude Desktop zeigt jetzt hierher; das Programm lag vorher in {ziel}.":
        (
            "L’accès pour Claude Desktop pointe maintenant ici ; le programme se trouvait avant "
            "dans {ziel}."),
    "Der Zugang für Claude Desktop zeigt noch auf {ziel}: {fehler}":
        "L’accès pour Claude Desktop pointe encore vers {ziel} : {fehler}",
    "Die Anfrage «{name}» nimmt ein Objekt.": "La requête « {name} » prend un objet.",
    "Die Einstellungen von vorher liegen in «{datei}».":
        "Les réglages précédents se trouvent dans « {datei} ».",
    "Eben holt schon jemand eine Fassung – gleich nochmals.":
        "Une version est déjà en cours de téléchargement – réessayer dans un instant.",
    "Eingetragen in {datei}.": "Inscrit dans {datei}.",
    "Eingetragen.": "Inscrit.",
    "Es läuft Fassung {laeuft}.": "La version {laeuft} tourne.",
    "Es läuft Fassung {laeuft}; beim nächsten Start Fassung {startet}.":
        "La version {laeuft} tourne ; au prochain démarrage, la version {startet}.",
    "Fassung {name}": "Version {name}",
    "Fassung {nummer} braucht ein neues Paket: {grund}.":
        "La version {nummer} a besoin d’un nouveau paquet : {grund}.",
    (
        "Fassung {nummer} ist da, braucht aber ein neues Paket: {grund}. Das ganze Paket neu "
        "laden, von der Seite der Freigaben."):
        (
            "La version {nummer} est disponible, mais a besoin d’un nouveau paquet : {grund}. "
            "Télécharger à nouveau le paquet entier depuis la page des publications."),
    (
        "Fassung {nummer} ist geholt. Sie läuft, sobald das Programm neu startet: alle seine "
        "Fenster schliessen und es wieder öffnen."):
        (
            "La version {nummer} est téléchargée. Elle tourne dès que le programme redémarre : "
            "fermer toutes ses fenêtres et le rouvrir."),
    "Fassung {nummer} liegt nicht im Paket.": "La version {nummer} n’est pas dans le paquet.",
    "Fassung {nummer} lässt sich nicht ins Paket legen: {grund}.":
        "La version {nummer} ne peut pas être placée dans le paquet : {grund}.",
    "Fassung {nummer} wird eben geholt …": "La version {nummer} est en cours de téléchargement …",
    (
        "Fragt GitHub beim Start, höchstens einmal am Tag, und holt eine neue Fassung von selbst; "
        "sie läuft ab dem nächsten Start."):
        (
            "Interroge GitHub au démarrage, au plus une fois par jour, et télécharge une nouvelle "
            "version de lui-même ; elle tourne dès le prochain démarrage."),
    (
        "Fragt GitHub beim Start, höchstens einmal am Tag, und sagt eine neue Fassung einmal an; "
        "geholt wird sie erst auf Klick."):
        (
            "Interroge GitHub au démarrage, au plus une fois par jour, et annonce une nouvelle "
            "version une fois ; elle n’est téléchargée que sur un clic."),
    "Fragt GitHub nie von selbst, nur mit «Jetzt prüfen».":
        "N’interroge jamais GitHub de lui-même, seulement avec « Vérifier maintenant ».",
    "Gefragt {wann} – {fehler}": "Demandé {wann} – {fehler}",
    "Gefragt {wann}: Fassung {nummer} ist da.":
        "Demandé {wann} : la version {nummer} est disponible.",
    "Gefragt {wann}: Fassung {nummer} ist die neueste.":
        "Demandé {wann} : la version {nummer} est la plus récente.",
    "Gefragt {wann}: noch keine Fassung freigegeben.":
        "Demandé {wann} : aucune version publiée pour l’instant.",
    "GitHub antwortet nicht mit der Liste der Freigaben.":
        "GitHub ne répond pas avec la liste des publications.",
    "GitHub ist nicht erreichbar: {grund}.": "GitHub n’est pas joignable : {grund}.",
    (
        "GitHub nimmt von diesem Rechner gerade keine Fragen an – es sind höchstens 60 je Stunde. "
        "Später nochmals."):
        (
            "GitHub n’accepte pas de questions de cet ordinateur actuellement – au plus 60 par "
            "heure. Réessayer plus tard."),
    "Im Menü der Programme": "Dans le menu des programmes",
    "Im Ordner Programme": "Dans le dossier Applications",
    "Im Startmenü": "Dans le menu Démarrer",
    "Im Zip der Fassung {nummer} liegt nicht Fassung {nummer} – nichts geändert.":
        "Le zip de la version {nummer} ne contient pas la version {nummer} – rien n’a changé.",
    "Im Zip liegt etwas, das nicht ins Programm gehört: «{name}».":
        "Le zip contient quelque chose qui n’appartient pas au programme : « {name} ».",
    "Im Zip liegt kein Programm.": "Le zip ne contient pas de programme.",
    "In Claude Desktop heisst schon ein Zugang «{name}»: {zeile}. «ja» lässt ihn hierher zeigen.":
        "Claude Desktop a déjà un accès nommé « {name} » : {zeile}. « oui » le fait pointer ici.",
    (
        "In {datei} steht nicht, was Claude Desktop dort erwartet – das Programm ändert die Datei "
        "nicht."):
        (
            "{datei} ne contient pas ce que Claude Desktop y attend – le programme ne modifie pas "
            "[Datei:le]."),
    "In «{summen}» fehlt die Prüfsumme von «{name}».":
        "La somme de contrôle de « {name} » manque dans « {summen} ».",
    "Mit Claude Desktop": "Avec Claude Desktop",
    "Nicht {wo}.": "Pas {wo}.",
    "Noch nicht nach neuen Fassungen gefragt.":
        "Pas encore demandé s’il y a de nouvelles versions.",
    (
        "Sie kennt Datenfassung {eigene}: was eine neuere Fassung schon in Datenfassung {hoechste}"
        " gespeichert hat, öffnet sie nicht. Eine Datei, die beim Umschreiben daneben gesichert "
        "wurde, schon."):
        (
            "Elle connaît la version des données {eigene} : ce qu’une version plus récente a déjà "
            "enregistré en version des données {hoechste}, elle ne l’ouvre pas. Un [Datei:sg] "
            "sauvegardé à côté lors de la conversion, si."),
    "Von einer Fassung {nummer} weiss das Programm nichts – zuerst «Jetzt prüfen».":
        "Le programme ne connaît pas de version {nummer} – d’abord « Vérifier maintenant ».",
    "am {tag}.{monat}.{jahr} um {zeit}": "le {tag}.{monat}.{jahr} à {zeit}",
    "aus": "désactivé",
    "das Zertifikat liess sich nicht prüfen ({grund})":
        "le certificat n’a pas pu être vérifié ({grund})",
    "die Liste der Freigaben": "la liste des publications",
    "die Verbindung brach ab": "le transfert a été interrompu",
    "die Verbindung wurde abgewiesen": "le serveur a refusé la demande",
    "eine Umleitung weg von https, nach {newurl}": "une redirection hors de https, vers {newurl}",
    "heute um {zeit}": "aujourd’hui à {zeit}",
    "im Menü der Programme": "dans le menu des programmes",
    "im Ordner Programme": "dans le dossier Applications",
    "im Startmenü": "dans le menu Démarrer",
    "kein Netz – der Name des Servers lässt sich nicht auflösen":
        "pas de réseau – le nom du serveur ne peut pas être résolu",
    "keine Antwort innert {s:.0f} s": "pas de réponse en {s:.0f} s",
    "nur melden": "seulement signaler",
    "sie braucht für die App «Python» ein anderes Pyodide, als im Paket liegt":
        "pour l’app « Python », elle a besoin d’un autre Pyodide que celui du paquet",
    "sie rechnet mit Python {braucht}, im Paket ist Python {python}":
        "elle calcule avec Python {braucht}, le paquet contient Python {python}",
    "sie rechnet mit Python {braucht}, im Paket ist keines genannt":
        "elle calcule avec Python {braucht}, le paquet n’en indique aucun",
    "{datei} lässt sich nicht anlegen: {grund}.": "{datei} ne peut pas être créé : {grund}.",
    "{datei} lässt sich nicht lesen: {grund}.": "{datei} ne peut pas être lu : {grund}.",
    "{datei} lässt sich nicht löschen: {grund}.": "{datei} ne peut pas être supprimé : {grund}.",
    "{datei} lässt sich nicht schreiben: {grund}.": "{datei} ne peut pas être écrit : {grund}.",
    "{pfad} lässt sich nicht lesen: {grund}.": "{pfad} ne peut pas être lu : {grund}.",
    "{pfad} lässt sich nicht löschen: {grund}.": "{pfad} ne peut pas être supprimé : {grund}.",
    "{was} ist grösser als erwartet – mehr als {mb} MB.":
        "{was} est plus grand que prévu – plus de {mb} Mo.",
    "{was} ist grösser als erwartet.": "{was} est plus grand que prévu.",
    "{was} ist kein Text.": "{was} n’est pas du texte.",
    "{was} kam nicht ganz an – die Verbindung brach ab.":
        "{was} n’est pas arrivé en entier – le transfert a été interrompu.",
    "{was} kam nicht ganz an – die Verbindung brach ab: {grund}.":
        "{was} n’est pas arrivé en entier – le transfert a été interrompu : {grund}.",
    "{was} kam nicht: GitHub antwortet mit Fehler {code}.":
        "{was} n’est pas arrivé : GitHub répond avec l’erreur {code}.",
    "{wo} steht das Programm aus {ziel}; «ja» lässt den Eintrag hierher zeigen.":
        "{wo} se trouve le programme de {ziel} ; « oui » fait pointer l’inscription ici.",
    "{wo} steht dieses Programm nicht – der Eintrag bleibt, wie er ist.":
        "Ce programme ne se trouve pas {wo} – l’inscription reste telle quelle.",
    "{ziel} liegt im Weg und lässt sich nicht löschen.":
        "{ziel} gêne et ne peut pas être supprimé.",
    "«{name}» steht {wo}.": "« {name} » se trouve {wo}.",
}
