# Die Sätze aus opencivil/fachwerkmodell/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Druck": "Compression",
    "Ecken": "[Ecke:Pl]",
    "1: beide zählen gleich – grösser: das Fachwerk meidet Zug, kleiner: Druck":
        (
            "1 : les deux comptent autant – plus grand : [Fachwerk:le] évite la traction, plus "
            "petit : la compression"),
    "Abstand der Knoten im Raster": "Distance entre [Knoten:les] de la grille",
    "Anteil des Materials an der Fläche der Scheibe":
        "Part [Material:du] dans la surface [Scheibe:du]",
    "Bei {als_ort_ort} geht das Gleichgewicht{mit} um {betrag:.1f} kN nicht auf.":
        (
            "Au point {als_ort_ort}, [Gleichgewicht:le]{mit} n’est pas satisfait à {betrag:.1f} kN"
            " près."),
    "Das Loch {l.name} liegt neben jeder Scheibe – es nimmt nichts weg.":
        "Le trou {l.name} se trouve hors de tout [Scheibe:sg] – il n’enlève rien.",
    "Das Material verteilt sich zur steifsten Form – aus ihr liest das Werkzeug ein Fachwerk":
        (
            "[Material:Le] se répartit selon la forme la plus rigide – l’outil en déduit "
            "[Fachwerk:un]"),
    "Die Lager halten die Scheibe noch nicht: sie kann sich {bewegung}.":
        "[Auflager:Les] ne retiennent pas encore [Scheibe:le] : il peut encore {bewegung}.",
    (
        "Die Last {last.name} lässt sich{mit} nicht ganz zu den Lagern tragen: {betrag:.1f} kN "
        "bleiben offen."):
        (
            "[Last:Le] {last.name} ne peut pas être entièrement transmise [Auflager:aux]{mit} : "
            "{betrag:.1f} kN restent non repris."),
    "Fachwerk": "[Fachwerk:Sg]",
    "Fest in x und in y – ein festes Lager.": "Fixe en x et en y – [Auflager:un] fixe.",
    "Fest nur in x – in y verschieblich.": "Fixe en x seulement – mobile en y.",
    "Fest nur in y – in x verschieblich, wie ein Rollenlager auf waagrechtem Grund.":
        (
            "Fixe en y seulement – mobile en x, comme [Auflager:un] à rouleaux sur une surface "
            "horizontale."),
    "Gewicht des Zugs gegenüber dem Druck": "Poids de la traction relativement à la compression",
    "Ground Structure": "Ground Structure",
    "Keine Last → kein Fachwerk.": "[Last:Aucun] → [Fachwerk:aucun].",
    "Kleinste Stabkraft": "Plus petit effort de [Stab:sg]",
    "Kleinste Stabkraft, bezogen auf die grösste":
        "Plus petit effort de [Stab:sg], rapporté au plus grand",
    (
        "Knoten in einem Raster, je zwei ein möglicher Stab – eine lineare Optimierung wählt das "
        "leichteste Fachwerk"):
        (
            "[Knoten:Pl] sur une grille, chaque paire forme [Stab:un] possible – une optimisation "
            "linéaire choisit [Fachwerk:le] le plus léger"),
    "Noch kein Lager – die Scheibe an einem Punkt halten.":
        "Pas encore [Auflager:de] – retenir [Scheibe:le] en un point.",
    "Noch keine Scheibe – ihren Umriss zeichnen.":
        "Pas encore [Scheibe:de] – dessiner son contour.",
    (
        "Ohne die Stäbe unter der kleinsten Stabkraft ginge das Gleichgewicht nicht auf – sie "
        "bleiben."):
        (
            "Sans [Stab:les] sous le plus petit effort de [Stab:sg], [Gleichgewicht:le] ne serait "
            "pas satisfait – elles restent."),
    "Seite eines Elements": "Côté d’un élément",
    (
        "Stab {i} ist geneigt und trägt Zug, obwohl {ZUG_ACHSPARALLEL} gilt – neu suchen "
        "{IM_FENSTER}."):
        (
            "[Stab:Le] {i} est inclinée et reprend de la traction, bien que {ZUG_ACHSPARALLEL} "
            "s’applique – relancer la recherche {IM_FENSTER}."),
    "Summe": "Somme",
    "Verfahren": "[Verfahren:Sg]",
    "Zug : Druck": "Traction : compression",
    "dünnere Stäbe fallen weg, dann sucht die Optimierung das Gleichgewicht neu":
        (
            "[Stab:les] plus minces sont supprimées, puis l’optimisation recherche à nouveau "
            "[Gleichgewicht:le]"),
    (
        "feiner gibt eine klarere Form und rechnet länger – mehr als {HOECHSTENS_ELEMENTE} "
        "Elemente rechnet das Werkzeug nicht"):
        (
            "plus fin donne une forme plus nette et prend plus de temps – l’outil ne calcule pas "
            "plus de {HOECHSTENS_ELEMENTE} éléments"),
    (
        "feiner sucht genauer und länger – mehr als {HOECHSTENS_KNOTEN} Knoten sucht das Werkzeug "
        "nicht"):
        (
            "plus fin cherche plus précisément et plus longtemps – l’outil ne cherche pas avec "
            "plus de {HOECHSTENS_KNOTEN} [Knoten:pl]"),
    "hält": "retient",
    "so viel der Scheibe bekommt die Form – weniger gibt schlankere Stäbe":
        "la part [Scheibe:du] attribuée à la forme – moins donne des [Stab:pl] plus élancées",
    "um das Lager {an} drehen": "tourner autour [Auflager:du] {an}",
    "um den Punkt {als_ort_pol} drehen": "tourner autour du point {als_ort_pol}",
    "über {HOECHSTENS_KNOTEN}": "plus de {HOECHSTENS_KNOTEN}",
    (
        "Geneigte Stäbe tragen nur Druck – den Zug nehmen waagrechte und senkrechte Stäbe auf, wie"
        " eine Bewehrung in x und y"):
        (
            "[Stab:Les] inclinées ne reprennent que la compression – la traction est reprise par "
            "[Stab:des] horizontales et verticales, comme [Bewehrung:un] en x et y"),
    (
        "Das Fachwerk gehört zu einem früheren Stand: Scheibe, Lager, Lasten oder Verfahren haben "
        "sich seither geändert – neu suchen {IM_FENSTER}."):
        (
            "[Fachwerk:Le] appartient à un état antérieur : [Scheibe:le], les [Lager:pl], les "
            "[Last:pl] ou [Verfahren:le] ont changé depuis – relancer la recherche {IM_FENSTER}."),
    "Das gespeicherte Fachwerk lässt sich nicht lesen – neu suchen {IM_FENSTER}.":
        "[Fachwerk:Le] enregistré est illisible – relancer la recherche {IM_FENSTER}.",
    "Noch kein Fachwerk gesucht – {IM_FENSTER}.":
        "Pas encore de recherche [Fachwerk:du] – {IM_FENSTER}.",
    "im Fenster «Verfahren» mit «Fachwerk suchen»":
        "dans la fenêtre « [Verfahren:Sg] » avec « Chercher [Fachwerk:un] »",
    "Fachwerkmodell: {name}": "[Fachwerkmodell:Sg] : {name}",
}
