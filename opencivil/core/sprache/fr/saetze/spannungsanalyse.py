# Die Sätze aus opencivil/spannungsanalyse/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Aus Randdehnungen": "À partir [Dehnung:des] de [Rand:sg]",
    "Dehnung {paar.bezugsort} ohne Normalkraft, unter dem festen Moment":
        "[Dehnung:Sg] {paar.bezugsort} sans [Normalkraft:sg], sous [Moment:le] fixe",
    (
        "Die Nulllinie ist um {winkel}° gegen die Achse der Biegung gedreht, im Gegenuhrzeigersinn"
        " positiv: so bleibt kein Moment um die andere Achse. Das Bild zeigt den Schnitt senkrecht"
        " zu ihr, Krümmung und Tiefe gelten in dieser Richtung."):
        (
            "[Nulllinie:Le] est tourné de {winkel}° relativement à [Achse:le] de [Biegung:sg], "
            "positif dans le sens antihoraire : ainsi il ne reste aucun [Moment:sg] autour de "
            "l’autre [Achse:sg]. La figure montre [Schnitt:le] perpendiculaire à celui-ci ; "
            "[Krümmung:le] et la profondeur s’appliquent dans cette direction."),
    "Ende": "Fin",
    "Fliessbeginn": "Début de l’écoulement",
    (
        "Mit der {block}·x-Vereinfachung trägt der Beton unter {rest:.2f}·ε_c2d nichts: über dem "
        "Riss ist die Linie weicher als der Querschnitt, ihr Ende ist der Widerstand der "
        "Vereinfachung. Die Kriechzahl wirkt bei ihr nur auf den ungerissenen Teil."):
        (
            "Avec la simplification {block}·x, [Beton:le] ne reprend rien en dessous de "
            "{rest:.2f}·ε_c2d : au-delà de la fissuration, la courbe est plus souple que "
            "[Querschnitt:le], et sa fin est [Widerstand:le] de la simplification. [Kriechzahl:Le]"
            " n’y agit que sur la partie non fissurée."),
    "Moment für E_eq, {name}": "[Moment:Sg] pour E_eq, {name}",
    "Normalkraft für E_eq, {name}": "[Normalkraft:Sg] pour E_eq, {name}",
    "auf halber Höhe": "à mi-hauteur",
    "im Schwerpunkt": "[Schwerpunkt:au]",
    "Äquivalenter E-Modul": "[Elastizitätsmodul:Sg] équivalent",
    "Äquivalenter E-Modul über dem Moment":
        "[Elastizitätsmodul:Sg] équivalent en fonction [Moment:du]",
    "Äquivalenter E-Modul über der Normalkraft":
        "[Elastizitätsmodul:Sg] équivalent en fonction [Normalkraft:du]",
    (
        "Der Fliessbeginn ist der Punkt, an dem die am stärksten gezogene Lage die Fliessdehnung "
        "erreicht. Danach wächst die Kraft nur noch wenig: die Druckzone wird kleiner, der "
        "Hebelarm grösser, und der Beton füllt sein Gesetz, bis eine Grenzdehnung erreicht ist. Im"
        " Bild heisst die Kraft beim Fliessbeginn M_y bzw. N_y, am Ende M_Rd bzw. N_Rd – mit "
        "charakteristischen Werten Rk statt Rd. Das Ende ist der Widerstand der Tragsicherheit, "
        "wenn sie dieselbe Rechenwahl trifft."):
        (
            "Le début de l’écoulement est le point où la nappe la plus tendue atteint "
            "[Fliessdehnung:le]. Ensuite, la force n’augmente plus que peu : [Druckzone:le] "
            "diminue, [Hebelarm:le] augmente, et [Beton:le] remplit sa [Werkstoffgesetz:sg] "
            "jusqu’à ce qu’une [Dehnung:sg] limite soit atteinte. Sur la figure, la force au début"
            " de l’écoulement s’appelle M_y ou N_y, à la fin M_Rd ou N_Rd – avec "
            "[charakteristischer Wert:des] Rk au lieu de Rd. La fin est [Widerstand:le] de "
            "[Tragsicherheit:le] lorsqu’elle utilise les mêmes options de [Berechnung:sg]."),
    (
        "E_eq: der E-Modul, den der reine Betonquerschnitt – ungerissen, ohne Stahl, elastisch – "
        "bräuchte, um sich gleich stark zu verformen; gezählt ab dem Zustand ohne laufende Kraft."):
        (
            "E_eq : le module E dont aurait besoin [Querschnitt:le] de [Beton:sg] seule – non "
            "fissurée, sans acier, élastique – pour se déformer autant ; compté à partir de l’état"
            " sans la force courante."),
    "Platte «{self.platte.name}»": "[Platte:Sg] « {self.platte.name} »",
    "{name} bei {wert} ‰": "{name} à {wert} ‰",
}
