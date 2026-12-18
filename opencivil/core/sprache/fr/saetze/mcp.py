# Die Sätze aus opencivil/mcp/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "# Projekt «{name}» – {stand}": "# [Projekt:Sg] « {name} » – {stand}",
    "## Es fehlen Eingaben": "## [Eingabe:Pl] manquantes",
    "({titel}): {sorten}": "({titel}) : {sorten}",
    "- {app} ({liste}): {eintraege}": "- {app} ({liste}) : {eintraege}",
    "- {app}: Liste «{liste}», Felder «{felder}»":
        "- {app} : liste « {liste} », champs « {felder} »",
    "1 Nachweis, erfüllt": "1 [Nachweis:sg], satisfaite",
    "Angelegt": "Créé",
    "Angelegt und gewählt.": "Créé et sélectionné.",
    "Das Projekt rechnet weiterhin nicht: {fehler}":
        "[Projekt:Le] ne calcule toujours pas : {fehler}",
    "Datei {pfad}": "[Datei:Sg] {pfad}",
    "Den ganzen Eintrag löscht eintrag_loeschen.":
        "Pour supprimer [Eintrag:le] entière, utiliser eintrag_loeschen.",
    (
        "Die Apps – je mit ihrer Liste, so heisst «app» in den anderen Werkzeugen, und dem Namen "
        "ihrer Felder (felder):"):
        (
            "Les apps – chacune avec sa liste, c’est ce que « app » désigne dans les autres "
            "outils, et le nom de ses champs (felder) :"),
    "Die Argumente von {werkzeug} sind ein JSON-Objekt, nicht {argumente}.":
        "Les arguments de {werkzeug} sont un objet JSON, pas {argumente}.",
    (
        "Die Datei stammt aus einer älteren Fassung. Beim Öffnen angepasst – gespeichert wird in "
        "der heutigen Form, die alte Datei bleibt dann als Sicherung:"):
        (
            "[Datei:Le] provient d’une version antérieure. Adapté à l’ouverture – l’enregistrement"
            " se fait sous la forme actuelle, [Datei:le] ancien reste alors comme sauvegarde :"),
    "Die Datei {ziel} gibt es nicht.": "[Datei:Le] {ziel} n’existe pas.",
    "Die Datei {ziel} lässt sich nicht lesen: {fehler}.":
        "[Datei:Le] {ziel} ne peut pas être lu : {fehler}.",
    (
        "Die offene Mappe hat Änderungen, die noch nicht gespeichert sind – zuerst "
        "datei_speichern, oder mit verwerfen: true ohne sie weiter."):
        (
            "Le classeur ouvert contient des modifications non enregistrées – d’abord "
            "datei_speichern, ou continuer sans elles avec verwerfen : true."),
    "Ein Material legt material_anlegen an – mit Art und Sorte.":
        "Un [Material:sg] se crée avec material_anlegen – avec type et [Sorte:sg].",
    "Ein Pfad beginnt mit «/»: '/{pfad}' statt '{pfad}'.":
        "Un chemin commence par « / » : « /{pfad} » au lieu de « {pfad} ».",
    "Ein Projekt «{name}» gibt es in der Mappe nicht.":
        "Il n’y a pas de [Projekt:sg] « {name} » dans le classeur.",
    "Ein Werkzeug «{name}» gibt es nicht. Möglich sind: {namen}.":
        "L’outil « {name} » n’existe pas. Possibles : {namen}.",
    "Ein leerer Stapel ist keine Anfrage.": "Un lot vide n’est pas une requête.",
    "Eine App «{app}» gibt es nicht. Möglich sind: {moeglich}.":
        "L’app « {app} » n’existe pas. Possibles : {moeglich}.",
    (
        "Eine Art «{art}» gibt es nicht – gemeint ist eine App (arten) oder eine Klasse, wie "
        "felder sie unter «klasse» nennt."):
        (
            "Le type « {art} » n’existe pas – il faut une app (arten) ou un nom tel que felder "
            "l’indique sous « klasse »."),
    "Eine Methode «{methode}» kennt dieser Server nicht.":
        "Ce serveur ne connaît pas « {methode} ».",
    "Eine Nachricht ist ein Objekt mit «jsonrpc»: «2.0».":
        "Un message est un objet avec « jsonrpc » : « 2.0 ».",
    "Einen Eintrag «{eintrag}» gibt es im Projekt «{projekt}» nicht.":
        "Il n’y a pas d’[Eintrag:sg] « {eintrag} » dans [Projekt:le] « {projekt} ».",
    "Einen Eintrag «{eintrag}» gibt es in {app} nicht.":
        "Il n’y a pas d’[Eintrag:sg] « {eintrag} » dans {app}.",
    "Ersetzt": "Remplacé",
    "Gelöscht: {ort} ({kennung}).": "Supprimé : {ort} ({kennung}).",
    "Gemeint ist vielleicht «{gemeint}»?": "Vouliez-vous dire « {gemeint} » ?",
    "Geschrieben: {ziel} ({n} Zeichen).": "Écrit : {ziel} ({n} caractères).",
    "Gespeichert: {ziel}.": "Enregistré : {ziel}.",
    (
        "Gespeichert: {ziel}. Die Datei, die dort stand, stammt aus einer älteren Fassung; sie "
        "bleibt als Sicherung: {sicherung}."):
        (
            "Enregistré : {ziel}. [Datei:Le] qui s’y trouvait provient d’une version antérieure ; "
            "il reste comme sauvegarde : {sicherung}."),
    "Geändert": "Modifié",
    "Geöffnet. {ueberblick}": "Ouvert. {ueberblick}",
    "In {ziel} steht kein JSON: {fehler}.": "{ziel} ne contient pas de JSON : {fehler}.",
    "Kein JSON: {fehler}.": "Pas du JSON : {fehler}.",
    "Kopiert": "Copié",
    "Mappe: {datei}. {n} {n:Projekt|Projekte}: {projekte}.":
        "Classeur : {datei}. {n} {n:[Projekt:sg]|[Projekt:pl]} : {projekte}.",
    "Materialien legt material_anlegen an, je Art mit einer ihrer Sorten:":
        (
            "Les [Material:pl] se créent avec material_anlegen, chaque type avec une de ses "
            "[Sorte:pl] :"),
    "Möglich sind: keine.": "Possibles : aucun.",
    "Möglich sind: {namen}.": "Possibles : {namen}.",
    "Neu angelegt. {ueberblick}": "Nouvellement créé. {ueberblick}",
    "Noch ist keine Projektdatei offen – zuerst datei_oeffnen oder datei_neu.":
        (
            "Aucun [Datei:sg] de [Projekt:sg] n’est encore ouvert – d’abord datei_oeffnen ou "
            "datei_neu."),
    "Ohne die Sandboxen gerechnet, wie der Bericht.":
        "Calculé sans les bacs à sable, comme [Bericht:le].",
    "Pfad '{pfad}'": "Chemin « {pfad} »",
    "Pfad '{pfad}': die Liste hat {n} Einträge, 0 bis {letzte}.":
        "Chemin « {pfad} » : la liste a {n} [Eintrag:pl], de 0 à {letzte}.",
    "Pfad '{pfad}': die Liste ist leer.": "Chemin « {pfad} » : la liste est vide.",
    "Pfad '{pfad}': in einer Liste zählt eine Nummer ab 0, nicht «-» – «-» hängt nur an.":
        (
            "Chemin « {pfad} » : dans une liste, un numéro compte à partir de 0, pas « - » – « - »"
            " ne fait qu’ajouter à la fin."),
    "Pfad '{pfad}': in einer Liste zählt eine Nummer ab 0, nicht «{teil}».":
        "Chemin « {pfad} » : dans une liste, un numéro compte à partir de 0, pas « {teil} ».",
    "Pfad '{pfad}': je Änderung entweder «wert» oder «entfernen: true».":
        "Chemin « {pfad} » : chaque modification a soit « wert », soit « entfernen : true ».",
    "Pfad '{pfad}': vor «{teil}» steht ein einzelner Wert ({wert}), kein Objekt und keine Liste.":
        (
            "Chemin « {pfad} » : avant « {teil} » se trouve une valeur simple ({wert}), ni objet "
            "ni liste."),
    "Projekt «{name}»:": "[Projekt:Sg] « {name} » :",
    "Text": "du texte",
    "Unerwarteter Fehler in {werkzeug}: {art}: {text}":
        "Erreur inattendue dans {werkzeug} : {art} : {text}",
    "Wohin? Die Mappe ist neu und hat noch keine Datei – pfad angeben.":
        "Où ? Le classeur est nouveau et n’a pas encore de [Datei:sg] – indiquer pfad.",
    "Zurückgesetzt": "Réinitialisé",
    "eine Liste": "une liste",
    "noch keine": "aucune pour l’instant",
    "noch ohne Datei": "pas encore de [Datei:sg]",
    "rechnet nicht": "ne calcule pas",
    "{datei}, ungespeichert": "{datei}, non enregistré",
    "{name} ({kennung}, {art})": "{name} ({kennung}, {art})",
    "{name} ({kennung}, {art}, eigenes)": "{name} ({kennung}, {art}, personnalisé)",
    "{n} Nachweise, alle erfüllt": "{n} [Nachweis:pl], toutes satisfaites",
    "{n} nicht geführt": "{n} non effectuée(s)",
    "{n} von {gesamt} {gesamt:Nachweis|Nachweisen} nicht erfüllt":
        "{n} [Nachweis:pl] sur {gesamt} non satisfaite(s)",
    "{n} von {gesamt} {gesamt:Nachweis|Nachweisen} nicht geführt":
        "{n} [Nachweis:pl] sur {gesamt} non effectuée(s)",
    "{ort} rechnet nicht für sich: ein Material rechnet in den Bauteilen, die es nehmen.":
        (
            "{ort} ne calcule pas seul : un [Material:sg] se calcule dans les [Bauteil:pl] qui "
            "l’utilisent."),
    "{ort} rechnet nicht für sich: ein Skript läuft in der Konsole der Seite, nicht hier.":
        "{ort} ne calcule pas seul : un script s’exécute dans la console de la page, pas ici.",
    "{was}: {ort} ({kennung}).": "{was} : {ort} ({kennung}).",
    "{wo} Nr. {i}": "{wo} n° {i}",
    "{wo} ist eines von {werte}, nicht «{wert}».": "{wo} est l’un de {werte}, pas « {wert} ».",
    "{wo} ist {wort}, nicht {wert}.": "{wo} est {wort}, pas {wert}.",
    "{wo}: die Kennung bleibt '{kennung}' – auf sie zeigen andere Einträge.":
        "{wo} : l’identifiant reste « {kennung} » – d’autres [Eintrag:pl] y renvoient.",
    "{wo}: ein Argument «{name}» gibt es nicht.": "{wo} : l’argument « {name} » n’existe pas.",
    "{wo}: ein Eintrag ist ein JSON-Objekt, nicht {roh}.":
        "{wo} : une [Eintrag:sg] est un objet JSON, pas {roh}.",
    "{wo}: es fehlt «{name}» – {beschreibung}": "{wo} : « {name} » manque – {beschreibung}",
    "{ziel} gibt es schon. Überschreiben nur mit ueberschreiben: true.":
        "{ziel} existe déjà. Écraser seulement avec ueberschreiben : true.",
    "«params» ist ein Objekt.": "« params » est un objet.",
    (
        "«{eintrag}» heissen mehrere: {gefunden} – mit app oder der Kennung sagen, welcher gemeint"
        " ist."):
        (
            "Plusieurs s’appellent « {eintrag} » : {gefunden} – préciser lequel avec app ou "
            "l’identifiant."),
    "«{name}» (gewählt)": "« {name} » (sélectionné)",
    "{name} ({kennung}, {herkunft}, nur lesen)":
        "{name} ({kennung}, {herkunft}, lecture seule)",
}
