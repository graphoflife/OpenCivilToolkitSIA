# Die Sätze aus opencivil/einwirkungen/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "0.8, wo der Wind den Schnee vom Dach bläst, 1.2, wo er geschützt liegen bleibt ({stelle})":
        (
            "0.8 dove [Wind:il] soffia via [Schnee:il] [Dach:dal], 1.2 dove resta al riparo "
            "({stelle})"),
    "1, gleichmässig": "1, uniforme",
    "2, links verweht": "2, lato sinistro spazzato",
    "2, rechts verweht": "2, lato destro spazzato",
    "Bezugshöhe": "[Meereshöhe:Sg] di riferimento",
    "Breite des Gebäudes längs des Firsts": "Larghezza [Gebäude:del] lungo [First:il]",
    "Charakteristisch, als Linienlast am Rand auskragender Dachteile":
        "Caratteristico, come [Linienlast:sg] [Rand:al] delle parti sporgenti [Dach:del]",
    "Charakteristisch, an der Wand des höheren Baus, samt dem Dreieck":
        "Caratteristico, contro [Wand:il] [Gebäude:del] più alto, triangolo compreso",
    "Charakteristisch, aus der Bezugshöhe h_0":
        "Caratteristico, [Meereshöhe:dal] di riferimento h_0",
    "Charakteristisch, gleichmässig, je m² Grundriss":
        "Caratteristico, uniforme, per m² in [Grundriss:sg]",
    "Dach": "[Dach:Sg]",
    "Dach links": "[Dach:Sg], lato sinistro",
    "Dach rechts": "[Dach:Sg], lato destro",
    "Dachformbeiwert: {seite}": "Coefficiente di forma [Dach:del]: {seite}",
    (
        "Das Dach ist fast waagrecht und in beiden Richtungen länger als {grenze:g} m: Der Beiwert"
        " steigt mit der längeren Seite."):
        (
            "[Dach:Il] è quasi orizzontale e più lungo di {grenze:g} m nelle due direzioni: il "
            "coefficiente aumenta con il lato più lungo."),
    "Das Dach steht für sich": "[Dach:Il] è isolato",
    (
        "Das Dreieck reicht über das Dach hinaus: Am freien Rand bleiben davon noch {rest:.2f} "
        "kN/m²."):
        "Il triangolo va oltre [Dach:il]: [Rand:al] libero ne restano {rest:.2f} kN/m².",
    "Das Gebäude rechnet nicht, obwohl es beim Bauen rechnete.":
        "[Gebäude:Il] non si calcola, anche se si calcolava alla costruzione.",
    "Dem Wind stark ausgesetzt – er bläst Schnee vom Dach: C_e = 0.8":
        "Molto esposto [Wind:al] – soffia via [Schnee:il] [Dach:dal]: C_e = 0.8",
    (
        "Der Zuschlag zur Meereshöhe ist in der Karte abgelesen ({stelle}); das Werkzeug kennt sie"
        " nicht und prüft ihn nicht."):
        (
            "Il supplemento [Meereshöhe:al] è letto sulla carta ({stelle}); lo strumento non la "
            "conosce e non lo controlla."),
    (
        "Die Bezugshöhe h_0 = {h_0:g} m liegt nicht über null – Meereshöhe und Zuschlag passen "
        "nicht zusammen."):
        (
            "[Meereshöhe:Il] di riferimento h_0 = {h_0:g} m non è maggiore di zero – "
            "[Meereshöhe:sg] e supplemento non vanno insieme."),
    (
        "Die Schneelast wirkt lotrecht und gilt je m² Grundriss, nicht je m² Dachfläche "
        "({stelle}). Alle Werte sind charakteristisch, ohne Lastbeiwert."):
        (
            "[Schneelast:Il] agisce verticalmente e vale per m² in [Grundriss:sg], non per m² di "
            "superficie [Dach:del] ({stelle}). Tutti i valori sono caratteristici, senza fattore "
            "di [Last:sg]."),
    "Ein Pultdach zählt wie eine Seite eines Satteldachs ({stelle}).":
        "[Pultdach:Un] conta come un lato di [Satteldach:un] ({stelle}).",
    "Eine Seite, geneigt quer zu b": "Un solo lato, in pendenza perpendicolarmente a b",
    "Expositionsbeiwert, Lage zum Wind {lage}":
        "Coefficiente di esposizione, posizione {lage} rispetto [Wind:al]",
    "Flachdach": "[Flachdach:Sg]",
    "Für den Schnee als Begleiteinwirkung und den seltenen Wert":
        "Per [Schnee:il] come [Einwirkung:sg] concomitante e per il valore raro",
    "Für den häufigen Wert": "Per il valore frequente",
    "Für den quasi-ständigen Wert": "Per il valore quasi permanente",
    "Gegen die Waagrechte": "Rispetto all’orizzontale",
    "Grosse Dächer": "Grandi [Dach:pl]",
    (
        "Höhe des Standorts über Meer; über {grenze:g} m gelten die Schneelasten der Norm nicht "
        "({stelle})"):
        (
            "[Meereshöhe:Sg] del sito sul livello del mare; sopra {grenze:g} m [Schneelast:i] "
            "[Norm:del] non valgono ({stelle})"),
    "Höhensprung": "Salto di quota",
    "Höhenunterschied": "Differenza di altezza",
    "Höhenunterschied zum höheren Bau": "Differenza di altezza con [Gebäude:il] più alto",
    "Im Allgemeinen 1.0; kleiner nur, wo viel Wärme durch das Dach den Schnee schmilzt":
        (
            "In generale 1.0; minore solo dove molto calore attraverso [Dach:il] scioglie "
            "[Schnee:il]"),
    (
        "Ist ein fast waagrechtes Dach in beiden Richtungen länger als {ab:g} m, steigt μ₁ von 0.8"
        " auf 1.0 ({stelle})"):
        (
            "Se [Dach:un] quasi orizzontale supera {ab:g} m nelle due direzioni, μ₁ sale da 0.8 a "
            "1.0 ({stelle})"),
    "Lastmodell": "Schema di [Last:sg]",
    "Lastmodelle, q in kN/m²": "Schemi di [Last:sg], q in kN/m²",
    (
        "Links steht ein höherer Bau: An seiner Wand liegt doppelt so viel Schnee, und der "
        "Überschuss nimmt geradlinig bis null ab."):
        (
            "A sinistra c’è [Gebäude:un] più alto: contro la sua [Wand:sg] si deposita il doppio "
            "[Schnee:del], e l’eccedenza diminuisce linearmente fino a zero."),
    "Links steht ein höherer Bau: der Schnee gleitet oder weht von ihm herunter":
        "A sinistra c’è [Gebäude:un] più alto: [Schnee:il] ne scivola o ne è soffiata giù",
    "Länge des Dreiecks": "Lunghezza del triangolo",
    "Länge des Dreiecks am Höhensprung": "Lunghezza del triangolo al salto di quota",
    "Längs des Firsts, im Schnitt nach hinten": "Lungo [First:il], verso il fondo [Schnitt:nel]",
    "Meereshöhe": "[Meereshöhe:Sg]",
    "Meereshöhe des Standorts": "[Meereshöhe:Sg] del sito",
    "Neigung der linken Dachseite": "Pendenza del lato sinistro [Dach:del]",
    "Neigung der rechten Dachseite": "Pendenza del lato destro [Dach:del]",
    "Neigung des Pultdachs": "Pendenza [Pultdach:del]",
    "Neigung links": "Pendenza a sinistra",
    "Neigung rechts": "Pendenza a destra",
    (
        "Nicht dabei sind die Lastbilder aneinandergereihter Satteldächer und gewölbter Dächer "
        "({stelle})."):
        (
            "Non sono compresi gli schemi di [Last:sg] dei [Satteldach:pl] affiancati e dei "
            "[Dach:pl] curvi ({stelle})."),
    "Nichts hält den Schnee: μ₁ nimmt von 30° an ab, von 60° an liegt keiner mehr":
        "Nulla trattiene [Schnee:il]: μ₁ diminuisce da 30°, e da 60° non ne resta più",
    "Normale Windexposition: C_e = 1.0": "Esposizione normale [Wind:al]: C_e = 1.0",
    "Ohne Neigung": "Senza pendenza",
    "Pultdach": "[Pultdach:Sg]",
    "Quer zum First, im Schnitt von links nach rechts":
        "Perpendicolarmente [First:al], da sinistra a destra [Schnitt:nel]",
    "Raumlast des Schnees": "[Raumlast:Sg] [Schnee:del]",
    "Reduktionsbeiwert, häufig": "Coefficiente di riduzione, frequente",
    "Reduktionsbeiwert, quasi-ständig": "Coefficiente di riduzione, quasi permanente",
    "Reduktionsbeiwert, selten": "Coefficiente di riduzione, raro",
    "Reduktionsbeiwerte": "Coefficienti di riduzione",
    "Satteldach": "[Satteldach:Sg]",
    "Schnee am Höhensprung": "[Schnee:Sg] al salto di quota",
    "Schnee auf dem Dach": "[Schnee:Sg] [Dach:sul]",
    "Schnee auf dem Gelände": "[Schnee:Sg] sul terreno",
    "Schnee und Wind": "[Schnee:Sg] e [Wind:sg]",
    "Schnee und Wind: {name}": "[Schnee:Sg] e [Wind:sg]: {name}",
    "Schnee: {seite}": "[Schnee:Sg]: {seite}",
    "Schneefang": "[Schneefang:Sg]",
    "Schneefang, Schneestopper oder eine Brüstung am Rand: μ₁ = 0.8 bei jeder Neigung":
        "[Schneefang:Sg], fermaneve o un parapetto [Rand:al]: μ₁ = 0.8 con qualsiasi pendenza",
    "Schneehöhe auf dem Dach": "Altezza [Schnee:del] [Dach:sul]",
    "Schneelast": "[Schneelast:Sg]",
    "Schneelast am Höhensprung": "[Schneelast:Sg] al salto di quota",
    "Schneelast auf dem Gelände": "[Schneelast:Sg] sul terreno",
    "Schneelast auf waagrechtem Gelände": "[Schneelast:Sg] su terreno orizzontale",
    "Schneelast: {seite}": "[Schneelast:Sg]: {seite}",
    "Schneeüberhang": "Sporgenza [Schnee:del]",
    "Schneeüberhang am Dachrand": "Sporgenza [Schnee:del] [Rand:al] [Dach:del]",
    "So weit vom höheren Bau weg liegt mehr Schnee":
        "Fino a questa distanza [Gebäude:dal] più alto c’è più [Schnee:sg]",
    "Thermischer Beiwert": "Coefficiente termico",
    "Tiefe": "Profondità",
    "Tiefe des Gebäudes quer zum First": "Profondità [Gebäude:del] perpendicolarmente [First:al]",
    "Von diesem Dach bis zum Dachrand des höheren Baus":
        "Da questo [Dach:sg] fino [Rand:al] [Dach:del] [Gebäude:del] più alto",
    "Vor dem Wind geschützt – der Schnee bleibt liegen: C_e = 1.2":
        "Al riparo [Wind:dal] – [Schnee:il] resta: C_e = 1.2",
    (
        "Wird der Schnee gehalten, auch von einer Brüstung, gilt μ₁ = 0.8 bei jeder Neigung "
        "({stelle})"):
        (
            "Se [Schnee:il] è trattenuta, anche da un parapetto, μ₁ = 0.8 vale con qualsiasi "
            "pendenza ({stelle})"),
    "Zuschlag": "Supplemento",
    "Zuschlag zur Meereshöhe": "Supplemento [Meereshöhe:al]",
    "Zwei Seiten, je mit ihrer Neigung, der First längs b":
        "Due lati, ciascuno con la sua pendenza, [First:il] lungo b",
    (
        "aus der Karte der Norm ablesen ({stelle}): In schneereichen Gegenden zählt der Ort höher,"
        " als er liegt, in schneearmen tiefer"):
        (
            "da leggere sulla carta [Norm:del] ({stelle}): nelle regioni molto nevose il sito "
            "conta più in alto di quanto si trovi, in quelle poco nevose più in basso"),
    "ausgesetzt|windlage": "esposta",
    (
        "gegen die Waagrechte: bis {voll:g}° liegt der Schnee ganz, von {null:g}° an gleitet er ab"
        " ({stelle})"):
        (
            "rispetto all’orizzontale: fino a {voll:g}° tutta [Schnee:il] resta, da {null:g}° "
            "scivola via ({stelle})"),
    "geschützt|windlage": "riparata",
    "gleitet ab": "scivola via",
    (
        "kleiner als 1.0 nur, wo viel Wärme durch das Dach geht, etwa bei Glas über geheizten "
        "Räumen – auch wenn die Heizung ausfällt ({stelle})"):
        (
            "minore di 1.0 solo dove molto calore attraversa [Dach:il], ad esempio con vetro sopra"
            " locali riscaldati – anche se il riscaldamento si guasta ({stelle})"),
    "längs des Firsts; bei einem Flachdach eine der beiden Seiten":
        "lungo [First:il]; per [Flachdach:un] uno dei due lati",
    "mit|hoehensprung": "con",
    "normal|windlage": "normale",
    "ohne|hoehensprung": "senza",
    "quer zum First – so liegt der Schnitt im Bild":
        "perpendicolarmente [First:al] – così [Schnitt:il] appare nell’immagine",
    "vom Dach bis zum Dachrand des höheren Baus; das Dreieck reicht doppelt so weit ({stelle})":
        (
            "[Dach:dal] fino [Rand:al] di quello [Gebäude:del] più alto; il triangolo si estende "
            "il doppio ({stelle})"),
    "wird gehalten": "è trattenuta",
    "{titel}, der Schnee wird gehalten": "{titel}, [Schnee:il] è trattenuta",
    (
        "Über {grenze:g} m Meereshöhe gelten die Schneelasten der Norm nicht – dort braucht es "
        "eine eigene Untersuchung des Orts ({stelle})."):
        (
            "Sopra {grenze:g} m di [Meereshöhe:sg] [Schneelast:i] [Norm:del] non valgono – lì "
            "serve uno studio specifico del sito ({stelle})."),
    (
        "Über {grenze:g} m Meereshöhe hängt an auskragenden Dachteilen Schnee über den Rand, halb "
        "so hoch und halb so breit, wie er auf dem Dach hoch liegt."):
        (
            "Sopra {grenze:g} m di [Meereshöhe:sg], [Schnee:il] sporge oltre [Rand:il] delle parti"
            " aggettanti [Dach:del], alta la metà e larga la metà della sua altezza [Dach:sul]."),
}
