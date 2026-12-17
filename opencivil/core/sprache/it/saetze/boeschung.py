# Die Sätze aus opencivil/boeschung/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Angaben zur Böschung": "Dati [Böschung:del]",
    "Ausdehnung": "Estensione",
    "Beiwert der veränderlichen Lasten, quasi-ständig":
        "Coefficiente [Last:dei] variabili, quasi permanente",
    "Beiwert für die Ausdehnung des Bruchkörpers":
        "Coefficiente per l’estensione [Gleitkörper:del]",
    "Bishop": "Bishop",
    "Das Wasser strömt parallel zum Hang, sein Spiegel t_w lotrecht unter dem Gelände":
        "L’acqua scorre parallela al versante, il suo livello t_w in verticale sotto il terreno",
    (
        "Der Anker {a.name} ist stärker festgesetzt, als er trägt: γ_A · P_0 = "
        "{a_gamma_a_a_p_0:.1f} kN ist mehr als R_k / γ_M = {a_r_k_a_gamma_m:.1f} kN (SIA 267:2013,"
        " Gl. (60)). Er zählt mit R_k / γ_M."):
        (
            "[Anker:Il] {a.name} è bloccato a una forza superiore a quella che può portare: γ_A · "
            "P_0 = {a_gamma_a_a_p_0:.1f} kN supera R_k / γ_M = {a_r_k_a_gamma_m:.1f} kN (SIA "
            "267:2013, eq. (60)). Conta con R_k / γ_M."),
    "Der Boden": "Il terreno",
    (
        "Der Boden ist gesättigt mit γ_g = {gamma_g:.1f} kN/m³ nicht schwerer als das Wasser mit "
        "γ_w = {gamma_w:.1f} kN/m³ – unter dem Grundwasserspiegel trüge er nichts."):
        (
            "Saturo, con γ_g = {gamma_g:.1f} kN/m³, il terreno non è più pesante dell’acqua con "
            "γ_w = {gamma_w:.1f} kN/m³ – sotto [Grundwasserspiegel:il] non porterebbe nulla."),
    (
        "Der Gleitkörper, den das Suchraster {s.raster.name} fand, reicht bis an den Rand des "
        "Schnitts: dahinter kann ein ungünstigerer liegen – die Schichten weiter zeichnen."):
        (
            "[Gleitkörper:Il] trovata dalla griglia di ricerca {s.raster.name} arriva fino "
            "[Rand:al] [Schnitt:del]: oltre può trovarsene una più sfavorevole – disegnare gli "
            "strati più lontano."),
    (
        "Der Grundwasserspiegel liegt mit t_w = {h.t_w:.2f} m nicht über der Gleitfläche in t = "
        "{h.t:.2f} m: das Wasser zählt nicht, der Hang rechnet wie trocken."):
        (
            "Con t_w = {h.t_w:.2f} m [Grundwasserspiegel:il] non si trova al di sopra "
            "[Gleitfläche:del] a t = {h.t:.2f} m: l’acqua non conta, il versante è calcolato come "
            "asciutto."),
    "Der Hang ist trocken – oder das Wasser steht tiefer als die Gleitfläche":
        "Il versante è asciutto – oppure l’acqua è più in basso [Gleitfläche:del]",
    "Der ausgeschlossene Gleitkreis {k.kreis.name} {k.grund} – er schliesst nichts aus.":
        "Il cerchio di [Gleiten:sg] escluso {k.kreis.name} {k.grund} – non esclude nulla.",
    (
        "Die Absenkung {b.absenkung[0].name} braucht einen Grundwasserspiegel, von dem das Wasser "
        "absinkt – ihn mit dem Werkzeug «Grundwasser» zeichnen, wie er vor der Absenkung steht."):
        (
            "L’abbassamento {b.absenkung[0].name} richiede [Grundwasserspiegel:un] da cui l’acqua "
            "si abbassa – disegnarlo con lo strumento «[Grundwasser:Sg]», come si trova prima "
            "dell’abbassamento."),
    (
        "Die Absenkung {nachher.name} liegt bei x = {ort_x} m über dem Grundwasserspiegel "
        "{vorher.name} – nach einer Absenkung steht das Wasser tiefer, nirgends höher."):
        (
            "L’abbassamento {nachher.name} si trova, a x = {ort_x} m, sopra "
            "[Grundwasserspiegel:il] {vorher.name} – dopo un abbassamento l’acqua è più bassa, in "
            "nessun punto più alta."),
    (
        "Die Last {l.name} reicht über den Schnitt hinaus, der von x = {ort_x0} bis {ort_x1} m "
        "geht: daneben liegt kein Gelände, dort zählt sie nicht."):
        (
            "[Last:Il] {l.name} va oltre [Schnitt:il], che va da x = {ort_x0} a {ort_x1} m: "
            "accanto non c’è terreno, lì non conta."),
    "Die Schicht {name}": "Lo strato {name}",
    (
        "Die Schicht {name} ist gesättigt mit γ_g = {gamma_g:.1f} kN/m³ nicht schwerer als das "
        "Wasser mit γ_w = {gamma_w:.1f} kN/m³ – unter dem Grundwasserspiegel trüge sie nichts."):
        (
            "Saturo, con γ_g = {gamma_g:.1f} kN/m³, lo strato {name} non è più pesante dell’acqua "
            "con γ_w = {gamma_w:.1f} kN/m³ – sotto [Grundwasserspiegel:il] non porterebbe nulla."),
    (
        "Die Suche des Suchrasters {raster} hielt nach {n} {was} an, beim Höchstwert, ehe der "
        "Simplex sich zusammenzog: ein etwas kleineres F ist möglich."):
        (
            "La ricerca della griglia di ricerca {raster} si è fermata dopo {n} {was}, al numero "
            "massimo, prima che il simplesso si contraesse: è possibile un F leggermente più "
            "piccolo."),
    "Die Wand {w.name} hat keine Länge – sie braucht einen Kopf und einen Fuss.":
        "[Wand:Il] {w.name} non ha lunghezza – le servono una testa e un piede.",
    "Die Wand {w.name} hält nichts: {h.grund}.":
        "[Wand:Il] {w.name} non trattiene nulla: {h.grund}.",
    "Die Wand {w.name} liegt waagrecht – sie geht von ihrem Kopf hinunter zum Fuss.":
        "[Wand:Il] {w.name} è orizzontale – scende dalla sua testa al piede.",
    (
        "Die Wand {w.name}: die Gleitfläche kreuzt sie bei ({ort_x}; {ort_y}), {h.einbindung:.2f} "
        "m über ihrem Fuss"):
        (
            "[Wand:Il] {w.name}: [Gleitfläche:il] la attraversa in ({ort_x}; {ort_y}), "
            "{h.einbindung:.2f} m sopra il suo piede"),
    "Drei": "Tre",
    "Ein Grundwasserspiegel genügt: {w.name} ist einer zu viel.":
        "Basta [Grundwasserspiegel:un]: {w.name} è di troppo.",
    "Eine Absenkung genügt: {w.name} ist eine zu viel.":
        "Basta un abbassamento: {w.name} è di troppo.",
    "Ende\\ (x;\\ y)\\ [\\mathrm{{m}}]": "Estremità\\ (x;\\ y)\\ [\\mathrm{{m}}]",
    "Erfüllungsgrad Geländebruch": "[Erfüllungsgrad:Sg] della stabilità globale",
    "Fellenius": "Fellenius",
    "Fuss\\ (x;\\ y)\\ [\\mathrm{{m}}]": "Piede\\ (x;\\ y)\\ [\\mathrm{{m}}]",
    "Geländebruch": "Stabilità globale",
    "Gleitfläche": "[Gleitfläche:Sg]",
    "Gleitflächen": "[Gleitfläche:Pl]",
    "Grundwasserspiegel {spiegel}.":
        "[Grundwasserspiegel:Sg] {spiegel}.",
    (
        "Im Erdbeben rechnet das Werkzeug den Erdwiderstand vor der Wand {w.name} wie ohne, obwohl"
        " er dann kleiner ist (SIA 267:2013, 7.5.3.4). Wo das zählt, ihren Widerstand von Hand "
        "eingeben."):
        (
            "In caso di [Erdbeben:sg] lo strumento calcola [Erdwiderstand:il] davanti [Wand:al] "
            "{w.name} come senza, benché sia allora minore (SIA 267:2013, 7.5.3.4). Dove conta, "
            "inserire a mano la [Widerstand:sg] [Wand:del]."),
    (
        "Im Schnitt gezeichnet: Schichten, Wasser, Gleitkreise und Gleitpolygone, Suchraster, "
        "Lasten, Wände und Anker"):
        (
            "Disegnato [Schnitt:nel]: strati, acqua, cerchi e poligoni di [Gleiten:sg], griglie di"
            " ricerca, [Last:pl], [Wand:pl] e [Anker:pl]"),
    (
        "In {_lamellen_gehoben} fiele {zeichen} unter {TEILER_MIN:.1f}: die Gleitfläche steigt "
        "dort steil an, und die Lamelle trüge rechnerisch zu viel. Dort zählt {zeichen} = "
        "{TEILER_MIN:.1f} (mit * markiert) – nach Vorgabe, nicht nachgeschlagen, auf der sicheren "
        "Seite."):
        (
            "In {_lamellen_gehoben} {zeichen} scenderebbe sotto {TEILER_MIN:.1f}: lì "
            "[Gleitfläche:il] sale ripida e [Lamelle:il] porterebbe in teoria troppo. Lì vale "
            "{zeichen} = {TEILER_MIN:.1f} (segnato con *) – per impostazione, non verificato "
            "[Norm:nel], a favore di sicurezza."),
    (
        "In {_lamellen_zug} fällt die Gleitfläche so steil ab, dass n_α unter {TEILER_MIN:.1f} "
        "fiele, und die Lamelle zöge rechnerisch an der Gleitfläche. Zug hält der Boden nicht: "
        "dort zählt nur, was ihr Gewicht an der Gleitfläche hält, R_i = F · (G + V) / (sin α · cos"
        " α) (mit † markiert) – nach Vorgabe, nicht nachgeschlagen, auf der sicheren Seite."):
        (
            "In {_lamellen_zug} [Gleitfläche:il] scende così ripida che n_α scenderebbe sotto "
            "{TEILER_MIN:.1f}, e [Lamelle:il] tirerebbe in teoria [Gleitfläche:sul]. Il terreno "
            "non resiste a trazione: lì conta solo ciò che il suo peso trattiene "
            "[Gleitfläche:sul], R_i = F · (G + V) / (sin α · cos α) (segnato con †) – per "
            "impostazione, non verificato [Norm:nel], a favore di sicurezza."),
    (
        "In {lamellen} drückt das Porenwasser stärker, als die Lamelle auf die Gleitfläche drückt:"
        " dort zählt keine Reibung."):
        (
            "In {lamellen} l’acqua interstiziale spinge più di quanto [Lamelle:il] prema "
            "[Gleitfläche:sul]: lì non conta alcun attrito."),
    "Janbu": "Janbu",
    "Kopf\\ (x;\\ y)\\ [\\mathrm{{m}}]": "Testa\\ (x;\\ y)\\ [\\mathrm{{m}}]",
    "Kreisen": "cerchi",
    "Lamelle": "[Lamelle:Sg]",
    "Lamelle je Lastfall": "[Lamelle:Sg] per [Lastfall:sg]",
    "Lamelle {nummern[0]}": "[Lamelle:Sg] {nummern[0]}",
    "Lastbeiwert der veränderlichen Lasten": "Coefficiente di [Last:sg] [Last:dei] variabili",
    "Lastbeiwert veränderlich": "Coefficiente di [Last:sg], variabile",
    "Liegt immer, etwa eine Aufschüttung: zählt 1.0-fach wie das Gewicht des Bodens":
        (
            "Sempre presente, ad esempio un riporto: conta con il fattore 1.0, come il peso del "
            "terreno"),
    (
        "Liegt nicht immer, etwa Verkehr: zählt γ_Q-fach – oder gar nicht, wo der Gleitkörper ohne"
        " sie ungünstiger ist"):
        (
            "Non sempre presente, ad esempio il traffico: conta con il fattore γ_Q – o per niente,"
            " dove [Gleitkörper:il] è più sfavorevole senza di esso"),
    "Nachweis": "[Nachweis:Sg]",
    "Nur das Gewicht, die Lasten und das Wasser": "Solo il peso, [Last:i] e l’acqua",
    "Partialfaktor c'": "[Partialfaktor:Sg] c'",
    "Partialfaktor der Kohäsion": "[Partialfaktor:Sg] [Kohäsion:del]",
    "Partialfaktor der undrainierten Scherfestigkeit":
        "[Partialfaktor:Sg] [Scherfestigkeit:del] non drenata",
    "Partialfaktor des Reibungswinkels": "[Partialfaktor:Sg] [Reibungswinkel:del]",
    "Partialfaktor s_u": "[Partialfaktor:Sg] s_u",
    "Partialfaktor tan φ'": "[Partialfaktor:Sg] tan φ'",
    "Polygonzügen": "poligonali",
    "Scherwiderstand, Bemessungswert": "[Widerstand:Sg] a [Schub:sg], [Bemessungswert:sg]",
    (
        "Schwedische Methode: jede Lamelle für sich, ohne Kräfte zwischen ihnen – einfacher, F "
        "meist etwas kleiner"):
        (
            "[Verfahren:Sg] svedese: ogni [Lamelle:sg] a sé, senza forze tra loro – più semplice, "
            "F di solito un po’ più piccolo"),
    "Suche": "Ricerca",
    "Suchraster {name}: {raster}. Es zählen {zaehlen}.":
        "Griglia di ricerca {name}: {raster}. Contano {zaehlen}.",
    "Suchraster {name}: {raster}. Es zählen {zaehlen}; {nicht}.":
        "Griglia di ricerca {name}: {raster}. Contano {zaehlen}; {nicht}.",
    "Treibende Kräfte": "Forze motrici",
    "Treibende Kräfte, ohne was Wände und Anker halten":
        "Forze motrici, senza ciò che trattengono [Wand:pl] e [Anker:pl]",
    (
        "Vereinfacht nach Bishop: die Lamellen stützen einander waagrecht – meist genauer, F etwas"
        " grösser"):
        (
            "Bishop semplificato: [Lamelle:i] si sostengono a vicenda orizzontalmente – di solito "
            "più preciso, F un po’ più grande"),
    "Verhalten": "Comportamento",
    "Veränderliche Lasten": "[Last:Pl] variabili",
    "Vier": "Quattro",
    "Was sie einem Gleitkörper entgegenhält, den sie kreuzt, je Meter eingegeben":
        "Ciò che oppone a [Gleitkörper:un] che attraversa, inserito per metro",
    "Widerstandsbeiwert": "[Widerstandsbeiwert:Sg]",
    "Widerstandsbeiwert des Geländebruchs": "[Widerstandsbeiwert:Sg] per la stabilità globale",
    (
        "Wände und Anker halten allein, was den Gleitkörper treibt: ΔR_d = {s.halt:.1f} kN/m ≥ E_d"
        " = {s.E:.1f} kN/m."):
        (
            "[Wand:Pl] e [Anker:pl] trattengono da soli ciò che spinge [Gleitkörper:il]: ΔR_d = "
            "{s.halt:.1f} kN/m ≥ E_d = {s.E:.1f} kN/m."),
    "Zwei": "Due",
    "ein Mittelpunkt": "un centro",
    "im Erdbeben": "con [Erdbeben:sg]",
    "je {len_radien} Radien von {radien[0]:.2f} bis {radien2:.2f} m":
        "{len_radien} raggi ciascuno, da {radien[0]:.2f} a {radien2:.2f} m",
    "mit den veränderlichen Lasten {faktor}-fach":
        "con [Last:i] variabili moltiplicati per {faktor}",
    "ohne Erdbeben": "senza [Erdbeben:sg]",
    "ständig": "permanente",
    "teilt c'_k der drainierten Schichten": "divide c'_k degli strati drenati",
    "teilt s_u,k der undrainierten Schichten": "divide s_u,k degli strati non drenati",
    "teilt tan φ'_k der drainierten Schichten": "divide tan φ'_k degli strati drenati",
    "unendlich lange Böschung": "[Böschung:sg] infinita",
    "ungünstigere": "più sfavorevole",
    "ungünstigste": "più sfavorevole",
    (
        "vervielfacht die veränderlichen Lasten; jeder Gleitkörper rechnet auch ohne sie, und das "
        "kleinere F zählt"):
        (
            "moltiplica [Last:i] variabili; ogni [Gleitkörper:sg] è calcolata anche senza di essi,"
            " e conta l’F minore"),
    "veränderlich": "variabile",
    "{raster.n_x} × {raster.n_y} Mittelpunkte": "{raster.n_x} × {raster.n_y} centri",
    (
        "{s.verfahren.beschriftung} hat nach 100 Schritten kein festes F gefunden – die letzte "
        "Zahl gilt."):
        (
            "{s.verfahren.beschriftung} non ha trovato un F stabile dopo 100 iterazioni – vale "
            "l’ultimo valore."),
    "{satz}, unendlich lange Böschung mit F = {s.F:.2f}.":
        "{satz}, [Böschung:sg] infinita con F = {s.F:.2f}.",
    "{self.name}, Polygon": "{self.name}, poligono",
    "{wer} hat nur einen Punkt – eine Linie braucht zwei.":
        "{wer} ha un solo punto – una linea ne richiede due.",
    (
        "{wer} läuft bei x = {ort_zurueck} m zurück – senkrecht springen darf die Linie, zurück "
        "laufen nicht: einen Überhang rechnet das Werkzeug nicht."):
        (
            "{wer} torna indietro a x = {ort_zurueck} m – la linea può saltare in verticale, ma "
            "non tornare indietro: lo strumento non calcola uno strapiombo."),
    (
        "{wer} reicht nicht über die ganze Breite des Schnitts, von x = {ort_x0} bis {ort_x1} m: "
        "{wo}."):
        "{wer} non copre tutta la larghezza [Schnitt:del], da x = {ort_x0} a {ort_x1} m: {wo}.",
    "{wer} steht senkrecht – die Linie muss von einem Rand des Schnitts zum anderen gehen.":
        "{wer} è in verticale – la linea deve andare da un [Rand:sg] [Schnitt:del] all’altro.",
    "{wer} trägt nichts – {satz}.": "{wer} non porta nulla – {satz}.",
    (
        "{zahlwort} Lastfälle – {liste}. Es zählt der {welcher}, {zaehlt}; für ihn "
        "gelten die Zahlen hier."):
        (
            "{zahlwort} [Lastfall:pl] – {liste}. Conta il {welcher}, {zaehlt}; per esso "
            "valgono i valori qui riportati."),
    "mit": "con",
    "ohne": "senza",
    "unendlich lang": "infinitamente lungo",
    "beliebig": "qualsiasi",
    (
        "Dazu die Bemessungssituation Erdbeben: jede Lamelle trägt waagrecht die Ersatzkraft nach "
        "SIA 267, Gl. (23), die veränderlichen Lasten zählen ψ_2-fach – das kleinere F zählt"):
        (
            "In più la situazione di [Bemessung:sg] [Erdbeben:sg]: ogni [Lamelle:sg] porta "
            "orizzontalmente la [Ersatzkraft:sg] secondo SIA 267, eq. (23), i [Last:pl] variabili "
            "contano con ψ_2 – il F minore è determinante"),
    (
        "Ein Hang, der sich ohne Ende gleich fortsetzt: eine Neigung, eine Gleitfläche parallel "
        "dazu und ein Boden – eine Lamelle genügt"):
        (
            "Un versante che prosegue senza fine allo stesso modo: un’inclinazione, una "
            "[Gleitfläche:sg] parallela e un terreno – basta un [Lamelle:sg]"),
    (
        "Als Dübel unter der Gleitfläche, wie ein Pfahl quer zu seiner Achse: aus dem "
        "Erdwiderstand und dem Biegewiderstand M_Rd, höchstens V_Rd"):
        (
            "Come spinotto sotto [Gleitfläche:il], come [Pfahl:un] sollecitato trasversalmente al "
            "suo [Achse:sg]: [Erdwiderstand:dal] e [Biegewiderstand:dal] M_Rd, al massimo V_Rd"),
    (
        "Eine Böschung oder freie Schwergewichtsmauer mit der grösseren Verschiebung der Tabelle "
        "2, 300 · a_gd/g · S mm, oder eine verankerte Wand, die sich mindestens so weit "
        "verschieben darf"):
        (
            "[Böschung:Un] o un muro a gravità libero con [Verschiebung:il] maggiore della tabella"
            " 2, 300 · a_gd/g · S mm, o [Wand:un] ancorata che può spostarsi almeno altrettanto"),
    (
        "Eine Böschung oder freie Schwergewichtsmauer mit der kleineren Verschiebung der Tabelle "
        "2, 200 · a_gd/g · S mm, oder eine verankerte Wand, die sich 200 bis 300 · a_gd/g · S mm "
        "verschieben darf"):
        (
            "[Böschung:Un] o un muro a gravità libero con [Verschiebung:il] minore della tabella "
            "2, 200 · a_gd/g · S mm, o [Wand:un] ancorata che può spostarsi da 200 a 300 · a_gd/g "
            "· S mm"),
    (
        "Eine verankerte Wand, die sich weniger als 200 · a_gd/g · S mm verschieben darf, oder "
        "eine Wand, die auf Biegung trägt, abgestützt oder ein Widerlager ist"):
        (
            "[Wand:Un] ancorata che può spostarsi meno di 200 · a_gd/g · S mm, o [Wand:un] che "
            "porta a [Biegung:sg], è puntellata o costituisce una spalla"),
    (
        "in der Regel 1.0 bis 1.2 – gegen 1.2, wo das Modell den Bruch nur grob trifft oder auf "
        "die Festigkeit empfindlich reagiert"):
        (
            "di regola da 1.0 a 1.2 – verso 1.2 dove la modellazione coglie [Bruch:il] solo "
            "approssimativamente o è sensibile [Scherfestigkeit:al]"),
    (
        "in üblichen Gleitkreisberechnungen 1.5; 2.0 bis 2.5 für grosse Bruchkörper, über 10 m "
        "mächtig oder über 30 m ausgedehnt; 1.0 für kleine wie ein Erddruckkeil"):
        (
            "nei [Berechnung:pl] usuali con cerchi di [Gleiten:sg] 1.5; da 2.0 a 2.5 per grandi "
            "[Gleitkörper:pl], spesse oltre 10 m o estese oltre 30 m; 1.0 per quelle piccole, come"
            " un cuneo di [Erddruck:sg]"),
    (
        "so zählen die veränderlichen Lasten im Erdbeben: Fahrzeuge unter 3.5 t 0.6, von 3.5 bis "
        "16 t 0.3; Lager 0.8; Wohnen und Büro 0.3"):
        (
            "così contano [Last:i] variabili in caso di [Erdbeben:sg]: veicoli sotto 3.5 t 0.6, da"
            " 3.5 a 16 t 0.3; depositi 0.8; abitazioni e uffici 0.3"),
    "je ein Radius von {radius:.2f} m": "un raggio ciascuno di {radius:.2f} m",
    "{mitten}, {je}: {kreise} {kreise:Kreis|Kreise}":
        "{mitten}, {je}: {kreise} {kreise:cerchio|cerchi}",
    "ohne die veränderlichen Lasten": "senza [Last:i] variabili",
    "{satz}, {verfahren} mit F = {F:.2f}.": "{satz}, {verfahren} con F = {F:.2f}.",
    "Böschung: {name}": "[Böschung:Sg]: {name}",
    "; mit Bemessungswerten nach {v.verfahren.beschriftung} F = {F}":
        "; con [Bemessungswert:pl] secondo {v.verfahren.beschriftung} F = {F}",
    "Am linken Ende": "All’estremità sinistra",
    "Am rechten Ende": "All’estremità destra",
    "Ausgeschlossene Gleitkreise": "Cerchi di [Gleiten:sg] esclusi",
    "Beiwert der Ersatzkraft des Erdbebens": "Coefficiente [Ersatzkraft:del] sismica",
    "Beiwert der waagrechten Ersatzkraft A = k_h · G_k":
        "Coefficiente [Ersatzkraft:del] orizzontale A = k_h · G_k",
    "Bemessungskriterium des Grenzzustands Typ 3":
        "Criterio di [Bemessung:sg] dello stato limite di tipo 3",
    "Bishop beginnt mit F = {s.schritte[0]:.4f} nach Fellenius":
        "Bishop inizia con F = {s.schritte[0]:.4f} secondo Fellenius",
    (
        "Das Erdbeben hebt die Lamelle stärker, als sie auf die Gleitfläche drückt: dort zählt "
        "keine Reibung, N = 0 (mit * markiert) – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Erdbeben:Il] solleva [Lamelle:il] più di quanto esso prema [Gleitfläche:sul]: lì non"
            " conta alcun attrito, N = 0 (contrassegnato con *) – per impostazione, non verificato"
            " [Norm:nel]."),
    "Das Gleitpolygon {self.polygon.name}": "Il poligono di [Gleiten:sg] {self.polygon.name}",
    (
        "Das Suchraster {r.name} hat eine einspringende Ecke oder keine Fläche – seine vier Ecken "
        "müssen ein Viereck umschliessen."):
        (
            "La griglia di ricerca {r.name} ha [Ecke:un] rientrante o nessuna superficie – i suoi "
            "quattro [Ecke:pl] devono racchiudere un quadrilatero."),
    "Das Suchraster {r.name} hat {n} Ecken – ein Raster ist ein Viereck.":
        "La griglia di ricerca {r.name} ha {n} [Ecke:pl] – una griglia è un quadrilatero.",
    (
        "Das freie Wasser sinkt bis dorthin, das Wasser im Boden folgt nicht so rasch. Der "
        "Porenwasserdruck gilt darum vom Gelände an, wo dieses zwischen den beiden Spiegeln liegt;"
        " tiefer vom abgesenkten Spiegel, höher vom Spiegel vor der Absenkung (nach Vorgabe, nicht"
        " nachgeschlagen). Gerechnet ist nur der Zustand nach der Absenkung."):
        (
            "L’acqua libera scende fin lì, l’acqua nel terreno non segue così rapidamente. La "
            "pressione interstiziale vale quindi dalla superficie del terreno, dove questa si "
            "trova tra i due livelli; più in basso dal livello abbassato, più in alto dal livello "
            "prima dell’abbassamento (per impostazione, non verificato [Norm:nel]). È calcolato "
            "solo lo stato dopo l’abbassamento."),
    (
        "Den Korrekturfaktor f_0 nach Bild 9.1.16 des Buchs, der abschätzt, was das vereinfachte "
        "Verfahren an Kräften zwischen den Lamellen weglässt, setzt das Werkzeug nicht ein – nach "
        "Vorgabe, nicht nachgeschlagen: er hebt F um einige Prozent, ohne ihn liegt F auf der "
        "sicheren Seite."):
        (
            "Lo strumento non applica il fattore di correzione f_0 secondo la fig. 9.1.16 del "
            "libro, che stima le forze tra [Lamelle:i] trascurate [Verfahren:dal] semplificato – "
            "per impostazione, non verificato [Norm:nel]: esso aumenta F di qualche percento; "
            "senza di esso F è a favore di sicurezza."),
    (
        "Den lotrechten Anteil lässt das Werkzeug weg, wie es SIA 267:2013, 7.5.2.1 in der Regel "
        "erlaubt. Der Widerstand zählt wie ohne Erdbeben, mit denselben Partialfaktoren und "
        "demselben γ_R (7.5.3.1)."):
        (
            "Lo strumento trascura la componente verticale, come la SIA 267:2013, 7.5.2.1 di "
            "regola consente. La [Widerstand:sg] conta come senza [Erdbeben:sg], con gli stessi "
            "[Partialfaktor:pl] e lo stesso γ_R (7.5.3.1)."),
    "Der Anker {a.name} hat keine Länge – er braucht einen Kopf und ein Ende.":
        "[Anker:Il] {a.name} non ha lunghezza – gli servono una testa e un’estremità.",
    "Der Anker {a.name} hält nichts: {h.grund}.":
        "[Anker:Il] {a.name} non trattiene nulla: {h.grund}.",
    (
        "Der Anker {a.name}: R_d = min(γ_A · P_0; R_k / γ_M) = min({gamma_P:.1f}; "
        "{R_durch_gamma:.1f}) = {a.R_d:.1f} kN, je Meter R_d / s = {a.je_meter:.1f} kN/m. Die "
        "Gleitfläche kreuzt ihn c = {h.c:.2f} m hinter dem Kopf, {wo}, T = {h.T:.1f} kN/m. Er hält"
        " ΔR_d = {delta_R} kN/m, {wie}."):
        (
            "[Anker:Il] {a.name}: R_d = min(γ_A · P_0; R_k / γ_M) = min({gamma_P:.1f}; "
            "{R_durch_gamma:.1f}) = {a.R_d:.1f} kN, per metro R_d / s = {a.je_meter:.1f} kN/m. "
            "[Gleitfläche:Il] lo attraversa a c = {h.c:.2f} m dietro la testa, {wo}, T = {h.T:.1f}"
            " kN/m. Esso trattiene ΔR_d = {delta_R} kN/m, {wie}."),
    "Der Geländebruch braucht mindestens einen Gleitkreis, ein Gleitpolygon oder ein Raster.":
        (
            "La stabilità globale richiede almeno un cerchio di [Gleiten:sg], un poligono di "
            "[Gleiten:sg] o una griglia."),
    "Der Gleitkreis {self.kreis.name}": "Il cerchio di [Gleiten:sg] {self.kreis.name}",
    "Der Gleitkörper reicht von x = {ein} bis {aus} m und rutscht nach links; {n} Lamellen.":
        (
            "[Gleitkörper:Il] si estende da x = {ein} a {aus} m e scivola verso sinistra; {n} "
            "[Lamelle:pl]."),
    "Der Gleitkörper reicht von x = {ein} bis {aus} m und rutscht nach rechts; {n} Lamellen.":
        (
            "[Gleitkörper:Il] si estende da x = {ein} a {aus} m e scivola verso destra; {n} "
            "[Lamelle:pl]."),
    "Der Grundwasserspiegel liegt nicht über der Gleitfläche: z_1 = t = {t} m, z_2 = 0.":
        "[Grundwasserspiegel:Il] non si trova sopra [Gleitfläche:il]: z_1 = t = {t} m, z_2 = 0.",
    "Der Grundwasserspiegel {w.name}": "[Grundwasserspiegel:Il] {w.name}",
    "Der Polygonzug geht durch {punkte}, x und y in m.":
        "La poligonale passa per {punkte}, x e y in m.",
    (
        "Der Verankerungskörper des Ankers {a.name} ist mit l_v = {a.l_v:.2f} m länger als der "
        "Anker mit {a.laenge:.2f} m – l_v kürzer wählen oder den Anker länger zeichnen."):
        (
            "Il bulbo d’[Verankerung:sg] [Anker:del] {a.name}, con l_v = {a.l_v:.2f} m, è più "
            "lungo [Anker:del] con {a.laenge:.2f} m – scegliere l_v più corto o disegnare "
            "[Anker:il] più lungo."),
    "Die Absenkung {w.name}": "L’abbassamento {w.name}",
    "Die Böschung rechnet nicht: {erste.text}": "La [Böschung:sg] non si calcola: {erste.text}",
    (
        "Die Last {l.name} hat keine Breite: sie liegt lotrecht auf dem Gelände zwischen den x "
        "ihrer Enden – die Enden nebeneinander zeichnen, nicht übereinander."):
        (
            "[Last:Il] {l.name} non ha larghezza: agisce in verticale sul terreno tra le x delle "
            "sue estremità – disegnare le estremità una accanto all’altra, non una sopra l’altra."),
    "Die Schicht {s.name}": "Lo strato {s.name}",
    (
        "Die Suche verschob dann mit einem Simplex wie beim Kreis beide Enden längs des Geländes "
        "und die Punkte dazwischen lotrecht, solange der Zug nach unten gewölbt blieb – nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "La ricerca ha poi spostato, con un simplesso come per il cerchio, entrambe le "
            "estremità lungo il terreno e i punti intermedi in verticale, finché la poligonale "
            "restava convessa verso il basso – per impostazione, non verificato [Norm:nel]."),
    (
        "Ein Gleitkörper auf einem Kreis dreht sich um dessen Mittelpunkt; einer auf einem "
        "Polygonzug gleitet, ohne zu drehen, und nach Janbu zählen dort die waagrechten Kräfte. "
        "Jeder hält, solange die Kräfte, die ihn treiben, nicht grösser sind als der "
        "Scherwiderstand längs der Gleitfläche. F sagt, durch wie viel sich die Festigkeit noch "
        "teilen liesse, bis er rutscht; mit den Bemessungswerten der Festigkeit ist R_d = F · E_d "
        "/ γ_R, der Erfüllungsgrad also F / γ_R."):
        (
            "[Gleitkörper:Un] su un cerchio ruota attorno al suo centro; una su una poligonale "
            "scivola senza ruotare, e secondo Janbu contano lì le forze orizzontali. Ciascuna "
            "regge finché le forze che la spingono non sono maggiori della [Widerstand:sg] a "
            "[Schub:sg] lungo [Gleitfläche:il]. F dice per quanto si potrebbe ancora dividere la "
            "[Widerstand:sg] prima che scivoli; con [Bemessungswert:i] della [Widerstand:sg], R_d "
            "= F · E_d / γ_R, e [Erfüllungsgrad:il] è quindi F / γ_R."),
    "Eine Lamelle der unendlich langen Böschung": "[Lamelle:Un] [Böschung:del] infinita",
    "Eine Lamelle, Δx = {dx} m breit, ihre Sohle Δl = Δx / cos α = {dl} m lang.":
        "[Lamelle:Un], largo Δx = {dx} m, la sua base Δl = Δx / cos α = {dl} m lunga.",
    "Einwirkung gegen Widerstand": "[Einwirkung:Sg] rispetto alla [Widerstand:sg]",
    "Erdbeschleunigung, wie beim Eigengewicht":
        "Accelerazione di gravità, come per [Eigengewicht:il]",
    "Erdwiderstand vor einer Wand unter der Gleitfläche, je Meter":
        "[Erdwiderstand:Sg] davanti a [Wand:un] sotto [Gleitfläche:il], per metro",
    "Es zählt der ungünstigere, {lastfall}; für ihn gelten die Zahlen hier.":
        "Conta il più sfavorevole, {lastfall}; per esso valgono i valori qui riportati.",
    "Gleitkreise von Hand": "Cerchi di [Gleiten:sg] inseriti a mano",
    "Gleitpolygone von Hand": "Poligoni di [Gleiten:sg] inseriti a mano",
    "Hebelarm um den Mittelpunkt a = {a} m": "[Hebelarm:Sg] rispetto al centro a = {a} m",
    (
        "Im Erdbeben rechnet jeder Gleitkörper zusätzlich so: jede Lamelle trägt waagrecht A, in "
        "der Richtung, in die er rutscht – k_h · G im Schwerpunkt ihres Bodens, k_h · V_A am "
        "Gelände, V_A die Lasten auf ihr ohne das Wasser über dem Gelände. Beim Kreis zählt ihr "
        "Moment um den Mittelpunkt, A · a_A / R. Bishop und Janbu halten jede Lamelle lotrecht im "
        "Gleichgewicht, dort treibt A nur; nach Fellenius zählt A auch quer zur Gleitfläche."):
        (
            "Con [Erdbeben:sg], ogni [Gleitkörper:sg] è calcolata inoltre così: ogni [Lamelle:sg] "
            "porta A orizzontalmente, nella direzione in cui essa scivola – k_h · G "
            "[Schwerpunkt:nel] del suo terreno, k_h · V_A alla superficie del terreno, V_A essendo"
            " [Last:i] su di esso senza l’acqua sopra la superficie del terreno. Per il cerchio "
            "conta il suo [Moment:sg] rispetto al centro, A · a_A / R. Bishop e Janbu mantengono "
            "ogni [Lamelle:sg] in [Gleichgewicht:sg] verticale, dove A spinge soltanto; secondo "
            "Fellenius A conta anche trasversalmente alla [Gleitfläche:sg]."),
    (
        "Im Erdbeben trägt die Lamelle waagrecht A, hangabwärts: ihr Gewicht mal k_h. Längs der "
        "Gleitfläche treibt A mit A · cos α, quer mindert es den Druck auf sie um A · sin α. Weil "
        "sich die Kräfte zwischen den Lamellen aufheben, gilt das genau."):
        (
            "Con [Erdbeben:sg], [Lamelle:il] porta A orizzontalmente, verso valle: il suo peso per"
            " k_h. Lungo [Gleitfläche:il] A spinge con A · cos α; trasversalmente riduce la "
            "pressione su di essa di A · sin α. Poiché le forze tra [Lamelle:i] si annullano, ciò "
            "vale esattamente."),
    (
        "Im Erdbeben trägt die Lamelle waagrecht die Ersatzkraft A = k_h · G_k, hangabwärts: ihr "
        "Boden, unter dem Grundwasser gesättigt."):
        (
            "Con [Erdbeben:sg], [Lamelle:il] porta orizzontalmente la [Ersatzkraft:sg] A = k_h · "
            "G_k, verso valle: il suo terreno, saturo sotto [Grundwasser:il]."),
    (
        "Im Erdbeben trägt jede Lamelle waagrecht die Ersatzkraft A = k_h · G_k, in der Richtung, "
        "in die der Gleitkörper rutscht: ihr Boden, unter dem Grundwasser gesättigt, und die "
        "Lasten auf ihr, die veränderlichen ψ_2-fach; das Wasser über dem Gelände schwingt nicht "
        "mit (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "Con [Erdbeben:sg], ogni [Lamelle:sg] porta orizzontalmente la [Ersatzkraft:sg] A = "
            "k_h · G_k, nella direzione in cui scivola [Gleitkörper:il]: il suo terreno, saturo "
            "sotto [Grundwasser:il], e [Last:i] su di esso, quelli variabili moltiplicati per ψ_2;"
            " l’acqua sopra la superficie del terreno non oscilla con esso (per impostazione, non "
            "verificato [Norm:nel])."),
    (
        "Im Raster am ungünstigsten: Mittelpunkt bei x = {x} m, y = {y} m, Radius R = {r:.2f} m, F"
        " = {F}."):
        (
            "Il più sfavorevole della griglia: centro in x = {x} m, y = {y} m, raggio R = {r:.2f} "
            "m, F = {F}."),
    (
        "Im Suchraster {name} liegt der ungünstigste Kreis am Rand: {wo}. Ausserhalb kann ein "
        "ungünstigerer liegen – das Raster verschieben oder grösser wählen."):
        (
            "Nella griglia di ricerca {name} il cerchio più sfavorevole si trova sul [Rand:sg]: "
            "{wo}. All’esterno potrebbe trovarsene uno più sfavorevole – spostare la griglia o "
            "ingrandirla."),
    "Im Suchraster {name} zählt keiner der {anzahl} Kreise: {gruende}.":
        "Nella griglia di ricerca {name} non conta nessuno dei {anzahl} cerchi: {gruende}.",
    "Janbu beginnt mit n_α = 1, F = {s.schritte[0]:.4f},":
        "Janbu inizia con n_α = 1, F = {s.schritte[0]:.4f},",
    (
        "Je Meter Böschung zählt R_d / s, s der Abstand der Anker. Kreuzt die Gleitfläche den "
        "Verankerungskörper, zählt die Kraft linear weniger, bis null an seinem Ende "
        "({REFERENZ_VERANKERUNG}). Ein Anker hält, was seine Kraft T am Kopf vom Treiben abzieht: "
        "beim Kreis ihr Moment um den Mittelpunkt durch R, nach Janbu ihre waagrechte Kraft und "
        "ihre lotrechte mal tan α. Die Reibung, die sie quer zur Gleitfläche weckt, zählt nicht – "
        "nach Vorgabe, nicht nachgeschlagen, auf der sicheren Seite."):
        (
            "Per metro di [Böschung:sg] conta R_d / s, s essendo l’interasse [Anker:dei]. Se "
            "[Gleitfläche:il] attraversa il bulbo d’[Verankerung:sg], la forza conta linearmente "
            "meno, fino a zero alla sua estremità ({REFERENZ_VERANKERUNG}). [Anker:Un] trattiene "
            "ciò che la sua forza T in testa sottrae alla spinta: per il cerchio il suo "
            "[Moment:sg] rispetto al centro diviso per R, secondo Janbu la sua forza orizzontale e"
            " quella verticale per tan α. L’attrito che essa mobilita trasversalmente alla "
            "[Gleitfläche:sg] non conta – per impostazione, non verificato [Norm:nel], a favore di"
            " sicurezza."),
    (
        "Jeder Gleitkörper, der mit der Hälfte seiner Fläche oder mehr in dem eines "
        "ausgeschlossenen Kreises liegt, fällt aus der Suche."):
        (
            "Ogni [Gleitkörper:sg] che si trova con metà della sua superficie o più in quella di "
            "un cerchio escluso viene esclusa dalla ricerca."),
    "Kreise nach {kreise}, Polygone nach {janbu}":
        "Cerchi secondo {kreise}, poligoni secondo {janbu}",
    "Lamellen von {name}, {s.verfahren.beschriftung}":
        "[Lamelle:Pl] di {name}, {s.verfahren.beschriftung}",
    "Lasten auf dem Gelände": "[Last:Pl] sulla superficie del terreno",
    "Mittelpunkt bei x = {x} m, y = {y} m, Radius R = {r:.2f} m.":
        "Centro in x = {x} m, y = {y} m, raggio R = {r:.2f} m.",
    (
        "Noch keine Schicht – ihre Oberkante mit dem Werkzeug «Schicht» zeichnen, von einem Rand "
        "des Schnitts zum anderen."):
        (
            "Ancora nessuno strato – disegnarne il limite superiore con lo strumento «Strato», da "
            "un [Rand:sg] [Schnitt:del] all’altro."),
    "Ohne Grundwasser.": "Senza [Grundwasser:sg].",
    "Ohne Kreis aus dem Suchraster {raster.name} sucht es kein Gleitpolygon.":
        (
            "Senza un cerchio dalla griglia di ricerca {raster.name} non cerca alcun poligono di "
            "[Gleiten:sg]."),
    "Ohne Suche: es gilt der ungünstigste Kreis des Rasters.":
        "Senza ricerca: vale il cerchio più sfavorevole della griglia.",
    "Ohne Wasser: z_1 = t = {t} m, z_2 = 0.": "Senza acqua: z_1 = t = {t} m, z_2 = 0.",
    "Rasch abgesenkt auf {spiegel}: {ABSENKUNG}":
        "Abbassato rapidamente fino a {spiegel}: {ABSENKUNG}",
    "Scherwiderstand der Lamelle": "[Widerstand:Sg] a [Schub:sg] [Lamelle:del]",
    "Scherwiderstand der Lamellen": "[Widerstand:Sg] a [Schub:sg] [Lamelle:dei]",
    "Scherwiderstand längs der Gleitfläche, R aus der Tabelle durch γ_R":
        "[Widerstand:Sg] a [Schub:sg] lungo [Gleitfläche:il], R dalla tabella diviso per γ_R",
    "Scherwiderstand längs der Gleitfläche, Summe der Spalte R_i durch γ_R":
        (
            "[Widerstand:Sg] a [Schub:sg] lungo [Gleitfläche:il], somma della colonna R_i divisa "
            "per γ_R"),
    "Schwedische Methode nach Fellenius": "[Verfahren:Sg] svedese secondo Fellenius",
    "Sicherheit der unendlich langen Böschung": "Sicurezza [Böschung:del] infinita",
    "Sie rechnete {n} Kreise und fand F = {F}.":
        "Ha calcolato {n} {n:cerchio|cerchi} e trovato F = {F}.",
    "Sie rechnete {n} Polygonzüge und fand F = {F}.":
        "Ha calcolato {n} {n:poligonale|poligonali} e trovato F = {F}.",
    "Treibende Kräfte, waagrecht, Summe der Spalte (G + V) · tan α":
        "Forze motrici, orizzontali, somma della colonna (G + V) · tan α",
    "Treibende Scherkräfte, Summe der Spalte (G + V) · sin α":
        "Forze di [Schub:sg] motrici, somma della colonna (G + V) · sin α",
    (
        "Unter der Gleitfläche wirkt eine Wand wie ein Dübel, frei drehbar an ihr: S_d ist ihr "
        "leichtester Bruch – sie dreht sich als Ganzes, knickt in einem Gelenk, wo das Moment M_Rd"
        " erreicht, oder verschiebt sich. e_p und e_a nach Rankine, ohne Wandreibung, mit γ_M = "
        "{GAMMA_M:.1f} und η = {ETA:.1f}, aus dem Boden auf der Seite, auf die der Gleitkörper "
        "rutscht; die Tiefen zählen lotrecht ab dem Gelände dort – nach Vorgabe, nicht "
        "nachgeschlagen. Mit langem Fuss und gleichförmigem p_d ist S_d = √(2 · p_d · M_Rd), wie "
        "im Buch. Von Hand eingegeben ist ΔR_d = R_d."):
        (
            "Sotto [Gleitfläche:il], [Wand:un] agisce come uno spinotto, libera di ruotare in "
            "corrispondenza di essa: S_d è la sua [Bruch:sg] più facile – ruota come un tutto, si "
            "piega in [Gelenk:un] dove [Moment:il] raggiunge M_Rd, oppure si sposta. e_p ed e_a "
            "secondo Rankine, senza attrito d’interfaccia, con γ_M = {GAMMA_M:.1f} e η = "
            "{ETA:.1f}, dal terreno sul lato verso cui scivola [Gleitkörper:il]; le profondità "
            "valgono in verticale dalla superficie del terreno in quel punto – per impostazione, "
            "non verificato [Norm:nel]. Con un piede lungo e p_d uniforme, S_d = √(2 · p_d · "
            "M_Rd), come nel libro. Inserito a mano, ΔR_d = R_d."),
    (
        "V ist alles, was auf einer Lamelle lastet: das Wasser über dem Gelände, die ständigen "
        "Lasten 1.0-fach und die veränderlichen γ_Q-fach, im Erdbeben ψ_2-fach. Ist ein "
        "Gleitkörper ohne die veränderlichen ungünstiger, zählt dieser Lastfall – alle zusammen "
        "oder keine, nach Vorgabe, nicht nachgeschlagen."):
        (
            "V è tutto ciò che grava su [Lamelle:un]: l’acqua sopra la superficie del terreno, "
            "[Last:i] permanenti con il fattore 1.0 e quelli variabili con il fattore γ_Q, con "
            "[Erdbeben:sg] con il fattore ψ_2. Se [Gleitkörper:un] è più sfavorevole senza quelli "
            "variabili, conta questo [Lastfall:sg] – tutti insieme o nessuno, per impostazione, "
            "non verificato [Norm:nel]."),
    (
        "V ist alles, was auf einer Lamelle lastet: das Wasser über dem Gelände, die ständigen "
        "Lasten 1.0-fach und die veränderlichen γ_Q-fach. Ist ein Gleitkörper ohne die "
        "veränderlichen ungünstiger, zählt dieser Lastfall – alle zusammen oder keine, nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "V è tutto ciò che grava su [Lamelle:un]: l’acqua sopra la superficie del terreno, "
            "[Last:i] permanenti con il fattore 1.0 e quelli variabili con il fattore γ_Q. Se "
            "[Gleitkörper:un] è più sfavorevole senza quelli variabili, conta questo [Lastfall:sg]"
            " – tutti insieme o nessuno, per impostazione, non verificato [Norm:nel]."),
    (
        "Vereinfacht nach Janbu: der Körper gleitet, ohne zu drehen, die Lamellen stützen einander"
        " waagrecht – für Gleitpolygone"):
        (
            "Janbu semplificato: il corpo scivola senza ruotare, [Lamelle:i] si sostengono a "
            "vicenda orizzontalmente – per i poligoni di [Gleiten:sg]"),
    "Vereinfachtes Verfahren nach Bishop": "[Verfahren:Sg] semplificato secondo Bishop",
    "Vereinfachtes Verfahren nach Janbu": "[Verfahren:Sg] semplificato secondo Janbu",
    "Verhaltensbeiwert, wie gewählt": "[Verhaltensbeiwert:Sg], come scelto",
    (
        "Vom Kreis aus, den das Suchraster {raster.name} fand, fand die Suche kein Gleitpolygon, "
        "das zählt."):
        (
            "A partire dal cerchio trovato dalla griglia di ricerca {raster.name}, la ricerca non "
            "ha trovato alcun poligono di [Gleiten:sg] che conti."),
    (
        "Vom Kreis aus, den das Suchraster {s.raster.name} fand – nach {v.verfahren.beschriftung} "
        "F = {F} –, beginnt ein Polygonzug durch seine Enden im Gelände und {ECKEN} Punkte auf "
        "seinem Bogen, gleich weit auseinander: {start}."):
        (
            "A partire dal cerchio trovato dalla griglia di ricerca {s.raster.name} – secondo "
            "{v.verfahren.beschriftung} F = {F} –, inizia una poligonale passante per le sue "
            "estremità sulla superficie del terreno e per {ECKEN} punti sul suo arco, "
            "equidistanti: {start}."),
    "Waagrechte Ersatzkraft einer Lamelle im Erdbeben":
        "[Ersatzkraft:Sg] orizzontale di [Lamelle:un] con [Erdbeben:sg]",
    "Was Wände und Anker halten": "Ciò che trattengono [Wand:pl] e [Anker:pl]",
    "Was Wände und Anker halten, Summe ihrer ΔR_d":
        "Ciò che trattengono [Wand:pl] e [Anker:pl], somma dei loro ΔR_d",
    "Was den Gleitkörper längs der Gleitfläche treibt":
        "Ciò che spinge [Gleitkörper:il] lungo [Gleitfläche:il]",
    "Was den Gleitkörper waagrecht treibt, nach Janbu":
        "Ciò che spinge [Gleitkörper:il] orizzontalmente, secondo Janbu",
    "Was die Lamelle längs der Gleitfläche treibt, T aus der Tabelle":
        "Ciò che spinge [Lamelle:il] lungo [Gleitfläche:il], T dalla tabella",
    "Was ein Anker hält, wenn das Tragwerk versagt, ehe er ganz gedehnt ist":
        (
            "Ciò che trattiene [Anker:un] se [Tragwerk:il] cede prima che esso sia completamente "
            "allungato"),
    "Was eine Wand hält: der kleinere Widerstand von Boden und Wand":
        "Ciò che trattiene [Wand:un]: la minore [Widerstand:sg] tra terreno e [Wand:sg]",
    "Wände und Anker wie im Nachweis": "[Wand:Pl] e [Anker:pl] come [Nachweis:nel]",
    "auf y = {y} m": "a y = {y} m",
    (
        "c und tan φ sind die Bemessungswerte der Schicht an der Sohle der Lamelle: drainiert c'_k"
        " / γ_c und tan φ'_k / γ_φ, undrainiert s_u,k / γ_cu und φ = 0, dort ohne "
        "Porenwasserdruck. Ohne Wand und Anker ist ΔR_d = 0."):
        (
            "c e tan φ sono [Bemessungswert:i] dello strato alla base [Lamelle:del]: drenato c'_k "
            "/ γ_c e tan φ'_k / γ_φ, non drenato s_u,k / γ_cu e φ = 0, lì senza pressione "
            "interstiziale. Senza [Wand:sg] e [Anker:sg], ΔR_d = 0."),
    "den Lamellen {nummern}": "[Lamelle:i] {nummern}",
    "denn er liegt in einem ausgeschlossenen Gleitkörper":
        "perché si trova in una [Gleitkörper:sg] esclusa",
    "denn er reicht nicht t_min = {t_min:.2f} m tief":
        "perché non raggiunge la profondità t_min = {t_min:.2f} m",
    "denn er schneidet keinen Gleitkörper aus": "perché non taglia [Gleitkörper:nessun]",
    "die Gleitfläche kreuzt sie nicht": "[Gleitfläche:il] non la attraversa",
    "die Linie beginnt erst bei x = {ort_linie_x0} m":
        "la linea inizia solo a x = {ort_linie_x0} m",
    "die Linie endet schon bei x = {ort_linie_x1} m": "la linea termina già a x = {ort_linie_x1} m",
    "die Linie reicht nur von x = {ort_linie_x0} bis {ort_linie_x1} m":
        "la linea va solo da x = {ort_linie_x0} a {ort_linie_x1} m",
    "dreht sich unter der Gleitfläche als Ganzes, um einen Punkt {lage} m unter ihr":
        "ruota come un tutto sotto [Gleitfläche:il], attorno a un punto {lage} m sotto di essa",
    (
        "endet unter dem Gelände – der Gleitkörper wäre offen: seine Enden müssen auf oder über "
        "dem Gelände liegen"):
        (
            "termina sotto la superficie del terreno – [Gleitkörper:il] sarebbe aperta: le sue "
            "estremità devono trovarsi sulla superficie del terreno o sopra"),
    "er liegt ganz im Gleitkörper": "si trova interamente [Gleitkörper:nel]",
    "er zählt nicht, {suche.grund_start}": "non conta, {suche.grund_start}",
    "gegen die Richtung der Bewegung": "in senso contrario al movimento",
    "gesucht": "cercato",
    "hat keinen Punkt – ein Polygonzug braucht zwei":
        "non ha alcun punto – una poligonale ne richiede due",
    "hat nur einen Punkt – ein Polygonzug braucht zwei":
        "ha un solo punto – una poligonale ne richiede due",
    "hat unter der Gleitfläche keinen Boden vor sich":
        "non ha terreno davanti a sé sotto [Gleitfläche:il]",
    "ihr Moment um den Mittelpunkt durch R": "il suo [Moment:sg] rispetto al centro diviso per R",
    "ihre Kraft waagrecht und lotrecht mal tan α":
        "la sua forza orizzontale e quella verticale per tan α",
    "im Erdbeben, die Lasten wie im Nachweis": "con [Erdbeben:sg], [Last:i] come [Nachweis:nel]",
    "im Verankerungskörper: es zählt der Anteil (L − c) / l_v = {h.anteil:.2f}":
        "nel bulbo d’[Verankerung:sg]: conta la quota (L − c) / l_v = {h.anteil:.2f}",
    "in die Richtung der Bewegung": "nel senso del movimento",
    "in einem Riss": "in [Riss:un]",
    "knickt in einem Gelenk {lage} m unter der Gleitfläche":
        "si piega in [Gelenk:un] {lage} m sotto [Gleitfläche:il]",
    "nach Janbu F = {F}": "secondo Janbu F = {F}",
    "reicht über den Rand des Schnitts hinaus": "si estende oltre [Rand:il] [Schnitt:del]",
    "schneidet das Gelände an mehr als zwei Stellen – der Gleitkörper zerfiele in Teile":
        (
            "interseca la superficie del terreno in più di due punti – [Gleitkörper:il] si "
            "dividerebbe in parti"),
    "schneidet das Gelände nicht": "non interseca la superficie del terreno",
    "sein Kopf liegt nicht am Gleitkörper": "la sua testa non si trova [Gleitkörper:sul]",
    "sein Mittelpunkt auf einer Seite des Rasters": "il suo centro su un lato della griglia",
    "sein Radius der grösste": "il suo raggio il massimo",
    "sein Radius der kleinste": "il suo raggio il minimo",
    (
        "tritt höher als sein Mittelpunkt aus dem Gelände – der Mittelpunkt muss höher liegen oder"
        " der Radius kleiner sein"):
        (
            "esce dalla superficie del terreno più in alto del suo centro – il centro deve "
            "trovarsi più in alto o il raggio essere minore"),
    "verschiebt sich als Ganzes": "si sposta come un tutto",
    "vor dem Verankerungskörper: es zählt die ganze Kraft":
        "davanti al bulbo d’[Verankerung:sg]: conta tutta la forza",
    (
        "z_1 ist der Teil der Lamelle über dem Grundwasserspiegel, z_2 der darunter, zusammen die "
        "Tiefe t der Gleitfläche; ohne Wasser ist z_2 = 0. Das Wasser strömt parallel zum Hang und"
        " drückt mit U auf die Sohle. c und tan φ sind die Bemessungswerte des Bodens: drainiert "
        "c'_k / γ_c und tan φ'_k / γ_φ, undrainiert s_u,k / γ_cu und φ = 0, dort ohne U: totale "
        "Spannungen. Wände und Anker hat der Hang keine: ΔR_d = 0."):
        (
            "z_1 è la parte [Lamelle:del] sopra [Grundwasserspiegel:il], z_2 quella sotto, insieme"
            " la profondità t [Gleitfläche:del]; senza acqua z_2 = 0. L’acqua scorre parallela al "
            "versante e preme con U sulla base. c e tan φ sono [Bemessungswert:i] del terreno: "
            "drenato c'_k / γ_c e tan φ'_k / γ_φ, non drenato s_u,k / γ_cu e φ = 0, lì senza U: "
            "[Spannung:pl] totali. Il versante non ha [Wand:pl] né [Anker:pl]: ΔR_d = 0."),
    "zwischen y = {von} und {bis} m": "tra y = {von} e {bis} m",
    (
        "{am_ende} steht Wasser {wo}, {hoehe} m hoch über der Gleitfläche, und drückt waagrecht "
        "mit H = {w.H:.1f} kN/m, angreifend auf y = {y} m, {wie}."):
        (
            "{am_ende} c’è acqua {wo}, alta {hoehe} m sopra [Gleitfläche:il], che spinge "
            "orizzontalmente con H = {w.H:.1f} kN/m, applicata a y = {y} m, {wie}."),
    "{beginn} und setzt ein, bis sich F um weniger als 0.0001 ändert: {folge}.":
        "{beginn} e sostituisce finché F varia di meno di 0.0001: {folge}.",
    "{d.tiefe:.2f} m unter dem Gelände vor ihr":
        "{d.tiefe:.2f} m sotto la superficie del terreno davanti a essa",
    "{hoehe:.2f} m über dem Gelände vor ihr":
        "{hoehe:.2f} m sopra la superficie del terreno davanti a essa",
    (
        "{kreuzt}, {tief}. Als Dübel bricht sie am leichtesten so: sie {d.art}, S_d = "
        "{d.bruch.H:.1f} kN/m. Mit V_Rd = {w.V_Rd:.1f} kN/m hält sie ΔR_d = min(S_d; V_Rd) = "
        "{h.delta_R:.1f} kN/m."):
        (
            "{kreuzt}, {tief}. Come spinotto si rompe più facilmente così: {d.art}, S_d = "
            "{d.bruch.H:.1f} kN/m. Con V_Rd = {w.V_Rd:.1f} kN/m trattiene ΔR_d = min(S_d; V_Rd) = "
            "{h.delta_R:.1f} kN/m."),
    "{kreuzt}, {tief}. Sie {OHNE_BODEN}: ΔR_d = 0.":
        "{kreuzt}, {tief}. Essa {OHNE_BODEN}: ΔR_d = 0.",
    "{kreuzt}. Ihr Widerstand ist von Hand eingegeben: ΔR_d = R_d = {w.R_d:.1f} kN/m.":
        "{kreuzt}. La sua [Widerstand:sg] è inserita a mano: ΔR_d = R_d = {w.R_d:.1f} kN/m.",
    "{n} liegen zur Hälfte oder mehr in einem ausgeschlossenen":
        "{n} si {n:trova|trovano} per metà o più in uno escluso",
    "{n} reichen weniger tief als t_min = {t_min:.2f} m":
        "{n} {n:arriva|arrivano} meno in profondità di t_min = {t_min:.2f} m",
    "{n} schneiden keinen Gleitkörper": "{n} non {n:taglia|tagliano} [Gleitkörper:nessun]",
    "{titel} und der Spalte A": "{titel} e della colonna A",
    "{titel} und der Spalte A · a_A / R": "{titel} e della colonna A · a_A / R",
    "{titel}, dazu H des Wassers an den Enden, gegen die Bewegung negativ":
        "{titel}, più H dell’acqua alle estremità, negativo contro il movimento",
    "{titel}, dazu H · a / R des Wassers an den Enden":
        "{titel}, più H · a / R dell’acqua alle estremità",
    "{verfahren}, Festigkeit mit Bemessungswerten":
        "{verfahren}, [Widerstand:sg] con [Bemessungswert:pl]",
    "{verfahren}, Festigkeit mit Bemessungswerten, auch im Erdbeben":
        "{verfahren}, [Widerstand:sg] con [Bemessungswert:pl], anche con [Erdbeben:sg]",
    "{wer} {grund}.": "{wer} {grund}.",
    "Über dem Grundwasserspiegel z_1 = t_w = {z_1} m, darunter z_2 = t − t_w = {z_2} m.":
        "Sopra [Grundwasserspiegel:il] z_1 = t_w = {z_1} m, al di sotto z_2 = t − t_w = {z_2} m.",
    "über dem Gelände": "sopra la superficie del terreno",
    (
        "Der Boden über der Gleitfläche gleitet parallel zum Hang. Weil sich dieser ohne Ende "
        "gleich fortsetzt, drücken die Nachbarn von beiden Seiten gleich auf jede Lamelle, und "
        "ihre Kräfte heben sich auf: eine Lamelle genügt, und jedes Verfahren gäbe dasselbe. Sie "
        "hält, solange ihr Scherwiderstand längs der Gleitfläche nicht kleiner ist als die Kraft, "
        "die sie hangabwärts treibt. F sagt, durch wie viel sich die Festigkeit noch teilen "
        "liesse, bis sie rutscht; mit den Bemessungswerten der Festigkeit ist R_d = F · E_d / γ_R,"
        " der Erfüllungsgrad also F / γ_R."):
        (
            "Il terreno sopra [Gleitfläche:il] scivola parallelamente al versante. Poiché questo "
            "prosegue uguale senza fine, i vicini premono in egual misura da entrambi i lati su "
            "ogni [Lamelle:sg], e le loro forze si annullano: basta [Lamelle:un], e ogni "
            "[Verfahren:sg] darebbe lo stesso esito. Esso regge finché la sua [Widerstand:sg] a "
            "[Schub:sg] lungo [Gleitfläche:il] non è minore della forza che lo spinge verso valle."
            " F dice per quanto si potrebbe ancora dividere la [Widerstand:sg] prima che scivoli; "
            "con [Bemessungswert:i] della [Widerstand:sg], R_d = F · E_d / γ_R, e "
            "[Erfüllungsgrad:il] è quindi F / γ_R."),
    (
        "Eine Böschung im Schnitt, eben gerechnet: je Meter quer zum Schnitt. Jede Schicht ist "
        "durch die Linie ihrer Oberkante gezeichnet und reicht bis zur nächsten Linie darunter, "
        "die unterste ohne Ende; die oberste Linie ist das Gelände."):
        (
            "[Böschung:Un] in [Schnitt:sg], calcolata in due dimensioni: per metro trasversalmente"
            " alla [Schnitt:sg]. Ogni strato è disegnato con la linea del suo limite superiore e "
            "si estende fino alla linea successiva sottostante, il più basso senza fine; la linea "
            "più alta è la superficie del terreno."),
    (
        "Eine unendlich lange Böschung: ein Hang, der sich nach beiden Seiten ohne Ende gleich "
        "fortsetzt, eben gerechnet je Meter quer zum Schnitt. Die Gleitfläche liegt parallel zum "
        "Gelände; Tiefen gelten lotrecht. Lasten, Wände und Anker hat er keine, Wasser strömt nur "
        "parallel zum Hang – nach Vorgabe, nicht nachgeschlagen: wo es anders ist, zeichnet man "
        "die Böschung."):
        (
            "[Böschung:Un] infinita: un versante che prosegue uguale senza fine da entrambi i "
            "lati, calcolato in due dimensioni per metro trasversalmente alla [Schnitt:sg]. "
            "[Gleitfläche:Il] è parallela alla superficie del terreno; le profondità valgono in "
            "verticale. Non ha [Last:pl], [Wand:pl] né [Anker:pl], e l’acqua scorre solo "
            "parallelamente al versante – per impostazione, non verificato [Norm:nel]: dove è "
            "diverso, si disegna la [Böschung:sg]."),
    (
        "Von dort suchte ein Simplex nach Nelder und Mead weiter: vier Kreise, deren ungünstigster"
        " immer wieder durch einen besseren ersetzt wird, bis sie weniger als {fein:.0f} mm "
        "auseinander liegen; danach noch einmal vom besten aus, halb so weit – nach Vorgabe, nicht"
        " nachgeschlagen. So ändern sich Mittelpunkt und Radius gemeinsam."):
        (
            "Da lì un simplesso di Nelder e Mead ha proseguito la ricerca: quattro cerchi, il più "
            "sfavorevole dei quali viene sostituito ripetutamente da uno migliore, finché distano "
            "meno di {fein:.0f} mm l’uno dall’altro; poi di nuovo dal migliore, a metà distanza – "
            "per impostazione, non verificato [Norm:nel]. Così centro e raggio cambiano insieme."),
    "Zur Auskunft: mit charakteristischen Werten der Festigkeit F = {F} (im Erdbeben).":
        (
            "A titolo informativo: con [charakteristischer Wert:i] della [Widerstand:sg] F = {F} "
            "(con [Erdbeben:sg])."),
    "Zur Auskunft: mit charakteristischen Werten der Festigkeit F = {F} ({wie}){anderes}.":
        (
            "A titolo informativo: con [charakteristischer Wert:i] della [Widerstand:sg] F = {F} "
            "({wie}){anderes}."),
    "Zur Auskunft: mit charakteristischen Werten der Festigkeit F = {F}.":
        "A titolo informativo: con [charakteristischer Wert:i] della [Widerstand:sg] F = {F}.",
    (
        "Zur Auskunft: mit charakteristischen Werten der Festigkeit und der Lasten F = {F} "
        "({wie}){anderes}."):
        (
            "A titolo informativo: con [charakteristischer Wert:i] della [Widerstand:sg] e "
            "[Last:dei] F = {F} ({wie}){anderes}."),
    (
        "läuft bei x = {x} m zurück – senkrecht springen darf es, zurück laufen nicht: der "
        "Gleitkörper läge sonst doppelt über ihm"):
        (
            "torna indietro a x = {x} m – può saltare in verticale, ma non tornare indietro: "
            "altrimenti [Gleitkörper:il] lo coprirebbe doppiamente"),
    "hangparallel": "parallela al pendio",
    "ohne|wasser": "nessuna",
}
