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
}
