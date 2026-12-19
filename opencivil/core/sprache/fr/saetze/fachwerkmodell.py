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
    "Das Loch {l.name} liegt neben jeder Scheibe – es nimmt nichts weg.":
        "Le trou {l.name} se trouve hors de tout [Scheibe:sg] – il n’enlève rien.",
    "Das Material verteilt sich zur steifsten Form – aus ihr liest das Werkzeug ein Fachwerk":
        (
            "[Material:Le] se répartit selon la forme la plus rigide – l’outil en déduit "
            "[Fachwerk:un]"),
    "Die Lager halten die Scheibe noch nicht: sie kann sich {bewegung}.":
        "[Auflager:Les] ne retiennent pas encore [Scheibe:le] : il peut encore {bewegung}.",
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
    "Bei {ort} geht das Gleichgewicht um {betrag:.1f} kN nicht auf.":
        "Au point {ort}, [Gleichgewicht:le] n’est pas satisfait à {betrag:.1f} kN près.",
    (
        "Danach fallen die Stäbe unter {anteil:g} % der grössten Kraft weg, und das Gleichgewicht "
        "wird ohne sie neu gesucht; zwei Stäbe in einer Flucht durch einen Knoten ohne Last und "
        "Lager werden einer."):
        (
            "Ensuite, [Stab:les] sous {anteil:g} % du plus grand effort sont supprimées, et "
            "[Gleichgewicht:le] est recherché à nouveau sans elles ; deux [Stab:pl] alignées à "
            "travers [Knoten:un] sans [Last:sg] ni [Auflager:sg] n’en forment plus qu’une."),
    "Das Lager {name} liegt bei {ort} neben der Scheibe.":
        "[Auflager:Le] {name} se trouve au point {ort}, hors [Scheibe:du].",
    "Das Lager {name} liegt im Loch {loch}.": "[Auflager:Le] {name} se trouve dans le trou {loch}.",
    "Die Last {name} liegt bei {ort} neben der Scheibe.":
        "[Last:Le] {name} se trouve au point {ort}, hors [Scheibe:du].",
    "Die Last {name} liegt im Loch {loch}.": "[Last:Le] {name} se trouve dans le trou {loch}.",
    (
        "Die Form wurde nach Schritt {n} angehalten: das Fachwerk aus ihr trägt die Lasten, sie "
        "ist aber womöglich noch nicht die steifste."):
        (
            "La forme a été arrêtée après le pas {n} : [Fachwerk:le] qui en est tiré reprend "
            "[Last:les], mais la forme n’est peut-être pas encore la plus rigide."),
    "Die Last {name} lässt sich nicht ganz zu den Lagern tragen: {betrag:.1f} kN bleiben offen.":
        (
            "[Last:Le] {name} ne peut pas être entièrement transmise [Auflager:aux] : {betrag:.1f}"
            " kN restent non repris."),
    (
        "Die Suche wurde nach Runde {n} angehalten: das Fachwerk trägt die Lasten, ist aber "
        "womöglich nicht das leichteste."):
        (
            "La recherche a été arrêtée après le tour {n} : [Fachwerk:le] reprend [Last:les], mais"
            " n’est peut-être pas le plus léger."),
    (
        "Ein Fachwerkmodell der Scheibe: Druckstreben und Zugglieder tragen die Lasten im "
        "Gleichgewicht zu den Lagern. Ohne Material und ohne Dicke – Fachwerk und Kräfte hängen "
        "nur von Form, Lagern und Lasten ab; bemessen wird hier nichts."):
        (
            "[Fachwerkmodell:Un] [Scheibe:du] : [Druckstrebe:des] et des membrures tendues "
            "transmettent [Last:les] en [Gleichgewicht:sg] [Auflager:aux]. Sans [Material:sg] et "
            "sans épaisseur – [Fachwerk:le] et les efforts ne dépendent que de la forme, "
            "[Auflager:des] et [Last:des] ; rien n’est dimensionné ici."),
    (
        "Eine lineare Optimierung wählt die Kräfte im Gleichgewicht mit dem kleinsten V; Runde um "
        "Runde kommen die Stäbe dazu, die V noch senken – angehalten nach Runde {n}, mit "
        "{im_modell} Stäben im Modell."):
        (
            "Une optimisation linéaire choisit les efforts en [Gleichgewicht:sg] avec le plus "
            "petit V ; tour après tour s’ajoutent [Stab:les] qui abaissent encore V – arrêtée "
            "après le tour {n}, avec {im_modell} [Stab:pl] retenues."),
    (
        "Eine lineare Optimierung wählt die Kräfte im Gleichgewicht mit dem kleinsten V; Runde um "
        "Runde kommen die Stäbe dazu, die V noch senken – nach Runde {n} kam keiner mehr dazu, mit"
        " {im_modell} Stäben im Modell."):
        (
            "Une optimisation linéaire choisit les efforts en [Gleichgewicht:sg] avec le plus "
            "petit V ; tour après tour s’ajoutent [Stab:les] qui abaissent encore V – après le "
            "tour {n}, plus aucune ne s’est ajoutée, avec {im_modell} [Stab:pl] retenues."),
    (
        "Gesucht nach dem Verfahren SIMP ({quelle}): die Scheibe in {elemente} quadratische "
        "Elemente der Seite h = {weite:g} m geteilt, jedes mit einer Dichte zwischen 0 und 1, "
        "gemittelt über die Nachbarn bis {filter:g} h. Die Steifigkeit eines Elements wächst mit "
        "der {potenz:g}. Potenz seiner Dichte; so lohnt sich halbes Material nicht."):
        (
            "Recherché selon [Verfahren:le] SIMP ({quelle}) : [Scheibe:le] divisé en {elemente} "
            "éléments carrés de côté h = {weite:g} m, chacun avec une densité entre 0 et 1, "
            "moyennée sur les voisins jusqu’à {filter:g} h. [Steifigkeit:Le] d’un élément croît "
            "avec la puissance {potenz:g} de sa densité ; ainsi, un demi-[Material:sg] ne vaut pas"
            " la peine."),
    (
        "Kein Stab trägt: die Lasten lassen sich so nicht zu den Lagern tragen – welche offen "
        "bleiben, sagen die Meldungen."):
        (
            "[Stab:Aucun] ne porte : [Last:les] ne peuvent pas être transmises ainsi "
            "[Auflager:aux] – les messages disent lesquelles restent ouvertes."),
    (
        "Mit der Netzweite {weite:g} m hängt ein Teil der Scheibe an keinem Lager – er könnte sich"
        " frei bewegen."):
        (
            "Avec la taille de maille {weite:g} m, une partie [Scheibe:du] ne tient à "
            "[Auflager:aucun] – elle pourrait se déplacer librement."),
    (
        "Mit der Netzweite {weite:g} m liegt kein Element in der Scheibe – bitte eine kleinere "
        "wählen."):
        (
            "Avec la taille de maille {weite:g} m, aucun élément ne se trouve dans [Scheibe:le] – "
            "veuillez en choisir une plus petite."),
    (
        "Mit der Netzweite {weite:g} m lägen {anzahl} Elemente in der Scheibe – mehr als "
        "{HOECHSTENS_ELEMENTE} rechnet das Werkzeug nicht. Bitte die Netzweite mindestens "
        "{passt:g} m wählen."):
        (
            "Avec la taille de maille {weite:g} m, {anzahl} éléments se trouveraient dans "
            "[Scheibe:le] – l’outil n’en traite pas plus de {HOECHSTENS_ELEMENTE}. Veuillez "
            "choisir une taille de maille d’au moins {passt:g} m."),
    (
        "Mit der Rasterweite {weite:g} m lägen {anzahl} Knoten in der Scheibe – mehr als "
        "{HOECHSTENS_KNOTEN} sucht das Werkzeug nicht. Bitte die Rasterweite mindestens {passt:g} "
        "m wählen."):
        (
            "Avec le pas de grille {weite:g} m, {anzahl} [Knoten:pl] se trouveraient dans "
            "[Scheibe:le] – l’outil n’en cherche pas plus de {HOECHSTENS_KNOTEN}. Veuillez choisir"
            " un pas de grille d’au moins {passt:g} m."),
    "Nachgerechnet: an jedem Knoten heben sich Stabkräfte, Lasten und Lagerkräfte auf.":
        (
            "Vérifié : à chaque [Knoten:sg], les efforts [Stab:des], [Last:les] et "
            "[Auflagerkraft:les] s’annulent."),
    (
        "Schritt um Schritt verteilen sich {anteil:g} % der Fläche so, dass die Scheibe unter den "
        "Lasten am steifsten ist – angehalten nach Schritt {n}."):
        (
            "Pas à pas, {anteil:g} % de la surface se répartissent de sorte que [Scheibe:le] soit "
            "le plus rigide sous [Last:les] – arrêté après le pas {n}."),
    (
        "Schritt um Schritt verteilen sich {anteil:g} % der Fläche so, dass die Scheibe unter den "
        "Lasten am steifsten ist – nach {n} Schritten änderte sich keine Dichte mehr um {genug:g}."):
        (
            "Pas à pas, {anteil:g} % de la surface se répartissent de sorte que [Scheibe:le] soit "
            "le plus rigide sous [Last:les] – après {n} pas, plus aucune densité n’a changé de "
            "{genug:g}."),
    (
        "Schritt um Schritt verteilen sich {anteil:g} % der Fläche so, dass die Scheibe unter den "
        "Lasten am steifsten ist – nach {n} Schritten, so vielen wie höchstens."):
        (
            "Pas à pas, {anteil:g} % de la surface se répartissent de sorte que [Scheibe:le] soit "
            "le plus rigide sous [Last:les] – après {n} pas, le nombre maximal."),
    "Stäbe – {n}, nach der Grösse ihrer Kraft": "[Stab:Pl] – {n}, selon la grandeur de leur effort",
    "Ziel der Form": "Objectif de la forme",
    "Ziel der Optimierung": "Objectif de l’optimisation",
    "Ziel des Fachwerks": "Objectif [Fachwerk:du]",
    "in x verschieben": "se déplacer en x",
    "in y verschieben": "se déplacer en y",
    "schräg verschieben, in Richtung {richtung}":
        "se déplacer en biais, dans la direction {richtung}",
    "verschieben und drehen": "se déplacer et tourner",
    "weit über {HOECHSTENS_ELEMENTE}": "bien plus de {HOECHSTENS_ELEMENTE}",
    "weit über {HOECHSTENS_KNOTEN}": "bien plus de {HOECHSTENS_KNOTEN}",
    "Bei {ort} geht das Gleichgewicht mit {wahl} um {betrag:.1f} kN nicht auf.":
        (
            "Au point {ort}, [Gleichgewicht:le] avec « {wahl} » n’est pas satisfait à {betrag:.1f}"
            " kN près."),
    (
        "Die Last {name} lässt sich mit {wahl} nicht ganz zu den Lagern tragen: {betrag:.1f} kN "
        "bleiben offen."):
        (
            "[Last:Le] {name} ne peut pas être entièrement transmise [Auflager:aux] avec "
            "« {wahl} » : {betrag:.1f} kN restent non repris."),
    "{wahl}: ein geneigter Stab trägt nur Druck.":
        "« {wahl} » : [Stab:un] inclinée ne reprend que de la compression.",
    "x und y": "x et y",
    "nur x": "x seulement",
    "nur y": "y seulement",
    (
        "Gesucht nach dem Verfahren Ground Structure ({quelle}): Knoten im Raster der Weite h = "
        "{weite:g} m, dessen Linien auch durch jedes Lager, jede Last und jede Ecke an einem "
        "waagrechten oder senkrechten Rand gehen, dazu die übrigen Ecken der Umrisse; je zwei "
        "Knoten ein möglicher Stab, wenn er ganz im Material liegt – {moeglich} Stäbe."):
        (
            "Recherché selon [Verfahren:le] Ground Structure ({quelle}) : [Knoten:des] sur une "
            "grille de pas h = {weite:g} m, dont les lignes passent aussi par chaque "
            "[Auflager:sg], chaque [Last:sg] et chaque sommet situé sur [Rand:un] horizontal ou "
            "vertical, plus les autres sommets des contours ; deux [Knoten:pl] quelconques forment"
            " [Stab:un] possible si elle se trouve entièrement dans [Material:le] – {moeglich} "
            "[Stab:pl]."),
    (
        "Aus der Form liest das Werkzeug das Fachwerk ({quelle}): ihre Mittellinien, mit Knoten, "
        "wo eine endet, sich verzweigt oder knickt, und an jedem Lager und jeder Last; dazu ist "
        "jede Ecke der Umrisse ein Knoten. Je zwei Knoten sind ein möglicher Stab, wenn er ganz im"
        " Material liegt – {moeglich} Stäbe; einer neben der Form kostet in der Optimierung bis "
        "{neben:g}-mal so viel wie in ihr. Dieselbe lineare Optimierung wie bei der Ground "
        "Structure wählt die Kräfte im Gleichgewicht mit dem kleinsten V."):
        (
            "À partir de la forme, l’outil lit [Fachwerk:le] ({quelle}) : ses lignes médianes, "
            "avec [Knoten:des] là où l’une se termine, se ramifie ou forme un coude, et à chaque "
            "[Auflager:sg] et chaque [Last:sg] ; de plus, chaque sommet des contours est "
            "[Knoten:un]. Deux [Knoten:pl] quelconques forment [Stab:un] possible si elle se "
            "trouve entièrement dans [Material:le] – {moeglich} [Stab:pl] ; une hors de la forme "
            "coûte dans l’optimisation jusqu’à {neben:g} fois plus qu’à l’intérieur. La même "
            "optimisation linéaire que pour la Ground Structure choisit les efforts en "
            "[Gleichgewicht:sg] avec le plus petit V."),
    (
        "Mit der Rasterweite {weite:g} m lägen {anzahl} Knoten in der Scheibe – mehr als "
        "{HOECHSTENS_KNOTEN} sucht das Werkzeug nicht. Auch ein gröberes Raster hilft nicht: seine"
        " Linien gehen durch jedes Lager, jede Last und jede Ecke an einem waagrechten oder "
        "senkrechten Rand, und das sind zu viele."):
        (
            "Avec le pas de grille {weite:g} m, {anzahl} [Knoten:pl] se trouveraient dans "
            "[Scheibe:le] – l’outil n’en cherche pas plus de {HOECHSTENS_KNOTEN}. Une grille plus "
            "grossière n’y change rien non plus : ses lignes passent par chaque [Auflager:sg], "
            "chaque [Last:sg] et chaque sommet situé sur [Rand:un] horizontal ou vertical, et ils "
            "sont trop nombreux."),
    (
        "Einige Stäbe unter der kleinsten Stabkraft bleiben: ohne sie trüge das Fachwerk nicht "
        "alle Lasten."):
        (
            "Certaines [Stab:pl] sous le plus petit effort de [Stab:sg] restent : sans elles, "
            "[Fachwerk:le] ne reprendrait pas toutes [Last:les]."),
}
