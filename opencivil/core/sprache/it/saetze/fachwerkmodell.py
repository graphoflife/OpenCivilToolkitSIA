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
    "Das Loch {l.name} liegt neben jeder Scheibe – es nimmt nichts weg.":
        "Il buco {l.name} si trova fuori da ogni [Scheibe:sg] – non toglie nulla.",
    "Das Material verteilt sich zur steifsten Form – aus ihr liest das Werkzeug ein Fachwerk":
        (
            "[Material:Il] si distribuisce secondo la forma più rigida – lo strumento ne ricava "
            "[Fachwerk:un]"),
    "Die Lager halten die Scheibe noch nicht: sie kann sich {bewegung}.":
        "[Auflager:I] non trattengono ancora [Scheibe:il]: può ancora {bewegung}.",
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
    "Bei {ort} geht das Gleichgewicht mit {wahl} um {betrag:.1f} kN nicht auf.":
        "Nel punto {ort} [Gleichgewicht:il] con «{wahl}» non è soddisfatto per {betrag:.1f} kN.",
    "Bei {ort} geht das Gleichgewicht um {betrag:.1f} kN nicht auf.":
        "Nel punto {ort} [Gleichgewicht:il] non è soddisfatto per {betrag:.1f} kN.",
    (
        "Danach fallen die Stäbe unter {anteil:g} % der grössten Kraft weg, und das Gleichgewicht "
        "wird ohne sie neu gesucht; zwei Stäbe in einer Flucht durch einen Knoten ohne Last und "
        "Lager werden einer."):
        (
            "Poi [Stab:i] sotto il {anteil:g} % della forza massima vengono tolte, e "
            "[Gleichgewicht:il] viene cercato di nuovo senza di esse; due [Stab:pl] allineate "
            "attraverso [Knoten:un] senza [Last:sg] né [Auflager:sg] diventano una sola."),
    "Das Lager {name} liegt bei {ort} neben der Scheibe.":
        "[Auflager:Il] {name} si trova nel punto {ort}, fuori [Scheibe:dal].",
    "Das Lager {name} liegt im Loch {loch}.": "[Auflager:Il] {name} si trova nel buco {loch}.",
    "Die Last {name} liegt bei {ort} neben der Scheibe.":
        "[Last:Il] {name} si trova nel punto {ort}, fuori [Scheibe:dal].",
    "Die Last {name} liegt im Loch {loch}.": "[Last:Il] {name} si trova nel buco {loch}.",
    (
        "Die Form wurde nach Schritt {n} angehalten: das Fachwerk aus ihr trägt die Lasten, sie "
        "ist aber womöglich noch nicht die steifste."):
        (
            "La forma è stata fermata dopo il passo {n}: [Fachwerk:il] che ne deriva porta "
            "[Last:i], ma la forma forse non è ancora la più rigida."),
    (
        "Die Last {name} lässt sich mit {wahl} nicht ganz zu den Lagern tragen: {betrag:.1f} kN "
        "bleiben offen."):
        (
            "[Last:Il] {name} non si può portare del tutto [Auflager:ai] con «{wahl}»: "
            "{betrag:.1f} kN restano non equilibrati."),
    "Die Last {name} lässt sich nicht ganz zu den Lagern tragen: {betrag:.1f} kN bleiben offen.":
        (
            "[Last:Il] {name} non si può portare del tutto [Auflager:ai]: {betrag:.1f} kN restano "
            "non equilibrati."),
    (
        "Die Suche wurde nach Runde {n} angehalten: das Fachwerk trägt die Lasten, ist aber "
        "womöglich nicht das leichteste."):
        (
            "La ricerca è stata fermata dopo il giro {n}: [Fachwerk:il] porta [Last:i], ma forse "
            "non è la più leggera."),
    (
        "Ein Fachwerkmodell der Scheibe: Druckstreben und Zugglieder tragen die Lasten im "
        "Gleichgewicht zu den Lagern. Ohne Material und ohne Dicke – Fachwerk und Kräfte hängen "
        "nur von Form, Lagern und Lasten ab; bemessen wird hier nichts."):
        (
            "[Fachwerkmodell:Un] [Scheibe:del]: [Druckstrebe:pl] e correnti tesi portano [Last:i] "
            "in [Gleichgewicht:sg] [Auflager:ai]. Senza [Material:sg] e senza spessore – "
            "[Fachwerk:il] e le forze dipendono solo da forma, [Auflager:pl] e [Last:pl]; qui non "
            "si dimensiona nulla."),
    (
        "Eine lineare Optimierung wählt die Kräfte im Gleichgewicht mit dem kleinsten V; Runde um "
        "Runde kommen die Stäbe dazu, die V noch senken – angehalten nach Runde {n}, mit "
        "{im_modell} Stäben im Modell."):
        (
            "Un’ottimizzazione lineare sceglie le forze in [Gleichgewicht:sg] con il V minimo; "
            "giro dopo giro si aggiungono [Stab:i] che abbassano ancora V – fermata dopo il giro "
            "{n}, con {im_modell} [Stab:pl] considerate."),
    (
        "Eine lineare Optimierung wählt die Kräfte im Gleichgewicht mit dem kleinsten V; Runde um "
        "Runde kommen die Stäbe dazu, die V noch senken – nach Runde {n} kam keiner mehr dazu, mit"
        " {im_modell} Stäben im Modell."):
        (
            "Un’ottimizzazione lineare sceglie le forze in [Gleichgewicht:sg] con il V minimo; "
            "giro dopo giro si aggiungono [Stab:i] che abbassano ancora V – dopo il giro {n} non "
            "se n’è aggiunta più nessuna, con {im_modell} [Stab:pl] considerate."),
    (
        "Gesucht nach dem Verfahren SIMP ({quelle}): die Scheibe in {elemente} quadratische "
        "Elemente der Seite h = {weite:g} m geteilt, jedes mit einer Dichte zwischen 0 und 1, "
        "gemittelt über die Nachbarn bis {filter:g} h. Die Steifigkeit eines Elements wächst mit "
        "der {potenz:g}. Potenz seiner Dichte; so lohnt sich halbes Material nicht."):
        (
            "Cercato con [Verfahren:il] SIMP ({quelle}): [Scheibe:il] divisa in {elemente} "
            "elementi quadrati di lato h = {weite:g} m, ciascuno con una densità tra 0 e 1, "
            "mediata sui vicini fino a {filter:g} h. [Steifigkeit:Il] di un elemento cresce con la"
            " potenza {potenz:g} della sua densità; così mezzo [Material:sg] non conviene."),
    (
        "Kein Stab trägt: die Lasten lassen sich so nicht zu den Lagern tragen – welche offen "
        "bleiben, sagen die Meldungen."):
        (
            "[Stab:Nessun] porta: [Last:i] non si possono portare così [Auflager:ai] – i messaggi "
            "dicono quali restano aperti."),
    (
        "Mit der Netzweite {weite:g} m hängt ein Teil der Scheibe an keinem Lager – er könnte sich"
        " frei bewegen."):
        (
            "Con la dimensione della maglia di {weite:g} m, una parte [Scheibe:del] non è legata "
            "a [Auflager:nessun] – potrebbe muoversi liberamente."),
    (
        "Mit der Netzweite {weite:g} m liegt kein Element in der Scheibe – bitte eine kleinere "
        "wählen."):
        (
            "Con la dimensione della maglia di {weite:g} m nessun elemento si trova [Scheibe:nel] "
            "– sceglierne una più piccola."),
    (
        "Mit der Netzweite {weite:g} m lägen {anzahl} Elemente in der Scheibe – mehr als "
        "{HOECHSTENS_ELEMENTE} rechnet das Werkzeug nicht. Bitte die Netzweite mindestens "
        "{passt:g} m wählen."):
        (
            "Con la dimensione della maglia di {weite:g} m, {anzahl} elementi si troverebbero "
            "[Scheibe:nel] – lo strumento non ne tratta più di {HOECHSTENS_ELEMENTE}. Scegliere "
            "una dimensione della maglia di almeno {passt:g} m."),
    (
        "Mit der Rasterweite {weite:g} m lägen {anzahl} Knoten in der Scheibe – mehr als "
        "{HOECHSTENS_KNOTEN} sucht das Werkzeug nicht. Bitte die Rasterweite mindestens {passt:g} "
        "m wählen."):
        (
            "Con il passo della griglia di {weite:g} m, {anzahl} [Knoten:pl] si troverebbero "
            "[Scheibe:nel] – lo strumento non ne cerca più di {HOECHSTENS_KNOTEN}. Scegliere un "
            "passo della griglia di almeno {passt:g} m."),
    "Nachgerechnet: an jedem Knoten heben sich Stabkräfte, Lasten und Lagerkräfte auf.":
        (
            "Verificato: in ogni [Knoten:sg] le forze [Stab:dei], [Last:i] e [Auflagerkraft:i] si "
            "annullano."),
    (
        "Schritt um Schritt verteilen sich {anteil:g} % der Fläche so, dass die Scheibe unter den "
        "Lasten am steifsten ist – angehalten nach Schritt {n}."):
        (
            "Passo dopo passo, il {anteil:g} % della superficie si distribuisce in modo che "
            "[Scheibe:il] sia la più rigida sotto [Last:i] – fermato dopo il passo {n}."),
    (
        "Schritt um Schritt verteilen sich {anteil:g} % der Fläche so, dass die Scheibe unter den "
        "Lasten am steifsten ist – nach {n} Schritten änderte sich keine Dichte mehr um {genug:g}."):
        (
            "Passo dopo passo, il {anteil:g} % della superficie si distribuisce in modo che "
            "[Scheibe:il] sia la più rigida sotto [Last:i] – dopo {n} passi nessuna densità è più "
            "cambiata di {genug:g}."),
    (
        "Schritt um Schritt verteilen sich {anteil:g} % der Fläche so, dass die Scheibe unter den "
        "Lasten am steifsten ist – nach {n} Schritten, so vielen wie höchstens."):
        (
            "Passo dopo passo, il {anteil:g} % della superficie si distribuisce in modo che "
            "[Scheibe:il] sia la più rigida sotto [Last:i] – dopo {n} passi, il numero massimo."),
    "Stäbe – {n}, nach der Grösse ihrer Kraft":
        "[Stab:Pl] – {n}, secondo la grandezza della loro forza",
    "Ziel der Form": "Obiettivo della forma",
    "Ziel der Optimierung": "Obiettivo dell’ottimizzazione",
    "Ziel des Fachwerks": "Obiettivo [Fachwerk:del]",
    "in x verschieben": "traslare in x",
    "in y verschieben": "traslare in y",
    "schräg verschieben, in Richtung {richtung}": "traslare in obliquo, in direzione {richtung}",
    "verschieben und drehen": "traslare e ruotare",
    "weit über {HOECHSTENS_ELEMENTE}": "ben oltre {HOECHSTENS_ELEMENTE}",
    "weit über {HOECHSTENS_KNOTEN}": "ben oltre {HOECHSTENS_KNOTEN}",
    "{wahl}: ein geneigter Stab trägt nur Druck.":
        "«{wahl}»: [Stab:un] inclinata porta solo compressione.",
    "x und y": "x e y",
    "nur x": "solo x",
    "nur y": "solo y",
    (
        "Gesucht nach dem Verfahren Ground Structure ({quelle}): Knoten im Raster der Weite h = "
        "{weite:g} m, dessen Linien auch durch jedes Lager, jede Last und jede Ecke an einem "
        "waagrechten oder senkrechten Rand gehen, dazu die übrigen Ecken der Umrisse; je zwei "
        "Knoten ein möglicher Stab, wenn er ganz im Material liegt – {moeglich} Stäbe."):
        (
            "Cercato con [Verfahren:il] Ground Structure ({quelle}): [Knoten:pl] in una griglia di"
            " passo h = {weite:g} m, le cui linee passano anche per ogni [Auflager:sg], ogni "
            "[Last:sg] e ogni vertice su [Rand:un] orizzontale o verticale, più gli altri vertici "
            "dei contorni; ogni coppia di [Knoten:pl] è [Stab:un] possibile se giace interamente "
            "[Material:nel] – {moeglich} [Stab:pl]."),
    (
        "Aus der Form liest das Werkzeug das Fachwerk ({quelle}): ihre Mittellinien, mit Knoten, "
        "wo eine endet, sich verzweigt oder knickt, und an jedem Lager und jeder Last; dazu ist "
        "jede Ecke der Umrisse ein Knoten. Je zwei Knoten sind ein möglicher Stab, wenn er ganz im"
        " Material liegt – {moeglich} Stäbe; einer neben der Form kostet in der Optimierung bis "
        "{neben:g}-mal so viel wie in ihr. Dieselbe lineare Optimierung wie bei der Ground "
        "Structure wählt die Kräfte im Gleichgewicht mit dem kleinsten V."):
        (
            "Dalla forma lo strumento legge [Fachwerk:il] ({quelle}): le sue linee mediane, con "
            "[Knoten:pl] dove una termina, si dirama o fa un gomito, e in ogni [Auflager:sg] e "
            "ogni [Last:sg]; inoltre ogni vertice dei contorni è [Knoten:un]. Ogni coppia di "
            "[Knoten:pl] è [Stab:un] possibile se giace interamente [Material:nel] – {moeglich} "
            "[Stab:pl]; una fuori dalla forma nell’ottimizzazione costa fino al fattore {neben:g} "
            "rispetto a una al suo interno. La stessa ottimizzazione lineare della Ground "
            "Structure sceglie le forze in [Gleichgewicht:sg] con il V minimo."),
    (
        "Mit der Rasterweite {weite:g} m lägen {anzahl} Knoten in der Scheibe – mehr als "
        "{HOECHSTENS_KNOTEN} sucht das Werkzeug nicht. Auch ein gröberes Raster hilft nicht: seine"
        " Linien gehen durch jedes Lager, jede Last und jede Ecke an einem waagrechten oder "
        "senkrechten Rand, und das sind zu viele."):
        (
            "Con il passo della griglia di {weite:g} m, {anzahl} [Knoten:pl] si troverebbero "
            "[Scheibe:nel] – lo strumento non ne cerca più di {HOECHSTENS_KNOTEN}. Nemmeno una "
            "griglia più grossolana aiuta: le sue linee passano per ogni [Auflager:sg], ogni "
            "[Last:sg] e ogni vertice su [Rand:un] orizzontale o verticale, e sono troppi."),
    (
        "Einige Stäbe unter der kleinsten Stabkraft bleiben: ohne sie trüge das Fachwerk nicht "
        "alle Lasten."):
        (
            "Alcune [Stab:pl] sotto lo sforzo minimo restano: senza di esse, [Fachwerk:il] non "
            "porterebbe tutti [Last:i]."),
}
