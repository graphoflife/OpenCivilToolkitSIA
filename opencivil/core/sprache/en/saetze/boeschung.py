# Die Sätze aus opencivil/boeschung/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Angaben zur Böschung": "[Böschung:Sg] data",
    "Ausdehnung": "Extent",
    "Beiwert der veränderlichen Lasten, quasi-ständig":
        "Coefficient of the variable [Last:pl], quasi-permanent",
    "Beiwert für die Ausdehnung des Bruchkörpers":
        "Coefficient for the extent of the [Gleitkörper:sg]",
    "Bishop": "Bishop",
    "Das Wasser strömt parallel zum Hang, sein Spiegel t_w lotrecht unter dem Gelände":
        (
            "The water flows parallel to the hillside, its level t_w vertically below the terrain "
            "surface"),
    (
        "Der Anker {a.name} ist stärker festgesetzt, als er trägt: γ_A · P_0 = "
        "{a_gamma_a_a_p_0:.1f} kN ist mehr als R_k / γ_M = {a_r_k_a_gamma_m:.1f} kN (SIA 267:2013,"
        " Gl. (60)). Er zählt mit R_k / γ_M."):
        (
            "The [Anker:sg] {a.name} is locked off at more than it can carry: γ_A · P_0 = "
            "{a_gamma_a_a_p_0:.1f} kN is more than R_k / γ_M = {a_r_k_a_gamma_m:.1f} kN (SIA "
            "267:2013, Eq. (60)). It counts with R_k / γ_M."),
    (
        "Der Boden ist gesättigt mit γ_g = {gamma_g:.1f} kN/m³ nicht schwerer als das Wasser mit "
        "γ_w = {gamma_w:.1f} kN/m³ – unter dem Grundwasserspiegel trüge er nichts."):
        (
            "Saturated, with γ_g = {gamma_g:.1f} kN/m³, the [Boden:sg] is not heavier than the water "
            "with γ_w = {gamma_w:.1f} kN/m³ – below the [Grundwasserspiegel:sg] it would carry "
            "nothing."),
    (
        "Der Gleitkörper, den das Suchraster {s.raster.name} fand, reicht bis an den Rand des "
        "Schnitts: dahinter kann ein ungünstigerer liegen – die Schichten weiter zeichnen."):
        (
            "The [Gleitkörper:sg] found by the search grid {s.raster.name} reaches the [Rand:sg] "
            "of the [Schnitt:sg]: a more unfavourable one may lie beyond – draw the layers "
            "further."),
    (
        "Der Grundwasserspiegel liegt mit t_w = {h.t_w:.2f} m nicht über der Gleitfläche in t = "
        "{h.t:.2f} m: das Wasser zählt nicht, der Hang rechnet wie trocken."):
        (
            "At t_w = {h.t_w:.2f} m, the [Grundwasserspiegel:sg] does not lie above the "
            "[Gleitfläche:sg] at t = {h.t:.2f} m: the water does not count, the hillside is "
            "calculated as dry."),
    "Der Hang ist trocken – oder das Wasser steht tiefer als die Gleitfläche":
        "The hillside is dry – or the water is lower than the [Gleitfläche:sg]",
    "Der ausgeschlossene Gleitkreis {k.kreis.name} {k.grund} – er schliesst nichts aus.":
        "The excluded slip circle {k.kreis.name} {k.grund} – it excludes nothing.",
    (
        "Die Absenkung {b.absenkung[0].name} braucht einen Grundwasserspiegel, von dem das Wasser "
        "absinkt – ihn mit dem Werkzeug «Grundwasser» zeichnen, wie er vor der Absenkung steht."):
        (
            "The drawdown {b.absenkung[0].name} needs a [Grundwasserspiegel:sg] from which the "
            "water drops – draw it with the “[Grundwasser:Sg]” tool, as it stands before the "
            "drawdown."),
    (
        "Die Absenkung {nachher.name} liegt bei x = {ort_x} m über dem Grundwasserspiegel "
        "{vorher.name} – nach einer Absenkung steht das Wasser tiefer, nirgends höher."):
        (
            "At x = {ort_x} m, the drawdown {nachher.name} lies above the [Grundwasserspiegel:sg] "
            "{vorher.name} – after a drawdown, the water stands lower, nowhere higher."),
    (
        "Die Last {l.name} reicht über den Schnitt hinaus, der von x = {ort_x0} bis {ort_x1} m "
        "geht: daneben liegt kein Gelände, dort zählt sie nicht."):
        (
            "The [Last:sg] {l.name} extends beyond the [Schnitt:sg], which runs from x = {ort_x0} "
            "to {ort_x1} m: there is no terrain beside it, so it does not count there."),
    "Die Schicht {name}": "The layer {name}",
    (
        "Die Schicht {name} ist gesättigt mit γ_g = {gamma_g:.1f} kN/m³ nicht schwerer als das "
        "Wasser mit γ_w = {gamma_w:.1f} kN/m³ – unter dem Grundwasserspiegel trüge sie nichts."):
        (
            "Saturated, with γ_g = {gamma_g:.1f} kN/m³, the layer {name} is not heavier than the "
            "water with γ_w = {gamma_w:.1f} kN/m³ – below the [Grundwasserspiegel:sg] it would "
            "carry nothing."),
    (
        "Die Suche des Suchrasters {raster} hielt nach {n} {was} an, beim Höchstwert, ehe der "
        "Simplex sich zusammenzog: ein etwas kleineres F ist möglich."):
        (
            "The search of the search grid {raster} stopped after {n} {was}, at the maximum "
            "number, before the simplex contracted: a slightly smaller F is possible."),
    "Die Wand {w.name} hat keine Länge – sie braucht einen Kopf und einen Fuss.":
        "The [Wand:sg] {w.name} has no length – it needs a head and a toe.",
    "Die Wand {w.name} hält nichts: {h.grund}.": "The [Wand:sg] {w.name} holds nothing: {h.grund}.",
    "Die Wand {w.name} liegt waagrecht – sie geht von ihrem Kopf hinunter zum Fuss.":
        "The [Wand:sg] {w.name} is horizontal – it runs downwards from its head to its toe.",
    (
        "Die Wand {w.name}: die Gleitfläche kreuzt sie bei ({ort_x}; {ort_y}), {h.einbindung:.2f} "
        "m über ihrem Fuss"):
        (
            "The [Wand:sg] {w.name}: the [Gleitfläche:sg] crosses it at ({ort_x}; {ort_y}), "
            "{h.einbindung:.2f} m above its toe"),
    "Drei": "Three",
    "Ein Grundwasserspiegel genügt: {w.name} ist einer zu viel.":
        "One [Grundwasserspiegel:sg] is enough: {w.name} is one too many.",
    "Eine Absenkung genügt: {w.name} ist eine zu viel.":
        "One drawdown is enough: {w.name} is one too many.",
    "Ende\\ (x;\\ y)\\ [\\mathrm{{m}}]": "End\\ (x;\\ y)\\ [\\mathrm{{m}}]",
    "Erfüllungsgrad Geländebruch": "[Erfüllungsgrad:Sg] for overall stability",
    "Fellenius": "Fellenius",
    "Fuss\\ (x;\\ y)\\ [\\mathrm{{m}}]": "Toe\\ (x;\\ y)\\ [\\mathrm{{m}}]",
    "Geländebruch": "Overall stability",
    "Gleitfläche": "[Gleitfläche:Sg]",
    "Gleitflächen": "[Gleitfläche:Pl]",
    "Grundwasserspiegel {spiegel}.":
        "[Grundwasserspiegel:Sg] {spiegel}.",
    (
        "Im Erdbeben rechnet das Werkzeug den Erdwiderstand vor der Wand {w.name} wie ohne, obwohl"
        " er dann kleiner ist (SIA 267:2013, 7.5.3.4). Wo das zählt, ihren Widerstand von Hand "
        "eingeben."):
        (
            "With an [Erdbeben:sg], the tool calculates the [Erdwiderstand:sg] in front of the "
            "[Wand:sg] {w.name} as without one, although it is then smaller (SIA 267:2013, "
            "7.5.3.4). Where this matters, enter the [Widerstand:sg] of the [Wand:sg] by hand."),
    (
        "Im Schnitt gezeichnet: Schichten, Wasser, Gleitkreise und Gleitpolygone, Suchraster, "
        "Lasten, Wände und Anker"):
        (
            "Drawn in the [Schnitt:sg]: layers, water, slip circles and slip polygons, search "
            "grids, [Last:pl], [Wand:pl] and [Anker:pl]"),
    (
        "In {_lamellen_gehoben} fiele {zeichen} unter {TEILER_MIN:.1f}: die Gleitfläche steigt "
        "dort steil an, und die Lamelle trüge rechnerisch zu viel. Dort zählt {zeichen} = "
        "{TEILER_MIN:.1f} (mit * markiert) – nach Vorgabe, nicht nachgeschlagen, auf der sicheren "
        "Seite."):
        (
            "In {_lamellen_gehoben}, {zeichen} would fall below {TEILER_MIN:.1f}: the "
            "[Gleitfläche:sg] rises steeply there, and the [Lamelle:sg] would theoretically carry "
            "too much. There, {zeichen} = {TEILER_MIN:.1f} applies (marked with *) – by default, "
            "not looked up, on the safe side."),
    (
        "In {_lamellen_zug} fällt die Gleitfläche so steil ab, dass n_α unter {TEILER_MIN:.1f} "
        "fiele, und die Lamelle zöge rechnerisch an der Gleitfläche. Zug hält der Boden nicht: "
        "dort zählt nur, was ihr Gewicht an der Gleitfläche hält, R_i = F · (G + V) / (sin α · cos"
        " α) (mit † markiert) – nach Vorgabe, nicht nachgeschlagen, auf der sicheren Seite."):
        (
            "In {_lamellen_zug}, the [Gleitfläche:sg] drops so steeply that n_α would fall below "
            "{TEILER_MIN:.1f}, and the [Lamelle:sg] would theoretically pull on the "
            "[Gleitfläche:sg]. The [Boden:sg] does not resist tension: there, only what its weight holds"
            " on the [Gleitfläche:sg] counts, R_i = F · (G + V) / (sin α · cos α) (marked with †) "
            "– by default, not looked up, on the safe side."),
    (
        "In {lamellen} drückt das Porenwasser stärker, als die Lamelle auf die Gleitfläche drückt:"
        " dort zählt keine Reibung."):
        (
            "In {lamellen}, the pore water pushes harder than the [Lamelle:sg] presses on the "
            "[Gleitfläche:sg]: no friction counts there."),
    "Janbu": "Janbu",
    "Kopf\\ (x;\\ y)\\ [\\mathrm{{m}}]": "Head\\ (x;\\ y)\\ [\\mathrm{{m}}]",
    "Kreisen": "circles",
    "Lamelle": "[Lamelle:Sg]",
    "Lamelle je Lastfall": "[Lamelle:Sg] per [Lastfall:sg]",
    "Lamelle {nummern[0]}": "[Lamelle:Sg] {nummern[0]}",
    "Lastbeiwert der veränderlichen Lasten": "[Last:Sg] factor of the variable [Last:pl]",
    "Lastbeiwert veränderlich": "[Last:Sg] factor, variable",
    "Liegt immer, etwa eine Aufschüttung: zählt 1.0-fach wie das Gewicht des Bodens":
        "Always present, e.g. a fill: counts 1.0 times, like the weight of the [Boden:sg]",
    (
        "Liegt nicht immer, etwa Verkehr: zählt γ_Q-fach – oder gar nicht, wo der Gleitkörper ohne"
        " sie ungünstiger ist"):
        (
            "Not always present, e.g. traffic: counts γ_Q times – or not at all where the "
            "[Gleitkörper:sg] is more unfavourable without it"),
    "Nachweis": "[Nachweis:Sg]",
    "Nur das Gewicht, die Lasten und das Wasser": "Only the weight, the [Last:pl] and the water",
    "Partialfaktor c'": "[Partialfaktor:Sg] c'",
    "Partialfaktor der Kohäsion": "[Partialfaktor:Sg] for [Kohäsion:sg]",
    "Partialfaktor der undrainierten Scherfestigkeit":
        "[Partialfaktor:Sg] for the undrained [Scherfestigkeit:sg]",
    "Partialfaktor des Reibungswinkels": "[Partialfaktor:Sg] for the [Reibungswinkel:sg]",
    "Partialfaktor s_u": "[Partialfaktor:Sg] s_u",
    "Partialfaktor tan φ'": "[Partialfaktor:Sg] tan φ'",
    "Polygonzügen": "polylines",
    "Scherwiderstand, Bemessungswert": "[Schub:Sg] [Widerstand:sg], [Bemessungswert:sg]",
    (
        "Schwedische Methode: jede Lamelle für sich, ohne Kräfte zwischen ihnen – einfacher, F "
        "meist etwas kleiner"):
        (
            "Swedish [Verfahren:sg]: each [Lamelle:sg] on its own, without forces between them – "
            "simpler, F usually somewhat smaller"),
    "Suche": "Search",
    "Suchraster {name}: {raster}. Es zählen {zaehlen}.":
        "Search grid {name}: {raster}. Counted: {zaehlen}.",
    "Suchraster {name}: {raster}. Es zählen {zaehlen}; {nicht}.":
        "Search grid {name}: {raster}. Counted: {zaehlen}; {nicht}.",
    "Treibende Kräfte": "Driving forces",
    "Treibende Kräfte, ohne was Wände und Anker halten":
        "Driving forces, without what [Wand:pl] and [Anker:pl] hold",
    (
        "Vereinfacht nach Bishop: die Lamellen stützen einander waagrecht – meist genauer, F etwas"
        " grösser"):
        (
            "Simplified Bishop: the [Lamelle:pl] push against each other horizontally – usually "
            "more accurate, F somewhat larger"),
    "Verhalten": "Behaviour",
    "Veränderliche Lasten": "Variable [Last:pl]",
    "Vier": "Four",
    "Was sie einem Gleitkörper entgegenhält, den sie kreuzt, je Meter eingegeben":
        "What it opposes to [Gleitkörper:a] it crosses, entered per metre",
    "Widerstandsbeiwert": "[Widerstandsbeiwert:Sg]",
    "Widerstandsbeiwert des Geländebruchs": "[Widerstandsbeiwert:Sg] for overall stability",
    (
        "Wände und Anker halten allein, was den Gleitkörper treibt: ΔR_d = {s.halt:.1f} kN/m ≥ E_d"
        " = {s.E:.1f} kN/m."):
        (
            "[Wand:Pl] and [Anker:pl] alone hold what drives the [Gleitkörper:sg]: ΔR_d = "
            "{s.halt:.1f} kN/m ≥ E_d = {s.E:.1f} kN/m."),
    "Zwei": "Two",
    "ein Mittelpunkt": "one centre",
    "im Erdbeben": "with [Erdbeben:sg]",
    "je {len_radien} Radien von {radien[0]:.2f} bis {radien2:.2f} m":
        "{len_radien} radii each, from {radien[0]:.2f} to {radien2:.2f} m",
    "mit den veränderlichen Lasten {faktor}-fach": "with the variable [Last:pl] {faktor} times",
    "ohne Erdbeben": "without [Erdbeben:sg]",
    "ständig": "permanent",
    "teilt c'_k der drainierten Schichten": "divides c'_k of the drained layers",
    "teilt s_u,k der undrainierten Schichten": "divides s_u,k of the undrained layers",
    "teilt tan φ'_k der drainierten Schichten": "divides tan φ'_k of the drained layers",
    "unendlich lange Böschung": "infinitely long [Böschung:sg]",
    "ungünstigere": "more unfavourable",
    "ungünstigste": "most unfavourable",
    (
        "vervielfacht die veränderlichen Lasten; jeder Gleitkörper rechnet auch ohne sie, und das "
        "kleinere F zählt"):
        (
            "multiplies the variable [Last:pl]; each [Gleitkörper:sg] is also calculated without "
            "them, and the smaller F counts"),
    "veränderlich": "variable",
    "{raster.n_x} × {raster.n_y} Mittelpunkte": "{raster.n_x} × {raster.n_y} centres",
    (
        "{s.verfahren.beschriftung} hat nach 100 Schritten kein festes F gefunden – die letzte "
        "Zahl gilt."):
        (
            "{s.verfahren.beschriftung} found no converged F after 100 iterations – the last value"
            " applies."),
    "{satz}, unendlich lange Böschung mit F = {s.F:.2f}.":
        "{satz}, infinitely long [Böschung:sg] with F = {s.F:.2f}.",
    "{self.name}, Polygon": "{self.name}, polygon",
    "{wer} hat nur einen Punkt – eine Linie braucht zwei.":
        "{wer} has only one point – a line needs two.",
    (
        "{wer} läuft bei x = {ort_zurueck} m zurück – senkrecht springen darf die Linie, zurück "
        "laufen nicht: einen Überhang rechnet das Werkzeug nicht."):
        (
            "{wer} runs backwards at x = {ort_zurueck} m – the line may jump vertically but not "
            "run backwards: the tool does not calculate an overhang."),
    (
        "{wer} reicht nicht über die ganze Breite des Schnitts, von x = {ort_x0} bis {ort_x1} m: "
        "{wo}."):
        (
            "{wer} does not cover the full width of the [Schnitt:sg], from x = {ort_x0} to "
            "{ort_x1} m: {wo}."),
    "{wer} steht senkrecht – die Linie muss von einem Rand des Schnitts zum anderen gehen.":
        (
            "{wer} is vertical – the line must run from one [Rand:sg] of the [Schnitt:sg] to the "
            "other."),
    "{wer} trägt nichts – {satz}.": "{wer} carries nothing – {satz}.",
    (
        "{zahlwort} Lastfälle – {liste}. Es zählt der {welcher}, {zaehlt}; für ihn "
        "gelten die Zahlen hier."):
        (
            "{zahlwort} [Lastfall:pl] – {liste}. The {welcher} one counts, {zaehlt}; the"
            " figures here apply to it."),
    "mit": "with",
    "ohne": "without",
    "unendlich lang": "infinitely long",
    "beliebig": "general",
    (
        "Dazu die Bemessungssituation Erdbeben: jede Lamelle trägt waagrecht die Ersatzkraft nach "
        "SIA 267, Gl. (23), die veränderlichen Lasten zählen ψ_2-fach – das kleinere F zählt"):
        (
            "In addition the [Erdbeben:sg] [Bemessung:sg] situation: each [Lamelle:sg] carries the"
            " [Ersatzkraft:sg] horizontally per SIA 267, Eq. (23), the variable [Last:pl] count "
            "with ψ_2 – the smaller F governs"),
    (
        "Ein Hang, der sich ohne Ende gleich fortsetzt: eine Neigung, eine Gleitfläche parallel "
        "dazu und ein Boden – eine Lamelle genügt"):
        (
            "A hillside that continues unchanged without end: one inclination, a [Gleitfläche:sg] "
            "parallel to it and one [Boden:sg] – one [Lamelle:sg] is enough"),
    (
        "Als Dübel unter der Gleitfläche, wie ein Pfahl quer zu seiner Achse: aus dem "
        "Erdwiderstand und dem Biegewiderstand M_Rd, höchstens V_Rd"):
        (
            "As a dowel below the [Gleitfläche:sg], like a [Pfahl:sg] loaded transversely to its "
            "[Achse:sg]: from the [Erdwiderstand:sg] and the [Biegewiderstand:sg] M_Rd, at most "
            "V_Rd"),
    (
        "Eine Böschung oder freie Schwergewichtsmauer mit der grösseren Verschiebung der Tabelle "
        "2, 300 · a_gd/g · S mm, oder eine verankerte Wand, die sich mindestens so weit "
        "verschieben darf"):
        (
            "[Böschung:A] or free-standing gravity [Wand:sg] with the larger [Verschiebung:sg] of "
            "Table 2, 300 · a_gd/g · S mm, or an anchored [Wand:sg] that may move at least as far"),
    (
        "Eine Böschung oder freie Schwergewichtsmauer mit der kleineren Verschiebung der Tabelle "
        "2, 200 · a_gd/g · S mm, oder eine verankerte Wand, die sich 200 bis 300 · a_gd/g · S mm "
        "verschieben darf"):
        (
            "[Böschung:A] or free-standing gravity [Wand:sg] with the smaller [Verschiebung:sg] of"
            " Table 2, 200 · a_gd/g · S mm, or an anchored [Wand:sg] that may move 200 to 300 · "
            "a_gd/g · S mm"),
    (
        "Eine verankerte Wand, die sich weniger als 200 · a_gd/g · S mm verschieben darf, oder "
        "eine Wand, die auf Biegung trägt, abgestützt oder ein Widerlager ist"):
        (
            "An anchored [Wand:sg] that may move less than 200 · a_gd/g · S mm, or a [Wand:sg] "
            "that carries in [Biegung:sg], is propped or is an abutment"),
    (
        "in der Regel 1.0 bis 1.2 – gegen 1.2, wo das Modell den Bruch nur grob trifft oder auf "
        "die Festigkeit empfindlich reagiert"):
        (
            "usually 1.0 to 1.2 – towards 1.2 where the model captures the [Bruch:sg] only roughly"
            " or is sensitive to the strength"),
    (
        "in üblichen Gleitkreisberechnungen 1.5; 2.0 bis 2.5 für grosse Bruchkörper, über 10 m "
        "mächtig oder über 30 m ausgedehnt; 1.0 für kleine wie ein Erddruckkeil"):
        (
            "in usual slip-circle [Berechnung:pl] 1.5; 2.0 to 2.5 for large [Gleitkörper:pl], over"
            " 10 m thick or over 30 m in extent; 1.0 for small ones such as an [Erddruck:sg] wedge"),
    (
        "so zählen die veränderlichen Lasten im Erdbeben: Fahrzeuge unter 3.5 t 0.6, von 3.5 bis "
        "16 t 0.3; Lager 0.8; Wohnen und Büro 0.3"):
        (
            "how the variable [Last:pl] count in the [Erdbeben:sg] situation: vehicles under 3.5 t"
            " 0.6, from 3.5 to 16 t 0.3; storage 0.8; residential and office 0.3"),
    "je ein Radius von {radius:.2f} m": "one radius each of {radius:.2f} m",
    "{mitten}, {je}: {kreise} {kreise:Kreis|Kreise}":
        "{mitten}, {je}: {kreise} {kreise:circle|circles}",
    "ohne die veränderlichen Lasten": "without the variable [Last:pl]",
    "{satz}, {verfahren} mit F = {F:.2f}.": "{satz}, {verfahren} with F = {F:.2f}.",
    "Böschung: {name}": "[Böschung:Sg]: {name}",
    "; mit Bemessungswerten nach {v.verfahren.beschriftung} F = {F}":
        "; with [Bemessungswert:pl] according to {v.verfahren.beschriftung} F = {F}",
    "Am linken Ende": "At the left end",
    "Am rechten Ende": "At the right end",
    "Ausgeschlossene Gleitkreise": "Excluded slip circles",
    "Beiwert der Ersatzkraft des Erdbebens": "Coefficient of the seismic [Ersatzkraft:sg]",
    "Beiwert der waagrechten Ersatzkraft A = k_h · G_k":
        "Coefficient of the horizontal [Ersatzkraft:sg] A = k_h · G_k",
    "Bemessungskriterium des Grenzzustands Typ 3": "[Bemessung:Sg] criterion of limit state type 3",
    "Bishop beginnt mit F = {s.schritte[0]:.4f} nach Fellenius":
        "Bishop starts with F = {s.schritte[0]:.4f} according to Fellenius",
    (
        "Das Erdbeben hebt die Lamelle stärker, als sie auf die Gleitfläche drückt: dort zählt "
        "keine Reibung, N = 0 (mit * markiert) – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The [Erdbeben:sg] lifts the [Lamelle:sg] more than it presses on the "
            "[Gleitfläche:sg]: there no friction counts, N = 0 (marked with *) – by default, not "
            "looked up."),
    "Das Gleitpolygon {self.polygon.name}": "The slip polygon {self.polygon.name}",
    (
        "Das Suchraster {r.name} hat eine einspringende Ecke oder keine Fläche – seine vier Ecken "
        "müssen ein Viereck umschliessen."):
        (
            "The search grid {r.name} has a re-entrant [Ecke:sg] or no area – its four [Ecke:pl] "
            "must enclose a quadrilateral."),
    "Das Suchraster {r.name} hat {n} Ecken – ein Raster ist ein Viereck.":
        "The search grid {r.name} has {n} [Ecke:pl] – a grid is a quadrilateral.",
    (
        "Das freie Wasser sinkt bis dorthin, das Wasser im Boden folgt nicht so rasch. Der "
        "Porenwasserdruck gilt darum vom Gelände an, wo dieses zwischen den beiden Spiegeln liegt;"
        " tiefer vom abgesenkten Spiegel, höher vom Spiegel vor der Absenkung (nach Vorgabe, nicht"
        " nachgeschlagen). Gerechnet ist nur der Zustand nach der Absenkung."):
        (
            "The free water drops to that level, the water in the [Boden:sg] does not follow as quickly."
            " The pore water pressure therefore applies from the terrain surface where it lies "
            "between the two levels; lower down from the drawn-down level, higher up from the "
            "level before the drawdown (by default, not looked up). Only the state after the "
            "drawdown is calculated."),
    (
        "Den Korrekturfaktor f_0 nach Bild 9.1.16 des Buchs, der abschätzt, was das vereinfachte "
        "Verfahren an Kräften zwischen den Lamellen weglässt, setzt das Werkzeug nicht ein – nach "
        "Vorgabe, nicht nachgeschlagen: er hebt F um einige Prozent, ohne ihn liegt F auf der "
        "sicheren Seite."):
        (
            "The tool does not apply the correction factor f_0 from Fig. 9.1.16 of the book, which"
            " estimates the forces between the [Lamelle:pl] that the simplified [Verfahren:sg] "
            "omits – by default, not looked up: it raises F by a few percent; without it, F is on "
            "the safe side."),
    (
        "Den lotrechten Anteil lässt das Werkzeug weg, wie es SIA 267:2013, 7.5.2.1 in der Regel "
        "erlaubt. Der Widerstand zählt wie ohne Erdbeben, mit denselben Partialfaktoren und "
        "demselben γ_R (7.5.3.1)."):
        (
            "The tool omits the vertical component, as SIA 267:2013, 7.5.2.1 generally permits. "
            "The [Widerstand:sg] counts as without [Erdbeben:sg], with the same [Partialfaktor:pl]"
            " and the same γ_R (7.5.3.1)."),
    "Der Anker {a.name} hat keine Länge – er braucht einen Kopf und ein Ende.":
        "The [Anker:sg] {a.name} has no length – it needs a head and an end.",
    "Der Anker {a.name} hält nichts: {h.grund}.":
        "The [Anker:sg] {a.name} holds nothing: {h.grund}.",
    (
        "Der Anker {a.name}: R_d = min(γ_A · P_0; R_k / γ_M) = min({gamma_P:.1f}; "
        "{R_durch_gamma:.1f}) = {a.R_d:.1f} kN, je Meter R_d / s = {a.je_meter:.1f} kN/m. Die "
        "Gleitfläche kreuzt ihn c = {h.c:.2f} m hinter dem Kopf, {wo}, T = {h.T:.1f} kN/m. Er hält"
        " ΔR_d = {delta_R} kN/m, {wie}."):
        (
            "The [Anker:sg] {a.name}: R_d = min(γ_A · P_0; R_k / γ_M) = min({gamma_P:.1f}; "
            "{R_durch_gamma:.1f}) = {a.R_d:.1f} kN, per metre R_d / s = {a.je_meter:.1f} kN/m. The"
            " [Gleitfläche:sg] crosses it c = {h.c:.2f} m behind the head, {wo}, T = {h.T:.1f} "
            "kN/m. It holds ΔR_d = {delta_R} kN/m, {wie}."),
    (
        "Der Boden über der Gleitfläche gleitet parallel zum Hang. Weil sich dieser ohne Ende "
        "gleich fortsetzt, drücken die Nachbarn von beiden Seiten gleich auf jede Lamelle, und "
        "ihre Kräfte heben sich auf: eine Lamelle genügt, und jedes Verfahren gäbe dasselbe. Sie "
        "hält, solange ihr Scherwiderstand längs der Gleitfläche nicht kleiner ist als die Kraft, "
        "die sie hangabwärts treibt. F sagt, durch wie viel sich die Festigkeit noch teilen "
        "liesse, bis sie rutscht; mit den Bemessungswerten der Festigkeit ist R_d = F · E_d / γ_R,"
        " der Erfüllungsgrad also F / γ_R."):
        (
            "The [Boden:sg] above the [Gleitfläche:sg] slides parallel to the hillside. Because the "
            "hillside continues unchanged without end, the neighbours press equally on each "
            "[Lamelle:sg] from both sides, and their forces cancel out: one [Lamelle:sg] is "
            "enough, and every [Verfahren:sg] would give the same. It holds as long as its "
            "[Schub:sg] [Widerstand:sg] along the [Gleitfläche:sg] is not smaller than the force "
            "driving it downhill. F states by how much the strength could still be divided before "
            "it slides; with the [Bemessungswert:pl] of the strength, R_d = F · E_d / γ_R, so the "
            "[Erfüllungsgrad:sg] is F / γ_R."),
    "Der Geländebruch braucht mindestens einen Gleitkreis, ein Gleitpolygon oder ein Raster.":
        "Overall stability needs at least one slip circle, slip polygon or grid.",
    "Der Gleitkreis {self.kreis.name}": "The slip circle {self.kreis.name}",
    "Der Gleitkörper reicht von x = {ein} bis {aus} m und rutscht nach links; {n} Lamellen.":
        (
            "The [Gleitkörper:sg] extends from x = {ein} to {aus} m and slides to the left; {n} "
            "[Lamelle:pl]."),
    "Der Gleitkörper reicht von x = {ein} bis {aus} m und rutscht nach rechts; {n} Lamellen.":
        (
            "The [Gleitkörper:sg] extends from x = {ein} to {aus} m and slides to the right; {n} "
            "[Lamelle:pl]."),
    "Der Grundwasserspiegel liegt nicht über der Gleitfläche: z_1 = t = {t} m, z_2 = 0.":
        (
            "The [Grundwasserspiegel:sg] does not lie above the [Gleitfläche:sg]: z_1 = t = {t} m,"
            " z_2 = 0."),
    "Der Grundwasserspiegel {w.name}": "The [Grundwasserspiegel:sg] {w.name}",
    "Der Polygonzug geht durch {punkte}, x und y in m.":
        "The polyline passes through {punkte}, x and y in m.",
    (
        "Der Verankerungskörper des Ankers {a.name} ist mit l_v = {a.l_v:.2f} m länger als der "
        "Anker mit {a.laenge:.2f} m – l_v kürzer wählen oder den Anker länger zeichnen."):
        (
            "The anchor body of the [Anker:sg] {a.name}, with l_v = {a.l_v:.2f} m, is longer than "
            "the [Anker:sg] with {a.laenge:.2f} m – choose a shorter l_v or draw the [Anker:sg] "
            "longer."),
    "Die Absenkung {w.name}": "The drawdown {w.name}",
    "Die Böschung rechnet nicht: {erste.text}":
        "The [Böschung:sg] does not calculate: {erste.text}",
    (
        "Die Last {l.name} hat keine Breite: sie liegt lotrecht auf dem Gelände zwischen den x "
        "ihrer Enden – die Enden nebeneinander zeichnen, nicht übereinander."):
        (
            "The [Last:sg] {l.name} has no width: it acts vertically on the terrain surface "
            "between the x of its ends – draw the ends side by side, not one above the other."),
    "Die Schicht {s.name}": "The layer {s.name}",
    (
        "Die Suche verschob dann mit einem Simplex wie beim Kreis beide Enden längs des Geländes "
        "und die Punkte dazwischen lotrecht, solange der Zug nach unten gewölbt blieb – nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "The search then used a simplex, as for the circle, to move both ends along the "
            "terrain surface and the points in between vertically, as long as the polyline "
            "remained convex downwards – by default, not looked up."),
    (
        "Ein Gleitkörper auf einem Kreis dreht sich um dessen Mittelpunkt; einer auf einem "
        "Polygonzug gleitet, ohne zu drehen, und nach Janbu zählen dort die waagrechten Kräfte. "
        "Jeder hält, solange die Kräfte, die ihn treiben, nicht grösser sind als der "
        "Scherwiderstand längs der Gleitfläche. F sagt, durch wie viel sich die Festigkeit noch "
        "teilen liesse, bis er rutscht; mit den Bemessungswerten der Festigkeit ist R_d = F · E_d "
        "/ γ_R, der Erfüllungsgrad also F / γ_R."):
        (
            "[Gleitkörper:A] on a circle rotates about its centre; one on a polyline slides "
            "without rotating, and according to Janbu the horizontal forces count there. Each "
            "holds as long as the forces driving it are not greater than the [Schub:sg] "
            "[Widerstand:sg] along the [Gleitfläche:sg]. F states by how much the strength could "
            "still be divided before it slides; with the [Bemessungswert:pl] of the strength, R_d "
            "= F · E_d / γ_R, so the [Erfüllungsgrad:sg] is F / γ_R."),
    (
        "Eine Böschung im Schnitt, eben gerechnet: je Meter quer zum Schnitt. Jede Schicht ist "
        "durch die Linie ihrer Oberkante gezeichnet und reicht bis zur nächsten Linie darunter, "
        "die unterste ohne Ende; die oberste Linie ist das Gelände."):
        (
            "[Böschung:A] in [Schnitt:sg], calculated in plane: per metre transverse to the "
            "[Schnitt:sg]. Each layer is drawn by the line of its top surface and extends to the "
            "next line below, the lowest one without end; the topmost line is the terrain surface."),
    "Eine Lamelle der unendlich langen Böschung":
        "[Lamelle:A] of the infinitely long [Böschung:sg]",
    "Eine Lamelle, Δx = {dx} m breit, ihre Sohle Δl = Δx / cos α = {dl} m lang.":
        "[Lamelle:A], Δx = {dx} m wide, its base Δl = Δx / cos α = {dl} m long.",
    (
        "Eine unendlich lange Böschung: ein Hang, der sich nach beiden Seiten ohne Ende gleich "
        "fortsetzt, eben gerechnet je Meter quer zum Schnitt. Die Gleitfläche liegt parallel zum "
        "Gelände; Tiefen gelten lotrecht. Lasten, Wände und Anker hat er keine, Wasser strömt nur "
        "parallel zum Hang – nach Vorgabe, nicht nachgeschlagen: wo es anders ist, zeichnet man "
        "die Böschung."):
        (
            "An infinitely long [Böschung:sg]: a hillside that continues unchanged without end on "
            "both sides, calculated in plane per metre transverse to the [Schnitt:sg]. The "
            "[Gleitfläche:sg] lies parallel to the terrain surface; depths are measured "
            "vertically. It has no [Last:pl], [Wand:pl] or [Anker:pl], and water flows only "
            "parallel to the hillside – by default, not looked up: where it is otherwise, one "
            "draws the [Böschung:sg]."),
    "Einwirkung gegen Widerstand": "[Einwirkung:Sg] against [Widerstand:sg]",
    "Erdbeschleunigung, wie beim Eigengewicht":
        "Acceleration due to gravity, as for the [Eigengewicht:sg]",
    "Erdwiderstand vor einer Wand unter der Gleitfläche, je Meter":
        "[Erdwiderstand:Sg] in front of [Wand:a] below the [Gleitfläche:sg], per metre",
    "Es zählt der ungünstigere, {lastfall}; für ihn gelten die Zahlen hier.":
        "The more unfavourable one counts, {lastfall}; the figures here apply to it.",
    "Gleitkreise von Hand": "Slip circles by hand",
    "Gleitpolygone von Hand": "Slip polygons by hand",
    "Hebelarm um den Mittelpunkt a = {a} m": "[Hebelarm:Sg] about the centre a = {a} m",
    (
        "Im Erdbeben rechnet jeder Gleitkörper zusätzlich so: jede Lamelle trägt waagrecht A, in "
        "der Richtung, in die er rutscht – k_h · G im Schwerpunkt ihres Bodens, k_h · V_A am "
        "Gelände, V_A die Lasten auf ihr ohne das Wasser über dem Gelände. Beim Kreis zählt ihr "
        "Moment um den Mittelpunkt, A · a_A / R. Bishop und Janbu halten jede Lamelle lotrecht im "
        "Gleichgewicht, dort treibt A nur; nach Fellenius zählt A auch quer zur Gleitfläche."):
        (
            "With [Erdbeben:sg], each [Gleitkörper:sg] is additionally calculated as follows: each"
            " [Lamelle:sg] carries A horizontally, in the direction in which it slides – k_h · G "
            "at the [Schwerpunkt:sg] of its [Boden:sg], k_h · V_A at the terrain surface, V_A being the "
            "[Last:pl] on it without the water above the terrain surface. For the circle, its "
            "[Moment:sg] about the centre counts, A · a_A / R. Bishop and Janbu keep each "
            "[Lamelle:sg] in vertical [Gleichgewicht:sg], where A only drives; according to "
            "Fellenius, A also counts transverse to the [Gleitfläche:sg]."),
    (
        "Im Erdbeben trägt die Lamelle waagrecht A, hangabwärts: ihr Gewicht mal k_h. Längs der "
        "Gleitfläche treibt A mit A · cos α, quer mindert es den Druck auf sie um A · sin α. Weil "
        "sich die Kräfte zwischen den Lamellen aufheben, gilt das genau."):
        (
            "With [Erdbeben:sg], the [Lamelle:sg] carries A horizontally, downhill: its weight "
            "times k_h. Along the [Gleitfläche:sg], A drives with A · cos α; transverse to it, it "
            "reduces the pressure on it by A · sin α. Because the forces between the [Lamelle:pl] "
            "cancel out, this is exact."),
    (
        "Im Erdbeben trägt die Lamelle waagrecht die Ersatzkraft A = k_h · G_k, hangabwärts: ihr "
        "Boden, unter dem Grundwasser gesättigt."):
        (
            "With [Erdbeben:sg], the [Lamelle:sg] carries the [Ersatzkraft:sg] A = k_h · G_k "
            "horizontally, downhill: its [Boden:sg], saturated below the [Grundwasser:sg]."),
    (
        "Im Erdbeben trägt jede Lamelle waagrecht die Ersatzkraft A = k_h · G_k, in der Richtung, "
        "in die der Gleitkörper rutscht: ihr Boden, unter dem Grundwasser gesättigt, und die "
        "Lasten auf ihr, die veränderlichen ψ_2-fach; das Wasser über dem Gelände schwingt nicht "
        "mit (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "With [Erdbeben:sg], each [Lamelle:sg] carries the [Ersatzkraft:sg] A = k_h · G_k "
            "horizontally, in the direction in which the [Gleitkörper:sg] slides: its [Boden:sg], "
            "saturated below the [Grundwasser:sg], and the [Last:pl] on it, the variable ones ψ_2 "
            "times; the water above the terrain surface does not oscillate with it (by default, "
            "not looked up)."),
    (
        "Im Raster am ungünstigsten: Mittelpunkt bei x = {x} m, y = {y} m, Radius R = {r:.2f} m, F"
        " = {F}."):
        (
            "Most unfavourable in the grid: centre at x = {x} m, y = {y} m, radius R = {r:.2f} m, "
            "F = {F}."),
    (
        "Im Suchraster {name} liegt der ungünstigste Kreis am Rand: {wo}. Ausserhalb kann ein "
        "ungünstigerer liegen – das Raster verschieben oder grösser wählen."):
        (
            "In the search grid {name}, the most unfavourable circle lies at the [Rand:sg]: {wo}. "
            "A more unfavourable one may lie outside – move the grid or make it larger."),
    "Im Suchraster {name} zählt keiner der {anzahl} Kreise: {gruende}.":
        "In the search grid {name}, none of the {anzahl} circles counts: {gruende}.",
    "Janbu beginnt mit n_α = 1, F = {s.schritte[0]:.4f},":
        "Janbu starts with n_α = 1, F = {s.schritte[0]:.4f},",
    (
        "Je Meter Böschung zählt R_d / s, s der Abstand der Anker. Kreuzt die Gleitfläche den "
        "Verankerungskörper, zählt die Kraft linear weniger, bis null an seinem Ende "
        "({REFERENZ_VERANKERUNG}). Ein Anker hält, was seine Kraft T am Kopf vom Treiben abzieht: "
        "beim Kreis ihr Moment um den Mittelpunkt durch R, nach Janbu ihre waagrechte Kraft und "
        "ihre lotrechte mal tan α. Die Reibung, die sie quer zur Gleitfläche weckt, zählt nicht – "
        "nach Vorgabe, nicht nachgeschlagen, auf der sicheren Seite."):
        (
            "Per metre of [Böschung:sg], R_d / s counts, s being the spacing of the [Anker:pl]. If"
            " the [Gleitfläche:sg] crosses the anchor body, the force counts linearly less, down "
            "to zero at its end ({REFERENZ_VERANKERUNG}). [Anker:A] holds what its force T at the "
            "head subtracts from the driving: for the circle its [Moment:sg] about the centre "
            "divided by R, according to Janbu its horizontal force and its vertical force times "
            "tan α. The friction it mobilises transverse to the [Gleitfläche:sg] does not count – "
            "by default, not looked up, on the safe side."),
    (
        "Jeder Gleitkörper, der mit der Hälfte seiner Fläche oder mehr in dem eines "
        "ausgeschlossenen Kreises liegt, fällt aus der Suche."):
        (
            "Every [Gleitkörper:sg] that lies with half of its area or more within that of an "
            "excluded circle drops out of the search."),
    "Kreise nach {kreise}, Polygone nach {janbu}":
        "Circles according to {kreise}, polygons according to {janbu}",
    "Lamellen von {name}, {s.verfahren.beschriftung}":
        "[Lamelle:Pl] of {name}, {s.verfahren.beschriftung}",
    "Lasten auf dem Gelände": "[Last:Pl] on the terrain surface",
    "Mittelpunkt bei x = {x} m, y = {y} m, Radius R = {r:.2f} m.":
        "Centre at x = {x} m, y = {y} m, radius R = {r:.2f} m.",
    (
        "Noch keine Schicht – ihre Oberkante mit dem Werkzeug «Schicht» zeichnen, von einem Rand "
        "des Schnitts zum anderen."):
        (
            "No layer yet – draw its top surface with the “Layer” tool, from one [Rand:sg] of the "
            "[Schnitt:sg] to the other."),
    "Ohne Grundwasser.": "Without [Grundwasser:sg].",
    "Ohne Kreis aus dem Suchraster {raster.name} sucht es kein Gleitpolygon.":
        (
            "Without a circle from the search grid {raster.name}, it does not search for a slip "
            "polygon."),
    "Ohne Suche: es gilt der ungünstigste Kreis des Rasters.":
        "Without search: the most unfavourable circle of the grid applies.",
    "Ohne Wasser: z_1 = t = {t} m, z_2 = 0.": "Without water: z_1 = t = {t} m, z_2 = 0.",
    "Rasch abgesenkt auf {spiegel}: {ABSENKUNG}": "Rapidly drawn down to {spiegel}: {ABSENKUNG}",
    "Scherwiderstand der Lamelle": "[Schub:Sg] [Widerstand:sg] of the [Lamelle:sg]",
    "Scherwiderstand der Lamellen": "[Schub:Sg] [Widerstand:sg] of the [Lamelle:pl]",
    "Scherwiderstand längs der Gleitfläche, R aus der Tabelle durch γ_R":
        "[Schub:Sg] [Widerstand:sg] along the [Gleitfläche:sg], R from the table divided by γ_R",
    "Schwedische Methode nach Fellenius": "Swedish [Verfahren:sg] according to Fellenius",
    "Sicherheit der unendlich langen Böschung": "Safety of the infinitely long [Böschung:sg]",
    "Sie rechnete {n} Kreise und fand F = {F}.":
        "It calculated {n} {n:circle|circles} and found F = {F}.",
    "Sie rechnete {n} Polygonzüge und fand F = {F}.":
        "It calculated {n} {n:polyline|polylines} and found F = {F}.",
    (
        "Unter der Gleitfläche wirkt eine Wand wie ein Dübel, frei drehbar an ihr: S_d ist ihr "
        "leichtester Bruch – sie dreht sich als Ganzes, knickt in einem Gelenk, wo das Moment M_Rd"
        " erreicht, oder verschiebt sich. e_p und e_a nach Rankine, ohne Wandreibung, mit γ_M = "
        "{GAMMA_M:.1f} und η = {ETA:.1f}, aus dem Boden auf der Seite, auf die der Gleitkörper "
        "rutscht; die Tiefen zählen lotrecht ab dem Gelände dort – nach Vorgabe, nicht "
        "nachgeschlagen. Mit langem Fuss und gleichförmigem p_d ist S_d = √(2 · p_d · M_Rd), wie "
        "im Buch. Von Hand eingegeben ist ΔR_d = R_d."):
        (
            "Below the [Gleitfläche:sg], [Wand:a] acts like a dowel, free to rotate at it: S_d is "
            "its easiest [Bruch:sg] – it rotates as a whole, kinks at [Gelenk:a] where the "
            "[Moment:sg] reaches M_Rd, or moves. e_p and e_a according to Rankine, without "
            "interface friction, with γ_M = {GAMMA_M:.1f} and η = {ETA:.1f}, from the [Boden:sg] on the "
            "side towards which the [Gleitkörper:sg] slides; depths are measured vertically from "
            "the terrain surface there – by default, not looked up. With a long toe and uniform "
            "p_d, S_d = √(2 · p_d · M_Rd), as in the book. Entered by hand, ΔR_d = R_d."),
    (
        "V ist alles, was auf einer Lamelle lastet: das Wasser über dem Gelände, die ständigen "
        "Lasten 1.0-fach und die veränderlichen γ_Q-fach, im Erdbeben ψ_2-fach. Ist ein "
        "Gleitkörper ohne die veränderlichen ungünstiger, zählt dieser Lastfall – alle zusammen "
        "oder keine, nach Vorgabe, nicht nachgeschlagen."):
        (
            "V is everything that bears on [Lamelle:a]: the water above the terrain surface, the "
            "permanent [Last:pl] 1.0 times and the variable ones γ_Q times, with [Erdbeben:sg] ψ_2"
            " times. If [Gleitkörper:a] is more unfavourable without the variable ones, this "
            "[Lastfall:sg] counts – all together or none, by default, not looked up."),
    (
        "V ist alles, was auf einer Lamelle lastet: das Wasser über dem Gelände, die ständigen "
        "Lasten 1.0-fach und die veränderlichen γ_Q-fach. Ist ein Gleitkörper ohne die "
        "veränderlichen ungünstiger, zählt dieser Lastfall – alle zusammen oder keine, nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "V is everything that bears on [Lamelle:a]: the water above the terrain surface, the "
            "permanent [Last:pl] 1.0 times and the variable ones γ_Q times. If [Gleitkörper:a] is "
            "more unfavourable without the variable ones, this [Lastfall:sg] counts – all together"
            " or none, by default, not looked up."),
    (
        "Vereinfacht nach Janbu: der Körper gleitet, ohne zu drehen, die Lamellen stützen einander"
        " waagrecht – für Gleitpolygone"):
        (
            "Simplified Janbu: the body slides without rotating, the [Lamelle:pl] push against "
            "each other horizontally – for slip polygons"),
    "Vereinfachtes Verfahren nach Bishop": "Simplified [Verfahren:sg] according to Bishop",
    "Vereinfachtes Verfahren nach Janbu": "Simplified [Verfahren:sg] according to Janbu",
    "Verhaltensbeiwert, wie gewählt": "[Verhaltensbeiwert:Sg], as chosen",
    (
        "Vom Kreis aus, den das Suchraster {raster.name} fand, fand die Suche kein Gleitpolygon, "
        "das zählt."):
        (
            "Starting from the circle found by the search grid {raster.name}, the search found no "
            "slip polygon that counts."),
    (
        "Vom Kreis aus, den das Suchraster {s.raster.name} fand – nach {v.verfahren.beschriftung} "
        "F = {F} –, beginnt ein Polygonzug durch seine Enden im Gelände und {ECKEN} Punkte auf "
        "seinem Bogen, gleich weit auseinander: {start}."):
        (
            "Starting from the circle found by the search grid {s.raster.name} – according to "
            "{v.verfahren.beschriftung} F = {F} –, a polyline begins through its ends at the "
            "terrain surface and {ECKEN} points on its arc, equally spaced: {start}."),
    (
        "Von dort suchte ein Simplex nach Nelder und Mead weiter: vier Kreise, deren ungünstigster"
        " immer wieder durch einen besseren ersetzt wird, bis sie weniger als {fein:.0f} mm "
        "auseinander liegen; danach noch einmal vom besten aus, halb so weit – nach Vorgabe, nicht"
        " nachgeschlagen. So ändern sich Mittelpunkt und Radius gemeinsam."):
        (
            "From there, a Nelder–Mead simplex continued the search: four circles, the most "
            "unfavourable of which is repeatedly replaced by a better one until they are less than"
            " {fein:.0f} mm apart; then once more from the best one, half as far – by default, not"
            " looked up. In this way centre and radius change together."),
    "Waagrechte Ersatzkraft einer Lamelle im Erdbeben":
        "Horizontal [Ersatzkraft:sg] of [Lamelle:a] with [Erdbeben:sg]",
    "Was Wände und Anker halten": "What [Wand:pl] and [Anker:pl] hold",
    "Was Wände und Anker halten, Summe ihrer ΔR_d":
        "What [Wand:pl] and [Anker:pl] hold, sum of their ΔR_d",
    "Was den Gleitkörper längs der Gleitfläche treibt":
        "What drives the [Gleitkörper:sg] along the [Gleitfläche:sg]",
    "Was den Gleitkörper waagrecht treibt, nach Janbu":
        "What drives the [Gleitkörper:sg] horizontally, according to Janbu",
    "Was die Lamelle längs der Gleitfläche treibt, T aus der Tabelle":
        "What drives the [Lamelle:sg] along the [Gleitfläche:sg], T from the table",
    "Was ein Anker hält, wenn das Tragwerk versagt, ehe er ganz gedehnt ist":
        "What [Anker:a] holds if the [Tragwerk:sg] fails before it is fully elongated",
    "Was eine Wand hält: der kleinere Widerstand von Boden und Wand":
        "What [Wand:a] holds: the smaller [Widerstand:sg] of [Boden:sg] and [Wand:sg]",
    "Wände und Anker wie im Nachweis": "[Wand:Pl] and [Anker:pl] as in the [Nachweis:sg]",
    "auf y = {y} m": "at y = {y} m",
    (
        "c und tan φ sind die Bemessungswerte der Schicht an der Sohle der Lamelle: drainiert c'_k"
        " / γ_c und tan φ'_k / γ_φ, undrainiert s_u,k / γ_cu und φ = 0, dort ohne "
        "Porenwasserdruck. Ohne Wand und Anker ist ΔR_d = 0."):
        (
            "c and tan φ are the [Bemessungswert:pl] of the layer at the base of the [Lamelle:sg]:"
            " drained c'_k / γ_c and tan φ'_k / γ_φ, undrained s_u,k / γ_cu and φ = 0, there "
            "without pore water pressure. Without [Wand:sg] and [Anker:sg], ΔR_d = 0."),
    "den Lamellen {nummern}": "[Lamelle:pl] {nummern}",
    "denn er liegt in einem ausgeschlossenen Gleitkörper":
        "because it lies in an excluded [Gleitkörper:sg]",
    "denn er reicht nicht t_min = {t_min:.2f} m tief":
        "because it does not reach t_min = {t_min:.2f} m deep",
    "denn er schneidet keinen Gleitkörper aus": "because it does not cut out any [Gleitkörper:sg]",
    "die Gleitfläche kreuzt sie nicht": "the [Gleitfläche:sg] does not cross it",
    "die Linie beginnt erst bei x = {ort_linie_x0} m":
        "the line only begins at x = {ort_linie_x0} m",
    "die Linie endet schon bei x = {ort_linie_x1} m":
        "the line already ends at x = {ort_linie_x1} m",
    "die Linie reicht nur von x = {ort_linie_x0} bis {ort_linie_x1} m":
        "the line only extends from x = {ort_linie_x0} to {ort_linie_x1} m",
    "dreht sich unter der Gleitfläche als Ganzes, um einen Punkt {lage} m unter ihr":
        "rotates as a whole below the [Gleitfläche:sg], about a point {lage} m below it",
    (
        "endet unter dem Gelände – der Gleitkörper wäre offen: seine Enden müssen auf oder über "
        "dem Gelände liegen"):
        (
            "ends below the terrain surface – the [Gleitkörper:sg] would be open: its ends must "
            "lie on or above the terrain surface"),
    "er liegt ganz im Gleitkörper": "it lies entirely within the [Gleitkörper:sg]",
    "er zählt nicht, {suche.grund_start}": "it does not count, {suche.grund_start}",
    "gegen die Richtung der Bewegung": "against the direction of movement",
    "gesucht": "searched",
    "hat keinen Punkt – ein Polygonzug braucht zwei": "has no point – a polyline needs two",
    "hat nur einen Punkt – ein Polygonzug braucht zwei":
        "has only one point – a polyline needs two",
    "hat unter der Gleitfläche keinen Boden vor sich":
        "has no [Boden:sg] in front of it below the [Gleitfläche:sg]",
    "ihr Moment um den Mittelpunkt durch R": "its [Moment:sg] about the centre divided by R",
    "ihre Kraft waagrecht und lotrecht mal tan α":
        "its force horizontally and vertically times tan α",
    "im Erdbeben, die Lasten wie im Nachweis":
        "with [Erdbeben:sg], the [Last:pl] as in the [Nachweis:sg]",
    "im Verankerungskörper: es zählt der Anteil (L − c) / l_v = {h.anteil:.2f}":
        "in the anchor body: the fraction (L − c) / l_v = {h.anteil:.2f} counts",
    "in die Richtung der Bewegung": "in the direction of movement",
    "in einem Riss": "in a [Riss:sg]",
    "knickt in einem Gelenk {lage} m unter der Gleitfläche":
        "kinks at [Gelenk:a] {lage} m below the [Gleitfläche:sg]",
    (
        "läuft bei x = {x} m zurück – senkrecht springen darf es, zurück laufen nicht: der "
        "Gleitkörper läge sonst doppelt über ihm"):
        (
            "runs backwards at x = {x} m – it may jump vertically, but not run backwards: "
            "otherwise the [Gleitkörper:sg] would lie twice above it"),
    "nach Janbu F = {F}": "according to Janbu F = {F}",
    "reicht über den Rand des Schnitts hinaus": "extends beyond the [Rand:sg] of the [Schnitt:sg]",
    "schneidet das Gelände an mehr als zwei Stellen – der Gleitkörper zerfiele in Teile":
        (
            "intersects the terrain surface at more than two points – the [Gleitkörper:sg] would "
            "break into parts"),
    "schneidet das Gelände nicht": "does not intersect the terrain surface",
    "sein Kopf liegt nicht am Gleitkörper": "its head does not lie on the [Gleitkörper:sg]",
    "sein Mittelpunkt auf einer Seite des Rasters": "its centre on one side of the grid",
    "sein Radius der grösste": "its radius the largest",
    "sein Radius der kleinste": "its radius the smallest",
    (
        "tritt höher als sein Mittelpunkt aus dem Gelände – der Mittelpunkt muss höher liegen oder"
        " der Radius kleiner sein"):
        (
            "exits the terrain surface higher than its centre – the centre must lie higher or the "
            "radius be smaller"),
    "verschiebt sich als Ganzes": "moves as a whole",
    "vor dem Verankerungskörper: es zählt die ganze Kraft":
        "in front of the anchor body: the whole force counts",
    (
        "z_1 ist der Teil der Lamelle über dem Grundwasserspiegel, z_2 der darunter, zusammen die "
        "Tiefe t der Gleitfläche; ohne Wasser ist z_2 = 0. Das Wasser strömt parallel zum Hang und"
        " drückt mit U auf die Sohle. c und tan φ sind die Bemessungswerte des Bodens: drainiert "
        "c'_k / γ_c und tan φ'_k / γ_φ, undrainiert s_u,k / γ_cu und φ = 0, dort ohne U: totale "
        "Spannungen. Wände und Anker hat der Hang keine: ΔR_d = 0."):
        (
            "z_1 is the part of the [Lamelle:sg] above the [Grundwasserspiegel:sg], z_2 the part "
            "below it, together the depth t of the [Gleitfläche:sg]; without water, z_2 = 0. The "
            "water flows parallel to the hillside and presses on the base with U. c and tan φ are "
            "the [Bemessungswert:pl] of the [Boden:sg]: drained c'_k / γ_c and tan φ'_k / γ_φ, undrained"
            " s_u,k / γ_cu and φ = 0, there without U: total [Spannung:pl]. The hillside has no "
            "[Wand:pl] or [Anker:pl]: ΔR_d = 0."),
    "zwischen y = {von} und {bis} m": "between y = {von} and {bis} m",
    (
        "{am_ende} steht Wasser {wo}, {hoehe} m hoch über der Gleitfläche, und drückt waagrecht "
        "mit H = {w.H:.1f} kN/m, angreifend auf y = {y} m, {wie}."):
        (
            "{am_ende}, water stands {wo}, {hoehe} m high above the [Gleitfläche:sg], and presses "
            "horizontally with H = {w.H:.1f} kN/m, acting at y = {y} m, {wie}."),
    "{beginn} und setzt ein, bis sich F um weniger als 0.0001 ändert: {folge}.":
        "{beginn} and substitutes until F changes by less than 0.0001: {folge}.",
    "{d.tiefe:.2f} m unter dem Gelände vor ihr":
        "{d.tiefe:.2f} m below the terrain surface in front of it",
    "{hoehe:.2f} m über dem Gelände vor ihr":
        "{hoehe:.2f} m above the terrain surface in front of it",
    (
        "{kreuzt}, {tief}. Als Dübel bricht sie am leichtesten so: sie {d.art}, S_d = "
        "{d.bruch.H:.1f} kN/m. Mit V_Rd = {w.V_Rd:.1f} kN/m hält sie ΔR_d = min(S_d; V_Rd) = "
        "{h.delta_R:.1f} kN/m."):
        (
            "{kreuzt}, {tief}. As a dowel, it fails most easily as follows: it {d.art}, S_d = "
            "{d.bruch.H:.1f} kN/m. With V_Rd = {w.V_Rd:.1f} kN/m it holds ΔR_d = min(S_d; V_Rd) = "
            "{h.delta_R:.1f} kN/m."),
    "{kreuzt}, {tief}. Sie {OHNE_BODEN}: ΔR_d = 0.": "{kreuzt}, {tief}. It {OHNE_BODEN}: ΔR_d = 0.",
    "{kreuzt}. Ihr Widerstand ist von Hand eingegeben: ΔR_d = R_d = {w.R_d:.1f} kN/m.":
        "{kreuzt}. Its [Widerstand:sg] is entered by hand: ΔR_d = R_d = {w.R_d:.1f} kN/m.",
    "{n} liegen zur Hälfte oder mehr in einem ausgeschlossenen":
        "{n} {n:lies|lie} half or more within an excluded one",
    "{n} reichen weniger tief als t_min = {t_min:.2f} m":
        "{n} {n:reaches|reach} less deep than t_min = {t_min:.2f} m",
    "{n} schneiden keinen Gleitkörper": "{n} {n:cuts|cut} out no [Gleitkörper:sg]",
    "{titel}, dazu H des Wassers an den Enden, gegen die Bewegung negativ":
        "{titel}, plus H of the water at the ends, negative against the movement",
    "{titel}, dazu H · a / R des Wassers an den Enden":
        "{titel}, plus H · a / R of the water at the ends",
    "{verfahren}, Festigkeit mit Bemessungswerten":
        "{verfahren}, strength with [Bemessungswert:pl]",
    "{verfahren}, Festigkeit mit Bemessungswerten, auch im Erdbeben":
        "{verfahren}, strength with [Bemessungswert:pl], also with [Erdbeben:sg]",
    "{wer} {grund}.": "{wer} {grund}.",
    "Über dem Grundwasserspiegel z_1 = t_w = {z_1} m, darunter z_2 = t − t_w = {z_2} m.":
        (
            "Above the [Grundwasserspiegel:sg] z_1 = t_w = {z_1} m, below it z_2 = t − t_w = {z_2}"
            " m."),
    "über dem Gelände": "above the terrain surface",
    "Scherwiderstand längs der Gleitfläche, Summe der Spalte R_i durch γ_R":
        "[Schub:Sg] [Widerstand:sg] along the [Gleitfläche:sg], sum over R_i divided by γ_R",
    "Treibende Kräfte, waagrecht, Summe der Spalte (G + V) · tan α":
        "Driving forces, horizontal, sum over (G + V) · tan α",
    "Zur Auskunft: mit charakteristischen Werten der Festigkeit F = {F} (im Erdbeben).":
        (
            "For information: with [charakteristischer Wert:pl] of the strength F = {F} (with "
            "[Erdbeben:sg])."),
    "Zur Auskunft: mit charakteristischen Werten der Festigkeit F = {F} ({wie}){anderes}.":
        (
            "For information: with [charakteristischer Wert:pl] of the strength F = {F} "
            "({wie}){anderes}."),
    "Zur Auskunft: mit charakteristischen Werten der Festigkeit F = {F}.":
        "For information: with [charakteristischer Wert:pl] of the strength F = {F}.",
    (
        "Zur Auskunft: mit charakteristischen Werten der Festigkeit und der Lasten F = {F} "
        "({wie}){anderes}."):
        (
            "For information: with [charakteristischer Wert:pl] of the strength and of the "
            "[Last:pl] F = {F} ({wie}){anderes}."),
    "{titel} und der Spalte A": "{titel} and over A",
    "{titel} und der Spalte A · a_A / R": "{titel} and over A · a_A / R",
    "Treibende Scherkräfte, Summe der Spalte (G + V) · sin α":
        "Driving [Schub:sg] forces, sum over (G + V) · sin α",
    "ohne|wasser": "none",
    "hangparallel": "parallel to the [Böschung:sg]",
    "Der Hang": "The hillside",
}
