# Die Sätze aus opencivil/einwirkungen/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "0.8, wo der Wind den Schnee vom Dach bläst, 1.2, wo er geschützt liegen bleibt ({stelle})":
        (
            "0.8 where the [Wind:sg] blows [Schnee:sg] off the [Dach:sg], 1.2 where it stays lying"
            " in a sheltered place ({stelle})"),
    "1, gleichmässig": "1, uniform",
    "2, links verweht": "2, left side blown off",
    "2, rechts verweht": "2, right side blown off",
    "Bezugshöhe": "Reference [Meereshöhe:sg]",
    "Breite des Gebäudes längs des Firsts": "Width of the [Gebäude:sg] along the [First:sg]",
    "Charakteristisch, als Linienlast am Rand auskragender Dachteile":
        "Characteristic, as [Linienlast:a] at the [Rand:sg] of projecting [Dach:sg] parts",
    "Charakteristisch, an der Wand des höheren Baus, samt dem Dreieck":
        "Characteristic, at the [Wand:sg] of the taller [Gebäude:sg], including the triangle",
    "Charakteristisch, aus der Bezugshöhe h_0":
        "Characteristic, from the reference [Meereshöhe:sg] h_0",
    "Charakteristisch, gleichmässig, je m² Grundriss":
        "Characteristic, uniform, per m² of [Grundriss:sg]",
    "Dach": "[Dach:Sg]",
    "Dach links": "[Dach:Sg], left",
    "Dach rechts": "[Dach:Sg], right",
    "Dachformbeiwert: {seite}": "[Dach:Sg] shape coefficient: {seite}",
    (
        "Das Dach ist fast waagrecht und in beiden Richtungen länger als {grenze:g} m: Der Beiwert"
        " steigt mit der längeren Seite."):
        (
            "The [Dach:sg] is almost horizontal and longer than {grenze:g} m in both directions: "
            "the coefficient increases with the longer side."),
    "Das Dach steht für sich": "The [Dach:sg] stands on its own",
    (
        "Das Dreieck reicht über das Dach hinaus: Am freien Rand bleiben davon noch {rest:.2f} "
        "kN/m²."):
        (
            "The triangle extends beyond the [Dach:sg]: at the free [Rand:sg], {rest:.2f} kN/m² of"
            " it remain."),
    "Das Gebäude rechnet nicht, obwohl es beim Bauen rechnete.":
        "The [Gebäude:sg] does not calculate, although it did when it was built up.",
    "Dem Wind stark ausgesetzt – er bläst Schnee vom Dach: C_e = 0.8":
        "Strongly exposed to the [Wind:sg] – it blows [Schnee:sg] off the [Dach:sg]: C_e = 0.8",
    (
        "Der Zuschlag zur Meereshöhe ist in der Karte abgelesen ({stelle}); das Werkzeug kennt sie"
        " nicht und prüft ihn nicht."):
        (
            "The increment to the [Meereshöhe:sg] is read off the map ({stelle}); the tool does "
            "not know the map and does not check it."),
    (
        "Die Bezugshöhe h_0 = {h_0:g} m liegt nicht über null – Meereshöhe und Zuschlag passen "
        "nicht zusammen."):
        (
            "The reference [Meereshöhe:sg] h_0 = {h_0:g} m is not above zero – [Meereshöhe:sg] and"
            " increment do not match."),
    (
        "Die Schneelast wirkt lotrecht und gilt je m² Grundriss, nicht je m² Dachfläche "
        "({stelle}). Alle Werte sind charakteristisch, ohne Lastbeiwert."):
        (
            "The [Schneelast:sg] acts vertically and applies per m² of [Grundriss:sg], not per m² "
            "of [Dach:sg] surface ({stelle}). All values are characteristic, without a [Last:sg] "
            "factor."),
    "Ein Pultdach zählt wie eine Seite eines Satteldachs ({stelle}).":
        "[Pultdach:A] counts like one side of [Satteldach:a] ({stelle}).",
    "Eine Seite, geneigt quer zu b": "One side, pitched across b",
    "Expositionsbeiwert, Lage zum Wind {lage}": "Exposure coefficient, [Wind:sg] exposure {lage}",
    "Flachdach": "[Flachdach:Sg]",
    "Für den Schnee als Begleiteinwirkung und den seltenen Wert":
        "For [Schnee:sg] as an accompanying [Einwirkung:sg] and for the rare value",
    "Für den häufigen Wert": "For the frequent value",
    "Für den quasi-ständigen Wert": "For the quasi-permanent value",
    "Gegen die Waagrechte": "Against the horizontal",
    "Grosse Dächer": "Large [Dach:pl]",
    (
        "Höhe des Standorts über Meer; über {grenze:g} m gelten die Schneelasten der Norm nicht "
        "({stelle})"):
        (
            "[Meereshöhe:Sg] of the site above sea level; above {grenze:g} m the [Schneelast:pl] "
            "of the [Norm:sg] do not apply ({stelle})"),
    "Höhensprung": "Step in height",
    "Höhenunterschied": "Height difference",
    "Höhenunterschied zum höheren Bau": "Height difference to the taller [Gebäude:sg]",
    "Im Allgemeinen 1.0; kleiner nur, wo viel Wärme durch das Dach den Schnee schmilzt":
        (
            "In general 1.0; smaller only where a lot of heat through the [Dach:sg] melts the "
            "[Schnee:sg]"),
    (
        "Ist ein fast waagrechtes Dach in beiden Richtungen länger als {ab:g} m, steigt μ₁ von 0.8"
        " auf 1.0 ({stelle})"):
        (
            "If an almost horizontal [Dach:sg] is longer than {ab:g} m in both directions, μ₁ "
            "rises from 0.8 to 1.0 ({stelle})"),
    "Lastmodell": "[Last:Sg] model",
    "Lastmodelle, q in kN/m²": "[Last:Sg] models, q in kN/m²",
    (
        "Links steht ein höherer Bau: An seiner Wand liegt doppelt so viel Schnee, und der "
        "Überschuss nimmt geradlinig bis null ab."):
        (
            "A taller [Gebäude:sg] stands on the left: twice as much [Schnee:sg] lies at its "
            "[Wand:sg], and the excess decreases linearly to zero."),
    "Links steht ein höherer Bau: der Schnee gleitet oder weht von ihm herunter":
        "A taller [Gebäude:sg] stands on the left: [Schnee:sg] slides or blows down from it",
    "Länge des Dreiecks": "Length of the triangle",
    "Länge des Dreiecks am Höhensprung": "Length of the triangle at the step in height",
    "Längs des Firsts, im Schnitt nach hinten":
        "Along the [First:sg], to the back in the [Schnitt:sg]",
    "Meereshöhe": "[Meereshöhe:Sg]",
    "Meereshöhe des Standorts": "[Meereshöhe:Sg] of the site",
    "Neigung der linken Dachseite": "Pitch of the left [Dach:sg] side",
    "Neigung der rechten Dachseite": "Pitch of the right [Dach:sg] side",
    "Neigung des Pultdachs": "Pitch of the [Pultdach:sg]",
    "Neigung links": "Pitch, left",
    "Neigung rechts": "Pitch, right",
    (
        "Nicht dabei sind die Lastbilder aneinandergereihter Satteldächer und gewölbter Dächer "
        "({stelle})."):
        (
            "Not included are the [Last:sg] patterns of adjoining [Satteldach:pl] and of curved "
            "[Dach:pl] ({stelle})."),
    "Nichts hält den Schnee: μ₁ nimmt von 30° an ab, von 60° an liegt keiner mehr":
        "Nothing holds the [Schnee:sg]: μ₁ decreases from 30° on, and from 60° on none remains",
    "Normale Windexposition: C_e = 1.0": "Normal [Wind:sg] exposure: C_e = 1.0",
    "Ohne Neigung": "Without pitch",
    "Pultdach": "[Pultdach:Sg]",
    "Quer zum First, im Schnitt von links nach rechts":
        "Across the [First:sg], from left to right in the [Schnitt:sg]",
    "Raumlast des Schnees": "[Raumlast:Sg] of the [Schnee:sg]",
    "Reduktionsbeiwert, häufig": "Reduction factor, frequent",
    "Reduktionsbeiwert, quasi-ständig": "Reduction factor, quasi-permanent",
    "Reduktionsbeiwert, selten": "Reduction factor, rare",
    "Reduktionsbeiwerte": "Reduction factors",
    "Satteldach": "[Satteldach:Sg]",
    "Schnee am Höhensprung": "[Schnee:Sg] at the step in height",
    "Schnee auf dem Dach": "[Schnee:Sg] on the [Dach:sg]",
    "Schnee auf dem Gelände": "[Schnee:Sg] on the terrain",
    "Schnee und Wind": "[Schnee:Sg] and [Wind:sg]",
    "Schnee und Wind: {name}": "[Schnee:Sg] and [Wind:sg]: {name}",
    "Schnee: {seite}": "[Schnee:Sg]: {seite}",
    "Schneefang": "[Schneefang:Sg]",
    "Schneefang, Schneestopper oder eine Brüstung am Rand: μ₁ = 0.8 bei jeder Neigung":
        "[Schneefang:Sg], stoppers or a parapet at the [Rand:sg]: μ₁ = 0.8 at any pitch",
    "Schneehöhe auf dem Dach": "Depth of [Schnee:sg] on the [Dach:sg]",
    "Schneelast": "[Schneelast:Sg]",
    "Schneelast am Höhensprung": "[Schneelast:Sg] at the step in height",
    "Schneelast auf dem Gelände": "[Schneelast:Sg] on the terrain",
    "Schneelast auf waagrechtem Gelände": "[Schneelast:Sg] on horizontal terrain",
    "Schneelast: {seite}": "[Schneelast:Sg]: {seite}",
    "Schneeüberhang": "[Schnee:Sg] overhang",
    "Schneeüberhang am Dachrand": "[Schnee:Sg] overhang at the eaves",
    "So weit vom höheren Bau weg liegt mehr Schnee":
        "As far away from the taller [Gebäude:sg] as this, more [Schnee:sg] lies",
    "Thermischer Beiwert": "Thermal coefficient",
    "Tiefe": "Depth",
    "Tiefe des Gebäudes quer zum First": "Depth of the [Gebäude:sg] across the [First:sg]",
    "Von diesem Dach bis zum Dachrand des höheren Baus":
        "From this [Dach:sg] to the eaves of the taller [Gebäude:sg]",
    "Vor dem Wind geschützt – der Schnee bleibt liegen: C_e = 1.2":
        "Sheltered from the [Wind:sg] – the [Schnee:sg] stays: C_e = 1.2",
    (
        "Wird der Schnee gehalten, auch von einer Brüstung, gilt μ₁ = 0.8 bei jeder Neigung "
        "({stelle})"):
        "If the [Schnee:sg] is held, by a parapet too, μ₁ = 0.8 applies at any pitch ({stelle})",
    "Zuschlag": "Increment",
    "Zuschlag zur Meereshöhe": "Increment to the [Meereshöhe:sg]",
    "Zwei Seiten, je mit ihrer Neigung, der First längs b":
        "Two sides, each with its own pitch, the [First:sg] along b",
    (
        "aus der Karte der Norm ablesen ({stelle}): In schneereichen Gegenden zählt der Ort höher,"
        " als er liegt, in schneearmen tiefer"):
        (
            "read it off the map of the [Norm:sg] ({stelle}): in areas with much [Schnee:sg] the "
            "site counts as higher than it lies, in areas with little as lower"),
    "ausgesetzt|windlage": "exposed",
    (
        "gegen die Waagrechte: bis {voll:g}° liegt der Schnee ganz, von {null:g}° an gleitet er ab"
        " ({stelle})"):
        (
            "against the horizontal: up to {voll:g}° all the [Schnee:sg] stays, from {null:g}° on "
            "it slides off ({stelle})"),
    "geschützt|windlage": "sheltered",
    "gleitet ab": "slides off",
    (
        "kleiner als 1.0 nur, wo viel Wärme durch das Dach geht, etwa bei Glas über geheizten "
        "Räumen – auch wenn die Heizung ausfällt ({stelle})"):
        (
            "smaller than 1.0 only where a lot of heat passes through the [Dach:sg], such as with "
            "glass over heated rooms – even if the heating fails ({stelle})"),
    "längs des Firsts; bei einem Flachdach eine der beiden Seiten":
        "along the [First:sg]; for [Flachdach:a] one of the two sides",
    "mit|hoehensprung": "with",
    "normal|windlage": "normal",
    "ohne|hoehensprung": "without",
    "quer zum First – so liegt der Schnitt im Bild":
        "across the [First:sg] – this is how the [Schnitt:sg] lies in the picture",
    "vom Dach bis zum Dachrand des höheren Baus; das Dreieck reicht doppelt so weit ({stelle})":
        (
            "from the [Dach:sg] to the eaves of the taller [Gebäude:sg]; the triangle extends "
            "twice as far ({stelle})"),
    "wird gehalten": "is held",
    "{titel}, der Schnee wird gehalten": "{titel}, the [Schnee:sg] is held",
    (
        "Über {grenze:g} m Meereshöhe gelten die Schneelasten der Norm nicht – dort braucht es "
        "eine eigene Untersuchung des Orts ({stelle})."):
        (
            "Above {grenze:g} m [Meereshöhe:sg] the [Schneelast:pl] of the [Norm:sg] do not apply "
            "– a separate study of the site is needed there ({stelle})."),
    (
        "Über {grenze:g} m Meereshöhe hängt an auskragenden Dachteilen Schnee über den Rand, halb "
        "so hoch und halb so breit, wie er auf dem Dach hoch liegt."):
        (
            "Above {grenze:g} m [Meereshöhe:sg], [Schnee:sg] hangs over the [Rand:sg] of "
            "projecting [Dach:sg] parts, half as high and half as wide as its depth on the "
            "[Dach:sg]."),
    (
        "1.0 bis {bis:g} m Höhe, und mit Wänden oder Rahmen bis {hoch:g} m, solange das Gebäude "
        "nicht höher ist als viermal seine Länge ({stelle})"):
        (
            "1.0 up to a height of {bis:g} m, and with [Wand:pl] or [Rahmen:pl] up to {hoch:g} m, "
            "as long as the [Gebäude:sg] is no taller than four times its length ({stelle})"),
    "Am Ufer eines Sees": "On the shore of a lake",
    (
        "An den Rändern m, n und o ist der Druck örtlich höher; diese Streifen sind b/10 und d/10 "
        "breit, wo sie liegen, zeigt die Figur zur Tabelle {nummer}. Ihre Kräfte zählen nicht zu "
        "denen der grossen Flächen dazu. Für Ziegel, Scheiben und ihre Befestigung gilt an "
        "ungünstigen Stellen der Beiwert −2.0 ({stelle})."):
        (
            "At the strips m, n and o the pressure is locally higher; these strips are b/10 and "
            "d/10 wide, and the figure for table {nummer} shows where they lie. Their forces are "
            "not added to those of the large areas. For tiles, panes and their fixings, the "
            "coefficient −2.0 applies at unfavourable points ({stelle})."),
    "Aus der Karte der Norm oder aus einer Untersuchung des Orts":
        "From the map in the [Norm:sg] or from a study of the site",
    "Aussen weniger innen, in kN/m²: was die Fläche trägt":
        "Outside minus inside, in kN/m²: what the area carries",
    "Bezugsfläche b · d": "Reference area b · d",
    "Bezugsfläche b · h": "Reference area b · h",
    "Bezugsfläche: der Giebel": "Reference area: the [Giebel:sg]",
    "Charakteristisch, auf das ganze Dach: Negativ hebt der Wind es ab":
        "Characteristic, on the whole [Dach:sg]: if negative, the [Wind:sg] lifts it",
    "Charakteristisch, auf das ganze Gebäude, nach rechts positiv":
        "Characteristic, on the whole [Gebäude:sg], positive to the right",
    "Charakteristisch, auf das ganze Gebäude, nach vorn positiv":
        "Characteristic, on the whole [Gebäude:sg], positive to the front",
    "Charakteristisch, über die ganze Höhe gleich": "Characteristic, the same over the full height",
    "Dach links hinten": "[Dach:Sg], left rear",
    "Dach links vorn": "[Dach:Sg], left front",
    "Dach rechts hinten": "[Dach:Sg], right rear",
    "Dach rechts vorn": "[Dach:Sg], right front",
    "Dachrand m": "[Dach:Sg] strip m",
    "Dachrand n": "[Dach:Sg] strip n",
    "Wandrand o": "[Wand:Sg] strip o",
    (
        "Das Gebäude hat h : b : d = {h:.2f} : {b:.2f} : 1. Es gelten die Beiwerte der Tabelle "
        "{nummer} für {form} ({stelle}); zwischen den Tabellen wird nicht gerechnet."):
        (
            "The [Gebäude:sg] has h : b : d = {h:.2f} : {b:.2f} : 1. The coefficients of table "
            "{nummer} for {form} apply ({stelle}); there is no interpolation between the tables."),
    (
        "Der Referenzwert des Staudrucks ist in der Karte abgelesen ({stelle}); das Werkzeug kennt"
        " sie nicht und prüft ihn nicht."):
        (
            "The reference value of the [Staudruck:sg] is read from the map ({stelle}); the tool "
            "does not know the map and does not check the value."),
    "Der Wind von rechts ist der gespiegelte von links.":
        "The [Wind:sg] from the right is the mirror image of that from the left.",
    (
        "Die Form passt nicht gut zu Tabelle {nummer}: Das Gebäude hat h : b : d = {h_d:.2f} : "
        "{b_d:.2f} : 1, die Tabelle {form}. Die Beiwerte sind darum nur eine Näherung ({stelle})."):
        (
            "The shape does not match table {nummer} well: the [Gebäude:sg] has h : b : d = "
            "{h_d:.2f} : {b_d:.2f} : 1, the table {form}. The coefficients are therefore only "
            "[Näherung:a] ({stelle})."),
    (
        "Die Norm gibt sie nur für bestimmte Formen. Das Werkzeug nimmt die, der das Gebäude am "
        "nächsten kommt; eine andere lässt sich wählen ({stelle})"):
        (
            "The [Norm:sg] gives them only for certain shapes. The tool takes the one closest to "
            "the [Gebäude:sg]; another can be chosen ({stelle})"),
    "Die Tabelle, deren Form dem Gebäude am nächsten kommt":
        "The table whose shape is closest to the [Gebäude:sg]",
    "Druckbeiwerte, Druck positiv, Sog negativ":
        "Pressure coefficients, pressure positive, suction negative",
    (
        "Durch Tore und Fugen drückt der Wind auch innen gegen die Wände, je nachdem, auf welcher "
        "Seite sie liegen"):
        (
            "Through doors and gaps the [Wind:sg] also presses against the [Wand:pl] from inside, "
            "depending on which side they are on"),
    "Dynamischer Faktor": "Dynamic factor",
    "Fläche": "Area",
    (
        "Für ein so hohes und schlankes Gebäude ist c_d nicht ohne Weiteres 1.0 ({stelle}): Der "
        "Wind kann es zum Schwingen bringen. Den Wert nach SIA 261/1 ermitteln und eingeben."):
        (
            "For such a tall and slender [Gebäude:sg], c_d is not simply 1.0 ({stelle}): the "
            "[Wind:sg] can make it vibrate. Determine the value according to SIA 261/1 and enter "
            "it."),
    "Giebel hinten": "[Giebel:Sg], rear",
    "Giebel vorn": "[Giebel:Sg], front",
    "Höhe des Gebäudes bis zum höchsten Punkt":
        "Height of the [Gebäude:sg] up to the highest point",
    "In Ortschaften und im freien Feld": "In villages and towns and in open country",
    "In einer grossen Ebene": "On a large plain",
    "Innen": "Inside",
    "Innen, undicht: {wo}": "Inside, leaky: {wo}",
    "Keine Wand ist deutlich undichter als die anderen":
        "No [Wand:sg] is clearly leakier than the others",
    "Kraftbeiwert": "Force coefficient",
    "Kräfte in kN: quer nach rechts, längs nach vorn, nach unten":
        "Forces in kN: across to the right, along to the front, downwards",
    (
        "Längs einer Achse gilt der Reduktionsfaktor der Wand, die der Wind trifft, schräg der "
        "ungünstigere der beiden; für die Kraft auf das Dach ist er 1.0. Er ist aus dem Diagramm "
        "der Norm abgelesen ({stelle})."):
        (
            "Along [Achse:a], the reduction factor of the [Wand:sg] hit by the [Wind:sg] applies, "
            "at an angle the less favourable of the two; for the force on the [Dach:sg] it is 1.0."
            " It is read from the [Diagramm:sg] in the [Norm:sg] ({stelle})."),
    "Meist 1.0; grösser, wo der Wind ein hohes, schlankes Gebäude zum Schwingen bringt":
        "Usually 1.0; larger where the [Wind:sg] makes a tall, slender [Gebäude:sg] vibrate",
    "Mitten in einem grossen Stadtgebiet": "In the middle of a large urban area",
    (
        "Nicht dabei sind offene Hallen, Vordächer, Sheddächer und Hochhäuser, die Reibung längs "
        "grosser Flächen, Nachbarbauten und ein Steilabfall neben dem Gebäude."):
        (
            "Not included are open halls, canopies, sawtooth [Dach:pl] and high-rises, friction "
            "along large areas, neighbouring [Gebäude:pl] and a steep drop next to the "
            "[Gebäude:sg]."),
    "Nur die Schneelast": "Only the [Schneelast:sg]",
    "Profilbeiwert": "Profile coefficient",
    "Profilbeiwert in der Geländekategorie {gelaende}":
        "Profile coefficient in [Geländekategorie:sg] {gelaende}",
    "Reduktionsbeiwerte des Winds": "Reduction factors of the [Wind:sg]",
    "Reduktionsfaktor": "Reduction factor",
    "Referenzwert des Staudrucks": "Reference value of the [Staudruck:sg]",
    "Selbst eingeben – auf Kämmen, in Übergangszonen und an windigen Hängen":
        "Enter it yourself – on crests, in transition zones and on exposed hillsides",
    (
        "Sie greifen mindestens 5 % der Gebäudelänge neben der Mitte an und verdrehen das Gebäude "
        "({stelle})."):
        (
            "They act at least 5 % of the [Gebäude:sg] length away from the centre and twist the "
            "[Gebäude:sg] ({stelle})."),
    "Staudruck": "[Staudruck:Sg]",
    "Staudruck am höchsten Punkt": "[Staudruck:Sg] at the highest point",
    "Staudruck des Winds": "[Staudruck:Sg] of the [Wind:sg]",
    "Staudruck, Drücke je Fläche und Gesamtkräfte":
        "[Staudruck:Sg], pressures per area and overall forces",
    "Tore oder Öffnungen vor allem im Giebel hinten":
        "Doors or [Öffnung:pl] mainly in the rear [Giebel:sg]",
    "Tore oder Öffnungen vor allem im Giebel vorn":
        "Doors or [Öffnung:pl] mainly in the front [Giebel:sg]",
    "Tore oder Öffnungen vor allem in der Wand links":
        "Doors or [Öffnung:pl] mainly in the left-hand [Wand:sg]",
    "Tore oder Öffnungen vor allem in der Wand rechts":
        "Doors or [Öffnung:pl] mainly in the right-hand [Wand:sg]",
    "Undicht": "Leaky",
    (
        "Unter {z:g} m bleibt der Staudruck in dieser Geländekategorie gleich: Gerechnet wird mit "
        "dieser Höhe."):
        (
            "Below {z:g} m the [Staudruck:sg] stays the same in this [Geländekategorie:sg]: this "
            "height is used."),
    "Wind lotrecht": "[Wind:Sg], vertical",
    "Wind längs": "[Wind:Sg], along",
    "Wind quer": "[Wind:Sg], across",
    "Winddruck auf die Flächen": "[Wind:Sg] pressure on the areas",
    "Winddruck aussen und innen, in kN/m²": "[Wind:Sg] pressure outside and inside, in kN/m²",
    "Windkraft lotrecht": "Vertical [Wind:sg] force",
    "Windkraft längs des Firsts": "[Wind:Sg] force along the [First:sg]",
    "Windkraft quer zum First": "[Wind:Sg] force across the [First:sg]",
    "Windkräfte auf das ganze Gebäude": "[Wind:Sg] forces on the whole [Gebäude:sg]",
    "Windlast": "[Windlast:Sg]",
    "Zum Beispiel: {flaeche}, Wind {richtung}": "For example: {flaeche}, [Wind:sg] {richtung}",
    "anderer|staudruck": "other",
    "die nächste": "the closest",
    "h : b : d = {h} : {b:g} : 1, Flachdach": "h : b : d = {h} : {b:g} : 1, [Flachdach:sg]",
    "h : b : d = {h} : {b:g} : 1, Pultdach {neigung:g}°":
        "h : b : d = {h} : {b:g} : 1, [Pultdach:sg] {neigung:g}°",
    "h : b : d = {h} : {b:g} : 1, Satteldach {links:g}° und {rechts:g}°":
        "h : b : d = {h} : {b:g} : 1, [Satteldach:sg] {links:g}° and {rechts:g}°",
    "h : b : d = {h} : {b:g} : 1, Satteldach {neigung:g}°":
        "h : b : d = {h} : {b:g} : 1, [Satteldach:sg] {neigung:g}°",
    "hinten": "rear",
    "vorn": "front",
    (
        "in der Karte der Norm am Standort ablesen ({stelle}); auf Kämmen und in den "
        "Übergangszonen gilt ein anderer Wert"):
        (
            "read it at the site from the map in the [Norm:sg] ({stelle}); on crests and in the "
            "transition zones another value applies"),
    "mit|wind": "with",
    "ohne|wind": "without",
    "{kraft}, Wind {richtung}": "{kraft}, [Wind:sg] {richtung}",
    "{phi:g}°, schräg von links": "{phi:g}°, obliquely from the left",
    "{phi:g}°, schräg von rechts": "{phi:g}°, obliquely from the right",
    "{phi:g}°, von hinten": "{phi:g}°, from the rear",
    "{phi:g}°, von links": "{phi:g}°, from the left",
    "{phi:g}°, von rechts": "{phi:g}°, from the right",
    "Über {grenze:g} m gilt in der Geländekategorie {gewaehlt} das Profil der Kategorie {gilt}.":
        (
            "Above {grenze:g} m, the velocity profile of category {gilt} applies in "
            "[Geländekategorie:sg] {gewaehlt}."),
    "überall gleich": "the same everywhere",
    (
        "Der Staudruck gilt am höchsten Punkt des Gebäudes und über seine ganze Höhe gleich "
        "({stelle}). Alle Werte sind charakteristisch, ohne Lastbeiwert."):
        (
            "The [Staudruck:sg] is taken at the highest point of the [Gebäude:sg] and is the same "
            "over its full height ({stelle}). All values are characteristic, without a "
            "[Last:sg] factor."),
    (
        "Die Höhe h = {h:g} m reicht nicht bis unter das Dach: Mit seiner Neigung ist es allein "
        "{hoch:.2f} m hoch. h zählt vom Boden bis zum höchsten Punkt."):
        (
            "The height h = {h:g} m does not even reach the eaves: with its pitch, the [Dach:sg] "
            "alone is {hoch:.2f} m high. h is measured from the terrain to the highest point."),
    "Vom Boden bis zum höchsten Punkt des Dachs":
        "From the terrain to the highest point of the [Dach:sg]",
    (
        "je rauher der Boden rundherum, desto schwächer der Wind: Am Seeufer ist der Staudruck "
        "fast doppelt so gross wie mitten in der Stadt ({stelle})"):
        (
            "the rougher the terrain all around, the weaker the [Wind:sg]: on a lake shore the "
            "[Staudruck:sg] is almost twice as large as in the middle of a city ({stelle})"),
    (
        "vom Boden bis zum höchsten Punkt des Dachs, nur für den Wind: Dort gilt der Staudruck, "
        "für das ganze Gebäude ({stelle})"):
        (
            "from the terrain to the highest point of the [Dach:sg], only for the [Wind:sg]: the "
            "[Staudruck:sg] is taken there, for the whole [Gebäude:sg] ({stelle})"),
    "Auf dem Dach von «{gebaeude}» liegt der Schnee nur gleichmässig – dieses Lastbild wählen.":
        (
            "On the [Dach:sg] of “{gebaeude}” the [Schnee:sg] only lies evenly – choose that "
            "pattern."),
    "Aussen weniger innen: der grössere der beiden Werte":
        "Outside minus inside: the larger of the two values",
    "Aussen weniger innen: der kleinere der beiden Werte, meist negativ":
        "Outside minus inside: the smaller of the two values, usually negative",
    "Bei «{gebaeude}» ist die Windlast ausgeschaltet – dort in der Kachel «Wind» einschalten.":
        (
            "For “{gebaeude}” the [Windlast:sg] is switched off – switch it on there in the "
            "“[Wind:Sg]” tile."),
    "Den Wert selbst eingeben": "Enter the value yourself",
    (
        "Der Winddruck eines Gebäudes aus der App «Schnee und Wind»; ändert es sich, ändert sich "
        "die Last mit"):
        (
            "The [Wind:sg] pressure on [Gebäude:a] from the “[Schnee:Sg] and [Wind:sg]” app; if it"
            " changes, the [Last:sg] changes with it"),
    "Die Achse des Stabs, die am ehesten in Richtung des Winddrucks zeigt":
        (
            "The [Achse:sg] of the [Stab:sg] that points most nearly in the direction of the "
            "[Wind:sg] pressure"),
    (
        "Die Schneelast eines Gebäudes aus der App «Schnee und Wind»; ändert es sich, ändert sich "
        "die Last mit"):
        (
            "The [Schneelast:sg] on [Gebäude:a] from the “[Schnee:Sg] and [Wind:sg]” app; if it "
            "changes, the [Last:sg] changes with it"),
    "Einflussbreite [m]": "[Einflussbreite:Sg] [m]",
    "Flächenlast [kN/m²]": "[Flächenlast:Sg] [kN/m²]",
    (
        "Für «{gebaeude}» gilt Tabelle {nummer}, und sie hat keinen Wind unter {phi} – eine andere"
        " Richtung wählen: {richtungen}."):
        (
            "Table {nummer} applies to “{gebaeude}”, and it has no [Wind:sg] at {phi} – choose "
            "another direction: {richtungen}."),
    "Lastmodell 1: Der Schnee liegt überall": "[Last:Sg] model 1: the [Schnee:sg] lies everywhere",
    "Lastmodell 2: links liegt nur die Hälfte":
        "[Last:Sg] model 2: only half of it lies on the left",
    "Lastmodell 2: rechts liegt nur die Hälfte":
        "[Last:Sg] model 2: only half of it lies on the right",
    "Linienlast [kN/m]": "[Linienlast:Sg] [kN/m]",
    "Schnee": "[Schnee:Sg]",
    "Schnee, {bild}: {seite}": "[Schnee:Sg], {bild}: {seite}",
    "Wind {richtung}: {flaeche}, {druck}": "[Wind:Sg] {richtung}: {flaeche}, {druck}",
    "Woher": "Source",
    "grösster Druck": "greatest pressure",
    "grösster Sog": "greatest suction",
    "in y des Stabs": "in y of the [Stab:sg]",
    "in z des Stabs": "in z of the [Stab:sg]",
    "links verweht": "left side blown off",
    "rechts verweht": "right side blown off",
    "{gebaeude} – {last}": "{gebaeude} – {last}",
    "A1: Zimmer, Küchen, Hotel- und Krankenzimmer": "A1: rooms, kitchens, hotel and hospital rooms",
    "A2: Balkone": "A2: balconies",
    "A3: Treppen": "A3: stairs",
    "Autos": "cars",
    "B: Büroflächen": "B: office areas",
    "Balkon": "balcony",
    "Beiwerte je Lastfall ({stelle})": "Factors per [Lastfall:sg] ({stelle})",
    "Büro": "office",
    "C1: Räume mit Tischen und Stühlen, etwa Restaurants":
        "C1: rooms with tables and chairs, e.g. restaurants",
    "C2: Säle mit fester Bestuhlung": "C2: halls with fixed seating",
    "C3: freie Flächen für viele Leute, Sport und Spiel":
        "C3: open areas for crowds, sport and play",
    "D: Läden und Warenhäuser": "D: shops and department stores",
    "Die Nutzlast der Norm für die Nutzung der Fläche, etwa 2 kN/m² in Wohnräumen":
        (
            "The [Nutzlast:sg] of the [Norm:sg] for the use of the area, e.g. 2 kN/m² in living "
            "rooms"),
    "Die Nutzlasten sind charakteristische Werte nach {stelle}.":
        "The [Nutzlast:pl] are [charakteristischer Wert:pl] per {stelle}.",
    (
        "Die ständigen Lasten wirken alle mit {sup:g} oder alle mit {inf:g} ({gamma}). Von den "
        "veränderlichen führt je eine, die übrigen begleiten sie mit ψ₀; eine, die entlastet, "
        "fällt weg. Im Namen steht die führende zuerst. Von Schnee, Wind und Temperatur wirkt "
        "immer nur ein Lastfall."):
        (
            "The permanent [Last:pl] all act with {sup:g} or all with {inf:g} ({gamma}). One of "
            "the variable ones leads at a time, the others accompany it with ψ₀; one that relieves"
            " is left out. The leading one comes first in the name. Of [Schnee:sg], [Wind:sg] and "
            "temperature, only one [Lastfall:sg] ever acts at a time."),
    "Eigengewicht und Auflast: wirken immer, mit 1.35 oder, wo sie entlasten, mit 0.80":
        (
            "[Eigengewicht:Sg] and [Auflast:sg]: always act, with 1.35 or, where they relieve, "
            "with 0.80"),
    "Eine veränderliche Last mit γ und ψ von Hand, etwa Erd- oder Wasserdruck":
        "A variable [Last:sg] with γ and ψ by hand, e.g. [Erddruck:sg] or water pressure",
    "F: Fahrzeuge unter 3.5 t": "F: vehicles below 3.5 t",
    (
        "Für sich allein, ohne die Flächenlast, zu prüfen: eine Einzellast von {Q:g} kN auf 50 × "
        "50 mm."):
        (
            "To be checked on its own, without the [Flächenlast:sg]: [Einzellast:a] of {Q:g} kN on"
            " 50 × 50 mm."),
    "G: Fahrzeuge von 3.5 t bis 16 t": "G: vehicles from 3.5 t to 16 t",
    "GZG häufig: {wirkend}": "SLS frequent: {wirkend}",
    "GZG quasi-ständig: {wirkend}": "SLS quasi-permanent: {wirkend}",
    "GZG selten: {wirkend}": "SLS characteristic: {wirkend}",
    "GZT günstig: {wirkend}": "ULS favourable: {wirkend}",
    "GZT: {wirkend}": "ULS: {wirkend}",
    "Gebrauch (GZG), häufige Lastfälle: wo es im Betrieb stört":
        "[Gebrauchstauglichkeit:Sg] (SLS), frequent [Lastfall:pl]: where it disturbs normal use",
    "Gebrauch (GZG), quasi-ständige Lastfälle: was lange wirkt, etwa für Risse und Kriechen":
        (
            "[Gebrauchstauglichkeit:Sg] (SLS), quasi-permanent [Lastfall:pl]: what acts for a long"
            " time, e.g. for [Riss:pl] and [Kriechen:sg]"),
    "Gebrauch (GZG), seltene Lastfälle: wo ein Schaden bleibt":
        (
            "[Gebrauchstauglichkeit:Sg] (SLS), characteristic (rare) [Lastfall:pl]: where damage "
            "remains"),
    "Gebrauch, {art}": "[Gebrauchstauglichkeit:Sg], {art}",
    (
        "Gleichzeitig wirkt eine Achse mit {Q:g} kN: zwei Einzellasten zu {halb:g} kN im Abstand "
        "von 1.8 m. Diese von Hand dazu eingeben."):
        (
            "At the same time an axle with {Q:g} kN acts: two [Einzellast:pl] of {halb:g} kN each,"
            " 1.8 m apart. Enter these by hand as well."),
    "Grenzzustand der Tragsicherheit (GZT): mit Lastbeiwerten":
        "[Tragsicherheit:Sg] (ULS): with [Last:sg] factors",
    "H: Dächer, die nur für den Unterhalt betreten werden":
        "H: [Dach:pl] accessed only for maintenance",
    "Kategorie A: Wohnräume, Hotelzimmer, Balkone, Treppen":
        "Category A: living rooms, hotel rooms, balconies, stairs",
    "Kategorie B: Büroflächen": "Category B: office areas",
    "Kategorie C: Schulen, Restaurants, Säle, Sportflächen":
        "Category C: schools, restaurants, halls, sports areas",
    "Kategorie D: Läden und Warenhäuser": "Category D: shops and department stores",
    "Kategorie E: Lager, Bibliotheken, Fabriken": "Category E: storage, libraries, factories",
    "Lager|nutzung": "storage",
    "Kategorie F: Fahrzeuge unter 3.5 t, Parkhäuser": "Category F: vehicles below 3.5 t, car parks",
    "Kategorie G: Fahrzeuge von 3.5 t bis 16 t": "Category G: vehicles from 3.5 t to 16 t",
    "Kategorie H: Dächer, die nur für den Unterhalt betreten werden":
        "Category H: [Dach:pl] accessed only for maintenance",
    "Kombinationen aus den Einwirkungen": "Combinations from the [Einwirkung:pl]",
    "Kombinationen: {art}": "Combinations: {art}",
    "Lasten aus Schnee, Wind und Nutzung": "[Last:Pl] from [Schnee:sg], [Wind:sg] and use",
    "Lastwagen": "lorries",
    "Menschen dicht": "crowds",
    "Noch nicht gewählt": "Not chosen yet",
    "Nutzlast {nutzung}: {was}": "[Nutzlast:Sg] {nutzung}: {was}",
    "Personen, Möbel, Lager, Fahrzeuge – die ψ kommen aus der Kategorie":
        "People, furniture, stored goods, vehicles – the ψ come from the category",
    "Temperatur": "temperature",
    "Treppe": "stairs",
    "Verkauf": "shops",
    "Versammlung": "assembly",
    "Von mehreren Lastfällen Temperatur wirkt immer nur einer":
        "Of several temperature [Lastfall:pl], only one ever acts at a time",
    "Von mehreren Lastfällen Wind wirkt immer nur einer":
        "Of several [Wind:sg] [Lastfall:pl], only one ever acts at a time",
    "Wohnen": "housing",
    "Wohnraum": "living room",
    "eigene Beiwerte": "own factors",
    "feste Sitze": "fixed seats",
    "mit Tischen": "with tables",
    "noch offen": "still open",
    "nur ständige Lasten": "permanent [Last:pl] only",
    "quasi-ständig": "quasi-permanent",
    "selten": "characteristic",
    "Die ψ hängen von der Höhe über Meer ab": "The ψ depend on the [Meereshöhe:sg]",
    (
        "Linienlast ist Flächenlast mal Einflussbreite. Schnee und Nutzlast wirken lotrecht je m "
        "Grundriss, Wind quer zum Stab: Druck ist positiv, Sog negativ."):
        (
            "The [Linienlast:sg] is the [Flächenlast:sg] times the [Einflussbreite:sg]. "
            "[Schnee:Sg] and [Nutzlast:sg] act vertically per m on plan, [Wind:sg] across the "
            "[Stab:sg]: pressure is positive, suction negative."),
}
