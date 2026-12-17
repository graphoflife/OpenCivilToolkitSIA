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
    "Das Glied dehnt sich mit dem Beton an seiner Stelle ({REFERENZ_VORDEHNUNG}).":
        (
            "[Spannglied:Il] si allunga insieme [Beton:al] nella sua posizione "
            "({REFERENZ_VORDEHNUNG})."),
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
    "Es wirkt die Kraft nach allen Verlusten, ohne Zuwachs ({REFERENZ_OHNE_VERBUND}).":
        "Agisce la forza dopo tutte le perdite, senza incremento ({REFERENZ_OHNE_VERBUND}).",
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
    "SIA 265:2012, 3.1.2.2 – die Grenzstauchung nach Vorgabe":
        "SIA 265:2012, 3.1.2.2 – l’accorciamento limite per impostazione",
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
    "{art}, Rand {seite}": "{art}, [Rand:sg] {seite}",
    "{art}, äusserste Lage {seite}": "{art}, strato estremo {seite}",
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
}
