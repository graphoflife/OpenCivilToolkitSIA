# Die Sätze aus opencivil/verbindungen/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abstände der Schrauben": "Distanze [Schraube:dei]",
    "Am äussersten Punkt der Naht.": "Nel punto estremo [Naht:del].",
    "An der Naht": "Presso [Naht:il]",
    "Angaben zur Verbindung": "Dati del collegamento",
    "Anteil längs der Querkraft, aus V und M": "Componente lungo [Querkraft:il], da V e M",
    "Anteil längs des Trägers, aus N und M": "Componente lungo [Träger:il], da N e M",
    "Auf halber Höhe des Trägers": "A metà altezza [Träger:del]",
    "Beide zusammen, linear": "Entrambi insieme, linearmente",
    "Beides": "Entrambi",
    "Beidseits des Blechs, über seine ganze Höhe":
        "Su entrambi i lati [Blech:del], su tutta la sua altezza",
    "Blech und Naht": "[Blech:Sg] e [Naht:sg]",
    "Blech und Naht tragen V · z, die Schrauben nur V":
        "[Blech:Il] e [Naht:il] portano V · z, [Schraube:i] solo V",
    "Blechdicke": "Spessore [Blech:del]",
    (
        "Das Blech ist {h_p:.0f} mm hoch, der Steg des {profil} ist aber nur über {platz:.0f} mm "
        "gerade."):
        (
            "[Blech:Il] è alta {h_p:.0f} mm, ma [Steg:il] del {profil} è diritta solo per "
            "{platz:.0f} mm."),
    (
        "Das Blech sitzt {versatz:.0f} mm neben der Achse des Trägers: eine Normalkraft bringt "
        "dazu das Moment N · {versatz:.0f} mm in Schrauben und Naht."):
        (
            "[Blech:Il] si trova a {versatz:.0f} mm [Achse:dal] [Träger:del]: [Normalkraft:un] "
            "aggiunge quindi [Moment:il] N · {versatz:.0f} mm nei [Schraube:pl] e [Naht:nel]."),
    "Das Blech steht auf dem Steg, zwischen den Flanschen der Stütze":
        "[Blech:Il] sta [Steg:sul], tra [Flansch:i] [Stütze:del]",
    "Das Blech steht auf dem Steg, zwischen den Flanschen des Hauptträgers":
        "[Blech:Il] sta [Steg:sul], tra [Flansch:i] [Träger:del] principale",
    "Das Gelenk kann an der Naht oder in den Schrauben liegen: beide tragen V · z, je für sich.":
        (
            "[Gelenk:Il] può trovarsi presso [Naht:il] o nei [Schraube:pl]: entrambi portano V · "
            "z, ciascuno per sé."),
    "Das Gelenk liegt an der Naht: die Schrauben tragen V · z.":
        "[Gelenk:Il] si trova presso [Naht:il]: [Schraube:i] portano V · z.",
    "Das Gelenk liegt in den Schrauben: Blech und Naht tragen V · z.":
        "[Gelenk:Il] si trova nei [Schraube:pl]: [Blech:il] e [Naht:il] portano V · z.",
    "Das Knicken des Blechs unter Druck.": "[Knicken:Il] [Blech:del] in compressione.",
    "Der Abstand {zeichen} ist für {groesse} zu klein: mindestens {ab:.0f} mm ({stelle}).":
        "La distanza {zeichen} è troppo piccola per {groesse}: almeno {ab:.0f} mm ({stelle}).",
    "Der Anschluss ist länger als 15 · d": "Il collegamento è più lungo di 15 · d",
    (
        "Der Stahl ist fester als das Schweissgut: f_uE muss mindestens {f_u:.0f} N/mm² sein "
        "({stelle})."):
        (
            "L’acciaio è più resistente del metallo d’apporto: f_uE deve essere almeno {f_u:.0f} "
            "N/mm² ({stelle})."),
    "Der Versatz zwischen der Mitte des Stegs und der Mitte des Blechs.":
        "Lo scostamento tra il centro [Steg:del] e il centro [Blech:del].",
    (
        "Der {traeger} passt nicht zwischen die Flansche des {profil}: dort sind {platz:.0f} mm "
        "frei, er braucht {breit:.0f} mm. Ein Spalt g ab {vor:.0f} mm lässt ihn davor enden."):
        (
            "Il {traeger} non entra tra [Flansch:i] del {profil}: lì sono liberi {platz:.0f} mm, "
            "gliene servono {breit:.0f} mm. Con un gioco g a partire da {vor:.0f} mm termina "
            "davanti."),
    "Dicke der Kehlnaht, auf jeder Seite des Blechs":
        "Spessore [Kehlnaht:del], su ogni lato [Blech:del]",
    "Dicke des Fahnenblechs": "Spessore [Fahnenblech:del]",
    "Die Masse passen nicht zusammen.": "Le dimensioni non sono compatibili.",
    (
        "Die Naht ist schwächer als das Blech: erst ab a = {voll:.1f} mm fliesst das Blech vor "
        "ihr. Verdreht sich der Träger stark, reisst sie zuerst."):
        (
            "[Naht:Il] è più debole [Blech:del]: solo a partire da a = {voll:.1f} mm [Blech:il] si"
            " snerva prima di essa. Se [Träger:il] ruota molto, [Naht:il] si rompe per prima."),
    "Die Schrauben tragen V · z, die Naht nur V": "[Schraube:I] portano V · z, [Naht:il] solo V",
    "Eigene Abstände": "Distanze proprie",
    "Eigene Lage": "Posizione propria",
    "Eine Naht unter {ab:.0f} mm Länge zählt nicht ({stelle}).":
        "[Naht:Un] lunga meno di {ab:.0f} mm non conta ({stelle}).",
    "Ende des Blechs": "Estremità [Blech:del]",
    "Ende des Trägers": "Estremità [Träger:del]",
    "Ermüdung, Erdbeben und Brand.": "Fatica, [Erdbeben:sg] e [Brand:sg].",
    "Flansch der Stütze": "[Flansch:Sg] [Stütze:del]",
    "Frei, ab den Mindestabständen der Tabelle 17":
        "Libere, a partire dalle distanze minime della tabella 17",
    "Für Teile dieser Dicke empfiehlt die Norm eine Kehlnaht ab {ab:.0f} mm ({stelle}).":
        (
            "Per parti di questo spessore [Norm:il] raccomanda [Kehlnaht:un] a partire da {ab:.0f}"
            " mm ({stelle})."),
    "Gewinde": "Filettatura",
    "Grösste Normalspannung im Blech": "[Spannung:Sg] normale massima [Blech:nel]",
    "Hebelarm von der Naht zu den Schrauben": "[Hebelarm:Sg] tra [Naht:il] e [Schraube:i]",
    "Höhe des Blechs": "Altezza [Blech:del]",
    "Im Steg beidseits des Blechs.": "[Steg:Nel], su entrambi i lati [Blech:del].",
    "Im vollen Querschnitt des Blechs.": "[Querschnitt:Nel] piena [Blech:del].",
    "In den Schrauben": "Nei [Schraube:pl]",
    "In der Mitte": "Al centro",
    "In der Regel 510 N/mm²; für S460 mindestens so viel wie der Stahl":
        "Di regola 510 N/mm²; per l’S460 almeno quanto l’acciaio",
    "In der am stärksten belasteten Schraube.": "[Schraube:Nel] più sollecitato.",
    "Je Naht am äussersten Punkt, aus N und M": "Per [Naht:sg] nel punto estremo, da N e M",
    "Je Naht aus V": "Per [Naht:sg], da V",
    "Kehlnaht": "[Kehlnaht:Sg]",
    "Kippen des Trägers: das Blech hält ihn nur, wo es sitzt.":
        "[Kippen:Il] [Träger:del]: [Blech:il] la trattiene solo dove si trova.",
    "Kraft der am stärksten belasteten Schraube": "Forza [Schraube:del] più sollecitato",
    "Kraft je Länge gegen Widerstand der Naht":
        "Forza per lunghezza contro [Widerstand:sg] [Naht:del]",
    "Lochleibung": "[Lochleibung:Sg]",
    "Lässt den Träger sich verdrehen und gleicht Toleranzen aus":
        "Permette [Träger:al] di ruotare e compensa le tolleranze",
    "M an der Naht [kNm]": "M presso [Naht:il] [kNm]",
    "M in den Schrauben [kNm]": "M nei [Schraube:pl] [kNm]",
    "Massgebend: {ort}.": "Determinante: {ort}.",
    "Nach Tabelle 17 der SIA 263, zu jedem Rand das grössere e_1":
        "Secondo la tabella 17 della SIA 263, verso ogni [Rand:sg] il maggiore e_1",
    "Nebeneinander": "Affiancati",
    "Nicht geprüft": "Non verificato",
    "Querkraft gegen Schubwiderstand": "[Querkraft:Sg] contro [Widerstand:sg] a [Schub:sg]",
    "Querschnitt des Schafts": "[Querschnitt:Sg] del gambo",
    "Rand oben, unten": "[Rand:Sg] in alto, in basso",
    "Randabstand im Blech oben und unten": "Distanza [Rand:dal] [Blech:nel] in alto e in basso",
    "Randabstand im Blech zu seinem Ende": "Distanza [Blech:nel] fino alla sua estremità",
    "Randabstand im Steg zum Ende des Trägers":
        "Distanza [Steg:nel] fino all’estremità [Träger:del]",
    "Regelabstände": "Distanze usuali",
    "Resultierende je Länge": "Risultante per lunghezza",
    "Schaft": "Gambo",
    "Schnitt durch das Blech": "[Schnitt:Sg] attraverso [Blech:il]",
    "Schrauben und Naht je mit ihrem ungünstigen Moment, auf der sicheren Seite":
        (
            "[Schraube:Pl] e [Naht:sg] ciascuno con il proprio [Moment:sg] sfavorevole, a favore "
            "di sicurezza"),
    "Schraubenbild": "[Schraubenbild:Sg]",
    "Schub im Steg beidseits des Blechs": "[Schub:Sg] [Steg:nel] su entrambi i lati [Blech:del]",
    "Schubspannung im Blech, gleichmässig verteilt":
        "[Schubspannung:Sg] [Blech:nel], distribuita uniformemente",
    "Schweissgut": "Metallo d’apporto",
    "Spalt zwischen dem Träger und dem tragenden Bauteil":
        "Gioco tra [Träger:il] e [Bauteil:il] portante",
    "Spalt|fahnenblech": "Gioco",
    "Spannung im Blech": "[Spannung:Sg] [Blech:nel]",
    "Steg am Blech": "[Steg:Sg] presso [Blech:il]",
    "Steg der Stütze": "[Steg:Sg] [Stütze:del]",
    "Steg des Trägers": "[Steg:Sg] [Träger:del]",
    "Steg eines Hauptträgers": "[Steg:Sg] di [Träger:un] principale",
    "Tragendes Bauteil": "[Bauteil:Sg] portante",
    "Unter Druck kann das Blech ausknicken – das ist hier nicht geprüft.":
        "In compressione [Blech:il] può instabilizzarsi – qui non è verificato.",
    (
        "V greift um den Hebelarm z neben der Naht an. Liegt das Gelenk an der Naht, tragen die "
        "Schrauben das Moment, liegt es in den Schrauben, tragen es Blech und Naht. «Beides» "
        "rechnet beide Fälle"):
        (
            "V agisce accanto [Naht:al], con [Hebelarm:il] z. Se [Gelenk:il] si trova presso "
            "[Naht:il], [Schraube:i] portano [Moment:il]; se si trova nei [Schraube:pl], lo "
            "portano [Blech:il] e [Naht:il]. «Entrambi» calcola i due casi"),
    "Vergleichsspannung": "[Spannung:Sg] equivalente",
    "Vergleichsspannung gegen Streckgrenze": "[Spannung:Sg] equivalente contro [Fliessgrenze:sg]",
    "Was": "Che cosa",
    "Was wo wirkt": "Che cosa agisce dove",
    (
        "Zug, Druck oder ein Moment an der Naht biegen den Steg quer – dafür gibt die SIA 263 "
        "keine Formel, und das ist hier nicht geprüft."):
        (
            "Una trazione, una compressione o [Moment:un] presso [Naht:il] inflettono [Steg:il] "
            "trasversalmente – la SIA 263 non dà una formula, e qui non è verificato."),
    "Zugfestigkeit des Schweissguts": "[Zugfestigkeit:Sg] del metallo d’apporto",
    "die Dicke der Naht, nicht ihre Schenkellänge; sie liegt auf beiden Seiten des Blechs":
        (
            "lo spessore [Naht:del], non la lunghezza del suo lato; si trova su entrambi i lati "
            "[Blech:del]"),
    "die Querkraft; ihr Vorzeichen spielt keine Rolle":
        "[Querkraft:il]; il suo segno non ha importanza",
    "die Schraube schert durch ihr Gewinde: der kleinere Querschnitt zählt":
        "[Schraube:il] si trancia nella filettatura: conta [Querschnitt:il] minore",
    "die Stütze oder der Hauptträger, ein I-Profil mit eigenem Stahl":
        "[Stütze:il] o [Träger:il] principale, un [Profil:sg] a I con il proprio acciaio",
    (
        "dürfen kleiner sein als die üblichen, aber nicht kleiner als die Mindestabstände: ein zu "
        "kleiner steht im Bild rot"):
        (
            "possono essere minori di quelle usuali, ma non minori delle distanze minime: una "
            "troppo piccola appare in rosso nell’immagine"),
    "ein Block reisst aus, unter V": "un blocco si strappa, sotto V",
    "ein Block reisst aus, unter Zug": "un blocco si strappa, sotto trazione",
    "je Kombination die Bemessungswerte am Ende des Trägers":
        "per ogni combinazione [Bemessungswert:i] all’estremità [Träger:del]",
    "vom Ende des Trägers zur ersten Schraube":
        "dall’estremità [Träger:del] al primo [Schraube:sg]",
    "vom Rand des Blechs zur Schraube: oben und unten, und zu seinem Ende":
        "[Rand:dal] [Blech:del] [Schraube:al]: in alto e in basso, e verso la sua estremità",
    "was angeschlossen wird, ein I-Profil": "ciò che viene collegato, un [Profil:sg] a I",
    "zwischen den Schrauben: übereinander und nebeneinander":
        "tra [Schraube:i]: uno sopra l’altro e affiancati",
    "{blech}: Lochleibung längs der Querkraft": "{blech}: [Lochleibung:sg] lungo [Querkraft:il]",
    "{blech}: Lochleibung längs des Trägers": "{blech}: [Lochleibung:sg] lungo [Träger:il]",
    "{blech}: beide Richtungen zusammen": "{blech}: le due direzioni insieme",
    "{blech}: {riss}": "{blech}: {riss}",
    "Übereinander": "Uno sopra l’altro",
    "Üblich": "Usuale",
    "Ab Oberkante": "[Rand:Dal] superiore",
    "Abscheren der Schrauben": "[Schub:Sg] [Schraube:dei]",
    "Abstand der Schrauben nebeneinander": "Distanza orizzontale [Schraube:dei]",
    "Abstand der Schrauben übereinander": "Distanza verticale [Schraube:dei]",
    (
        "Das Blech ist {h_p:.0f} mm hoch und passt so nicht zwischen die Flansche des {profil}: "
        "gerade ist der Steg über {platz:.0f} mm, ab {ab:.0f} mm unter der Oberkante."):
        (
            "[Blech:Il] è alta {h_p:.0f} mm e così non entra tra [Flansch:i] del {profil}: "
            "[Steg:il] è diritta per {platz:.0f} mm, a partire da {ab:.0f} mm sotto [Rand:il] "
            "superiore."),
    "Das Blech steht auf dem Flansch, in der Ebene des Stegs":
        "[Blech:Il] sta [Flansch:sul], sul prolungamento [Steg:del]",
    "Das Gewinde reicht bis in die Fuge: der Spannungsquerschnitt trägt":
        (
            "La filettatura arriva fino alla superficie di [Schub:sg]: porta la [Querschnitt:sg] "
            "resistente"),
    "Der Hauptträger selbst, auch seine Verdrehung durch den einseitigen Anschluss.":
        (
            "[Träger:Il] principale stessa, compresa la sua [Torsion:sg] dovuta al collegamento da"
            " un solo lato."),
    (
        "Die Schrauben scheren ab, bevor sich ein Loch weitet: der Anschluss kann sich wenig "
        "verdrehen. Dünnere Bleche oder stärkere Schrauben machen ihn weicher."):
        (
            "[Schraube:I] si tranciano prima che un [Aussparung:sg] si ovalizzi: il collegamento "
            "può ruotare poco. [Blech:Pl] più sottili o [Schraube:pl] più resistenti lo rendono "
            "più duttile."),
    "Die Stütze selbst, auch ihr Moment aus dem Anschluss neben ihrer Achse.":
        (
            "[Stütze:Il] stesso, compreso il suo [Moment:sg] dovuto al collegamento accanto al suo"
            " [Achse:sg]."),
    (
        "Eine Kehlnaht ist in der Regel höchstens 0.7-mal so dick wie das dünnere Teil, hier "
        "{bis:.1f} mm ({stelle})."):
        (
            "[Kehlnaht:Un] ha di regola uno spessore al massimo pari a 0.7 di quello della "
            "parte più sottile, qui {bis:.1f} mm ({stelle})."),
    "Eine Lochreihe: das Übliche, der Träger kann sich gut verdrehen":
        "Una fila di [Aussparung:pl]: la soluzione usuale, [Träger:il] può ruotare bene",
    "In der Fuge liegt der glatte Schaft: der volle Querschnitt trägt":
        "Nella superficie di [Schub:sg] c’è il gambo liscio: porta [Querschnitt:il] piena",
    (
        "M16 bis M24 in 8.8, das Gewinde in der Scherfuge; die Schrauben gehen einschnittig durch "
        "Steg und Blech"):
        (
            "M16 fino a M24 in 8.8, la filettatura nella superficie di [Schub:sg]; [Schraube:i] "
            "attraversano [Steg:il] e [Blech:il] con una sola superficie di [Schub:sg]"),
    "Mit dem Abstand von der Oberkante des Trägers":
        "Con la distanza [Rand:dal] superiore [Träger:del]",
    "Riss durch die Löcher": "[Bruch:Sg] attraverso i [Aussparung:pl]",
    "Scherwiderstand einer Schraube, je Fuge":
        "[Widerstand:Sg] a [Schub:sg] di [Schraube:un], per superficie di [Schub:sg]",
    "Scherwiderstand, abgemindert": "[Widerstand:Sg] a [Schub:sg], ridotta",
    "Schraubenkraft gegen Scherwiderstand":
        "Forza [Schraube:del] contro [Widerstand:sg] a [Schub:sg]",
    "Schub durch die Lochreihe": "[Schub:Sg] attraverso la fila di [Aussparung:pl]",
    "Spannungsquerschnitt {groesse}": "[Querschnitt:Sg] resistente {groesse}",
    "Von der Oberkante des Trägers zum Blech": "[Rand:Dal] superiore [Träger:del] fino [Blech:al]",
    "Widerstand einer Kehlnaht je Länge, Schenkelschnitt":
        "[Widerstand:Sg] di [Kehlnaht:un] per lunghezza, misurata lungo il lato",
    "Widerstand einer Kehlnaht je Länge, Wurzelschnitt":
        "[Widerstand:Sg] di [Kehlnaht:un] per lunghezza, misurata nella gola",
    "Zugfestigkeit der Schraube, Klasse {klasse}":
        "[Zugfestigkeit:Sg] [Schraube:del], [Festigkeitsklasse:sg] {klasse}",
    "Zwei Lochreihen nebeneinander: mehr Schrauben, aber steifer":
        "Due serie di [Aussparung:pl] affiancate: più [Schraube:pl], ma più rigido",
    "das Blech ist so hoch, wie die Schrauben mit ihren Randabständen es brauchen":
        "[Blech:il] è alta quanto richiedono [Schraube:i] con le loro distanze da ogni [Rand:sg]",
    "die Fuge liegt im glatten Schaft; das muss auf der Baustelle stimmen":
        "la superficie di [Schub:sg] si trova nel gambo liscio; deve essere così in cantiere",
    (
        "die Normalkraft, Zug ist positiv. Unter Druck prüft die App das Knicken des Blechs nicht "
        "und sagt es"):
        (
            "[Normalkraft:il], positivo in trazione. In compressione l’app non controlla "
            "[Knicken:il] [Blech:del] e lo dice"),
    "{blech}, in der Lochreihe": "{blech}, nella fila di [Aussparung:pl]",
    "{blech}: Biegung in der Lochreihe": "{blech}: [Biegung:sg] nella fila di [Aussparung:pl]",
    "{blech}: Fläche ohne die Löcher": "{blech}: area senza i [Aussparung:pl]",
    "{blech}: Scherfläche, ohne Abzug der Löcher":
        "{blech}: area di [Schub:sg], senza dedurre i [Aussparung:pl]",
    "{blech}: Widerstandsmoment ohne die Löcher":
        "{blech}: [Widerstandsmoment:sg] senza i [Aussparung:pl]",
    "{blech}: Zug in der Lochreihe": "{blech}: trazione nella fila di [Aussparung:pl]",
    (
        "{traeger} an {tragend}, {anschluss}: ein Fahnenblech mit {n} {n:Schraube|Schrauben} "
        "{schraube}, einschnittig."):
        (
            "{traeger} su {tragend}, {anschluss}: [Fahnenblech:un] con {n} {n:bullone|bulloni} "
            "{schraube}, con una sola superficie di [Schub:sg]."),
    "360 N/mm² für S235, 510 N/mm² für S355": "360 N/mm² per S235, 510 N/mm² per S355",
    (
        "Ab a/h = 0.7 braucht es keine Verstärkung gegen Querzug (nach Vorgabe, aus dem Anhang D.2"
        " geschlossen)."):
        (
            "Da a/h = 0.7 non serve alcun rinforzo contro [Querzug:il] (secondo indicazione, "
            "dedotto dall’allegato D.2)."),
    "Ab dieser Dicke trägt das Mittelholz voll":
        "Da questo spessore [Holz:il] centrale porta pienamente",
    "Ab dieser Dicke trägt das Seitenholz voll":
        "Da questo spessore [Holz:il] laterale porta pienamente",
    "Abstand der Stabdübel längs der Faser":
        "Distanza tra [Stabdübel:i] parallelamente alla fibratura",
    "Abstände der Stabdübel": "Distanze [Stabdübel:dei]",
    (
        "Alle Kräfte hier gelten für das am stärksten belastete Blech: es bekommt {anteil:.0f} % "
        "der ganzen."):
        (
            "Tutte le forze qui valgono per [Blech:il] più sollecitata: riceve il {anteil:.0f} % "
            "del totale."),
    "Anteil an der Höhe": "Quota dell’altezza",
    "Auf halber Höhe des Holzes": "A metà altezza [Holz:del]",
    "Beiwerte und Durchmesser": "Coefficienti e diametri",
    "Biegewiderstand des Restquerschnitts": "[Biegewiderstand:Sg] [Querschnitt:del] netta",
    "Bis zum Hirnholz": "Fino [Hirnholz:al]",
    (
        "Bis zum Hirnholz sind es nur {ist:.0f} mm: eine Scherfläche zählt erst ab {ab:.0f} mm "
        "({stelle}). Mehr Spalten oder ein grösserer Abstand a_3 helfen."):
        (
            "Fino [Hirnholz:al] ci sono solo {ist:.0f} mm: una superficie di [Schub:sg] conta solo"
            " da {ab:.0f} mm ({stelle}). Aiutano più colonne di [Stabdübel:pl] o una distanza a_3 "
            "maggiore."),
    "Breite des Holzes": "Larghezza [Holz:del]",
    "Das Blech ist höher als das Holz und steht daraus vor.":
        "[Blech:Il] è più alta [Holz:del] e ne sporge.",
    "Das Gelenk ist der Punkt, an dem V, N und M gelten":
        "[Gelenk:Il] è il punto in cui valgono V, N e M",
    "Das Holz ist dünn: es bricht, bevor sich der Stabdübel biegt.":
        "[Holz:Il] è sottile: si rompe prima che [Stabdübel:il] si pieghi.",
    "Das Holz neben dem Anschluss, auch sein Knicken und Kippen.":
        "[Holz:Il] accanto al collegamento, comprese [Knicken:sg] e [Kippen:sg].",
    "Das Holz zwischen den Blechen ist doppelt so dick wie aussen":
        "[Holz:Il] tra [Blech:i] è spesso il doppio di quello esterno",
    "Das Knicken der Bleche unter Druck.": "[Knicken:Il] [Blech:dei] in compressione.",
    "Das Seitenholz ist dick genug": "[Holz:Il] laterale è abbastanza spesso",
    "Davon reisst das Holz auf": "Di cui la parte che fende [Holz:il]",
    "Der Abstand {zeichen} im Blech ist zu klein: mindestens {ab:.0f} mm.":
        "La distanza {zeichen} [Blech:nel] è troppo piccola: almeno {ab:.0f} mm.",
    "Der Stabdübel biegt sich, bevor das Holz bricht.":
        "[Stabdübel:Il] si piega prima che [Holz:il] si rompa.",
    "Des ganzen Anschlusses, mit der Holzfeuchte – für eine Feder im Balkensystem":
        "Dell’intero collegamento, con l’umidità [Holz:del] – per una molla [Balkensystem:nel]",
    "Dicke des Mittelholzes": "Spessore [Holz:del] centrale",
    "Dicke des Seitenholzes": "Spessore [Holz:del] laterale",
    "Dicke eines Schlitzblechs": "Spessore di [Schlitzblech:un]",
    "Die Stabdübel reichen über {anteil:.0f} % der Höhe: ab 70 % braucht es keine Verstärkung.":
        (
            "[Stabdübel:I] si estendono sul {anteil:.0f} % dell’altezza: dal 70 % non serve alcun "
            "rinforzo."),
    (
        "Die Stabdübel reissen das Holz mit {F:.1f} kN quer zur Faser auf. Die SIA 265 von 2012 "
        "verlangt hier eine Verstärkung, etwa mit Vollgewindeschrauben."):
        (
            "[Stabdübel:I] fendono [Holz:il] perpendicolarmente alla fibratura con {F:.1f} kN. La "
            "SIA 265 del 2012 richiede qui un rinforzo, ad esempio con [Vollgewindeschraube:pl]."),
    (
        "Die Stabdübel sind gleich lang wie das Holz breit, das Holz ist vorgebohrt, und das Loch "
        "im Blech ist 1 mm grösser als der Stabdübel ({stelle})."):
        (
            "[Stabdübel:I] sono lunghi quanto [Holz:il] è largo, [Holz:il] è preforato, e "
            "[Aussparung:il] [Blech:nel] è 1 mm più grande [Stabdübel:del] ({stelle})."),
    (
        "Die Stabdübel sitzen {versatz:.0f} mm neben der Achse des Holzes: eine Normalkraft bringt"
        " dazu das Moment N · {versatz:.0f} mm."):
        (
            "[Stabdübel:I] si trovano a {versatz:.0f} mm [Achse:dal] [Holz:del]: [Normalkraft:un] "
            "aggiunge quindi [Moment:il] N · {versatz:.0f} mm."),
    "Die Verstärkung nimmt den Querzug allein auf.": "Il rinforzo assorbe da solo [Querzug:il].",
    (
        "Die oberste Reihe ist zu nah am Rand des Holzes: {ist:.0f} mm, es braucht mindestens "
        "{ab:.0f} mm ({stelle})."):
        (
            "La fila superiore è troppo vicina [Rand:al] [Holz:del]: {ist:.0f} mm, servono almeno "
            "{ab:.0f} mm ({stelle})."),
    (
        "Die unterste Reihe ist zu nah am Rand des Holzes: {ist:.0f} mm, es braucht mindestens "
        "{ab:.0f} mm ({stelle})."):
        (
            "La fila inferiore è troppo vicina [Rand:al] [Holz:del]: {ist:.0f} mm, servono almeno "
            "{ab:.0f} mm ({stelle})."),
    "Druck und Biegung zusammen": "Compressione e [Biegung:sg] insieme",
    "Druckwiderstand des Restquerschnitts, ohne Knicken":
        "[Widerstand:Sg] a compressione [Querschnitt:del] netta, senza [Knicken:sg]",
    "Durchmesser der Stabdübel": "Diametro [Stabdübel:dei]",
    "Dünner bricht nur das Holz": "Se è più sottile, si rompe solo [Holz:il]",
    "Ein Blech in der Mitte: das Übliche bis etwa 160 mm Holzbreite":
        (
            "Una [Blech:sg] al centro: la soluzione usuale fino a circa 160 mm di larghezza "
            "[Holz:del]"),
    "Ein Holz an Blechen aus Stahl": "[Holz:Sg] su [Blech:pl] d’acciaio",
    "Ein Stabdübel allein hält das Holz nicht gegen Verdrehen: es braucht mindestens zwei.":
        (
            "Un solo [Stabdübel:sg] non trattiene [Holz:il] contro [Verdrehung:il]: ne servono "
            "almeno due."),
    "Etwa Vollgewindeschrauben quer zur Faser, mit ihrem Widerstand vom Hersteller":
        (
            "Ad esempio [Vollgewindeschraube:pl] perpendicolari alla fibratura, con la loro "
            "[Widerstand:sg] fornita dal produttore"),
    "Fliessmoment des Stabdübels": "[Moment:Sg] di snervamento [Stabdübel:del]",
    "Frei, ab den Mindestabständen der Tabelle 20":
        "Libere, a partire dalle distanze minime della tabella 20",
    "Gelenk bis Hirnholz": "[Gelenk:Dal] [Hirnholz:al]",
    (
        "Gelenkig: ein Blech an Stütze oder Hauptträger geschweisst, der Steg des Trägers daran "
        "geschraubt"):
        (
            "Incernierato: [Blech:un] saldata a [Stütze:un] o a [Träger:un] principale, con "
            "[Steg:il] [Träger:del] imbullonata ad essa"),
    "Gleichmässig": "Uniforme",
    "Grösste Querkraft im Holz, zwischen den Stabdübeln":
        "Massima [Querkraft:sg] [Holz:nel], tra [Stabdübel:i]",
    "Hebelarm vom Gelenk zu den Stabdübeln": "[Hebelarm:Sg] tra [Gelenk:il] e [Stabdübel:i]",
    "Hilfswert je Fuge am Mittelholz": "Valore ausiliario per giunto [Holz:al] centrale",
    "Hilfswert je Fuge am Seitenholz": "Valore ausiliario per giunto [Holz:al] laterale",
    "Hintereinander": "Uno dietro l’altro",
    "Hintereinander, längs der Faser": "Uno dietro l’altro, parallelamente alla fibratura",
    "Holz im Anschluss": "[Holz:Sg] nel collegamento",
    "Höhe des Holzes": "Altezza [Holz:del]",
    (
        "In einem Fachwerk, das mit Gelenken gerechnet ist, die Abminderung für die Biegung der "
        "Stäbe ({stelle})."):
        (
            "In [Fachwerk:un] calcolata con [Gelenk:pl], la riduzione per [Biegung:il] [Stab:dei] "
            "({stelle})."),
    "Keine": "Nessuno",
    "Kraft des am stärksten ausgenützten Stabdübels": "Forza [Stabdübel:del] più sfruttato",
    "Kraft gegen Widerstand eines Stabdübels": "Forza contro [Widerstand:sg] di [Stabdübel:un]",
    "Längs der Faser": "Parallelamente alla fibratura",
    "M in den Stabdübeln [kNm]": "M presso [Stabdübel:i] [kNm]",
    "Mit Verstärkung": "Con rinforzo",
    "Mit der Dicke t_1 des Seitenholzes": "Con lo spessore t_1 [Holz:del] laterale",
    "Moment im Holz, um den Schwerpunkt des Restquerschnitts":
        "[Moment:Sg] [Holz:nel], attorno [Schwerpunkt:al] [Querschnitt:del] netta",
    "Nach Tabelle 20 der SIA 265, quer zur Faser 4 statt 3 Durchmesser":
        (
            "Secondo la tabella 20 della SIA 265, perpendicolarmente alla fibratura 4 invece di 3 "
            "diametri"),
    "Nur das Holz selbst": "Solo [Holz:il] stesso",
    "Nur ein Stabdübel in Faserrichtung": "Un solo [Stabdübel:sg] [Faserrichtung:nel]",
    "Oder an seinen beiden Flanken auf Abscheren, bis zum Hirnholz":
        "Oppure sui suoi due fianchi a [Schub:sg], fino [Hirnholz:al]",
    "Quer zur Faser": "Perpendicolarmente alla fibratura",
    "Querzug gegen die Verstärkung": "[Querzug:Sg] contro il rinforzo",
    "Querzug im Holz": "[Querzug:Sg] [Holz:nel]",
    "Rand": "[Rand:Sg]",
    "Schlitzbleche": "[Schlitzblech:Pl]",
    "Schnitt durch die Stabdübel": "[Schnitt:Sg] attraverso [Stabdübel:i]",
    "Schräg zur Faser, geradlinig dazwischen": "Obliquamente alla fibratura, lineare nel mezzo",
    "Schubwiderstand des Restquerschnitts": "[Widerstand:Sg] a [Schub:sg] [Querschnitt:del] netta",
    "Seitenholz": "[Holz:Sg] laterale",
    "Stabdübel im Holz": "[Stabdübel:Pl] [Holz:nel]",
    "Stahl–Holz": "Acciaio–[Holz:sg]",
    "Stahl–Stahl": "Acciaio–acciaio",
    "Verschiebungsmodul je Stabdübel und Fuge, längs der Faser":
        "Modulo di [Gleiten:sg] per [Stabdübel:sg] e giunto, parallelamente alla fibratura",
    "Verstärkung": "Rinforzo",
    "Verstärkung gegen Querzug nach: {quelle}.": "Rinforzo contro [Querzug:il] secondo: {quelle}.",
    "Vom Gelenk bis zum Hirnholz": "[Gelenk:Dal] [Hirnholz:al]",
    "Vom beanspruchten Rand bis zum entferntesten Stabdübel":
        "[Rand:Dal] sollecitato [Stabdübel:al] più lontano",
    "Von der vordersten Spalte bis zum Hirnholz":
        "Dalla prima colonna di [Stabdübel:pl] [Hirnholz:al]",
    "Was die Stabdübel quer zur Faser bringen":
        "Ciò che [Stabdübel:i] apportano perpendicolarmente alla fibratura",
    "Widerstand der Verstärkung gegen Querzug, als Bemessungswert":
        "[Widerstand:Sg] del rinforzo contro [Querzug:il], come [Bemessungswert:sg]",
    "Widerstand eines Stabdübels, alle Fugen zusammen":
        "[Widerstand:Sg] di [Stabdübel:un], tutti i giunti insieme",
    "Widerstand quer": "[Widerstand:Sg] trasversale",
    "Widerstandsmoment des Restquerschnitts, an der weitesten Faser":
        "[Widerstandsmoment:Sg] [Querschnitt:del] netta, alla fibra più lontana",
    "Wie die Bleche auf der anderen Seite befestigt sind.":
        "Come [Blech:i] sono fissate dall’altro lato.",
    "Winkel der Kraft zur Faser": "Inclinazione della forza rispetto alla fibratura",
    "Zugfestigkeit des Stabdübels": "[Zugfestigkeit:Sg] [Stabdübel:del]",
    "Zugwiderstand des Restquerschnitts": "[Widerstand:Sg] a trazione [Querschnitt:del] netta",
    "Zum Widerstand der Verstärkung fehlt noch, woher er kommt.":
        "Per [Widerstand:il] del rinforzo manca ancora la provenienza.",
    "Zwei Fugen aussen, die übrigen innen": "Due giunti all’esterno, gli altri all’interno",
    "Zwei Stahlprofile": "Due [Profil:pl] in acciaio",
    "bis zum Hirnholz; unter Zug mindestens 80 mm": "fino [Hirnholz:al]; in trazione almeno 80 mm",
    "der Block mit den Stabdübeln, der ausreisst": "il blocco con [Stabdübel:i] che si strappa",
    (
        "der Punkt auf der Achse des Holzes, an dem V, N und M gelten. Bis zu den Stabdübeln kommt"
        " das Moment V · z dazu"):
        (
            "il punto [Achse:sul] [Holz:del] in cui valgono V, N e M. Per [Stabdübel:i] si "
            "aggiunge [Moment:il] V · z"),
    "der Restquerschnitt unter N und M": "[Querschnitt:il] netta sotto N e M",
    "der Restquerschnitt unter V": "[Querschnitt:il] netta sotto V",
    (
        "die Normalkraft, Zug ist positiv. Unter Druck prüft die App das Knicken der Bleche nicht "
        "und sagt es"):
        (
            "[Normalkraft:il], positivo in trazione. In compressione l’app non controlla "
            "[Knicken:il] [Blech:dei] e lo dice"),
    "die Querkraft, positiv, wenn sie mit dem Hebelarm z Zug unten macht":
        "[Querkraft:il], positiva se con [Hebelarm:il] z produce trazione in basso",
    "ein Moment am Gelenk, positiv mit Zug unten; ohne biegesteifen Anschluss null":
        (
            "[Moment:un] [Gelenk:nel], positivo con trazione in basso; nullo senza collegamento "
            "rigido"),
    "etwa Anprall oder Erdbeben: das Holz trägt mehr, η_t = 1.4":
        "ad esempio un urto o [Erdbeben:un]: [Holz:il] porta di più, η_t = 1.4",
    "feuchtes Holz trägt weniger: jeder Widerstand am Holz geht mit η_w":
        "[Holz:il] umido porta meno: ogni [Widerstand:sg] [Holz:del] contiene η_w",
    "geht über die ganze Höhe des Holzes, üblich 2 mm breiter als das Blech":
        "va su tutta l’altezza [Holz:del], di solito 2 mm più larga [Blech:del]",
    (
        "gleichmässig bekommt jedes Blech gleich viel Holz. Weit daneben gibt die Norm keine "
        "Formel, und die App sagt es"):
        (
            "se è uniforme, ogni [Blech:sg] riceve la stessa quantità di [Holz:sg]. Lontano da ciò"
            " [Norm:il] non dà alcuna formula, e l’app lo dice"),
    "je Kombination die Bemessungswerte am Gelenk":
        "per combinazione [Bemessungswert:i] [Gelenk:nel]",
    "längs der Faser, von Stabdübel zu Stabdübel":
        "parallelamente alla fibratura, da [Stabdübel:sg] a [Stabdübel:sg]",
    (
        "oben und unten ergibt er sich aus der Höhe des Holzes. Ohne Querkraft und Moment darf er "
        "kleiner sein"):
        (
            "in alto e in basso risulta dall’altezza [Holz:del]. Senza [Querkraft:sg] e "
            "[Moment:sg] può essere minore"),
    "quer zur Faser, von Reihe zu Reihe": "perpendicolarmente alla fibratura, da fila a fila",
    (
        "sitzen die Stabdübel nahe am beanspruchten Rand, reissen sie das Holz quer zur Faser auf."
        " Den Widerstand der Verstärkung gibt der Hersteller an"):
        (
            "se [Stabdübel:i] si trovano vicino [Rand:al] sollecitato, fendono [Holz:il] "
            "perpendicolarmente alla fibratura. Il produttore indica [Widerstand:il] del rinforzo"),
    (
        "{holz}, {b:.0f} × {h:.0f} mm: {bleche} {bleche:Schlitzblech|Schlitzbleche} mit {n} "
        "Stabdübeln {duebel}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm: {bleche} {bleche:lamiera interna|lamiere interne} con "
            "{n} [Stabdübel:pl] {duebel}."),
    "Üblich 2 mm mehr als das Blech": "Di solito 2 mm in più [Blech:del]",
    "⌀12 bis ⌀16 aus S235, das Holz ist vorgebohrt": "da ⌀12 a ⌀16 in S235, [Holz:il] è preforato",
    "Abstand der Reihen quer zur Faser":
        "Distanza da una fila all’altra, perpendicolarmente alla fibratura",
    "Breite eines Schlitzes": "Larghezza di un intaglio",
    "Das Blech von {t:.0f} mm passt nicht in den Schlitz von {s:.0f} mm.":
        "[Blech:Il] di {t:.0f} mm non entra nell’intaglio di {s:.0f} mm.",
    "Der Block hält hinten auf Zug, zwischen den Reihen":
        "Il blocco tiene sul retro in trazione, tra una fila e l’altra",
    "Drei Bleche: sechs Scherfugen je Stabdübel":
        "Tre [Blech:pl]: sei superfici di [Schub:sg] per [Stabdübel:sg]",
    "Eigene Teilung": "Disposizione propria degli intagli",
    (
        "Ein bis vier Bleche in Schlitzen im Holz, mit Stabdübeln: für Zug, Druck, Querkraft und "
        "Moment"):
        (
            "Da una a quattro [Blech:pl] in intagli [Holz:nel], con [Stabdübel:pl]: per trazione, "
            "compressione, [Querkraft:sg] e [Moment:sg]"),
    (
        "Für diese Teilung gibt die Norm keine Formel: das Mittelholz ist {v:.1f}-mal so dick wie "
        "das Seitenholz. Es braucht das 2- bis 2.8-Fache – oder überall mindestens {voll:.0f} mm."):
        (
            "[Norm:Il] non dà alcuna formula per questa disposizione: lo spessore [Holz:del] "
            "centrale è {v:.1f} × quello laterale. Serve da 2 a 2.8 × – o almeno {voll:.0f} mm "
            "ovunque."),
    "Lochleibungsfestigkeit längs der Faser, vorgebohrt":
        "[Widerstand:Sg] al [Lochleibung:sg] parallelamente alla fibratura, preforato",
    "Mehrere hintereinander tragen je weniger":
        "Più [Stabdübel:pl] uno dietro l’altro portano ciascuno meno",
    "Mit dem Abstand von der Oberkante des Holzes":
        "Con la distanza [Rand:dal] superiore [Holz:del]",
    "Neben den Schlitzen bleibt kein Holz: es ist {b:.0f} mm breit.":
        "Accanto agli intagli non resta [Holz:sg]: è largo {b:.0f} mm.",
    "Restquerschnitt, ohne Schlitze und Löcher":
        "[Querschnitt:Sg] netta, senza intagli e [Aussparung:pl]",
    "Schlitz": "Intaglio",
    "Vier Bleche: acht Scherfugen je Stabdübel":
        "Quattro [Blech:pl]: otto superfici di [Schub:sg] per [Stabdübel:sg]",
    "Von der Oberkante des Holzes zur obersten Reihe":
        "[Rand:Dal] superiore [Holz:del] alla fila superiore",
    "Zwei Bleche: vier Scherfugen je Stabdübel":
        "Due [Blech:pl]: quattro superfici di [Schub:sg] per [Stabdübel:sg]",
    "Zwei Scherfugen": "Due superfici di [Schub:sg]",
    "jedes Blech gibt zwei Scherfugen mehr, macht aber das Holz dazwischen dünner":
        "ogni [Blech:sg] aggiunge due superfici di [Schub:sg], ma assottiglia [Holz:il] in mezzo",
    "mehrere in einer Reihe tragen je weniger, darum hilft eine Reihe mehr als eine Spalte mehr":
        (
            "più [Stabdübel:pl] in una fila portano ciascuno meno, perciò una fila in più aiuta "
            "più di uno in più in ogni fila"),
}
