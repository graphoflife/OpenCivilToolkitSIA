# Die Sätze aus opencivil/verbindungen/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abstände der Schrauben": "Distanze [Schraube:dei]",
    "Am äussersten Punkt der Naht.": "Nel punto estremo [Naht:del].",
    "An der Naht": "Presso [Naht:il]",
    "Angaben zur Verbindung": "Dati del collegamento",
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
    "{blech}: beide Richtungen zusammen": "{blech}: le due direzioni insieme",
    "{blech}: {riss}": "{blech}: {riss}",
    "Übereinander": "Uno sopra l’altro",
    "Üblich": "Usuale",
    "Ab Oberkante": "[Rand:Dal] superiore",
    "Abscheren der Schrauben": "[Schub:Sg] [Schraube:dei]",
    "Abstand der Schrauben nebeneinander": "Distanza orizzontale [Schraube:dei]",
    "Abstand der Schrauben übereinander": "Distanza verticale [Schraube:dei]",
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
    "Das Holz neben dem Anschluss, auch sein Knicken und Kippen.":
        "[Holz:Il] accanto al collegamento, comprese [Knicken:sg] e [Kippen:sg].",
    "Das Holz zwischen den Blechen ist doppelt so dick wie aussen":
        "[Holz:Il] tra [Blech:i] è spesso il doppio di quello esterno",
    "Das Knicken der Bleche unter Druck.": "[Knicken:Il] [Blech:dei] in compressione.",
    "Das Seitenholz ist dick genug": "[Holz:Il] laterale è abbastanza spesso",
    "Davon reisst das Holz auf": "Di cui la parte che fende [Holz:il]",
    "Der Abstand {zeichen} im Blech ist zu klein: mindestens {ab:.0f} mm.":
        "La distanza {zeichen} [Blech:nel] è troppo piccola: almeno {ab:.0f} mm.",
    "Des ganzen Anschlusses, mit der Holzfeuchte – für eine Feder im Balkensystem":
        "Dell’intero collegamento, con l’umidità [Holz:del] – per una molla [Balkensystem:nel]",
    "Dicke des Mittelholzes": "Spessore [Holz:del] centrale",
    "Dicke des Seitenholzes": "Spessore [Holz:del] laterale",
    "Dicke eines Schlitzblechs": "Spessore di [Schlitzblech:un]",
    (
        "Die Stabdübel sind gleich lang wie das Holz breit, das Holz ist vorgebohrt, und das Loch "
        "im Blech ist 1 mm grösser als der Stabdübel ({stelle})."):
        (
            "[Stabdübel:I] sono lunghi quanto [Holz:il] è largo, [Holz:il] è preforato, e "
            "[Aussparung:il] [Blech:nel] è 1 mm più grande [Stabdübel:del] ({stelle})."),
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
    "Dünner bricht nur das Holz": "Se è più sottile, si rompe solo [Holz:il]",
    "Ein Blech in der Mitte: das Übliche bis etwa 160 mm Holzbreite":
        (
            "Una [Blech:sg] al centro: la soluzione usuale fino a circa 160 mm di larghezza "
            "[Holz:del]"),
    "Ein Holz an Blechen aus Stahl": "[Holz:Sg] su [Blech:pl] d’acciaio",
    "Etwa Vollgewindeschrauben quer zur Faser, mit ihrem Widerstand vom Hersteller":
        (
            "Ad esempio [Vollgewindeschraube:pl] perpendicolari alla fibratura, con la loro "
            "[Widerstand:sg] fornita dal produttore"),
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
    "Längs der Faser": "Parallelamente alla fibratura",
    "Mit Verstärkung": "Con rinforzo",
    "Mit der Dicke t_1 des Seitenholzes": "Con lo spessore t_1 [Holz:del] laterale",
    "Moment im Holz, um den Schwerpunkt des Restquerschnitts":
        "[Moment:Sg] [Holz:nel], attorno [Schwerpunkt:al] [Querschnitt:del] netta",
    "Nach Tabelle 20 der SIA 265, quer zur Faser 4 statt 3 Durchmesser":
        (
            "Secondo la tabella 20 della SIA 265, perpendicolarmente alla fibratura 4 invece di 3 "
            "diametri"),
    "Nur das Holz selbst": "Solo [Holz:il] stesso",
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
    "Verstärkung": "Rinforzo",
    "Verstärkung gegen Querzug nach: {quelle}.": "Rinforzo contro [Querzug:il] secondo: {quelle}.",
    "Vom Gelenk bis zum Hirnholz": "[Gelenk:Dal] [Hirnholz:al]",
    "Von der vordersten Spalte bis zum Hirnholz":
        "Dalla prima colonna di [Stabdübel:pl] [Hirnholz:al]",
    "Widerstand der Verstärkung gegen Querzug, als Bemessungswert":
        "[Widerstand:Sg] del rinforzo contro [Querzug:il], come [Bemessungswert:sg]",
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
    (
        "oben und unten ergibt er sich aus der Höhe des Holzes. Ohne Querkraft und Moment darf er "
        "kleiner sein"):
        (
            "in alto e in basso risulta dall’altezza [Holz:del]. Senza [Querkraft:sg] e "
            "[Moment:sg] può essere minore"),
    "quer zur Faser, von Reihe zu Reihe": "perpendicolarmente alla fibratura, da fila a fila",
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
    "Fussplatte|stahl": "[Fussplatte:Sg]",
    "Dicke der Fussplatte|stahl": "Spessore [Fussplatte:del]",
    "Am Rand": "Vicino [Rand:al]",
    "Am Zylinder, aus dem Datenblatt; mindestens 20 N/mm²":
        "Su cilindro, dalla scheda tecnica; almeno 20 N/mm²",
    "Ansicht, in der Richtung von V": "Prospetto, nella direzione di V",
    "Beton vor der Knagge": "[Beton:Sg] davanti [Knagge:al]",
    "Breite der Fussplatte, in der Richtung der Flansche":
        "Larghezza [Fussplatte:del], nella direzione [Flansch:dei]",
    "Breite der Platte": "Larghezza [Fussplatte:del]",
    "Breite des Betons": "Larghezza [Beton:del]",
    "Breite des Betons unter der Stütze, in der Richtung der Flansche":
        "Larghezza [Beton:del] sotto [Stütze:il], nella direzione [Flansch:dei]",
    (
        "Darunter eine Knagge aus {profil}, ihr Steg in der Richtung von V, aus dem Stahl der "
        "Platte."):
        (
            "Sotto, [Knagge:un] in {profil}, con [Steg:il] nella direzione di V, dell’acciaio "
            "[Fussplatte:del]."),
    "Das Ende der Stütze ist eben gesägt und liegt auf: die Naht hält nur noch quer":
        (
            "L’estremità [Stütze:del] è segata piana e poggia: [Naht:il] tiene ormai solo "
            "trasversalmente"),
    (
        "Das Fundament selbst: Biegung, Durchstanzen und die Bewehrung gegen den Querzug unter der"
        " Platte."):
        (
            "[Fundament:Il] stessa: [Biegung:sg], [Durchstanzen:sg] e [Bewehrung:il] contro la "
            "trazione trasversale sotto [Fussplatte:il]."),
    "Der Ausbruch der Betonkante vor der Knagge, und wie der Beton ihre Kraft weiter trägt.":
        (
            "Il distacco [Rand:del] [Beton:del] davanti [Knagge:al], e come [Beton:il] trasmette "
            "la sua forza."),
    "Der Beton ist schmaler als die Fussplatte: {zeichen} muss mindestens {ab:.0f} mm sein.":
        "[Beton:Il] è più stretto [Fussplatte:del]: {zeichen} deve essere almeno {ab:.0f} mm.",
    (
        "Der Druck geht über Kontakt in die Fussplatte: das Ende der Stütze liegt eben auf "
        "({stelle})."):
        (
            "La compressione passa per contatto [Fussplatte:nel]: l’estremità [Stütze:del] poggia "
            "piana ({stelle})."),
    "Der Mörtel gehört dazu, zählt aber nicht": "[Mörtel:Il] ne fa parte, ma non conta",
    "Dicke der Kehlnaht rings um die Knagge": "Spessore [Kehlnaht:del] tutt’attorno [Knagge:al]",
    "Dicke der Kehlnaht rings um die Stütze": "Spessore [Kehlnaht:del] tutt’attorno [Stütze:al]",
    "Dicke der Mörtelfuge": "Spessore del giunto di [Mörtel:sg]",
    "Dicke der Platte": "Spessore [Fussplatte:del]",
    "Die Anker: sie halten den Fuss beim Montieren und zählen hier nicht.":
        "[Ankerschraube:I]: tengono il piede durante il montaggio e qui non contano.",
    (
        "Die Aussparung um die Knagge ist mit dem Mörtel vergossen, und der Beton nimmt ihre Kraft"
        " mit seiner Bewehrung auf ({stelle})."):
        (
            "La tasca attorno [Knagge:al] è riempita con [Mörtel:il], e [Beton:il] assorbe la sua "
            "forza con la propria [Bewehrung:sg] ({stelle})."),
    (
        "Die Fussplatte ist zu klein: {zeichen} muss für {profil} und ihre Naht mindestens "
        "{ab:.0f} mm sein."):
        (
            "[Fussplatte:Il] è troppo piccola: {zeichen} deve essere almeno {ab:.0f} mm per "
            "{profil} e la sua [Naht:sg]."),
    "Die Kehlnaht ringsum trägt den ganzen Druck":
        "[Kehlnaht:Il] tutt’attorno porta tutta la compressione",
    "Die Knagge geht durch den ganzen Beton: l_K muss weniger als {bis:.0f} mm sein.":
        "[Knagge:Il] attraversa tutto [Beton:il]: l_K deve essere minore di {bis:.0f} mm.",
    "Die Knagge steckt ganz im Mörtel: l_K muss mehr als {ab:.0f} mm sein.":
        "[Knagge:Il] si trova interamente [Mörtel:nel]: l_K deve superare {ab:.0f} mm.",
    "Die Knagge {profil} hat mit ihrer Naht unter der Fussplatte keinen Platz.":
        "[Knagge:Il] {profil} con la sua [Naht:sg] non trova posto sotto [Fussplatte:il].",
    "Die Platte reibt auf dem Mörtel: es zählt nur der Druck, der gleichzeitig wirkt":
        (
            "[Fussplatte:Il] sfrega [Mörtel:sul]: conta solo la compressione che agisce "
            "contemporaneamente"),
    "Die Stütze biegt sich um ihre schwache Achse, etwa in einem Verband":
        "[Stütze:Il] si inflette attorno al suo [Achse:sg] debole, ad esempio in un controvento",
    "Die Stütze biegt sich um ihre starke Achse":
        "[Stütze:Il] si inflette attorno al suo [Achse:sg] forte",
    "Die Stütze selbst, auch ihr Knicken.": "[Stütze:Il] stesso, compresa la sua [Knicken:sg].",
    "Druck gegen Widerstand": "Compressione contro [Widerstand:sg]",
    "Druck unter der Fussplatte": "Compressione sotto [Fussplatte:il]",
    "Druckfestigkeit des Mörtels, charakteristisch":
        "[Druckfestigkeit:Sg] [Mörtel:del], caratteristica",
    "Druckfestigkeit des Mörtels, gerechnet wie Beton":
        "[Druckfestigkeit:Sg] [Mörtel:del], calcolata come per [Beton:il]",
    "Durch Reibung.": "Per attrito.",
    "Ein Bauteil aus Stahl auf oder an Beton": "Un elemento d’acciaio su o contro [Beton:il]",
    "Ein Stück I-Profil unter der Platte drückt gegen den Beton und hält V allein":
        (
            "Un pezzo di [Profil:sg] a I sotto [Fussplatte:il] preme contro [Beton:il] e tiene V "
            "da solo"),
    "Eine Mörtelfuge soll höchstens 15 % ihrer Breite dick sein, hier {bis:.0f} mm ({stelle}).":
        (
            "Un giunto di [Mörtel:sg] deve avere uno spessore al massimo del 15 % della sua "
            "larghezza, qui {bis:.0f} mm ({stelle})."),
    "Flansche der Knagge": "[Flansch:Pl] [Knagge:del]",
    "Fläche der Fussplatte": "Area [Fussplatte:del]",
    "Fläche, die drückt": "Area che preme",
    "Für Stahl auf Mörtel nennen SIA 262 und SIA 263 keinen Wert":
        "Per l’acciaio su [Mörtel:sg], la SIA 262 e la SIA 263 non danno alcun valore",
    "Gelenkig: eine Fussplatte auf Mörtel, die Querkraft durch Reibung oder über eine Knagge":
        (
            "Incernierato: [Fussplatte:un] su [Mörtel:sg], [Querkraft:il] per attrito o tramite "
            "[Knagge:un]"),
    "Grundriss, mit der Fläche, die drückt": "[Grundriss:Sg], con l’area che preme",
    "Hebelarm bis zur Mitte des Drucks vor der Knagge":
        "[Hebelarm:Sg] fino al centro della pressione davanti [Knagge:al]",
    "Höchstens 15 % der kleineren Seite der Platte":
        "Al massimo il 15 % del lato minore [Fussplatte:del]",
    "Höhe des Betons": "Altezza [Beton:del]",
    "Höhe des Betons unter der Stütze": "Altezza [Beton:del] sotto [Stütze:il]",
    "In der Richtung der Flansche": "Nella direzione [Flansch:dei]",
    "In der Richtung der Flansche, die Stütze in der Mitte":
        "Nella direzione [Flansch:dei], [Stütze:il] al centro",
    "In der Richtung des Stegs": "Nella direzione [Steg:del]",
    "In der Richtung des Stegs, die Stütze in der Mitte":
        "Nella direzione [Steg:del], [Stütze:il] al centro",
    "Je dicker, desto weiter drückt sie neben Flansch und Steg":
        "Più è spessa, più lontano preme accanto [Flansch:al] e [Steg:al]",
    "Kehlnähte am Fuss": "[Kehlnaht:Pl] al piede",
    "Knagge": "[Knagge:Sg]",
    "Knagge: Kraft je Länge am Steg, aus V": "[Knagge:Sg]: forza per lunghezza [Steg:sul], da V",
    "Knagge: Kraft je Länge an einem Flansch, aus dem Moment":
        "[Knagge:Sg]: forza per lunghezza su [Flansch:un], [Moment:dal]",
    "Länge der Fussplatte, in der Richtung des Stegs":
        "Lunghezza [Fussplatte:del], nella direzione [Steg:del]",
    "Länge der Knagge": "Lunghezza [Knagge:del]",
    "Länge der Knagge ab der Fussplatte": "Lunghezza [Knagge:del] a partire [Fussplatte:dal]",
    "Länge der Platte": "Lunghezza [Fussplatte:del]",
    "Länge des Betons": "Lunghezza [Beton:del]",
    "Länge des Betons unter der Stütze, in der Richtung des Stegs":
        "Lunghezza [Beton:del] sotto [Stütze:il], nella direzione [Steg:del]",
    "Längs der Flansche": "Lungo [Flansch:i]",
    "Längs des Stegs": "Lungo [Steg:il]",
    "M aus der Knagge [kNm]": "M [Knagge:dal] [kNm]",
    "Moment in der Knagge an der Fussplatte": "[Moment:Sg] [Knagge:nel], presso [Fussplatte:il]",
    "Moment, das ihre Flansche tragen": "[Moment:Sg] portato dalle sue [Flansch:pl]",
    "Mörtel": "[Mörtel:Sg]",
    "Mörtel und Beton": "[Mörtel:Sg] e [Beton:sg]",
    "Mörtelfestigkeit": "[Druckfestigkeit:Sg] [Mörtel:del]",
    "Mörtelfuge": "Giunto di [Mörtel:sg]",
    "Naht am Flansch der Knagge": "[Naht:Sg] [Flansch:sul] [Knagge:del]",
    "Naht am Steg der Knagge": "[Naht:Sg] [Steg:sul] [Knagge:del]",
    "Naht an der Stütze": "[Naht:Sg] [Stütze:sul]",
    "Naht der Knagge": "[Naht:Sg] [Knagge:del]",
    "Naht in der Richtung von V: an beiden Flanschen":
        "[Naht:Sg] nella direzione di V: su entrambe le [Flansch:pl]",
    "Naht in der Richtung von V: beidseits des Stegs":
        "[Naht:Sg] nella direzione di V: su entrambi i lati [Steg:del]",
    "Naht rings um die Stütze": "[Naht:Sg] tutt’attorno [Stütze:al]",
    "Normalkraft je Länge, auf die Naht ringsum":
        "[Normalkraft:Sg] per lunghezza, [Naht:sul] tutt’attorno",
    "Ohne Druck gibt es keine Reibung: V braucht eine Knagge.":
        "Senza compressione non c’è attrito: V richiede [Knagge:un].",
    "Querkraft am Fuss": "[Querkraft:Sg] al piede",
    "Querkraft gegen Druck vor der Knagge":
        "[Querkraft:Sg] contro la pressione davanti [Knagge:al]",
    "Querkraft gegen Reibung": "[Querkraft:Sg] contro attrito",
    "Querkraft je Länge, auf die Nähte in ihrer Richtung":
        "[Querkraft:Sg] per lunghezza, sulle [Naht:pl] nella sua direzione",
    "Querkraft, die ihr Steg trägt": "[Querkraft:Sg] portata dalla sua [Steg:sg]",
    "Reibbeiwert": "Coefficiente d’attrito",
    "Reibbeiwert zwischen Fussplatte und Mörtel":
        "Coefficiente d’attrito tra [Fussplatte:il] e [Mörtel:il]",
    "Reibung": "Attrito",
    "Reibung unter der Fussplatte, mit dem Druck dieser Kombination":
        "Attrito sotto [Fussplatte:il], con la compressione di questa combinazione",
    "Rings um die Stütze": "Tutt’attorno [Stütze:al]",
    "So weit neben Flansch und Steg drückt die Platte, elastisch":
        "Fin dove [Fussplatte:il] preme accanto [Flansch:al] e [Steg:al], elasticamente",
    "So weit neben dem Steg drückt der Flansch der Knagge, elastisch":
        "Fin dove [Flansch:il] [Knagge:del] preme accanto [Steg:al], elasticamente",
    "Stahl–Beton": "Acciaio–[Beton:sg]",
    "Steg der Knagge": "[Steg:Sg] [Knagge:del]",
    "Streifen am Rand, der nicht drückt: der Rest hat dort seinen Schwerpunkt":
        "Striscia [Rand:al] che non preme: il resto ha lì il suo [Schwerpunkt:sg]",
    "Streifen unter dem Steg, Breite": "Striscia sotto [Steg:il], larghezza",
    "Streifen unter dem Steg, Länge zwischen den Flanschstreifen":
        "Striscia sotto [Steg:il], lunghezza tra le strisce [Flansch:dei]",
    "Streifen unter einem Flansch, Länge": "Striscia sotto [Flansch:un], lunghezza",
    "Streifen unter einem Flansch, Tiefe": "Striscia sotto [Flansch:un], profondità",
    "Tiefe der Knagge im Beton, ohne den Mörtel":
        "Profondità [Knagge:del] [Beton:nel], senza [Mörtel:il]",
    "Unter Flanschen und Steg der Stütze.": "Sotto [Flansch:i] e [Steg:il] [Stütze:del].",
    "Was die Naht quer zur Stütze mindestens hält":
        "Quanto [Naht:il] tiene almeno trasversalmente [Stütze:al]",
    "Was die wirksame Fläche trägt": "Quanto porta l’area efficace",
    "Was unter der Platte drücken darf: Beton oder Mörtel":
        "Pressione ammessa sotto [Fussplatte:il]: [Beton:sg] o [Mörtel:sg]",
    "Was vor der Knagge drücken darf: Beton oder Verguss, ohne Erhöhung":
        "Pressione ammessa davanti [Knagge:al]: [Beton:sg] o riempimento, senza aumento",
    "Wie die Knagge die Fussplatte biegt.": "Come [Knagge:il] inflette [Fussplatte:il].",
    "Wie weit der Druck neben die Mitte rückt": "Di quanto la compressione si sposta dal centro",
    "Wirksame Breite der Knagge": "Larghezza efficace [Knagge:del]",
    (
        "das Ende der Stütze muss eben aufliegen; die Naht hält dann V, mindestens aber 2.5 % des "
        "Drucks quer dazu"):
        (
            "l’estremità [Stütze:del] deve poggiare piana; [Naht:il] tiene allora V, ma almeno il "
            "2.5 % della compressione trasversalmente"),
    (
        "der Beton unter der Stütze. Ist er grösser als die Platte, trägt er unter ihr mehr als "
        "f_cd, höchstens dreimal so viel"):
        (
            "[Beton:il] sotto [Stütze:il]. Se è più grande [Fussplatte:del], sotto di essa porta "
            "più di f_cd, al massimo il triplo"),
    "die Kehlnaht trägt den ganzen Druck": "[Kehlnaht:il] porta tutta la compressione",
    (
        "die Knagge gibt V tiefer ab, als es ankommt. Der Druck rückt darum ein wenig neben die "
        "Mitte; ist er zu klein dafür, braucht es Anker"):
        (
            "[Knagge:il] trasmette V più in basso di dove arriva. La compressione si sposta perciò"
            " un po’ dal centro; se è troppo piccola, servono [Ankerschraube:pl]"),
    (
        "eine dünne Platte biegt sich neben Flansch und Steg weg und drückt dort nicht: je dicker,"
        " desto grösser die Fläche, die trägt"):
        (
            "una [Fussplatte:sg] sottile si piega via accanto [Flansch:al] e [Steg:al] e lì non "
            "preme: più è spessa, più grande è l’area che porta"),
    "er zählt mit 60 % seiner Festigkeit und ist oft schwächer als der Beton darunter":
        (
            "conta con il 60 % della sua [Druckfestigkeit:sg] ed è spesso più debole [Beton:del] "
            "sottostante"),
    "je Kombination die Bemessungswerte an der Unterkante der Fussplatte":
        "per combinazione [Bemessungswert:i] alla faccia inferiore [Fussplatte:del]",
    "sie hält V allein, die Reibung zählt nicht dazu. Ihr Steg liegt in der Richtung von V":
        "tiene V da sola, l’attrito non si aggiunge. La sua [Steg:sg] è nella direzione di V",
    (
        "sie zählt nur mit dem Druck derselben Kombination: es braucht auch eine mit dem kleinsten"
        " N, das mit V zusammen wirkt"):
        (
            "conta solo con la compressione della stessa combinazione: ne serve anche una con il "
            "più piccolo N che agisce insieme a V"),
    (
        "steht die Stütze nicht in der Mitte, zählt je Richtung der doppelte Abstand von ihrer "
        "Achse zum näheren Rand"):
        (
            "se [Stütze:il] non è al centro, in ogni direzione conta il doppio della distanza dal "
            "suo [Achse:sg] [Rand:al] più vicino"),
    (
        "{stuetze} auf einer Fussplatte {h_p:.0f} × {b_p:.0f} × {t:.0f} mm, auf {t_m:.0f} mm "
        "Mörtel. N und V gelten an der Unterkante der Platte."):
        (
            "{stuetze} su [Fussplatte:un] di {h_p:.0f} × {b_p:.0f} × {t:.0f} mm, su {t_m:.0f} mm "
            "di [Mörtel:sg]. N e V valgono alla faccia inferiore [Fussplatte:del]."),
    "Über Kontakt": "Per contatto",
    "Über die Naht": "Tramite [Naht:il]",
    "Abstand der Schrauben von der Schwerachse": "Distanza [Schraube:dei] [Schwerachse:dal]",
    (
        "An der Naht teilt sich N nach dem Winkel α: N · sin α quer zu ihr, N · cos α längs. Liegt"
        " ihre Mitte neben der Systemlinie, kommt das Moment N · sin α · e_N dazu."):
        (
            "Presso [Naht:il], N si scompone secondo l’angolo α: N · sin α perpendicolarmente, N ·"
            " cos α lungo di essa. Se il suo centro è accanto [Systemlinie:al], si aggiunge "
            "[Moment:il] N · sin α · e_N."),
    "Anteil längs des Stabs, aus N und M": "Componente lungo [Stab:il], da N e M",
    "Anteil quer zum Stab, aus V und M": "Componente perpendicolare [Stab:al], da V e M",
    "Auf den Schrauben": "Sui [Schraube:pl]",
    "Auf der Schwerachse": "Sull’[Schwerachse:sg]",
    "Breite am Ende": "Larghezza all’estremità",
    "Breite des Blechs an seinem Ende, quer zum Stab":
        "Larghezza [Blech:del] alla sua estremità, perpendicolarmente [Stab:al]",
    "Breite des Flachstahls": "Larghezza del piatto",
    "Breite, die im Knotenblech an der hintersten Schraube trägt":
        "Larghezza che porta nel [Knotenblech:sg] presso [Schraube:il] più arretrato",
    "Das Knicken des Stabs.": "[Knicken:Il] [Stab:del].",
    "Der Gurt oder die Stütze an der Naht.": "Il corrente o [Stütze:il] presso [Naht:il].",
    "Der kürzere": "Il più corto",
    "Der kürzere Schenkel liegt am Blech": "Il lato più corto è contro [Blech:il]",
    "Der längere": "Il più lungo",
    "Der längere Schenkel liegt am Blech": "Il lato più lungo è contro [Blech:il]",
    "Dicke des Flachstahls": "Spessore del piatto",
    "Dicke des Knotenblechs": "Spessore [Knotenblech:del]",
    "Die Biegung des Stabs, weil seine Schrauben neben der Schwerachse sitzen.":
        "[Biegung:Il] [Stab:del], perché i suoi [Schraube:pl] sono accanto [Schwerachse:al].",
    (
        "Die Kraft des Stabs liegt auf den Schrauben. Das Moment aus ihrem Abstand zur Schwerachse"
        " gehört in den Nachweis des Stabs."):
        (
            "La forza [Stab:del] passa per [Schraube:i]. [Moment:Il] dovuto alla loro distanza "
            "[Schwerachse:dal] va nella [Nachweis:sg] [Stab:del]."),
    (
        "Die Kraft des Stabs liegt auf seiner Schwerachse. Die Schrauben sitzen daneben und tragen"
        " dazu das Moment N · e_r."):
        (
            "La forza [Stab:del] passa per il suo [Schwerachse:sg]. [Schraube:I] sono accanto e "
            "portano in più [Moment:il] N · e_r."),
    (
        "Die Schrauben sitzen auf der Ausrundung des Winkels: das Wurzelmass w muss mindestens "
        "{ab:.0f} mm sein."):
        (
            "[Schraube:I] sono sul raccordo [Winkelprofil:del]: la distanza di truschino w deve "
            "essere almeno {ab:.0f} mm."),
    "Die Schrauben sitzen in der Mitte": "[Schraube:I] sono al centro",
    (
        "Die Schrauben tragen dazu das Moment aus ihrem Abstand zur Schwerachse, auf der sicheren "
        "Seite"):
        (
            "[Schraube:I] portano in più [Moment:il] dovuto alla loro distanza [Schwerachse:dal], "
            "a favore di sicurezza"),
    "Die Schrauben tragen nur N; das Moment trägt der Stab, in seinem eigenen Nachweis":
        "[Schraube:I] portano solo N; [Stab:il] porta [Moment:il], nella propria [Nachweis:sg]",
    "Ein Schenkel liegt am Knotenblech": "Un lato è contro [Knotenblech:il]",
    (
        "Ein Winkel oder Flachstahl eines Verbands, mit einer Reihe Schrauben an einem "
        "angeschweissten Blech: für Zug und Druck"):
        (
            "[Winkelprofil:Un] o un piatto di un controvento, con una fila di [Schraube:pl] su una "
            "[Blech:sg] saldata: per trazione e compressione"),
    "Ende des Stabs": "Estremità [Stab:del]",
    "Knotenblech": "[Knotenblech:Sg]",
    "Knotenblech und Naht": "[Knotenblech:Sg] e [Naht:sg]",
    "Länge der Naht": "Lunghezza [Naht:del]",
    "Längs der Naht [kN]": "Lungo [Naht:il] [kN]",
    "Naht bis Stab": "[Naht:Dal] [Stab:al]",
    (
        "Naht und Blech passen so nicht zusammen: das Blech muss neben dem Stab von der Naht bis "
        "zu seinem Ende reichen."):
        (
            "[Naht:Il] e [Blech:il] così non vanno insieme: accanto [Stab:al], [Blech:il] deve "
            "andare [Naht:dal] alla sua estremità."),
    "Neben der Ausrundung muss der Schlüssel Platz haben":
        "La chiave deve avere spazio accanto al raccordo",
    "Null, wo die Systemlinie die Mitte der Naht trifft; positiv zum Stab hin":
        "Zero dove [Systemlinie:il] incontra il centro [Naht:del]; positivo verso [Stab:il]",
    "Nur für Zug: unter Druck knickt er früh":
        "Solo per trazione: in compressione si instabilizza presto",
    "Ob neben der Ausrundung des Winkels Platz für den Schlüssel ist.":
        "Se accanto al raccordo [Winkelprofil:del] c’è spazio per la chiave.",
    "Quer zur Naht [kN]": "Perpendicolare [Naht:al] [kN]",
    "Schraubenreihe": "Fila di [Schraube:pl]",
    "Stahl an der Naht": "Acciaio presso [Naht:il]",
    "Systemlinie": "[Systemlinie:Sg]",
    "Versatz der Naht": "Scostamento [Naht:del]",
    "Vom Rücken des Winkels zu den Schrauben": "Dal dorso [Winkelprofil:del] ai [Schraube:pl]",
    "Vom Rücken des Winkels zu seiner Schwerachse":
        "Dal dorso [Winkelprofil:del] al suo [Schwerachse:sg]",
    "Von der Naht zum Ende des Stabs, auf der Systemlinie":
        "[Naht:Dal] all’estremità [Stab:del], [Systemlinie:sul]",
    "Von der Systemlinie zur Mitte der Naht, längs der Naht":
        "[Systemlinie:Dal] al centro [Naht:del], lungo [Naht:il]",
    "Winkel|stahlprofil": "[Winkelprofil:Sg]",
    "Wurzelmass": "Distanza di truschino",
    "Zwei Stäbe": "Due [Stab:pl]",
    "an der Naht": "presso [Naht:il]",
    (
        "der Winkel zwischen Stab und Naht, und auf der Systemlinie der Abstand von der Naht bis "
        "zum Stab"):
        (
            "l’angolo tra [Stab:il] e [Naht:il], e [Systemlinie:sul] la distanza [Naht:dal] "
            "[Stab:al]"),
    "der volle Querschnitt fliesst": "[Querschnitt:il] piena si snerva",
    (
        "die Linie des Stabs im Fachwerk. Auf der Schwerachse bekommen die Schrauben ein Moment "
        "dazu, weil sie daneben sitzen: das ist die sichere Seite. Auf den Schrauben bekommt es "
        "der Stab"):
        (
            "la linea [Stab:del] nella [Fachwerk:sg]. Sull’[Schwerachse:sg], [Schraube:i] ricevono"
            " in più [Moment:un], perché sono accanto: è a favore di sicurezza. Sui [Schraube:pl],"
            " lo riceve [Stab:il]"),
    "ein Block reisst aus dem Schenkel": "un blocco si strappa dal lato",
    "im Streifen hinter den Schrauben": "nella striscia dietro [Schraube:i]",
    "liegt die Mitte der Naht neben der Systemlinie, bekommt die Naht ein Moment":
        "se il centro [Naht:del] è accanto [Systemlinie:al], [Naht:il] riceve [Moment:un]",
    (
        "mindestens zwei, damit sich der Stab nicht dreht. Mehr Schrauben machen auch den Streifen"
        " breiter, der im Blech trägt"):
        (
            "almeno due, perché [Stab:il] non ruoti. Più [Schraube:pl] allargano anche la striscia"
            " che porta nella [Blech:sg]"),
    "vom Ende des Stabs zur ersten Schraube": "dall’estremità [Stab:del] al primo [Schraube:sg]",
    (
        "vom Rücken des Winkels zu den Schrauben; sie sitzen weit genug neben der Ausrundung, dass"
        " der Schlüssel Platz hat"):
        (
            "dal dorso [Winkelprofil:del] ai [Schraube:pl]; sono abbastanza lontani dal raccordo "
            "da lasciare spazio alla chiave"),
    "von Schraube zu Schraube, längs des Stabs":
        "da [Schraube:sg] a [Schraube:sg], lungo [Stab:il]",
    "von der letzten Schraube zum Ende des Blechs":
        "dall’ultimo [Schraube:sg] all’estremità [Blech:del]",
    "{blech}: Kraft in einem von {anzahl}": "{blech}: forza in uno dei {anzahl}",
    "{blech}: Lochleibung längs des Stabs": "{blech}: [Lochleibung:sg] lungo [Stab:il]",
    "{blech}: Lochleibung quer zum Stab": "{blech}: [Lochleibung:sg] perpendicolarmente [Stab:al]",
    "Abstand der Schrauben längs des Stabs": "Distanza tra [Schraube:i] lungo [Stab:il]",
    "Auf einer Seite des Blechs: jede Schraube schert einmal ab":
        "Su un lato [Blech:del]: ogni [Schraube:sg] lavora con una sola superficie di [Schub:sg]",
    "Beidseits des Blechs: jede Schraube schert zweimal ab":
        (
            "Su entrambi i lati [Blech:del]: ogni [Schraube:sg] lavora con due superfici di "
            "[Schub:sg]"),
    "Der Stab stösst mit einer Ecke an die Naht: g muss mindestens {ab:.0f} mm sein.":
        "[Ecke:Un] [Stab:del] urta [Naht:il]: g deve essere almeno {ab:.0f} mm.",
    (
        "Die Schrauben klemmen {dicke:.0f} mm, mehr als fünfmal ihren Durchmesser: dann braucht es"
        " vorgespannte hochfeste ({stelle})."):
        (
            "[Schraube:I] serrano {dicke:.0f} mm, più del quintuplo del loro diametro: allora ne"
            " servono ad alta [Widerstand:sg], precaricati ({stelle})."),
    (
        "Eine Schraube liegt nur {ist:.0f} mm vom Rand des Knotenblechs, mindestens sind es "
        "{ab:.0f} mm ({stelle}). Ein breiteres Blech oder eine längere Naht hilft."):
        (
            "[Schraube:Un] è a soli {ist:.0f} mm [Rand:dal] [Knotenblech:del]; il minimo è "
            "{ab:.0f} mm ({stelle}). Una [Blech:sg] più larga o una [Naht:sg] più lunga aiuta."),
    (
        "Im Knotenblech bleibt neben der hintersten Schraube nichts, das trägt: mehr Schrauben "
        "oder ein grösserer Abstand p_1 helfen."):
        (
            "Nel [Knotenblech:sg] non resta nulla che porti accanto [Schraube:al] più arretrato: "
            "più [Schraube:pl] o una distanza p_1 maggiore aiutano."),
    (
        "Im Knotenblech breitet sich die Kraft ab der vordersten Schraube unter 30° aus, höchstens"
        " bis zum näheren Rand; c ist der Abstand bis dorthin."):
        (
            "Nel [Knotenblech:sg] la forza si diffonde a 30° [Schraube:dal] più avanzato, al "
            "massimo fino [Rand:al] più vicino; c è la distanza fin lì."),
    "Kraft je Scherfuge": "Forza per superficie di [Schub:sg]",
    "M16 bis M24 in 8.8, das Gewinde in der Scherfuge, in einer Reihe längs des Stabs":
        (
            "Da M16 a M24 in 8.8, la filettatura nella superficie di [Schub:sg], in una fila lungo"
            " [Stab:il]"),
    "Randabstand zum Ende des Stabs": "Distanza [Rand:dal], all’estremità [Stab:del]",
    "Riss durch die hinterste Schraube": "[Bruch:Sg] attraverso [Schraube:il] più arretrato",
    "Riss durch die vorderste Schraube": "[Bruch:Sg] attraverso [Schraube:il] più avanzato",
    "Schnitt durch die Schrauben": "[Schnitt:Sg] attraverso [Schraube:i]",
    "Winkel zur Naht": "Inclinazione con [Naht:il]",
    "Winkel zwischen Stab und Naht": "Inclinazione tra [Stab:il] e [Naht:il]",
    (
        "beidseits des Blechs: die Schrauben scheren zweimal ab, und nichts sitzt neben der Mitte "
        "des Blechs"):
        (
            "su entrambi i lati [Blech:del]: [Schraube:i] lavorano con due superfici di "
            "[Schub:sg], e nulla è spostato dal centro [Blech:del]"),
    (
        "der Gurt oder die Stütze, an die das Blech geschweisst ist. Das Bauteil selbst prüft die "
        "App nicht"):
        (
            "il corrente o [Stütze:il] a cui è saldata [Blech:il]. L’app non controlla "
            "l’[Bauteil:sg] stesso"),
    "je Kombination die Bemessungswerte der Kraft im Stab":
        "per ogni combinazione, [Bemessungswert:i] della forza nell’[Stab:sg]",
    (
        "so breit ist das Blech an seinem Ende, und so lang die Naht; dazwischen sind die Ränder "
        "gerade"):
        (
            "la larghezza [Blech:del] alla sua estremità, e la lunghezza [Naht:del]; tra le due "
            "[Rand:i] sono dritti"),
    (
        "{stab} an einem Knotenblech von {t:.0f} mm, mit {n} Schrauben {schraube} hintereinander, "
        "einschnittig."):
        (
            "{stab} su [Knotenblech:un] di {t:.0f} mm, con {n} [Schraube:pl] {schraube} in fila, "
            "con una sola superficie di [Schub:sg]."),
    (
        "{stab} beidseits eines Knotenblechs von {t:.0f} mm, mit {n} Schrauben {schraube} "
        "hintereinander, zweischnittig."):
        (
            "{stab} su entrambi i lati di [Knotenblech:un] di {t:.0f} mm, con {n} [Schraube:pl] "
            "{schraube} in fila, con due superfici di [Schub:sg]."),
    "Beidseits des Stegs, über die ganze Höhe der Platte":
        "Su entrambi i lati [Steg:del], su tutta l’altezza [Stirnplatte:del]",
    (
        "Der {traeger} passt mit seiner Platte nicht zwischen die Flansche des {profil}: dort sind"
        " {platz:.0f} mm frei, er braucht {breit:.0f} mm."):
        (
            "Il {traeger} con la sua [Stirnplatte:sg] non entra tra [Flansch:i] del {profil}: lì "
            "sono liberi {platz:.0f} mm, gliene servono {breit:.0f} mm."),
    "Dicke der Kehlnaht, auf jeder Seite des Stegs":
        "Spessore [Kehlnaht:del], su ogni lato [Steg:del]",
    "Dicke der Stirnplatte": "Spessore [Stirnplatte:del]",
    "Die Muttern haben neben dem Steg keinen Platz: w muss mindestens {ab:.0f} mm sein.":
        "I dadi non hanno spazio accanto [Steg:al]: w deve essere almeno {ab:.0f} mm.",
    (
        "Die Naht ist schwächer als der Steg: erst ab a = {voll:.1f} mm fliesst der Steg vor ihr. "
        "Verdreht sich der Träger stark, reisst sie zuerst."):
        (
            "[Naht:Il] è più debole [Steg:del]: solo a partire da a = {voll:.1f} mm [Steg:il] si "
            "snerva prima di essa. Se [Träger:il] ruota molto, [Naht:il] si rompe per prima."),
    (
        "Die Platte ist dicker als der halbe Durchmesser der Schrauben: sie biegt sich wenig, und "
        "der Anschluss spannt den Träger etwas ein. Bis {bis:.0f} mm bleibt er weich."):
        (
            "[Stirnplatte:Il] è più spessa della metà del diametro [Schraube:dei]: si inflette "
            "poco, e il collegamento incastra un poco [Träger:il]. Fino a {bis:.0f} mm resta "
            "flessibile."),
    (
        "Die Platte ist nur am Steg geschweisst und biegt sich, wenn sich der Träger verdreht: das"
        " Gelenk liegt an ihr. V verteilt sich gleichmässig auf alle Schrauben."):
        (
            "[Stirnplatte:Il] è saldata solo [Steg:al] e si inflette quando [Träger:il] ruota: "
            "[Gelenk:il] si trova in quel punto. V si ripartisce uniformemente su tutti "
            "[Schraube:i]."),
    (
        "Die Platte sitzt {versatz:.0f} mm neben der Achse des Trägers: eine Normalkraft bringt "
        "dazu das Moment N · {versatz:.0f} mm in Steg und Naht."):
        (
            "[Stirnplatte:Il] si trova a {versatz:.0f} mm [Achse:dal] [Träger:del]: "
            "[Normalkraft:un] aggiunge quindi [Moment:il] N · {versatz:.0f} mm [Steg:nel] e "
            "[Naht:nel]."),
    "Druck geht durch Kontakt vom Steg über die Platte in das tragende Bauteil.":
        (
            "La compressione passa per contatto [Steg:dal] attraverso [Stirnplatte:il] "
            "nell’elemento portante."),
    "Dünn genug, dass sie sich biegt und der Träger sich verdrehen kann: 8 bis 12 mm sind üblich":
        (
            "Abbastanza sottile da inflettersi e lasciar ruotare [Träger:il]: sono usuali da 8 a "
            "12 mm"),
    (
        "Gelenkig: eine Platte am Ende des Trägers, nur an seinen Steg geschweisst und an Stütze "
        "oder Hauptträger geschraubt"):
        (
            "Incernierato: [Stirnplatte:un] all’estremità [Träger:del], saldata solo alla sua "
            "[Steg:sg] e imbullonata a [Stütze:un] o a [Träger:un] principale"),
    "Höhe der Platte": "Altezza [Stirnplatte:del]",
    (
        "Im Flansch des {profil} bleiben neben den Schrauben {rand:.0f} mm bis zum Rand, nötig "
        "sind {ab:.0f} mm ({stelle})."):
        (
            "Nell’[Flansch:sg] del {profil} restano accanto [Schraube:ai] {rand:.0f} mm fino "
            "[Rand:al]; servono {ab:.0f} mm ({stelle})."),
    (
        "Jede Hälfte der Platte trägt V/2 vom Steg zu ihren Schrauben, mit dem Moment V/2 · b_a in"
        " ihrer Ebene."):
        (
            "Ogni metà [Stirnplatte:del] porta V/2 [Steg:dal] ai suoi [Schraube:pl], con "
            "[Moment:il] V/2 · b_a agente in essa."),
    "Kippen des Trägers: die Platte hält ihn nur, wo sie sitzt.":
        "[Kippen:Il] [Träger:del]: [Stirnplatte:il] la trattiene solo dove si trova.",
    "M in der Platte [kNm]": "M [Stirnplatte:nel] [kNm]",
    "M16 bis M24 in 8.8, das Gewinde in der Scherfuge, beidseits des Stegs gleich viele":
        (
            "M16 fino a M24 in 8.8, la filettatura nella superficie di [Schub:sg], lo stesso "
            "numero su ogni lato [Steg:del]"),
    "Platte und Naht": "[Stirnplatte:Sg] e [Naht:sg]",
    "Rand seitlich": "[Rand:Sg] laterale",
    "Randabstand in der Platte oben und unten":
        "Distanza [Rand:dal] [Stirnplatte:nel], in alto e in basso",
    "Randabstand in der Platte zur Seite": "Distanza [Rand:dal] [Stirnplatte:nel], di lato",
    "Schrauben übereinander, je Seite des Stegs": "[Schraube:Pl] sovrapposti, per lato [Steg:del]",
    "So weit, dass Schraube und Schlüssel neben Steg, Naht und Ausrundung Platz haben":
        (
            "Abbastanza perché [Schraube:il] e la chiave abbiano spazio accanto [Steg:al], "
            "[Naht:al] e al raccordo"),
    "Steg des Hauptträgers": "[Steg:Sg] [Träger:del] principale",
    "Stirnplatte": "[Stirnplatte:Sg]",
    "Vom Steg zu den Schrauben einer Seite": "[Steg:Dal] [Schraube:ai] di un lato",
    "Von der Oberkante des Trägers zur Platte":
        "[Rand:Dal] superiore [Träger:del] [Stirnplatte:al]",
    "beidseits reisst ein Block aus, unter V": "un blocco si strappa su entrambi i lati, sotto V",
    "die Dicke der Naht, nicht ihre Schenkellänge; sie liegt auf beiden Seiten des Stegs":
        (
            "lo spessore [Naht:del], non la lunghezza del suo lato; si trova su entrambi i lati "
            "[Steg:del]"),
    (
        "die Platte ist so hoch, wie die Schrauben mit ihren Randabständen es brauchen, und lässt "
        "die Flansche frei"):
        (
            "[Stirnplatte:il] è alta quanto richiesto [Schraube:dai] con le loro distanze "
            "[Rand:dai], e lascia libere [Flansch:i]"),
    "dünn ist gut: die Platte biegt sich, und der Träger kann sich verdrehen":
        "sottile va bene: [Stirnplatte:il] si inflette, e [Träger:il] può ruotare",
    "im Steg des Trägers neben der Naht": "[Steg:nel] [Träger:del] accanto [Naht:al]",
    "in der Platte neben dem Steg": "[Stirnplatte:nel] accanto [Steg:al]",
    "von Schraube zu Schraube, übereinander": "da [Schraube:sg] a [Schraube:sg], sovrapposti",
    (
        "von Spalte zu Spalte, über den Steg. Die Muttern brauchen Platz neben Steg und Naht, am "
        "Flansch einer Stütze auch neben deren Ausrundung"):
        (
            "da una fila verticale all’altra, attraverso [Steg:il]. I dadi hanno bisogno di spazio"
            " accanto [Steg:al] e [Naht:al], e [Flansch:sul] di [Stütze:un] anche accanto al suo "
            "raccordo"),
    "von der Schraube zum Rand der Platte: oben und unten, und zur Seite":
        "[Schraube:dal] [Rand:al] [Stirnplatte:del]: in alto e in basso, e di lato",
    (
        "{traeger} an {tragend}, {anschluss}: eine kurze Stirnplatte mit 2 × {n} Schrauben "
        "{schraube}, einschnittig."):
        (
            "{traeger} su {tragend}, {anschluss}: una [Stirnplatte:sg] corta con 2 × {n} "
            "[Schraube:pl] {schraube}, con una sola superficie di [Schub:sg]."),
    "Über den Steg": "Attraverso [Steg:il]",
    "Blick auf die Platte": "[Ansicht:Sg] [Stirnplatte:del]",
    (
        "die Normalkraft, Zug ist positiv. Druck geht durch Kontakt; Zug biegt die Platte, und "
        "dafür gibt die Norm keine Formel: der Nachweis bleibt offen"):
        (
            "[Normalkraft:il], la trazione è positiva. La compressione passa per contatto; la "
            "trazione inflette [Stirnplatte:il], e [Norm:il] non dà una formula: [Nachweis:il] "
            "resta aperta"),
    "Abstand der beiden Spalten, quer zum Steg":
        "Distanza tra le due colonne di [Schraube:pl], trasversale [Steg:al]",
    "Schub durch beide Lochreihen": "[Schub:Sg] attraverso le due serie di [Aussparung:pl]",
    (
        "Druck biegt den Steg des tragenden Bauteils quer – dafür gibt die SIA 263 keine Formel, "
        "und das ist hier nicht geprüft."):
        (
            "La compressione inflette [Steg:il] dell’elemento portante trasversalmente – la SIA "
            "263 non dà una formula, e qui non è verificato."),
    "Ein zweiter Träger auf der anderen Seite des Stegs: der Steg bekommt dann beide Querkräfte.":
        (
            "Una seconda [Träger:sg] sull’altro lato [Steg:del]: [Steg:il] riceve allora entrambe "
            "le [Querkraft:pl]."),
    "Am Ende der Ausklinkung trägt nur, was vom Träger übrig ist, ohne seine Ausrundungen.":
        (
            "Alla fine [Ausklinkung:del] porta solo ciò che resta [Träger:del], senza i suoi "
            "raccordi."),
    "Am Ende der Ausklinkung.": "Alla fine [Ausklinkung:del].",
    "Ausklinkung": "[Ausklinkung:Sg]",
    "Beide Flansche fallen weg: am Ende bleibt nur der Steg":
        "Entrambe le [Flansch:pl] vengono tolte: alla fine resta solo [Steg:il]",
    "Das Beulen des Stegs neben der Ausklinkung, und dass der Träger dort leichter kippt.":
        (
            "[Beulen:Il] [Steg:del] accanto [Ausklinkung:al], e [Kippen:il] [Träger:del], che lì è"
            " più facile."),
    "Der Träger behält beide Flansche bis zu seinem Ende":
        "[Träger:Il] mantiene entrambe le [Flansch:pl] fino alla sua estremità",
    "Der obere Flansch fällt weg, damit beide Träger oben bündig sind":
        "[Flansch:Il] superiore viene tolta, perché le due [Träger:pl] siano a filo in alto",
    (
        "Die Ausklinkung muss mindestens {ab:.0f} mm lang sein, damit der {traeger} vor den "
        "Flanschen des {profil} bleibt."):
        (
            "[Ausklinkung:Il] deve essere lunga almeno {ab:.0f} mm perché il {traeger} resti "
            "davanti [Flansch:ai] del {profil}."),
    (
        "Die Ausklinkung muss mindestens {ab:.0f} mm tief sein: so weit reichen Flansch und "
        "Ausrundung des {profil}."):
        (
            "[Ausklinkung:Il] deve essere profonda almeno {ab:.0f} mm: fin lì arrivano "
            "[Flansch:il] e il raccordo del {profil}."),
    "Fläche des Stegs": "Area [Steg:del]",
    "Fläche von Steg und Flansch": "Area [Steg:del] e [Flansch:del]",
    "Höhe des Stegs, der übrig ist": "Altezza [Steg:del] che resta",
    "Länge der Ausklinkung, ab dem Ende des Trägers":
        "Lunghezza [Ausklinkung:del], dall’estremità [Träger:del]",
    "Mindestens Flansch und Ausrundung des Trägers":
        "Almeno [Flansch:il] e il raccordo [Träger:del]",
    "Moment am Ende der Ausklinkung": "[Moment:Sg] alla fine [Ausklinkung:del]",
    "Nicht ausgeklinkt": "Senza [Ausklinkung:sg]",
    "Oben und unten ausgeklinkt": "[Ausklinkung:Sg] in alto e in basso",
    "Schubspannung im Steg, gleichmässig verteilt":
        "[Schubspannung:Sg] [Steg:nel], distribuita uniformemente",
    "Schwerpunkt, ab der Kante der Ausklinkung":
        "[Schwerpunkt:Sg], dal [Rand:sg] [Ausklinkung:del]",
    (
        "So lang, dass der Träger vor dem Flansch des Hauptträgers bleibt; je kürzer, desto "
        "kleiner das Moment an ihrem Ende"):
        (
            "Abbastanza lunga perché [Träger:il] resti davanti [Flansch:al] [Träger:del] "
            "principale; più è corta, più piccolo è [Moment:il] alla sua fine"),
    "Tiefe der Ausklinkung oben, ab der Oberkante des Trägers":
        "Profondità [Ausklinkung:del] in alto, dal [Rand:sg] superiore [Träger:del]",
    "Tiefe der Ausklinkung unten, ab der Unterkante des Trägers":
        "Profondità [Ausklinkung:del] in basso, dal [Rand:sg] inferiore [Träger:del]",
    "Tiefe oben": "Profondità in alto",
    "Tiefe unten": "Profondità in basso",
    "Träger an der Ausklinkung": "[Träger:Sg] presso [Ausklinkung:il]",
    "Trägheitsmoment": "[Trägheitsmoment:Sg]",
    "Vom Schwerpunkt des Rests zur Achse des Trägers":
        "[Schwerpunkt:Dal] di ciò che resta [Achse:al] [Träger:del]",
    "Von der Auflagerkraft bis ans Ende der Ausklinkung":
        "Dalla reazione d’appoggio alla fine [Ausklinkung:del]",
    "Widerstandsmoment an der Kante der Ausklinkung":
        "[Widerstandsmoment:Sg] sul [Rand:sg] [Ausklinkung:del]",
    "Widerstandsmoment des Stegs": "[Widerstandsmoment:Sg] [Steg:del]",
    "Wozu": "A che cosa serve",
    (
        "liegen Neben- und Hauptträger oben bündig, stossen ihre Flansche zusammen: man schneidet "
        "den des Nebenträgers weg"):
        (
            "se le [Träger:pl] secondaria e principale sono a filo in alto, le loro [Flansch:pl] "
            "si urtano: si taglia via quella della [Träger:sg] secondaria"),
    (
        "mindestens so tief wie Flansch und Ausrundung; der Block, der unter V ausreisst, geht nur"
        " bis zu dieser Kante"):
        (
            "profonda almeno quanto [Flansch:il] e il raccordo; il blocco che si strappa sotto V "
            "arriva solo fino a questo [Rand:sg]"),
    (
        "vom Ende des Trägers aus. Am Ende der Ausklinkung wirkt V mal dem Weg von der "
        "Auflagerkraft bis dorthin als Moment"):
        (
            "dall’estremità [Träger:del]. Alla fine [Ausklinkung:del], V per la distanza dalla "
            "reazione d’appoggio fin lì agisce come [Moment:sg]"),
    "Grösste Normalspannung an der Kante der Ausklinkung":
        "[Spannung:Sg] normale massima [Kante:sul] [Ausklinkung:del]",
    "Die Ecke der Ausklinkung ist ausgerundet, mit einem Radius von mindestens 5 mm ({stelle}).":
        "L’[Ecke:sg] [Ausklinkung:del] è arrotondato, con un raggio di almeno 5 mm ({stelle}).",
    "Am Trägersteg": "[Steg:Sul] [Träger:del]",
    "Am tragenden Bauteil": "[Bauteil:Sul] portante",
    "Das Knicken der Schenkel unter Druck.": "[Knicken:Il] dei lati sotto compressione.",
    (
        "Der Anschluss ist {h_p:.0f} mm hoch und passt so nicht auf den ausgeklinkten Steg des "
        "{profil}: gerade ist er über {platz:.0f} mm, ab {ab:.0f} mm unter der Oberkante."):
        (
            "Il collegamento è alto {h_p:.0f} mm e così non entra [Steg:sul] scantonata del "
            "{profil}: è diritta su {platz:.0f} mm, a partire da {ab:.0f} mm sotto [Rand:il] "
            "superiore."),
    (
        "Der Anschluss ist {h_p:.0f} mm hoch und passt so nicht zwischen die Flansche des "
        "{profil}: gerade ist der Steg über {platz:.0f} mm, ab {ab:.0f} mm unter der Oberkante."):
        (
            "Il collegamento è alto {h_p:.0f} mm e così non entra tra [Flansch:i] del {profil}: "
            "[Steg:il] è diritta su {platz:.0f} mm, a partire da {ab:.0f} mm sotto [Rand:il] "
            "superiore."),
    "Der Träger liegt zwischen den Flanschen der Stütze":
        "[Träger:Il] sta tra [Flansch:i] [Stütze:del]",
    "Der Träger liegt zwischen den Flanschen des Hauptträgers":
        "[Träger:Il] sta tra [Flansch:i] [Träger:del] principale",
    "Der kürzere Schenkel liegt am Trägersteg": "Il lato più corto è contro [Steg:il] [Träger:del]",
    "Der längere Schenkel liegt am Trägersteg": "Il lato più lungo è contro [Steg:il] [Träger:del]",
    (
        "Der {traeger} passt mit seinen Winkeln nicht zwischen die Flansche des {profil}: dort "
        "sind {platz:.0f} mm frei, er braucht {breit:.0f} mm."):
        (
            "Il {traeger} con i suoi [Winkelprofil:pl] non entra tra [Flansch:i] del {profil}: lì "
            "sono liberi {platz:.0f} mm, ne servono {breit:.0f} mm."),
    (
        "Die Muttern haben neben der Ausrundung keinen Platz: {zeichen} muss mindestens {ab:.0f} "
        "mm sein."):
        "I dadi non hanno spazio accanto al raccordo: {zeichen} deve essere almeno {ab:.0f} mm.",
    (
        "Die Schenkel am tragenden Bauteil biegen sich, wenn sich der Träger verdreht: das Gelenk "
        "liegt an ihnen. Die Schrauben am Trägersteg tragen dazu das Moment V · w_1."):
        (
            "I lati [Bauteil:sul] portante si piegano quando [Träger:il] ruota: [Gelenk:il] sta "
            "lì. [Schraube:I] [Steg:sul] [Träger:del] portano inoltre [Moment:il] V · w_1."),
    "Die Schrauben sitzen beidseits des Stegs der Stütze":
        "[Schraube:I] si trovano su entrambi i lati [Steg:del] [Stütze:del]",
    (
        "Die Winkel sitzen {versatz:.0f} mm neben der Achse des Trägers: eine Normalkraft bringt "
        "dazu das Moment N · {versatz:.0f} mm in die Schrauben am Trägersteg."):
        (
            "[Winkelprofil:I] stanno a {versatz:.0f} mm [Achse:dal] [Träger:del]: [Normalkraft:un]"
            " porta inoltre [Moment:il] N · {versatz:.0f} mm nei [Schraube:pl] [Steg:sul] "
            "[Träger:del]."),
    (
        "Gelenkig: ein oder zwei Winkel, an den Steg des Trägers und an Stütze oder Hauptträger "
        "geschraubt, ohne Naht"):
        (
            "Incernierato: uno o due [Winkelprofil:pl], bullonati [Steg:sul] [Träger:del] e a "
            "[Stütze:un] o a [Träger:un] principale, senza [Naht:sg]"),
    "Kippen des Trägers: die Winkel halten ihn nur, wo sie sitzen.":
        "[Kippen:Sg] [Träger:del]: [Winkelprofil:i] la trattengono solo dove si trovano.",
    (
        "Kürzer heisst weniger Moment in den Schrauben; neben der Ausrundung muss die Mutter Platz"
        " haben"):
        (
            "Più corta significa meno [Moment:sg] nei [Schraube:pl]; il dado deve avere spazio "
            "accanto al raccordo"),
    "Lotrechter Anteil, aus V und M": "Componente verticale, da V e M",
    "Länge der Winkel": "Lunghezza [Winkelprofil:dei]",
    "M in den Schrauben am Trägersteg [kNm]": "M nei [Schraube:pl] [Steg:sul] [Träger:del] [kNm]",
    "M in dessen Schrauben am tragenden Bauteil [kNm]":
        "M nei suoi [Schraube:pl] [Bauteil:sul] portante [kNm]",
    "Normalkraft am tragenden Bauteil": "[Normalkraft:Sg] [Bauteil:sul] portante",
    "Ob die Schrauben der beiden Schenkel und der Schlüssel aneinander vorbeikommen.":
        "Se [Schraube:i] dei due lati e la chiave passano senza ostacolarsi.",
    "Randabstand im Schenkel am Trägersteg": "Distanza [Rand:dal] nel lato [Steg:sul] [Träger:del]",
    "Randabstand im Schenkel am tragenden Bauteil":
        "Distanza [Rand:dal] nel lato [Bauteil:sul] portante",
    "Randabstand im Trägersteg, bis zu seinem Ende":
        "Distanza [Rand:dal] [Steg:nel] [Träger:del], fino alla sua estremità",
    "Randabstand im Winkel oben und unten":
        "Distanza [Rand:dal] [Winkelprofil:nel] in alto e in basso",
    "Schnitt durch die Winkel": "[Schnitt:Sg] attraverso [Winkelprofil:i]",
    "Schrauben übereinander, in jedem Schenkel": "[Schraube:Pl] uno sopra l’altro, in ogni lato",
    "V je Winkel [kN]": "V per [Winkelprofil:sg] [kN]",
    "Vom Rücken des Winkels zu den Schrauben am tragenden Bauteil":
        "Dal dorso [Winkelprofil:del] [Schraube:ai] [Bauteil:sul] portante",
    "Vom Rücken des Winkels zu den Schrauben im Trägersteg":
        "Dal dorso [Winkelprofil:del] [Schraube:ai] [Steg:nel] [Träger:del]",
    "Von der Mitte des Trägerstegs zu den Schrauben am tragenden Bauteil":
        "Dal centro [Steg:del] [Träger:del] [Schraube:ai] [Bauteil:sul] portante",
    "Von der Oberkante des Trägers zum Winkel":
        "[Rand:Dal] superiore [Träger:del] [Winkelprofil:al]",
    "Waagrechter Anteil, aus M": "Componente orizzontale, da M",
    "Winkel am Trägersteg": "[Winkelprofil:Sg] [Steg:sul] [Träger:del]",
    "Winkel am tragenden Bauteil": "[Winkelprofil:Sg] [Bauteil:sul] portante",
    (
        "Zug biegt, was ans tragende Bauteil geschraubt ist, und zieht an den Schrauben, mit "
        "Hebelkräften dazu – dafür gibt die SIA 263 keine Formel, und das ist hier nicht geprüft."):
        (
            "La trazione inflette ciò che è bullonato [Bauteil:al] portante e tira [Schraube:i], "
            "con forze di leva in più – la SIA 263 non dà una formula, e qui non è verificato."),
    "Zwei Winkel": "Due [Winkelprofil:pl]",
    (
        "die Normalkraft, Zug ist positiv. Zug biegt die Winkel auf, Druck kann sie ausknicken; "
        "für beides gibt die Norm keine Formel, und der Nachweis bleibt offen"):
        (
            "[Normalkraft:il], la trazione è positiva. La trazione apre [Winkelprofil:i], la "
            "compressione può farli instabilizzare; [Norm:il] non dà una formula per nessuna delle"
            " due, e [Nachweis:il] resta aperta"),
    "im Schenkel am Trägersteg": "nel lato [Steg:sul] [Träger:del]",
    "im Schenkel am tragenden Bauteil": "nel lato [Bauteil:sul] portante",
    "in den Schrauben am Trägersteg": "nei [Schraube:pl] [Steg:sul] [Träger:del]",
    "in den Schrauben eines Winkels am tragenden Bauteil":
        "nei [Schraube:pl] di [Winkelprofil:un] [Bauteil:sul] portante",
    "vom Trägersteg zu den Schrauben am tragenden Bauteil, in jedem Winkel gleich":
        (
            "[Steg:dal] [Träger:del] [Schraube:ai] [Bauteil:sul] portante, uguale in ogni "
            "[Winkelprofil:sg]"),
    (
        "von der Fläche des tragenden Bauteils zu den Schrauben im Trägersteg. V mal w_1 ist ihr "
        "Moment"):
        (
            "dalla faccia [Bauteil:del] portante [Schraube:ai] [Steg:nel] [Träger:del]. V per w_1 "
            "è il loro [Moment:sg]"),
    "von der Schraube zum oberen und unteren Rand des Winkels":
        "[Schraube:dal] [Rand:al] superiore e inferiore [Winkelprofil:del]",
    (
        "zwischen dem Ende des Trägers und dem tragenden Bauteil; er nimmt Toleranzen auf und "
        "lässt den Träger sich verdrehen"):
        (
            "tra l’estremità [Träger:del] e [Bauteil:il] portante; assorbe le tolleranze e lascia "
            "ruotare [Träger:il]"),
    "{blech}: Fläche ohne die Löcher, alle {n} zusammen":
        "{blech}: area senza i [Aussparung:pl], tutti e {n} insieme",
    "{blech}: Lochleibung lotrecht": "{blech}: [Lochleibung:sg] verticale",
    "{blech}: Lochleibung waagrecht": "{blech}: [Lochleibung:sg] orizzontale",
    "{blech}: Widerstandsmoment ohne die Löcher, alle {n} zusammen":
        "{blech}: [Widerstandsmoment:sg] senza i [Aussparung:pl], tutti e {n} insieme",
    "Auf einer Seite des Stegs: jede Schraube im Steg schert einmal ab":
        (
            "Su un lato [Steg:del]: ogni [Schraube:sg] [Steg:nel] ha una sola superficie di "
            "[Schub:sg]"),
    "Beidseits des Stegs: jede Schraube im Steg schert zweimal ab":
        (
            "Su entrambi i lati [Steg:del]: ogni [Schraube:sg] [Steg:nel] ha due superfici di "
            "[Schub:sg]"),
    "Das Verdrehen des Winkels, weil er nur auf einer Seite des Stegs liegt.":
        "[Torsion:Il] [Winkelprofil:del], perché sta solo su un lato [Steg:del].",
    (
        "Der Winkel trägt V aus der Mitte des Trägerstegs. Seine Schrauben am tragenden Bauteil "
        "bekommen dazu das Moment V · z_2 in der Ebene des Schenkels."):
        (
            "[Winkelprofil:Il] porta V dal centro [Steg:del] [Träger:del]. I suoi [Schraube:pl] "
            "[Bauteil:sul] portante ricevono inoltre [Moment:il] V · z_2, che agisce nel lato "
            "stesso."),
    (
        "Jeder Winkel trägt V/2. Seine Schrauben am tragenden Bauteil bekommen dazu das Moment V/2"
        " · w_2 in der Ebene des Schenkels und tragen es allein."):
        (
            "Ogni [Winkelprofil:sg] porta V/2. I suoi [Schraube:pl] [Bauteil:sul] portante "
            "ricevono inoltre [Moment:il] V/2 · w_2, che agisce nel lato stesso, e lo portano da "
            "soli."),
    "M16 bis M24 in 8.8, das Gewinde in der Scherfuge, in beiden Schenkeln gleich viele":
        (
            "M16 fino a M24 in 8.8, la filettatura nella superficie di [Schub:sg], lo stesso "
            "numero in entrambi i lati"),
    (
        "{traeger} an {tragend}, {anschluss}: ein Winkel {winkel}, je Schenkel {n} Schrauben "
        "{schraube}, einschnittig."):
        (
            "{traeger} su {tragend}, {anschluss}: [Winkelprofil:un] {winkel}, {n} [Schraube:pl] "
            "{schraube} per lato, con una sola superficie di [Schub:sg]."),
    (
        "{traeger} an {tragend}, {anschluss}: zwei Winkel {winkel}, je Schenkel {n} Schrauben "
        "{schraube}, am Trägersteg zweischnittig."):
        (
            "{traeger} su {tragend}, {anschluss}: due [Winkelprofil:pl] {winkel}, {n} "
            "[Schraube:pl] {schraube} per lato, con due superfici di [Schub:sg] [Steg:sul] "
            "[Träger:del]."),
    (
        "üblich: die Schrauben im Trägersteg scheren zweimal ab, und nichts zieht den Träger zur "
        "Seite"):
        (
            "usuale: [Schraube:i] [Steg:nel] [Träger:del] hanno due superfici di [Schub:sg], e "
            "nulla tira [Träger:il] di lato"),
    "5 bis 10 mm dick; zusammen tragen sie meist viel mehr als das Holz":
        "spesse da 5 a 10 mm; insieme portano di solito molto più [Holz:del]",
    "Ab dieser Dicke trägt das Holz voll": "Da questo spessore [Holz:il] porta pienamente",
    "Abstand untereinander, längs der Faser": "Distanza tra loro, parallelamente alla fibratura",
    "Abstände der Bolzen": "Distanze [Schraube:dei]",
    "Bolzen im Holz": "[Schraube:Pl] [Holz:nel]",
    "Das Holz ist dünn: es bricht, bevor sich der Stift biegt.":
        "[Holz:Il] è sottile: si rompe prima che il mezzo di unione si pieghi.",
    "Der Stift biegt sich, bevor das Holz bricht.":
        "Il mezzo di unione si piega prima che [Holz:il] si rompa.",
    "Dicke eines Blechs": "Spessore di [Blech:un]",
    (
        "Die Stifte sitzen {versatz:.0f} mm neben der Achse des Holzes: eine Normalkraft bringt "
        "dazu das Moment N · {versatz:.0f} mm."):
        (
            "I mezzi di unione si trovano a {versatz:.0f} mm [Achse:dal] [Holz:del]: "
            "[Normalkraft:un] aggiunge quindi [Moment:il] N · {versatz:.0f} mm."),
    "Durchmesser der Stifte": "Diametro dei mezzi di unione",
    "Ein einzelner Stift hält das Holz nicht gegen Verdrehen: es braucht mindestens zwei.":
        (
            "Un solo mezzo di unione non trattiene [Holz:il] contro [Verdrehung:il]: ne servono "
            "almeno due."),
    "Fliessmoment des Stifts": "[Moment:Sg] di snervamento del mezzo di unione",
    "Grösste Querkraft im Holz, zwischen den Stiften":
        "Massima [Querkraft:sg] [Holz:nel], tra i mezzi di unione",
    "Hebelarm vom Gelenk zu den Stiften": "[Hebelarm:Sg] tra [Gelenk:il] e i mezzi di unione",
    "Hilfswert je Scherfuge": "Valore ausiliario per superficie di [Schub:sg]",
    (
        "Holz und Bleche sind miteinander gebohrt, das Loch ist überall 1 mm grösser als der "
        "Bolzen ({stelle}), und in den Fugen liegt der glatte Schaft."):
        (
            "[Holz:Il] e [Blech:i] sono forati insieme, [Aussparung:il] è ovunque 1 mm più grande "
            "[Schraube:del] ({stelle}), e nelle superfici di [Schub:sg] c’è il gambo liscio."),
    "Kraft des am stärksten ausgenützten Stifts": "Forza del mezzo di unione più sfruttato",
    "Kraft gegen Widerstand eines Stifts": "Forza contro [Widerstand:sg] di un mezzo di unione",
    "M in den Stiften [kNm]": "M nei mezzi di unione [kNm]",
    (
        "M12 bis M20 in 4.6 oder 8.8. Ein Passbolzen oder Stabdübel trägt gleich viel, gibt aber "
        "weniger nach: sein Loch hat kein Spiel"):
        (
            "da M12 a M20 in 4.6 o 8.8. Un [Schraube:sg] calibrato o [Stabdübel:un] porta "
            "altrettanto, ma cede meno: [Aussparung:il] è senza gioco"),
    "Nur ein Stift in Faserrichtung": "Un solo mezzo di unione [Faserrichtung:nel]",
    "Restquerschnitt, ohne die Löcher": "[Querschnitt:Sg] netta, senza [Aussparung:i]",
    "Schnitt durch die Bolzen": "[Schnitt:Sg] attraverso [Schraube:i]",
    "Verschiebungsmodul je Stift und Fuge, längs der Faser":
        "Modulo di [Gleiten:sg] per mezzo di unione e giunto, parallelamente alla fibratura",
    "Widerstand eines Stifts, alle Fugen zusammen":
        "[Widerstand:Sg] di un mezzo di unione, tutti i giunti insieme",
    "Zugfestigkeit der Bolzen": "[Zugfestigkeit:Sg] [Schraube:dei]",
    "Zwei Bleche aussen am Holz, mit Bolzen durch alles: für Zug, Druck, Querkraft und Moment":
        (
            "Due [Blech:pl] all’esterno [Holz:del], con [Schraube:pl] attraverso tutto: per "
            "trazione, compressione, [Querkraft:sg] e [Moment:sg]"),
    "der Block mit den Stiften, der ausreisst": "il blocco con i mezzi di unione che si strappa",
    (
        "der Punkt auf der Achse des Holzes, an dem V, N und M gelten. Bis zu den Stiften kommt "
        "das Moment V · z dazu"):
        (
            "il punto [Achse:sul] [Holz:del] in cui valgono V, N e M. Fino ai mezzi di unione si "
            "aggiunge [Moment:il] V · z"),
    "längs der Faser, von Stift zu Stift":
        "parallelamente alla fibratura, da un mezzo di unione all’altro",
    (
        "sitzen die Stifte nahe am beanspruchten Rand, reissen sie das Holz quer zur Faser auf. "
        "Den Widerstand der Verstärkung gibt der Hersteller an"):
        (
            "se i mezzi di unione si trovano vicino [Rand:al] sollecitato, fendono [Holz:il] "
            "perpendicolarmente alla fibratura. Il produttore indica [Widerstand:il] del rinforzo"),
    "zwei gleiche Bleche, je eines auf jeder Seite des Holzes. Jedes bekommt die Hälfte":
        "due [Blech:pl] uguali, una su ogni lato [Holz:del]. Ognuna riceve la metà",
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Blechen von {t:.0f} mm, mit {n} Bolzen "
        "{bolzen} {klasse}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, tra due [Blech:pl] di {t:.0f} mm, con {n} [Schraube:pl]"
            " {bolzen} {klasse}."),
    "8.8 trägt höchstens 1.4-mal so viel wie 4.6, und nur in dickerem Holz":
        "8.8 porta al massimo il 40 % in più di 4.6, e solo se [Holz:il] è più spesso",
    "Zur Verschiebung kommt der Schlupf dazu, das halbe bis ganze Lochspiel ({stelle}).":
        (
            "[Verschiebung:Al] si aggiunge l’assestamento iniziale, da metà a tutto il gioco "
            "[Aussparung:del] ({stelle})."),
    "Alle zusammen, linear": "Tutti insieme, linearmente",
    "Das Knicken der Laschen unter Druck.": "[Knicken:Il] [Lasche:dei] in compressione.",
    "Dicke einer Lasche": "Spessore di un [Lasche:sg]",
    "Die Kraft greift an der Fuge an: das biegt das Holz quer":
        "La forza agisce all’interfaccia: questo inflette [Holz:il] lateralmente",
    "Die halbe Fuge zwischen den Stäben, null, wo sie sich berühren":
        "Metà dello spazio tra [Stab:i], zero dove si toccano",
    (
        "Ein Stab in der Länge gestossen, mit zwei Laschen aus Holz und Bolzen durch alle drei: "
        "für Zug, Druck, Querkraft und Moment"):
        (
            "[Stab:Un] giuntata in lunghezza, con due [Lasche:pl] di [Holz:sg] e [Schraube:pl] "
            "attraverso tutti e tre: per trazione, compressione, [Querkraft:sg] e [Moment:sg]"),
    "Einer Seite, mit der Holzfeuchte – der ganze Stoss ist halb so steif":
        "Di un lato, con l’umidità [Holz:del] – la giunzione intera è rigida la metà",
    "Hebelarm von der Mitte des Stosses zu den Bolzen":
        "[Hebelarm:Sg] dal centro della giunzione [Schraube:ai]",
    "Hilfswert, wenn beide Hölzer dick genug sind":
        "Valore ausiliario quando entrambi [Holz:i] sono abbastanza spessi",
    "Holz–Holz": "[Holz:Sg]–[Holz:sg]",
    "Laschen": "[Lasche:Pl]",
    "Mitte bis Hirnholz": "Dal centro [Hirnholz:al]",
    "Mitte des Stosses": "Centro della giunzione",
    "Mittelholz zu Seitenholz": "[Holz:Sg] centrale su [Holz:sg] laterale",
    (
        "Stab und Laschen sind miteinander gebohrt, 1 mm grösser als der Bolzen ({stelle}). In den"
        " Fugen liegt der glatte Schaft, unter Kopf und Mutter je eine Unterlagsscheibe. Dass die "
        "Stäbe aufeinander drücken, zählt nicht."):
        (
            "[Stab:Sg] e [Lasche:pl] sono forati insieme, 1 mm più [Schraube:del] ({stelle}). Alle"
            " interfacce si trova il gambo liscio, con una rondella sotto la testa e sotto il "
            "dado. Che [Stab:i] premano l’una contro l’altra non conta."),
    "Von der Mitte des Stosses bis zum Hirnholz": "Dal centro della giunzione [Hirnholz:al]",
    "der Stab": "[Stab:il]",
    (
        "die Normalkraft, Zug ist positiv. Auch ein Druck geht ganz über die Bolzen, nicht von "
        "Stab zu Stab"):
        (
            "[Normalkraft:il], la trazione è positiva. Anche una compressione passa interamente "
            "per [Schraube:i], non da [Stab:sg] a [Stab:sg]"),
    (
        "dort gelten V, N und M. Bis zu den Bolzen kommt das Moment V · z dazu. Gerechnet ist eine"
        " Seite, die andere ist gleich"):
        (
            "lì valgono V, N e M. Fino [Schraube:ai] si aggiunge [Moment:il] V · z. È calcolato un"
            " lato, l’altro è uguale"),
    "ein Moment, positiv mit Zug unten": "[Moment:un], positivo con trazione in basso",
    "eine Lasche": "[Lasche:un]",
    "je Kombination die Bemessungswerte in der Mitte des Stosses":
        "per combinazione [Bemessungswert:i] al centro della giunzione",
    (
        "je halb so dick wie der Stab. Unter Zug braucht es oft mehr: die Bolzen ziehen an der "
        "Innenseite der Lasche und biegen sie"):
        (
            "ciascuno spesso la metà [Stab:del]. In trazione serve spesso di più: [Schraube:i] "
            "tirano sulla faccia interna [Lasche:del] e lo inflettono"),
    (
        "zwei gleiche Laschen aus Holz, so hoch wie der Stab, je eine auf jeder Seite. Jede "
        "bekommt die Hälfte"):
        (
            "due [Lasche:pl] uguali di [Holz:sg], alti come [Stab:il], uno per lato. Ciascuno ne "
            "prende la metà"),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Laschen aus {lasche} von {t:.0f} mm, auf "
        "jeder Seite des Stosses mit {n} Bolzen {bolzen} {klasse}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, tra due [Lasche:pl] di {lasche} da {t:.0f} mm, su ogni "
            "lato della giunzione con {n} [Schraube:pl] {bolzen} {klasse}."),
    "Biegewiderstand des Restquerschnitts quer":
        "[Biegewiderstand:Sg] laterale [Querschnitt:del] netta",
    "Zwei Hölzer, ohne Bleche dazwischen": "Due [Holz:pl], senza [Blech:pl] in mezzo",
    "Zwei Scherfugen, je mit dem kleineren Hilfswert":
        "Due superfici di [Schub:sg], ciascuna con il valore ausiliario minore",
    "Ab dieser Dicke trägt das zweite Holz voll":
        "Da questo spessore il secondo [Holz:sg] porta pienamente",
    "Abstand untereinander, längs der Faser des Stabs":
        "Distanza tra loro, lungo la fibratura [Stab:del]",
    "Breite des zweiten Holzes, bei zweien die eines einzelnen":
        "Larghezza del secondo [Holz:sg]; se sono due, quella di uno solo",
    "Das zweite Holz besteht aus zwei gleichen, der Stab liegt dazwischen":
        "Il secondo [Holz:sg] è formato da due pezzi uguali, [Stab:il] sta in mezzo",
    "Das zweite Holz ist dick genug": "Il secondo [Holz:sg] è abbastanza spesso",
    (
        "Das zweite Holz unter seinen eigenen Kräften, geschwächt durch die Löcher; auch, dass es "
        "auf beiden Seiten weit genug weiterläuft."):
        (
            "Il secondo [Holz:sg] sotto le proprie forze, indebolito dai [Aussparung:pl]; anche "
            "che prosegua abbastanza da entrambi i lati."),
    "Der Stab": "[Stab:Il]",
    "Der Stab besteht aus zwei gleichen Hölzern, eines auf jeder Seite des zweiten":
        "[Stab:Il] è formata da due [Holz:pl] uguali, uno per lato del secondo",
    "Der ganzen Kreuzung längs des Stabs, mit der Holzfeuchte":
        "Di tutto l’incrocio lungo [Stab:il], con l’umidità [Holz:del]",
    (
        "Die Hölzer sind miteinander gebohrt, 1 mm grösser als der Bolzen ({stelle}). In den Fugen"
        " liegt der glatte Schaft, unter Kopf und Mutter je eine Unterlagsscheibe. Dass die Hölzer"
        " aufeinander reiben, zählt nicht."):
        (
            "I [Holz:pl] sono forati insieme, 1 mm più [Schraube:del] ({stelle}). Alle interfacce "
            "si trova il gambo liscio, con una rondella sotto la testa e sotto il dado. L’attrito "
            "tra i [Holz:pl] non conta."),
    "Ein einzelner Bolzen trägt kein Moment: es braucht mindestens zwei.":
        "Un solo [Schraube:sg] non porta alcun [Moment:sg]: ne servono almeno due.",
    "Eine Scherfuge, mit dem kleineren Hilfswert":
        "Una superficie di [Schub:sg], con il valore ausiliario minore",
    (
        "Eine Zange aus zweimal {holz}, je {b:.0f} × {h:.0f} mm, um {zweites}, {b_2:.0f} × "
        "{h_2:.0f} mm, unter {gamma:.0f}°, mit {n} {bolzen} {klasse}."):
        (
            "Una coppia di {holz}, {b:.0f} × {h:.0f} mm ciascuno, attorno a {zweites}, {b_2:.0f} ×"
            " {h_2:.0f} mm, a {gamma:.0f}°, con {n} {bolzen} {klasse}."),
    "Frei, ab den Mindestabständen der Tabelle 20 in beiden Hölzern":
        "Libere, a partire dalle distanze minime della tabella 20 in entrambi i [Holz:pl]",
    "Hilfswert am zweiten Holz": "Valore ausiliario al secondo [Holz:sg]",
    "Höhe des zweiten Holzes, quer zu seiner Faser":
        "Altezza del secondo [Holz:sg], perpendicolare alla sua fibratura",
    "Ihr Winkel zur Faser des zweiten Holzes":
        "La sua inclinazione rispetto alla fibratura del secondo [Holz:sg]",
    (
        "Im zweiten Holz ist ein Bolzen zu nah am Rand: {ist:.0f} mm, es braucht mindestens "
        "{ab:.0f} mm ({stelle})."):
        (
            "Nel secondo [Holz:sg] [Schraube:un] è troppo vicino [Rand:al]: {ist:.0f} mm, servono "
            "almeno {ab:.0f} mm ({stelle})."),
    "Im zweiten Holz liegt die Kraft schräg oder quer":
        "Nel secondo [Holz:sg] la forza è obliqua o perpendicolare alla fibratura",
    (
        "Im zweiten Holz sind zwei Bolzen zu nah beieinander: {ist:.0f} mm, es braucht in dieser "
        "Richtung mindestens {ab:.0f} mm ({stelle})."):
        (
            "Nel secondo [Holz:sg] due [Schraube:pl] sono troppo vicini: {ist:.0f} mm, in questa "
            "direzione servono almeno {ab:.0f} mm ({stelle})."),
    "Längs des Stabs": "Lungo [Stab:il]",
    (
        "Nach Tabelle 20 der SIA 265, in beide Richtungen 7 Durchmesser: quer zum einen Holz ist "
        "oft längs zum anderen"):
        (
            "Secondo la tabella 20 della SIA 265, 7 diametri in entrambe le direzioni: di traverso"
            " a un [Holz:sg] è spesso lungo l’altro"),
    "Quer zum Stab": "Di traverso [Stab:al]",
    "Querzug": "[Querzug:Sg]",
    "Richtung der Kraft, vom Stab aus nach oben gedreht":
        "Direzione della forza, ruotata verso l’alto a partire [Stab:dal]",
    "Stab als Zange": "[Stab:Sg] in coppia",
    "Stab in der Mitte": "[Stab:Sg] al centro",
    "Vom Stab aus nach oben gedreht, 90° ist rechtwinklig":
        "Ruotato verso l’alto a partire [Stab:dal], 90° è perpendicolare",
    "Von der äussersten Spalte bis zum Hirnholz des Stabs":
        "Dai [Schraube:pl] più esterni [Hirnholz:al] [Stab:del]",
    "Winkel": "Inclinazione",
    "Winkel zum Stab": "Inclinazione rispetto [Stab:al]",
    "Winkel zwischen Stab und zweitem Holz": "Inclinazione tra [Stab:il] e il secondo [Holz:sg]",
    "Zwei Hölzer": "Due [Holz:pl]",
    "Zwei Hölzer liegen aneinander: eine Scherfuge":
        "Due [Holz:pl] sono l’uno contro l’altro: una superficie di [Schub:sg]",
    (
        "Zwei Hölzer unter einem Winkel, nebeneinander oder eines als Zange um das andere, mit "
        "Bolzen"):
        (
            "Due [Holz:pl] che si incrociano, affiancati o uno in coppia attorno all’altro, con "
            "[Schraube:pl]"),
    "Zweites Holz zum ersten": "Secondo [Holz:sg] su primo",
    "das Holz, an dem der Stab hängt. Es läuft auf beiden Seiten weiter":
        "il [Holz:sg] a cui [Stab:il] è collegata. Prosegue da entrambi i lati",
    (
        "das Holz, das hier endet: V, N und M sind seine Kräfte, im Schnittpunkt der beiden "
        "Achsen. Dort liegt auch die Mitte der Bolzen"):
        (
            "il [Holz:sg] che termina qui: V, N e M sono le sue forze, dove i due [Achse:pl] si "
            "incrociano. Lì si trova anche il centro dei [Schraube:pl]"),
    "das zweite Holz": "il secondo [Holz:sg]",
    "die Abstände müssen in beiden stimmen. Darum sind die üblichen in beide Richtungen gleich":
        (
            "le distanze devono andare bene in entrambi. Perciò quelle usuali sono uguali nelle "
            "due direzioni"),
    "die Normalkraft des Stabs, Zug ist positiv":
        "[Normalkraft:il] [Stab:del], la trazione è positiva",
    "die Querkraft des Stabs, quer zu seiner Faser":
        "[Querkraft:il] [Stab:del], perpendicolare alla sua fibratura",
    "ein Holz des Stabs": "un [Holz:sg] [Stab:del]",
    "ein Holz des zweiten": "un [Holz:sg] del secondo",
    "ein Moment, das die Bolzen drehen; in einem Gelenk null":
        "[Moment:un] che fa ruotare i [Schraube:pl]; nullo in [Gelenk:un]",
    "je Kombination die Bemessungswerte am Ende des Stabs":
        "per combinazione i [Bemessungswert:pl] all’estremità [Stab:del]",
    (
        "vom Stab aus nach oben gedreht. Bei 90° drückt der Bolzen hier quer zur Faser, wenn er im"
        " Stab längs drückt: das trägt weniger"):
        (
            "ruotato verso l’alto a partire [Stab:dal]. A 90° [Schraube:il] preme qui "
            "perpendicolarmente alla fibratura quando [Stab:nel] preme lungo di essa: così porta "
            "meno"),
    (
        "zieht der Stab quer zur Faser, reisst er dieses Holz auf. Sitzen die Bolzen weit genug "
        "vom gezogenen Rand weg, braucht es keine Verstärkung"):
        (
            "se [Stab:il] tira perpendicolarmente alla fibratura, fende questo [Holz:sg]. Se i "
            "[Schraube:pl] sono abbastanza lontani [Rand:dal] teso, non serve alcun rinforzo"),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, neben {zweites}, {b_2:.0f} × {h_2:.0f} mm, unter "
        "{gamma:.0f}°, mit {n} {bolzen} {klasse}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, accanto a {zweites}, {b_2:.0f} × {h_2:.0f} mm, a "
            "{gamma:.0f}°, con {n} {bolzen} {klasse}."),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zweimal {zweites}, je {b_2:.0f} × {h_2:.0f} mm, "
        "unter {gamma:.0f}°, mit {n} {bolzen} {klasse}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, tra due {zweites}, {b_2:.0f} × {h_2:.0f} mm ciascuno, a"
            " {gamma:.0f}°, con {n} {bolzen} {klasse}."),
    (
        "V, N und M gelten im Schnittpunkt der Achsen. Dort liegt die Mitte der Bolzen: es gibt "
        "keinen Hebelarm."):
        (
            "V, N e M valgono dove gli [Achse:pl] si incrociano. Lì si trova il centro dei "
            "[Schraube:pl]: non c’è alcun [Hebelarm:sg]."),
    "Das Verdrehen der Hölzer um ihre eigene Achse, weil sie nebeneinander liegen.":
        "Che i [Holz:pl] girino attorno al proprio [Achse:sg], perché sono affiancati.",
    "Abstand der Reihen, quer zur Faser des Stabs":
        "Distanza tra una fila e l’altra, perpendicolare alla fibratura [Stab:del]",
    (
        "Am Material «{name}» ist f_c,90,d auf {ist:.2f} N/mm² geändert. Das zählt hier nicht: für"
        " diese Lage gilt der Wert der Norm für {sorte}."):
        (
            "[Material:Nel] «{name}» f_c,90,d è stato modificato a {ist:.2f} N/mm². Qui non conta:"
            " per questa posizione vale il valore [Norm:del] per {sorte}."),
    "Auf der Seite des Auflagers: an der Ecke reisst der Träger quer zur Faser auf":
        (
            "Dal lato [Auflager:del]: [Ecke:al] [Träger:il] si fende perpendicolarmente alla "
            "fibratura"),
    "Auf der anderen Seite: das Auflager drückt die Ecke zusammen":
        "Dall’altro lato: [Auflager:il] comprime [Ecke:il]",
    "Auflager": "[Auflager:Sg]",
    "Auflager bis Ecke": "[Auflager:Dal] [Ecke:al]",
    "Auflagerlänge": "Lunghezza d’appoggio",
    "Auflagerlänge, längs des Trägers": "Lunghezza d’appoggio, lungo [Träger:il]",
    "Beiwert für die Lage der Fläche": "Coefficiente per la posizione della superficie",
    "Bis zum nächsten Träger": "Fino [Träger:al] più vicina",
    "Bis zur nächsten Fläche": "Fino alla superficie più vicina",
    "Bis zur nächsten Stütze": "Fino [Stütze:al] più vicino",
    "Breite der Schwelle": "Larghezza [Schwelle:del]",
    "Breite der Stütze, quer zum Träger": "Larghezza [Stütze:del], trasversalmente [Träger:al]",
    "Breite der Stütze, quer zur Schwelle": "Larghezza [Stütze:del], trasversalmente [Schwelle:al]",
    "Breite des Trägers": "Larghezza [Träger:del]",
    "Breite des Unterzugs, längs des Trägers":
        "Larghezza [Balken:del] ribassata, lungo [Träger:il]",
    "Darf grösser sein": "Può essere maggiore",
    (
        "Der Träger kann höchstens auf der ganzen Breite des Unterzugs aufliegen: {ist:.0f} mm "
        "Auflagerlänge auf {bis:.0f} mm."):
        (
            "[Träger:Il] può appoggiare al massimo su tutta la larghezza [Balken:del] ribassata: "
            "{ist:.0f} mm di lunghezza d’appoggio su {bis:.0f} mm."),
    "Der Träger liegt mit seiner ganzen Höhe auf": "[Träger:Il] appoggia con tutta la sua altezza",
    "Der Träger selbst, auch sein Kippen am Auflager.":
        "[Träger:Il] stessa, compreso il suo ribaltamento [Auflager:al].",
    "Der Unterzug selbst.": "[Balken:Il] ribassata stessa.",
    "Die Ausklinkung ist so tief wie der Träger hoch: es bleibt nichts übrig.":
        "[Ausklinkung:Il] è profonda quanto [Träger:il] è alta: non resta nulla.",
    "Die Biegung im Rest des Trägers an der Ecke der Ausklinkung.":
        "[Biegung:Il] nella parte restante [Träger:del] [Ecke:al] [Ausklinkung:del].",
    (
        "Die Norm rechnet eine Ausklinkung nur bis zur halben Trägerhöhe und bis zu einem Abstand "
        "c von 0.4 · h ({stelle}): hier c = {c:.0f} mm, erlaubt sind {bis:.0f} mm."):
        (
            "[Norm:Il] tratta [Ausklinkung:un] solo fino a metà dell’altezza [Träger:del] e fino a"
            " una distanza c di 0.4 · h ({stelle}): qui c = {c:.0f} mm, sono ammessi {bis:.0f} mm."),
    "Die Stirn einer Stütze aus Holz: sie wird längs der Faser gedrückt":
        "L’estremità di [Stütze:un] di [Holz:sg]: è compressa lungo la fibratura",
    (
        "Diese Kraft hebt den Träger ab: das braucht eine Verankerung, und die ist hier nicht "
        "geprüft."):
        "Questa forza solleva [Träger:il]: serve [Verankerung:un], che qui non è controllato.",
    "Druck zwischen den Hölzern": "Compressione tra i [Holz:pl]",
    "Druckfestigkeit quer zur Faser für dieses Verfahren":
        "[Druckfestigkeit:Sg] perpendicolare alla fibratura per questo [Verfahren:sg]",
    "Druckfestigkeit quer zur Faser, am Ende eines Trägers":
        "[Druckfestigkeit:Sg] perpendicolare alla fibratura, all’estremità di [Träger:un]",
    "Druckfestigkeit quer zur Faser, mit Vorholz auf beiden Seiten":
        (
            "[Druckfestigkeit:Sg] perpendicolare alla fibratura, con una sporgenza su entrambi i "
            "lati"),
    "Ein Holz, das quer zum Träger durchläuft: auch es wird quer zur Faser gedrückt":
        (
            "[Holz:Un] che passa trasversalmente [Träger:al]: anch’esso è compresso "
            "perpendicolarmente alla fibratura"),
    (
        "Ein Träger aus Holz liegt auf einem Unterzug oder einer Stütze, mit oder ohne "
        "Ausklinkung: für die Auflagerkraft"):
        (
            "[Träger:Un] di [Holz:sg] appoggia su [Balken:un] ribassata o [Stütze:un], con o senza"
            " [Ausklinkung:sg]: per la reazione d’appoggio"),
    "Eindrückung": "Schiacciamento",
    "Eine Fläche, die in der Faser bis 30 mm weiter reicht, mit einem Beiwert":
        (
            "Una superficie che si estende fino a 30 mm in più lungo la fibratura, con un "
            "coefficiente"),
    "Eine Stütze aus Holz steht auf einem liegenden Holz und drückt es quer zur Faser: für Druck":
        (
            "[Stütze:Un] di [Holz:sg] sta su [Holz:un] orizzontale e lo comprime "
            "perpendicolarmente alla fibratura: per la compressione"),
    "Festwert der Holzart": "Costante della specie legnosa",
    (
        "Für Laubholz nennt die Norm keinen Beiwert ({stelle}): diese Ausklinkung braucht eine "
        "Verstärkung."):
        (
            "Per le latifoglie [Norm:il] non indica alcun coefficiente ({stelle}): questa "
            "[Ausklinkung:sg] richiede un rinforzo."),
    "Grössere Eindrückungen des Holzes schaden dem Tragwerk nicht: das ist nachgewiesen.":
        "Schiacciamenti maggiori [Holz:del] non danneggiano [Tragwerk:il]: è dimostrato.",
    (
        "Holz bricht quer zur Faser nicht, es drückt sich ein. Wo grössere Eindrückungen dem "
        "Tragwerk nicht schaden, lässt die Norm mehr zu: das muss nachgewiesen sein"):
        (
            "[Holz:Il] non si rompe perpendicolarmente alla fibratura, si schiaccia. Dove "
            "schiacciamenti maggiori non danneggiano [Tragwerk:il], [Norm:il] ammette di più: deve"
            " essere dimostrato"),
    "Höhe der Schwelle": "Altezza [Schwelle:del]",
    "Höhe des Trägers": "Altezza [Träger:del]",
    "Höhe des Unterzugs": "Altezza [Balken:del] ribassata",
    "Höhe, die über dem Auflager bleibt": "Altezza che resta sopra [Auflager:il]",
    "Keine Minderung: das Auflager drückt die Ecke zusammen":
        "Nessuna riduzione: [Auflager:il] comprime [Ecke:il]",
    "Keine Minderung: die Verstärkung nimmt den Querzug":
        "Nessuna riduzione: il rinforzo assorbe [Querzug:il]",
    "Keine|ausklinkung": "Nessuna",
    "Klein halten": "Tenere piccolo",
    "Lichter Abstand zum nächsten Träger auf dem Unterzug":
        "Distanza libera [Träger:dal] più vicina [Balken:sul] ribassata",
    "Lichter Abstand zur nächsten Kontaktfläche am Träger":
        "Distanza libera dalla superficie di contatto più vicina [Träger:sul]",
    "Lichter Abstand zur nächsten Stütze auf der Schwelle":
        "Distanza libera [Stütze:dal] più vicino [Schwelle:sul]",
    "Länge in der Faser, die mitträgt": "Lunghezza lungo la fibratura che collabora",
    "Längs der Schwelle": "Lungo [Schwelle:il]",
    "Minderung, weil die Ecke das Holz quer zur Faser aufreisst":
        "Riduzione, perché [Ecke:il] fende [Holz:il] perpendicolarmente alla fibratura",
    "Mit dem Anhang C": "Con l’appendice C",
    "Mit den Tabellen 6 und 7": "Con le tabelle 6 e 7",
    "Mit den gewöhnlichen Werten": "Con i valori consueti",
    (
        "Mit den höheren Werten: nur, wo nachgewiesen ist, dass grössere Eindrückungen dem "
        "Tragwerk nicht schaden"):
        (
            "Con i valori più alti: solo dove è dimostrato che schiacciamenti maggiori non "
            "danneggiano [Tragwerk:il]"),
    (
        "Neben der Fläche geht das Holz nicht auf beiden Seiten mindestens 100 mm weiter: es gilt "
        "der allgemeine Wert."):
        (
            "Accanto alla superficie [Holz:il] non prosegue di almeno 100 mm su entrambi i lati: "
            "vale il valore generale."),
    "Quer zur Schwelle": "Trasversalmente [Schwelle:al]",
    "Querkraft an der Ausklinkung": "[Querkraft:Sg] [Ausklinkung:al]",
    "Querkraft, die der Rest des Trägers trägt":
        "[Querkraft:Sg] portata dalla parte restante [Träger:del]",
    "Querzug gegen Widerstand der Verstärkung": "[Querzug:Sg] contro [Widerstand:sg] del rinforzo",
    "Schnitt quer zum Träger": "[Schnitt:Sg] trasversale [Träger:al]",
    "Schnitt quer zur Schwelle": "[Schnitt:Sg] trasversale [Schwelle:al]",
    "Schwelle": "[Schwelle:Sg]",
    "So weit geht die Schwelle neben der Stütze weiter":
        "Di quanto [Schwelle:il] prosegue accanto [Stütze:al]",
    "Stirn": "Testa",
    "Stütze quer zum Träger": "[Stütze:Sg] trasversalmente [Träger:al]",
    (
        "Stütze {b:.0f} × {h:.0f} mm aus {holz} auf einer Schwelle {b_2:.0f} × {h_2:.0f} mm aus "
        "{holz_2}. N wirkt in der Achse der Stütze."):
        (
            "[Stütze:Sg] {b:.0f} × {h:.0f} mm in {holz} su [Schwelle:un] {b_2:.0f} × {h_2:.0f} mm "
            "in {holz_2}. N agisce [Achse:nel] [Stütze:del]."),
    "Tiefe der Ausklinkung": "Profondità [Ausklinkung:del]",
    "Tiefe der Stütze, längs der Schwelle": "Profondità [Stütze:del], lungo [Schwelle:il]",
    (
        "Träger {b:.0f} × {h:.0f} mm aus {holz}, {l:.0f} mm aufgelegt auf eine {b_S:.0f} mm breite"
        " Stütze aus {holz_2}. V ist die ganze Kraft, die er hier abgibt."):
        (
            "[Träger:Sg] {b:.0f} × {h:.0f} mm in {holz}, appoggiata per {l:.0f} mm su [Stütze:un] "
            "largo {b_S:.0f} mm in {holz_2}. V è tutta la forza che trasmette qui."),
    (
        "Träger {b:.0f} × {h:.0f} mm aus {holz}, {l:.0f} mm aufgelegt auf einen Unterzug {b_2:.0f}"
        " × {h_2:.0f} mm aus {holz_2}. V ist die ganze Kraft, die er hier abgibt."):
        (
            "[Träger:Sg] {b:.0f} × {h:.0f} mm in {holz}, appoggiata per {l:.0f} mm su [Balken:un] "
            "ribassata {b_2:.0f} × {h_2:.0f} mm in {holz_2}. V è tutta la forza che trasmette qui."),
    "Unterlage": "Poggia su",
    "Unterzug": "[Balken:Sg] ribassata",
    "Unterzug, Breite": "[Balken:Sg] ribassata, larghezza",
    "Unterzug, Höhe": "[Balken:Sg] ribassata, altezza",
    "Unterzug, Vorholz links": "[Balken:Sg] ribassata, sporgenza a sinistra",
    "Unterzug, Vorholz rechts": "[Balken:Sg] ribassata, sporgenza a destra",
    "Vom Rand der Fläche bis zum Ende des Trägers":
        "[Rand:Dal] della superficie all’estremità [Träger:del]",
    "Vom Rand des Auflagers bis zur Ecke der Ausklinkung":
        "[Rand:Dal] [Auflager:del] [Ecke:al] [Ausklinkung:del]",
    "Von der Auflagerkraft bis zur Ecke der Ausklinkung":
        "Dalla reazione d’appoggio [Ecke:al] [Ausklinkung:del]",
    "Vorholz": "Sporgenza",
    "Vorholz der Schwelle links der Stütze": "Sporgenza [Schwelle:del] a sinistra [Stütze:del]",
    "Vorholz der Schwelle rechts der Stütze": "Sporgenza [Schwelle:del] a destra [Stütze:del]",
    "Vorholz des Unterzugs auf der anderen Seite des Trägers":
        "Sporgenza [Balken:del] ribassata dall’altro lato [Träger:del]",
    "Vorholz des Unterzugs auf der einen Seite des Trägers":
        "Sporgenza [Balken:del] ribassata da un lato [Träger:del]",
    "Vorholz links": "Sporgenza a sinistra",
    "Vorholz rechts": "Sporgenza a destra",
    "Was den Träger seitlich hält, und eine Kraft, die ihn abhebt.":
        "Ciò che trattiene lateralmente [Träger:il], e una forza che la solleva.",
    "Was die Kontaktfläche trägt, quer zur Faser gedrückt":
        "Ciò che porta la superficie di contatto, compressa perpendicolarmente alla fibratura",
    "Was die Stirn trägt, längs der Faser gedrückt":
        "Ciò che porta la testa, compressa lungo la fibratura",
    "Was die Stütze seitlich hält, und eine Kraft, die sie abhebt.":
        "Ciò che trattiene lateralmente [Stütze:il], e una forza che lo solleva.",
    "Was die Verstärkung quer zur Faser halten muss":
        "Ciò che il rinforzo deve trattenere perpendicolarmente alla fibratura",
    "Was die wirksame Fläche trägt, quer zur Faser gedrückt":
        "Ciò che porta la superficie efficace, compressa perpendicolarmente alla fibratura",
    "Was unter der Schwelle liegt.": "Ciò che sta sotto [Schwelle:il].",
    (
        "Wie die Verstärkung eingebaut ist: dicht an der Ecke und mindestens über 70 % der "
        "Trägerhöhe."):
        (
            "Come è posato il rinforzo: vicino [Ecke:al] e su almeno il 70 % dell’altezza "
            "[Träger:del]."),
    "Zug hebt die Stütze ab: das braucht eine Verankerung, und die ist hier nicht geprüft.":
        "La trazione solleva [Stütze:il]: serve [Verankerung:un], che qui non è controllato.",
    (
        "an der Ecke zieht die Auflagerkraft das Holz quer zur Faser auf. Schon eine kleine "
        "Ausklinkung kostet darum viel"):
        (
            "[Ecke:al] la reazione d’appoggio apre [Holz:il] perpendicolarmente alla fibratura. "
            "Perciò anche una piccola [Ausklinkung:sg] costa molto"),
    (
        "beide stehen in der Norm. Mit dem Anhang C zählt eine etwas längere Fläche mit einem "
        "kleineren Wert: das hilft bei kurzen Auflagern"):
        (
            "entrambi si trovano [Norm:nel]. Con l’appendice C conta una superficie un po’ più "
            "lunga con un valore più piccolo: aiuta con [Auflager:pl] corti"),
    "der Rest des Trägers": "la parte restante [Träger:del]",
    "der Träger": "[Träger:il]",
    (
        "der Träger, der hier endet oder durchläuft. Geprüft ist nur sein Auflager, nicht seine "
        "Biegung im Feld"):
        (
            "[Träger:il] che qui termina o prosegue. È controllato solo il suo [Auflager:sg], non "
            "la sua [Biegung:sg] in [Feld:sg]"),
    "der Unterzug": "[Balken:il] ribassata",
    (
        "die Norm rechnet nur Ausklinkungen bis zur halben Höhe, mit der Auflagerkraft höchstens "
        "0.4 · h neben der Ecke"):
        (
            "[Norm:il] tratta solo le [Ausklinkung:pl] fino a metà altezza, con la reazione "
            "d’appoggio al massimo a 0.4 · h [Ecke:dal]"),
    (
        "die Normalkraft, Druck ist negativ. Zug hebt die Stütze ab: das prüft die App nicht und "
        "sagt es"):
        (
            "[Normalkraft:il], la compressione è negativa. La trazione solleva [Stütze:il]: l’app "
            "non lo controlla e lo dice"),
    "die Schwelle": "[Schwelle:il]",
    "die Stirn der Stütze": "la testa [Stütze:del]",
    (
        "die Stütze drückt mit ihrer Stirn längs der Faser: dort trägt sie viel mehr als die "
        "Schwelle quer dazu"):
        (
            "[Stütze:il] preme con la testa lungo la fibratura: lì porta molto più [Schwelle:del] "
            "trasversalmente"),
    "die Verstärkung": "il rinforzo",
    "einen Unterzug drückt der Träger quer zur Faser, eine Stütze an ihrer Stirn":
        (
            "[Träger:il] comprime [Balken:un] ribassata perpendicolarmente alla fibratura, "
            "[Stütze:un] sulla testa"),
    (
        "etwa Vollgewindeschrauben dicht an der Ecke, senkrecht zur Faser. Ihren Widerstand gibt "
        "der Hersteller an"):
        (
            "ad esempio [Vollgewindeschraube:pl] vicino [Ecke:al], perpendicolari alla fibratura. "
            "Il produttore indica la loro [Widerstand:sg]"),
    (
        "geht das Holz auf beiden Seiten mindestens 100 mm weiter, helfen die Fasern daneben mit, "
        "und es trägt mehr"):
        (
            "se [Holz:il] prosegue di almeno 100 mm su entrambi i lati, le fibre accanto "
            "collaborano, e porta di più"),
    "geht der Träger mindestens 100 mm über das Auflager hinaus, trägt Vollholz mehr":
        (
            "se [Träger:il] sporge di almeno 100 mm oltre [Auflager:il], [Holz:il] massiccio porta"
            " di più"),
    "hier drückt das Auflager die Ecke zusammen: es zählt nur, dass der Träger weniger hoch ist":
        "qui [Auflager:il] comprime [Ecke:il]: conta solo che [Träger:il] è meno alta",
    "ist eines der Hölzer schmaler, drückt es nur dort, wo beide liegen":
        "se uno dei [Holz:pl] è più stretto, preme solo dove si sovrappongono",
    "je Kombination der Bemessungswert der ganzen Kraft, die der Träger hier abgibt":
        (
            "per ogni combinazione, [Bemessungswert:il] di tutta la forza che [Träger:il] "
            "trasmette qui"),
    "je Kombination der Bemessungswert in der Achse der Stütze":
        "per ogni combinazione, [Bemessungswert:il] [Achse:nel] [Stütze:del]",
    "nach unten positiv. Eine, die den Träger abhebt, prüft die App nicht und sagt es":
        "positiva verso il basso. L’app non controlla quella che solleva [Träger:il], e lo dice",
    "Überstand": "Sporgenza",
    "Überstand des Trägers über das Auflager hinaus": "Sporgenza [Träger:del] oltre [Auflager:il]",
    "Die Kontaktfläche mit einer Festigkeit, die vom Vorholz abhängt":
        "La superficie di contatto con una [Druckfestigkeit:sg] che dipende dalla sporgenza",
    "Auf dieser Länge kann das Holz vor der Strebe abscheren":
        "Su questa lunghezza [Holz:il] davanti [Druckstrebe:al] può cedere per [Schub:sg]",
    "Beide Einschnitte zusammen": "I due intagli insieme",
    "Breite der Strebe": "Larghezza [Druckstrebe:del]",
    "Breite des Gurts": "Larghezza del corrente",
    "Das Vorholz ist zu kurz: mindestens {ab:.0f} mm ({stelle}).":
        "La sporgenza è troppo corta: almeno {ab:.0f} mm ({stelle}).",
    (
        "Der Einschnitt ist länger, als die Strebe breit auf dem Gurt steht: weniger tief "
        "schneiden oder eine höhere Strebe wählen."):
        (
            "L’intaglio è più lungo del tratto su cui [Druckstrebe:il] poggia sul corrente: "
            "intagliare meno in profondità o scegliere [Druckstrebe:un] più alto."),
    (
        "Der Gurt neben dem Einschnitt, und was die Kraft quer zu ihm hält: sein Auflager gehört "
        "unter den Schnittpunkt der Achsen."):
        (
            "Il corrente accanto all’intaglio, e ciò che regge la forza perpendicolare a esso: il "
            "suo [Auflager:sg] va posto sotto il punto in cui [Achse:i] si incontrano."),
    "Der hintere Einschnitt muss mehr als {um:.0f} mm tiefer sein als der vordere ({stelle}).":
        (
            "L’intaglio posteriore deve essere più profondo di quello anteriore di oltre {um:.0f} "
            "mm ({stelle})."),
    "Die Strebe selbst, auch ihr Knicken.":
        "[Druckstrebe:Il] stesso, compresa la sua [Knicken:sg].",
    "Doppelt": "Doppio",
    "Druck am Versatz": "Compressione nel [Versatz:sg]",
    "Druckfestigkeit schräg zur Faser, Holz auf Holz":
        "[Druckfestigkeit:Sg] inclinata rispetto alla fibratura, [Holz:sg] su [Holz:sg]",
    (
        "Ein Einschnitt von {ist:.0f} mm ist zu tief: hier sind höchstens {bis:.0f} mm erlaubt "
        "({stelle})."):
        (
            "Un intaglio di {ist:.0f} mm è troppo profondo: qui sono ammessi al massimo {bis:.0f} "
            "mm ({stelle})."),
    "Ein Einschnitt vorn an der Strebe": "Un intaglio davanti [Druckstrebe:al]",
    "Eine Strebe aus Holz drückt in einem Einschnitt auf einen Gurt, nur über Kontakt: für Druck":
        (
            "[Druckstrebe:Un] di [Holz:sg] preme in un intaglio di un corrente, solo per contatto:"
            " per la compressione"),
    "Einfach": "Semplice",
    "Einschnitt": "Intaglio",
    "Gurt": "Corrente",
    "Gurt am Versatz": "Corrente nel [Versatz:sg]",
    "Höhe der Strebe, quer zu ihrer Achse":
        "Altezza [Druckstrebe:del], perpendicolarmente al suo [Achse:sg]",
    "Höhe des Gurts": "Altezza del corrente",
    "Höhe, die unter dem Einschnitt bleibt": "Altezza che resta sotto l’intaglio",
    "Kraft in der Strebe, bei der das Vorholz abschert":
        "Forza nel [Druckstrebe:sg] con cui la sporgenza cede per [Schub:sg]",
    "Länge, auf der das Vorholz abschert": "Lunghezza su cui la sporgenza cede per [Schub:sg]",
    "Moment, weil der Zug in der Achse des ganzen Gurts angreift":
        "[Moment:Sg], perché la trazione agisce [Achse:nel] del corrente intero",
    "Restquerschnitt": "[Querschnitt:Sg] restante",
    "Schnitt quer zum Gurt": "[Schnitt:Sg] perpendicolare al corrente",
    "Strebe": "[Druckstrebe:Sg]",
    (
        "Strebe {b:.0f} × {d:.0f} mm aus {holz}, unter {beta:.0f}° auf einem Gurt {b_2:.0f} × "
        "{h:.0f} mm aus {holz_2}. N ist die Kraft in der Strebe."):
        (
            "[Druckstrebe:Sg] {b:.0f} × {d:.0f} mm in {holz}, a {beta:.0f}° su un corrente "
            "{b_2:.0f} × {h:.0f} mm in {holz_2}. N è la forza nel [Druckstrebe:sg]."),
    "Tiefe des Einschnitts": "Profondità dell’intaglio",
    "Tiefe des hinteren Einschnitts": "Profondità dell’intaglio posteriore",
    "Tiefe des vorderen Einschnitts": "Profondità dell’intaglio anteriore",
    "Tiefe hinten": "Profondità posteriore",
    "Tiefe vorn": "Profondità anteriore",
    "Vorholz des Gurts, von seinem Ende bis zum Einschnitt":
        "Sporgenza del corrente, dalla sua estremità all’intaglio",
    "Was der Gurt unter der ganzen Strebe trägt":
        "Ciò che porta il corrente sotto l’intero [Druckstrebe:sg]",
    "Was die Stirn des Einschnitts trägt": "Ciò che porta la testa dell’intaglio",
    "Was die Strebe seitlich hält und gegen Abheben sichert, etwa ein Bolzen.":
        (
            "Ciò che tiene [Druckstrebe:il] di lato e lo assicura contro il sollevamento, per "
            "esempio [Schraube:un]."),
    "Widerstandsmoment des Restquerschnitts": "[Widerstandsmoment:Sg] [Querschnitt:del] restante",
    "Winkel zum Gurt": "Inclinazione sul corrente",
    "Winkel zwischen Strebe und Gurt": "Inclinazione tra [Druckstrebe:sg] e corrente",
    "Winkel zwischen der Kraft und der Faser an der Stirn":
        "Inclinazione tra la forza e la fibratura sulla testa",
    (
        "Zug zieht die Strebe aus dem Versatz: das braucht eine andere Verbindung, und die ist "
        "hier nicht geprüft."):
        (
            "La trazione estrae [Druckstrebe:il] [Versatz:dal]: serve un altro collegamento, e qui"
            " non è controllato."),
    "Zug, den die Strebe in den Gurt bringt":
        "Trazione che [Druckstrebe:il] introduce nel corrente",
    "Zwei Einschnitte hintereinander, der hintere tiefer: für grössere Kräfte":
        "Due intagli uno dietro l’altro, quello posteriore più profondo: per forze maggiori",
    (
        "das Holz zwischen dem Einschnitt und dem Ende des Gurts. Ist es zu kurz, schert es ab; "
        "die Norm verlangt mindestens 150 mm"):
        (
            "[Holz:il] tra l’intaglio e l’estremità del corrente. Se è troppo corto, cede per "
            "[Schub:sg]; [Norm:il] richiede almeno 150 mm"),
    "das Vorholz, auf Abscheren": "la sporgenza, a [Schub:sg]",
    "der Gurt unter der Strebe": "il corrente sotto [Druckstrebe:il]",
    "der Rest des Gurts am Einschnitt": "il resto del corrente all’intaglio",
    (
        "die Normalkraft, Druck ist negativ. Zug zieht die Strebe heraus: das prüft die App nicht "
        "und sagt es"):
        (
            "[Normalkraft:il], la compressione è negativa. La trazione estrae [Druckstrebe:il]: "
            "l’app non lo controlla e lo dice"),
    "die Stirn des Einschnitts, im Gurt": "la testa dell’intaglio, nel corrente",
    "die Stirn des Einschnitts, in der Strebe": "la testa dell’intaglio, nel [Druckstrebe:sg]",
    (
        "die Stirn halbiert den stumpfen Winkel zwischen Strebe und Gurt: so drückt sie auf beide "
        "Hölzer gleich schräg"):
        (
            "la testa dimezza l’apertura ottusa tra [Druckstrebe:sg] e corrente: così preme su "
            "entrambi i pezzi con la stessa inclinazione"),
    (
        "die hintere Stirn steht rechtwinklig zur Strebe. Beide drücken zusammen, dafür müssen sie"
        " genau passen"):
        (
            "la testa posteriore è perpendicolare [Druckstrebe:al]. Entrambe premono insieme, "
            "perciò devono combaciare con precisione"),
    (
        "ein einfacher Einschnitt geht höchstens auf ein Viertel der Höhe, bei steilen Streben auf"
        " ein Sechstel"):
        (
            "un intaglio semplice arriva al massimo a un quarto dell’altezza, a un sesto con "
            "[Druckstrebe:pl] ripidi"),
    "unter dem Einschnitt bleibt weniger Holz für den Zug, den die Strebe in den Gurt bringt":
        (
            "sotto l’intaglio resta meno [Holz:sg] per la trazione che [Druckstrebe:il] introduce "
            "nel corrente"),
    (
        "zwischen den Achsen der beiden Hölzer. Je flacher die Strebe, desto mehr schiebt sie das "
        "Holz davor weg"):
        (
            "tra [Achse:i] dei due pezzi. Più [Druckstrebe:il] è piatto, più spinge via [Holz:il] "
            "davanti a sé"),
    "je Kombination der Bemessungswert in der Achse der Strebe":
        "per ogni combinazione, [Bemessungswert:il] [Achse:nel] [Druckstrebe:del]",
    "Ab der Oberfläche, neben der Bewehrung des Fundaments; ein Haken zählt nicht":
        "Dalla superficie, accanto [Bewehrung:al] [Fundament:del]; un gancio non conta",
    "Abstand der Anker vom Rand der Platte, in der Richtung des Stegs":
        "Distanza [Ankerschraube:dei] [Rand:dal] [Fussplatte:del], nella direzione [Steg:del]",
    "Abstand vom Rand": "Distanza [Rand:dal]",
    "Abstand zur Bewehrung": "Distanza [Bewehrung:dal]",
    "Am Flansch, auf der Seite der Anker.":
        "All’attacco [Flansch:del], dal lato [Ankerschraube:dei].",
    "Am stärker belasteten Flansch zusammen": "Insieme all’attacco [Flansch:del] più caricata",
    "Anker auf Zug": "[Ankerschraube:Pl] a trazione",
    "Anker je Seite der Stütze": "[Ankerschraube:Pl] per lato [Stütze:del]",
    "Ankerschraube": "[Ankerschraube:Sg]",
    "Auf der anderen Seite stehen gleich viele": "Dall’altro lato ce ne sono altrettanti",
    "Beide Flansche drücken, der eine mehr.": "Entrambe le [Flansch:pl] premono, una di più.",
    "Beide Flansche drücken: Die Anker bekommen keinen Zug.":
        "Entrambe le [Flansch:pl] premono: [Ankerschraube:i] non ricevono trazione.",
    (
        "Biegesteif: eine Fussplatte auf Mörtel, mit Ankern auf beiden Seiten der Stütze, für "
        "Druck, Zug, Querkraft und Moment"):
        (
            "Rigido: [Fussplatte:un] su [Mörtel:sg], con [Ankerschraube:pl] su entrambi i lati "
            "[Stütze:del], per compressione, trazione, [Querkraft:sg] e [Moment:sg]"),
    "Biegung der Fussplatte": "[Biegung:Sg] [Fussplatte:del]",
    "Breite der Platte, die den Zug zum Flansch trägt: je Anker unter 45°":
        (
            "Larghezza [Fussplatte:del] che porta la trazione fino [Flansch:al]: a 45° per ogni "
            "[Ankerschraube:sg]"),
    (
        "Das Gewinde hält. Was eine Ankerschraube aus dem Beton reisst, sagen SIA 262 und SIA 263 "
        "nicht ({stelle}): das ist hier nicht geprüft."):
        (
            "La filettatura tiene. Che cosa strappa [Ankerschraube:un] [Beton:dal], SIA 262 e SIA "
            "263 non lo dicono ({stelle}): qui non è verificato."),
    "Die Anker gehen durch den ganzen Beton: l_v muss weniger als {bis:.0f} mm sein.":
        (
            "[Ankerschraube:I] attraversano tutto [Beton:il]: l_v deve essere minore di {bis:.0f} "
            "mm."),
    (
        "Die Anker sind gerippte Stäbe aus {stahl} mit geschnittenem Gewinde. Verankert wird ihre "
        "Fliessgrenze, nicht nur der Zug, der wirkt: der Stahl gibt so vor dem Beton nach "
        "({stelle})."):
        (
            "[Ankerschraube:I] sono barre nervate in {stahl} con filettatura tagliata. Si ancora "
            "il loro [Fliessgrenze:sg], non solo la trazione che agisce: così l’acciaio cede prima"
            " [Beton:del] ({stelle})."),
    (
        "Die Anker stehen breiter als der Flansch: bei {n} je Seite darf p_A höchstens {bis:.0f} "
        "mm sein."):
        (
            "[Ankerschraube:I] superano la larghezza [Flansch:del]: con {n} per lato, p_A può "
            "essere al massimo {bis:.0f} mm."),
    "Die Anker stehen zu nah am Rand der Platte: b_p muss mindestens {ab:.0f} mm sein.":
        (
            "[Ankerschraube:I] sono troppo vicini [Rand:al] [Fussplatte:del]: b_p deve essere "
            "almeno {ab:.0f} mm."),
    (
        "Die Anker stehen zu nah: {zeichen} muss für {groesse} mindestens {ab:.0f} mm sein "
        "({stelle})."):
        (
            "[Ankerschraube:I] sono troppo vicini: {zeichen} deve essere almeno {ab:.0f} mm per "
            "{groesse} ({stelle})."),
    (
        "Die Knagge gibt V tiefer ab, als es ankommt. Das Moment daraus hält dieser Druck nicht im"
        " Gleichgewicht: es bräuchte Anker auf Zug, und die sind hier nicht geprüft. Dafür gibt es"
        " den eingespannten Stützenfuss."):
        (
            "[Knagge:Il] trasmette V più in basso di dove arriva. Questa compressione non "
            "equilibra [Moment:il] che ne risulta: servirebbero [Ankerschraube:pl] a trazione, e "
            "qui non sono verificati. Per questo c’è [Stützenfuss:il] incastrato."),
    "Die Knagge {profil} stösst an die Anker.":
        "[Knagge:Il] {profil} urta contro [Ankerschraube:i].",
    (
        "Die Platte hält die Anker allein, als Kragarm ab dem Flansch. Ihr Rand muss sich dafür "
        "nicht abstützen: darum keine Hebelkräfte in den Ankern."):
        (
            "[Fussplatte:Il] tiene [Ankerschraube:i] da sola, come [Kragarm:sg] a partire "
            "[Flansch:dal]. Il suo [Rand:sg] non deve appoggiarsi per questo: quindi nessun "
            "effetto leva [Ankerschraube:nei]."),
    (
        "Die Querbewehrung am Stoss der Anker ({stelle}), und wie das Fundament ihren Zug "
        "weiterträgt."):
        (
            "[Bewehrung:Il] trasversale nella sovrapposizione [Ankerschraube:dei] ({stelle}), e "
            "come [Fundament:il] trasmette la loro trazione."),
    "Die Stäbe liegen auseinander: um ihren Achsabstand länger":
        "Le barre sono distanziate: più lunga della distanza tra i loro [Achse:pl]",
    "Die ganze Platte hebt ab: Unter ihr drückt nichts.":
        "Tutta [Fussplatte:il] si solleva: sotto non preme nulla.",
    "Druck unter dem Flansch": "Compressione sotto [Flansch:il]",
    "Druck unter dem Flansch, im Gleichgewicht mit den Ankern":
        "Compressione sotto [Flansch:il], in [Gleichgewicht:sg] con [Ankerschraube:i]",
    "Druck unter dem stärker belasteten Flansch": "Compressione sotto [Flansch:il] più caricata",
    "C am Flansch [kN]": "C [Flansch:sul] [kN]",
    "Ein Betonstahl mit Gewinde, der mit der Bewehrung des Fundaments übergreift":
        "Una barra di [Betonstahl:sg] filettata, sovrapposta [Bewehrung:al] [Fundament:del]",
    "Ein Flansch drückt, auf der anderen Seite ziehen die Anker.":
        "[Flansch:Un] preme, dall’altro lato [Ankerschraube:i] tirano.",
    "Ein Gewinde {groesse} passt nicht auf einen Stab ⌀{D:.0f}: er muss mindestens so dick sein.":
        (
            "Una filettatura {groesse} non va su una barra ⌀{D:.0f}: deve essere almeno "
            "altrettanto spessa."),
    "Ein Moment um die schwache Achse und eine Querkraft längs der Flansche.":
        "[Moment:Un] attorno [Achse:al] debole e [Querkraft:un] lungo [Flansch:i].",
    "Ein Produkt mit seinem Widerstand im Beton, als Bemessungswert vom Hersteller":
        (
            "Un prodotto con la sua [Widerstand:sg] [Beton:nel], come [Bemessungswert:sg] del "
            "produttore"),
    "Gerippter Stab": "Barra nervata",
    "Gewinde des Ankers": "Filettatura [Ankerschraube:del]",
    "Kraft je Länge an einem Flansch, aus dem Moment":
        "Forza per lunghezza su [Flansch:un], dovuta [Moment:al]",
    "Lichter Abstand der Anker zu den Stäben im Fundament":
        "Distanza libera [Ankerschraube:dei] dalle barre [Fundament:nel]",
    "Länge der Anker im Beton": "Lunghezza [Ankerschraube:dei] [Beton:nel]",
    "Länge der Anker im Beton, gerade": "Lunghezza [Ankerschraube:dei] [Beton:nel], diritta",
    "Länge im Beton": "Lunghezza [Beton:nel]",
    "Längs des Flanschs": "Lungo [Flansch:il]",
    "M unter der Platte [kNm]": "M sotto [Fussplatte:il] [kNm]",
    "Mit Kopf oder Ankerplatte im Beton: was der Beton hält, bleibt offen":
        "Con testa o piastrina [Beton:nel]: quanto tiene [Beton:il] resta aperto",
    "Moment in der Platte am Flansch": "[Moment:Sg] [Fussplatte:nel] all’attacco [Flansch:del]",
    "Moment unter der Platte, mit dem der Knagge":
        "[Moment:Sg] sotto [Fussplatte:il], con quello [Knagge:del]",
    "Moment, das die Platte plastisch trägt": "[Moment:Sg] che [Fussplatte:il] porta plasticamente",
    (
        "N und M gehen als Kräftepaar in den Beton: Druck unter einem Flansch, Zug in den Ankern "
        "der anderen Seite. Was unter dem Steg drückt, zählt nicht."):
        (
            "N e M passano [Beton:nel] come coppia: compressione sotto [Flansch:un], trazione "
            "[Ankerschraube:nei] dell’altro lato. Ciò che preme sotto [Steg:il] non conta."),
    "Nach Datenblatt": "Secondo scheda tecnica",
    "Nach dem Datenblatt des Ankers.": "Secondo la scheda tecnica [Ankerschraube:del].",
    "Naht am Flansch der Stütze": "[Naht:Sg] [Flansch:sul] [Stütze:del]",
    "Naht am Steg der Stütze": "[Naht:Sg] [Steg:sul] [Stütze:del]",
    (
        "Neben den Ankern bleibt kein Platz für die Stäbe des Fundaments: p_A muss mehr als "
        "{ab:.0f} mm sein."):
        (
            "Accanto [Ankerschraube:ai] non resta posto per le barre [Fundament:del]: p_A deve "
            "superare {ab:.0f} mm."),
    "Null, wo sie sich berühren; über 50 mm oder 4 · Ø wird der Stoss länger":
        "Zero dove si toccano; oltre 50 mm o 4 · Ø la sovrapposizione si allunga",
    "Nötige gegen vorhandene Länge im Beton":
        "Lunghezza necessaria e lunghezza disponibile [Beton:nel]",
    "Resultierende je Länge am Steg": "Risultante per lunghezza [Steg:sul]",
    "Stosslänge mit der Bewehrung des Fundaments":
        "Lunghezza di sovrapposizione con [Bewehrung:il] [Fundament:del]",
    "Unter dem Gewinde, mindestens so dick wie dieses":
        "Sotto la filettatura, spessa almeno quanto essa",
    "Vom Flansch zu den Ankern: so weit kragt die Platte aus":
        "[Flansch:Dal] [Ankerschraube:ai]: fin qui sporge [Fussplatte:il]",
    "Von der Achse der Stütze zu den Ankern": "[Achse:Dal] [Stütze:del] [Ankerschraube:ai]",
    "Von der Achse der Stütze zur Mitte des Drucks":
        "[Achse:Dal] [Stütze:del] al centro della compressione",
    "Was das Gewinde eines Ankers trägt": "Quanto porta la filettatura di [Ankerschraube:un]",
    "Was der Streifen unter einem Flansch trägt": "Quanto porta la striscia sotto [Flansch:un]",
    "Widerstand der Anker nach: {quelle}.":
        "[Widerstand:Sg] [Ankerschraube:dei] secondo: {quelle}.",
    "Widerstand je Anker": "[Widerstand:Sg] per [Ankerschraube:sg]",
    "Wie weit sich der Fuss verdreht: ganz starr ist er nie.":
        "Di quanto ruota il piede: non è mai del tutto rigido.",
    (
        "Zug am Fuss braucht Anker, und die sind hier nicht geprüft: Dafür gibt es den "
        "eingespannten Stützenfuss."):
        (
            "Una trazione al piede richiede [Ankerschraube:pl], e qui non sono verificati: per "
            "questo c’è [Stützenfuss:il] incastrato."),
    "Zug der Anker auf einer Seite, mit dem Zug der Stütze":
        "Trazione [Ankerschraube:dei] da un lato, con la trazione [Stütze:del]",
    "Zug der Anker auf einer Seite: was der Druck der Stütze nicht hält":
        "Trazione [Ankerschraube:dei] da un lato: ciò che la compressione [Stütze:del] non tiene",
    "T der Anker [kN]": "T [Ankerschraube:dei] [kN]",
    "Zug einer Ankerreihe: die Stütze zieht, und unter ihr drückt nichts":
        "Trazione di una fila di [Ankerschraube:pl]: [Stütze:il] tira, e sotto non preme nulla",
    "Zug gegen Widerstand": "Trazione e [Widerstand:sg]",
    "Zug je Anker": "Trazione per [Ankerschraube:sg]",
    "Zugfestigkeit des Betonstahls, mindestens": "[Zugfestigkeit:Sg] [Betonstahl:del], almeno",
    "Zugwiderstand je Anker nach Datenblatt":
        "[Widerstand:Sg] a trazione per [Ankerschraube:sg] secondo la scheda tecnica",
    "Zum Widerstand der Anker fehlt noch, woher er kommt.":
        "Per [Widerstand:il] [Ankerschraube:dei] manca ancora la provenienza.",
    (
        "Zwischen Flansch und Ankern ist zu wenig Platz: e_A darf höchstens {bis:.0f} mm sein, "
        "oder die Platte wird länger."):
        (
            "Tra [Flansch:il] e [Ankerschraube:i] c’è troppo poco posto: e_A può essere al massimo"
            " {bis:.0f} mm, oppure [Fussplatte:il] si allunga."),
    (
        "ausserhalb des Flanschs und nicht breiter als er: nur so trägt die Platte ihren Zug zur "
        "Stütze"):
        (
            "all’esterno [Flansch:del] e non più larghi di essa: solo così [Fussplatte:il] porta "
            "la loro trazione [Stütze:al]"),
    (
        "das Moment um die starke Achse; sein Vorzeichen spielt keine Rolle, weil auf beiden "
        "Seiten gleich viele Anker stehen"):
        (
            "[Moment:il] attorno [Achse:al] forte; il suo segno non conta, perché su entrambi i "
            "lati ci sono altrettanti [Ankerschraube:pl]"),
    "die Knagge gibt V tiefer ab, als es ankommt: was daraus entsteht, kommt zu M dazu":
        "[Knagge:il] trasmette V più in basso di dove arriva: ciò che ne risulta si aggiunge a M",
    (
        "die Normalkraft, Druck ist negativ. Der kleinste Druck gibt oft den grössten Zug in den "
        "Ankern: es braucht auch diese Kombination"):
        (
            "[Normalkraft:il], la compressione è negativa. La compressione più piccola dà spesso "
            "la trazione più grande [Ankerschraube:nei]: serve anche questa combinazione"),
    (
        "die Normalkraft, Druck ist negativ. Zug braucht Anker im Beton: dafür gibt es den "
        "eingespannten Stützenfuss"):
        (
            "[Normalkraft:il], la compressione è negativa. Una trazione richiede "
            "[Ankerschraube:pl] [Beton:nel]: per questo c’è [Stützenfuss:il] incastrato"),
    "die Querkraft längs des Stegs; ihr Vorzeichen spielt keine Rolle":
        "[Querkraft:il] lungo [Steg:il]; il suo segno non conta",
    (
        "ein Betonstahl mit Gewinde, der gerade im Fundament steckt und neben einem Stab der "
        "Bewehrung liegt. Er braucht viel Tiefe: der Stahl muss fliessen, bevor er aus dem Beton "
        "reisst"):
        (
            "una barra di [Betonstahl:sg] filettata, diritta [Fundament:nel] accanto a una barra "
            "[Bewehrung:del]. Le serve molta profondità: l’acciaio deve snervarsi prima di "
            "strapparsi [Beton:dal]"),
    (
        "geprüft ist nur ihr Gewinde. Was sie im Beton hält, bleibt offen: SIA 262 und SIA 263 "
        "sagen es nicht"):
        (
            "è verificata solo la sua filettatura. Che cosa lo tiene [Beton:nel] resta aperto: SIA"
            " 262 e SIA 263 non lo dicono"),
    (
        "in der Richtung des Stegs. Je länger, desto weiter aussen stehen die Anker und desto "
        "weniger ziehen sie – aber desto mehr biegt sich die Platte"):
        (
            "nella direzione [Steg:del]. Più è lunga, più [Ankerschraube:i] stanno all’esterno e "
            "meno tirano – ma più [Fussplatte:il] si inflette"),
    "sie halten nur Zug, nie V": "tengono solo trazione, mai V",
    (
        "sie muss zwei Dinge halten: den Druck neben dem einen Flansch und den Zug der Anker neben"
        " dem anderen"):
        (
            "deve tenere due cose: la compressione accanto a [Flansch:un] e la trazione "
            "[Ankerschraube:dei] accanto all’altra"),
    (
        "{stuetze} auf einer Fussplatte {h_p:.0f} × {b_p:.0f} × {t:.0f} mm, auf {t_m:.0f} mm "
        "Mörtel, mit {n} Ankern {groesse} auf jeder Seite. N, V und M gelten an der Unterkante der"
        " Platte, V längs des Stegs und M um die starke Achse."):
        (
            "{stuetze} su [Fussplatte:un] di {h_p:.0f} × {b_p:.0f} × {t:.0f} mm, su {t_m:.0f} mm "
            "di [Mörtel:sg], con {n} [Ankerschraube:pl] {groesse} su ogni lato. N, V e M valgono "
            "sul lato inferiore [Fussplatte:del], V lungo [Steg:il] e M attorno [Achse:al] forte."),
    "Abstand der Anker": "Distanza [Ankerschraube:dei]",
    "Abstand der Anker untereinander, längs des Flanschs":
        "Distanza [Ankerschraube:dei] tra loro, lungo [Flansch:il]",
    "Als Bemessungswert, für Stahl und Beton, mit diesen Abständen und Rändern":
        (
            "Come [Bemessungswert:sg], per l’acciaio e [Beton:il], con queste distanze e questi "
            "[Rand:pl]"),
    "Durchmesser des gerippten Stabs": "Diametro del ferro nervato",
    "Ob der Widerstand aus dem Datenblatt für diese Abstände, Ränder und diesen Beton gilt.":
        (
            "Se [Widerstand:il] della scheda tecnica vale per queste distanze, questi [Rand:pl] e "
            "questo [Beton:sg]."),
    (
        "für ein Produkt. Sein Widerstand gilt für Stahl und Beton zusammen und hängt an Abständen"
        " und Rändern"):
        (
            "per un prodotto. La sua [Widerstand:sg] vale per acciaio e [Beton:sg] insieme e "
            "dipende da distanze e [Rand:pl]"),
    "Anker|fuss": "[Ankerschraube:Pl]",
    "1000 mm: dann sind N, V und M Werte je Meter": "1000 mm: N, V e M sono allora valori al metro",
    "Abstand der Stäbe von Achse zu Achse": "Distanza tra le barre, da centro a centro",
    "Am Ende abgebogen: das spart 15 Durchmesser Länge":
        "Piegate all’estremità: si risparmia una lunghezza di 15 diametri",
    "An beiden Seiten": "Sui due lati",
    (
        "Beton {oben} auf {unten}, die Fuge {d:.0f} mm dick. N, V und M gelten für einen Streifen "
        "von {b:.0f} mm, N in der Mitte der Dicke."):
        (
            "[Beton:Sg] {oben} su {unten}, giunto spesso {d:.0f} mm. N, V e M valgono per una "
            "striscia di {b:.0f} mm, N a metà dello spessore."),
    "Beton–Beton": "[Beton:Sg]–[Beton:sg]",
    "Breite des Streifens, für den die Kräfte gelten":
        "Larghezza della striscia per cui valgono le forze",
    "Der Stahl könnte hier fliessen: der Stoss hält mehr als seine Fliessgrenze":
        (
            "Qui l’acciaio potrebbe snervarsi: la sovrapposizione regge più del suo "
            "[Fliessgrenze:sg]"),
    "Der Zug ist grösser, als die Stäbe tragen.": "La trazione supera quanto portano le barre.",
    "Der Zug öffnet die Fuge: keine Haftung": "La trazione apre il giunto: nessuna adesione",
    "Dicke der Fuge, in der Richtung von V": "Spessore del giunto, nella direzione di V",
    "Die Bauteile neben der Fuge, auch ihre Querkraft.":
        "Gli elementi accanto al giunto, compresa la loro [Querkraft:sg].",
    "Die Bewehrung über der Fuge ist gleich dick, gleich verteilt und liegt an den Stäben an.":
        (
            "[Bewehrung:Il] sopra il giunto ha lo stesso diametro, la stessa distribuzione e tocca"
            " le barre."),
    "Die Fuge haftet auf der ganzen Dicke": "Il giunto aderisce su tutto lo spessore",
    "Die Fuge ist offen: Nur die Stäbe halten.": "Il giunto è aperto: reggono solo le barre.",
    "Die Fuge trägt schon Normalkraft und Moment nicht: für V bleibt nichts.":
        "Il giunto non porta già [Normalkraft:il] e [Moment:il]: per V non resta nulla.",
    "Die Fuge von oben, ein Streifen b": "Il giunto dall’alto, una striscia b",
    "Die Oberfläche des älteren Betons ist {flaeche}, dazu sauber und feucht ({stelle}).":
        (
            "La superficie del [Beton:sg] più vecchio è {flaeche}, inoltre pulita e umida "
            "({stelle})."),
    (
        "Die Querbewehrung am Stoss ({stelle}), und wie der untere Beton den Zug der Stäbe "
        "weiterträgt."):
        (
            "[Bewehrung:Il] trasversale alla sovrapposizione ({stelle}), e come il [Beton:sg] "
            "inferiore trasmette la trazione delle barre."),
    "Die Stäbe gehen durch den ganzen unteren Beton: l_u muss weniger als {bis:.0f} mm sein.":
        (
            "Le barre attraversano tutto il [Beton:sg] inferiore: l_u deve essere inferiore a "
            "{bis:.0f} mm."),
    "Die Stäbe haben in der Dicke keinen Platz: d muss mehr als {ab:.0f} mm sein.":
        "Le barre non trovano posto nello spessore: d deve superare {ab:.0f} mm.",
    (
        "Die Stäbe stehen quer zur Fuge und haben guten Verbund. Verankert wird ihre Fliessgrenze,"
        " nicht nur die Kraft, die wirkt."):
        (
            "Le barre sono perpendicolari al giunto e hanno una buona [Verbund:sg]. Si ancora il "
            "loro [Fliessgrenze:sg], non solo la forza che agisce."),
    "Die Stäbe stehen zu dicht: s muss mehr als {ab:.0f} mm sein.":
        "Le barre sono troppo fitte: s deve superare {ab:.0f} mm.",
    "Die ganze Fuge drückt.": "Tutto il giunto è compresso.",
    "Druck gegen Widerstand der Fuge": "Compressione contro [Widerstand:sg] del giunto",
    "Druckfestigkeit in der Fuge, mit dem schwächeren Beton":
        "[Druckfestigkeit:Sg] nel giunto, con il [Beton:sg] più debole",
    "Durch die Fuge gehen keine Stäbe.": "Nessuna barra attraversa il giunto.",
    "Durchmesser der Stäbe durch die Fuge": "Diametro delle barre attraverso il giunto",
    "Ein Moment in der Fuge: dafür gibt es den Bewehrungsanschluss.":
        "Un [Moment:sg] nel giunto: per questo c’è il collegamento con [Anschlussbewehrung:sg].",
    (
        "Eine Fuge unter Schub, durch Haftung und Reibung, mit Stäben quer durch sie oder ohne: "
        "für Querkraft, Druck und Zug"):
        (
            "Un giunto soggetto a [Schub:sg], per adesione e attrito, con o senza barre "
            "trasversali: per [Querkraft:sg], compressione e trazione"),
    "Eine Lage in der Mitte der Dicke": "Uno strato a metà dello spessore",
    (
        "Eine Wand auf ihrem Fundament: Stäbe, die unten verankert sind und oben mit der Bewehrung"
        " übergreifen, für Druck, Zug, Querkraft und Moment"):
        (
            "Una [Wand:sg] sulla sua [Fundament:sg]: barre ancorate in basso e sovrapposte in alto"
            " [Bewehrung:al], per compressione, trazione, [Querkraft:sg] e [Moment:sg]"),
    "Ende unten": "Estremità inferiore",
    "Etwa die Dicke des Fundaments": "Per esempio lo spessore [Fundament:del]",
    "Fuge": "Giunto",
    "Gedrückte Breite: nur dort haftet die Fuge": "Larghezza compressa: il giunto aderisce solo lì",
    "Gerade": "Diritta",
    "Haftung und Reibung zusammen, höchstens was der Beton neben der Fuge trägt":
        "Adesione e attrito insieme, al massimo quanto porta [Beton:il] accanto al giunto",
    "Höhe des Betons unter der Fuge": "Altezza [Beton:del] sotto il giunto",
    "Höhe des unteren Betons": "Altezza del [Beton:sg] inferiore",
    "Lichter Abstand der Stösse, beide Stäbe gleich dick":
        "Distanza libera tra le sovrapposizioni, le due barre dello stesso diametro",
    "Länge der Stäbe": "Lunghezza delle barre",
    "Länge der Stäbe unter der Fuge": "Lunghezza delle barre sotto il giunto",
    "Länge der Stäbe über der Fuge": "Lunghezza delle barre sopra il giunto",
    "Länge oben": "Lunghezza in alto",
    "Länge unten": "Lunghezza in basso",
    "Mit Haken": "Con uncino",
    "Mit Haken am Ende: 15 Durchmesser kürzer": "Con un uncino all’estremità: 15 diametri in meno",
    "Moment gegen Widerstand der Fuge": "[Moment:Sg] contro [Widerstand:sg] del giunto",
    "Moment, das die Fuge mit dieser Normalkraft trägt, um ihre Mitte":
        "[Moment:Sg] che il giunto porta con questo [Normalkraft:sg], attorno al suo centro",
    "Nichts drückt die Fuge zusammen: weder Haftung noch Reibung.":
        "Nulla comprime il giunto: né adesione né attrito.",
    "Normalkraft und Moment in der Fuge": "[Normalkraft:Sg] e [Moment:sg] nel giunto",
    "Nötige Länge gegen Länge der Stäbe": "Lunghezza necessaria contro lunghezza delle barre",
    "Oberfläche": "Superficie",
    "Ohne": "Senza",
    "Ohne Haken: die ganze Länge muss gerade Platz haben":
        "Senza uncino: tutta la lunghezza deve starci diritta",
    "Sauber und feucht": "Pulita e umida",
    "Schnitt durch die Fuge": "[Schnitt:Sg] attraverso il giunto",
    "Schon der Druck allein ist zu gross für die Fuge.":
        "Già la sola compressione è troppo grande per il giunto.",
    "Schwinden und Temperatur, die Rissbreite und ob die Fuge dicht ist.":
        "[Schwinden:Sg] e temperatura, [Rissbreite:il] e la tenuta stagna del giunto.",
    "Senkrecht ab der Fuge, ohne das abgebogene Stück":
        "Perpendicolarmente dal giunto, senza la parte piegata",
    "Stahl könnte fliessen": "L’acciaio potrebbe snervarsi",
    "Stosslänge mit der Bewehrung über der Fuge":
        "Lunghezza di sovrapposizione con [Bewehrung:il] sopra il giunto",
    "Stäbe beider Lagen": "Barre dei due strati",
    "Stäbe durch die Fuge": "Barre attraverso il giunto",
    "Stäbe einer Lage im Streifen": "Barre di uno strato nella striscia",
    "Unfallgefahr": "Pericolo di infortunio",
    "Was die Fuge auf Druck trägt": "Quanto porta il giunto a compressione",
    "Was die Fuge zusammendrückt: der Druck, und was die Stäbe noch übrig haben":
        "Ciò che comprime il giunto: la compressione, e quanto resta alle barre",
    "Was die Stäbe für Moment und Normalkraft schon brauchen":
        "Quanto serve già alle barre per [Moment:sg] e [Normalkraft:sg]",
    "Was die Stäbe für den Zug schon brauchen": "Quanto serve già alle barre per la trazione",
    "Was eine Lage zieht": "Quanto può tirare uno strato",
    "Zug der stärker belasteten Lage: in der Fuge drückt nichts mehr":
        "Trazione dello strato più sollecitato: nel giunto non c’è più nulla di compresso",
    "Zug gegen Widerstand der Stäbe": "Trazione contro [Widerstand:sg] delle barre",
    "Zug öffnet die Fuge: ohne Stäbe hält ihn nichts.":
        "La trazione apre il giunto: senza barre nulla la regge.",
    "Zugfestigkeit der Stäbe in der Fuge": "[Zugfestigkeit:Sg] delle barre nel giunto",
    "Zwei Lagen, je eine an jeder Seite, beide gleich": "Due strati, uno per lato, uguali",
    (
        "aus dem Fundament ragende Stäbe brauchen auf der Baustelle einen Schutz, etwa Haken oder "
        "Kappen"):
        (
            "le barre che sporgono [Fundament:dal] vanno protette in cantiere, per esempio con "
            "uncini o cappucci"),
    "dann halten nur Haftung und Druck. Das bricht ohne Vorwarnung: nur für kleine Kräfte":
        (
            "allora reggono solo l’adesione e la compressione. Cede senza preavviso: solo per "
            "forze piccole"),
    (
        "das Moment um die Mitte der Dicke; sein Vorzeichen spielt keine Rolle, weil beide Lagen "
        "gleich sind"):
        (
            "[Moment:il] attorno a metà dello spessore; il suo segno non conta, perché i due "
            "strati sono uguali"),
    "davon geht jede Stufe aus. Schlämme oder Staub in der Fuge, und sie hält weniger":
        "ogni livello lo presuppone. Con lattime o polvere nel giunto, regge meno",
    (
        "die Kraft quer zur Fuge, Druck ist negativ. Druck hilft der Reibung: es braucht auch die "
        "Kombination mit dem kleinsten"):
        (
            "la forza perpendicolare al giunto, la compressione è negativa. La compressione aiuta "
            "l’attrito: serve anche la combinazione con la più piccola"),
    "die Kräfte gelten für diese Breite. Mit 1000 mm sind es Kräfte je Meter":
        "le forze valgono per questa larghezza. Con 1000 mm sono forze al metro",
    "dort übergreifen sie mit der Bewehrung der Wand: gerade, gleich dick und gleich verteilt":
        (
            "lì si sovrappongono [Bewehrung:al] [Wand:del]: diritte, con lo stesso diametro e la "
            "stessa distribuzione"),
    "ein Haken spart 15 Durchmesser Länge, kürzer als 10 wird es nie":
        "un uncino fa risparmiare una lunghezza di 15 diametri, ma non si scende mai sotto 10",
    (
        "glatt heisst: abgezogen und nicht weiter behandelt. Als rau zählt sie erst mit Erhebungen"
        " von mindestens 6 mm auf höchstens 40 mm Länge"):
        (
            "liscia significa: staggiata e non trattata. Conta come ruvida solo con asperità di "
            "almeno 6 mm su una lunghezza di al massimo 40 mm"),
    "in der Fuge zählt der schwächere, und nur mit der Hälfte seiner Druckfestigkeit":
        "nel giunto conta il più debole, e solo con metà della sua [Druckfestigkeit:sg]",
    "je Kombination die Bemessungswerte für einen Streifen":
        "per ogni combinazione [Bemessungswert:i] per una striscia",
    "unter der Fuge": "sotto il giunto",
    "über der Fuge": "sopra il giunto",
    (
        "ja, wo sich im Tragwerk ein Fliessgelenk bilden darf oder man es nicht ausschliessen "
        "kann: der Stoss muss dann das 1.2-Fache halten"):
        (
            "sì, dove la [Tragwerk:sg] può deformarsi plasticamente o non lo si può escludere: la "
            "sovrapposizione deve allora reggere il 20 % in più"),
    "Tiefe der gedrückten Zone, wenn alles ausgenützt ist":
        "[Druckzonenhöhe:Sg] quando tutto è sfruttato",
    "Zug einer Lage: die gedrückte Zone reicht höchstens bis d_s/2":
        "Trazione di uno strato: la compressione arriva al massimo a d_s/2",
    "Überdeckung der Stäbe zur Seite": "[Betonüberdeckung:Sg] laterale delle barre",
    "die Kraft in der Fuge; ihr Vorzeichen spielt keine Rolle":
        "la forza lungo il giunto; il suo segno non conta",
    (
        "sie halten die Fuge zusammen: je mehr sie drücken, desto mehr Reibung. Sie zählen mit dem"
        " 0.8-Fachen ihrer Fliessgrenze"):
        (
            "tengono insieme il giunto: più premono, più c’è attrito. Contano con l’80 % del loro "
            "[Fliessgrenze:sg]"),
    "Bemessungswert aus dem Datenblatt, für Holz und Beton":
        "[Bemessungswert:Sg] dalla scheda tecnica, per [Holz:sg] e [Beton:sg]",
    "Bemessungswert aus dem Datenblatt; 0, wenn es keinen nennt":
        "[Bemessungswert:Sg] dalla scheda tecnica; 0 se non ne indica",
    "Breite der Fussplatte, längs b": "Larghezza [Fussplatte:del], lungo b",
    "Breite der Stütze": "Larghezza [Stütze:del]",
    "Breite des Betons unter der Stütze, längs b":
        "Larghezza [Beton:del] sotto [Stütze:il], lungo b",
    "Das Kippen der Schwelle, wenn V quer zu ihr wirkt.":
        "Il ribaltamento [Schwelle:del] quando V agisce di traverso.",
    "Der Rand des Betons neben der Schwelle, und das Fundament selbst.":
        "[Beton:Il] accanto [Schwelle:al], vicino al suo paramento, e [Fundament:il] stessa.",
    "Die Stirn der Stütze ist eben gesägt und liegt ganz auf.":
        "La testa [Stütze:del] è segata piana e appoggia per intero.",
    "Die Stütze steht über die Fussplatte vor: {zeichen} muss mindestens {ab:.0f} mm sein.":
        "[Stütze:Il] sporge oltre [Fussplatte:il]: {zeichen} deve essere almeno {ab:.0f} mm.",
    "Druck auf Mörtel und Beton": "Compressione su [Mörtel:sg] e [Beton:sg]",
    "Druck im Holz": "Compressione nel [Holz:sg]",
    "Ein Holz, das auf Beton steht oder liegt":
        "Un pezzo di [Holz:sg] in piedi o disteso su [Beton:sg]",
    "Fläche, die unter der Platte drückt": "Superficie che preme sotto [Fussplatte:il]",
    "Fläche, die unter der Schwelle drückt": "Superficie che preme sotto [Schwelle:il]",
    (
        "Gelenkig: eine Fussplatte auf Mörtel, gegen Querkraft und Abheben Reibung oder ein "
        "Stützenschuh nach Datenblatt"):
        (
            "Articolato: [Fussplatte:un] su [Mörtel:sg], tenuta contro [Querkraft:il] e il "
            "sollevamento dall’attrito o da un portapilastro secondo scheda tecnica"),
    "Holz–Beton": "[Holz:Sg]–[Beton:sg]",
    "Höchstens 15 % der Breite der Schwelle": "Al massimo il 15 % della larghezza [Schwelle:del]",
    "In der Richtung von b": "Nella direzione di b",
    "In der Richtung von b, die Stütze in der Mitte": "Nella direzione di b, [Stütze:il] al centro",
    "In der Richtung von h": "Nella direzione di h",
    "In der Richtung von h, die Stütze in der Mitte": "Nella direzione di h, [Stütze:il] al centro",
    "Je dicker, desto weiter drückt sie neben der Stütze":
        "Più è spessa, più lontano preme accanto [Stütze:al]",
    "Länge der Fussplatte, längs h": "Lunghezza [Fussplatte:del], lungo h",
    "Länge des Betons unter der Stütze, längs h":
        "Lunghezza [Beton:del] sotto [Stütze:il], lungo h",
    "Länge des Streifens, für den die Kräfte gelten":
        "Lunghezza della striscia per cui valgono le forze",
    "Mit 1000 mm sind es Kräfte je Meter": "Con 1000 mm sono forze al metro",
    "Nach dem Datenblatt des Produkts.": "Secondo la scheda tecnica del prodotto.",
    "Nur der Druck, der gleichzeitig wirkt: für kleine Querkräfte, und nie gegen Abheben":
        (
            "Solo la compressione che agisce allo stesso tempo: per piccole [Querkraft:pl], e mai "
            "contro il sollevamento"),
    "Ohne Druck gibt es keine Reibung: V braucht ein Produkt.":
        "Senza compressione non c’è attrito: V richiede un prodotto.",
    "Querkraft und Abheben": "[Querkraft:Sg] e sollevamento",
    "Querkraft und Abheben am Holz": "[Querkraft:Sg] e sollevamento al [Holz:sg]",
    "Querkraft und Zug zusammen": "[Querkraft:Sg] e trazione insieme",
    "Querkraft und Zug zählen am selben Produkt zusammen. Manches Datenblatt lässt mehr zu":
        (
            "[Querkraft:Sg] e trazione si sommano sullo stesso prodotto. Alcune schede tecniche "
            "permettono di più"),
    "Reibbeiwert zwischen Holz oder Stahl und Mörtel":
        "Coefficiente di attrito tra [Holz:sg] o acciaio e [Mörtel:sg]",
    "Reibung mit dem Druck dieser Kombination":
        "Attrito con la compressione di questa combinazione",
    "einen Wert dafür nennen weder SIA 262 noch SIA 265":
        "SIA 262 e SIA 265 non danno un valore per questo",
    (
        "Schwelle {b:.0f} × {h:.0f} mm aus {holz} auf {t_m:.0f} mm Mörtel. N und V gelten für "
        "einen Streifen von {l:.0f} mm, an der Unterkante der Schwelle, N in ihrer Mitte."):
        (
            "[Schwelle:Sg] {b:.0f} × {h:.0f} mm in {holz} su {t_m:.0f} mm di [Mörtel:sg]. N e V "
            "valgono per una striscia di {l:.0f} mm, alla faccia inferiore [Schwelle:del], N nel "
            "suo centro."),
    "So weit neben der Stütze drückt die Platte, elastisch":
        "Fin dove [Fussplatte:il] preme accanto [Stütze:al], elasticamente",
    "Stirn der Stütze": "Testa [Stütze:del]",
    (
        "Stütze {b:.0f} × {h:.0f} mm aus {holz} auf einer Fussplatte {b_p:.0f} × {h_p:.0f} × "
        "{t:.0f} mm, auf {t_m:.0f} mm Mörtel. N und V gelten an der Unterkante der Platte, N in "
        "der Achse der Stütze."):
        (
            "[Stütze:Sg] {b:.0f} × {h:.0f} mm in {holz} su [Fussplatte:un] {b_p:.0f} × {h_p:.0f} ×"
            " {t:.0f} mm, su {t_m:.0f} mm di [Mörtel:sg]. N e V valgono alla faccia inferiore "
            "[Fussplatte:del], N sull’[Achse:sg] [Stütze:del]."),
    "Tiefe der Stütze": "Profondità [Stütze:del]",
    "Was Mörtel und Beton unter dieser Fläche tragen":
        "Quanto portano [Mörtel:sg] e [Beton:sg] sotto questa superficie",
    "Was die Schwelle trägt, auf ganzer Länge quer zur Faser gedrückt":
        (
            "Quanto porta [Schwelle:il], compresso perpendicolarmente alla fibratura su tutta la "
            "lunghezza"),
    "Was die Stirn auf Stahl trägt, längs der Faser gedrückt":
        "Quanto porta la testa su acciaio, compressa lungo la fibratura",
    "Was unter dem Holz drücken darf: Beton oder Mörtel":
        "Pressione ammessa sotto [Holz:il]: [Beton:sg] o [Mörtel:sg]",
    (
        "Was von oben auf die Schwelle drückt: eine einzelne Stütze braucht dort weniger Fläche. "
        "Das rechnet die Art «Stütze auf Schwelle»."):
        (
            "Ciò che preme dall’alto [Schwelle:sul]: [Stütze:un] singolo vi occupa meno "
            "superficie. Lo calcola il tipo «[Stütze:Sg] su [Schwelle:sg]»."),
    "Widerstand des Stützenschuhs gegen Zug": "[Widerstand:Sg] del portapilastro a trazione",
    "Widerstand des Stützenschuhs gegen die Querkraft":
        "[Widerstand:Sg] del portapilastro contro [Querkraft:il]",
    "Widerstand gegen V": "[Widerstand:Sg] contro V",
    "Widerstand gegen Zug": "[Widerstand:Sg] contro la trazione",
    (
        "Wie die Stütze am Stützenschuh hängt: das steckt im Widerstand aus dem Datenblatt. Ein "
        "Blech im Holz mit Stabdübeln rechnet die Art «Schlitzblech»."):
        (
            "Come [Stütze:il] è fissato al portapilastro: è compreso nella [Widerstand:sg] della "
            "scheda tecnica. Il tipo «[Schlitzblech:Sg]» calcola [Blech:un] nel [Holz:sg] con "
            "[Stabdübel:pl]."),
    "Wie viel vom Widerstand des Produkts Querkraft und Zug zusammen brauchen":
        (
            "Quanta parte della [Widerstand:sg] del prodotto richiedono insieme [Querkraft:il] e "
            "la trazione"),
    (
        "Zug hebt das Holz ab, und Reibung hält ihn nicht: es braucht ein Produkt mit einem "
        "Widerstand aus dem Datenblatt."):
        (
            "La trazione solleva [Holz:il], e l’attrito non la trattiene: serve un prodotto con "
            "[Widerstand:un] dalla scheda tecnica."),
    "Zug hebt das Holz ab, und das Produkt hat keinen Widerstand dagegen.":
        "La trazione solleva [Holz:il], e il prodotto non ha [Widerstand:nessun] contro di essa.",
    "Zum Widerstand des Produkts fehlt noch, woher er kommt.":
        "Manca ancora la fonte della [Widerstand:sg] del prodotto.",
    (
        "am Boden wird Holz leicht nass: feucht trägt es weniger. Eine Lage, die das Wasser vom "
        "Beton abhält, gehört immer dazu"):
        (
            "vicino al suolo [Holz:il] si bagna facilmente: umido porta meno. Uno strato che ferma"
            " l’acqua proveniente dal [Beton:sg] ne fa sempre parte"),
    "die Kräfte gelten für diese Länge. Mit 1000 mm sind es Kräfte je Meter":
        "le forze valgono per questa lunghezza. Con 1000 mm sono forze al metro",
    "die Normalkraft, Druck ist negativ. Zug hebt das Holz ab und braucht ein Produkt":
        (
            "[Normalkraft:il], la compressione è negativa. La trazione solleva [Holz:il] e "
            "richiede un prodotto"),
    "die Stirn des Holzes trägt mehr als der Mörtel: die Platte verteilt den Druck":
        (
            "la testa del [Holz:sg] porta più [Mörtel:del]: [Fussplatte:il] ripartisce la "
            "compressione"),
    "je Kombination die Bemessungswerte in der Fuge über dem Mörtel":
        "per combinazione, [Bemessungswert:i] nel giunto sopra [Mörtel:il]",
    (
        "je dicker, desto weiter drückt sie neben der Stütze. Eine dünne biegt sich, und nur die "
        "Mitte trägt"):
        (
            "più è spessa, più lontano preme accanto [Stütze:al]. Se è sottile si inflette, e "
            "porta solo il centro"),
    "Abstand der Anker längs der Schwelle": "Distanza tra [Verankerung:i] lungo [Schwelle:il]",
    "Ansicht, ein Streifen l": "Prospetto, una striscia l",
    "Die Schwelle zwischen den Ankern und unter ihren Unterlagsscheiben, wenn sie abhebt.":
        "[Schwelle:Il] tra [Verankerung:i] e sotto le loro rondelle quando si solleva.",
    "Ein Stützenschuh, der die Platte vom Beton abhebt: sein Rohr oder Stab unter Druck.":
        (
            "Un portapilastro che solleva [Fussplatte:il] dal [Beton:sg]: la sua barra filettata "
            "in compressione."),
    "Ein Stützenschuh, ein Winkel oder ein Anker, mit seinem Widerstand vom Hersteller":
        (
            "Un portapilastro, una squadretta o [Verankerung:un], con la sua [Widerstand:sg] data "
            "dal produttore"),
    (
        "Ein liegendes Holz auf Mörtel, etwa unter einer Holzwand, gehalten durch Reibung oder "
        "durch Anker nach Datenblatt"):
        (
            "Un pezzo di [Holz:sg] disteso su [Mörtel:sg], per esempio sotto [Wand:un] in "
            "[Holz:sg], tenuto dall’attrito o da [Verankerung:pl] secondo scheda tecnica"),
    "Von Anker zu Anker": "Da [Verankerung:un] all’altro",
    "Widerstand der Anker im Streifen gegen Zug":
        "[Widerstand:Sg] de[Verankerung:i] nella striscia a trazione",
    "Widerstand der Anker im Streifen gegen die Querkraft":
        "[Widerstand:Sg] de[Verankerung:i] nella striscia contro [Querkraft:il]",
    "Widerstand eines Ankers der Schwelle gegen Zug":
        "[Widerstand:Sg] di [Verankerung:un] [Schwelle:del] a trazione",
    "Widerstand eines Ankers der Schwelle gegen die Querkraft":
        "[Widerstand:Sg] di [Verankerung:un] [Schwelle:del] contro [Querkraft:il]",
    (
        "er zählt mit 60 % seiner Festigkeit. Meist ist trotzdem das Holz schwächer: quer zur "
        "Faser trägt es wenig"):
        (
            "conta con il 60 % di quanto porterebbe. Di solito [Holz:il] è comunque più debole: "
            "perpendicolarmente alla fibratura porta poco"),
    (
        "für ein Produkt. Sein Widerstand muss das Holz, den Stahl und den Beton umfassen: was "
        "einen Anker aus dem Beton reisst, rechnet die App nicht"):
        (
            "per un prodotto. La sua [Widerstand:sg] deve comprendere [Holz:il], l’acciaio e "
            "[Beton:il]: l’app non calcola che cosa strappa [Verankerung:un] dal [Beton:sg]"),
    "im Streifen zählen so viele Anker, wie ihr Abstand hineinpasst, auch Bruchteile":
        (
            "nella striscia contano tanti [Verankerung:pl] quanti ne permette la loro distanza, "
            "frazioni comprese"),
    "Bewehrungs­anschluss": "Collegamento con [Anschlussbewehrung:sg]",
    "Abminderung nach der Knickspannungskurve c": "Riduzione secondo la curva di [Knicken:sg] c",
    "Am Flansch": "[Flansch:Al]",
    "Am Flansch der Stütze, je Länge in vier Nähten":
        "[Flansch:Sul] [Stütze:del], per lunghezza in quattro [Naht:pl]",
    (
        "Am Flansch zum Träger hin, aus N und M der Stütze; 1 liegt immer auf der sicheren Seite, "
        "unter 0.5 ändert sich nichts mehr"):
        (
            "[Flansch:Nel] verso [Träger:il], da N e M [Stütze:del]; 1 è sempre dalla parte della "
            "sicurezza, sotto 0.5 non cambia più nulla"),
    "Am Steg": "[Steg:Al]",
    "Am Steg der Stütze, je Länge in vier Nähten":
        "[Steg:Sul] [Stütze:del], per lunghezza in quattro [Naht:pl]",
    "Am oberen Flansch des Trägers": "[Flansch:Al] superiore [Träger:del]",
    "Am unteren Flansch des Trägers": "[Flansch:Al] inferiore [Träger:del]",
    "An jedem Flansch des Trägers": "A ogni [Flansch:sg] [Träger:del]",
    "Auf Druck überträgt der Flansch": "In compressione [Flansch:il] trasmette",
    "Auf Zug überträgt der Flansch": "In trazione [Flansch:il] trasmette",
    "Auf beiden Seiten des Stegs": "Su entrambi i lati [Steg:del]",
    "Auf beiden Seiten jeder Rippe, an den Flanschen und am Steg":
        "Su entrambi i lati di ogni [Steife:sg], [Flansch:sui] e [Steg:sul]",
    "Aussen und innen am Flansch, je eine Kehlnaht":
        "[Kehlnaht:Un] all’esterno e una all’interno [Flansch:del]",
    "Aussen und innen an jedem Flansch": "All’esterno e all’interno di ogni [Flansch:sg]",
    "Beide Flansche tragen gleich viel.": "Le due [Flansch:pl] portano lo stesso.",
    "Beidseits des Stegs, auf der Höhe beider Flansche des Trägers":
        "Su entrambi i lati [Steg:del], all’altezza delle due [Flansch:pl] [Träger:del]",
    "Beiwert für die Druckspannung in der Stütze":
        "Coefficiente per [Spannung:il] di compressione [Stütze:nel]",
    "Beiwert für die Länge, auf der die Kraft angreift":
        "Coefficiente per la lunghezza su cui agisce la forza",
    "Beiwert für die Schlankheit des Flanschs": "Coefficiente per [Schlankheit:il] [Flansch:del]",
    "Beiwert für die Schlankheit des Stegs": "Coefficiente per [Schlankheit:il] [Steg:del]",
    (
        "Biegesteif: Flansche und Steg des Trägers an den Flansch einer Stütze geschweisst, mit "
        "oder ohne Rippen, für Moment, Querkraft und Normalkraft"):
        (
            "Rigido: [Flansch:pl] e [Steg:sg] [Träger:del] saldate [Flansch:al] di [Stütze:un], "
            "con o senza [Steife:pl], per [Moment:sg], [Querkraft:sg] e [Normalkraft:sg]"),
    "Biegewiderstand des Knotens": "[Biegewiderstand:Sg] [Knoten:del]",
    "Breite einer Rippe, ab dem Steg der Stütze":
        "Larghezza di [Steife:un], a partire [Steg:dal] [Stütze:del]",
    "Breite eines Stegblechs, quer zur Stütze":
        "Larghezza di [Stegblech:un], di traverso [Stütze:al]",
    "Breite, auf der der Flansch des Trägers mitträgt":
        "Larghezza su cui collabora [Flansch:il] [Träger:del]",
    "Breite, auf der der Flansch des Trägers mitträgt, von den Rippen gehalten":
        "Larghezza su cui collabora [Flansch:il] [Träger:del], tenuta [Steife:dai]",
    "Breite, auf der der Steg der Stütze mitträgt":
        "Larghezza su cui collabora [Steg:il] [Stütze:del]",
    "Breite, auf der der Steg der Stütze mitträgt, bis zu ihrem Ende":
        "Larghezza su cui collabora [Steg:il] [Stütze:del], fino alla sua estremità",
    (
        "Das Moment geht als Kräftepaar durch die Flansche, dazu trägt der Steg elastisch mit. "
        "Eine Normalkraft geht je zur Hälfte durch die Flansche, die Querkraft durch den Steg."):
        (
            "[Moment:Il] passa per [Flansch:i] come coppia di forze, e [Steg:il] vi contribuisce "
            "elasticamente. Metà di [Normalkraft:un] passa per ogni [Flansch:sg], [Querkraft:il] "
            "per [Steg:il]."),
    (
        "Das Stegblech ist so dünn, dass es unter Schub beulen kann: t_S muss mindestens {ab:.1f} "
        "mm sein."):
        (
            "[Stegblech:Il] è così sottile che può imbozzarsi sotto [Schub:sg]: t_S deve essere "
            "almeno {ab:.1f} mm."),
    (
        "Das Stegblech passt nicht zwischen die Ausrundungen der {profil}: b_S darf höchstens "
        "{bis:.0f} mm sein."):
        (
            "[Stegblech:Il] non sta tra i raccordi del {profil}: b_S può essere al massimo "
            "{bis:.0f} mm."),
    "Der Flansch des Trägers, bis er fliesst": "[Flansch:Il] [Träger:del], fino allo snervamento",
    "Der Steg der Stütze nimmt die Kräfte der Flansche allein":
        "[Steg:Il] [Stütze:del] riprende da sola le forze [Flansch:dei]",
    "Der Steg der Stütze trägt den Schub allein": "[Steg:Il] [Stütze:del] porta da sola [Schub:il]",
    "Der Steg der Stütze und die beiden Rippen, bis sie fliessen":
        "[Steg:Il] [Stütze:del] e i due [Steife:pl], fino allo snervamento",
    "Der Steg der Stütze, bis er ausweicht": "[Steg:Il] [Stütze:del], finché non sbanda",
    "Der Steg der Stütze, bis er fliesst": "[Steg:Il] [Stütze:del], fino allo snervamento",
    "Der schwächere der beiden Flansche": "La più debole delle due [Flansch:pl]",
    "Dicke der Kehlnaht um ein Stegblech": "Spessore [Kehlnaht:del] attorno a [Stegblech:un]",
    "Dicke der Kehlnähte am Steg des Trägers": "Spessore [Kehlnaht:dei] [Steg:sul] [Träger:del]",
    "Dicke der Kehlnähte an den Flanschen des Trägers":
        "Spessore [Kehlnaht:dei] [Flansch:sui] [Träger:del]",
    "Dicke der Kehlnähte an den Rippen": "Spessore [Kehlnaht:dei] [Steife:sui]",
    "Dicke der Rippen": "Spessore [Steife:dei]",
    "Dicke eines Stegblechs": "Spessore di [Stegblech:un]",
    (
        "Die Flansche sind durchgeschweisst: die Naht trägt so viel wie der schwächere Teil und "
        "braucht keinen eigenen Nachweis."):
        (
            "[Flansch:I] sono saldate a piena penetrazione: [Naht:il] porta quanto la parte più "
            "debole e non richiede [Nachweis:nessun] propria."),
    "Die Hälfte der Normalkraft in jedem Flansch": "Metà [Normalkraft:del] in ogni [Flansch:sg]",
    (
        "Die Naht trägt V und den Teil des Moments, der durch den Steg geht: {M_w:.1f} kNm von "
        "{M:.1f} kNm."):
        (
            "[Naht:Il] porta V e la parte [Moment:del] che passa per [Steg:il]: {M_w:.1f} kNm su "
            "{M:.1f} kNm."),
    (
        "Die Querkraft der Stütze entlastet das Schubfeld in der Regel. Sie ist hier nicht "
        "abgezogen."):
        "[Querkraft:Il] [Stütze:del] di regola alleggerisce [Schubfeld:il]. Qui non è dedotta.",
    "Die Rippen mit dem Streifen, bis sie knicken":
        "[Steife:I] con la striscia, finché non sbandano",
    (
        "Die Rippen sind schmaler als die Ausrundung der {profil}: b_R muss mehr als {ab:.0f} mm "
        "sein."):
        (
            "[Steife:I] sono più stretti del raccordo del {profil}: b_R deve essere più di "
            "{ab:.0f} mm."),
    "Die Rippen sind so schlank, dass sie örtlich beulen: t_R muss mindestens {ab:.1f} mm sein.":
        (
            "[Steife:I] sono così snelli che si imbozzano localmente: t_R deve essere almeno "
            "{ab:.1f} mm."),
    (
        "Die Rippen stehen über den Flansch der {profil} hinaus: b_R darf höchstens {bis:.0f} mm "
        "sein."):
        "[Steife:I] sporgono [Flansch:dal] del {profil}: b_R può essere al massimo {bis:.0f} mm.",
    "Die Stütze geht über und unter dem Träger weiter":
        "[Stütze:Il] continua sopra e sotto [Träger:il]",
    "Druckspannung in der Stütze": "[Spannung:Sg] di compressione [Stütze:nel]",
    "Durchgeschweisst": "Piena penetrazione",
    "Ein Blech auf einer Seite des Stegs": "Una [Blech:sg] su un lato [Steg:del]",
    "Ein Stegblech": "Un [Stegblech:sg]",
    (
        "Ein zweiter Träger auf der anderen Seite der Stütze: das Schubfeld bekommt dann beide "
        "Momente, je nach ihrer Richtung zusammen oder gegeneinander."):
        (
            "Una seconda [Träger:sg] sull’altro lato [Stütze:del]: [Schubfeld:il] riceve allora i "
            "due [Moment:pl], che si sommano o si compensano secondo il loro verso."),
    "Fläche der Rippen mit diesem Streifen": "Area [Steife:dei] con questa striscia",
    "Je ein Blech auf beiden Seiten des Stegs": "Una [Blech:sg] su ogni lato [Steg:del]",
    "Kehlnaht am Flansch": "[Kehlnaht:Sg] [Flansch:sul]",
    "Kehlnaht am Steg": "[Kehlnaht:Sg] [Steg:sul]",
    "Kehlnähte": "[Kehlnaht:Pl]",
    "Knicklänge der Rippen": "[Knicklänge:Sg] [Steife:dei]",
    "Kraft im Flansch [kN]": "Forza [Flansch:nel] [kN]",
    "Kraft im Flansch gegen Widerstand": "Forza [Flansch:nel] contro [Widerstand:sg]",
    "Kraft im stärker belasteten Flansch": "Forza [Flansch:nel] più sollecitata",
    "Kraft je Länge in den Nähten": "Forza per lunghezza [Naht:nei]",
    "Länge der beiden Nähte, aussen und innen am Flansch":
        "Lunghezza delle due [Naht:pl], all’esterno e all’interno [Flansch:del]",
    "Längsdruckspannung in der Stütze am Knoten, bezogen auf f_y/γ_M1":
        (
            "[Spannung:Sg] longitudinale di compressione [Stütze:nel] [Knoten:al], riferita a "
            "f_y/γ_M1"),
    "Massgebend ist der gedrückte Flansch.": "È determinante [Flansch:il] compressa.",
    "Massgebend ist der gezogene Flansch.": "È determinante [Flansch:il] tesa.",
    "Mit Rippen": "Con [Steife:pl]",
    "Naht der Stegbleche": "[Naht:Sg] [Stegblech:dei]",
    "Nähte am Träger": "[Naht:Pl] [Träger:sul]",
    "Nähte der Rippen": "[Naht:Pl] [Steife:dei]",
    "Ob die Flansche von Träger und Stütze seitlich gehalten sind.":
        "Se [Flansch:i] [Träger:del] e [Stütze:del] sono trattenute lateralmente.",
    "Ohne Rippen": "Senza [Steife:pl]",
    "Ohne Stegblech": "Senza [Stegblech:sg]",
    "Rings um das Blech": "Tutt’attorno [Blech:al]",
    "Rippen|knoten": "[Steife:Pl]",
    "Schon die Normalkraft allein ist zu viel.": "Già [Normalkraft:il] da solo è troppo grande.",
    "Schub gegen Schubwiderstand": "[Schub:Sg] contro [Widerstand:sg]",
    "Schub im Schubfeld [kN]": "[Schub:Sg] [Schubfeld:nel] [kN]",
    "Schub im Schubfeld, ohne die Querkraft der Stütze":
        "[Schub:Sg] [Schubfeld:nel], senza [Querkraft:il] [Stütze:del]",
    "Schub in einem Stegblech": "[Schub:Sg] in [Stegblech:un]",
    "Schubfeld in der Stütze": "[Schubfeld:Sg] [Stütze:del]",
    "Schubfeld mit Verstärkung": "[Schubfeld:Sg] con rinforzo",
    (
        "Schubfeld und Steg der Stütze sind zugleich über die Hälfte ausgenützt. Wie sich beides "
        "am selben Ort beeinflusst, ist nicht gerechnet: Rippen oder ein Stegblech schaffen "
        "Abstand."):
        (
            "[Schubfeld:Il] e [Steg:il] [Stütze:del] sono entrambi sfruttati per più della metà. "
            "La loro influenza reciproca nello stesso punto non è calcolata: [Steife:pl] o "
            "[Stegblech:un] danno margine."),
    "Schubfläche der Stütze": "Area di [Schub:sg] [Stütze:del]",
    "So stark wie der Flansch selbst: die Naht braucht keinen eigenen Nachweis":
        "Forte quanto [Flansch:il] stessa: [Naht:il] non richiede [Nachweis:nessun] propria",
    "Stegblech": "[Stegblech:Sg]",
    "Stegbleche": "[Stegblech:Pl]",
    "Streifen des Stegs, der mit den Rippen knickt":
        "Striscia [Steg:del] che sbanda con [Steife:i]",
    "Stütze am Knoten": "[Stütze:Sg] [Knoten:al]",
    "Stütze endet": "[Stütze:Sg] interrotto",
    "Stütze läuft durch": "[Stütze:Sg] continuo",
    "Träger und Stütze selbst, auch das Moment, das die Stütze aus dem Träger bekommt.":
        (
            "[Träger:Il] e [Stütze:il] stessi, compreso [Moment:il] che [Stütze:il] riceve "
            "[Träger:dal]."),
    "Trägheitsradius quer zum Steg": "Raggio d’inerzia perpendicolarmente [Steg:al]",
    "Unter der Normalkraft allein.": "Sotto [Normalkraft:il] da solo.",
    "Was der Steg der Stütze im Schubfeld trägt":
        "Quanto porta [Steg:il] [Stütze:del] [Schubfeld:nel]",
    "Was der Steg des Trägers vom Moment trägt": "Quanto porta [Steg:il] [Träger:del] [Moment:del]",
    "Was der gedrückte Flansch für das Moment behält":
        "Quanto resta [Flansch:al] compressa per [Moment:il]",
    "Was der gezogene Flansch für das Moment behält":
        "Quanto resta [Flansch:al] tesa per [Moment:il]",
    "Was die Stegbleche dazu tragen": "Quanto aggiungono [Stegblech:i]",
    "Was die beiden Rippen davon nehmen": "Quanto ne riprendono i due [Steife:pl]",
    "Was sie nicht tun": "Che cosa non fanno",
    "Wie weit sich der Knoten verdreht: ganz starr ist er nur mit Rippen und starkem Schubfeld.":
        (
            "Di quanto ruota [Knoten:il]: è del tutto rigido solo con [Steife:pl] e un "
            "[Schubfeld:sg] robusto."),
    "Zwischen den Achsen der Flansche des Trägers": "Tra [Achse:i] [Flansch:dei] [Träger:del]",
    "Zwischen den Ausrundungen der Stütze; hoch geht es bis über beide Flansche des Trägers":
        "Tra i raccordi [Stütze:del]; in altezza supera entrambe le [Flansch:pl] [Träger:del]",
    "am Flansch der Stütze": "[Flansch:sul] [Stütze:del]",
    "am Steg der Stütze": "[Steg:sul] [Stütze:del]",
    (
        "auf den Steg geschweisst, etwas höher als der Träger. Es macht das Schubfeld stärker; "
        "gegen das Ausweichen des Stegs zählt es hier nicht"):
        (
            "saldato [Steg:sul], un po’ più alto [Träger:del]. Rinforza [Schubfeld:il]; contro lo "
            "sbandamento [Steg:del] qui non conta"),
    "das Moment, positiv mit Zug unten. In einem Rahmen ist es unter Eigengewicht meist negativ":
        (
            "[Moment:il], positivo con trazione in basso. In [Rahmen:un] sotto [Eigengewicht:sg] è"
            " per lo più negativo"),
    "das Schubfeld verstärken sie nicht": "non rinforzano [Schubfeld:il]",
    (
        "der Steg der Stütze zwischen den Flanschen des Trägers. Das ganze Moment geht dort als "
        "Schub durch, auf nur einer Trägerhöhe"):
        (
            "[Steg:il] [Stütze:del] tra [Flansch:i] [Träger:del]. Tutto [Moment:il] vi passa come "
            "[Schub:sg], sulla sola altezza [Träger:del]"),
    (
        "die Kraft geht nur auf der Breite durch, auf der die Stütze gegenhält: vor ihrem Steg und"
        " vor den Rippen"):
        (
            "la forza passa solo sulla larghezza in cui [Stütze:il] fa contrasto: davanti alla sua"
            " [Steg:sg] e davanti [Steife:ai]"),
    "die Normalkraft im Träger, Zug ist positiv":
        "[Normalkraft:il] [Träger:nel], la trazione è positiva",
    "diese Naht trägt die Querkraft und den Teil des Moments, der durch den Steg geht":
        "questa [Naht:sg] porta [Querkraft:il] e la parte [Moment:del] che passa per [Steg:il]",
    "dort trägt ihr Steg am oberen Flansch weniger: ein Überstand hilft":
        "lì la sua [Steg:sg] porta meno [Flansch:al] superiore: una sporgenza aiuta",
    (
        "ein I-Profil mit eigenem Stahl. Der Träger ist an ihren Flansch geschweisst, nicht an "
        "ihren Steg"):
        (
            "un [Profil:sg] a I con il proprio acciaio. [Träger:Il] è saldata alla sua "
            "[Flansch:sg], non alla sua [Steg:sg]"),
    "je Kombination die Bemessungswerte an der Fläche der Stütze, nicht in ihrer Achse":
        (
            "per ogni combinazione, [Bemessungswert:i] alla faccia [Stütze:del], non nel suo "
            "[Achse:sg]"),
    (
        "sie bringen die Kraft der Flansche in den Steg der Stütze. Ohne sie ist oft er die "
        "Schwachstelle, vor allem bei einer HEA"):
        (
            "portano la forza [Flansch:dei] [Steg:nel] [Stütze:del]. Senza di essi è spesso lei il"
            " punto debole, soprattutto in un HEA"),
    (
        "so stark wie der Flansch selbst, aber teurer. In S235 sind es auch zwei Kehlnähte ab etwa"
        " der halben Dicke des Flanschs, in festerem Stahl müssen sie dicker sein"):
        (
            "forte quanto [Flansch:il] stessa, ma più cara. In S235 bastano anche due "
            "[Kehlnaht:pl] di circa metà dello spessore [Flansch:del]; in un acciaio più "
            "resistente devono essere più spesse"),
    (
        "wie stark der Flansch der Stütze am Knoten gedrückt ist, von 0 bis 1. Viel Druck lässt "
        "ihren Steg früher ausweichen. Mit Rippen spielt die Zahl keine Rolle"):
        (
            "quanto [Flansch:il] [Stütze:del] è compressa [Knoten:al], da 0 a 1. Molta "
            "compressione fa sbandare prima la sua [Steg:sg]. Con [Steife:pl] il numero non conta"),
    (
        "{traeger}, biegesteif an den Flansch einer Stütze {stuetze} geschweisst. N, V und M "
        "gelten an der Fläche der Stütze."):
        (
            "{traeger}, saldata rigidamente [Flansch:al] di [Stütze:un] {stuetze}. N, V e M "
            "valgono alla faccia [Stütze:del]."),
    "Überstand oben": "Sporgenza in alto",
    "Üblich etwa so dick wie der Flansch des Trägers":
        "Di solito spessi all’incirca quanto [Flansch:il] [Träger:del]",
    "üblich etwa so breit wie der Träger und so dick wie sein Flansch":
        "di solito larghi all’incirca quanto [Träger:il] e spessi quanto la sua [Flansch:sg]",
    "Am Ende der Stütze gilt ein Teil: halb am Rand, ganz ab ihrer halben Höhe":
        (
            "All’estremità [Stütze:del] ne conta solo una parte: metà in punta, tutto a partire da"
            " metà della sua altezza"),
    "Biegung im Knoten": "[Biegung:Sg] [Knoten:nel]",
    (
        "Die Rippen gehen von Flansch zu Flansch, und ihre Ecken sind bei der Ausrundung der "
        "Stütze ausgespart."):
        (
            "[Steife:I] vanno da un’[Flansch:sg] all’altra, e sono smussati al raccordo "
            "[Stütze:del]."),
    "Eine Rahmenecke: die Stütze hört über dem Träger auf":
        "[Ecke:Un] [Rahmen:del]: [Stütze:il] finisce sopra [Träger:il]",
    "Eine auf jeder Seite des Stegs; ihre Ecken sind bei der Ausrundung ausgespart":
        "Uno su ogni lato [Steg:del]; sono smussati al raccordo",
    "Kraft je Länge auf jedem Rand des Blechs": "Forza per lunghezza su ogni lato [Blech:del]",
    "Schnitt über dem Träger": "[Schnitt:Sg] sopra [Träger:il]",
    "Von der Oberkante des Trägers zum Ende der Stütze":
        "Dalla sommità [Träger:del] all’estremità [Stütze:del]",
    (
        "Über dem Träger hat die äussere Naht keinen Platz: c_o muss mindestens {ab:.0f} mm sein, "
        "oder die Flansche sind durchgeschweisst."):
        (
            "Sopra [Träger:il] non c’è posto per [Naht:il] esterna: c_o deve essere almeno "
            "{ab:.0f} mm, oppure [Flansch:i] vanno saldate a piena penetrazione."),
    "5 bis 10 mm sind üblich, damit sich die Stücke einpassen lassen":
        "5–10 mm sono usuali, per poter inserire i pezzi",
    "Abstand der Schrauben am Steg übereinander": "Distanza verticale [Schraube:dei] [Steg:sul]",
    "Am Flansch hintereinander": "[Flansch:Sul], in fila",
    "Am Steg hintereinander": "[Steg:Sul], in fila",
    "Am Steg übereinander": "[Steg:Sul], sovrapposti",
    (
        "Aussen liegen {aussen:.0f} mm² Blech, innen {innen:.0f} mm²: bei so verschiedenen Flächen"
        " teilt sich die Kraft nicht mehr hälftig, wie hier gerechnet."):
        (
            "All’esterno ci sono {aussen:.0f} mm² di [Blech:sg], all’interno {innen:.0f} mm²: con "
            "aree così diverse la forza non si divide più a metà, come calcolato qui."),
    "Aussen und innen": "Esterno e interno",
    "Beide Flansche sind gedrückt.": "Entrambe [Flansch:i] sono compresse.",
    (
        "Biegesteif: zwei Stücke desselben Trägers, mit Laschen an Flanschen und Steg "
        "zusammengeschraubt, für Moment, Querkraft und Normalkraft"):
        (
            "Rigido: due pezzi della stessa [Träger:sg], bullonati con [Lasche:pl] [Flansch:sui] e"
            " [Steg:sul], per [Moment:sg], [Querkraft:sg] e [Normalkraft:sg]"),
    "Biegung quer zum Steg und Torsion.": "La [Biegung:sg] ortogonale [Steg:al] e la [Torsion:sg].",
    "Blick auf den oberen Flansch": "Veduta [Flansch:del] superiore",
    "Breite aussen": "Larghezza esterna",
    "Breite der Laschen aussen am Flansch": "Larghezza [Lasche:dei] esterni [Flansch:sul]",
    "Breite einer Lasche innen am Flansch, ab seinem Rand":
        "Larghezza di un [Lasche:sg] interno [Flansch:sul], dal suo [Rand:sg]",
    "Breite innen": "Larghezza interna",
    "Dazu innen zwei schmale, beidseits des Stegs: die Schrauben scheren in zwei Fugen ab":
        (
            "In più due stretti all’interno, ai due lati [Steg:del]: [Schraube:i] lavorano su due "
            "superfici di [Schub:sg]"),
    (
        "Der Träger selbst, auch sein Kippen: der Stoss gehört dorthin, wo er seitlich gehalten "
        "oder wenig beansprucht ist."):
        (
            "[Träger:Il] stessa, anche il suo [Kippen:sg]: il giunto va dove è trattenuta "
            "lateralmente o poco sollecitata."),
    "Der volle Flansch fliesst": "[Flansch:Il] intera si plasticizza",
    "der volle Flansch fliesst": "[Flansch:il] intera si plasticizza",
    "Dicke aussen": "Spessore esterno",
    "Dicke der Laschen aussen am Flansch": "Spessore [Lasche:dei] esterni [Flansch:sul]",
    "Dicke der Laschen innen am Flansch": "Spessore [Lasche:dei] interni [Flansch:sul]",
    "Dicke einer Lasche am Steg": "Spessore di un [Lasche:sg] [Steg:sul]",
    "Dicke innen": "Spessore interno",
    "Die Flansche tragen das ganze Moment als Kräftepaar, der Steg die Querkraft.":
        "[Flansch:I] portano tutto [Moment:il] come coppia di forze, [Steg:il] [Querkraft:il].",
    "Die Lasche ist breiter als der Flansch: b_L darf höchstens {bis:.0f} mm sein.":
        "[Lasche:Il] è più largo [Flansch:del]: b_L può essere al massimo {bis:.0f} mm.",
    (
        "Die Laschen am Steg passen nicht zwischen die Ausrundungen: sie sind {h:.0f} mm hoch, "
        "Platz ist für {platz:.0f} mm."):
        (
            "[Lasche:I] [Steg:sul] non stanno tra i raccordi: sono alti {h:.0f} mm, c’è spazio per"
            " {platz:.0f} mm."),
    "Die Laschen an den Flanschen tragen das ganze Moment, die am Steg nur die Querkraft":
        (
            "[Lasche:I] [Flansch:sui] portano tutto [Moment:il], quelli [Steg:sul] solo "
            "[Querkraft:il]"),
    (
        "Die Laschen an einem Flansch sind schwächer als er selbst: sie fliessen bei {laschen:.0f}"
        " kN, er bei {flansch:.0f} kN."):
        (
            "[Lasche:I] su [Flansch:un] sono più deboli di essa: si plasticizzano a {laschen:.0f} "
            "kN, essa a {flansch:.0f} kN."),
    "Die Laschen aussen und die beiden innen bekommen je die halbe Kraft eines Flanschs.":
        "[Lasche:I] esterni e i due interni ricevono ciascuno metà della forza di [Flansch:un].",
    "Die Laschen innen stossen an die Ausrundung: b_I darf höchstens {bis:.0f} mm sein.":
        "[Lasche:I] interni urtano contro il raccordo: b_I può essere al massimo {bis:.0f} mm.",
    (
        "Die Schrauben am Steg sitzen neben der Mitte des Stosses: die Querkraft bringt ihnen dazu"
        " das Moment V · e_S."):
        (
            "[Schraube:I] [Steg:sul] stanno accanto al centro del giunto: [Querkraft:il] aggiunge "
            "loro [Moment:il] V · e_S."),
    (
        "Die obersten und untersten Schrauben am Steg sind den Schrauben am Flansch im Weg: es "
        "braucht am Steg weniger übereinander oder ein grösseres w."):
        (
            "[Schraube:I] più in alto e più in basso [Steg:sul] intralciano [Schraube:i] "
            "[Flansch:sul]: [Steg:sul] ne servono meno sovrapposti, oppure un w maggiore."),
    "Druck im Flansch [kN]": "Compressione [Flansch:nel] [kN]",
    "Druck in den Laschen": "Compressione [Lasche:nei]",
    "Druckspannung gegen Knickspannung":
        "[Spannung:Sg] di compressione contro [Spannung:sg] di [Knicken:sg]",
    "Druckspannung in der Lasche": "[Spannung:Sg] di compressione [Lasche:nel]",
    "Druckspannung: aussen und innen je die halbe Kraft":
        "[Spannung:Sg] di compressione: metà della forza all’esterno, metà all’interno",
    "Eine auf jeder Seite des Stegs, bis vor die Ausrundung":
        "Uno per ogni lato [Steg:del], fino al raccordo",
    "Eine auf jeder Seite des Stegs; ihre Höhe folgt aus den Schrauben":
        "Uno per ogni lato [Steg:del]; la loro altezza deriva [Schraube:dai]",
    "Flansch des Trägers": "[Flansch:Sg] [Träger:del]",
    "Flansche und Steg": "[Flansch:Pl] e [Steg:sg]",
    "Fuge zwischen den beiden Trägern": "Spazio tra le due [Träger:pl]",
    "Grösste Druckspannung in den beiden Laschen":
        "Massima [Spannung:sg] di compressione nei due [Lasche:pl]",
    "Höchstens so breit wie der Flansch": "Al massimo largo quanto [Flansch:il]",
    "Höhe der Laschen am Steg": "Altezza [Lasche:dei] [Steg:sul]",
    "Je Flansch eine Lasche auf seiner Aussenseite: die Schrauben scheren in einer Fuge ab":
        (
            "Un [Lasche:sg] per [Flansch:sg], sul suo lato esterno: [Schraube:i] lavorano su una "
            "superficie di [Schub:sg]"),
    "Jeder Teil nimmt so viel vom Moment, wie seiner Steifigkeit entspricht":
        "Ogni parte prende la quota [Moment:del] che corrisponde alla sua [Steifigkeit:sg]",
    "Keine Lasche ist gedrückt.": "[Lasche:Nessun] è compresso.",
    "Kraft im gedrückten Flansch": "Forza [Flansch:nel] compressa",
    "Kraft im gezogenen Flansch": "Forza [Flansch:nel] tesa",
    "Lasche am Steg": "[Lasche:Sg] [Steg:sul]",
    "Lasche aussen": "[Lasche:Sg] esterno",
    "Lasche aussen: die halbe Kraft": "[Lasche:Sg] esterno: metà della forza",
    "Laschen am Flansch": "[Lasche:Pl] [Flansch:sul]",
    "Laschen am Steg": "[Lasche:Pl] [Steg:sul]",
    "Laschen innen": "[Lasche:Pl] interni",
    "Laschen innen: zusammen die halbe Kraft": "[Lasche:Pl] interni: insieme metà della forza",
    "Länge der Laschen am Flansch": "Lunghezza [Lasche:dei] [Flansch:sul]",
    "Länge der Laschen am Steg": "Lunghezza [Lasche:dei] [Steg:sul]",
    "M in den Schrauben am Steg [kNm]": "M [Schraube:nei] [Steg:sul] [kNm]",
    (
        "Moment und Normalkraft verteilen sich nach der Steifigkeit auf Flansche und Steg, die "
        "Querkraft geht durch den Steg."):
        (
            "[Moment:Il] e [Normalkraft:il] si ripartiscono tra [Flansch:i] e [Steg:il] secondo la"
            " [Steifigkeit:sg], [Querkraft:il] passa [Steg:dal]."),
    (
        "Neben den Schrauben ist die Lasche am Flansch zu schmal: b_L muss mindestens {ab:.0f} mm "
        "sein ({stelle})."):
        (
            "Accanto [Schraube:ai] [Lasche:il] [Flansch:sul] è troppo stretto: b_L deve essere "
            "almeno {ab:.0f} mm ({stelle})."),
    (
        "Neben den Schrauben sind die Laschen innen zu schmal: b_I muss mindestens {ab:.0f} mm "
        "sein ({stelle})."):
        (
            "Accanto [Schraube:ai] [Lasche:i] interni sono troppo stretti: b_I deve essere almeno "
            "{ab:.0f} mm ({stelle})."),
    "Nur aussen": "Solo esterno",
    "Nur die Flansche": "Solo [Flansch:i]",
    "Riss durch die ersten beiden Schrauben": "Strappo attraverso i primi due [Schraube:pl]",
    "Schrauben hintereinander am Steg, auf einer Seite des Stosses":
        "[Schraube:Pl] in fila [Steg:sul], su un lato del giunto",
    "Schrauben im Stoss": "[Schraube:Pl] del giunto",
    "Schrauben übereinander am Steg": "[Schraube:Pl] sovrapposti [Steg:sul]",
    "Teil der Normalkraft, der durch den Steg geht": "Quota [Normalkraft:del] che passa [Steg:dal]",
    "Teil des Moments, der durch den Steg geht": "Quota [Moment:del] che passa [Steg:dal]",
    "Von der Mitte des Stosses zum Schwerpunkt der Schrauben am Steg":
        "Dal centro del giunto [Schwerpunkt:al] [Schraube:dei] [Steg:sul]",
    "Wo stossen": "Dove porre il giunto",
    "Zug im Flansch [kN]": "Trazione [Flansch:nel] [kN]",
    "Zug im Flansch am Stoss": "Trazione [Flansch:nel] al giunto",
    "Zwischen den Achsen der Flansche": "Tra le linee medie [Flansch:dei]",
    "am Steg": "[Steg:sul]",
    "am Steg übereinander: je weiter auseinander, desto mehr Moment tragen sie":
        "sovrapposti [Steg:sul]: più sono distanti, più [Moment:sg] portano",
    (
        "am besten dort, wo das Moment klein ist: im Durchlaufträger etwa bei einem Fünftel der "
        "Spannweite neben der Stütze"):
        (
            "preferibilmente dove [Moment:il] è piccolo: in una [Durchlaufträger:sg] a circa un "
            "quinto della [Spannweite:sg] accanto [Stütze:al]"),
    "am gedrückten Flansch": "[Flansch:sul] compressa",
    "am gezogenen Flansch": "[Flansch:sul] tesa",
    "das Moment; ob oben oder unten Zug ist, spielt keine Rolle":
        "[Moment:il]; non importa se la trazione è in alto o in basso",
    "das Stück zwischen den Schrauben reisst aus": "il pezzo tra [Schraube:i] si strappa",
    (
        "der Steg trägt je nach Profil 5 bis 20 % davon. Tragen nur die Flansche, werden ihre "
        "Laschen stärker und die Schrauben am Steg weniger"):
        (
            "[Steg:il] ne porta dal 5 al 20 % a seconda [Profil:del]. Se lo portano solo "
            "[Flansch:i], i loro [Lasche:pl] diventano più forti e [Schraube:i] [Steg:sul] meno "
            "numerosi"),
    "die Streifen neben den Schrauben reissen aus": "le strisce accanto [Schraube:ai] si strappano",
    "die schmaleren Streifen neben den Schrauben reissen aus":
        "le strisce più strette accanto [Schraube:ai] si strappano",
    "ein I-Profil, auf beiden Seiten des Stosses dasselbe":
        "un [Profil:sg] a I, lo stesso sui due lati del giunto",
    "in den Laschen am Steg": "[Lasche:nei] [Steg:sul]",
    "in den Laschen innen": "[Lasche:nei] interni",
    "in den beiden Laschen am Steg": "nei due [Lasche:pl] [Steg:sul]",
    "in der Lasche aussen": "[Lasche:nel] esterno",
    (
        "sie scheren immer in zwei Fugen ab. Zwei hintereinander helfen gegen das Moment, das die "
        "Querkraft neben der Mitte des Stosses macht"):
        (
            "lavorano sempre su due superfici di [Schub:sg]. Due in fila aiutano contro "
            "[Moment:il] che [Querkraft:il] produce accanto al centro del giunto"),
    "so gross, dass die Mutter neben der Ausrundung und den Laschen am Steg Platz hat":
        (
            "abbastanza grande perché il dado trovi spazio accanto al raccordo e [Lasche:ai] "
            "[Steg:sul]"),
    (
        "so scheren die Schrauben in zwei Fugen ab, und der Stoss wird kürzer. Aussen und innen "
        "soll etwa gleich viel Blech liegen"):
        (
            "così [Schraube:i] lavorano su due superfici di [Schub:sg] e il giunto diventa più "
            "corto. All’esterno e all’interno serve circa la stessa quantità di [Blech:sg]"),
    (
        "{profil}, gestossen mit Laschen an beiden Flanschen und am Steg. Je Seite des Stosses {n}"
        " Schrauben {schraube} an jedem Flansch und {m} am Steg."):
        (
            "{profil}, giuntato con [Lasche:pl] sulle due [Flansch:pl] e [Steg:sul]. Per lato del "
            "giunto {n} [Schraube:pl] {schraube} su ogni [Flansch:sg] e {m} [Steg:sul]."),
    "üblich ist jede etwas dicker als der halbe Steg, mindestens 6 mm":
        "di solito ognuno è un po’ più spesso di metà [Steg:del], almeno 6 mm",
    "Abstand der beiden Reihen am Flansch, quer zum Steg":
        "Distanza tra le due righe [Flansch:sul], ortogonalmente [Steg:al]",
    "Auch Druck geht ganz durch die Laschen: in der Fuge berühren sich die Stücke nicht.":
        (
            "Anche la compressione passa interamente attraverso [Lasche:i]: nello spazio tra i due"
            " i pezzi non si toccano."),
    "Auf jeder Seite des Stosses zwei Reihen, eine auf jeder Seite des Stegs":
        "Su ogni lato del giunto due righe, una per ogni lato [Steg:del]",
    (
        "Das Rutschen im Spiel der Löcher: der Träger knickt am Stoss etwas ab. Wo das stört, "
        "braucht es vorgespannte Schrauben, die nicht gleiten."):
        (
            "Il gioco dei [Aussparung:pl]: [Träger:il] fa una leggera piega nel giunto. Dove ciò "
            "disturba servono [Schraube:pl] precaricati, che non slittano."),
    "Der Flansch reisst durch die Löcher": "[Flansch:Il] si strappa attraverso i [Aussparung:pl]",
    "der Flansch reisst durch die Löcher": "[Flansch:il] si strappa attraverso i [Aussparung:pl]",
    "Flansch ohne die Löcher": "[Flansch:Sg] senza i [Aussparung:pl]",
    "Moment am äussersten Loch, höchstens": "[Moment:Sg] [Aussparung:al] più esterno, al massimo",
    "Schrauben hintereinander am Flansch, in jeder der zwei Reihen einer Seite":
        "[Schraube:Pl] in fila [Flansch:sul], in ciascuna delle due righe di un lato",
    (
        "die Laschen zusammen etwa so stark wie der Flansch, in gleichem Stahl also etwas mehr "
        "Fläche als er: die Löcher schwächen auch sie"):
        (
            "[Lasche:i] insieme forti circa quanto [Flansch:il], quindi nella stessa qualità un "
            "po’ più di area: i [Aussparung:pl] indeboliscono anche loro"),
    (
        "je Seite des Stosses zwei Reihen, eine auf jeder Seite des Stegs. Sie übertragen die Zug-"
        " und die Druckkraft aus dem Moment"):
        (
            "due righe per lato del giunto, una per ogni lato [Steg:del]. Trasmettono la trazione "
            "e la compressione dovute [Moment:al]"),
    "Abstand der Schrauben hintereinander, am Flansch und am Steg":
        "Distanza [Schraube:dei] in fila, [Flansch:sul] e [Steg:sul]",
    "Randabstand am Ende der Laschen und des Profils, am Steg auch oben und unten":
        (
            "Distanza dall’estremità [Lasche:dei] e [Profil:del], [Steg:sul] anche in alto e in "
            "basso"),
    "hintereinander, am Flansch und am Steg gleich": "in fila, uguale [Flansch:sul] e [Steg:sul]",
    "vom Loch zum Ende der Laschen und des Profils, am Steg auch nach oben und unten":
        (
            "[Aussparung:dal] all’estremità [Lasche:dei] e [Profil:del], [Steg:sul] anche verso "
            "l’alto e il basso"),
    "Blick auf den Flansch": "[Ansicht:Sg] [Flansch:del]",
    (
        "Das Rutschen im Spiel der Löcher: die Stütze knickt am Stoss etwas ab. Wo das stört, "
        "braucht es vorgespannte Schrauben, die nicht gleiten."):
        (
            "Il gioco dei [Aussparung:pl]: [Stütze:il] fa una leggera piega nel giunto. Dove ciò "
            "disturba servono [Schraube:pl] precaricati, che non slittano."),
    (
        "Die Laschen tragen das ganze Moment, als gäbe es keinen Druck, der es entlastet. Quer "
        "halten sie in jeder Richtung mindestens 2.5 % des Drucks."):
        (
            "[Lasche:I] portano tutto [Moment:il], come se non ci fosse compressione a ridurlo. "
            "Trasversalmente tengono in ogni direzione almeno il 2.5 % della compressione."),
    "Die Stücke liegen mit dem ganzen Querschnitt auf":
        "I pezzi sono a contatto con [Querschnitt:il] intera",
    "Druck durch Kontakt [kN]": "Compressione per contatto [kN]",
    (
        "Druck geht durch die Fuge, von Stück zu Stück. Das ist nur dort erlaubt, wo die Stütze "
        "gleich neben dem Stoss seitlich gehalten ist, und mit ebenen Enden."):
        (
            "La compressione passa per le facce a contatto, da un pezzo all’altro. È ammesso solo "
            "dove [Stütze:il] è trattenuto lateralmente subito accanto al giunto, e con estremità "
            "piane."),
    "Druck in der Fuge gegen Widerstand": "Compressione al contatto contro [Widerstand:sg]",
    "Durch Kontakt": "Per contatto",
    "Durch die Laschen": "Attraverso [Lasche:i]",
    "Fuge zwischen den beiden Stücken": "Spazio tra i due pezzi",
    "Kontakt in der Fuge": "Contatto nel giunto",
    "So viel halten die Laschen quer mindestens, in jeder Richtung":
        "[Lasche:I] tengono trasversalmente almeno questo, in ogni direzione",
    "V in den Laschen [kN]": "V [Lasche:nei] [kN]",
    (
        "Zwei Stücke derselben Stütze, mit Laschen verschraubt; der Druck geht durch die Laschen "
        "oder durch Kontakt"):
        (
            "Due pezzi dello stesso [Stütze:sg], bullonati con [Lasche:pl]; la compressione passa "
            "attraverso [Lasche:i] o per contatto"),
    "Zwischen den Stücken bleibt eine Fuge, und die Laschen tragen alles":
        "Tra i pezzi resta uno spazio, e [Lasche:i] portano tutto",
    "braucht keine ebenen Enden, aber viel mehr Schrauben: der ganze Druck muss über die Fuge":
        (
            "non richiede estremità piane, ma molti più [Schraube:pl]: tutta la compressione deve "
            "superare lo spazio"),
    "die Normalkraft in der Stütze: Druck ist negativ, etwa −800":
        "[Normalkraft:il] [Stütze:nel]: la compressione è negativa, ad es. −800",
    "die Querkraft; bei Kontakt zählen mindestens 2.5 % des Drucks":
        "[Querkraft:il]; con il contatto conta almeno il 2.5 % della compressione",
    "ein I-Profil, unter und über dem Stoss dasselbe":
        "un [Profil:sg] a I, lo stesso sotto e sopra il giunto",
    "geht immer durch die Laschen, etwa wenn der Wind abhebt":
        "passa sempre attraverso [Lasche:i], per esempio in caso di sollevamento",
    (
        "je Seite des Stosses zwei Reihen, eine auf jeder Seite des Stegs. Bei Kontakt tragen sie "
        "nur das Moment und Zug"):
        (
            "due righe per lato del giunto, una per ogni lato [Steg:del]. Con il contatto portano "
            "solo [Moment:il] e la trazione"),
    "sie tragen die Querkraft und scheren immer in zwei Fugen ab":
        "portano [Querkraft:il] e lavorano sempre su due superfici di [Schub:sg]",
    (
        "üblich: die Enden werden gesägt, und die Laschen bleiben kurz. Erlaubt nur neben einem "
        "seitlich gehaltenen Punkt"):
        (
            "usuale: le estremità sono segate e [Lasche:i] restano corti. Ammesso solo accanto a "
            "un punto trattenuto lateralmente"),
    (
        "bei Kontakt meist so dick wie der halbe Flansch, mindestens 8 mm. Geht der Druck durch "
        "die Laschen, zusammen etwa so stark wie der Flansch"):
        (
            "con il contatto di solito metà dello spessore [Flansch:del], almeno 8 mm. Se la "
            "compressione passa attraverso [Lasche:i], insieme forti circa quanto [Flansch:il]"),
    (
        "Die Stücke sind eben gesägt und stehen aufeinander: die Laschen halten Moment, Zug und "
        "Querkraft"):
        (
            "I pezzi sono segati diritti e poggiano l’uno sull’altro: [Lasche:i] tengono "
            "[Moment:sg], trazione e [Querkraft:sg]"),
    (
        "Die Stütze selbst, auch ihr Knicken: M und N im Stoss sind die Werte aus der Rechnung, "
        "die es enthält, mit dem Moment aus der Verformung."):
        (
            "[Stütze:Il] stesso, anche la sua [Knicken:sg]: M e N nel giunto sono i valori "
            "dell’analisi che ne tiene conto, effetti del 2° ordine compresi."),
    (
        "Ob die Enden eben genug sind und sich beim Bauen nicht verschieben: das gehört in die "
        "Pläne und in die Kontrolle."):
        (
            "Se le estremità sono abbastanza piane e non si spostano durante il montaggio: va "
            "prescritto e controllato."),
    "das Moment um die starke Achse, mit dem Anteil aus der Verformung (Theorie 2. Ordnung)":
        "[Moment:il] attorno [Achse:al] forte, effetti del 2° ordine compresi",
    (
        "gleich über einer Decke, wo die Stütze seitlich gehalten ist: dort biegt sie sich beim "
        "Knicken am wenigsten"):
        (
            "subito sopra un [Decke:sg], dove [Stütze:il] è trattenuto lateralmente: lì si incurva"
            " meno per [Knicken:sg]"),
    "Abstand der beiden Schrauben eines Paars, wo sie sich kreuzen":
        "Distanza tra le due viti di una coppia, dove si incrociano",
    "Alle Schrauben der Verbindung": "Tutte le viti del collegamento",
    "Alle gleich gerichtet: sie ziehen den Nebenträger hoch und an den Hauptträger":
        (
            "Tutte nella stessa direzione: tirano [Träger:il] secondaria verso l’alto e contro "
            "[Träger:il] principale"),
    "Blick auf die Fuge": "Sguardo sul giunto",
    "Breite des Hauptträgers": "Larghezza [Träger:del] principale",
    "Breite des Nebenträgers": "Larghezza [Träger:del] secondaria",
    "Höhe des Hauptträgers": "Altezza [Träger:del] principale",
    "Höhe des Nebenträgers": "Altezza [Träger:del] secondaria",
    "Das Gewinde im Hauptträger ist zu kurz: mindestens {ab:.0f} mm ({stelle}).":
        "La filettatura [Träger:nel] principale è troppo corta: almeno {ab:.0f} mm ({stelle}).",
    (
        "Das Gewinde im Nebenträger ist zu kurz: durch das Hirnholz braucht es mindestens {ab:.0f}"
        " mm ({stelle})."):
        (
            "La filettatura [Träger:nel] secondaria è troppo corta: attraverso [Hirnholz:il] "
            "servono almeno {ab:.0f} mm ({stelle})."),
    "Der Anschluss reicht über {anteil:.0f} % der Höhe: ab 70 % braucht es keine Verstärkung.":
        (
            "Il collegamento si estende sul {anteil:.0f} % dell’altezza: dal 70 % in su non serve "
            "alcun rinforzo."),
    (
        "Der Anschluss reisst das Holz mit {F:.1f} kN quer zur Faser auf. Die SIA 265 von 2012 "
        "verlangt hier eine Verstärkung, etwa mit Vollgewindeschrauben."):
        (
            "Il collegamento fende [Holz:il] con {F:.1f} kN perpendicolarmente alla fibratura. La "
            "SIA 265 del 2012 richiede qui un rinforzo, ad esempio con [Vollgewindeschraube:pl]."),
    "Der Hauptträger auf Verdrehen: der Nebenträger hängt nur an einer Seite.":
        "[Träger:Il] principale a [Torsion:sg]: [Träger:il] secondaria è appesa da un solo lato.",
    "Der Hauptträger ist für diese Schrauben zu schmal: mindestens {ab:.0f} mm ({stelle}).":
        "[Träger:Il] principale è troppo stretta per queste viti: almeno {ab:.0f} mm ({stelle}).",
    "Der Nebenträger ist für diese Schrauben zu niedrig: mindestens {ab:.0f} mm ({stelle}).":
        "[Träger:Il] secondaria è troppo bassa per queste viti: almeno {ab:.0f} mm ({stelle}).",
    (
        "Der Schwerpunkt des Gewindes liegt im Nebenträger nur {ist:.0f} mm hinter dem Hirnholz, "
        "es braucht {ab:.0f} mm: längere Schrauben oder ein flacherer Winkel helfen."):
        (
            "Il centro della filettatura [Träger:nel] secondaria è solo {ist:.0f} mm dietro "
            "[Hirnholz:il], servono {ab:.0f} mm: aiutano viti più lunghe o un’inclinazione minore."),
    (
        "Der Zug zieht die Hölzer auseinander: Schrauben, die alle auf Zug stehen, brauchen Druck "
        "in der Fuge. Gekreuzte Schrauben tragen auch Zug."):
        (
            "La trazione separa i [Holz:pl]: viti che lavorano tutte a trazione hanno bisogno di "
            "compressione nel giunto. Viti incrociate portano anche trazione."),
    "Die Hölzer neben dem Anschluss, auch die Querkraft im Nebenträger.":
        "I [Holz:pl] accanto al collegamento, compresa [Querkraft:il] [Träger:nel] secondaria.",
    (
        "Die Querkraft hebt den Nebenträger an: Schrauben, die alle auf Zug stehen, halten nur "
        "nach unten. Gekreuzte Schrauben tragen in beide Richtungen."):
        (
            "[Querkraft:Il] solleva [Träger:il] secondaria: viti che lavorano tutte a trazione "
            "tengono solo verso il basso. Viti incrociate portano in entrambe le direzioni."),
    (
        "Die Schrauben eines Paars kreuzen sich zu nah: es braucht mindestens {ab:.0f} mm von "
        "Achse zu Achse."):
        (
            "Le viti di una coppia si incrociano troppo vicino: servono almeno {ab:.0f} mm da "
            "[Achse:sg] ad [Achse:sg]."),
    (
        "Die Schrauben schauen aus dem Nebenträger: mit {l:.0f} mm Gewinde reichen sie in der Höhe"
        " {ist:.0f} mm von seiner Mitte weg, Platz sind {bis:.0f} mm."):
        (
            "Le viti sporgono [Träger:dal] secondaria: con {l:.0f} mm di filettatura arrivano in "
            "altezza a {ist:.0f} mm dal suo centro, lo spazio è di {bis:.0f} mm."),
    (
        "Die Schrauben schauen hinten aus dem Hauptträger: sie reichen {ist:.0f} mm tief, er ist "
        "{bis:.0f} mm breit."):
        (
            "Le viti sporgono dietro [Träger:il] principale: penetrano per {ist:.0f} mm, la sua "
            "larghezza è di {bis:.0f} mm."),
    (
        "Die Schrauben schauen oben aus dem Hauptträger: sie brauchen {ist:.0f} mm über der Mitte "
        "des Nebenträgers, Platz sind {bis:.0f} mm."):
        (
            "Le viti sporgono sopra [Träger:il] principale: servono {ist:.0f} mm sopra il centro "
            "[Träger:del] secondaria, lo spazio è di {bis:.0f} mm."),
    (
        "Die Schrauben schauen unten aus dem Hauptträger: sie brauchen {ist:.0f} mm unter der "
        "Mitte des Nebenträgers, Platz sind {bis:.0f} mm."):
        (
            "Le viti sporgono sotto [Träger:il] principale: servono {ist:.0f} mm sotto il centro "
            "[Träger:del] secondaria, lo spazio è di {bis:.0f} mm."),
    (
        "Die äussersten Schrauben sind zu nah am Rand des Nebenträgers: {ist:.0f} mm, es braucht "
        "mindestens {ab:.0f} mm ({stelle})."):
        (
            "Le viti più esterne sono troppo vicine [Rand:al] [Träger:del] secondaria: {ist:.0f} "
            "mm, servono almeno {ab:.0f} mm ({stelle})."),
    "Druck je Schraube [kN]": "Compressione per vite [kN]",
    "Zug je Schraube [kN]": "Trazione per vite [kN]",
    (
        "Ein Nebenträger stirnseitig an einem Hauptträger, mit schrägen Schrauben durch die Fuge: "
        "für Querkraft und Normalkraft"):
        (
            "[Träger:Un] secondaria di testa contro [Träger:un] principale, con viti inclinate "
            "attraverso il giunto: per [Querkraft:il] e [Normalkraft:il]"),
    "Gekreuzt": "Incrociate",
    "Nur auf Zug": "Solo a trazione",
    "Gewinde im Hauptträger": "Filettatura [Träger:nel] principale",
    "Gewinde im Nebenträger": "Filettatura [Träger:nel] secondaria",
    "Gewinde im Hauptträger, längs der Schraube":
        "Filettatura [Träger:nel] principale, lungo la vite",
    "Gewinde im Nebenträger, längs der Schraube":
        "Filettatura [Träger:nel] secondaria, lungo la vite",
    "Gewinde im Holz": "Filettatura [Holz:nel]",
    "Grösster Druck in einer Schraube gegen ihren Knickwiderstand":
        "Massima compressione in una vite contro la sua [Widerstand:sg] [Knicken:al]",
    "Grösster Zug in einer Schraube gegen ihren Zugwiderstand":
        "Massima trazione in una vite contro la sua [Widerstand:sg] a trazione",
    "Hauptträger": "[Träger:Sg] principale",
    "Nebenträger": "[Träger:Sg] secondaria",
    "der Hauptträger": "[Träger:il] principale",
    "der Nebenträger": "[Träger:il] secondaria",
    "Hirnholz ab": "[Hirnholz:Sg] da",
    "Kreuzende ab": "Incrociate da",
    (
        "Im Hauptträger liegt der Schwerpunkt eines Gewindes zu nah am Rand: {ist:.0f} mm, es "
        "braucht mindestens {ab:.0f} mm ({stelle})."):
        (
            "[Träger:Nel] principale il centro di una filettatura è troppo vicino [Rand:al]: "
            "{ist:.0f} mm, servono almeno {ab:.0f} mm ({stelle})."),
    (
        "Im Nebenträger liegt der Schwerpunkt eines Gewindes zu nah am Rand: {ist:.0f} mm, es "
        "braucht mindestens {ab:.0f} mm ({stelle})."):
        (
            "[Träger:Nel] secondaria il centro di una filettatura è troppo vicino [Rand:al]: "
            "{ist:.0f} mm, servono almeno {ab:.0f} mm ({stelle})."),
    "Im Paar": "Nella coppia",
    "In der Feuchteklasse 3 sind Schrauben durch das Hirnholz nicht zulässig ({stelle}).":
        (
            "Nella [Feuchteklasse:sg] 3 le viti attraverso [Hirnholz:il] non sono ammesse "
            "({stelle})."),
    "In der Höhe": "In altezza",
    (
        "Je Paar eine Schraube auf Zug und eine auf Druck: trägt Querkraft in beide Richtungen, "
        "dazu Zug und Druck"):
        (
            "Per coppia una vite a trazione e una a compressione: porta [Querkraft:il] in entrambe"
            " le direzioni, oltre a trazione e compressione"),
    (
        "Jede Schraube wirkt nur in ihrer Achse, und alle gleich gerichteten gleich stark. Reibung"
        " in der Fuge zählt nicht mit."):
        (
            "Ogni vite agisce solo lungo il suo [Achse:sg], e tutte quelle con la stessa direzione"
            " allo stesso modo. L’attrito nel giunto non conta."),
    "Knickwiderstand einer Schraube im Holz, als Bemessungswert":
        "[Widerstand:Sg] [Knicken:al] di una vite [Holz:nel], come [Bemessungswert:sg]",
    "Zugwiderstand einer Schraube, als Bemessungswert":
        "[Widerstand:Sg] a trazione di una vite, come [Bemessungswert:sg]",
    "Kraft gegen Widerstand einer Schraube": "Forza contro [Widerstand:sg] di una vite",
    "Kraft in der am stärksten belasteten Schraube": "Forza nella vite più caricata",
    "Mindestabstand vom Hirnholz zum Schwerpunkt des Gewindes":
        "Distanza minima [Hirnholz:dal] al centro della filettatura",
    "Mindestabstand zweier Schrauben, die sich kreuzen":
        "Distanza minima tra due viti che si incrociano",
    "Mindestabstände nach Tabelle 36; Zug und Knicken der Schraube bleiben offen":
        (
            "Distanze minime secondo la tabella 36; trazione e [Knicken:sg] della vite restano "
            "aperte"),
    "Nebeneinander stehen die Schrauben zu eng: hier braucht es mindestens {ab:.0f} mm.":
        "Affiancate, le viti sono troppo fitte: qui servono almeno {ab:.0f} mm.",
    (
        "Übereinander stehen die Schrauben zu eng: unter diesem Winkel braucht es mindestens "
        "{ab:.0f} mm ({stelle})."):
        (
            "Una sopra l’altra, le viti sono troppo fitte: con questa inclinazione servono almeno "
            "{ab:.0f} mm ({stelle})."),
    "Nebenträger tiefer um": "[Träger:Sg] secondaria più bassa di",
    (
        "Nebenträger {b:.0f} × {h:.0f} mm aus {holz}, stirnseitig an einem Hauptträger {b_2:.0f} ×"
        " {h_2:.0f} mm aus {holz_2}. V und N wirken in der Fuge, in der Mitte der Schrauben."):
        (
            "[Träger:Sg] secondaria {b:.0f} × {h:.0f} mm in {holz}, di testa contro [Träger:un] "
            "principale {b_2:.0f} × {h_2:.0f} mm in {holz_2}. V e N agiscono nel giunto, al centro"
            " delle viti."),
    "Nenndurchmesser der Schrauben": "Diametro nominale delle viti",
    "Paare nebeneinander": "Coppie affiancate",
    "Paare übereinander": "Coppie sovrapposte",
    "Schräge Schrauben": "Viti inclinate",
    "Vom beanspruchten Rand bis zum entferntesten Verbindungsmittel":
        "[Rand:Dal] sollecitato fino al mezzo di unione più lontano",
    "Was das Gewinde einer Schraube hält, auf Ausziehen und Eindrücken":
        "Ciò che tiene la filettatura di una vite, a estrazione e a penetrazione",
    "Was der Anschluss quer zur Faser bringt":
        "Ciò che il collegamento introduce perpendicolarmente alla fibratura",
    "Was die schrägen Schrauben in die Fuge drücken":
        "Ciò che le viti inclinate premono nel giunto",
    "Widerstände der Schraube nach: {quelle}.": "[Widerstand:Pl] della vite secondo: {quelle}.",
    (
        "Wie weit der Hauptträger neben den Schrauben weitergeht: bis zu seinem Ende braucht es "
        "zehn Durchmesser."):
        (
            "Fin dove [Träger:il] principale continua accanto alle viti: fino alla sua estremità "
            "servono dieci diametri."),
    "Winkel zwischen Schraube und Achse des Nebenträgers":
        "Inclinazione della vite rispetto [Achse:al] [Träger:del] secondaria",
    "Winkel zwischen Schraube und Faser": "Inclinazione della vite rispetto alla fibratura",
    "Zu den Widerständen der Schraube fehlt noch, woher sie kommen: Produkt und Datenblatt.":
        (
            "Per le [Widerstand:pl] della vite manca ancora la provenienza: prodotto e scheda "
            "tecnica."),
    "Zug in einer Schraube: alle zusammen heben V":
        "Trazione in una vite: tutte insieme sollevano V",
    "Zug und Knicken der Schrauben": "Trazione e [Knicken:sg] delle viti",
    "Zug- und Knickwiderstand der Schraube und ihre Mindestabstände vom Hersteller":
        (
            "[Widerstand:Pl] della vite a trazione e [Knicken:al] e le sue distanze minime, "
            "fornite dal produttore"),
    "das Knicken der Schraube": "[Knicken:il] della vite",
    "der Zug in der Schraube": "la trazione nella vite",
    "die Normalkraft, Zug ist positiv": "[Normalkraft:il], la trazione è positiva",
    "die Querkraft des Nebenträgers, nach unten positiv":
        "[Querkraft:il] [Träger:del] secondaria, positiva verso il basso",
    (
        "die SIA 265 verlangt, dass die Schraube nicht reisst und nicht knickt, nennt aber keinen "
        "Widerstand dafür. Dieser Nachweis bleibt offen"):
        (
            "la SIA 265 richiede che la vite non si strappi e non si instabilizzi, ma non indica "
            "alcuna [Widerstand:sg]. Questa [Nachweis:sg] resta aperta"),
    (
        "die Schraube braucht mindestens beide Längen zusammen. Am meisten trägt sie, wo sie in "
        "beiden Hölzern gleich gut hält"):
        (
            "la vite deve avere almeno le due lunghezze insieme. Porta di più dove tiene "
            "ugualmente bene in entrambi i [Holz:pl]"),
    "die Schrauben gehen in der Mitte des Nebenträgers durch die Fuge":
        "le viti attraversano il giunto a metà [Träger:del] secondaria",
    (
        "die Schrauben ziehen die Hölzer aneinander, den Rest trägt der Druck in der Fuge. Abheben"
        " hält das nicht"):
        (
            "le viti stringono i [Holz:pl], la compressione nel giunto porta il resto. Questo non "
            "tiene al sollevamento"),
    "die Widerstände der Schraube und ihre kleineren Abstände stehen in ihrer Zulassung":
        "le [Widerstand:pl] della vite e le sue distanze minori stanno nella sua omologazione",
    (
        "eine Schraube des Paars zieht, die andere drückt: zusammen tragen sie wie ein kleines "
        "Fachwerk"):
        (
            "una vite della coppia tira, l’altra spinge: insieme portano come una piccola "
            "[Fachwerk:sg]"),
    "je Kombination die Bemessungswerte in der Fuge":
        "per ogni combinazione [Bemessungswert:i] nel giunto",
    (
        "je steiler die Schrauben, desto mehr Querkraft tragen sie; je flacher, desto weiter liegt"
        " ihr Gewinde hinter dem Hirnholz"):
        (
            "più le viti sono ripide, più [Querkraft:sg] portano; più sono piatte, più la loro "
            "filettatura sta dietro [Hirnholz:il]"),
    "null, wo beide oben bündig sind": "zero dove entrambe sono a filo in alto",
    (
        "reichen die Schrauben über weniger als 70 % der Höhe, kann das Holz aufreissen: dann "
        "braucht es eine Verstärkung, etwa Schrauben quer zur Faser neben dem Anschluss"):
        (
            "se le viti si estendono su meno del 70 % dell’altezza, [Holz:il] può fendersi: serve "
            "allora un rinforzo, ad esempio viti perpendicolari alla fibratura accanto al "
            "collegamento"),
    (
        "{n} {n:Vollgewindeschraube|Vollgewindeschrauben} {d}, das Gewinde mindestens {l:.0f} mm "
        "lang: {l_1:.0f} mm im Nebenträger und {l_2:.0f} mm im Hauptträger."):
        (
            "{n} {n:vite|viti} a tutto filetto {d}, filettatura lunga almeno {l:.0f} mm: {l_1:.0f}"
            " mm [Träger:nel] secondaria e {l_2:.0f} mm [Träger:nel] principale."),
    (
        "Der Kern des Gewindes misst 0.6 bis 0.75 vom Nenndurchmesser: nur dafür gilt die "
        "Ausziehfestigkeit der Norm."):
        (
            "Il diametro di fondo della filettatura misura da 0.6 a 0.75 del diametro nominale: "
            "solo per questo vale la tenuta all’estrazione secondo [Norm:il]."),
    (
        "Die Norm verlangt den Nachweis ({stelle}), nennt aber keinen Widerstand: mit «Nach "
        "Datenblatt» lassen sich Zug und Knicken der gewählten Schraube eingeben."):
        (
            "[Norm:Il] richiede [Nachweis:il] ({stelle}), ma non indica alcuna [Widerstand:sg]: "
            "con «Secondo scheda tecnica» si possono inserire trazione e [Knicken:sg] della vite "
            "scelta."),
    "Nur nach Norm": "Solo secondo [Norm:il]",
    "Vollgewinde­schrauben": "[Vollgewindeschraube:Pl]",
    "Ausziehfestigkeit rechtwinklig zur Faser":
        "Tenuta all’estrazione perpendicolarmente alla fibratura",
    "Scherfestigkeit am Gewinde, unter diesem Winkel":
        "Tenuta [Schub:al] lungo la filettatura, con questa inclinazione",
    "durch das Hirnholz dürfen Schrauben nur in den Klassen 1 und 2":
        "le viti possono attraversare [Hirnholz:il] solo nella [Feuchteklasse:sg] 1 o 2",
    "Abstand der Reihen übereinander, in der Fuge gemessen":
        "Distanza verticale da una fila all’altra, misurata nel giunto",
    "Abstand gleich gerichteter Schrauben nebeneinander":
        "Distanza tra viti affiancate con la stessa direzione",
    "Von der Oberkante des Hauptträgers bis zur Oberkante des Nebenträgers":
        "Dall’estradosso [Träger:del] principale a quello [Träger:del] secondaria",
    "der Nebenträger hängt an einer Seite und dreht den Hauptträger: das prüft die App nicht":
        (
            "[Träger:il] secondaria è appesa da un lato e fa ruotare [Träger:il] principale: l’app"
            " non lo controlla"),
    "Verdrehen": "[Torsion:Sg]",
    "Abstände der Nägel": "Distanze dei chiodi",
    "Beide Blöcke halten hinten auf Zug": "Entrambi i blocchi tengono sul retro in trazione",
    "Der Abstand {zeichen} ist zu gross: höchstens {bis:.0f} mm ({stelle}).":
        "La distanza {zeichen} è troppo grande: al massimo {bis:.0f} mm ({stelle}).",
    (
        "Die Nägel sind zu kurz: sie stecken {ist:.0f} mm im Holz, es braucht mindestens {ab:.0f} "
        "mm ({stelle})."):
        (
            "I chiodi sono troppo corti: penetrano {ist:.0f} mm [Holz:nel], servono almeno "
            "{ab:.0f} mm ({stelle})."),
    "Die Nägel stecken tief genug für den vollen Widerstand.":
        "I chiodi penetrano abbastanza per [Widerstand:il] piena.",
    "Die Nägel stecken weniger als 9 Durchmesser tief und tragen darum weniger.":
        "I chiodi penetrano meno di 9 diametri e perciò portano meno.",
    (
        "Die Nägel von beiden Seiten kommen sich zu nahe: von der Spitze bis zur anderen Seite "
        "braucht es mehr als {ab:.0f} mm, da sind {ist:.0f} mm ({stelle}). Kürzere Nägel oder ein "
        "breiteres Holz helfen."):
        (
            "I chiodi dei due lati si avvicinano troppo: dalla punta all’altro lato servono più di"
            " {ab:.0f} mm, ce ne sono {ist:.0f} ({stelle}). Aiutano chiodi più corti o un "
            "[Holz:sg] più largo."),
    "Direkt eingeschlagen: üblich, bis ρ_k = 420 kg/m³":
        "Infissi direttamente: usuale, fino a ρ_k = 420 kg/m³",
    "Frei, ab den Mindestabständen der SIA 265":
        "Libere, a partire dalle distanze minime della SIA 265",
    (
        "Holz mit einer Rohdichte ρ_k von {rho:.0f} kg/m³ ist vorzubohren: ohne geht es nur bis "
        "{bis:.0f} kg/m³ ({stelle})."):
        (
            "Un [Holz:sg] con massa volumica ρ_k di {rho:.0f} kg/m³ va preforato: senza, si arriva"
            " solo a {bis:.0f} kg/m³ ({stelle})."),
    "In schwererem Holz nötig: die Abstände dürfen kleiner sein":
        "Necessaria [Holz:nel] più pesante: le distanze possono essere minori",
    "Kraft an der am stärksten ausgenützten Stelle, für zwei Nägel":
        "Forza nel punto più sfruttato, per due chiodi",
    "Kraft gegen Widerstand einer Stelle": "Forza contro [Widerstand:sg] di un punto",
    (
        "Lochbleche sind oft aus S250GD. Seine Zugfestigkeit von 330 N/mm² ist kleiner als die von"
        " S235: beide Werte am Material eintragen"):
        (
            "Le [Blech:pl] forate sono spesso in S250GD. La sua [Zugfestigkeit:sg] di 330 N/mm² è "
            "minore di quella dell’S235: inserire entrambi i valori [Material:nel]"),
    "Lochleibungsfestigkeit längs der Faser, nicht vorgebohrt":
        "[Widerstand:Sg] al [Lochleibung:sg] parallelamente alla fibratura, non preforato",
    "Länge eines Nagels": "Lunghezza di un chiodo",
    "Längs der Faser: ab 12 Durchmessern Tiefe, mit dickem Blech":
        "Parallelamente alla fibratura: da 12 diametri di profondità, con [Blech:un] spessa",
    "Längs der Faser: mit tiefen Nägeln und dickem Blech mehr":
        "Parallelamente alla fibratura: di più con chiodi profondi e [Blech:un] spessa",
    "Nägel im Holz": "Chiodi [Holz:nel]",
    "Oder auf Abscheren, am Boden und an beiden Flanken":
        "Oppure a [Schub:sg], sul fondo e sui due fianchi",
    "Ohne Vorbohrung": "Senza preforatura",
    "Querschnitt: Nägel bis 5 mm ohne Vorbohrung schwächen ihn nicht":
        "[Querschnitt:Sg]: i chiodi fino a 5 mm senza preforatura non la indeboliscono",
    "Schnitt durch die Nägel": "[Schnitt:Sg] attraverso i chiodi",
    "Seine Breite, neben den Nägeln": "La sua larghezza, accanto ai chiodi",
    "Seine Länge bis zum Hirnholz, neben den Nägeln":
        "La sua lunghezza fino [Hirnholz:al], accanto ai chiodi",
    "So tief reicht der Block, der auf jeder Seite ausreisst":
        "Profondità del blocco che si strappa su ogni lato",
    "So tief steckt ein Nagel im Holz": "Profondità di un chiodo [Holz:nel]",
    "Verschiebungsmodul je Nagel und Fuge, längs der Faser":
        "Modulo di [Gleiten:sg] per chiodo e giunto, parallelamente alla fibratura",
    "Vorgebohrt": "Preforato",
    "Weniger als 9 Durchmesser tief: im Verhältnis weniger":
        "Meno di 9 diametri di profondità: proporzionalmente meno",
    "Widerstand einer Stelle: zwei Nägel, von jeder Seite einer":
        "[Widerstand:Sg] di un punto: due chiodi, uno per lato",
    "Zugfestigkeit der Nägel, mindestens": "[Zugfestigkeit:Sg] dei chiodi, almeno",
    (
        "Zwei dünne Lochbleche aussen am Holz, von beiden Seiten genagelt: für Zug, Querkraft und "
        "Moment"):
        (
            "Due [Blech:pl] forate sottili all’esterno [Holz:del], chiodate dai due lati: per "
            "trazione, [Querkraft:sg] e [Moment:sg]"),
    "bis zum Hirnholz. Reissen die Blöcke mit den Nägeln aus, hilft hier am meisten":
        (
            "fino [Hirnholz:al]. Se i blocchi con i chiodi si strappano, una distanza maggiore qui"
            " aiuta di più"),
    "die Blöcke mit den Nägeln, die ausreissen": "i blocchi con i chiodi che si strappano",
    (
        "nötig in schwerem Holz, etwa Eiche oder Buche. Die Nägel dürfen dann näher beieinander "
        "stehen"):
        (
            "necessario in un [Holz:sg] pesante, ad esempio quercia o faggio. I chiodi possono "
            "allora stare più vicini"),
    "quer zur Faser, von Reihe zu Reihe: ebenso":
        "perpendicolarmente alla fibratura, da fila a fila: altrettanto",
    (
        "voll trägt ein Nagel ab 9 Durchmessern im Holz, längs der Faser steigt es bis 12. Zu "
        "lange kommen denen der anderen Seite zu nahe"):
        (
            "un chiodo porta pienamente da 9 diametri [Holz:nel], parallelamente alla fibratura "
            "aumenta fino a 12. Chiodi troppo lunghi si avvicinano troppo a quelli dell’altro lato"),
    "zwei gleiche Lochbleche, je eines auf jeder Seite des Holzes. Jedes bekommt die Hälfte":
        "due [Blech:pl] forate uguali, una su ogni lato [Holz:del]. Ognuna riceve la metà",
    (
        "1.5 bis 3 mm dick, Löcher von 5 mm für Nägel ⌀4, im Raster von 20 mm. Ab 2 mm tragen die "
        "Nägel mehr"):
        (
            "Spesse da 1.5 a 3 mm, [Aussparung:pl] di 5 mm per chiodi ⌀4, in una maglia di 20 mm. "
            "Da 2 mm i chiodi portano di più"),
    "Abstand der Löcher im Blech, in beiden Richtungen":
        "Passo [Aussparung:dei] [Blech:nel], in entrambe le direzioni",
    "Das Blech hat überall Löcher, auch wo kein Nagel steckt":
        "[Blech:Il] ha [Aussparung:pl] ovunque, anche dove non c’è un chiodo",
    "Das Loch im Blech ist kleiner als der Nagel: {loch:.1f} statt mindestens {d:.1f} mm.":
        (
            "[Aussparung:Il] [Blech:nel] è più piccolo del chiodo: {loch:.1f} invece di almeno "
            "{d:.1f} mm."),
    "Das Lochraster muss grösser sein als ein Loch.":
        "Il passo [Aussparung:dei] deve essere maggiore di un [Aussparung:sg].",
    "Der Abstand {zeichen} trifft das Lochraster von {raster:.0f} mm nicht.":
        "La distanza {zeichen} non corrisponde al passo [Aussparung:dei] di {raster:.0f} mm.",
    "Die kleinsten der SIA 265, aufgerundet auf ein Lochraster von 20 mm":
        "Le più piccole della SIA 265, arrotondate a un passo [Aussparung:dei] di 20 mm",
    "Durchmesser der Löcher im Blech": "Diametro [Aussparung:dei] [Blech:nel]",
    "Ein Lochblech trägt nur zwischen den Löchern":
        "[Blech:Un] forata porta solo tra [Aussparung:i]",
    "Im Blech, mit allen seinen Löchern.": "[Blech:Nel], con tutti i suoi [Aussparung:pl].",
    "Lochdurchmesser": "Diametro [Aussparung:dei]",
    (
        "Rillennägel, auf jeder Seite gleich viele an denselben Stellen. Reihen und Spalten gelten"
        " je Seite"):
        (
            "Chiodi scanalati, lo stesso numero su ogni lato negli stessi punti. I chiodi uno "
            "sopra l’altro e uno dietro l’altro valgono per lato"),
    "längs der Faser, von Nagel zu Nagel: ein Vielfaches des Lochrasters":
        (
            "parallelamente alla fibratura, da chiodo a chiodo: un multiplo del passo "
            "[Aussparung:dei]"),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Lochblechen von {t:.1f} mm, auf jeder Seite "
        "mit {n} Rillennägeln {nagel}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, tra due [Blech:pl] forate di {t:.1f} mm, con {n} chiodi"
            " scanalati {nagel} su ogni lato."),
    (
        "Das Holz ist vorgebohrt. In den Fugen liegt der volle Schaft, und die Nägel haben "
        "mindestens 600 N/mm² Zugfestigkeit und auf 8 Durchmessern Rillen ({stelle})."):
        (
            "[Holz:Il] è preforato. Nei giunti si trova il gambo pieno, e i chiodi hanno una "
            "[Zugfestigkeit:sg] di almeno 600 N/mm² e scanalature su 8 diametri ({stelle})."),
    (
        "Die Nägel sind ohne Vorbohrung eingeschlagen, rechtwinklig zur Faser. Sie haben "
        "mindestens 600 N/mm² Zugfestigkeit und auf 8 Durchmessern Rillen ({stelle})."):
        (
            "I chiodi sono infissi senza preforatura, perpendicolarmente alla fibratura. Hanno una"
            " [Zugfestigkeit:sg] di almeno 600 N/mm² e scanalature su 8 diametri ({stelle})."),
    "Der gewöhnliche Nagel": "Il chiodo comune",
    "Die Laschen sind dünner als 9 Durchmesser, darum tragen die Nägel weniger.":
        "[Lasche:I] sono più sottili di 9 diametri, perciò i chiodi portano meno.",
    (
        "Die Laschen sind zu dünn für diese Nägel: {ist:.0f} mm, es braucht mindestens {ab:.0f} mm"
        " ({stelle})."):
        (
            "[Lasche:I] sono troppo sottili per questi chiodi: {ist:.0f} mm, servono almeno "
            "{ab:.0f} mm ({stelle})."),
    (
        "Die Nägel sind ohne Vorbohrung eingeschlagen, rechtwinklig zur Faser, und haben "
        "mindestens 600 N/mm² Zugfestigkeit ({stelle}). Dass die Stäbe aufeinander drücken, zählt "
        "nicht."):
        (
            "I chiodi sono infissi senza preforatura, perpendicolarmente alla fibratura, e hanno "
            "una [Zugfestigkeit:sg] di almeno 600 N/mm² ({stelle}). Che [Stab:i] premano l’una "
            "contro l’altra non conta."),
    (
        "Stab und Laschen sind vorgebohrt. In den Fugen liegt der volle Schaft, und die Nägel "
        "haben mindestens 600 N/mm² Zugfestigkeit ({stelle}). Dass die Stäbe aufeinander drücken, "
        "zählt nicht."):
        (
            "[Stab:Sg] e [Lasche:pl] sono preforati. Nei giunti si trova il gambo pieno, e i "
            "chiodi hanno una [Zugfestigkeit:sg] di almeno 600 N/mm² ({stelle}). Che [Stab:i] "
            "premano l’una contro l’altra non conta."),
    "Die kleinsten der SIA 265, aufgerundet auf 5 mm":
        "Le più piccole della SIA 265, arrotondate a 5 mm",
    (
        "Ein Stab in der Länge gestossen, mit zwei Laschen aus Holz, von beiden Seiten genagelt: "
        "für Zug, Druck, Querkraft und Moment"):
        (
            "[Stab:Un] giuntata in lunghezza, con due [Lasche:pl] di [Holz:sg], chiodati dai due "
            "lati: per trazione, compressione, [Querkraft:sg] e [Moment:sg]"),
    "Eine Lasche unter 9 Durchmessern Dicke: im Verhältnis weniger":
        "[Lasche:Un] spesso meno di 9 diametri: proporzionalmente meno",
    "Glatt": "Liscio",
    "Hebelarm von der Mitte des Stosses zu den Nägeln":
        "[Hebelarm:Sg] dal centro della giunzione ai chiodi",
    "Hält besser: trägt längs der Faser etwas mehr":
        "Tiene meglio: porta un po’ di più parallelamente alla fibratura",
    "In jeder Richtung zur Faser gleich": "Uguale in ogni direzione rispetto alla fibratura",
    "Mit Rillen": "Con scanalature",
    "So tief reicht der Block, der ausreisst": "Profondità del blocco che si strappa",
    "Zur Verschiebung kommt der Schlupf dazu, etwa 0.5 bis 1 mm ({stelle}).":
        "[Verschiebung:Al] si aggiunge l’assestamento iniziale, circa da 0.5 a 1 mm ({stelle}).",
    (
        "auf jeder Seite gleich viele, an denselben Stellen. Reihen und Spalten gelten je Lasche "
        "und je Seite des Stosses"):
        (
            "lo stesso numero su ogni lato, negli stessi punti. Righe e colonne valgono per "
            "[Lasche:sg] e per lato della giunzione"),
    "der Block mit den Nägeln, der ausreisst": "il blocco con i chiodi che si strappa",
    (
        "die Lasche und mindestens 9 Durchmesser im Stab. Zu lange kommen denen der anderen Seite "
        "zu nahe"):
        (
            "[Lasche:il] e almeno 9 diametri [Stab:nel]. Se troppo lunghi, si avvicinano troppo a "
            "quelli dell’altro lato"),
    (
        "die Normalkraft, Zug ist positiv. Auch ein Druck geht ganz über die Nägel, nicht von Stab"
        " zu Stab"):
        (
            "[Normalkraft:il], la trazione è positiva. Anche una compressione passa interamente "
            "per i chiodi, non da [Stab:sg] a [Stab:sg]"),
    (
        "dort gelten V, N und M. Bis zu den Nägeln kommt das Moment V · z dazu. Gerechnet ist eine"
        " Seite, die andere ist gleich"):
        (
            "lì valgono V, N e M. Fino ai chiodi si aggiunge [Moment:il] V · z. È calcolato un "
            "lato, l’altro è uguale"),
    "längs der Faser, von Nagel zu Nagel": "parallelamente alla fibratura, da un chiodo all’altro",
    (
        "mindestens 9 Nageldurchmesser dick, sonst tragen die Nägel weniger. Unter Zug braucht es "
        "oft mehr: die Nägel ziehen an der Innenseite der Lasche und biegen sie"):
        (
            "spessi almeno 9 diametri del chiodo, altrimenti i chiodi portano meno. In trazione "
            "serve spesso di più: i chiodi tirano sulla faccia interna [Lasche:del] e lo "
            "inflettono"),
    (
        "mit Rillen trägt ein Nagel ohne Vorbohrung längs der Faser etwas mehr, vorgebohrt etwas "
        "weniger"):
        (
            "con scanalature un chiodo porta parallelamente alla fibratura un po’ di più senza "
            "preforatura, un po’ di meno con preforatura"),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Laschen aus {lasche} von {t:.0f} mm. Durch "
        "jede Lasche gehen auf jeder Seite des Stosses {n} Rillennägel {nagel}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, tra due [Lasche:pl] di {lasche} da {t:.0f} mm. "
            "Attraverso ogni [Lasche:sg] passano {n} chiodi scanalati {nagel} su ogni lato della "
            "giunzione."),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Laschen aus {lasche} von {t:.0f} mm. Durch "
        "jede Lasche gehen auf jeder Seite des Stosses {n} glatte Nägel {nagel}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, tra due [Lasche:pl] di {lasche} da {t:.0f} mm. "
            "Attraverso ogni [Lasche:sg] passano {n} chiodi lisci {nagel} su ogni lato della "
            "giunzione."),
    "0, wenn das Datenblatt keinen nennt": "0 se la scheda tecnica non ne indica",
    "Beide Richtungen zusammen": "Entrambi i versi insieme",
    "Datenblatt": "Scheda tecnica",
    "Der Nebenträger drückt nach unten, und der Widerstand dagegen ist null.":
        "[Träger:Il] secondaria preme verso il basso, e [Widerstand:il] corrispondente è nulla.",
    "Der Nebenträger zieht am Schuh, und der Schuh hat keinen Widerstand dagegen.":
        (
            "[Träger:Il] secondaria tira sulla scarpa, e la scarpa non ha una [Widerstand:sg] "
            "corrispondente."),
    "Der Schuh ist höher als der Nebenträger: höchstens {bis:.0f} mm.":
        "La scarpa è più alta [Träger:del] secondaria: al massimo {bis:.0f} mm.",
    (
        "Der Schuh ist {h_S:.0f} mm hoch, seine Nägel sitzen {z_u:.0f} bis {z_o:.0f} mm über der "
        "Unterkante des Nebenträgers."):
        (
            "La scarpa è alta {h_S:.0f} mm, i suoi chiodi si trovano da {z_u:.0f} a {z_o:.0f} mm "
            "sopra l’intradosso [Träger:del] secondaria."),
    (
        "Der Schuh reicht über {anteil:.0f} % der Höhe: unter zwei Dritteln hält er den "
        "Nebenträger nicht gegen Verdrehen, das braucht dann einen eigenen Halt."):
        (
            "La scarpa copre il {anteil:.0f} % dell’altezza: sotto i due terzi non impedisce "
            "[Träger:al] secondaria di torcersi, serve allora un vincolo separato."),
    "Der oberste Nagel sitzt über dem Schuh: höchstens {bis:.0f} mm.":
        "Il chiodo più alto è sopra la scarpa: al massimo {bis:.0f} mm.",
    "Der unterste Nagel sitzt über dem obersten.": "Il chiodo più basso è sopra il più alto.",
    "Die Querkraft hebt den Nebenträger an, und der Schuh hat keinen Widerstand dagegen.":
        (
            "[Querkraft:Il] solleva [Träger:il] secondaria, e la scarpa non ha una [Widerstand:sg]"
            " corrispondente."),
    "Eine Kraft quer zum Nebenträger.": "Una forza trasversale [Träger:al] secondaria.",
    (
        "Es gilt, was der Anbieter des Schuhs vorgibt ({stelle}): seine Widerstände schliessen "
        "Blech, Nägel und den Druck auf dem Boden des Schuhs ein."):
        (
            "Vale quanto prescrive il fornitore della scarpa ({stelle}): le sue [Widerstand:pl] "
            "comprendono la [Blech:sg], i chiodi e la pressione sul fondo della scarpa."),
    "Höhe des Balkenschuhs, vom Boden aus": "Altezza [Balkenschuh:del], dal fondo",
    "Höhe des Schuhs": "Altezza della scarpa",
    "Kennzeichnend": "Caratteristico",
    "Kraft gegen Widerstand": "Forza contro [Widerstand:sg]",
    "Nach oben": "Verso l’alto",
    "Nach unten": "Verso il basso",
    "Nach oben und längs": "Verso l’alto e in lungo",
    (
        "Nebenträger {b:.0f} × {h:.0f} mm aus {holz}, stirnseitig in einem Balkenschuh an einem "
        "Hauptträger {b_2:.0f} × {h_2:.0f} mm aus {holz_2}. V und N wirken in der Fuge."):
        (
            "[Träger:Sg] secondaria {b:.0f} × {h:.0f} mm in {holz}, con l’estremità in "
            "[Balkenschuh:un] contro [Träger:un] principale {b_2:.0f} × {h_2:.0f} mm in {holz_2}. "
            "V e N agiscono nel giunto."),
    "Ob Nägel, Hölzer und Einbau so sind, wie es das Datenblatt des Schuhs verlangt.":
        "Se chiodi, [Holz:pl] e posa corrispondono alla scheda tecnica della scarpa.",
    "Oberster Nagel": "Chiodo più alto",
    "Unterster Nagel": "Chiodo più basso",
    (
        "Produkt, Grösse und Nagelung gehören dazu: voll oder nur zum Teil genagelt macht einen "
        "grossen Unterschied"):
        (
            "prodotto, dimensione e chiodatura ne fanno parte: chiodatura completa o parziale fa "
            "una grande differenza"),
    "R_d, mit allen Beiwerten: die App ändert ihn nicht mehr":
        "R_d, con tutti i coefficienti: l’app non lo modifica più",
    (
        "R_k, wie in einer europäischen Bewertung: die App teilt durch 1.7 und rechnet Feuchte und"
        " Dauer ein"):
        (
            "R_k, come in una valutazione europea: l’app divide per 1.7 e tiene conto di umidità e"
            " durata"),
    "Von der Unterkante des Nebenträgers zum obersten Nagel":
        "Dall’intradosso [Träger:del] secondaria al chiodo più alto",
    "Von der Unterkante des Nebenträgers zum untersten Nagel":
        "Dall’intradosso [Träger:del] secondaria al chiodo più basso",
    "Was der Schuh längs des Nebenträgers hält":
        "Quanto trattiene la scarpa lungo [Träger:il] secondaria",
    "Was der Schuh nach oben hält": "Quanto trattiene la scarpa contro il sollevamento",
    "Was der Schuh nach unten trägt": "Quanto porta la scarpa verso il basso",
    "Was die Hölzer aneinander drückt": "Quanto preme i [Holz:pl] l’uno contro l’altro",
    "Widerstand gegen Abheben": "[Widerstand:Sg] al sollevamento",
    "Widerstand gegen Zug längs des Nebenträgers":
        "[Widerstand:Sg] a trazione lungo [Träger:il] secondaria",
    "Widerstände nach: {quelle}.": "[Widerstand:Pl] secondo: {quelle}.",
    "Wie viel vom Widerstand beide Richtungen zusammen brauchen":
        "Quota [Widerstand:del] che entrambi i versi usano insieme",
    "Zu den Widerständen fehlt noch, woher sie kommen: Produkt und Datenblatt.":
        "Manca ancora l’origine delle [Widerstand:pl]: prodotto e scheda tecnica.",
    "Zug am Schuh [kN]": "Trazione sulla scarpa [kN]",
    (
        "die Nägel ziehen den Hauptträger nach unten. Je höher der oberste sitzt, desto weniger "
        "reisst das Holz auf"):
        (
            "i chiodi tirano [Träger:il] principale verso il basso. Più in alto sta quello "
            "superiore, meno [Holz:il] si spacca"),
    (
        "eine Verstärkung gilt für beide Träger. Am Hauptträger braucht es sie, wo die Nägel über "
        "weniger als 70 % seiner Höhe reichen"):
        (
            "un rinforzo vale per entrambe le [Träger:pl]. [Träger:Al] principale serve dove i "
            "chiodi coprono meno del 70 % della sua altezza"),
    (
        "europäische Bewertungen (ETA) nennen R_k, Schweizer Tabellen oft schon R_d. Aus R_k macht"
        " die App den Bemessungswert"):
        (
            "le valutazioni europee (ETA) danno R_k, le tabelle svizzere spesso già R_d. Da R_k "
            "l’app ricava [Bemessungswert:il]"),
    "mindestens zwei Drittel des Nebenträgers, sonst kann er sich im Schuh verdrehen":
        "almeno due terzi [Träger:del] secondaria, altrimenti può torcersi nella scarpa",
    (
        "viele Schuhe tragen auch dort etwas. Ohne Angabe bleibt es null, und eine solche Kraft "
        "bleibt offen"):
        (
            "molte scarpe portano qualcosa anche lì. Senza indicazione il valore resta zero, e una"
            " tale forza resta aperta"),
    "Widerstand gegen eine Last nach unten": "[Widerstand:Sg] a [Last:un] verso il basso",
    (
        "er liegt auf dem Boden des Schuhs. Eine Last nach unten drückt ihn hinein, nur eine, die "
        "abhebt, zieht an den Nägeln"):
        (
            "appoggia sul fondo della scarpa. [Last:Un] verso il basso la preme dentro, i chiodi "
            "tirano solo in caso di sollevamento"),
    (
        "Ein Nebenträger liegt in einem genagelten Blechschuh am Hauptträger: für Querkraft, mit "
        "den Widerständen aus dem Datenblatt"):
        (
            "[Träger:Un] secondaria appoggia in [Balkenschuh:un] chiodata contro [Träger:il] "
            "principale: per [Querkraft:sg], con le [Widerstand:pl] della scheda tecnica"),
    "Formteil nach Datenblatt": "Ferramenta secondo scheda tecnica",
    (
        "Der Nebenträger reicht {ist:.0f} mm unter den Hauptträger: dort findet der Schuh keinen "
        "Halt."):
        (
            "[Träger:Il] secondaria scende {ist:.0f} mm sotto [Träger:il] principale: lì la scarpa"
            " non ha nulla a cui fissarsi."),
    "Alle Teile zusammen": "Tutti i pezzi insieme",
    "Auf beiden Seiten des oberen Holzes, einander gegenüber":
        "Sui due lati [Holz:del] superiore, uno di fronte all’altro",
    "Breite des oberen Holzes": "Larghezza [Holz:del] superiore",
    "Breite des unteren Holzes": "Larghezza [Holz:del] inferiore",
    "Höhe des oberen Holzes": "Altezza [Holz:del] superiore",
    "Höhe des unteren Holzes": "Altezza [Holz:del] inferiore",
    "Das obere Holz hebt ab, und die Winkel haben keinen Widerstand dagegen.":
        (
            "[Holz:Il] superiore si solleva, e gli [Winkelverbinder:pl] non hanno una "
            "[Widerstand:sg] corrispondente."),
    "Das obere Holz schiebt längs, und die Winkel haben keinen Widerstand dagegen.":
        (
            "[Holz:Il] superiore spinge in lungo, e gli [Winkelverbinder:pl] non hanno una "
            "[Widerstand:sg] corrispondente."),
    "Der Querzug im unteren Holz aus der Kraft längs des oberen.":
        "La [Querzug:sg] [Holz:nel] inferiore dovuta alla forza lungo quello superiore.",
    "Der oberste Nagel sitzt über dem oberen Holz: höchstens {bis:.0f} mm.":
        "Il chiodo più alto è oltre [Holz:il] superiore: al massimo {bis:.0f} mm.",
    "Die Hölzer neben dem Anschluss.": "I [Holz:pl] accanto al collegamento.",
    "Die Nägel schauen unten aus dem unteren Holz: höchstens {bis:.0f} mm.":
        "I chiodi sporgono sotto [Holz:il] inferiore: al massimo {bis:.0f} mm.",
    (
        "Ein Holz liegt quer auf einem anderen, mit einem oder zwei Winkeln gehalten: gegen "
        "Abheben und eine Kraft längs, mit den Widerständen aus dem Datenblatt"):
        (
            "[Holz:Un] posato di traverso su un altro, trattenuto da uno o due "
            "[Winkelverbinder:pl]: contro il sollevamento e una forza in lungo, con le "
            "[Widerstand:pl] della scheda tecnica"),
    (
        "Ein einzelner Winkel zieht neben der Mitte: das obere Holz darf sich dabei nicht drehen "
        "können."):
        (
            "Un solo [Winkelverbinder:sg] tira fuori dal centro: [Holz:il] superiore non deve "
            "poter ruotare."),
    "Eine Kraft quer zum oberen Holz.": "Una forza trasversale [Holz:al] superiore.",
    (
        "Es gilt, was der Anbieter des Winkels vorgibt ({stelle}): seine Widerstände schliessen "
        "Blech und Nägel ein. Drückt das obere Holz nach unten, geht das von Holz zu Holz."):
        (
            "Vale quanto prescrive il fornitore dell’[Winkelverbinder:sg] ({stelle}): le sue "
            "[Widerstand:pl] comprendono la [Blech:sg] e i chiodi. Se [Holz:il] superiore preme "
            "verso il basso, ciò passa da [Holz:sg] a [Holz:sg]."),
    "Je Winkel": "Per [Winkelverbinder:sg]",
    "Längs an den Winkeln [kN]": "In lungo sugli [Winkelverbinder:pl] [kN]",
    "Nur auf einer Seite des oberen Holzes": "Solo su un lato [Holz:del] superiore",
    "Nägel nach unten": "Chiodi verso il basso",
    "Ob Nägel, Hölzer und Einbau so sind, wie es das Datenblatt des Winkels verlangt.":
        (
            "Se chiodi, [Holz:pl] e posa corrispondono alla scheda tecnica "
            "dell’[Winkelverbinder:sg]."),
    (
        "Oben {b:.0f} × {h:.0f} mm aus {holz}, quer auf {b_2:.0f} × {h_2:.0f} mm aus {holz_2}, "
        "gehalten mit {n} {n:Winkel|Winkeln}. V und N wirken in der Fuge."):
        (
            "Sopra {b:.0f} × {h:.0f} mm in {holz}, di traverso su {b_2:.0f} × {h_2:.0f} mm in "
            "{holz_2}, trattenuto da {n} {n:[Winkelverbinder:sg]|[Winkelverbinder:pl]}. V e N "
            "agiscono nel giunto."),
    "Oberes Holz": "[Holz:Sg] superiore",
    "Unteres Holz": "[Holz:Sg] inferiore",
    "das obere Holz": "[Holz:il] superiore",
    "das untere Holz": "[Holz:il] inferiore",
    "Von der Fuge zwischen den Hölzern zum obersten Nagel":
        "Dal giunto tra i [Holz:pl] al chiodo più alto",
    "Was ein Winkel gegen Abheben hält":
        "Quanto trattiene un [Winkelverbinder:sg] contro il sollevamento",
    "Was ein Winkel längs des oberen Holzes hält":
        "Quanto trattiene un [Winkelverbinder:sg] lungo [Holz:il] superiore",
    "Widerstand eines Winkels gegen Abheben":
        "[Widerstand:Sg] di un [Winkelverbinder:sg] al sollevamento",
    "Widerstand eines Winkels längs des oberen Holzes":
        "[Widerstand:Sg] di un [Winkelverbinder:sg] lungo [Holz:il] superiore",
    "Wie tief die Nägel von oben ins untere Holz reichen":
        "Quanto a fondo i chiodi penetrano dall’alto [Holz:nel] inferiore",
    "Winkel­verbinder": "[Winkelverbinder:Pl]",
    "Einer|winkel": "Uno",
    "Zwei|winkel": "Due",
    (
        "einander gegenüber halten sie das Holz in der Mitte. Ein einzelner zieht daneben: dann "
        "muss etwas anderes das Verdrehen halten"):
        (
            "uno di fronte all’altro tengono [Holz:il] al centro. Uno solo tira di lato: "
            "qualcos’altro deve allora impedire di ruotare"),
    (
        "es liegt quer auf dem unteren. Eine Last nach unten geht direkt ins untere Holz, die "
        "Winkel halten nur, was abhebt oder schiebt"):
        (
            "è posato di traverso su quello inferiore. [Last:Un] verso il basso passa direttamente"
            " [Holz:nel] inferiore, gli [Winkelverbinder:pl] trattengono solo ciò che solleva o "
            "spinge"),
    (
        "hebt das Holz ab, ziehen die Nägel beide Hölzer quer zur Faser auseinander. Die "
        "Verstärkung gilt für beide"):
        (
            "se [Holz:il] si solleva, i chiodi spaccano entrambi i [Holz:pl] perpendicolarmente "
            "alla fibratura. Il rinforzo vale per entrambi"),
    "nennt das Datenblatt den Wert für ein Paar, gibt man die Hälfte ein":
        "se la scheda tecnica dà il valore per una coppia, si inserisce la metà",
    (
        "sie stecken von oben im unteren Holz. Reichen sie über weniger als 70 % seiner Höhe, "
        "braucht es beim Abheben eine Verstärkung"):
        (
            "sono infissi dall’alto [Holz:nel] inferiore. Se coprono meno del 70 % della sua "
            "altezza, il sollevamento richiede un rinforzo"),
    "was das obere Holz nach unten drückt; negativ, wo es abhebt":
        "quanto preme [Holz:il] superiore verso il basso; negativo dove si solleva",
    "was es längs seiner Achse schiebt, in beiden Richtungen gleich":
        "quanto lo spinge lungo il suo [Achse:sg], uguale nei due versi",
    "Schnitt durch das obere Holz": "[Schnitt:Sg] attraverso [Holz:il] superiore",
    (
        "die Fläche ist b mal b_2, ohne Zuschlag für das Holz daneben. Genauer rechnet es das "
        "Trägerauflager"):
        (
            "l’area è b per b_2, senza supplemento per [Holz:il] accanto. Il tipo per "
            "[Auflager:il] [Träger:del] è più preciso"),
    "Auflagerkraft gegen Widerstand": "[Auflagerkraft:Sg] contro [Widerstand:sg]",
    "Bis der Steg ausweicht": "Finché [Steg:il] sbanda",
    "Bis der Steg fliesst": "Finché [Steg:il] snerva",
    "Breite der Lagerplatte, quer zum Träger":
        "Larghezza [Lagerplatte:del], perpendicolare [Träger:al]",
    "Breite des Betons, quer zum Träger": "Larghezza [Beton:del], perpendicolare [Träger:al]",
    "Breite, auf der der Steg mitträgt, bis zum Ende des Trägers":
        "Larghezza su cui [Steg:il] collabora, fino all’estremità [Träger:del]",
    "Der Beton ist schmaler als die Lagerplatte: B muss mindestens {ab:.0f} mm sein.":
        "[Beton:Il] è più stretto [Lagerplatte:del]: B deve essere almeno {ab:.0f} mm.",
    "Der Steg, bis er ausweicht": "[Steg:Il], finché sbanda",
    "Der Steg, bis er fliesst": "[Steg:Il], finché snerva",
    (
        "Der Träger endet hier: sein Flansch hat über dem Auflager keine Längsspannung. Rippen hat"
        " er keine."):
        (
            "[Träger:Il] finisce qui: la sua [Flansch:sg] non ha [Spannung:sg] longitudinale sopra"
            " [Auflager:il]. Non ha [Steife:pl]."),
    (
        "Der Träger selbst: Biegung, Querkraft und Kippen. Am Auflager muss ihn etwas gegen "
        "Verdrehen halten."):
        (
            "[Träger:Il] stessa: [Biegung:sg], [Querkraft:sg] e [Kippen:sg]. [Auflager:Al] "
            "qualcosa deve impedirle di ruotare."),
    "Dicke der Lagerplatte|stahl": "Spessore [Lagerplatte:del]",
    "Die Lagerplatte steht hinten über den Beton vor: d muss mindestens {ab:.0f} mm sein.":
        "[Lagerplatte:Il] sporge dietro oltre [Beton:il]: d deve essere almeno {ab:.0f} mm.",
    (
        "Die Querzugkräfte unter der Lagerplatte nehmen Querdruck oder Bewehrung auf, wie 4.2.1.11"
        " es verlangt."):
        (
            "Le forze di spacco sotto [Lagerplatte:il] sono assorbite da una compressione "
            "trasversale o [Bewehrung:dal], come richiede 4.2.1.11."),
    "Druck unter der Lagerplatte": "Pressione sotto [Lagerplatte:il]",
    (
        "Ein Träger liegt mit seinem Ende auf einer Lagerplatte und Mörtel, etwa auf einer Wand: "
        "für die Auflagerkraft"):
        (
            "[Träger:Un] poggia con la sua estremità su [Lagerplatte:un] e [Mörtel:sg], ad esempio"
            " su [Wand:un]: per [Auflagerkraft:il]"),
    "Eine Kraft quer zum Träger.": "Una forza perpendicolare [Träger:al].",
    "Fläche der Lagerplatte": "Area [Lagerplatte:del]",
    "Höhe des Betons unter der Lagerplatte": "Altezza [Beton:del] sotto [Lagerplatte:il]",
    "Je dicker, desto breiter drückt sie neben dem Steg":
        "Più è spessa, più preme in larghezza accanto [Steg:al]",
    "Kraft längs des Trägers": "Forza lungo [Träger:il]",
    "Kraft längs gegen Reibung": "Forza longitudinale contro attrito",
    "Lagerplatte|stahl": "[Lagerplatte:Sg]",
    "Länge der Lagerplatte, längs des Trägers": "Lunghezza [Lagerplatte:del], lungo [Träger:il]",
    "Länge, auf der sie drückt: der Träger verdreht sich und drückt vorn mehr":
        "Lunghezza su cui preme: [Träger:il] ruota e preme di più davanti",
    "Längs des Trägers": "Lungo [Träger:il]",
    "Längs des Trägers, etwa die Dicke der Wand":
        "Lungo [Träger:il], ad esempio lo spessore [Wand:del]",
    "Ohne Druck gibt es keine Reibung.": "Senza pressione non c’è attrito.",
    "Quer zum Träger": "Perpendicolare [Träger:al]",
    "Reibbeiwert zwischen Lagerplatte und Mörtel":
        "Coefficiente d’attrito tra [Lagerplatte:il] e [Mörtel:il]",
    "Reibung unter der Lagerplatte, mit der Auflagerkraft dieser Kombination":
        "Attrito sotto [Lagerplatte:il], con [Auflagerkraft:il] di questa combinazione",
    "Steg über dem Auflager": "[Steg:Sg] sopra [Auflager:il]",
    "Tiefe des Betons": "Profondità [Beton:del]",
    "Tiefe des Betons, längs des Trägers": "Profondità [Beton:del], lungo [Träger:il]",
    (
        "Wie der Träger an der Lagerplatte hält, etwa mit zwei Nähten. Auch eine Kraft längs muss "
        "dort durch."):
        (
            "Come [Träger:il] è fissata [Lagerplatte:al], ad esempio con due [Naht:pl]. Anche una "
            "forza longitudinale deve passare di lì."),
    "Wie weit der Träger hinter der Lagerplatte weitergeht":
        "Di quanto [Träger:il] prosegue dietro [Lagerplatte:il]",
    "der Steg fliesst": "[Steg:il] snerva",
    "der Steg weicht aus": "[Steg:il] sbanda",
    (
        "die Kraft längs des Trägers. Sie hält nur die Reibung, mit der Auflagerkraft derselben "
        "Kombination"):
        (
            "la forza lungo [Träger:il]. La trattiene solo l’attrito, con [Auflagerkraft:il] della"
            " stessa combinazione"),
    "ein I-Profil, ohne Rippen über dem Auflager":
        "un profilo a I, senza [Steife:pl] sopra [Auflager:il]",
    "je Kombination die Bemessungswerte am Auflager":
        "per ogni combinazione, i [Bemessungswert:pl] [Auflager:al]",
    (
        "{traeger} auf einer Lagerplatte {l_p:.0f} × {b_p:.0f} × {t:.0f} mm, auf {t_m:.0f} mm "
        "Mörtel. V ist die Auflagerkraft, nach unten positiv; N wirkt längs des Trägers."):
        (
            "{traeger} su [Lagerplatte:un] {l_p:.0f} × {b_p:.0f} × {t:.0f} mm, su {t_m:.0f} mm di "
            "[Mörtel:sg]. V è [Auflagerkraft:il], positiva verso il basso; N agisce lungo "
            "[Träger:il]."),
    "Abstand der Lagerplatte vom vorderen Rand des Betons":
        "Distanza tra [Lagerplatte:il] e [Rand:il] anteriore [Beton:del]",
    "Am Ende des Trägers gilt ein Teil: halb am Rand, ganz ab seiner halben Höhe":
        (
            "All’estremità [Träger:del] vale una parte: metà [Rand:al], tutto da metà della sua "
            "altezza"),
    "Bis zum Ende des Trägers; 0, wo er mit der Platte aufhört":
        "Fino all’estremità [Träger:del]; 0 dove finisce con [Lagerplatte:il]",
    "Breite, auf der die Platte drückt": "Larghezza su cui preme [Lagerplatte:il]",
    (
        "Der Beton selbst: die Last neben der Mitte der Wand, die Bewehrung gegen den Querzug und "
        "das Abplatzen der Kante vor der Platte."):
        (
            "[Beton:Il] stesso: [Last:il] accanto al centro [Wand:del], [Bewehrung:il] contro lo "
            "spacco e il distacco [Rand:del] davanti [Lagerplatte:al]."),
    "Der Träger hebt ab: das braucht Anker im Beton, und die sind hier nicht geprüft.":
        (
            "[Träger:Il] si solleva: servono [Ankerschraube:pl] [Beton:nel], e qui non sono "
            "verificati."),
    "Quer zum Träger, die Platte in der Mitte":
        "Perpendicolare [Träger:al], [Lagerplatte:il] al centro",
    "Randabstand": "Distanza [Rand:dal]",
    "So weit neben dem Flansch drückt die Platte allein, elastisch":
        "Fin qui accanto [Flansch:al] [Lagerplatte:il] preme da sola, elastica",
    "So weit neben dem Steg drücken Flansch und Platte zusammen, elastisch":
        "Fin qui accanto [Steg:al] [Flansch:il] e [Lagerplatte:il] premono insieme, elastiche",
    "Tiefe des Betons, in dessen Mitte die Platte liegt":
        "Profondità [Beton:del] al centro del quale si trova [Lagerplatte:il]",
    "Vom vorderen Rand des Betons bis zur Platte":
        "[Rand:Dal] anteriore [Beton:del] fino [Lagerplatte:al]",
    "Was die Fläche trägt, die unter der Platte drückt":
        "Quanto porta l’area che preme sotto [Lagerplatte:il]",
    (
        "der Träger verdreht sich und drückt vorn mehr als hinten. Gerechnet ist mit den vorderen "
        "zwei Dritteln"):
        "[Träger:il] ruota e preme di più davanti che dietro. Si conta con i due terzi anteriori",
    "die Auflagerkraft, nach unten positiv. Hebt der Träger ab, braucht es Anker im Beton":
        (
            "[Auflagerkraft:il], positiva verso il basso. Se [Träger:il] si solleva, servono "
            "[Ankerschraube:pl] [Beton:nel]"),
    (
        "er leitet die Auflagerkraft ein. Reicht er nicht, hilft eine längere Platte oder ein "
        "Träger mit dickerem Steg"):
        (
            "introduce [Auflagerkraft:il]. Se non basta, aiuta una [Lagerplatte:sg] più lunga o "
            "[Träger:un] con [Steg:sg] più spessa"),
    (
        "geht der Träger hinter der Platte weiter, trägt sein Steg mehr: am Ende weicht er früher "
        "aus"):
        (
            "se [Träger:il] prosegue dietro [Lagerplatte:il], la sua [Steg:sg] porta di più: "
            "all’estremità sbanda prima"),
    (
        "liegt die Platte nahe an der Kante, trägt der Beton unter ihr kaum mehr als f_cd, und die"
        " Kante kann abplatzen"):
        (
            "se [Lagerplatte:il] è vicina [Rand:al], [Beton:il] sotto di essa porta poco più di "
            "f_cd, e [Rand:il] può staccarsi"),
    (
        "liegt die Platte quer zum Träger nicht in der Mitte, zählt für B der doppelte Abstand von"
        " ihrer Achse zum näheren Rand"):
        (
            "se [Lagerplatte:il] non è al centro perpendicolarmente [Träger:al], per B vale il "
            "doppio della distanza dal suo [Achse:sg] [Rand:al] più vicino"),
    (
        "neben dem Steg biegen sich Flansch und Platte weg: je dicker die Platte, desto breiter "
        "drückt sie"):
        (
            "accanto [Steg:al] [Flansch:il] e [Lagerplatte:il] si piegano via: più "
            "[Lagerplatte:il] è spessa, più preme in larghezza"),
    "Abstand der Last": "Distanza [Last:del]",
    "Abstand der Last von der Stütze": "Distanza tra [Last:il] e [Stütze:il]",
    "Auskragung": "Sporgenza",
    "Bis zu diesen Stäben, nicht bis zu den Bügeln":
        "Fino a queste barre, non fino alle [Bügel:pl]",
    "Breite der Konsole": "Larghezza [Konsole:del]",
    "Breite der Lagerplatte, quer zur Konsole":
        "Larghezza [Lagerplatte:del], perpendicolare [Konsole:al]",
    (
        "Das Abplatzen der Ecke vor der Lagerplatte, und wo die Stäbe abgebogen sind, der Beton in"
        " der Biegung."):
        (
            "Il distacco dell’angolo davanti [Lagerplatte:al] e, dove le barre sono piegate, "
            "[Beton:il] all’interno della piega."),
    "Das Zugband liegt oben und hat mässigen Verbund.":
        "[Zugband:Il] sta in alto e ha un’[Verbund:sg] discreta.",
    "Dicke der Stütze": "Spessore [Stütze:del]",
    "Dicke der Stütze, in der Richtung der Konsole":
        "Spessore [Stütze:del], nella direzione [Konsole:del]",
    "Die Konsole ist schmaler als die Lagerplatte: b muss mindestens {ab:.0f} mm sein.":
        "[Konsole:Il] è più stretta [Lagerplatte:del]: b dev’essere almeno {ab:.0f} mm.",
    "Die Lagerplatte reicht in die Stütze: a_c muss mindestens {ab:.0f} mm sein.":
        "[Lagerplatte:Il] entra nel [Stütze:sg]: a_c dev’essere almeno {ab:.0f} mm.",
    "Die Lagerplatte steht vorn über die Konsole vor: l_K muss mindestens {ab:.0f} mm sein.":
        (
            "[Lagerplatte:Il] sporge oltre il davanti [Konsole:del]: l_K dev’essere almeno "
            "{ab:.0f} mm."),
    "Die Last geht in einer schrägen Strebe nach unten in die Stütze, oben hält sie das Zugband.":
        (
            "[Last:Il] scende nel [Stütze:sg] lungo un [Druckstrebe:sg] inclinato; in alto lo "
            "trattiene [Zugband:il]."),
    "Die Rissbreite. Wie die Last auf die Lagerplatte kommt, und eine Kraft quer zur Konsole.":
        (
            "[Rissbreite:Il]. Come [Last:il] arriva sulla [Lagerplatte:sg], e una forza "
            "perpendicolare [Konsole:al]."),
    (
        "Die Strebe liegt flacher als 45°: das ist ein Kragarm, mit Biegung und Querkraft zu "
        "rechnen."):
        (
            "[Druckstrebe:Il] è più piatto di 45°: è [Kragarm:un], da dimensionare a [Biegung:sg] "
            "e [Querkraft:sg]."),
    "Die Stäbe des Zugbands haben nebeneinander keinen Platz: b muss mehr als {ab:.0f} mm sein.":
        "Le barre [Zugband:del] non ci stanno affiancate: b dev’essere più di {ab:.0f} mm.",
    (
        "Die Stäbe des Zugbands liegen dicht: zwischen ihnen sind {ist:.0f} mm frei, es sollen "
        "mindestens {ab:.0f} mm sein ({stelle})."):
        (
            "Le barre [Zugband:del] sono fitte: tra loro ci sono {ist:.0f} mm liberi, dovrebbero "
            "essere almeno {ab:.0f} mm ({stelle})."),
    "Die Stäbe stehen hinten aus der Stütze: l_S darf höchstens {bis:.0f} mm sein.":
        "Le barre escono dietro [Stütze:il]: l_S può essere al massimo {bis:.0f} mm.",
    "Die Stütze ist mindestens so breit": "[Stütze:Il] è largo almeno altrettanto",
    (
        "Die Stütze: ihr Moment aus der Last neben ihrer Achse, die Umlenkung des Zugbands in ihr "
        "und ihre Bügel."):
        (
            "[Stütze:Il]: il suo [Moment:sg] dovuto [Last:al] accanto al suo [Achse:sg], la "
            "deviazione [Zugband:del] al suo interno e le sue [Bügel:pl]."),
    (
        "Die liegenden Bügel, welche die Strebe zusammenhalten: üblich ist zusammen mindestens ein"
        " Viertel des Zugbands, über die Höhe unter ihm verteilt."):
        (
            "Le [Bügel:pl] orizzontali che tengono insieme [Druckstrebe:il]: d’uso è un totale di "
            "almeno un quarto [Zugband:del], distribuito sull’altezza sotto di esso."),
    "Druck gegen Widerstand der Strebe": "Compressione contro [Widerstand:sg] [Druckstrebe:del]",
    "Druck in der Strebe": "Compressione nel [Druckstrebe:sg]",
    "Durchmesser der Stäbe des Zugbands": "Diametro delle barre [Zugband:del]",
    (
        "Eine Konsole {l_K:.0f} mm vor der Stütze, {h:.0f} mm hoch und {b:.0f} mm breit. V ist die"
        " Last auf der Lagerplatte, nach unten positiv; N wirkt waagrecht an der Oberfläche der "
        "Konsole."):
        (
            "[Konsole:Un] che sporge {l_K:.0f} mm dal [Stütze:sg], alta {h:.0f} mm e larga {b:.0f}"
            " mm. V è [Last:il] sulla [Lagerplatte:sg], positivo verso il basso; N agisce in "
            "orizzontale sulla superficie [Konsole:del]."),
    "Eine Kraft längs ohne Last ist hier nicht geprüft.":
        "Una forza longitudinale senza [Last:sg] qui non è verificata.",
    "Gleich hoch wie an der Stütze, wo sie unten nicht abgeschrägt ist":
        "Alta come vicino [Stütze:al], dove sotto non è smussata",
    "Hebelarm der Last bis zur Mitte dieses Drucks":
        "[Hebelarm:Sg] [Last:del] fino al centro di questa pressione",
    "Höhe an der Stütze": "Altezza contro [Stütze:il]",
    "Höhe der Konsole an der Stütze": "Altezza [Konsole:del] contro [Stütze:il]",
    "Höhe der Konsole vorn": "Altezza [Konsole:del] davanti",
    "Höhe vom Zugband bis unten": "Altezza tra [Zugband:il] e il fondo",
    "Höhe vorn": "Altezza davanti",
    "Ihre Breite: im Knoten breitet sie sich 1 : 2 aus":
        "La sua larghezza: nel [Knoten:sg] si allarga 1 : 2",
    "In der Richtung der Konsole": "Nella direzione [Konsole:del]",
    "In einer Lage; eine liegende Schlaufe zählt als zwei":
        "In uno strato; un’ansa orizzontale conta per due",
    "Lagerplatte": "[Lagerplatte:Sg]",
    "Last gegen Widerstand": "[Last:Sg] contro [Widerstand:sg]",
    "Last und Lagerplatte": "[Last:Sg] e [Lagerplatte:sg]",
    "Länge der Lagerplatte, in der Richtung der Konsole":
        "Lunghezza [Lagerplatte:del], nella direzione [Konsole:del]",
    "Länge der Stäbe in der Stütze": "Lunghezza delle barre nel [Stütze:sg]",
    "Länge in der Stütze": "Lunghezza nel [Stütze:sg]",
    "N zählt in beiden Richtungen als Zug von der Stütze weg.":
        "N conta in entrambe le direzioni come una trazione che si allontana dal [Stütze:sg].",
    "Quer zur Konsole": "Perpendicolare [Konsole:al]",
    "Querschnitt des Zugbands": "Area [Zugband:del]",
    "Schräge Strebe": "[Druckstrebe:Sg] inclinato",
    "So breit drückt die Strebe unten in die Stütze":
        "Larghezza su cui [Druckstrebe:il] preme in basso nel [Stütze:sg]",
    "Stahlspannung im Zugband": "[Spannung:Sg] dell’acciaio nel [Zugband:sg]",
    "Stäbe des Zugbands": "Barre [Zugband:del]",
    "Verankerung des Zugbands": "[Verankerung:Sg] [Zugband:del]",
    "Vom inneren Rand der Lagerplatte bis zum Ende der Stäbe":
        "Dal [Rand:sg] interno [Lagerplatte:del] alla fine delle barre",
    "Von der Stütze bis zur Mitte der Lagerplatte": "Dal [Stütze:sg] al centro [Lagerplatte:del]",
    "Vorn": "Davanti",
    "Vorn ist die Konsole höher als an der Stütze: h_v darf höchstens {bis:.0f} mm sein.":
        (
            "[Konsole:Il] è più alta davanti che contro [Stütze:il]: h_v può essere al massimo "
            "{bis:.0f} mm."),
    (
        "Vorn ist die Konsole weniger als halb so hoch wie an der Stütze: die Strebe könnte unter "
        "der Lagerplatte unten austreten."):
        (
            "Davanti [Konsole:il] è alta meno della metà che contro [Stütze:il]: [Druckstrebe:il] "
            "potrebbe uscire in basso sotto [Lagerplatte:il]."),
    "Waagrecht ab der Konsole, ohne das abgebogene Stück":
        "In orizzontale [Konsole:dal], senza la parte piegata",
    "Was die Strebe trägt": "Quanto porta [Druckstrebe:il]",
    "Was die Stäbe halten": "Quanto trattengono le barre",
    "Wie weit die Konsole vor die Stütze steht": "Di quanto [Konsole:il] sporge dal [Stütze:sg]",
    "Winkel der Strebe gegen die Waagrechte": "Inclinazione [Druckstrebe:del] sull’orizzontale",
    "Zug im Zugband, dazu die Kraft längs": "Trazione nel [Zugband:sg], più la forza longitudinale",
    "Zug im Zugband, wie dort hergeleitet": "Trazione nel [Zugband:sg], come ricavata lì",
    "Zugband": "[Zugband:Sg]",
    (
        "bis zur Mitte der Lagerplatte. Verdreht sich der Träger darauf, steht die Last weiter "
        "vorn: dann den grösseren Abstand eingeben"):
        (
            "fino al centro [Lagerplatte:del]. Se [Träger:il] vi ruota sopra, [Last:il] sta più in"
            " avanti: inserire allora la distanza maggiore"),
    "darunter braucht es liegende Bügel, zusammen etwa ein Viertel des Zugbands":
        "sotto servono [Bügel:pl] orizzontali, in totale circa un quarto [Zugband:del]",
    "die Last, nach unten positiv": "[Last:il], positivo verso il basso",
    (
        "die Länge zählt ab der Konsole. Geht das Zugband auf der anderen Seite weiter, die ganze "
        "Dicke der Stütze eingeben"):
        (
            "la lunghezza conta [Konsole:dal]. Se [Zugband:il] prosegue dall’altra parte, inserire"
            " tutto lo spessore [Stütze:del]"),
    "in der Konsole": "nella [Konsole:sg]",
    "in der Stütze": "nel [Stütze:sg]",
    "je Kombination die Bemessungswerte auf der Lagerplatte":
        "per ogni combinazione i [Bemessungswert:pl] sulla [Lagerplatte:sg]",
    "je höher, desto steiler die Strebe und desto kleiner der Zug oben":
        "più è alta, più [Druckstrebe:il] è ripido e minore è la trazione in alto",
    (
        "mit Haken sind sie auf beiden Seiten abgebogen. Eine liegende Schlaufe biegt auch ab und "
        "zählt wie ein Haken"):
        (
            "con uncini sono piegate da entrambe le parti. Anche un’ansa orizzontale è piegata e "
            "conta come un uncino"),
    "oben in einer Lage. Eine liegende Schlaufe zählt als zwei Stäbe":
        "in alto in uno strato. Un’ansa orizzontale conta come due barre",
    "unten darf sie abgeschrägt sein; vorn bleibt sie mindestens halb so hoch":
        "sotto può essere smussata; davanti resta alta almeno la metà",
    "wie lang und breit das Lager drückt, etwa ein Elastomer":
        "su quale lunghezza e larghezza preme [Lager:il], per esempio un elastomero",
    "Festigkeit der Strebe: Bewehrung quert sie schief":
        "[Druckfestigkeit:Sg] nel [Druckstrebe:sg]: un’[Bewehrung:sg] lo attraversa in obliquo",
    "Überdeckung des Zugbands, oben, zur Seite und vorn":
        "[Betonüberdeckung:Sg] [Zugband:del], sopra, di lato e davanti",
    "Das Zugband liegt zu tief: die Konsole muss höher sein, oder die Überdeckung kleiner.":
        (
            "[Zugband:Il] è troppo basso: [Konsole:il] dev’essere più alta, o "
            "[Betonüberdeckung:il] più piccolo."),
    (
        "die Kraft waagrecht, aus Reibung am Lager, Temperatur und Schwinden. Wo man sie nicht "
        "kennt, rechnet man oft mit einem Fünftel der Last"):
        (
            "la forza orizzontale, da attrito [Lager:al], temperatura e [Schwinden:sg]. Dove non "
            "la si conosce, si prende spesso un quinto [Last:del]"),
    (
        "Eine kurze Konsole an einer Stütze, mit einer Last auf einer Lagerplatte: eine schräge "
        "Strebe und oben ein Zugband"):
        (
            "Una [Konsole:sg] corta su [Stütze:un], con [Last:un] su [Lagerplatte:un]: un "
            "[Druckstrebe:sg] inclinato e in alto [Zugband:un]"),
    (
        "eine Konsole ist kurz, wo die Last näher an der Stütze steht, als die Konsole hoch ist. "
        "Sonst ist sie ein Kragarm"):
        (
            "[Konsole:un] è corta dove [Last:il] sta più vicino [Stütze:al] dell’altezza "
            "[Konsole:del]. Altrimenti è [Kragarm:un]"),
    "Kurz": "Corta",
    "Druck an der Lagerplatte": "Pressione contro [Lagerplatte:il]",
    "Festigkeit an der Lagerplatte: das Zugband quert den Druck rechtwinklig":
        (
            "[Druckfestigkeit:Sg] contro [Lagerplatte:il]: [Zugband:il] attraversa la compressione"
            " in perpendicolare"),
    "Was der Beton an der Lagerplatte trägt": "Quanto porta [Beton:il] contro [Lagerplatte:il]",
    "Die Last hebt ab: das ist hier nicht geprüft.":
        "[Last:Il] si solleva: qui questo non è verificato.",
    "So hoch drückt sie am anderen Ende waagrecht":
        "Altezza su cui preme in orizzontale all’altra estremità",
    "Dicke der Strebe an der Lagerplatte, das Zugband in der Mitte des Knotens":
        (
            "Spessore [Druckstrebe:del] contro [Lagerplatte:il], con [Zugband:il] a metà "
            "[Knoten:del]"),
    "Zu niedrig oder zu schmal: die Strebe findet kein Gleichgewicht.":
        "Troppo basso o troppo stretto: [Druckstrebe:il] non trova [Gleichgewicht:sg].",
    "Abstand des Lagers": "Distanza [Lager:del]",
    "Achse zu Achse": "Da [Achse:sg] a [Achse:sg]",
    "Aufhängebewehrung": "[Bewehrung:Sg] di sospensione",
    "Aufhängung": "Sospensione",
    "Auflagerkraft gegen Widerstand der Bügel":
        "[Auflagerkraft:Sg] contro [Widerstand:sg] delle [Bügel:pl]",
    "Beton an Beton: Fugen, Anschlüsse, Konsolen und Auflager":
        "[Beton:Sg] su [Beton:sg]: giunti, collegamenti, [Konsole:pl] e [Auflager:pl]",
    "Bis zu seiner Achse; so nahe wie möglich": "Fino al suo [Achse:sg]; il più vicino possibile",
    "Breite des Trägers und der Nase": "Larghezza [Träger:del] e del dente",
    "Bügel der Aufhängung": "[Bügel:Pl] della sospensione",
    "Das Zugband endet in der Aufhängung: l_S muss mehr als {ab:.0f} mm sein.":
        "[Zugband:Il] finisce nella sospensione: l_S dev’essere più di {ab:.0f} mm.",
    "Das Zugband hat mässigen Verbund, die Stäbe unten im Träger guten.":
        "[Zugband:Il] ha un’[Verbund:sg] discreta, le barre in basso [Träger:nel] una buona.",
    "Das Zugband liegt zu hoch: die Nase muss höher sein, oder die Überdeckung kleiner.":
        (
            "[Zugband:Il] è troppo alto: il dente dev’essere più alto, o [Betonüberdeckung:il] più"
            " piccolo."),
    "Dazu": "Inoltre",
    (
        "Der Träger hinter der Aufhängung: Biegung und Querkraft, und ob seine Bügel eine Strebe "
        "unter 45° erlauben."):
        (
            "[Träger:Il] dietro la sospensione: [Biegung:sg] e [Querkraft:sg], e se le sue "
            "[Bügel:pl] permettono [Druckstrebe:un] a 45°."),
    "Der Träger ist schmaler als die Lagerplatte: b muss mindestens {ab:.0f} mm sein.":
        "[Träger:Il] è più stretta [Lagerplatte:del]: b dev’essere almeno {ab:.0f} mm.",
    "Der erste Bügel hat zu wenig Überdeckung: e_1 muss mindestens {ab:.0f} mm sein.":
        (
            "La prima [Bügel:sg] ha troppo poco [Betonüberdeckung:sg]: e_1 dev’essere almeno "
            "{ab:.0f} mm."),
    (
        "Die Auflagerkraft geht in einer schrägen Strebe nach oben zur Aufhängung, unten in der "
        "Nase hält sie das Zugband."):
        (
            "[Auflagerkraft:Il] sale alla sospensione lungo un [Druckstrebe:sg] inclinato; in "
            "basso nel dente lo trattiene [Zugband:il]."),
    (
        "Die Bügel der Aufhängung tragen die ganze Auflagerkraft; hinter ihnen steht die Strebe im"
        " Träger unter 45°."):
        (
            "Le [Bügel:pl] della sospensione portano tutta [Auflagerkraft:il]; dietro di esse "
            "[Druckstrebe:il] [Träger:nel] sta a 45°."),
    "Die Bügel haben hintereinander keinen Platz: s_h muss mehr als {ab:.0f} mm sein.":
        "Le [Bügel:pl] non ci stanno una dietro l’altra: s_h dev’essere più di {ab:.0f} mm.",
    "Die Lagerplatte steht über das Ende der Nase vor: l_N muss mindestens {ab:.0f} mm sein.":
        "[Lagerplatte:Il] sporge oltre la fine del dente: l_N dev’essere almeno {ab:.0f} mm.",
    "Die Nase ist so hoch wie der Träger: h muss unter {bis:.0f} mm sein.":
        "Il dente è alto come [Träger:il]: h dev’essere sotto {bis:.0f} mm.",
    (
        "Die liegenden Bügel in der Nase, welche die Strebe zusammenhalten: üblich ist zusammen "
        "mindestens ein Viertel des Zugbands."):
        (
            "Le [Bügel:pl] orizzontali nel dente che tengono insieme [Druckstrebe:il]: d’uso è un "
            "totale di almeno un quarto [Zugband:del]."),
    "Durchmesser der Bügel": "Diametro delle [Bügel:pl]",
    "Durchmesser der Stäbe unten im Träger": "Diametro delle barre in basso [Träger:nel]",
    (
        "Ein Träger liegt mit einer Nase auf, mit weniger Höhe als er selbst hat: Bügel hängen die"
        " Auflagerkraft dahinter auf"):
        (
            "[Träger:Un] poggia con un dente meno alto di essa: dietro, [Bügel:pl] sospendono "
            "[Auflagerkraft:il]"),
    (
        "Ein Träger von {h_T:.0f} mm Höhe liegt mit einer Nase auf, {h:.0f} mm hoch und {l:.0f} mm"
        " lang. V ist die Auflagerkraft, positiv, wenn er aufliegt; N wirkt waagrecht am Lager."):
        (
            "[Träger:Un] alta {h_T:.0f} mm poggia con un dente, alto {h:.0f} mm e lungo {l:.0f} "
            "mm. V è [Auflagerkraft:il], positiva se appoggia; N agisce in orizzontale [Lager:al]."),
    "Erster Bügel": "Prima [Bügel:sg]",
    "Hebelarm der Auflagerkraft bis zur Mitte der Aufhängung":
        "[Hebelarm:Sg] [Auflagerkraft:del] fino al centro della sospensione",
    "Höhe der Nase": "Altezza del dente",
    "Höhe vom Zugband bis zur Oberfläche": "Altezza tra [Zugband:il] e la superficie",
    "Im Träger": "[Träger:Nel]",
    "Jeder mit zwei Schenkeln, um die Stäbe oben und unten":
        "Ognuna con due bracci, attorno alle barre in alto e in basso",
    "Lager und Lagerplatte": "[Lager:Sg] e [Lagerplatte:sg]",
    "Länge der Nase": "Lunghezza del dente",
    "Länge im Träger": "Lunghezza [Träger:nel]",
    "N zählt in beiden Richtungen als Zug an der Nase.":
        "N conta in entrambe le direzioni come una trazione sul dente.",
    "Nase": "Dente",
    "Querschnitt der Bügel, je zwei Schenkel": "Area delle [Bügel:pl], due bracci ciascuna",
    "Querschnitt der Stäbe unten": "Area delle barre in basso",
    "Schnitt durch die Aufhängung": "[Schnitt:Sg] nella sospensione",
    "Stahlspannung in den Stäben unten": "[Spannung:Sg] dell’acciaio nelle barre in basso",
    "Stäbe unten": "Barre in basso",
    "Stäbe unten im Träger": "Barre in basso [Träger:nel]",
    "Stäbe unten im Träger, bis zur Stirne": "Barre in basso [Träger:nel], fino alla sua estremità",
    "Träger und Nase": "[Träger:Sg] e dente",
    "Unten, zur Seite und an den Enden, auch bei den Stäben unten im Träger":
        "Sotto, di lato e alle estremità, anche per le barre in basso [Träger:nel]",
    "Verankerung der Stäbe unten": "[Verankerung:Sg] delle barre in basso",
    "Von der Stirne bis hinter die Aufhängung": "Dall’estremità fin dietro la sospensione",
    "Was die Bügel aufhängen": "Quanto sospendono le [Bügel:pl]",
    "Was hinter der Aufhängung bleibt": "Quanto resta dietro la sospensione",
    "Welche": "Quali",
    "Wie die Bügel oben und unten verankert sind: sie umfassen dort Stäbe.":
        "Come le [Bügel:pl] sono ancorate in alto e in basso: lì abbracciano delle barre.",
    "Zug in den Stäben unten, die Strebe im Träger unter 45°":
        "Trazione nelle barre in basso, con [Druckstrebe:il] [Träger:nel] a 45°",
    "Zugband der Nase": "[Zugband:Sg] del dente",
    "bis zur Stirne ist wenig Platz: meist brauchen sie Haken oder liegende Schlaufen":
        "fino all’estremità c’è poco spazio: di solito servono uncini o anse orizzontali",
    "die Auflagerkraft, positiv, wenn der Träger aufliegt":
        "[Auflagerkraft:il], positiva se [Träger:il] appoggia",
    "die Bügel für die Querkraft des Trägers sind andere; sie beginnen dahinter":
        "le [Bügel:pl] per la [Querkraft:sg] [Träger:del] sono altre; cominciano dietro",
    "hinter dem Lager müssen die Stäbe noch Platz haben, um ihre Kraft abzugeben":
        "oltre [Lager:il] le barre devono avere ancora posto per cedere la loro forza",
    "im Träger": "[Träger:nel]",
    "in der Nase": "nel dente",
    "in der Nase braucht es dazu liegende Bügel, zusammen etwa ein Viertel des Zugbands":
        (
            "nel dente servono inoltre [Bügel:pl] orizzontali, in totale circa un quarto "
            "[Zugband:del]"),
    "je Kombination die Bemessungswerte am Lager":
        "per ogni combinazione i [Bemessungswert:pl] [Lager:al]",
    "sie gehen gerade weiter und müssen hinter den Bügeln noch lang genug sein":
        "proseguono diritte e devono essere ancora abbastanza lunghe dietro le [Bügel:pl]",
    (
        "so klein wie möglich: er dreht an der Nase. Verschiebt sich das Lager oder verdreht sich "
        "der Träger, den grösseren Abstand eingeben"):
        (
            "la più piccola possibile: fa ruotare il dente. Se [Lager:il] si sposta o [Träger:il] "
            "ruota, inserire la distanza maggiore"),
    "unten in der Nase, in einer Lage. Eine liegende Schlaufe zählt als zwei Stäbe":
        "in basso nel dente, in uno strato. Un’ansa orizzontale conta come due barre",
    "{n} Stäbe ⌀{D:.0f} haben nebeneinander keinen Platz: b muss mehr als {ab:.0f} mm sein.":
        "{n} barre ⌀{D:.0f} non ci stanno affiancate: b dev’essere più di {ab:.0f} mm.",
    (
        "{n} Stäbe ⌀{D:.0f} liegen dicht: zwischen ihnen sind {ist:.0f} mm frei, es sollen "
        "mindestens {ab:.0f} mm sein ({stelle})."):
        (
            "{n} barre ⌀{D:.0f} sono fitte: tra loro ci sono {ist:.0f} mm liberi, dovrebbero "
            "essere almeno {ab:.0f} mm ({stelle})."),
    "Überdeckung aller Stäbe": "[Betonüberdeckung:Sg] di tutte le barre",
    "Ab der Ausklinkung, unter den Bügeln durch": "[Ausklinkung:Dal], passando sotto le [Bügel:pl]",
    "Abstand der Bügel": "Distanza delle [Bügel:pl]",
    "Abstand der Bügel unter sich": "Distanza delle [Bügel:pl] tra loro",
    "Abstand des Lagers von der Ausklinkung": "Distanza tra [Lager:il] e [Ausklinkung:il]",
    "Abstand des ersten Bügels von der Ausklinkung":
        "Distanza tra la prima [Bügel:sg] e [Ausklinkung:il]",
    "Die Lagerplatte reicht in die Ausklinkung: a_c muss mindestens {ab:.0f} mm sein.":
        "[Lagerplatte:Il] supera [Ausklinkung:il]: a_c dev’essere almeno {ab:.0f} mm.",
    "Höhe des Trägers hinter der Ausklinkung": "Altezza [Träger:del] dietro [Ausklinkung:il]",
    "Länge der Stäbe im Träger, ab der Ausklinkung":
        "Lunghezza delle barre [Träger:nel], [Ausklinkung:dal]",
    "Nur die, welche bis zur Ausklinkung reichen": "Solo quelle che arrivano [Ausklinkung:al]",
    "Von der Ausklinkung bis zum Ende des Trägers": "[Ausklinkung:Dal] alla fine [Träger:del]",
    "Von der Ausklinkung bis zur Mitte der Aufhängung":
        "[Ausklinkung:Dal] al centro della sospensione",
    "Von der Ausklinkung bis zur Mitte der Lagerplatte":
        "[Ausklinkung:Dal] al centro [Lagerplatte:del]",
    "Was über der Ausklinkung bleibt": "Quanto resta sopra [Ausklinkung:il]",
    (
        "dicht an der Ausklinkung und dicht beieinander: liegt ihre Mitte weiter hinten, wächst "
        "der Zug in der Nase"):
        (
            "vicino [Ausklinkung:al] e fitte: se il loro centro sta più indietro, cresce la "
            "trazione nel dente"),
    "die Stäbe unten im Träger, die bis zur Ausklinkung reichen":
        "le barre in basso [Träger:nel] che arrivano [Ausklinkung:al]",
    (
        "gleich hinter der Ausklinkung tragen sie die ganze Auflagerkraft vom unteren Rand des "
        "Trägers nach oben"):
        (
            "subito dietro [Ausklinkung:il] portano tutta [Auflagerkraft:il] tra l’alto e il basso"
            " [Träger:del]"),
    (
        "was am Ende über der Ausklinkung vom Träger bleibt. Je höher sie ist, desto kleiner der "
        "Zug in ihr"):
        (
            "quanto resta [Träger:del] alla fine, sopra [Ausklinkung:il]. Più è alto, minore è la "
            "trazione al suo interno"),
    (
        "Die Rissbreite in der Ecke der Ausklinkung. Schräge Stäbe dort helfen, zählen hier aber "
        "nicht."):
        "[Rissbreite:Il] nell’intaglio. Barre inclinate lì aiutano, ma qui non contano.",
    (
        "Das Abplatzen der Ecke hinter der Lagerplatte, das Lager selbst und eine Kraft quer zum "
        "Träger."):
        (
            "Il distacco del [Beton:sg] oltre [Lagerplatte:il], [Lager:il] stesso e una forza "
            "perpendicolare [Träger:al]."),
    "Abstand der Bolzen nebeneinander": "Distanza tra i pioli affiancati",
    "Abstand der Querkraft": "Distanza [Querkraft:del]",
    "Abstand der Querkraft von der Platte": "Distanza tra [Querkraft:il] e [Ankerplatte:il]",
    "Alle Bolzen teilen sich die Querkraft gleich; Reibung zählt nicht.":
        "Tutti i pioli si dividono in parti uguali [Querkraft:il]; l’attrito non conta.",
    "Am Blech, auf der Seite, auf der die Bolzen mehr ziehen.":
        "Presso [Blech:il], dal lato dove i pioli tirano di più.",
    "Am Ende des Blechs, auf der gedrückten Seite.":
        "All’estremità [Blech:del], dal lato compresso.",
    "am Kopf eines Bolzens": "alla testa di un piolo",
    "Ansicht von vorn": "Prospetto frontale",
    (
        "Auf der einen Seite ziehen die Bolzen, auf der anderen drückt die Platte am Ende des "
        "Blechs mit f_cd auf den Beton."):
        (
            "Da un lato i pioli tirano; dall’altro [Ankerplatte:il] preme [Beton:sul] con f_cd "
            "all’estremità [Blech:del]."),
    "Ausbruch des Betons": "Distacco [Beton:del]",
    "Ausbruch nach hinten": "Distacco verso il retro",
    "Aus dem Datenblatt": "Dalla scheda tecnica",
    "Beides zusammen gegen eins": "Entrambi insieme contro uno",
    "Beide zusammen, als Teil der Last, die der Beton trägt":
        "Entrambi insieme, come parte [Last:del] che [Beton:il] sopporta",
    "Beiwert für die Richtung von V zur Kante":
        "Coefficiente per la direzione di V rispetto [Rand:al]",
    "Beiwert für dünnen Beton": "Coefficiente per [Beton:un] sottile",
    "Beiwert für einen nahen Rand": "Coefficiente per [Rand:un] vicino",
    "Beiwert für einen zweiten nahen Rand": "Coefficiente per un secondo [Rand:sg] vicino",
    "Beiwert für kurze Bolzen in dichter Bewehrung":
        "Coefficiente per pioli corti in [Bewehrung:un] fitta",
    "Beiwert, weil eine Reihe mehr zieht als die andere":
        "Coefficiente, perché una fila tira più dell’altra",
    "Beton auf Schub": "[Beton:Sg] [Schub:al]",
    "Beton auf Zug": "[Beton:Sg] a trazione",
    "Beton auf Zug und Schub": "[Beton:Sg] a trazione e [Schub:al]",
    "Beton um die Platte": "[Beton:Sg] attorno [Ankerplatte:al]",
    "Biegung der Ankerplatte": "[Biegung:Sg] [Ankerplatte:del]",
    "Bis der Beton mit den Bolzen ausbricht": "Finché [Beton:il] si stacca con i pioli",
    "Bis der Kopf durch den Beton zieht": "Finché la testa si sfila attraverso [Beton:il]",
    "Bis die Bolzen den Beton nach hinten ausbrechen":
        "Finché i pioli staccano [Beton:il] verso il retro",
    "Bis die Kante des Betons ausbricht": "Finché [Rand:il] [Beton:del] si stacca",
    "Bis dorthin, wo sie angreift, etwa bis zu den Schrauben":
        "Fin dove agisce, per esempio fino [Schraube:ai]",
    "Bolzen nebeneinander": "Pioli affiancati",
    "Breite, auf der die Platte den Zug der Bolzen zum Blech trägt":
        "Larghezza sulla quale [Ankerplatte:il] porta la trazione dei pioli [Blech:al]",
    "Breite der Ankerplatte": "Larghezza [Ankerplatte:del]",
    "Breite des Streifens, der drückt": "Larghezza della striscia che preme",
    "bündig mit der Oberfläche des Betons, einbetoniert":
        "a filo della superficie [Beton:del], annegata nel getto",
    "Das Blech ist höher als die Ankerplatte: h_P muss mindestens {ab:.0f} mm sein.":
        "[Blech:Il] è più alta [Ankerplatte:del]: h_P deve essere almeno {ab:.0f} mm.",
    (
        "Das Spalten des Betons. Bügel dicht neben den Bolzen helfen gegen alles, was ausbricht; "
        "sie zählen hier nicht."):
        (
            "Lo spacco [Beton:del]. Delle [Bügel:pl] vicinissime ai pioli aiutano contro tutto ciò"
            " che si stacca; qui non contano."),
    "Der Anschluss am Blech selbst, etwa seine Schrauben: das sagt ein Fahnenblech.":
        (
            "Il collegamento [Blech:al] stessa, per esempio i suoi [Schraube:pl]: lo dice "
            "[Fahnenblech:un]."),
    "Der Ausbruch der Kante vor einem Bolzen allein, in N und mm":
        "Il distacco [Rand:del] davanti a un solo piolo, in N e mm",
    "Der Beton um die Bolzen bleibt ungerissen.":
        "[Beton:Il] attorno ai pioli resta non fessurato.",
    "Der Druck hat unter der Platte keinen Platz: sie muss höher oder dicker sein.":
        "La compressione non ha posto sotto [Ankerplatte:il]: deve essere più alta o più spessa.",
    "Der Druck in ihm": "La compressione in essa",
    "Der Kegel eines Bolzens allein, in N und mm": "Il cono di un solo piolo, in N e mm",
    "Der Kopf ist nicht breiter als der Schaft: d_K muss mehr als {ab:.0f} mm sein.":
        "La testa non è più larga del gambo: d_K deve superare {ab:.0f} mm.",
    "Der Zug im Beton ist nicht geprüft: ein Rand ist zu nahe.":
        "La trazione [Beton:nel] non è verificata: [Rand:un] è troppo vicino.",
    "Dicke der Ankerplatte": "Spessore [Ankerplatte:del]",
    "Dicke des Betons": "Spessore [Beton:del]",
    "Dicke des Betons hinter der Platte": "Spessore [Beton:del] dietro [Ankerplatte:il]",
    (
        "Die Bolzen liegen neben dem Ende des Blechs, dort hält die Platte sie nicht: h_B muss "
        "mehr als {ab:.0f} mm sein."):
        (
            "I pioli sono oltre l’estremità [Blech:del], dove [Ankerplatte:il] non li tiene: h_B "
            "deve superare {ab:.0f} mm."),
    "Die Bolzen reichen durch den Beton: d_W muss mehr als {ab:.0f} mm sein.":
        "I pioli attraversano [Beton:il]: d_W deve superare {ab:.0f} mm.",
    "Die Bolzen sind zu kurz: h muss mindestens {ab:.0f} mm sein ({stelle}).":
        "I pioli sono troppo corti: h deve essere almeno {ab:.0f} mm ({stelle}).",
    "Die Bolzen sitzen hinter dem Blech: g muss grösser sein.":
        "I pioli stanno dietro [Blech:il]: g deve essere più grande.",
    "Die Bolzen stehen dicht: {zeichen} soll mindestens {ab:.0f} mm sein ({stelle}).":
        "I pioli sono fitti: {zeichen} dovrebbe essere almeno {ab:.0f} mm ({stelle}).",
    "Die Bolzen stehen seitlich über die Platte vor: b_P muss mindestens {ab:.0f} mm sein.":
        "I pioli sporgono di lato [Ankerplatte:dal]: b_P deve essere almeno {ab:.0f} mm.",
    "Die Fläche aller zusammen, bis zu den Rändern des Betons":
        "L’area di tutti insieme, fino [Rand:ai] [Beton:del]",
    "Die Köpfe stossen aneinander: g und p müssen mehr als {ab:.0f} mm sein.":
        "Le teste si toccano: g e p devono superare {ab:.0f} mm.",
    "Die Platte drückt: die Bolzen ziehen nicht.": "[Ankerplatte:Il] preme: i pioli non tirano.",
    "Die Platte drückt mit der ganzen Normalkraft":
        "[Ankerplatte:Il] preme con l’intero [Normalkraft:sg]",
    "die Querkraft längs der Platte, nach unten positiv":
        "[Querkraft:il] lungo [Ankerplatte:il], positiva verso il basso",
    "Die Streckgrenze der Bolzen ist grösser als ihre Zugfestigkeit.":
        "[Fliessgrenze:Il] dei pioli è maggiore della loro [Zugfestigkeit:sg].",
    "Die Wand oder Stütze: wie sie V, N und das Moment weiterträgt, und ihre Bewehrung.":
        "[Wand:Il] o [Stütze:il]: come trasmette V, N e [Moment:il], e la sua [Bewehrung:sg].",
    "Dorthin drückt eine Querkraft nach unten": "È là che spinge [Querkraft:un] verso il basso",
    "Druck unter der Ankerplatte": "Compressione sotto [Ankerplatte:il]",
    "Durch die Bolzen kann ein Riss im Beton gehen.":
        "[Riss:Un] [Beton:nel] può passare per i pioli.",
    "Durchmesser des Kopfs": "Diametro della testa",
    "Durchmesser und Höhe aus dem Datenblatt": "diametro e altezza dalla scheda tecnica",
    "Eine Kraft quer zum Blech und ein Moment aus dem Träger.":
        "Una forza perpendicolare [Blech:al] e [Moment:un] [Träger:dal].",
    (
        "Eine Platte mit Kopfbolzen, bündig in die Wand einbetoniert, daran ein geschweisstes "
        "Blech: für Querkraft und Zug"):
        (
            "[Ankerplatte:Un] con pioli con testa, annegata a filo [Wand:nel], con [Blech:un] "
            "saldata sopra: per [Querkraft:il] e la trazione"),
    (
        "Ein Rand ist näher als die halbe Tiefe der Bolzen: ihre Köpfe können den Beton dort zur "
        "Seite sprengen ({stelle}), und das ist hier nicht geprüft."):
        (
            "[Rand:Un] è più vicino di metà della profondità dei pioli: lì le loro teste possono "
            "far scoppiare [Beton:il] di lato ({stelle}), e qui questo non è verificato."),
    (
        "ein Riss durch die Bolzen nimmt dem Beton rund ein Drittel. Ungerissen gilt nur, wo er "
        "immer gedrückt ist"):
        (
            "[Riss:un] attraverso i pioli toglie circa un terzo [Beton:al]. Non fessurato vale "
            "solo dove è sempre compresso"),
    "Etwa die Dicke der Wand": "Per esempio lo spessore [Wand:del]",
    (
        "für den Beton nennt keine Norm des SIA eine Formel. Gerechnet ist nach der SN EN 1992-4, "
        "aus zweiter Hand"):
        (
            "per [Beton:il] nessuna [Norm:sg] SIA dà una formula. Si segue la SN EN 1992-4, di "
            "seconda mano"),
    "Gerissen": "Fessurato",
    "Hochzahl zum Durchmesser": "Esponente del diametro",
    "Hochzahl zur Länge": "Esponente della lunghezza",
    "Höhe der Ankerplatte": "Altezza [Ankerplatte:del]",
    "Höhe des Blechs, längs der Platte": "Altezza [Blech:del], lungo [Ankerplatte:il]",
    "Höhe des Kopfs": "Altezza della testa",
    "Im Schaft eines Bolzens.": "Nel gambo di un piolo.",
    "Im Zweifel: der Beton kann dort, wo die Bolzen sitzen, einen Riss haben":
        "Nel dubbio: [Beton:il] può avere [Riss:un] dove stanno i pioli",
    "je Kombination die Bemessungswerte am Blech":
        "per ogni combinazione, [Bemessungswert:i] [Blech:sul]",
    "Je mit dem Knappsten aus den zwei Nachweisen davor.":
        "Ciascuno con il caso più critico delle due [Nachweis:pl] precedenti.",
    "je weiter vor der Platte sie angreift, desto mehr ziehen die oberen Bolzen":
        "più agisce lontano davanti [Ankerplatte:al], più tirano i pioli in alto",
    "Kante, zu der die Querkraft drückt": "[Rand:sg] verso il quale spinge [Querkraft:il]",
    "Kopf ⌀": "Testa ⌀",
    "Kopfbolzen": "Pioli con testa",
    "Kopfhöhe": "Altezza della testa",
    "Kraft je Bolzen gegen Widerstand": "Forza per piolo contro [Widerstand:sg]",
    "Mindestens 350 N/mm² ist üblich": "Almeno 350 N/mm² è usuale",
    "Mindestens 450 N/mm² ist üblich": "Almeno 450 N/mm² è usuale",
    "Moment in der Platte am Blech, aus den Bolzen einer Seite":
        "[Moment:Sg] [Ankerplatte:nel] presso [Blech:il], dai pioli di un lato",
    "Nur, wo der Beton in jedem Zustand gedrückt bleibt":
        "Solo dove [Beton:il] resta compresso in ogni stato",
    "Oben und unten je eine Reihe": "Una fila in alto e una in basso",
    "Ohne Querkraft zählt nur der Zug.": "Senza [Querkraft:sg] conta solo la trazione.",
    "Querschnitt eines Bolzens": "[Querschnitt:Sg] di un piolo",
    "Rand oben": "[Rand:Sg] in alto",
    "Rand unten": "[Rand:Sg] in basso",
    "Schaft ⌀": "Gambo ⌀",
    "Schnitt längs des Blechs": "[Schnitt:Sg] lungo [Blech:il]",
    "Schub im Beton, ausgenützt": "[Schub:Sg] [Beton:nel], sfruttato",
    "Schub je Bolzen, auf alle verteilt": "[Schub:Sg] per piolo, distribuito su tutti",
    "Seine Fläche an der Oberfläche": "La sua area in superficie",
    "Seine Fläche in der Kante, bis zu den Rändern des Betons":
        "La sua area [Rand:al], fino alle estremità [Beton:del]",
    "seitliche Kante": "[Rand:sg] laterale",
    (
        "sie bringt den Zug der Bolzen zum Blech und drückt an dessen Ende auf den Beton: beides "
        "will eine dicke Platte"):
        (
            "porta la trazione dei pioli [Blech:al] e preme [Beton:sul] alla sua estremità: "
            "entrambe le cose chiedono [Ankerplatte:un] spessa"),
    "Sie ist weiter weg als 10 · h_ef und 60 · d und zählt nicht ({stelle}).":
        "È più lontano di 10 · h_ef e 60 · d e non conta ({stelle}).",
    "So hoch darf der gedrückte Streifen sein, um die Last herum":
        "Altezza che può avere la striscia compressa, attorno [Last:al]",
    "So hoch darf er höchstens sein: bis zur Mitte der Platte":
        "Altezza massima: fino a metà [Ankerplatte:del]",
    "So weit neben dem Blech drückt die Platte noch, elastisch":
        "Fin dove [Ankerplatte:il] preme ancora accanto [Blech:al], elasticamente",
    "Stahl der Kopfbolzen": "Acciaio dei pioli con testa",
    "Streckgrenze der Bolzen": "[Fliessgrenze:Sg] dei pioli",
    "Tiefe der Bolzen, bis unter den Kopf": "Profondità dei pioli, fin sotto la testa",
    "Ungerissen": "Non fessurato",
    "Unter der Platte drückt nichts.": "Niente preme sotto [Ankerplatte:il].",
    "V greift neben der Platte an und dreht an ihr":
        "V agisce accanto [Ankerplatte:al] e la fa ruotare",
    "Von den äussersten Bolzen zum seitlichen Rand des Betons":
        "Dai pioli più esterni [Rand:al] laterale [Beton:del]",
    "Von den gezogenen Bolzen bis zum äusseren Ende des Drucks":
        "Dai pioli tesi fino alla fine della compressione, verso l’esterno",
    "Von den oberen Bolzen zum oberen Rand des Betons":
        "Dai pioli in alto [Rand:al] superiore [Beton:del]",
    "Von den unteren Bolzen zum unteren Rand des Betons":
        "Dai pioli in basso [Rand:al] inferiore [Beton:del]",
    "Von der Achse der Bolzen; wo es keinen gibt, eine grosse Zahl":
        "[Achse:Dal] dei pioli; dove non c’è, un numero grande",
    "Von der Mitte der Platte bis zum äusseren Ende des Drucks":
        "Dalla metà [Ankerplatte:del] fino alla fine della compressione, verso l’esterno",
    "vor einem Bolzen": "davanti a un piolo",
    (
        "Was der Beton auf Zug und an seinen Kanten hält, folgt der SN EN 1992-4 aus zweiter Hand:"
        " die Norm selbst lag nicht vor."):
        (
            "Ciò che [Beton:il] tiene a trazione e ai suoi [Rand:pl] segue la SN EN 1992-4 di "
            "seconda mano: [Norm:il] stessa non era disponibile."),
    "Was der Beton dort trägt": "Quanto [Beton:il] vi sopporta",
    "Was der Beton vor einem Bolzen auf Schub trägt":
        "Quanto [Beton:il] davanti a un piolo sopporta [Schub:al]",
    "Was der Schaft auf Schub trägt": "Quanto il gambo sopporta [Schub:al]",
    "Was der Schaft auf Zug trägt": "Quanto il gambo sopporta a trazione",
    "Widerstandsbeiwert des Bolzens auf Zug": "[Widerstandsbeiwert:Sg] del piolo a trazione",
    "Wie hoch der gedrückte Streifen ist": "Altezza della striscia compressa",
    "Womit der Kopf auf den Beton drückt": "Area con cui la testa preme [Beton:sul]",
    "Zug der einen Reihe": "Trazione della sola fila tesa",
    "Zug der einen Reihe, wie unter «{nachweis}»": "Trazione della fila, come sotto «{nachweis}»",
    "Zug der stärker gezogenen Reihe: unter der Platte drückt nichts":
        "Trazione della fila più tesa: niente preme sotto [Ankerplatte:il]",
    "Zug im Beton, ausgenützt": "Trazione [Beton:nel], sfruttata",
    "Zug je Bolzen": "Trazione per piolo",
    "Zug und Schub zusammen, quadratisch": "Trazione e [Schub:sg] insieme, al quadrato",
    "Zug von der Wand weg positiv, auf der Höhe der Mitte der Platte":
        "trazione in allontanamento [Wand:dal] positiva, a metà altezza [Ankerplatte:del]",
    (
        "Eine Platte {h:.0f} × {b:.0f} × {t:.0f} mm mit zwei Reihen zu {n} Kopfbolzen ⌀{d:.0f}, "
        "daran ein Blech von {h_B:.0f} × {t_B:.0f} mm. V wirkt {e:.0f} mm vor der Platte, nach "
        "unten positiv; N zieht auf der Höhe ihrer Mitte."):
        (
            "[Ankerplatte:Un] di {h:.0f} × {b:.0f} × {t:.0f} mm con due serie di {n} pioli con "
            "testa ⌀{d:.0f}, e su di essa [Blech:un] di {h_B:.0f} × {t_B:.0f} mm. V agisce a "
            "{e:.0f} mm davanti [Ankerplatte:al], positivo verso il basso; N tira a metà altezza."),
    "Zum näheren Rand; die Rechnung nimmt ihn auf beiden Seiten an":
        "[Rand:Al] più vicino; [Nachweis:il] lo suppone su entrambi i lati",
    "Abstand der zwei Reihen": "Distanza tra le due serie",
    "Die Schweissung der Bolzen auf der Platte.":
        "Il modo in cui i pioli sono saldati [Ankerplatte:sul].",
    "Kopfbolzen nebeneinander, in jeder der zwei Reihen":
        "Pioli con testa affiancati, in ognuna delle due serie",
    "mit Kopf, auf die Rückseite geschweisst: zwei Reihen, in jeder gleich viele":
        "con testa, saldati sul retro: due serie, lo stesso numero in ognuna",
    (
        "nahe an einer Kante bricht der Beton viel früher aus. Weit weg heisst: über zehnmal so "
        "weit, wie die Bolzen tief sind"):
        (
            "vicino a [Rand:un] [Beton:il] si stacca molto prima. Lontano vuol dire: oltre il "
            "decuplo della profondità dei pioli"),
    (
        "sie zählt am meisten: der Beton bricht als Kegel aus, und doppelt so tief trägt er fast "
        "dreimal so viel"):
        (
            "conta più di tutto: [Beton:il] si stacca a cono, e a profondità doppia porta quasi il"
            " triplo"),
    (
        "steht senkrecht auf der Platte, in ihrer Mitte. Daran hängt der Träger, etwa mit "
        "Schrauben: die prüft ein Fahnenblech"):
        (
            "sta perpendicolare [Ankerplatte:sul], a metà. [Träger:Il] vi è appesa, per esempio "
            "con [Schraube:pl]: li controlla [Fahnenblech:un]"),
    "Zug beider Reihen zusammen": "Trazione delle due serie insieme",
    "Länge der Bolzen mit Kopf, nach dem Schweissen":
        "Lunghezza dei pioli con testa, dopo averli saldati",
    "Auf allen vier Seiten gleich; üblich sind mindestens 200 mm":
        "Uguale sui quattro lati; di solito almeno 200 mm",
    "Ausmitte der Last, bezogen auf die Höhe der Stütze":
        "[Ausmitte:Sg] [Last:del], riferita all’altezza [Stütze:del]",
    (
        "Bei rauer Schalung geht die untere Kraft in die Fundamentplatte: hier braucht es keine "
        "Ringe."):
        "Con facce scabre la forza inferiore va nella platea: qui non servono anelli.",
    "Biegung der Querwand": "[Biegung:Sg] della [Wand:sg] trasversale",
    "Breite der Stütze, quer zur Querkraft":
        "Larghezza [Stütze:del], perpendicolare [Querkraft:al]",
    "Breite des Köchers quer zur Querkraft, aussen":
        "Larghezza esterna [Köcher:del], perpendicolare [Querkraft:al]",
    "Das Durchstanzen der Fundamentplatte: bei glatter Schalung vom Fuss der Stütze aus.":
        "[Durchstanzen:Il] della platea: con facce lisce, a partire dal piede [Stütze:del].",
    (
        "Das Durchstanzen der Fundamentplatte: bei rauer Schalung vom Köcher aus. Und wie die "
        "Stäbe der Stütze ihren Zug über den Verguss an die senkrechten Stäbe des Köchers geben."):
        (
            "[Durchstanzen:Il] della platea: con facce scabre, a partire [Köcher:dal]. E come le "
            "barre [Stütze:del] trasmettono la loro trazione, attraverso la sigillatura, alle "
            "barre verticali [Köcher:del]."),
    "Der Beton der Stütze ist mindestens so fest wie der des Köchers.":
        "[Beton:Il] [Stütze:del] è resistente almeno quanto quello [Köcher:del].",
    "Der Köcher von oben": "[Köcher:Il] dall’alto",
    "Dicke der Wände des Köchers": "Spessore [Wand:dei] [Köcher:del]",
    (
        "Die Normalkraft geht ganz durch den Fuss der Stütze. Dass sie den Köcher niederdrückt, "
        "zählt bei seinen Stäben nicht."):
        (
            "Tutto [Normalkraft:il] passa per il piede [Stütze:del]. Che prema sul [Köcher:sg] non"
            " conta per le sue barre."),
    "Die Querwand ist zu dünn für so viele Ringe: der Beton findet kein Gleichgewicht.":
        (
            "La [Wand:sg] trasversale è troppo sottile per così tanti anelli: [Beton:il] non trova"
            " [Gleichgewicht:sg]."),
    "Die Ringe haben in einem Drittel der Tiefe keinen Platz: t muss mehr als {ab:.0f} mm sein.":
        "Gli anelli non trovano posto in un terzo della profondità: t deve superare {ab:.0f} mm.",
    (
        "Die Ringe liegen dicht: zwischen ihnen sind {ist:.0f} mm frei, es sollen mindestens "
        "{ab:.0f} mm sein ({stelle})."):
        (
            "Gli anelli sono fitti: tra loro restano liberi {ist:.0f} mm, dovrebbero essere almeno"
            " {ab:.0f} mm ({stelle})."),
    "Die Rissbreite, das Fundament und der Baugrund.":
        "[Rissbreite:Il], [Fundament:il] e [Baugrund:il].",
    (
        "Die Stütze selbst. Im Köcher ist ihre Querkraft viel grösser als darüber: so gross wie "
        "die Kraft, mit der sie unten gegen die Wand drückt."):
        (
            "[Stütze:Il] stesso. [Köcher:Nel] la sua [Querkraft:sg] è molto maggiore che sopra: "
            "grande quanto la forza con cui preme in basso contro [Wand:il]."),
    "Die Stütze zieht nach oben: wie der Verguss sie hält, ist hier nicht geprüft.":
        "[Stütze:Il] tira verso l’alto: come lo trattiene la sigillatura non è verificato qui.",
    (
        "Die Verankerung der Ringe und der senkrechten Stäbe, und wo Stäbe abgebogen sind, der "
        "Beton in der Biegung."):
        (
            "[Verankerung:Il] degli anelli e delle barre verticali e, dove le barre sono piegate, "
            "[Beton:il] nella piega."),
    "Die Wand ist zu dünn für ihre Stäbe: d_w muss mindestens {ab:.0f} mm sein.":
        "[Wand:Il] è troppo sottile per le sue barre: d_w deve essere almeno {ab:.0f} mm.",
    "Die Zeit vor dem Verguss, wenn die Stütze nur auf Keilen steht.":
        "Il periodo prima della sigillatura, quando [Stütze:il] sta solo su cunei.",
    "Druck der Stütze gegen den Köcher": "Pressione [Stütze:del] contro [Köcher:il]",
    "Druck negativ. Je weniger Druck, desto tiefer muss sie stecken":
        "compressione negativa. Meno compressione c’è, più deve essere infilato in profondità",
    "Druck unter dem Fuss der Stütze": "Pressione sotto il piede [Stütze:del]",
    "Durchmesser der Ringe": "Diametro degli anelli",
    "Durchmesser der senkrechten Stäbe": "Diametro delle barre verticali",
    "Ein Moment quer dazu zur gleichen Zeit.":
        "[Moment:Un] nell’altra direzione allo stesso tempo.",
    (
        "Eine Stütze {h:.0f} × {b:.0f} mm steckt {t:.0f} mm tief in einem Köcher mit glatten "
        "Flächen und Wänden von {d_w:.0f} mm. N, V und M gelten an seinem oberen Rand."):
        (
            "[Stütze:Un] di {h:.0f} × {b:.0f} mm è infilato per {t:.0f} mm in [Köcher:un] con "
            "facce lisce e [Wand:pl] di {d_w:.0f} mm. N, V e M valgono al suo [Rand:sg] superiore."),
    (
        "Eine Stütze {h:.0f} × {b:.0f} mm steckt {t:.0f} mm tief in einem Köcher mit rauen Flächen"
        " und Wänden von {d_w:.0f} mm. N, V und M gelten an seinem oberen Rand."):
        (
            "[Stütze:Un] di {h:.0f} × {b:.0f} mm è infilato per {t:.0f} mm in [Köcher:un] con "
            "facce scabre e [Wand:pl] di {d_w:.0f} mm. N, V e M valgono al suo [Rand:sg] "
            "superiore."),
    (
        "Eine vorgefertigte Stütze steckt in einem Becher aus Beton auf dem Fundament und ist "
        "darin vergossen: eingespannt"):
        (
            "[Stütze:Un] prefabbricato è infilato in un pozzetto di [Beton:sg] sulla "
            "[Fundament:sg] e vi è sigillato: incastrato"),
    "Gedrückte Dicke der Querwand innen":
        "Spessore compresso sul lato interno della [Wand:sg] trasversale",
    "Geschlossen, aussen in den Wänden; innere zählen nicht":
        "Chiusi, sul lato esterno delle [Wand:pl]; quelli interni non contano",
    "Höhe der Stütze": "Altezza [Stütze:del]",
    "Höhe der Stütze, in der Richtung der Querkraft":
        "Altezza [Stütze:del], nella direzione [Querkraft:del]",
    "Im Zweifel: der Verguss gibt nur Druck weiter, oben und unten braucht es Ringe":
        (
            "Nel dubbio: la sigillatura trasmette solo compressione, e servono anelli in alto e in"
            " basso"),
    "In der Richtung von V": "Nella direzione di V",
    "Quer zu V": "Perpendicolare a V",
    "Keine Normalkraft drückt die Stütze in den Köcher: es braucht die grösste Tiefe.":
        "Nessuno [Normalkraft:sg] preme [Stütze:il] [Köcher:nel]: serve la profondità massima.",
    "Kraft gegen Widerstand der Ringe": "Forza contro [Widerstand:sg] degli anelli",
    "Köcher und Verguss": "[Köcher:Sg] e sigillatura",
    "Liegende Ringe": "Anelli orizzontali",
    "Liegende Ringe im oberen Drittel": "Anelli orizzontali nel terzo superiore",
    "Liegende Ringe im unteren Drittel": "Anelli orizzontali nel terzo inferiore",
    "Länge des Köchers in der Richtung der Querkraft, aussen":
        "Lunghezza esterna [Köcher:del] nella direzione [Querkraft:del]",
    "M und V drehen die Stütze im gleichen Sinn, auch wo ihre Vorzeichen es anders sagen.":
        "M e V fanno ruotare [Stütze:il] nello stesso senso, anche se i loro segni dicono altro.",
    "Moment gegen Widerstand der Querwand":
        "[Moment:Sg] contro [Widerstand:sg] della [Wand:sg] trasversale",
    "Normalkraft gegen Widerstand": "[Normalkraft:Sg] contro [Widerstand:sg]",
    "Nur bei glatter Schalung nötig": "Necessari solo con facce lisce",
    "Nötige Tiefe gegen Tiefe des Köchers": "Profondità necessaria contro profondità [Köcher:del]",
    "Obere Kraft gegen Widerstand des Vergusses":
        "Forza superiore contro [Widerstand:sg] della sigillatura",
    "Querschnitt der Ringe aussen in der Querwand":
        "Area degli anelli sul lato esterno della [Wand:sg] trasversale",
    "Querschnitt der Ringe, je ein Schenkel in jeder Längswand":
        "Area degli anelli, un braccio in ogni [Wand:sg] longitudinale",
    "Querschnitt der senkrechten Stäbe auf einer Seite": "Area delle barre verticali su un lato",
    "Rau": "Scabro",
    "Ringe": "Anelli",
    "Ringe oben": "Anelli in alto",
    "Ringe oben im Köcher": "Anelli in alto [Köcher:nel]",
    "Ringe unten": "Anelli in basso",
    "Ringe unten im Köcher": "Anelli in basso [Köcher:nel]",
    "Rund um die Stütze gleich, üblich sind 50 bis 100 mm":
        "Uguale tutt’attorno [Stütze:al]; di solito da 50 a 100 mm",
    "Schalung": "Cassero",
    "Schnitt in der Richtung der Querkraft": "[Schnitt:Sg] nella direzione [Querkraft:del]",
    "Senkrechte Stäbe": "Barre verticali",
    "Senkrechte Stäbe des Köchers": "Barre verticali [Köcher:del]",
    "Senkrechte Stäbe des Köchers auf der gezogenen Seite":
        "Barre verticali [Köcher:del] sul lato teso",
    "So stark drückt die Stütze oben gegen den Köcher":
        "Forza con cui [Stütze:il] preme in alto contro [Köcher:il]",
    "So stark drückt die Stütze unten auf der anderen Seite":
        "Forza con cui [Stütze:il] preme in basso dall’altro lato",
    "So steil steht die Strebe in den Längswänden":
        "Inclinazione [Druckstrebe:del] nelle [Wand:pl] longitudinali",
    "So tief soll sie mindestens stecken": "Profondità minima a cui deve essere infilato",
    "So vielmal die Höhe der Stütze": "Multiplo dell’altezza [Stütze:del]",
    "So vielmal die Höhe der Stütze, bei glatter Schalung 40 % mehr":
        "Multiplo dell’altezza [Stütze:del], 40 % in più con facce lisce",
    "Strebe in den Längswänden": "[Druckstrebe:Sg] nelle [Wand:pl] longitudinali",
    "Stäbe je Seite": "Barre per lato",
    "Tiefe der Stütze im Köcher": "Profondità [Stütze:del] [Köcher:nel]",
    "Vom oberen Rand bis zum Fuss der Stütze": "Dal [Rand:sg] superiore al piede [Stütze:del]",
    "Von innen bis zu den Ringen": "Dalla faccia interna agli anelli",
    "Was der Verguss im oberen Drittel trägt": "Quanto porta la sigillatura nel terzo superiore",
    "Was der Verguss unter der Stütze trägt": "Quanto porta la sigillatura sotto [Stütze:il]",
    "Was die Querwand hält": "Quanto trattiene la [Wand:sg] trasversale",
    "Was die Ringe halten": "Quanto trattengono gli anelli",
    "Was im Verguss drücken darf: der Beton des Köchers oder der Verguss":
        "Pressione ammessa nella sigillatura: [Beton:il] [Köcher:del] o la sigillatura",
    "Was sie in beiden Wänden zusammen trägt": "Quanto porta nelle due [Wand:pl] insieme",
    "Wie tief die Stütze im Köcher steckt":
        "Quanto [Stütze:il] è infilato in profondità [Köcher:nel]",
    "Zug in den senkrechten Stäben": "Trazione nelle barre verticali",
    "das Moment der Stütze; auf welche Seite, ist gleich":
        "[Moment:il] [Stütze:del]; il verso non importa",
    (
        "der Verguss, Beton oder Mörtel, rund um die Stütze und unter ihr. Er trägt hier nur 60 % "
        "seiner Festigkeit"):
        (
            "la sigillatura, di [Beton:sg] o di [Mörtel:sg], tutt’attorno [Stütze:al] e sotto. Qui"
            " porta solo il 60 % della sua capacità"),
    "der des Köchers. Der Beton der Stütze ist mindestens so fest":
        "quello [Köcher:del]. [Beton:Il] [Stütze:del] è almeno altrettanto resistente",
    "die Querkraft der Stütze": "[Querkraft:il] [Stütze:del]",
    "je Kombination die Bemessungswerte am oberen Rand des Köchers":
        "per ogni combinazione, [Bemessungswert:i] al [Rand:sg] superiore [Köcher:del]",
    "oben und unten je in einem Drittel der Tiefe, gleichmässig verteilt":
        "in alto e in basso, ognuno in un terzo della profondità, distribuiti in modo uniforme",
    (
        "rau heisst verzahnt, an der Stütze und am Köcher. Dann reicht eine kleinere Tiefe, und "
        "unten braucht es keine Ringe"):
        (
            "scabro vuol dire dentato, sul [Stütze:sg] e sul [Köcher:sg]. Allora basta una "
            "profondità minore, e in basso non servono anelli"),
    (
        "sie bringen die Kraft der Stütze in die Längswände, und in der Querwand halten sie deren "
        "Biegung"):
        (
            "portano la forza [Stütze:del] nelle [Wand:pl] longitudinali e, nella [Wand:sg] "
            "trasversale, ne assorbono [Biegung:il]"),
    "sie zählt am meisten: doppelt so tief, und die Kräfte im Köcher sind halb so gross":
        "conta più di tutto: profondità doppia, e le forze [Köcher:nel] si dimezzano",
    "vorgefertigt, rechteckig. Die Höhe liegt in der Richtung, in der sie sich neigt":
        "prefabbricato, rettangolare. L’altezza sta nella direzione in cui si inclina",
    (
        "Beide Flächen sind verzahnt, etwa mit einem Wellblech geschalt: Stütze und Köcher wirken "
        "zusammen"):
        (
            "Entrambe le facce sono dentate, per esempio casserate con [Blech:sg] ondulata: "
            "[Stütze:il] e [Köcher:il] lavorano insieme"),
    "In der Querwand und ihren Ecken; auf der anderen Seite stehen gleich viele":
        (
            "Nella [Wand:sg] trasversale e nei suoi [Ecke:pl]; dall’altro lato ce ne sono "
            "altrettante"),
    "Moment in der Mitte der Querwand; die Last verteilt sich auf die Breite des Lochs":
        (
            "[Moment:Sg] a metà della [Wand:sg] trasversale; [Last:il] si distribuisce sulla "
            "larghezza [Öffnung:del]"),
    (
        "sie halten den Köcher auf der Fundamentplatte. Gezählt sind die auf einer Seite: in der "
        "Querwand und ihren Ecken"):
        (
            "trattengono [Köcher:il] sulla platea. Si contano quelle di un lato: nella [Wand:sg] "
            "trasversale e nei suoi [Ecke:pl]"),
    "Überdeckung der Ringe, aussen und oben":
        "[Betonüberdeckung:Sg] degli anelli, all’esterno e in alto",
    "Am Steg der Stütze, vom Betrachter weg":
        "[Steg:Al] [Stütze:del], dal lato opposto all’osservatore",
    "Am Steg der Stütze, zum Betrachter hin": "[Steg:Al] [Stütze:del], verso l’osservatore",
    "Am linken Flansch der Stütze": "[Flansch:Al] sinistra [Stütze:del]",
    "Am rechten Flansch der Stütze": "[Flansch:Al] destra [Stütze:del]",
    "Ansicht auf den Flansch der Stütze": "[Ansicht:Sg] [Flansch:sul] [Stütze:del]",
    "Ausnützung durch N allein": "Grado di sfruttamento dovuto al solo N",
    "Beiwert aus a, dem Anteil des Stegs an der Fläche":
        "Coefficiente ricavato da a, la quota [Steg:del] nell’area",
    "Biegewiderstand neben N": "[Biegewiderstand:Sg] in presenza di N",
    "Biegewiderstand um die schwache Achse": "[Biegewiderstand:Sg] attorno [Achse:al] debole",
    "Biegewiderstand um die starke Achse": "[Biegewiderstand:Sg] attorno [Achse:al] forte",
    "Bleche der Stütze": "[Blech:Pl] [Stütze:del]",
    "Das Knicken der Stütze: hier zählen nur ihre Querschnitte am Knoten.":
        "[Knicken:Il] [Stütze:del]: qui contano solo le sue [Querschnitt:pl] [Knoten:al].",
    "Der Steg mit den Stegblechen im Schubfeld": "[Steg:Il] con [Stegblech:i] [Schubfeld:nel]",
    (
        "Die Stütze endet hier, «{name}» rechnet aber mit einer, die über ihm weitergeht: dort "
        "«Stütze endet» wählen."):
        (
            "[Stütze:Il] termina qui, ma «{name}» ne presuppone uno che continua sopra: scegliere "
            "lì «[Stütze:Sg] interrotto»."),
    "Die Stütze von oben nach unten": "[Stütze:Il] dall’alto in basso",
    (
        "Ein Träger ohne Moment drückt neben der Achse der Stütze auf sie: mit seiner Querkraft "
        "mal dem Abstand bis zu seinem Gelenk biegt er sie."):
        (
            "[Träger:Un] senza [Moment:sg] preme [Stütze:sul] accanto al suo [Achse:sg]: lo "
            "inflette con la sua [Querkraft:sg] per la distanza fino alla sua [Gelenk:sg]."),
    (
        "Ein biegesteifer Träger gibt sein Moment als Kräftepaar in seinen Flanschen ab. Zwischen "
        "ihnen zählt nur der Schub im Steg; das Moment ist darüber und darunter geführt."):
        (
            "[Träger:Un] con attacco rigido trasmette il suo [Moment:sg] come coppia di forze "
            "nelle sue [Flansch:pl]. Tra di esse conta solo [Schub:il] [Steg:nel]; [Moment:il] è "
            "verificato sopra e sotto."),
    "Eine Stütze {stuetze} mit {n} {n:Anschluss|Anschlüssen}.":
        "[Stütze:Un] {stuetze} con {n} {n:attacco|attacchi}.",
    "Einwirkung gegen Widerstand der Stütze":
        "[Einwirkung:Sg] rispetto alla [Widerstand:sg] [Stütze:del]",
    (
        "Gleichgewicht von oben nach unten: F_i lotrecht nach oben, H_i waagrecht nach rechts, s_i"
        " ab der Achse der Stütze"):
        (
            "[Gleichgewicht:Sg] dall’alto in basso: F_i verticale verso l’alto, H_i orizzontale "
            "verso destra, s_i [Achse:dal] [Stütze:del]"),
    "Grösster Schub im Steg [kN]": "[Schub:Sg] massimo [Steg:nel] [kN]",
    "Hinten": "Dietro",
    "Lochleibung im Steg der Stütze": "[Lochleibung:Sg] [Steg:nel] [Stütze:del]",
    "M unten [kNm]": "M in basso [kNm]",
    "N oben [kN]": "N in alto [kN]",
    "N unten [kN]": "N in basso [kN]",
    "V unten [kN]": "V in basso [kN]",
    (
        "Mehrere Anschlüsse an derselben Stütze, von links, rechts, vorn und hinten: ihre Kräfte "
        "zusammen in der Stütze"):
        (
            "Più attacchi sullo stesso [Stütze:sg], da sinistra, da destra, davanti e dietro: le "
            "loro forze insieme [Stütze:nel]"),
    "N und M zusammen, linear": "N e M insieme, linearmente",
    (
        "N, V und M der Stütze gelten gleich über dem obersten Anschluss, und jeder Anschluss "
        "bringt die Kräfte seiner Kombination mit demselben Namen."):
        (
            "N, V e M [Stütze:del] valgono subito sopra l’attacco più alto, e ogni attacco porta "
            "le forze della sua combinazione con lo stesso nome."),
    "Neben der Querkraft, im selben Verhältnis wie plastisch":
        "In presenza [Querkraft:del], nello stesso rapporto del caso plastico",
    "Neben der Querkraft: die Flansche ganz, der Steg nur zum Teil":
        "In presenza [Querkraft:del]: [Flansch:i] per intero, [Steg:il] solo in parte",
    "Schub im Steg links und rechts neben dem kürzeren Blech":
        "[Schub:Sg] [Steg:nel] a sinistra e a destra [Blech:del] più corta",
    "Schub in der Stütze": "[Schub:Sg] [Stütze:nel]",
    "Steg von beiden Seiten": "[Steg:Sg] da entrambi i lati",
    "Was an der Stütze sitzt": "Che cosa si trova [Stütze:sul]",
    "Was der Steg der Stütze auf Schub trägt": "Ciò che [Steg:il] [Stütze:del] porta a [Schub:sg]",
    "Was die Flansche der Stütze auf Schub tragen":
        "Ciò che [Flansch:i] [Stütze:del] portano a [Schub:sg]",
    (
        "Was die Anschlüsse in die Stütze bringen: H waagrecht, F lotrecht nach oben, dazu das "
        "Moment um ihre Achse"):
        (
            "Ciò che gli attacchi introducono [Stütze:nel]: H orizzontale, F verticale verso "
            "l’alto, più [Moment:il] attorno al suo [Achse:sg]"),
    "dasselbe wie in den Verbindungen, die an ihr sitzen, und derselbe Stahl":
        "lo stesso dei collegamenti che vi si trovano, e lo stesso acciaio",
    (
        "den Anfang der Stütze über dem Knoten wählen, von unten nach oben gezeichnet: dann "
        "stimmen die Vorzeichen"):
        (
            "scegliere l’inizio [Stütze:del] sopra [Knoten:il], disegnato dal basso verso l’alto: "
            "così i segni sono giusti"),
    (
        "die Kräfte der Anschlüsse kommen aus ihrer Kombination mit demselben Namen. Aus einem "
        "Balkensystem zählt der Name, den sie dort hat"):
        (
            "le forze degli attacchi vengono dalla loro combinazione con lo stesso nome. Per "
            "[Balkensystem:un] conta il nome che ha lì"),
    "geht: etwa derselbe Träger links und rechts":
        "è possibile: per esempio la stessa [Träger:sg] a sinistra e a destra",
    "je Kombination, was in der Stütze gleich über dem obersten Anschluss wirkt":
        "per ogni combinazione, ciò che agisce [Stütze:nel] subito sopra l’attacco più alto",
    "mit Zug am rechten Flansch positiv": "positivo con trazione [Flansch:nel] destra",
    "nach rechts positiv": "positivo verso destra",
    (
        "wo die Achse des Trägers sitzt, bei einer Strebe ihre Systemlinie an der Stütze. Null "
        "ist, wo man will"):
        (
            "dove si trova [Achse:il] [Träger:del], per una diagonale la sua [Systemlinie:sg] "
            "[Stütze:al]. Lo zero è dove si vuole"),
    "z = {z:.0f} mm, gleich darunter": "z = {z:.0f} mm, subito sotto",
    "z = {z:.0f} mm, gleich darüber": "z = {z:.0f} mm, subito sopra",
    "z = {z:.0f} mm, im Schubfeld": "z = {z:.0f} mm, [Schubfeld:nel]",
    "{einer} und {anderer}": "{einer} e {anderer}",
    "{name}, am Steg": "{name}, [Steg:al]",
    "{name}: was der Steg von beiden Seiten bekommt":
        "{name}: ciò che [Steg:il] riceve da entrambi i lati",
    (
        "«{einer}» und «{anderer}» sitzen am selben Stück Steg, aber nicht mit denselben "
        "Schrauben. Was der Steg dann von beiden Seiten trägt, ist nicht geprüft."):
        (
            "«{einer}» e «{anderer}» si trovano sullo stesso pezzo di [Steg:sg], ma non con gli "
            "stessi [Schraube:pl]. Ciò che [Steg:il] porta allora da entrambi i lati non è "
            "verificato."),
    (
        "«{einer}» und «{anderer}» überdecken sich auf derselben Seite: sie brauchen mindestens "
        "{um:.0f} mm mehr Abstand in der Höhe."):
        (
            "«{einer}» e «{anderer}» si sovrappongono dallo stesso lato: servono almeno {um:.0f} "
            "mm di distanza in più in altezza."),
    "«{name}» ist ein Anschluss am Flansch der Stütze: er sitzt links oder rechts.":
        "«{name}» si attacca [Flansch:al] [Stütze:del]: sta a sinistra o a destra.",
    "«{name}» ist ein Anschluss am Steg der Stütze: er sitzt vorn oder hinten.":
        "«{name}» si attacca [Steg:al] [Stütze:del]: sta davanti o dietro.",
    "über dem Knoten ist dann nichts, und die Kombinationen sind die der Anschlüsse":
        "sopra [Knoten:il] non c’è allora nulla, e le combinazioni sono quelle degli attacchi",
    "Die Anschlüsse selbst: jeder weist sich bei sich nach.":
        "Gli attacchi stessi: ognuno è verificato nel proprio collegamento.",
    "Ansicht auf den Steg der Stütze": "[Ansicht:Sg] [Steg:sul] [Stütze:del]",
    "Neben der Querkraft in den Flanschen": "In presenza [Querkraft:del] nelle [Flansch:pl]",
    "Zweimal dieselbe": "Lo stesso ripetuto",
    (
        "wie in der Ansicht auf den Steg der Stütze: links und rechts sind ihre Flansche, vorn und"
        " hinten ihr Steg"):
        (
            "come [Ansicht:nel] [Steg:sul] [Stütze:del]: a sinistra e a destra le sue "
            "[Flansch:pl], davanti e dietro la sua [Steg:sg]"),
    (
        "Die Kräfte eines Trägers gelten an der Fläche der Stütze. Ein Balkensystem nennt sie in "
        "ihrer Achse: das Moment in der Stütze weicht dann um die Querkraft mal diesen Abstand vom"
        " System ab."):
        (
            "Le forze di [Träger:un] valgono sulla faccia [Stütze:del]. [Balkensystem:Un] le "
            "indica nel suo [Achse:sg]: [Moment:il] [Stütze:nel] si scosta allora da quello del "
            "sistema; la differenza è [Querkraft:il] per questa distanza."),
    (
        "Die Stütze ist hier Klasse 4: ihr Blech beult, bevor es fliesst. Das rechnet die App "
        "«Querschnittsanalyse», dieser Nachweis nicht."):
        (
            "[Stütze:Il] è qui di [Sorte:sg] 4: la sua [Blech:sg] si imbozza prima di snervarsi. "
            "Lo calcola l’app «[Querschnittsanalyse:Sg]», questa [Nachweis:sg] no."),
    "Massgebend ist der Schnitt {ort}.": "È determinante la posizione {ort}.",
    "{name}: was eine Schraube von beiden Seiten auf den Steg drückt":
        "{name}: quanto [Schraube:un] preme [Steg:sul] da entrambi i lati",
    "Am Rohr: {hinweis}": "[Rohr:Sul]: {hinweis}",
    "Block im Knotenblech": "Blocco [Knotenblech:nel]",
    "Breite des Schlitzes im Rohr": "Larghezza dell’intaglio [Rohr:nel]",
    "Breite, die im Knotenblech am Anfang des Rohrs trägt":
        "Larghezza che porta [Knotenblech:nel] all’inizio [Rohr:del]",
    (
        "Das Blech steht neben dem Rohr zu wenig vor: von der Achse des Stabs zu seinem Rand sind "
        "es {ist:.0f} mm, mit der Naht braucht es {ab:.0f} mm."):
        (
            "[Blech:Il] sporge troppo poco accanto [Rohr:al]: [Achse:dal] [Stab:del] [Rand:al] ci "
            "sono {ist:.0f} mm; con [Naht:il] ne servono {ab:.0f}."),
    "Das Rohr kommt der Naht des Blechs zu nah: g muss mindestens {ab:.0f} mm sein.":
        "[Rohr:Il] è troppo vicino [Naht:al] [Blech:del]: g deve essere almeno {ab:.0f} mm.",
    "Das volle Rohr fliesst": "[Rohr:Il] intero snerva",
    "Der Block zwischen den Nähten.": "Il blocco tra [Naht:i].",
    "Der Schlitz ist mehr als halb so breit wie das Rohr.":
        "L’intaglio supera la metà della larghezza [Rohr:del].",
    "Dicke der Kehlnähte am Rohr": "Spessore [Kehlnaht:dei] [Rohr:sul]",
    (
        "Die Nähte sind kürzer, als das Rohr in der Ebene des Blechs breit ist, {ab:.0f} mm: für "
        "das Ende des Schlitzes gibt es dann keinen Beiwert. Längere Nähte helfen."):
        (
            "[Naht:I] sono più corte della larghezza [Rohr:del] parallela [Blech:al], {ab:.0f} mm:"
            " per la fine dell’intaglio non c’è allora un coefficiente. Aiutano [Naht:pl] più "
            "lunghe."),
    "Die kürzere Seite liegt in der Ebene des Blechs: das Rohr steht weiter vor":
        "Il lato più corto è parallelo [Blech:al]: [Rohr:il] sporge di più",
    "Die kürzere|seite": "Il più corto",
    "Die längere Seite liegt in der Ebene des Blechs: die Nähte liegen weiter auseinander":
        "Il lato più lungo è parallelo [Blech:al]: [Naht:i] sono più distanti",
    "Die längere|seite": "Il più lungo",
    "Druck am Ende des Schlitzes": "Compressione alla fine dell’intaglio",
    (
        "Eine Strebe aus einem Rohr, am Ende geschlitzt und mit vier Nähten an ein Blech "
        "geschweisst: für Zug und Druck"):
        (
            "Una diagonale in [Rohr:sg], con un intaglio all’estremità, saldata [Blech:al] con "
            "quattro [Naht:pl]: per trazione e compressione"),
    "Etwas mehr als die Dicke des Blechs": "Poco più dello spessore [Blech:del]",
    "Fläche des Rohrs ohne die beiden Schlitze": "Area [Rohr:del] senza i due intagli",
    (
        "Im Knotenblech breitet sich die Kraft vom Ende des Blechs bis zum Anfang des Rohrs unter "
        "30° aus, höchstens bis zum näheren Rand; c ist der Abstand bis dorthin."):
        (
            "[Knotenblech:Nel] la forza si diffonde a 30° dalla fine [Blech:del] all’inizio "
            "[Rohr:del], al massimo fino [Rand:al] più vicino; c è la distanza fin lì."),
    "In allen vier Nähten gleich.": "Uguale in tutte e quattro le [Naht:pl].",
    "Je Naht, auf ihrer ganzen Länge gleich": "Per [Naht:sg], uniforme su tutta la lunghezza",
    "Kehlnaht am Rohr": "[Kehlnaht:Sg] [Rohr:sul]",
    "Länge der Nähte": "Lunghezza [Naht:dei]",
    "Länge jeder der vier Nähte am Rohr": "Lunghezza di ognuna delle quattro [Naht:pl] [Rohr:sul]",
    "Mindestens so lang, wie das Rohr in der Ebene des Blechs breit ist":
        "Almeno pari alla larghezza [Rohr:del] parallela [Blech:al]",
    "Nähte am Rohr": "[Naht:Pl] [Rohr:sul]",
    "Rechteckrohre warm- oder kaltgefertigt, oder Rundrohre":
        "[Rohr:pl] rettangolari, finiti a caldo o formati a freddo, oppure [Rohr:pl] tondi",
    "Rohr am Schlitz": "[Rohr:Sg] all’intaglio",
    "Schlitz und Nähte": "Intaglio e [Naht:pl]",
    "Schub in der Wand des Rohrs neben den vier Nähten":
        "[Schub:Sg] [Wand:nel] [Rohr:del] accanto alle quattro [Naht:pl]",
    "Schubverzug: ab {ab:.0f} mm Naht trägt ein Rundrohr am Schlitz voll":
        (
            "Ritardo a [Schub:sg]: da {ab:.0f} mm di [Naht:sg], un [Rohr:sg] tondo porta per "
            "intero all’intaglio"),
    "Schubverzug: welcher Teil des Rohrs am Ende des Schlitzes trägt":
        "Ritardo a [Schub:sg]: quale parte [Rohr:del] porta alla fine dell’intaglio",
    "Seite am Blech": "Lato [Blech:sul]",
    "Unter Druck reisst nichts aus.": "In compressione non si strappa nulla.",
    "Von der Mitte des Blechs zum Schwerpunkt des halben Rohrs":
        "Dalla metà [Blech:del] [Schwerpunkt:al] del mezzo [Rohr:sg]",
    "Zug am Ende des Schlitzes": "Trazione alla fine dell’intaglio",
    "Zug gegen Widerstand des Blocks": "Trazione contro [Widerstand:sg] del blocco",
    "Zug quer zwischen den Nähten, Schub längs neben ihnen":
        "Trazione di traverso tra [Naht:i], [Schub:sg] lungo di esse",
    "am Ende des Schlitzes": "alla fine dell’intaglio",
    "das volle Rohr": "[Rohr:il] intero",
    "die Nähte zwischen Rohr und Blech, zwei auf jeder Seite":
        "[Naht:i] tra [Rohr:sg] e [Blech:sg], due per lato",
    "die Wand des Rohrs neben den Nähten": "[Wand:il] [Rohr:del] accanto [Naht:ai]",
    "im Streifen am Anfang des Rohrs": "nella striscia all’inizio [Rohr:del]",
    (
        "nur bei ungleichen Seiten: welche in der Ebene des Blechs liegt. So weit liegen die Nähte"
        " auseinander"):
        "solo con lati diversi: quale è parallelo [Blech:al]. È la distanza tra [Naht:i]",
    (
        "so lang ist jede der vier Nähte. Kurze Nähte schwächen auch das Rohr: seine Wände neben "
        "dem Blech müssen dann allein tragen"):
        (
            "la lunghezza di ognuna delle quattro [Naht:pl]. [Naht:Pl] corte indeboliscono anche "
            "[Rohr:il]: le sue [Wand:pl] accanto [Blech:al] devono allora portare da sole"),
    (
        "{rohr} mit einem Schlitz über einem Knotenblech von {t:.0f} mm, mit vier Kehlnähten von "
        "je {l:.0f} mm."):
        (
            "{rohr} con un intaglio su [Knotenblech:un] di {t:.0f} mm, con quattro [Kehlnaht:pl] "
            "di {l:.0f} mm ciascuna."),
    "Schnitt längs, von oben": "[Schnitt:Sg] in lungo, dall’alto",
    (
        "der Schlitz, 1 bis 2 mm breiter als das Blech. Um ihn ist das Rohr am Ende der Nähte "
        "schwächer"):
        (
            "l’intaglio, da 1 a 2 mm più largo [Blech:del]. Indebolisce [Rohr:il] alla fine "
            "[Naht:dei]"),
    "Biegung des Stegs": "[Biegung:Sg] [Steg:del]",
    "Dasselbe, wenn von beiden Seiten gleich viel drückt":
        "Lo stesso, se i due lati premono allo stesso modo",
    "Der Steg zwischen den Flanschen": "[Steg:Il] tra [Flansch:i]",
    "Der gemeinsame Teil drückt von beiden Seiten, der Rest von einer":
        "La parte comune preme dai due lati, il resto da uno solo",
    "Der grösste Druck, als wäre er auf der ganzen Länge so gross; H zieht positiv":
        (
            "La compressione maggiore, come se fosse la stessa su tutta la lunghezza; H è positivo"
            " quando tira"),
    "Die kürzere der beiden Längen, auf denen gedrückt wird":
        "La più corta delle due lunghezze su cui si preme",
    "Druck gegen das Ausweichen des Stegs": "Compressione contro lo sbandamento [Steg:del]",
    "Druck von beiden Seiten": "Compressione dai due lati",
    "Enden des Blechs, hinter denen der Steg weitergeht, bis die Fliesslinien schliessen":
        (
            "Estremità [Blech:del] oltre le quali [Steg:il] prosegue finché le linee di "
            "snervamento si chiudono"),
    "Fliesslinien um das Blech, an den Flanschen gelenkig":
        "Linee di snervamento attorno [Blech:al], incernierate [Flansch:ai]",
    "Länge, auf der der Steg trägt": "Lunghezza su cui [Steg:il] porta",
    "Längs zum Flansch": "Lungo [Flansch:il]",
    "Quer zum Flansch, am stärker belasteten Ende":
        "Perpendicolarmente [Flansch:al], all’estremità più caricata",
    (
        "So weit trägt der Steg über das Blech hinaus mit: 5 · t_f, höchstens bis zum Ende der "
        "Stütze und bis zur halben Lücke zum nächsten Anschluss"):
        (
            "Fin dove [Steg:il] collabora oltre [Blech:il]: 5 · t_f, al massimo fino all’estremità"
            " [Stütze:del] e fino a metà del vuoto verso l’attacco successivo"),
    "Steg hinter einem Blech": "[Steg:Sg] dietro [Blech:un]",
    "Vom Blech bis zum Flansch": "[Blech:Dal] fino [Flansch:al]",
    "Was quer am Steg zieht, das Moment als gleich grosse Kraft auf der ganzen Länge":
        (
            "Ciò che tira perpendicolarmente [Steg:al], [Moment:il] come forza uniforme su tutta "
            "la lunghezza"),
    "Wie ein geschraubter Anschluss den Flansch oder den Steg der Stütze örtlich biegt.":
        "Come un attacco bullonato inflette localmente [Flansch:il] o [Steg:il] [Stütze:del].",
    "Zug am Steg gegen seine Biegung": "Trazione [Steg:sul] contro la sua [Biegung:sg]",
    "{name}, Ausweichen": "{name}, sbandamento",
    "{name}, Fliessen": "{name}, snervamento",
    "{name}, z = {z:.0f} mm": "{name}, z = {z:.0f} mm",
    "Blech am Steg": "[Blech:Sg] [Steg:sul]",
    "biegt ihn zwischen den Flanschen: eine Strebe gehört darum an den Flansch, wo es geht":
        "la inflette tra [Flansch:i]: una diagonale va quindi [Flansch:sul], dove possibile",
    (
        "Der Steg der Stütze ist weich und dreht mit: die Querkraft eines Fahnenblechs biegt ihn "
        "nicht. Ihr Moment tragen seine Schrauben, dafür liegt sein Gelenk «An der Naht» oder ist "
        "«Beides»."):
        (
            "[Steg:Il] [Stütze:del] è cedevole e ruota insieme: [Querkraft:il] di [Fahnenblech:un]"
            " non la inflette. Il suo [Moment:sg] è portato [Schraube:dai]; [Gelenk:il] va quindi "
            "«Presso [Naht:il]» o su «Entrambi»."),
    "Druckspannung der Stütze in diesem Flansch, bezogen auf f_yd":
        "[Spannung:Sg] di compressione [Stütze:del] in questa [Flansch:sg], riferita a f_yd",
    "Fliessmoment des Stegs je Länge, neben der Längsspannung":
        (
            "[Moment:Sg] di snervamento [Steg:del] per lunghezza, accanto [Spannung:al] "
            "longitudinale"),
    "Längsspannung der Stütze an dieser Stelle, bezogen auf f_yd":
        "[Spannung:Sg] longitudinale [Stütze:del] in questo punto, riferita a f_yd",
    (
        "Verbindungen aus diesem Projekt: Fahnenblech, kurze Stirnplatte, Winkelanschluss, Stab "
        "oder Rohr an Knotenblech oder Rahmenknoten. Jede weist sich bei sich nach"):
        (
            "Collegamenti di questo [Projekt:sg]: [Fahnenblech:sg], [Stirnplatte:sg] corta, "
            "squadrette, [Stab:sg] o [Rohr:sg] su [Knotenblech:sg] o [Rahmenknoten:sg]. Ognuno è "
            "verificato per conto proprio"),
    "Das Blech ist nicht gedrückt.": "[Blech:Il] non è compressa.",
    "Druckspannung im Streifen am Anfang des Stabs":
        "[Spannung:Sg] di compressione nella striscia all’inizio [Stab:del]",
    "Druckspannung, bei der es knickt": "[Spannung:Sg] di compressione alla quale si instabilizza",
    "Freies Blech zwischen der Naht und dem Stab, in seiner Achse":
        "[Blech:Sg] libera tra [Naht:il] e [Stab:il], lungo il suo [Achse:sg]",
    "Knicken des Knotenblechs": "[Knicken:Sg] [Knotenblech:del]",
    "Knicklänge: das Ende des Stabs kann quer ausweichen":
        "[Knicklänge:Sg]: l’estremità [Stab:del] può spostarsi lateralmente",
    "Bezogene Schlankheit des Blechs quer zu seiner Ebene":
        "[Schlankheit:Sg] relativa [Blech:del] nella direzione del suo spessore",
    (
        "Der Stab liegt nur auf einer Seite des Blechs und biegt es unter Druck quer – das ist "
        "hier nicht geprüft. Mit einem Stab auf beiden Seiten geht der Nachweis."):
        (
            "[Stab:Il] sta su un solo lato [Blech:del] e in compressione la inflette fuori dalla "
            "sua giacitura – qui non è verificato. Con [Stab:un] su entrambi i lati [Nachweis:il] "
            "funziona."),
    (
        "die Normalkraft, Zug ist positiv. Unter Druck knickt vielleicht das Blech vor dem Stab: "
        "das ist gerechnet, wo der Stab es beidseits fasst. Das Knicken des Stabs prüft die App "
        "nicht"):
        (
            "[Normalkraft:il], positivo in trazione. In compressione [Blech:il] può "
            "instabilizzarsi prima [Stab:del]: è calcolato dove [Stab:il] la tiene su entrambi i "
            "lati. L’app non controlla [Knicken:il] [Stab:del]"),
    (
        "Alles geht durch die Stütze: ein Knotenblech, das auch an der Fussplatte angeschweisst "
        "ist, gibt ihr hier nichts direkt ab."):
        (
            "Tutto passa [Stütze:dal]: [Knotenblech:un] saldato anche [Fussplatte:al] qui non le "
            "trasmette nulla direttamente."),
    (
        "Zwischen dem untersten Anschluss und der Fussplatte wirkt nichts: N und V bleiben gleich,"
        " M ändert sich um V mal die Höhe. Ob die Stütze dort dieses Moment trägt, prüft der Fuss "
        "nicht."):
        (
            "Tra l’attacco più basso e [Fussplatte:il] non agisce nulla: N e V restano uguali, M "
            "varia di V per l’altezza. Il piede non controlla se [Stütze:il] porta lì questo "
            "[Moment:sg]."),
    "dasselbe Profil und derselbe Stahl wie im Knoten":
        "lo stesso [Profil:sg] e lo stesso acciaio [Knoten:del]",
    (
        "die Querkraft unter dem Knoten gibt bis zur Fussplatte ein Moment: je höher er sitzt, "
        "desto grösser"):
        (
            "[Querkraft:il] sotto [Knoten:il] dà [Moment:un] fino [Fussplatte:al]: più in alto si "
            "trova, più è grande"),
    "jede Kombination des Knotens gilt auch hier, unter demselben Namen":
        "ogni combinazione [Knoten:del] vale anche qui, con lo stesso nome",
    (
        "wo die Unterkante der Fussplatte liegt, im selben Mass wie die Höhen im Knoten. Tiefer "
        "als alles, was dort sitzt, und die Dicke der Platte dazu"):
        (
            "dove si trova la faccia inferiore [Fussplatte:del], misurata come le altezze "
            "[Knoten:nel]. Più in basso di tutto ciò che vi si trova, più lo spessore "
            "[Fussplatte:del]"),
    "Aus dem Stahlknoten kommt keine Kombination.":
        "[Knoten:Dal] in acciaio non viene nessuna combinazione.",
    (
        "Aus dem Stahlknoten «{system}»: je Kombination, was unter seinem untersten Anschluss in "
        "der Stütze bleibt, bis zur Unterkante der Fussplatte. Jede ist eine Kombination dieses "
        "Fusses."):
        (
            "[Knoten:Dal] in acciaio «{system}»: per ogni combinazione, ciò che resta [Stütze:nel]"
            " sotto il suo attacco più basso, fino alla faccia inferiore [Fussplatte:del]. Ognuna "
            "è una combinazione di questo piede."),
    "Kräfte aus dem Stahlknoten": "Forze [Knoten:dal] in acciaio",
    (
        "Streben oder Träger gleich über der Fussplatte: der Stahlknoten zählt sie zusammen, und "
        "der Fuss bekommt, was in der Stütze bleibt"):
        (
            "diagonali o [Träger:pl] subito sopra [Fussplatte:il]: [Knoten:il] in acciaio li "
            "somma, e il piede riceve ciò che resta [Stütze:nel]"),
    "Abscheren und Zug zusammen": "Recisione e trazione insieme",
    "Am Ende des Stabs gilt ein Teil: halb am Rand, ganz ab seiner halben Höhe":
        (
            "All’estremità [Stab:del] ne vale una parte: metà [Rand:al], tutto da metà della sua "
            "altezza"),
    "An der am stärksten beanspruchten Stelle: x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm":
        "Nel punto più sollecitato: x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm",
    "Beide Richtungen zusammen, quadratisch": "Le due direzioni insieme, al quadrato",
    "Berühren": "Toccarsi",
    "Blech {b:.0f} × {t:.0f} mm": "[Blech:Sg] {b:.0f} × {t:.0f} mm",
    "Das Kippen hoher, schlanker Bleche unter Biegung.":
        "[Kippen:Il] di [Blech:pl] alte e snelle in [Biegung:sg].",
    "Das Knicken und Kippen der Stäbe: hier zählen nur ihre Querschnitte am Knoten.":
        (
            "[Knicken:Il] e [Kippen:il] delle [Stab:pl]: qui contano solo le loro [Querschnitt:pl]"
            " presso [Knoten:il]."),
    "Das andere Ende": "L’altra estremità",
    (
        "Der Block, der gegen den Rand hin ausreisst: gezogen zwischen den {n} "
        "{n:Schraube|Schrauben} einer Reihe, geschert auf beiden Seiten"):
        (
            "Il blocco che si strappa verso [Rand:il]: teso tra {n:il|i} {n} "
            "{n:[Schraube:sg]|[Schraube:pl]} di una fila, tagliato su entrambi i lati"),
    "Der grösste Druck, als wäre er auf der ganzen Länge so gross":
        "La massima compressione, come se fosse così grande su tutta la lunghezza",
    "Der volle Streifen": "La striscia intera",
    "Die Kraft greift neben der Ebene des Blechs an und biegt es quer":
        "La forza agisce accanto al [Blech:sg] e la inflette lateralmente",
    "Die Schrauben stehen {ist:.0f} mm auseinander; {groesse} braucht mindestens {soll:.0f} mm.":
        "[Schraube:I] distano {ist:.0f} mm tra loro; {groesse} richiede almeno {soll:.0f} mm.",
    "Die Teile: x nach rechts, y vom Betrachter weg, z nach oben":
        "I pezzi: x verso destra, y lontano dall’osservatore, z verso l’alto",
    "Druck und Biegung zusammen, mit ω = 1": "Compressione e [Biegung:sg] insieme, con ω = 1",
    "Druckspannung im Streifen": "Compressione per superficie nella striscia",
    "Durch Steg oder Blech": "Attraverso [Steg:sg] o [Blech:sg]",
    "Durch einen Flansch": "Attraverso [Flansch:un]",
    "Ein I-Profil oder ein Rechteckrohr aus der Tabelle":
        "[Profil:Un] a I o [Profil:un] cavo rettangolare della tabella",
    "Ein rechteckiges Blech": "[Blech:Un] rettangolare",
    "Eindeutig": "Univoco",
    "Elastisches Widerstandsmoment, in der Ebene des Stegs oder Blechs":
        "[Widerstandsmoment:Sg] elastico, nella direzione [Steg:del] o [Blech:del]",
    "Elastisches Widerstandsmoment, quer dazu":
        "[Widerstandsmoment:Sg] elastico, perpendicolarmente",
    "Enden des Blechs, hinter denen die Wand weitergeht, bis die Fliesslinien schliessen":
        (
            "Estremità [Blech:del] oltre le quali la faccia prosegue finché le linee di "
            "snervamento si chiudono"),
    "Flansch": "[Flansch:Sg]",
    "Fliesslinien um das Blech, an den Rändern der Wand gelenkig":
        "Linee di snervamento attorno [Blech:al], incernierate ai [Rand:pl] della faccia",
    "Gleichgewicht": "[Gleichgewicht:Sg]",
    "In der Höhe des Profils": "Nell’altezza [Profil:del]",
    "In der Längsrichtung des Schraubenbilds": "Nella lunghezza [Schraubenbild:del]",
    "In ihrer Achse": "Nel suo [Achse:sg]",
    (
        "In «{teil}» sind die Schrauben {ist:.0f} mm vom Rand; {groesse} braucht mindestens "
        "{soll:.0f} mm."):
        (
            "In «{teil}» [Schraube:i] sono a {ist:.0f} mm [Rand:dal]; {groesse} richiede almeno "
            "{soll:.0f} mm."),
    "Je Länge, elastisch: r ab der Mitte, alle Nähte gleich steif":
        "Per lunghezza, elastico: r dal centro, tutte le [Naht:pl] ugualmente rigide",
    "Je Schraube, elastisch: r ab der Mitte, alle Schrauben gleich steif":
        "Per [Schraube:sg], elastico: r dal centro, tutti i [Schraube:pl] ugualmente rigidi",
    "Kehlnaht {a:.0f} mm, zusammen {l:.0f} mm lang":
        "[Kehlnaht:Sg] {a:.0f} mm, lunga {l:.0f} mm in tutto",
    "Knicken der Bleche": "[Knicken:Sg] delle [Blech:pl]",
    "Knicklänge: das eine Ende kann quer ausweichen":
        "[Knicklänge:Sg]: un’estremità può spostarsi lateralmente",
    "Kraft gegen Widerstand der Naht": "Forza contro [Widerstand:sg] [Naht:del]",
    "Kraft gegen Widerstand der Wand": "Forza contro [Widerstand:sg] della faccia",
    "Kraft quer zur Wand gegen ihre Biegung":
        "Forza perpendicolare alla faccia contro la sua [Biegung:sg]",
    "Kritische Spannung": "[Spannung:Sg] critica",
    "Lochleibung gegen ihren Widerstand": "[Lochleibung:Sg] contro la sua [Widerstand:sg]",
    "Länge aller Nähte dieser Fuge": "Lunghezza di tutte le [Naht:pl] di questa giunzione",
    "Längsspannung des Stabs an dieser Stelle, bezogen auf f_yd":
        "[Spannung:Sg] longitudinale [Stab:del] in questo punto, riferita a f_yd",
    "Längsspannung, alles zusammen": "[Spannung:Sg] longitudinale, tutto insieme",
    "Moment, das am einen Ende des Blechs zieht und am andern drückt":
        "[Moment:Sg] che tira a un’estremità [Blech:del] e spinge all’altra",
    "Moment, das den Steg oder das Blech in seiner Ebene biegt":
        "[Moment:Sg] che inflette [Steg:il] o [Blech:il] nella sua altezza",
    "Moment, das den Teil verdreht": "[Moment:Sg] che torce il pezzo",
    "Moment, das ihn quer dazu biegt": "[Moment:Sg] che lo inflette perpendicolarmente",
    "Naht": "[Naht:Sg]",
    (
        "Ob sich Teile durchdringen, und ob man die Schrauben anziehen und die Nähte schweissen "
        "kann."):
        (
            "Se dei pezzi si compenetrano, e se si possono serrare [Schraube:i] ed eseguire le "
            "[Naht:pl]."),
    "Ohne das Moment aus dem Versatz der Bleche: sie werden gezogen und richten sich auf.":
        (
            "Senza [Moment:il] dovuto allo scostamento delle [Blech:pl]: vengono tirate e si "
            "raddrizzano."),
    "Quer dazu": "Perpendicolarmente",
    "Quer zum Steg eines Profils oder zur Fläche eines Blechs":
        "Perpendicolarmente [Steg:al] di [Profil:un] o alla superficie di [Blech:un]",
    (
        "Quer zur Achse der am stärksten belasteten Schraube: x = {x:.0f}, y = {y:.0f}, z = "
        "{z:.0f} mm"):
        (
            "Perpendicolarmente [Achse:al] [Schraube:del] più caricato: x = {x:.0f}, y = {y:.0f}, "
            "z = {z:.0f} mm"),
    "Querkraft längs des Stegs oder Blechs": "[Querkraft:Sg] lungo [Steg:il] o [Blech:il]",
    "Querkraft quer zum Steg oder Blech": "[Querkraft:Sg] perpendicolare [Steg:al] o [Blech:al]",
    "Rings um das Ende, an dem sein Punkt x, y, z liegt":
        "Tutt’intorno all’estremità dove si trova il suo punto x, y, z",
    "Rings um das andere Ende": "Tutt’intorno all’altra estremità",
    "Riss und Fliessen neben den Fugen": "Strappo e snervamento accanto alle giunzioni",
    "Schnitte der Teile": "Tagli dei pezzi",
    "Schrauben an «{teil}»: eine liegt neben seiner Wand.":
        "[Schraube:Pl] su «{teil}»: uno è accanto alla sua faccia.",
    "Schrauben an «{teil}»: eine trifft «{an}» nicht, oder schräg.":
        "[Schraube:Pl] su «{teil}»: uno manca «{an}», o lo incontra di sbieco.",
    "Schrauben an «{teil}»: nicht alle gehen durch dieselben Wände.":
        "[Schraube:Pl] su «{teil}»: non tutti attraversano le stesse facce.",
    "Schrauben an «{teil}»: «{an}» liegt dort nicht an, sondern {luft:.1f} mm daneben.":
        "[Schraube:Pl] su «{teil}»: «{an}» lì non tocca, ma si trova a {luft:.1f} mm.",
    "Schrauben durch beide Teile": "[Schraube:Pl] attraverso entrambi i pezzi",
    "Abscheren gegen Scherwiderstand": "[Schub:Sg] contro la [Widerstand:sg] corrispondente",
    "Am Loch gilt der kleinere Wert": "[Aussparung:Al] vale il valore più piccolo",
    "Beiwert für die Längsspannung im Stab":
        "Coefficiente per la [Spannung:sg] longitudinale [Stab:nel]",
    "Der Streifen ohne seine Löcher": "La striscia senza i suoi [Aussparung:pl]",
    "Der grösste Druck an seinem Rand, als stünde das ganze Blech unter ihm":
        "La massima compressione al suo [Rand:sg], come se tutta [Blech:il] ne fosse soggetta",
    "Fliessmoment der Wand je Länge, neben der Längsspannung":
        (
            "[Moment:Sg] di snervamento della faccia per lunghezza, accanto alla [Spannung:sg] "
            "longitudinale"),
    "Kehlnähte an den Kanten eines Teils": "[Kehlnaht:Pl] agli [Kante:pl] di un pezzo",
    "Längs, an der oberen Kante eines Blechs": "Lungo [Kante:il] superiore di [Blech:un]",
    "Längs, an der unteren Kante eines Blechs": "Lungo [Kante:il] inferiore di [Blech:un]",
    "Moment um die Kante des Blechs, ohne das aus dem Versatz gezogener Bleche":
        (
            "[Moment:Sg] attorno [Kante:al] [Blech:del], senza quello dello scostamento di "
            "[Blech:pl] tese"),
    (
        "Quer zum Flansch, am stärker belasteten Ende; ein Moment um die Kante biegt den Steg "
        "plastisch"):
        (
            "Perpendicolarmente [Flansch:al], all’estremità più caricata; [Moment:un] attorno "
            "[Kante:al] inflette [Steg:il] plasticamente"),
    "Schub in der Wand auf beiden Seiten der Naht":
        "[Schub:Sg] nella faccia sui due lati [Naht:del]",
    "Schubfläche des Stegs oder Blechs": "Area a [Schub:sg] [Steg:del] o [Blech:del]",
    "Schubfläche quer zum Steg oder Blech":
        "Area a [Schub:sg] perpendicolare [Steg:al] o [Blech:al]",
    "Schubspannung, alles zusammen": "[Schubspannung:Sg], tutto insieme",
    "So breit ist die Wand zwischen dem, was sie hält":
        "Larghezza della faccia tra ciò che la tiene",
    "So weit trägt der Steg über das Blech hinaus mit: 5 · t_f, höchstens bis zum Ende des Stabs":
        (
            "Fin qui [Steg:il] collabora oltre [Blech:il]: 5 · t_f, al massimo fino all’estremità "
            "[Stab:del]"),
    "Streifen, auf den sich die Kraft unter 30° ausbreitet":
        "Striscia su cui la forza si diffonde a 30°",
    (
        "Streifen, auf den sich die Kraft unter 30° ausbreitet: {w:.0f} mm breit am Anfang, über "
        "{l:.0f} mm, höchstens so breit wie die Wand"):
        (
            "Striscia su cui la forza si diffonde a 30°: larga {w:.0f} mm all’inizio, su {l:.0f} "
            "mm, al massimo larga quanto la faccia"),
    (
        "Stäbe und Bleche selbst im Raum hinlegen und mit Nähten und Schrauben verbinden: für "
        "Knoten, die es hier nicht fertig gibt"):
        (
            "Disporre da sé [Stab:pl] e [Blech:pl] nello spazio e collegarle con [Naht:pl] e "
            "[Schraube:pl]: per [Knoten:pl] che qui non esistono già pronti"),
    (
        "Teile, die verbunden sind, liegen aneinander. Ein Blech von 12 mm neben einem von 10 mm "
        "steht darum 11 mm daneben"):
        (
            "I pezzi collegati si toccano. [Blech:Un] di 12 mm accanto a una di 10 mm è quindi "
            "spostata di 11 mm"),
    "Um die Achse": "Attorno [Achse:al]",
    "Vom Blech bis dorthin, als stünde es in der Mitte":
        "[Blech:Dal] fin lì, come se fosse nel mezzo",
    "Wand hinter einem Blech": "Faccia dietro [Blech:un]",
    "Wand|stahlbau": "Faccia",
    "Was an den Enden wirkt, in den Achsen des Teils, x ab seinem Anfang":
        "Ciò che agisce alle estremità, negli [Achse:pl] del pezzo, x dal suo inizio",
    "Was die Fuge in dieser Richtung auf die Wand gibt":
        "Ciò che la giunzione porta sulla faccia in questa direzione",
    "Was die Fuge überträgt, in ihrer Mitte x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm":
        "Ciò che la giunzione trasmette, nel suo centro x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm",
    "Was die Schraube bei x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm auf den Rand des Lochs drückt":
        (
            "Ciò che [Schraube:il] in x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm preme contro "
            "[Rand:il] [Aussparung:del]"),
    (
        "Was durch einen Schnitt geht, sagt das Gleichgewicht der losen Seite: jede Fuge greift an"
        " ihren Teilen in einem Punkt an, in ihrer Mitte."):
        (
            "Ciò che passa per un punto risulta [Gleichgewicht:dal] del lato libero: ogni "
            "giunzione agisce sui suoi pezzi in un punto, il suo centro."),
    "Was quer an der Wand zieht oder drückt, die Momente als gleich grosse Kräfte":
        (
            "Ciò che tira o spinge perpendicolarmente alla faccia, i [Moment:pl] come forze "
            "equivalenti"),
    "Was sie verbindet, und ob das Gleichgewicht allein die Kraft darin sagt":
        "Ciò che le collega, e se [Gleichgewicht:il] da solo dice la forza che vi passa",
    "Weitere Kräfte": "Altre forze",
    "Wie sehr jede Stelle ausgenützt ist": "Quanto è sfruttato ogni punto",
    "Wie sehr sich der Knoten verformt und dreht.": "Quanto [Knoten:il] si deforma e ruota.",
    "Wie ungleich eine Kraft in einem Teil steht, das nur an seinen Rändern geschweisst ist.":
        "Quanto è disuguale una forza in un pezzo saldato solo ai suoi [Rand:pl].",
    "Wo sein Punkt x, y, z liegt": "Dove si trova il suo punto x, y, z",
    "Womit": "Con che cosa",
    "Woraus": "Di che cosa",
    "Zeigt nach x, y, z": "Diretto verso x, y, z",
    "Zugwiderstand einer Schraube": "[Widerstand:Sg] a trazione di [Schraube:un]",
    "Zusammen, unabhängig von der Richtung": "Insieme, indipendentemente dalla direzione",
    "Zwei Wege": "Due percorsi",
    "an den übrigen Enden, je zu einer Kombination":
        "alle altre estremità, ciascuna per una combinazione",
    "die Querkraft in der Höhe des Querschnitts, nach unten positiv":
        "[Querkraft:il] nell’altezza [Querschnitt:del], positiva verso il basso",
    "ein Ende, meist das untere der Stütze. Es nimmt alles auf, was an den anderen wirkt":
        (
            "un’estremità, di solito quella inferiore [Stütze:del]. Riceve tutto ciò che agisce "
            "alle altre"),
    (
        "ein Stab oder ein Blech, gerade, mit einem Anfang und einem Ende. Ein Stab reicht nur so "
        "weit, wie er im Bild zu sehen sein soll"):
        (
            "[Stab:un] o [Blech:un], diritta, con un inizio e una fine. [Stab:Un] arriva solo fin "
            "dove deve vedersi nell’immagine"),
    (
        "gehen durch beide Teile. Ihr Bild misst sich am ersten: x ab seinem Anfang, e neben "
        "seiner Achse"):
        (
            "attraversano entrambi i pezzi. La loro disposizione si misura sul primo: x dal suo "
            "inizio, e accanto al suo [Achse:sg]"),
    "ihre V, N und M wirken am gewählten Ende": "le loro V, N e M agiscono all’estremità scelta",
    "in den Achsen des Teils: N zieht positiv, V_z drückt nach unten, M_y zieht unten":
        (
            "negli [Achse:pl] del pezzo: N positiva in trazione, V_z spinge verso il basso, M_y "
            "tende il lato inferiore"),
    "je Kombination, was am gewählten Ende wirkt, in den Achsen dieses Teils":
        "per combinazione, ciò che agisce all’estremità scelta, negli [Achse:pl] di questo pezzo",
    (
        "läuft an den gewählten Kanten des ersten Teils, beidseitig, und nur, wo dort das zweite "
        "anliegt"):
        (
            "corre lungo gli [Kante:pl] scelti del primo pezzo, su entrambi i lati, e solo dove il"
            " secondo lo tocca"),
    "mit Zug unten positiv": "positivo con trazione in basso",
    "noch nicht gewählt, welches Ende gehalten ist": "non è ancora scelta l’estremità tenuta",
    (
        "was in der Stütze weitergeht, etwa die Last von oben, gehört als weitere Kraft an ihr "
        "oberes Ende"):
        (
            "ciò che prosegue nel [Stütze:sg], per esempio [Last:il] dall’alto, va messo come "
            "altra forza alla sua estremità superiore"),
    "wo die Mitte seines Querschnitts anfängt: x nach rechts, y vom Betrachter weg, z nach oben":
        (
            "dove comincia il centro della sua [Querschnitt:sg]: x verso destra, y lontano "
            "dall’osservatore, z verso l’alto"),
    (
        "wo ein Träger gelenkig sitzt, ist sein Moment null. Dort gelten V und N: der Abstand vom "
        "Ende rückt sie bis zum Gelenk"):
        (
            "dove [Träger:un] è incernierata, il suo [Moment:sg] è nullo. Lì valgono V e N: la "
            "distanza dall’estremità le porta fino [Gelenk:al]"),
    "{fuge}: der Streifen in «{teil}»": "{fuge}: la striscia in «{teil}»",
    (
        "{namen} {n:hängt|hängen} noch nicht am gehaltenen Teil – eine Naht oder Schrauben "
        "dazwischen setzen"):
        (
            "{namen} non {n:è ancora collegato|sono ancora collegati} al pezzo tenuto – mettere "
            "[Naht:un] o dei [Schraube:pl] in mezzo"),
    "{name}, Ausweichen des Stegs": "{name}, sbandamento [Steg:del]",
    "{name}, Biegung der Wand": "{name}, [Biegung:sg] della faccia",
    "{name}, Fliessen des Stegs": "{name}, snervamento [Steg:del]",
    "{name}, Schub neben der Naht": "{name}, [Schub:sg] accanto [Naht:al]",
    "{n} {n:Schraube|Schrauben} {name}": "{n} {n:[Schraube:sg]|[Schraube:pl]} {name}",
    "{ort}, ohne die Löcher": "{ort}, senza [Aussparung:i]",
    "{teil} an {an}": "{teil} su {an}",
    "{teil}, zwischen {von:.0f} und {bis:.0f} mm": "{teil}, tra {von:.0f} e {bis:.0f} mm",
    "{teil}, {x:.0f} mm vom Anfang": "{teil}, a {x:.0f} mm dall’inizio",
    (
        "«{name}»: die Kraft hat hier zwei Wege. Wie sie sich teilt, sagt das Gleichgewicht allein"
        " nicht."):
        (
            "«{name}»: qui la forza ha due percorsi. Come si divide, [Gleichgewicht:il] da solo "
            "non lo dice."),
    (
        "«{name}»: die Naht liegt auf einer einzigen Linie und trägt um sie kein Moment. Eine "
        "zweite Kante schweissen."):
        (
            "«{name}»: [Naht:il] sta su una sola linea e attorno a essa non porta [Moment:nessun]."
            " Saldare un secondo [Kante:sg]."),
    (
        "«{name}»: die Schrauben stehen in einer einzigen Linie und tragen um sie kein Moment. "
        "Eine zweite Reihe setzen."):
        (
            "«{name}»: [Schraube:i] stanno su una sola linea e attorno a essa non portano "
            "[Moment:nessun]. Aggiungere una seconda fila."),
    (
        "«{name}»: die Schrauben ziehen an den Blechen und biegen sie. Was die Bleche dabei tragen"
        " und wie viel Kraft das den Schrauben zusätzlich bringt, ist nicht geprüft."):
        (
            "«{name}»: [Schraube:i] tirano le [Blech:pl] e le inflettono. Ciò che le [Blech:pl] "
            "sopportano e quanta forza in più ne ricevono [Schraube:i] non è verificato."),
    (
        "«{name}»: eine Kraft trifft quer auf «{teil}». Wie sie sich dort örtlich verteilt, ist "
        "nicht geprüft."):
        (
            "«{name}»: una forza arriva perpendicolarmente su «{teil}». Come si distribuisce lì "
            "localmente non è verificato."),
    "«{name}»: eine einzelne Schraube trägt kein Moment. Mindestens zwei setzen.":
        "«{name}»: un solo [Schraube:sg] non porta [Moment:nessun]. Metterne almeno due.",
    "«{teil}» ist ein Stab: Nähte längs «Oben» und «Unten» gibt es nur an einem Blech.":
        "«{teil}» è [Stab:un]: le [Naht:pl] lungo «Alto» e «Basso» esistono solo su [Blech:un].",
    (
        "«{teil}» ist hier Klasse 4: sein Blech beult, bevor es fliesst. Das rechnet die App "
        "«Querschnittsanalyse», dieser Nachweis nicht."):
        (
            "«{teil}» è qui di tipo 4: la sua [Blech:sg] si imbozza prima di snervarsi. Lo calcola"
            " l’app «[Querschnittsanalyse:Sg]», non questo controllo."),
    (
        "«{teil}» liegt mit seiner Kante «{kante}» nicht an «{an}» an: dort braucht eine Naht "
        "mindestens {ab:.0f} mm."):
        (
            "«{teil}» non tocca «{an}» con il suo [Kante:sg] «{kante}»: lì [Naht:un] richiede "
            "almeno {ab:.0f} mm."),
    "«{teil}»: noch keine Kante für die Naht gewählt.":
        "«{teil}»: nessuno [Kante:sg] ancora scelto per [Naht:il].",
    (
        "α ist die Steigung, φ die Drehung im Grundriss. Mit α = 90° steht eine Stütze, ihr Steg "
        "in der Bildebene"):
        (
            "α dice quanto sale, φ di quanto è girato visto dall’alto. Con α = 90° [Stütze:un] sta"
            " in piedi, la sua [Steg:sg] parallela all’immagine"),
    "Widerstand gegen Verdrehen: Moment durch Schubspannung":
        "[Widerstand:Sg] a [Torsion:sg]: [Moment:sg] diviso per [Schubspannung:sg]",
    "ρ dreht den Querschnitt: ein Blech, das ungedreht steht, liegt mit ρ = 90° flach":
        (
            "ρ gira [Querschnitt:il]: [Blech:un] che sta in piedi se non è girata, con ρ = 90° è "
            "di piatto"),
    (
        "hängt ein Teil doppelt, sagt das Gleichgewicht allein nicht, wie viel wo durchgeht. Diese"
        " Fugen bleiben offen"):
        (
            "se un pezzo è tenuto in due punti, [Gleichgewicht:il] da solo non dice quanto passa "
            "dove. Queste giunzioni restano aperte"),
    "Streifen um die Schrauben: neben den äussersten je 1.5 · d_0, höchstens bis zum Rand":
        (
            "Striscia attorno ai [Schraube:pl]: 1.5 · d_0 accanto a quelli estremi, al massimo "
            "fino [Rand:al]"),
    (
        "Der Block, der bis zum Rand neben den Schrauben abreisst und nur auf einer Seite geschert"
        " ist"):
        (
            "Il blocco che si strappa fino [Rand:al] accanto [Schraube:ai] ed è tagliato solo da "
            "un lato"),
    (
        "Die Löcher liegen neben der Mitte: die Schwerachse rückt um {x:.1f} mm, und die Momente "
        "gelten um sie."):
        (
            "[Aussparung:I] sono accanto al centro: [Schwerachse:il] si sposta di {x:.1f} mm, e "
            "[Moment:i] si riferiscono a esso."),
    (
        "Zieht eine Kraft an zwei Blechen, die flach aufeinander liegen, richten sie sich auf: ihr"
        " Versatz biegt sie dann nicht quer. Drückt sie, zählt er ganz. Ein eigenes Moment zählt "
        "immer."):
        (
            "Se una forza tira due [Blech:pl] appoggiate di piatto l’una sull’altra, esse si "
            "raddrizzano: il loro scostamento allora non le inflette lateralmente. Se spinge, "
            "conta per intero. [Moment:Un] proprio conta sempre."),
    "{teil}, so breit wie die Naht an «{an}»": "{teil}, largo quanto [Naht:il] a «{an}»",
    "{teil}, zwischen {von:.0f} und {bis:.0f} mm über dem unteren Rand":
        "{teil}, tra {von:.0f} e {bis:.0f} mm sopra [Rand:il] inferiore",
    "{teil}, {x:.0f} mm über dem unteren Rand": "{teil}, a {x:.0f} mm sopra [Rand:il] inferiore",
    (
        "«{name}»: das Blech ist fast so breit wie die Wand, auf der es steht. Was dann ihre "
        "Ränder tragen, ist nicht geprüft."):
        (
            "«{name}»: [Blech:il] è larga quasi quanto la faccia su cui poggia. Che cosa portano "
            "allora [Rand:i] di quella faccia non è verificato."),
    (
        "«{name}»: eine Kraft geht in den Rand von «{teil}». Wie sie sich von dort verteilt, ist "
        "nicht geprüft."):
        (
            "«{name}»: una forza entra [Rand:nel] di «{teil}». Come si distribuisce da lì non è "
            "verificato."),
    (
        "«{teil}» liegt an «{an}» nur zum Teil an. Wie viel sein Querschnitt dort noch trägt, ist "
        "nicht geprüft."):
        (
            "«{teil}» tocca «{an}» solo in parte. Quanto porti ancora lì la sua [Querschnitt:sg] "
            "non è verificato."),
    (
        "Von der Stelle, die es hält, so weit der Druck reicht, mit den gedrückten Blechen, die in"
        " seiner Ebene anschliessen"):
        (
            "Dal punto che la tiene, fin dove arriva la compressione, con le [Blech:pl] compresse "
            "che seguono nella sua stessa giacitura"),
    "Am Halt": "All’appoggio",
    "stossartig": "di tipo impulsivo",
    "Am meisten bekommt eine Schraube in «{name}»: {F}, mit {M} in den Schrauben.":
        "[Schraube:Il] più sollecitato lo è in «{name}»: {F}, con {M} nei [Schraube:pl].",
    "Der Hebelarm von der Naht zu den Schrauben ist {z}.":
        "[Hebelarm:Il] tra [Naht:il] e [Schraube:i] è {z}.",
    (
        "Hervorgehoben ist die Fläche, die drückt: neben Flansch und Steg reicht sie höchstens {c}"
        " weit."):
        (
            "Evidenziata è l’area che preme: accanto [Flansch:al] e [Steg:al] si estende al "
            "massimo per {c}."),
    "In der Mitte belastet trägt sie {N}.": "Caricata al centro, porta {N}.",
    (
        "Die strichpunktierte Linie ist die Systemlinie. An der hintersten Schraube trägt das "
        "Knotenblech auf der Breite {b}."):
        (
            "La linea a tratto e punto è [Systemlinie:il]. Presso [Schraube:il] più arretrato, "
            "[Knotenblech:il] porta sulla larghezza {b}."),
    "Am meisten bekommt eine Schraube in «{name}»: {F}.":
        "[Schraube:Un] riceve di più in «{name}»: {F}.",
    "Die Platte ist {b} breit und kragt neben dem Steg {a} bis zu den Schrauben aus.":
        "[Stirnplatte:Il] è larga {b} e sporge di {a} accanto [Steg:al] fino [Schraube:ai].",
    "Am Trägersteg bekommt eine Schraube am meisten in «{name}»: {F}, mit {M} in allen zusammen.":
        (
            "[Steg:Sul] [Träger:del] [Schraube:un] riceve di più in «{name}»: {F}, con {M} in "
            "tutti insieme."),
    (
        "Am tragenden Bauteil bekommt eine am meisten in «{name}»: {F}, mit {M} in den Schrauben "
        "eines Winkels."):
        (
            "[Bauteil:Sul] portante riceve di più in «{name}»: {F}, con {M} nei [Schraube:pl] di "
            "[Winkelprofil:un]."),
    "Am meisten bekommt ein Stift in «{name}»: {F}, mit {M} in allen zusammen.":
        "Un mezzo di unione riceve di più in «{name}»: {F}, con {M} in tutti insieme.",
    "Der Hebelarm vom Gelenk zu den Stiften ist {z}.":
        "[Hebelarm:Il] tra [Gelenk:il] e i mezzi di unione è {z}.",
    "Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen auf einer Seite.":
        "[Schraube:Un] è più sollecitato in «{name}»: {F}, con {M} in tutti quelli di un lato.",
    (
        "Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu den Bolzen "
        "ist {z}."):
        (
            "È rappresentata la metà destra della giunzione. [Hebelarm:Il] dal suo centro "
            "[Schraube:ai] è {z}."),
    "Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen zusammen.":
        "[Schraube:Un] è più sollecitato in «{name}»: {F}, con {M} in tutti insieme.",
    "Hervorgehoben ist die Fläche, die drückt: {b} breit und {l} lang.":
        "È evidenziata la superficie che preme: larga {b} e lunga {l}.",
    "Hervorgehoben ist die Stirn, die drückt. Das Vorholz schert auf {a} ab.":
        "È evidenziata la testa che preme. La sporgenza cede per [Schub:sg] su {a}.",
    "Am meisten Zug bekommen die Anker in «{name}»: {T_Ed} auf einer Seite, {F} je Anker.":
        (
            "[Ankerschraube:I] ricevono la trazione maggiore in «{name}»: {T_Ed} da un lato, {F} "
            "per [Ankerschraube:sg]."),
    "Hervorgehoben sind die Streifen, die unter den Flanschen drücken: jeder trägt {C}.":
        "In evidenza le strisce che premono sotto [Flansch:i]: ciascuna porta {C}.",
    "Durch die Fuge gehen im Streifen {A}, auf alle Lagen zusammen.":
        "Nella striscia attraversano il giunto {A}, tutti gli strati insieme.",
    "Der Stützenschuh ist nicht gezeichnet: seine Form steht im Datenblatt.":
        "Il portapilastro non è disegnato: la sua forma è nella scheda tecnica.",
    (
        "Hervorgehoben ist die Fläche, die drückt: neben der Stütze reicht sie höchstens {c} weit."
        " Sie trägt {N}."):
        (
            "In evidenza la superficie che preme: accanto [Stütze:al] si estende al massimo per "
            "{c}. Porta {N}."),
    "Unter der Schwelle tragen Mörtel und Beton {N} im Streifen.":
        "Sotto [Schwelle:il], [Mörtel:sg] e [Beton:sg] portano {N} nella striscia.",
    "Die Anker sind nur angedeutet: ihre Form steht im Datenblatt.":
        "[Verankerung:I] sono solo accennati: la loro forma è nella scheda tecnica.",
    (
        "Am meisten bekommt ein Flansch des Trägers in «{name}»: {H}. Im Schubfeld der Stütze "
        "wirkt dann {V}."):
        (
            "[Flansch:Un] [Träger:del] riceve di più in «{name}»: {H}. [Schubfeld:Nel] "
            "[Stütze:del] agisce allora {V}."),
    (
        "Am meisten bekommen die Laschen an einem Flansch in «{name}»: {F}. Den Schrauben am Steg "
        "bleiben {V} und {M}."):
        (
            "[Lasche:I] su [Flansch:un] ricevono di più in «{name}»: {F}. [Schraube:Ai] [Steg:sul]"
            " restano {V} e {M}."),
    (
        "In «{name}» gehen {N} durch die Fuge von Stück zu Stück. Die Laschen halten quer {V} und "
        "tragen das Moment {M}."):
        (
            "In «{name}» {N} passa per contatto da un pezzo all’altro. [Lasche:I] tengono {V} "
            "trasversalmente e portano [Moment:il] {M}."),
    "Am meisten bekommen die Schrauben in «{name}»: {druck} Druck je Schraube.":
        "Le viti ricevono di più in «{name}»: {druck} di compressione per vite.",
    "Am meisten bekommen die Schrauben in «{name}»: {zug} Zug je Schraube.":
        "Le viti ricevono di più in «{name}»: {zug} di trazione per vite.",
    "Am meisten bekommen die Schrauben in «{name}»: {zug} Zug und {druck} Druck je Schraube.":
        (
            "Le viti ricevono di più in «{name}»: {zug} di trazione e {druck} di compressione per "
            "vite."),
    (
        "Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit {M} in allen "
        "zusammen."):
        "I due chiodi di un punto ricevono di più in «{name}»: {F}, con {M} in tutti insieme.",
    "Der Hebelarm vom Gelenk zu den Nägeln ist {z}. Ein Nagel steckt {s} tief im Holz.":
        "[Hebelarm:Il] tra [Gelenk:il] e i chiodi è {z}. Un chiodo penetra {s} [Holz:nel].",
    (
        "Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit {M} in allen auf "
        "einer Seite."):
        (
            "I due chiodi di un punto ricevono di più in «{name}»: {F}, con {M} in tutti quelli di"
            " un lato."),
    (
        "Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu den Nägeln "
        "ist {z}. Ein Nagel steckt {s} tief im Stab."):
        (
            "È rappresentata la metà destra della giunzione. [Hebelarm:Il] dal suo centro ai "
            "chiodi è {z}. Un chiodo penetra {s} [Stab:nel]."),
    (
        "Das Blechteil ist nur angedeutet: wie dick es ist und wo genau seine Nägel sitzen, steht "
        "im Datenblatt."):
        (
            "Il pezzo di [Blech:sg] è solo accennato: lo spessore e la posizione esatta dei chiodi"
            " sono nella scheda tecnica."),
    "Hervorgehoben ist die Fläche, die drückt: sie trägt {N}. Der Steg darüber leitet {F} ein.":
        "È evidenziata l’area che preme: porta {N}. [Steg:Il] sopra introduce {F}.",
    (
        "In der Ansicht zeigt die Linie, wie die Last in die Stütze geht; oben hält sie das "
        "Zugband mit {A}. Die Bügel sind nicht gezeichnet."):
        (
            "Di fianco, la linea mostra come [Last:il] passa nel [Stütze:sg]; in alto lo trattiene"
            " [Zugband:il] con {A}. Le [Bügel:pl] non sono disegnate."),
    (
        "In der Ansicht zeigt die Linie, wie die Auflagerkraft nach oben zu den Bügeln geht. Diese"
        " haben zusammen {A}, das Zugband der Nase {B}. Die übrigen Bügel sind nicht gezeichnet."):
        (
            "Di fianco, la linea mostra come [Auflagerkraft:il] sale alle [Bügel:pl]. Queste hanno"
            " in totale {A}, [Zugband:il] del dente {B}. Le altre [Bügel:pl] non sono disegnate."),
    (
        "Im Schnitt zeigt die Linie, wo die Querkraft angreift. Die Bolzen halten {h} tief, und "
        "der Beton bricht mit ihnen bis {c} daneben aus."):
        (
            "[Schnitt:Nel] la linea mostra dove agisce [Querkraft:il]. I pioli tengono a {h} di "
            "profondità, e [Beton:il] si stacca con loro fino a {c} di lato."),
    (
        "Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten ebenso auf der anderen Seite: "
        "die zwei Kräfte liegen {z} auseinander."):
        (
            "In alto [Stütze:il] preme contro [Wand:il] su un’altezza di {h}, e lo stesso in basso"
            " dall’altro lato: le due forze distano {z}."),
    (
        "Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten geht die Kraft am Fuss in die "
        "Platte: die zwei liegen {z} auseinander."):
        (
            "In alto [Stütze:il] preme contro [Wand:il] su un’altezza di {h}; in basso la forza va"
            " nella platea al piede: le due distano {z}."),
    "Unter dem Knoten wirkt in der Stütze {N}, zwischen den Anschlüssen höchstens {V}.":
        "Sotto [Knoten:il] agisce {N} [Stütze:nel]; tra gli attacchi al massimo {V}.",
    (
        "Die strichpunktierte Linie ist die Systemlinie. Am Anfang des Rohrs trägt das Knotenblech"
        " auf der Breite {b}."):
        (
            "La linea a tratto e punto è [Systemlinie:il]. All’inizio [Rohr:del], [Knotenblech:il]"
            " porta sulla larghezza {b}."),
    "Am meisten geht in «{name}» durch eine Fuge: {F}.":
        "In «{name}» la forza più grande in una giunzione è {F}.",
}
