# Die Sätze aus web/js/lastfaelle*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "+ Kombination": "+ Combinaison",
    "+ Lastfall": "+ [Lastfall:Sg]",
    "Beiwert für «{name}» – 0: zählt nicht": "Coefficient pour « {name} » – 0 : non pris en compte",
    "Der gewählte Fall ist gelöscht.": "Le cas choisi a été supprimé.",
    "Dessen Lasten zeigt und bearbeitet die Zeichnung":
        "[Zeichnung:Le] montre et modifie ses [Last:pl]",
    "Diagramm löschen": "Supprimer [Diagramm:le]",
    "Eine Punktlast an diesem Knoten im Lastfall «{name}»":
        "[Einzellast:Un] à ce [Knoten:sg] dans [Lastfall:le] « {name} »",
    "Für Lasten zuerst unter «Lastfälle» einen Lastfall anlegen.":
        "Pour [Last:des], créer d’abord [Lastfall:un] sous « [Lastfall:Pl] ».",
    "Für eine Last zuerst oben in der Leiste einen Lastfall wählen.":
        "Pour [Last:un], choisir d’abord [Lastfall:un] dans le bandeau en haut.",
    "Kein Fall gewählt.": "Aucun cas choisi.",
    "Kein Lastfall gewählt – oben in der Leiste einen wählen.":
        "[Lastfall:Aucun] choisi – en choisir un dans le bandeau en haut.",
    "Kombination löschen": "Supprimer la combinaison",
    "Lastfall löschen": "Supprimer [Lastfall:le]",
    "Lastfall «{name}»": "[Lastfall:Sg] « {name} »",
    "Lastkombinationen": "[Lastkombination:Pl]",
    "Lastkombi­nationen": "[Lastkombination:Pl]",
    "Name des Lastfalls – so steht er im Bericht":
        "Nom [Lastfall:du] – tel qu’il figure dans [Bericht:le]",
    "Nicht angelegt: {meldung}": "Non créé : {meldung}",
    "Nicht gelöscht: {meldung}": "Non supprimé : {meldung}",
    "Noch keine Kombination.": "Pas encore de combinaison.",
    "Was das Diagramm zeigt": "Ce que montre [Diagramm:le]",
    "Welcher Lastfall oder welche Kombination": "Quel [Lastfall:sg] ou quelle combinaison",
    "Wofür die Kombination gilt": "Ce à quoi s’applique la combinaison",
    "Zuerst einen Lastfall anlegen.": "Créer d’abord [Lastfall:un].",
    "von selbst, {formel}": "automatique, {formel}",
    "von selbst, {formel} · dazu {n} {n:Last|Lasten}":
        "automatique, {formel} · plus {n} {n:charge|charges}",
    "{name} (Kombination)": "{name} (combinaison)",
    "{n} {n:Lastfall|Lastfälle}": "{n} {n:cas de charge|cas de charge}",
    "– Fall wählen –": "– choisir un cas –",
    "– gelöscht, einen Fall wählen –": "– supprimé, choisir un cas –",
    "– kein Lastfall –": "– [Lastfall:aucun] –",
}
