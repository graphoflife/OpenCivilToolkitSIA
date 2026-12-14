# Die Sätze aus web/js/material*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abgeleitete Kennwerte": "[Kennwert:Pl] dérivées",
    "Den Namen «{name}» trägt schon ein anderes Material":
        "Un autre [Material:sg] porte déjà le nom « {name} »",
    "Die Kennwerte sind änderbar und entsprechen nicht zwingend der Norm.":
        "[Kennwert:Les] sont modifiables et ne sont pas forcément conformes à la [Norm:sg].",
    "Eigenes Material": "[Material:Sg] propre",
    "Eine Normsorte trägt zwingend ihre Sortenbezeichnung":
        "[Sorte:Un] normalisée porte obligatoirement sa désignation de [Sorte:sg]",
    "Eine feste Sorte trägt zwingend ihre Sortenbezeichnung":
        "[Sorte:Un] fixe porte obligatoirement sa désignation de [Sorte:sg]",
    "Erzeugnisse": "Produits",
    "Feste Sorte": "[Sorte:Sg] fixe",
    "Feste Sorte anlegen": "Créer [Sorte:un] fixe",
    "Feste Sorte oder eigenes Material": "[Sorte:Sg] fixe ou [Material:sg] propre",
    "Feste Sorte {sorte}": "[Sorte:Sg] fixe {sorte}",
    "Feste Sorte {sorte} angelegt.": "[Sorte:Sg] fixe {sorte} créée.",
    "Feste Sorte – nicht änderbar": "[Sorte:Sg] fixe – non modifiable",
    "Gerechnet oder von Hand überschrieben – Klicken schaltet um":
        "Calculé ou remplacé à la main – cliquer pour basculer",
    "Grundwerte": "Valeurs de base",
    "Jede Normsorte steht schon im Projekt – es braucht sie nur einmal.":
        "Chaque [Sorte:sg] normalisée figure déjà dans [Projekt:le] – une seule fois suffit.",
    "Jede feste Sorte steht schon im Projekt – es braucht sie nur einmal.":
        "Chaque [Sorte:sg] fixe figure déjà dans [Projekt:le] – une seule fois suffit.",
    "Noch kein gerechneter Wert – überschreiben lässt er sich, sobald er gerechnet ist":
        "Pas encore de valeur calculée – elle peut être remplacée dès qu’elle est calculée",
    "Normsorte anlegen": "Créer [Sorte:un] normalisée",
    "Normsorte nach SIA": "[Sorte:Sg] normalisée SIA",
    "Normsorte nach SIA oder eigenes Material": "[Sorte:Sg] normalisée SIA ou [Material:sg] propre",
    "Normsorte nach SIA – nicht änderbar": "[Sorte:Sg] normalisée SIA – non modifiable",
    "Normsorte {sorte}": "[Sorte:Sg] normalisée {sorte}",
    "Normsorte {sorte} angelegt.": "[Sorte:Sg] normalisée {sorte} créée.",
    "Sorte, nach Vorgabe": "[Sorte:Sg], par défaut",
    "Sortentabelle, Norm": "Tableau des [Sorte:pl], [Norm:sg]",
    "Sortenwert zurücksetzen": "Rétablir la valeur de la [Sorte:sg]",
    "Wird gerechnet – zum Überschreiben daneben «von Hand» wählen":
        "Est calculé – pour le remplacer, choisir « à la main » à côté",
    "eigenes Material": "[Material:sg] propre",
    "fest|sorte": "fixe",
    "gerechnet": "calculé",
    "gesperrt": "verrouillé",
    "{grundlage}; nicht änderbar. Abweichen: links «+» → eigenes Material.":
        (
            "{grundlage} ; non modifiable. Pour s’en écarter : « + » à gauche → [Material:sg] "
            "propre."),
    "{n} überschrieben — zurücksetzen": "{n} {n:remplacée|remplacées} — réinitialiser",
}
