# Die Sätze aus web/js/boeschung*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Achsen": "[Achse:Pl]",
    "Auskeilen": "Chiusura a cuneo",
    "Ausschliessen": "Escludere",
    "Das Grundwasser: seine Raumlast γ_w gibt den Porenwasserdruck":
        "[Grundwasser:Il]: il suo [Raumlast:sg] γ_w dà la pressione interstiziale",
    "Das Wasser wählt man hier, sobald ein Grundwasserspiegel gezeichnet ist.":
        "L’acqua si sceglie qui non appena è disegnato [Grundwasserspiegel:un].",
    "Das Wasser wählt man hier, sobald es im Hang hangparallel strömt.":
        "L’acqua si sceglie qui non appena scorre parallela al versante.",
    "Ersatzkraft": "[Ersatzkraft:Sg]",
    "Farbfeld": "Campo di colori",
    "Gelände": "Terreno",
    (
        "Grenzzustand Typ 3 nach SIA 267, 5.2.1: was den Gleitkörper treibt, E_d, gegen den "
        "Widerstand längs seiner Gleitfläche, R_d"):
        (
            "Stato limite di tipo 3 secondo SIA 267, 5.2.1: ciò che spinge [Gleitkörper:il], E_d, "
            "contro [Widerstand:il] lungo la sua [Gleitfläche:sg], R_d"),
    "Im Schnitt gezeichnet – oder ein Hang, der sich ohne Ende gleich fortsetzt":
        "Disegnato in [Schnitt:sg] – o un versante che prosegue uguale senza fine",
    "Noch keine Schicht.": "Ancora nessuno strato.",
    "Ob die Böschung auch in der Bemessungssituation Erdbeben nachgewiesen wird":
        (
            "Se [Böschung:il] viene verificata anche nella situazione di [Bemessung:sg] "
            "[Erdbeben:sg]"),
    "Partialfaktoren": "[Partialfaktor:Pl]",
    "Polygon {wert}": "Poligono {wert}",
    "SIA 267, Tabelle 1: tan φ' durch γ_φ, c' durch γ_c, s_u durch γ_cu":
        "SIA 267, tabella 1: tan φ' diviso per γ_φ, c' per γ_c, s_u per γ_cu",
    "SIA 267, Tabelle 2: je nachdem, wie weit sich Böschung oder Wand verschieben dürfen":
        "SIA 267, tabella 2: a seconda di quanto possono spostarsi [Böschung:il] o [Wand:il]",
    "SIA 267, Tabelle 3: je nach Grösse des Bruchkörpers":
        "SIA 267, tabella 3: a seconda della grandezza del corpo di [Bruch:sg]",
    "Sprung": "Salto",
    "Standort": "Sito",
    "Wie die Sicherheit eines Gleitkreises gerechnet wird – ein Gleitpolygon rechnet nach Janbu":
        (
            "Come si calcola la sicurezza di un cerchio di [Gleiten:sg] – un poligono di "
            "[Gleiten:sg] si calcola secondo Janbu"),
    "Wie wichtig das Bauwerk nach einem Beben ist, das die Böschung trägt oder schützt":
        (
            "Quanto è importante dopo [Erdbeben:un] [Bauwerk:il] che [Böschung:il] sostiene o "
            "protegge"),
    "Wände und Anker": "[Wand:Pl] e [Anker:pl]",
    "Zeichnen im Fenster mit «Schicht».": "Disegnare nella finestra con «Strato».",
    "Zone, Baugrund und Bauwerksklasse wie im Erdbeben eines Gebäudes, nach SIA 261":
        (
            "Zona, [Baugrund:sg] e [Bauwerksklasse:sg] come [Erdbeben:nel] di [Gebäude:un], "
            "secondo SIA 261"),
    "ausgeschlossen": "escluso",
    "der Schnitt quer zum Hang: x nach rechts, y nach oben, in m":
        "[Schnitt:il] trasversale al versante: x verso destra, y verso l’alto, in m",
    (
        "der Spiegel nach einer raschen Absenkung, ebenso von Rand zu Rand und nirgends höher als "
        "das Grundwasser: das freie Wasser sinkt bis dorthin, im Boden folgt es nicht so rasch – "
        "der Porenwasserdruck gilt dort vom Gelände an, höchstens vom Grundwasserspiegel; "
        "gerechnet wird nur der Zustand danach"):
        (
            "il livello dopo un abbassamento rapido, anch’esso da [Rand:sg] a [Rand:sg] e in "
            "nessun punto più alto [Grundwasser:del]: l’acqua libera scende fin lì, nel terreno "
            "non segue così rapidamente – la pressione interstiziale vale lì dal terreno, al "
            "massimo [Grundwasserspiegel:dal]; si calcola solo lo stato successivo"),
    "der Spiegel, ebenso von Rand zu Rand": "il livello, anch’esso da [Rand:sg] a [Rand:sg]",
    (
        "die Linie ihrer Oberkante, Punkt um Punkt von einem Rand des Schnitts zum anderen – Enter"
        " beendet sie; die Schicht reicht von ihr hinunter bis zur nächsten Linie, die unterste "
        "ohne Ende"):
        (
            "la linea del suo limite superiore, punto per punto da [Rand:un] [Schnitt:del] "
            "all’altro – Invio la termina; lo strato si estende da essa fino alla linea "
            "successiva, il più basso senza fine"),
    "die oberste Linie an jeder Stelle": "la linea più alta in ogni punto",
    (
        "ein Klick setzt seinen Mittelpunkt, den Radius r gibt die Leiste; der Kreis zählt, wo er "
        "unter dem Gelände liegt – sein Gleitkörper ist der Boden zwischen ihm und dem Gelände"):
        (
            "un clic fissa il suo centro, la barra laterale dà il raggio r; il cerchio conta dove "
            "sta sotto il terreno – la sua [Gleitkörper:sg] è il suolo tra esso e il terreno"),
    (
        "ein Kreis, der ausschliesst, wird nicht nachgewiesen: jeder Gleitkörper, der zur Hälfte "
        "oder mehr in seinem liegt, fällt aus der Suche – so steht der nächste ungünstigste da; "
        "den gefundenen schliesst ein Knopf in der Leiste des Rasters aus"):
        (
            "un cerchio che esclude non viene verificato: ogni [Gleitkörper:sg] che giace per metà"
            " o più nella sua esce dalla ricerca – così compare la successiva più sfavorevole; un "
            "pulsante nella barra laterale della griglia esclude quella trovata"),
    (
        "ein Viereck aus zwei Ecken, darin n_x × n_y Mittelpunkte; je Mittelpunkt n_r Radien von "
        "r_min bis r_max – jeder Kreis wird gerechnet, ein Gleitkörper zählt ab der Tiefe t_min"):
        (
            "un rettangolo da due [Ecke:pl], al suo interno n_x × n_y centri; per centro n_r raggi"
            " da r_min a r_max – ogni cerchio viene calcolato, [Gleitkörper:un] conta dalla "
            "profondità t_min"),
    (
        "eine Gleitfläche Punkt um Punkt, etwa längs einer weichen Schicht – Enter beendet sie; "
        "beide Enden auf oder über dem Gelände, nach unten gewölbt muss sie nicht sein; gerechnet "
        "nach Janbu"):
        (
            "[Gleitfläche:un] punto per punto, ad esempio lungo uno strato tenero – Invio la "
            "termina; entrambe le estremità sopra o sul terreno, non deve essere convessa verso il"
            " basso; calcolata secondo Janbu"),
    (
        "eine Lamelle genügt, denn die Kräfte zwischen den Lamellen heben sich auf – ein Verfahren"
        " braucht es nicht: F ist ihr Scherwiderstand R durch das, was sie treibt, T"):
        (
            "basta [Lamelle:un], perché le forze tra [Lamelle:i] si annullano – non serve "
            "[Verfahren:nessun]: F è la sua [Widerstand:sg] [Schub:al] R divisa per ciò che lo "
            "spinge, T"),
    (
        "eine Schicht endet, wo ihre Linie auf die der nächsten trifft und mit ihr weiterläuft, "
        "durch dieselben Knoten – kreuzt sie diese, liegt sie dahinter über ihr"):
        (
            "uno strato termina dove la sua linea incontra quella del successivo e prosegue con "
            "essa, attraverso [Knoten:pl] comuni – se la attraversa, oltre quel punto sta sopra di"
            " essa"),
    (
        "eine Strecke von einem Ende zum anderen: sie liegt lotrecht auf dem Gelände zwischen den "
        "x ihrer Enden, gleichmässig je m² Grundriss – ständig zählt sie 1.0-fach wie das Gewicht "
        "des Bodens, veränderlich γ_Q-fach"):
        (
            "un segmento da un’estremità all’altra: agisce verticalmente sul terreno tra le x "
            "delle sue estremità, uniforme per m² di [Grundriss:sg] – permanente conta con il "
            "fattore 1.0 come il peso del suolo, variabile con il fattore γ_Q"),
    (
        "etwa ein Baugrubenabschluss, als Strecke von Knoten zu Knoten, ihr oberes Ende ist ihr "
        "Kopf; kreuzt eine Gleitfläche sie, hält ihr Teil darunter als Dübel – gerechnet aus dem "
        "Erdwiderstand vor ihr und M_Rd, höchstens V_Rd, oder von Hand mit R_d"):
        (
            "ad esempio una paratia di scavo, come segmento da [Knoten:sg] a [Knoten:sg], la sua "
            "estremità superiore è la sua testa; se [Gleitfläche:un] la attraversa, la sua parte "
            "sottostante trattiene come un tassello – calcolata [Erdwiderstand:dal] davanti ad "
            "essa e da M_Rd, al massimo V_Rd, o a mano con R_d"),
    (
        "für jedes Gleitpolygon: das Gleichgewicht der Kräfte waagrecht, die Lamellen stützen "
        "einander waagrecht wie bei Bishop; F folgt in Schritten aus sich selbst – ohne den "
        "Korrekturfaktor f_0, auf der sicheren Seite"):
        (
            "per ogni poligono di [Gleiten:sg]: [Gleichgewicht:il] orizzontale delle forze, "
            "[Lamelle:i] si sostengono orizzontalmente a vicenda come in Bishop; F risulta da sé "
            "per iterazioni – senza il fattore correttivo f_0, a favore di sicurezza"),
    (
        "gehen zwei Linien durch denselben Punkt, teilen sie ihn: wer ihn verschiebt, verschiebt "
        "beide"):
        "se due linee passano per lo stesso punto, lo condividono: chi lo sposta sposta entrambe",
    (
        "je Lamelle waagrecht A = k_h · G, in der Richtung, in die der Gleitkörper rutscht, mit "
        "k_h = γ_f · a_gd · S / (g · q_a · q_h) nach SIA 267, Gl. (23); den lotrechten Anteil "
        "lässt das Werkzeug weg"):
        (
            "per [Lamelle:sg] orizzontalmente A = k_h · G, nella direzione in cui scivola "
            "[Gleitkörper:il], con k_h = γ_f · a_gd · S / (g · q_a · q_h) secondo SIA 267, eq. "
            "(23); lo strumento trascura la componente verticale"),
    (
        "je Mittelpunkt das kleinste F seiner Radien, kräftig, wo es am kleinsten ist, dazu die "
        "Linien gleichen F"):
        "per centro il minimo F dei suoi raggi, intenso dove è minimo, con le linee di uguale F",
    (
        "je Schicht drainiert mit φ'_k und c'_k oder undrainiert mit s_u,k, dazu γ über und γ_g "
        "unter dem Grundwasser – in der Leiste neben der Zeichnung, wenn ihre Linie gewählt ist"):
        (
            "per strato drenato con φ'_k e c'_k o non drenato con s_u,k, inoltre γ sopra e γ_g "
            "sotto [Grundwasser:il] – nella barra laterale accanto [Zeichnung:al], quando la sua "
            "linea è selezionata"),
    (
        "jede Lamelle für sich, ohne Kräfte zwischen ihnen – F ohne Schritte, meist etwas kleiner;"
        " das Ergebnis des anderen Verfahrens steht zum Vergleich in der Herleitung"):
        (
            "ogni [Lamelle:sg] per sé, senza forze tra loro – F senza iterazioni, di solito un po’"
            " minore; [Ergebnis:il] dell’altro [Verfahren:sg] figura per confronto "
            "[Herleitung:nel]"),
    (
        "jeder Gleitkörper rechnet auch in der Bemessungssituation Erdbeben, mit denselben "
        "Partialfaktoren und demselben γ_R (SIA 267, 7.5.3.1) – das kleinste F aller Lastfälle "
        "zählt"):
        (
            "ogni [Gleitkörper:sg] viene calcolata anche nella situazione di [Bemessung:sg] "
            "[Erdbeben:sg], con gli stessi [Partialfaktor:pl] e lo stesso γ_R (SIA 267, 7.5.3.1) –"
            " conta il minimo F di tutti [Lastfall:i]"),
    (
        "nur mit Grundwasserspiegel, beim unendlich langen Hang nur mit hangparallelem Wasser: "
        "eine Flüssigkeit aus den Materialien, ihre Raumlast γ_w gibt den Porenwasserdruck"):
        (
            "solo con [Grundwasserspiegel:un], per il versante infinitamente lungo solo con acqua "
            "parallela al versante: [Flüssigkeit:un] tra [Material:i], il suo [Raumlast:sg] γ_w dà"
            " la pressione interstiziale"),
    "quer zum Hang, x nach rechts, y nach oben, m":
        "trasversale al versante, x verso destra, y verso l’alto, m",
    (
        "senkrecht springen darf eine Linie, etwa an einer Mauer; zurück laufen darf sie nicht – "
        "einen Überhang rechnet das Werkzeug nicht"):
        (
            "una linea può saltare verticalmente, ad esempio a un muro; non può tornare indietro –"
            " lo strumento non calcola uno strapiombo"),
    (
        "so zählen die veränderlichen Lasten im Erdbeben (SIA 260, Anhang A); wo es welche gibt, "
        "rechnet jeder Gleitkörper auch ohne sie"):
        (
            "così contano [Last:i] variabili in caso di [Erdbeben:sg] (SIA 260, allegato A); dove "
            "ce ne sono, ogni [Gleitkörper:sg] viene calcolata anche senza di essi"),
    (
        "ständige 1.0-fach, veränderliche γ_Q-fach (SIA 260, Tabelle 1); ist ein Gleitkörper ohne "
        "die veränderlichen ungünstiger, etwa wo sie auf seinem Fuss liegen, gilt das – ein "
        "zweiter Lastfall ohne sie"):
        (
            "permanenti con il fattore 1.0, variabili con il fattore γ_Q (SIA 260, tabella 1); se "
            "[Gleitkörper:un] è più sfavorevole senza le variabili, ad esempio dove gravano sul "
            "suo piede, vale questo – un secondo [Lastfall:sg] senza di essi"),
    (
        "um diesen Faktor liessen sich die Bemessungswerte der Festigkeit noch abmindern, bis der "
        "Gleitkörper rutscht – nachgewiesen ist der Erfüllungsgrad F / γ_R ≥ 1"):
        (
            "di questo fattore si potrebbero ancora ridurre [Bemessungswert:i] "
            "[Scherfestigkeit:del] finché [Gleitkörper:il] scivola – è verificato "
            "[Erfüllungsgrad:il] F / γ_R ≥ 1"),
    "unendlich lang, Tiefen lotrecht, m": "infinitamente lungo, profondità verticali, m",
    "vereinfacht: die Lamellen stützen einander waagrecht; F folgt in Schritten aus sich selbst":
        (
            "semplificato: [Lamelle:i] si sostengono orizzontalmente a vicenda; F risulta da sé "
            "per iterazioni"),
    (
        "vom Kreis, den die Suche fand, geht das Werkzeug zu einem Polygonzug durch dieselben "
        "Enden und 6 Punkte auf seinem Bogen und verschiebt diese, solange der Zug nach unten "
        "gewölbt bleibt und F nach Janbu kleiner wird – in geschichtetem Boden lässt SIA 267, "
        "14.4.3.4 Kreise allein nicht gelten; der Polygonzug steht als eigener Nachweis da"):
        (
            "dal cerchio trovato dalla ricerca, lo strumento passa a una poligonale per le stesse "
            "estremità e 6 punti sul suo arco e li sposta finché la poligonale resta convessa "
            "verso il basso e F secondo Janbu diminuisce – in un terreno stratificato SIA 267, "
            "14.4.3.4 non ammette i soli cerchi; la poligonale figura come [Nachweis:sg] a sé"),
    (
        "vom ungünstigsten Kreis des Rasters aus verschiebt das Werkzeug Mittelpunkt und Radius "
        "gemeinsam, bis kein Kreis daneben ungünstiger ist; liegt jener am Rand des Rasters oder "
        "reicht der gefundene Gleitkörper bis an ein Ende der Schichten, sagt es das"):
        (
            "dal cerchio più sfavorevole della griglia lo strumento sposta insieme centro e raggio"
            " finché nessun cerchio vicino è più sfavorevole; se quello si trova [Rand:sul] della "
            "griglia o [Gleitkörper:il] trovata raggiunge un’estremità degli strati, lo segnala"),
    "von {von} bis {bis}": "da {von} a {bis}",
    (
        "vor einer Wand rechnet das Werkzeug ihn wie ohne Erdbeben, obwohl er dann kleiner ist "
        "(SIA 267, 7.5.3.4) – ein grauer Hinweis an der Wand sagt es"):
        (
            "davanti a [Wand:un] lo strumento la calcola come senza [Erdbeben:sg], benché sia "
            "allora minore (SIA 267, 7.5.3.4) – [Hinweis:un] grigia [Wand:sul] lo segnala"),
    (
        "vorgespannt, als Strecke vom Kopf bis zum Ende seines Verankerungskörpers, dieser die "
        "letzten l_v; er hält mit R_d = γ_A · P_0, höchstens R_k / γ_M, je Meter durch den Abstand"
        " s – einen Gleitkörper, an dem sein Kopf liegt und dessen Gleitfläche ihn kreuzt: ganz "
        "vor dem Verankerungskörper, in ihm linear weniger"):
        (
            "precompresso, come segmento dalla testa alla fine del suo bulbo di [Verankerung:sg], "
            "questo gli ultimi l_v; trattiene con R_d = γ_A · P_0, al massimo R_k / γ_M, per metro"
            " diviso per la distanza s – [Gleitkörper:un] su cui sta la sua testa e la cui "
            "[Gleitfläche:sg] lo attraversa: interamente davanti al bulbo di [Verankerung:sg], "
            "linearmente meno al suo interno"),
    (
        "was sie halten, ΔR_d, zieht sich vom Treiben ab: F = Σ R_i / (E − ΔR_d), nachgewiesen ist"
        " E_d − ΔR_d ≤ R_d"):
        (
            "ciò che trattengono, ΔR_d, si sottrae alla forza motrice: F = Σ R_i / (E − ΔR_d), è "
            "verificato E_d − ΔR_d ≤ R_d"),
    "{nx} × {ny} Mittelpunkte, {nr} {nr:Radius|Radien}":
        "{nx} × {ny} centri, {nr} {nr:raggio|raggi}",
    "{n} {n:Punkt|Punkte}": "{n} {n:punto|punti}",
}
