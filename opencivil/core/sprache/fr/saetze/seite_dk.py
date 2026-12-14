# Die Sätze aus web/js/dk*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Anlegen unter «Ergebnisse» mit «+ Diagramm».":
        "À créer sous « [Ergebnis:Pl] » avec « + [Diagramm:Sg] ».",
    "Auf der ganzen Platte {name}: {wert}": "Sur toute [Platte:le] {name} : {wert}",
    "Band {name} {art}: b = {b} m – von der Rechnung gelegt":
        "Bande renforcée {name} {art} : b = {b} m – placée par [Berechnung:le]",
    "Bild wird gerechnet …": "[Berechnung:Sg] du graphique …",
    "Dem Schnitt {name} fehlt ein Knoten.": "Il manque [Knoten:un] à [Schnitt:le] {name}.",
    "Dem Träger {name} fehlt ein Knoten.": "Il manque [Knoten:un] à [Träger:le] {name}.",
    "Der Schnitt {name} hat keine Länge.": "[Schnitt:Le] {name} n’a pas de longueur.",
    "Der Schnitt {name} liegt neben den Platten.":
        "[Schnitt:Le] {name} se trouve hors [Platte:des].",
    "Der Träger {name} hat keine Länge.": "[Träger:Le] {name} n’a pas de longueur.",
    "Der Träger {name} liegt neben den Platten.": "[Träger:Le] {name} se trouve hors [Platte:des].",
    "Die Dreiecke, mit denen die FEM rechnet": "Les triangles avec lesquels calcule la FEM",
    "Die Grenzen der Streifen beider Richtungen und die Stützenbereiche":
        "Les limites des bandes des deux directions et les zones [Stütze:des]",
    "Die Rechnung legt sie entlang der Ränder der Platte.":
        "[Berechnung:Le] les place le long [Rand:des] de [Platte:le].",
    "Die zweite Richtung der Streifen – in Grad gegen x, mindestens 5° neben der ersten":
        (
            "La seconde direction des bandes – en degrés à partir de x, au moins 5° à côté de la "
            "première"),
    "Dieser Anteil der Last geht in Richtung 1 der Platte, der Rest in Richtung 2":
        (
            "Cette part [Last:de] va dans la direction 1 de [Platte:le], le reste dans la "
            "direction 2"),
    "E_cm und das Gewicht der Platte kommen von ihm":
        "E_cm et le poids de [Platte:le] en proviennent",
    "E_cm, ν_c und das Gewicht der Platte kommen von ihm":
        "E_cm, ν_c et le poids de [Platte:le] en proviennent",
    "Ein Träger liegt auf denen höherer Stufe, die ihn kreuzen":
        "[Träger:Un] repose sur celles de niveau supérieur qui la croisent",
    "Eine Stütze unter diesem Knoten": "[Stütze:Un] sous ce [Knoten:sg]",
    (
        "Entlang der Ränder – Platten, die aneinanderstossen, gleich, damit die Streifen über die "
        "Fuge laufen"):
        (
            "Le long [Rand:des] – identiques pour [Platte:des] qui se touchent, afin que les "
            "bandes passent par-dessus le joint"),
    "Entlang der Ränder – die Richtungen stehen da, sobald die Decke rechnet.":
        "Le long [Rand:des] – les directions s’affichent dès que [Decke:le] est calculé.",
    "Entlang der Ränder: Richtung 1 {r1}°, Richtung 2 {r2}°.":
        "Le long [Rand:des] : direction 1 {r1}°, direction 2 {r2}°.",
    "Flächenlast auf der ganzen Platte im Lastfall «{name}», nach unten positiv – leer: keine":
        (
            "[Flächenlast:Sg] sur toute [Platte:le] dans [Lastfall:le] « {name} », positive vers "
            "le bas – vide : aucune"),
    "Flächenlast {name}: q = {q} kN/m²": "[Flächenlast:Sg] {name} : q = {q} kN/m²",
    (
        "Flächenlast – ein Umriss im gewählten Lastfall; auf einer ganzen Platte im Fenster der "
        "Platte"):
        (
            "[Flächenlast:Sg] – un contour dans [Lastfall:le] choisi ; sur toute [Platte:un], dans"
            " la fenêtre de [Platte:le]"),
    "Hier trägt keine Richtung – es fehlt ein Lager oder ein Träger.":
        "Ici, aucune direction ne porte – il manque [Auflager:un] ou [Träger:un].",
    "Hält die Drehung – ohne vertikalen Halt wie an einer Symmetrieachse":
        "Retient [Verdrehung:le] – sans maintien vertical, comme sur [Achse:un] de symétrie",
    "Hält die Platte in der Höhe – eine Wand, ein Träger":
        "Retient [Platte:le] verticalement – [Wand:un], [Träger:un]",
    (
        "Im Bild je Linienlager die Kraft r über seine Länge: aus den Kräften an den Knoten des "
        "Netzes, je über die halben Stücke daneben. An einer Ecke der Platte ist sie oft negativ: "
        "dort hält das Lager die Platte nieder. Das Moment eines eingespannten Lagers steht mit "
        "dem Vorzeichen der Platte da: negativ, wo es oben zieht."):
        (
            "Dans le graphique, pour chaque [Auflager:sg] linéaire, la force r sur sa longueur : à"
            " partir des forces [Knoten:aux] du maillage, chacune sur les demi-tronçons voisins. À"
            " [Ecke:un] de [Platte:le], elle est souvent négative : là, [Auflager:le] retient "
            "[Platte:le] vers le bas. [Moment:Le] d’[Auflager:un] encastré figure avec le signe de"
            " [Platte:le] : négatif là où il tend en haut."),
    (
        "Im Bild je Linienlager die Kraft r über seine Länge: was zwei Streifen auf dasselbe Stück"
        " geben, zählt zusammen. Das Moment eines eingespannten Lagers steht mit dem Vorzeichen "
        "der Platte da: negativ, wo es oben zieht."):
        (
            "Dans le graphique, pour chaque [Auflager:sg] linéaire, la force r sur sa longueur : "
            "ce que deux bandes transmettent au même tronçon s’additionne. [Moment:Le] "
            "d’[Auflager:un] encastré figure avec le signe de [Platte:le] : négatif là où il tend "
            "en haut."),
    "Im Fenster seine Enden verschieben.": "Déplacer ses extrémités dans la fenêtre.",
    "Im Träger {name} gibt es nur M und V.": "Dans [Träger:le] {name}, il n’y a que M et V.",
    "In der FEM hält die Stütze die Platte als Punkt – b_x und b_y rechnen nicht mit.":
        (
            "Dans la FEM, [Stütze:le] retient [Platte:le] comme un point – b_x et b_y n’entrent "
            "pas dans [Berechnung:le]."),
    "In diese Richtung tragen die Streifen der Richtung 1 – in Grad gegen x":
        "Les bandes de la direction 1 portent dans cette direction – en degrés à partir de x",
    "In diesen zwei Richtungen tragen die Streifen der Platte":
        "Les bandes de [Platte:le] portent dans ces deux directions",
    "Je Meter Linie, nach unten positiv": "Par mètre de ligne, positive vers le bas",
    "Je Platte entlang ihrer Ränder – sie unterscheiden sich.":
        "Pour chaque [Platte:sg] le long de ses [Rand:pl] – elles diffèrent.",
    "Linienlager {name}": "[Auflager:Sg] linéaire {name}",
    "Linienlager {name}: vertikal frei, eingespannt":
        "[Auflager:Sg] linéaire {name} : libre verticalement, encastré",
    "Linienlager {name}: vertikal frei, frei drehbar":
        "[Auflager:Sg] linéaire {name} : libre verticalement, libre en [Verdrehung:sg]",
    "Linienlager {name}: vertikal gehalten, eingespannt":
        "[Auflager:Sg] linéaire {name} : retenu verticalement, encastré",
    "Linienlager {name}: vertikal gehalten, frei drehbar":
        "[Auflager:Sg] linéaire {name} : retenu verticalement, libre en [Verdrehung:sg]",
    "Linienlager – eine Wand oder ein Rand: vertikal gehalten, eingespannt oder beides":
        (
            "[Auflager:Sg] linéaire – [Wand:un] ou [Rand:un] : retenu verticalement, encastré ou "
            "les deux"),
    "Linienlast {name}: q = {q} kN/m": "[Linienlast:Sg] {name} : q = {q} kN/m",
    "Linienlast – von Punkt zu Punkt, im gewählten Lastfall":
        "[Linienlast:Sg] – de point à point, dans [Lastfall:le] choisi",
    "Nach unten positiv": "Positive vers le bas",
    "Noch kein Ergebnisbild.": "Pas encore de graphique de [Ergebnis:pl].",
    "Nur die gezeichneten Teile": "Seulement les parties dessinées",
    "Platte {h} mm": "[Platte:Sg] {h} mm",
    "Platte – ein Umriss aus Ecken, mit Dicke und Beton":
        "[Platte:Sg] – un contour formé d’[Ecke:pl], avec épaisseur et [Beton:sg]",
    "Punktlast {name}: Q = {q} kN, verteilt über {lx} × {ly} m":
        "[Einzellast:Sg] {name} : Q = {q} kN, répartie sur {lx} × {ly} m",
    "Punktlast – an einen Knoten oder eine freie Stelle, im gewählten Lastfall":
        "[Einzellast:Sg] – à [Knoten:un] ou en un point libre, dans [Lastfall:le] choisi",
    "Richtung 1 / 2: {anteil}": "Direction 1 / 2 : {anteil}",
    "Richtung 1 und 2 in Grad gegen x": "Directions 1 et 2 en degrés à partir de x",
    "Richtungen": "Directions",
    "Schnitt {name}: {von} → {bis}": "[Schnitt:Sg] {name} : {von} → {bis}",
    "Schnitt – längs dieser Linie zeigt ein Ergebnisbild die Schnittkraft wie an einem Balken":
        (
            "[Schnitt:Sg] – le long de cette ligne, un graphique de [Ergebnis:pl] montre "
            "[Schnittgrösse:le] comme sur [Balken:un]"),
    (
        "Sein Bild: unter «Ergebnisse» mit «+ Diagramm», dann statt «ganze Platte» den Schnitt "
        "wählen."):
        (
            "Son graphique : sous « [Ergebnis:Pl] » avec « + [Diagramm:Sg] », puis choisir "
            "[Schnitt:le] au lieu de « [Platte:sg] entière »."),
    (
        "Sein M und V: unter «Ergebnisse» mit «+ Diagramm», dann statt «ganze Platte» den Träger "
        "wählen."):
        (
            "Ses M et V : sous « [Ergebnis:Pl] » avec « + [Diagramm:Sg] », puis choisir "
            "[Träger:le] au lieu de « [Platte:sg] entière »."),
    "So breit ist der Träger: so breit zählen Balken und Platte zu seinem M und V":
        (
            "Largeur de [Träger:le] : sur cette largeur, [Balken:le] et [Platte:le] comptent pour "
            "ses M et V"),
    "So breit trägt der Träger als Streifen in der Platte":
        "[Träger:Le] porte comme une bande de cette largeur dans [Platte:le]",
    "So gross wie die Stütze oder der breiteste Träger über ihr":
        "Aussi grande que [Stütze:le] ou [Träger:le] la plus large au-dessus",
    (
        "So weit reicht der Träger über oder unter die Platte – 0: er steckt in ihr. Sein Steg "
        "wiegt mit; in der FEM ist er ein Balken in der Platte"):
        (
            "Dépassement de [Träger:le] au-dessus ou au-dessous de [Platte:le] – 0 : elle est "
            "noyée dedans. Son [Steg:sg] compte dans le poids ; dans la FEM, elle est [Balken:un] "
            "dans [Platte:le]"),
    "Stütze {name}: {bx} × {by} mm": "[Stütze:Sg] {name} : {bx} × {by} mm",
    "Stütze – an einen Knoten oder eine freie Stelle klicken":
        "[Stütze:Sg] – cliquer sur [Knoten:un] ou un point libre",
    "Stützenbereich": "Zone [Stütze:de]",
    "Stützenbereich {name}": "Zone [Stütze:de] {name}",
    "Träger {name}: {masse}": "[Träger:Sg] {name} : {masse}",
    (
        "Träger – ein Unterzug oder ein Überzug, in der Streifenmethode ein starker Streifen in "
        "der Platte"):
        (
            "[Träger:Sg] – en retombée ou en surélévation, dans [Verfahren:le] des bandes une "
            "bande forte dans [Platte:le]"),
    "Unter «Ergebnisse» einen Lastfall oder eine Kombination wählen.":
        "Choisir [Lastfall:un] ou une combinaison sous « [Ergebnis:Pl] ».",
    "Unter «Ergebnisse» einen anderen Schnitt oder Träger wählen oder die ganze Platte.":
        (
            "Choisir sous « [Ergebnis:Pl] » une autre [Schnitt:sg] ou [Träger:sg], ou toute "
            "[Platte:le]."),
    "Unter «Ergebnisse» wählen, was das Bild zeigt.":
        "Choisir sous « [Ergebnis:Pl] » ce que montre le graphique.",
    "Unter «Verfahren» die {verfahren} wählen oder unter «Ergebnisse», was das Bild zeigt.":
        (
            "Choisir « {verfahren} » sous « [Verfahren:Sg] », ou sous « [Ergebnis:Pl] » ce que "
            "montre le graphique."),
    (
        "Von {von} nach {bis}, die Stelle s ab {von} · {zeichen} in {einheit} über seine ganze "
        "Breite von {breite} m, positive Werte unten."):
        (
            "De {von} à {bis}, la position s depuis {von} · {zeichen} en {einheit} sur toute sa "
            "largeur de {breite} m, valeurs positives en bas."),
    "Von {von} nach {bis}, die Stelle s ab {von} · {zeichen} in {einheit}, positive Werte unten.":
        (
            "De {von} à {bis}, la position s depuis {von} · {zeichen} en {einheit}, valeurs "
            "positives en bas."),
    "Was unter den Teilen liegt": "Ce qui se trouve sous les parties",
    "Wie die Last auf die zwei Richtungen geht: orange Richtung 1, gelb Richtung 2":
        (
            "Comment [Last:le] se répartit sur les deux directions : orange direction 1, jaune "
            "direction 2"),
    "Zone {anteil}": "Zone {anteil}",
    "Zone {name}: Richtung 1 / 2 {anteil}": "Zone {name} : direction 1 / 2 {anteil}",
    "Zone – dort geht ein eigener Anteil der Last in Richtung 1":
        "Zone – là, une part propre [Last:de] va dans la direction 1",
    "ganz in Richtung 1": "entièrement dans la direction 1",
    "ganz in Richtung 2": "entièrement dans la direction 2",
    "je zur Hälfte": "moitié-moitié",
    "keine": "aucune",
    "l_x × l_y von Hand": "l_x × l_y à la main",
    "nichts": "rien",
    "q überall": "q partout",
    "trägt nicht – es fehlt ein Lager": "ne porte pas – il manque [Auflager:un]",
    "von selbst": "automatique",
    "{groesse} gibt es nur in der {verfahren}.": "{groesse} n’existe que dans « {verfahren} ».",
    "{groesse} gibt es nur in einem Träger.": "{groesse} n’existe que dans [Träger:un].",
    "{groesse} im Träger {name}": "{groesse} dans [Träger:le] {name}",
    "{groesse} längs {name}": "{groesse} le long de {name}",
    "{name} gibt es nicht mehr.": "{name} n’existe plus.",
    "{von} bis {bis} m: r = {r} kN/m": "{von} à {bis} m : r = {r} kN/m",
    "{von} bis {bis} m: r = {r} kN/m, m = {m} kNm/m":
        "{von} à {bis} m : r = {r} kN/m, m = {m} kNm/m",
    "{zeichen} = {wert} {einheit} in der Mitte der Zelle":
        "{zeichen} = {wert} {einheit} au centre de la cellule",
    "«{name}»: {text}": "« {name} » : {text}",
    "Über diesen Bereich geben die Streifen ihre Last an die Stütze ab (Folie 39)":
        "Par cette zone, les bandes transmettent leur [Last:sg] à [Stütze:le] (diapositive 39)",
    "Über l_x × l_y verteilt trägt die Platte die Last":
        "[Platte:Le] porte [Last:le] répartie sur l_x × l_y",
}
