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
    "Anteil längs der Querkraft, aus V und M": "Composante le long [Querkraft:du], due à V et M",
    "Anteil längs des Trägers, aus N und M": "Composante le long [Träger:du], due à N et M",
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
        "Das Blech ist {h_p:.0f} mm hoch und passt so nicht zwischen die Flansche des {profil}: "
        "gerade ist der Steg über {platz:.0f} mm, ab {ab:.0f} mm unter der Oberkante."):
        (
            "[Blech:Le] mesure {h_p:.0f} mm de haut et n’entre pas ainsi entre [Flansch:les] du "
            "{profil} : [Steg:le] est droite sur {platz:.0f} mm, à partir de {ab:.0f} mm sous "
            "l’arête supérieure."),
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
    "{blech}: Lochleibung längs der Querkraft": "{blech} : [Lochleibung:sg] le long [Querkraft:du]",
    "{blech}: Lochleibung längs des Trägers": "{blech} : [Lochleibung:sg] le long [Träger:du]",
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
    "Abstand der Stabdübel längs der Faser": "Entraxe [Stabdübel:des] parallèlement au fil",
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
    "Das Holz ist dünn: es bricht, bevor sich der Stabdübel biegt.":
        "[Holz:Le] est mince : il rompt avant que [Stabdübel:le] ne plie.",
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
    "Der Stabdübel biegt sich, bevor das Holz bricht.":
        "[Stabdübel:Le] plie avant que [Holz:le] ne rompe.",
    "Des ganzen Anschlusses, mit der Holzfeuchte – für eine Feder im Balkensystem":
        (
            "De tout l’assemblage, avec l’humidité [Holz:du] – pour un ressort dans "
            "[Balkensystem:le]"),
    "Dicke des Mittelholzes": "Épaisseur [Holz:du] central",
    "Dicke des Seitenholzes": "Épaisseur [Holz:du] latéral",
    "Dicke eines Schlitzblechs": "Épaisseur d’[Schlitzblech:un]",
    "Die Stabdübel reichen über {anteil:.0f} % der Höhe: ab 70 % braucht es keine Verstärkung.":
        (
            "[Stabdübel:Les] s’étendent sur {anteil:.0f} % de la hauteur : à partir de 70 %, aucun"
            " renforcement n’est nécessaire."),
    (
        "Die Stabdübel reissen das Holz mit {F:.1f} kN quer zur Faser auf. Die SIA 265 von 2012 "
        "verlangt hier eine Verstärkung, etwa mit Vollgewindeschrauben."):
        (
            "[Stabdübel:Les] fendent [Holz:le] perpendiculairement au fil avec {F:.1f} kN. La SIA "
            "265 de 2012 exige ici un renforcement, par exemple avec des [Vollgewindeschraube:pl]."),
    (
        "Die Stabdübel sind gleich lang wie das Holz breit, das Holz ist vorgebohrt, und das Loch "
        "im Blech ist 1 mm grösser als der Stabdübel ({stelle})."):
        (
            "[Stabdübel:Les] sont aussi longues que [Holz:le] est large, [Holz:le] est prépercé, "
            "et le trou dans [Blech:le] est 1 mm plus grand que [Stabdübel:le] ({stelle})."),
    (
        "Die Stabdübel sitzen {versatz:.0f} mm neben der Achse des Holzes: eine Normalkraft bringt"
        " dazu das Moment N · {versatz:.0f} mm."):
        (
            "[Stabdübel:Les] se trouvent à {versatz:.0f} mm de [Achse:le] [Holz:du] : "
            "[Normalkraft:un] ajoute donc [Moment:le] N · {versatz:.0f} mm."),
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
    "Durchmesser der Stabdübel": "Diamètre [Stabdübel:des]",
    "Dünner bricht nur das Holz": "Plus mince, seul [Holz:le] rompt",
    "Eigene Teilung": "Propre disposition des fentes",
    "Ein Blech in der Mitte: das Übliche bis etwa 160 mm Holzbreite":
        (
            "Une [Blech:sg] au milieu : la solution courante jusqu’à environ 160 mm de largeur "
            "[Holz:du]"),
    "Ein Holz an Blechen aus Stahl": "Du [Holz:sg] sur des [Blech:pl] en acier",
    "Ein Stabdübel allein hält das Holz nicht gegen Verdrehen: es braucht mindestens zwei.":
        (
            "Une seule [Stabdübel:sg] ne retient pas [Holz:le] contre [Verdrehung:le] : il en faut"
            " au moins deux."),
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
    "Fliessmoment des Stabdübels": "[Moment:Sg] d’écoulement [Stabdübel:du]",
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
    "Grösste Querkraft im Holz, zwischen den Stabdübeln":
        "Plus grand [Querkraft:sg] dans [Holz:le], entre [Stabdübel:les]",
    "Hebelarm vom Gelenk zu den Stabdübeln": "[Hebelarm:Sg] entre [Gelenk:le] et [Stabdübel:les]",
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
    "Kraft des am stärksten ausgenützten Stabdübels": "Force [Stabdübel:du] la plus sollicitée",
    "Kraft gegen Widerstand eines Stabdübels": "Force contre [Widerstand:sg] d’[Stabdübel:un]",
    "Lochleibungsfestigkeit längs der Faser, vorgebohrt":
        "Portance locale parallèlement au fil, prépercé",
    "Längs der Faser": "Parallèlement au fil",
    "M in den Stabdübeln [kNm]": "M dans [Stabdübel:les] [kNm]",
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
    "Nur ein Stabdübel in Faserrichtung": "Une seule [Stabdübel:sg] dans [Faserrichtung:le]",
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
    "Vom beanspruchten Rand bis zum entferntesten Stabdübel":
        "[Rand:Du] sollicité à [Stabdübel:le] la plus éloignée",
    "Von der Oberkante des Holzes zur obersten Reihe":
        "De [Kante:le] supérieure [Holz:du] à la rangée supérieure",
    "Was die Stabdübel quer zur Faser bringen":
        "Ce que [Stabdübel:les] apportent perpendiculairement au fil",
    "Widerstand der Verstärkung gegen Querzug, als Bemessungswert":
        "[Widerstand:Sg] du renforcement contre [Querzug:le], en [Bemessungswert:sg]",
    "Widerstand eines Stabdübels, alle Fugen zusammen":
        "[Widerstand:Sg] d’[Stabdübel:un], tous les joints ensemble",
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
    "der Block mit den Stabdübeln, der ausreisst": "le bloc avec [Stabdübel:les] qui s’arrache",
    (
        "der Punkt auf der Achse des Holzes, an dem V, N und M gelten. Bis zu den Stabdübeln kommt"
        " das Moment V · z dazu"):
        (
            "le point sur [Achse:le] [Holz:du] où V, N et M s’appliquent. Jusqu’aux [Stabdübel:pl]"
            " s’ajoute [Moment:le] V · z"),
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
    "längs der Faser, von Stabdübel zu Stabdübel":
        "parallèlement au fil, de [Stabdübel:sg] à [Stabdübel:sg]",
    (
        "oben und unten ergibt er sich aus der Höhe des Holzes. Ohne Querkraft und Moment darf er "
        "kleiner sein"):
        (
            "en haut et en bas, il résulte de la hauteur [Holz:du]. Sans [Querkraft:sg] ni "
            "[Moment:sg], il peut être plus petit"),
    "quer zur Faser, von Reihe zu Reihe": "perpendiculairement au fil, de rangée en rangée",
    (
        "sitzen die Stabdübel nahe am beanspruchten Rand, reissen sie das Holz quer zur Faser auf."
        " Den Widerstand der Verstärkung gibt der Hersteller an"):
        (
            "si [Stabdübel:les] se trouvent près [Rand:du] sollicité, elles fendent [Holz:le] "
            "perpendiculairement au fil. Le fabricant indique [Widerstand:le] du renforcement"),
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
    "Verschiebungsmodul je Stabdübel und Fuge, längs der Faser":
        "Module de [Verschiebung:sg] par [Stabdübel:sg] et par joint, parallèlement au fil",
    "Von der vordersten Spalte bis zum Hirnholz": "Des premières [Stabdübel:pl] [Hirnholz:au]",
    "Winkel der Kraft zur Faser": "Inclinaison entre la force et le fil",
    "mehrere in einer Reihe tragen je weniger, darum hilft eine Reihe mehr als eine Spalte mehr":
        (
            "plusieurs dans une rangée portent chacune moins : une rangée de plus aide donc "
            "davantage qu’une [Stabdübel:sg] de plus dans chaque rangée"),
}
