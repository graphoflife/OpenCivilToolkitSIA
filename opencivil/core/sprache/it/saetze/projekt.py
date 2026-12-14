# Die Sätze aus opencivil/projekt/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "'datenfassung' ist eine ganze Zahl ab 1, nicht {zahl}.":
        "«datenfassung» è un numero intero a partire da 1, non {zahl}.",
    "'projekte' muss eine Liste von Projekten sein.":
        "«projekte» deve essere una lista di [Projekt:pl].",
    "'{f.name}' ist ein Schalter, true oder false – nicht {gelesen}.":
        "«{f.name}» è un interruttore, true o false – non {gelesen}.",
    "'{f.name}' muss ein Text sein, nicht {gelesen}.":
        "«{f.name}» deve essere un testo, non {gelesen}.",
    "'{f.name}' muss eine Liste sein, nicht {gelesen}.":
        "«{f.name}» deve essere una lista, non {gelesen}.",
    "'{f.name}' muss eine Zahl sein, nicht {gelesen}.":
        "«{f.name}» deve essere un numero, non {gelesen}.",
    "'{f.name}' muss eine Zuordnung sein, nicht {gelesen}.":
        "«{f.name}» deve essere un dizionario, non {gelesen}.",
    "'{f.name}' muss eine ganze Zahl sein, nicht {gelesen}.":
        "«{f.name}» deve essere un numero intero, non {gelesen}.",
    (
        "'{sorte}' steht schon im Projekt. Eine Normsorte braucht es nur einmal – mehrere Platten "
        "verwenden dieselbe."):
        (
            "«{sorte}» è già [Projekt:nel]. [Sorte:Un] normata non va duplicata – più [Platte:pl] "
            "usano la stessa."),
    "3D-Balkensystem": "[Balkensystem:Sg] 3D",
    "Abrostung Δt": "[Abrostung:Sg] Δt",
    "Absenkung": "Abbassamento",
    "Absenkungen": "Abbassamenti",
    "Abstand a": "Distanza a",
    "Abstand der Anker s": "Distanza tra [Anker:i] s",
    "Abstand der Punkte, an denen der Druckgurt seitlich gehalten ist":
        "Distanza tra i punti in cui il corrente compresso è vincolato lateralmente",
    "Abstand der Verankerung c_v": "Distanza [Verankerung:del] c_v",
    "Abstand der seitlichen Halterungen": "Distanza tra i ritegni laterali",
    "Anker": "[Anker:Sg]",
    "Ankerkraftbeiwert γ_A": "Coefficiente della forza [Anker:del] γ_A",
    "Anteil Material": "Quota di [Material:sg]",
    "Anteil aus der Tragsicherheit": "Quota [Einwirkung:dei] [Tragsicherheit:del]",
    "Anteil in Richtung 1": "Quota in direzione 1",
    "Anzahl": "Numero",
    "Auflagerkraft V_d": "[Auflagerkraft:Sg] V_d",
    "Auflagerlänge a": "Lunghezza [Auflager:del] a",
    "Auflast": "[Auflast:Sg]",
    "Auflast q_Ed": "[Auflast:Sg] q_Ed",
    "Aussendurchmesser d_a": "Diametro esterno d_a",
    "Aussparung": "[Aussparung:Sg]",
    "Aussparung {a.kennung}": "[Aussparung:Sg] {a.kennung}",
    "Aussparungen": "[Aussparung:Pl]",
    "Balkensystem": "[Balkensystem:Sg]",
    "Beiwert m": "Coefficiente m",
    "Beiwert q_h": "Coefficiente q_h",
    "Beiwert ψ_2": "Coefficiente ψ_2",
    "Bereich": "Zona",
    "Bereich {b.kennung}": "Zona {b.kennung}",
    "Bettung": "[Bettung:Sg]",
    "Bettung längs": "[Bettung:Sg] longitudinale",
    "Bettung quer": "[Bettung:Sg] trasversale",
    "Bettung quer in y": "[Bettung:Sg] trasversale in y",
    "Bettung quer in z": "[Bettung:Sg] trasversale in z",
    "Biegewiderstand M_Rd": "[Biegewiderstand:Sg] M_Rd",
    "Blech A_p je Meter Breite": "[Blech:Sg] A_p per metro di larghezza",
    "Blechverbunddecke": "[Blechverbunddecke:Sg]",
    "Breite B": "Larghezza B",
    "Breite b": "Larghezza b",
    "Breite b_x": "Larghezza b_x",
    "Breite b_y": "Larghezza b_y",
    "Breite der Bänder": "Larghezza delle strisce",
    "Böschung": "[Böschung:Sg]",
    "Bügel": "[Bügel:Pl]",
    "Bügeldurchmesser": "Diametro [Bügel:dei]",
    "Bügelteilung": "[Teilung:Sg] [Bügel:dei]",
    "Bügelteilung in x": "[Teilung:Sg] [Bügel:dei] in x",
    "Bügelteilung in y": "[Teilung:Sg] [Bügel:dei] in y",
    "Bügelzahl in y": "Numero [Bügel:dei] in y",
    "Darin steht kein Projekt – es braucht mindestens eines.":
        "Non contiene [Projekt:nessun] – ne serve almeno uno.",
    "Das Eigengewicht bekommen {faelle} – es gehört in einen Lastfall.":
        "[Eigengewicht:Il] è assegnato a {faelle} – va in un solo [Lastfall:sg].",
    "Das sieht nicht nach einem Projekt aus – keines der Felder {felder} ist vorhanden.":
        "Non sembra [Projekt:un] – nessuno dei campi {felder} è presente.",
    (
        "Das {erstes}. und das {i}. Projekt heissen beide '{projekt.name}'. Jedes Projekt braucht "
        "seinen eigenen Namen."):
        (
            "[Projekt:I] n. {erstes} e n. {i} si chiamano entrambi «{projekt.name}». Ogni "
            "[Projekt:sg] ha bisogno di un nome proprio."),
    "Decke": "[Decke:Sg]",
    "Decke '{self.name}'": "[Decke:Sg] «{self.name}»",
    "Der Nachweis '{nachweis.id}' gehoert zu keinem Bauteil.":
        "[Nachweis:Il] «{nachweis.id}» non appartiene a [Bauteil:nessun].",
    (
        "Der Name «{m.anzeigename}» ist zweimal vergeben. Materialnamen müssen eindeutig sein, "
        "sonst lässt sich im Bericht nicht erkennen, welches gemeint ist."):
        (
            "Il nome «{m.anzeigename}» è duplicato. I nomi [Material:dei] devono essere univoci, "
            "altrimenti [Bericht:nel] non si capisce quale sia inteso."),
    "Diagramm": "[Diagramm:Sg]",
    "Dichte ρ": "Densità ρ",
    "Dicke b_w": "Spessore b_w",
    "Dicke d": "Spessore d",
    "Dicke der Teilschichten Δz_max": "Spessore degli strati parziali Δz_max",
    "Dicke h": "Spessore h",
    "Dicke t_w": "Spessore t_w",
    "Die Beschreibung muss ein JSON-Objekt sein.": "La descrizione deve essere un oggetto JSON.",
    (
        "Die Datei lässt sich nicht in die Form von heute bringen: der Schritt von Datenfassung "
        "{von} zu {zu} scheitert an ihr ({art}: {fehler})."):
        (
            "[Datei:Il] non può essere portato alla forma attuale: il passaggio dalla versione dei"
            " dati {von} alla {zu} non riesce ({art}: {fehler})."),
    "Die Linienlast {l.kennung} hat keine Länge.": "[Linienlast:Il] {l.kennung} non ha lunghezza.",
    "Die Linienlast {l.kennung} liegt nicht waagrecht – das Werkzeug rechnet nur waagrechte.":
        (
            "[Linienlast:Il] {l.kennung} non è orizzontale – lo strumento considera solo quelli "
            "orizzontali."),
    (
        "Die Mappe hat nicht die Datenfassung {DATENFASSUNG} – eine Datei einer älteren öffnet "
        "Mappe.oeffnen."):
        (
            "Il raccoglitore non ha la versione dei dati {DATENFASSUNG} – Mappe.oeffnen apre "
            "[Datei:un] di una versione precedente."),
    (
        "Die Sicherung {sicherung} lässt sich nicht anlegen ({fehler.strerror}) – nichts "
        "geschrieben."):
        (
            "La copia di sicurezza {sicherung} non può essere creata ({fehler.strerror}) – non è "
            "stato scritto nulla."),
    (
        "Diese Datei stammt aus einer neueren Fassung des Werkzeugs: sie hat die Datenfassung "
        "{zahl}, diese Fassung liest bis {DATENFASSUNG}. Bitte das Werkzeug aktualisieren."):
        (
            "Questo [Datei:sg] proviene da una versione più recente dello strumento: ha la "
            "versione dei dati {zahl}, questa versione legge fino alla {DATENFASSUNG}. Aggiornare "
            "lo strumento."),
    "Druck negativ": "Compressione negativa",
    "Druckkraft": "[Druckkraft:Sg]",
    "Druckkraft N_Ed": "[Druckkraft:Sg] N_Ed",
    "Durchbiegung w": "[Durchbiegung:Sg] w",
    "Durchmesser": "Diametro",
    "Durchmesser D": "Diametro D",
    "Durchmesser d": "Diametro d",
    "Durchstanzen": "[Durchstanzen:Sg]",
    "Dübel bis zum Momentennullpunkt": "[Dübel:Pl] fino al punto di [Moment:sg] nullo",
    "E-Modul E": "[Elastizitätsmodul:Sg] E",
    "Eigengewicht": "[Eigengewicht:Sg]",
    "Ein Bauteil '{kennung}' gibt es im Aufbau nicht.":
        "Nell’assemblaggio non c’è [Bauteil:nessun] «{kennung}».",
    "Ein Bauteil '{kennung}' gibt es im Projekt nicht.":
        "[Projekt:Nel] non c’è [Bauteil:nessun] «{kennung}».",
    "Ein Querschnitt kommt aus einer {arten}, nicht aus «{art}».":
        "[Querschnitt:Un] proviene da una {arten}, non da «{art}».",
    "Einbindetiefe a_D": "[Einbindetiefe:Sg] a_D",
    "Eine App mit der Liste '{liste}' gibt es nicht. Möglich sind: {moeglich}.":
        "Non esiste un’app con la lista «{liste}». Valori possibili: {moeglich}.",
    "Eine Lagerart «{art}» gibt es nicht. Möglich sind: {moeglich}.":
        "Non esiste un tipo di [Auflager:sg] «{art}». Valori possibili: {moeglich}.",
    "Eine Materialart '{art}' gibt es nicht. Möglich sind: {moeglich}.":
        "Non esiste un tipo di [Material:sg] «{art}». Valori possibili: {moeglich}.",
    (
        "Eine Sandbox hat jede App ausser den Materialien – eine Liste '{liste}' gibt es dafür "
        "nicht. Möglich sind: {moeglich}."):
        (
            "Ogni app tranne [Material:i] ha una sandbox – non esiste una lista «{liste}» a tale "
            "scopo. Valori possibili: {moeglich}."),
    "Einen Eintrag '{kennung}' gibt es im Projekt nicht.":
        "[Projekt:Nel] non c’è [Eintrag:nessun] «{kennung}».",
    "Einwirkung": "[Einwirkung:Sg]",
    "Erdbeben": "[Erdbeben:Sg]",
    "Fachwerkmodell": "[Fachwerkmodell:Sg]",
    "Fall": "Caso",
    "Feder": "Molla",
    "Federsteifigkeit k_x": "[Steifigkeit:Sg] della molla k_x",
    "Federsteifigkeit k_y": "[Steifigkeit:Sg] della molla k_y",
    "Federsteifigkeit k_z": "[Steifigkeit:Sg] della molla k_z",
    "Federsteifigkeit k_φ": "[Steifigkeit:Sg] della molla k_φ",
    "Federsteifigkeit k_φx": "[Steifigkeit:Sg] della molla k_φx",
    "Federsteifigkeit k_φy": "[Steifigkeit:Sg] della molla k_φy",
    "Federsteifigkeit k_φz": "[Steifigkeit:Sg] della molla k_φz",
    "Festsetzkraft P_0": "Forza di bloccaggio P_0",
    "Fläche A_p": "Area A_p",
    "Flächenlast": "[Flächenlast:Sg]",
    "Flächenlast q_d": "[Flächenlast:Sg] q_d",
    "Flächenlasten": "[Flächenlast:Pl]",
    "Fundament": "[Fundament:Sg]",
    "GZG": "SLE",
    "GZG quasi-ständig": "SLE quasi permanente",
    "GZT": "SLU",
    "GZT günstig": "SLU favorevole",
    "Ganghöhe der Wendel s_w": "Passo della spirale s_w",
    "Gebrauchsfall": "Caso di [Gebrauchstauglichkeit:sg]",
    "Gebäude": "[Gebäude:Sg]",
    "Geschoss": "[Geschoss:Sg]",
    "Gleitkreis": "Cerchio di [Gleiten:sg]",
    "Gleitkreise": "Cerchi di [Gleiten:sg]",
    "Gleitpolygon": "Poligono di [Gleiten:sg]",
    "Gleitpolygone": "Poligoni di [Gleiten:sg]",
    "Grund": "[Grundbewehrung:Sg]",
    "Grundbruch": "[Grundbruch:Sg]",
    "Grundbruch '{eintrag.name}'": "[Grundbruch:Sg] «{eintrag.name}»",
    "Grundschwingzeit T₁ in x": "[Grundschwingzeit:Sg] T₁ in x",
    "Grundschwingzeit T₁ in y": "[Grundschwingzeit:Sg] T₁ in y",
    "Grundwasserspiegel": "[Grundwasserspiegel:Sg]",
    "Grösster Radius r_max": "Raggio massimo r_max",
    "Grösstes Mass der Einlage": "Dimensione massima dell’inserto",
    "Grösstes Moment 1. Ordnung um {achse} im Stab":
        "[Moment:Sg] massimo del primo ordine attorno a {achse} [Stab:nel]",
    "Grösstkorn D_max": "[Grösstkorn:Sg] D_max",
    "Hang": "Versante",
    "Hilfslinie": "Linea ausiliaria",
    "Höhe der Rippe h_p": "Altezza [Rippe:del] h_p",
    "Höhe des Druckglieds": "Altezza dell’elemento compresso",
    "Höhe des Gebäudes h": "Altezza [Gebäude:del] h",
    "Höhe h": "Altezza h",
    "Höhe h_T": "Altezza h_T",
    "Höhe über dem Fundament z_a": "Altezza sopra [Fundament:il] z_a",
    (
        "In {pfad} stehen {anzahl} Projekte – Projekt.laden liest eine Datei mit einem; alle "
        "öffnet Mappe.oeffnen."):
        (
            "{pfad} contiene {anzahl} [Projekt:pl] – Projekt.laden legge [Datei:un] con uno solo; "
            "Mappe.oeffnen li apre tutti."),
    (
        "Jeder Stab des Systems, dessen Querschnitt diese Querschnittsanalyse ist – auch einer, "
        "der später dazukommt"):
        (
            "Ogni [Stab:sg] del sistema la cui [Querschnitt:sg] è questa [Querschnittsanalyse:sg] "
            "– anche una aggiunta in seguito"),
    "Kam mit dem Beispiel «{titel}» ({app}).": "Arrivato con [Beispiel:il] «{titel}» ({app}).",
    "Kennwerte": "[Kennwert:Pl]",
    "Kennwerte von Hand": "[Kennwert:Pl] inserite a mano",
    "Kipplänge L_D": "[Kipplänge:Sg] L_D",
    "Kipplänge: {wo}": "[Kipplänge:Sg]: {wo}",
    "Kleinste Tiefe eines Gleitkörpers t_min": "Profondità minima di [Gleitkörper:un] t_min",
    "Kleinster Radius r_min": "Raggio minimo r_min",
    "Knickfall": "Caso di [Knicken:sg]",
    "Knicklänge": "[Knicklänge:Sg]",
    "Knicklänge L_K,y": "[Knicklänge:Sg] L_K,y",
    "Knicklänge L_K,z": "[Knicklänge:Sg] L_K,z",
    "Knicklänge um {a}": "[Knicklänge:Sg] attorno a {a}",
    "Knicknachweis": "[Nachweis:Sg] [Knicken:al]",
    "Knoten": "[Knoten:Pl]",
    "Knoten des Fachwerks": "[Knoten:Sg] [Fachwerk:del]",
    "Kohäsion c'_k": "[Kohäsion:Sg] c'_k",
    "Kombination": "Combinazione",
    (
        "Kombination «{k.name}»: ein Beiwert gehört zu einem Lastfall, den es nicht gibt – er "
        "zählt nicht."):
        (
            "Combinazione «{k.name}»: un coefficiente appartiene a [Lastfall:un] che non esiste – "
            "non viene considerato."),
    "Kombinationen": "Combinazioni",
    "Kraft": "Forza",
    "Kriechzahl φ": "[Kriechzahl:Sg] φ",
    "Lage": "[Bewehrungslage:Sg]",
    "Lager": "[Auflager:Sg]",
    "Last": "[Last:Sg]",
    "Last q": "[Last:Sg] q",
    "Lastbeiwert γ_Q": "Coefficiente di [Last:sg] γ_Q",
    "Lasten": "[Last:Pl]",
    "Lastfall": "[Lastfall:Sg]",
    "Lastfall des Schubflusses": "[Lastfall:Sg] [Schubfluss:del]",
    "Lastfälle": "[Lastfall:Pl]",
    "Linie": "Linea",
    "Linien": "Linee",
    "Linienlager": "[Auflager:Sg] lineare",
    "Linienlast": "[Linienlast:Sg]",
    "Linienlasten": "[Linienlast:Pl]",
    "Loch": "Buco",
    "Länge": "Lunghezza",
    "Länge L": "Lunghezza L",
    "Länge L_e": "Lunghezza L_e",
    "Länge der Stütze zwischen ihren seitlich gehaltenen Enden":
        "Lunghezza [Stütze:del] tra le sue estremità vincolate lateralmente",
    "Länge des Verankerungskörpers l_v": "Lunghezza del bulbo di [Verankerung:sg] l_v",
    "Länge h_D": "Lunghezza h_D",
    "Längsbewehrung": "[Längsbewehrung:Sg]",
    "Löcher": "Buchi",
    "Material": "[Material:Sg]",
    "Material '{kennung}' gibt es im Projekt nicht.":
        "[Projekt:Nel] non c’è [Material:nessun] «{kennung}».",
    "Materialien": "[Material:Pl]",
    (
        "Mehrere {was} heissen «{name}» – sie wären nicht zu unterscheiden. Gerechnet wird erst "
        "mit verschiedenen Namen."):
        (
            "Più {was} si chiamano «{name}» – non sarebbero distinguibili. Si calcola solo con "
            "nomi diversi."),
    (
        "Mehrere {wer} haben die Kennung «{kennung}» – sie wären nicht zu unterscheiden. Gerechnet"
        " wird erst mit verschiedenen."):
        (
            "Più {wer} hanno l’identificativo «{kennung}» – non sarebbero distinguibili. Si "
            "calcola solo con identificativi diversi."),
    "Mindestdicke": "Spessore minimo",
    "Mindestdurchmesser": "Diametro minimo",
    "Mittelpunkte in x": "Centri in x",
    "Mittelpunkte in y": "Centri in y",
    "Moment": "[Moment:Sg]",
    "Moment 1. Ordnung": "[Moment:Sg] del primo ordine",
    "Moment um y": "[Moment:Sg] attorno a y",
    "Moment um z": "[Moment:Sg] attorno a z",
    "Mögliche Stäbe": "[Stab:Pl] possibili",
    (
        "Neben der Datenfassung und der Liste 'projekte' steht nichts, auch kein Feld "
        "'{schluessel}'."):
        (
            "Oltre alla versione dei dati e alla lista «projekte» non c’è nulla, nemmeno un campo "
            "«{schluessel}»."),
    "Neigung α": "Inclinazione α",
    "Netzweite": "Dimensione della maglia",
    "Neues Projekt": "Nuovo [Projekt:sg]",
    "Normalkraft": "[Normalkraft:Sg]",
    "Normalkraft N_Ed": "[Normalkraft:Sg] N_Ed",
    "Normalkraft N_Ed (Druck negativ)": "[Normalkraft:Sg] N_Ed (compressione negativa)",
    "Nur die Stäbe, die hier gewählt sind – mit welchem Querschnitt auch immer":
        "Solo [Stab:i] scelte qui – qualunque sia la loro [Querschnitt:sg]",
    "Nutzlast": "[Nutzlast:Sg]",
    "Nutzlast Q_k": "[Nutzlast:Sg] Q_k",
    "Partialfaktor γ_c": "[Partialfaktor:Sg] γ_c",
    "Partialfaktor γ_cu": "[Partialfaktor:Sg] γ_cu",
    "Partialfaktor γ_φ": "[Partialfaktor:Sg] γ_φ",
    "Pfahl": "[Pfahl:Sg]",
    "Platte": "[Platte:Sg]",
    "Platte '{eintrag.name}': keine Schnittgrössen → kein Tragsicherheitsnachweis.":
        (
            "[Platte:Sg] «{eintrag.name}»: [Schnittgrösse:nessun] → [Nachweis:nessun] "
            "[Tragsicherheit:del]."),
    "Platte '{eintrag.name}': ohne x-Bewehrung kein Knicknachweis.":
        (
            "[Platte:Sg] «{eintrag.name}»: senza [Bewehrung:sg] in x, [Nachweis:nessun] "
            "[Knicken:al]."),
    "Platte '{eintrag.name}': ohne x-Bewehrung kein Verformungsnachweis.":
        (
            "[Platte:Sg] «{eintrag.name}»: senza [Bewehrung:sg] in x, [Nachweis:nessun] "
            "[Verformung:dei]."),
    "Platte '{self.name}', spannungsfaelle": "[Platte:Sg] «{self.name}», spannungsfaelle",
    "Platte {p.kennung}: Beton: {grund.text}.":
        "[Platte:Sg] {p.kennung}: [Beton:sg]: {grund.text}.",
    "Platten": "[Platte:Pl]",
    "Plattenbereiche": "Zone [Platte:del]",
    "Plattendicke h": "Spessore [Platte:del] h",
    "Polygon": "Poligono",
    "Pressung aus Erstbelastung q_E": "Pressione da primo [Last:sg] q_E",
    "Pressung aus Wiederbelastung q_W": "Pressione da ricarico q_W",
    "Profil": "[Profil:Sg]",
    "Projekt": "[Projekt:Sg]",
    "Projekt {nummer}": "[Projekt:Sg] {nummer}",
    "Punktlast": "[Einzellast:Sg]",
    "Punktlasten": "[Einzellast:Pl]",
    "QS Analyse": "[Querschnittsanalyse:Sg]",
    "Querkraft in y": "[Querkraft:Sg] in y",
    "Querkraft in z": "[Querkraft:Sg] in z",
    "Querkraftwiderstand V_Rd": "[Querkraftwiderstand:Sg] V_Rd",
    "Querlast": "[Querlast:Sg]",
    "Querlast p": "[Querlast:Sg] p",
    "Querlasten": "[Querlast:Pl]",
    "Querschnitt": "[Querschnitt:Sg]",
    "Querschnitt '{kennung}' gibt es im Projekt nicht.":
        "[Querschnitt:Il] «{kennung}» non esiste [Projekt:nel].",
    "Querschnitte": "[Querschnitt:Pl]",
    "Querschnittsanalyse": "[Querschnittsanalyse:Sg]",
    "Querschnittsanalyse '{kennung}' gibt es im Projekt nicht.":
        "[Querschnittsanalyse:Il] «{kennung}» non esiste [Projekt:nel].",
    "Querschnittsanalyse «{analyse.name}»": "[Querschnittsanalyse:Sg] «{analyse.name}»",
    "R_a,k auf Druck": "R_a,k a compressione",
    "Radien je Mittelpunkt": "Raggi per centro",
    "Radius r": "Raggio r",
    "Randabstand a_x": "Distanza [Plattenrand:dal] a_x",
    "Randabstand a_y": "Distanza [Plattenrand:dal] a_y",
    "Rasterweite": "Passo della griglia",
    "Raumlast gesättigt γ_g": "[Raumlast:Sg] saturo γ_g",
    "Raumlast γ": "[Raumlast:Sg] γ",
    "Rechenwahl": "Opzioni di [Berechnung:sg]",
    "Reibungswinkel φ'_k": "[Reibungswinkel:Sg] φ'_k",
    "Richtung 1": "Direzione 1",
    "Richtung 2": "Direzione 2",
    "Richtungen {winkel} – der neue Schalter «Richtungen» steht auf «von Hand».":
        "Direzioni {winkel} – il nuovo selettore «Direzioni» è su «a mano».",
    "Rippe oben b_o": "[Rippe:Sg], in alto b_o",
    "Rippe unten b_u": "[Rippe:Sg], in basso b_u",
    "Rippen n": "[Rippe:Pl] n",
    "Rippenabstand b_s": "Passo delle [Rippe:pl] b_s",
    "Runden": "Iterazioni",
    "Scheibe": "[Scheibe:Sg]",
    "Scheiben": "[Scheibe:Pl]",
    "Scherfestigkeit s_u,k": "[Scherfestigkeit:Sg] s_u,k",
    "Schicht": "Strato",
    "Schicht {nummer}": "Strato {nummer}",
    "Schichten": "Strati",
    "Schichthöhe h_0": "Altezza del corso h_0",
    "Schnitt": "[Schnitt:Sg]",
    "Schnitte": "[Schnitt:Pl]",
    "Schubfluss": "[Schubfluss:Sg]",
    "Schubmodul G": "Modulo di [Schub:sg] G",
    "Setzung": "[Setzung:Sg]",
    "Setzung '{eintrag.name}'": "[Setzung:Sg] «{eintrag.name}»",
    "Skript": "Script",
    "Spannglied": "[Spannglied:Sg]",
    "Spannung-Dehnung-Analyse": "Analisi [Spannung:sg]-[Dehnung:sg]",
    "Spannweite L": "[Spannweite:Sg] L",
    "Spannweite l_x": "[Spannweite:Sg] l_x",
    "Spannweite l_y": "[Spannweite:Sg] l_y",
    "Stab des Fachwerks": "[Stab:Sg] [Fachwerk:del]",
    "Stababstand s_x": "[Teilung:Sg] s_x",
    "Stababstand s_y": "[Teilung:Sg] s_y",
    "Stabdurchmesser ⌀_x": "[Stabdurchmesser:Sg] ⌀_x",
    "Stabdurchmesser ⌀_y": "[Stabdurchmesser:Sg] ⌀_y",
    "Stabilitätsnachweis": "[Nachweis:Sg] di stabilità",
    "Stabzahl": "Numero di barre",
    "Stahl": "Acciaio",
    "Stahlfläche": "Area d’acciaio",
    "Steinlänge l_St": "Lunghezza [Mauerstein:del] l_St",
    "Stelle": "Posizione",
    "Streifenbreite": "Larghezza della striscia",
    "Stufe": "Livello",
    "Sturzhöhe h_St": "Altezza [Sturz:del] h_St",
    "Stäbe im Modell": "[Stab:Pl] [Fachwerkmodell:nel]",
    "Ständige Last G_k": "[Last:Sg] permanente G_k",
    "Ständiger Anteil N_G,Ed/N_Ed": "Quota permanente N_G,Ed/N_Ed",
    "Ständiger Anteil der Normalkraft N_G,Ed/N_Ed":
        "Quota permanente [Normalkraft:del] N_G,Ed/N_Ed",
    "Stütze": "[Stütze:Sg]",
    "Stütze b_x": "[Stütze:Sg] b_x",
    "Stütze b_y": "[Stütze:Sg] b_y",
    "Stützen": "[Stütze:Pl]",
    "Stützenbereich l_x": "Zona [Stütze:del] l_x",
    "Stützenbereich l_y": "Zona [Stütze:del] l_y",
    "Stützenlänge L": "Lunghezza [Stütze:del] L",
    "Suchraster": "Griglia di ricerca",
    "System": "Sistema",
    "T_Ed, in Richtung von Bild 9.2.15,": "T_Ed, nella direzione della figura 9.2.15,",
    "Teilung": "[Teilung:Sg]",
    "Tiefe der Abminderung t_red": "Profondità della riduzione t_red",
    "Tiefe der Gleitfläche t": "Profondità [Gleitfläche:del] t",
    "Tiefe des Grundwassers t_w": "Profondità [Grundwasser:del] t_w",
    "Tiefe des Grundwasserspiegels t_w": "Profondità [Grundwasserspiegel:del] t_w",
    "Tiefe des Kopfs t_K": "Profondità della testa t_K",
    "Tiefe t": "Profondità t",
    "Tiefe t_1": "Profondità t_1",
    "Torsion": "[Torsion:Sg]",
    "Tragsicherheitseinwirkung": "[Einwirkung:Sg] di [Tragsicherheit:sg]",
    "Tragwiderstand R_k": "[Widerstand:Sg] ultima R_k",
    "Träger": "[Träger:Sg]",
    "Unbekannte Sorte '{sorte}' für {art}. Verfügbar: {sorten}.":
        "[Sorte:Sg] «{sorte}» sconosciuta per {art}. Disponibili: {sorten}.",
    "Verformung": "[Verformung:Sg]",
    "Verformungsfall": "Caso di [Verformung:sg]",
    "Verformungsmodul E_s,k": "Modulo di [Verformung:sg] E_s,k",
    "Verhaltensbeiwert q_x": "[Verhaltensbeiwert:Sg] q_x",
    "Verhaltensbeiwert q_y": "[Verhaltensbeiwert:Sg] q_y",
    "Verhältnis der Endmomente um {achse}, −1 bis 1":
        "Rapporto dei [Moment:pl] d’estremità attorno a {achse}, da −1 a 1",
    "Verhältnis der Endmomente ψ_{achse}": "Rapporto dei [Moment:pl] d’estremità ψ_{achse}",
    "Verteilbreite l_x": "Larghezza di ripartizione l_x",
    "Verteilbreite l_y": "Larghezza di ripartizione l_y",
    "Vorlage": "[Vorlage:Sg]",
    "Wand": "[Wand:Sg]",
    "Wanddicke t": "Spessore [Wand:del] t",
    "Wasser": "Acqua",
    "Wert": "Valore",
    "Widerstand R_d": "[Widerstand:Sg] R_d",
    "Widerstandsbeiwert γ_M": "[Widerstandsbeiwert:Sg] γ_M",
    "Widerstandsbeiwert γ_R": "[Widerstandsbeiwert:Sg] γ_R",
    "Wände": "[Wand:Pl]",
    "Zahl der Stäbe n": "Numero di barre n",
    "Zone": "Zona",
    "Zonen": "Zone",
    "Zug positiv": "Trazione positiva",
    "Zugfestigkeit f_u": "[Zugfestigkeit:Sg] f_u",
    "Zulage": "[Zulage:Sg]",
    "Zulässige Setzung s_zul": "[Setzung:Sg] ammissibile s_zul",
    "abweichender Wert": "valore divergente",
    "alle mit diesem Querschnitt": "tutte quelle con questa [Querschnitt:sg]",
    "aus der Tragsicherheit abgeleitet": "derivato [Tragsicherheit:dal]",
    "aus einer Platte": "da [Platte:un]",
    "aus einer Querschnittsanalyse": "da [Querschnittsanalyse:un]",
    (
        "b ist die kürzere Seite des Fundaments – die Länge L = {self.L:g} m muss mindestens so "
        "gross sein wie die Breite b = {self.b:g} m."):
        (
            "b è il lato corto [Fundament:del] – la lunghezza L = {self.L:g} m deve essere almeno "
            "pari alla larghezza b = {self.b:g} m."),
    "bei einer Platte in x-Richtung mit Zug unten, nicht negativ":
        "per [Platte:un] in direzione x con trazione in basso, non negativo",
    "bei mehreren übereinander die ganze; sie bestimmt die Schiefstellung":
        "se più sono sovrapposti, l’altezza totale; determina l’inclinazione",
    "bei «{q.name}» ist noch keine Querschnittsanalyse gewählt.":
        "per «{q.name}» non è ancora stata scelta [Querschnittsanalyse:nessun].",
    "das Eigengewicht kommt von selbst und lässt sich umbenennen, nicht löschen.":
        "[Eigengewicht:il] viene aggiunto automaticamente e si può rinominare, non eliminare.",
    "das Feld '{name}' fehlt.": "manca il campo «{name}».",
    "das Material «{stoff.name}» rechnet nicht – warum, steht bei ihm.":
        "[Material:il] «{stoff.name}» non calcola – il motivo è indicato presso di esso.",
    (
        "das Rechteck braucht einen Beton, und im Projekt steht noch keiner – projekt.beton(...) "
        "legt einen an."):
        (
            "il rettangolo richiede [Beton:un], e [Projekt:nel] non ce n’è ancora nessuno – "
            "projekt.beton(...) ne crea uno."),
    "das Tragglied, d_a = {self.d_a:g} mm, muss im Verpresskörper liegen, D = {self.D:g} mm.":
        (
            "l’elemento portante, d_a = {self.d_a:g} mm, deve trovarsi nel bulbo di iniezione, D ="
            " {self.D:g} mm."),
    "das gewählte Material gibt es nicht mehr – eines wählen":
        "[Material:il] scelto non esiste più – sceglierne uno",
    "den Wänden": "[Wand:i]",
    (
        "der Fuss liegt in {fuss:g} m, die Schichten reichen bis {bis:g} m – unter dem Fuss fehlt "
        "noch Boden, der ihn trägt."):
        (
            "il piede è a {fuss:g} m, gli strati arrivano fino a {bis:g} m – sotto il piede manca "
            "ancora il terreno che lo sostiene."),
    (
        "der Querschnitt «{q.name}» nimmt eine {welche}, die es nicht mehr gibt – eine andere "
        "wählen."):
        "[Querschnitt:il] «{q.name}» usa una {welche} che non esiste più – sceglierne un’altra.",
    "der Querschnitt «{q.name}»: {grund.args[0]}": "[Querschnitt:il] «{q.name}»: {grund.args[0]}",
    "der Wand": "[Wand:il]",
    "die Abrostung Δt = {self.dt:g} mm frisst den ganzen Stab ⌀ {self.d_a:g} mm.":
        "[Abrostung:il] Δt = {self.dt:g} mm consuma l’intera barra ⌀ {self.d_a:g} mm.",
    "die Abrostung Δt = {self.dt:g} mm frisst die ganze Wand t = {self.t_r:g} mm.":
        "[Abrostung:il] Δt = {self.dt:g} mm consuma l’intera [Wand:sg] t = {self.t_r:g} mm.",
    "die Flächen von «{q.name}» sind aus {stoffe} – das Material von Hand wählen.":
        "le superfici di «{q.name}» sono in {stoffe} – scegliere [Material:il] a mano.",
    (
        "die Kennung '{kennung}' gab es hier schon – eine Kennung kommt nie wieder. Frei ist "
        "'{frei}'."):
        (
            "l’identificativo «{kennung}» è già esistito qui – un identificativo non viene mai "
            "riutilizzato. «{frei}» è libero."),
    (
        "die Querschnittsanalyse «{analyse.name}» hat mehr als einen Beton («{namen}») – für E_cm "
        "braucht es genau einen"):
        (
            "[Querschnittsanalyse:il] «{analyse.name}» ha più di [Beton:un] («{namen}») – per E_cm"
            " ne serve esattamente uno"),
    (
        "die Querschnittsanalyse «{analyse.name}» ist ein {analyse.bauweise.querschnitt} – einen "
        "Kern rechnet das Werkzeug nur aus Stahlbeton"):
        (
            "[Querschnittsanalyse:il] «{analyse.name}» è di tipo {analyse.bauweise.querschnitt} – "
            "lo strumento calcola [Kern:un] solo in [Stahlbeton:sg]"),
    "die Querschnittsanalyse «{unfertig.name}» rechnet nicht ({unfertig.grund})":
        "[Querschnittsanalyse:il] «{unfertig.name}» non calcola ({unfertig.grund})",
    "die Raumlast": "[Raumlast:il]",
    "die Sandbox ({app}) fehlt – eine Sandbox lässt sich nicht löschen, nur zurücksetzen.":
        "manca la sandbox ({app}) – una sandbox non si può eliminare, solo reimpostare.",
    "die Sandbox heisst «{SANDBOX}», nicht «{sandbox.name}».":
        "la sandbox si chiama «{SANDBOX}», non «{sandbox.name}».",
    "die Sandbox lässt sich nicht löschen, nur zurücksetzen.":
        "la sandbox non si può eliminare, solo reimpostare.",
    (
        "die Stäbe haben keinen Platz – D/2 = {radius:g} mm reicht nicht für Überdeckung, Wendel "
        "und den halben Stab."):
        (
            "le barre non hanno spazio – D/2 = {radius:g} mm non basta per [Betonüberdeckung:sg], "
            "spirale e mezza barra."),
    (
        "die Wand '{wand}' nimmt eine Querschnittsanalyse, die es nicht gibt – aus ihr lässt sich "
        "kein Kern bauen."):
        (
            "[Wand:il] «{wand}» usa [Querschnittsanalyse:un] che non esiste – da essa non si può "
            "costruire [Kern:nessun]."),
    "die Wand t = {self.t_r:g} mm ist zu dick für ein Rohr mit d_a = {self.d_a:g} mm.":
        "[Wand:il] t = {self.t_r:g} mm è troppo spessa per [Rohr:un] con d_a = {self.d_a:g} mm.",
    (
        "die Wände haben verschiedene η_EI ({werte}), ein Kern hat eines je Geschoss – in der "
        "Datei allen Wänden dasselbe geben."):
        (
            "[Wand:i] hanno η_EI diversi ({werte}), [Kern:un] ne ha uno per [Geschoss:sg] – "
            "[Datei:nel] dare lo stesso valore a tutte [Wand:i]."),
    "die Wände von früher lassen sich nicht lesen.": "[Wand:i] di prima non si possono leggere.",
    "die gewählte Querschnittsanalyse gibt es nicht mehr – eine andere wählen":
        "[Querschnittsanalyse:il] scelta non esiste più – sceglierne un’altra",
    (
        "die Überdeckungen ergeben zusammen {zusammen:g} mm und lassen in einer {self.h:g} mm "
        "dicken Platte keinen Platz für Bewehrung."):
        (
            "[Betonüberdeckung:i] sommano a {zusammen:g} mm e in [Platte:un] spessa {self.h:g} mm "
            "non lasciano spazio per [Bewehrung:il]."),
    "ein Feld '{name}' gibt es nicht.": "non esiste un campo «{name}».",
    "ein Feld '{name}' gibt es nicht. Gemeint ist vielleicht '{gemeint}'?":
        "non esiste un campo «{name}». Forse si intende «{gemeint}»?",
    "ein Projekt braucht einen Namen.": "[Projekt:un] ha bisogno di un nome.",
    "ein Punkt muss aus zwei Zahlen bestehen, nicht {roh!r}.":
        "un punto deve essere composto da due numeri, non {roh!r}.",
    (
        "ein Querschnitt nimmt die {art} «{sandbox.name}». Sie beginnt nach jedem Laden der Seite "
        "neu, und hier rechnete es dann still mit anderem – eine Kopie von ihr nehmen (⧉) und die "
        "wählen."):
        (
            "[Querschnitt:un] usa «{sandbox.name}» ({art}). Ricomincia da capo a ogni caricamento "
            "della pagina, e qui si calcolerebbe allora in silenzio con altro – prenderne una "
            "copia (⧉) e scegliere quella."),
    "ein Stahlprofil aus der Tabelle": "[Profil:un] in acciaio dalla tabella",
    "ein eigenes Material darf nicht wie die Normsorte '{self.anzeigename}' heissen.":
        (
            "[Material:un] personalizzato non può chiamarsi come [Sorte:il] [Norm:del] "
            "«{self.anzeigename}»."),
    "eine Linie «{kennung}» gibt es nicht.": "non esiste una linea «{kennung}».",
    (
        "eine Normsorte darf keine abweichenden Kennwerte haben. Bitte zuerst zu einem eigenen "
        "Material machen."):
        (
            "[Sorte:un] [Norm:del] non può avere [Kennwert:pl] divergenti. Prima trasformarla in "
            "[Material:un] personalizzato."),
    "eine Platte '{platte}' gibt es nicht.": "non esiste [Platte:un] «{platte}».",
    "eine Sandbox hat jede App ausser den Materialien – eine Liste '{liste}' hat keine.":
        "ogni app tranne [Material:i] ha una sandbox – una lista «{liste}» non ne ha.",
    (
        "eine leere Analyse hat kein Rechteck, das beton= oder stahl= nähme – das Material nennt "
        "jedes Teil, das man zeichnet."):
        (
            "un’analisi vuota non ha un rettangolo che prenda beton= o stahl= – ogni parte che si "
            "disegna indica il proprio [Material:sg]."),
    "eine unveränderte Normsorte muss '{self.sorte}' heissen.":
        "[Sorte:un] [Norm:del] invariata deve chiamarsi «{self.sorte}».",
    "einen Kennwert '{kurzname}' gibt es nicht ({wie}). Möglich sind: {moeglich}.":
        "non esiste [Kennwert:un] «{kurzname}» ({wie}). Possibili: {moeglich}.",
    "einen Lastfall oder eine Kombination '{kennung}' gibt es nicht.":
        "non esiste [Lastfall:un] o combinazione «{kennung}».",
    "er kriecht": "è soggetta a [Kriechen:sg]",
    "es ist noch keiner gewählt.": "non ne è ancora stato scelto nessuno.",
    "es zieht die gewählte Seite": "tende il lato scelto",
    "für k (24) und die Imperfektion": "per k (24) e l’imperfezione",
    "gewählte": "selezionate",
    "hat noch {n} {n:Last|Lasten} – zuerst diese löschen.":
        "ha ancora {n} {n:carico|carichi} – eliminarli prima.",
    "hier gehört ein Eintrag mit Feldern hin, nicht {gelesen}.":
        "qui ci vuole [Eintrag:un] con campi, non {gelesen}.",
    "häufiger Lastfall": "[Lastfall:sg] frequente",
    "im Fenster «{f.art.beschriftung}»": "nella finestra «{f.art.beschriftung}»",
    "in '{f.name}' gehört ein {innen.__name__} hin, nicht {gelesen}.":
        "in «{f.name}» ci vuole un {innen.__name__}, non {gelesen}.",
    "je Richtung zwei Durchmesser, unten und oben – angegeben sind {anzahl} ({was}).":
        "due diametri per direzione, sotto e sopra – ne sono indicati {anzahl} ({was}).",
    "k der Grenze x/d": "k del limite x/d",
    "konstantes Moment, Querlast oder verschieblich: 1. Die Vorgabe 1 ist der ungünstigste Wert":
        (
            "[Moment:sg] costante, [Querlast:sg] o spostabile: 1. Il valore predefinito 1 è il più"
            " sfavorevole"),
    "nach Vorlage": "da [Vorlage:sg]",
    "negativ, in x-Richtung": "negativo, in direzione x",
    "noch kein Geschoss – unter «Geschosse» eines anlegen":
        "ancora [Geschoss:nessun] – crearne uno sotto «[Geschoss:Pl]»",
    (
        "noch kein Kern – unter «Kern» je Geschoss eine Querschnittsanalyse wählen, oder T₁ von "
        "Hand angeben"):
        (
            "ancora [Kern:nessun] – sotto «[Kern:Sg]» scegliere [Querschnittsanalyse:un] per "
            "[Geschoss:sg], oppure indicare T₁ a mano"),
    "noch kein Material gewählt": "ancora [Material:nessun] scelto",
    "noch kein Name.": "ancora nessun nome.",
    "noch keine Bewehrung.": "ancora [Bewehrung:nessun].",
    "noch keine Querschnittsanalyse gewählt": "ancora [Querschnittsanalyse:nessun] scelta",
    "noch keine Schicht – eine anlegen oder R_a,k aus einem Versuch eingeben.":
        "ancora nessuno strato – crearne uno o inserire R_a,k da una prova.",
    "noch keine Schicht – unter «Schichten» eine anlegen":
        "ancora nessuno strato – crearne uno sotto «Strati»",
    "noch keine {self.art.quelle.heisst} gewählt.":
        "{self.art.quelle.heisst}: ancora nessuna scelta.",
    "null: gehalten": "zero: trattenuto",
    "positiv im Gegenuhrzeigersinn": "positivo in senso antiorario",
    "positiv nach oben": "positivo verso l’alto",
    "positiv nach rechts": "positivo verso destra",
    "positiv zieht es unten, an der gestrichelten Faser":
        "positivo tende il lato inferiore, alla fibra tratteggiata",
    "positiv: Zug links": "positivo: trazione a sinistra",
    "positiv: Zug unten": "positivo: trazione in basso",
    "quasi-ständiger Lastfall": "[Lastfall:sg] quasi permanente",
    "um die y-Achse (Tragrichtung x)": "attorno [Achse:al] y (direzione portante x)",
    "um y, die starke Achse": "attorno a y, [Achse:il] forte",
    "um z, die schwache Achse": "attorno a z, [Achse:il] debole",
    "von Hand": "a mano",
    "{anzahl} Lagen angegeben, eine Platte hat genau {LAGENZAHL}.":
        "{anzahl} strati indicati, [Platte:un] ne ha esattamente {LAGENZAHL}.",
    "{art} '{name}'": "{art} «{name}»",
    "{art} {kennung}": "{art} {kennung}",
    "{art} {nummer}": "{art} {nummer}",
    "{b.titel} schneidet die Stütze: ein Bereich umschliesst sie ganz oder liegt neben ihr.":
        "{b.titel} interseca [Stütze:il]: una zona lo racchiude interamente o si trova accanto.",
    "{bereich_.heisst}: noch keine Zahl – es braucht mindestens eine.":
        "{bereich_.heisst}: ancora nessun numero – ne serve almeno uno.",
    (
        "{erster} und {wer} haben dieselbe Kennung '{eintrag.kennung}'. Jeder Eintrag braucht "
        "seine eigene."):
        (
            "{erster} e {wer} hanno lo stesso identificativo «{eintrag.kennung}». Ogni "
            "[Eintrag:sg] ha bisogno del proprio."),
    "{grund}, als «{anderer}» – die beiden unterscheiden sich nur in Satz- oder Leerzeichen":
        "{grund}, come «{anderer}» – i due differiscono solo per punteggiatura o spazi",
    "{grund}.": "{grund}.",
    (
        "{grund}. Die Nachweise legen ihre Ergebnisse unter dem Fallnamen ab – zwei solche Namen "
        "ergäben eine Zeile statt zwei."):
        (
            "{grund}. [Nachweis:I] salvano i loro [Ergebnis:pl] sotto il nome del caso – due nomi "
            "così darebbero una riga invece di due."),
    "{hinweis}; eine Blechverbunddecke trägt das nicht":
        "{hinweis}; [Blechverbunddecke:un] non lo sopporta",
    "{kennung} zeigt auf {fehlt} – einen solchen Knoten gibt es nicht.":
        "{kennung} rimanda a {fehlt} – non esiste [Knoten:un] simile.",
    "{kennung}: die Last gehört zu keinem Lastfall – sie wird nicht gerechnet.":
        "{kennung}: [Last:il] non appartiene a [Lastfall:nessun] – non viene calcolato.",
    "{linie.kennung} verweist auf einen Knoten, den es nicht gibt.":
        "{linie.kennung} rimanda a [Knoten:un] che non esiste.",
    "{name} (Kopie {i})": "{name} (copia {i})",
    "{name} (Kopie)": "{name} (copia)",
    "{name}, Beton": "{name}, [Beton:sg]",
    "{name}, Blech": "{name}, [Blech:sg]",
    "{name}: die Knoten {knoten} gibt es nicht.": "{name}: [Knoten:i] {knoten} non esistono.",
    "{satz}.": "{satz}.",
    "{self.n} Stäbe ⌀ {self.phi_l:g} berühren sich auf dem Kreis mit r_s = {r_s:g} mm.":
        "{self.n} barre ⌀ {self.phi_l:g} si toccano sul cerchio con r_s = {r_s:g} mm.",
    (
        "{was} γ = {gamma:g} kN/m³ muss grösser sein als die des Wassers «{wasser.name}», γ_w = "
        "{gamma_w:g} kN/m³ – sonst ist γ' nicht positiv."):
        (
            "{was} γ = {gamma:g} kN/m³ deve essere maggiore di quello dell’acqua «{wasser.name}», "
            "γ_w = {gamma_w:g} kN/m³ – altrimenti γ − γ_w non è positivo."),
    "{wert} gibt es als '{f.name}' nicht. Möglich sind: {moeglich}.":
        "{wert} non esiste come «{f.name}». Possibili: {moeglich}.",
    (
        "{wo}: die Schichten reichen nicht bis unter den Fuss → keine Steifigkeit und kein "
        "Widerstand quer."):
        (
            "{wo}: gli strati non arrivano sotto il piede → [Steifigkeit:nessun] e "
            "[Widerstand:nessun] trasversale."),
    "{wo}: die Schichten reichen nicht bis unter den Fuss → keine Steifigkeit.":
        "{wo}: gli strati non arrivano sotto il piede → [Steifigkeit:nessun].",
    "{wo}: {grund}": "{wo}: {grund}",
    "{wo}: {grund} → kein Nachweis.": "{wo}: {grund} → [Nachweis:nessun].",
    "{wo}: {grund} → nichts zu rechnen.": "{wo}: {grund} → niente da calcolare.",
    "{wo}: {grund}.": "{wo}: {grund}.",
    "{ziel} ist ein Ordner – einen Dateinamen angeben.":
        "{ziel} è una cartella – indicare un nome di [Datei:sg].",
    "{ziel} lässt sich nicht schreiben: {fehler.strerror}.":
        "{ziel} non si può scrivere: {fehler.strerror}.",
    "{ziel}: {fehler} Überschrieben wird sie nicht.": "{ziel}: {fehler} Non verrà sovrascritto.",
    (
        "«{name}» heisst ein Lastfall und eine Kombination – die beiden wären nicht zu "
        "unterscheiden. Gerechnet wird erst mit verschiedenen Namen."):
        (
            "«{name}» è il nome sia di [Lastfall:un] sia di una combinazione – i due non sarebbero"
            " distinguibili. Si calcola solo con nomi diversi."),
    "«{name}» ist als {was} schon vergeben": "«{name}» è già usato come {was}",
    "«{q.name}» bringt keines mit.": "«{q.name}» non ne fornisce nessuno.",
    "Öffnung": "[Öffnung:Sg]",
    "Öffnungen": "[Öffnung:Pl]",
    "Überbindemass quer ü_q": "Sovrapposizione trasversale ü_q",
    "Überbindemass ü": "Sovrapposizione ü",
    "Überdeckung c": "[Betonüberdeckung:Sg] c",
    "Überdeckung c_nom": "[Betonüberdeckung:Sg] c_nom",
    "Überdeckung oben": "[Betonüberdeckung:Sg] superiore",
    "Überdeckung unten": "[Betonüberdeckung:Sg] inferiore",
    (
        "Überdeckungen und Lagen ergeben zusammen {stapel:g} mm – mehr als die Dicke h = "
        "{eintrag.h:g} mm; die oberen und unteren Lagen kreuzten sich."):
        (
            "[Betonüberdeckung:Pl] e strati sommano a {stapel:g} mm – più dello spessore h = "
            "{eintrag.h:g} mm; gli strati superiori e inferiori si incrocerebbero."),
    "überschriebener Wert": "valore sovrascritto",
    (
        "η_a = {self.eta_a:g} liegt über {self.grundlage.eta_grenze:g}, dem Grenzwert für "
        "«{self.grundlage.beschriftung}» ({self.grundlage.referenz})."):
        (
            "η_a = {self.eta_a:g} supera {self.grundlage.eta_grenze:g}, il valore limite per "
            "«{self.grundlage.beschriftung}» ({self.grundlage.referenz})."),
    (
        "η_a,tr = {self.eta_tr:g} liegt über {berechnung.eta_grenze:g}, dem Grenzwert für einen "
        "gerechneten Widerstand ({berechnung.referenz}); quer wird er immer gerechnet."):
        (
            "η_a,tr = {self.eta_tr:g} supera {berechnung.eta_grenze:g}, il valore limite per "
            "[Widerstand:un] calcolata ({berechnung.referenz}); trasversalmente viene sempre "
            "calcolata."),
    "⌀ der Stäbe": "⌀ delle barre",
    "⌀ der Wendel": "⌀ della spirale",
    (
        "die Platte ist mit h = {h:g} mm zu dünn – Überdeckung und Stäbe brauchen im Mittel "
        "{tiefe} mm, d wäre {d_h} mm. Sie muss dicker sein als {tiefe} mm."):
        (
            "[Platte:il] con h = {h:g} mm è troppo sottile – [Betonüberdeckung:il] e le barre "
            "richiedono in media {tiefe} mm, d sarebbe {d_h} mm. Deve essere più spessa di {tiefe}"
            " mm."),
    (
        "Bereich {kennung} ist mit h = {h:g} mm zu dünn – Überdeckung und Stäbe brauchen im Mittel"
        " {tiefe} mm, d wäre {d_h} mm. Er muss dicker sein als {tiefe} mm."):
        (
            "La zona {kennung} con h = {h:g} mm è troppo sottile – [Betonüberdeckung:il] e le "
            "barre richiedono in media {tiefe} mm, d sarebbe {d_h} mm. Deve essere più spessa di "
            "{tiefe} mm."),
    "Lager|mehrzahl": "[Auflager:Pl]",
    "Linienlager|mehrzahl": "[Auflager:Pl] lineari",
    "Träger|mehrzahl": "[Träger:Pl]",
    "Anker|mehrzahl": "[Anker:Pl]",
    "Suchraster|mehrzahl": "Griglie di ricerca",
    "Grundwasserspiegel|mehrzahl": "[Grundwasserspiegel:Pl]",
    "{namen}: eine Analyse rechnet eine Blechverbunddecke – die übrigen löschen.":
        "{namen}: un’analisi calcola una sola [Blechverbunddecke:sg] – eliminare le altre.",
    "Knicken, Verformung (e_2d)": "[Knicken:Sg], [Verformung:sg] (e_2d)",
    "Knicken, Widerstand (N_Rd)": "[Knicken:Sg], [Widerstand:sg] (N_Rd)",
    "Platte «{bauteil.name}»": "[Platte:Sg] «{bauteil.name}»",
    "Querschnitt '{name}', E_eq": "[Querschnitt:Sg] «{name}», E_eq",
    "Querschnitt «{q.name}»: {grund}": "[Querschnitt:Sg] «{q.name}»: {grund}",
    "Schicht '{name}'": "Strato «{name}»",
    "Tragsicherheit, Rechenwahl": "[Tragsicherheit:Sg], opzioni di [Berechnung:sg]",
}
