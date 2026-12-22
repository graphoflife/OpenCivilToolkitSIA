# Die Sätze aus web/js/qa*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Nulllinie": "[Nulllinie:Sg]",
    "Überdeckung beachten": "Rispettare [Betonüberdeckung:il]",
    (
        "Die Bewehrung so verschieben, dass sie mit ihrem Radius gerade ganz in der Überdeckung "
        "liegt"):
        (
            "Spostare [Bewehrung:il] in modo che, raggio compreso, rispetti appena "
            "[Betonüberdeckung:il]"),
    "Fläche bilden": "Creare un’area",
    (
        "Die geschlossenen Hilfslinien werden eine {entsteht} – wie die Vorgabe des Werkzeugs "
        "Polygon"):
        (
            "Le linee ausiliarie chiuse diventano {entsteht} – come l’impostazione predefinita "
            "dello strumento Poligono"),
    "Die Zeichnung wird noch geprüft – gleich noch einmal.":
        "[Zeichnung:Il] è ancora in fase di controllo – riprovare tra un attimo.",
    "Die Bewehrung liegt schon in der Überdeckung.":
        "[Bewehrung:Il] rispetta già [Betonüberdeckung:il].",
    "Für diese Bewehrung gilt keine Überdeckung, oder das Polygon ist dafür zu klein.":
        (
            "Per questa [Bewehrung:sg] non vale [Betonüberdeckung:nessun], oppure il poligono è "
            "troppo piccolo."),
    "Das System, dessen Stellen Lastfälle dieser Analyse sind – leer: keines":
        "Il sistema le cui posizioni sono [Lastfall:pl] di questa analisi – vuoto: nessuno",
    "Kein System gewählt – die Analyse rechnet nur ihre eigenen Lastfälle.":
        "Nessun sistema scelto – l’analisi calcola solo i propri [Lastfall:pl].",
    "Noch kein Balkensystem im Projekt.": "[Projekt:Nel] non c’è ancora [Balkensystem:nessun].",
    "kein System": "nessun sistema",
    "wird gerechnet": "[Berechnung:sg] in corso",
    "{n} {n:Stelle|Stellen}": "{n} {n:posizione|posizioni}",
    "keine Stelle": "nessuna posizione",
    "Aus dem Balken­system": "[Balkensystem:Dal]",
    "Lastfälle aus dem Balkensystem": "[Lastfall:Pl] [Balkensystem:dal]",
    "N, V in kN · M, T in kNm": "N, V in kN · M, T in kNm",
    (
        "alle mit dieser Analyse als Querschnitt – auch einer, der später dazukommt – oder "
        "gewählte, mit welchem Querschnitt auch immer"):
        (
            "tutte quelle con questa analisi come [Querschnitt:sg] – anche una aggiunta in seguito"
            " – oppure quelle scelte, con qualsiasi [Querschnitt:sg]"),
    "Stellen": "Posizioni",
    (
        "je Kombination über die Stäbe zusammen; was überall null ist, gibt keine, und eine "
        "Stelle, die mehreres zugleich ist, steht einmal da"):
        (
            "per combinazione, su tutte [Stab:i] insieme; ciò che è nullo ovunque non ne dà "
            "nessuna, e una posizione che è più cose insieme non viene ripetuta"),
    (
        "wo eine Schnittgrösse springt, sagt der Name die Seite: links zum Anfang des Stabs hin, "
        "rechts zu seinem Ende; gilt der Extremwert auf beiden Seiten, zählen beide"):
        (
            "dove [Schnittgrösse:un] salta, il nome indica il lato: sinistra verso l’inizio "
            "[Stab:del], destra verso la sua fine; se il valore estremo vale su entrambi i lati, "
            "contano entrambi"),
    (
        "der Querschnitt vom Anfang des Stabs her gesehen, unten auf der gestrichelten Faser: M_z "
        "und V_y kehren sich um"):
        (
            "[Querschnitt:il] osservata dall’inizio [Stab:del], con la fibra tratteggiata in "
            "basso: M_z e V_y cambiano segno"),
    "nur die Kombinationen des Systems, nicht seine einzelnen Lastfälle":
        "solo le combinazioni del sistema, non i suoi singoli [Lastfall:pl]",
    "{name} – eben": "{name} – bidimensionale",
    "{name} – räumlich": "{name} – spaziale",
    "Welche Stäbe des Systems ihre Stellen geben":
        "Quali [Stab:pl] del sistema forniscono le loro posizioni",
    "Das System hat noch keinen Stab.": "Il sistema non ha ancora [Stab:nessun].",
    "Stab {kennung}": "[Stab:Sg] {kennung}",
    "Die Stellen stehen da, sobald die Analyse rechnet.":
        "Le posizioni compaiono non appena l’analisi calcola.",
    "Wird gerechnet …": "[Berechnung:Sg] in corso …",
    "Gerechnet: {staebe}.": "Calcolato: {staebe}.",
    "Hinterschnittenes Blech: t = {dicke} mm, e = {e} mm, A = {a} mm² über die Breite b":
        (
            "[Blech:Sg] a profilo rientrante: t = {dicke} mm, e = {e} mm, A = {a} mm² sulla "
            "larghezza b"),
    "Offenes Blech: t = {dicke} mm, e = {e} mm, A = {a} mm² über die Breite b":
        "[Blech:Sg] a profilo aperto: t = {dicke} mm, e = {e} mm, A = {a} mm² sulla larghezza b",
    "Ecke": "[Ecke:Sg]",
    "{name}: {stahl}, verschmiert": "{name}: {stahl}, distribuito",
    "Stäbe {stahl}": "Barre {stahl}",
    "verschmiert {stahl}": "distribuito {stahl}",
    "Spannglieder {stahl}": "[Spannglied:Pl] {stahl}",
    "S: y = {y} mm, z = {z} mm · Masse in mm": "S: y = {y} mm, z = {z} mm · quote in mm",
    "Bruchzustand {name}": "Stato di [Bruch:sg] {name}",
    "ε = {eps} ‰ (Zug)": "ε = {eps} ‰ (trazione)",
    "ε = {eps} ‰ (Druck)": "ε = {eps} ‰ (compressione)",
    "ε = {eps} ‰ – die Dehnung des Betons an seiner Stelle":
        "ε = {eps} ‰ – [Dehnung:il] [Beton:del] nella sua posizione",
    "Druckzone, x = {x} mm": "[Druckzone:Sg], x = {x} mm",
    "Stab gezogen": "Barra tesa",
    "Stab gedrückt": "Barra compressa",
    "Schubfluss {name}": "[Schubfluss:Sg] {name}",
    "Pfeile: Schubfluss q in kN/m, in seiner Richtung":
        "Vettori: [Schubfluss:sg] q in kN/m, nella sua direzione",
    "Geneigte Spannglieder: V_p = {v} kN – die Wände tragen V_z − V_p":
        "[Spannglied:Pl] inclinati: V_p = {v} kN – [Wand:i] portano V_z − V_p",
    "Grösse auf der senkrechten Achse": "Grandezza [Achse:sul] verticale",
    "Grösse auf der waagrechten Achse": "Grandezza [Achse:sul] orizzontale",
    "Einachsig: M_y über N, die Nulllinie bleibt waagrecht; M_z zählt nicht.":
        "Monoassiale: M_y in funzione di N, [Nulllinie:il] resta orizzontale; M_z non conta.",
    "x-Achse": "[Achse:Sg] x",
    "y-Achse": "[Achse:Sg] y",
    "bei {zeichen} =": "per {zeichen} =",
    "Fester Wert von {zeichen} in {einheit}; die Fläche wird dort geschnitten":
        "Valore fisso di {zeichen} in {einheit}; la superficie viene tagliata lì",
    "Bei {schnitt} gibt es keinen Bruchzustand": "Per {schnitt} non c’è uno stato di [Bruch:sg]",
    "Kein Bruchzustand": "Nessuno stato di [Bruch:sg]",
    "Die Ebene trifft die Fläche der Widerstände nicht.":
        "[Schnitt:Il] non interseca la superficie [Widerstand:dei].",
    "Interaktionsdiagramm {y} über {x}": "[Diagramm:Sg] di interazione {y} in funzione di {x}",
    "liegt nicht in dieser Ebene ({groesse} = {wert})":
        "non giace in questa [Schnitt:sg] ({groesse} = {wert})",
    "Klick: Schnitt durch diesen Lastfall ({groesse} = {wert})":
        "Clic: [Schnitt:sg] attraverso questo [Lastfall:sg] ({groesse} = {wert})",
    "Bruchzustände, Nulllinie waagrecht": "Stati di [Bruch:sg], [Nulllinie:sg] orizzontale",
    "Bruchzustände bei {schnitt}": "Stati di [Bruch:sg] per {schnitt}",
    "blass: anderes {groesse} – Klick legt den Schnitt durch ihn":
        "sbiadito: altro {groesse} – un clic vi pone [Schnitt:il]",
    "– – –  Weg zum Widerstand des Nachweises":
        "– – –  Percorso verso [Widerstand:il] [Nachweis:del]",
    "Kein Interaktionsdiagramm.": "[Diagramm:Nessun] di interazione.",
    "Der Schnitt für die neuen Achsen wird gerechnet …":
        "[Berechnung:Sg] [Schnitt:del] per i nuovi [Achse:pl] in corso …",
    "Interaktionsdiagramm": "[Diagramm:Sg] di interazione",
    "Lastfall wählen": "Scegliere [Lastfall:un]",
    "Diagramme werden gerechnet …": "[Berechnung:Sg] [Diagramm:dei] in corso …",
    "(mit Längszugkraft)": "(con [Zugkraft:sg] longitudinale)",
    "wird nachgeführt …": "aggiornamento …",
    "Bruchzustand": "Stato di [Bruch:sg]",
    "Kein Bruchzustand.": "Nessuno stato di [Bruch:sg].",
    (
        "Überdeckung c: das Polygon erscheint so weit nach innen gerückt – eine Aussparung nach "
        "aussen –, mit Ecken zum Fangen. 0: nicht. Rechnet nicht mit."):
        (
            "[Betonüberdeckung:Sg] c: il poligono appare spostato di tanto verso l’interno – "
            "[Aussparung:un] verso l’esterno –, con [Ecke:pl] per l’aggancio. 0: no. Senza effetto"
            " sui [Ergebnis:pl]."),
    "Flächen": "Aree",
    "Die Überdeckung ist zu gross: vom Polygon bleibt nichts übrig.":
        "[Betonüberdeckung:Il] è troppo grande: del poligono non resta nulla.",
    "Fläche {material}": "Area {material}",
    "Punktbewehrung": "[Bewehrung:Sg] puntuale",
    "Stab ⌀{d}": "Barra ⌀{d}",
    "{n} ⌀{d} @ {teilung} (gewählt {gewaehlt})": "{n} ⌀{d} @ {teilung} (scelto {gewaehlt})",
    "Eine Stahlfläche, über die Linie verschmiert": "Un’area d’acciaio, distribuita sulla linea",
    "n Stäbe, gleich verteilt": "n barre, distribuite uniformemente",
    "Stäbe im Abstand s – gerundet auf einen, der aufgeht":
        "Barre a distanza s – arrotondata a una che torna esatta",
    (
        "Die gewählten unterscheiden sich in der Art – erst eine wählen, dann gelten ihre Felder "
        "für alle."):
        (
            "Gli elementi scelti differiscono nel tipo – sceglierne prima uno, poi i suoi campi "
            "valgono per tutti."),
    "Wie die Stäbe auf der Linie verteilt sind": "Come le barre sono distribuite sulla linea",
    "Wie die Stahlfläche angegeben ist": "Come è indicata l’area d’acciaio",
    "Stahlfläche der ganzen Linie": "Area d’acciaio dell’intera linea",
    "Gewünschte Teilung": "[Teilung:Sg] desiderato",
    "Abstand der Stäbe": "Distanza delle barre",
    "Länge, über die die Stäbe liegen – leer: die der Linie":
        "Lunghezza su cui si trovano le barre – vuoto: quella della linea",
    "Die verschmierte Stahlfläche L/s · π⌀²/4 – vom Kern gerechnet":
        "L’area d’acciaio distribuita L/s · π⌀²/4 – calcolata [Kern:dal]",
    "Starteisen": "Barra iniziale",
    "Ein Stab genau am Anfang der Linie – aus: der Anfang bleibt frei":
        "Una barra esattamente all’inizio della linea – spento: l’inizio resta libero",
    "Endeisen": "Barra finale",
    "Ein Stab genau am Ende der Linie – aus: das Ende bleibt frei":
        "Una barra esattamente alla fine della linea – spento: la fine resta libera",
    "Linienbewehrung": "[Bewehrung:Sg] lineare",
    "Dicke der Schubwand": "Spessore [Schubwand:del]",
    "Bügel ⌀": "[Bügel:Sg] ⌀",
    "Bügeldurchmesser; 0: ohne Bügel": "Diametro [Bügel:dei]; 0: senza [Bügel:pl]",
    "Bügelteilung in Längsrichtung": "[Teilung:Sg] [Bügel:dei] in direzione longitudinale",
    "Schnitte|buegel": "Bracci",
    "Wie viele Bügelschenkel die Wand kreuzen": "Quanti bracci [Bügel:dei] attraversano [Wand:il]",
    (
        "Das Holz rechnet linear, mit den Bemessungswerten der Norm und dem η_w der Feuchteklasse "
        "– ein stossartiger Fall dazu mit η_t."):
        (
            "[Holz:Il] è calcolato linearmente, con [Bemessungswert:i] [Norm:del] e l’η_w "
            "[Feuchteklasse:del] – un caso d’urto inoltre con η_t."),
    "Dauer der Einwirkung – stossartig hebt die Bemessungswerte des Holzes":
        "Durata [Einwirkung:del] – l’urto aumenta [Bemessungswert:i] [Holz:del]",
    "einachsig": "monoassiale",
    "Nur um y: die Nulllinie bleibt waagrecht; M_z und V_y zählen nicht":
        "Solo attorno a y: [Nulllinie:il] resta orizzontale; M_z e V_y non contano",
    "zweiachsig": "biassiale",
    "N, M_y und M_z gleichzeitig: die Nulllinie liegt schief":
        "N, M_y e M_z contemporaneamente: [Nulllinie:il] è inclinato",
    "Nur um y gebogen oder um beide Achsen":
        "Inflesso solo attorno a y o attorno a entrambi [Achse:i]",
    "Längsschub nach SIA 264": "[Längsschub:Sg] secondo SIA 264",
    "Längs­schub": "[Längsschub:Sg]",
    "aus dem Datenblatt des Blechs, aus Versuchen ermittelt – k darf negativ sein":
        "dalla scheda tecnica [Blech:del], determinati con prove – k può essere negativo",
    (
        "gleichmässige Last: ein Viertel der Spannweite; zwei Einzellasten: ihr Abstand a vom "
        "Auflager"):
        (
            "[Last:sg] uniforme: un quarto [Spannweite:del]; due [Einzellast:pl]: la loro distanza"
            " a [Auflager:dal]"),
    "Feld|balken": "[Feld:Sg]",
    "durchlaufend gilt das Endfeld als Einfeld mit 0.9 L, ein Innenfeld mit 0.8 L (5.4.3.5)":
        (
            "in caso di continuità, [Feld:il] di estremità vale come [Feld:un] semplicemente "
            "appoggiata con 0.9 L, [Feld:un] interna con 0.8 L (5.4.3.5)"),
    "bis 26 muss die Durchbiegung nicht gerechnet werden (5.4.4.3)":
        "fino a 26 non occorre calcolare [Durchbiegung:il] (5.4.4.3)",
    "Beiwert m der m-k-Methode, aus dem Datenblatt des Blechs (28)":
        "Coefficiente m [Verfahren:del] m-k, dalla scheda tecnica [Blech:del] (28)",
    "Beiwert k der m-k-Methode, aus dem Datenblatt des Blechs (28) – er darf negativ sein":
        (
            "Coefficiente k [Verfahren:del] m-k, dalla scheda tecnica [Blech:del] (28) – può "
            "essere negativo"),
    "Spannweite des Felds – für die Schublänge und die Schlankheit L/d_p":
        "[Spannweite:Sg] [Feld:del] – per [Spannweite:il] di [Schub:sg] e [Schlankheit:il] L/d_p",
    "Abstand der beiden Einzellasten vom nächsten Auflager, höchstens L/2 – die Schublänge":
        (
            "Distanza dei due [Einzellast:pl] [Auflager:dal] più vicino, al massimo L/2 – "
            "[Spannweite:il] di [Schub:sg]"),
    "Wo das Feld der Decke liegt – danach die Spannweite für den Längsschub":
        "Dove si trova [Feld:il] [Decke:del] – ne dipende [Spannweite:il] per [Längsschub:il]",
    "Wie die Last auf dem Feld steht – danach die Schublänge":
        "Come [Last:il] è disposto [Feld:sul] – ne dipende [Spannweite:il] di [Schub:sg]",
    "{fehlt} – bis dahin wird der Längsschub nicht nachgewiesen.":
        "{fehlt} – fino ad allora [Längsschub:il] non viene verificato.",
    "Stahlprofil": "[Profil:Sg] in acciaio",
    "Gespiegelt an der senkrechten Achse durch die Mitte – beim U der Rücken rechts":
        (
            "Specchiato rispetto [Achse:al] verticale passante per il centro – per una U il dorso "
            "a destra"),
    "Um die Mitte gedreht, gegen den Uhrzeigersinn":
        "Ruotato attorno al centro, in senso antiorario",
    "Gespiegelt": "Specchiato",
    (
        "Die gewählten sind verschiedene Profile – eine Reihe wählen, dann gilt für alle ihr "
        "kleinstes, beim Vollstahl seine Vorgabe."):
        (
            "Quelli scelti sono [Profil:pl] diversi – scegliere una serie: vale allora per tutti "
            "il suo più piccolo, per l’acciaio pieno il suo valore predefinito."),
    "Der Pfeil zeigt links der Zeichenrichtung":
        "La punta indica la sinistra della direzione di tracciamento",
    "Der Pfeil zeigt rechts der Zeichenrichtung":
        "La punta indica la destra della direzione di tracciamento",
    "Pfeil": "Punta",
    "Wohin der Pfeil zeigt: auf den Teil, den der Schnitt abtrennt":
        "Dove è rivolta la punta: verso la parte che [Schnitt:il] separa",
    "b_i = {breite} mm · A′ = {flaeche} mm² abgetrennt":
        "b_i = {breite} mm · A′ = {flaeche} mm² separati",
    (
        "Eine Strecke quer durch den Querschnitt. Der Pfeil zeigt auf den Teil, den sie abtrennt –"
        " zuerst links der Zeichenrichtung; gewählt dreht ihn der Schalter um. Gerechnet wird mit "
        "ihm der Schubfluss, in der Kachel «Schubfluss»."):
        (
            "Un segmento attraverso [Querschnitt:il]. La punta indica la parte che esso separa – "
            "dapprima a sinistra della direzione di tracciamento; se selezionato, il selettore la "
            "inverte. Con esso si calcola [Schubfluss:il], nel riquadro «[Schubfluss:Sg]»."),
    (
        "Schnitt: eine Strecke quer durch den Querschnitt – der Pfeil zeigt auf den Teil, durch "
        "dessen Rand der Schubfluss geht"):
        (
            "[Schnitt:Sg]: un segmento attraverso [Querschnitt:il] – la punta indica la parte "
            "attraverso il cui [Rand:sg] passa [Schubfluss:il]"),
    "die Länge, auf der der Schnitt Material von Material trennt":
        "la lunghezza lungo la quale [Schnitt:il] separa [Material:sg] da [Material:sg]",
    "kein Schnitt": "[Schnitt:nessun]",
    "Normalkraft – Zug positiv": "[Normalkraft:Sg] – trazione positiva",
    "Moment um y – positiv zieht es unten":
        "[Moment:Sg] attorno a y – positivo tende il lembo inferiore",
    "{titel}, in {einheit}": "{titel}, in {einheit}",
    "Bezeichnung des Lastfalls": "Designazione [Lastfall:del]",
    "Lastfall entfernen": "Rimuovere [Lastfall:il]",
    (
        "Je Schnitt der Zeichnung und je Lastfall: der Schubfluss v, die Kraft je Meter, die durch"
        " den Schnitt in den abgetrennten Teil geht, und τ = v/b_i über seine Länge im Material. "
        "Nur die Einwirkung, ohne Widerstand. Die Ergebnisse stehen in der Zusammenfassung."):
        (
            "Per ogni [Schnitt:sg] [Zeichnung:del] e ogni [Lastfall:sg]: [Schubfluss:il] v, la "
            "forza per metro che attraversa [Schnitt:il] nella parte separata, e τ = v/b_i sulla "
            "sua lunghezza [Material:nel]. Solo [Einwirkung:il], senza [Widerstand:sg]. "
            "[Ergebnis:I] si trovano nel riepilogo."),
    "Noch kein Lastfall.": "Ancora [Lastfall:nessun].",
    "Schubfluss in den Schnitten": "[Schubfluss:Sg] [Schnitt:nei]",
    "N und V_z in kN · M_y in kNm · einachsig um y":
        "N e V_z in kN · M_y in kNm · monoassiale attorno a y",
    "eine Strecke quer durch den Querschnitt; der Pfeil zeigt auf den Teil, den sie abtrennt":
        "un segmento attraverso [Querschnitt:il]; la punta indica la parte che esso separa",
    (
        "wächst M über Δx = 10 mm um V·Δx, wächst die Kraft F′ im abgetrennten Teil um ΔF′ – sie "
        "kommt durch den Schnitt"):
        (
            "se M cresce di V·Δx su Δx = 10 mm, la forza F′ nella parte separata cresce di ΔF′ – "
            "essa passa attraverso [Schnitt:il]"),
    (
        "aus zwei Dehnungsebenen des ganzen Querschnitts, gerissen, mit der Rechenwahl des Falls; "
        "elastisch ist v = V·S′/I"):
        (
            "da due distribuzioni piane di [Dehnung:sg] [Querschnitt:del] intera, fessurata, con "
            "la scelta di [Berechnung:sg] del caso; in campo elastico v = V·S′/I"),
    "Erst einen Spannstahl wählen – dann seine Drähte, Litzen oder Stäbe.":
        "Scegliere prima [Spannstahl:un] – poi i suoi fili, [Litze:pl] o barre.",
    "Die gewählten haben verschiedene Spannstähle – erst einen wählen, dann ihr Erzeugnis.":
        (
            "Quelli scelti hanno [Spannstahl:pl] diversi – sceglierne prima uno, poi il loro "
            "prodotto."),
    "{bezeichnung}: ⌀{d} mm, {a} mm² je {art}": "{bezeichnung}: ⌀{d} mm, {a} mm² per {art}",
    "{art}: Durchmesser in mm nach Tabelle 7": "{art}: diametro in mm secondo la tabella 7",
    "Die gewählten unterscheiden sich im Erzeugnis – was man wählt, gilt für alle.":
        "Quelli scelti differiscono nel prodotto – ciò che si sceglie vale per tutti.",
    "Woher die Fläche des Glieds kommt": "Da dove viene l’area [Spannglied:del]",
    "Wie das Glied im Widerstand zählt": "Come [Spannglied:il] conta [Widerstand:nel]",
    "Ob das Glied mit dem Beton verbunden ist": "Se [Spannglied:il] è aderente [Beton:al]",
    (
        "Die gewählten unterscheiden sich in der Menge – erst eine wählen, dann gelten ihre Felder"
        " für alle."):
        (
            "Quelli scelti differiscono nella quantità – sceglierne prima una, poi i suoi campi "
            "valgono per tutti."),
    "Wie viele Drähte, Litzen oder Stäbe das Glied hat":
        "Quanti fili, [Litze:pl] o barre ha [Spannglied:il]",
    "Die gewählten haben verschiedene Spannstähle – erst einen wählen, dann ihre Art.":
        "Quelli scelti hanno [Spannstahl:pl] diversi – sceglierne prima uno, poi il loro tipo.",
    "Die Fläche des ganzen Glieds": "L’area [Spannglied:del] intero",
    "Draht, Litze oder Stab: daran hängt E_p": "Filo, [Litze:sg] o barra: ne dipende E_p",
    "β_p = {neigung}° · lotrecht P∞·sin β_p = {v} kN":
        "β_p = {neigung}° · verticale P∞·sin β_p = {v} kN",
    "Spannglied {glied}": "[Spannglied:Sg] {glied}",
    "Spannstahl: ein Spannglied je Klick – Drähte, Litzen oder Stäbe":
        "[Spannstahl:Sg]: [Spannglied:un] per clic – fili, [Litze:pl] o barre",
    "Gerechnet mit den Rechenwerten der Tragsicherheit.":
        "Calcolato con [Bemessungswert:i] [Tragsicherheit:del].",
    "Ohne Fall kein Nachweis.": "Senza caso, [Nachweis:nessun].",
    "Knickspannungskurve um {achse}": "Curva di [Knicken:sg] attorno a {achse}",
    "Knickspannungskurve um {achse} nach Figur 7: aus dem Profil oder gewählt":
        "Curva di [Knicken:sg] attorno a {achse} secondo la figura 7: [Profil:dal] o scelta",
    "Kurve {kurve}: {grund}": "Curva {kurve}: {grund}",
    "Ohne einzelnes Profil gibt Figur 7 keine Kurve.":
        "Senza [Profil:un] singolo, la figura 7 non dà alcuna curva.",
    (
        "Kriechzahl φ(t,t_0) des Betons für die Verbundstütze – null rechnet ohne Kriechen (SIA "
        "264, (19))"):
        (
            "[Kriechzahl:Sg] φ(t,t_0) [Beton:del] per [Verbundstütze:il] – zero calcola senza "
            "[Kriechen:sg] (SIA 264, (19))"),
    (
        "ψ: das kleinere Endmoment durch das grössere. ψ = 1: konstantes Moment, die Vorgabe; ψ = "
        "0: dreieckig; ψ = −1: gegenläufig"):
        (
            "ψ: [Moment:il] d’estremità minore diviso per il maggiore. ψ = 1: [Moment:sg] "
            "costante, il valore predefinito; ψ = 0: triangolare; ψ = −1: di segno opposto"),
    (
        "ψ ist das Verhältnis der Endmomente: das kleinere durch das grössere, mit Vorzeichen – "
        "von −1 bis 1. Die Vorgabe ψ = 1, ein konstantes Moment, ist der ungünstigste Fall; mit "
        "Querlast oder verschieblich gilt ebenfalls 1 ({referenz})."):
        (
            "ψ è il rapporto [Moment:dei] d’estremità: il minore diviso per il maggiore, con segno"
            " – da −1 a 1. Il valore predefinito ψ = 1, [Moment:un] costante, è il caso più "
            "sfavorevole; con [Querlast:un] o per un sistema spostabile vale ugualmente 1 "
            "({referenz})."),
    "Bezeichnung des Falls": "Designazione del caso",
    "Fall entfernen": "Rimuovere il caso",
    "SIA 263, 5.1.9.1 und Anhang B.6": "SIA 263, 5.1.9.1 e allegato B.6",
    "SIA 264, (24), mit ω nach SIA 263, 5.1.9.1": "SIA 264, (24), con ω secondo SIA 263, 5.1.9.1",
    "Knicken und Kippen nach SIA 263": "[Knicken:Sg] e [Kippen:sg] secondo SIA 263",
    "N negativ: Druck · eine Länge null heisst gehalten":
        "N negativo: compressione · una lunghezza nulla significa vincolato",
    "Knickkurve fehlt": "Curva di [Knicken:sg] mancante",
    "Knicken und Kippen nach SIA 265": "[Knicken:Sg] e [Kippen:sg] secondo SIA 265",
    "Verbundstütze nach SIA 264": "[Verbundstütze:Sg] secondo SIA 264",
    "N negativ: Druck · eine Knicklänge null heisst gehalten":
        "N negativo: compressione · [Knicklänge:un] nulla significa vincolato",
    "im Fall aus c/t wie in der Tragsicherheit, bei N_Ed und den Momenten 1. Ordnung":
        "nel caso da c/t come [Tragsicherheit:nel], con N_Ed e [Moment:i] del 1° ordine",
    "je Achse χ_K aus der Schlankheit und der Kurve: N_K,Rd = χ_K · f_y · A / γ_M1 (7)":
        (
            "per ogni [Achse:sg] χ_K [Schlankheit:dal] e dalla curva: N_K,Rd = χ_K · f_y · A / "
            "γ_M1 (7)"),
    (
        "um die starke Achse, wo ein Moment um sie wirkt: M_cr nach Anhang B, η aus ψ; M_D,Rd = "
        "χ_D · W · f_y / γ_M1 (9)"):
        (
            "attorno [Achse:al] forte, dove agisce [Moment:un] attorno ad esso: M_cr secondo "
            "l’allegato B, η da ψ; M_D,Rd = χ_D · W · f_y / γ_M1 (9)"),
    (
        "Klassen 1 bis 3 nach (50), ein I-Walzprofil auch nach (51) – es gilt die günstigere; "
        "Klasse 4 nach (62) und (63)"):
        (
            "[Sorte:pl] da 1 a 3 secondo (50), [Profil:un] laminato a I anche secondo (51) – vale "
            "la più favorevole; [Sorte:sg] 4 secondo (62) e (63)"),
    "gehalten: um diese Achse knickt der Stab nicht, oder er kippt nicht":
        "vincolato: [Stab:il] non sbanda attorno a questo [Achse:sg], oppure non svergola",
    (
        "Verhältnis der Endmomente, −1 bis 1, im Bild über den Fällen: konstantes Moment 1; mit "
        "Querlast oder verschieblich ebenfalls 1. Die Vorgabe 1 ist der ungünstigste Wert"):
        (
            "Rapporto [Moment:dei] d’estremità, da −1 a 1, nella figura sopra i casi: [Moment:sg] "
            "costante 1; con [Querlast:un] o sistema spostabile ugualmente 1. Il valore "
            "predefinito 1 è il più sfavorevole"),
    "N_Ed bleibt, die Momente wachsen, bis die Gleichung aufgeht":
        "N_Ed resta, [Moment:i] crescono finché l’equazione è soddisfatta",
    "je Achse k_c aus λ_rel = λ/π · √(f_c,0,k / E_0,05), (30) und (31)":
        "per ogni [Achse:sg] k_c da λ_rel = λ/π · √(f_c,0,k / E_0,05), (30) e (31)",
    "nur ein Rechteck, wo ein Moment um die starke Achse wirkt: k_m aus σ_m,crit (39) bis (41)":
        (
            "solo un rettangolo, dove agisce [Moment:un] attorno [Achse:al] forte: k_m da σ_m,crit"
            " (39) fino a (41)"),
    "je Achse für sich: (29) mit Druck allein, (37) mit Druck und Biegung, (38) ohne Druck":
        (
            "ogni [Achse:sg] separatamente: (29) con sola compressione, (37) con compressione e "
            "[Biegung:sg], (38) senza compressione"),
    (
        "ein I-Profil ganz einbetoniert oder kammerbetoniert, oder ein Rohr mit Beton gefüllt "
        "(Tabelle 7) – doppelsymmetrisch, 0.2 ≤ h/b ≤ 5 und 0.2 ≤ δ ≤ 0.9"):
        (
            "[Profil:un] a I completamente rivestito o parzialmente rivestito, oppure [Rohr:un] "
            "riempito di [Beton:sg] (tabella 7) – doppiamente simmetrico, 0.2 ≤ h/b ≤ 5 e 0.2 ≤ δ "
            "≤ 0.9"),
    (
        "die Achse ohne Moment: N_Ed ≤ χ_K · N_pl,Rd (15), λ̄ aus (EI)_eff mit 0.6 · E_c,eff (17),"
        " höchstens 2"):
        (
            "[Achse:il] senza [Moment:sg]: N_Ed ≤ χ_K · N_pl,Rd (15), λ̄ da (EI)_eff con 0.6 · "
            "E_c,eff (17), al massimo 2"),
    (
        "die Achse mit Moment: M_Ed,II = k · M_Ed + k_0 · N_Ed · e_0, k nach (24), e_0 nach "
        "Tabelle 7 – gegen 0.9 · μ_d · M_pl,Rd (25), mit S420 und S460 0.8"):
        (
            "[Achse:il] con [Moment:sg]: M_Ed,II = k · M_Ed + k_0 · N_Ed · e_0, k secondo (24), "
            "e_0 secondo la tabella 7 – confrontato con 0.9 · μ_d · M_pl,Rd (25), con S420 e S460 "
            "0.8"),
    "beide Achsen linear zusammen (5.3.5): Σ M_Ed,II / (μ_d · M_pl,Rd) ≤ 0.9":
        (
            "entrambi gli [Achse:pl] combinati linearmente (5.3.5): Σ M_Ed,II / (μ_d · M_pl,Rd) ≤ "
            "0.9"),
    "Länge der Stütze zwischen ihren seitlich unverschieblich gehaltenen Enden – für k und e_0":
        "Lunghezza [Stütze:del] tra le sue estremità vincolate lateralmente – per k ed e_0",
    "Kriechzahl des Betons: E_c,eff = E_cm / (1 + N_G,Ed/N_Ed · φ) (19)":
        "[Kriechzahl:Sg] [Beton:del]: E_c,eff = E_cm / (1 + N_G,Ed/N_Ed · φ) (19)",
    "gehalten: um diese Achse knickt die Stütze nicht, und ihr Moment wächst nicht":
        (
            "vincolato: [Stütze:il] non sbanda attorno a questo [Achse:sg], e il suo [Moment:sg] "
            "non cresce"),
    (
        "Als Verbundstütze rechnet ein einziges I-Profil oder Rohr der Profiltabelle: ganz "
        "einbetoniert, kammerbetoniert oder mit Beton gefüllt (Tabelle 7). Ihre Enden sind "
        "seitlich unverschieblich gehalten. Gerechnet wird mit den Rechenwerten der "
        "Tragsicherheit, der Beton im gefüllten Rohr mit 1.0 · f_cd."):
        (
            "Come [Verbundstütze:sg] si calcola un solo [Profil:sg] a I o [Rohr:sg] della tabella "
            "[Profil:dei]: completamente rivestito, parzialmente rivestito o riempito di "
            "[Beton:sg] (tabella 7). Le sue estremità sono vincolate lateralmente. [Berechnung:Il]"
            " usa [Bemessungswert:i] [Tragsicherheit:del], [Beton:il] [Rohr:nel] riempito con 1.0 "
            "· f_cd."),
    "Bruttoquerschnitt, vom Kern gerechnet": "[Querschnitt:Sg] lorda, calcolata [Kern:dal]",
    "nimmt Fläche weg": "sottrae area",
    "Stahlprofile": "[Profil:Pl] in acciaio",
    "Blechverbunddecken": "[Blechverbunddecke:Pl]",
    "b_w {dicke} · ⌀{d} @ {s} · {schnitte}-schnittig":
        "b_w {dicke} · ⌀{d} @ {s} · {schnitte} bracci",
    "Hilfslinien": "Linee ausiliarie",
    "Blech­verbund­decke": "[Blechverbunddecke:Sg]",
    "Blechverbunddecke: Beton auf einem Profilblech, die Masse aus dem Datenblatt":
        (
            "[Blechverbunddecke:Sg]: [Beton:sg] su [Blech:un] grecata, le dimensioni dalla scheda "
            "tecnica"),
    "Die Ecke links unten – die Unterkante der Rippen – kommt an den Punkt":
        "[Ecke:Il] in basso a sinistra – il lembo inferiore [Rippe:dei] – viene posto nel punto",
    (
        "Vorlage: ein Querschnitt zum Anfangen, etwa Rechteck, T-Balken oder Kreis – mit Bewehrung"
        " je Lage"):
        (
            "[Vorlage:Sg]: [Querschnitt:un] per iniziare, ad esempio rettangolo, [Balken:sg] a T o"
            " cerchio – con [Bewehrung:sg] per strato"),
    "Die Ecke unten links kommt an den Punkt":
        "[Ecke:Il] in basso a sinistra viene posto nel punto",
    "{was}: Einsetzpunkt": "{was}: punto di inserimento",
    "{hinweis} · Enter ohne Zahlen: Ursprung": "{hinweis} · Invio senza numeri: origine",
    "Woraus die Flächen der Vorlage sind – so auch die nächste gezeichnete":
        "Di cosa sono le superfici [Vorlage:del] – così anche la prossima disegnata",
    "Bewehrung und Schubwände liegen nur im Beton – die Vorlage kommt ohne.":
        "[Bewehrung:Il] e [Schubwand:i] stanno solo [Beton:nel] – [Vorlage:il] ne è privo.",
    "Bewehrung liegt nur im Beton – die Vorlage kommt ohne.":
        "[Bewehrung:Il] sta solo [Beton:nel] – [Vorlage:il] ne è privo.",
    "Woraus das Profil ist": "Di cosa è fatto [Profil:il]",
    "Stahlprofil: ein Walzprofil der Tabelle aus Baustahl, gedreht und gespiegelt":
        (
            "[Profil:Sg] in acciaio: [Profil:un] laminato della tabella, in [Baustahl:sg], ruotato"
            " e specchiato"),
    "Die Mitte des Profils kommt an den Punkt": "Il centro [Profil:del] viene posto nel punto",
    "Querschnitt zeichnen": "Disegnare [Querschnitt:un]",
    (
        "Querschnitt zeichnen: Ecke um Ecke eine Fläche aus Beton, Baustahl oder Holz – ohne "
        "Material eine Aussparung"):
        (
            "Disegnare [Querschnitt:un]: [Ecke:sg] dopo [Ecke:sg] una superficie di [Beton:sg], "
            "[Baustahl:sg] o [Holz:sg] – senza [Material:sg] [Aussparung:un]"),
    "Bewehrung: eine Linie mit Stäben oder einzelne Stäbe":
        "[Bewehrung:Sg]: una linea di barre o barre singole",
    "Schubwand: eine Wand mit Bügeln, für Querkraft und Torsion":
        "[Schubwand:Sg]: [Wand:un] con [Bügel:pl], per [Querkraft:sg] e [Torsion:sg]",
    "Hilfspunkt: ein Knoten ohne Element, zum Fangen":
        "Punto ausiliario: [Knoten:un] senza elemento, per l’aggancio",
    "Ein Knoten ohne Element: daran fängt der Zeiger.":
        "[Knoten:Un] senza elemento: il puntatore vi si aggancia.",
    "Hilfslinie: rechnet nicht mit – geschlossen wird sie zur Fläche":
        "Linea ausiliaria: non entra [Berechnung:nel] – chiusa, diventa una superficie",
    "Rechnet nicht mit. Gewählt und geschlossen, werden Hilfslinien zu einer Fläche.":
        (
            "Non entra [Berechnung:nel]. Selezionate e chiuse, le linee ausiliarie diventano una "
            "superficie."),
    "Der Kern liest die Zeichnung …": "[Kern:Il] legge [Zeichnung:il] …",
    "Linienbewehrung: Stäbe auf einer Linie, nach Anzahl, Teilung oder verschmiert":
        (
            "[Bewehrung:Sg] lineare: barre lungo una linea, per numero, per [Teilung:sg] o "
            "distribuita"),
    "Punktbewehrung: ein Stab je Klick": "[Bewehrung:Sg] puntuale: una barra per clic",
    "Wie die Bewehrung gezeichnet wird": "Come viene disegnata [Bewehrung:il]",
    "{name}: V_Ed = {V_Ed} kN, V_Rd = {V_Rd} kN, α_eff = {grad} (α = {alpha}°)":
        "{name}: V_Ed = {V_Ed} kN, V_Rd = {V_Rd} kN, α_eff = {grad} (α = {alpha}°)",
    "{name}: ⌀{d} {stahl}": "{name}: ⌀{d} {stahl}",
    "Das sind die äussersten Werte. Gerechnet sind alle {n} Stellen.":
        "Questi sono i valori estremi. Sono calcolate tutte le {n} posizioni.",
    (
        "Je Kombination des Systems die massgebenden Stellen der Stäbe: grösstes und kleinstes "
        "M_y, M_z und N, grösstes |V_z|, |V_y| und |T|, je mit den übrigen Schnittgrössen dort. "
        "Jede ist ein Lastfall der Nachweise, für die ihre Kombination gilt, neben den eigenen; "
        "gezeigt wird der massgebende."):
        (
            "Per ogni combinazione del sistema, le posizioni determinanti [Stab:dei]: M_y, M_z e N"
            " massimi e minimi, |V_z|, |V_y| e |T| massimi, ciascuno con [Schnittgrösse:i] "
            "restanti in quel punto. Ognuna è [Lastfall:un] [Nachweis:dei] per cui vale la sua "
            "combinazione, accanto ai propri; è mostrato quello determinante."),
    (
        "häufige Stellen gehen in das Fliessen, quasi-ständige in die Stahlspannung aus der "
        "Rissbreite; seltene zählen am Querschnitt nicht. Hat das System eine Art nicht, bleibt "
        "der Anteil der Tragsicherheit"):
        (
            "le posizioni frequenti entrano nello snervamento, quelle quasi permanenti [Spannung:nel] "
            "dell’acciaio [Rissbreite:dal]; quelle rare non contano per [Querschnitt:il]. Se al "
            "sistema manca un tipo, resta la quota [Tragsicherheit:del]"),
    "ihre Stellen sind Lastfälle jedes Nachweises der Tragsicherheit":
        "le loro posizioni sono [Lastfall:pl] di ogni [Nachweis:sg] [Tragsicherheit:del]",
    "{n} weitere {n:Stelle|Stellen} aus dem Balkensystem gerechnet":
        "{n} {n:altra posizione|altre posizioni} [Balkensystem:del] {n:calcolata|calcolate}",
}
