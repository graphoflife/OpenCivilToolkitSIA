# Die Sätze aus web/js/pfahl*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abscheren": "[Schub:Sg]",
    "Am Pfahlkopf, Druck positiv, Zug negativ":
        "In testa [Pfahl:al], compressione positiva, trazione negativa",
    "Bohrpfahl aus Stahlbeton oder Mikropfahl mit einem Tragglied aus Stahl":
        "[Bohrpfahl:Sg] in [Stahlbeton:sg] o [Mikropfahl:sg] con un elemento portante in acciaio",
    "Ein Stahlrohr oder ein Vollstab": "[Rohr:Un] in acciaio o una barra piena",
    "Gerechnet aus der Schicht oder eingegeben": "Calcolato dallo strato o immesso",
    "Grundlage": "Base",
    "Moment am Kopf, positiv, wenn es dreht wie H_Ed über dem Kopf":
        "[Moment:Sg] in testa, positivo se ruota come H_Ed sopra la testa",
    "Ob und wie der Fuss trägt": "Se e come porta il piede",
    "Ob η_a der Grenzwert der Grundlage ist oder eine Zahl von Hand":
        "Se η_a è il valore limite della base o un numero immesso a mano",
    "Ohne Schicht lässt sich R_a,k nicht rechnen.": "Senza strato, R_a,k non si può calcolare.",
    "R_a,k kommt aus dem Versuch: die Schichten gehen nicht in den äusseren Widerstand ein.":
        "R_a,k proviene dalla prova: gli strati non entrano [Widerstand:nel] esterna.",
    "Schicht entfernen": "Rimuovi strato",
    "Schicht {nr}": "Strato {nr}",
    "Tragglied": "Elemento portante",
    "Wie der Boden am Fuss bricht, wenn er drainiert trägt":
        "Come si rompe il terreno al piede quando porta in condizioni drenate",
    "Wie der Pfahlkopf gehalten ist": "Come è vincolata la testa [Pfahl:del]",
    "Worauf R_a,k beruht – danach richtet sich, wie gross η_a höchstens ist":
        "Su cosa si basa R_a,k – ne dipende il valore massimo di η_a",
    "keine Schicht": "nessuno strato",
    (
        "Der Boden der Schicht – seine Raumlasten, seine Festigkeit und sein Steifemodul gelten "
        "für sie"):
        (
            "[Boden:Il] dello strato – i suoi [Raumlast:pl], la sua [Scherfestigkeit:sg] e il suo "
            "modulo di [Steifigkeit:sg] valgono per esso"),
}
