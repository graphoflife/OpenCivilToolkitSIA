# Die Sätze aus opencivil/fachwerkmodell/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Druck": "Compressione",
    "Ecken": "[Ecke:Pl]",
    "1: beide zählen gleich – grösser: das Fachwerk meidet Zug, kleiner: Druck":
        (
            "1: entrambe contano allo stesso modo – maggiore: [Fachwerk:il] evita la trazione, "
            "minore: la compressione"),
    "Abstand der Knoten im Raster": "Distanza tra [Knoten:i] della griglia",
    "Anteil des Materials an der Fläche der Scheibe":
        "Quota [Material:del] sulla superficie [Scheibe:del]",
    "Bei {als_ort_ort} geht das Gleichgewicht{mit} um {betrag:.1f} kN nicht auf.":
        "Nel punto {als_ort_ort} [Gleichgewicht:il]{mit} non è soddisfatto per {betrag:.1f} kN.",
    "Das Loch {l.name} liegt neben jeder Scheibe – es nimmt nichts weg.":
        "Il buco {l.name} si trova fuori da ogni [Scheibe:sg] – non toglie nulla.",
    "Das Material verteilt sich zur steifsten Form – aus ihr liest das Werkzeug ein Fachwerk":
        (
            "[Material:Il] si distribuisce secondo la forma più rigida – lo strumento ne ricava "
            "[Fachwerk:un]"),
    "Die Lager halten die Scheibe noch nicht: sie kann sich {bewegung}.":
        "[Auflager:I] non trattengono ancora [Scheibe:il]: può ancora {bewegung}.",
    (
        "Die Last {last.name} lässt sich{mit} nicht ganz zu den Lagern tragen: {betrag:.1f} kN "
        "bleiben offen."):
        (
            "[Last:Il] {last.name} non si può portare del tutto [Auflager:ai]{mit}: {betrag:.1f} "
            "kN restano non equilibrati."),
    "Fachwerk": "[Fachwerk:Sg]",
    "Fest in x und in y – ein festes Lager.": "Fisso in x e in y – [Auflager:un] fisso.",
    "Fest nur in x – in y verschieblich.": "Fisso solo in x – mobile in y.",
    "Fest nur in y – in x verschieblich, wie ein Rollenlager auf waagrechtem Grund.":
        (
            "Fisso solo in y – mobile in x, come [Auflager:un] a rulli su una superficie "
            "orizzontale."),
    "Gewicht des Zugs gegenüber dem Druck": "Peso della trazione rispetto alla compressione",
    "Ground Structure": "Ground Structure",
    "Keine Last → kein Fachwerk.": "[Last:Nessun] → [Fachwerk:nessun].",
    "Kleinste Stabkraft": "Sforzo minimo [Stab:nei]",
    "Kleinste Stabkraft, bezogen auf die grösste": "Sforzo minimo [Stab:nei], riferito al massimo",
    (
        "Knoten in einem Raster, je zwei ein möglicher Stab – eine lineare Optimierung wählt das "
        "leichteste Fachwerk"):
        (
            "[Knoten:Pl] su una griglia, ogni coppia forma [Stab:un] possibile – un’ottimizzazione"
            " lineare sceglie [Fachwerk:il] più leggera"),
    "Noch kein Lager – die Scheibe an einem Punkt halten.":
        "Ancora [Auflager:nessun] – trattenere [Scheibe:il] in un punto.",
    "Noch keine Scheibe – ihren Umriss zeichnen.":
        "Ancora [Scheibe:nessun] – disegnarne il contorno.",
    (
        "Ohne die Stäbe unter der kleinsten Stabkraft ginge das Gleichgewicht nicht auf – sie "
        "bleiben."):
        (
            "Senza [Stab:i] sotto lo sforzo minimo, [Gleichgewicht:il] non sarebbe soddisfatto – "
            "restano."),
    "Seite eines Elements": "Lato di un elemento",
    (
        "Stab {i} ist geneigt und trägt Zug, obwohl {ZUG_ACHSPARALLEL} gilt – neu suchen "
        "{IM_FENSTER}."):
        (
            "[Stab:Il] {i} è inclinata e porta trazione, benché valga {ZUG_ACHSPARALLEL} – "
            "ripetere la ricerca {IM_FENSTER}."),
    "Summe": "Somma",
    "Verfahren": "[Verfahren:Sg]",
    "Zug : Druck": "Trazione : compressione",
    "dünnere Stäbe fallen weg, dann sucht die Optimierung das Gleichgewicht neu":
        (
            "[Stab:i] più sottili vengono eliminate, poi l’ottimizzazione cerca di nuovo "
            "[Gleichgewicht:il]"),
    (
        "feiner gibt eine klarere Form und rechnet länger – mehr als {HOECHSTENS_ELEMENTE} "
        "Elemente rechnet das Werkzeug nicht"):
        (
            "più fine dà una forma più netta e richiede più tempo – lo strumento non calcola più "
            "di {HOECHSTENS_ELEMENTE} elementi"),
    (
        "feiner sucht genauer und länger – mehr als {HOECHSTENS_KNOTEN} Knoten sucht das Werkzeug "
        "nicht"):
        (
            "più fine cerca con più precisione e più a lungo – lo strumento non cerca con più di "
            "{HOECHSTENS_KNOTEN} [Knoten:pl]"),
    "hält": "trattiene",
    "so viel der Scheibe bekommt die Form – weniger gibt schlankere Stäbe":
        "la quota [Scheibe:del] attribuita alla forma – meno dà [Stab:pl] più snelle",
    "um das Lager {an} drehen": "ruotare attorno [Auflager:al] {an}",
    "um den Punkt {als_ort_pol} drehen": "ruotare attorno al punto {als_ort_pol}",
    "über {HOECHSTENS_KNOTEN}": "oltre {HOECHSTENS_KNOTEN}",
    (
        "Geneigte Stäbe tragen nur Druck – den Zug nehmen waagrechte und senkrechte Stäbe auf, wie"
        " eine Bewehrung in x und y"):
        (
            "[Stab:I] inclinate portano solo compressione – la trazione è assorbita da [Stab:pl] "
            "orizzontali e verticali, come [Bewehrung:un] in x e y"),
    (
        "Das Fachwerk gehört zu einem früheren Stand: Scheibe, Lager, Lasten oder Verfahren haben "
        "sich seither geändert – neu suchen {IM_FENSTER}."):
        (
            "[Fachwerk:Il] appartiene a uno stato precedente: [Scheibe:il], gli [Lager:pl], i "
            "[Last:pl] o [Verfahren:il] sono cambiati da allora – ripetere la ricerca "
            "{IM_FENSTER}."),
    "Das gespeicherte Fachwerk lässt sich nicht lesen – neu suchen {IM_FENSTER}.":
        "[Fachwerk:Il] salvata non è leggibile – ripetere la ricerca {IM_FENSTER}.",
    "Noch kein Fachwerk gesucht – {IM_FENSTER}.":
        "Nessuna ricerca [Fachwerk:del] finora – {IM_FENSTER}.",
    "im Fenster «Verfahren» mit «Fachwerk suchen»":
        "nella finestra «[Verfahren:Sg]» con «Cerca [Fachwerk:sg]»",
    "Fachwerkmodell: {name}": "[Fachwerkmodell:Sg]: {name}",
}
