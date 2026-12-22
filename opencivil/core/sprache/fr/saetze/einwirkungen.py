# Die Sätze aus opencivil/einwirkungen/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "0.8, wo der Wind den Schnee vom Dach bläst, 1.2, wo er geschützt liegen bleibt ({stelle})":
        (
            "0.8 là où [Wind:le] souffle [Schnee:le] hors [Dach:du], 1.2 là où elle reste à l’abri"
            " ({stelle})"),
    "1, gleichmässig": "1, uniforme",
    "2, links verweht": "2, côté gauche balayé",
    "2, rechts verweht": "2, côté droit balayé",
    "Bezugshöhe": "[Meereshöhe:Sg] de référence",
    "Breite des Gebäudes längs des Firsts": "Largeur [Gebäude:du] le long [First:du]",
    "Charakteristisch, als Linienlast am Rand auskragender Dachteile":
        "Caractéristique, comme [Linienlast:sg] [Rand:au] des parties [Dach:du] en saillie",
    "Charakteristisch, an der Wand des höheren Baus, samt dem Dreieck":
        "Caractéristique, contre [Wand:le] [Gebäude:du] plus haut, triangle compris",
    "Charakteristisch, aus der Bezugshöhe h_0":
        "Caractéristique, d’après [Meereshöhe:le] de référence h_0",
    "Charakteristisch, gleichmässig, je m² Grundriss": "Caractéristique, uniforme, par m² en plan",
    "Dach": "[Dach:Sg]",
    "Dach links": "[Dach:Sg], côté gauche",
    "Dach rechts": "[Dach:Sg], côté droit",
    "Dachformbeiwert: {seite}": "Coefficient de forme [Dach:du] : {seite}",
    (
        "Das Dach ist fast waagrecht und in beiden Richtungen länger als {grenze:g} m: Der Beiwert"
        " steigt mit der längeren Seite."):
        (
            "[Dach:Le] est presque horizontale et plus longue que {grenze:g} m dans les deux "
            "directions : le coefficient augmente avec le côté le plus long."),
    "Das Dach steht für sich": "[Dach:Le] est isolée",
    (
        "Das Dreieck reicht über das Dach hinaus: Am freien Rand bleiben davon noch {rest:.2f} "
        "kN/m²."):
        "Le triangle dépasse [Dach:le] : il en reste {rest:.2f} kN/m² [Rand:au] libre.",
    "Das Gebäude rechnet nicht, obwohl es beim Bauen rechnete.":
        "[Gebäude:Le] ne se calcule pas, alors qu’il se calculait à la construction.",
    "Dem Wind stark ausgesetzt – er bläst Schnee vom Dach: C_e = 0.8":
        "Très exposée [Wind:au] – il souffle [Schnee:le] hors [Dach:du] : C_e = 0.8",
    (
        "Der Zuschlag zur Meereshöhe ist in der Karte abgelesen ({stelle}); das Werkzeug kennt sie"
        " nicht und prüft ihn nicht."):
        (
            "Le supplément [Meereshöhe:au] est lu sur la carte ({stelle}) ; l’outil ne la connaît "
            "pas et ne le contrôle pas."),
    (
        "Die Bezugshöhe h_0 = {h_0:g} m liegt nicht über null – Meereshöhe und Zuschlag passen "
        "nicht zusammen."):
        (
            "[Meereshöhe:Le] de référence h_0 = {h_0:g} m n’est pas supérieure à zéro – "
            "[Meereshöhe:sg] et supplément ne vont pas ensemble."),
    (
        "Die Schneelast wirkt lotrecht und gilt je m² Grundriss, nicht je m² Dachfläche "
        "({stelle}). Alle Werte sind charakteristisch, ohne Lastbeiwert."):
        (
            "[Schneelast:Le] agit verticalement et vaut par m² en plan, non par m² de surface "
            "[Dach:de] ({stelle}). Toutes les valeurs sont caractéristiques, sans facteur "
            "[Last:de]."),
    "Ein Pultdach zählt wie eine Seite eines Satteldachs ({stelle}).":
        "[Pultdach:Un] compte comme un côté d’[Satteldach:un] ({stelle}).",
    "Eine Seite, geneigt quer zu b": "Un seul côté, en pente perpendiculairement à b",
    "Flachdach": "[Flachdach:Sg]",
    "Für den Schnee als Begleiteinwirkung und den seltenen Wert":
        "Pour [Schnee:le] comme [Einwirkung:sg] concomitante et pour la valeur rare",
    "Für den häufigen Wert": "Pour la valeur fréquente",
    "Für den quasi-ständigen Wert": "Pour la valeur quasi permanente",
    "Grosse Dächer": "Grandes [Dach:pl]",
    (
        "Höhe des Standorts über Meer; über {grenze:g} m gelten die Schneelasten der Norm nicht "
        "({stelle})"):
        (
            "[Meereshöhe:Sg] du site au-dessus de la mer ; au-dessus de {grenze:g} m, "
            "[Schneelast:les] [Norm:du] ne s’appliquent pas ({stelle})"),
    "Höhensprung": "Décrochement",
    "Höhenunterschied": "Différence de hauteur",
    "Höhenunterschied zum höheren Bau": "Différence de hauteur avec [Gebäude:le] plus haut",
    "Im Allgemeinen 1.0; kleiner nur, wo viel Wärme durch das Dach den Schnee schmilzt":
        (
            "En général 1.0 ; plus petit seulement là où beaucoup de chaleur traversant [Dach:le] "
            "fait fondre [Schnee:le]"),
    (
        "Ist ein fast waagrechtes Dach in beiden Richtungen länger als {ab:g} m, steigt μ₁ von 0.8"
        " auf 1.0 ({stelle})"):
        (
            "Si [Dach:un] presque horizontale dépasse {ab:g} m dans les deux directions, μ₁ passe "
            "de 0.8 à 1.0 ({stelle})"),
    "Lastmodell": "Schéma [Last:de]",
    "Lastmodelle, q in kN/m²": "Schémas [Last:de], q en kN/m²",
    (
        "Links steht ein höherer Bau: An seiner Wand liegt doppelt so viel Schnee, und der "
        "Überschuss nimmt geradlinig bis null ab."):
        (
            "À gauche se trouve [Gebäude:un] plus haut : deux fois plus de [Schnee:sg] se dépose "
            "contre sa [Wand:sg], et l’excédent diminue linéairement jusqu’à zéro."),
    "Links steht ein höherer Bau: der Schnee gleitet oder weht von ihm herunter":
        "À gauche se trouve [Gebäude:un] plus haut : [Schnee:le] en glisse ou en est soufflée",
    "Länge des Dreiecks": "Longueur du triangle",
    "Länge des Dreiecks am Höhensprung": "Longueur du triangle au décrochement",
    "Längs des Firsts, im Schnitt nach hinten":
        "Le long [First:du], vers l’arrière dans [Schnitt:le]",
    "Meereshöhe": "[Meereshöhe:Sg]",
    "Meereshöhe des Standorts": "[Meereshöhe:Sg] du site",
    "Neigung der linken Dachseite": "Pente du côté gauche [Dach:du]",
    "Neigung der rechten Dachseite": "Pente du côté droit [Dach:du]",
    "Neigung des Pultdachs": "Pente [Pultdach:du]",
    "Neigung links": "Pente à gauche",
    "Neigung rechts": "Pente à droite",
    (
        "Nicht dabei sind die Lastbilder aneinandergereihter Satteldächer und gewölbter Dächer "
        "({stelle})."):
        (
            "Ne sont pas compris les schémas [Last:de] des [Satteldach:pl] juxtaposées et des "
            "[Dach:pl] cintrées ({stelle})."),
    "Nichts hält den Schnee: μ₁ nimmt von 30° an ab, von 60° an liegt keiner mehr":
        "Rien ne retient [Schnee:le] : μ₁ diminue dès 30°, et dès 60° il n’en reste plus",
    "Normale Windexposition: C_e = 1.0": "Exposition normale [Wind:au] : C_e = 1.0",
    "Ohne Neigung": "Sans pente",
    "Pultdach": "[Pultdach:Sg]",
    "Quer zum First, im Schnitt von links nach rechts":
        "Perpendiculairement [First:au], de gauche à droite dans [Schnitt:le]",
    "Raumlast des Schnees": "[Raumlast:Sg] [Schnee:du]",
    "Reduktionsbeiwert, häufig": "Coefficient de réduction, fréquent",
    "Reduktionsbeiwert, quasi-ständig": "Coefficient de réduction, quasi permanent",
    "Reduktionsbeiwert, selten": "Coefficient de réduction, rare",
    "Reduktionsbeiwerte": "Coefficients de réduction",
    "Satteldach": "[Satteldach:Sg]",
    "Schnee am Höhensprung": "[Schnee:Sg] au décrochement",
    "Schnee auf dem Dach": "[Schnee:Sg] sur [Dach:le]",
    "Schnee auf dem Gelände": "[Schnee:Sg] sur le terrain",
    "Schnee und Wind": "[Schnee:Sg] et [Wind:sg]",
    "Schnee und Wind: {name}": "[Schnee:Sg] et [Wind:sg] : {name}",
    "Schnee: {seite}": "[Schnee:Sg] : {seite}",
    "Schneefang": "[Schneefang:Sg]",
    "Schneefang, Schneestopper oder eine Brüstung am Rand: μ₁ = 0.8 bei jeder Neigung":
        (
            "[Schneefang:Sg], arrêts [Schnee:de] ou parapet [Rand:au] : μ₁ = 0.8 quelle que soit "
            "la pente"),
    "Schneehöhe auf dem Dach": "Hauteur [Schnee:de] sur [Dach:le]",
    "Schneelast": "[Schneelast:Sg]",
    "Schneelast am Höhensprung": "[Schneelast:Sg] au décrochement",
    "Schneelast auf dem Gelände": "[Schneelast:Sg] sur le terrain",
    "Schneelast auf waagrechtem Gelände": "[Schneelast:Sg] sur terrain horizontal",
    "Schneelast: {seite}": "[Schneelast:Sg] : {seite}",
    "Schneeüberhang": "Débord [Schnee:de]",
    "Schneeüberhang am Dachrand": "Débord [Schnee:de] [Rand:au] [Dach:du]",
    "So weit vom höheren Bau weg liegt mehr Schnee":
        "Jusqu’à cette distance [Gebäude:du] plus haut, il y a plus de [Schnee:sg]",
    "Thermischer Beiwert": "Coefficient thermique",
    "Tiefe": "Profondeur",
    "Tiefe des Gebäudes quer zum First": "Profondeur [Gebäude:du] perpendiculairement [First:au]",
    "Von diesem Dach bis zum Dachrand des höheren Baus":
        "De cette [Dach:sg] jusqu’[Rand:au] [Dach:du] [Gebäude:du] plus haut",
    "Vor dem Wind geschützt – der Schnee bleibt liegen: C_e = 1.2":
        "À l’abri [Wind:du] – [Schnee:le] reste : C_e = 1.2",
    (
        "Wird der Schnee gehalten, auch von einer Brüstung, gilt μ₁ = 0.8 bei jeder Neigung "
        "({stelle})"):
        (
            "Si [Schnee:le] est retenue, aussi par un parapet, μ₁ = 0.8 vaut quelle que soit la "
            "pente ({stelle})"),
    "Zuschlag": "Supplément",
    "Zuschlag zur Meereshöhe": "Supplément [Meereshöhe:au]",
    "Zwei Seiten, je mit ihrer Neigung, der First längs b":
        "Deux côtés, chacun avec sa pente, [First:le] le long de b",
    (
        "aus der Karte der Norm ablesen ({stelle}): In schneereichen Gegenden zählt der Ort höher,"
        " als er liegt, in schneearmen tiefer"):
        (
            "à lire sur la carte [Norm:du] ({stelle}) : dans les régions très enneigées, le site "
            "compte plus haut qu’il n’est, dans les régions peu enneigées plus bas"),
    "ausgesetzt|windlage": "exposée",
    "geschützt|windlage": "abritée",
    "gleitet ab": "glisse",
    (
        "kleiner als 1.0 nur, wo viel Wärme durch das Dach geht, etwa bei Glas über geheizten "
        "Räumen – auch wenn die Heizung ausfällt ({stelle})"):
        (
            "plus petit que 1.0 seulement là où beaucoup de chaleur traverse [Dach:le], par "
            "exemple avec du verre au-dessus de locaux chauffés – même si le chauffage tombe en "
            "panne ({stelle})"),
    "längs des Firsts; bei einem Flachdach eine der beiden Seiten":
        "le long [First:du] ; pour [Flachdach:un], l’un des deux côtés",
    "mit|hoehensprung": "avec",
    "normal|windlage": "normale",
    "ohne|hoehensprung": "sans",
    "quer zum First – so liegt der Schnitt im Bild":
        "perpendiculairement [First:au] – c’est ainsi que [Schnitt:le] figure sur l’image",
    "vom Dach bis zum Dachrand des höheren Baus; das Dreieck reicht doppelt so weit ({stelle})":
        (
            "de [Dach:le] jusqu’[Rand:au] de celle [Gebäude:du] plus haut ; le triangle s’étend "
            "deux fois plus loin ({stelle})"),
    "wird gehalten": "est retenue",
    "{titel}, der Schnee wird gehalten": "{titel}, [Schnee:le] est retenue",
    (
        "Über {grenze:g} m Meereshöhe gelten die Schneelasten der Norm nicht – dort braucht es "
        "eine eigene Untersuchung des Orts ({stelle})."):
        (
            "Au-dessus de {grenze:g} m d’[Meereshöhe:sg], [Schneelast:les] [Norm:du] ne "
            "s’appliquent pas – il faut y étudier le site séparément ({stelle})."),
    (
        "Über {grenze:g} m Meereshöhe hängt an auskragenden Dachteilen Schnee über den Rand, halb "
        "so hoch und halb so breit, wie er auf dem Dach hoch liegt."):
        (
            "Au-dessus de {grenze:g} m d’[Meereshöhe:sg], [Schnee:le] déborde des parties "
            "[Dach:de] en saillie, moitié aussi haute et moitié aussi large que sa hauteur sur "
            "[Dach:le]."),
    "Expositionsbeiwert, Lage zum Wind {lage}":
        "Coefficient d’exposition, situation face [Wind:au] {lage}",
    "Gegen die Waagrechte": "Mesurée depuis l’horizontale",
    (
        "gegen die Waagrechte: bis {voll:g}° liegt der Schnee ganz, von {null:g}° an gleitet er ab"
        " ({stelle})"):
        (
            "depuis l’horizontale : jusqu’à {voll:g}° toute [Schnee:le] reste, dès {null:g}° elle "
            "glisse ({stelle})"),
    (
        "1.0 bis {bis:g} m Höhe, und mit Wänden oder Rahmen bis {hoch:g} m, solange das Gebäude "
        "nicht höher ist als viermal seine Länge ({stelle})"):
        (
            "1.0 jusqu’à {bis:g} m de hauteur, et avec des [Wand:pl] ou des [Rahmen:pl] jusqu’à "
            "{hoch:g} m, tant que la hauteur [Gebäude:du] ne dépasse pas quatre fois sa longueur "
            "({stelle})"),
    (
        "An den Rändern m, n und o ist der Druck örtlich höher; diese Streifen sind b/10 und d/10 "
        "breit, wo sie liegen, zeigt die Figur zur Tabelle {nummer}. Ihre Kräfte zählen nicht zu "
        "denen der grossen Flächen dazu. Für Ziegel, Scheiben und ihre Befestigung gilt an "
        "ungünstigen Stellen der Beiwert −2.0 ({stelle})."):
        (
            "Sur les bandes m, n et o, la pression est localement plus élevée ; ces bandes ont une"
            " largeur de b/10 et d/10, et la figure du tableau {nummer} montre où elles se "
            "trouvent. Leurs forces ne s’ajoutent pas à celles des grandes surfaces. Pour les "
            "tuiles, les vitres et leurs fixations, le coefficient −2.0 est valable aux endroits "
            "défavorables ({stelle})."),
    "Aus der Karte der Norm oder aus einer Untersuchung des Orts":
        "D’après la carte [Norm:du] ou une étude du site",
    "Aussen weniger innen, in kN/m²: was die Fläche trägt":
        "Extérieur moins intérieur, en kN/m² : ce que la surface supporte",
    "Bezugsfläche b · d": "Surface de référence b · d",
    "Bezugsfläche b · h": "Surface de référence b · h",
    "Bezugsfläche: der Giebel": "Surface de référence : [Giebel:le]",
    "Charakteristisch, auf das ganze Dach: Negativ hebt der Wind es ab":
        (
            "Caractéristique, sur l’ensemble [Dach:du] : négatif, [Wind:le] tend à soulever "
            "l’ensemble"),
    "Charakteristisch, auf das ganze Gebäude, nach rechts positiv":
        "Caractéristique, sur l’ensemble [Gebäude:du], positif vers la droite",
    "Charakteristisch, auf das ganze Gebäude, nach vorn positiv":
        "Caractéristique, sur l’ensemble [Gebäude:du], positif vers l’avant",
    "Charakteristisch, über die ganze Höhe gleich":
        "Caractéristique, identique sur toute la hauteur",
    "Dach links hinten": "[Dach:Sg], gauche, arrière",
    "Dach links vorn": "[Dach:Sg], gauche, avant",
    "Dach rechts hinten": "[Dach:Sg], droite, arrière",
    "Dach rechts vorn": "[Dach:Sg], droite, avant",
    "Dachrand m": "Bande [Dach:de] m",
    "Dachrand n": "Bande [Dach:de] n",
    "Wandrand o": "Bande [Wand:de] o",
    (
        "Das Gebäude hat h : b : d = {h:.2f} : {b:.2f} : 1. Es gelten die Beiwerte der Tabelle "
        "{nummer} für {form} ({stelle}); zwischen den Tabellen wird nicht gerechnet."):
        (
            "[Gebäude:Le] a h : b : d = {h:.2f} : {b:.2f} : 1. Les coefficients du tableau "
            "{nummer} pour {form} sont valables ({stelle}) ; aucune interpolation n’est faite "
            "entre les tableaux."),
    (
        "Der Referenzwert des Staudrucks ist in der Karte abgelesen ({stelle}); das Werkzeug kennt"
        " sie nicht und prüft ihn nicht."):
        (
            "La valeur de référence [Staudruck:du] est lue sur la carte ({stelle}) ; l’outil ne "
            "connaît pas la carte et ne contrôle pas la valeur."),
    "Der Wind von rechts ist der gespiegelte von links.":
        "[Wind:Le] de droite est l’image en miroir de celui de gauche.",
    (
        "Die Form passt nicht gut zu Tabelle {nummer}: Das Gebäude hat h : b : d = {h_d:.2f} : "
        "{b_d:.2f} : 1, die Tabelle {form}. Die Beiwerte sind darum nur eine Näherung ({stelle})."):
        (
            "La forme ne correspond pas bien au tableau {nummer} : [Gebäude:le] a h : b : d = "
            "{h_d:.2f} : {b_d:.2f} : 1, le tableau {form}. Les coefficients ne sont donc "
            "qu’[Näherung:un] ({stelle})."),
    (
        "Die Höhe h = {h:g} m reicht nicht bis unter das Dach: Mit seiner Neigung ist es allein "
        "{hoch:.2f} m hoch. h zählt vom Boden bis zum höchsten Punkt."):
        (
            "La hauteur h = {h:g} m n’atteint pas la base [Dach:du] : avec sa pente, [Dach:le] "
            "mesure à elle seule {hoch:.2f} m de haut. h se mesure du terrain au point le plus "
            "haut."),
    (
        "Die Norm gibt sie nur für bestimmte Formen. Das Werkzeug nimmt die, der das Gebäude am "
        "nächsten kommt; eine andere lässt sich wählen ({stelle})"):
        (
            "[Norm:Le] ne les donne que pour certaines formes. L’outil prend la forme la plus "
            "proche [Gebäude:du] ; une autre peut être choisie ({stelle})"),
    "Die Tabelle, deren Form dem Gebäude am nächsten kommt":
        "Le tableau dont la forme est la plus proche [Gebäude:du]",
    "Druckbeiwerte, Druck positiv, Sog negativ":
        "Coefficients de pression, pression positive, succion négative",
    (
        "Durch Tore und Fugen drückt der Wind auch innen gegen die Wände, je nachdem, auf welcher "
        "Seite sie liegen"):
        (
            "Par les portes et les joints, [Wind:le] presse aussi contre [Wand:les] de "
            "l’intérieur, selon le côté où ils se trouvent"),
    "Dynamischer Faktor": "Facteur dynamique",
    "Fläche": "Surface",
    (
        "Für ein so hohes und schlankes Gebäude ist c_d nicht ohne Weiteres 1.0 ({stelle}): Der "
        "Wind kann es zum Schwingen bringen. Den Wert nach SIA 261/1 ermitteln und eingeben."):
        (
            "Pour [Gebäude:un] aussi haut et élancé, c_d ne vaut pas d’office 1.0 ({stelle}) : "
            "[Wind:le] peut provoquer des vibrations. Déterminer la valeur selon SIA 261/1 et la "
            "saisir."),
    "Giebel hinten": "[Giebel:Sg] arrière",
    "Giebel vorn": "[Giebel:Sg] avant",
    "Höhe des Gebäudes bis zum höchsten Punkt": "Hauteur [Gebäude:du] jusqu’au point le plus haut",
    "In Ortschaften und im freien Feld": "Dans les localités et en rase campagne",
    "In einer grossen Ebene": "Dans une grande plaine",
    "Innen": "Intérieur",
    "Innen, undicht: {wo}": "Intérieur, non étanche : {wo}",
    "Keine Wand ist deutlich undichter als die anderen":
        "[Wand:Aucun] n’est nettement moins étanche que les autres",
    "Kraftbeiwert": "Coefficient de force",
    "Kräfte in kN: quer nach rechts, längs nach vorn, nach unten":
        "Forces en kN : transversale vers la droite, longitudinale vers l’avant, vers le bas",
    (
        "Längs einer Achse gilt der Reduktionsfaktor der Wand, die der Wind trifft, schräg der "
        "ungünstigere der beiden; für die Kraft auf das Dach ist er 1.0. Er ist aus dem Diagramm "
        "der Norm abgelesen ({stelle})."):
        (
            "Le long d’[Achse:un], le facteur de réduction [Wand:du] frappée par [Wind:le] est "
            "valable, en oblique le plus défavorable des deux ; pour la force sur [Dach:le], il "
            "vaut 1.0. Il est lu sur [Diagramm:le] [Norm:du] ({stelle})."),
    "Meist 1.0; grösser, wo der Wind ein hohes, schlankes Gebäude zum Schwingen bringt":
        "En général 1.0 ; plus grand là où [Wind:le] fait vibrer [Gebäude:un] haut et élancé",
    "Mitten in einem grossen Stadtgebiet": "Au milieu d’une grande zone urbaine",
    (
        "Nicht dabei sind offene Hallen, Vordächer, Sheddächer und Hochhäuser, die Reibung längs "
        "grosser Flächen, Nachbarbauten und ein Steilabfall neben dem Gebäude."):
        (
            "Ne sont pas compris les halles ouvertes, les auvents, les [Dach:pl] en sheds et les "
            "tours, le frottement le long des grandes surfaces, les constructions voisines et un "
            "escarpement à côté [Gebäude:du]."),
    "Nur die Schneelast": "Seulement [Schneelast:le]",
    "Profilbeiwert": "Coefficient de profil de vitesse",
    "Profilbeiwert in der Geländekategorie {gelaende}":
        "Coefficient de profil de vitesse dans [Geländekategorie:le] {gelaende}",
    "Reduktionsbeiwerte des Winds": "Coefficients de réduction [Wind:du]",
    "Reduktionsfaktor": "Facteur de réduction",
    "Referenzwert des Staudrucks": "Valeur de référence [Staudruck:du]",
    "Selbst eingeben – auf Kämmen, in Übergangszonen und an windigen Hängen":
        (
            "À saisir soi-même – sur les crêtes, dans les zones de transition et sur les versants "
            "exposés"),
    "Staudruck": "[Staudruck:Sg]",
    "Staudruck am höchsten Punkt": "[Staudruck:Sg] au point le plus haut",
    "Staudruck des Winds": "[Staudruck:Sg] [Wind:du]",
    "Staudruck, Drücke je Fläche und Gesamtkräfte":
        "[Staudruck:Sg], pressions par surface et forces globales",
    "Tore oder Öffnungen vor allem im Giebel hinten":
        "Portes ou [Öffnung:pl] surtout dans [Giebel:le] arrière",
    "Tore oder Öffnungen vor allem im Giebel vorn":
        "Portes ou [Öffnung:pl] surtout dans [Giebel:le] avant",
    "Tore oder Öffnungen vor allem in der Wand links":
        "Portes ou [Öffnung:pl] surtout dans [Wand:le] de gauche",
    "Tore oder Öffnungen vor allem in der Wand rechts":
        "Portes ou [Öffnung:pl] surtout dans [Wand:le] de droite",
    "Undicht": "Non étanche",
    "Vom Boden bis zum höchsten Punkt des Dachs": "Du terrain au point le plus haut [Dach:du]",
    "Wind lotrecht": "[Wind:Sg], vertical",
    "Wind längs": "[Wind:Sg], longitudinal",
    "Wind quer": "[Wind:Sg], transversal",
    "Winddruck auf die Flächen": "Pression [Wind:du] sur les surfaces",
    "Winddruck aussen und innen, in kN/m²":
        "Pression [Wind:du] à l’extérieur et à l’intérieur, en kN/m²",
    "Windkraft lotrecht": "Force verticale [Wind:du]",
    "Windkraft längs des Firsts": "Force [Wind:du] le long [First:du]",
    "Windkraft quer zum First": "Force [Wind:du] perpendiculaire [First:au]",
    "Windkräfte auf das ganze Gebäude": "Forces [Wind:du] sur l’ensemble [Gebäude:du]",
    "Windlast": "[Windlast:Sg]",
    "Zum Beispiel: {flaeche}, Wind {richtung}": "Par exemple : {flaeche}, [Wind:sg] {richtung}",
    "anderer|staudruck": "autre",
    "die nächste": "le plus proche",
    "h : b : d = {h} : {b:g} : 1, Flachdach": "h : b : d = {h} : {b:g} : 1, [Flachdach:sg]",
    "h : b : d = {h} : {b:g} : 1, Pultdach {neigung:g}°":
        "h : b : d = {h} : {b:g} : 1, [Pultdach:sg] {neigung:g}°",
    "h : b : d = {h} : {b:g} : 1, Satteldach {links:g}° und {rechts:g}°":
        "h : b : d = {h} : {b:g} : 1, [Satteldach:sg] {links:g}° et {rechts:g}°",
    "h : b : d = {h} : {b:g} : 1, Satteldach {neigung:g}°":
        "h : b : d = {h} : {b:g} : 1, [Satteldach:sg] {neigung:g}°",
    "hinten": "arrière",
    "vorn": "avant",
    "mit|wind": "avec",
    "ohne|wind": "sans",
    (
        "vom Boden bis zum höchsten Punkt des Dachs, nur für den Wind: Dort gilt der Staudruck, "
        "für das ganze Gebäude ({stelle})"):
        (
            "du terrain au point le plus haut [Dach:du], seulement pour [Wind:le] : [Staudruck:le]"
            " y est calculée, pour l’ensemble [Gebäude:du] ({stelle})"),
    "{kraft}, Wind {richtung}": "{kraft}, [Wind:sg] {richtung}",
    "{phi:g}°, schräg von links": "{phi:g}°, en oblique de gauche",
    "{phi:g}°, schräg von rechts": "{phi:g}°, en oblique de droite",
    "{phi:g}°, von hinten": "{phi:g}°, de l’arrière",
    "{phi:g}°, von links": "{phi:g}°, de gauche",
    "{phi:g}°, von rechts": "{phi:g}°, de droite",
    "Über {grenze:g} m gilt in der Geländekategorie {gewaehlt} das Profil der Kategorie {gilt}.":
        (
            "Au-dessus de {grenze:g} m, la répartition de la vitesse de la catégorie {gilt} est "
            "valable dans [Geländekategorie:le] {gewaehlt}."),
    "überall gleich": "partout pareil",
    (
        "Der Staudruck gilt am höchsten Punkt des Gebäudes und über seine ganze Höhe gleich "
        "({stelle}). Alle Werte sind charakteristisch, ohne Lastbeiwert."):
        (
            "[Staudruck:Le] est calculée au point le plus haut [Gebäude:du] et reste identique sur"
            " toute la hauteur ({stelle}). Toutes les valeurs sont caractéristiques, sans "
            "facteur [Last:de]."),
    (
        "je rauher der Boden rundherum, desto schwächer der Wind: Am Seeufer ist der Staudruck "
        "fast doppelt so gross wie mitten in der Stadt ({stelle})"):
        (
            "plus le terrain alentour est rugueux, plus [Wind:le] est faible : sur la rive d’un "
            "lac, [Staudruck:le] est presque deux fois plus grande qu’au milieu d’une ville "
            "({stelle})"),
    "Am Ufer eines Sees": "Sur la rive d’un lac",
    (
        "Sie greifen mindestens 5 % der Gebäudelänge neben der Mitte an und verdrehen das Gebäude "
        "({stelle})."):
        (
            "Elles agissent à au moins 5 % de la longueur [Gebäude:du] à côté du centre et le font"
            " tourner sur lui-même ({stelle})."),
    (
        "Unter {z:g} m bleibt der Staudruck in dieser Geländekategorie gleich: Gerechnet wird mit "
        "dieser Höhe."):
        (
            "En dessous de {z:g} m, [Staudruck:le] reste identique dans cette "
            "[Geländekategorie:sg] : c’est cette hauteur qui est retenue."),
    (
        "in der Karte der Norm am Standort ablesen ({stelle}); auf Kämmen und in den "
        "Übergangszonen gilt ein anderer Wert"):
        (
            "à lire pour le site sur la carte [Norm:du] ({stelle}) ; sur les crêtes et dans les "
            "zones de transition, une autre valeur est valable"),
    "Auf dem Dach von «{gebaeude}» liegt der Schnee nur gleichmässig – dieses Lastbild wählen.":
        (
            "Sur [Dach:le] de « {gebaeude} », [Schnee:le] n’est répartie qu’uniformément – choisir"
            " cette disposition."),
    "Aussen weniger innen: der grössere der beiden Werte":
        "Extérieur moins intérieur : la plus grande des deux valeurs",
    "Aussen weniger innen: der kleinere der beiden Werte, meist negativ":
        "Extérieur moins intérieur : la plus petite des deux valeurs, le plus souvent négative",
    "Bei «{gebaeude}» ist die Windlast ausgeschaltet – dort in der Kachel «Wind» einschalten.":
        (
            "Pour « {gebaeude} », [Windlast:le] est désactivée – l’activer là-bas dans la tuile "
            "« [Wind:Sg] »."),
    "Den Wert selbst eingeben": "Saisir la valeur soi-même",
    (
        "Der Winddruck eines Gebäudes aus der App «Schnee und Wind»; ändert es sich, ändert sich "
        "die Last mit"):
        (
            "La pression [Wind:du] sur [Gebäude:un] de l’app « [Schnee:Sg] et [Wind:sg] » ; s’il "
            "change, [Last:le] change avec lui"),
    "Die Achse des Stabs, die am ehesten in Richtung des Winddrucks zeigt":
        "[Achse:Le] [Stab:du] le plus proche de la direction de la pression [Wind:du]",
    (
        "Die Schneelast eines Gebäudes aus der App «Schnee und Wind»; ändert es sich, ändert sich "
        "die Last mit"):
        (
            "[Schneelast:Le] sur [Gebäude:un] de l’app « [Schnee:Sg] et [Wind:sg] » ; s’il change,"
            " [Last:le] change avec lui"),
    "Einflussbreite [m]": "[Einflussbreite:Sg] [m]",
    "Flächenlast [kN/m²]": "[Flächenlast:Sg] [kN/m²]",
    (
        "Für «{gebaeude}» gilt Tabelle {nummer}, und sie hat keinen Wind unter {phi} – eine andere"
        " Richtung wählen: {richtungen}."):
        (
            "Le tableau {nummer} s’applique à « {gebaeude} », et il n’a pas [Wind:de] à {phi} – "
            "choisir une autre direction : {richtungen}."),
    "Lastmodell 1: Der Schnee liegt überall":
        "Schéma [Last:de] 1 : [Schnee:le] est répartie partout",
    "Lastmodell 2: links liegt nur die Hälfte":
        "Schéma [Last:de] 2 : à gauche, il n’en reste que la moitié",
    "Lastmodell 2: rechts liegt nur die Hälfte":
        "Schéma [Last:de] 2 : à droite, il n’en reste que la moitié",
    "Linienlast [kN/m]": "[Linienlast:Sg] [kN/m]",
    "Schnee": "[Schnee:Sg]",
    "Schnee, {bild}: {seite}": "[Schnee:Sg], {bild} : {seite}",
    "Wind {richtung}: {flaeche}, {druck}": "[Wind:Sg] {richtung} : {flaeche}, {druck}",
    "Woher": "Origine",
    "grösster Druck": "pression maximale",
    "grösster Sog": "succion maximale",
    "in y des Stabs": "selon y [Stab:du]",
    "in z des Stabs": "selon z [Stab:du]",
    "links verweht": "côté gauche balayé",
    "rechts verweht": "côté droit balayé",
    "{gebaeude} – {last}": "{gebaeude} – {last}",
    "A1: Zimmer, Küchen, Hotel- und Krankenzimmer":
        "A1 : chambres, cuisines, chambres d’hôtel et d’hôpital",
    "A2: Balkone": "A2 : balcons",
    "A3: Treppen": "A3 : escaliers",
    "Autos": "voitures",
    "B: Büroflächen": "B : surfaces de bureaux",
    "Balkon": "balcon",
    "Beiwerte je Lastfall ({stelle})": "Facteurs par [Lastfall:sg] ({stelle})",
    "Büro": "bureau",
    "C1: Räume mit Tischen und Stühlen, etwa Restaurants":
        "C1 : locaux avec tables et chaises, p. ex. restaurants",
    "C2: Säle mit fester Bestuhlung": "C2 : salles à sièges fixes",
    "C3: freie Flächen für viele Leute, Sport und Spiel":
        "C3 : surfaces libres pour la foule, le sport et le jeu",
    "D: Läden und Warenhäuser": "D : magasins et grands magasins",
    "Die Nutzlast der Norm für die Nutzung der Fläche, etwa 2 kN/m² in Wohnräumen":
        (
            "[Nutzlast:Le] [Norm:du] pour l’utilisation de la surface, p. ex. 2 kN/m² dans les "
            "pièces d’habitation"),
    "Die Nutzlasten sind charakteristische Werte nach {stelle}.":
        "[Nutzlast:Les] sont des [charakteristischer Wert:pl] selon {stelle}.",
    (
        "Die ständigen Lasten wirken alle mit {sup:g} oder alle mit {inf:g} ({gamma}). Von den "
        "veränderlichen führt je eine, die übrigen begleiten sie mit ψ₀; eine, die entlastet, "
        "fällt weg. Im Namen steht die führende zuerst. Von Schnee, Wind und Temperatur wirkt "
        "immer nur ein Lastfall."):
        (
            "[Last:Les] permanentes agissent toutes avec {sup:g} ou toutes avec {inf:g} ({gamma})."
            " Parmi les variables, une seule est prépondérante à la fois, les autres "
            "l’accompagnent avec ψ₀ ; celle qui soulage est omise. Dans le nom, la prépondérante "
            "vient en premier. Pour [Schnee:le], [Wind:le] et la température, un seul "
            "[Lastfall:sg] agit à la fois."),
    "Die ψ hängen von der Höhe über Meer ab": "Les ψ dépendent de l’altitude",
    "Eigengewicht und Auflast: wirken immer, mit 1.35 oder, wo sie entlasten, mit 0.80":
        (
            "[Eigengewicht:Sg] et [Auflast:sg] : agissent toujours, avec 1.35 ou, là où ils "
            "soulagent, avec 0.80"),
    "Eine veränderliche Last mit γ und ψ von Hand, etwa Erd- oder Wasserdruck":
        "Une [Last:sg] variable avec γ et ψ à la main, p. ex. [Erddruck:sg] ou pression de l’eau",
    "F: Fahrzeuge unter 3.5 t": "F : véhicules de moins de 3.5 t",
    (
        "Für sich allein, ohne die Flächenlast, zu prüfen: eine Einzellast von {Q:g} kN auf 50 × "
        "50 mm."):
        "À vérifier seule, sans [Flächenlast:le] : [Einzellast:un] de {Q:g} kN sur 50 × 50 mm.",
    "G: Fahrzeuge von 3.5 t bis 16 t": "G : véhicules de 3.5 t à 16 t",
    "GZG häufig: {wirkend}": "ELS fréquent : {wirkend}",
    "GZG quasi-ständig: {wirkend}": "ELS quasi permanent : {wirkend}",
    "GZG selten: {wirkend}": "ELS rare : {wirkend}",
    "GZT günstig: {wirkend}": "ELU favorable : {wirkend}",
    "GZT: {wirkend}": "ELU : {wirkend}",
    "Gebrauch (GZG), häufige Lastfälle: wo es im Betrieb stört":
        (
            "[Gebrauchstauglichkeit:Sg] (ELS), [Lastfall:pl] fréquents : là où cela gêne "
            "l’exploitation"),
    "Gebrauch (GZG), quasi-ständige Lastfälle: was lange wirkt, etwa für Risse und Kriechen":
        (
            "[Gebrauchstauglichkeit:Sg] (ELS), [Lastfall:pl] quasi permanents : ce qui agit "
            "longtemps, p. ex. pour [Riss:les] et [Kriechen:le]"),
    "Gebrauch (GZG), seltene Lastfälle: wo ein Schaden bleibt":
        "[Gebrauchstauglichkeit:Sg] (ELS), [Lastfall:pl] rares : là où un dommage subsiste",
    "Gebrauch, {art}": "[Gebrauchstauglichkeit:Sg], {art}",
    (
        "Gleichzeitig wirkt eine Achse mit {Q:g} kN: zwei Einzellasten zu {halb:g} kN im Abstand "
        "von 1.8 m. Diese von Hand dazu eingeben."):
        (
            "Un essieu de {Q:g} kN agit en même temps : deux [Einzellast:pl] de {halb:g} kN à 1.8 "
            "m l’une de l’autre. Les saisir en plus, à la main."),
    "Grenzzustand der Tragsicherheit (GZT): mit Lastbeiwerten":
        "[Tragsicherheit:Sg] (ELU) : avec facteurs [Last:de]",
    "H: Dächer, die nur für den Unterhalt betreten werden":
        "H : [Dach:pl] accessibles seulement pour l’entretien",
    "Kategorie A: Wohnräume, Hotelzimmer, Balkone, Treppen":
        "Catégorie A : pièces d’habitation, chambres d’hôtel, balcons, escaliers",
    "Kategorie B: Büroflächen": "Catégorie B : surfaces de bureaux",
    "Kategorie C: Schulen, Restaurants, Säle, Sportflächen":
        "Catégorie C : écoles, restaurants, salles, surfaces de sport",
    "Kategorie D: Läden und Warenhäuser": "Catégorie D : magasins et grands magasins",
    "Kategorie E: Lager, Bibliotheken, Fabriken": "Catégorie E : entrepôts, bibliothèques, usines",
    "Lager|nutzung": "entrepôt",
    "Kategorie F: Fahrzeuge unter 3.5 t, Parkhäuser":
        "Catégorie F : véhicules de moins de 3.5 t, parkings",
    "Kategorie G: Fahrzeuge von 3.5 t bis 16 t": "Catégorie G : véhicules de 3.5 t à 16 t",
    "Kategorie H: Dächer, die nur für den Unterhalt betreten werden":
        "Catégorie H : [Dach:pl] accessibles seulement pour l’entretien",
    "Kombinationen aus den Einwirkungen": "Combinaisons à partir [Einwirkung:des]",
    "Kombinationen: {art}": "Combinaisons : {art}",
    "Lasten aus Schnee, Wind und Nutzung":
        "[Last:Pl] dues [Schnee:au], [Wind:au] et à l’utilisation",
    "Lastwagen": "camions",
    "Menschen dicht": "foule",
    "Noch nicht gewählt": "Pas encore choisi",
    "Nutzlast {nutzung}: {was}": "[Nutzlast:Sg] {nutzung} : {was}",
    "Personen, Möbel, Lager, Fahrzeuge – die ψ kommen aus der Kategorie":
        "Personnes, meubles, stocks, véhicules – les ψ viennent de la catégorie",
    "Temperatur": "température",
    "Treppe": "escalier",
    "Verkauf": "vente",
    "Versammlung": "réunion",
    "Von mehreren Lastfällen Temperatur wirkt immer nur einer":
        "De plusieurs [Lastfall:pl] de température, un seul agit à la fois",
    "Von mehreren Lastfällen Wind wirkt immer nur einer":
        "De plusieurs [Lastfall:pl] [Wind:de], un seul agit à la fois",
    "Wohnen": "habitation",
    "Wohnraum": "pièce d’habitation",
    "eigene Beiwerte": "facteurs propres",
    "feste Sitze": "sièges fixes",
    "mit Tischen": "avec tables",
    "noch offen": "encore ouvert",
    "nur ständige Lasten": "[Last:pl] permanentes seules",
    "quasi-ständig": "quasi permanent",
    "selten": "rare",
    (
        "Linienlast ist Flächenlast mal Einflussbreite. Schnee und Nutzlast wirken lotrecht je m "
        "Grundriss, Wind quer zum Stab: Druck ist positiv, Sog negativ."):
        (
            "[Linienlast:Le] est [Flächenlast:le] multipliée par [Einflussbreite:le]. [Schnee:Le] "
            "et [Nutzlast:le] agissent verticalement par m en plan, [Wind:le] perpendiculairement "
            "à [Stab:le] : la pression est positive, la succion négative."),
}
