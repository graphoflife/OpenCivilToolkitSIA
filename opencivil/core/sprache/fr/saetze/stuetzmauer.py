# Die Sätze aus opencivil/stuetzmauer/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "1.0 ist der volle Wert, auf der sicheren Seite":
        "1.0 est la valeur entière, du côté de la sécurité",
    "Ab dem Gelände vorn nach unten": "Depuis le terrain à l’avant vers le bas",
    "Ab der Oberkante der Mauer nach unten": "Depuis le haut du mur vers le bas",
    "An der Sohle, aus der Rechnung der Mauer – {fall}.":
        "À la base, d’après [Berechnung:le] du mur – {fall}.",
    "Angaben zur Stützmauer": "Données du mur de soutènement",
    "Anteil der veränderlichen Lasten im Gebrauch": "Part [Last:des] variables en service",
    "Auch für den Teil aus der veränderlichen Auflast":
        "Aussi pour la part due à [Auflast:le] variable",
    "Auch für die ständige Kraft und das ständige Moment am Kopf":
        "Aussi pour la force permanente et [Moment:le] permanent en tête",
    "Auftrieb": "Sous-pression",
    "Auftrieb unter der Sohle": "Sous-pression sous [Fundamentsohle:le]",
    "Auftrieb, günstig": "Sous-pression, favorable",
    "Boden auf der Fussplatte hinten": "[Boden:Sg] sur la semelle derrière",
    "Boden auf der Fussplatte vorn": "[Boden:Sg] sur la semelle devant",
    "Boden über der Oberkante der Mauer": "[Boden:Sg] au-dessus du haut du mur",
    (
        "Das Gelände vorn liegt dafür um Δa = {da:.2f} m tiefer, 10 % der Höhe der Mauer, "
        "höchstens 0.50 m ({stelle}). Der Erdwiderstand zählt nur gegen das Gleiten und im "
        "Grundbruch, an einer glatten Wand und ohne sein Moment: das ist die sichere Seite."):
        (
            "Pour cela, le terrain à l’avant est plus bas de Δa = {da:.2f} m, 10 % de la hauteur "
            "du mur, au plus 0.50 m ({stelle}). [Erdwiderstand:Le] ne compte que contre "
            "[Gleiten:le] et dans [Grundbruch:le], sur une face lisse et sans son [Moment:sg] : "
            "c’est le côté de la sécurité."),
    "Das Grundwasser steht vorn höher als hinten: der Wasserdruck vorn stützt die Mauer.":
        (
            "[Grundwasser:Le] est plus haute devant que derrière : la pression de l’eau à l’avant "
            "soutient le mur."),
    (
        "Der Boden auf der Fussplatte zählt als Gewicht, über dem Grundwasser mit γ, darunter mit "
        "γ_g. Ein Gewicht im Abstand x von der Vorderkante dreht mit G · (B/2 − x) um die Mitte "
        "der Sohle."):
        (
            "[Boden:Le] sur la semelle compte comme poids, au-dessus de [Grundwasser:le] avec γ, "
            "au-dessous avec γ_g. Un poids à la distance x de [Kante:le] avant tourne avec G · "
            "(B/2 − x) autour du milieu de [Fundamentsohle:le]."),
    "Der Boden darauf hält die Mauer": "[Boden:Le] posé dessus retient le mur",
    (
        "Der Boden unter der Sohle trägt undrainiert: Grundbruch und Gleiten rechnen mit totalen "
        "Spannungen, und der Auftrieb zählt dort nicht."):
        (
            "[Boden:Le] sous [Fundamentsohle:le] porte à l’état non drainé : [Grundbruch:le] et "
            "[Gleiten:le] se calculent en [Spannung:pl] totales, et la sous-pression n’y compte "
            "pas."),
    (
        "Der Erddruck wirkt auf eine gedachte lotrechte Ebene am hinteren Ende der Fussplatte, von"
        " der Sohle bis zum Gelände darüber, parallel zum Gelände; der Boden davor zählt als "
        "Gewicht (nach Vorgabe, nicht nachgeschlagen). Das Buch nimmt dafür eine schräge Ebene "
        "({kap}): bei langer Fussplatte geben beide dasselbe, bei kurzer liegt die lotrechte auf "
        "der sicheren Seite."):
        (
            "[Erddruck:Le] agit sur un plan vertical fictif à l’extrémité arrière de la semelle, "
            "de [Fundamentsohle:le] jusqu’au terrain au-dessus, parallèlement au terrain ; "
            "[Boden:le] devant ce plan compte comme poids (par défaut, non vérifié dans "
            "[Norm:le]). Le livre prend pour cela un plan incliné ({kap}) : avec une semelle "
            "longue, les deux donnent la même chose ; avec une courte, le plan vertical est du "
            "côté de la sécurité."),
    (
        "Der Erdwiderstand gibt nichts: das Gelände vorn liegt für ihn um Δa = {da:.2f} m tiefer "
        "({stelle}), und so tief reicht der Fuss nicht."):
        (
            "[Erdwiderstand:Le] ne donne rien : pour elle, le terrain à l’avant est plus bas de Δa"
            " = {da:.2f} m ({stelle}), et le pied ne descend pas aussi bas."),
    (
        "Der Erdwiderstand vor dem Fuss trägt nur, wenn dieser Boden immer liegen bleibt und die "
        "Mauer sich etwas gegen ihn verschieben darf."):
        (
            "[Erdwiderstand:Le] devant le pied n’agit que si ce [Boden:sg] reste toujours en place"
            " et si le mur peut se déplacer un peu contre lui."),
    "Dicke der Fussplatte": "Épaisseur de la semelle",
    "Dicke der Wand oben": "Épaisseur [Wand:du] en haut",
    "Dicke der Wand unten, an der Fussplatte": "Épaisseur [Wand:du] en bas, à la semelle",
    (
        "Die Fussplatte ist gegenüber dem Boden nicht starr, K < {grenze} ({stelle}): die Pressung"
        " ist nicht eben, und die Setzung rechnet schlaff, unter der Mitte."):
        (
            "La semelle n’est pas rigide vis-à-vis [Boden:du], K < {grenze} ({stelle}) : la "
            "pression n’est pas linéaire, et [Setzung:le] se calcule comme souple, sous le milieu."),
    (
        "Die Fussplatte ist mit h_F = {h_F:g} m so dick wie die ganze Mauer mit H = {H:g} m: für "
        "die Wand bleibt nichts."):
        (
            "Avec h_F = {h_F:g} m, la semelle est aussi épaisse que tout le mur avec H = {H:g} m :"
            " il ne reste rien pour [Wand:le]."),
    "Die Fussplatte ist starr, K ≥ {grenze} ({stelle}): sie drückt eben auf den Boden.":
        (
            "La semelle est rigide, K ≥ {grenze} ({stelle}) : elle appuie linéairement sur "
            "[Boden:le]."),
    (
        "Die Mauer im Schnitt, je Meter Länge. x zählt ab der Vorderkante der Sohle nach hinten, "
        "die Tiefe ab der Oberkante der Mauer nach unten; die Schichten liegen waagrecht, vorn wie"
        " hinten."):
        (
            "Le mur en [Schnitt:sg], par mètre de longueur. x compte depuis [Kante:le] avant de "
            "[Fundamentsohle:le] vers l’arrière, la profondeur depuis le haut du mur vers le bas ;"
            " les couches sont horizontales, devant comme derrière."),
    "Die Rückseite ist lotrecht, die Vorderseite geneigt":
        "La face arrière est verticale, la face avant inclinée",
    (
        "Die Sohle liegt t = {t:g} m unter dem Gelände vorn, die Mauer ist nur H = {H:g} m hoch: "
        "sie stützte nichts."):
        (
            "[Fundamentsohle:Le] se trouve à t = {t:g} m sous le terrain à l’avant, le mur n’a que"
            " H = {H:g} m de hauteur : il ne soutiendrait rien."),
    "Die Wand ist oben mit d_o = {d_o:g} m dicker als unten mit d_u = {d_u:g} m.":
        "[Wand:Le] est plus épaisse en haut, d_o = {d_o:g} m, qu’en bas, d_u = {d_u:g} m.",
    "Drückt nach unten, in der Mitte der Wand": "Appuie vers le bas, au milieu [Wand:du]",
    "Einwirkungen, charakteristisch, und ihre Beiwerte":
        "[Einwirkung:Pl], caractéristiques, et leurs coefficients",
    "Erddruck auf die Mauer": "[Erddruck:Sg] sur le mur",
    "Erddruck aus Boden und ständiger Auflast":
        "[Erddruck:Sg] due [Boden:au] et à [Auflast:le] permanente",
    "Erddruck aus veränderlicher Auflast": "[Erddruck:Sg] due à [Auflast:le] variable",
    "Erddruck für die Standsicherheit": "[Erddruck:Sg] pour la stabilité",
    "Erdwiderstand vor dem Fuss": "[Erdwiderstand:Sg] devant le pied",
    "Erdwiderstand vor dem Fuss, R_d": "[Erdwiderstand:Sg] devant le pied, R_d",
    "Fussplatte": "Semelle",
    (
        "Für Grundbruch und Gleiten: das Gewicht günstig, ohne die veränderliche Auflast auf der "
        "Fussplatte."):
        (
            "Pour [Grundbruch:le] et [Gleiten:le] : le poids favorable, sans [Auflast:le] variable"
            " sur la semelle."),
    (
        "Für Grundbruch und Gleiten: das Gewicht ungünstig, mit der veränderlichen Auflast auf der"
        " Fussplatte."):
        (
            "Pour [Grundbruch:le] et [Gleiten:le] : le poids défavorable, avec [Auflast:le] "
            "variable sur la semelle."),
    (
        "Für das Kippen, Grenzzustand Typ 1: das Gewicht günstig; eine veränderliche lotrechte "
        "Last zählt nur, wo sie die Ausmitte vergrössert."):
        (
            "Pour le basculement, état limite de type 1 : le poids favorable ; [Last:un] verticale"
            " variable ne compte que là où elle augmente [Ausmitte:le]."),
    "Gebrauch, für den Kern": "Service, pour [Querschnittskern:le]",
    "Gebrauch, für die Setzung": "Service, pour [Setzung:le]",
    "Gewicht der Fussplatte": "Poids de la semelle",
    "Gewicht der Wand": "Poids [Wand:du]",
    "Gewicht günstig, γ_G,inf": "Poids favorable, γ_G,inf",
    "Gewicht ungünstig, γ_G,sup": "Poids défavorable, γ_G,sup",
    "Gewichte": "Poids",
    "Gewichte und ihre Lage": "Les poids et leur position",
    "Grenzzustand Typ 2, hinten und vorn derselbe":
        "État limite de type 2, le même derrière et devant",
    (
        "Hinten und vorn drückt das Wasser waagrecht, mit demselben Lastbeiwert ({stelle}). Unter "
        "der Sohle hebt es, zwischen beiden Spiegeln geradlinig verteilt – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "Derrière et devant, l’eau pousse horizontalement, avec le même coefficient de "
            "[Last:sg] ({stelle}). Sous [Fundamentsohle:le], elle soulève, répartie linéairement "
            "entre les deux niveaux d’eau – par défaut, non vérifié dans [Norm:le]."),
    "Höhe der Mauer von der Sohle bis zur Oberkante":
        "Hauteur du mur de [Fundamentsohle:le] jusqu’en haut",
    (
        "Im Gebrauch, für den Kern: alles einfach, die veränderlichen Lasten mal ψ; eine "
        "veränderliche lotrechte Last zählt nur, wo sie die Ausmitte vergrössert."):
        (
            "En service, pour [Querschnittskern:le] : tout avec un coefficient de 1, [Last:les] "
            "variables multipliées par ψ ; [Last:un] verticale variable ne compte que là où elle "
            "augmente [Ausmitte:le]."),
    "Im Gebrauch, für die Setzung: alles einfach, die veränderlichen Lasten mal ψ.":
        (
            "En service, pour [Setzung:le] : tout avec un coefficient de 1, [Last:les] variables "
            "multipliées par ψ."),
    "Kippen der Mauer": "Basculement du mur",
    "Kippen, Typ 1": "Basculement, type 1",
    "Kippt die Mauer nach vorn": "Fait basculer le mur vers l’avant",
    "Kippt die Mauer nach vorn, etwa der Holm eines Geländers":
        "Fait basculer le mur vers l’avant, par exemple la main courante d’un garde-corps",
    "Kräfte an der Sohle": "Forces à la base",
    "Körper": "Corps",
    "Last am Kopf": "[Last:Sg] en tête",
    "Lastbeiwert der veränderlichen Lasten auf der Fussplatte und am Kopf":
        "Coefficient de [Last:sg] [Last:des] variables sur la semelle et en tête",
    "Lastbeiwert des Auftriebs, günstig": "Coefficient de [Last:sg] de la sous-pression, favorable",
    "Lastbeiwert des Wassers für das Kippen":
        "Coefficient de [Last:sg] de l’eau pour le basculement",
    "Länge der Fussplatte hinter der Wand": "Longueur de la semelle derrière [Wand:le]",
    "Länge der Fussplatte vor der Wand": "Longueur de la semelle devant [Wand:le]",
    "Moment um die Mitte der Sohle, positiv nach vorn":
        "[Moment:Sg] autour du milieu de [Fundamentsohle:le], positif vers l’avant",
    "Moment, ständig": "[Moment:Sg], permanent",
    "Moment, veränderlich": "[Moment:Sg], variable",
    (
        "N drückt nach unten, T schiebt nach vorn, M dreht um die Mitte der Sohle und ist positiv,"
        " wo es die Pressung an der Vorderkante hebt. Alle Kräfte je Meter Mauer."):
        (
            "N appuie vers le bas, T pousse vers l’avant, M tourne autour du milieu de "
            "[Fundamentsohle:le] et est positif là où il augmente la pression à [Kante:le] avant. "
            "Toutes les forces par mètre de mur."),
    "Neigung des Geländes hinter der Mauer": "Inclinaison du terrain derrière le mur",
    "Normalkraft, ständig": "[Normalkraft:Sg], permanent",
    "Normalkraft, veränderlich": "[Normalkraft:Sg], variable",
    (
        "Ob der ganze Hang mit der Mauer abrutscht, prüft diese App nicht: das rechnet die App "
        "«Böschung»."):
        (
            "Cette app ne contrôle pas si toute la pente glisse avec le mur : c’est l’app "
            "« [Böschung:Sg] » qui le calcule."),
    "Ohne Druck an der Sohle hebt die Mauer ab.": "Sans compression à la base, le mur se soulève.",
    (
        "Ohne Grundwasser: eine Drainage hält das Wasser hinter der Mauer unter der Sohle. Der "
        "Grundbruch rechnet mit einem Spiegel auf ihrer Höhe."):
        (
            "Sans [Grundwasser:sg] : un drainage maintient l’eau derrière le mur sous "
            "[Fundamentsohle:le]. [Grundbruch:Le] se calcule avec un niveau d’eau à sa hauteur."),
    "Platte hinten": "Semelle derrière",
    "Platte vorn": "Semelle devant",
    "Raumlast des Stahlbetons": "Poids par volume [Stahlbeton:du]",
    "Schiebt die Mauer nach vorn": "Pousse le mur vers l’avant",
    "Schiebt die Mauer nach vorn, etwa der Wind auf eine Wand darüber":
        "Pousse le mur vers l’avant, par exemple [Wind:le] sur un écran au-dessus",
    "Schub in der Sohle": "[Schub:Sg] à la base",
    "Spiegel hinten": "Niveau d’eau derrière",
    "Spiegel vorn": "Niveau d’eau devant",
    "Standsicherheit": "Stabilité",
    "Steigt von der Oberkante der Mauer an nach hinten":
        "Monte vers l’arrière à partir du haut du mur",
    "Ständig am Kopf": "Permanente en tête",
    "Ständig, lotrecht": "Permanente, verticale",
    "Ständige Auflast auf der Fussplatte": "[Auflast:Sg] permanente sur la semelle",
    "Ständige Kraft und Moment am Kopf": "Force et [Moment:sg] permanents en tête",
    "Ständige Normalkraft am Kopf": "[Normalkraft:Sg] permanent en tête",
    "Ständige Normalkraft am Kopf der Mauer": "[Normalkraft:Sg] permanent en tête du mur",
    "Ständige waagrechte Kraft am Kopf der Mauer": "Force horizontale permanente en tête du mur",
    "Ständiges Moment am Kopf der Mauer": "[Moment:Sg] permanent en tête du mur",
    "Summe an der Sohle": "Somme à la base",
    "Tiefe der Sohle unter dem Gelände vorn":
        "Profondeur de [Fundamentsohle:le] sous le terrain à l’avant",
    "Tiefe des Grundwasserspiegels hinter der Mauer":
        "Profondeur [Grundwasserspiegel:du] derrière le mur",
    "Tiefe des Grundwasserspiegels vor der Mauer":
        "Profondeur [Grundwasserspiegel:du] devant le mur",
    "Unter dem Gelände vor der Mauer, es liegt waagrecht":
        "Sous le terrain devant le mur, qui est horizontal",
    "Veränderlich am Kopf": "Variable en tête",
    "Veränderlich, lotrecht": "Variable, verticale",
    "Veränderliche Auflast auf der Fussplatte": "[Auflast:Sg] variable sur la semelle",
    "Veränderliche Kraft und Moment am Kopf": "Force et [Moment:sg] variables en tête",
    "Veränderliche Normalkraft am Kopf": "[Normalkraft:Sg] variable en tête",
    "Veränderliche Normalkraft am Kopf der Mauer": "[Normalkraft:Sg] variable en tête du mur",
    "Veränderliche waagrechte Kraft am Kopf der Mauer": "Force horizontale variable en tête du mur",
    "Veränderliches Moment am Kopf der Mauer": "[Moment:Sg] variable en tête du mur",
    "Von der Sohle bis zur Oberkante der Wand": "De [Fundamentsohle:le] jusqu’en haut [Wand:du]",
    "Waagrecht, ständig": "Horizontale, permanente",
    "Waagrecht, veränderlich": "Horizontale, variable",
    "Wasser beim Kippen": "Eau dans le basculement",
    "Wasserdruck": "Pression de l’eau",
    "Wasserdruck hinten": "Pression de l’eau derrière",
    "Wasserdruck vorn": "Pression de l’eau devant",
    "Wo das Gewicht ungünstig wirkt": "Là où le poids agit défavorablement",
    "auf dem Gelände hinter der Mauer; über der Fussplatte zählt q_Q nur, wo sie schadet":
        (
            "sur le terrain derrière le mur ; au-dessus de la semelle, q_Q ne compte que là où "
            "elle est défavorable"),
    "der Boden unter der Sohle trägt den Grundbruch, die ab der Sohle gehen in die Setzung ein":
        (
            "[Boden:le] sous [Fundamentsohle:le] vaut pour [Grundbruch:le], les couches à partir "
            "de [Fundamentsohle:le] entrent dans [Setzung:le]"),
    "der Wasserdruck wirkt hinten und vorn, der Auftrieb unter der Sohle":
        "la pression de l’eau agit derrière et devant, la sous-pression sous [Fundamentsohle:le]",
    "die Rückseite der Wand ist lotrecht, die Vorderseite geneigt, wo beide verschieden sind":
        (
            "la face arrière [Wand:du] est verticale, la face avant inclinée là où les deux "
            "diffèrent"),
    (
        "die Schichten enden {tiefe:.2f} m unter der Oberkante der Mauer, die Sohle liegt {H:.2f} "
        "m tief – unter «Schichten» eine Schicht anlegen oder dicker machen"):
        (
            "les couches s’arrêtent à {tiefe:.2f} m sous le haut du mur, [Fundamentsohle:le] est à"
            " {H:.2f} m de profondeur – sous « Couches », ajouter une couche ou en épaissir une"),
    (
        "eine Drainage hält das Wasser unter der Sohle; der Grundbruch rechnet mit einem Spiegel "
        "auf ihrer Höhe"):
        (
            "un drainage maintient l’eau sous [Fundamentsohle:le] ; [Grundbruch:le] se calcule "
            "avec un niveau d’eau à sa hauteur"),
    "für den Erddruck aus Boden und Auflast: {wert:.2f}":
        "pour [Erddruck:le] due [Boden:au] et à [Auflast:le] : {wert:.2f}",
    "hinten ab der Oberkante der Mauer, vorn ab dem Gelände vorn":
        "derrière depuis le haut du mur, devant depuis le terrain à l’avant",
    "in der Regel aktiv: die Mauer darf sich etwas bewegen":
        "en règle générale active : le mur peut se déplacer un peu",
    (
        "je Meter Mauer: N drückt nach unten, H schiebt nach vorn, M kippt nach vorn – alle "
        "ungünstig und nicht negativ"):
        (
            "par mètre de mur : N appuie vers le bas, H pousse vers l’avant, M fait basculer vers "
            "l’avant – toutes défavorables et non négatives"),
    (
        "je länger die Platte hinten, desto mehr Boden hält die Mauer: das hilft gegen Gleiten und"
        " Kippen"):
        (
            "plus la semelle est longue derrière, plus [Boden:le] retient le mur : cela aide "
            "contre [Gleiten:le] et le basculement"),
    (
        "lotrecht am hinteren Ende der Fussplatte, der Erddruck parallel zum Gelände; der Boden "
        "davor zählt als Gewicht"):
        (
            "verticale à l’extrémité arrière de la semelle, [Erddruck:le] parallèle au terrain ; "
            "[Boden:le] devant compte comme poids"),
    (
        "mit der mittleren Pressung im Gebrauch: bis zur Spannung vor dem Aushub als "
        "Wiederbelastung, darüber als Erstbelastung"):
        (
            "avec la pression moyenne en service : jusqu’à [Spannung:le] d’avant l’excavation "
            "comme rechargement, au-delà comme premier chargement"),
    "steigt von der Oberkante der Mauer an nach hinten; vorn liegt das Gelände waagrecht":
        "monte vers l’arrière à partir du haut du mur ; devant, le terrain est horizontal",
    (
        "und Gleiten, mit dem Boden unter der Sohle und den Kräften an der Sohle, das Gewicht "
        "einmal ungünstig und einmal günstig"):
        (
            "et [Gleiten:sg], avec [Boden:le] sous [Fundamentsohle:le] et les forces à la base, le"
            " poids une fois défavorable et une fois favorable"),
    (
        "ungünstig {sup:.2f}, günstig {inf:.2f} – Grundbruch und Gleiten rechnen mit beiden; beim "
        "Kippen {kipp:.2f} ({stelle})"):
        (
            "défavorable {sup:.2f}, favorable {inf:.2f} – [Grundbruch:le] et [Gleiten:le] se "
            "calculent avec les deux ; pour le basculement {kipp:.2f} ({stelle})"),
    "vom Gelände vorn bis zur Sohle; der Boden darüber hilft im Grundbruch":
        (
            "du terrain à l’avant jusqu’à [Fundamentsohle:le] ; [Boden:le] au-dessus aide dans "
            "[Grundbruch:le]"),
    (
        "von der Oberkante der Mauer an nach unten, mit waagrechten Grenzen, bis unter die Sohle; "
        "dieselben Schichten gelten vorn"):
        (
            "depuis le haut du mur vers le bas, avec des limites horizontales, jusque sous "
            "[Fundamentsohle:le] ; les mêmes couches valent devant"),
    "von der Sohle bis zur Oberkante der Wand; gerechnet wird je Meter Mauer":
        "de [Fundamentsohle:le] jusqu’en haut [Wand:du] ; tout se calcule par mètre de mur",
    (
        "vor dem Fuss, nur gegen das Gleiten und im Grundbruch, das Gelände vorn um 10 % der Höhe "
        "tiefer ({stelle})"):
        (
            "devant le pied, seulement contre [Gleiten:le] et dans [Grundbruch:le], le terrain à "
            "l’avant plus bas de 10 % de la hauteur du mur ({stelle})"),
    "welcher Teil der veränderlichen Lasten im Gebrauch zählt":
        "quelle part [Last:des] variables compte en service",
    (
        "womit die Schicht auf die Mauer drückt; womit der Boden unter der Sohle trägt, steht bei "
        "«Grundbruch und Setzung»"):
        (
            "ce avec quoi la couche pousse sur le mur ; ce avec quoi [Boden:le] sous "
            "[Fundamentsohle:le] résiste figure sous « [Grundbruch:Sg] et [Setzung:sg] »"),
    "γ_Q": "γ_Q",
    "ψ im Gebrauch": "ψ en service",
    "Am Anschnitt, Zug: {lage}.": "Au nu, traction : {lage}.",
    "{s:.2f} m vom Anschnitt, Zug: {lage}.": "À {s:.2f} m du nu, traction : {lage}.",
    "Beton und Gebrauch": "[Beton:Sg] et service",
    (
        "Beton und Gebrauch rechnen mit dem aktiven Erddruck; die Norm verlangt im Gebrauch in der"
        " Regel mindestens den erhöhten ({stelle})."):
        (
            "[Beton:Le] et l’état de service se calculent avec [Erddruck:le] active ; en service, "
            "[Norm:le] exige en règle générale au moins la majorée ({stelle})."),
    "Dicke der Wand am Schnitt": "Épaisseur [Wand:du] à [Schnitt:le]",
    "Die Eisen quer zur Mauer liegen aussen: ihre statische Höhe ist grösser.":
        (
            "[Stab:Les] perpendiculaires au mur sont à l’extérieur : leur [statische Höhe:sg] est "
            "plus grande."),
    "Die Längseisen liegen aussen: das hält Risse aus Zwang feiner.":
        (
            "[Stab:Les] longitudinales sont à l’extérieur : [Riss:les] sous [Zwängung:sg] restent "
            "plus fines."),
    (
        "Die Fussplatte ist mit h_F = {h_F:g} m zu dünn: Überdeckung und Stäbe beider Seiten "
        "brauchen {tiefe:.3f} m."):
        (
            "La semelle avec h_F = {h_F:g} m est trop mince : [Betonüberdeckung:sg] et [Stab:pl] "
            "des deux faces demandent {tiefe:.3f} m."),
    (
        "Die Wand ist mit d_o = {d_o:g} m zu dünn: Überdeckung und Stäbe beider Seiten brauchen "
        "{tiefe:.3f} m."):
        (
            "[Wand:Le] avec d_o = {d_o:g} m est trop mince : [Betonüberdeckung:sg] et [Stab:pl] "
            "des deux faces demandent {tiefe:.3f} m."),
    "Die Fälle der Fussplatte: Kräfte an der Sohle und ihre Pressung":
        "Les cas de la semelle : forces à la base et leur pression",
    (
        "Die Längseisen sind weniger als {anteil:.0f} % der Bewehrung quer dazu: {a:.0f} gegen "
        "{b:.0f} mm²/m ({stelle})."):
        (
            "[Stab:Les] longitudinales font moins de {anteil:.0f} % de [Bewehrung:le] "
            "perpendiculaire : {a:.0f} contre {b:.0f} mm²/m ({stelle})."),
    (
        "Die Resultierende verlässt die Sohle ({fall}): so steht die Mauer nicht. Eine breitere "
        "Fussplatte hilft."):
        (
            "La résultante sort de la base ({fall}) : le mur ne tient pas ainsi. Une semelle plus "
            "large aide."),
    "Erddruck auf die Rückseite der Wand, charakteristisch, z ab der Oberkante":
        "[Erddruck:Sg] sur la face arrière [Wand:du], caractéristique, z depuis le haut",
    "Erddruck für Beton und Gebrauch": "[Erddruck:Sg] pour [Beton:le] et le service",
    "Erddruck lotrecht am Ende der Fussplatte":
        "[Erddruck:Sg] verticale à l’extrémité de la semelle",
    "Fussplatte hinten": "Semelle à l’arrière",
    "Fussplatte vorn": "Semelle à l’avant",
    "Fussplatte oben": "Semelle en haut",
    "Fussplatte unten": "Semelle en bas",
    "Fussplatte längs": "Semelle, sens longitudinal",
    "Wand längs": "[Wand:Sg], sens longitudinal",
    "Wand hinten": "Face arrière [Wand:du]",
    "Wand vorn": "Face avant [Wand:du]",
    "Platte oben": "Semelle en haut",
    "Platte unten": "Semelle en bas",
    "Längs": "Longitudinal",
    "Längseisen": "[Stab:Pl] longitudinales",
    "Geschnitten am Anschnitt und an {n} Stellen bis zum freien Ende; hier die massgebende.":
        "Vérifié au nu et en {n} endroits jusqu’à l’extrémité libre ; ici le déterminant.",
    "Geschnitten d_v/2 vom Anschnitt und an {n} Stellen weiter aussen; hier die massgebende.":
        "Vérifié à d_v/2 du nu et en {n} endroits plus à l’extérieur ; ici le déterminant.",
    (
        "Im Gebrauch verschiebt sich die Mauer weniger, und hinter ihr wird verdichtet: dort gilt "
        "in der Regel mindestens der erhöhte aktive Erddruck ({stelle}). Mit ihm rechnen auch Wand"
        " und Fussplatte."):
        (
            "En service, le mur se déplace moins, et on compacte derrière lui : en règle générale,"
            " au moins [Erddruck:le] active majorée y est valable ({stelle}). [Wand:Le] et la "
            "semelle se calculent aussi avec elle."),
    "In Wand und Fussplatte, auf jeder Seite": "Dans [Wand:le] et la semelle, sur chaque face",
    "Kräfte in Wand und Fussplatte": "Forces dans [Wand:le] et la semelle",
    "Massgebend: {fall}. Die Pressung dazu steht bei «Kräfte in Wand und Fussplatte».":
        (
            "Déterminant : {fall}. La pression correspondante figure sous « Forces dans [Wand:le] "
            "et la semelle »."),
    "Moment am Schnitt, mit den Beiwerten": "[Moment:Sg] à [Schnitt:le], avec les coefficients",
    "Querkraft am Schnitt, mit den Beiwerten":
        "[Querkraft:Sg] à [Schnitt:le], avec les coefficients",
    (
        "Nicht gerechnet sind der Druck, den das Verdichten hinter der Wand gibt ({stelle}), und "
        "die Ecke: wie die Stäbe der Wand in der Fussplatte verankert sind."):
        (
            "Ne sont pas calculés la pression due au compactage derrière [Wand:le] ({stelle}), ni "
            "[Ecke:le] : comment [Stab:les] [Wand:du] sont ancrées dans la semelle."),
    "Schnitt durch die Fussplatte, hinter der Rückseite der Wand":
        "[Schnitt:Sg] dans la semelle, derrière la face arrière [Wand:du]",
    "Schnitt durch die Fussplatte, vor der Vorderseite der Wand":
        "[Schnitt:Sg] dans la semelle, devant la face avant [Wand:du]",
    "Schnitt durch die Wand, über der Oberseite der Fussplatte":
        "[Schnitt:Sg] dans [Wand:le], au-dessus de la face supérieure de la semelle",
    "Statische Höhe, die Längseisen liegen aussen":
        "[statische Höhe:Sg], [Stab:les] longitudinales à l’extérieur",
    "Was jenseits des Schnitts wirkt; positiv, wo es an der Lage «{lage}» zieht":
        "Ce qui agit au-delà de [Schnitt:le] ; positif là où cela tend « {lage} »",
    "Zusammen dreht das Moment sein Vorzeichen: es zieht an der Lage «{lage}».":
        "Au total, [Moment:le] change de signe : il tend « {lage} ».",
    "aussen|laengseisen": "à l’extérieur",
    "innen|laengseisen": "à l’intérieur",
    "begrenzt Risse aus Zwang": "limite [Riss:les] sous [Zwängung:sg]",
    (
        "in Wand und Fussplatte auf jeder Seite dieselben; sie begrenzen Risse, die quer durch die"
        " Mauer laufen"):
        (
            "les mêmes sur chaque face [Wand:du] et de la semelle ; elles limitent [Riss:les] qui "
            "traversent le mur"),
    (
        "in der Regel mindestens erhöht aktiv, weil hinter der Mauer verdichtet wird ({stelle}); "
        "im Beton mit γ_G,Q"):
        (
            "en règle générale au moins active majorée, parce qu’on compacte derrière le mur "
            "({stelle}) ; dans [Beton:le] avec γ_G,Q"),
    "trägt den Boden auf der Platte hinter der Wand":
        "porte [Boden:le] sur la semelle derrière [Wand:le]",
    "trägt die Pressung unter der Platte vor der Wand":
        "reprend la pression sous la semelle devant [Wand:le]",
    "zieht am Fuss der Wand am meisten, dort drückt der Boden":
        "est le plus tendue au pied [Wand:du], du côté où pousse [Boden:le]",
    "{fall}, mit: {lasten}": "{fall}, avec : {lasten}",
    "{fall}, ohne veränderliche lotrechte Last": "{fall}, sans [Last:sg] verticale variable",
    (
        "{was}: die Stäbe liegen {s:.0f} mm auseinander, die Norm sieht höchstens {s_max:.0f} mm "
        "vor ({stelle})."):
        (
            "{was} : [Stab:les] sont espacées de {s:.0f} mm, [Norm:le] prévoit au plus {s_max:.0f}"
            " mm ({stelle})."),
    "Überdeckung der Wand": "[Betonüberdeckung:Sg] [Wand:du]",
    "Überdeckung der Wand, vorn und hinten":
        "[Betonüberdeckung:Sg] [Wand:du], à l’avant et à l’arrière",
    "Überdeckung der Fussplatte oben": "[Betonüberdeckung:Sg] de la semelle en haut",
    "Überdeckung der Fussplatte unten": "[Betonüberdeckung:Sg] de la semelle en bas",
    "Durchmesser der Längseisen": "Diamètre [Stab:des] longitudinales",
    "Teilung der Längseisen": "[Teilung:Sg] [Stab:des] longitudinales",
    "Ø Wand hinten": "Ø [Wand:sg] à l’arrière",
    "Teilung Wand hinten": "[Teilung:Sg] [Wand:sg] à l’arrière",
    "Durchmesser der Bewehrung in der Wand hinten":
        "Diamètre de [Bewehrung:le] à l’arrière [Wand:du]",
    "Teilung der Bewehrung in der Wand hinten":
        "[Teilung:Sg] de [Bewehrung:le] à l’arrière [Wand:du]",
    "Ø Wand vorn": "Ø [Wand:sg] à l’avant",
    "Teilung Wand vorn": "[Teilung:Sg] [Wand:sg] à l’avant",
    "Durchmesser der Bewehrung in der Wand vorn": "Diamètre de [Bewehrung:le] à l’avant [Wand:du]",
    "Teilung der Bewehrung in der Wand vorn": "[Teilung:Sg] de [Bewehrung:le] à l’avant [Wand:du]",
    "Ø Platte oben": "Ø semelle en haut",
    "Teilung Platte oben": "[Teilung:Sg] semelle en haut",
    "Durchmesser der Bewehrung in der Fussplatte oben":
        "Diamètre de [Bewehrung:le] de la semelle en haut",
    "Teilung der Bewehrung in der Fussplatte oben":
        "[Teilung:Sg] de [Bewehrung:le] de la semelle en haut",
    "Ø Platte unten": "Ø semelle en bas",
    "Teilung Platte unten": "[Teilung:Sg] semelle en bas",
    "Durchmesser der Bewehrung in der Fussplatte unten":
        "Diamètre de [Bewehrung:le] de la semelle en bas",
    "Teilung der Bewehrung in der Fussplatte unten":
        "[Teilung:Sg] de [Bewehrung:le] de la semelle en bas",
    (
        "Die Fussplatte hinten hängt an der Wand, statt auf ihr zu lagern: geschnitten wird darum "
        "schon am Anschnitt und nicht erst d_v/2 davor (nach Vorgabe, nicht nachgeschlagen), dazu "
        "an {n} Stellen weiter aussen; hier die massgebende."):
        (
            "La semelle à l’arrière est suspendue [Wand:au] au lieu de reposer sur elle : on la "
            "vérifie donc dès le nu et non seulement à d_v/2 de celui-ci (par défaut, non vérifié "
            "dans [Norm:le]), et en {n} endroits plus à l’extérieur ; ici le déterminant."),
    (
        "Die Fussplatte kragt vor und hinter der Wand aus. Von oben drücken ihr Gewicht, der "
        "Boden, die Auflast und am hinteren Ende der Erddruck lotrecht, von unten die Pressung und"
        " der Auftrieb. Gerechnet wird mit γ_G,sup = {sup:.2f} und γ_G,inf = {inf:.2f}, je mit und"
        " ohne jede veränderliche lotrechte Last mit γ_Q = {Q:.2f}. Waagrechte Kräfte in der "
        "Platte zählen nicht – nach Vorgabe, nicht nachgeschlagen."):
        (
            "La semelle dépasse librement devant et derrière [Wand:le]. D’en haut agissent son "
            "poids, [Boden:le], [Auflast:le] et, à l’extrémité arrière, la part verticale de "
            "[Erddruck:le] ; d’en bas, la pression et la sous-pression. On calcule avec γ_G,sup = "
            "{sup:.2f} et γ_G,inf = {inf:.2f}, chaque fois avec et sans chaque [Last:sg] verticale"
            " variable avec γ_Q = {Q:.2f}. Les forces horizontales dans la semelle ne comptent pas"
            " – par défaut, non vérifié dans [Norm:le]."),
    (
        "Die Wand kragt aus der Fussplatte aus. Auf ihre Rückseite wirkt der Erddruck für Beton "
        "und Gebrauch, von der Oberkante der Mauer an und parallel zum Gelände, dazu das Wasser "
        "hinten und was am Kopf wirkt. Boden und Wasser vor der Wand und ihre Normalkraft helfen "
        "und zählen nicht – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Wand:Le] s’élève librement depuis la semelle, où elle est encastrée. Sur sa face "
            "arrière agit [Erddruck:le] pour [Beton:le] et le service, depuis le haut du mur et "
            "parallèlement au terrain, ainsi que l’eau à l’arrière et ce qui agit en tête. "
            "[Boden:Le] et l’eau devant [Wand:le] et son [Normalkraft:sg] aident et ne comptent "
            "pas – par défaut, non vérifié dans [Norm:le]."),
    "Hier kragt nichts aus.": "Rien ne dépasse ici.",
    "Pressung unter der Sohle, bemessen":
        "Pression sous [Fundamentsohle:le], avec les coefficients",
}
