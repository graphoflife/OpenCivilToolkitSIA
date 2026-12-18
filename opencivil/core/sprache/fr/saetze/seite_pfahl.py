# Die Sätze aus web/js/pfahl*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abscheren": "[Schub:Sg]",
    "Am Pfahlkopf, Druck positiv, Zug negativ":
        "En tête [Pfahl:du], compression positive, traction négative",
    "Bohrpfahl aus Stahlbeton oder Mikropfahl mit einem Tragglied aus Stahl":
        "[Bohrpfahl:Sg] en [Stahlbeton:sg] ou [Mikropfahl:sg] avec un élément porteur en acier",
    "Ein Stahlrohr oder ein Vollstab": "[Rohr:Un] en acier ou [Stab:un] pleine",
    "Gerechnet aus der Schicht oder eingegeben": "Calculé à partir de la couche ou saisi",
    "Grundlage": "Base",
    "Moment am Kopf, positiv, wenn es dreht wie H_Ed über dem Kopf":
        "[Moment:Sg] en tête, positif s’il tourne comme H_Ed au-dessus de la tête",
    "Ob und wie der Fuss trägt": "Si et comment le pied porte",
    "Ob η_a der Grenzwert der Grundlage ist oder eine Zahl von Hand":
        "Si η_a est la valeur limite de la base ou un nombre saisi à la main",
    "Ohne Schicht lässt sich R_a,k nicht rechnen.": "Sans couche, R_a,k ne peut pas être calculé.",
    "R_a,k kommt aus dem Versuch: die Schichten gehen nicht in den äusseren Widerstand ein.":
        "R_a,k provient de l’essai : les couches n’entrent pas dans [Widerstand:le] externe.",
    "Schicht entfernen": "Supprimer la couche",
    "Schicht {nr}": "Couche {nr}",
    "Tragglied": "Élément porteur",
    "Wie der Boden am Fuss bricht, wenn er drainiert trägt":
        "Comment [Boden:le] se rompt au pied lorsqu’il porte en condition drainée",
    "Wie der Pfahlkopf gehalten ist": "Comment la tête [Pfahl:du] est tenue",
    "Worauf R_a,k beruht – danach richtet sich, wie gross η_a höchstens ist":
        "Ce sur quoi R_a,k repose – la valeur maximale de η_a en dépend",
    "keine Schicht": "aucune couche",
    (
        "Der Boden der Schicht – seine Raumlasten, seine Festigkeit und sein Steifemodul gelten "
        "für sie"):
        (
            "[Boden:Le] de la couche – ses [Raumlast:pl], sa [Scherfestigkeit:sg] et son module de"
            " [Steifigkeit:sg] valent pour elle"),
}
