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
    "Grundwasserspiegel {_spiegel_b_grundwasser}.":
        "[Grundwasserspiegel:Sg] {_spiegel_b_grundwasser}.",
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
        "{zahlwort_len_namen} Lastfälle – {liste}. Es zählt der {welcher}, {zaehlt}; für ihn "
        "gelten die Zahlen hier."):
        (
            "{zahlwort_len_namen} [Lastfall:pl] – {liste}. Conta il {welcher}, {zaehlt}; per esso "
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
}
