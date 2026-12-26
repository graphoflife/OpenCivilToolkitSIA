# Die Sätze aus web/js/vb*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Ansicht und Schnitt": "[Ansicht:Sg] and [Schnitt:sg]",
    "Ansicht und Schnitt der Verbindung {name}":
        "[Ansicht:Sg] and [Schnitt:sg] of the connection {name}",
    "Masse in mm.": "Dimensions in mm.",
    "Anzahl Bleche": "Number of [Blech:pl]",
    "Das Holz, das angeschlossen wird": "The [Holz:sg] that is connected",
    "Der Durchmesser der Stabdübel": "The diameter of the [Stabdübel:pl]",
    "Der Stahl der Bleche": "The steel of the [Blech:pl]",
    "Gegen Querzug": "Against [Querzug:sg]",
    "Produkt und Datenblatt, aus denen der Widerstand kommt":
        "Product and data sheet from which the [Widerstand:sg] is taken",
    "Was das Holz gegen Aufreissen quer zur Faser hält":
        "What holds the [Holz:sg] against splitting perpendicular to the grain",
    "Wie viele Bleche im Holz stecken": "How many [Blech:pl] are in the [Holz:sg]",
    "Wo die Schlitze in der Breite liegen": "Where the slots lie across the width",
    "Der Beton unter der Stütze": "The [Beton:sg] under the [Stütze:sg]",
    "Der Stahl der Fussplatte und der Knagge":
        "The steel of the [Fussplatte:sg] and the [Knagge:sg]",
    "Der Stahl der Stütze": "The steel of the [Stütze:sg]",
    "Druck in die Platte": "Compression into the [Fussplatte:sg]",
    "In welcher Richtung die Querkraft wirkt": "In which direction the [Querkraft:sg] acts",
    "Richtung von V": "Direction of V",
    "Was V hält": "What holds V",
    "Wie der Druck der Stütze in die Fussplatte geht":
        "How the compression of the [Stütze:sg] goes into the [Fussplatte:sg]",
    "Wie die Querkraft in den Beton kommt": "How the [Querkraft:sg] gets into the [Beton:sg]",
    "Das System, dessen Stabenden Kombinationen dieser Verbindung geben – leer: keines":
        "The system whose [Stab:sg] ends give combinations of this connection – empty: none",
    "Die Kräfte stehen da, sobald die Verbindung rechnet.":
        "The forces appear as soon as the connection computes.",
    (
        "Je Kombination der Tragsicherheit die Kräfte an den gewählten Stabenden. Jede ist eine "
        "Kombination dieser Verbindung, neben denen von Hand; gezeigt wird die massgebende."):
        (
            "For each combination of [Tragsicherheit:sg], the forces at the selected [Stab:sg] "
            "ends. Each is a combination of this connection, next to those entered by hand; the "
            "governing one is shown."),
    "Kein System gewählt – die Verbindung rechnet nur ihre eigenen Kombinationen.":
        "No system selected – the connection only computes its own combinations.",
    "Kombinationen aus dem Balkensystem": "Combinations from the [Balkensystem:sg]",
    "Stabende": "End of the [Stab:sg]",
    "Stossartig": "Impact",
    (
        "Wo sitzt diese Verbindung? Ein Klick auf einen Kreis nimmt das Stabende dazu, noch einer "
        "nimmt es weg. Mehrere, wenn derselbe Anschluss mehrmals vorkommt."):
        (
            "Where is this connection? A click on a circle adds the [Stab:sg] end, another click "
            "removes it. Several, if the same connection occurs more than once."),
    (
        "das Gelenk der Verbindung liegt im Knoten des Systems. Trägt sie kein Moment, braucht der"
        " Stab dort ein Gelenk oder ein freies Lager; sonst rechnet sie nicht und sagt, wie gross "
        "das Moment ist"):
        (
            "the [Gelenk:sg] of the connection lies at the [Knoten:sg] of the system. If it "
            "carries no [Moment:sg], the [Stab:sg] needs [Gelenk:a] or a free [Auflager:sg] there; "
            "otherwise it does not compute and says how large the [Moment:sg] is"),
    "gilt nur für eine Kombination von Hand": "applies only to a combination entered by hand",
    "längs des Stegs, beim Stützenfuss je nach Wahl auch längs der Flansche":
        (
            "along the [Steg:sg]; for the [Stützenfuss:sg], along the [Flansch:pl] too, depending "
            "on the choice"),
    "nur die der Tragsicherheit, auch die, die sich selbst bilden":
        "only those of [Tragsicherheit:sg], including those that form by themselves",
    (
        "vom Knoten in den Stab hinein geschaut, unten ist die gestrichelte Faser: M mit Zug unten"
        " positiv"):
        (
            "seen from the [Knoten:sg] into the [Stab:sg], with the dashed fibre at the bottom: M "
            "positive with tension at the bottom"),
    "{stab} – gelöscht": "{stab} – deleted",
    (
        "der Schnitt gleich neben dem Knoten. Es zählen nur die Kräfte dieses Stabs, nicht, was "
        "sonst am Knoten zieht oder drückt"):
        (
            "the place right next to the [Knoten:sg]. Only the forces of this [Stab:sg] count, not"
            " whatever else pulls or pushes at the [Knoten:sg]"),
    "Auf einer oder auf beiden Seiten des Blechs": "On one or on both sides of the [Blech:sg]",
    "Der Stahl des Gurts oder der Stütze, an die das Blech geschweisst ist":
        "The steel of the chord or the [Stütze:sg] to which the [Blech:sg] is welded",
    "Der Stahl des Stabs": "The steel of the [Stab:sg]",
    "Der Winkel, seine Masse nach der Tabelle":
        "The [Winkelprofil:sg], its dimensions from the table",
    "Schenkel am Blech": "Leg against the [Blech:sg]",
    "Was angeschlossen wird": "What is connected",
    "Welcher Schenkel am Blech liegt": "Which leg lies against the [Blech:sg]",
    "Worauf die Kraft des Stabs liegt": "On what the force of the [Stab:sg] lies",
    "Woran die Platte geschraubt ist": "What the [Stirnplatte:sg] is bolted to",
    "Was am Ende des Trägers wegfällt": "What is cut away at the end of the [Träger:sg]",
    "keine|ausklinkung": "none",
    "Auf einer oder auf beiden Seiten des Trägerstegs":
        "On one or both sides of the [Steg:sg] of the [Träger:sg]",
    "Schenkel am Träger": "Leg against the [Träger:sg]",
    "Welcher Schenkel am Trägersteg liegt":
        "Which leg lies against the [Steg:sg] of the [Träger:sg]",
    "Woran die Winkel geschraubt sind": "What the [Winkelprofil:pl] are bolted to",
    "Der Stahl der Winkel": "The [Baustahl:sg] of the [Winkelprofil:pl]",
    "Der Durchmesser der Bolzen": "The diameter of the [Schraube:pl]",
    "Die Festigkeitsklasse der Bolzen": "The [Festigkeitsklasse:sg] of the [Schraube:pl]",
    "Lage der Reihen": "Position of the rows",
    "Wie hoch die Reihen im Holz sitzen": "How high the rows sit in the [Holz:sg]",
    "Das Holz der Laschen": "The [Holz:sg] of the [Lasche:pl]",
    "Anordnung": "Arrangement",
    "Das Holz, an dem der Stab endet": "The [Holz:sg] at which the [Stab:sg] ends",
    "Wie die Hölzer nebeneinander liegen": "How the [Holz:pl] lie side by side",
    "Das Holz der Schwelle": "The [Holz:sg] of the [Schwelle:sg]",
    "Das Holz der Stütze": "The [Holz:sg] of the [Stütze:sg]",
    "Das Holz des Trägers": "The [Holz:sg] of the [Träger:sg]",
    "Das Holz unter dem Träger": "The [Holz:sg] under the [Träger:sg]",
    "Ob sich das Holz stärker eindrücken darf": "Whether the [Holz:sg] may be indented more",
    "Ob und wo der Träger am Auflager ausgeklinkt ist":
        "Whether and where the [Träger:sg] is notched at the [Auflager:sg]",
    "Querdruck": "[Querdruck:Sg]",
    "Worauf der Träger liegt": "What the [Träger:sg] rests on",
    "Womit der Druck quer zur Faser gerechnet wird": "What the [Querdruck:sg] is calculated with",
    "Das Holz der Strebe": "The [Holz:sg] of the [Druckstrebe:sg]",
    "Das Holz des Gurts": "The [Holz:sg] of the chord",
    "Wie oft der Gurt eingeschnitten ist": "How many times the chord is cut",
    "Das Gewinde der Anker": "The thread of the [Ankerschraube:pl]",
    "Der Betonstahl der Anker": "The [Betonstahl:sg] of the [Ankerschraube:pl]",
    "Die Festigkeitsklasse der Anker": "The [Festigkeitsklasse:sg] of the [Ankerschraube:pl]",
    "Im Beton": "In the [Beton:sg]",
    "Wie die Anker ihren Zug an den Beton abgeben":
        "How the [Ankerschraube:pl] pass their tension on to the [Beton:sg]",
    "Beton oben": "Upper [Beton:sg]",
    "Beton unten": "Lower [Beton:sg]",
    "Der Betonstahl der Stäbe durch die Fuge": "The [Betonstahl:sg] of the bars through the joint",
    "Der neuere Beton, über der Fuge": "The newer [Beton:sg], above the joint",
    "Der ältere Beton, unter der Fuge": "The older [Beton:sg], below the joint",
    "Ob Stäbe quer durch die Fuge gehen": "Whether bars go across the joint",
    "Wie die Stäbe unter der Fuge enden": "How the bars end below the joint",
    "Wie rau der ältere Beton ist, wenn der neuere dazukommt":
        "How rough the older [Beton:sg] is when the newer one is cast",
    "Wo die Stäbe in der Dicke stehen": "Where the bars stand in the thickness",
    "Wo in der Dicke": "Where in the thickness",
    "keine|fugenstaebe": "none",
    "Ob sich an der Fuge ein Fliessgelenk bilden kann: dann muss der Stoss mehr halten":
        "Whether the steel at the joint can deform plastically: the lap must then hold more",
    "Der Beton unter dem Holz": "The [Beton:sg] under the [Holz:sg]",
    "Der Stahl der Fussplatte": "The steel of the [Fussplatte:sg]",
    "Was das Holz hält": "What holds the [Holz:sg]",
    "Was das Holz gegen Schieben und Abheben hält":
        "What holds the [Holz:sg] against [Gleiten:sg] and uplift",
    "Am Schubfeld": "At the [Schubfeld:sg]",
    "An den Flanschen": "At the [Flansch:pl]",
    "Der Stahl der Rippen und Stegbleche": "The steel of the [Steife:pl] and [Stegblech:pl]",
    "In der Stütze": "In the [Stütze:sg]",
    "Nähte": "[Naht:Pl]",
    "Ob die Stütze auf der Höhe der Flansche Rippen hat":
        "Whether the [Stütze:sg] has [Steife:pl] level with the [Flansch:pl]",
    "Ob die Stütze über dem Träger weitergeht":
        "Whether the [Stütze:sg] continues above the [Träger:sg]",
    "Wie die Flansche des Trägers angeschweisst sind":
        "How the [Flansch:pl] of the [Träger:sg] are welded on",
    "Womit das Schubfeld verstärkt ist": "What strengthens the [Schubfeld:sg]",
    "keine|rippen": "none",
    "keine|stegbleche": "none",
    "Über dem Träger": "Above the [Träger:sg]",
    "Ob auch innen am Flansch Laschen liegen":
        "Whether there are also [Lasche:pl] inside the [Flansch:sg]",
    "Was das Moment über den Stoss trägt": "What carries the [Moment:sg] across the splice",
    "Der Stahl der Laschen": "The steel quality of the [Lasche:pl]",
    "Druck in der Fuge": "Compression at the splice",
    "Kontakt": "Contact",
    "Wie der Druck von einem Stück ins andere geht":
        "How the compression passes from one piece to the other",
    "Das Holz des Hauptträgers": "The [Holz:sg] of the main [Träger:sg]",
    "Das Holz des Nebenträgers": "The [Holz:sg] of the secondary [Träger:sg]",
    "Der Nenndurchmesser der Schrauben": "The nominal diameter of the screws",
    "Stellung": "Position",
    "Wie die Schrauben zueinander stehen": "How the screws stand to each other",
    "Woher kommt, was die Norm nicht sagt":
        "Where the values come from that the [Norm:sg] does not give",
    "Der Durchmesser der Nägel": "The diameter of the nails",
    "Im Holz": "In the [Holz:sg]",
    "Ob das Holz vorgebohrt ist": "Whether the [Holz:sg] is predrilled",
    "Wie der Schaft der Nägel ist": "What the shank of the nails is like",
    "Was für ein Wert im Datenblatt steht": "What kind of value the data sheet gives",
    "Das Holz darunter": "The [Holz:sg] below",
    "Das Holz, das oben liegt": "The [Holz:sg] lying on top",
    "Wie viele Winkel das obere Holz halten":
        "How many [Winkelverbinder:pl] hold the upper [Holz:sg]",
    "3D-Ansicht": "3D [Ansicht:sg]",
    "Schräg": "Oblique",
    "Von oben": "From above",
    "Von vorn": "From the front",
    "Von der Seite": "From the side",
    "Deckend": "Opaque",
    "Durchsichtig": "See-through",
    "Durch die verbundenen Teile hindurch sehen": "See through the connected parts",
    "Aus welcher Richtung man blickt": "Which way you are looking",
    "Im Bild ziehen dreht, auch mit den Pfeiltasten.":
        "Drag the picture to turn it, or use the arrow keys.",
    "Dieser Browser kann das Bild nicht drehen: ihm fehlt WebGL.":
        "This browser cannot turn the picture: it lacks WebGL.",
    "3D-Ansicht der Verbindung {name}": "3D [Ansicht:sg] of the connection {name}",
    "Der Beton unter der Lagerplatte": "The [Beton:sg] under the [Lagerplatte:sg]",
    "Der Stahl der Lagerplatte": "The steel of the [Lagerplatte:sg]",
    "Der Beton der Konsole und der Stütze":
        "The [Beton:sg] of the [Konsole:sg] and the [Stütze:sg]",
    "Ende der Stäbe": "End of the bars",
    "Wie die Stäbe auf beiden Seiten enden": "How the bars end on both sides",
    "Der Beton des Trägers": "The [Beton:sg] of the [Träger:sg]",
    "Der Betonstahl der Stäbe und Bügel": "The [Betonstahl:sg] of the bars and [Bügel:pl]",
    "Wie die Stäbe an der Stirne des Trägers enden":
        "How the bars end at the end face of the [Träger:sg]",
    "Wie die Stäbe vorn in der Nase enden": "How the bars end at the front of the nib",
    "Der Beton um die Bolzen": "The [Beton:sg] around the studs",
    "Der Stahl des Blechs und der Ankerplatte":
        "The steel of the [Blech:sg] and of the [Ankerplatte:sg]",
    "Ob ein Riss durch die Bolzen gehen kann": "Whether a [Riss:sg] can run through the studs",
    "Zustand des Betons": "Condition of the [Beton:sg]",
    "Der Beton des Köchers": "The [Beton:sg] of the [Köcher:sg]",
    "Wie die Flächen der Stütze und des Köchers sind":
        "What the faces of the [Stütze:sg] and of the [Köcher:sg] are like",
    "{h} × {b}, {t} tief": "{h} × {b}, {t} deep",
    "Am Knoten": "At the joint",
    "Anschluss vom Knoten nehmen – die Verbindung bleibt im Projekt":
        "Take the attachment off the joint – the connection stays in the [Projekt:sg]",
    "Anschluss {n}": "Attachment {n}",
    "Anschlüsse": "Attachments",
    "Anschlüsse an der Stütze": "Attachments on the [Stütze:sg]",
    "Eine Verbindung aus diesem Projekt, die an einer Stütze sitzt":
        "A connection from this [Projekt:sg] that sits on [Stütze:a]",
    "Noch kein Anschluss: Träger und Streben, die an dieser Stütze sitzen, hier dazunehmen.":
        "No attachment yet: add the [Träger:pl] and braces that sit on this [Stütze:sg] here.",
    (
        "Noch keine Verbindung an einer Stütze: zuerst etwa ein Fahnenblech oder einen "
        "Rahmenknoten anlegen."):
        (
            "No connection on [Stütze:a] yet: first create for instance [Fahnenblech:a] or "
            "[Rahmenknoten:a]."),
    "Ob die Stütze über dem Knoten weitergeht": "Whether the [Stütze:sg] continues above the joint",
    "Wie hoch ihre Achse sitzt, nach oben positiv":
        "How high its [Achse:sg] sits, positive upwards",
    "Wo sie an der Stütze sitzt": "Where it sits on the [Stütze:sg]",
    "{n} {n:Anschluss|Anschlüsse}": "{n} {n:attachment|attachments}",
    "{stuetze}, {n} {n:Anschluss|Anschlüsse}": "{stuetze}, {n} {n:attachment|attachments}",
    "Welche Seite des Rohrs in der Ebene des Blechs liegt":
        "Which side of the [Rohr:sg] lies in the plane of the [Blech:sg]",
    "Der Stahl des Rohrs": "The steel of the [Rohr:sg]",
    (
        "Sitzen gleich über der Fussplatte Streben oder Träger? Ein Stahlknoten fasst sie "
        "zusammen, und was unter ihm in der Stütze bleibt, geht in diesen Fuss: je Kombination des"
        " Knotens eine hier."):
        (
            "Are there braces or [Träger:pl] just above the [Fussplatte:sg]? A steel joint groups "
            "them, and what remains in the [Stütze:sg] below it goes into this base: one here for "
            "each combination of the [Knoten:sg]."),
    "Der Stahlknoten, dessen Stütze in diesem Fuss steht – leer: keiner":
        "The steel joint whose [Stütze:sg] stands on this base – empty: none",
    "Wo die Unterkante der Fussplatte liegt, im Mass der Höhen des Knotens":
        (
            "Where the underside of the [Fussplatte:sg] lies, measured like the heights of the "
            "[Knoten:sg]"),
    "Kein Stahlknoten gewählt – der Fuss rechnet nur seine eigenen Kombinationen.":
        "No steel joint selected – the base only calculates its own combinations.",
    "Noch kein Stahlknoten im Projekt.": "No steel joint yet.",
    "Aus dem Stahl­knoten": "From the steel joint",
    "Kombinationen aus dem Stahlknoten": "Combinations from the steel joint",
    "kein Stahlknoten": "no steel joint",
    "An welchem Ende": "At which end",
    "Das Ende, an dem sie wirken": "The end at which they act",
    "Das Ende, das alle Kräfte aufnimmt": "The end that takes all the forces",
    "Das Teil, an dem es anliegt": "The part it touches",
    "Das Teil, an dessen Kanten geschweisst wird": "The part welded along its [Kante:pl]",
    "Das Teil, in dessen Mass die Schrauben sitzen":
        "The part on which the [Schraube:pl] are set out",
    "Der Baustahl aller Bleche dieses Knotens": "The steel of all [Blech:pl] of this joint",
    "Der Baustahl aller Stäbe dieses Knotens": "The steel of all [Stab:pl] of this joint",
    "Die Dicke der Kehlnähte": "The thickness of the [Kehlnaht:pl]",
    "Die Dicke des Blechs": "The thickness of the [Blech:sg]",
    "Fuge löschen": "Delete fastening",
    "Fuge {n}": "Fastening {n}",
    "Fugen": "Fastenings",
    "Gebohrt": "Drilled",
    "Halt und Kräfte": "Held end and forces",
    "Ihr Abstand längs": "Their distance along",
    "Ihr Abstand quer": "Their distance across",
    "In welcher Kombination sie wirkt": "In which combination it acts",
    "Kraft löschen": "Delete force",
    "Kraft {n}": "Force {n}",
    "Moment dazu, mit Zug unten positiv":
        "[Moment:Sg] with it, positive with tension at the bottom",
    "Moment quer dazu": "[Moment:Sg] perpendicular to it",
    "Moment, das das Teil verdreht": "[Moment:Sg] that twists the part",
    "Noch kein Teil: zuerst die Stütze oder den Träger, dann, was daran hängt.":
        "No part yet: first the [Stütze:sg] or the [Träger:sg], then what is attached to it.",
    "Noch keine Fuge: je zwei Teile, die sich berühren, mit Nähten oder Schrauben verbinden.":
        (
            "No fastening yet: connect two parts that touch each other with [Naht:pl] or "
            "[Schraube:pl]."),
    "Nähte und Schrauben": "[Naht:Pl] and [Schraube:pl]",
    "Quer zu seiner Achse, ungedreht senkrecht":
        "Perpendicular to its [Achse:sg], vertical when not turned",
    "Querkraft in der Höhe des Querschnitts, nach unten positiv":
        "[Querkraft:Sg] in the depth of the [Querschnitt:sg], positive downwards",
    "Querkraft quer dazu": "[Querkraft:Sg] perpendicular to it",
    "Setzt eine Stütze, ein Blech und einen schrägen Träger ein":
        "Inserts a [Stütze:sg], a [Blech:sg] and an inclined [Träger:sg]",
    "So weit vor dem Ende gelten die Kräfte, etwa bis zum Gelenk":
        "The forces apply this far before the end, for example up to the [Gelenk:sg]",
    "Stahl der Bleche": "Steel of the [Blech:pl]",
    "Stahl der Stäbe": "Steel of the [Stab:pl]",
    "Stäbe und Bleche": "[Stab:Pl] and [Blech:pl]",
    "Teil fehlt": "Part missing",
    "Teil löschen": "Delete part",
    "Um die eigene Achse gedreht": "Turned about its own [Achse:sg]",
    "V, N und M der Kombinationen": "V, N and M of the combinations",
    "Vom Anfang bis zum Ende seiner Achse": "From the start to the end of its [Achse:sg]",
    "Vom Anfang des ersten Teils bis zur Mitte der Schrauben":
        "From the start of the first part to the centre of the [Schraube:pl]",
    "Was an einem anderen Ende wirkt": "What acts at another end",
    "Wie dieses Teil heisst": "What this part is called",
    "Wie steil es steigt: 0° liegt es, 90° steht es":
        "How steeply it rises: at 0° it lies, at 90° it stands",
    "Wie viele Schrauben längs hintereinander stehen":
        "How many [Schraube:pl] stand one behind the other lengthwise",
    "Wie weit die Mitte der Schrauben neben der Achse liegt":
        "How far the centre of the [Schraube:pl] lies beside the [Achse:sg]",
    "Wo diese Kraft angreift": "Where this force acts",
    "Wo er gehalten ist und was an ihm wirkt": "Where it is held and what acts on it",
    "Wo seine Achse anfängt, nach oben": "Where its [Achse:sg] starts, upwards",
    "Wo seine Achse anfängt, nach rechts": "Where its [Achse:sg] starts, to the right",
    "Wo seine Achse anfängt, vom Betrachter weg":
        "Where its [Achse:sg] starts, away from the viewer",
    "Wodurch die Schrauben im ersten Teil gehen":
        "What the [Schraube:pl] go through in the first part",
    "Wohin es im Grundriss zeigt: 0° nach rechts, 90° vom Betrachter weg":
        "Where it points in plan: 0° to the right, 90° away from the viewer",
    "Womit die zwei Teile zusammenhalten": "What holds the two parts together",
    "Woraus dieses Teil ist": "What this part is made of",
    "hängt an": "is attached to",
    "nichts gehalten": "nothing held",
    "noch keine Fuge": "no fastening yet",
    "{n} {n:Fuge|Fugen}": "{n} {n:fastening|fastenings}",
    "{n} {n:Teil|Teile}": "{n} {n:part|parts}",
    "{n} {n:Teil|Teile}, {m} {m:Fuge|Fugen}": "{n} {n:part|parts}, {m} {m:fastening|fastenings}",
    "{teil} hält": "{teil} holds",
    "– noch kein Teil –": "– no part yet –",
    "Mit einem Beispiel beginnen": "Start with [Beispiel:a]",
    "Teile|knoten": "Parts",
}
