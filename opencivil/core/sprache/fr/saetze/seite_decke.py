# Die Sätze aus web/js/decke*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Anlegen unter «Lastfälle».": "À créer sous « [Lastfall:Pl] ».",
    "Aufteilung": "Répartition",
    "Bereich {lx} × {ly} m": "Zone {lx} × {ly} m",
    "Bänder": "Bandes renforcées",
    (
        "Bänder legt die Rechnung selbst: durch jede Stütze und an freien Rändern und Lochrändern "
        "– fein gestrichelt im Grundriss."):
        (
            "[Berechnung:Le] place lui-même les bandes renforcées : à travers chaque [Stütze:sg] "
            "et le long [Rand:des] libres et [Rand:des] de trémies – en traits fins interrompus "
            "dans [Grundriss:le]."),
    "Bänder {breite} m": "Bandes {breite} m",
    "Den Verlauf längs eines Linienlagers zeigt das Bild «Lager» unter «Diagramme».":
        (
            "La distribution le long d’[Auflager:un] linéaire figure dans le graphique "
            "« [Auflager:Pl] » sous « [Diagramm:Pl] »."),
    (
        "Die Lager tragen die ganze Last ausser dem, was neben den Platten liegt oder auf einem "
        "Streifen, der nicht trägt."):
        (
            "[Auflager:Les] reprennent toute [Last:le] sauf ce qui se trouve hors [Platte:des] ou "
            "sur une bande qui ne porte pas."),
    (
        "Die Lager tragen die ganze Last ausser dem, was neben den Platten liegt oder auf einem "
        "Teil, der sich frei bewegen könnte."):
        (
            "[Auflager:Les] reprennent toute [Last:le] sauf ce qui se trouve hors [Platte:des] ou "
            "sur une partie qui pourrait se déplacer librement."),
    (
        "Die Platte rechnet linear elastisch und ungerissen, mit E_cm und ν_c ihres Betons. Eine "
        "Stütze hält sie als Punkt, ein Träger ist ein Balken in ihr."):
        (
            "[Platte:Le] est calculée linéaire élastique et non fissurée, avec E_cm et ν_c de son "
            "[Beton:sg]. [Stütze:Un] la retient comme un point, [Träger:un] est [Balken:un] en "
            "elle."),
    "Die Zonen zählen nur in der Streifenmethode.":
        "Les zones ne comptent que dans [Verfahren:le] des bandes.",
    "Dieser Anteil der Last geht in Richtung 1, der Rest in Richtung 2":
        "Cette part [Last:de] va dans la direction 1, le reste dans la direction 2",
    "Ergebnisse": "[Ergebnis:Pl]",
    "FEM · Netz {weite} m": "FEM · maillage {weite} m",
    "FEM: die Platte linear elastisch, D = E_cm · h³ / (12 · (1 − ν_c²))":
        "FEM : [Platte:le] linéaire élastique, D = E_cm · h³ / (12 · (1 − ν_c²))",
    "Farben": "Couleurs",
    "Feldstreifen": "Bandes de [Feld:sg]",
    "Gestrichelt die Stützenbereiche: über sie geben die Streifen ihre Last an die Stützen ab.":
        (
            "En traits interrompus, les zones [Stütze:des] : par elles, les bandes transmettent "
            "leur [Last:sg] [Stütze:aux]."),
    "In einer Zone gilt ihr eigener Anteil – gezeichnet im Fenster mit «Zone».":
        "Dans une zone, sa propre part s’applique – dessinée dans la fenêtre avec « Zone ».",
    "Je Platte die Dichte des Stahlbetons mal g = 10 m/s² mal ihre Dicke":
        (
            "Pour chaque [Platte:sg], la masse volumique [Stahlbeton:du] fois g = 10 m/s² fois son"
            " épaisseur"),
    "Lastaufteilung": "Répartition [Last:des]",
    "Lasten und Lagerkräfte": "[Last:Pl] et [Auflagerkraft:pl]",
    "Meldungen zu den Fällen": "Messages sur les cas",
    (
        "Moment und Querkraft eines Trägers über seine ganze Breite, in kNm und kN – sein Balken "
        "und die Platte über seine Breite b zusammen"):
        (
            "[Moment:Le] et [Querkraft:le] d’[Träger:un] sur toute sa largeur, en kNm et kN – sa "
            "[Balken:sg] et [Platte:le] sur sa largeur b ensemble"),
    (
        "Moment und Querkraft eines Trägers über seine ganze Breite, in kNm und kN – wie er als "
        "Durchlaufträger gerechnet ist, auf seinen Lagern"):
        (
            "[Moment:Le] et [Querkraft:le] d’[Träger:un] sur toute sa largeur, en kNm et kN – tels"
            " que calculés comme [Durchlaufträger:un] sur ses [Auflager:pl]"),
    "Netz": "Maillage",
    "Noch keine Platte.": "Pas encore [Platte:de].",
    "Q = {q} kN über {lx} × {ly} m": "Q = {q} kN sur {lx} × {ly} m",
    "Richtungen automatisch": "Directions automatiques",
    "Richtungen von Hand": "Directions à la main",
    "Richtungen {r1}°, {r2}° automatisch": "Directions {r1}°, {r2}° automatiques",
    "Richtungen {r1}°, {r2}° von Hand": "Directions {r1}°, {r2}° à la main",
    "So breit sind die Bänder, die die Rechnung an offenen Rändern und über Stützen legt":
        (
            "Largeur des bandes renforcées que [Berechnung:le] place le long [Rand:des] ouverts et"
            " sur [Stütze:les]"),
    "So breit sind die Streifen höchstens – schmaler, wo eine Ecke oder ein Lager sie teilt":
        "Largeur maximale des bandes – plus étroites là où [Ecke:un] ou [Auflager:un] les divise",
    (
        "So weit liegen die Knoten des Netzes höchstens auseinander – feiner rechnet genauer und "
        "länger"):
        (
            "Distance maximale entre [Knoten:les] du maillage – plus fin, [Berechnung:le] est plus"
            " précis et plus long"),
    "Streifen": "Bandes",
    "Streifenmethode · {breite} m": "[Verfahren:Sg] des bandes · {breite} m",
    (
        "Streifenmethode: jede Last in Streifen zweier Richtungen; die Streifen tragen ohne "
        "Drillmoment, schiefe Richtungen geben in x, y ein m_xy"):
        (
            "[Verfahren:Sg] des bandes : chaque [Last:sg] dans des bandes de deux directions ; les"
            " bandes portent sans [Torsionsmoment:sg], des directions obliques donnent un m_xy en "
            "x, y"),
    "Stufe {stufe}": "Niveau {stufe}",
    "Träger {name}": "[Träger:Sg] {name}",
    "Wie die Decke gerechnet wird": "Comment [Decke:le] est calculé",
    "Wie die Last ausserhalb der Zonen auf die zwei Richtungen geht":
        "Comment [Last:le] hors des zones se répartit sur les deux directions",
    "Wo": "Où",
    "Zeichnen im Fenster mit «Platte».": "À dessiner dans la fenêtre avec « [Platte:Sg] ».",
    "an einem Knoten, b_x × b_y; die Streifen geben ihre Last über den Stützenbereich ab":
        (
            "à [Knoten:un], b_x × b_y ; les bandes transmettent leur [Last:sg] par la zone "
            "[Stütze:de]"),
    "an einem Knoten: sie hält die Platte dort als Punkt":
        "à [Knoten:un] : elle y retient [Platte:le] comme un point",
    "automatisch": "automatique",
    "das Drillmoment je Meter": "[Torsionsmoment:le] par mètre",
    "das Drillmoment je Meter: nur, wo ein Streifen schief zu x und y trägt":
        "[Torsionsmoment:le] par mètre : seulement là où une bande porte obliquement à x et y",
    (
        "der grösste und der kleinste Wert, mit Punkt an seiner Stelle; über einer Zelle der Wert "
        "in ihrer Mitte"):
        (
            "la plus grande et la plus petite valeur, avec un point à son emplacement ; sur une "
            "cellule, la valeur en son centre"),
    "die Durchbiegung in mm, positiv nach unten – nur in der FEM":
        "[Durchbiegung:le] en mm, positive vers le bas – seulement dans la FEM",
    "die Momente je Meter in x und y, positiv mit Zug unten":
        "[Moment:les] par mètre en x et y, positifs avec traction en bas",
    (
        "die Momente je Meter in x und y, positiv mit Zug unten – bei schiefen Streifen aus m_η "
        "umgerechnet"):
        (
            "[Moment:les] par mètre en x et y, positifs avec traction en bas – pour des bandes "
            "obliques, convertis depuis m_η"),
    "die Platte mit finiten Elementen, wie sie sich elastisch verformt – auch die Durchbiegung":
        (
            "[Platte:le] par éléments finis, telle qu’elle se déforme élastiquement – y compris "
            "[Durchbiegung:le]"),
    "die Querkräfte je Meter und die Hauptquerkraft v_0 = √(v_x² + v_y²)":
        "[Querkraft:les] par mètre et [Querkraft:le] principal v_0 = √(v_x² + v_y²)",
    (
        "die erforderlichen Biegewiderstände je Meter nach der linearisierten Fliessbedingung, SIA"
        " 262:2025, 4.3.2.6, (34): unten m_x + |m_xy|, oben −m_x + |m_xy|, in y ebenso – null, wo "
        "keiner nötig ist"):
        (
            "[Biegewiderstand:les] requises par mètre selon la condition d’écoulement linéarisée, "
            "SIA 262:2025, 4.3.2.6, (34) : en bas m_x + |m_xy|, en haut −m_x + |m_xy|, de même en "
            "y – nulles là où aucune n’est nécessaire"),
    (
        "die erforderlichen Biegewiderstände je Meter nach der linearisierten Fliessbedingung, SIA"
        " 262:2025, 4.3.2.6, (34): unten m_x + |m_xy|, oben −m_x + |m_xy|, in y ebenso – null, wo "
        "keiner nötig ist; ohne die Lastverteilelemente über Stützen und Einzellasten, die im "
        "Bericht stehen"):
        (
            "[Biegewiderstand:les] requises par mètre selon la condition d’écoulement linéarisée, "
            "SIA 262:2025, 4.3.2.6, (34) : en bas m_x + |m_xy|, en haut −m_x + |m_xy|, de même en "
            "y – nulles là où aucune n’est nécessaire ; sans les éléments de répartition "
            "[Last:des] sur [Stütze:les] et [Einzellast:les], qui figurent dans [Bericht:le]"),
    "dort geht ihr Anteil der Last in Richtung 1, der Rest in Richtung 2":
        "là, sa part [Last:de] va dans la direction 1, le reste dans la direction 2",
    "ein Balken in der Platte: b × (h + h_T) ohne den Teil der Platte, ohne Drillsteifigkeit":
        (
            "[Balken:un] dans [Platte:le] : b × (h + h_T) sans la partie de [Platte:le], sans "
            "[Steifigkeit:sg] à la [Torsion:sg]"),
    (
        "ein Umriss mit Dicke und Beton – E_cm und Gewicht vom Beton, mit g = 10 m/s²; ihre "
        "Streifen tragen in Richtung 1 und 2, in Grad gegen x"):
        (
            "un contour avec épaisseur et [Beton:sg] – E_cm et poids tirés [Beton:du], avec g = 10"
            " m/s² ; ses bandes portent dans les directions 1 et 2, en degrés à partir de x"),
    "ein Umriss mit Dicke und Beton – E_cm, ν_c und Gewicht vom Beton, mit g = 10 m/s²":
        (
            "un contour avec épaisseur et [Beton:sg] – E_cm, ν_c et poids tirés [Beton:du], avec g"
            " = 10 m/s²"),
    (
        "ein Unterzug oder ein Überzug, h_T über oder unter die Platte: die FEM rechnet ihn als "
        "Balken in der Platte. Sein M und V unter «Ergebnisse», aus Balken und Platte über seine "
        "Breite b"):
        (
            "[Träger:un] en retombée ou en surélévation, h_T au-dessous ou au-dessus de "
            "[Platte:le] : la FEM la calcule comme [Balken:un] dans [Platte:le]. Ses M et V sous "
            "« [Ergebnis:Pl] », de [Balken:le] et de [Platte:le] sur sa largeur b"),
    (
        "ein Unterzug oder ein Überzug: die Streifenmethode rechnet ihn als starken Streifen der "
        "Breite b in der Platte – er liegt auf Lagern, Stützen und Trägern höherer Stufe. Sein M "
        "und V unter «Ergebnisse»"):
        (
            "[Träger:un] en retombée ou en surélévation : [Verfahren:le] des bandes la calcule "
            "comme une bande forte de largeur b dans [Platte:le] – elle repose sur [Auflager:des],"
            " [Stütze:des] et [Träger:des] de niveau supérieur. Ses M et V sous « [Ergebnis:Pl] »"),
    (
        "eine Linie, längs der ein Ergebnisbild die Schnittkraft wie an einem Balken zeigt – er "
        "rechnet nicht mit"):
        (
            "une ligne le long de laquelle un graphique de [Ergebnis:pl] montre [Schnittgrösse:le]"
            " comme sur [Balken:un] – elle n’entre pas dans [Berechnung:le]"),
    (
        "eine Wand oder ein Rand: vertikal gehalten, eingespannt oder beides – eingespannt allein "
        "wie eine Symmetrieachse"):
        (
            "[Wand:un] ou [Rand:un] : retenu verticalement, encastré ou les deux – encastré seul "
            "comme [Achse:un] de symétrie"),
    "fest": "fixe",
    "ganze Platte": "[Platte:sg] entière",
    "gehen beidem vor: dort gilt ihr Anteil – zu zeichnen im Fenster mit «Zone»":
        (
            "priment sur les deux : leur part s’y applique – à dessiner dans la fenêtre avec "
            "« Zone »"),
    "halten die Platte als Punkt: über ihnen wachsen die Momente mit feinerem Netz ohne Grenze":
        (
            "retiennent [Platte:le] comme un point : au-dessus d’elles, [Moment:les] croissent "
            "sans limite avec un maillage plus fin"),
    "hält nichts": "ne retient rien",
    (
        "höchstens so breit; geteilt wird zudem an jeder Ecke, jedem Rand eines Trägers und "
        "Stützenbereichs und jedem Ende eines Linienlagers"):
        (
            "au plus aussi large ; de plus, la division se fait à chaque [Ecke:sg], à chaque "
            "[Rand:sg] d’[Träger:un] ou d’une zone [Stütze:de] et à chaque extrémité "
            "d’[Auflager:un] linéaire"),
    (
        "in jeder Zelle ein Verlauf – längs eines Streifens glatt, quer springen die Werte an den "
        "Grenzen der Streifen, weil jeder seinen Teil der Last trägt"):
        (
            "un dégradé dans chaque cellule – continu le long d’une bande, en travers les valeurs "
            "sautent aux limites des bandes, car chacune porte sa part [Last:de]"),
    (
        "je Linienlager der Verlauf seiner Kraft über die Länge; darunter je Lager die Summe, "
        "eingespannt auch sein Moment, negativ, wo es oben zieht"):
        (
            "pour chaque [Auflager:sg] linéaire, la distribution de sa force sur la longueur ; en "
            "dessous, pour chaque [Auflager:sg], la somme et, s’il est encastré, son [Moment:sg], "
            "négatif là où il tend en haut"),
    (
        "je Stelle die Richtung, die Lager hat – trägt keine, fällt die Last dort aus; tragen "
        "beide, nahe einem Rand (ein Viertel der kürzeren Spannweite) zu ihm, in den Ecken je zur "
        "Hälfte, sonst mehr in die kürzere Spannweite – je ungleicher die Spannweiten, desto mehr;"
        " Folie 31, verallgemeinert nach Vorgabe"):
        (
            "en chaque point la direction qui a des [Auflager:pl] – si aucune ne porte, [Last:le] "
            "y est perdue ; si les deux portent, près d’[Rand:un] (un quart de la plus courte "
            "[Spannweite:sg]) vers lui, dans [Ecke:les] moitié-moitié, sinon davantage dans la "
            "plus courte [Spannweite:sg] – plus [Spannweite:les] sont inégales, plus elle en "
            "reçoit ; diapositive 31, généralisée par défaut"),
    "jede Last in Streifen zweier Richtungen – ein Gleichgewicht für die Tragsicherheit":
        (
            "chaque [Last:sg] dans des bandes de deux directions – [Gleichgewicht:un] pour "
            "[Tragsicherheit:le]"),
    "kein Beton": "[Beton:aucun]",
    "kein Lastfall": "[Lastfall:aucun]",
    (
        "linear elastisch und ungerissen, mit E_cm und ν_c ihres Betons; Dreiecke nach Kirchhoff "
        "(DKT) – umgelagert wird nichts"):
        (
            "linéaire élastique et non fissurée, avec E_cm et ν_c de son [Beton:sg] ; triangles de"
            " Kirchhoff (DKT) – rien n’est redistribué"),
    "längs Schnitt {name}": "le long de [Schnitt:le] {name}",
    "neben den Platten": "hors [Platte:des]",
    "nicht getragen": "non reprise",
    (
        "nur bei «automatisch»: die Rechnung legt sie selbst – durch jede Stütze, von Lager zu "
        "Lager, und an freien Rändern und Lochrändern, wo die Streifen quer dazu schon ein Lager "
        "haben. Ein Band liegt auf zwei Lagern oder mehr; ein eigener Träger oder eine Wand längs "
        "ersetzt es. Im Grundriss fein gestrichelt, nach Vorgabe"):
        (
            "seulement avec « automatique » : [Berechnung:le] les place lui-même – à travers "
            "chaque [Stütze:sg], d’[Auflager:sg] à [Auflager:sg], et le long [Rand:des] libres et "
            "[Rand:des] de trémies où les bandes transversales ont déjà [Auflager:un]. Une bande "
            "renforcée repose sur deux [Auflager:pl] ou plus ; [Träger:un] propre ou [Wand:un] le "
            "long la remplace. En traits fins interrompus dans [Grundriss:le], par défaut"),
    (
        "so weit liegen die Knoten des Netzes höchstens auseinander – feiner rechnet genauer, aber"
        " länger; mehr als 3000 Knoten rechnet sie nicht"):
        (
            "distance maximale entre [Knoten:les] du maillage – plus fin, [Berechnung:le] est plus"
            " précis mais plus long ; au-delà de 3000 [Knoten:pl], elle ne calcule pas"),
    "vertikal": "vertical",
    "vertikal, eingespannt": "vertical, encastré",
    "x nach rechts, y nach oben, in m; Dicken und Stützen in mm":
        "x vers la droite, y vers le haut, en m ; épaisseurs et [Stütze:pl] en mm",
    "x nach rechts, y nach oben, m": "x vers la droite, y vers le haut, m",
    "zählen nur in der Streifenmethode": "ne comptent que dans [Verfahren:le] des bandes",
    "zählt nur in der Streifenmethode": "ne compte que dans [Verfahren:le] des bandes",
    "{knoten} Knoten, {dreiecke} Dreiecke, höchstens {weite} m auseinander.":
        "{knoten} [Knoten:pl], {dreiecke} triangles, au plus à {weite} m l’un de l’autre.",
    (
        "Über die ganze Platte, längs eines Schnitts – zu zeichnen im Fenster mit «Schnitt» – oder"
        " in einem Träger: M und V über seine ganze Breite"):
        (
            "Sur toute [Platte:le], le long d’[Schnitt:un] – à dessiner dans la fenêtre avec "
            "« [Schnitt:Sg] » – ou dans [Träger:un] : M et V sur toute sa largeur"),
    (
        "über die ganze Platte, längs eines Schnitts oder in einem Träger – längs wie an einem "
        "Balken, positive Werte unten, die Stelle s ab seinem Anfang. Ein Schnitt zeigt die Lager,"
        " die er kreuzt, und die Träger und Bänder, durch die er läuft, als Fläche"):
        (
            "sur toute [Platte:le], le long d’[Schnitt:un] ou dans [Träger:un] – le long comme sur"
            " [Balken:un], valeurs positives en bas, la position s depuis son début. [Schnitt:Un] "
            "montre [Auflager:les] qu’elle croise, et [Träger:les] et bandes renforcées qu’elle "
            "traverse, comme surface"),
    (
        "über jedem Dreieck des Netzes linear zwischen den Werten an seinen Ecken – an einem "
        "Knoten gemittelt über die Dreiecke um ihn, ausser über Lager, Träger und Linienlasten "
        "hinweg"):
        (
            "sur chaque triangle du maillage, linéaire entre les valeurs à ses [Ecke:pl] – à "
            "[Knoten:un], moyenne sur les triangles qui l’entourent, sauf à travers "
            "[Auflager:des], [Träger:des] et [Linienlast:des]"),
    "überall derselbe Anteil in Richtung 1": "partout la même part dans la direction 1",
}
