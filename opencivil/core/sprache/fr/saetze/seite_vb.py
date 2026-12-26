# Die Sätze aus web/js/vb*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Ansicht und Schnitt": "[Ansicht:Sg] et [Schnitt:sg]",
    "Ansicht und Schnitt der Verbindung {name}":
        "[Ansicht:Sg] et [Schnitt:sg] de l’assemblage {name}",
    "Masse in mm.": "Dimensions en mm.",
    "Anzahl Bleche": "Nombre de [Blech:pl]",
    "Das Holz, das angeschlossen wird": "[Holz:Le] qui est assemblé",
    "Der Durchmesser der Stabdübel": "Le diamètre [Stabdübel:des]",
    "Der Stahl der Bleche": "L’acier [Blech:des]",
    "Gegen Querzug": "Contre [Querzug:le]",
    "Produkt und Datenblatt, aus denen der Widerstand kommt":
        "Produit et fiche technique d’où vient [Widerstand:le]",
    "Was das Holz gegen Aufreissen quer zur Faser hält":
        "Ce qui empêche [Holz:le] de se fendre perpendiculairement au fil",
    "Wie viele Bleche im Holz stecken": "Combien de [Blech:pl] se trouvent dans [Holz:le]",
    "Wo die Schlitze in der Breite liegen": "Où les fentes se trouvent dans la largeur",
    "Der Beton unter der Stütze": "[Beton:Le] sous [Stütze:le]",
    "Der Stahl der Fussplatte und der Knagge": "L’acier [Fussplatte:du] et [Knagge:du]",
    "Der Stahl der Stütze": "L’acier [Stütze:du]",
    "Druck in die Platte": "Compression dans [Fussplatte:le]",
    "In welcher Richtung die Querkraft wirkt": "Dans quelle direction agit [Querkraft:le]",
    "Richtung von V": "Direction de V",
    "Was V hält": "Ce qui tient V",
    "Wie der Druck der Stütze in die Fussplatte geht":
        "Comment la compression [Stütze:du] passe dans [Fussplatte:le]",
    "Wie die Querkraft in den Beton kommt": "Comment [Querkraft:le] passe dans [Beton:le]",
    "Das System, dessen Stabenden Kombinationen dieser Verbindung geben – leer: keines":
        (
            "Le système dont les extrémités [Stab:des] donnent des combinaisons de cet assemblage "
            "– vide : aucun"),
    "Die Kräfte stehen da, sobald die Verbindung rechnet.":
        "Les forces s’affichent dès que l’assemblage se calcule.",
    (
        "Je Kombination der Tragsicherheit die Kräfte an den gewählten Stabenden. Jede ist eine "
        "Kombination dieser Verbindung, neben denen von Hand; gezeigt wird die massgebende."):
        (
            "Pour chaque combinaison de [Tragsicherheit:le], les forces aux extrémités choisies "
            "[Stab:des]. Chacune est une combinaison de cet assemblage, à côté de celles saisies à"
            " la main ; la déterminante est affichée."),
    "Kein System gewählt – die Verbindung rechnet nur ihre eigenen Kombinationen.":
        "Aucun système choisi – l’assemblage ne calcule que ses propres combinaisons.",
    "Kombinationen aus dem Balkensystem": "Combinaisons issues [Balkensystem:du]",
    "Stabende": "Extrémité [Stab:du]",
    "Stossartig": "Choc",
    (
        "Wo sitzt diese Verbindung? Ein Klick auf einen Kreis nimmt das Stabende dazu, noch einer "
        "nimmt es weg. Mehrere, wenn derselbe Anschluss mehrmals vorkommt."):
        (
            "Où se trouve cet assemblage ? Un clic sur un cercle ajoute l’extrémité [Stab:du], un "
            "second la retire. Plusieurs, si le même assemblage revient plusieurs fois."),
    (
        "das Gelenk der Verbindung liegt im Knoten des Systems. Trägt sie kein Moment, braucht der"
        " Stab dort ein Gelenk oder ein freies Lager; sonst rechnet sie nicht und sagt, wie gross "
        "das Moment ist"):
        (
            "[Gelenk:le] de l’assemblage se trouve au [Knoten:sg] du système. S’il ne reprend "
            "[Moment:aucun], il faut là [Gelenk:un] à [Stab:le] ou [Auflager:un] libre ; sinon, il ne"
            " se calcule pas et indique la valeur [Moment:du]"),
    "gilt nur für eine Kombination von Hand":
        "vaut seulement pour une combinaison saisie à la main",
    "längs des Stegs, beim Stützenfuss je nach Wahl auch längs der Flansche":
        "le long [Steg:du] ; pour [Stützenfuss:le], aussi le long [Flansch:des], selon le choix",
    "nur die der Tragsicherheit, auch die, die sich selbst bilden":
        "seulement celles de [Tragsicherheit:le], y compris celles qui se forment d’elles-mêmes",
    (
        "vom Knoten in den Stab hinein geschaut, unten ist die gestrichelte Faser: M mit Zug unten"
        " positiv"):
        (
            "vu [Knoten:du] vers l’intérieur [Stab:du], la fibre en traitillé en bas : M positif "
            "avec traction en bas"),
    "{stab} – gelöscht": "{stab} – supprimée",
    (
        "der Schnitt gleich neben dem Knoten. Es zählen nur die Kräfte dieses Stabs, nicht, was "
        "sonst am Knoten zieht oder drückt"):
        (
            "l’endroit juste à côté [Knoten:du]. Seules comptent les forces de cette [Stab:sg], "
            "pas ce qui tire ou pousse encore au [Knoten:sg]"),
    "Auf einer oder auf beiden Seiten des Blechs": "D’un côté ou des deux côtés [Blech:du]",
    "Der Stahl des Gurts oder der Stütze, an die das Blech geschweisst ist":
        "L’acier de la membrure ou [Stütze:du] à laquelle [Blech:le] est soudée",
    "Der Stahl des Stabs": "L’acier [Stab:du]",
    "Der Winkel, seine Masse nach der Tabelle":
        "[Winkelprofil:Le], ses dimensions selon le tableau",
    "Schenkel am Blech": "Côté contre [Blech:le]",
    "Was angeschlossen wird": "Ce qui est assemblé",
    "Welcher Schenkel am Blech liegt": "Quel côté est contre [Blech:le]",
    "Worauf die Kraft des Stabs liegt": "Sur quoi passe la force [Stab:du]",
    "Woran die Platte geschraubt ist": "À quoi [Stirnplatte:le] est boulonnée",
    "Was am Ende des Trägers wegfällt": "Ce qui disparaît à l’extrémité [Träger:du]",
    "keine|ausklinkung": "aucun",
    "Auf einer oder auf beiden Seiten des Trägerstegs":
        "D’un côté ou des deux côtés [Steg:du] [Träger:du]",
    "Schenkel am Träger": "Côté contre [Träger:le]",
    "Welcher Schenkel am Trägersteg liegt": "Quel côté est contre [Steg:le] [Träger:du]",
    "Woran die Winkel geschraubt sind": "Sur quoi [Winkelprofil:les] sont boulonnées",
    "Der Stahl der Winkel": "[Baustahl:Le] [Winkelprofil:des]",
    "Der Durchmesser der Bolzen": "Le diamètre [Schraube:des]",
    "Die Festigkeitsklasse der Bolzen": "[Festigkeitsklasse:Le] [Schraube:des]",
    "Lage der Reihen": "Position des rangées",
    "Wie hoch die Reihen im Holz sitzen": "À quelle hauteur les rangées se trouvent dans [Holz:le]",
    "Das Holz der Laschen": "[Holz:Le] [Lasche:des]",
    "Anordnung": "Disposition",
    "Das Holz, an dem der Stab endet": "Le [Holz:sg] auquel [Stab:le] se termine",
    "Wie die Hölzer nebeneinander liegen": "Comment les [Holz:pl] sont disposés côte à côte",
    "Das Holz der Schwelle": "[Holz:Le] [Schwelle:du]",
    "Das Holz der Stütze": "[Holz:Le] [Stütze:du]",
    "Das Holz des Trägers": "[Holz:Le] [Träger:du]",
    "Das Holz unter dem Träger": "[Holz:Le] sous [Träger:le]",
    "Ob sich das Holz stärker eindrücken darf": "Si [Holz:le] peut s’enfoncer davantage",
    "Ob und wo der Träger am Auflager ausgeklinkt ist":
        "Si et où [Träger:le] est entaillée à [Auflager:le]",
    "Querdruck": "[Querdruck:Sg]",
    "Worauf der Träger liegt": "Sur quoi repose [Träger:le]",
    "Womit der Druck quer zur Faser gerechnet wird": "Avec quoi [Querdruck:le] est calculée",
    "Das Holz der Strebe": "[Holz:Le] de la contrefiche",
    "Das Holz des Gurts": "[Holz:Le] de la membrure",
    "Wie oft der Gurt eingeschnitten ist": "Combien de fois la membrure est entaillée",
    "Das Gewinde der Anker": "Le filetage [Ankerschraube:des]",
    "Der Betonstahl der Anker": "[Betonstahl:Le] [Ankerschraube:des]",
    "Die Festigkeitsklasse der Anker": "[Festigkeitsklasse:Le] [Ankerschraube:des]",
    "Im Beton": "Dans [Beton:le]",
    "Wie die Anker ihren Zug an den Beton abgeben":
        "Comment [Ankerschraube:les] transmettent leur traction [Beton:au]",
    "Beton oben": "[Beton:Sg] du haut",
    "Beton unten": "[Beton:Sg] du bas",
    "Der Betonstahl der Stäbe durch die Fuge": "[Betonstahl:Le] [Stab:des] à travers le joint",
    "Der neuere Beton, über der Fuge": "Le [Beton:sg] plus récent, au-dessus du joint",
    "Der ältere Beton, unter der Fuge": "Le [Beton:sg] plus ancien, sous le joint",
    "Ob Stäbe quer durch die Fuge gehen": "Si des [Stab:pl] traversent le joint",
    "Ob sich an der Fuge ein Fliessgelenk bilden kann: dann muss der Stoss mehr halten":
        "Si une rotule plastique peut se former au joint : le recouvrement doit alors tenir plus",
    "Wie die Stäbe unter der Fuge enden": "Comment [Stab:les] se terminent sous le joint",
    "Wie rau der ältere Beton ist, wenn der neuere dazukommt":
        "La rugosité du [Beton:sg] plus ancien quand on coule le nouveau",
    "Wo die Stäbe in der Dicke stehen": "Où [Stab:les] se trouvent dans l’épaisseur",
    "Wo in der Dicke": "Où dans l’épaisseur",
    "keine|fugenstaebe": "aucune",
    "Der Beton unter dem Holz": "[Beton:Le] sous [Holz:le]",
    "Der Stahl der Fussplatte": "L’acier [Fussplatte:du]",
    "Was das Holz hält": "Ce qui retient [Holz:le]",
    "Was das Holz gegen Schieben und Abheben hält":
        "Ce qui retient [Holz:le] contre [Gleiten:le] et le soulèvement",
    "Am Schubfeld": "[Schubfeld:Au]",
    "An den Flanschen": "[Flansch:Aux]",
    "Der Stahl der Rippen und Stegbleche": "L’acier [Steife:des] et [Stegblech:des]",
    "In der Stütze": "Dans [Stütze:le]",
    "Nähte": "[Naht:Pl]",
    "Ob die Stütze auf der Höhe der Flansche Rippen hat":
        "Si [Stütze:le] a des [Steife:pl] à la hauteur [Flansch:des]",
    "Ob die Stütze über dem Träger weitergeht": "Si [Stütze:le] continue au-dessus [Träger:du]",
    "Wie die Flansche des Trägers angeschweisst sind":
        "Comment [Flansch:les] [Träger:du] sont soudées",
    "Womit das Schubfeld verstärkt ist": "Avec quoi [Schubfeld:le] est renforcé",
    "keine|rippen": "aucun",
    "keine|stegbleche": "aucune",
    "Über dem Träger": "Au-dessus [Träger:du]",
    "Der Stahl der Laschen": "La nuance d’acier [Lasche:des]",
    "Ob auch innen am Flansch Laschen liegen":
        "S’il y a aussi des [Lasche:pl] à l’intérieur [Flansch:du]",
    "Was das Moment über den Stoss trägt": "Ce qui porte [Moment:le] à travers le joint",
    "Druck in der Fuge": "Compression au joint",
    "Kontakt": "Contact",
    "Wie der Druck von einem Stück ins andere geht":
        "Comment la compression passe d’une pièce à l’autre",
    "Das Holz des Hauptträgers": "[Holz:Le] [Träger:du] principale",
    "Das Holz des Nebenträgers": "[Holz:Le] [Träger:du] secondaire",
    "Der Nenndurchmesser der Schrauben": "Le diamètre nominal des vis",
    "Stellung": "Position",
    "Wie die Schrauben zueinander stehen": "Comment les vis sont placées entre elles",
    "Woher kommt, was die Norm nicht sagt": "D’où vient ce que [Norm:le] n’indique pas",
    "Der Durchmesser der Nägel": "Le diamètre des clous",
    "Im Holz": "Dans [Holz:le]",
    "Ob das Holz vorgebohrt ist": "Si [Holz:le] est prépercé",
    "Wie der Schaft der Nägel ist": "Comment est la tige des clous",
    "Was für ein Wert im Datenblatt steht": "Quel genre de valeur la fiche technique indique",
    "Das Holz darunter": "[Holz:Le] au-dessous",
    "Das Holz, das oben liegt": "[Holz:Le] posé au-dessus",
    "Wie viele Winkel das obere Holz halten":
        "Combien d’[Winkelverbinder:pl] tiennent [Holz:le] supérieur",
    "3D-Ansicht": "[Ansicht:Sg] 3D",
    "Schräg": "De biais",
    "Von oben": "De dessus",
    "Von vorn": "De face",
    "Von der Seite": "De côté",
    "Deckend": "Opaque",
    "Durchsichtig": "Transparent",
    "Durch die verbundenen Teile hindurch sehen": "Voir à travers les pièces assemblées",
    "Aus welcher Richtung man blickt": "D’où l’on regarde",
    "Dieser Browser kann das Bild nicht drehen: ihm fehlt WebGL.":
        "Ce navigateur ne peut pas tourner l’image : il lui manque WebGL.",
    "3D-Ansicht der Verbindung {name}": "[Ansicht:Sg] 3D de l’assemblage {name}",
    "Im Bild ziehen dreht, auch mit den Pfeiltasten.":
        "Faites glisser l’image pour la tourner, aussi avec le clavier.",
    "Der Beton unter der Lagerplatte": "[Beton:Le] sous [Lagerplatte:le]",
    "Der Stahl der Lagerplatte": "L’acier [Lagerplatte:du]",
    "Der Beton der Konsole und der Stütze": "[Beton:Le] [Konsole:du] et [Stütze:du]",
    "Ende der Stäbe": "Bout [Stab:des]",
    "Wie die Stäbe auf beiden Seiten enden": "Comment [Stab:les] se terminent des deux côtés",
    "Der Beton des Trägers": "[Beton:Le] [Träger:du]",
    "Der Betonstahl der Stäbe und Bügel": "[Betonstahl:Le] [Stab:des] et [Bügel:des]",
    "Wie die Stäbe an der Stirne des Trägers enden":
        "Comment [Stab:les] se terminent au bout [Träger:du]",
    "Wie die Stäbe vorn in der Nase enden": "Comment [Stab:les] se terminent à l’avant du nez",
    "Der Beton um die Bolzen": "[Beton:Le] autour des goujons",
    "Der Stahl des Blechs und der Ankerplatte": "L’acier [Blech:du] et [Ankerplatte:du]",
    "Ob ein Riss durch die Bolzen gehen kann": "Si [Riss:un] peut passer par les goujons",
    "Zustand des Betons": "État [Beton:du]",
    "Der Beton des Köchers": "[Beton:Le] [Köcher:du]",
    "Wie die Flächen der Stütze und des Köchers sind":
        "Comment sont les faces [Stütze:du] et [Köcher:du]",
    "{h} × {b}, {t} tief": "{h} × {b}, {t} de profondeur",
    "Am Knoten": "[Knoten:Au]",
    "Anschluss vom Knoten nehmen – die Verbindung bleibt im Projekt":
        "Retirer le raccord [Knoten:du] – l’assemblage reste dans le [Projekt:sg]",
    "Anschluss {n}": "Raccord {n}",
    "Anschlüsse": "Raccords",
    "Anschlüsse an der Stütze": "Raccords sur [Stütze:le]",
    "Eine Verbindung aus diesem Projekt, die an einer Stütze sitzt":
        "Un assemblage de ce [Projekt:sg] qui se trouve sur [Stütze:un]",
    "Noch kein Anschluss: Träger und Streben, die an dieser Stütze sitzen, hier dazunehmen.":
        (
            "Pas encore de raccord : ajouter ici [Träger:les] et les diagonales qui se trouvent "
            "sur cette [Stütze:sg]."),
    (
        "Noch keine Verbindung an einer Stütze: zuerst etwa ein Fahnenblech oder einen "
        "Rahmenknoten anlegen."):
        (
            "Pas encore d’assemblage sur [Stütze:un] : créer d’abord par exemple [Fahnenblech:un] "
            "ou [Rahmenknoten:un]."),
    "Ob die Stütze über dem Knoten weitergeht": "Si [Stütze:le] continue au-dessus [Knoten:du]",
    "Wie hoch ihre Achse sitzt, nach oben positiv":
        "À quelle hauteur se trouve son [Achse:sg], positif vers le haut",
    "Wo sie an der Stütze sitzt": "Où il se trouve sur [Stütze:le]",
    "{n} {n:Anschluss|Anschlüsse}": "{n} {n:raccord|raccords}",
    "{stuetze}, {n} {n:Anschluss|Anschlüsse}": "{stuetze}, {n} {n:raccord|raccords}",
    "Welche Seite des Rohrs in der Ebene des Blechs liegt":
        "Quel côté [Rohr:du] est dans le plan [Blech:du]",
    "Der Stahl des Rohrs": "L’acier [Rohr:du]",
    "Wo die Unterkante der Fussplatte liegt, im Mass der Höhen des Knotens":
        "Où se trouve la face inférieure [Fussplatte:du], mesurée comme les hauteurs [Knoten:du]",
    (
        "Sitzen gleich über der Fussplatte Streben oder Träger? Ein Stahlknoten fasst sie "
        "zusammen, und was unter ihm in der Stütze bleibt, geht in diesen Fuss: je Kombination des"
        " Knotens eine hier."):
        (
            "Y a-t-il des diagonales ou [Träger:des] juste au-dessus [Fussplatte:du] ? [Knoten:Un]"
            " en acier les réunit, et ce qui reste dessous dans [Stütze:le] va dans ce pied : une "
            "combinaison ici pour chacune [Knoten:du]."),
    "Der Stahlknoten, dessen Stütze in diesem Fuss steht – leer: keiner":
        "[Knoten:Le] en acier dont [Stütze:le] repose sur ce pied – vide : aucun",
    "Kein Stahlknoten gewählt – der Fuss rechnet nur seine eigenen Kombinationen.":
        "[Knoten:Aucun] en acier choisi – le pied ne calcule que ses propres combinaisons.",
    "Noch kein Stahlknoten im Projekt.": "Pas encore [Knoten:de] en acier.",
    "Aus dem Stahl­knoten": "Depuis [Knoten:le] en acier",
    "Kombinationen aus dem Stahlknoten": "Combinaisons issues [Knoten:du] en acier",
    "kein Stahlknoten": "[Knoten:aucun] en acier",
    "An welchem Ende": "À quelle extrémité",
    "Das Ende, an dem sie wirken": "L’extrémité où elles agissent",
    "Das Ende, das alle Kräfte aufnimmt": "L’extrémité qui reprend toutes les forces",
    "Das Teil, an dem es anliegt": "La pièce qu’elle touche",
    "Das Teil, an dessen Kanten geschweisst wird": "La pièce soudée le long de ses [Kante:pl]",
    "Das Teil, in dessen Mass die Schrauben sitzen":
        "La pièce sur laquelle on mesure la place des [Schraube:pl]",
    "Die Dicke der Kehlnähte": "L’épaisseur des [Kehlnaht:pl]",
    "Die Dicke des Blechs": "L’épaisseur [Blech:du]",
    "Fuge löschen": "Supprimer la liaison",
    "Fuge {n}": "Liaison {n}",
    "Fugen": "Liaisons",
    "Gebohrt": "Percé",
    "Halt und Kräfte": "Maintien et forces",
    "Ihr Abstand längs": "Leur distance en long",
    "Ihr Abstand quer": "Leur distance en travers",
    "In welcher Kombination sie wirkt": "Dans quelle combinaison elle agit",
    "Kraft löschen": "Supprimer la force",
    "Kraft {n}": "Force {n}",
    "Moment dazu, mit Zug unten positiv": "[Moment:Sg] qui va avec, positif avec traction en bas",
    "Moment quer dazu": "[Moment:Sg] perpendiculaire",
    "Moment, das das Teil verdreht": "[Moment:Sg] qui tord la pièce",
    "Noch kein Teil: zuerst die Stütze oder den Träger, dann, was daran hängt.":
        "Pas encore de pièce : d’abord [Stütze:le] ou [Träger:le], puis ce qui s’y attache.",
    "Noch keine Fuge: je zwei Teile, die sich berühren, mit Nähten oder Schrauben verbinden.":
        (
            "Pas encore de liaison : relier deux à deux les pièces qui se touchent par des "
            "[Naht:pl] ou des [Schraube:pl]."),
    "Nähte und Schrauben": "[Naht:Pl] et [Schraube:pl]",
    "Quer zu seiner Achse, ungedreht senkrecht":
        "Perpendiculairement à son [Achse:sg], verticale si elle n’est pas tournée",
    "Querkraft in der Höhe des Querschnitts, nach unten positiv":
        "[Querkraft:Sg] dans la hauteur [Querschnitt:du], positif vers le bas",
    "Querkraft quer dazu": "[Querkraft:Sg] perpendiculaire",
    "Setzt eine Stütze, ein Blech und einen schrägen Träger ein":
        "Insère [Stütze:un], [Blech:un] et [Träger:un] inclinée",
    "So weit vor dem Ende gelten die Kräfte, etwa bis zum Gelenk":
        "Les forces valent à cette distance avant l’extrémité, par exemple jusqu’à [Gelenk:le]",
    "Stahl der Bleche": "Acier des [Blech:pl]",
    "Stahl der Stäbe": "Acier des [Stab:pl]",
    "Stäbe und Bleche": "[Stab:Pl] et [Blech:pl]",
    "Teil fehlt": "Pièce manquante",
    "Teil löschen": "Supprimer la pièce",
    "Um die eigene Achse gedreht": "Tournée autour de son [Achse:sg]",
    "V, N und M der Kombinationen": "V, N et M des combinaisons",
    "Vom Anfang bis zum Ende seiner Achse": "Du début à la fin de son [Achse:sg]",
    "Vom Anfang des ersten Teils bis zur Mitte der Schrauben":
        "Du début de la première pièce au centre des [Schraube:pl]",
    "Was an einem anderen Ende wirkt": "Ce qui agit à une autre extrémité",
    "Wie dieses Teil heisst": "Le nom de cette pièce",
    "Wie steil es steigt: 0° liegt es, 90° steht es":
        "Combien elle monte : à 0° elle est couchée, à 90° debout",
    "Wie viele Schrauben längs hintereinander stehen":
        "Combien de [Schraube:pl] se suivent en long",
    "Wie weit die Mitte der Schrauben neben der Achse liegt":
        "De combien le centre des [Schraube:pl] est à côté de [Achse:le]",
    "Wo diese Kraft angreift": "Où agit cette force",
    "Wo er gehalten ist und was an ihm wirkt": "Où il est tenu et ce qui agit sur lui",
    "Wo seine Achse anfängt, nach oben": "Où commence son [Achse:sg], vers le haut",
    "Wo seine Achse anfängt, nach rechts": "Où commence son [Achse:sg], vers la droite",
    "Wo seine Achse anfängt, vom Betrachter weg":
        "Où commence son [Achse:sg], en s’éloignant de l’observateur",
    "Wodurch die Schrauben im ersten Teil gehen":
        "Ce que [Schraube:les] traversent dans la première pièce",
    "Wohin es im Grundriss zeigt: 0° nach rechts, 90° vom Betrachter weg":
        "Où elle pointe en plan : 0° vers la droite, 90° en s’éloignant de l’observateur",
    "Womit die zwei Teile zusammenhalten": "Ce qui tient les deux pièces ensemble",
    "Woraus dieses Teil ist": "En quoi est cette pièce",
    "hängt an": "tient à",
    "nichts gehalten": "rien de tenu",
    "noch keine Fuge": "pas encore de liaison",
    "{n} {n:Fuge|Fugen}": "{n} {n:liaison|liaisons}",
    "{n} {n:Teil|Teile}": "{n} {n:pièce|pièces}",
    "{n} {n:Teil|Teile}, {m} {m:Fuge|Fugen}": "{n} {n:pièce|pièces}, {m} {m:liaison|liaisons}",
    "{teil} hält": "{teil} tient",
    "– noch kein Teil –": "– pas encore de pièce –",
    "Mit einem Beispiel beginnen": "Commencer par [Beispiel:un]",
    "Der Baustahl aller Bleche dieses Knotens": "L’acier de toutes les [Blech:pl] [Knoten:du]",
    "Der Baustahl aller Stäbe dieses Knotens": "L’acier de toutes les [Stab:pl] [Knoten:du]",
    "Teile|knoten": "Pièces",
}
