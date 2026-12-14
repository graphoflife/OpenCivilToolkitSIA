# Die Sätze aus web/js/decke*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Anlegen unter «Lastfälle».": "Da creare in «[Lastfall:Pl]».",
    "Aufteilung": "Ripartizione",
    "Bereich {lx} × {ly} m": "Area {lx} × {ly} m",
    "Bänder": "Fasce",
    (
        "Bänder legt die Rechnung selbst: durch jede Stütze und an freien Rändern und Lochrändern "
        "– fein gestrichelt im Grundriss."):
        (
            "[Berechnung:Il] pone da sé le fasce: attraverso ogni [Stütze:sg] e lungo i [Rand:pl] "
            "liberi e i [Rand:pl] [Aussparung:dei] – a tratteggio fine [Grundriss:nel]."),
    "Bänder {breite} m": "Fasce {breite} m",
    "Den Verlauf längs eines Linienlagers zeigt das Bild «Lager» unter «Diagramme».":
        (
            "L’andamento lungo [Auflager:un] lineare è mostrato dal grafico «[Auflager:Pl]» in "
            "«[Diagramm:Pl]»."),
    (
        "Die Lager tragen die ganze Last ausser dem, was neben den Platten liegt oder auf einem "
        "Streifen, der nicht trägt."):
        (
            "[Auflager:I] portano tutto [Last:il] tranne ciò che si trova fuori [Platte:dai] o su "
            "una striscia che non porta."),
    (
        "Die Lager tragen die ganze Last ausser dem, was neben den Platten liegt oder auf einem "
        "Teil, der sich frei bewegen könnte."):
        (
            "[Auflager:I] portano tutto [Last:il] tranne ciò che si trova fuori [Platte:dai] o su "
            "una parte che potrebbe muoversi liberamente."),
    (
        "Die Platte rechnet linear elastisch und ungerissen, mit E_cm und ν_c ihres Betons. Eine "
        "Stütze hält sie als Punkt, ein Träger ist ein Balken in ihr."):
        (
            "[Platte:Il] è calcolata lineare elastica e non fessurata, con E_cm e ν_c del suo "
            "[Beton:sg]. [Stütze:Un] la trattiene come un punto, [Träger:un] è [Balken:un] al suo "
            "interno."),
    "Die Zonen zählen nur in der Streifenmethode.":
        "Le zone contano solo [Verfahren:nel] delle strisce.",
    "Dieser Anteil der Last geht in Richtung 1, der Rest in Richtung 2":
        "Questa quota [Last:del] va in direzione 1, il resto in direzione 2",
    "Ergebnisse": "[Ergebnis:Pl]",
    "FEM · Netz {weite} m": "FEM · mesh {weite} m",
    "FEM: die Platte linear elastisch, D = E_cm · h³ / (12 · (1 − ν_c²))":
        "FEM: [Platte:il] lineare elastica, D = E_cm · h³ / (12 · (1 − ν_c²))",
    "Farben": "Colori",
    "Feldstreifen": "Strisce di [Feld:sg]",
    "Gestrichelt die Stützenbereiche: über sie geben die Streifen ihre Last an die Stützen ab.":
        (
            "Tratteggiate le aree [Stütze:dei]: attraverso di esse le strisce trasmettono il loro "
            "[Last:sg] [Stütze:ai]."),
    "In einer Zone gilt ihr eigener Anteil – gezeichnet im Fenster mit «Zone».":
        "In una zona vale la sua quota – disegnata nella finestra con «Zona».",
    "Je Platte die Dichte des Stahlbetons mal g = 10 m/s² mal ihre Dicke":
        "Per ogni [Platte:sg], la densità [Stahlbeton:del] per g = 10 m/s² per il suo spessore",
    "Lastaufteilung": "Ripartizione [Last:dei]",
    "Lasten und Lagerkräfte": "[Last:Pl] e [Auflagerkraft:pl]",
    "Meldungen zu den Fällen": "Messaggi sui casi",
    (
        "Moment und Querkraft eines Trägers über seine ganze Breite, in kNm und kN – sein Balken "
        "und die Platte über seine Breite b zusammen"):
        (
            "[Moment:Il] e [Querkraft:il] di [Träger:un] su tutta la sua larghezza, in kNm e kN – "
            "la sua [Balken:sg] e [Platte:il] sulla sua larghezza b insieme"),
    (
        "Moment und Querkraft eines Trägers über seine ganze Breite, in kNm und kN – wie er als "
        "Durchlaufträger gerechnet ist, auf seinen Lagern"):
        (
            "[Moment:Il] e [Querkraft:il] di [Träger:un] su tutta la sua larghezza, in kNm e kN – "
            "come calcolati per [Durchlaufträger:un] sui suoi [Auflager:pl]"),
    "Netz": "Mesh",
    "Noch keine Platte.": "Ancora [Platte:nessun].",
    "Q = {q} kN über {lx} × {ly} m": "Q = {q} kN su {lx} × {ly} m",
    "Richtungen automatisch": "Direzioni automatiche",
    "Richtungen von Hand": "Direzioni a mano",
    "Richtungen {r1}°, {r2}° automatisch": "Direzioni {r1}°, {r2}° automatiche",
    "Richtungen {r1}°, {r2}° von Hand": "Direzioni {r1}°, {r2}° a mano",
    "So breit sind die Bänder, die die Rechnung an offenen Rändern und über Stützen legt":
        (
            "Larghezza delle fasce che [Berechnung:il] pone lungo i [Rand:pl] aperti e sopra i "
            "[Stütze:pl]"),
    "So breit sind die Streifen höchstens – schmaler, wo eine Ecke oder ein Lager sie teilt":
        "Larghezza massima delle strisce – più strette dove [Ecke:un] o [Auflager:un] le divide",
    (
        "So weit liegen die Knoten des Netzes höchstens auseinander – feiner rechnet genauer und "
        "länger"):
        (
            "Distanza massima tra [Knoten:i] della mesh – più fine calcola con più precisione e "
            "più a lungo"),
    "Streifen": "Strisce",
    "Streifenmethode · {breite} m": "[Verfahren:Sg] delle strisce · {breite} m",
    (
        "Streifenmethode: jede Last in Streifen zweier Richtungen; die Streifen tragen ohne "
        "Drillmoment, schiefe Richtungen geben in x, y ein m_xy"):
        (
            "[Verfahren:Sg] delle strisce: ogni [Last:sg] in strisce di due direzioni; le strisce "
            "portano senza [Torsionsmoment:sg], direzioni oblique danno un m_xy in x, y"),
    "Stufe {stufe}": "Livello {stufe}",
    "Träger {name}": "[Träger:Sg] {name}",
    "Wie die Decke gerechnet wird": "Come viene calcolato [Decke:il]",
    "Wie die Last ausserhalb der Zonen auf die zwei Richtungen geht":
        "Come [Last:il] fuori dalle zone si ripartisce sulle due direzioni",
    "Wo": "Dove",
    "Zeichnen im Fenster mit «Platte».": "Da disegnare nella finestra con «[Platte:Sg]».",
    "an einem Knoten, b_x × b_y; die Streifen geben ihre Last über den Stützenbereich ab":
        (
            "in [Knoten:un], b_x × b_y; le strisce trasmettono il loro [Last:sg] attraverso l’area"
            " [Stütze:del]"),
    "an einem Knoten: sie hält die Platte dort als Punkt":
        "in [Knoten:un]: vi trattiene [Platte:il] come un punto",
    "automatisch": "automatico",
    "das Drillmoment je Meter": "[Torsionsmoment:il] per metro",
    "das Drillmoment je Meter: nur, wo ein Streifen schief zu x und y trägt":
        "[Torsionsmoment:il] per metro: solo dove una striscia porta obliqua rispetto a x e y",
    (
        "der grösste und der kleinste Wert, mit Punkt an seiner Stelle; über einer Zelle der Wert "
        "in ihrer Mitte"):
        (
            "il valore massimo e il minimo, con un punto nella sua posizione; su una cella il "
            "valore al suo centro"),
    "die Durchbiegung in mm, positiv nach unten – nur in der FEM":
        "[Durchbiegung:il] in mm, positiva verso il basso – solo nella FEM",
    "die Momente je Meter in x und y, positiv mit Zug unten":
        "[Moment:i] per metro in x e y, positivi con trazione in basso",
    (
        "die Momente je Meter in x und y, positiv mit Zug unten – bei schiefen Streifen aus m_η "
        "umgerechnet"):
        (
            "[Moment:i] per metro in x e y, positivi con trazione in basso – per strisce oblique "
            "convertiti da m_η"),
    "die Platte mit finiten Elementen, wie sie sich elastisch verformt – auch die Durchbiegung":
        (
            "[Platte:il] con elementi finiti, come si deforma elasticamente – anche "
            "[Durchbiegung:il]"),
    "die Querkräfte je Meter und die Hauptquerkraft v_0 = √(v_x² + v_y²)":
        "[Querkraft:i] per metro e [Querkraft:il] principale v_0 = √(v_x² + v_y²)",
    (
        "die erforderlichen Biegewiderstände je Meter nach der linearisierten Fliessbedingung, SIA"
        " 262:2025, 4.3.2.6, (34): unten m_x + |m_xy|, oben −m_x + |m_xy|, in y ebenso – null, wo "
        "keiner nötig ist"):
        (
            "[Biegewiderstand:i] richieste per metro secondo la condizione di snervamento "
            "linearizzata, SIA 262:2025, 4.3.2.6, (34): in basso m_x + |m_xy|, in alto −m_x + "
            "|m_xy|, lo stesso in y – nulle dove non serve"),
    (
        "die erforderlichen Biegewiderstände je Meter nach der linearisierten Fliessbedingung, SIA"
        " 262:2025, 4.3.2.6, (34): unten m_x + |m_xy|, oben −m_x + |m_xy|, in y ebenso – null, wo "
        "keiner nötig ist; ohne die Lastverteilelemente über Stützen und Einzellasten, die im "
        "Bericht stehen"):
        (
            "[Biegewiderstand:i] richieste per metro secondo la condizione di snervamento "
            "linearizzata, SIA 262:2025, 4.3.2.6, (34): in basso m_x + |m_xy|, in alto −m_x + "
            "|m_xy|, lo stesso in y – nulle dove non serve; senza gli elementi di ripartizione "
            "[Last:dei] sopra i [Stütze:pl] e i [Einzellast:pl], che figurano [Bericht:nel]"),
    "dort geht ihr Anteil der Last in Richtung 1, der Rest in Richtung 2":
        "lì la sua quota [Last:del] va in direzione 1, il resto in direzione 2",
    "ein Balken in der Platte: b × (h + h_T) ohne den Teil der Platte, ohne Drillsteifigkeit":
        (
            "[Balken:un] nella [Platte:sg]: b × (h + h_T) senza la parte della [Platte:sg], senza "
            "[Steifigkeit:sg] torsionale"),
    (
        "ein Umriss mit Dicke und Beton – E_cm und Gewicht vom Beton, mit g = 10 m/s²; ihre "
        "Streifen tragen in Richtung 1 und 2, in Grad gegen x"):
        (
            "un contorno con spessore e [Beton:sg] – E_cm e peso dal [Beton:sg], con g = 10 m/s²; "
            "le sue strisce portano nelle direzioni 1 e 2, in gradi rispetto a x"),
    "ein Umriss mit Dicke und Beton – E_cm, ν_c und Gewicht vom Beton, mit g = 10 m/s²":
        (
            "un contorno con spessore e [Beton:sg] – E_cm, ν_c e peso dal [Beton:sg], con g = 10 "
            "m/s²"),
    (
        "ein Unterzug oder ein Überzug, h_T über oder unter die Platte: die FEM rechnet ihn als "
        "Balken in der Platte. Sein M und V unter «Ergebnisse», aus Balken und Platte über seine "
        "Breite b"):
        (
            "[Träger:un] ribassata o estradossata, h_T sotto o sopra [Platte:il]: la FEM la "
            "calcola come [Balken:un] nella [Platte:sg]. I suoi M e V in «[Ergebnis:Pl]», dalla "
            "[Balken:sg] e dalla [Platte:sg] sulla sua larghezza b"),
    (
        "ein Unterzug oder ein Überzug: die Streifenmethode rechnet ihn als starken Streifen der "
        "Breite b in der Platte – er liegt auf Lagern, Stützen und Trägern höherer Stufe. Sein M "
        "und V unter «Ergebnisse»"):
        (
            "[Träger:un] ribassata o estradossata: [Verfahren:il] delle strisce la calcola come "
            "una striscia forte di larghezza b nella [Platte:sg] – appoggia su [Auflager:pl], "
            "[Stütze:pl] e [Träger:pl] di livello superiore. I suoi M e V in «[Ergebnis:Pl]»"),
    (
        "eine Linie, längs der ein Ergebnisbild die Schnittkraft wie an einem Balken zeigt – er "
        "rechnet nicht mit"):
        (
            "una linea lungo la quale un grafico [Ergebnis:dei] mostra [Schnittgrösse:il] come su "
            "[Balken:un] – non entra [Berechnung:nel]"),
    (
        "eine Wand oder ein Rand: vertikal gehalten, eingespannt oder beides – eingespannt allein "
        "wie eine Symmetrieachse"):
        (
            "[Wand:un] o [Rand:un]: trattenuto verticalmente, incastrato o entrambi – solo "
            "incastrato come [Achse:un] di simmetria"),
    "fest": "fissa",
    "ganze Platte": "[Platte:sg] intera",
    "gehen beidem vor: dort gilt ihr Anteil – zu zeichnen im Fenster mit «Zone»":
        "prevalgono su entrambi: lì vale la loro quota – da disegnare nella finestra con «Zona»",
    "halten die Platte als Punkt: über ihnen wachsen die Momente mit feinerem Netz ohne Grenze":
        (
            "trattengono [Platte:il] come un punto: sopra di essi [Moment:i] crescono senza limite"
            " con una mesh più fine"),
    "hält nichts": "non trattiene nulla",
    (
        "höchstens so breit; geteilt wird zudem an jeder Ecke, jedem Rand eines Trägers und "
        "Stützenbereichs und jedem Ende eines Linienlagers"):
        (
            "al massimo così larga; si divide inoltre a ogni [Ecke:sg], a ogni [Rand:sg] di "
            "[Träger:un] o di un’area [Stütze:del] e a ogni estremità di [Auflager:un] lineare"),
    (
        "in jeder Zelle ein Verlauf – längs eines Streifens glatt, quer springen die Werte an den "
        "Grenzen der Streifen, weil jeder seinen Teil der Last trägt"):
        (
            "in ogni cella un andamento – continuo lungo una striscia, trasversalmente i valori "
            "saltano ai limiti delle strisce, perché ognuna porta la sua parte [Last:del]"),
    (
        "je Linienlager der Verlauf seiner Kraft über die Länge; darunter je Lager die Summe, "
        "eingespannt auch sein Moment, negativ, wo es oben zieht"):
        (
            "per ogni [Auflager:sg] lineare l’andamento della sua forza lungo la lunghezza; sotto,"
            " per ogni [Auflager:sg] la somma, se incastrato anche il suo [Moment:sg], negativo "
            "dove tira in alto"),
    (
        "je Stelle die Richtung, die Lager hat – trägt keine, fällt die Last dort aus; tragen "
        "beide, nahe einem Rand (ein Viertel der kürzeren Spannweite) zu ihm, in den Ecken je zur "
        "Hälfte, sonst mehr in die kürzere Spannweite – je ungleicher die Spannweiten, desto mehr;"
        " Folie 31, verallgemeinert nach Vorgabe"):
        (
            "in ogni punto la direzione che ha [Auflager:pl] – se nessuna porta, [Last:il] lì si "
            "perde; se portano entrambe, vicino a [Rand:un] (un quarto della [Spannweite:sg] più "
            "corta) verso di esso, [Ecke:nei] metà ciascuna, altrimenti di più nella "
            "[Spannweite:sg] più corta – più le [Spannweite:pl] sono diverse, tanto di più; lucido"
            " 31, generalizzato per impostazione"),
    "jede Last in Streifen zweier Richtungen – ein Gleichgewicht für die Tragsicherheit":
        "ogni [Last:sg] in strisce di due direzioni – [Gleichgewicht:un] per [Tragsicherheit:il]",
    "kein Beton": "[Beton:nessun]",
    "kein Lastfall": "[Lastfall:nessun]",
    (
        "linear elastisch und ungerissen, mit E_cm und ν_c ihres Betons; Dreiecke nach Kirchhoff "
        "(DKT) – umgelagert wird nichts"):
        (
            "lineare elastica e non fessurata, con E_cm e ν_c del suo [Beton:sg]; triangoli di "
            "Kirchhoff (DKT) – nulla viene ridistribuito"),
    "längs Schnitt {name}": "lungo [Schnitt:il] {name}",
    "neben den Platten": "fuori [Platte:dai]",
    "nicht getragen": "non portato",
    (
        "nur bei «automatisch»: die Rechnung legt sie selbst – durch jede Stütze, von Lager zu "
        "Lager, und an freien Rändern und Lochrändern, wo die Streifen quer dazu schon ein Lager "
        "haben. Ein Band liegt auf zwei Lagern oder mehr; ein eigener Träger oder eine Wand längs "
        "ersetzt es. Im Grundriss fein gestrichelt, nach Vorgabe"):
        (
            "solo con «automatico»: [Berechnung:il] le pone da sé – attraverso ogni [Stütze:sg], "
            "da [Auflager:sg] ad [Auflager:sg], e lungo i [Rand:pl] liberi e i [Rand:pl] "
            "[Aussparung:dei] dove le strisce trasversali hanno già [Auflager:un]. Una fascia "
            "appoggia su due [Auflager:pl] o più; [Träger:un] propria o [Wand:un] lungo di essa la"
            " sostituisce. A tratteggio fine [Grundriss:nel], per impostazione"),
    (
        "so weit liegen die Knoten des Netzes höchstens auseinander – feiner rechnet genauer, aber"
        " länger; mehr als 3000 Knoten rechnet sie nicht"):
        (
            "distanza massima tra [Knoten:i] della mesh – più fine calcola con più precisione, ma "
            "più a lungo; oltre 3000 [Knoten:pl] non calcola"),
    "vertikal": "verticale",
    "vertikal, eingespannt": "verticale, incastrato",
    "x nach rechts, y nach oben, in m; Dicken und Stützen in mm":
        "x verso destra, y verso l’alto, in m; spessori e [Stütze:pl] in mm",
    "x nach rechts, y nach oben, m": "x verso destra, y verso l’alto, m",
    "zählen nur in der Streifenmethode": "contano solo [Verfahren:nel] delle strisce",
    "zählt nur in der Streifenmethode": "conta solo [Verfahren:nel] delle strisce",
    "{knoten} Knoten, {dreiecke} Dreiecke, höchstens {weite} m auseinander.":
        "{knoten} [Knoten:pl], {dreiecke} triangoli, al massimo a {weite} m di distanza.",
    (
        "Über die ganze Platte, längs eines Schnitts – zu zeichnen im Fenster mit «Schnitt» – oder"
        " in einem Träger: M und V über seine ganze Breite"):
        (
            "Su tutta [Platte:il], lungo [Schnitt:un] – da disegnare nella finestra con "
            "«[Schnitt:Sg]» – o in [Träger:un]: M e V su tutta la sua larghezza"),
    (
        "über die ganze Platte, längs eines Schnitts oder in einem Träger – längs wie an einem "
        "Balken, positive Werte unten, die Stelle s ab seinem Anfang. Ein Schnitt zeigt die Lager,"
        " die er kreuzt, und die Träger und Bänder, durch die er läuft, als Fläche"):
        (
            "su tutta [Platte:il], lungo [Schnitt:un] o in [Träger:un] – lungo come su "
            "[Balken:un], valori positivi in basso, la posizione s dal suo inizio. [Schnitt:Un] "
            "mostra [Auflager:i] che attraversa, e le [Träger:pl] e le fasce che percorre, come "
            "superficie"),
    (
        "über jedem Dreieck des Netzes linear zwischen den Werten an seinen Ecken – an einem "
        "Knoten gemittelt über die Dreiecke um ihn, ausser über Lager, Träger und Linienlasten "
        "hinweg"):
        (
            "su ogni triangolo della mesh lineare tra i valori ai suoi [Ecke:pl] – in [Knoten:un] "
            "mediato sui triangoli attorno, tranne attraverso [Auflager:pl], [Träger:pl] e "
            "[Linienlast:pl]"),
    "überall derselbe Anteil in Richtung 1": "ovunque la stessa quota in direzione 1",
}
