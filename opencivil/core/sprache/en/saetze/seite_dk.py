# Die Sätze aus web/js/dk*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Anlegen unter «Ergebnisse» mit «+ Diagramm».":
        "Create under “[Ergebnis:Pl]” with “+ [Diagramm:Sg]”.",
    "Auf der ganzen Platte {name}: {wert}": "On the whole [Platte:sg] {name}: {wert}",
    "Band {name} {art}: b = {b} m – von der Rechnung gelegt":
        "Band {name} {art}: b = {b} m – placed by the [Berechnung:sg]",
    "Bild wird gerechnet …": "Computing plot …",
    "Dem Schnitt {name} fehlt ein Knoten.": "[Schnitt:Sg] {name} is missing [Knoten:a].",
    "Dem Träger {name} fehlt ein Knoten.": "[Träger:Sg] {name} is missing [Knoten:a].",
    "Der Schnitt {name} hat keine Länge.": "[Schnitt:Sg] {name} has no length.",
    "Der Schnitt {name} liegt neben den Platten.":
        "[Schnitt:Sg] {name} lies outside the [Platte:pl].",
    "Der Träger {name} hat keine Länge.": "[Träger:Sg] {name} has no length.",
    "Der Träger {name} liegt neben den Platten.":
        "[Träger:Sg] {name} lies outside the [Platte:pl].",
    "Die Dreiecke, mit denen die FEM rechnet": "The triangles the FEM computes with",
    "Die Grenzen der Streifen beider Richtungen und die Stützenbereiche":
        "The boundaries of the strips in both directions and the [Stütze:sg] regions",
    "Die Rechnung legt sie entlang der Ränder der Platte.":
        "The [Berechnung:sg] places them along the [Rand:pl] of the [Platte:sg].",
    "Die zweite Richtung der Streifen – in Grad gegen x, mindestens 5° neben der ersten":
        "The second direction of the strips – in degrees from x, at least 5° from the first",
    "Dieser Anteil der Last geht in Richtung 1 der Platte, der Rest in Richtung 2":
        (
            "This share of the [Last:sg] goes in direction 1 of the [Platte:sg], the rest in "
            "direction 2"),
    "E_cm und das Gewicht der Platte kommen von ihm":
        "E_cm and the weight of the [Platte:sg] come from it",
    "E_cm, ν_c und das Gewicht der Platte kommen von ihm":
        "E_cm, ν_c and the weight of the [Platte:sg] come from it",
    "Ein Träger liegt auf denen höherer Stufe, die ihn kreuzen":
        "[Träger:A] rests on those of a higher level that cross it",
    "Eine Stütze unter diesem Knoten": "[Stütze:A] under this [Knoten:sg]",
    (
        "Entlang der Ränder – Platten, die aneinanderstossen, gleich, damit die Streifen über die "
        "Fuge laufen"):
        (
            "Along the [Rand:pl] – the same for [Platte:pl] that adjoin, so that the strips run "
            "across the joint"),
    "Entlang der Ränder – die Richtungen stehen da, sobald die Decke rechnet.":
        "Along the [Rand:pl] – the directions appear as soon as the [Decke:sg] is computed.",
    "Entlang der Ränder: Richtung 1 {r1}°, Richtung 2 {r2}°.":
        "Along the [Rand:pl]: direction 1 {r1}°, direction 2 {r2}°.",
    "Flächenlast auf der ganzen Platte im Lastfall «{name}», nach unten positiv – leer: keine":
        (
            "[Flächenlast:Sg] on the whole [Platte:sg] in [Lastfall:sg] “{name}”, positive "
            "downwards – empty: none"),
    "Flächenlast {name}: q = {q} kN/m²": "[Flächenlast:Sg] {name}: q = {q} kN/m²",
    (
        "Flächenlast – ein Umriss im gewählten Lastfall; auf einer ganzen Platte im Fenster der "
        "Platte"):
        (
            "[Flächenlast:Sg] – an outline in the selected [Lastfall:sg]; on a whole [Platte:sg] "
            "in the window of the [Platte:sg]"),
    "Hier trägt keine Richtung – es fehlt ein Lager oder ein Träger.":
        "No direction carries here – [Auflager:a] or [Träger:a] is missing.",
    "Hält die Drehung – ohne vertikalen Halt wie an einer Symmetrieachse":
        (
            "Restrains the [Verdrehung:sg] – without being held vertically, as at an [Achse:sg] of"
            " symmetry"),
    "Hält die Platte in der Höhe – eine Wand, ein Träger":
        "Holds the [Platte:sg] vertically – [Wand:a], [Träger:a]",
    (
        "Im Bild je Linienlager die Kraft r über seine Länge: aus den Kräften an den Knoten des "
        "Netzes, je über die halben Stücke daneben. An einer Ecke der Platte ist sie oft negativ: "
        "dort hält das Lager die Platte nieder. Das Moment eines eingespannten Lagers steht mit "
        "dem Vorzeichen der Platte da: negativ, wo es oben zieht."):
        (
            "In the plot, for each line [Auflager:sg] the force r along its length: from the "
            "forces at the [Knoten:pl] of the mesh, each over the half pieces beside it. At "
            "[Ecke:a] of the [Platte:sg] it is often negative: there the [Auflager:sg] holds the "
            "[Platte:sg] down. The [Moment:sg] of a fixed [Auflager:sg] is shown with the sign of "
            "the [Platte:sg]: negative where it pulls at the top."),
    (
        "Im Bild je Linienlager die Kraft r über seine Länge: was zwei Streifen auf dasselbe Stück"
        " geben, zählt zusammen. Das Moment eines eingespannten Lagers steht mit dem Vorzeichen "
        "der Platte da: negativ, wo es oben zieht."):
        (
            "In the plot, for each line [Auflager:sg] the force r along its length: what two "
            "strips put on the same piece adds up. The [Moment:sg] of a fixed [Auflager:sg] is "
            "shown with the sign of the [Platte:sg]: negative where it pulls at the top."),
    "Im Fenster seine Enden verschieben.": "Move its ends in the window.",
    "Im Träger {name} gibt es nur M und V.": "In [Träger:sg] {name} there are only M and V.",
    "In der FEM hält die Stütze die Platte als Punkt – b_x und b_y rechnen nicht mit.":
        (
            "In the FEM the [Stütze:sg] holds the [Platte:sg] as a point – b_x and b_y do not "
            "enter the [Berechnung:sg]."),
    "In diese Richtung tragen die Streifen der Richtung 1 – in Grad gegen x":
        "The strips of direction 1 carry in this direction – in degrees from x",
    "In diesen zwei Richtungen tragen die Streifen der Platte":
        "The strips of the [Platte:sg] carry in these two directions",
    "Je Meter Linie, nach unten positiv": "Per metre of line, positive downwards",
    "Je Platte entlang ihrer Ränder – sie unterscheiden sich.":
        "For each [Platte:sg] along its [Rand:pl] – they differ.",
    "Linienlager {name}": "Line [Auflager:sg] {name}",
    "Linienlager {name}: vertikal frei, eingespannt":
        "Line [Auflager:sg] {name}: vertically free, fixed",
    "Linienlager {name}: vertikal frei, frei drehbar":
        "Line [Auflager:sg] {name}: vertically free, free to rotate",
    "Linienlager {name}: vertikal gehalten, eingespannt":
        "Line [Auflager:sg] {name}: vertically restrained, fixed",
    "Linienlager {name}: vertikal gehalten, frei drehbar":
        "Line [Auflager:sg] {name}: vertically restrained, free to rotate",
    "Linienlager – eine Wand oder ein Rand: vertikal gehalten, eingespannt oder beides":
        "Line [Auflager:sg] – [Wand:a] or [Rand:a]: vertically restrained, fixed or both",
    "Linienlast {name}: q = {q} kN/m": "[Linienlast:Sg] {name}: q = {q} kN/m",
    "Linienlast – von Punkt zu Punkt, im gewählten Lastfall":
        "[Linienlast:Sg] – from point to point, in the selected [Lastfall:sg]",
    "Nach unten positiv": "Positive downwards",
    "Noch kein Ergebnisbild.": "No [Ergebnis:sg] plot yet.",
    "Nur die gezeichneten Teile": "Only the drawn parts",
    "Platte {h} mm": "[Platte:Sg] {h} mm",
    "Platte – ein Umriss aus Ecken, mit Dicke und Beton":
        "[Platte:Sg] – an outline of [Ecke:pl], with thickness and [Beton:sg]",
    "Punktlast {name}: Q = {q} kN, verteilt über {lx} × {ly} m":
        "[Einzellast:Sg] {name}: Q = {q} kN, distributed over {lx} × {ly} m",
    "Punktlast – an einen Knoten oder eine freie Stelle, im gewählten Lastfall":
        "[Einzellast:Sg] – at [Knoten:a] or a free point, in the selected [Lastfall:sg]",
    "Richtung 1 / 2: {anteil}": "Direction 1 / 2: {anteil}",
    "Richtung 1 und 2 in Grad gegen x": "Directions 1 and 2 in degrees from x",
    "Richtungen": "Directions",
    "Schnitt {name}: {von} → {bis}": "[Schnitt:Sg] {name}: {von} → {bis}",
    "Schnitt – längs dieser Linie zeigt ein Ergebnisbild die Schnittkraft wie an einem Balken":
        (
            "[Schnitt:Sg] – along this line a [Ergebnis:sg] plot shows the [Schnittgrösse:sg] as "
            "on [Balken:a]"),
    (
        "Sein Bild: unter «Ergebnisse» mit «+ Diagramm», dann statt «ganze Platte» den Schnitt "
        "wählen."):
        (
            "Its plot: under “[Ergebnis:Pl]” with “+ [Diagramm:Sg]”, then choose the [Schnitt:sg] "
            "instead of “whole [Platte:sg]”."),
    (
        "Sein M und V: unter «Ergebnisse» mit «+ Diagramm», dann statt «ganze Platte» den Träger "
        "wählen."):
        (
            "Its M and V: under “[Ergebnis:Pl]” with “+ [Diagramm:Sg]”, then choose the "
            "[Träger:sg] instead of “whole [Platte:sg]”."),
    "So breit ist der Träger: so breit zählen Balken und Platte zu seinem M und V":
        (
            "The width of the [Träger:sg]: over this width [Balken:sg] and [Platte:sg] count "
            "towards its M and V"),
    "So breit trägt der Träger als Streifen in der Platte":
        "The [Träger:sg] carries as a strip of this width in the [Platte:sg]",
    "So gross wie die Stütze oder der breiteste Träger über ihr":
        "As large as the [Stütze:sg] or the widest [Träger:sg] above it",
    (
        "So weit reicht der Träger über oder unter die Platte – 0: er steckt in ihr. Sein Steg "
        "wiegt mit; in der FEM ist er ein Balken in der Platte"):
        (
            "How far the [Träger:sg] extends above or below the [Platte:sg] – 0: it lies within "
            "it. Its [Steg:sg] adds weight; in the FEM it is [Balken:a] in the [Platte:sg]"),
    "Stütze {name}: {bx} × {by} mm": "[Stütze:Sg] {name}: {bx} × {by} mm",
    "Stütze – an einen Knoten oder eine freie Stelle klicken":
        "[Stütze:Sg] – click on [Knoten:a] or a free point",
    "Stützenbereich": "[Stütze:Sg] region",
    "Stützenbereich {name}": "[Stütze:Sg] region {name}",
    "Träger {name}: {masse}": "[Träger:Sg] {name}: {masse}",
    (
        "Träger – ein Unterzug oder ein Überzug, in der Streifenmethode ein starker Streifen in "
        "der Platte"):
        (
            "[Träger:Sg] – a downstand or upstand [Balken:sg], in the strip [Verfahren:sg] a "
            "strong strip in the [Platte:sg]"),
    "Unter «Ergebnisse» einen Lastfall oder eine Kombination wählen.":
        "Choose [Lastfall:a] or a combination under “[Ergebnis:Pl]”.",
    "Unter «Ergebnisse» einen anderen Schnitt oder Träger wählen oder die ganze Platte.":
        (
            "Choose another [Schnitt:sg] or [Träger:sg] under “[Ergebnis:Pl]”, or the whole "
            "[Platte:sg]."),
    "Unter «Ergebnisse» wählen, was das Bild zeigt.":
        "Choose what the plot shows under “[Ergebnis:Pl]”.",
    "Unter «Verfahren» die {verfahren} wählen oder unter «Ergebnisse», was das Bild zeigt.":
        (
            "Choose “{verfahren}” under “[Verfahren:Sg]”, or what the plot shows under "
            "“[Ergebnis:Pl]”."),
    (
        "Von {von} nach {bis}, die Stelle s ab {von} · {zeichen} in {einheit} über seine ganze "
        "Breite von {breite} m, positive Werte unten."):
        (
            "From {von} to {bis}, the position s from {von} · {zeichen} in {einheit} over its "
            "whole width of {breite} m, positive values at the bottom."),
    "Von {von} nach {bis}, die Stelle s ab {von} · {zeichen} in {einheit}, positive Werte unten.":
        (
            "From {von} to {bis}, the position s from {von} · {zeichen} in {einheit}, positive "
            "values at the bottom."),
    "Was unter den Teilen liegt": "What lies beneath the parts",
    "Wie die Last auf die zwei Richtungen geht: orange Richtung 1, gelb Richtung 2":
        (
            "How the [Last:sg] is split between the two directions: orange direction 1, yellow "
            "direction 2"),
    "Zone {anteil}": "Zone {anteil}",
    "Zone {name}: Richtung 1 / 2 {anteil}": "Zone {name}: direction 1 / 2 {anteil}",
    "Zone – dort geht ein eigener Anteil der Last in Richtung 1":
        "Zone – there a separate share of the [Last:sg] goes in direction 1",
    "ganz in Richtung 1": "entirely in direction 1",
    "ganz in Richtung 2": "entirely in direction 2",
    "je zur Hälfte": "half each",
    "keine": "none",
    "l_x × l_y von Hand": "l_x × l_y by hand",
    "nichts": "nothing",
    "q überall": "q everywhere",
    "trägt nicht – es fehlt ein Lager": "does not carry – [Auflager:a] is missing",
    "von selbst": "automatic",
    "{groesse} gibt es nur in der {verfahren}.": "{groesse} exists only in “{verfahren}”.",
    "{groesse} gibt es nur in einem Träger.": "{groesse} exists only in [Träger:a].",
    "{groesse} im Träger {name}": "{groesse} in [Träger:sg] {name}",
    "{groesse} längs {name}": "{groesse} along {name}",
    "{name} gibt es nicht mehr.": "{name} no longer exists.",
    "{von} bis {bis} m: r = {r} kN/m": "{von} to {bis} m: r = {r} kN/m",
    "{von} bis {bis} m: r = {r} kN/m, m = {m} kNm/m":
        "{von} to {bis} m: r = {r} kN/m, m = {m} kNm/m",
    "{zeichen} = {wert} {einheit} in der Mitte der Zelle":
        "{zeichen} = {wert} {einheit} at the centre of the cell",
    "«{name}»: {text}": "“{name}”: {text}",
    "Über diesen Bereich geben die Streifen ihre Last an die Stütze ab (Folie 39)":
        "Through this region the strips transfer their [Last:sg] to the [Stütze:sg] (slide 39)",
    "Über l_x × l_y verteilt trägt die Platte die Last":
        "The [Platte:sg] carries the [Last:sg] distributed over l_x × l_y",
}
