# Die Sätze aus opencivil/stabwerk/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Stegdicke": "Spessore [Steg:del]",
    "Abstand des Schwerpunkts vom oberen Rand": "Distanza [Schwerpunkt:del] [Rand:dal] superiore",
    "Anfang": "Inizio",
    "Aussendurchmesser": "Diametro esterno",
    "Bei Linienlagern und Bettung steht die Summe; ihr Moment um den Ursprung.":
        (
            "Per [Auflager:i] lineari e [Bettung:il] è indicata la somma; il suo [Moment:sg] "
            "rispetto all’origine."),
    "Biegesteifigkeit um y": "[Biegesteifigkeit:Sg] attorno a y",
    "Biegesteifigkeit um z": "[Biegesteifigkeit:Sg] attorno a z",
    "Dehnsteifigkeit": "[Steifigkeit:Sg] assiale",
    (
        "Der Querschnitt ist vom Anfang des Stabs her gesehen, seine Unterseite auf der "
        "gestrichelten Faser: N, V_z, M_y und T sind die des Systems, M_z und V_y haben das andere"
        " Vorzeichen (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "[Querschnitt:Il] è osservata dall’inizio [Stab:del], con il lato inferiore sulla "
            "fibra tratteggiata: N, V_z, M_y e T sono quelli del sistema, M_z e V_y hanno il segno"
            " opposto (per impostazione, non verificato [Norm:nel])."),
    "Dichte": "Massa volumica",
    (
        "Die Achse des Stabs liegt im Schwerpunkt des Querschnitts, y_S = {e_g_y_s_formatiert_mm} "
        "mm und z_S = {e_g_z_s_formatiert_mm} mm: dort wirken die Schnittgrössen des Systems wie "
        "jeder Lastfall der Analyse."):
        (
            "[Achse:Il] [Stab:del] passa per [Schwerpunkt:il] [Querschnitt:del], y_S = "
            "{e_g_y_s_formatiert_mm} mm e z_S = {e_g_z_s_formatiert_mm} mm: lì agiscono "
            "[Schnittgrösse:i] del sistema, come ogni [Lastfall:sg] dell’analisi."),
    "Eigengewicht je Meter, {name}, {m.name}": "[Eigengewicht:Sg] per metro, {name}, {m.name}",
    "Einzellast": "[Einzellast:Sg]",
    "Einzelmoment": "[Moment:Sg] concentrato",
    "Feder {halt_feder_faktor:g} {einheit}": "Molla {halt_feder_faktor:g} {einheit}",
    "Flächenträgheitsmoment": "[Trägheitsmoment:Sg]",
    "Flächenträgheitsmoment um y": "[Trägheitsmoment:Sg] attorno a y",
    "Flächenträgheitsmoment um z": "[Trägheitsmoment:Sg] attorno a z",
    "Gelenk": "[Gelenk:Sg]",
    "Kreises": "cerchio",
    "Kreisring": "Corona circolare",
    "Kürzere": "più corto",
    "Linienmoment": "[Moment:Sg] lineare",
    "Längere": "più lungo",
    "Querschnitt «{name}»: kein E_eq – {befund.grund}":
        "[Querschnitt:Sg] «{name}»: nessun E_eq – {befund.grund}",
    "Querschnitt «{q.name}»: {q.fehler}": "[Querschnitt:Sg] «{q.name}»: {q.fehler}",
    "Querschnittsfläche": "Area [Querschnitt:del]",
    "Rechteckrohr": "[Rohr:Sg] rettangolare",
    "Rechtecks": "rettangolo",
    "Schubmodul": "Modulo di [Schub:sg]",
    "Steifigkeitsmatrix {teilname_e_t}, L = {t.L:.3f} m (kN, m)":
        "Matrice di [Steifigkeit:sg] {teilname_e_t}, L = {t.L:.3f} m (kN, m)",
    "Torsionssteifigkeit": "[Steifigkeit:Sg] torsionale",
    "Verdrehung nicht bestimmbar, da keine Steifigkeit":
        "[Verdrehung:Sg] non determinabile, in assenza di [Steifigkeit:sg]",
    "grösst": "più grande",
    "längs zum Stab": "lungo [Stab:il]",
    "massgebend für": "determinante per",
    "quer zum Stab": "trasversale [Stab:al]",
    "quer, in y des Stabs": "trasversale, in y [Stab:del]",
    "quer, in z des Stabs": "trasversale, in z [Stab:del]",
    "{stab}: Bettung, Summe": "{stab}: [Bettung:sg], somma",
    "{stab}: Lasten geradewegs ins Linienlager":
        "{stab}: [Last:pl] direttamente [Auflager:nel] lineare",
    (
        "{wer}: y und z sind keine Hauptachsen – |I_yz| = {_traegheit_abs_i_yz} ist {anteil} von "
        "min(I_y; I_z) = {_traegheit_kleiner}. Gerechnet wird ohne I_yz; in Wirklichkeit krümmt "
        "ein Moment um die steifere Achse {was} auch um die andere, um {anteil} davon. {folge}"):
        (
            "{wer}: y e z non sono [Achse:pl] principali – |I_yz| = {_traegheit_abs_i_yz} è il "
            "{anteil} di min(I_y; I_z) = {_traegheit_kleiner}. Si trascura I_yz; in realtà "
            "[Moment:un] attorno [Achse:al] più rigido {was} produce anche [Krümmung:un] attorno "
            "all’altro, nella misura del {anteil}. {folge}"),
    "{wort} Seite{wo}": "Lato {wort}{wo}",
}
