# Die Sätze aus web/js/platte*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Ausserhalb von α_min und α_max ist die Kurve blass gezeichnet.":
        "En dehors de α_min et α_max, la courbe est tracée en pâle.",
    "Betonstahl der Platte – aller Lagen und der Bügel":
        "[Betonstahl:Sg] [Platte:du] – de toutes les nappes et [Bügel:des]",
    "Bügel-⌀ in mm; leer oder 0: keine Bügel": "⌀ [Bügel:des] en mm ; vide ou 0 : pas [Bügel:de]",
    "Bügelteilung x in mm": "[Teilung:Sg] [Bügel:des] x en mm",
    "Bügelteilung y in mm": "[Teilung:Sg] [Bügel:des] y en mm",
    "Bügelzahl je b": "[Bügel:Pl] : nombre par b",
    "Erfüllungsgrad α_eff = {grad} ({massstab})": "[Erfüllungsgrad:Sg] α_eff = {grad} ({massstab})",
    "Für k_g der Querkraft ohne Bügel und den lichten Abstand der Stäbe":
        "Pour k_g [Querkraft:du] sans [Bügel:pl] et la distance libre entre [Stab:les]",
    "Geometrie fehlt.": "Géométrie manquante.",
    "Gilt für N_Ed = {n}, gezeigt ist {gezeigt}.": "Vaut pour N_Ed = {n}, affiché : {gezeigt}.",
    "Gleiche Oberkante, der dünnere Stab rückt nach oben":
        "Faces supérieures alignées, [Stab:le] la plus fine remonte",
    "Gleiche Oberkante, jeder um seinen Halbmesser eingerückt":
        "Faces supérieures alignées, chacune décalée de son rayon",
    "Gleiche Unterkante, der dünnere Stab rückt nach unten":
        "Faces inférieures alignées, [Stab:le] la plus fine descend",
    "Gleiche Unterkante, jeder um seinen Halbmesser eingerückt":
        "Faces inférieures alignées, chacune décalée de son rayon",
    "Grundbewehrung der {nummer}. Lage entfernen":
        "Retirer [Grundbewehrung:le] de la nappe {nummer}",
    "Grösstkorn → k_g der Querkraft ohne Bügel, lichter Abstand der Stäbe":
        "[Grösstkorn:Sg] → k_g [Querkraft:du] sans [Bügel:pl], distance libre entre [Stab:les]",
    "K: {name}": "F : {name}",
    "Kein Momentenwiderstand bei diesem N → keine Kurve.":
        "[Biegewiderstand:Aucun] pour ce N → pas de courbe.",
    "Kein Neigungsbereich.": "Aucune plage d’inclinaison.",
    "Keine Resistenzlinie.": "Aucune courbe d’interaction.",
    "Knicken – {name}": "[Knicken:Sg] – {name}",
    "Knicken: {linie}": "[Knicken:Sg] : {linie}",
    "M-N-Interaktionsdiagramm": "[Diagramm:Sg] d’interaction M-N",
    (
        "N in {einheit}, Zug positiv; leer: die des ersten Falls. Nur Punkte mit genau diesem N "
        "liegen auf der Kurve."):
        (
            "N en {einheit}, traction positive ; vide : celui du premier cas. Seuls les points "
            "ayant exactement ce N se trouvent sur la courbe."),
    "N_Rd = {n} bei M = {m}": "N_Rd = {n} pour M = {m}",
    "Nachweise und Analysen": "[Nachweis:Pl] et analyses",
    (
        "Normalzug: α_min = {alpha} – unter Zug mindestens 40°. Ausserhalb der Grenzen ist die "
        "Kurve blass gezeichnet."):
        (
            "Traction axiale : α_min = {alpha} – sous traction au moins 40°. En dehors des "
            "limites, la courbe est tracée en pâle."),
    "OK|kante": "Sup.",
    "Plattenquerschnitt": "[Querschnitt:Sg] de [Platte:sg]",
    "Querkraft über Moment – {name}": "[Querkraft:Sg] en fonction [Moment:du] – {name}",
    "Querkraft über Neigung – {name}": "[Querkraft:Sg] en fonction de l’inclinaison – {name}",
    "Querkraftbewehrung (Abstand wie Teilung y)":
        "[Querkraftbewehrung:Sg] (distance égale à [Teilung:le] en y)",
    "Querkraftbewehrung entfernen": "Retirer [Querkraftbewehrung:le]",
    "Querkraftwiderstand über dem Moment": "[Querkraftwiderstand:Sg] en fonction [Moment:du]",
    "Querkraftwiderstand über der Neigung der Druckdiagonalen":
        "[Querkraftwiderstand:Sg] en fonction de l’inclinaison [Druckdiagonale:des]",
    "Resistenzlinie: {linie} (massgebend)": "Courbe d’interaction : {linie} (déterminante)",
    "Stabzahl je b": "Nombre de [Stab:pl] par b",
    "Stk": "pce",
    "Streifen in x: A_s, M und N je b. y: je 1000 mm":
        "Bande en x : A_s, M et N par b. y : par 1000 mm",
    "Teilung in mm oder Stabzahl je b – Klicken schaltet um":
        "[Teilung:Sg] en mm ou nombre de [Stab:pl] par b – cliquer pour basculer",
    (
        "Tragrichtung der {nummer}. Lage – die {partner}. bekommt die Gegenrichtung. Klicken "
        "schaltet um."):
        (
            "Direction porteuse de la nappe {nummer} – la nappe {partner} prend la direction "
            "opposée. Cliquer pour basculer."),
    "UK|kante": "Inf.",
    "V_Ed = {v} bei α = {alpha}": "V_Ed = {v} pour α = {alpha}",
    "V_Rd,c (Druckdiagonale)": "V_Rd,c ([Druckdiagonale:sg])",
    "V_Rd,s (Bügel)": "V_Rd,s ([Bügel:pl])",
    "Wie Grund und Zulage dieser Lage zueinander liegen":
        "Position relative de [Grundbewehrung:le] et [Zulage:du] de cette nappe",
    "Zug oben": "Traction en haut",
    "Zug unten": "Traction en bas",
    "Zulage zur Grundbewehrung": "[Zulage:Sg] vis-à-vis de [Grundbewehrung:le]",
    "Zulagebewehrung der {nummer}. Lage entfernen": "Retirer [Zulage:le] de la nappe {nummer}",
    "blasser = Zulage": "plus pâle = [Zulage:sg]",
    "gilt für N_Ed =": "vaut pour N_Ed =",
    "günstig": "favorable",
    "ungünstig": "défavorable",
    "v_Rd bei {m}": "v_Rd pour {m}",
    "v_Rd nach Fliessbeginn": "v_Rd après le début de l’écoulement",
    "von unten nach oben": "de bas en haut",
    "x-Richtung (angeschnitten)": "direction x (coupée)",
    "y-Richtung (durchgezogen, in der Schnittebene)":
        "direction y (continue, dans le plan de [Schnitt:le])",
    "{lage}. Grund {menge} ({richtung})": "{lage}. [Grundbewehrung:Sg] {menge} ({richtung})",
    "{lage}. Zulage {menge} ({richtung})": "{lage}. [Zulage:Sg] {menge} ({richtung})",
    "{linie} (nur Vergleich)": "{linie} (comparaison seulement)",
    "{nummer}. Lage": "Nappe {nummer}",
    "{zeichen} – Neigung der Druckdiagonalen [{einheit}]":
        "{zeichen} – inclinaison [Druckdiagonale:des] [{einheit}]",
    "– – –  gemessener Weg zur Linie": "– – –  chemin mesuré jusqu’à la courbe",
    "⌀ in mm; leer oder 0: keine Bewehrung": "⌀ en mm ; vide ou 0 : [Bewehrung:aucun]",
    "dazu ΔN = {zug} aus der Querkraft → N = {n}": "plus ΔN = {zug} due à [Querkraft:le] → N = {n}",
}
