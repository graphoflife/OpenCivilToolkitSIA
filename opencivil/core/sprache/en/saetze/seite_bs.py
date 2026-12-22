# Die Sätze aus web/js/bs*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "A und I nach den Formeln der Vorlage, Masse in mm":
        "A and I from the formulas of the [Vorlage:sg], dimensions in mm",
    "A und I von Hand": "A and I by hand",
    "A und I_y des Bruttoquerschnitts der gewählten Querschnittsanalyse":
        "A and I_y of the gross [Querschnitt:sg] of the selected [Querschnittsanalyse:sg]",
    (
        "A, I_y und I_z des Bruttoquerschnitts der gewählten Querschnittsanalyse, y waagrecht bei "
        "β = 0; I_T rechnet sie dafür numerisch, ohne Bewehrung. I_yz bleibt aussen vor; ist es "
        "gross, sagt es ein Hinweis"):
        (
            "A, I_y and I_z of the gross [Querschnitt:sg] of the selected "
            "[Querschnittsanalyse:sg], y horizontal at β = 0; it computes I_T numerically for "
            "this, without [Bewehrung:sg]. I_yz is ignored; if it is large, [Hinweis:a] says so"),
    "A, I_y, I_z und I_T nach den Formeln der Vorlage, Masse in mm":
        "A, I_y, I_z and I_T from the formulas of the [Vorlage:sg], dimensions in mm",
    "A, I_y, I_z und I_T von Hand": "A, I_y, I_z and I_T by hand",
    "Angeschrieben": "Labelled",
    "Anlegen unter «Statik-Analyse» mit «+ Diagramm».":
        "Create under “Static analysis” with “+ [Diagramm:Sg]”.",
    "Ansicht": "[Ansicht:Sg]",
    "Auf eine Linie oder einen Knoten klicken.": "Click on a line or [Knoten:a].",
    "Aus welcher Richtung das Diagramm das System zeigt":
        "From which direction the [Diagramm:sg] shows the system",
    "Bettung · gesetzt": "[Bettung:Sg] · set",
    "Bettungsziffer je Meter Stab": "[Bettungsmodul:Sg] per metre of [Stab:sg]",
    "Diagramm wird gerechnet …": "[Diagramm:Sg] being calculated …",
    (
        "Die Materialien: Knopf «Material» unter der Zeichnung – «gemäss Querschnitt»: der Beton "
        "der Platte oder Analyse"):
        (
            "The [Material:pl]: button “[Material:Sg]” below the [Zeichnung:sg] – “from "
            "[Querschnitt:sg]”: the [Beton:sg] of the [Platte:sg] or analysis"),
    "Die Querschnitte: Knopf «Querschnitte» unter der Zeichnung":
        "The [Querschnitt:pl]: button “[Querschnitt:Pl]” below the [Zeichnung:sg]",
    "Die Richtungen darunter passen zu keiner Vorwahl": "The directions below match no preset",
    "Die gestrichelte Faser: dort zieht ein positives Moment":
        "The dashed fibre: a positive [Moment:sg] causes tension there",
    "Diese Richtung bezieht sich auf einen Stab – auf eine Linie klicken.":
        "This direction refers to [Stab:a] – click on a line.",
    "Drehachse": "[Achse:Sg] of [Verdrehung:sg]",
    "Drehung": "[Verdrehung:Sg]",
    "Drehung im Rechtssinn": "Right-hand [Verdrehung:sg]",
    "Drehwinkel β": "[Verdrehung:Sg] β",
    "E und ρ von Hand, etwa für Holz": "E and ρ by hand, e.g. for [Holz:sg]",
    "E, ρ und G von Hand, etwa für Holz": "E, ρ and G by hand, e.g. for [Holz:sg]",
    (
        "EA, EI am Bruttoquerschnitt, beim Beton ungerissen und ohne Bewehrung (SIA 262:2025, "
        "4.1.4.1.3); Theorie 1. Ordnung"):
        (
            "EA, EI on the gross [Querschnitt:sg], for [Beton:sg] uncracked and without "
            "[Bewehrung:sg] (SIA 262:2025, 4.1.4.1.3); first-order theory"),
    (
        "EA, EI_y, EI_z und GI_T am Bruttoquerschnitt, beim Beton ungerissen und ohne Bewehrung "
        "(SIA 262:2025, 4.1.4.1.3); Theorie 1. Ordnung, Torsion nach St. Venant ohne "
        "Wölbkrafttorsion"):
        (
            "EA, EI_y, EI_z and GI_T on the gross [Querschnitt:sg], for [Beton:sg] uncracked and "
            "without [Bewehrung:sg] (SIA 262:2025, 4.1.4.1.3); first-order theory, St. Venant "
            "[Torsion:sg] without warping [Torsion:sg]"),
    "Ein Moment positiv im Gegenuhrzeigersinn": "A [Moment:sg] is positive counter-clockwise",
    "Ein Moment positiv im Rechtssinn um seine Drehachse":
        "A [Moment:sg] is positive right-handed about its [Achse:sg] of [Verdrehung:sg]",
    "Eine verteilte Last gehört auf eine Linie – dort klicken.":
        "A distributed [Last:sg] belongs on a line – click there.",
    "Faser": "Fibre",
    "Faser auf der Seite von z": "Fibre on the z side",
    "Federsteifigkeit in {richtung}": "Spring [Steifigkeit:sg] in {richtung}",
    "Grenzwerte je Fall": "Extreme values per case",
    "Halt in {richtung}": "Fixity in {richtung}",
    (
        "In einer Richtung des Systems je Meter Projektion statt je Meter Stab – wie Schnee auf "
        "einem geneigten Dach"):
        (
            "In a direction of the system, per metre of projection instead of per metre of "
            "[Stab:sg] – like [Schnee:sg] on a pitched [Dach:sg]"),
    "Kein Lager": "No [Auflager:sg]",
    "Kein Lastfall gewählt – oben neben «Last» einen wählen.":
        "No [Lastfall:sg] selected – choose one at the top next to “[Last:Sg]”.",
    "Kein Lastfall.": "No [Lastfall:sg].",
    "Kein Moment": "No [Moment:sg]",
    "Keine Momente, wie ein Kugelgelenk": "No [Moment:pl], like a ball joint",
    "Knoten {knoten}": "[Knoten:Sg] {knoten}",
    (
        "Lager des Knotens – gelenkig hält jede Verschiebung, verschieblich nur die lotrechte, "
        "eingespannt alles; darunter jede Richtung für sich"):
        (
            "[Auflager:Sg] of the [Knoten:sg] – pinned holds every [Verschiebung:sg], roller only "
            "the vertical one, fixed everything; below, each direction on its own"),
    "Lagerkraft nach oben positiv": "[Auflagerkraft:Sg] positive upwards",
    "Lagerkraft positiv entlang der Achsen des Systems":
        "[Auflagerkraft:Sg] positive along the [Achse:pl] of the system",
    "Lagerkräfte auf das Tragwerk": "[Auflagerkraft:Pl] on the [Tragwerk:sg]",
    "Last – auf eine Linie klicken, eine Einzellast oder ein Moment auch an einen Knoten":
        "[Last:Sg] – click on a line; [Einzellast:a] or [Moment:a] also on [Knoten:a]",
    "Last ↓ positiv": "[Last:Sg] ↓ positive",
    "Linie – ein Stab, sobald sie einen Querschnitt hat":
        "Line – [Stab:a] once it has [Querschnitt:a]",
    "Linienlager {lager}: fest oder gebettet":
        "Line [Auflager:pl] {lager}: fixed or on [Bettung:sg]",
    "M > 0 zieht dort · N > 0 ist Zug": "M > 0 causes tension there · N > 0 is tension",
    "M_y > 0 zieht dort": "M_y > 0 causes tension there",
    (
        "Mit dem Material «gemäss Querschnitt» stehen nur Querschnitte aus einer Platte oder "
        "Querschnittsanalyse zur Wahl – nur sie bringen einen Beton mit."):
        (
            "With the [Material:sg] “from [Querschnitt:sg]”, only [Querschnitt:pl] from [Platte:a]"
            " or [Querschnittsanalyse:a] can be chosen – only they bring [Beton:a] with them."),
    (
        "N > 0 Zug; M_y > 0 zieht an der gestrichelten Faser, auf der Seite von z; M_z > 0 an der "
        "Seite von y; T dreht im Rechtssinn um x"):
        (
            "N > 0 tension; M_y > 0 causes tension at the dashed fibre, on the z side; M_z > 0 on "
            "the y side; T turns right-handed about x"),
    "N > 0 ist Zug": "N > 0 is tension",
    "Noch kein Diagramm.": "No [Diagramm:sg] yet.",
    "Noch nicht gerechnet.": "Not calculated yet.",
    "Positiv in Pfeilrichtung": "Positive in the direction of the arrow",
    (
        "Positiv in Pfeilrichtung: senkrecht nach unten, in x, y oder z des Systems, längs vom "
        "Anfang zum Ende, quer in y oder z des Stabs"):
        (
            "Positive in the direction of the arrow: vertically downwards, in x, y or z of the "
            "system, longitudinally from start to end, transversely in y or z of the [Stab:sg]"),
    (
        "Positiv in Pfeilrichtung: senkrecht nach unten, quer zur gestrichelten Faser, längs vom "
        "Anfang zum Ende"):
        (
            "Positive in the direction of the arrow: vertically downwards, transverse towards the "
            "dashed fibre, longitudinally from start to end"),
    "Senkrecht und waagrecht je Meter Projektion statt je Meter Stab":
        "Vertical and horizontal per metre of projection instead of per metre of [Stab:sg]",
    "Stab {stab}": "[Stab:Sg] {stab}",
    (
        "Um welche Achse das Moment dreht: senkrecht nach unten, x, y oder z des Systems, längs – "
        "ein Torsionsmoment – oder quer in y oder z des Stabs"):
        (
            "About which [Achse:sg] the [Moment:sg] turns: vertically downwards, x, y or z of the "
            "system, longitudinal – [Torsionsmoment:a] – or transverse in y or z of the [Stab:sg]"),
    "Unter «Statik-Analyse» einen Lastfall oder eine Kombination wählen.":
        "Choose [Lastfall:a] or a combination under “Static analysis”.",
    "Verschiedene Arten – ihre Werte einzeln bearbeiten.":
        "Different types – edit their values individually.",
    "Wert am Ende der Linie – leer: wie am Anfang":
        "Value at the end of the line – empty: as at the start",
    (
        "Wie weit der Querschnitt um die Achse des Stabs gedreht ist – er dreht y und z des Stabs,"
        " die gestrichelte Faser und die Linienlager quer"):
        (
            "How far the [Querschnitt:sg] is turned about the [Achse:sg] of the [Stab:sg] – it "
            "turns y and z of the [Stab:sg], the dashed fibre and the transverse line "
            "[Auflager:pl]"),
    "Wo die Last steht: in % der Linie ab ihrem Anfang":
        "Where the [Last:sg] is: in % of the line from its start",
    "Zu welchem Lastfall die Lasten gehören": "Which [Lastfall:sg] the [Last:pl] belong to",
    "Zugseite": "Tension side",
    (
        "auf der Seite von z: an einem Stab, der waagrecht liegt, unten – «Umkehren» tauscht "
        "Anfang und Ende und dreht β so, dass der Querschnitt bleibt, wie er steht"):
        (
            "on the z side: at the bottom of a horizontal [Stab:sg] – “Reverse” swaps start and "
            "end and turns β so that the [Querschnitt:sg] stays as it is"),
    (
        "der Schubmodul für die Torsion: G_cm = E_cm / (2 · (1 + ν_c)) des Betons, G_a des "
        "Baustahls (SIA 263:2013, 3.2.2.1)"):
        (
            "the [Schub:sg] modulus for [Torsion:sg]: G_cm = E_cm / (2 · (1 + ν_c)) of the "
            "[Beton:sg], G_a of the [Baustahl:sg] (SIA 263:2013, 3.2.2.1)"),
    "der Stab mit dem Wert steht klein daneben":
        "the [Stab:sg] with the value is shown small next to it",
    "die Lagerkräfte auf das Tragwerk": "the [Auflagerkraft:pl] on the [Tragwerk:sg]",
    "die Lagerkräfte und -momente auf das Tragwerk":
        "the [Auflagerkraft:pl] and reaction [Moment:pl] on the [Tragwerk:sg]",
    "die Werte an den Enden und je Stab die grössten, mit Punkt und Stelle":
        "the values at the ends and the largest per [Stab:sg], with point and position",
    (
        "die Zugseite: an einer neuen Linie unten, an einer senkrechten links – im Fenster des "
        "Stabs umzuschalten; die Lasten bleiben dabei, wo sie wirken"):
        (
            "the tension side: at the bottom of a new line, on the left of a vertical one – can be"
            " switched in the window of the [Stab:sg]; the [Last:pl] stay where they act"),
    (
        "drehen: mit der rechten Maustaste ziehen, oder mit der linken bei gedrückter Alt-Taste – "
        "Alt mit einem Klick setzt einen Punkt ohne Fangen; oder ein Knopf: 3D, x-y, x-z, y-z; E "
        "legt die Arbeitsebene durch den gefangenen Punkt"):
        (
            "rotate: drag with the right mouse button, or with the left while holding Alt – Alt "
            "with a click sets a point without snapping; or a button: 3D, x-y, x-z, y-z; E puts "
            "the working plane through the snapped point"),
    "ein Lastfall oder eine Kombination – gerechnet wird jeder Fall":
        "[Lastfall:a] or a combination – every case is calculated",
    (
        "ein Stahlprofil aus der Tabelle – A und I_y oder I_z aus seinen Massen, in cm² und cm⁴; y"
        " ist die starke Achse, der Steg liegt dann in der Ebene des Rahmens"):
        (
            "a steel [Profil:sg] from the table – A and I_y or I_z from its dimensions, in cm² and"
            " cm⁴; y is the strong [Achse:sg], the [Steg:sg] then lies in the plane of the "
            "[Rahmen:sg]"),
    (
        "ein Stahlprofil aus der Tabelle – y ist die starke Achse; bei β = 0 steht der Steg in der"
        " lotrechten Ebene des Stabs, gedreht wird mit dem Drehwinkel β der Linie"):
        (
            "a steel [Profil:sg] from the table – y is the strong [Achse:sg]; at β = 0 the "
            "[Steg:sg] stands in the vertical plane of the [Stab:sg], it is turned with the "
            "[Verdrehung:sg] β of the line"),
    "ein Streifen b × h der gewählten Platte": "a strip b × h of the selected [Platte:sg]",
    (
        "ein Streifen b × h der gewählten Platte – b waagrecht bei β = 0: I_y = b · h³ / 12, I_z ="
        " h · b³ / 12, I_T des Rechtecks"):
        (
            "a strip b × h of the selected [Platte:sg] – b horizontal at β = 0: I_y = b · h³ / 12,"
            " I_z = h · b³ / 12, I_T of the rectangle"),
    "einer aus dem Projekt: E = E_a und ρ_a (SIA 263:2013, 3.2.2.1)":
        "one from the [Projekt:sg]: E = E_a and ρ_a (SIA 263:2013, 3.2.2.1)",
    (
        "einer aus dem Projekt: E = E_cm und ρ des Stahlbetons, die Bewehrung steckt darin – zu "
        "ändern in der App «Materialien»"):
        (
            "one from the [Projekt:sg]: E = E_cm and ρ of [Stahlbeton:sg], the [Bewehrung:sg] is "
            "included – edit in the “[Material:Pl]” app"),
    "eingespannt": "fixed",
    "für das Eigengewicht ρ · g · A, mit g = 10 m/s²":
        "for the [Eigengewicht:sg] ρ · g · A, with g = 10 m/s²",
    "gelenkig": "pinned",
    "gestrichelte Faser: die Zugseite": "dashed fibre: the tension side",
    "grösste Verschiebung {u} mm · überhöht {faktor}-fach":
        "largest [Verschiebung:sg] {u} mm · exaggerated {faktor}×",
    "im Gegenuhrzeigersinn positiv, ebenso Momentlasten":
        "positive counter-clockwise, as are applied [Moment:pl]",
    "im Rechtssinn um ihre Achse, ebenso Momentlasten":
        "right-handed about its [Achse:sg], as are applied [Moment:pl]",
    "je Richtung": "per direction",
    "je Stab der Verlauf, positiv auf der Seite der gestrichelten Faser":
        "the distribution per [Stab:sg], positive on the side of the dashed fibre",
    (
        "je Stab der Verlauf: M_y und V_z zur Seite von z des Stabs, M_z und V_y zur Seite von y; "
        "N und T dort, wo man sie besser sieht"):
        (
            "the distribution per [Stab:sg]: M_y and V_z towards the z side of the [Stab:sg], M_z "
            "and V_y towards the y side; N and T where they are easier to see"),
    "je Stab die Verdrehung φ des Querschnitts in mrad, im Gegenuhrzeigersinn positiv":
        (
            "per [Stab:sg] the [Verdrehung:sg] φ of the [Querschnitt:sg] in mrad, positive "
            "counter-clockwise"),
    "je m Projektion": "per m of projection",
    "kein": "none",
    "keine Verschiebung": "no [Verschiebung:sg]",
    "links": "left",
    "nach Baustatik: N > 0 Zug, M > 0 zieht an der gestrichelten Faser, dM/dx = V − m":
        (
            "as in structural analysis: N > 0 tension, M > 0 causes tension at the dashed fibre, "
            "dM/dx = V − m"),
    "oben": "top",
    (
        "positiv in Pfeilrichtung: senkrecht nach unten, in x, y oder z des Systems, längs vom "
        "Anfang zum Ende, quer in y oder z des Stabs"):
        (
            "positive in the direction of the arrow: vertically downwards, in x, y or z of the "
            "system, longitudinally from start to end, transversely in y or z of the [Stab:sg]"),
    (
        "positiv in Pfeilrichtung: senkrecht nach unten, waagrecht nach rechts, quer zur "
        "gestrichelten Faser, längs vom Anfang zum Ende"):
        (
            "positive in the direction of the arrow: vertically downwards, horizontally to the "
            "right, transverse towards the dashed fibre, longitudinally from start to end"),
    "projiziert": "projected",
    "rechts": "right",
    "unten": "bottom",
    "verschieblich": "roller",
    (
        "vom Material des Stabs – «gemäss Querschnitt» E₀ = E_cm des Betons der Platte oder "
        "Analyse, auf Wunsch E_eq bei N und M, für EA und EI (für EA eine Näherung)"):
        (
            "from the [Material:sg] of the [Stab:sg] – “from [Querschnitt:sg]” E₀ = E_cm of the "
            "[Beton:sg] of the [Platte:sg] or analysis, optionally E_eq at N and M, for EA and EI "
            "(for EA [Näherung:a])"),
    (
        "vom Material des Stabs – «gemäss Querschnitt» E₀ = E_cm des Betons der Platte oder "
        "Analyse, auf Wunsch E_eq bei N und M, für EA, EI_y und EI_z (für EA und EI_z eine "
        "Näherung); GI_T bleibt bei G_cm"):
        (
            "from the [Material:sg] of the [Stab:sg] – “from [Querschnitt:sg]” E₀ = E_cm of the "
            "[Beton:sg] of the [Platte:sg] or analysis, optionally E_eq at N and M, for EA, EI_y "
            "and EI_z (for EA and EI_z [Näherung:a]); GI_T stays at G_cm"),
    "wie Anfang": "as start",
    (
        "wie die Linie M–E_eq der Spannung-Dehnung-Analyse: ungerissen bis zum Rissmoment, darüber"
        " gerissen; M > 0 zieht unten – bei einer Platte immer in x-Richtung, Zug unten"):
        (
            "like the M–E_eq line of the [Spannung:sg]-[Dehnung:sg] analysis: uncracked up to the "
            "[Rissmoment:sg], cracked above it; M > 0 causes tension at the bottom – for "
            "[Platte:a] always in the x-direction, tension at the bottom"),
    "wählt man an der Linie: der Beton ihrer Platte oder Analyse":
        "chosen at the line: the [Beton:sg] of its [Platte:sg] or analysis",
    "wählt man an der Linie: der Beton ihrer Platte oder Analyse, mit E_cm und G_cm":
        "chosen at the line: the [Beton:sg] of its [Platte:sg] or analysis, with E_cm and G_cm",
    "x nach rechts, z nach oben, m": "x to the right, z upwards, m",
    "x nach rechts, z nach oben; Verschiebungen positiv entlang der Achsen":
        "x to the right, z upwards; [Verschiebung:pl] positive along the [Achse:pl]",
    "x und y waagrecht, z nach oben, ein Rechtssystem; Verschiebungen positiv entlang der Achsen":
        (
            "x and y horizontal, z upwards, a right-handed system; [Verschiebung:pl] positive "
            "along the [Achse:pl]"),
    "x und y waagrecht, z nach oben, m": "x and y horizontal, z upwards, m",
    (
        "x vom Anfang zum Ende, z nach unten in der lotrechten Ebene durch den Stab, y = z × x; an"
        " einem lotrechten Stab ist y die Achse −y des Systems. Der Drehwinkel β dreht y und z im "
        "Rechtssinn um x"):
        (
            "x from start to end, z downwards in the vertical plane through the [Stab:sg], y = z ×"
            " x; on a vertical [Stab:sg], y is the [Achse:sg] −y of the system. The "
            "[Verdrehung:sg] β turns y and z right-handed about x"),
    "{art} in {einheit}": "{art} in {einheit}",
    "{fall} (Kombination)": "{fall} (combination)",
    "{gelenk} am Anfang": "{gelenk} at the start",
    "{gelenk} am Ende": "{gelenk} at the end",
    "{groessen} in {einheit}": "{groessen} in {einheit}",
    "{n} Knoten": "{n} [Knoten:pl]",
    "{n} Lasten": "{n} [Last:pl]",
    "{stab} bei x = {x} m": "{stab} at x = {x} m",
    "über jedem Diagramm: 3D, x-y, x-z oder y-z – nur fürs Auge, sie wird nicht gespeichert":
        "above each [Diagramm:sg]: 3D, x-y, x-z or y-z – for display only, it is not saved",
    "– Material wählen –": "– choose [Material:a] –",
    "– kein Stab –": "– no [Stab:sg] –",
    "– kein Stab: noch kein Querschnitt –": "– no [Stab:sg]: no [Querschnitt:sg] yet –",
    "– noch kein Material im System –": "– no [Material:sg] in the system yet –",
    "Ein Lager, das sich verschiebt oder dreht, gehört an einen Knoten – dort klicken.":
        "[Auflager:A] that moves or rotates belongs at [Knoten:a] – click there.",
    "Eine Lagerverdrehung positiv im Gegenuhrzeigersinn":
        "A [Auflager:sg] [Verdrehung:sg] is positive counter-clockwise",
    "Eine Lagerverdrehung positiv im Rechtssinn um ihre Drehachse":
        (
            "A [Auflager:sg] [Verdrehung:sg] is positive right-handed about its [Achse:sg] of "
            "[Verdrehung:sg]"),
    (
        "Verteilt liegt eine Last auf der ganzen Linie; einzeln dort, wo geklickt wird, oder an "
        "einem Knoten. Ein Lager, das sich verschiebt oder dreht, an seinem Knoten."):
        (
            "A distributed [Last:sg] lies on the whole line; a single one where you click, or at "
            "[Knoten:a]. [Auflager:A] that moves or rotates, at its [Knoten:sg]."),
    "{was}: auf eine Linie klicken": "{was}: click on a line",
    "{was}: auf eine Linie oder einen Knoten klicken": "{was}: click on a line or [Knoten:a]",
    "{was}: auf einen Knoten mit Lager klicken": "{was}: click on [Knoten:a] with [Auflager:a]",
    "Ein Vielfaches von EA, etwa 2 oder 1/3 – ∞, getippt auch «inf»: der Stab dehnt sich nicht":
        (
            "A multiple of EA, for example 2 or 1/3 – ∞, also typed as “inf”: the [Stab:sg] does "
            "not stretch"),
    "Ein Vielfaches von EI, etwa 2 oder 1/3 – ∞, getippt auch «inf»: der Stab biegt sich nicht":
        (
            "A multiple of EI, for example 2 or 1/3 – ∞, also typed as “inf”: the [Stab:sg] does "
            "not bend"),
    "Ein neuer Stab hat 1 · EI und 1 · EA – zu ändern, wenn er gewählt ist.":
        "A new [Stab:sg] has 1 · EI and 1 · EA – it can be changed once it is selected.",
    (
        "L die Bezugslänge, EI und EA die Steifigkeiten, k und k_φ die Federn, q, F und M die "
        "Lasten – jede Zahl ist ein Vielfaches davon, genau als Bruch: 1/3, 0.25, ∞"):
        (
            "L the reference length, EI and EA the [Steifigkeit:pl], k and k_φ the springs, q, F "
            "and M the [Last:pl] – every number is a multiple of them, exact as a fraction: 1/3, "
            "0.25, ∞"),
    "Senkrecht und waagrecht je Länge der Projektion statt je Länge des Stabs":
        "Vertical and horizontal per length of projection instead of per length of [Stab:sg]",
    "Stab – mit 1 · EI und 1 · EA, zu ändern, wenn er gewählt ist":
        "[Stab:Sg] – with 1 · EI and 1 · EA, can be changed once it is selected",
    "Wo die Last steht: als Anteil der Stablänge ℓ ab ihrem Anfang, etwa 1/3":
        (
            "Where the [Last:sg] is: as a fraction of the [Stab:sg] length ℓ from its start, for "
            "example 1/3"),
    "alle Lasten in diesem einen Zeichen, etwa F = q · L":
        "all [Last:pl] in this one symbol, for example F = q · L",
    "alle Steifigkeiten in diesem einen Zeichen, etwa EA = 1000 · EI/L²":
        "all [Steifigkeit:pl] in this one symbol, for example EA = 1000 · EI/L²",
    "das verschobene System, überhöht – je Stab der grösste Ausschlag":
        "the displaced system, exaggerated – per [Stab:sg] the largest [Verschiebung:sg]",
    (
        "die Bilder brauchen Zahlen: sie zeichnen mit L, EI und q gleich 1 und den Verhältnissen "
        "hier – auch wo die Formeln allgemein bleiben"):
        (
            "the pictures need numbers: they are drawn with L, EI and q equal to 1 and the ratios "
            "here – even where the formulas stay general"),
    "die Lagerkräfte auf das Tragwerk, als Formel":
        "the [Auflagerkraft:pl] on the [Tragwerk:sg], as a formula",
    (
        "die Zugseite: an einem neuen Stab unten, an einem senkrechten links – im Fenster des "
        "Stabs umzuschalten"):
        (
            "the tension side: at the bottom of a new [Stab:sg], on the left of a vertical one – "
            "can be switched in the window of the [Stab:sg]"),
    "in EI oder EA": "in EI or EA",
    "in q, F oder M": "in q, F or M",
    "je Länge der Projektion": "per length of projection",
    "je Stab der Verlauf als Formel, positiv auf der Seite der gestrichelten Faser":
        "the distribution per [Stab:sg] as a formula, positive on the side of the dashed fibre",
    (
        "je Stab die Verschiebung in x und z des Systems und die Verdrehung, als Formel – u_x und "
        "u_z quer zum Stab zu der Seite, in die ihre Achse zeigt"):
        (
            "per [Stab:sg] the [Verschiebung:sg] in x and z of the system and the [Verdrehung:sg],"
            " as a formula – u_x and u_z across the [Stab:sg], towards the side their [Achse:sg] "
            "points to"),
    "jede Formel behält EI, EA, k, k_φ und q, F, M – bei grossen Systemen werden sie lang":
        "every formula keeps EI, EA, k, k_φ and q, F, M – in large systems they become long",
    (
        "wo ein grösster oder kleinster Wert liegt, als Vielfaches von L ab dem Anfang des Stabs –"
        " nur, wo sie nicht davon abhängt, wie die Zeichen zueinander stehen"):
        (
            "where a largest or smallest value lies, as a multiple of L from the start of the "
            "[Stab:sg] – only where it does not depend on how the symbols relate to each other"),
    "x nach rechts, z nach oben, in Vielfachen von L":
        "x to the right, z upwards, in multiples of L",
    "{art} als Vielfaches von {zeichen}": "{art} as a multiple of {zeichen}",
    (
        "das verschobene System, überhöht – je Stab die grösste Durchbiegung gegenüber den "
        "Auflagern (SIA 262:2025, 4.4.3.1.1), kurzzeitig und ungerissen"):
        (
            "the displaced system, exaggerated – per [Stab:sg] the largest [Durchbiegung:sg] from "
            "the [Auflager:pl] (SIA 262:2025, 4.4.3.1.1), short-term and uncracked"),
    (
        "das verschobene System, überhöht – je Stab die grössten Durchbiegungen f_y und f_z "
        "gegenüber den Auflagern, kurzzeitig und ungerissen"):
        (
            "the displaced system, exaggerated – per [Stab:sg] the largest [Durchbiegung:pl] f_y "
            "and f_z from the [Auflager:pl], short-term and uncracked"),
    "kurzzeitig und ungerissen, mit dem eingesetzten E; beim Kragarm ist L die doppelte Länge":
        "short-term and uncracked, with the E entered; for [Kragarm:a], L is twice the length",
    "{durchbiegung} gegenüber den Auflagern": "{durchbiegung} from the [Auflager:pl]",
    "{groessen} in {einheit} gegenüber den Auflagern":
        "{groessen} in {einheit} from the [Auflager:pl]",
    (
        "Aus {n} {n:Kombination|Kombinationen}. Werte aus verschiedenen Kombinationen wirken nicht"
        " gleichzeitig."):
        (
            "From {n} {n:combination|combinations}. Values from different combinations do not act "
            "at the same time."),
    "Grösster Wert: {wert}, {stab} bei x = {x} m, aus «{fall}»":
        "Largest value: {wert}, {stab} at x = {x} m, from “{fall}”",
    "Kleinster Wert: {wert}, {stab} bei x = {x} m, aus «{fall}»":
        "Smallest value: {wert}, {stab} at x = {x} m, from “{fall}”",
    "Im Bild je Wert der grösste Betrag.": "The picture shows the largest magnitude of each value.",
    "Keine Kombination dafür.": "No combination for this.",
    "Noch keine Kombination gewählt.": "No combination selected yet.",
    "Unter «Statik-Analyse» die Kombinationen anklicken, die zählen.":
        "Under “Static analysis”, click on the combinations that count.",
    "aus «{fall}»": "from “{fall}”",
    "{name}, grösst": "{name}, largest",
    "{name}, kleinst": "{name}, smallest",
    "{stab} bei x = {x} m, aus «{fall}»": "{stab} at x = {x} m, from “{fall}”",
    "{wert} aus «{fall}»": "{wert} from “{fall}”",
}
