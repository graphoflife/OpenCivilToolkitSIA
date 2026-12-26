# Die Sätze aus opencivil/projekt/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "'datenfassung' ist eine ganze Zahl ab 1, nicht {zahl}.":
        "« datenfassung » est un nombre entier à partir de 1, pas {zahl}.",
    "'projekte' muss eine Liste von Projekten sein.":
        "« projekte » doit être une liste de [Projekt:pl].",
    "'{f.name}' ist ein Schalter, true oder false – nicht {gelesen}.":
        "« {f.name} » est un interrupteur, true ou false – pas {gelesen}.",
    "'{f.name}' muss ein Text sein, nicht {gelesen}.":
        "« {f.name} » doit être un texte, pas {gelesen}.",
    "'{f.name}' muss eine Liste sein, nicht {gelesen}.":
        "« {f.name} » doit être une liste, pas {gelesen}.",
    "'{f.name}' muss eine Zahl sein, nicht {gelesen}.":
        "« {f.name} » doit être un nombre, pas {gelesen}.",
    "'{f.name}' muss eine Zuordnung sein, nicht {gelesen}.":
        "« {f.name} » doit être un dictionnaire, pas {gelesen}.",
    "'{f.name}' muss eine ganze Zahl sein, nicht {gelesen}.":
        "« {f.name} » doit être un nombre entier, pas {gelesen}.",
    (
        "'{sorte}' steht schon im Projekt. Eine Normsorte braucht es nur einmal – mehrere Platten "
        "verwenden dieselbe."):
        (
            "« {sorte} » figure déjà dans [Projekt:le]. [Sorte:Un] normalisée n’y est requise "
            "qu’une fois – plusieurs [Platte:pl] utilisent la même."),
    "3D-Balkensystem": "[Balkensystem:Sg] 3D",
    "Abrostung Δt": "[Abrostung:Sg] Δt",
    "Absenkung": "Abaissement",
    "Absenkungen": "Abaissements",
    "Abstand a": "Distance a",
    "Abstand der Anker s": "Entraxe [Anker:des] s",
    "Abstand der Punkte, an denen der Druckgurt seitlich gehalten ist":
        "Distance entre les points où la membrure comprimée est maintenue latéralement",
    "Abstand der Verankerung c_v": "Distance de [Verankerung:le] c_v",
    "Abstand der seitlichen Halterungen": "Distance entre les maintiens latéraux",
    "Anker": "[Anker:Sg]",
    "Ankerkraftbeiwert γ_A": "Coefficient de la force [Anker:du] γ_A",
    "Anteil Material": "Part de [Material:sg]",
    "Anteil aus der Tragsicherheit": "Part [Einwirkung:des] [Tragsicherheit:du]",
    "Anteil in Richtung 1": "Part dans la direction 1",
    "Anzahl": "Nombre",
    "Auflagerkraft V_d": "[Auflagerkraft:Sg] V_d",
    "Auflagerlänge a": "Longueur [Auflager:de] a",
    "Auflast": "[Auflast:Sg]",
    "Auflast q_Ed": "[Auflast:Sg] q_Ed",
    "Aussendurchmesser d_a": "Diamètre extérieur d_a",
    "Aussparung": "[Aussparung:Sg]",
    "Aussparung {a.kennung}": "[Aussparung:Sg] {a.kennung}",
    "Aussparungen": "[Aussparung:Pl]",
    "Balkensystem": "[Balkensystem:Sg]",
    "Beiwert m": "Coefficient m",
    "Beiwert q_h": "Coefficient q_h",
    "Beiwert ψ_2": "Coefficient ψ_2",
    "Bereich": "Zone",
    "Bereich {b.kennung}": "Zone {b.kennung}",
    "Bettung": "[Bettung:Sg]",
    "Bettung längs": "[Bettung:Sg] longitudinal",
    "Bettung quer": "[Bettung:Sg] transversal",
    "Bettung quer in y": "[Bettung:Sg] transversal en y",
    "Bettung quer in z": "[Bettung:Sg] transversal en z",
    "Biegewiderstand M_Rd": "[Biegewiderstand:Sg] M_Rd",
    "Blech A_p je Meter Breite": "[Blech:Sg] A_p par mètre de largeur",
    "Blechverbunddecke": "[Blechverbunddecke:Sg]",
    "Breite B": "Largeur B",
    "Breite b": "Largeur b",
    "Breite b_x": "Largeur b_x",
    "Breite b_y": "Largeur b_y",
    "Breite der Bänder": "Largeur des bandes",
    "Böschung": "[Böschung:Sg]",
    "Bügel": "[Bügel:Pl]",
    "Bügeldurchmesser": "Diamètre [Bügel:des]",
    "Bügelteilung": "[Teilung:Sg] [Bügel:des]",
    "Bügelteilung in x": "[Teilung:Sg] [Bügel:des] en x",
    "Bügelteilung in y": "[Teilung:Sg] [Bügel:des] en y",
    "Bügelzahl in y": "Nombre [Bügel:des] en y",
    "Darin steht kein Projekt – es braucht mindestens eines.":
        "Il ne contient [Projekt:aucun] – il en faut au moins un.",
    "Das Eigengewicht bekommen {faelle} – es gehört in einen Lastfall.":
        "[Eigengewicht:Le] est attribué à {faelle} – il appartient à un seul [Lastfall:sg].",
    "Das sieht nicht nach einem Projekt aus – keines der Felder {felder} ist vorhanden.":
        "Cela ne ressemble pas à [Projekt:un] – aucun des champs {felder} n’est présent.",
    (
        "Das {erstes}. und das {i}. Projekt heissen beide '{projekt.name}'. Jedes Projekt braucht "
        "seinen eigenen Namen."):
        (
            "[Projekt:Les] n° {erstes} et n° {i} s’appellent tous deux « {projekt.name} ». Chaque "
            "[Projekt:sg] a besoin de son propre nom."),
    "Decke": "[Decke:Sg]",
    "Decke '{self.name}'": "[Decke:Sg] « {self.name} »",
    "Der Nachweis '{nachweis.id}' gehoert zu keinem Bauteil.":
        "[Nachweis:Le] « {nachweis.id} » n’appartient à [Bauteil:aucun].",
    (
        "Der Name «{m.anzeigename}» ist zweimal vergeben. Materialnamen müssen eindeutig sein, "
        "sonst lässt sich im Bericht nicht erkennen, welches gemeint ist."):
        (
            "Le nom « {m.anzeigename} » est attribué deux fois. Les noms [Material:des] doivent "
            "être uniques, sinon on ne voit pas dans [Bericht:le] lequel est visé."),
    "Diagramm": "[Diagramm:Sg]",
    "Dichte ρ": "Masse volumique ρ",
    "Dicke b_w": "Épaisseur b_w",
    "Dicke d": "Épaisseur d",
    "Dicke der Teilschichten Δz_max": "Épaisseur des sous-couches Δz_max",
    "Dicke h": "Épaisseur h",
    "Dicke t_w": "Épaisseur t_w",
    "Die Beschreibung muss ein JSON-Objekt sein.": "La description doit être un objet JSON.",
    (
        "Die Datei lässt sich nicht in die Form von heute bringen: der Schritt von Datenfassung "
        "{von} zu {zu} scheitert an ihr ({art}: {fehler})."):
        (
            "[Datei:Le] ne peut pas être mis sous la forme actuelle : le passage de la version des"
            " données {von} à {zu} échoue ({art} : {fehler})."),
    "Die Linienlast {l.kennung} hat keine Länge.":
        "[Linienlast:Le] {l.kennung} n’a pas de longueur.",
    "Die Linienlast {l.kennung} liegt nicht waagrecht – das Werkzeug rechnet nur waagrechte.":
        (
            "[Linienlast:Le] {l.kennung} n’est pas horizontale – l’outil ne traite que les "
            "horizontales."),
    (
        "Die Mappe hat nicht die Datenfassung {DATENFASSUNG} – eine Datei einer älteren öffnet "
        "Mappe.oeffnen."):
        (
            "Le classeur n’a pas la version des données {DATENFASSUNG} – Mappe.oeffnen ouvre "
            "[Datei:un] d’une version antérieure."),
    (
        "Die Sicherung {sicherung} lässt sich nicht anlegen ({fehler.strerror}) – nichts "
        "geschrieben."):
        (
            "La sauvegarde {sicherung} ne peut pas être créée ({fehler.strerror}) – rien n’a été "
            "écrit."),
    (
        "Diese Datei stammt aus einer neueren Fassung des Werkzeugs: sie hat die Datenfassung "
        "{zahl}, diese Fassung liest bis {DATENFASSUNG}. Bitte das Werkzeug aktualisieren."):
        (
            "Ce [Datei:sg] provient d’une version plus récente de l’outil : il a la version des "
            "données {zahl}, cette version lit jusqu’à {DATENFASSUNG}. Veuillez mettre à jour "
            "l’outil."),
    "Druck negativ": "Compression négative",
    "Druckkraft": "[Druckkraft:Sg]",
    "Druckkraft N_Ed": "[Druckkraft:Sg] N_Ed",
    "Durchbiegung w": "[Durchbiegung:Sg] w",
    "Durchmesser": "Diamètre",
    "Durchmesser D": "Diamètre D",
    "Durchmesser d": "Diamètre d",
    "Durchstanzen": "[Durchstanzen:Sg]",
    "Dübel bis zum Momentennullpunkt": "[Dübel:Pl] jusqu’au point de [Moment:sg] nul",
    "E-Modul E": "[Elastizitätsmodul:Sg] E",
    "Eigengewicht": "[Eigengewicht:Sg]",
    "Ein Bauteil '{kennung}' gibt es im Aufbau nicht.":
        "Il n’y a [Bauteil:aucun] « {kennung} » dans l’assemblage.",
    "Ein Bauteil '{kennung}' gibt es im Projekt nicht.":
        "Il n’y a [Bauteil:aucun] « {kennung} » dans [Projekt:le].",
    "Einbindetiefe a_D": "[Einbindetiefe:Sg] a_D",
    "Eine App mit der Liste '{liste}' gibt es nicht. Möglich sind: {moeglich}.":
        "Il n’existe pas d’app avec la liste « {liste} ». Valeurs possibles : {moeglich}.",
    "Eine Lagerart «{art}» gibt es nicht. Möglich sind: {moeglich}.":
        "Il n’existe aucun type [Auflager:de] « {art} ». Valeurs possibles : {moeglich}.",
    "Eine Materialart '{art}' gibt es nicht. Möglich sind: {moeglich}.":
        "Il n’existe aucun type [Material:de] « {art} ». Valeurs possibles : {moeglich}.",
    (
        "Eine Sandbox hat jede App ausser den Materialien – eine Liste '{liste}' gibt es dafür "
        "nicht. Möglich sind: {moeglich}."):
        (
            "Chaque app sauf [Material:les] a une sandbox – il n’existe pas de liste « {liste} » "
            "pour cela. Valeurs possibles : {moeglich}."),
    "Einen Eintrag '{kennung}' gibt es im Projekt nicht.":
        "Il n’y a [Eintrag:aucun] « {kennung} » dans [Projekt:le].",
    "Einwirkung": "[Einwirkung:Sg]",
    "Erdbeben": "[Erdbeben:Sg]",
    "Fachwerkmodell": "[Fachwerkmodell:Sg]",
    "Fall": "Cas",
    "Feder": "Ressort",
    "Federsteifigkeit k_x": "[Steifigkeit:Sg] du ressort k_x",
    "Federsteifigkeit k_y": "[Steifigkeit:Sg] du ressort k_y",
    "Federsteifigkeit k_z": "[Steifigkeit:Sg] du ressort k_z",
    "Federsteifigkeit k_φ": "[Steifigkeit:Sg] du ressort k_φ",
    "Federsteifigkeit k_φx": "[Steifigkeit:Sg] du ressort k_φx",
    "Federsteifigkeit k_φy": "[Steifigkeit:Sg] du ressort k_φy",
    "Federsteifigkeit k_φz": "[Steifigkeit:Sg] du ressort k_φz",
    "Festsetzkraft P_0": "Force de blocage P_0",
    "Fläche A_p": "Aire A_p",
    "Flächenlast": "[Flächenlast:Sg]",
    "Flächenlast q_d": "[Flächenlast:Sg] q_d",
    "Flächenlasten": "[Flächenlast:Pl]",
    "Fundament": "[Fundament:Sg]",
    "GZG": "ELS",
    "GZG quasi-ständig": "ELS quasi permanent",
    "GZT": "ELU",
    "GZT günstig": "ELU favorable",
    "Ganghöhe der Wendel s_w": "Pas de la spirale s_w",
    "Gebrauchsfall": "Cas [Gebrauchstauglichkeit:de]",
    "Gebäude": "[Gebäude:Sg]",
    "Geschoss": "[Geschoss:Sg]",
    "Gleitkreis": "Cercle de [Gleiten:sg]",
    "Gleitkreise": "Cercles de [Gleiten:sg]",
    "Gleitpolygon": "Polygone de [Gleiten:sg]",
    "Gleitpolygone": "Polygones de [Gleiten:sg]",
    "Grund": "[Grundbewehrung:Sg]",
    "Grundbruch": "[Grundbruch:Sg]",
    "Grundbruch '{eintrag.name}'": "[Grundbruch:Sg] « {eintrag.name} »",
    "Grundschwingzeit T₁ in x": "[Grundschwingzeit:Sg] T₁ en x",
    "Grundschwingzeit T₁ in y": "[Grundschwingzeit:Sg] T₁ en y",
    "Grundwasserspiegel": "[Grundwasserspiegel:Sg]",
    "Grösster Radius r_max": "Rayon maximal r_max",
    "Grösstes Mass der Einlage": "Plus grande dimension de l’insert",
    "Grösstes Moment 1. Ordnung um {achse} im Stab":
        "Plus grand [Moment:sg] du premier ordre autour de {achse} dans [Stab:le]",
    "Grösstkorn D_max": "[Grösstkorn:Sg] D_max",
    "Hang": "Versant",
    "Hilfslinie": "Ligne auxiliaire",
    "Höhe der Rippe h_p": "Hauteur de [Rippe:le] h_p",
    "Höhe des Druckglieds": "Hauteur de l’élément comprimé",
    "Höhe des Gebäudes h": "Hauteur [Gebäude:du] h",
    "Höhe h": "Hauteur h",
    "Höhe h_T": "Hauteur h_T",
    "Höhe über dem Fundament z_a": "Hauteur au-dessus de [Fundament:le] z_a",
    (
        "In {pfad} stehen {anzahl} Projekte – Projekt.laden liest eine Datei mit einem; alle "
        "öffnet Mappe.oeffnen."):
        (
            "{pfad} contient {anzahl} [Projekt:pl] – Projekt.laden lit [Datei:un] qui n’en "
            "contient qu’un ; Mappe.oeffnen les ouvre tous."),
    (
        "Jeder Stab des Systems, dessen Querschnitt diese Querschnittsanalyse ist – auch einer, "
        "der später dazukommt"):
        (
            "Chaque [Stab:sg] du système dont [Querschnitt:le] est cette [Querschnittsanalyse:sg] "
            "– y compris celle ajoutée plus tard"),
    "Kam mit dem Beispiel «{titel}» ({app}).": "Venu avec [Beispiel:le] « {titel} » ({app}).",
    "Kennwerte": "[Kennwert:Pl]",
    "Kennwerte von Hand": "[Kennwert:Pl] saisies à la main",
    "Kipplänge L_D": "[Kipplänge:Sg] L_D",
    "Kipplänge: {wo}": "[Kipplänge:Sg] : {wo}",
    "Kleinste Tiefe eines Gleitkörpers t_min": "Profondeur minimale [Gleitkörper:du] t_min",
    "Kleinster Radius r_min": "Rayon minimal r_min",
    "Knickfall": "Cas de [Knicken:sg]",
    "Knicklänge": "[Knicklänge:Sg]",
    "Knicklänge L_K,y": "[Knicklänge:Sg] L_K,y",
    "Knicklänge L_K,z": "[Knicklänge:Sg] L_K,z",
    "Knicklänge um {a}": "[Knicklänge:Sg] autour de {a}",
    "Knicknachweis": "[Nachweis:Sg] au [Knicken:sg]",
    "Knoten": "[Knoten:Pl]",
    "Knoten des Fachwerks": "[Knoten:Sg] [Fachwerk:du]",
    "Kohäsion c'_k": "[Kohäsion:Sg] c'_k",
    "Kombination": "Combinaison",
    (
        "Kombination «{k.name}»: ein Beiwert gehört zu einem Lastfall, den es nicht gibt – er "
        "zählt nicht."):
        (
            "Combinaison « {k.name} » : un coefficient appartient à [Lastfall:un] qui n’existe pas"
            " – il n’est pas pris en compte."),
    "Kombinationen": "Combinaisons",
    "Kraft": "Force",
    "Kriechzahl φ": "[Kriechzahl:Sg] φ",
    "Lage": "[Bewehrungslage:Sg]",
    "Lager": "[Auflager:Sg]",
    "Last": "[Last:Sg]",
    "Last q": "[Last:Sg] q",
    "Lastbeiwert γ_Q": "Coefficient de [Last:sg] γ_Q",
    "Lasten": "[Last:Pl]",
    "Lastfall": "[Lastfall:Sg]",
    "Lastfall des Schubflusses": "[Lastfall:Sg] [Schubfluss:du]",
    "Lastfälle": "[Lastfall:Pl]",
    "Linie": "Ligne",
    "Linien": "Lignes",
    "Linienlager": "[Auflager:Sg] linéaire",
    "Linienlast": "[Linienlast:Sg]",
    "Linienlasten": "[Linienlast:Pl]",
    "Loch": "Trou",
    "Länge": "Longueur",
    "Länge L": "Longueur L",
    "Länge L_e": "Longueur L_e",
    "Länge der Stütze zwischen ihren seitlich gehaltenen Enden":
        "Longueur de [Stütze:le] entre ses extrémités maintenues latéralement",
    "Länge des Verankerungskörpers l_v": "Longueur du bulbe [Verankerung:de] l_v",
    "Länge h_D": "Longueur h_D",
    "Längsbewehrung": "[Längsbewehrung:Sg]",
    "Löcher": "Trous",
    "Material": "[Material:Sg]",
    "Material '{kennung}' gibt es im Projekt nicht.":
        "Il n’y a [Material:aucun] « {kennung} » dans [Projekt:le].",
    "Materialien": "[Material:Pl]",
    (
        "Mehrere {was} heissen «{name}» – sie wären nicht zu unterscheiden. Gerechnet wird erst "
        "mit verschiedenen Namen."):
        (
            "Plusieurs {was} s’appellent « {name} » – on ne pourrait pas les distinguer. On ne "
            "calcule qu’avec des noms différents."),
    (
        "Mehrere {wer} haben die Kennung «{kennung}» – sie wären nicht zu unterscheiden. Gerechnet"
        " wird erst mit verschiedenen."):
        (
            "Plusieurs {wer} ont l’identifiant « {kennung} » – on ne pourrait pas les distinguer. "
            "On ne calcule qu’avec des identifiants différents."),
    "Mindestdicke": "Épaisseur minimale",
    "Mindestdurchmesser": "Diamètre minimal",
    "Mittelpunkte in x": "Centres en x",
    "Mittelpunkte in y": "Centres en y",
    "Moment": "[Moment:Sg]",
    "Moment 1. Ordnung": "[Moment:Sg] du premier ordre",
    "Moment um y": "[Moment:Sg] autour de y",
    "Moment um z": "[Moment:Sg] autour de z",
    "Mögliche Stäbe": "[Stab:Pl] possibles",
    (
        "Neben der Datenfassung und der Liste 'projekte' steht nichts, auch kein Feld "
        "'{schluessel}'."):
        (
            "À part la version des données et la liste « projekte », rien n’y figure, pas même un "
            "champ « {schluessel} »."),
    "Neigung α": "Inclinaison α",
    "Netzweite": "Taille des mailles",
    "Neues Projekt": "Nouveau [Projekt:sg]",
    "Normalkraft": "[Normalkraft:Sg]",
    "Normalkraft N_Ed": "[Normalkraft:Sg] N_Ed",
    "Normalkraft N_Ed (Druck negativ)": "[Normalkraft:Sg] N_Ed (compression négative)",
    "Nur die Stäbe, die hier gewählt sind – mit welchem Querschnitt auch immer":
        "Seulement [Stab:les] choisies ici – quelle que soit leur [Querschnitt:sg]",
    "Nutzlast": "[Nutzlast:Sg]",
    "Nutzlast Q_k": "[Nutzlast:Sg] Q_k",
    "Partialfaktor γ_c": "[Partialfaktor:Sg] γ_c",
    "Partialfaktor γ_cu": "[Partialfaktor:Sg] γ_cu",
    "Partialfaktor γ_φ": "[Partialfaktor:Sg] γ_φ",
    "Pfahl": "[Pfahl:Sg]",
    "Platte": "[Platte:Sg]",
    "Platte '{eintrag.name}': keine Schnittgrössen → kein Tragsicherheitsnachweis.":
        (
            "[Platte:Sg] « {eintrag.name} » : [Schnittgrösse:aucun] → pas [Nachweis:de] "
            "[Tragsicherheit:du]."),
    "Platte '{eintrag.name}': ohne x-Bewehrung kein Knicknachweis.":
        (
            "[Platte:Sg] « {eintrag.name} » : sans [Bewehrung:sg] en x, pas [Nachweis:de] au "
            "[Knicken:sg]."),
    "Platte '{eintrag.name}': ohne x-Bewehrung kein Verformungsnachweis.":
        (
            "[Platte:Sg] « {eintrag.name} » : sans [Bewehrung:sg] en x, pas [Nachweis:de] "
            "[Verformung:des]."),
    "Platte '{self.name}', spannungsfaelle": "[Platte:Sg] « {self.name} », spannungsfaelle",
    "Platte {p.kennung}: Beton: {grund.text}.":
        "[Platte:Sg] {p.kennung} : [Beton:sg] : {grund.text}.",
    "Platten": "[Platte:Pl]",
    "Plattenbereiche": "Zones de [Platte:sg]",
    "Plattendicke h": "Épaisseur de [Platte:sg] h",
    "Polygon": "Polygone",
    "Pressung aus Erstbelastung q_E": "Pression due au premier chargement q_E",
    "Pressung aus Wiederbelastung q_W": "Pression due au rechargement q_W",
    "Profil": "[Profil:Sg]",
    "Projekt": "[Projekt:Sg]",
    "Projekt {nummer}": "[Projekt:Sg] {nummer}",
    "Punktlast": "[Einzellast:Sg]",
    "Punktlasten": "[Einzellast:Pl]",
    "QS Analyse": "[Querschnittsanalyse:Sg]",
    "Querkraft in y": "[Querkraft:Sg] en y",
    "Querkraft in z": "[Querkraft:Sg] en z",
    "Querkraftwiderstand V_Rd": "[Querkraftwiderstand:Sg] V_Rd",
    "Querlast": "[Querlast:Sg]",
    "Querlast p": "[Querlast:Sg] p",
    "Querlasten": "[Querlast:Pl]",
    "Querschnitt": "[Querschnitt:Sg]",
    "Querschnitt '{kennung}' gibt es im Projekt nicht.":
        "[Querschnitt:Le] « {kennung} » n’existe pas dans [Projekt:le].",
    "Querschnitte": "[Querschnitt:Pl]",
    "Querschnittsanalyse": "[Querschnittsanalyse:Sg]",
    "Querschnittsanalyse '{kennung}' gibt es im Projekt nicht.":
        "[Querschnittsanalyse:Le] « {kennung} » n’existe pas dans [Projekt:le].",
    "Querschnittsanalyse «{analyse.name}»": "[Querschnittsanalyse:Sg] « {analyse.name} »",
    "R_a,k auf Druck": "R_a,k en compression",
    "Radien je Mittelpunkt": "Rayons par centre",
    "Radius r": "Rayon r",
    "Randabstand a_x": "Distance [Plattenrand:au] a_x",
    "Randabstand a_y": "Distance [Plattenrand:au] a_y",
    "Rasterweite": "Pas de la grille",
    "Raumlast gesättigt γ_g": "[Raumlast:Sg] saturée γ_g",
    "Raumlast γ": "[Raumlast:Sg] γ",
    "Rechenwahl": "Options de [Berechnung:sg]",
    "Reibungswinkel φ'_k": "[Reibungswinkel:Sg] φ'_k",
    "Richtung 1": "Direction 1",
    "Richtung 2": "Direction 2",
    "Rippe oben b_o": "[Rippe:Sg], en haut b_o",
    "Rippe unten b_u": "[Rippe:Sg], en bas b_u",
    "Rippen n": "[Rippe:Pl] n",
    "Rippenabstand b_s": "Entraxe des [Rippe:pl] b_s",
    "Runden": "Itérations",
    "Scheibe": "[Scheibe:Sg]",
    "Scheiben": "[Scheibe:Pl]",
    "Scherfestigkeit s_u,k": "[Scherfestigkeit:Sg] s_u,k",
    "Schicht": "Couche",
    "Schicht {nummer}": "Couche {nummer}",
    "Schichten": "Couches",
    "Schichthöhe h_0": "Hauteur d’assise h_0",
    "Schnitt": "[Schnitt:Sg]",
    "Schnitte": "[Schnitt:Pl]",
    "Schubfluss": "[Schubfluss:Sg]",
    "Schubmodul G": "Module de [Schub:sg] G",
    "Setzung": "[Setzung:Sg]",
    "Setzung '{eintrag.name}'": "[Setzung:Sg] « {eintrag.name} »",
    "Skript": "Script",
    "Spannglied": "[Spannglied:Sg]",
    "Spannung-Dehnung-Analyse": "Analyse [Spannung:sg]-[Dehnung:sg]",
    "Spannweite L": "[Spannweite:Sg] L",
    "Spannweite l_x": "[Spannweite:Sg] l_x",
    "Spannweite l_y": "[Spannweite:Sg] l_y",
    "Stab des Fachwerks": "[Stab:Sg] [Fachwerk:du]",
    "Stababstand s_x": "[Teilung:Sg] s_x",
    "Stababstand s_y": "[Teilung:Sg] s_y",
    "Stabdurchmesser ⌀_x": "[Stabdurchmesser:Sg] ⌀_x",
    "Stabdurchmesser ⌀_y": "[Stabdurchmesser:Sg] ⌀_y",
    "Stabilitätsnachweis": "[Nachweis:Sg] de la stabilité",
    "Stabzahl": "Nombre de [Stab:pl]",
    "Stahl": "Acier",
    "Stahlfläche": "Aire d’acier",
    "Steinlänge l_St": "Longueur [Mauerstein:du] l_St",
    "Stelle": "Position",
    "Streifenbreite": "Largeur de bande",
    "Stufe": "Niveau",
    "Sturzhöhe h_St": "Hauteur [Sturz:du] h_St",
    "Stäbe im Modell": "[Stab:Pl] dans [Fachwerkmodell:le]",
    "Ständige Last G_k": "[Last:Sg] permanente G_k",
    "Ständiger Anteil N_G,Ed/N_Ed": "Part permanente N_G,Ed/N_Ed",
    "Ständiger Anteil der Normalkraft N_G,Ed/N_Ed": "Part permanente [Normalkraft:du] N_G,Ed/N_Ed",
    "Stütze": "[Stütze:Sg]",
    "Stütze b_x": "[Stütze:Sg] b_x",
    "Stütze b_y": "[Stütze:Sg] b_y",
    "Stützen": "[Stütze:Pl]",
    "Stützenbereich l_x": "Zone [Stütze:du] l_x",
    "Stützenbereich l_y": "Zone [Stütze:du] l_y",
    "Stützenlänge L": "Longueur [Stütze:du] L",
    "Suchraster": "Grille de recherche",
    "System": "Système",
    "T_Ed, in Richtung von Bild 9.2.15,": "T_Ed, dans la direction de la figure 9.2.15,",
    "Teilung": "[Teilung:Sg]",
    "Tiefe der Abminderung t_red": "Profondeur de réduction t_red",
    "Tiefe der Gleitfläche t": "Profondeur [Gleitfläche:du] t",
    "Tiefe des Grundwassers t_w": "Profondeur [Grundwasser:du] t_w",
    "Tiefe des Grundwasserspiegels t_w": "Profondeur [Grundwasserspiegel:du] t_w",
    "Tiefe des Kopfs t_K": "Profondeur de la tête t_K",
    "Tiefe t": "Profondeur t",
    "Tiefe t_1": "Profondeur t_1",
    "Torsion": "[Torsion:Sg]",
    "Tragsicherheitseinwirkung": "[Einwirkung:Sg] [Tragsicherheit:de]",
    "Tragwiderstand R_k": "[Widerstand:Sg] ultime R_k",
    "Träger": "[Träger:Sg]",
    "Unbekannte Sorte '{sorte}' für {art}. Verfügbar: {sorten}.":
        "[Sorte:Sg] « {sorte} » inconnue pour {art}. Disponibles : {sorten}.",
    "Verformung": "[Verformung:Sg]",
    "Verformungsfall": "Cas de [Verformung:sg]",
    "Verhaltensbeiwert q_x": "[Verhaltensbeiwert:Sg] q_x",
    "Verhaltensbeiwert q_y": "[Verhaltensbeiwert:Sg] q_y",
    "Verhältnis der Endmomente um {achse}, −1 bis 1":
        "Quotient des [Moment:pl] d’extrémité autour de {achse}, −1 à 1",
    "Verhältnis der Endmomente ψ_{achse}": "Quotient des [Moment:pl] d’extrémité ψ_{achse}",
    "Verteilbreite l_x": "Largeur de répartition l_x",
    "Verteilbreite l_y": "Largeur de répartition l_y",
    "Vorlage": "[Vorlage:Sg]",
    "Wand": "[Wand:Sg]",
    "Wanddicke t": "Épaisseur de [Wand:sg] t",
    "Wasser": "Eau",
    "Wert": "Valeur",
    "Widerstand R_d": "[Widerstand:Sg] R_d",
    "Widerstandsbeiwert γ_M": "[Widerstandsbeiwert:Sg] γ_M",
    "Widerstandsbeiwert γ_R": "[Widerstandsbeiwert:Sg] γ_R",
    "Wände": "[Wand:Pl]",
    "Zahl der Stäbe n": "Nombre de [Stab:pl] n",
    "Zone": "Zone",
    "Zonen": "Zones",
    "Zug positiv": "Traction positive",
    "Zugfestigkeit f_u": "[Zugfestigkeit:Sg] f_u",
    "Zulage": "[Zulage:Sg]",
    "Zulässige Setzung s_zul": "[Setzung:Sg] admissible s_zul",
    "abweichender Wert": "valeur divergente",
    "alle mit diesem Querschnitt": "toutes celles avec cette [Querschnitt:sg]",
    "aus der Tragsicherheit abgeleitet": "dérivé [Tragsicherheit:du]",
    "aus einer Platte": "d’[Platte:un]",
    "aus einer Querschnittsanalyse": "d’[Querschnittsanalyse:un]",
    (
        "b ist die kürzere Seite des Fundaments – die Länge L = {self.L:g} m muss mindestens so "
        "gross sein wie die Breite b = {self.b:g} m."):
        (
            "b est le petit côté [Fundament:du] – la longueur L = {self.L:g} m doit être au moins "
            "égale à la largeur b = {self.b:g} m."),
    "bei einer Platte in x-Richtung mit Zug unten, nicht negativ":
        "pour [Platte:un] dans la direction x avec traction en bas, non négatif",
    "bei mehreren übereinander die ganze; sie bestimmt die Schiefstellung":
        "si plusieurs sont superposés, la hauteur totale ; elle détermine l’inclinaison",
    "bei «{q.name}» ist noch keine Querschnittsanalyse gewählt.":
        "pour « {q.name} », [Querschnittsanalyse:aucun] n’est encore choisie.",
    "das Eigengewicht kommt von selbst und lässt sich umbenennen, nicht löschen.":
        "[Eigengewicht:le] est ajouté automatiquement et peut être renommé, pas supprimé.",
    "das Feld '{name}' fehlt.": "le champ « {name} » manque.",
    "das Material «{stoff.name}» rechnet nicht – warum, steht bei ihm.":
        "[Material:le] « {stoff.name} » ne calcule pas – la raison est indiquée auprès de lui.",
    (
        "das Rechteck braucht einen Beton, und im Projekt steht noch keiner – projekt.beton(...) "
        "legt einen an."):
        (
            "le rectangle a besoin d’[Beton:un], et [Projekt:le] n’en contient encore aucun – "
            "projekt.beton(...) en crée un."),
    "das Tragglied, d_a = {self.d_a:g} mm, muss im Verpresskörper liegen, D = {self.D:g} mm.":
        (
            "l’élément porteur, d_a = {self.d_a:g} mm, doit se trouver dans le corps d’injection, "
            "D = {self.D:g} mm."),
    "das gewählte Material gibt es nicht mehr – eines wählen":
        "[Material:le] choisi n’existe plus – en choisir un",
    (
        "der Fuss liegt in {fuss:g} m, die Schichten reichen bis {bis:g} m – unter dem Fuss fehlt "
        "noch Boden, der ihn trägt."):
        (
            "le pied est à {fuss:g} m, les couches descendent jusqu’à {bis:g} m – sous le pied, il"
            " manque encore [Boden:du] pour le porter."),
    (
        "der Querschnitt «{q.name}» nimmt eine {welche}, die es nicht mehr gibt – eine andere "
        "wählen."):
        (
            "[Querschnitt:le] « {q.name} » utilise une {welche} qui n’existe plus – en choisir une"
            " autre."),
    "der Querschnitt «{q.name}»: {grund.args[0]}":
        "[Querschnitt:le] « {q.name} » : {grund.args[0]}",
    "die Abrostung Δt = {self.dt:g} mm frisst den ganzen Stab ⌀ {self.d_a:g} mm.":
        "[Abrostung:le] Δt = {self.dt:g} mm ronge entièrement [Stab:le] ⌀ {self.d_a:g} mm.",
    "die Abrostung Δt = {self.dt:g} mm frisst die ganze Wand t = {self.t_r:g} mm.":
        "[Abrostung:le] Δt = {self.dt:g} mm ronge entièrement [Wand:le] t = {self.t_r:g} mm.",
    "die Flächen von «{q.name}» sind aus {stoffe} – das Material von Hand wählen.":
        "les surfaces de « {q.name} » sont en {stoffe} – choisir [Material:le] à la main.",
    (
        "die Kennung '{kennung}' gab es hier schon – eine Kennung kommt nie wieder. Frei ist "
        "'{frei}'."):
        (
            "l’identifiant « {kennung} » a déjà existé ici – un identifiant n’est jamais "
            "réutilisé. « {frei} » est libre."),
    (
        "die Querschnittsanalyse «{analyse.name}» hat mehr als einen Beton («{namen}») – für E_cm "
        "braucht es genau einen"):
        (
            "[Querschnittsanalyse:le] « {analyse.name} » a plus d’[Beton:un] (« {namen} ») – pour "
            "E_cm, il en faut exactement un"),
    (
        "die Querschnittsanalyse «{analyse.name}» ist ein {analyse.bauweise.querschnitt} – einen "
        "Kern rechnet das Werkzeug nur aus Stahlbeton"):
        (
            "[Querschnittsanalyse:le] « {analyse.name} » est de type "
            "{analyse.bauweise.querschnitt} – l’outil ne calcule [Kern:un] qu’en [Stahlbeton:sg]"),
    "die Querschnittsanalyse «{unfertig.name}» rechnet nicht ({unfertig.grund})":
        "[Querschnittsanalyse:le] « {unfertig.name} » ne calcule pas ({unfertig.grund})",
    "die Sandbox ({app}) fehlt – eine Sandbox lässt sich nicht löschen, nur zurücksetzen.":
        (
            "la sandbox ({app}) manque – une sandbox ne peut pas être supprimée, seulement "
            "réinitialisée."),
    "die Sandbox heisst «{SANDBOX}», nicht «{sandbox.name}».":
        "la sandbox s’appelle « {SANDBOX} », pas « {sandbox.name} ».",
    "die Sandbox lässt sich nicht löschen, nur zurücksetzen.":
        "la sandbox ne peut pas être supprimée, seulement réinitialisée.",
    (
        "die Stäbe haben keinen Platz – D/2 = {radius:g} mm reicht nicht für Überdeckung, Wendel "
        "und den halben Stab."):
        (
            "[Stab:les] n’ont pas la place – D/2 = {radius:g} mm ne suffit pas pour "
            "[Betonüberdeckung:le], la spirale et la moitié [Stab:du]."),
    "die Wand t = {self.t_r:g} mm ist zu dick für ein Rohr mit d_a = {self.d_a:g} mm.":
        "[Wand:le] t = {self.t_r:g} mm est trop épaisse pour [Rohr:un] de d_a = {self.d_a:g} mm.",
    "die gewählte Querschnittsanalyse gibt es nicht mehr – eine andere wählen":
        "[Querschnittsanalyse:le] choisie n’existe plus – en choisir une autre",
    (
        "die Überdeckungen ergeben zusammen {zusammen:g} mm und lassen in einer {self.h:g} mm "
        "dicken Platte keinen Platz für Bewehrung."):
        (
            "[Betonüberdeckung:les] totalisent {zusammen:g} mm et ne laissent aucune place pour "
            "[Bewehrung:le] dans [Platte:un] de {self.h:g} mm d’épaisseur."),
    "ein Feld '{name}' gibt es nicht.": "il n’y a pas de champ « {name} ».",
    "ein Feld '{name}' gibt es nicht. Gemeint ist vielleicht '{gemeint}'?":
        "il n’y a pas de champ « {name} ». Peut-être « {gemeint} » ?",
    "ein Projekt braucht einen Namen.": "[Projekt:un] a besoin d’un nom.",
    "ein Punkt muss aus zwei Zahlen bestehen, nicht {roh!r}.":
        "un point doit se composer de deux nombres, pas {roh!r}.",
    (
        "ein Querschnitt nimmt die {art} «{sandbox.name}». Sie beginnt nach jedem Laden der Seite "
        "neu, und hier rechnete es dann still mit anderem – eine Kopie von ihr nehmen (⧉) und die "
        "wählen."):
        (
            "[Querschnitt:un] utilise « {sandbox.name} » ({art}). Elle recommence à neuf à chaque "
            "chargement de la page, et ici, on calculerait alors sans bruit avec autre chose – en "
            "prendre une copie (⧉) et choisir celle-ci."),
    "ein Stahlprofil aus der Tabelle": "[Profil:un] en acier tiré du tableau",
    "ein eigenes Material darf nicht wie die Normsorte '{self.anzeigename}' heissen.":
        (
            "[Material:un] personnalisé ne doit pas porter le nom de [Sorte:le] [Norm:du] "
            "« {self.anzeigename} »."),
    "eine Linie «{kennung}» gibt es nicht.": "il n’y a pas de ligne « {kennung} ».",
    (
        "eine Normsorte darf keine abweichenden Kennwerte haben. Bitte zuerst zu einem eigenen "
        "Material machen."):
        (
            "[Sorte:un] [Norm:du] ne doit pas avoir de [Kennwert:pl] divergentes. Veuillez d’abord"
            " en faire [Material:un] personnalisé."),
    "eine Platte '{platte}' gibt es nicht.": "il n’y a pas de [Platte:sg] « {platte} ».",
    "eine Sandbox hat jede App ausser den Materialien – eine Liste '{liste}' hat keine.":
        "chaque app sauf [Material:les] a une sandbox – une liste « {liste} » n’en a pas.",
    (
        "eine leere Analyse hat kein Rechteck, das beton= oder stahl= nähme – das Material nennt "
        "jedes Teil, das man zeichnet."):
        (
            "une analyse vide n’a pas de rectangle qui prendrait beton= ou stahl= – chaque pièce "
            "que l’on dessine nomme son [Material:sg]."),
    "eine unveränderte Normsorte muss '{self.sorte}' heissen.":
        "[Sorte:un] [Norm:du] inchangée doit s’appeler « {self.sorte} ».",
    "einen Kennwert '{kurzname}' gibt es nicht ({wie}). Möglich sind: {moeglich}.":
        "il n’y a pas de [Kennwert:sg] « {kurzname} » ({wie}). Possibles : {moeglich}.",
    "einen Lastfall oder eine Kombination '{kennung}' gibt es nicht.":
        "il n’y a pas de [Lastfall:sg] ni de combinaison « {kennung} ».",
    "er kriecht": "elle flue",
    "es ist noch keiner gewählt.": "aucun n’est encore choisi.",
    "es zieht die gewählte Seite": "il tend la face choisie",
    "für k (24) und die Imperfektion": "pour k (24) et l’imperfection",
    "gewählte": "sélectionnées",
    "hat noch {n} {n:Last|Lasten} – zuerst diese löschen.":
        "a encore {n} {n:charge|charges} – les supprimer d’abord.",
    "hier gehört ein Eintrag mit Feldern hin, nicht {gelesen}.":
        "ici, il faut [Eintrag:un] avec des champs, pas {gelesen}.",
    "häufiger Lastfall": "[Lastfall:sg] fréquent",
    "im Fenster «{f.art.beschriftung}»": "dans la fenêtre « {f.art.beschriftung} »",
    "in '{f.name}' gehört ein {innen.__name__} hin, nicht {gelesen}.":
        "dans « {f.name} », il faut un {innen.__name__}, pas {gelesen}.",
    "je Richtung zwei Durchmesser, unten und oben – angegeben sind {anzahl} ({was}).":
        "deux diamètres par direction, en bas et en haut – {anzahl} indiqués ({was}).",
    "k der Grenze x/d": "k de la limite x/d",
    "konstantes Moment, Querlast oder verschieblich: 1. Die Vorgabe 1 ist der ungünstigste Wert":
        (
            "[Moment:sg] constant, [Querlast:sg] ou déplaçable : 1. La valeur par défaut 1 est la "
            "plus défavorable"),
    "nach Vorlage": "d’après [Vorlage:un]",
    "negativ, in x-Richtung": "négatif, dans la direction x",
    "noch kein Geschoss – unter «Geschosse» eines anlegen":
        "pas encore [Geschoss:de] – en créer un sous « [Geschoss:Pl] »",
    (
        "noch kein Kern – unter «Kern» je Geschoss eine Querschnittsanalyse wählen, oder T₁ von "
        "Hand angeben"):
        (
            "pas encore [Kern:de] – sous « [Kern:Sg] », choisir [Querschnittsanalyse:un] par "
            "[Geschoss:sg], ou indiquer T₁ à la main"),
    "noch kein Material gewählt": "pas encore [Material:de] choisi",
    "noch kein Name.": "pas encore de nom.",
    "noch keine Bewehrung.": "pas encore [Bewehrung:de].",
    "noch keine Querschnittsanalyse gewählt": "pas encore [Querschnittsanalyse:de] choisie",
    "noch keine Schicht – eine anlegen oder R_a,k aus einem Versuch eingeben.":
        "pas encore de couche – en créer une ou saisir R_a,k d’un essai.",
    "noch keine Schicht – unter «Schichten» eine anlegen":
        "pas encore de couche – en créer une sous « Couches »",
    "noch keine {self.art.quelle.heisst} gewählt.":
        "{self.art.quelle.heisst} : aucune choisie pour l’instant.",
    "null: gehalten": "zéro : maintenu",
    "positiv im Gegenuhrzeigersinn": "positif dans le sens antihoraire",
    "positiv nach oben": "positif vers le haut",
    "positiv nach rechts": "positif vers la droite",
    "positiv zieht es unten, an der gestrichelten Faser":
        "positif, il tend le bas, à la fibre en traitillé",
    "positiv: Zug links": "positif : traction à gauche",
    "positiv: Zug unten": "positif : traction en bas",
    "quasi-ständiger Lastfall": "[Lastfall:sg] quasi permanent",
    "um die y-Achse (Tragrichtung x)": "autour de [Achse:le] y (direction porteuse x)",
    "um y, die starke Achse": "autour de y, [Achse:le] fort",
    "um z, die schwache Achse": "autour de z, [Achse:le] faible",
    "von Hand": "à la main",
    "{anzahl} Lagen angegeben, eine Platte hat genau {LAGENZAHL}.":
        "{anzahl} nappes indiquées, [Platte:un] en a exactement {LAGENZAHL}.",
    "{art} '{name}'": "{art} « {name} »",
    "{art} {kennung}": "{art} {kennung}",
    "{art} {nummer}": "{art} {nummer}",
    "{b.titel} schneidet die Stütze: ein Bereich umschliesst sie ganz oder liegt neben ihr.":
        "{b.titel} intersecte [Stütze:le] : une zone l’entoure entièrement ou se trouve à côté.",
    "{bereich_.heisst}: noch keine Zahl – es braucht mindestens eine.":
        "{bereich_.heisst} : pas encore de nombre – il en faut au moins un.",
    (
        "{erster} und {wer} haben dieselbe Kennung '{eintrag.kennung}'. Jeder Eintrag braucht "
        "seine eigene."):
        (
            "{erster} et {wer} ont le même identifiant « {eintrag.kennung} ». Chaque [Eintrag:sg] "
            "a besoin du sien."),
    "{grund}, als «{anderer}» – die beiden unterscheiden sich nur in Satz- oder Leerzeichen":
        (
            "{grund}, comme « {anderer} » – les deux ne diffèrent que par la ponctuation ou les "
            "espaces"),
    "{grund}.": "{grund}.",
    (
        "{grund}. Die Nachweise legen ihre Ergebnisse unter dem Fallnamen ab – zwei solche Namen "
        "ergäben eine Zeile statt zwei."):
        (
            "{grund}. [Nachweis:Les] enregistrent leurs [Ergebnis:pl] sous le nom du cas – deux "
            "tels noms donneraient une ligne au lieu de deux."),
    "{hinweis}; eine Blechverbunddecke trägt das nicht":
        "{hinweis} ; [Blechverbunddecke:un] ne le porte pas",
    "{kennung} zeigt auf {fehlt} – einen solchen Knoten gibt es nicht.":
        "{kennung} renvoie à {fehlt} – il n’existe pas de tel [Knoten:sg].",
    "{kennung}: die Last gehört zu keinem Lastfall – sie wird nicht gerechnet.":
        "{kennung} : [Last:le] n’appartient à [Lastfall:aucun] – elle n’est pas calculée.",
    "{linie.kennung} verweist auf einen Knoten, den es nicht gibt.":
        "{linie.kennung} renvoie à [Knoten:un] qui n’existe pas.",
    "{name} (Kopie {i})": "{name} (copie {i})",
    "{name} (Kopie)": "{name} (copie)",
    "{name}, Beton": "{name}, [Beton:sg]",
    "{name}, Blech": "{name}, [Blech:sg]",
    "{name}: die Knoten {knoten} gibt es nicht.": "{name} : [Knoten:les] {knoten} n’existent pas.",
    "{satz}.": "{satz}.",
    "{self.n} Stäbe ⌀ {self.phi_l:g} berühren sich auf dem Kreis mit r_s = {r_s:g} mm.":
        "{self.n} [Stab:pl] ⌀ {self.phi_l:g} se touchent sur le cercle de r_s = {r_s:g} mm.",
    "{wert} gibt es als '{f.name}' nicht. Möglich sind: {moeglich}.":
        "{wert} n’existe pas pour « {f.name} ». Possibles : {moeglich}.",
    (
        "{wo}: die Schichten reichen nicht bis unter den Fuss → keine Steifigkeit und kein "
        "Widerstand quer."):
        (
            "{wo} : les couches n’atteignent pas le dessous du pied → [Steifigkeit:aucun] et "
            "[Widerstand:aucun] transversale."),
    "{wo}: die Schichten reichen nicht bis unter den Fuss → keine Steifigkeit.":
        "{wo} : les couches n’atteignent pas le dessous du pied → [Steifigkeit:aucun].",
    "{wo}: {grund}": "{wo} : {grund}",
    "{wo}: {grund} → kein Nachweis.": "{wo} : {grund} → [Nachweis:aucun].",
    "{wo}: {grund} → nichts zu rechnen.": "{wo} : {grund} → rien à calculer.",
    "{wo}: {grund}.": "{wo} : {grund}.",
    "{ziel} ist ein Ordner – einen Dateinamen angeben.":
        "{ziel} est un dossier – indiquer un nom de [Datei:sg].",
    "{ziel} lässt sich nicht schreiben: {fehler.strerror}.":
        "{ziel} ne peut pas être écrit : {fehler.strerror}.",
    "{ziel}: {fehler} Überschrieben wird sie nicht.": "{ziel} : {fehler} Il ne sera pas écrasé.",
    (
        "«{name}» heisst ein Lastfall und eine Kombination – die beiden wären nicht zu "
        "unterscheiden. Gerechnet wird erst mit verschiedenen Namen."):
        (
            "« {name} » est le nom à la fois d’[Lastfall:un] et d’une combinaison – on ne pourrait"
            " pas les distinguer. On ne calcule qu’avec des noms différents."),
    "«{name}» ist als {was} schon vergeben": "« {name} » est déjà utilisé comme {was}",
    "«{q.name}» bringt keines mit.": "« {q.name} » n’en apporte aucun.",
    "Öffnung": "[Öffnung:Sg]",
    "Öffnungen": "[Öffnung:Pl]",
    "Überbindemass quer ü_q": "Recouvrement transversal ü_q",
    "Überbindemass ü": "Recouvrement ü",
    "Überdeckung c": "[Betonüberdeckung:Sg] c",
    "Überdeckung c_nom": "[Betonüberdeckung:Sg] c_nom",
    "Überdeckung oben": "[Betonüberdeckung:Sg] supérieur",
    "Überdeckung unten": "[Betonüberdeckung:Sg] inférieur",
    (
        "Überdeckungen und Lagen ergeben zusammen {stapel:g} mm – mehr als die Dicke h = "
        "{eintrag.h:g} mm; die oberen und unteren Lagen kreuzten sich."):
        (
            "[Betonüberdeckung:Pl] et nappes totalisent {stapel:g} mm – plus que l’épaisseur h = "
            "{eintrag.h:g} mm ; les nappes supérieures et inférieures se croiseraient."),
    "überschriebener Wert": "valeur remplacée",
    (
        "η_a = {self.eta_a:g} liegt über {self.grundlage.eta_grenze:g}, dem Grenzwert für "
        "«{self.grundlage.beschriftung}» ({self.grundlage.referenz})."):
        (
            "η_a = {self.eta_a:g} dépasse {self.grundlage.eta_grenze:g}, la valeur limite pour "
            "« {self.grundlage.beschriftung} » ({self.grundlage.referenz})."),
    (
        "η_a,tr = {self.eta_tr:g} liegt über {berechnung.eta_grenze:g}, dem Grenzwert für einen "
        "gerechneten Widerstand ({berechnung.referenz}); quer wird er immer gerechnet."):
        (
            "η_a,tr = {self.eta_tr:g} dépasse {berechnung.eta_grenze:g}, la valeur limite pour "
            "[Widerstand:un] calculée ({berechnung.referenz}) ; transversalement, elle est "
            "toujours calculée."),
    "⌀ der Stäbe": "⌀ [Stab:des]",
    "⌀ der Wendel": "⌀ de la spirale",
    (
        "die Platte ist mit h = {h:g} mm zu dünn – Überdeckung und Stäbe brauchen im Mittel "
        "{tiefe} mm, d wäre {d_h} mm. Sie muss dicker sein als {tiefe} mm."):
        (
            "[Platte:le] est trop mince avec h = {h:g} mm – [Betonüberdeckung:le] et [Stab:les] "
            "demandent en moyenne {tiefe} mm, d serait de {d_h} mm. Elle doit être plus épaisse "
            "que {tiefe} mm."),
    (
        "Bereich {kennung} ist mit h = {h:g} mm zu dünn – Überdeckung und Stäbe brauchen im Mittel"
        " {tiefe} mm, d wäre {d_h} mm. Er muss dicker sein als {tiefe} mm."):
        (
            "La zone {kennung} est trop mince avec h = {h:g} mm – [Betonüberdeckung:le] et "
            "[Stab:les] demandent en moyenne {tiefe} mm, d serait de {d_h} mm. Elle doit être plus"
            " épaisse que {tiefe} mm."),
    "Lager|mehrzahl": "[Auflager:Pl]",
    "Linienlager|mehrzahl": "[Auflager:Pl] linéaires",
    "Träger|mehrzahl": "[Träger:Pl]",
    "Anker|mehrzahl": "[Anker:Pl]",
    "Suchraster|mehrzahl": "Grilles de recherche",
    "Grundwasserspiegel|mehrzahl": "[Grundwasserspiegel:Pl]",
    "{namen}: eine Analyse rechnet eine Blechverbunddecke – die übrigen löschen.":
        "{namen} : une analyse calcule une seule [Blechverbunddecke:sg] – supprimer les autres.",
    "Knicken, Verformung (e_2d)": "[Knicken:Sg], [Verformung:sg] (e_2d)",
    "Knicken, Widerstand (N_Rd)": "[Knicken:Sg], [Widerstand:sg] (N_Rd)",
    "Platte «{bauteil.name}»": "[Platte:Sg] « {bauteil.name} »",
    "Querschnitt '{name}', E_eq": "[Querschnitt:Sg] « {name} », E_eq",
    "Querschnitt «{q.name}»: {grund}": "[Querschnitt:Sg] « {q.name} » : {grund}",
    "Schicht '{name}'": "Couche « {name} »",
    "Tragsicherheit, Rechenwahl": "[Tragsicherheit:Sg], options de [Berechnung:sg]",
    (
        "Acht Geschosse auf einem Kern aus einer Winkelwand, deren y und z keine Hauptachsen sind "
        "– ein grauer Hinweis sagt es. In y schwingt der Turm so langsam, dass das "
        "Ersatzkraftverfahren nicht mehr gilt."):
        (
            "Huit [Geschoss:pl] sur [Kern:un] formé d’[Wand:un] en L, dont y et z ne sont pas des "
            "[Achse:pl] principaux – [Hinweis:un] grise le signale. En y, la tour oscille si "
            "lentement que [Ersatzkraftverfahren:le] ne s’applique plus."),
    "Alle Nachweise": "Toutes [Nachweis:les]",
    "Alles einmal": "Tout à la fois",
    "Am Hang": "Sur une pente",
    "Baugrube": "Fouille",
    "Beispiel 17.12": "[Beispiel:Sg] 17.12",
    (
        "Beispiele hat jede App ausser den Materialien – eine Liste '{liste}' gibt es dafür nicht."
        " Möglich sind: {listen}."):
        (
            "Chaque app sauf [Material:les] a des [Beispiel:pl] – il n’y a pas de liste "
            "« {liste} » pour cela. Valeurs possibles : {listen}."),
    "Beweglich": "Mobile",
    "Damm": "Remblai",
    (
        "Das Beispiel braucht {name} – im Projekt heisst schon ein anderes Material so. "
        "Umbenennen, dann geht es."):
        (
            "[Beispiel:Le] a besoin de {name} – dans [Projekt:le], un autre [Material:sg] porte "
            "déjà ce nom. Renommez-le, puis cela fonctionne."),
    (
        "Das Beispiel der Tabelle 8.4 aus dem Buch von Lang, Huder, Amann und Puzrin: ein starres "
        "Bauwerk 15 × 8 m auf Kiessand über Ton. Mit 20 mm zulässiger Setzung geht es knapp nicht "
        "auf."):
        (
            "[Beispiel:Le] du tableau 8.4 du livre de Lang, Huder, Amann et Puzrin : [Bauwerk:un] "
            "rigide de 15 × 8 m sur grave sableuse au-dessus d’argile. Avec [Setzung:un] "
            "admissible de 20 mm, il n’est pas satisfait, de justesse."),
    "Das Beispiel «{titel}» braucht zwei Einträge der App {app} – ihre Sandbox fasst nur einen.":
        (
            "[Beispiel:Le] « {titel} » a besoin de deux [Eintrag:pl] de l’app {app} – son bac à "
            "sable n’en contient qu’une."),
    (
        "Das Ende einer Wand von 250 mm: ohne Durchstanzbewehrung geht es nicht auf. Stufe 2 "
        "rechnet hier wie Stufe 1, und einen Vorschlag für die Bewehrung gibt es noch nicht."):
        (
            "L’extrémité d’[Wand:un] de 250 mm : sans [Durchstanzbewehrung:sg], ce n’est pas "
            "satisfait. Le niveau 2 calcule ici comme le niveau 1, et il n’y a pas encore de "
            "proposition pour [Bewehrung:le]."),
    (
        "Der Hang aus Beispiel 17.12 des Buchs von Lang, Huder, Amann und Puzrin, nach Fellenius; "
        "F mit charakteristischen Werten steht zur Auskunft unter dem Nachweis. Ein Suchraster "
        "findet einen ungünstigeren Kreis."):
        (
            "La pente de [Beispiel:le] 17.12 du livre de Lang, Huder, Amann et Puzrin, selon "
            "Fellenius ; F avec [charakteristischer Wert:des] figure à titre indicatif sous "
            "[Nachweis:le]. Une grille de recherche trouve un cercle plus défavorable."),
    (
        "Die Ecke zweier Wände von 250 mm: ohne Durchstanzbewehrung geht es nicht auf. Stufe 2 "
        "rechnet hier wie Stufe 1, und einen Vorschlag für die Bewehrung gibt es noch nicht."):
        (
            "[Ecke:Le] de deux [Wand:pl] de 250 mm : sans [Durchstanzbewehrung:sg], ce n’est pas "
            "satisfait. Le niveau 2 calcule ici comme le niveau 1, et il n’y a pas encore de "
            "proposition pour [Bewehrung:le]."),
    (
        "Die Tragsicherheit mit dem Spannungsblock 0.85·x. Eine Einwirkung hält das Moment fest: "
        "die Probe zeigt dann, wie weit die Normalkraft noch wachsen darf. Die Stahlspannung von "
        "Hand, das Knicken einer Wand."):
        (
            "[Tragsicherheit:Le] avec [Spannungsblock:le] 0.85·x. [Einwirkung:Un] maintient "
            "[Moment:le] fixe : le contrôle montre alors jusqu’où [Normalkraft:le] peut encore "
            "croître. [Spannung:Le] de l’acier à la main, [Knicken:le] d’[Wand:un]."),
    (
        "Die unendlich lange Böschung aus Kap. 9.1.8 des Buchs: das Wasser strömt hangparallel bis"
        " zur Oberfläche, und mit Bemessungswerten geht sie nicht auf."):
        (
            "[Böschung:Le] infiniment long du chap. 9.1.8 du livre : l’eau s’écoule parallèlement "
            "à la pente jusqu’à la surface, et avec [Bemessungswert:des] il n’est pas satisfait."),
    (
        "Dieselbe Platte nach der FEM im Netz von 0.5 m, ein Träger 300 mm unter der Platte: jedes"
        " Bild der Platte, auch die Durchbiegung, ein Schnitt quer durch die Felder und M und V "
        "eines Trägers."):
        (
            "La même [Platte:sg] selon la FEM avec un maillage de 0.5 m, [Träger:un] de 300 mm "
            "sous [Platte:le] : chaque image de [Platte:le], y compris [Durchbiegung:le], "
            "[Schnitt:un] à travers [Feld:les] et M et V d’[Träger:un]."),
    (
        "Dieselbe Wand nach dem Verfahren SIMP im Netz von 0.2 m: «Fachwerk suchen» verteilt das "
        "Material zur steifsten Form, und daraus liest das Werkzeug ein Fachwerk."):
        (
            "La même [Wand:sg] selon [Verfahren:le] SIMP avec un maillage de 0.2 m : « Chercher "
            "[Fachwerk:un] » répartit [Material:le] selon la forme la plus rigide, et l’outil en "
            "déduit [Fachwerk:un]."),
    (
        "Drainiert mit Kohäsion, geneigter Sohle, geneigtem Gelände, einer Auflast und dem Wasser "
        "im Gleitkörper. Die steile Kombination ist so schräg, dass ein Faktor der Lastneigung "
        "unter null fiele: dort gehen Grundbruch und Gleiten nicht auf."):
        (
            "Drainé, avec [Kohäsion:sg], [Fundamentsohle:un] inclinée, un terrain incliné, "
            "[Auflast:un] et l’eau dans [Gleitkörper:le]. La combinaison raide est si oblique "
            "qu’un facteur d’inclinaison [Last:du] tomberait sous zéro : là, [Grundbruch:le] et "
            "[Gleiten:le] ne sont pas satisfaits."),
    "Durchlaufträger": "[Durchlaufträger:Sg]",
    (
        "Ein Balken 300 × 600 mm über drei Felder von 5, 6 und 5 m. Das Eigengewicht rechnet das "
        "System selbst, die Auflast liegt auf allen Feldern, die Nutzlast nur auf dem mittleren. "
        "Kombiniert in Tragsicherheit und Gebrauch: Momente, Querkräfte, Lagerkräfte und die "
        "Durchbiegung."):
        (
            "[Balken:Un] de 300 × 600 mm sur trois [Feld:pl] de 5, 6 et 5 m. Le système calcule "
            "lui-même [Eigengewicht:le], [Auflast:le] agit sur toutes [Feld:les], [Nutzlast:le] "
            "seulement sur celle du milieu. Combiné en [Tragsicherheit:sg] et en "
            "[Gebrauchstauglichkeit:sg] : [Moment:pl], [Querkraft:pl], [Auflagerkraft:pl] et "
            "[Durchbiegung:le]."),
    "Ein Beispiel «{schluessel}» gibt es hier nicht.":
        "Il n’y a pas d’[Beispiel:sg] « {schluessel} » ici.",
    (
        "Ein Bohrpfahl im Kies, das Grundwasser teilt eine Schicht. Sein Fuss schert örtlich ab, "
        "in der Moräne liegt K über K_0, und er wird auch gezogen und am frei drehbaren Kopf quer "
        "und mit einem Moment belastet."):
        (
            "[Bohrpfahl:Un] dans le gravier ; [Grundwasser:le] partage une couche. Sa pointe cède "
            "localement par [Schub:sg], dans la moraine K est supérieur à K_0, et il est aussi "
            "tiré, et chargé en tête, libre de tourner, transversalement et par [Moment:un]."),
    (
        "Ein Bohrpfahl ⌀1200 im Ton, undrainiert an Mantel und Fuss, der Kopf eingespannt. Auf "
        "Druck geht er nicht auf."):
        (
            "[Bohrpfahl:Un] ⌀1200 dans l’argile, non drainé au fût et à la pointe, la tête "
            "encastrée. En compression, il n’est pas satisfait."),
    (
        "Ein Bohrpfahl ⌀900, 12 m lang, durch eine Auffüllung, die nicht trägt, und Kies bis in "
        "die Moräne, am Kopf auch quer belastet. Erfüllt."):
        (
            "[Bohrpfahl:Un] ⌀900, de 12 m de long, à travers un remblai non porteur et du gravier "
            "jusque dans la moraine, chargé aussi transversalement en tête. Satisfait."),
    "Ein Diagramm mit dem Modul «zeichnen»: Linie, Achsen, Gitter und Legende, ohne Download.":
        (
            "[Diagramm:Un] avec le module « zeichnen » : ligne, [Achse:pl], grille et légende, "
            "sans téléchargement."),
    (
        "Ein Fundament 1.5 × 1.5 m, das Grundwasser über der Sohle: unter Wasser wiegt der Boden "
        "weniger, und der Grundbruch geht nicht auf."):
        (
            "[Fundament:Un] de 1.5 × 1.5 m, [Grundwasser:le] au-dessus de [Fundamentsohle:le] : "
            "sous l’eau, [Boden:le] pèse moins, et le contrôle [Grundbruch:du] n’est pas satisfait."),
    (
        "Ein Fundament 2.0 × 2.5 m, 1.2 m tief in drainiertem Boden mit φ'_k = 32°, das "
        "Grundwasser tiefer als der Gleitkörper. Erfüllt."):
        (
            "[Fundament:Un] de 2.0 × 2.5 m, à 1.2 m de profondeur dans [Boden:un] drainé avec φ'_k = "
            "32°, [Grundwasser:le] plus bas que [Gleitkörper:le]. Satisfait."),
    (
        "Ein Fundament 2.0 × 2.5 m: bis zur Sohle 1.2 m Aushub – so weit belastet es den Boden "
        "wieder –, der Rest der Pressung belastet ihn zum ersten Mal. Unter dem Kies ein weicher "
        "Silt, darunter Moräne."):
        (
            "[Fundament:Un] de 2.0 × 2.5 m : 1.2 m d’excavation jusqu’à [Fundamentsohle:le] – "
            "jusque-là, elle recharge [Boden:le] –, le reste de la pression le sollicite pour la "
            "première fois. Sous le gravier un silt mou, en dessous de la moraine."),
    "Ein Gebäude, dessen Dach noch keinen Kern hat: statt zu rechnen sagt es, was fehlt.":
        (
            "[Gebäude:Un] dont le toit n’a pas encore de [Kern:sg] : au lieu de calculer, il dit "
            "ce qui manque."),
    (
        "Ein HEA 300 aus S460 unter einer Betonplatte 1500 × 120 mm, Beton auch zwischen den "
        "Flanschen, nach SIA 264. Im Feld plastisch und schief, an der Stütze mit gezogenem "
        "Betonstahl, dazu reiner Zug, reiner Druck und ein Druck über dem Widerstand, der nicht "
        "aufgeht. Bei Druck mit Biegung liegt x_p/h über 0.4: dort rechnet das Werkzeug den "
        "Biegewiderstand nicht, der Fall bleibt grau."):
        (
            "Un HEA 300 en S460 sous [Platte:un] en [Beton:sg] de 1500 × 120 mm, [Beton:sg] aussi "
            "entre [Flansch:les], selon SIA 264. En [Feld:sg], plastique et en [Biegung:sg] "
            "déviée, sur [Stütze:le] avec [Betonstahl:sg] tendu, en outre traction pure, "
            "compression pure et une compression supérieure à [Widerstand:le], qui n’est pas "
            "satisfaite. En compression avec [Biegung:sg], x_p/h dépasse 0.4 : là, l’outil ne "
            "calcule pas [Biegewiderstand:le], le cas reste gris."),
    (
        "Ein HEB 300 aus S355, ganz einbetoniert in 500 × 500 mm, mit vier ⌀20 in den Ecken: "
        "Knicken einachsig, zweiachsig und zentrisch, um y gehalten – und Fälle, die grau bleiben,"
        " weil die Stütze zu schlank ist, oder die ausknicken."):
        (
            "Un HEB 300 en S355, entièrement enrobé dans 500 × 500 mm de [Beton:sg], avec quatre "
            "⌀20 dans [Ecke:les] : [Knicken:sg] uniaxial, biaxial et centré, maintenu autour de y "
            "– et des cas qui restent gris parce que [Stütze:le] est trop élancée, ou qui "
            "flambent."),
    (
        "Ein Hang 1 : 1.5 im Erdbeben, nach Fellenius, mit Verkehr auf der Krone: vier Lastfälle, "
        "ein Kreis und ein Polygon."):
        (
            "Une pente 1 : 1.5 en cas de [Erdbeben:sg], selon Fellenius, avec trafic sur la "
            "crête : quatre [Lastfall:pl], un cercle et un polygone."),
    (
        "Ein Hang 1 : 2 über einer Tonschicht, das Grundwasser auf der Höhe des Fusses. Ein "
        "Gleitkreis und ein Gleitpolygon von Hand, dazu ein Suchraster: es findet einen "
        "ungünstigeren Kreis und von ihm aus ein Gleitpolygon nach Janbu tiefer im Ton."):
        (
            "Une pente 1 : 2 au-dessus d’une couche d’argile, [Grundwasser:le] au niveau du pied. "
            "Un cercle de [Gleiten:sg] et un polygone de [Gleiten:sg] à la main, plus une grille "
            "de recherche : elle trouve un cercle plus défavorable et, à partir de lui, un "
            "polygone de [Gleiten:sg] selon Janbu plus profond dans l’argile."),
    (
        "Ein IPE 400 aus S355 unter einer Platte 2000 × 150 mm, verbunden mit Kopfbolzendübeln: im"
        " Feld teilverdübelt, mit zu wenig Dübeln nicht erfüllt, an der Stütze voll verdübelt. "
        "Dazu der Schubfluss in zwei Schnitten – längs der Oberkante des Profils ist er die Kraft,"
        " die die Dübel je Meter tragen. Grau bleiben zwei Fälle, denen die Zahl der Dübel oder "
        "L_e fehlt, und der Nachweis als Verbundstütze: einen Träger unter einer Platte rechnet "
        "das Werkzeug nicht als Stütze."):
        (
            "Un IPE 400 en S355 sous [Platte:un] de 2000 × 150 mm, liée par des goujons à tête : "
            "en [Feld:sg] avec [Verdübelung:un] partielle, non satisfait avec trop peu de "
            "[Dübel:pl], sur [Stütze:le] avec [Verdübelung:un] complète. En outre [Schubfluss:le] "
            "dans deux [Schnitt:pl] – le long de la face supérieure [Profil:du], il est la force "
            "que [Dübel:les] reprennent par mètre. Restent gris deux cas auxquels manque le nombre"
            " de [Dübel:pl] ou L_e, et [Nachweis:le] comme [Verbundstütze:sg] : l’outil ne calcule"
            " pas [Träger:un] sous [Platte:un] comme [Stütze:sg]."),
    (
        "Ein IPE 600 aus S355 nach SIA 263 in jeder Querschnittsklasse: im Feld plastisch und "
        "schief, mit einer Querkraft, die dem Steg Fläche nimmt; mit mehr Druck elastisch und am "
        "wirksamen Querschnitt. Dazu Knicken und Kippen, einmal seitlich gehalten."):
        (
            "Un IPE 600 en S355 selon SIA 263 dans chaque [Sorte:sg] de [Querschnitt:sg] : en "
            "[Feld:sg] plastique et en [Biegung:sg] déviée, avec [Querkraft:un] qui retire de "
            "l’aire [Steg:au] ; avec plus de compression élastique et sur [Querschnitt:le] "
            "efficace. En outre [Knicken:le] et [Kippen:le], une fois maintenu latéralement."),
    (
        "Ein Kasten 800 × 600 mm mit Aussparung und Bewehrung jeder Art: Stablinien nach Teilung "
        "und nach Anzahl, eine verschmierte Fläche und ein einzelner Stab. Vier Schubwände tragen "
        "Torsion; dazu schiefe Biegung und Längszug mit dem Spannungsblock, jeder "
        "Gebrauchsnachweis bei erhöhter Anforderung und drei Spannung-Dehnung-Analysen. «Aus dem "
        "Balkensystem» nimmt die massgebenden Stellen eines Rahmens im Raum als weitere Lastfälle."
        " Im Feld geht die Biegung nicht auf: Querkraft und Torsion ziehen den Kasten längs."):
        (
            "Un caisson de 800 × 600 mm avec [Aussparung:un] et [Bewehrung:des] de toute sorte : "
            "lignes de [Stab:pl] selon [Teilung:le] et selon le nombre, une surface répartie et "
            "[Stab:un] isolée. Quatre [Schubwand:pl] reprennent [Torsion:le] ; en outre "
            "[Biegung:sg] déviée et traction longitudinale avec [Spannungsblock:le], chaque "
            "contrôle d’[Gebrauchstauglichkeit:sg] à exigences accrues et trois analyses "
            "[Spannung:sg]-[Dehnung:sg]. « Depuis [Balkensystem:le] » prend les endroits "
            "déterminants d’[Rahmen:un] spatial comme [Lastfall:pl] supplémentaires. En [Feld:sg],"
            " [Biegung:le] n’est pas satisfaite : [Querkraft:le] et [Torsion:le] tirent le caisson"
            " en long."),
    (
        "Ein Mikropfahl mit Rohr, sein Widerstand aus einem statischen Versuch: ohne Schichten und"
        " darum ohne Steifigkeit, mit Abrostung und η_i über dem Regelwert."):
        (
            "[Mikropfahl:Un] avec [Rohr:un], sa [Widerstand:sg] issue d’un essai statique : sans "
            "couches et donc sans [Steifigkeit:sg], avec [Abrostung:sg] et η_i au-dessus de la "
            "valeur usuelle."),
    (
        "Ein Mikropfahl mit Vollstab, die Mantelreibung aus dem geotechnischen Bericht, der "
        "Spitzendruck eingegeben. Schon leicht quer belastet trägt er nicht: ein gezogener Stab "
        "hält quer wenig."):
        (
            "[Mikropfahl:Un] avec [Stab:un] pleine, [Mantelreibung:le] issu [Bericht:du] "
            "géotechnique, [Spitzendruck:le] saisie. Déjà légèrement chargé transversalement, il "
            "ne porte pas : [Stab:un] tendue résiste peu transversalement."),
    (
        "Ein Pfeiler 1.5 × 2.6 m, 150 mm, am Kopf eingespannt und am Fuss gelenkig, 15 mm neben "
        "der Mitte."):
        (
            "[Pfeiler:Un] de 1.5 × 2.6 m, 150 mm, encastré en tête et articulé au pied, chargé à "
            "15 mm du centre."),
    (
        "Ein Rechteck 160 × 400 mm aus GL24h in Feuchteklasse 2 nach SIA 265: Zug, Druck und "
        "Biegung, Querkraft in beiden Richtungen mit Torsion, eine stossartige Last und der "
        "Beiwert der Höhe. Dazu Knicken und Kippen eines Stabs."):
        (
            "Un rectangle de 160 × 400 mm en GL24h, [Feuchteklasse:sg] 2 selon SIA 265 : traction,"
            " compression et [Biegung:sg], [Querkraft:sg] dans les deux directions avec "
            "[Torsion:sg], [Last:un] de type choc et le coefficient de hauteur. En outre "
            "[Knicken:le] et [Kippen:le] d’[Stab:un]."),
    (
        "Ein Rundrohr 219.1 × 8 aus S355, gefüllt mit Beton und vier ⌀16: im Rohr zählt der Beton "
        "ganz, nicht nur zu 85 %. Knicken unter Druck und Biegung."):
        (
            "[Rohr:Un] circulaire 219.1 × 8 en S355, rempli de [Beton:sg] et de quatre ⌀16 : dans "
            "[Rohr:le], [Beton:le] compte entièrement, pas seulement à 85 %. [Knicken:Sg] sous "
            "compression et [Biegung:sg]."),
    "Ein Streifen 2 × 20 m, das Grundwasser auf der Höhe der Sohle.":
        "Une semelle filante de 2 × 20 m, [Grundwasser:le] au niveau de [Fundamentsohle:le].",
    (
        "Ein Träger 400 × 800 mm mit drei Spanngliedern aus Y1860: vier Litzen im Verbund, eines "
        "ohne Verbund mit eingegebener Fläche und eigenen Faktoren der Vorspannung, zwei schlaffe "
        "mit Restfestigkeit. Am Auflager trägt das um 5° geneigte Glied die Querkraft mit, das um "
        "−4° geneigte wirkt ihr entgegen. Bei der Duktilität gilt die Regel über x/d nicht, wo "
        "Spannstahl in der Zugzone liegt, unten und links. Nach rechts zieht nur Betonstahl: dort "
        "geht x/d = 0.49 über die Grenze 0.35."):
        (
            "[Träger:Un] de 400 × 800 mm avec trois [Spannglied:pl] en Y1860 : quatre [Litze:pl] "
            "adhérents, un sans [Verbund:sg] avec une aire saisie et ses propres facteurs de "
            "[Vorspannung:sg], deux non précontraints avec [Widerstand:sg] résiduelle. Sur "
            "[Auflager:le], [Spannglied:le] incliné de 5° reprend une part de [Querkraft:le], "
            "celui incliné de −4° s’y oppose. Pour [Duktilität:le], la règle sur x/d ne s’applique"
            " pas là où [Spannstahl:le] se trouve dans la zone tendue, en bas et à gauche. Vers la"
            " droite, seul [Betonstahl:le] est tendu : là, x/d = 0.49 dépasse la limite 0.35."),
    (
        "Ein Träger als Balkensystem in Python: rechnen, die Momentenlinie aus dem Verlauf "
        "zeichnen und gegen q·L²/8 prüfen."):
        (
            "[Träger:Un] comme [Balkensystem:sg] en Python : calculer, tracer la courbe des "
            "[Moment:pl] à partir de leur évolution et la comparer à q·L²/8."),
    (
        "Ein Träger auf zwei Rollen: nichts hält ihn waagrecht. Statt Zahlen sagt das System, was "
        "ihm fehlt."):
        (
            "[Träger:Un] sur deux rouleaux : rien ne la retient horizontalement. Au lieu de "
            "nombres, le système dit ce qui lui manque."),
    "Ein Ufer 1 : 3: der See wird rasch von 7 m auf 1 m abgesenkt.":
        "Une berge 1 : 3 : le lac est abaissé rapidement de 7 m à 1 m.",
    (
        "Ein Unterzug 300 × 600 mm, gezeichnet. Vier Schubwände auf der Bügelachse schliessen eine"
        " Zelle, so trägt er Torsion; jede Wand kreuzt einen Schenkel des Bügels. Ein Lastfall mit"
        " Biegung, Querkraft und Torsion."):
        (
            "[Balken:Un] en retombée de 300 × 600 mm, dessinée. Quatre [Schubwand:pl] sur "
            "[Achse:le] [Bügel:des] ferment une cellule, ainsi elle reprend [Torsion:le] ; chaque "
            "[Wand:sg] croise une branche [Bügel:du]. [Lastfall:Un] avec [Biegung:sg], "
            "[Querkraft:sg] et [Torsion:sg]."),
    "Ein schlaffer Damm 6 × 40 m auf Auffüllung, Seeton und Ton, mit Wiederbelastung.":
        (
            "Un remblai souple de 6 × 40 m sur remblayage, argile lacustre et argile, avec "
            "rechargement."),
    (
        "Eine Baugrube, 6 m tief, mit einer Wand und einem vorgespannten Anker, dahinter eine "
        "Last. Wand und Anker halten im Gleitkreis mit."):
        (
            "Une fouille de 6 m de profondeur, avec [Wand:un] et [Anker:un] précontraint, derrière"
            " [Last:un]. [Wand:Le] et [Anker:le] contribuent à retenir dans le cercle de "
            "[Gleiten:sg]."),
    (
        "Eine Decke auf einem Profilblech SE 350 G unter 140 mm Beton, das Endfeld einer "
        "durchlaufenden Decke: im Feld Biegung, Querkraft und Längsschub. An der Stütze trägt ohne"
        " Betonstahl nichts den Zug."):
        (
            "[Decke:Un] sur [Blech:un] profilée SE 350 G sous 140 mm de [Beton:sg], [Feld:le] "
            "d’extrémité d’[Decke:un] continu : en [Feld:sg], [Biegung:sg], [Querkraft:sg] et "
            "[Längsschub:sg]. Sur [Stütze:le], sans [Betonstahl:sg], rien ne reprend la traction."),
    (
        "Eine Decke von 200 mm auf hinterschnittenen Rippen, oben ⌀10 alle 150 mm, ein Innenfeld "
        "unter zwei Einzellasten. An der Stütze trägt der Betonstahl; ein Fall mit Biegung um z "
        "zeigt, dass die Decke nur in einer Richtung trägt. Die Querkraft bleibt grau: so hohe "
        "Rippen rechnet das Werkzeug dafür noch nicht."):
        (
            "[Decke:Un] de 200 mm sur [Rippe:pl] rentrantes, en haut ⌀10 tous les 150 mm, "
            "[Feld:un] intérieure sous deux [Einzellast:pl]. Sur [Stütze:le], [Betonstahl:le] "
            "porte ; un cas avec [Biegung:sg] autour de z montre que [Decke:le] ne porte que dans "
            "une direction. [Querkraft:Le] reste gris : l’outil ne calcule pas encore de "
            "[Rippe:pl] aussi hautes pour cela."),
    (
        "Eine Decke von 300 mm aus C30/37 und B500B: die Bewehrung in y aussen, die in x innen, "
        "mit einer Zulage in der zweiten Lage. Drei Einwirkungen – im Feld, im Feld mit Druck und "
        "über der Stütze – und die Durchbiegung im Feld. Alles erfüllt."):
        (
            "[Decke:Un] de 300 mm en C30/37 et B500B : [Bewehrung:le] en y à l’extérieur, celle en"
            " x à l’intérieur, avec [Zulage:un] dans le deuxième lit. Trois [Einwirkung:pl] – en "
            "[Feld:sg], en [Feld:sg] avec compression et au-dessus de [Stütze:le] – et "
            "[Durchbiegung:le] en [Feld:sg]. Tout est satisfait."),
    (
        "Eine Eckstütze, die ohne Durchstanzbewehrung aufgeht; die Randstreifen reichen bis zum "
        "zweiten Rand."):
        (
            "[Stütze:Un] d’[Ecke:sg] qui ne nécessite pas [Durchstanzbewehrung:de] ; les bandes de"
            " [Rand:sg] vont jusqu’au second [Rand:sg]."),
    (
        "Eine Einwirkung mit viel Druck, deren Erfüllungsgrad am kürzesten Abstand zur Linie des "
        "Widerstands gemessen wird. Dazu ⌀40 in y unter der x-Bewehrung: die x-Bewehrung liegt so "
        "hoch, dass sie nicht mehr fliesst."):
        (
            "[Einwirkung:Un] avec beaucoup de compression, dont [Erfüllungsgrad:le] est mesuré à "
            "la plus courte distance de la ligne [Widerstand:du]. En outre ⌀40 en y sous "
            "[Bewehrung:le] en x : [Bewehrung:le] en x est placée si haut qu’elle ne plastifie "
            "plus."),
    (
        "Eine Innenstütze 400 × 400 mm mit 900 kN und einer Flächenlast: ohne Durchstanzbewehrung "
        "geht es nicht, das Werkzeug schlägt Leisten vor."):
        (
            "[Stütze:Un] intérieure de 400 × 400 mm avec 900 kN et [Flächenlast:un] : sans "
            "[Durchstanzbewehrung:sg], ça ne passe pas, l’outil propose des rails."),
    (
        "Eine Innenstütze mit 1000 kN: so viel, dass Leisten allein nicht reichen und es einen "
        "Stahlpilz braucht."):
        (
            "[Stütze:Un] intérieure avec 1000 kN : tellement que les rails seuls ne suffisent pas "
            "et qu’il faut [Stahlpilz:un]."),
    (
        "Eine Innenstütze unter einer Platte von 240 mm mit einem Stützenkopf 1200 × 1200 mm von "
        "320 mm: gerechnet an der Stütze mit der Dicke des Kopfs und an seiner Kante mit der der "
        "Platte, je mit eigenem Urteil. Ohne den Kopf bräuchte die Stütze Durchstanzbewehrung."):
        (
            "[Stütze:Un] intérieure sous [Platte:un] de 240 mm avec un chapiteau de 1200 × 1200 mm"
            " et 320 mm d’épaisseur : calculée au droit de [Stütze:le] avec l’épaisseur du "
            "chapiteau et à son [Kante:sg] avec celle de [Platte:le], chaque fois avec son propre "
            "verdict. Sans le chapiteau, [Stütze:le] nécessiterait [Durchstanzbewehrung:un]."),
    (
        "Eine Kellerwand 2 × 2.6 m, 150 mm: die Decke liegt 45 mm neben der Mitte, und der Hang "
        "schiebt das Haus ständig in ihrer Ebene, mit hoher Anforderung an die Verformung. Der "
        "Schub am Fuss geht nicht auf, und im Gebrauch reisst sie etwas zu weit auf."):
        (
            "[Wand:Un] enterrée de 2 × 2.6 m, 150 mm : [Decke:le] repose à 45 mm du centre, et "
            "la pente pousse la maison en permanence dans son plan, avec une exigence élevée quant"
            " à [Verformung:le]. [Schub:Le] au pied n’est pas satisfait, et en service ses "
            "[Riss:pl] s’ouvrent un peu trop."),
    (
        "Eine Platte 9 × 5.5 m auf einer Wand und drei Stützen, mit Trägern in zwei Stufen, nach "
        "der Streifenmethode mit festen 30 % in x. Eine Last von 18.6 kN/m² samt Eigengewicht; "
        "dazu m_x, m_y, die Lagerkräfte und M und V des Trägers, der auf den anderen liegt."):
        (
            "[Platte:Un] de 9 × 5.5 m sur [Wand:un] et trois [Stütze:pl], avec des [Träger:pl] sur"
            " deux niveaux, selon [Verfahren:le] des bandes avec 30 % fixes en x. [Last:Un] de "
            "18.6 kN/m² y compris [Eigengewicht:le] ; en outre m_x, m_y, [Auflagerkraft:les] et M "
            "et V de [Träger:le] qui repose sur les autres."),
    (
        "Eine Platte als Streifen von 500 mm: M und N gelten je Streifen, V je Meter. Die "
        "Bewehrung in x liegt aussen, die Querkraft trägt ohne Bügel. Im Feld geht sie nicht auf, "
        "die Durchbiegung auch nicht, und unter Dauerlast fliesst der Stahl – so sieht aus, was "
        "nicht erfüllt ist."):
        (
            "[Platte:Un] comme bande de 500 mm : M et N valent par bande, V par mètre. "
            "[Bewehrung:Le] en x se trouve à l’extérieur, [Querkraft:le] est repris sans "
            "[Bügel:pl]. En [Feld:sg], elle n’est pas satisfaite, [Durchbiegung:le] non plus, et "
            "sous [Last:un] permanente l’acier plastifie – voici à quoi ressemble ce qui n’est pas"
            " satisfait."),
    (
        "Eine Platte ganz in Python: Projekt, Materialien und Einwirkungen anlegen, rechnen, die "
        "Zusammenfassung drucken und jeden Erfüllungsgrad einzeln lesen."):
        (
            "[Platte:Un] entièrement en Python : créer [Projekt:le], [Material:les] et "
            "[Einwirkung:les], calculer, imprimer le résumé et lire chaque [Erfüllungsgrad:sg] "
            "séparément."),
    "Eine Platte rechnen": "Calculer [Platte:un]",
    (
        "Eine Rundstütze ⌀450 am Rand einer Platte von 300 mm, k_e aus der Exzentrizität statt aus"
        " der Näherung."):
        (
            "[Stütze:Un] circulaire ⌀450 au [Rand:sg] d’[Platte:un] de 300 mm, k_e à partir de "
            "[Ausmitte:le] au lieu de [Näherung:le]."),
    (
        "Eine Stütze 400 × 400 mm, einachsig gerechnet, mit charakteristischen Werten: Druck und "
        "Zug, Knicken nach unten und zur Seite mit Kriechen, eine Analyse aus vorgegebenen "
        "Randdehnungen und die Biegesteifigkeit unter Druck."):
        (
            "[Stütze:Un] de 400 × 400 mm, calculée uniaxialement, avec [charakteristischer "
            "Wert:des] : compression et traction, [Knicken:sg] vers le bas et sur le côté avec "
            "[Kriechen:sg], une analyse à partir de [Dehnung:pl] de [Rand:sg] imposées et "
            "[Biegesteifigkeit:le] sous compression."),
    (
        "Eine Wand 6 × 2.7 m aus Kalksandstein, 175 mm, mit einer Türe und zwei Fenstern, über "
        "ihnen ein Betonsturz und ein vorfabrizierter. Die Decke liegt 20 mm ausmittig auf; Wind "
        "in der Ebene und quer, Erdbeben quer zur Wand. Sie trennt zwei Brandabschnitte mit REI "
        "60. Im Erdbeben ist die Normalkraft in zwei Pfeilern etwas zu hoch."):
        (
            "[Wand:Un] de 6 × 2.7 m en silico-calcaire, 175 mm, avec une porte et deux fenêtres, "
            "au-dessus d’elles [Sturz:un] en [Beton:sg] et un préfabriqué. [Decke:Le] repose de "
            "manière excentrée de 20 mm ; [Wind:sg] dans le plan et transversal, [Erdbeben:sg] "
            "perpendiculaire à [Wand:le]. Elle sépare deux compartiments d’[Brand:sg] avec REI 60."
            " En cas de [Erdbeben:sg], [Normalkraft:le] dans deux [Pfeiler:pl] est un peu trop "
            "élevé."),
    (
        "Eine Wand zwischen zwei Querwänden: den Wind trägt sie auch über ein waagrechtes Gewölbe."
        " Als Aussenwand liegt die Decke nur auf 125 mm ihrer Dicke."):
        (
            "[Wand:Un] entre deux [Wand:pl] transversales : elle porte aussi [Wind:le] par "
            "[Gewölbe:un] horizontale. Comme [Wand:sg] extérieure, elle ne porte [Decke:le] que "
            "sur 125 mm de son épaisseur."),
    (
        "Eine Wandscheibe 6 × 3 m mit einer Türe, links fest, rechts auf Rollen, oben zwei Lasten,"
        " eine schräg. «Fachwerk suchen» findet im Raster von 1 m das leichteste Fachwerk – Runde "
        "um Runde, zum Zusehen."):
        (
            "[Scheibe:Un] de 6 × 3 m avec une porte, fixe à gauche, sur rouleaux à droite, deux "
            "[Last:pl] en haut, dont une inclinée. « Chercher [Fachwerk:un] » trouve dans une "
            "trame de 1 m [Fachwerk:le] le plus léger – tour après tour, sous vos yeux."),
    (
        "Eine kleine Studie: dieselbe Decke in sieben Dicken rechnen, den kleinsten Erfüllungsgrad"
        " zeichnen und sagen, ab welcher Dicke alles aufgeht."):
        (
            "Une petite étude : calculer le même [Decke:sg] en sept épaisseurs, tracer "
            "[Erfüllungsgrad:le] le plus petit et dire à partir de quelle épaisseur tout est "
            "satisfait."),
    (
        "Eine lange Ovalstütze 1200 × 300 mm in einer Bodenplatte von 400 mm, Stufe 3 mit Momenten"
        " von Hand und eine Aussparung neben der Ecke."):
        (
            "Une longue [Stütze:sg] ovale 1200 × 300 mm dans un radier de 400 mm, niveau 3 avec "
            "[Moment:pl] saisis à la main et [Aussparung:un] près [Ecke:du]."),
    "Eine unendlich lange Böschung im Erdbeben, das Wasser hangparallel 1.5 m unter dem Gelände.":
        (
            "[Böschung:Un] de longueur infinie sous [Erdbeben:sg], l’eau parallèle au versant 1.5 "
            "m sous le terrain."),
    "Einzelfundament": "[Fundament:Sg] isolée",
    "Erstes Diagramm": "Premier [Diagramm:sg]",
    "Gefülltes Rohr": "[Rohr:Sg] rempli",
    "Gemischte Werte": "Valeurs mixtes",
    "Geschossdecke": "[Decke:Sg] [Geschoss:de]",
    "Hang im Erdbeben": "Versant sous [Erdbeben:sg]",
    "Hinterschnittene Blechdecke": "[Blechverbunddecke:Sg] à profil rentrant",
    "Holzträger": "[Träger:Sg] en [Holz:sg]",
    "Im Kies": "Dans le gravier",
    "Im Ton": "Dans l’argile",
    (
        "Je Material eigene Werte: in der Tragsicherheit der Beton charakteristisch und der Stahl "
        "mit Bemessungswerten – ein Widerstand heisst dann R –, in der Stahlspannung umgekehrt. "
        "Dazu eine Spannung-Dehnung-Analyse."):
        (
            "Des valeurs propres à chaque [Material:sg] : pour [Tragsicherheit:le], [Beton:le] "
            "avec [charakteristischer Wert:des] et l’acier avec [Bemessungswert:des] – "
            "[Widerstand:un] s’appelle alors R –, pour [Spannung:le] de l’acier, l’inverse. En "
            "plus, une analyse [Spannung:sg]-[Dehnung:sg]."),
    (
        "Jede Vorlage eines Querschnitts, Stahlprofile um beide Achsen, Kennwerte von Hand, eine "
        "Platte und eine Querschnittsanalyse als Querschnitt, ein eigenes Material; Gelenke, "
        "Federn am Lager, Bettung und feste Linienlager; jede Art Last, auch projiziert."):
        (
            "Chaque [Vorlage:sg] de [Querschnitt:sg], [Profil:pl] en acier autour des deux "
            "[Achse:pl], [Kennwert:pl] saisies à la main, [Platte:un] et [Querschnittsanalyse:un] "
            "comme [Querschnitt:sg], [Material:un] propre ; [Gelenk:pl], [Lager:pl] à ressort, "
            "[Bettung:sg] et [Auflager:pl] linéaires fixes ; tout type de [Last:sg], aussi "
            "projetée."),
    "Jede Wahl": "Toutes les options",
    (
        "Jeder Nachweis der Platte auf einmal: erhöhte Anforderung an die Risse mit allen "
        "Schaltern, Bügel als Querkraftbewehrung, Knicken einer Wand, die Durchbiegung im Feld und"
        " am Kragarm, Stahlspannungen häufig und quasi-ständig, dazu vier "
        "Spannung-Dehnung-Analysen. Nicht auf gehen die Zwängung aus Normalkraft, knapp, und das "
        "spröde Versagen unter Zug: oben reicht ⌀12 dafür nicht."):
        (
            "Chaque [Nachweis:sg] [Platte:du] en une fois : exigences accrues pour [Riss:les] avec"
            " tous les interrupteurs, [Bügel:pl] comme [Querkraftbewehrung:sg], [Knicken:sg] "
            "d’[Wand:un], [Durchbiegung:le] en [Feld:sg] et sur [Kragarm:le], [Spannung:pl] de "
            "l’acier fréquentes et quasi permanentes, plus quatre analyses "
            "[Spannung:sg]-[Dehnung:sg]. Ne sont pas satisfaites : [Zwängung:le] due "
            "[Normalkraft:au], de justesse, et [Bruch:le] fragile en traction : en haut, ⌀12 n’y "
            "suffit pas."),
    "Kastenträger": "[Träger:Sg] en caisson",
    "Kellerwand am Hang": "[Wand:Sg] enterrée dans un versant",
    "Kern ohne Querschnitt": "[Kern:Sg] sans [Querschnitt:sg]",
    "Kolloquium 4": "Colloque 4",
    "Kolloquium 4 nach FEM": "Colloque 4 par la FEM",
    "Kürzester Abstand": "Distance la plus courte",
    "Langer Streifen": "Longue bande",
    "Mikropfahl aus einem Versuch": "[Mikropfahl:Sg] d’après un essai",
    "Mikropfahl mit Vollstab": "[Mikropfahl:Sg] à [Stab:sg] pleine",
    "Mit Stahlpilz": "Avec [Stahlpilz:un]",
    "Momentenlinie": "[Diagramm:Sg] [Moment:des]",
    "Nach SIMP": "Selon SIMP",
    (
        "Näherungsstufe 3 mit Momenten und r_s von Hand: senkrecht zum Rand steigt r_s auf zwei "
        "Drittel der Breite des Stützstreifens."):
        (
            "Niveau [Näherung:de] 3 avec [Moment:pl] et r_s saisis à la main : perpendiculairement"
            " [Rand:au], r_s monte aux deux tiers de la largeur [Stützstreifen:du]."),
    "Rahmen": "[Rahmen:Sg]",
    "Rahmen im Raum": "[Rahmen:Sg] dans l’espace",
    "Randstütze in Stufe 3": "[Stütze:Sg] de [Rand:sg] au niveau 3",
    "Rasche Absenkung": "Abaissement rapide",
    "Raumrahmen": "[Rahmen:Sg] spatial",
    "Rechenarten": "Modes de [Berechnung:sg]",
    "Schwingzeit von Hand": "Période de vibration saisie à la main",
    "Spannbeton": "[Spannbeton:Sg]",
    "Spannungsblock": "[Spannungsblock:Sg]",
    "Stahlträger": "[Träger:Sg] en acier",
    "Starres Bauwerk": "[Bauwerk:Sg] rigide",
    "Streifen von 500 mm": "Bande de 500 mm",
    "Stütze mit Knicken": "[Stütze:Sg] avec [Knicken:sg]",
    (
        "Stützen aus Beton, Stahl und Holz mit je anderem Lager, Riegel in x und y – einer "
        "gedreht, einer mit Gelenk –, ein geneigter Kragarm und ein gebetteter Fundamentbalken. "
        "Querschnitte nach Vorlage, als Profil, von Hand, aus einer Platte und aus einer "
        "Querschnittsanalyse; Lasten in jeder Richtung, Torsion und Lasten an Knoten."):
        (
            "[Stütze:Pl] en [Beton:sg], en acier et en [Holz:sg], chacune avec [Lager:un] "
            "différent, traverses en x et en y – l’une tournée, l’autre avec [Gelenk:un] –, "
            "[Kragarm:un] incliné et [Balken:un] de [Fundament:sg] sur [Bettung:sg]. "
            "[Querschnitt:Pl] d’après [Vorlage:un], comme [Profil:sg], à la main, tirées "
            "d’[Platte:un] et d’[Querschnittsanalyse:un] ; [Last:pl] dans chaque direction, "
            "[Torsion:sg] et [Last:pl] [Knoten:aux]."),
    "Stützenkopf": "Chapiteau",
    "Tief eingebunden": "Profondément encastré",
    "Turm": "Tour",
    (
        "T₁ von Hand und ohne Kern: die Kräfte je Geschoss bleiben ohne Verteilung auf Wände. In y"
        " ist T₁ länger als 4·T_C, der Grundriss ist nicht regelmässig und das Dach schwerer als "
        "das Erdgeschoss – das Verfahren gilt hier nicht."):
        (
            "T₁ saisie à la main et sans [Kern:sg] : les forces par [Geschoss:sg] ne sont pas "
            "réparties sur des [Wand:pl]. En y, T₁ est plus longue que 4·T_C, [Grundriss:le] n’est"
            " pas régulière et le toit est plus lourd que le rez-de-chaussée – [Verfahren:le] ne "
            "s’applique pas ici."),
    "Undrainiert": "Non drainé",
    (
        "Undrainierter Ton mit geneigter Sohle und geneigtem Gelände. Eine Kombination ist so "
        "schräg, dass es keinen Grundbruchwiderstand gibt – grau –, und das Gleiten geht nicht "
        "auf."):
        (
            "Argile non drainée avec [Fundamentsohle:un] inclinée et un terrain incliné. Une "
            "combinaison est si oblique qu’il n’y a aucune [Widerstand:sg] à [Grundbruch:le] – en "
            "gris –, et [Gleiten:le] n’est pas satisfait."),
    (
        "Undrainierter Ton, ein Fundament 1.2 × 1.2 m, 2 m tief eingebunden. Der Grundbruch geht "
        "nicht auf."):
        (
            "Argile non drainée, [Fundament:un] de 1.2 × 1.2 m, fondée à 2 m de profondeur. "
            "[Grundbruch:Le] n’est pas satisfaite."),
    "Unendlich lang im Erdbeben": "De longueur infinie, sous [Erdbeben:sg]",
    "Unendlich lange Böschung": "[Böschung:Sg] de longueur infinie",
    "Unterzug mit Torsion": "[Balken:Sg] en retombée avec [Torsion:sg]",
    "Verbundträger": "[Träger:Sg] mixte",
    "Verbundträger mit Dübeln": "[Träger:Sg] mixte avec [Dübel:pl]",
    (
        "Vier Geschosse auf einem Kern aus vier getrennten Wänden, gezeichnet in der "
        "Querschnittsanalyse: jede Wand zählt um ihren eigenen Schwerpunkt, und am Fuss trägt jede"
        " ihren Anteil. Grund- und Aufriss sind regelmässig – erfüllt."):
        (
            "Quatre [Geschoss:pl] sur [Kern:un] de quatre [Wand:pl] séparées, tracé dans "
            "[Querschnittsanalyse:le] : chaque [Wand:sg] compte autour de son propre "
            "[Schwerpunkt:sg], et au pied chacune porte sa part. [Grundriss:Le] et l’élévation "
            "sont régulières – satisfait."),
    (
        "Vier Stützen 300 × 300 mm, am Fuss eingespannt, und ein Kranz aus Riegeln 300 × 500 mm "
        "über 6 × 4 m. Das Eigengewicht von selbst, eine Nutzlast auf den Riegeln und Wind in y an"
        " zwei Ecken: Momente um beide Achsen, Normalkräfte, Verschiebung und Lagerkräfte."):
        (
            "Quatre [Stütze:pl] 300 × 300 mm, encastrées au pied, et une ceinture de traverses 300"
            " × 500 mm sur 6 × 4 m. [Eigengewicht:Le] automatiquement, [Nutzlast:un] sur les "
            "traverses et [Wind:du] en y à deux [Ecke:pl] : [Moment:pl] autour des deux "
            "[Achse:pl], [Normalkraft:pl], [Verschiebung:pl] et [Auflagerkraft:pl]."),
    "Wand mit Öffnungen": "[Wand:Sg] avec [Öffnung:pl]",
    "Wand zwischen Querwänden": "[Wand:Sg] entre [Wand:pl] transversales",
    "Wandscheibe mit Türe": "[Scheibe:Sg] avec porte",
    "Wasser über der Sohle": "Eau au-dessus [Fundamentsohle:du]",
    (
        "Wie der Beton rechnet, je Nachweis gewählt: die Tragsicherheit präzise mit der Parabel "
        "und charakteristischen Werten, die Stahlspannungen einmal mit dem Spannungsblock 0.85·x "
        "und einmal präzise, das Knicken mit eigener Wahl für Verformung und Widerstand."):
        (
            "Comment [Beton:le] est calculé, choisi par [Nachweis:sg] : [Tragsicherheit:le] en "
            "précis avec la parabole et [charakteristischer Wert:des], [Spannung:les] de l’acier "
            "une fois avec [Spannungsblock:le] 0.85·x et une fois en précis, [Knicken:le] avec un "
            "choix propre pour [Verformung:le] et [Widerstand:le]."),
    "Wie dick muss die Decke sein?": "Quelle doit être l’épaisseur [Decke:du] ?",
    "Wohnhaus": "[Gebäude:Sg] d’habitation",
    (
        "Zwei Platten verschiedener Dicke in einem L, von selbst in Streifen geteilt, mit einer "
        "Zone, einer eingespannten Wand, einem Rand an einer Symmetrieachse und einer Stütze mit "
        "Stützenbereich von Hand; daneben eine schiefe Platte, deren Streifen ihren Rändern "
        "folgen. Lasten auf einer ganzen Platte, gezeichnet, längs einer Linie und an einem Punkt."):
        (
            "Deux [Platte:pl] d’épaisseurs différentes en L, divisées automatiquement en bandes, "
            "avec une zone, [Wand:un] encastrée, [Rand:un] sur [Achse:un] de symétrie et "
            "[Stütze:un] avec une zone [Stütze:de] saisie à la main ; à côté, [Platte:un] biaise "
            "dont les bandes suivent les [Rand:pl]. [Last:Pl] sur une [Platte:sg] entière, "
            "tracées, le long d’une ligne et en un point."),
    (
        "Zwei Stützen von 4 m und ein Riegel von 6 m, der Riegel mit dem Querschnitt eines "
        "Unterzugs aus der Querschnittsanalyse. Links eingespannt, rechts eine Pendelstütze; "
        "Eigengewicht, Auflast und Wind, kombiniert in Tragsicherheit und Gebrauch."):
        (
            "Deux [Stütze:pl] de 4 m et une traverse de 6 m, la traverse avec [Querschnitt:le] "
            "d’[Balken:un] en retombée tirée [Querschnittsanalyse:du]. [Einspannung:Un] à gauche, "
            "à droite une [Stütze:sg] pendulaire ; [Eigengewicht:sg], [Auflast:sg] et [Wind:sg], "
            "combinés en [Tragsicherheit:sg] et [Gebrauchstauglichkeit:sg]."),
    "{grund} ({namen})": "{grund} ({namen})",
    "das Material gemäss Querschnitt": "[Material:le] selon [Querschnitt:le]",
    "{staebe} {n:ist|sind} im System kein Stab mehr.":
        "{staebe} {n:n’est|ne sont} plus [Stab:un] du système.",
    "{staebe} {n:nimmt|nehmen} {was}, aber {grund}":
        "{staebe} {n:prend|prennent} {was}, mais {grund}",
    "{name} und {anderes} haben dieselbe Kennung '{kennung}'.":
        "{name} et {anderes} ont le même identifiant ’{kennung}’.",
    (
        "{name} verweist mit {wert} statt mit der Kennung eines Knotens – gezeichnet wird mit dem "
        "Baukasten (polygon, stab, stablinie, …)."):
        (
            "{name} renvoie à {wert} au lieu de l’identifiant d’[Knoten:un] – on dessine avec la "
            "boîte à outils (polygon, stab, stablinie, …)."),
    "{name}, innen": "{name}, intérieur",
    "{name}: den Knoten '{knoten}' gibt es nicht.": "{name} : [Knoten:le] ’{knoten}’ n’existe pas.",
    "Das Balkensystem «{name}» hat noch keine Kombination.":
        "[Balkensystem:Le] « {name} » n’a pas encore de combinaison.",
    "Das Balkensystem «{name}» rechnet nicht – warum, steht bei ihm.":
        "[Balkensystem:Le] « {name} » ne se calcule pas – la raison y est indiquée.",
    "Das gewählte Balkensystem gibt es nicht mehr – ein anderes wählen.":
        "[Balkensystem:Le] choisi n’existe plus – en choisir un autre.",
    "Im System hat noch kein Stab «{name}» als Querschnitt.":
        "Dans le système, [Stab:aucun] n’a encore « {name} » comme [Querschnitt:sg].",
    "Noch kein Stab gewählt.": "Pas encore [Stab:de] choisie.",
    "Stellen aus dem Balkensystem «{system}»": "Endroits issus [Balkensystem:du] « {system} »",
    "das Material «{name}»": "[Material:le] « {name} »",
    "die Stäbe mit dieser Querschnittsanalyse als Querschnitt":
        "[Stab:les] ayant cette [Querschnittsanalyse:sg] comme [Querschnitt:sg]",
    "die gewählten Stäbe": "[Stab:les] choisies",
    "die {welche} «{name}» rechnet nicht ({grund}).":
        "{welche} « {name} » ne se calcule pas ({grund}).",
    "{einen} des Projekts": "{einen} [Projekt:du]",
    "{welche} «{name}»": "{welche} « {name} »",
    "«{name}» bringt keines mit – das tut nur einer aus einer {quellen}.":
        (
            "« {name} » n’en apporte aucun – seule une [Querschnitt:sg] issue d’une {quellen} en "
            "apporte un."),
    "R_a,k auf Zug": "R_a,k en traction",
    "um y – stark": "autour de y – fort",
    "um z – schwach": "autour de z – faible",
    "Ein Querschnitt kommt aus einer «{erste}» oder einer «{zweite}», nicht aus «{art}».":
        (
            "Une [Querschnitt:sg] provient d’une « {erste} » ou d’une « {zweite} », pas de "
            "« {art} »."),
    "ein Mass «{mass}» gibt es bei «{vorlage}» nicht. Möglich sind: {moeglich}.":
        "la cote « {mass} » n’existe pas pour « {vorlage} ». Sont possibles : {moeglich}.",
    "einen Kennwert «{kennwert}» gibt es nicht. Möglich sind: {moeglich}.":
        "la caractéristique « {kennwert} » n’existe pas. Sont possibles : {moeglich}.",
    (
        "Diese Datei trägt keine Datenfassung: sie ist vor dem 4. Dezember 2026 gespeichert, vor "
        "Fassung 1.0 des Werkzeugs, oder stammt nicht von ihm. So alte Dateien öffnet es nicht "
        "mehr. Fassung 1.2 öffnet sie noch: dort öffnen und speichern, dann geht sie auch hier "
        "auf."):
        (
            "Ce [Datei:sg] ne porte aucune version des données : il a été enregistré avant le 4 "
            "décembre 2026, avant la version 1.0 de l’outil, ou ne provient pas de lui. L’outil "
            "n’ouvre plus des [Datei:pl] aussi anciens. La version 1.2 l’ouvre encore : l’ouvrir "
            "et l’enregistrer là-bas, il s’ouvrira alors aussi ici."),
    "Lagerverdrehung": "[Verdrehung:Sg] [Auflager:de]",
    "Lagerverschiebung": "[Verschiebung:Sg] [Auflager:de]",
    (
        "Ein Eigengewicht gibt es hier nicht – ohne Material wiegt kein Stab etwas; {faelle} "
        "{n:bekommt|bekommen} keines."):
        (
            "Il n’y a pas [Eigengewicht:de] ici – sans [Material:sg], [Stab:aucun] ne pèse quoi "
            "que ce soit ; {faelle} n’en {n:reçoit|reçoivent} pas."),
    "Wert am Anfang": "Valeur au début",
    "Wert am Ende": "Valeur à la fin",
    "Zahl": "Nombre",
    "{linie.kennung} lässt sich nur zwischen Anfang und Ende teilen.":
        "{linie.kennung} ne peut être divisée qu’entre son début et sa fin.",
    "Balken mit q und F": "[Balken:Sg] avec q et F",
    "Balkensysteme analytisch": "[Balkensystem:Pl] analytiques",
    "Dreieckslast": "[Last:Sg] triangulaire",
    (
        "Ein Balken auf zwei Lagern unter einer Last, die von 0 auf q steigt: das grösste Moment "
        "√3·qL²/27 bei x = √3·L/3. Die grösste Durchbiegung steht nur genähert da, bei x ≈ 0.519·L"
        " – ihre Stelle löst eine Gleichung vierten Grades."):
        (
            "[Balken:Un] sur deux [Auflager:pl] sous [Last:un] qui croît de 0 à q : le plus grand "
            "[Moment:sg] √3·qL²/27 en x = √3·L/3. La plus grande [Durchbiegung:sg] n’est donnée "
            "qu’approximativement, en x ≈ 0.519·L – sa position résout une équation du quatrième "
            "degré."),
    (
        "Ein Balken der Länge L auf zwei Lagern unter der Gleichlast q: in der Mitte das Moment "
        "qL²/8 und die Verschiebung u_z = −5qL⁴/(384EI), an den Lagern je qL/2."):
        (
            "[Balken:Un] de longueur L sur deux [Auflager:pl] sous [Last:le] uniforme q : au "
            "milieu [Moment:le] qL²/8 et [Verschiebung:le] u_z = −5qL⁴/(384EI), [Auflager:aux] "
            "qL/2 chacun."),
    (
        "Ein Balken unter q und einer Einzellast F, allgemein gerechnet: wo das grösste Moment "
        "liegt, hängt davon ab, wie F zu qL steht, und steht darum nicht da. Unter «Vereinfachen» "
        "lässt sich F = qL festlegen."):
        (
            "[Balken:Un] sous q et [Einzellast:un] F, calculée en termes généraux : l’endroit du "
            "plus grand [Moment:sg] dépend de la relation entre F et qL, et n’est donc pas "
            "indiqué. Sous « Simplifier », on peut fixer F = qL."),
    (
        "Ein Rahmen mit dehnstarrem Riegel, einer doppelt so steifen Stütze mit Gelenk, einer "
        "Wegfeder und einer Drehfeder; Gleich-, Dreiecks- und Einzellast, ein Moment, ein Lager, "
        "das sich senkt, und eine Kombination – vereinfacht in EI und q."):
        (
            "[Rahmen:Un] avec une traverse axialement rigide, [Stütze:un] deux fois plus rigide "
            "avec [Gelenk:un], un ressort de [Verschiebung:sg] et un ressort de [Verdrehung:sg] ; "
            "[Last:les] uniforme, triangulaire et ponctuelle, [Moment:un], [Auflager:un] qui "
            "s’abaisse, et une combinaison – simplifié en EI et q."),
    "Einfacher Balken": "[Balken:Sg] simple",
    "Rahmen in Zeichen": "[Rahmen:Sg] en symboles",
    "Rahmen mit starrem Riegel": "[Rahmen:Sg] à traverse rigide",
    (
        "Zwei Felder der Länge L unter q: über der mittleren Stütze das Moment −qL²/8, in jedem "
        "Feld 9qL²/128, 3L/8 vom äusseren Lager; die Lagerkräfte 3qL/8, 5qL/4 und 3qL/8."):
        (
            "Deux [Feld:pl] de longueur L sous q : sur [Auflager:le] central [Moment:le] −qL²/8, "
            "dans chaque [Feld:sg] 9qL²/128, à 3L/8 de [Auflager:le] extérieur ; "
            "[Auflagerkraft:les] 3qL/8, 5qL/4 et 3qL/8."),
    (
        "Zwei eingespannte Stützen der Höhe L, die sich nicht dehnen, und ein Riegel, der sich "
        "weder biegt noch dehnt (EI und EA ∞). Eine Kraft F waagrecht am Kopf: jede Stütze nimmt "
        "F/2, oben und unten mit dem Moment FL/4, und der Riegel verschiebt sich um FL³/(24EI)."):
        (
            "Deux [Stütze:pl] encastrées de hauteur L, qui ne s’allongent pas, et une traverse qui"
            " ne fléchit ni ne s’allonge (EI et EA ∞). Une force F horizontale en tête : chaque "
            "[Stütze:sg] reprend F/2, en haut et en bas avec [Moment:le] FL/4, et la traverse se "
            "déplace de FL³/(24EI)."),
    "Zweifeldträger": "[Balken:Sg] à deux [Feld:pl]",
    (
        "Dieselbe Wand mit «Zug nur waagrecht und senkrecht»: Zugstäbe liegen wie eine Bewehrung, "
        "hier im Raster von 0.5 m. Dann «Fachwerk suchen»."):
        (
            "La même [Wand:sg] avec « Traction seulement horizontale et verticale » : les [Zugband:pl] sont disposés comme [Bewehrung:un], ici avec une trame de 0.5 m. Puis « Chercher "
            "[Fachwerk:un] »."),
    "'{feld}' ist keine Zahl": "« {feld} » n’est pas un nombre",
    "bleibt, solange noch darauf zeigt: {verweise}.":
        "reste tant que quelque chose y renvoie encore : {verweise}.",
    (
        "der Boden «{boden}» ist gesättigt mit γ_g = {gamma_g:g} kN/m³ nicht schwerer als das "
        "Wasser «{wasser}» mit γ_w = {gamma_w:g} kN/m³ – unter dem Grundwasser trüge er nichts."):
        (
            "[Boden:le] « {boden} », saturé avec γ_g = {gamma_g:g} kN/m³, n’est pas plus lourd que"
            " l’eau « {wasser} » avec γ_w = {gamma_w:g} kN/m³ – sous [Grundwasser:le], il ne "
            "porterait rien."),
    "jede Kombination ist ausgeschaltet": "toutes les combinaisons sont désactivées",
    "noch keine Kombination – unter «Einwirkungen» eine anlegen":
        "pas encore de combinaison – en créer une sous « [Einwirkung:Pl] »",
    "{wo}: der Hang wählt jetzt den Boden {boeden}, mit den bisherigen Werten.":
        "{wo} : le versant choisit désormais [Boden:le] {boeden}, avec les valeurs précédentes.",
    (
        "{wo}: statt {werte} ist jetzt der Boden «{boden}» mit diesen Werten gewählt, unter dem "
        "Grundwasser mit γ_g = {gamma_g:g} kN/m³ wie bisher."):
        (
            "{wo} : au lieu de {werte}, [Boden:le] « {boden} » avec ces valeurs est désormais "
            "choisi, sous [Grundwasser:le] avec γ_g = {gamma_g:g} kN/m³ comme jusqu’ici."),
    (
        "{wo}: {n:die Schicht|die Schichten} {schichten} und der Hang wählen jetzt {m:den "
        "Boden|die Böden} {boeden}, mit den bisherigen Werten."):
        (
            "{wo} : {n:la couche|les couches} {schichten} et le versant choisissent désormais "
            "{m:[Boden:le]|[Boden:les]} {boeden}, avec les valeurs précédentes."),
    (
        "{wo}: {n:die Schicht|die Schichten} {schichten} {n:wählt|wählen} jetzt {m:den Boden|die "
        "Böden} {boeden}, mit den bisherigen Werten und unter dem Grundwasser mit γ_g = γ wie "
        "bisher."):
        (
            "{wo} : {n:la couche|les couches} {schichten} {n:choisit|choisissent} désormais "
            "{m:[Boden:le]|[Boden:les]} {boeden}, avec les valeurs précédentes et sous "
            "[Grundwasser:le] avec γ_g = γ comme jusqu’ici."),
    (
        "{wo}: {n:die Schicht|die Schichten} {schichten} {n:wählt|wählen} jetzt {m:den Boden|die "
        "Böden} {boeden}, mit den bisherigen Werten."):
        (
            "{wo} : {n:la couche|les couches} {schichten} {n:choisit|choisissent} désormais "
            "{m:[Boden:le]|[Boden:les]} {boeden}, avec les valeurs précédentes."),
    "«{name}» ist {keines}": "« {name} » ne correspond à {keines}",
    "Auffüllung": "Remblai",
    "Gehängelehm": "Limon colluvial",
    "Hanglehm": "Limon de pente",
    "Hangschutt": "Éboulis de pente",
    "Kies": "Gravier",
    "Kies, sandig": "Gravier sableux",
    "Kiessand": "Sable et gravier",
    "Moräne": "Moraine",
    "Sand": "Sable",
    "Sand, gesättigt": "Sable saturé",
    "Sand, siltig": "Sable limoneux",
    "Seeton": "Argile lacustre",
    "Seeton, vorbelastet": "Argile lacustre surconsolidée",
    "Silt, sandig": "Limon sableux",
    "Silt, tonig": "Limon argileux",
    "Ton": "Argile",
    "Ton, gesättigt": "Argile saturée",
    "Ton, mittelsteif": "Argile moyennement raide",
    "Ton, siltig": "Argile limoneuse",
    "Ton, steif": "Argile raide",
    "Ton, weich": "Argile molle",
    "Ufersand": "Sable de rive",
    "Anteil des Ruhedrucks μ": "Part [Erddruck:du] au repos μ",
    (
        "Der Erdwiderstand vor dem Fuss einer Stützmauer, 1.5 m tief in der Moräne: die Mauer "
        "drückt in den Boden, bis er vor ihr nach oben gleitet."):
        (
            "[Erdwiderstand:Le] devant le pied d’un mur de soutènement, à 1.5 m de profondeur dans"
            " la moraine : le mur pousse contre [Boden:le] jusqu’à ce qu’il glisse vers le haut "
            "devant lui."),
    (
        "Eine Kellerwand, 3 m hoch, von den Decken gehalten: auf sie drückt der Ruhedruck. Hinter "
        "ihr eine Auffüllung über sandigem Kies, das Grundwasser 1.8 m tief, auf dem Gelände "
        "Verkehr."):
        (
            "[Wand:Un] de cave, haute de 3 m, tenue par [Decke:les] : [Erddruck:le] au repos agit "
            "sur elle. Derrière elle, un remblai sur du gravier sableux, [Grundwasser:le] à 1.8 m "
            "de profondeur, du trafic sur le terrain."),
    (
        "Eine Stützmauer, 5 m hoch und um 10° geneigt, hinter ihr Gelände, das um 20° ansteigt, "
        "mit Auflast, auf Hangschutt über Moräne. Der Gleitkeil knickt an der Grenze der "
        "Schichten; ein Hinweis nennt für so steiles Gelände den erhöhten aktiven Erddruck."):
        (
            "Un mur de soutènement, haut de 5 m et incliné de 10°, derrière lui un terrain qui "
            "monte de 20°, avec [Auflast:sg], sur des éboulis de pente au-dessus de la moraine. Le"
            " coin de [Gleiten:sg] forme un coude à la limite entre les couches ; [Hinweis:un] "
            "indique [Erddruck:le] active majorée pour un terrain aussi raide."),
    (
        "Eine Wand im Seeton, undrainiert: ohne Reibung, mit s_u. Oben drückte die Kohäsion den "
        "Erddruck unter null – dort gilt der kleinste Erddruck von 5 kN/m²."):
        (
            "[Wand:Un] dans l’argile lacustre, non drainée : sans frottement, avec s_u. En haut, "
            "[Kohäsion:le] ferait passer [Erddruck:le] sous zéro – là s’applique [Erddruck:le] "
            "minimale de 5 kN/m²."),
    (
        "Eine glatte Wand im Kies, die nur wenig nachgibt: der erhöhte aktive Erddruck, halb "
        "zwischen aktivem Erddruck und Ruhedruck. Das Gelände fällt, das Grundwasser steht 2 m "
        "tief."):
        (
            "[Wand:Un] lisse dans le gravier, qui ne cède que peu : [Erddruck:le] active majorée, "
            "à mi-chemin entre [Erddruck:le] active et [Erddruck:le] au repos. Le terrain descend,"
            " [Grundwasser:le] se trouve à 2 m de profondeur."),
    "Erhöht aktiv": "Active majorée",
    "Geneigte Stützmauer": "Mur de soutènement incliné",
    "Höhe der Wand H": "Hauteur [Wand:du] H",
    "Kellerwand mit Wasser": "[Wand:Sg] de cave avec de l’eau",
    "Lastbeiwert γ_G,Q": "Coefficient de [Last:sg] γ_G,Q",
    "Lastbeiwert γ_W": "Coefficient de [Last:sg] γ_W",
    "Neigung der Wand α": "Inclinaison [Wand:du] α",
    "Neigung des Geländes β": "Inclinaison du terrain β",
    "Ständige Auflast q_G": "[Auflast:Sg] permanente q_G",
    "Stützmauer passiv": "Mur de soutènement en [Erdwiderstand:sg]",
    "Undrainierter Ton": "Argile non drainée",
    "Veränderliche Auflast q_Q": "[Auflast:Sg] variable q_Q",
    "Erdwiderstand mit Wasser": "[Erdwiderstand:Sg] avec de l’eau",
    "Kellerwand": "[Wand:Sg] de cave",
    "Stützmauer": "Mur de soutènement",
    "Wand ohne Schicht": "[Wand:Sg] sans couche",
    "Moment M_L": "[Moment:Sg] M_L",
    "Moment M_b": "[Moment:Sg] M_b",
    (
        "{n:Grundbruch|Grundbrüche} {namen}: neu stehen je Kombination die Momente M_b und M_L, "
        "auf 0 – aus ihnen rechnet das Werkzeug b' und L' und das Kippen. b und L gelten, wie sie "
        "dastehen, auch wo dort von Hand b' und L' stehen."):
        (
            "{n:[Grundbruch:Sg]|[Grundbruch:Pl]} {namen} : chaque combinaison a désormais "
            "[Moment:les] M_b et M_L, mis à 0 – l’outil en calcule b' et L' et le basculement. b "
            "et L valent tels qu’ils sont, même là où b' et L' y ont été saisis à la main."),
    "Gabionen": "Gabions",
    "Längs ausmittig": "Excentrée dans la longueur",
    "Stütze, ausmittig": "[Stütze:Sg], excentrée",
    "Zu ausmittig": "Trop excentrée",
    "Absatz a_A": "Méplat a_A",
    "Aus dem Fundament «{name}»": "De [Fundament:le] « {name} »",
    (
        "Aus der Kombination «{kombination}» des Gebrauchs: die mittlere Pressung in der Sohle mit"
        " dem Gewicht von Fundament und Auflast, σ = {sigma:.1f} kN/m². Bis zur wirksamen "
        "Spannung, die der Boden in der Tiefe der Sohle vor dem Aushub trug, σ'_v = {sigma_v:.1f} "
        "kN/m², belastet sie ihn wieder, q_W = {q_W:.1f} kN/m²; der Rest zum ersten Mal, q_E = "
        "{q_E:.1f} kN/m². Das Grundwasser steht dabei am höchsten Spiegel, t_1 = {t1:.2f} m: das "
        "gibt die grössere Setzung. Die Schichten ab der Sohle kommen aus dem Baugrund des "
        "Fundaments."):
        (
            "De la combinaison de service « {kombination} » : la pression moyenne "
            "[Fundamentsohle:au] avec le poids [Fundament:du] et [Auflast:du], σ = {sigma:.1f} "
            "kN/m². Jusqu’à [Spannung:le] effective que [Boden:le] supportait à la profondeur "
            "[Fundamentsohle:du] avant l’excavation, σ'_v = {sigma_v:.1f} kN/m², elle le recharge,"
            " q_W = {q_W:.1f} kN/m² ; le reste le sollicite pour la première fois, q_E = {q_E:.1f}"
            " kN/m². [Grundwasser:Le] se trouve alors à son niveau le plus haut, t_1 = {t1:.2f} "
            "m : cela donne [Setzung:le] le plus grand. Les couches à partir [Fundamentsohle:du] "
            "proviennent [Baugrund:du] saisi dans [Fundament:le]."),
    "Aussenwand": "[Wand:Sg] extérieure",
    "Breite der Stütze c_x": "Largeur [Stütze:du] c_x",
    "Breite der Stütze c_y": "Largeur [Stütze:du] c_y",
    (
        "Das Fundament ist nicht starr, K < 0.1 (Kap. 11.3): die Setzung rechnet schlaff, unter "
        "der Mitte."):
        (
            "[Fundament:Le] n’est pas rigide, K < 0.1 (chap. 11.3) : [Setzung:le] est calculé "
            "comme souple, sous le centre."),
    (
        "Das Kippen prüft das Fundament selbst, nach Typ 1 mit γ_G,inf = {kipp:.2f} ({stelle}). "
        "Mit den Kombinationen hier, nach Typ 2 und mit mehr Normalkraft, läge es auf der "
        "unsicheren Seite – darum steht es hier nicht. Die Tabelle zeigt das des Fundaments."):
        (
            "C’est [Fundament:le] qui vérifie le basculement, selon le type 1 avec γ_G,inf = "
            "{kipp:.2f} ({stelle}). Avec les combinaisons d’ici, selon le type 2 et avec plus "
            "[Normalkraft:de], il serait du côté de l’insécurité – c’est pourquoi il ne figure pas"
            " ici. Le tableau montre celui [Fundament:du]."),
    "Dicke der Bodenplatte h_P": "Épaisseur du radier h_P",
    (
        "Die Ausmitte der Last verkantet das Fundament; die Setzung rechnet mit der mittleren "
        "Pressung (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "[Ausmitte:Le] de [Last:le] incline [Fundament:le] ; [Setzung:le] est calculé avec la "
            "pression moyenne (par défaut, non vérifié dans [Norm:le])."),
    (
        "Die seitliche Auflast rechnet der Grundbruch mit dem Boden unter der Sohle, «{boden}», "
        "auch wo darüber «{darueber}» liegt (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "Pour [Auflast:le] latérale, [Grundbruch:le] est calculée avec [Boden:le] sous "
            "[Fundamentsohle:le], « {boden} », même là où « {darueber} » se trouve au-dessus (par "
            "défaut, non vérifié dans [Norm:le])."),
    "Durchmesser der Stütze D": "Diamètre [Stütze:du] D",
    "Durchmesser in der Bodenplatte ⌀_P": "Diamètre dans le radier ⌀_P",
    "Durchmesser oben ⌀_o": "Diamètre supérieur ⌀_o",
    "Durchmesser ⌀_x": "Diamètre ⌀_x",
    "Durchmesser ⌀_y": "Diamètre ⌀_y",
    (
        "Ein Fundament 2.6 × 2.2 m unter einer Stütze 400 × 400 mm, 1.2 m tief im siltigen Kies "
        "über steifem Lehm, oben und unten bewehrt, die Stäbe am Rand aufgebogen. Im Wind klafft "
        "die Fuge am Rand der Sohle. Grundbruch und Setzung rechnen mit, ans Fundament gebunden. "
        "Erfüllt."):
        (
            "[Fundament:Un] de 2.6 × 2.2 m sous [Stütze:un] de 400 × 400 mm, à 1.2 m de profondeur"
            " dans du gravier limoneux sur du limon argilo-sableux raide, armée en haut et en bas,"
            " [Stab:les] relevées [Rand:au]. Sous [Wind:le], le joint de la base s’ouvre [Rand:au]"
            " [Fundamentsohle:du]. [Grundbruch:Le] et [Setzung:le] sont aussi calculés, liés à "
            "[Fundament:le]. Satisfait."),
    (
        "Ein Streifen 1.2 m breit unter einer Aussenwand von 300 mm, die Bodenplatte nur innen, "
        "die Sohle 1.0 m tief im steifen Lehm, mit Moment und Querkraft aus der Wand. Erfüllt."):
        (
            "[Fundament:Un] filante de 1.2 m de large sous [Wand:un] extérieure de 300 mm, le "
            "radier seulement à l’intérieur, [Fundamentsohle:le] à 1.0 m de profondeur dans du "
            "limon argilo-sableux raide, avec [Moment:sg] et [Querkraft:sg] provenant [Wand:du]. "
            "Satisfait."),
    "Einzelfundament mit Moment": "[Fundament:Sg] isolée avec [Moment:sg]",
    "Einzelfundamente": "[Fundament:Pl] isolées",
    (
        "Gehört zum Einzelfundament «{name}»: entsteht bei jeder Rechnung neu aus ihm und lässt "
        "sich nur dort ändern."):
        (
            "Cette [Eintrag:sg] appartient à [Fundament:le] isolée « {name} » : chaque "
            "[Berechnung:sg] la recrée à partir de [Fundament:le], et on ne peut la modifier que "
            "là."),
    (
        "Gehört zum Streifenfundament «{name}»: entsteht bei jeder Rechnung neu aus ihm und lässt "
        "sich nur dort ändern."):
        (
            "Cette [Eintrag:sg] appartient à [Fundament:le] filante « {name} » : chaque "
            "[Berechnung:sg] la recrée à partir de [Fundament:le], et on ne peut la modifier que "
            "là."),
    "Grundbruch und Setzung": "[Grundbruch:Sg] et [Setzung:sg]",
    "Höhe am Rand h_R": "Hauteur [Rand:au] h_R",
    "Höhe der Auflast h_A": "Hauteur de [Auflast:le] h_A",
    (
        "Je Kombination der Tragsicherheit stehen hier zwei: das Gewicht G von Fundament und "
        "Auflast einmal mit γ_G,sup = {sup:.2f}, einmal mit γ_G,inf = {inf:.2f} ({stelle}); "
        "massgebend ist die ungünstigere. An der Sohle N_Ed = N + γ_G · G, zum Moment kommt V · h,"
        " und T_Ed kommt aus V. Wie gross sie sind, steht in der Herleitung des Fundaments."):
        (
            "Pour chaque combinaison de [Tragsicherheit:sg], il y en a deux ici : le poids G "
            "[Fundament:du] et [Auflast:du] une fois avec γ_G,sup = {sup:.2f}, une fois avec "
            "γ_G,inf = {inf:.2f} ({stelle}) ; la plus défavorable est déterminante. "
            "[Fundamentsohle:Au], N_Ed = N + γ_G · G, V · h s’ajoute [Moment:au], et T_Ed provient"
            " de V. Leurs valeurs figurent dans [Herleitung:le] [Fundament:du]."),
    "Kies, siltig": "Gravier limoneux",
    "Lastbeiwert γ_G,inf": "Coefficient de [Last:sg] γ_G,inf",
    "Lastbeiwert γ_G,inf für das Kippen": "Coefficient de [Last:sg] γ_G,inf pour le basculement",
    "Lastbeiwert γ_G,sup": "Coefficient de [Last:sg] γ_G,sup",
    "Lehm, steif": "Limon argilo-sableux raide",
    "Länge der Sohle B_x": "Longueur de [Fundamentsohle:le] B_x",
    "Länge der Sohle B_y": "Longueur de [Fundamentsohle:le] B_y",
    "Moment M_x": "[Moment:Sg] M_x",
    "Neigung der Seiten α": "Inclinaison des côtés α",
    "Querkraft V_x": "[Querkraft:Sg] V_x",
    "Raumlast der Auflast γ_A": "[Raumlast:Sg] de [Auflast:le] γ_A",
    "Streifen unter einer Aussenwand": "[Fundament:Sg] filante sous [Wand:un] extérieure",
    "Streifenfundamente": "[Fundament:Pl] filantes",
    "Stütze in der Bodenplatte": "[Stütze:Sg] dans le radier",
    "Stütze mit Moment": "[Stütze:Sg] avec [Moment:sg]",
    "Teilung oben s_o": "[Teilung:Sg] supérieur s_o",
    "Teilung s_x": "[Teilung:Sg] s_x",
    "Teilung s_y": "[Teilung:Sg] s_y",
    "Vertiefung in der Bodenplatte": "Surépaisseur dans le radier",
    "Wind": "[Wind:Sg]",
    "aus Einzelfundament «{name}»": "de [Fundament:le] isolée « {name} »",
    "aus Streifenfundament «{name}»": "de [Fundament:le] filante « {name} »",
    "das Fundament hat keine eingeschaltete Kombination der Tragsicherheit":
        "[Fundament:le] n’a aucune combinaison de [Tragsicherheit:sg] activée",
    "das Fundament rechnet nicht – warum, steht bei ihm":
        "[Fundament:le] ne se calcule pas – la raison y est indiquée",
    (
        "die Schichten enden {tiefe:.2f} m unter Terrain, die Sohle liegt {t:.2f} m tief – unter "
        "«Schichten» eine Schicht anlegen oder dicker machen"):
        (
            "les couches s’arrêtent à {tiefe:.2f} m sous le terrain, [Fundamentsohle:le] se trouve"
            " à {t:.2f} m de profondeur – sous « Couches », ajouter une couche ou en "
            "épaissir une"),
    "gehört zum Einzelfundament «{name}» – dort ändern":
        "appartient à [Fundament:le] isolée « {name} » – à modifier là-bas",
    "gehört zum Streifenfundament «{name}» – dort ändern":
        "appartient à [Fundament:le] filante « {name} » – à modifier là-bas",
    "Überdeckung oben c_o": "[Betonüberdeckung:Sg] supérieur c_o",
    "Überdeckung seitlich c_R": "[Betonüberdeckung:Sg] latéral c_R",
    "Überdeckung unten c_u": "[Betonüberdeckung:Sg] inférieur c_u",
    (
        "{namen}: Die Auflast h_A liegt jetzt nur ausserhalb der Aussenwand, auf der Seite ohne "
        "Platte."):
        (
            "{namen} : [Auflast:le] h_A se trouve désormais seulement à l’extérieur de [Wand:le] "
            "extérieure, du côté sans radier."),
    (
        "{namen}: Durch den Schnitt der Bodenplatte geht jetzt, was die Pressung unter der Sohle "
        "ausserhalb von ihm trägt; Einzugsfläche und Einzugsbreite gibt es nicht mehr."):
        (
            "{namen} : à travers [Schnitt:le] du radier passe désormais ce que porte la pression "
            "sous [Fundamentsohle:le] à l’extérieur de celle-ci ; la surface et "
            "[Einflussbreite:le] n’existent plus."),
    (
        "{namen}: In der Bodenplatte liegt über dem Fundament kein Boden: Die Auflast h_A zählt "
        "nicht mehr."):
        (
            "{namen} : dans le radier, il n’y a pas de [Boden:sg] au-dessus de [Fundament:le] : "
            "[Auflast:le] h_A ne compte plus."),
    (
        "{namen}: Wie die Stäbe am Rand enden, wählt jetzt die Rechnung, so dass sie f_yd "
        "verankern. Untergrund und Expositionsklasse sind keine Wahl mehr: Die Überdeckung bleibt,"
        " wie sie steht, und die Hilfe an ihrem Feld sagt, welche die Norm verlangt."):
        (
            "{namen} : la façon dont [Stab:les] se terminent [Rand:au] est désormais choisie par "
            "[Berechnung:le], de sorte qu’elles ancrent f_yd. Le support et [Expositionsklasse:le]"
            " ne sont plus un choix : [Betonüberdeckung:le] reste tel quel, et l’aide à côté de "
            "son champ indique celui qu’exige [Norm:le]."),
    "Breiter Streifen mit geraden Stäben": "Large [Fundament:sg] filante avec [Stab:pl] droites",
    (
        "Ein Streifen 2.0 m breit unter einer Wand von 300 mm mit Moment, oben und unten bewehrt, "
        "auf siltigem Kies. Die Fuge klafft am Rand der Sohle, und die obere Bewehrung trägt das "
        "Gewicht über dem abgehobenen Teil. Erfüllt."):
        (
            "[Fundament:Un] filante de 2.0 m de large sous [Wand:un] de 300 mm avec [Moment:sg], "
            "armée en haut et en bas, sur du gravier limoneux. Le joint de la base s’ouvre "
            "[Rand:au] [Fundamentsohle:du], et [Bewehrung:le] supérieure porte le poids au-dessus "
            "de la partie soulevée. Satisfait."),
    (
        "Ein Streifen 3.0 m breit und nur 0.35 m dick unter einer Wand von 250 mm, auf steifem "
        "Lehm. So weit hinaus bleibt den Stäben genug gerade Länge: Sie enden gerade. Erfüllt."):
        (
            "[Fundament:Un] filante de 3.0 m de large et de seulement 0.35 m d’épaisseur sous "
            "[Wand:un] de 250 mm, sur du limon argilo-sableux raide. Aussi loin vers l’extérieur, "
            "[Stab:les] gardent assez de longueur droite : elles se terminent droites. Satisfait."),
    (
        "Eine runde Stütze ⌀400 in einer Bodenplatte von 0.3 m, darunter eine Vertiefung 2.2 × 2.2"
        " m, 0.7 m dick, mit senkrechten Seiten. Durch die Platte geht nur, was die Pressung unter"
        " der Sohle ausserhalb des Schnitts in der Platte trägt. Erfüllt."):
        (
            "[Stütze:Un] ronde ⌀400 dans un radier de 0.3 m, en dessous une surépaisseur de 2.2 × "
            "2.2 m, épaisse de 0.7 m, aux côtés verticaux. Seule la part que porte la pression "
            "sous [Fundamentsohle:le] hors de [Nachweisschnitt:le] dans le radier traverse le "
            "radier. Satisfait."),
    "Streifen mit klaffender Fuge": "[Fundament:Sg] filante dont le joint de la base s’ouvre",
    "Vertiefung mit schrägen Seiten": "Surépaisseur aux côtés inclinés",
    "Wand mit Moment": "[Wand:Sg] avec [Moment:sg]",
    (
        "mit Δz_max = {dz:g} m gäbe es {n} Teilschichten, höchstens {grenze} sind vorgesehen – "
        "Δz_max grösser wählen oder die Schichten dünner."):
        (
            "avec Δz_max = {dz:g} m, il y aurait {n} sous-couches, {grenze} au plus sont prévues –"
            " choisir un Δz_max plus grand ou des couches plus minces."),
    "mit diesen Eingaben bricht die Rechnung ab, ein Fehler des Programms ({art}: {text}).":
        "avec ces valeurs, tout s’interrompt, une erreur du programme ({art} : {text}).",
    (
        "Ein grosses Flachdach auf 1000 m neben einem höheren Bau: An dessen Wand liegt doppelt so"
        " viel Schnee, und am Dachrand hängt er über."):
        (
            "Une grande [Flachdach:sg] à 1000 m à côté d’[Gebäude:un] plus haut : deux fois plus "
            "de [Schnee:sg] se dépose contre sa [Wand:sg], et elle déborde [Dach:du]."),
    (
        "Ein steiles Pultdach im Tiefland. Der Schneefang hält den Schnee, darum zählt die Neigung"
        " nicht; auf dem Gelände gilt der kleinste Wert von 0.9 kN/m²."):
        (
            "Une [Pultdach:sg] raide en plaine. [Schneefang:Le] retient [Schnee:le], la pente ne "
            "compte donc pas ; sur le terrain vaut la plus petite valeur, 0.9 kN/m²."),
    "Flachdach neben Hochbau": "[Flachdach:Sg] à côté d’[Gebäude:un] plus haut",
    "Halle mit Satteldach": "Halle avec [Satteldach:sg]",
    "Höhenunterschied Δh": "Différence de hauteur Δh",
    "Hütte über 2000 m": "Cabane au-dessus de 2000 m",
    "Meereshöhe H_M": "[Meereshöhe:Sg] H_M",
    "Neigung der linken Dachseite α_1": "Pente du côté gauche [Dach:du] α_1",
    "Neigung der rechten Dachseite α_2": "Pente du côté droit [Dach:du] α_2",
    "Neigung des Pultdachs α": "Pente [Pultdach:du] α",
    "Pultdach mit Schneefang": "[Pultdach:Sg] avec [Schneefang:sg]",
    "Thermischer Beiwert C_T": "Coefficient thermique C_T",
    "Tiefe d": "Profondeur d",
    "Dynamischer Faktor c_d": "Facteur dynamique c_d",
    "Staudruck q_p0": "[Staudruck:Sg] q_p0",
    "Turm in der Stadt": "Tour en ville",
    (
        "{namen}: Die App rechnet jetzt auch die Windlast. Hier ist sie ausgeschaltet, denn die "
        "Höhe des Gebäudes stand nicht in der Datei."):
        (
            "{namen} : l’application calcule maintenant aussi [Windlast:le]. Ici, elle est "
            "désactivée, car la hauteur [Gebäude:du] ne figurait pas dans [Datei:le]."),
    (
        "Eine Halle auf 600 m mit einem flachen und einem steilen Dach: links bleibt der Schnee "
        "ganz liegen, rechts gleitet die Hälfte ab. Dazu die Bilder, in denen der Wind eine Seite "
        "verweht. Der Wind drückt mit 195 kN auf die Längswand und hebt das Dach an."):
        (
            "Une halle à 600 m avec un côté [Dach:de] peu incliné et un côté raide : à gauche "
            "toute [Schnee:le] reste, à droite la moitié glisse. En plus, les schémas où [Wind:le]"
            " balaie un côté. [Wind:Le] pousse avec 195 kN contre [Wand:le] longitudinale et "
            "soulève [Dach:le]."),
    (
        "36 m hoch und nur 6 m tief: So schlank ist keine Form der Norm, die Beiwerte sind eine "
        "Näherung. Und der Wind kann ihn zum Schwingen bringen; beides sagt ein Hinweis."):
        (
            "36 m de haut et seulement 6 m de profondeur : aucune forme [Norm:du] n’est aussi "
            "élancée, les coefficients sont [Näherung:un]. Et [Wind:le] peut la faire vibrer ; "
            "[Hinweis:un] signale les deux."),
    "Das Gebäude «{name}» rechnet nicht – warum, steht bei ihm.":
        "[Gebäude:Le] « {name} » ne se calcule pas – la raison y est indiquée.",
    "Das gewählte Gebäude gibt es nicht mehr – ein anderes wählen.":
        "[Gebäude:Le] choisi n’existe plus – en choisir un autre.",
    "Noch kein Gebäude aus «Schnee und Wind» gewählt.":
        "Encore [Gebäude:aucun] de « [Schnee:Sg] et [Wind:sg] » choisi.",
    (
        "eine Last kommt aus dem Gebäude «{sandbox.name}» der Sandbox. Es beginnt nach jedem Laden"
        " der Seite neu, und hier rechnete es dann still mit anderem – eine Kopie davon nehmen (⧉)"
        " und die wählen."):
        (
            "[Last:un] vient [Gebäude:du] « {sandbox.name} » de la sandbox. Il recommence à neuf "
            "à chaque chargement de la page, et ici, on calculerait alors sans bruit avec autre "
            "chose – en prendre une copie (⧉) et choisir celle-ci."),
    "Hallenbinder": "[Rahmen:Sg] d’une halle",
    "Anteil ψ im Gebrauch": "Part ψ en service",
    "Aus der Stützmauer «{name}»": "Du mur de soutènement « {name} »",
    (
        "Das Kippen prüft die Mauer selbst, nach Typ 1 mit γ_G,inf = {kipp:.2f} ({stelle}); die "
        "Tabelle zeigt es mit."):
        (
            "Le mur vérifie lui-même le basculement, selon le type 1 avec γ_G,inf = {kipp:.2f} "
            "({stelle}) ; le tableau le montre aussi."),
    "Dicke der Fussplatte h_F": "Épaisseur de la semelle h_F",
    "Dicke der Wand oben d_o": "Épaisseur [Wand:du] en haut d_o",
    "Dicke der Wand unten d_u": "Épaisseur [Wand:du] en bas d_u",
    (
        "Die Fussplatte ist nicht starr, K < 0.1 (Kap. 11.3): die Setzung rechnet schlaff, unter "
        "der Mitte."):
        (
            "La semelle n’est pas rigide, K < 0.1 (Kap. 11.3) : [Setzung:le] se calcule comme "
            "souple, sous le milieu."),
    (
        "Eine Mauer von 4 m, die Fussplatte 3.1 m breit, hinter ihr Kies mit einer Drainage, unter"
        " ihr Moräne, auf dem Gelände Verkehr. Grundbruch, Gleiten und Setzung rechnen mit, an die"
        " Mauer gebunden. Erfüllt."):
        (
            "Un mur de 4 m, la semelle large de 3.1 m, derrière lui du gravier avec un drainage, "
            "sous lui de la moraine, sur le terrain du trafic. [Grundbruch:Sg], [Gleiten:sg] et "
            "[Setzung:sg] sont calculés avec lui, liés au mur. Satisfait."),
    (
        "Eine Mauer von 5 m unter einem Hang, der um 10° steigt, das Grundwasser hinten höher als "
        "vorn. Die Wand wird nach oben dünner, am Kopf wirkt ein Geländer, und der Boden vor dem "
        "Fuss hilft gegen das Gleiten. Erfüllt."):
        (
            "Un mur de 5 m sous une pente qui monte de 10°, [Grundwasser:le] plus haute derrière "
            "que devant. [Wand:Le] s’amincit vers le haut, un garde-corps agit en tête, et "
            "[Boden:le] devant le pied aide contre [Gleiten:le]. Satisfait."),
    "Fussplatte hinten l_H": "Semelle derrière l_H",
    "Fussplatte vorn l_V": "Semelle devant l_V",
    (
        "Gehört zur Stützmauer «{name}»: entsteht bei jeder Rechnung neu aus ihr und lässt sich "
        "nur dort ändern."):
        (
            "Cette [Eintrag:sg] appartient au mur de soutènement « {name} » : chaque "
            "[Berechnung:sg] la recrée à partir du mur, et on ne peut la modifier que là."),
    "Hangschutt, dicht": "Éboulis de pente, denses",
    "Höhe H": "Hauteur H",
    "Kies hinter der Mauer": "Gravier derrière le mur",
    "Lastbeiwert γ_W für das Kippen": "Coefficient de [Last:sg] γ_W pour le basculement",
    "Lastbeiwert γ_W,inf": "Coefficient de [Last:sg] γ_W,inf",
    "Mauer am Hang mit Wasser": "Mur à flanc de coteau avec de l’eau",
    "Mauer auf Ton": "Mur sur argile",
    "Mauer ohne Schicht": "Mur sans couche",
    "Moment M_G": "[Moment:Sg] M_G",
    "Moment M_Q": "[Moment:Sg] M_Q",
    "Normalkraft N_G": "[Normalkraft:Sg] N_G",
    "Normalkraft N_Q": "[Normalkraft:Sg] N_Q",
    "Spiegel hinten t_w": "Niveau d’eau derrière t_w",
    "Spiegel vorn t_1": "Niveau d’eau devant t_1",
    "Stützmauern": "Murs de soutènement",
    "Tiefe der Sohle t": "Profondeur de [Fundamentsohle:le] t",
    "Ton unter der Mauer": "Argile sous le mur",
    "Waagrechte Kraft H_G": "Force horizontale H_G",
    "Waagrechte Kraft H_Q": "Force horizontale H_Q",
    "Winkelstützmauer": "Mur en L",
    "Winkelstützmauer im Kies": "Mur en L dans le gravier",
    "aus Stützmauer «{name}»": "du mur de soutènement « {name} »",
    "gehört zur Stützmauer «{name}» – dort ändern":
        "appartient au mur de soutènement « {name} » – à modifier là-bas",
    (
        "Eine Mauer von 2.5 m im Ruhedruck, unter ihr Ton, der gleich nach dem Bau undrainiert "
        "trägt. Ihre Fussplatte ist dünn: gegenüber dem Boden ist sie nicht starr. Erfüllt."):
        (
            "Un mur de 2.5 m avec [Erddruck:sg] au repos, sous lui de l’argile qui porte à l’état "
            "non drainé juste après la construction. Sa semelle est mince : vis-à-vis [Boden:du], "
            "elle n’est pas rigide. Satisfait."),
    "Überdeckung der Wand c_W": "[Betonüberdeckung:Sg] [Wand:du] c_W",
    "Durchmesser längs ⌀_l": "Diamètre longitudinal ⌀_l",
    "Teilung längs s_l": "[Teilung:Sg] longitudinal s_l",
    "Durchmesser Wand hinten ⌀_W,h": "Diamètre [Wand:sg] à l’arrière ⌀_W,h",
    "Teilung Wand hinten s_W,h": "[Teilung:Sg] [Wand:sg] à l’arrière s_W,h",
    "Durchmesser Wand vorn ⌀_W,v": "Diamètre [Wand:sg] à l’avant ⌀_W,v",
    "Teilung Wand vorn s_W,v": "[Teilung:Sg] [Wand:sg] à l’avant s_W,v",
    "Durchmesser Platte oben ⌀_F,o": "Diamètre semelle en haut ⌀_F,o",
    "Teilung Platte oben s_F,o": "[Teilung:Sg] semelle en haut s_F,o",
    "Durchmesser Platte unten ⌀_F,u": "Diamètre semelle en bas ⌀_F,u",
    "Teilung Platte unten s_F,u": "[Teilung:Sg] semelle en bas s_F,u",
    (
        "{namen}: Die App weist jetzt auch den Beton nach. Die Bewehrung stand nicht in der Datei;"
        " hier steht eine übliche, bitte anpassen."):
        (
            "{namen} : l’application vérifie désormais aussi [Beton:le]. [Bewehrung:Le] ne figurait pas "
            "dans [Datei:le] ; on en a mis une usuelle, à adapter."),
    "Ausladung hinten a_H": "Saillie arrière a_H",
    "Ausladung vorn a_V": "Saillie avant a_V",
    (
        "Aus der Mauer im Gebrauch: die mittlere Pressung in der Sohle, σ = {sigma:.1f} kN/m². Bis"
        " zur wirksamen Spannung, die der Boden dort vor dem Aushub trug, gerechnet ab dem Gelände"
        " vorn, σ'_v = {sigma_v:.1f} kN/m², belastet sie ihn wieder, q_W = {q_W:.1f} kN/m²; der "
        "Rest zum ersten Mal, q_E = {q_E:.1f} kN/m². Die Hinterfüllung belastet den Baugrund auch;"
        " ihre Setzung rechnet die App nicht."):
        (
            "Du mur en service : la pression moyenne dans [Fundamentsohle:le], σ = {sigma:.1f} "
            "kN/m². Jusqu’à [Spannung:le] effective que [Boden:le] y portait avant l’excavation, "
            "comptée depuis le terrain à l’avant, σ'_v = {sigma_v:.1f} kN/m², elle le comprime de "
            "nouveau, q_W = {q_W:.1f} kN/m² ; le reste le comprime pour la première fois, q_E = "
            "{q_E:.1f} kN/m². Le remblai appuie aussi sur [Baugrund:le] ; l’app ne calcule pas son"
            " [Setzung:sg]."),
    (
        "Eine Mauer von 3 m aus unbewehrtem Beton, oben 0.5 m und unten 2 m breit: ihr Gewicht "
        "hält den Boden. Statt einer Bewehrung prüft die App die Fugen in der Mauer. Erfüllt."):
        (
            "Un mur de 3 m en [Beton:sg] non armé, large de 0.5 m en haut et de 2 m en bas : son "
            "poids retient [Boden:le]. Au lieu d’une [Bewehrung:sg], l’app vérifie les joints dans"
            " le mur. Satisfait."),
    (
        "Eine Schwergewichtsmauer von 3.5 m, deren Rückseite sich an den Boden lehnt: das "
        "verkleinert den Erddruck. Das Grundwasser drückt auch in ihre Fugen. Erfüllt."):
        (
            "Un mur-poids de 3.5 m dont la face arrière s’adosse [Boden:au] : cela réduit "
            "[Erddruck:le]. [Grundwasser:Le] pousse aussi dans ses joints. Satisfait."),
    "Mauer, an den Boden gelehnt": "Mur adossé [Boden:au]",
    "Schwergewichtsmauer": "Mur-poids",
    "Schwergewichtsmauer im Kies": "Mur-poids dans le gravier",
    (
        "Zwei Kombinationen der Mauer: ihr Gewicht einmal mit γ_G,sup = {sup:.2f} und mit den "
        "veränderlichen lotrechten Lasten, einmal mit γ_G,inf = {inf:.2f} und ohne sie ({stelle});"
        " massgebend ist die ungünstigere. Der Erddruck trägt in beiden γ_G,Q. Die Tiefe t zählt "
        "ab dem Gelände vorn. Wie gross die Kräfte sind, steht in der Herleitung der Mauer."):
        (
            "Deux combinaisons du mur : son poids une fois avec γ_G,sup = {sup:.2f} et avec "
            "[Last:les] verticales variables, une fois avec γ_G,inf = {inf:.2f} et sans elles "
            "({stelle}) ; la plus défavorable est déterminante. [Erddruck:Le] porte γ_G,Q dans les"
            " deux. La profondeur t compte depuis le terrain à l’avant. La grandeur des forces "
            "figure dans [Herleitung:le] du mur."),
    (
        "Automatische Kombinationen: Aus diesen Lastfällen gäbe es bis zu {n}, mehr als {max} "
        "bildet das Werkzeug nicht. Lastfälle zusammenlegen oder die Kombinationen von Hand "
        "anlegen."):
        (
            "Combinaisons automatiques : ces [Lastfall:pl] en donneraient jusqu’à {n}, l’outil "
            "n’en forme pas plus de {max}. Regrouper des [Lastfall:pl] ou créer les combinaisons à"
            " la main."),
    (
        "Automatische Kombinationen: {n:Beim Lastfall|Bei den Lastfällen} {namen} noch wählen, "
        "welche Einwirkung es ist – bis dahin bilden sich keine."):
        (
            "Combinaisons automatiques : pour {n:[Lastfall:le]|[Lastfall:les]} {namen}, choisir "
            "encore de quelle [Einwirkung:sg] il s’agit – d’ici là, aucune ne se forme."),
    (
        "Im Lastfall «{name}» ({soll}) liegt eine Last aus einer anderen Einwirkung ({ist}). Sie "
        "zählt mit den Beiwerten des Lastfalls."):
        (
            "[Lastfall:Le] « {name} » ({soll}) contient une [Last:sg] d’une autre [Einwirkung:sg] "
            "({ist}). Elle compte avec les facteurs [Lastfall:du]."),
    "h₀ = {h_0:g} m": "h₀ = {h_0:g} m",
    "h₀ = {h_0:g} m aus «{name}»": "h₀ = {h_0:g} m de « {name} »",
    "Bezugshöhe h₀": "[Meereshöhe:Sg] de référence h₀",
    (
        "Ein Stahlrahmen unter dem Satteldach einer Halle, alle 5 m einer. Schnee und Wind kommen "
        "aus der App «Schnee und Wind», mal die Einflussbreite: ändert sich dort die Meereshöhe, "
        "ändern sich hier die Momente. Die Kombinationen bilden sich selbst."):
        (
            "[Rahmen:Un] en acier sous [Satteldach:le] d’une halle, un tous les 5 m. [Schnee:Le] "
            "et [Wind:le] viennent de l’app « [Schnee:Sg] et [Wind:sg] », multipliés par "
            "[Einflussbreite:le] : si [Meereshöhe:le] y change, [Biegemoment:les] changent ici. "
            "Les combinaisons se forment d’elles-mêmes."),
    "Das Balkensystem «{name}» hat noch keine Kombination der Tragsicherheit.":
        "[Balkensystem:Le] « {name} » n’a pas encore de combinaison pour [Tragsicherheit:le].",
    "In keiner Kombination der Tragsicherheit wirkt auf diese Stäbe eine Schnittgrösse.":
        (
            "Aucune combinaison pour [Tragsicherheit:le] ne fait agir [Schnittgrösse:un] sur ces "
            "[Stab:pl]."),
    (
        "Massgebend von {n} Stellen aus dem Balkensystem: gerechnet sind alle, hergeleitet ist nur"
        " diese."):
        (
            "Déterminant parmi {n} endroits [Balkensystem:du] : tous sont calculés, seul celui-ci "
            "est détaillé."),
    (
        "{namen}: Aus dem Balkensystem kommen als Lastfälle nur noch die Kombinationen der "
        "Tragsicherheit. Häufige und quasi-ständige gehen in die Stahlspannungen, seltene in "
        "keinen Nachweis des Querschnitts. Bisher galt jede als Tragsicherheit."):
        (
            "{namen} : seules les combinaisons pour [Tragsicherheit:le] viennent encore "
            "[Balkensystem:du] comme [Lastfall:pl]. Les fréquentes et les quasi permanentes "
            "entrent dans [Spannung:les] de l’acier, les rares dans aucune [Nachweis:sg] "
            "[Querschnitt:du]. Jusqu’ici, chacune comptait pour [Tragsicherheit:le]."),
    (
        "{namen}: Eine Kombination sagt jetzt, wofür sie gilt. Die mit Beiwerten bis 1.0 stehen "
        "unter Gebrauch, selten, die übrigen unter Tragsicherheit. Die Beiwerte bleiben."):
        (
            "{namen} : une combinaison dit maintenant à quoi elle s’applique. Celles dont les "
            "facteurs vont jusqu’à 1.0 sont sous [Gebrauchstauglichkeit:sg], rare, les autres sous"
            " [Tragsicherheit:sg]. Les facteurs restent les mêmes."),
    "Abstand a_o": "Distance a_o",
    "Abstand p_1": "Distance p_1",
    "Abstand p_2": "Distance p_2",
    "Bauzustand": "État de construction",
    "Dicke t": "Épaisseur t",
    (
        "Die Schrauben stehen nur 20 mm vom Ende des Blechs. So nah lässt die Norm sie nicht zu: "
        "der Anschluss rechnet nicht, und im Bild steht das Mass rot."):
        (
            "[Schraube:Les] ne sont qu’à 20 mm de l’extrémité [Blech:du]. [Norm:Le] ne les admet "
            "pas si près : l’assemblage n’est pas calculé, et la cote apparaît en rouge dans "
            "l’image."),
    (
        "Ein IPE 240 am Steg einer Stütze, mit einer Druckkraft. Das Knicken des Blechs rechnet "
        "die App nicht, ebenso wenig die Biegung im Steg der Stütze: beides bleibt grau und nennt "
        "den Grund."):
        (
            "Un IPE 240 sur [Steg:le] [Stütze:du], avec [Druckkraft:un]. L’app ne calcule pas "
            "[Knicken:le] [Blech:du], ni [Biegung:le] dans [Steg:le] [Stütze:du] : les deux "
            "restent en gris et indiquent la raison."),
    (
        "Ein IPE 300 an einer HEA 200: ein Fahnenblech 200 × 10 mm, drei Schrauben M20 8.8 und "
        "beidseits eine Kehlnaht von 7 mm, 100 kN Querkraft. Am knappsten sind die Schrauben, "
        "dicht gefolgt vom Loch im Steg des Trägers. Erfüllt."):
        (
            "Un IPE 300 sur un HEA 200 : [Fahnenblech:un] 200 × 10 mm, trois [Schraube:pl] M20 8.8"
            " et des deux côtés [Kehlnaht:un] de 7 mm, 100 kN [Querkraft:de]. [Schraube:Les] ont "
            "la plus petite réserve, suivis de près par le trou dans [Steg:le] [Träger:du]. "
            "Satisfait."),
    (
        "Ein IPE 360 am Steg eines IPE 500. Der Nebenträger endet vor den Flanschen, darum ist das"
        " Blech lang; zwei Lochreihen tragen das Moment, das daraus entsteht. Erfüllt."):
        (
            "Un IPE 360 sur [Steg:le] d’un IPE 500. [Träger:Le] secondaire s’arrête devant "
            "[Flansch:les], c’est pourquoi [Blech:le] est longue ; deux files de trous reprennent "
            "[Moment:le] qui en résulte. Satisfait."),
    "Fahnenblech": "[Fahnenblech:Sg]",
    "Kehlnaht a": "[Kehlnaht:Sg] a",
    "Mit Wind": "Avec [Wind:sg]",
    "Nebenträger am Hauptträger": "[Träger:Sg] secondaire sur [Träger:sg] principale",
    (
        "Querkraft und Zug zusammen. Das Blech sitzt höher als die Mitte des Trägers, darum bringt"
        " auch der Zug ein Moment in Schrauben und Naht. Erfüllt."):
        (
            "[Querkraft:Sg] et traction ensemble. [Blech:Le] se trouve plus haut que le milieu "
            "[Träger:du], c’est pourquoi la traction produit aussi [Moment:un] dans [Schraube:les]"
            " et [Naht:le]. Satisfait."),
    "Randabstand e_1": "Distance au [Rand:sg] e_1",
    "Randabstand e_2": "Distance au [Rand:sg] e_2",
    "Randabstand e_T": "Distance au [Rand:sg] e_T",
    "Schrauben": "[Schraube:Pl]",
    "Schrauben übereinander": "[Schraube:Pl] superposés",
    "Schweissgut f_uE": "Métal d’apport f_uE",
    "Spalt g": "Jeu g",
    "Stahl des Blechs": "Acier [Blech:du]",
    "Stahl des Trägers": "Acier [Träger:du]",
    "Stahl des tragenden Bauteils": "Acier [Bauteil:du] porteur",
    "Träger an Stütze": "[Träger:Sg] sur [Stütze:sg]",
    "Träger mit Zug": "[Träger:Sg] avec traction",
    "Träger unter Druck": "[Träger:Sg] en compression",
    "Verbindungen|stahlbau": "Assemblages",
    "Verbindung|stahlbau": "Assemblage",
    "Zu nah am Rand": "Trop près du [Rand:sg]",
    "Zu schwacher Anschluss": "Assemblage trop faible",
    (
        "Zwei Schrauben M16 4.6 an einem Blech von 6 mm sollen 120 kN tragen. Man sieht, was alles"
        " nachgibt."):
        (
            "Deux [Schraube:pl] M16 4.6 dans [Blech:un] de 6 mm doivent reprendre 120 kN. On voit "
            "tout ce qui cède."),
    "{profil} ist kein I-Profil – dieser Anschluss braucht einen Steg zwischen zwei Flanschen":
        (
            "{profil} n’est pas un [Profil:sg] en I – cet assemblage exige [Steg:un] entre deux "
            "[Flansch:pl]"),
    "Volle Last": "Pleine [Last:sg]",
    "Abstand a_1": "Distance a_1",
    "Abstand a_2": "Distance a_2",
    "Abstand a_3": "Distance a_3",
    "Abstand u": "Distance u",
    "Anprall": "Choc",
    "Balken am Schlitzblech": "[Balken:Sg] sur [Schlitzblech:un]",
    "Balken mit Verstärkung": "[Balken:Sg] avec renforcement",
    "Balken ohne Verstärkung": "[Balken:Sg] sans renforcement",
    (
        "Derselbe Balken mit Vollgewindeschrauben quer zur Faser. Ihr Widerstand von 20 kN kommt "
        "aus dem Datenblatt und nimmt den Querzug allein auf. Erfüllt."):
        (
            "La même [Balken:sg] avec des [Vollgewindeschraube:pl] perpendiculaires au fil. Leur "
            "[Widerstand:sg] de 20 kN vient de la fiche technique et reprend seule [Querzug:le]. "
            "Satisfait."),
    (
        "Die Stabdübel sitzen nur im oberen Teil eines hohen Balkens. Die Querkraft reisst das "
        "Holz quer zur Faser auf, und die Norm verlangt eine Verstärkung: der Querzug bleibt grau."):
        (
            "[Stabdübel:Les] ne se trouvent que dans la partie supérieure d’[Balken:un] haute. "
            "[Querkraft:Le] fend [Holz:le] perpendiculairement au fil, et [Norm:le] exige un "
            "renforcement : [Querzug:le] reste en gris."),
    (
        "Die vordersten Stabdübel stehen nur 50 mm vom Hirnholz. So nah lässt die Norm sie nicht "
        "zu: der Anschluss rechnet nicht, und im Bild steht das Mass rot."):
        (
            "Les premières [Stabdübel:pl] ne sont qu’à 50 mm [Hirnholz:du]. [Norm:Le] ne les admet"
            " pas si près : l’assemblage n’est pas calculé, et la cote apparaît en rouge dans "
            "l’image."),
    (
        "Drei Bleche und zwanzig Stabdübel ⌀16 in feuchtem Holz, mit Zug, Querkraft und Moment. Im"
        " Anprall drückt der Stab: das Knicken der Bleche rechnet die App nicht, es bleibt grau."):
        (
            "Trois [Blech:pl] et vingt [Stabdübel:pl] ⌀16 dans [Holz:le] humide, avec traction, "
            "[Querkraft:sg] et [Moment:sg]. Lors du choc, [Stab:le] est comprimée : l’app ne "
            "calcule pas [Knicken:le] [Blech:des], il reste en gris."),
    (
        "Ein Stab 160 × 240 mm aus Brettschichtholz GL24h an einem Blech von 8 mm im Schlitz, mit "
        "zwölf Stabdübeln ⌀12, 110 kN Zug. Am knappsten sind die Stabdübel. Erfüllt."):
        (
            "[Stab:Un] de 160 × 240 mm en [Holz:sg] lamellé-collé GL24h sur [Blech:un] de 8 mm "
            "dans la fente, avec douze [Stabdübel:pl] ⌀12, 110 kN de traction. [Stabdübel:Les] "
            "sont les plus critiques. Satisfait."),
    "Knoten mit drei Blechen": "[Knoten:Sg] avec trois [Blech:pl]",
    "Randabstand e_x": "Distance [Rand:au] e_x",
    "Randabstand e_z": "Distance [Rand:au] e_z",
    "Reihen übereinander": "Rangées superposées",
    "Schlitz s": "Fente s",
    "Schlitzblech": "[Schlitzblech:Sg]",
    "Seitenholz t_1": "[Holz:Sg] latéral t_1",
    "Stabdübel": "[Stabdübel:Pl]",
    "Stabdübel hintereinander": "[Stabdübel:Pl] l’une derrière l’autre",
    "Ungleiche Teilung": "Disposition irrégulière",
    (
        "Vier Stabdübel sollen 100 kN Zug tragen. Sie geben nach, und auch das Holz um sie herum "
        "reisst aus."):
        (
            "Quatre [Stabdübel:pl] doivent porter 100 kN de traction. Elles cèdent, et [Holz:le] "
            "autour d’elles s’arrache aussi."),
    (
        "Vier Stabdübel übereinander tragen die Querkraft und das Moment bis zum Gelenk. Sie "
        "reichen fast über die ganze Höhe, darum reisst das Holz nicht quer zur Faser auf. "
        "Erfüllt."):
        (
            "Quatre [Stabdübel:pl] superposées reprennent [Querkraft:le] et [Moment:le] jusqu’à "
            "[Gelenk:le]. Elles s’étendent presque sur toute la hauteur : [Holz:le] ne se fend "
            "donc pas perpendiculairement au fil. Satisfait."),
    "Vollgewindeschrauben, Datenblatt des Herstellers":
        "[Vollgewindeschraube:Pl], fiche technique du fabricant",
    "Widerstand R_90": "[Widerstand:Sg] R_90",
    "Zu nah am Hirnholz": "Trop près [Hirnholz:du]",
    "Zu wenige Stabdübel": "Trop peu de [Stabdübel:pl]",
    "Zugfestigkeit f_uk": "[Zugfestigkeit:Sg] f_uk",
    "Zugstab am Schlitzblech": "[Stab:Sg] tendue sur [Schlitzblech:un]",
    (
        "Zwei Bleche, die zu nah beieinander liegen: für ein so dünnes Holz dazwischen gibt die "
        "Norm keine Formel, und die Stabdübel bleiben grau."):
        (
            "Deux [Blech:pl] trop proches l’une de l’autre : pour un [Holz:sg] aussi mince entre "
            "elles, [Norm:le] ne donne pas de formule, et [Stabdübel:les] restent en gris."),
    "die Kombination «{name}» hat ein Moment von {M:g} kNm – diese Verbindung trägt keines":
        (
            "la combinaison « {name} » a [Moment:un] de {M:g} kNm – cet assemblage n’en reprend "
            "aucun"),
    "Breite b_p": "Largeur b_p",
    (
        "Der Wind hebt die Stütze an. Das halten nur Anker im Beton, und die rechnet die App "
        "nicht: der Nachweis bleibt grau und nennt den Grund."):
        (
            "[Wind:Le] soulève [Stütze:le]. Seules des [Ankerschraube:pl] dans [Beton:le] tiennent "
            "cela, et l’app ne les calcule pas : [Nachweis:le] reste grise et indique la raison."),
    (
        "Die Platte ist so breit wie die Stütze: für die Naht ringsum bleibt kein Platz. Der Fuss "
        "rechnet nicht, und im Bild steht das Mass rot."):
        (
            "[Fussplatte:Le] est aussi large que [Stütze:le] : il ne reste pas de place pour "
            "[Naht:le] tout autour. Le pied n’est pas calculé, et la cote apparaît en rouge dans "
            "l’image."),
    (
        "Ein Stück HEB 100 unter der Fussplatte hält die Querkraft. Es gibt sie tiefer ab, als sie"
        " ankommt: der Druck muss das Moment daraus aufnehmen. Mit wenig Druck geht das nicht "
        "mehr, es bräuchte Anker, und der Nachweis bleibt grau."):
        (
            "Un morceau de HEB 100 sous [Fussplatte:le] tient [Querkraft:le]. Il le transmet plus "
            "bas qu’il n’arrive : la compression doit reprendre [Moment:le] qui en résulte. Avec "
            "peu de compression, cela ne va plus, il faudrait des [Ankerschraube:pl], et "
            "[Nachweis:le] reste grise."),
    (
        "Eine HEA 240, eben gesägt, steht auf ihrer Platte auf: die Naht hält nur noch quer. Der "
        "Wind drückt längs der Flansche, und der Sockel ist kaum breiter als die Platte. Erfüllt; "
        "die Mörtelfuge ist dicker als empfohlen."):
        (
            "Un HEA 240, scié plan, repose sur sa [Fussplatte:sg] : [Naht:le] ne tient plus que "
            "transversalement. [Wind:Le] pousse le long [Flansch:des], et le socle est à peine "
            "plus large que [Fussplatte:le]. Satisfait ; le joint de [Mörtel:sg] est plus épais "
            "que recommandé."),
    (
        "Eine Platte von 12 mm biegt sich neben der Stütze weg und drückt nur auf einer kleinen "
        "Fläche. Auch Naht und Reibung reichen nicht."):
        (
            "Une [Fussplatte:sg] de 12 mm se dérobe à côté [Stütze:du] et n’appuie que sur une "
            "petite aire. [Naht:Le] et le frottement ne suffisent pas non plus."),
    (
        "Eine Stütze HEB 200 auf einer Fussplatte 300 × 300 × 25 mm und 30 mm Mörtel, 1100 kN "
        "Druck und 40 kN Querkraft. Die Reibung hält die Querkraft, und am knappsten ist der Druck"
        " unter der Platte. Erfüllt."):
        (
            "[Stütze:Un] HEB 200 sur [Fussplatte:un] de 300 × 300 × 25 mm et 30 mm de [Mörtel:sg],"
            " 1100 kN de compression et 40 kN d’[Querkraft:sg]. Le frottement tient "
            "[Querkraft:le], et le plus juste est la compression sous [Fussplatte:le]. Satisfait."),
    "Kehlnaht a_K": "[Kehlnaht:Sg] a_K",
    "Länge h_p": "Longueur h_p",
    "Länge l_K": "Longueur l_K",
    "Mörtelfestigkeit f_ck,m": "[Druckfestigkeit:Sg] [Mörtel:du] f_ck,m",
    "Mörtelfuge t_m": "Joint de [Mörtel:sg] t_m",
    "Reibbeiwert μ": "Coefficient de frottement μ",
    "Stahl der Stütze": "Acier [Stütze:du]",
    "Stützenfuss": "[Stützenfuss:Sg]",
    "Stützenfuss mit Knagge": "[Stützenfuss:Sg] avec [Knagge:sg]",
    "Stützenfuss mit Zug": "[Stützenfuss:Sg] en traction",
    "Stützenfuss über Kontakt": "[Stützenfuss:Sg] par contact",
    "Wenig Druck": "Peu de compression",
    "Wind hebt ab": "Soulèvement par [Wind:le]",
    "Zu dünne Fussplatte": "[Fussplatte:Sg] trop mince",
    "Zu kleine Fussplatte": "[Fussplatte:Sg] trop petite",
    "Aus dem Balkensystem": "Depuis [Balkensystem:le]",
    (
        "Massgebend von {n} Kombinationen aus dem Balkensystem: gerechnet sind alle, hergeleitet "
        "ist nur diese."):
        (
            "Déterminante parmi {n} combinaisons issues [Balkensystem:du] : toutes sont calculées,"
            " seule celle-ci est détaillée."),
    "Noch kein Stabende gewählt.": "Aucune extrémité [Stab:de] choisie pour l’instant.",
    "Stahlrahmen": "[Rahmen:Sg] en acier",
    "Träger im Stahlrahmen": "[Träger:Sg] dans un [Rahmen:sg] en acier",
    "{stab} ist im Balkensystem ein {dort}, hier ist {hier} gewählt.":
        "{stab} est {dort} dans [Balkensystem:le] ; ici, {hier} est choisi.",
    (
        "V und N kommen von beiden Enden des Trägers im Balkensystem «Stahlrahmen», je "
        "Kombination, die sich dort selbst bildet. Eine neue Last im Rahmen rechnet den Anschluss "
        "neu. Am knappsten sind die Schrauben. Erfüllt."):
        (
            "V et N viennent des deux extrémités [Träger:du] dans [Balkensystem:le] « [Rahmen:Sg] "
            "en acier », pour chaque combinaison qui s’y forme d’elle-même. Une nouvelle [Last:sg]"
            " sur [Rahmen:le] recalcule l’assemblage. [Schraube:Les] sont les plus sollicités. "
            "Vérifié."),
    (
        "die Kräfte kommen aus dem Balkensystem «{sandbox.name}» der Sandbox. Es beginnt nach "
        "jedem Laden der Seite neu, und hier rechnete es dann still mit anderem – eine Kopie davon"
        " nehmen (⧉) und die wählen."):
        (
            "les forces viennent [Balkensystem:du] « {sandbox.name} » de la sandbox. Il recommence"
            " à neuf à chaque chargement de la page, et ici, on calculerait alors sans bruit avec "
            "autre chose – en prendre une copie (⧉) et choisir celle-ci."),
    (
        "in «{kombination}» wirkt {groesse} = {wert} {einheit} ({ende}) – diese Verbindung nimmt "
        "das nicht auf. Im Balkensystem dort ein Gelenk setzen oder eine andere Verbindung wählen"):
        (
            "dans « {kombination} » agit {groesse} = {wert} {einheit} ({ende}) – cet assemblage ne"
            " le reprend pas. Placer là [Gelenk:un] dans [Balkensystem:le] ou choisir un autre "
            "assemblage"),
    "Abstand g": "Distance g",
    "Breite b_K": "Largeur b_K",
    "Breite b_s": "Largeur b_s",
    "Dicke t_s": "Épaisseur t_s",
    (
        "Ein Winkel L 80 × 80 × 8 mit drei Schrauben M20 8.8 an einem Knotenblech von 10 mm, unter"
        " 45° zur Naht, 130 kN Zug. Die Schrauben sitzen neben der Schwerachse des Winkels und "
        "tragen das Moment daraus; am knappsten sind die Schrauben. Erfüllt."):
        (
            "[Winkelprofil:Un] L 80 × 80 × 8 avec trois [Schraube:pl] M20 8.8 sur [Knotenblech:un]"
            " de 10 mm, à 45° de [Naht:le], 130 kN de traction. Les [Schraube:pl] sont à côté "
            "[Schwerachse:du] [Winkelprofil:du] et portent [Moment:le] qui en résulte ; le plus "
            "juste, ce sont les [Schraube:pl]. Satisfait."),
    "Flachstahl am Knotenblech": "Fer plat sur [Knotenblech:un]",
    "Schrauben hintereinander": "[Schraube:Pl] en file",
    "Stab an Knotenblech": "[Stab:Sg] sur [Knotenblech:un]",
    "Stab stösst an die Naht": "[Stab:Sg] butant contre [Naht:le]",
    "Stahl des Stabs": "Acier [Stab:du]",
    "Verband am Knotenblech": "Contreventement sur [Knotenblech:un]",
    "Versatz e_N": "Décalage e_N",
    "Winkel unter Druck": "[Winkelprofil:Sg] en compression",
    "Wurzelmass w": "Distance de trusquinage w",
    "Zu wenige Schrauben": "Trop peu de [Schraube:pl]",
    "Zwei Winkel am Knotenblech": "Deux [Winkelprofil:pl] sur [Knotenblech:un]",
    "die Kombination «{name}» hat eine Querkraft von {V:g} kN – diese Verbindung trägt keine":
        "la combinaison « {name} » a [Querkraft:un] de {V:g} kN – cet assemblage n’en porte pas",
    "Randabstand e_K": "Distance au [Rand:sg] e_K",
    "Winkel α": "Inclinaison α",
    (
        "Zwei L 100 × 100 × 10 beidseits eines Blechs von 15 mm, mit vier Schrauben M24, die "
        "zweimal abscheren, 450 kN Zug. Die Naht sitzt neben der Systemlinie und bekommt daraus "
        "ein Moment. Erfüllt."):
        (
            "Deux L 100 × 100 × 10 des deux côtés d’[Blech:un] de 15 mm, avec quatre [Schraube:pl]"
            " M24 en double [Schub:sg], 450 kN de traction. [Naht:Le] est à côté [Systemlinie:du] "
            "et en reçoit [Moment:un]. Satisfait."),
    (
        "Zwei Schrauben M16 4.6 sollen 150 kN Zug aus einem Winkel übertragen. Das volle Blech "
        "und die Naht halten, die Schrauben und ihre Löcher nicht."):
        (
            "Deux [Schraube:pl] M16 4.6 doivent transmettre 150 kN de traction depuis "
            "[Winkelprofil:un]. [Blech:Le] pleine et [Naht:le] tiennent, [Schraube:les] et leurs trous non."),
    (
        "Der Winkel endet 20 mm vor der Naht. Weil sie schräg läuft, stösst seine Ecke schon an "
        "sie: der Anschluss rechnet nicht und sagt, wie gross der Abstand sein muss."):
        (
            "[Winkelprofil:Le] s’arrête 20 mm avant [Naht:le]. Comme celle-ci est inclinée, son "
            "coin la touche déjà : l’assemblage ne se calcule pas et dit quelle doit être la "
            "distance."),
    (
        "Ein dicker Flachstahl an einem dicken Blech, mit dünnen Schrauben M12. Erfüllt, aber die "
        "Schrauben klemmen mehr als fünfmal ihren Durchmesser, und ein Hinweis sagt es."):
        (
            "Un fer plat épais sur une [Blech:sg] épaisse, avec de minces [Schraube:pl] M12. "
            "Satisfait, mais les [Schraube:pl] serrent plus de cinq fois leur diamètre, et l’app "
            "le dit."),
    "Abstand w": "Distance w",
    (
        "Die Spalten stehen nur 70 mm auseinander, neben dem Steg der Stütze und seiner "
        "Ausrundung: der Anschluss rechnet nicht und sagt, wie weit es sein muss."):
        (
            "Les files verticales ne sont écartées que de 70 mm, à côté [Steg:du] [Stütze:du] et "
            "de son congé : l’assemblage ne se calcule pas et dit quel écart il faut."),
    (
        "Ein IPE 300 an einer HEA 200, mit einer Platte von 10 mm und 2 × 3 Schrauben M20 8.8, V ="
        " 150 kN. Die Platte ist nur am Steg geschweisst: am knappsten ist der Steg neben der "
        "Naht. Erfüllt."):
        (
            "Un IPE 300 sur un HEA 200, avec [Stirnplatte:un] de 10 mm et 2 × 3 [Schraube:pl] M20 "
            "8.8, V = 150 kN. [Stirnplatte:Le] n’est soudée qu’à [Steg:le] : le plus critique est "
            "[Steg:le] à côté [Naht:du]. Satisfait."),
    "Eine Platte von 5 mm mit vier Schrauben M12 4.6 für V = 160 kN: kein Nachweis ist erfüllt.":
        (
            "[Stirnplatte:Un] de 5 mm avec quatre [Schraube:pl] M12 4.6 pour V = 160 kN : "
            "[Nachweis:aucun] n’est satisfaite."),
    "Kein Platz für die Muttern": "Pas de place pour les écrous",
    "Kurze Stirnplatte": "Courte [Stirnplatte:sg]",
    "Stirnplatte am Hauptträger": "[Stirnplatte:Sg] sur [Träger:un] principale",
    "Stirnplatte mit Zug": "[Stirnplatte:Sg] en traction",
    "Träger mit Stirnplatte": "[Träger:Sg] avec [Stirnplatte:sg]",
    "Zu dünne Stirnplatte": "[Stirnplatte:Sg] trop mince",
    (
        "Ein Träger am Flansch einer HEB 260, einmal mit 30 kN Druck, einmal mit 30 kN Zug. Druck "
        "geht durch Kontakt. Zug biegt die Platte, und die Norm gibt dafür keine Formel: dieser "
        "Nachweis bleibt grau, die übrigen sind erfüllt."):
        (
            "[Träger:Un] sur [Flansch:le] d’un HEB 260, une fois avec 30 kN de compression, une "
            "fois avec 30 kN de traction. La compression passe par contact. La traction fléchit "
            "[Stirnplatte:le], et [Norm:le] ne donne pas de formule pour cela : cette "
            "[Nachweis:sg] reste grise, les autres sont satisfaites."),
    (
        "Ein IPE 300 am Steg eines IPE 500, die Platte über der Mitte, mit Wind auch 25 kN Druck. "
        "Druck biegt den Steg quer, und die Norm gibt dafür keine Formel: das bleibt grau. Die "
        "Platte ist dick und biegt sich wenig; ein Hinweis sagt es."):
        (
            "Un IPE 300 sur [Steg:le] d’un IPE 500, [Stirnplatte:le] au-dessus du milieu, avec "
            "[Wind:le] aussi 25 kN de compression. La compression fléchit [Steg:le] "
            "transversalement, et [Norm:le] ne donne pas de formule pour cela : cela reste gris. "
            "[Stirnplatte:Le] est épaisse et fléchit peu ; l’app le dit."),
    "Ausklinkung zu kurz": "[Ausklinkung:Sg] trop court",
    "Beidseits ausgeklinkt": "[Ausklinkung:Sg] des deux côtés",
    (
        "Ein IPE 300 am Steg eines IPE 360, beide oben bündig: sein oberer Flansch ist über 75 mm "
        "weggeschnitten. Am Ende der Ausklinkung tragen der Steg und der untere Flansch die "
        "Querkraft und ihr Moment. Erfüllt."):
        (
            "Un IPE 300 sur [Steg:le] d’un IPE 360, tous deux à fleur en haut : son [Flansch:sg] "
            "supérieure est coupée sur 75 mm. Au bout [Ausklinkung:du], [Steg:le] et [Flansch:le] "
            "inférieure portent [Querkraft:le] et son [Moment:sg]. Satisfait."),
    "Länge l_A": "Longueur l_A",
    "Oben ausgeklinkt": "[Ausklinkung:Sg] en haut",
    (
        "Sie endet nach 50 mm, noch zwischen den Flanschen des Hauptträgers: der Anschluss rechnet"
        " nicht und sagt, wie lang sie sein muss."):
        (
            "Il s’arrête après 50 mm, encore entre [Flansch:les] [Träger:du] principale : "
            "l’assemblage ne se calcule pas et dit quelle longueur il lui faut."),
    "Tiefe h_o": "Profondeur h_o",
    "Tiefe h_u": "Profondeur h_u",
    (
        "Zwei gleich hohe Träger, IPE 300, mit einer Stirnplatte: oben und unten ist ausgeklinkt, "
        "und am Ende bleibt nur der Steg. Erfüllt."):
        (
            "Deux [Träger:pl] de même hauteur, IPE 300, avec [Stirnplatte:un] : [Ausklinkung:sg] "
            "en haut et en bas, et au bout il ne reste que [Steg:le]. Satisfait."),
    (
        "Am tragenden Bauteil sitzen die Schrauben 35 mm neben dem Rücken der Winkel: die Muttern "
        "lägen auf der Ausrundung. Der Anschluss rechnet nicht und nennt das kleinste Mass."):
        (
            "Sur [Bauteil:le] porteur, [Schraube:les] sont à 35 mm du dos [Winkelprofil:des] : les"
            " écrous seraient sur le congé. L’assemblage ne se calcule pas et indique la plus "
            "petite dimension."),
    (
        "Derselbe Träger, IPE 300, an zwei Winkeln L 100 x 100 x 10 mit je drei Schrauben M20 8.8 "
        "in jedem Schenkel, unter 150 kN. Vom Rücken der Winkel zu den Schrauben sind es 55 mm: am"
        " knappsten ist die Lochleibung im Steg des Trägers. Erfüllt."):
        (
            "[Träger:Le] est la même, IPE 300, sur deux [Winkelprofil:pl] L 100 x 100 x 10 avec "
            "trois [Schraube:pl] M20 8.8 dans chaque côté, sous 150 kN. Du dos [Winkelprofil:des] "
            "aux [Schraube:pl], il y a 55 mm : le plus juste est [Lochleibung:le] dans [Steg:le] "
            "[Träger:du]. Satisfait."),
    (
        "Ein IPE 300, oben ausgeklinkt, an zwei Winkeln am Steg eines IPE 360. Unter Querkraft "
        "geht er auf. Mit Wind kommt Zug dazu: er biegt die Winkel auf, und dafür gibt die Norm "
        "keine Formel – der Nachweis bleibt offen."):
        (
            "Un IPE 300, grugé en haut, sur deux [Winkelprofil:pl] contre [Steg:le] d’un IPE 360. "
            "Sous [Querkraft:sg], tout est satisfait. Avec [Wind:le] s’ajoute une traction : elle "
            "ouvre [Winkelprofil:les], et [Norm:le] ne donne pas de formule pour cela – "
            "[Nachweis:le] reste ouverte."),
    (
        "Ein einzelner Winkel L 90 x 90 x 8 mit zwei Schrauben M16 je Schenkel soll 150 kN tragen."
        " Nichts geht auf."):
        (
            "Une seule [Winkelprofil:sg] L 90 x 90 x 8 avec deux [Schraube:pl] M16 par côté doit "
            "porter 150 kN. Rien n’est satisfait."),
    "Muttern auf der Ausrundung": "Écrous sur le congé",
    "Nebenträger an zwei Winkeln": "[Träger:Sg] secondaire sur deux [Winkelprofil:pl]",
    "Träger an zwei Winkeln": "[Träger:Sg] sur deux [Winkelprofil:pl]",
    "Winkelanschluss": "Attache par [Winkelprofil:pl]",
    "Wurzelmass w_1": "Distance de trusquinage w_1",
    "Wurzelmass w_2": "Distance de trusquinage w_2",
    "Zu schwacher Winkel": "[Winkelprofil:Sg] trop faible",
    "Balken mit Bolzen im Freien": "[Balken:Sg] avec [Schraube:pl], à l’extérieur",
    "Balken zwischen zwei Blechen": "[Balken:Sg] entre deux [Blech:pl]",
    "Bleche aussen": "[Blech:Pl] extérieures",
    "Bolzen": "[Schraube:Pl]",
    "Bolzen hintereinander": "[Schraube:Pl] en file",
    "Drei Bolzen übereinander tragen die Querkraft und das Moment bis zum Gelenk. Erfüllt.":
        (
            "Trois [Schraube:pl] superposés portent [Querkraft:le] et [Moment:le] jusqu’à "
            "[Gelenk:le]. Satisfait."),
    (
        "Feuchtes Holz, und die Bolzen sitzen nur im oberen Teil des Balkens. Das Holz trägt "
        "weniger, und gegen den Querzug braucht es eine Verstärkung. Erfüllt."):
        (
            "[Holz:Sg] humide, et [Schraube:les] ne se trouvent que dans la partie supérieure "
            "[Balken:du]. [Holz:Le] porte moins, et il faut un renforcement contre [Querzug:le]. "
            "Satisfait."),
    (
        "Vier starke Bolzen M20 8.8 in einem Holz von nur 80 mm. Die Bolzen halten, aber das Holz "
        "um sie herum reisst aus."):
        (
            "Quatre [Schraube:pl] forts M20 8.8 dans [Holz:un] de seulement 80 mm. [Schraube:Les] "
            "tiennent, mais [Holz:le] autour s’arrache."),
    "Zu schmales Holz": "[Holz:Sg] trop étroit",
    "Zugstab zwischen zwei Blechen": "[Stab:Sg] tendue entre deux [Blech:pl]",
    (
        "Ein Stab aus Brettschichtholz, 120 × 200 mm, zwischen zwei Blechen von 8 mm, mit sechs "
        "Bolzen M16 4.6. Am knappsten sind die Bolzen: drei hintereinander tragen je weniger als "
        "einer allein. Erfüllt."):
        (
            "[Stab:Un] en [Holz:sg] lamellé-collé, 120 × 200 mm, entre deux [Blech:pl] de 8 mm, "
            "avec six [Schraube:pl] M16 4.6. [Schraube:Les] sont déterminants : trois en file "
            "portent chacun moins qu’un seul. Satisfait."),
    "Dicke t_L": "Épaisseur t_L",
    (
        "Die Bolzen sitzen nur im unteren Teil des Balkens. Die Querkraft reisst Stab und Laschen "
        "quer zur Faser auf: beide brauchen eine Verstärkung. Erfüllt."):
        (
            "[Schraube:Les] ne se trouvent que dans la partie inférieure [Balken:du]. "
            "[Querkraft:Le] fend [Stab:sg] et [Lasche:pl] perpendiculairement au fil : les deux "
            "ont besoin d’un renforcement. Vérifié."),
    (
        "Drei Bolzen übereinander und zwei hintereinander tragen Querkraft und Moment über den "
        "Stoss. Stab und Laschen sind aus verschiedenem Holz. Erfüllt."):
        (
            "Trois [Schraube:pl] superposés et deux à la file transmettent [Querkraft:sg] et "
            "[Moment:sg] à travers l’aboutage. [Stab:Sg] et [Lasche:pl] sont de [Holz:pl] "
            "différents. Vérifié."),
    (
        "Ein Stab, 120 × 200 mm, in der Länge gestossen: zwei Laschen von 80 mm und je Seite sechs"
        " Bolzen M16. Die Kraft biegt die Laschen quer, darum sind sie dicker als der halbe Stab. "
        "Erfüllt."):
        (
            "[Stab:Un], 120 × 200 mm, aboutée en longueur : deux [Lasche:pl] de 80 mm et six "
            "[Schraube:pl] M16 de chaque côté. La force fléchit [Lasche:les] latéralement, c’est "
            "pourquoi ils sont plus épais que la moitié [Stab:du]. Vérifié."),
    "Gestossener Balken": "[Balken:Sg] aboutée",
    (
        "Laschen von nur 30 mm. Die Bolzen halten, aber sie ziehen an der Innenseite der Laschen "
        "und biegen sie: das Holz hält das nicht."):
        (
            "Des [Lasche:pl] de seulement 30 mm. [Schraube:Les] tiennent, mais ils tirent sur la "
            "face intérieure [Lasche:des] et les fléchissent : [Holz:le] n’y résiste pas."),
    "Laschenstoss": "Aboutage à [Lasche:pl]",
    "Stoss mit Verstärkung": "Aboutage avec renforcement",
    "Zu dünne Laschen": "[Lasche:Pl] trop minces",
    "Zugstab mit Laschen": "[Stab:Sg] tendue avec [Lasche:pl]",
    "Breite b_2": "Largeur b_2",
    (
        "Die Bolzen sitzen in der Mitte eines 400 mm hohen Riegels, der Stab zieht quer zu seiner "
        "Faser. Ohne Verstärkung gibt die Norm keinen Widerstand: der Nachweis bleibt grau."):
        (
            "Les [Schraube:pl] se trouvent au milieu d’[Balken:un] de 400 mm de haut, [Stab:le] "
            "tire perpendiculairement à son fil. Sans renforcement, [Norm:le] ne donne aucune "
            "[Widerstand:sg] : [Nachweis:le] reste grise."),
    (
        "Ein einzelner Bolzen M16 als Gelenk. Er sitzt in der Mitte der Stütze und reisst sie quer"
        " zur Faser auf, darum braucht sie eine Verstärkung. Erfüllt."):
        (
            "Un seul [Schraube:sg] M16 comme [Gelenk:sg]. Il se trouve au milieu [Stütze:du] et le"
            " fend perpendiculairement au fil, c’est pourquoi il faut un renforcement. Vérifié."),
    (
        "Eine Strebe unter 45° liegt neben dem Träger und drückt mit 25 kN. Es gibt nur eine "
        "Scherfuge, und die Kraft greift neben der Achse an. Erfüllt."):
        (
            "Une contrefiche à 45° est à côté [Balken:du] et pousse avec 25 kN. Il n’y a qu’un "
            "plan de [Schub:sg], et la force agit à côté [Achse:du]. Vérifié."),
    "Gekreuzte Hölzer": "[Holz:Pl] croisés",
    "Höhe h_2": "Hauteur h_2",
    "Stab am hohen Riegel": "[Stab:Sg] sur [Balken:un] haute",
    "Strebe am Träger": "Contrefiche sur [Balken:le]",
    "Winkel γ": "Inclinaison γ",
    "Zange an der Stütze": "Moise sur [Stütze:le]",
    "Zange mit einem Bolzen": "Moise avec un seul [Schraube:sg]",
    (
        "Zwei Hölzer, je 60 × 200 mm, fassen eine Stütze, 120 × 200 mm. Vier Bolzen M12 gehen "
        "durch alle drei. Im Holz der Stütze drücken sie quer zur Faser: dort hält es weniger. "
        "Erfüllt."):
        (
            "Deux [Holz:pl], de 60 × 200 mm chacun, enserrent [Stütze:un], 120 × 200 mm. Quatre "
            "[Schraube:pl] M12 traversent les trois. Dans le [Holz:sg] [Stütze:du], ils appuient "
            "perpendiculairement au fil : il y résiste moins. Vérifié."),
    "Zweites Holz": "Second [Holz:sg]",
    "Abstand l_1": "Distance l_1",
    "Abstand l_2": "Distance l_2",
    "Abstand s": "Distance s",
    "Auflagerlänge l": "Longueur [Auflager:du] l",
    "Breite b_S": "Largeur b_S",
    "Schwelle, die sich eindrücken darf": "[Schwelle:Sg] qui peut s’enfoncer",
    "Stütze am Ende der Schwelle": "[Stütze:Sg] à l’extrémité [Schwelle:du]",
    "Stütze auf Schwelle": "[Stütze:Sg] sur [Schwelle:sg]",
    "Stütze auf der Schwelle": "[Stütze:Sg] sur [Schwelle:le]",
    "Tiefe h": "Profondeur h",
    "Tiefe Δh": "Profondeur Δh",
    "Träger auf dem Unterzug": "[Träger:Sg] sur [Balken:le] en retombée",
    "Träger auf einer Stütze": "[Träger:Sg] sur [Stütze:un]",
    "Trägerauflager": "[Auflager:Sg] [Träger:du]",
    "Verstärkte Ausklinkung": "[Ausklinkung:Sg] renforcé",
    "Vorholz v_l": "Débord v_l",
    "Vorholz v_r": "Débord v_r",
    "Zu tiefe Ausklinkung": "[Ausklinkung:Sg] trop profond",
    "die Kombination «{name}» hat eine Normalkraft von {N:g} kN – diese Verbindung trägt keine":
        (
            "la combinaison « {name} » a [Normalkraft:un] de {N:g} kN – cet assemblage n’en porte "
            "pas"),
    "Überstand ü": "Débord ü",
    "Doppelter Versatz": "Double [Versatz:sg]",
    "Höhe d": "Hauteur d",
    "Strebe im Versatz": "Contrefiche en [Versatz:sg]",
    "Tiefe t_2": "Profondeur t_2",
    "Tiefe t_v": "Profondeur t_v",
    "Versatz": "[Versatz:Sg]",
    "Vorholz a_v": "Débord a_v",
    "Winkel β": "Inclinaison β",
    "Zu kurzes Vorholz": "Débord trop court",
    "Zu tiefer Versatz": "[Versatz:Sg] trop profond",
    "Abstand e_A": "Distance e_A",
    "Anker je Seite": "[Ankerschraube:Pl] par côté",
    "Ankerbolzen, Datenblatt des Herstellers": "[Ankerschraube:Sg], fiche technique du fabricant",
    "Durchmesser ⌀_A": "Diamètre ⌀_A",
    "Eingespannte Stütze": "[Stütze:Sg] encastrée",
    "Eingespannter Stützenfuss": "[Stützenfuss:Sg] encastré",
    "Einspannung mit Ankerschrauben": "[Einspannung:Sg] avec [Ankerschraube:pl]",
    "Einspannung mit Knagge": "[Einspannung:Sg] avec [Knagge:sg]",
    "Kein Platz für die Anker": "Pas de place pour [Ankerschraube:les]",
    "Lichter Abstand s_A": "Distance libre s_A",
    "Länge l_v": "Longueur l_v",
    "Widerstand N_Rd,A": "[Widerstand:Sg] N_Rd,A",
    "Zu dünne Platte und zu kurze Anker":
        "[Fussplatte:Sg] trop mince et [Ankerschraube:pl] trop courtes",
    "Abstand p_A": "Écartement p_A",
    "Beton über der Fuge": "[Beton:Sg] au-dessus du joint",
    "Betonierfuge": "[Betonierfuge:Sg]",
    "Bewehrungsanschluss": "Liaison par [Anschlussbewehrung:sg]",
    "Durchmesser ⌀": "Diamètre ⌀",
    "Fuge ohne Stäbe": "Joint sans [Stab:pl]",
    "Kein Platz für die Stäbe": "Pas de place pour [Stab:les]",
    "Länge l_o": "Longueur l_o",
    "Länge l_u": "Longueur l_u",
    "Mit Erddruck": "Avec [Erddruck:le]",
    "Raue Betonierfuge": "[Betonierfuge:Sg] rugueux",
    "Streifen b": "Bande b",
    "Teilung s": "[Teilung:Sg] s",
    "Wand auf Fundament": "[Wand:Sg] sur [Fundament:sg]",
    "Wand mit Erddruck": "[Wand:Sg] avec [Erddruck:sg]",
    "Zu kurze Anschlussstäbe": "[Anschlussbewehrung:Sg] trop courte",
    "Abstand s_A": "Distance s_A",
    "Dünne Platte unter der Holzstütze": "[Fussplatte:Sg] mince sous [Stütze:le] en [Holz:sg]",
    "Holzstütze auf Beton": "[Stütze:Sg] en [Holz:sg] sur [Beton:sg]",
    "Holzstütze durch Reibung": "[Stütze:Sg] en [Holz:sg] tenue par frottement",
    "Schwelle auf Beton": "[Schwelle:Sg] sur [Beton:sg]",
    "Schwelle durch Reibung": "[Schwelle:Sg] tenue par frottement",
    "Streifen l": "Bande l",
    "Widerstand V_R": "[Widerstand:Sg] V_R",
    "Widerstand Z_R": "[Widerstand:Sg] Z_R",
    "Zu kleine Platte unter der Holzstütze":
        "[Fussplatte:Sg] trop petite sous [Stütze:le] en [Holz:sg]",
    "angenommen, für das Beispiel": "supposé, pour l’exemple",
    "Schwelle mit Ankern": "[Schwelle:Sg] avec [Verankerung:pl]",
    "Breite b_R": "Largeur b_R",
    "Dicke t_R": "Épaisseur t_R",
    "Dicke t_S": "Épaisseur t_S",
    "Druckspannung η_S": "[Spannung:Sg] de compression η_S",
    "Hoher Träger ohne Rippen": "[Träger:Sg] haute sans [Steife:pl]",
    "Kehlnaht a_R": "[Kehlnaht:Sg] a_R",
    "Kehlnaht a_S": "[Kehlnaht:Sg] a_S",
    "Kehlnaht a_f": "[Kehlnaht:Sg] a_f",
    "Kehlnaht a_w": "[Kehlnaht:Sg] a_w",
    "Nur Normalkraft": "[Normalkraft:Sg] seul",
    "Rahmenknoten": "[Rahmenknoten:Sg]",
    "Träger biegesteif an Stütze": "[Träger:Sg] rigidement assemblée [Stütze:au]",
    "Zu breite Rippen": "[Steife:Pl] trop larges",
    "Zu viel Zug": "Trop de traction",
    "Zwei Stegbleche": "Deux [Stegblech:pl]",
    "Überstand c_o": "Dépassement c_o",
    "Rahmenecke mit Rippen": "[Ecke:Sg] [Rahmen:de] avec [Steife:pl]",
    "Abstand p_z": "Distance p_z",
    "Breite b_I": "Largeur b_I",
    "Breite b_L": "Largeur b_L",
    "Dicke t_I": "Épaisseur t_I",
    "Fuge g": "Intervalle g",
    "Schrauben am Flansch hintereinander": "[Schraube:Pl] en file sur [Flansch:le]",
    "Schrauben am Steg hintereinander": "[Schraube:Pl] en file sur [Steg:le]",
    "Schrauben am Steg übereinander": "[Schraube:Pl] superposés sur [Steg:le]",
    "Trägerstoss": "[Trägerstoss:Sg]",
    "Trägerstoss, Laschen aussen und innen":
        "[Trägerstoss:Sg], [Lasche:pl] extérieurs et intérieurs",
    "Trägerstoss, nur die Flansche tragen M": "[Trägerstoss:Sg], seules [Flansch:les] portent M",
    "Trägerstoss, zu hohe Laschen": "[Trägerstoss:Sg], [Lasche:pl] trop hauts",
    "Träger mit Laschen gestossen": "[Träger:Sg] assemblée bout à bout avec des [Lasche:pl]",
    "Stützenstoss": "[Stützenstoss:Sg]",
    "Stütze mit Kontakt gestossen": "[Stütze:Sg] assemblée bout à bout par contact",
    "Stützenstoss, Druck durch die Laschen": "[Stützenstoss:Sg], compression par [Lasche:les]",
    "Stützenstoss mit viel Druck": "[Stützenstoss:Sg] à forte compression",
    "Schrauben nebeneinander|holz": "Vis côte à côte",
    "Schrauben übereinander|holz": "Vis superposées",
    "Vollgewindeschrauben": "[Vollgewindeschraube:Pl]",
    "Abstand a_y": "Distance a_y",
    "Abstand a_z": "Distance a_z",
    "Abstand c": "Distance c",
    "Abstand o": "Distance o",
    "Gewinde l_1": "Filetage l_1",
    "Gewinde l_2": "Filetage l_2",
    "Mindestabstand a_e": "Distance minimale a_e",
    "Mindestabstand a_x": "Distance minimale a_x",
    "Knickwiderstand R_k": "[Widerstand:Sg] [Knicken:au] R_k",
    "Zugwiderstand R_t": "[Widerstand:Sg] en traction R_t",
    "Gewinde zu nah am Hirnholz": "Filetage trop près [Hirnholz:du]",
    "Kurze Schrauben im hohen Träger": "Vis courtes dans [Träger:un] haute",
    "Nebenträger mit schrägen Schrauben": "[Träger:Sg] secondaire avec vis inclinées",
    "Schrauben nur auf Zug": "Vis en traction seule",
    "Verstärkter hoher Träger": "[Träger:Sg] haute renforcée",
    "Schräge Schrauben nach Norm": "Vis inclinées selon [Norm:le]",
    "Balken mit Lochblechen": "[Balken:Sg] avec [Blech:pl] perforées",
    "Eiche ohne Vorbohrung": "Chêne sans préperçage",
    "Eiche, vorgebohrt": "Chêne, prépercé",
    "Kurze Nägel": "Clous courts",
    "Loch d_0": "Trou d_0",
    "Lochbleche": "[Blech:Pl] perforées",
    "Lochraster": "Trame des trous",
    "Länge l": "Longueur l",
    "Nägel": "Clous",
    "Nägel hintereinander": "Clous l’un derrière l’autre",
    "Zugstab mit Lochblechen": "[Stab:Sg] tendue avec [Blech:pl] perforées",
    "Genagelte Laschen": "[Lasche:Pl] cloués",
    "Zugstab mit genagelten Laschen": "[Stab:Sg] tendue avec [Lasche:pl] cloués",
    "Genagelter Balkenstoss": "Aboutage cloué d’une [Balken:sg]",
    "Eiche mit Rillennägeln": "Chêne avec clous à anneaux",
    "Dünne Laschen": "[Lasche:Pl] minces",
    "Laschen zu dünn für die Nägel": "[Lasche:Pl] trop minces pour les clous",
    "Abstand z_o": "Distance z_o",
    "Abstand z_u": "Distance z_u",
    "Balkenschuh": "[Balkenschuh:Sg]",
    "Höhe h_S": "Hauteur h_S",
    "Mit Druck": "Avec compression",
    "Nebenträger im Balkenschuh": "[Träger:Sg] secondaire dans [Balkenschuh:un]",
    "Nebenträger zu tief": "[Träger:Sg] secondaire trop basse",
    "Niedriger Schuh": "Sabot bas",
    "Niedriger Schuh, verstärkt": "Sabot bas, renforcé",
    "Schuh ohne Datenblatt": "Sabot sans fiche technique",
    "Widerstand längs": "[Widerstand:Sg] en long",
    "Widerstand nach oben": "[Widerstand:Sg] vers le haut",
    "Widerstand nach unten": "[Widerstand:Sg] vers le bas",
    "Schuh mit Wind": "Sabot avec [Wind:sg]",
    "Winkelverbinder": "[Winkelverbinder:Pl]",
    "Balken auf Eiche": "[Balken:Sg] sur chêne",
    "Balken mit zwei Winkeln": "[Balken:Sg] avec deux [Winkelverbinder:pl]",
    "Ein einzelner Winkel": "Une seule [Winkelverbinder:sg]",
    "Winkel ohne Halt längs": "[Winkelverbinder:Pl] sans tenue en long",
    "Zu lange Nägel": "Clous trop longs",
    "Lagerplatte über der Wand": "[Lagerplatte:Sg] dépassant [Wand:du]",
    "Länge l_p": "Longueur l_p",
    "Schwerer Träger auf der Wand": "[Träger:Sg] lourde sur [Wand:le]",
    "Träger auf Beton": "[Träger:Sg] sur [Beton:sg]",
    "Träger auf der Wand": "[Träger:Sg] sur [Wand:le]",
    "Kleine Lagerplatte am Rand": "Petite [Lagerplatte:sg] [Rand:au]",
    "Randabstand a_R": "Distance [Rand:au] a_R",
    "Abstand der Last a_c": "Distance [Last:du] a_c",
    "Auskragung l_K": "Saillie l_K",
    "Breite b_P": "Largeur b_P",
    "Dicke der Stütze h_S": "Épaisseur [Stütze:du] h_S",
    "Hohe Konsole, gerade Stäbe": "[Konsole:Sg] haute, [Stab:pl] droites",
    "Höhe vorn h_v": "Hauteur à l’avant h_v",
    "Konsole an der Stütze": "[Konsole:Sg] sur [Stütze:le]",
    "Last vor der Konsole": "[Last:Sg] devant [Konsole:le]",
    "Länge in der Stütze l_S": "Longueur dans [Stütze:le] l_S",
    "Länge l_P": "Longueur l_P",
    "Zu niedrige Konsole": "[Konsole:Sg] trop basse",
    "Zu schwache Konsole": "[Konsole:Sg] trop faible",
    "Nur Wind": "[Wind:Sg] seul",
    "Abstand des Lagers a_c": "Distance [Lager:du] a_c",
    "Anzahl Bügel": "Nombre d’[Bügel:pl]",
    "Anzahl Stäbe unten": "Nombre de [Stab:pl] en bas",
    "Ausgeklinkter Träger": "[Träger:Sg] à bout entaillé",
    "Ausgeklinktes Auflager": "About entaillé",
    "Durchmesser ⌀_h": "Diamètre ⌀_h",
    "Durchmesser ⌀_u": "Diamètre ⌀_u",
    "Erster Bügel e_1": "Premier [Bügel:sg] e_1",
    "Hoher Träger, gerade Stäbe": "[Träger:Sg] haute, [Stab:pl] droites",
    "Höhe der Nase h": "Hauteur du nez h",
    "Höhe des Trägers h_T": "Hauteur [Träger:du] h_T",
    "Länge der Nase l_N": "Longueur du nez l_N",
    "Länge im Träger l_S": "Longueur dans [Träger:le] l_S",
    "Zu lange Nase": "Nez trop long",
    "Zu schwache Nase": "Nez trop faible",
    "Zugband endet in den Bügeln": "[Zugband:Sg] qui s’arrête dans les [Bügel:pl]",
    "Abstand der Bügel s_h": "Entraxe [Bügel:des] s_h",
    "Abstand der Querkraft e": "Distance [Querkraft:du] e",
    "Ankerplatte": "[Ankerplatte:Sg]",
    "Ankerplatte in der Stütze": "[Ankerplatte:Sg] dans [Stütze:le]",
    "Blechdicke t_B": "Épaisseur [Blech:du] t_B",
    "Bolzen durch die Wand": "Goujons à travers [Wand:le]",
    "Bolzen nebeneinander n": "Goujons côte à côte n",
    "Dicke der Platte t_P": "Épaisseur [Ankerplatte:du] t_P",
    "Dicke des Betons d_W": "Épaisseur [Beton:du] d_W",
    "Grosse Ankerplatte": "Grande [Ankerplatte:sg]",
    "Höhe der Platte h_P": "Hauteur [Ankerplatte:du] h_P",
    "Höhe des Blechs h_B": "Hauteur [Blech:du] h_B",
    "Kopf ⌀ d_K": "Tête ⌀ d_K",
    "Köpfe am Rand": "Têtes près [Rand:du]",
    "Kopfhöhe k": "Hauteur de la tête k",
    "Länge h": "Longueur h",
    "Nebeneinander g": "Côte à côte g",
    "Nur Zug": "Traction seule",
    "Rand oben c_o": "[Rand:Sg] en haut c_o",
    "Rand seitlich c_s": "[Rand:Sg] latéral c_s",
    "Rand unten c_u": "[Rand:Sg] en bas c_u",
    "Schaft ⌀ d": "Fût ⌀ d",
    "Streckgrenze f_y,B": "[Fliessgrenze:Sg] f_y,B",
    "Träger an der Wand": "[Träger:Sg] contre [Wand:le]",
    "Übereinander p": "L’un sur l’autre p",
    "Viel Zug": "Forte traction",
    "Zugfestigkeit f_u,B": "[Zugfestigkeit:Sg] f_u,B",
    "Zu weit vor der Platte": "Trop loin [Ankerplatte:du]",
    "Durchmesser ⌀_r": "Diamètre ⌀_r",
    "Durchmesser ⌀_v": "Diamètre ⌀_v",
    "Höhe der Stütze h": "Hauteur [Stütze:du] h",
    "Köcher": "[Köcher:Sg]",
    "Köcher mit rauen Flächen": "[Köcher:Sg] à faces rugueuses",
    "Nur Druck": "Compression seule",
    "Ringe oben n_o": "Anneaux du haut n_o",
    "Ringe unten n_u": "Anneaux du bas n_u",
    "Senkrechte Stäbe n_v": "[Stab:Pl] verticales n_v",
    "Stütze im Köcher": "[Stütze:Sg] dans [Köcher:le]",
    "Verguss t_m": "Scellement t_m",
    "Wanddicke d_w": "Épaisseur [Wand:du] d_w",
    "Wind ohne Last": "[Wind:Sg] sans [Last:sg]",
    "Zu dünne Wände": "[Wand:Pl] trop minces",
    "Zu knapper Köcher": "[Köcher:Sg] trop juste",
    "Festigkeit des Vergusses f_ck,m": "[Druckfestigkeit:Sg] du scellement f_ck,m",
    "Anschluss": "Raccord",
    "Höhe z": "Hauteur z",
    "Kreuzung mit fünf Anschlüssen": "Croisement avec cinq raccords",
    "Noch ohne Verbindung": "Encore sans assemblage",
    "Querträger, vorn und hinten": "[Träger:Sg] transversale, à l’avant et à l’arrière",
    "Riegel am Stützenkopf": "Traverse en tête de [Stütze:sg]",
    "Riegel, beidseits": "Traverse, des deux côtés",
    "Stahlknoten": "[Knoten:Sg] en acier",
    "Strebe unter dem Riegel": "Diagonale sous la traverse",
    "Stütze mit zwei Trägern": "[Stütze:Sg] avec deux [Träger:pl]",
    "Stützenkopf mit Strebe": "Tête de [Stütze:sg] avec diagonale",
    "Zu dünne Stütze": "[Stütze:Sg] trop mince",
    "Zugstab am Stützenkopf": "[Stab:Sg] tendue en tête de [Stütze:sg]",
    "Zwei am selben Ort": "Deux au même endroit",
    (
        "am Knoten sitzt die Verbindung «{sandbox.name}» der Sandbox. Sie beginnt nach jedem Laden"
        " der Seite neu, und hier rechnete es dann still mit anderem – eine Kopie davon nehmen (⧉)"
        " und die wählen."):
        (
            "l’assemblage « {sandbox.name} » de la sandbox se trouve [Knoten:au]. Il recommence à "
            "neuf à chaque chargement de la page, et ici, on calculerait alors sans bruit avec "
            "autre chose – en prendre une copie (⧉) et choisir celle-ci."),
    "bei Anschluss {n} ist noch keine Verbindung gewählt":
        "pour le raccord {n}, aucun assemblage n’est encore choisi",
    (
        "die Stütze endet am Knoten, über ihm wirkt nichts – die Kombination «{name}» ausschalten "
        "oder entfernen: gerechnet werden die der Anschlüsse"):
        (
            "[Stütze:le] s’arrête [Knoten:au], rien n’agit au-dessus – désactiver ou supprimer la "
            "combinaison « {name} » : ce sont celles des raccords qui comptent"),
    "die Verbindung von Anschluss {n} fehlt – eine andere wählen":
        "l’assemblage du raccord {n} manque – en choisir un autre",
    (
        "die Verbindung «{name}» hat keine Kombination «{kombination}» – am Knoten wirken alle mit"
        " demselben Namen zusammen"):
        (
            "l’assemblage « {name} » n’a pas de combinaison « {kombination} » – [Knoten:au], "
            "toutes celles du même nom agissent ensemble"),
    (
        "die Verbindung «{name}» nimmt «{kombination}» von mehreren Stabenden – für den Knoten "
        "braucht sie genau eines"):
        (
            "l’assemblage « {name} » prend « {kombination} » à plusieurs extrémités [Stab:de] – "
            "pour [Knoten:le], il lui en faut exactement une"),
    "die Verbindung «{name}» rechnet nicht – warum, steht bei ihr":
        "l’assemblage « {name} » ne se calcule pas – la raison y est indiquée",
    "noch kein Anschluss": "pas encore de raccord",
    "{name} ({seite})": "{name} ({seite})",
    "«{name}» hat noch {n} {n:Kombination|Kombinationen}, die der Knoten nicht rechnet: {namen}.":
        (
            "« {name} » a encore {n} {n:combinaison|combinaisons} que [Knoten:le] ne calcule pas :"
            " {namen}."),
    "«{name}» rechnet mit einem anderen Stahl der Stütze als der Knoten – denselben wählen":
        "« {name} » suppose un autre acier pour [Stütze:le] que [Knoten:le] – choisir le même",
    "«{name}» rechnet mit einer Stütze {dort}, der Knoten mit einer {hier} – dieselbe wählen":
        "« {name} » suppose [Stütze:un] {dort}, [Knoten:le] une {hier} – choisir la même",
    "Flaches Rohr am Knotenblech": "[Rohr:Sg] plat sur [Knotenblech:un]",
    "Länge l_S": "Longueur l_S",
    "Rohr an Knotenblech": "[Rohr:Sg] sur [Knotenblech:un]",
    "Rohr unter Druck": "[Rohr:Sg] en compression",
    "Rohr zu nah an der Naht": "[Rohr:Sg] trop près [Naht:du]",
    "Rundrohr am Knotenblech": "[Rohr:Sg] rond sur [Knotenblech:un]",
    "Schlitz s_R": "Fente s_R",
    "Strebe aus einem Rohr": "Diagonale en [Rohr:sg]",
    "Zu kurze Nähte am Rohr": "[Naht:Pl] trop courtes sur [Rohr:le]",
    "{profil} ist kein Rohr": "{profil} n’est pas [Rohr:un]",
    "Rundrohr mit kürzeren Nähten": "[Rohr:Sg] rond à [Naht:pl] plus courtes",
    (
        "«{name}» sitzt an keiner Stütze aus Stahl – an einen Knoten geht ein Fahnenblech, eine "
        "kurze Stirnplatte, ein Winkelanschluss, ein Stab oder Rohr an Knotenblech oder ein "
        "Rahmenknoten"):
        (
            "« {name} » ne se trouve pas sur une [Stütze:sg] en acier – [Knoten:un] accepte "
            "[Fahnenblech:un], une [Stirnplatte:sg] courte, des [Winkelprofil:pl], [Stab:un] ou "
            "[Rohr:un] sur [Knotenblech:sg] ou [Rahmenknoten:un]"),
    (
        "Ein L 120 × 80 × 10, der kürzere Schenkel am Blech, 80 kN Druck. Er liegt nur auf einer "
        "Seite und biegt das Blech quer: ob es knickt, rechnet die App dann nicht."):
        (
            "Un L 120 × 80 × 10, le côté le plus court contre [Blech:le], 80 kN de compression. Il"
            " n’est que d’un côté et fléchit [Blech:le] hors de son plan : l’app ne calcule alors "
            "pas si elle flambe."),
    "Andere Stütze als am Knoten": "Autre [Stütze:sg] qu’au [Knoten:sg]",
    "Blech in der Fussplatte": "[Blech:Sg] dans [Fussplatte:le]",
    "Fuss mit Strebe": "Pied avec diagonale",
    "Fuss mit zwei Streben": "Pied avec deux diagonales",
    "Fuss unter einem leeren Knoten": "Pied sous [Knoten:un] vide",
    "Gelenkiger Fuss mit Streben": "Pied articulé avec diagonales",
    "Knoten ohne Anschluss": "[Knoten:Sg] sans raccord",
    "Strebe des Verbands": "Diagonale du contreventement",
    "Strebe links am Fuss": "Diagonale à gauche du pied",
    "Strebe rechts am Fuss": "Diagonale à droite du pied",
    "Stütze über dem Fuss": "[Stütze:Sg] au-dessus du pied",
    "Zwei Streben über dem Fuss": "Deux diagonales au-dessus du pied",
    (
        "in «{kombination}» bleibt am Fuss ein Moment von {wert} kNm – das nimmt nur der "
        "eingespannte Stützenfuss auf"):
        (
            "dans « {kombination} », il reste au pied [Moment:un] de {wert} kNm – seul "
            "[Stützenfuss:le] encastré le reprend"),
    (
        "in «{kombination}» bleibt am Fuss {groesse} = {wert} {einheit} – dieser Fuss nimmt das "
        "nicht auf"):
        (
            "dans « {kombination} », il reste au pied {groesse} = {wert} {einheit} – ce pied ne le"
            " reprend pas"),
    (
        "«{name}» reicht in die Fussplatte: ihre Unterkante muss bei z = {ab:.0f} mm oder tiefer "
        "liegen"):
        (
            "« {name} » pénètre dans [Fussplatte:le] : sa face inférieure doit se trouver à z = "
            "{ab:.0f} mm ou plus bas"),
    "Aus dem Stahlknoten": "Depuis [Knoten:le] en acier",
    "Den gewählten Stahlknoten gibt es nicht mehr – einen anderen wählen.":
        "[Knoten:Le] en acier choisi n’existe plus – en choisir un autre.",
    "Der Stahlknoten «{name}» rechnet noch nicht – warum, steht bei ihm.":
        "[Knoten:Le] en acier « {name} » ne se calcule pas encore – la raison y est indiquée.",
    (
        "Massgebend von {n} Kombinationen aus dem Stahlknoten: gerechnet sind alle, hergeleitet "
        "ist nur diese."):
        (
            "Déterminante parmi {n} combinaisons issues [Knoten:du] en acier : toutes sont "
            "calculées, seule celle-ci est détaillée."),
    (
        "der Stahlknoten «{name}» rechnet mit einem anderen Stahl der Stütze als der Fuss – "
        "denselben wählen"):
        (
            "[Knoten:le] en acier « {name} » calcule avec un autre acier [Stütze:du] que le pied –"
            " choisir le même"),
    (
        "der Stahlknoten «{name}» rechnet mit einer Stütze {dort}, der Fuss mit einer {hier} – "
        "dieselbe wählen"):
        (
            "[Knoten:le] en acier « {name} » calcule avec [Stütze:un] {dort}, le pied avec {hier} "
            "– choisir la même"),
    (
        "die Kräfte kommen aus dem Stahlknoten und aus dem Balkensystem – eines davon abwählen, "
        "sonst zählen sie doppelt"):
        (
            "les forces viennent [Knoten:du] en acier et [Balkensystem:du] – désélectionner l’un "
            "des deux, sinon elles comptent double"),
    "«{name}» ist kein Stahlknoten": "« {name} » n’est pas [Knoten:un] en acier",
    "Abstand vom Ende": "Distance à l’extrémité",
    "Abstand x": "Distance x",
    "Blech auf dem Flansch": "[Blech:Sg] sur [Flansch:le]",
    "Drehung im Grundriss": "Orientation en plan",
    "Drehung um die eigene Achse": "Orientation autour de son [Achse:sg]",
    "Fahne": "[Fahnenblech:Sg]",
    "Fahne am Rechteckrohr": "[Fahnenblech:Sg] sur [Profil:un] creux rectangulaire",
    "Fahne am Steg": "[Fahnenblech:Sg] sur [Steg:le]",
    "Freier Knoten": "[Knoten:Sg] libre",
    "Fuge {n} verbindet ein Teil mit sich selbst": "La liaison {n} relie une pièce à elle-même",
    "Gehalten": "Tenu",
    "Kräfte der Kombinationen": "Forces des combinaisons",
    "Lage x": "Position x",
    "Lage y": "Position y",
    "Lage z": "Position z",
    "Lasche": "[Lasche:Sg]",
    "Lasche längs geschweisst": "[Lasche:Sg] soudé en long",
    "Neben der Achse": "À côté de [Achse:le]",
    "Obere Strebe": "Diagonale supérieure",
    "Schrauben nebeneinander": "[Schraube:Pl] côte à côte",
    "Schräger Träger an der Stütze": "[Träger:Sg] inclinée sur [Stütze:le]",
    "Strebe mit zwei Wegen": "Diagonale à deux chemins",
    "Strebe ohne Fuge": "Diagonale sans liaison",
    "Strebe zu nah am Rand": "Diagonale trop près [Rand:du]",
    "Teil {n}": "Pièce {n}",
    "Torsion M_x": "[Torsion:Sg] M_x",
    "Träger rundum geschweisst": "[Träger:Sg] soudée tout autour",
    "Untere Strebe": "Diagonale inférieure",
    "Zwei Streben an einem Blech": "Deux diagonales sur une [Blech:sg]",
    "am gehaltenen Ende wirkt eine Kraft – sie ginge nirgends durch den Knoten":
        "une force agit à l’extrémité tenue – elle ne traverserait nulle part [Knoten:le]",
    "bei Fuge {n} ist noch nicht gewählt, welche zwei Teile sie verbindet":
        "pour la liaison {n}, les deux pièces qu’elle relie ne sont pas encore choisies",
    "bei Kraft {n} ist noch keine Kombination gewählt, die es gibt":
        "pour la force {n}, aucune combinaison existante n’est encore choisie",
    "bei Kraft {n} ist noch nicht gewählt, an welchem Teil sie wirkt":
        "pour la force {n}, la pièce sur laquelle elle agit n’est pas encore choisie",
    "die Kraft an «{teil}» gilt {weg:.0f} mm vor seinem Ende, und es ist nur {l:.0f} mm lang":
        (
            "la force sur « {teil} » vaut {weg:.0f} mm avant son extrémité, et la pièce n’a que "
            "{l:.0f} mm de long"),
    "noch kein Teil": "pas encore de pièce",
    "noch nicht gewählt, an welchem Ende V, N und M der Kombinationen wirken":
        "l’extrémité où agissent V, N et M des combinaisons n’est pas encore choisie",
    "zwei Teile haben dieselbe Kennung": "deux pièces ont le même identifiant",
    (
        "{profil} geht an diesem Knoten nicht: es braucht ebene Wände, ein I-Profil oder ein "
        "Rechteckrohr"):
        (
            "{profil} ne va pas ici : il faut des faces planes, [Profil:un] en I ou creux "
            "rectangulaire"),
    "Blech unter Druck auf dem Flansch": "[Blech:Sg] comprimée sur [Flansch:le]",
    "Teil|knoten": "Pièce",
    "Fahne über dem Träger": "[Fahnenblech:Sg] au-dessus [Träger:du]",
    "Pfosten": "Montant",
}
