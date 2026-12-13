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
}
