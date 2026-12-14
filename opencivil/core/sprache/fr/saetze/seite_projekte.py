# Die Sätze aus web/js/projekte*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Alles ersetzen": "Tout remplacer",
    "Aus «{datei}» dazugekommen: {namen}.": "Ajouté depuis « {datei} » : {namen}.",
    "Darin stehen {n} Projekte: {namen}.": "Il contient {n} [Projekt:pl] : {namen}.",
    "Darin steht ein Projekt: {namen}.": "Il contient [Projekt:un] : {namen}.",
    "Datei öffnen": "Ouvrir [Datei:un]",
    (
        "Die Datei stammt aus einer älteren Fassung; beim Öffnen angepasst – die Datei selbst "
        "bleibt, wie sie ist:"):
        (
            "[Datei:Le] provient d’une version antérieure ; adapté à l’ouverture – [Datei:le] "
            "lui-même reste tel quel :"),
    "Hinter den Projekten hier. Ein Name, den es schon gibt, bekommt eine Nummer.":
        "Après les [Projekt:pl] d’ici. Un nom qui existe déjà reçoit un numéro.",
    "Hinzufügen": "Ajouter",
    "Neues Projekt – mit {stoffe} und je App einer Sandbox":
        "Nouveau [Projekt:sg] – avec {stoffe} et un bac à sable par application",
    "Projekt entfernen": "Supprimer [Projekt:le]",
    "Statt {namen}.": "À la place de {namen}.",
    "Was seit dem letzten Speichern geändert ist, geht verloren.":
        "Ce qui a été modifié depuis le dernier enregistrement est perdu.",
    "Zurück kommt es nur aus einer gespeicherten Datei.":
        "Il ne peut revenir que d’un [Datei:sg] enregistré.",
    "«{datei}» geöffnet: {namen}.": "« {datei} » ouvert : {namen}.",
    "«{name}» angelegt – den Namen ändert das Feld oben.":
        "« {name} » créé – le champ ci-dessus change le nom.",
    "«{name}» entfernen": "Supprimer « {name} »",
    "«{name}» entfernt.": "« {name} » supprimé.",
    "«{name}» geht weg, mit allem, was darin steht. Die anderen Projekte bleiben.":
        "« {name} » disparaît, avec tout ce qu’il contient. Les autres [Projekt:pl] restent.",
    "«{name}» heisst schon ein anderes Projekt": "Un autre [Projekt:sg] s’appelle déjà « {name} »",
}
