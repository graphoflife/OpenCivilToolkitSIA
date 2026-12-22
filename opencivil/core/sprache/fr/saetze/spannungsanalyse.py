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
    (
        "Der Fliessbeginn ist der Punkt, an dem die am stärksten gezogene Lage die Fliessdehnung "
        "erreicht. Danach wächst die Kraft nur noch wenig: die Druckzone wird kleiner, der "
        "Hebelarm grösser, und der Beton füllt sein Gesetz, bis eine Grenzdehnung erreicht ist. Im"
        " Bild heisst die Kraft beim Fliessbeginn M_y bzw. N_y, am Ende M_Rd bzw. N_Rd – mit "
        "charakteristischen Werten Rk statt Rd. Das Ende ist der Widerstand der Tragsicherheit, "
        "wenn sie dieselbe Rechenwahl trifft."):
        (
            "Le début de l’écoulement est le point où la nappe la plus tendue atteint "
            "[Fliessdehnung:le]. Ensuite, la force n’augmente plus que peu : [Druckzone:le] "
            "diminue, [Hebelarm:le] augmente, et [Beton:le] remplit sa [Werkstoffgesetz:sg] "
            "jusqu’à ce qu’une [Dehnung:sg] limite soit atteinte. Sur la figure, la force au début"
            " de l’écoulement s’appelle M_y ou N_y, à la fin M_Rd ou N_Rd – avec "
            "[charakteristischer Wert:des] Rk au lieu de Rd. La fin est [Widerstand:le] de "
            "[Tragsicherheit:le] lorsqu’elle utilise les mêmes options de [Berechnung:sg]."),
    (
        "E_eq: der E-Modul, den der reine Betonquerschnitt – ungerissen, ohne Stahl, elastisch – "
        "bräuchte, um sich gleich stark zu verformen; gezählt ab dem Zustand ohne laufende Kraft."):
        (
            "E_eq : le module E dont aurait besoin [Querschnitt:le] de [Beton:sg] seule – non "
            "fissurée, sans acier, élastique – pour se déformer autant ; compté à partir de l’état"
            " sans la force courante."),
    "Platte «{self.platte.name}»": "[Platte:Sg] « {self.platte.name} »",
    "{name} bei {wert} ‰": "{name} à {wert} ‰",
    "Abstand des gedrückten Rands vom Schwerpunkt, negativ":
        "Distance [Rand:du] comprimé [Schwerpunkt:au], négative",
    "Abstand des oberen Rands vom Schwerpunkt": "Distance [Rand:du] supérieur [Schwerpunkt:au]",
    "Ausdehnung des Betons in Zugrichtung": "Étendue [Beton:du] dans la direction de la traction",
    "Ausdehnung des Betons quer zur Zugrichtung":
        "Étendue [Beton:du] transversalement à la direction de la traction",
    "Ausdehnung des Querschnitts in Zugrichtung":
        "Étendue [Querschnitt:du] dans la direction de la traction",
    "Beiwert für die Tiefe in Biegerichtung":
        "Coefficient pour la profondeur dans la direction de [Biegung:le]",
    "Beiwert für die rissaktive Dicke": "Coefficient pour l’épaisseur active à la fissuration",
    "Bis zum Bruch fliesst kein Stahl: der Beton versagt zuerst.":
        "Aucun acier ne s’écoule jusqu’à [Bruch:le] : [Beton:le] cède en premier.",
    "Bis zum Bruch fliesst keine Faser: der Querschnitt bleibt linear, bis er bricht.":
        (
            "Aucune fibre ne s’écoule jusqu’à [Bruch:le] : [Querschnitt:le] reste linéaire jusqu’à"
            " ce qu’elle rompe."),
    "Bruttoquerschnitt: Fläche": "[Querschnitt:Sg] brute : aire",
    "Bruttoquerschnitt: Trägheitsmoment": "[Querschnitt:Sg] brute : [Trägheitsmoment:sg]",
    "Das Holz rechnet immer mit Bemessungswerten.":
        "[Holz:Le] utilise toujours des [Bemessungswert:pl].",
    "Das Moment liegt nicht über dem Rissmoment: der Querschnitt gilt ungerissen.":
        (
            "[Moment:Le] ne dépasse pas [Rissmoment:le] : [Querschnitt:le] est considérée comme "
            "non fissurée."),
    "Das Moment liegt über dem Rissmoment: der Querschnitt gilt gerissen.":
        "[Moment:Le] dépasse [Rissmoment:le] : [Querschnitt:le] est considérée comme fissurée.",
    (
        "Das Moment um die andere Achse, das ein unsymmetrischer Querschnitt dabei weckt, zählt "
        "nicht."):
        (
            "[Moment:Le] autour de l’autre [Achse:sg] que produit [Querschnitt:un] asymétrique "
            "n’est pas pris en compte."),
    "Dehnung bei Fliessbeginn": "[Dehnung:Sg] au début de l’écoulement",
    "Dehnung bei Fliessbeginn, {name}": "[Dehnung:Sg] au début de l’écoulement, {name}",
    (
        "Den gerissenen Teil rechnet die Linie über die Verformung, nicht über die Kraft: zu jeder"
        " Krümmung (bei der N-ε-Linie: zu jeder Dehnung) wird die Ebene gesucht, die die "
        "festgehaltene Grösse trägt. Sie endet bei der grössten Verformung, zu der es noch ein "
        "Gleichgewicht gibt – dort ist die erste Grenzdehnung erreicht. Es sind dieselben Grenzen "
        "wie im Dehnungsfächer der genauen M-N-Linie."):
        (
            "La ligne traite la partie fissurée par [Verformung:le], non par la force : pour "
            "chaque [Krümmung:sg] (pour la ligne N-ε : pour chaque [Dehnung:sg]), on cherche le "
            "plan qui reprend la grandeur maintenue. Elle s’arrête à la plus grande "
            "[Verformung:sg] pour laquelle il existe encore un [Gleichgewicht:sg] – là, la "
            "première [Dehnung:sg] ultime est atteinte. Ce sont les mêmes limites que dans les "
            "domaines de [Dehnung:sg] de la ligne M-N exacte."),
    (
        "Der Fliessbeginn ist der Punkt, an dem die erste Faser ihren elastischen Bereich "
        "verlässt: Baustahl auf Zug oder Druck, Holz auf Druck. Danach wächst die Kraft nur noch "
        "wenig, bis eine Grenzdehnung erreicht ist. Im Bild heisst die Kraft beim Fliessbeginn M_y"
        " bzw. N_y, am Ende M_Rd bzw. N_Rd – mit charakteristischen Werten Rk statt Rd."):
        (
            "Le début de l’écoulement est le point où la première fibre quitte son domaine "
            "élastique : [Baustahl:le] en traction ou en compression, [Holz:le] en compression. "
            "Ensuite, la force ne croît plus que peu, jusqu’à ce qu’une [Dehnung:sg] ultime soit "
            "atteinte. Dans le graphique, la force au début de l’écoulement s’appelle M_y ou N_y, "
            "à la fin M_Rd ou N_Rd – avec des [charakteristischer Wert:pl] Rk au lieu de Rd."),
    "Der Querschnitt hat keine Bewehrung – ohne sie gibt es nichts zum Auswerten.":
        "[Querschnitt:Le] n’a pas d’[Bewehrung:sg] – sans elle, il n’y a rien à évaluer.",
    (
        "Der Spannungsblock ist ein Modell für den Bruch: unter (1 − 0.85)·ε_c2d trägt der Beton "
        "darin nichts. Über dem Riss ist die Linie mit ihm darum weicher als der Querschnitt; ihr "
        "Ende ist der Widerstand der 0.85·x-Vereinfachung. Ein Modul hängt an ihm nicht: die "
        "Kriechzahl wirkt nur auf den ungerissenen Teil."):
        (
            "[Spannungsblock:Le] est une représentation simplifiée pour [Bruch:le] : en dessous de"
            " (1 − 0.85)·ε_c2d, [Beton:le] n’y porte rien. Au-delà de [Riss:le], la ligne qui "
            "l’utilise est donc plus souple que [Querschnitt:le] ; sa fin est [Widerstand:le] de "
            "la simplification 0.85·x. Aucun module n’en dépend : [Kriechzahl:le] n’agit que sur "
            "la partie non fissurée."),
    (
        "Der Streifen b ist keine Abmessung der Platte: in ihrer Ebene ist sie unbegrenzt. Darum "
        "ist t = h."):
        (
            "La bande b n’est pas une dimension [Platte:du] : dans son plan, elle est illimitée. "
            "D’où t = h."),
    (
        "Der reine Betonquerschnitt ist der Bruttoquerschnitt, um die Achse der Biegung: I_c = "
        "{zeichen}."):
        (
            "[Querschnitt:Le] de [Beton:sg] seul est [Querschnitt:le] brute, autour de [Achse:le] "
            "de [Biegung:sg] : I_c = {zeichen}."),
    (
        "Der reine Betonquerschnitt ist der Bruttoquerschnitt. Unter reiner Biegung kippt auch "
        "seine Nulllinie, und senkrecht zur Achse der Biegung krümmt er sich darum stärker, als I "
        "allein sagt: wie ein Querschnitt mit I_c. Sonst zeigte ein ungerissener unsymmetrischer "
        "Querschnitt schon seiner Form wegen einen kleineren Modul."):
        (
            "[Querschnitt:Le] de [Beton:sg] seul est [Querschnitt:le] brute. Sous [Biegung:sg] "
            "pure, son [Nulllinie:sg] bascule aussi, et perpendiculairement à [Achse:le] de "
            "[Biegung:sg], elle se courbe donc davantage que ne l’indique I seul : comme "
            "[Querschnitt:un] avec I_c. Sinon, [Querschnitt:un] non fissurée asymétrique "
            "montrerait un module plus petit du seul fait de sa forme."),
    "Der reine Betonquerschnitt ist der Bruttoquerschnitt: A_c = {zeichen}.":
        "[Querschnitt:Le] de [Beton:sg] seul est [Querschnitt:le] brute : A_c = {zeichen}.",
    (
        "Der äquivalente E-Modul ist der Modul, den derselbe Querschnitt bräuchte, um sich unter "
        "der laufenden Kraft linear-elastisch gleich stark zu verformen. Solange keine Faser "
        "fliesst, ist es {text}."):
        (
            "Le module E équivalent est le module dont la même [Querschnitt:sg] aurait besoin pour"
            " se déformer autant, de manière linéaire élastique, sous la force variable. Tant "
            "qu’aucune fibre ne s’écoule, il vaut {text}."),
    (
        "Der äquivalente E-Modul ist der Modul, den ein reiner Betonquerschnitt bräuchte – "
        "ungerissen, ohne Stahl, elastisch –, um sich unter der laufenden Kraft gleich stark zu "
        "verformen wie der bewehrte Querschnitt."):
        (
            "Le module E équivalent est le module dont aurait besoin [Querschnitt:un] de "
            "[Beton:sg] seul – non fissurée, sans acier, élastique – pour se déformer sous la "
            "force variable autant que [Querschnitt:le] armée."),
    "Der äquivalente Modul an den Ecken der Linie": "Le module équivalent aux sommets de la ligne",
    (
        "Die Ebene liegt ausserhalb dessen, wofür die Werkstoffgesetze gelten: {grenzen}. Jenseits"
        " davon geben sie null zurück, und die Spannungen unten sind keine Aussage mehr."):
        (
            "Le plan se trouve hors du domaine de validité des [Werkstoffgesetz:pl] : {grenzen}. "
            "Au-delà, elles renvoient zéro, et les [Spannung:pl] ci-dessous ne disent plus rien."),
    (
        "Die Linie endet bei der grössten Verformung, zu der es noch ein Gleichgewicht gibt – dort"
        " erreicht die erste Faser die Grenze ihres Gesetzes, wie oben angegeben."):
        (
            "La ligne s’arrête à la plus grande [Verformung:sg] pour laquelle il existe encore un "
            "[Gleichgewicht:sg] – là, la première fibre atteint la limite de sa loi, comme indiqué"
            " ci-dessus."),
    (
        "Die Nulllinie bleibt parallel zur Achse der Biegung: gezogen wird der Rand {unten}, "
        "gedrückt der Rand {oben}."):
        (
            "[Nulllinie:Le] reste parallèle à [Achse:le] de [Biegung:sg] : [Rand:le] {unten} est "
            "tendu, [Rand:le] {oben} comprimé."),
    "E-Modul, {name}": "Module E, {name}",
    "E-Modul, «{name}» (E_eq)": "Module E, « {name} » (E_eq)",
    (
        "E_eq: der E-Modul, den derselbe Querschnitt linear-elastisch bräuchte, um sich gleich "
        "stark zu verformen; gezählt ab dem Zustand ohne laufende Kraft. Solange keine Faser "
        "fliesst, ist es {text}."):
        (
            "E_eq : le module E dont la même [Querschnitt:sg] aurait besoin, de manière linéaire "
            "élastique, pour se déformer autant ; compté à partir de l’état sans la force "
            "variable. Tant qu’aucune fibre ne s’écoule, il vaut {text}."),
    (
        "Eine Spannung-Dehnung-Analyse hält nichts gegen etwas: sie zeigt, was der Querschnitt "
        "tut. Gerechnet wird mit dem Faserintegral der Nachweise und mit den Werkstoffgesetzen, "
        "die die Analyse wählt."):
        (
            "Une analyse [Spannung:sg]-[Dehnung:sg] ne compare rien à rien : elle montre ce que "
            "fait [Querschnitt:le]. Elle utilise l’intégration par fibres des [Nachweis:pl] et les"
            " [Werkstoffgesetz:pl] que choisit l’analyse."),
    "Fläche des Querschnitts": "Aire [Querschnitt:du]",
    "Gerissen (Zustand II)": "Fissuré (état II)",
    (
        "Gezählt wird ab dem Zustand ohne laufende Kraft: was die festgehaltene Kraft allein "
        "verformt, kann ein solcher Querschnitt nicht abbilden. Ist sie null, ist es genau M = "
        "E·I·χ bzw. N = E·A·ε."):
        (
            "On compte à partir de l’état sans la force variable : ce que la force maintenue "
            "déforme à elle seule, une telle [Querschnitt:sg] ne peut le représenter. Si elle est "
            "nulle, c’est exactement M = E·I·χ ou N = E·A·ε."),
    "Grenzdehnungen am Ende der Linie": "[Dehnung:Pl] ultimes à la fin de la ligne",
    "Grösste Dehnung auf halber Höhe": "Plus grande [Dehnung:sg] à mi-hauteur",
    "Grösste Dehnung im Schwerpunkt": "Plus grande [Dehnung:sg] [Schwerpunkt:au]",
    "Grösste Krümmung": "Plus grande [Krümmung:sg]",
    "In {richtung} liegt keine Bewehrung – ohne sie gibt es keinen Querschnitt zum Auswerten.":
        (
            "En {richtung}, il n’y a pas d’[Bewehrung:sg] – sans elle, il n’y a pas de "
            "[Querschnitt:sg] à évaluer."),
    "Kein E_eq: {grund}": "Pas d’E_eq : {grund}",
    (
        "Keine Faser fliesst: das Holz rechnet linear bis zum Bruch, und die Linie bleibt gerade "
        "bis zu ihrem Ende."):
        (
            "Aucune fibre ne s’écoule : [Holz:le] est linéaire jusqu’à [Bruch:le], et la ligne "
            "reste droite jusqu’à sa fin."),
    "Krümmung bei M": "[Krümmung:Sg] sous M",
    "Krümmung ohne Moment": "[Krümmung:Sg] sans [Moment:sg]",
    "Krümmung ohne Moment, unter der festen Normalkraft":
        "[Krümmung:Sg] sans [Moment:sg], sous [Normalkraft:le] fixe",
    "Massgebend: {grenze}.": "Déterminant : {grenze}.",
    "Mit charakteristischen Werten: f_ck statt f_cd, f_yk statt f_yd.":
        "Avec des [charakteristischer Wert:pl] : f_ck au lieu de f_cd, f_yk au lieu de f_yd.",
    "Mit charakteristischen Werten: f_y statt f_yd.":
        "Avec des [charakteristischer Wert:pl] : f_y au lieu de f_yd.",
    (
        "Mit gemischten Werten: jeder Baustahl rechnet mit seinem Wertesatz, wie gewählt. Ein "
        "Widerstand heisst darum weder Rd noch Rk, sondern schlicht R."):
        (
            "Avec des valeurs mixtes : chaque [Baustahl:sg] utilise son propre jeu de valeurs, "
            "comme choisi. [Widerstand:Un] ne s’appelle donc ni Rd ni Rk, mais simplement R."),
    (
        "Mit gemischten Werten: jeder Baustoff rechnet mit seinem Wertesatz, wie gewählt. Ein "
        "Widerstand heisst darum weder Rd noch Rk, sondern schlicht R."):
        (
            "Avec des valeurs mixtes : chaque [Material:sg] utilise son propre jeu de valeurs, "
            "comme choisi. [Widerstand:Un] ne s’appelle donc ni Rd ni Rk, mais simplement R."),
    "Moment für E_eq, «{name}»": "[Moment:Sg] pour E_eq, « {name} »",
    "Neigung der Nulllinie am Ende": "Inclinaison [Nulllinie:du] à la fin",
    "Normalkraft für E_eq, «{name}»": "[Normalkraft:Sg] pour E_eq, « {name} »",
    "Reiner Betonquerschnitt": "[Querschnitt:Sg] de [Beton:sg] seul",
    "Rissmoment bei der Normalkraft": "[Rissmoment:Sg] sous [Normalkraft:le]",
    "Rissmoment bei dieser Normalkraft": "[Rissmoment:Sg] sous cet [Normalkraft:sg]",
    "Rissnormalkraft beim Moment": "[Normalkraft:Sg] de fissuration sous [Moment:le]",
    (
        "Schon ohne Moment gibt es keine Gleichgewichtslage – die Normalkraft allein übersteigt, "
        "was der Querschnitt aufnimmt."):
        (
            "Même sans [Moment:sg], il n’y a pas de position d’[Gleichgewicht:sg] – "
            "[Normalkraft:le] seul dépasse ce que reprend [Querschnitt:le]."),
    (
        "Schon ohne Normalkraft gibt es keine Gleichgewichtslage – das Moment allein übersteigt, "
        "was der Querschnitt aufnimmt."):
        (
            "Même sans [Normalkraft:sg], il n’y a pas de position d’[Gleichgewicht:sg] – "
            "[Moment:le] seul dépasse ce que reprend [Querschnitt:le]."),
    "Schon unter der festgehaltenen Kraft allein fliesst der Querschnitt.":
        "[Querschnitt:Le] s’écoule déjà sous la seule force maintenue.",
    "Tiefe des Querschnitts senkrecht zur Nulllinie":
        "Profondeur [Querschnitt:du] perpendiculairement [Nulllinie:au]",
    "Trägheitsmoment des Querschnitts": "[Trägheitsmoment:Sg] [Querschnitt:du]",
    "Trägheitsmoment unter reiner Biegung": "[Trägheitsmoment:Sg] sous [Biegung:sg] pure",
    "Ungerissen (Zustand I)": "Non fissuré (état I)",
    "Werkstoffgesetz {name}": "[Werkstoffgesetz:Sg] {name}",
    "Widerstandsmoment zum gezogenen Rand": "[Widerstandsmoment:Sg] relatif [Rand:au] tendu",
    (
        "Zu dieser Kombination gibt es keine Gleichgewichtslage: der Querschnitt nimmt sie nicht "
        "auf."):
        (
            "Pour cette combinaison, il n’y a pas de position d’[Gleichgewicht:sg] : "
            "[Querschnitt:le] ne la reprend pas."),
    "aus dem Moment allein": "due [Moment:au] seul",
    (
        "bei diesem Moment gibt es keine Gleichgewichtslage – es übersteigt den Biegewiderstand "
        "bei dieser Normalkraft."):
        (
            "sous ce [Moment:sg], il n’y a pas de position d’[Gleichgewicht:sg] – il dépasse "
            "[Biegewiderstand:le] sous cet [Normalkraft:sg]."),
    "bei einer Platte zieht das Moment für E_eq unten – ein negatives Moment hat keines.":
        (
            "pour une [Platte:sg], [Moment:le] pour E_eq tend le bas – [Moment:un] négatif n’en a "
            "pas."),
    "das gibt es bisher nur für einen {stahlbeton}, und «{name}» ist ein {bauweise}.":
        "cela n’existe pour l’instant que pour {stahlbeton}, et « {name} » est {bauweise}.",
    "der Querschnitt hat keine Bewehrung – ohne sie gibt es keine Momenten-Krümmungs-Linie.":
        (
            "[Querschnitt:le] n’a pas d’[Bewehrung:sg] – sans elle, il n’y a pas de ligne "
            "[Moment:sg]-[Krümmung:sg]."),
    "die Dicke der Platte": "l’épaisseur [Platte:du]",
    "gerissen, beim Riss": "fissuré, à la fissuration",
    "in x-Richtung liegt keine Bewehrung – ohne sie gibt es keine Momenten-Krümmungs-Linie.":
        (
            "il n’y a pas d’[Bewehrung:sg] dans la direction x – sans elle, il n’y a pas de ligne "
            "[Moment:sg]-[Krümmung:sg]."),
    "reiner Betonquerschnitt": "[Querschnitt:sg] de [Beton:sg] seul",
    (
        "schon ohne Moment gibt es keine Gleichgewichtslage – die Normalkraft allein übersteigt, "
        "was der Querschnitt aufnimmt."):
        (
            "même sans [Moment:sg], il n’y a pas de position d’[Gleichgewicht:sg] – "
            "[Normalkraft:le] seul dépasse ce que reprend [Querschnitt:le]."),
    "ungerissen, beim Riss": "non fissuré, à la fissuration",
    "unter diesem Moment krümmt sich der Querschnitt nicht.":
        "sous ce [Moment:sg], [Querschnitt:le] ne se courbe pas.",
    "x-Richtung, Zug unten": "direction x, traction en bas",
    "{name} bei {eps}, gilt ab {grenze}": "{name} à {eps}, valable dès {grenze}",
    "{name} bei {eps}, gilt bis {grenze}": "{name} à {eps}, valable jusqu’à {grenze}",
    "{quelle}, {seite}, {wahl}.": "{quelle}, {seite}, {wahl}.",
    "Äquivalenter E-Modul, «{name}»": "Module E équivalent, « {name} »",
    (
        "Am Bruttoquerschnitt reisst der gezogene Rand, wenn N/A + M/W = f_ct,eff; W gehört zu "
        "diesem Rand, v_z ist sein Abstand vom Schwerpunkt."):
        (
            "Sur [Querschnitt:le] brute, [Riss:un] apparaît [Rand:au] tendu lorsque N/A + M/W = "
            "f_ct,eff ; W appartient à ce [Rand:sg], v_z est sa distance [Schwerpunkt:au]."),
    (
        "Am Ende ist die Nulllinie um ϑ gegen die Achse der Biegung gedreht, im Gegenuhrzeigersinn"
        " positiv: so bleibt kein Moment um die andere Achse. Die Randdehnungen gelten senkrecht "
        "zu ihr, über die Tiefe h_ϑ des Querschnitts in dieser Richtung."):
        (
            "À la fin, [Nulllinie:le] est tourné de ϑ depuis [Achse:le] de [Biegung:sg], positif "
            "dans le sens antihoraire : ainsi il ne reste aucun [Moment:sg] autour de l’autre "
            "[Achse:sg]. Les [Dehnung:pl] de [Rand:sg] valent perpendiculairement à lui, sur la "
            "profondeur h_ϑ [Querschnitt:du] dans cette direction."),
    (
        "Das Rissmoment liegt über dem Biegewiderstand: bis zum Bruch bleibt der Querschnitt "
        "ungerissen, und reisst er, trägt er das Rissmoment nicht. Bei N = 0 prüft genau das der "
        "Nachweis gegen sprödes Versagen."):
        (
            "[Rissmoment:Le] dépasse [Biegewiderstand:le] : jusqu’à [Bruch:le], [Querschnitt:le] "
            "reste non fissurée, et dès qu’[Riss:un] apparaît, elle ne reprend pas "
            "[Rissmoment:le]. Pour N = 0, c’est exactement ce que vérifie [Nachweis:le] contre "
            "[Bruch:le] fragile."),
    "Der Stahl fliesst schon, wenn der Querschnitt reisst.":
        "L’acier s’écoule déjà lorsque la première [Riss:sg] apparaît dans [Querschnitt:le].",
    (
        "Die Betone rechnen je mit ihrer Rechenart; gezeigt ist das Gesetz des Betons, der zuerst "
        "reisst."):
        (
            "Chaque [Beton:sg] calcule avec son propre mode ; on montre la loi [Beton:du] où "
            "apparaît la première [Riss:sg]."),
    (
        "Die Rissnormalkraft liegt über dem Zugwiderstand: bis zum Bruch bleibt der Querschnitt "
        "ungerissen, und reisst er, trägt er die Rissnormalkraft nicht."):
        (
            "[Normalkraft:Le] de fissuration dépasse [Widerstand:le] en traction : jusqu’à "
            "[Bruch:le], [Querschnitt:le] reste non fissurée, et dès qu’[Riss:un] apparaît, elle "
            "ne reprend pas [Normalkraft:le] de fissuration."),
    (
        "Ohne Beton reisst der Querschnitt nicht: er hat einen Zustand, und die Linie läuft von "
        "Anfang an über die Verformung. Zu jeder Krümmung (bei der N-ε-Linie: zu jeder Dehnung) "
        "wird die Ebene gesucht, die die festgehaltene Grösse trägt."):
        (
            "Sans [Beton:sg], aucune [Riss:sg] n’apparaît dans [Querschnitt:le] : elle a un seul "
            "état, et la ligne passe dès le début par [Verformung:le]. Pour chaque [Krümmung:sg] "
            "(pour la ligne N-ε : pour chaque [Dehnung:sg]), on cherche le plan qui reprend la "
            "grandeur maintenue."),
    "Schon das Moment allein reisst den Querschnitt auf: die ganze Linie gilt gerissen.":
        (
            "[Moment:Le] seul fait déjà apparaître [Riss:un] dans [Querschnitt:le] : toute la "
            "ligne est considérée comme fissurée."),
    (
        "Schon die Vorspannung, mit dem Moment, reisst den Querschnitt auf: die ganze Linie gilt "
        "gerissen."):
        (
            "[Vorspannung:Le], avec [Moment:le], fait déjà apparaître [Riss:un] dans "
            "[Querschnitt:le] : toute la ligne est considérée comme fissurée."),
    (
        "Schon die Vorspannung, mit der Normalkraft, reisst den Querschnitt auf: die ganze Linie "
        "gilt gerissen."):
        (
            "[Vorspannung:Le], avec [Normalkraft:le], fait déjà apparaître [Riss:un] dans "
            "[Querschnitt:le] : toute la ligne est considérée comme fissurée."),
    "Schon die Zugkraft allein reisst den Querschnitt auf: die ganze Linie gilt gerissen.":
        (
            "[Zugkraft:Le] seule fait déjà apparaître [Riss:un] dans [Querschnitt:le] : toute la "
            "ligne est considérée comme fissurée."),
    "Spannung aus dem Moment an der Ecke, die zuerst reisst":
        "[Spannung:Sg] due [Moment:au] au sommet où apparaît la première [Riss:sg]",
    (
        "Ungerissen (Zustand I) trägt der Beton Druck und Zug, linear mit E_c,eff – bis zum Riss: "
        "wo der Querschnitt reisst, sagt die Rissbedingung am Bruttoquerschnitt, und nur dort "
        "zählt die Zugfestigkeit. Darüber gilt der ungerissene Zustand nicht mehr, auch nicht zum "
        "Vergleich. Gerissen (Zustand II) trägt der Beton keinen Zug, und im Druck gilt das Gesetz"
        " der gewählten Rechenart."):
        (
            "Non fissuré (état I), [Beton:le] reprend compression et traction, linéairement avec "
            "E_c,eff – jusqu’à [Riss:le] : l’endroit où [Riss:le] apparaît dans [Querschnitt:le] "
            "est donné par la condition de fissuration sur [Querschnitt:le] brute, et seulement là"
            " compte [Zugfestigkeit:le]. Au-delà, l’état non fissuré ne vaut plus, pas même pour "
            "comparer. Fissuré (état II), [Beton:le] ne reprend pas de traction, et en compression"
            " vaut la loi du mode de [Berechnung:sg] choisi."),
    (
        "Unter 1 rechnet die Parabel k_σ nicht: dort hätte ihr Nenner im ansteigenden Ast eine "
        "Nullstelle. So weit kommt es mit dem kriechweichen Modul und charakteristischen Werten; "
        "mit k_σ = 1 ist der Beton bis f_c bei ε_c1d linear."):
        (
            "En dessous de 1, la parabole k_σ ne calcule pas : son dénominateur aurait un zéro "
            "dans la branche ascendante. Cela arrive avec le module réduit par [Kriechzahl:le] et "
            "des [charakteristischer Wert:pl] ; avec k_σ = 1, [Beton:le] est linéaire jusqu’à f_c "
            "pour ε_c1d."),
    (
        "Unter reiner Biegung kippt die Nulllinie, bis kein Moment um die andere Achse bleibt. Am "
        "ungerissenen Bruttoquerschnitt hängt die Spannung dann auch vom Deviationsmoment I_yz ab,"
        " und es reisst die Ecke zuerst, die ihre Zugfestigkeit zuerst erreicht – bei einem "
        "unsymmetrischen Querschnitt eine Ecke, nicht der ganze Rand."):
        (
            "Sous [Biegung:sg] pure, [Nulllinie:le] bascule jusqu’à ce qu’il ne reste aucun "
            "[Moment:sg] autour de l’autre [Achse:sg]. Sur [Querschnitt:le] brute non fissurée, "
            "[Spannung:le] dépend alors aussi du produit d’inertie I_yz, et [Riss:le] premier "
            "apparaît au sommet qui atteint le premier sa [Zugfestigkeit:sg] – pour "
            "[Querschnitt:un] asymétrique en un sommet, non tout [Rand:le]."),
    (
        "Unter reiner Biegung kippt die Nulllinie, und senkrecht zur Achse der Biegung krümmt sich"
        " der Querschnitt darum stärker, als I allein sagt: wie einer mit I_red. Sonst zeigte ein "
        "unsymmetrischer Querschnitt schon seiner Form wegen einen kleineren Modul."):
        (
            "Sous [Biegung:sg] pure, [Nulllinie:le] bascule, et perpendiculairement à [Achse:le] "
            "de [Biegung:sg], [Querschnitt:le] se courbe donc davantage que ne l’indique I seul : "
            "comme [Querschnitt:un] avec I_red. Sinon, [Querschnitt:un] asymétrique montrerait un "
            "module plus petit du seul fait de sa forme."),
    "schon die Normalkraft allein reisst den Querschnitt auf – ohne Moment gibt es kein E_eq.":
        (
            "[Normalkraft:le] seul fait déjà apparaître [Riss:un] dans [Querschnitt:le] – sans "
            "[Moment:sg], il n’y a pas d’E_eq."),
    (
        "Der äquivalente E-Modul eines Stabs: der Modul, den ein reiner, ungerissener "
        "Betonquerschnitt bräuchte, um sich unter dem Moment gleich stark zu krümmen wie der "
        "bewehrte. An derselben Stelle wie die Linie M–E_eq der Spannung-Dehnung-Analyse: "
        "ungerissen bis zum Rissmoment, darüber gerissen, gezählt ab der Krümmung ohne Moment. Er "
        "gilt für EA und EI jedes Stabs mit diesem Querschnitt und seinem Material."):
        (
            "Le module E équivalent d’une [Stab:sg] : le module dont aurait besoin "
            "[Querschnitt:un] de [Beton:sg] seul, non fissurée, pour se courber autant sous "
            "[Moment:le] que la [Querschnitt:sg] armée. Au même point que la ligne M–E_eq de "
            "l’analyse [Spannung:sg]-[Dehnung:sg] : non fissurée jusqu’au [Rissmoment:sg], "
            "fissurée au-delà, comptée à partir de [Krümmung:le] sans [Moment:sg]. Il vaut pour EA"
            " et EI de chaque [Stab:sg] avec cette [Querschnitt:sg] et son [Material:sg]."),
    "Aus N und M": "À partir de N et M",
    "Normalkraft-Dehnungs-Linie": "Courbe [Normalkraft:sg]–[Dehnung:sg]",
    "ε oben/unten": "ε haut/bas",
    "Momenten-Krümmungs-Linie": "Courbe [Moment:sg]–[Krümmung:sg]",
    "Rissaktive Dicke unter Zug: die kleinste Abmessung":
        "Épaisseur active pour la fissuration en traction : la plus petite dimension",
    "die kleinste Abmessung des Betons": "la plus petite dimension [Beton:du]",
    (
        "Dieselbe Rissbedingung, nach der Normalkraft aufgelöst. Unter Zug gilt k_t für die "
        "rissaktive Dicke t, {dicke} – nicht für die unter Biegung wie beim Rissmoment. Ein "
        "negatives Moment zieht den anderen Rand: dann gilt dessen Abstand."):
        (
            "La même condition de fissuration, résolue pour [Normalkraft:le]. En traction, k_t "
            "vaut pour l’épaisseur active t, {dicke} – non pour celle en [Biegung:sg] comme pour "
            "[Rissmoment:le]. [Moment:Un] négatif tend l’autre [Rand:sg] : c’est alors sa distance"
            " qui vaut."),
}
