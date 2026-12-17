# Die Sätze aus opencivil/stahlbau/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Kurve, die Figur 7 dem Profil zuweist – nur für einen Querschnitt aus einem einzigen "
        "Profil"):
        (
            "The curve that Figure 7 assigns to the [Profil:sg] – only for a [Querschnitt:sg] made"
            " of a single [Profil:sg]"),
    "Kurve {self.value}: α_K = {alpha_k_self_value:.2f} (Tabelle 8)":
        "Curve {self.value}: α_K = {alpha_k_self_value:.2f} (Table 8)",
    "Querkraft in {self.richtung}": "[Querkraft:Sg] in {self.richtung}",
    "aus dem Profil": "from the [Profil:sg]",
    "gewählt": "chosen",
    "resultierende Querkraft": "resultant [Querkraft:sg]",
    (
        "Die Knickspannungskurve um {achse} fehlt: Figur 7 kennt das Werkzeug nur für einen "
        "Querschnitt aus einem einzigen Profil – eine wählen."):
        (
            "The buckling curve about {achse} is missing: the tool knows Figure 7 only for "
            "[Querschnitt:a] made of a single [Profil:sg] – choose one."),
    (
        "Die Knickspannungskurven um y und um z fehlen: Figur 7 kennt das Werkzeug nur für einen "
        "Querschnitt aus einem einzigen Profil – je eine wählen."):
        (
            "The buckling curves about y and about z are missing: the tool knows Figure 7 only for"
            " [Querschnitt:a] made of a single [Profil:sg] – choose one each."),
    (
        "Ein Rundrohr der Klasse 4 rechnet das Werkzeug nicht – SIA 263 nennt dafür keine "
        "mitwirkende Breite."):
        (
            "The tool does not calculate a circular [Rohr:sg] of class 4 – SIA 263 gives no "
            "effective width for it."),
    (
        "Kippen rechnet das Werkzeug für einen Flachstahl nicht. Er ist doppelsymmetrisch, aber "
        "den Druckgurt nach Figur 40, aus dem Anhang B den Wölbanteil (93) rechnet, kennt das "
        "Werkzeug nur bei I-Profilen und Rechteckrohren. Ist der Stab gehalten, ist die Kipplänge "
        "null."):
        (
            "The tool does not calculate [Kippen:sg] for a flat bar. It is doubly symmetric, but "
            "the tool knows the compression [Flansch:sg] according to Figure 40, from which Annex "
            "B calculates the warping part (93), only for I-[Profil:pl] and rectangular [Rohr:pl]."
            " If the [Stab:sg] is restrained, the [Kipplänge:sg] is zero."),
    (
        "Kippen rechnet das Werkzeug nur für einen Querschnitt aus einem einzigen I-Profil oder "
        "Rechteckrohr: Anhang B gilt für doppelsymmetrische Querschnitte. Ist der Stab gehalten, "
        "ist die Kipplänge null."):
        (
            "The tool calculates [Kippen:sg] only for [Querschnitt:a] made of a single "
            "I-[Profil:sg] or rectangular [Rohr:sg]: Annex B applies to doubly symmetric "
            "[Querschnitt:pl]. If the [Stab:sg] is restrained, the [Kipplänge:sg] is zero."),
    "U-Profil": "U-[Profil:sg]",
    "Vollquerschnitt": "Solid [Querschnitt:sg]",
    "Walzprofil mit t_f über 100 mm": "Rolled [Profil:sg] with t_f above 100 mm",
    "Walzprofil um die schwache Achse": "Rolled [Profil:sg] about the weak [Achse:sg]",
    "Walzprofil um die starke Achse": "Rolled [Profil:sg] about the strong [Achse:sg]",
    "kaltgefertigtes Hohlprofil": "cold-formed hollow [Profil:sg]",
    "warmgefertigtes Hohlprofil": "hot-finished hollow [Profil:sg]",
    "schmales Walzprofil, (h − t_f)/b = {v:.2f} > 1.2, um die schwache Achse":
        "narrow rolled [Profil:sg], (h − t_f)/b = {v:.2f} > 1.2, about the weak [Achse:sg]",
    "schmales Walzprofil, (h − t_f)/b = {v:.2f} > 1.2, um die starke Achse":
        "narrow rolled [Profil:sg], (h − t_f)/b = {v:.2f} > 1.2, about the strong [Achse:sg]",
    "{blech}, wirksame Breite": "{blech}, effective width",
    "{name} ist nicht gedrückt.": "{name} is not in compression.",
}
