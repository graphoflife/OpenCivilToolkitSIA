# Die Sätze aus opencivil/spannungsanalyse/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Aus Randdehnungen": "[Dehnung:Dai] [Rand:ai]",
    "Dehnung {paar.bezugsort} ohne Normalkraft, unter dem festen Moment":
        "[Dehnung:Sg] {paar.bezugsort} senza [Normalkraft:sg], sotto [Moment:il] fisso",
    (
        "Die Nulllinie ist um {winkel}° gegen die Achse der Biegung gedreht, im Gegenuhrzeigersinn"
        " positiv: so bleibt kein Moment um die andere Achse. Das Bild zeigt den Schnitt senkrecht"
        " zu ihr, Krümmung und Tiefe gelten in dieser Richtung."):
        (
            "[Nulllinie:Il] è ruotato di {winkel}° rispetto [Achse:al] di [Biegung:sg], positivo "
            "in senso antiorario: così non rimane alcun [Moment:sg] attorno all’altro [Achse:sg]. "
            "La figura mostra [Schnitt:il] perpendicolare a esso; [Krümmung:il] e la profondità "
            "valgono in questa direzione."),
    "Ende": "Fine",
    "Fliessbeginn": "Inizio dello snervamento",
    (
        "Mit der {block}·x-Vereinfachung trägt der Beton unter {rest:.2f}·ε_c2d nichts: über dem "
        "Riss ist die Linie weicher als der Querschnitt, ihr Ende ist der Widerstand der "
        "Vereinfachung. Die Kriechzahl wirkt bei ihr nur auf den ungerissenen Teil."):
        (
            "Con la semplificazione {block}·x [Beton:il] non porta nulla al di sotto di "
            "{rest:.2f}·ε_c2d: oltre la fessurazione la curva è più cedevole [Querschnitt:del], e "
            "la sua fine è [Widerstand:il] della semplificazione. [Kriechzahl:Il] agisce in tal "
            "caso solo sulla parte non fessurata."),
    "Moment für E_eq, {name}": "[Moment:Sg] per E_eq, {name}",
    "Normalkraft für E_eq, {name}": "[Normalkraft:Sg] per E_eq, {name}",
    "auf halber Höhe": "a metà altezza",
    "im Schwerpunkt": "[Schwerpunkt:nel]",
    "Äquivalenter E-Modul": "[Elastizitätsmodul:Sg] equivalente",
    "Äquivalenter E-Modul über dem Moment":
        "[Elastizitätsmodul:Sg] equivalente in funzione [Moment:del]",
    "Äquivalenter E-Modul über der Normalkraft":
        "[Elastizitätsmodul:Sg] equivalente in funzione [Normalkraft:del]",
}
