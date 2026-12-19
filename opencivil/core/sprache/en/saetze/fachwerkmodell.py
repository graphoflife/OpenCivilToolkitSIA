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
    "Das Loch {l.name} liegt neben jeder Scheibe – es nimmt nichts weg.":
        "The hole {l.name} lies outside every [Scheibe:sg] – it removes nothing.",
    "Das Material verteilt sich zur steifsten Form – aus ihr liest das Werkzeug ein Fachwerk":
        (
            "The [Material:sg] distributes itself into the stiffest shape – from it the tool reads"
            " [Fachwerk:a]"),
    "Die Lager halten die Scheibe noch nicht: sie kann sich {bewegung}.":
        "The [Auflager:pl] do not hold the [Scheibe:sg] yet: it can still {bewegung}.",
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
    "Bei {ort} geht das Gleichgewicht mit {wahl} um {betrag:.1f} kN nicht auf.":
        "At {ort} the [Gleichgewicht:sg] with “{wahl}” is off by {betrag:.1f} kN.",
    "Bei {ort} geht das Gleichgewicht um {betrag:.1f} kN nicht auf.":
        "At {ort} the [Gleichgewicht:sg] is off by {betrag:.1f} kN.",
    (
        "Danach fallen die Stäbe unter {anteil:g} % der grössten Kraft weg, und das Gleichgewicht "
        "wird ohne sie neu gesucht; zwei Stäbe in einer Flucht durch einen Knoten ohne Last und "
        "Lager werden einer."):
        (
            "Then the [Stab:pl] below {anteil:g} % of the largest force are dropped, and the "
            "[Gleichgewicht:sg] is sought again without them; two [Stab:pl] in line through a "
            "[Knoten:sg] without [Last:sg] or [Auflager:sg] become one."),
    "Das Lager {name} liegt bei {ort} neben der Scheibe.":
        "The [Auflager:sg] {name} lies at {ort} outside the [Scheibe:sg].",
    "Das Lager {name} liegt im Loch {loch}.": "The [Auflager:sg] {name} lies in the hole {loch}.",
    "Die Last {name} liegt bei {ort} neben der Scheibe.":
        "The [Last:sg] {name} lies at {ort} outside the [Scheibe:sg].",
    "Die Last {name} liegt im Loch {loch}.": "The [Last:sg] {name} lies in the hole {loch}.",
    (
        "Die Form wurde nach Schritt {n} angehalten: das Fachwerk aus ihr trägt die Lasten, sie "
        "ist aber womöglich noch nicht die steifste."):
        (
            "The shape was stopped after step {n}: the [Fachwerk:sg] from it carries the "
            "[Last:pl], but the shape may not yet be the stiffest."),
    (
        "Die Last {name} lässt sich mit {wahl} nicht ganz zu den Lagern tragen: {betrag:.1f} kN "
        "bleiben offen."):
        (
            "The [Last:sg] {name} cannot be carried fully to the [Auflager:pl] with “{wahl}”: "
            "{betrag:.1f} kN remain unbalanced."),
    "Die Last {name} lässt sich nicht ganz zu den Lagern tragen: {betrag:.1f} kN bleiben offen.":
        (
            "The [Last:sg] {name} cannot be carried fully to the [Auflager:pl]: {betrag:.1f} kN "
            "remain unbalanced."),
    (
        "Die Suche wurde nach Runde {n} angehalten: das Fachwerk trägt die Lasten, ist aber "
        "womöglich nicht das leichteste."):
        (
            "The search was stopped after round {n}: the [Fachwerk:sg] carries the [Last:pl] but "
            "may not be the lightest."),
    (
        "Ein Fachwerkmodell der Scheibe: Druckstreben und Zugglieder tragen die Lasten im "
        "Gleichgewicht zu den Lagern. Ohne Material und ohne Dicke – Fachwerk und Kräfte hängen "
        "nur von Form, Lagern und Lasten ab; bemessen wird hier nichts."):
        (
            "[Fachwerkmodell:A] of the [Scheibe:sg]: [Druckstrebe:pl] and tension chords carry the"
            " [Last:pl] in [Gleichgewicht:sg] to the [Auflager:pl]. Without [Material:sg] and "
            "without thickness – [Fachwerk:sg] and forces depend only on shape, [Auflager:pl] and "
            "[Last:pl]; nothing is dimensioned here."),
    (
        "Eine lineare Optimierung wählt die Kräfte im Gleichgewicht mit dem kleinsten V; Runde um "
        "Runde kommen die Stäbe dazu, die V noch senken – angehalten nach Runde {n}, mit "
        "{im_modell} Stäben im Modell."):
        (
            "A linear optimisation chooses the forces in [Gleichgewicht:sg] with the smallest V; "
            "round by round the [Stab:pl] that still lower V are added – stopped after round {n}, "
            "with {im_modell} [Stab:pl] in the set."),
    (
        "Eine lineare Optimierung wählt die Kräfte im Gleichgewicht mit dem kleinsten V; Runde um "
        "Runde kommen die Stäbe dazu, die V noch senken – nach Runde {n} kam keiner mehr dazu, mit"
        " {im_modell} Stäben im Modell."):
        (
            "A linear optimisation chooses the forces in [Gleichgewicht:sg] with the smallest V; "
            "round by round the [Stab:pl] that still lower V are added – after round {n} none was "
            "added any more, with {im_modell} [Stab:pl] in the set."),
    (
        "Gesucht nach dem Verfahren SIMP ({quelle}): die Scheibe in {elemente} quadratische "
        "Elemente der Seite h = {weite:g} m geteilt, jedes mit einer Dichte zwischen 0 und 1, "
        "gemittelt über die Nachbarn bis {filter:g} h. Die Steifigkeit eines Elements wächst mit "
        "der {potenz:g}. Potenz seiner Dichte; so lohnt sich halbes Material nicht."):
        (
            "Searched with the SIMP [Verfahren:sg] ({quelle}): the [Scheibe:sg] divided into "
            "{elemente} square elements of side h = {weite:g} m, each with a density between 0 and"
            " 1, averaged over the neighbours up to {filter:g} h. The [Steifigkeit:sg] of an "
            "element grows with the power {potenz:g} of its density; so half [Material:sg] does "
            "not pay off."),
    (
        "Kein Stab trägt: die Lasten lassen sich so nicht zu den Lagern tragen – welche offen "
        "bleiben, sagen die Meldungen."):
        (
            "No [Stab:sg] carries anything: the [Last:pl] cannot be carried to the [Auflager:pl] "
            "this way – the messages say which remain open."),
    (
        "Mit der Netzweite {weite:g} m hängt ein Teil der Scheibe an keinem Lager – er könnte sich"
        " frei bewegen."):
        (
            "With the mesh size {weite:g} m, a part of the [Scheibe:sg] hangs on no [Auflager:sg] "
            "– it could move freely."),
    (
        "Mit der Netzweite {weite:g} m liegt kein Element in der Scheibe – bitte eine kleinere "
        "wählen."):
        (
            "With the mesh size {weite:g} m, no element lies in the [Scheibe:sg] – please choose a"
            " smaller one."),
    (
        "Mit der Netzweite {weite:g} m lägen {anzahl} Elemente in der Scheibe – mehr als "
        "{HOECHSTENS_ELEMENTE} rechnet das Werkzeug nicht. Bitte die Netzweite mindestens "
        "{passt:g} m wählen."):
        (
            "With the mesh size {weite:g} m, {anzahl} elements would lie in the [Scheibe:sg] – the"
            " tool does not compute more than {HOECHSTENS_ELEMENTE}. Please choose a mesh size of "
            "at least {passt:g} m."),
    (
        "Mit der Rasterweite {weite:g} m lägen {anzahl} Knoten in der Scheibe – mehr als "
        "{HOECHSTENS_KNOTEN} sucht das Werkzeug nicht. Bitte die Rasterweite mindestens {passt:g} "
        "m wählen."):
        (
            "With the grid spacing {weite:g} m, {anzahl} [Knoten:pl] would lie in the [Scheibe:sg]"
            " – the tool does not search more than {HOECHSTENS_KNOTEN}. Please choose a grid "
            "spacing of at least {passt:g} m."),
    "Nachgerechnet: an jedem Knoten heben sich Stabkräfte, Lasten und Lagerkräfte auf.":
        (
            "Checked: at every [Knoten:sg], [Stab:sg] forces, [Last:pl] and [Auflagerkraft:pl] "
            "cancel out."),
    (
        "Schritt um Schritt verteilen sich {anteil:g} % der Fläche so, dass die Scheibe unter den "
        "Lasten am steifsten ist – angehalten nach Schritt {n}."):
        (
            "Step by step, {anteil:g} % of the area is distributed so that the [Scheibe:sg] is "
            "stiffest under the [Last:pl] – stopped after step {n}."),
    (
        "Schritt um Schritt verteilen sich {anteil:g} % der Fläche so, dass die Scheibe unter den "
        "Lasten am steifsten ist – nach {n} Schritten änderte sich keine Dichte mehr um {genug:g}."):
        (
            "Step by step, {anteil:g} % of the area is distributed so that the [Scheibe:sg] is "
            "stiffest under the [Last:pl] – after {n} steps no density changed by {genug:g} any "
            "more."),
    (
        "Schritt um Schritt verteilen sich {anteil:g} % der Fläche so, dass die Scheibe unter den "
        "Lasten am steifsten ist – nach {n} Schritten, so vielen wie höchstens."):
        (
            "Step by step, {anteil:g} % of the area is distributed so that the [Scheibe:sg] is "
            "stiffest under the [Last:pl] – after {n} steps, the maximum number."),
    "Stäbe – {n}, nach der Grösse ihrer Kraft": "[Stab:Pl] – {n}, by the size of their force",
    "Ziel der Form": "Objective of the shape",
    "Ziel der Optimierung": "Objective of the optimisation",
    "Ziel des Fachwerks": "Objective of the [Fachwerk:sg]",
    "in x verschieben": "shift in x",
    "in y verschieben": "shift in y",
    "schräg verschieben, in Richtung {richtung}": "shift obliquely, in the direction {richtung}",
    "verschieben und drehen": "shift and rotate",
    "weit über {HOECHSTENS_ELEMENTE}": "far more than {HOECHSTENS_ELEMENTE}",
    "weit über {HOECHSTENS_KNOTEN}": "far more than {HOECHSTENS_KNOTEN}",
    "{wahl}: ein geneigter Stab trägt nur Druck.":
        "“{wahl}”: an inclined [Stab:sg] carries only compression.",
    "x und y": "x and y",
    "nur x": "x only",
    "nur y": "y only",
    (
        "Gesucht nach dem Verfahren Ground Structure ({quelle}): Knoten im Raster der Weite h = "
        "{weite:g} m, dessen Linien auch durch jedes Lager, jede Last und jede Ecke an einem "
        "waagrechten oder senkrechten Rand gehen, dazu die übrigen Ecken der Umrisse; je zwei "
        "Knoten ein möglicher Stab, wenn er ganz im Material liegt – {moeglich} Stäbe."):
        (
            "Searched with the layout optimisation [Verfahren:sg] ({quelle}): [Knoten:pl] in a "
            "grid of spacing h = {weite:g} m whose lines also pass through every [Auflager:sg], "
            "every [Last:sg] and every [Ecke:sg] on a horizontal or vertical [Rand:sg], plus the "
            "other [Ecke:pl] of the outlines; any two [Knoten:pl] a possible [Stab:sg] if it lies "
            "entirely within the [Material:sg] – {moeglich} [Stab:pl]."),
    (
        "Aus der Form liest das Werkzeug das Fachwerk ({quelle}): ihre Mittellinien, mit Knoten, "
        "wo eine endet, sich verzweigt oder knickt, und an jedem Lager und jeder Last; dazu ist "
        "jede Ecke der Umrisse ein Knoten. Je zwei Knoten sind ein möglicher Stab, wenn er ganz im"
        " Material liegt – {moeglich} Stäbe; einer neben der Form kostet in der Optimierung bis "
        "{neben:g}-mal so viel wie in ihr. Dieselbe lineare Optimierung wie bei der Ground "
        "Structure wählt die Kräfte im Gleichgewicht mit dem kleinsten V."):
        (
            "From the shape the tool reads the [Fachwerk:sg] ({quelle}): its centrelines, with "
            "[Knoten:pl] where one ends, branches or kinks, and at every [Auflager:sg] and every "
            "[Last:sg]; in addition, every [Ecke:sg] of the outlines is [Knoten:a]. Any two "
            "[Knoten:pl] form a possible [Stab:sg] if it lies entirely within the [Material:sg] – "
            "{moeglich} [Stab:pl]; one outside the shape costs up to {neben:g} times as much in "
            "the optimisation as one inside it. The same linear optimisation as for the layout "
            "optimisation chooses the forces in [Gleichgewicht:sg] with the smallest V."),
    (
        "Mit der Rasterweite {weite:g} m lägen {anzahl} Knoten in der Scheibe – mehr als "
        "{HOECHSTENS_KNOTEN} sucht das Werkzeug nicht. Auch ein gröberes Raster hilft nicht: seine"
        " Linien gehen durch jedes Lager, jede Last und jede Ecke an einem waagrechten oder "
        "senkrechten Rand, und das sind zu viele."):
        (
            "With the grid spacing {weite:g} m, {anzahl} [Knoten:pl] would lie in the [Scheibe:sg]"
            " – the tool does not search more than {HOECHSTENS_KNOTEN}. A coarser grid does not "
            "help either: its lines pass through every [Auflager:sg], every [Last:sg] and every "
            "[Ecke:sg] on a horizontal or vertical [Rand:sg], and there are too many of them."),
    (
        "Einige Stäbe unter der kleinsten Stabkraft bleiben: ohne sie trüge das Fachwerk nicht "
        "alle Lasten."):
        (
            "Some [Stab:pl] below the smallest [Stab:sg] force remain: without them, the "
            "[Fachwerk:sg] would not carry all the [Last:pl]."),
}
