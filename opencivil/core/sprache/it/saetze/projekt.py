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
    "die Wand t = {self.t_r:g} mm ist zu dick für ein Rohr mit d_a = {self.d_a:g} mm.":
        "[Wand:il] t = {self.t_r:g} mm è troppo spessa per [Rohr:un] con d_a = {self.d_a:g} mm.",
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
    (
        "Acht Geschosse auf einem Kern aus einer Winkelwand, deren y und z keine Hauptachsen sind "
        "– ein grauer Hinweis sagt es. In y schwingt der Turm so langsam, dass das "
        "Ersatzkraftverfahren nicht mehr gilt."):
        (
            "Otto [Geschoss:pl] su [Kern:un] formato da [Wand:un] a L, i cui y e z non sono "
            "[Achse:pl] principali – [Hinweis:un] grigia lo segnala. In y la torre oscilla così "
            "lentamente che [Ersatzkraftverfahren:il] non vale più."),
    "Alle Nachweise": "Tutte [Nachweis:i]",
    "Alles einmal": "Tutto insieme",
    "Am Hang": "Su un pendio",
    "Baugrube": "Scavo",
    "Beispiel 17.12": "[Beispiel:Sg] 17.12",
    (
        "Beispiele hat jede App ausser den Materialien – eine Liste '{liste}' gibt es dafür nicht."
        " Möglich sind: {listen}."):
        (
            "Ogni app tranne [Material:i] ha degli [Beispiel:pl] – non esiste una lista «{liste}» "
            "per questo. Valori possibili: {listen}."),
    "Beweglich": "Labile",
    "Damm": "Rilevato",
    (
        "Das Beispiel braucht {name} – im Projekt heisst schon ein anderes Material so. "
        "Umbenennen, dann geht es."):
        (
            "[Beispiel:Il] ha bisogno di {name} – [Projekt:nel] un altro [Material:sg] ha già "
            "questo nome. Rinominarlo, poi funziona."),
    (
        "Das Beispiel der Tabelle 8.4 aus dem Buch von Lang, Huder, Amann und Puzrin: ein starres "
        "Bauwerk 15 × 8 m auf Kiessand über Ton. Mit 20 mm zulässiger Setzung geht es knapp nicht "
        "auf."):
        (
            "[Beispiel:Il] della tabella 8.4 dal libro di Lang, Huder, Amann e Puzrin: "
            "[Bauwerk:un] rigida di 15 × 8 m su ghiaia sabbiosa sopra argilla. Con [Setzung:un] "
            "ammissibile di 20 mm non è soddisfatto, per poco."),
    "Das Beispiel «{titel}» braucht zwei Einträge der App {app} – ihre Sandbox fasst nur einen.":
        (
            "[Beispiel:Il] «{titel}» richiede due [Eintrag:pl] dell’app {app} – la sua sandbox ne "
            "contiene una sola."),
    (
        "Das Ende einer Wand von 250 mm: ohne Durchstanzbewehrung geht es nicht auf. Stufe 2 "
        "rechnet hier wie Stufe 1, und einen Vorschlag für die Bewehrung gibt es noch nicht."):
        (
            "L’estremità di [Wand:un] di 250 mm: senza [Durchstanzbewehrung:sg] non è soddisfatto."
            " Il livello 2 qui calcola come il livello 1, e una proposta per [Bewehrung:il] non "
            "c’è ancora."),
    (
        "Der Hang aus Beispiel 17.12 des Buchs von Lang, Huder, Amann und Puzrin, nach Fellenius; "
        "F mit charakteristischen Werten steht zur Auskunft unter dem Nachweis. Ein Suchraster "
        "findet einen ungünstigeren Kreis."):
        (
            "Il pendio [Beispiel:del] 17.12 del libro di Lang, Huder, Amann e Puzrin, secondo "
            "Fellenius; F con [charakteristischer Wert:i] è indicato a titolo informativo sotto "
            "[Nachweis:il]. Una griglia di ricerca trova un cerchio più sfavorevole."),
    (
        "Die Ecke zweier Wände von 250 mm: ohne Durchstanzbewehrung geht es nicht auf. Stufe 2 "
        "rechnet hier wie Stufe 1, und einen Vorschlag für die Bewehrung gibt es noch nicht."):
        (
            "[Ecke:Il] di due [Wand:pl] di 250 mm: senza [Durchstanzbewehrung:sg] non è "
            "soddisfatto. Il livello 2 qui calcola come il livello 1, e una proposta per "
            "[Bewehrung:il] non c’è ancora."),
    (
        "Die Tragsicherheit mit dem Spannungsblock 0.85·x. Eine Einwirkung hält das Moment fest: "
        "die Probe zeigt dann, wie weit die Normalkraft noch wachsen darf. Die Stahlspannung von "
        "Hand, das Knicken einer Wand."):
        (
            "[Tragsicherheit:Il] con [Spannungsblock:il] 0.85·x. [Einwirkung:Un] tiene fisso "
            "[Moment:il]: la prova mostra allora fino a che punto [Normalkraft:il] può ancora "
            "crescere. [Spannung:Il] nell’acciaio a mano, [Knicken:il] di [Wand:un]."),
    (
        "Die unendlich lange Böschung aus Kap. 9.1.8 des Buchs: das Wasser strömt hangparallel bis"
        " zur Oberfläche, und mit Bemessungswerten geht sie nicht auf."):
        (
            "[Böschung:Il] infinitamente lunga dal cap. 9.1.8 del libro: l’acqua scorre parallela "
            "al pendio fino alla superficie, e con [Bemessungswert:i] non è soddisfatta."),
    (
        "Dieselbe Platte nach der FEM im Netz von 0.5 m, ein Träger 300 mm unter der Platte: jedes"
        " Bild der Platte, auch die Durchbiegung, ein Schnitt quer durch die Felder und M und V "
        "eines Trägers."):
        (
            "La stessa [Platte:sg] secondo la FEM con una mesh di 0.5 m, [Träger:un] 300 mm sotto "
            "[Platte:il]: ogni immagine [Platte:del], anche [Durchbiegung:il], [Schnitt:un] "
            "trasversale attraverso [Feld:i] e M e V di [Träger:un]."),
    (
        "Dieselbe Wand nach dem Verfahren SIMP im Netz von 0.2 m: «Fachwerk suchen» verteilt das "
        "Material zur steifsten Form, und daraus liest das Werkzeug ein Fachwerk."):
        (
            "La stessa [Wand:sg] secondo [Verfahren:il] SIMP con una mesh di 0.2 m: «Cerca "
            "[Fachwerk:sg]» distribuisce [Material:il] nella forma più rigida, e da essa lo "
            "strumento ricava [Fachwerk:un]."),
    (
        "Drainiert mit Kohäsion, geneigter Sohle, geneigtem Gelände, einer Auflast und dem Wasser "
        "im Gleitkörper. Die steile Kombination ist so schräg, dass ein Faktor der Lastneigung "
        "unter null fiele: dort gehen Grundbruch und Gleiten nicht auf."):
        (
            "Drenato, con [Kohäsion:sg], [Fundamentsohle:un] inclinato, terreno inclinato, "
            "[Auflast:un] e l’acqua [Gleitkörper:nel]. La combinazione ripida è così obliqua che "
            "un fattore di inclinazione [Last:del] scenderebbe sotto zero: lì [Grundbruch:il] e "
            "[Gleiten:il] non sono soddisfatti."),
    "Durchlaufträger": "[Durchlaufträger:Sg]",
    (
        "Ein Balken 300 × 600 mm über drei Felder von 5, 6 und 5 m. Das Eigengewicht rechnet das "
        "System selbst, die Auflast liegt auf allen Feldern, die Nutzlast nur auf dem mittleren. "
        "Kombiniert in Tragsicherheit und Gebrauch: Momente, Querkräfte, Lagerkräfte und die "
        "Durchbiegung."):
        (
            "[Balken:Un] 300 × 600 mm su tre [Feld:pl] di 5, 6 e 5 m. [Eigengewicht:Il] lo calcola"
            " il sistema stesso, [Auflast:il] agisce su tutte [Feld:i], [Nutzlast:il] solo su "
            "quella centrale. Combinati in [Tragsicherheit:sg] ed [Gebrauchstauglichkeit:sg]: "
            "[Moment:pl], [Querkraft:pl], [Auflagerkraft:pl] e [Durchbiegung:il]."),
    "Ein Beispiel «{schluessel}» gibt es hier nicht.":
        "Qui non esiste [Beispiel:nessun] «{schluessel}».",
    (
        "Ein Bohrpfahl im Kies, das Grundwasser teilt eine Schicht. Sein Fuss schert örtlich ab, "
        "in der Moräne liegt K über K_0, und er wird auch gezogen und am frei drehbaren Kopf quer "
        "und mit einem Moment belastet."):
        (
            "[Bohrpfahl:Un] nella ghiaia; [Grundwasser:il] divide uno strato. La sua base cede "
            "localmente a [Schub:sg], nella morena K è superiore a K_0, ed è anche tirato, e "
            "caricato in testa, libera di ruotare, trasversalmente e con [Moment:un]."),
    (
        "Ein Bohrpfahl ⌀1200 im Ton, undrainiert an Mantel und Fuss, der Kopf eingespannt. Auf "
        "Druck geht er nicht auf."):
        (
            "[Bohrpfahl:Un] ⌀1200 nell’argilla, non drenato su fusto e base, la testa incastrata. "
            "A compressione non è soddisfatto."),
    (
        "Ein Bohrpfahl ⌀900, 12 m lang, durch eine Auffüllung, die nicht trägt, und Kies bis in "
        "die Moräne, am Kopf auch quer belastet. Erfüllt."):
        (
            "[Bohrpfahl:Un] ⌀900, lungo 12 m, attraverso un riporto non portante e ghiaia fino "
            "nella morena, caricato anche trasversalmente in testa. Soddisfatto."),
    "Ein Diagramm mit dem Modul «zeichnen»: Linie, Achsen, Gitter und Legende, ohne Download.":
        (
            "[Diagramm:Un] con il modulo «zeichnen»: linea, [Achse:pl], griglia e legenda, senza "
            "download."),
    (
        "Ein Fundament 1.5 × 1.5 m, das Grundwasser über der Sohle: unter Wasser wiegt der Boden "
        "weniger, und der Grundbruch geht nicht auf."):
        (
            "[Fundament:Un] 1.5 × 1.5 m, [Grundwasser:il] sopra [Fundamentsohle:il]: sott’acqua il"
            " terreno pesa meno, e il controllo [Grundbruch:del] non è soddisfatto."),
    (
        "Ein Fundament 2.0 × 2.5 m, 1.2 m tief in drainiertem Boden mit φ'_k = 32°, das "
        "Grundwasser tiefer als der Gleitkörper. Erfüllt."):
        (
            "[Fundament:Un] 2.0 × 2.5 m, profonda 1.2 m in terreno drenato con φ'_k = 32°, "
            "[Grundwasser:il] più in basso [Gleitkörper:del]. Soddisfatto."),
    (
        "Ein Fundament 2.0 × 2.5 m: bis zur Sohle 1.2 m Aushub – so weit belastet es den Boden "
        "wieder –, der Rest der Pressung belastet ihn zum ersten Mal. Unter dem Kies ein weicher "
        "Silt, darunter Moräne."):
        (
            "[Fundament:Un] 2.0 × 2.5 m: fino [Fundamentsohle:al] 1.2 m di scavo – fin lì ricarica"
            " il terreno –, il resto della pressione è un primo [Last:sg]. Sotto la ghiaia un limo"
            " molle, più sotto morena."),
    "Ein Gebäude, dessen Dach noch keinen Kern hat: statt zu rechnen sagt es, was fehlt.":
        (
            "[Gebäude:Un] il cui [Dach:sg] non ha ancora [Kern:nessun]: invece di calcolare, dice cosa"
            " manca."),
    (
        "Ein HEA 300 aus S460 unter einer Betonplatte 1500 × 120 mm, Beton auch zwischen den "
        "Flanschen, nach SIA 264. Im Feld plastisch und schief, an der Stütze mit gezogenem "
        "Betonstahl, dazu reiner Zug, reiner Druck und ein Druck über dem Widerstand, der nicht "
        "aufgeht. Bei Druck mit Biegung liegt x_p/h über 0.4: dort rechnet das Werkzeug den "
        "Biegewiderstand nicht, der Fall bleibt grau."):
        (
            "Un HEA 300 in S460 sotto [Platte:un] di [Beton:sg] 1500 × 120 mm, [Beton:sg] anche "
            "tra [Flansch:i], secondo SIA 264. In [Feld:sg] plastico e in [Biegung:sg] deviata, "
            "[Stütze:sul] con [Betonstahl:sg] teso, inoltre trazione pura, compressione pura e una"
            " compressione oltre [Widerstand:il], che non è soddisfatta. A compressione con "
            "[Biegung:sg] x_p/h supera 0.4: lì lo strumento non calcola [Biegewiderstand:il], il "
            "caso resta grigio."),
    (
        "Ein HEB 300 aus S355, ganz einbetoniert in 500 × 500 mm, mit vier ⌀20 in den Ecken: "
        "Knicken einachsig, zweiachsig und zentrisch, um y gehalten – und Fälle, die grau bleiben,"
        " weil die Stütze zu schlank ist, oder die ausknicken."):
        (
            "Un HEB 300 in S355, completamente rivestito di [Beton:sg] in 500 × 500 mm, con "
            "quattro ⌀20 [Ecke:nei]: [Knicken:sg] monoassiale, biassiale e centrata, trattenuta "
            "attorno a y – e casi che restano grigi perché [Stütze:il] è troppo snello, o che si "
            "instabilizzano."),
    (
        "Ein Hang 1 : 1.5 im Erdbeben, nach Fellenius, mit Verkehr auf der Krone: vier Lastfälle, "
        "ein Kreis und ein Polygon."):
        (
            "Un pendio 1 : 1.5 in caso di [Erdbeben:sg], secondo Fellenius, con traffico sulla "
            "cresta: quattro [Lastfall:pl], un cerchio e un poligono."),
    (
        "Ein Hang 1 : 2 über einer Tonschicht, das Grundwasser auf der Höhe des Fusses. Ein "
        "Gleitkreis und ein Gleitpolygon von Hand, dazu ein Suchraster: es findet einen "
        "ungünstigeren Kreis und von ihm aus ein Gleitpolygon nach Janbu tiefer im Ton."):
        (
            "Un pendio 1 : 2 sopra uno strato di argilla, [Grundwasser:il] all’altezza del piede. "
            "Un cerchio di [Gleiten:sg] e un poligono di [Gleiten:sg] a mano, più una griglia di "
            "ricerca: trova un cerchio più sfavorevole e, a partire da esso, un poligono di "
            "[Gleiten:sg] secondo Janbu più in profondità nell’argilla."),
    (
        "Ein IPE 400 aus S355 unter einer Platte 2000 × 150 mm, verbunden mit Kopfbolzendübeln: im"
        " Feld teilverdübelt, mit zu wenig Dübeln nicht erfüllt, an der Stütze voll verdübelt. "
        "Dazu der Schubfluss in zwei Schnitten – längs der Oberkante des Profils ist er die Kraft,"
        " die die Dübel je Meter tragen. Grau bleiben zwei Fälle, denen die Zahl der Dübel oder "
        "L_e fehlt, und der Nachweis als Verbundstütze: einen Träger unter einer Platte rechnet "
        "das Werkzeug nicht als Stütze."):
        (
            "Un IPE 400 in S355 sotto [Platte:un] 2000 × 150 mm, collegato con pioli con testa: "
            "[Feld:nel] con [Verdübelung:sg] parziale, non soddisfatto con troppo pochi "
            "[Dübel:pl], [Stütze:sul] con [Verdübelung:sg] completa. Inoltre [Schubfluss:il] in "
            "due [Schnitt:pl] – lungo la faccia superiore [Profil:del] è la forza che [Dübel:i] "
            "portano per metro. Restano grigi due casi a cui manca il numero [Dübel:dei] o L_e, e "
            "[Nachweis:il] come [Verbundstütze:sg]: lo strumento non calcola [Träger:un] sotto "
            "[Platte:un] come [Stütze:sg]."),
    (
        "Ein IPE 600 aus S355 nach SIA 263 in jeder Querschnittsklasse: im Feld plastisch und "
        "schief, mit einer Querkraft, die dem Steg Fläche nimmt; mit mehr Druck elastisch und am "
        "wirksamen Querschnitt. Dazu Knicken und Kippen, einmal seitlich gehalten."):
        (
            "Un IPE 600 in S355 secondo SIA 263 in ogni [Sorte:sg] di [Querschnitt:sg]: [Feld:nel]"
            " plastico e in [Biegung:sg] deviata, con [Querkraft:un] che toglie area [Steg:al]; "
            "con più compressione elastico e [Querschnitt:sul] efficace. Inoltre [Knicken:sg] e "
            "[Kippen:sg], in un caso trattenuto lateralmente."),
    (
        "Ein Kasten 800 × 600 mm mit Aussparung und Bewehrung jeder Art: Stablinien nach Teilung "
        "und nach Anzahl, eine verschmierte Fläche und ein einzelner Stab. Vier Schubwände tragen "
        "Torsion; dazu schiefe Biegung und Längszug mit dem Spannungsblock, jeder "
        "Gebrauchsnachweis bei erhöhter Anforderung und drei Spannung-Dehnung-Analysen. «Aus dem "
        "Balkensystem» nimmt die massgebenden Stellen eines Rahmens im Raum als weitere Lastfälle."
        " Im Feld geht die Biegung nicht auf: Querkraft und Torsion ziehen den Kasten längs."):
        (
            "Un cassone 800 × 600 mm con [Aussparung:un] e [Bewehrung:sg] di ogni tipo: linee di "
            "barre secondo [Teilung:il] e secondo il numero, una superficie distribuita e una "
            "singola barra. Quattro [Schubwand:pl] portano [Torsion:il]; inoltre [Biegung:sg] "
            "deviata e trazione longitudinale con [Spannungsblock:il], ogni controllo di "
            "[Gebrauchstauglichkeit:sg] a requisiti elevati e tre analisi "
            "[Spannung:sg]-[Dehnung:sg]. «[Balkensystem:Dal]» prende i punti determinanti di "
            "[Rahmen:un] spaziale come ulteriori [Lastfall:pl]. [Feld:Nel] [Biegung:il] non è "
            "soddisfatta: [Querkraft:il] e [Torsion:il] tirano il cassone in senso longitudinale."),
    (
        "Ein Mikropfahl mit Rohr, sein Widerstand aus einem statischen Versuch: ohne Schichten und"
        " darum ohne Steifigkeit, mit Abrostung und η_i über dem Regelwert."):
        (
            "[Mikropfahl:Un] con [Rohr:sg], la sua [Widerstand:sg] da una prova statica: senza "
            "strati e quindi senza [Steifigkeit:sg], con [Abrostung:sg] e η_i sopra il valore "
            "usuale."),
    (
        "Ein Mikropfahl mit Vollstab, die Mantelreibung aus dem geotechnischen Bericht, der "
        "Spitzendruck eingegeben. Schon leicht quer belastet trägt er nicht: ein gezogener Stab "
        "hält quer wenig."):
        (
            "[Mikropfahl:Un] con barra piena, [Mantelreibung:il] [Bericht:dal] geotecnica, "
            "[Spitzendruck:il] inserita. Già caricato leggermente in senso trasversale non porta: "
            "una barra tesa regge poco trasversalmente."),
    (
        "Ein Pfeiler 1.5 × 2.6 m, 150 mm, am Kopf eingespannt und am Fuss gelenkig, 15 mm neben "
        "der Mitte."):
        (
            "[Pfeiler:Un] 1.5 × 2.6 m, 150 mm, incastrato in testa e incernierato al piede, "
            "caricato a 15 mm dal centro."),
    (
        "Ein Rechteck 160 × 400 mm aus GL24h in Feuchteklasse 2 nach SIA 265: Zug, Druck und "
        "Biegung, Querkraft in beiden Richtungen mit Torsion, eine stossartige Last und der "
        "Beiwert der Höhe. Dazu Knicken und Kippen eines Stabs."):
        (
            "Un rettangolo 160 × 400 mm in GL24h in [Feuchteklasse:sg] 2 secondo SIA 265: "
            "trazione, compressione e [Biegung:sg], [Querkraft:sg] in entrambe le direzioni con "
            "[Torsion:sg], [Last:un] impulsivo e il coefficiente di altezza. Inoltre [Knicken:sg] "
            "e [Kippen:sg] di [Stab:un]."),
    (
        "Ein Rundrohr 219.1 × 8 aus S355, gefüllt mit Beton und vier ⌀16: im Rohr zählt der Beton "
        "ganz, nicht nur zu 85 %. Knicken unter Druck und Biegung."):
        (
            "[Rohr:Un] circolare 219.1 × 8 in S355, riempito di [Beton:sg] e quattro ⌀16: "
            "[Rohr:nel] [Beton:il] conta per intero, non solo all’85 %. [Knicken:Sg] a "
            "compressione e [Biegung:sg]."),
    "Ein Streifen 2 × 20 m, das Grundwasser auf der Höhe der Sohle.":
        "[Fundament:Un] nastriforme 2 × 20 m, [Grundwasser:il] all’altezza [Fundamentsohle:del].",
    (
        "Ein Träger 400 × 800 mm mit drei Spanngliedern aus Y1860: vier Litzen im Verbund, eines "
        "ohne Verbund mit eingegebener Fläche und eigenen Faktoren der Vorspannung, zwei schlaffe "
        "mit Restfestigkeit. Am Auflager trägt das um 5° geneigte Glied die Querkraft mit, das um "
        "−4° geneigte wirkt ihr entgegen. Bei der Duktilität gilt die Regel über x/d nicht, wo "
        "Spannstahl in der Zugzone liegt, unten und links. Nach rechts zieht nur Betonstahl: dort "
        "geht x/d = 0.49 über die Grenze 0.35."):
        (
            "[Träger:Un] 400 × 800 mm con tre [Spannglied:pl] in Y1860: quattro [Litze:pl] "
            "aderenti, uno senza [Verbund:sg] con area inserita e propri fattori di "
            "[Vorspannung:sg], due non precompressi con [Widerstand:sg] residua. [Auflager:Al] "
            "[Spannglied:il] inclinato di 5° contribuisce a portare [Querkraft:il], quello "
            "inclinato di −4° le si oppone. Per [Duktilität:il] la regola su x/d non vale dove "
            "[Spannstahl:il] si trova nella zona tesa, in basso e a sinistra. Verso destra tira "
            "solo [Betonstahl:il]: lì x/d = 0.49 supera il limite 0.35."),
    (
        "Ein Träger als Balkensystem in Python: rechnen, die Momentenlinie aus dem Verlauf "
        "zeichnen und gegen q·L²/8 prüfen."):
        (
            "[Träger:Un] come [Balkensystem:sg] in Python: calcolare, disegnare la linea "
            "[Moment:dei] dall’andamento e confrontarla con q·L²/8."),
    (
        "Ein Träger auf zwei Rollen: nichts hält ihn waagrecht. Statt Zahlen sagt das System, was "
        "ihm fehlt."):
        (
            "[Träger:Un] su due carrelli: niente la trattiene orizzontalmente. Invece di numeri il"
            " sistema dice cosa gli manca."),
    "Ein Ufer 1 : 3: der See wird rasch von 7 m auf 1 m abgesenkt.":
        "Una sponda 1 : 3: il lago viene abbassato rapidamente da 7 m a 1 m.",
    (
        "Ein Unterzug 300 × 600 mm, gezeichnet. Vier Schubwände auf der Bügelachse schliessen eine"
        " Zelle, so trägt er Torsion; jede Wand kreuzt einen Schenkel des Bügels. Ein Lastfall mit"
        " Biegung, Querkraft und Torsion."):
        (
            "[Balken:Un] ribassata 300 × 600 mm, disegnata. Quattro [Schubwand:pl] [Achse:sul] "
            "[Bügel:dei] chiudono una cella, così porta [Torsion:il]; ogni [Wand:sg] incrocia un "
            "braccio [Bügel:del]. [Lastfall:Un] con [Biegung:sg], [Querkraft:sg] e [Torsion:sg]."),
    "Ein schlaffer Damm 6 × 40 m auf Auffüllung, Seeton und Ton, mit Wiederbelastung.":
        "Un rilevato flessibile 6 × 40 m su riporto, argilla lacustre e argilla, con ricarico.",
    (
        "Eine Baugrube, 6 m tief, mit einer Wand und einem vorgespannten Anker, dahinter eine "
        "Last. Wand und Anker halten im Gleitkreis mit."):
        (
            "Uno scavo profondo 6 m, con [Wand:un] e [Anker:un] precompresso, dietro [Last:un]. "
            "[Wand:Il] e [Anker:il] contribuiscono a trattenere nel cerchio di [Gleiten:sg]."),
    (
        "Eine Decke auf einem Profilblech SE 350 G unter 140 mm Beton, das Endfeld einer "
        "durchlaufenden Decke: im Feld Biegung, Querkraft und Längsschub. An der Stütze trägt ohne"
        " Betonstahl nichts den Zug."):
        (
            "[Decke:Un] su [Blech:un] grecata SE 350 G sotto 140 mm di [Beton:sg], [Feld:il] di "
            "estremità di [Decke:un] continuo: in [Feld:sg] [Biegung:sg], [Querkraft:sg] e "
            "[Längsschub:sg]. [Stütze:Sul], senza [Betonstahl:sg] niente porta la trazione."),
    (
        "Eine Decke von 200 mm auf hinterschnittenen Rippen, oben ⌀10 alle 150 mm, ein Innenfeld "
        "unter zwei Einzellasten. An der Stütze trägt der Betonstahl; ein Fall mit Biegung um z "
        "zeigt, dass die Decke nur in einer Richtung trägt. Die Querkraft bleibt grau: so hohe "
        "Rippen rechnet das Werkzeug dafür noch nicht."):
        (
            "[Decke:Un] di 200 mm su [Rippe:pl] rientranti, sopra ⌀10 ogni 150 mm, [Feld:un] "
            "interna sotto due [Einzellast:pl]. [Stütze:Sul] porta [Betonstahl:il]; un caso con "
            "[Biegung:sg] attorno a z mostra che [Decke:il] porta solo in una direzione. "
            "[Querkraft:Il] resta grigia: [Rippe:pl] così alte lo strumento non le calcola ancora "
            "per questo."),
    (
        "Eine Decke von 300 mm aus C30/37 und B500B: die Bewehrung in y aussen, die in x innen, "
        "mit einer Zulage in der zweiten Lage. Drei Einwirkungen – im Feld, im Feld mit Druck und "
        "über der Stütze – und die Durchbiegung im Feld. Alles erfüllt."):
        (
            "[Decke:Un] di 300 mm in C30/37 e B500B: [Bewehrung:il] in y all’esterno, quella in x "
            "all’interno, con [Zulage:un] nel secondo strato. Tre [Einwirkung:pl] – in [Feld:sg], "
            "in [Feld:sg] con compressione e sopra [Stütze:il] – e [Durchbiegung:il] in [Feld:sg]."
            " Tutto soddisfatto."),
    (
        "Eine Eckstütze, die ohne Durchstanzbewehrung aufgeht; die Randstreifen reichen bis zum "
        "zweiten Rand."):
        (
            "[Stütze:Un] d’[Ecke:sg] che non richiede [Durchstanzbewehrung:sg]; le strisce di "
            "[Rand:sg] arrivano fino al secondo [Rand:sg]."),
    (
        "Eine Einwirkung mit viel Druck, deren Erfüllungsgrad am kürzesten Abstand zur Linie des "
        "Widerstands gemessen wird. Dazu ⌀40 in y unter der x-Bewehrung: die x-Bewehrung liegt so "
        "hoch, dass sie nicht mehr fliesst."):
        (
            "[Einwirkung:Un] con molta compressione, il cui [Erfüllungsgrad:sg] è misurato alla "
            "distanza più breve dalla linea [Widerstand:del]. Inoltre ⌀40 in y sotto "
            "[Bewehrung:il] in x: [Bewehrung:il] in x sta così in alto che non snerva più."),
    (
        "Eine Innenstütze 400 × 400 mm mit 900 kN und einer Flächenlast: ohne Durchstanzbewehrung "
        "geht es nicht, das Werkzeug schlägt Leisten vor."):
        (
            "[Stütze:Un] interno 400 × 400 mm con 900 kN e [Flächenlast:un]: senza "
            "[Durchstanzbewehrung:sg] non va, lo strumento propone listelli."),
    (
        "Eine Innenstütze mit 1000 kN: so viel, dass Leisten allein nicht reichen und es einen "
        "Stahlpilz braucht."):
        (
            "[Stütze:Un] interno con 1000 kN: tanto che i listelli da soli non bastano e serve "
            "[Stahlpilz:un]."),
    (
        "Eine Innenstütze unter einer Platte von 240 mm mit einem Stützenkopf 1200 × 1200 mm von "
        "320 mm: gerechnet an der Stütze mit der Dicke des Kopfs und an seiner Kante mit der der "
        "Platte, je mit eigenem Urteil. Ohne den Kopf bräuchte die Stütze Durchstanzbewehrung."):
        (
            "[Stütze:Un] interno sotto [Platte:un] di 240 mm con un capitello 1200 × 1200 mm di "
            "320 mm: calcolato [Stütze:al] con lo spessore del capitello e al suo [Kante:sg] con "
            "quello [Platte:del], ciascuno con il proprio giudizio. Senza il capitello [Stütze:il]"
            " avrebbe bisogno di [Durchstanzbewehrung:sg]."),
    (
        "Eine Kellerwand 2 × 2.6 m, 150 mm: die Decke liegt 45 mm neben der Mitte, und der Hang "
        "schiebt das Haus ständig in ihrer Ebene, mit hoher Anforderung an die Verformung. Der "
        "Schub am Fuss geht nicht auf, und im Gebrauch reisst sie etwas zu weit auf."):
        (
            "[Wand:Un] di cantina 2 × 2.6 m, 150 mm: [Decke:il] appoggia a 45 mm dal centro, e il "
            "pendio spinge costantemente la casa parallelamente a essa, con requisiti elevati per "
            "[Verformung:il]. [Schub:Il] al piede non è soddisfatto, e in esercizio [Riss:i] si "
            "aprono un po’ troppo."),
    (
        "Eine Platte 9 × 5.5 m auf einer Wand und drei Stützen, mit Trägern in zwei Stufen, nach "
        "der Streifenmethode mit festen 30 % in x. Eine Last von 18.6 kN/m² samt Eigengewicht; "
        "dazu m_x, m_y, die Lagerkräfte und M und V des Trägers, der auf den anderen liegt."):
        (
            "[Platte:Un] 9 × 5.5 m su [Wand:un] e tre [Stütze:pl], con [Träger:pl] su due livelli,"
            " secondo [Verfahren:il] delle strisce con un 30 % fisso in x. [Last:Un] di 18.6 kN/m²"
            " compreso [Eigengewicht:il]; inoltre m_x, m_y, [Auflagerkraft:i] e M e V [Träger:del]"
            " che poggia sulle altre."),
    (
        "Eine Platte als Streifen von 500 mm: M und N gelten je Streifen, V je Meter. Die "
        "Bewehrung in x liegt aussen, die Querkraft trägt ohne Bügel. Im Feld geht sie nicht auf, "
        "die Durchbiegung auch nicht, und unter Dauerlast fliesst der Stahl – so sieht aus, was "
        "nicht erfüllt ist."):
        (
            "[Platte:Un] come striscia di 500 mm: M e N valgono per striscia, V per metro. "
            "[Bewehrung:Il] in x sta all’esterno, [Querkraft:il] è portata senza [Bügel:pl]. In "
            "[Feld:sg] non è soddisfatta, nemmeno [Durchbiegung:il], e sotto [Last:un] permanente "
            "l’acciaio snerva – ecco come appare ciò che non è soddisfatto."),
    (
        "Eine Platte ganz in Python: Projekt, Materialien und Einwirkungen anlegen, rechnen, die "
        "Zusammenfassung drucken und jeden Erfüllungsgrad einzeln lesen."):
        (
            "[Platte:Un] interamente in Python: creare [Projekt:il], [Material:i] e "
            "[Einwirkung:i], calcolare, stampare il riepilogo e leggere ogni [Erfüllungsgrad:sg] "
            "singolarmente."),
    "Eine Platte rechnen": "Calcolare [Platte:un]",
    (
        "Eine Rundstütze ⌀450 am Rand einer Platte von 300 mm, k_e aus der Exzentrizität statt aus"
        " der Näherung."):
        (
            "[Stütze:Un] circolare ⌀450 [Rand:sul] di [Platte:un] di 300 mm, k_e [Ausmitte:dal] "
            "invece che [Näherung:dal]."),
    (
        "Eine Stütze 400 × 400 mm, einachsig gerechnet, mit charakteristischen Werten: Druck und "
        "Zug, Knicken nach unten und zur Seite mit Kriechen, eine Analyse aus vorgegebenen "
        "Randdehnungen und die Biegesteifigkeit unter Druck."):
        (
            "[Stütze:Un] 400 × 400 mm, calcolato monoassialmente, con [charakteristischer Wert:i]:"
            " compressione e trazione, [Knicken:sg] verso il basso e di lato con [Kriechen:sg], "
            "un’analisi da [Dehnung:pl] di [Rand:sg] prescritte e [Biegesteifigkeit:il] a "
            "compressione."),
    (
        "Eine Wand 6 × 2.7 m aus Kalksandstein, 175 mm, mit einer Türe und zwei Fenstern, über "
        "ihnen ein Betonsturz und ein vorfabrizierter. Die Decke liegt 20 mm ausmittig auf; Wind "
        "in der Ebene und quer, Erdbeben quer zur Wand. Sie trennt zwei Brandabschnitte mit REI "
        "60. Im Erdbeben ist die Normalkraft in zwei Pfeilern etwas zu hoch."):
        (
            "[Wand:Un] 6 × 2.7 m in mattoni silico-calcarei, 175 mm, con una porta e due finestre,"
            " sopra di esse [Sturz:un] in [Beton:sg] e uno prefabbricato. [Decke:Il] appoggia in "
            "modo eccentrico di 20 mm; [Wind:sg] parallelo e trasversale [Wand:al], [Erdbeben:sg] "
            "trasversale [Wand:al]. Separa due compartimenti antincendio con REI 60. In caso di "
            "[Erdbeben:sg] [Normalkraft:il] in due [Pfeiler:pl] è un po’ troppo alto."),
    (
        "Eine Wand zwischen zwei Querwänden: den Wind trägt sie auch über ein waagrechtes Gewölbe."
        " Als Aussenwand liegt die Decke nur auf 125 mm ihrer Dicke."):
        (
            "[Wand:Un] tra due [Wand:pl] trasversali: porta [Wind:il] anche tramite [Gewölbe:un] "
            "orizzontale. Essendo [Wand:sg] esterna, [Decke:il] vi appoggia solo su 125 mm del suo"
            " spessore."),
    (
        "Eine Wandscheibe 6 × 3 m mit einer Türe, links fest, rechts auf Rollen, oben zwei Lasten,"
        " eine schräg. «Fachwerk suchen» findet im Raster von 1 m das leichteste Fachwerk – Runde "
        "um Runde, zum Zusehen."):
        (
            "[Scheibe:Un] 6 × 3 m con una porta, fissa a sinistra, su rulli a destra, in alto due "
            "[Last:pl], uno inclinato. «Cerca [Fachwerk:sg]» trova nella griglia di 1 m "
            "[Fachwerk:il] più leggera – giro dopo giro, da guardare."),
    (
        "Eine kleine Studie: dieselbe Decke in sieben Dicken rechnen, den kleinsten Erfüllungsgrad"
        " zeichnen und sagen, ab welcher Dicke alles aufgeht."):
        (
            "Un piccolo studio: calcolare lo stesso [Decke:sg] in sette spessori, tracciare "
            "[Erfüllungsgrad:il] minimo e dire da quale spessore in poi tutto è soddisfatto."),
    (
        "Eine lange Ovalstütze 1200 × 300 mm in einer Bodenplatte von 400 mm, Stufe 3 mit Momenten"
        " von Hand und eine Aussparung neben der Ecke."):
        (
            "Un lungo [Stütze:sg] ovale 1200 × 300 mm in una platea di 400 mm, livello 3 con "
            "[Moment:pl] inseriti a mano e [Aussparung:un] vicino [Ecke:al]."),
    "Eine unendlich lange Böschung im Erdbeben, das Wasser hangparallel 1.5 m unter dem Gelände.":
        (
            "[Böschung:Un] infinitamente lunga in caso di [Erdbeben:sg], l’acqua parallela al "
            "versante 1.5 m sotto la superficie del terreno."),
    "Einzelfundament": "[Fundament:Sg] isolata",
    "Erstes Diagramm": "Primo [Diagramm:sg]",
    "Gefülltes Rohr": "[Rohr:Sg] riempito",
    "Gemischte Werte": "Valori misti",
    "Geschossdecke": "[Decke:Sg] di [Geschoss:sg]",
    "Hang im Erdbeben": "Versante in caso di [Erdbeben:sg]",
    "Hinterschnittene Blechdecke": "[Blechverbunddecke:Sg] a profilo rientrante",
    "Holzträger": "[Träger:Sg] in [Holz:sg]",
    "Im Kies": "Nella ghiaia",
    "Im Ton": "Nell’argilla",
    (
        "Je Material eigene Werte: in der Tragsicherheit der Beton charakteristisch und der Stahl "
        "mit Bemessungswerten – ein Widerstand heisst dann R –, in der Stahlspannung umgekehrt. "
        "Dazu eine Spannung-Dehnung-Analyse."):
        (
            "Valori propri per ogni [Material:sg]: [Tragsicherheit:nel] [Beton:il] con "
            "[charakteristischer Wert:pl] e l’acciaio con [Bemessungswert:pl] – [Widerstand:un] si"
            " chiama allora R –, [Spannung:nel] dell’acciaio il contrario. In più un’analisi "
            "[Spannung:sg]-[Dehnung:sg]."),
    (
        "Jede Vorlage eines Querschnitts, Stahlprofile um beide Achsen, Kennwerte von Hand, eine "
        "Platte und eine Querschnittsanalyse als Querschnitt, ein eigenes Material; Gelenke, "
        "Federn am Lager, Bettung und feste Linienlager; jede Art Last, auch projiziert."):
        (
            "Ogni [Vorlage:sg] di [Querschnitt:sg], [Profil:pl] in acciaio attorno a entrambi gli "
            "[Achse:pl], [Kennwert:pl] a mano, [Platte:un] e [Querschnittsanalyse:un] come "
            "[Querschnitt:sg], [Material:un] proprio; [Gelenk:pl], [Lager:pl] a molla, "
            "[Bettung:sg] e [Auflager:pl] lineari fissi; ogni tipo di [Last:sg], anche proiettato."),
    "Jede Wahl": "Ogni opzione",
    (
        "Jeder Nachweis der Platte auf einmal: erhöhte Anforderung an die Risse mit allen "
        "Schaltern, Bügel als Querkraftbewehrung, Knicken einer Wand, die Durchbiegung im Feld und"
        " am Kragarm, Stahlspannungen häufig und quasi-ständig, dazu vier "
        "Spannung-Dehnung-Analysen. Nicht auf gehen die Zwängung aus Normalkraft, knapp, und das "
        "spröde Versagen unter Zug: oben reicht ⌀12 dafür nicht."):
        (
            "Tutte le [Nachweis:pl] [Platte:del] insieme: requisiti elevati per le [Riss:pl] con "
            "tutti gli interruttori, [Bügel:pl] come [Querkraftbewehrung:sg], [Knicken:sg] di "
            "[Wand:un], [Durchbiegung:il] [Feld:nel] e [Kragarm:sul], [Spannung:pl] nell’acciaio "
            "frequenti e quasi permanenti, più quattro analisi [Spannung:sg]-[Dehnung:sg]. Non "
            "sono soddisfatte: [Zwängung:il] da [Normalkraft:sg], di poco, e [Bruch:il] fragile a "
            "trazione: in alto ⌀12 non basta."),
    "Kastenträger": "[Träger:Sg] a cassone",
    "Kellerwand am Hang": "[Wand:Sg] di cantina su un pendio",
    "Kern ohne Querschnitt": "[Kern:Sg] senza [Querschnitt:sg]",
    "Kolloquium 4": "Colloquio 4",
    "Kolloquium 4 nach FEM": "Colloquio 4 con FEM",
    "Kürzester Abstand": "Distanza minima",
    "Langer Streifen": "Striscia lunga",
    "Mikropfahl aus einem Versuch": "[Mikropfahl:Sg] da una prova",
    "Mikropfahl mit Vollstab": "[Mikropfahl:Sg] con barra piena",
    "Mit Stahlpilz": "Con [Stahlpilz:un]",
    "Momentenlinie": "[Diagramm:Sg] [Moment:dei]",
    "Nach SIMP": "Secondo SIMP",
    (
        "Näherungsstufe 3 mit Momenten und r_s von Hand: senkrecht zum Rand steigt r_s auf zwei "
        "Drittel der Breite des Stützstreifens."):
        (
            "Livello di [Näherung:sg] 3 con [Moment:pl] e r_s inseriti a mano: perpendicolarmente "
            "[Rand:al], r_s sale a due terzi della larghezza [Stützstreifen:del]."),
    "Rahmen": "[Rahmen:Sg]",
    "Rahmen im Raum": "[Rahmen:Sg] nello spazio",
    "Randstütze in Stufe 3": "[Stütze:Sg] di [Rand:sg] al livello 3",
    "Rasche Absenkung": "Abbassamento rapido",
    "Raumrahmen": "[Rahmen:Sg] spaziale",
    "Rechenarten": "Modalità di [Berechnung:sg]",
    "Schwingzeit von Hand": "Periodo di vibrazione a mano",
    "Spannbeton": "[Spannbeton:Sg]",
    "Spannungsblock": "[Spannungsblock:Sg]",
    "Stahlträger": "[Träger:Sg] in acciaio",
    "Starres Bauwerk": "[Bauwerk:Sg] rigida",
    "Streifen von 500 mm": "Striscia di 500 mm",
    "Stütze mit Knicken": "[Stütze:Sg] con [Knicken:sg]",
    (
        "Stützen aus Beton, Stahl und Holz mit je anderem Lager, Riegel in x und y – einer "
        "gedreht, einer mit Gelenk –, ein geneigter Kragarm und ein gebetteter Fundamentbalken. "
        "Querschnitte nach Vorlage, als Profil, von Hand, aus einer Platte und aus einer "
        "Querschnittsanalyse; Lasten in jeder Richtung, Torsion und Lasten an Knoten."):
        (
            "[Stütze:Pl] in [Beton:sg], acciaio e [Holz:sg], ciascuno con [Lager:un] diverso, "
            "traversi in x e y – uno ruotato, uno con [Gelenk:un] –, [Kragarm:un] inclinato e "
            "[Balken:un] di [Fundament:sg] su suolo elastico. [Querschnitt:Pl] da [Vorlage:sg], "
            "come [Profil:sg], a mano, da [Platte:un] e da [Querschnittsanalyse:un]; [Last:pl] in "
            "ogni direzione, [Torsion:sg] e [Last:pl] [Knoten:sui]."),
    "Stützenkopf": "Capitello",
    "Tief eingebunden": "Profondamente incastrato",
    "Turm": "Torre",
    (
        "T₁ von Hand und ohne Kern: die Kräfte je Geschoss bleiben ohne Verteilung auf Wände. In y"
        " ist T₁ länger als 4·T_C, der Grundriss ist nicht regelmässig und das Dach schwerer als "
        "das Erdgeschoss – das Verfahren gilt hier nicht."):
        (
            "T₁ a mano e senza [Kern:sg]: le forze per [Geschoss:sg] restano senza ripartizione "
            "sulle [Wand:pl]. In y T₁ è più lungo di 4·T_C, [Grundriss:il] non è regolare e il "
            "[Dach:sg] è più pesante del pianterreno – [Verfahren:il] qui non vale."),
    "Undrainiert": "Non drenato",
    (
        "Undrainierter Ton mit geneigter Sohle und geneigtem Gelände. Eine Kombination ist so "
        "schräg, dass es keinen Grundbruchwiderstand gibt – grau –, und das Gleiten geht nicht "
        "auf."):
        (
            "Argilla non drenata con [Fundamentsohle:il] inclinato e terreno inclinato. Una "
            "combinazione è così obliqua che non c’è alcuna [Widerstand:sg] [Grundbruch:al] – in "
            "grigio –, e [Gleiten:il] non è soddisfatto."),
    (
        "Undrainierter Ton, ein Fundament 1.2 × 1.2 m, 2 m tief eingebunden. Der Grundbruch geht "
        "nicht auf."):
        (
            "Argilla non drenata, [Fundament:un] 1.2 × 1.2 m, interrata a 2 m di profondità. "
            "[Grundbruch:Il] non è soddisfatta."),
    "Unendlich lang im Erdbeben": "Infinitamente lunga, in caso di [Erdbeben:sg]",
    "Unendlich lange Böschung": "[Böschung:Sg] infinitamente lunga",
    "Unterzug mit Torsion": "[Balken:Sg] ribassata con [Torsion:sg]",
    "Verbundträger": "[Träger:Sg] mista",
    "Verbundträger mit Dübeln": "[Träger:Sg] mista con [Dübel:pl]",
    (
        "Vier Geschosse auf einem Kern aus vier getrennten Wänden, gezeichnet in der "
        "Querschnittsanalyse: jede Wand zählt um ihren eigenen Schwerpunkt, und am Fuss trägt jede"
        " ihren Anteil. Grund- und Aufriss sind regelmässig – erfüllt."):
        (
            "Quattro [Geschoss:pl] su [Kern:un] di quattro [Wand:pl] separate, tracciato "
            "[Querschnittsanalyse:nel]: ogni [Wand:sg] conta attorno al proprio [Schwerpunkt:sg], "
            "e al piede ciascuna porta la sua parte. [Grundriss:Sg] e alzato sono regolari – "
            "soddisfatto."),
    (
        "Vier Stützen 300 × 300 mm, am Fuss eingespannt, und ein Kranz aus Riegeln 300 × 500 mm "
        "über 6 × 4 m. Das Eigengewicht von selbst, eine Nutzlast auf den Riegeln und Wind in y an"
        " zwei Ecken: Momente um beide Achsen, Normalkräfte, Verschiebung und Lagerkräfte."):
        (
            "Quattro [Stütze:pl] 300 × 300 mm, incastrati al piede, e un anello di traversi 300 × "
            "500 mm su 6 × 4 m. [Eigengewicht:Il] automaticamente, [Nutzlast:un] sui traversi e "
            "[Wind:il] in y a due [Ecke:pl]: [Moment:pl] attorno a entrambi gli [Achse:pl], "
            "[Normalkraft:pl], [Verschiebung:pl] e [Auflagerkraft:pl]."),
    "Wand mit Öffnungen": "[Wand:Sg] con [Öffnung:pl]",
    "Wand zwischen Querwänden": "[Wand:Sg] tra [Wand:pl] trasversali",
    "Wandscheibe mit Türe": "[Scheibe:Sg] con porta",
    "Wasser über der Sohle": "Acqua sopra [Fundamentsohle:il]",
    (
        "Wie der Beton rechnet, je Nachweis gewählt: die Tragsicherheit präzise mit der Parabel "
        "und charakteristischen Werten, die Stahlspannungen einmal mit dem Spannungsblock 0.85·x "
        "und einmal präzise, das Knicken mit eigener Wahl für Verformung und Widerstand."):
        (
            "Come si calcola [Beton:il], scelto per ogni [Nachweis:sg]: [Tragsicherheit:il] in "
            "modo preciso con la parabola e [charakteristischer Wert:pl], le [Spannung:pl] "
            "nell’acciaio prima con [Spannungsblock:il] 0.85·x e poi in modo preciso, [Knicken:il]"
            " con una scelta propria per [Verformung:il] e [Widerstand:il]."),
    "Wie dick muss die Decke sein?": "Quanto deve essere spesso [Decke:il]?",
    "Wohnhaus": "[Gebäude:Sg] residenziale",
    (
        "Zwei Platten verschiedener Dicke in einem L, von selbst in Streifen geteilt, mit einer "
        "Zone, einer eingespannten Wand, einem Rand an einer Symmetrieachse und einer Stütze mit "
        "Stützenbereich von Hand; daneben eine schiefe Platte, deren Streifen ihren Rändern "
        "folgen. Lasten auf einer ganzen Platte, gezeichnet, längs einer Linie und an einem Punkt."):
        (
            "Due [Platte:pl] di spessore diverso a L, suddivise automaticamente in strisce, con "
            "una zona, [Wand:un] incastrata, [Rand:un] su [Achse:un] di simmetria e [Stütze:un] "
            "con un’area [Stütze:del] a mano; accanto [Platte:un] obliqua, le cui strisce seguono "
            "i suoi [Rand:pl]. [Last:Pl] su un’intera [Platte:sg], tracciati, lungo una linea e in"
            " un punto."),
    (
        "Zwei Stützen von 4 m und ein Riegel von 6 m, der Riegel mit dem Querschnitt eines "
        "Unterzugs aus der Querschnittsanalyse. Links eingespannt, rechts eine Pendelstütze; "
        "Eigengewicht, Auflast und Wind, kombiniert in Tragsicherheit und Gebrauch."):
        (
            "Due [Stütze:pl] di 4 m e un traverso di 6 m, il traverso con [Querschnitt:il] di "
            "[Balken:un] ribassata [Querschnittsanalyse:dal]. A sinistra incastrato, a destra "
            "[Stütze:un] pendolare; [Eigengewicht:sg], [Auflast:sg] e [Wind:sg], combinati in "
            "[Tragsicherheit:sg] ed [Gebrauchstauglichkeit:sg]."),
    "{grund} ({namen})": "{grund} ({namen})",
    "das Material gemäss Querschnitt": "[Material:il] secondo [Querschnitt:il]",
    "{staebe} {n:ist|sind} im System kein Stab mehr.":
        "{staebe} non {n:è|sono} più [Stab:un] del sistema.",
    "{staebe} {n:nimmt|nehmen} {was}, aber {grund}":
        "{staebe} {n:prende|prendono} {was}, ma {grund}",
    "{name} und {anderes} haben dieselbe Kennung '{kennung}'.":
        "{name} e {anderes} hanno lo stesso identificativo ’{kennung}’.",
    (
        "{name} verweist mit {wert} statt mit der Kennung eines Knotens – gezeichnet wird mit dem "
        "Baukasten (polygon, stab, stablinie, …)."):
        (
            "{name} rimanda a {wert} invece che all’identificativo di [Knoten:un] – si disegna con"
            " la cassetta degli attrezzi (polygon, stab, stablinie, …)."),
    "{name}, innen": "{name}, interno",
    "{name}: den Knoten '{knoten}' gibt es nicht.": "{name}: [Knoten:il] ’{knoten}’ non esiste.",
    "Das Balkensystem «{name}» hat noch keine Kombination.":
        "[Balkensystem:Il] «{name}» non ha ancora nessuna combinazione.",
    "Das Balkensystem «{name}» rechnet nicht – warum, steht bei ihm.":
        "[Balkensystem:Il] «{name}» non si calcola – il motivo vi è indicato.",
    "Das gewählte Balkensystem gibt es nicht mehr – ein anderes wählen.":
        "[Balkensystem:Il] scelto non esiste più – sceglierne un altro.",
    "Im System hat noch kein Stab «{name}» als Querschnitt.":
        "Nel sistema [Stab:nessun] ha ancora «{name}» come [Querschnitt:sg].",
    "Noch kein Stab gewählt.": "Ancora [Stab:nessun] scelta.",
    "Stellen aus dem Balkensystem «{system}»": "Punti [Balkensystem:dal] «{system}»",
    "das Material «{name}»": "[Material:il] «{name}»",
    "die Stäbe mit dieser Querschnittsanalyse als Querschnitt":
        "[Stab:i] con questa [Querschnittsanalyse:sg] come [Querschnitt:sg]",
    "die gewählten Stäbe": "[Stab:i] scelte",
    "die {welche} «{name}» rechnet nicht ({grund}).": "{welche} «{name}» non si calcola ({grund}).",
    "{einen} des Projekts": "{einen} [Projekt:del]",
    "{welche} «{name}»": "{welche} «{name}»",
    "«{name}» bringt keines mit – das tut nur einer aus einer {quellen}.":
        (
            "«{name}» non ne porta nessuno – lo fa solo una [Querschnitt:sg] tratta da una "
            "{quellen}."),
    "R_a,k auf Zug": "R_a,k a trazione",
    "um y – stark": "attorno a y – forte",
    "um z – schwach": "attorno a z – debole",
    "Ein Querschnitt kommt aus einer «{erste}» oder einer «{zweite}», nicht aus «{art}».":
        "Una [Querschnitt:sg] proviene da una «{erste}» o da una «{zweite}», non da «{art}».",
    "ein Mass «{mass}» gibt es bei «{vorlage}» nicht. Möglich sind: {moeglich}.":
        "la quota «{mass}» non esiste per «{vorlage}». Sono possibili: {moeglich}.",
    "einen Kennwert «{kennwert}» gibt es nicht. Möglich sind: {moeglich}.":
        "la caratteristica «{kennwert}» non esiste. Sono possibili: {moeglich}.",
    (
        "Diese Datei trägt keine Datenfassung: sie ist vor dem 4. Dezember 2026 gespeichert, vor "
        "Fassung 1.0 des Werkzeugs, oder stammt nicht von ihm. So alte Dateien öffnet es nicht "
        "mehr. Fassung 1.2 öffnet sie noch: dort öffnen und speichern, dann geht sie auch hier "
        "auf."):
        (
            "Questo [Datei:sg] non porta alcuna versione dei dati: è stato salvato prima del 4 "
            "dicembre 2026, prima della versione 1.0 dello strumento, oppure non proviene da esso."
            " Lo strumento non apre più [Datei:pl] così vecchi. La versione 1.2 lo apre ancora: "
            "aprirlo e salvarlo lì, poi si apre anche qui."),
    "Lagerverdrehung": "[Verdrehung:Sg] [Auflager:del]",
    "Lagerverschiebung": "[Verschiebung:Sg] [Auflager:del]",
    (
        "Ein Eigengewicht gibt es hier nicht – ohne Material wiegt kein Stab etwas; {faelle} "
        "{n:bekommt|bekommen} keines."):
        (
            "Qui non c’è [Eigengewicht:sg] – senza [Material:sg], [Stab:nessun] ha un peso; "
            "{faelle} non ne {n:riceve|ricevono}."),
    "Wert am Anfang": "Valore all’inizio",
    "Wert am Ende": "Valore alla fine",
    "Zahl": "Numero",
    "{linie.kennung} lässt sich nur zwischen Anfang und Ende teilen.":
        "{linie.kennung} si può dividere solo tra il suo inizio e la sua fine.",
    "Balken mit q und F": "[Balken:Sg] con q e F",
    "Balkensysteme analytisch": "[Balkensystem:Pl] analitici",
    "Dreieckslast": "[Last:Sg] triangolare",
    (
        "Ein Balken auf zwei Lagern unter einer Last, die von 0 auf q steigt: das grösste Moment "
        "√3·qL²/27 bei x = √3·L/3. Die grösste Durchbiegung steht nur genähert da, bei x ≈ 0.519·L"
        " – ihre Stelle löst eine Gleichung vierten Grades."):
        (
            "[Balken:Un] su due [Auflager:pl] sotto [Last:un] che cresce da 0 a q: il [Moment:sg] "
            "massimo √3·qL²/27 in x = √3·L/3. La [Durchbiegung:sg] massima è data solo in modo "
            "approssimato, in x ≈ 0.519·L – la sua posizione risolve un’equazione di quarto grado."),
    (
        "Ein Balken der Länge L auf zwei Lagern unter der Gleichlast q: in der Mitte das Moment "
        "qL²/8 und die Verschiebung u_z = −5qL⁴/(384EI), an den Lagern je qL/2."):
        (
            "[Balken:Un] di lunghezza L su due [Auflager:pl] sotto [Last:il] uniforme q: in "
            "mezzeria [Moment:il] qL²/8 e [Verschiebung:il] u_z = −5qL⁴/(384EI), [Auflager:ai] "
            "qL/2 ciascuno."),
    (
        "Ein Balken unter q und einer Einzellast F, allgemein gerechnet: wo das grösste Moment "
        "liegt, hängt davon ab, wie F zu qL steht, und steht darum nicht da. Unter «Vereinfachen» "
        "lässt sich F = qL festlegen."):
        (
            "[Balken:Un] sotto q e [Einzellast:un] F, calcolata in termini generali: dove si trova"
            " il [Moment:sg] massimo dipende da come F sta a qL, e perciò non è indicato. In "
            "«Semplifica» si può fissare F = qL."),
    (
        "Ein Rahmen mit dehnstarrem Riegel, einer doppelt so steifen Stütze mit Gelenk, einer "
        "Wegfeder und einer Drehfeder; Gleich-, Dreiecks- und Einzellast, ein Moment, ein Lager, "
        "das sich senkt, und eine Kombination – vereinfacht in EI und q."):
        (
            "[Rahmen:Un] con un traverso assialmente rigido, [Stütze:un] di [Steifigkeit:sg] "
            "doppia con [Gelenk:un], una molla di [Verschiebung:sg] e una molla di "
            "[Verdrehung:sg]; [Last:i] uniforme, triangolare e concentrato, [Moment:un], "
            "[Auflager:un] che si abbassa, e una combinazione – semplificato in EI e q."),
    "Einfacher Balken": "[Balken:Sg] semplice",
    "Rahmen in Zeichen": "[Rahmen:Sg] in simboli",
    "Rahmen mit starrem Riegel": "[Rahmen:Sg] con traverso rigido",
    (
        "Zwei Felder der Länge L unter q: über der mittleren Stütze das Moment −qL²/8, in jedem "
        "Feld 9qL²/128, 3L/8 vom äusseren Lager; die Lagerkräfte 3qL/8, 5qL/4 und 3qL/8."):
        (
            "Due [Feld:pl] di lunghezza L sotto q: [Auflager:sul] centrale [Moment:il] −qL²/8, in "
            "ogni [Feld:sg] 9qL²/128, a 3L/8 [Auflager:dal] esterno; [Auflagerkraft:i] 3qL/8, "
            "5qL/4 e 3qL/8."),
    (
        "Zwei eingespannte Stützen der Höhe L, die sich nicht dehnen, und ein Riegel, der sich "
        "weder biegt noch dehnt (EI und EA ∞). Eine Kraft F waagrecht am Kopf: jede Stütze nimmt "
        "F/2, oben und unten mit dem Moment FL/4, und der Riegel verschiebt sich um FL³/(24EI)."):
        (
            "Due [Stütze:pl] incastrati di altezza L, che non si allungano, e un traverso che non "
            "si inflette né si allunga (EI e EA ∞). Una forza F orizzontale in testa: ogni "
            "[Stütze:sg] prende F/2, in alto e in basso con [Moment:il] FL/4, e il traverso si "
            "sposta di FL³/(24EI)."),
    "Zweifeldträger": "[Balken:Sg] a due [Feld:pl]",
    (
        "Dieselbe Wand mit «Zug nur waagrecht und senkrecht»: Zugstäbe liegen wie eine Bewehrung, "
        "hier im Raster von 0.5 m. Dann «Fachwerk suchen»."):
        (
            "La stessa [Wand:sg] con «Trazione solo orizzontale e verticale»: i [Zugband:pl] stanno "
            "come [Bewehrung:un], qui con una griglia di 0.5 m. Poi «Cerca [Fachwerk:sg]»."),
    "'{feld}' ist keine Zahl": "«{feld}» non è un numero",
    "bleibt, solange noch darauf zeigt: {verweise}.":
        "resta finché qualcosa vi rimanda ancora: {verweise}.",
    (
        "der Boden «{boden}» ist gesättigt mit γ_g = {gamma_g:g} kN/m³ nicht schwerer als das "
        "Wasser «{wasser}» mit γ_w = {gamma_w:g} kN/m³ – unter dem Grundwasser trüge er nichts."):
        (
            "[Boden:il] «{boden}», saturo con γ_g = {gamma_g:g} kN/m³, non è più pesante "
            "dell’acqua «{wasser}» con γ_w = {gamma_w:g} kN/m³ – sotto [Grundwasser:il] non "
            "porterebbe nulla."),
    "jede Kombination ist ausgeschaltet": "tutte le combinazioni sono disattivate",
    "noch keine Kombination – unter «Einwirkungen» eine anlegen":
        "ancora nessuna combinazione – crearne una in «[Einwirkung:Pl]»",
    "{wo}: der Hang wählt jetzt den Boden {boeden}, mit den bisherigen Werten.":
        "{wo}: il versante sceglie ora [Boden:il] {boeden}, con i valori precedenti.",
    (
        "{wo}: statt {werte} ist jetzt der Boden «{boden}» mit diesen Werten gewählt, unter dem "
        "Grundwasser mit γ_g = {gamma_g:g} kN/m³ wie bisher."):
        (
            "{wo}: invece di {werte} è ora scelto [Boden:il] «{boden}» con questi valori, sotto "
            "[Grundwasser:il] con γ_g = {gamma_g:g} kN/m³ come finora."),
    (
        "{wo}: {n:die Schicht|die Schichten} {schichten} und der Hang wählen jetzt {m:den "
        "Boden|die Böden} {boeden}, mit den bisherigen Werten."):
        (
            "{wo}: {n:lo strato|gli strati} {schichten} e il versante scelgono ora "
            "{m:[Boden:il]|[Boden:i]} {boeden}, con i valori precedenti."),
    (
        "{wo}: {n:die Schicht|die Schichten} {schichten} {n:wählt|wählen} jetzt {m:den Boden|die "
        "Böden} {boeden}, mit den bisherigen Werten und unter dem Grundwasser mit γ_g = γ wie "
        "bisher."):
        (
            "{wo}: {n:lo strato|gli strati} {schichten} {n:sceglie|scelgono} ora "
            "{m:[Boden:il]|[Boden:i]} {boeden}, con i valori precedenti e sotto [Grundwasser:il] "
            "con γ_g = γ come finora."),
    (
        "{wo}: {n:die Schicht|die Schichten} {schichten} {n:wählt|wählen} jetzt {m:den Boden|die "
        "Böden} {boeden}, mit den bisherigen Werten."):
        (
            "{wo}: {n:lo strato|gli strati} {schichten} {n:sceglie|scelgono} ora "
            "{m:[Boden:il]|[Boden:i]} {boeden}, con i valori precedenti."),
    "«{name}» ist {keines}": "«{name}» non è {keines}",
    "Auffüllung": "Riporto",
    "Gehängelehm": "Limo colluviale",
    "Hanglehm": "Limo di pendio",
    "Hangschutt": "Detrito di pendio",
    "Kies": "Ghiaia",
    "Kies, sandig": "Ghiaia sabbiosa",
    "Kiessand": "Sabbia e ghiaia",
    "Moräne": "Morena",
    "Sand": "Sabbia",
    "Sand, gesättigt": "Sabbia satura",
    "Sand, siltig": "Sabbia limosa",
    "Seeton": "Argilla lacustre",
    "Seeton, vorbelastet": "Argilla lacustre sovraconsolidata",
    "Silt, sandig": "Limo sabbioso",
    "Silt, tonig": "Limo argilloso",
    "Ton": "Argilla",
    "Ton, gesättigt": "Argilla satura",
    "Ton, mittelsteif": "Argilla mediamente consistente",
    "Ton, siltig": "Argilla limosa",
    "Ton, steif": "Argilla consistente",
    "Ton, weich": "Argilla molle",
    "Ufersand": "Sabbia di riva",
    "Anteil des Ruhedrucks μ": "Quota [Erddruck:del] a riposo μ",
    (
        "Der Erdwiderstand vor dem Fuss einer Stützmauer, 1.5 m tief in der Moräne: die Mauer "
        "drückt in den Boden, bis er vor ihr nach oben gleitet."):
        (
            "[Erdwiderstand:Il] davanti al piede di un muro di sostegno, a 1.5 m di profondità "
            "nella morena: il muro spinge contro [Boden:il] finché esso scivola verso l’alto "
            "davanti a esso."),
    (
        "Eine Kellerwand, 3 m hoch, von den Decken gehalten: auf sie drückt der Ruhedruck. Hinter "
        "ihr eine Auffüllung über sandigem Kies, das Grundwasser 1.8 m tief, auf dem Gelände "
        "Verkehr."):
        (
            "[Wand:Un] di cantina, alta 3 m, trattenuta [Decke:dai]: su di essa agisce "
            "[Erddruck:il] a riposo. Dietro di essa un riempimento su ghiaia sabbiosa, "
            "[Grundwasser:il] a 1.8 m di profondità, traffico sul terreno."),
    (
        "Eine Stützmauer, 5 m hoch und um 10° geneigt, hinter ihr Gelände, das um 20° ansteigt, "
        "mit Auflast, auf Hangschutt über Moräne. Der Gleitkeil knickt an der Grenze der "
        "Schichten; ein Hinweis nennt für so steiles Gelände den erhöhten aktiven Erddruck."):
        (
            "Un muro di sostegno, alto 5 m e inclinato di 10°, dietro di esso un terreno che sale "
            "di 20°, con [Auflast:sg], su detrito di versante sopra morena. Il cuneo di "
            "[Gleiten:sg] si piega al limite tra gli strati; [Hinweis:un] indica [Erddruck:il] "
            "attiva maggiorata per un terreno così ripido."),
    (
        "Eine Wand im Seeton, undrainiert: ohne Reibung, mit s_u. Oben drückte die Kohäsion den "
        "Erddruck unter null – dort gilt der kleinste Erddruck von 5 kN/m²."):
        (
            "[Wand:Un] nell’argilla lacustre, non drenata: senza attrito, con s_u. In alto "
            "[Kohäsion:il] porterebbe [Erddruck:il] sotto zero – lì vale [Erddruck:il] minima di 5"
            " kN/m²."),
    (
        "Eine glatte Wand im Kies, die nur wenig nachgibt: der erhöhte aktive Erddruck, halb "
        "zwischen aktivem Erddruck und Ruhedruck. Das Gelände fällt, das Grundwasser steht 2 m "
        "tief."):
        (
            "[Wand:Un] liscia nella ghiaia, che cede solo poco: [Erddruck:il] attiva maggiorata, a"
            " metà tra [Erddruck:il] attiva e [Erddruck:il] a riposo. Il terreno scende, "
            "[Grundwasser:il] si trova a 2 m di profondità."),
    "Erhöht aktiv": "Attiva maggiorata",
    "Geneigte Stützmauer": "Muro di sostegno inclinato",
    "Höhe der Wand H": "Altezza [Wand:del] H",
    "Kellerwand mit Wasser": "[Wand:Sg] di cantina con acqua",
    "Lastbeiwert γ_G,Q": "Coefficiente di [Last:sg] γ_G,Q",
    "Lastbeiwert γ_W": "Coefficiente di [Last:sg] γ_W",
    "Neigung der Wand α": "Inclinazione [Wand:del] α",
    "Neigung des Geländes β": "Inclinazione del terreno β",
    "Ständige Auflast q_G": "[Auflast:Sg] permanente q_G",
    "Stützmauer passiv": "Muro di sostegno, [Erdwiderstand:sg]",
    "Undrainierter Ton": "Argilla non drenata",
    "Veränderliche Auflast q_Q": "[Auflast:Sg] variabile q_Q",
    "Erdwiderstand mit Wasser": "[Erdwiderstand:Sg] con acqua",
    "Kellerwand": "[Wand:Sg] di cantina",
    "Stützmauer": "Muro di sostegno",
    "Wand ohne Schicht": "[Wand:Sg] senza strato",
    "Moment M_L": "[Moment:Sg] M_L",
    "Moment M_b": "[Moment:Sg] M_b",
    (
        "{n:Grundbruch|Grundbrüche} {namen}: neu stehen je Kombination die Momente M_b und M_L, "
        "auf 0 – aus ihnen rechnet das Werkzeug b' und L' und das Kippen. b und L gelten, wie sie "
        "dastehen, auch wo dort von Hand b' und L' stehen."):
        (
            "{n:[Grundbruch:Sg]|[Grundbruch:Pl]} {namen}: ogni combinazione ha ora [Moment:i] M_b "
            "e M_L, posti a 0 – da essi lo strumento calcola b' e L' e il ribaltamento. b e L "
            "valgono come sono, anche dove vi sono stati inseriti a mano b' e L'."),
    "Gabionen": "Gabbioni",
    "Längs ausmittig": "Eccentrica in lunghezza",
    "Stütze, ausmittig": "[Stütze:Sg], eccentrico",
    "Zu ausmittig": "Troppo eccentrica",
    "Absatz a_A": "Risega a_A",
    "Aus dem Fundament «{name}»": "[Fundament:Dal] «{name}»",
    (
        "Aus der Kombination «{kombination}» des Gebrauchs: die mittlere Pressung in der Sohle mit"
        " dem Gewicht von Fundament und Auflast, σ = {sigma:.1f} kN/m². Bis zur wirksamen "
        "Spannung, die der Boden in der Tiefe der Sohle vor dem Aushub trug, σ'_v = {sigma_v:.1f} "
        "kN/m², belastet sie ihn wieder, q_W = {q_W:.1f} kN/m²; der Rest zum ersten Mal, q_E = "
        "{q_E:.1f} kN/m². Das Grundwasser steht dabei am höchsten Spiegel, t_1 = {t1:.2f} m: das "
        "gibt die grössere Setzung. Die Schichten ab der Sohle kommen aus dem Baugrund des "
        "Fundaments."):
        (
            "Dalla combinazione di esercizio «{kombination}»: la pressione media "
            "[Fundamentsohle:sul] con il peso [Fundament:del] e [Auflast:del], σ = {sigma:.1f} "
            "kN/m². Fino alla [Spannung:sg] efficace che il terreno sopportava alla profondità "
            "[Fundamentsohle:del] prima dello scavo, σ'_v = {sigma_v:.1f} kN/m², essa lo ricarica,"
            " q_W = {q_W:.1f} kN/m²; il resto è un primo [Last:sg], q_E = {q_E:.1f} kN/m². "
            "[Grundwasser:Il] si trova al suo livello più alto, t_1 = {t1:.2f} m: ciò dà "
            "[Setzung:il] maggiore. Gli strati a partire [Fundamentsohle:dal] provengono "
            "[Baugrund:dal] inserito [Fundament:nel]."),
    "Aussenwand": "[Wand:Sg] esterna",
    "Breite der Stütze c_x": "Larghezza [Stütze:del] c_x",
    "Breite der Stütze c_y": "Larghezza [Stütze:del] c_y",
    (
        "Das Fundament ist nicht starr, K < 0.1 (Kap. 11.3): die Setzung rechnet schlaff, unter "
        "der Mitte."):
        (
            "[Fundament:Il] non è rigida, K < 0.1 (cap. 11.3): [Setzung:il] è calcolato come "
            "flessibile, sotto il centro."),
    (
        "Das Kippen prüft das Fundament selbst, nach Typ 1 mit γ_G,inf = {kipp:.2f} ({stelle}). "
        "Mit den Kombinationen hier, nach Typ 2 und mit mehr Normalkraft, läge es auf der "
        "unsicheren Seite – darum steht es hier nicht. Die Tabelle zeigt das des Fundaments."):
        (
            "È [Fundament:il] a verificare il ribaltamento, secondo il tipo 1 con γ_G,inf = "
            "{kipp:.2f} ({stelle}). Con le combinazioni di qui, secondo il tipo 2 e con più "
            "[Normalkraft:sg], sarebbe a sfavore di sicurezza – per questo qui non figura. La "
            "tabella mostra quello [Fundament:del]."),
    "Dicke der Bodenplatte h_P": "Spessore della platea h_P",
    (
        "Die Ausmitte der Last verkantet das Fundament; die Setzung rechnet mit der mittleren "
        "Pressung (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "[Ausmitte:Il] [Last:del] inclina [Fundament:il]; [Setzung:il] è calcolato con la "
            "pressione media (per impostazione, non verificato [Norm:nel])."),
    (
        "Die seitliche Auflast rechnet der Grundbruch mit dem Boden unter der Sohle, «{boden}», "
        "auch wo darüber «{darueber}» liegt (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "Per [Auflast:il] laterale, [Grundbruch:il] è calcolata con il terreno sotto "
            "[Fundamentsohle:il], «{boden}», anche dove sopra si trova «{darueber}» (per "
            "impostazione, non verificato [Norm:nel])."),
    "Durchmesser der Stütze D": "Diametro [Stütze:del] D",
    "Durchmesser in der Bodenplatte ⌀_P": "Diametro nella platea ⌀_P",
    "Durchmesser oben ⌀_o": "Diametro superiore ⌀_o",
    "Durchmesser ⌀_x": "Diametro ⌀_x",
    "Durchmesser ⌀_y": "Diametro ⌀_y",
    (
        "Ein Fundament 2.6 × 2.2 m unter einer Stütze 400 × 400 mm, 1.2 m tief im siltigen Kies "
        "über steifem Lehm, oben und unten bewehrt, die Stäbe am Rand aufgebogen. Im Wind klafft "
        "die Fuge am Rand der Sohle. Grundbruch und Setzung rechnen mit, ans Fundament gebunden. "
        "Erfüllt."):
        (
            "[Fundament:Un] 2.6 × 2.2 m sotto [Stütze:un] 400 × 400 mm, a 1.2 m di profondità in "
            "ghiaia limosa sopra limo argilloso-sabbioso consistente, armata sopra e sotto, le "
            "barre piegate verso l’alto [Rand:al]. Con [Wind:il] il giunto alla base si apre "
            "[Rand:al] [Fundamentsohle:del]. Vengono calcolati anche [Grundbruch:il] e "
            "[Setzung:il], legati [Fundament:al]. Soddisfatto."),
    (
        "Ein Streifen 1.2 m breit unter einer Aussenwand von 300 mm, die Bodenplatte nur innen, "
        "die Sohle 1.0 m tief im steifen Lehm, mit Moment und Querkraft aus der Wand. Erfüllt."):
        (
            "[Fundament:Un] continua larga 1.2 m sotto [Wand:un] esterna di 300 mm, la platea solo"
            " all’interno, [Fundamentsohle:il] a 1.0 m di profondità in limo argilloso-sabbioso "
            "consistente, con [Moment:sg] e [Querkraft:sg] [Wand:dal]. Soddisfatto."),
    "Einzelfundament mit Moment": "[Fundament:Sg] isolata con [Moment:sg]",
    "Einzelfundamente": "[Fundament:Pl] isolate",
    (
        "Gehört zum Einzelfundament «{name}»: entsteht bei jeder Rechnung neu aus ihm und lässt "
        "sich nur dort ändern."):
        (
            "Questa [Eintrag:sg] appartiene [Fundament:al] isolata «{name}»: ogni [Berechnung:sg] "
            "la ricrea a partire [Fundament:dal], e si può modificare solo lì."),
    (
        "Gehört zum Streifenfundament «{name}»: entsteht bei jeder Rechnung neu aus ihm und lässt "
        "sich nur dort ändern."):
        (
            "Questa [Eintrag:sg] appartiene [Fundament:al] continua «{name}»: ogni [Berechnung:sg]"
            " la ricrea a partire [Fundament:dal], e si può modificare solo lì."),
    "Grundbruch und Setzung": "[Grundbruch:Sg] e [Setzung:sg]",
    "Höhe am Rand h_R": "Altezza [Rand:al] h_R",
    "Höhe der Auflast h_A": "Altezza [Auflast:del] h_A",
    (
        "Je Kombination der Tragsicherheit stehen hier zwei: das Gewicht G von Fundament und "
        "Auflast einmal mit γ_G,sup = {sup:.2f}, einmal mit γ_G,inf = {inf:.2f} ({stelle}); "
        "massgebend ist die ungünstigere. An der Sohle N_Ed = N + γ_G · G, zum Moment kommt V · h,"
        " und T_Ed kommt aus V. Wie gross sie sind, steht in der Herleitung des Fundaments."):
        (
            "Per ogni combinazione di [Tragsicherheit:sg] qui ce ne sono due: il peso G "
            "[Fundament:del] e [Auflast:del] sia con γ_G,sup = {sup:.2f}, sia con γ_G,inf = "
            "{inf:.2f} ({stelle}); determinante è la più sfavorevole. [Fundamentsohle:Sul] N_Ed = "
            "N + γ_G · G, [Moment:al] si aggiunge V · h, e T_Ed deriva da V. I loro valori sono "
            "riportati [Herleitung:nel] [Fundament:del]."),
    "Kies, siltig": "Ghiaia limosa",
    "Lastbeiwert γ_G,inf": "Coefficiente di [Last:sg] γ_G,inf",
    "Lastbeiwert γ_G,inf für das Kippen": "Coefficiente di [Last:sg] γ_G,inf per il ribaltamento",
    "Lastbeiwert γ_G,sup": "Coefficiente di [Last:sg] γ_G,sup",
    "Lehm, steif": "Limo argilloso-sabbioso consistente",
    "Länge der Sohle B_x": "Lunghezza [Fundamentsohle:del] B_x",
    "Länge der Sohle B_y": "Lunghezza [Fundamentsohle:del] B_y",
    "Moment M_x": "[Moment:Sg] M_x",
    "Neigung der Seiten α": "Inclinazione dei lati α",
    "Querkraft V_x": "[Querkraft:Sg] V_x",
    "Raumlast der Auflast γ_A": "[Raumlast:Sg] [Auflast:del] γ_A",
    "Streifen unter einer Aussenwand": "[Fundament:Sg] continua sotto [Wand:un] esterna",
    "Streifenfundamente": "[Fundament:Pl] continue",
    "Stütze in der Bodenplatte": "[Stütze:Sg] nella platea",
    "Stütze mit Moment": "[Stütze:Sg] con [Moment:sg]",
    "Teilung oben s_o": "[Teilung:Sg] superiore s_o",
    "Teilung s_x": "[Teilung:Sg] s_x",
    "Teilung s_y": "[Teilung:Sg] s_y",
    "Vertiefung in der Bodenplatte": "Ispessimento nella platea",
    "Wind": "[Wind:Sg]",
    "aus Einzelfundament «{name}»": "[Fundament:dal] isolata «{name}»",
    "aus Streifenfundament «{name}»": "[Fundament:dal] continua «{name}»",
    "das Fundament hat keine eingeschaltete Kombination der Tragsicherheit":
        "[Fundament:il] non ha nessuna combinazione di [Tragsicherheit:sg] attivata",
    "das Fundament rechnet nicht – warum, steht bei ihm":
        "[Fundament:il] non si calcola – il motivo vi è indicato",
    (
        "die Schichten enden {tiefe:.2f} m unter Terrain, die Sohle liegt {t:.2f} m tief – unter "
        "«Schichten» eine Schicht anlegen oder dicker machen"):
        (
            "gli strati finiscono a {tiefe:.2f} m sotto la superficie del terreno, "
            "[Fundamentsohle:il] si trova a {t:.2f} m di profondità – in «Strati» "
            "aggiungere uno strato o renderne uno più spesso"),
    "gehört zum Einzelfundament «{name}» – dort ändern":
        "appartiene [Fundament:al] isolata «{name}» – da modificare lì",
    "gehört zum Streifenfundament «{name}» – dort ändern":
        "appartiene [Fundament:al] continua «{name}» – da modificare lì",
    "Überdeckung oben c_o": "[Betonüberdeckung:Sg] superiore c_o",
    "Überdeckung seitlich c_R": "[Betonüberdeckung:Sg] laterale c_R",
    "Überdeckung unten c_u": "[Betonüberdeckung:Sg] inferiore c_u",
    (
        "{namen}: Die Auflast h_A liegt jetzt nur ausserhalb der Aussenwand, auf der Seite ohne "
        "Platte."):
        (
            "{namen}: [Auflast:il] h_A ora sta solo all’esterno [Wand:del] esterna, sul lato senza"
            " platea."),
    (
        "{namen}: Durch den Schnitt der Bodenplatte geht jetzt, was die Pressung unter der Sohle "
        "ausserhalb von ihm trägt; Einzugsfläche und Einzugsbreite gibt es nicht mehr."):
        (
            "{namen}: attraverso [Schnitt:il] della platea passa ora ciò che porta la pressione "
            "sotto [Fundamentsohle:il] all’esterno di essa; area e [Einflussbreite:sg] non "
            "esistono più."),
    (
        "{namen}: In der Bodenplatte liegt über dem Fundament kein Boden: Die Auflast h_A zählt "
        "nicht mehr."):
        (
            "{namen}: nella platea sopra [Fundament:il] non c’è [Boden:sg]: [Auflast:il] h_A non "
            "conta più."),
    (
        "{namen}: Wie die Stäbe am Rand enden, wählt jetzt die Rechnung, so dass sie f_yd "
        "verankern. Untergrund und Expositionsklasse sind keine Wahl mehr: Die Überdeckung bleibt,"
        " wie sie steht, und die Hilfe an ihrem Feld sagt, welche die Norm verlangt."):
        (
            "{namen}: come le barre terminano [Rand:al] ora lo sceglie [Berechnung:il], in modo "
            "che ancorino f_yd. Il sottofondo e [Expositionsklasse:il] non sono più una scelta: "
            "[Betonüberdeckung:il] resta com’è, e l’aiuto accanto al suo campo dice quale richiede"
            " [Norm:il]."),
    "Breiter Streifen mit geraden Stäben": "[Fundament:Sg] continua larga con barre diritte",
    (
        "Ein Streifen 2.0 m breit unter einer Wand von 300 mm mit Moment, oben und unten bewehrt, "
        "auf siltigem Kies. Die Fuge klafft am Rand der Sohle, und die obere Bewehrung trägt das "
        "Gewicht über dem abgehobenen Teil. Erfüllt."):
        (
            "[Fundament:Un] continua larga 2.0 m sotto [Wand:un] di 300 mm con [Moment:sg], armata"
            " sopra e sotto, su ghiaia limosa. Il giunto alla base si apre [Rand:al] "
            "[Fundamentsohle:del], e [Bewehrung:il] superiore porta il peso sopra la parte "
            "sollevata. Soddisfatto."),
    (
        "Ein Streifen 3.0 m breit und nur 0.35 m dick unter einer Wand von 250 mm, auf steifem "
        "Lehm. So weit hinaus bleibt den Stäben genug gerade Länge: Sie enden gerade. Erfüllt."):
        (
            "[Fundament:Un] continua larga 3.0 m e spessa solo 0.35 m sotto [Wand:un] di 250 mm, "
            "su limo argilloso-sabbioso consistente. Così lontano verso l’esterno alle barre resta"
            " abbastanza lunghezza diritta: terminano diritte. Soddisfatto."),
    (
        "Eine runde Stütze ⌀400 in einer Bodenplatte von 0.3 m, darunter eine Vertiefung 2.2 × 2.2"
        " m, 0.7 m dick, mit senkrechten Seiten. Durch die Platte geht nur, was die Pressung unter"
        " der Sohle ausserhalb des Schnitts in der Platte trägt. Erfüllt."):
        (
            "[Stütze:Un] circolare ⌀400 in una platea di 0.3 m, sotto un ispessimento 2.2 × 2.2 m,"
            " spesso 0.7 m, con lati verticali. Attraverso la platea passa solo la parte portata "
            "dalla pressione sotto [Fundamentsohle:il] all’esterno [Nachweisschnitt:del] nella "
            "platea. Soddisfatto."),
    "Streifen mit klaffender Fuge": "[Fundament:Sg] continua con il giunto alla base aperto",
    "Vertiefung mit schrägen Seiten": "Ispessimento con lati inclinati",
    "Wand mit Moment": "[Wand:Sg] con [Moment:sg]",
    (
        "mit Δz_max = {dz:g} m gäbe es {n} Teilschichten, höchstens {grenze} sind vorgesehen – "
        "Δz_max grösser wählen oder die Schichten dünner."):
        (
            "con Δz_max = {dz:g} m ci sarebbero {n} strati parziali, al massimo ne sono previsti "
            "{grenze} – scegliere un Δz_max più grande o strati più sottili."),
    "mit diesen Eingaben bricht die Rechnung ab, ein Fehler des Programms ({art}: {text}).":
        "con questi valori tutto si interrompe, un errore del programma ({art}: {text}).",
    (
        "Ein grosses Flachdach auf 1000 m neben einem höheren Bau: An dessen Wand liegt doppelt so"
        " viel Schnee, und am Dachrand hängt er über."):
        (
            "Un grande [Flachdach:sg] a 1000 m accanto a [Gebäude:un] più alto: contro la sua "
            "[Wand:sg] si deposita il doppio [Schnee:del], che sporge anche [Dach:dal]."),
    (
        "Ein steiles Pultdach im Tiefland. Der Schneefang hält den Schnee, darum zählt die Neigung"
        " nicht; auf dem Gelände gilt der kleinste Wert von 0.9 kN/m²."):
        (
            "Un [Pultdach:sg] ripido in pianura. [Schneefang:Il] trattiene [Schnee:il], perciò la "
            "pendenza non conta; sul terreno vale il valore minimo di 0.9 kN/m²."),
    "Flachdach neben Hochbau": "[Flachdach:Sg] accanto a [Gebäude:un] più alto",
    "Halle mit Satteldach": "Capannone con [Satteldach:sg]",
    "Höhenunterschied Δh": "Differenza di altezza Δh",
    "Hütte über 2000 m": "Capanna sopra 2000 m",
    "Meereshöhe H_M": "[Meereshöhe:Sg] H_M",
    "Neigung der linken Dachseite α_1": "Pendenza del lato sinistro [Dach:del] α_1",
    "Neigung der rechten Dachseite α_2": "Pendenza del lato destro [Dach:del] α_2",
    "Neigung des Pultdachs α": "Pendenza [Pultdach:del] α",
    "Pultdach mit Schneefang": "[Pultdach:Sg] con [Schneefang:sg]",
    "Thermischer Beiwert C_T": "Coefficiente termico C_T",
    "Tiefe d": "Profondità d",
    "Dynamischer Faktor c_d": "Fattore dinamico c_d",
    "Staudruck q_p0": "[Staudruck:Sg] q_p0",
    "Turm in der Stadt": "Torre in città",
    (
        "{namen}: Die App rechnet jetzt auch die Windlast. Hier ist sie ausgeschaltet, denn die "
        "Höhe des Gebäudes stand nicht in der Datei."):
        (
            "{namen}: l’app calcola ora anche [Windlast:il]. Qui è disattivato, perché l’altezza "
            "[Gebäude:del] non era [Datei:nel]."),
    (
        "Eine Halle auf 600 m mit einem flachen und einem steilen Dach: links bleibt der Schnee "
        "ganz liegen, rechts gleitet die Hälfte ab. Dazu die Bilder, in denen der Wind eine Seite "
        "verweht. Der Wind drückt mit 195 kN auf die Längswand und hebt das Dach an."):
        (
            "Un capannone a 600 m con un lato [Dach:del] poco inclinato e uno ripido: a sinistra "
            "resta tutta [Schnee:il], a destra ne scivola via la metà. In più gli schemi in cui "
            "[Wind:il] spazza un lato. [Wind:Il] spinge con 195 kN contro [Wand:il] longitudinale "
            "e solleva [Dach:il]."),
    (
        "36 m hoch und nur 6 m tief: So schlank ist keine Form der Norm, die Beiwerte sind eine "
        "Näherung. Und der Wind kann ihn zum Schwingen bringen; beides sagt ein Hinweis."):
        (
            "Alta 36 m e profonda solo 6 m: nessuna forma [Norm:del] è così snella, i coefficienti"
            " sono [Näherung:un]. E [Wind:il] può farla vibrare; [Hinweis:un] segnala entrambe le "
            "cose."),
    "Das Gebäude «{name}» rechnet nicht – warum, steht bei ihm.":
        "[Gebäude:Il] «{name}» non si calcola – il motivo è indicato lì.",
    "Das gewählte Gebäude gibt es nicht mehr – ein anderes wählen.":
        "[Gebäude:Il] scelto non esiste più – sceglierne un altro.",
    "Noch kein Gebäude aus «Schnee und Wind» gewählt.":
        "Ancora [Gebäude:nessun] di «[Schnee:Sg] e [Wind:sg]» scelto.",
    (
        "eine Last kommt aus dem Gebäude «{sandbox.name}» der Sandbox. Es beginnt nach jedem Laden"
        " der Seite neu, und hier rechnete es dann still mit anderem – eine Kopie davon nehmen (⧉)"
        " und die wählen."):
        (
            "[Last:un] viene [Gebäude:dal] «{sandbox.name}» della sandbox. Ricomincia da capo a "
            "ogni caricamento della pagina, e qui si calcolerebbe allora in silenzio con altro – "
            "prenderne una copia (⧉) e scegliere quella."),
    "Hallenbinder": "[Rahmen:Sg] di capannone",
    "Anteil ψ im Gebrauch": "Quota ψ in esercizio",
    "Aus der Stützmauer «{name}»": "Dal muro di sostegno «{name}»",
    "Dicke der Fussplatte h_F": "Spessore della soletta di base h_F",
    "Dicke der Wand oben d_o": "Spessore [Wand:del] in alto d_o",
    "Dicke der Wand unten d_u": "Spessore [Wand:del] in basso d_u",
    (
        "Die Fussplatte ist nicht starr, K < 0.1 (Kap. 11.3): die Setzung rechnet schlaff, unter "
        "der Mitte."):
        (
            "La soletta di base non è rigida, K < 0.1 (Kap. 11.3): [Setzung:il] si calcola come flessibile, "
            "sotto il centro."),
    (
        "Eine Mauer von 4 m, die Fussplatte 3.1 m breit, hinter ihr Kies mit einer Drainage, unter"
        " ihr Moräne, auf dem Gelände Verkehr. Grundbruch, Gleiten und Setzung rechnen mit, an die"
        " Mauer gebunden. Erfüllt."):
        (
            "Un muro di 4 m, la soletta di base larga 3.1 m, dietro di esso ghiaia con un drenaggio, sotto "
            "di esso morena, sul terreno il traffico. [Grundbruch:Sg], [Gleiten:sg] e [Setzung:sg]"
            " si calcolano insieme, legati al muro. Soddisfatto."),
    "Fussplatte hinten l_H": "Soletta di base dietro l_H",
    "Fussplatte vorn l_V": "Soletta di base davanti l_V",
    (
        "Gehört zur Stützmauer «{name}»: entsteht bei jeder Rechnung neu aus ihr und lässt sich "
        "nur dort ändern."):
        (
            "Questa [Eintrag:sg] appartiene al muro di sostegno «{name}»: ogni [Berechnung:sg] la "
            "ricrea a partire dal muro, e si può modificare solo lì."),
    "Hangschutt, dicht": "Detrito di versante, denso",
    "Höhe H": "Altezza H",
    "Kies hinter der Mauer": "Ghiaia dietro il muro",
    "Lastbeiwert γ_W für das Kippen": "Coefficiente di [Last:sg] γ_W per il ribaltamento",
    "Lastbeiwert γ_W,inf": "Coefficiente di [Last:sg] γ_W,inf",
    "Mauer am Hang mit Wasser": "Muro su pendio con acqua",
    "Mauer auf Ton": "Muro su argilla",
    "Mauer ohne Schicht": "Muro senza strato",
    "Moment M_G": "[Moment:Sg] M_G",
    "Moment M_Q": "[Moment:Sg] M_Q",
    "Normalkraft N_G": "[Normalkraft:Sg] N_G",
    "Normalkraft N_Q": "[Normalkraft:Sg] N_Q",
    "Spiegel hinten t_w": "Livello dell’acqua dietro t_w",
    "Spiegel vorn t_1": "Livello dell’acqua davanti t_1",
    "Stützmauern": "Muri di sostegno",
    "Tiefe der Sohle t": "Profondità [Fundamentsohle:del] t",
    "Ton unter der Mauer": "Argilla sotto il muro",
    "Waagrechte Kraft H_G": "Forza orizzontale H_G",
    "Waagrechte Kraft H_Q": "Forza orizzontale H_Q",
    "Winkelstützmauer": "Muro a L",
    "Winkelstützmauer im Kies": "Muro a L nella ghiaia",
    "aus Stützmauer «{name}»": "dal muro di sostegno «{name}»",
    "gehört zur Stützmauer «{name}» – dort ändern":
        "appartiene al muro di sostegno «{name}» – da modificare lì",
    (
        "Das Kippen prüft die Mauer selbst, nach Typ 1 mit γ_G,inf = {kipp:.2f} ({stelle}); die "
        "Tabelle zeigt es mit."):
        (
            "Il muro controlla da sé il ribaltamento, secondo il tipo 1 con γ_G,inf = {kipp:.2f} "
            "({stelle}); la tabella lo mostra pure."),
    (
        "Eine Mauer von 2.5 m im Ruhedruck, unter ihr Ton, der gleich nach dem Bau undrainiert "
        "trägt. Ihre Fussplatte ist dünn: gegenüber dem Boden ist sie nicht starr. Erfüllt."):
        (
            "Un muro di 2.5 m con [Erddruck:sg] a riposo, sotto di esso argilla che subito dopo la"
            " costruzione porta in condizioni non drenate. La sua soletta di base è sottile: "
            "rispetto [Boden:al] non è rigida. Soddisfatto."),
    (
        "Eine Mauer von 5 m unter einem Hang, der um 10° steigt, das Grundwasser hinten höher als "
        "vorn. Die Wand wird nach oben dünner, am Kopf wirkt ein Geländer, und der Boden vor dem "
        "Fuss hilft gegen das Gleiten. Erfüllt."):
        (
            "Un muro di 5 m sotto un pendio che sale di 10°, [Grundwasser:il] più alta dietro che "
            "davanti. [Wand:Il] si assottiglia verso l’alto, in testa agisce un parapetto, e "
            "[Boden:il] davanti al piede aiuta contro [Gleiten:il]. Soddisfatto."),
    "Überdeckung der Wand c_W": "[Betonüberdeckung:Sg] [Wand:del] c_W",
    "Durchmesser längs ⌀_l": "Diametro longitudinale ⌀_l",
    "Teilung längs s_l": "[Teilung:Sg] longitudinale s_l",
    "Durchmesser Wand hinten ⌀_W,h": "Diametro [Wand:sg] dietro ⌀_W,h",
    "Teilung Wand hinten s_W,h": "[Teilung:Sg] [Wand:sg] dietro s_W,h",
    "Durchmesser Wand vorn ⌀_W,v": "Diametro [Wand:sg] davanti ⌀_W,v",
    "Teilung Wand vorn s_W,v": "[Teilung:Sg] [Wand:sg] davanti s_W,v",
    "Durchmesser Platte oben ⌀_F,o": "Diametro soletta in alto ⌀_F,o",
    "Teilung Platte oben s_F,o": "[Teilung:Sg] soletta in alto s_F,o",
    "Durchmesser Platte unten ⌀_F,u": "Diametro soletta in basso ⌀_F,u",
    "Teilung Platte unten s_F,u": "[Teilung:Sg] soletta in basso s_F,u",
    (
        "{namen}: Die App weist jetzt auch den Beton nach. Die Bewehrung stand nicht in der Datei;"
        " hier steht eine übliche, bitte anpassen."):
        (
            "{namen}: l’app esamina ora anche [Beton:il]. [Bewehrung:Il] non era [Datei:nel]; qui "
            "ce n’è una usuale, da adattare."),
    "Ausladung hinten a_H": "Sporgenza posteriore a_H",
    "Ausladung vorn a_V": "Sporgenza anteriore a_V",
    (
        "Aus der Mauer im Gebrauch: die mittlere Pressung in der Sohle, σ = {sigma:.1f} kN/m². Bis"
        " zur wirksamen Spannung, die der Boden dort vor dem Aushub trug, gerechnet ab dem Gelände"
        " vorn, σ'_v = {sigma_v:.1f} kN/m², belastet sie ihn wieder, q_W = {q_W:.1f} kN/m²; der "
        "Rest zum ersten Mal, q_E = {q_E:.1f} kN/m². Die Hinterfüllung belastet den Baugrund auch;"
        " ihre Setzung rechnet die App nicht."):
        (
            "Dal muro in esercizio: la pressione media [Fundamentsohle:nel], σ = {sigma:.1f} "
            "kN/m². Fino [Spannung:al] efficace che [Boden:il] vi portava prima dello scavo, "
            "contata dal terreno davanti, σ'_v = {sigma_v:.1f} kN/m², essa lo comprime di nuovo, "
            "q_W = {q_W:.1f} kN/m²; il resto lo comprime come primo caricamento, q_E = {q_E:.1f} "
            "kN/m². Anche il rinterro preme [Baugrund:sul]; l’app non calcola il suo [Setzung:sg]."),
    (
        "Eine Mauer von 3 m aus unbewehrtem Beton, oben 0.5 m und unten 2 m breit: ihr Gewicht "
        "hält den Boden. Statt einer Bewehrung prüft die App die Fugen in der Mauer. Erfüllt."):
        (
            "Un muro di 3 m in [Beton:sg] non armato, largo 0.5 m in alto e 2 m in basso: il suo "
            "peso trattiene [Boden:il]. Invece di una [Bewehrung:sg] l’app esamina i giunti nel "
            "muro. Soddisfatto."),
    (
        "Eine Schwergewichtsmauer von 3.5 m, deren Rückseite sich an den Boden lehnt: das "
        "verkleinert den Erddruck. Das Grundwasser drückt auch in ihre Fugen. Erfüllt."):
        (
            "Un muro a gravità di 3.5 m la cui faccia posteriore si addossa [Boden:al]: ciò riduce"
            " [Erddruck:il]. [Grundwasser:Il] preme anche nei suoi giunti. Soddisfatto."),
    "Mauer, an den Boden gelehnt": "Muro addossato [Boden:al]",
    "Schwergewichtsmauer": "Muro a gravità",
    "Schwergewichtsmauer im Kies": "Muro a gravità nella ghiaia",
    (
        "Zwei Kombinationen der Mauer: ihr Gewicht einmal mit γ_G,sup = {sup:.2f} und mit den "
        "veränderlichen lotrechten Lasten, einmal mit γ_G,inf = {inf:.2f} und ohne sie ({stelle});"
        " massgebend ist die ungünstigere. Der Erddruck trägt in beiden γ_G,Q. Die Tiefe t zählt "
        "ab dem Gelände vorn. Wie gross die Kräfte sind, steht in der Herleitung der Mauer."):
        (
            "Due combinazioni del muro: il suo peso prima con γ_G,sup = {sup:.2f} e con [Last:i] "
            "verticali variabili, poi con γ_G,inf = {inf:.2f} e senza di essi ({stelle}); è "
            "determinante la più sfavorevole. [Erddruck:Il] porta γ_G,Q in entrambe. La profondità"
            " t conta dal terreno davanti. Quanto sono grandi le forze lo dice [Herleitung:il] del"
            " muro."),
    (
        "Automatische Kombinationen: Aus diesen Lastfällen gäbe es bis zu {n}, mehr als {max} "
        "bildet das Werkzeug nicht. Lastfälle zusammenlegen oder die Kombinationen von Hand "
        "anlegen."):
        (
            "Combinazioni automatiche: questi [Lastfall:pl] ne darebbero fino a {n}, lo strumento "
            "non ne forma più di {max}. Riunire dei [Lastfall:pl] o creare le combinazioni a mano."),
    (
        "Automatische Kombinationen: {n:Beim Lastfall|Bei den Lastfällen} {namen} noch wählen, "
        "welche Einwirkung es ist – bis dahin bilden sich keine."):
        (
            "Combinazioni automatiche: per {n:[Lastfall:il]|[Lastfall:i]} {namen} scegliere ancora"
            " di quale [Einwirkung:sg] si tratta – fino ad allora non se ne formano."),
    "Bezugshöhe h₀": "Quota di riferimento h₀",
    (
        "Im Lastfall «{name}» ({soll}) liegt eine Last aus einer anderen Einwirkung ({ist}). Sie "
        "zählt mit den Beiwerten des Lastfalls."):
        (
            "[Lastfall:Il] «{name}» ({soll}) contiene un [Last:sg] di un’altra [Einwirkung:sg] "
            "({ist}). Conta con i fattori [Lastfall:del]."),
    "h₀ = {h_0:g} m": "h₀ = {h_0:g} m",
    "h₀ = {h_0:g} m aus «{name}»": "h₀ = {h_0:g} m da «{name}»",
    (
        "Ein Stahlrahmen unter dem Satteldach einer Halle, alle 5 m einer. Schnee und Wind kommen "
        "aus der App «Schnee und Wind», mal die Einflussbreite: ändert sich dort die Meereshöhe, "
        "ändern sich hier die Momente. Die Kombinationen bilden sich selbst."):
        (
            "[Rahmen:Un] in acciaio sotto [Satteldach:il] di un capannone, uno ogni 5 m. "
            "[Schnee:Il] e [Wind:il] vengono dall’app «[Schnee:Sg] e [Wind:sg]», moltiplicati per "
            "[Einflussbreite:il]: se lì cambia [Meereshöhe:il], qui cambiano [Biegemoment:i]. Le "
            "combinazioni si formano da sole."),
    "Das Balkensystem «{name}» hat noch keine Kombination der Tragsicherheit.":
        "[Balkensystem:Il] «{name}» non ha ancora una combinazione per [Tragsicherheit:il].",
    "In keiner Kombination der Tragsicherheit wirkt auf diese Stäbe eine Schnittgrösse.":
        (
            "In nessuna combinazione per [Tragsicherheit:il] agisce [Schnittgrösse:un] su queste "
            "[Stab:pl]."),
    (
        "Massgebend von {n} Stellen aus dem Balkensystem: gerechnet sind alle, hergeleitet ist nur"
        " diese."):
        (
            "Determinante tra {n} punti [Balkensystem:del]: tutti sono calcolati, solo questo è "
            "riportato per esteso."),
    (
        "{namen}: Aus dem Balkensystem kommen als Lastfälle nur noch die Kombinationen der "
        "Tragsicherheit. Häufige und quasi-ständige gehen in die Stahlspannungen, seltene in "
        "keinen Nachweis des Querschnitts. Bisher galt jede als Tragsicherheit."):
        (
            "{namen}: [Balkensystem:dal] arrivano ora come [Lastfall:pl] solo le combinazioni "
            "per [Tragsicherheit:il]. Quelle frequenti e quasi permanenti entrano nelle "
            "[Spannung:pl] dell’acciaio, quelle rare in nessuna [Nachweis:sg] [Querschnitt:del]. "
            "Finora ognuna valeva per [Tragsicherheit:il]."),
    (
        "{namen}: Eine Kombination sagt jetzt, wofür sie gilt. Die mit Beiwerten bis 1.0 stehen "
        "unter Gebrauch, selten, die übrigen unter Tragsicherheit. Die Beiwerte bleiben."):
        (
            "{namen}: una combinazione dice ora per che cosa vale. Quelle con fattori fino a 1.0 "
            "sono sotto [Gebrauchstauglichkeit:sg], raro, le altre sotto [Tragsicherheit:sg]. I "
            "fattori restano gli stessi."),
    "Abstand a_o": "Distanza a_o",
    "Abstand p_1": "Distanza p_1",
    "Abstand p_2": "Distanza p_2",
    "Bauzustand": "Fase di costruzione",
    "Dicke t": "Spessore t",
    (
        "Die Schrauben stehen nur 20 mm vom Ende des Blechs. So nah lässt die Norm sie nicht zu: "
        "der Anschluss rechnet nicht, und im Bild steht das Mass rot."):
        (
            "[Schraube:I] sono a soli 20 mm dall’estremità [Blech:del]. [Norm:Il] non li ammette "
            "così vicini: il collegamento non viene calcolato, e nell’immagine la quota è rossa."),
    (
        "Ein IPE 240 am Steg einer Stütze, mit einer Druckkraft. Das Knicken des Blechs rechnet "
        "die App nicht, ebenso wenig die Biegung im Steg der Stütze: beides bleibt grau und nennt "
        "den Grund."):
        (
            "Un IPE 240 [Steg:sul] di [Stütze:un], con [Druckkraft:un]. L’app non calcola "
            "[Knicken:il] [Blech:del], né [Biegung:il] [Steg:nel] [Stütze:del]: entrambi restano "
            "in grigio e indicano il motivo."),
    "Fahnenblech": "[Fahnenblech:Sg]",
    "Kehlnaht a": "[Kehlnaht:Sg] a",
    "Mit Wind": "Con [Wind:sg]",
    "Nebenträger am Hauptträger": "[Träger:Sg] secondaria su [Träger:sg] principale",
    (
        "Querkraft und Zug zusammen. Das Blech sitzt höher als die Mitte des Trägers, darum bringt"
        " auch der Zug ein Moment in Schrauben und Naht. Erfüllt."):
        (
            "[Querkraft:Sg] e trazione insieme. [Blech:Il] si trova più in alto della metà "
            "[Träger:del], perciò anche la trazione produce [Moment:un] nei [Schraube:pl] e "
            "[Naht:nel]. Soddisfatto."),
    "Randabstand e_1": "Distanza [Rand:dal] e_1",
    "Randabstand e_2": "Distanza [Rand:dal] e_2",
    "Randabstand e_T": "Distanza [Rand:dal] e_T",
    "Schrauben": "[Schraube:Pl]",
    "Schrauben übereinander": "[Schraube:Pl] sovrapposti",
    "Schweissgut f_uE": "Metallo d’apporto f_uE",
    "Spalt g": "Gioco g",
    "Stahl des Blechs": "Acciaio [Blech:del]",
    "Stahl des Trägers": "Acciaio [Träger:del]",
    "Stahl des tragenden Bauteils": "Acciaio [Bauteil:del] portante",
    "Träger an Stütze": "[Träger:Sg] su [Stütze:sg]",
    "Träger mit Zug": "[Träger:Sg] con trazione",
    "Träger unter Druck": "[Träger:Sg] in compressione",
    "Verbindungen|stahlbau": "Collegamenti",
    "Verbindung|stahlbau": "Collegamento",
    "Zu nah am Rand": "Troppo vicino [Rand:al]",
    "Zu schwacher Anschluss": "Collegamento troppo debole",
    (
        "Zwei Schrauben M16 4.6 an einem Blech von 6 mm sollen 120 kN tragen. Man sieht, was alles"
        " nachgibt."):
        (
            "Due [Schraube:pl] M16 4.6 in [Blech:un] di 6 mm devono portare 120 kN. Si vede tutto "
            "ciò che cede."),
    "{profil} ist kein I-Profil – dieser Anschluss braucht einen Steg zwischen zwei Flanschen":
        (
            "{profil} non è un [Profil:sg] a I – questo collegamento richiede [Steg:un] tra due "
            "[Flansch:pl]"),
    (
        "Ein IPE 300 an einer HEA 200: ein Fahnenblech 200 × 10 mm, drei Schrauben M20 8.8 und "
        "beidseits eine Kehlnaht von 7 mm, 100 kN Querkraft. Am knappsten sind die Schrauben, "
        "dicht gefolgt vom Loch im Steg des Trägers. Erfüllt."):
        (
            "Un IPE 300 su un HEA 200: [Fahnenblech:un] 200 × 10 mm, tre [Schraube:pl] M20 8.8 e "
            "su entrambi i lati [Kehlnaht:un] di 7 mm, 100 kN di [Querkraft:sg]. [Schraube:I] "
            "hanno la riserva minore, seguiti da vicino da [Aussparung:un] [Steg:nel] "
            "[Träger:del]. Soddisfatto."),
    (
        "Ein IPE 360 am Steg eines IPE 500. Der Nebenträger endet vor den Flanschen, darum ist das"
        " Blech lang; zwei Lochreihen tragen das Moment, das daraus entsteht. Erfüllt."):
        (
            "Un IPE 360 [Steg:sul] di un IPE 500. [Träger:Il] secondaria termina davanti alle "
            "[Flansch:pl], perciò [Blech:il] è lunga; due serie di [Aussparung:pl] portano "
            "[Moment:il] che ne deriva. Soddisfatto."),
    "Volle Last": "[Last:Sg] pieno",
    "Abstand a_1": "Distanza a_1",
    "Abstand a_2": "Distanza a_2",
    "Abstand a_3": "Distanza a_3",
    "Abstand u": "Distanza u",
    "Anprall": "Urto",
    "Balken am Schlitzblech": "[Balken:Sg] su [Schlitzblech:un]",
    "Balken mit Verstärkung": "[Balken:Sg] con rinforzo",
    "Balken ohne Verstärkung": "[Balken:Sg] senza rinforzo",
    (
        "Derselbe Balken mit Vollgewindeschrauben quer zur Faser. Ihr Widerstand von 20 kN kommt "
        "aus dem Datenblatt und nimmt den Querzug allein auf. Erfüllt."):
        (
            "La stessa [Balken:sg] con [Vollgewindeschraube:pl] perpendicolari alla fibratura. La "
            "loro [Widerstand:sg] di 20 kN viene dalla scheda tecnica e assorbe da sola "
            "[Querzug:il]. Soddisfatto."),
    (
        "Die Stabdübel sitzen nur im oberen Teil eines hohen Balkens. Die Querkraft reisst das "
        "Holz quer zur Faser auf, und die Norm verlangt eine Verstärkung: der Querzug bleibt grau."):
        (
            "[Stabdübel:I] si trovano solo nella parte superiore di [Balken:un] alta. "
            "[Querkraft:Il] fende [Holz:il] perpendicolarmente alla fibratura, e [Norm:il] "
            "richiede un rinforzo: [Querzug:il] resta in grigio."),
    (
        "Die vordersten Stabdübel stehen nur 50 mm vom Hirnholz. So nah lässt die Norm sie nicht "
        "zu: der Anschluss rechnet nicht, und im Bild steht das Mass rot."):
        (
            "I primi [Stabdübel:pl] distano solo 50 mm [Hirnholz:dal]. [Norm:Il] non li ammette "
            "così vicini: il collegamento non viene calcolato, e la quota appare in rosso "
            "nell’immagine."),
    "Knoten mit drei Blechen": "[Knoten:Sg] con tre [Blech:pl]",
    "Randabstand e_x": "Distanza [Rand:dal] e_x",
    "Randabstand e_z": "Distanza [Rand:dal] e_z",
    "Schlitzblech": "[Schlitzblech:Sg]",
    "Seitenholz t_1": "[Holz:Sg] laterale t_1",
    "Stabdübel": "[Stabdübel:Pl]",
    "Stabdübel hintereinander": "[Stabdübel:Pl] uno dietro l’altro",
    "Ungleiche Teilung": "Disposizione irregolare",
    (
        "Vier Stabdübel sollen 100 kN Zug tragen. Sie geben nach, und auch das Holz um sie herum "
        "reisst aus."):
        (
            "Quattro [Stabdübel:pl] devono portare 100 kN di trazione. Cedono, e anche [Holz:il] "
            "attorno a loro si strappa."),
    (
        "Vier Stabdübel übereinander tragen die Querkraft und das Moment bis zum Gelenk. Sie "
        "reichen fast über die ganze Höhe, darum reisst das Holz nicht quer zur Faser auf. "
        "Erfüllt."):
        (
            "Quattro [Stabdübel:pl] sovrapposti portano [Querkraft:il] e [Moment:il] fino "
            "[Gelenk:al]. Si estendono quasi su tutta l’altezza, perciò [Holz:il] non si fende "
            "perpendicolarmente alla fibratura. Soddisfatto."),
    "Vollgewindeschrauben, Datenblatt des Herstellers":
        "[Vollgewindeschraube:Pl], scheda tecnica del produttore",
    "Widerstand R_90": "[Widerstand:Sg] R_90",
    "Zu nah am Hirnholz": "Troppo vicino [Hirnholz:al]",
    "Zu wenige Stabdübel": "Troppo pochi [Stabdübel:pl]",
    "Zugfestigkeit f_uk": "[Zugfestigkeit:Sg] f_uk",
    "Zugstab am Schlitzblech": "[Stab:Sg] tesa su [Schlitzblech:un]",
    (
        "Zwei Bleche, die zu nah beieinander liegen: für ein so dünnes Holz dazwischen gibt die "
        "Norm keine Formel, und die Stabdübel bleiben grau."):
        (
            "Due [Blech:pl] troppo vicine tra loro: per un [Holz:sg] così sottile in mezzo "
            "[Norm:il] non dà alcuna formula, e [Stabdübel:i] restano in grigio."),
    "die Kombination «{name}» hat ein Moment von {M:g} kNm – diese Verbindung trägt keines":
        "la combinazione «{name}» ha [Moment:un] di {M:g} kNm – questo collegamento non ne porta",
    (
        "Drei Bleche und zwanzig Stabdübel ⌀16 in feuchtem Holz, mit Zug, Querkraft und Moment. Im"
        " Anprall drückt der Stab: das Knicken der Bleche rechnet die App nicht, es bleibt grau."):
        (
            "Tre [Blech:pl] e 20 [Stabdübel:pl] ⌀16 [Holz:nel] umido, con trazione, [Querkraft:sg]"
            " e [Moment:sg]. Nell’urto [Stab:il] è compressa: l’app non calcola [Knicken:il] "
            "[Blech:dei], che resta in grigio."),
    (
        "Ein Stab 160 × 240 mm aus Brettschichtholz GL24h an einem Blech von 8 mm im Schlitz, mit "
        "zwölf Stabdübeln ⌀12, 110 kN Zug. Am knappsten sind die Stabdübel. Erfüllt."):
        (
            "[Stab:Un] di 160 × 240 mm in [Holz:sg] lamellare GL24h su [Blech:un] di 8 mm "
            "nell’intaglio, con dodici [Stabdübel:pl] ⌀12, 110 kN di trazione. [Stabdübel:I] sono "
            "i più critici. Soddisfatto."),
    "Reihen übereinander": "[Stabdübel:Pl] sovrapposti",
    "Schlitz s": "Intaglio s",
    "Breite b_p": "Larghezza b_p",
    (
        "Der Wind hebt die Stütze an. Das halten nur Anker im Beton, und die rechnet die App "
        "nicht: der Nachweis bleibt grau und nennt den Grund."):
        (
            "[Wind:Il] solleva [Stütze:il]. Lo tengono solo [Ankerschraube:pl] [Beton:nel], e l’app non li "
            "calcola: [Nachweis:il] resta grigia e indica il motivo."),
    (
        "Die Platte ist so breit wie die Stütze: für die Naht ringsum bleibt kein Platz. Der Fuss "
        "rechnet nicht, und im Bild steht das Mass rot."):
        (
            "[Fussplatte:Il] è larga quanto [Stütze:il]: non resta posto per [Naht:il] "
            "tutt’attorno. Il piede non viene calcolato, e nell’immagine la quota appare in rosso."),
    (
        "Ein Stück HEB 100 unter der Fussplatte hält die Querkraft. Es gibt sie tiefer ab, als sie"
        " ankommt: der Druck muss das Moment daraus aufnehmen. Mit wenig Druck geht das nicht "
        "mehr, es bräuchte Anker, und der Nachweis bleibt grau."):
        (
            "Un pezzo di HEB 100 sotto [Fussplatte:il] tiene [Querkraft:il]. La trasmette più in "
            "basso di dove arriva: la compressione deve assorbire [Moment:il] che ne risulta. Con "
            "poca compressione non basta più, servirebbero [Ankerschraube:pl], e [Nachweis:il] resta "
            "grigia."),
    (
        "Eine HEA 240, eben gesägt, steht auf ihrer Platte auf: die Naht hält nur noch quer. Der "
        "Wind drückt längs der Flansche, und der Sockel ist kaum breiter als die Platte. Erfüllt; "
        "die Mörtelfuge ist dicker als empfohlen."):
        (
            "Un HEA 240, tagliato a squadra, poggia sulla sua [Fussplatte:sg]: [Naht:il] tiene "
            "solo trasversalmente. [Wind:Il] spinge lungo [Flansch:i], e lo zoccolo è appena più "
            "largo [Fussplatte:del]. Soddisfatto; il giunto di [Mörtel:sg] è più spesso di quanto "
            "raccomandato."),
    (
        "Eine Platte von 12 mm biegt sich neben der Stütze weg und drückt nur auf einer kleinen "
        "Fläche. Auch Naht und Reibung reichen nicht."):
        (
            "Una [Fussplatte:sg] di 12 mm si piega via accanto [Stütze:al] e preme solo su una "
            "piccola area. Anche [Naht:il] e l’attrito non bastano."),
    (
        "Eine Stütze HEB 200 auf einer Fussplatte 300 × 300 × 25 mm und 30 mm Mörtel, 1100 kN "
        "Druck und 40 kN Querkraft. Die Reibung hält die Querkraft, und am knappsten ist der Druck"
        " unter der Platte. Erfüllt."):
        (
            "[Stütze:Un] HEB 200 su [Fussplatte:un] di 300 × 300 × 25 mm e 30 mm di [Mörtel:sg], "
            "1100 kN di compressione e 40 kN di [Querkraft:sg]. L’attrito tiene [Querkraft:il], e "
            "il margine minore è quello della compressione sotto [Fussplatte:il]. Soddisfatto."),
    "Kehlnaht a_K": "[Kehlnaht:Sg] a_K",
    "Länge h_p": "Lunghezza h_p",
    "Länge l_K": "Lunghezza l_K",
    "Mörtelfestigkeit f_ck,m": "[Druckfestigkeit:Sg] [Mörtel:del] f_ck,m",
    "Mörtelfuge t_m": "Giunto di [Mörtel:sg] t_m",
    "Reibbeiwert μ": "Coefficiente d’attrito μ",
    "Stahl der Stütze": "Acciaio [Stütze:del]",
    "Stützenfuss": "[Stützenfuss:Sg]",
    "Stützenfuss mit Knagge": "[Stützenfuss:Sg] con [Knagge:sg]",
    "Stützenfuss mit Zug": "[Stützenfuss:Sg] in trazione",
    "Stützenfuss über Kontakt": "[Stützenfuss:Sg] per contatto",
    "Wenig Druck": "Poca compressione",
    "Wind hebt ab": "Sollevamento da [Wind:sg]",
    "Zu dünne Fussplatte": "[Fussplatte:Sg] troppo sottile",
    "Zu kleine Fussplatte": "[Fussplatte:Sg] troppo piccola",
    "Aus dem Balkensystem": "[Balkensystem:Dal]",
    (
        "Massgebend von {n} Kombinationen aus dem Balkensystem: gerechnet sind alle, hergeleitet "
        "ist nur diese."):
        (
            "Determinante tra {n} combinazioni [Balkensystem:dal]: sono calcolate tutte, solo "
            "questa è sviluppata."),
    "Stahlrahmen": "[Rahmen:Sg] in acciaio",
    "Träger im Stahlrahmen": "[Träger:Sg] in un [Rahmen:sg] in acciaio",
    (
        "V und N kommen von beiden Enden des Trägers im Balkensystem «Stahlrahmen», je "
        "Kombination, die sich dort selbst bildet. Eine neue Last im Rahmen rechnet den Anschluss "
        "neu. Am knappsten sind die Schrauben. Erfüllt."):
        (
            "V e N vengono dalle due estremità [Träger:del] [Balkensystem:nel] «[Rahmen:Sg] in "
            "acciaio», per ogni combinazione che lì si forma da sola. Un nuovo [Last:sg] "
            "[Rahmen:sul] ricalcola il collegamento. Le più sollecitate sono [Schraube:i]. "
            "Soddisfatto."),
    (
        "die Kräfte kommen aus dem Balkensystem «{sandbox.name}» der Sandbox. Es beginnt nach "
        "jedem Laden der Seite neu, und hier rechnete es dann still mit anderem – eine Kopie davon"
        " nehmen (⧉) und die wählen."):
        (
            "le forze vengono [Balkensystem:dal] «{sandbox.name}» della sandbox. Ricomincia da "
            "capo a ogni caricamento della pagina, e qui si calcolerebbe allora in silenzio con "
            "altro – prenderne una copia (⧉) e scegliere quella."),
    (
        "in «{kombination}» wirkt {groesse} = {wert} {einheit} ({ende}) – diese Verbindung nimmt "
        "das nicht auf. Im Balkensystem dort ein Gelenk setzen oder eine andere Verbindung wählen"):
        (
            "in «{kombination}» agisce {groesse} = {wert} {einheit} ({ende}) – questo collegamento"
            " non lo porta. Inserire lì [Gelenk:un] [Balkensystem:nel] o scegliere un altro "
            "collegamento"),
    "{stab} ist im Balkensystem ein {dort}, hier ist {hier} gewählt.":
        "{stab} è {dort} [Balkensystem:nel]; qui è scelto {hier}.",
    "Noch kein Stabende gewählt.": "Non è ancora scelta alcuna estremità [Stab:dei].",
    "Abstand g": "Distanza g",
    "Breite b_K": "Larghezza b_K",
    "Breite b_s": "Larghezza b_s",
    "Dicke t_s": "Spessore t_s",
    (
        "Ein Winkel L 80 × 80 × 8 mit drei Schrauben M20 8.8 an einem Knotenblech von 10 mm, unter"
        " 45° zur Naht, 130 kN Zug. Die Schrauben sitzen neben der Schwerachse des Winkels und "
        "tragen das Moment daraus; am knappsten sind die Schrauben. Erfüllt."):
        (
            "[Winkelprofil:Un] L 80 × 80 × 8 con tre [Schraube:pl] M20 8.8 su [Knotenblech:un] di "
            "10 mm, a 45° [Naht:dal], 130 kN di trazione. [Schraube:I] sono accanto "
            "[Schwerachse:al] [Winkelprofil:del] e portano [Moment:il] che ne risulta; i "
            "più critici sono [Schraube:i]. Soddisfatto."),
    "Flachstahl am Knotenblech": "Piatto su [Knotenblech:un]",
    "Schrauben hintereinander": "[Schraube:Pl] in fila",
    "Stab an Knotenblech": "[Stab:Sg] su [Knotenblech:un]",
    "Stab stösst an die Naht": "[Stab:Sg] che urta [Naht:il]",
    "Stahl des Stabs": "Acciaio [Stab:del]",
    "Verband am Knotenblech": "Controvento su [Knotenblech:un]",
    "Versatz e_N": "Scostamento e_N",
    "Winkel unter Druck": "[Winkelprofil:Sg] in compressione",
    "Wurzelmass w": "Distanza di truschino w",
    "Zu wenige Schrauben": "Troppo pochi [Schraube:pl]",
    "Zwei Winkel am Knotenblech": "Due [Winkelprofil:pl] su [Knotenblech:un]",
    "die Kombination «{name}» hat eine Querkraft von {V:g} kN – diese Verbindung trägt keine":
        (
            "la combinazione «{name}» ha [Querkraft:un] di {V:g} kN – questo collegamento non ne "
            "porta"),
    "Randabstand e_K": "Distanza [Rand:dal] e_K",
    "Winkel α": "Inclinazione α",
    (
        "Zwei L 100 × 100 × 10 beidseits eines Blechs von 15 mm, mit vier Schrauben M24, die "
        "zweimal abscheren, 450 kN Zug. Die Naht sitzt neben der Systemlinie und bekommt daraus "
        "ein Moment. Erfüllt."):
        (
            "Due L 100 × 100 × 10 su entrambi i lati di [Blech:un] di 15 mm, con quattro "
            "[Schraube:pl] M24 e due superfici di [Schub:sg], 450 kN di trazione. [Naht:Il] è "
            "accanto [Systemlinie:al] e ne riceve [Moment:un]. Soddisfatto."),
    (
        "Zwei Schrauben M16 4.6 sollen 150 kN Zug aus einem Winkel übertragen. Das volle Blech "
        "und die Naht halten, die Schrauben und ihre Löcher nicht."):
        (
            "Due [Schraube:pl] M16 4.6 devono trasmettere 150 kN di trazione da [Winkelprofil:un]."
            " [Blech:Il] piena e [Naht:il] reggono, [Schraube:i] e i loro [Aussparung:pl] no."),
    (
        "Der Winkel endet 20 mm vor der Naht. Weil sie schräg läuft, stösst seine Ecke schon an "
        "sie: der Anschluss rechnet nicht und sagt, wie gross der Abstand sein muss."):
        (
            "[Winkelprofil:Il] termina 20 mm prima [Naht:del]. Poiché questa è inclinata, il suo "
            "[Ecke:sg] la tocca già: il collegamento non si calcola e dice quanto deve essere la "
            "distanza."),
    (
        "Ein dicker Flachstahl an einem dicken Blech, mit dünnen Schrauben M12. Erfüllt, aber die "
        "Schrauben klemmen mehr als fünfmal ihren Durchmesser, und ein Hinweis sagt es."):
        (
            "Un piatto spesso su una [Blech:sg] spessa, con [Schraube:pl] sottili M12. "
            "Soddisfatto, ma [Schraube:i] serrano più del quintuplo del loro diametro, e l’app lo "
            "dice."),
    "Abstand w": "Distanza w",
    (
        "Ein IPE 300 an einer HEA 200, mit einer Platte von 10 mm und 2 × 3 Schrauben M20 8.8, V ="
        " 150 kN. Die Platte ist nur am Steg geschweisst: am knappsten ist der Steg neben der "
        "Naht. Erfüllt."):
        (
            "Un IPE 300 su un HEA 200, con [Stirnplatte:un] di 10 mm e 2 × 3 [Schraube:pl] M20 "
            "8.8, V = 150 kN. [Stirnplatte:Il] è saldata solo [Steg:al]: la parte più critica è "
            "[Steg:il] accanto [Naht:al]. Soddisfatto."),
    "Eine Platte von 5 mm mit vier Schrauben M12 4.6 für V = 160 kN: kein Nachweis ist erfüllt.":
        (
            "[Stirnplatte:Un] di 5 mm con quattro [Schraube:pl] M12 4.6 per V = 160 kN: "
            "[Nachweis:nessun] è soddisfatta."),
    "Kein Platz für die Muttern": "Nessuno spazio per i dadi",
    "Kurze Stirnplatte": "[Stirnplatte:Sg] corta",
    "Stirnplatte am Hauptträger": "[Stirnplatte:Sg] [Träger:sul] principale",
    "Stirnplatte mit Zug": "[Stirnplatte:Sg] in trazione",
    "Träger mit Stirnplatte": "[Träger:Sg] con [Stirnplatte:sg]",
    "Zu dünne Stirnplatte": "[Stirnplatte:Sg] troppo sottile",
    (
        "Die Spalten stehen nur 70 mm auseinander, neben dem Steg der Stütze und seiner "
        "Ausrundung: der Anschluss rechnet nicht und sagt, wie weit es sein muss."):
        (
            "Le colonne di [Schraube:pl] distano solo 70 mm, accanto [Steg:al] [Stütze:del] e al "
            "suo raccordo: il collegamento non si calcola e dice quanto devono distare."),
    (
        "Ein Träger am Flansch einer HEB 260, einmal mit 30 kN Druck, einmal mit 30 kN Zug. Druck "
        "geht durch Kontakt. Zug biegt die Platte, und die Norm gibt dafür keine Formel: dieser "
        "Nachweis bleibt grau, die übrigen sind erfüllt."):
        (
            "[Träger:Un] [Flansch:sul] di un HEB 260, in un caso con 30 kN di compressione, "
            "nell’altro con 30 kN di trazione. La compressione passa per contatto. La trazione "
            "inflette [Stirnplatte:il], e [Norm:il] non dà una formula: questa [Nachweis:sg] resta"
            " grigia, le altre sono soddisfatte."),
    (
        "Ein IPE 300 am Steg eines IPE 500, die Platte über der Mitte, mit Wind auch 25 kN Druck. "
        "Druck biegt den Steg quer, und die Norm gibt dafür keine Formel: das bleibt grau. Die "
        "Platte ist dick und biegt sich wenig; ein Hinweis sagt es."):
        (
            "Un IPE 300 [Steg:sul] di un IPE 500, [Stirnplatte:il] sopra la metà, con [Wind:il] "
            "anche 25 kN di compressione. La compressione inflette [Steg:il] trasversalmente, e "
            "[Norm:il] non dà una formula: resta grigio. [Stirnplatte:Il] è spessa e si inflette "
            "poco; l’app lo dice."),
    "Ausklinkung zu kurz": "[Ausklinkung:Sg] troppo corta",
    "Beidseits ausgeklinkt": "[Ausklinkung:Sg] su entrambi i lati",
    (
        "Ein IPE 300 am Steg eines IPE 360, beide oben bündig: sein oberer Flansch ist über 75 mm "
        "weggeschnitten. Am Ende der Ausklinkung tragen der Steg und der untere Flansch die "
        "Querkraft und ihr Moment. Erfüllt."):
        (
            "Un IPE 300 [Steg:sul] di un IPE 360, entrambi a filo in alto: la sua [Flansch:sg] "
            "superiore è tagliata per 75 mm. Alla fine [Ausklinkung:del], [Steg:il] e [Flansch:il]"
            " inferiore portano [Querkraft:il] e il suo [Moment:sg]. Soddisfatto."),
    "Länge l_A": "Lunghezza l_A",
    "Oben ausgeklinkt": "[Ausklinkung:Sg] in alto",
    (
        "Sie endet nach 50 mm, noch zwischen den Flanschen des Hauptträgers: der Anschluss rechnet"
        " nicht und sagt, wie lang sie sein muss."):
        (
            "Finisce dopo 50 mm, ancora tra [Flansch:i] [Träger:del] principale: il collegamento "
            "non si calcola e dice quanto deve essere lunga."),
    "Tiefe h_o": "Profondità h_o",
    "Tiefe h_u": "Profondità h_u",
    (
        "Zwei gleich hohe Träger, IPE 300, mit einer Stirnplatte: oben und unten ist ausgeklinkt, "
        "und am Ende bleibt nur der Steg. Erfüllt."):
        (
            "Due [Träger:pl] della stessa altezza, IPE 300, con [Stirnplatte:un]: [Ausklinkung:sg]"
            " in alto e in basso, e alla fine resta solo [Steg:il]. Soddisfatto."),
    (
        "Am tragenden Bauteil sitzen die Schrauben 35 mm neben dem Rücken der Winkel: die Muttern "
        "lägen auf der Ausrundung. Der Anschluss rechnet nicht und nennt das kleinste Mass."):
        (
            "[Bauteil:Sul] portante [Schraube:i] stanno a 35 mm dal dorso [Winkelprofil:dei]: i "
            "dadi poggerebbero sul raccordo. Il collegamento non si calcola e indica la misura "
            "minima."),
    (
        "Derselbe Träger, IPE 300, an zwei Winkeln L 100 x 100 x 10 mit je drei Schrauben M20 8.8 "
        "in jedem Schenkel, unter 150 kN. Vom Rücken der Winkel zu den Schrauben sind es 55 mm: am"
        " knappsten ist die Lochleibung im Steg des Trägers. Erfüllt."):
        (
            "[Träger:Il] è la stessa, IPE 300, su due [Winkelprofil:pl] L 100 x 100 x 10 con tre "
            "[Schraube:pl] M20 8.8 in ogni lato, sotto 150 kN. Dal dorso [Winkelprofil:dei] "
            "[Schraube:ai] ci sono 55 mm: il più scarso è [Lochleibung:il] [Steg:nel] "
            "[Träger:del]. Soddisfatto."),
    (
        "Ein IPE 300, oben ausgeklinkt, an zwei Winkeln am Steg eines IPE 360. Unter Querkraft "
        "geht er auf. Mit Wind kommt Zug dazu: er biegt die Winkel auf, und dafür gibt die Norm "
        "keine Formel – der Nachweis bleibt offen."):
        (
            "Un IPE 300, scantonato in alto, su due [Winkelprofil:pl] [Steg:sul] di un IPE 360. "
            "Sotto [Querkraft:sg] tutto è soddisfatto. Con [Wind:il] si aggiunge una trazione: "
            "apre [Winkelprofil:i], e [Norm:il] non dà una formula – [Nachweis:il] resta aperta."),
    (
        "Ein einzelner Winkel L 90 x 90 x 8 mit zwei Schrauben M16 je Schenkel soll 150 kN tragen."
        " Nichts geht auf."):
        (
            "Un solo [Winkelprofil:sg] L 90 x 90 x 8 con due [Schraube:pl] M16 per lato deve "
            "portare 150 kN. Nulla è soddisfatto."),
    "Muttern auf der Ausrundung": "Dadi sul raccordo",
    "Nebenträger an zwei Winkeln": "[Träger:Sg] secondaria su due [Winkelprofil:pl]",
    "Träger an zwei Winkeln": "[Träger:Sg] su due [Winkelprofil:pl]",
    "Winkelanschluss": "Collegamento con [Winkelprofil:pl]",
    "Wurzelmass w_1": "Distanza di truschino w_1",
    "Wurzelmass w_2": "Distanza di truschino w_2",
    "Zu schwacher Winkel": "[Winkelprofil:Sg] troppo debole",
    "Balken mit Bolzen im Freien": "[Balken:Sg] con [Schraube:pl], all’aperto",
    "Balken zwischen zwei Blechen": "[Balken:Sg] tra due [Blech:pl]",
    "Bleche aussen": "[Blech:Pl] esterne",
    "Bolzen": "[Schraube:Pl]",
    "Bolzen hintereinander": "[Schraube:Pl] in fila",
    "Drei Bolzen übereinander tragen die Querkraft und das Moment bis zum Gelenk. Erfüllt.":
        (
            "Tre [Schraube:pl] sovrapposti portano [Querkraft:il] e [Moment:il] fino [Gelenk:al]. "
            "Soddisfatto."),
    (
        "Feuchtes Holz, und die Bolzen sitzen nur im oberen Teil des Balkens. Das Holz trägt "
        "weniger, und gegen den Querzug braucht es eine Verstärkung. Erfüllt."):
        (
            "[Holz:Sg] umido, e [Schraube:i] si trovano solo nella parte superiore [Balken:del]. "
            "[Holz:Il] porta meno, e contro [Querzug:il] serve un rinforzo. Soddisfatto."),
    (
        "Vier starke Bolzen M20 8.8 in einem Holz von nur 80 mm. Die Bolzen halten, aber das Holz "
        "um sie herum reisst aus."):
        (
            "Quattro [Schraube:pl] robusti M20 8.8 in [Holz:un] di soli 80 mm. [Schraube:I] "
            "tengono, ma [Holz:il] attorno si strappa."),
    "Zu schmales Holz": "[Holz:Sg] troppo stretto",
    "Zugstab zwischen zwei Blechen": "[Stab:Sg] tesa tra due [Blech:pl]",
    (
        "Ein Stab aus Brettschichtholz, 120 × 200 mm, zwischen zwei Blechen von 8 mm, mit sechs "
        "Bolzen M16 4.6. Am knappsten sind die Bolzen: drei hintereinander tragen je weniger als "
        "einer allein. Erfüllt."):
        (
            "[Stab:Un] in [Holz:sg] lamellare, 120 × 200 mm, tra due [Blech:pl] di 8 mm, con sei "
            "[Schraube:pl] M16 4.6. I più critici sono [Schraube:i]: tre in fila portano ciascuno "
            "meno di uno solo. Soddisfatto."),
    "Dicke t_L": "Spessore t_L",
    (
        "Die Bolzen sitzen nur im unteren Teil des Balkens. Die Querkraft reisst Stab und Laschen "
        "quer zur Faser auf: beide brauchen eine Verstärkung. Erfüllt."):
        (
            "[Schraube:I] si trovano solo nella parte inferiore [Balken:del]. [Querkraft:Il] fende"
            " [Stab:sg] e [Lasche:pl] perpendicolarmente alla fibratura: entrambi hanno bisogno di"
            " un rinforzo. Soddisfatto."),
    (
        "Drei Bolzen übereinander und zwei hintereinander tragen Querkraft und Moment über den "
        "Stoss. Stab und Laschen sind aus verschiedenem Holz. Erfüllt."):
        (
            "Tre [Schraube:pl] sovrapposti e due in fila trasmettono [Querkraft:sg] e [Moment:sg] "
            "attraverso la giunzione. [Stab:Sg] e [Lasche:pl] sono di [Holz:pl] diversi. "
            "Soddisfatto."),
    (
        "Ein Stab, 120 × 200 mm, in der Länge gestossen: zwei Laschen von 80 mm und je Seite sechs"
        " Bolzen M16. Die Kraft biegt die Laschen quer, darum sind sie dicker als der halbe Stab. "
        "Erfüllt."):
        (
            "[Stab:Un], 120 × 200 mm, giuntata in lunghezza: due [Lasche:pl] da 80 mm e sei "
            "[Schraube:pl] M16 per lato. La forza inflette [Lasche:i] lateralmente, perciò sono "
            "più spessi della metà [Stab:del]. Soddisfatto."),
    "Gestossener Balken": "[Balken:Sg] giuntata",
    (
        "Laschen von nur 30 mm. Die Bolzen halten, aber sie ziehen an der Innenseite der Laschen "
        "und biegen sie: das Holz hält das nicht."):
        (
            "[Lasche:Pl] di soli 30 mm. [Schraube:I] tengono, ma tirano sulla faccia interna "
            "[Lasche:dei] e li inflettono: [Holz:il] non resiste."),
    "Laschenstoss": "Giunzione con [Lasche:pl]",
    "Stoss mit Verstärkung": "Giunzione con rinforzo",
    "Zu dünne Laschen": "[Lasche:Pl] troppo sottili",
    "Zugstab mit Laschen": "[Stab:Sg] tesa con [Lasche:pl]",
    "Breite b_2": "Larghezza b_2",
    (
        "Die Bolzen sitzen in der Mitte eines 400 mm hohen Riegels, der Stab zieht quer zu seiner "
        "Faser. Ohne Verstärkung gibt die Norm keinen Widerstand: der Nachweis bleibt grau."):
        (
            "I [Schraube:pl] si trovano al centro di [Balken:un] alta 400 mm, [Stab:il] tira "
            "perpendicolarmente alla sua fibratura. Senza rinforzo [Norm:il] non dà alcuna "
            "[Widerstand:sg]: [Nachweis:il] resta grigia."),
    (
        "Ein einzelner Bolzen M16 als Gelenk. Er sitzt in der Mitte der Stütze und reisst sie quer"
        " zur Faser auf, darum braucht sie eine Verstärkung. Erfüllt."):
        (
            "Un solo [Schraube:sg] M16 come [Gelenk:sg]. Si trova al centro [Stütze:del] e lo "
            "fende perpendicolarmente alla fibratura, perciò serve un rinforzo. Soddisfatto."),
    "Gekreuzte Hölzer": "[Holz:Pl] incrociati",
    "Höhe h_2": "Altezza h_2",
    "Stab am hohen Riegel": "[Stab:Sg] su [Balken:un] alta",
    "Winkel γ": "Inclinazione γ",
    "Zange an der Stütze": "Coppia [Stütze:sul]",
    "Zange mit einem Bolzen": "Coppia con un solo [Schraube:sg]",
    (
        "Zwei Hölzer, je 60 × 200 mm, fassen eine Stütze, 120 × 200 mm. Vier Bolzen M12 gehen "
        "durch alle drei. Im Holz der Stütze drücken sie quer zur Faser: dort hält es weniger. "
        "Erfüllt."):
        (
            "Due [Holz:pl], di 60 × 200 mm ciascuno, abbracciano [Stütze:un], 120 × 200 mm. "
            "Quattro [Schraube:pl] M12 attraversano tutti e tre. Nel [Holz:sg] [Stütze:del] "
            "premono perpendicolarmente alla fibratura: lì resiste meno. Soddisfatto."),
    "Zweites Holz": "Secondo [Holz:sg]",
    (
        "Eine Strebe unter 45° liegt neben dem Träger und drückt mit 25 kN. Es gibt nur eine "
        "Scherfuge, und die Kraft greift neben der Achse an. Erfüllt."):
        (
            "[Druckstrebe:Un] a 45° sta accanto [Balken:al] e spinge con 25 kN. C’è una sola "
            "superficie di [Schub:sg], e la forza agisce accanto [Achse:al]. Soddisfatto."),
    "Strebe am Träger": "[Druckstrebe:Sg] [Balken:sul]",
    "Abstand l_1": "Distanza l_1",
    "Abstand l_2": "Distanza l_2",
    "Abstand s": "Distanza s",
    "Auflagerlänge l": "Lunghezza d’appoggio l",
    "Breite b_S": "Larghezza b_S",
    "Schwelle, die sich eindrücken darf": "[Schwelle:Sg] che può schiacciarsi",
    "Stütze am Ende der Schwelle": "[Stütze:Sg] all’estremità [Schwelle:del]",
    "Stütze auf Schwelle": "[Stütze:Sg] su [Schwelle:sg]",
    "Stütze auf der Schwelle": "[Stütze:Sg] [Schwelle:sul]",
    "Tiefe h": "Profondità h",
    "Tiefe Δh": "Profondità Δh",
    "Träger auf dem Unterzug": "[Träger:Sg] [Balken:sul] ribassata",
    "Träger auf einer Stütze": "[Träger:Sg] su [Stütze:un]",
    "Trägerauflager": "[Auflager:Sg] [Träger:del]",
    "Verstärkte Ausklinkung": "[Ausklinkung:Sg] rinforzata",
    "Vorholz v_l": "Sporgenza v_l",
    "Vorholz v_r": "Sporgenza v_r",
    "Zu tiefe Ausklinkung": "[Ausklinkung:Sg] troppo profonda",
    "die Kombination «{name}» hat eine Normalkraft von {N:g} kN – diese Verbindung trägt keine":
        (
            "la combinazione «{name}» ha [Normalkraft:un] di {N:g} kN – questo collegamento non ne"
            " porta"),
    "Überstand ü": "Sporgenza ü",
    "Doppelter Versatz": "Doppio [Versatz:sg]",
    "Höhe d": "Altezza d",
    "Strebe im Versatz": "[Druckstrebe:Sg] con [Versatz:sg]",
    "Tiefe t_2": "Profondità t_2",
    "Tiefe t_v": "Profondità t_v",
    "Versatz": "[Versatz:Sg]",
    "Vorholz a_v": "Sporgenza a_v",
    "Winkel β": "Inclinazione β",
    "Zu kurzes Vorholz": "Sporgenza troppo corta",
    "Zu tiefer Versatz": "[Versatz:Sg] troppo profondo",
    "Abstand e_A": "Distanza e_A",
    "Anker je Seite": "[Ankerschraube:Pl] per lato",
    "Ankerbolzen, Datenblatt des Herstellers": "[Ankerschraube:Sg], scheda tecnica del produttore",
    "Durchmesser ⌀_A": "Diametro ⌀_A",
    "Eingespannte Stütze": "[Stütze:Sg] incastrato",
    "Eingespannter Stützenfuss": "[Stützenfuss:Sg] incastrato",
    "Einspannung mit Ankerschrauben": "[Einspannung:Sg] con [Ankerschraube:pl]",
    "Einspannung mit Knagge": "[Einspannung:Sg] con [Knagge:sg]",
    "Kein Platz für die Anker": "Nessun posto per [Ankerschraube:i]",
    "Lichter Abstand s_A": "Distanza libera s_A",
    "Länge l_v": "Lunghezza l_v",
    "Widerstand N_Rd,A": "[Widerstand:Sg] N_Rd,A",
    "Zu dünne Platte und zu kurze Anker":
        "[Fussplatte:Sg] troppo sottile e [Ankerschraube:pl] troppo corti",
    "Abstand p_A": "Distanza p_A",
    "Beton über der Fuge": "[Beton:Sg] sopra il giunto",
    "Betonierfuge": "[Betonierfuge:Sg]",
    "Bewehrungsanschluss": "Collegamento con [Anschlussbewehrung:sg]",
    "Durchmesser ⌀": "Diametro ⌀",
    "Fuge ohne Stäbe": "Giunto senza barre",
    "Kein Platz für die Stäbe": "Nessuno spazio per le barre",
    "Länge l_o": "Lunghezza l_o",
    "Länge l_u": "Lunghezza l_u",
    "Mit Erddruck": "Con [Erddruck:il]",
    "Raue Betonierfuge": "[Betonierfuge:Sg] ruvido",
    "Streifen b": "Striscia b",
    "Teilung s": "[Teilung:Sg] s",
    "Wand auf Fundament": "[Wand:Sg] su [Fundament:sg]",
    "Wand mit Erddruck": "[Wand:Sg] con [Erddruck:sg]",
    "Zu kurze Anschlussstäbe": "[Anschlussbewehrung:Sg] troppo corta",
    "Abstand s_A": "Distanza s_A",
    "Dünne Platte unter der Holzstütze": "[Fussplatte:Sg] sottile sotto [Stütze:il] in [Holz:sg]",
    "Holzstütze auf Beton": "[Stütze:Sg] in [Holz:sg] su [Beton:sg]",
    "Holzstütze durch Reibung": "[Stütze:Sg] in [Holz:sg] per attrito",
    "Schwelle auf Beton": "[Schwelle:Sg] su [Beton:sg]",
    "Schwelle durch Reibung": "[Schwelle:Sg] per attrito",
    "Streifen l": "Striscia l",
    "Widerstand V_R": "[Widerstand:Sg] V_R",
    "Widerstand Z_R": "[Widerstand:Sg] Z_R",
    "Zu kleine Platte unter der Holzstütze":
        "[Fussplatte:Sg] troppo piccola sotto [Stütze:il] in [Holz:sg]",
    "angenommen, für das Beispiel": "ipotizzato, per l’esempio",
    "Schwelle mit Ankern": "[Schwelle:Sg] con [Verankerung:pl]",
    "Breite b_R": "Larghezza b_R",
    "Dicke t_R": "Spessore t_R",
    "Dicke t_S": "Spessore t_S",
    "Druckspannung η_S": "[Spannung:Sg] di compressione η_S",
    "Hoher Träger ohne Rippen": "[Träger:Sg] alta senza [Steife:pl]",
    "Kehlnaht a_R": "[Kehlnaht:Sg] a_R",
    "Kehlnaht a_S": "[Kehlnaht:Sg] a_S",
    "Kehlnaht a_f": "[Kehlnaht:Sg] a_f",
    "Kehlnaht a_w": "[Kehlnaht:Sg] a_w",
    "Nur Normalkraft": "Solo [Normalkraft:sg]",
    "Rahmenknoten": "[Rahmenknoten:Sg]",
    "Träger biegesteif an Stütze": "[Träger:Sg] collegata rigidamente [Stütze:al]",
    "Zu breite Rippen": "[Steife:Pl] troppo larghi",
    "Zu viel Zug": "Troppa trazione",
    "Zwei Stegbleche": "Due [Stegblech:pl]",
    "Überstand c_o": "Sporgenza c_o",
    "Rahmenecke mit Rippen": "[Ecke:Sg] [Rahmen:del] con [Steife:pl]",
    "Abstand p_z": "Distanza p_z",
    "Breite b_I": "Larghezza b_I",
    "Breite b_L": "Larghezza b_L",
    "Dicke t_I": "Spessore t_I",
    "Fuge g": "Spazio g",
    "Schrauben am Flansch hintereinander": "[Schraube:Pl] in fila [Flansch:sul]",
    "Schrauben am Steg hintereinander": "[Schraube:Pl] in fila [Steg:sul]",
    "Schrauben am Steg übereinander": "[Schraube:Pl] [Steg:sul], sovrapposti",
    "Trägerstoss": "[Trägerstoss:Sg]",
    "Trägerstoss, Laschen aussen und innen": "[Trägerstoss:Sg], [Lasche:pl] esterni e interni",
    "Trägerstoss, nur die Flansche tragen M": "[Trägerstoss:Sg], solo [Flansch:i] portano M",
    "Trägerstoss, zu hohe Laschen": "[Trägerstoss:Sg], [Lasche:pl] troppo alti",
    "Träger mit Laschen gestossen": "[Träger:Sg] giuntata con [Lasche:pl]",
    "Stützenstoss": "[Stützenstoss:Sg]",
    "Stütze mit Kontakt gestossen": "[Stütze:Sg] giuntato per contatto",
    "Stützenstoss, Druck durch die Laschen":
        "[Stützenstoss:Sg], compressione attraverso [Lasche:i]",
    "Stützenstoss mit viel Druck": "[Stützenstoss:Sg] con forte compressione",
    "Schrauben nebeneinander|holz": "Viti affiancate",
    "Schrauben übereinander|holz": "Viti sovrapposte",
    "Vollgewindeschrauben": "[Vollgewindeschraube:Pl]",
    "Abstand a_y": "Distanza a_y",
    "Abstand a_z": "Distanza a_z",
    "Abstand c": "Distanza c",
    "Abstand o": "Distanza o",
    "Gewinde l_1": "Filettatura l_1",
    "Gewinde l_2": "Filettatura l_2",
    "Mindestabstand a_e": "Distanza minima a_e",
    "Mindestabstand a_x": "Distanza minima a_x",
    "Knickwiderstand R_k": "[Widerstand:Sg] [Knicken:al] R_k",
    "Zugwiderstand R_t": "[Widerstand:Sg] a trazione R_t",
    "Gewinde zu nah am Hirnholz": "Filettatura troppo vicina [Hirnholz:al]",
    "Kurze Schrauben im hohen Träger": "Viti corte in [Träger:un] alta",
    "Nebenträger mit schrägen Schrauben": "[Träger:Sg] secondaria con viti inclinate",
    "Schrauben nur auf Zug": "Viti solo a trazione",
    "Verstärkter hoher Träger": "[Träger:Sg] alta rinforzata",
    "Schräge Schrauben nach Norm": "Viti inclinate secondo [Norm:il]",
    "Balken mit Lochblechen": "[Balken:Sg] con [Blech:pl] forate",
    "Eiche ohne Vorbohrung": "Quercia senza preforatura",
    "Eiche, vorgebohrt": "Quercia, preforata",
    "Kurze Nägel": "Chiodi corti",
    "Lochbleche": "[Blech:Pl] forate",
    "Länge l": "Lunghezza l",
    "Nägel": "Chiodi",
    "Nägel hintereinander": "Chiodi uno dietro l’altro",
    "Zugstab mit Lochblechen": "[Stab:Sg] tesa con [Blech:pl] forate",
    "Loch d_0": "[Aussparung:Sg] d_0",
    "Lochraster": "Passo [Aussparung:dei]",
    "Genagelte Laschen": "[Lasche:Pl] chiodati",
    "Zugstab mit genagelten Laschen": "[Stab:Sg] tesa con [Lasche:pl] chiodati",
    "Genagelter Balkenstoss": "Giunzione chiodata di una [Balken:sg]",
    "Eiche mit Rillennägeln": "Quercia con chiodi scanalati",
    "Dünne Laschen": "[Lasche:Pl] sottili",
    "Laschen zu dünn für die Nägel": "[Lasche:Pl] troppo sottili per i chiodi",
    "Abstand z_o": "Distanza z_o",
    "Abstand z_u": "Distanza z_u",
    "Balkenschuh": "[Balkenschuh:Sg]",
    "Höhe h_S": "Altezza h_S",
    "Mit Druck": "Con compressione",
    "Nebenträger im Balkenschuh": "[Träger:Sg] secondaria in [Balkenschuh:un]",
    "Nebenträger zu tief": "[Träger:Sg] secondaria troppo bassa",
    "Niedriger Schuh": "Scarpa bassa",
    "Niedriger Schuh, verstärkt": "Scarpa bassa, rinforzata",
    "Schuh ohne Datenblatt": "Scarpa senza scheda tecnica",
    "Widerstand längs": "[Widerstand:Sg] in lungo",
    "Widerstand nach oben": "[Widerstand:Sg] verso l’alto",
    "Widerstand nach unten": "[Widerstand:Sg] verso il basso",
    "Schuh mit Wind": "Scarpa con [Wind:sg]",
    "Winkelverbinder": "[Winkelverbinder:Pl]",
    "Balken auf Eiche": "[Balken:Sg] su quercia",
    "Balken mit zwei Winkeln": "[Balken:Sg] con due [Winkelverbinder:pl]",
    "Ein einzelner Winkel": "Un solo [Winkelverbinder:sg]",
    "Winkel ohne Halt längs": "[Winkelverbinder:Pl] senza tenuta in lungo",
    "Zu lange Nägel": "Chiodi troppo lunghi",
    "Lagerplatte über der Wand": "[Lagerplatte:Sg] oltre [Wand:il]",
    "Länge l_p": "Lunghezza l_p",
    "Schwerer Träger auf der Wand": "[Träger:Sg] pesante [Wand:sul]",
    "Träger auf Beton": "[Träger:Sg] su [Beton:sg]",
    "Träger auf der Wand": "[Träger:Sg] [Wand:sul]",
    "Kleine Lagerplatte am Rand": "Piccola [Lagerplatte:sg] [Rand:al]",
    "Randabstand a_R": "Distanza [Rand:dal] a_R",
    "Abstand der Last a_c": "Distanza [Last:del] a_c",
    "Auskragung l_K": "Sporgenza l_K",
    "Breite b_P": "Larghezza b_P",
    "Dicke der Stütze h_S": "Spessore [Stütze:del] h_S",
    "Hohe Konsole, gerade Stäbe": "[Konsole:Sg] alta, barre diritte",
    "Höhe vorn h_v": "Altezza davanti h_v",
    "Konsole an der Stütze": "[Konsole:Sg] sul [Stütze:sg]",
    "Last vor der Konsole": "[Last:Sg] davanti [Konsole:al]",
    "Länge in der Stütze l_S": "Lunghezza nel [Stütze:sg] l_S",
    "Länge l_P": "Lunghezza l_P",
    "Zu niedrige Konsole": "[Konsole:Sg] troppo bassa",
    "Zu schwache Konsole": "[Konsole:Sg] troppo debole",
    "Nur Wind": "Solo [Wind:sg]",
    "Abstand des Lagers a_c": "Distanza [Lager:del] a_c",
    "Anzahl Bügel": "Numero di [Bügel:pl]",
    "Anzahl Stäbe unten": "Numero di barre in basso",
    "Ausgeklinkter Träger": "[Träger:Sg] con estremità a dente",
    "Ausgeklinktes Auflager": "Estremità a dente",
    "Durchmesser ⌀_h": "Diametro ⌀_h",
    "Durchmesser ⌀_u": "Diametro ⌀_u",
    "Erster Bügel e_1": "Prima [Bügel:sg] e_1",
    "Hoher Träger, gerade Stäbe": "[Träger:Sg] alta, barre diritte",
    "Höhe der Nase h": "Altezza del dente h",
    "Höhe des Trägers h_T": "Altezza [Träger:del] h_T",
    "Länge der Nase l_N": "Lunghezza del dente l_N",
    "Länge im Träger l_S": "Lunghezza [Träger:nel] l_S",
    "Zu lange Nase": "Dente troppo lungo",
    "Zu schwache Nase": "Dente troppo debole",
    "Zugband endet in den Bügeln": "[Zugband:Sg] che finisce nelle [Bügel:pl]",
    "Abstand der Bügel s_h": "Distanza delle [Bügel:pl] s_h",
    "Abstand der Querkraft e": "Distanza [Querkraft:del] e",
    "Ankerplatte": "[Ankerplatte:Sg]",
    "Ankerplatte in der Stütze": "[Ankerplatte:Sg] [Stütze:nel]",
    "Blechdicke t_B": "Spessore [Blech:del] t_B",
    "Bolzen durch die Wand": "Pioli attraverso [Wand:il]",
    "Bolzen nebeneinander n": "Pioli affiancati n",
    "Dicke der Platte t_P": "Spessore [Ankerplatte:del] t_P",
    "Dicke des Betons d_W": "Spessore [Beton:del] d_W",
    "Grosse Ankerplatte": "Grande [Ankerplatte:sg]",
    "Höhe der Platte h_P": "Altezza [Ankerplatte:del] h_P",
    "Höhe des Blechs h_B": "Altezza [Blech:del] h_B",
    "Kopf ⌀ d_K": "Testa ⌀ d_K",
    "Köpfe am Rand": "Teste vicine [Rand:al]",
    "Kopfhöhe k": "Altezza della testa k",
    "Länge h": "Lunghezza h",
    "Nebeneinander g": "Affiancati g",
    "Nur Zug": "Solo trazione",
    "Rand oben c_o": "[Rand:Sg] in alto c_o",
    "Rand seitlich c_s": "[Rand:Sg] laterale c_s",
    "Rand unten c_u": "[Rand:Sg] in basso c_u",
    "Schaft ⌀ d": "Gambo ⌀ d",
    "Streckgrenze f_y,B": "[Fliessgrenze:Sg] f_y,B",
    "Träger an der Wand": "[Träger:Sg] alla [Wand:sg]",
    "Übereinander p": "Sovrapposti p",
    "Viel Zug": "Molta trazione",
    "Zugfestigkeit f_u,B": "[Zugfestigkeit:Sg] f_u,B",
    "Zu weit vor der Platte": "Troppo lontano [Ankerplatte:dal]",
    "Durchmesser ⌀_r": "Diametro ⌀_r",
    "Durchmesser ⌀_v": "Diametro ⌀_v",
    "Höhe der Stütze h": "Altezza [Stütze:del] h",
    "Köcher": "[Köcher:Sg]",
    "Köcher mit rauen Flächen": "[Köcher:Sg] con facce scabre",
    "Nur Druck": "Solo compressione",
    "Ringe oben n_o": "Anelli in alto n_o",
    "Ringe unten n_u": "Anelli in basso n_u",
    "Senkrechte Stäbe n_v": "Barre verticali n_v",
    "Stütze im Köcher": "[Stütze:Sg] [Köcher:nel]",
    "Verguss t_m": "Sigillatura t_m",
    "Wanddicke d_w": "Spessore [Wand:del] d_w",
    "Wind ohne Last": "[Wind:Sg] senza [Last:sg]",
    "Zu dünne Wände": "[Wand:Pl] troppo sottili",
    "Zu knapper Köcher": "[Köcher:Sg] troppo scarso",
    "Festigkeit des Vergusses f_ck,m": "[Druckfestigkeit:Sg] della sigillatura f_ck,m",
    "Anschluss": "Attacco",
    "Höhe z": "Altezza z",
    "Kreuzung mit fünf Anschlüssen": "Incrocio con cinque attacchi",
    "Noch ohne Verbindung": "Ancora senza collegamento",
    "Querträger, vorn und hinten": "[Träger:Sg] trasversale, davanti e dietro",
    "Riegel am Stützenkopf": "Traverso in testa [Stütze:al]",
    "Riegel, beidseits": "Traverso, da entrambi i lati",
    "Stahlknoten": "[Knoten:Sg] in acciaio",
    "Strebe unter dem Riegel": "Diagonale sotto il traverso",
    "Stütze mit zwei Trägern": "[Stütze:Sg] con due [Träger:pl]",
    "Stützenkopf mit Strebe": "Testa di [Stütze:un] con diagonale",
    "Zu dünne Stütze": "[Stütze:Sg] troppo sottile",
    "Zugstab am Stützenkopf": "[Stab:Sg] tesa in testa [Stütze:al]",
    "Zwei am selben Ort": "Due nello stesso punto",
    (
        "am Knoten sitzt die Verbindung «{sandbox.name}» der Sandbox. Sie beginnt nach jedem Laden"
        " der Seite neu, und hier rechnete es dann still mit anderem – eine Kopie davon nehmen (⧉)"
        " und die wählen."):
        (
            "[Knoten:al] si trova il collegamento «{sandbox.name}» della sandbox. Ricomincia da "
            "capo a ogni caricamento della pagina, e qui si calcolerebbe allora in silenzio con "
            "altro – prenderne una copia (⧉) e scegliere quella."),
    "bei Anschluss {n} ist noch keine Verbindung gewählt":
        "per l’attacco {n} non è ancora scelto alcun collegamento",
    (
        "die Stütze endet am Knoten, über ihm wirkt nichts – die Kombination «{name}» ausschalten "
        "oder entfernen: gerechnet werden die der Anschlüsse"):
        (
            "[Stütze:il] termina [Knoten:al], sopra non agisce nulla – disattivare o eliminare la "
            "combinazione «{name}»: valgono quelle degli attacchi"),
    "die Verbindung von Anschluss {n} fehlt – eine andere wählen":
        "il collegamento dell’attacco {n} manca – sceglierne un altro",
    (
        "die Verbindung «{name}» hat keine Kombination «{kombination}» – am Knoten wirken alle mit"
        " demselben Namen zusammen"):
        (
            "il collegamento «{name}» non ha la combinazione «{kombination}» – [Knoten:al] "
            "agiscono insieme tutte quelle con lo stesso nome"),
    "die Verbindung «{name}» rechnet nicht – warum, steht bei ihr":
        "il collegamento «{name}» non si calcola – il motivo è indicato lì",
    "noch kein Anschluss": "ancora nessun attacco",
    "{name} ({seite})": "{name} ({seite})",
    "«{name}» hat noch {n} {n:Kombination|Kombinationen}, die der Knoten nicht rechnet: {namen}.":
        (
            "«{name}» ha ancora {n} {n:combinazione|combinazioni} che [Knoten:il] non calcola: "
            "{namen}."),
    "«{name}» rechnet mit einem anderen Stahl der Stütze als der Knoten – denselben wählen":
        (
            "«{name}» presuppone per [Stütze:il] un acciaio diverso da quello [Knoten:del] – "
            "scegliere lo stesso"),
    "«{name}» rechnet mit einer Stütze {dort}, der Knoten mit einer {hier} – dieselbe wählen":
        "«{name}» presuppone [Stütze:un] {dort}, [Knoten:il] uno {hier} – scegliere lo stesso",
    (
        "die Verbindung «{name}» nimmt «{kombination}» von mehreren Stabenden – für den Knoten "
        "braucht sie genau eines"):
        (
            "il collegamento «{name}» prende «{kombination}» da più estremità – per [Knoten:il] ne"
            " serve esattamente una"),
    "Flaches Rohr am Knotenblech": "[Rohr:Sg] piatto su [Knotenblech:un]",
    "Länge l_S": "Lunghezza l_S",
    "Rohr an Knotenblech": "[Rohr:Sg] su [Knotenblech:un]",
    "Rohr unter Druck": "[Rohr:Sg] in compressione",
    "Rohr zu nah an der Naht": "[Rohr:Sg] troppo vicino [Naht:al]",
    "Rundrohr am Knotenblech": "[Rohr:Sg] tondo su [Knotenblech:un]",
    "Schlitz s_R": "Intaglio s_R",
    "Strebe aus einem Rohr": "Diagonale in [Rohr:sg]",
    "Zu kurze Nähte am Rohr": "[Naht:Pl] troppo corte [Rohr:sul]",
    "{profil} ist kein Rohr": "{profil} non è [Rohr:un]",
    "Rundrohr mit kürzeren Nähten": "[Rohr:Sg] tondo con [Naht:pl] più corte",
    (
        "«{name}» sitzt an keiner Stütze aus Stahl – an einen Knoten geht ein Fahnenblech, eine "
        "kurze Stirnplatte, ein Winkelanschluss, ein Stab oder Rohr an Knotenblech oder ein "
        "Rahmenknoten"):
        (
            "«{name}» non si trova su [Stütze:un] in acciaio – [Knoten:un] accetta "
            "[Fahnenblech:un], una [Stirnplatte:sg] corta, squadrette, [Stab:un] o [Rohr:un] su "
            "[Knotenblech:sg] o [Rahmenknoten:un]"),
    (
        "Ein L 120 × 80 × 10, der kürzere Schenkel am Blech, 80 kN Druck. Er liegt nur auf einer "
        "Seite und biegt das Blech quer: ob es knickt, rechnet die App dann nicht."):
        (
            "Un L 120 × 80 × 10, il lato più corto contro [Blech:il], 80 kN di compressione. Sta "
            "su un solo lato e inflette [Blech:il] fuori dalla sua giacitura: l’app allora non "
            "calcola se si instabilizza."),
    "Andere Stütze als am Knoten": "[Stütze:Sg] diverso da quello [Knoten:del]",
    "Blech in der Fussplatte": "[Blech:Sg] [Fussplatte:nel]",
    "Fuss mit Strebe": "Piede con diagonale",
    "Fuss mit zwei Streben": "Piede con due diagonali",
    "Fuss unter einem leeren Knoten": "Piede sotto [Knoten:un] vuoto",
    "Gelenkiger Fuss mit Streben": "Piede articolato con diagonali",
    "Knoten ohne Anschluss": "[Knoten:Sg] senza attacco",
    "Strebe des Verbands": "Diagonale del controvento",
    "Strebe links am Fuss": "Diagonale a sinistra del piede",
    "Strebe rechts am Fuss": "Diagonale a destra del piede",
    "Stütze über dem Fuss": "[Stütze:Sg] sopra il piede",
    "Zwei Streben über dem Fuss": "Due diagonali sopra il piede",
    (
        "in «{kombination}» bleibt am Fuss ein Moment von {wert} kNm – das nimmt nur der "
        "eingespannte Stützenfuss auf"):
        (
            "in «{kombination}» resta al piede [Moment:un] di {wert} kNm – lo assorbe solo "
            "[Stützenfuss:il] incastrato"),
    (
        "in «{kombination}» bleibt am Fuss {groesse} = {wert} {einheit} – dieser Fuss nimmt das "
        "nicht auf"):
        (
            "in «{kombination}» resta al piede {groesse} = {wert} {einheit} – questo piede non lo "
            "assorbe"),
    (
        "«{name}» reicht in die Fussplatte: ihre Unterkante muss bei z = {ab:.0f} mm oder tiefer "
        "liegen"):
        (
            "«{name}» entra [Fussplatte:nel]: la sua faccia inferiore deve trovarsi a z = {ab:.0f}"
            " mm o più in basso"),
    "Aus dem Stahlknoten": "[Knoten:Dal] in acciaio",
    "Den gewählten Stahlknoten gibt es nicht mehr – einen anderen wählen.":
        "[Knoten:Il] in acciaio scelto non esiste più – sceglierne un altro.",
    "Der Stahlknoten «{name}» rechnet noch nicht – warum, steht bei ihm.":
        "[Knoten:Il] in acciaio «{name}» non si calcola ancora – il motivo vi è indicato.",
    (
        "Massgebend von {n} Kombinationen aus dem Stahlknoten: gerechnet sind alle, hergeleitet "
        "ist nur diese."):
        (
            "Determinante tra {n} combinazioni [Knoten:dal] in acciaio: sono calcolate tutte, solo"
            " questa è sviluppata."),
    (
        "der Stahlknoten «{name}» rechnet mit einem anderen Stahl der Stütze als der Fuss – "
        "denselben wählen"):
        (
            "[Knoten:il] in acciaio «{name}» calcola con un acciaio [Stütze:del] diverso da quello"
            " del piede – scegliere lo stesso"),
    (
        "der Stahlknoten «{name}» rechnet mit einer Stütze {dort}, der Fuss mit einer {hier} – "
        "dieselbe wählen"):
        (
            "[Knoten:il] in acciaio «{name}» calcola con [Stütze:un] {dort}, il piede con {hier} –"
            " scegliere lo stesso"),
    (
        "die Kräfte kommen aus dem Stahlknoten und aus dem Balkensystem – eines davon abwählen, "
        "sonst zählen sie doppelt"):
        (
            "le forze vengono [Knoten:dal] in acciaio e [Balkensystem:dal] – deselezionarne uno, "
            "altrimenti contano doppio"),
    "«{name}» ist kein Stahlknoten": "«{name}» non è [Knoten:un] in acciaio",
    "Abstand vom Ende": "Distanza dall’estremità",
    "Abstand x": "Distanza x",
    "Blech auf dem Flansch": "[Blech:Sg] [Flansch:sul]",
    "Drehung im Grundriss": "Orientamento visto dall’alto",
    "Drehung um die eigene Achse": "Orientamento attorno al proprio [Achse:sg]",
    "Fahne": "[Fahnenblech:Sg]",
    "Fahne am Rechteckrohr": "[Fahnenblech:Sg] su [Profil:un] cavo rettangolare",
    "Fahne am Steg": "[Fahnenblech:Sg] [Steg:sul]",
    "Freier Knoten": "[Knoten:Sg] libero",
    "Fuge {n} verbindet ein Teil mit sich selbst":
        "La giunzione {n} collega un pezzo con sé stesso",
    "Gehalten": "Tenuto",
    "Kräfte der Kombinationen": "Forze delle combinazioni",
    "Lage x": "Posizione x",
    "Lage y": "Posizione y",
    "Lage z": "Posizione z",
    "Lasche": "[Lasche:Sg]",
    "Lasche längs geschweisst": "[Lasche:Sg] saldato per il lungo",
    "Neben der Achse": "Accanto [Achse:al]",
    "Obere Strebe": "Diagonale superiore",
    "Schrauben nebeneinander": "[Schraube:Pl] affiancati",
    "Schräger Träger an der Stütze": "[Träger:Sg] inclinata [Stütze:sul]",
    "Strebe mit zwei Wegen": "Diagonale con due percorsi",
    "Strebe ohne Fuge": "Diagonale senza giunzione",
    "Strebe zu nah am Rand": "Diagonale troppo vicina [Rand:al]",
    "Teil {n}": "Pezzo {n}",
    "Torsion M_x": "[Torsion:Sg] M_x",
    "Träger rundum geschweisst": "[Träger:Sg] saldata tutt’intorno",
    "Untere Strebe": "Diagonale inferiore",
    "Zwei Streben an einem Blech": "Due diagonali su una [Blech:sg]",
    "am gehaltenen Ende wirkt eine Kraft – sie ginge nirgends durch den Knoten":
        "all’estremità tenuta agisce una forza – non attraverserebbe in nessun punto [Knoten:il]",
    "bei Fuge {n} ist noch nicht gewählt, welche zwei Teile sie verbindet":
        "per la giunzione {n} non è ancora scelto quali due pezzi collega",
    "bei Kraft {n} ist noch keine Kombination gewählt, die es gibt":
        "per la forza {n} non è ancora scelta una combinazione esistente",
    "bei Kraft {n} ist noch nicht gewählt, an welchem Teil sie wirkt":
        "per la forza {n} non è ancora scelto su quale pezzo agisce",
    "die Kraft an «{teil}» gilt {weg:.0f} mm vor seinem Ende, und es ist nur {l:.0f} mm lang":
        (
            "la forza su «{teil}» vale {weg:.0f} mm prima della sua estremità, e il pezzo è lungo "
            "solo {l:.0f} mm"),
    "noch kein Teil": "ancora nessun pezzo",
    "noch nicht gewählt, an welchem Ende V, N und M der Kombinationen wirken":
        "non è ancora scelto a quale estremità agiscono V, N e M delle combinazioni",
    "zwei Teile haben dieselbe Kennung": "due pezzi hanno lo stesso identificativo",
    (
        "{profil} geht an diesem Knoten nicht: es braucht ebene Wände, ein I-Profil oder ein "
        "Rechteckrohr"):
        (
            "{profil} non va per questo [Knoten:sg]: servono facce piane, [Profil:un] a I o cavo "
            "rettangolare"),
    "Blech unter Druck auf dem Flansch": "[Blech:Sg] compressa [Flansch:sul]",
    "Teil|knoten": "Pezzo",
    "Fahne über dem Träger": "[Fahnenblech:Sg] sopra [Träger:il]",
    "Pfosten": "Montante",
}
