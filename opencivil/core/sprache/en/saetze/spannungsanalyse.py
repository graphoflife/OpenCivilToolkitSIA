# Die Sätze aus opencivil/spannungsanalyse/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Aus Randdehnungen": "From [Rand:sg] [Dehnung:pl]",
    "Dehnung {paar.bezugsort} ohne Normalkraft, unter dem festen Moment":
        "[Dehnung:Sg] {paar.bezugsort} without [Normalkraft:sg], under the fixed [Moment:sg]",
    (
        "Die Nulllinie ist um {winkel}° gegen die Achse der Biegung gedreht, im Gegenuhrzeigersinn"
        " positiv: so bleibt kein Moment um die andere Achse. Das Bild zeigt den Schnitt senkrecht"
        " zu ihr, Krümmung und Tiefe gelten in dieser Richtung."):
        (
            "The [Nulllinie:sg] is rotated by {winkel}° relative to the [Achse:sg] of "
            "[Biegung:sg], positive anticlockwise: this leaves no [Moment:sg] about the other "
            "[Achse:sg]. The figure shows the [Schnitt:sg] perpendicular to it; [Krümmung:sg] and "
            "depth apply in this direction."),
    "Ende": "End",
    "Fliessbeginn": "Onset of yielding",
    (
        "Mit der {block}·x-Vereinfachung trägt der Beton unter {rest:.2f}·ε_c2d nichts: über dem "
        "Riss ist die Linie weicher als der Querschnitt, ihr Ende ist der Widerstand der "
        "Vereinfachung. Die Kriechzahl wirkt bei ihr nur auf den ungerissenen Teil."):
        (
            "With the {block}·x simplification, the [Beton:sg] carries nothing below "
            "{rest:.2f}·ε_c2d: after cracking, the curve is softer than the [Querschnitt:sg], and "
            "its end is the [Widerstand:sg] of the simplification. With it, the [Kriechzahl:sg] "
            "acts only on the uncracked part."),
    "Moment für E_eq, {name}": "[Moment:Sg] for E_eq, {name}",
    "Normalkraft für E_eq, {name}": "[Normalkraft:Sg] for E_eq, {name}",
    "auf halber Höhe": "at mid-height",
    "im Schwerpunkt": "at the [Schwerpunkt:sg]",
    "Äquivalenter E-Modul": "Equivalent [Elastizitätsmodul:sg]",
    "Äquivalenter E-Modul über dem Moment": "Equivalent [Elastizitätsmodul:sg] versus [Moment:sg]",
    "Äquivalenter E-Modul über der Normalkraft":
        "Equivalent [Elastizitätsmodul:sg] versus [Normalkraft:sg]",
    (
        "Der Fliessbeginn ist der Punkt, an dem die am stärksten gezogene Lage die Fliessdehnung "
        "erreicht. Danach wächst die Kraft nur noch wenig: die Druckzone wird kleiner, der "
        "Hebelarm grösser, und der Beton füllt sein Gesetz, bis eine Grenzdehnung erreicht ist. Im"
        " Bild heisst die Kraft beim Fliessbeginn M_y bzw. N_y, am Ende M_Rd bzw. N_Rd – mit "
        "charakteristischen Werten Rk statt Rd. Das Ende ist der Widerstand der Tragsicherheit, "
        "wenn sie dieselbe Rechenwahl trifft."):
        (
            "The onset of yielding is the point at which the most strongly tensioned layer reaches"
            " the [Fliessdehnung:sg]. After that the force grows only slightly: the [Druckzone:sg]"
            " becomes smaller, the [Hebelarm:sg] larger, and the [Beton:sg] fills out its "
            "[Werkstoffgesetz:sg] until a limit [Dehnung:sg] is reached. In the figure the force "
            "at the onset of yielding is called M_y or N_y, at the end M_Rd or N_Rd – with "
            "[charakteristischer Wert:pl] Rk instead of Rd. The end is the [Widerstand:sg] for "
            "[Tragsicherheit:sg] when it uses the same [Berechnung:sg] options."),
    (
        "E_eq: der E-Modul, den der reine Betonquerschnitt – ungerissen, ohne Stahl, elastisch – "
        "bräuchte, um sich gleich stark zu verformen; gezählt ab dem Zustand ohne laufende Kraft."):
        (
            "E_eq: the modulus E that the plain [Beton:sg] [Querschnitt:sg] – uncracked, without "
            "steel, elastic – would need to deform by the same amount; counted from the state "
            "without the current force."),
    "Platte «{self.platte.name}»": "[Platte:Sg] “{self.platte.name}”",
    "{name} bei {wert} ‰": "{name} at {wert} ‰",
}
