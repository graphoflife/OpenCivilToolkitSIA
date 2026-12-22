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
    "Abstand des gedrückten Rands vom Schwerpunkt, negativ":
        "Distance of the compressed [Rand:sg] from the [Schwerpunkt:sg], negative",
    "Abstand des oberen Rands vom Schwerpunkt":
        "Distance of the top [Rand:sg] from the [Schwerpunkt:sg]",
    (
        "Am Ende ist die Nulllinie um ϑ gegen die Achse der Biegung gedreht, im Gegenuhrzeigersinn"
        " positiv: so bleibt kein Moment um die andere Achse. Die Randdehnungen gelten senkrecht "
        "zu ihr, über die Tiefe h_ϑ des Querschnitts in dieser Richtung."):
        (
            "At the end, the [Nulllinie:sg] is rotated by ϑ against the [Achse:sg] of "
            "[Biegung:sg], positive counterclockwise: so no [Moment:sg] remains about the other "
            "[Achse:sg]. The [Rand:sg] [Dehnung:pl] apply perpendicular to it, over the depth h_ϑ "
            "of the [Querschnitt:sg] in this direction."),
    "Ausdehnung des Betons in Zugrichtung": "Extent of the [Beton:sg] in the direction of tension",
    "Ausdehnung des Betons quer zur Zugrichtung":
        "Extent of the [Beton:sg] across the direction of tension",
    "Ausdehnung des Querschnitts in Zugrichtung":
        "Extent of the [Querschnitt:sg] in the direction of tension",
    "Beiwert für die Tiefe in Biegerichtung":
        "Factor for the depth in the direction of [Biegung:sg]",
    "Beiwert für die rissaktive Dicke": "Factor for the effective cracking thickness",
    "Bis zum Bruch fliesst kein Stahl: der Beton versagt zuerst.":
        "No steel yields up to [Bruch:sg]: the [Beton:sg] fails first.",
    "Bis zum Bruch fliesst keine Faser: der Querschnitt bleibt linear, bis er bricht.":
        "No fibre yields up to [Bruch:sg]: the [Querschnitt:sg] stays linear until it fails.",
    "Bruttoquerschnitt: Fläche": "Gross [Querschnitt:sg]: area",
    "Bruttoquerschnitt: Trägheitsmoment": "Gross [Querschnitt:sg]: [Trägheitsmoment:sg]",
    "Das Holz rechnet immer mit Bemessungswerten.":
        "The [Holz:sg] always uses [Bemessungswert:pl].",
    "Das Moment liegt nicht über dem Rissmoment: der Querschnitt gilt ungerissen.":
        (
            "The [Moment:sg] does not exceed the [Rissmoment:sg]: the [Querschnitt:sg] is taken as"
            " uncracked."),
    "Das Moment liegt über dem Rissmoment: der Querschnitt gilt gerissen.":
        "The [Moment:sg] exceeds the [Rissmoment:sg]: the [Querschnitt:sg] is taken as cracked.",
    (
        "Das Moment um die andere Achse, das ein unsymmetrischer Querschnitt dabei weckt, zählt "
        "nicht."):
        (
            "The [Moment:sg] about the other [Achse:sg] that an unsymmetrical [Querschnitt:sg] "
            "produces does not count."),
    "Dehnung bei Fliessbeginn": "[Dehnung:Sg] at the onset of yielding",
    "Dehnung bei Fliessbeginn, {name}": "[Dehnung:Sg] at the onset of yielding, {name}",
    (
        "Den gerissenen Teil rechnet die Linie über die Verformung, nicht über die Kraft: zu jeder"
        " Krümmung (bei der N-ε-Linie: zu jeder Dehnung) wird die Ebene gesucht, die die "
        "festgehaltene Grösse trägt. Sie endet bei der grössten Verformung, zu der es noch ein "
        "Gleichgewicht gibt – dort ist die erste Grenzdehnung erreicht. Es sind dieselben Grenzen "
        "wie im Dehnungsfächer der genauen M-N-Linie."):
        (
            "The line computes the cracked part via the [Verformung:sg], not via the force: for "
            "each [Krümmung:sg] (for the N-ε line: for each [Dehnung:sg]) the plane is sought that"
            " carries the fixed quantity. It ends at the largest [Verformung:sg] for which an "
            "[Gleichgewicht:sg] still exists – there the first ultimate [Dehnung:sg] is reached. "
            "These are the same limits as in the [Dehnung:sg] domains of the exact M-N line."),
    (
        "Der Fliessbeginn ist der Punkt, an dem die erste Faser ihren elastischen Bereich "
        "verlässt: Baustahl auf Zug oder Druck, Holz auf Druck. Danach wächst die Kraft nur noch "
        "wenig, bis eine Grenzdehnung erreicht ist. Im Bild heisst die Kraft beim Fliessbeginn M_y"
        " bzw. N_y, am Ende M_Rd bzw. N_Rd – mit charakteristischen Werten Rk statt Rd."):
        (
            "The onset of yielding is the point at which the first fibre leaves its elastic range:"
            " [Baustahl:sg] in tension or compression, [Holz:sg] in compression. After that the "
            "force grows only a little until an ultimate [Dehnung:sg] is reached. In the plot the "
            "force at the onset of yielding is called M_y or N_y, at the end M_Rd or N_Rd – with "
            "[charakteristischer Wert:pl] Rk instead of Rd."),
    "Der Querschnitt hat keine Bewehrung – ohne sie gibt es nichts zum Auswerten.":
        "The [Querschnitt:sg] has no [Bewehrung:sg] – without it there is nothing to evaluate.",
    (
        "Der Spannungsblock ist ein Modell für den Bruch: unter (1 − 0.85)·ε_c2d trägt der Beton "
        "darin nichts. Über dem Riss ist die Linie mit ihm darum weicher als der Querschnitt; ihr "
        "Ende ist der Widerstand der 0.85·x-Vereinfachung. Ein Modul hängt an ihm nicht: die "
        "Kriechzahl wirkt nur auf den ungerissenen Teil."):
        (
            "The [Spannungsblock:sg] is a model for [Bruch:sg]: below (1 − 0.85)·ε_c2d the "
            "[Beton:sg] carries nothing in it. Above the [Riss:sg], the line with it is therefore "
            "softer than the [Querschnitt:sg]; its end is the [Widerstand:sg] of the 0.85·x "
            "simplification. No modulus depends on it: the [Kriechzahl:sg] acts only on the "
            "uncracked part."),
    (
        "Der Streifen b ist keine Abmessung der Platte: in ihrer Ebene ist sie unbegrenzt. Darum "
        "ist t = h."):
        (
            "The strip b is not a dimension of the [Platte:sg]: in its plane it is unbounded. "
            "Hence t = h."),
    (
        "Der reine Betonquerschnitt ist der Bruttoquerschnitt, um die Achse der Biegung: I_c = "
        "{zeichen}."):
        (
            "The plain [Beton:sg] [Querschnitt:sg] is the gross [Querschnitt:sg], about the "
            "[Achse:sg] of [Biegung:sg]: I_c = {zeichen}."),
    (
        "Der reine Betonquerschnitt ist der Bruttoquerschnitt. Unter reiner Biegung kippt auch "
        "seine Nulllinie, und senkrecht zur Achse der Biegung krümmt er sich darum stärker, als I "
        "allein sagt: wie ein Querschnitt mit I_c. Sonst zeigte ein ungerissener unsymmetrischer "
        "Querschnitt schon seiner Form wegen einen kleineren Modul."):
        (
            "The plain [Beton:sg] [Querschnitt:sg] is the gross [Querschnitt:sg]. Under pure "
            "[Biegung:sg] its [Nulllinie:sg] also tilts, and perpendicular to the [Achse:sg] of "
            "[Biegung:sg] it therefore curves more than I alone says: like a [Querschnitt:sg] with"
            " I_c. Otherwise an uncracked unsymmetrical [Querschnitt:sg] would show a smaller "
            "modulus merely because of its shape."),
    "Der reine Betonquerschnitt ist der Bruttoquerschnitt: A_c = {zeichen}.":
        "The plain [Beton:sg] [Querschnitt:sg] is the gross [Querschnitt:sg]: A_c = {zeichen}.",
    (
        "Der äquivalente E-Modul eines Stabs: der Modul, den ein reiner, ungerissener "
        "Betonquerschnitt bräuchte, um sich unter dem Moment gleich stark zu krümmen wie der "
        "bewehrte. An derselben Stelle wie die Linie M–E_eq der Spannung-Dehnung-Analyse: "
        "ungerissen bis zum Rissmoment, darüber gerissen, gezählt ab der Krümmung ohne Moment. Er "
        "gilt für EA und EI jedes Stabs mit diesem Querschnitt und seinem Material."):
        (
            "The equivalent E-modulus of a [Stab:sg]: the modulus that a plain, uncracked "
            "[Beton:sg] [Querschnitt:sg] would need to curve as much under the [Moment:sg] as the "
            "reinforced one. At the same point as the M–E_eq line of the "
            "[Spannung:sg]-[Dehnung:sg] analysis: uncracked up to the [Rissmoment:sg], cracked "
            "above it, counted from the [Krümmung:sg] without [Moment:sg]. It applies to EA and EI"
            " of every [Stab:sg] with this [Querschnitt:sg] and its [Material:sg]."),
    (
        "Der äquivalente E-Modul ist der Modul, den derselbe Querschnitt bräuchte, um sich unter "
        "der laufenden Kraft linear-elastisch gleich stark zu verformen. Solange keine Faser "
        "fliesst, ist es {text}."):
        (
            "The equivalent E-modulus is the modulus that the same [Querschnitt:sg] would need to "
            "deform as much, linear-elastically, under the varying force. As long as no fibre "
            "yields, it is {text}."),
    (
        "Der äquivalente E-Modul ist der Modul, den ein reiner Betonquerschnitt bräuchte – "
        "ungerissen, ohne Stahl, elastisch –, um sich unter der laufenden Kraft gleich stark zu "
        "verformen wie der bewehrte Querschnitt."):
        (
            "The equivalent E-modulus is the modulus that a plain [Beton:sg] [Querschnitt:sg] "
            "would need – uncracked, without steel, elastic – to deform under the varying force as"
            " much as the reinforced [Querschnitt:sg]."),
    (
        "Die Ebene liegt ausserhalb dessen, wofür die Werkstoffgesetze gelten: {grenzen}. Jenseits"
        " davon geben sie null zurück, und die Spannungen unten sind keine Aussage mehr."):
        (
            "The plane lies outside the range in which the [Werkstoffgesetz:pl] apply: {grenzen}. "
            "Beyond it they return zero, and the [Spannung:pl] below no longer mean anything."),
    (
        "Die Linie endet bei der grössten Verformung, zu der es noch ein Gleichgewicht gibt – dort"
        " erreicht die erste Faser die Grenze ihres Gesetzes, wie oben angegeben."):
        (
            "The line ends at the largest [Verformung:sg] for which an [Gleichgewicht:sg] still "
            "exists – there the first fibre reaches the limit of its law, as stated above."),
    (
        "Die Nulllinie bleibt parallel zur Achse der Biegung: gezogen wird der Rand {unten}, "
        "gedrückt der Rand {oben}."):
        (
            "The [Nulllinie:sg] stays parallel to the [Achse:sg] of [Biegung:sg]: the [Rand:sg] "
            "{unten} is in tension, the [Rand:sg] {oben} in compression."),
    "E-Modul, {name}": "E-modulus, {name}",
    "E-Modul, «{name}» (E_eq)": "E-modulus, “{name}” (E_eq)",
    (
        "E_eq: der E-Modul, den derselbe Querschnitt linear-elastisch bräuchte, um sich gleich "
        "stark zu verformen; gezählt ab dem Zustand ohne laufende Kraft. Solange keine Faser "
        "fliesst, ist es {text}."):
        (
            "E_eq: the E-modulus that the same [Querschnitt:sg] would need, linear-elastically, to"
            " deform as much; counted from the state without the varying force. As long as no "
            "fibre yields, it is {text}."),
    (
        "Eine Spannung-Dehnung-Analyse hält nichts gegen etwas: sie zeigt, was der Querschnitt "
        "tut. Gerechnet wird mit dem Faserintegral der Nachweise und mit den Werkstoffgesetzen, "
        "die die Analyse wählt."):
        (
            "A [Spannung:sg]-[Dehnung:sg] analysis does not compare anything with anything: it "
            "shows what the [Querschnitt:sg] does. It uses the fibre integration of the "
            "[Nachweis:pl] and the [Werkstoffgesetz:pl] chosen by the analysis."),
    "Fläche des Querschnitts": "Area of the [Querschnitt:sg]",
    "Gerissen (Zustand II)": "Cracked (state II)",
    (
        "Gezählt wird ab dem Zustand ohne laufende Kraft: was die festgehaltene Kraft allein "
        "verformt, kann ein solcher Querschnitt nicht abbilden. Ist sie null, ist es genau M = "
        "E·I·χ bzw. N = E·A·ε."):
        (
            "Counted from the state without the varying force: what the fixed force alone deforms "
            "cannot be represented by such a [Querschnitt:sg]. If it is zero, it is exactly M = "
            "E·I·χ or N = E·A·ε."),
    "Grenzdehnungen am Ende der Linie": "Ultimate [Dehnung:pl] at the end of the line",
    "Grösste Dehnung auf halber Höhe": "Largest [Dehnung:sg] at mid-height",
    "Grösste Dehnung im Schwerpunkt": "Largest [Dehnung:sg] at the [Schwerpunkt:sg]",
    "Grösste Krümmung": "Largest [Krümmung:sg]",
    "In {richtung} liegt keine Bewehrung – ohne sie gibt es keinen Querschnitt zum Auswerten.":
        (
            "In {richtung} there is no [Bewehrung:sg] – without it there is no [Querschnitt:sg] to"
            " evaluate."),
    "Kein E_eq: {grund}": "No E_eq: {grund}",
    (
        "Keine Faser fliesst: das Holz rechnet linear bis zum Bruch, und die Linie bleibt gerade "
        "bis zu ihrem Ende."):
        (
            "No fibre yields: the [Holz:sg] is linear up to [Bruch:sg], and the line stays "
            "straight to its end."),
    "Krümmung bei M": "[Krümmung:Sg] at M",
    "Krümmung ohne Moment": "[Krümmung:Sg] without [Moment:sg]",
    "Krümmung ohne Moment, unter der festen Normalkraft":
        "[Krümmung:Sg] without [Moment:sg], under the fixed [Normalkraft:sg]",
    "Massgebend: {grenze}.": "Governing: {grenze}.",
    "Mit charakteristischen Werten: f_ck statt f_cd, f_yk statt f_yd.":
        "With [charakteristischer Wert:pl]: f_ck instead of f_cd, f_yk instead of f_yd.",
    "Mit charakteristischen Werten: f_y statt f_yd.":
        "With [charakteristischer Wert:pl]: f_y instead of f_yd.",
    (
        "Mit gemischten Werten: jeder Baustahl rechnet mit seinem Wertesatz, wie gewählt. Ein "
        "Widerstand heisst darum weder Rd noch Rk, sondern schlicht R."):
        (
            "With mixed values: each [Baustahl:sg] uses its own set of values, as chosen. A "
            "[Widerstand:sg] is therefore called neither Rd nor Rk, but simply R."),
    (
        "Mit gemischten Werten: jeder Baustoff rechnet mit seinem Wertesatz, wie gewählt. Ein "
        "Widerstand heisst darum weder Rd noch Rk, sondern schlicht R."):
        (
            "With mixed values: each [Material:sg] uses its own set of values, as chosen. A "
            "[Widerstand:sg] is therefore called neither Rd nor Rk, but simply R."),
    "Moment für E_eq, «{name}»": "[Moment:Sg] for E_eq, “{name}”",
    "Neigung der Nulllinie am Ende": "Inclination of the [Nulllinie:sg] at the end",
    "Normalkraft für E_eq, «{name}»": "[Normalkraft:Sg] for E_eq, “{name}”",
    "Reiner Betonquerschnitt": "Plain [Beton:sg] [Querschnitt:sg]",
    "Rissmoment bei der Normalkraft": "[Rissmoment:Sg] at the [Normalkraft:sg]",
    "Rissmoment bei dieser Normalkraft": "[Rissmoment:Sg] at this [Normalkraft:sg]",
    "Rissnormalkraft beim Moment": "Cracking [Normalkraft:sg] at the [Moment:sg]",
    (
        "Schon ohne Moment gibt es keine Gleichgewichtslage – die Normalkraft allein übersteigt, "
        "was der Querschnitt aufnimmt."):
        (
            "Even without [Moment:sg] there is no [Gleichgewicht:sg] position – the "
            "[Normalkraft:sg] alone exceeds what the [Querschnitt:sg] can take."),
    (
        "Schon ohne Normalkraft gibt es keine Gleichgewichtslage – das Moment allein übersteigt, "
        "was der Querschnitt aufnimmt."):
        (
            "Even without [Normalkraft:sg] there is no [Gleichgewicht:sg] position – the "
            "[Moment:sg] alone exceeds what the [Querschnitt:sg] can take."),
    "Schon unter der festgehaltenen Kraft allein fliesst der Querschnitt.":
        "The [Querschnitt:sg] already yields under the fixed force alone.",
    "Tiefe des Querschnitts senkrecht zur Nulllinie":
        "Depth of the [Querschnitt:sg] perpendicular to the [Nulllinie:sg]",
    "Trägheitsmoment des Querschnitts": "[Trägheitsmoment:Sg] of the [Querschnitt:sg]",
    "Trägheitsmoment unter reiner Biegung": "[Trägheitsmoment:Sg] under pure [Biegung:sg]",
    "Ungerissen (Zustand I)": "Uncracked (state I)",
    (
        "Unter reiner Biegung kippt die Nulllinie, und senkrecht zur Achse der Biegung krümmt sich"
        " der Querschnitt darum stärker, als I allein sagt: wie einer mit I_red. Sonst zeigte ein "
        "unsymmetrischer Querschnitt schon seiner Form wegen einen kleineren Modul."):
        (
            "Under pure [Biegung:sg] the [Nulllinie:sg] tilts, and perpendicular to the [Achse:sg]"
            " of [Biegung:sg] the [Querschnitt:sg] therefore curves more than I alone says: like "
            "one with I_red. Otherwise an unsymmetrical [Querschnitt:sg] would show a smaller "
            "modulus merely because of its shape."),
    "Werkstoffgesetz {name}": "[Werkstoffgesetz:Sg] {name}",
    "Widerstandsmoment zum gezogenen Rand": "[Widerstandsmoment:Sg] for the tensioned [Rand:sg]",
    (
        "Zu dieser Kombination gibt es keine Gleichgewichtslage: der Querschnitt nimmt sie nicht "
        "auf."):
        (
            "For this combination there is no [Gleichgewicht:sg] position: the [Querschnitt:sg] "
            "cannot take it."),
    "aus dem Moment allein": "from the [Moment:sg] alone",
    (
        "bei diesem Moment gibt es keine Gleichgewichtslage – es übersteigt den Biegewiderstand "
        "bei dieser Normalkraft."):
        (
            "at this [Moment:sg] there is no [Gleichgewicht:sg] position – it exceeds the "
            "[Biegewiderstand:sg] at this [Normalkraft:sg]."),
    "bei einer Platte zieht das Moment für E_eq unten – ein negatives Moment hat keines.":
        (
            "for a [Platte:sg], the [Moment:sg] for E_eq pulls at the bottom – a negative "
            "[Moment:sg] has none."),
    "das gibt es bisher nur für einen {stahlbeton}, und «{name}» ist ein {bauweise}.":
        "this so far exists only for a {stahlbeton}, and “{name}” is a {bauweise}.",
    "der Querschnitt hat keine Bewehrung – ohne sie gibt es keine Momenten-Krümmungs-Linie.":
        (
            "the [Querschnitt:sg] has no [Bewehrung:sg] – without it there is no "
            "[Moment:sg]-[Krümmung:sg] line."),
    "die Dicke der Platte": "the thickness of the [Platte:sg]",
    "gerissen, beim Riss": "cracked, at cracking",
    "in x-Richtung liegt keine Bewehrung – ohne sie gibt es keine Momenten-Krümmungs-Linie.":
        (
            "there is no [Bewehrung:sg] in the x-direction – without it there is no "
            "[Moment:sg]-[Krümmung:sg] line."),
    "reiner Betonquerschnitt": "plain [Beton:sg] [Querschnitt:sg]",
    (
        "schon ohne Moment gibt es keine Gleichgewichtslage – die Normalkraft allein übersteigt, "
        "was der Querschnitt aufnimmt."):
        (
            "even without [Moment:sg] there is no [Gleichgewicht:sg] position – the "
            "[Normalkraft:sg] alone exceeds what the [Querschnitt:sg] can take."),
    "ungerissen, beim Riss": "uncracked, at cracking",
    "unter diesem Moment krümmt sich der Querschnitt nicht.":
        "under this [Moment:sg] the [Querschnitt:sg] does not curve.",
    "x-Richtung, Zug unten": "x-direction, tension at the bottom",
    "{name} bei {eps}, gilt ab {grenze}": "{name} at {eps}, valid from {grenze}",
    "{name} bei {eps}, gilt bis {grenze}": "{name} at {eps}, valid up to {grenze}",
    "{quelle}, {seite}, {wahl}.": "{quelle}, {seite}, {wahl}.",
    "Äquivalenter E-Modul, «{name}»": "Equivalent E-modulus, “{name}”",
    (
        "Am Bruttoquerschnitt reisst der gezogene Rand, wenn N/A + M/W = f_ct,eff; W gehört zu "
        "diesem Rand, v_z ist sein Abstand vom Schwerpunkt."):
        (
            "On the gross [Querschnitt:sg], a [Riss:sg] forms at the tensioned [Rand:sg] when N/A "
            "+ M/W = f_ct,eff; W belongs to this [Rand:sg], v_z is its distance from the "
            "[Schwerpunkt:sg]."),
    (
        "Das Rissmoment liegt über dem Biegewiderstand: bis zum Bruch bleibt der Querschnitt "
        "ungerissen, und reisst er, trägt er das Rissmoment nicht. Bei N = 0 prüft genau das der "
        "Nachweis gegen sprödes Versagen."):
        (
            "The [Rissmoment:sg] exceeds the [Biegewiderstand:sg]: up to [Bruch:sg] the "
            "[Querschnitt:sg] stays uncracked, and once a [Riss:sg] forms, it cannot carry the "
            "[Rissmoment:sg]. At N = 0 this is exactly what the [Nachweis:sg] against brittle "
            "[Bruch:sg] checks."),
    "Der Stahl fliesst schon, wenn der Querschnitt reisst.":
        "The steel already yields when the first [Riss:sg] forms in the [Querschnitt:sg].",
    "Der äquivalente Modul an den Ecken der Linie":
        "The equivalent modulus at the [Ecke:pl] of the line",
    (
        "Die Betone rechnen je mit ihrer Rechenart; gezeigt ist das Gesetz des Betons, der zuerst "
        "reisst."):
        (
            "Each [Beton:sg] uses its own computation mode; shown is the law of the [Beton:sg] in "
            "which the first [Riss:sg] forms."),
    (
        "Die Rissnormalkraft liegt über dem Zugwiderstand: bis zum Bruch bleibt der Querschnitt "
        "ungerissen, und reisst er, trägt er die Rissnormalkraft nicht."):
        (
            "The cracking [Normalkraft:sg] exceeds the tensile [Widerstand:sg]: up to [Bruch:sg] "
            "the [Querschnitt:sg] stays uncracked, and once a [Riss:sg] forms, it cannot carry the"
            " cracking [Normalkraft:sg]."),
    (
        "Ohne Beton reisst der Querschnitt nicht: er hat einen Zustand, und die Linie läuft von "
        "Anfang an über die Verformung. Zu jeder Krümmung (bei der N-ε-Linie: zu jeder Dehnung) "
        "wird die Ebene gesucht, die die festgehaltene Grösse trägt."):
        (
            "Without [Beton:sg] no [Riss:sg] forms in the [Querschnitt:sg]: it has one state, and "
            "the line runs via the [Verformung:sg] from the start. For each [Krümmung:sg] (for the"
            " N-ε line: for each [Dehnung:sg]) the plane is sought that carries the fixed "
            "quantity."),
    "Schon das Moment allein reisst den Querschnitt auf: die ganze Linie gilt gerissen.":
        (
            "The [Moment:sg] alone already produces [Riss:a] in the [Querschnitt:sg]: the whole "
            "line is taken as cracked."),
    (
        "Schon die Vorspannung, mit dem Moment, reisst den Querschnitt auf: die ganze Linie gilt "
        "gerissen."):
        (
            "The [Vorspannung:sg] together with the [Moment:sg] already produces [Riss:a] in the "
            "[Querschnitt:sg]: the whole line is taken as cracked."),
    (
        "Schon die Vorspannung, mit der Normalkraft, reisst den Querschnitt auf: die ganze Linie "
        "gilt gerissen."):
        (
            "The [Vorspannung:sg] together with the [Normalkraft:sg] already produces [Riss:a] in "
            "the [Querschnitt:sg]: the whole line is taken as cracked."),
    "Schon die Zugkraft allein reisst den Querschnitt auf: die ganze Linie gilt gerissen.":
        (
            "The [Zugkraft:sg] alone already produces [Riss:a] in the [Querschnitt:sg]: the whole "
            "line is taken as cracked."),
    "Spannung aus dem Moment an der Ecke, die zuerst reisst":
        "[Spannung:Sg] from the [Moment:sg] at the [Ecke:sg] where the first [Riss:sg] forms",
    (
        "Ungerissen (Zustand I) trägt der Beton Druck und Zug, linear mit E_c,eff – bis zum Riss: "
        "wo der Querschnitt reisst, sagt die Rissbedingung am Bruttoquerschnitt, und nur dort "
        "zählt die Zugfestigkeit. Darüber gilt der ungerissene Zustand nicht mehr, auch nicht zum "
        "Vergleich. Gerissen (Zustand II) trägt der Beton keinen Zug, und im Druck gilt das Gesetz"
        " der gewählten Rechenart."):
        (
            "Uncracked (state I), the [Beton:sg] carries compression and tension, linearly with "
            "E_c,eff – up to the [Riss:sg]: where the [Riss:sg] forms in the [Querschnitt:sg] is "
            "given by the cracking condition on the gross [Querschnitt:sg], and only there does "
            "the [Zugfestigkeit:sg] count. Beyond that, the uncracked state no longer applies, not"
            " even for comparison. Cracked (state II), the [Beton:sg] carries no tension, and in "
            "compression the law of the chosen computation mode applies."),
    (
        "Unter 1 rechnet die Parabel k_σ nicht: dort hätte ihr Nenner im ansteigenden Ast eine "
        "Nullstelle. So weit kommt es mit dem kriechweichen Modul und charakteristischen Werten; "
        "mit k_σ = 1 ist der Beton bis f_c bei ε_c1d linear."):
        (
            "Below 1 the parabola k_σ does not compute: there its denominator would have a zero in"
            " the rising branch. This happens with the modulus reduced by the [Kriechzahl:sg] and "
            "[charakteristischer Wert:pl]; with k_σ = 1 the [Beton:sg] is linear up to f_c at "
            "ε_c1d."),
    (
        "Unter reiner Biegung kippt die Nulllinie, bis kein Moment um die andere Achse bleibt. Am "
        "ungerissenen Bruttoquerschnitt hängt die Spannung dann auch vom Deviationsmoment I_yz ab,"
        " und es reisst die Ecke zuerst, die ihre Zugfestigkeit zuerst erreicht – bei einem "
        "unsymmetrischen Querschnitt eine Ecke, nicht der ganze Rand."):
        (
            "Under pure [Biegung:sg] the [Nulllinie:sg] tilts until no [Moment:sg] remains about "
            "the other [Achse:sg]. On the uncracked gross [Querschnitt:sg] the [Spannung:sg] then "
            "also depends on the product of inertia I_yz, and the first [Riss:sg] forms at the "
            "[Ecke:sg] that first reaches its [Zugfestigkeit:sg] – for an unsymmetrical "
            "[Querschnitt:sg] at [Ecke:a], not the whole [Rand:sg]."),
    "schon die Normalkraft allein reisst den Querschnitt auf – ohne Moment gibt es kein E_eq.":
        (
            "the [Normalkraft:sg] alone already produces [Riss:a] in the [Querschnitt:sg] – "
            "without [Moment:sg] there is no E_eq."),
    "Aus N und M": "From N and M",
    "Normalkraft-Dehnungs-Linie": "[Normalkraft:Sg]–[Dehnung:sg] curve",
    "ε oben/unten": "ε top/bottom",
    "Momenten-Krümmungs-Linie": "[Moment:Sg]–[Krümmung:sg] curve",
    "Rissaktive Dicke unter Zug: die kleinste Abmessung":
        "[Riss:Sg]-active thickness in tension: the smallest dimension",
    "die kleinste Abmessung des Betons": "the smallest dimension of the [Beton:sg]",
    (
        "Dieselbe Rissbedingung, nach der Normalkraft aufgelöst. Unter Zug gilt k_t für die "
        "rissaktive Dicke t, {dicke} – nicht für die unter Biegung wie beim Rissmoment. Ein "
        "negatives Moment zieht den anderen Rand: dann gilt dessen Abstand."):
        (
            "The same cracking condition, solved for the [Normalkraft:sg]. Under tension, k_t "
            "applies to the effective cracking thickness t, {dicke} – not to the one in "
            "[Biegung:sg] as for the [Rissmoment:sg]. A negative [Moment:sg] pulls the other "
            "[Rand:sg]: then its distance applies."),
}
