# Die Sätze aus opencivil/decke/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "am Rand": "at the [Rand:sg]",
    "Das Linienlager «{l.name}» liegt neben den Platten – es trägt nichts.":
        "The line [Auflager:sg] “{l.name}” lies outside the [Platte:pl] – it carries nothing.",
    "Das Linienlager «{w.name}» hat keine Länge.":
        "The line [Auflager:sg] “{w.name}” has no length.",
    "Das Linienlager «{w.name}» hält weder Höhe noch Drehung – es trägt nichts.":
        (
            "The line [Auflager:sg] “{w.name}” restrains neither the vertical [Verschiebung:sg] "
            "nor the [Verdrehung:sg] – it carries nothing."),
    "Das Netz folgt {fehlend} Stücken einer Linie nicht genau – eine Ecke ist zu spitz.":
        "The mesh does not follow {fehlend} pieces of a line exactly – [Ecke:a] is too sharp.",
    (
        "Das gäbe {len_feld} Streifen – mehr als {STREIFEN_HOECHSTENS}. Bitte die Streifenbreite "
        "grösser wählen."):
        (
            "That would give {len_feld} strips – more than {STREIFEN_HOECHSTENS}. Please choose a "
            "larger strip width."),
    "Der Beton der Platte «{p.name}» braucht einen Elastizitätsmodul.":
        "The [Beton:sg] of the [Platte:sg] “{p.name}” needs [Elastizitätsmodul:a].",
    "Der Durchlaufträger steht nicht im Gleichgewicht: am Ende V = {V:.6g} N, M = {M:.6g} Nm.":
        (
            "The [Durchlaufträger:sg] is not in [Gleichgewicht:sg]: at the end V = {V:.6g} N, M = "
            "{M:.6g} Nm."),
    "Der Rand der Platte «{p.name}» schneidet sich selbst.":
        "The [Rand:sg] of the [Platte:sg] “{p.name}” intersects itself.",
    "Der Rand der Zone «{z.name}» schneidet sich selbst.":
        "The [Rand:sg] of the zone “{z.name}” intersects itself.",
    "Der Träger «{u.name}» hat keine Länge.": "The [Träger:sg] “{u.name}” has no length.",
    "Der Träger «{u.name}» heisst wie ein Feldstreifen – bitte umbenennen.":
        "The [Träger:sg] “{u.name}” has the same name as a [Feld:sg] strip – please rename it.",
    "Der Träger «{u.name}» liegt auf keiner Platte.":
        "The [Träger:sg] “{u.name}” does not lie on any [Platte:sg].",
    "Die Einzellast «{last.name}» braucht eine Verteilfläche.":
        "The [Einzellast:sg] “{last.name}” needs a distribution area.",
    "Die Flächenlast «{last.name}» hat keine Fläche.":
        "The [Flächenlast:sg] “{last.name}” has no area.",
    "Die Last «{last.name}» liegt auf der Platte «{last.platte}», die es nicht gibt.":
        (
            "The [Last:sg] “{last.name}” lies on the [Platte:sg] “{last.platte}”, which does not "
            "exist."),
    (
        "Die Last «{name}» liegt zum Teil neben den Platten: {kn_abs_gesamt_getragen} kN trägt "
        "niemand."):
        (
            "The [Last:sg] “{name}” lies partly outside the [Platte:pl]: {kn_abs_gesamt_getragen} "
            "kN are not carried by anything."),
    (
        "Die Linienlast «{last.name}» liegt zum Teil neben den Platten: {kn_abs_gesamt_getragen} "
        "kN trägt niemand."):
        (
            "The [Linienlast:sg] “{last.name}” lies partly outside the [Platte:pl]: "
            "{kn_abs_gesamt_getragen} kN are not carried by anything."),
    "Die Platte linear elastisch und ungerissen, mit finiten Elementen – auch die Durchbiegung":
        (
            "The [Platte:sg] linear elastic and uncracked, with finite elements – including the "
            "[Durchbiegung:sg]"),
    "Die Platte «{p.name}» hat keine Fläche.": "The [Platte:sg] “{p.name}” has no area.",
    "Die Platten «{a}» und «{b}» überlappen sich.": "The [Platte:pl] “{a}” and “{b}” overlap.",
    (
        "Die Probe geht nicht auf: die Lager tragen {self_lagerkraft:.6g} kN, {worauf} liegen "
        "{self_summe_self_daneben:.6g} kN."):
        (
            "The check does not balance: the [Auflager:pl] carry {self_lagerkraft:.6g} kN, while "
            "{self_summe_self_daneben:.6g} kN lie {worauf}."),
    "Die Stütze «{s.name}» steht neben den Platten – sie trägt nichts.":
        "The [Stütze:sg] “{s.name}” stands outside the [Platte:pl] – it carries nothing.",
    "Die Träger «{a.name}» und «{b.name}» liegen parallel übereinander.":
        "The [Träger:pl] “{a.name}” and “{b.name}” lie parallel on top of each other.",
    "Die Zone «{namen[0]}» zählt": "The zone “{namen[0]}” counts",
    "Die Zonen {namen} zählen": "The zones {namen} count",
    "Die Zonen «{a}» und «{b}» überlappen sich.": "The zones “{a}” and “{b}” overlap.",
    "Eigengewicht {p.name}": "[Eigengewicht:Sg] {p.name}",
    "Eigengewicht {u.name}": "[Eigengewicht:Sg] {u.name}",
    (
        "Eine Stütze hält als Punkt: über ihr wachsen die Momente mit feinerem Netz ohne Grenze, "
        "und ihre Werte dort hängen von der Netzweite ab."):
        (
            "[Stütze:A] acts at a single point: above it the [Moment:pl] grow without limit as the"
            " mesh is refined, and their values there depend on the mesh size."),
    "Jede Last in Streifen zweier Richtungen, für die Tragsicherheit":
        "Each [Last:sg] in strips of two directions, for [Tragsicherheit:sg]",
    (
        "Mit der Netzweite {decke.netzweite:g} m hätte das Netz etwa {zahl} Knoten – mehr als "
        "{KNOTEN_HOECHSTENS}. Bitte die Netzweite mindestens {_weite_fuer_decke:g} m wählen."):
        (
            "With a mesh size of {decke.netzweite:g} m the mesh would have about {zahl} "
            "[Knoten:pl] – more than {KNOTEN_HOECHSTENS}. Please choose a mesh size of at least "
            "{_weite_fuer_decke:g} m."),
    "Noch keine Platte – mit «Platte» zeichnen.":
        "No [Platte:sg] yet – draw one with “[Platte:Sg]”.",
    (
        "Platte {platte}: auf {fest_a} m² gibt {wer} {fest_anteil} % der Last in {r}, aber {wo} – "
        "dieser Teil fällt aus."):
        (
            "[Platte:Sg] {platte}: on {fest_a} m², {wer} sends {fest_anteil} % of the [Last:sg] "
            "into {r}, but {wo} – this part is lost."),
    (
        "Platte {platte}: auf {fest_a} m² trägt keine Richtung – {wo}. Dort fällt die Last aus; es"
        " fehlt ein Lager oder ein Träger."):
        (
            "[Platte:Sg] {platte}: on {fest_a} m² no direction carries – {wo}. There the [Last:sg]"
            " is lost; [Auflager:a] or [Träger:a] is missing."),
    "Streifenmethode": "Strip [Verfahren:sg]",
    "{was} «{name}» liegt zum Teil neben den Platten: {kn_abs_gesamt_getragen} kN trägt niemand.":
        (
            "{was} “{name}” lies partly outside the [Platte:pl]: {kn_abs_gesamt_getragen} kN are "
            "not carried by anything."),
    "{wer} nur in der Streifenmethode: die FEM teilt die Last nicht auf.":
        "{wer} only in the strip [Verfahren:sg]: the FEM does not distribute the [Last:sg].",
    "Überall derselbe Anteil in Richtung 1 – ausser in den Zonen":
        "The same share in direction 1 everywhere – except in the zones",
    "über Stützen": "over [Stütze:pl]",
    (
        "Je Stelle nach ihren Lagern: zum nahen Rand, sonst mehr in die kürzere Spannweite (Folie "
        "31) – mit Bändern durch die Stützen und an offenen Rändern"):
        (
            "At each point according to its [Auflager:pl]: towards the near [Rand:sg], otherwise "
            "more into the shorter [Spannweite:sg] (slide 31) – with bands through the [Stütze:pl]"
            " and at open [Rand:pl]"),
    "Decke: {name}": "[Decke:Sg]: {name}",
    "Auf {n} Streifen liegt Last, aber sie liegen auf keiner Platte.":
        "[Last:A] acts on {n} strips, but they do not lie on any [Platte:sg].",
    "Auf «{name}» liegt Last, aber er liegt auf keiner Platte.":
        "[Last:A] acts on “{name}”, but it does not lie on any [Platte:sg].",
    "Aufteilung fest: {eins} % der Last in Richtung 1, {zwei} % in Richtung 2.":
        "Fixed distribution: {eins} % of the [Last:sg] in direction 1, {zwei} % in direction 2.",
    (
        "Automatisch, nach Folie 31 verallgemeinert: je Zelle zweier Feldstreifen trägt die "
        "Richtung, die Lager hat; trägt keine, fällt die Last dort aus. Tragen beide, geht die "
        "Last zum nahen Rand, wenn sie näher als ein Viertel der kürzeren Spannweite an einem "
        "Lager liegt, nahe zweier Ränder je zur Hälfte. Sonst geht sie mehr in die kürzere "
        "Spannweite: bei gleichen je zur Hälfte, ab dem Verhältnis {ganz_ab} ganz, dazwischen "
        "geradlinig. Ein Kragarm zählt doppelt (nach Vorgabe; die Norm lässt jede Aufteilung zu, "
        "die im Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2)."):
        (
            "Automatic, generalised from slide 31: in each cell of two [Feld:sg] strips, the "
            "direction that has [Auflager:pl] carries; if neither does, the [Last:sg] is lost "
            "there. If both carry, the [Last:sg] goes to the near [Rand:sg] when it lies closer to"
            " [Auflager:a] than a quarter of the shorter [Spannweite:sg], half to each when it is "
            "near two [Rand:pl]. Otherwise more of it goes into the shorter [Spannweite:sg]: half "
            "each for equal ones, all of it from the ratio {ganz_ab} on, linearly in between. "
            "[Kragarm:A] counts double (by default; the [Norm:sg] allows any distribution that is "
            "in [Gleichgewicht:sg], SIA 262:2025, 4.1.4.2.2)."),
    "Band": "Band",
    "Band {art}": "Band {art}",
    "Bänder, von der Rechnung gelegt": "Bands, placed by the [Berechnung:sg]",
    "Das Eigengewicht je m² ist ρ · g · h, mit der Dichte des Stahlbetons und g = 10 m/s².":
        (
            "The [Eigengewicht:sg] per m² is ρ · g · h, with the density of the [Stahlbeton:sg] "
            "and g = 10 m/s²."),
    (
        "Das Gefälle der gemittelten Momente je Dreieck gibt die Querkräfte, an den Knoten ebenso "
        "gemittelt. An einem Rand, einem Lager und einer Stütze sind sie mit einem groben Netz "
        "ungenauer als im Feld."):
        (
            "The gradient of the averaged [Moment:pl] in each triangle gives the [Querkraft:pl], "
            "averaged at the [Knoten:pl] in the same way. At [Rand:a], [Auflager:a] and [Stütze:a]"
            " they are less accurate with a coarse mesh than in the [Feld:sg]."),
    (
        "Das Netz hat {knoten} Knoten und {dreiecke} Dreiecke, ihre Seiten höchstens {weite} m "
        "lang. Es folgt den Rändern der Platten, den Linienlagern, den Trägern und den "
        "Linienlasten; jede Stütze ist einer seiner Knoten."):
        (
            "The mesh has {knoten} [Knoten:pl] and {dreiecke} triangles, their sides at most "
            "{weite} m long. It follows the [Rand:pl] of the [Platte:pl], the line [Auflager:pl], "
            "the [Träger:pl] and the [Linienlast:pl]; each [Stütze:sg] is one of its [Knoten:pl]."),
    (
        "Der Balken ist so steif wie das Rechteck b × (h + h_T) ohne den Teil, den die Platte "
        "schon trägt. M und V des Trägers sind die des Balkens und die der Platte über seine "
        "Breite: b mal das Mittel von m_t und v_t quer zu ihm, in seiner Richtung (nach Vorgabe, "
        "nicht nachgeschlagen). Die Querkraft des Balkens ist je Stück zwischen zwei Knoten fest; "
        "an einem Lager ist sie aus den zwei Stücken daneben linear bis zu ihm verlängert."):
        (
            "The [Balken:sg] is as stiff as the rectangle b × (h + h_T) without the part the "
            "[Platte:sg] already carries. M and V of the [Träger:sg] are those of the [Balken:sg] "
            "together with those of the [Platte:sg] over its width: b times the mean of m_t and "
            "v_t across it, in its direction (by default, not looked up). The [Querkraft:sg] of "
            "the [Balken:sg] is constant on each piece between two [Knoten:pl]; at [Auflager:a] it"
            " is extended linearly up to it from the two pieces next to it."),
    "Der Streifen «{name}» trägt nicht – {warum}": "The strip “{name}” does not carry – {warum}",
    "Die Last": "The [Last:sg]",
    "Die Linienlast": "The [Linienlast:sg]",
    "Die Momente der Platte aus ihrer Krümmung, nach Kirchhoff":
        "The [Moment:pl] of the [Platte:sg] from its [Krümmung:sg], after Kirchhoff",
    (
        "Die Platte {platten} trägt schief zu x und y: ihre Streifen geben Drillmomente m_xy, bei "
        "45° halb so gross wie das Moment des Streifens. Die linearisierte Fliessbedingung gilt "
        "nur näherungsweise und nur, solange die Drillmomente mässig bleiben (SIA 262:2025, "
        "4.3.2.6); wo die Hauptmomente deutlich schräg zur Bewehrung in x und y stehen, gehört das"
        " eigens in die Bemessung (4.3.2.5)."):
        (
            "The [Platte:sg] {platten} carries skew to x and y: its strips give twisting "
            "[Moment:pl] m_xy, at 45° half as large as the [Moment:sg] of the strip. The "
            "linearised yield condition holds only approximately and only as long as the twisting "
            "[Moment:pl] remain moderate (SIA 262:2025, 4.3.2.6); where the principal [Moment:pl] "
            "are clearly inclined to the [Bewehrung:sg] in x and y, this must be treated "
            "separately in the [Bemessung:sg] (4.3.2.5)."),
    (
        "Die Platten {platten} tragen schief zu x und y: ihre Streifen geben Drillmomente m_xy, "
        "bei 45° halb so gross wie das Moment des Streifens. Die linearisierte Fliessbedingung "
        "gilt nur näherungsweise und nur, solange die Drillmomente mässig bleiben (SIA 262:2025, "
        "4.3.2.6); wo die Hauptmomente deutlich schräg zur Bewehrung in x und y stehen, gehört das"
        " eigens in die Bemessung (4.3.2.5)."):
        (
            "The [Platte:pl] {platten} carry skew to x and y: their strips give twisting "
            "[Moment:pl] m_xy, at 45° half as large as the [Moment:sg] of the strip. The "
            "linearised yield condition holds only approximately and only as long as the twisting "
            "[Moment:pl] remain moderate (SIA 262:2025, 4.3.2.6); where the principal [Moment:pl] "
            "are clearly inclined to the [Bewehrung:sg] in x and y, this must be treated "
            "separately in the [Bemessung:sg] (4.3.2.5)."),
    "Die Platte «{name}» ist nicht genug gehalten – sie könnte sich frei bewegen.":
        "The [Platte:sg] “{name}” is not sufficiently restrained – it could move freely.",
    "Die Platten {namen} sind nicht genug gehalten – sie könnten sich frei bewegen.":
        "The [Platte:pl] {namen} are not sufficiently restrained – they could move freely.",
    (
        "Die Platten tragen in verschiedenen Richtungen: {richtungen}. Die Aufteilung gilt je "
        "Platte in ihren zwei Richtungen."):
        (
            "The [Platte:pl] carry in different directions: {richtungen}. The distribution applies"
            " to each [Platte:sg] in its two directions."),
    "Die Querkräfte aus dem Gefälle der Momente":
        "The [Querkraft:pl] from the gradient of the [Moment:pl]",
    (
        "Die Richtungen der Platte {platten} wählt die Rechnung selbst, entlang der Ränder: "
        "Richtung 1 läuft parallel zu den meisten Metern Rand – ein Rand quer dazu zählt mit, denn"
        " Richtung 2 steht rechtwinklig darauf. Platten, die aneinanderstossen, bekommen dieselben"
        " Richtungen, damit die Streifen über die Fuge laufen (nach Vorgabe; die Norm lässt jede "
        "Aufteilung zu, die im Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2)."):
        (
            "The [Berechnung:sg] chooses the directions of the [Platte:sg] {platten} itself, along"
            " the [Rand:pl]: direction 1 runs parallel to the most metres of [Rand:sg] – [Rand:a] "
            "across it counts too, because direction 2 is perpendicular to it. [Platte:Pl] that "
            "adjoin get the same directions, so that the strips run across the joint (by default; "
            "the [Norm:sg] allows any distribution that is in [Gleichgewicht:sg], SIA 262:2025, "
            "4.1.4.2.2)."),
    (
        "Die Richtungen der Platten {platten} wählt die Rechnung selbst, entlang der Ränder: "
        "Richtung 1 läuft parallel zu den meisten Metern Rand – ein Rand quer dazu zählt mit, denn"
        " Richtung 2 steht rechtwinklig darauf. Platten, die aneinanderstossen, bekommen dieselben"
        " Richtungen, damit die Streifen über die Fuge laufen (nach Vorgabe; die Norm lässt jede "
        "Aufteilung zu, die im Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2)."):
        (
            "The [Berechnung:sg] chooses the directions of the [Platte:pl] {platten} itself, along"
            " the [Rand:pl]: direction 1 runs parallel to the most metres of [Rand:sg] – [Rand:a] "
            "across it counts too, because direction 2 is perpendicular to it. [Platte:Pl] that "
            "adjoin get the same directions, so that the strips run across the joint (by default; "
            "the [Norm:sg] allows any distribution that is in [Gleichgewicht:sg], SIA 262:2025, "
            "4.1.4.2.2)."),
    "Durchlaufträger, je Meter ihrer Breite": "[Durchlaufträger:Pl], per metre of their width",
    (
        "Ebenso m_max, das Moment, das ein eingespanntes Lager hält, mit dem Vorzeichen der "
        "Platte: negativ, wo es oben zieht. Liegt Platte zu beiden Seiten, hält es nur den "
        "Unterschied ihrer Momente; dann gilt das Vorzeichen der Seite, die stärker zieht."):
        (
            "Likewise m_max, the [Moment:sg] held by a fixed [Auflager:sg], with the sign "
            "convention of the [Platte:sg]: negative where it pulls at the top. If there is "
            "[Platte:sg] on both sides, it holds only the difference of their [Moment:pl]; the "
            "sign is then that of the side that pulls more."),
    "Ein Flächenlager drückt gleichmässig über seine Breite l":
        "An area [Auflager:sg] presses uniformly over its width l",
    (
        "Ein Streifen der Breite b in der Richtung φ gegen x trägt mit M und V; je Meter sind das "
        "m und v. An einer Stelle zählen alle Streifen über ihr: je Richtung ein Feldstreifen und "
        "jeder Träger, in dessen Fläche sie liegt."):
        (
            "A strip of width b in the direction φ from x carries with M and V; per metre these "
            "are m and v. At a point, all strips over it count: one [Feld:sg] strip per direction "
            "and every [Träger:sg] in whose area it lies."),
    "Ein Träger: Balken in der Mittelebene und Platte über seine Breite b":
        "[Träger:A]: [Balken:sg] in the mid-plane and [Platte:sg] over its width b",
    "Eine Stütze hält die Platte in ihrer Mitte, als Punkt; ihr Querschnitt zählt dabei nicht.":
        (
            "[Stütze:A] holds the [Platte:sg] at its centre, as a point; its [Querschnitt:sg] does"
            " not count."),
    "Erdbeschleunigung für das Eigengewicht (nach Vorgabe des Benutzers)":
        "Gravitational acceleration for the [Eigengewicht:sg] (as set by the user)",
    "Erforderliche Biegewiderstände": "Required [Biegewiderstand:pl]",
    "Erforderliche Biegewiderstände, linearisierte Fliessbedingung":
        "Required [Biegewiderstand:pl], linearised yield condition",
    "Erforderliche Biegewiderstände, ohne Lastverteilelemente":
        "Required [Biegewiderstand:pl], without [Last:sg] distribution elements",
    "Es fallen aus: {kraefte}.": "Lost: {kraefte}.",
    "FEM der Decke": "FEM of the [Decke:sg]",
    (
        "FEM: die ganze Platte linear elastisch und ungerissen, mit E_cm und ν_c ihres Betons (SIA"
        " 262:2025, 4.1.4.1.1 und 4.1.4.1.3; ν_c nach 3.1.2.3.5), als dünne Platte nach Kirchhoff "
        "aus Dreiecken DKT (Batoz, Bathe und Ho 1980). Die Lager halten, wie sie gezeichnet sind: "
        "ein Linienlager die Höhe und, eingespannt, die Drehung quer zu ihm; eine Stütze nur ihren"
        " Punkt. Ein Träger mit Höhe ist ein Balken in der Mittelebene der Platte, ohne "
        "Torsionssteifigkeit; ohne Höhe trägt an seiner Stelle nur die Platte. Umgelagert wird "
        "nichts."):
        (
            "FEM: the whole [Platte:sg] linear elastic and uncracked, with E_cm and ν_c of its "
            "[Beton:sg] (SIA 262:2025, 4.1.4.1.1 and 4.1.4.1.3; ν_c according to 3.1.2.3.5), as a "
            "thin Kirchhoff [Platte:sg] made of DKT triangles (Batoz, Bathe and Ho 1980). The "
            "[Auflager:pl] restrain as drawn: a line [Auflager:sg] the vertical [Verschiebung:sg] "
            "and, if fixed, the [Verdrehung:sg] across it; [Stütze:a] only its point. [Träger:A] "
            "with a height is [Balken:a] in the mid-plane of the [Platte:sg], without [Torsion:sg]"
            " [Steifigkeit:sg]; without height, only the [Platte:sg] carries in its place. Nothing"
            " is redistributed."),
    "Fern der Lager, in die kürzere Spannweite":
        "Far from the [Auflager:pl], into the shorter [Spannweite:sg]",
    (
        "Gerechnet wird von unten nach oben: zuerst die Feldstreifen, dann die Bänder und die "
        "Träger, die tiefere Stufe zuerst: {reihe}. Was ein Durchlaufträger an Lagerkraft abgibt, "
        "ist die Last dessen, auf dem er liegt."):
        (
            "Computed from the bottom up: first the [Feld:sg] strips, then the bands and the "
            "[Träger:pl], the lower level first: {reihe}. What [Durchlaufträger:a] passes on as "
            "[Auflagerkraft:sg] is the [Last:sg] of the one it rests on."),
    (
        "Gerechnet wird von unten nach oben: zuerst die Feldstreifen, dann die Bänder, die tiefere"
        " Stufe zuerst: {reihe}. Was ein Durchlaufträger an Lagerkraft abgibt, ist die Last "
        "dessen, auf dem er liegt."):
        (
            "Computed from the bottom up: first the [Feld:sg] strips, then the bands, the lower "
            "level first: {reihe}. What [Durchlaufträger:a] passes on as [Auflagerkraft:sg] is the"
            " [Last:sg] of the one it rests on."),
    (
        "Gerechnet wird von unten nach oben: zuerst die Feldstreifen, dann die Träger, die tiefere"
        " Stufe zuerst: {reihe}. Was ein Durchlaufträger an Lagerkraft abgibt, ist die Last "
        "dessen, auf dem er liegt."):
        (
            "Computed from the bottom up: first the [Feld:sg] strips, then the [Träger:pl], the "
            "lower level first: {reihe}. What [Durchlaufträger:a] passes on as [Auflagerkraft:sg] "
            "is the [Last:sg] of the one it rests on."),
    (
        "Gesucht am Schwerpunkt jeder Zelle der Bilder und an den Stellen, an denen ein "
        "Durchlaufträger springt oder Querkraft oder Last null werden."):
        (
            "Searched at the [Schwerpunkt:sg] of every cell of the plots and at the points where "
            "[Durchlaufträger:a] jumps or the [Querkraft:sg] or the [Last:sg] becomes zero."),
    (
        "Gesucht an jedem Knoten des Netzes: über ein Dreieck ist jede Grösse linear, das Grösste "
        "liegt also an einer Ecke."):
        (
            "Searched at every [Knoten:sg] of the mesh: over a triangle every quantity is linear, "
            "so the largest lies at [Ecke:a]."),
    "In allen Fällen": "In all cases",
    (
        "Je Richtung sind die Streifen höchstens {breite} m breit; geteilt wird an jeder Ecke "
        "einer Platte, jedem Rand eines Trägers und Stützenbereichs und jedem Ende eines "
        "Linienlagers."):
        (
            "In each direction the strips are at most {breite} m wide; they are divided at every "
            "[Ecke:sg] of a [Platte:sg], every [Rand:sg] of a [Träger:sg] and of a [Stütze:sg] "
            "region and every end of a line [Auflager:sg]."),
    "Kombination «{name}»": "Combination “{name}”",
    "Kombination «{name}»: keine Beiwerte – sie ist leer.":
        "Combination “{name}”: no factors – it is empty.",
    "Kombination «{name}»: {summe}": "Combination “{name}”: {summe}",
    "Lager [kN/m]": "[Auflager:Pl] [kN/m]",
    "Last und Lagerkräfte je Fall": "[Last:Sg] and [Auflagerkraft:pl] per case",
    "Lasten, nach unten positiv": "[Last:Pl], positive downwards",
    "Lastverteilelemente: was der Bereich zusätzlich braucht":
        "[Last:Sg] distribution elements: what the region additionally needs",
    (
        "Längs eines Linienlagers gehört zu jedem Knoten das Stück bis zur Mitte der Kanten "
        "daneben; was er trägt, verteilt sich gleichmässig darüber, ausgeglichen mit seinen "
        "Nachbarn mitten im Lager. An den Enden, an einer Ecke und wo ein anderes Lager anstösst, "
        "greift die Kraft im Punkt an."):
        (
            "Along a line [Auflager:sg], each [Knoten:sg] owns the piece up to the middle of the "
            "adjacent [Kante:pl]; what it carries is spread uniformly over it, balanced with its "
            "neighbours in the middle of the [Auflager:sg]. At the ends, at [Ecke:a] and where "
            "another [Auflager:sg] adjoins, the force acts at the point."),
    "Momente positiv mit Zug unten.": "[Moment:Pl] positive with tension at the bottom.",
    "Namen": "Names",
    "Nichts trägt in diesem Fall.": "Nothing carries in this case.",
    "Ohne Last.": "No [Last:sg].",
    "Ohne Last: {namen}.": "Without [Last:sg]: {namen}.",
    "Ort": "Location",
    (
        "Q ist die Last auf dem Durchlaufträger, mit dem, was tiefere Durchlaufträger in ihn "
        "geben. s misst längs der Richtung φ des Durchlaufträgers, s = x · cos φ + y · sin φ: in x"
        " ist s = x, in y ist s = y. Nebeneinander liegende Durchlaufträger, die dasselbe tragen, "
        "stehen in einer Zeile."):
        (
            "Q is the [Last:sg] on the [Durchlaufträger:sg], including what lower "
            "[Durchlaufträger:pl] pass into it. s measures along the direction φ of the "
            "[Durchlaufträger:sg], s = x · cos φ + y · sin φ: in x, s = x, in y, s = y. Adjacent "
            "[Durchlaufträger:pl] that carry the same are shown in one row."),
    (
        "Streifenmethode (Stahlbeton II, 7.2 Platten, Folien 27 bis 39): jede Last geht in "
        "Streifen zweier Richtungen zu den Lagern; die Streifen selbst tragen ohne Drillmoment. "
        "Das ist eine Gleichgewichtslösung nach der statischen Methode und damit ein unterer "
        "Grenzwert der Traglast (SIA 262:2025, 4.1.4.2.2) – für die Tragsicherheit (4.1.4.2.1), "
        "und nur, wenn das Verformungsvermögen gesichert ist (4.1.4.2.4). Statisch unbestimmte "
        "Streifen sind elastisch gelöst, mit E_cm · h³/12 je Meter der ungerissenen Platte "
        "(4.1.4.1.3); ein Träger trägt als Flächenlager mit gleichmässiger Pressung über seine "
        "Breite (Folie 33)."):
        (
            "Strip [Verfahren:sg] (Stahlbeton II, 7.2 Platten, slides 27 to 39): every [Last:sg] "
            "goes to the [Auflager:pl] in strips of two directions; the strips themselves carry "
            "without twisting [Moment:sg]. This is an [Gleichgewicht:sg] solution by the static "
            "[Verfahren:sg] and thus a lower bound of the ultimate [Last:sg] (SIA 262:2025, "
            "4.1.4.2.2) – for [Tragsicherheit:sg] (4.1.4.2.1), and only if the "
            "[Verformungsvermögen:sg] is ensured (4.1.4.2.4). Statically indeterminate strips are "
            "solved elastically, with E_cm · h³/12 per metre of the uncracked [Platte:sg] "
            "(4.1.4.1.3); [Träger:a] carries as an area [Auflager:sg] with uniform pressure over "
            "its width (slide 33)."),
    "Stufe {stufe:g}": "Level {stufe:g}",
    "Träger, über ihre ganze Breite": "[Träger:Pl], over their full width",
    "Was ein Lastverteilelement l_x × l_y zusätzlich braucht":
        "What a [Last:sg] distribution element l_x × l_y additionally needs",
    "Zonen – sie gehen der Aufteilung vor": "Zones – they take precedence over the distribution",
    "auf den Durchlaufträgern": "on the [Durchlaufträger:pl]",
    "auf den Platten": "on the [Platte:pl]",
    "bis": "to",
    "von": "from",
    "die Zone {name}": "the zone {name}",
    "die feste Aufteilung": "the fixed distribution",
    "die ganze Platte": "the whole [Platte:sg]",
    "er liegt auf nichts.": "it lies on nothing.",
    "er liegt nur auf «{lager}», und nichts hält seine Drehung.":
        "it rests only on “{lager}”, and nothing restrains its [Verdrehung:sg].",
    "erforderlich": "required",
    "hält sie nichts in der Höhe": "nothing holds it vertically",
    "in Richtung 1": "in direction 1",
    "in Richtung 2": "in direction 2",
    "in der Platte": "in the [Platte:sg]",
    "in {richtungen} {warum}": "in {richtungen}, {warum}",
    "jede Platte": "each [Platte:sg]",
    "kleinst": "smallest",
    "liegt sie auf nichts": "it lies on nothing",
    "liegt sie nur auf «{lager}», und nichts hält ihre Drehung":
        "it rests only on “{lager}”, and nothing restrains its [Verdrehung:sg]",
    "nichts hält ihn in der Höhe.": "nothing holds it vertically.",
    "nichts hält sie in der Höhe.": "nothing holds them vertically.",
    "oben, in x": "top, in x",
    "oben, in y": "top, in y",
    "unten, in x": "bottom, in x",
    "unten, in y": "bottom, in y",
    "r_max ist der Wert mit dem grössten Betrag.": "r_max is the value with the largest magnitude.",
    "sie liegen auf nichts.": "they lie on nothing.",
    "sie liegen nur auf «{lager}», und nichts hält ihre Drehung.":
        "they rest only on “{lager}”, and nothing restrains their [Verdrehung:sg].",
    (
        "u misst längs des Trägers ab seinem Anfang. V ist die Querkraft mit dem grössten Betrag, "
        "positiv, wo das Moment längs u wächst."):
        (
            "u measures along the [Träger:sg] from its start. V is the [Querkraft:sg] with the "
            "largest magnitude, positive where the [Moment:sg] increases along u."),
    "wo": "where",
    "{beiwert:g} · «{name}»": "{beiwert:g} · “{name}”",
    "{kraft} kN fallen aus.": "{kraft} kN are lost.",
    "{name} ({stufe})": "{name} ({stufe})",
    "{n} Streifen tragen nicht – {warum}": "{n} strips do not carry – {warum}",
    "{ort}, verteilt über {lx} × {ly} m": "{ort}, distributed over {lx} × {ly} m",
    "«{name}» {kraft} kN": "“{name}” {kraft} kN",
    (
        "Über einer Stütze nehmen die Streifen die Stützenkraft Q als gleichmässige Pressung im "
        "Stützenbereich ab; damit sie als Punkt hineinpasst, braucht der Bereich die Widerstände "
        "oben. Unter einer Einzellast Q tauschen oben und unten."):
        (
            "Over [Stütze:a], the strips take the [Stütze:sg] force Q as uniform pressure in the "
            "[Stütze:sg] region; for it to fit in as a point, the region needs the [Widerstand:pl]"
            " at the top. Under [Einzellast:a] Q, top and bottom swap."),
    (
        "Die Bänder legt die Rechnung selbst, weil sie automatisch aufteilt: durch jede Stütze in "
        "den Richtungen der Platte, von Lager zu Lager, und innen an jedem offenen Rand – einem "
        "freien Rand, einem Lochrand, einer Fuge zu einer Platte mit anderen Richtungen –, wo die "
        "Streifen quer dazu schon ein Lager haben. Jedes Band liegt auf mindestens zwei Lagern; "
        "ein Träger oder eine Wand längs ersetzt es. Ein Band liegt auf den Trägern, die es "
        "kreuzt, und ein Band am Rand auf einem über Stützen (nach Vorgabe; die Norm lässt jede "
        "Aufteilung zu, die im Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2)."):
        (
            "The [Berechnung:sg] places the bands itself, because it distributes automatically: "
            "through each [Stütze:sg] in the directions of the [Platte:sg], from [Auflager:sg] to "
            "[Auflager:sg], and inside along each open [Rand:sg] – a free [Rand:sg], the [Rand:sg]"
            " of [Öffnung:a], a joint to [Platte:a] with other directions – where the strips "
            "across it already have [Auflager:a]. Each band rests on at least two [Auflager:pl]; "
            "[Träger:a] or [Wand:a] along it replaces it. A band rests on the [Träger:pl] it "
            "crosses, and a band at the [Rand:sg] rests on one over [Stütze:pl] (by default; the "
            "[Norm:sg] allows any distribution that is in [Gleichgewicht:sg], SIA 262:2025, "
            "4.1.4.2.2)."),
    (
        "Ein Träger oder Stützenbereich trägt einen Streifen nicht in einem Punkt: seine "
        "Lagerkraft R drückt gleichmässig über die Breite l, die beide teilen. Beim Träger wird "
        "diese Pressung zu seiner Last."):
        (
            "[Träger:A] or [Stütze:sg] region does not carry a strip at a point: its "
            "[Auflagerkraft:sg] R presses uniformly over the width l that both share. For "
            "[Träger:a], this pressure becomes its [Last:sg]."),
    (
        "Längs eines Linienlagers gibt jeder Durchlaufträger seine Kraft gleichmässig über das "
        "Stück ab, über das er geht; wo zwei dasselbe Stück tragen, zählen beide."):
        (
            "Along a line [Auflager:sg], each [Durchlaufträger:sg] passes its force on uniformly "
            "over the piece it runs across; where two carry the same piece, both count."),
    "Schnittkräfte der Platte, je Meter": "[Schnittgrösse:Pl] of the [Platte:sg], per metre",
    "Vom Streifen zur Platte: je Meter, in den Achsen x und y":
        "From strip to [Platte:sg]: per metre, in the [Achse:pl] x and y",
    (
        "w ist die Durchbiegung, nach unten positiv; m_x > 0 zieht unten. Im Dreieck DKT ändern "
        "sich die Neigungen von w quadratisch, die Krümmungen und Momente also linear. An jedem "
        "Knoten gilt das Mittel der Dreiecke um ihn, nach ihrer Fläche – ausser über ein Lager, "
        "einen Träger, eine Linienlast oder die Fuge zweier verschieden steifer Platten hinweg: "
        "dort behält jede Seite ihren Wert (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "w is the [Durchbiegung:sg], positive downwards; m_x > 0 pulls at the bottom. In the "
            "DKT triangle the gradients of w vary quadratically, so the [Krümmung:pl] and "
            "[Moment:pl] vary linearly. At each [Knoten:sg] the mean of the triangles around it "
            "applies, weighted by their area – except across [Auflager:a], [Träger:a], "
            "[Linienlast:a] or the joint between two [Platte:pl] of different [Steifigkeit:sg]: "
            "there each side keeps its value (by default, not looked up)."),
}
