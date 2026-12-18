# Die Sätze aus web/js/bo*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Absenkung {name}": "Drawdown {name}",
    (
        "Absenkung – der Spiegel nach einer raschen Absenkung, Punkt um Punkt von Rand zu Rand, "
        "nirgends höher als das Grundwasser"):
        (
            "Drawdown – the level after a rapid drawdown, point by point from [Rand:sg] to "
            "[Rand:sg], nowhere higher than the [Grundwasser:sg]"),
    "Anker {name}: {werte}": "[Anker:Sg] {name}: {werte}",
    "Anker – vom Kopf bis zum Ende seines Verankerungskörpers; seine Werte gibt die Leiste":
        "[Anker:Sg] – from the head to the end of its anchor body; the sidebar gives its values",
    "Anker, kräftig sein Verankerungskörper": "[Anker:Sg], its anchor body in bold",
    "Boden: {boden}": "[Boden:Sg]: {boden}",
    "Das ungünstigste Gleitpolygon vom Kreis des Suchrasters {name} aus, nach Janbu":
        "The most unfavourable slip polygon from the circle of the search grid {name}, per Janbu",
    "Das ungünstigste Gleitpolygon von dort aus, nach Janbu: {urteil}":
        "The most unfavourable slip polygon from there, per Janbu: {urteil}",
    "Den Mittelpunkt verschiebt man mit V.": "Move the centre with V.",
    "Der Kreis wird nachgewiesen": "The circle is verified",
    (
        "Der Kreis wird nicht nachgewiesen: jeder Gleitkörper eines Suchrasters, der zur Hälfte "
        "oder mehr in seinem liegt, fällt aus der Suche"):
        (
            "The circle is not verified: every [Gleitkörper:sg] of a search grid lying half or "
            "more within its own drops out of the search"),
    "Der Radius um den Mittelpunkt": "The radius about the centre",
    "Der Tragwiderstand, charakteristisch – der kleinere von innerem und äusserem":
        "The characteristic [Widerstand:sg] – the smaller of the internal and external one",
    "Der ungünstigste Kreis des Suchrasters {name}, r = {r} m":
        "The most unfavourable circle of the search grid {name}, r = {r} m",
    "Der ungünstigste Kreis: Mittelpunkt ({x}, {y}), r = {r} m. {urteil}":
        "The most unfavourable circle: centre ({x}, {y}), r = {r} m. {urteil}",
    "Die Ecken verschiebt man mit V.": "Move the [Ecke:pl] with V.",
    "Die Festsetzkraft, mit der der Anker vorgespannt wird":
        "The lock-off force with which the [Anker:sg] is prestressed",
    "Diesen Kreis ausschliessen": "Exclude this circle",
    (
        "Er hält einen Gleitkörper, an dem sein Kopf liegt und dessen Gleitfläche ihn kreuzt: ganz"
        " vor dem Verankerungskörper, in ihm linear weniger. Die Enden verschiebt man mit V."):
        (
            "It holds [Gleitkörper:a] at which its head lies and whose [Gleitfläche:sg] crosses "
            "it: fully in front of the anchor body, linearly less within it. Move the ends with V."),
    "F je Mittelpunkt eines Suchrasters: {von}": "F per centre of a search grid: {von}",
    "Gerechnet nach Janbu. Die Punkte verschiebt man mit V.":
        "Calculated per Janbu. Move the points with V.",
    "Gezeichnetes": "Drawn elements",
    "Gleitfläche, parallel zum Gelände": "[Gleitfläche:Sg], parallel to the terrain",
    "Gleitfläche, {urteil}": "[Gleitfläche:Sg], {urteil}",
    "Gleitkreis {name}, r = {r} m": "Slip circle {name}, r = {r} m",
    "Gleitkreis – seinen Mittelpunkt setzen; den Radius gibt das Feld r in der Leiste":
        "Slip circle – set its centre; the field r in the sidebar gives the radius",
    "Gleitkörper ausgeschlossen": "[Gleitkörper:Sg] excluded",
    "Gleitpolygon {name}, nach Janbu": "Slip polygon {name}, per Janbu",
    (
        "Gleitpolygon – die Gleitfläche Punkt um Punkt, etwa längs einer weichen Schicht; "
        "gerechnet nach Janbu. Beide Enden auf oder über dem Gelände"):
        (
            "Slip polygon – the [Gleitfläche:sg] point by point, e.g. along a soft layer; "
            "calculated per Janbu. Both ends on or above the terrain"),
    "Grundwasser nach der raschen Absenkung": "[Grundwasser:Sg] after the rapid drawdown",
    "Grundwasser – der Spiegel, Punkt um Punkt von einem Rand des Schnitts zum anderen":
        (
            "[Grundwasser:Sg] – the level, point by point from one [Rand:sg] of the [Schnitt:sg] "
            "to the other"),
    "Grundwasserspiegel {name}": "[Grundwasserspiegel:Sg] {name}",
    "Grundwasserspiegel, hangparallel strömend":
        "[Grundwasserspiegel:Sg], flowing parallel to the hillside",
    "Hier kreuzt die Gleitfläche eine Wand oder einen Anker, der hält, mit ΔR_d":
        "Here the [Gleitfläche:sg] crosses [Wand:a] or [Anker:a] that holds, with ΔR_d",
    "Hält keinen der gerechneten Gleitkörper – dazu muss eine Gleitfläche sie kreuzen.":
        (
            "Holds none of the calculated [Gleitkörper:pl] – for that, [Gleitfläche:a] must cross "
            "it."),
    (
        "Hält keinen der gerechneten Gleitkörper – dazu muss sein Kopf an einem liegen und dessen "
        "Gleitfläche ihn kreuzen."):
        (
            "Holds none of the calculated [Gleitkörper:pl] – for that, its head must lie at one "
            "and its [Gleitfläche:sg] must cross it."),
    "Hält {liste}.": "Holds {liste}.",
    (
        "Ihr oberes Ende ist ihr Kopf. Kreuzt eine Gleitfläche sie, hält ihr Teil darunter. Die "
        "Enden verschiebt man mit V."):
        (
            "Its upper end is its head. If [Gleitfläche:a] crosses it, its part below holds. Move "
            "the ends with V."),
    (
        "In der Regel 0.8 bis 1.1 (SIA 267, Gl. (59)): wie viel von P_0 im Grenzzustand im Anker "
        "steckt"):
        (
            "As a rule 0.8 to 1.1 (SIA 267, Eq. (59)): how much of P_0 is in the [Anker:sg] at the"
            " limit state"),
    "Last auf dem Gelände": "[Last:Sg] on the terrain",
    "Last {name}: {wort}": "[Last:Sg] {name}: {wort}",
    (
        "Last – von einem Ende zum anderen; sie liegt lotrecht auf dem Gelände zwischen ihnen, q "
        "und ihre Art gibt die Leiste"):
        (
            "[Last:Sg] – from one end to the other; it acts vertically on the terrain between "
            "them, the sidebar gives q and its type"),
    (
        "Legt einen Gleitkreis an, der ausschliesst: der nächste ungünstigste Kreis des Rasters "
        "steht da"):
        "Creates an excluding slip circle: the next most unfavourable circle of the grid appears",
    "Lotrecht, gleichmässig verteilt, je m² Grundriss":
        "Vertical, uniformly distributed, per m² of [Grundriss:sg]",
    (
        "Nach einer raschen Absenkung steht das freie Wasser bis hier; im Boden darüber folgt es "
        "nicht so rasch, der Porenwasserdruck gilt dort vom Gelände an. Ihre Punkte verschiebt man"
        " mit V."):
        (
            "After a rapid drawdown the free water stands up to here; in the [Boden:sg] above it does "
            "not follow as quickly, the pore water pressure there applies from the terrain. Move "
            "its points with V."),
    (
        "Nicht nachgewiesen: jeder Gleitkörper eines Suchrasters, der zur Hälfte oder mehr in "
        "seinem liegt, fällt aus der Suche."):
        (
            "Not verified: every [Gleitkörper:sg] of a search grid lying half or more within its "
            "own drops out of the search."),
    "Nie unter 1.35 (SIA 267, Gl. (57))": "Never below 1.35 (SIA 267, Eq. (57))",
    "Noch kein Ergebnis: der Hang rechnet, sobald nichts mehr fehlt.":
        "No [Ergebnis:sg] yet: the hillside is calculated as soon as nothing is missing.",
    "Ob Wasser im Hang strömt – und wenn, parallel zu ihm":
        "Whether water flows in the hillside – and if so, parallel to it",
    "Ob der Kreis nachgewiesen wird oder die Suche der Suchraster begrenzt":
        "Whether the circle is verified or limits the search of the search grids",
    (
        "Ob vom ungünstigsten Kreis aus auch ein Gleitpolygon gesucht wird, nach Janbu – in "
        "geschichtetem Boden lässt SIA 267, 14.4.3.4 Kreise allein nicht gelten"):
        (
            "Whether a slip polygon per Janbu is also searched for, starting from the most "
            "unfavourable circle – in layered [Boden:sg] SIA 267, 14.4.3.4 does not accept circles alone"),
    (
        "Ob vom ungünstigsten Kreis des Rasters aus Mittelpunkt und Radius verschoben werden, bis "
        "kein Kreis daneben ungünstiger ist"):
        (
            "Whether centre and radius are shifted from the most unfavourable circle of the grid "
            "until no neighbouring circle is more unfavourable"),
    "Rechnung": "[Berechnung:Sg]",
    "Schicht {name}: {boden}": "Layer {name}: {boden}",
    (
        "Schicht – die Linie ihrer Oberkante, Punkt um Punkt von einem Rand des Schnitts zum "
        "anderen; die oberste ist das Gelände"):
        (
            "Layer – the line of its top, point by point from one [Rand:sg] of the [Schnitt:sg] to"
            " the other; the topmost is the terrain"),
    "Schliesst aus: nicht nachgewiesen, begrenzt die Suche":
        "Excludes: not verified, limits the search",
    (
        "Sie liegt auf dem Gelände zwischen den x ihrer Enden, wo immer diese stehen. Die Enden "
        "verschiebt man mit V."):
        (
            "It acts on the terrain between the x of its ends, wherever these are. Move the ends "
            "with V."),
    "Suchraster {name}": "Search grid {name}",
    "Suchraster {name}: je Mittelpunkt das kleinste F seiner Radien":
        "Search grid {name}: per centre the smallest F of its radii",
    (
        "Suchraster – ein Viereck aus zwei Ecken, darin die Mittelpunkte der Kreise; ihre Zahl und"
        " die Radien gibt die Leiste"):
        (
            "Search grid – a rectangle from two [Ecke:pl], containing the centres of the circles; "
            "the sidebar gives their number and the radii"),
    "Unter dem Spiegel zählt jede Schicht gesättigt, mit γ_g. Seine Punkte verschiebt man mit V.":
        "Below the level, every layer counts as saturated, with γ_g. Move its points with V.",
    "Wand {name}, Widerstand {widerstand}: {werte}":
        "[Wand:Sg] {name}, [Widerstand:sg] {widerstand}: {werte}",
    "Wand – etwa ein Baugrubenabschluss, vom Kopf zum Fuss; ihren Widerstand gibt die Leiste":
        (
            "[Wand:Sg] – e.g. an excavation shoring, from head to toe; the sidebar gives its "
            "[Widerstand:sg]"),
    "Wie lang sein Verankerungskörper ist: das letzte Stück des Ankers":
        "How long its anchor body is: the last part of the [Anker:sg]",
    "Wie lange die Last liegt – und so, wie sie zählt":
        "How long the [Last:sg] acts – and thus how it counts",
    "Wie weit die Anker einer Reihe auseinander liegen, quer zum Schnitt":
        "How far apart the [Anker:pl] of a row are, across the [Schnitt:sg]",
    "Woher der Widerstand der Wand gegen einen Gleitkörper kommt":
        "Where the [Widerstand:sg] of the [Wand:sg] against [Gleitkörper:a] comes from",
    "Zweck": "Purpose",
    "ausschliessen": "exclude",
    (
        "die Kräfte zwischen den Lamellen heben sich auf: eine Lamelle genügt, und ein Verfahren "
        "braucht es nicht – F ist ihr Scherwiderstand R durch das, was sie treibt, T"):
        (
            "the forces between the [Lamelle:pl] cancel out: one [Lamelle:sg] suffices, and no "
            "[Verfahren:sg] is needed – F is the force resisting it, R, divided by what drives it,"
            " T"),
    (
        "drainiert mit φ'_k und c'_k oder undrainiert mit s_u,k, dazu γ über und γ_g unter dem "
        "Grundwasser – wie bei einer Schicht"):
        (
            "drained with φ'_k and c'_k or undrained with s_u,k, plus γ above and γ_g below the "
            "[Grundwasser:sg] – as for a layer"),
    (
        "ein Hang, der sich nach beiden Seiten ohne Ende gleich fortsetzt, mit einer Gleitfläche "
        "parallel zum Gelände – etwa eine lange, flache Rutschung; Lasten, Wände und Anker hat er "
        "keine"):
        (
            "a hillside that continues unchanged without end on both sides, with [Gleitfläche:a] "
            "parallel to the terrain – e.g. a long, shallow landslide; it has no [Last:pl], "
            "[Wand:pl] or [Anker:pl]"),
    "nachweisen": "verify",
    (
        "ohne, oder parallel zum Hang strömend, sein Spiegel t_w lotrecht unter dem Gelände; liegt"
        " er nicht über der Gleitfläche, zählt er nicht"):
        (
            "none, or flowing parallel to the hillside, its level t_w vertically below the "
            "terrain; if it does not lie above the [Gleitfläche:sg], it does not count"),
    (
        "was im Schnitt gezeichnet ist, bleibt und rechnet wieder, sobald die Böschung «beliebig» "
        "ist"):
        (
            "what is drawn in [Schnitt:sg] remains and is calculated again as soon as the "
            "[Böschung:sg] is “general”"),
    "wie steil Gelände und Gleitfläche sind": "how steep the terrain and [Gleitfläche:sg] are",
    "wie tief die Gleitfläche liegt, lotrecht unter dem Gelände":
        "how deep the [Gleitfläche:sg] lies, vertically below the terrain",
    "{bis} und mehr": "{bis} and more",
    "{koerper} mit ΔR_d = {delta} kN/m": "{koerper} with ΔR_d = {delta} kN/m",
    "{name} · ausgeschlossen": "{name} · excluded",
    "{name}: {boden}": "{name}: {boden}",
    "{teil} {koerper} mit ΔR_d = {delta} kN/m": "{teil} {koerper} with ΔR_d = {delta} kN/m",
    "{wort} – so viel hält {teil} dem Gleitkörper {koerper} entgegen":
        "{wort} – this much {teil} holds against the [Gleitkörper:sg] {koerper}",
    "{name}: ΔR_d = {wert} kN/m": "{name}: ΔR_d = {wert} kN/m",
    "Der Boden – seine Raumlasten und seine Festigkeit stehen am Material":
        "The [Boden:sg] – its [Raumlast:pl] and its strength are set on the [Material:sg]",
}
