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
    "Der Boden": "The soil",
    (
        "Der Boden ist gesättigt mit γ_g = {gamma_g:.1f} kN/m³ nicht schwerer als das Wasser mit "
        "γ_w = {gamma_w:.1f} kN/m³ – unter dem Grundwasserspiegel trüge er nichts."):
        (
            "Saturated, with γ_g = {gamma_g:.1f} kN/m³, the soil is not heavier than the water "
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
    "Grundwasserspiegel {_spiegel_b_grundwasser}.":
        "[Grundwasserspiegel:Sg] {_spiegel_b_grundwasser}.",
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
            "[Gleitfläche:sg]. The soil does not resist tension: there, only what its weight holds"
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
        "Always present, e.g. a fill: counts 1.0 times, like the weight of the soil",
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
        "{zahlwort_len_namen} Lastfälle – {liste}. Es zählt der {welcher}, {zaehlt}; für ihn "
        "gelten die Zahlen hier."):
        (
            "{zahlwort_len_namen} [Lastfall:pl] – {liste}. The {welcher} one counts, {zaehlt}; the"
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
            "parallel to it and one soil – one [Lamelle:sg] is enough"),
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
}
