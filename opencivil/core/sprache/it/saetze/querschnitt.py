# Die Sätze aus opencivil/querschnitt/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abmessungen": "Dimensioni",
    "Abmessungen – Beton {beton_name}": "Dimensioni – [Beton:sg] {beton_name}",
    "Abminderung der Betondruckfestigkeit in der Druckdiagonalen":
        "Riduzione [Druckfestigkeit:del] [Beton:del] [Druckdiagonale:nei]",
    "Angabe": "Indicazione",
    "Angaben zum Querschnitt": "Dati [Querschnitt:del]",
    "Anzahl Stäbe": "Numero di barre",
    "Auf Druck elastisch-plastisch": "Elastico-plastico a compressione",
    "Aufbeton": "[Beton:Sg] di completamento",
    "Bemessung": "[Bemessung:Sg]",
    "Betrachtete Breite (x)": "Larghezza considerata (x)",
    "Betrachtete Breite (y)": "Larghezza considerata (y)",
    "Bewehrung": "[Bewehrung:Sg]",
    "Bewehrung und Schubwände": "[Bewehrung:Sg] e [Schubwand:pl]",
    "Bewehrungsquerschnitt {bezeichnung}": "[Querschnitt:Sg] di [Bewehrung:sg] {bezeichnung}",
    "Breite": "Larghezza",
    "Breite Obergurt": "Larghezza [Flansch:del] superiore",
    "Breite Untergurt": "Larghezza [Flansch:del] inferiore",
    "Breite oben": "Larghezza superiore",
    "Breite unten": "Larghezza inferiore",
    "Bruttoquerschnitt": "[Querschnitt:Sg] lorda",
    "Bügelteilung in x-Richtung": "[Teilung:Sg] [Bügel:dei] in direzione x",
    "Bügelzahl über die betrachtete Breite": "Numero di [Bügel:pl] sulla larghezza considerata",
    "Das Glied dehnt sich mit dem Beton an seiner Stelle ({referenz}).":
        (
            "[Spannglied:Il] si allunga insieme [Beton:al] nella sua posizione "
            "({referenz})."),
    "Dicke Obergurt": "Spessore [Flansch:del] superiore",
    "Dicke Untergurt": "Spessore [Flansch:del] inferiore",
    "Dicke oben": "Spessore superiore",
    "Dicke unten": "Spessore inferiore",
    "Die Fläche A_p eingegeben, dazu nur die Art: von ihr hängt E_p ab (SIA 262:2025, 3.3.2.4).":
        "L’area A_p inserita, in più solo il tipo: da esso dipende E_p (SIA 262:2025, 3.3.2.4).",
    (
        "Die Spannung nach allen Verlusten als Anteil von σ_p0, höchstens 1 – Vorgabe "
        "{ANTEIL_NACH_VERLUSTEN:.2f}, nach Vorgabe, nicht nachgeschlagen; die Verluste hängen am "
        "Bauwerk (SIA 262:2025, 4.1.5.3)"):
        (
            "[Spannung:Il] dopo tutte le perdite come frazione di σ_p0, al massimo 1 – valore "
            "predefinito {ANTEIL_NACH_VERLUSTEN:.2f}, per impostazione, non verificato [Norm:nel];"
            " le perdite dipendono [Bauwerk:dal] (SIA 262:2025, 4.1.5.3)"),
    (
        "Die Spannung nach dem Spannen als Anteil von f_pk, höchstens 1 – Vorgabe "
        "{ANTEIL_SPANNEN:.2f}, nach Vorgabe, nicht nachgeschlagen"):
        (
            "[Spannung:Il] dopo la tesatura come frazione di f_pk, al massimo 1 – valore "
            "predefinito {ANTEIL_SPANNEN:.2f}, per impostazione, non verificato [Norm:nel]"),
    (
        "Die Vordehnung ist σ_p∞/E_p: die Stauchung des Betons beim Vorspannen fällt weg "
        "({NACH_VORGABE})."):
        (
            "Il preallungamento vale σ_p∞/E_p: l’accorciamento [Beton:del] durante "
            "[Vorspannung:il] è trascurato ({NACH_VORGABE})."),
    "Durchmesser {name}": "Diametro {name}",
    "Erzeugnis": "Prodotto",
    "Es wirkt die Kraft nach allen Verlusten, ohne Zuwachs ({referenz}).":
        "Agisce la forza dopo tutte le perdite, senza incremento ({referenz}).",
    "Flanschbreite": "Larghezza [Flansch:del]",
    "Flanschdicke": "Spessore [Flansch:del]",
    "Fläche des Bruttoquerschnitts": "Area [Querschnitt:del] lorda",
    (
        "Geneigt zählt ein Glied im Biegewiderstand und im Gebrauch, als läge es längs: cos β_p ≈ "
        "1, bis {grenze:.0f}° mindestens {cos:.2f} ({vorgabe}). Seine lotrechte Kraft nimmt der "
        "Nachweis der Querkraft mit ({guenstig}; {unguenstig})."):
        (
            "Inclinato, [Spannglied:un] conta [Biegewiderstand:nel] e in esercizio come se fosse "
            "longitudinale: cos β_p ≈ 1, fino a {grenze:.0f}° almeno {cos:.2f} ({vorgabe}). La sua"
            " forza verticale è considerata [Nachweis:nel] [Querkraft:del] ({guenstig}; "
            "{unguenstig})."),
    "Grundbewehrung": "[Grundbewehrung:Sg]",
    "Grösste Neigung der Druckdiagonalen": "Inclinazione massima [Druckdiagonale:dei]",
    "Grösstes Mass der Einlage (Breite oder Höhe)":
        "Dimensione massima dell’elemento annegato (larghezza o altezza)",
    "Grösstkorndurchmesser": "[Grösstkorn:Sg]",
    "Hand": "Manuale",
    "Handrechnung": "[Handrechnung:Sg]",
    "Hohlkasten": "Cassone",
    "Höhe": "Altezza",
    "Höhe der Distanzhalter": "Altezza dei distanziatori",
    "Höhe der Distanzhalter (OK innere untere bis UK innere obere Lage)":
        (
            "Altezza dei distanziatori (dal lato superiore dello strato inferiore interno al lato "
            "inferiore dello strato superiore interno)"),
    (
        "I_T nach St. Venant am Bruttoquerschnitt, ungerissen und ohne Bewehrung, numerisch aus "
        "der Spannungsfunktion von Prandtl (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "I_T secondo St. Venant [Querschnitt:sul] lorda, non fessurata e senza [Bewehrung:sg],"
            " calcolato numericamente dalla funzione [Spannung:dei] di Prandtl (per impostazione, "
            "non verificato [Norm:nel])."),
    "Kleinste Neigung der Druckdiagonalen": "Inclinazione minima [Druckdiagonale:dei]",
    "Kreis": "Cerchio",
    "Linear bis zum Bruch": "Lineare fino [Bruch:al]",
    (
        "Mit der {self.beschriftung} gibt es zu dieser Einwirkung keine Dehnungsebene – präzise "
        "rechnen."):
        (
            "Con {self.beschriftung} non esiste alcuna distribuzione piana [Dehnung:dei] per "
            "questa [Einwirkung:sg] – calcolare in modo preciso."),
    (
        "Neigung gegen die Stabachse in Grad, höchstens {GRENZE_NEIGUNG:.0f}° – positiv, wo die "
        "lotrechte Kraft des Glieds wie ein positives V_z wirkt: dann trägt sie es mit "
        "({REFERENZ_GUENSTIG}); wirkt sie entgegen, vergrössert sie die Kraft der Wände "
        "({REFERENZ_UNGUENSTIG})."):
        (
            "Inclinazione rispetto [Achse:al] [Stab:del] in gradi, al massimo "
            "{GRENZE_NEIGUNG:.0f}° – positiva dove la forza verticale [Spannglied:del] agisce come"
            " un V_z positivo: allora contribuisce a portarlo ({REFERENZ_GUENSTIG}); se agisce in "
            "senso opposto, aumenta la forza [Wand:dei] ({REFERENZ_UNGUENSTIG})."),
    "OK innere untere Lage bis UK innere obere Lage":
        (
            "Dal lato superiore dello strato inferiore interno al lato inferiore dello strato "
            "superiore interno"),
    "Platte mit Aufbeton": "[Platte:Sg] con [Beton:sg] di completamento",
    "Plattendicke": "Spessore [Platte:del]",
    "Präzise ohne Vereinfachung": "Preciso, senza semplificazione",
    (
        "Querschnitt '{self.name}': die {self_lagen_unten_nummer}. und die "
        "{self_lagen_oben_nummer}. Lage müssen entgegengesetzte Richtungen haben."):
        (
            "[Querschnitt:Sg] «{self.name}»: gli strati {self_lagen_unten_nummer} e "
            "{self_lagen_oben_nummer} devono avere direzioni opposte."),
    "Querschnitt des Spannstahls": "[Querschnitt:Sg] [Spannstahl:del]",
    "Querschnitt eines Bügelschenkels": "[Querschnitt:Sg] di un braccio [Bügel:del]",
    "Rechteck": "Rettangolo",
    "Schlaff zählt die Neigung nicht: sie steht mit der Vorspannung in den Lastfällen.":
        "Non precompresso, l’inclinazione non conta: figura con [Vorspannung:il] [Lastfall:nei].",
    "Schubwände": "[Schubwand:Pl]",
    "Schwerpunkt, y": "[Schwerpunkt:Sg], y",
    "Schwerpunkt, z": "[Schwerpunkt:Sg], z",
    "Spannglieder": "[Spannglied:Pl]",
    "Spannkraft nach allen Verlusten": "Forza di [Vorspannung:sg] dopo tutte le perdite",
    "Spannung nach allen Verlusten": "[Spannung:Sg] dopo tutte le perdite",
    "Spannung nach dem Spannen": "[Spannung:Sg] dopo la tesatura",
    "Stabdurchmesser": "[Stabdurchmesser:Sg]",
    "Stabdurchmesser {bezeichnung}": "[Stabdurchmesser:Sg] {bezeichnung}",
    "Stahldichte {STAHLDICHTE:g} kg/m³": "Densità dell’acciaio {STAHLDICHTE:g} kg/m³",
    "Stahlfläche der Bewehrung": "Area d’acciaio [Bewehrung:del]",
    "Stegbreite": "Larghezza [Steg:del]",
    "Teilung {bezeichnung}": "[Teilung:Sg] {bezeichnung}",
    "Teilung {name}": "[Teilung:Sg] {name}",
    "Tiefe {bezeichnung} ab Oberkante": "Profondità {bezeichnung} dal lembo superiore",
    "Torsionsträgheitsmoment": "[Trägheitsmoment:Sg] torsionale",
    "Torsionsträgheitsmoment nach St. Venant": "[Trägheitsmoment:Sg] torsionale secondo St. Venant",
    "Trapez": "Trapezio",
    "Vordehnung": "Preallungamento",
    "Wanddicke": "Spessore [Wand:del]",
    "Woraus der Aufbeton ist – die Platte darunter aus dem Material oben":
        (
            "Di che cosa è fatto [Beton:il] di completamento – [Platte:il] sottostante usa "
            "[Material:il] indicato sopra"),
    "\\text{{Achse}}\\ [\\mathrm{{mm}}]": "\\text{{[Achse:Sg]}}\\ [\\mathrm{{mm}}]",
    "\\text{{Lage}}\\ [\\mathrm{{mm}}]": "\\text{{Posizione}}\\ [\\mathrm{{mm}}]",
    "gemischte Werte": "valori misti",
    "mit Verbund": "con [Verbund:sg]",
    "mit Vordehnung": "con preallungamento",
    "ohne Bügel": "senza [Bügel:pl]",
    "ohne Verbund": "senza [Verbund:sg]",
    "präzise": "preciso",
    "schlaff mit Restfestigkeit": "non precompresso con [Widerstand:sg] residua",
    (
        "{glieder}: k_p∞ = {anteil:.2f} nach Vorgabe, {verlust:.0f} % Verlust – die Verluste "
        "hängen am Bauwerk ({referenz}), die Vorgabe ersetzt ihre Rechnung nicht."):
        (
            "{glieder}: k_p∞ = {anteil:.2f} per impostazione, {verlust:.0f} % di perdita – le "
            "perdite dipendono [Bauwerk:dal] ({referenz}), il valore predefinito non ne "
            "sostituisce [Berechnung:il]."),
    "{lage.nummer}. Lage {art.beschriftung}": "strato {lage.nummer} {art.beschriftung}",
    "{len_punkte} Stäbe, Abstand {abstand:.0f} mm": "{len_punkte} barre, distanza {abstand:.0f} mm",
    "{name}: Punkt {i} und Punkt {j} liegen aufeinander.": "{name}: i punti {i} e {j} coincidono.",
    "Überdeckung": "[Betonüberdeckung:Sg]",
    "β_p > 0: die lotrechte Kraft des Glieds wirkt wie ein positives V_z.":
        "β_p > 0: la forza verticale [Spannglied:del] agisce come un V_z positivo.",
    "Gemeinsamer Schwerpunkt der Lage": "[Schwerpunkt:Sg] comune dello strato",
    "Querschnitt '{self.name}': die Lagen müssen von 1 bis {LAGENZAHL} durchnummeriert sein.":
        (
            "[Querschnitt:Sg] «{self.name}»: gli strati devono essere numerati in sequenza da 1 a "
            "{LAGENZAHL}."),
    (
        "Querschnitt '{self.name}': es müssen genau {LAGENZAHL} Lagen angegeben werden, erhalten: "
        "{len_self_lagen}."):
        (
            "[Querschnitt:Sg] «{self.name}»: devono essere indicati esattamente {LAGENZAHL} "
            "strati, ricevuti: {len_self_lagen}."),
    "Querschnitt '{self.name}': ohne Bewehrung lässt sich kein Widerstand bestimmen.":
        (
            "[Querschnitt:Sg] «{self.name}»: senza [Bewehrung:sg] non si può determinare "
            "[Widerstand:nessun]."),
    "charakteristisch": "caratteristico",
    (
        "der Teil auf der Seite des Pfeils hängt noch ausserhalb der Strecke am Rest – sie muss "
        "ganz durch den Querschnitt gehen"):
        (
            "la parte dal lato indicato dalla punta resta attaccata al resto oltre il segmento – "
            "questo deve attraversare completamente [Querschnitt:il]"),
    "x-Richtung": "direzione x",
    "y-Richtung": "direzione y",
    "Bewehrung der Lage": "[Bewehrung:Sg] dello strato",
    "Bewehrungsquerschnitt über die Breite b": "Area di [Bewehrung:sg] sulla larghezza b",
    "Bügelteilung in y-Richtung": "[Teilung:Sg] [Bügel:dei] in direzione y",
    (
        "Die Vorspannung steht schon als Einwirkung in den Lastfällen, samt dem, was ihre Neigung "
        "zur Querkraft beiträgt: das Glied trägt nur noch, was über σ_p∞ hinausgeht "
        "({REFERENZ_EINWIRKUNG})."):
        (
            "[Vorspannung:Il] è già contenuta come [Einwirkung:un] [Lastfall:nei], compreso ciò "
            "che la sua inclinazione apporta [Querkraft:al]: [Spannglied:il] porta ormai solo ciò "
            "che supera σ_p∞ ({REFERENZ_EINWIRKUNG})."),
    (
        "Die Vorspannung zählt zum Widerstand: das Glied trägt schon σ_p∞, bevor eine Last wirkt –"
        " die Lastfälle ohne Vorspannung eingeben ({REFERENZ_WIDERSTAND})."):
        (
            "[Vorspannung:Il] conta come parte [Widerstand:del]: [Spannglied:il] porta già σ_p∞ "
            "prima che agisca [Last:un] – inserire [Lastfall:i] senza [Vorspannung:sg] "
            "({REFERENZ_WIDERSTAND})."),
    (
        "Drähte, Litzen oder Stäbe, die Tabelle 7 für die Sorte nennt, je mit ihrer Fläche aus der"
        " Tabelle, und wie viele davon ({TABELLE_7})."):
        (
            "Fili, [Litze:pl] o barre che la tabella 7 indica per [Sorte:il], ciascuno con la sua "
            "area dalla tabella, e quanti ({TABELLE_7})."),
    "Zug links": "trazione a sinistra",
    "Zug rechts": "trazione a destra",
    "{art}, Punkt C": "{art}, punto C",
    "Einen Querschnitt aus {teile} rechnet das Werkzeug nicht.":
        "Lo strumento non calcola [Querschnitt:un] composta da {teile}.",
    "{art} ({namen})": "{art} ({namen})",
    "{kurz} (f_c{k}, f_y{k})": "{kurz} (f_c{k}, f_y{k})",
    "{name} trennt nichts ab: {grund}.": "{name} non separa nulla: {grund}.",
    "-Vereinfachung": "-semplificazione",
    "OK innere untere Lage": "Lembo superiore [Bewehrungslage:del] inferiore interno",
    "UK innere obere Lage": "Lembo inferiore [Bewehrungslage:del] superiore interno",
    "Zug, gerissen": "trazione, fessurato",
    "auf|laenge": "su",
    "entspannt": "allentato",
    "gedrückt: trägt nicht": "compresso: non porta",
    "gedrückt: weggelassen": "compresso: trascurato",
    "jenseits der Bruchdehnung": "oltre [Bruchdehnung:il]",
    "jenseits der Bruchstauchung": "oltre [Dehnung:il] ultima a compressione",
    "jenseits der Grenzdehnung": "oltre [Dehnung:il] limite",
    "sonst (gebrochen)": "altrimenti (rotto)",
    "verschmiert": "distribuito",
    "verschmiert:": "distribuito:",
    "Querschnittsanalyse: {name}": "[Querschnittsanalyse:Sg]: {name}",
    "Plattenanalyse: {name}": "Analisi [Platte:del]: {name}",
    "1 Stab": "1 barra",
    "Anteil von f_pk nach dem Spannen": "Quota di f_pk dopo la tesatura",
    "Anteil von σ_p0 nach allen Verlusten": "Quota di σ_p0 dopo tutte le perdite",
    "Anzahl der Drähte, Litzen oder Stäbe": "Numero di fili, [Litze:pl] o barre",
    "Auf der Linie bleibt kein Stab: ein Feld, beide Enden frei.":
        "Sulla linea non resta alcuna barra: un solo intervallo, entrambe le estremità libere.",
    "Baustahl, elastisch-plastisch": "[Baustahl:Sg], elastico-plastico",
    (
        "Bei einem Spannglied ist ε die Dehnung des Betons an seiner Stelle: mit Verbund ist der "
        "Stahl um seine Vordehnung ε_p mehr gedehnt, ohne Verbund hängt seine Spannung nicht an ε."):
        (
            "Per [Spannglied:un], ε è [Dehnung:il] [Beton:del] nella sua posizione: con "
            "[Verbund:sg] l’acciaio è allungato in più del suo pre-allungamento ε_p, senza "
            "[Verbund:sg] la sua [Spannung:sg] non dipende da ε."),
    "Beiwert der Parabel": "Coefficiente della parabola",
    "Beton ungerissen, in Druck und Zug": "[Beton:Sg] non fessurato, in compressione e in trazione",
    "Beton, Parabel-Rechteck": "[Beton:Sg], parabola-rettangolo",
    "Beton, Spannungsblock {BLOCKANTEIL}·x": "[Beton:Sg], [Spannungsblock:sg] {BLOCKANTEIL}·x",
    "Beton, linear in Druck und Zug": "[Beton:Sg], lineare in compressione e in trazione",
    "Betonstahl nur auf Zug": "[Betonstahl:Sg] solo a trazione",
    "Bewehrung nur auf einer Seite → keine Distanzhalter.":
        "[Bewehrung:Sg] su un solo lato → nessun distanziatore.",
    "Bewehrungslagen": "[Bewehrungslage:Pl]",
    "Bewehrungsquerschnitt aus der Stabzahl": "Area [Bewehrung:del] dal numero di barre",
    "Bilineare Beziehung des Betonstahls": "Legame bilineare [Betonstahl:del]",
    "Bilineare Beziehung des Spannstahls": "Legame bilineare [Spannstahl:del]",
    "Blechverbundquerschnitt": "[Querschnitt:Sg] di [Blechverbunddecke:sg]",
    "Das Polygon hat keine Fläche.": "Il poligono non ha area.",
    "Der Flansch h_f muss dünner sein als die Höhe h.":
        "[Flansch:Il] h_f deve essere più sottile dell’altezza h.",
    "Die Stablinie hat keine Länge.": "La linea di barre non ha lunghezza.",
    "Die Stabzahl der Linie muss ganz sein.": "Il numero di barre della linea deve essere intero.",
    "Die Stabzahl der Linie muss grösser als null sein.":
        "Il numero di barre della linea deve essere maggiore di zero.",
    "Die Stahlfläche der Linie muss grösser als null sein.":
        "L’area d’acciaio della linea deve essere maggiore di zero.",
    (
        "Die Stäbe {l.name} liegen ineinander – ihr Abstand {abstand:.0f} mm ist kleiner als ihr "
        "Durchmesser {d:g} mm."):
        (
            "Le barre {l.name} si sovrappongono – la loro distanza {abstand:.0f} mm è minore del "
            "loro diametro {d:g} mm."),
    "Die beiden Gitter": "Le due griglie",
    "Doppel-T": "Doppio T",
    (
        "Ein einzelner Stab kann nicht zugleich am Anfang und am Ende liegen. Starteisen oder "
        "Endeisen ausschalten."):
        (
            "Una sola barra non può trovarsi contemporaneamente all’inizio e alla fine. "
            "Disattivare la barra iniziale o finale."),
    "Elastisch-plastische Beziehung des Baustahls": "Legame elastico-plastico [Baustahl:del]",
    "Elastisch-plastische Beziehung des Holzes": "Legame elastico-plastico [Holz:del]",
    "Elastisch-plastische Beziehung des Profilblechstahls":
        "Legame elastico-plastico [Profilblechstahl:del]",
    "Es gibt kein Polygon mit Material – nichts, was trägt.":
        "Non c’è alcun poligono con [Material:sg] – nulla che porti.",
    "Fläche und Schwerpunkt eines Polygons (Satz von Gauss)":
        "Area e [Schwerpunkt:sg] di un poligono (teorema di Gauss)",
    "Gitter": "Griglia",
    "Grenzen der Spannung nach dem Spannen und nach allen Verlusten":
        "Limiti della [Spannung:sg] dopo la tesatura e dopo tutte le perdite",
    "Holz, auf Druck elastisch-plastisch": "[Holz:Sg], elastico-plastico in compressione",
    "Holz, linear": "[Holz:Sg], lineare",
    "Kein Betonstahl gezeichnet.": "Nessun [Betonstahl:sg] disegnato.",
    "Keine Bewehrung gezeichnet.": "[Bewehrung:Nessun] disegnata.",
    "Keine Vorlage '{schluessel}' (bekannt sind: {bekannt}).":
        "Nessun [Vorlage:sg] «{schluessel}» (noti: {bekannt}).",
    "Lineare Beziehung des Holzes": "Legame lineare [Holz:del]",
    "Noch nichts mit Material gezeichnet.": "Ancora nulla disegnato con [Material:un].",
    "Parabel-Rechteck-Beziehung des Betons": "Legame parabola-rettangolo [Beton:del]",
    "Profilblechstahl, elastisch-plastisch": "[Profilblechstahl:Sg], elastico-plastico",
    "Querschnitt eines Drahts, einer Litze oder eines Stabs":
        "Area di un filo, di [Litze:un] o di una barra",
    "Rand ohne Bewehrung": "[Rand:Sg] senza [Bewehrung:sg]",
    "Randabstand [mm]": "Distanza dal [Rand:sg] [mm]",
    "Randabstände, Tiefen ab Oberkante und Bewehrungsquerschnitte":
        "Distanze dal [Rand:sg], profondità dal lembo superiore e aree di [Bewehrung:sg]",
    "Spannglied im Querschnitt": "[Spannglied:Sg] nella [Querschnitt:sg]",
    "Spannstahl, bilinear": "[Spannstahl:Sg], bilineare",
    "Spannungen nach dem Spannen und nach allen Verlusten, aus den Faktoren des Glieds":
        "[Spannung:Pl] dopo la tesatura e dopo tutte le perdite, dai fattori [Spannglied:del]",
    "Spannungsblock des Betons": "[Spannungsblock:Sg] [Beton:del]",
    "Stahl, bilinear": "Acciaio, bilineare",
    "Stahl, nur auf Zug": "Acciaio, solo a trazione",
    "Stahlbetonquerschnitt": "[Querschnitt:Sg] in [Stahlbeton:sg]",
    "Teilung einer Stablinie: gleiche Felder, auf die Länge gerundet":
        "[Teilung:Sg] di una linea di barre: intervalli uguali, arrotondati alla lunghezza",
    "Trägheitsmomente eines Polygons, bezogen auf den Schwerpunkt":
        "[Trägheitsmoment:Pl] di un poligono, rispetto al [Schwerpunkt:sg]",
    "Verschmierte Stäbe: ⌀ im Abstand s über die Länge L":
        "Barre distribuite: ⌀ alla distanza s sulla lunghezza L",
    "Werkstoffgesetz {name}, {rechenart}": "[Werkstoffgesetz:Sg] {name}, {rechenart}",
    "Werte des Betons": "Valori [Beton:del]",
    "Werte des Holzes": "Valori [Holz:del]",
    "Werte des Spannglieds": "Valori [Spannglied:del]",
    "Werte des Spannstahls": "Valori [Spannstahl:del]",
    "Werte des Stahls": "Valori dell’acciaio",
    "Wirkung": "Effetto",
    "Zellen": "Celle",
    "elastisch-plastisch": "elastico-plastico",
    "er hat keine Länge": "non ha lunghezza",
    "er trennt nirgends Material von Material – er muss durch den Querschnitt gehen":
        (
            "non separa da nessuna parte [Material:sg] da [Material:sg] – deve attraversare la "
            "[Querschnitt:sg]"),
    "fein": "fine",
    "grob": "grossolana",
    "liegt in": "giace in",
    "linear": "lineare",
    "mit Material": "con [Material:sg]",
    "nach links": "verso sinistra",
    "nach links oben": "verso l’alto a sinistra",
    "nach links unten": "verso il basso a sinistra",
    "nach oben": "verso l’alto",
    "nach rechts": "verso destra",
    "nach rechts oben": "verso l’alto a destra",
    "nach rechts unten": "verso il basso a destra",
    "nach unten": "verso il basso",
    "Statische Höhe der Lage unten, ab dem gedrückten Rand oben":
        "[statische Höhe:Sg] dello strato inferiore, dal [Rand:sg] superiore compresso",
    "Statische Höhe der Lage oben, ab dem gedrückten Rand unten":
        "[statische Höhe:Sg] dello strato superiore, dal [Rand:sg] inferiore compresso",
    "Statische Höhe der Lage links, ab dem gedrückten Rand rechts":
        "[statische Höhe:Sg] dello strato sinistro, dal [Rand:sg] destro compresso",
    "Statische Höhe der Lage rechts, ab dem gedrückten Rand links":
        "[statische Höhe:Sg] dello strato destro, dal [Rand:sg] sinistro compresso",
    "{anteil}·x-Vereinfachung": "Semplificazione {anteil}·x",
    (
        "{a} und {b} überlappen sich teilweise. Polygone dürfen sich berühren oder ganz ineinander"
        " liegen, aber nicht teilweise überlappen."):
        (
            "{a} e {b} si sovrappongono parzialmente. I poligoni possono toccarsi o giacere "
            "interamente l’uno nell’altro, ma non sovrapporsi parzialmente."),
    "{heisst} muss eine Zahl sein, nicht {wert:g}.":
        "{heisst} deve essere un numero, non {wert:g}.",
    "{n:g} Stk": "{n:g} pz",
    "{name} (Sorte {sorte})": "{name} ([Sorte:sg] {sorte})",
    (
        "{name} (y = {y:g}, z = {z:g} mm) liegt nicht ganz im Beton. Ein Spannglied muss im Beton "
        "liegen."):
        (
            "{name} (y = {y:g}, z = {z:g} mm) non giace interamente nel [Beton:sg]. "
            "[Spannglied:Un] deve giacere nel [Beton:sg]."),
    "{name} hat keine Länge.": "{name} non ha lunghezza.",
    (
        "{name} liegt auf dem Stahl von {stahl} und ersetzte ihn dort. Beton, der ein Rohr füllt, "
        "liegt ganz in seinem Loch."):
        (
            "{name} giace sull’acciaio di {stahl} e lo sostituirebbe lì. [Beton:Il] che riempie "
            "[Rohr:un] giace interamente nel suo vuoto."),
    (
        "{name} liegt in keinem Polygon mit Material. Eine Aussparung nimmt Fläche weg – sie muss "
        "in einer liegen."):
        (
            "{name} non giace in alcun poligono con [Material:sg]. [Aussparung:Un] toglie area – "
            "deve giacere in un poligono."),
    "{name} liegt nicht ganz im Beton.": "{name} non giace interamente nel [Beton:sg].",
    "{name}, {k}. Stab (y = {y:.1f}, z = {z:.1f} mm) liegt nicht ganz im Beton.":
        "{name}, barra {k} (y = {y:.1f}, z = {z:.1f} mm) non giace interamente nel [Beton:sg].",
    "{name}: Grenze nach dem Spannen": "{name}: limite dopo la tesatura",
    "{name}: Mindestspannung nach allen Verlusten":
        "{name}: [Spannung:sg] minima dopo tutte le perdite",
    "{name}: Vordehnung, mit dem Modul der {art}":
        "{name}: pre-allungamento, con il modulo dei {art}",
    "{name}: das Polygon hat keine Fläche.": "{name}: il poligono non ha area.",
    "{name}: der Durchmesser der verschmierten Stäbe muss grösser als null sein.":
        "{name}: il diametro delle barre distribuite deve essere maggiore di zero.",
    "{name}: der Durchmesser muss grösser als null sein.":
        "{name}: il diametro deve essere maggiore di zero.",
    "{name}: die Dicke muss grösser als null sein.":
        "{name}: lo spessore deve essere maggiore di zero.",
    (
        "{name}: die Kanten {i} und {j} kreuzen sich. Ein Polygon darf sich nicht selbst "
        "überschneiden."):
        "{name}: [Kante:i] {i} e {j} si incrociano. Un poligono non deve intersecare sé stesso.",
    (
        "{name}: die Länge der verschmierten Stäbe muss grösser als null sein – leer gilt die der "
        "Linie."):
        (
            "{name}: la lunghezza delle barre distribuite deve essere maggiore di zero – se vuota "
            "vale quella della linea."),
    "{name}: ein Polygon braucht mindestens drei Punkte.":
        "{name}: un poligono richiede almeno tre punti.",
    "{name}: nach allen Verlusten": "{name}: dopo tutte le perdite",
    "{name}: nach allen Verlusten, nach Vorgabe": "{name}: dopo tutte le perdite, per impostazione",
    "{name}: nach dem Spannen": "{name}: dopo la tesatura",
    "{name}: nach dem Spannen, nach Vorgabe": "{name}: dopo la tesatura, per impostazione",
    "{name}: {art} aus {stoff}, die Fläche eingegeben": "{name}: {art} in {stoff}, area inserita",
    "{name}: {stuecke} aus {stoff}": "{name}: {stuecke} in {stoff}",
    "{nennt} gibt es nicht als {art} ({tabelle}) – eine Art wählen":
        "{nennt} non esiste come {art} ({tabelle}) – scegliere un tipo",
    "{nennt} gibt es nicht mit ⌀{durchmesser:g} mm ({tabelle}) – einen Durchmesser wählen":
        "{nennt} non esiste con ⌀{durchmesser:g} mm ({tabelle}) – scegliere un diametro",
    "{nummer}. Lage (oben, {richtung})": "Strato {nummer} (sopra, {richtung})",
    "{nummer}. Lage (unten, {richtung})": "Strato {nummer} (sotto, {richtung})",
    "{titel}: Beiwert der Parabel": "{titel}: coefficiente della parabola",
    (
        "{titel}: schlaff und ohne Verbund – das Glied trägt über die angesetzte Vorspannung "
        "hinaus nichts ({referenz})."):
        (
            "{titel}: passivo e senza [Verbund:sg] – [Spannglied:il] non porta nulla oltre alla "
            "[Vorspannung:sg] considerata ({referenz})."),
    "Überdeckungen": "[Betonüberdeckung:Pl]",
    (
        "σ_p0 = {p0:.0f} N/mm² liegt über min(0.75·f_pk; 0.85·f_p0.1k) = {grenze:.0f} N/mm² "
        "({referenz})"):
        (
            "σ_p0 = {p0:.0f} N/mm² supera min(0.75·f_pk; 0.85·f_p0.1k) = {grenze:.0f} N/mm² "
            "({referenz})"),
    "σ_p∞ = {pinf:.0f} N/mm² liegt unter 0.45·f_pk = {grenze:.0f} N/mm² ({referenz})":
        "σ_p∞ = {pinf:.0f} N/mm² è inferiore a 0.45·f_pk = {grenze:.0f} N/mm² ({referenz})",
    "Bemessungswert der Streckgrenze für t > {DICK_AB:g} mm":
        "[Bemessungswert:Sg] [Fliessgrenze:del] per t > {DICK_AB:g} mm",
    "Bemessungswert der Streckgrenze, {name}": "[Bemessungswert:Sg] [Fliessgrenze:del], {name}",
    "Bügelquerschnitt je Länge einer Schubwand (n Schnitte)":
        "Area [Bügel:dei] per lunghezza di [Schubwand:sg] (n bracci)",
    "Der Steg b_w muss schmaler sein als beide Gurte.":
        "[Steg:Il] b_w deve essere più stretta di entrambe [Flansch:i].",
    "Der Steg b_w muss schmaler sein als der Flansch b.":
        "[Steg:Il] b_w deve essere più stretta [Flansch:del] b.",
    "Die Gurte h_o und h_u müssen zusammen dünner sein als die Höhe h.":
        "[Flansch:I] h_o e h_u devono insieme essere più sottili dell’altezza h.",
    "Die Teilung der Linie muss grösser als null sein.":
        "[Teilung:Il] della linea deve essere maggiore di zero.",
    "Die Torsion konvergiert nicht in {hoechstens} Schritten.":
        "[Berechnung:Il] [Torsion:del] non converge in {hoechstens} passi.",
    "Die Wände müssen dünner sein als die halbe Breite und Höhe.":
        "[Wand:I] devono essere più sottili della metà della larghezza e dell’altezza.",
    (
        "Die Zugkraft im Spannstahl zählt zum Widerstand des Querschnitts; die Lastfälle stehen "
        "darum ohne Vorspannung da. Mit Verbund dehnt sich ein Glied mit dem Beton an seiner "
        "Stelle und trägt dazu seine Vordehnung: bei der Dehnung null des Querschnitts schon σ_p∞."
        " Ohne Verbund wirkt die Kraft nach allen Verlusten, ohne Zuwachs. Schlaff angesetzt – "
        "wenn die Vorspannung schon als Einwirkung in den Lastfällen steht – trägt ein Glied nur, "
        "was über σ_p∞ hinausgeht."):
        (
            "[Zugkraft:Il] [Spannstahl:nel] conta [Widerstand:nel] [Querschnitt:del]; [Lastfall:i]"
            " sono quindi dati senza [Vorspannung:sg]. Con [Verbund:sg], [Spannglied:un] si "
            "allunga con [Beton:il] nella sua posizione e vi aggiunge il suo pre-allungamento: con"
            " [Dehnung:sg] nulla [Querschnitt:del] porta già σ_p∞. Senza [Verbund:sg] agisce la "
            "forza dopo tutte le perdite, senza incremento. Considerato passivo – se "
            "[Vorspannung:il] figura già come [Einwirkung:sg] nei [Lastfall:pl] – [Spannglied:un] "
            "porta solo ciò che supera σ_p∞."),
    "Die gefundene Dehnungsebene erzeugt diese Einwirkung nicht.":
        "La distribuzione piana [Dehnung:dei] trovata non produce questa [Einwirkung:sg].",
    "Polygone des Querschnitts": "Poligoni [Querschnitt:del]",
    (
        "Querschnitt, Vordehnung und Spannkraft eines Glieds – A_p aus n Drähten, Litzen oder "
        "Stäben oder eingegeben"):
        (
            "Area, pre-allungamento e forza di [Vorspannung:sg] [Spannglied:del] – A_p da n fili, "
            "[Litze:pl] o barre, oppure inserita"),
    "Spannungsfunktion von Prandtl; am Rand des Hohlraums k ist φ = φ_k":
        "Funzione di [Spannung:sg] di Prandtl; sul [Rand:sg] della cavità k, φ = φ_k",
    "T-Balken": "[Balken:Sg] a T",
    "Torsionsträgheitsmoment aus der Spannungsfunktion":
        "[Trägheitsmoment:Sg] a [Torsion:sg] dalla funzione di [Spannung:sg]",
    "Torsionsträgheitsmoment, nach Richardson aus beiden Gittern":
        "[Trägheitsmoment:Sg] a [Torsion:sg], per estrapolazione di Richardson dalle due griglie",
    "{name} (y = {y:g}, z = {z:g} mm) liegt nicht ganz im Beton. Bewehrung muss im Beton liegen.":
        (
            "{name} (y = {y:g}, z = {z:g} mm) non giace interamente nel [Beton:sg]. [Bewehrung:Il]"
            " deve giacere nel [Beton:sg]."),
    "{name} liegt nicht ganz im Beton. Eine Schubwand wird von Gurt zu Gurt im Beton gezeichnet.":
        (
            "{name} non giace interamente nel [Beton:sg]. [Schubwand:Un] si disegna da "
            "[Flansch:sg] a [Flansch:sg] nel [Beton:sg]."),
    "{name}: Spannkraft nach allen Verlusten":
        "{name}: forza di [Vorspannung:sg] dopo tutte le perdite",
    "{name}: die Bügelteilung muss grösser als null sein.":
        "{name}: [Teilung:il] [Bügel:dei] deve essere maggiore di zero.",
    "{name}: die Teilung der verschmierten Stäbe muss grösser als null sein.":
        "{name}: [Teilung:il] delle barre distribuite deve essere maggiore di zero.",
    "Der Querschnitt hat keine Fläche.": "[Querschnitt:Il] non ha area.",
    (
        "Der Querschnitt ist gezeichnet: Polygone, jedes mit seinem Material. Liegt ein Polygon "
        "ganz in einem anderen, ersetzt es dieses dort – eine Aussparung nimmt die Fläche weg. y "
        "zeigt nach rechts, z nach oben; alle Masse in Millimetern."):
        (
            "[Querschnitt:Il] è disegnata: poligoni, ciascuno con il proprio [Material:sg]. Se un "
            "poligono giace interamente in un altro, lo sostituisce lì – [Aussparung:un] toglie "
            "l’area. y punta verso destra, z verso l’alto; tutte le quote in millimetri."),
    "Der Querschnitt ist zu niedrig für Überdeckung, Bügel und Stäbe oben und unten.":
        (
            "[Querschnitt:Il] è troppo bassa per [Betonüberdeckung:il], [Bügel:i] e le barre sopra"
            " e sotto."),
    (
        "Die Stäbe {l.name} passen nicht in den Querschnitt – Überdeckung, Bügel oder Durchmesser "
        "sind zu gross."):
        (
            "Le barre {l.name} non entrano nella [Querschnitt:sg] – [Betonüberdeckung:il], "
            "[Bügel:i] o il diametro sono troppo grandi."),
    (
        "Für ein beliebiges Polygon gibt es keine Formel für I_T. Gerechnet wird mit der "
        "Spannungsfunktion φ von Prandtl, auf einem Gitter: seine Linien laufen durch jede "
        "waagrechte und lotrechte Kante, je Zelle gibt es einen Wert, und eine schräge Kante wird "
        "zwischen zwei Zellmitten genau geschnitten. Am Rand eines Hohlraums ist φ fest, und "
        "hinaus fliesst so viel, wie der Hohlraum Fläche hat. Der Fehler fällt mit dem Quadrat der"
        " Zellgrösse; ein zweites Gitter, jede Zelle halbiert, hebt ihn heraus."):
        (
            "Per un poligono qualsiasi non esiste una formula per I_T. [Berechnung:Il] usa la "
            "funzione di [Spannung:sg] φ di Prandtl su una griglia: le sue linee passano per ogni "
            "[Kante:sg] orizzontale e verticale, ogni cella ha un valore, e [Kante:un] inclinato è"
            " tagliato esattamente tra due centri di cella. Sul [Rand:sg] di una cavità φ è "
            "costante, e ne fuoriesce tanto quanto la cavità ha area. L’errore diminuisce con il "
            "quadrato della dimensione delle celle; una seconda griglia, con ogni cella dimezzata,"
            " lo elimina."),
    (
        "Die Querkraft quer zu allen Schubwänden kann keine Wand aufnehmen. Eine Wand in dieser "
        "Richtung zeichnen."):
        (
            "Nessuna [Wand:sg] può riprendere [Querkraft:il] trasversale a tutti [Schubwand:i]. "
            "Disegnare una [Wand:sg] in questa direzione."),
    (
        "Die Torsion braucht Schubwände, die eine Zelle umschliessen, oder mindestens drei Wände, "
        "die sich nicht in einem Punkt treffen."):
        (
            "[Torsion:Il] richiede [Schubwand:dei] che racchiudano una cella, o almeno tre "
            "[Wand:pl] che non si incontrino in un punto."),
    "Es gibt keine Schubwand.": "Non c’è [Schubwand:nessun].",
    "{name} ({herkunft})": "{name} ({herkunft})",
    "{name}.{teil}": "{name}.{teil}",
    "schlaff|spannglied": "non precompresso",
    "{art}, Rand oben": "{art}, [Rand:sg] superiore",
    "{art}, Rand unten": "{art}, [Rand:sg] inferiore",
    "{art}, Rand links": "{art}, [Rand:sg] sinistro",
    "{art}, Rand rechts": "{art}, [Rand:sg] destro",
    "{art}, äusserste Lage oben": "{art}, strato estremo in alto",
    "{art}, äusserste Lage unten": "{art}, strato estremo in basso",
    "{art}, äusserste Lage links": "{art}, strato estremo a sinistra",
    "{art}, äusserste Lage rechts": "{art}, strato estremo a destra",
    "gemischt": "misto",
    "mit|verbund": "aderente",
    "ohne|verbund": "non aderente",
    "Auf der Linie lägen {n} Stäbe, höchstens {grenze} sind vorgesehen.":
        "Sulla linea ci sarebbero {n} [Stab:pl], al massimo ne sono previste {grenze}.",
    (
        "Die Druckdiagonale ist mit α = {alpha}° flacher als {ALPHA_MIN}°. Das gilt nur bei "
        "deutlichem Längsdruck ({REFERENZ_ALPHA_MIN})."):
        (
            "Con α = {alpha}°, [Druckdiagonale:il] è più piatta di {ALPHA_MIN}°. Vale solo con una"
            " marcata compressione longitudinale ({REFERENZ_ALPHA_MIN})."),
}
