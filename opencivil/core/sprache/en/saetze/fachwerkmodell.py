# Die Sätze aus opencivil/fachwerkmodell/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Druck": "Compression",
    "Ecken": "[Ecke:Pl]",
    "1: beide zählen gleich – grösser: das Fachwerk meidet Zug, kleiner: Druck":
        "1: both count equally – greater: the [Fachwerk:sg] avoids tension, smaller: compression",
    "Abstand der Knoten im Raster": "Spacing of the [Knoten:pl] in the grid",
    "Anteil des Materials an der Fläche der Scheibe":
        "Share of the [Material:sg] in the area of the [Scheibe:sg]",
    "Bei {als_ort_ort} geht das Gleichgewicht{mit} um {betrag:.1f} kN nicht auf.":
        "At {als_ort_ort} the [Gleichgewicht:sg]{mit} is off by {betrag:.1f} kN.",
    "Das Loch {l.name} liegt neben jeder Scheibe – es nimmt nichts weg.":
        "The hole {l.name} lies outside every [Scheibe:sg] – it removes nothing.",
    "Das Material verteilt sich zur steifsten Form – aus ihr liest das Werkzeug ein Fachwerk":
        (
            "The [Material:sg] distributes itself into the stiffest shape – from it the tool reads"
            " [Fachwerk:a]"),
    "Die Lager halten die Scheibe noch nicht: sie kann sich {bewegung}.":
        "The [Auflager:pl] do not hold the [Scheibe:sg] yet: it can still {bewegung}.",
    (
        "Die Last {last.name} lässt sich{mit} nicht ganz zu den Lagern tragen: {betrag:.1f} kN "
        "bleiben offen."):
        (
            "The [Last:sg] {last.name} cannot be carried fully to the [Auflager:pl]{mit}: "
            "{betrag:.1f} kN remain unbalanced."),
    "Fachwerk": "[Fachwerk:Sg]",
    "Fest in x und in y – ein festes Lager.": "Fixed in x and in y – a fixed [Auflager:sg].",
    "Fest nur in x – in y verschieblich.": "Fixed in x only – movable in y.",
    "Fest nur in y – in x verschieblich, wie ein Rollenlager auf waagrechtem Grund.":
        "Fixed in y only – movable in x, like a roller [Auflager:sg] on a horizontal surface.",
    "Gewicht des Zugs gegenüber dem Druck": "Weight of tension relative to compression",
    "Ground Structure": "Layout optimisation",
    "Keine Last → kein Fachwerk.": "No [Last:sg] → no [Fachwerk:sg].",
    "Kleinste Stabkraft": "Smallest [Stab:sg] force",
    "Kleinste Stabkraft, bezogen auf die grösste":
        "Smallest [Stab:sg] force, relative to the largest",
    (
        "Knoten in einem Raster, je zwei ein möglicher Stab – eine lineare Optimierung wählt das "
        "leichteste Fachwerk"):
        (
            "[Knoten:Pl] in a grid, each pair a possible [Stab:sg] – a linear optimisation chooses"
            " the lightest [Fachwerk:sg]"),
    "Noch kein Lager – die Scheibe an einem Punkt halten.":
        "No [Auflager:sg] yet – hold the [Scheibe:sg] at a point.",
    "Noch keine Scheibe – ihren Umriss zeichnen.": "No [Scheibe:sg] yet – draw its outline.",
    (
        "Ohne die Stäbe unter der kleinsten Stabkraft ginge das Gleichgewicht nicht auf – sie "
        "bleiben."):
        (
            "Without the [Stab:pl] below the smallest [Stab:sg] force, [Gleichgewicht:sg] would "
            "not be satisfied – they remain."),
    "Seite eines Elements": "Side of an element",
    (
        "Stab {i} ist geneigt und trägt Zug, obwohl {ZUG_ACHSPARALLEL} gilt – neu suchen "
        "{IM_FENSTER}."):
        (
            "[Stab:Sg] {i} is inclined and carries tension although {ZUG_ACHSPARALLEL} applies – "
            "search again {IM_FENSTER}."),
    "Summe": "Sum",
    "Verfahren": "[Verfahren:Sg]",
    "Zug : Druck": "Tension : compression",
    "dünnere Stäbe fallen weg, dann sucht die Optimierung das Gleichgewicht neu":
        (
            "thinner [Stab:pl] are dropped, then the optimisation searches for [Gleichgewicht:sg] "
            "again"),
    (
        "feiner gibt eine klarere Form und rechnet länger – mehr als {HOECHSTENS_ELEMENTE} "
        "Elemente rechnet das Werkzeug nicht"):
        (
            "finer gives a clearer shape and takes longer – the tool does not compute more than "
            "{HOECHSTENS_ELEMENTE} elements"),
    (
        "feiner sucht genauer und länger – mehr als {HOECHSTENS_KNOTEN} Knoten sucht das Werkzeug "
        "nicht"):
        (
            "finer searches more precisely and longer – the tool does not search with more than "
            "{HOECHSTENS_KNOTEN} [Knoten:pl]"),
    "hält": "holds",
    "so viel der Scheibe bekommt die Form – weniger gibt schlankere Stäbe":
        "the share of the [Scheibe:sg] given to the shape – less gives slenderer [Stab:pl]",
    "um das Lager {an} drehen": "rotate about the [Auflager:sg] {an}",
    "um den Punkt {als_ort_pol} drehen": "rotate about the point {als_ort_pol}",
    "über {HOECHSTENS_KNOTEN}": "over {HOECHSTENS_KNOTEN}",
    (
        "Geneigte Stäbe tragen nur Druck – den Zug nehmen waagrechte und senkrechte Stäbe auf, wie"
        " eine Bewehrung in x und y"):
        (
            "Inclined [Stab:pl] carry only compression – the tension is taken by horizontal and "
            "vertical [Stab:pl], like [Bewehrung:sg] in x and y"),
    (
        "Das Fachwerk gehört zu einem früheren Stand: Scheibe, Lager, Lasten oder Verfahren haben "
        "sich seither geändert – neu suchen {IM_FENSTER}."):
        (
            "The [Fachwerk:sg] belongs to an earlier state: [Scheibe:sg], [Lager:pl], [Last:pl] or"
            " [Verfahren:sg] have changed since – search again {IM_FENSTER}."),
    "Das gespeicherte Fachwerk lässt sich nicht lesen – neu suchen {IM_FENSTER}.":
        "The saved [Fachwerk:sg] cannot be read – search again {IM_FENSTER}.",
    "Noch kein Fachwerk gesucht – {IM_FENSTER}.": "No [Fachwerk:sg] searched yet – {IM_FENSTER}.",
    "im Fenster «Verfahren» mit «Fachwerk suchen»":
        "in the “[Verfahren:Sg]” window with “Find [Fachwerk:sg]”",
    "Fachwerkmodell: {name}": "[Fachwerkmodell:Sg]: {name}",
}
