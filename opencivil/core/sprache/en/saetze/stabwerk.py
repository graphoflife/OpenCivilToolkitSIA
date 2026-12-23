# Die Sätze aus opencivil/stabwerk/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Stegdicke": "[Steg:Sg] thickness",
    "Abstand des Schwerpunkts vom oberen Rand":
        "Distance of the [Schwerpunkt:sg] from the top [Rand:sg]",
    "Anfang": "Start",
    "Aussendurchmesser": "Outer diameter",
    "Bei Linienlagern und Bettung steht die Summe; ihr Moment um den Ursprung.":
        (
            "For line [Auflager:pl] and [Bettung:sg], the sum is given; its [Moment:sg] about the "
            "origin."),
    "Biegesteifigkeit um y": "[Biegesteifigkeit:Sg] about y",
    "Biegesteifigkeit um z": "[Biegesteifigkeit:Sg] about z",
    "Dehnsteifigkeit": "Axial [Steifigkeit:sg]",
    (
        "Der Querschnitt ist vom Anfang des Stabs her gesehen, seine Unterseite auf der "
        "gestrichelten Faser: N, V_z, M_y und T sind die des Systems, M_z und V_y haben das andere"
        " Vorzeichen (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "The [Querschnitt:sg] is viewed from the start of the [Stab:sg], its underside on the "
            "dashed fibre: N, V_z, M_y and T are those of the system, M_z and V_y have the "
            "opposite sign (by default, not looked up)."),
    "Dichte": "Density",
    (
        "Die Achse des Stabs liegt im Schwerpunkt des Querschnitts, y_S = {e_g_y_s_formatiert_mm} "
        "mm und z_S = {e_g_z_s_formatiert_mm} mm: dort wirken die Schnittgrössen des Systems wie "
        "jeder Lastfall der Analyse."):
        (
            "The [Achse:sg] of the [Stab:sg] lies at the [Schwerpunkt:sg] of the [Querschnitt:sg],"
            " y_S = {e_g_y_s_formatiert_mm} mm and z_S = {e_g_z_s_formatiert_mm} mm: the "
            "[Schnittgrösse:pl] of the system act there, as does every [Lastfall:sg] of the "
            "analysis."),
    "Eigengewicht je Meter, {name}, {m.name}": "[Eigengewicht:Sg] per metre, {name}, {m.name}",
    "Einzellast": "[Einzellast:Sg]",
    "Einzelmoment": "Point [Moment:sg]",
    "Feder {halt_feder_faktor:g} {einheit}": "Spring {halt_feder_faktor:g} {einheit}",
    "Flächenträgheitsmoment": "[Trägheitsmoment:Sg]",
    "Flächenträgheitsmoment um y": "[Trägheitsmoment:Sg] about y",
    "Flächenträgheitsmoment um z": "[Trägheitsmoment:Sg] about z",
    "Gelenk": "[Gelenk:Sg]",
    "Kreises": "circle",
    "Kreisring": "Annulus",
    "Linienmoment": "Line [Moment:sg]",
    "Querschnitt «{name}»: kein E_eq – {befund.grund}":
        "[Querschnitt:Sg] “{name}”: no E_eq – {befund.grund}",
    "Querschnitt «{q.name}»: {q.fehler}": "[Querschnitt:Sg] “{q.name}”: {q.fehler}",
    "Querschnittsfläche": "[Querschnitt:Sg] area",
    "Rechteckrohr": "Rectangular [Rohr:sg]",
    "Rechtecks": "rectangle",
    "Schubmodul": "[Schub:Sg] modulus",
    "Steifigkeitsmatrix {teilname_e_t}, L = {t.L:.3f} m (kN, m)":
        "[Steifigkeit:Sg] matrix {teilname_e_t}, L = {t.L:.3f} m (kN, m)",
    "Torsionssteifigkeit": "Torsional [Steifigkeit:sg]",
    "Verdrehung nicht bestimmbar, da keine Steifigkeit":
        "[Verdrehung:Sg] cannot be determined, since there is no [Steifigkeit:sg]",
    "grösst": "largest",
    "längs zum Stab": "along the [Stab:sg]",
    "massgebend für": "governing for",
    "quer zum Stab": "transverse to the [Stab:sg]",
    "quer, in y des Stabs": "transverse, in y of the [Stab:sg]",
    "quer, in z des Stabs": "transverse, in z of the [Stab:sg]",
    "{stab}: Bettung, Summe": "{stab}: [Bettung:sg], sum",
    "{stab}: Lasten geradewegs ins Linienlager":
        "{stab}: [Last:pl] directly into the line [Auflager:sg]",
    (
        "{wer}: y und z sind keine Hauptachsen – |I_yz| = {_traegheit_abs_i_yz} ist {anteil} von "
        "min(I_y; I_z) = {_traegheit_kleiner}. Gerechnet wird ohne I_yz; in Wirklichkeit krümmt "
        "ein Moment um die steifere Achse {was} auch um die andere, um {anteil} davon. {folge}"):
        (
            "{wer}: y and z are not principal [Achse:pl] – |I_yz| = {_traegheit_abs_i_yz} is "
            "{anteil} of min(I_y; I_z) = {_traegheit_kleiner}. Computed without I_yz; in reality a"
            " [Moment:sg] about the stiffer [Achse:sg] {was} also produces [Krümmung:sg] about the"
            " other one, {anteil} of it. {folge}"),
    (
        "Das System ist beweglich – die Steifigkeitsmatrix ist singulär und lässt sich nicht "
        "invertieren. Ohne Widerstand bewegen sich: {liste}. {rat}"):
        (
            "The system is a mechanism – the [Steifigkeit:sg] matrix is singular and cannot be "
            "inverted. Moving without [Widerstand:sg]: {liste}. {rat}"),
    "Es fehlt ein Lager, ein Stab oder ein Gelenk ist zu viel.":
        "[Auflager:A] is missing, or there is one [Stab:sg] or [Gelenk:sg] too many.",
    "Querschnitt «{q.name}»": "[Querschnitt:Sg] “{q.name}”",
    (
        "Steifigkeit: E_cm des Betons, E_a des Baustahls oder das E eines eigenen Materials; bei "
        "einem Querschnitt aus Platte oder Querschnittsanalyse wahlweise sein E_eq bei N und M, "
        "eine Sekantensteifigkeit (SIA 262:2025, 4.1.4.1.2). Gerechnet am ungerissenen "
        "Querschnitt, wie die Norm es für die Analyse in der Regel vorsieht (4.1.4.1.3), aber ohne"
        " die Bewehrung und ohne Schubverformung. Gleichgewicht am unverformten System (Theorie 1."
        " Ordnung): das gilt, solange die Wirkungen 2. Ordnung klein bleiben (4.1.3.2.2). Schlanke"
        " Druckglieder sind nach 4.3.7 nachzuweisen; eine Schiefstellung nach 4.1.3.2.3, (17) "
        "lässt sich als waagrechte Last ansetzen."):
        (
            "[Steifigkeit:Sg]: E_cm of the [Beton:sg], E_a of the [Baustahl:sg] or the E of a "
            "user-defined [Material:sg]; for a [Querschnitt:sg] from [Platte:a] or "
            "[Querschnittsanalyse:a], optionally its E_eq at N and M, a secant [Steifigkeit:sg] "
            "(SIA 262:2025, 4.1.4.1.2). Calculated on the uncracked [Querschnitt:sg], as the "
            "[Norm:sg] generally provides for the analysis (4.1.4.1.3), but without the "
            "[Bewehrung:sg] and without [Schub:sg] [Verformung:sg]. [Gleichgewicht:Sg] on the "
            "undeformed system (first-order theory): this holds as long as second-order effects "
            "remain small (4.1.3.2.2). Slender [Bauteil:pl] in compression are to be verified "
            "according to 4.3.7; an inclination according to 4.1.3.2.3, (17) can be applied as a "
            "horizontal [Last:sg]."),
    "Verformungen und Schnittgrössen sind darum nur genähert.":
        "[Verformung:Pl] and [Schnittgrösse:pl] are therefore only approximate.",
    "({i}, {j}) liegt ausserhalb des Profils (Zeile {i} beginnt bei {m}).":
        "({i}, {j}) lies outside the skyline (row {i} starts at {m}).",
    "Alle Stäbe sind dort gelenkig angeschlossen; die Drehung ist gestrichen und null gesetzt.":
        "All [Stab:pl] are pinned there; the [Verdrehung:sg] is removed and set to zero.",
    "Arbeitsgleiche Knotenkräfte der Lasten auf einem Stab":
        "Work-equivalent nodal forces of the [Last:pl] on a [Stab:sg]",
    "Arbeitsgleiche Knotenkräfte der Lasten, je Ebene":
        "Work-equivalent nodal forces of the [Last:pl], per plane",
    "Aus dem Balkensystem kommt kein Lastfall.": "The [Balkensystem:sg] provides no [Lastfall:sg].",
    "Bettung eines Stabs, je Ebene quer und längs":
        "[Bettung:Sg] of a [Stab:sg], per plane, transverse and longitudinal",
    "Bettung eines Stabs, quer und längs":
        "[Bettung:Sg] of a [Stab:sg], transverse and longitudinal",
    "Bettung {feder:g} {einheit}": "[Bettung:Sg] {feder:g} {einheit}",
    "Biegelinie und Längsverschiebung": "Elastic curve and longitudinal [Verschiebung:sg]",
    "Biegelinien, Längsverschiebung und Verdrillung":
        "Elastic curves, longitudinal [Verschiebung:sg] and twist",
    (
        "Dabei verschiebt sich nichts: Stäbe drehen sich um ihre Achse, und nichts hält sie "
        "dagegen. Das behebt ein Lager, das diese Drehung festhält – oder ein Gelenk an beiden "
        "Enden: dann trägt der Stab keine Torsion."):
        (
            "Nothing is displaced: [Stab:pl] turn about their [Achse:sg], and nothing restrains "
            "them. This is fixed by [Lager:a] that holds this [Verdrehung:sg] – or by [Gelenk:a] "
            "at both ends: then the [Stab:sg] carries no [Torsion:sg]."),
    "Dehn- und Biegesteifigkeit müssen grösser als null sein.":
        "Axial and flexural [Steifigkeit:sg] must be greater than zero.",
    "Dehn-, Biege- und Torsionssteifigkeit müssen grösser als null sein.":
        "Axial, flexural and torsional [Steifigkeit:sg] must be greater than zero.",
    (
        "Der Drehwinkel β dreht y und z des Stabs im Rechtssinn um seine x-Achse. Bei einem "
        "lotrechten Stab ist y vor der Drehung die Achse −Y des Systems."):
        (
            "The angle β turns y and z of the [Stab:sg] clockwise about its x-[Achse:sg]. For a "
            "vertical [Stab:sg], y before the [Verdrehung:sg] is the [Achse:sg] −Y of the system."),
    "Der Steg t_w ist breiter als der Flansch b.":
        "The [Steg:sg] t_w is wider than the [Flansch:sg] b.",
    "Die Flansche sind zusammen dicker als die Höhe h.":
        "Together the [Flansch:pl] are thicker than the height h.",
    "Die Wand t ist zu dick: 2·t muss kleiner als D sein.":
        "The thickness t is too large: 2·t must be less than D.",
    "Die Wand t ist zu dick: 2·t muss kleiner als b und h sein.":
        "The thickness t is too large: 2·t must be less than b and h.",
    "Die massgebenden Stellen": "The governing locations",
    "Die rechte Seite hat {len_f} statt {n} Zahlen.":
        "The right-hand side has {len_f} instead of {n} numbers.",
    "Eigengewicht, «{name}» aus {m.name}": "[Eigengewicht:Sg], “{name}” of {m.name}",
    "Ein Block braucht verschiedene Unbekannte.": "A block needs distinct unknowns.",
    (
        "Ein Gelenk gibt dem Stabende eine eigene Drehung als Unbekannte; der Knoten dreht sich "
        "unabhängig davon."):
        (
            "[Gelenk:A] gives the end of the [Stab:sg] its own [Verdrehung:sg] as an unknown; the "
            "[Knoten:sg] rotates independently of it."),
    (
        "Ein Gelenk löst am Stabende alle drei Momente, wie ein Kugelgelenk (nach Vorgabe, nicht "
        "nachgeschlagen): das Stabende bekommt eigene Drehungen als Unbekannte. Mit Gelenken an "
        "beiden Enden trägt ein Stab keine Torsion."):
        (
            "[Gelenk:A] releases all three [Moment:pl] at the end of the [Stab:sg], like a ball "
            "joint (by default, not looked up): the end of the [Stab:sg] gets its own "
            "[Verdrehung:pl] as unknowns. With [Gelenk:pl] at both ends a [Stab:sg] carries no "
            "[Torsion:sg]."),
    "Ein Stab im Raum: drei ebene Stäbe": "A [Stab:sg] in space: three plane [Stab:pl]",
    "Eine Last im Fall «{fall.name}» liegt auf «{last.stab}», den es nicht gibt.":
        "[Last:A] in case “{fall.name}” lies on “{last.stab}”, which does not exist.",
    "Eine Vorlage «{schluessel}» gibt es nicht. Möglich sind: {moeglich}.":
        "There is no [Vorlage:sg] “{schluessel}”. Possible are: {moeglich}.",
    "Extremwerte": "Extreme values",
    "Gesamtsteifigkeitsmatrix (kN, m)": "Global [Steifigkeit:sg] matrix (kN, m)",
    "Gesamtsteifigkeitsmatrix und Gleichungssystem":
        "Global [Steifigkeit:sg] matrix and system of equations",
    "Gleichgewichtsprobe (Moment um den Ursprung)":
        "[Gleichgewicht:Sg] check ([Moment:sg] about the origin)",
    "Je Zeile eine erste Spalte.": "One starting position per row.",
    (
        "Kein Stab – es gibt nichts zu rechnen. Eine Linie wird zum Stab, sobald sie Querschnitt "
        "und Material hat."):
        (
            "No [Stab:sg] – there is nothing to calculate. A line becomes a [Stab:sg] as soon as "
            "it has a [Querschnitt:sg] and a [Material:sg]."),
    "Keine Beiwerte – die Kombination ist leer.": "No factors – the combination is empty.",
    (
        "Knotenlast am Knoten {last.knoten} (Fall «{fall.name}»): dort ist kein Stab, der sie "
        "aufnimmt."):
        (
            "Nodal [Last:sg] at [Knoten:sg] {last.knoten} (case “{fall.name}”): there is no "
            "[Stab:sg] there to take it."),
    "Kürzere Seite": "Shorter side",
    "Kürzere Seite des Flanschs": "Shorter side of the [Flansch:sg]",
    "Kürzere Seite des Stegs": "Shorter side of the [Steg:sg]",
    "Kürzere Seite eines Flanschs": "Shorter side of a [Flansch:sg]",
    "Lagerkräfte, auf das Tragwerk": "[Auflagerkraft:Pl], acting on the [Tragwerk:sg]",
    "Lastvektor (kN, kNm) und Lösung (m, rad)": "[Last:Sg] vector (kN, kNm) and solution (m, rad)",
    "Längere Seite": "Longer side",
    "Längere Seite des Flanschs": "Longer side of the [Flansch:sg]",
    "Längere Seite des Stegs": "Longer side of the [Steg:sg]",
    "Längere Seite eines Flanschs": "Longer side of a [Flansch:sg]",
    "Mittlere Breite": "Mean width",
    (
        "Moment am Knoten {last.knoten} (Fall «{fall.name}»): alle Stäbe sind dort gelenkig "
        "angeschlossen, nichts nimmt es auf."):
        (
            "[Moment:Sg] at [Knoten:sg] {last.knoten} (case “{fall.name}”): all [Stab:pl] are "
            "pinned there, nothing takes it."),
    "Schnittgrössen an den Stabenden": "[Schnittgrösse:Pl] at the ends of the [Stab:pl]",
    "Schnittgrössen aus den Kräften an den Stabenden":
        "[Schnittgrösse:Pl] from the forces at the ends of the [Stab:sg]",
    "Schnittgrössen in den Achsen des Stabs":
        "[Schnittgrösse:Pl] in the [Achse:pl] of the [Stab:sg]",
    "Stabquerschnitte": "[Querschnitt:Pl] of the [Stab:pl]",
    (
        "Steifigkeit: E_cm und G_cm des Betons, E_a und G_a des Baustahls oder E und G eines "
        "eigenen Materials, am ungerissenen Querschnitt ohne Bewehrung und ohne Schubverformung. "
        "Bei einem Querschnitt aus einer Platte oder Querschnittsanalyse wahlweise sein E_eq bei N"
        " und M, eine Sekantensteifigkeit (SIA 262:2025, 4.1.4.1.2): es gilt für EA, EI_y und "
        "EI_z, die Torsion behält G_cm. y und z gelten als Hauptachsen des Querschnitts; das "
        "Deviationsmoment einer Querschnittsanalyse bleibt aussen vor, ab {kopplung:.0f} % von "
        "min(I_y; I_z) mit einem Hinweis (beides nach Vorgabe, nicht nachgeschlagen). Die Torsion "
        "nach St. Venant, ohne Wölbkrafttorsion und ohne den Abstand von Schubmittelpunkt und "
        "Schwerpunkt (nach Vorgabe, nicht nachgeschlagen). Beim Beton ungerissen auch die Torsion:"
        " Abminderungen für Risse und Kriechen lässt die Norm zu, sie können aber günstig oder "
        "ungünstig wirken (SIA 262:2025, 4.1.4.1.3). Gleichgewicht am unverformten System (Theorie"
        " 1. Ordnung): das gilt, solange die Wirkungen 2. Ordnung klein bleiben (4.1.3.2.2); "
        "Kippen und Knicken sind nachzuweisen."):
        (
            "[Steifigkeit:Sg]: E_cm and G_cm of the [Beton:sg], E_a and G_a of the [Baustahl:sg] "
            "or E and G of a user-defined [Material:sg], on the uncracked [Querschnitt:sg] without"
            " [Bewehrung:sg] and without [Schub:sg] [Verformung:sg]. For a [Querschnitt:sg] from a"
            " [Platte:sg] or [Querschnittsanalyse:sg], optionally its E_eq at N and M, a secant "
            "[Steifigkeit:sg] (SIA 262:2025, 4.1.4.1.2): it applies to EA, EI_y and EI_z, the "
            "[Torsion:sg] keeps G_cm. y and z are taken as principal [Achse:pl] of the "
            "[Querschnitt:sg]; the product of inertia of a [Querschnittsanalyse:sg] is "
            "disregarded, from {kopplung:.0f} % of min(I_y; I_z) with [Hinweis:a] (both by "
            "default, not looked up). [Torsion:Sg] according to St. Venant, without warping "
            "[Torsion:sg] and without the distance between [Schub:sg] centre and [Schwerpunkt:sg] "
            "(by default, not looked up). For [Beton:sg], the [Torsion:sg] is also uncracked: the "
            "[Norm:sg] allows reductions for [Riss:pl] and [Kriechen:sg], but they can act "
            "favourably or unfavourably (SIA 262:2025, 4.1.4.1.3). [Gleichgewicht:Sg] on the "
            "undeformed system (first-order theory): this holds as long as second-order effects "
            "remain small (4.1.3.2.2); [Kippen:sg] and [Knicken:sg] must be verified."),
    "Steifigkeitsmatrix eines Stabs, in seinen Achsen":
        "[Steifigkeit:Sg] matrix of a [Stab:sg], in its [Achse:pl]",
    "Steifigkeitsmatrix eines ebenen Stabs, in seinen Achsen":
        "[Steifigkeit:Sg] matrix of a plane [Stab:sg], in its [Achse:pl]",
    "Steifigkeitsmethode": "Direct [Steifigkeit:sg] [Verfahren:sg]",
    "Stellen aus dem Balkensystem": "Locations from the [Balkensystem:sg]",
    "T-Querschnitt": "T-shaped [Querschnitt:sg]",
    "Um mindestens eine Achse hält dort nichts die Drehung; sie ist gestrichen und null gesetzt.":
        (
            "About at least one [Achse:sg], nothing restrains the [Verdrehung:sg] there; it is "
            "removed and set to zero."),
    "Umfang der Mittellinie": "Perimeter of the centreline",
    (
        "V_z = dM_y/dx und V_y = dM_z/dx gelten, wo kein verteiltes Moment liegt. M_z zieht wie "
        "M_y an der Faser auf der positiven Seite seiner Achse (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "V_z = dM_y/dx and V_y = dM_z/dx hold where there is no distributed [Moment:sg]. Like "
            "M_y, M_z causes tension in the fibre on the positive side of its [Achse:sg] (by "
            "default, not looked up)."),
    "Verschiebungen der Knoten": "[Verschiebung:Pl] of the [Knoten:pl]",
    "Von den Achsen des Systems in die des Stabs":
        "From the [Achse:pl] of the system to those of the [Stab:sg]",
    "Zeile {i}: die erste Spalte {m} liegt nicht vor der Diagonale.":
        "Row {i}: the starting position {m} does not lie before the diagonal.",
    "beide": "both",
    "den Stab": "the [Stab:sg]",
    "die Last reicht von {von:g} bis {bis:g} m, der Stab ist aber {L:.3f} m lang.":
        "the [Last:sg] extends from {von:g} to {bis:g} m, but the [Stab:sg] is {L:.3f} m long.",
    "die Last steht bei {von:g} m, der Stab ist aber {L:.3f} m lang.":
        "the [Last:sg] is at {von:g} m, but the [Stab:sg] is {L:.3f} m long.",
    "ein Teil": "a part",
    "nicht bestimmbar": "indeterminable",
    "quer": "transverse",
    "quer y": "transverse y",
    "quer z": "transverse z",
    "von der Mittellinie umschlossene Fläche": "area enclosed by the centreline",
    "{k.beschreibung}, «{m.name}» (von Hand)": "{k.beschreibung}, “{m.name}” (manual)",
    "{k.beschreibung}, «{self.name}» (Bruttoquerschnitt der {self.herkunft})":
        "{k.beschreibung}, “{self.name}” (gross [Querschnitt:sg] of the {self.herkunft})",
    "{k.beschreibung}, «{self.name}» (von Hand)": "{k.beschreibung}, “{self.name}” (manual)",
    "{lager.name} am Knoten {lager.knoten}: dort ist kein Stab – das Lager hält nichts.":
        (
            "{lager.name} at [Knoten:sg] {lager.knoten}: there is no [Stab:sg] there – the "
            "[Lager:sg] holds nothing."),
    "{n} Unbekannte.": "{n} {n:unknown|unknowns}.",
    "{n} Unbekannte: {liste}.": "{n} {n:unknown|unknowns}: {liste}.",
    "{ort.stab} bei {ort.stelle:.3f} m": "{ort.stab} at {ort.stelle:.3f} m",
    "{s.beschreibung}, «{name}» aus {m.name}": "{s.beschreibung}, “{name}” of {m.name}",
    "{s.beschreibung}, «{name}» mit E_eq": "{s.beschreibung}, “{name}” with E_eq",
    "{s1.name} und {s2.name} kreuzen sich ohne Knoten – sie sind dort nicht verbunden.":
        "{s1.name} and {s2.name} cross without a [Knoten:sg] – they are not connected there.",
    "{stab_.name} hat die Länge null.": "{stab_.name} has zero length.",
    (
        "{stab_.name} ist kein Stab: eine Last darauf trägt nichts. Die Linie braucht Querschnitt "
        "und Material."):
        (
            "{stab_.name} is not a [Stab:sg]: [Last:a] on it carries nothing. The line needs a "
            "[Querschnitt:sg] and a [Material:sg]."),
    (
        "{stab_.name}, Lastfall «{fall.name}»: das Moment um die Stabachse hat keinen Halt. Mit "
        "Gelenken an beiden Enden trägt der Stab keine Torsion."):
        (
            "{stab_.name}, [Lastfall:sg] “{fall.name}”: the [Moment:sg] about the [Achse:sg] of "
            "the [Stab:sg] is not held. With [Gelenk:pl] at both ends the [Stab:sg] carries no "
            "[Torsion:sg]."),
    "{stab_.name}, Lastfall «{fall.name}»: {teil}":
        "{stab_.name}, [Lastfall:sg] “{fall.name}”: {teil}",
    "{stab_.name}: der Knoten «{knoten}» fehlt.":
        "{stab_.name}: the [Knoten:sg] “{knoten}” is missing.",
    (
        "{stab_.name}: die Bettung ist so steif, dass {teile} Stücke nötig wären; gerechnet mit "
        "{hoechstens}. Die Biegelinie ist dort nur genähert."):
        (
            "{stab_.name}: the [Bettung:sg] is so stiff that {teile} pieces would be needed; "
            "calculated with {hoechstens}. The elastic curve is only approximate there."),
    "{stab_.name}: ein federndes Linienlager braucht einen Stab, der darauf liegt.":
        "{stab_.name}: an elastic line [Auflager:sg] needs a [Stab:sg] lying on it.",
    "→ waagrecht": "→ horizontal",
    "↓ senkrecht": "↓ vertical",
    "{beschreibung}, «{name}» ({herkunft})": "{beschreibung}, “{name}” ({herkunft})",
    "{kombination}, {stab} bei x = {x:.2f} m": "{kombination}, {stab} at x = {x:.2f} m",
    "{kombination}, {stab} bei x = {x:.2f} m links": "{kombination}, {stab} at x = {x:.2f} m left",
    "{kombination}, {stab} bei x = {x:.2f} m rechts":
        "{kombination}, {stab} at x = {x:.2f} m right",
    "in z": "in z",
    (
        "Ein Lager, das sich verschiebt oder dreht, gibt diese Verschiebung u_s vor. Hält es fest,"
        " geht sie über die Steifigkeit der Stäbe als Last −K_fs · u_s ein, und die Enden der "
        "Stäbe verschieben sich um d_s mehr. An einer Feder verschiebt sich ihr Fusspunkt: sie "
        "zieht mit k_F · u_s."):
        (
            "[Auflager:A] that moves or rotates prescribes this [Verschiebung:sg] u_s. If it is "
            "fixed, the [Verschiebung:sg] enters through the [Steifigkeit:sg] of the [Stab:pl] as "
            "a [Last:sg] −K_fs · u_s, and the ends of the [Stab:pl] move by d_s more. At a spring,"
            " its base moves: it pulls with k_F · u_s."),
    "Keine Unbekannte – jeder Knoten ist ganz gehalten.":
        "No unknowns – every [Knoten:sg] is fully held.",
    "Lager, die sich verschieben oder drehen": "[Auflager:Pl] that move or rotate",
    (
        "Lagerverdrehung am Knoten {last.knoten} (Fall «{fall.name}»): dort hält kein Lager die "
        "Drehung, fest oder mit einer Feder."):
        (
            "[Auflager:Sg] [Verdrehung:sg] at [Knoten:sg] {last.knoten} (case “{fall.name}”): no "
            "[Auflager:sg] there holds the [Verdrehung:sg], fixed or with a spring."),
    (
        "Lagerverschiebung am Knoten {last.knoten} (Fall «{fall.name}»): dort hält kein Lager in "
        "dieser Richtung, fest oder mit einer Feder."):
        (
            "[Auflager:Sg] [Verschiebung:sg] at [Knoten:sg] {last.knoten} (case “{fall.name}”): no"
            " [Auflager:sg] there holds in this direction, fixed or with a spring."),
    (
        "Lagerverschiebung am Knoten {last.knoten} (Fall «{fall.name}»): dort ist kein Stab, den "
        "sie verschiebt."):
        (
            "[Auflager:Sg] [Verschiebung:sg] at [Knoten:sg] {last.knoten} (case “{fall.name}”): "
            "there is no [Stab:sg] there for it to move."),
    "Vorgegebene Verschiebungen der Lager": "Prescribed [Verschiebung:pl] of the [Auflager:pl]",
    (
        "Die Durchbiegung w zählt gegenüber den Auflagern (SIA 262:2025, 4.4.3.1.1), beim Kragarm "
        "über die doppelte Länge (SIA 260:2013, 1.2.2). Knoten im Feld unterbrechen sie nicht. "
        "Hängt an einem Knoten noch ein anderer Stab, gilt das strengere: das Feld bis zu ihm oder"
        " das über ihn hinweg (nach Vorgabe, nicht nachgeschlagen). w gilt kurzzeitig, mit dem "
        "eingesetzten E und dem ungerissenen Querschnitt, beim Beton die untere Grenze (SIA "
        "262:2025, 4.4.3.2.2); Risse und Kriechen fehlen."):
        (
            "The [Durchbiegung:sg] w is measured from the [Auflager:pl] (SIA 262:2025, 4.4.3.1.1),"
            " for [Kragarm:a] over twice the length (SIA 260:2013, 1.2.2). [Knoten:Pl] within the "
            "[Feld:sg] do not interrupt it. Where another [Stab:sg] is attached to a [Knoten:sg], "
            "the stricter reading applies: the [Feld:sg] up to it or the one passing over it (by "
            "default, not looked up). w applies short-term, with the E entered and the uncracked"
            " [Querschnitt:sg], for [Beton:sg] the lower bound (SIA 262:2025, 4.4.3.2.2); "
            "[Riss:pl] and [Kriechen:sg] are not included."),
    (
        "Die Durchbiegungen f_y und f_z zählen gegenüber den Auflagern, in y und z des Stabs (SIA "
        "262:2025, 4.4.3.1.1), beim Kragarm über die doppelte Länge (SIA 260:2013, 1.2.2). Knoten "
        "im Feld unterbrechen sie nicht. Hängt an einem Knoten noch ein anderer Stab, gilt das "
        "strengere: das Feld bis zu ihm oder das über ihn hinweg (nach Vorgabe, nicht "
        "nachgeschlagen). Sie gelten kurzzeitig, mit dem eingesetzten E und dem ungerissenen "
        "Querschnitt; Risse und Kriechen fehlen."):
        (
            "The [Durchbiegung:pl] f_y and f_z are measured from the [Auflager:pl], in y and z of "
            "the [Stab:sg] (SIA 262:2025, 4.4.3.1.1), for [Kragarm:a] over twice the length (SIA "
            "260:2013, 1.2.2). [Knoten:Pl] within the [Feld:sg] do not interrupt them. Where "
            "another [Stab:sg] is attached to a [Knoten:sg], the stricter reading applies: the "
            "[Feld:sg] up to it or the one passing over it (by default, not looked up). They "
            "apply short-term, with the E entered and the uncracked [Querschnitt:sg]; [Riss:pl] "
            "and [Kriechen:sg] are not included."),
    "Durchbiegung gegenüber den Auflagern": "[Durchbiegung:Sg] from the [Auflager:pl]",
    "{feld} (Kragarm)": "{feld} ([Kragarm:sg])",
    "aus|herkunft": "from",
    "Der grösste und der kleinste Wert aus allen Kombinationen der Tragsicherheit":
        "The largest and the smallest value from all combinations for [Tragsicherheit:sg]",
    "Der grösste und der kleinste Wert aus allen Kombinationen des Gebrauchs":
        "The largest and the smallest value from all combinations for [Gebrauchstauglichkeit:sg]",
    "Der grösste und der kleinste Wert aus den Kombinationen, die angeklickt sind":
        "The largest and the smallest value from the combinations that are clicked on",
    "Der grösste und der kleinste Wert aus den häufigen Kombinationen":
        "The largest and the smallest value from the frequent combinations",
    "Der grösste und der kleinste Wert aus den quasi-ständigen Kombinationen":
        "The largest and the smallest value from the quasi-permanent combinations",
    "Der grösste und der kleinste Wert aus den seltenen Kombinationen":
        "The largest and the smallest value from the characteristic combinations",
    (
        "Der kleinste und der grösste Wert aus {n} Kombinationen, je mit der, aus der er kommt. "
        "Werte aus verschiedenen Kombinationen wirken nicht gleichzeitig."):
        (
            "The smallest and the largest value from {n} combinations, each with the one it comes "
            "from. Values from different combinations do not act at the same time."),
    "Umhüllende GZT": "ULS envelope",
    "Umhüllende GZG": "SLS envelope",
    "Umhüllende GZG selten": "SLS envelope, characteristic",
    "Umhüllende GZG häufig": "SLS envelope, frequent",
    "Umhüllende GZG quasi-ständig": "SLS envelope, quasi-permanent",
    "Umhüllende, eigene Wahl": "Envelope, own selection",
    (
        "Ausgeschrieben sind die Lastfälle, die Kombinationen von Hand und die, die im ganzen "
        "System etwas bestimmen: den kleinsten oder den grössten Wert einer Schnittgrösse oder die"
        " strengste Durchbiegung. {n} {n:weitere steht|weitere stehen} nur in den Tabellen oben."):
        (
            "Written out are the [Lastfall:pl], the combinations entered by hand and those that "
            "determine something in the whole system: the smallest or largest value of "
            "[Schnittgrösse:a] or the most severe [Durchbiegung:sg]. {n} {n:further combination "
            "appears|further combinations appear} only in the tables above."),
    (
        "Aus dem Balkensystem «{self.system}»: {self.wahl}, {aufgezaehlt_self_staebe}. Je "
        "Kombination über diese Stäbe zusammen die Stellen mit {regel} – was überall null ist, "
        "gibt keine –, je mit den übrigen Schnittgrössen an derselben Stelle. Jede ist ein "
        "Lastfall. Wo etwas springt, sagt ihr Name die Seite – links zum Anfang des Stabs hin, "
        "rechts zu seinem Ende –, und hat eine Grösse dort ihren Extremwert auf beiden Seiten, "
        "zählen beide."):
        (
            "From the [Balkensystem:sg] “{self.system}”: {self.wahl}, {aufgezaehlt_self_staebe}. "
            "For each combination, over these [Stab:pl] together, the locations with {regel} – "
            "what is zero everywhere gives none –, each with the other [Schnittgrösse:pl] at the "
            "same location. Each one is a [Lastfall:sg]. Where something jumps, its name states "
            "the side – left towards the start of the [Stab:sg], right towards its end –, and if a"
            " quantity has its extreme value there on both sides, both count."),
    (
        "Das sind die äussersten Werte über alle Kombinationen. Gerechnet sind alle {n} Stellen "
        "aus {kombinationen} Kombinationen."):
        (
            "These are the extreme values over all combinations. All {n} locations from "
            "{kombinationen} combinations are computed."),
    "Gebrauch, häufig: ihre Stellen gehen in die Stahlspannung gegen das Fliessen.":
        (
            "[Gebrauchstauglichkeit:Sg], frequent: their locations go into the steel [Spannung:sg]"
            " check against yielding."),
    "Gebrauch, quasi-ständig: ihre Stellen gehen in die Stahlspannung aus der Rissbreite.":
        (
            "[Gebrauchstauglichkeit:Sg], quasi-permanent: their locations go into the steel "
            "[Spannung:sg] check from the [Rissbreite:sg]."),
    "Kombinationen unter {arten} gehen in keinen Nachweis dieser Analyse.":
        "Combinations under {arten} do not go into any [Nachweis:sg] of this analysis.",
    "Tragsicherheit: ihre Stellen gehen in jeden Nachweis, der je Lastfall rechnet.":
        (
            "[Tragsicherheit:Sg]: their locations go into every [Nachweis:sg] computed per "
            "[Lastfall:sg]."),
    "«{titel}»": "“{titel}”",
    "Aus dem Balkensystem kommt keine Kombination.":
        "The [Balkensystem:sg] provides no combination.",
    (
        "Aus dem Balkensystem «{system}»: {enden}. Je Kombination der Tragsicherheit die "
        "Schnittgrössen gleich neben dem Knoten; jede ist eine Kombination dieser Verbindung."):
        (
            "From the [Balkensystem:sg] “{system}”: {enden}. For each combination of "
            "[Tragsicherheit:sg], the [Schnittgrösse:pl] right next to the [Knoten:sg]; each is a "
            "combination of this connection."),
    (
        "Das Gelenk der Verbindung liegt im Knoten des Systems. Es zählen nur die Kräfte dieses "
        "Stabs: was sonst noch am Knoten zieht oder drückt, eine Last, ein Lager oder ein anderer "
        "Stab, geht nicht durch diese Verbindung."):
        (
            "The [Gelenk:sg] of the connection lies at the [Knoten:sg] of the system. Only the "
            "forces of this [Stab:sg] count: whatever else pulls or pushes at the [Knoten:sg], "
            "[Last:a], [Auflager:a] or another [Stab:sg], does not pass through this connection."),
    "Das sind die äussersten Werte. Gerechnet sind alle {n}.":
        "These are the extreme values. All {n} are computed.",
    "Die äussersten Kräfte": "The extreme forces",
    "Kräfte vom Stabende": "Forces from the [Stab:sg] end",
    (
        "V und M sind vom Knoten in den Stab hinein geschaut, unten ist die Seite der "
        "gestrichelten Faser: am Ende des Stabs kehrt sich V um."):
        (
            "V and M are seen from the [Knoten:sg] into the [Stab:sg], with the side of the dashed"
            " fibre at the bottom: at the end of the [Stab:sg], V changes sign."),
    "{stab} am Anfang": "{stab} at the start",
    "{stab} am Ende": "{stab} at the end",
}
