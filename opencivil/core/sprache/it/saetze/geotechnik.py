# Die Sätze aus opencivil/geotechnik/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "1 bei rauer Sohle mit dem Bruch im Boden, ½ bis ⅔ bei glatter mit dem Bruch in der Fuge; "
        "δ_k höchstens 35°"):
        (
            "1 per base ruvida con [Bruch:sg] nel terreno, da ½ a ⅔ per base liscia con [Bruch:sg]"
            " nel giunto; δ_k al massimo 35°"),
    "Abstand {wer} von der Ecke, längs {laengs}": "Distanza {wer} [Ecke:dal], lungo {laengs}",
    "Angaben zum Fundament": "Dati [Fundament:del]",
    "Auflast neben dem Fundament": "[Auflast:Sg] accanto [Fundament:al]",
    "Boden": "Terreno",
    "Breite des Fundaments": "Larghezza [Fundament:del]",
    "Dauernde Auflast neben dem Fundament": "[Auflast:Sg] permanente accanto [Fundament:al]",
    (
        "Der Grundwasserspiegel liegt im Gleitkörper (T < H). Das Kapitel verlangt dafür eine "
        "Stabilitätsberechnung; gerechnet wird mit γ' wie in Lage 2, auf der sicheren Seite."):
        (
            "[Grundwasserspiegel:Il] si trova [Gleitkörper:nel] (T < H). Il capitolo richiede per "
            "questo [Berechnung:un] di stabilità; si calcola con γ' come nel caso 2, a favore di "
            "sicurezza."),
    "Einwirkung normal zur Sohle": "[Einwirkung:Sg] normale [Fundamentsohle:al]",
    "Erfüllungsgrad Setzung": "[Erfüllungsgrad:Sg] [Setzung:del]",
    "Erfüllungsgrad {self.THEMA}": "[Erfüllungsgrad:Sg] {self.THEMA}",
    "Erstbelastung": "Primo [Last:sg]",
    "Gelände und Grundwasser": "Terreno e [Grundwasser:sg]",
    "Geländeneigung": "Pendenza del terreno",
    "Gewicht Gleitkörper": "Peso [Gleitkörper:del]",
    "Gleiten – {k.name}": "[Gleiten:Sg] – {k.name}",
    "Gleitwiderstand": "[Widerstand:Sg] allo [Gleiten:sg]",
    "Grundbruch – {k.name}": "[Grundbruch:Sg] – {k.name}",
    "Grundwasser": "[Grundwasser:Sg]",
    "Grundwasser im Gleitkörper, unter der Sohle":
        "[Grundwasser:Sg] [Gleitkörper:nel], sotto [Fundamentsohle:il]",
    "Grundwasser ohne Einfluss: undrainiert, totale Spannungen":
        "[Grundwasser:Sg] senza influenza: non drenato, [Spannung:pl] totali",
    "Grösste Dicke einer Teilschicht": "Spessore massimo di uno strato parziale",
    (
        "Ist die Klammer eines Lastneigungsfaktors kleiner als null, gilt null: die Last ist so "
        "stark geneigt, dass die Auflast oder das Gewicht des Gleitkörpers nichts mehr trägt."):
        (
            "Se la parentesi di un fattore di inclinazione [Last:del] è minore di zero, vale zero:"
            " [Last:il] è così inclinato che [Auflast:il] o il peso [Gleitkörper:del] non porta "
            "più nulla."),
    "Kohäsion": "[Kohäsion:Sg]",
    "Kohäsion, Bemessungswert": "[Kohäsion:Sg], [Bemessungswert:sg]",
    "Kohäsion, charakteristisch": "[Kohäsion:Sg], caratteristica",
    "Lage 1: Grundwasser über der Sohle": "Caso 1: [Grundwasser:sg] sopra [Fundamentsohle:il]",
    "Lage 2: Grundwasser auf Höhe der Sohle":
        "Caso 2: [Grundwasser:sg] al livello [Fundamentsohle:del]",
    "Lage 3: Grundwasser tiefer als der Gleitkörper":
        "Caso 3: [Grundwasser:sg] più in basso [Gleitkörper:del]",
    "Länge des Fundaments": "Lunghezza [Fundament:del]",
    "Mitte": "Centro",
    "Neigung der Sohle": "Inclinazione [Fundamentsohle:del]",
    "Neigung des Geländes": "Inclinazione del terreno",
    "Oberkante Terrain bis Unterkante Fundament":
        "Dalla quota del terreno all’intradosso [Fundament:del]",
    "Partialfaktor": "[Partialfaktor:Sg]",
    "Pressung aus Erstbelastung": "Pressione da primo [Last:sg]",
    "Pressung aus Wiederbelastung": "Pressione da ricarico",
    "Pressung in der Sohle": "Pressione [Fundamentsohle:sul]",
    "Punkt K": "Punto K",
    "Raumlast des Bodens unter Auftrieb": "[Raumlast:Sg] del terreno immerso",
    "Raumlast des Bodens, ohne Partialfaktor":
        "[Raumlast:Sg] del terreno, senza [Partialfaktor:sg]",
    "Raumlast des Grundwassers": "[Raumlast:Sg] [Grundwasser:del]",
    "Reibung der Sohle": "Attrito [Fundamentsohle:sul]",
    "Reibungswinkel, Bemessungswert": "[Reibungswinkel:Sg], [Bemessungswert:sg]",
    "Reibungswinkel, charakteristisch": "[Reibungswinkel:Sg], caratteristico",
    "Seitliche Auflast": "[Auflast:Sg] laterale",
    "Setzung – {fundament.name}": "[Setzung:Sg] – {fundament.name}",
    "Sohlneigung": "Inclinazione della base",
    "Sohlreibung": "Attrito alla base",
    "Sohlreibungswinkel im Verhältnis zum Reibungswinkel, δ_k/φ'_k":
        "Attrito alla base rispetto [Reibungswinkel:al], δ_k/φ'_k",
    "Teilschichten": "Strati parziali",
    "Teilschichten höchstens": "Strati parziali al massimo",
    "Tiefe der Sohle": "Profondità [Fundamentsohle:del]",
    "Tiefe der Sohle unter Terrain": "Profondità [Fundamentsohle:del] sotto il terreno",
    "Tiefe des höchsten Grundwasserspiegels unter Terrain":
        "Profondità [Grundwasserspiegel:del] più alto sotto il terreno",
    "Totale Spannungen, mit der undrainierten Scherfestigkeit s_u,k":
        "[Spannung:Pl] totali, con [Scherfestigkeit:il] non drenata s_u,k",
    "Tragfähigkeitsfaktoren": "[Tragfähigkeitsfaktor:Pl]",
    "Undrainierte Scherfestigkeit, Bemessungswert":
        "[Scherfestigkeit:Sg] non drenata, [Bemessungswert:sg]",
    "Undrainierte Scherfestigkeit, charakteristisch":
        "[Scherfestigkeit:Sg] non drenata, caratteristica",
    "Widerstandsbeiwert des Grundbruchs und des Gleitens":
        "[Widerstandsbeiwert:Sg] per [Grundbruch:il] e [Gleiten:il]",
    "Wiederbelastung": "Ricarico",
    "Wirksame Spannungen, mit dem Reibungswinkel φ'_k und der Kohäsion c'_k":
        "[Spannung:Pl] efficaci, con [Reibungswinkel:il] φ'_k e [Kohäsion:il] c'_k",
    "Zulässige Setzung": "[Setzung:Sg] ammissibile",
    "Zulässige Setzung, je Bauwerk festzulegen":
        "[Setzung:Sg] ammissibile, da stabilire per ogni [Bauwerk:sg]",
    "auf beiden Seiten mindestens über L_Gl; sie wirkt günstig":
        "su entrambi i lati almeno su L_Gl; agisce in modo favorevole",
    (
        "b_γ mit tan φ wie in Tabelle 9.2.18 – im Text des Kapitels steht tan α; die Tabelle und "
        "die Formel für b_q rechnen mit tan φ."):
        (
            "b_γ con tan φ come nella tabella 9.2.18 – il testo del capitolo riporta tan α; la "
            "tabella e la formula di b_q usano tan φ."),
    "bis zu der Spannung, die der Boden schon getragen hat":
        "fino [Spannung:al] che il terreno ha già sopportato",
    "der Mitte": "del centro",
    "die kürzere Seite": "il lato corto",
    "jede Schicht wird in gleich dicke Teilschichten geteilt":
        "ogni strato è suddiviso in strati parziali di uguale spessore",
    "positiv, wenn das Gelände auf der Seite von T abfällt":
        "positivo se il terreno scende dal lato di T",
    "positiv, wenn die Sohle in Richtung von T ansteigt":
        "positivo se [Fundamentsohle:il] sale in direzione di T",
    "schlaff – Mitte": "flessibile – centro",
    "starr – Punkt K": "rigida – punto K",
    "was darüber hinausgeht und den Boden zum ersten Mal belastet":
        "ciò che va oltre e costituisce un primo [Last:sg] del terreno",
    "M_E-Wert der #, Erstbelastung": "Valore M_E di #, primo [Last:sg]",
    "M_E-Wert der #, Wiederbelastung": "Valore M_E di #, ricarico",
    (
        "T_Ed > s_u · b · L: die Last ist zu stark geneigt, der Lastneigungsfaktor ist nicht "
        "bestimmt – kein Grundbruchwiderstand."):
        (
            "T_Ed > s_u · b · L: [Last:il] è troppo inclinato, il fattore d’inclinazione "
            "[Last:del] non è definito – [Widerstand:nessun] [Grundbruch:al]."),
    (
        "teilt den Grundbruch- und den Gleitwiderstand; in der Regel 1.0 bis 1.2, 1.0 nur bei "
        "bewährten, zuverlässigen Verfahren"):
        (
            "divide [Widerstand:i] [Grundbruch:al] e [Gleiten:al]; di regola da 1.0 a 1.2, 1.0 "
            "solo per [Verfahren:pl] collaudati e affidabili"),
    "schlaff, Mitte": "flessibile, centro",
    "starr, Punkt K": "rigida, punto K",
    "Grundbruch: {name}": "[Grundbruch:Sg]: {name}",
    "Setzung: {name}": "[Setzung:Sg]: {name}",
    "Formfaktor der Kohäsion": "Fattore di forma [Kohäsion:del]",
    "Formfaktor der seitlichen Auflast": "Fattore di forma [Auflast:del] laterale",
    "Formfaktor des Gleitkörpergewichts": "Fattore di forma del peso [Gleitkörper:del]",
    "Formfaktor, undrainiert": "Fattore di forma, non drenato",
    "Tiefenfaktor der Kohäsion": "Fattore di profondità [Kohäsion:del]",
    "Tiefenfaktor der seitlichen Auflast": "Fattore di profondità [Auflast:del] laterale",
    "Tiefenfaktor des Gleitkörpergewichts": "Fattore di profondità del peso [Gleitkörper:del]",
    "Tiefenfaktor, undrainiert": "Fattore di profondità, non drenato",
    "Geländeneigungsfaktor der Kohäsion": "Fattore di inclinazione del terreno [Kohäsion:del]",
    "Geländeneigungsfaktor, undrainiert": "Fattore di inclinazione del terreno, non drenato",
    "Sohlneigungsfaktor der Kohäsion": "Fattore di inclinazione della base [Kohäsion:del]",
    "Sohlneigungsfaktor der seitlichen Auflast":
        "Fattore di inclinazione della base [Auflast:del] laterale",
    "Sohlneigungsfaktor des Gleitkörpergewichts":
        "Fattore di inclinazione della base del peso [Gleitkörper:del]",
    "Sohlneigungsfaktor, undrainiert": "Fattore di inclinazione della base, non drenato",
    "Lastneigungsfaktor der Kohäsion": "Fattore di inclinazione [Last:del] [Kohäsion:del]",
    "Lastneigungsfaktor der seitlichen Auflast":
        "Fattore di inclinazione [Last:del] [Auflast:del] laterale",
    "Lastneigungsfaktor des Gleitkörpergewichts":
        "Fattore di inclinazione [Last:del] del peso [Gleitkörper:del]",
    "Lastneigungsfaktor, undrainiert": "Fattore di inclinazione [Last:del], non drenato",
    "Tragfähigkeitsfaktor der Kohäsion": "[Tragfähigkeitsfaktor:Sg] [Kohäsion:del]",
    "Tragfähigkeitsfaktor der seitlichen Auflast":
        "[Tragfähigkeitsfaktor:Sg] [Auflast:del] laterale",
    "Tragfähigkeitsfaktor des Gleitkörpergewichts":
        "[Tragfähigkeitsfaktor:Sg] del peso [Gleitkörper:del]",
    "Tiefenfaktor, undrainiert, t < b": "Fattore di profondità, non drenato, t < b",
    "Tiefenfaktor, undrainiert, t ≥ b": "Fattore di profondità, non drenato, t ≥ b",
    "Geländeneigungsfaktor der Auflast und des Gleitkörpers":
        "Fattore di inclinazione del terreno [Auflast:del] e [Gleitkörper:del]",
    "Abstand des Grundwassers unter der Sohle":
        "Distanza [Grundwasser:del] sotto [Fundamentsohle:il]",
    "Abstand des Grundwasserspiegels unter der Sohle":
        "Distanza [Grundwasserspiegel:del] sotto [Fundamentsohle:il]",
    (
        "Am Fuss der untersten Schicht, z = {z} m unter der Sohle, kommt noch J = {J} der Pressung"
        " an; darunter gilt der Baugrund als unzusammendrückbar ({kap})."):
        (
            "Alla base dello strato più profondo, z = {z} m sotto [Fundamentsohle:il], arriva "
            "ancora J = {J} della pressione; al di sotto [Baugrund:il] è considerato "
            "incomprimibile ({kap})."),
    (
        "Die Kraft T in der Sohle muss die Sohlfuge aufnehmen: drainiert durch Reibung zwischen "
        "Fundament und Boden, undrainiert durch die Scherfestigkeit des Bodens. Ein Erdwiderstand "
        "vor dem Fundament wird nicht angesetzt."):
        (
            "Il giunto alla base deve assorbire la forza T [Fundamentsohle:sul]: in condizioni "
            "drenate per attrito tra [Fundament:sg] e terreno, in condizioni non drenate per "
            "[Scherfestigkeit:il] del terreno. Non si considera [Erdwiderstand:nessun] davanti "
            "[Fundament:al]."),
    "Die Setzung braucht mindestens eine Schicht.": "[Setzung:Il] richiede almeno uno strato.",
    (
        "Einflussfaktor nach Boussinesq in der Tiefe z: die vier Rechtecke, die sich im Punkt "
        "treffen"):
        (
            "Fattore d’influenza secondo Boussinesq alla profondità z: i quattro rettangoli che si"
            " incontrano nel punto"),
    "Einflussfaktor unter dem Punkt K": "Fattore d’influenza sotto il punto K",
    "Einflussfaktor unter der Mitte": "Fattore d’influenza sotto il centro",
    "Einwirkung in der Sohle": "[Einwirkung:Sg] [Fundamentsohle:sul]",
    "Erweiterte Tragfähigkeitsformel": "Formula estesa della capacità portante",
    "Form, Tiefe, Gelände und Sohle": "Forma, profondità, terreno e base",
    "Für das Gleitkörpergewicht gilt derselbe Faktor: g_γ = g_q.":
        "Per il peso [Gleitkörper:del] vale lo stesso fattore: g_γ = g_q.",
    "Gleitkörper und Grundwasser": "[Gleitkörper:Sg] e [Grundwasser:sg]",
    "Gleitwiderstand, undrainiert": "[Widerstand:Sg] allo [Gleiten:sg], non drenato",
    "Grundbruchwiderstand": "[Widerstand:Sg] alla [Grundbruch:sg]",
    (
        "Jede Schicht in gleich dicke Teilschichten von höchstens Δz_max = {dz} m; J an Ober- und "
        "Unterkante, gemittelt ({kap}). z ab der Sohle."):
        (
            "Ogni strato in strati parziali di uguale spessore di al massimo Δz_max = {dz} m; J al"
            " limite superiore e inferiore, mediato ({kap}). z a partire [Fundamentsohle:dal]."),
    "Lage des Punktes längs {laengs}": "Posizione del punto lungo {laengs}",
    "Neigung der Last": "Inclinazione [Last:del]",
    "Raumlast des Grundwassers, «{name}»": "[Raumlast:Sg] [Grundwasser:del], «{name}»",
    "Raumlast im Gleitkörper": "[Raumlast:Sg] [Gleitkörper:nel]",
    "Raumlast im Gleitkörper, unter Wasser": "[Raumlast:Sg] [Gleitkörper:nel], sotto falda",
    "Raumlast im Gleitkörper, über dem Wasser": "[Raumlast:Sg] [Gleitkörper:nel], sopra falda",
    "Reichweite des Gleitkörpers": "Estensione [Gleitkörper:del]",
    "Reichweite des Gleitkörpers neben dem Fundament":
        "Estensione [Gleitkörper:del] accanto [Fundament:al]",
    "Schlaffes Fundament: gerechnet wird unter der Mitte, wo die Setzungsmulde am tiefsten ist.":
        (
            "[Fundament:Sg] flessibile: si calcola sotto il centro, dove la conca di [Setzung:sg] "
            "è più profonda."),
    "Setzung aus Erstbelastung": "[Setzung:Sg] da primo [Last:sg]",
    "Setzung aus Wiederbelastung": "[Setzung:Sg] da ricarico",
    "Setzung einer Teilschicht": "[Setzung:Sg] di uno strato parziale",
    "Setzung gegen zulässige Setzung": "[Setzung:Sg] rispetto al [Setzung:sg] ammissibile",
    "Setzung je Schicht": "[Setzung:Sg] per strato",
    "Setzung je Teilschicht": "[Setzung:Sg] per strato parziale",
    (
        "Starres Fundament: gerechnet wird im kennzeichnenden Punkt K – dort setzt sich die "
        "schlaffe Last so stark, wie sich das starre Fundament im Mittel setzt."):
        (
            "[Fundament:Sg] rigida: si calcola nel punto caratteristico K – lì [Last:il] "
            "flessibile cede quanto cede in media [Fundament:il] rigida."),
    "Tiefe des Gleitkörpers": "Profondità [Gleitkörper:del]",
    "Tiefe des Gleitkörpers unter der Sohle":
        "Profondità [Gleitkörper:del] sotto [Fundamentsohle:il]",
    "Tragfähigkeitsformel undrainiert": "Formula della capacità portante, non drenato",
    (
        "Unter der Last drückt sich das Korngerüst des Bodens zusammen. Je Teilschicht zählt die "
        "Zusatzspannung, die von der Pressung in der Sohle in ihrer Tiefe noch ankommt, und der "
        "M_E-Wert ihrer Schicht: was den Boden nur wieder so stark belastet, wie er schon einmal "
        "belastet war, mit dem Modul der Wiederbelastung M'_E, was darüber hinausgeht, mit dem der"
        " Erstbelastung M_E. Unter der untersten Schicht gilt der Baugrund als unzusammendrückbar."):
        (
            "Sotto [Last:il] lo scheletro granulare del terreno si comprime. Per ogni strato "
            "parziale contano [Spannung:il] aggiuntiva che arriva ancora alla sua profondità dalla"
            " pressione [Fundamentsohle:sul], e il valore M_E del suo strato: ciò che ricarica il "
            "terreno solo fino al livello già sopportato, con il modulo di ricarico M'_E; ciò che "
            "va oltre, con quello di primo [Last:sg] M_E. Sotto lo strato più profondo "
            "[Baugrund:il] è considerato incomprimibile."),
    (
        "Unter der Sohle bildet sich beim Grundbruch ein Gleitkörper, der den Boden seitlich "
        "hinaus und nach oben drückt. Die erweiterte Tragfähigkeitsformel setzt seinen Widerstand "
        "aus drei Teilen zusammen: der Kohäsion, der seitlichen Auflast neben dem Fundament und "
        "dem Gewicht des Gleitkörpers – je mit einem Tragfähigkeitsfaktor und den Korrekturen für "
        "Form, Tiefe, Lastneigung, Geländeneigung und Sohlneigung."):
        (
            "Nella [Grundbruch:sg] si forma sotto [Fundamentsohle:il] [Gleitkörper:un] che spinge "
            "il terreno lateralmente e verso l’alto. La formula estesa della capacità portante "
            "compone la sua [Widerstand:sg] di tre parti: [Kohäsion:il], [Auflast:il] laterale "
            "accanto [Fundament:al] e il peso [Gleitkörper:del] – ciascuna con "
            "[Tragfähigkeitsfaktor:un] e le correzioni per forma, profondità, inclinazione "
            "[Last:del], inclinazione del terreno e inclinazione della base."),
    (
        "Wird ein gesättigter Ton schnell belastet, kann das Porenwasser nicht entweichen: es gilt"
        " φ = 0, und an die Stelle der Kohäsion tritt die undrainierte Scherfestigkeit s_u. Die "
        "Korrekturen stehen dann nicht als Faktoren, sondern als Summanden in der Klammer."):
        (
            "Se un’argilla satura viene caricata rapidamente, l’acqua interstiziale non può "
            "fuoriuscire: vale φ = 0, e al posto [Kohäsion:del] subentra [Scherfestigkeit:il] non "
            "drenata s_u. Le correzioni compaiono allora non come fattori, ma come addendi nella "
            "parentesi."),
    "des Punktes K": "del punto K",
    "Überlagerung auf Höhe der Sohle": "Sovrapressione litostatica alla quota [Fundamentsohle:del]",
    "Überlagerung auf Höhe der Sohle, Grundwasser tiefer":
        (
            "Sovrapressione litostatica alla quota [Fundamentsohle:del], [Grundwasser:sg] più "
            "profonda"),
    "Überlagerung auf Höhe der Sohle, totale Spannung":
        "Sovrapressione litostatica alla quota [Fundamentsohle:del], [Spannung:sg] totale",
    "Überlagerung auf Höhe der Sohle, {lage}":
        "Sovrapressione litostatica alla quota [Fundamentsohle:del], {lage}",
    (
        "γ_R = 1.0: SIA 267:2013 lässt das nur bei bewährten, zuverlässigen Verfahren zu "
        "(8.5.2.1), sonst gilt bis 1.2. Die Tragfähigkeitsformel nennt das Buch eine Näherung "
        "(Kap. 9.2.9)."):
        (
            "γ_R = 1.0: SIA 267:2013 lo ammette solo per [Verfahren:pl] collaudati e affidabili "
            "(8.5.2.1); altrimenti vale fino a 1.2. Il libro definisce la formula della capacità "
            "portante un’approssimazione (cap. 9.2.9)."),
    (
        "σ_f ist negativ: die Formel gibt keinen Widerstand, N_Rd ist null (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "σ_f è negativo: la formula non dà [Widerstand:nessun], N_Rd è nullo (per "
            "impostazione, non verificato [Norm:nel])."),
    "Bruchspannung in der Sohle": "[Spannung:Sg] di [Bruch:sg] [Fundamentsohle:sul]",
    "Bruchspannung in der Sohle, undrainiert":
        "[Spannung:Sg] di [Bruch:sg] [Fundamentsohle:sul], non drenato",
    "Der Nachweis «{thema}» braucht mindestens eine Kombination.":
        "[Nachweis:Il] «{thema}» richiede almeno una combinazione.",
    (
        "Die Kohäsion zählt in der Sohlfuge nicht: SIA 267:2013, 8.4.1.2, lässt sie nur zu, wo "
        "sicher ist, dass sie dauerhaft bleibt."):
        (
            "[Kohäsion:Il] non conta nel giunto alla base: SIA 267:2013, 8.4.1.2, la ammette solo "
            "dove è certo che permanga stabilmente."),
    "Sohlreibungswinkel, Bemessungswert": "Attrito alla base, [Bemessungswert:sg]",
    "Winkel der Einbindetiefe": "Misura angolare [Einbindetiefe:del]",
    "Winkel der Einbindetiefe, in Grad": "Misura angolare [Einbindetiefe:del], in gradi",
    "Sohlreibungswinkel, charakteristisch": "Attrito alla base, [charakteristischer Wert:sg]",
    "Schicht {nummer}: {name}": "Strato {nummer}: {name}",
    (
        "Der Boden ist bis H_Gl unter der Sohle einheitlich, wie das Buch es voraussetzt (Kap. "
        "9.2.10). Bei Schichten erlaubt SIA 267:2013, 8.4.4.1, vorsichtig gemittelte Werte über "
        "die Schichten, die der Bruch erfasst."):
        (
            "Il terreno è omogeneo fino a H_Gl sotto [Fundamentsohle:il], come presuppone il libro"
            " (cap. 9.2.10). In presenza di strati, SIA 267:2013, 8.4.4.1, ammette valori mediati "
            "con prudenza sugli strati interessati [Bruch:dal]."),
    "drainiert": "drenato",
    "Ausmitte, bezogen auf den Kern": "[Ausmitte:Sg] riferita [Querschnittskern:al]",
    "Bezogene Ausmitte": "[Ausmitte:Sg] relativa",
    "Die Fuge klafft höchstens bis zur Achse":
        "Il giunto alla base si apre al massimo fino [Achse:al]",
    "Die Resultierende liegt im Kern": "La risultante sta [Querschnittskern:nel]",
    "Grenzausmitte: die doppelte Kernweite":
        "[Ausmitte:Sg] limite: il doppio del raggio [Querschnittskern:del]",
    "Grenze nach (39)": "Limite secondo (39)",
    "Kernweite": "Raggio [Querschnittskern:del]",
    "Rand des Kerns": "[Rand:Sg] [Querschnittskern:del]",
    "Wirksame Breite": "Larghezza efficace",
    (
        "Das Gelände fällt mit β = {beta:.1f}° steiler ab als φ'_k = {phi:.1f}°: der Erdwiderstand"
        " nach Coulomb verlangt β ≥ −φ'_k."):
        (
            "Con β = {beta:.1f}° il terreno scende più ripido di φ'_k = {phi:.1f}°: "
            "[Erdwiderstand:il] secondo Coulomb richiede β ≥ −φ'_k."),
    (
        "Das Gelände steigt mit β = {beta:.1f}° steiler an als φ'_k = {phi:.1f}°: der "
        "Ruhedruckbeiwert gilt nur für β ≤ φ'_k ({stelle})."):
        (
            "Con β = {beta:.1f}° il terreno sale più ripido di φ'_k = {phi:.1f}°: il coefficiente "
            "di [Erddruck:sg] a riposo vale solo per β ≤ φ'_k ({stelle})."),
    (
        "Das Gelände steigt mit β = {beta:.1f}° steiler an als φ'_k = {phi:.1f}°: der aktive "
        "Erddruck nach Coulomb verlangt β ≤ φ'_k."):
        (
            "Con β = {beta:.1f}° il terreno sale più ripido di φ'_k = {phi:.1f}°: [Erddruck:il] "
            "attiva secondo Coulomb richiede β ≤ φ'_k."),
    (
        "Der Wandreibungswinkel δ = {delta:.1f}° ist dem Betrag nach grösser als φ'_k / 2 = "
        "{halb:.1f}°: mit ebener Gleitfläche überschätzt Coulomb dann den Erdwiderstand ({kap})."):
        (
            "L’attrito [Wand:sul] δ = {delta:.1f}° supera in valore assoluto φ'_k / 2 = "
            "{halb:.1f}°: con [Gleitfläche:un] piana Coulomb sovrastima allora [Erdwiderstand:il] "
            "({kap})."),
    (
        "Eine Wand mit α = {alpha:.1f}° liegt flach – ihre Neigung gegen die Lotrechte muss unter "
        "90° bleiben."):
        (
            "[Wand:Un] con α = {alpha:.1f}° è coricata – la sua inclinazione rispetto alla "
            "verticale deve restare sotto 90°."),
    (
        "Mit α = {alpha:.1f}° und β = {beta:.1f}° schliessen Wand und Gelände keinen Keil ein – α "
        "+ β muss zwischen −90° und 90° liegen."):
        (
            "Con α = {alpha:.1f}° e β = {beta:.1f}° [Wand:il] e il terreno non racchiudono alcun "
            "cuneo – α + β deve stare tra −90° e 90°."),
    (
        "Mit δ = {delta:.1f}° und α = {alpha:.1f}° wirkt der Erddruck nicht gegen die Wand – |δ − "
        "α| muss unter 90° bleiben."):
        (
            "Con δ = {delta:.1f}° e α = {alpha:.1f}° [Erddruck:il] non agisce contro [Wand:il] – "
            "|δ − α| deve restare sotto 90°."),
    (
        "Mit φ'_k = {phi:.1f}°, δ = {delta:.1f}°, α = {alpha:.1f}° und β = {beta:.1f}° gibt "
        "Coulomb keinen endlichen Erdwiderstand."):
        (
            "Con φ'_k = {phi:.1f}°, δ = {delta:.1f}°, α = {alpha:.1f}° e β = {beta:.1f}° Coulomb "
            "non dà [Erdwiderstand:nessun] finita."),
    "Raumlast des Bodens unter dem Grundwasser, gesättigt":
        "[Raumlast:Sg] [Boden:del] sotto [Grundwasser:il], saturo",
    "der Boden «{name}» hat keine undrainierte Scherfestigkeit s_u,k":
        "[Boden:il] «{name}» non ha [Scherfestigkeit:sg] non drenata s_u,k",
    (
        "der Boden «{name}» hat keinen Reibungswinkel φ'_k; ohne Reibung undrainiert rechnen, mit "
        "s_u,k"):
        (
            "[Boden:il] «{name}» non ha [Reibungswinkel:un] φ'_k; senza attrito calcolare in "
            "condizioni non drenate, con s_u,k"),
    "der Boden «{name}» hat weder Reibungswinkel φ'_k noch Kohäsion c'_k":
        "[Boden:il] «{name}» non ha né [Reibungswinkel:sg] φ'_k né [Kohäsion:sg] c'_k",
    "die Kohäsion zählt nur, wo sie dauerhaft wirkt ({stelle})":
        "[Kohäsion:il] conta solo dove agisce in modo permanente ({stelle})",
    "{was}, «{boden}»": "{was}, «{boden}»",
    "Abstand {wer} vom Rand": "Distanza {wer} [Rand:dal]",
    (
        "Allgemeines Abscheren. Unter Einzel- und Streifenfundamenten, schlaffen Platten und "
        "Bauwerken ohne genügende Steifigkeit rät das Buch, örtliches Abscheren anzunehmen oder "
        "mit einer Breite von etwa b/2 zu rechnen: der Boden kann dort auf beiden Seiten zugleich "
        "brechen ({stelle})."):
        (
            "[Schub:Sg] generale. Sotto plinti e [Fundament:pl] nastriformi, [Platte:pl] "
            "flessibili e [Bauwerk:pl] senza [Steifigkeit:sg] sufficiente, il libro consiglia di "
            "assumere un [Schub:sg] locale o di calcolare con una larghezza di circa b/2: lì "
            "[Boden:il] può rompersi su entrambi i lati contemporaneamente ({stelle})."),
    "Breite und Länge zählen": "Contano larghezza e lunghezza",
    (
        "Die Kombination gilt für Grundbruch, Gleiten und Kippen zugleich. Fürs Kippen gehört sie "
        "nach Typ 1 gebildet ({stelle}): mit Werten nach Typ 2, etwa N mit 1.35·G, wäre die "
        "haltende Normalkraft zu gross."):
        (
            "La combinazione vale insieme per [Grundbruch:il], [Gleiten:il] e il ribaltamento. Per"
            " il ribaltamento va formata secondo il tipo 1 ({stelle}): con valori secondo il tipo "
            "2, per esempio N con 1.35·G, [Normalkraft:il] stabilizzante sarebbe troppo grande."),
    (
        "Die Last steht ausmittig: gerechnet wird auf der wirksamen Fläche, auf der sie mittig "
        "steht ({stelle})."):
        (
            "[Last:Il] è eccentrico: si calcola sulla superficie efficace su cui è centrato "
            "({stelle})."),
    (
        "Die Resultierende liegt ausserhalb der Sohle: es bleibt keine wirksame Fläche – kein "
        "Widerstand."):
        (
            "La risultante cade fuori [Fundamentsohle:dal]: non resta alcuna superficie efficace –"
            " [Widerstand:nessun]."),
    (
        "Einflussfaktor des Streifens: die Eckformel, wenn die Länge a gegen unendlich geht – je "
        "Seite des Punktes zwei Rechtecke, nach beiden Richtungen längs"):
        (
            "Fattore d’influenza [Fundament:del] nastriforme: la formula [Ecke:del] quando la "
            "lunghezza a tende all’infinito – da ogni lato del punto due rettangoli, in lungo "
            "nelle due direzioni"),
    "Jede Kombination steht ausmittig: ihr Formfaktor folgt bei ihr, aus b' und L'.":
        "Ogni combinazione è eccentrica: il suo fattore di forma segue con essa, da b' e L'.",
    "Jede Kombination steht ausmittig: ihre Formfaktoren folgen bei ihr, aus b' und L'.":
        "Ogni combinazione è eccentrica: i suoi fattori di forma seguono con essa, da b' e L'.",
    (
        "Kippen ist ein Grenzzustand Typ 1: die Last muss so nahe bei der Mitte der Sohle stehen, "
        "dass die Fuge höchstens bis zur Achse des Fundaments klafft. Ihre Ausmitte ist darum "
        "höchstens die Grenzausmitte, die doppelte Kernweite."):
        (
            "Il ribaltamento è uno stato limite di tipo 1: [Last:il] deve agire così vicino al "
            "centro [Fundamentsohle:del] che il giunto si apre al massimo fino [Achse:al] "
            "[Fundament:del]. La sua [Ausmitte:sg] è quindi al massimo [Ausmitte:il] limite, il "
            "doppio del raggio [Querschnittskern:del]."),
    "Kippen – {k.name}": "Ribaltamento – {k.name}",
    "L − 2·|e_L| ist kürzer als b − 2·|e_b|: die kürzere Seite gilt als Breite b'.":
        "L − 2·|e_L| è più corto di b − 2·|e_b|: il lato più corto vale come larghezza b'.",
    "Moment um die Längsachse, es schiebt die Last quer":
        "[Moment:Sg] attorno [Achse:al] longitudinale; sposta [Last:il] trasversalmente",
    "Moment um die Querachse, es schiebt die Last längs":
        "[Moment:Sg] attorno [Achse:al] trasversale; sposta [Last:il] longitudinalmente",
    "Ohne Moment steht die Last mittig → kein Nachweis.":
        "Senza [Moment:sg] [Last:il] è centrato → [Nachweis:nessun].",
    "Reibungswinkel des Gleitkörpers": "[Reibungswinkel:Sg] [Gleitkörper:del]",
    "Reibungswinkel des Gleitkörpers, ohne den Teil des örtlichen Abscherens":
        "[Reibungswinkel:Sg] [Gleitkörper:del], senza la riduzione per il [Schub:sg] locale",
    "Schlaffer Streifen: gerechnet wird unter der Mitte, wo die Setzungsmulde am tiefsten ist.":
        (
            "[Fundament:Sg] nastriforme flessibile: si calcola sotto il centro, dove il bacino di "
            "[Setzung:sg] è più profondo."),
    "So lang, dass die Enden nicht zählen: L geht gegen unendlich":
        "Così lunga che le estremità non contano: L tende all’infinito",
    (
        "Starrer Streifen: gerechnet wird im kennzeichnenden Punkt K, 0.13 B vom Rand, wie am "
        "Rechteck, dessen Länge gegen unendlich geht."):
        (
            "[Fundament:Sg] nastriforme rigida: si calcola nel punto caratteristico K, a 0.13 B "
            "[Rand:dal], come per un rettangolo la cui lunghezza tende all’infinito."),
    "Streifen, je Meter": "[Fundament:Sg] nastriforme, per metro",
    "Streifen: L geht gegen unendlich und b/L gegen null – der Formfaktor ist null.":
        (
            "[Fundament:Sg] nastriforme: L tende all’infinito e b/L a zero – il fattore di forma è"
            " nullo."),
    "Streifen: L geht gegen unendlich und b/L gegen null – die Formfaktoren sind 1.":
        (
            "[Fundament:Sg] nastriforme: L tende all’infinito e b/L a zero – i fattori di forma "
            "valgono 1."),
    (
        "T_Ed > s_u · b: die Last ist zu stark geneigt, der Lastneigungsfaktor ist nicht bestimmt "
        "– kein Grundbruchwiderstand."):
        (
            "T_Ed > s_u · b: [Last:il] è troppo inclinato, il fattore d’inclinazione [Last:del] "
            "non è definito – [Widerstand:nessun] [Grundbruch:al]."),
    "Wirksame Länge": "Lunghezza efficace",
    (
        "Örtliches Abscheren: die Formel rechnet mit φ_eff und c_eff aus 2/3 von φ'_k und c'_k "
        "({stelle})."):
        (
            "[Schub:Sg] locale: la formula usa φ_eff e c_eff ricavati da 2/3 di φ'_k e c'_k "
            "({stelle})."),
    "Streifen|fundament": "[Fundament:Sg] nastriforme",
    (
        "Den Gleitkörper misst der ganze Reibungswinkel: so ist er grösser, und das Grundwasser "
        "reicht eher in ihn hinein – auf der sicheren Seite (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "[Gleitkörper:Il] è dimensionata con [Reibungswinkel:il] intero: così è più grande, e "
            "[Grundwasser:il] vi arriva prima – a favore di sicurezza (per impostazione, non "
            "verificato [Norm:nel])."),
    (
        "Steht die Last ausmittig, gilt im Tiefenfaktor und für den Gleitkörper weiter das ganze "
        "b: das Buch sagt nicht, welches. Mit b ist der Tiefenfaktor kleiner und der Gleitkörper "
        "grösser, so dass das Grundwasser eher in ihn reicht – beides auf der sicheren Seite (nach"
        " Vorgabe, nicht nachgeschlagen)."):
        (
            "Se [Last:il] è eccentrico, nel fattore di profondità e per [Gleitkörper:il] vale "
            "ancora l’intero b: il libro non dice quale. Con b il fattore di profondità è più "
            "piccolo e [Gleitkörper:il] più grande, così che [Grundwasser:il] vi arriva prima – "
            "entrambi a favore di sicurezza (per impostazione, non verificato [Norm:nel])."),
    (
        "Steht die Last ausmittig, gilt im Tiefenfaktor weiter das ganze b: das Buch sagt nicht, "
        "welches. Mit b ist er kleiner – auf der sicheren Seite (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "Se [Last:il] è eccentrico, nel fattore di profondità vale ancora l’intero b: il libro"
            " non dice quale. Con b è più piccolo – a favore di sicurezza (per impostazione, non "
            "verificato [Norm:nel])."),
    "Ausmitte der Last an der Sohle": "[Ausmitte:Sg] [Last:del] [Fundamentsohle:sul]",
    (
        "Der Gleitkörper reicht bis H_Gl = {H:.2f} m unter die Sohle, in den Boden «{name}», der "
        "{tiefe:.2f} m unter ihr beginnt. Gerechnet ist allein mit dem Boden unter der Sohle (nach"
        " Vorgabe, nicht nachgeschlagen): ist der andere weicher, liegt das auf der unsicheren "
        "Seite."):
        (
            "[Gleitkörper:Il] arriva fino a H_Gl = {H:.2f} m sotto [Fundamentsohle:il], nel "
            "terreno «{name}», che inizia {tiefe:.2f} m sotto di esso. Si calcola solo con il "
            "terreno sotto [Fundamentsohle:il] (per impostazione, non verificato [Norm:nel]): se "
            "l’altro è più molle, ciò è a sfavore di sicurezza."),
    (
        "Der Reibungswinkel liegt mit {phi}° so nahe bei 90°, dass die Formeln keine brauchbare "
        "Zahl mehr geben – φ'_k und γ_φ prüfen."):
        (
            "Con {phi}°, [Reibungswinkel:il] è così vicino a 90° che le formule non danno più un "
            "numero utilizzabile – verificare φ'_k e γ_φ."),
}
