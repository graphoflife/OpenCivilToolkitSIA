# Die Sätze aus web/js/boeschung*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Achsen": "[Achse:Pl]",
    "Auskeilen": "Pinching out",
    "Ausschliessen": "Excluding",
    "Das Grundwasser: seine Raumlast γ_w gibt den Porenwasserdruck":
        "The [Grundwasser:sg]: its [Raumlast:sg] γ_w gives the pore water pressure",
    "Das Wasser wählt man hier, sobald ein Grundwasserspiegel gezeichnet ist.":
        "The water is chosen here as soon as [Grundwasserspiegel:a] is drawn.",
    "Das Wasser wählt man hier, sobald es im Hang hangparallel strömt.":
        "The water is chosen here as soon as it flows parallel to the hillside.",
    "Ersatzkraft": "[Ersatzkraft:Sg]",
    "Farbfeld": "Colour map",
    "Gelände": "Terrain",
    (
        "Grenzzustand Typ 3 nach SIA 267, 5.2.1: was den Gleitkörper treibt, E_d, gegen den "
        "Widerstand längs seiner Gleitfläche, R_d"):
        (
            "Limit state type 3 per SIA 267, 5.2.1: what drives the [Gleitkörper:sg], E_d, against"
            " the [Widerstand:sg] along its [Gleitfläche:sg], R_d"),
    "Im Schnitt gezeichnet – oder ein Hang, der sich ohne Ende gleich fortsetzt":
        "Drawn in [Schnitt:sg] – or a hillside that continues unchanged without end",
    "Noch keine Schicht.": "No layer yet.",
    "Ob die Böschung auch in der Bemessungssituation Erdbeben nachgewiesen wird":
        (
            "Whether the [Böschung:sg] is also verified in the [Erdbeben:sg] [Bemessung:sg] "
            "situation"),
    "Partialfaktoren": "[Partialfaktor:Pl]",
    "Polygon {wert}": "Polygon {wert}",
    "SIA 267, Tabelle 1: tan φ' durch γ_φ, c' durch γ_c, s_u durch γ_cu":
        "SIA 267, Table 1: tan φ' divided by γ_φ, c' by γ_c, s_u by γ_cu",
    "SIA 267, Tabelle 2: je nachdem, wie weit sich Böschung oder Wand verschieben dürfen":
        "SIA 267, Table 2: depending on how far the [Böschung:sg] or [Wand:sg] may move",
    "SIA 267, Tabelle 3: je nach Grösse des Bruchkörpers":
        "SIA 267, Table 3: depending on the size of the [Bruch:sg] mass",
    "Sprung": "Jump",
    "Standort": "Site",
    "Wie die Sicherheit eines Gleitkreises gerechnet wird – ein Gleitpolygon rechnet nach Janbu":
        "How the safety of a slip circle is calculated – a slip polygon is calculated per Janbu",
    "Wie wichtig das Bauwerk nach einem Beben ist, das die Böschung trägt oder schützt":
        (
            "How important the [Bauwerk:sg] carried or protected by the [Böschung:sg] is after "
            "[Erdbeben:a]"),
    "Wände und Anker": "[Wand:Pl] and [Anker:pl]",
    "Zeichnen im Fenster mit «Schicht».": "Draw in the window with “Layer”.",
    "Zone, Baugrund und Bauwerksklasse wie im Erdbeben eines Gebäudes, nach SIA 261":
        (
            "Zone, [Baugrund:sg] and [Bauwerksklasse:sg] as in the [Erdbeben:sg] of [Gebäude:a], "
            "per SIA 261"),
    "ausgeschlossen": "excluded",
    "der Schnitt quer zum Hang: x nach rechts, y nach oben, in m":
        "the [Schnitt:sg] across the hillside: x to the right, y upwards, in m",
    (
        "der Spiegel nach einer raschen Absenkung, ebenso von Rand zu Rand und nirgends höher als "
        "das Grundwasser: das freie Wasser sinkt bis dorthin, im Boden folgt es nicht so rasch – "
        "der Porenwasserdruck gilt dort vom Gelände an, höchstens vom Grundwasserspiegel; "
        "gerechnet wird nur der Zustand danach"):
        (
            "the level after a rapid drawdown, likewise from [Rand:sg] to [Rand:sg] and nowhere "
            "higher than the [Grundwasser:sg]: the free water drops to there, in the [Boden:sg] it does "
            "not follow as quickly – the pore water pressure there applies from the terrain, at "
            "most from the [Grundwasserspiegel:sg]; only the state afterwards is calculated"),
    "der Spiegel, ebenso von Rand zu Rand": "the level, likewise from [Rand:sg] to [Rand:sg]",
    (
        "die Linie ihrer Oberkante, Punkt um Punkt von einem Rand des Schnitts zum anderen – Enter"
        " beendet sie; die Schicht reicht von ihr hinunter bis zur nächsten Linie, die unterste "
        "ohne Ende"):
        (
            "the line of its top, point by point from one [Rand:sg] of the [Schnitt:sg] to the "
            "other – Enter ends it; the layer extends from it down to the next line, the lowest "
            "one without end"),
    "die oberste Linie an jeder Stelle": "the topmost line at every point",
    (
        "ein Klick setzt seinen Mittelpunkt, den Radius r gibt die Leiste; der Kreis zählt, wo er "
        "unter dem Gelände liegt – sein Gleitkörper ist der Boden zwischen ihm und dem Gelände"):
        (
            "a click sets its centre, the sidebar gives the radius r; the circle counts where it "
            "lies below the terrain – its [Gleitkörper:sg] is the [Boden:sg] between it and the terrain"),
    (
        "ein Kreis, der ausschliesst, wird nicht nachgewiesen: jeder Gleitkörper, der zur Hälfte "
        "oder mehr in seinem liegt, fällt aus der Suche – so steht der nächste ungünstigste da; "
        "den gefundenen schliesst ein Knopf in der Leiste des Rasters aus"):
        (
            "an excluding circle is not verified: every [Gleitkörper:sg] lying half or more within"
            " its own drops out of the search – so the next most unfavourable one appears; a "
            "button in the sidebar of the grid excludes the one found"),
    (
        "ein Viereck aus zwei Ecken, darin n_x × n_y Mittelpunkte; je Mittelpunkt n_r Radien von "
        "r_min bis r_max – jeder Kreis wird gerechnet, ein Gleitkörper zählt ab der Tiefe t_min"):
        (
            "a rectangle from two [Ecke:pl], in it n_x × n_y centres; per centre n_r radii from "
            "r_min to r_max – every circle is calculated, [Gleitkörper:a] counts from the depth "
            "t_min"),
    (
        "eine Gleitfläche Punkt um Punkt, etwa längs einer weichen Schicht – Enter beendet sie; "
        "beide Enden auf oder über dem Gelände, nach unten gewölbt muss sie nicht sein; gerechnet "
        "nach Janbu"):
        (
            "[Gleitfläche:a] point by point, e.g. along a soft layer – Enter ends it; both ends on"
            " or above the terrain, it need not be curved downwards; calculated per Janbu"),
    (
        "eine Lamelle genügt, denn die Kräfte zwischen den Lamellen heben sich auf – ein Verfahren"
        " braucht es nicht: F ist ihr Scherwiderstand R durch das, was sie treibt, T"):
        (
            "one [Lamelle:sg] suffices, as the forces between the [Lamelle:pl] cancel out – no "
            "[Verfahren:sg] is needed: F is the force resisting it, R, divided by what drives it, "
            "T"),
    (
        "eine Schicht endet, wo ihre Linie auf die der nächsten trifft und mit ihr weiterläuft, "
        "durch dieselben Knoten – kreuzt sie diese, liegt sie dahinter über ihr"):
        (
            "a layer ends where its line meets that of the next one and continues with it, through"
            " common [Knoten:pl] – if it crosses it, it lies above it beyond that point"),
    (
        "eine Strecke von einem Ende zum anderen: sie liegt lotrecht auf dem Gelände zwischen den "
        "x ihrer Enden, gleichmässig je m² Grundriss – ständig zählt sie 1.0-fach wie das Gewicht "
        "des Bodens, veränderlich γ_Q-fach"):
        (
            "a segment from one end to the other: it acts vertically on the terrain between the x "
            "of its ends, uniform per m² of [Grundriss:sg] – permanent, it counts 1.0 times like "
            "the weight of the [Boden:sg], variable γ_Q times"),
    (
        "etwa ein Baugrubenabschluss, als Strecke von Knoten zu Knoten, ihr oberes Ende ist ihr "
        "Kopf; kreuzt eine Gleitfläche sie, hält ihr Teil darunter als Dübel – gerechnet aus dem "
        "Erdwiderstand vor ihr und M_Rd, höchstens V_Rd, oder von Hand mit R_d"):
        (
            "e.g. an excavation shoring, as a segment from [Knoten:sg] to [Knoten:sg], its upper "
            "end is its head; if [Gleitfläche:a] crosses it, its part below holds as a dowel – "
            "calculated from the [Erdwiderstand:sg] in front of it and M_Rd, at most V_Rd, or by "
            "hand with R_d"),
    (
        "für jedes Gleitpolygon: das Gleichgewicht der Kräfte waagrecht, die Lamellen stützen "
        "einander waagrecht wie bei Bishop; F folgt in Schritten aus sich selbst – ohne den "
        "Korrekturfaktor f_0, auf der sicheren Seite"):
        (
            "for every slip polygon: the horizontal [Gleichgewicht:sg] of forces, the [Lamelle:pl]"
            " brace each other horizontally as with Bishop; F follows iteratively from itself – "
            "without the correction factor f_0, on the safe side"),
    (
        "gehen zwei Linien durch denselben Punkt, teilen sie ihn: wer ihn verschiebt, verschiebt "
        "beide"):
        "if two lines pass through the same point, they share it: moving it moves both",
    (
        "je Lamelle waagrecht A = k_h · G, in der Richtung, in die der Gleitkörper rutscht, mit "
        "k_h = γ_f · a_gd · S / (g · q_a · q_h) nach SIA 267, Gl. (23); den lotrechten Anteil "
        "lässt das Werkzeug weg"):
        (
            "per [Lamelle:sg] horizontally A = k_h · G, in the direction in which the "
            "[Gleitkörper:sg] slides, with k_h = γ_f · a_gd · S / (g · q_a · q_h) per SIA 267, Eq."
            " (23); the tool omits the vertical component"),
    (
        "je Mittelpunkt das kleinste F seiner Radien, kräftig, wo es am kleinsten ist, dazu die "
        "Linien gleichen F"):
        (
            "per centre the smallest F of its radii, strong where it is smallest, plus the lines "
            "of equal F"),
    (
        "je Schicht drainiert mit φ'_k und c'_k oder undrainiert mit s_u,k, dazu γ über und γ_g "
        "unter dem Grundwasser – in der Leiste neben der Zeichnung, wenn ihre Linie gewählt ist"):
        (
            "per layer drained with φ'_k and c'_k or undrained with s_u,k, plus γ above and γ_g "
            "below the [Grundwasser:sg] – in the sidebar next to the [Zeichnung:sg] when its line "
            "is selected"),
    (
        "jede Lamelle für sich, ohne Kräfte zwischen ihnen – F ohne Schritte, meist etwas kleiner;"
        " das Ergebnis des anderen Verfahrens steht zum Vergleich in der Herleitung"):
        (
            "each [Lamelle:sg] on its own, without forces between them – F without iterations, "
            "usually somewhat smaller; the [Ergebnis:sg] of the other [Verfahren:sg] is shown for "
            "comparison in the [Herleitung:sg]"),
    (
        "jeder Gleitkörper rechnet auch in der Bemessungssituation Erdbeben, mit denselben "
        "Partialfaktoren und demselben γ_R (SIA 267, 7.5.3.1) – das kleinste F aller Lastfälle "
        "zählt"):
        (
            "every [Gleitkörper:sg] is also calculated in the [Erdbeben:sg] [Bemessung:sg] "
            "situation, with the same [Partialfaktor:pl] and the same γ_R (SIA 267, 7.5.3.1) – the"
            " smallest F of all [Lastfall:pl] counts"),
    (
        "nur mit Grundwasserspiegel, beim unendlich langen Hang nur mit hangparallelem Wasser: "
        "eine Flüssigkeit aus den Materialien, ihre Raumlast γ_w gibt den Porenwasserdruck"):
        (
            "only with [Grundwasserspiegel:a], for the infinitely long hillside only with water "
            "parallel to it: [Flüssigkeit:a] from the [Material:pl], its [Raumlast:sg] γ_w gives "
            "the pore water pressure"),
    "quer zum Hang, x nach rechts, y nach oben, m":
        "across the hillside, x to the right, y upwards, m",
    (
        "senkrecht springen darf eine Linie, etwa an einer Mauer; zurück laufen darf sie nicht – "
        "einen Überhang rechnet das Werkzeug nicht"):
        (
            "a line may jump vertically, e.g. at [Wand:a]; it may not run backwards – the tool "
            "does not calculate an overhang"),
    (
        "so zählen die veränderlichen Lasten im Erdbeben (SIA 260, Anhang A); wo es welche gibt, "
        "rechnet jeder Gleitkörper auch ohne sie"):
        (
            "this is how the variable [Last:pl] count in [Erdbeben:a] (SIA 260, Annex A); where "
            "there are any, every [Gleitkörper:sg] is also calculated without them"),
    (
        "ständige 1.0-fach, veränderliche γ_Q-fach (SIA 260, Tabelle 1); ist ein Gleitkörper ohne "
        "die veränderlichen ungünstiger, etwa wo sie auf seinem Fuss liegen, gilt das – ein "
        "zweiter Lastfall ohne sie"):
        (
            "permanent ones 1.0 times, variable ones γ_Q times (SIA 260, Table 1); if "
            "[Gleitkörper:a] is more unfavourable without the variable ones, e.g. where they lie "
            "on its toe, that applies – a second [Lastfall:sg] without them"),
    (
        "um diesen Faktor liessen sich die Bemessungswerte der Festigkeit noch abmindern, bis der "
        "Gleitkörper rutscht – nachgewiesen ist der Erfüllungsgrad F / γ_R ≥ 1"):
        (
            "by this factor the [Bemessungswert:pl] of the [Scherfestigkeit:sg] could still be "
            "reduced until the [Gleitkörper:sg] slides – what is verified is the "
            "[Erfüllungsgrad:sg] F / γ_R ≥ 1"),
    "unendlich lang, Tiefen lotrecht, m": "infinitely long, depths vertical, m",
    "vereinfacht: die Lamellen stützen einander waagrecht; F folgt in Schritten aus sich selbst":
        (
            "simplified: the [Lamelle:pl] brace each other horizontally; F follows iteratively "
            "from itself"),
    (
        "vom Kreis, den die Suche fand, geht das Werkzeug zu einem Polygonzug durch dieselben "
        "Enden und 6 Punkte auf seinem Bogen und verschiebt diese, solange der Zug nach unten "
        "gewölbt bleibt und F nach Janbu kleiner wird – in geschichtetem Boden lässt SIA 267, "
        "14.4.3.4 Kreise allein nicht gelten; der Polygonzug steht als eigener Nachweis da"):
        (
            "from the circle the search found, the tool moves to a polyline through the same ends "
            "and 6 points on its arc and shifts these as long as the polyline stays curved "
            "downwards and F per Janbu decreases – in layered [Boden:sg] SIA 267, 14.4.3.4 does not "
            "accept circles alone; the polyline appears as a [Nachweis:sg] of its own"),
    (
        "vom ungünstigsten Kreis des Rasters aus verschiebt das Werkzeug Mittelpunkt und Radius "
        "gemeinsam, bis kein Kreis daneben ungünstiger ist; liegt jener am Rand des Rasters oder "
        "reicht der gefundene Gleitkörper bis an ein Ende der Schichten, sagt es das"):
        (
            "starting from the most unfavourable circle of the grid, the tool shifts centre and "
            "radius together until no neighbouring circle is more unfavourable; if that circle "
            "lies on the [Rand:sg] of the grid or the [Gleitkörper:sg] found reaches an end of the"
            " layers, it says so"),
    "von {von} bis {bis}": "from {von} to {bis}",
    (
        "vor einer Wand rechnet das Werkzeug ihn wie ohne Erdbeben, obwohl er dann kleiner ist "
        "(SIA 267, 7.5.3.4) – ein grauer Hinweis an der Wand sagt es"):
        (
            "in front of [Wand:a] the tool calculates it as without [Erdbeben:sg], although it is "
            "then smaller (SIA 267, 7.5.3.4) – a grey [Hinweis:sg] at the [Wand:sg] says so"),
    (
        "vorgespannt, als Strecke vom Kopf bis zum Ende seines Verankerungskörpers, dieser die "
        "letzten l_v; er hält mit R_d = γ_A · P_0, höchstens R_k / γ_M, je Meter durch den Abstand"
        " s – einen Gleitkörper, an dem sein Kopf liegt und dessen Gleitfläche ihn kreuzt: ganz "
        "vor dem Verankerungskörper, in ihm linear weniger"):
        (
            "prestressed, as a segment from the head to the end of its anchor body, this being the"
            " last l_v; it holds with R_d = γ_A · P_0, at most R_k / γ_M, per metre divided by the"
            " spacing s – [Gleitkörper:a] at which its head lies and whose [Gleitfläche:sg] "
            "crosses it: fully in front of the anchor body, linearly less within it"),
    (
        "was sie halten, ΔR_d, zieht sich vom Treiben ab: F = Σ R_i / (E − ΔR_d), nachgewiesen ist"
        " E_d − ΔR_d ≤ R_d"):
        (
            "what they hold, ΔR_d, is subtracted from the driving force: F = Σ R_i / (E − ΔR_d), "
            "what is verified is E_d − ΔR_d ≤ R_d"),
    "{nx} × {ny} Mittelpunkte, {nr} {nr:Radius|Radien}":
        "{nx} × {ny} centres, {nr} {nr:radius|radii}",
    "{n} {n:Punkt|Punkte}": "{n} {n:point|points}",
}
