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
}
