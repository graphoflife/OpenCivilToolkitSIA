# Die Sätze aus opencivil/boeschung/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Angaben zur Böschung": "Données [Böschung:du]",
    "Ausdehnung": "Étendue",
    "Beiwert der veränderlichen Lasten, quasi-ständig":
        "Coefficient [Last:des] variables, quasi permanent",
    "Beiwert für die Ausdehnung des Bruchkörpers": "Coefficient pour l’étendue [Gleitkörper:du]",
    "Bishop": "Bishop",
    "Das Wasser strömt parallel zum Hang, sein Spiegel t_w lotrecht unter dem Gelände":
        "L’eau s’écoule parallèlement au versant, son niveau t_w verticalement sous le terrain",
    (
        "Der Anker {a.name} ist stärker festgesetzt, als er trägt: γ_A · P_0 = "
        "{a_gamma_a_a_p_0:.1f} kN ist mehr als R_k / γ_M = {a_r_k_a_gamma_m:.1f} kN (SIA 267:2013,"
        " Gl. (60)). Er zählt mit R_k / γ_M."):
        (
            "[Anker:Le] {a.name} est bloqué à une force supérieure à ce qu’il peut reprendre : γ_A"
            " · P_0 = {a_gamma_a_a_p_0:.1f} kN dépasse R_k / γ_M = {a_r_k_a_gamma_m:.1f} kN (SIA "
            "267:2013, éq. (60)). Il compte avec R_k / γ_M."),
    (
        "Der Boden ist gesättigt mit γ_g = {gamma_g:.1f} kN/m³ nicht schwerer als das Wasser mit "
        "γ_w = {gamma_w:.1f} kN/m³ – unter dem Grundwasserspiegel trüge er nichts."):
        (
            "Saturé, avec γ_g = {gamma_g:.1f} kN/m³, [Boden:le] n’est pas plus lourd que l’eau avec "
            "γ_w = {gamma_w:.1f} kN/m³ – sous [Grundwasserspiegel:le], il ne porterait rien."),
    (
        "Der Gleitkörper, den das Suchraster {s.raster.name} fand, reicht bis an den Rand des "
        "Schnitts: dahinter kann ein ungünstigerer liegen – die Schichten weiter zeichnen."):
        (
            "[Gleitkörper:Le] trouvée par la grille de recherche {s.raster.name} atteint [Rand:le]"
            " de [Schnitt:le] : une plus défavorable peut se trouver au-delà – dessiner les "
            "couches plus loin."),
    (
        "Der Grundwasserspiegel liegt mit t_w = {h.t_w:.2f} m nicht über der Gleitfläche in t = "
        "{h.t:.2f} m: das Wasser zählt nicht, der Hang rechnet wie trocken."):
        (
            "Avec t_w = {h.t_w:.2f} m, [Grundwasserspiegel:le] ne se trouve pas au-dessus de "
            "[Gleitfläche:le] à t = {h.t:.2f} m : l’eau ne compte pas, le versant est calculé "
            "comme sec."),
    "Der Hang ist trocken – oder das Wasser steht tiefer als die Gleitfläche":
        "Le versant est sec – ou l’eau est plus basse que [Gleitfläche:le]",
    "Der ausgeschlossene Gleitkreis {k.kreis.name} {k.grund} – er schliesst nichts aus.":
        "Le cercle de [Gleiten:sg] exclu {k.kreis.name} {k.grund} – il n’exclut rien.",
    (
        "Die Absenkung {b.absenkung[0].name} braucht einen Grundwasserspiegel, von dem das Wasser "
        "absinkt – ihn mit dem Werkzeug «Grundwasser» zeichnen, wie er vor der Absenkung steht."):
        (
            "L’abaissement {b.absenkung[0].name} nécessite [Grundwasserspiegel:un] à partir duquel"
            " l’eau s’abaisse – le dessiner avec l’outil « [Grundwasser:Sg] », tel qu’il se trouve"
            " avant l’abaissement."),
    (
        "Die Absenkung {nachher.name} liegt bei x = {ort_x} m über dem Grundwasserspiegel "
        "{vorher.name} – nach einer Absenkung steht das Wasser tiefer, nirgends höher."):
        (
            "L’abaissement {nachher.name} se trouve, à x = {ort_x} m, au-dessus "
            "[Grundwasserspiegel:du] {vorher.name} – après un abaissement, l’eau est plus basse, "
            "nulle part plus haute."),
    (
        "Die Last {l.name} reicht über den Schnitt hinaus, der von x = {ort_x0} bis {ort_x1} m "
        "geht: daneben liegt kein Gelände, dort zählt sie nicht."):
        (
            "[Last:Le] {l.name} dépasse [Schnitt:le], qui va de x = {ort_x0} à {ort_x1} m : à "
            "côté, il n’y a pas de terrain, elle n’y compte pas."),
    "Die Schicht {name}": "La couche {name}",
    (
        "Die Schicht {name} ist gesättigt mit γ_g = {gamma_g:.1f} kN/m³ nicht schwerer als das "
        "Wasser mit γ_w = {gamma_w:.1f} kN/m³ – unter dem Grundwasserspiegel trüge sie nichts."):
        (
            "Saturée, avec γ_g = {gamma_g:.1f} kN/m³, la couche {name} n’est pas plus lourde que "
            "l’eau avec γ_w = {gamma_w:.1f} kN/m³ – sous [Grundwasserspiegel:le], elle ne "
            "porterait rien."),
    (
        "Die Suche des Suchrasters {raster} hielt nach {n} {was} an, beim Höchstwert, ehe der "
        "Simplex sich zusammenzog: ein etwas kleineres F ist möglich."):
        (
            "La recherche de la grille de recherche {raster} s’est arrêtée après {n} {was}, au "
            "nombre maximal, avant que le simplexe ne se contracte : un F légèrement plus petit "
            "est possible."),
    "Die Wand {w.name} hat keine Länge – sie braucht einen Kopf und einen Fuss.":
        "[Wand:Le] {w.name} n’a pas de longueur – il lui faut une tête et un pied.",
    "Die Wand {w.name} hält nichts: {h.grund}.": "[Wand:Le] {w.name} ne retient rien : {h.grund}.",
    "Die Wand {w.name} liegt waagrecht – sie geht von ihrem Kopf hinunter zum Fuss.":
        "[Wand:Le] {w.name} est horizontale – elle descend de sa tête à son pied.",
    (
        "Die Wand {w.name}: die Gleitfläche kreuzt sie bei ({ort_x}; {ort_y}), {h.einbindung:.2f} "
        "m über ihrem Fuss"):
        (
            "[Wand:Le] {w.name} : [Gleitfläche:le] la croise en ({ort_x} ; {ort_y}), "
            "{h.einbindung:.2f} m au-dessus de son pied"),
    "Drei": "Trois",
    "Ein Grundwasserspiegel genügt: {w.name} ist einer zu viel.":
        "Un seul [Grundwasserspiegel:sg] suffit : {w.name} est de trop.",
    "Eine Absenkung genügt: {w.name} ist eine zu viel.":
        "Un seul abaissement suffit : {w.name} est de trop.",
    "Ende\\ (x;\\ y)\\ [\\mathrm{{m}}]": "Extrémité\\ (x\\,;\\ y)\\ [\\mathrm{{m}}]",
    "Erfüllungsgrad Geländebruch": "[Erfüllungsgrad:Sg] de la stabilité générale",
    "Fellenius": "Fellenius",
    "Fuss\\ (x;\\ y)\\ [\\mathrm{{m}}]": "Pied\\ (x\\,;\\ y)\\ [\\mathrm{{m}}]",
    "Geländebruch": "Stabilité générale",
    "Gleitfläche": "[Gleitfläche:Sg]",
    "Gleitflächen": "[Gleitfläche:Pl]",
    "Grundwasserspiegel {spiegel}.":
        "[Grundwasserspiegel:Sg] {spiegel}.",
    (
        "Im Erdbeben rechnet das Werkzeug den Erdwiderstand vor der Wand {w.name} wie ohne, obwohl"
        " er dann kleiner ist (SIA 267:2013, 7.5.3.4). Wo das zählt, ihren Widerstand von Hand "
        "eingeben."):
        (
            "En cas de [Erdbeben:sg], l’outil calcule [Erdwiderstand:le] devant [Wand:le] {w.name}"
            " comme sans [Erdbeben:sg], bien qu’elle soit alors plus faible (SIA 267:2013, "
            "7.5.3.4). Là où cela compte, saisir à la main la [Widerstand:sg] de [Wand:le]."),
    (
        "Im Schnitt gezeichnet: Schichten, Wasser, Gleitkreise und Gleitpolygone, Suchraster, "
        "Lasten, Wände und Anker"):
        (
            "Dessiné dans [Schnitt:le] : couches, eau, cercles et polygones de [Gleiten:sg], "
            "grilles de recherche, [Last:pl], [Wand:pl] et [Anker:pl]"),
    (
        "In {_lamellen_gehoben} fiele {zeichen} unter {TEILER_MIN:.1f}: die Gleitfläche steigt "
        "dort steil an, und die Lamelle trüge rechnerisch zu viel. Dort zählt {zeichen} = "
        "{TEILER_MIN:.1f} (mit * markiert) – nach Vorgabe, nicht nachgeschlagen, auf der sicheren "
        "Seite."):
        (
            "Dans {_lamellen_gehoben}, {zeichen} tomberait sous {TEILER_MIN:.1f} : "
            "[Gleitfläche:le] y monte fortement, et [Lamelle:le] porterait en théorie trop. On y "
            "prend {zeichen} = {TEILER_MIN:.1f} (marqué d’un *) – par défaut, non vérifié dans "
            "[Norm:le], du côté de la sécurité."),
    (
        "In {_lamellen_zug} fällt die Gleitfläche so steil ab, dass n_α unter {TEILER_MIN:.1f} "
        "fiele, und die Lamelle zöge rechnerisch an der Gleitfläche. Zug hält der Boden nicht: "
        "dort zählt nur, was ihr Gewicht an der Gleitfläche hält, R_i = F · (G + V) / (sin α · cos"
        " α) (mit † markiert) – nach Vorgabe, nicht nachgeschlagen, auf der sicheren Seite."):
        (
            "Dans {_lamellen_zug}, [Gleitfläche:le] descend si fortement que n_α tomberait sous "
            "{TEILER_MIN:.1f}, et [Lamelle:le] tirerait en théorie sur [Gleitfläche:le]. [Boden:Le] ne"
            " reprend pas de traction : seul y compte ce que son poids retient sur "
            "[Gleitfläche:le], R_i = F · (G + V) / (sin α · cos α) (marqué d’une †) – par défaut, "
            "non vérifié dans [Norm:le], du côté de la sécurité."),
    (
        "In {lamellen} drückt das Porenwasser stärker, als die Lamelle auf die Gleitfläche drückt:"
        " dort zählt keine Reibung."):
        (
            "Dans {lamellen}, l’eau interstitielle pousse plus fort que [Lamelle:le] ne presse sur"
            " [Gleitfläche:le] : aucun frottement n’y compte."),
    "Janbu": "Janbu",
    "Kopf\\ (x;\\ y)\\ [\\mathrm{{m}}]": "Tête\\ (x\\,;\\ y)\\ [\\mathrm{{m}}]",
    "Kreisen": "cercles",
    "Lamelle": "[Lamelle:Sg]",
    "Lamelle je Lastfall": "[Lamelle:Sg] par [Lastfall:sg]",
    "Lamelle {nummern[0]}": "[Lamelle:Sg] {nummern[0]}",
    "Lastbeiwert der veränderlichen Lasten": "Coefficient de [Last:sg] [Last:des] variables",
    "Lastbeiwert veränderlich": "Coefficient de [Last:sg], variable",
    "Liegt immer, etwa eine Aufschüttung: zählt 1.0-fach wie das Gewicht des Bodens":
        "Toujours présente, par exemple un remblai : compte 1.0 fois, comme le poids [Boden:du]",
    (
        "Liegt nicht immer, etwa Verkehr: zählt γ_Q-fach – oder gar nicht, wo der Gleitkörper ohne"
        " sie ungünstiger ist"):
        (
            "Pas toujours présente, par exemple le trafic : compte γ_Q fois – ou pas du tout, là "
            "où [Gleitkörper:le] est plus défavorable sans elle"),
    "Nachweis": "[Nachweis:Sg]",
    "Nur das Gewicht, die Lasten und das Wasser": "Seulement le poids, [Last:les] et l’eau",
    "Partialfaktor c'": "[Partialfaktor:Sg] c'",
    "Partialfaktor der Kohäsion": "[Partialfaktor:Sg] de [Kohäsion:le]",
    "Partialfaktor der undrainierten Scherfestigkeit":
        "[Partialfaktor:Sg] de [Scherfestigkeit:le] non drainée",
    "Partialfaktor des Reibungswinkels": "[Partialfaktor:Sg] de [Reibungswinkel:le]",
    "Partialfaktor s_u": "[Partialfaktor:Sg] s_u",
    "Partialfaktor tan φ'": "[Partialfaktor:Sg] tan φ'",
    "Polygonzügen": "lignes polygonales",
    "Scherwiderstand, Bemessungswert": "[Widerstand:Sg] au [Schub:sg], [Bemessungswert:sg]",
    (
        "Schwedische Methode: jede Lamelle für sich, ohne Kräfte zwischen ihnen – einfacher, F "
        "meist etwas kleiner"):
        (
            "[Verfahren:Sg] suédoise : chaque [Lamelle:sg] pour elle-même, sans forces entre elles"
            " – plus simple, F généralement un peu plus petit"),
    "Suche": "Recherche",
    "Suchraster {name}: {raster}. Es zählen {zaehlen}.":
        "Grille de recherche {name} : {raster}. Comptent : {zaehlen}.",
    "Suchraster {name}: {raster}. Es zählen {zaehlen}; {nicht}.":
        "Grille de recherche {name} : {raster}. Comptent : {zaehlen} ; {nicht}.",
    "Treibende Kräfte": "Forces motrices",
    "Treibende Kräfte, ohne was Wände und Anker halten":
        "Forces motrices, sans ce que retiennent [Wand:les] et [Anker:les]",
    (
        "Vereinfacht nach Bishop: die Lamellen stützen einander waagrecht – meist genauer, F etwas"
        " grösser"):
        (
            "Bishop simplifiée : [Lamelle:les] s’appuient horizontalement les unes sur les autres "
            "– généralement plus précise, F un peu plus grand"),
    "Verhalten": "Comportement",
    "Veränderliche Lasten": "[Last:Pl] variables",
    "Vier": "Quatre",
    "Was sie einem Gleitkörper entgegenhält, den sie kreuzt, je Meter eingegeben":
        "Ce qu’elle oppose à [Gleitkörper:un] qu’elle traverse, saisi par mètre",
    "Widerstandsbeiwert": "[Widerstandsbeiwert:Sg]",
    "Widerstandsbeiwert des Geländebruchs": "[Widerstandsbeiwert:Sg] pour la stabilité générale",
    (
        "Wände und Anker halten allein, was den Gleitkörper treibt: ΔR_d = {s.halt:.1f} kN/m ≥ E_d"
        " = {s.E:.1f} kN/m."):
        (
            "[Wand:Les] et [Anker:les] retiennent à eux seuls ce qui pousse [Gleitkörper:le] : "
            "ΔR_d = {s.halt:.1f} kN/m ≥ E_d = {s.E:.1f} kN/m."),
    "Zwei": "Deux",
    "ein Mittelpunkt": "un centre",
    "im Erdbeben": "avec [Erdbeben:sg]",
    "je {len_radien} Radien von {radien[0]:.2f} bis {radien2:.2f} m":
        "{len_radien} rayons chacun, de {radien[0]:.2f} à {radien2:.2f} m",
    "mit den veränderlichen Lasten {faktor}-fach": "avec [Last:les] variables {faktor} fois",
    "ohne Erdbeben": "sans [Erdbeben:sg]",
    "ständig": "permanente",
    "teilt c'_k der drainierten Schichten": "divise c'_k des couches drainées",
    "teilt s_u,k der undrainierten Schichten": "divise s_u,k des couches non drainées",
    "teilt tan φ'_k der drainierten Schichten": "divise tan φ'_k des couches drainées",
    "unendlich lange Böschung": "[Böschung:sg] infini",
    "ungünstigere": "plus défavorable",
    "ungünstigste": "plus défavorable",
    (
        "vervielfacht die veränderlichen Lasten; jeder Gleitkörper rechnet auch ohne sie, und das "
        "kleinere F zählt"):
        (
            "multiplie [Last:les] variables ; chaque [Gleitkörper:sg] est aussi calculée sans "
            "elles, et le plus petit F compte"),
    "veränderlich": "variable",
    "{raster.n_x} × {raster.n_y} Mittelpunkte": "{raster.n_x} × {raster.n_y} centres",
    (
        "{s.verfahren.beschriftung} hat nach 100 Schritten kein festes F gefunden – die letzte "
        "Zahl gilt."):
        (
            "{s.verfahren.beschriftung} n’a pas trouvé de F stable après 100 itérations – la "
            "dernière valeur s’applique."),
    "{satz}, unendlich lange Böschung mit F = {s.F:.2f}.":
        "{satz}, [Böschung:sg] infini avec F = {s.F:.2f}.",
    "{self.name}, Polygon": "{self.name}, polygone",
    "{wer} hat nur einen Punkt – eine Linie braucht zwei.":
        "{wer} n’a qu’un point – une ligne en demande deux.",
    (
        "{wer} läuft bei x = {ort_zurueck} m zurück – senkrecht springen darf die Linie, zurück "
        "laufen nicht: einen Überhang rechnet das Werkzeug nicht."):
        (
            "{wer} revient en arrière à x = {ort_zurueck} m – la ligne peut sauter verticalement, "
            "mais pas revenir en arrière : l’outil ne calcule pas de surplomb."),
    (
        "{wer} reicht nicht über die ganze Breite des Schnitts, von x = {ort_x0} bis {ort_x1} m: "
        "{wo}."):
        (
            "{wer} ne couvre pas toute la largeur de [Schnitt:le], de x = {ort_x0} à {ort_x1} m : "
            "{wo}."),
    "{wer} steht senkrecht – die Linie muss von einem Rand des Schnitts zum anderen gehen.":
        (
            "{wer} se dresse à la verticale – la ligne doit aller d’un [Rand:sg] de [Schnitt:le] à"
            " l’autre."),
    "{wer} trägt nichts – {satz}.": "{wer} ne porte rien – {satz}.",
    (
        "{zahlwort} Lastfälle – {liste}. Es zählt der {welcher}, {zaehlt}; für ihn "
        "gelten die Zahlen hier."):
        (
            "{zahlwort} [Lastfall:pl] – {liste}. C’est le {welcher} qui compte, "
            "{zaehlt} ; les valeurs données ici s’y rapportent."),
    "mit": "avec",
    "ohne": "sans",
    "unendlich lang": "infiniment long",
    "beliebig": "quelconque",
    (
        "Dazu die Bemessungssituation Erdbeben: jede Lamelle trägt waagrecht die Ersatzkraft nach "
        "SIA 267, Gl. (23), die veränderlichen Lasten zählen ψ_2-fach – das kleinere F zählt"):
        (
            "En plus la situation de [Bemessung:sg] [Erdbeben:sg] : chaque [Lamelle:sg] porte "
            "horizontalement la [Ersatzkraft:sg] selon SIA 267, éq. (23), les [Last:pl] variables "
            "comptent avec ψ_2 – le plus petit F est déterminant"),
    (
        "Ein Hang, der sich ohne Ende gleich fortsetzt: eine Neigung, eine Gleitfläche parallel "
        "dazu und ein Boden – eine Lamelle genügt"):
        (
            "Un versant qui se poursuit sans fin de la même manière : une inclinaison, une "
            "[Gleitfläche:sg] parallèle et [Boden:un] – une [Lamelle:sg] suffit"),
    (
        "Als Dübel unter der Gleitfläche, wie ein Pfahl quer zu seiner Achse: aus dem "
        "Erdwiderstand und dem Biegewiderstand M_Rd, höchstens V_Rd"):
        (
            "Comme goujon sous [Gleitfläche:le], tel [Pfahl:un] sollicité perpendiculairement à "
            "son [Achse:sg] : à partir de [Erdwiderstand:le] et de [Biegewiderstand:le] M_Rd, au "
            "plus V_Rd"),
    (
        "Eine Böschung oder freie Schwergewichtsmauer mit der grösseren Verschiebung der Tabelle "
        "2, 300 · a_gd/g · S mm, oder eine verankerte Wand, die sich mindestens so weit "
        "verschieben darf"):
        (
            "[Böschung:Un] ou un mur-poids libre avec [Verschiebung:le] le plus grand du tableau "
            "2, 300 · a_gd/g · S mm, ou [Wand:un] ancrée qui peut se déplacer au moins autant"),
    (
        "Eine Böschung oder freie Schwergewichtsmauer mit der kleineren Verschiebung der Tabelle "
        "2, 200 · a_gd/g · S mm, oder eine verankerte Wand, die sich 200 bis 300 · a_gd/g · S mm "
        "verschieben darf"):
        (
            "[Böschung:Un] ou un mur-poids libre avec [Verschiebung:le] le plus petit du tableau "
            "2, 200 · a_gd/g · S mm, ou [Wand:un] ancrée qui peut se déplacer de 200 à 300 · "
            "a_gd/g · S mm"),
    (
        "Eine verankerte Wand, die sich weniger als 200 · a_gd/g · S mm verschieben darf, oder "
        "eine Wand, die auf Biegung trägt, abgestützt oder ein Widerlager ist"):
        (
            "[Wand:Un] ancrée qui peut se déplacer de moins de 200 · a_gd/g · S mm, ou [Wand:un] "
            "qui porte en [Biegung:sg], est étayée ou constitue une culée"),
    (
        "in der Regel 1.0 bis 1.2 – gegen 1.2, wo das Modell den Bruch nur grob trifft oder auf "
        "die Festigkeit empfindlich reagiert"):
        (
            "en général 1.0 à 1.2 – vers 1.2 là où la modélisation ne représente [Bruch:le] que "
            "grossièrement ou est sensible [Scherfestigkeit:au]"),
    (
        "in üblichen Gleitkreisberechnungen 1.5; 2.0 bis 2.5 für grosse Bruchkörper, über 10 m "
        "mächtig oder über 30 m ausgedehnt; 1.0 für kleine wie ein Erddruckkeil"):
        (
            "dans [Berechnung:les] usuels par cercles de [Gleiten:sg] 1.5 ; 2.0 à 2.5 pour de "
            "grandes [Gleitkörper:pl], de plus de 10 m d’épaisseur ou de plus de 30 m d’étendue ; "
            "1.0 pour les petites, comme un coin de poussée"),
    (
        "so zählen die veränderlichen Lasten im Erdbeben: Fahrzeuge unter 3.5 t 0.6, von 3.5 bis "
        "16 t 0.3; Lager 0.8; Wohnen und Büro 0.3"):
        (
            "ainsi comptent [Last:les] variables en cas [Erdbeben:de] : véhicules de moins de 3.5 "
            "t 0.6, de 3.5 à 16 t 0.3 ; entrepôts 0.8 ; habitation et bureaux 0.3"),
    "je ein Radius von {radius:.2f} m": "un rayon chacun de {radius:.2f} m",
    "{mitten}, {je}: {kreise} {kreise:Kreis|Kreise}":
        "{mitten}, {je} : {kreise} {kreise:cercle|cercles}",
    "ohne die veränderlichen Lasten": "sans [Last:les] variables",
    "{satz}, {verfahren} mit F = {F:.2f}.": "{satz}, {verfahren} avec F = {F:.2f}.",
    "Böschung: {name}": "[Böschung:Sg] : {name}",
    "; mit Bemessungswerten nach {v.verfahren.beschriftung} F = {F}":
        " ; avec [Bemessungswert:des] selon {v.verfahren.beschriftung} F = {F}",
    "Am linken Ende": "À l’extrémité gauche",
    "Am rechten Ende": "À l’extrémité droite",
    "Ausgeschlossene Gleitkreise": "Cercles de [Gleiten:sg] exclus",
    "Beiwert der Ersatzkraft des Erdbebens": "Coefficient de [Ersatzkraft:le] sismique",
    "Beiwert der waagrechten Ersatzkraft A = k_h · G_k":
        "Coefficient de [Ersatzkraft:le] horizontale A = k_h · G_k",
    "Bemessungskriterium des Grenzzustands Typ 3":
        "Critère de [Bemessung:sg] de l’état limite de type 3",
    "Bishop beginnt mit F = {s.schritte[0]:.4f} nach Fellenius":
        "Bishop commence avec F = {s.schritte[0]:.4f} selon Fellenius",
    (
        "Das Erdbeben hebt die Lamelle stärker, als sie auf die Gleitfläche drückt: dort zählt "
        "keine Reibung, N = 0 (mit * markiert) – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Erdbeben:Le] soulève [Lamelle:le] plus qu’elle n’appuie sur [Gleitfläche:le] : là, "
            "aucun frottement ne compte, N = 0 (marqué d’un *) – par défaut, non vérifié dans "
            "[Norm:le]."),
    "Das Gleitpolygon {self.polygon.name}": "Le polygone de [Gleiten:sg] {self.polygon.name}",
    (
        "Das Suchraster {r.name} hat eine einspringende Ecke oder keine Fläche – seine vier Ecken "
        "müssen ein Viereck umschliessen."):
        (
            "La grille de recherche {r.name} a [Ecke:un] rentrant ou aucune surface – ses quatre "
            "[Ecke:pl] doivent délimiter un quadrilatère."),
    "Das Suchraster {r.name} hat {n} Ecken – ein Raster ist ein Viereck.":
        "La grille de recherche {r.name} a {n} [Ecke:pl] – une grille est un quadrilatère.",
    (
        "Das freie Wasser sinkt bis dorthin, das Wasser im Boden folgt nicht so rasch. Der "
        "Porenwasserdruck gilt darum vom Gelände an, wo dieses zwischen den beiden Spiegeln liegt;"
        " tiefer vom abgesenkten Spiegel, höher vom Spiegel vor der Absenkung (nach Vorgabe, nicht"
        " nachgeschlagen). Gerechnet ist nur der Zustand nach der Absenkung."):
        (
            "L’eau libre baisse jusque-là, l’eau dans [Boden:le] ne suit pas aussi vite. La pression "
            "interstitielle s’applique donc à partir du terrain là où celui-ci se trouve entre les"
            " deux niveaux ; plus bas à partir du niveau abaissé, plus haut à partir du niveau "
            "avant l’abaissement (par défaut, non vérifié dans [Norm:le]). Seul l’état après "
            "l’abaissement est calculé."),
    (
        "Den Korrekturfaktor f_0 nach Bild 9.1.16 des Buchs, der abschätzt, was das vereinfachte "
        "Verfahren an Kräften zwischen den Lamellen weglässt, setzt das Werkzeug nicht ein – nach "
        "Vorgabe, nicht nachgeschlagen: er hebt F um einige Prozent, ohne ihn liegt F auf der "
        "sicheren Seite."):
        (
            "L’outil n’applique pas le facteur de correction f_0 selon la fig. 9.1.16 du livre, "
            "qui estime les forces entre [Lamelle:les] que [Verfahren:le] simplifiée néglige – par"
            " défaut, non vérifié dans [Norm:le] : il augmente F de quelques pour cent ; sans lui,"
            " F est du côté de la sécurité."),
    (
        "Den lotrechten Anteil lässt das Werkzeug weg, wie es SIA 267:2013, 7.5.2.1 in der Regel "
        "erlaubt. Der Widerstand zählt wie ohne Erdbeben, mit denselben Partialfaktoren und "
        "demselben γ_R (7.5.3.1)."):
        (
            "L’outil néglige la composante verticale, comme la SIA 267:2013, 7.5.2.1 le permet en "
            "règle générale. [Widerstand:Le] compte comme sans [Erdbeben:sg], avec les mêmes "
            "[Partialfaktor:pl] et le même γ_R (7.5.3.1)."),
    "Der Anker {a.name} hat keine Länge – er braucht einen Kopf und ein Ende.":
        "[Anker:Le] {a.name} n’a pas de longueur – il lui faut une tête et une extrémité.",
    "Der Anker {a.name} hält nichts: {h.grund}.":
        "[Anker:Le] {a.name} ne retient rien : {h.grund}.",
    (
        "Der Anker {a.name}: R_d = min(γ_A · P_0; R_k / γ_M) = min({gamma_P:.1f}; "
        "{R_durch_gamma:.1f}) = {a.R_d:.1f} kN, je Meter R_d / s = {a.je_meter:.1f} kN/m. Die "
        "Gleitfläche kreuzt ihn c = {h.c:.2f} m hinter dem Kopf, {wo}, T = {h.T:.1f} kN/m. Er hält"
        " ΔR_d = {delta_R} kN/m, {wie}."):
        (
            "[Anker:Le] {a.name} : R_d = min(γ_A · P_0 ; R_k / γ_M) = min({gamma_P:.1f} ; "
            "{R_durch_gamma:.1f}) = {a.R_d:.1f} kN, par mètre R_d / s = {a.je_meter:.1f} kN/m. "
            "[Gleitfläche:Le] le croise à c = {h.c:.2f} m derrière la tête, {wo}, T = {h.T:.1f} "
            "kN/m. Il retient ΔR_d = {delta_R} kN/m, {wie}."),
    "Der Geländebruch braucht mindestens einen Gleitkreis, ein Gleitpolygon oder ein Raster.":
        (
            "La stabilité générale nécessite au moins un cercle de [Gleiten:sg], un polygone de "
            "[Gleiten:sg] ou une grille."),
    "Der Gleitkreis {self.kreis.name}": "Le cercle de [Gleiten:sg] {self.kreis.name}",
    "Der Gleitkörper reicht von x = {ein} bis {aus} m und rutscht nach links; {n} Lamellen.":
        (
            "[Gleitkörper:Le] s’étend de x = {ein} à {aus} m et glisse vers la gauche ; {n} "
            "[Lamelle:pl]."),
    "Der Gleitkörper reicht von x = {ein} bis {aus} m und rutscht nach rechts; {n} Lamellen.":
        (
            "[Gleitkörper:Le] s’étend de x = {ein} à {aus} m et glisse vers la droite ; {n} "
            "[Lamelle:pl]."),
    "Der Grundwasserspiegel liegt nicht über der Gleitfläche: z_1 = t = {t} m, z_2 = 0.":
        (
            "[Grundwasserspiegel:Le] ne se trouve pas au-dessus de [Gleitfläche:le] : z_1 = t = "
            "{t} m, z_2 = 0."),
    "Der Grundwasserspiegel {w.name}": "[Grundwasserspiegel:Le] {w.name}",
    "Der Polygonzug geht durch {punkte}, x und y in m.":
        "La ligne polygonale passe par {punkte}, x et y en m.",
    (
        "Der Verankerungskörper des Ankers {a.name} ist mit l_v = {a.l_v:.2f} m länger als der "
        "Anker mit {a.laenge:.2f} m – l_v kürzer wählen oder den Anker länger zeichnen."):
        (
            "Le bulbe de scellement [Anker:du] {a.name}, avec l_v = {a.l_v:.2f} m, est plus long "
            "que [Anker:le] avec {a.laenge:.2f} m – choisir l_v plus court ou dessiner [Anker:le] "
            "plus long."),
    "Die Absenkung {w.name}": "L’abaissement {w.name}",
    "Die Böschung rechnet nicht: {erste.text}": "[Böschung:Le] ne se calcule pas : {erste.text}",
    (
        "Die Last {l.name} hat keine Breite: sie liegt lotrecht auf dem Gelände zwischen den x "
        "ihrer Enden – die Enden nebeneinander zeichnen, nicht übereinander."):
        (
            "[Last:Le] {l.name} n’a pas de largeur : elle agit verticalement sur le terrain entre "
            "les x de ses extrémités – dessiner les extrémités côte à côte, pas l’une au-dessus de"
            " l’autre."),
    "Die Schicht {s.name}": "La couche {s.name}",
    (
        "Die Suche verschob dann mit einem Simplex wie beim Kreis beide Enden längs des Geländes "
        "und die Punkte dazwischen lotrecht, solange der Zug nach unten gewölbt blieb – nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "La recherche a ensuite déplacé, avec un simplexe comme pour le cercle, les deux "
            "extrémités le long du terrain et les points intermédiaires verticalement, tant que la"
            " ligne restait convexe vers le bas – par défaut, non vérifié dans [Norm:le]."),
    (
        "Ein Gleitkörper auf einem Kreis dreht sich um dessen Mittelpunkt; einer auf einem "
        "Polygonzug gleitet, ohne zu drehen, und nach Janbu zählen dort die waagrechten Kräfte. "
        "Jeder hält, solange die Kräfte, die ihn treiben, nicht grösser sind als der "
        "Scherwiderstand längs der Gleitfläche. F sagt, durch wie viel sich die Festigkeit noch "
        "teilen liesse, bis er rutscht; mit den Bemessungswerten der Festigkeit ist R_d = F · E_d "
        "/ γ_R, der Erfüllungsgrad also F / γ_R."):
        (
            "[Gleitkörper:Un] sur un cercle tourne autour de son centre ; celle sur une ligne "
            "polygonale glisse sans tourner, et selon Janbu ce sont alors les forces horizontales "
            "qui comptent. Chacune tient tant que les forces qui la poussent ne sont pas "
            "supérieures à [Widerstand:le] au [Schub:sg] le long de [Gleitfläche:le]. F indique "
            "par combien on pourrait encore diviser [Widerstand:le] avant qu’elle ne glisse ; avec"
            " [Bemessungswert:les] de [Widerstand:le], R_d = F · E_d / γ_R, [Erfüllungsgrad:le] "
            "vaut donc F / γ_R."),
    (
        "Eine Böschung im Schnitt, eben gerechnet: je Meter quer zum Schnitt. Jede Schicht ist "
        "durch die Linie ihrer Oberkante gezeichnet und reicht bis zur nächsten Linie darunter, "
        "die unterste ohne Ende; die oberste Linie ist das Gelände."):
        (
            "[Böschung:Un] en [Schnitt:sg], calculé dans le plan : par mètre perpendiculairement à"
            " [Schnitt:le]. Chaque couche est dessinée par la ligne de sa limite supérieure et "
            "s’étend jusqu’à la ligne suivante en dessous, la plus basse sans fin ; la ligne la "
            "plus haute est le terrain."),
    "Eine Lamelle der unendlich langen Böschung": "[Lamelle:Un] [Böschung:du] infini",
    "Eine Lamelle, Δx = {dx} m breit, ihre Sohle Δl = Δx / cos α = {dl} m lang.":
        "[Lamelle:Un], Δx = {dx} m de large, sa base Δl = Δx / cos α = {dl} m de long.",
    (
        "Eine unendlich lange Böschung: ein Hang, der sich nach beiden Seiten ohne Ende gleich "
        "fortsetzt, eben gerechnet je Meter quer zum Schnitt. Die Gleitfläche liegt parallel zum "
        "Gelände; Tiefen gelten lotrecht. Lasten, Wände und Anker hat er keine, Wasser strömt nur "
        "parallel zum Hang – nach Vorgabe, nicht nachgeschlagen: wo es anders ist, zeichnet man "
        "die Böschung."):
        (
            "[Böschung:Un] infini : un versant qui se prolonge à l’identique sans fin des deux "
            "côtés, calculé dans le plan par mètre perpendiculairement à [Schnitt:le]. "
            "[Gleitfläche:Le] est parallèle au terrain ; les profondeurs se mesurent "
            "verticalement. Il n’a ni [Last:pl], ni [Wand:pl], ni [Anker:pl], et l’eau ne s’écoule"
            " que parallèlement au versant – par défaut, non vérifié dans [Norm:le] : là où il en "
            "va autrement, on dessine [Böschung:le]."),
    "Einwirkung gegen Widerstand": "[Einwirkung:Sg] face à [Widerstand:le]",
    "Erdbeschleunigung, wie beim Eigengewicht":
        "Accélération de la pesanteur, comme pour [Eigengewicht:le]",
    "Erdwiderstand vor einer Wand unter der Gleitfläche, je Meter":
        "[Erdwiderstand:Sg] devant [Wand:un] sous [Gleitfläche:le], par mètre",
    "Es zählt der ungünstigere, {lastfall}; für ihn gelten die Zahlen hier.":
        (
            "C’est le plus défavorable qui compte, {lastfall} ; les valeurs données ici s’y "
            "rapportent."),
    "Gleitkreise von Hand": "Cercles de [Gleiten:sg] saisis à la main",
    "Gleitpolygone von Hand": "Polygones de [Gleiten:sg] saisis à la main",
    (
        "Im Erdbeben trägt die Lamelle waagrecht A, hangabwärts: ihr Gewicht mal k_h. Längs der "
        "Gleitfläche treibt A mit A · cos α, quer mindert es den Druck auf sie um A · sin α. Weil "
        "sich die Kräfte zwischen den Lamellen aufheben, gilt das genau."):
        (
            "Avec [Erdbeben:sg], [Lamelle:le] porte A horizontalement, vers l’aval : son poids "
            "fois k_h. Le long de [Gleitfläche:le], A pousse avec A · cos α ; perpendiculairement,"
            " il réduit la pression sur elle de A · sin α. Comme les forces entre [Lamelle:les] "
            "s’annulent, cela est exact."),
    (
        "Im Erdbeben trägt die Lamelle waagrecht die Ersatzkraft A = k_h · G_k, hangabwärts: ihr "
        "Boden, unter dem Grundwasser gesättigt."):
        (
            "Avec [Erdbeben:sg], [Lamelle:le] porte horizontalement [Ersatzkraft:le] A = k_h · "
            "G_k, vers l’aval : son [Boden:sg], saturé sous [Grundwasser:le]."),
    (
        "Im Erdbeben trägt jede Lamelle waagrecht die Ersatzkraft A = k_h · G_k, in der Richtung, "
        "in die der Gleitkörper rutscht: ihr Boden, unter dem Grundwasser gesättigt, und die "
        "Lasten auf ihr, die veränderlichen ψ_2-fach; das Wasser über dem Gelände schwingt nicht "
        "mit (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "Avec [Erdbeben:sg], chaque [Lamelle:sg] porte horizontalement [Ersatzkraft:le] A = "
            "k_h · G_k, dans la direction où glisse [Gleitkörper:le] : son [Boden:sg], saturé sous "
            "[Grundwasser:le], et [Last:les] qu’elle porte, les variables ψ_2 fois ; l’eau "
            "au-dessus du terrain n’oscille pas avec elle (par défaut, non vérifié dans "
            "[Norm:le])."),
    (
        "Im Raster am ungünstigsten: Mittelpunkt bei x = {x} m, y = {y} m, Radius R = {r:.2f} m, F"
        " = {F}."):
        (
            "Le plus défavorable de la grille : centre en x = {x} m, y = {y} m, rayon R = {r:.2f} "
            "m, F = {F}."),
    (
        "Im Suchraster {name} liegt der ungünstigste Kreis am Rand: {wo}. Ausserhalb kann ein "
        "ungünstigerer liegen – das Raster verschieben oder grösser wählen."):
        (
            "Dans la grille de recherche {name}, le cercle le plus défavorable se trouve au "
            "[Rand:sg] : {wo}. Un cercle plus défavorable peut se trouver à l’extérieur – déplacer"
            " la grille ou l’agrandir."),
    "Im Suchraster {name} zählt keiner der {anzahl} Kreise: {gruende}.":
        "Dans la grille de recherche {name}, aucun des {anzahl} cercles ne compte : {gruende}.",
    "Janbu beginnt mit n_α = 1, F = {s.schritte[0]:.4f},":
        "Janbu commence avec n_α = 1, F = {s.schritte[0]:.4f},",
    (
        "Jeder Gleitkörper, der mit der Hälfte seiner Fläche oder mehr in dem eines "
        "ausgeschlossenen Kreises liegt, fällt aus der Suche."):
        (
            "Toute [Gleitkörper:sg] dont la moitié de la surface ou plus se trouve dans celle d’un"
            " cercle exclu est écartée de la recherche."),
    "Kreise nach {kreise}, Polygone nach {janbu}":
        "Cercles selon {kreise}, polygones selon {janbu}",
    "Lamellen von {name}, {s.verfahren.beschriftung}":
        "[Lamelle:Pl] de {name}, {s.verfahren.beschriftung}",
    "Lasten auf dem Gelände": "[Last:Pl] sur le terrain",
    "Mittelpunkt bei x = {x} m, y = {y} m, Radius R = {r:.2f} m.":
        "Centre en x = {x} m, y = {y} m, rayon R = {r:.2f} m.",
    (
        "Noch keine Schicht – ihre Oberkante mit dem Werkzeug «Schicht» zeichnen, von einem Rand "
        "des Schnitts zum anderen."):
        (
            "Pas encore de couche – dessiner sa limite supérieure avec l’outil « Couche », d’un "
            "[Rand:sg] de [Schnitt:le] à l’autre."),
    "Ohne Grundwasser.": "Sans [Grundwasser:sg].",
    "Ohne Kreis aus dem Suchraster {raster.name} sucht es kein Gleitpolygon.":
        (
            "Sans cercle issu de la grille de recherche {raster.name}, il ne cherche pas de "
            "polygone de [Gleiten:sg]."),
    "Ohne Suche: es gilt der ungünstigste Kreis des Rasters.":
        "Sans recherche : le cercle le plus défavorable de la grille s’applique.",
    "Ohne Wasser: z_1 = t = {t} m, z_2 = 0.": "Sans eau : z_1 = t = {t} m, z_2 = 0.",
    "Rasch abgesenkt auf {spiegel}: {ABSENKUNG}":
        "Abaissé rapidement jusqu’à {spiegel} : {ABSENKUNG}",
    "Scherwiderstand der Lamelle": "[Widerstand:Sg] au [Schub:sg] [Lamelle:du]",
    "Scherwiderstand der Lamellen": "[Widerstand:Sg] au [Schub:sg] [Lamelle:des]",
    "Scherwiderstand längs der Gleitfläche, R aus der Tabelle durch γ_R":
        "[Widerstand:Sg] au [Schub:sg] le long de [Gleitfläche:le], R du tableau divisé par γ_R",
    "Schwedische Methode nach Fellenius": "[Verfahren:Sg] suédoise selon Fellenius",
    "Sicherheit der unendlich langen Böschung": "Sécurité [Böschung:du] infini",
    "Sie rechnete {n} Kreise und fand F = {F}.":
        "Elle a calculé {n} {n:cercle|cercles} et trouvé F = {F}.",
    "Sie rechnete {n} Polygonzüge und fand F = {F}.":
        "Elle a calculé {n} {n:ligne polygonale|lignes polygonales} et trouvé F = {F}.",
    (
        "Unter der Gleitfläche wirkt eine Wand wie ein Dübel, frei drehbar an ihr: S_d ist ihr "
        "leichtester Bruch – sie dreht sich als Ganzes, knickt in einem Gelenk, wo das Moment M_Rd"
        " erreicht, oder verschiebt sich. e_p und e_a nach Rankine, ohne Wandreibung, mit γ_M = "
        "{GAMMA_M:.1f} und η = {ETA:.1f}, aus dem Boden auf der Seite, auf die der Gleitkörper "
        "rutscht; die Tiefen zählen lotrecht ab dem Gelände dort – nach Vorgabe, nicht "
        "nachgeschlagen. Mit langem Fuss und gleichförmigem p_d ist S_d = √(2 · p_d · M_Rd), wie "
        "im Buch. Von Hand eingegeben ist ΔR_d = R_d."):
        (
            "Sous [Gleitfläche:le], [Wand:un] agit comme un goujon, libre de tourner à son "
            "niveau : S_d est sa [Bruch:sg] la plus facile – elle tourne comme un tout, se plie en"
            " [Gelenk:un] là où [Moment:le] atteint M_Rd, ou se déplace. e_p et e_a selon Rankine,"
            " sans frottement d’interface, avec γ_M = {GAMMA_M:.1f} et η = {ETA:.1f}, d’après le "
            "[Boden:sg] du côté vers lequel glisse [Gleitkörper:le] ; les profondeurs se mesurent "
            "verticalement depuis le terrain à cet endroit – par défaut, non vérifié dans "
            "[Norm:le]. Avec un pied long et p_d uniforme, S_d = √(2 · p_d · M_Rd), comme dans le "
            "livre. Saisi à la main, ΔR_d = R_d."),
    (
        "V ist alles, was auf einer Lamelle lastet: das Wasser über dem Gelände, die ständigen "
        "Lasten 1.0-fach und die veränderlichen γ_Q-fach, im Erdbeben ψ_2-fach. Ist ein "
        "Gleitkörper ohne die veränderlichen ungünstiger, zählt dieser Lastfall – alle zusammen "
        "oder keine, nach Vorgabe, nicht nachgeschlagen."):
        (
            "V est tout ce qui pèse sur [Lamelle:un] : l’eau au-dessus du terrain, [Last:les] "
            "permanentes 1.0 fois et les variables γ_Q fois, avec [Erdbeben:sg] ψ_2 fois. Si "
            "[Gleitkörper:un] est plus défavorable sans les variables, c’est ce [Lastfall:sg] qui "
            "compte – toutes ensemble ou aucune, par défaut, non vérifié dans [Norm:le]."),
    (
        "V ist alles, was auf einer Lamelle lastet: das Wasser über dem Gelände, die ständigen "
        "Lasten 1.0-fach und die veränderlichen γ_Q-fach. Ist ein Gleitkörper ohne die "
        "veränderlichen ungünstiger, zählt dieser Lastfall – alle zusammen oder keine, nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "V est tout ce qui pèse sur [Lamelle:un] : l’eau au-dessus du terrain, [Last:les] "
            "permanentes 1.0 fois et les variables γ_Q fois. Si [Gleitkörper:un] est plus "
            "défavorable sans les variables, c’est ce [Lastfall:sg] qui compte – toutes ensemble "
            "ou aucune, par défaut, non vérifié dans [Norm:le]."),
    (
        "Vereinfacht nach Janbu: der Körper gleitet, ohne zu drehen, die Lamellen stützen einander"
        " waagrecht – für Gleitpolygone"):
        (
            "Janbu simplifiée : le corps glisse sans tourner, [Lamelle:les] s’appuient "
            "horizontalement les unes sur les autres – pour les polygones de [Gleiten:sg]"),
    "Vereinfachtes Verfahren nach Bishop": "[Verfahren:Sg] simplifiée selon Bishop",
    "Vereinfachtes Verfahren nach Janbu": "[Verfahren:Sg] simplifiée selon Janbu",
    "Verhaltensbeiwert, wie gewählt": "[Verhaltensbeiwert:Sg], tel que choisi",
    (
        "Vom Kreis aus, den das Suchraster {raster.name} fand, fand die Suche kein Gleitpolygon, "
        "das zählt."):
        (
            "À partir du cercle trouvé par la grille de recherche {raster.name}, la recherche n’a "
            "trouvé aucun polygone de [Gleiten:sg] qui compte."),
    (
        "Vom Kreis aus, den das Suchraster {s.raster.name} fand – nach {v.verfahren.beschriftung} "
        "F = {F} –, beginnt ein Polygonzug durch seine Enden im Gelände und {ECKEN} Punkte auf "
        "seinem Bogen, gleich weit auseinander: {start}."):
        (
            "À partir du cercle trouvé par la grille de recherche {s.raster.name} – selon "
            "{v.verfahren.beschriftung} F = {F} –, une ligne polygonale commence par ses "
            "extrémités au terrain et {ECKEN} points sur son arc, à égale distance : {start}."),
    (
        "Von dort suchte ein Simplex nach Nelder und Mead weiter: vier Kreise, deren ungünstigster"
        " immer wieder durch einen besseren ersetzt wird, bis sie weniger als {fein:.0f} mm "
        "auseinander liegen; danach noch einmal vom besten aus, halb so weit – nach Vorgabe, nicht"
        " nachgeschlagen. So ändern sich Mittelpunkt und Radius gemeinsam."):
        (
            "De là, un simplexe de Nelder et Mead a poursuivi la recherche : quatre cercles, dont "
            "le plus défavorable est remplacé à chaque fois par un meilleur, jusqu’à ce qu’ils "
            "soient à moins de {fein:.0f} mm les uns des autres ; ensuite encore une fois à partir"
            " du meilleur, à mi-distance – par défaut, non vérifié dans [Norm:le]. Ainsi, le "
            "centre et le rayon varient ensemble."),
    "Waagrechte Ersatzkraft einer Lamelle im Erdbeben":
        "[Ersatzkraft:Sg] horizontale d’[Lamelle:un] avec [Erdbeben:sg]",
    "Was Wände und Anker halten": "Ce que retiennent [Wand:les] et [Anker:les]",
    "Was Wände und Anker halten, Summe ihrer ΔR_d":
        "Ce que retiennent [Wand:les] et [Anker:les], somme de leurs ΔR_d",
    "Was den Gleitkörper längs der Gleitfläche treibt":
        "Ce qui pousse [Gleitkörper:le] le long de [Gleitfläche:le]",
    "Was den Gleitkörper waagrecht treibt, nach Janbu":
        "Ce qui pousse [Gleitkörper:le] horizontalement, selon Janbu",
    "Was die Lamelle längs der Gleitfläche treibt, T aus der Tabelle":
        "Ce qui pousse [Lamelle:le] le long de [Gleitfläche:le], T du tableau",
    "Was ein Anker hält, wenn das Tragwerk versagt, ehe er ganz gedehnt ist":
        "Ce que retient [Anker:un] si [Tragwerk:le] cède avant qu’il ne soit entièrement allongé",
    "Was eine Wand hält: der kleinere Widerstand von Boden und Wand":
        "Ce que retient [Wand:un] : la plus petite [Widerstand:sg] [Boden:du] et de [Wand:le]",
    "Wände und Anker wie im Nachweis": "[Wand:Pl] et [Anker:pl] comme dans [Nachweis:le]",
    "auf y = {y} m": "à y = {y} m",
    (
        "c und tan φ sind die Bemessungswerte der Schicht an der Sohle der Lamelle: drainiert c'_k"
        " / γ_c und tan φ'_k / γ_φ, undrainiert s_u,k / γ_cu und φ = 0, dort ohne "
        "Porenwasserdruck. Ohne Wand und Anker ist ΔR_d = 0."):
        (
            "c et tan φ sont [Bemessungswert:les] de la couche à la base de [Lamelle:le] : drainé "
            "c'_k / γ_c et tan φ'_k / γ_φ, non drainé s_u,k / γ_cu et φ = 0, alors sans pression "
            "interstitielle. Sans [Wand:sg] ni [Anker:sg], ΔR_d = 0."),
    "den Lamellen {nummern}": "[Lamelle:les] {nummern}",
    "denn er liegt in einem ausgeschlossenen Gleitkörper":
        "car elle se trouve dans une [Gleitkörper:sg] exclue",
    "denn er reicht nicht t_min = {t_min:.2f} m tief":
        "car elle n’atteint pas la profondeur t_min = {t_min:.2f} m",
    "denn er schneidet keinen Gleitkörper aus": "car elle ne découpe [Gleitkörper:aucun]",
    "die Gleitfläche kreuzt sie nicht": "[Gleitfläche:le] ne la croise pas",
    "die Linie beginnt erst bei x = {ort_linie_x0} m":
        "la ligne ne commence qu’en x = {ort_linie_x0} m",
    "die Linie endet schon bei x = {ort_linie_x1} m":
        "la ligne s’arrête déjà en x = {ort_linie_x1} m",
    "die Linie reicht nur von x = {ort_linie_x0} bis {ort_linie_x1} m":
        "la ligne ne va que de x = {ort_linie_x0} à {ort_linie_x1} m",
    "dreht sich unter der Gleitfläche als Ganzes, um einen Punkt {lage} m unter ihr":
        "tourne comme un tout sous [Gleitfläche:le], autour d’un point situé {lage} m sous elle",
    (
        "endet unter dem Gelände – der Gleitkörper wäre offen: seine Enden müssen auf oder über "
        "dem Gelände liegen"):
        (
            "se termine sous le terrain – [Gleitkörper:le] serait ouverte : ses extrémités doivent"
            " se trouver sur le terrain ou au-dessus"),
    "er liegt ganz im Gleitkörper": "il se trouve entièrement dans [Gleitkörper:le]",
    "er zählt nicht, {suche.grund_start}": "elle ne compte pas, {suche.grund_start}",
    "gegen die Richtung der Bewegung": "dans le sens opposé au mouvement",
    "gesucht": "recherché",
    "hat keinen Punkt – ein Polygonzug braucht zwei":
        "n’a aucun point – une ligne polygonale en demande deux",
    "hat nur einen Punkt – ein Polygonzug braucht zwei":
        "n’a qu’un point – une ligne polygonale en demande deux",
    "hat unter der Gleitfläche keinen Boden vor sich":
        "n’a pas de [Boden:sg] devant elle sous [Gleitfläche:le]",
    "ihre Kraft waagrecht und lotrecht mal tan α":
        "sa force horizontale et sa force verticale fois tan α",
    "im Erdbeben, die Lasten wie im Nachweis":
        "avec [Erdbeben:sg], [Last:les] comme dans [Nachweis:le]",
    "im Verankerungskörper: es zählt der Anteil (L − c) / l_v = {h.anteil:.2f}":
        "dans le bulbe de scellement : c’est la part (L − c) / l_v = {h.anteil:.2f} qui compte",
    "in die Richtung der Bewegung": "dans le sens du mouvement",
    "in einem Riss": "dans [Riss:un]",
    "knickt in einem Gelenk {lage} m unter der Gleitfläche":
        "se plie en [Gelenk:un] situé {lage} m sous [Gleitfläche:le]",
    (
        "läuft bei x = {x} m zurück – senkrecht springen darf es, zurück laufen nicht: der "
        "Gleitkörper läge sonst doppelt über ihm"):
        (
            "revient en arrière en x = {x} m – il peut sauter verticalement, mais pas revenir en "
            "arrière : sinon [Gleitkörper:le] se trouverait deux fois au-dessus de lui"),
    "nach Janbu F = {F}": "selon Janbu F = {F}",
    "reicht über den Rand des Schnitts hinaus": "dépasse [Rand:le] de [Schnitt:le]",
    "sein Kopf liegt nicht am Gleitkörper": "sa tête ne se trouve pas sur [Gleitkörper:le]",
    "sein Mittelpunkt auf einer Seite des Rasters": "son centre sur un côté de la grille",
    "sein Radius der grösste": "son rayon le plus grand",
    "sein Radius der kleinste": "son rayon le plus petit",
    (
        "tritt höher als sein Mittelpunkt aus dem Gelände – der Mittelpunkt muss höher liegen oder"
        " der Radius kleiner sein"):
        (
            "sort du terrain plus haut que son centre – le centre doit être plus haut ou le rayon "
            "plus petit"),
    "verschiebt sich als Ganzes": "se déplace comme un tout",
    "vor dem Verankerungskörper: es zählt die ganze Kraft":
        "devant le bulbe de scellement : c’est toute la force qui compte",
    (
        "z_1 ist der Teil der Lamelle über dem Grundwasserspiegel, z_2 der darunter, zusammen die "
        "Tiefe t der Gleitfläche; ohne Wasser ist z_2 = 0. Das Wasser strömt parallel zum Hang und"
        " drückt mit U auf die Sohle. c und tan φ sind die Bemessungswerte des Bodens: drainiert "
        "c'_k / γ_c und tan φ'_k / γ_φ, undrainiert s_u,k / γ_cu und φ = 0, dort ohne U: totale "
        "Spannungen. Wände und Anker hat der Hang keine: ΔR_d = 0."):
        (
            "z_1 est la partie de [Lamelle:le] au-dessus [Grundwasserspiegel:du], z_2 celle en "
            "dessous, ensemble la profondeur t de [Gleitfläche:le] ; sans eau, z_2 = 0. L’eau "
            "s’écoule parallèlement au versant et presse sur la base avec U. c et tan φ sont "
            "[Bemessungswert:les] [Boden:du] : drainé c'_k / γ_c et tan φ'_k / γ_φ, non drainé s_u,k /"
            " γ_cu et φ = 0, alors sans U : [Spannung:pl] totales. Le versant n’a ni [Wand:pl] ni "
            "[Anker:pl] : ΔR_d = 0."),
    "zwischen y = {von} und {bis} m": "entre y = {von} et {bis} m",
    (
        "{am_ende} steht Wasser {wo}, {hoehe} m hoch über der Gleitfläche, und drückt waagrecht "
        "mit H = {w.H:.1f} kN/m, angreifend auf y = {y} m, {wie}."):
        (
            "{am_ende}, de l’eau se trouve {wo}, sur {hoehe} m de haut au-dessus de "
            "[Gleitfläche:le], et pousse horizontalement avec H = {w.H:.1f} kN/m, appliquée à y = "
            "{y} m, {wie}."),
    "{beginn} und setzt ein, bis sich F um weniger als 0.0001 ändert: {folge}.":
        "{beginn} et substitue jusqu’à ce que F varie de moins de 0.0001 : {folge}.",
    "{d.tiefe:.2f} m unter dem Gelände vor ihr": "{d.tiefe:.2f} m sous le terrain devant elle",
    "{hoehe:.2f} m über dem Gelände vor ihr": "{hoehe:.2f} m au-dessus du terrain devant elle",
    (
        "{kreuzt}, {tief}. Als Dübel bricht sie am leichtesten so: sie {d.art}, S_d = "
        "{d.bruch.H:.1f} kN/m. Mit V_Rd = {w.V_Rd:.1f} kN/m hält sie ΔR_d = min(S_d; V_Rd) = "
        "{h.delta_R:.1f} kN/m."):
        (
            "{kreuzt}, {tief}. En tant que goujon, elle rompt le plus facilement ainsi : elle "
            "{d.art}, S_d = {d.bruch.H:.1f} kN/m. Avec V_Rd = {w.V_Rd:.1f} kN/m, elle retient ΔR_d"
            " = min(S_d ; V_Rd) = {h.delta_R:.1f} kN/m."),
    "{kreuzt}, {tief}. Sie {OHNE_BODEN}: ΔR_d = 0.":
        "{kreuzt}, {tief}. Elle {OHNE_BODEN} : ΔR_d = 0.",
    "{kreuzt}. Ihr Widerstand ist von Hand eingegeben: ΔR_d = R_d = {w.R_d:.1f} kN/m.":
        "{kreuzt}. Sa [Widerstand:sg] est saisie à la main : ΔR_d = R_d = {w.R_d:.1f} kN/m.",
    "{n} liegen zur Hälfte oder mehr in einem ausgeschlossenen":
        "{n} se {n:trouve|trouvent} pour moitié ou plus dans un cercle exclu",
    "{n} reichen weniger tief als t_min = {t_min:.2f} m":
        "{n} {n:atteint|atteignent} une profondeur inférieure à t_min = {t_min:.2f} m",
    "{n} schneiden keinen Gleitkörper": "{n} ne {n:découpe|découpent} [Gleitkörper:aucun]",
    "{titel}, dazu H des Wassers an den Enden, gegen die Bewegung negativ":
        "{titel}, plus H de l’eau aux extrémités, négatif contre le mouvement",
    "{titel}, dazu H · a / R des Wassers an den Enden":
        "{titel}, plus H · a / R de l’eau aux extrémités",
    "{verfahren}, Festigkeit mit Bemessungswerten":
        "{verfahren}, [Widerstand:sg] avec [Bemessungswert:des]",
    "{verfahren}, Festigkeit mit Bemessungswerten, auch im Erdbeben":
        "{verfahren}, [Widerstand:sg] avec [Bemessungswert:des], aussi avec [Erdbeben:sg]",
    "{wer} {grund}.": "{wer} {grund}.",
    "Über dem Grundwasserspiegel z_1 = t_w = {z_1} m, darunter z_2 = t − t_w = {z_2} m.":
        (
            "Au-dessus [Grundwasserspiegel:du] z_1 = t_w = {z_1} m, en dessous z_2 = t − t_w = "
            "{z_2} m."),
    "über dem Gelände": "au-dessus du terrain",
    (
        "Der Boden über der Gleitfläche gleitet parallel zum Hang. Weil sich dieser ohne Ende "
        "gleich fortsetzt, drücken die Nachbarn von beiden Seiten gleich auf jede Lamelle, und "
        "ihre Kräfte heben sich auf: eine Lamelle genügt, und jedes Verfahren gäbe dasselbe. Sie "
        "hält, solange ihr Scherwiderstand längs der Gleitfläche nicht kleiner ist als die Kraft, "
        "die sie hangabwärts treibt. F sagt, durch wie viel sich die Festigkeit noch teilen "
        "liesse, bis sie rutscht; mit den Bemessungswerten der Festigkeit ist R_d = F · E_d / γ_R,"
        " der Erfüllungsgrad also F / γ_R."):
        (
            "[Boden:Le] au-dessus de [Gleitfläche:le] glisse parallèlement au versant. Comme celui-ci "
            "se prolonge à l’identique sans fin, les voisins pressent également des deux côtés sur"
            " chaque [Lamelle:sg], et leurs forces s’annulent : une seule [Lamelle:sg] suffit, et "
            "chaque [Verfahren:sg] donnerait la même chose. Elle tient tant que sa [Widerstand:sg]"
            " au [Schub:sg] le long de [Gleitfläche:le] n’est pas inférieure à la force qui la "
            "pousse vers l’aval. F indique par combien on pourrait encore diviser [Widerstand:le] "
            "avant qu’elle ne glisse ; avec [Bemessungswert:les] de [Widerstand:le], R_d = F · E_d"
            " / γ_R, [Erfüllungsgrad:le] vaut donc F / γ_R."),
    "Hebelarm um den Mittelpunkt a = {a} m": "[Hebelarm:Sg] autour du centre a = {a} m",
    (
        "Im Erdbeben rechnet jeder Gleitkörper zusätzlich so: jede Lamelle trägt waagrecht A, in "
        "der Richtung, in die er rutscht – k_h · G im Schwerpunkt ihres Bodens, k_h · V_A am "
        "Gelände, V_A die Lasten auf ihr ohne das Wasser über dem Gelände. Beim Kreis zählt ihr "
        "Moment um den Mittelpunkt, A · a_A / R. Bishop und Janbu halten jede Lamelle lotrecht im "
        "Gleichgewicht, dort treibt A nur; nach Fellenius zählt A auch quer zur Gleitfläche."):
        (
            "Avec [Erdbeben:sg], chaque [Gleitkörper:sg] est en outre calculée ainsi : chaque "
            "[Lamelle:sg] porte A horizontalement, dans la direction où elle glisse – k_h · G au "
            "[Schwerpunkt:sg] de son [Boden:sg], k_h · V_A au terrain, V_A étant [Last:les] qu’elle porte"
            " sans l’eau au-dessus du terrain. Pour le cercle, c’est son [Moment:sg] autour du "
            "centre qui compte, A · a_A / R. Bishop et Janbu maintiennent chaque [Lamelle:sg] en "
            "[Gleichgewicht:sg] vertical, où A ne fait que pousser ; selon Fellenius, A compte "
            "aussi perpendiculairement à [Gleitfläche:le]."),
    (
        "Je Meter Böschung zählt R_d / s, s der Abstand der Anker. Kreuzt die Gleitfläche den "
        "Verankerungskörper, zählt die Kraft linear weniger, bis null an seinem Ende "
        "({REFERENZ_VERANKERUNG}). Ein Anker hält, was seine Kraft T am Kopf vom Treiben abzieht: "
        "beim Kreis ihr Moment um den Mittelpunkt durch R, nach Janbu ihre waagrechte Kraft und "
        "ihre lotrechte mal tan α. Die Reibung, die sie quer zur Gleitfläche weckt, zählt nicht – "
        "nach Vorgabe, nicht nachgeschlagen, auf der sicheren Seite."):
        (
            "Par mètre de [Böschung:sg], R_d / s compte, s étant l’espacement [Anker:des]. Si "
            "[Gleitfläche:le] croise le bulbe de scellement, la force compte linéairement moins, "
            "jusqu’à zéro à son extrémité ({REFERENZ_VERANKERUNG}). [Anker:Un] retient ce que sa "
            "force T en tête retranche de la poussée : pour le cercle, son [Moment:sg] autour du "
            "centre divisé par R ; selon Janbu, sa force horizontale et sa force verticale fois "
            "tan α. Le frottement qu’elle mobilise perpendiculairement à [Gleitfläche:le] ne "
            "compte pas – par défaut, non vérifié dans [Norm:le], du côté de la sécurité."),
    "Scherwiderstand längs der Gleitfläche, Summe der Spalte R_i durch γ_R":
        (
            "[Widerstand:Sg] au [Schub:sg] le long de [Gleitfläche:le], somme des R_i divisée par "
            "γ_R"),
    "Treibende Kräfte, waagrecht, Summe der Spalte (G + V) · tan α":
        "Forces motrices, horizontales, somme des (G + V) · tan α",
    "Treibende Scherkräfte, Summe der Spalte (G + V) · sin α":
        "Forces de [Schub:sg] motrices, somme des (G + V) · sin α",
    "Zur Auskunft: mit charakteristischen Werten der Festigkeit F = {F} (im Erdbeben).":
        (
            "À titre d’information : avec [charakteristischer Wert:les] de [Widerstand:le] F = {F}"
            " (avec [Erdbeben:sg])."),
    "Zur Auskunft: mit charakteristischen Werten der Festigkeit F = {F} ({wie}){anderes}.":
        (
            "À titre d’information : avec [charakteristischer Wert:les] de [Widerstand:le] F = {F}"
            " ({wie}){anderes}."),
    "Zur Auskunft: mit charakteristischen Werten der Festigkeit F = {F}.":
        "À titre d’information : avec [charakteristischer Wert:les] de [Widerstand:le] F = {F}.",
    (
        "Zur Auskunft: mit charakteristischen Werten der Festigkeit und der Lasten F = {F} "
        "({wie}){anderes}."):
        (
            "À titre d’information : avec [charakteristischer Wert:les] de [Widerstand:le] et "
            "[Last:des] F = {F} ({wie}){anderes}."),
    "ihr Moment um den Mittelpunkt durch R": "son [Moment:sg] autour du centre divisé par R",
    "schneidet das Gelände an mehr als zwei Stellen – der Gleitkörper zerfiele in Teile":
        (
            "intersecte le terrain en plus de deux endroits – [Gleitkörper:le] se diviserait en "
            "plusieurs parties"),
    "schneidet das Gelände nicht": "n’intersecte pas le terrain",
    "{titel} und der Spalte A": "{titel} et des A",
    "{titel} und der Spalte A · a_A / R": "{titel} et des A · a_A / R",
    "ohne|wasser": "aucune",
    "hangparallel": "parallèle [Böschung:au]",
    "Der Hang": "Le versant",
}
