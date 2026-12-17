# Die Sätze aus opencivil/stahlbau/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Kurve, die Figur 7 dem Profil zuweist – nur für einen Querschnitt aus einem einzigen "
        "Profil"):
        (
            "La curva che la figura 7 assegna [Profil:al] – solo per [Querschnitt:un] composta da "
            "un solo [Profil:sg]"),
    "Kurve {self.value}: α_K = {alpha_k_self_value:.2f} (Tabelle 8)":
        "Curva {self.value}: α_K = {alpha_k_self_value:.2f} (tabella 8)",
    "Querkraft in {self.richtung}": "[Querkraft:Sg] in {self.richtung}",
    "aus dem Profil": "[Profil:dal]",
    "gewählt": "scelta",
    "resultierende Querkraft": "[Querkraft:sg] risultante",
    (
        "Die Knickspannungskurve um {achse} fehlt: Figur 7 kennt das Werkzeug nur für einen "
        "Querschnitt aus einem einzigen Profil – eine wählen."):
        (
            "Manca la curva d’instabilità attorno a {achse}: lo strumento conosce la figura 7 solo"
            " per [Querschnitt:un] composta da [Profil:un] unico – sceglierne una."),
    (
        "Die Knickspannungskurven um y und um z fehlen: Figur 7 kennt das Werkzeug nur für einen "
        "Querschnitt aus einem einzigen Profil – je eine wählen."):
        (
            "Mancano le curve d’instabilità attorno a y e a z: lo strumento conosce la figura 7 "
            "solo per [Querschnitt:un] composta da [Profil:un] unico – sceglierne una per "
            "ciascuno."),
    (
        "Ein Rundrohr der Klasse 4 rechnet das Werkzeug nicht – SIA 263 nennt dafür keine "
        "mitwirkende Breite."):
        (
            "Lo strumento non calcola [Rohr:un] circolare di [Sorte:sg] 4 – la SIA 263 non indica "
            "alcuna larghezza collaborante per esso."),
    (
        "Kippen rechnet das Werkzeug für einen Flachstahl nicht. Er ist doppelsymmetrisch, aber "
        "den Druckgurt nach Figur 40, aus dem Anhang B den Wölbanteil (93) rechnet, kennt das "
        "Werkzeug nur bei I-Profilen und Rechteckrohren. Ist der Stab gehalten, ist die Kipplänge "
        "null."):
        (
            "Lo strumento non calcola [Kippen:il] di un piatto. È doppiamente simmetrico, ma lo "
            "strumento conosce la briglia compressa secondo la figura 40, da cui l’allegato B "
            "calcola la parte d’ingobbamento (93), solo per [Profil:i] a I e [Rohr:i] "
            "rettangolari. Se [Stab:il] è trattenuta, [Kipplänge:il] è nulla."),
    (
        "Kippen rechnet das Werkzeug nur für einen Querschnitt aus einem einzigen I-Profil oder "
        "Rechteckrohr: Anhang B gilt für doppelsymmetrische Querschnitte. Ist der Stab gehalten, "
        "ist die Kipplänge null."):
        (
            "Lo strumento calcola [Kippen:il] solo per [Querschnitt:un] composta da [Profil:un] a "
            "I o da [Rohr:un] rettangolare unico: l’allegato B vale per [Querschnitt:pl] "
            "doppiamente simmetriche. Se [Stab:il] è trattenuta, [Kipplänge:il] è nulla."),
    "U-Profil": "[Profil:Sg] a U",
    "Vollquerschnitt": "[Querschnitt:Sg] piena",
    "Walzprofil mit t_f über 100 mm": "[Profil:Sg] laminato con t_f oltre 100 mm",
    "Walzprofil um die schwache Achse": "[Profil:Sg] laminato attorno [Achse:al] debole",
    "Walzprofil um die starke Achse": "[Profil:Sg] laminato attorno [Achse:al] forte",
    "kaltgefertigtes Hohlprofil": "[Profil:sg] cavo formato a freddo",
    "warmgefertigtes Hohlprofil": "[Profil:sg] cavo finito a caldo",
    "schmales Walzprofil, (h − t_f)/b = {v:.2f} > 1.2, um die schwache Achse":
        "[Profil:sg] laminato stretto, (h − t_f)/b = {v:.2f} > 1.2, attorno [Achse:al] debole",
    "schmales Walzprofil, (h − t_f)/b = {v:.2f} > 1.2, um die starke Achse":
        "[Profil:sg] laminato stretto, (h − t_f)/b = {v:.2f} > 1.2, attorno [Achse:al] forte",
    "{blech}, wirksame Breite": "{blech}, larghezza collaborante",
    "{name} ist nicht gedrückt.": "{name} non è compresso.",
}
