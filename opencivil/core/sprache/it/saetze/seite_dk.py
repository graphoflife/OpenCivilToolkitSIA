# Die Sätze aus web/js/dk*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Anlegen unter «Ergebnisse» mit «+ Diagramm».":
        "Da creare in «[Ergebnis:Pl]» con «+ [Diagramm:Sg]».",
    "Auf der ganzen Platte {name}: {wert}": "Su tutta [Platte:il] {name}: {wert}",
    "Band {name} {art}: b = {b} m – von der Rechnung gelegt":
        "Fascia {name} {art}: b = {b} m – posta [Berechnung:dal]",
    "Bild wird gerechnet …": "[Berechnung:Sg] del grafico …",
    "Dem Schnitt {name} fehlt ein Knoten.": "Manca [Knoten:un] [Schnitt:al] {name}.",
    "Dem Träger {name} fehlt ein Knoten.": "Manca [Knoten:un] [Träger:al] {name}.",
    "Der Schnitt {name} hat keine Länge.": "[Schnitt:Il] {name} non ha lunghezza.",
    "Der Schnitt {name} liegt neben den Platten.":
        "[Schnitt:Il] {name} si trova fuori [Platte:dai].",
    "Der Träger {name} hat keine Länge.": "[Träger:Il] {name} non ha lunghezza.",
    "Der Träger {name} liegt neben den Platten.": "[Träger:Il] {name} si trova fuori [Platte:dai].",
    "Die Dreiecke, mit denen die FEM rechnet": "I triangoli con cui calcola la FEM",
    "Die Grenzen der Streifen beider Richtungen und die Stützenbereiche":
        "I limiti delle strisce di entrambe le direzioni e le aree [Stütze:dei]",
    "Die Rechnung legt sie entlang der Ränder der Platte.":
        "[Berechnung:Il] le pone lungo i [Rand:pl] della [Platte:sg].",
    "Die zweite Richtung der Streifen – in Grad gegen x, mindestens 5° neben der ersten":
        "La seconda direzione delle strisce – in gradi rispetto a x, almeno 5° dalla prima",
    "Dieser Anteil der Last geht in Richtung 1 der Platte, der Rest in Richtung 2":
        "Questa quota [Last:del] va nella direzione 1 della [Platte:sg], il resto in direzione 2",
    "E_cm und das Gewicht der Platte kommen von ihm":
        "E_cm e il peso della [Platte:sg] provengono da esso",
    "E_cm, ν_c und das Gewicht der Platte kommen von ihm":
        "E_cm, ν_c e il peso della [Platte:sg] provengono da esso",
    "Ein Träger liegt auf denen höherer Stufe, die ihn kreuzen":
        "[Träger:Un] appoggia su quelle di livello superiore che la incrociano",
    "Eine Stütze unter diesem Knoten": "[Stütze:Un] sotto questo [Knoten:sg]",
    (
        "Entlang der Ränder – Platten, die aneinanderstossen, gleich, damit die Streifen über die "
        "Fuge laufen"):
        (
            "Lungo i [Rand:pl] – uguali per [Platte:pl] adiacenti, affinché le strisce passino "
            "sopra il giunto"),
    "Entlang der Ränder – die Richtungen stehen da, sobald die Decke rechnet.":
        "Lungo i [Rand:pl] – le direzioni compaiono appena [Decke:il] viene calcolato.",
    "Entlang der Ränder: Richtung 1 {r1}°, Richtung 2 {r2}°.":
        "Lungo i [Rand:pl]: direzione 1 {r1}°, direzione 2 {r2}°.",
    "Flächenlast auf der ganzen Platte im Lastfall «{name}», nach unten positiv – leer: keine":
        (
            "[Flächenlast:Sg] su tutta [Platte:il] [Lastfall:nel] «{name}», positivo verso il "
            "basso – vuoto: nessuno"),
    "Flächenlast {name}: q = {q} kN/m²": "[Flächenlast:Sg] {name}: q = {q} kN/m²",
    (
        "Flächenlast – ein Umriss im gewählten Lastfall; auf einer ganzen Platte im Fenster der "
        "Platte"):
        (
            "[Flächenlast:Sg] – un contorno [Lastfall:nel] scelto; su tutta [Platte:un] nella "
            "finestra della [Platte:sg]"),
    "Hier trägt keine Richtung – es fehlt ein Lager oder ein Träger.":
        "Qui nessuna direzione porta – manca [Auflager:un] o [Träger:un].",
    "Hält die Drehung – ohne vertikalen Halt wie an einer Symmetrieachse":
        "Trattiene [Verdrehung:il] – senza vincolo verticale, come su [Achse:un] di simmetria",
    "Hält die Platte in der Höhe – eine Wand, ein Träger":
        "Trattiene [Platte:il] verticalmente – [Wand:un], [Träger:un]",
    (
        "Im Bild je Linienlager die Kraft r über seine Länge: aus den Kräften an den Knoten des "
        "Netzes, je über die halben Stücke daneben. An einer Ecke der Platte ist sie oft negativ: "
        "dort hält das Lager die Platte nieder. Das Moment eines eingespannten Lagers steht mit "
        "dem Vorzeichen der Platte da: negativ, wo es oben zieht."):
        (
            "Nel grafico, per ogni [Auflager:sg] lineare la forza r lungo la sua lunghezza: dalle "
            "forze [Knoten:ai] della mesh, ciascuna sui mezzi tratti adiacenti. In [Ecke:un] della"
            " [Platte:sg] è spesso negativa: lì [Auflager:il] trattiene [Platte:il] verso il "
            "basso. [Moment:Il] di [Auflager:un] incastrato è indicato con il segno della "
            "[Platte:sg]: negativo dove tira in alto."),
    (
        "Im Bild je Linienlager die Kraft r über seine Länge: was zwei Streifen auf dasselbe Stück"
        " geben, zählt zusammen. Das Moment eines eingespannten Lagers steht mit dem Vorzeichen "
        "der Platte da: negativ, wo es oben zieht."):
        (
            "Nel grafico, per ogni [Auflager:sg] lineare la forza r lungo la sua lunghezza: ciò "
            "che due strisce danno allo stesso tratto si somma. [Moment:Il] di [Auflager:un] "
            "incastrato è indicato con il segno della [Platte:sg]: negativo dove tira in alto."),
    "Im Fenster seine Enden verschieben.": "Spostarne le estremità nella finestra.",
    "Im Träger {name} gibt es nur M und V.": "[Träger:Nel] {name} ci sono solo M e V.",
    "In der FEM hält die Stütze die Platte als Punkt – b_x und b_y rechnen nicht mit.":
        (
            "Nella FEM [Stütze:il] trattiene [Platte:il] come un punto – b_x e b_y non entrano "
            "[Berechnung:nel]."),
    "In diese Richtung tragen die Streifen der Richtung 1 – in Grad gegen x":
        "Le strisce della direzione 1 portano in questa direzione – in gradi rispetto a x",
    "In diesen zwei Richtungen tragen die Streifen der Platte":
        "Le strisce della [Platte:sg] portano in queste due direzioni",
    "Je Meter Linie, nach unten positiv": "Per metro di linea, positivo verso il basso",
    "Je Platte entlang ihrer Ränder – sie unterscheiden sich.":
        "Per ogni [Platte:sg] lungo i suoi [Rand:pl] – differiscono.",
    "Linienlager {name}": "[Auflager:Sg] lineare {name}",
    "Linienlager {name}: vertikal frei, eingespannt":
        "[Auflager:Sg] lineare {name}: libero verticalmente, incastrato",
    "Linienlager {name}: vertikal frei, frei drehbar":
        "[Auflager:Sg] lineare {name}: libero verticalmente, libero di ruotare",
    "Linienlager {name}: vertikal gehalten, eingespannt":
        "[Auflager:Sg] lineare {name}: trattenuto verticalmente, incastrato",
    "Linienlager {name}: vertikal gehalten, frei drehbar":
        "[Auflager:Sg] lineare {name}: trattenuto verticalmente, libero di ruotare",
    "Linienlager – eine Wand oder ein Rand: vertikal gehalten, eingespannt oder beides":
        (
            "[Auflager:Sg] lineare – [Wand:un] o [Rand:un]: trattenuto verticalmente, incastrato o"
            " entrambi"),
    "Linienlast {name}: q = {q} kN/m": "[Linienlast:Sg] {name}: q = {q} kN/m",
    "Linienlast – von Punkt zu Punkt, im gewählten Lastfall":
        "[Linienlast:Sg] – da punto a punto, [Lastfall:nel] scelto",
    "Nach unten positiv": "Positivo verso il basso",
    "Noch kein Ergebnisbild.": "Ancora nessun grafico [Ergebnis:dei].",
    "Nur die gezeichneten Teile": "Solo le parti disegnate",
    "Platte {h} mm": "[Platte:Sg] {h} mm",
    "Platte – ein Umriss aus Ecken, mit Dicke und Beton":
        "[Platte:Sg] – un contorno di [Ecke:pl], con spessore e [Beton:sg]",
    "Punktlast {name}: Q = {q} kN, verteilt über {lx} × {ly} m":
        "[Einzellast:Sg] {name}: Q = {q} kN, distribuito su {lx} × {ly} m",
    "Punktlast – an einen Knoten oder eine freie Stelle, im gewählten Lastfall":
        "[Einzellast:Sg] – in [Knoten:un] o in un punto libero, [Lastfall:nel] scelto",
    "Richtung 1 / 2: {anteil}": "Direzione 1 / 2: {anteil}",
    "Richtung 1 und 2 in Grad gegen x": "Direzioni 1 e 2 in gradi rispetto a x",
    "Richtungen": "Direzioni",
    "Schnitt {name}: {von} → {bis}": "[Schnitt:Sg] {name}: {von} → {bis}",
    "Schnitt – längs dieser Linie zeigt ein Ergebnisbild die Schnittkraft wie an einem Balken":
        (
            "[Schnitt:Sg] – lungo questa linea un grafico [Ergebnis:dei] mostra [Schnittgrösse:il]"
            " come su [Balken:un]"),
    (
        "Sein Bild: unter «Ergebnisse» mit «+ Diagramm», dann statt «ganze Platte» den Schnitt "
        "wählen."):
        (
            "Il suo grafico: in «[Ergebnis:Pl]» con «+ [Diagramm:Sg]», poi scegliere [Schnitt:il] "
            "invece di «[Platte:sg] intera»."),
    (
        "Sein M und V: unter «Ergebnisse» mit «+ Diagramm», dann statt «ganze Platte» den Träger "
        "wählen."):
        (
            "I suoi M e V: in «[Ergebnis:Pl]» con «+ [Diagramm:Sg]», poi scegliere [Träger:il] "
            "invece di «[Platte:sg] intera»."),
    "So breit ist der Träger: so breit zählen Balken und Platte zu seinem M und V":
        (
            "Larghezza della [Träger:sg]: su questa larghezza [Balken:il] e [Platte:il] contano "
            "per i suoi M e V"),
    "So breit trägt der Träger als Streifen in der Platte":
        "[Träger:Il] porta come una striscia di questa larghezza nella [Platte:sg]",
    "So gross wie die Stütze oder der breiteste Träger über ihr":
        "Grande quanto [Stütze:il] o la [Träger:sg] più larga sopra di esso",
    (
        "So weit reicht der Träger über oder unter die Platte – 0: er steckt in ihr. Sein Steg "
        "wiegt mit; in der FEM ist er ein Balken in der Platte"):
        (
            "Sporgenza della [Träger:sg] sopra o sotto [Platte:il] – 0: è annegata in essa. La sua"
            " [Steg:sg] conta nel peso; nella FEM è [Balken:un] nella [Platte:sg]"),
    "Stütze {name}: {bx} × {by} mm": "[Stütze:Sg] {name}: {bx} × {by} mm",
    "Stütze – an einen Knoten oder eine freie Stelle klicken":
        "[Stütze:Sg] – cliccare su [Knoten:un] o un punto libero",
    "Stützenbereich": "Area [Stütze:del]",
    "Stützenbereich {name}": "Area [Stütze:del] {name}",
    "Träger {name}: {masse}": "[Träger:Sg] {name}: {masse}",
    (
        "Träger – ein Unterzug oder ein Überzug, in der Streifenmethode ein starker Streifen in "
        "der Platte"):
        (
            "[Träger:Sg] – ribassata o estradossata, [Verfahren:nel] delle strisce una striscia "
            "forte nella [Platte:sg]"),
    "Unter «Ergebnisse» einen Lastfall oder eine Kombination wählen.":
        "Scegliere [Lastfall:un] o una combinazione in «[Ergebnis:Pl]».",
    "Unter «Ergebnisse» einen anderen Schnitt oder Träger wählen oder die ganze Platte.":
        (
            "Scegliere in «[Ergebnis:Pl]» un’altra [Schnitt:sg] o [Träger:sg], oppure tutta "
            "[Platte:il]."),
    "Unter «Ergebnisse» wählen, was das Bild zeigt.":
        "Scegliere in «[Ergebnis:Pl]» cosa mostra il grafico.",
    "Unter «Verfahren» die {verfahren} wählen oder unter «Ergebnisse», was das Bild zeigt.":
        (
            "Scegliere «{verfahren}» in «[Verfahren:Sg]», oppure in «[Ergebnis:Pl]» cosa mostra il"
            " grafico."),
    (
        "Von {von} nach {bis}, die Stelle s ab {von} · {zeichen} in {einheit} über seine ganze "
        "Breite von {breite} m, positive Werte unten."):
        (
            "Da {von} a {bis}, la posizione s da {von} · {zeichen} in {einheit} su tutta la sua "
            "larghezza di {breite} m, valori positivi in basso."),
    "Von {von} nach {bis}, die Stelle s ab {von} · {zeichen} in {einheit}, positive Werte unten.":
        (
            "Da {von} a {bis}, la posizione s da {von} · {zeichen} in {einheit}, valori positivi "
            "in basso."),
    "Was unter den Teilen liegt": "Cosa sta sotto le parti",
    "Wie die Last auf die zwei Richtungen geht: orange Richtung 1, gelb Richtung 2":
        (
            "Come [Last:il] si ripartisce sulle due direzioni: arancione direzione 1, giallo "
            "direzione 2"),
    "Zone {anteil}": "Zona {anteil}",
    "Zone {name}: Richtung 1 / 2 {anteil}": "Zona {name}: direzione 1 / 2 {anteil}",
    "Zone – dort geht ein eigener Anteil der Last in Richtung 1":
        "Zona – lì una quota propria [Last:del] va in direzione 1",
    "ganz in Richtung 1": "tutto in direzione 1",
    "ganz in Richtung 2": "tutto in direzione 2",
    "je zur Hälfte": "metà ciascuna",
    "keine": "nessuno",
    "l_x × l_y von Hand": "l_x × l_y a mano",
    "nichts": "niente",
    "q überall": "q ovunque",
    "trägt nicht – es fehlt ein Lager": "non porta – manca [Auflager:un]",
    "von selbst": "automatica",
    "{groesse} gibt es nur in der {verfahren}.": "{groesse} esiste solo in «{verfahren}».",
    "{groesse} gibt es nur in einem Träger.": "{groesse} esiste solo in [Träger:un].",
    "{groesse} im Träger {name}": "{groesse} [Träger:nel] {name}",
    "{groesse} längs {name}": "{groesse} lungo {name}",
    "{name} gibt es nicht mehr.": "{name} non esiste più.",
    "{von} bis {bis} m: r = {r} kN/m": "da {von} a {bis} m: r = {r} kN/m",
    "{von} bis {bis} m: r = {r} kN/m, m = {m} kNm/m":
        "da {von} a {bis} m: r = {r} kN/m, m = {m} kNm/m",
    "{zeichen} = {wert} {einheit} in der Mitte der Zelle":
        "{zeichen} = {wert} {einheit} al centro della cella",
    "«{name}»: {text}": "«{name}»: {text}",
    "Über diesen Bereich geben die Streifen ihre Last an die Stütze ab (Folie 39)":
        "Attraverso quest’area le strisce trasmettono il loro [Last:sg] [Stütze:al] (lucido 39)",
    "Über l_x × l_y verteilt trägt die Platte die Last":
        "[Platte:Il] porta [Last:il] distribuito su l_x × l_y",
}
