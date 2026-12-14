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
    (
        "Aus dem Balkensystem «{self.system}»: {self.wahl}, {aufgezaehlt_self_staebe}. Je "
        "Kombination über diese Stäbe zusammen die Stellen mit {regel} – was überall null ist, "
        "gibt keine –, je mit den übrigen Schnittgrössen an derselben Stelle. Jede ist ein "
        "Lastfall der Nachweise. Wo etwas springt, sagt ihr Name die Seite – links zum Anfang des "
        "Stabs hin, rechts zu seinem Ende –, und hat eine Grösse dort ihren Extremwert auf beiden "
        "Seiten, zählen beide."):
        (
            "Tiré [Balkensystem:du] « {self.system} » : {self.wahl}, {aufgezaehlt_self_staebe}. "
            "Pour chaque combinaison, sur l’ensemble de ces [Stab:pl], les endroits avec {regel} –"
            " ce qui est nul partout n’en donne aucun –, chacun avec les autres [Schnittgrösse:pl]"
            " au même endroit. Chacun est [Lastfall:un] [Nachweis:des]. Là où quelque chose saute,"
            " son nom indique le côté – gauche vers le début [Stab:du], droite vers sa fin –, et "
            "si une grandeur y atteint sa valeur extrême des deux côtés, les deux comptent."),
    (
        "Das System ist beweglich – die Steifigkeitsmatrix ist singulär und lässt sich nicht "
        "invertieren. Ohne Widerstand bewegen sich: {liste}. {rat}"):
        (
            "Le système est mobile – la matrice de [Steifigkeit:sg] est singulière et ne peut pas "
            "être inversée. Se déplacent sans [Widerstand:sg] : {liste}. {rat}"),
    "Es fehlt ein Lager, ein Stab oder ein Gelenk ist zu viel.":
        "Il manque [Auflager:un], ou il y a [Stab:un] ou [Gelenk:un] de trop.",
    "Querschnitt «{q.name}»": "[Querschnitt:Sg] « {q.name} »",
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
            "[Steifigkeit:Sg] : E_cm [Beton:du], E_a [Baustahl:du] ou le E d’un [Material:sg] "
            "propre ; pour une [Querschnitt:sg] issue d’une [Platte:sg] ou d’une "
            "[Querschnittsanalyse:sg], au choix son E_eq sous N et M, [Steifigkeit:un] sécante "
            "(SIA 262:2025, 4.1.4.1.2). Calculé sur [Querschnitt:le] non fissurée, comme [Norm:le]"
            " le prévoit en général pour l’analyse (4.1.4.1.3), mais sans [Bewehrung:le] et sans "
            "[Verformung:sg] [Schub:de]. [Gleichgewicht:Sg] sur le système non déformé (théorie du"
            " 1er ordre) : cela vaut tant que les effets du 2e ordre restent faibles (4.1.3.2.2). "
            "Les éléments comprimés élancés sont à vérifier selon 4.3.7 ; une inclinaison selon "
            "4.1.3.2.3, (17) peut être introduite comme [Last:un] horizontale."),
    "Verformungen und Schnittgrössen sind darum nur genähert.":
        "[Verformung:Les] et [Schnittgrösse:les] ne sont donc qu’approchés.",
}
