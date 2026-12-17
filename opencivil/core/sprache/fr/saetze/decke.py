# Die Sätze aus opencivil/decke/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "am Rand": "[Rand:au]",
    "Das Linienlager «{l.name}» liegt neben den Platten – es trägt nichts.":
        "[Auflager:Le] linéaire « {l.name} » se trouve hors [Platte:des] – il ne porte rien.",
    "Das Linienlager «{w.name}» hat keine Länge.":
        "[Auflager:Le] linéaire « {w.name} » n’a pas de longueur.",
    "Das Linienlager «{w.name}» hält weder Höhe noch Drehung – es trägt nichts.":
        (
            "[Auflager:Le] linéaire « {w.name} » ne retient ni [Verschiebung:le] vertical ni "
            "[Verdrehung:le] – il ne porte rien."),
    "Das Netz folgt {fehlend} Stücken einer Linie nicht genau – eine Ecke ist zu spitz.":
        (
            "Le maillage ne suit pas exactement {fehlend} morceaux d’une ligne – [Ecke:un] est "
            "trop aigu."),
    (
        "Das gäbe {len_feld} Streifen – mehr als {STREIFEN_HOECHSTENS}. Bitte die Streifenbreite "
        "grösser wählen."):
        (
            "Cela donnerait {len_feld} bandes – plus de {STREIFEN_HOECHSTENS}. Veuillez choisir "
            "une largeur de bande plus grande."),
    "Der Beton der Platte «{p.name}» braucht einen Elastizitätsmodul.":
        "[Beton:Le] [Platte:du] « {p.name} » requiert [Elastizitätsmodul:un].",
    "Der Durchlaufträger steht nicht im Gleichgewicht: am Ende V = {V:.6g} N, M = {M:.6g} Nm.":
        (
            "[Durchlaufträger:Le] n’est pas en [Gleichgewicht:sg] : à l’extrémité, V = {V:.6g} N, "
            "M = {M:.6g} Nm."),
    "Der Rand der Platte «{p.name}» schneidet sich selbst.":
        "[Rand:Le] [Platte:du] « {p.name} » se recoupe.",
    "Der Rand der Zone «{z.name}» schneidet sich selbst.":
        "[Rand:Le] de la zone « {z.name} » se recoupe.",
    "Der Träger «{u.name}» hat keine Länge.": "[Träger:Le] « {u.name} » n’a pas de longueur.",
    "Der Träger «{u.name}» heisst wie ein Feldstreifen – bitte umbenennen.":
        (
            "[Träger:Le] « {u.name} » porte le même nom qu’une bande de [Feld:sg] – veuillez la "
            "renommer."),
    "Der Träger «{u.name}» liegt auf keiner Platte.":
        "[Träger:Le] « {u.name} » ne repose sur [Platte:aucun].",
    "Die Einzellast «{last.name}» braucht eine Verteilfläche.":
        "[Einzellast:Le] « {last.name} » requiert une surface de répartition.",
    "Die Flächenlast «{last.name}» hat keine Fläche.":
        "[Flächenlast:Le] « {last.name} » n’a pas de surface.",
    "Die Last «{last.name}» liegt auf der Platte «{last.platte}», die es nicht gibt.":
        "[Last:Le] « {last.name} » repose sur [Platte:le] « {last.platte} », qui n’existe pas.",
    (
        "Die Last «{name}» liegt zum Teil neben den Platten: {kn_abs_gesamt_getragen} kN trägt "
        "niemand."):
        (
            "[Last:Le] « {name} » se trouve en partie hors [Platte:des] : {kn_abs_gesamt_getragen}"
            " kN ne sont repris par rien."),
    (
        "Die Linienlast «{last.name}» liegt zum Teil neben den Platten: {kn_abs_gesamt_getragen} "
        "kN trägt niemand."):
        (
            "[Linienlast:Le] « {last.name} » se trouve en partie hors [Platte:des] : "
            "{kn_abs_gesamt_getragen} kN ne sont repris par rien."),
    "Die Platte linear elastisch und ungerissen, mit finiten Elementen – auch die Durchbiegung":
        (
            "[Platte:Le] élastique linéaire et non fissurée, par éléments finis – y compris "
            "[Durchbiegung:le]"),
    "Die Platte «{p.name}» hat keine Fläche.": "[Platte:Le] « {p.name} » n’a pas de surface.",
    "Die Platten «{a}» und «{b}» überlappen sich.":
        "[Platte:Les] « {a} » et « {b} » se chevauchent.",
    (
        "Die Probe geht nicht auf: die Lager tragen {self_lagerkraft:.6g} kN, {worauf} liegen "
        "{self_summe_self_daneben:.6g} kN."):
        (
            "Le contrôle ne boucle pas : [Auflager:les] reprennent {self_lagerkraft:.6g} kN, alors"
            " que {self_summe_self_daneben:.6g} kN reposent {worauf}."),
    "Die Stütze «{s.name}» steht neben den Platten – sie trägt nichts.":
        "[Stütze:Le] « {s.name} » se trouve hors [Platte:des] – elle ne porte rien.",
    "Die Träger «{a.name}» und «{b.name}» liegen parallel übereinander.":
        "[Träger:Les] « {a.name} » et « {b.name} » sont superposées parallèlement.",
    "Die Zone «{namen[0]}» zählt": "La zone « {namen[0]} » compte",
    "Die Zonen {namen} zählen": "Les zones {namen} comptent",
    "Die Zonen «{a}» und «{b}» überlappen sich.": "Les zones « {a} » et « {b} » se chevauchent.",
    "Eigengewicht {p.name}": "[Eigengewicht:Sg] {p.name}",
    "Eigengewicht {u.name}": "[Eigengewicht:Sg] {u.name}",
    (
        "Eine Stütze hält als Punkt: über ihr wachsen die Momente mit feinerem Netz ohne Grenze, "
        "und ihre Werte dort hängen von der Netzweite ab."):
        (
            "[Stütze:Un] retient [Platte:le] en un seul point : au-dessus d’elle, [Moment:les] "
            "croissent sans limite quand le maillage s’affine, et leurs valeurs à cet endroit "
            "dépendent de la taille des mailles."),
    "Jede Last in Streifen zweier Richtungen, für die Tragsicherheit":
        "Chaque [Last:sg] dans des bandes de deux directions, pour [Tragsicherheit:le]",
    (
        "Mit der Netzweite {decke.netzweite:g} m hätte das Netz etwa {zahl} Knoten – mehr als "
        "{KNOTEN_HOECHSTENS}. Bitte die Netzweite mindestens {_weite_fuer_decke:g} m wählen."):
        (
            "Avec une taille de maille de {decke.netzweite:g} m, le maillage aurait environ {zahl}"
            " [Knoten:pl] – plus de {KNOTEN_HOECHSTENS}. Veuillez choisir une taille de maille "
            "d’au moins {_weite_fuer_decke:g} m."),
    "Noch keine Platte – mit «Platte» zeichnen.":
        "Pas encore [Platte:de] – dessiner avec « [Platte:Sg] ».",
    (
        "Platte {platte}: auf {fest_a} m² gibt {wer} {fest_anteil} % der Last in {r}, aber {wo} – "
        "dieser Teil fällt aus."):
        (
            "[Platte:Sg] {platte} : sur {fest_a} m², {wer} attribue {fest_anteil} % de [Last:le] à"
            " {r}, mais {wo} – cette part est perdue."),
    (
        "Platte {platte}: auf {fest_a} m² trägt keine Richtung – {wo}. Dort fällt die Last aus; es"
        " fehlt ein Lager oder ein Träger."):
        (
            "[Platte:Sg] {platte} : sur {fest_a} m², aucune direction ne porte – {wo}. [Last:Le] y"
            " est perdue ; il manque [Auflager:un] ou [Träger:un]."),
    "Streifenmethode": "[Verfahren:Sg] des bandes",
    "{was} «{name}» liegt zum Teil neben den Platten: {kn_abs_gesamt_getragen} kN trägt niemand.":
        (
            "{was} « {name} » se trouve en partie hors [Platte:des] : {kn_abs_gesamt_getragen} kN "
            "ne sont repris par rien."),
    "{wer} auf keiner Platte.": "{wer} sur [Platte:aucun].",
    "{wer} nur in der Streifenmethode: die FEM teilt die Last nicht auf.":
        "{wer} uniquement dans [Verfahren:le] des bandes : la FEM ne répartit pas [Last:le].",
    "Überall derselbe Anteil in Richtung 1 – ausser in den Zonen":
        "Partout la même part dans la direction 1 – sauf dans les zones",
    "über Stützen": "sur [Stütze:les]",
    (
        "Je Stelle nach ihren Lagern: zum nahen Rand, sonst mehr in die kürzere Spannweite (Folie "
        "31) – mit Bändern durch die Stützen und an offenen Rändern"):
        (
            "En chaque point selon ses [Auflager:pl] : vers [Rand:le] proche, sinon davantage dans"
            " [Spannweite:le] la plus courte (diapositive 31) – avec des bandes renforcées à "
            "travers [Stütze:les] et [Rand:aux] ouverts"),
    "Decke: {name}": "[Decke:Sg] : {name}",
}
