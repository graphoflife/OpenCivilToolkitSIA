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
    "Am Ufer eines Sees": "In riva a un lago",
    (
        "An den Rändern m, n und o ist der Druck örtlich höher; diese Streifen sind b/10 und d/10 "
        "breit, wo sie liegen, zeigt die Figur zur Tabelle {nummer}. Ihre Kräfte zählen nicht zu "
        "denen der grossen Flächen dazu. Für Ziegel, Scheiben und ihre Befestigung gilt an "
        "ungünstigen Stellen der Beiwert −2.0 ({stelle})."):
        (
            "Sulle strisce m, n e o la pressione è localmente più alta; queste strisce sono larghe"
            " b/10 e d/10, e la figura della tabella {nummer} mostra dove si trovano. Le loro "
            "forze non si sommano a quelle delle grandi superfici. Per tegole, vetri e i loro "
            "fissaggi, nei punti sfavorevoli vale il coefficiente −2.0 ({stelle})."),
    "Aus der Karte der Norm oder aus einer Untersuchung des Orts":
        "Dalla carta [Norm:del] o da uno studio del luogo",
    "Aussen weniger innen, in kN/m²: was die Fläche trägt":
        "Esterno meno interno, in kN/m²: ciò che la superficie sopporta",
    "Bezugsfläche b · d": "Superficie di riferimento b · d",
    "Bezugsfläche b · h": "Superficie di riferimento b · h",
    "Bezugsfläche: der Giebel": "Superficie di riferimento: [Giebel:il]",
    "Charakteristisch, auf das ganze Dach: Negativ hebt der Wind es ab":
        (
            "Caratteristico, sull’insieme [Dach:del]: se negativo, [Wind:il] tende a sollevare "
            "l’insieme"),
    "Charakteristisch, auf das ganze Gebäude, nach rechts positiv":
        "Caratteristico, sull’insieme [Gebäude:del], positivo verso destra",
    "Charakteristisch, auf das ganze Gebäude, nach vorn positiv":
        "Caratteristico, sull’insieme [Gebäude:del], positivo verso il davanti",
    "Charakteristisch, über die ganze Höhe gleich": "Caratteristico, uguale su tutta l’altezza",
    "Dach links hinten": "[Dach:Sg], sinistra, dietro",
    "Dach links vorn": "[Dach:Sg], sinistra, davanti",
    "Dach rechts hinten": "[Dach:Sg], destra, dietro",
    "Dach rechts vorn": "[Dach:Sg], destra, davanti",
    "Dachrand m": "Striscia [Dach:del] m",
    "Dachrand n": "Striscia [Dach:del] n",
    "Wandrand o": "Striscia [Wand:del] o",
    (
        "Das Gebäude hat h : b : d = {h:.2f} : {b:.2f} : 1. Es gelten die Beiwerte der Tabelle "
        "{nummer} für {form} ({stelle}); zwischen den Tabellen wird nicht gerechnet."):
        (
            "[Gebäude:Il] ha h : b : d = {h:.2f} : {b:.2f} : 1. Valgono i coefficienti della "
            "tabella {nummer} per {form} ({stelle}); tra le tabelle non si interpola."),
    (
        "Der Referenzwert des Staudrucks ist in der Karte abgelesen ({stelle}); das Werkzeug kennt"
        " sie nicht und prüft ihn nicht."):
        (
            "Il valore di riferimento [Staudruck:del] è letto sulla carta ({stelle}); lo strumento"
            " non conosce la carta e non controlla il valore."),
    "Der Wind von rechts ist der gespiegelte von links.":
        "[Wind:Il] da destra è l’immagine speculare di quello da sinistra.",
    (
        "Die Form passt nicht gut zu Tabelle {nummer}: Das Gebäude hat h : b : d = {h_d:.2f} : "
        "{b_d:.2f} : 1, die Tabelle {form}. Die Beiwerte sind darum nur eine Näherung ({stelle})."):
        (
            "La forma non corrisponde bene alla tabella {nummer}: [Gebäude:il] ha h : b : d = "
            "{h_d:.2f} : {b_d:.2f} : 1, la tabella {form}. I coefficienti sono quindi solo "
            "[Näherung:un] ({stelle})."),
    (
        "Die Höhe h = {h:g} m reicht nicht bis unter das Dach: Mit seiner Neigung ist es allein "
        "{hoch:.2f} m hoch. h zählt vom Boden bis zum höchsten Punkt."):
        (
            "L’altezza h = {h:g} m non arriva alla base [Dach:del]: con la sua pendenza, [Dach:il]"
            " da solo è alto {hoch:.2f} m. h si misura dal terreno al punto più alto."),
    (
        "Die Norm gibt sie nur für bestimmte Formen. Das Werkzeug nimmt die, der das Gebäude am "
        "nächsten kommt; eine andere lässt sich wählen ({stelle})"):
        (
            "[Norm:Il] li dà solo per certe forme. Lo strumento prende la forma più vicina "
            "[Gebäude:al]; se ne può scegliere un’altra ({stelle})"),
    "Die Tabelle, deren Form dem Gebäude am nächsten kommt":
        "La tabella la cui forma è più vicina [Gebäude:al]",
    "Druckbeiwerte, Druck positiv, Sog negativ":
        "Coefficienti di pressione, pressione positiva, depressione negativa",
    (
        "Durch Tore und Fugen drückt der Wind auch innen gegen die Wände, je nachdem, auf welcher "
        "Seite sie liegen"):
        (
            "Attraverso portoni e fughe [Wind:il] preme anche dall’interno contro [Wand:i], a "
            "seconda del lato in cui si trovano"),
    "Dynamischer Faktor": "Fattore dinamico",
    "Fläche": "Superficie",
    (
        "Für ein so hohes und schlankes Gebäude ist c_d nicht ohne Weiteres 1.0 ({stelle}): Der "
        "Wind kann es zum Schwingen bringen. Den Wert nach SIA 261/1 ermitteln und eingeben."):
        (
            "Per [Gebäude:un] così alto e snello c_d non è senz’altro 1.0 ({stelle}): [Wind:il] "
            "può provocare vibrazioni. Determinare il valore secondo SIA 261/1 e inserirlo."),
    "Giebel hinten": "[Giebel:Sg], dietro",
    "Giebel vorn": "[Giebel:Sg], davanti",
    "Höhe des Gebäudes bis zum höchsten Punkt": "Altezza [Gebäude:del] fino al punto più alto",
    "In Ortschaften und im freien Feld": "Nelle località e in aperta campagna",
    "In einer grossen Ebene": "In una grande pianura",
    "Innen": "Interno",
    "Innen, undicht: {wo}": "Interno, non ermetico: {wo}",
    "Keine Wand ist deutlich undichter als die anderen":
        "[Wand:Nessun] è nettamente meno ermetica delle altre",
    "Kraftbeiwert": "Coefficiente di forza",
    "Kräfte in kN: quer nach rechts, längs nach vorn, nach unten":
        "Forze in kN: trasversale verso destra, longitudinale verso il davanti, verso il basso",
    (
        "Längs einer Achse gilt der Reduktionsfaktor der Wand, die der Wind trifft, schräg der "
        "ungünstigere der beiden; für die Kraft auf das Dach ist er 1.0. Er ist aus dem Diagramm "
        "der Norm abgelesen ({stelle})."):
        (
            "Lungo [Achse:un] vale il fattore di riduzione [Wand:del] colpita [Wind:dal], in "
            "obliquo il più sfavorevole dei due; per la forza [Dach:sul] è 1.0. È letto "
            "[Diagramm:dal] [Norm:del] ({stelle})."),
    "Meist 1.0; grösser, wo der Wind ein hohes, schlankes Gebäude zum Schwingen bringt":
        "Di regola 1.0; maggiore dove [Wind:il] fa vibrare [Gebäude:un] alto e snello",
    "Mitten in einem grossen Stadtgebiet": "In mezzo a una grande area urbana",
    (
        "Nicht dabei sind offene Hallen, Vordächer, Sheddächer und Hochhäuser, die Reibung längs "
        "grosser Flächen, Nachbarbauten und ein Steilabfall neben dem Gebäude."):
        (
            "Non sono compresi i capannoni aperti, le pensiline, le coperture a shed e i "
            "grattacieli, l’attrito lungo le grandi superfici, le costruzioni vicine e un dirupo "
            "accanto [Gebäude:al]."),
    "Nur die Schneelast": "Solo [Schneelast:il]",
    "Profilbeiwert": "Coefficiente di profilo della velocità",
    "Profilbeiwert in der Geländekategorie {gelaende}":
        "Coefficiente di profilo della velocità [Geländekategorie:nel] {gelaende}",
    "Reduktionsbeiwerte des Winds": "Coefficienti di riduzione [Wind:del]",
    "Reduktionsfaktor": "Fattore di riduzione",
    "Referenzwert des Staudrucks": "Valore di riferimento [Staudruck:del]",
    "Selbst eingeben – auf Kämmen, in Übergangszonen und an windigen Hängen":
        "Da inserire a mano – sulle creste, nelle zone di transizione e sui versanti esposti",
    (
        "Sie greifen mindestens 5 % der Gebäudelänge neben der Mitte an und verdrehen das Gebäude "
        "({stelle})."):
        (
            "Agiscono ad almeno il 5 % della lunghezza [Gebäude:del] dal centro e fanno ruotare "
            "l’insieme ({stelle})."),
    "Staudruck": "[Staudruck:Sg]",
    "Staudruck am höchsten Punkt": "[Staudruck:Sg] nel punto più alto",
    "Staudruck des Winds": "[Staudruck:Sg] [Wind:del]",
    "Staudruck, Drücke je Fläche und Gesamtkräfte":
        "[Staudruck:Sg], pressioni per superficie e forze globali",
    "Tore oder Öffnungen vor allem im Giebel hinten":
        "Portoni o [Öffnung:pl] soprattutto [Giebel:nel] dietro",
    "Tore oder Öffnungen vor allem im Giebel vorn":
        "Portoni o [Öffnung:pl] soprattutto [Giebel:nel] davanti",
    "Tore oder Öffnungen vor allem in der Wand links":
        "Portoni o [Öffnung:pl] soprattutto [Wand:nel] a sinistra",
    "Tore oder Öffnungen vor allem in der Wand rechts":
        "Portoni o [Öffnung:pl] soprattutto [Wand:nel] a destra",
    "Undicht": "Non ermetico",
    (
        "Unter {z:g} m bleibt der Staudruck in dieser Geländekategorie gleich: Gerechnet wird mit "
        "dieser Höhe."):
        (
            "Sotto {z:g} m [Staudruck:il] resta uguale in questa [Geländekategorie:sg]: si calcola"
            " con questa altezza."),
    "Vom Boden bis zum höchsten Punkt des Dachs": "Dal terreno al punto più alto [Dach:del]",
    "Wind lotrecht": "[Wind:Sg], verticale",
    "Wind längs": "[Wind:Sg], longitudinale",
    "Wind quer": "[Wind:Sg], trasversale",
    "Winddruck auf die Flächen": "Pressione [Wind:del] sulle superfici",
    "Winddruck aussen und innen, in kN/m²":
        "Pressione [Wind:del] all’esterno e all’interno, in kN/m²",
    "Windkraft lotrecht": "Forza verticale [Wind:del]",
    "Windkraft längs des Firsts": "Forza [Wind:del] lungo [First:il]",
    "Windkraft quer zum First": "Forza [Wind:del] perpendicolare [First:al]",
    "Windkräfte auf das ganze Gebäude": "Forze [Wind:del] sull’insieme [Gebäude:del]",
    "Windlast": "[Windlast:Sg]",
    "Zum Beispiel: {flaeche}, Wind {richtung}": "Per esempio: {flaeche}, [Wind:sg] {richtung}",
    "anderer|staudruck": "altra",
    "die nächste": "la più vicina",
    "h : b : d = {h} : {b:g} : 1, Flachdach": "h : b : d = {h} : {b:g} : 1, [Flachdach:sg]",
    "h : b : d = {h} : {b:g} : 1, Pultdach {neigung:g}°":
        "h : b : d = {h} : {b:g} : 1, [Pultdach:sg] {neigung:g}°",
    "h : b : d = {h} : {b:g} : 1, Satteldach {links:g}° und {rechts:g}°":
        "h : b : d = {h} : {b:g} : 1, [Satteldach:sg] {links:g}° e {rechts:g}°",
    "h : b : d = {h} : {b:g} : 1, Satteldach {neigung:g}°":
        "h : b : d = {h} : {b:g} : 1, [Satteldach:sg] {neigung:g}°",
    "hinten": "dietro",
    "vorn": "davanti",
    (
        "in der Karte der Norm am Standort ablesen ({stelle}); auf Kämmen und in den "
        "Übergangszonen gilt ein anderer Wert"):
        (
            "da leggere per il luogo sulla carta [Norm:del] ({stelle}); sulle creste e nelle zone "
            "di transizione vale un altro valore"),
    (
        "je rauher der Boden rundherum, desto schwächer der Wind: Am Seeufer ist der Staudruck "
        "fast doppelt so gross wie mitten in der Stadt ({stelle})"):
        (
            "più il terreno intorno è scabro, più [Wind:il] è debole: in riva a un lago "
            "[Staudruck:il] è quasi il doppio che in mezzo a una città ({stelle})"),
    "mit|wind": "con",
    "ohne|wind": "senza",
    (
        "vom Boden bis zum höchsten Punkt des Dachs, nur für den Wind: Dort gilt der Staudruck, "
        "für das ganze Gebäude ({stelle})"):
        (
            "dal terreno al punto più alto [Dach:del], solo per [Wind:il]: lì si calcola "
            "[Staudruck:il], per l’insieme [Gebäude:del] ({stelle})"),
    "{kraft}, Wind {richtung}": "{kraft}, [Wind:sg] {richtung}",
    "{phi:g}°, schräg von links": "{phi:g}°, in obliquo da sinistra",
    "{phi:g}°, schräg von rechts": "{phi:g}°, in obliquo da destra",
    "{phi:g}°, von hinten": "{phi:g}°, da dietro",
    "{phi:g}°, von links": "{phi:g}°, da sinistra",
    "{phi:g}°, von rechts": "{phi:g}°, da destra",
    "Über {grenze:g} m gilt in der Geländekategorie {gewaehlt} das Profil der Kategorie {gilt}.":
        (
            "Sopra {grenze:g} m, [Geländekategorie:nel] {gewaehlt} vale l’andamento della velocità"
            " della categoria {gilt}."),
    "überall gleich": "uguale ovunque",
    (
        "Der Staudruck gilt am höchsten Punkt des Gebäudes und über seine ganze Höhe gleich "
        "({stelle}). Alle Werte sind charakteristisch, ohne Lastbeiwert."):
        (
            "[Staudruck:Il] è calcolata nel punto più alto [Gebäude:del] e resta uguale su tutta "
            "l’altezza ({stelle}). Tutti i valori sono caratteristici, senza fattore di "
            "[Last:sg]."),
    (
        "1.0 bis {bis:g} m Höhe, und mit Wänden oder Rahmen bis {hoch:g} m, solange das Gebäude "
        "nicht höher ist als viermal seine Länge ({stelle})"):
        (
            "1.0 fino a {bis:g} m di altezza, e con [Wand:pl] o [Rahmen:pl] fino a {hoch:g} m, "
            "finché l’altezza [Gebäude:del] non supera il quadruplo della sua lunghezza ({stelle})"),
    "Auf dem Dach von «{gebaeude}» liegt der Schnee nur gleichmässig – dieses Lastbild wählen.":
        (
            "Sul [Dach:sg] di «{gebaeude}» [Schnee:il] è distribuita solo in modo uniforme – "
            "scegliere questa disposizione."),
    "Aussen weniger innen: der grössere der beiden Werte":
        "Esterno meno interno: il maggiore dei due valori",
    "Aussen weniger innen: der kleinere der beiden Werte, meist negativ":
        "Esterno meno interno: il minore dei due valori, di solito negativo",
    "Bei «{gebaeude}» ist die Windlast ausgeschaltet – dort in der Kachel «Wind» einschalten.":
        "Per «{gebaeude}» [Windlast:il] è disattivato – attivarlo lì nel riquadro «[Wind:Sg]».",
    "Den Wert selbst eingeben": "Inserire il valore a mano",
    (
        "Der Winddruck eines Gebäudes aus der App «Schnee und Wind»; ändert es sich, ändert sich "
        "die Last mit"):
        (
            "La pressione [Wind:del] su [Gebäude:un] dell’app «[Schnee:Sg] e [Wind:sg]»; se "
            "cambia, cambia anche [Last:il]"),
    "Die Achse des Stabs, die am ehesten in Richtung des Winddrucks zeigt":
        "[Achse:Il] [Stab:del] più vicino alla direzione della pressione [Wind:del]",
    (
        "Die Schneelast eines Gebäudes aus der App «Schnee und Wind»; ändert es sich, ändert sich "
        "die Last mit"):
        (
            "[Schneelast:Il] su [Gebäude:un] dell’app «[Schnee:Sg] e [Wind:sg]»; se cambia, cambia"
            " anche [Last:il]"),
    "Einflussbreite [m]": "[Einflussbreite:Sg] [m]",
    "Flächenlast [kN/m²]": "[Flächenlast:Sg] [kN/m²]",
    (
        "Für «{gebaeude}» gilt Tabelle {nummer}, und sie hat keinen Wind unter {phi} – eine andere"
        " Richtung wählen: {richtungen}."):
        (
            "Per «{gebaeude}» vale la tabella {nummer}, che non ha [Wind:sg] a {phi} – scegliere "
            "un’altra direzione: {richtungen}."),
    "Lastmodell 1: Der Schnee liegt überall":
        "Schema di [Last:sg] 1: [Schnee:il] è distribuita ovunque",
    "Lastmodell 2: links liegt nur die Hälfte":
        "Schema di [Last:sg] 2: a sinistra ne resta solo la metà",
    "Lastmodell 2: rechts liegt nur die Hälfte":
        "Schema di [Last:sg] 2: a destra ne resta solo la metà",
    "Linienlast [kN/m]": "[Linienlast:Sg] [kN/m]",
    "Schnee": "[Schnee:Sg]",
    "Schnee, {bild}: {seite}": "[Schnee:Sg], {bild}: {seite}",
    "Wind {richtung}: {flaeche}, {druck}": "[Wind:Sg] {richtung}: {flaeche}, {druck}",
    "Woher": "Origine",
    "grösster Druck": "pressione massima",
    "grösster Sog": "aspirazione massima",
    "in y des Stabs": "in y [Stab:del]",
    "in z des Stabs": "in z [Stab:del]",
    "links verweht": "lato sinistro spazzato",
    "rechts verweht": "lato destro spazzato",
    "{gebaeude} – {last}": "{gebaeude} – {last}",
    "A1: Zimmer, Küchen, Hotel- und Krankenzimmer":
        "A1: camere, cucine, camere d’albergo e d’ospedale",
    "A2: Balkone": "A2: balconi",
    "A3: Treppen": "A3: scale",
    "Autos": "automobili",
    "B: Büroflächen": "B: superfici di uffici",
    "Balkon": "balcone",
    "Beiwerte je Lastfall ({stelle})": "Fattori per [Lastfall:sg] ({stelle})",
    "Büro": "ufficio",
    "C1: Räume mit Tischen und Stühlen, etwa Restaurants":
        "C1: locali con tavoli e sedie, p. es. ristoranti",
    "C2: Säle mit fester Bestuhlung": "C2: sale con sedili fissi",
    "C3: freie Flächen für viele Leute, Sport und Spiel":
        "C3: superfici libere per molte persone, sport e gioco",
    "D: Läden und Warenhäuser": "D: negozi e grandi magazzini",
    "Die Nutzlast der Norm für die Nutzung der Fläche, etwa 2 kN/m² in Wohnräumen":
        (
            "[Nutzlast:Il] [Norm:del] per l’uso della superficie, p. es. 2 kN/m² nei locali "
            "d’abitazione"),
    "Die Nutzlasten sind charakteristische Werte nach {stelle}.":
        "[Nutzlast:I] sono [charakteristischer Wert:pl] secondo {stelle}.",
    "Die ψ hängen von der Höhe über Meer ab": "I ψ dipendono dall’altitudine",
    "Eigengewicht und Auflast: wirken immer, mit 1.35 oder, wo sie entlasten, mit 0.80":
        "[Eigengewicht:Sg] e [Auflast:sg]: agiscono sempre, con 1.35 o, dove scaricano, con 0.80",
    "Eine veränderliche Last mit γ und ψ von Hand, etwa Erd- oder Wasserdruck":
        "Un [Last:sg] variabile con γ e ψ a mano, p. es. [Erddruck:sg] o pressione dell’acqua",
    "F: Fahrzeuge unter 3.5 t": "F: veicoli sotto 3.5 t",
    (
        "Für sich allein, ohne die Flächenlast, zu prüfen: eine Einzellast von {Q:g} kN auf 50 × "
        "50 mm."):
        (
            "Da verificare da solo, senza [Flächenlast:il]: [Einzellast:un] di {Q:g} kN su 50 × 50"
            " mm."),
    "G: Fahrzeuge von 3.5 t bis 16 t": "G: veicoli da 3.5 t a 16 t",
    "GZG häufig: {wirkend}": "SLE frequente: {wirkend}",
    "GZG quasi-ständig: {wirkend}": "SLE quasi permanente: {wirkend}",
    "GZG selten: {wirkend}": "SLE raro: {wirkend}",
    "GZT günstig: {wirkend}": "SLU favorevole: {wirkend}",
    "GZT: {wirkend}": "SLU: {wirkend}",
    "Gebrauch (GZG), häufige Lastfälle: wo es im Betrieb stört":
        "[Gebrauchstauglichkeit:Sg] (SLE), [Lastfall:pl] frequenti: dove disturba l’esercizio",
    "Gebrauch (GZG), quasi-ständige Lastfälle: was lange wirkt, etwa für Risse und Kriechen":
        (
            "[Gebrauchstauglichkeit:Sg] (SLE), [Lastfall:pl] quasi permanenti: ciò che agisce a "
            "lungo, p. es. per [Riss:i] e [Kriechen:il]"),
    "Gebrauch (GZG), seltene Lastfälle: wo ein Schaden bleibt":
        "[Gebrauchstauglichkeit:Sg] (SLE), [Lastfall:pl] rari: dove resta un danno",
    "Gebrauch, {art}": "[Gebrauchstauglichkeit:Sg], {art}",
    "Grenzzustand der Tragsicherheit (GZT): mit Lastbeiwerten":
        "[Tragsicherheit:Sg] (SLU): con fattori di [Last:sg]",
    "H: Dächer, die nur für den Unterhalt betreten werden":
        "H: [Dach:pl] accessibili solo per la manutenzione",
    "Kategorie A: Wohnräume, Hotelzimmer, Balkone, Treppen":
        "Categoria A: locali d’abitazione, camere d’albergo, balconi, scale",
    "Kategorie B: Büroflächen": "Categoria B: superfici di uffici",
    "Kategorie C: Schulen, Restaurants, Säle, Sportflächen":
        "Categoria C: scuole, ristoranti, sale, superfici sportive",
    "Kategorie D: Läden und Warenhäuser": "Categoria D: negozi e grandi magazzini",
    "Kategorie E: Lager, Bibliotheken, Fabriken": "Categoria E: depositi, biblioteche, fabbriche",
    "Lager|nutzung": "deposito",
    "Kategorie F: Fahrzeuge unter 3.5 t, Parkhäuser": "Categoria F: veicoli sotto 3.5 t, autosili",
    "Kategorie G: Fahrzeuge von 3.5 t bis 16 t": "Categoria G: veicoli da 3.5 t a 16 t",
    "Kategorie H: Dächer, die nur für den Unterhalt betreten werden":
        "Categoria H: [Dach:pl] accessibili solo per la manutenzione",
    "Kombinationen aus den Einwirkungen": "Combinazioni [Einwirkung:dai]",
    "Kombinationen: {art}": "Combinazioni: {art}",
    "Lasten aus Schnee, Wind und Nutzung": "[Last:Pl] da [Schnee:sg], [Wind:sg] e uso",
    "Lastwagen": "autocarri",
    "Menschen dicht": "folla",
    "Noch nicht gewählt": "Non ancora scelto",
    "Nutzlast {nutzung}: {was}": "[Nutzlast:Sg] {nutzung}: {was}",
    "Personen, Möbel, Lager, Fahrzeuge – die ψ kommen aus der Kategorie":
        "Persone, mobili, merci, veicoli – i ψ vengono dalla categoria",
    "Temperatur": "temperatura",
    "Treppe": "scala",
    "Verkauf": "vendita",
    "Versammlung": "riunione",
    "Von mehreren Lastfällen Temperatur wirkt immer nur einer":
        "Di più [Lastfall:pl] di temperatura ne agisce sempre uno solo",
    "Von mehreren Lastfällen Wind wirkt immer nur einer":
        "Di più [Lastfall:pl] di [Wind:sg] ne agisce sempre uno solo",
    "Wohnen": "abitazione",
    "Wohnraum": "locale d’abitazione",
    "eigene Beiwerte": "fattori propri",
    "feste Sitze": "sedili fissi",
    "mit Tischen": "con tavoli",
    "noch offen": "ancora aperto",
    "nur ständige Lasten": "solo [Last:pl] permanenti",
    "quasi-ständig": "quasi permanente",
    "selten": "raro",
    (
        "Die ständigen Lasten wirken alle mit {sup:g} oder alle mit {inf:g} ({gamma}). Von den "
        "veränderlichen führt je eine, die übrigen begleiten sie mit ψ₀; eine, die entlastet, "
        "fällt weg. Im Namen steht die führende zuerst. Von Schnee, Wind und Temperatur wirkt "
        "immer nur ein Lastfall."):
        (
            "[Last:I] permanenti agiscono tutti con {sup:g} o tutti con {inf:g} ({gamma}). Tra "
            "quelli variabili domina sempre uno solo, gli altri lo accompagnano con ψ₀; quello che"
            " scarica viene omesso. Nel nome il dominante viene per primo. Per [Schnee:il], "
            "[Wind:il] e la temperatura agisce sempre solo [Lastfall:un]."),
    (
        "Gleichzeitig wirkt eine Achse mit {Q:g} kN: zwei Einzellasten zu {halb:g} kN im Abstand "
        "von 1.8 m. Diese von Hand dazu eingeben."):
        (
            "Contemporaneamente agisce una coppia di ruote con {Q:g} kN in tutto: due "
            "[Einzellast:pl] di {halb:g} kN a 1.8 m di distanza. Inserirli a mano in aggiunta."),
    (
        "Linienlast ist Flächenlast mal Einflussbreite. Schnee und Nutzlast wirken lotrecht je m "
        "Grundriss, Wind quer zum Stab: Druck ist positiv, Sog negativ."):
        (
            "[Linienlast:Il] è [Flächenlast:il] moltiplicato per [Einflussbreite:il]. [Schnee:Il] "
            "e [Nutzlast:il] agiscono in verticale per m in [Grundriss:sg], [Wind:il] "
            "trasversalmente all’[Stab:sg]: la pressione è positiva, l’aspirazione negativa."),
}
