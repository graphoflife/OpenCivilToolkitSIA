# Die Sätze aus web/js/vb*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Ansicht und Schnitt": "[Ansicht:Sg] e [Schnitt:sg]",
    "Ansicht und Schnitt der Verbindung {name}":
        "[Ansicht:Sg] e [Schnitt:sg] del collegamento {name}",
    "Masse in mm.": "Dimensioni in mm.",
    "Anzahl Bleche": "Numero di [Blech:pl]",
    "Das Holz, das angeschlossen wird": "[Holz:Il] che viene collegato",
    "Der Durchmesser der Stabdübel": "Il diametro [Stabdübel:dei]",
    "Der Stahl der Bleche": "L’acciaio [Blech:dei]",
    "Gegen Querzug": "Contro [Querzug:il]",
    "Produkt und Datenblatt, aus denen der Widerstand kommt":
        "Prodotto e scheda tecnica da cui proviene [Widerstand:il]",
    "Was das Holz gegen Aufreissen quer zur Faser hält":
        "Ciò che impedisce [Holz:al] di fendersi perpendicolarmente alla fibratura",
    "Wie viele Bleche im Holz stecken": "Quante [Blech:pl] si trovano [Holz:nel]",
    "Wo die Schlitze in der Breite liegen": "Dove si trovano gli intagli nella larghezza",
    "Der Beton unter der Stütze": "[Beton:Il] sotto [Stütze:il]",
    "Der Stahl der Fussplatte und der Knagge": "L’acciaio [Fussplatte:del] e [Knagge:del]",
    "Der Stahl der Stütze": "L’acciaio [Stütze:del]",
    "Druck in die Platte": "Compressione [Fussplatte:nel]",
    "In welcher Richtung die Querkraft wirkt": "In quale direzione agisce [Querkraft:il]",
    "Richtung von V": "Direzione di V",
    "Was V hält": "Che cosa tiene V",
    "Wie der Druck der Stütze in die Fussplatte geht":
        "Come la compressione [Stütze:del] passa [Fussplatte:nel]",
    "Wie die Querkraft in den Beton kommt": "Come [Querkraft:il] passa [Beton:nel]",
    "Das System, dessen Stabenden Kombinationen dieser Verbindung geben – leer: keines":
        (
            "Il sistema le cui estremità [Stab:dei] danno combinazioni di questo collegamento – "
            "vuoto: nessuno"),
    "Die Kräfte stehen da, sobald die Verbindung rechnet.":
        "Le forze compaiono non appena il collegamento si calcola.",
    (
        "Je Kombination der Tragsicherheit die Kräfte an den gewählten Stabenden. Jede ist eine "
        "Kombination dieser Verbindung, neben denen von Hand; gezeigt wird die massgebende."):
        (
            "Per ogni combinazione di [Tragsicherheit:sg], le forze alle estremità scelte "
            "[Stab:dei]. Ognuna è una combinazione di questo collegamento, accanto a quelle "
            "inserite a mano; è mostrata quella determinante."),
    "Kein System gewählt – die Verbindung rechnet nur ihre eigenen Kombinationen.":
        "Nessun sistema scelto – il collegamento calcola solo le proprie combinazioni.",
    "Kombinationen aus dem Balkensystem": "Combinazioni [Balkensystem:dal]",
    "Stabende": "Estremità [Stab:del]",
    "Stossartig": "Urto",
    (
        "Wo sitzt diese Verbindung? Ein Klick auf einen Kreis nimmt das Stabende dazu, noch einer "
        "nimmt es weg. Mehrere, wenn derselbe Anschluss mehrmals vorkommt."):
        (
            "Dove si trova questo collegamento? Un clic su un cerchio aggiunge l’estremità "
            "[Stab:del], un secondo la toglie. Più di una, se lo stesso collegamento si ripete."),
    (
        "das Gelenk der Verbindung liegt im Knoten des Systems. Trägt sie kein Moment, braucht der"
        " Stab dort ein Gelenk oder ein freies Lager; sonst rechnet sie nicht und sagt, wie gross "
        "das Moment ist"):
        (
            "[Gelenk:il] del collegamento si trova [Knoten:nel] del sistema. Se non porta "
            "[Moment:nessun], lì serve [Gelenk:un] [Stab:nel] o [Auflager:un] libero; altrimenti non "
            "si calcola e dice quanto vale [Moment:il]"),
    "gilt nur für eine Kombination von Hand": "vale solo per una combinazione inserita a mano",
    "längs des Stegs, beim Stützenfuss je nach Wahl auch längs der Flansche":
        "lungo [Steg:il]; per [Stützenfuss:il], a scelta anche lungo [Flansch:i]",
    "nur die der Tragsicherheit, auch die, die sich selbst bilden":
        "solo quelle di [Tragsicherheit:sg], anche quelle che si formano da sole",
    (
        "vom Knoten in den Stab hinein geschaut, unten ist die gestrichelte Faser: M mit Zug unten"
        " positiv"):
        (
            "visto [Knoten:dal] verso l’interno [Stab:del], con la fibra tratteggiata in basso: M "
            "positivo con trazione in basso"),
    "{stab} – gelöscht": "{stab} – eliminata",
    (
        "der Schnitt gleich neben dem Knoten. Es zählen nur die Kräfte dieses Stabs, nicht, was "
        "sonst am Knoten zieht oder drückt"):
        (
            "il punto subito accanto [Knoten:al]. Contano solo le forze di questa [Stab:sg], non "
            "ciò che altrimenti tira o spinge [Knoten:nel]"),
    "Auf einer oder auf beiden Seiten des Blechs": "Su un lato o su entrambi i lati [Blech:del]",
    "Der Stahl des Gurts oder der Stütze, an die das Blech geschweisst ist":
        "L’acciaio del corrente o [Stütze:del] a cui è saldata [Blech:il]",
    "Der Stahl des Stabs": "L’acciaio [Stab:del]",
    "Der Winkel, seine Masse nach der Tabelle":
        "[Winkelprofil:Il], le sue dimensioni secondo la tabella",
    "Schenkel am Blech": "Lato contro [Blech:il]",
    "Was angeschlossen wird": "Che cosa si collega",
    "Welcher Schenkel am Blech liegt": "Quale lato è contro [Blech:il]",
    "Worauf die Kraft des Stabs liegt": "Dove passa la forza [Stab:del]",
    "Woran die Platte geschraubt ist": "A che cosa è imbullonata [Stirnplatte:il]",
    "Was am Ende des Trägers wegfällt": "Che cosa viene tolto all’estremità [Träger:del]",
    "keine|ausklinkung": "nessuna",
    "Auf einer oder auf beiden Seiten des Trägerstegs":
        "Su uno o su entrambi i lati [Steg:del] [Träger:del]",
    "Schenkel am Träger": "Lato contro [Träger:il]",
    "Welcher Schenkel am Trägersteg liegt": "Quale lato è contro [Steg:il] [Träger:del]",
    "Woran die Winkel geschraubt sind": "A che cosa sono bullonati [Winkelprofil:i]",
    "Der Stahl der Winkel": "[Baustahl:Il] [Winkelprofil:dei]",
    "Der Durchmesser der Bolzen": "Il diametro [Schraube:dei]",
    "Die Festigkeitsklasse der Bolzen": "[Festigkeitsklasse:Il] [Schraube:dei]",
    "Lage der Reihen": "Posizione dei ranghi",
    "Wie hoch die Reihen im Holz sitzen": "A quale altezza i ranghi si trovano [Holz:nel]",
    "Das Holz der Laschen": "[Holz:Il] [Lasche:dei]",
    "Anordnung": "Disposizione",
    "Das Holz, an dem der Stab endet": "Il [Holz:sg] a cui termina [Stab:il]",
    "Wie die Hölzer nebeneinander liegen": "Come i [Holz:pl] stanno affiancati",
    "Das Holz der Schwelle": "[Holz:Il] [Schwelle:del]",
    "Das Holz der Stütze": "[Holz:Il] [Stütze:del]",
    "Das Holz des Trägers": "[Holz:Il] [Träger:del]",
    "Das Holz unter dem Träger": "[Holz:Il] sotto [Träger:il]",
    "Ob sich das Holz stärker eindrücken darf": "Se [Holz:il] può schiacciarsi di più",
    "Ob und wo der Träger am Auflager ausgeklinkt ist":
        "Se e dove [Träger:il] è intagliata [Auflager:al]",
    "Querdruck": "[Querdruck:Sg]",
    "Worauf der Träger liegt": "Su che cosa poggia [Träger:il]",
    "Womit der Druck quer zur Faser gerechnet wird": "Con che cosa si calcola [Querdruck:il]",
    "Das Holz der Strebe": "[Holz:Il] [Druckstrebe:del]",
    "Das Holz des Gurts": "[Holz:Il] del corrente",
    "Wie oft der Gurt eingeschnitten ist": "Quanti intagli ha il corrente",
    "Das Gewinde der Anker": "La filettatura [Ankerschraube:dei]",
    "Der Betonstahl der Anker": "[Betonstahl:Il] [Ankerschraube:dei]",
    "Die Festigkeitsklasse der Anker": "[Festigkeitsklasse:Il] [Ankerschraube:dei]",
    "Im Beton": "[Beton:Nel]",
    "Wie die Anker ihren Zug an den Beton abgeben":
        "Come [Ankerschraube:i] trasmettono la loro trazione [Beton:al]",
    "Beton oben": "[Beton:Sg] superiore",
    "Beton unten": "[Beton:Sg] inferiore",
    "Der Betonstahl der Stäbe durch die Fuge": "[Betonstahl:Il] delle barre attraverso il giunto",
    "Der neuere Beton, über der Fuge": "Il [Beton:sg] più recente, sopra il giunto",
    "Der ältere Beton, unter der Fuge": "Il [Beton:sg] più vecchio, sotto il giunto",
    "Ob Stäbe quer durch die Fuge gehen": "Se delle barre attraversano il giunto",
    "Wie die Stäbe unter der Fuge enden": "Come terminano le barre sotto il giunto",
    "Wie rau der ältere Beton ist, wenn der neuere dazukommt":
        "Quanto è ruvido il [Beton:sg] più vecchio quando si getta il nuovo",
    "Wo die Stäbe in der Dicke stehen": "Dove si trovano le barre nello spessore",
    "Wo in der Dicke": "Dove nello spessore",
    "keine|fugenstaebe": "nessuna",
    "Ob sich an der Fuge ein Fliessgelenk bilden kann: dann muss der Stoss mehr halten":
        (
            "Se al giunto l’acciaio può deformarsi plasticamente: la sovrapposizione deve allora "
            "reggere di più"),
    "Der Beton unter dem Holz": "[Beton:Il] sotto [Holz:il]",
    "Der Stahl der Fussplatte": "L’acciaio [Fussplatte:del]",
    "Was das Holz hält": "Che cosa trattiene [Holz:il]",
    "Was das Holz gegen Schieben und Abheben hält":
        "Che cosa trattiene [Holz:il] contro [Gleiten:il] e il sollevamento",
    "Am Schubfeld": "[Schubfeld:Al]",
    "An den Flanschen": "[Flansch:Ai]",
    "Der Stahl der Rippen und Stegbleche": "L’acciaio [Steife:dei] e [Stegblech:dei]",
    "In der Stütze": "[Stütze:Nel]",
    "Nähte": "[Naht:Pl]",
    "Ob die Stütze auf der Höhe der Flansche Rippen hat":
        "Se [Stütze:il] ha [Steife:pl] all’altezza [Flansch:dei]",
    "Ob die Stütze über dem Träger weitergeht": "Se [Stütze:il] continua sopra [Träger:il]",
    "Wie die Flansche des Trägers angeschweisst sind": "Come sono saldate [Flansch:i] [Träger:del]",
    "Womit das Schubfeld verstärkt ist": "Con che cosa è rinforzato [Schubfeld:il]",
    "keine|rippen": "nessuno",
    "keine|stegbleche": "nessuno",
    "Über dem Träger": "Sopra [Träger:il]",
    "Der Stahl der Laschen": "La qualità d’acciaio [Lasche:dei]",
    "Ob auch innen am Flansch Laschen liegen":
        "Se ci sono [Lasche:pl] anche all’interno [Flansch:del]",
    "Was das Moment über den Stoss trägt": "Che cosa porta [Moment:il] attraverso il giunto",
    "Druck in der Fuge": "Compressione nel giunto",
    "Kontakt": "Contatto",
    "Wie der Druck von einem Stück ins andere geht":
        "Come la compressione passa da un pezzo all’altro",
    "Das Holz des Hauptträgers": "[Holz:Il] [Träger:del] principale",
    "Das Holz des Nebenträgers": "[Holz:Il] [Träger:del] secondaria",
    "Der Nenndurchmesser der Schrauben": "Il diametro nominale delle viti",
    "Stellung": "Posizione",
    "Wie die Schrauben zueinander stehen": "Come le viti stanno tra loro",
    "Woher kommt, was die Norm nicht sagt": "Da dove viene ciò che [Norm:il] non indica",
    "Der Durchmesser der Nägel": "Il diametro dei chiodi",
    "Im Holz": "[Holz:Nel]",
    "Ob das Holz vorgebohrt ist": "Se [Holz:il] è preforato",
    "Wie der Schaft der Nägel ist": "Com’è il gambo dei chiodi",
    "Was für ein Wert im Datenblatt steht": "Che tipo di valore indica la scheda tecnica",
    "Das Holz darunter": "[Holz:Il] sottostante",
    "Das Holz, das oben liegt": "[Holz:Il] posato sopra",
    "Wie viele Winkel das obere Holz halten":
        "Quanti [Winkelverbinder:pl] trattengono [Holz:il] superiore",
    "3D-Ansicht": "[Ansicht:Sg] 3D",
    "Schräg": "Obliqua",
    "Von oben": "Dall’alto",
    "Von vorn": "Di fronte",
    "Von der Seite": "Di lato",
    "Deckend": "Opaco",
    "Durchsichtig": "Trasparente",
    "Durch die verbundenen Teile hindurch sehen": "Vedere attraverso le parti collegate",
    "Aus welcher Richtung man blickt": "Da dove si guarda",
    "Dieser Browser kann das Bild nicht drehen: ihm fehlt WebGL.":
        "Questo browser non può girare l’immagine: gli manca WebGL.",
    "3D-Ansicht der Verbindung {name}": "[Ansicht:Sg] 3D del collegamento {name}",
    "Im Bild ziehen dreht, auch mit den Pfeiltasten.":
        "Trascinare l’immagine per girarla, anche con la tastiera.",
    "Der Beton unter der Lagerplatte": "[Beton:Il] sotto [Lagerplatte:il]",
    "Der Stahl der Lagerplatte": "L’acciaio [Lagerplatte:del]",
    "Der Beton der Konsole und der Stütze": "[Beton:Il] [Konsole:del] e [Stütze:del]",
    "Ende der Stäbe": "Fine delle barre",
    "Wie die Stäbe auf beiden Seiten enden": "Come finiscono le barre da entrambe le parti",
    "Der Beton des Trägers": "[Beton:Il] [Träger:del]",
    "Der Betonstahl der Stäbe und Bügel": "[Betonstahl:Il] delle barre e delle [Bügel:pl]",
    "Wie die Stäbe an der Stirne des Trägers enden":
        "Come finiscono le barre all’estremità [Träger:del]",
    "Wie die Stäbe vorn in der Nase enden": "Come finiscono le barre davanti nel dente",
    "Der Beton um die Bolzen": "[Beton:Il] attorno ai pioli",
    "Der Stahl des Blechs und der Ankerplatte": "L’acciaio [Blech:del] e [Ankerplatte:del]",
    "Ob ein Riss durch die Bolzen gehen kann": "Se [Riss:un] può passare per i pioli",
    "Zustand des Betons": "Stato [Beton:del]",
    "Der Beton des Köchers": "[Beton:Il] [Köcher:del]",
    "Wie die Flächen der Stütze und des Köchers sind":
        "Come sono le facce [Stütze:del] e [Köcher:del]",
    "{h} × {b}, {t} tief": "{h} × {b}, profondo {t}",
    "Am Knoten": "[Knoten:Al]",
    "Anschluss vom Knoten nehmen – die Verbindung bleibt im Projekt":
        "Togliere l’attacco [Knoten:dal] – il collegamento resta nel [Projekt:sg]",
    "Anschluss {n}": "Attacco {n}",
    "Anschlüsse": "Attacchi",
    "Anschlüsse an der Stütze": "Attacchi [Stütze:sul]",
    "Eine Verbindung aus diesem Projekt, die an einer Stütze sitzt":
        "Un collegamento di questo [Projekt:sg] che si trova su [Stütze:un]",
    "Noch kein Anschluss: Träger und Streben, die an dieser Stütze sitzen, hier dazunehmen.":
        (
            "Ancora nessun attacco: aggiungere qui [Träger:i] e le diagonali che si trovano su "
            "questo [Stütze:sg]."),
    (
        "Noch keine Verbindung an einer Stütze: zuerst etwa ein Fahnenblech oder einen "
        "Rahmenknoten anlegen."):
        (
            "Ancora nessun collegamento su [Stütze:un]: creare prima per esempio [Fahnenblech:un] "
            "o [Rahmenknoten:un]."),
    "Ob die Stütze über dem Knoten weitergeht": "Se [Stütze:il] continua sopra [Knoten:il]",
    "Wie hoch ihre Achse sitzt, nach oben positiv":
        "A che altezza si trova il suo [Achse:sg], positivo verso l’alto",
    "Wo sie an der Stütze sitzt": "Dove si trova [Stütze:sul]",
    "{n} {n:Anschluss|Anschlüsse}": "{n} {n:attacco|attacchi}",
    "{stuetze}, {n} {n:Anschluss|Anschlüsse}": "{stuetze}, {n} {n:attacco|attacchi}",
    "Welche Seite des Rohrs in der Ebene des Blechs liegt":
        "Quale lato [Rohr:del] è parallelo [Blech:al]",
    "Der Stahl des Rohrs": "L’acciaio [Rohr:del]",
    "Wo die Unterkante der Fussplatte liegt, im Mass der Höhen des Knotens":
        (
            "Dove si trova la faccia inferiore [Fussplatte:del], misurata come le altezze "
            "[Knoten:del]"),
    (
        "Sitzen gleich über der Fussplatte Streben oder Träger? Ein Stahlknoten fasst sie "
        "zusammen, und was unter ihm in der Stütze bleibt, geht in diesen Fuss: je Kombination des"
        " Knotens eine hier."):
        (
            "Ci sono diagonali o [Träger:pl] subito sopra [Fussplatte:il]? [Knoten:Un] in acciaio "
            "li riunisce, e ciò che sotto di esso resta [Stütze:nel] va in questo piede: una "
            "combinazione qui per ognuna [Knoten:del]."),
    "Der Stahlknoten, dessen Stütze in diesem Fuss steht – leer: keiner":
        "[Knoten:Il] in acciaio il cui [Stütze:sg] poggia su questo piede – vuoto: nessuno",
    "Kein Stahlknoten gewählt – der Fuss rechnet nur seine eigenen Kombinationen.":
        "[Knoten:Nessun] in acciaio scelto – il piede calcola solo le proprie combinazioni.",
    "Noch kein Stahlknoten im Projekt.": "Ancora [Knoten:nessun] in acciaio.",
    "Aus dem Stahl­knoten": "[Knoten:Dal] in acciaio",
    "Kombinationen aus dem Stahlknoten": "Combinazioni [Knoten:dal] in acciaio",
    "kein Stahlknoten": "[Knoten:nessun] in acciaio",
    "An welchem Ende": "A quale estremità",
    "Das Ende, an dem sie wirken": "L’estremità dove agiscono",
    "Das Ende, das alle Kräfte aufnimmt": "L’estremità che riceve tutte le forze",
    "Das Teil, an dem es anliegt": "Il pezzo che tocca",
    "Das Teil, an dessen Kanten geschweisst wird": "Il pezzo saldato lungo i suoi [Kante:pl]",
    "Das Teil, in dessen Mass die Schrauben sitzen":
        "Il pezzo su cui si misura la posizione dei [Schraube:pl]",
    "Der Baustahl aller Bleche dieses Knotens":
        "L’acciaio di tutte le [Blech:pl] di questo [Knoten:sg]",
    "Der Baustahl aller Stäbe dieses Knotens":
        "L’acciaio di tutte le [Stab:pl] di questo [Knoten:sg]",
    "Die Dicke der Kehlnähte": "Lo spessore dei [Kehlnaht:pl]",
    "Die Dicke des Blechs": "Lo spessore [Blech:del]",
    "Fuge löschen": "Elimina la giunzione",
    "Fuge {n}": "Giunzione {n}",
    "Fugen": "Giunzioni",
    "Gebohrt": "Forato",
    "Halt und Kräfte": "Tenuta e forze",
    "Ihr Abstand längs": "La loro distanza per il lungo",
    "Ihr Abstand quer": "La loro distanza di traverso",
    "In welcher Kombination sie wirkt": "In quale combinazione agisce",
    "Kraft löschen": "Elimina la forza",
    "Kraft {n}": "Forza {n}",
    "Moment dazu, mit Zug unten positiv": "[Moment:Sg] relativo, positivo con trazione in basso",
    "Moment quer dazu": "[Moment:Sg] perpendicolare",
    "Moment, das das Teil verdreht": "[Moment:Sg] che torce il pezzo",
    "Noch kein Teil: zuerst die Stütze oder den Träger, dann, was daran hängt.":
        "Ancora nessun pezzo: prima [Stütze:il] o [Träger:il], poi ciò che vi si attacca.",
    "Noch keine Fuge: je zwei Teile, die sich berühren, mit Nähten oder Schrauben verbinden.":
        (
            "Ancora nessuna giunzione: collegare a due a due i pezzi che si toccano con [Naht:pl] "
            "o [Schraube:pl]."),
    "Nähte und Schrauben": "[Naht:Pl] e [Schraube:pl]",
    "Quer zu seiner Achse, ungedreht senkrecht":
        "Perpendicolare al suo [Achse:sg], verticale se non è girato",
    "Querkraft in der Höhe des Querschnitts, nach unten positiv":
        "[Querkraft:Sg] nell’altezza [Querschnitt:del], positiva verso il basso",
    "Querkraft quer dazu": "[Querkraft:Sg] perpendicolare",
    "Setzt eine Stütze, ein Blech und einen schrägen Träger ein":
        "Inserisce [Stütze:un], [Blech:un] e [Träger:un] inclinata",
    "So weit vor dem Ende gelten die Kräfte, etwa bis zum Gelenk":
        "Le forze valgono a questa distanza prima dell’estremità, per esempio fino [Gelenk:al]",
    "Stahl der Bleche": "Acciaio delle [Blech:pl]",
    "Stahl der Stäbe": "Acciaio delle [Stab:pl]",
    "Stäbe und Bleche": "[Stab:Pl] e [Blech:pl]",
    "Teil fehlt": "Manca il pezzo",
    "Teil löschen": "Elimina il pezzo",
    "Um die eigene Achse gedreht": "Girato attorno al proprio [Achse:sg]",
    "V, N und M der Kombinationen": "V, N e M delle combinazioni",
    "Vom Anfang bis zum Ende seiner Achse": "Dall’inizio alla fine del suo [Achse:sg]",
    "Vom Anfang des ersten Teils bis zur Mitte der Schrauben":
        "Dall’inizio del primo pezzo al centro dei [Schraube:pl]",
    "Was an einem anderen Ende wirkt": "Ciò che agisce a un’altra estremità",
    "Wie dieses Teil heisst": "Come si chiama questo pezzo",
    "Wie steil es steigt: 0° liegt es, 90° steht es":
        "Quanto sale: a 0° è coricato, a 90° è in piedi",
    "Wie viele Schrauben längs hintereinander stehen":
        "Quanti [Schraube:pl] si susseguono per il lungo",
    "Wie weit die Mitte der Schrauben neben der Achse liegt":
        "Di quanto il centro dei [Schraube:pl] è accanto [Achse:al]",
    "Wo diese Kraft angreift": "Dove agisce questa forza",
    "Wo er gehalten ist und was an ihm wirkt": "Dove è tenuto e che cosa agisce su di esso",
    "Wo seine Achse anfängt, nach oben": "Dove comincia il suo [Achse:sg], verso l’alto",
    "Wo seine Achse anfängt, nach rechts": "Dove comincia il suo [Achse:sg], verso destra",
    "Wo seine Achse anfängt, vom Betrachter weg":
        "Dove comincia il suo [Achse:sg], lontano dall’osservatore",
    "Wodurch die Schrauben im ersten Teil gehen":
        "Che cosa attraversano [Schraube:i] nel primo pezzo",
    "Wohin es im Grundriss zeigt: 0° nach rechts, 90° vom Betrachter weg":
        "Dove punta visto dall’alto: 0° verso destra, 90° lontano dall’osservatore",
    "Womit die zwei Teile zusammenhalten": "Che cosa tiene insieme i due pezzi",
    "Woraus dieses Teil ist": "Di che cosa è fatto questo pezzo",
    "hängt an": "è attaccato a",
    "nichts gehalten": "niente di tenuto",
    "noch keine Fuge": "ancora nessuna giunzione",
    "{n} {n:Fuge|Fugen}": "{n} {n:giunzione|giunzioni}",
    "{n} {n:Teil|Teile}": "{n} {n:pezzo|pezzi}",
    "{n} {n:Teil|Teile}, {m} {m:Fuge|Fugen}": "{n} {n:pezzo|pezzi}, {m} {m:giunzione|giunzioni}",
    "{teil} hält": "{teil} tiene",
    "– noch kein Teil –": "– ancora nessun pezzo –",
    "Mit einem Beispiel beginnen": "Comincia con [Beispiel:un]",
    "Teile|knoten": "Pezzi",
}
