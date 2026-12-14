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
    (
        "Der Fliessbeginn ist der Punkt, an dem die am stärksten gezogene Lage die Fliessdehnung "
        "erreicht. Danach wächst die Kraft nur noch wenig: die Druckzone wird kleiner, der "
        "Hebelarm grösser, und der Beton füllt sein Gesetz, bis eine Grenzdehnung erreicht ist. Im"
        " Bild heisst die Kraft beim Fliessbeginn M_y bzw. N_y, am Ende M_Rd bzw. N_Rd – mit "
        "charakteristischen Werten Rk statt Rd. Das Ende ist der Widerstand der Tragsicherheit, "
        "wenn sie dieselbe Rechenwahl trifft."):
        (
            "L’inizio dello snervamento è il punto in cui lo strato più teso raggiunge "
            "[Fliessdehnung:il]. In seguito la forza cresce solo di poco: [Druckzone:il] diventa "
            "più piccola, [Hebelarm:il] più grande, e [Beton:il] sfrutta il suo "
            "[Werkstoffgesetz:sg] finché si raggiunge una [Dehnung:sg] limite. Nella figura la "
            "forza all’inizio dello snervamento si chiama M_y o N_y, alla fine M_Rd o N_Rd – con "
            "[charakteristischer Wert:i] Rk invece di Rd. La fine è [Widerstand:il] "
            "[Tragsicherheit:del] quando questa usa le stesse opzioni di [Berechnung:sg]."),
    (
        "E_eq: der E-Modul, den der reine Betonquerschnitt – ungerissen, ohne Stahl, elastisch – "
        "bräuchte, um sich gleich stark zu verformen; gezählt ab dem Zustand ohne laufende Kraft."):
        (
            "E_eq: il modulo E di cui avrebbe bisogno [Querschnitt:il] di solo [Beton:sg] – non "
            "fessurata, senza acciaio, elastica – per deformarsi altrettanto; contato a partire "
            "dallo stato senza la forza corrente."),
    "Platte «{self.platte.name}»": "[Platte:Sg] «{self.platte.name}»",
    "{name} bei {wert} ‰": "{name} a {wert} ‰",
}
