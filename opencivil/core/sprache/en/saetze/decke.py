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
    "{wer} auf keiner Platte.": "{wer} on no [Platte:sg].",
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
}
