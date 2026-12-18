# Die Sätze aus web/js/fachwerkmodell*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Angehalten nach Runde {nr}: {was}.": "Arrêté après le tour {nr} : {was}.",
    "Angehalten nach Schritt {nr}: {was}.": "Arrêté après le pas {nr} : {was}.",
    "Anhalten": "Arrêter",
    "Die Suche brach ab: {fehler}": "La recherche s’est interrompue : {fehler}",
    "Ergebnis": "[Ergebnis:Sg]",
    "Erst, wenn das Modell vollständig ist – was fehlt, steht unter der Zeichnung":
        (
            "Seulement quand [Fachwerkmodell:le] est complet – ce qui manque figure sous "
            "[Zeichnung:le]"),
    "Es sucht schon ein anderes Fachwerkmodell":
        "Un autre [Fachwerkmodell:sg] est déjà en recherche",
    "Fachwerk suchen": "Chercher [Fachwerk:un]",
    "Fertig nach {n} {n:Runde|Runden}: kein Fachwerk trägt die Lasten.":
        "Terminé après {n} {n:tour|tours} : [Fachwerk:aucun] ne porte [Last:les].",
    "Fertig nach {n} {n:Schritt|Schritten}: kein Fachwerk trägt die Lasten.":
        "Terminé après {n} {n:pas|pas} : [Fachwerk:aucun] ne porte [Last:les].",
    "Gefunden nach {n} {n:Runde|Runden}: {was}.": "Trouvé après {n} {n:tour|tours} : {was}.",
    "Gefunden nach {n} {n:Schritt|Schritten}: {was}.": "Trouvé après {n} {n:pas|pas} : {was}.",
    (
        "Knoten in einem Raster über der Scheibe, dazu die Punkte der Lager und Lasten und die "
        "Ecken – je zwei Knoten ein möglicher Stab, wenn er ganz im Material liegt"):
        (
            "[Knoten:Pl] sur une grille couvrant [Scheibe:le], plus les points [Auflager:des] et "
            "[Last:des] et [Ecke:les] – chaque paire de [Knoten:pl] forme [Stab:un] possible si "
            "elle se trouve entièrement dans [Material:le]"),
    "Live": "En direct",
    "Modell unfertig": "[Fachwerkmodell:Sg] incomplet",
    "Nach diesem Schritt anhalten – das Fachwerk wird aus der Form gelesen, wie sie ist":
        "Arrêter après ce pas – [Fachwerk:le] est déduit de la forme telle qu’elle est",
    "Nach dieser Runde anhalten – ihr Fachwerk wird übernommen":
        "Arrêter après ce tour – son [Fachwerk:sg] est repris",
    "Noch keine Scheibe.": "Pas encore [Scheibe:de].",
    "Optimierung": "Optimisation",
    "Ort [m]": "Position [m]",
    "Runde 1: Raster und mögliche Stäbe werden gelegt …":
        "Tour 1 : la grille et [Stab:les] possibles sont mis en place …",
    "Runde {nr}: {im_modell} von {moeglich} möglichen Stäben im Modell – {was}.":
        "Tour {nr} : {im_modell} sur {moeglich} [Stab:pl] possibles retenues – {was}.",
    (
        "Runde {nr}: {im_modell} von {moeglich} möglichen Stäben im Modell, {dazu} kommen dazu – "
        "{was}."):
        (
            "Tour {nr} : {im_modell} sur {moeglich} [Stab:pl] possibles retenues, {dazu} "
            "s’ajoutent – {was}."),
    "Schritt 1: das Netz wird gelegt …": "Pas 1 : le maillage est mis en place …",
    "Schritt {nr}: angehalten – das Fachwerk wird aus der Form gelesen …":
        "Pas {nr} : arrêté – [Fachwerk:le] est déduit de la forme …",
    (
        "Schritt {nr}: {elemente} Elemente, die Dichten ändern sich noch um bis zu {aenderung} – "
        "fertig unter {genug}."):
        (
            "Pas {nr} : {elemente} éléments, les densités varient encore jusqu’à {aenderung} – "
            "terminé en dessous de {genug}."),
    "Sucht Runde um Runde, bis keine Stäbe mehr dazukommen":
        "Cherche tour après tour jusqu’à ce qu’aucune [Stab:sg] ne s’ajoute plus",
    "Verteilt das Material Schritt um Schritt zur steifsten Form und liest aus ihr das Fachwerk":
        (
            "Répartit [Material:le] pas à pas selon la forme la plus rigide et en déduit "
            "[Fachwerk:le]"),
    "Wie das Fachwerk gesucht wird": "Comment [Fachwerk:le] est recherché",
    "Zeichnen im Fenster mit «Scheibe».": "Dessiner dans la fenêtre avec « [Scheibe:Sg] ».",
    "Zug": "Traction",
    "Zug nur waagrecht und senkrecht": "Traction seulement horizontale et verticale",
    "Zug rot, Druck blau und gestrichelt, die Form grau darunter":
        "Traction en rouge, compression en bleu et en tirets, la forme en gris en dessous",
    (
        "Zug rot, Druck blau und gestrichelt; zwei Stäbe in einer Flucht durch einen Knoten ohne "
        "Last und Lager werden einer"):
        (
            "Traction en rouge, compression en bleu et en tirets ; deux [Stab:pl] alignées passant"
            " par [Knoten:un] sans [Last:sg] ni [Auflager:sg] n’en forment qu’une"),
    (
        "an einem Knoten, am Rand oder innen: fest in x und y, nur in x oder nur in y – zusammen "
        "halten sie die Scheibe, so dass sie sich weder verschieben noch drehen kann"):
        (
            "à [Knoten:un], [Rand:au] ou à l’intérieur : fixe en x et y, seulement en x ou "
            "seulement en y – ensemble ils retiennent [Scheibe:le] de sorte qu’il ne puisse ni se "
            "déplacer ni tourner"),
    "bis [m]": "à [m]",
    (
        "die Scheibe in Quadrate der Netzweite geteilt, jedes mit einer Dichte zwischen 0 und 1 – "
        "Schritt um Schritt verteilt sich der Anteil Material zur steifsten Form"):
        (
            "[Scheibe:le] divisé en carrés de la taille de maille, chacun avec une densité entre 0"
            " et 1 – pas à pas, la part [Material:du] se répartit selon la forme la plus rigide"),
    "ein Umriss aus Ecken – liegen mehrere da, ist Material, wo eine von ihnen ist":
        (
            "un contour défini par [Ecke:des] – s’il y en a plusieurs, il y a [Material:du] là où "
            "se trouve l’un d’eux"),
    "eine Punktlast an einem Knoten, in jeder Richtung: F_h nach rechts, F_v nach unten positiv":
        (
            "[Einzellast:un] à [Knoten:un], dans toute direction : F_h vers la droite, F_v vers le"
            " bas positifs"),
    "gibt es nur bei der Ground Structure: die Form kennt keine Richtung des Zugs":
        (
            "n’existe que pour la Ground Structure : la forme ne connaît pas de direction de la "
            "traction"),
    "hält an …": "arrêt en cours …",
    "hält {wie}": "retient {wie}",
    "in seinem Innern ist kein Material, auf seinem Rand schon":
        "il n’y a pas [Material:de] à l’intérieur, mais sur son [Rand:sg] oui",
    (
        "ja: geneigte Stäbe tragen nur Druck, den Zug nehmen waagrechte und senkrechte auf – wie "
        "eine Bewehrung in x und y; geht so kein Fachwerk auf, sagt es die Meldung an der Last"):
        (
            "oui : [Stab:les] inclinées ne portent que de la compression, les horizontales et "
            "verticales reprennent la traction – comme [Bewehrung:un] en x et y ; si "
            "[Fachwerk:aucun] ne fonctionne ainsi, le message à [Last:le] le dit"),
    "kein Stab trägt": "[Stab:aucun] ne porte",
    (
        "keines und keine Dicke: ohne Bemessung hängen Fachwerk und Kräfte nur von Form, Lagern "
        "und Lasten ab"):
        (
            "aucun et aucune épaisseur : sans [Bemessung:sg], [Fachwerk:le] et les forces ne "
            "dépendent que de la forme, [Auflager:des] et [Last:des]"),
    (
        "nach jedem Schritt zeigt das Bild rechts die Form – «Anhalten» liest das Fachwerk aus "
        "ihr, so wie sie ist"):
        (
            "après chaque pas, l’image à droite montre la forme – « Arrêter » déduit [Fachwerk:le]"
            " de la forme telle qu’elle est"),
    (
        "nach jeder Runde zeigt das Bild rechts das Fachwerk dieser Runde – «Anhalten» übernimmt "
        "es, so wie es ist"):
        (
            "après chaque tour, l’image à droite montre [Fachwerk:le] de ce tour – « Arrêter » le "
            "reprend tel qu’il est"),
    "neu zu suchen": "à rechercher à nouveau",
    "noch nicht gesucht": "pas encore recherché",
    "sucht, Runde {nr}": "recherche, tour {nr}",
    "sucht, Schritt {nr}": "recherche, pas {nr}",
    "von [m]": "de [m]",
    (
        "wählt unter den Fachwerken im Gleichgewicht das mit dem kleinsten V; Runde um Runde "
        "kommen die Stäbe dazu, die V noch senken"):
        (
            "choisit parmi [Fachwerk:les] en [Gleichgewicht:sg] celui qui a le plus petit V ; tour"
            " après tour s’ajoutent [Stab:les] qui abaissent encore V"),
    "x nach rechts, y nach oben, in m; Lasten in kN":
        "x vers la droite, y vers le haut, en m ; [Last:pl] en kN",
    "{n} {n:Stab|Stäbe}, V = {v} kNm": "{n} {n:[Stab:sg]|[Stab:pl]}, V = {v} kNm",
    "«{name}» gibt es nur bei der Ground Structure – die Form kennt keine Richtung des Zugs.":
        (
            "« {name} » n’existe que pour la Ground Structure – la forme ne connaît pas de "
            "direction de la traction."),
    (
        "aus den Mittellinien der Form gelesen: Knoten, wo eine Linie endet, sich verzweigt oder "
        "knickt, an Lagern und Lasten und an den Ecken – die Kräfte wählt dieselbe Optimierung wie"
        " bei der Ground Structure"):
        (
            "déduit des lignes médianes de la forme : [Knoten:pl] là où une ligne se termine, se "
            "ramifie ou forme un coude, [Auflager:aux], [Last:aux] et aux sommets – les forces "
            "sont choisies par la même optimisation que pour la Ground Structure"),
}
