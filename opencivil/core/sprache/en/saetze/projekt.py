# Die Sätze aus opencivil/projekt/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "'datenfassung' ist eine ganze Zahl ab 1, nicht {zahl}.":
        "“datenfassung” is an integer of 1 or more, not {zahl}.",
    "'projekte' muss eine Liste von Projekten sein.": "“projekte” must be a list of [Projekt:pl].",
    "'{f.name}' ist ein Schalter, true oder false – nicht {gelesen}.":
        "“{f.name}” is a switch, true or false – not {gelesen}.",
    "'{f.name}' muss ein Text sein, nicht {gelesen}.": "“{f.name}” must be a text, not {gelesen}.",
    "'{f.name}' muss eine Liste sein, nicht {gelesen}.":
        "“{f.name}” must be a list, not {gelesen}.",
    "'{f.name}' muss eine Zahl sein, nicht {gelesen}.":
        "“{f.name}” must be a number, not {gelesen}.",
    "'{f.name}' muss eine Zuordnung sein, nicht {gelesen}.":
        "“{f.name}” must be a mapping, not {gelesen}.",
    "'{f.name}' muss eine ganze Zahl sein, nicht {gelesen}.":
        "“{f.name}” must be an integer, not {gelesen}.",
    (
        "'{sorte}' steht schon im Projekt. Eine Normsorte braucht es nur einmal – mehrere Platten "
        "verwenden dieselbe."):
        (
            "“{sorte}” is already in the [Projekt:sg]. A [Sorte:sg] from the [Norm:sg] is needed "
            "only once – several [Platte:pl] use the same one."),
    "3D-Balkensystem": "3D [Balkensystem:sg]",
    "Abrostung Δt": "[Abrostung:Sg] Δt",
    "Absenkung": "Drawdown",
    "Absenkungen": "Drawdowns",
    "Abstand a": "Distance a",
    "Abstand der Anker s": "Spacing of the [Anker:pl] s",
    "Abstand der Punkte, an denen der Druckgurt seitlich gehalten ist":
        "Distance between the points at which the compression chord is laterally restrained",
    "Abstand der Verankerung c_v": "Distance of the [Verankerung:sg] c_v",
    "Abstand der seitlichen Halterungen": "Distance between lateral braces",
    "Anker": "[Anker:Sg]",
    "Ankerkraftbeiwert γ_A": "Force factor of the [Anker:sg] γ_A",
    "Anteil Material": "Share of [Material:sg]",
    "Anteil aus der Tragsicherheit": "Share of the [Einwirkung:pl] for [Tragsicherheit:sg]",
    "Anteil in Richtung 1": "Share in direction 1",
    "Anzahl": "Number",
    "Auflagerkraft V_d": "[Auflagerkraft:Sg] V_d",
    "Auflagerlänge a": "[Auflager:Sg] length a",
    "Auflast": "[Auflast:Sg]",
    "Auflast q_Ed": "[Auflast:Sg] q_Ed",
    "Aussendurchmesser d_a": "Outer diameter d_a",
    "Aussparung": "[Aussparung:Sg]",
    "Aussparung {a.kennung}": "[Aussparung:Sg] {a.kennung}",
    "Aussparungen": "[Aussparung:Pl]",
    "Balkensystem": "[Balkensystem:Sg]",
    "Beiwert m": "Coefficient m",
    "Beiwert q_h": "Coefficient q_h",
    "Beiwert ψ_2": "Coefficient ψ_2",
    "Bereich": "Region",
    "Bereich {b.kennung}": "Region {b.kennung}",
    "Bettung": "[Bettung:Sg]",
    "Bettung längs": "Longitudinal [Bettung:sg]",
    "Bettung quer": "Transverse [Bettung:sg]",
    "Bettung quer in y": "Transverse [Bettung:sg] in y",
    "Bettung quer in z": "Transverse [Bettung:sg] in z",
    "Biegewiderstand M_Rd": "[Biegewiderstand:Sg] M_Rd",
    "Blech A_p je Meter Breite": "[Blech:Sg] A_p per metre of width",
    "Blechverbunddecke": "[Blechverbunddecke:Sg]",
    "Breite B": "Width B",
    "Breite b": "Width b",
    "Breite b_x": "Width b_x",
    "Breite b_y": "Width b_y",
    "Breite der Bänder": "Width of the strips",
    "Böschung": "[Böschung:Sg]",
    "Bügel": "[Bügel:Pl]",
    "Bügeldurchmesser": "[Bügel:Sg] diameter",
    "Bügelteilung": "[Bügel:Sg] spacing",
    "Bügelteilung in x": "[Bügel:Sg] spacing in x",
    "Bügelteilung in y": "[Bügel:Sg] spacing in y",
    "Bügelzahl in y": "Number of [Bügel:pl] in y",
    "Darin steht kein Projekt – es braucht mindestens eines.":
        "It contains no [Projekt:sg] – at least one is needed.",
    "Das Eigengewicht bekommen {faelle} – es gehört in einen Lastfall.":
        "The [Eigengewicht:sg] is assigned to {faelle} – it belongs in a single [Lastfall:sg].",
    "Das sieht nicht nach einem Projekt aus – keines der Felder {felder} ist vorhanden.":
        "This does not look like a [Projekt:sg] – none of the fields {felder} is present.",
    (
        "Das {erstes}. und das {i}. Projekt heissen beide '{projekt.name}'. Jedes Projekt braucht "
        "seinen eigenen Namen."):
        (
            "[Projekt:Pl] no. {erstes} and no. {i} are both called “{projekt.name}”. Each "
            "[Projekt:sg] needs its own name."),
    "Decke": "[Decke:Sg]",
    "Decke '{self.name}'": "[Decke:Sg] “{self.name}”",
    "Der Nachweis '{nachweis.id}' gehoert zu keinem Bauteil.":
        "The [Nachweis:sg] “{nachweis.id}” belongs to no [Bauteil:sg].",
    (
        "Der Name «{m.anzeigename}» ist zweimal vergeben. Materialnamen müssen eindeutig sein, "
        "sonst lässt sich im Bericht nicht erkennen, welches gemeint ist."):
        (
            "The name “{m.anzeigename}” is used twice. Names of [Material:pl] must be unique, "
            "otherwise the [Bericht:sg] cannot show which one is meant."),
    "Diagramm": "[Diagramm:Sg]",
    "Dichte ρ": "Density ρ",
    "Dicke b_w": "Thickness b_w",
    "Dicke d": "Thickness d",
    "Dicke der Teilschichten Δz_max": "Thickness of the sublayers Δz_max",
    "Dicke h": "Thickness h",
    "Dicke t_w": "Thickness t_w",
    "Die Beschreibung muss ein JSON-Objekt sein.": "The description must be a JSON object.",
    (
        "Die Datei lässt sich nicht in die Form von heute bringen: der Schritt von Datenfassung "
        "{von} zu {zu} scheitert an ihr ({art}: {fehler})."):
        (
            "The [Datei:sg] cannot be brought into today’s form: the step from data version {von} "
            "to {zu} fails on it ({art}: {fehler})."),
    "Die Linienlast {l.kennung} hat keine Länge.": "The [Linienlast:sg] {l.kennung} has no length.",
    "Die Linienlast {l.kennung} liegt nicht waagrecht – das Werkzeug rechnet nur waagrechte.":
        (
            "The [Linienlast:sg] {l.kennung} is not horizontal – the tool only handles horizontal "
            "ones."),
    (
        "Die Mappe hat nicht die Datenfassung {DATENFASSUNG} – eine Datei einer älteren öffnet "
        "Mappe.oeffnen."):
        (
            "The binder does not have data version {DATENFASSUNG} – Mappe.oeffnen opens [Datei:a] "
            "of an older version."),
    (
        "Die Sicherung {sicherung} lässt sich nicht anlegen ({fehler.strerror}) – nichts "
        "geschrieben."):
        "The backup {sicherung} cannot be created ({fehler.strerror}) – nothing written.",
    (
        "Diese Datei stammt aus einer neueren Fassung des Werkzeugs: sie hat die Datenfassung "
        "{zahl}, diese Fassung liest bis {DATENFASSUNG}. Bitte das Werkzeug aktualisieren."):
        (
            "This [Datei:sg] comes from a newer version of the tool: it has data version {zahl}, "
            "this version reads up to {DATENFASSUNG}. Please update the tool."),
    "Druck negativ": "Compression negative",
    "Druckkraft": "[Druckkraft:Sg]",
    "Druckkraft N_Ed": "[Druckkraft:Sg] N_Ed",
    "Durchbiegung w": "[Durchbiegung:Sg] w",
    "Durchmesser": "Diameter",
    "Durchmesser D": "Diameter D",
    "Durchmesser d": "Diameter d",
    "Durchstanzen": "[Durchstanzen:Sg]",
    "Dübel bis zum Momentennullpunkt": "[Dübel:Pl] up to the point of zero [Moment:sg]",
    "E-Modul E": "[Elastizitätsmodul:Sg] E",
    "Eigengewicht": "[Eigengewicht:Sg]",
    "Ein Bauteil '{kennung}' gibt es im Aufbau nicht.":
        "There is no [Bauteil:sg] “{kennung}” in the assembly.",
    "Ein Bauteil '{kennung}' gibt es im Projekt nicht.":
        "There is no [Bauteil:sg] “{kennung}” in the [Projekt:sg].",
    "Ein Querschnitt kommt aus einer {arten}, nicht aus «{art}».":
        "A [Querschnitt:sg] comes from a {arten}, not from “{art}”.",
    "Einbindetiefe a_D": "[Einbindetiefe:Sg] a_D",
    "Eine App mit der Liste '{liste}' gibt es nicht. Möglich sind: {moeglich}.":
        "There is no app with the list “{liste}”. Possible values: {moeglich}.",
    "Eine Lagerart «{art}» gibt es nicht. Möglich sind: {moeglich}.":
        "There is no type of [Auflager:sg] “{art}”. Possible values: {moeglich}.",
    "Eine Materialart '{art}' gibt es nicht. Möglich sind: {moeglich}.":
        "There is no type of [Material:sg] “{art}”. Possible values: {moeglich}.",
    (
        "Eine Sandbox hat jede App ausser den Materialien – eine Liste '{liste}' gibt es dafür "
        "nicht. Möglich sind: {moeglich}."):
        (
            "Every app except the [Material:pl] has a sandbox – there is no list “{liste}” for it."
            " Possible values: {moeglich}."),
    "Einen Eintrag '{kennung}' gibt es im Projekt nicht.":
        "There is no [Eintrag:sg] “{kennung}” in the [Projekt:sg].",
    "Einwirkung": "[Einwirkung:Sg]",
    "Erdbeben": "[Erdbeben:Sg]",
    "Fachwerkmodell": "[Fachwerkmodell:Sg]",
    "Fall": "Case",
    "Feder": "Spring",
    "Federsteifigkeit k_x": "Spring [Steifigkeit:sg] k_x",
    "Federsteifigkeit k_y": "Spring [Steifigkeit:sg] k_y",
    "Federsteifigkeit k_z": "Spring [Steifigkeit:sg] k_z",
    "Federsteifigkeit k_φ": "Spring [Steifigkeit:sg] k_φ",
    "Federsteifigkeit k_φx": "Spring [Steifigkeit:sg] k_φx",
    "Federsteifigkeit k_φy": "Spring [Steifigkeit:sg] k_φy",
    "Federsteifigkeit k_φz": "Spring [Steifigkeit:sg] k_φz",
    "Festsetzkraft P_0": "Lock-off force P_0",
    "Fläche A_p": "Area A_p",
    "Flächenlast": "[Flächenlast:Sg]",
    "Flächenlast q_d": "[Flächenlast:Sg] q_d",
    "Flächenlasten": "[Flächenlast:Pl]",
    "Fundament": "[Fundament:Sg]",
    "GZG": "SLS",
    "GZG quasi-ständig": "SLS quasi-permanent",
    "GZT": "ULS",
    "GZT günstig": "ULS favourable",
    "Ganghöhe der Wendel s_w": "Pitch of the spiral s_w",
    "Gebrauchsfall": "[Gebrauchstauglichkeit:Sg] case",
    "Gebäude": "[Gebäude:Sg]",
    "Geschoss": "[Geschoss:Sg]",
    "Gleitkreis": "Slip circle",
    "Gleitkreise": "Slip circles",
    "Gleitpolygon": "Slip polygon",
    "Gleitpolygone": "Slip polygons",
    "Grund": "[Grundbewehrung:Sg]",
    "Grundbruch": "[Grundbruch:Sg]",
    "Grundbruch '{eintrag.name}'": "[Grundbruch:Sg] “{eintrag.name}”",
    "Grundschwingzeit T₁ in x": "[Grundschwingzeit:Sg] T₁ in x",
    "Grundschwingzeit T₁ in y": "[Grundschwingzeit:Sg] T₁ in y",
    "Grundwasserspiegel": "[Grundwasserspiegel:Sg]",
    "Grösster Radius r_max": "Largest radius r_max",
    "Grösstes Mass der Einlage": "Largest dimension of the embedded item",
    "Grösstes Moment 1. Ordnung um {achse} im Stab":
        "Largest first-order [Moment:sg] about {achse} in the [Stab:sg]",
    "Grösstkorn D_max": "[Grösstkorn:Sg] D_max",
    "Hang": "Hillside",
    "Hilfslinie": "Auxiliary line",
    "Höhe der Rippe h_p": "Height of the [Rippe:sg] h_p",
    "Höhe des Druckglieds": "Height of the compressed [Bauteil:sg]",
    "Höhe des Gebäudes h": "Height of the [Gebäude:sg] h",
    "Höhe h": "Height h",
    "Höhe h_T": "Height h_T",
    "Höhe über dem Fundament z_a": "Height above the [Fundament:sg] z_a",
    (
        "In {pfad} stehen {anzahl} Projekte – Projekt.laden liest eine Datei mit einem; alle "
        "öffnet Mappe.oeffnen."):
        (
            "{pfad} contains {anzahl} [Projekt:pl] – Projekt.laden reads [Datei:a] with one; "
            "Mappe.oeffnen opens them all."),
    (
        "Jeder Stab des Systems, dessen Querschnitt diese Querschnittsanalyse ist – auch einer, "
        "der später dazukommt"):
        (
            "Every [Stab:sg] of the system whose [Querschnitt:sg] is this [Querschnittsanalyse:sg]"
            " – including one added later"),
    "Kam mit dem Beispiel «{titel}» ({app}).": "Came with the [Beispiel:sg] “{titel}” ({app}).",
    "Kennwerte": "[Kennwert:Pl]",
    "Kennwerte von Hand": "[Kennwert:Pl] by hand",
    "Kipplänge L_D": "[Kipplänge:Sg] L_D",
    "Kipplänge: {wo}": "[Kipplänge:Sg]: {wo}",
    "Kleinste Tiefe eines Gleitkörpers t_min": "Smallest depth of [Gleitkörper:a] t_min",
    "Kleinster Radius r_min": "Smallest radius r_min",
    "Knickfall": "[Knicken:Sg] case",
    "Knicklänge": "[Knicklänge:Sg]",
    "Knicklänge L_K,y": "[Knicklänge:Sg] L_K,y",
    "Knicklänge L_K,z": "[Knicklänge:Sg] L_K,z",
    "Knicklänge um {a}": "[Knicklänge:Sg] about {a}",
    "Knicknachweis": "[Knicken:Sg] [Nachweis:sg]",
    "Knoten": "[Knoten:Pl]",
    "Knoten des Fachwerks": "[Knoten:Sg] of the [Fachwerk:sg]",
    "Kohäsion c'_k": "[Kohäsion:Sg] c'_k",
    "Kombination": "Combination",
    (
        "Kombination «{k.name}»: ein Beiwert gehört zu einem Lastfall, den es nicht gibt – er "
        "zählt nicht."):
        (
            "Combination “{k.name}”: a factor belongs to a [Lastfall:sg] that does not exist – it "
            "is ignored."),
    "Kombinationen": "Combinations",
    "Kraft": "Force",
    "Kriechzahl φ": "[Kriechzahl:Sg] φ",
    "Lage": "[Bewehrungslage:Sg]",
    "Lager": "[Auflager:Sg]",
    "Last": "[Last:Sg]",
    "Last q": "[Last:Sg] q",
    "Lastbeiwert γ_Q": "[Last:Sg] factor γ_Q",
    "Lasten": "[Last:Pl]",
    "Lastfall": "[Lastfall:Sg]",
    "Lastfall des Schubflusses": "[Lastfall:Sg] of the [Schubfluss:sg]",
    "Lastfälle": "[Lastfall:Pl]",
    "Linie": "Line",
    "Linien": "Lines",
    "Linienlager": "Line [Auflager:sg]",
    "Linienlast": "[Linienlast:Sg]",
    "Linienlasten": "[Linienlast:Pl]",
    "Loch": "Hole",
    "Länge": "Length",
    "Länge L": "Length L",
    "Länge L_e": "Length L_e",
    "Länge der Stütze zwischen ihren seitlich gehaltenen Enden":
        "Length of the [Stütze:sg] between its laterally held ends",
    "Länge des Verankerungskörpers l_v": "Length of the anchor body l_v",
    "Länge h_D": "Length h_D",
    "Längsbewehrung": "[Längsbewehrung:Sg]",
    "Löcher": "Holes",
    "Material": "[Material:Sg]",
    "Material '{kennung}' gibt es im Projekt nicht.":
        "There is no [Material:sg] “{kennung}” in the [Projekt:sg].",
    "Materialien": "[Material:Pl]",
    (
        "Mehrere {was} heissen «{name}» – sie wären nicht zu unterscheiden. Gerechnet wird erst "
        "mit verschiedenen Namen."):
        (
            "Several {was} are called “{name}” – they could not be told apart. Nothing is "
            "calculated until the names differ."),
    (
        "Mehrere {wer} haben die Kennung «{kennung}» – sie wären nicht zu unterscheiden. Gerechnet"
        " wird erst mit verschiedenen."):
        (
            "Several {wer} have the identifier “{kennung}” – they could not be told apart. Nothing"
            " is calculated until the identifiers differ."),
    "Mindestdicke": "Minimum thickness",
    "Mindestdurchmesser": "Minimum diameter",
    "Mittelpunkte in x": "Centres in x",
    "Mittelpunkte in y": "Centres in y",
    "Moment": "[Moment:Sg]",
    "Moment 1. Ordnung": "First-order [Moment:sg]",
    "Moment um y": "[Moment:Sg] about y",
    "Moment um z": "[Moment:Sg] about z",
    "Mögliche Stäbe": "Possible [Stab:pl]",
    (
        "Neben der Datenfassung und der Liste 'projekte' steht nichts, auch kein Feld "
        "'{schluessel}'."):
        (
            "Besides the data version and the list “projekte” there is nothing, not even a field "
            "“{schluessel}”."),
    "Neigung α": "Inclination α",
    "Netzweite": "Mesh size",
    "Neues Projekt": "New [Projekt:sg]",
    "Normalkraft": "[Normalkraft:Sg]",
    "Normalkraft N_Ed": "[Normalkraft:Sg] N_Ed",
    "Normalkraft N_Ed (Druck negativ)": "[Normalkraft:Sg] N_Ed (compression negative)",
    "Nur die Stäbe, die hier gewählt sind – mit welchem Querschnitt auch immer":
        "Only the [Stab:pl] selected here – whatever their [Querschnitt:sg]",
    "Nutzlast": "[Nutzlast:Sg]",
    "Nutzlast Q_k": "[Nutzlast:Sg] Q_k",
    "Partialfaktor γ_c": "[Partialfaktor:Sg] γ_c",
    "Partialfaktor γ_cu": "[Partialfaktor:Sg] γ_cu",
    "Partialfaktor γ_φ": "[Partialfaktor:Sg] γ_φ",
    "Pfahl": "[Pfahl:Sg]",
    "Platte": "[Platte:Sg]",
    "Platte '{eintrag.name}': keine Schnittgrössen → kein Tragsicherheitsnachweis.":
        (
            "[Platte:Sg] “{eintrag.name}”: no [Schnittgrösse:pl] → no [Tragsicherheit:sg] "
            "[Nachweis:sg]."),
    "Platte '{eintrag.name}': ohne x-Bewehrung kein Knicknachweis.":
        "[Platte:Sg] “{eintrag.name}”: without x [Bewehrung:sg], no [Knicken:sg] [Nachweis:sg].",
    "Platte '{eintrag.name}': ohne x-Bewehrung kein Verformungsnachweis.":
        (
            "[Platte:Sg] “{eintrag.name}”: without x [Bewehrung:sg], no [Verformung:sg] "
            "[Nachweis:sg]."),
    "Platte '{self.name}', spannungsfaelle": "[Platte:Sg] “{self.name}”, spannungsfaelle",
    "Platte {p.kennung}: Beton: {grund.text}.":
        "[Platte:Sg] {p.kennung}: [Beton:sg]: {grund.text}.",
    "Platten": "[Platte:Pl]",
    "Plattenbereiche": "[Platte:Sg] regions",
    "Plattendicke h": "[Platte:Sg] thickness h",
    "Polygon": "Polygon",
    "Pressung aus Erstbelastung q_E": "Contact pressure from first loading q_E",
    "Pressung aus Wiederbelastung q_W": "Contact pressure from reloading q_W",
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
        "[Querschnitt:Sg] “{kennung}” does not exist in the [Projekt:sg].",
    "Querschnitte": "[Querschnitt:Pl]",
    "Querschnittsanalyse": "[Querschnittsanalyse:Sg]",
    "Querschnittsanalyse '{kennung}' gibt es im Projekt nicht.":
        "[Querschnittsanalyse:Sg] “{kennung}” does not exist in the [Projekt:sg].",
    "Querschnittsanalyse «{analyse.name}»": "[Querschnittsanalyse:Sg] “{analyse.name}”",
    "R_a,k auf Druck": "R_a,k in compression",
    "Radien je Mittelpunkt": "Radii per centre",
    "Radius r": "Radius r",
    "Randabstand a_x": "Distance to [Plattenrand:sg] a_x",
    "Randabstand a_y": "Distance to [Plattenrand:sg] a_y",
    "Rasterweite": "Grid spacing",
    "Raumlast gesättigt γ_g": "[Raumlast:Sg], saturated γ_g",
    "Raumlast γ": "[Raumlast:Sg] γ",
    "Rechenwahl": "[Berechnung:Sg] options",
    "Reibungswinkel φ'_k": "[Reibungswinkel:Sg] φ'_k",
    "Richtung 1": "Direction 1",
    "Richtung 2": "Direction 2",
    "Richtungen {winkel} – der neue Schalter «Richtungen» steht auf «von Hand».":
        "Directions {winkel} – the new switch “Directions” is set to “by hand”.",
    "Rippe oben b_o": "[Rippe:Sg], top b_o",
    "Rippe unten b_u": "[Rippe:Sg], bottom b_u",
    "Rippen n": "[Rippe:Pl] n",
    "Rippenabstand b_s": "[Rippe:Sg] spacing b_s",
    "Runden": "Rounds",
    "Scheibe": "[Scheibe:Sg]",
    "Scheiben": "[Scheibe:Pl]",
    "Scherfestigkeit s_u,k": "[Scherfestigkeit:Sg] s_u,k",
    "Schicht": "Layer",
    "Schicht {nummer}": "Layer {nummer}",
    "Schichten": "Layers",
    "Schichthöhe h_0": "Course height h_0",
    "Schnitt": "[Schnitt:Sg]",
    "Schnitte": "[Schnitt:Pl]",
    "Schubfluss": "[Schubfluss:Sg]",
    "Schubmodul G": "[Schub:Sg] modulus G",
    "Setzung": "[Setzung:Sg]",
    "Setzung '{eintrag.name}'": "[Setzung:Sg] “{eintrag.name}”",
    "Skript": "Script",
    "Spannglied": "[Spannglied:Sg]",
    "Spannung-Dehnung-Analyse": "[Spannung:Sg]-[Dehnung:sg] analysis",
    "Spannweite L": "[Spannweite:Sg] L",
    "Spannweite l_x": "[Spannweite:Sg] l_x",
    "Spannweite l_y": "[Spannweite:Sg] l_y",
    "Stab des Fachwerks": "[Stab:Sg] of the [Fachwerk:sg]",
    "Stababstand s_x": "[Teilung:Sg] s_x",
    "Stababstand s_y": "[Teilung:Sg] s_y",
    "Stabdurchmesser ⌀_x": "[Stabdurchmesser:Sg] ⌀_x",
    "Stabdurchmesser ⌀_y": "[Stabdurchmesser:Sg] ⌀_y",
    "Stabilitätsnachweis": "Stability [Nachweis:sg]",
    "Stabzahl": "Number of bars",
    "Stahl": "Steel",
    "Stahlfläche": "Steel area",
    "Steinlänge l_St": "[Mauerstein:Sg] length l_St",
    "Stelle": "Position",
    "Streifenbreite": "Strip width",
    "Stufe": "Level",
    "Sturzhöhe h_St": "[Sturz:Sg] depth h_St",
    "Stäbe im Modell": "[Stab:Pl] in the model",
    "Ständige Last G_k": "Permanent [Last:sg] G_k",
    "Ständiger Anteil N_G,Ed/N_Ed": "Permanent share N_G,Ed/N_Ed",
    "Ständiger Anteil der Normalkraft N_G,Ed/N_Ed":
        "Permanent share of the [Normalkraft:sg] N_G,Ed/N_Ed",
    "Stütze": "[Stütze:Sg]",
    "Stütze b_x": "[Stütze:Sg] b_x",
    "Stütze b_y": "[Stütze:Sg] b_y",
    "Stützen": "[Stütze:Pl]",
    "Stützenbereich l_x": "[Stütze:Sg] region l_x",
    "Stützenbereich l_y": "[Stütze:Sg] region l_y",
    "Stützenlänge L": "[Stütze:Sg] length L",
    "Suchraster": "Search grid",
    "System": "System",
    "T_Ed, in Richtung von Bild 9.2.15,": "T_Ed, in the direction of Figure 9.2.15,",
    "Teilung": "[Teilung:Sg]",
    "Tiefe der Abminderung t_red": "Depth of reduction t_red",
    "Tiefe der Gleitfläche t": "Depth of the [Gleitfläche:sg] t",
    "Tiefe des Grundwassers t_w": "Depth of [Grundwasser:sg] t_w",
    "Tiefe des Grundwasserspiegels t_w": "Depth of the [Grundwasserspiegel:sg] t_w",
    "Tiefe des Kopfs t_K": "Depth of the head t_K",
    "Tiefe t": "Depth t",
    "Tiefe t_1": "Depth t_1",
    "Torsion": "[Torsion:Sg]",
    "Tragsicherheitseinwirkung": "[Tragsicherheit:Sg] [Einwirkung:sg]",
    "Tragwiderstand R_k": "Ultimate [Widerstand:sg] R_k",
    "Träger": "[Träger:Sg]",
    "Unbekannte Sorte '{sorte}' für {art}. Verfügbar: {sorten}.":
        "Unknown [Sorte:sg] “{sorte}” for {art}. Available: {sorten}.",
    "Verformung": "[Verformung:Sg]",
    "Verformungsfall": "[Verformung:Sg] case",
    "Verformungsmodul E_s,k": "[Verformung:Sg] modulus E_s,k",
    "Verhaltensbeiwert q_x": "[Verhaltensbeiwert:Sg] q_x",
    "Verhaltensbeiwert q_y": "[Verhaltensbeiwert:Sg] q_y",
    "Verhältnis der Endmomente um {achse}, −1 bis 1":
        "Ratio of the end [Moment:pl] about {achse}, −1 to 1",
    "Verhältnis der Endmomente ψ_{achse}": "Ratio of the end [Moment:pl] ψ_{achse}",
    "Verteilbreite l_x": "Distribution width l_x",
    "Verteilbreite l_y": "Distribution width l_y",
    "Vorlage": "[Vorlage:Sg]",
    "Wand": "[Wand:Sg]",
    "Wanddicke t": "[Wand:Sg] thickness t",
    "Wasser": "Water",
    "Wert": "Value",
    "Widerstand R_d": "[Widerstand:Sg] R_d",
    "Widerstandsbeiwert γ_M": "[Widerstandsbeiwert:Sg] γ_M",
    "Widerstandsbeiwert γ_R": "[Widerstandsbeiwert:Sg] γ_R",
    "Wände": "[Wand:Pl]",
    "Zahl der Stäbe n": "Number of bars n",
    "Zone": "Zone",
    "Zonen": "Zones",
    "Zug positiv": "Tension positive",
    "Zugfestigkeit f_u": "[Zugfestigkeit:Sg] f_u",
    "Zulage": "[Zulage:Sg]",
    "Zulässige Setzung s_zul": "Permissible [Setzung:sg] s_zul",
    "abweichender Wert": "deviating value",
    "alle mit diesem Querschnitt": "all with this [Querschnitt:sg]",
    "aus der Tragsicherheit abgeleitet": "derived from the [Tragsicherheit:sg]",
    "aus einer Platte": "from [Platte:a]",
    "aus einer Querschnittsanalyse": "from [Querschnittsanalyse:a]",
    (
        "b ist die kürzere Seite des Fundaments – die Länge L = {self.L:g} m muss mindestens so "
        "gross sein wie die Breite b = {self.b:g} m."):
        (
            "b is the shorter side of the [Fundament:sg] – the length L = {self.L:g} m must be at "
            "least as large as the width b = {self.b:g} m."),
    "bei einer Platte in x-Richtung mit Zug unten, nicht negativ":
        "for [Platte:a] in the x-direction with tension at the bottom, not negative",
    "bei mehreren übereinander die ganze; sie bestimmt die Schiefstellung":
        "if several are stacked, the total height; it determines the inclination",
    "bei «{q.name}» ist noch keine Querschnittsanalyse gewählt.":
        "for “{q.name}” no [Querschnittsanalyse:sg] has been selected yet.",
    "das Eigengewicht kommt von selbst und lässt sich umbenennen, nicht löschen.":
        "the [Eigengewicht:sg] is added automatically and can be renamed, not deleted.",
    "das Feld '{name}' fehlt.": "the field “{name}” is missing.",
    "das Material «{stoff.name}» rechnet nicht – warum, steht bei ihm.":
        "the [Material:sg] “{stoff.name}” does not calculate – the reason is given there.",
    (
        "das Rechteck braucht einen Beton, und im Projekt steht noch keiner – projekt.beton(...) "
        "legt einen an."):
        (
            "the rectangle needs [Beton:a], and the [Projekt:sg] has none yet – projekt.beton(...)"
            " creates one."),
    "das Tragglied, d_a = {self.d_a:g} mm, muss im Verpresskörper liegen, D = {self.D:g} mm.":
        (
            "the steel element, d_a = {self.d_a:g} mm, must lie within the grout body, D = "
            "{self.D:g} mm."),
    "das gewählte Material gibt es nicht mehr – eines wählen":
        "the selected [Material:sg] no longer exists – select one",
    "den Wänden": "the [Wand:pl]",
    (
        "der Fuss liegt in {fuss:g} m, die Schichten reichen bis {bis:g} m – unter dem Fuss fehlt "
        "noch Boden, der ihn trägt."):
        (
            "the toe is at {fuss:g} m, the layers reach down to {bis:g} m – below the toe there is"
            " still no soil to carry it."),
    (
        "der Querschnitt «{q.name}» nimmt eine {welche}, die es nicht mehr gibt – eine andere "
        "wählen."):
        (
            "the [Querschnitt:sg] “{q.name}” uses a {welche} that no longer exists – select "
            "another one."),
    "der Querschnitt «{q.name}»: {grund.args[0]}":
        "the [Querschnitt:sg] “{q.name}”: {grund.args[0]}",
    "der Wand": "the [Wand:sg]",
    "die Abrostung Δt = {self.dt:g} mm frisst den ganzen Stab ⌀ {self.d_a:g} mm.":
        "the [Abrostung:sg] Δt = {self.dt:g} mm consumes the entire bar ⌀ {self.d_a:g} mm.",
    "die Abrostung Δt = {self.dt:g} mm frisst die ganze Wand t = {self.t_r:g} mm.":
        (
            "the [Abrostung:sg] Δt = {self.dt:g} mm consumes the entire [Wand:sg] t = {self.t_r:g}"
            " mm."),
    "die Flächen von «{q.name}» sind aus {stoffe} – das Material von Hand wählen.":
        "the areas of “{q.name}” are made of {stoffe} – select the [Material:sg] by hand.",
    (
        "die Kennung '{kennung}' gab es hier schon – eine Kennung kommt nie wieder. Frei ist "
        "'{frei}'."):
        (
            "the ID “{kennung}” has already been used here – an ID is never reused. “{frei}” is "
            "free."),
    (
        "die Querschnittsanalyse «{analyse.name}» hat mehr als einen Beton («{namen}») – für E_cm "
        "braucht es genau einen"):
        (
            "the [Querschnittsanalyse:sg] “{analyse.name}” has more than one [Beton:sg] "
            "(“{namen}”) – E_cm requires exactly one"),
    (
        "die Querschnittsanalyse «{analyse.name}» ist ein {analyse.bauweise.querschnitt} – einen "
        "Kern rechnet das Werkzeug nur aus Stahlbeton"):
        (
            "the [Querschnittsanalyse:sg] “{analyse.name}” is a {analyse.bauweise.querschnitt} – "
            "the tool only calculates [Kern:a] made of [Stahlbeton:sg]"),
    "die Querschnittsanalyse «{unfertig.name}» rechnet nicht ({unfertig.grund})":
        "the [Querschnittsanalyse:sg] “{unfertig.name}” cannot be calculated ({unfertig.grund})",
    "die Raumlast": "the [Raumlast:sg]",
    "die Sandbox ({app}) fehlt – eine Sandbox lässt sich nicht löschen, nur zurücksetzen.":
        "the sandbox ({app}) is missing – a sandbox cannot be deleted, only reset.",
    "die Sandbox heisst «{SANDBOX}», nicht «{sandbox.name}».":
        "the sandbox is called “{SANDBOX}”, not “{sandbox.name}”.",
    "die Sandbox lässt sich nicht löschen, nur zurücksetzen.":
        "the sandbox cannot be deleted, only reset.",
    (
        "die Stäbe haben keinen Platz – D/2 = {radius:g} mm reicht nicht für Überdeckung, Wendel "
        "und den halben Stab."):
        (
            "the bars do not fit – D/2 = {radius:g} mm is not enough for cover, spiral and half a "
            "bar."),
    (
        "die Wand '{wand}' nimmt eine Querschnittsanalyse, die es nicht gibt – aus ihr lässt sich "
        "kein Kern bauen."):
        (
            "the [Wand:sg] “{wand}” uses [Querschnittsanalyse:a] that does not exist – no "
            "[Kern:sg] can be built from it."),
    "die Wand t = {self.t_r:g} mm ist zu dick für ein Rohr mit d_a = {self.d_a:g} mm.":
        "the [Wand:sg] t = {self.t_r:g} mm is too thick for [Rohr:a] with d_a = {self.d_a:g} mm.",
    (
        "die Wände haben verschiedene η_EI ({werte}), ein Kern hat eines je Geschoss – in der "
        "Datei allen Wänden dasselbe geben."):
        (
            "the [Wand:pl] have different η_EI ({werte}), [Kern:a] has one per [Geschoss:sg] – "
            "give all [Wand:pl] the same value in the [Datei:sg]."),
    "die Wände von früher lassen sich nicht lesen.": "the [Wand:pl] from before cannot be read.",
    "die gewählte Querschnittsanalyse gibt es nicht mehr – eine andere wählen":
        "the selected [Querschnittsanalyse:sg] no longer exists – select another one",
    (
        "die Überdeckungen ergeben zusammen {zusammen:g} mm und lassen in einer {self.h:g} mm "
        "dicken Platte keinen Platz für Bewehrung."):
        (
            "the covers add up to {zusammen:g} mm and leave no room for [Bewehrung:sg] in a "
            "{self.h:g} mm thick [Platte:sg]."),
    "ein Feld '{name}' gibt es nicht.": "there is no field “{name}”.",
    "ein Feld '{name}' gibt es nicht. Gemeint ist vielleicht '{gemeint}'?":
        "there is no field “{name}”. Did you mean “{gemeint}”?",
    "ein Projekt braucht einen Namen.": "[Projekt:a] needs a name.",
    "ein Punkt muss aus zwei Zahlen bestehen, nicht {roh!r}.":
        "a point must consist of two numbers, not {roh!r}.",
    (
        "ein Querschnitt nimmt die {art} «{sandbox.name}». Sie beginnt nach jedem Laden der Seite "
        "neu, und hier rechnete es dann still mit anderem – eine Kopie von ihr nehmen (⧉) und die "
        "wählen."):
        (
            "[Querschnitt:a] uses the {art} “{sandbox.name}”. It starts afresh each time the page "
            "is loaded, and here it would then silently calculate with something else – take a "
            "copy of it (⧉) and select that."),
    "ein Stahlprofil aus der Tabelle": "a steel [Profil:sg] from the table",
    "ein eigenes Material darf nicht wie die Normsorte '{self.anzeigename}' heissen.":
        (
            "a custom [Material:sg] must not have the same name as the [Norm:sg] [Sorte:sg] "
            "“{self.anzeigename}”."),
    "eine Linie «{kennung}» gibt es nicht.": "there is no line “{kennung}”.",
    (
        "eine Normsorte darf keine abweichenden Kennwerte haben. Bitte zuerst zu einem eigenen "
        "Material machen."):
        (
            "a [Norm:sg] [Sorte:sg] must not have deviating [Kennwert:pl]. Please first make it a "
            "custom [Material:sg]."),
    "eine Platte '{platte}' gibt es nicht.": "there is no [Platte:sg] “{platte}”.",
    "eine Sandbox hat jede App ausser den Materialien – eine Liste '{liste}' hat keine.":
        "every app except the [Material:pl] has a sandbox – a list “{liste}” has none.",
    (
        "eine leere Analyse hat kein Rechteck, das beton= oder stahl= nähme – das Material nennt "
        "jedes Teil, das man zeichnet."):
        (
            "an empty analysis has no rectangle that would take beton= or stahl= – each part you "
            "draw names its [Material:sg]."),
    "eine unveränderte Normsorte muss '{self.sorte}' heissen.":
        "an unchanged [Norm:sg] [Sorte:sg] must be called “{self.sorte}”.",
    "einen Kennwert '{kurzname}' gibt es nicht ({wie}). Möglich sind: {moeglich}.":
        "there is no [Kennwert:sg] “{kurzname}” ({wie}). Possible values: {moeglich}.",
    "einen Lastfall oder eine Kombination '{kennung}' gibt es nicht.":
        "there is no [Lastfall:sg] or combination “{kennung}”.",
    "er kriecht": "it creeps",
    "es ist noch keiner gewählt.": "none selected yet.",
    "es zieht die gewählte Seite": "it puts the selected side in tension",
    "für k (24) und die Imperfektion": "for k (24) and the imperfection",
    "gewählte": "selected",
    "hat noch {n} {n:Last|Lasten} – zuerst diese löschen.":
        "still has {n} {n:load|loads} – delete these first.",
    "hier gehört ein Eintrag mit Feldern hin, nicht {gelesen}.":
        "[Eintrag:a] with fields belongs here, not {gelesen}.",
    "häufiger Lastfall": "frequent [Lastfall:sg]",
    "im Fenster «{f.art.beschriftung}»": "in the window “{f.art.beschriftung}”",
    "in '{f.name}' gehört ein {innen.__name__} hin, nicht {gelesen}.":
        "in “{f.name}” a {innen.__name__} belongs, not {gelesen}.",
    "je Richtung zwei Durchmesser, unten und oben – angegeben sind {anzahl} ({was}).":
        "two diameters per direction, bottom and top – {anzahl} given ({was}).",
    "k der Grenze x/d": "k of the limit x/d",
    "konstantes Moment, Querlast oder verschieblich: 1. Die Vorgabe 1 ist der ungünstigste Wert":
        (
            "constant [Moment:sg], [Querlast:sg] or sway: 1. The default 1 is the most "
            "unfavourable value"),
    "nach Vorlage": "from [Vorlage:a]",
    "negativ, in x-Richtung": "negative, in the x-direction",
    "noch kein Geschoss – unter «Geschosse» eines anlegen":
        "no [Geschoss:sg] yet – create one under “[Geschoss:Pl]”",
    (
        "noch kein Kern – unter «Kern» je Geschoss eine Querschnittsanalyse wählen, oder T₁ von "
        "Hand angeben"):
        (
            "no [Kern:sg] yet – under “[Kern:Sg]”, select [Querschnittsanalyse:a] per "
            "[Geschoss:sg], or enter T₁ by hand"),
    "noch kein Material gewählt": "no [Material:sg] selected yet",
    "noch kein Name.": "no name yet.",
    "noch keine Bewehrung.": "no [Bewehrung:sg] yet.",
    "noch keine Querschnittsanalyse gewählt": "no [Querschnittsanalyse:sg] selected yet",
    "noch keine Schicht – eine anlegen oder R_a,k aus einem Versuch eingeben.":
        "no layer yet – create one or enter R_a,k from a test.",
    "noch keine Schicht – unter «Schichten» eine anlegen":
        "no layer yet – create one under “Layers”",
    "noch keine {self.art.quelle.heisst} gewählt.": "{self.art.quelle.heisst}: none selected yet.",
    "null: gehalten": "zero: restrained",
    "positiv im Gegenuhrzeigersinn": "positive counter-clockwise",
    "positiv nach oben": "positive upwards",
    "positiv nach rechts": "positive to the right",
    "positiv zieht es unten, an der gestrichelten Faser":
        "positive puts the bottom in tension, at the dashed fibre",
    "positiv: Zug links": "positive: tension on the left",
    "positiv: Zug unten": "positive: tension at the bottom",
    "quasi-ständiger Lastfall": "quasi-permanent [Lastfall:sg]",
    "um die y-Achse (Tragrichtung x)": "about the y [Achse:sg] (spanning direction x)",
    "um y, die starke Achse": "about y, the strong [Achse:sg]",
    "um z, die schwache Achse": "about z, the weak [Achse:sg]",
    "von Hand": "by hand",
    "{anzahl} Lagen angegeben, eine Platte hat genau {LAGENZAHL}.":
        "{anzahl} layers given, [Platte:a] has exactly {LAGENZAHL}.",
    "{art} '{name}'": "{art} “{name}”",
    "{art} {kennung}": "{art} {kennung}",
    "{art} {nummer}": "{art} {nummer}",
    "{b.titel} schneidet die Stütze: ein Bereich umschliesst sie ganz oder liegt neben ihr.":
        (
            "{b.titel} intersects the [Stütze:sg]: a region either encloses it completely or lies "
            "beside it."),
    "{bereich_.heisst}: noch keine Zahl – es braucht mindestens eine.":
        "{bereich_.heisst}: no number yet – at least one is needed.",
    (
        "{erster} und {wer} haben dieselbe Kennung '{eintrag.kennung}'. Jeder Eintrag braucht "
        "seine eigene."):
        (
            "{erster} and {wer} have the same ID “{eintrag.kennung}”. Each [Eintrag:sg] needs its "
            "own."),
    "{grund}, als «{anderer}» – die beiden unterscheiden sich nur in Satz- oder Leerzeichen":
        "{grund}, as “{anderer}” – the two differ only in punctuation or spaces",
    "{grund}.": "{grund}.",
    (
        "{grund}. Die Nachweise legen ihre Ergebnisse unter dem Fallnamen ab – zwei solche Namen "
        "ergäben eine Zeile statt zwei."):
        (
            "{grund}. The [Nachweis:pl] store their [Ergebnis:pl] under the case name – two such "
            "names would give one row instead of two."),
    "{hinweis}; eine Blechverbunddecke trägt das nicht":
        "{hinweis}; [Blechverbunddecke:a] does not carry this",
    "{kennung} zeigt auf {fehlt} – einen solchen Knoten gibt es nicht.":
        "{kennung} points to {fehlt} – there is no such [Knoten:sg].",
    "{kennung}: die Last gehört zu keinem Lastfall – sie wird nicht gerechnet.":
        "{kennung}: the [Last:sg] belongs to no [Lastfall:sg] – it is not calculated.",
    "{linie.kennung} verweist auf einen Knoten, den es nicht gibt.":
        "{linie.kennung} refers to [Knoten:a] that does not exist.",
    "{name} (Kopie {i})": "{name} (copy {i})",
    "{name} (Kopie)": "{name} (copy)",
    "{name}, Beton": "{name}, [Beton:sg]",
    "{name}, Blech": "{name}, [Blech:sg]",
    "{name}: die Knoten {knoten} gibt es nicht.": "{name}: the [Knoten:pl] {knoten} do not exist.",
    "{satz}.": "{satz}.",
    "{self.n} Stäbe ⌀ {self.phi_l:g} berühren sich auf dem Kreis mit r_s = {r_s:g} mm.":
        "{self.n} bars ⌀ {self.phi_l:g} touch each other on the circle with r_s = {r_s:g} mm.",
    (
        "{was} γ = {gamma:g} kN/m³ muss grösser sein als die des Wassers «{wasser.name}», γ_w = "
        "{gamma_w:g} kN/m³ – sonst ist γ' nicht positiv."):
        (
            "{was} γ = {gamma:g} kN/m³ must be greater than that of the water “{wasser.name}”, γ_w"
            " = {gamma_w:g} kN/m³ – otherwise γ − γ_w is not positive."),
    "{wert} gibt es als '{f.name}' nicht. Möglich sind: {moeglich}.":
        "{wert} does not exist as “{f.name}”. Possible values: {moeglich}.",
    (
        "{wo}: die Schichten reichen nicht bis unter den Fuss → keine Steifigkeit und kein "
        "Widerstand quer."):
        (
            "{wo}: the layers do not reach below the toe → no [Steifigkeit:sg] and no lateral "
            "[Widerstand:sg]."),
    "{wo}: die Schichten reichen nicht bis unter den Fuss → keine Steifigkeit.":
        "{wo}: the layers do not reach below the toe → no [Steifigkeit:sg].",
    "{wo}: {grund}": "{wo}: {grund}",
    "{wo}: {grund} → kein Nachweis.": "{wo}: {grund} → no [Nachweis:sg].",
    "{wo}: {grund} → nichts zu rechnen.": "{wo}: {grund} → nothing to calculate.",
    "{wo}: {grund}.": "{wo}: {grund}.",
    "{ziel} ist ein Ordner – einen Dateinamen angeben.":
        "{ziel} is a folder – enter a [Datei:sg] name.",
    "{ziel} lässt sich nicht schreiben: {fehler.strerror}.":
        "{ziel} cannot be written: {fehler.strerror}.",
    "{ziel}: {fehler} Überschrieben wird sie nicht.":
        "{ziel}: {fehler} It will not be overwritten.",
    (
        "«{name}» heisst ein Lastfall und eine Kombination – die beiden wären nicht zu "
        "unterscheiden. Gerechnet wird erst mit verschiedenen Namen."):
        (
            "“{name}” is the name of both [Lastfall:a] and a combination – the two could not be "
            "told apart. Nothing is calculated until the names differ."),
    "«{name}» ist als {was} schon vergeben": "“{name}” is already used as {was}",
    "«{q.name}» bringt keines mit.": "“{q.name}” provides none.",
    "Öffnung": "[Öffnung:Sg]",
    "Öffnungen": "[Öffnung:Pl]",
    "Überbindemass quer ü_q": "Overlap, transverse ü_q",
    "Überbindemass ü": "Overlap ü",
    "Überdeckung c": "[Betonüberdeckung:Sg] c",
    "Überdeckung c_nom": "[Betonüberdeckung:Sg] c_nom",
    "Überdeckung oben": "[Betonüberdeckung:Sg] at top",
    "Überdeckung unten": "[Betonüberdeckung:Sg] at bottom",
    (
        "Überdeckungen und Lagen ergeben zusammen {stapel:g} mm – mehr als die Dicke h = "
        "{eintrag.h:g} mm; die oberen und unteren Lagen kreuzten sich."):
        (
            "Covers and layers add up to {stapel:g} mm – more than the thickness h = {eintrag.h:g}"
            " mm; the top and bottom layers would cross."),
    "überschriebener Wert": "overridden value",
    (
        "η_a = {self.eta_a:g} liegt über {self.grundlage.eta_grenze:g}, dem Grenzwert für "
        "«{self.grundlage.beschriftung}» ({self.grundlage.referenz})."):
        (
            "η_a = {self.eta_a:g} is above {self.grundlage.eta_grenze:g}, the limit for "
            "“{self.grundlage.beschriftung}” ({self.grundlage.referenz})."),
    (
        "η_a,tr = {self.eta_tr:g} liegt über {berechnung.eta_grenze:g}, dem Grenzwert für einen "
        "gerechneten Widerstand ({berechnung.referenz}); quer wird er immer gerechnet."):
        (
            "η_a,tr = {self.eta_tr:g} is above {berechnung.eta_grenze:g}, the limit for a "
            "calculated [Widerstand:sg] ({berechnung.referenz}); laterally it is always "
            "calculated."),
    "⌀ der Stäbe": "⌀ of the bars",
    "⌀ der Wendel": "⌀ of the spiral",
    (
        "die Platte ist mit h = {h:g} mm zu dünn – Überdeckung und Stäbe brauchen im Mittel "
        "{tiefe} mm, d wäre {d_h} mm. Sie muss dicker sein als {tiefe} mm."):
        (
            "the [Platte:sg] is too thin with h = {h:g} mm – cover and bars need {tiefe} mm on "
            "average, d would be {d_h} mm. It must be thicker than {tiefe} mm."),
    (
        "Bereich {kennung} ist mit h = {h:g} mm zu dünn – Überdeckung und Stäbe brauchen im Mittel"
        " {tiefe} mm, d wäre {d_h} mm. Er muss dicker sein als {tiefe} mm."):
        (
            "Region {kennung} is too thin with h = {h:g} mm – cover and bars need {tiefe} mm on "
            "average, d would be {d_h} mm. It must be thicker than {tiefe} mm."),
    "Lager|mehrzahl": "[Auflager:Pl]",
    "Linienlager|mehrzahl": "Line [Auflager:pl]",
    "Träger|mehrzahl": "[Träger:Pl]",
    "Anker|mehrzahl": "[Anker:Pl]",
    "Suchraster|mehrzahl": "Search grids",
    "Grundwasserspiegel|mehrzahl": "[Grundwasserspiegel:Pl]",
    "{namen}: eine Analyse rechnet eine Blechverbunddecke – die übrigen löschen.":
        "{namen}: one analysis computes one [Blechverbunddecke:sg] – delete the others.",
    "Knicken, Verformung (e_2d)": "[Knicken:Sg], [Verformung:sg] (e_2d)",
    "Knicken, Widerstand (N_Rd)": "[Knicken:Sg], [Widerstand:sg] (N_Rd)",
    "Platte «{bauteil.name}»": "[Platte:Sg] “{bauteil.name}”",
    "Querschnitt '{name}', E_eq": "[Querschnitt:Sg] “{name}”, E_eq",
    "Querschnitt «{q.name}»: {grund}": "[Querschnitt:Sg] “{q.name}”: {grund}",
    "Schicht '{name}'": "Layer “{name}”",
    "Tragsicherheit, Rechenwahl": "[Tragsicherheit:Sg], [Berechnung:sg] options",
}
