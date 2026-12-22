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
    (
        "Stahl–Stahl, gelenkig: ein Blech an Stütze oder Hauptträger geschweisst, der Steg des "
        "Trägers daran geschraubt"):
        (
            "Acier–acier, articulé : [Blech:un] soudée à [Stütze:un] ou à [Träger:un] principale, "
            "[Steg:le] [Träger:du] y est boulonnée"),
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
}
