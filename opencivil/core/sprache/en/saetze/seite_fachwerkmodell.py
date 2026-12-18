# Die Sätze aus web/js/fachwerkmodell*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Angehalten nach Runde {nr}: {was}.": "Stopped after round {nr}: {was}.",
    "Angehalten nach Schritt {nr}: {was}.": "Stopped after step {nr}: {was}.",
    "Anhalten": "Stop",
    "Die Suche brach ab: {fehler}": "The search was aborted: {fehler}",
    "Ergebnis": "[Ergebnis:Sg]",
    "Erst, wenn das Modell vollständig ist – was fehlt, steht unter der Zeichnung":
        "Only once the model is complete – what is missing is shown below the [Zeichnung:sg]",
    "Es sucht schon ein anderes Fachwerkmodell": "Another [Fachwerkmodell:sg] is already searching",
    "Fachwerk suchen": "Find [Fachwerk:sg]",
    "Fertig nach {n} {n:Runde|Runden}: kein Fachwerk trägt die Lasten.":
        "Finished after {n} {n:round|rounds}: no [Fachwerk:sg] carries the [Last:pl].",
    "Fertig nach {n} {n:Schritt|Schritten}: kein Fachwerk trägt die Lasten.":
        "Finished after {n} {n:step|steps}: no [Fachwerk:sg] carries the [Last:pl].",
    "Gefunden nach {n} {n:Runde|Runden}: {was}.": "Found after {n} {n:round|rounds}: {was}.",
    "Gefunden nach {n} {n:Schritt|Schritten}: {was}.": "Found after {n} {n:step|steps}: {was}.",
    (
        "Knoten in einem Raster über der Scheibe, dazu die Punkte der Lager und Lasten und die "
        "Ecken – je zwei Knoten ein möglicher Stab, wenn er ganz im Material liegt"):
        (
            "[Knoten:Pl] in a grid over the [Scheibe:sg], plus the points of the [Auflager:pl] and"
            " [Last:pl] and the [Ecke:pl] – any two [Knoten:pl] form a possible [Stab:sg] if it "
            "lies entirely in the [Material:sg]"),
    "Live": "Live",
    "Modell unfertig": "[Fachwerkmodell:Sg] incomplete",
    "Nach diesem Schritt anhalten – das Fachwerk wird aus der Form gelesen, wie sie ist":
        "Stop after this step – the [Fachwerk:sg] is read from the shape as it is",
    "Nach dieser Runde anhalten – ihr Fachwerk wird übernommen":
        "Stop after this round – its [Fachwerk:sg] is adopted",
    "Noch keine Scheibe.": "No [Scheibe:sg] yet.",
    "Optimierung": "Optimisation",
    "Ort [m]": "Location [m]",
    "Runde 1: Raster und mögliche Stäbe werden gelegt …":
        "Round 1: grid and possible [Stab:pl] are being laid out …",
    "Runde {nr}: {im_modell} von {moeglich} möglichen Stäben im Modell – {was}.":
        "Round {nr}: {im_modell} of {moeglich} possible [Stab:pl] in the model – {was}.",
    (
        "Runde {nr}: {im_modell} von {moeglich} möglichen Stäben im Modell, {dazu} kommen dazu – "
        "{was}."):
        (
            "Round {nr}: {im_modell} of {moeglich} possible [Stab:pl] in the model, {dazu} being "
            "added – {was}."),
    "Schritt 1: das Netz wird gelegt …": "Step 1: the mesh is being laid out …",
    "Schritt {nr}: angehalten – das Fachwerk wird aus der Form gelesen …":
        "Step {nr}: stopped – the [Fachwerk:sg] is being read from the shape …",
    (
        "Schritt {nr}: {elemente} Elemente, die Dichten ändern sich noch um bis zu {aenderung} – "
        "fertig unter {genug}."):
        (
            "Step {nr}: {elemente} elements, the densities still change by up to {aenderung} – "
            "finished below {genug}."),
    "Sucht Runde um Runde, bis keine Stäbe mehr dazukommen":
        "Searches round by round until no more [Stab:pl] are added",
    "Verteilt das Material Schritt um Schritt zur steifsten Form und liest aus ihr das Fachwerk":
        (
            "Distributes the [Material:sg] step by step into the stiffest shape and reads the "
            "[Fachwerk:sg] from it"),
    "Wie das Fachwerk gesucht wird": "How the [Fachwerk:sg] is searched for",
    "Zeichnen im Fenster mit «Scheibe».": "Draw in the window with “[Scheibe:Sg]”.",
    "Zug": "Tension",
    "Zug nur waagrecht und senkrecht": "Tension only horizontal and vertical",
    "Zug rot, Druck blau und gestrichelt, die Form grau darunter":
        "Tension red, compression blue and dashed, the shape grey underneath",
    (
        "Zug rot, Druck blau und gestrichelt; zwei Stäbe in einer Flucht durch einen Knoten ohne "
        "Last und Lager werden einer"):
        (
            "Tension red, compression blue and dashed; two collinear [Stab:pl] through a "
            "[Knoten:sg] without [Last:sg] or [Auflager:sg] become one"),
    (
        "an einem Knoten, am Rand oder innen: fest in x und y, nur in x oder nur in y – zusammen "
        "halten sie die Scheibe, so dass sie sich weder verschieben noch drehen kann"):
        (
            "at a [Knoten:sg], on the [Rand:sg] or inside: fixed in x and y, only in x or only in "
            "y – together they hold the [Scheibe:sg] so that it can neither move nor rotate"),
    "bis [m]": "to [m]",
    (
        "die Scheibe in Quadrate der Netzweite geteilt, jedes mit einer Dichte zwischen 0 und 1 – "
        "Schritt um Schritt verteilt sich der Anteil Material zur steifsten Form"):
        (
            "the [Scheibe:sg] divided into squares of the mesh size, each with a density between 0"
            " and 1 – step by step the share of [Material:sg] distributes itself into the stiffest"
            " shape"),
    "ein Umriss aus Ecken – liegen mehrere da, ist Material, wo eine von ihnen ist":
        (
            "an outline made of [Ecke:pl] – if there are several, there is [Material:sg] wherever "
            "one of them is"),
    "eine Punktlast an einem Knoten, in jeder Richtung: F_h nach rechts, F_v nach unten positiv":
        (
            "a [Einzellast:sg] at a [Knoten:sg], in any direction: F_h to the right, F_v downwards"
            " positive"),
    "gibt es nur bei der Ground Structure: die Form kennt keine Richtung des Zugs":
        "exists only for layout optimisation: the shape knows no direction of tension",
    "hält an …": "stopping …",
    "hält {wie}": "holds {wie}",
    "in seinem Innern ist kein Material, auf seinem Rand schon":
        "there is no [Material:sg] inside it, but there is on its [Rand:sg]",
    (
        "ja: geneigte Stäbe tragen nur Druck, den Zug nehmen waagrechte und senkrechte auf – wie "
        "eine Bewehrung in x und y; geht so kein Fachwerk auf, sagt es die Meldung an der Last"):
        (
            "yes: inclined [Stab:pl] carry only compression, horizontal and vertical ones take the"
            " tension – like [Bewehrung:sg] in x and y; if no [Fachwerk:sg] works this way, the "
            "message at the [Last:sg] says so"),
    "kein Stab trägt": "no [Stab:sg] carries force",
    (
        "keines und keine Dicke: ohne Bemessung hängen Fachwerk und Kräfte nur von Form, Lagern "
        "und Lasten ab"):
        (
            "none and no thickness: without [Bemessung:sg] the [Fachwerk:sg] and forces depend "
            "only on shape, [Auflager:pl] and [Last:pl]"),
    (
        "nach jedem Schritt zeigt das Bild rechts die Form – «Anhalten» liest das Fachwerk aus "
        "ihr, so wie sie ist"):
        (
            "after each step the picture on the right shows the shape – “Stop” reads the "
            "[Fachwerk:sg] from it as it is"),
    (
        "nach jeder Runde zeigt das Bild rechts das Fachwerk dieser Runde – «Anhalten» übernimmt "
        "es, so wie es ist"):
        (
            "after each round the picture on the right shows the [Fachwerk:sg] of that round – "
            "“Stop” adopts it as it is"),
    "neu zu suchen": "to be searched again",
    "noch nicht gesucht": "not searched yet",
    "sucht, Runde {nr}": "searching, round {nr}",
    "sucht, Schritt {nr}": "searching, step {nr}",
    "von [m]": "from [m]",
    (
        "wählt unter den Fachwerken im Gleichgewicht das mit dem kleinsten V; Runde um Runde "
        "kommen die Stäbe dazu, die V noch senken"):
        (
            "chooses, among the [Fachwerk:pl] in [Gleichgewicht:sg], the one with the smallest V; "
            "round by round the [Stab:pl] that still lower V are added"),
    "x nach rechts, y nach oben, in m; Lasten in kN":
        "x to the right, y upwards, in m; [Last:pl] in kN",
    "{n} {n:Stab|Stäbe}, V = {v} kNm": "{n} {n:[Stab:sg]|[Stab:pl]}, V = {v} kNm",
    "«{name}» gibt es nur bei der Ground Structure – die Form kennt keine Richtung des Zugs.":
        "“{name}” exists only for layout optimisation – the shape knows no direction of tension.",
    (
        "aus den Mittellinien der Form gelesen: Knoten, wo eine Linie endet, sich verzweigt oder "
        "knickt, an Lagern und Lasten und an den Ecken – die Kräfte wählt dieselbe Optimierung wie"
        " bei der Ground Structure"):
        (
            "read from the centre lines of the shape: [Knoten:pl] where a line ends, branches or "
            "kinks, at [Auflager:pl] and [Last:pl] and at the [Ecke:pl] – the forces are chosen by"
            " the same optimisation as in layout optimisation"),
}
