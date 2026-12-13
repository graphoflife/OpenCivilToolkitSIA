# Die Sätze aus opencivil/stabwerk/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Stegdicke": "Épaisseur [Steg:du]",
    "Abstand des Schwerpunkts vom oberen Rand": "Distance [Schwerpunkt:du] [Rand:au] supérieur",
    "Anfang": "Début",
    "Aussendurchmesser": "Diamètre extérieur",
    "Bei Linienlagern und Bettung steht die Summe; ihr Moment um den Ursprung.":
        (
            "Pour [Auflager:les] linéaires et [Bettung:le], la somme est indiquée ; son "
            "[Moment:sg] autour de l’origine."),
    "Biegesteifigkeit um y": "[Biegesteifigkeit:Sg] autour de y",
    "Biegesteifigkeit um z": "[Biegesteifigkeit:Sg] autour de z",
    "Dehnsteifigkeit": "[Steifigkeit:Sg] axiale",
    (
        "Der Querschnitt ist vom Anfang des Stabs her gesehen, seine Unterseite auf der "
        "gestrichelten Faser: N, V_z, M_y und T sind die des Systems, M_z und V_y haben das andere"
        " Vorzeichen (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "[Querschnitt:Le] est regardée depuis le début [Stab:du], sa face inférieure sur la "
            "fibre en traits interrompus : N, V_z, M_y et T sont ceux du système, M_z et V_y ont "
            "le signe opposé (par défaut, non vérifié dans [Norm:le])."),
    "Dichte": "Masse volumique",
    (
        "Die Achse des Stabs liegt im Schwerpunkt des Querschnitts, y_S = {e_g_y_s_formatiert_mm} "
        "mm und z_S = {e_g_z_s_formatiert_mm} mm: dort wirken die Schnittgrössen des Systems wie "
        "jeder Lastfall der Analyse."):
        (
            "[Achse:Le] [Stab:du] passe par [Schwerpunkt:le] [Querschnitt:du], y_S = "
            "{e_g_y_s_formatiert_mm} mm et z_S = {e_g_z_s_formatiert_mm} mm : c’est là qu’agissent"
            " [Schnittgrösse:les] du système, comme chaque [Lastfall:sg] de l’analyse."),
    "Eigengewicht je Meter, {name}, {m.name}": "[Eigengewicht:Sg] par mètre, {name}, {m.name}",
    "Einzellast": "[Einzellast:Sg]",
    "Einzelmoment": "[Moment:Sg] ponctuel",
    "Feder {halt_feder_faktor:g} {einheit}": "Ressort {halt_feder_faktor:g} {einheit}",
    "Flächenträgheitsmoment": "[Trägheitsmoment:Sg]",
    "Flächenträgheitsmoment um y": "[Trägheitsmoment:Sg] autour de y",
    "Flächenträgheitsmoment um z": "[Trägheitsmoment:Sg] autour de z",
    "Gelenk": "[Gelenk:Sg]",
    "Kreises": "cercle",
    "Kreisring": "Anneau circulaire",
    "Kürzere": "plus court",
    "Linienmoment": "[Moment:Sg] linéique",
    "Längere": "plus long",
    "Querschnitt «{name}»: kein E_eq – {befund.grund}":
        "[Querschnitt:Sg] « {name} » : pas d’E_eq – {befund.grund}",
    "Querschnitt «{q.name}»: {q.fehler}": "[Querschnitt:Sg] « {q.name} » : {q.fehler}",
    "Querschnittsfläche": "Aire [Querschnitt:du]",
    "Rechteckrohr": "[Rohr:Sg] rectangulaire",
    "Rechtecks": "rectangle",
    "Schubmodul": "Module [Schub:de]",
    "Steifigkeitsmatrix {teilname_e_t}, L = {t.L:.3f} m (kN, m)":
        "Matrice de [Steifigkeit:sg] {teilname_e_t}, L = {t.L:.3f} m (kN, m)",
    "Torsionssteifigkeit": "[Steifigkeit:Sg] [Torsion:de]",
    "Verdrehung nicht bestimmbar, da keine Steifigkeit":
        "[Verdrehung:Sg] indéterminable, faute de [Steifigkeit:sg]",
    "grösst": "plus grand",
    "längs zum Stab": "le long [Stab:du]",
    "massgebend für": "déterminant pour",
    "quer zum Stab": "transversalement [Stab:au]",
    "quer, in y des Stabs": "transversalement, en y [Stab:du]",
    "quer, in z des Stabs": "transversalement, en z [Stab:du]",
    "{stab}: Bettung, Summe": "{stab} : [Bettung:sg], somme",
    "{stab}: Lasten geradewegs ins Linienlager":
        "{stab} : [Last:pl] directement dans [Auflager:le] linéaire",
    (
        "{wer}: y und z sind keine Hauptachsen – |I_yz| = {_traegheit_abs_i_yz} ist {anteil} von "
        "min(I_y; I_z) = {_traegheit_kleiner}. Gerechnet wird ohne I_yz; in Wirklichkeit krümmt "
        "ein Moment um die steifere Achse {was} auch um die andere, um {anteil} davon. {folge}"):
        (
            "{wer} : y et z ne sont pas des [Achse:pl] principaux – |I_yz| = {_traegheit_abs_i_yz}"
            " vaut {anteil} de min(I_y ; I_z) = {_traegheit_kleiner}. I_yz est négligé ; en "
            "réalité, [Moment:un] autour de [Achse:le] le plus rigide {was} produit aussi "
            "[Krümmung:un] autour de l’autre, à raison de {anteil}. {folge}"),
    "{wort} Seite{wo}": "Côté {wort}{wo}",
}
