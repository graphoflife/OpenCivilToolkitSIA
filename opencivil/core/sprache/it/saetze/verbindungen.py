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
    (
        "Stahl–Stahl, gelenkig: ein Blech an Stütze oder Hauptträger geschweisst, der Steg des "
        "Trägers daran geschraubt"):
        (
            "Acciaio–acciaio, incernierato: [Blech:un] saldata a [Stütze:un] o a [Träger:un] "
            "principale, [Steg:il] [Träger:del] vi è bullonata"),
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
}
