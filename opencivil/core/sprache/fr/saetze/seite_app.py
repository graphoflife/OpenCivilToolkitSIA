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
    "geändert …": "modifié …",
    "rechnet …": "[Berechnung:sg] en cours …",
    "seit der letzten Datei geändert": "modifié depuis le dernier [Datei:sg]",
    "{name} gespeichert.": "{name} enregistré.",
}
