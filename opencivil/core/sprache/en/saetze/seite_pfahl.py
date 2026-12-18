# Die Sätze aus web/js/pfahl*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abscheren": "[Schub:Sg]",
    "Am Pfahlkopf, Druck positiv, Zug negativ":
        "At the [Pfahl:sg] head, compression positive, tension negative",
    "Bohrpfahl aus Stahlbeton oder Mikropfahl mit einem Tragglied aus Stahl":
        "[Bohrpfahl:Sg] of [Stahlbeton:sg] or [Mikropfahl:sg] with a steel element",
    "Ein Stahlrohr oder ein Vollstab": "A steel [Rohr:sg] or a solid bar",
    "Gerechnet aus der Schicht oder eingegeben": "Calculated from the layer or entered",
    "Grundlage": "Basis",
    "Moment am Kopf, positiv, wenn es dreht wie H_Ed über dem Kopf":
        "[Moment:Sg] at the head, positive when it turns like H_Ed above the head",
    "Ob und wie der Fuss trägt": "Whether and how the toe contributes",
    "Ob η_a der Grenzwert der Grundlage ist oder eine Zahl von Hand":
        "Whether η_a is the limit of the basis or a number entered by hand",
    "Ohne Schicht lässt sich R_a,k nicht rechnen.": "Without a layer, R_a,k cannot be calculated.",
    "R_a,k kommt aus dem Versuch: die Schichten gehen nicht in den äusseren Widerstand ein.":
        "R_a,k comes from the test: the layers do not enter the external [Widerstand:sg].",
    "Schicht entfernen": "Remove layer",
    "Schicht {nr}": "Layer {nr}",
    "Tragglied": "Steel element",
    "Wie der Boden am Fuss bricht, wenn er drainiert trägt":
        "How the [Boden:sg] fails at the toe under drained conditions",
    "Wie der Pfahlkopf gehalten ist": "How the [Pfahl:sg] head is restrained",
    "Worauf R_a,k beruht – danach richtet sich, wie gross η_a höchstens ist":
        "What R_a,k is based on – this determines the largest permitted η_a",
    "keine Schicht": "no layer",
    (
        "Der Boden der Schicht – seine Raumlasten, seine Festigkeit und sein Steifemodul gelten "
        "für sie"):
        (
            "The [Boden:sg] of the layer – its [Raumlast:pl], its strength and its "
            "[Steifigkeit:sg] modulus apply to it"),
}
