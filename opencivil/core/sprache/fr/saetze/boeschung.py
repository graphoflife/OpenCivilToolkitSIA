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
    "Der Boden": "Le sol",
    (
        "Der Boden ist gesättigt mit γ_g = {gamma_g:.1f} kN/m³ nicht schwerer als das Wasser mit "
        "γ_w = {gamma_w:.1f} kN/m³ – unter dem Grundwasserspiegel trüge er nichts."):
        (
            "Saturé, avec γ_g = {gamma_g:.1f} kN/m³, le sol n’est pas plus lourd que l’eau avec "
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
    "Grundwasserspiegel {_spiegel_b_grundwasser}.":
        "[Grundwasserspiegel:Sg] {_spiegel_b_grundwasser}.",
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
            "{TEILER_MIN:.1f}, et [Lamelle:le] tirerait en théorie sur [Gleitfläche:le]. Le sol ne"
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
        "Toujours présente, par exemple un remblai : compte 1.0 fois, comme le poids du sol",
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
        "{zahlwort_len_namen} Lastfälle – {liste}. Es zählt der {welcher}, {zaehlt}; für ihn "
        "gelten die Zahlen hier."):
        (
            "{zahlwort_len_namen} [Lastfall:pl] – {liste}. C’est le {welcher} qui compte, "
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
            "[Gleitfläche:sg] parallèle et un sol – une [Lamelle:sg] suffit"),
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
}
