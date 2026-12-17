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
    "Auf {n} Streifen liegt Last, aber sie liegen auf keiner Platte.":
        "[Last:Un] agit sur {n} bandes, mais elles ne reposent sur [Platte:aucun].",
    "Auf «{name}» liegt Last, aber er liegt auf keiner Platte.":
        "[Last:Un] agit sur « {name} », mais elle ne repose sur [Platte:aucun].",
    "Aufteilung fest: {eins} % der Last in Richtung 1, {zwei} % in Richtung 2.":
        (
            "Répartition fixe : {eins} % [Last:du] dans la direction 1, {zwei} % dans la direction"
            " 2."),
    (
        "Automatisch, nach Folie 31 verallgemeinert: je Zelle zweier Feldstreifen trägt die "
        "Richtung, die Lager hat; trägt keine, fällt die Last dort aus. Tragen beide, geht die "
        "Last zum nahen Rand, wenn sie näher als ein Viertel der kürzeren Spannweite an einem "
        "Lager liegt, nahe zweier Ränder je zur Hälfte. Sonst geht sie mehr in die kürzere "
        "Spannweite: bei gleichen je zur Hälfte, ab dem Verhältnis {ganz_ab} ganz, dazwischen "
        "geradlinig. Ein Kragarm zählt doppelt (nach Vorgabe; die Norm lässt jede Aufteilung zu, "
        "die im Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2)."):
        (
            "Automatique, d’après la diapositive 31 généralisée : dans chaque cellule de deux "
            "bandes de [Feld:sg], la direction qui a des [Auflager:pl] porte ; si aucune ne porte,"
            " [Last:le] y est perdue. Si les deux portent, [Last:le] va vers [Rand:le] proche "
            "lorsqu’elle se trouve à moins d’un quart de [Spannweite:le] la plus courte d’un "
            "[Auflager:sg], et pour moitié vers chacun lorsqu’elle est proche de deux [Rand:pl]. "
            "Sinon, elle va davantage dans [Spannweite:le] la plus courte : pour moitié dans "
            "chacune si elles sont égales, entièrement à partir du ratio {ganz_ab}, linéairement "
            "entre les deux. [Kragarm:Un] compte double (par défaut ; [Norm:le] admet toute "
            "répartition en [Gleichgewicht:sg], SIA 262:2025, 4.1.4.2.2)."),
    "Band": "Bande renforcée",
    "Band {art}": "Bande renforcée {art}",
    "Bänder, von der Rechnung gelegt": "Bandes renforcées, placées par [Berechnung:le]",
    "Das Eigengewicht je m² ist ρ · g · h, mit der Dichte des Stahlbetons und g = 10 m/s².":
        (
            "[Eigengewicht:Le] par m² vaut ρ · g · h, avec la masse volumique [Stahlbeton:du] et g"
            " = 10 m/s²."),
    (
        "Das Gefälle der gemittelten Momente je Dreieck gibt die Querkräfte, an den Knoten ebenso "
        "gemittelt. An einem Rand, einem Lager und einer Stütze sind sie mit einem groben Netz "
        "ungenauer als im Feld."):
        (
            "Le gradient des [Moment:pl] moyennés par triangle donne [Querkraft:les], moyennés de "
            "même [Knoten:aux]. À [Rand:un], à [Auflager:un] et à [Stütze:un], ils sont moins "
            "précis avec un maillage grossier qu’en [Feld:sg]."),
    (
        "Das Netz hat {knoten} Knoten und {dreiecke} Dreiecke, ihre Seiten höchstens {weite} m "
        "lang. Es folgt den Rändern der Platten, den Linienlagern, den Trägern und den "
        "Linienlasten; jede Stütze ist einer seiner Knoten."):
        (
            "Le maillage a {knoten} [Knoten:pl] et {dreiecke} triangles, dont les côtés mesurent "
            "au plus {weite} m. Il suit [Rand:les] [Platte:des], [Auflager:les] linéaires, "
            "[Träger:les] et [Linienlast:les] ; chaque [Stütze:sg] est l’un de ses [Knoten:pl]."),
    (
        "Der Balken ist so steif wie das Rechteck b × (h + h_T) ohne den Teil, den die Platte "
        "schon trägt. M und V des Trägers sind die des Balkens und die der Platte über seine "
        "Breite: b mal das Mittel von m_t und v_t quer zu ihm, in seiner Richtung (nach Vorgabe, "
        "nicht nachgeschlagen). Die Querkraft des Balkens ist je Stück zwischen zwei Knoten fest; "
        "an einem Lager ist sie aus den zwei Stücken daneben linear bis zu ihm verlängert."):
        (
            "[Balken:Le] est aussi rigide que le rectangle b × (h + h_T) sans la partie que "
            "[Platte:le] porte déjà. M et V [Träger:du] sont ceux [Balken:du] et ceux [Platte:du] "
            "sur sa largeur : b fois la moyenne de m_t et v_t transversalement à elle, dans sa "
            "direction (par défaut, non vérifié). [Querkraft:Le] [Balken:du] est constant par "
            "tronçon entre deux [Knoten:pl] ; à un [Auflager:sg], il est prolongé linéairement "
            "jusqu’à lui à partir des deux tronçons voisins."),
    "Der Streifen «{name}» trägt nicht – {warum}": "La bande « {name} » ne porte pas – {warum}",
    (
        "Die Bänder legt die Rechnung selbst, weil sie automatisch aufteilt: durch jede Stütze in "
        "den Richtungen der Platte, von Lager zu Lager, und innen an jedem offenen Rand – einem "
        "freien Rand, einem Lochrand, einer Fuge zu einer Platte mit anderen Richtungen –, wo die "
        "Streifen quer dazu schon ein Lager haben. Jedes Band liegt auf mindestens zwei Lagern; "
        "ein Träger oder eine Wand längs ersetzt es. Ein Band liegt auf den Trägern, die es "
        "kreuzt, und ein Band am Rand auf einem über Stützen (nach Vorgabe; die Norm lässt jede "
        "Aufteilung zu, die im Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2)."):
        (
            "[Berechnung:Le] place lui-même les bandes renforcées, parce qu’il répartit "
            "automatiquement : à travers chaque [Stütze:sg] dans les directions [Platte:du], "
            "d’[Auflager:sg] en [Auflager:sg], et à l’intérieur le long de chaque [Rand:sg] ouvert"
            " – [Rand:un] libre, [Rand:un] de trémie, un joint avec [Platte:un] aux directions "
            "différentes –, là où les bandes transversales ont déjà [Auflager:un]. Chaque bande "
            "renforcée repose sur au moins deux [Auflager:pl] ; [Träger:un] ou [Wand:un] "
            "longitudinale la remplace. Une bande renforcée repose sur [Träger:les] qu’elle "
            "croise, et une bande renforcée [Rand:au] sur une bande passant sur [Stütze:des] (par "
            "défaut ; [Norm:le] admet toute répartition en [Gleichgewicht:sg], SIA 262:2025, "
            "4.1.4.2.2)."),
    "Die Last": "[Last:Le]",
    "Die Linienlast": "[Linienlast:Le]",
    "Die Momente der Platte aus ihrer Krümmung, nach Kirchhoff":
        "[Moment:Les] [Platte:du] à partir de sa [Krümmung:sg], selon Kirchhoff",
    (
        "Die Platte {platten} trägt schief zu x und y: ihre Streifen geben Drillmomente m_xy, bei "
        "45° halb so gross wie das Moment des Streifens. Die linearisierte Fliessbedingung gilt "
        "nur näherungsweise und nur, solange die Drillmomente mässig bleiben (SIA 262:2025, "
        "4.3.2.6); wo die Hauptmomente deutlich schräg zur Bewehrung in x und y stehen, gehört das"
        " eigens in die Bemessung (4.3.2.5)."):
        (
            "[Platte:Le] {platten} porte obliquement à x et y : ses bandes donnent des "
            "[Torsionsmoment:pl] m_xy, à 45° égaux à la moitié [Moment:du] de la bande. La "
            "condition d’écoulement linéarisée ne vaut qu’approximativement et seulement tant que "
            "[Torsionsmoment:les] restent modérés (SIA 262:2025, 4.3.2.6) ; là où les [Moment:pl] "
            "principaux sont nettement inclinés sur [Bewehrung:le] en x et y, cela doit être "
            "traité à part [Bemessung:au] (4.3.2.5)."),
    (
        "Die Platten {platten} tragen schief zu x und y: ihre Streifen geben Drillmomente m_xy, "
        "bei 45° halb so gross wie das Moment des Streifens. Die linearisierte Fliessbedingung "
        "gilt nur näherungsweise und nur, solange die Drillmomente mässig bleiben (SIA 262:2025, "
        "4.3.2.6); wo die Hauptmomente deutlich schräg zur Bewehrung in x und y stehen, gehört das"
        " eigens in die Bemessung (4.3.2.5)."):
        (
            "[Platte:Les] {platten} portent obliquement à x et y : leurs bandes donnent des "
            "[Torsionsmoment:pl] m_xy, à 45° égaux à la moitié [Moment:du] de la bande. La "
            "condition d’écoulement linéarisée ne vaut qu’approximativement et seulement tant que "
            "[Torsionsmoment:les] restent modérés (SIA 262:2025, 4.3.2.6) ; là où les [Moment:pl] "
            "principaux sont nettement inclinés sur [Bewehrung:le] en x et y, cela doit être "
            "traité à part [Bemessung:au] (4.3.2.5)."),
    "Die Platte «{name}» ist nicht genug gehalten – sie könnte sich frei bewegen.":
        (
            "[Platte:Le] « {name} » n’est pas suffisamment retenue – elle pourrait se déplacer "
            "librement."),
    "Die Platten {namen} sind nicht genug gehalten – sie könnten sich frei bewegen.":
        (
            "[Platte:Les] {namen} ne sont pas suffisamment retenues – elles pourraient se déplacer"
            " librement."),
    (
        "Die Platten tragen in verschiedenen Richtungen: {richtungen}. Die Aufteilung gilt je "
        "Platte in ihren zwei Richtungen."):
        (
            "[Platte:Les] portent dans des directions différentes : {richtungen}. La répartition "
            "s’applique à chaque [Platte:sg] dans ses deux directions."),
    "Die Querkräfte aus dem Gefälle der Momente":
        "[Querkraft:Les] à partir du gradient des [Moment:pl]",
    (
        "Die Richtungen der Platte {platten} wählt die Rechnung selbst, entlang der Ränder: "
        "Richtung 1 läuft parallel zu den meisten Metern Rand – ein Rand quer dazu zählt mit, denn"
        " Richtung 2 steht rechtwinklig darauf. Platten, die aneinanderstossen, bekommen dieselben"
        " Richtungen, damit die Streifen über die Fuge laufen (nach Vorgabe; die Norm lässt jede "
        "Aufteilung zu, die im Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2)."):
        (
            "[Berechnung:Le] choisit lui-même les directions [Platte:du] {platten}, le long "
            "[Rand:des] : la direction 1 est parallèle au plus grand nombre de mètres de [Rand:sg]"
            " – [Rand:un] transversal compte aussi, car la direction 2 lui est perpendiculaire. "
            "[Platte:Les] contiguës reçoivent les mêmes directions, afin que les bandes passent "
            "par-dessus le joint (par défaut ; [Norm:le] admet toute répartition en "
            "[Gleichgewicht:sg], SIA 262:2025, 4.1.4.2.2)."),
    (
        "Die Richtungen der Platten {platten} wählt die Rechnung selbst, entlang der Ränder: "
        "Richtung 1 läuft parallel zu den meisten Metern Rand – ein Rand quer dazu zählt mit, denn"
        " Richtung 2 steht rechtwinklig darauf. Platten, die aneinanderstossen, bekommen dieselben"
        " Richtungen, damit die Streifen über die Fuge laufen (nach Vorgabe; die Norm lässt jede "
        "Aufteilung zu, die im Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2)."):
        (
            "[Berechnung:Le] choisit lui-même les directions [Platte:des] {platten}, le long "
            "[Rand:des] : la direction 1 est parallèle au plus grand nombre de mètres de [Rand:sg]"
            " – [Rand:un] transversal compte aussi, car la direction 2 lui est perpendiculaire. "
            "[Platte:Les] contiguës reçoivent les mêmes directions, afin que les bandes passent "
            "par-dessus le joint (par défaut ; [Norm:le] admet toute répartition en "
            "[Gleichgewicht:sg], SIA 262:2025, 4.1.4.2.2)."),
    "Durchlaufträger, je Meter ihrer Breite": "[Durchlaufträger:Pl], par mètre de leur largeur",
    (
        "Ebenso m_max, das Moment, das ein eingespanntes Lager hält, mit dem Vorzeichen der "
        "Platte: negativ, wo es oben zieht. Liegt Platte zu beiden Seiten, hält es nur den "
        "Unterschied ihrer Momente; dann gilt das Vorzeichen der Seite, die stärker zieht."):
        (
            "De même m_max, [Moment:le] que retient un [Auflager:sg] encastré, avec le signe de "
            "[Platte:le] : négatif là où il tend le haut. S’il y a [Platte:un] des deux côtés, il "
            "ne retient que la différence de leurs [Moment:pl] ; c’est alors le signe du côté qui "
            "tend le plus qui vaut."),
    "Ein Flächenlager drückt gleichmässig über seine Breite l":
        "[Auflager:Un] surfacique presse uniformément sur sa largeur l",
    (
        "Ein Streifen der Breite b in der Richtung φ gegen x trägt mit M und V; je Meter sind das "
        "m und v. An einer Stelle zählen alle Streifen über ihr: je Richtung ein Feldstreifen und "
        "jeder Träger, in dessen Fläche sie liegt."):
        (
            "Une bande de largeur b dans la direction φ mesurée depuis x porte avec M et V ; par "
            "mètre, ce sont m et v. En un point comptent toutes les bandes qui le recouvrent : une"
            " bande de [Feld:sg] par direction et chaque [Träger:sg] dont la surface le contient."),
    (
        "Ein Träger oder Stützenbereich trägt einen Streifen nicht in einem Punkt: seine "
        "Lagerkraft R drückt gleichmässig über die Breite l, die beide teilen. Beim Träger wird "
        "diese Pressung zu seiner Last."):
        (
            "[Träger:Un] ou une zone [Stütze:de] ne porte pas une bande en un point : sa "
            "[Auflagerkraft:sg] R presse uniformément sur la largeur l que les deux partagent. "
            "Pour [Träger:un], cette pression devient sa [Last:sg]."),
    "Ein Träger: Balken in der Mittelebene und Platte über seine Breite b":
        "[Träger:Un] : [Balken:sg] dans le plan moyen et [Platte:sg] sur sa largeur b",
    "Eine Stütze hält die Platte in ihrer Mitte, als Punkt; ihr Querschnitt zählt dabei nicht.":
        (
            "[Stütze:Un] retient [Platte:le] en son centre, comme un point ; sa [Querschnitt:sg] "
            "n’intervient pas."),
    "Erdbeschleunigung für das Eigengewicht (nach Vorgabe des Benutzers)":
        "Accélération de la pesanteur pour [Eigengewicht:le] (selon l’utilisateur)",
    "Erforderliche Biegewiderstände": "[Biegewiderstand:Pl] requises",
    "Erforderliche Biegewiderstände, linearisierte Fliessbedingung":
        "[Biegewiderstand:Pl] requises, condition d’écoulement linéarisée",
    "Erforderliche Biegewiderstände, ohne Lastverteilelemente":
        "[Biegewiderstand:Pl] requises, sans éléments de répartition [Last:des]",
    "Es fallen aus: {kraefte}.": "Sont perdus : {kraefte}.",
    "FEM der Decke": "FEM [Decke:du]",
    (
        "FEM: die ganze Platte linear elastisch und ungerissen, mit E_cm und ν_c ihres Betons (SIA"
        " 262:2025, 4.1.4.1.1 und 4.1.4.1.3; ν_c nach 3.1.2.3.5), als dünne Platte nach Kirchhoff "
        "aus Dreiecken DKT (Batoz, Bathe und Ho 1980). Die Lager halten, wie sie gezeichnet sind: "
        "ein Linienlager die Höhe und, eingespannt, die Drehung quer zu ihm; eine Stütze nur ihren"
        " Punkt. Ein Träger mit Höhe ist ein Balken in der Mittelebene der Platte, ohne "
        "Torsionssteifigkeit; ohne Höhe trägt an seiner Stelle nur die Platte. Umgelagert wird "
        "nichts."):
        (
            "FEM : [Platte:le] entière linéaire élastique et non fissurée, avec E_cm et ν_c de son"
            " [Beton:sg] (SIA 262:2025, 4.1.4.1.1 et 4.1.4.1.3 ; ν_c selon 3.1.2.3.5), comme "
            "[Platte:sg] mince de Kirchhoff en triangles DKT (Batoz, Bathe et Ho 1980). "
            "[Auflager:Les] retiennent ce qui est dessiné : un [Auflager:sg] linéaire "
            "[Verschiebung:le] vertical et, s’il est encastré, aussi [Verdrehung:le] "
            "transversalement à lui ; [Stütze:un] seulement son point. [Träger:Un] avec une "
            "hauteur est [Balken:un] dans le plan moyen [Platte:du], sans [Steifigkeit:sg] de "
            "[Torsion:sg] ; sans hauteur, seule [Platte:le] porte à sa place. Rien n’est "
            "redistribué."),
    "Fern der Lager, in die kürzere Spannweite":
        "Loin [Auflager:des], dans [Spannweite:le] la plus courte",
    (
        "Gerechnet wird von unten nach oben: zuerst die Feldstreifen, dann die Bänder und die "
        "Träger, die tiefere Stufe zuerst: {reihe}. Was ein Durchlaufträger an Lagerkraft abgibt, "
        "ist die Last dessen, auf dem er liegt."):
        (
            "On procède de bas en haut : d’abord les bandes de [Feld:sg], puis les bandes "
            "renforcées et [Träger:les], le niveau inférieur d’abord : {reihe}. Ce "
            "qu’[Durchlaufträger:un] transmet comme [Auflagerkraft:sg] est la [Last:sg] de celle "
            "sur laquelle elle repose."),
    (
        "Gerechnet wird von unten nach oben: zuerst die Feldstreifen, dann die Bänder, die tiefere"
        " Stufe zuerst: {reihe}. Was ein Durchlaufträger an Lagerkraft abgibt, ist die Last "
        "dessen, auf dem er liegt."):
        (
            "On procède de bas en haut : d’abord les bandes de [Feld:sg], puis les bandes "
            "renforcées, le niveau inférieur d’abord : {reihe}. Ce qu’[Durchlaufträger:un] "
            "transmet comme [Auflagerkraft:sg] est la [Last:sg] de celle sur laquelle elle repose."),
    (
        "Gerechnet wird von unten nach oben: zuerst die Feldstreifen, dann die Träger, die tiefere"
        " Stufe zuerst: {reihe}. Was ein Durchlaufträger an Lagerkraft abgibt, ist die Last "
        "dessen, auf dem er liegt."):
        (
            "On procède de bas en haut : d’abord les bandes de [Feld:sg], puis [Träger:les], le "
            "niveau inférieur d’abord : {reihe}. Ce qu’[Durchlaufträger:un] transmet comme "
            "[Auflagerkraft:sg] est la [Last:sg] de celle sur laquelle elle repose."),
    (
        "Gesucht am Schwerpunkt jeder Zelle der Bilder und an den Stellen, an denen ein "
        "Durchlaufträger springt oder Querkraft oder Last null werden."):
        (
            "Recherché [Schwerpunkt:au] de chaque cellule des graphiques et aux points où "
            "[Durchlaufträger:un] présente un saut ou bien où [Querkraft:le] ou [Last:le] "
            "s’annule."),
    (
        "Gesucht an jedem Knoten des Netzes: über ein Dreieck ist jede Grösse linear, das Grösste "
        "liegt also an einer Ecke."):
        (
            "Recherché à chaque [Knoten:sg] du maillage : sur un triangle, chaque grandeur est "
            "linéaire, la plus grande se trouve donc à [Ecke:un]."),
    "In allen Fällen": "Dans tous les cas",
    (
        "Je Richtung sind die Streifen höchstens {breite} m breit; geteilt wird an jeder Ecke "
        "einer Platte, jedem Rand eines Trägers und Stützenbereichs und jedem Ende eines "
        "Linienlagers."):
        (
            "Dans chaque direction, les bandes ont au plus {breite} m de large ; elles sont "
            "divisées à chaque [Ecke:sg] d’une [Platte:sg], à chaque [Rand:sg] d’une [Träger:sg] "
            "et d’une zone [Stütze:de] et à chaque extrémité d’un [Auflager:sg] linéaire."),
    "Kombination «{name}»": "Combinaison « {name} »",
    "Kombination «{name}»: keine Beiwerte – sie ist leer.":
        "Combinaison « {name} » : aucun coefficient – elle est vide.",
    "Kombination «{name}»: {summe}": "Combinaison « {name} » : {summe}",
    "Lager [kN/m]": "[Auflager:Pl] [kN/m]",
    "Last und Lagerkräfte je Fall": "[Last:Sg] et [Auflagerkraft:pl] par cas",
    "Lasten, nach unten positiv": "[Last:Pl], positives vers le bas",
    "Lastverteilelemente: was der Bereich zusätzlich braucht":
        "Éléments de répartition [Last:des] : ce dont la zone a besoin en plus",
    (
        "Längs eines Linienlagers gehört zu jedem Knoten das Stück bis zur Mitte der Kanten "
        "daneben; was er trägt, verteilt sich gleichmässig darüber, ausgeglichen mit seinen "
        "Nachbarn mitten im Lager. An den Enden, an einer Ecke und wo ein anderes Lager anstösst, "
        "greift die Kraft im Punkt an."):
        (
            "Le long d’un [Auflager:sg] linéaire, à chaque [Knoten:sg] appartient le tronçon "
            "jusqu’au milieu des [Kante:pl] voisines ; ce qu’il porte se répartit uniformément "
            "dessus, équilibré avec ses voisins au milieu [Auflager:du]. Aux extrémités, à "
            "[Ecke:un] et là où aboutit un autre [Auflager:sg], la force agit ponctuellement."),
    (
        "Längs eines Linienlagers gibt jeder Durchlaufträger seine Kraft gleichmässig über das "
        "Stück ab, über das er geht; wo zwei dasselbe Stück tragen, zählen beide."):
        (
            "Le long d’un [Auflager:sg] linéaire, chaque [Durchlaufträger:sg] transmet sa force "
            "uniformément sur le tronçon qu’elle franchit ; là où deux portent le même tronçon, "
            "les deux comptent."),
    "Momente positiv mit Zug unten.": "[Moment:Pl] positifs avec traction en bas.",
    "Namen": "Noms",
    "Nichts trägt in diesem Fall.": "Rien ne porte dans ce cas.",
    "Ohne Last.": "Sans [Last:sg].",
    "Ohne Last: {namen}.": "Sans [Last:sg] : {namen}.",
    "Ort": "Emplacement",
    (
        "Q ist die Last auf dem Durchlaufträger, mit dem, was tiefere Durchlaufträger in ihn "
        "geben. s misst längs der Richtung φ des Durchlaufträgers, s = x · cos φ + y · sin φ: in x"
        " ist s = x, in y ist s = y. Nebeneinander liegende Durchlaufträger, die dasselbe tragen, "
        "stehen in einer Zeile."):
        (
            "Q est [Last:le] sur [Durchlaufträger:le], avec ce que lui transmettent "
            "[Durchlaufträger:les] inférieures. s se mesure le long de la direction φ "
            "[Durchlaufträger:du], s = x · cos φ + y · sin φ : en x, s = x, en y, s = y. "
            "[Durchlaufträger:Les] voisines qui portent la même chose figurent sur une seule "
            "ligne."),
    "Schnittkräfte der Platte, je Meter": "Efforts internes [Platte:du], par mètre",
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
            "[Verfahren:Sg] des bandes (Stahlbeton II, 7.2 Platten, diapositives 27 à 39) : chaque"
            " [Last:sg] va [Auflager:aux] dans des bandes de deux directions ; les bandes "
            "elles-mêmes portent sans [Torsionsmoment:sg]. C’est une solution d’[Gleichgewicht:sg]"
            " selon [Verfahren:le] statique et donc une borne inférieure de la [Last:sg] ultime "
            "(SIA 262:2025, 4.1.4.2.2) – pour [Tragsicherheit:le] (4.1.4.2.1), et seulement si "
            "[Verformungsvermögen:le] est assurée (4.1.4.2.4). Les bandes hyperstatiques sont "
            "résolues élastiquement, avec E_cm · h³/12 par mètre de [Platte:le] non fissurée "
            "(4.1.4.1.3) ; [Träger:un] porte comme [Auflager:sg] surfacique avec une pression "
            "uniforme sur sa largeur (diapositive 33)."),
    "Stufe {stufe:g}": "Niveau {stufe:g}",
    "Träger, über ihre ganze Breite": "[Träger:Pl], sur toute leur largeur",
    "Was ein Lastverteilelement l_x × l_y zusätzlich braucht":
        "Ce dont un élément de répartition [Last:des] l_x × l_y a besoin en plus",
    "Zonen – sie gehen der Aufteilung vor": "Zones – elles priment sur la répartition",
    "auf den Durchlaufträgern": "sur [Durchlaufträger:les]",
    "auf den Platten": "sur [Platte:les]",
    "bis": "à",
    "von": "de",
    "die Zone {name}": "la zone {name}",
    "die feste Aufteilung": "la répartition fixe",
    "die ganze Platte": "toute [Platte:le]",
    "er liegt auf nichts.": "elle ne repose sur rien.",
    "er liegt nur auf «{lager}», und nichts hält seine Drehung.":
        "elle ne repose que sur « {lager} », et rien ne retient sa [Verdrehung:sg].",
    "erforderlich": "requis",
    "hält sie nichts in der Höhe": "rien ne la retient verticalement",
    "in Richtung 1": "dans la direction 1",
    "in Richtung 2": "dans la direction 2",
    "in der Platte": "dans [Platte:le]",
    "in {richtungen} {warum}": "en {richtungen}, {warum}",
    "jede Platte": "chaque [Platte:sg]",
    "kleinst": "minimum",
    "liegt sie auf nichts": "elle ne repose sur rien",
    "liegt sie nur auf «{lager}», und nichts hält ihre Drehung":
        "elle ne repose que sur « {lager} », et rien ne retient sa [Verdrehung:sg]",
    "nichts hält ihn in der Höhe.": "rien ne la retient verticalement.",
    "nichts hält sie in der Höhe.": "rien ne les retient verticalement.",
    "oben, in x": "en haut, en x",
    "oben, in y": "en haut, en y",
    "unten, in x": "en bas, en x",
    "unten, in y": "en bas, en y",
    "r_max ist der Wert mit dem grössten Betrag.":
        "r_max est la valeur la plus grande en valeur absolue.",
    "sie liegen auf nichts.": "elles ne reposent sur rien.",
    "sie liegen nur auf «{lager}», und nichts hält ihre Drehung.":
        "elles ne reposent que sur « {lager} », et rien ne retient leur [Verdrehung:sg].",
    (
        "u misst längs des Trägers ab seinem Anfang. V ist die Querkraft mit dem grössten Betrag, "
        "positiv, wo das Moment längs u wächst."):
        (
            "u se mesure le long [Träger:du] depuis son début. V est [Querkraft:le] la plus grande"
            " en valeur absolue, positif là où [Moment:le] croît le long de u."),
    (
        "w ist die Durchbiegung, nach unten positiv; m_x > 0 zieht unten. Im Dreieck DKT ändern "
        "sich die Neigungen von w quadratisch, die Krümmungen und Momente also linear. An jedem "
        "Knoten gilt das Mittel der Dreiecke um ihn, nach ihrer Fläche – ausser über ein Lager, "
        "einen Träger, eine Linienlast oder die Fuge zweier verschieden steifer Platten hinweg: "
        "dort behält jede Seite ihren Wert (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "w est [Durchbiegung:le], positive vers le bas ; m_x > 0 tend le bas. Dans le triangle"
            " DKT, les pentes de w varient quadratiquement, [Krümmung:les] et [Moment:les] donc "
            "linéairement. À chaque [Knoten:sg] vaut la moyenne des triangles qui l’entourent, "
            "pondérée par leur aire – sauf à travers [Auflager:un], [Träger:un], [Linienlast:un] "
            "ou le joint entre deux [Platte:pl] de [Steifigkeit:pl] différentes : là, chaque côté "
            "garde sa valeur (par défaut, non vérifié)."),
    "wo": "où",
    "{beiwert:g} · «{name}»": "{beiwert:g} · « {name} »",
    "{kraft} kN fallen aus.": "{kraft} kN sont perdus.",
    "{name} ({stufe})": "{name} ({stufe})",
    "{n} Streifen tragen nicht – {warum}": "{n} bandes ne portent pas – {warum}",
    "{ort}, verteilt über {lx} × {ly} m": "{ort}, réparti sur {lx} × {ly} m",
    "«{name}» {kraft} kN": "« {name} » {kraft} kN",
    (
        "Über einer Stütze nehmen die Streifen die Stützenkraft Q als gleichmässige Pressung im "
        "Stützenbereich ab; damit sie als Punkt hineinpasst, braucht der Bereich die Widerstände "
        "oben. Unter einer Einzellast Q tauschen oben und unten."):
        (
            "Au-dessus d’une [Stütze:sg], les bandes reprennent la force de [Stütze:sg] Q comme "
            "pression uniforme dans la zone [Stütze:de] ; pour qu’elle y entre comme un point, la "
            "zone a besoin des [Widerstand:pl] en haut. Sous [Einzellast:un] Q, le haut et le bas "
            "s’échangent."),
    "Vom Streifen zur Platte: je Meter, in den Achsen x und y":
        "De la bande à [Platte:le] : par mètre, dans [Achse:les] x et y",
}
