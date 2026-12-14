# Die Sätze aus web/js/mauerwerk*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Anforderung": "Requisito",
    "Anforderung {anforderung}": "Requisito {anforderung}",
    "Brand": "[Brand:Sg]",
    "Die Dichte des Mauerwerks mal g = 10 m/s² mal die Dicke der Wand, je m² Ansicht":
        (
            "La densità della [Mauerwerk:sg] per g = 10 m/s² per lo spessore della [Wand:sg], per "
            "m² di [Ansicht:sg]"),
    "Gehaltene Ränder links und rechts tragen nur Querlast ab, über ein waagrechtes Gewölbe.":
        (
            "I [Rand:pl] trattenuti a sinistra e a destra portano solo [Querlast:sg], tramite "
            "[Gewölbe:un] orizzontale."),
    "Gemauert": "Murato",
    "Kopf und Fuss": "Testa e piede",
    "Kopf {kopf}, Fuss {fuss}; links {links}, rechts {rechts}":
        "Testa {kopf}, piede {fuss}; sinistra {links}, destra {rechts}",
    "Lasten im Brand": "[Last:Pl] in caso di [Brand:sg]",
    "Links": "Sinistra",
    "Links und rechts": "Sinistra e destra",
    "Noch keine Wand.": "Ancora [Wand:nessun].",
    "Ob auch die Stossfugen ganz mit Mörtel gefüllt sind":
        "Se anche i [Stossfuge:pl] sono completamente riempiti di [Mörtel:sg]",
    "Ob die Wand auf beiden Seiten verputzt ist": "Se [Wand:il] è intonacata su entrambi i lati",
    "Ob die Wand zwei Brandabschnitte trennt": "Se [Wand:il] separa due compartimenti tagliafuoco",
    "Ob eine Querwand den linken Rand hält":
        "Se [Wand:un] trasversale trattiene [Rand:il] sinistro",
    "Ob eine Querwand den rechten Rand hält": "Se [Wand:un] trasversale trattiene [Rand:il] destro",
    "Raumabschliessend": "Separante",
    "Rechts": "Destra",
    "So dick sind die Steine der Sorte {sorte} meist, in mm":
        "Spessore usuale [Mauerstein:dei] della [Sorte:sg] {sorte}, in mm",
    (
        "Stockwerksverschiebung und Randdehnung je Pfeiler, wo eine Kombination des Gebrauchs in "
        "der Wandebene schiebt"):
        (
            "[Verschiebung:Sg] di interpiano e [Dehnung:sg] [Rand:al] per ogni [Pfeiler:sg], dove "
            "una combinazione di esercizio spinge parallelamente alla [Wand:sg]"),
    "Stossfugen": "[Stossfuge:Pl]",
    "Tragend": "Portante",
    "Verputz": "[Verputz:Sg]",
    "Wie die Wand oben gehalten ist": "Come [Wand:il] è trattenuta in testa",
    "Wie die Wand unten gehalten ist": "Come [Wand:il] è trattenuta al piede",
    "Wie die Wand über ihre Dicke gemauert ist": "Come [Wand:il] è murata nel suo spessore",
    "Wie lange die Wand einem Brand widerstehen muss, in Minuten – SIA 266:2015, Tabelle 10":
        (
            "Per quanto tempo [Wand:il] deve resistere a [Brand:un], in minuti – SIA 266:2015, "
            "tabella 10"),
    "Wie streng Rissbreite und Verformungen begrenzt sind, SIA 266:2015, Tabelle 8":
        "Quanto sono limitate [Rissbreite:il] e [Verformung:i], SIA 266:2015, tabella 8",
    "Wo die Wand steht und wie eine Decke auf ihr liegt, SIA 266:2015, 5.1.3.4":
        "Dove si trova [Wand:il] e come [Decke:un] vi appoggia, SIA 266:2015, 5.1.3.4",
    "Woraus die Wand gemauert ist": "Di cosa è murata [Wand:il]",
    "Zeichnen im Fenster mit «Wand».": "Da disegnare nella finestra con «[Wand:Sg]».",
    "an einem Knoten, etwa ein Träger; ebenso mit Ausmitte":
        "in [Knoten:un], per esempio [Träger:un]; anch’esso con [Ausmitte:sg]",
    (
        "das Mauerwerk zwischen zwei Öffnungen und zwischen einer Öffnung und dem Ende der Wand – "
        "Öffnungen übereinander bilden zusammen eine Lücke"):
        (
            "[Mauerwerk:il] tra due [Öffnung:pl] e tra [Öffnung:un] e l’estremità della [Wand:sg] "
            "– [Öffnung:pl] sovrapposte formano insieme un unico vuoto"),
    "die Höhe einer Lage, Stein und Lagerfuge":
        "l’altezza di un corso, [Mauerstein:sg] e [Lagerfuge:sg]",
    (
        "die Lasten gehören zu dem, der in der Leiste über der Zeichnung gewählt ist – wie sie zu "
        "den Pfeilern kommen, sagt die Herleitung"):
        (
            "[Last:i] appartengono a quello scelto nella barra sopra il [Zeichnung:sg] – come "
            "arrivano [Pfeiler:ai] lo dice [Herleitung:il]"),
    "die Wand in der Ansicht: x nach rechts, y nach oben, in m":
        "[Wand:il] in [Ansicht:sg]: x verso destra, y verso l’alto, in m",
    (
        "die einer Kombination des Gebrauchs, quasi-ständig – ist eine tragende Wand stark "
        "ausgenutzt, muss sie dicker sein"):
        (
            "quelli di una combinazione di esercizio, quasi permanente – se [Wand:un] portante è "
            "molto sfruttata, deve essere più spessa"),
    "ein Pfeiler unter 1 m Breite muss zudem breit genug sein":
        "[Pfeiler:un] di larghezza inferiore a 1 m deve inoltre essere abbastanza largo",
    (
        "ein Standardmauerwerk der SIA 266 oder ein eigenes, etwa ein deklariertes – angelegt "
        "unter «Materialien»"):
        (
            "[Mauerwerk:un] standard della SIA 266 o una propria, per esempio una dichiarata – "
            "creata in «[Material:Pl]»"),
    (
        "eine Türe oder ein Fenster, ebenso ein Rechteck; über jeder liegt ein Sturz, so breit wie"
        " sie und auf jeder Seite um a länger"):
        (
            "una porta o una finestra, anch’essa un rettangolo; sopra ciascuna si trova "
            "[Sturz:un], largo quanto essa e più lungo di a su ogni lato"),
    "eine Wand, die ausser ihrem Eigengewicht Lasten trägt: das sagen ihre Lasten, kein Schalter":
        (
            "[Wand:un] che porta [Last:pl] oltre al suo [Eigengewicht:sg]: lo dicono i suoi "
            "[Last:pl], non un interruttore"),
    "frei oder gehalten – gehaltene Ränder tragen nur Querlast ab":
        "liberi o trattenuti – i [Rand:pl] trattenuti portano solo [Querlast:sg]",
    "gelenkig oder eingespannt": "incernierato o incastrato",
    (
        "geprüft für eine tragende Wand – eine, die ausser ihrem Eigengewicht Lasten trägt –, "
        "strenger, wo eine Last sie in ihrer Ebene schiebt (SIA 266:2015, 5.1.3.1)"):
        (
            "verificato per [Wand:un] portante – che porta [Last:pl] oltre al suo "
            "[Eigengewicht:sg] –, più severo dove [Last:un] la spinge parallelamente a sé stessa "
            "(SIA 266:2015, 5.1.3.1)"),
    (
        "gerechnet wird mit jeder Kombination der Art «Gebrauch», quasi-ständig – eine neue Wand "
        "hat «GZG quasi-ständig» mit g + 0.3 · q"):
        (
            "si calcola ogni combinazione del tipo «[Gebrauchstauglichkeit:Sg]», quasi permanente "
            "– [Wand:un] nuova ha «SLE quasi permanente» con g + 0.3 · q"),
    (
        "ihr Umriss, ein Rechteck aus zwei Ecken – eine schräge Krone, etwa die eines Giebels, "
        "rechnet das Werkzeug noch nicht"):
        (
            "il suo contorno, un rettangolo da due [Ecke:pl] – un coronamento inclinato, per "
            "esempio quello di un frontone, lo strumento non lo calcola ancora"),
    "in der Ansicht, x nach rechts, y nach oben, m":
        "in [Ansicht:sg], x verso destra, y verso l’alto, m",
    "je Pfeiler, wo die Lagerfuge unter der Last aufgeht":
        "per ogni [Pfeiler:sg], dove [Lagerfuge:il] si apre sotto [Last:il]",
    (
        "jeder Pfeiler und jedes Sturzauflager in der Farbe seines Urteils, mit dem Erfüllungsgrad"
        " der ungünstigsten Kombination"):
        (
            "ogni [Pfeiler:sg] e ogni [Auflager:sg] [Sturz:del] nel colore del suo esito, con "
            "[Erfüllungsgrad:il] della combinazione più sfavorevole"),
    "keine Anforderung": "nessun requisito",
    "keine Kombination des Gebrauchs": "nessuna combinazione di esercizio",
    (
        "meist so dick, wie die Steine der Sorte sind; eine andere Dicke geht auch, ein grauer "
        "Hinweis sagt es"):
        (
            "di solito spessa quanto [Mauerstein:i] della [Sorte:sg]; va bene anche un altro "
            "spessore, [Hinweis:un] grigio lo segnala"),
    (
        "nur bei einer Aussenwand, auf der eine Decke teilweise liegt: wie tief diese einbindet "
        "(5.1.3.4)"):
        (
            "solo per [Wand:un] esterna su cui [Decke:un] appoggia in parte: quanto profondamente "
            "vi penetra (5.1.3.4)"),
    "nur bei gelenkigem Fuss: so weit neben der Mitte der Wand steht die Normalkraft an ihm":
        (
            "solo con piede incernierato: distanza [Normalkraft:del] dal centro della [Wand:sg] in"
            " quel punto"),
    (
        "quer zur Wand über ihre ganze Ansicht, angelegt unter «Querlasten» – im Bild Kreise auf "
        "der Wand: mit Punkt, wo sie zum Betrachter drückt, mit Kreuz, wo von ihm weg, beides im "
        "Wechsel beim Erdbeben; ihre Werte stehen unter der Wand"):
        (
            "trasversale alla [Wand:sg] su tutta la sua [Ansicht:sg], creato in «[Querlast:Pl]» – "
            "nell’immagine cerchi sulla [Wand:sg]: con un punto dove spinge verso l’osservatore, "
            "con una croce dove se ne allontana, entrambi alternati [Erdbeben:nel]; i suoi valori "
            "figurano sotto la [Wand:sg]"),
    (
        "um wie viel die Stossfugen zweier Lagen längs der Wand versetzt sind, gemessen an der "
        "Länge der Steine (5.1.1.2); im Verband auch quer zur Wand (5.1.1.3)"):
        (
            "sfalsamento dei [Stossfuge:pl] di due corsi lungo la [Wand:sg], rapportato alla "
            "lunghezza [Mauerstein:dei] (5.1.1.2); [Mauerwerk:nel] a più teste anche "
            "trasversalmente alla [Wand:sg] (5.1.1.3)"),
    "waagrecht von Punkt zu Punkt, etwa eine Decke; mit ihrer Ausmitte e quer zur Wand":
        (
            "orizzontale da punto a punto, per esempio [Decke:un]; con la sua [Ausmitte:sg] e "
            "trasversale alla [Wand:sg]"),
    (
        "wie lange die Wand einem Brand widerstehen muss, in Minuten – geprüft wird ihre Dicke "
        "nach SIA 266:2015, Tabelle 10"):
        (
            "per quanto tempo [Wand:il] deve resistere a [Brand:un], in minuti – il suo spessore è"
            " verificato secondo SIA 266:2015, tabella 10"),
    "Übliche Dicken, {sorte}": "Spessori usuali, {sorte}",
}
