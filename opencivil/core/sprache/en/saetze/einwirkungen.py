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
}
