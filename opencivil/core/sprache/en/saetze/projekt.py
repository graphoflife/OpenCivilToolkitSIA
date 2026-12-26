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
    (
        "der Fuss liegt in {fuss:g} m, die Schichten reichen bis {bis:g} m – unter dem Fuss fehlt "
        "noch Boden, der ihn trägt."):
        (
            "the toe is at {fuss:g} m, the layers reach down to {bis:g} m – below the toe there is"
            " still no [Boden:sg] to carry it."),
    (
        "der Querschnitt «{q.name}» nimmt eine {welche}, die es nicht mehr gibt – eine andere "
        "wählen."):
        (
            "the [Querschnitt:sg] “{q.name}” uses a {welche} that no longer exists – select "
            "another one."),
    "der Querschnitt «{q.name}»: {grund.args[0]}":
        "the [Querschnitt:sg] “{q.name}”: {grund.args[0]}",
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
    "die Wand t = {self.t_r:g} mm ist zu dick für ein Rohr mit d_a = {self.d_a:g} mm.":
        "the [Wand:sg] t = {self.t_r:g} mm is too thick for [Rohr:a] with d_a = {self.d_a:g} mm.",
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
    (
        "Acht Geschosse auf einem Kern aus einer Winkelwand, deren y und z keine Hauptachsen sind "
        "– ein grauer Hinweis sagt es. In y schwingt der Turm so langsam, dass das "
        "Ersatzkraftverfahren nicht mehr gilt."):
        (
            "Eight [Geschoss:pl] on [Kern:a] made of an L-shaped [Wand:sg] whose y and z are not "
            "principal [Achse:pl] – a grey [Hinweis:sg] says so. In y the tower oscillates so "
            "slowly that the [Ersatzkraftverfahren:sg] no longer applies."),
    "Alle Nachweise": "All [Nachweis:pl]",
    "Alles einmal": "Everything at once",
    "Am Hang": "On [Böschung:a]",
    "Baugrube": "Excavation pit",
    "Beispiel 17.12": "[Beispiel:Sg] 17.12",
    (
        "Beispiele hat jede App ausser den Materialien – eine Liste '{liste}' gibt es dafür nicht."
        " Möglich sind: {listen}."):
        (
            "Every app except the [Material:pl] has [Beispiel:pl] – there is no list “{liste}” for"
            " them. Possible values: {listen}."),
    "Beweglich": "Movable",
    "Damm": "Embankment",
    (
        "Das Beispiel braucht {name} – im Projekt heisst schon ein anderes Material so. "
        "Umbenennen, dann geht es."):
        (
            "The [Beispiel:sg] needs {name} – in the [Projekt:sg], another [Material:sg] already "
            "has that name. Rename it, then it works."),
    (
        "Das Beispiel der Tabelle 8.4 aus dem Buch von Lang, Huder, Amann und Puzrin: ein starres "
        "Bauwerk 15 × 8 m auf Kiessand über Ton. Mit 20 mm zulässiger Setzung geht es knapp nicht "
        "auf."):
        (
            "The [Beispiel:sg] of Table 8.4 from the book by Lang, Huder, Amann and Puzrin: a "
            "rigid [Tragwerk:sg] 15 × 8 m on sandy gravel over clay. With 20 mm permissible "
            "[Setzung:sg] it is just not satisfied."),
    "Das Beispiel «{titel}» braucht zwei Einträge der App {app} – ihre Sandbox fasst nur einen.":
        (
            "The [Beispiel:sg] “{titel}” needs two [Eintrag:pl] of the app {app} – its sandbox "
            "holds only one."),
    (
        "Das Ende einer Wand von 250 mm: ohne Durchstanzbewehrung geht es nicht auf. Stufe 2 "
        "rechnet hier wie Stufe 1, und einen Vorschlag für die Bewehrung gibt es noch nicht."):
        (
            "The end of a 250 mm [Wand:sg]: without [Durchstanzbewehrung:sg] it is not satisfied. "
            "Level 2 calculates here like Level 1, and there is no proposal for the [Bewehrung:sg]"
            " yet."),
    (
        "Der Hang aus Beispiel 17.12 des Buchs von Lang, Huder, Amann und Puzrin, nach Fellenius; "
        "F mit charakteristischen Werten steht zur Auskunft unter dem Nachweis. Ein Suchraster "
        "findet einen ungünstigeren Kreis."):
        (
            "The [Böschung:sg] from [Beispiel:sg] 17.12 of the book by Lang, Huder, Amann and "
            "Puzrin, per Fellenius; F with [charakteristischer Wert:pl] is shown for information "
            "below the [Nachweis:sg]. A search grid finds a less favourable circle."),
    (
        "Die Ecke zweier Wände von 250 mm: ohne Durchstanzbewehrung geht es nicht auf. Stufe 2 "
        "rechnet hier wie Stufe 1, und einen Vorschlag für die Bewehrung gibt es noch nicht."):
        (
            "The [Ecke:sg] of two 250 mm [Wand:pl]: without [Durchstanzbewehrung:sg] it is not "
            "satisfied. Level 2 calculates here like Level 1, and there is no proposal for the "
            "[Bewehrung:sg] yet."),
    (
        "Die Tragsicherheit mit dem Spannungsblock 0.85·x. Eine Einwirkung hält das Moment fest: "
        "die Probe zeigt dann, wie weit die Normalkraft noch wachsen darf. Die Stahlspannung von "
        "Hand, das Knicken einer Wand."):
        (
            "The [Tragsicherheit:sg] with the [Spannungsblock:sg] 0.85·x. One [Einwirkung:sg] "
            "keeps the [Moment:sg] fixed: the check then shows how far the [Normalkraft:sg] may "
            "still grow. The steel [Spannung:sg] by hand, the [Knicken:sg] of a [Wand:sg]."),
    (
        "Die unendlich lange Böschung aus Kap. 9.1.8 des Buchs: das Wasser strömt hangparallel bis"
        " zur Oberfläche, und mit Bemessungswerten geht sie nicht auf."):
        (
            "The infinitely long [Böschung:sg] from Ch. 9.1.8 of the book: the water flows "
            "parallel to the [Böschung:sg] up to the surface, and with [Bemessungswert:pl] it is "
            "not satisfied."),
    (
        "Dieselbe Platte nach der FEM im Netz von 0.5 m, ein Träger 300 mm unter der Platte: jedes"
        " Bild der Platte, auch die Durchbiegung, ein Schnitt quer durch die Felder und M und V "
        "eines Trägers."):
        (
            "The same [Platte:sg] by FEM with a 0.5 m mesh, [Träger:a] reaching 300 mm below the "
            "[Platte:sg]: every plot of the [Platte:sg], including the [Durchbiegung:sg], a "
            "[Schnitt:sg] across the [Feld:pl] and M and V of [Träger:a]."),
    (
        "Dieselbe Wand nach dem Verfahren SIMP im Netz von 0.2 m: «Fachwerk suchen» verteilt das "
        "Material zur steifsten Form, und daraus liest das Werkzeug ein Fachwerk."):
        (
            "The same [Wand:sg] by the SIMP [Verfahren:sg] with a 0.2 m mesh: “Find [Fachwerk:sg]”"
            " distributes the [Material:sg] into the stiffest shape, and from it the tool reads "
            "[Fachwerk:a]."),
    (
        "Drainiert mit Kohäsion, geneigter Sohle, geneigtem Gelände, einer Auflast und dem Wasser "
        "im Gleitkörper. Die steile Kombination ist so schräg, dass ein Faktor der Lastneigung "
        "unter null fiele: dort gehen Grundbruch und Gleiten nicht auf."):
        (
            "Drained, with [Kohäsion:sg], an inclined [Fundamentsohle:sg], inclined terrain, "
            "[Auflast:a] and the water in the [Gleitkörper:sg]. The steep combination is so "
            "oblique that a [Last:sg] inclination factor would fall below zero: there, "
            "[Grundbruch:sg] and [Gleiten:sg] are not satisfied."),
    "Durchlaufträger": "[Durchlaufträger:Sg]",
    (
        "Ein Balken 300 × 600 mm über drei Felder von 5, 6 und 5 m. Das Eigengewicht rechnet das "
        "System selbst, die Auflast liegt auf allen Feldern, die Nutzlast nur auf dem mittleren. "
        "Kombiniert in Tragsicherheit und Gebrauch: Momente, Querkräfte, Lagerkräfte und die "
        "Durchbiegung."):
        (
            "[Balken:A] 300 × 600 mm over three [Feld:pl] of 5, 6 and 5 m. The system calculates "
            "the [Eigengewicht:sg] itself, the [Auflast:sg] acts on all [Feld:pl], the "
            "[Nutzlast:sg] only on the middle one. Combined for [Tragsicherheit:sg] and "
            "[Gebrauchstauglichkeit:sg]: [Moment:pl], [Querkraft:pl], [Auflagerkraft:pl] and the "
            "[Durchbiegung:sg]."),
    "Ein Beispiel «{schluessel}» gibt es hier nicht.":
        "There is no [Beispiel:sg] “{schluessel}” here.",
    (
        "Ein Bohrpfahl im Kies, das Grundwasser teilt eine Schicht. Sein Fuss schert örtlich ab, "
        "in der Moräne liegt K über K_0, und er wird auch gezogen und am frei drehbaren Kopf quer "
        "und mit einem Moment belastet."):
        (
            "[Bohrpfahl:A] in gravel; the [Grundwasser:sg] splits a layer. Its base fails locally "
            "in [Schub:sg], in the moraine K lies above K_0, and it is also pulled, and loaded at "
            "its freely rotating head laterally and with [Moment:a]."),
    (
        "Ein Bohrpfahl ⌀1200 im Ton, undrainiert an Mantel und Fuss, der Kopf eingespannt. Auf "
        "Druck geht er nicht auf."):
        (
            "[Bohrpfahl:A] ⌀1200 in clay, undrained along shaft and base, the head fixed. Under "
            "compression it is not satisfied."),
    (
        "Ein Bohrpfahl ⌀900, 12 m lang, durch eine Auffüllung, die nicht trägt, und Kies bis in "
        "die Moräne, am Kopf auch quer belastet. Erfüllt."):
        (
            "[Bohrpfahl:A] ⌀900, 12 m long, through fill that carries nothing and gravel into the "
            "moraine, also loaded laterally at the head. Satisfied."),
    "Ein Diagramm mit dem Modul «zeichnen»: Linie, Achsen, Gitter und Legende, ohne Download.":
        (
            "[Diagramm:A] with the module “zeichnen”: line, [Achse:pl], grid and legend, without "
            "download."),
    (
        "Ein Fundament 1.5 × 1.5 m, das Grundwasser über der Sohle: unter Wasser wiegt der Boden "
        "weniger, und der Grundbruch geht nicht auf."):
        (
            "[Fundament:A] 1.5 × 1.5 m, the [Grundwasser:sg] above the [Fundamentsohle:sg]: under "
            "water the [Boden:sg] weighs less, and the [Grundbruch:sg] check is not satisfied."),
    (
        "Ein Fundament 2.0 × 2.5 m, 1.2 m tief in drainiertem Boden mit φ'_k = 32°, das "
        "Grundwasser tiefer als der Gleitkörper. Erfüllt."):
        (
            "[Fundament:A] 2.0 × 2.5 m, 1.2 m deep in drained [Boden:sg] with φ'_k = 32°, the "
            "[Grundwasser:sg] deeper than the [Gleitkörper:sg]. Satisfied."),
    (
        "Ein Fundament 2.0 × 2.5 m: bis zur Sohle 1.2 m Aushub – so weit belastet es den Boden "
        "wieder –, der Rest der Pressung belastet ihn zum ersten Mal. Unter dem Kies ein weicher "
        "Silt, darunter Moräne."):
        (
            "[Fundament:A] 2.0 × 2.5 m: 1.2 m of excavation down to the [Fundamentsohle:sg] – up "
            "to that amount it reloads the [Boden:sg] –, the rest of the contact pressure is first "
            "loading. Below the gravel a soft silt, below that moraine."),
    "Ein Gebäude, dessen Dach noch keinen Kern hat: statt zu rechnen sagt es, was fehlt.":
        (
            "[Gebäude:A] whose [Dach:sg] has no [Kern:sg] yet: instead of calculating, it says what is "
            "missing."),
    (
        "Ein HEA 300 aus S460 unter einer Betonplatte 1500 × 120 mm, Beton auch zwischen den "
        "Flanschen, nach SIA 264. Im Feld plastisch und schief, an der Stütze mit gezogenem "
        "Betonstahl, dazu reiner Zug, reiner Druck und ein Druck über dem Widerstand, der nicht "
        "aufgeht. Bei Druck mit Biegung liegt x_p/h über 0.4: dort rechnet das Werkzeug den "
        "Biegewiderstand nicht, der Fall bleibt grau."):
        (
            "An HEA 300 of S460 below a [Beton:sg] [Platte:sg] 1500 × 120 mm, [Beton:sg] also "
            "between the [Flansch:pl], to SIA 264. In the [Feld:sg] plastic and biaxial, at the "
            "[Stütze:sg] with [Betonstahl:sg] in tension, plus pure tension, pure compression and "
            "a compression above the [Widerstand:sg], which is not satisfied. Under compression "
            "with [Biegung:sg], x_p/h exceeds 0.4: there the tool does not calculate the "
            "[Biegewiderstand:sg], and the case stays grey."),
    (
        "Ein HEB 300 aus S355, ganz einbetoniert in 500 × 500 mm, mit vier ⌀20 in den Ecken: "
        "Knicken einachsig, zweiachsig und zentrisch, um y gehalten – und Fälle, die grau bleiben,"
        " weil die Stütze zu schlank ist, oder die ausknicken."):
        (
            "An HEB 300 of S355, fully encased in 500 × 500 mm, with four ⌀20 in the [Ecke:pl]: "
            "[Knicken:sg] uniaxial, biaxial and concentric, restrained about y – and cases that "
            "stay grey because the [Stütze:sg] is too slender, or that buckle."),
    (
        "Ein Hang 1 : 1.5 im Erdbeben, nach Fellenius, mit Verkehr auf der Krone: vier Lastfälle, "
        "ein Kreis und ein Polygon."):
        (
            "[Böschung:A] 1 : 1.5 in [Erdbeben:a], per Fellenius, with traffic on the crest: four "
            "[Lastfall:pl], one circle and one polygon."),
    (
        "Ein Hang 1 : 2 über einer Tonschicht, das Grundwasser auf der Höhe des Fusses. Ein "
        "Gleitkreis und ein Gleitpolygon von Hand, dazu ein Suchraster: es findet einen "
        "ungünstigeren Kreis und von ihm aus ein Gleitpolygon nach Janbu tiefer im Ton."):
        (
            "[Böschung:A] 1 : 2 above a clay layer, the [Grundwasser:sg] at the level of the toe. "
            "A slip circle and a slip polygon by hand, plus a search grid: it finds a less "
            "favourable circle and, starting from it, a slip polygon per Janbu deeper in the clay."),
    (
        "Ein IPE 400 aus S355 unter einer Platte 2000 × 150 mm, verbunden mit Kopfbolzendübeln: im"
        " Feld teilverdübelt, mit zu wenig Dübeln nicht erfüllt, an der Stütze voll verdübelt. "
        "Dazu der Schubfluss in zwei Schnitten – längs der Oberkante des Profils ist er die Kraft,"
        " die die Dübel je Meter tragen. Grau bleiben zwei Fälle, denen die Zahl der Dübel oder "
        "L_e fehlt, und der Nachweis als Verbundstütze: einen Träger unter einer Platte rechnet "
        "das Werkzeug nicht als Stütze."):
        (
            "An IPE 400 of S355 below a [Platte:sg] 2000 × 150 mm, connected with headed studs: in"
            " the [Feld:sg] with partial [Verdübelung:sg], not satisfied with too few [Dübel:pl], "
            "at the [Stütze:sg] with full [Verdübelung:sg]. Plus the [Schubfluss:sg] in two "
            "[Schnitt:pl] – along the top of the [Profil:sg] it is the force the [Dübel:pl] carry "
            "per metre. Two cases stay grey because the number of [Dübel:pl] or L_e is missing, "
            "and so does the [Nachweis:sg] as [Verbundstütze:a]: the tool does not calculate "
            "[Träger:a] below a [Platte:sg] as [Stütze:a]."),
    (
        "Ein IPE 600 aus S355 nach SIA 263 in jeder Querschnittsklasse: im Feld plastisch und "
        "schief, mit einer Querkraft, die dem Steg Fläche nimmt; mit mehr Druck elastisch und am "
        "wirksamen Querschnitt. Dazu Knicken und Kippen, einmal seitlich gehalten."):
        (
            "An IPE 600 of S355 to SIA 263 in every [Querschnitt:sg] class: in the [Feld:sg] "
            "plastic and biaxial, with [Querkraft:a] that takes area away from the [Steg:sg]; with"
            " more compression elastic and on the effective [Querschnitt:sg]. Plus [Knicken:sg] "
            "and [Kippen:sg], once restrained laterally."),
    (
        "Ein Kasten 800 × 600 mm mit Aussparung und Bewehrung jeder Art: Stablinien nach Teilung "
        "und nach Anzahl, eine verschmierte Fläche und ein einzelner Stab. Vier Schubwände tragen "
        "Torsion; dazu schiefe Biegung und Längszug mit dem Spannungsblock, jeder "
        "Gebrauchsnachweis bei erhöhter Anforderung und drei Spannung-Dehnung-Analysen. «Aus dem "
        "Balkensystem» nimmt die massgebenden Stellen eines Rahmens im Raum als weitere Lastfälle."
        " Im Feld geht die Biegung nicht auf: Querkraft und Torsion ziehen den Kasten längs."):
        (
            "A box 800 × 600 mm with [Aussparung:a] and [Bewehrung:sg] of every kind: bar lines by"
            " [Teilung:sg] and by number, a smeared area and a single bar. Four [Schubwand:pl] "
            "carry [Torsion:sg]; plus biaxial [Biegung:sg] and longitudinal tension with the "
            "[Spannungsblock:sg], every [Gebrauchstauglichkeit:sg] check at increased requirements"
            " and three [Spannung:sg]-[Dehnung:sg] analyses. “From the [Balkensystem:sg]” takes "
            "the governing locations of a 3D [Rahmen:sg] as additional [Lastfall:pl]. In the "
            "[Feld:sg] the [Biegung:sg] is not satisfied: [Querkraft:sg] and [Torsion:sg] pull the"
            " box lengthwise."),
    (
        "Ein Mikropfahl mit Rohr, sein Widerstand aus einem statischen Versuch: ohne Schichten und"
        " darum ohne Steifigkeit, mit Abrostung und η_i über dem Regelwert."):
        (
            "[Mikropfahl:A] with a [Rohr:sg], its [Widerstand:sg] from a static test: without "
            "layers and therefore without [Steifigkeit:sg], with [Abrostung:sg] and η_i above the "
            "usual value."),
    (
        "Ein Mikropfahl mit Vollstab, die Mantelreibung aus dem geotechnischen Bericht, der "
        "Spitzendruck eingegeben. Schon leicht quer belastet trägt er nicht: ein gezogener Stab "
        "hält quer wenig."):
        (
            "[Mikropfahl:A] with a solid bar, the [Mantelreibung:sg] from the geotechnical "
            "[Bericht:sg], the [Spitzendruck:sg] entered. Even when slightly loaded laterally, it "
            "does not carry: a bar in tension resists little laterally."),
    (
        "Ein Pfeiler 1.5 × 2.6 m, 150 mm, am Kopf eingespannt und am Fuss gelenkig, 15 mm neben "
        "der Mitte."):
        (
            "[Pfeiler:A] 1.5 × 2.6 m, 150 mm, fixed at the top and pinned at the base, loaded 15 "
            "mm off centre."),
    (
        "Ein Rechteck 160 × 400 mm aus GL24h in Feuchteklasse 2 nach SIA 265: Zug, Druck und "
        "Biegung, Querkraft in beiden Richtungen mit Torsion, eine stossartige Last und der "
        "Beiwert der Höhe. Dazu Knicken und Kippen eines Stabs."):
        (
            "A rectangle 160 × 400 mm of GL24h in [Feuchteklasse:sg] 2 to SIA 265: tension, "
            "compression and [Biegung:sg], [Querkraft:sg] in both directions with [Torsion:sg], an"
            " impact [Last:sg] and the depth factor. Plus [Knicken:sg] and [Kippen:sg] of a "
            "[Stab:sg]."),
    (
        "Ein Rundrohr 219.1 × 8 aus S355, gefüllt mit Beton und vier ⌀16: im Rohr zählt der Beton "
        "ganz, nicht nur zu 85 %. Knicken unter Druck und Biegung."):
        (
            "A circular [Rohr:sg] 219.1 × 8 of S355, filled with [Beton:sg] and four ⌀16: inside "
            "the [Rohr:sg] the [Beton:sg] counts fully, not just at 85 %. [Knicken:Sg] under "
            "compression and [Biegung:sg]."),
    "Ein Streifen 2 × 20 m, das Grundwasser auf der Höhe der Sohle.":
        (
            "A strip [Fundament:sg] 2 × 20 m, the [Grundwasser:sg] at the level of the "
            "[Fundamentsohle:sg]."),
    (
        "Ein Träger 400 × 800 mm mit drei Spanngliedern aus Y1860: vier Litzen im Verbund, eines "
        "ohne Verbund mit eingegebener Fläche und eigenen Faktoren der Vorspannung, zwei schlaffe "
        "mit Restfestigkeit. Am Auflager trägt das um 5° geneigte Glied die Querkraft mit, das um "
        "−4° geneigte wirkt ihr entgegen. Bei der Duktilität gilt die Regel über x/d nicht, wo "
        "Spannstahl in der Zugzone liegt, unten und links. Nach rechts zieht nur Betonstahl: dort "
        "geht x/d = 0.49 über die Grenze 0.35."):
        (
            "[Träger:A] 400 × 800 mm with three [Spannglied:pl] of Y1860: four bonded [Litze:pl], "
            "one unbonded with an entered area and its own [Vorspannung:sg] factors, two "
            "unstressed ones with residual strength. At the [Auflager:sg] the [Spannglied:sg] "
            "inclined at 5° helps carry the [Querkraft:sg], the one inclined at −4° acts against "
            "it. For [Duktilität:sg], the rule on x/d does not apply where [Spannstahl:sg] lies in"
            " the tension zone, at the bottom and on the left. Towards the right only "
            "[Betonstahl:sg] is in tension: there x/d = 0.49 exceeds the limit 0.35."),
    (
        "Ein Träger als Balkensystem in Python: rechnen, die Momentenlinie aus dem Verlauf "
        "zeichnen und gegen q·L²/8 prüfen."):
        (
            "[Träger:A] as [Balkensystem:a] in Python: calculate, plot the [Biegemoment:sg] curve "
            "from the distribution and check it against q·L²/8."),
    (
        "Ein Träger auf zwei Rollen: nichts hält ihn waagrecht. Statt Zahlen sagt das System, was "
        "ihm fehlt."):
        (
            "[Träger:A] on two rollers: nothing holds it horizontally. Instead of numbers, the "
            "system says what it is missing."),
    "Ein Ufer 1 : 3: der See wird rasch von 7 m auf 1 m abgesenkt.":
        "A bank 1 : 3: the lake is rapidly drawn down from 7 m to 1 m.",
    (
        "Ein Unterzug 300 × 600 mm, gezeichnet. Vier Schubwände auf der Bügelachse schliessen eine"
        " Zelle, so trägt er Torsion; jede Wand kreuzt einen Schenkel des Bügels. Ein Lastfall mit"
        " Biegung, Querkraft und Torsion."):
        (
            "A downstand [Balken:sg] 300 × 600 mm, drawn. Four [Schubwand:pl] on the [Bügel:sg] "
            "[Achse:sg] close a cell, so it carries [Torsion:sg]; each [Wand:sg] crosses a leg of "
            "the [Bügel:sg]. One [Lastfall:sg] with [Biegung:sg], [Querkraft:sg] and [Torsion:sg]."),
    "Ein schlaffer Damm 6 × 40 m auf Auffüllung, Seeton und Ton, mit Wiederbelastung.":
        "A flexible embankment 6 × 40 m on fill, lake clay and clay, with reloading.",
    (
        "Eine Baugrube, 6 m tief, mit einer Wand und einem vorgespannten Anker, dahinter eine "
        "Last. Wand und Anker halten im Gleitkreis mit."):
        (
            "An excavation pit, 6 m deep, with [Wand:a] and a prestressed [Anker:sg], behind them "
            "[Last:a]. [Wand:Sg] and [Anker:sg] help resist in the slip circle."),
    (
        "Eine Decke auf einem Profilblech SE 350 G unter 140 mm Beton, das Endfeld einer "
        "durchlaufenden Decke: im Feld Biegung, Querkraft und Längsschub. An der Stütze trägt ohne"
        " Betonstahl nichts den Zug."):
        (
            "[Decke:A] on profiled sheeting SE 350 G under 140 mm of [Beton:sg], the end [Feld:sg]"
            " of a continuous [Decke:sg]: in the [Feld:sg] [Biegung:sg], [Querkraft:sg] and "
            "[Längsschub:sg]. At the [Stütze:sg], without [Betonstahl:sg] nothing carries the "
            "tension."),
    (
        "Eine Decke von 200 mm auf hinterschnittenen Rippen, oben ⌀10 alle 150 mm, ein Innenfeld "
        "unter zwei Einzellasten. An der Stütze trägt der Betonstahl; ein Fall mit Biegung um z "
        "zeigt, dass die Decke nur in einer Richtung trägt. Die Querkraft bleibt grau: so hohe "
        "Rippen rechnet das Werkzeug dafür noch nicht."):
        (
            "[Decke:A] of 200 mm on re-entrant [Rippe:pl], ⌀10 at 150 mm on top, an interior "
            "[Feld:sg] under two [Einzellast:pl]. At the [Stütze:sg] the [Betonstahl:sg] carries; "
            "a case with [Biegung:sg] about z shows that the [Decke:sg] carries in one direction "
            "only. The [Querkraft:sg] stays grey: the tool does not yet calculate such deep "
            "[Rippe:pl] for it."),
    (
        "Eine Decke von 300 mm aus C30/37 und B500B: die Bewehrung in y aussen, die in x innen, "
        "mit einer Zulage in der zweiten Lage. Drei Einwirkungen – im Feld, im Feld mit Druck und "
        "über der Stütze – und die Durchbiegung im Feld. Alles erfüllt."):
        (
            "[Decke:A] of 300 mm in C30/37 and B500B: the [Bewehrung:sg] in y on the outside, that"
            " in x on the inside, with [Zulage:a] in the second layer. Three [Einwirkung:pl] – in "
            "the [Feld:sg], in the [Feld:sg] with compression and over the [Stütze:sg] – and the "
            "[Durchbiegung:sg] in the [Feld:sg]. All satisfied."),
    (
        "Eine Eckstütze, die ohne Durchstanzbewehrung aufgeht; die Randstreifen reichen bis zum "
        "zweiten Rand."):
        (
            "[Ecke:A] [Stütze:sg] that needs no [Durchstanzbewehrung:sg]; the [Rand:sg] strips "
            "reach the second [Rand:sg]."),
    (
        "Eine Einwirkung mit viel Druck, deren Erfüllungsgrad am kürzesten Abstand zur Linie des "
        "Widerstands gemessen wird. Dazu ⌀40 in y unter der x-Bewehrung: die x-Bewehrung liegt so "
        "hoch, dass sie nicht mehr fliesst."):
        (
            "[Einwirkung:A] with a lot of compression, whose [Erfüllungsgrad:sg] is measured at "
            "the shortest distance to the [Widerstand:sg] line. Plus ⌀40 in y below the "
            "x-[Bewehrung:sg]: the x-[Bewehrung:sg] lies so high that it no longer yields."),
    (
        "Eine Innenstütze 400 × 400 mm mit 900 kN und einer Flächenlast: ohne Durchstanzbewehrung "
        "geht es nicht, das Werkzeug schlägt Leisten vor."):
        (
            "An interior [Stütze:sg] 400 × 400 mm with 900 kN and [Flächenlast:a]: without "
            "[Durchstanzbewehrung:sg] it does not work, and the tool proposes rails."),
    (
        "Eine Innenstütze mit 1000 kN: so viel, dass Leisten allein nicht reichen und es einen "
        "Stahlpilz braucht."):
        (
            "An interior [Stütze:sg] with 1000 kN: so much that rails alone are not enough and "
            "[Stahlpilz:a] is needed."),
    (
        "Eine Innenstütze unter einer Platte von 240 mm mit einem Stützenkopf 1200 × 1200 mm von "
        "320 mm: gerechnet an der Stütze mit der Dicke des Kopfs und an seiner Kante mit der der "
        "Platte, je mit eigenem Urteil. Ohne den Kopf bräuchte die Stütze Durchstanzbewehrung."):
        (
            "An interior [Stütze:sg] under a 240 mm [Platte:sg] with a [Stütze:sg] head 1200 × "
            "1200 mm, 320 mm thick: calculated at the [Stütze:sg] with the thickness of the head "
            "and at its [Kante:sg] with that of the [Platte:sg], each with its own verdict. "
            "Without the head, the [Stütze:sg] would need [Durchstanzbewehrung:sg]."),
    (
        "Eine Kellerwand 2 × 2.6 m, 150 mm: die Decke liegt 45 mm neben der Mitte, und der Hang "
        "schiebt das Haus ständig in ihrer Ebene, mit hoher Anforderung an die Verformung. Der "
        "Schub am Fuss geht nicht auf, und im Gebrauch reisst sie etwas zu weit auf."):
        (
            "A basement [Wand:sg] 2 × 2.6 m, 150 mm: the [Decke:sg] rests 45 mm off centre, and "
            "the hillside pushes the house permanently in its plane, with high requirements on "
            "[Verformung:sg]. The [Schub:sg] at the base is not satisfied, and in service its "
            "[Riss:pl] open slightly too wide."),
    (
        "Eine Platte 9 × 5.5 m auf einer Wand und drei Stützen, mit Trägern in zwei Stufen, nach "
        "der Streifenmethode mit festen 30 % in x. Eine Last von 18.6 kN/m² samt Eigengewicht; "
        "dazu m_x, m_y, die Lagerkräfte und M und V des Trägers, der auf den anderen liegt."):
        (
            "[Platte:A] 9 × 5.5 m on [Wand:a] and three [Stütze:pl], with [Träger:pl] in two "
            "tiers, by the strip [Verfahren:sg] with a fixed 30 % in x. [Last:A] of 18.6 kN/m² "
            "including [Eigengewicht:sg]; plus m_x, m_y, the [Auflagerkraft:pl] and M and V of the"
            " [Träger:sg] resting on the others."),
    (
        "Eine Platte als Streifen von 500 mm: M und N gelten je Streifen, V je Meter. Die "
        "Bewehrung in x liegt aussen, die Querkraft trägt ohne Bügel. Im Feld geht sie nicht auf, "
        "die Durchbiegung auch nicht, und unter Dauerlast fliesst der Stahl – so sieht aus, was "
        "nicht erfüllt ist."):
        (
            "[Platte:A] as a 500 mm strip: M and N apply per strip, V per metre. The "
            "[Bewehrung:sg] in x lies on the outside, the [Querkraft:sg] is carried without "
            "[Bügel:pl]. In the [Feld:sg] it is not satisfied, nor is the [Durchbiegung:sg], and "
            "under sustained [Last:sg] the steel yields – this is what “not satisfied” looks like."),
    (
        "Eine Platte ganz in Python: Projekt, Materialien und Einwirkungen anlegen, rechnen, die "
        "Zusammenfassung drucken und jeden Erfüllungsgrad einzeln lesen."):
        (
            "[Platte:A] entirely in Python: create the [Projekt:sg], [Material:pl] and "
            "[Einwirkung:pl], calculate, print the summary and read each [Erfüllungsgrad:sg] "
            "individually."),
    "Eine Platte rechnen": "Calculating [Platte:a]",
    (
        "Eine Rundstütze ⌀450 am Rand einer Platte von 300 mm, k_e aus der Exzentrizität statt aus"
        " der Näherung."):
        (
            "A circular [Stütze:sg] ⌀450 at the [Rand:sg] of a 300 mm [Platte:sg], k_e from the "
            "[Ausmitte:sg] instead of the [Näherung:sg]."),
    (
        "Eine Stütze 400 × 400 mm, einachsig gerechnet, mit charakteristischen Werten: Druck und "
        "Zug, Knicken nach unten und zur Seite mit Kriechen, eine Analyse aus vorgegebenen "
        "Randdehnungen und die Biegesteifigkeit unter Druck."):
        (
            "[Stütze:A] 400 × 400 mm, calculated uniaxially, with [charakteristischer Wert:pl]: "
            "compression and tension, [Knicken:sg] downwards and sideways with [Kriechen:sg], an "
            "analysis from given [Rand:sg] [Dehnung:pl] and the [Biegesteifigkeit:sg] under "
            "compression."),
    (
        "Eine Wand 6 × 2.7 m aus Kalksandstein, 175 mm, mit einer Türe und zwei Fenstern, über "
        "ihnen ein Betonsturz und ein vorfabrizierter. Die Decke liegt 20 mm ausmittig auf; Wind "
        "in der Ebene und quer, Erdbeben quer zur Wand. Sie trennt zwei Brandabschnitte mit REI "
        "60. Im Erdbeben ist die Normalkraft in zwei Pfeilern etwas zu hoch."):
        (
            "[Wand:A] 6 × 2.7 m of calcium silicate brick, 175 mm, with a door and two windows, "
            "above them a [Beton:sg] [Sturz:sg] and a precast one. The [Decke:sg] rests 20 mm "
            "eccentrically; [Wind:sg] in-plane and out-of-plane, [Erdbeben:sg] out-of-plane. It "
            "separates two [Brand:sg] compartments with REI 60. In the [Erdbeben:sg] the "
            "[Normalkraft:sg] in two [Pfeiler:pl] is slightly too high."),
    (
        "Eine Wand zwischen zwei Querwänden: den Wind trägt sie auch über ein waagrechtes Gewölbe."
        " Als Aussenwand liegt die Decke nur auf 125 mm ihrer Dicke."):
        (
            "[Wand:A] between two transverse [Wand:pl]: it also carries the [Wind:sg] through a "
            "horizontal [Gewölbe:sg]. As it is an external [Wand:sg], the [Decke:sg] bears on only"
            " 125 mm of its thickness."),
    (
        "Eine Wandscheibe 6 × 3 m mit einer Türe, links fest, rechts auf Rollen, oben zwei Lasten,"
        " eine schräg. «Fachwerk suchen» findet im Raster von 1 m das leichteste Fachwerk – Runde "
        "um Runde, zum Zusehen."):
        (
            "[Wand:A] [Scheibe:sg] 6 × 3 m with a door, fixed on the left, on rollers on the "
            "right, two [Last:pl] on top, one of them inclined. “Find [Fachwerk:sg]” finds the "
            "lightest [Fachwerk:sg] in a 1 m grid – round by round, for you to watch."),
    (
        "Eine kleine Studie: dieselbe Decke in sieben Dicken rechnen, den kleinsten Erfüllungsgrad"
        " zeichnen und sagen, ab welcher Dicke alles aufgeht."):
        (
            "A small study: calculate the same [Decke:sg] in seven thicknesses, plot the smallest "
            "[Erfüllungsgrad:sg] and say from which thickness on everything is satisfied."),
    (
        "Eine lange Ovalstütze 1200 × 300 mm in einer Bodenplatte von 400 mm, Stufe 3 mit Momenten"
        " von Hand und eine Aussparung neben der Ecke."):
        (
            "A long oval [Stütze:sg] 1200 × 300 mm in a 400 mm base [Platte:sg], level 3 with "
            "[Moment:pl] by hand and [Aussparung:a] next to the [Ecke:sg]."),
    "Eine unendlich lange Böschung im Erdbeben, das Wasser hangparallel 1.5 m unter dem Gelände.":
        (
            "An infinitely long [Böschung:sg] in [Erdbeben:a], the water flowing parallel to the "
            "hillside 1.5 m below the terrain."),
    "Einzelfundament": "Pad [Fundament:sg]",
    "Erstes Diagramm": "First [Diagramm:sg]",
    "Gefülltes Rohr": "Filled [Rohr:sg]",
    "Gemischte Werte": "Mixed values",
    "Geschossdecke": "[Geschoss:Sg] [Decke:sg]",
    "Hang im Erdbeben": "Hillside in [Erdbeben:a]",
    "Hinterschnittene Blechdecke": "Re-entrant [Blechverbunddecke:sg]",
    "Holzträger": "[Holz:Sg] [Balken:sg]",
    "Im Kies": "In gravel",
    "Im Ton": "In clay",
    (
        "Je Material eigene Werte: in der Tragsicherheit der Beton charakteristisch und der Stahl "
        "mit Bemessungswerten – ein Widerstand heisst dann R –, in der Stahlspannung umgekehrt. "
        "Dazu eine Spannung-Dehnung-Analyse."):
        (
            "Separate values for each [Material:sg]: in [Tragsicherheit:sg] the [Beton:sg] with "
            "[charakteristischer Wert:pl] and the steel with [Bemessungswert:pl] – a "
            "[Widerstand:sg] is then called R –, in the steel [Spannung:sg] the other way round. "
            "Plus a [Spannung:sg]-[Dehnung:sg] analysis."),
    (
        "Jede Vorlage eines Querschnitts, Stahlprofile um beide Achsen, Kennwerte von Hand, eine "
        "Platte und eine Querschnittsanalyse als Querschnitt, ein eigenes Material; Gelenke, "
        "Federn am Lager, Bettung und feste Linienlager; jede Art Last, auch projiziert."):
        (
            "Every [Querschnitt:sg] [Vorlage:sg], steel [Profil:pl] about both [Achse:pl], "
            "[Kennwert:pl] by hand, [Platte:a] and [Querschnittsanalyse:a] as [Querschnitt:sg], a "
            "custom [Material:sg]; [Gelenk:pl], spring [Lager:pl], [Bettung:sg] and fixed line "
            "[Auflager:pl]; every kind of [Last:sg], also projected."),
    "Jede Wahl": "Every option",
    (
        "Jeder Nachweis der Platte auf einmal: erhöhte Anforderung an die Risse mit allen "
        "Schaltern, Bügel als Querkraftbewehrung, Knicken einer Wand, die Durchbiegung im Feld und"
        " am Kragarm, Stahlspannungen häufig und quasi-ständig, dazu vier "
        "Spannung-Dehnung-Analysen. Nicht auf gehen die Zwängung aus Normalkraft, knapp, und das "
        "spröde Versagen unter Zug: oben reicht ⌀12 dafür nicht."):
        (
            "Every [Nachweis:sg] of the [Platte:sg] at once: increased requirements for [Riss:pl] "
            "with all switches, [Bügel:pl] as [Querkraftbewehrung:sg], [Knicken:sg] of [Wand:a], "
            "the [Durchbiegung:sg] in the [Feld:sg] and at the [Kragarm:sg], steel [Spannung:pl] "
            "frequent and quasi-permanent, plus four [Spannung:sg]-[Dehnung:sg] analyses. Not "
            "satisfied: the [Zwängung:sg] from [Normalkraft:sg], narrowly, and brittle [Bruch:sg] "
            "under tension: at the top ⌀12 is not enough for it."),
    "Kastenträger": "Box [Träger:sg]",
    "Kellerwand am Hang": "Basement [Wand:sg] on a hillside",
    "Kern ohne Querschnitt": "[Kern:Sg] without [Querschnitt:sg]",
    "Kolloquium 4": "Colloquium 4",
    "Kolloquium 4 nach FEM": "Colloquium 4 with FEM",
    "Kürzester Abstand": "Shortest distance",
    "Langer Streifen": "Long strip",
    "Mikropfahl aus einem Versuch": "[Mikropfahl:Sg] from a test",
    "Mikropfahl mit Vollstab": "[Mikropfahl:Sg] with solid bar",
    "Mit Stahlpilz": "With [Stahlpilz:a]",
    "Momentenlinie": "[Moment:Sg] [Diagramm:sg]",
    "Nach SIMP": "Using SIMP",
    (
        "Näherungsstufe 3 mit Momenten und r_s von Hand: senkrecht zum Rand steigt r_s auf zwei "
        "Drittel der Breite des Stützstreifens."):
        (
            "[Näherung:Sg] level 3 with [Moment:pl] and r_s by hand: perpendicular to the "
            "[Rand:sg], r_s rises to two thirds of the width of the [Stützstreifen:sg]."),
    "Rahmen": "[Rahmen:Sg]",
    "Rahmen im Raum": "[Rahmen:Sg] in space",
    "Randstütze in Stufe 3": "[Rand:Sg] [Stütze:sg] at level 3",
    "Rasche Absenkung": "Rapid drawdown",
    "Raumrahmen": "Space [Rahmen:sg]",
    "Rechenarten": "[Berechnung:Sg] modes",
    "Schwingzeit von Hand": "Period of vibration by hand",
    "Spannbeton": "[Spannbeton:Sg]",
    "Spannungsblock": "[Spannungsblock:Sg]",
    "Stahlträger": "Steel [Träger:sg]",
    "Starres Bauwerk": "Rigid [Tragwerk:sg]",
    "Streifen von 500 mm": "500 mm strip",
    "Stütze mit Knicken": "[Stütze:Sg] with [Knicken:sg]",
    (
        "Stützen aus Beton, Stahl und Holz mit je anderem Lager, Riegel in x und y – einer "
        "gedreht, einer mit Gelenk –, ein geneigter Kragarm und ein gebetteter Fundamentbalken. "
        "Querschnitte nach Vorlage, als Profil, von Hand, aus einer Platte und aus einer "
        "Querschnittsanalyse; Lasten in jeder Richtung, Torsion und Lasten an Knoten."):
        (
            "[Stütze:Pl] of [Beton:sg], steel and [Holz:sg], each with a different [Lager:sg], "
            "[Balken:pl] in x and y – one rotated, one with [Gelenk:a] –, an inclined [Kragarm:sg]"
            " and a [Fundament:sg] [Balken:sg] on [Bettung:a]. [Querschnitt:Pl] from [Vorlage:a], "
            "as [Profil:a], by hand, from [Platte:a] and from [Querschnittsanalyse:a]; [Last:pl] "
            "in every direction, [Torsion:sg] and [Last:pl] at [Knoten:pl]."),
    "Stützenkopf": "[Stütze:Sg] head",
    "Tief eingebunden": "Deeply embedded",
    "Turm": "Tower",
    (
        "T₁ von Hand und ohne Kern: die Kräfte je Geschoss bleiben ohne Verteilung auf Wände. In y"
        " ist T₁ länger als 4·T_C, der Grundriss ist nicht regelmässig und das Dach schwerer als "
        "das Erdgeschoss – das Verfahren gilt hier nicht."):
        (
            "T₁ by hand and without [Kern:a]: the forces per [Geschoss:sg] are not distributed to "
            "[Wand:pl]. In y, T₁ is longer than 4·T_C, the [Grundriss:sg] is not regular and the "
            "[Dach:sg] is heavier than the lowest [Geschoss:sg] – the [Verfahren:sg] does not apply "
            "here."),
    "Undrainiert": "Undrained",
    (
        "Undrainierter Ton mit geneigter Sohle und geneigtem Gelände. Eine Kombination ist so "
        "schräg, dass es keinen Grundbruchwiderstand gibt – grau –, und das Gleiten geht nicht "
        "auf."):
        (
            "Undrained clay with an inclined [Fundamentsohle:sg] and inclined terrain. One "
            "combination is so oblique that there is no [Widerstand:sg] to [Grundbruch:sg] – grey "
            "–, and [Gleiten:sg] is not satisfied."),
    (
        "Undrainierter Ton, ein Fundament 1.2 × 1.2 m, 2 m tief eingebunden. Der Grundbruch geht "
        "nicht auf."):
        (
            "Undrained clay, [Fundament:a] 1.2 × 1.2 m, embedded 2 m deep. The [Nachweis:sg] "
            "against [Grundbruch:sg] is not satisfied."),
    "Unendlich lang im Erdbeben": "Infinitely long, in [Erdbeben:a]",
    "Unendlich lange Böschung": "Infinitely long [Böschung:sg]",
    "Unterzug mit Torsion": "Downstand [Balken:sg] with [Torsion:sg]",
    "Verbundträger": "Composite [Träger:sg]",
    "Verbundträger mit Dübeln": "Composite [Träger:sg] with [Dübel:pl]",
    (
        "Vier Geschosse auf einem Kern aus vier getrennten Wänden, gezeichnet in der "
        "Querschnittsanalyse: jede Wand zählt um ihren eigenen Schwerpunkt, und am Fuss trägt jede"
        " ihren Anteil. Grund- und Aufriss sind regelmässig – erfüllt."):
        (
            "Four [Geschoss:pl] on [Kern:a] of four separate [Wand:pl], drawn in the "
            "[Querschnittsanalyse:sg]: each [Wand:sg] counts about its own [Schwerpunkt:sg], and "
            "at the foot each carries its share. [Grundriss:Sg] and elevation are regular – "
            "satisfied."),
    (
        "Vier Stützen 300 × 300 mm, am Fuss eingespannt, und ein Kranz aus Riegeln 300 × 500 mm "
        "über 6 × 4 m. Das Eigengewicht von selbst, eine Nutzlast auf den Riegeln und Wind in y an"
        " zwei Ecken: Momente um beide Achsen, Normalkräfte, Verschiebung und Lagerkräfte."):
        (
            "Four [Stütze:pl] 300 × 300 mm, fixed at the foot, and a ring of [Balken:pl] 300 × 500"
            " mm over 6 × 4 m. The [Eigengewicht:sg] automatically, [Nutzlast:a] on the "
            "[Balken:pl] and [Wind:sg] in y at two [Ecke:pl]: [Moment:pl] about both [Achse:pl], "
            "[Normalkraft:pl], [Verschiebung:pl] and [Auflagerkraft:pl]."),
    "Wand mit Öffnungen": "[Wand:Sg] with [Öffnung:pl]",
    "Wand zwischen Querwänden": "[Wand:Sg] between transverse [Wand:pl]",
    "Wandscheibe mit Türe": "[Wand:Sg] [Scheibe:sg] with door",
    "Wasser über der Sohle": "Water above the [Fundamentsohle:sg]",
    (
        "Wie der Beton rechnet, je Nachweis gewählt: die Tragsicherheit präzise mit der Parabel "
        "und charakteristischen Werten, die Stahlspannungen einmal mit dem Spannungsblock 0.85·x "
        "und einmal präzise, das Knicken mit eigener Wahl für Verformung und Widerstand."):
        (
            "How the [Beton:sg] is calculated, chosen per [Nachweis:sg]: [Tragsicherheit:sg] "
            "precise with the parabola and [charakteristischer Wert:pl], the steel [Spannung:pl] "
            "once with the [Spannungsblock:sg] 0.85·x and once precise, [Knicken:sg] with its own "
            "choice for [Verformung:sg] and [Widerstand:sg]."),
    "Wie dick muss die Decke sein?": "How thick must the [Decke:sg] be?",
    "Wohnhaus": "Residential [Gebäude:sg]",
    (
        "Zwei Platten verschiedener Dicke in einem L, von selbst in Streifen geteilt, mit einer "
        "Zone, einer eingespannten Wand, einem Rand an einer Symmetrieachse und einer Stütze mit "
        "Stützenbereich von Hand; daneben eine schiefe Platte, deren Streifen ihren Rändern "
        "folgen. Lasten auf einer ganzen Platte, gezeichnet, längs einer Linie und an einem Punkt."):
        (
            "Two [Platte:pl] of different thickness in an L, divided into strips automatically, "
            "with a zone, a fixed [Wand:sg], [Rand:a] on a symmetry [Achse:sg] and [Stütze:a] with"
            " a [Stütze:sg] region by hand; next to it a skew [Platte:sg] whose strips follow its "
            "[Rand:pl]. [Last:Pl] on a whole [Platte:sg], drawn, along a line and at a point."),
    (
        "Zwei Stützen von 4 m und ein Riegel von 6 m, der Riegel mit dem Querschnitt eines "
        "Unterzugs aus der Querschnittsanalyse. Links eingespannt, rechts eine Pendelstütze; "
        "Eigengewicht, Auflast und Wind, kombiniert in Tragsicherheit und Gebrauch."):
        (
            "Two [Stütze:pl] of 4 m and [Balken:a] of 6 m, the [Balken:sg] with the "
            "[Querschnitt:sg] of a downstand [Balken:sg] from the [Querschnittsanalyse:sg]. Fixed "
            "on the left, a pin-ended [Stütze:sg] on the right; [Eigengewicht:sg], [Auflast:sg] "
            "and [Wind:sg], combined for [Tragsicherheit:sg] and [Gebrauchstauglichkeit:sg]."),
    "{grund} ({namen})": "{grund} ({namen})",
    "das Material gemäss Querschnitt": "the [Material:sg] according to the [Querschnitt:sg]",
    "{staebe} {n:ist|sind} im System kein Stab mehr.":
        "{staebe} {n:is|are} no longer [Stab:a] in the system.",
    "{staebe} {n:nimmt|nehmen} {was}, aber {grund}": "{staebe} {n:takes|take} {was}, but {grund}",
    "{name} und {anderes} haben dieselbe Kennung '{kennung}'.":
        "{name} and {anderes} have the same identifier ’{kennung}’.",
    "{name}, innen": "{name}, inside",
    "{name}: den Knoten '{knoten}' gibt es nicht.":
        "{name}: the [Knoten:sg] ’{knoten}’ does not exist.",
    (
        "{name} verweist mit {wert} statt mit der Kennung eines Knotens – gezeichnet wird mit dem "
        "Baukasten (polygon, stab, stablinie, …)."):
        (
            "{name} refers to {wert} instead of the identifier of [Knoten:a] – use the toolkit to "
            "draw (polygon, stab, stablinie, …)."),
    "Das Balkensystem «{name}» hat noch keine Kombination.":
        "The [Balkensystem:sg] “{name}” has no combination yet.",
    "Das Balkensystem «{name}» rechnet nicht – warum, steht bei ihm.":
        "The [Balkensystem:sg] “{name}” does not calculate – the reason is shown there.",
    "Das gewählte Balkensystem gibt es nicht mehr – ein anderes wählen.":
        "The selected [Balkensystem:sg] no longer exists – choose another one.",
    "Im System hat noch kein Stab «{name}» als Querschnitt.":
        "No [Stab:sg] in the system has “{name}” as its [Querschnitt:sg] yet.",
    "Noch kein Stab gewählt.": "No [Stab:sg] selected yet.",
    "Stellen aus dem Balkensystem «{system}»": "Locations from the [Balkensystem:sg] “{system}”",
    "das Material «{name}»": "the [Material:sg] “{name}”",
    "die Stäbe mit dieser Querschnittsanalyse als Querschnitt":
        "the [Stab:pl] with this [Querschnittsanalyse:sg] as [Querschnitt:sg]",
    "die gewählten Stäbe": "the selected [Stab:pl]",
    "die {welche} «{name}» rechnet nicht ({grund}).":
        "{welche} “{name}” does not calculate ({grund}).",
    "{einen} des Projekts": "{einen} of the [Projekt:sg]",
    "{welche} «{name}»": "{welche} “{name}”",
    "«{name}» bringt keines mit – das tut nur einer aus einer {quellen}.":
        "“{name}” brings none – only one from a {quellen} does.",
    "R_a,k auf Zug": "R_a,k in tension",
    "um y – stark": "about y – strong",
    "um z – schwach": "about z – weak",
    "Ein Querschnitt kommt aus einer «{erste}» oder einer «{zweite}», nicht aus «{art}».":
        "A [Querschnitt:sg] comes from a “{erste}” or a “{zweite}”, not from “{art}”.",
    "ein Mass «{mass}» gibt es bei «{vorlage}» nicht. Möglich sind: {moeglich}.":
        "there is no dimension “{mass}” for “{vorlage}”. Possible are: {moeglich}.",
    "einen Kennwert «{kennwert}» gibt es nicht. Möglich sind: {moeglich}.":
        "there is no [Querschnitt:sg] value “{kennwert}”. Possible are: {moeglich}.",
    (
        "Diese Datei trägt keine Datenfassung: sie ist vor dem 4. Dezember 2026 gespeichert, vor "
        "Fassung 1.0 des Werkzeugs, oder stammt nicht von ihm. So alte Dateien öffnet es nicht "
        "mehr. Fassung 1.2 öffnet sie noch: dort öffnen und speichern, dann geht sie auch hier "
        "auf."):
        (
            "This [Datei:sg] carries no data version: it was saved before 4 December 2026, before "
            "version 1.0 of the tool, or does not come from it. The tool no longer opens "
            "[Datei:pl] this old. Version 1.2 still opens it: open and save it there, then it "
            "opens here too."),
    "Lagerverdrehung": "[Auflager:Sg] [Verdrehung:sg]",
    "Lagerverschiebung": "[Auflager:Sg] [Verschiebung:sg]",
    (
        "Ein Eigengewicht gibt es hier nicht – ohne Material wiegt kein Stab etwas; {faelle} "
        "{n:bekommt|bekommen} keines."):
        (
            "There is no [Eigengewicht:sg] here – without [Material:a], no [Stab:sg] weighs "
            "anything; {faelle} {n:gets|get} none."),
    "Wert am Anfang": "Value at the start",
    "Wert am Ende": "Value at the end",
    "Zahl": "Number",
    "{linie.kennung} lässt sich nur zwischen Anfang und Ende teilen.":
        "{linie.kennung} can only be split between its start and its end.",
    "Balken mit q und F": "[Balken:Sg] with q and F",
    "Balkensysteme analytisch": "Analytical [Balkensystem:pl]",
    "Dreieckslast": "Triangular [Last:sg]",
    (
        "Ein Balken auf zwei Lagern unter einer Last, die von 0 auf q steigt: das grösste Moment "
        "√3·qL²/27 bei x = √3·L/3. Die grösste Durchbiegung steht nur genähert da, bei x ≈ 0.519·L"
        " – ihre Stelle löst eine Gleichung vierten Grades."):
        (
            "[Balken:A] on two [Auflager:pl] under [Last:a] that rises from 0 to q: the largest "
            "[Moment:sg] √3·qL²/27 at x = √3·L/3. The largest [Durchbiegung:sg] is given only "
            "approximately, at x ≈ 0.519·L – its position solves an equation of the fourth degree."),
    (
        "Ein Balken der Länge L auf zwei Lagern unter der Gleichlast q: in der Mitte das Moment "
        "qL²/8 und die Verschiebung u_z = −5qL⁴/(384EI), an den Lagern je qL/2."):
        (
            "[Balken:A] of length L on two [Auflager:pl] under the uniform [Last:sg] q: in the "
            "middle the [Moment:sg] qL²/8 and the [Verschiebung:sg] u_z = −5qL⁴/(384EI), at the "
            "[Auflager:pl] qL/2 each."),
    (
        "Ein Balken unter q und einer Einzellast F, allgemein gerechnet: wo das grösste Moment "
        "liegt, hängt davon ab, wie F zu qL steht, und steht darum nicht da. Unter «Vereinfachen» "
        "lässt sich F = qL festlegen."):
        (
            "[Balken:A] under q and [Einzellast:a] F, computed in general terms: where the largest"
            " [Moment:sg] lies depends on how F relates to qL, and is therefore not shown. Under "
            "“Simplify”, F = qL can be fixed."),
    (
        "Ein Rahmen mit dehnstarrem Riegel, einer doppelt so steifen Stütze mit Gelenk, einer "
        "Wegfeder und einer Drehfeder; Gleich-, Dreiecks- und Einzellast, ein Moment, ein Lager, "
        "das sich senkt, und eine Kombination – vereinfacht in EI und q."):
        (
            "[Rahmen:A] with an axially rigid [Balken:sg], [Stütze:a] twice as stiff with "
            "[Gelenk:a], a spring against [Verschiebung:sg] and a spring against [Verdrehung:sg]; "
            "uniform, triangular and [Einzellast:pl], [Moment:a], [Auflager:a] that sinks, and a "
            "combination – simplified in EI and q."),
    "Einfacher Balken": "Simply supported [Balken:sg]",
    "Rahmen in Zeichen": "[Rahmen:Sg] in symbols",
    "Rahmen mit starrem Riegel": "[Rahmen:Sg] with a rigid [Balken:sg]",
    (
        "Zwei Felder der Länge L unter q: über der mittleren Stütze das Moment −qL²/8, in jedem "
        "Feld 9qL²/128, 3L/8 vom äusseren Lager; die Lagerkräfte 3qL/8, 5qL/4 und 3qL/8."):
        (
            "Two [Feld:pl] of length L under q: over the middle [Auflager:sg] the [Moment:sg] "
            "−qL²/8, in each [Feld:sg] 9qL²/128, 3L/8 from the outer [Auflager:sg]; the "
            "[Auflagerkraft:pl] 3qL/8, 5qL/4 and 3qL/8."),
    (
        "Zwei eingespannte Stützen der Höhe L, die sich nicht dehnen, und ein Riegel, der sich "
        "weder biegt noch dehnt (EI und EA ∞). Eine Kraft F waagrecht am Kopf: jede Stütze nimmt "
        "F/2, oben und unten mit dem Moment FL/4, und der Riegel verschiebt sich um FL³/(24EI)."):
        (
            "Two fixed [Stütze:pl] of height L that do not stretch, and [Balken:a] that neither "
            "bends nor stretches (EI and EA ∞). A horizontal force F at the top: each [Stütze:sg] "
            "takes F/2, at top and bottom with the [Moment:sg] FL/4, and the [Balken:sg] moves "
            "sideways by FL³/(24EI)."),
    "Zweifeldträger": "Two-[Feld:sg] [Balken:sg]",
    (
        "Dieselbe Wand mit «Zug nur waagrecht und senkrecht»: Zugstäbe liegen wie eine Bewehrung, "
        "hier im Raster von 0.5 m. Dann «Fachwerk suchen»."):
        (
            "The same [Wand:sg] with “Tension only horizontal and vertical”: [Zugband:pl] lie like "
            "[Bewehrung:sg], here with a 0.5 m grid. Then “Find [Fachwerk:sg]”."),
    "'{feld}' ist keine Zahl": "“{feld}” is not a number",
    "bleibt, solange noch darauf zeigt: {verweise}.":
        "stays as long as something still points to it: {verweise}.",
    (
        "der Boden «{boden}» ist gesättigt mit γ_g = {gamma_g:g} kN/m³ nicht schwerer als das "
        "Wasser «{wasser}» mit γ_w = {gamma_w:g} kN/m³ – unter dem Grundwasser trüge er nichts."):
        (
            "the [Boden:sg] “{boden}”, saturated with γ_g = {gamma_g:g} kN/m³, is not heavier than"
            " the water “{wasser}” with γ_w = {gamma_w:g} kN/m³ – below the [Grundwasser:sg] it "
            "would carry nothing."),
    "jede Kombination ist ausgeschaltet": "every combination is switched off",
    "noch keine Kombination – unter «Einwirkungen» eine anlegen":
        "no combination yet – create one under “[Einwirkung:Pl]”",
    "{wo}: der Hang wählt jetzt den Boden {boeden}, mit den bisherigen Werten.":
        "{wo}: the hillside now selects the [Boden:sg] {boeden}, with the previous values.",
    (
        "{wo}: statt {werte} ist jetzt der Boden «{boden}» mit diesen Werten gewählt, unter dem "
        "Grundwasser mit γ_g = {gamma_g:g} kN/m³ wie bisher."):
        (
            "{wo}: instead of {werte}, the [Boden:sg] “{boden}” with these values is now selected,"
            " below the [Grundwasser:sg] with γ_g = {gamma_g:g} kN/m³ as before."),
    (
        "{wo}: {n:die Schicht|die Schichten} {schichten} und der Hang wählen jetzt {m:den "
        "Boden|die Böden} {boeden}, mit den bisherigen Werten."):
        (
            "{wo}: {n:the layer|the layers} {schichten} and the hillside now select {m:the "
            "[Boden:sg]|the [Boden:pl]} {boeden}, with the previous values."),
    (
        "{wo}: {n:die Schicht|die Schichten} {schichten} {n:wählt|wählen} jetzt {m:den Boden|die "
        "Böden} {boeden}, mit den bisherigen Werten und unter dem Grundwasser mit γ_g = γ wie "
        "bisher."):
        (
            "{wo}: {n:the layer|the layers} {schichten} now {n:selects|select} {m:the "
            "[Boden:sg]|the [Boden:pl]} {boeden}, with the previous values and below the "
            "[Grundwasser:sg] with γ_g = γ as before."),
    (
        "{wo}: {n:die Schicht|die Schichten} {schichten} {n:wählt|wählen} jetzt {m:den Boden|die "
        "Böden} {boeden}, mit den bisherigen Werten."):
        (
            "{wo}: {n:the layer|the layers} {schichten} now {n:selects|select} {m:the "
            "[Boden:sg]|the [Boden:pl]} {boeden}, with the previous values."),
    "«{name}» ist {keines}": "“{name}” is {keines}",
    "Auffüllung": "Fill",
    "Gehängelehm": "Colluvial loam",
    "Kies": "Gravel",
    "Kies, sandig": "Gravel, sandy",
    "Kiessand": "Sand and gravel",
    "Moräne": "Moraine",
    "Sand": "Sand",
    "Sand, gesättigt": "Sand, saturated",
    "Sand, siltig": "Sand, silty",
    "Seeton": "Lake clay",
    "Seeton, vorbelastet": "Lake clay, overconsolidated",
    "Silt, sandig": "Silt, sandy",
    "Silt, tonig": "Silt, clayey",
    "Ton": "Clay",
    "Ton, gesättigt": "Clay, saturated",
    "Ton, mittelsteif": "Clay, medium stiff",
    "Ton, siltig": "Clay, silty",
    "Ton, steif": "Clay, stiff",
    "Ton, weich": "Clay, soft",
    "Ufersand": "Shore sand",
    "Hanglehm": "Hillside loam",
    "Hangschutt": "Scree",
    "Anteil des Ruhedrucks μ": "Share of the [Erddruck:sg] at rest μ",
    (
        "Der Erdwiderstand vor dem Fuss einer Stützmauer, 1.5 m tief in der Moräne: die Mauer "
        "drückt in den Boden, bis er vor ihr nach oben gleitet."):
        (
            "The [Erdwiderstand:sg] in front of the foot of a retaining [Wand:sg], 1.5 m deep in "
            "the moraine: the [Wand:sg] pushes into the [Boden:sg] until it slides upwards in "
            "front of it."),
    (
        "Eine Kellerwand, 3 m hoch, von den Decken gehalten: auf sie drückt der Ruhedruck. Hinter "
        "ihr eine Auffüllung über sandigem Kies, das Grundwasser 1.8 m tief, auf dem Gelände "
        "Verkehr."):
        (
            "A basement [Wand:sg], 3 m high, held by the [Decke:pl]: the [Erddruck:sg] at rest "
            "acts on it. Behind it, a fill over sandy gravel, the [Grundwasser:sg] 1.8 m deep, "
            "traffic on the terrain."),
    (
        "Eine Wand im Seeton, undrainiert: ohne Reibung, mit s_u. Oben drückte die Kohäsion den "
        "Erddruck unter null – dort gilt der kleinste Erddruck von 5 kN/m²."):
        (
            "[Wand:A] in lake clay, undrained: without friction, with s_u. At the top, the "
            "[Kohäsion:sg] would push the [Erddruck:sg] below zero – there the smallest "
            "[Erddruck:sg] of 5 kN/m² applies."),
    (
        "Eine glatte Wand im Kies, die nur wenig nachgibt: der erhöhte aktive Erddruck, halb "
        "zwischen aktivem Erddruck und Ruhedruck. Das Gelände fällt, das Grundwasser steht 2 m "
        "tief."):
        (
            "A smooth [Wand:sg] in gravel that yields only a little: the increased active "
            "[Erddruck:sg], halfway between active [Erddruck:sg] and [Erddruck:sg] at rest. The "
            "terrain falls, the [Grundwasser:sg] lies 2 m deep."),
    "Erhöht aktiv": "Increased active",
    "Geneigte Stützmauer": "Inclined retaining [Wand:sg]",
    "Höhe der Wand H": "Height of the [Wand:sg] H",
    "Kellerwand mit Wasser": "Basement [Wand:sg] with water",
    "Lastbeiwert γ_G,Q": "[Last:Sg] factor γ_G,Q",
    "Lastbeiwert γ_W": "[Last:Sg] factor γ_W",
    "Neigung der Wand α": "Inclination of the [Wand:sg] α",
    "Neigung des Geländes β": "Inclination of the terrain β",
    "Ständige Auflast q_G": "Permanent [Auflast:sg] q_G",
    "Stützmauer passiv": "Retaining [Wand:sg], passive",
    "Undrainierter Ton": "Undrained clay",
    "Veränderliche Auflast q_Q": "Variable [Auflast:sg] q_Q",
    (
        "Eine Stützmauer, 5 m hoch und um 10° geneigt, hinter ihr Gelände, das um 20° ansteigt, "
        "mit Auflast, auf Hangschutt über Moräne. Der Gleitkeil knickt an der Grenze der "
        "Schichten; ein Hinweis nennt für so steiles Gelände den erhöhten aktiven Erddruck."):
        (
            "A retaining [Wand:sg], 5 m high and inclined by 10°, behind it terrain rising at 20°,"
            " with [Auflast:sg], on scree over moraine. The [Gleiten:sg] wedge bends at the "
            "boundary between the layers; [Hinweis:a] names the increased active [Erddruck:sg] for"
            " terrain this steep."),
    "Erdwiderstand mit Wasser": "[Erdwiderstand:Sg] with water",
    "Kellerwand": "Basement [Wand:sg]",
    "Stützmauer": "Retaining [Wand:sg]",
    "Wand ohne Schicht": "[Wand:Sg] without a layer",
    "Moment M_L": "[Moment:Sg] M_L",
    "Moment M_b": "[Moment:Sg] M_b",
    (
        "{n:Grundbruch|Grundbrüche} {namen}: neu stehen je Kombination die Momente M_b und M_L, "
        "auf 0 – aus ihnen rechnet das Werkzeug b' und L' und das Kippen. b und L gelten, wie sie "
        "dastehen, auch wo dort von Hand b' und L' stehen."):
        (
            "{n:[Grundbruch:Sg]|[Grundbruch:Pl]} {namen}: each combination now has the [Moment:pl]"
            " M_b and M_L, set to 0 – from them the tool calculates b' and L' and overturning. b "
            "and L apply as they stand, even where b' and L' were entered there by hand."),
    "Gabionen": "Gabions",
    "Längs ausmittig": "Eccentric lengthwise",
    "Stütze, ausmittig": "[Stütze:Sg], eccentric",
    "Zu ausmittig": "Too eccentric",
    "Absatz a_A": "Ledge a_A",
    "Aus dem Fundament «{name}»": "From the [Fundament:sg] “{name}”",
    (
        "Aus der Kombination «{kombination}» des Gebrauchs: die mittlere Pressung in der Sohle mit"
        " dem Gewicht von Fundament und Auflast, σ = {sigma:.1f} kN/m². Bis zur wirksamen "
        "Spannung, die der Boden in der Tiefe der Sohle vor dem Aushub trug, σ'_v = {sigma_v:.1f} "
        "kN/m², belastet sie ihn wieder, q_W = {q_W:.1f} kN/m²; der Rest zum ersten Mal, q_E = "
        "{q_E:.1f} kN/m². Das Grundwasser steht dabei am höchsten Spiegel, t_1 = {t1:.2f} m: das "
        "gibt die grössere Setzung. Die Schichten ab der Sohle kommen aus dem Baugrund des "
        "Fundaments."):
        (
            "From the [Gebrauchstauglichkeit:sg] combination “{kombination}”: the mean contact "
            "pressure at the [Fundamentsohle:sg] with the weight of the [Fundament:sg] and the "
            "[Auflast:sg], σ = {sigma:.1f} kN/m². Up to the effective [Spannung:sg] that the "
            "[Boden:sg] carried at the depth of the [Fundamentsohle:sg] before excavation, σ'_v = "
            "{sigma_v:.1f} kN/m², it reloads the [Boden:sg], q_W = {q_W:.1f} kN/m²; the rest is "
            "first loading, q_E = {q_E:.1f} kN/m². The [Grundwasser:sg] is taken at its highest "
            "level, t_1 = {t1:.2f} m: this gives the larger [Setzung:sg]. The layers from the "
            "[Fundamentsohle:sg] down come from the [Baugrund:sg] entered in the [Fundament:sg]."),
    "Aussenwand": "Exterior [Wand:sg]",
    "Breite der Stütze c_x": "Width of the [Stütze:sg] c_x",
    "Breite der Stütze c_y": "Width of the [Stütze:sg] c_y",
    (
        "Das Fundament ist nicht starr, K < 0.1 (Kap. 11.3): die Setzung rechnet schlaff, unter "
        "der Mitte."):
        (
            "The [Fundament:sg] is not rigid, K < 0.1 (ch. 11.3): the [Setzung:sg] is calculated "
            "as flexible, below the centre."),
    (
        "Das Kippen prüft das Fundament selbst, nach Typ 1 mit γ_G,inf = {kipp:.2f} ({stelle}). "
        "Mit den Kombinationen hier, nach Typ 2 und mit mehr Normalkraft, läge es auf der "
        "unsicheren Seite – darum steht es hier nicht. Die Tabelle zeigt das des Fundaments."):
        (
            "The [Fundament:sg] checks overturning itself, according to type 1 with γ_G,inf = "
            "{kipp:.2f} ({stelle}). With the combinations here, according to type 2 and with more "
            "[Normalkraft:sg], it would be on the unsafe side – that is why it is not shown here. "
            "The table shows that of the [Fundament:sg]."),
    "Dicke der Bodenplatte h_P": "Thickness of the base [Platte:sg] h_P",
    (
        "Die Ausmitte der Last verkantet das Fundament; die Setzung rechnet mit der mittleren "
        "Pressung (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "The [Ausmitte:sg] of the [Last:sg] tilts the [Fundament:sg]; the [Setzung:sg] is "
            "calculated with the mean contact pressure (by default, not looked up)."),
    (
        "Die seitliche Auflast rechnet der Grundbruch mit dem Boden unter der Sohle, «{boden}», "
        "auch wo darüber «{darueber}» liegt (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "For the lateral [Auflast:sg], the [Grundbruch:sg] check uses the [Boden:sg] below the"
            " [Fundamentsohle:sg], “{boden}”, even where “{darueber}” lies above it (by default, "
            "not looked up)."),
    "Durchmesser der Stütze D": "Diameter of the [Stütze:sg] D",
    "Durchmesser in der Bodenplatte ⌀_P": "Diameter in the base [Platte:sg] ⌀_P",
    "Durchmesser oben ⌀_o": "Top diameter ⌀_o",
    "Durchmesser ⌀_x": "Diameter ⌀_x",
    "Durchmesser ⌀_y": "Diameter ⌀_y",
    (
        "Ein Fundament 2.6 × 2.2 m unter einer Stütze 400 × 400 mm, 1.2 m tief im siltigen Kies "
        "über steifem Lehm, oben und unten bewehrt, die Stäbe am Rand aufgebogen. Im Wind klafft "
        "die Fuge am Rand der Sohle. Grundbruch und Setzung rechnen mit, ans Fundament gebunden. "
        "Erfüllt."):
        (
            "[Fundament:A] 2.6 × 2.2 m below [Stütze:a] 400 × 400 mm, 1.2 m deep in silty gravel "
            "over stiff loam, reinforced at top and bottom, the bars bent up at the [Rand:sg]. "
            "Under [Wind:sg], the base joint opens at the [Rand:sg] of the [Fundamentsohle:sg]. "
            "[Grundbruch:Sg] and [Setzung:sg] are calculated as well, bound to the [Fundament:sg]."
            " Satisfied."),
    (
        "Ein Streifen 1.2 m breit unter einer Aussenwand von 300 mm, die Bodenplatte nur innen, "
        "die Sohle 1.0 m tief im steifen Lehm, mit Moment und Querkraft aus der Wand. Erfüllt."):
        (
            "A strip [Fundament:sg] 1.2 m wide below an exterior [Wand:sg] of 300 mm, the base "
            "[Platte:sg] only on the inside, the [Fundamentsohle:sg] 1.0 m deep in stiff loam, "
            "with [Moment:sg] and [Querkraft:sg] from the [Wand:sg]. Satisfied."),
    "Einzelfundament mit Moment": "Pad [Fundament:sg] with [Moment:sg]",
    "Einzelfundamente": "Pad [Fundament:pl]",
    (
        "Gehört zum Einzelfundament «{name}»: entsteht bei jeder Rechnung neu aus ihm und lässt "
        "sich nur dort ändern."):
        (
            "This [Eintrag:sg] belongs to the pad [Fundament:sg] “{name}”: every [Berechnung:sg] "
            "recreates it from the [Fundament:sg], and it can only be changed there."),
    (
        "Gehört zum Streifenfundament «{name}»: entsteht bei jeder Rechnung neu aus ihm und lässt "
        "sich nur dort ändern."):
        (
            "This [Eintrag:sg] belongs to the strip [Fundament:sg] “{name}”: every [Berechnung:sg]"
            " recreates it from the [Fundament:sg], and it can only be changed there."),
    "Grundbruch und Setzung": "[Grundbruch:Sg] and [Setzung:sg]",
    "Höhe am Rand h_R": "Height at the [Rand:sg] h_R",
    "Höhe der Auflast h_A": "Height of the [Auflast:sg] h_A",
    (
        "Je Kombination der Tragsicherheit stehen hier zwei: das Gewicht G von Fundament und "
        "Auflast einmal mit γ_G,sup = {sup:.2f}, einmal mit γ_G,inf = {inf:.2f} ({stelle}); "
        "massgebend ist die ungünstigere. An der Sohle N_Ed = N + γ_G · G, zum Moment kommt V · h,"
        " und T_Ed kommt aus V. Wie gross sie sind, steht in der Herleitung des Fundaments."):
        (
            "For each [Tragsicherheit:sg] combination there are two here: the weight G of the "
            "[Fundament:sg] and the [Auflast:sg] once with γ_G,sup = {sup:.2f}, once with γ_G,inf "
            "= {inf:.2f} ({stelle}); the more unfavourable one governs. At the "
            "[Fundamentsohle:sg], N_Ed = N + γ_G · G, V · h is added to the [Moment:sg], and T_Ed "
            "comes from V. Their values are given in the [Herleitung:sg] of the [Fundament:sg]."),
    "Kies, siltig": "Gravel, silty",
    "Lastbeiwert γ_G,inf": "[Last:Sg] factor γ_G,inf",
    "Lastbeiwert γ_G,inf für das Kippen": "[Last:Sg] factor γ_G,inf for overturning",
    "Lastbeiwert γ_G,sup": "[Last:Sg] factor γ_G,sup",
    "Lehm, steif": "Loam, stiff",
    "Länge der Sohle B_x": "Length of the [Fundamentsohle:sg] B_x",
    "Länge der Sohle B_y": "Length of the [Fundamentsohle:sg] B_y",
    "Moment M_x": "[Moment:Sg] M_x",
    "Neigung der Seiten α": "Inclination of the sides α",
    "Querkraft V_x": "[Querkraft:Sg] V_x",
    "Raumlast der Auflast γ_A": "[Raumlast:Sg] of the [Auflast:sg] γ_A",
    "Streifen unter einer Aussenwand": "Strip [Fundament:sg] below an exterior [Wand:sg]",
    "Streifenfundamente": "Strip [Fundament:pl]",
    "Stütze in der Bodenplatte": "[Stütze:Sg] in the base [Platte:sg]",
    "Stütze mit Moment": "[Stütze:Sg] with [Moment:sg]",
    "Teilung oben s_o": "Top [Teilung:sg] s_o",
    "Teilung s_x": "[Teilung:Sg] s_x",
    "Teilung s_y": "[Teilung:Sg] s_y",
    "Vertiefung in der Bodenplatte": "Thickening in the base [Platte:sg]",
    "Wind": "[Wind:Sg]",
    "aus Einzelfundament «{name}»": "from the pad [Fundament:sg] “{name}”",
    "aus Streifenfundament «{name}»": "from the strip [Fundament:sg] “{name}”",
    "das Fundament hat keine eingeschaltete Kombination der Tragsicherheit":
        "the [Fundament:sg] has no [Tragsicherheit:sg] combination switched on",
    "das Fundament rechnet nicht – warum, steht bei ihm":
        "the [Fundament:sg] does not calculate – the reason is shown there",
    (
        "die Schichten enden {tiefe:.2f} m unter Terrain, die Sohle liegt {t:.2f} m tief – unter "
        "«Schichten» eine Schicht anlegen oder dicker machen"):
        (
            "the layers end {tiefe:.2f} m below the terrain, the [Fundamentsohle:sg] lies {t:.2f} "
            "m deep – under “Layers”, add a layer or make one thicker"),
    "gehört zum Einzelfundament «{name}» – dort ändern":
        "belongs to the pad [Fundament:sg] “{name}” – change it there",
    "gehört zum Streifenfundament «{name}» – dort ändern":
        "belongs to the strip [Fundament:sg] “{name}” – change it there",
    "Überdeckung oben c_o": "[Betonüberdeckung:Sg] at top c_o",
    "Überdeckung seitlich c_R": "Side [Betonüberdeckung:sg] c_R",
    "Überdeckung unten c_u": "[Betonüberdeckung:Sg] at bottom c_u",
    (
        "{namen}: Die Auflast h_A liegt jetzt nur ausserhalb der Aussenwand, auf der Seite ohne "
        "Platte."):
        (
            "{namen}: the [Auflast:sg] h_A now lies only outside the external [Wand:sg], on the "
            "side without [Platte:a]."),
    (
        "{namen}: Durch den Schnitt der Bodenplatte geht jetzt, was die Pressung unter der Sohle "
        "ausserhalb von ihm trägt; Einzugsfläche und Einzugsbreite gibt es nicht mehr."):
        (
            "{namen}: what passes through the [Schnitt:sg] of the base [Platte:sg] is now what the"
            " contact pressure below the [Fundamentsohle:sg] carries outside it; tributary area "
            "and [Einflussbreite:sg] no longer exist."),
    (
        "{namen}: In der Bodenplatte liegt über dem Fundament kein Boden: Die Auflast h_A zählt "
        "nicht mehr."):
        (
            "{namen}: in the base [Platte:sg] there is no [Boden:sg] above the [Fundament:sg]: the"
            " [Auflast:sg] h_A no longer counts."),
    (
        "{namen}: Wie die Stäbe am Rand enden, wählt jetzt die Rechnung, so dass sie f_yd "
        "verankern. Untergrund und Expositionsklasse sind keine Wahl mehr: Die Überdeckung bleibt,"
        " wie sie steht, und die Hilfe an ihrem Feld sagt, welche die Norm verlangt."):
        (
            "{namen}: how the bars end at the [Rand:sg] is now chosen by the [Berechnung:sg], so "
            "that they anchor f_yd. Subgrade and [Expositionsklasse:sg] are no longer a choice: "
            "the [Betonüberdeckung:sg] stays as it is, and the help next to its field says which "
            "one the [Norm:sg] requires."),
    "Breiter Streifen mit geraden Stäben": "Wide strip [Fundament:sg] with straight bars",
    (
        "Ein Streifen 2.0 m breit unter einer Wand von 300 mm mit Moment, oben und unten bewehrt, "
        "auf siltigem Kies. Die Fuge klafft am Rand der Sohle, und die obere Bewehrung trägt das "
        "Gewicht über dem abgehobenen Teil. Erfüllt."):
        (
            "A strip [Fundament:sg] 2.0 m wide below [Wand:a] of 300 mm with [Moment:sg], "
            "reinforced at top and bottom, on silty gravel. The base joint opens at the [Rand:sg] "
            "of the [Fundamentsohle:sg], and the top [Bewehrung:sg] carries the weight above the "
            "lifted-off part. Satisfied."),
    (
        "Ein Streifen 3.0 m breit und nur 0.35 m dick unter einer Wand von 250 mm, auf steifem "
        "Lehm. So weit hinaus bleibt den Stäben genug gerade Länge: Sie enden gerade. Erfüllt."):
        (
            "A strip [Fundament:sg] 3.0 m wide and only 0.35 m thick below [Wand:a] of 250 mm, on "
            "stiff loam. That far out, the bars keep enough straight length: they end straight. "
            "Satisfied."),
    (
        "Eine runde Stütze ⌀400 in einer Bodenplatte von 0.3 m, darunter eine Vertiefung 2.2 × 2.2"
        " m, 0.7 m dick, mit senkrechten Seiten. Durch die Platte geht nur, was die Pressung unter"
        " der Sohle ausserhalb des Schnitts in der Platte trägt. Erfüllt."):
        (
            "A circular [Stütze:sg] ⌀400 in a base [Platte:sg] of 0.3 m, below it a thickening 2.2"
            " × 2.2 m, 0.7 m thick, with vertical sides. Only the share carried by the contact "
            "pressure under the [Fundamentsohle:sg] outside the [Nachweisschnitt:sg] in the "
            "[Platte:sg] passes through the [Platte:sg]. Satisfied."),
    "Vertiefung mit schrägen Seiten": "Thickening with sloping sides",
    "Wand mit Moment": "[Wand:Sg] with [Moment:sg]",
    "Streifen mit klaffender Fuge": "Strip [Fundament:sg] whose base joint opens",
    (
        "mit Δz_max = {dz:g} m gäbe es {n} Teilschichten, höchstens {grenze} sind vorgesehen – "
        "Δz_max grösser wählen oder die Schichten dünner."):
        (
            "with Δz_max = {dz:g} m there would be {n} sublayers, at most {grenze} are provided "
            "for – choose a larger Δz_max or thinner layers."),
    "mit diesen Eingaben bricht die Rechnung ab, ein Fehler des Programms ({art}: {text}).":
        "it breaks off with these values, an error in the program ({art}: {text}).",
    (
        "Ein grosses Flachdach auf 1000 m neben einem höheren Bau: An dessen Wand liegt doppelt so"
        " viel Schnee, und am Dachrand hängt er über."):
        (
            "A large [Flachdach:sg] at 1000 m next to a taller [Gebäude:sg]: twice as much "
            "[Schnee:sg] lies at its [Wand:sg], and it overhangs the eaves."),
    (
        "Ein steiles Pultdach im Tiefland. Der Schneefang hält den Schnee, darum zählt die Neigung"
        " nicht; auf dem Gelände gilt der kleinste Wert von 0.9 kN/m²."):
        (
            "A steep [Pultdach:sg] in the lowlands. The [Schneefang:sg] holds the [Schnee:sg], so "
            "the pitch does not count; on the terrain the smallest value of 0.9 kN/m² applies."),
    "Flachdach neben Hochbau": "[Flachdach:Sg] next to a taller [Gebäude:sg]",
    "Halle mit Satteldach": "Hall with [Satteldach:sg]",
    "Höhenunterschied Δh": "Height difference Δh",
    "Hütte über 2000 m": "Hut above 2000 m",
    "Meereshöhe H_M": "[Meereshöhe:Sg] H_M",
    "Neigung der linken Dachseite α_1": "Pitch of the left [Dach:sg] side α_1",
    "Neigung der rechten Dachseite α_2": "Pitch of the right [Dach:sg] side α_2",
    "Neigung des Pultdachs α": "Pitch of the [Pultdach:sg] α",
    "Pultdach mit Schneefang": "[Pultdach:Sg] with [Schneefang:sg]",
    "Thermischer Beiwert C_T": "Thermal coefficient C_T",
    "Tiefe d": "Depth d",
    "Dynamischer Faktor c_d": "Dynamic factor c_d",
    "Staudruck q_p0": "[Staudruck:Sg] q_p0",
    "Turm in der Stadt": "Tower in the city",
    (
        "{namen}: Die App rechnet jetzt auch die Windlast. Hier ist sie ausgeschaltet, denn die "
        "Höhe des Gebäudes stand nicht in der Datei."):
        (
            "{namen}: the app now also calculates the [Windlast:sg]. It is switched off here "
            "because the height of the [Gebäude:sg] was not in the [Datei:sg]."),
    (
        "Eine Halle auf 600 m mit einem flachen und einem steilen Dach: links bleibt der Schnee "
        "ganz liegen, rechts gleitet die Hälfte ab. Dazu die Bilder, in denen der Wind eine Seite "
        "verweht. Der Wind drückt mit 195 kN auf die Längswand und hebt das Dach an."):
        (
            "A hall at 600 m with one shallow and one steep [Dach:sg] side: on the left all the "
            "[Schnee:sg] stays, on the right half of it slides off. Plus the patterns in which the"
            " [Wind:sg] blows one side off. The [Wind:sg] pushes with 195 kN against the long "
            "[Wand:sg] and lifts the [Dach:sg]."),
    (
        "36 m hoch und nur 6 m tief: So schlank ist keine Form der Norm, die Beiwerte sind eine "
        "Näherung. Und der Wind kann ihn zum Schwingen bringen; beides sagt ein Hinweis."):
        (
            "36 m high and only 6 m deep: no shape in the [Norm:sg] is this slender, so the "
            "coefficients are [Näherung:a]. And the [Wind:sg] can make it vibrate; [Hinweis:a] "
            "says both."),
    "Das Gebäude «{name}» rechnet nicht – warum, steht bei ihm.":
        "The [Gebäude:sg] “{name}” does not calculate – it says why there.",
    "Das gewählte Gebäude gibt es nicht mehr – ein anderes wählen.":
        "The chosen [Gebäude:sg] no longer exists – choose another one.",
    "Noch kein Gebäude aus «Schnee und Wind» gewählt.":
        "No [Gebäude:sg] from “[Schnee:Sg] and [Wind:sg]” chosen yet.",
    (
        "eine Last kommt aus dem Gebäude «{sandbox.name}» der Sandbox. Es beginnt nach jedem Laden"
        " der Seite neu, und hier rechnete es dann still mit anderem – eine Kopie davon nehmen (⧉)"
        " und die wählen."):
        (
            "[Last:a] comes from the [Gebäude:sg] “{sandbox.name}” of the sandbox. It starts "
            "afresh each time the page is loaded, and here it would then silently calculate with "
            "something else – take a copy of it (⧉) and select that."),
    "Hallenbinder": "[Rahmen:Sg] of a hall",
    "Anteil ψ im Gebrauch": "Share ψ in service",
    "Aus der Stützmauer «{name}»": "From the retaining [Wand:sg] “{name}”",
    (
        "Das Kippen prüft die Mauer selbst, nach Typ 1 mit γ_G,inf = {kipp:.2f} ({stelle}); die "
        "Tabelle zeigt es mit."):
        (
            "The retaining [Wand:sg] checks overturning itself, according to type 1 with γ_G,inf ="
            " {kipp:.2f} ({stelle}); the table shows it as well."),
    "Dicke der Fussplatte h_F": "Thickness of the base [Platte:sg] h_F",
    "Dicke der Wand oben d_o": "Thickness of the stem at the top d_o",
    "Dicke der Wand unten d_u": "Thickness of the stem at the bottom d_u",
    (
        "Die Fussplatte ist nicht starr, K < 0.1 (Kap. 11.3): die Setzung rechnet schlaff, unter "
        "der Mitte."):
        (
            "The base [Platte:sg] is not rigid, K < 0.1 (Kap. 11.3): the [Setzung:sg] is computed as "
            "flexible, below the middle."),
    (
        "Eine Mauer von 2.5 m im Ruhedruck, unter ihr Ton, der gleich nach dem Bau undrainiert "
        "trägt. Ihre Fussplatte ist dünn: gegenüber dem Boden ist sie nicht starr. Erfüllt."):
        (
            "A retaining [Wand:sg] of 2.5 m with [Erddruck:sg] at rest, below it clay that acts "
            "undrained right after construction. Its base [Platte:sg] is thin: relative to the "
            "[Boden:sg] it is not rigid. Satisfied."),
    (
        "Eine Mauer von 4 m, die Fussplatte 3.1 m breit, hinter ihr Kies mit einer Drainage, unter"
        " ihr Moräne, auf dem Gelände Verkehr. Grundbruch, Gleiten und Setzung rechnen mit, an die"
        " Mauer gebunden. Erfüllt."):
        (
            "A retaining [Wand:sg] of 4 m, the base [Platte:sg] 3.1 m wide, behind it gravel with a "
            "drain, below it moraine, traffic on the terrain. [Grundbruch:Sg], [Gleiten:sg] and "
            "[Setzung:sg] are computed along with it, bound to the [Wand:sg]. Satisfied."),
    (
        "Eine Mauer von 5 m unter einem Hang, der um 10° steigt, das Grundwasser hinten höher als "
        "vorn. Die Wand wird nach oben dünner, am Kopf wirkt ein Geländer, und der Boden vor dem "
        "Fuss hilft gegen das Gleiten. Erfüllt."):
        (
            "A retaining [Wand:sg] of 5 m below a hillside rising at 10°, the [Grundwasser:sg] "
            "higher behind than in front. The stem becomes thinner towards the top, a railing acts"
            " at the head, and the [Boden:sg] in front of the foot helps against [Gleiten:sg]. "
            "Satisfied."),
    "Fussplatte hinten l_H": "Base [Platte:sg] behind l_H",
    "Fussplatte vorn l_V": "Base [Platte:sg] in front l_V",
    (
        "Gehört zur Stützmauer «{name}»: entsteht bei jeder Rechnung neu aus ihr und lässt sich "
        "nur dort ändern."):
        (
            "This [Eintrag:sg] belongs to the retaining [Wand:sg] “{name}”: every [Berechnung:sg] "
            "recreates it from the [Wand:sg], and it can only be changed there."),
    "Hangschutt, dicht": "Scree, dense",
    "Höhe H": "Height H",
    "Kies hinter der Mauer": "Gravel behind the retaining [Wand:sg]",
    "Lastbeiwert γ_W für das Kippen": "[Last:Sg] factor γ_W for overturning",
    "Lastbeiwert γ_W,inf": "[Last:Sg] factor γ_W,inf",
    "Mauer am Hang mit Wasser": "Retaining [Wand:sg] on a hillside with water",
    "Mauer auf Ton": "Retaining [Wand:sg] on clay",
    "Mauer ohne Schicht": "Retaining [Wand:sg] without a layer",
    "Moment M_G": "[Moment:Sg] M_G",
    "Moment M_Q": "[Moment:Sg] M_Q",
    "Normalkraft N_G": "[Normalkraft:Sg] N_G",
    "Normalkraft N_Q": "[Normalkraft:Sg] N_Q",
    "Spiegel hinten t_w": "Water level behind t_w",
    "Spiegel vorn t_1": "Water level in front t_1",
    "Stützmauern": "Retaining [Wand:pl]",
    "Tiefe der Sohle t": "Depth of the [Fundamentsohle:sg] t",
    "Ton unter der Mauer": "Clay below the retaining [Wand:sg]",
    "Waagrechte Kraft H_G": "Horizontal force H_G",
    "Waagrechte Kraft H_Q": "Horizontal force H_Q",
    "Winkelstützmauer": "L-shaped retaining [Wand:sg]",
    "Winkelstützmauer im Kies": "L-shaped retaining [Wand:sg] in gravel",
    "aus Stützmauer «{name}»": "from the retaining [Wand:sg] “{name}”",
    "gehört zur Stützmauer «{name}» – dort ändern":
        "belongs to the retaining [Wand:sg] “{name}” – change it there",
    "Überdeckung der Wand c_W": "[Betonüberdeckung:Sg] of the stem c_W",
    "Durchmesser längs ⌀_l": "Longitudinal diameter ⌀_l",
    "Teilung längs s_l": "Longitudinal [Teilung:sg] s_l",
    "Durchmesser Wand hinten ⌀_W,h": "Diameter stem rear ⌀_W,h",
    "Teilung Wand hinten s_W,h": "[Teilung:Sg] stem rear s_W,h",
    "Durchmesser Wand vorn ⌀_W,v": "Diameter stem front ⌀_W,v",
    "Teilung Wand vorn s_W,v": "[Teilung:Sg] stem front s_W,v",
    "Durchmesser Platte oben ⌀_F,o": "Diameter base top ⌀_F,o",
    "Teilung Platte oben s_F,o": "[Teilung:Sg] base top s_F,o",
    "Durchmesser Platte unten ⌀_F,u": "Diameter base bottom ⌀_F,u",
    "Teilung Platte unten s_F,u": "[Teilung:Sg] base bottom s_F,u",
    (
        "{namen}: Die App weist jetzt auch den Beton nach. Die Bewehrung stand nicht in der Datei;"
        " hier steht eine übliche, bitte anpassen."):
        (
            "{namen}: the app now also checks the [Beton:sg]. The [Bewehrung:sg] was not in the "
            "[Datei:sg]; a usual one is entered here, please adjust it."),
    "Ausladung hinten a_H": "Projection behind a_H",
    "Ausladung vorn a_V": "Projection in front a_V",
    (
        "Aus der Mauer im Gebrauch: die mittlere Pressung in der Sohle, σ = {sigma:.1f} kN/m². Bis"
        " zur wirksamen Spannung, die der Boden dort vor dem Aushub trug, gerechnet ab dem Gelände"
        " vorn, σ'_v = {sigma_v:.1f} kN/m², belastet sie ihn wieder, q_W = {q_W:.1f} kN/m²; der "
        "Rest zum ersten Mal, q_E = {q_E:.1f} kN/m². Die Hinterfüllung belastet den Baugrund auch;"
        " ihre Setzung rechnet die App nicht."):
        (
            "From the [Wand:sg] in service: the mean contact pressure in the [Fundamentsohle:sg], "
            "σ = {sigma:.1f} kN/m². Up to the effective [Spannung:sg] that the [Boden:sg] carried "
            "there before excavation, measured from the terrain in front, σ'_v = {sigma_v:.1f} "
            "kN/m², it presses the [Boden:sg] again, q_W = {q_W:.1f} kN/m²; the rest presses it "
            "for the first time, q_E = {q_E:.1f} kN/m². The backfill also presses on the "
            "[Baugrund:sg]; the app does not compute its [Setzung:sg]."),
    (
        "Eine Mauer von 3 m aus unbewehrtem Beton, oben 0.5 m und unten 2 m breit: ihr Gewicht "
        "hält den Boden. Statt einer Bewehrung prüft die App die Fugen in der Mauer. Erfüllt."):
        (
            "A retaining [Wand:sg] of 3 m in unreinforced [Beton:sg], 0.5 m wide at the top and 2 "
            "m at the bottom: its weight holds the [Boden:sg]. Instead of [Bewehrung:sg], the app "
            "checks the joints in the [Wand:sg]. Satisfied."),
    (
        "Eine Schwergewichtsmauer von 3.5 m, deren Rückseite sich an den Boden lehnt: das "
        "verkleinert den Erddruck. Das Grundwasser drückt auch in ihre Fugen. Erfüllt."):
        (
            "A gravity [Wand:sg] of 3.5 m whose rear face leans on the [Boden:sg]: this reduces "
            "the [Erddruck:sg]. The [Grundwasser:sg] also presses into its joints. Satisfied."),
    "Mauer, an den Boden gelehnt": "Retaining [Wand:sg] leaning on the [Boden:sg]",
    "Schwergewichtsmauer": "Gravity [Wand:sg]",
    "Schwergewichtsmauer im Kies": "Gravity [Wand:sg] in gravel",
    (
        "Zwei Kombinationen der Mauer: ihr Gewicht einmal mit γ_G,sup = {sup:.2f} und mit den "
        "veränderlichen lotrechten Lasten, einmal mit γ_G,inf = {inf:.2f} und ohne sie ({stelle});"
        " massgebend ist die ungünstigere. Der Erddruck trägt in beiden γ_G,Q. Die Tiefe t zählt "
        "ab dem Gelände vorn. Wie gross die Kräfte sind, steht in der Herleitung der Mauer."):
        (
            "Two combinations of the retaining [Wand:sg]: its weight once with γ_G,sup = {sup:.2f}"
            " and with the variable vertical [Last:pl], once with γ_G,inf = {inf:.2f} and without "
            "them ({stelle}); the less favourable one governs. The [Erddruck:sg] carries γ_G,Q in "
            "both. The depth t counts from the terrain in front. How large the forces are is shown"
            " in the [Herleitung:sg] of the [Wand:sg]."),
    (
        "Automatische Kombinationen: Aus diesen Lastfällen gäbe es bis zu {n}, mehr als {max} "
        "bildet das Werkzeug nicht. Lastfälle zusammenlegen oder die Kombinationen von Hand "
        "anlegen."):
        (
            "Automatic combinations: these [Lastfall:pl] would give up to {n}, the tool does not "
            "form more than {max}. Merge [Lastfall:pl] or create the combinations by hand."),
    (
        "Automatische Kombinationen: {n:Beim Lastfall|Bei den Lastfällen} {namen} noch wählen, "
        "welche Einwirkung es ist – bis dahin bilden sich keine."):
        (
            "Automatic combinations: for the {n:[Lastfall:sg]|[Lastfall:pl]} {namen}, still choose"
            " which [Einwirkung:sg] it is – until then none are formed."),
    (
        "Im Lastfall «{name}» ({soll}) liegt eine Last aus einer anderen Einwirkung ({ist}). Sie "
        "zählt mit den Beiwerten des Lastfalls."):
        (
            "The [Lastfall:sg] “{name}” ({soll}) holds a [Last:sg] from another [Einwirkung:sg] "
            "({ist}). It counts with the factors of the [Lastfall:sg]."),
    "h₀ = {h_0:g} m": "h₀ = {h_0:g} m",
    "h₀ = {h_0:g} m aus «{name}»": "h₀ = {h_0:g} m from “{name}”",
    "Bezugshöhe h₀": "Reference [Meereshöhe:sg] h₀",
    (
        "Ein Stahlrahmen unter dem Satteldach einer Halle, alle 5 m einer. Schnee und Wind kommen "
        "aus der App «Schnee und Wind», mal die Einflussbreite: ändert sich dort die Meereshöhe, "
        "ändern sich hier die Momente. Die Kombinationen bilden sich selbst."):
        (
            "A steel [Rahmen:sg] under the [Satteldach:sg] of a hall, one every 5 m. [Schnee:Sg] "
            "and [Wind:sg] come from the “[Schnee:Sg] and [Wind:sg]” app, times the "
            "[Einflussbreite:sg]: if the [Meereshöhe:sg] changes there, the [Biegemoment:pl] "
            "change here. The combinations form by themselves."),
    "Das Balkensystem «{name}» hat noch keine Kombination der Tragsicherheit.":
        "The [Balkensystem:sg] “{name}” does not yet have a combination for [Tragsicherheit:sg].",
    "In keiner Kombination der Tragsicherheit wirkt auf diese Stäbe eine Schnittgrösse.":
        (
            "In no combination for [Tragsicherheit:sg] does [Schnittgrösse:a] act on these "
            "[Stab:pl]."),
    (
        "Massgebend von {n} Stellen aus dem Balkensystem: gerechnet sind alle, hergeleitet ist nur"
        " diese."):
        (
            "Governing among {n} locations from the [Balkensystem:sg]: all are computed, only this"
            " one is written out."),
    (
        "{namen}: Aus dem Balkensystem kommen als Lastfälle nur noch die Kombinationen der "
        "Tragsicherheit. Häufige und quasi-ständige gehen in die Stahlspannungen, seltene in "
        "keinen Nachweis des Querschnitts. Bisher galt jede als Tragsicherheit."):
        (
            "{namen}: only the combinations for [Tragsicherheit:sg] now come from the "
            "[Balkensystem:sg] as [Lastfall:pl]. Frequent and quasi-permanent ones go into the "
            "steel [Spannung:pl], characteristic ones into no [Nachweis:sg] of the "
            "[Querschnitt:sg]. Until now, each one counted as [Tragsicherheit:sg]."),
    (
        "{namen}: Eine Kombination sagt jetzt, wofür sie gilt. Die mit Beiwerten bis 1.0 stehen "
        "unter Gebrauch, selten, die übrigen unter Tragsicherheit. Die Beiwerte bleiben."):
        (
            "{namen}: a combination now says what it applies to. Those with factors up to 1.0 are "
            "under [Gebrauchstauglichkeit:sg], characteristic, the others under "
            "[Tragsicherheit:sg]. The factors stay the same."),
    "Abstand a_o": "Distance a_o",
    "Abstand p_1": "Distance p_1",
    "Abstand p_2": "Distance p_2",
    "Bauzustand": "Construction stage",
    "Dicke t": "Thickness t",
    (
        "Die Schrauben stehen nur 20 mm vom Ende des Blechs. So nah lässt die Norm sie nicht zu: "
        "der Anschluss rechnet nicht, und im Bild steht das Mass rot."):
        (
            "The [Schraube:pl] are only 20 mm from the end of the [Blech:sg]. The [Norm:sg] does "
            "not allow them that close: the connection is not calculated, and in the picture the "
            "dimension is red."),
    (
        "Ein IPE 240 am Steg einer Stütze, mit einer Druckkraft. Das Knicken des Blechs rechnet "
        "die App nicht, ebenso wenig die Biegung im Steg der Stütze: beides bleibt grau und nennt "
        "den Grund."):
        (
            "An IPE 240 on the [Steg:sg] of [Stütze:a], with [Druckkraft:a]. The app does not "
            "calculate [Knicken:sg] of the [Blech:sg], nor the [Biegung:sg] in the [Steg:sg] of "
            "the [Stütze:sg]: both stay grey and state the reason."),
    (
        "Ein IPE 300 an einer HEA 200: ein Fahnenblech 200 × 10 mm, drei Schrauben M20 8.8 und "
        "beidseits eine Kehlnaht von 7 mm, 100 kN Querkraft. Am knappsten sind die Schrauben, "
        "dicht gefolgt vom Loch im Steg des Trägers. Erfüllt."):
        (
            "An IPE 300 on an HEA 200: [Fahnenblech:a] 200 × 10 mm, three M20 8.8 [Schraube:pl] "
            "and on both sides [Kehlnaht:a] of 7 mm, 100 kN [Querkraft:sg]. The [Schraube:pl] have"
            " the least reserve, closely followed by the hole in the [Steg:sg] of the [Träger:sg]."
            " Satisfied."),
    "Fahnenblech": "[Fahnenblech:Sg]",
    "Kehlnaht a": "[Kehlnaht:Sg] a",
    "Mit Wind": "With [Wind:sg]",
    "Nebenträger am Hauptträger": "Secondary [Träger:sg] on main [Träger:sg]",
    (
        "Querkraft und Zug zusammen. Das Blech sitzt höher als die Mitte des Trägers, darum bringt"
        " auch der Zug ein Moment in Schrauben und Naht. Erfüllt."):
        (
            "[Querkraft:Sg] and tension together. The [Blech:sg] sits higher than the middle of "
            "the [Träger:sg], so the tension also causes [Moment:a] in the [Schraube:pl] and the "
            "[Naht:sg]. Satisfied."),
    "Randabstand e_1": "[Rand:Sg] distance e_1",
    "Randabstand e_2": "[Rand:Sg] distance e_2",
    "Randabstand e_T": "[Rand:Sg] distance e_T",
    "Schrauben": "[Schraube:Pl]",
    "Schrauben übereinander": "[Schraube:Pl] one above the other",
    "Spalt g": "Gap g",
    "Stahl des Blechs": "Steel of the [Blech:sg]",
    "Stahl des Trägers": "Steel of the [Träger:sg]",
    "Stahl des tragenden Bauteils": "Steel of the supporting [Bauteil:sg]",
    "Träger an Stütze": "[Träger:Sg] on [Stütze:sg]",
    "Träger mit Zug": "[Träger:Sg] with tension",
    "Träger unter Druck": "[Träger:Sg] in compression",
    "Verbindungen|stahlbau": "Connections",
    "Verbindung|stahlbau": "Connection",
    "Zu nah am Rand": "Too close to the [Rand:sg]",
    "Zu schwacher Anschluss": "Connection too weak",
    (
        "Zwei Schrauben M16 4.6 an einem Blech von 6 mm sollen 120 kN tragen. Man sieht, was alles"
        " nachgibt."):
        (
            "Two M16 4.6 [Schraube:pl] in [Blech:a] of 6 mm are to carry 120 kN. You can see "
            "everything that gives way."),
    "{profil} ist kein I-Profil – dieser Anschluss braucht einen Steg zwischen zwei Flanschen":
        (
            "{profil} is not an I [Profil:sg] – this connection needs [Steg:a] between two "
            "[Flansch:pl]"),
    (
        "Ein IPE 360 am Steg eines IPE 500. Der Nebenträger endet vor den Flanschen, darum ist das"
        " Blech lang; zwei Lochreihen tragen das Moment, das daraus entsteht. Erfüllt."):
        (
            "An IPE 360 on the [Steg:sg] of an IPE 500. The secondary [Träger:sg] ends in front of"
            " the [Flansch:pl], which is why the [Blech:sg] is long; two lines of holes carry the "
            "resulting [Moment:sg]. Satisfied."),
    "Schweissgut f_uE": "[Naht:Sg] metal f_uE",
    "Volle Last": "Full [Last:sg]",
    "Abstand a_1": "Distance a_1",
    "Abstand a_2": "Distance a_2",
    "Abstand a_3": "Distance a_3",
    "Abstand u": "Distance u",
    "Anprall": "Collision",
    "Balken am Schlitzblech": "[Balken:Sg] on [Schlitzblech:a]",
    "Balken mit Verstärkung": "[Balken:Sg] with strengthening",
    "Balken ohne Verstärkung": "[Balken:Sg] without strengthening",
    (
        "Derselbe Balken mit Vollgewindeschrauben quer zur Faser. Ihr Widerstand von 20 kN kommt "
        "aus dem Datenblatt und nimmt den Querzug allein auf. Erfüllt."):
        (
            "The same [Balken:sg] with [Vollgewindeschraube:pl] perpendicular to the grain. Their "
            "[Widerstand:sg] of 20 kN comes from the data sheet and takes the [Querzug:sg] alone. "
            "Satisfied."),
    (
        "Die Stabdübel sitzen nur im oberen Teil eines hohen Balkens. Die Querkraft reisst das "
        "Holz quer zur Faser auf, und die Norm verlangt eine Verstärkung: der Querzug bleibt grau."):
        (
            "The [Stabdübel:pl] sit only in the upper part of a deep [Balken:sg]. The "
            "[Querkraft:sg] splits the [Holz:sg] perpendicular to the grain, and the [Norm:sg] "
            "requires strengthening: the [Querzug:sg] stays grey."),
    (
        "Die vordersten Stabdübel stehen nur 50 mm vom Hirnholz. So nah lässt die Norm sie nicht "
        "zu: der Anschluss rechnet nicht, und im Bild steht das Mass rot."):
        (
            "The foremost [Stabdübel:pl] are only 50 mm from the [Hirnholz:sg]. The [Norm:sg] does"
            " not allow them that close: the connection is not calculated, and the dimension is "
            "shown in red in the picture."),
    (
        "Drei Bleche und zwanzig Stabdübel ⌀16 in feuchtem Holz, mit Zug, Querkraft und Moment. Im"
        " Anprall drückt der Stab: das Knicken der Bleche rechnet die App nicht, es bleibt grau."):
        (
            "Three [Blech:pl] and twenty [Stabdübel:pl] ⌀16 in moist [Holz:sg], with tension, "
            "[Querkraft:sg] and [Moment:sg]. In a collision the [Stab:sg] is in compression: the "
            "app does not calculate [Knicken:sg] of the [Blech:pl], it stays grey."),
    (
        "Ein Stab 160 × 240 mm aus Brettschichtholz GL24h an einem Blech von 8 mm im Schlitz, mit "
        "zwölf Stabdübeln ⌀12, 110 kN Zug. Am knappsten sind die Stabdübel. Erfüllt."):
        (
            "[Stab:A] 160 × 240 mm of glued laminated [Holz:sg] GL24h on [Blech:a] of 8 mm in the "
            "slot, with twelve [Stabdübel:pl] ⌀12, 110 kN tension. The [Stabdübel:pl] are the most"
            " critical. Satisfied."),
    "Knoten mit drei Blechen": "[Knoten:Sg] with three [Blech:pl]",
    "Randabstand e_x": "[Rand:Sg] distance e_x",
    "Randabstand e_z": "[Rand:Sg] distance e_z",
    "Reihen übereinander": "Rows one above the other",
    "Schlitz s": "Slot s",
    "Schlitzblech": "[Schlitzblech:Sg]",
    "Seitenholz t_1": "Side [Holz:sg] t_1",
    "Stabdübel": "[Stabdübel:Pl]",
    "Stabdübel hintereinander": "[Stabdübel:Pl] one behind the other",
    "Ungleiche Teilung": "Uneven arrangement",
    (
        "Vier Stabdübel sollen 100 kN Zug tragen. Sie geben nach, und auch das Holz um sie herum "
        "reisst aus."):
        (
            "Four [Stabdübel:pl] are to carry 100 kN tension. They give way, and the [Holz:sg] "
            "around them tears out as well."),
    (
        "Vier Stabdübel übereinander tragen die Querkraft und das Moment bis zum Gelenk. Sie "
        "reichen fast über die ganze Höhe, darum reisst das Holz nicht quer zur Faser auf. "
        "Erfüllt."):
        (
            "Four [Stabdübel:pl] one above the other carry the [Querkraft:sg] and the [Moment:sg] "
            "up to the [Gelenk:sg]. They extend over almost the full depth, so the [Holz:sg] does "
            "not split perpendicular to the grain. Satisfied."),
    "Vollgewindeschrauben, Datenblatt des Herstellers":
        "[Vollgewindeschraube:Pl], manufacturer’s data sheet",
    "Widerstand R_90": "[Widerstand:Sg] R_90",
    "Zu nah am Hirnholz": "Too close to the [Hirnholz:sg]",
    "Zu wenige Stabdübel": "Too few [Stabdübel:pl]",
    "Zugfestigkeit f_uk": "[Zugfestigkeit:Sg] f_uk",
    "Zugstab am Schlitzblech": "Tension [Stab:sg] on [Schlitzblech:a]",
    (
        "Zwei Bleche, die zu nah beieinander liegen: für ein so dünnes Holz dazwischen gibt die "
        "Norm keine Formel, und die Stabdübel bleiben grau."):
        (
            "Two [Blech:pl] that lie too close together: for such thin [Holz:sg] in between the "
            "[Norm:sg] gives no formula, and the [Stabdübel:pl] stay grey."),
    "die Kombination «{name}» hat ein Moment von {M:g} kNm – diese Verbindung trägt keines":
        "the combination “{name}” has [Moment:a] of {M:g} kNm – this connection carries none",
    "Breite b_p": "Width b_p",
    (
        "Der Wind hebt die Stütze an. Das halten nur Anker im Beton, und die rechnet die App "
        "nicht: der Nachweis bleibt grau und nennt den Grund."):
        (
            "The [Wind:sg] lifts the [Stütze:sg]. Only anchor [Schraube:pl] in the [Beton:sg] hold"
            " that, and the app does not calculate them: the [Nachweis:sg] stays grey and gives "
            "the reason."),
    (
        "Die Platte ist so breit wie die Stütze: für die Naht ringsum bleibt kein Platz. Der Fuss "
        "rechnet nicht, und im Bild steht das Mass rot."):
        (
            "The [Fussplatte:sg] is as wide as the [Stütze:sg]: no room is left for the [Naht:sg] "
            "all around. The base is not calculated, and the dimension is shown in red in the "
            "picture."),
    (
        "Ein Stück HEB 100 unter der Fussplatte hält die Querkraft. Es gibt sie tiefer ab, als sie"
        " ankommt: der Druck muss das Moment daraus aufnehmen. Mit wenig Druck geht das nicht "
        "mehr, es bräuchte Anker, und der Nachweis bleibt grau."):
        (
            "A piece of HEB 100 under the [Fussplatte:sg] holds the [Querkraft:sg]. It releases it"
            " lower down than it arrives: the compression must take the resulting [Moment:sg]. "
            "With little compression that no longer works, anchor [Schraube:pl] would be needed, "
            "and the [Nachweis:sg] stays grey."),
    (
        "Eine HEA 240, eben gesägt, steht auf ihrer Platte auf: die Naht hält nur noch quer. Der "
        "Wind drückt längs der Flansche, und der Sockel ist kaum breiter als die Platte. Erfüllt; "
        "die Mörtelfuge ist dicker als empfohlen."):
        (
            "An HEA 240, sawn flat, rests on its [Fussplatte:sg]: the [Naht:sg] only holds "
            "sideways. The [Wind:sg] pushes along the [Flansch:pl], and the plinth is hardly wider"
            " than the [Fussplatte:sg]. Satisfied; the [Mörtel:sg] joint is thicker than "
            "recommended."),
    (
        "Eine Platte von 12 mm biegt sich neben der Stütze weg und drückt nur auf einer kleinen "
        "Fläche. Auch Naht und Reibung reichen nicht."):
        (
            "A [Fussplatte:sg] of 12 mm bends away beside the [Stütze:sg] and presses on a small "
            "area only. [Naht:Sg] and friction are not enough either."),
    (
        "Eine Stütze HEB 200 auf einer Fussplatte 300 × 300 × 25 mm und 30 mm Mörtel, 1100 kN "
        "Druck und 40 kN Querkraft. Die Reibung hält die Querkraft, und am knappsten ist der Druck"
        " unter der Platte. Erfüllt."):
        (
            "[Stütze:A] HEB 200 on [Fussplatte:a] 300 × 300 × 25 mm and 30 mm of [Mörtel:sg], 1100"
            " kN of compression and 40 kN of [Querkraft:sg]. Friction holds the [Querkraft:sg], "
            "and the tightest is the compression under the [Fussplatte:sg]. Satisfied."),
    "Kehlnaht a_K": "[Kehlnaht:Sg] a_K",
    "Länge h_p": "Length h_p",
    "Länge l_K": "Length l_K",
    "Mörtelfestigkeit f_ck,m": "[Mörtel:Sg] strength f_ck,m",
    "Mörtelfuge t_m": "[Mörtel:Sg] joint t_m",
    "Reibbeiwert μ": "Friction coefficient μ",
    "Stahl der Stütze": "Steel of the [Stütze:sg]",
    "Stützenfuss": "[Stützenfuss:Sg]",
    "Stützenfuss mit Knagge": "[Stützenfuss:Sg] with [Knagge:sg]",
    "Stützenfuss mit Zug": "[Stützenfuss:Sg] in tension",
    "Stützenfuss über Kontakt": "[Stützenfuss:Sg] by contact",
    "Wenig Druck": "Little compression",
    "Wind hebt ab": "[Wind:Sg] uplift",
    "Zu dünne Fussplatte": "[Fussplatte:Sg] too thin",
    "Zu kleine Fussplatte": "[Fussplatte:Sg] too small",
    "Aus dem Balkensystem": "From the [Balkensystem:sg]",
    (
        "Massgebend von {n} Kombinationen aus dem Balkensystem: gerechnet sind alle, hergeleitet "
        "ist nur diese."):
        (
            "Governing of {n} combinations from the [Balkensystem:sg]: all are computed, only this"
            " one is derived."),
    "Noch kein Stabende gewählt.": "No [Stab:sg] end selected yet.",
    "Stahlrahmen": "Steel [Rahmen:sg]",
    "Träger im Stahlrahmen": "[Träger:Sg] in the steel [Rahmen:sg]",
    (
        "V und N kommen von beiden Enden des Trägers im Balkensystem «Stahlrahmen», je "
        "Kombination, die sich dort selbst bildet. Eine neue Last im Rahmen rechnet den Anschluss "
        "neu. Am knappsten sind die Schrauben. Erfüllt."):
        (
            "V and N come from both ends of the [Träger:sg] in the [Balkensystem:sg] “Steel "
            "[Rahmen:sg]”, for each combination that forms there by itself. A new [Last:sg] on the"
            " [Rahmen:sg] recomputes the connection. The [Schraube:pl] are the most critical. "
            "Satisfied."),
    (
        "die Kräfte kommen aus dem Balkensystem «{sandbox.name}» der Sandbox. Es beginnt nach "
        "jedem Laden der Seite neu, und hier rechnete es dann still mit anderem – eine Kopie davon"
        " nehmen (⧉) und die wählen."):
        (
            "the forces come from the [Balkensystem:sg] “{sandbox.name}” of the sandbox. It starts"
            " afresh each time the page is loaded, and here it would then silently calculate with "
            "something else – take a copy of it (⧉) and select that."),
    (
        "in «{kombination}» wirkt {groesse} = {wert} {einheit} ({ende}) – diese Verbindung nimmt "
        "das nicht auf. Im Balkensystem dort ein Gelenk setzen oder eine andere Verbindung wählen"):
        (
            "in “{kombination}”, {groesse} = {wert} {einheit} acts ({ende}) – this connection does"
            " not carry that. Place [Gelenk:a] there in the [Balkensystem:sg] or select another "
            "connection"),
    "{stab} ist im Balkensystem ein {dort}, hier ist {hier} gewählt.":
        "{stab} is {dort} in the [Balkensystem:sg]; here {hier} is selected.",
    "Abstand g": "Distance g",
    "Breite b_K": "Width b_K",
    "Breite b_s": "Width b_s",
    "Dicke t_s": "Thickness t_s",
    (
        "Ein Winkel L 80 × 80 × 8 mit drei Schrauben M20 8.8 an einem Knotenblech von 10 mm, unter"
        " 45° zur Naht, 130 kN Zug. Die Schrauben sitzen neben der Schwerachse des Winkels und "
        "tragen das Moment daraus; am knappsten sind die Schrauben. Erfüllt."):
        (
            "[Winkelprofil:A] L 80 × 80 × 8 with three [Schraube:pl] M20 8.8 on [Knotenblech:a] of"
            " 10 mm, at 45° to the [Naht:sg], 130 kN of tension. The [Schraube:pl] sit beside the "
            "[Schwerachse:sg] of the [Winkelprofil:sg] and carry the resulting [Moment:sg]; the "
            "tightest are the [Schraube:pl]. Fulfilled."),
    "Flachstahl am Knotenblech": "Flat bar on [Knotenblech:a]",
    "Schrauben hintereinander": "[Schraube:Pl] in a row",
    "Stab an Knotenblech": "[Stab:Sg] on [Knotenblech:a]",
    "Stab stösst an die Naht": "[Stab:Sg] runs into the [Naht:sg]",
    "Stahl des Stabs": "Steel of the [Stab:sg]",
    "Verband am Knotenblech": "Bracing on [Knotenblech:a]",
    "Versatz e_N": "Offset e_N",
    "Winkel unter Druck": "[Winkelprofil:Sg] in compression",
    "Winkel α": "Angle α",
    "Wurzelmass w": "Gauge w",
    "Zu wenige Schrauben": "Too few [Schraube:pl]",
    "Zwei Winkel am Knotenblech": "Two [Winkelprofil:pl] on [Knotenblech:a]",
    "die Kombination «{name}» hat eine Querkraft von {V:g} kN – diese Verbindung trägt keine":
        "the combination “{name}” has [Querkraft:a] of {V:g} kN – this connection carries none",
    "Randabstand e_K": "[Rand:Sg] distance e_K",
    (
        "Zwei L 100 × 100 × 10 beidseits eines Blechs von 15 mm, mit vier Schrauben M24, die "
        "zweimal abscheren, 450 kN Zug. Die Naht sitzt neben der Systemlinie und bekommt daraus "
        "ein Moment. Erfüllt."):
        (
            "Two L 100 × 100 × 10 on both sides of [Blech:a] of 15 mm, with four [Schraube:pl] M24"
            " in double [Schub:sg], 450 kN of tension. The [Naht:sg] sits beside the "
            "[Systemlinie:sg] and gets [Moment:a] from it. Fulfilled."),
    (
        "Zwei Schrauben M16 4.6 sollen 150 kN Zug aus einem Winkel übertragen. Das volle Blech "
        "und die Naht halten, die Schrauben und ihre Löcher nicht."):
        (
            "Two [Schraube:pl] M16 4.6 are to transfer 150 kN of tension from [Winkelprofil:a]. "
            "The full [Blech:sg] and the [Naht:sg] hold, the [Schraube:pl] and their holes do not."),
    (
        "Der Winkel endet 20 mm vor der Naht. Weil sie schräg läuft, stösst seine Ecke schon an "
        "sie: der Anschluss rechnet nicht und sagt, wie gross der Abstand sein muss."):
        (
            "The [Winkelprofil:sg] ends 20 mm before the [Naht:sg]. Because that runs at a slant, "
            "its [Ecke:sg] already touches it: the connection does not compute and says how large "
            "the distance must be."),
    (
        "Ein dicker Flachstahl an einem dicken Blech, mit dünnen Schrauben M12. Erfüllt, aber die "
        "Schrauben klemmen mehr als fünfmal ihren Durchmesser, und ein Hinweis sagt es."):
        (
            "A thick flat bar on a thick [Blech:sg], with thin [Schraube:pl] M12. Fulfilled, but "
            "the [Schraube:pl] clamp more than five times their diameter, and the app says so."),
    "Abstand w": "Distance w",
    (
        "Die Spalten stehen nur 70 mm auseinander, neben dem Steg der Stütze und seiner "
        "Ausrundung: der Anschluss rechnet nicht und sagt, wie weit es sein muss."):
        (
            "The vertical lines of [Schraube:pl] are only 70 mm apart, beside the [Steg:sg] of the"
            " [Stütze:sg] and its root fillet: the connection does not compute and says how far it"
            " must be."),
    (
        "Ein IPE 300 an einer HEA 200, mit einer Platte von 10 mm und 2 × 3 Schrauben M20 8.8, V ="
        " 150 kN. Die Platte ist nur am Steg geschweisst: am knappsten ist der Steg neben der "
        "Naht. Erfüllt."):
        (
            "An IPE 300 on an HEA 200, with [Stirnplatte:a] of 10 mm and 2 × 3 [Schraube:pl] M20 "
            "8.8, V = 150 kN. The [Stirnplatte:sg] is welded only to the [Steg:sg]: the tightest "
            "is the [Steg:sg] beside the [Naht:sg]. Fulfilled."),
    "Eine Platte von 5 mm mit vier Schrauben M12 4.6 für V = 160 kN: kein Nachweis ist erfüllt.":
        (
            "[Stirnplatte:A] of 5 mm with four [Schraube:pl] M12 4.6 for V = 160 kN: no "
            "[Nachweis:sg] is fulfilled."),
    "Kein Platz für die Muttern": "No room for the nuts",
    "Kurze Stirnplatte": "Short [Stirnplatte:sg]",
    "Stirnplatte am Hauptträger": "[Stirnplatte:Sg] at the main [Träger:sg]",
    "Stirnplatte mit Zug": "[Stirnplatte:Sg] in tension",
    "Träger mit Stirnplatte": "[Träger:Sg] with [Stirnplatte:sg]",
    "Zu dünne Stirnplatte": "[Stirnplatte:Sg] too thin",
    (
        "Ein Träger am Flansch einer HEB 260, einmal mit 30 kN Druck, einmal mit 30 kN Zug. Druck "
        "geht durch Kontakt. Zug biegt die Platte, und die Norm gibt dafür keine Formel: dieser "
        "Nachweis bleibt grau, die übrigen sind erfüllt."):
        (
            "[Träger:A] on the [Flansch:sg] of an HEB 260, once with 30 kN of compression, once "
            "with 30 kN of tension. Compression passes by contact. Tension bends the "
            "[Stirnplatte:sg], and the [Norm:sg] gives no formula for that: this [Nachweis:sg] "
            "stays grey, the others are fulfilled."),
    (
        "Ein IPE 300 am Steg eines IPE 500, die Platte über der Mitte, mit Wind auch 25 kN Druck. "
        "Druck biegt den Steg quer, und die Norm gibt dafür keine Formel: das bleibt grau. Die "
        "Platte ist dick und biegt sich wenig; ein Hinweis sagt es."):
        (
            "An IPE 300 at the [Steg:sg] of an IPE 500, the [Stirnplatte:sg] above mid-height, "
            "with [Wind:sg] also 25 kN of compression. Compression bends the [Steg:sg] "
            "transversely, and the [Norm:sg] gives no formula for that: it stays grey. The "
            "[Stirnplatte:sg] is thick and bends little; the app says so."),
    "Ausklinkung zu kurz": "[Ausklinkung:Sg] too short",
    "Beidseits ausgeklinkt": "Notched on both sides",
    (
        "Ein IPE 300 am Steg eines IPE 360, beide oben bündig: sein oberer Flansch ist über 75 mm "
        "weggeschnitten. Am Ende der Ausklinkung tragen der Steg und der untere Flansch die "
        "Querkraft und ihr Moment. Erfüllt."):
        (
            "An IPE 300 at the [Steg:sg] of an IPE 360, both flush at the top: its top "
            "[Flansch:sg] is cut away over 75 mm. At the end of the [Ausklinkung:sg], the "
            "[Steg:sg] and the bottom [Flansch:sg] carry the [Querkraft:sg] and its [Moment:sg]. "
            "Fulfilled."),
    "Länge l_A": "Length l_A",
    "Oben ausgeklinkt": "Notched at the top",
    (
        "Sie endet nach 50 mm, noch zwischen den Flanschen des Hauptträgers: der Anschluss rechnet"
        " nicht und sagt, wie lang sie sein muss."):
        (
            "It ends after 50 mm, still between the [Flansch:pl] of the main [Träger:sg]: the "
            "connection does not compute and says how long it must be."),
    "Tiefe h_o": "Depth h_o",
    "Tiefe h_u": "Depth h_u",
    (
        "Zwei gleich hohe Träger, IPE 300, mit einer Stirnplatte: oben und unten ist ausgeklinkt, "
        "und am Ende bleibt nur der Steg. Erfüllt."):
        (
            "Two [Träger:pl] of equal height, IPE 300, with [Stirnplatte:a]: notched top and "
            "bottom, only the [Steg:sg] remains at the end. Fulfilled."),
    (
        "Am tragenden Bauteil sitzen die Schrauben 35 mm neben dem Rücken der Winkel: die Muttern "
        "lägen auf der Ausrundung. Der Anschluss rechnet nicht und nennt das kleinste Mass."):
        (
            "At the supporting [Bauteil:sg], the [Schraube:pl] sit 35 mm from the heel of the "
            "[Winkelprofil:pl]: the nuts would lie on the root fillet. The connection does not "
            "compute and names the smallest dimension."),
    (
        "Derselbe Träger, IPE 300, an zwei Winkeln L 100 x 100 x 10 mit je drei Schrauben M20 8.8 "
        "in jedem Schenkel, unter 150 kN. Vom Rücken der Winkel zu den Schrauben sind es 55 mm: am"
        " knappsten ist die Lochleibung im Steg des Trägers. Erfüllt."):
        (
            "The same [Träger:sg], IPE 300, on two [Winkelprofil:pl] L 100 x 100 x 10 with three "
            "[Schraube:pl] M20 8.8 in each leg, under 150 kN. From the heel of the "
            "[Winkelprofil:pl] to the [Schraube:pl] it is 55 mm: the tightest is [Lochleibung:sg] "
            "in the [Steg:sg] of the [Träger:sg]. Fulfilled."),
    (
        "Ein IPE 300, oben ausgeklinkt, an zwei Winkeln am Steg eines IPE 360. Unter Querkraft "
        "geht er auf. Mit Wind kommt Zug dazu: er biegt die Winkel auf, und dafür gibt die Norm "
        "keine Formel – der Nachweis bleibt offen."):
        (
            "An IPE 300, notched at the top, on two [Winkelprofil:pl] at the [Steg:sg] of an IPE "
            "360. Under [Querkraft:sg] it works out. With [Wind:sg], tension is added: it bends "
            "the [Winkelprofil:pl] open, and the [Norm:sg] gives no formula for that – the "
            "[Nachweis:sg] stays open."),
    (
        "Ein einzelner Winkel L 90 x 90 x 8 mit zwei Schrauben M16 je Schenkel soll 150 kN tragen."
        " Nichts geht auf."):
        (
            "A single [Winkelprofil:sg] L 90 x 90 x 8 with two [Schraube:pl] M16 per leg is to "
            "carry 150 kN. Nothing works out."),
    "Muttern auf der Ausrundung": "Nuts on the root fillet",
    "Nebenträger an zwei Winkeln": "Secondary [Träger:sg] on two [Winkelprofil:pl]",
    "Träger an zwei Winkeln": "[Träger:Sg] on two [Winkelprofil:pl]",
    "Winkelanschluss": "Connection with [Winkelprofil:pl]",
    "Wurzelmass w_1": "Gauge w_1",
    "Wurzelmass w_2": "Gauge w_2",
    "Zu schwacher Winkel": "[Winkelprofil:Sg] too weak",
    "Balken mit Bolzen im Freien": "[Balken:Sg] with [Schraube:pl], outdoors",
    "Balken zwischen zwei Blechen": "[Balken:Sg] between two [Blech:pl]",
    "Bleche aussen": "Outside [Blech:pl]",
    "Bolzen": "[Schraube:Pl]",
    "Bolzen hintereinander": "[Schraube:Pl] in a row",
    "Drei Bolzen übereinander tragen die Querkraft und das Moment bis zum Gelenk. Erfüllt.":
        (
            "Three [Schraube:pl] one above the other carry the [Querkraft:sg] and the [Moment:sg] "
            "up to the [Gelenk:sg]. Satisfied."),
    (
        "Feuchtes Holz, und die Bolzen sitzen nur im oberen Teil des Balkens. Das Holz trägt "
        "weniger, und gegen den Querzug braucht es eine Verstärkung. Erfüllt."):
        (
            "Moist [Holz:sg], and the [Schraube:pl] sit only in the upper part of the [Balken:sg]."
            " The [Holz:sg] carries less, and strengthening is needed against [Querzug:sg]. "
            "Satisfied."),
    (
        "Vier starke Bolzen M20 8.8 in einem Holz von nur 80 mm. Die Bolzen halten, aber das Holz "
        "um sie herum reisst aus."):
        (
            "Four strong [Schraube:pl] M20 8.8 in [Holz:sg] of only 80 mm. The [Schraube:pl] hold,"
            " but the [Holz:sg] around them tears out."),
    "Zu schmales Holz": "[Holz:Sg] too narrow",
    "Zugstab zwischen zwei Blechen": "Tension [Stab:sg] between two [Blech:pl]",
    (
        "Ein Stab aus Brettschichtholz, 120 × 200 mm, zwischen zwei Blechen von 8 mm, mit sechs "
        "Bolzen M16 4.6. Am knappsten sind die Bolzen: drei hintereinander tragen je weniger als "
        "einer allein. Erfüllt."):
        (
            "[Stab:A] of glued laminated [Holz:sg], 120 × 200 mm, between two [Blech:pl] of 8 mm, "
            "with six [Schraube:pl] M16 4.6. The [Schraube:pl] are the most critical: three in a "
            "row each carry less than one alone. Satisfied."),
    "Dicke t_L": "Thickness t_L",
    (
        "Drei Bolzen übereinander und zwei hintereinander tragen Querkraft und Moment über den "
        "Stoss. Stab und Laschen sind aus verschiedenem Holz. Erfüllt."):
        (
            "Three [Schraube:pl] above one another and two in a row carry [Querkraft:sg] and "
            "[Moment:sg] across the splice. [Stab:Sg] and [Lasche:pl] are of different [Holz:sg]. "
            "Satisfied."),
    (
        "Ein Stab, 120 × 200 mm, in der Länge gestossen: zwei Laschen von 80 mm und je Seite sechs"
        " Bolzen M16. Die Kraft biegt die Laschen quer, darum sind sie dicker als der halbe Stab. "
        "Erfüllt."):
        (
            "[Stab:A], 120 × 200 mm, spliced lengthwise: two [Lasche:pl] of 80 mm and six "
            "[Schraube:pl] M16 on each side. The force bends the [Lasche:pl] sideways, so they are"
            " thicker than half the [Stab:sg]. Satisfied."),
    "Gestossener Balken": "Spliced [Balken:sg]",
    (
        "Laschen von nur 30 mm. Die Bolzen halten, aber sie ziehen an der Innenseite der Laschen "
        "und biegen sie: das Holz hält das nicht."):
        (
            "[Lasche:Pl] of only 30 mm. The [Schraube:pl] hold, but they pull at the inner face of"
            " the [Lasche:pl] and bend them: the [Holz:sg] cannot take that."),
    "Laschenstoss": "Splice with [Lasche:pl]",
    "Zu dünne Laschen": "[Lasche:Pl] that are too thin",
    "Zugstab mit Laschen": "Tension [Stab:sg] with [Lasche:pl]",
    (
        "Die Bolzen sitzen nur im unteren Teil des Balkens. Die Querkraft reisst Stab und Laschen "
        "quer zur Faser auf: beide brauchen eine Verstärkung. Erfüllt."):
        (
            "The [Schraube:pl] sit only in the lower part of the [Balken:sg]. The [Querkraft:sg] "
            "splits [Stab:sg] and [Lasche:pl] perpendicular to the grain: both need strengthening."
            " Satisfied."),
    "Stoss mit Verstärkung": "Splice with strengthening",
    "Breite b_2": "Width b_2",
    (
        "Die Bolzen sitzen in der Mitte eines 400 mm hohen Riegels, der Stab zieht quer zu seiner "
        "Faser. Ohne Verstärkung gibt die Norm keinen Widerstand: der Nachweis bleibt grau."):
        (
            "The [Schraube:pl] sit in the middle of [Balken:a] 400 mm deep, the [Stab:sg] pulls "
            "perpendicular to its grain. Without strengthening the [Norm:sg] gives no "
            "[Widerstand:sg]: the [Nachweis:sg] stays grey."),
    (
        "Ein einzelner Bolzen M16 als Gelenk. Er sitzt in der Mitte der Stütze und reisst sie quer"
        " zur Faser auf, darum braucht sie eine Verstärkung. Erfüllt."):
        (
            "A single [Schraube:sg] M16 as [Gelenk:a]. It sits in the middle of the [Stütze:sg] "
            "and splits it perpendicular to the grain, so it needs strengthening. Satisfied."),
    "Gekreuzte Hölzer": "Crossed [Holz:pl]",
    "Höhe h_2": "Depth h_2",
    "Stab am hohen Riegel": "[Stab:Sg] on a deep [Balken:sg]",
    "Winkel γ": "Inclination γ",
    "Zange an der Stütze": "Pair on the [Stütze:sg]",
    "Zange mit einem Bolzen": "Pair with one [Schraube:sg]",
    (
        "Zwei Hölzer, je 60 × 200 mm, fassen eine Stütze, 120 × 200 mm. Vier Bolzen M12 gehen "
        "durch alle drei. Im Holz der Stütze drücken sie quer zur Faser: dort hält es weniger. "
        "Erfüllt."):
        (
            "Two [Holz:pl], each 60 × 200 mm, clasp [Stütze:a], 120 × 200 mm. Four [Schraube:pl] "
            "M12 go through all three. In the [Holz:sg] of the [Stütze:sg] they press "
            "perpendicular to the grain: it holds less there. Satisfied."),
    "Zweites Holz": "Second [Holz:sg]",
    (
        "Eine Strebe unter 45° liegt neben dem Träger und drückt mit 25 kN. Es gibt nur eine "
        "Scherfuge, und die Kraft greift neben der Achse an. Erfüllt."):
        (
            "[Druckstrebe:A] at 45° lies beside the [Balken:sg] and pushes with 25 kN. There is "
            "only one [Schub:sg] plane, and the force acts beside the [Achse:sg]. Satisfied."),
    "Strebe am Träger": "[Druckstrebe:Sg] on the [Balken:sg]",
    "Abstand l_1": "Distance l_1",
    "Abstand l_2": "Distance l_2",
    "Abstand s": "Distance s",
    "Breite b_S": "Width b_S",
    "Schwelle, die sich eindrücken darf": "[Schwelle:Sg] that may be indented",
    "Stütze am Ende der Schwelle": "[Stütze:Sg] at the end of the [Schwelle:sg]",
    "Stütze auf Schwelle": "[Stütze:Sg] on [Schwelle:sg]",
    "Stütze auf der Schwelle": "[Stütze:Sg] on the [Schwelle:sg]",
    "Tiefe h": "Depth h",
    "Tiefe Δh": "Depth Δh",
    "Träger auf dem Unterzug": "[Träger:Sg] on the downstand [Balken:sg]",
    "Träger auf einer Stütze": "[Träger:Sg] on [Stütze:a]",
    "Trägerauflager": "[Auflager:Sg] of [Träger:a]",
    "Verstärkte Ausklinkung": "Strengthened [Ausklinkung:sg]",
    "Vorholz v_l": "Projection v_l",
    "Vorholz v_r": "Projection v_r",
    "Zu tiefe Ausklinkung": "[Ausklinkung:Sg] too deep",
    "die Kombination «{name}» hat eine Normalkraft von {N:g} kN – diese Verbindung trägt keine":
        "the combination “{name}” has [Normalkraft:a] of {N:g} kN – this connection carries none",
    "Überstand ü": "Projection ü",
    "Auflagerlänge l": "[Auflager:Sg] length l",
    "Doppelter Versatz": "Double [Versatz:sg]",
    "Höhe d": "Depth d",
    "Strebe im Versatz": "[Druckstrebe:Sg] in [Versatz:a]",
    "Tiefe t_2": "Depth t_2",
    "Tiefe t_v": "Depth t_v",
    "Versatz": "[Versatz:Sg]",
    "Vorholz a_v": "Projection a_v",
    "Winkel β": "Inclination β",
    "Zu kurzes Vorholz": "Projection too short",
    "Zu tiefer Versatz": "[Versatz:Sg] too deep",
    "Abstand e_A": "Distance e_A",
    "Abstand p_A": "Spacing p_A",
    "Anker je Seite": "[Ankerschraube:Pl] per side",
    "Ankerbolzen, Datenblatt des Herstellers": "[Ankerschraube:Sg], manufacturer’s data sheet",
    "Durchmesser ⌀_A": "Diameter ⌀_A",
    "Eingespannte Stütze": "Fixed [Stütze:sg]",
    "Eingespannter Stützenfuss": "Fixed [Stützenfuss:sg]",
    "Einspannung mit Ankerschrauben": "Fixed base with [Ankerschraube:pl]",
    "Einspannung mit Knagge": "Fixed base with [Knagge:sg]",
    "Kein Platz für die Anker": "No room for the [Ankerschraube:pl]",
    "Lichter Abstand s_A": "Clear distance s_A",
    "Länge l_v": "Length l_v",
    "Widerstand N_Rd,A": "[Widerstand:Sg] N_Rd,A",
    "Zu dünne Platte und zu kurze Anker":
        "[Fussplatte:Sg] too thin and [Ankerschraube:pl] too short",
    "Beton über der Fuge": "[Beton:Sg] above the joint",
    "Betonierfuge": "[Betonierfuge:Sg]",
    "Bewehrungsanschluss": "Connection with [Anschlussbewehrung:pl]",
    "Durchmesser ⌀": "Diameter ⌀",
    "Fuge ohne Stäbe": "Joint without bars",
    "Kein Platz für die Stäbe": "No room for the bars",
    "Länge l_o": "Length l_o",
    "Länge l_u": "Length l_u",
    "Mit Erddruck": "With [Erddruck:sg]",
    "Raue Betonierfuge": "Rough [Betonierfuge:sg]",
    "Streifen b": "Strip b",
    "Teilung s": "[Teilung:Sg] s",
    "Wand auf Fundament": "[Wand:Sg] on [Fundament:sg]",
    "Wand mit Erddruck": "[Wand:Sg] with [Erddruck:sg]",
    "Zu kurze Anschlussstäbe": "[Anschlussbewehrung:Pl] too short",
    "Abstand s_A": "Distance s_A",
    "Dünne Platte unter der Holzstütze": "Thin [Fussplatte:sg] under the [Holz:sg] [Stütze:sg]",
    "Holzstütze auf Beton": "[Holz:Sg] [Stütze:sg] on [Beton:sg]",
    "Holzstütze durch Reibung": "[Holz:Sg] [Stütze:sg] held by friction",
    "Schwelle auf Beton": "[Schwelle:Sg] on [Beton:sg]",
    "Schwelle durch Reibung": "[Schwelle:Sg] held by friction",
    "Schwelle mit Ankern": "[Schwelle:Sg] with anchors",
    "Streifen l": "Strip l",
    "Widerstand V_R": "[Widerstand:Sg] V_R",
    "Widerstand Z_R": "[Widerstand:Sg] Z_R",
    "Zu kleine Platte unter der Holzstütze":
        "[Fussplatte:Sg] too small under the [Holz:sg] [Stütze:sg]",
    "angenommen, für das Beispiel": "assumed, for illustration",
    "Breite b_R": "Width b_R",
    "Dicke t_R": "Thickness t_R",
    "Dicke t_S": "Thickness t_S",
    "Druckspannung η_S": "Compressive [Spannung:sg] η_S",
    "Hoher Träger ohne Rippen": "Deep [Träger:sg] without [Steife:pl]",
    "Kehlnaht a_R": "[Kehlnaht:Sg] a_R",
    "Kehlnaht a_S": "[Kehlnaht:Sg] a_S",
    "Kehlnaht a_f": "[Kehlnaht:Sg] a_f",
    "Kehlnaht a_w": "[Kehlnaht:Sg] a_w",
    "Nur Normalkraft": "[Normalkraft:Sg] only",
    "Rahmenknoten": "[Rahmenknoten:Sg]",
    "Träger biegesteif an Stütze": "[Träger:Sg] rigidly joined to [Stütze:sg]",
    "Zu breite Rippen": "[Steife:Pl] too wide",
    "Zu viel Zug": "Too much tension",
    "Zwei Stegbleche": "Two [Stegblech:pl]",
    "Überstand c_o": "Projection c_o",
    "Rahmenecke mit Rippen": "[Ecke:Sg] of the [Rahmen:sg] with [Steife:pl]",
    "Abstand p_z": "Distance p_z",
    "Breite b_I": "Width b_I",
    "Breite b_L": "Width b_L",
    "Dicke t_I": "Thickness t_I",
    "Fuge g": "Gap g",
    "Schrauben am Flansch hintereinander": "[Schraube:Pl] in line at the [Flansch:sg]",
    "Schrauben am Steg hintereinander": "[Schraube:Pl] in line at the [Steg:sg]",
    "Schrauben am Steg übereinander": "[Schraube:Pl] at the [Steg:sg], one above the other",
    "Trägerstoss": "[Trägerstoss:Sg]",
    "Trägerstoss, Laschen aussen und innen": "[Trägerstoss:Sg], [Lasche:pl] outside and inside",
    "Trägerstoss, nur die Flansche tragen M": "[Trägerstoss:Sg], only the [Flansch:pl] carry M",
    "Trägerstoss, zu hohe Laschen": "[Trägerstoss:Sg], [Lasche:pl] too high",
    "Träger mit Laschen gestossen": "[Träger:Sg] spliced with [Lasche:pl]",
    "Stützenstoss": "[Stützenstoss:Sg]",
    "Stütze mit Kontakt gestossen": "[Stütze:Sg] spliced with contact",
    "Stützenstoss, Druck durch die Laschen":
        "[Stützenstoss:Sg], compression through the [Lasche:pl]",
    "Stützenstoss mit viel Druck": "[Stützenstoss:Sg] with high compression",
    "Schrauben nebeneinander|holz": "Screws side by side",
    "Schrauben übereinander|holz": "Screws one above the other",
    "Vollgewindeschrauben": "[Vollgewindeschraube:Pl]",
    "Abstand a_y": "Distance a_y",
    "Abstand a_z": "Distance a_z",
    "Abstand c": "Distance c",
    "Abstand o": "Distance o",
    "Gewinde l_1": "Thread l_1",
    "Gewinde l_2": "Thread l_2",
    "Mindestabstand a_e": "Minimum distance a_e",
    "Mindestabstand a_x": "Minimum distance a_x",
    "Knickwiderstand R_k": "[Knicken:Sg] [Widerstand:sg] R_k",
    "Zugwiderstand R_t": "Tensile [Widerstand:sg] R_t",
    "Gewinde zu nah am Hirnholz": "Thread too close to the [Hirnholz:sg]",
    "Kurze Schrauben im hohen Träger": "Short screws in the high [Träger:sg]",
    "Nebenträger mit schrägen Schrauben": "Secondary [Träger:sg] with inclined screws",
    "Schrauben nur auf Zug": "Screws in tension only",
    "Verstärkter hoher Träger": "Strengthened high [Träger:sg]",
    "Schräge Schrauben nach Norm": "Inclined screws according to the [Norm:sg]",
    "Balken mit Lochblechen": "[Balken:Sg] with perforated [Blech:pl]",
    "Eiche ohne Vorbohrung": "Oak without predrilling",
    "Eiche, vorgebohrt": "Oak, predrilled",
    "Kurze Nägel": "Short nails",
    "Loch d_0": "Hole d_0",
    "Lochbleche": "Perforated [Blech:pl]",
    "Lochraster": "Hole spacing",
    "Länge l": "Length l",
    "Nägel": "Nails",
    "Nägel hintereinander": "Nails one behind the other",
    "Zugstab mit Lochblechen": "Tension [Stab:sg] with perforated [Blech:pl]",
    "Genagelte Laschen": "Nailed [Lasche:pl]",
    "Zugstab mit genagelten Laschen": "Tension [Stab:sg] with nailed [Lasche:pl]",
    "Eiche mit Rillennägeln": "Oak with ring shank nails",
    "Dünne Laschen": "Thin [Lasche:pl]",
    "Laschen zu dünn für die Nägel": "[Lasche:Pl] too thin for the nails",
    "Genagelter Balkenstoss": "[Balken:Sg] with nailed splice",
    "Abstand z_o": "Distance z_o",
    "Abstand z_u": "Distance z_u",
    "Balkenschuh": "[Balkenschuh:Sg]",
    "Höhe h_S": "Height h_S",
    "Mit Druck": "With compression",
    "Nebenträger im Balkenschuh": "Secondary [Träger:sg] in [Balkenschuh:a]",
    "Nebenträger zu tief": "Secondary [Träger:sg] too low",
    "Niedriger Schuh": "Low hanger",
    "Niedriger Schuh, verstärkt": "Low hanger, reinforced",
    "Schuh ohne Datenblatt": "Hanger without data sheet",
    "Widerstand längs": "[Widerstand:Sg] lengthwise",
    "Widerstand nach oben": "[Widerstand:Sg] upwards",
    "Widerstand nach unten": "[Widerstand:Sg] downwards",
    "Schuh mit Wind": "Hanger with [Wind:sg]",
    "Winkelverbinder": "[Winkelverbinder:Pl]",
    "Balken auf Eiche": "[Balken:Sg] on oak",
    "Balken mit zwei Winkeln": "[Balken:Sg] with two [Winkelverbinder:pl]",
    "Ein einzelner Winkel": "A single [Winkelverbinder:sg]",
    "Winkel ohne Halt längs": "[Winkelverbinder:Pl] without hold lengthwise",
    "Zu lange Nägel": "Nails too long",
    "Lagerplatte über der Wand": "[Lagerplatte:Sg] beyond the [Wand:sg]",
    "Länge l_p": "Length l_p",
    "Schwerer Träger auf der Wand": "Heavy [Träger:sg] on the [Wand:sg]",
    "Träger auf Beton": "[Träger:Sg] on [Beton:sg]",
    "Träger auf der Wand": "[Träger:Sg] on the [Wand:sg]",
    "Kleine Lagerplatte am Rand": "Small [Lagerplatte:sg] at the [Rand:sg]",
    "Randabstand a_R": "Distance from [Rand:sg] a_R",
    "Abstand der Last a_c": "Distance of the [Last:sg] a_c",
    "Auskragung l_K": "Projection l_K",
    "Breite b_P": "Width b_P",
    "Dicke der Stütze h_S": "Thickness of the [Stütze:sg] h_S",
    "Hohe Konsole, gerade Stäbe": "Deep [Konsole:sg], straight bars",
    "Höhe vorn h_v": "Depth at the front h_v",
    "Konsole an der Stütze": "[Konsole:Sg] on the [Stütze:sg]",
    "Last vor der Konsole": "[Last:Sg] in front of the [Konsole:sg]",
    "Länge in der Stütze l_S": "Length in the [Stütze:sg] l_S",
    "Länge l_P": "Length l_P",
    "Zu niedrige Konsole": "[Konsole:Sg] too shallow",
    "Zu schwache Konsole": "[Konsole:Sg] too weak",
    "Nur Wind": "[Wind:Sg] only",
    "Abstand des Lagers a_c": "Distance of the [Lager:sg] a_c",
    "Anzahl Bügel": "Number of [Bügel:pl]",
    "Anzahl Stäbe unten": "Number of bars at the bottom",
    "Ausgeklinkter Träger": "Dapped-end [Träger:sg]",
    "Ausgeklinktes Auflager": "Dapped end",
    "Durchmesser ⌀_h": "Diameter ⌀_h",
    "Durchmesser ⌀_u": "Diameter ⌀_u",
    "Erster Bügel e_1": "First [Bügel:sg] e_1",
    "Hoher Träger, gerade Stäbe": "Deep [Träger:sg], straight bars",
    "Höhe der Nase h": "Depth of the nib h",
    "Höhe des Trägers h_T": "Depth of the [Träger:sg] h_T",
    "Länge der Nase l_N": "Length of the nib l_N",
    "Länge im Träger l_S": "Length in the [Träger:sg] l_S",
    "Zu lange Nase": "Nib too long",
    "Zu schwache Nase": "Nib too weak",
    "Zugband endet in den Bügeln": "[Zugband:Sg] ends within the [Bügel:pl]",
    "Abstand der Bügel s_h": "Spacing of the [Bügel:pl] s_h",
    "Abstand der Querkraft e": "Distance of the [Querkraft:sg] e",
    "Ankerplatte": "[Ankerplatte:Sg]",
    "Ankerplatte in der Stütze": "[Ankerplatte:Sg] in the [Stütze:sg]",
    "Blechdicke t_B": "[Blech:Sg] thickness t_B",
    "Bolzen durch die Wand": "Studs through the [Wand:sg]",
    "Bolzen nebeneinander n": "Studs side by side n",
    "Dicke der Platte t_P": "Thickness of the [Ankerplatte:sg] t_P",
    "Dicke des Betons d_W": "Thickness of the [Beton:sg] d_W",
    "Grosse Ankerplatte": "Large [Ankerplatte:sg]",
    "Höhe der Platte h_P": "Height of the [Ankerplatte:sg] h_P",
    "Höhe des Blechs h_B": "Height of the [Blech:sg] h_B",
    "Kopf ⌀ d_K": "Head ⌀ d_K",
    "Köpfe am Rand": "Heads close to the [Rand:sg]",
    "Kopfhöhe k": "Head height k",
    "Länge h": "Length h",
    "Nebeneinander g": "Side by side g",
    "Nur Zug": "Tension only",
    "Rand oben c_o": "[Rand:Sg] at top c_o",
    "Rand seitlich c_s": "[Rand:Sg] at the side c_s",
    "Rand unten c_u": "[Rand:Sg] at bottom c_u",
    "Schaft ⌀ d": "Shank ⌀ d",
    "Streckgrenze f_y,B": "[Fliessgrenze:Sg] f_y,B",
    "Träger an der Wand": "[Träger:Sg] on the [Wand:sg]",
    "Übereinander p": "One above the other p",
    "Viel Zug": "Much tension",
    "Zugfestigkeit f_u,B": "[Zugfestigkeit:Sg] f_u,B",
    "Zu weit vor der Platte": "Too far from the [Ankerplatte:sg]",
    "Durchmesser ⌀_r": "Diameter ⌀_r",
    "Durchmesser ⌀_v": "Diameter ⌀_v",
    "Festigkeit des Vergusses f_ck,m": "Strength of the grout f_ck,m",
    "Höhe der Stütze h": "Depth of the [Stütze:sg] h",
    "Köcher": "[Köcher:Sg]",
    "Köcher mit rauen Flächen": "[Köcher:Sg] with keyed faces",
    "Nur Druck": "Compression only",
    "Ringe oben n_o": "Hoops at the top n_o",
    "Ringe unten n_u": "Hoops at the bottom n_u",
    "Senkrechte Stäbe n_v": "Vertical bars n_v",
    "Stütze im Köcher": "[Stütze:Sg] in the [Köcher:sg]",
    "Verguss t_m": "Grout t_m",
    "Wanddicke d_w": "[Wand:Sg] thickness d_w",
    "Wind ohne Last": "[Wind:Sg] without [Last:sg]",
    "Zu dünne Wände": "[Wand:Pl] too thin",
    "Zu knapper Köcher": "[Köcher:Sg] too tight",
    "Anschluss": "Attachment",
    "Höhe z": "Height z",
    "Kreuzung mit fünf Anschlüssen": "Crossing with five attachments",
    "Noch ohne Verbindung": "Still without a connection",
    "Querträger, vorn und hinten": "Cross [Träger:sg], front and back",
    "Riegel am Stützenkopf": "[Balken:Sg] at the head of the [Stütze:sg]",
    "Riegel, beidseits": "[Balken:Sg], both sides",
    "Stahlknoten": "Steel joint",
    "Strebe unter dem Riegel": "Brace below the [Balken:sg]",
    "Stütze mit zwei Trägern": "[Stütze:Sg] with two [Träger:pl]",
    "Stützenkopf mit Strebe": "Head of [Stütze:a] with a brace",
    "Zu dünne Stütze": "[Stütze:Sg] too slender",
    "Zugstab am Stützenkopf": "Tension [Stab:sg] at the head of the [Stütze:sg]",
    "Zwei am selben Ort": "Two in the same place",
    (
        "am Knoten sitzt die Verbindung «{sandbox.name}» der Sandbox. Sie beginnt nach jedem Laden"
        " der Seite neu, und hier rechnete es dann still mit anderem – eine Kopie davon nehmen (⧉)"
        " und die wählen."):
        (
            "the connection “{sandbox.name}” of the sandbox sits at the joint. It starts afresh "
            "each time the page is loaded, and here it would then silently calculate with "
            "something else – take a copy of it (⧉) and select that."),
    "bei Anschluss {n} ist noch keine Verbindung gewählt":
        "no connection selected yet for attachment {n}",
    (
        "die Stütze endet am Knoten, über ihm wirkt nichts – die Kombination «{name}» ausschalten "
        "oder entfernen: gerechnet werden die der Anschlüsse"):
        (
            "the [Stütze:sg] ends at the joint, nothing acts above it – switch off or remove the "
            "combination “{name}”: those of the attachments are used"),
    "die Verbindung von Anschluss {n} fehlt – eine andere wählen":
        "the connection of attachment {n} is missing – select another one",
    (
        "die Verbindung «{name}» hat keine Kombination «{kombination}» – am Knoten wirken alle mit"
        " demselben Namen zusammen"):
        (
            "the connection “{name}” has no combination “{kombination}” – at the joint, all with "
            "the same name act together"),
    (
        "die Verbindung «{name}» nimmt «{kombination}» von mehreren Stabenden – für den Knoten "
        "braucht sie genau eines"):
        (
            "the connection “{name}” takes “{kombination}” from several [Stab:sg] ends – for the "
            "joint it needs exactly one"),
    "die Verbindung «{name}» rechnet nicht – warum, steht bei ihr":
        "the connection “{name}” does not calculate – it says why there",
    "noch kein Anschluss": "no attachment yet",
    "{name} ({seite})": "{name} ({seite})",
    "«{name}» hat noch {n} {n:Kombination|Kombinationen}, die der Knoten nicht rechnet: {namen}.":
        (
            "“{name}” has {n} more {n:combination|combinations} that the joint does not use: "
            "{namen}."),
    "«{name}» rechnet mit einem anderen Stahl der Stütze als der Knoten – denselben wählen":
        (
            "“{name}” assumes a different steel for the [Stütze:sg] than the joint – select the "
            "same one"),
    "«{name}» rechnet mit einer Stütze {dort}, der Knoten mit einer {hier} – dieselbe wählen":
        "“{name}” assumes [Stütze:a] {dort}, the joint one {hier} – select the same one",
    "Flaches Rohr am Knotenblech": "Flat [Rohr:sg] on [Knotenblech:a]",
    "Länge l_S": "Length l_S",
    "Rohr an Knotenblech": "[Rohr:Sg] on [Knotenblech:a]",
    "Rohr unter Druck": "[Rohr:Sg] in compression",
    "Rohr zu nah an der Naht": "[Rohr:Sg] too close to the [Naht:sg]",
    "Rundrohr am Knotenblech": "Round [Rohr:sg] on [Knotenblech:a]",
    "Schlitz s_R": "Slot s_R",
    "Strebe aus einem Rohr": "Brace made of [Rohr:a]",
    "Zu kurze Nähte am Rohr": "[Naht:Pl] at the [Rohr:sg] too short",
    "{profil} ist kein Rohr": "{profil} is not [Rohr:a]",
    "Rundrohr mit kürzeren Nähten": "Round [Rohr:sg] with shorter [Naht:pl]",
    (
        "«{name}» sitzt an keiner Stütze aus Stahl – an einen Knoten geht ein Fahnenblech, eine "
        "kurze Stirnplatte, ein Winkelanschluss, ein Stab oder Rohr an Knotenblech oder ein "
        "Rahmenknoten"):
        (
            "“{name}” does not sit on a steel [Stütze:sg] – a joint takes [Fahnenblech:a], a short"
            " [Stirnplatte:sg], angle cleats, [Stab:a] or [Rohr:a] on [Knotenblech:a] or "
            "[Rahmenknoten:a]"),
    (
        "Ein L 120 × 80 × 10, der kürzere Schenkel am Blech, 80 kN Druck. Er liegt nur auf einer "
        "Seite und biegt das Blech quer: ob es knickt, rechnet die App dann nicht."):
        (
            "An L 120 × 80 × 10, the shorter leg against the [Blech:sg], 80 kN of compression. It "
            "lies on one side only and bends the [Blech:sg] out of plane: the app then does not "
            "compute whether it buckles."),
    "Andere Stütze als am Knoten": "Different [Stütze:sg] than at the [Knoten:sg]",
    "Aus dem Stahlknoten": "From the steel joint",
    "Blech in der Fussplatte": "[Blech:Sg] inside the [Fussplatte:sg]",
    "Den gewählten Stahlknoten gibt es nicht mehr – einen anderen wählen.":
        "The selected steel joint no longer exists – choose another one.",
    "Der Stahlknoten «{name}» rechnet noch nicht – warum, steht bei ihm.":
        "The steel joint “{name}” does not calculate yet – the reason is shown there.",
    "Fuss mit Strebe": "Base with a brace",
    "Fuss mit zwei Streben": "Base with two braces",
    "Fuss unter einem leeren Knoten": "Base below an empty [Knoten:sg]",
    "Gelenkiger Fuss mit Streben": "Pinned base with braces",
    "Knoten ohne Anschluss": "[Knoten:Sg] without attachment",
    (
        "Massgebend von {n} Kombinationen aus dem Stahlknoten: gerechnet sind alle, hergeleitet "
        "ist nur diese."):
        (
            "Governing of {n} combinations from the steel joint: all are computed, only this one "
            "is derived."),
    "Strebe des Verbands": "Brace of the bracing",
    "Strebe links am Fuss": "Brace on the left of the base",
    "Strebe rechts am Fuss": "Brace on the right of the base",
    "Stütze über dem Fuss": "[Stütze:Sg] above its base",
    "Zwei Streben über dem Fuss": "Two braces above the base",
    (
        "der Stahlknoten «{name}» rechnet mit einem anderen Stahl der Stütze als der Fuss – "
        "denselben wählen"):
        (
            "the steel joint “{name}” uses a different steel for the [Stütze:sg] than the base – "
            "choose the same one"),
    (
        "der Stahlknoten «{name}» rechnet mit einer Stütze {dort}, der Fuss mit einer {hier} – "
        "dieselbe wählen"):
        "the steel joint “{name}” uses [Stütze:a] {dort}, the base {hier} – choose the same one",
    (
        "die Kräfte kommen aus dem Stahlknoten und aus dem Balkensystem – eines davon abwählen, "
        "sonst zählen sie doppelt"):
        (
            "the forces come from the steel joint and from the [Balkensystem:sg] – deselect one of"
            " them, otherwise they count twice"),
    (
        "in «{kombination}» bleibt am Fuss ein Moment von {wert} kNm – das nimmt nur der "
        "eingespannte Stützenfuss auf"):
        (
            "in “{kombination}”, [Moment:a] of {wert} kNm remains at the base – only the fixed "
            "[Stützenfuss:sg] takes it"),
    (
        "in «{kombination}» bleibt am Fuss {groesse} = {wert} {einheit} – dieser Fuss nimmt das "
        "nicht auf"):
        (
            "in “{kombination}”, {groesse} = {wert} {einheit} remains at the base – this base does"
            " not take it"),
    "«{name}» ist kein Stahlknoten": "“{name}” is not a steel joint",
    (
        "«{name}» reicht in die Fussplatte: ihre Unterkante muss bei z = {ab:.0f} mm oder tiefer "
        "liegen"):
        (
            "“{name}” reaches into the [Fussplatte:sg]: its underside must lie at z = {ab:.0f} mm "
            "or lower"),
    "Abstand vom Ende": "Distance from the end",
    "Abstand x": "Distance x",
    "Blech auf dem Flansch": "[Blech:Sg] on the [Flansch:sg]",
    "Drehung im Grundriss": "Turn in plan",
    "Drehung um die eigene Achse": "Turn about its own [Achse:sg]",
    "Fahne": "[Fahnenblech:Sg]",
    "Fahne am Rechteckrohr": "[Fahnenblech:Sg] on a rectangular hollow [Profil:sg]",
    "Fahne am Steg": "[Fahnenblech:Sg] on the [Steg:sg]",
    "Freier Knoten": "Free-form joint",
    "Fuge {n} verbindet ein Teil mit sich selbst": "Fastening {n} connects a part to itself",
    "Gehalten": "Held",
    "Kräfte der Kombinationen": "Forces of the combinations",
    "Lage x": "Position x",
    "Lage y": "Position y",
    "Lage z": "Position z",
    "Lasche": "[Lasche:Sg]",
    "Lasche längs geschweisst": "[Lasche:Sg] welded lengthwise",
    "Neben der Achse": "Beside the [Achse:sg]",
    "Obere Strebe": "Upper brace",
    "Schrauben nebeneinander": "[Schraube:Pl] side by side",
    "Schräger Träger an der Stütze": "Inclined [Träger:sg] on the [Stütze:sg]",
    "Strebe mit zwei Wegen": "Brace with two paths",
    "Strebe ohne Fuge": "Brace without a fastening",
    "Strebe zu nah am Rand": "Brace too close to the [Rand:sg]",
    "Teil {n}": "Part {n}",
    "Torsion M_x": "[Torsion:Sg] M_x",
    "Träger rundum geschweisst": "[Träger:Sg] welded all round",
    "Untere Strebe": "Lower brace",
    "Zwei Streben an einem Blech": "Two braces on one [Blech:sg]",
    "am gehaltenen Ende wirkt eine Kraft – sie ginge nirgends durch den Knoten":
        "a force acts at the held end – it would not pass through the joint anywhere",
    "bei Fuge {n} ist noch nicht gewählt, welche zwei Teile sie verbindet":
        "for fastening {n} it has not been chosen yet which two parts it connects",
    "bei Kraft {n} ist noch keine Kombination gewählt, die es gibt":
        "for force {n} no existing combination has been chosen yet",
    "bei Kraft {n} ist noch nicht gewählt, an welchem Teil sie wirkt":
        "for force {n} it has not been chosen yet on which part it acts",
    "die Kraft an «{teil}» gilt {weg:.0f} mm vor seinem Ende, und es ist nur {l:.0f} mm lang":
        (
            "the force on “{teil}” applies {weg:.0f} mm before its end, and it is only {l:.0f} mm "
            "long"),
    "noch kein Teil": "no part yet",
    "noch nicht gewählt, an welchem Ende V, N und M der Kombinationen wirken":
        "it has not been chosen yet at which end V, N and M of the combinations act",
    "zwei Teile haben dieselbe Kennung": "two parts have the same identifier",
    (
        "{profil} geht an diesem Knoten nicht: es braucht ebene Wände, ein I-Profil oder ein "
        "Rechteckrohr"):
        (
            "{profil} does not work at this joint: flat sides are needed, an I [Profil:sg] or a "
            "rectangular hollow one"),
    "Blech unter Druck auf dem Flansch": "[Blech:Sg] in compression on the [Flansch:sg]",
    "Teil|knoten": "Part",
    "Fahne über dem Träger": "[Fahnenblech:Sg] above the [Träger:sg]",
    "Pfosten": "Post",
}
