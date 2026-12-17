# Die Sätze aus opencivil/stahlbau/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Kurve, die Figur 7 dem Profil zuweist – nur für einen Querschnitt aus einem einzigen "
        "Profil"):
        (
            "La courbe que la figure 7 attribue [Profil:au] – uniquement pour [Querschnitt:un] "
            "composée d’un seul [Profil:sg]"),
    "Kurve {self.value}: α_K = {alpha_k_self_value:.2f} (Tabelle 8)":
        "Courbe {self.value} : α_K = {alpha_k_self_value:.2f} (tableau 8)",
    "Querkraft in {self.richtung}": "[Querkraft:Sg] selon {self.richtung}",
    "aus dem Profil": "[Profil:du]",
    "gewählt": "choisie",
    "resultierende Querkraft": "[Querkraft:sg] résultant",
    (
        "Die Knickspannungskurve um {achse} fehlt: Figur 7 kennt das Werkzeug nur für einen "
        "Querschnitt aus einem einzigen Profil – eine wählen."):
        (
            "La courbe de flambement autour de {achse} manque : l’outil ne connaît la figure 7 que"
            " pour [Querschnitt:un] composée d’[Profil:un] unique – en choisir une."),
    (
        "Die Knickspannungskurven um y und um z fehlen: Figur 7 kennt das Werkzeug nur für einen "
        "Querschnitt aus einem einzigen Profil – je eine wählen."):
        (
            "Les courbes de flambement autour de y et de z manquent : l’outil ne connaît la figure"
            " 7 que pour [Querschnitt:un] composée d’[Profil:un] unique – en choisir une pour "
            "chacun."),
    (
        "Ein Rundrohr der Klasse 4 rechnet das Werkzeug nicht – SIA 263 nennt dafür keine "
        "mitwirkende Breite."):
        (
            "L’outil ne calcule pas [Rohr:un] circulaire de [Sorte:sg] 4 – SIA 263 ne donne pas de"
            " largeur participante pour cela."),
    (
        "Kippen rechnet das Werkzeug für einen Flachstahl nicht. Er ist doppelsymmetrisch, aber "
        "den Druckgurt nach Figur 40, aus dem Anhang B den Wölbanteil (93) rechnet, kennt das "
        "Werkzeug nur bei I-Profilen und Rechteckrohren. Ist der Stab gehalten, ist die Kipplänge "
        "null."):
        (
            "L’outil ne calcule pas [Kippen:le] d’un plat. Il est doublement symétrique, mais "
            "l’outil ne connaît la membrure comprimée selon la figure 40, à partir de laquelle "
            "l’annexe B calcule la part de gauchissement (93), que pour [Profil:les] en I et "
            "[Rohr:les] rectangulaires. Si [Stab:le] est maintenue, [Kipplänge:le] est nulle."),
    (
        "Kippen rechnet das Werkzeug nur für einen Querschnitt aus einem einzigen I-Profil oder "
        "Rechteckrohr: Anhang B gilt für doppelsymmetrische Querschnitte. Ist der Stab gehalten, "
        "ist die Kipplänge null."):
        (
            "L’outil ne calcule [Kippen:le] que pour [Querschnitt:un] composée d’[Profil:un] en I "
            "ou d’[Rohr:un] rectangulaire unique : l’annexe B s’applique aux [Querschnitt:pl] "
            "doublement symétriques. Si [Stab:le] est maintenue, [Kipplänge:le] est nulle."),
    "U-Profil": "[Profil:Sg] en U",
    "Vollquerschnitt": "[Querschnitt:Sg] pleine",
    "Walzprofil mit t_f über 100 mm": "[Profil:Sg] laminé avec t_f supérieur à 100 mm",
    "Walzprofil um die schwache Achse": "[Profil:Sg] laminé autour de [Achse:le] faible",
    "Walzprofil um die starke Achse": "[Profil:Sg] laminé autour de [Achse:le] fort",
    "kaltgefertigtes Hohlprofil": "[Profil:sg] creux formé à froid",
    "warmgefertigtes Hohlprofil": "[Profil:sg] creux fini à chaud",
    "schmales Walzprofil, (h − t_f)/b = {v:.2f} > 1.2, um die schwache Achse":
        "[Profil:sg] laminé étroit, (h − t_f)/b = {v:.2f} > 1.2, autour de [Achse:le] faible",
    "schmales Walzprofil, (h − t_f)/b = {v:.2f} > 1.2, um die starke Achse":
        "[Profil:sg] laminé étroit, (h − t_f)/b = {v:.2f} > 1.2, autour de [Achse:le] fort",
    "{blech}, wirksame Breite": "{blech}, largeur participante",
    "{name} ist nicht gedrückt.": "{name} n’est pas comprimé.",
}
