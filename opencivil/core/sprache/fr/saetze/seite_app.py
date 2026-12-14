# Die Sätze aus web/js/app*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abgelegter Stand nicht geöffnet:": "État conservé non ouvert :",
    "Als Datei herunterladen": "Télécharger comme [Datei:sg]",
    "Aus einer älteren Fassung, beim Öffnen angepasst:":
        "D’une version antérieure, adapté à l’ouverture :",
    (
        "Der Browser hat keinen Platz, ihn abzulegen – bis er heruntergeladen oder verworfen ist, "
        "legt die Seite nichts im Browser ab."):
        (
            "Le navigateur n’a pas de place pour le conserver – tant qu’il n’est ni téléchargé ni "
            "rejeté, la page ne conserve rien dans le navigateur."),
    "Der Stand davor ist aufbewahrt ({wann}), bis du speicherst oder ihn verwirfst.":
        "L’état précédent est conservé ({wann}) jusqu’à ce que vous enregistriez ou le rejetiez.",
    "Eine Eingabe fehlt": "Il manque [Eingabe:un]",
    "Einstellungen – hell oder dunkel, im Menü und in Claude, neue Fassungen, alles zurücksetzen":
        (
            "Paramètres – clair ou sombre, dans le menu et dans Claude, nouvelles versions, tout "
            "réinitialiser"),
    "Er ist aufbewahrt ({wann}); gezeigt wird das Beispiel.":
        "Il est conservé ({wann}) ; [Beispiel:le] est affiché.",
    "Fehler": "Erreur",
    "Kern nicht bereit": "Moteur pas prêt",
    (
        "Speichern – alle Projekte als .json-Datei herunterladen (der Arbeitsstand liegt ohnehin "
        "in {ordner})"):
        (
            "Enregistrer – télécharger tous les [Projekt:pl] dans un [Datei:sg] .json (l’état de "
            "travail se trouve de toute façon dans {ordner})"),
    "Verwerfen": "Rejeter",
    "alle Nachweise erfüllt": "toutes les [Nachweis:pl] satisfaites",
    "ein Bauteil": "[Bauteil:un]",
    "ein Bauteil ist falsch": "[Bauteil:un] est faux",
    "ein Material": "[Material:un]",
    "ein Material ist falsch": "[Material:un] est faux",
    "ein Nachweis nicht erfüllt": "[Nachweis:un] non satisfaite",
    "ein Nachweis nicht geführt": "[Nachweis:un] non effectuée",
    "einem Bauteil": "[Bauteil:un]",
    "einem Bauteil fehlt noch etwas": "il manque encore quelque chose à [Bauteil:un]",
    "einem Material": "[Material:un]",
    "einem Material fehlt noch etwas": "il manque encore quelque chose à [Material:un]",
    "geändert …": "modifié …",
    "rechnet …": "[Berechnung:sg] en cours …",
    "seit der letzten Datei geändert": "modifié depuis le dernier [Datei:sg]",
    "{name} gespeichert.": "{name} enregistré.",
    "{n} Bauteile": "{n} [Bauteil:pl]",
    "{n} Bauteile sind falsch": "{n} [Bauteil:pl] sont faux",
    "{n} Bauteilen": "{n} [Bauteil:pl]",
    "{n} Bauteilen fehlt noch etwas": "il manque encore quelque chose à {n} [Bauteil:pl]",
    "{n} Eingaben fehlen": "{n} [Eingabe:pl] manquent",
    "{n} Materialien": "{n} [Material:pl]",
    "{n} Materialien fehlt noch etwas": "il manque encore quelque chose à {n} [Material:pl]",
    "{n} Materialien sind falsch": "{n} [Material:pl] sont faux",
    "{n} Nachweise nicht erfüllt": "{n} [Nachweis:pl] non satisfaites",
    "{n} Nachweise nicht geführt": "{n} [Nachweis:pl] non effectuées",
    "{n} Werte bestimmt": "{n} valeurs déterminées",
    "{teile} und {stoffe} fehlt noch etwas":
        "il manque encore quelque chose à {teile} et à {stoffe}",
    "{teile} und {stoffe} sind falsch": "{teile} et {stoffe} sont faux",
}
