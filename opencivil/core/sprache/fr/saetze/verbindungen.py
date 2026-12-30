# Die Sätze aus opencivil/verbindungen/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Ab Oberkante": "Depuis l’arête supérieure",
    "Abstand der Schrauben nebeneinander": "Entraxe horizontal [Schraube:des]",
    "Abstand der Schrauben übereinander": "Entraxe vertical [Schraube:des]",
    "Abstände der Schrauben": "Distances [Schraube:des]",
    "Am äussersten Punkt der Naht.": "Au point extrême [Naht:du].",
    "An der Naht": "À [Naht:le]",
    "Angaben zur Verbindung": "Données de l’assemblage",
    "Auf halber Höhe des Trägers": "À mi-hauteur [Träger:du]",
    "Beide zusammen, linear": "Les deux ensemble, linéairement",
    "Beides": "Les deux",
    "Beidseits des Blechs, über seine ganze Höhe":
        "Des deux côtés [Blech:du], sur toute sa hauteur",
    "Blech und Naht": "[Blech:Sg] et [Naht:sg]",
    "Blech und Naht tragen V · z, die Schrauben nur V":
        "[Blech:Le] et [Naht:le] reprennent V · z, [Schraube:les] seulement V",
    "Blechdicke": "Épaisseur [Blech:du]",
    (
        "Das Blech ist {h_p:.0f} mm hoch, der Steg des {profil} ist aber nur über {platz:.0f} mm "
        "gerade."):
        (
            "[Blech:Le] mesure {h_p:.0f} mm de haut, mais [Steg:le] du {profil} n’est droite que "
            "sur {platz:.0f} mm."),
    (
        "Das Blech sitzt {versatz:.0f} mm neben der Achse des Trägers: eine Normalkraft bringt "
        "dazu das Moment N · {versatz:.0f} mm in Schrauben und Naht."):
        (
            "[Blech:Le] se trouve à {versatz:.0f} mm de [Achse:le] [Träger:du] : [Normalkraft:un] "
            "ajoute donc [Moment:le] N · {versatz:.0f} mm dans [Schraube:les] et [Naht:le]."),
    "Das Blech steht auf dem Flansch, in der Ebene des Stegs":
        "[Blech:Le] est posée sur [Flansch:le], dans le plan [Steg:du]",
    "Das Blech steht auf dem Steg, zwischen den Flanschen der Stütze":
        "[Blech:Le] est posée sur [Steg:le], entre [Flansch:les] [Stütze:du]",
    "Das Blech steht auf dem Steg, zwischen den Flanschen des Hauptträgers":
        "[Blech:Le] est posée sur [Steg:le], entre [Flansch:les] [Träger:du] principale",
    "Das Gelenk kann an der Naht oder in den Schrauben liegen: beide tragen V · z, je für sich.":
        (
            "[Gelenk:Le] peut se trouver à [Naht:le] ou dans [Schraube:les] : les deux reprennent "
            "V · z, chacun pour soi."),
    "Das Gelenk liegt an der Naht: die Schrauben tragen V · z.":
        "[Gelenk:Le] se trouve à [Naht:le] : [Schraube:les] reprennent V · z.",
    "Das Gelenk liegt in den Schrauben: Blech und Naht tragen V · z.":
        "[Gelenk:Le] se trouve dans [Schraube:les] : [Blech:le] et [Naht:le] reprennent V · z.",
    "Das Knicken des Blechs unter Druck.": "[Knicken:Le] [Blech:du] en compression.",
    "Der Abstand {zeichen} ist für {groesse} zu klein: mindestens {ab:.0f} mm ({stelle}).":
        "La distance {zeichen} est trop petite pour {groesse} : au moins {ab:.0f} mm ({stelle}).",
    "Der Anschluss ist länger als 15 · d": "L’assemblage est plus long que 15 · d",
    (
        "Der Stahl ist fester als das Schweissgut: f_uE muss mindestens {f_u:.0f} N/mm² sein "
        "({stelle})."):
        (
            "L’acier est plus résistant que le métal d’apport : f_uE doit valoir au moins "
            "{f_u:.0f} N/mm² ({stelle})."),
    "Der Versatz zwischen der Mitte des Stegs und der Mitte des Blechs.":
        "Le décalage entre le milieu [Steg:du] et le milieu [Blech:du].",
    (
        "Der {traeger} passt nicht zwischen die Flansche des {profil}: dort sind {platz:.0f} mm "
        "frei, er braucht {breit:.0f} mm. Ein Spalt g ab {vor:.0f} mm lässt ihn davor enden."):
        (
            "Le {traeger} n’entre pas entre [Flansch:les] du {profil} : il y a {platz:.0f} mm de "
            "libre, il lui faut {breit:.0f} mm. Avec un jeu g à partir de {vor:.0f} mm, il "
            "s’arrête devant."),
    "Dicke der Kehlnaht, auf jeder Seite des Blechs":
        "Épaisseur [Kehlnaht:du], de chaque côté [Blech:du]",
    "Dicke des Fahnenblechs": "Épaisseur [Fahnenblech:du]",
    "Die Masse passen nicht zusammen.": "Les dimensions ne vont pas ensemble.",
    (
        "Die Naht ist schwächer als das Blech: erst ab a = {voll:.1f} mm fliesst das Blech vor "
        "ihr. Verdreht sich der Träger stark, reisst sie zuerst."):
        (
            "[Naht:Le] est plus faible que [Blech:le] : ce n’est qu’à partir de a = {voll:.1f} mm "
            "que [Blech:le] plastifie avant elle. Si [Träger:le] tourne fortement, [Naht:le] se "
            "rompt en premier."),
    (
        "Die Schrauben scheren ab, bevor sich ein Loch weitet: der Anschluss kann sich wenig "
        "verdrehen. Dünnere Bleche oder stärkere Schrauben machen ihn weicher."):
        (
            "[Schraube:Les] se cisaillent avant qu’un trou ne s’ovalise : l’assemblage peut peu "
            "tourner. Des [Blech:pl] plus minces ou des [Schraube:pl] plus résistants le rendent "
            "plus souple."),
    "Die Schrauben tragen V · z, die Naht nur V":
        "[Schraube:Les] reprennent V · z, [Naht:le] seulement V",
    "Die Stütze selbst, auch ihr Moment aus dem Anschluss neben ihrer Achse.":
        (
            "[Stütze:Le] elle-même, y compris son [Moment:sg] dû à l’assemblage à côté de son "
            "[Achse:sg]."),
    "Eigene Abstände": "Distances propres",
    "Eigene Lage": "Position propre",
    (
        "Eine Kehlnaht ist in der Regel höchstens 0.7-mal so dick wie das dünnere Teil, hier "
        "{bis:.1f} mm ({stelle})."):
        (
            "[Kehlnaht:Un] a en règle générale au plus 0.7 fois l’épaisseur de la pièce la plus "
            "mince, ici {bis:.1f} mm ({stelle})."),
    "Eine Lochreihe: das Übliche, der Träger kann sich gut verdrehen":
        "Une file de trous : la solution courante, [Träger:le] peut bien tourner",
    "Eine Naht unter {ab:.0f} mm Länge zählt nicht ({stelle}).":
        "[Naht:Un] de moins de {ab:.0f} mm de long ne compte pas ({stelle}).",
    "Ende des Blechs": "Extrémité [Blech:du]",
    "Ende des Trägers": "Extrémité [Träger:du]",
    "Ermüdung, Erdbeben und Brand.": "Fatigue, [Erdbeben:sg] et [Brand:sg].",
    "Flansch der Stütze": "[Flansch:Sg] [Stütze:du]",
    "Frei, ab den Mindestabständen der Tabelle 17":
        "Libres, à partir des distances minimales du tableau 17",
    "Für Teile dieser Dicke empfiehlt die Norm eine Kehlnaht ab {ab:.0f} mm ({stelle}).":
        (
            "Pour des pièces de cette épaisseur, [Norm:le] recommande [Kehlnaht:un] à partir de "
            "{ab:.0f} mm ({stelle})."),
    "Gewinde": "Filetage",
    "Grösste Normalspannung im Blech": "[Spannung:Sg] normale maximale dans [Blech:le]",
    "Hebelarm von der Naht zu den Schrauben": "[Hebelarm:Sg] entre [Naht:le] et [Schraube:les]",
    "Höhe des Blechs": "Hauteur [Blech:du]",
    "Im Steg beidseits des Blechs.": "Dans [Steg:le], des deux côtés [Blech:du].",
    "Im vollen Querschnitt des Blechs.": "Dans [Querschnitt:le] entière [Blech:du].",
    "In den Schrauben": "Dans [Schraube:les]",
    "In der Mitte": "Au milieu",
    "In der Regel 510 N/mm²; für S460 mindestens so viel wie der Stahl":
        "En règle générale 510 N/mm² ; pour le S460, au moins autant que l’acier",
    "In der am stärksten belasteten Schraube.": "Dans [Schraube:le] le plus sollicité.",
    "Je Naht am äussersten Punkt, aus N und M": "Par [Naht:sg] au point extrême, due à N et M",
    "Je Naht aus V": "Par [Naht:sg], due à V",
    "Kehlnaht": "[Kehlnaht:Sg]",
    "Kippen des Trägers: das Blech hält ihn nur, wo es sitzt.":
        "[Kippen:Le] [Träger:du] : [Blech:le] ne la tient que là où elle se trouve.",
    "Kraft der am stärksten belasteten Schraube": "Force [Schraube:du] le plus sollicité",
    "Kraft je Länge gegen Widerstand der Naht":
        "Force par longueur contre [Widerstand:sg] [Naht:du]",
    "Lochleibung": "[Lochleibung:Sg]",
    "Lässt den Träger sich verdrehen und gleicht Toleranzen aus":
        "Permet à [Träger:le] de tourner et compense les tolérances",
    "M an der Naht [kNm]": "M à [Naht:le] [kNm]",
    "M in den Schrauben [kNm]": "M dans [Schraube:les] [kNm]",
    "Massgebend: {ort}.": "Déterminant : {ort}.",
    "Mit dem Abstand von der Oberkante des Trägers":
        "Avec la distance depuis l’arête supérieure [Träger:du]",
    "Nach Tabelle 17 der SIA 263, zu jedem Rand das grössere e_1":
        "Selon le tableau 17 de la SIA 263, le plus grand e_1 vers chaque [Rand:sg]",
    "Nebeneinander": "Côte à côte",
    "Nicht geprüft": "Non vérifié",
    "Querkraft gegen Schubwiderstand": "[Querkraft:Sg] contre [Widerstand:sg] au [Schub:sg]",
    "Querschnitt des Schafts": "[Querschnitt:Sg] de la tige",
    "Rand oben, unten": "[Rand:Sg] en haut, en bas",
    "Randabstand im Blech oben und unten":
        "Distance au [Rand:sg] dans [Blech:le], en haut et en bas",
    "Randabstand im Blech zu seinem Ende": "Distance dans [Blech:le] jusqu’à son extrémité",
    "Randabstand im Steg zum Ende des Trägers":
        "Distance dans [Steg:le] jusqu’à l’extrémité [Träger:du]",
    "Regelabstände": "Distances usuelles",
    "Resultierende je Länge": "Résultante par longueur",
    "Schaft": "Tige",
    "Schnitt durch das Blech": "[Schnitt:Sg] à travers [Blech:le]",
    "Schrauben und Naht je mit ihrem ungünstigen Moment, auf der sicheren Seite":
        (
            "[Schraube:Pl] et [Naht:sg] chacun avec son [Moment:sg] défavorable, du côté de la "
            "sécurité"),
    "Schraubenbild": "[Schraubenbild:Sg]",
    "Schub durch die Lochreihe": "[Schub:Sg] à travers la file de trous",
    "Schub im Steg beidseits des Blechs": "[Schub:Sg] dans [Steg:le] des deux côtés [Blech:du]",
    "Schubspannung im Blech, gleichmässig verteilt":
        "[Schubspannung:Sg] dans [Blech:le], uniformément répartie",
    "Schweissgut": "Métal d’apport",
    "Spalt zwischen dem Träger und dem tragenden Bauteil":
        "Jeu entre [Träger:le] et [Bauteil:le] porteur",
    "Spalt|fahnenblech": "Jeu",
    "Spannung im Blech": "[Spannung:Sg] dans [Blech:le]",
    "Steg am Blech": "[Steg:Sg] près [Blech:du]",
    "Steg der Stütze": "[Steg:Sg] [Stütze:du]",
    "Steg des Trägers": "[Steg:Sg] [Träger:du]",
    "Steg eines Hauptträgers": "[Steg:Sg] [Träger:de] principale",
    "Tragendes Bauteil": "[Bauteil:Sg] porteur",
    "Unter Druck kann das Blech ausknicken – das ist hier nicht geprüft.":
        "En compression, [Blech:le] peut flamber – ce n’est pas vérifié ici.",
    (
        "V greift um den Hebelarm z neben der Naht an. Liegt das Gelenk an der Naht, tragen die "
        "Schrauben das Moment, liegt es in den Schrauben, tragen es Blech und Naht. «Beides» "
        "rechnet beide Fälle"):
        (
            "V agit à côté [Naht:du], avec [Hebelarm:le] z. Si [Gelenk:le] se trouve à [Naht:le], "
            "[Schraube:les] reprennent [Moment:le] ; si elle se trouve dans [Schraube:les], "
            "[Blech:le] et [Naht:le] le reprennent. « Les deux » calcule les deux cas"),
    "Vergleichsspannung": "[Spannung:Sg] de comparaison",
    "Vergleichsspannung gegen Streckgrenze":
        "[Spannung:Sg] de comparaison contre [Fliessgrenze:sg]",
    "Von der Oberkante des Trägers zum Blech": "De l’arête supérieure [Träger:du] à [Blech:le]",
    "Was": "Quoi",
    "Was wo wirkt": "Ce qui agit où",
    (
        "Zug, Druck oder ein Moment an der Naht biegen den Steg quer – dafür gibt die SIA 263 "
        "keine Formel, und das ist hier nicht geprüft."):
        (
            "Une traction, une compression ou [Moment:un] à [Naht:le] fléchissent [Steg:le] "
            "transversalement – la SIA 263 ne donne pas de formule pour cela, et ce n’est pas "
            "vérifié ici."),
    "Zugfestigkeit des Schweissguts": "[Zugfestigkeit:Sg] du métal d’apport",
    "Zwei Lochreihen nebeneinander: mehr Schrauben, aber steifer":
        "Deux files de trous côte à côte : plus de [Schraube:pl], mais plus rigide",
    "das Blech ist so hoch, wie die Schrauben mit ihren Randabständen es brauchen":
        (
            "[Blech:le] est aussi haute que l’exigent [Schraube:les] avec leurs distances aux "
            "[Rand:pl]"),
    "die Dicke der Naht, nicht ihre Schenkellänge; sie liegt auf beiden Seiten des Blechs":
        (
            "l’épaisseur [Naht:du], non la longueur de son côté ; elle se trouve des deux côtés "
            "[Blech:du]"),
    (
        "die Normalkraft, Zug ist positiv. Unter Druck prüft die App das Knicken des Blechs nicht "
        "und sagt es"):
        (
            "[Normalkraft:le], positif en traction. En compression, l’app ne vérifie pas "
            "[Knicken:le] [Blech:du] et le dit"),
    "die Querkraft; ihr Vorzeichen spielt keine Rolle":
        "[Querkraft:le] ; son signe ne joue aucun rôle",
    "die Schraube schert durch ihr Gewinde: der kleinere Querschnitt zählt":
        (
            "[Schraube:le] se cisaille dans son filetage : c’est la plus petite [Querschnitt:sg] "
            "qui compte"),
    "die Stütze oder der Hauptträger, ein I-Profil mit eigenem Stahl":
        "[Stütze:le] ou [Träger:le] principale, un [Profil:sg] en I avec son propre acier",
    (
        "dürfen kleiner sein als die üblichen, aber nicht kleiner als die Mindestabstände: ein zu "
        "kleiner steht im Bild rot"):
        (
            "peuvent être plus petites que les usuelles, mais pas plus petites que les distances "
            "minimales : une distance trop petite apparaît en rouge dans l’image"),
    "ein Block reisst aus, unter V": "un bloc s’arrache, sous V",
    "ein Block reisst aus, unter Zug": "un bloc s’arrache, sous traction",
    "je Kombination die Bemessungswerte am Ende des Trägers":
        "par combinaison, [Bemessungswert:les] à l’extrémité [Träger:du]",
    "vom Ende des Trägers zur ersten Schraube":
        "de l’extrémité [Träger:du] au premier [Schraube:sg]",
    "vom Rand des Blechs zur Schraube: oben und unten, und zu seinem Ende":
        "du [Rand:sg] [Blech:du] [Schraube:au] : en haut et en bas, et vers son extrémité",
    "was angeschlossen wird, ein I-Profil": "ce qui est assemblé, un [Profil:sg] en I",
    "zwischen den Schrauben: übereinander und nebeneinander":
        "entre [Schraube:les] : l’un au-dessus de l’autre et côte à côte",
    "{blech}, in der Lochreihe": "{blech}, dans la file de trous",
    "{blech}: Biegung in der Lochreihe": "{blech} : [Biegung:sg] dans la file de trous",
    "{blech}: Fläche ohne die Löcher": "{blech} : aire sans les trous",
    "{blech}: Widerstandsmoment ohne die Löcher": "{blech} : [Widerstandsmoment:sg] sans les trous",
    "{blech}: Zug in der Lochreihe": "{blech} : traction dans la file de trous",
    "{blech}: beide Richtungen zusammen": "{blech} : les deux directions ensemble",
    "{blech}: {riss}": "{blech} : {riss}",
    "Übereinander": "L’un au-dessus de l’autre",
    "Üblich": "Usuel",
    "Abscheren der Schrauben": "[Schub:Sg] des [Schraube:pl]",
    "Das Gewinde reicht bis in die Fuge: der Spannungsquerschnitt trägt":
        (
            "Le filetage atteint le plan de [Schub:sg] : c’est la [Querschnitt:sg] résistante qui "
            "travaille"),
    "In der Fuge liegt der glatte Schaft: der volle Querschnitt trägt":
        "La tige lisse se trouve dans le plan de [Schub:sg] : [Querschnitt:le] entière travaille",
    (
        "M16 bis M24 in 8.8, das Gewinde in der Scherfuge; die Schrauben gehen einschnittig durch "
        "Steg und Blech"):
        (
            "M16 à M24 en 8.8, le filetage dans le plan de [Schub:sg] ; [Schraube:les] traversent "
            "[Steg:le] et [Blech:le] en simple [Schub:sg]"),
    "Riss durch die Löcher": "[Bruch:Sg] à travers les trous",
    "Scherwiderstand einer Schraube, je Fuge":
        "[Widerstand:Sg] au [Schub:sg] par [Schraube:sg] et par plan de [Schub:sg]",
    "Scherwiderstand, abgemindert": "[Widerstand:Sg] au [Schub:sg], réduite",
    "Schraubenkraft gegen Scherwiderstand":
        "Force [Schraube:du] contre [Widerstand:sg] au [Schub:sg]",
    "Spannungsquerschnitt {groesse}": "[Querschnitt:Sg] résistante {groesse}",
    "Widerstand einer Kehlnaht je Länge, Schenkelschnitt":
        "[Widerstand:Sg] [Kehlnaht:de] par longueur, mesurée le long du côté",
    "Widerstand einer Kehlnaht je Länge, Wurzelschnitt":
        "[Widerstand:Sg] [Kehlnaht:de] par longueur, mesurée par la gorge",
    "Zugfestigkeit der Schraube, Klasse {klasse}":
        "[Zugfestigkeit:Sg] [Schraube:du], [Festigkeitsklasse:sg] {klasse}",
    "die Fuge liegt im glatten Schaft; das muss auf der Baustelle stimmen":
        (
            "le plan de [Schub:sg] se trouve dans la tige lisse ; cela doit être le cas sur le "
            "chantier"),
    "{blech}: Scherfläche, ohne Abzug der Löcher":
        "{blech} : aire de [Schub:sg], sans déduction des trous",
    (
        "{traeger} an {tragend}, {anschluss}: ein Fahnenblech mit {n} {n:Schraube|Schrauben} "
        "{schraube}, einschnittig."):
        (
            "{traeger} sur {tragend}, {anschluss} : [Fahnenblech:un] avec {n} {n:boulon|boulons} "
            "{schraube}, en simple [Schub:sg]."),
    "Der Hauptträger selbst, auch seine Verdrehung durch den einseitigen Anschluss.":
        (
            "[Träger:Le] principale elle-même, y compris sa [Torsion:sg] due à l’assemblage d’un "
            "seul côté."),
    "360 N/mm² für S235, 510 N/mm² für S355": "360 N/mm² pour S235, 510 N/mm² pour S355",
    (
        "Ab a/h = 0.7 braucht es keine Verstärkung gegen Querzug (nach Vorgabe, aus dem Anhang D.2"
        " geschlossen)."):
        (
            "À partir de a/h = 0.7, aucun renforcement contre [Querzug:le] n’est nécessaire (selon"
            " indication, déduit de l’annexe D.2)."),
    "Ab dieser Dicke trägt das Mittelholz voll":
        "À partir de cette épaisseur, [Holz:le] central porte pleinement",
    "Ab dieser Dicke trägt das Seitenholz voll":
        "À partir de cette épaisseur, [Holz:le] latéral porte pleinement",
    "Abstand der Reihen quer zur Faser": "Entraxe des rangées perpendiculairement au fil",
    "Abstände der Stabdübel": "Entraxes [Stabdübel:des]",
    (
        "Alle Kräfte hier gelten für das am stärksten belastete Blech: es bekommt {anteil:.0f} % "
        "der ganzen."):
        (
            "Toutes les forces ici valent pour [Blech:le] la plus sollicitée : elle reçoit "
            "{anteil:.0f} % du total."),
    "Anteil an der Höhe": "Part de la hauteur",
    "Auf halber Höhe des Holzes": "À mi-hauteur [Holz:du]",
    "Beiwerte und Durchmesser": "Coefficients et diamètres",
    "Biegewiderstand des Restquerschnitts": "[Biegewiderstand:Sg] de [Querschnitt:le] nette",
    "Bis zum Hirnholz": "Jusqu’[Hirnholz:au]",
    "Breite des Holzes": "Largeur [Holz:du]",
    "Breite eines Schlitzes": "Largeur d’une fente",
    "Das Blech ist höher als das Holz und steht daraus vor.":
        "[Blech:Le] est plus haute que [Holz:le] et en dépasse.",
    "Das Blech von {t:.0f} mm passt nicht in den Schlitz von {s:.0f} mm.":
        "[Blech:Le] de {t:.0f} mm n’entre pas dans la fente de {s:.0f} mm.",
    "Das Gelenk ist der Punkt, an dem V, N und M gelten":
        "[Gelenk:Le] est le point où V, N et M s’appliquent",
    "Das Holz neben dem Anschluss, auch sein Knicken und Kippen.":
        "[Holz:Le] à côté de l’assemblage, y compris son [Knicken:sg] et son [Kippen:sg].",
    "Das Holz zwischen den Blechen ist doppelt so dick wie aussen":
        "[Holz:Le] entre [Blech:les] est deux fois plus épais qu’à l’extérieur",
    "Das Knicken der Bleche unter Druck.": "[Knicken:Le] [Blech:des] en compression.",
    "Das Seitenholz ist dick genug": "[Holz:Le] latéral est assez épais",
    "Davon reisst das Holz auf": "Dont la part qui fend [Holz:le]",
    "Der Abstand {zeichen} im Blech ist zu klein: mindestens {ab:.0f} mm.":
        "La distance {zeichen} dans [Blech:le] est trop petite : au moins {ab:.0f} mm.",
    "Der Block hält hinten auf Zug, zwischen den Reihen":
        "Le bloc tient à l’arrière en traction, entre les rangées",
    "Des ganzen Anschlusses, mit der Holzfeuchte – für eine Feder im Balkensystem":
        (
            "De tout l’assemblage, avec l’humidité [Holz:du] – pour un ressort dans "
            "[Balkensystem:le]"),
    "Dicke des Mittelholzes": "Épaisseur [Holz:du] central",
    "Dicke des Seitenholzes": "Épaisseur [Holz:du] latéral",
    "Dicke eines Schlitzblechs": "Épaisseur d’[Schlitzblech:un]",
    (
        "Die Stabdübel sind gleich lang wie das Holz breit, das Holz ist vorgebohrt, und das Loch "
        "im Blech ist 1 mm grösser als der Stabdübel ({stelle})."):
        (
            "[Stabdübel:Les] sont aussi longues que [Holz:le] est large, [Holz:le] est prépercé, "
            "et le trou dans [Blech:le] est 1 mm plus grand que [Stabdübel:le] ({stelle})."),
    "Die Verstärkung nimmt den Querzug allein auf.": "Le renforcement reprend seul [Querzug:le].",
    (
        "Die oberste Reihe ist zu nah am Rand des Holzes: {ist:.0f} mm, es braucht mindestens "
        "{ab:.0f} mm ({stelle})."):
        (
            "La rangée supérieure est trop près [Rand:du] [Holz:du] : {ist:.0f} mm, il faut au "
            "moins {ab:.0f} mm ({stelle})."),
    (
        "Die unterste Reihe ist zu nah am Rand des Holzes: {ist:.0f} mm, es braucht mindestens "
        "{ab:.0f} mm ({stelle})."):
        (
            "La rangée inférieure est trop près [Rand:du] [Holz:du] : {ist:.0f} mm, il faut au "
            "moins {ab:.0f} mm ({stelle})."),
    "Drei Bleche: sechs Scherfugen je Stabdübel":
        "Trois [Blech:pl] : six plans de [Schub:sg] par [Stabdübel:sg]",
    "Druck und Biegung zusammen": "Compression et [Biegung:sg] ensemble",
    "Druckwiderstand des Restquerschnitts, ohne Knicken":
        "[Widerstand:Sg] à la compression de [Querschnitt:le] nette, sans [Knicken:sg]",
    "Dünner bricht nur das Holz": "Plus mince, seul [Holz:le] rompt",
    "Eigene Teilung": "Propre disposition des fentes",
    "Ein Blech in der Mitte: das Übliche bis etwa 160 mm Holzbreite":
        (
            "Une [Blech:sg] au milieu : la solution courante jusqu’à environ 160 mm de largeur "
            "[Holz:du]"),
    "Ein Holz an Blechen aus Stahl": "Du [Holz:sg] sur des [Blech:pl] en acier",
    (
        "Ein bis vier Bleche in Schlitzen im Holz, mit Stabdübeln: für Zug, Druck, Querkraft und "
        "Moment"):
        (
            "Une à quatre [Blech:pl] dans des fentes [Holz:du], avec des [Stabdübel:pl] : pour "
            "traction, compression, [Querkraft:sg] et [Moment:sg]"),
    "Etwa Vollgewindeschrauben quer zur Faser, mit ihrem Widerstand vom Hersteller":
        (
            "Par exemple des [Vollgewindeschraube:pl] perpendiculaires au fil, avec leur "
            "[Widerstand:sg] donnée par le fabricant"),
    "Frei, ab den Mindestabständen der Tabelle 20":
        "Libres, à partir des distances minimales du tableau 20",
    (
        "Für diese Teilung gibt die Norm keine Formel: das Mittelholz ist {v:.1f}-mal so dick wie "
        "das Seitenholz. Es braucht das 2- bis 2.8-Fache – oder überall mindestens {voll:.0f} mm."):
        (
            "[Norm:Le] ne donne pas de formule pour cette disposition : [Holz:le] central est "
            "{v:.1f} fois plus épais que [Holz:le] latéral. Il faut 2 à 2.8 fois – ou au moins "
            "{voll:.0f} mm partout."),
    "Gelenk bis Hirnholz": "De [Gelenk:le] [Hirnholz:au]",
    (
        "Gelenkig: ein Blech an Stütze oder Hauptträger geschweisst, der Steg des Trägers daran "
        "geschraubt"):
        (
            "Articulé : [Blech:un] soudée à [Stütze:un] ou à [Träger:un] principale, [Steg:le] "
            "[Träger:du] boulonnée dessus"),
    "Gleichmässig": "Régulière",
    "Hilfswert je Fuge am Mittelholz": "Valeur auxiliaire par joint [Holz:au] central",
    "Hilfswert je Fuge am Seitenholz": "Valeur auxiliaire par joint [Holz:au] latéral",
    "Hintereinander": "L’une derrière l’autre",
    "Hintereinander, längs der Faser": "L’une derrière l’autre, parallèlement au fil",
    "Holz im Anschluss": "[Holz:Sg] dans l’assemblage",
    "Höhe des Holzes": "Hauteur [Holz:du]",
    (
        "In einem Fachwerk, das mit Gelenken gerechnet ist, die Abminderung für die Biegung der "
        "Stäbe ({stelle})."):
        (
            "Dans [Fachwerk:un] calculé avec des [Gelenk:pl], la réduction pour [Biegung:le] "
            "[Stab:des] ({stelle})."),
    "Keine": "Aucun",
    "Lochleibungsfestigkeit längs der Faser, vorgebohrt":
        "Portance locale parallèlement au fil, prépercé",
    "Längs der Faser": "Parallèlement au fil",
    "Mehrere hintereinander tragen je weniger":
        "Plusieurs l’une derrière l’autre portent chacune moins",
    "Mit Verstärkung": "Avec renforcement",
    "Mit dem Abstand von der Oberkante des Holzes":
        "Avec la distance depuis [Kante:le] supérieure [Holz:du]",
    "Mit der Dicke t_1 des Seitenholzes": "Avec l’épaisseur t_1 [Holz:du] latéral",
    "Moment im Holz, um den Schwerpunkt des Restquerschnitts":
        "[Moment:Sg] dans [Holz:le], autour [Schwerpunkt:du] de [Querschnitt:le] nette",
    "Nach Tabelle 20 der SIA 265, quer zur Faser 4 statt 3 Durchmesser":
        "Selon le tableau 20 de la SIA 265, perpendiculairement au fil 4 au lieu de 3 diamètres",
    "Neben den Schlitzen bleibt kein Holz: es ist {b:.0f} mm breit.":
        "Il ne reste pas de [Holz:sg] à côté des fentes : il a {b:.0f} mm de largeur.",
    "Nur das Holz selbst": "Seulement [Holz:le] lui-même",
    "Oder an seinen beiden Flanken auf Abscheren, bis zum Hirnholz":
        "Ou sur ses deux flancs en [Schub:sg], jusqu’[Hirnholz:au]",
    "Quer zur Faser": "Perpendiculairement au fil",
    "Querzug gegen die Verstärkung": "[Querzug:Sg] contre le renforcement",
    "Querzug im Holz": "[Querzug:Sg] dans [Holz:le]",
    "Rand": "[Rand:Sg]",
    "Restquerschnitt, ohne Schlitze und Löcher": "[Querschnitt:Sg] nette, sans fentes ni trous",
    "Schlitz": "Fente",
    "Schlitzbleche": "[Schlitzblech:Pl]",
    "Schnitt durch die Stabdübel": "[Schnitt:Sg] à travers [Stabdübel:les]",
    "Schräg zur Faser, geradlinig dazwischen": "Obliquement au fil, linéaire entre les deux",
    "Schubwiderstand des Restquerschnitts":
        "[Widerstand:Sg] au [Schub:sg] de [Querschnitt:le] nette",
    "Seitenholz": "[Holz:Sg] latéral",
    "Stabdübel im Holz": "[Stabdübel:Pl] dans [Holz:le]",
    "Stahl–Holz": "Acier–[Holz:sg]",
    "Stahl–Stahl": "Acier–acier",
    "Verstärkung": "Renforcement",
    "Verstärkung gegen Querzug nach: {quelle}.":
        "Renforcement contre [Querzug:le] selon : {quelle}.",
    "Vier Bleche: acht Scherfugen je Stabdübel":
        "Quatre [Blech:pl] : huit plans de [Schub:sg] par [Stabdübel:sg]",
    "Vom Gelenk bis zum Hirnholz": "De [Gelenk:le] [Hirnholz:au]",
    "Von der Oberkante des Holzes zur obersten Reihe":
        "De [Kante:le] supérieure [Holz:du] à la rangée supérieure",
    "Widerstand der Verstärkung gegen Querzug, als Bemessungswert":
        "[Widerstand:Sg] du renforcement contre [Querzug:le], en [Bemessungswert:sg]",
    "Widerstand quer": "[Widerstand:Sg] transversale",
    "Widerstandsmoment des Restquerschnitts, an der weitesten Faser":
        "[Widerstandsmoment:Sg] de [Querschnitt:le] nette, à la fibre la plus éloignée",
    "Wie die Bleche auf der anderen Seite befestigt sind.":
        "Comment [Blech:les] sont fixées de l’autre côté.",
    "Zugfestigkeit des Stabdübels": "[Zugfestigkeit:Sg] [Stabdübel:du]",
    "Zugwiderstand des Restquerschnitts": "[Widerstand:Sg] à la traction de [Querschnitt:le] nette",
    "Zum Widerstand der Verstärkung fehlt noch, woher er kommt.":
        "Pour [Widerstand:le] du renforcement, il manque encore sa provenance.",
    "Zwei Bleche: vier Scherfugen je Stabdübel":
        "Deux [Blech:pl] : quatre plans de [Schub:sg] par [Stabdübel:sg]",
    "Zwei Fugen aussen, die übrigen innen": "Deux joints à l’extérieur, les autres à l’intérieur",
    "Zwei Scherfugen": "Deux plans de [Schub:sg]",
    "Zwei Stahlprofile": "Deux [Profil:pl] en acier",
    "bis zum Hirnholz; unter Zug mindestens 80 mm":
        "jusqu’[Hirnholz:au] ; en traction au moins 80 mm",
    "der Restquerschnitt unter N und M": "[Querschnitt:le] nette sous N et M",
    "der Restquerschnitt unter V": "[Querschnitt:le] nette sous V",
    (
        "die Normalkraft, Zug ist positiv. Unter Druck prüft die App das Knicken der Bleche nicht "
        "und sagt es"):
        (
            "[Normalkraft:le], positif en traction. En compression, l’app ne vérifie pas "
            "[Knicken:le] [Blech:des] et le dit"),
    "die Querkraft, positiv, wenn sie mit dem Hebelarm z Zug unten macht":
        "[Querkraft:le], positif s’il produit de la traction en bas avec [Hebelarm:le] z",
    "ein Moment am Gelenk, positiv mit Zug unten; ohne biegesteifen Anschluss null":
        "[Moment:un] à [Gelenk:le], positif avec traction en bas ; nul sans assemblage rigide",
    "etwa Anprall oder Erdbeben: das Holz trägt mehr, η_t = 1.4":
        "par exemple un choc ou [Erdbeben:un] : [Holz:le] porte davantage, η_t = 1.4",
    "feuchtes Holz trägt weniger: jeder Widerstand am Holz geht mit η_w":
        "[Holz:le] humide porte moins : chaque [Widerstand:sg] [Holz:du] comprend η_w",
    "geht über die ganze Höhe des Holzes, üblich 2 mm breiter als das Blech":
        "va sur toute la hauteur [Holz:du], d’habitude 2 mm plus large que [Blech:le]",
    (
        "gleichmässig bekommt jedes Blech gleich viel Holz. Weit daneben gibt die Norm keine "
        "Formel, und die App sagt es"):
        (
            "si elle est régulière, chaque [Blech:sg] reçoit autant de [Holz:sg]. Loin de là, "
            "[Norm:le] ne donne pas de formule, et l’app le dit"),
    "je Kombination die Bemessungswerte am Gelenk":
        "par combinaison, [Bemessungswert:les] à [Gelenk:le]",
    "jedes Blech gibt zwei Scherfugen mehr, macht aber das Holz dazwischen dünner":
        "chaque [Blech:sg] ajoute deux plans de [Schub:sg], mais amincit [Holz:le] entre elles",
    (
        "oben und unten ergibt er sich aus der Höhe des Holzes. Ohne Querkraft und Moment darf er "
        "kleiner sein"):
        (
            "en haut et en bas, il résulte de la hauteur [Holz:du]. Sans [Querkraft:sg] ni "
            "[Moment:sg], il peut être plus petit"),
    "quer zur Faser, von Reihe zu Reihe": "perpendiculairement au fil, de rangée en rangée",
    (
        "{holz}, {b:.0f} × {h:.0f} mm: {bleche} {bleche:Schlitzblech|Schlitzbleche} mit {n} "
        "Stabdübeln {duebel}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm : {bleche} {bleche:tôle insérée|tôles insérées} avec {n}"
            " [Stabdübel:pl] {duebel}."),
    "Üblich 2 mm mehr als das Blech": "D’habitude 2 mm de plus que [Blech:le]",
    "⌀12 bis ⌀16 aus S235, das Holz ist vorgebohrt": "⌀12 à ⌀16 en S235, [Holz:le] est prépercé",
    (
        "Bis zum Hirnholz sind es nur {ist:.0f} mm: eine Scherfläche zählt erst ab {ab:.0f} mm "
        "({stelle}). Mehr Spalten oder ein grösserer Abstand a_3 helfen."):
        (
            "Il n’y a que {ist:.0f} mm jusqu’[Hirnholz:au] : une surface de [Schub:sg] ne compte "
            "qu’à partir de {ab:.0f} mm ({stelle}). Davantage de [Stabdübel:pl] l’une derrière "
            "l’autre ou une distance a_3 plus grande aident."),
    "Von der vordersten Spalte bis zum Hirnholz": "Des premières [Stabdübel:pl] [Hirnholz:au]",
    "Winkel der Kraft zur Faser": "Inclinaison entre la force et le fil",
    "mehrere in einer Reihe tragen je weniger, darum hilft eine Reihe mehr als eine Spalte mehr":
        (
            "plusieurs dans une rangée portent chacune moins : une rangée de plus aide donc "
            "davantage qu’une [Stabdübel:sg] de plus dans chaque rangée"),
    "Fussplatte|stahl": "[Fussplatte:Sg]",
    "Dicke der Fussplatte|stahl": "Épaisseur [Fussplatte:du]",
    "Am Rand": "Près du [Rand:sg]",
    "Am Zylinder, aus dem Datenblatt; mindestens 20 N/mm²":
        "Sur cylindre, d’après la fiche technique ; au moins 20 N/mm²",
    "Ansicht, in der Richtung von V": "Élévation, dans la direction de V",
    "Beton vor der Knagge": "[Beton:Sg] devant [Knagge:le]",
    "Breite der Fussplatte, in der Richtung der Flansche":
        "Largeur [Fussplatte:du], dans la direction [Flansch:des]",
    "Breite der Platte": "Largeur [Fussplatte:du]",
    "Breite des Betons": "Largeur [Beton:du]",
    "Breite des Betons unter der Stütze, in der Richtung der Flansche":
        "Largeur [Beton:du] sous [Stütze:le], dans la direction [Flansch:des]",
    (
        "Darunter eine Knagge aus {profil}, ihr Steg in der Richtung von V, aus dem Stahl der "
        "Platte."):
        (
            "En dessous, [Knagge:un] en {profil}, son [Steg:sg] dans la direction de V, dans "
            "l’acier [Fussplatte:du]."),
    "Das Ende der Stütze ist eben gesägt und liegt auf: die Naht hält nur noch quer":
        (
            "L’extrémité [Stütze:du] est sciée plane et repose dessus : [Naht:le] ne tient plus "
            "que transversalement"),
    (
        "Das Fundament selbst: Biegung, Durchstanzen und die Bewehrung gegen den Querzug unter der"
        " Platte."):
        (
            "[Fundament:Le] elle-même : [Biegung:sg], [Durchstanzen:sg] et [Bewehrung:le] contre "
            "la traction transversale sous [Fussplatte:le]."),
    "Der Ausbruch der Betonkante vor der Knagge, und wie der Beton ihre Kraft weiter trägt.":
        (
            "L’éclatement de [Kante:le] [Beton:du] devant [Knagge:le], et la manière dont "
            "[Beton:le] reprend sa force."),
    "Der Beton ist schmaler als die Fussplatte: {zeichen} muss mindestens {ab:.0f} mm sein.":
        (
            "[Beton:Le] est plus étroit que [Fussplatte:le] : {zeichen} doit valoir au moins "
            "{ab:.0f} mm."),
    (
        "Der Druck geht über Kontakt in die Fussplatte: das Ende der Stütze liegt eben auf "
        "({stelle})."):
        (
            "La compression passe par contact dans [Fussplatte:le] : l’extrémité [Stütze:du] "
            "repose à plat ({stelle})."),
    "Der Mörtel gehört dazu, zählt aber nicht": "[Mörtel:Le] en fait partie, mais ne compte pas",
    "Dicke der Kehlnaht rings um die Knagge": "Épaisseur [Kehlnaht:du] tout autour [Knagge:du]",
    "Dicke der Kehlnaht rings um die Stütze": "Épaisseur [Kehlnaht:du] tout autour [Stütze:du]",
    "Dicke der Mörtelfuge": "Épaisseur du joint de [Mörtel:sg]",
    "Dicke der Platte": "Épaisseur [Fussplatte:du]",
    "Die Anker: sie halten den Fuss beim Montieren und zählen hier nicht.":
        "[Ankerschraube:Les] : elles tiennent le pied pendant le montage et ne comptent pas ici.",
    (
        "Die Aussparung um die Knagge ist mit dem Mörtel vergossen, und der Beton nimmt ihre Kraft"
        " mit seiner Bewehrung auf ({stelle})."):
        (
            "La réservation autour [Knagge:du] est remplie avec [Mörtel:le], et [Beton:le] reprend"
            " sa force avec son [Bewehrung:sg] ({stelle})."),
    (
        "Die Fussplatte ist zu klein: {zeichen} muss für {profil} und ihre Naht mindestens "
        "{ab:.0f} mm sein."):
        (
            "[Fussplatte:Le] est trop petite : {zeichen} doit valoir au moins {ab:.0f} mm pour "
            "{profil} et sa [Naht:sg]."),
    "Die Kehlnaht ringsum trägt den ganzen Druck":
        "[Kehlnaht:Le] tout autour reprend toute la compression",
    "Die Knagge geht durch den ganzen Beton: l_K muss weniger als {bis:.0f} mm sein.":
        "[Knagge:Le] traverse tout [Beton:le] : l_K doit être inférieur à {bis:.0f} mm.",
    "Die Knagge steckt ganz im Mörtel: l_K muss mehr als {ab:.0f} mm sein.":
        "[Knagge:Le] se trouve entièrement dans [Mörtel:le] : l_K doit dépasser {ab:.0f} mm.",
    "Die Knagge {profil} hat mit ihrer Naht unter der Fussplatte keinen Platz.":
        "[Knagge:Le] {profil} avec sa [Naht:sg] n’a pas la place sous [Fussplatte:le].",
    "Die Platte reibt auf dem Mörtel: es zählt nur der Druck, der gleichzeitig wirkt":
        (
            "[Fussplatte:Le] frotte sur [Mörtel:le] : seule compte la compression qui agit en même"
            " temps"),
    "Die Stütze biegt sich um ihre schwache Achse, etwa in einem Verband":
        (
            "[Stütze:Le] fléchit autour de son [Achse:sg] faible, par exemple dans un "
            "contreventement"),
    "Die Stütze biegt sich um ihre starke Achse":
        "[Stütze:Le] fléchit autour de son [Achse:sg] fort",
    "Die Stütze selbst, auch ihr Knicken.": "[Stütze:Le] elle-même, y compris son [Knicken:sg].",
    "Druck gegen Widerstand": "Compression contre [Widerstand:sg]",
    "Druck unter der Fussplatte": "Compression sous [Fussplatte:le]",
    "Druckfestigkeit des Mörtels, charakteristisch":
        "[Druckfestigkeit:Sg] [Mörtel:du], caractéristique",
    "Druckfestigkeit des Mörtels, gerechnet wie Beton":
        "[Druckfestigkeit:Sg] [Mörtel:du], calculée comme pour [Beton:le]",
    "Durch Reibung.": "Par frottement.",
    "Ein Bauteil aus Stahl auf oder an Beton": "Un élément en acier sur ou contre [Beton:un]",
    "Ein Stück I-Profil unter der Platte drückt gegen den Beton und hält V allein":
        (
            "Un morceau de [Profil:sg] en I sous [Fussplatte:le] appuie contre [Beton:le] et tient"
            " V à lui seul"),
    "Eine Mörtelfuge soll höchstens 15 % ihrer Breite dick sein, hier {bis:.0f} mm ({stelle}).":
        (
            "Un joint de [Mörtel:sg] doit avoir une épaisseur d’au plus 15 % de sa largeur, ici "
            "{bis:.0f} mm ({stelle})."),
    "Flansche der Knagge": "[Flansch:Pl] [Knagge:du]",
    "Fläche der Fussplatte": "Aire [Fussplatte:du]",
    "Fläche, die drückt": "Aire qui appuie",
    "Für Stahl auf Mörtel nennen SIA 262 und SIA 263 keinen Wert":
        "Pour l’acier sur [Mörtel:le], la SIA 262 et la SIA 263 ne donnent pas de valeur",
    "Gelenkig: eine Fussplatte auf Mörtel, die Querkraft durch Reibung oder über eine Knagge":
        (
            "Articulé : [Fussplatte:un] sur [Mörtel:un], [Querkraft:le] par frottement ou par "
            "[Knagge:un]"),
    "Grundriss, mit der Fläche, die drückt": "[Grundriss:Sg], avec l’aire qui appuie",
    "Hebelarm bis zur Mitte des Drucks vor der Knagge":
        "[Hebelarm:Sg] jusqu’au milieu de la pression devant [Knagge:le]",
    "Höchstens 15 % der kleineren Seite der Platte":
        "Au plus 15 % du plus petit côté [Fussplatte:du]",
    "Höhe des Betons": "Hauteur [Beton:du]",
    "Höhe des Betons unter der Stütze": "Hauteur [Beton:du] sous [Stütze:le]",
    "In der Richtung der Flansche": "Dans la direction [Flansch:des]",
    "In der Richtung der Flansche, die Stütze in der Mitte":
        "Dans la direction [Flansch:des], [Stütze:le] au milieu",
    "In der Richtung des Stegs": "Dans la direction [Steg:du]",
    "In der Richtung des Stegs, die Stütze in der Mitte":
        "Dans la direction [Steg:du], [Stütze:le] au milieu",
    "Je dicker, desto weiter drückt sie neben Flansch und Steg":
        "Plus elle est épaisse, plus elle appuie loin à côté [Flansch:du] et [Steg:du]",
    "Kehlnähte am Fuss": "[Kehlnaht:Pl] au pied",
    "Knagge": "[Knagge:Sg]",
    "Knagge: Kraft je Länge am Steg, aus V":
        "[Knagge:Sg] : force par longueur à [Steg:le], due à V",
    "Knagge: Kraft je Länge an einem Flansch, aus dem Moment":
        "[Knagge:Sg] : force par longueur à [Flansch:un], due [Moment:au]",
    "Länge der Fussplatte, in der Richtung des Stegs":
        "Longueur [Fussplatte:du], dans la direction [Steg:du]",
    "Länge der Knagge": "Longueur [Knagge:du]",
    "Länge der Knagge ab der Fussplatte": "Longueur [Knagge:du] à partir [Fussplatte:du]",
    "Länge der Platte": "Longueur [Fussplatte:du]",
    "Länge des Betons": "Longueur [Beton:du]",
    "Länge des Betons unter der Stütze, in der Richtung des Stegs":
        "Longueur [Beton:du] sous [Stütze:le], dans la direction [Steg:du]",
    "Längs der Flansche": "Le long [Flansch:des]",
    "Längs des Stegs": "Le long [Steg:du]",
    "M aus der Knagge [kNm]": "M dû à [Knagge:le] [kNm]",
    "Moment in der Knagge an der Fussplatte": "[Moment:Sg] dans [Knagge:le], à [Fussplatte:le]",
    "Moment, das ihre Flansche tragen": "[Moment:Sg] repris par ses [Flansch:pl]",
    "Mörtel": "[Mörtel:Sg]",
    "Mörtel und Beton": "[Mörtel:Sg] et [Beton:sg]",
    "Mörtelfestigkeit": "[Druckfestigkeit:Sg] [Mörtel:du]",
    "Mörtelfuge": "Joint de [Mörtel:sg]",
    "Naht am Flansch der Knagge": "[Naht:Sg] à [Flansch:le] [Knagge:du]",
    "Naht am Steg der Knagge": "[Naht:Sg] à [Steg:le] [Knagge:du]",
    "Naht an der Stütze": "[Naht:Sg] à [Stütze:le]",
    "Naht der Knagge": "[Naht:Sg] [Knagge:du]",
    "Naht in der Richtung von V: an beiden Flanschen":
        "[Naht:Sg] dans la direction de V : aux deux [Flansch:pl]",
    "Naht in der Richtung von V: beidseits des Stegs":
        "[Naht:Sg] dans la direction de V : des deux côtés [Steg:du]",
    "Naht rings um die Stütze": "[Naht:Sg] tout autour [Stütze:du]",
    "Normalkraft je Länge, auf die Naht ringsum":
        "[Normalkraft:Sg] par longueur, sur [Naht:le] tout autour",
    "Ohne Druck gibt es keine Reibung: V braucht eine Knagge.":
        "Sans compression, il n’y a pas de frottement : V nécessite [Knagge:un].",
    "Querkraft am Fuss": "[Querkraft:Sg] au pied",
    "Querkraft gegen Druck vor der Knagge": "[Querkraft:Sg] contre la pression devant [Knagge:le]",
    "Querkraft gegen Reibung": "[Querkraft:Sg] contre frottement",
    "Querkraft je Länge, auf die Nähte in ihrer Richtung":
        "[Querkraft:Sg] par longueur, sur [Naht:les] dans sa direction",
    "Querkraft, die ihr Steg trägt": "[Querkraft:Sg] repris par son [Steg:sg]",
    "Reibbeiwert": "Coefficient de frottement",
    "Reibbeiwert zwischen Fussplatte und Mörtel":
        "Coefficient de frottement entre [Fussplatte:le] et [Mörtel:le]",
    "Reibung": "Frottement",
    "Reibung unter der Fussplatte, mit dem Druck dieser Kombination":
        "Frottement sous [Fussplatte:le], avec la compression de cette combinaison",
    "Rings um die Stütze": "Tout autour [Stütze:du]",
    "So weit neben Flansch und Steg drückt die Platte, elastisch":
        "Jusqu’où [Fussplatte:le] appuie à côté [Flansch:du] et [Steg:du], élastiquement",
    "So weit neben dem Steg drückt der Flansch der Knagge, elastisch":
        "Jusqu’où [Flansch:le] [Knagge:du] appuie à côté [Steg:du], élastiquement",
    "Stahl–Beton": "Acier–[Beton:sg]",
    "Steg der Knagge": "[Steg:Sg] [Knagge:du]",
    "Streifen am Rand, der nicht drückt: der Rest hat dort seinen Schwerpunkt":
        "Bande au [Rand:sg] qui n’appuie pas : le reste a son [Schwerpunkt:sg] à cet endroit",
    "Streifen unter dem Steg, Breite": "Bande sous [Steg:le], largeur",
    "Streifen unter dem Steg, Länge zwischen den Flanschstreifen":
        "Bande sous [Steg:le], longueur entre les bandes [Flansch:des]",
    "Streifen unter einem Flansch, Länge": "Bande sous [Flansch:un], longueur",
    "Streifen unter einem Flansch, Tiefe": "Bande sous [Flansch:un], profondeur",
    "Tiefe der Knagge im Beton, ohne den Mörtel":
        "Profondeur [Knagge:du] dans [Beton:le], sans [Mörtel:le]",
    "Unter Flanschen und Steg der Stütze.": "Sous [Flansch:les] et [Steg:le] [Stütze:du].",
    "Was die Naht quer zur Stütze mindestens hält":
        "Ce que [Naht:le] tient au minimum transversalement à [Stütze:le]",
    "Was die wirksame Fläche trägt": "Ce que porte l’aire efficace",
    "Was unter der Platte drücken darf: Beton oder Mörtel":
        "Pression admise sous [Fussplatte:le] : [Beton:sg] ou [Mörtel:sg]",
    "Was vor der Knagge drücken darf: Beton oder Verguss, ohne Erhöhung":
        "Pression admise devant [Knagge:le] : [Beton:sg] ou scellement, sans majoration",
    "Wie die Knagge die Fussplatte biegt.": "La manière dont [Knagge:le] fléchit [Fussplatte:le].",
    "Wie weit der Druck neben die Mitte rückt": "De combien la compression s’écarte du milieu",
    "Wirksame Breite der Knagge": "Largeur efficace [Knagge:du]",
    (
        "das Ende der Stütze muss eben aufliegen; die Naht hält dann V, mindestens aber 2.5 % des "
        "Drucks quer dazu"):
        (
            "l’extrémité [Stütze:du] doit reposer à plat ; [Naht:le] tient alors V, mais au moins "
            "2.5 % de la compression transversalement"),
    (
        "der Beton unter der Stütze. Ist er grösser als die Platte, trägt er unter ihr mehr als "
        "f_cd, höchstens dreimal so viel"):
        (
            "[Beton:le] sous [Stütze:le]. S’il est plus grand que [Fussplatte:le], il porte sous "
            "elle plus que f_cd, au plus trois fois autant"),
    "die Kehlnaht trägt den ganzen Druck": "[Kehlnaht:le] reprend toute la compression",
    (
        "die Knagge gibt V tiefer ab, als es ankommt. Der Druck rückt darum ein wenig neben die "
        "Mitte; ist er zu klein dafür, braucht es Anker"):
        (
            "[Knagge:le] transmet V plus bas qu’il n’arrive. La compression s’écarte donc un peu "
            "du milieu ; si elle est trop petite pour cela, il faut des [Ankerschraube:pl]"),
    (
        "eine dünne Platte biegt sich neben Flansch und Steg weg und drückt dort nicht: je dicker,"
        " desto grösser die Fläche, die trägt"):
        (
            "une [Fussplatte:sg] mince se dérobe à côté [Flansch:du] et [Steg:du] et n’y appuie "
            "pas : plus elle est épaisse, plus l’aire qui porte est grande"),
    "er zählt mit 60 % seiner Festigkeit und ist oft schwächer als der Beton darunter":
        (
            "il compte avec 60 % de sa [Druckfestigkeit:sg] et est souvent plus faible que "
            "[Beton:le] en dessous"),
    "je Kombination die Bemessungswerte an der Unterkante der Fussplatte":
        "par combinaison, [Bemessungswert:les] à la face inférieure [Fussplatte:du]",
    "sie hält V allein, die Reibung zählt nicht dazu. Ihr Steg liegt in der Richtung von V":
        (
            "elle tient V à elle seule, le frottement ne s’y ajoute pas. Son [Steg:sg] est dans la"
            " direction de V"),
    (
        "sie zählt nur mit dem Druck derselben Kombination: es braucht auch eine mit dem kleinsten"
        " N, das mit V zusammen wirkt"):
        (
            "il ne compte qu’avec la compression de la même combinaison : il en faut aussi une "
            "avec le plus petit N qui agit avec V"),
    (
        "steht die Stütze nicht in der Mitte, zählt je Richtung der doppelte Abstand von ihrer "
        "Achse zum näheren Rand"):
        (
            "si [Stütze:le] n’est pas au milieu, c’est le double de la distance de son [Achse:sg] "
            "au [Rand:sg] le plus proche qui compte dans chaque direction"),
    (
        "{stuetze} auf einer Fussplatte {h_p:.0f} × {b_p:.0f} × {t:.0f} mm, auf {t_m:.0f} mm "
        "Mörtel. N und V gelten an der Unterkante der Platte."):
        (
            "{stuetze} sur [Fussplatte:un] de {h_p:.0f} × {b_p:.0f} × {t:.0f} mm, sur {t_m:.0f} mm"
            " de [Mörtel:sg]. N et V s’appliquent à la face inférieure [Fussplatte:du]."),
    "Über Kontakt": "Par contact",
    "Über die Naht": "Par [Naht:le]",
    "Abstand der Schrauben längs des Stabs": "Entraxe [Schraube:des] le long [Stab:du]",
    "Abstand der Schrauben von der Schwerachse": "Distance [Schraube:des] à [Schwerachse:le]",
    (
        "An der Naht teilt sich N nach dem Winkel α: N · sin α quer zu ihr, N · cos α längs. Liegt"
        " ihre Mitte neben der Systemlinie, kommt das Moment N · sin α · e_N dazu."):
        (
            "À [Naht:le], N se décompose selon l’angle α : N · sin α perpendiculairement, N · cos "
            "α le long. Si son milieu est à côté [Systemlinie:du], [Moment:le] N · sin α · e_N s’y"
            " ajoute."),
    "Anteil längs des Stabs, aus N und M": "Part le long [Stab:du], due à N et M",
    "Anteil quer zum Stab, aus V und M": "Part perpendiculaire [Stab:au], due à V et M",
    "Auf den Schrauben": "Sur les [Schraube:pl]",
    "Auf der Schwerachse": "Sur [Schwerachse:le]",
    "Breite am Ende": "Largeur à l’extrémité",
    "Breite des Blechs an seinem Ende, quer zum Stab":
        "Largeur [Blech:du] à son extrémité, perpendiculairement [Stab:au]",
    "Breite des Flachstahls": "Largeur du fer plat",
    "Breite, die im Knotenblech an der hintersten Schraube trägt":
        "Largeur qui porte dans [Knotenblech:le] au droit [Schraube:du] le plus en arrière",
    "Das Knicken des Stabs.": "[Knicken:Le] [Stab:du].",
    "Der Gurt oder die Stütze an der Naht.": "La membrure ou [Stütze:le] à [Naht:le].",
    "Der Stab stösst mit einer Ecke an die Naht: g muss mindestens {ab:.0f} mm sein.":
        "Un coin [Stab:du] bute contre [Naht:le] : g doit être d’au moins {ab:.0f} mm.",
    "Der kürzere": "Le plus court",
    "Der kürzere Schenkel liegt am Blech": "Le côté le plus court est contre [Blech:le]",
    "Der längere": "Le plus long",
    "Der längere Schenkel liegt am Blech": "Le côté le plus long est contre [Blech:le]",
    "Dicke des Flachstahls": "Épaisseur du fer plat",
    "Dicke des Knotenblechs": "Épaisseur [Knotenblech:du]",
    "Die Biegung des Stabs, weil seine Schrauben neben der Schwerachse sitzen.":
        "[Biegung:Le] [Stab:du], parce que ses [Schraube:pl] sont à côté [Schwerachse:du].",
    (
        "Die Kraft des Stabs liegt auf den Schrauben. Das Moment aus ihrem Abstand zur Schwerachse"
        " gehört in den Nachweis des Stabs."):
        (
            "La force [Stab:du] passe par les [Schraube:pl]. [Moment:Le] dû à leur distance à "
            "[Schwerachse:le] relève [Nachweis:du] [Stab:du]."),
    (
        "Die Kraft des Stabs liegt auf seiner Schwerachse. Die Schrauben sitzen daneben und tragen"
        " dazu das Moment N · e_r."):
        (
            "La force [Stab:du] passe par son [Schwerachse:sg]. Les [Schraube:pl] sont à côté et "
            "portent en plus [Moment:le] N · e_r."),
    (
        "Die Schrauben sitzen auf der Ausrundung des Winkels: das Wurzelmass w muss mindestens "
        "{ab:.0f} mm sein."):
        (
            "Les [Schraube:pl] sont sur le congé [Winkelprofil:du] : la distance de trusquinage w "
            "doit être d’au moins {ab:.0f} mm."),
    "Die Schrauben sitzen in der Mitte": "Les [Schraube:pl] sont au milieu",
    (
        "Die Schrauben tragen dazu das Moment aus ihrem Abstand zur Schwerachse, auf der sicheren "
        "Seite"):
        (
            "Les [Schraube:pl] portent en plus [Moment:le] dû à leur distance à [Schwerachse:le], "
            "du côté de la sécurité"),
    "Die Schrauben tragen nur N; das Moment trägt der Stab, in seinem eigenen Nachweis":
        (
            "Les [Schraube:pl] ne portent que N ; [Stab:le] porte [Moment:le], dans sa propre "
            "[Nachweis:sg]"),
    "Ein Schenkel liegt am Knotenblech": "Un côté est contre [Knotenblech:le]",
    (
        "Ein Winkel oder Flachstahl eines Verbands, mit einer Reihe Schrauben an einem "
        "angeschweissten Blech: für Zug und Druck"):
        (
            "[Winkelprofil:Un] ou un fer plat d’un contreventement, avec une file de [Schraube:pl] "
            "sur une [Blech:sg] soudée : pour la traction et la compression"),
    "Ende des Stabs": "Extrémité [Stab:du]",
    (
        "Im Knotenblech bleibt neben der hintersten Schraube nichts, das trägt: mehr Schrauben "
        "oder ein grösserer Abstand p_1 helfen."):
        (
            "Dans [Knotenblech:le], il ne reste rien qui porte à côté [Schraube:du] le plus en "
            "arrière : plus de [Schraube:pl] ou un entraxe p_1 plus grand aident."),
    "Knotenblech": "[Knotenblech:Sg]",
    "Knotenblech und Naht": "[Knotenblech:Sg] et [Naht:sg]",
    "Länge der Naht": "Longueur [Naht:du]",
    "Längs der Naht [kN]": "Le long [Naht:du] [kN]",
    "Naht bis Stab": "De [Naht:le] à [Stab:le]",
    (
        "Naht und Blech passen so nicht zusammen: das Blech muss neben dem Stab von der Naht bis "
        "zu seinem Ende reichen."):
        (
            "[Naht:Le] et [Blech:le] ne vont pas ensemble ainsi : à côté [Stab:du], [Blech:le] "
            "doit aller [Naht:du] à son extrémité."),
    "Neben der Ausrundung muss der Schlüssel Platz haben":
        "La clé doit avoir de la place à côté du congé",
    "Null, wo die Systemlinie die Mitte der Naht trifft; positiv zum Stab hin":
        "Zéro là où [Systemlinie:le] rencontre le milieu [Naht:du] ; positif vers [Stab:le]",
    "Nur für Zug: unter Druck knickt er früh":
        "Pour la traction seulement : en compression, il flambe tôt",
    "Ob neben der Ausrundung des Winkels Platz für den Schlüssel ist.":
        "S’il y a de la place pour la clé à côté du congé [Winkelprofil:du].",
    "Quer zur Naht [kN]": "Perpendiculaire à [Naht:le] [kN]",
    "Schraubenreihe": "File de [Schraube:pl]",
    "Stahl an der Naht": "Acier à [Naht:le]",
    "Systemlinie": "[Systemlinie:Sg]",
    "Versatz der Naht": "Décalage [Naht:du]",
    "Vom Rücken des Winkels zu den Schrauben": "Du dos [Winkelprofil:du] aux [Schraube:pl]",
    "Vom Rücken des Winkels zu seiner Schwerachse":
        "Du dos [Winkelprofil:du] à son [Schwerachse:sg]",
    "Von der Naht zum Ende des Stabs, auf der Systemlinie":
        "De [Naht:le] à l’extrémité [Stab:du], sur [Systemlinie:le]",
    "Von der Systemlinie zur Mitte der Naht, längs der Naht":
        "De [Systemlinie:le] au milieu [Naht:du], le long [Naht:du]",
    "Winkel|stahlprofil": "[Winkelprofil:Sg]",
    "Wurzelmass": "Distance de trusquinage",
    "Zwei Stäbe": "Deux [Stab:pl]",
    "an der Naht": "à [Naht:le]",
    (
        "der Gurt oder die Stütze, an die das Blech geschweisst ist. Das Bauteil selbst prüft die "
        "App nicht"):
        (
            "la membrure ou [Stütze:le] à laquelle [Blech:le] est soudée. L’app ne vérifie pas cet"
            " [Bauteil:sg] lui-même"),
    (
        "der Winkel zwischen Stab und Naht, und auf der Systemlinie der Abstand von der Naht bis "
        "zum Stab"):
        (
            "l’angle entre [Stab:le] et [Naht:le], et sur [Systemlinie:le] la distance de "
            "[Naht:le] à [Stab:le]"),
    "der volle Querschnitt fliesst": "[Querschnitt:le] entière plastifie",
    (
        "die Linie des Stabs im Fachwerk. Auf der Schwerachse bekommen die Schrauben ein Moment "
        "dazu, weil sie daneben sitzen: das ist die sichere Seite. Auf den Schrauben bekommt es "
        "der Stab"):
        (
            "la ligne [Stab:du] dans [Fachwerk:le]. Sur [Schwerachse:le], les [Schraube:pl] "
            "reçoivent en plus [Moment:un], car ils sont à côté : c’est le côté de la sécurité. "
            "Sur les [Schraube:pl], c’est [Stab:le] qui le reçoit"),
    "ein Block reisst aus dem Schenkel": "un bloc s’arrache du côté",
    "im Streifen hinter den Schrauben": "dans la bande derrière les [Schraube:pl]",
    "liegt die Mitte der Naht neben der Systemlinie, bekommt die Naht ein Moment":
        "si le milieu [Naht:du] est à côté [Systemlinie:du], [Naht:le] reçoit [Moment:un]",
    (
        "mindestens zwei, damit sich der Stab nicht dreht. Mehr Schrauben machen auch den Streifen"
        " breiter, der im Blech trägt"):
        (
            "au moins deux, pour que [Stab:le] ne tourne pas. Plus de [Schraube:pl] élargissent "
            "aussi la bande qui porte dans [Blech:le]"),
    "vom Ende des Stabs zur ersten Schraube": "de l’extrémité [Stab:du] au premier [Schraube:sg]",
    (
        "vom Rücken des Winkels zu den Schrauben; sie sitzen weit genug neben der Ausrundung, dass"
        " der Schlüssel Platz hat"):
        (
            "du dos [Winkelprofil:du] aux [Schraube:pl] ; ils sont assez loin du congé pour que la"
            " clé ait de la place"),
    "von Schraube zu Schraube, längs des Stabs":
        "de [Schraube:sg] à [Schraube:sg], le long [Stab:du]",
    "von der letzten Schraube zum Ende des Blechs":
        "du dernier [Schraube:sg] à l’extrémité [Blech:du]",
    "{blech}: Kraft in einem von {anzahl}": "{blech} : force dans l’un des {anzahl}",
    "{blech}: Lochleibung längs des Stabs": "{blech} : [Lochleibung:sg] le long [Stab:du]",
    "{blech}: Lochleibung quer zum Stab":
        "{blech} : [Lochleibung:sg] perpendiculairement [Stab:au]",
    "Auf einer Seite des Blechs: jede Schraube schert einmal ab":
        "D’un côté [Blech:du] : chaque [Schraube:sg] travaille en simple [Schub:sg]",
    "Beidseits des Blechs: jede Schraube schert zweimal ab":
        "Des deux côtés [Blech:du] : chaque [Schraube:sg] travaille en double [Schub:sg]",
    (
        "Die Schrauben klemmen {dicke:.0f} mm, mehr als fünfmal ihren Durchmesser: dann braucht es"
        " vorgespannte hochfeste ({stelle})."):
        (
            "Les [Schraube:pl] serrent {dicke:.0f} mm, plus de cinq fois leur diamètre : il en "
            "faut alors à haute [Widerstand:sg], précontraints ({stelle})."),
    (
        "Eine Schraube liegt nur {ist:.0f} mm vom Rand des Knotenblechs, mindestens sind es "
        "{ab:.0f} mm ({stelle}). Ein breiteres Blech oder eine längere Naht hilft."):
        (
            "[Schraube:Un] n’est qu’à {ist:.0f} mm du [Rand:sg] [Knotenblech:du] ; le minimum est "
            "{ab:.0f} mm ({stelle}). Une [Blech:sg] plus large ou une [Naht:sg] plus longue aide."),
    (
        "Im Knotenblech breitet sich die Kraft ab der vordersten Schraube unter 30° aus, höchstens"
        " bis zum näheren Rand; c ist der Abstand bis dorthin."):
        (
            "Dans [Knotenblech:le], la force se diffuse à 30° depuis [Schraube:le] le plus en "
            "avant, au plus jusqu’[Rand:au] le plus proche ; c est la distance jusque-là."),
    "Kraft je Scherfuge": "Force par plan de [Schub:sg]",
    "M16 bis M24 in 8.8, das Gewinde in der Scherfuge, in einer Reihe längs des Stabs":
        "M16 à M24 en 8.8, le filetage dans le plan de [Schub:sg], en une file le long [Stab:du]",
    "Randabstand zum Ende des Stabs": "Distance au [Rand:sg], à l’extrémité [Stab:du]",
    "Riss durch die hinterste Schraube": "[Bruch:Sg] à travers [Schraube:le] le plus en arrière",
    "Riss durch die vorderste Schraube": "[Bruch:Sg] à travers [Schraube:le] le plus en avant",
    "Schnitt durch die Schrauben": "[Schnitt:Sg] à travers les [Schraube:pl]",
    "Winkel zwischen Stab und Naht": "Inclinaison entre [Stab:le] et [Naht:le]",
    (
        "beidseits des Blechs: die Schrauben scheren zweimal ab, und nichts sitzt neben der Mitte "
        "des Blechs"):
        (
            "des deux côtés [Blech:du] : les [Schraube:pl] travaillent en double [Schub:sg], et "
            "rien n’est décalé du milieu [Blech:du]"),
    "je Kombination die Bemessungswerte der Kraft im Stab":
        "par combinaison, [Bemessungswert:les] de la force dans [Stab:le]",
    (
        "so breit ist das Blech an seinem Ende, und so lang die Naht; dazwischen sind die Ränder "
        "gerade"):
        (
            "la largeur [Blech:du] à son extrémité, et la longueur [Naht:du] ; entre les deux, "
            "[Rand:les] sont droits"),
    (
        "{stab} an einem Knotenblech von {t:.0f} mm, mit {n} Schrauben {schraube} hintereinander, "
        "einschnittig."):
        (
            "{stab} sur [Knotenblech:un] de {t:.0f} mm, avec {n} [Schraube:pl] {schraube} en file,"
            " en simple [Schub:sg]."),
    (
        "{stab} beidseits eines Knotenblechs von {t:.0f} mm, mit {n} Schrauben {schraube} "
        "hintereinander, zweischnittig."):
        (
            "{stab} des deux côtés d’[Knotenblech:un] de {t:.0f} mm, avec {n} [Schraube:pl] "
            "{schraube} en file, en double [Schub:sg]."),
    "Winkel zur Naht": "Inclinaison sur [Naht:le]",
    "Abstand der beiden Spalten, quer zum Steg":
        "Distance entre les deux files verticales, perpendiculairement à [Steg:le]",
    "Beidseits des Stegs, über die ganze Höhe der Platte":
        "Des deux côtés [Steg:du], sur toute la hauteur [Stirnplatte:du]",
    (
        "Der {traeger} passt mit seiner Platte nicht zwischen die Flansche des {profil}: dort sind"
        " {platz:.0f} mm frei, er braucht {breit:.0f} mm."):
        (
            "Le {traeger} avec sa [Stirnplatte:sg] n’entre pas entre [Flansch:les] du {profil} : "
            "il y a {platz:.0f} mm de libre, il lui faut {breit:.0f} mm."),
    "Dicke der Kehlnaht, auf jeder Seite des Stegs":
        "Épaisseur [Kehlnaht:du], de chaque côté [Steg:du]",
    "Dicke der Stirnplatte": "Épaisseur [Stirnplatte:du]",
    "Die Muttern haben neben dem Steg keinen Platz: w muss mindestens {ab:.0f} mm sein.":
        "Les écrous n’ont pas de place à côté [Steg:du] : w doit valoir au moins {ab:.0f} mm.",
    (
        "Die Naht ist schwächer als der Steg: erst ab a = {voll:.1f} mm fliesst der Steg vor ihr. "
        "Verdreht sich der Träger stark, reisst sie zuerst."):
        (
            "[Naht:Le] est plus faible que [Steg:le] : ce n’est qu’à partir de a = {voll:.1f} mm "
            "que [Steg:le] plastifie avant elle. Si [Träger:le] tourne fortement, [Naht:le] se "
            "rompt en premier."),
    (
        "Die Platte ist dicker als der halbe Durchmesser der Schrauben: sie biegt sich wenig, und "
        "der Anschluss spannt den Träger etwas ein. Bis {bis:.0f} mm bleibt er weich."):
        (
            "[Stirnplatte:Le] est plus épaisse que la moitié du diamètre des [Schraube:pl] : elle "
            "fléchit peu, et l’assemblage encastre un peu [Träger:le]. Jusqu’à {bis:.0f} mm, il "
            "reste souple."),
    (
        "Die Platte ist nur am Steg geschweisst und biegt sich, wenn sich der Träger verdreht: das"
        " Gelenk liegt an ihr. V verteilt sich gleichmässig auf alle Schrauben."):
        (
            "[Stirnplatte:Le] n’est soudée qu’à [Steg:le] et fléchit quand [Träger:le] tourne : "
            "[Gelenk:le] se trouve à son endroit. V se répartit uniformément sur tous "
            "[Schraube:les]."),
    (
        "Die Platte sitzt {versatz:.0f} mm neben der Achse des Trägers: eine Normalkraft bringt "
        "dazu das Moment N · {versatz:.0f} mm in Steg und Naht."):
        (
            "[Stirnplatte:Le] se trouve à {versatz:.0f} mm de [Achse:le] [Träger:du] : "
            "[Normalkraft:un] ajoute donc [Moment:le] N · {versatz:.0f} mm dans [Steg:le] et "
            "[Naht:le]."),
    "Druck geht durch Kontakt vom Steg über die Platte in das tragende Bauteil.":
        (
            "La compression passe par contact [Steg:du] à travers [Stirnplatte:le] dans l’élément "
            "porteur."),
    "Dünn genug, dass sie sich biegt und der Träger sich verdrehen kann: 8 bis 12 mm sind üblich":
        "Assez mince pour fléchir et laisser tourner [Träger:le] : 8 à 12 mm sont usuels",
    (
        "Gelenkig: eine Platte am Ende des Trägers, nur an seinen Steg geschweisst und an Stütze "
        "oder Hauptträger geschraubt"):
        (
            "Articulé : [Stirnplatte:un] à l’extrémité [Träger:du], soudée seulement à son "
            "[Steg:sg] et boulonnée à [Stütze:un] ou à [Träger:un] principale"),
    "Höhe der Platte": "Hauteur [Stirnplatte:du]",
    (
        "Im Flansch des {profil} bleiben neben den Schrauben {rand:.0f} mm bis zum Rand, nötig "
        "sind {ab:.0f} mm ({stelle})."):
        (
            "Dans [Flansch:le] du {profil}, il reste {rand:.0f} mm à côté des [Schraube:pl] "
            "jusqu’au [Rand:sg] ; il faut {ab:.0f} mm ({stelle})."),
    (
        "Jede Hälfte der Platte trägt V/2 vom Steg zu ihren Schrauben, mit dem Moment V/2 · b_a in"
        " ihrer Ebene."):
        (
            "Chaque moitié [Stirnplatte:du] porte V/2 [Steg:du] à ses [Schraube:pl], avec "
            "[Moment:le] V/2 · b_a dans son plan."),
    "Kippen des Trägers: die Platte hält ihn nur, wo sie sitzt.":
        "[Kippen:Le] [Träger:du] : [Stirnplatte:le] ne la tient que là où elle se trouve.",
    "M in der Platte [kNm]": "M dans [Stirnplatte:le] [kNm]",
    "M16 bis M24 in 8.8, das Gewinde in der Scherfuge, beidseits des Stegs gleich viele":
        (
            "M16 à M24 en 8.8, le filetage dans le plan de [Schub:sg], autant de chaque côté "
            "[Steg:du]"),
    "Platte und Naht": "[Stirnplatte:Sg] et [Naht:sg]",
    "Rand seitlich": "[Rand:Sg] latéral",
    "Randabstand in der Platte oben und unten":
        "Distance au [Rand:sg] dans [Stirnplatte:le], en haut et en bas",
    "Randabstand in der Platte zur Seite":
        "Distance au [Rand:sg] dans [Stirnplatte:le], sur le côté",
    "Schrauben übereinander, je Seite des Stegs": "[Schraube:Pl] superposés, par côté [Steg:du]",
    "Schub durch beide Lochreihen": "[Schub:Sg] à travers les deux files de trous",
    "So weit, dass Schraube und Schlüssel neben Steg, Naht und Ausrundung Platz haben":
        (
            "Assez pour que [Schraube:le] et la clé aient de la place à côté [Steg:du], [Naht:du] "
            "et du congé"),
    "Steg des Hauptträgers": "[Steg:Sg] [Träger:du] principale",
    "Stirnplatte": "[Stirnplatte:Sg]",
    "Vom Steg zu den Schrauben einer Seite": "[Steg:Du] aux [Schraube:pl] d’un côté",
    "Von der Oberkante des Trägers zur Platte":
        "De l’arête supérieure [Träger:du] à [Stirnplatte:le]",
    "beidseits reisst ein Block aus, unter V": "un bloc s’arrache des deux côtés, sous V",
    "die Dicke der Naht, nicht ihre Schenkellänge; sie liegt auf beiden Seiten des Stegs":
        (
            "l’épaisseur [Naht:du], non la longueur de son côté ; elle se trouve des deux côtés "
            "[Steg:du]"),
    (
        "die Platte ist so hoch, wie die Schrauben mit ihren Randabständen es brauchen, und lässt "
        "die Flansche frei"):
        (
            "[Stirnplatte:le] est aussi haute que [Schraube:les] avec leurs distances aux "
            "[Rand:pl] l’exigent, et laisse [Flansch:les] libres"),
    "dünn ist gut: die Platte biegt sich, und der Träger kann sich verdrehen":
        "mince, c’est bien : [Stirnplatte:le] fléchit, et [Träger:le] peut tourner",
    "im Steg des Trägers neben der Naht": "dans [Steg:le] [Träger:du] à côté [Naht:du]",
    "in der Platte neben dem Steg": "dans [Stirnplatte:le] à côté [Steg:du]",
    "von Schraube zu Schraube, übereinander": "de [Schraube:sg] à [Schraube:sg], superposés",
    (
        "von Spalte zu Spalte, über den Steg. Die Muttern brauchen Platz neben Steg und Naht, am "
        "Flansch einer Stütze auch neben deren Ausrundung"):
        (
            "d’une file verticale à l’autre, par-dessus [Steg:le]. Les écrous ont besoin de place "
            "à côté [Steg:du] et [Naht:du], et sur [Flansch:le] d’[Stütze:un] aussi à côté de son "
            "congé"),
    "von der Schraube zum Rand der Platte: oben und unten, und zur Seite":
        "[Schraube:du] au [Rand:sg] [Stirnplatte:du] : en haut et en bas, et sur le côté",
    (
        "{traeger} an {tragend}, {anschluss}: eine kurze Stirnplatte mit 2 × {n} Schrauben "
        "{schraube}, einschnittig."):
        (
            "{traeger} sur {tragend}, {anschluss} : une courte [Stirnplatte:sg] avec 2 × {n} "
            "[Schraube:pl] {schraube}, en simple [Schub:sg]."),
    "Über den Steg": "Par-dessus [Steg:le]",
    "Blick auf die Platte": "[Ansicht:Sg] [Stirnplatte:du]",
    (
        "die Normalkraft, Zug ist positiv. Druck geht durch Kontakt; Zug biegt die Platte, und "
        "dafür gibt die Norm keine Formel: der Nachweis bleibt offen"):
        (
            "[Normalkraft:le], la traction est positive. La compression passe par contact ; la "
            "traction fléchit [Stirnplatte:le], et [Norm:le] ne donne pas de formule pour cela : "
            "[Nachweis:le] reste ouverte"),
    (
        "Druck biegt den Steg des tragenden Bauteils quer – dafür gibt die SIA 263 keine Formel, "
        "und das ist hier nicht geprüft."):
        (
            "La compression fléchit [Steg:le] de l’élément porteur transversalement – la SIA 263 "
            "ne donne pas de formule pour cela, et ce n’est pas vérifié ici."),
    "Ein zweiter Träger auf der anderen Seite des Stegs: der Steg bekommt dann beide Querkräfte.":
        (
            "Une seconde [Träger:sg] de l’autre côté [Steg:du] : [Steg:le] reçoit alors les deux "
            "[Querkraft:pl]."),
    "Am Ende der Ausklinkung trägt nur, was vom Träger übrig ist, ohne seine Ausrundungen.":
        "Au bout [Ausklinkung:du], seul ce qui reste [Träger:du] porte, sans ses congés.",
    "Am Ende der Ausklinkung.": "Au bout [Ausklinkung:du].",
    "Ausklinkung": "[Ausklinkung:Sg]",
    "Beide Flansche fallen weg: am Ende bleibt nur der Steg":
        "Les deux [Flansch:pl] disparaissent : au bout, il ne reste que [Steg:le]",
    "Das Beulen des Stegs neben der Ausklinkung, und dass der Träger dort leichter kippt.":
        (
            "[Beulen:Le] [Steg:du] à côté [Ausklinkung:du], et [Kippen:le] [Träger:du], qui y est "
            "plus facile."),
    "Der Träger behält beide Flansche bis zu seinem Ende":
        "[Träger:Le] garde ses deux [Flansch:pl] jusqu’à son extrémité",
    "Der obere Flansch fällt weg, damit beide Träger oben bündig sind":
        "[Flansch:Le] supérieure disparaît, afin que les deux [Träger:pl] soient à fleur en haut",
    (
        "Die Ausklinkung muss mindestens {ab:.0f} mm lang sein, damit der {traeger} vor den "
        "Flanschen des {profil} bleibt."):
        (
            "[Ausklinkung:Le] doit avoir une longueur d’au moins {ab:.0f} mm pour que le {traeger}"
            " reste devant [Flansch:les] du {profil}."),
    (
        "Die Ausklinkung muss mindestens {ab:.0f} mm tief sein: so weit reichen Flansch und "
        "Ausrundung des {profil}."):
        (
            "[Ausklinkung:Le] doit avoir une profondeur d’au moins {ab:.0f} mm : c’est jusque-là "
            "que vont [Flansch:le] et le congé du {profil}."),
    "Die Ecke der Ausklinkung ist ausgerundet, mit einem Radius von mindestens 5 mm ({stelle}).":
        "Le coin [Ausklinkung:du] est arrondi, avec un rayon d’au moins 5 mm ({stelle}).",
    "Fläche des Stegs": "Aire [Steg:du]",
    "Fläche von Steg und Flansch": "Aire [Steg:du] et [Flansch:du]",
    "Höhe des Stegs, der übrig ist": "Hauteur [Steg:du] qui reste",
    "Länge der Ausklinkung, ab dem Ende des Trägers":
        "Longueur [Ausklinkung:du], depuis l’extrémité [Träger:du]",
    "Mindestens Flansch und Ausrundung des Trägers":
        "Au moins [Flansch:le] et le congé [Träger:du]",
    "Moment am Ende der Ausklinkung": "[Moment:Sg] au bout [Ausklinkung:du]",
    "Nicht ausgeklinkt": "Sans [Ausklinkung:sg]",
    "Oben und unten ausgeklinkt": "[Ausklinkung:Sg] en haut et en bas",
    "Schubspannung im Steg, gleichmässig verteilt":
        "[Schubspannung:Sg] dans [Steg:le], uniformément répartie",
    "Schwerpunkt, ab der Kante der Ausklinkung":
        "[Schwerpunkt:Sg], depuis l’arête [Ausklinkung:du]",
    (
        "So lang, dass der Träger vor dem Flansch des Hauptträgers bleibt; je kürzer, desto "
        "kleiner das Moment an ihrem Ende"):
        (
            "Assez long pour que [Träger:le] reste devant [Flansch:le] [Träger:du] principale ; "
            "plus il est court, plus [Moment:le] à son bout est petit"),
    "Tiefe der Ausklinkung oben, ab der Oberkante des Trägers":
        "Profondeur [Ausklinkung:du] en haut, depuis l’arête supérieure [Träger:du]",
    "Tiefe der Ausklinkung unten, ab der Unterkante des Trägers":
        "Profondeur [Ausklinkung:du] en bas, depuis l’arête inférieure [Träger:du]",
    "Tiefe oben": "Profondeur en haut",
    "Tiefe unten": "Profondeur en bas",
    "Träger an der Ausklinkung": "[Träger:Sg] au niveau [Ausklinkung:du]",
    "Trägheitsmoment": "[Trägheitsmoment:Sg]",
    "Vom Schwerpunkt des Rests zur Achse des Trägers":
        "[Schwerpunkt:Du] de ce qui reste à [Achse:le] [Träger:du]",
    "Widerstandsmoment an der Kante der Ausklinkung":
        "[Widerstandsmoment:Sg] sur l’arête [Ausklinkung:du]",
    "Widerstandsmoment des Stegs": "[Widerstandsmoment:Sg] [Steg:du]",
    "Wozu": "Utilité",
    "Grösste Normalspannung an der Kante der Ausklinkung":
        "[Spannung:Sg] normale maximale sur [Kante:le] [Ausklinkung:du]",
    "Von der Auflagerkraft bis ans Ende der Ausklinkung":
        "[Auflagerkraft:Du] au bout [Ausklinkung:du]",
    (
        "vom Ende des Trägers aus. Am Ende der Ausklinkung wirkt V mal dem Weg von der "
        "Auflagerkraft bis dorthin als Moment"):
        (
            "depuis l’extrémité [Träger:du]. Au bout [Ausklinkung:du], V fois la distance "
            "[Auflagerkraft:du] jusque-là agit comme [Moment:sg]"),
    (
        "liegen Neben- und Hauptträger oben bündig, stossen ihre Flansche zusammen: man schneidet "
        "den des Nebenträgers weg"):
        (
            "si les [Träger:pl] secondaire et principale sont à fleur en haut, leurs [Flansch:pl] "
            "se heurtent : on enlève celle de la [Träger:sg] secondaire"),
    (
        "mindestens so tief wie Flansch und Ausrundung; der Block, der unter V ausreisst, geht nur"
        " bis zu dieser Kante"):
        (
            "au moins aussi profond que [Flansch:le] et le congé ; le bloc qui s’arrache sous V ne"
            " va que jusqu’à cette [Kante:sg]"),
    "Am Trägersteg": "Sur [Steg:le] [Träger:du]",
    "Am tragenden Bauteil": "Sur [Bauteil:le] porteur",
    "Auf einer Seite des Stegs: jede Schraube im Steg schert einmal ab":
        "D’un côté [Steg:du] : chaque [Schraube:sg] dans [Steg:le] est cisaillé une fois",
    "Beidseits des Stegs: jede Schraube im Steg schert zweimal ab":
        "Des deux côtés [Steg:du] : chaque [Schraube:sg] dans [Steg:le] est cisaillé deux fois",
    "Das Knicken der Schenkel unter Druck.": "[Knicken:Le] des côtés sous compression.",
    (
        "Der Anschluss ist {h_p:.0f} mm hoch und passt so nicht auf den ausgeklinkten Steg des "
        "{profil}: gerade ist er über {platz:.0f} mm, ab {ab:.0f} mm unter der Oberkante."):
        (
            "L’assemblage a une hauteur de {h_p:.0f} mm et n’entre pas ainsi sur [Steg:le] grugée "
            "du {profil} : elle est droite sur {platz:.0f} mm, à partir de {ab:.0f} mm sous "
            "l’[Kante:sg] supérieure."),
    (
        "Der Anschluss ist {h_p:.0f} mm hoch und passt so nicht zwischen die Flansche des "
        "{profil}: gerade ist der Steg über {platz:.0f} mm, ab {ab:.0f} mm unter der Oberkante."):
        (
            "L’assemblage mesure {h_p:.0f} mm de haut et n’entre pas ainsi entre [Flansch:les] du "
            "{profil} : [Steg:le] est droite sur {platz:.0f} mm, à partir de {ab:.0f} mm sous "
            "l’[Kante:sg] supérieure."),
    "Der Träger liegt zwischen den Flanschen der Stütze":
        "[Träger:Le] se trouve entre [Flansch:les] [Stütze:du]",
    "Der Träger liegt zwischen den Flanschen des Hauptträgers":
        "[Träger:Le] se trouve entre [Flansch:les] [Träger:du] principale",
    (
        "Der Winkel trägt V aus der Mitte des Trägerstegs. Seine Schrauben am tragenden Bauteil "
        "bekommen dazu das Moment V · z_2 in der Ebene des Schenkels."):
        (
            "[Winkelprofil:Le] porte V depuis le milieu [Steg:du] [Träger:du]. Ses [Schraube:pl] "
            "sur [Bauteil:le] porteur reçoivent en plus [Moment:le] V · z_2 dans le plan du côté."),
    "Der kürzere Schenkel liegt am Trägersteg": "Le côté court est contre [Steg:le] [Träger:du]",
    "Der längere Schenkel liegt am Trägersteg": "Le côté long est contre [Steg:le] [Träger:du]",
    (
        "Der {traeger} passt mit seinen Winkeln nicht zwischen die Flansche des {profil}: dort "
        "sind {platz:.0f} mm frei, er braucht {breit:.0f} mm."):
        (
            "Le {traeger} avec ses [Winkelprofil:pl] n’entre pas entre [Flansch:les] du {profil} :"
            " {platz:.0f} mm y sont libres, il lui faut {breit:.0f} mm."),
    (
        "Die Muttern haben neben der Ausrundung keinen Platz: {zeichen} muss mindestens {ab:.0f} "
        "mm sein."):
        (
            "Les écrous n’ont pas de place à côté du congé : {zeichen} doit valoir au moins "
            "{ab:.0f} mm."),
    (
        "Die Schenkel am tragenden Bauteil biegen sich, wenn sich der Träger verdreht: das Gelenk "
        "liegt an ihnen. Die Schrauben am Trägersteg tragen dazu das Moment V · w_1."):
        (
            "Les côtés sur [Bauteil:le] porteur se plient quand [Träger:le] tourne : [Gelenk:le] "
            "se trouve à leur niveau. [Schraube:Les] sur [Steg:le] [Träger:du] portent en plus "
            "[Moment:le] V · w_1."),
    "Die Schrauben sitzen beidseits des Stegs der Stütze":
        "[Schraube:Les] se trouvent des deux côtés [Steg:du] [Stütze:du]",
    (
        "Die Winkel sitzen {versatz:.0f} mm neben der Achse des Trägers: eine Normalkraft bringt "
        "dazu das Moment N · {versatz:.0f} mm in die Schrauben am Trägersteg."):
        (
            "[Winkelprofil:Les] sont à {versatz:.0f} mm de [Achse:le] [Träger:du] : "
            "[Normalkraft:un] apporte en plus [Moment:le] N · {versatz:.0f} mm dans [Schraube:les]"
            " sur [Steg:le] [Träger:du]."),
    (
        "Gelenkig: ein oder zwei Winkel, an den Steg des Trägers und an Stütze oder Hauptträger "
        "geschraubt, ohne Naht"):
        (
            "Articulé : une ou deux [Winkelprofil:pl], boulonnées sur [Steg:le] [Träger:du] et sur"
            " [Stütze:un] ou [Träger:un] principale, sans [Naht:sg]"),
    (
        "Jeder Winkel trägt V/2. Seine Schrauben am tragenden Bauteil bekommen dazu das Moment V/2"
        " · w_2 in der Ebene des Schenkels und tragen es allein."):
        (
            "Chaque [Winkelprofil:sg] porte V/2. Ses [Schraube:pl] sur [Bauteil:le] porteur "
            "reçoivent en plus [Moment:le] V/2 · w_2 dans le plan du côté et le portent seuls."),
    "Kippen des Trägers: die Winkel halten ihn nur, wo sie sitzen.":
        (
            "[Kippen:Sg] [Träger:du] : [Winkelprofil:les] ne la tiennent que là où elles se "
            "trouvent."),
    (
        "Kürzer heisst weniger Moment in den Schrauben; neben der Ausrundung muss die Mutter Platz"
        " haben"):
        (
            "Plus court signifie moins de [Moment:sg] dans [Schraube:les] ; l’écrou doit avoir de "
            "la place à côté du congé"),
    "Lotrechter Anteil, aus V und M": "Part verticale, due à V et M",
    "Länge der Winkel": "Longueur [Winkelprofil:des]",
    "M in den Schrauben am Trägersteg [kNm]":
        "M dans [Schraube:les] sur [Steg:le] [Träger:du] [kNm]",
    "M in dessen Schrauben am tragenden Bauteil [kNm]":
        "M dans ses [Schraube:pl] sur [Bauteil:le] porteur [kNm]",
    "M16 bis M24 in 8.8, das Gewinde in der Scherfuge, in beiden Schenkeln gleich viele":
        "M16 à M24 en 8.8, le filetage dans le plan de [Schub:sg], autant dans les deux côtés",
    "Normalkraft am tragenden Bauteil": "[Normalkraft:Sg] sur [Bauteil:le] porteur",
    "Ob die Schrauben der beiden Schenkel und der Schlüssel aneinander vorbeikommen.":
        "Si [Schraube:les] des deux côtés et la clé passent sans se gêner.",
    "Randabstand im Schenkel am Trägersteg":
        "Distance au [Rand:sg] dans le côté sur [Steg:le] [Träger:du]",
    "Randabstand im Schenkel am tragenden Bauteil":
        "Distance au [Rand:sg] dans le côté sur [Bauteil:le] porteur",
    "Randabstand im Trägersteg, bis zu seinem Ende":
        "Distance au [Rand:sg] dans [Steg:le] [Träger:du], jusqu’à son extrémité",
    "Randabstand im Winkel oben und unten":
        "Distance au [Rand:sg] dans [Winkelprofil:le] en haut et en bas",
    "Schnitt durch die Winkel": "[Schnitt:Sg] à travers [Winkelprofil:les]",
    "Schrauben übereinander, in jedem Schenkel":
        "[Schraube:Pl] l’un au-dessus de l’autre, dans chaque côté",
    "V je Winkel [kN]": "V par [Winkelprofil:sg] [kN]",
    "Vom Rücken des Winkels zu den Schrauben am tragenden Bauteil":
        "Du dos [Winkelprofil:du] aux [Schraube:pl] sur [Bauteil:le] porteur",
    "Vom Rücken des Winkels zu den Schrauben im Trägersteg":
        "Du dos [Winkelprofil:du] aux [Schraube:pl] dans [Steg:le] [Träger:du]",
    "Von der Mitte des Trägerstegs zu den Schrauben am tragenden Bauteil":
        "Du milieu [Steg:du] [Träger:du] aux [Schraube:pl] sur [Bauteil:le] porteur",
    "Von der Oberkante des Trägers zum Winkel":
        "De [Kante:le] supérieure [Träger:du] à [Winkelprofil:le]",
    "Waagrechter Anteil, aus M": "Part horizontale, due à M",
    "Winkel am Trägersteg": "[Winkelprofil:Sg] sur [Steg:le] [Träger:du]",
    "Winkel am tragenden Bauteil": "[Winkelprofil:Sg] sur [Bauteil:le] porteur",
    (
        "Zug biegt, was ans tragende Bauteil geschraubt ist, und zieht an den Schrauben, mit "
        "Hebelkräften dazu – dafür gibt die SIA 263 keine Formel, und das ist hier nicht geprüft."):
        (
            "La traction fléchit ce qui est boulonné sur [Bauteil:le] porteur et tire sur "
            "[Schraube:les], avec des forces de levier en plus – la SIA 263 ne donne pas de "
            "formule pour cela, et ce n’est pas vérifié ici."),
    "Zwei Winkel": "Deux [Winkelprofil:pl]",
    (
        "die Normalkraft, Zug ist positiv. Zug biegt die Winkel auf, Druck kann sie ausknicken; "
        "für beides gibt die Norm keine Formel, und der Nachweis bleibt offen"):
        (
            "[Normalkraft:le], la traction est positive. La traction ouvre [Winkelprofil:les], la "
            "compression peut les faire flamber ; [Norm:le] ne donne de formule ni pour l’une ni "
            "pour l’autre, et [Nachweis:le] reste ouverte"),
    "im Schenkel am Trägersteg": "dans le côté sur [Steg:le] [Träger:du]",
    "im Schenkel am tragenden Bauteil": "dans le côté sur [Bauteil:le] porteur",
    "in den Schrauben am Trägersteg": "dans [Schraube:les] sur [Steg:le] [Träger:du]",
    "in den Schrauben eines Winkels am tragenden Bauteil":
        "dans [Schraube:les] d’[Winkelprofil:un] sur [Bauteil:le] porteur",
    "vom Trägersteg zu den Schrauben am tragenden Bauteil, in jedem Winkel gleich":
        (
            "[Steg:du] [Träger:du] aux [Schraube:pl] sur [Bauteil:le] porteur, la même dans chaque"
            " [Winkelprofil:sg]"),
    (
        "von der Fläche des tragenden Bauteils zu den Schrauben im Trägersteg. V mal w_1 ist ihr "
        "Moment"):
        (
            "de la face [Bauteil:du] porteur aux [Schraube:pl] dans [Steg:le] [Träger:du]. V fois "
            "w_1 est leur [Moment:sg]"),
    "von der Schraube zum oberen und unteren Rand des Winkels":
        "[Schraube:du] au [Rand:sg] supérieur et inférieur [Winkelprofil:du]",
    (
        "zwischen dem Ende des Trägers und dem tragenden Bauteil; er nimmt Toleranzen auf und "
        "lässt den Träger sich verdrehen"):
        (
            "entre l’extrémité [Träger:du] et [Bauteil:le] porteur ; il absorbe les tolérances et "
            "laisse [Träger:le] tourner"),
    "{blech}: Fläche ohne die Löcher, alle {n} zusammen":
        "{blech} : aire sans les trous, les {n} ensemble",
    "{blech}: Lochleibung lotrecht": "{blech} : [Lochleibung:sg] verticale",
    "{blech}: Lochleibung waagrecht": "{blech} : [Lochleibung:sg] horizontale",
    "{blech}: Widerstandsmoment ohne die Löcher, alle {n} zusammen":
        "{blech} : [Widerstandsmoment:sg] sans les trous, les {n} ensemble",
    (
        "{traeger} an {tragend}, {anschluss}: ein Winkel {winkel}, je Schenkel {n} Schrauben "
        "{schraube}, einschnittig."):
        (
            "{traeger} sur {tragend}, {anschluss} : [Winkelprofil:un] {winkel}, {n} [Schraube:pl] "
            "{schraube} par côté, en simple [Schub:sg]."),
    (
        "{traeger} an {tragend}, {anschluss}: zwei Winkel {winkel}, je Schenkel {n} Schrauben "
        "{schraube}, am Trägersteg zweischnittig."):
        (
            "{traeger} sur {tragend}, {anschluss} : deux [Winkelprofil:pl] {winkel}, {n} "
            "[Schraube:pl] {schraube} par côté, en double [Schub:sg] sur [Steg:le] [Träger:du]."),
    (
        "üblich: die Schrauben im Trägersteg scheren zweimal ab, und nichts zieht den Träger zur "
        "Seite"):
        (
            "usuel : [Schraube:les] dans [Steg:le] [Träger:du] sont cisaillés deux fois, et rien "
            "ne tire [Träger:le] de côté"),
    "Das Verdrehen des Winkels, weil er nur auf einer Seite des Stegs liegt.":
        "[Torsion:Le] [Winkelprofil:du], parce qu’elle n’est que d’un côté [Steg:du].",
    "5 bis 10 mm dick; zusammen tragen sie meist viel mehr als das Holz":
        "5 à 10 mm d’épaisseur ; ensemble, elles portent en général bien plus que [Holz:le]",
    "8.8 trägt höchstens 1.4-mal so viel wie 4.6, und nur in dickerem Holz":
        "8.8 porte au plus 1.4 fois autant que 4.6, et seulement si [Holz:le] est plus épais",
    "Ab dieser Dicke trägt das Holz voll":
        "À partir de cette épaisseur, [Holz:le] porte pleinement",
    "Abstand untereinander, längs der Faser": "Entraxe entre elles, parallèlement au fil",
    "Abstände der Bolzen": "Distances [Schraube:des]",
    "Bolzen im Holz": "[Schraube:Pl] dans [Holz:le]",
    "Das Holz ist dünn: es bricht, bevor sich der Stift biegt.":
        "[Holz:Le] est mince : il rompt avant que la tige ne plie.",
    "Der Stift biegt sich, bevor das Holz bricht.": "La tige plie avant que [Holz:le] ne rompe.",
    "Dicke eines Blechs": "Épaisseur d’[Blech:un]",
    (
        "Die Stifte sitzen {versatz:.0f} mm neben der Achse des Holzes: eine Normalkraft bringt "
        "dazu das Moment N · {versatz:.0f} mm."):
        (
            "Les tiges se trouvent à {versatz:.0f} mm de [Achse:le] [Holz:du] : [Normalkraft:un] "
            "ajoute donc [Moment:le] N · {versatz:.0f} mm."),
    "Durchmesser der Stifte": "Diamètre des tiges",
    "Ein einzelner Stift hält das Holz nicht gegen Verdrehen: es braucht mindestens zwei.":
        (
            "Une seule tige ne retient pas [Holz:le] contre [Verdrehung:le] : il en faut au moins "
            "deux."),
    "Fliessmoment des Stifts": "[Moment:Sg] d’écoulement de la tige",
    "Grösste Querkraft im Holz, zwischen den Stiften":
        "Plus grand [Querkraft:sg] dans [Holz:le], entre les tiges",
    "Hebelarm vom Gelenk zu den Stiften": "[Hebelarm:Sg] entre [Gelenk:le] et les tiges",
    "Hilfswert je Scherfuge": "Valeur auxiliaire par plan de [Schub:sg]",
    (
        "Holz und Bleche sind miteinander gebohrt, das Loch ist überall 1 mm grösser als der "
        "Bolzen ({stelle}), und in den Fugen liegt der glatte Schaft."):
        (
            "[Holz:Le] et [Blech:les] sont percés ensemble, le trou est partout 1 mm plus grand "
            "que [Schraube:le] ({stelle}), et la tige lisse se trouve dans les plans de "
            "[Schub:sg]."),
    "Kraft des am stärksten ausgenützten Stifts": "Force de la tige la plus sollicitée",
    "Kraft gegen Widerstand eines Stifts": "Force contre [Widerstand:sg] d’une tige",
    "M in den Stiften [kNm]": "M dans les tiges [kNm]",
    (
        "M12 bis M20 in 4.6 oder 8.8. Ein Passbolzen oder Stabdübel trägt gleich viel, gibt aber "
        "weniger nach: sein Loch hat kein Spiel"):
        (
            "M12 à M20 en 4.6 ou 8.8. Un [Schraube:sg] ajusté ou [Stabdübel:un] porte autant, mais"
            " cède moins : son trou n’a pas de jeu"),
    "Nur ein Stift in Faserrichtung": "Une seule tige dans [Faserrichtung:le]",
    "Restquerschnitt, ohne die Löcher": "[Querschnitt:Sg] nette, sans les trous",
    "Schnitt durch die Bolzen": "[Schnitt:Sg] à travers les [Schraube:pl]",
    "Verschiebungsmodul je Stift und Fuge, längs der Faser":
        "Module de [Verschiebung:sg] par tige et par joint, parallèlement au fil",
    "Widerstand eines Stifts, alle Fugen zusammen":
        "[Widerstand:Sg] d’une tige, tous les joints ensemble",
    "Zugfestigkeit der Bolzen": "[Zugfestigkeit:Sg] [Schraube:des]",
    "Zwei Bleche aussen am Holz, mit Bolzen durch alles: für Zug, Druck, Querkraft und Moment":
        (
            "Deux [Blech:pl] à l’extérieur [Holz:du], avec des [Schraube:pl] traversant le tout : "
            "pour traction, compression, [Querkraft:sg] et [Moment:sg]"),
    "der Block mit den Stiften, der ausreisst": "le bloc avec les tiges qui s’arrache",
    (
        "der Punkt auf der Achse des Holzes, an dem V, N und M gelten. Bis zu den Stiften kommt "
        "das Moment V · z dazu"):
        (
            "le point sur [Achse:le] [Holz:du] où V, N et M s’appliquent. Jusqu’aux tiges s’ajoute"
            " [Moment:le] V · z"),
    "längs der Faser, von Stift zu Stift": "parallèlement au fil, de tige à tige",
    (
        "sitzen die Stifte nahe am beanspruchten Rand, reissen sie das Holz quer zur Faser auf. "
        "Den Widerstand der Verstärkung gibt der Hersteller an"):
        (
            "si les tiges se trouvent près [Rand:du] sollicité, elles fendent [Holz:le] "
            "perpendiculairement au fil. Le fabricant indique [Widerstand:le] du renforcement"),
    "zwei gleiche Bleche, je eines auf jeder Seite des Holzes. Jedes bekommt die Hälfte":
        "deux [Blech:pl] identiques, une de chaque côté [Holz:du]. Chacune reçoit la moitié",
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Blechen von {t:.0f} mm, mit {n} Bolzen "
        "{bolzen} {klasse}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, entre deux [Blech:pl] de {t:.0f} mm, avec {n} "
            "[Schraube:pl] {bolzen} {klasse}."),
    "Zur Verschiebung kommt der Schlupf dazu, das halbe bis ganze Lochspiel ({stelle}).":
        (
            "[Verschiebung:Au] s’ajoute le jeu initial, de la moitié à la totalité du jeu du trou "
            "({stelle})."),
    "Alle zusammen, linear": "Tous ensemble, linéairement",
    "Das Knicken der Laschen unter Druck.": "[Knicken:Le] [Lasche:des] en compression.",
    "Dicke einer Lasche": "Épaisseur d’un [Lasche:sg]",
    "Die Kraft greift an der Fuge an: das biegt das Holz quer":
        "La force agit à l’interface : cela fléchit [Holz:le] latéralement",
    "Die halbe Fuge zwischen den Stäben, null, wo sie sich berühren":
        "La moitié du vide entre [Stab:les], zéro là où elles se touchent",
    (
        "Ein Stab in der Länge gestossen, mit zwei Laschen aus Holz und Bolzen durch alle drei: "
        "für Zug, Druck, Querkraft und Moment"):
        (
            "[Stab:Un] aboutée en longueur, avec deux [Lasche:pl] en [Holz:sg] et des "
            "[Schraube:pl] à travers les trois : pour traction, compression, [Querkraft:sg] et "
            "[Moment:sg]"),
    "Einer Seite, mit der Holzfeuchte – der ganze Stoss ist halb so steif":
        "D’un côté, avec l’humidité [Holz:du] – l’aboutage entier est deux fois moins rigide",
    "Hebelarm von der Mitte des Stosses zu den Bolzen":
        "[Hebelarm:Sg] du milieu de l’aboutage [Schraube:aux]",
    "Hilfswert, wenn beide Hölzer dick genug sind":
        "Valeur auxiliaire lorsque les deux [Holz:pl] sont assez épais",
    "Holz–Holz": "[Holz:Sg]–[Holz:sg]",
    "Laschen": "[Lasche:Pl]",
    "Mitte bis Hirnholz": "Du milieu [Hirnholz:au]",
    "Mitte des Stosses": "Milieu de l’aboutage",
    "Mittelholz zu Seitenholz": "[Holz:Sg] central sur [Holz:sg] latéral",
    (
        "Stab und Laschen sind miteinander gebohrt, 1 mm grösser als der Bolzen ({stelle}). In den"
        " Fugen liegt der glatte Schaft, unter Kopf und Mutter je eine Unterlagsscheibe. Dass die "
        "Stäbe aufeinander drücken, zählt nicht."):
        (
            "[Stab:Sg] et [Lasche:pl] sont percés ensemble, 1 mm de plus que [Schraube:le] "
            "({stelle}). La tige lisse se trouve aux interfaces, avec une rondelle sous la tête et"
            " sous l’écrou. Que [Stab:les] s’appuient l’une contre l’autre ne compte pas."),
    "Von der Mitte des Stosses bis zum Hirnholz": "Du milieu de l’aboutage [Hirnholz:au]",
    "der Stab": "[Stab:le]",
    (
        "die Normalkraft, Zug ist positiv. Auch ein Druck geht ganz über die Bolzen, nicht von "
        "Stab zu Stab"):
        (
            "[Normalkraft:le], la traction est positive. Même une compression passe entièrement "
            "par [Schraube:les], pas de [Stab:sg] à [Stab:sg]"),
    (
        "dort gelten V, N und M. Bis zu den Bolzen kommt das Moment V · z dazu. Gerechnet ist eine"
        " Seite, die andere ist gleich"):
        (
            "V, N et M y sont définis. Jusqu’[Schraube:aux] s’ajoute [Moment:le] V · z. Un côté "
            "est calculé, l’autre est identique"),
    "ein Moment, positiv mit Zug unten": "[Moment:un], positif avec traction en bas",
    "eine Lasche": "[Lasche:un]",
    "je Kombination die Bemessungswerte in der Mitte des Stosses":
        "par combinaison [Bemessungswert:les] au milieu de l’aboutage",
    (
        "je halb so dick wie der Stab. Unter Zug braucht es oft mehr: die Bolzen ziehen an der "
        "Innenseite der Lasche und biegen sie"):
        (
            "chacun deux fois moins épais que [Stab:le]. En traction il faut souvent davantage : "
            "[Schraube:les] tirent sur la face intérieure [Lasche:du] et le fléchissent"),
    (
        "zwei gleiche Laschen aus Holz, so hoch wie der Stab, je eine auf jeder Seite. Jede "
        "bekommt die Hälfte"):
        (
            "deux [Lasche:pl] identiques en [Holz:sg], aussi hauts que [Stab:le], un de chaque "
            "côté. Chacun en reprend la moitié"),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Laschen aus {lasche} von {t:.0f} mm, auf "
        "jeder Seite des Stosses mit {n} Bolzen {bolzen} {klasse}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, entre deux [Lasche:pl] en {lasche} de {t:.0f} mm, de "
            "chaque côté de l’aboutage avec {n} [Schraube:pl] {bolzen} {klasse}."),
    "Biegewiderstand des Restquerschnitts quer":
        "[Biegewiderstand:Sg] latérale de [Querschnitt:le] nette",
    "Zwei Hölzer, ohne Bleche dazwischen": "Deux [Holz:pl], sans [Blech:pl] entre eux",
    "Zwei Scherfugen, je mit dem kleineren Hilfswert":
        "Deux plans de [Schub:sg], chacun avec la plus petite valeur auxiliaire",
    "Ab dieser Dicke trägt das zweite Holz voll":
        "À partir de cette épaisseur, le second [Holz:sg] porte pleinement",
    "Abstand der Reihen, quer zur Faser des Stabs":
        "Distance entre les rangées, perpendiculairement au fil [Stab:du]",
    "Abstand untereinander, längs der Faser des Stabs":
        "Distance entre eux, le long du fil [Stab:du]",
    "Breite des zweiten Holzes, bei zweien die eines einzelnen":
        "Largeur du second [Holz:sg] ; s’il y en a deux, celle d’un seul",
    "Das zweite Holz besteht aus zwei gleichen, der Stab liegt dazwischen":
        "Le second [Holz:sg] est formé de deux pièces identiques, [Stab:le] est entre elles",
    "Das zweite Holz ist dick genug": "Le second [Holz:sg] est assez épais",
    (
        "Das zweite Holz unter seinen eigenen Kräften, geschwächt durch die Löcher; auch, dass es "
        "auf beiden Seiten weit genug weiterläuft."):
        (
            "Le second [Holz:sg] sous ses propres forces, affaibli par les trous ; et qu’il se "
            "prolonge assez loin des deux côtés."),
    "Der Stab": "[Stab:Le]",
    "Der Stab besteht aus zwei gleichen Hölzern, eines auf jeder Seite des zweiten":
        "[Stab:Le] est formée de deux [Holz:pl] identiques, un de chaque côté du second",
    "Der ganzen Kreuzung längs des Stabs, mit der Holzfeuchte":
        "De tout le croisement le long [Stab:du], avec l’humidité [Holz:du]",
    (
        "Die Hölzer sind miteinander gebohrt, 1 mm grösser als der Bolzen ({stelle}). In den Fugen"
        " liegt der glatte Schaft, unter Kopf und Mutter je eine Unterlagsscheibe. Dass die Hölzer"
        " aufeinander reiben, zählt nicht."):
        (
            "Les [Holz:pl] sont percés ensemble, 1 mm de plus que [Schraube:le] ({stelle}). La "
            "tige lisse se trouve aux interfaces, avec une rondelle sous la tête et sous l’écrou. "
            "Le frottement entre les [Holz:pl] ne compte pas."),
    "Ein einzelner Bolzen trägt kein Moment: es braucht mindestens zwei.":
        "Un seul [Schraube:sg] ne reprend pas de [Moment:sg] : il en faut au moins deux.",
    "Eine Scherfuge, mit dem kleineren Hilfswert":
        "Un plan de [Schub:sg], avec la plus petite valeur auxiliaire",
    (
        "Eine Zange aus zweimal {holz}, je {b:.0f} × {h:.0f} mm, um {zweites}, {b_2:.0f} × "
        "{h_2:.0f} mm, unter {gamma:.0f}°, mit {n} {bolzen} {klasse}."):
        (
            "Une moise de deux {holz}, {b:.0f} × {h:.0f} mm chacun, autour de {zweites}, {b_2:.0f}"
            " × {h_2:.0f} mm, à {gamma:.0f}°, avec {n} {bolzen} {klasse}."),
    "Frei, ab den Mindestabständen der Tabelle 20 in beiden Hölzern":
        "Libres, à partir des distances minimales du tableau 20 dans les deux [Holz:pl]",
    "Hilfswert am zweiten Holz": "Valeur auxiliaire au second [Holz:sg]",
    "Höhe des zweiten Holzes, quer zu seiner Faser":
        "Hauteur du second [Holz:sg], perpendiculairement à son fil",
    (
        "Im zweiten Holz ist ein Bolzen zu nah am Rand: {ist:.0f} mm, es braucht mindestens "
        "{ab:.0f} mm ({stelle})."):
        (
            "Dans le second [Holz:sg], [Schraube:un] est trop près [Rand:du] : {ist:.0f} mm, il "
            "faut au moins {ab:.0f} mm ({stelle})."),
    "Im zweiten Holz liegt die Kraft schräg oder quer":
        "Dans le second [Holz:sg], la force est oblique ou perpendiculaire au fil",
    (
        "Im zweiten Holz sind zwei Bolzen zu nah beieinander: {ist:.0f} mm, es braucht in dieser "
        "Richtung mindestens {ab:.0f} mm ({stelle})."):
        (
            "Dans le second [Holz:sg], deux [Schraube:pl] sont trop proches : {ist:.0f} mm, il "
            "faut au moins {ab:.0f} mm dans cette direction ({stelle})."),
    "Längs des Stabs": "Le long [Stab:du]",
    (
        "Nach Tabelle 20 der SIA 265, in beide Richtungen 7 Durchmesser: quer zum einen Holz ist "
        "oft längs zum anderen"):
        (
            "Selon le tableau 20 de la SIA 265, 7 diamètres dans les deux directions : en travers "
            "d’un [Holz:sg], c’est souvent le long de l’autre"),
    "Quer zum Stab": "En travers [Stab:du]",
    "Querzug": "[Querzug:Sg]",
    "Richtung der Kraft, vom Stab aus nach oben gedreht":
        "Direction de la force, tournée vers le haut à partir [Stab:du]",
    "Stab als Zange": "[Stab:Sg] en moise",
    "Stab in der Mitte": "[Stab:Sg] au milieu",
    "Vom Stab aus nach oben gedreht, 90° ist rechtwinklig":
        "Tourné vers le haut à partir [Stab:du], 90° est perpendiculaire",
    "Von der äussersten Spalte bis zum Hirnholz des Stabs":
        "Des [Schraube:pl] extrêmes [Hirnholz:au] [Stab:du]",
    "Winkel": "Inclinaison",
    "Winkel zwischen Stab und zweitem Holz": "Inclinaison entre [Stab:le] et le second [Holz:sg]",
    "Zwei Hölzer": "Deux [Holz:pl]",
    "Zwei Hölzer liegen aneinander: eine Scherfuge":
        "Deux [Holz:pl] sont l’un contre l’autre : un plan de [Schub:sg]",
    (
        "Zwei Hölzer unter einem Winkel, nebeneinander oder eines als Zange um das andere, mit "
        "Bolzen"):
        (
            "Deux [Holz:pl] qui se croisent, côte à côte ou l’un en moise autour de l’autre, avec "
            "des [Schraube:pl]"),
    "Zweites Holz zum ersten": "Second [Holz:sg] sur premier",
    "das Holz, an dem der Stab hängt. Es läuft auf beiden Seiten weiter":
        "le [Holz:sg] auquel [Stab:le] est attachée. Il se prolonge des deux côtés",
    (
        "das Holz, das hier endet: V, N und M sind seine Kräfte, im Schnittpunkt der beiden "
        "Achsen. Dort liegt auch die Mitte der Bolzen"):
        (
            "le [Holz:sg] qui se termine ici : V, N et M sont ses forces, là où les deux "
            "[Achse:pl] se croisent. Le centre des [Schraube:pl] s’y trouve aussi"),
    "das zweite Holz": "le second [Holz:sg]",
    "die Abstände müssen in beiden stimmen. Darum sind die üblichen in beide Richtungen gleich":
        (
            "les distances doivent convenir dans les deux. C’est pourquoi les distances usuelles "
            "sont égales dans les deux directions"),
    "die Normalkraft des Stabs, Zug ist positiv":
        "[Normalkraft:le] [Stab:du], la traction est positive",
    "die Querkraft des Stabs, quer zu seiner Faser":
        "[Querkraft:le] [Stab:du], perpendiculairement à son fil",
    "ein Holz des Stabs": "un [Holz:sg] [Stab:du]",
    "ein Holz des zweiten": "un [Holz:sg] du second",
    "ein Moment, das die Bolzen drehen; in einem Gelenk null":
        "[Moment:un] qui fait tourner les [Schraube:pl] ; nul dans [Gelenk:un]",
    "je Kombination die Bemessungswerte am Ende des Stabs":
        "par combinaison les [Bemessungswert:pl] à l’extrémité [Stab:du]",
    (
        "vom Stab aus nach oben gedreht. Bei 90° drückt der Bolzen hier quer zur Faser, wenn er im"
        " Stab längs drückt: das trägt weniger"):
        (
            "tourné vers le haut à partir [Stab:du]. À 90°, [Schraube:le] appuie ici "
            "perpendiculairement au fil quand il appuie le long du fil dans [Stab:le] : cela porte"
            " moins"),
    (
        "zieht der Stab quer zur Faser, reisst er dieses Holz auf. Sitzen die Bolzen weit genug "
        "vom gezogenen Rand weg, braucht es keine Verstärkung"):
        (
            "si [Stab:le] tire perpendiculairement au fil, elle fend ce [Holz:sg]. Si les "
            "[Schraube:pl] sont assez loin [Rand:du] tiré, aucun renforcement n’est nécessaire"),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, neben {zweites}, {b_2:.0f} × {h_2:.0f} mm, unter "
        "{gamma:.0f}°, mit {n} {bolzen} {klasse}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, à côté de {zweites}, {b_2:.0f} × {h_2:.0f} mm, à "
            "{gamma:.0f}°, avec {n} {bolzen} {klasse}."),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zweimal {zweites}, je {b_2:.0f} × {h_2:.0f} mm, "
        "unter {gamma:.0f}°, mit {n} {bolzen} {klasse}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, entre deux {zweites}, {b_2:.0f} × {h_2:.0f} mm chacun, "
            "à {gamma:.0f}°, avec {n} {bolzen} {klasse}."),
    (
        "V, N und M gelten im Schnittpunkt der Achsen. Dort liegt die Mitte der Bolzen: es gibt "
        "keinen Hebelarm."):
        (
            "V, N et M valent là où les [Achse:pl] se croisent. Le centre des [Schraube:pl] s’y "
            "trouve : il n’y a pas de [Hebelarm:sg]."),
    "Das Verdrehen der Hölzer um ihre eigene Achse, weil sie nebeneinander liegen.":
        (
            "Que les [Holz:pl] tournent autour de leur propre [Achse:sg], parce qu’ils sont côte à"
            " côte."),
    "Ihr Winkel zur Faser des zweiten Holzes": "Son inclinaison sur le fil du second [Holz:sg]",
    "Winkel zum Stab": "Inclinaison sur [Stab:le]",
    (
        "Am Material «{name}» ist f_c,90,d auf {ist:.2f} N/mm² geändert. Das zählt hier nicht: für"
        " diese Lage gilt der Wert der Norm für {sorte}."):
        (
            "Dans [Material:le] « {name} », f_c,90,d a été modifié à {ist:.2f} N/mm². Cela ne "
            "compte pas ici : pour cette position, la valeur de [Norm:le] pour {sorte} s’applique."),
    "Auf der Seite des Auflagers: an der Ecke reisst der Träger quer zur Faser auf":
        "Du côté [Auflager:du] : au coin, [Träger:le] se fend perpendiculairement au fil",
    "Auf der anderen Seite: das Auflager drückt die Ecke zusammen":
        "De l’autre côté : [Auflager:le] comprime le coin",
    "Auflager": "[Auflager:Sg]",
    "Auflager bis Ecke": "De [Auflager:le] au coin",
    "Auflagerlänge": "Longueur [Auflager:du]",
    "Auflagerlänge, längs des Trägers": "Longueur [Auflager:du], le long [Träger:du]",
    "Beiwert für die Lage der Fläche": "Coefficient pour la position de la surface",
    "Bis zum nächsten Träger": "Jusqu’à [Träger:le] la plus proche",
    "Bis zur nächsten Fläche": "Jusqu’à la surface la plus proche",
    "Bis zur nächsten Stütze": "Jusqu’à [Stütze:le] la plus proche",
    "Breite der Schwelle": "Largeur [Schwelle:du]",
    "Breite der Stütze, quer zum Träger": "Largeur [Stütze:du], en travers [Träger:du]",
    "Breite der Stütze, quer zur Schwelle": "Largeur [Stütze:du], en travers [Schwelle:du]",
    "Breite des Trägers": "Largeur [Träger:du]",
    "Breite des Unterzugs, längs des Trägers":
        "Largeur [Balken:du] en retombée, le long [Träger:du]",
    "Darf grösser sein": "Peut être plus grand",
    (
        "Der Träger kann höchstens auf der ganzen Breite des Unterzugs aufliegen: {ist:.0f} mm "
        "Auflagerlänge auf {bis:.0f} mm."):
        (
            "[Träger:Le] peut s’appuyer au plus sur toute la largeur [Balken:du] en retombée : "
            "{ist:.0f} mm de longueur [Auflager:du] sur {bis:.0f} mm."),
    "Der Träger liegt mit seiner ganzen Höhe auf": "[Träger:Le] s’appuie avec toute sa hauteur",
    "Der Träger selbst, auch sein Kippen am Auflager.":
        "[Träger:Le] elle-même, y compris son basculement à [Auflager:le].",
    "Der Unterzug selbst.": "[Balken:Le] en retombée elle-même.",
    "Die Ausklinkung ist so tief wie der Träger hoch: es bleibt nichts übrig.":
        "[Ausklinkung:Le] est aussi profond que [Träger:le] est haute : il ne reste rien.",
    "Die Biegung im Rest des Trägers an der Ecke der Ausklinkung.":
        "[Biegung:Le] dans le reste [Träger:du] au coin [Ausklinkung:du].",
    (
        "Die Norm rechnet eine Ausklinkung nur bis zur halben Trägerhöhe und bis zu einem Abstand "
        "c von 0.4 · h ({stelle}): hier c = {c:.0f} mm, erlaubt sind {bis:.0f} mm."):
        (
            "[Norm:Le] ne traite [Ausklinkung:un] que jusqu’à la moitié de la hauteur [Träger:du] "
            "et jusqu’à une distance c de 0.4 · h ({stelle}) : ici c = {c:.0f} mm, {bis:.0f} mm "
            "sont admis."),
    "Die Stirn einer Stütze aus Holz: sie wird längs der Faser gedrückt":
        "L’extrémité [Stütze:du] en [Holz:sg] : elle est comprimée le long du fil",
    (
        "Diese Kraft hebt den Träger ab: das braucht eine Verankerung, und die ist hier nicht "
        "geprüft."):
        "Cette force soulève [Träger:le] : il faut [Verankerung:un], qui n’est pas contrôlé ici.",
    "Druck zwischen den Hölzern": "Compression entre les [Holz:pl]",
    "Druckfestigkeit quer zur Faser für dieses Verfahren":
        "[Druckfestigkeit:Sg] perpendiculairement au fil pour cette [Verfahren:sg]",
    "Druckfestigkeit quer zur Faser, am Ende eines Trägers":
        "[Druckfestigkeit:Sg] perpendiculairement au fil, à l’extrémité [Träger:du]",
    "Druckfestigkeit quer zur Faser, mit Vorholz auf beiden Seiten":
        "[Druckfestigkeit:Sg] perpendiculairement au fil, avec un débord des deux côtés",
    "Ein Holz, das quer zum Träger durchläuft: auch es wird quer zur Faser gedrückt":
        (
            "[Holz:Un] qui passe en travers [Träger:du] : lui aussi est comprimé "
            "perpendiculairement au fil"),
    (
        "Ein Träger aus Holz liegt auf einem Unterzug oder einer Stütze, mit oder ohne "
        "Ausklinkung: für die Auflagerkraft"):
        (
            "[Träger:Un] en [Holz:sg] repose sur [Balken:un] en retombée ou [Stütze:un], avec ou "
            "sans [Ausklinkung:sg] : pour [Auflagerkraft:le]"),
    "Eindrückung": "Enfoncement",
    "Eine Fläche, die in der Faser bis 30 mm weiter reicht, mit einem Beiwert":
        "Une surface qui s’étend jusqu’à 30 mm de plus le long du fil, avec un coefficient",
    "Eine Stütze aus Holz steht auf einem liegenden Holz und drückt es quer zur Faser: für Druck":
        (
            "[Stütze:Un] en [Holz:sg] repose sur [Holz:un] couché et le comprime "
            "perpendiculairement au fil : pour la compression"),
    "Festwert der Holzart": "Constante de l’essence",
    (
        "Für Laubholz nennt die Norm keinen Beiwert ({stelle}): diese Ausklinkung braucht eine "
        "Verstärkung."):
        (
            "Pour les feuillus, [Norm:le] n’indique aucun coefficient ({stelle}) : ce "
            "[Ausklinkung:sg] a besoin d’un renforcement."),
    "Grössere Eindrückungen des Holzes schaden dem Tragwerk nicht: das ist nachgewiesen.":
        "Des enfoncements plus grands [Holz:du] ne nuisent pas à [Tragwerk:le] : c’est démontré.",
    (
        "Holz bricht quer zur Faser nicht, es drückt sich ein. Wo grössere Eindrückungen dem "
        "Tragwerk nicht schaden, lässt die Norm mehr zu: das muss nachgewiesen sein"):
        (
            "[Holz:Le] ne casse pas perpendiculairement au fil, il s’enfonce. Là où des "
            "enfoncements plus grands ne nuisent pas à [Tragwerk:le], [Norm:le] admet davantage : "
            "cela doit être démontré"),
    "Höhe der Schwelle": "Hauteur [Schwelle:du]",
    "Höhe des Trägers": "Hauteur [Träger:du]",
    "Höhe des Unterzugs": "Hauteur [Balken:du] en retombée",
    "Höhe, die über dem Auflager bleibt": "Hauteur qui reste sur [Auflager:le]",
    "Keine Minderung: das Auflager drückt die Ecke zusammen":
        "Pas de réduction : [Auflager:le] comprime le coin",
    "Keine Minderung: die Verstärkung nimmt den Querzug":
        "Pas de réduction : le renforcement reprend [Querzug:le]",
    "Keine|ausklinkung": "Aucun",
    "Klein halten": "Garder petit",
    "Lichter Abstand zum nächsten Träger auf dem Unterzug":
        "Distance libre jusqu’à [Träger:le] la plus proche sur [Balken:le] en retombée",
    "Lichter Abstand zur nächsten Kontaktfläche am Träger":
        "Distance libre jusqu’à la surface de contact la plus proche sur [Träger:le]",
    "Lichter Abstand zur nächsten Stütze auf der Schwelle":
        "Distance libre jusqu’à [Stütze:le] la plus proche sur [Schwelle:le]",
    "Länge in der Faser, die mitträgt": "Longueur le long du fil qui participe",
    "Längs der Schwelle": "Le long [Schwelle:du]",
    "Minderung, weil die Ecke das Holz quer zur Faser aufreisst":
        "Réduction, car le coin fend [Holz:le] perpendiculairement au fil",
    "Mit dem Anhang C": "Avec l’annexe C",
    "Mit den Tabellen 6 und 7": "Avec les tableaux 6 et 7",
    "Mit den gewöhnlichen Werten": "Avec les valeurs habituelles",
    (
        "Mit den höheren Werten: nur, wo nachgewiesen ist, dass grössere Eindrückungen dem "
        "Tragwerk nicht schaden"):
        (
            "Avec les valeurs plus élevées : seulement là où il est démontré que des enfoncements "
            "plus grands ne nuisent pas à [Tragwerk:le]"),
    (
        "Neben der Fläche geht das Holz nicht auf beiden Seiten mindestens 100 mm weiter: es gilt "
        "der allgemeine Wert."):
        (
            "À côté de la surface, [Holz:le] ne se prolonge pas d’au moins 100 mm des deux côtés :"
            " la valeur générale s’applique."),
    "Quer zur Schwelle": "En travers [Schwelle:du]",
    "Querkraft an der Ausklinkung": "[Querkraft:Sg] [Ausklinkung:au]",
    "Querkraft, die der Rest des Trägers trägt": "[Querkraft:Sg] que porte le reste [Träger:du]",
    "Querzug gegen Widerstand der Verstärkung":
        "[Querzug:Sg] contre [Widerstand:sg] du renforcement",
    "Schnitt quer zum Träger": "[Schnitt:Sg] en travers [Träger:du]",
    "Schnitt quer zur Schwelle": "[Schnitt:Sg] en travers [Schwelle:du]",
    "Schwelle": "[Schwelle:Sg]",
    "So weit geht die Schwelle neben der Stütze weiter":
        "De combien [Schwelle:le] se prolonge à côté [Stütze:du]",
    "Stirn": "Bout",
    "Stütze quer zum Träger": "[Stütze:Sg] en travers [Träger:du]",
    (
        "Stütze {b:.0f} × {h:.0f} mm aus {holz} auf einer Schwelle {b_2:.0f} × {h_2:.0f} mm aus "
        "{holz_2}. N wirkt in der Achse der Stütze."):
        (
            "[Stütze:Sg] {b:.0f} × {h:.0f} mm en {holz} sur [Schwelle:un] {b_2:.0f} × {h_2:.0f} mm"
            " en {holz_2}. N agit dans [Achse:le] [Stütze:du]."),
    "Tiefe der Ausklinkung": "Profondeur [Ausklinkung:du]",
    "Tiefe der Stütze, längs der Schwelle": "Profondeur [Stütze:du], le long [Schwelle:du]",
    (
        "Träger {b:.0f} × {h:.0f} mm aus {holz}, {l:.0f} mm aufgelegt auf eine {b_S:.0f} mm breite"
        " Stütze aus {holz_2}. V ist die ganze Kraft, die er hier abgibt."):
        (
            "[Träger:Sg] {b:.0f} × {h:.0f} mm en {holz}, posée sur {l:.0f} mm sur [Stütze:un] de "
            "{b_S:.0f} mm de largeur en {holz_2}. V est toute la force qu’elle transmet ici."),
    (
        "Träger {b:.0f} × {h:.0f} mm aus {holz}, {l:.0f} mm aufgelegt auf einen Unterzug {b_2:.0f}"
        " × {h_2:.0f} mm aus {holz_2}. V ist die ganze Kraft, die er hier abgibt."):
        (
            "[Träger:Sg] {b:.0f} × {h:.0f} mm en {holz}, posée sur {l:.0f} mm sur [Balken:un] en "
            "retombée {b_2:.0f} × {h_2:.0f} mm en {holz_2}. V est toute la force qu’elle transmet "
            "ici."),
    "Unterlage": "Repose sur",
    "Unterzug": "[Balken:Sg] en retombée",
    "Unterzug, Breite": "[Balken:Sg] en retombée, largeur",
    "Unterzug, Höhe": "[Balken:Sg] en retombée, hauteur",
    "Unterzug, Vorholz links": "[Balken:Sg] en retombée, débord à gauche",
    "Unterzug, Vorholz rechts": "[Balken:Sg] en retombée, débord à droite",
    "Vom Rand der Fläche bis zum Ende des Trägers":
        "[Rand:Du] de la surface jusqu’à l’extrémité [Träger:du]",
    "Vom Rand des Auflagers bis zur Ecke der Ausklinkung":
        "[Rand:Du] [Auflager:du] jusqu’au coin [Ausklinkung:du]",
    "Von der Auflagerkraft bis zur Ecke der Ausklinkung":
        "De [Auflagerkraft:le] jusqu’au coin [Ausklinkung:du]",
    "Vorholz": "Débord",
    "Vorholz der Schwelle links der Stütze": "Débord [Schwelle:du] à gauche [Stütze:du]",
    "Vorholz der Schwelle rechts der Stütze": "Débord [Schwelle:du] à droite [Stütze:du]",
    "Vorholz des Unterzugs auf der anderen Seite des Trägers":
        "Débord [Balken:du] en retombée de l’autre côté [Träger:du]",
    "Vorholz des Unterzugs auf der einen Seite des Trägers":
        "Débord [Balken:du] en retombée d’un côté [Träger:du]",
    "Vorholz links": "Débord à gauche",
    "Vorholz rechts": "Débord à droite",
    "Was den Träger seitlich hält, und eine Kraft, die ihn abhebt.":
        "Ce qui maintient [Träger:le] latéralement, et une force qui la soulève.",
    "Was die Kontaktfläche trägt, quer zur Faser gedrückt":
        "Ce que porte la surface de contact, comprimée perpendiculairement au fil",
    "Was die Stirn trägt, längs der Faser gedrückt":
        "Ce que porte le bout, comprimé le long du fil",
    "Was die Stütze seitlich hält, und eine Kraft, die sie abhebt.":
        "Ce qui maintient [Stütze:le] latéralement, et une force qui la soulève.",
    "Was die Verstärkung quer zur Faser halten muss":
        "Ce que le renforcement doit retenir perpendiculairement au fil",
    "Was die wirksame Fläche trägt, quer zur Faser gedrückt":
        "Ce que porte la surface efficace, comprimée perpendiculairement au fil",
    "Was unter der Schwelle liegt.": "Ce qui se trouve sous [Schwelle:le].",
    (
        "Wie die Verstärkung eingebaut ist: dicht an der Ecke und mindestens über 70 % der "
        "Trägerhöhe."):
        (
            "Comment le renforcement est posé : tout près du coin et sur au moins 70 % de la "
            "hauteur [Träger:du]."),
    "Zug hebt die Stütze ab: das braucht eine Verankerung, und die ist hier nicht geprüft.":
        "La traction soulève [Stütze:le] : il faut [Verankerung:un], qui n’est pas contrôlé ici.",
    (
        "an der Ecke zieht die Auflagerkraft das Holz quer zur Faser auf. Schon eine kleine "
        "Ausklinkung kostet darum viel"):
        (
            "au coin, [Auflagerkraft:le] ouvre [Holz:le] perpendiculairement au fil. Même un petit"
            " [Ausklinkung:sg] coûte donc beaucoup"),
    (
        "beide stehen in der Norm. Mit dem Anhang C zählt eine etwas längere Fläche mit einem "
        "kleineren Wert: das hilft bei kurzen Auflagern"):
        (
            "les deux figurent dans [Norm:le]. Avec l’annexe C, une surface un peu plus longue "
            "compte avec une valeur plus petite : cela aide pour les [Auflager:pl] courts"),
    "der Rest des Trägers": "le reste [Träger:du]",
    "der Träger": "[Träger:le]",
    (
        "der Träger, der hier endet oder durchläuft. Geprüft ist nur sein Auflager, nicht seine "
        "Biegung im Feld"):
        (
            "[Träger:le] qui s’arrête ici ou continue. Seul son [Auflager:sg] est contrôlé, pas sa"
            " [Biegung:sg] en [Feld:sg]"),
    "der Unterzug": "[Balken:le] en retombée",
    (
        "die Norm rechnet nur Ausklinkungen bis zur halben Höhe, mit der Auflagerkraft höchstens "
        "0.4 · h neben der Ecke"):
        (
            "[Norm:le] ne traite que les [Ausklinkung:pl] jusqu’à la moitié de la hauteur, avec "
            "[Auflagerkraft:le] à au plus 0.4 · h du coin"),
    (
        "die Normalkraft, Druck ist negativ. Zug hebt die Stütze ab: das prüft die App nicht und "
        "sagt es"):
        (
            "[Normalkraft:le], la compression est négative. La traction soulève [Stütze:le] : "
            "l’app ne le contrôle pas et le dit"),
    "die Schwelle": "[Schwelle:le]",
    "die Stirn der Stütze": "le bout [Stütze:du]",
    (
        "die Stütze drückt mit ihrer Stirn längs der Faser: dort trägt sie viel mehr als die "
        "Schwelle quer dazu"):
        (
            "[Stütze:le] appuie par son bout le long du fil : elle y porte bien plus que "
            "[Schwelle:le] en travers"),
    "die Verstärkung": "le renforcement",
    "einen Unterzug drückt der Träger quer zur Faser, eine Stütze an ihrer Stirn":
        (
            "[Träger:le] comprime [Balken:un] en retombée perpendiculairement au fil, [Stütze:un] "
            "sur son bout"),
    (
        "etwa Vollgewindeschrauben dicht an der Ecke, senkrecht zur Faser. Ihren Widerstand gibt "
        "der Hersteller an"):
        (
            "par exemple des [Vollgewindeschraube:pl] tout près du coin, perpendiculaires au fil. "
            "Le fabricant indique leur [Widerstand:sg]"),
    (
        "geht das Holz auf beiden Seiten mindestens 100 mm weiter, helfen die Fasern daneben mit, "
        "und es trägt mehr"):
        (
            "si [Holz:le] se prolonge d’au moins 100 mm des deux côtés, les fibres voisines "
            "participent, et il porte davantage"),
    "geht der Träger mindestens 100 mm über das Auflager hinaus, trägt Vollholz mehr":
        (
            "si [Träger:le] dépasse d’au moins 100 mm [Auflager:le], [Holz:le] massif porte "
            "davantage"),
    "hier drückt das Auflager die Ecke zusammen: es zählt nur, dass der Träger weniger hoch ist":
        (
            "ici, [Auflager:le] comprime le coin : seul compte le fait que [Träger:le] est moins "
            "haute"),
    "ist eines der Hölzer schmaler, drückt es nur dort, wo beide liegen":
        "si l’un des [Holz:pl] est plus étroit, il n’appuie que là où les deux se superposent",
    "je Kombination der Bemessungswert der ganzen Kraft, die der Träger hier abgibt":
        "par combinaison, [Bemessungswert:le] de toute la force que [Träger:le] transmet ici",
    "je Kombination der Bemessungswert in der Achse der Stütze":
        "par combinaison, [Bemessungswert:le] dans [Achse:le] [Stütze:du]",
    "nach unten positiv. Eine, die den Träger abhebt, prüft die App nicht und sagt es":
        "positive vers le bas. L’app ne contrôle pas celle qui soulève [Träger:le], et le dit",
    "Überstand": "Débord",
    "Überstand des Trägers über das Auflager hinaus": "Débord [Träger:du] au-delà [Auflager:du]",
    "Die Kontaktfläche mit einer Festigkeit, die vom Vorholz abhängt":
        "La surface de contact avec une [Druckfestigkeit:sg] qui dépend du débord",
    "Auf dieser Länge kann das Holz vor der Strebe abscheren":
        "Sur cette longueur, [Holz:le] devant la contrefiche peut céder par [Schub:sg]",
    "Beide Einschnitte zusammen": "Les deux entailles ensemble",
    "Breite der Strebe": "Largeur de la contrefiche",
    "Breite des Gurts": "Largeur de la membrure",
    "Das Vorholz ist zu kurz: mindestens {ab:.0f} mm ({stelle}).":
        "Le débord est trop court : au moins {ab:.0f} mm ({stelle}).",
    (
        "Der Einschnitt ist länger, als die Strebe breit auf dem Gurt steht: weniger tief "
        "schneiden oder eine höhere Strebe wählen."):
        (
            "L’entaille est plus longue que l’appui de la contrefiche sur la membrure : entailler "
            "moins profond ou choisir une contrefiche plus haute."),
    (
        "Der Gurt neben dem Einschnitt, und was die Kraft quer zu ihm hält: sein Auflager gehört "
        "unter den Schnittpunkt der Achsen."):
        (
            "La membrure à côté de l’entaille, et ce qui retient la force perpendiculaire à elle :"
            " son [Auflager:sg] doit se trouver sous le point où les [Achse:pl] se croisent."),
    "Der hintere Einschnitt muss mehr als {um:.0f} mm tiefer sein als der vordere ({stelle}).":
        (
            "L’entaille arrière doit être plus profonde que l’entaille avant de plus de {um:.0f} "
            "mm ({stelle})."),
    "Die Strebe selbst, auch ihr Knicken.": "La contrefiche elle-même, y compris son [Knicken:sg].",
    "Doppelt": "Double",
    "Druck am Versatz": "Compression à [Versatz:le]",
    (
        "Ein Einschnitt von {ist:.0f} mm ist zu tief: hier sind höchstens {bis:.0f} mm erlaubt "
        "({stelle})."):
        (
            "Une entaille de {ist:.0f} mm est trop profonde : au plus {bis:.0f} mm sont admis ici "
            "({stelle})."),
    "Ein Einschnitt vorn an der Strebe": "Une entaille à l’avant de la contrefiche",
    "Eine Strebe aus Holz drückt in einem Einschnitt auf einen Gurt, nur über Kontakt: für Druck":
        (
            "Une contrefiche en [Holz:sg] appuie dans une entaille d’une membrure, par contact "
            "seulement : pour la compression"),
    "Einfach": "Simple",
    "Einschnitt": "Entaille",
    "Gurt": "Membrure",
    "Gurt am Versatz": "Membrure à [Versatz:le]",
    "Höhe der Strebe, quer zu ihrer Achse":
        "Hauteur de la contrefiche, perpendiculairement à son [Achse:sg]",
    "Höhe des Gurts": "Hauteur de la membrure",
    "Höhe, die unter dem Einschnitt bleibt": "Hauteur qui reste sous l’entaille",
    "Kraft in der Strebe, bei der das Vorholz abschert":
        "Force dans la contrefiche à laquelle le débord cède par [Schub:sg]",
    "Länge, auf der das Vorholz abschert": "Longueur sur laquelle le débord cède par [Schub:sg]",
    "Moment, weil der Zug in der Achse des ganzen Gurts angreift":
        "[Moment:Sg], car la traction agit dans [Achse:le] de la membrure entière",
    "Restquerschnitt": "[Querschnitt:Sg] restante",
    "Schnitt quer zum Gurt": "[Schnitt:Sg] perpendiculaire à la membrure",
    "Strebe": "Contrefiche",
    (
        "Strebe {b:.0f} × {d:.0f} mm aus {holz}, unter {beta:.0f}° auf einem Gurt {b_2:.0f} × "
        "{h:.0f} mm aus {holz_2}. N ist die Kraft in der Strebe."):
        (
            "Contrefiche {b:.0f} × {d:.0f} mm en {holz}, à {beta:.0f}° sur une membrure {b_2:.0f} "
            "× {h:.0f} mm en {holz_2}. N est la force dans la contrefiche."),
    "Tiefe des Einschnitts": "Profondeur de l’entaille",
    "Tiefe des hinteren Einschnitts": "Profondeur de l’entaille arrière",
    "Tiefe des vorderen Einschnitts": "Profondeur de l’entaille avant",
    "Tiefe hinten": "Profondeur arrière",
    "Tiefe vorn": "Profondeur avant",
    "Vorholz des Gurts, von seinem Ende bis zum Einschnitt":
        "Débord de la membrure, de son extrémité à l’entaille",
    "Was der Gurt unter der ganzen Strebe trägt":
        "Ce que porte la membrure sous toute la contrefiche",
    "Was die Stirn des Einschnitts trägt": "Ce que porte le bout de l’entaille",
    "Was die Strebe seitlich hält und gegen Abheben sichert, etwa ein Bolzen.":
        (
            "Ce qui tient la contrefiche latéralement et l’empêche de se soulever, par exemple "
            "[Schraube:un]."),
    "Widerstandsmoment des Restquerschnitts": "[Widerstandsmoment:Sg] [Querschnitt:du] restante",
    "Winkel zum Gurt": "Inclinaison sur la membrure",
    "Winkel zwischen Strebe und Gurt": "Inclinaison entre contrefiche et membrure",
    "Winkel zwischen der Kraft und der Faser an der Stirn":
        "Inclinaison entre la force et le fil au bout",
    (
        "Zug zieht die Strebe aus dem Versatz: das braucht eine andere Verbindung, und die ist "
        "hier nicht geprüft."):
        (
            "La traction tire la contrefiche hors [Versatz:du] : il faut un autre assemblage, et "
            "il n’est pas vérifié ici."),
    "Zug, den die Strebe in den Gurt bringt":
        "Traction que la contrefiche introduit dans la membrure",
    "Zwei Einschnitte hintereinander, der hintere tiefer: für grössere Kräfte":
        (
            "Deux entailles l’une derrière l’autre, celle de derrière plus profonde : pour des "
            "forces plus grandes"),
    (
        "das Holz zwischen dem Einschnitt und dem Ende des Gurts. Ist es zu kurz, schert es ab; "
        "die Norm verlangt mindestens 150 mm"):
        (
            "[Holz:le] entre l’entaille et l’extrémité de la membrure. S’il est trop court, il "
            "cède par [Schub:sg] ; [Norm:le] exige au moins 150 mm"),
    "das Vorholz, auf Abscheren": "le débord, en [Schub:sg]",
    "der Gurt unter der Strebe": "la membrure sous la contrefiche",
    "der Rest des Gurts am Einschnitt": "le reste de la membrure à l’entaille",
    (
        "die Normalkraft, Druck ist negativ. Zug zieht die Strebe heraus: das prüft die App nicht "
        "und sagt es"):
        (
            "[Normalkraft:le], la compression est négative. La traction arrache la contrefiche : "
            "l’app ne le vérifie pas et le dit"),
    "die Stirn des Einschnitts, im Gurt": "le bout de l’entaille, dans la membrure",
    "die Stirn des Einschnitts, in der Strebe": "le bout de l’entaille, dans la contrefiche",
    (
        "die Stirn halbiert den stumpfen Winkel zwischen Strebe und Gurt: so drückt sie auf beide "
        "Hölzer gleich schräg"):
        (
            "le bout partage en deux l’ouverture obtuse entre contrefiche et membrure : ainsi il "
            "appuie sur les deux pièces avec la même inclinaison"),
    (
        "die hintere Stirn steht rechtwinklig zur Strebe. Beide drücken zusammen, dafür müssen sie"
        " genau passen"):
        (
            "le bout arrière est perpendiculaire à la contrefiche. Les deux appuient ensemble, ils"
            " doivent donc être bien ajustés"),
    (
        "ein einfacher Einschnitt geht höchstens auf ein Viertel der Höhe, bei steilen Streben auf"
        " ein Sechstel"):
        (
            "une entaille simple va au plus jusqu’au quart de la hauteur, jusqu’au sixième pour "
            "les contrefiches raides"),
    "unter dem Einschnitt bleibt weniger Holz für den Zug, den die Strebe in den Gurt bringt":
        (
            "sous l’entaille, il reste moins [Holz:de] pour la traction que la contrefiche "
            "introduit dans la membrure"),
    (
        "zwischen den Achsen der beiden Hölzer. Je flacher die Strebe, desto mehr schiebt sie das "
        "Holz davor weg"):
        (
            "entre les [Achse:pl] des deux pièces. Plus la contrefiche est plate, plus elle "
            "repousse [Holz:le] devant elle"),
    "Druckfestigkeit schräg zur Faser, Holz auf Holz":
        "[Druckfestigkeit:Sg] oblique au fil, [Holz:sg] sur [Holz:sg]",
    "je Kombination der Bemessungswert in der Achse der Strebe":
        "par combinaison, [Bemessungswert:le] dans [Achse:le] de la contrefiche",
    "Ab der Oberfläche, neben der Bewehrung des Fundaments; ein Haken zählt nicht":
        "Depuis la surface, à côté [Bewehrung:du] [Fundament:du] ; un crochet ne compte pas",
    "Abstand der Anker vom Rand der Platte, in der Richtung des Stegs":
        "Distance [Ankerschraube:des] [Rand:au] [Fussplatte:du], dans la direction [Steg:du]",
    "Abstand vom Rand": "Distance [Rand:au]",
    "Abstand zur Bewehrung": "Distance à [Bewehrung:le]",
    "Am Flansch, auf der Seite der Anker.": "À [Flansch:le], du côté [Ankerschraube:des].",
    "Am stärker belasteten Flansch zusammen": "Ensemble à [Flansch:le] la plus chargée",
    "Anker auf Zug": "[Ankerschraube:Pl] en traction",
    "Anker je Seite der Stütze": "[Ankerschraube:Pl] par côté [Stütze:du]",
    "Ankerschraube": "[Ankerschraube:Sg]",
    "Auf der anderen Seite stehen gleich viele": "Il y en a autant de l’autre côté",
    "Beide Flansche drücken, der eine mehr.": "Les deux [Flansch:pl] appuient, l’une davantage.",
    "Beide Flansche drücken: Die Anker bekommen keinen Zug.":
        "Les deux [Flansch:pl] appuient : [Ankerschraube:les] ne reçoivent pas de traction.",
    (
        "Biegesteif: eine Fussplatte auf Mörtel, mit Ankern auf beiden Seiten der Stütze, für "
        "Druck, Zug, Querkraft und Moment"):
        (
            "Rigide : [Fussplatte:un] sur [Mörtel:sg], avec [Ankerschraube:des] des deux côtés "
            "[Stütze:du], pour compression, traction, [Querkraft:sg] et [Moment:sg]"),
    "Biegung der Fussplatte": "[Biegung:Sg] [Fussplatte:du]",
    "Breite der Platte, die den Zug zum Flansch trägt: je Anker unter 45°":
        (
            "Largeur [Fussplatte:du] qui porte la traction jusqu’à [Flansch:le] : à 45° pour "
            "chaque [Ankerschraube:sg]"),
    (
        "Das Gewinde hält. Was eine Ankerschraube aus dem Beton reisst, sagen SIA 262 und SIA 263 "
        "nicht ({stelle}): das ist hier nicht geprüft."):
        (
            "Le filetage tient. Ce qui arrache [Ankerschraube:un] [Beton:du], SIA 262 et SIA 263 "
            "ne le disent pas ({stelle}) : ce n’est pas vérifié ici."),
    "Die Anker gehen durch den ganzen Beton: l_v muss weniger als {bis:.0f} mm sein.":
        (
            "[Ankerschraube:Les] traversent tout [Beton:le] : l_v doit être inférieur à {bis:.0f} "
            "mm."),
    (
        "Die Anker stehen breiter als der Flansch: bei {n} je Seite darf p_A höchstens {bis:.0f} "
        "mm sein."):
        (
            "[Ankerschraube:Les] dépassent la largeur [Flansch:du] : avec {n} par côté, p_A peut "
            "valoir au plus {bis:.0f} mm."),
    "Die Anker stehen zu nah am Rand der Platte: b_p muss mindestens {ab:.0f} mm sein.":
        (
            "[Ankerschraube:Les] sont trop près [Rand:du] [Fussplatte:du] : b_p doit être d’au "
            "moins {ab:.0f} mm."),
    (
        "Die Anker stehen zu nah: {zeichen} muss für {groesse} mindestens {ab:.0f} mm sein "
        "({stelle})."):
        (
            "[Ankerschraube:Les] sont trop près : {zeichen} doit être d’au moins {ab:.0f} mm pour "
            "{groesse} ({stelle})."),
    (
        "Die Knagge gibt V tiefer ab, als es ankommt. Das Moment daraus hält dieser Druck nicht im"
        " Gleichgewicht: es bräuchte Anker auf Zug, und die sind hier nicht geprüft. Dafür gibt es"
        " den eingespannten Stützenfuss."):
        (
            "[Knagge:Le] transmet V plus bas qu’il n’arrive. Cette compression n’équilibre pas "
            "[Moment:le] qui en résulte : il faudrait [Ankerschraube:des] en traction, et elles ne"
            " sont pas vérifiées ici. Pour cela, il y a [Stützenfuss:le] encastré."),
    "Die Knagge {profil} stösst an die Anker.": "[Knagge:Le] {profil} touche [Ankerschraube:les].",
    (
        "Die Platte hält die Anker allein, als Kragarm ab dem Flansch. Ihr Rand muss sich dafür "
        "nicht abstützen: darum keine Hebelkräfte in den Ankern."):
        (
            "[Fussplatte:Le] tient [Ankerschraube:les] à elle seule, en [Kragarm:sg] depuis "
            "[Flansch:le]. Son [Rand:sg] n’a pas besoin de s’appuyer pour cela : donc pas d’effet "
            "de levier dans [Ankerschraube:les]."),
    (
        "Die Querbewehrung am Stoss der Anker ({stelle}), und wie das Fundament ihren Zug "
        "weiterträgt."):
        (
            "[Bewehrung:Le] transversale au recouvrement [Ankerschraube:des] ({stelle}), et "
            "comment [Fundament:le] transmet leur traction."),
    "Die ganze Platte hebt ab: Unter ihr drückt nichts.":
        "Toute [Fussplatte:le] se soulève : rien n’appuie dessous.",
    "Druck unter dem Flansch": "Compression sous [Flansch:le]",
    "Druck unter dem Flansch, im Gleichgewicht mit den Ankern":
        "Compression sous [Flansch:le], en [Gleichgewicht:sg] avec [Ankerschraube:les]",
    "Druck unter dem stärker belasteten Flansch": "Compression sous [Flansch:le] la plus chargée",
    "C am Flansch [kN]": "C à [Flansch:le] [kN]",
    "Ein Flansch drückt, auf der anderen Seite ziehen die Anker.":
        "[Flansch:Un] appuie, de l’autre côté [Ankerschraube:les] tirent.",
    "Ein Moment um die schwache Achse und eine Querkraft längs der Flansche.":
        "[Moment:Un] autour de [Achse:le] faible et [Querkraft:un] le long [Flansch:des].",
    "Ein Produkt mit seinem Widerstand im Beton, als Bemessungswert vom Hersteller":
        (
            "Un produit avec sa [Widerstand:sg] dans [Beton:le], comme [Bemessungswert:sg] du "
            "fabricant"),
    "Gewinde des Ankers": "Filetage [Ankerschraube:du]",
    "Kraft je Länge an einem Flansch, aus dem Moment":
        "Force par longueur sur [Flansch:un], due [Moment:au]",
    "Länge der Anker im Beton": "Longueur [Ankerschraube:des] dans [Beton:le]",
    "Länge der Anker im Beton, gerade": "Longueur [Ankerschraube:des] dans [Beton:le], droite",
    "Länge im Beton": "Longueur dans [Beton:le]",
    "Längs des Flanschs": "Le long [Flansch:du]",
    "M unter der Platte [kNm]": "M sous [Fussplatte:le] [kNm]",
    "Mit Kopf oder Ankerplatte im Beton: was der Beton hält, bleibt offen":
        "Avec une tête ou une plaque dans [Beton:le] : ce que tient [Beton:le] reste ouvert",
    "Moment in der Platte am Flansch": "[Moment:Sg] dans [Fussplatte:le] à [Flansch:le]",
    "Moment unter der Platte, mit dem der Knagge":
        "[Moment:Sg] sous [Fussplatte:le], avec celui [Knagge:du]",
    "Moment, das die Platte plastisch trägt": "[Moment:Sg] que [Fussplatte:le] porte plastiquement",
    (
        "N und M gehen als Kräftepaar in den Beton: Druck unter einem Flansch, Zug in den Ankern "
        "der anderen Seite. Was unter dem Steg drückt, zählt nicht."):
        (
            "N et M passent dans [Beton:le] sous forme de couple : compression sous [Flansch:un], "
            "traction dans [Ankerschraube:les] de l’autre côté. Ce qui appuie sous [Steg:le] ne "
            "compte pas."),
    "Nach Datenblatt": "Selon fiche technique",
    "Nach dem Datenblatt des Ankers.": "Selon la fiche technique [Ankerschraube:du].",
    "Naht am Flansch der Stütze": "[Naht:Sg] à [Flansch:le] [Stütze:du]",
    "Naht am Steg der Stütze": "[Naht:Sg] à [Steg:le] [Stütze:du]",
    "Null, wo sie sich berühren; über 50 mm oder 4 · Ø wird der Stoss länger":
        "Zéro là où elles se touchent ; au-delà de 50 mm ou 4 · Ø, le recouvrement s’allonge",
    "Nötige gegen vorhandene Länge im Beton":
        "Longueur nécessaire et longueur disponible dans [Beton:le]",
    "Resultierende je Länge am Steg": "Résultante par longueur à [Steg:le]",
    "Stosslänge mit der Bewehrung des Fundaments":
        "Longueur de recouvrement avec [Bewehrung:le] [Fundament:du]",
    "Unter dem Gewinde, mindestens so dick wie dieses":
        "Sous le filetage, au moins aussi épaisse que lui",
    "Vom Flansch zu den Ankern: so weit kragt die Platte aus":
        "[Flansch:Du] [Ankerschraube:aux] : jusque-là [Fussplatte:le] est en saillie",
    "Von der Achse der Stütze zu den Ankern": "De [Achse:le] [Stütze:du] [Ankerschraube:aux]",
    "Von der Achse der Stütze zur Mitte des Drucks":
        "De [Achse:le] [Stütze:du] au centre de la compression",
    "Was das Gewinde eines Ankers trägt": "Ce que porte le filetage d’[Ankerschraube:un]",
    "Was der Streifen unter einem Flansch trägt": "Ce que porte la bande sous [Flansch:un]",
    "Widerstand der Anker nach: {quelle}.": "[Widerstand:Sg] [Ankerschraube:des] selon : {quelle}.",
    "Widerstand je Anker": "[Widerstand:Sg] par [Ankerschraube:sg]",
    "Wie weit sich der Fuss verdreht: ganz starr ist er nie.":
        "De combien le pied tourne : il n’est jamais tout à fait rigide.",
    (
        "Zug am Fuss braucht Anker, und die sind hier nicht geprüft: Dafür gibt es den "
        "eingespannten Stützenfuss."):
        (
            "Une traction au pied demande [Ankerschraube:des], et elles ne sont pas vérifiées "
            "ici : pour cela, il y a [Stützenfuss:le] encastré."),
    "Zug der Anker auf einer Seite, mit dem Zug der Stütze":
        "Traction [Ankerschraube:des] d’un côté, avec la traction [Stütze:du]",
    "Zug der Anker auf einer Seite: was der Druck der Stütze nicht hält":
        "Traction [Ankerschraube:des] d’un côté : ce que la compression [Stütze:du] ne tient pas",
    "T der Anker [kN]": "T [Ankerschraube:des] [kN]",
    "Zug einer Ankerreihe: die Stütze zieht, und unter ihr drückt nichts":
        "Traction d’une rangée [Ankerschraube:de] : [Stütze:le] tire, et rien n’appuie dessous",
    "Zug gegen Widerstand": "Traction et [Widerstand:sg]",
    "Zug je Anker": "Traction par [Ankerschraube:sg]",
    "Zugfestigkeit des Betonstahls, mindestens": "[Zugfestigkeit:Sg] [Betonstahl:du], au moins",
    "Zugwiderstand je Anker nach Datenblatt":
        "[Widerstand:Sg] en traction par [Ankerschraube:sg] selon la fiche technique",
    "Zum Widerstand der Anker fehlt noch, woher er kommt.":
        "Pour [Widerstand:le] [Ankerschraube:des], il manque encore sa provenance.",
    (
        "Zwischen Flansch und Ankern ist zu wenig Platz: e_A darf höchstens {bis:.0f} mm sein, "
        "oder die Platte wird länger."):
        (
            "Il y a trop peu de place entre [Flansch:le] et [Ankerschraube:les] : e_A peut valoir "
            "au plus {bis:.0f} mm, ou bien [Fussplatte:le] s’allonge."),
    (
        "ausserhalb des Flanschs und nicht breiter als er: nur so trägt die Platte ihren Zug zur "
        "Stütze"):
        (
            "à l’extérieur [Flansch:du] et pas plus large qu’elle : c’est ainsi seulement que "
            "[Fussplatte:le] porte leur traction jusqu’à [Stütze:le]"),
    (
        "das Moment um die starke Achse; sein Vorzeichen spielt keine Rolle, weil auf beiden "
        "Seiten gleich viele Anker stehen"):
        (
            "[Moment:le] autour de [Achse:le] fort ; son signe ne joue aucun rôle, car il y a "
            "autant [Ankerschraube:de] des deux côtés"),
    "die Knagge gibt V tiefer ab, als es ankommt: was daraus entsteht, kommt zu M dazu":
        "[Knagge:le] transmet V plus bas qu’il n’arrive : ce qui en résulte s’ajoute à M",
    (
        "die Normalkraft, Druck ist negativ. Der kleinste Druck gibt oft den grössten Zug in den "
        "Ankern: es braucht auch diese Kombination"):
        (
            "[Normalkraft:le], la compression est négative. La plus petite compression donne "
            "souvent la plus grande traction dans [Ankerschraube:les] : il faut aussi cette "
            "combinaison"),
    (
        "die Normalkraft, Druck ist negativ. Zug braucht Anker im Beton: dafür gibt es den "
        "eingespannten Stützenfuss"):
        (
            "[Normalkraft:le], la compression est négative. Une traction demande "
            "[Ankerschraube:des] dans [Beton:le] : pour cela, il y a [Stützenfuss:le] encastré"),
    "die Querkraft längs des Stegs; ihr Vorzeichen spielt keine Rolle":
        "[Querkraft:le] le long [Steg:du] ; son signe ne joue aucun rôle",
    (
        "geprüft ist nur ihr Gewinde. Was sie im Beton hält, bleibt offen: SIA 262 und SIA 263 "
        "sagen es nicht"):
        (
            "seul son filetage est vérifié. Ce qui la tient dans [Beton:le] reste ouvert : SIA 262"
            " et SIA 263 ne le disent pas"),
    (
        "in der Richtung des Stegs. Je länger, desto weiter aussen stehen die Anker und desto "
        "weniger ziehen sie – aber desto mehr biegt sich die Platte"):
        (
            "dans la direction [Steg:du]. Plus elle est longue, plus [Ankerschraube:les] sont à "
            "l’extérieur et moins elles tirent – mais plus [Fussplatte:le] fléchit"),
    "sie halten nur Zug, nie V": "elles ne tiennent que la traction, jamais V",
    (
        "sie muss zwei Dinge halten: den Druck neben dem einen Flansch und den Zug der Anker neben"
        " dem anderen"):
        (
            "elle doit tenir deux choses : la compression à côté d’[Flansch:un] et la traction "
            "[Ankerschraube:des] à côté de l’autre"),
    (
        "{stuetze} auf einer Fussplatte {h_p:.0f} × {b_p:.0f} × {t:.0f} mm, auf {t_m:.0f} mm "
        "Mörtel, mit {n} Ankern {groesse} auf jeder Seite. N, V und M gelten an der Unterkante der"
        " Platte, V längs des Stegs und M um die starke Achse."):
        (
            "{stuetze} sur [Fussplatte:un] de {h_p:.0f} × {b_p:.0f} × {t:.0f} mm, sur {t_m:.0f} mm"
            " de [Mörtel:sg], avec {n} [Ankerschraube:pl] {groesse} de chaque côté. N, V et M "
            "s’appliquent à la face inférieure [Fussplatte:du], V le long [Steg:du] et M autour de"
            " [Achse:le] fort."),
    "Abstand der Anker": "Écartement [Ankerschraube:des]",
    "Abstand der Anker untereinander, längs des Flanschs":
        "Écartement [Ankerschraube:des] entre elles, le long [Flansch:du]",
    "Als Bemessungswert, für Stahl und Beton, mit diesen Abständen und Rändern":
        (
            "Comme [Bemessungswert:sg], pour l’acier et [Beton:le], avec ces écartements et ces "
            "[Rand:pl]"),
    (
        "Die Anker sind gerippte Stäbe aus {stahl} mit geschnittenem Gewinde. Verankert wird ihre "
        "Fliessgrenze, nicht nur der Zug, der wirkt: der Stahl gibt so vor dem Beton nach "
        "({stelle})."):
        (
            "[Ankerschraube:Les] sont des [Stab:pl] nervurées en {stahl} à filetage taillé. On "
            "ancre leur [Fliessgrenze:sg], pas seulement la traction qui agit : l’acier cède ainsi"
            " avant [Beton:le] ({stelle})."),
    "Die Stäbe liegen auseinander: um ihren Achsabstand länger":
        "[Stab:Les] sont écartées : plus long de la distance entre leurs [Achse:pl]",
    "Durchmesser des gerippten Stabs": "Diamètre [Stab:du] nervurée",
    "Ein Betonstahl mit Gewinde, der mit der Bewehrung des Fundaments übergreift":
        (
            "[Stab:Un] en [Betonstahl:sg] filetée, en recouvrement avec [Bewehrung:le] "
            "[Fundament:du]"),
    "Ein Gewinde {groesse} passt nicht auf einen Stab ⌀{D:.0f}: er muss mindestens so dick sein.":
        (
            "Un filetage {groesse} ne va pas sur [Stab:un] ⌀{D:.0f} : elle doit être au moins "
            "aussi épaisse."),
    "Gerippter Stab": "[Stab:Sg] nervurée",
    "Lichter Abstand der Anker zu den Stäben im Fundament":
        "Distance libre [Ankerschraube:des] [Stab:aux] dans [Fundament:le]",
    (
        "Neben den Ankern bleibt kein Platz für die Stäbe des Fundaments: p_A muss mehr als "
        "{ab:.0f} mm sein."):
        (
            "À côté [Ankerschraube:des], il ne reste pas de place pour [Stab:les] [Fundament:du] :"
            " p_A doit dépasser {ab:.0f} mm."),
    "Ob der Widerstand aus dem Datenblatt für diese Abstände, Ränder und diesen Beton gilt.":
        (
            "Si [Widerstand:le] de la fiche technique vaut pour ces écartements, ces [Rand:pl] et "
            "ce [Beton:sg]."),
    (
        "ein Betonstahl mit Gewinde, der gerade im Fundament steckt und neben einem Stab der "
        "Bewehrung liegt. Er braucht viel Tiefe: der Stahl muss fliessen, bevor er aus dem Beton "
        "reisst"):
        (
            "[Stab:un] en [Betonstahl:sg] filetée, placée droite dans [Fundament:le] à côté "
            "d’[Stab:un] [Bewehrung:du]. Il lui faut beaucoup de profondeur : l’acier doit "
            "s’écouler avant de s’arracher [Beton:du]"),
    (
        "für ein Produkt. Sein Widerstand gilt für Stahl und Beton zusammen und hängt an Abständen"
        " und Rändern"):
        (
            "pour un produit. Sa [Widerstand:sg] vaut pour l’acier et [Beton:le] ensemble et "
            "dépend des écartements et [Rand:des]"),
    "Anker|fuss": "[Ankerschraube:Pl]",
    "1000 mm: dann sind N, V und M Werte je Meter":
        "1000 mm : N, V et M sont alors des valeurs par mètre",
    "Am Ende abgebogen: das spart 15 Durchmesser Länge":
        "Pliées au bout : cela économise une longueur de 15 diamètres",
    "An beiden Seiten": "Des deux côtés",
    (
        "Beton {oben} auf {unten}, die Fuge {d:.0f} mm dick. N, V und M gelten für einen Streifen "
        "von {b:.0f} mm, N in der Mitte der Dicke."):
        (
            "[Beton:Sg] {oben} sur {unten}, joint épais de {d:.0f} mm. N, V et M valent pour une "
            "bande de {b:.0f} mm, N au milieu de l’épaisseur."),
    "Beton–Beton": "[Beton:Sg]–[Beton:sg]",
    "Breite des Streifens, für den die Kräfte gelten":
        "Largeur de la bande pour laquelle valent les forces",
    "Der Stahl könnte hier fliessen: der Stoss hält mehr als seine Fliessgrenze":
        "L’acier pourrait plastifier ici : le recouvrement tient plus que sa [Fliessgrenze:sg]",
    "Der Zug ist grösser, als die Stäbe tragen.": "La traction dépasse ce que portent [Stab:les].",
    "Der Zug öffnet die Fuge: keine Haftung": "La traction ouvre le joint : pas d’adhésion",
    "Dicke der Fuge, in der Richtung von V": "Épaisseur du joint, dans la direction de V",
    "Die Bauteile neben der Fuge, auch ihre Querkraft.":
        "Les éléments à côté du joint, y compris leur [Querkraft:sg].",
    "Die Bewehrung über der Fuge ist gleich dick, gleich verteilt und liegt an den Stäben an.":
        (
            "[Bewehrung:Le] au-dessus du joint a le même diamètre, la même répartition et touche "
            "[Stab:les]."),
    "Die Fuge haftet auf der ganzen Dicke": "Le joint adhère sur toute l’épaisseur",
    "Die Fuge ist offen: Nur die Stäbe halten.":
        "Le joint est ouvert : seules [Stab:les] tiennent.",
    "Die Fuge trägt schon Normalkraft und Moment nicht: für V bleibt nichts.":
        "Le joint ne porte déjà pas [Normalkraft:le] et [Moment:le] : il ne reste rien pour V.",
    "Die Fuge von oben, ein Streifen b": "Le joint vu d’en haut, une bande b",
    "Die Oberfläche des älteren Betons ist {flaeche}, dazu sauber und feucht ({stelle}).":
        (
            "La surface du [Beton:sg] plus ancien est {flaeche}, de plus propre et humide "
            "({stelle})."),
    (
        "Die Querbewehrung am Stoss ({stelle}), und wie der untere Beton den Zug der Stäbe "
        "weiterträgt."):
        (
            "[Bewehrung:Le] transversale au recouvrement ({stelle}), et comment le [Beton:sg] du "
            "bas transmet la traction [Stab:des]."),
    "Die Stäbe gehen durch den ganzen unteren Beton: l_u muss weniger als {bis:.0f} mm sein.":
        (
            "[Stab:Les] traversent tout le [Beton:sg] du bas : l_u doit être inférieur à {bis:.0f}"
            " mm."),
    "Die Stäbe haben in der Dicke keinen Platz: d muss mehr als {ab:.0f} mm sein.":
        "[Stab:Les] n’ont pas de place dans l’épaisseur : d doit dépasser {ab:.0f} mm.",
    (
        "Die Stäbe stehen quer zur Fuge und haben guten Verbund. Verankert wird ihre Fliessgrenze,"
        " nicht nur die Kraft, die wirkt."):
        (
            "[Stab:Les] sont perpendiculaires au joint et ont une bonne [Verbund:sg]. On ancre "
            "leur [Fliessgrenze:sg], pas seulement la force qui agit."),
    "Die Stäbe stehen zu dicht: s muss mehr als {ab:.0f} mm sein.":
        "[Stab:Les] sont trop serrées : s doit dépasser {ab:.0f} mm.",
    "Die ganze Fuge drückt.": "Tout le joint est comprimé.",
    "Druck gegen Widerstand der Fuge": "Compression contre [Widerstand:sg] du joint",
    "Druckfestigkeit in der Fuge, mit dem schwächeren Beton":
        "[Druckfestigkeit:Sg] dans le joint, avec le [Beton:sg] le plus faible",
    "Durchmesser der Stäbe durch die Fuge": "Diamètre [Stab:des] à travers le joint",
    "Ein Moment in der Fuge: dafür gibt es den Bewehrungsanschluss.":
        "Un [Moment:sg] dans le joint : pour cela il y a la liaison par [Anschlussbewehrung:sg].",
    (
        "Eine Fuge unter Schub, durch Haftung und Reibung, mit Stäben quer durch sie oder ohne: "
        "für Querkraft, Druck und Zug"):
        (
            "Un joint soumis au [Schub:sg], par adhésion et frottement, avec ou sans [Stab:pl] en "
            "travers : pour [Querkraft:sg], compression et traction"),
    "Eine Lage in der Mitte der Dicke": "Une nappe au milieu de l’épaisseur",
    (
        "Eine Wand auf ihrem Fundament: Stäbe, die unten verankert sind und oben mit der Bewehrung"
        " übergreifen, für Druck, Zug, Querkraft und Moment"):
        (
            "Une [Wand:sg] sur sa [Fundament:sg] : des [Stab:pl] ancrées en bas et en recouvrement"
            " avec [Bewehrung:le] en haut, pour compression, traction, [Querkraft:sg] et "
            "[Moment:sg]"),
    "Ende unten": "Bout inférieur",
    "Etwa die Dicke des Fundaments": "Par exemple l’épaisseur [Fundament:du]",
    "Fuge": "Joint",
    "Gedrückte Breite: nur dort haftet die Fuge": "Largeur comprimée : le joint n’adhère que là",
    "Gerade": "Droit",
    "Haftung und Reibung zusammen, höchstens was der Beton neben der Fuge trägt":
        "Adhésion et frottement ensemble, au plus ce que porte [Beton:le] à côté du joint",
    "Höhe des Betons unter der Fuge": "Hauteur [Beton:du] sous le joint",
    "Höhe des unteren Betons": "Hauteur du [Beton:sg] du bas",
    "Lichter Abstand der Stösse, beide Stäbe gleich dick":
        "Distance libre entre les recouvrements, les deux [Stab:pl] de même diamètre",
    "Länge der Stäbe": "Longueur [Stab:des]",
    "Länge der Stäbe unter der Fuge": "Longueur [Stab:des] sous le joint",
    "Länge der Stäbe über der Fuge": "Longueur [Stab:des] au-dessus du joint",
    "Länge oben": "Longueur en haut",
    "Länge unten": "Longueur en bas",
    "Mit Haken": "Avec crochet",
    "Mit Haken am Ende: 15 Durchmesser kürzer": "Avec un crochet au bout : 15 diamètres de moins",
    "Moment gegen Widerstand der Fuge": "[Moment:Sg] contre [Widerstand:sg] du joint",
    "Moment, das die Fuge mit dieser Normalkraft trägt, um ihre Mitte":
        "[Moment:Sg] que porte le joint avec cet [Normalkraft:sg], autour de son milieu",
    "Nichts drückt die Fuge zusammen: weder Haftung noch Reibung.":
        "Rien ne serre le joint : ni adhésion ni frottement.",
    "Normalkraft und Moment in der Fuge": "[Normalkraft:Sg] et [Moment:sg] dans le joint",
    "Nötige Länge gegen Länge der Stäbe": "Longueur nécessaire contre longueur [Stab:des]",
    "Oberfläche": "Surface",
    "Ohne": "Sans",
    "Ohne Haken: die ganze Länge muss gerade Platz haben":
        "Sans crochet : toute la longueur doit tenir en ligne droite",
    "Sauber und feucht": "Propre et humide",
    "Schnitt durch die Fuge": "[Schnitt:Sg] à travers le joint",
    "Schon der Druck allein ist zu gross für die Fuge.":
        "La compression à elle seule est déjà trop grande pour le joint.",
    "Schwinden und Temperatur, die Rissbreite und ob die Fuge dicht ist.":
        "[Schwinden:Sg] et température, [Rissbreite:le] et l’étanchéité du joint.",
    "Senkrecht ab der Fuge, ohne das abgebogene Stück":
        "Perpendiculairement à partir du joint, sans la partie pliée",
    "Stahl könnte fliessen": "L’acier pourrait plastifier",
    "Stosslänge mit der Bewehrung über der Fuge":
        "Longueur de recouvrement avec [Bewehrung:le] au-dessus du joint",
    "Stäbe beider Lagen": "[Stab:Pl] des deux nappes",
    "Stäbe durch die Fuge": "[Stab:Pl] à travers le joint",
    "Stäbe einer Lage im Streifen": "[Stab:Pl] d’une nappe dans la bande",
    "Unfallgefahr": "Risque d’accident",
    "Was die Fuge auf Druck trägt": "Ce que le joint porte en compression",
    "Was die Fuge zusammendrückt: der Druck, und was die Stäbe noch übrig haben":
        "Ce qui serre le joint : la compression, et ce qu’il reste [Stab:aux]",
    "Was die Stäbe für Moment und Normalkraft schon brauchen":
        "Ce que [Stab:les] doivent déjà à [Moment:sg] et [Normalkraft:sg]",
    "Was die Stäbe für den Zug schon brauchen": "Ce que [Stab:les] doivent déjà à la traction",
    "Was eine Lage zieht": "Ce qu’une nappe peut tirer",
    "Zug der stärker belasteten Lage: in der Fuge drückt nichts mehr":
        "Traction de la nappe la plus sollicitée : plus rien n’est comprimé dans le joint",
    "Zug gegen Widerstand der Stäbe": "Traction contre [Widerstand:sg] [Stab:des]",
    "Zug öffnet die Fuge: ohne Stäbe hält ihn nichts.":
        "La traction ouvre le joint : sans [Stab:pl], rien ne la reprend.",
    "Zugfestigkeit der Stäbe in der Fuge": "[Zugfestigkeit:Sg] [Stab:des] dans le joint",
    "Zwei Lagen, je eine an jeder Seite, beide gleich":
        "Deux nappes, une de chaque côté, identiques",
    (
        "aus dem Fundament ragende Stäbe brauchen auf der Baustelle einen Schutz, etwa Haken oder "
        "Kappen"):
        (
            "des [Stab:pl] qui dépassent [Fundament:du] doivent être protégées sur le chantier, "
            "par exemple par des crochets ou des capuchons"),
    "dann halten nur Haftung und Druck. Das bricht ohne Vorwarnung: nur für kleine Kräfte":
        (
            "alors seules l’adhésion et la compression tiennent. Cela cède sans prévenir : "
            "seulement pour de petites forces"),
    (
        "das Moment um die Mitte der Dicke; sein Vorzeichen spielt keine Rolle, weil beide Lagen "
        "gleich sind"):
        (
            "[Moment:le] autour du milieu de l’épaisseur ; son signe est sans importance, car les "
            "deux nappes sont identiques"),
    "davon geht jede Stufe aus. Schlämme oder Staub in der Fuge, und sie hält weniger":
        (
            "chaque niveau le suppose. Avec de la laitance ou de la poussière dans le joint, il "
            "tient moins"),
    "die Kraft in der Fuge; ihr Vorzeichen spielt keine Rolle":
        "la force dans le plan du joint ; son signe est sans importance",
    (
        "die Kraft quer zur Fuge, Druck ist negativ. Druck hilft der Reibung: es braucht auch die "
        "Kombination mit dem kleinsten"):
        (
            "la force perpendiculaire au joint, la compression est négative. La compression aide "
            "le frottement : il faut aussi la combinaison avec la plus petite"),
    "die Kräfte gelten für diese Breite. Mit 1000 mm sind es Kräfte je Meter":
        "les forces valent pour cette largeur. Avec 1000 mm, ce sont des forces par mètre",
    "dort übergreifen sie mit der Bewehrung der Wand: gerade, gleich dick und gleich verteilt":
        (
            "elles y sont en recouvrement avec [Bewehrung:le] [Wand:du] : droites, de même "
            "diamètre et de même répartition"),
    "ein Haken spart 15 Durchmesser Länge, kürzer als 10 wird es nie":
        "un crochet économise une longueur de 15 diamètres, mais jamais moins de 10 ne suffit",
    (
        "glatt heisst: abgezogen und nicht weiter behandelt. Als rau zählt sie erst mit Erhebungen"
        " von mindestens 6 mm auf höchstens 40 mm Länge"):
        (
            "lisse signifie : tirée à la règle et non traitée. Elle ne compte comme rugueuse "
            "qu’avec des aspérités d’au moins 6 mm sur une longueur d’au plus 40 mm"),
    "in der Fuge zählt der schwächere, und nur mit der Hälfte seiner Druckfestigkeit":
        (
            "dans le joint compte le plus faible, et seulement avec la moitié de sa "
            "[Druckfestigkeit:sg]"),
    (
        "ja, wo sich im Tragwerk ein Fliessgelenk bilden darf oder man es nicht ausschliessen "
        "kann: der Stoss muss dann das 1.2-Fache halten"):
        (
            "oui, là où une rotule plastique peut se former dans [Tragwerk:le] ou ne peut être "
            "exclue : le recouvrement doit alors tenir 1.2 fois plus"),
    "je Kombination die Bemessungswerte für einen Streifen":
        "par combinaison, [Bemessungswert:les] pour une bande",
    (
        "sie halten die Fuge zusammen: je mehr sie drücken, desto mehr Reibung. Sie zählen mit dem"
        " 0.8-Fachen ihrer Fliessgrenze"):
        (
            "elles serrent le joint : plus elles pressent, plus il y a de frottement. Elles "
            "comptent avec 0.8 fois leur [Fliessgrenze:sg]"),
    "unter der Fuge": "sous le joint",
    "über der Fuge": "au-dessus du joint",
    "Abstand der Stäbe von Achse zu Achse": "Distance entre [Stab:les], de centre à centre",
    "Durch die Fuge gehen keine Stäbe.": "Le joint n’est traversé par [Stab:aucun].",
    "Tiefe der gedrückten Zone, wenn alles ausgenützt ist":
        "[Druckzonenhöhe:Sg] quand tout est pleinement utilisé",
    "Zug einer Lage: die gedrückte Zone reicht höchstens bis d_s/2":
        "Traction d’une nappe : la compression va au plus jusqu’à d_s/2",
    "Überdeckung der Stäbe zur Seite": "[Betonüberdeckung:Sg] latéral [Stab:des]",
    "Ansicht, ein Streifen l": "Élévation, une bande l",
    "Bemessungswert aus dem Datenblatt, für Holz und Beton":
        "[Bemessungswert:Sg] de la fiche technique, pour [Holz:sg] et [Beton:sg]",
    "Bemessungswert aus dem Datenblatt; 0, wenn es keinen nennt":
        "[Bemessungswert:Sg] de la fiche technique ; 0 si elle n’en donne pas",
    "Breite der Fussplatte, längs b": "Largeur [Fussplatte:du], le long de b",
    "Breite der Stütze": "Largeur [Stütze:du]",
    "Breite des Betons unter der Stütze, längs b":
        "Largeur [Beton:du] sous [Stütze:le], le long de b",
    "Das Kippen der Schwelle, wenn V quer zu ihr wirkt.":
        "Le renversement [Schwelle:du] lorsque V agit en travers.",
    "Der Rand des Betons neben der Schwelle, und das Fundament selbst.":
        "[Beton:Le] à côté [Schwelle:du], près de son parement, et [Fundament:le] elle-même.",
    "Die Stütze steht über die Fussplatte vor: {zeichen} muss mindestens {ab:.0f} mm sein.":
        "[Stütze:Le] dépasse [Fussplatte:le] : {zeichen} doit être d’au moins {ab:.0f} mm.",
    "Druck auf Mörtel und Beton": "Compression sur [Mörtel:sg] et [Beton:sg]",
    "Druck im Holz": "Compression dans [Holz:le]",
    "Ein Holz, das auf Beton steht oder liegt":
        "Une pièce de [Holz:sg] debout ou couchée sur [Beton:sg]",
    "Fläche, die unter der Platte drückt": "Surface qui appuie sous [Fussplatte:le]",
    "Fläche, die unter der Schwelle drückt": "Surface qui appuie sous [Schwelle:le]",
    (
        "Gelenkig: eine Fussplatte auf Mörtel, gegen Querkraft und Abheben Reibung oder ein "
        "Stützenschuh nach Datenblatt"):
        (
            "Articulé : [Fussplatte:un] sur [Mörtel:sg], tenue contre [Querkraft:le] et le "
            "soulèvement par frottement ou par un pied de poteau selon fiche technique"),
    "Holz–Beton": "[Holz:Sg]–[Beton:sg]",
    "Höchstens 15 % der Breite der Schwelle": "Au plus 15 % de la largeur [Schwelle:du]",
    "In der Richtung von b": "Dans la direction de b",
    "In der Richtung von b, die Stütze in der Mitte":
        "Dans la direction de b, [Stütze:le] au milieu",
    "In der Richtung von h": "Dans la direction de h",
    "In der Richtung von h, die Stütze in der Mitte":
        "Dans la direction de h, [Stütze:le] au milieu",
    "Je dicker, desto weiter drückt sie neben der Stütze":
        "Plus elle est épaisse, plus elle appuie loin à côté [Stütze:du]",
    "Länge der Fussplatte, längs h": "Longueur [Fussplatte:du], le long de h",
    "Länge des Betons unter der Stütze, längs h":
        "Longueur [Beton:du] sous [Stütze:le], le long de h",
    "Länge des Streifens, für den die Kräfte gelten":
        "Longueur de la bande pour laquelle les forces sont valables",
    "Mit 1000 mm sind es Kräfte je Meter": "Avec 1000 mm, ce sont des forces par mètre",
    "Nach dem Datenblatt des Produkts.": "Selon la fiche technique du produit.",
    "Nur der Druck, der gleichzeitig wirkt: für kleine Querkräfte, und nie gegen Abheben":
        (
            "Seulement la compression qui agit en même temps : pour de petits [Querkraft:pl], et "
            "jamais contre le soulèvement"),
    "Ohne Druck gibt es keine Reibung: V braucht ein Produkt.":
        "Sans compression, il n’y a pas de frottement : V nécessite un produit.",
    "Querkraft und Abheben": "[Querkraft:Sg] et soulèvement",
    "Querkraft und Abheben am Holz": "[Querkraft:Sg] et soulèvement au [Holz:sg]",
    "Querkraft und Zug zusammen": "[Querkraft:Sg] et traction ensemble",
    "Querkraft und Zug zählen am selben Produkt zusammen. Manches Datenblatt lässt mehr zu":
        (
            "[Querkraft:Sg] et traction s’additionnent sur le même produit. Certaines fiches "
            "techniques permettent plus"),
    "Reibbeiwert zwischen Holz oder Stahl und Mörtel":
        "Coefficient de frottement entre [Holz:sg] ou acier et [Mörtel:sg]",
    "Reibung mit dem Druck dieser Kombination":
        "Frottement avec la compression de cette combinaison",
    "einen Wert dafür nennen weder SIA 262 noch SIA 265":
        "SIA 262 et SIA 265 ne donnent pas de valeur pour cela",
    (
        "Schwelle {b:.0f} × {h:.0f} mm aus {holz} auf {t_m:.0f} mm Mörtel. N und V gelten für "
        "einen Streifen von {l:.0f} mm, an der Unterkante der Schwelle, N in ihrer Mitte."):
        (
            "[Schwelle:Sg] {b:.0f} × {h:.0f} mm en {holz} sur {t_m:.0f} mm de [Mörtel:sg]. N et V "
            "sont valables pour une bande de {l:.0f} mm, à la face inférieure [Schwelle:du], N en "
            "son milieu."),
    "So weit neben der Stütze drückt die Platte, elastisch":
        "Distance sur laquelle [Fussplatte:le] appuie à côté [Stütze:du], élastiquement",
    (
        "Stütze {b:.0f} × {h:.0f} mm aus {holz} auf einer Fussplatte {b_p:.0f} × {h_p:.0f} × "
        "{t:.0f} mm, auf {t_m:.0f} mm Mörtel. N und V gelten an der Unterkante der Platte, N in "
        "der Achse der Stütze."):
        (
            "[Stütze:Sg] {b:.0f} × {h:.0f} mm en {holz} sur [Fussplatte:un] {b_p:.0f} × {h_p:.0f} "
            "× {t:.0f} mm, sur {t_m:.0f} mm de [Mörtel:sg]. N et V sont valables à la face "
            "inférieure [Fussplatte:du], N dans [Achse:le] [Stütze:du]."),
    "Tiefe der Stütze": "Profondeur [Stütze:du]",
    "Was Mörtel und Beton unter dieser Fläche tragen":
        "Ce que [Mörtel:sg] et [Beton:sg] portent sous cette surface",
    "Was die Schwelle trägt, auf ganzer Länge quer zur Faser gedrückt":
        "Ce que [Schwelle:le] porte, comprimée perpendiculairement au fil sur toute sa longueur",
    "Was unter dem Holz drücken darf: Beton oder Mörtel":
        "Pression admise sous [Holz:le] : [Beton:sg] ou [Mörtel:sg]",
    (
        "Was von oben auf die Schwelle drückt: eine einzelne Stütze braucht dort weniger Fläche. "
        "Das rechnet die Art «Stütze auf Schwelle»."):
        (
            "Ce qui appuie d’en haut sur [Schwelle:le] : [Stütze:un] isolée y occupe moins de "
            "surface. Le type «  [Stütze:Sg] sur [Schwelle:sg]  » le calcule."),
    "Widerstand des Stützenschuhs gegen Zug": "[Widerstand:Sg] du pied de poteau à la traction",
    "Widerstand des Stützenschuhs gegen die Querkraft":
        "[Widerstand:Sg] du pied de poteau contre [Querkraft:le]",
    "Widerstand gegen V": "[Widerstand:Sg] contre V",
    "Widerstand gegen Zug": "[Widerstand:Sg] contre la traction",
    (
        "Wie die Stütze am Stützenschuh hängt: das steckt im Widerstand aus dem Datenblatt. Ein "
        "Blech im Holz mit Stabdübeln rechnet die Art «Schlitzblech»."):
        (
            "Comment [Stütze:le] est fixée au pied de poteau : cela est compris dans "
            "[Widerstand:le] de la fiche technique. Le type «  [Schlitzblech:Sg]  » calcule "
            "[Blech:un] dans [Holz:le] avec [Stabdübel:pl]."),
    "Wie viel vom Widerstand des Produkts Querkraft und Zug zusammen brauchen":
        "Part de [Widerstand:le] du produit que demandent ensemble [Querkraft:le] et la traction",
    (
        "Zug hebt das Holz ab, und Reibung hält ihn nicht: es braucht ein Produkt mit einem "
        "Widerstand aus dem Datenblatt."):
        (
            "La traction soulève [Holz:le], et le frottement ne la retient pas : il faut un "
            "produit avec [Widerstand:un] selon la fiche technique."),
    "Zug hebt das Holz ab, und das Produkt hat keinen Widerstand dagegen.":
        "La traction soulève [Holz:le], et le produit n’a [Widerstand:aucun] contre elle.",
    "Zum Widerstand des Produkts fehlt noch, woher er kommt.":
        "Il manque encore la source de [Widerstand:le] du produit.",
    "die Kräfte gelten für diese Länge. Mit 1000 mm sind es Kräfte je Meter":
        (
            "les forces sont valables pour cette longueur. Avec 1000 mm, ce sont des forces par "
            "mètre"),
    "die Normalkraft, Druck ist negativ. Zug hebt das Holz ab und braucht ein Produkt":
        (
            "[Normalkraft:le], la compression est négative. La traction soulève [Holz:le] et "
            "nécessite un produit"),
    "im Streifen zählen so viele Anker, wie ihr Abstand hineinpasst, auch Bruchteile":
        (
            "dans la bande comptent autant d’ancrages que leur distance y entre de fois, fractions"
            " comprises"),
    "je Kombination die Bemessungswerte in der Fuge über dem Mörtel":
        "par combinaison, [Bemessungswert:les] dans le joint au-dessus [Mörtel:du]",
    (
        "je dicker, desto weiter drückt sie neben der Stütze. Eine dünne biegt sich, und nur die "
        "Mitte trägt"):
        (
            "plus elle est épaisse, plus elle appuie loin à côté [Stütze:du]. Mince, elle fléchit,"
            " et seul le milieu porte"),
    "Abstand der Anker längs der Schwelle":
        "Distance entre [Verankerung:les] le long [Schwelle:du]",
    "Die Schwelle zwischen den Ankern und unter ihren Unterlagsscheiben, wenn sie abhebt.":
        "[Schwelle:Le] entre [Verankerung:les] et sous leurs rondelles lorsqu’elle se soulève.",
    "Die Stirn der Stütze ist eben gesägt und liegt ganz auf.":
        "[Hirnholz:Le] [Stütze:du] est scié plan et repose entièrement.",
    "Ein Stützenschuh, der die Platte vom Beton abhebt: sein Rohr oder Stab unter Druck.":
        (
            "Un pied de poteau qui surélève [Fussplatte:le] au-dessus [Beton:du] : sa tige en "
            "compression."),
    "Ein Stützenschuh, ein Winkel oder ein Anker, mit seinem Widerstand vom Hersteller":
        (
            "Un pied de poteau, [Winkelverbinder:un] ou [Verankerung:un], avec sa [Widerstand:sg] donnée "
            "par le fabricant"),
    (
        "Ein liegendes Holz auf Mörtel, etwa unter einer Holzwand, gehalten durch Reibung oder "
        "durch Anker nach Datenblatt"):
        (
            "Une pièce de [Holz:sg] couchée sur [Mörtel:sg], par exemple sous [Wand:un] en "
            "[Holz:sg], tenue par frottement ou par des [Verankerung:pl] selon fiche technique"),
    "Stirn der Stütze": "[Hirnholz:Sg] [Stütze:du]",
    "Von Anker zu Anker": "De [Verankerung:un] à l’autre",
    "Was die Stirn auf Stahl trägt, längs der Faser gedrückt":
        "Ce que [Hirnholz:le] porte sur acier, comprimé le long du fil",
    "Widerstand der Anker im Streifen gegen Zug":
        "[Widerstand:Sg] [Verankerung:des] de la bande à la traction",
    "Widerstand der Anker im Streifen gegen die Querkraft":
        "[Widerstand:Sg] [Verankerung:des] de la bande contre [Querkraft:le]",
    "Widerstand eines Ankers der Schwelle gegen Zug":
        "[Widerstand:Sg] de [Verankerung:un] [Schwelle:du] à la traction",
    "Widerstand eines Ankers der Schwelle gegen die Querkraft":
        "[Widerstand:Sg] de [Verankerung:un] [Schwelle:du] contre [Querkraft:le]",
    "die Stirn des Holzes trägt mehr als der Mörtel: die Platte verteilt den Druck":
        "[Hirnholz:le] porte plus que [Mörtel:le] : [Fussplatte:le] répartit la compression",
    (
        "er zählt mit 60 % seiner Festigkeit. Meist ist trotzdem das Holz schwächer: quer zur "
        "Faser trägt es wenig"):
        (
            "il compte avec 60 % de ce qu’il porterait. [Holz:Le] reste pourtant souvent plus "
            "faible : perpendiculairement au fil, il porte peu"),
    (
        "für ein Produkt. Sein Widerstand muss das Holz, den Stahl und den Beton umfassen: was "
        "einen Anker aus dem Beton reisst, rechnet die App nicht"):
        (
            "pour un produit. Sa [Widerstand:sg] doit couvrir [Holz:le], l’acier et [Beton:le] : "
            "l’app ne calcule pas ce qui arrache [Verankerung:un] [Beton:du]"),
    (
        "am Boden wird Holz leicht nass: feucht trägt es weniger. Eine Lage, die das Wasser vom "
        "Beton abhält, gehört immer dazu"):
        (
            "tout en bas, [Holz:le] se mouille facilement : humide, il porte moins. Une couche qui"
            " arrête l’eau venant [Beton:du] en fait toujours partie"),
    "Bewehrungs­anschluss": "Liaison par [Anschlussbewehrung:sg]",
    "Abminderung nach der Knickspannungskurve c": "Réduction selon la courbe de [Knicken:sg] c",
    "Am Flansch": "À [Flansch:le]",
    "Am Flansch der Stütze, je Länge in vier Nähten":
        "Sur [Flansch:le] [Stütze:du], par longueur dans quatre [Naht:pl]",
    "Am Steg": "À [Steg:le]",
    "Am Steg der Stütze, je Länge in vier Nähten":
        "Sur [Steg:le] [Stütze:du], par longueur dans quatre [Naht:pl]",
    "Am oberen Flansch des Trägers": "À [Flansch:le] supérieure [Träger:du]",
    "Am unteren Flansch des Trägers": "À [Flansch:le] inférieure [Träger:du]",
    "An jedem Flansch des Trägers": "À chaque [Flansch:sg] [Träger:du]",
    "Auf Druck überträgt der Flansch": "En compression, [Flansch:le] transmet",
    "Auf Zug überträgt der Flansch": "En traction, [Flansch:le] transmet",
    "Auf beiden Seiten des Stegs": "Des deux côtés [Steg:du]",
    "Auf beiden Seiten jeder Rippe, an den Flanschen und am Steg":
        "Des deux côtés de chaque [Steife:sg], sur [Flansch:les] et sur [Steg:le]",
    "Aussen und innen am Flansch, je eine Kehlnaht":
        "[Kehlnaht:Un] à l’extérieur et une à l’intérieur [Flansch:du]",
    "Aussen und innen an jedem Flansch": "À l’extérieur et à l’intérieur de chaque [Flansch:sg]",
    "Beide Flansche tragen gleich viel.": "Les deux [Flansch:pl] portent autant l’une que l’autre.",
    "Beidseits des Stegs, auf der Höhe beider Flansche des Trägers":
        "Des deux côtés [Steg:du], à la hauteur des deux [Flansch:pl] [Träger:du]",
    "Beiwert für die Druckspannung in der Stütze":
        "Coefficient pour [Spannung:le] de compression dans [Stütze:le]",
    "Beiwert für die Länge, auf der die Kraft angreift":
        "Coefficient pour la longueur sur laquelle la force agit",
    "Beiwert für die Schlankheit des Flanschs": "Coefficient pour [Schlankheit:le] [Flansch:du]",
    "Beiwert für die Schlankheit des Stegs": "Coefficient pour [Schlankheit:le] [Steg:du]",
    "Biegewiderstand des Knotens": "[Biegewiderstand:Sg] [Knoten:du]",
    "Breite einer Rippe, ab dem Steg der Stütze":
        "Largeur d’[Steife:un], à partir [Steg:du] [Stütze:du]",
    "Breite eines Stegblechs, quer zur Stütze": "Largeur d’[Stegblech:un], en travers [Stütze:du]",
    "Breite, auf der der Flansch des Trägers mitträgt":
        "Largeur sur laquelle [Flansch:le] [Träger:du] participe",
    "Breite, auf der der Flansch des Trägers mitträgt, von den Rippen gehalten":
        "Largeur sur laquelle [Flansch:le] [Träger:du] participe, tenue par [Steife:les]",
    "Breite, auf der der Steg der Stütze mitträgt":
        "Largeur sur laquelle [Steg:le] [Stütze:du] participe",
    "Breite, auf der der Steg der Stütze mitträgt, bis zu ihrem Ende":
        "Largeur sur laquelle [Steg:le] [Stütze:du] participe, jusqu’à son extrémité",
    (
        "Das Moment geht als Kräftepaar durch die Flansche, dazu trägt der Steg elastisch mit. "
        "Eine Normalkraft geht je zur Hälfte durch die Flansche, die Querkraft durch den Steg."):
        (
            "[Moment:Le] passe par [Flansch:les] sous forme de couple, et [Steg:le] y contribue "
            "élastiquement. La moitié d’[Normalkraft:un] passe par chaque [Flansch:sg], "
            "[Querkraft:le] par [Steg:le]."),
    "Der Flansch des Trägers, bis er fliesst":
        "[Flansch:Le] [Träger:du], jusqu’à ce qu’elle plastifie",
    "Der Steg der Stütze nimmt die Kräfte der Flansche allein":
        "[Steg:Le] [Stütze:du] reprend seule les forces [Flansch:des]",
    "Der Steg der Stütze trägt den Schub allein": "[Steg:Le] [Stütze:du] porte seule [Schub:le]",
    "Der Steg der Stütze und die beiden Rippen, bis sie fliessen":
        "[Steg:Le] [Stütze:du] et les deux [Steife:pl], jusqu’à ce qu’ils plastifient",
    "Der Steg der Stütze, bis er ausweicht": "[Steg:Le] [Stütze:du], jusqu’à ce qu’elle se dérobe",
    "Der Steg der Stütze, bis er fliesst": "[Steg:Le] [Stütze:du], jusqu’à ce qu’elle plastifie",
    "Der schwächere der beiden Flansche": "La plus faible des deux [Flansch:pl]",
    "Dicke der Kehlnaht um ein Stegblech": "Épaisseur [Kehlnaht:du] autour d’[Stegblech:un]",
    "Dicke der Kehlnähte am Steg des Trägers": "Épaisseur [Kehlnaht:des] sur [Steg:le] [Träger:du]",
    "Dicke der Kehlnähte an den Flanschen des Trägers":
        "Épaisseur [Kehlnaht:des] sur [Flansch:les] [Träger:du]",
    "Dicke der Kehlnähte an den Rippen": "Épaisseur [Kehlnaht:des] sur [Steife:les]",
    "Dicke der Rippen": "Épaisseur [Steife:des]",
    "Dicke eines Stegblechs": "Épaisseur d’[Stegblech:un]",
    "Die Hälfte der Normalkraft in jedem Flansch":
        "La moitié [Normalkraft:du] dans chaque [Flansch:sg]",
    (
        "Die Querkraft der Stütze entlastet das Schubfeld in der Regel. Sie ist hier nicht "
        "abgezogen."):
        "[Querkraft:Le] [Stütze:du] soulage en général [Schubfeld:le]. Il n’est pas déduit ici.",
    (
        "Die Rippen gehen von Flansch zu Flansch, und ihre Ecken sind bei der Ausrundung der "
        "Stütze ausgespart."):
        (
            "[Steife:Les] vont d’une [Flansch:sg] à l’autre, et leurs coins sont grugés au congé "
            "[Stütze:du]."),
    "Die Rippen mit dem Streifen, bis sie knicken":
        "[Steife:Les] avec la bande, jusqu’à ce qu’ils flambent",
    "Die Stütze geht über und unter dem Träger weiter":
        "[Stütze:Le] continue au-dessus et au-dessous [Träger:du]",
    "Druckspannung in der Stütze": "[Spannung:Sg] de compression dans [Stütze:le]",
    "Durchgeschweisst": "Pleine pénétration",
    "Ein Blech auf einer Seite des Stegs": "Une [Blech:sg] d’un côté [Steg:du]",
    "Ein Stegblech": "Une [Stegblech:sg]",
    "Fläche der Rippen mit diesem Streifen": "Aire [Steife:des] avec cette bande",
    "Je ein Blech auf beiden Seiten des Stegs": "Une [Blech:sg] de chaque côté [Steg:du]",
    "Kehlnaht am Flansch": "[Kehlnaht:Sg] sur [Flansch:le]",
    "Kehlnaht am Steg": "[Kehlnaht:Sg] sur [Steg:le]",
    "Kehlnähte": "[Kehlnaht:Pl]",
    "Knicklänge der Rippen": "[Knicklänge:Sg] [Steife:des]",
    "Kraft im Flansch [kN]": "Force dans [Flansch:le] [kN]",
    "Kraft im Flansch gegen Widerstand": "Force dans [Flansch:le] contre [Widerstand:sg]",
    "Kraft im stärker belasteten Flansch": "Force dans [Flansch:le] la plus sollicitée",
    "Kraft je Länge in den Nähten": "Force par longueur dans [Naht:les]",
    "Länge der beiden Nähte, aussen und innen am Flansch":
        "Longueur des deux [Naht:pl], à l’extérieur et à l’intérieur [Flansch:du]",
    "Längsdruckspannung in der Stütze am Knoten, bezogen auf f_y/γ_M1":
        (
            "[Spannung:Sg] longitudinale de compression dans [Stütze:le] [Knoten:au], rapportée à "
            "f_y/γ_M1"),
    "Massgebend ist der gedrückte Flansch.": "[Flansch:Le] comprimée est déterminante.",
    "Massgebend ist der gezogene Flansch.": "[Flansch:Le] tendue est déterminante.",
    "Mit Rippen": "Avec [Steife:pl]",
    "Naht der Stegbleche": "[Naht:Sg] [Stegblech:des]",
    "Nähte am Träger": "[Naht:Pl] sur [Träger:le]",
    "Nähte der Rippen": "[Naht:Pl] [Steife:des]",
    "Ob die Flansche von Träger und Stütze seitlich gehalten sind.":
        "Si [Flansch:les] [Träger:du] et [Stütze:du] sont tenues latéralement.",
    "Ohne Rippen": "Sans [Steife:pl]",
    "Ohne Stegblech": "Sans [Stegblech:sg]",
    "Rings um das Blech": "Tout autour [Blech:du]",
    "Rippen|knoten": "[Steife:Pl]",
    "Schon die Normalkraft allein ist zu viel.": "[Normalkraft:Le] seul est déjà trop grand.",
    "Schub gegen Schubwiderstand": "[Schub:Sg] contre [Widerstand:sg]",
    "Schub im Schubfeld [kN]": "[Schub:Sg] dans [Schubfeld:le] [kN]",
    "Schub im Schubfeld, ohne die Querkraft der Stütze":
        "[Schub:Sg] dans [Schubfeld:le], sans [Querkraft:le] [Stütze:du]",
    "Schub in einem Stegblech": "[Schub:Sg] dans [Stegblech:un]",
    "Schubfeld in der Stütze": "[Schubfeld:Sg] [Stütze:du]",
    "Schubfeld mit Verstärkung": "[Schubfeld:Sg] avec renfort",
    "Schubfläche der Stütze": "Aire de [Schub:sg] [Stütze:du]",
    "Stegblech": "[Stegblech:Sg]",
    "Stegbleche": "[Stegblech:Pl]",
    "Streifen des Stegs, der mit den Rippen knickt": "Bande [Steg:du] qui flambe avec [Steife:les]",
    "Stütze am Knoten": "[Stütze:Sg] [Knoten:au]",
    "Stütze endet": "[Stütze:Sg] arrêtée",
    "Stütze läuft durch": "[Stütze:Sg] continue",
    "Träger und Stütze selbst, auch das Moment, das die Stütze aus dem Träger bekommt.":
        (
            "[Träger:Le] et [Stütze:le] elles-mêmes, y compris [Moment:le] que [Stütze:le] reçoit "
            "[Träger:du]."),
    "Trägheitsradius quer zum Steg": "Rayon de giration perpendiculairement à [Steg:le]",
    "Unter der Normalkraft allein.": "Sous [Normalkraft:le] seul.",
    "Was der Steg der Stütze im Schubfeld trägt":
        "Ce que [Steg:le] [Stütze:du] porte dans [Schubfeld:le]",
    "Was der Steg des Trägers vom Moment trägt": "Ce que [Steg:le] [Träger:du] porte [Moment:du]",
    "Was der gedrückte Flansch für das Moment behält":
        "Ce qui reste à [Flansch:le] comprimée pour [Moment:le]",
    "Was der gezogene Flansch für das Moment behält":
        "Ce qui reste à [Flansch:le] tendue pour [Moment:le]",
    "Was die Stegbleche dazu tragen": "Ce que [Stegblech:les] ajoutent",
    "Was die beiden Rippen davon nehmen": "Ce que les deux [Steife:pl] en reprennent",
    "Was sie nicht tun": "Ce qu’ils ne font pas",
    "Zwischen den Achsen der Flansche des Trägers": "Entre [Achse:les] [Flansch:des] [Träger:du]",
    "am Flansch der Stütze": "sur [Flansch:le] [Stütze:du]",
    "am Steg der Stütze": "sur [Steg:le] [Stütze:du]",
    "das Moment, positiv mit Zug unten. In einem Rahmen ist es unter Eigengewicht meist negativ":
        (
            "[Moment:le], positif avec traction en bas. Dans [Rahmen:un], il est le plus souvent "
            "négatif sous [Eigengewicht:sg]"),
    "das Schubfeld verstärken sie nicht": "ils ne renforcent pas [Schubfeld:le]",
    (
        "der Steg der Stütze zwischen den Flanschen des Trägers. Das ganze Moment geht dort als "
        "Schub durch, auf nur einer Trägerhöhe"):
        (
            "[Steg:le] [Stütze:du] entre [Flansch:les] [Träger:du]. [Moment:Le] entier y passe "
            "sous forme de [Schub:sg], sur la seule hauteur [Träger:du]"),
    "die Normalkraft im Träger, Zug ist positiv":
        "[Normalkraft:le] dans [Träger:le], la traction est positive",
    "diese Naht trägt die Querkraft und den Teil des Moments, der durch den Steg geht":
        "cette [Naht:sg] porte [Querkraft:le] et la part [Moment:du] qui passe par [Steg:le]",
    (
        "ein I-Profil mit eigenem Stahl. Der Träger ist an ihren Flansch geschweisst, nicht an "
        "ihren Steg"):
        (
            "un [Profil:sg] en I avec son propre acier. [Träger:Le] est soudée à son [Flansch:sg],"
            " non à son [Steg:sg]"),
    "je Kombination die Bemessungswerte an der Fläche der Stütze, nicht in ihrer Achse":
        "par combinaison, [Bemessungswert:les] à la face [Stütze:du], non dans son [Achse:sg]",
    (
        "sie bringen die Kraft der Flansche in den Steg der Stütze. Ohne sie ist oft er die "
        "Schwachstelle, vor allem bei einer HEA"):
        (
            "ils conduisent la force [Flansch:des] dans [Steg:le] [Stütze:du]. Sans eux, c’est "
            "souvent elle le point faible, surtout pour un HEA"),
    (
        "wie stark der Flansch der Stütze am Knoten gedrückt ist, von 0 bis 1. Viel Druck lässt "
        "ihren Steg früher ausweichen. Mit Rippen spielt die Zahl keine Rolle"):
        (
            "à quel point [Flansch:le] [Stütze:du] est comprimée [Knoten:au], de 0 à 1. Une forte "
            "compression fait céder son [Steg:sg] plus tôt. Avec des [Steife:pl], ce nombre ne "
            "joue aucun rôle"),
    (
        "{traeger}, biegesteif an den Flansch einer Stütze {stuetze} geschweisst. N, V und M "
        "gelten an der Fläche der Stütze."):
        (
            "{traeger}, soudée rigidement à [Flansch:le] d’[Stütze:un] {stuetze}. N, V et M valent"
            " à la face [Stütze:du]."),
    "Überstand oben": "Dépassement en haut",
    "Üblich etwa so dick wie der Flansch des Trägers":
        "D’usage environ aussi épais que [Flansch:le] [Träger:du]",
    "üblich etwa so breit wie der Träger und so dick wie sein Flansch":
        "d’usage environ aussi larges que [Träger:le] et aussi épais que son [Flansch:sg]",
    "Am Ende der Stütze gilt ein Teil: halb am Rand, ganz ab ihrer halben Höhe":
        (
            "À l’extrémité [Stütze:du], seule une partie compte : la moitié tout au bout, le tout "
            "à partir de la moitié de sa hauteur"),
    (
        "Am Flansch zum Träger hin, aus N und M der Stütze; 1 liegt immer auf der sicheren Seite, "
        "unter 0.5 ändert sich nichts mehr"):
        (
            "Dans [Flansch:le] du côté [Träger:du], due à N et M [Stütze:du] ; 1 est toujours du "
            "côté de la sécurité, au-dessous de 0.5 rien ne change plus"),
    (
        "Biegesteif: Flansche und Steg des Trägers an den Flansch einer Stütze geschweisst, mit "
        "oder ohne Rippen, für Moment, Querkraft und Normalkraft"):
        (
            "Rigide : [Flansch:pl] et [Steg:sg] [Träger:du] soudées à [Flansch:le] d’[Stütze:un], "
            "avec ou sans [Steife:pl], pour [Moment:sg], [Querkraft:sg] et [Normalkraft:sg]"),
    "Biegung im Knoten": "[Biegung:Sg] dans [Knoten:le]",
    (
        "Das Stegblech ist so dünn, dass es unter Schub beulen kann: t_S muss mindestens {ab:.1f} "
        "mm sein."):
        (
            "[Stegblech:Le] est si mince qu’elle peut voiler sous [Schub:sg] : t_S doit être d’au "
            "moins {ab:.1f} mm."),
    (
        "Das Stegblech passt nicht zwischen die Ausrundungen der {profil}: b_S darf höchstens "
        "{bis:.0f} mm sein."):
        (
            "[Stegblech:Le] ne tient pas entre les congés du {profil} : b_S peut être d’au plus "
            "{bis:.0f} mm."),
    (
        "Die Flansche sind durchgeschweisst: die Naht trägt so viel wie der schwächere Teil und "
        "braucht keinen eigenen Nachweis."):
        (
            "[Flansch:Les] sont soudées à pleine pénétration : [Naht:le] porte autant que la "
            "partie la plus faible et ne demande [Nachweis:aucun] propre."),
    (
        "Die Naht trägt V und den Teil des Moments, der durch den Steg geht: {M_w:.1f} kNm von "
        "{M:.1f} kNm."):
        (
            "[Naht:Le] porte V et la part [Moment:du] qui passe par [Steg:le] : {M_w:.1f} kNm sur "
            "{M:.1f} kNm."),
    (
        "Die Rippen sind schmaler als die Ausrundung der {profil}: b_R muss mehr als {ab:.0f} mm "
        "sein."):
        (
            "[Steife:Les] sont plus étroits que le congé du {profil} : b_R doit être supérieur à "
            "{ab:.0f} mm."),
    "Die Rippen sind so schlank, dass sie örtlich beulen: t_R muss mindestens {ab:.1f} mm sein.":
        (
            "[Steife:Les] sont si élancés qu’ils voilent localement : t_R doit être d’au moins "
            "{ab:.1f} mm."),
    (
        "Die Rippen stehen über den Flansch der {profil} hinaus: b_R darf höchstens {bis:.0f} mm "
        "sein."):
        "[Steife:Les] dépassent [Flansch:le] du {profil} : b_R peut être d’au plus {bis:.0f} mm.",
    (
        "Ein zweiter Träger auf der anderen Seite der Stütze: das Schubfeld bekommt dann beide "
        "Momente, je nach ihrer Richtung zusammen oder gegeneinander."):
        (
            "Une seconde [Träger:sg] de l’autre côté [Stütze:du] : [Schubfeld:le] reçoit alors les"
            " deux [Moment:pl], qui s’ajoutent ou se compensent selon leur sens."),
    "Eine Rahmenecke: die Stütze hört über dem Träger auf":
        "[Ecke:Un] [Rahmen:de] : [Stütze:le] s’arrête au-dessus [Träger:du]",
    "Eine auf jeder Seite des Stegs; ihre Ecken sind bei der Ausrundung ausgespart":
        "Un de chaque côté [Steg:du] ; leurs coins sont grugés au congé",
    "Kraft je Länge auf jedem Rand des Blechs": "Force par longueur sur chaque côté [Blech:du]",
    "Schnitt über dem Träger": "[Schnitt:Sg] au-dessus [Träger:du]",
    (
        "Schubfeld und Steg der Stütze sind zugleich über die Hälfte ausgenützt. Wie sich beides "
        "am selben Ort beeinflusst, ist nicht gerechnet: Rippen oder ein Stegblech schaffen "
        "Abstand."):
        (
            "[Schubfeld:Le] et [Steg:le] [Stütze:du] sont tous deux sollicités à plus de la "
            "moitié. Leur influence mutuelle au même endroit n’est pas calculée : des [Steife:pl] "
            "ou [Stegblech:un] donnent de la marge."),
    "So stark wie der Flansch selbst: die Naht braucht keinen eigenen Nachweis":
        "Aussi forte que [Flansch:le] elle-même : [Naht:le] ne demande [Nachweis:aucun] propre",
    "Von der Oberkante des Trägers zum Ende der Stütze":
        "Du dessus [Träger:du] à l’extrémité [Stütze:du]",
    "Wie weit sich der Knoten verdreht: ganz starr ist er nur mit Rippen und starkem Schubfeld.":
        (
            "De combien [Knoten:le] tourne : il n’est tout à fait rigide qu’avec des [Steife:pl] "
            "et un [Schubfeld:sg] fort."),
    "Zwischen den Ausrundungen der Stütze; hoch geht es bis über beide Flansche des Trägers":
        (
            "Entre les congés [Stütze:du] ; en hauteur, elle dépasse les deux [Flansch:pl] "
            "[Träger:du]"),
    (
        "auf den Steg geschweisst, etwas höher als der Träger. Es macht das Schubfeld stärker; "
        "gegen das Ausweichen des Stegs zählt es hier nicht"):
        (
            "soudée sur [Steg:le], un peu plus haute que [Träger:le]. Elle renforce "
            "[Schubfeld:le] ; contre l’instabilité [Steg:du], elle ne compte pas ici"),
    (
        "die Kraft geht nur auf der Breite durch, auf der die Stütze gegenhält: vor ihrem Steg und"
        " vor den Rippen"):
        (
            "la force ne passe que sur la largeur où [Stütze:le] retient : devant son [Steg:sg] et"
            " devant [Steife:les]"),
    "dort trägt ihr Steg am oberen Flansch weniger: ein Überstand hilft":
        "là, son [Steg:sg] porte moins à [Flansch:le] supérieure : un dépassement aide",
    (
        "so stark wie der Flansch selbst, aber teurer. In S235 sind es auch zwei Kehlnähte ab etwa"
        " der halben Dicke des Flanschs, in festerem Stahl müssen sie dicker sein"):
        (
            "aussi forte que [Flansch:le] elle-même, mais plus chère. En S235, deux [Kehlnaht:pl] "
            "d’environ la moitié de l’épaisseur [Flansch:du] suffisent aussi ; dans un acier plus "
            "résistant, elles doivent être plus épaisses"),
    (
        "Über dem Träger hat die äussere Naht keinen Platz: c_o muss mindestens {ab:.0f} mm sein, "
        "oder die Flansche sind durchgeschweisst."):
        (
            "Au-dessus [Träger:du], il n’y a pas de place pour [Naht:le] extérieure : c_o doit "
            "être d’au moins {ab:.0f} mm, ou [Flansch:les] doivent être soudées à pleine "
            "pénétration."),
    "5 bis 10 mm sind üblich, damit sich die Stücke einpassen lassen":
        "5 à 10 mm sont usuels, pour pouvoir ajuster les pièces",
    "Abstand der Schrauben am Steg übereinander": "Entraxe vertical [Schraube:des] sur [Steg:le]",
    "Abstand der beiden Reihen am Flansch, quer zum Steg":
        "Distance entre les deux files sur [Flansch:le], perpendiculairement à [Steg:le]",
    "Am Flansch hintereinander": "Sur [Flansch:le], en file",
    "Am Steg hintereinander": "Sur [Steg:le], en file",
    "Am Steg übereinander": "Sur [Steg:le], superposés",
    "Auch Druck geht ganz durch die Laschen: in der Fuge berühren sich die Stücke nicht.":
        (
            "La compression passe elle aussi entièrement par [Lasche:les] : dans l’intervalle, les"
            " pièces ne se touchent pas."),
    "Auf jeder Seite des Stosses zwei Reihen, eine auf jeder Seite des Stegs":
        "De chaque côté du joint deux files, une de chaque côté [Steg:du]",
    (
        "Aussen liegen {aussen:.0f} mm² Blech, innen {innen:.0f} mm²: bei so verschiedenen Flächen"
        " teilt sich die Kraft nicht mehr hälftig, wie hier gerechnet."):
        (
            "Il y a {aussen:.0f} mm² de [Blech:sg] à l’extérieur et {innen:.0f} mm² à "
            "l’intérieur : avec des aires si différentes, la force ne se partage plus par moitié, "
            "comme calculé ici."),
    "Aussen und innen": "Extérieur et intérieur",
    "Beide Flansche sind gedrückt.": "Les deux [Flansch:pl] sont comprimées.",
    (
        "Biegesteif: zwei Stücke desselben Trägers, mit Laschen an Flanschen und Steg "
        "zusammengeschraubt, für Moment, Querkraft und Normalkraft"):
        (
            "Rigide : deux tronçons de la même [Träger:sg], boulonnés avec des [Lasche:pl] sur "
            "[Flansch:les] et [Steg:le], pour [Moment:sg], [Querkraft:sg] et [Normalkraft:sg]"),
    "Biegung quer zum Steg und Torsion.":
        "La [Biegung:sg] perpendiculaire à [Steg:le] et la [Torsion:sg].",
    "Breite aussen": "Largeur extérieure",
    "Breite der Laschen aussen am Flansch": "Largeur [Lasche:des] extérieurs sur [Flansch:le]",
    "Breite einer Lasche innen am Flansch, ab seinem Rand":
        "Largeur d’un [Lasche:sg] intérieur sur [Flansch:le], à partir de son [Rand:sg]",
    "Breite innen": "Largeur intérieure",
    (
        "Das Rutschen im Spiel der Löcher: der Träger knickt am Stoss etwas ab. Wo das stört, "
        "braucht es vorgespannte Schrauben, die nicht gleiten."):
        (
            "Le jeu des trous : [Träger:le] fait un léger pli au joint. Là où cela gêne, il faut "
            "des [Schraube:pl] précontraints, qui ne glissent pas."),
    "Dazu innen zwei schmale, beidseits des Stegs: die Schrauben scheren in zwei Fugen ab":
        (
            "En plus deux étroits à l’intérieur, de part et d’autre [Steg:du] : [Schraube:les] "
            "travaillent sur deux plans de [Schub:sg]"),
    "Der Flansch reisst durch die Löcher": "[Flansch:Le] se déchire à travers les trous",
    "der Flansch reisst durch die Löcher": "[Flansch:le] se déchire à travers les trous",
    (
        "Der Träger selbst, auch sein Kippen: der Stoss gehört dorthin, wo er seitlich gehalten "
        "oder wenig beansprucht ist."):
        (
            "[Träger:Le] elle-même, y compris son [Kippen:sg] : le joint se place là où elle est "
            "tenue latéralement ou peu sollicitée."),
    "Der volle Flansch fliesst": "[Flansch:Le] entière plastifie",
    "der volle Flansch fliesst": "[Flansch:le] entière plastifie",
    "Dicke aussen": "Épaisseur extérieure",
    "Dicke der Laschen aussen am Flansch": "Épaisseur [Lasche:des] extérieurs sur [Flansch:le]",
    "Dicke der Laschen innen am Flansch": "Épaisseur [Lasche:des] intérieurs sur [Flansch:le]",
    "Dicke einer Lasche am Steg": "Épaisseur d’un [Lasche:sg] sur [Steg:le]",
    "Dicke innen": "Épaisseur intérieure",
    "Die Flansche tragen das ganze Moment als Kräftepaar, der Steg die Querkraft.":
        "[Flansch:Les] portent tout [Moment:le] sous forme de couple, [Steg:le] [Querkraft:le].",
    "Die Lasche ist breiter als der Flansch: b_L darf höchstens {bis:.0f} mm sein.":
        "[Lasche:Le] est plus large que [Flansch:le] : b_L doit valoir au plus {bis:.0f} mm.",
    (
        "Die Laschen am Steg passen nicht zwischen die Ausrundungen: sie sind {h:.0f} mm hoch, "
        "Platz ist für {platz:.0f} mm."):
        (
            "[Lasche:Les] sur [Steg:le] ne tiennent pas entre les congés : ils ont {h:.0f} mm de "
            "hauteur, il y a de la place pour {platz:.0f} mm."),
    "Die Laschen an den Flanschen tragen das ganze Moment, die am Steg nur die Querkraft":
        (
            "[Lasche:Les] sur [Flansch:les] portent tout [Moment:le], ceux sur [Steg:le] seulement"
            " [Querkraft:le]"),
    (
        "Die Laschen an einem Flansch sind schwächer als er selbst: sie fliessen bei {laschen:.0f}"
        " kN, er bei {flansch:.0f} kN."):
        (
            "[Lasche:Les] sur une [Flansch:sg] sont plus faibles qu’elle : ils plastifient à "
            "{laschen:.0f} kN, elle à {flansch:.0f} kN."),
    "Die Laschen aussen und die beiden innen bekommen je die halbe Kraft eines Flanschs.":
        (
            "[Lasche:Les] extérieurs et les deux intérieurs reçoivent chacun la moitié de la force"
            " d’une [Flansch:sg]."),
    "Die Laschen innen stossen an die Ausrundung: b_I darf höchstens {bis:.0f} mm sein.":
        "[Lasche:Les] intérieurs butent contre le congé : b_I doit valoir au plus {bis:.0f} mm.",
    (
        "Die Schrauben am Steg sitzen neben der Mitte des Stosses: die Querkraft bringt ihnen dazu"
        " das Moment V · e_S."):
        (
            "[Schraube:Les] sur [Steg:le] se trouvent à côté du milieu du joint : [Querkraft:le] "
            "leur ajoute [Moment:le] V · e_S."),
    (
        "Die obersten und untersten Schrauben am Steg sind den Schrauben am Flansch im Weg: es "
        "braucht am Steg weniger übereinander oder ein grösseres w."):
        (
            "[Schraube:Les] supérieurs et inférieurs sur [Steg:le] gênent [Schraube:les] sur "
            "[Flansch:le] : il en faut moins superposés sur [Steg:le], ou un w plus grand."),
    "Druck im Flansch [kN]": "Compression dans [Flansch:le] [kN]",
    "Druck in den Laschen": "Compression dans [Lasche:les]",
    "Druckspannung gegen Knickspannung":
        "[Spannung:Sg] de compression contre [Spannung:sg] de [Knicken:sg]",
    "Druckspannung in der Lasche": "[Spannung:Sg] de compression dans [Lasche:le]",
    "Druckspannung: aussen und innen je die halbe Kraft":
        (
            "[Spannung:Sg] de compression : la moitié de la force à l’extérieur, l’autre à "
            "l’intérieur"),
    "Eine auf jeder Seite des Stegs, bis vor die Ausrundung":
        "Un de chaque côté [Steg:du], jusqu’au congé",
    "Eine auf jeder Seite des Stegs; ihre Höhe folgt aus den Schrauben":
        "Un de chaque côté [Steg:du] ; leur hauteur découle [Schraube:des]",
    "Flansch des Trägers": "[Flansch:Sg] [Träger:du]",
    "Flansch ohne die Löcher": "[Flansch:Sg] sans les trous",
    "Flansche und Steg": "[Flansch:Pl] et [Steg:sg]",
    "Fuge zwischen den beiden Trägern": "Intervalle entre les deux [Träger:pl]",
    "Grösste Druckspannung in den beiden Laschen":
        "Plus grande [Spannung:sg] de compression dans les deux [Lasche:pl]",
    "Höchstens so breit wie der Flansch": "Au plus aussi large que [Flansch:le]",
    "Höhe der Laschen am Steg": "Hauteur [Lasche:des] sur [Steg:le]",
    "Je Flansch eine Lasche auf seiner Aussenseite: die Schrauben scheren in einer Fuge ab":
        (
            "Un [Lasche:sg] par [Flansch:sg], sur sa face extérieure : [Schraube:les] travaillent "
            "sur un plan de [Schub:sg]"),
    "Jeder Teil nimmt so viel vom Moment, wie seiner Steifigkeit entspricht":
        "Chaque partie prend la part [Moment:du] qui correspond à sa [Steifigkeit:sg]",
    "Keine Lasche ist gedrückt.": "[Lasche:Aucun] n’est comprimé.",
    "Kraft im gedrückten Flansch": "Force dans [Flansch:le] comprimée",
    "Kraft im gezogenen Flansch": "Force dans [Flansch:le] tendue",
    "Lasche am Steg": "[Lasche:Sg] sur [Steg:le]",
    "Lasche aussen": "[Lasche:Sg] extérieur",
    "Lasche aussen: die halbe Kraft": "[Lasche:Sg] extérieur : la moitié de la force",
    "Laschen am Flansch": "[Lasche:Pl] sur [Flansch:le]",
    "Laschen am Steg": "[Lasche:Pl] sur [Steg:le]",
    "Laschen innen": "[Lasche:Pl] intérieurs",
    "Laschen innen: zusammen die halbe Kraft":
        "[Lasche:Pl] intérieurs : ensemble la moitié de la force",
    "Länge der Laschen am Flansch": "Longueur [Lasche:des] sur [Flansch:le]",
    "Länge der Laschen am Steg": "Longueur [Lasche:des] sur [Steg:le]",
    "M in den Schrauben am Steg [kNm]": "M dans [Schraube:les] sur [Steg:le] [kNm]",
    "Moment am äussersten Loch, höchstens": "[Moment:Sg] au trou le plus éloigné, au plus",
    (
        "Moment und Normalkraft verteilen sich nach der Steifigkeit auf Flansche und Steg, die "
        "Querkraft geht durch den Steg."):
        (
            "[Moment:Le] et [Normalkraft:le] se répartissent entre [Flansch:les] et [Steg:le] "
            "selon la [Steifigkeit:sg], [Querkraft:le] passe par [Steg:le]."),
    (
        "Neben den Schrauben ist die Lasche am Flansch zu schmal: b_L muss mindestens {ab:.0f} mm "
        "sein ({stelle})."):
        (
            "À côté [Schraube:des], [Lasche:le] sur [Flansch:le] est trop étroit : b_L doit valoir"
            " au moins {ab:.0f} mm ({stelle})."),
    (
        "Neben den Schrauben sind die Laschen innen zu schmal: b_I muss mindestens {ab:.0f} mm "
        "sein ({stelle})."):
        (
            "À côté [Schraube:des], [Lasche:les] intérieurs sont trop étroits : b_I doit valoir au"
            " moins {ab:.0f} mm ({stelle})."),
    "Nur aussen": "Extérieur seulement",
    "Nur die Flansche": "Seulement [Flansch:les]",
    "Riss durch die ersten beiden Schrauben": "Déchirure à travers les deux premiers [Schraube:pl]",
    "Schrauben hintereinander am Flansch, in jeder der zwei Reihen einer Seite":
        "[Schraube:Pl] en file sur [Flansch:le], dans chacune des deux files d’un côté",
    "Schrauben hintereinander am Steg, auf einer Seite des Stosses":
        "[Schraube:Pl] en file sur [Steg:le], d’un côté du joint",
    "Schrauben im Stoss": "[Schraube:Pl] du joint",
    "Schrauben übereinander am Steg": "[Schraube:Pl] superposés sur [Steg:le]",
    "Teil der Normalkraft, der durch den Steg geht":
        "Part [Normalkraft:du] qui passe par [Steg:le]",
    "Teil des Moments, der durch den Steg geht": "Part [Moment:du] qui passe par [Steg:le]",
    "Von der Mitte des Stosses zum Schwerpunkt der Schrauben am Steg":
        "Du milieu du joint [Schwerpunkt:au] [Schraube:des] sur [Steg:le]",
    "Wo stossen": "Où placer le joint",
    "Zug im Flansch [kN]": "Traction dans [Flansch:le] [kN]",
    "Zug im Flansch am Stoss": "Traction dans [Flansch:le] au joint",
    "Zwischen den Achsen der Flansche": "Entre les lignes médianes [Flansch:des]",
    "am Steg": "sur [Steg:le]",
    "am Steg übereinander: je weiter auseinander, desto mehr Moment tragen sie":
        "superposés sur [Steg:le] : plus ils sont écartés, plus ils portent de [Moment:sg]",
    (
        "am besten dort, wo das Moment klein ist: im Durchlaufträger etwa bei einem Fünftel der "
        "Spannweite neben der Stütze"):
        (
            "de préférence là où [Moment:le] est petit : dans une [Durchlaufträger:sg], à environ "
            "un cinquième de la [Spannweite:sg] à côté [Stütze:du]"),
    "am gedrückten Flansch": "sur [Flansch:le] comprimée",
    "am gezogenen Flansch": "sur [Flansch:le] tendue",
    "das Moment; ob oben oder unten Zug ist, spielt keine Rolle":
        "[Moment:le] ; que la traction soit en haut ou en bas n’a pas d’importance",
    "das Stück zwischen den Schrauben reisst aus": "la partie entre [Schraube:les] s’arrache",
    (
        "der Steg trägt je nach Profil 5 bis 20 % davon. Tragen nur die Flansche, werden ihre "
        "Laschen stärker und die Schrauben am Steg weniger"):
        (
            "[Steg:le] en porte 5 à 20 % selon [Profil:le]. Si seules [Flansch:les] le portent, "
            "leurs [Lasche:pl] deviennent plus forts et [Schraube:les] sur [Steg:le] moins "
            "nombreux"),
    (
        "die Laschen zusammen etwa so stark wie der Flansch, in gleichem Stahl also etwas mehr "
        "Fläche als er: die Löcher schwächen auch sie"):
        (
            "[Lasche:les] ensemble à peu près aussi forts que [Flansch:le], donc dans la même "
            "nuance un peu plus d’aire qu’elle : les trous les affaiblissent aussi"),
    "die Streifen neben den Schrauben reissen aus": "les bandes à côté [Schraube:des] s’arrachent",
    "die schmaleren Streifen neben den Schrauben reissen aus":
        "les bandes les plus étroites à côté [Schraube:des] s’arrachent",
    "ein I-Profil, auf beiden Seiten des Stosses dasselbe":
        "un [Profil:sg] en I, le même des deux côtés du joint",
    "in den Laschen am Steg": "dans [Lasche:les] sur [Steg:le]",
    "in den Laschen innen": "dans [Lasche:les] intérieurs",
    "in den beiden Laschen am Steg": "dans les deux [Lasche:pl] sur [Steg:le]",
    "in der Lasche aussen": "dans [Lasche:le] extérieur",
    (
        "sie scheren immer in zwei Fugen ab. Zwei hintereinander helfen gegen das Moment, das die "
        "Querkraft neben der Mitte des Stosses macht"):
        (
            "ils travaillent toujours sur deux plans de [Schub:sg]. Deux en file aident contre "
            "[Moment:le] que [Querkraft:le] produit à côté du milieu du joint"),
    "so gross, dass die Mutter neben der Ausrundung und den Laschen am Steg Platz hat":
        (
            "assez grand pour que l’écrou ait de la place à côté du congé et [Lasche:des] sur "
            "[Steg:le]"),
    (
        "so scheren die Schrauben in zwei Fugen ab, und der Stoss wird kürzer. Aussen und innen "
        "soll etwa gleich viel Blech liegen"):
        (
            "[Schraube:les] travaillent alors sur deux plans de [Schub:sg], et le joint devient "
            "plus court. Il faut à peu près autant de [Blech:sg] à l’extérieur qu’à l’intérieur"),
    (
        "{profil}, gestossen mit Laschen an beiden Flanschen und am Steg. Je Seite des Stosses {n}"
        " Schrauben {schraube} an jedem Flansch und {m} am Steg."):
        (
            "{profil}, assemblé bout à bout avec des [Lasche:pl] sur les deux [Flansch:pl] et sur "
            "[Steg:le]. Par côté du joint {n} [Schraube:pl] {schraube} sur chaque [Flansch:sg] et "
            "{m} sur [Steg:le]."),
    "üblich ist jede etwas dicker als der halbe Steg, mindestens 6 mm":
        "d’habitude, chacun est un peu plus épais que la moitié [Steg:du], au moins 6 mm",
    "Blick auf den oberen Flansch": "[Ansicht:Sg] sur [Flansch:le] supérieure",
    (
        "je Seite des Stosses zwei Reihen, eine auf jeder Seite des Stegs. Sie übertragen die Zug-"
        " und die Druckkraft aus dem Moment"):
        (
            "deux files par côté du joint, une de chaque côté [Steg:du]. Elles transmettent la "
            "traction et la compression dues [Moment:au]"),
    "Abstand der Schrauben hintereinander, am Flansch und am Steg":
        "Entraxe [Schraube:des] en file, sur [Flansch:le] et sur [Steg:le]",
    "Randabstand am Ende der Laschen und des Profils, am Steg auch oben und unten":
        (
            "Distance à l’extrémité [Lasche:des] et [Profil:du], sur [Steg:le] aussi en haut et en"
            " bas"),
    "hintereinander, am Flansch und am Steg gleich":
        "en file, le même sur [Flansch:le] et sur [Steg:le]",
    "vom Loch zum Ende der Laschen und des Profils, am Steg auch nach oben und unten":
        (
            "du trou à l’extrémité [Lasche:des] et [Profil:du], sur [Steg:le] aussi vers le haut "
            "et le bas"),
    "Blick auf den Flansch": "[Ansicht:Sg] sur [Flansch:le]",
    (
        "Das Rutschen im Spiel der Löcher: die Stütze knickt am Stoss etwas ab. Wo das stört, "
        "braucht es vorgespannte Schrauben, die nicht gleiten."):
        (
            "Le jeu des trous : [Stütze:le] fait un léger pli au joint. Là où cela gêne, il faut "
            "des [Schraube:pl] précontraints, qui ne glissent pas."),
    (
        "Die Laschen tragen das ganze Moment, als gäbe es keinen Druck, der es entlastet. Quer "
        "halten sie in jeder Richtung mindestens 2.5 % des Drucks."):
        (
            "[Lasche:Les] portent tout [Moment:le], comme s’il n’y avait pas de compression pour "
            "le soulager. Transversalement, ils tiennent dans chaque direction au moins 2.5 % de "
            "la compression."),
    "Die Stücke liegen mit dem ganzen Querschnitt auf":
        "Les pièces sont en contact sur [Querschnitt:le] entière",
    (
        "Die Stücke sind eben gesägt und stehen aufeinander: die Laschen halten Moment, Zug und "
        "Querkraft"):
        (
            "Les pièces sont sciées à plat et posées l’une sur l’autre : [Lasche:les] tiennent "
            "[Moment:sg], traction et [Querkraft:sg]"),
    "Druck durch Kontakt [kN]": "Compression par contact [kN]",
    (
        "Druck geht durch die Fuge, von Stück zu Stück. Das ist nur dort erlaubt, wo die Stütze "
        "gleich neben dem Stoss seitlich gehalten ist, und mit ebenen Enden."):
        (
            "La compression passe par les faces en contact, d’une pièce à l’autre. Cela n’est "
            "permis que là où [Stütze:le] est tenue latéralement tout près du joint, et avec des "
            "extrémités planes."),
    "Druck in der Fuge gegen Widerstand": "Compression au contact contre [Widerstand:sg]",
    "Durch Kontakt": "Par contact",
    "Durch die Laschen": "Par [Lasche:les]",
    "Fuge zwischen den beiden Stücken": "Intervalle entre les deux pièces",
    "Kontakt in der Fuge": "Contact au joint",
    (
        "Ob die Enden eben genug sind und sich beim Bauen nicht verschieben: das gehört in die "
        "Pläne und in die Kontrolle."):
        (
            "Si les extrémités sont assez planes et ne se déplacent pas au montage : cela relève "
            "des plans et du contrôle."),
    "So viel halten die Laschen quer mindestens, in jeder Richtung":
        "[Lasche:Les] tiennent au moins cela transversalement, dans chaque direction",
    "V in den Laschen [kN]": "V dans [Lasche:les] [kN]",
    (
        "Zwei Stücke derselben Stütze, mit Laschen verschraubt; der Druck geht durch die Laschen "
        "oder durch Kontakt"):
        (
            "Deux tronçons de la même [Stütze:sg], boulonnés avec des [Lasche:pl] ; la compression"
            " passe par [Lasche:les] ou par contact"),
    "Zwischen den Stücken bleibt eine Fuge, und die Laschen tragen alles":
        "Un intervalle reste entre les pièces, et [Lasche:les] portent tout",
    "braucht keine ebenen Enden, aber viel mehr Schrauben: der ganze Druck muss über die Fuge":
        (
            "ne demande pas d’extrémités planes, mais beaucoup plus de [Schraube:pl] : toute la "
            "compression doit franchir l’intervalle"),
    "die Normalkraft in der Stütze: Druck ist negativ, etwa −800":
        "[Normalkraft:le] dans [Stütze:le] : la compression est négative, p. ex. −800",
    "die Querkraft; bei Kontakt zählen mindestens 2.5 % des Drucks":
        "[Querkraft:le] ; en cas de contact, on compte au moins 2.5 % de la compression",
    "ein I-Profil, unter und über dem Stoss dasselbe":
        "un [Profil:sg] en I, le même au-dessous et au-dessus du joint",
    "geht immer durch die Laschen, etwa wenn der Wind abhebt":
        "passe toujours par [Lasche:les], par exemple en cas de soulèvement",
    (
        "je Seite des Stosses zwei Reihen, eine auf jeder Seite des Stegs. Bei Kontakt tragen sie "
        "nur das Moment und Zug"):
        (
            "deux files par côté du joint, une de chaque côté [Steg:du]. En cas de contact, elles "
            "ne portent que [Moment:le] et la traction"),
    "sie tragen die Querkraft und scheren immer in zwei Fugen ab":
        "ils portent [Querkraft:le] et travaillent toujours sur deux plans de [Schub:sg]",
    (
        "üblich: die Enden werden gesägt, und die Laschen bleiben kurz. Erlaubt nur neben einem "
        "seitlich gehaltenen Punkt"):
        (
            "usuel : les extrémités sont sciées et [Lasche:les] restent courts. Permis seulement "
            "près d’un point tenu latéralement"),
    (
        "bei Kontakt meist so dick wie der halbe Flansch, mindestens 8 mm. Geht der Druck durch "
        "die Laschen, zusammen etwa so stark wie der Flansch"):
        (
            "en cas de contact, le plus souvent la moitié de l’épaisseur [Flansch:du], au moins 8 "
            "mm. Si la compression passe par [Lasche:les], ensemble à peu près aussi forts que "
            "[Flansch:le]"),
    (
        "Die Stütze selbst, auch ihr Knicken: M und N im Stoss sind die Werte aus der Rechnung, "
        "die es enthält, mit dem Moment aus der Verformung."):
        (
            "[Stütze:Le] elle-même, y compris son [Knicken:sg] : M et N au joint sont les valeurs "
            "de l’analyse qui en tient compte, effets du 2e ordre compris."),
    "das Moment um die starke Achse, mit dem Anteil aus der Verformung (Theorie 2. Ordnung)":
        "[Moment:le] autour de [Achse:le] fort, effets du 2e ordre compris",
    (
        "gleich über einer Decke, wo die Stütze seitlich gehalten ist: dort biegt sie sich beim "
        "Knicken am wenigsten"):
        (
            "juste au-dessus d’un [Decke:sg], là où [Stütze:le] est tenue latéralement : c’est là "
            "qu’elle se courbe le moins au [Knicken:sg]"),
    "Abstand der Reihen übereinander, in der Fuge gemessen":
        "Entraxe des rangées superposées, mesuré dans le joint",
    "Abstand der beiden Schrauben eines Paars, wo sie sich kreuzen":
        "Distance entre les deux vis d’une paire, là où elles se croisent",
    "Abstand gleich gerichteter Schrauben nebeneinander":
        "Entraxe des vis de même direction, côte à côte",
    "Alle Schrauben der Verbindung": "Toutes les vis de l’assemblage",
    "Alle gleich gerichtet: sie ziehen den Nebenträger hoch und an den Hauptträger":
        (
            "Toutes dans la même direction : elles tirent [Träger:le] secondaire vers le haut et "
            "contre [Träger:le] principale"),
    "Blick auf die Fuge": "Regard sur le joint",
    "Breite des Hauptträgers": "Largeur [Träger:du] principale",
    "Breite des Nebenträgers": "Largeur [Träger:du] secondaire",
    "Höhe des Hauptträgers": "Hauteur [Träger:du] principale",
    "Höhe des Nebenträgers": "Hauteur [Träger:du] secondaire",
    "Das Gewinde im Hauptträger ist zu kurz: mindestens {ab:.0f} mm ({stelle}).":
        (
            "Le filetage dans [Träger:le] principale est trop court : au moins {ab:.0f} mm "
            "({stelle})."),
    (
        "Das Gewinde im Nebenträger ist zu kurz: durch das Hirnholz braucht es mindestens {ab:.0f}"
        " mm ({stelle})."):
        (
            "Le filetage dans [Träger:le] secondaire est trop court : à travers [Hirnholz:le], il "
            "faut au moins {ab:.0f} mm ({stelle})."),
    "Der Anschluss reicht über {anteil:.0f} % der Höhe: ab 70 % braucht es keine Verstärkung.":
        (
            "L’assemblage s’étend sur {anteil:.0f} % de la hauteur : dès 70 %, aucun renforcement "
            "n’est nécessaire."),
    (
        "Der Anschluss reisst das Holz mit {F:.1f} kN quer zur Faser auf. Die SIA 265 von 2012 "
        "verlangt hier eine Verstärkung, etwa mit Vollgewindeschrauben."):
        (
            "L’assemblage fend [Holz:le] avec {F:.1f} kN perpendiculairement au fil. La SIA 265 de"
            " 2012 exige ici un renforcement, par exemple avec des [Vollgewindeschraube:pl]."),
    "Der Hauptträger auf Verdrehen: der Nebenträger hängt nur an einer Seite.":
        (
            "[Träger:Le] principale en [Torsion:sg] : [Träger:le] secondaire n’est fixée que d’un "
            "côté."),
    "Der Hauptträger ist für diese Schrauben zu schmal: mindestens {ab:.0f} mm ({stelle}).":
        "[Träger:Le] principale est trop étroite pour ces vis : au moins {ab:.0f} mm ({stelle}).",
    "Der Nebenträger ist für diese Schrauben zu niedrig: mindestens {ab:.0f} mm ({stelle}).":
        (
            "[Träger:Le] secondaire n’est pas assez haute pour ces vis : au moins {ab:.0f} mm "
            "({stelle})."),
    (
        "Der Schwerpunkt des Gewindes liegt im Nebenträger nur {ist:.0f} mm hinter dem Hirnholz, "
        "es braucht {ab:.0f} mm: längere Schrauben oder ein flacherer Winkel helfen."):
        (
            "Le centre du filetage dans [Träger:le] secondaire n’est qu’à {ist:.0f} mm "
            "[Hirnholz:du], il faut {ab:.0f} mm : des vis plus longues ou une inclinaison plus "
            "faible aident."),
    (
        "Der Zug zieht die Hölzer auseinander: Schrauben, die alle auf Zug stehen, brauchen Druck "
        "in der Fuge. Gekreuzte Schrauben tragen auch Zug."):
        (
            "La traction écarte les [Holz:pl] : des vis qui travaillent toutes en traction ont "
            "besoin de compression dans le joint. Des vis croisées portent aussi la traction."),
    "Die Hölzer neben dem Anschluss, auch die Querkraft im Nebenträger.":
        (
            "Les [Holz:pl] à côté de l’assemblage, y compris [Querkraft:le] dans [Träger:le] "
            "secondaire."),
    (
        "Die Querkraft hebt den Nebenträger an: Schrauben, die alle auf Zug stehen, halten nur "
        "nach unten. Gekreuzte Schrauben tragen in beide Richtungen."):
        (
            "[Querkraft:Le] soulève [Träger:le] secondaire : des vis qui travaillent toutes en "
            "traction ne tiennent que vers le bas. Des vis croisées portent dans les deux sens."),
    (
        "Die Schrauben eines Paars kreuzen sich zu nah: es braucht mindestens {ab:.0f} mm von "
        "Achse zu Achse."):
        (
            "Les vis d’une paire se croisent trop près : il faut au moins {ab:.0f} mm d’[Achse:sg]"
            " en [Achse:sg]."),
    (
        "Die Schrauben schauen aus dem Nebenträger: mit {l:.0f} mm Gewinde reichen sie in der Höhe"
        " {ist:.0f} mm von seiner Mitte weg, Platz sind {bis:.0f} mm."):
        (
            "Les vis dépassent [Träger:du] secondaire : avec {l:.0f} mm de filetage, elles "
            "s’étendent en hauteur à {ist:.0f} mm de son milieu, la place disponible est de "
            "{bis:.0f} mm."),
    (
        "Die Schrauben schauen hinten aus dem Hauptträger: sie reichen {ist:.0f} mm tief, er ist "
        "{bis:.0f} mm breit."):
        (
            "Les vis dépassent à l’arrière [Träger:du] principale : elles pénètrent de {ist:.0f} "
            "mm, sa largeur est de {bis:.0f} mm."),
    (
        "Die Schrauben schauen oben aus dem Hauptträger: sie brauchen {ist:.0f} mm über der Mitte "
        "des Nebenträgers, Platz sind {bis:.0f} mm."):
        (
            "Les vis dépassent en haut [Träger:du] principale : il leur faut {ist:.0f} mm "
            "au-dessus du milieu [Träger:du] secondaire, la place disponible est de {bis:.0f} mm."),
    (
        "Die Schrauben schauen unten aus dem Hauptträger: sie brauchen {ist:.0f} mm unter der "
        "Mitte des Nebenträgers, Platz sind {bis:.0f} mm."):
        (
            "Les vis dépassent en bas [Träger:du] principale : il leur faut {ist:.0f} mm "
            "au-dessous du milieu [Träger:du] secondaire, la place disponible est de {bis:.0f} mm."),
    (
        "Die äussersten Schrauben sind zu nah am Rand des Nebenträgers: {ist:.0f} mm, es braucht "
        "mindestens {ab:.0f} mm ({stelle})."):
        (
            "Les vis extérieures sont trop près [Rand:du] [Träger:du] secondaire : {ist:.0f} mm, "
            "il faut au moins {ab:.0f} mm ({stelle})."),
    "Druck je Schraube [kN]": "Compression par vis [kN]",
    "Zug je Schraube [kN]": "Traction par vis [kN]",
    (
        "Ein Nebenträger stirnseitig an einem Hauptträger, mit schrägen Schrauben durch die Fuge: "
        "für Querkraft und Normalkraft"):
        (
            "[Träger:Un] secondaire dont l’extrémité bute contre [Träger:un] principale, avec des "
            "vis inclinées à travers le joint : pour [Querkraft:le] et [Normalkraft:le]"),
    "Gekreuzt": "Croisées",
    "Nur auf Zug": "Traction seule",
    "Gewinde im Hauptträger": "Filetage dans [Träger:le] principale",
    "Gewinde im Nebenträger": "Filetage dans [Träger:le] secondaire",
    "Gewinde im Hauptträger, längs der Schraube":
        "Filetage dans [Träger:le] principale, le long de la vis",
    "Gewinde im Nebenträger, längs der Schraube":
        "Filetage dans [Träger:le] secondaire, le long de la vis",
    "Gewinde im Holz": "Filetage dans [Holz:le]",
    "Grösster Druck in einer Schraube gegen ihren Knickwiderstand":
        "Plus grande compression dans une vis contre sa [Widerstand:sg] [Knicken:au]",
    "Grösster Zug in einer Schraube gegen ihren Zugwiderstand":
        "Plus grande traction dans une vis contre sa [Widerstand:sg] en traction",
    "Hauptträger": "[Träger:Sg] principale",
    "Nebenträger": "[Träger:Sg] secondaire",
    "der Hauptträger": "[Träger:le] principale",
    "der Nebenträger": "[Träger:le] secondaire",
    "Hirnholz ab": "[Hirnholz:Sg] dès",
    "Kreuzende ab": "Croisées dès",
    (
        "Im Hauptträger liegt der Schwerpunkt eines Gewindes zu nah am Rand: {ist:.0f} mm, es "
        "braucht mindestens {ab:.0f} mm ({stelle})."):
        (
            "Dans [Träger:le] principale, le centre d’un filetage est trop près [Rand:du] : "
            "{ist:.0f} mm, il faut au moins {ab:.0f} mm ({stelle})."),
    (
        "Im Nebenträger liegt der Schwerpunkt eines Gewindes zu nah am Rand: {ist:.0f} mm, es "
        "braucht mindestens {ab:.0f} mm ({stelle})."):
        (
            "Dans [Träger:le] secondaire, le centre d’un filetage est trop près [Rand:du] : "
            "{ist:.0f} mm, il faut au moins {ab:.0f} mm ({stelle})."),
    "Im Paar": "Dans la paire",
    "In der Feuchteklasse 3 sind Schrauben durch das Hirnholz nicht zulässig ({stelle}).":
        (
            "En [Feuchteklasse:sg] 3, les vis à travers [Hirnholz:le] ne sont pas admises "
            "({stelle})."),
    "In der Höhe": "En hauteur",
    (
        "Je Paar eine Schraube auf Zug und eine auf Druck: trägt Querkraft in beide Richtungen, "
        "dazu Zug und Druck"):
        (
            "Par paire, une vis en traction et une en compression : porte [Querkraft:le] dans les "
            "deux sens, ainsi que traction et compression"),
    (
        "Jede Schraube wirkt nur in ihrer Achse, und alle gleich gerichteten gleich stark. Reibung"
        " in der Fuge zählt nicht mit."):
        (
            "Chaque vis n’agit que dans son [Achse:sg], et toutes celles de même direction "
            "également. Le frottement dans le joint ne compte pas."),
    "Knickwiderstand einer Schraube im Holz, als Bemessungswert":
        "[Widerstand:Sg] [Knicken:au] d’une vis dans [Holz:le], en [Bemessungswert:sg]",
    "Zugwiderstand einer Schraube, als Bemessungswert":
        "[Widerstand:Sg] en traction d’une vis, en [Bemessungswert:sg]",
    "Kraft gegen Widerstand einer Schraube": "Effort contre [Widerstand:sg] d’une vis",
    "Kraft in der am stärksten belasteten Schraube": "Effort dans la vis la plus chargée",
    "Mindestabstand vom Hirnholz zum Schwerpunkt des Gewindes":
        "Distance minimale [Hirnholz:du] au centre du filetage",
    "Mindestabstand zweier Schrauben, die sich kreuzen":
        "Distance minimale entre deux vis qui se croisent",
    "Mindestabstände nach Tabelle 36; Zug und Knicken der Schraube bleiben offen":
        (
            "Distances minimales selon le tableau 36 ; la traction et [Knicken:le] de la vis "
            "restent ouverts"),
    "Nebeneinander stehen die Schrauben zu eng: hier braucht es mindestens {ab:.0f} mm.":
        "Côte à côte, les vis sont trop serrées : il faut ici au moins {ab:.0f} mm.",
    (
        "Übereinander stehen die Schrauben zu eng: unter diesem Winkel braucht es mindestens "
        "{ab:.0f} mm ({stelle})."):
        (
            "L’une au-dessus de l’autre, les vis sont trop serrées : avec cette inclinaison, il "
            "faut au moins {ab:.0f} mm ({stelle})."),
    "Nebenträger tiefer um": "[Träger:Sg] secondaire plus basse de",
    (
        "Nebenträger {b:.0f} × {h:.0f} mm aus {holz}, stirnseitig an einem Hauptträger {b_2:.0f} ×"
        " {h_2:.0f} mm aus {holz_2}. V und N wirken in der Fuge, in der Mitte der Schrauben."):
        (
            "[Träger:Sg] secondaire {b:.0f} × {h:.0f} mm en {holz}, dont l’extrémité bute contre "
            "[Träger:un] principale {b_2:.0f} × {h_2:.0f} mm en {holz_2}. V et N agissent dans le "
            "joint, au milieu des vis."),
    "Nenndurchmesser der Schrauben": "Diamètre nominal des vis",
    "Paare nebeneinander": "Paires côte à côte",
    "Paare übereinander": "Paires superposées",
    "Schräge Schrauben": "Vis inclinées",
    "Vom beanspruchten Rand bis zum entferntesten Verbindungsmittel":
        "[Rand:Du] sollicité jusqu’à l’élément de fixation le plus éloigné",
    "Von der Oberkante des Hauptträgers bis zur Oberkante des Nebenträgers":
        "Du haut [Träger:du] principale au haut [Träger:du] secondaire",
    "Was das Gewinde einer Schraube hält, auf Ausziehen und Eindrücken":
        "Ce que tient le filetage d’une vis, à l’arrachement et à l’enfoncement",
    "Was der Anschluss quer zur Faser bringt":
        "Ce que l’assemblage introduit perpendiculairement au fil",
    "Was die schrägen Schrauben in die Fuge drücken":
        "Ce que les vis inclinées pressent dans le joint",
    "Widerstände der Schraube nach: {quelle}.": "[Widerstand:Pl] de la vis selon : {quelle}.",
    (
        "Wie weit der Hauptträger neben den Schrauben weitergeht: bis zu seinem Ende braucht es "
        "zehn Durchmesser."):
        (
            "Jusqu’où [Träger:le] principale continue à côté des vis : il faut dix diamètres "
            "jusqu’à son extrémité."),
    "Zu den Widerständen der Schraube fehlt noch, woher sie kommen: Produkt und Datenblatt.":
        (
            "Pour les [Widerstand:pl] de la vis, il manque encore la provenance : produit et fiche"
            " technique."),
    "Zug in einer Schraube: alle zusammen heben V":
        "Traction dans une vis : toutes ensemble soulèvent V",
    "Zug und Knicken der Schrauben": "Traction et [Knicken:sg] des vis",
    "Zug- und Knickwiderstand der Schraube und ihre Mindestabstände vom Hersteller":
        (
            "[Widerstand:Pl] de la vis à la traction et [Knicken:au] et ses distances minimales, "
            "données par le fabricant"),
    "das Knicken der Schraube": "[Knicken:le] de la vis",
    "der Zug in der Schraube": "la traction dans la vis",
    "der Nebenträger hängt an einer Seite und dreht den Hauptträger: das prüft die App nicht":
        (
            "[Träger:le] secondaire est fixée d’un côté et fait tourner [Träger:le] principale : "
            "l’application ne le vérifie pas"),
    "die Normalkraft, Zug ist positiv": "[Normalkraft:le], la traction est positive",
    "die Querkraft des Nebenträgers, nach unten positiv":
        "[Querkraft:le] [Träger:du] secondaire, positif vers le bas",
    (
        "die SIA 265 verlangt, dass die Schraube nicht reisst und nicht knickt, nennt aber keinen "
        "Widerstand dafür. Dieser Nachweis bleibt offen"):
        (
            "la SIA 265 exige que la vis ne se rompe pas et ne flambe pas, mais n’indique aucune "
            "[Widerstand:sg]. Cette [Nachweis:sg] reste ouverte"),
    (
        "die Schraube braucht mindestens beide Längen zusammen. Am meisten trägt sie, wo sie in "
        "beiden Hölzern gleich gut hält"):
        (
            "la vis doit avoir au moins les deux longueurs ensemble. Elle porte le plus quand elle"
            " tient aussi bien dans les deux [Holz:pl]"),
    "die Schrauben gehen in der Mitte des Nebenträgers durch die Fuge":
        "les vis traversent le joint au milieu [Träger:du] secondaire",
    (
        "die Schrauben ziehen die Hölzer aneinander, den Rest trägt der Druck in der Fuge. Abheben"
        " hält das nicht"):
        (
            "les vis serrent les [Holz:pl], la compression dans le joint porte le reste. Cela ne "
            "tient pas au soulèvement"),
    "die Widerstände der Schraube und ihre kleineren Abstände stehen in ihrer Zulassung":
        "les [Widerstand:pl] de la vis et ses distances plus petites figurent dans son agrément",
    (
        "eine Schraube des Paars zieht, die andere drückt: zusammen tragen sie wie ein kleines "
        "Fachwerk"):
        (
            "une vis de la paire tire, l’autre pousse : ensemble, elles portent comme un petit "
            "[Fachwerk:sg]"),
    "je Kombination die Bemessungswerte in der Fuge":
        "par combinaison, [Bemessungswert:les] dans le joint",
    (
        "je steiler die Schrauben, desto mehr Querkraft tragen sie; je flacher, desto weiter liegt"
        " ihr Gewinde hinter dem Hirnholz"):
        (
            "plus les vis sont raides, plus elles portent d’[Querkraft:sg] ; plus elles sont "
            "plates, plus leur filetage est loin [Hirnholz:du]"),
    "null, wo beide oben bündig sind": "zéro si les deux sont à fleur en haut",
    (
        "reichen die Schrauben über weniger als 70 % der Höhe, kann das Holz aufreissen: dann "
        "braucht es eine Verstärkung, etwa Schrauben quer zur Faser neben dem Anschluss"):
        (
            "si les vis s’étendent sur moins de 70 % de la hauteur, [Holz:le] peut se fendre : il "
            "faut alors un renforcement, par exemple des vis perpendiculaires au fil à côté de "
            "l’assemblage"),
    (
        "Der Kern des Gewindes misst 0.6 bis 0.75 vom Nenndurchmesser: nur dafür gilt die "
        "Ausziehfestigkeit der Norm."):
        (
            "Le diamètre à fond de filet mesure 0.6 à 0.75 du diamètre nominal : la tenue à "
            "l’arrachement selon [Norm:le] ne vaut que dans ce cas."),
    (
        "Die Norm verlangt den Nachweis ({stelle}), nennt aber keinen Widerstand: mit «Nach "
        "Datenblatt» lassen sich Zug und Knicken der gewählten Schraube eingeben."):
        (
            "[Norm:Le] exige [Nachweis:le] ({stelle}), mais n’indique aucune [Widerstand:sg] : "
            "avec « Selon fiche technique », on peut saisir la traction et [Knicken:le] de la vis "
            "choisie."),
    "Nur nach Norm": "Selon [Norm:le] seulement",
    "Vollgewinde­schrauben": "[Vollgewindeschraube:Pl]",
    "Ausziehfestigkeit rechtwinklig zur Faser": "Tenue à l’arrachement perpendiculairement au fil",
    "Scherfestigkeit am Gewinde, unter diesem Winkel":
        "Tenue [Schub:au] le long du filetage, avec cette inclinaison",
    "Winkel zwischen Schraube und Achse des Nebenträgers":
        "Inclinaison entre la vis et [Achse:le] [Träger:du] secondaire",
    "Winkel zwischen Schraube und Faser": "Inclinaison entre la vis et le fil",
    "durch das Hirnholz dürfen Schrauben nur in den Klassen 1 und 2":
        "les vis ne peuvent traverser [Hirnholz:le] qu’en [Feuchteklasse:sg] 1 ou 2",
    (
        "{n} {n:Vollgewindeschraube|Vollgewindeschrauben} {d}, das Gewinde mindestens {l:.0f} mm "
        "lang: {l_1:.0f} mm im Nebenträger und {l_2:.0f} mm im Hauptträger."):
        (
            "{n} {n:[Vollgewindeschraube:sg]|[Vollgewindeschraube:pl]} {d}, filetage d’au moins "
            "{l:.0f} mm : {l_1:.0f} mm dans [Träger:le] secondaire et {l_2:.0f} mm dans "
            "[Träger:le] principale."),
    "Verdrehen": "[Torsion:Sg]",
    (
        "1.5 bis 3 mm dick, Löcher von 5 mm für Nägel ⌀4, im Raster von 20 mm. Ab 2 mm tragen die "
        "Nägel mehr"):
        (
            "De 1.5 à 3 mm d’épaisseur, trous de 5 mm pour clous ⌀4, dans une trame de 20 mm. Dès "
            "2 mm, les clous portent davantage"),
    "Abstände der Nägel": "Distances des clous",
    "Beide Blöcke halten hinten auf Zug": "Les deux blocs tiennent à l’arrière en traction",
    "Das Blech hat überall Löcher, auch wo kein Nagel steckt":
        "[Blech:Le] a des trous partout, même là où il n’y a pas de clou",
    "Das Loch im Blech ist kleiner als der Nagel: {loch:.1f} statt mindestens {d:.1f} mm.":
        (
            "Le trou dans [Blech:le] est plus petit que le clou : {loch:.1f} au lieu d’au moins "
            "{d:.1f} mm."),
    "Das Lochraster muss grösser sein als ein Loch.":
        "La trame des trous doit être plus grande qu’un trou.",
    "Der Abstand {zeichen} ist zu gross: höchstens {bis:.0f} mm ({stelle}).":
        "La distance {zeichen} est trop grande : au plus {bis:.0f} mm ({stelle}).",
    "Der Abstand {zeichen} trifft das Lochraster von {raster:.0f} mm nicht.":
        "La distance {zeichen} ne correspond pas à la trame des trous de {raster:.0f} mm.",
    (
        "Die Nägel sind zu kurz: sie stecken {ist:.0f} mm im Holz, es braucht mindestens {ab:.0f} "
        "mm ({stelle})."):
        (
            "Les clous sont trop courts : ils pénètrent de {ist:.0f} mm dans [Holz:le], il faut au"
            " moins {ab:.0f} mm ({stelle})."),
    "Die Nägel stecken tief genug für den vollen Widerstand.":
        "Les clous pénètrent assez pour [Widerstand:le] totale.",
    "Die Nägel stecken weniger als 9 Durchmesser tief und tragen darum weniger.":
        "Les clous pénètrent de moins de 9 diamètres et portent donc moins.",
    (
        "Die Nägel von beiden Seiten kommen sich zu nahe: von der Spitze bis zur anderen Seite "
        "braucht es mehr als {ab:.0f} mm, da sind {ist:.0f} mm ({stelle}). Kürzere Nägel oder ein "
        "breiteres Holz helfen."):
        (
            "Les clous des deux côtés se rapprochent trop : de la pointe à l’autre côté, il faut "
            "plus de {ab:.0f} mm, il y a {ist:.0f} mm ({stelle}). Des clous plus courts ou un "
            "[Holz:sg] plus large aident."),
    "Die kleinsten der SIA 265, aufgerundet auf ein Lochraster von 20 mm":
        "Les plus petites de la SIA 265, arrondies à une trame de trous de 20 mm",
    "Direkt eingeschlagen: üblich, bis ρ_k = 420 kg/m³":
        "Enfoncés directement : usuel, jusqu’à ρ_k = 420 kg/m³",
    "Durchmesser der Löcher im Blech": "Diamètre des trous dans [Blech:le]",
    "Ein Lochblech trägt nur zwischen den Löchern":
        "[Blech:Un] perforée ne porte qu’entre les trous",
    "Frei, ab den Mindestabständen der SIA 265":
        "Libres, à partir des distances minimales de la SIA 265",
    (
        "Holz mit einer Rohdichte ρ_k von {rho:.0f} kg/m³ ist vorzubohren: ohne geht es nur bis "
        "{bis:.0f} kg/m³ ({stelle})."):
        (
            "Un [Holz:sg] de masse volumique ρ_k de {rho:.0f} kg/m³ doit être prépercé : sans "
            "cela, on ne va que jusqu’à {bis:.0f} kg/m³ ({stelle})."),
    "Im Blech, mit allen seinen Löchern.": "Dans [Blech:le], avec tous ses trous.",
    "In schwererem Holz nötig: die Abstände dürfen kleiner sein":
        "Nécessaire dans [Holz:le] plus lourd : les distances peuvent être plus petites",
    "Kraft an der am stärksten ausgenützten Stelle, für zwei Nägel":
        "Force à l’endroit le plus sollicité, pour deux clous",
    "Kraft gegen Widerstand einer Stelle": "Force contre [Widerstand:sg] d’un endroit",
    (
        "Lochbleche sind oft aus S250GD. Seine Zugfestigkeit von 330 N/mm² ist kleiner als die von"
        " S235: beide Werte am Material eintragen"):
        (
            "Les [Blech:pl] perforées sont souvent en S250GD. Sa [Zugfestigkeit:sg] de 330 N/mm² "
            "est inférieure à celle du S235 : saisir les deux valeurs dans [Material:le]"),
    "Lochdurchmesser": "Diamètre des trous",
    "Lochleibungsfestigkeit längs der Faser, nicht vorgebohrt":
        "Portance locale parallèlement au fil, non prépercé",
    "Länge eines Nagels": "Longueur d’un clou",
    "Längs der Faser: ab 12 Durchmessern Tiefe, mit dickem Blech":
        "Parallèlement au fil : dès 12 diamètres de profondeur, avec [Blech:un] épaisse",
    "Längs der Faser: mit tiefen Nägeln und dickem Blech mehr":
        "Parallèlement au fil : davantage avec des clous profonds et [Blech:un] épaisse",
    "Nägel im Holz": "Clous dans [Holz:le]",
    "Oder auf Abscheren, am Boden und an beiden Flanken":
        "Ou en [Schub:sg], au fond et sur les deux flancs",
    "Ohne Vorbohrung": "Sans préperçage",
    "Querschnitt: Nägel bis 5 mm ohne Vorbohrung schwächen ihn nicht":
        "[Querschnitt:Sg] : les clous jusqu’à 5 mm sans préperçage ne l’affaiblissent pas",
    (
        "Rillennägel, auf jeder Seite gleich viele an denselben Stellen. Reihen und Spalten gelten"
        " je Seite"):
        (
            "Clous annelés, le même nombre de chaque côté aux mêmes endroits. Les rangées et les "
            "clous l’un derrière l’autre valent par côté"),
    "Schnitt durch die Nägel": "[Schnitt:Sg] à travers les clous",
    "Seine Breite, neben den Nägeln": "Sa largeur, à côté des clous",
    "Seine Länge bis zum Hirnholz, neben den Nägeln":
        "Sa longueur jusqu’[Hirnholz:au], à côté des clous",
    "So tief reicht der Block, der auf jeder Seite ausreisst":
        "Profondeur du bloc qui s’arrache de chaque côté",
    "So tief steckt ein Nagel im Holz": "Profondeur d’un clou dans [Holz:le]",
    "Verschiebungsmodul je Nagel und Fuge, längs der Faser":
        "Module de [Verschiebung:sg] par clou et par joint, parallèlement au fil",
    "Vorgebohrt": "Prépercé",
    "Weniger als 9 Durchmesser tief: im Verhältnis weniger":
        "Moins de 9 diamètres de profondeur : proportionnellement moins",
    "Widerstand einer Stelle: zwei Nägel, von jeder Seite einer":
        "[Widerstand:Sg] d’un endroit : deux clous, un de chaque côté",
    "Zugfestigkeit der Nägel, mindestens": "[Zugfestigkeit:Sg] des clous, au moins",
    (
        "Zwei dünne Lochbleche aussen am Holz, von beiden Seiten genagelt: für Zug, Querkraft und "
        "Moment"):
        (
            "Deux [Blech:pl] perforées minces à l’extérieur [Holz:du], clouées des deux côtés : "
            "pour traction, [Querkraft:sg] et [Moment:sg]"),
    "bis zum Hirnholz. Reissen die Blöcke mit den Nägeln aus, hilft hier am meisten":
        (
            "jusqu’[Hirnholz:au]. Si les blocs avec les clous s’arrachent, c’est ici qu’une plus "
            "grande distance aide le plus"),
    "die Blöcke mit den Nägeln, die ausreissen": "les blocs avec les clous qui s’arrachent",
    "längs der Faser, von Nagel zu Nagel: ein Vielfaches des Lochrasters":
        "parallèlement au fil, de clou à clou : un multiple de la trame des trous",
    (
        "nötig in schwerem Holz, etwa Eiche oder Buche. Die Nägel dürfen dann näher beieinander "
        "stehen"):
        (
            "nécessaire dans [Holz:un] lourd, par exemple chêne ou hêtre. Les clous peuvent alors "
            "être plus rapprochés"),
    "quer zur Faser, von Reihe zu Reihe: ebenso":
        "perpendiculairement au fil, de rangée en rangée : de même",
    (
        "voll trägt ein Nagel ab 9 Durchmessern im Holz, längs der Faser steigt es bis 12. Zu "
        "lange kommen denen der anderen Seite zu nahe"):
        (
            "un clou porte pleinement dès 9 diamètres dans [Holz:le], parallèlement au fil cela "
            "augmente jusqu’à 12. Des clous trop longs s’approchent trop de ceux de l’autre côté"),
    "zwei gleiche Lochbleche, je eines auf jeder Seite des Holzes. Jedes bekommt die Hälfte":
        (
            "deux [Blech:pl] perforées identiques, une de chaque côté [Holz:du]. Chacune reçoit la"
            " moitié"),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Lochblechen von {t:.1f} mm, auf jeder Seite "
        "mit {n} Rillennägeln {nagel}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, entre deux [Blech:pl] perforées de {t:.1f} mm, avec {n}"
            " clous annelés {nagel} de chaque côté."),
    "Abstand der Löcher im Blech, in beiden Richtungen":
        "Entraxe des trous dans [Blech:le], dans les deux directions",
    (
        "Das Holz ist vorgebohrt. In den Fugen liegt der volle Schaft, und die Nägel haben "
        "mindestens 600 N/mm² Zugfestigkeit und auf 8 Durchmessern Rillen ({stelle})."):
        (
            "[Holz:Le] est prépercé. La tige pleine se trouve dans les joints, et les clous ont "
            "une [Zugfestigkeit:sg] d’au moins 600 N/mm² et des anneaux sur 8 diamètres "
            "({stelle})."),
    (
        "Die Nägel sind ohne Vorbohrung eingeschlagen, rechtwinklig zur Faser. Sie haben "
        "mindestens 600 N/mm² Zugfestigkeit und auf 8 Durchmessern Rillen ({stelle})."):
        (
            "Les clous sont enfoncés sans préperçage, perpendiculairement au fil. Ils ont une "
            "[Zugfestigkeit:sg] d’au moins 600 N/mm² et des anneaux sur 8 diamètres ({stelle})."),
    "Der gewöhnliche Nagel": "Le clou ordinaire",
    "Die Laschen sind dünner als 9 Durchmesser, darum tragen die Nägel weniger.":
        "[Lasche:Les] sont plus minces que 9 diamètres, les clous portent donc moins.",
    (
        "Die Laschen sind zu dünn für diese Nägel: {ist:.0f} mm, es braucht mindestens {ab:.0f} mm"
        " ({stelle})."):
        (
            "[Lasche:Les] sont trop minces pour ces clous : {ist:.0f} mm, il faut au moins "
            "{ab:.0f} mm ({stelle})."),
    (
        "Die Nägel sind ohne Vorbohrung eingeschlagen, rechtwinklig zur Faser, und haben "
        "mindestens 600 N/mm² Zugfestigkeit ({stelle}). Dass die Stäbe aufeinander drücken, zählt "
        "nicht."):
        (
            "Les clous sont enfoncés sans préperçage, perpendiculairement au fil, et ont une "
            "[Zugfestigkeit:sg] d’au moins 600 N/mm² ({stelle}). Que [Stab:les] s’appuient l’une "
            "contre l’autre ne compte pas."),
    (
        "Stab und Laschen sind vorgebohrt. In den Fugen liegt der volle Schaft, und die Nägel "
        "haben mindestens 600 N/mm² Zugfestigkeit ({stelle}). Dass die Stäbe aufeinander drücken, "
        "zählt nicht."):
        (
            "[Stab:Sg] et [Lasche:pl] sont prépercés. La tige pleine se trouve dans les joints, et"
            " les clous ont une [Zugfestigkeit:sg] d’au moins 600 N/mm² ({stelle}). Que [Stab:les]"
            " s’appuient l’une contre l’autre ne compte pas."),
    "Die kleinsten der SIA 265, aufgerundet auf 5 mm":
        "Les plus petites de la SIA 265, arrondies à 5 mm",
    (
        "Ein Stab in der Länge gestossen, mit zwei Laschen aus Holz, von beiden Seiten genagelt: "
        "für Zug, Druck, Querkraft und Moment"):
        (
            "[Stab:Un] aboutée en longueur, avec deux [Lasche:pl] en [Holz:sg], cloués des deux "
            "côtés : pour traction, compression, [Querkraft:sg] et [Moment:sg]"),
    "Eine Lasche unter 9 Durchmessern Dicke: im Verhältnis weniger":
        "[Lasche:Un] de moins de 9 diamètres d’épaisseur : proportionnellement moins",
    "Glatt": "Lisse",
    "Hebelarm von der Mitte des Stosses zu den Nägeln":
        "[Hebelarm:Sg] du milieu de l’aboutage aux clous",
    "Hält besser: trägt längs der Faser etwas mehr":
        "Tient mieux : porte un peu plus parallèlement au fil",
    "Mit Rillen": "Avec anneaux",
    "So tief reicht der Block, der ausreisst": "Profondeur du bloc qui s’arrache",
    "Zur Verschiebung kommt der Schlupf dazu, etwa 0.5 bis 1 mm ({stelle}).":
        "[Verschiebung:Au] s’ajoute le jeu initial, environ 0.5 à 1 mm ({stelle}).",
    "der Block mit den Nägeln, der ausreisst": "le bloc avec les clous qui s’arrache",
    (
        "die Lasche und mindestens 9 Durchmesser im Stab. Zu lange kommen denen der anderen Seite "
        "zu nahe"):
        (
            "[Lasche:le] et au moins 9 diamètres dans [Stab:le]. Trop longs, ils se rapprochent "
            "trop de ceux de l’autre côté"),
    (
        "die Normalkraft, Zug ist positiv. Auch ein Druck geht ganz über die Nägel, nicht von Stab"
        " zu Stab"):
        (
            "[Normalkraft:le], la traction est positive. Même une compression passe entièrement "
            "par les clous, pas de [Stab:sg] à [Stab:sg]"),
    (
        "dort gelten V, N und M. Bis zu den Nägeln kommt das Moment V · z dazu. Gerechnet ist eine"
        " Seite, die andere ist gleich"):
        (
            "V, N et M y sont définis. Jusqu’aux clous s’ajoute [Moment:le] V · z. Un côté est "
            "calculé, l’autre est identique"),
    "längs der Faser, von Nagel zu Nagel": "parallèlement au fil, de clou à clou",
    (
        "mindestens 9 Nageldurchmesser dick, sonst tragen die Nägel weniger. Unter Zug braucht es "
        "oft mehr: die Nägel ziehen an der Innenseite der Lasche und biegen sie"):
        (
            "au moins 9 diamètres de clou d’épaisseur, sinon les clous portent moins. En traction "
            "il faut souvent davantage : les clous tirent sur la face intérieure [Lasche:du] et le"
            " fléchissent"),
    (
        "mit Rillen trägt ein Nagel ohne Vorbohrung längs der Faser etwas mehr, vorgebohrt etwas "
        "weniger"):
        (
            "avec anneaux, un clou porte un peu plus parallèlement au fil sans préperçage, un peu "
            "moins avec préperçage"),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Laschen aus {lasche} von {t:.0f} mm. Durch "
        "jede Lasche gehen auf jeder Seite des Stosses {n} Rillennägel {nagel}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, entre deux [Lasche:pl] en {lasche} de {t:.0f} mm. À "
            "travers chaque [Lasche:sg] passent {n} clous à anneaux {nagel} de chaque côté de "
            "l’aboutage."),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Laschen aus {lasche} von {t:.0f} mm. Durch "
        "jede Lasche gehen auf jeder Seite des Stosses {n} glatte Nägel {nagel}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, entre deux [Lasche:pl] en {lasche} de {t:.0f} mm. À "
            "travers chaque [Lasche:sg] passent {n} clous lisses {nagel} de chaque côté de "
            "l’aboutage."),
    (
        "auf jeder Seite gleich viele, an denselben Stellen. Reihen und Spalten gelten je Lasche "
        "und je Seite des Stosses"):
        (
            "autant de chaque côté, aux mêmes endroits. Les nombres valent par [Lasche:sg] et par "
            "côté de l’aboutage"),
    "In jeder Richtung zur Faser gleich": "Identique, quel que soit l’angle avec le fil",
    "0, wenn das Datenblatt keinen nennt": "0 si la fiche technique n’en indique pas",
    "Beide Richtungen zusammen": "Les deux sens ensemble",
    "Datenblatt": "Fiche technique",
    "Der Nebenträger drückt nach unten, und der Widerstand dagegen ist null.":
        "[Träger:Le] secondaire appuie vers le bas, et [Widerstand:le] correspondante est nulle.",
    (
        "Der Nebenträger reicht {ist:.0f} mm unter den Hauptträger: dort findet der Schuh keinen "
        "Halt."):
        (
            "[Träger:Le] secondaire descend {ist:.0f} mm plus bas que [Träger:le] principale : le "
            "sabot n’y trouve pas d’appui."),
    "Der Nebenträger zieht am Schuh, und der Schuh hat keinen Widerstand dagegen.":
        (
            "[Träger:Le] secondaire tire sur le sabot, et le sabot n’a pas de [Widerstand:sg] "
            "correspondante."),
    "Der Schuh ist höher als der Nebenträger: höchstens {bis:.0f} mm.":
        "Le sabot est plus haut que [Träger:le] secondaire : au plus {bis:.0f} mm.",
    (
        "Der Schuh ist {h_S:.0f} mm hoch, seine Nägel sitzen {z_u:.0f} bis {z_o:.0f} mm über der "
        "Unterkante des Nebenträgers."):
        (
            "Le sabot a {h_S:.0f} mm de hauteur, ses clous se trouvent de {z_u:.0f} à {z_o:.0f} mm"
            " au-dessus du bas [Träger:du] secondaire."),
    (
        "Der Schuh reicht über {anteil:.0f} % der Höhe: unter zwei Dritteln hält er den "
        "Nebenträger nicht gegen Verdrehen, das braucht dann einen eigenen Halt."):
        (
            "Le sabot couvre {anteil:.0f} % de la hauteur : en dessous de deux tiers, il n’empêche"
            " pas [Träger:le] secondaire de se tordre, il faut alors un maintien séparé."),
    "Der oberste Nagel sitzt über dem Schuh: höchstens {bis:.0f} mm.":
        "Le clou le plus haut est au-dessus du sabot : au plus {bis:.0f} mm.",
    "Der unterste Nagel sitzt über dem obersten.":
        "Le clou le plus bas est au-dessus du plus haut.",
    "Die Querkraft hebt den Nebenträger an, und der Schuh hat keinen Widerstand dagegen.":
        (
            "[Querkraft:Le] soulève [Träger:le] secondaire, et le sabot n’a pas de [Widerstand:sg]"
            " correspondante."),
    "Eine Kraft quer zum Nebenträger.": "Une force transversale [Träger:au] secondaire.",
    (
        "Es gilt, was der Anbieter des Schuhs vorgibt ({stelle}): seine Widerstände schliessen "
        "Blech, Nägel und den Druck auf dem Boden des Schuhs ein."):
        (
            "Les indications du fournisseur du sabot font foi ({stelle}) : ses [Widerstand:pl] "
            "comprennent la [Blech:sg], les clous et la pression sur le fond du sabot."),
    "Höhe des Balkenschuhs, vom Boden aus": "Hauteur [Balkenschuh:du], depuis le fond",
    "Höhe des Schuhs": "Hauteur du sabot",
    "Kennzeichnend": "Caractéristique",
    "Kraft gegen Widerstand": "Force contre [Widerstand:sg]",
    "Nach oben": "Vers le haut",
    "Nach unten": "Vers le bas",
    "Nach oben und längs": "Vers le haut et en long",
    (
        "Nebenträger {b:.0f} × {h:.0f} mm aus {holz}, stirnseitig in einem Balkenschuh an einem "
        "Hauptträger {b_2:.0f} × {h_2:.0f} mm aus {holz_2}. V und N wirken in der Fuge."):
        (
            "[Träger:Sg] secondaire {b:.0f} × {h:.0f} mm en {holz}, dont l’extrémité repose dans "
            "[Balkenschuh:un] contre [Träger:un] principale {b_2:.0f} × {h_2:.0f} mm en {holz_2}. "
            "V et N agissent dans le joint."),
    "Ob Nägel, Hölzer und Einbau so sind, wie es das Datenblatt des Schuhs verlangt.":
        "Si les clous, les [Holz:pl] et la pose sont conformes à la fiche technique du sabot.",
    "Oberster Nagel": "Clou le plus haut",
    "Unterster Nagel": "Clou le plus bas",
    (
        "Produkt, Grösse und Nagelung gehören dazu: voll oder nur zum Teil genagelt macht einen "
        "grossen Unterschied"):
        (
            "le produit, la taille et le clouage en font partie : un clouage complet ou partiel "
            "fait une grande différence"),
    "R_d, mit allen Beiwerten: die App ändert ihn nicht mehr":
        "R_d, avec tous les coefficients : l’application ne le modifie plus",
    (
        "R_k, wie in einer europäischen Bewertung: die App teilt durch 1.7 und rechnet Feuchte und"
        " Dauer ein"):
        (
            "R_k, comme dans une évaluation européenne : l’application divise par 1.7 et tient "
            "compte de l’humidité et de la durée"),
    "Von der Unterkante des Nebenträgers zum obersten Nagel":
        "Du bas [Träger:du] secondaire au clou le plus haut",
    "Von der Unterkante des Nebenträgers zum untersten Nagel":
        "Du bas [Träger:du] secondaire au clou le plus bas",
    "Was der Schuh längs des Nebenträgers hält":
        "Ce que le sabot retient le long [Träger:du] secondaire",
    "Was der Schuh nach oben hält": "Ce que le sabot retient contre le soulèvement",
    "Was der Schuh nach unten trägt": "Ce que le sabot porte vers le bas",
    "Was die Hölzer aneinander drückt": "Ce qui presse les [Holz:pl] l’un contre l’autre",
    "Widerstand gegen Abheben": "[Widerstand:Sg] au soulèvement",
    "Widerstand gegen Zug längs des Nebenträgers":
        "[Widerstand:Sg] à la traction le long [Träger:du] secondaire",
    "Widerstände nach: {quelle}.": "[Widerstand:Pl] selon : {quelle}.",
    "Wie viel vom Widerstand beide Richtungen zusammen brauchen":
        "Part [Widerstand:du] que les deux sens utilisent ensemble",
    "Zu den Widerständen fehlt noch, woher sie kommen: Produkt und Datenblatt.":
        "Il manque encore l’origine des [Widerstand:pl] : produit et fiche technique.",
    "Zug am Schuh [kN]": "Traction sur le sabot [kN]",
    (
        "die Nägel ziehen den Hauptträger nach unten. Je höher der oberste sitzt, desto weniger "
        "reisst das Holz auf"):
        (
            "les clous tirent [Träger:le] principale vers le bas. Plus le clou supérieur est haut,"
            " moins [Holz:le] se fend"),
    (
        "eine Verstärkung gilt für beide Träger. Am Hauptträger braucht es sie, wo die Nägel über "
        "weniger als 70 % seiner Höhe reichen"):
        (
            "un renfort vaut pour les deux [Träger:pl]. [Träger:Le] principale en a besoin lorsque"
            " les clous couvrent moins de 70 % de sa hauteur"),
    (
        "europäische Bewertungen (ETA) nennen R_k, Schweizer Tabellen oft schon R_d. Aus R_k macht"
        " die App den Bemessungswert"):
        (
            "les évaluations européennes (ETA) donnent R_k, les tableaux suisses souvent déjà R_d."
            " À partir de R_k, l’application établit [Bemessungswert:le]"),
    "mindestens zwei Drittel des Nebenträgers, sonst kann er sich im Schuh verdrehen":
        "au moins deux tiers [Träger:du] secondaire, sinon elle peut se tordre dans le sabot",
    (
        "viele Schuhe tragen auch dort etwas. Ohne Angabe bleibt es null, und eine solche Kraft "
        "bleibt offen"):
        (
            "beaucoup de sabots portent aussi un peu dans ces sens. Sans indication, la valeur "
            "reste nulle et une telle force reste ouverte"),
    "Widerstand gegen eine Last nach unten": "[Widerstand:Sg] à [Last:un] vers le bas",
    (
        "er liegt auf dem Boden des Schuhs. Eine Last nach unten drückt ihn hinein, nur eine, die "
        "abhebt, zieht an den Nägeln"):
        (
            "elle repose sur le fond du sabot. [Last:Un] vers le bas l’y presse, les clous ne "
            "tirent que lors d’un soulèvement"),
    (
        "Ein Nebenträger liegt in einem genagelten Blechschuh am Hauptträger: für Querkraft, mit "
        "den Widerständen aus dem Datenblatt"):
        (
            "[Träger:Un] secondaire repose dans un sabot métallique cloué contre [Träger:le] "
            "principale : pour [Querkraft:sg], avec les [Widerstand:pl] de la fiche technique"),
    "Formteil nach Datenblatt": "Ferrure selon fiche technique",
    "Alle Teile zusammen": "Toutes les pièces ensemble",
    "Auf beiden Seiten des oberen Holzes, einander gegenüber":
        "Des deux côtés [Holz:du] supérieur, face à face",
    "Breite des oberen Holzes": "Largeur [Holz:du] supérieur",
    "Breite des unteren Holzes": "Largeur [Holz:du] inférieur",
    "Höhe des oberen Holzes": "Hauteur [Holz:du] supérieur",
    "Höhe des unteren Holzes": "Hauteur [Holz:du] inférieur",
    "Das obere Holz hebt ab, und die Winkel haben keinen Widerstand dagegen.":
        (
            "[Holz:Le] supérieur se soulève, et les [Winkelverbinder:pl] n’ont pas de "
            "[Widerstand:sg] correspondante."),
    "Das obere Holz schiebt längs, und die Winkel haben keinen Widerstand dagegen.":
        (
            "[Holz:Le] supérieur pousse en long, et les [Winkelverbinder:pl] n’ont pas de "
            "[Widerstand:sg] correspondante."),
    "Der oberste Nagel sitzt über dem oberen Holz: höchstens {bis:.0f} mm.":
        "Le clou le plus haut dépasse [Holz:le] supérieur : au plus {bis:.0f} mm.",
    "Die Hölzer neben dem Anschluss.": "Les [Holz:pl] à côté de l’assemblage.",
    "Die Nägel schauen unten aus dem unteren Holz: höchstens {bis:.0f} mm.":
        "Les clous dépassent en bas [Holz:du] inférieur : au plus {bis:.0f} mm.",
    (
        "Ein Holz liegt quer auf einem anderen, mit einem oder zwei Winkeln gehalten: gegen "
        "Abheben und eine Kraft längs, mit den Widerständen aus dem Datenblatt"):
        (
            "[Holz:Un] posé en travers d’un autre, tenu par une ou deux [Winkelverbinder:pl] : "
            "contre le soulèvement et une force en long, avec les [Widerstand:pl] de la fiche "
            "technique"),
    (
        "Ein einzelner Winkel zieht neben der Mitte: das obere Holz darf sich dabei nicht drehen "
        "können."):
        (
            "Une seule [Winkelverbinder:sg] tire à côté du milieu : [Holz:le] supérieur ne doit "
            "pas pouvoir tourner."),
    "Eine Kraft quer zum oberen Holz.": "Une force transversale [Holz:au] supérieur.",
    (
        "Es gilt, was der Anbieter des Winkels vorgibt ({stelle}): seine Widerstände schliessen "
        "Blech und Nägel ein. Drückt das obere Holz nach unten, geht das von Holz zu Holz."):
        (
            "Les indications du fournisseur de l’[Winkelverbinder:sg] font foi ({stelle}) : ses "
            "[Widerstand:pl] comprennent la [Blech:sg] et les clous. Lorsque [Holz:le] supérieur "
            "appuie vers le bas, cela passe de [Holz:sg] à [Holz:sg]."),
    "Je Winkel": "Par [Winkelverbinder:sg]",
    "Längs an den Winkeln [kN]": "En long sur les [Winkelverbinder:pl] [kN]",
    "Nur auf einer Seite des oberen Holzes": "Seulement d’un côté [Holz:du] supérieur",
    "Nägel nach unten": "Clous vers le bas",
    "Ob Nägel, Hölzer und Einbau so sind, wie es das Datenblatt des Winkels verlangt.":
        (
            "Si les clous, les [Holz:pl] et la pose sont conformes à la fiche technique de "
            "l’[Winkelverbinder:sg]."),
    (
        "Oben {b:.0f} × {h:.0f} mm aus {holz}, quer auf {b_2:.0f} × {h_2:.0f} mm aus {holz_2}, "
        "gehalten mit {n} {n:Winkel|Winkeln}. V und N wirken in der Fuge."):
        (
            "En haut {b:.0f} × {h:.0f} mm en {holz}, en travers de {b_2:.0f} × {h_2:.0f} mm en "
            "{holz_2}, tenu par {n} {n:[Winkelverbinder:sg]|[Winkelverbinder:pl]}. V et N agissent"
            " dans le joint."),
    "Oberes Holz": "[Holz:Sg] supérieur",
    "Unteres Holz": "[Holz:Sg] inférieur",
    "das obere Holz": "[Holz:le] supérieur",
    "das untere Holz": "[Holz:le] inférieur",
    "Von der Fuge zwischen den Hölzern zum obersten Nagel":
        "Du joint entre les [Holz:pl] au clou le plus haut",
    "Was ein Winkel gegen Abheben hält":
        "Ce qu’une [Winkelverbinder:sg] retient contre le soulèvement",
    "Was ein Winkel längs des oberen Holzes hält":
        "Ce qu’une [Winkelverbinder:sg] retient le long [Holz:du] supérieur",
    "Widerstand eines Winkels gegen Abheben":
        "[Widerstand:Sg] d’une [Winkelverbinder:sg] au soulèvement",
    "Widerstand eines Winkels längs des oberen Holzes":
        "[Widerstand:Sg] d’une [Winkelverbinder:sg] le long [Holz:du] supérieur",
    "Wie tief die Nägel von oben ins untere Holz reichen":
        "Profondeur à laquelle les clous pénètrent d’en haut dans [Holz:le] inférieur",
    "Winkel­verbinder": "[Winkelverbinder:Pl]",
    "Einer|winkel": "Une",
    "Zwei|winkel": "Deux",
    (
        "einander gegenüber halten sie das Holz in der Mitte. Ein einzelner zieht daneben: dann "
        "muss etwas anderes das Verdrehen halten"):
        (
            "face à face, elles tiennent [Holz:le] au milieu. Une seule tire à côté : autre chose "
            "doit alors empêcher de tourner"),
    (
        "es liegt quer auf dem unteren. Eine Last nach unten geht direkt ins untere Holz, die "
        "Winkel halten nur, was abhebt oder schiebt"):
        (
            "il est posé en travers de l’inférieur. [Last:Un] vers le bas passe directement dans "
            "[Holz:le] inférieur, les [Winkelverbinder:pl] ne retiennent que ce qui soulève ou "
            "pousse"),
    (
        "hebt das Holz ab, ziehen die Nägel beide Hölzer quer zur Faser auseinander. Die "
        "Verstärkung gilt für beide"):
        (
            "si [Holz:le] se soulève, les clous fendent les deux [Holz:pl] perpendiculairement au "
            "fil. Le renfort vaut pour les deux"),
    "nennt das Datenblatt den Wert für ein Paar, gibt man die Hälfte ein":
        "si la fiche technique donne la valeur pour une paire, on saisit la moitié",
    (
        "sie stecken von oben im unteren Holz. Reichen sie über weniger als 70 % seiner Höhe, "
        "braucht es beim Abheben eine Verstärkung"):
        (
            "ils sont plantés d’en haut dans [Holz:le] inférieur. S’ils couvrent moins de 70 % de "
            "sa hauteur, le soulèvement exige un renfort"),
    "was das obere Holz nach unten drückt; negativ, wo es abhebt":
        "ce qui presse [Holz:le] supérieur vers le bas ; négatif lorsqu’il se soulève",
    "was es längs seiner Achse schiebt, in beiden Richtungen gleich":
        "ce qui le pousse le long de son [Achse:sg], identique dans les deux sens",
    "Der Querzug im unteren Holz aus der Kraft längs des oberen.":
        "La [Querzug:sg] dans [Holz:le] inférieur due à la force le long de l’autre.",
    "Schnitt durch das obere Holz": "[Schnitt:Sg] à travers [Holz:le] supérieur",
    (
        "die Fläche ist b mal b_2, ohne Zuschlag für das Holz daneben. Genauer rechnet es das "
        "Trägerauflager"):
        (
            "la surface est b fois b_2, sans supplément pour [Holz:le] à côté. Le type pour "
            "[Auflager:le] [Träger:du] est plus précis"),
    "Auflagerkraft gegen Widerstand": "[Auflagerkraft:Sg] contre [Widerstand:sg]",
    "Bis der Steg ausweicht": "Jusqu’à ce que [Steg:le] se dérobe",
    "Bis der Steg fliesst": "Jusqu’à ce que [Steg:le] se plastifie",
    "Bis zum Ende des Trägers; 0, wo er mit der Platte aufhört":
        "Jusqu’à l’extrémité [Träger:du] ; 0 si elle s’arrête avec la plaque",
    "Breite der Lagerplatte, quer zum Träger":
        "Largeur [Lagerplatte:du], perpendiculairement [Träger:au]",
    "Breite des Betons, quer zum Träger": "Largeur [Beton:du], perpendiculairement [Träger:au]",
    "Breite, auf der der Steg mitträgt, bis zum Ende des Trägers":
        "Largeur sur laquelle [Steg:le] participe, jusqu’à l’extrémité [Träger:du]",
    "Breite, auf der die Platte drückt": "Largeur sur laquelle la plaque appuie",
    "Der Beton ist schmaler als die Lagerplatte: B muss mindestens {ab:.0f} mm sein.":
        "[Beton:Le] est plus étroit que [Lagerplatte:le] : B doit être d’au moins {ab:.0f} mm.",
    "Der Steg, bis er ausweicht": "[Steg:Le], jusqu’à ce qu’elle se dérobe",
    "Der Steg, bis er fliesst": "[Steg:Le], jusqu’à ce qu’elle se plastifie",
    (
        "Der Träger endet hier: sein Flansch hat über dem Auflager keine Längsspannung. Rippen hat"
        " er keine."):
        (
            "[Träger:Le] s’arrête ici : son [Flansch:sg] n’a pas de [Spannung:sg] longitudinale "
            "au-dessus [Auflager:du]. Elle n’a pas de [Steife:pl]."),
    (
        "Der Träger selbst: Biegung, Querkraft und Kippen. Am Auflager muss ihn etwas gegen "
        "Verdrehen halten."):
        (
            "[Träger:Le] elle-même : [Biegung:sg], [Querkraft:sg] et [Kippen:sg]. [Auflager:Au], "
            "quelque chose doit l’empêcher de se tordre."),
    "Dicke der Lagerplatte|stahl": "Épaisseur [Lagerplatte:du]",
    "Die Lagerplatte steht hinten über den Beton vor: d muss mindestens {ab:.0f} mm sein.":
        "[Lagerplatte:Le] dépasse [Beton:du] à l’arrière : d doit être d’au moins {ab:.0f} mm.",
    (
        "Die Querzugkräfte unter der Lagerplatte nehmen Querdruck oder Bewehrung auf, wie 4.2.1.11"
        " es verlangt."):
        (
            "Les forces de fendage sous [Lagerplatte:le] sont reprises par une compression "
            "transversale ou par [Bewehrung:le], comme l’exige 4.2.1.11."),
    "Druck unter der Lagerplatte": "Pression sous [Lagerplatte:le]",
    (
        "Ein Träger liegt mit seinem Ende auf einer Lagerplatte und Mörtel, etwa auf einer Wand: "
        "für die Auflagerkraft"):
        (
            "[Träger:Un] repose par son extrémité sur [Lagerplatte:un] et [Mörtel:sg], par exemple"
            " sur [Wand:un] : pour [Auflagerkraft:le]"),
    "Eine Kraft quer zum Träger.": "Une force perpendiculaire [Träger:au].",
    "Fläche der Lagerplatte": "Aire [Lagerplatte:du]",
    "Höhe des Betons unter der Lagerplatte": "Hauteur [Beton:du] sous [Lagerplatte:le]",
    "Je dicker, desto breiter drückt sie neben dem Steg":
        "Plus elle est épaisse, plus elle appuie largement à côté [Steg:du]",
    "Kraft längs des Trägers": "Force le long [Träger:du]",
    "Kraft längs gegen Reibung": "Force longitudinale contre frottement",
    "Lagerplatte|stahl": "[Lagerplatte:Sg]",
    "Länge der Lagerplatte, längs des Trägers": "Longueur [Lagerplatte:du], le long [Träger:du]",
    "Länge, auf der sie drückt: der Träger verdreht sich und drückt vorn mehr":
        "Longueur sur laquelle elle appuie : [Träger:le] tourne et appuie davantage à l’avant",
    "Längs des Trägers": "Le long [Träger:du]",
    "Längs des Trägers, etwa die Dicke der Wand":
        "Le long [Träger:du], par exemple l’épaisseur [Wand:du]",
    "Ohne Druck gibt es keine Reibung.": "Sans pression, il n’y a pas de frottement.",
    "Quer zum Träger": "Perpendiculairement [Träger:au]",
    "Quer zum Träger, die Platte in der Mitte":
        "Perpendiculairement [Träger:au], la plaque au milieu",
    "Reibbeiwert zwischen Lagerplatte und Mörtel":
        "Coefficient de frottement entre [Lagerplatte:le] et [Mörtel:le]",
    "Reibung unter der Lagerplatte, mit der Auflagerkraft dieser Kombination":
        "Frottement sous [Lagerplatte:le], avec [Auflagerkraft:le] de cette combinaison",
    "So weit neben dem Flansch drückt die Platte allein, elastisch":
        "Jusqu’ici à côté [Flansch:du], la plaque appuie seule, élastique",
    "So weit neben dem Steg drücken Flansch und Platte zusammen, elastisch":
        "Jusqu’ici à côté [Steg:du], [Flansch:le] et la plaque appuient ensemble, élastiques",
    "Steg über dem Auflager": "[Steg:Sg] au-dessus [Auflager:du]",
    "Tiefe des Betons": "Profondeur [Beton:du]",
    "Tiefe des Betons, in dessen Mitte die Platte liegt":
        "Profondeur [Beton:du] au milieu duquel se trouve la plaque",
    "Tiefe des Betons, längs des Trägers": "Profondeur [Beton:du], le long [Träger:du]",
    "Was die Fläche trägt, die unter der Platte drückt":
        "Ce que porte l’aire qui appuie sous la plaque",
    (
        "Wie der Träger an der Lagerplatte hält, etwa mit zwei Nähten. Auch eine Kraft längs muss "
        "dort durch."):
        (
            "Comment [Träger:le] tient sur [Lagerplatte:le], par exemple avec deux [Naht:pl]. Une "
            "force longitudinale doit aussi passer par là."),
    "Wie weit der Träger hinter der Lagerplatte weitergeht":
        "De combien [Träger:le] se prolonge derrière [Lagerplatte:le]",
    "der Steg fliesst": "[Steg:le] se plastifie",
    "der Steg weicht aus": "[Steg:le] se dérobe",
    (
        "die Kraft längs des Trägers. Sie hält nur die Reibung, mit der Auflagerkraft derselben "
        "Kombination"):
        (
            "la force le long [Träger:du]. Seul le frottement la retient, avec [Auflagerkraft:le] "
            "de la même combinaison"),
    (
        "er leitet die Auflagerkraft ein. Reicht er nicht, hilft eine längere Platte oder ein "
        "Träger mit dickerem Steg"):
        (
            "elle introduit [Auflagerkraft:le]. Si elle ne suffit pas, une plaque plus longue ou "
            "[Träger:un] à [Steg:sg] plus épaisse aide"),
    (
        "geht der Träger hinter der Platte weiter, trägt sein Steg mehr: am Ende weicht er früher "
        "aus"):
        (
            "si [Träger:le] se prolonge derrière la plaque, son [Steg:sg] porte davantage : à "
            "l’extrémité, elle se dérobe plus tôt"),
    "je Kombination die Bemessungswerte am Auflager":
        "par combinaison, les [Bemessungswert:pl] [Auflager:au]",
    (
        "neben dem Steg biegen sich Flansch und Platte weg: je dicker die Platte, desto breiter "
        "drückt sie"):
        (
            "à côté [Steg:du], [Flansch:le] et la plaque se dérobent : plus la plaque est épaisse,"
            " plus elle appuie largement"),
    (
        "{traeger} auf einer Lagerplatte {l_p:.0f} × {b_p:.0f} × {t:.0f} mm, auf {t_m:.0f} mm "
        "Mörtel. V ist die Auflagerkraft, nach unten positiv; N wirkt längs des Trägers."):
        (
            "{traeger} sur [Lagerplatte:un] {l_p:.0f} × {b_p:.0f} × {t:.0f} mm, sur {t_m:.0f} mm "
            "[Mörtel:de]. V est [Auflagerkraft:le], positive vers le bas ; N agit le long "
            "[Träger:du]."),
    "Abstand der Lagerplatte vom vorderen Rand des Betons":
        "Distance entre [Lagerplatte:le] et [Rand:le] avant [Beton:du]",
    "Am Ende des Trägers gilt ein Teil: halb am Rand, ganz ab seiner halben Höhe":
        (
            "À l’extrémité [Träger:du], une part vaut : la moitié [Rand:au], tout à partir de la "
            "moitié de sa hauteur"),
    (
        "Der Beton selbst: die Last neben der Mitte der Wand, die Bewehrung gegen den Querzug und "
        "das Abplatzen der Kante vor der Platte."):
        (
            "[Beton:Le] lui-même : [Last:le] à côté du milieu [Wand:du], [Bewehrung:le] contre le "
            "fendage et l’éclatement [Rand:du] devant la plaque."),
    "Der Träger hebt ab: das braucht Anker im Beton, und die sind hier nicht geprüft.":
        (
            "[Träger:Le] se soulève : il faut des [Ankerschraube:pl] dans [Beton:le], et ils ne "
            "sont pas vérifiés ici."),
    "Randabstand": "Distance [Rand:au]",
    "Vom vorderen Rand des Betons bis zur Platte": "[Rand:Du] avant [Beton:du] jusqu’à la plaque",
    (
        "der Träger verdreht sich und drückt vorn mehr als hinten. Gerechnet ist mit den vorderen "
        "zwei Dritteln"):
        (
            "[Träger:le] tourne et appuie davantage à l’avant qu’à l’arrière. On compte avec les "
            "deux tiers avant"),
    "die Auflagerkraft, nach unten positiv. Hebt der Träger ab, braucht es Anker im Beton":
        (
            "[Auflagerkraft:le], positive vers le bas. Si [Träger:le] se soulève, il faut des "
            "[Ankerschraube:pl] dans [Beton:le]"),
    (
        "liegt die Platte nahe an der Kante, trägt der Beton unter ihr kaum mehr als f_cd, und die"
        " Kante kann abplatzen"):
        (
            "si la plaque est proche [Rand:du], [Beton:le] dessous ne porte guère plus que f_cd, "
            "et [Rand:le] peut éclater"),
    (
        "liegt die Platte quer zum Träger nicht in der Mitte, zählt für B der doppelte Abstand von"
        " ihrer Achse zum näheren Rand"):
        (
            "si la plaque n’est pas au milieu perpendiculairement [Träger:au], B vaut deux fois la"
            " distance de son [Achse:sg] [Rand:au] le plus proche"),
    "ein I-Profil, ohne Rippen über dem Auflager":
        "un [Profil:sg] en I, sans [Steife:pl] au-dessus [Auflager:du]",
    "Abstand der Last": "Distance [Last:du]",
    "Abstand der Last von der Stütze": "Distance entre [Last:le] et [Stütze:le]",
    "Auskragung": "Saillie",
    "Bis zu diesen Stäben, nicht bis zu den Bügeln":
        "Jusqu’à ces [Stab:pl], pas jusqu’aux [Bügel:pl]",
    "Breite der Konsole": "Largeur [Konsole:du]",
    "Breite der Lagerplatte, quer zur Konsole":
        "Largeur [Lagerplatte:du], perpendiculairement [Konsole:au]",
    (
        "Das Abplatzen der Ecke vor der Lagerplatte, und wo die Stäbe abgebogen sind, der Beton in"
        " der Biegung."):
        (
            "L’éclatement du coin devant [Lagerplatte:le] et, là où [Stab:les] sont pliées, "
            "[Beton:le] à l’intérieur du pli."),
    "Das Zugband liegt oben und hat mässigen Verbund.":
        "[Zugband:Le] est en haut et a une [Verbund:sg] moyenne.",
    "Das Zugband liegt zu tief: die Konsole muss höher sein, oder die Überdeckung kleiner.":
        (
            "[Zugband:Le] est trop bas : [Konsole:le] doit être plus haute, ou l’enrobage plus "
            "petit."),
    "Dicke der Stütze": "Épaisseur [Stütze:du]",
    "Dicke der Stütze, in der Richtung der Konsole":
        "Épaisseur [Stütze:du], dans la direction [Konsole:du]",
    "Die Konsole ist schmaler als die Lagerplatte: b muss mindestens {ab:.0f} mm sein.":
        (
            "[Konsole:Le] est plus étroite que [Lagerplatte:le] : b doit être d’au moins {ab:.0f} "
            "mm."),
    "Die Lagerplatte reicht in die Stütze: a_c muss mindestens {ab:.0f} mm sein.":
        "[Lagerplatte:Le] entre dans [Stütze:le] : a_c doit être d’au moins {ab:.0f} mm.",
    "Die Lagerplatte steht vorn über die Konsole vor: l_K muss mindestens {ab:.0f} mm sein.":
        "[Lagerplatte:Le] dépasse l’avant [Konsole:du] : l_K doit être d’au moins {ab:.0f} mm.",
    "Die Last geht in einer schrägen Strebe nach unten in die Stütze, oben hält sie das Zugband.":
        (
            "[Last:Le] descend dans [Stütze:le] par une [Druckstrebe:sg] inclinée ; en haut, "
            "[Zugband:le] la retient."),
    "Die Rissbreite. Wie die Last auf die Lagerplatte kommt, und eine Kraft quer zur Konsole.":
        (
            "[Rissbreite:Le]. Comment [Last:le] arrive sur [Lagerplatte:le], et une force "
            "perpendiculaire [Konsole:au]."),
    (
        "Die Strebe liegt flacher als 45°: das ist ein Kragarm, mit Biegung und Querkraft zu "
        "rechnen."):
        (
            "[Druckstrebe:Le] est plus plate que 45° : c’est [Kragarm:un], à calculer à "
            "[Biegung:le] et à l’[Querkraft:sg]."),
    "Die Stäbe des Zugbands haben nebeneinander keinen Platz: b muss mehr als {ab:.0f} mm sein.":
        "[Stab:Les] [Zugband:du] n’ont pas la place côte à côte : b doit dépasser {ab:.0f} mm.",
    (
        "Die Stäbe des Zugbands liegen dicht: zwischen ihnen sind {ist:.0f} mm frei, es sollen "
        "mindestens {ab:.0f} mm sein ({stelle})."):
        (
            "[Stab:Les] [Zugband:du] sont serrées : il y a {ist:.0f} mm de libre entre elles, il "
            "en faudrait au moins {ab:.0f} mm ({stelle})."),
    "Die Stäbe stehen hinten aus der Stütze: l_S darf höchstens {bis:.0f} mm sein.":
        "[Stab:Les] ressortent à l’arrière [Stütze:du] : l_S doit être d’au plus {bis:.0f} mm.",
    "Die Stütze ist mindestens so breit": "[Stütze:Le] est au moins aussi large",
    (
        "Die Stütze: ihr Moment aus der Last neben ihrer Achse, die Umlenkung des Zugbands in ihr "
        "und ihre Bügel."):
        (
            "[Stütze:Le] : son [Moment:sg] dû à [Last:le] à côté de son [Achse:sg], la déviation "
            "[Zugband:du] à l’intérieur et ses [Bügel:pl]."),
    (
        "Die liegenden Bügel, welche die Strebe zusammenhalten: üblich ist zusammen mindestens ein"
        " Viertel des Zugbands, über die Höhe unter ihm verteilt."):
        (
            "Les [Bügel:pl] horizontaux qui maintiennent [Druckstrebe:le] : l’usage est un total "
            "d’au moins un quart [Zugband:du], réparti sur la hauteur en dessous."),
    "Druck gegen Widerstand der Strebe": "Compression contre [Widerstand:sg] [Druckstrebe:du]",
    "Druck in der Strebe": "Compression dans [Druckstrebe:le]",
    "Durchmesser der Stäbe des Zugbands": "Diamètre [Stab:des] [Zugband:du]",
    (
        "Eine Konsole {l_K:.0f} mm vor der Stütze, {h:.0f} mm hoch und {b:.0f} mm breit. V ist die"
        " Last auf der Lagerplatte, nach unten positiv; N wirkt waagrecht an der Oberfläche der "
        "Konsole."):
        (
            "[Konsole:Un] en saillie de {l_K:.0f} mm devant [Stütze:le], haute de {h:.0f} mm et "
            "large de {b:.0f} mm. V est [Last:le] sur [Lagerplatte:le], positive vers le bas ; N "
            "agit horizontalement à la surface [Konsole:du]."),
    "Eine Kraft längs ohne Last ist hier nicht geprüft.":
        "Une force longitudinale sans [Last:sg] n’est pas vérifiée ici.",
    "Gleich hoch wie an der Stütze, wo sie unten nicht abgeschrägt ist":
        "Aussi haute qu’à côté [Stütze:du] si le dessous n’est pas biseauté",
    "Hebelarm der Last bis zur Mitte dieses Drucks":
        "[Hebelarm:Sg] [Last:du] jusqu’au milieu de cette pression",
    "Höhe an der Stütze": "Hauteur contre [Stütze:le]",
    "Höhe der Konsole an der Stütze": "Hauteur [Konsole:du] contre [Stütze:le]",
    "Höhe der Konsole vorn": "Hauteur [Konsole:du] à l’avant",
    "Höhe vom Zugband bis unten": "Hauteur entre [Zugband:le] et le bas",
    "Höhe vorn": "Hauteur à l’avant",
    "Ihre Breite: im Knoten breitet sie sich 1 : 2 aus":
        "Sa largeur : dans [Knoten:le], elle s’étale à 1 : 2",
    "In der Richtung der Konsole": "Dans la direction [Konsole:du]",
    "In einer Lage; eine liegende Schlaufe zählt als zwei":
        "En une nappe ; une boucle horizontale compte pour deux",
    "Lagerplatte": "[Lagerplatte:Sg]",
    "Last gegen Widerstand": "[Last:Sg] contre [Widerstand:sg]",
    "Last und Lagerplatte": "[Last:Sg] et [Lagerplatte:sg]",
    "Länge der Lagerplatte, in der Richtung der Konsole":
        "Longueur [Lagerplatte:du], dans la direction [Konsole:du]",
    "Länge der Stäbe in der Stütze": "Longueur [Stab:des] dans [Stütze:le]",
    "Länge in der Stütze": "Longueur dans [Stütze:le]",
    "N zählt in beiden Richtungen als Zug von der Stütze weg.":
        "N compte dans les deux sens comme une traction qui s’éloigne [Stütze:du].",
    "Quer zur Konsole": "Perpendiculairement [Konsole:au]",
    "Querschnitt des Zugbands": "Aire [Zugband:du]",
    "Schräge Strebe": "[Druckstrebe:Sg] inclinée",
    "So breit drückt die Strebe unten in die Stütze":
        "Largeur sur laquelle [Druckstrebe:le] appuie en bas dans [Stütze:le]",
    "Stahlspannung im Zugband": "[Spannung:Sg] de l’acier dans [Zugband:le]",
    "Stäbe des Zugbands": "[Stab:Pl] [Zugband:du]",
    "Verankerung des Zugbands": "[Verankerung:Sg] [Zugband:du]",
    "Vom inneren Rand der Lagerplatte bis zum Ende der Stäbe":
        "Du [Rand:sg] intérieur [Lagerplatte:du] au bout [Stab:des]",
    "Von der Stütze bis zur Mitte der Lagerplatte": "[Stütze:Du] au milieu [Lagerplatte:du]",
    "Vorn": "À l’avant",
    "Vorn ist die Konsole höher als an der Stütze: h_v darf höchstens {bis:.0f} mm sein.":
        (
            "[Konsole:Le] est plus haute à l’avant que contre [Stütze:le] : h_v doit être d’au "
            "plus {bis:.0f} mm."),
    (
        "Vorn ist die Konsole weniger als halb so hoch wie an der Stütze: die Strebe könnte unter "
        "der Lagerplatte unten austreten."):
        (
            "À l’avant, [Konsole:le] a moins de la moitié de sa hauteur contre [Stütze:le] : "
            "[Druckstrebe:le] pourrait sortir en bas sous [Lagerplatte:le]."),
    "Waagrecht ab der Konsole, ohne das abgebogene Stück":
        "À l’horizontale depuis [Konsole:le], sans la partie pliée",
    "Was die Strebe trägt": "Ce que porte [Druckstrebe:le]",
    "Was die Stäbe halten": "Ce que retiennent [Stab:les]",
    "Wie weit die Konsole vor die Stütze steht":
        "De combien [Konsole:le] dépasse devant [Stütze:le]",
    "Winkel der Strebe gegen die Waagrechte": "Inclinaison [Druckstrebe:du] sur l’horizontale",
    "Zug im Zugband, dazu die Kraft längs":
        "Traction dans [Zugband:le], plus la force longitudinale",
    "Zug im Zugband, wie dort hergeleitet": "Traction dans [Zugband:le], comme établie là",
    "Zugband": "[Zugband:Sg]",
    (
        "bis zur Mitte der Lagerplatte. Verdreht sich der Träger darauf, steht die Last weiter "
        "vorn: dann den grösseren Abstand eingeben"):
        (
            "jusqu’au milieu [Lagerplatte:du]. Si [Träger:le] tourne dessus, [Last:le] est plus en"
            " avant : saisir alors la plus grande distance"),
    "darunter braucht es liegende Bügel, zusammen etwa ein Viertel des Zugbands":
        "en dessous, il faut des [Bügel:pl] horizontaux, au total environ un quart [Zugband:du]",
    (
        "die Kraft waagrecht, aus Reibung am Lager, Temperatur und Schwinden. Wo man sie nicht "
        "kennt, rechnet man oft mit einem Fünftel der Last"):
        (
            "la force horizontale, due au frottement [Lager:au], à la température et au "
            "[Schwinden:sg]. Si on ne la connaît pas, on prend souvent un cinquième [Last:du]"),
    "die Last, nach unten positiv": "[Last:le], positive vers le bas",
    (
        "die Länge zählt ab der Konsole. Geht das Zugband auf der anderen Seite weiter, die ganze "
        "Dicke der Stütze eingeben"):
        (
            "la longueur compte depuis [Konsole:le]. Si [Zugband:le] continue de l’autre côté, "
            "saisir toute l’épaisseur [Stütze:du]"),
    "in der Konsole": "dans [Konsole:le]",
    "in der Stütze": "dans [Stütze:le]",
    "je Kombination die Bemessungswerte auf der Lagerplatte":
        "par combinaison, les [Bemessungswert:pl] sur [Lagerplatte:le]",
    "je höher, desto steiler die Strebe und desto kleiner der Zug oben":
        (
            "plus elle est haute, plus [Druckstrebe:le] est raide et plus la traction en haut est "
            "faible"),
    (
        "mit Haken sind sie auf beiden Seiten abgebogen. Eine liegende Schlaufe biegt auch ab und "
        "zählt wie ein Haken"):
        (
            "avec crochets, elles sont pliées des deux côtés. Une boucle horizontale est pliée "
            "aussi et compte comme un crochet"),
    "oben in einer Lage. Eine liegende Schlaufe zählt als zwei Stäbe":
        "en haut, en une nappe. Une boucle horizontale compte pour deux [Stab:pl]",
    "unten darf sie abgeschrägt sein; vorn bleibt sie mindestens halb so hoch":
        "le dessous peut être biseauté ; à l’avant, elle garde au moins la moitié de sa hauteur",
    "wie lang und breit das Lager drückt, etwa ein Elastomer":
        "sur quelle longueur et quelle largeur [Lager:le] appuie, par exemple un élastomère",
    "Festigkeit der Strebe: Bewehrung quert sie schief":
        "[Druckfestigkeit:Sg] dans [Druckstrebe:le] : une [Bewehrung:sg] la traverse en biais",
    "Überdeckung des Zugbands, oben, zur Seite und vorn":
        "[Betonüberdeckung:Sg] [Zugband:du], en haut, sur le côté et à l’avant",
    (
        "Eine kurze Konsole an einer Stütze, mit einer Last auf einer Lagerplatte: eine schräge "
        "Strebe und oben ein Zugband"):
        (
            "[Konsole:Un] sur [Stütze:un], avec [Last:un] sur [Lagerplatte:un] : une "
            "[Druckstrebe:sg] inclinée et, en haut, [Zugband:un]"),
    (
        "eine Konsole ist kurz, wo die Last näher an der Stütze steht, als die Konsole hoch ist. "
        "Sonst ist sie ein Kragarm"):
        (
            "on parle de [Konsole:sg] si [Last:le] est plus près [Stütze:du] que ne l’est la "
            "hauteur de l’élément. Sinon, c’est [Kragarm:un]"),
    "Kurz": "Limite",
    "Druck an der Lagerplatte": "Pression contre [Lagerplatte:le]",
    "Was der Beton an der Lagerplatte trägt": "Ce que porte [Beton:le] contre [Lagerplatte:le]",
    "So hoch drückt sie am anderen Ende waagrecht":
        "Hauteur sur laquelle elle appuie horizontalement à l’autre bout",
    "Dicke der Strebe an der Lagerplatte, das Zugband in der Mitte des Knotens":
        (
            "Épaisseur [Druckstrebe:du] contre [Lagerplatte:le], avec [Zugband:le] au milieu "
            "[Knoten:du]"),
    "Festigkeit an der Lagerplatte: das Zugband quert den Druck rechtwinklig":
        (
            "[Druckfestigkeit:Sg] contre [Lagerplatte:le] : [Zugband:le] traverse la compression "
            "perpendiculairement"),
    "Die Last hebt ab: das ist hier nicht geprüft.":
        "[Last:Le] se soulève : cela n’est pas vérifié ici.",
    "Zu niedrig oder zu schmal: die Strebe findet kein Gleichgewicht.":
        "Trop bas ou trop étroit : [Druckstrebe:le] ne trouve pas d’[Gleichgewicht:sg].",
    "Abstand des Lagers": "Distance [Lager:du]",
    "Achse zu Achse": "D’[Achse:sg] en [Achse:sg]",
    "Aufhängebewehrung": "[Bewehrung:Sg] de suspension",
    "Aufhängung": "Suspension",
    "Auflagerkraft gegen Widerstand der Bügel":
        "[Auflagerkraft:Sg] contre [Widerstand:sg] [Bügel:des]",
    "Beton an Beton: Fugen, Anschlüsse, Konsolen und Auflager":
        "[Beton:Sg] contre [Beton:sg] : joints, raccords, [Konsole:pl] et [Auflager:pl]",
    "Bis zu seiner Achse; so nahe wie möglich": "Jusqu’à son [Achse:sg] ; aussi près que possible",
    "Breite des Trägers und der Nase": "Largeur [Träger:du] et du nez",
    "Bügel der Aufhängung": "[Bügel:Pl] de la suspension",
    "Das Zugband endet in der Aufhängung: l_S muss mehr als {ab:.0f} mm sein.":
        "[Zugband:Le] s’arrête dans la suspension : l_S doit dépasser {ab:.0f} mm.",
    "Das Zugband hat mässigen Verbund, die Stäbe unten im Träger guten.":
        "[Zugband:Le] a une [Verbund:sg] moyenne, [Stab:les] en bas [Träger:du] une bonne.",
    "Das Zugband liegt zu hoch: die Nase muss höher sein, oder die Überdeckung kleiner.":
        (
            "[Zugband:Le] est trop haut : le nez doit être plus haut, ou l’[Betonüberdeckung:sg] "
            "plus petit."),
    "Dazu": "En plus",
    (
        "Der Träger hinter der Aufhängung: Biegung und Querkraft, und ob seine Bügel eine Strebe "
        "unter 45° erlauben."):
        (
            "[Träger:Le] derrière la suspension : [Biegung:sg] et [Querkraft:sg], et si ses "
            "[Bügel:pl] permettent [Druckstrebe:un] à 45°."),
    "Der Träger ist schmaler als die Lagerplatte: b muss mindestens {ab:.0f} mm sein.":
        "[Träger:Le] est plus étroite que [Lagerplatte:le] : b doit être d’au moins {ab:.0f} mm.",
    "Der erste Bügel hat zu wenig Überdeckung: e_1 muss mindestens {ab:.0f} mm sein.":
        (
            "Le premier [Bügel:sg] a trop peu d’[Betonüberdeckung:sg] : e_1 doit être d’au moins "
            "{ab:.0f} mm."),
    (
        "Die Auflagerkraft geht in einer schrägen Strebe nach oben zur Aufhängung, unten in der "
        "Nase hält sie das Zugband."):
        (
            "[Auflagerkraft:Le] monte vers la suspension par une [Druckstrebe:sg] inclinée ; en "
            "bas du nez, [Zugband:le] la retient."),
    (
        "Die Bügel der Aufhängung tragen die ganze Auflagerkraft; hinter ihnen steht die Strebe im"
        " Träger unter 45°."):
        (
            "Les [Bügel:pl] de la suspension portent toute [Auflagerkraft:le] ; derrière eux, "
            "[Druckstrebe:le] dans [Träger:le] est à 45°."),
    "Die Bügel haben hintereinander keinen Platz: s_h muss mehr als {ab:.0f} mm sein.":
        (
            "Les [Bügel:pl] n’ont pas la place l’un derrière l’autre : s_h doit dépasser {ab:.0f} "
            "mm."),
    "Die Lagerplatte steht über das Ende der Nase vor: l_N muss mindestens {ab:.0f} mm sein.":
        "[Lagerplatte:Le] dépasse le bout du nez : l_N doit être d’au moins {ab:.0f} mm.",
    "Die Nase ist so hoch wie der Träger: h muss unter {bis:.0f} mm sein.":
        "Le nez est aussi haut que [Träger:le] : h doit être inférieur à {bis:.0f} mm.",
    (
        "Die liegenden Bügel in der Nase, welche die Strebe zusammenhalten: üblich ist zusammen "
        "mindestens ein Viertel des Zugbands."):
        (
            "Les [Bügel:pl] horizontaux dans le nez qui maintiennent [Druckstrebe:le] : l’usage "
            "est un total d’au moins un quart [Zugband:du]."),
    "Durchmesser der Bügel": "Diamètre [Bügel:des]",
    "Durchmesser der Stäbe unten im Träger": "Diamètre [Stab:des] en bas [Träger:du]",
    (
        "Ein Träger liegt mit einer Nase auf, mit weniger Höhe als er selbst hat: Bügel hängen die"
        " Auflagerkraft dahinter auf"):
        (
            "[Träger:Un] repose par un nez moins haut qu’elle : derrière, des [Bügel:pl] "
            "suspendent [Auflagerkraft:le]"),
    (
        "Ein Träger von {h_T:.0f} mm Höhe liegt mit einer Nase auf, {h:.0f} mm hoch und {l:.0f} mm"
        " lang. V ist die Auflagerkraft, positiv, wenn er aufliegt; N wirkt waagrecht am Lager."):
        (
            "[Träger:Un] haute de {h_T:.0f} mm repose par un nez, haut de {h:.0f} mm et long de "
            "{l:.0f} mm. V est [Auflagerkraft:le], positive si elle appuie ; N agit "
            "horizontalement [Lager:au]."),
    "Erster Bügel": "Premier [Bügel:sg]",
    "Hebelarm der Auflagerkraft bis zur Mitte der Aufhängung":
        "[Hebelarm:Sg] [Auflagerkraft:du] jusqu’au milieu de la suspension",
    "Höhe der Nase": "Hauteur du nez",
    "Höhe vom Zugband bis zur Oberfläche": "Hauteur entre [Zugband:le] et la surface",
    "Im Träger": "Dans [Träger:le]",
    "Jeder mit zwei Schenkeln, um die Stäbe oben und unten":
        "Chacun à deux branches, autour [Stab:des] en haut et en bas",
    "Lager und Lagerplatte": "[Lager:Sg] et [Lagerplatte:sg]",
    "Länge der Nase": "Longueur du nez",
    "Länge im Träger": "Longueur dans [Träger:le]",
    "N zählt in beiden Richtungen als Zug an der Nase.":
        "N compte dans les deux sens comme une traction sur le nez.",
    "Nase": "Nez",
    "Querschnitt der Bügel, je zwei Schenkel": "Aire [Bügel:des], deux branches chacun",
    "Querschnitt der Stäbe unten": "Aire [Stab:des] du bas",
    "Schnitt durch die Aufhängung": "[Schnitt:Sg] dans la suspension",
    "Stahlspannung in den Stäben unten": "[Spannung:Sg] de l’acier dans [Stab:les] du bas",
    "Stäbe unten": "[Stab:Pl] du bas",
    "Stäbe unten im Träger": "[Stab:Pl] en bas [Träger:du]",
    "Stäbe unten im Träger, bis zur Stirne": "[Stab:Pl] en bas [Träger:du], jusqu’à son extrémité",
    "Träger und Nase": "[Träger:Sg] et nez",
    "Unten, zur Seite und an den Enden, auch bei den Stäben unten im Träger":
        "En bas, sur le côté et aux bouts, aussi pour [Stab:les] en bas [Träger:du]",
    "Verankerung der Stäbe unten": "[Verankerung:Sg] [Stab:des] du bas",
    "Von der Stirne bis hinter die Aufhängung": "De l’extrémité jusque derrière la suspension",
    "Was die Bügel aufhängen": "Ce que suspendent les [Bügel:pl]",
    "Was hinter der Aufhängung bleibt": "Ce qui reste derrière la suspension",
    "Welche": "Lesquelles",
    "Wie die Bügel oben und unten verankert sind: sie umfassen dort Stäbe.":
        "Comment les [Bügel:pl] sont ancrés en haut et en bas : ils y entourent des [Stab:pl].",
    "Zug in den Stäben unten, die Strebe im Träger unter 45°":
        "Traction dans [Stab:les] du bas, avec [Druckstrebe:le] dans [Träger:le] à 45°",
    "Zugband der Nase": "[Zugband:Sg] du nez",
    "bis zur Stirne ist wenig Platz: meist brauchen sie Haken oder liegende Schlaufen":
        (
            "il y a peu de place jusqu’à l’extrémité : il faut le plus souvent des crochets ou des"
            " boucles horizontales"),
    "die Auflagerkraft, positiv, wenn der Träger aufliegt":
        "[Auflagerkraft:le], positive si [Träger:le] appuie",
    "die Bügel für die Querkraft des Trägers sind andere; sie beginnen dahinter":
        (
            "les [Bügel:pl] pour l’[Querkraft:sg] [Träger:du] sont d’autres ; ils commencent "
            "derrière"),
    "hinter dem Lager müssen die Stäbe noch Platz haben, um ihre Kraft abzugeben":
        "au-delà [Lager:du], [Stab:les] doivent encore avoir la place de transmettre leur force",
    "im Träger": "dans [Träger:le]",
    "in der Nase": "dans le nez",
    "in der Nase braucht es dazu liegende Bügel, zusammen etwa ein Viertel des Zugbands":
        (
            "dans le nez, il faut en plus des [Bügel:pl] horizontaux, au total environ un quart "
            "[Zugband:du]"),
    "je Kombination die Bemessungswerte am Lager":
        "par combinaison, les [Bemessungswert:pl] [Lager:au]",
    "sie gehen gerade weiter und müssen hinter den Bügeln noch lang genug sein":
        (
            "elles continuent tout droit et doivent être encore assez longues derrière les "
            "[Bügel:pl]"),
    (
        "so klein wie möglich: er dreht an der Nase. Verschiebt sich das Lager oder verdreht sich "
        "der Träger, den grösseren Abstand eingeben"):
        (
            "aussi petite que possible : elle fait tourner le nez. Si [Lager:le] se déplace ou si "
            "[Träger:le] tourne, saisir la plus grande distance"),
    "unten in der Nase, in einer Lage. Eine liegende Schlaufe zählt als zwei Stäbe":
        "en bas du nez, en une nappe. Une boucle horizontale compte pour deux [Stab:pl]",
    "{n} Stäbe ⌀{D:.0f} haben nebeneinander keinen Platz: b muss mehr als {ab:.0f} mm sein.":
        "{n} [Stab:pl] ⌀{D:.0f} n’ont pas la place côte à côte : b doit dépasser {ab:.0f} mm.",
    (
        "{n} Stäbe ⌀{D:.0f} liegen dicht: zwischen ihnen sind {ist:.0f} mm frei, es sollen "
        "mindestens {ab:.0f} mm sein ({stelle})."):
        (
            "{n} [Stab:pl] ⌀{D:.0f} sont serrées : il y a {ist:.0f} mm de libre entre elles, il en"
            " faudrait au moins {ab:.0f} mm ({stelle})."),
    "Überdeckung aller Stäbe": "[Betonüberdeckung:Sg] de toutes [Stab:les]",
    "Ab der Ausklinkung, unter den Bügeln durch":
        "Depuis [Ausklinkung:le], en passant sous les [Bügel:pl]",
    "Abstand des Lagers von der Ausklinkung": "Distance entre [Lager:le] et [Ausklinkung:le]",
    "Abstand des ersten Bügels von der Ausklinkung":
        "Distance entre le premier [Bügel:sg] et [Ausklinkung:le]",
    (
        "Das Abplatzen der Ecke hinter der Lagerplatte, das Lager selbst und eine Kraft quer zum "
        "Träger."):
        (
            "L’éclatement du coin derrière [Lagerplatte:le], [Lager:le] lui-même et une force "
            "perpendiculaire [Träger:au]."),
    "Die Lagerplatte reicht in die Ausklinkung: a_c muss mindestens {ab:.0f} mm sein.":
        "[Lagerplatte:Le] dépasse [Ausklinkung:le] : a_c doit être d’au moins {ab:.0f} mm.",
    (
        "Die Rissbreite in der Ecke der Ausklinkung. Schräge Stäbe dort helfen, zählen hier aber "
        "nicht."):
        (
            "[Rissbreite:Le] dans le coin [Ausklinkung:du]. Des [Stab:pl] inclinées y aident, mais"
            " ne comptent pas ici."),
    "Höhe des Trägers hinter der Ausklinkung": "Hauteur [Träger:du] derrière [Ausklinkung:le]",
    "Länge der Stäbe im Träger, ab der Ausklinkung":
        "Longueur [Stab:des] dans [Träger:le], depuis [Ausklinkung:le]",
    "Nur die, welche bis zur Ausklinkung reichen":
        "Seulement celles qui vont jusqu’à [Ausklinkung:le]",
    "Von der Ausklinkung bis zum Ende des Trägers": "[Ausklinkung:Du] au bout [Träger:du]",
    "Von der Ausklinkung bis zur Mitte der Aufhängung":
        "[Ausklinkung:Du] au milieu de la suspension",
    "Von der Ausklinkung bis zur Mitte der Lagerplatte":
        "[Ausklinkung:Du] au milieu [Lagerplatte:du]",
    "Was über der Ausklinkung bleibt": "Ce qui reste au-dessus [Ausklinkung:du]",
    (
        "dicht an der Ausklinkung und dicht beieinander: liegt ihre Mitte weiter hinten, wächst "
        "der Zug in der Nase"):
        (
            "tout près [Ausklinkung:du] et serrés : si leur milieu est plus en arrière, la "
            "traction dans le nez augmente"),
    "die Stäbe unten im Träger, die bis zur Ausklinkung reichen":
        "[Stab:les] en bas [Träger:du] qui vont jusqu’à [Ausklinkung:le]",
    (
        "gleich hinter der Ausklinkung tragen sie die ganze Auflagerkraft vom unteren Rand des "
        "Trägers nach oben"):
        (
            "juste derrière [Ausklinkung:le], ils portent toute [Auflagerkraft:le] entre le haut "
            "et le bas [Träger:du]"),
    (
        "was am Ende über der Ausklinkung vom Träger bleibt. Je höher sie ist, desto kleiner der "
        "Zug in ihr"):
        (
            "ce qui reste [Träger:du] à son bout, au-dessus [Ausklinkung:du]. Plus il est haut, "
            "plus la traction y est faible"),
    "Abstand der Bügel": "Entraxe [Bügel:des]",
    "Abstand der Bügel unter sich": "Entraxe [Bügel:des] entre eux",
    "Abstand der Bolzen nebeneinander": "Distance entre goujons côte à côte",
    "Abstand der Querkraft": "Distance [Querkraft:du]",
    "Abstand der Querkraft von der Platte": "Distance entre [Querkraft:le] et [Ankerplatte:le]",
    "Abstand der zwei Reihen": "Distance entre les deux rangées",
    "Alle Bolzen teilen sich die Querkraft gleich; Reibung zählt nicht.":
        "Tous les goujons se partagent également [Querkraft:le] ; le frottement ne compte pas.",
    "Am Blech, auf der Seite, auf der die Bolzen mehr ziehen.":
        "Contre [Blech:le], du côté où les goujons tirent le plus.",
    "Am Ende des Blechs, auf der gedrückten Seite.": "Au bout [Blech:du], du côté comprimé.",
    "am Kopf eines Bolzens": "à la tête d’un goujon",
    "Ansicht von vorn": "Élévation de face",
    (
        "Auf der einen Seite ziehen die Bolzen, auf der anderen drückt die Platte am Ende des "
        "Blechs mit f_cd auf den Beton."):
        (
            "D’un côté les goujons tirent ; de l’autre, [Ankerplatte:le] appuie sur [Beton:le] "
            "avec f_cd au bout [Blech:du]."),
    "Ausbruch des Betons": "Arrachement [Beton:du]",
    "Ausbruch nach hinten": "Arrachement vers l’arrière",
    "Aus dem Datenblatt": "D’après la fiche technique",
    "Beides zusammen gegen eins": "Les deux ensemble contre un",
    "Beide zusammen, als Teil der Last, die der Beton trägt":
        "Les deux ensemble, en part [Last:du] que [Beton:le] supporte",
    "Beiwert für dünnen Beton": "Coefficient pour [Beton:un] mince",
    "Beiwert für einen nahen Rand": "Coefficient pour [Rand:un] proche",
    "Beiwert für einen zweiten nahen Rand": "Coefficient pour un deuxième [Rand:sg] proche",
    "Beiwert für kurze Bolzen in dichter Bewehrung":
        "Coefficient pour des goujons courts dans [Bewehrung:un] dense",
    "Beiwert, weil eine Reihe mehr zieht als die andere":
        "Coefficient, car une rangée tire plus que l’autre",
    "Beton auf Schub": "[Beton:Sg] [Schub:au]",
    "Beton auf Zug": "[Beton:Sg] en traction",
    "Beton auf Zug und Schub": "[Beton:Sg] en traction et [Schub:au]",
    "Beton um die Platte": "[Beton:Sg] autour [Ankerplatte:du]",
    "Biegung der Ankerplatte": "[Biegung:Sg] [Ankerplatte:du]",
    "Bis der Beton mit den Bolzen ausbricht":
        "Jusqu’à ce que [Beton:le] s’arrache avec les goujons",
    "Bis der Kopf durch den Beton zieht": "Jusqu’à ce que la tête traverse [Beton:le]",
    "Bis die Bolzen den Beton nach hinten ausbrechen":
        "Jusqu’à ce que les goujons arrachent [Beton:le] vers l’arrière",
    "Bis die Kante des Betons ausbricht": "Jusqu’à ce que [Rand:le] [Beton:du] s’arrache",
    "Bis dorthin, wo sie angreift, etwa bis zu den Schrauben":
        "Jusqu’où il agit, par exemple jusqu’[Schraube:aux]",
    "Bolzen nebeneinander": "Goujons côte à côte",
    "Breite, auf der die Platte den Zug der Bolzen zum Blech trägt":
        "Largeur sur laquelle [Ankerplatte:le] porte la traction des goujons jusqu’[Blech:au]",
    "Breite der Ankerplatte": "Largeur [Ankerplatte:du]",
    "Breite des Streifens, der drückt": "Largeur de la bande qui appuie",
    "bündig mit der Oberfläche des Betons, einbetoniert":
        "à fleur de la surface [Beton:du], noyée dans la masse",
    "Das Blech ist höher als die Ankerplatte: h_P muss mindestens {ab:.0f} mm sein.":
        "[Blech:Le] est plus haute que [Ankerplatte:le] : h_P doit valoir au moins {ab:.0f} mm.",
    (
        "Das Spalten des Betons. Bügel dicht neben den Bolzen helfen gegen alles, was ausbricht; "
        "sie zählen hier nicht."):
        (
            "Le fendage [Beton:du]. Des [Bügel:pl] tout près des goujons aident contre tout ce qui"
            " s’arrache ; ils ne comptent pas ici."),
    "Der Anschluss am Blech selbst, etwa seine Schrauben: das sagt ein Fahnenblech.":
        (
            "L’assemblage sur [Blech:le] elle-même, par exemple ses [Schraube:pl] : c’est "
            "[Fahnenblech:un] qui le dit."),
    "Der Ausbruch der Kante vor einem Bolzen allein, in N und mm":
        "L’arrachement [Rand:du] devant un goujon seul, en N et mm",
    "Der Beton um die Bolzen bleibt ungerissen.":
        "[Beton:Le] autour des goujons reste non fissuré.",
    "Der Druck hat unter der Platte keinen Platz: sie muss höher oder dicker sein.":
        (
            "La compression n’a pas de place sous [Ankerplatte:le] : elle doit être plus haute ou "
            "plus épaisse."),
    "Der Druck in ihm": "La compression dans cette bande",
    "Der Kegel eines Bolzens allein, in N und mm": "Le cône d’un goujon seul, en N et mm",
    "Der Kopf ist nicht breiter als der Schaft: d_K muss mehr als {ab:.0f} mm sein.":
        "La tête n’est pas plus large que le fût : d_K doit dépasser {ab:.0f} mm.",
    "Der Zug im Beton ist nicht geprüft: ein Rand ist zu nahe.":
        "La traction dans [Beton:le] n’est pas vérifiée : [Rand:un] est trop proche.",
    "Dicke der Ankerplatte": "Épaisseur [Ankerplatte:du]",
    "Dicke des Betons": "Épaisseur [Beton:du]",
    "Dicke des Betons hinter der Platte": "Épaisseur [Beton:du] derrière [Ankerplatte:le]",
    (
        "Die Bolzen liegen neben dem Ende des Blechs, dort hält die Platte sie nicht: h_B muss "
        "mehr als {ab:.0f} mm sein."):
        (
            "Les goujons sont au-delà du bout [Blech:du], là où [Ankerplatte:le] ne les tient "
            "pas : h_B doit dépasser {ab:.0f} mm."),
    "Die Bolzen reichen durch den Beton: d_W muss mehr als {ab:.0f} mm sein.":
        "Les goujons traversent [Beton:le] : d_W doit dépasser {ab:.0f} mm.",
    "Die Bolzen sind zu kurz: h muss mindestens {ab:.0f} mm sein ({stelle}).":
        "Les goujons sont trop courts : h doit valoir au moins {ab:.0f} mm ({stelle}).",
    "Die Bolzen sitzen hinter dem Blech: g muss grösser sein.":
        "Les goujons sont derrière [Blech:le] : g doit être plus grand.",
    "Die Bolzen stehen dicht: {zeichen} soll mindestens {ab:.0f} mm sein ({stelle}).":
        "Les goujons sont serrés : {zeichen} devrait valoir au moins {ab:.0f} mm ({stelle}).",
    "Die Bolzen stehen seitlich über die Platte vor: b_P muss mindestens {ab:.0f} mm sein.":
        (
            "Les goujons dépassent [Ankerplatte:le] sur le côté : b_P doit valoir au moins "
            "{ab:.0f} mm."),
    "Die Fläche aller zusammen, bis zu den Rändern des Betons":
        "La surface de tous ensemble, jusqu’[Rand:aux] [Beton:du]",
    "Die Köpfe stossen aneinander: g und p müssen mehr als {ab:.0f} mm sein.":
        "Les têtes se touchent : g et p doivent dépasser {ab:.0f} mm.",
    "Die Platte drückt: die Bolzen ziehen nicht.":
        "[Ankerplatte:Le] appuie : les goujons ne tirent pas.",
    "Die Platte drückt mit der ganzen Normalkraft":
        "[Ankerplatte:Le] appuie avec tout [Normalkraft:le]",
    "die Querkraft längs der Platte, nach unten positiv":
        "[Querkraft:le] le long [Ankerplatte:du], positif vers le bas",
    "Die Schweissung der Bolzen auf der Platte.": "Le soudage des goujons sur [Ankerplatte:le].",
    "Die Streckgrenze der Bolzen ist grösser als ihre Zugfestigkeit.":
        "[Fliessgrenze:Le] des goujons est plus grande que leur [Zugfestigkeit:sg].",
    "Die Wand oder Stütze: wie sie V, N und das Moment weiterträgt, und ihre Bewehrung.":
        (
            "[Wand:Le] ou [Stütze:le] : comment elle transmet V, N et [Moment:le], et son "
            "[Bewehrung:sg]."),
    "Dorthin drückt eine Querkraft nach unten":
        "C’est vers là que pousse [Querkraft:un] vers le bas",
    "Druck unter der Ankerplatte": "Compression sous [Ankerplatte:le]",
    "Durch die Bolzen kann ein Riss im Beton gehen.":
        "[Riss:Un] dans [Beton:le] peut passer par les goujons.",
    "Durchmesser des Kopfs": "Diamètre de la tête",
    "Durchmesser und Höhe aus dem Datenblatt": "diamètre et hauteur d’après la fiche technique",
    "Eine Kraft quer zum Blech und ein Moment aus dem Träger.":
        "Une force perpendiculaire [Blech:au] et [Moment:un] venant [Träger:du].",
    (
        "Eine Platte {h:.0f} × {b:.0f} × {t:.0f} mm mit zwei Reihen zu {n} Kopfbolzen ⌀{d:.0f}, "
        "daran ein Blech von {h_B:.0f} × {t_B:.0f} mm. V wirkt {e:.0f} mm vor der Platte, nach "
        "unten positiv; N zieht auf der Höhe ihrer Mitte."):
        (
            "[Ankerplatte:Un] de {h:.0f} × {b:.0f} × {t:.0f} mm avec deux rangées de {n} goujons à"
            " tête ⌀{d:.0f}, et dessus [Blech:un] de {h_B:.0f} × {t_B:.0f} mm. V agit à {e:.0f} mm"
            " devant [Ankerplatte:le], positif vers le bas ; N tire à mi-hauteur."),
    (
        "Eine Platte mit Kopfbolzen, bündig in die Wand einbetoniert, daran ein geschweisstes "
        "Blech: für Querkraft und Zug"):
        (
            "[Ankerplatte:Un] avec des goujons à tête, noyée à fleur dans [Wand:le], et [Blech:un]"
            " soudée dessus : pour [Querkraft:le] et la traction"),
    (
        "Ein Rand ist näher als die halbe Tiefe der Bolzen: ihre Köpfe können den Beton dort zur "
        "Seite sprengen ({stelle}), und das ist hier nicht geprüft."):
        (
            "[Rand:Un] est plus proche que la moitié de la profondeur des goujons : leurs têtes "
            "peuvent y faire éclater [Beton:le] sur le côté ({stelle}), et cela n’est pas vérifié "
            "ici."),
    (
        "ein Riss durch die Bolzen nimmt dem Beton rund ein Drittel. Ungerissen gilt nur, wo er "
        "immer gedrückt ist"):
        (
            "[Riss:un] par les goujons enlève environ un tiers [Beton:au]. Non fissuré ne vaut que"
            " là où il est toujours comprimé"),
    "Etwa die Dicke der Wand": "Par exemple l’épaisseur [Wand:du]",
    "Gerissen": "Fissuré",
    "Hochzahl zum Durchmesser": "Exposant du diamètre",
    "Hochzahl zur Länge": "Exposant de la longueur",
    "Höhe der Ankerplatte": "Hauteur [Ankerplatte:du]",
    "Höhe des Blechs, längs der Platte": "Hauteur [Blech:du], le long [Ankerplatte:du]",
    "Höhe des Kopfs": "Hauteur de la tête",
    "Im Schaft eines Bolzens.": "Dans le fût d’un goujon.",
    "Im Zweifel: der Beton kann dort, wo die Bolzen sitzen, einen Riss haben":
        "Dans le doute : [Beton:le] peut avoir [Riss:un] là où sont les goujons",
    "je Kombination die Bemessungswerte am Blech":
        "par combinaison, [Bemessungswert:les] sur [Blech:le]",
    "Je mit dem Knappsten aus den zwei Nachweisen davor.":
        "Chacun avec le cas le plus serré des deux [Nachweis:pl] précédentes.",
    "je weiter vor der Platte sie angreift, desto mehr ziehen die oberen Bolzen":
        "plus il agit loin devant [Ankerplatte:le], plus les goujons du haut tirent",
    "Kante, zu der die Querkraft drückt": "[Rand:sg] vers lequel pousse [Querkraft:le]",
    "Kopf ⌀": "Tête ⌀",
    "Kopfbolzen": "Goujons à tête",
    "Kopfbolzen nebeneinander, in jeder der zwei Reihen":
        "Goujons à tête côte à côte, dans chacune des deux rangées",
    "Kopfhöhe": "Hauteur de la tête",
    "Kraft je Bolzen gegen Widerstand": "Force par goujon contre [Widerstand:sg]",
    "Länge der Bolzen mit Kopf, nach dem Schweissen":
        "Longueur des goujons avec tête, après soudage",
    "Mindestens 350 N/mm² ist üblich": "Au moins 350 N/mm² est usuel",
    "Mindestens 450 N/mm² ist üblich": "Au moins 450 N/mm² est usuel",
    "mit Kopf, auf die Rückseite geschweisst: zwei Reihen, in jeder gleich viele":
        "à tête, soudés au dos : deux rangées, autant dans chacune",
    "Moment in der Platte am Blech, aus den Bolzen einer Seite":
        "[Moment:Sg] dans [Ankerplatte:le] contre [Blech:le], des goujons d’un côté",
    (
        "nahe an einer Kante bricht der Beton viel früher aus. Weit weg heisst: über zehnmal so "
        "weit, wie die Bolzen tief sind"):
        (
            "près d’[Rand:un], [Beton:le] s’arrache bien plus tôt. Loin veut dire : plus de dix "
            "fois la profondeur des goujons"),
    "Nur, wo der Beton in jedem Zustand gedrückt bleibt":
        "Seulement là où [Beton:le] reste comprimé dans tous les états",
    "Oben und unten je eine Reihe": "Une rangée en haut et une en bas",
    "Ohne Querkraft zählt nur der Zug.": "Sans [Querkraft:sg], seule la traction compte.",
    "Querschnitt eines Bolzens": "[Querschnitt:Sg] d’un goujon",
    "Rand oben": "[Rand:Sg] en haut",
    "Rand unten": "[Rand:Sg] en bas",
    "Schaft ⌀": "Fût ⌀",
    "Schnitt längs des Blechs": "[Schnitt:Sg] le long [Blech:du]",
    "Schub im Beton, ausgenützt": "[Schub:Sg] dans [Beton:le], utilisé",
    "Schub je Bolzen, auf alle verteilt": "[Schub:Sg] par goujon, réparti sur tous",
    "Seine Fläche an der Oberfläche": "Sa surface au parement",
    "Seine Fläche in der Kante, bis zu den Rändern des Betons":
        "Sa surface [Rand:au], jusqu’aux extrémités [Beton:du]",
    "seitliche Kante": "[Rand:sg] latéral",
    (
        "sie bringt den Zug der Bolzen zum Blech und drückt an dessen Ende auf den Beton: beides "
        "will eine dicke Platte"):
        (
            "elle amène la traction des goujons [Blech:au] et appuie sur [Beton:le] à son bout : "
            "les deux demandent [Ankerplatte:un] épaisse"),
    "Sie ist weiter weg als 10 · h_ef und 60 · d und zählt nicht ({stelle}).":
        "Il est plus loin que 10 · h_ef et 60 · d et ne compte pas ({stelle}).",
    (
        "sie zählt am meisten: der Beton bricht als Kegel aus, und doppelt so tief trägt er fast "
        "dreimal so viel"):
        (
            "elle compte le plus : [Beton:le] s’arrache en cône, et deux fois plus profond il "
            "porte presque trois fois plus"),
    "So hoch darf der gedrückte Streifen sein, um die Last herum":
        "Hauteur que peut avoir la bande comprimée, autour [Last:du]",
    "So hoch darf er höchstens sein: bis zur Mitte der Platte":
        "Hauteur maximale : jusqu’au milieu [Ankerplatte:du]",
    "So weit neben dem Blech drückt die Platte noch, elastisch":
        "Jusqu’où [Ankerplatte:le] appuie encore à côté [Blech:du], élastiquement",
    "Stahl der Kopfbolzen": "Acier des goujons à tête",
    (
        "steht senkrecht auf der Platte, in ihrer Mitte. Daran hängt der Träger, etwa mit "
        "Schrauben: die prüft ein Fahnenblech"):
        (
            "se dresse perpendiculairement sur [Ankerplatte:le], en son milieu. [Träger:Le] y est "
            "attachée, par exemple avec des [Schraube:pl] : [Fahnenblech:un] les vérifie"),
    "Streckgrenze der Bolzen": "[Fliessgrenze:Sg] des goujons",
    "Tiefe der Bolzen, bis unter den Kopf": "Profondeur des goujons, jusque sous la tête",
    "Ungerissen": "Non fissuré",
    "Unter der Platte drückt nichts.": "Rien n’appuie sous [Ankerplatte:le].",
    "V greift neben der Platte an und dreht an ihr":
        "V agit à côté [Ankerplatte:du] et la fait tourner",
    "Von den äussersten Bolzen zum seitlichen Rand des Betons":
        "Des goujons extérieurs [Rand:au] latéral [Beton:du]",
    "Von den gezogenen Bolzen bis zum äusseren Ende des Drucks":
        "Des goujons tirés jusqu’à la fin de la compression, côté extérieur",
    "Von den oberen Bolzen zum oberen Rand des Betons":
        "Des goujons du haut [Rand:au] supérieur [Beton:du]",
    "Von den unteren Bolzen zum unteren Rand des Betons":
        "Des goujons du bas [Rand:au] inférieur [Beton:du]",
    "Von der Achse der Bolzen; wo es keinen gibt, eine grosse Zahl":
        "Depuis [Achse:le] des goujons ; là où il n’y en a pas, un grand nombre",
    "Von der Mitte der Platte bis zum äusseren Ende des Drucks":
        "Du milieu [Ankerplatte:du] jusqu’à la fin de la compression, côté extérieur",
    "vor einem Bolzen": "devant un goujon",
    (
        "Was der Beton auf Zug und an seinen Kanten hält, folgt der SN EN 1992-4 aus zweiter Hand:"
        " die Norm selbst lag nicht vor."):
        (
            "Ce que [Beton:le] tient en traction et sur ses [Rand:pl] suit la SN EN 1992-4 de "
            "seconde main : [Norm:le] elle-même n’était pas disponible."),
    "Was der Beton dort trägt": "Ce que [Beton:le] y supporte",
    "Was der Beton vor einem Bolzen auf Schub trägt":
        "Ce que [Beton:le] devant un goujon supporte [Schub:au]",
    "Was der Schaft auf Schub trägt": "Ce que le fût supporte [Schub:au]",
    "Was der Schaft auf Zug trägt": "Ce que le fût supporte en traction",
    "Widerstandsbeiwert des Bolzens auf Zug": "[Widerstandsbeiwert:Sg] du goujon en traction",
    "Wie hoch der gedrückte Streifen ist": "Hauteur de la bande comprimée",
    "Womit der Kopf auf den Beton drückt": "Surface par laquelle la tête appuie sur [Beton:le]",
    "Zug beider Reihen zusammen": "Traction des deux rangées ensemble",
    "Zug der einen Reihe": "Traction de la seule rangée tirée",
    "Zug der einen Reihe, wie unter «{nachweis}»":
        "Traction de la rangée, comme sous « {nachweis} »",
    "Zug der stärker gezogenen Reihe: unter der Platte drückt nichts":
        "Traction de la rangée la plus tirée : rien n’appuie sous [Ankerplatte:le]",
    "Zug im Beton, ausgenützt": "Traction dans [Beton:le], utilisée",
    "Zug je Bolzen": "Traction par goujon",
    "Zug und Schub zusammen, quadratisch": "Traction et [Schub:sg] ensemble, au carré",
    "Zug von der Wand weg positiv, auf der Höhe der Mitte der Platte":
        "traction depuis [Wand:le] vers l’extérieur positive, à mi-hauteur [Ankerplatte:du]",
    "Beiwert für die Richtung von V zur Kante": "Coefficient pour la direction de V vers [Rand:le]",
    (
        "für den Beton nennt keine Norm des SIA eine Formel. Gerechnet ist nach der SN EN 1992-4, "
        "aus zweiter Hand"):
        (
            "pour [Beton:le], aucune [Norm:sg] SIA ne donne de formule. [Nachweis:Le] suit la SN "
            "EN 1992-4, de seconde main"),
    "Zum näheren Rand; die Rechnung nimmt ihn auf beiden Seiten an":
        "Jusqu’[Rand:au] le plus proche ; [Nachweis:le] le suppose des deux côtés",
    "Auf allen vier Seiten gleich; üblich sind mindestens 200 mm":
        "La même sur les quatre côtés ; au moins 200 mm est usuel",
    "Ausmitte der Last, bezogen auf die Höhe der Stütze":
        "[Ausmitte:Sg] [Last:du], rapportée à la hauteur [Stütze:du]",
    "Biegung der Querwand": "[Biegung:Sg] de la [Wand:sg] transversale",
    "Breite der Stütze, quer zur Querkraft": "Largeur [Stütze:du], perpendiculaire [Querkraft:au]",
    "Breite des Köchers quer zur Querkraft, aussen":
        "Largeur extérieure [Köcher:du], perpendiculaire [Querkraft:au]",
    "Der Beton der Stütze ist mindestens so fest wie der des Köchers.":
        "[Beton:Le] [Stütze:du] est au moins aussi résistant que celui [Köcher:du].",
    "Der Köcher von oben": "[Köcher:Le] vu d’en haut",
    "Dicke der Wände des Köchers": "Épaisseur [Wand:des] [Köcher:du]",
    (
        "Die Normalkraft geht ganz durch den Fuss der Stütze. Dass sie den Köcher niederdrückt, "
        "zählt bei seinen Stäben nicht."):
        (
            "Tout [Normalkraft:le] passe par le pied [Stütze:du]. Qu’il appuie sur [Köcher:le] ne "
            "compte pas pour ses [Stab:pl]."),
    "Die Querwand ist zu dünn für so viele Ringe: der Beton findet kein Gleichgewicht.":
        (
            "La [Wand:sg] transversale est trop mince pour autant d’anneaux : [Beton:le] ne trouve"
            " pas d’[Gleichgewicht:sg]."),
    "Die Ringe haben in einem Drittel der Tiefe keinen Platz: t muss mehr als {ab:.0f} mm sein.":
        (
            "Les anneaux n’ont pas la place dans un tiers de la profondeur : t doit dépasser "
            "{ab:.0f} mm."),
    (
        "Die Ringe liegen dicht: zwischen ihnen sind {ist:.0f} mm frei, es sollen mindestens "
        "{ab:.0f} mm sein ({stelle})."):
        (
            "Les anneaux sont serrés : il reste {ist:.0f} mm libres entre eux, il en faudrait au "
            "moins {ab:.0f} mm ({stelle})."),
    "Die Rissbreite, das Fundament und der Baugrund.":
        "[Rissbreite:Le], [Fundament:le] et [Baugrund:le].",
    (
        "Die Stütze selbst. Im Köcher ist ihre Querkraft viel grösser als darüber: so gross wie "
        "die Kraft, mit der sie unten gegen die Wand drückt."):
        (
            "[Stütze:Le] elle-même. Dans [Köcher:le], son [Querkraft:sg] est bien plus grand "
            "qu’au-dessus : aussi grand que la force avec laquelle elle appuie en bas contre "
            "[Wand:le]."),
    "Die Stütze zieht nach oben: wie der Verguss sie hält, ist hier nicht geprüft.":
        (
            "[Stütze:Le] tire vers le haut : la manière dont le scellement la retient n’est pas "
            "vérifiée ici."),
    "Die Wand ist zu dünn für ihre Stäbe: d_w muss mindestens {ab:.0f} mm sein.":
        "[Wand:Le] est trop mince pour ses [Stab:pl] : d_w doit être d’au moins {ab:.0f} mm.",
    "Die Zeit vor dem Verguss, wenn die Stütze nur auf Keilen steht.":
        "La période avant le scellement, quand [Stütze:le] ne tient que sur des cales.",
    "Druck der Stütze gegen den Köcher": "Pression [Stütze:du] contre [Köcher:le]",
    "Druck negativ. Je weniger Druck, desto tiefer muss sie stecken":
        "compression négative. Moins il y a de compression, plus elle doit être enfoncée",
    "Druck unter dem Fuss der Stütze": "Pression sous le pied [Stütze:du]",
    "Durchmesser der Ringe": "Diamètre des anneaux",
    "Durchmesser der senkrechten Stäbe": "Diamètre des [Stab:pl] verticales",
    "Ein Moment quer dazu zur gleichen Zeit.": "[Moment:Un] dans l’autre direction en même temps.",
    (
        "Eine Stütze {h:.0f} × {b:.0f} mm steckt {t:.0f} mm tief in einem Köcher mit glatten "
        "Flächen und Wänden von {d_w:.0f} mm. N, V und M gelten an seinem oberen Rand."):
        (
            "[Stütze:Un] de {h:.0f} × {b:.0f} mm est enfoncée de {t:.0f} mm dans [Köcher:un] à "
            "faces lisses et à [Wand:pl] de {d_w:.0f} mm. N, V et M s’appliquent à son [Rand:sg] "
            "supérieur."),
    (
        "Eine Stütze {h:.0f} × {b:.0f} mm steckt {t:.0f} mm tief in einem Köcher mit rauen Flächen"
        " und Wänden von {d_w:.0f} mm. N, V und M gelten an seinem oberen Rand."):
        (
            "[Stütze:Un] de {h:.0f} × {b:.0f} mm est enfoncée de {t:.0f} mm dans [Köcher:un] à "
            "faces rugueuses et à [Wand:pl] de {d_w:.0f} mm. N, V et M s’appliquent à son "
            "[Rand:sg] supérieur."),
    (
        "Eine vorgefertigte Stütze steckt in einem Becher aus Beton auf dem Fundament und ist "
        "darin vergossen: eingespannt"):
        (
            "[Stütze:Un] préfabriquée est enfoncée dans un pot en [Beton:sg] sur [Fundament:le] et"
            " y est scellée : encastrée"),
    "Gedrückte Dicke der Querwand innen":
        "Épaisseur comprimée du côté intérieur de la [Wand:sg] transversale",
    "Geschlossen, aussen in den Wänden; innere zählen nicht":
        "Fermés, du côté extérieur [Wand:des] ; les anneaux intérieurs ne comptent pas",
    "Höhe der Stütze": "Hauteur [Stütze:du]",
    "Höhe der Stütze, in der Richtung der Querkraft":
        "Hauteur [Stütze:du], dans la direction [Querkraft:du]",
    "Im Zweifel: der Verguss gibt nur Druck weiter, oben und unten braucht es Ringe":
        (
            "Dans le doute : le scellement ne transmet que la compression, et il faut des anneaux "
            "en haut et en bas"),
    "In der Querwand und ihren Ecken; auf der anderen Seite stehen gleich viele":
        "Dans la [Wand:sg] transversale et ses coins ; il y en a autant de l’autre côté",
    "In der Richtung von V": "Dans la direction de V",
    "Quer zu V": "Perpendiculaire à V",
    "Keine Normalkraft drückt die Stütze in den Köcher: es braucht die grösste Tiefe.":
        (
            "Aucun [Normalkraft:sg] n’appuie [Stütze:le] dans [Köcher:le] : il faut la plus grande"
            " profondeur."),
    "Kraft gegen Widerstand der Ringe": "Force contre [Widerstand:sg] des anneaux",
    "Köcher und Verguss": "[Köcher:Sg] et scellement",
    "Liegende Ringe": "Anneaux horizontaux",
    "Liegende Ringe im oberen Drittel": "Anneaux horizontaux dans le tiers supérieur",
    "Liegende Ringe im unteren Drittel": "Anneaux horizontaux dans le tiers inférieur",
    "Länge des Köchers in der Richtung der Querkraft, aussen":
        "Longueur extérieure [Köcher:du] dans la direction [Querkraft:du]",
    "M und V drehen die Stütze im gleichen Sinn, auch wo ihre Vorzeichen es anders sagen.":
        (
            "M et V font tourner [Stütze:le] dans le même sens, même si leurs signes disent le "
            "contraire."),
    "Moment gegen Widerstand der Querwand":
        "[Moment:Sg] contre [Widerstand:sg] de la [Wand:sg] transversale",
    "Moment in der Mitte der Querwand; die Last verteilt sich auf die Breite des Lochs":
        (
            "[Moment:Sg] au milieu de la [Wand:sg] transversale ; [Last:le] se répartit sur la "
            "largeur du trou"),
    "Normalkraft gegen Widerstand": "[Normalkraft:Sg] contre [Widerstand:sg]",
    "Nur bei glatter Schalung nötig": "Nécessaires seulement avec des faces lisses",
    "Nötige Tiefe gegen Tiefe des Köchers": "Profondeur nécessaire contre profondeur [Köcher:du]",
    "Obere Kraft gegen Widerstand des Vergusses":
        "Force supérieure contre [Widerstand:sg] du scellement",
    "Querschnitt der Ringe aussen in der Querwand":
        "Aire des anneaux du côté extérieur de la [Wand:sg] transversale",
    "Querschnitt der Ringe, je ein Schenkel in jeder Längswand":
        "Aire des anneaux, un brin dans chaque [Wand:sg] longitudinale",
    "Querschnitt der senkrechten Stäbe auf einer Seite": "Aire des [Stab:pl] verticales d’un côté",
    "Rau": "Rugueux",
    "Ringe": "Anneaux",
    "Ringe oben": "Anneaux du haut",
    "Ringe oben im Köcher": "Anneaux en haut [Köcher:du]",
    "Ringe unten": "Anneaux du bas",
    "Ringe unten im Köcher": "Anneaux en bas [Köcher:du]",
    "Rund um die Stütze gleich, üblich sind 50 bis 100 mm":
        "La même tout autour [Stütze:du] ; 50 à 100 mm est usuel",
    "Schalung": "Coffrage",
    "Schnitt in der Richtung der Querkraft": "[Schnitt:Sg] dans la direction [Querkraft:du]",
    "Senkrechte Stäbe": "[Stab:Pl] verticales",
    "Senkrechte Stäbe des Köchers": "[Stab:Pl] verticales [Köcher:du]",
    "Senkrechte Stäbe des Köchers auf der gezogenen Seite":
        "[Stab:Pl] verticales [Köcher:du] du côté tendu",
    "So stark drückt die Stütze oben gegen den Köcher":
        "Force avec laquelle [Stütze:le] appuie en haut contre [Köcher:le]",
    "So stark drückt die Stütze unten auf der anderen Seite":
        "Force avec laquelle [Stütze:le] appuie en bas de l’autre côté",
    "So steil steht die Strebe in den Längswänden":
        "Inclinaison [Druckstrebe:du] dans les [Wand:pl] longitudinales",
    "So tief soll sie mindestens stecken": "Profondeur minimale à laquelle elle doit être enfoncée",
    "So vielmal die Höhe der Stütze": "Multiple de la hauteur [Stütze:du]",
    "So vielmal die Höhe der Stütze, bei glatter Schalung 40 % mehr":
        "Multiple de la hauteur [Stütze:du], 40 % de plus avec des faces lisses",
    "Strebe in den Längswänden": "[Druckstrebe:Sg] dans les [Wand:pl] longitudinales",
    "Stäbe je Seite": "[Stab:Pl] par côté",
    "Tiefe der Stütze im Köcher": "Profondeur [Stütze:du] dans [Köcher:le]",
    "Vom oberen Rand bis zum Fuss der Stütze": "Du [Rand:sg] supérieur au pied [Stütze:du]",
    "Von innen bis zu den Ringen": "De la face intérieure aux anneaux",
    "Was der Verguss im oberen Drittel trägt": "Ce que porte le scellement dans le tiers supérieur",
    "Was der Verguss unter der Stütze trägt": "Ce que porte le scellement sous [Stütze:le]",
    "Was die Querwand hält": "Ce que retient la [Wand:sg] transversale",
    "Was die Ringe halten": "Ce que retiennent les anneaux",
    "Was im Verguss drücken darf: der Beton des Köchers oder der Verguss":
        "Pression admise dans le scellement : [Beton:le] [Köcher:du] ou le scellement",
    "Was sie in beiden Wänden zusammen trägt": "Ce qu’elle porte dans les deux [Wand:pl] ensemble",
    "Wie tief die Stütze im Köcher steckt":
        "Profondeur à laquelle [Stütze:le] est enfoncée dans [Köcher:le]",
    "Zug in den senkrechten Stäben": "Traction dans les [Stab:pl] verticales",
    "das Moment der Stütze; auf welche Seite, ist gleich":
        "[Moment:le] [Stütze:du] ; le sens n’a pas d’importance",
    (
        "der Verguss, Beton oder Mörtel, rund um die Stütze und unter ihr. Er trägt hier nur 60 % "
        "seiner Festigkeit"):
        (
            "le scellement, en [Beton:sg] ou en [Mörtel:sg], tout autour [Stütze:du] et dessous. "
            "Il ne porte ici que 60 % de sa force"),
    "der des Köchers. Der Beton der Stütze ist mindestens so fest":
        "celui [Köcher:du]. [Beton:Le] [Stütze:du] est au moins aussi résistant",
    "die Querkraft der Stütze": "[Querkraft:le] [Stütze:du]",
    "je Kombination die Bemessungswerte am oberen Rand des Köchers":
        "par combinaison, [Bemessungswert:les] au [Rand:sg] supérieur [Köcher:du]",
    "oben und unten je in einem Drittel der Tiefe, gleichmässig verteilt":
        "en haut et en bas, chaque fois dans un tiers de la profondeur, répartis régulièrement",
    (
        "rau heisst verzahnt, an der Stütze und am Köcher. Dann reicht eine kleinere Tiefe, und "
        "unten braucht es keine Ringe"):
        (
            "rugueux veut dire cranté, sur [Stütze:le] et sur [Köcher:le]. Une profondeur moindre "
            "suffit alors, et aucun anneau n’est nécessaire en bas"),
    (
        "sie bringen die Kraft der Stütze in die Längswände, und in der Querwand halten sie deren "
        "Biegung"):
        (
            "ils amènent la force [Stütze:du] dans les [Wand:pl] longitudinales et, dans la "
            "[Wand:sg] transversale, ils en reprennent [Biegung:le]"),
    "sie zählt am meisten: doppelt so tief, und die Kräfte im Köcher sind halb so gross":
        (
            "elle compte le plus : deux fois plus profond, et les forces dans [Köcher:le] sont "
            "deux fois plus petites"),
    "vorgefertigt, rechteckig. Die Höhe liegt in der Richtung, in der sie sich neigt":
        "préfabriquée, rectangulaire. La hauteur est dans la direction où elle s’incline",
    (
        "Bei rauer Schalung geht die untere Kraft in die Fundamentplatte: hier braucht es keine "
        "Ringe."):
        (
            "Avec des faces rugueuses, la force inférieure passe dans la [Platte:sg] "
            "[Fundament:du] : aucun anneau n’est nécessaire ici."),
    (
        "Beide Flächen sind verzahnt, etwa mit einem Wellblech geschalt: Stütze und Köcher wirken "
        "zusammen"):
        (
            "Les deux faces sont crantées, coffrées par exemple avec [Blech:un] ondulée : "
            "[Stütze:le] et [Köcher:le] agissent ensemble"),
    "Das Durchstanzen der Fundamentplatte: bei glatter Schalung vom Fuss der Stütze aus.":
        (
            "[Durchstanzen:Le] de la [Platte:sg] [Fundament:du] : avec des faces lisses, à partir "
            "du pied [Stütze:du]."),
    (
        "Das Durchstanzen der Fundamentplatte: bei rauer Schalung vom Köcher aus. Und wie die "
        "Stäbe der Stütze ihren Zug über den Verguss an die senkrechten Stäbe des Köchers geben."):
        (
            "[Durchstanzen:Le] de la [Platte:sg] [Fundament:du] : avec des faces rugueuses, à "
            "partir [Köcher:du]. Et la manière dont [Stab:les] [Stütze:du] transmettent leur "
            "traction, à travers le scellement, aux [Stab:pl] verticales [Köcher:du]."),
    (
        "Die Verankerung der Ringe und der senkrechten Stäbe, und wo Stäbe abgebogen sind, der "
        "Beton in der Biegung."):
        (
            "[Verankerung:Le] des anneaux et des [Stab:pl] verticales et, là où des [Stab:pl] sont"
            " pliées, [Beton:le] à l’intérieur du pli."),
    (
        "sie halten den Köcher auf der Fundamentplatte. Gezählt sind die auf einer Seite: in der "
        "Querwand und ihren Ecken"):
        (
            "elles retiennent [Köcher:le] sur la [Platte:sg] [Fundament:du]. On compte celles d’un"
            " côté : dans la [Wand:sg] transversale et ses coins"),
    "Überdeckung der Ringe, aussen und oben":
        "[Betonüberdeckung:Sg] des anneaux, à l’extérieur et en haut",
    "Am Steg der Stütze, vom Betrachter weg":
        "À [Steg:le] [Stütze:du], du côté opposé à l’observateur",
    "Am Steg der Stütze, zum Betrachter hin": "À [Steg:le] [Stütze:du], du côté de l’observateur",
    "Am linken Flansch der Stütze": "À [Flansch:le] gauche [Stütze:du]",
    "Am rechten Flansch der Stütze": "À [Flansch:le] droite [Stütze:du]",
    "Ansicht auf den Flansch der Stütze": "[Ansicht:Sg] sur [Flansch:le] [Stütze:du]",
    "Ansicht auf den Steg der Stütze": "[Ansicht:Sg] sur [Steg:le] [Stütze:du]",
    "Ausnützung durch N allein": "Taux d’utilisation dû à N seul",
    "Beiwert aus a, dem Anteil des Stegs an der Fläche":
        "Coefficient tiré de a, la part [Steg:du] dans l’aire",
    "Biegewiderstand neben N": "[Biegewiderstand:Sg] en présence de N",
    "Biegewiderstand um die schwache Achse": "[Biegewiderstand:Sg] autour de [Achse:le] faible",
    "Biegewiderstand um die starke Achse": "[Biegewiderstand:Sg] autour de [Achse:le] fort",
    "Bleche der Stütze": "[Blech:Pl] [Stütze:du]",
    "Das Knicken der Stütze: hier zählen nur ihre Querschnitte am Knoten.":
        "[Knicken:Le] [Stütze:du] : seules comptent ici ses [Querschnitt:pl] [Knoten:au].",
    "Der Steg mit den Stegblechen im Schubfeld":
        "[Steg:Le] avec [Stegblech:les] dans [Schubfeld:le]",
    (
        "Die Stütze endet hier, «{name}» rechnet aber mit einer, die über ihm weitergeht: dort "
        "«Stütze endet» wählen."):
        (
            "[Stütze:Le] s’arrête ici, mais « {name} » en suppose une qui continue au-dessus : y "
            "choisir « [Stütze:Sg] arrêtée »."),
    "Die Stütze von oben nach unten": "[Stütze:Le] de haut en bas",
    (
        "Ein Träger ohne Moment drückt neben der Achse der Stütze auf sie: mit seiner Querkraft "
        "mal dem Abstand bis zu seinem Gelenk biegt er sie."):
        (
            "[Träger:Un] sans [Moment:sg] appuie sur [Stütze:le] à côté de son [Achse:sg] : elle "
            "la fléchit avec son [Querkraft:sg] multiplié par la distance jusqu’à son [Gelenk:sg]."),
    (
        "Ein biegesteifer Träger gibt sein Moment als Kräftepaar in seinen Flanschen ab. Zwischen "
        "ihnen zählt nur der Schub im Steg; das Moment ist darüber und darunter geführt."):
        (
            "[Träger:Un] à raccord rigide transmet son [Moment:sg] sous forme de couple dans ses "
            "[Flansch:pl]. Entre elles, seul compte [Schub:le] dans [Steg:le] ; [Moment:le] est "
            "vérifié au-dessus et au-dessous."),
    "Eine Stütze {stuetze} mit {n} {n:Anschluss|Anschlüssen}.":
        "[Stütze:Un] {stuetze} avec {n} {n:raccord|raccords}.",
    "Einwirkung gegen Widerstand der Stütze": "[Einwirkung:Sg] face à [Widerstand:le] [Stütze:du]",
    (
        "Gleichgewicht von oben nach unten: F_i lotrecht nach oben, H_i waagrecht nach rechts, s_i"
        " ab der Achse der Stütze"):
        (
            "[Gleichgewicht:Sg] de haut en bas : F_i vertical vers le haut, H_i horizontal vers la"
            " droite, s_i depuis [Achse:le] [Stütze:du]"),
    "Grösster Schub im Steg [kN]": "[Schub:Sg] maximal dans [Steg:le] [kN]",
    "Hinten": "À l’arrière",
    "Lochleibung im Steg der Stütze": "[Lochleibung:Sg] dans [Steg:le] [Stütze:du]",
    "M unten [kNm]": "M en bas [kNm]",
    "N oben [kN]": "N en haut [kN]",
    "N unten [kN]": "N en bas [kN]",
    "V unten [kN]": "V en bas [kN]",
    (
        "Mehrere Anschlüsse an derselben Stütze, von links, rechts, vorn und hinten: ihre Kräfte "
        "zusammen in der Stütze"):
        (
            "Plusieurs raccords sur la même [Stütze:sg], de gauche, de droite, de l’avant et de "
            "l’arrière : leurs forces ensemble dans [Stütze:le]"),
    "N und M zusammen, linear": "N et M ensemble, linéairement",
    (
        "N, V und M der Stütze gelten gleich über dem obersten Anschluss, und jeder Anschluss "
        "bringt die Kräfte seiner Kombination mit demselben Namen."):
        (
            "N, V et M [Stütze:du] s’appliquent juste au-dessus du raccord le plus haut, et chaque"
            " raccord apporte les forces de sa combinaison du même nom."),
    "Neben der Querkraft in den Flanschen": "En présence [Querkraft:du] dans [Flansch:les]",
    "Neben der Querkraft: die Flansche ganz, der Steg nur zum Teil":
        "En présence [Querkraft:du] : [Flansch:les] entièrement, [Steg:le] en partie seulement",
    "Schub im Steg links und rechts neben dem kürzeren Blech":
        "[Schub:Sg] dans [Steg:le] à gauche et à droite [Blech:du] la plus courte",
    "Schub in der Stütze": "[Schub:Sg] dans [Stütze:le]",
    "Steg von beiden Seiten": "[Steg:Sg] des deux côtés",
    "Was an der Stütze sitzt": "Ce qui se trouve sur [Stütze:le]",
    "Was der Steg der Stütze auf Schub trägt": "Ce que [Steg:le] [Stütze:du] porte [Schub:au]",
    "Was die Flansche der Stütze auf Schub tragen":
        "Ce que [Flansch:les] [Stütze:du] portent [Schub:au]",
    (
        "Was die Anschlüsse in die Stütze bringen: H waagrecht, F lotrecht nach oben, dazu das "
        "Moment um ihre Achse"):
        (
            "Ce que les raccords introduisent dans [Stütze:le] : H horizontal, F vertical vers le "
            "haut, plus [Moment:le] autour de son [Achse:sg]"),
    "Zweimal dieselbe": "Deux fois le même",
    "dasselbe wie in den Verbindungen, die an ihr sitzen, und derselbe Stahl":
        "le même que dans les assemblages qui s’y trouvent, et le même acier",
    (
        "den Anfang der Stütze über dem Knoten wählen, von unten nach oben gezeichnet: dann "
        "stimmen die Vorzeichen"):
        (
            "choisir le début [Stütze:du] au-dessus [Knoten:du], dessinée de bas en haut : les "
            "signes sont alors justes"),
    (
        "die Kräfte der Anschlüsse kommen aus ihrer Kombination mit demselben Namen. Aus einem "
        "Balkensystem zählt der Name, den sie dort hat"):
        (
            "les forces des raccords viennent de leur combinaison du même nom. Pour "
            "[Balkensystem:un], c’est le nom qu’elle y porte qui compte"),
    "geht: etwa derselbe Träger links und rechts":
        "est possible : par exemple la même [Träger:sg] à gauche et à droite",
    "je Kombination, was in der Stütze gleich über dem obersten Anschluss wirkt":
        "par combinaison, ce qui agit dans [Stütze:le] juste au-dessus du raccord le plus haut",
    "mit Zug am rechten Flansch positiv": "positif avec traction dans [Flansch:le] droite",
    "nach rechts positiv": "positif vers la droite",
    (
        "wie in der Ansicht auf den Steg der Stütze: links und rechts sind ihre Flansche, vorn und"
        " hinten ihr Steg"):
        (
            "comme dans [Ansicht:le] sur [Steg:le] [Stütze:du] : à gauche et à droite ses "
            "[Flansch:pl], à l’avant et à l’arrière son [Steg:sg]"),
    (
        "wo die Achse des Trägers sitzt, bei einer Strebe ihre Systemlinie an der Stütze. Null "
        "ist, wo man will"):
        (
            "où se trouve [Achse:le] [Träger:du], pour une diagonale sa [Systemlinie:sg] à "
            "[Stütze:le]. Le zéro est où l’on veut"),
    "z = {z:.0f} mm, gleich darunter": "z = {z:.0f} mm, juste au-dessous",
    "z = {z:.0f} mm, gleich darüber": "z = {z:.0f} mm, juste au-dessus",
    "z = {z:.0f} mm, im Schubfeld": "z = {z:.0f} mm, dans [Schubfeld:le]",
    "{einer} und {anderer}": "{einer} et {anderer}",
    "{name}, am Steg": "{name}, à [Steg:le]",
    "{name}: was der Steg von beiden Seiten bekommt":
        "{name} : ce que [Steg:le] reçoit des deux côtés",
    (
        "«{einer}» und «{anderer}» sitzen am selben Stück Steg, aber nicht mit denselben "
        "Schrauben. Was der Steg dann von beiden Seiten trägt, ist nicht geprüft."):
        (
            "« {einer} » et « {anderer} » se trouvent sur le même morceau d’[Steg:sg], mais pas "
            "avec les mêmes [Schraube:pl]. Ce que [Steg:le] porte alors des deux côtés n’est pas "
            "vérifié."),
    (
        "«{einer}» und «{anderer}» überdecken sich auf derselben Seite: sie brauchen mindestens "
        "{um:.0f} mm mehr Abstand in der Höhe."):
        (
            "« {einer} » et « {anderer} » se chevauchent du même côté : il leur faut au moins "
            "{um:.0f} mm de plus en hauteur."),
    "«{name}» ist ein Anschluss am Flansch der Stütze: er sitzt links oder rechts.":
        "« {name} » se raccorde à [Flansch:le] [Stütze:du] : sa place est à gauche ou à droite.",
    "«{name}» ist ein Anschluss am Steg der Stütze: er sitzt vorn oder hinten.":
        "« {name} » se raccorde à [Steg:le] [Stütze:du] : sa place est à l’avant ou à l’arrière.",
    "über dem Knoten ist dann nichts, und die Kombinationen sind die der Anschlüsse":
        "il n’y a alors rien au-dessus [Knoten:du], et les combinaisons sont celles des raccords",
    "Die Anschlüsse selbst: jeder weist sich bei sich nach.":
        "Les raccords eux-mêmes : chacun est vérifié dans son propre assemblage.",
    "Neben der Querkraft, im selben Verhältnis wie plastisch":
        "En présence [Querkraft:du], dans la même proportion que dans le cas plastique",
    (
        "Die Kräfte eines Trägers gelten an der Fläche der Stütze. Ein Balkensystem nennt sie in "
        "ihrer Achse: das Moment in der Stütze weicht dann um die Querkraft mal diesen Abstand vom"
        " System ab."):
        (
            "Les forces d’[Träger:un] s’appliquent à la face [Stütze:du]. [Balkensystem:Un] les "
            "donne dans son [Achse:sg] : [Moment:le] dans [Stütze:le] s’écarte alors de celui du "
            "système, l’écart valant [Querkraft:le] multiplié par cette distance."),
    (
        "Die Stütze ist hier Klasse 4: ihr Blech beult, bevor es fliesst. Das rechnet die App "
        "«Querschnittsanalyse», dieser Nachweis nicht."):
        (
            "[Stütze:Le] est ici de [Sorte:sg] 4 : [Beulen:le] de sa [Blech:sg] précède la "
            "plastification. L’app « [Querschnittsanalyse:Sg] » le calcule, pas [Nachweis:le] ici."),
    "Massgebend ist der Schnitt {ort}.": "Position déterminante : {ort}.",
    "{name}: was eine Schraube von beiden Seiten auf den Steg drückt":
        "{name} : force d’[Schraube:un] sur [Steg:le], des deux côtés",
    "Block im Knotenblech": "Bloc dans [Knotenblech:le]",
    "Breite des Schlitzes im Rohr": "Largeur de la fente dans [Rohr:le]",
    "Breite, die im Knotenblech am Anfang des Rohrs trägt":
        "Largeur qui porte dans [Knotenblech:le] au début [Rohr:du]",
    "Das volle Rohr fliesst": "[Rohr:Le] entier se plastifie",
    "Der Block zwischen den Nähten.": "Le bloc entre [Naht:les].",
    "Der Schlitz ist mehr als halb so breit wie das Rohr.":
        "La fente dépasse la moitié de la largeur [Rohr:du].",
    "Dicke der Kehlnähte am Rohr": "Épaisseur [Kehlnaht:des] sur [Rohr:le]",
    "Die kürzere|seite": "Le plus petit",
    "Die längere|seite": "Le plus grand",
    "Druck am Ende des Schlitzes": "Compression à la fin de la fente",
    "Etwas mehr als die Dicke des Blechs": "Un peu plus que l’épaisseur [Blech:du]",
    "Fläche des Rohrs ohne die beiden Schlitze": "Aire [Rohr:du] sans les deux fentes",
    "In allen vier Nähten gleich.": "Égale dans les quatre [Naht:pl].",
    "Je Naht, auf ihrer ganzen Länge gleich": "Par [Naht:sg], uniforme sur toute sa longueur",
    "Kehlnaht am Rohr": "[Kehlnaht:Sg] sur [Rohr:le]",
    "Länge der Nähte": "Longueur [Naht:des]",
    "Länge jeder der vier Nähte am Rohr": "Longueur de chacune des quatre [Naht:pl] sur [Rohr:le]",
    "Mindestens so lang, wie das Rohr in der Ebene des Blechs breit ist":
        "Au moins égale à la largeur [Rohr:du] dans le plan [Blech:du]",
    "Nähte am Rohr": "[Naht:Pl] sur [Rohr:le]",
    "Rechteckrohre warm- oder kaltgefertigt, oder Rundrohre":
        "des [Rohr:pl] rectangulaires, finis à chaud ou formés à froid, ou des [Rohr:pl] ronds",
    "Rohr am Schlitz": "[Rohr:Sg] à la fente",
    "Schlitz und Nähte": "Fente et [Naht:pl]",
    "Schub in der Wand des Rohrs neben den vier Nähten":
        "[Schub:Sg] dans [Wand:le] [Rohr:du] à côté des quatre [Naht:pl]",
    "Seite am Blech": "Côté sur [Blech:le]",
    "Unter Druck reisst nichts aus.": "En compression, rien ne s’arrache.",
    "Von der Mitte des Blechs zum Schwerpunkt des halben Rohrs":
        "Du milieu [Blech:du] [Schwerpunkt:au] du demi-[Rohr:sg]",
    "Zug am Ende des Schlitzes": "Traction à la fin de la fente",
    "Zug gegen Widerstand des Blocks": "Traction contre [Widerstand:sg] du bloc",
    "Zug quer zwischen den Nähten, Schub längs neben ihnen":
        "Traction en travers entre [Naht:les], [Schub:sg] le long de celles-ci",
    "am Ende des Schlitzes": "à la fin de la fente",
    "das volle Rohr": "[Rohr:le] entier",
    "die Nähte zwischen Rohr und Blech, zwei auf jeder Seite":
        "[Naht:les] entre [Rohr:sg] et [Blech:sg], deux de chaque côté",
    "die Wand des Rohrs neben den Nähten": "[Wand:le] [Rohr:du] à côté [Naht:des]",
    "im Streifen am Anfang des Rohrs": "dans la bande au début [Rohr:du]",
    (
        "{rohr} mit einem Schlitz über einem Knotenblech von {t:.0f} mm, mit vier Kehlnähten von "
        "je {l:.0f} mm."):
        (
            "{rohr} avec une fente sur [Knotenblech:un] de {t:.0f} mm, avec quatre [Kehlnaht:pl] "
            "de {l:.0f} mm chacune."),
    "Am Rohr: {hinweis}": "Sur [Rohr:le] : {hinweis}",
    (
        "Das Blech steht neben dem Rohr zu wenig vor: von der Achse des Stabs zu seinem Rand sind "
        "es {ist:.0f} mm, mit der Naht braucht es {ab:.0f} mm."):
        (
            "[Blech:Le] dépasse trop peu à côté [Rohr:du] : il y a {ist:.0f} mm entre [Achse:le] "
            "[Stab:du] et [Rand:le] ; avec [Naht:le], il faut {ab:.0f} mm."),
    "Das Rohr kommt der Naht des Blechs zu nah: g muss mindestens {ab:.0f} mm sein.":
        "[Rohr:Le] est trop près [Naht:du] [Blech:du] : g doit valoir au moins {ab:.0f} mm.",
    (
        "Die Nähte sind kürzer, als das Rohr in der Ebene des Blechs breit ist, {ab:.0f} mm: für "
        "das Ende des Schlitzes gibt es dann keinen Beiwert. Längere Nähte helfen."):
        (
            "[Naht:Les] sont plus courtes que la largeur [Rohr:du] dans le plan [Blech:du], "
            "{ab:.0f} mm : il n’y a alors pas de coefficient pour la fin de la fente. Des "
            "[Naht:pl] plus longues aident."),
    "Die kürzere Seite liegt in der Ebene des Blechs: das Rohr steht weiter vor":
        "Le petit côté est dans le plan [Blech:du] : [Rohr:le] dépasse davantage",
    "Die längere Seite liegt in der Ebene des Blechs: die Nähte liegen weiter auseinander":
        "Le grand côté est dans le plan [Blech:du] : [Naht:les] sont plus écartées",
    (
        "Eine Strebe aus einem Rohr, am Ende geschlitzt und mit vier Nähten an ein Blech "
        "geschweisst: für Zug und Druck"):
        (
            "Une diagonale en [Rohr:sg], fendue à son extrémité et soudée sur [Blech:un] par "
            "quatre [Naht:pl] : pour la traction et la compression"),
    (
        "Im Knotenblech breitet sich die Kraft vom Ende des Blechs bis zum Anfang des Rohrs unter "
        "30° aus, höchstens bis zum näheren Rand; c ist der Abstand bis dorthin."):
        (
            "Dans [Knotenblech:le], la force se diffuse à 30° de la fin [Blech:du] au début "
            "[Rohr:du], au plus jusqu’[Rand:au] le plus proche ; c est la distance jusque-là."),
    "Schnitt längs, von oben": "[Schnitt:Sg] en long, d’en haut",
    "Schubverzug: ab {ab:.0f} mm Naht trägt ein Rundrohr am Schlitz voll":
        (
            "Traînage de [Schub:sg] : dès {ab:.0f} mm de [Naht:sg], un [Rohr:sg] rond porte "
            "entièrement à la fente"),
    "Schubverzug: welcher Teil des Rohrs am Ende des Schlitzes trägt":
        "Traînage de [Schub:sg] : quelle part [Rohr:du] porte à la fin de la fente",
    (
        "nur bei ungleichen Seiten: welche in der Ebene des Blechs liegt. So weit liegen die Nähte"
        " auseinander"):
        (
            "seulement pour des côtés inégaux : lequel est dans le plan [Blech:du]. C’est l’écart "
            "entre [Naht:les]"),
    (
        "so lang ist jede der vier Nähte. Kurze Nähte schwächen auch das Rohr: seine Wände neben "
        "dem Blech müssen dann allein tragen"):
        (
            "la longueur de chacune des quatre [Naht:pl]. Des [Naht:pl] courtes affaiblissent "
            "aussi [Rohr:le] : ses [Wand:pl] à côté [Blech:du] doivent alors porter seules"),
    (
        "der Schlitz, 1 bis 2 mm breiter als das Blech. Um ihn ist das Rohr am Ende der Nähte "
        "schwächer"):
        (
            "la fente, 1 à 2 mm plus large que [Blech:le]. Elle affaiblit [Rohr:le] à la fin "
            "[Naht:des]"),
    "Biegung des Stegs": "[Biegung:Sg] [Steg:du]",
    "Dasselbe, wenn von beiden Seiten gleich viel drückt":
        "De même, quand les deux côtés appuient autant",
    (
        "Der Steg der Stütze ist weich und dreht mit: die Querkraft eines Fahnenblechs biegt ihn "
        "nicht. Ihr Moment tragen seine Schrauben, dafür liegt sein Gelenk «An der Naht» oder ist "
        "«Beides»."):
        (
            "[Steg:Le] [Stütze:du] est souple et tourne avec : [Querkraft:le] d’[Fahnenblech:un] "
            "ne la fléchit pas. Son [Moment:sg] est repris par [Schraube:les] ; l’articulation "
            "doit donc y être « À [Naht:le] » ou « Les deux »."),
    "Der Steg zwischen den Flanschen": "[Steg:Le] entre [Flansch:les]",
    "Der gemeinsame Teil drückt von beiden Seiten, der Rest von einer":
        "La part commune appuie des deux côtés, le reste d’un seul",
    "Der grösste Druck, als wäre er auf der ganzen Länge so gross; H zieht positiv":
        (
            "La plus grande compression, comme si elle était la même sur toute la longueur ; H est"
            " positif quand il tire"),
    "Die kürzere der beiden Längen, auf denen gedrückt wird":
        "La plus courte des deux longueurs sur lesquelles on appuie",
    "Druck von beiden Seiten": "Compression des deux côtés",
    "Enden des Blechs, hinter denen der Steg weitergeht, bis die Fliesslinien schliessen":
        (
            "Extrémités [Blech:du] au-delà desquelles [Steg:le] continue jusqu’à ce que les lignes"
            " de plastification se ferment"),
    "Fliesslinien um das Blech, an den Flanschen gelenkig":
        "Lignes de plastification autour [Blech:du], articulées [Flansch:aux]",
    "Länge, auf der der Steg trägt": "Longueur sur laquelle [Steg:le] porte",
    "Längs zum Flansch": "Le long [Flansch:du]",
    "Quer zum Flansch, am stärker belasteten Ende":
        "Perpendiculairement [Flansch:au], à l’extrémité la plus chargée",
    (
        "So weit trägt der Steg über das Blech hinaus mit: 5 · t_f, höchstens bis zum Ende der "
        "Stütze und bis zur halben Lücke zum nächsten Anschluss"):
        (
            "Jusqu’où [Steg:le] participe au-delà [Blech:du] : 5 · t_f, au plus jusqu’à "
            "l’extrémité [Stütze:du] et jusqu’à la moitié du vide vers le raccord suivant"),
    "Steg hinter einem Blech": "[Steg:Sg] derrière [Blech:un]",
    "Vom Blech bis zum Flansch": "[Blech:Du] jusqu’[Flansch:au]",
    "Was quer am Steg zieht, das Moment als gleich grosse Kraft auf der ganzen Länge":
        (
            "Ce qui tire perpendiculairement [Steg:au], [Moment:le] comme force uniforme sur toute"
            " la longueur"),
    "Wie ein geschraubter Anschluss den Flansch oder den Steg der Stütze örtlich biegt.":
        (
            "La manière dont un raccord boulonné fléchit localement [Flansch:le] ou [Steg:le] "
            "[Stütze:du]."),
    "Zug am Steg gegen seine Biegung": "Traction sur [Steg:le] contre sa [Biegung:sg]",
    "{name}, Fliessen": "{name}, écoulement",
    "{name}, z = {z:.0f} mm": "{name}, z = {z:.0f} mm",
    "Blech am Steg": "[Blech:Sg] sur [Steg:le]",
    "biegt ihn zwischen den Flanschen: eine Strebe gehört darum an den Flansch, wo es geht":
        (
            "la fléchit entre [Flansch:les] : une diagonale va donc sur [Flansch:le] quand c’est "
            "possible"),
    "Druck gegen das Ausweichen des Stegs": "Compression contre le dérobement [Steg:du]",
    "Druckspannung der Stütze in diesem Flansch, bezogen auf f_yd":
        "[Spannung:Sg] de compression [Stütze:du] dans cette [Flansch:sg], rapportée à f_yd",
    "Fliessmoment des Stegs je Länge, neben der Längsspannung":
        "[Moment:Sg] d’écoulement [Steg:du] par longueur, à côté [Spannung:du] longitudinale",
    "Längsspannung der Stütze an dieser Stelle, bezogen auf f_yd":
        "[Spannung:Sg] longitudinale [Stütze:du] à cet endroit, rapportée à f_yd",
    "{name}, Ausweichen": "{name}, dérobement",
    (
        "Verbindungen aus diesem Projekt: Fahnenblech, kurze Stirnplatte, Winkelanschluss, Stab "
        "oder Rohr an Knotenblech oder Rahmenknoten. Jede weist sich bei sich nach"):
        (
            "Assemblages de ce [Projekt:sg] : [Fahnenblech:sg], [Stirnplatte:sg] courte, "
            "[Winkelprofil:pl] à l’[Steg:sg], [Stab:sg] ou [Rohr:sg] sur [Knotenblech:sg] ou "
            "[Rahmenknoten:sg]. Chacun est vérifié pour lui-même"),
    "Bezogene Schlankheit des Blechs quer zu seiner Ebene":
        "[Schlankheit:Sg] réduit [Blech:du] perpendiculairement à son plan",
    "Das Blech ist nicht gedrückt.": "[Blech:Le] n’est pas comprimée.",
    (
        "Der Stab liegt nur auf einer Seite des Blechs und biegt es unter Druck quer – das ist "
        "hier nicht geprüft. Mit einem Stab auf beiden Seiten geht der Nachweis."):
        (
            "[Stab:Le] n’est que d’un côté [Blech:du] et la fléchit hors de son plan en "
            "compression – ce n’est pas vérifié ici. Avec [Stab:un] de chaque côté, [Nachweis:le] "
            "fonctionne."),
    "Druckspannung im Streifen am Anfang des Stabs":
        "[Spannung:Sg] de compression dans la bande au début [Stab:du]",
    "Druckspannung, bei der es knickt": "[Spannung:Sg] de compression à laquelle elle flambe",
    "Freies Blech zwischen der Naht und dem Stab, in seiner Achse":
        "[Blech:Sg] libre entre [Naht:le] et [Stab:le], dans son [Achse:sg]",
    "Knicken des Knotenblechs": "[Knicken:Sg] [Knotenblech:du]",
    "Knicklänge: das Ende des Stabs kann quer ausweichen":
        "[Knicklänge:Sg] : l’extrémité [Stab:du] peut se déplacer latéralement",
    (
        "die Normalkraft, Zug ist positiv. Unter Druck knickt vielleicht das Blech vor dem Stab: "
        "das ist gerechnet, wo der Stab es beidseits fasst. Das Knicken des Stabs prüft die App "
        "nicht"):
        (
            "[Normalkraft:le], positif en traction. En compression, [Blech:le] peut flamber avant "
            "[Stab:le] : c’est calculé là où [Stab:le] la tient des deux côtés. L’app ne vérifie "
            "pas [Knicken:le] [Stab:du]"),
    (
        "Alles geht durch die Stütze: ein Knotenblech, das auch an der Fussplatte angeschweisst "
        "ist, gibt ihr hier nichts direkt ab."):
        (
            "Tout passe par [Stütze:le] : [Knotenblech:un] soudé aussi à [Fussplatte:le] ne lui "
            "transmet ici rien directement."),
    (
        "Zwischen dem untersten Anschluss und der Fussplatte wirkt nichts: N und V bleiben gleich,"
        " M ändert sich um V mal die Höhe. Ob die Stütze dort dieses Moment trägt, prüft der Fuss "
        "nicht."):
        (
            "Rien n’agit entre le raccord le plus bas et [Fussplatte:le] : N et V restent les "
            "mêmes, M varie de V fois la hauteur. Le pied ne vérifie pas si [Stütze:le] y reprend "
            "[Moment:le] correspondant."),
    "dasselbe Profil und derselbe Stahl wie im Knoten":
        "le même [Profil:sg] et le même acier que dans [Knoten:le]",
    (
        "die Querkraft unter dem Knoten gibt bis zur Fussplatte ein Moment: je höher er sitzt, "
        "desto grösser"):
        (
            "[Querkraft:le] sous [Knoten:le] donne [Moment:un] jusqu’à [Fussplatte:le] : plus il "
            "est haut, plus il est grand"),
    "jede Kombination des Knotens gilt auch hier, unter demselben Namen":
        "chaque combinaison [Knoten:du] vaut aussi ici, sous le même nom",
    (
        "wo die Unterkante der Fussplatte liegt, im selben Mass wie die Höhen im Knoten. Tiefer "
        "als alles, was dort sitzt, und die Dicke der Platte dazu"):
        (
            "où se trouve la face inférieure [Fussplatte:du], mesurée comme les hauteurs dans "
            "[Knoten:le]. Plus bas que tout ce qui s’y trouve, plus l’épaisseur [Fussplatte:du]"),
    "Aus dem Stahlknoten kommt keine Kombination.":
        "Aucune combinaison ne vient [Knoten:du] en acier.",
    (
        "Aus dem Stahlknoten «{system}»: je Kombination, was unter seinem untersten Anschluss in "
        "der Stütze bleibt, bis zur Unterkante der Fussplatte. Jede ist eine Kombination dieses "
        "Fusses."):
        (
            "Depuis [Knoten:le] en acier « {system} » : pour chaque combinaison, ce qui reste dans"
            " [Stütze:le] sous son raccord le plus bas, jusqu’à la face inférieure "
            "[Fussplatte:du]. Chacune est une combinaison de ce pied."),
    "Kräfte aus dem Stahlknoten": "Forces issues [Knoten:du] en acier",
    (
        "Streben oder Träger gleich über der Fussplatte: der Stahlknoten zählt sie zusammen, und "
        "der Fuss bekommt, was in der Stütze bleibt"):
        (
            "des diagonales ou [Träger:des] juste au-dessus [Fussplatte:du] : [Knoten:le] en acier"
            " les additionne, et le pied reçoit ce qui reste dans [Stütze:le]"),
    "Am Ende des Stabs gilt ein Teil: halb am Rand, ganz ab seiner halben Höhe":
        (
            "À l’extrémité [Stab:du], une partie compte : la moitié [Rand:au], le tout dès la "
            "moitié de sa hauteur"),
    "Am Loch gilt der kleinere Wert": "Au trou, la plus petite valeur compte",
    "An der am stärksten beanspruchten Stelle: x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm":
        "À l’endroit le plus sollicité : x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm",
    "Beide Richtungen zusammen, quadratisch": "Les deux directions ensemble, au carré",
    "Beiwert für die Längsspannung im Stab":
        "Coefficient pour l’effort longitudinal dans [Stab:le]",
    "Berühren": "Se toucher",
    "Blech {b:.0f} × {t:.0f} mm": "[Blech:Sg] {b:.0f} × {t:.0f} mm",
    "Das Kippen hoher, schlanker Bleche unter Biegung.":
        "[Kippen:Le] des [Blech:pl] hautes et élancées en [Biegung:sg].",
    "Das Knicken und Kippen der Stäbe: hier zählen nur ihre Querschnitte am Knoten.":
        (
            "[Knicken:Le] et [Kippen:le] des [Stab:pl] : ici, seules leurs [Querschnitt:pl] près "
            "[Knoten:du] comptent."),
    "Das andere Ende": "L’autre extrémité",
    (
        "Der Block, der gegen den Rand hin ausreisst: gezogen zwischen den {n} "
        "{n:Schraube|Schrauben} einer Reihe, geschert auf beiden Seiten"):
        (
            "Le bloc qui s’arrache vers [Rand:le] : tendu entre {n:le|les} {n} "
            "{n:[Schraube:sg]|[Schraube:pl]} d’une rangée, cisaillé des deux côtés"),
    "Der Streifen ohne seine Löcher": "La bande sans ses trous",
    "Der grösste Druck an seinem Rand, als stünde das ganze Blech unter ihm":
        "La plus grande compression à son [Rand:sg], comme si toute [Blech:le] la subissait",
    "Der grösste Druck, als wäre er auf der ganzen Länge so gross":
        "La plus grande compression, comme si elle valait autant sur toute la longueur",
    "Der volle Streifen": "La bande entière",
    "Die Kraft greift neben der Ebene des Blechs an und biegt es quer":
        "La force agit à côté du plan [Blech:du] et la fléchit latéralement",
    "Die Schrauben stehen {ist:.0f} mm auseinander; {groesse} braucht mindestens {soll:.0f} mm.":
        (
            "[Schraube:Les] sont à {ist:.0f} mm les uns des autres ; {groesse} exige au moins "
            "{soll:.0f} mm."),
    "Die Teile: x nach rechts, y vom Betrachter weg, z nach oben":
        "Les pièces : x vers la droite, y s’éloignant de l’observateur, z vers le haut",
    "Druck und Biegung zusammen, mit ω = 1": "Compression et [Biegung:sg] ensemble, avec ω = 1",
    "Druckspannung im Streifen": "Compression par surface dans la bande",
    "Durch Steg oder Blech": "À travers [Steg:sg] ou [Blech:sg]",
    "Durch einen Flansch": "À travers [Flansch:un]",
    "Ein I-Profil oder ein Rechteckrohr aus der Tabelle":
        "[Profil:Un] en I ou [Profil:un] creux rectangulaire du tableau",
    "Ein rechteckiges Blech": "[Blech:Un] rectangulaire",
    "Eindeutig": "Univoque",
    "Elastisches Widerstandsmoment, in der Ebene des Stegs oder Blechs":
        "[Widerstandsmoment:Sg] élastique, dans le plan [Steg:du] ou [Blech:du]",
    "Elastisches Widerstandsmoment, quer dazu":
        "[Widerstandsmoment:Sg] élastique, perpendiculairement",
    "Enden des Blechs, hinter denen die Wand weitergeht, bis die Fliesslinien schliessen":
        (
            "Extrémités [Blech:du] au-delà desquelles la face continue jusqu’à ce que les lignes "
            "de plastification se ferment"),
    "Flansch": "[Flansch:Sg]",
    "Fliesslinien um das Blech, an den Rändern der Wand gelenkig":
        "Lignes de plastification autour [Blech:du], articulées aux [Rand:pl] de la face",
    "Fliessmoment der Wand je Länge, neben der Längsspannung":
        "[Moment:Sg] plastique de la face par longueur, à côté de l’effort longitudinal",
    "Gleichgewicht": "[Gleichgewicht:Sg]",
    "In der Höhe des Profils": "Dans la hauteur [Profil:du]",
    "In der Längsrichtung des Schraubenbilds": "Dans la longueur [Schraubenbild:du]",
    "In ihrer Achse": "Dans son [Achse:sg]",
    (
        "In «{teil}» sind die Schrauben {ist:.0f} mm vom Rand; {groesse} braucht mindestens "
        "{soll:.0f} mm."):
        (
            "Dans « {teil} », [Schraube:les] sont à {ist:.0f} mm [Rand:du] ; {groesse} exige au "
            "moins {soll:.0f} mm."),
    "Je Länge, elastisch: r ab der Mitte, alle Nähte gleich steif":
        "Par longueur, élastique : r depuis le centre, toutes les [Naht:pl] également rigides",
    "Je Schraube, elastisch: r ab der Mitte, alle Schrauben gleich steif":
        (
            "Par [Schraube:sg], élastique : r depuis le centre, tous les [Schraube:pl] également "
            "rigides"),
    "Kehlnaht {a:.0f} mm, zusammen {l:.0f} mm lang":
        "[Kehlnaht:Sg] {a:.0f} mm, longue de {l:.0f} mm au total",
    "Kehlnähte an den Kanten eines Teils": "[Kehlnaht:Pl] aux [Kante:pl] d’une pièce",
    "Knicken der Bleche": "[Knicken:Sg] des [Blech:pl]",
    "Knicklänge: das eine Ende kann quer ausweichen":
        "[Knicklänge:Sg] : une extrémité peut se déplacer latéralement",
    "Kraft gegen Widerstand der Naht": "Force contre [Widerstand:sg] [Naht:du]",
    "Kraft gegen Widerstand der Wand": "Force contre [Widerstand:sg] de la face",
    "Kraft quer zur Wand gegen ihre Biegung":
        "Force perpendiculaire à la face contre sa [Biegung:sg]",
    "Kritische Spannung": "[Spannung:Sg] critique",
    "Lochleibung gegen ihren Widerstand": "[Lochleibung:Sg] contre sa [Widerstand:sg]",
    "Länge aller Nähte dieser Fuge": "Longueur de toutes les [Naht:pl] de cette liaison",
    "Längs, an der oberen Kante eines Blechs": "En long, à [Kante:le] supérieure d’[Blech:un]",
    "Längs, an der unteren Kante eines Blechs": "En long, à [Kante:le] inférieure d’[Blech:un]",
    "Längsspannung des Stabs an dieser Stelle, bezogen auf f_yd":
        "[Spannung:Sg] longitudinale [Stab:du] à cet endroit, rapportée à f_yd",
    "Längsspannung, alles zusammen": "[Spannung:Sg] longitudinale, tout ensemble",
    "Moment um die Kante des Blechs, ohne das aus dem Versatz gezogener Bleche":
        (
            "[Moment:Sg] autour de [Kante:le] [Blech:du], sans celui du décalage de [Blech:pl] "
            "tendues"),
    "Moment, das am einen Ende des Blechs zieht und am andern drückt":
        "[Moment:Sg] qui tire à une extrémité [Blech:du] et pousse à l’autre",
    "Moment, das den Steg oder das Blech in seiner Ebene biegt":
        "[Moment:Sg] qui fléchit [Steg:le] ou [Blech:le] dans son plan",
    "Moment, das den Teil verdreht": "[Moment:Sg] qui tord la pièce",
    "Moment, das ihn quer dazu biegt": "[Moment:Sg] qui la fléchit perpendiculairement",
    "Naht": "[Naht:Sg]",
    (
        "Ob sich Teile durchdringen, und ob man die Schrauben anziehen und die Nähte schweissen "
        "kann."):
        (
            "Si des pièces se pénètrent, et si l’on peut serrer [Schraube:les] et exécuter les "
            "[Naht:pl]."),
    "Ohne das Moment aus dem Versatz der Bleche: sie werden gezogen und richten sich auf.":
        "Sans [Moment:le] dû au décalage des [Blech:pl] : elles sont tirées et se redressent.",
    "Quer dazu": "Perpendiculairement",
    (
        "Quer zum Flansch, am stärker belasteten Ende; ein Moment um die Kante biegt den Steg "
        "plastisch"):
        (
            "Perpendiculairement à [Flansch:le], à l’extrémité la plus chargée ; [Moment:un] "
            "autour de [Kante:le] fléchit [Steg:le] plastiquement"),
    "Quer zum Steg eines Profils oder zur Fläche eines Blechs":
        "Perpendiculairement à [Steg:le] d’[Profil:un] ou à la surface d’[Blech:un]",
    (
        "Quer zur Achse der am stärksten belasteten Schraube: x = {x:.0f}, y = {y:.0f}, z = "
        "{z:.0f} mm"):
        (
            "Perpendiculairement à [Achse:le] [Schraube:du] le plus chargé : x = {x:.0f}, y = "
            "{y:.0f}, z = {z:.0f} mm"),
    "Querkraft längs des Stegs oder Blechs": "[Querkraft:Sg] le long [Steg:du] ou [Blech:du]",
    "Querkraft quer zum Steg oder Blech": "[Querkraft:Sg] perpendiculaire [Steg:au] ou [Blech:au]",
    "Rings um das Ende, an dem sein Punkt x, y, z liegt":
        "Tout autour de l’extrémité où se trouve son point x, y, z",
    "Rings um das andere Ende": "Tout autour de l’autre extrémité",
    "Riss und Fliessen neben den Fugen": "Déchirure et plastification à côté des liaisons",
    "Schrauben an «{teil}»: eine liegt neben seiner Wand.":
        "[Schraube:Pl] sur « {teil} » : l’un est à côté de sa face.",
    "Schrauben an «{teil}»: eine trifft «{an}» nicht, oder schräg.":
        "[Schraube:Pl] sur « {teil} » : l’un manque « {an} », ou le touche en biais.",
    "Schrauben an «{teil}»: nicht alle gehen durch dieselben Wände.":
        "[Schraube:Pl] sur « {teil} » : tous ne traversent pas les mêmes faces.",
    "Schrauben an «{teil}»: «{an}» liegt dort nicht an, sondern {luft:.1f} mm daneben.":
        "[Schraube:Pl] sur « {teil} » : « {an} » n’y touche pas, mais se trouve à {luft:.1f} mm.",
    "Schrauben durch beide Teile": "[Schraube:Pl] à travers les deux pièces",
    "Abscheren gegen Scherwiderstand": "[Schub:Sg] contre la [Widerstand:sg] correspondante",
    "Abscheren und Zug zusammen": "[Schub:Sg] et traction ensemble",
    "Schnitte der Teile": "Les pièces en leurs points critiques",
    "Schub in der Wand auf beiden Seiten der Naht":
        "[Schub:Sg] dans la face des deux côtés [Naht:du]",
    "Schubfläche des Stegs oder Blechs": "Aire de [Schub:sg] [Steg:du] ou [Blech:du]",
    "Schubfläche quer zum Steg oder Blech":
        "Aire de [Schub:sg] perpendiculaire [Steg:au] ou [Blech:au]",
    "Schubspannung, alles zusammen": "[Schubspannung:Sg], tout ensemble",
    "So breit ist die Wand zwischen dem, was sie hält": "Largeur de la face entre ce qui la tient",
    "So weit trägt der Steg über das Blech hinaus mit: 5 · t_f, höchstens bis zum Ende des Stabs":
        (
            "Jusque-là, [Steg:le] participe au-delà [Blech:du] : 5 · t_f, au plus jusqu’à "
            "l’extrémité [Stab:du]"),
    "Streifen, auf den sich die Kraft unter 30° ausbreitet":
        "Bande sur laquelle la force se diffuse à 30°",
    (
        "Streifen, auf den sich die Kraft unter 30° ausbreitet: {w:.0f} mm breit am Anfang, über "
        "{l:.0f} mm, höchstens so breit wie die Wand"):
        (
            "Bande sur laquelle la force se diffuse à 30° : large de {w:.0f} mm au début, sur "
            "{l:.0f} mm, au plus aussi large que la face"),
    (
        "Stäbe und Bleche selbst im Raum hinlegen und mit Nähten und Schrauben verbinden: für "
        "Knoten, die es hier nicht fertig gibt"):
        (
            "Placer soi-même des [Stab:pl] et des [Blech:pl] dans l’espace et les relier par des "
            "[Naht:pl] et des [Schraube:pl] : pour des [Knoten:pl] qui n’existent pas tout faits "
            "ici"),
    (
        "Teile, die verbunden sind, liegen aneinander. Ein Blech von 12 mm neben einem von 10 mm "
        "steht darum 11 mm daneben"):
        (
            "Des pièces reliées se touchent. [Blech:Un] de 12 mm à côté d’une de 10 mm est donc "
            "décalée de 11 mm"),
    "Um die Achse": "Autour de [Achse:le]",
    "Vom Blech bis dorthin, als stünde es in der Mitte":
        "[Blech:Du] jusque-là, comme si elle était au milieu",
    "Wand hinter einem Blech": "Face derrière [Blech:un]",
    "Wand|stahlbau": "Face",
    "Was an den Enden wirkt, in den Achsen des Teils, x ab seinem Anfang":
        "Ce qui agit aux extrémités, dans les [Achse:pl] de la pièce, x depuis son début",
    "Was die Fuge in dieser Richtung auf die Wand gibt":
        "Ce que la liaison apporte à la face dans cette direction",
    "Was die Fuge überträgt, in ihrer Mitte x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm":
        "Ce que la liaison transmet, en son centre x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm",
    "Was die Schraube bei x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm auf den Rand des Lochs drückt":
        (
            "Ce que [Schraube:le] en x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm presse contre "
            "[Rand:le] du trou"),
    (
        "Was durch einen Schnitt geht, sagt das Gleichgewicht der losen Seite: jede Fuge greift an"
        " ihren Teilen in einem Punkt an, in ihrer Mitte."):
        (
            "Ce qui passe par une coupure résulte de [Gleichgewicht:le] du côté libre : chaque "
            "liaison agit sur ses pièces en un point, son centre."),
    "Was quer an der Wand zieht oder drückt, die Momente als gleich grosse Kräfte":
        (
            "Ce qui tire ou pousse perpendiculairement à la face, les [Moment:pl] comme forces "
            "équivalentes"),
    "Was sie verbindet, und ob das Gleichgewicht allein die Kraft darin sagt":
        "Ce qui les relie, et si [Gleichgewicht:le] suffit à donner la force qui y passe",
    "Weitere Kräfte": "Autres forces",
    "Wie sehr jede Stelle ausgenützt ist": "À quel point chaque endroit est sollicité",
    "Wie sehr sich der Knoten verformt und dreht.": "De combien [Knoten:le] se déforme et tourne.",
    "Wie ungleich eine Kraft in einem Teil steht, das nur an seinen Rändern geschweisst ist.":
        "L’inégale répartition d’une force dans une pièce soudée seulement à ses [Rand:pl].",
    "Wo sein Punkt x, y, z liegt": "Où se trouve son point x, y, z",
    "Womit": "Avec quoi",
    "Woraus": "En quoi",
    "Zeigt nach x, y, z": "Dirigé vers x, y, z",
    "Zugwiderstand einer Schraube": "[Widerstand:Sg] à la traction d’[Schraube:un]",
    "Zusammen, unabhängig von der Richtung": "Ensemble, quelle que soit la direction",
    "Zwei Wege": "Deux chemins",
    "an den übrigen Enden, je zu einer Kombination":
        "aux autres extrémités, chacune pour une combinaison",
    "die Querkraft in der Höhe des Querschnitts, nach unten positiv":
        "[Querkraft:le] dans la hauteur [Querschnitt:du], positif vers le bas",
    "ein Ende, meist das untere der Stütze. Es nimmt alles auf, was an den anderen wirkt":
        (
            "une extrémité, le plus souvent celle du bas [Stütze:du]. Elle reprend tout ce qui "
            "agit aux autres"),
    (
        "ein Stab oder ein Blech, gerade, mit einem Anfang und einem Ende. Ein Stab reicht nur so "
        "weit, wie er im Bild zu sehen sein soll"):
        (
            "[Stab:un] ou [Blech:un], droite, avec un début et une fin. [Stab:Un] ne va que "
            "jusqu’où elle doit se voir sur l’image"),
    (
        "gehen durch beide Teile. Ihr Bild misst sich am ersten: x ab seinem Anfang, e neben "
        "seiner Achse"):
        (
            "traversent les deux pièces. Leur disposition se mesure sur la première : x depuis son"
            " début, e à côté de son [Achse:sg]"),
    (
        "hängt ein Teil doppelt, sagt das Gleichgewicht allein nicht, wie viel wo durchgeht. Diese"
        " Fugen bleiben offen"):
        (
            "si une pièce est tenue deux fois, [Gleichgewicht:le] seul ne dit pas combien passe "
            "où. Ces liaisons restent ouvertes"),
    "ihre V, N und M wirken am gewählten Ende": "leurs V, N et M agissent à l’extrémité choisie",
    "in den Achsen des Teils: N zieht positiv, V_z drückt nach unten, M_y zieht unten":
        (
            "dans les [Achse:pl] de la pièce : N positif en traction, V_z pousse vers le bas, M_y "
            "tend le bas"),
    "je Kombination, was am gewählten Ende wirkt, in den Achsen dieses Teils":
        "par combinaison, ce qui agit à l’extrémité choisie, dans les [Achse:pl] de cette pièce",
    (
        "läuft an den gewählten Kanten des ersten Teils, beidseitig, und nur, wo dort das zweite "
        "anliegt"):
        (
            "court le long des [Kante:pl] choisies de la première pièce, des deux côtés, et "
            "seulement là où la seconde la touche"),
    "mit Zug unten positiv": "positif avec traction en bas",
    "noch nicht gewählt, welches Ende gehalten ist": "l’extrémité tenue n’est pas encore choisie",
    (
        "was in der Stütze weitergeht, etwa die Last von oben, gehört als weitere Kraft an ihr "
        "oberes Ende"):
        (
            "ce qui continue dans [Stütze:le], par exemple [Last:le] venant d’en haut, se met "
            "comme autre force à son extrémité supérieure"),
    "wo die Mitte seines Querschnitts anfängt: x nach rechts, y vom Betrachter weg, z nach oben":
        (
            "où commence le centre de sa [Querschnitt:sg] : x vers la droite, y s’éloignant de "
            "l’observateur, z vers le haut"),
    (
        "wo ein Träger gelenkig sitzt, ist sein Moment null. Dort gelten V und N: der Abstand vom "
        "Ende rückt sie bis zum Gelenk"):
        (
            "où [Träger:un] est articulée, son [Moment:sg] est nul. V et N y valent : la distance "
            "à l’extrémité les amène jusqu’à [Gelenk:le]"),
    "{fuge}: der Streifen in «{teil}»": "{fuge} : la bande dans « {teil} »",
    (
        "{namen} {n:hängt|hängen} noch nicht am gehaltenen Teil – eine Naht oder Schrauben "
        "dazwischen setzen"):
        (
            "{namen} {n:n’est|ne sont} pas encore {n:reliée|reliées} à la pièce tenue – mettre "
            "[Naht:un] ou des [Schraube:pl] entre les deux"),
    "{name}, Ausweichen des Stegs": "{name}, dérobement [Steg:du]",
    "{name}, Biegung der Wand": "{name}, [Biegung:sg] de la face",
    "{name}, Fliessen des Stegs": "{name}, plastification [Steg:du]",
    "{name}, Schub neben der Naht": "{name}, [Schub:sg] à côté [Naht:du]",
    "{n} {n:Schraube|Schrauben} {name}": "{n} {n:[Schraube:sg]|[Schraube:pl]} {name}",
    "{ort}, ohne die Löcher": "{ort}, sans les trous",
    "{teil} an {an}": "{teil} sur {an}",
    "{teil}, zwischen {von:.0f} und {bis:.0f} mm": "{teil}, entre {von:.0f} et {bis:.0f} mm",
    "{teil}, {x:.0f} mm vom Anfang": "{teil}, à {x:.0f} mm du début",
    (
        "«{name}»: die Kraft hat hier zwei Wege. Wie sie sich teilt, sagt das Gleichgewicht allein"
        " nicht."):
        (
            "« {name} » : la force a ici deux chemins. [Gleichgewicht:Le] seul ne dit pas comment "
            "elle se partage."),
    (
        "«{name}»: die Naht liegt auf einer einzigen Linie und trägt um sie kein Moment. Eine "
        "zweite Kante schweissen."):
        (
            "« {name} » : [Naht:le] est sur une seule ligne et ne reprend [Moment:aucun] autour "
            "d’elle. Souder une deuxième [Kante:sg]."),
    (
        "«{name}»: die Schrauben stehen in einer einzigen Linie und tragen um sie kein Moment. "
        "Eine zweite Reihe setzen."):
        (
            "« {name} » : [Schraube:les] sont sur une seule ligne et ne reprennent [Moment:aucun] "
            "autour d’elle. Ajouter une deuxième rangée."),
    (
        "«{name}»: die Schrauben ziehen an den Blechen und biegen sie. Was die Bleche dabei tragen"
        " und wie viel Kraft das den Schrauben zusätzlich bringt, ist nicht geprüft."):
        (
            "« {name} » : [Schraube:les] tirent sur les [Blech:pl] et les fléchissent. Ce que les "
            "[Blech:pl] supportent alors et la force que cela ajoute dans [Schraube:les] ne sont "
            "pas vérifiés."),
    (
        "«{name}»: eine Kraft trifft quer auf «{teil}». Wie sie sich dort örtlich verteilt, ist "
        "nicht geprüft."):
        (
            "« {name} » : une force arrive perpendiculairement sur « {teil} ». Sa répartition "
            "locale à cet endroit n’est pas vérifiée."),
    "«{name}»: eine einzelne Schraube trägt kein Moment. Mindestens zwei setzen.":
        "« {name} » : un seul [Schraube:sg] ne reprend [Moment:aucun]. En mettre au moins deux.",
    "«{teil}» ist ein Stab: Nähte längs «Oben» und «Unten» gibt es nur an einem Blech.":
        (
            "« {teil} » est [Stab:un] : les [Naht:pl] le long de « Haut » et « Bas » n’existent "
            "que sur [Blech:un]."),
    (
        "«{teil}» liegt mit seiner Kante «{kante}» nicht an «{an}» an: dort braucht eine Naht "
        "mindestens {ab:.0f} mm."):
        (
            "« {teil} » ne touche pas « {an} » par son [Kante:sg] « {kante} » : [Naht:un] y exige "
            "au moins {ab:.0f} mm."),
    "«{teil}»: noch keine Kante für die Naht gewählt.":
        "« {teil} » : aucune [Kante:sg] encore choisie pour [Naht:le].",
    (
        "α ist die Steigung, φ die Drehung im Grundriss. Mit α = 90° steht eine Stütze, ihr Steg "
        "in der Bildebene"):
        (
            "α dit combien elle monte, φ de combien elle est tournée en plan. Avec α = 90°, "
            "[Stütze:un] est debout, son [Steg:sg] dans le plan de l’image"),
    "Widerstand gegen Verdrehen: Moment durch Schubspannung":
        "[Widerstand:Sg] à la [Torsion:sg] : [Moment:sg] divisé par [Schubspannung:sg]",
    (
        "«{teil}» ist hier Klasse 4: sein Blech beult, bevor es fliesst. Das rechnet die App "
        "«Querschnittsanalyse», dieser Nachweis nicht."):
        (
            "« {teil} » est ici de type 4 : sa [Blech:sg] se dérobe avant de plastifier. L’app "
            "« [Querschnittsanalyse:Sg] » le calcule, pas ce contrôle-ci."),
    "ρ dreht den Querschnitt: ein Blech, das ungedreht steht, liegt mit ρ = 90° flach":
        (
            "ρ tourne [Querschnitt:le] : [Blech:un] qui est debout sans être tournée est à plat "
            "avec ρ = 90°"),
    "Streifen um die Schrauben: neben den äussersten je 1.5 · d_0, höchstens bis zum Rand":
        (
            "Bande autour des [Schraube:pl] : 1.5 · d_0 de chaque côté des extrêmes, au plus "
            "jusqu’[Rand:au]"),
    (
        "Der Block, der bis zum Rand neben den Schrauben abreisst und nur auf einer Seite geschert"
        " ist"):
        (
            "Le bloc qui s’arrache jusqu’[Rand:au] à côté des [Schraube:pl] et n’est cisaillé que "
            "d’un côté"),
    (
        "Die Löcher liegen neben der Mitte: die Schwerachse rückt um {x:.1f} mm, und die Momente "
        "gelten um sie."):
        (
            "Les [Aussparung:pl] sont à côté du milieu : [Schwerachse:le] se déplace de {x:.1f} "
            "mm, et les [Moment:pl] se rapportent à lui."),
    (
        "Zieht eine Kraft an zwei Blechen, die flach aufeinander liegen, richten sie sich auf: ihr"
        " Versatz biegt sie dann nicht quer. Drückt sie, zählt er ganz. Ein eigenes Moment zählt "
        "immer."):
        (
            "Si une force tire sur deux [Blech:pl] posées à plat l’une sur l’autre, elles se "
            "redressent : leur décalage ne les fléchit alors pas latéralement. Si elle pousse, il "
            "compte entièrement. [Moment:Un] propre compte toujours."),
    "{teil}, so breit wie die Naht an «{an}»": "{teil}, aussi large que [Naht:le] à « {an} »",
    "{teil}, zwischen {von:.0f} und {bis:.0f} mm über dem unteren Rand":
        "{teil}, entre {von:.0f} et {bis:.0f} mm au-dessus [Rand:du] inférieur",
    "{teil}, {x:.0f} mm über dem unteren Rand":
        "{teil}, à {x:.0f} mm au-dessus [Rand:du] inférieur",
    (
        "«{name}»: das Blech ist fast so breit wie die Wand, auf der es steht. Was dann ihre "
        "Ränder tragen, ist nicht geprüft."):
        (
            "« {name} » : [Blech:le] est presque aussi large que la face sur laquelle elle "
            "s’appuie. Ce que portent alors les [Rand:pl] de cette face n’est pas vérifié."),
    (
        "«{name}»: eine Kraft geht in den Rand von «{teil}». Wie sie sich von dort verteilt, ist "
        "nicht geprüft."):
        (
            "« {name} » : une force entre dans [Rand:le] de « {teil} ». Sa répartition à partir de"
            " là n’est pas vérifiée."),
    (
        "«{teil}» liegt an «{an}» nur zum Teil an. Wie viel sein Querschnitt dort noch trägt, ist "
        "nicht geprüft."):
        (
            "« {teil} » ne touche « {an} » qu’en partie. Ce que sa [Querschnitt:sg] y porte encore"
            " n’est pas vérifié."),
    (
        "Von der Stelle, die es hält, so weit der Druck reicht, mit den gedrückten Blechen, die in"
        " seiner Ebene anschliessen"):
        (
            "Depuis l’endroit qui la tient, aussi loin que va la compression, avec les [Blech:pl] "
            "comprimées attenantes dans son plan"),
    "Am Halt": "À l’appui",
    "stossartig": "de type choc",
    "Am meisten bekommt eine Schraube in «{name}»: {F}, mit {M} in den Schrauben.":
        (
            "[Schraube:Le] le plus sollicité l’est dans « {name} » : {F}, avec {M} dans "
            "[Schraube:les]."),
    "Der Hebelarm von der Naht zu den Schrauben ist {z}.":
        "[Hebelarm:Le] entre [Naht:le] et [Schraube:les] est de {z}.",
    (
        "Hervorgehoben ist die Fläche, die drückt: neben Flansch und Steg reicht sie höchstens {c}"
        " weit."):
        (
            "L’aire qui appuie est mise en évidence : à côté [Flansch:du] et [Steg:du], elle "
            "s’étend sur {c} au plus."),
    "In der Mitte belastet trägt sie {N}.": "Chargée au milieu, elle porte {N}.",
    (
        "Die strichpunktierte Linie ist die Systemlinie. An der hintersten Schraube trägt das "
        "Knotenblech auf der Breite {b}."):
        (
            "La ligne en trait mixte est [Systemlinie:le]. Au droit [Schraube:du] le plus en "
            "arrière, [Knotenblech:le] porte sur la largeur {b}."),
    "Am meisten bekommt eine Schraube in «{name}»: {F}.":
        "[Schraube:Un] reçoit le plus dans « {name} » : {F}.",
    "Die Platte ist {b} breit und kragt neben dem Steg {a} bis zu den Schrauben aus.":
        (
            "[Stirnplatte:Le] a une largeur de {b} et dépasse de {a} à côté [Steg:du] jusqu’aux "
            "[Schraube:pl]."),
    "Am Trägersteg bekommt eine Schraube am meisten in «{name}»: {F}, mit {M} in allen zusammen.":
        (
            "Sur [Steg:le] [Träger:du], [Schraube:un] reçoit le plus dans « {name} » : {F}, avec "
            "{M} dans tous ensemble."),
    (
        "Am tragenden Bauteil bekommt eine am meisten in «{name}»: {F}, mit {M} in den Schrauben "
        "eines Winkels."):
        (
            "Sur [Bauteil:le] porteur, il reçoit le plus dans « {name} » : {F}, avec {M} dans "
            "[Schraube:les] d’[Winkelprofil:un]."),
    "Am meisten bekommt ein Stift in «{name}»: {F}, mit {M} in allen zusammen.":
        "Une tige reçoit le plus dans « {name} » : {F}, avec {M} dans toutes ensemble.",
    "Der Hebelarm vom Gelenk zu den Stiften ist {z}.":
        "[Hebelarm:Le] entre [Gelenk:le] et les tiges est de {z}.",
    "Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen auf einer Seite.":
        (
            "[Schraube:Un] est le plus sollicité dans « {name} » : {F}, avec {M} dans tous ceux "
            "d’un côté."),
    (
        "Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu den Bolzen "
        "ist {z}."):
        (
            "La moitié droite de l’aboutage est représentée. [Hebelarm:Le] de son milieu "
            "[Schraube:aux] est de {z}."),
    "Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen zusammen.":
        "[Schraube:Un] est le plus sollicité dans « {name} » : {F}, avec {M} dans tous ensemble.",
    "Hervorgehoben ist die Fläche, die drückt: {b} breit und {l} lang.":
        "La surface qui appuie est mise en évidence : {b} de largeur et {l} de longueur.",
    "Hervorgehoben ist die Stirn, die drückt. Das Vorholz schert auf {a} ab.":
        "Le bout qui appuie est mis en évidence. Le débord cède par [Schub:sg] sur {a}.",
    "Am meisten Zug bekommen die Anker in «{name}»: {T_Ed} auf einer Seite, {F} je Anker.":
        (
            "[Ankerschraube:Les] reçoivent le plus de traction dans « {name} » : {T_Ed} d’un côté,"
            " {F} par [Ankerschraube:sg]."),
    "Hervorgehoben sind die Streifen, die unter den Flanschen drücken: jeder trägt {C}.":
        "En évidence, les bandes qui appuient sous [Flansch:les] : chacune porte {C}.",
    "Durch die Fuge gehen im Streifen {A}, auf alle Lagen zusammen.":
        "Dans la bande, {A} traversent le joint, toutes nappes confondues.",
    "Der Stützenschuh ist nicht gezeichnet: seine Form steht im Datenblatt.":
        "Le pied de poteau n’est pas dessiné : sa forme figure dans la fiche technique.",
    (
        "Hervorgehoben ist die Fläche, die drückt: neben der Stütze reicht sie höchstens {c} weit."
        " Sie trägt {N}."):
        (
            "En évidence, la surface qui appuie : à côté [Stütze:du], elle s’étend sur {c} au "
            "plus. Elle porte {N}."),
    "Unter der Schwelle tragen Mörtel und Beton {N} im Streifen.":
        "Sous [Schwelle:le], [Mörtel:sg] et [Beton:sg] portent {N} dans la bande.",
    "Die Anker sind nur angedeutet: ihre Form steht im Datenblatt.":
        "[Verankerung:Les] ne sont qu’indiqués : leur forme figure dans la fiche technique.",
    (
        "Am meisten bekommt ein Flansch des Trägers in «{name}»: {H}. Im Schubfeld der Stütze "
        "wirkt dann {V}."):
        (
            "C’est dans « {name} » qu’[Flansch:un] [Träger:du] reçoit le plus : {H}. Dans "
            "[Schubfeld:le] [Stütze:du] agit alors {V}."),
    (
        "Am meisten bekommen die Laschen an einem Flansch in «{name}»: {F}. Den Schrauben am Steg "
        "bleiben {V} und {M}."):
        (
            "[Lasche:Les] sur une [Flansch:sg] reçoivent le plus dans « {name} » : {F}. Il reste "
            "{V} et {M} pour [Schraube:les] sur [Steg:le]."),
    (
        "In «{name}» gehen {N} durch die Fuge von Stück zu Stück. Die Laschen halten quer {V} und "
        "tragen das Moment {M}."):
        (
            "Dans « {name} », {N} passe d’une pièce à l’autre par contact. [Lasche:Les] tiennent "
            "{V} transversalement et portent [Moment:le] {M}."),
    "Am meisten bekommen die Schrauben in «{name}»: {druck} Druck je Schraube.":
        "Les vis reçoivent le plus dans « {name} » : {druck} de compression par vis.",
    "Am meisten bekommen die Schrauben in «{name}»: {zug} Zug je Schraube.":
        "Les vis reçoivent le plus dans « {name} » : {zug} de traction par vis.",
    "Am meisten bekommen die Schrauben in «{name}»: {zug} Zug und {druck} Druck je Schraube.":
        (
            "Les vis reçoivent le plus dans « {name} » : {zug} de traction et {druck} de "
            "compression par vis."),
    (
        "Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit {M} in allen "
        "zusammen."):
        (
            "Les deux clous d’un endroit reçoivent le plus dans « {name} » : {F}, avec {M} dans "
            "tous ensemble."),
    "Der Hebelarm vom Gelenk zu den Nägeln ist {z}. Ein Nagel steckt {s} tief im Holz.":
        (
            "[Hebelarm:Le] entre [Gelenk:le] et les clous est de {z}. Un clou pénètre de {s} dans "
            "[Holz:le]."),
    (
        "Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit {M} in allen auf "
        "einer Seite."):
        (
            "Les deux clous d’un endroit reçoivent le plus dans « {name} » : {F}, avec {M} dans "
            "tous ceux d’un côté."),
    (
        "Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu den Nägeln "
        "ist {z}. Ein Nagel steckt {s} tief im Stab."):
        (
            "La moitié droite de l’aboutage est représentée. [Hebelarm:Le] de son milieu aux clous"
            " est de {z}. Un clou pénètre de {s} dans [Stab:le]."),
    (
        "Das Blechteil ist nur angedeutet: wie dick es ist und wo genau seine Nägel sitzen, steht "
        "im Datenblatt."):
        (
            "La pièce en [Blech:sg] n’est qu’esquissée : son épaisseur et la position exacte de "
            "ses clous figurent dans la fiche technique."),
    "Hervorgehoben ist die Fläche, die drückt: sie trägt {N}. Der Steg darüber leitet {F} ein.":
        (
            "L’aire qui appuie est mise en évidence : elle porte {N}. [Steg:Le] au-dessus "
            "introduit {F}."),
    (
        "In der Ansicht zeigt die Linie, wie die Last in die Stütze geht; oben hält sie das "
        "Zugband mit {A}. Die Bügel sind nicht gezeichnet."):
        (
            "Sur l’élévation, la ligne montre comment [Last:le] passe dans [Stütze:le] ; en haut, "
            "[Zugband:le] avec {A} la retient. Les [Bügel:pl] ne sont pas dessinés."),
    (
        "In der Ansicht zeigt die Linie, wie die Auflagerkraft nach oben zu den Bügeln geht. Diese"
        " haben zusammen {A}, das Zugband der Nase {B}. Die übrigen Bügel sind nicht gezeichnet."):
        (
            "Sur l’élévation, la ligne montre comment [Auflagerkraft:le] monte vers les "
            "[Bügel:pl]. Ceux-ci ont au total {A}, [Zugband:le] du nez {B}. Les autres [Bügel:pl] "
            "ne sont pas dessinés."),
    (
        "Im Schnitt zeigt die Linie, wo die Querkraft angreift. Die Bolzen halten {h} tief, und "
        "der Beton bricht mit ihnen bis {c} daneben aus."):
        (
            "Dans [Schnitt:le], la ligne montre où agit [Querkraft:le]. Les goujons tiennent à {h}"
            " de profondeur, et [Beton:le] s’arrache avec eux jusqu’à {c} à côté."),
    (
        "Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten ebenso auf der anderen Seite: "
        "die zwei Kräfte liegen {z} auseinander."):
        (
            "En haut, [Stütze:le] appuie contre [Wand:le] sur une hauteur de {h}, et de même en "
            "bas de l’autre côté : les deux forces sont distantes de {z}."),
    (
        "Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten geht die Kraft am Fuss in die "
        "Platte: die zwei liegen {z} auseinander."):
        (
            "En haut, [Stütze:le] appuie contre [Wand:le] sur une hauteur de {h} ; en bas, la "
            "force passe dans la [Platte:sg] au pied : les deux sont distantes de {z}."),
    "Unter dem Knoten wirkt in der Stütze {N}, zwischen den Anschlüssen höchstens {V}.":
        "Sous [Knoten:le], {N} agit dans [Stütze:le] ; entre les raccords, au plus {V}.",
    (
        "Die strichpunktierte Linie ist die Systemlinie. Am Anfang des Rohrs trägt das Knotenblech"
        " auf der Breite {b}."):
        (
            "La ligne en trait mixte est [Systemlinie:le]. Au début [Rohr:du], [Knotenblech:le] "
            "porte sur la largeur {b}."),
    "Am meisten geht in «{name}» durch eine Fuge: {F}.":
        "Dans « {name} », la plus grande force dans une liaison est {F}.",
}
