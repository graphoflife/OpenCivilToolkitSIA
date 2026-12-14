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
    "Kürzere": "Shorter",
    "Linienmoment": "Line [Moment:sg]",
    "Längere": "Longer",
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
    "{wort} Seite{wo}": "{wort} side{wo}",
    (
        "Aus dem Balkensystem «{self.system}»: {self.wahl}, {aufgezaehlt_self_staebe}. Je "
        "Kombination über diese Stäbe zusammen die Stellen mit {regel} – was überall null ist, "
        "gibt keine –, je mit den übrigen Schnittgrössen an derselben Stelle. Jede ist ein "
        "Lastfall der Nachweise. Wo etwas springt, sagt ihr Name die Seite – links zum Anfang des "
        "Stabs hin, rechts zu seinem Ende –, und hat eine Grösse dort ihren Extremwert auf beiden "
        "Seiten, zählen beide."):
        (
            "From the [Balkensystem:sg] “{self.system}”: {self.wahl}, {aufgezaehlt_self_staebe}. "
            "For each combination, over these [Stab:pl] together, the locations with {regel} – "
            "what is zero everywhere gives none –, each with the other [Schnittgrösse:pl] at the "
            "same location. Each one is a [Lastfall:sg] of the [Nachweis:pl]. Where something "
            "jumps, its name states the side – left towards the start of the [Stab:sg], right "
            "towards its end –, and if a quantity has its extreme value there on both sides, both "
            "count."),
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
}
