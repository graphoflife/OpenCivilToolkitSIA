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
    "Ein Querschnitt kommt aus einer {arten}, nicht aus «{art}».":
        "[Querschnitt:Un] provient d’une {arten}, pas de « {art} ».",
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
    "Richtungen {winkel} – der neue Schalter «Richtungen» steht auf «von Hand».":
        "Directions {winkel} – le nouveau sélecteur « Directions » est sur « à la main ».",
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
    "Verformungsmodul E_s,k": "Module de [Verformung:sg] E_s,k",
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
    "den Wänden": "[Wand:les]",
    (
        "der Fuss liegt in {fuss:g} m, die Schichten reichen bis {bis:g} m – unter dem Fuss fehlt "
        "noch Boden, der ihn trägt."):
        (
            "le pied est à {fuss:g} m, les couches descendent jusqu’à {bis:g} m – sous le pied, il"
            " manque encore du sol pour le porter."),
    (
        "der Querschnitt «{q.name}» nimmt eine {welche}, die es nicht mehr gibt – eine andere "
        "wählen."):
        (
            "[Querschnitt:le] « {q.name} » utilise une {welche} qui n’existe plus – en choisir une"
            " autre."),
    "der Querschnitt «{q.name}»: {grund.args[0]}":
        "[Querschnitt:le] « {q.name} » : {grund.args[0]}",
    "der Wand": "[Wand:le]",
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
    "die Raumlast": "[Raumlast:le]",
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
    (
        "die Wand '{wand}' nimmt eine Querschnittsanalyse, die es nicht gibt – aus ihr lässt sich "
        "kein Kern bauen."):
        (
            "[Wand:le] « {wand} » utilise [Querschnittsanalyse:un] qui n’existe pas – on ne peut "
            "en construire [Kern:aucun]."),
    "die Wand t = {self.t_r:g} mm ist zu dick für ein Rohr mit d_a = {self.d_a:g} mm.":
        "[Wand:le] t = {self.t_r:g} mm est trop épaisse pour [Rohr:un] de d_a = {self.d_a:g} mm.",
    (
        "die Wände haben verschiedene η_EI ({werte}), ein Kern hat eines je Geschoss – in der "
        "Datei allen Wänden dasselbe geben."):
        (
            "[Wand:les] ont des η_EI différents ({werte}), [Kern:un] en a un par [Geschoss:sg] – "
            "dans [Datei:le], donner la même valeur à toutes [Wand:les]."),
    "die Wände von früher lassen sich nicht lesen.": "[Wand:les] d’avant ne peuvent pas être lues.",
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
    (
        "{was} γ = {gamma:g} kN/m³ muss grösser sein als die des Wassers «{wasser.name}», γ_w = "
        "{gamma_w:g} kN/m³ – sonst ist γ' nicht positiv."):
        (
            "{was} γ = {gamma:g} kN/m³ doit être supérieure à celle de l’eau « {wasser.name} », "
            "γ_w = {gamma_w:g} kN/m³ – sinon γ − γ_w n’est pas positif."),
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
}
