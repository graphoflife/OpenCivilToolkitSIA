# Die Sätze aus web/js/bo*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Absenkung {name}": "Abbassamento {name}",
    (
        "Absenkung – der Spiegel nach einer raschen Absenkung, Punkt um Punkt von Rand zu Rand, "
        "nirgends höher als das Grundwasser"):
        (
            "Abbassamento – il livello dopo un abbassamento rapido, punto per punto da [Rand:sg] a"
            " [Rand:sg], in nessun punto più alto [Grundwasser:del]"),
    "Anker {name}: {werte}": "[Anker:Sg] {name}: {werte}",
    "Anker – vom Kopf bis zum Ende seines Verankerungskörpers; seine Werte gibt die Leiste":
        (
            "[Anker:Sg] – dalla testa alla fine del suo bulbo di [Verankerung:sg]; la barra "
            "laterale dà i suoi valori"),
    "Anker, kräftig sein Verankerungskörper":
        "[Anker:Sg], il suo bulbo di [Verankerung:sg] in grassetto",
    "Boden: {boden}": "Terreno: {boden}",
    "Das ungünstigste Gleitpolygon vom Kreis des Suchrasters {name} aus, nach Janbu":
        (
            "Il poligono di [Gleiten:sg] più sfavorevole a partire dal cerchio della griglia di "
            "ricerca {name}, secondo Janbu"),
    "Das ungünstigste Gleitpolygon von dort aus, nach Janbu: {urteil}":
        "Il poligono di [Gleiten:sg] più sfavorevole a partire da lì, secondo Janbu: {urteil}",
    "Den Mittelpunkt verschiebt man mit V.": "Il centro si sposta con V.",
    "Der Kreis wird nachgewiesen": "Il cerchio viene verificato",
    (
        "Der Kreis wird nicht nachgewiesen: jeder Gleitkörper eines Suchrasters, der zur Hälfte "
        "oder mehr in seinem liegt, fällt aus der Suche"):
        (
            "Il cerchio non viene verificato: ogni [Gleitkörper:sg] di una griglia di ricerca che "
            "giace per metà o più nella sua esce dalla ricerca"),
    "Der Radius um den Mittelpunkt": "Il raggio attorno al centro",
    "Der Tragwiderstand, charakteristisch – der kleinere von innerem und äusserem":
        "[Widerstand:Il] caratteristica – la minore tra interna ed esterna",
    "Der ungünstigste Kreis des Suchrasters {name}, r = {r} m":
        "Il cerchio più sfavorevole della griglia di ricerca {name}, r = {r} m",
    "Der ungünstigste Kreis: Mittelpunkt ({x}, {y}), r = {r} m. {urteil}":
        "Il cerchio più sfavorevole: centro ({x}, {y}), r = {r} m. {urteil}",
    "Die Ecken verschiebt man mit V.": "[Ecke:I] si spostano con V.",
    "Die Festsetzkraft, mit der der Anker vorgespannt wird":
        "La forza di bloccaggio con cui [Anker:il] viene tesato",
    "Diesen Kreis ausschliessen": "Escludere questo cerchio",
    (
        "Er hält einen Gleitkörper, an dem sein Kopf liegt und dessen Gleitfläche ihn kreuzt: ganz"
        " vor dem Verankerungskörper, in ihm linear weniger. Die Enden verschiebt man mit V."):
        (
            "Trattiene [Gleitkörper:un] su cui sta la sua testa e la cui [Gleitfläche:sg] lo "
            "attraversa: interamente davanti al bulbo di [Verankerung:sg], linearmente meno al suo"
            " interno. Le estremità si spostano con V."),
    "F je Mittelpunkt eines Suchrasters: {von}": "F per centro di una griglia di ricerca: {von}",
    "Gerechnet nach Janbu. Die Punkte verschiebt man mit V.":
        "Calcolato secondo Janbu. I punti si spostano con V.",
    "Gezeichnetes": "Elementi disegnati",
    "Gleitfläche, parallel zum Gelände": "[Gleitfläche:Sg], parallela al terreno",
    "Gleitfläche, {urteil}": "[Gleitfläche:Sg], {urteil}",
    "Gleitkreis {name}, r = {r} m": "Cerchio di [Gleiten:sg] {name}, r = {r} m",
    "Gleitkreis – seinen Mittelpunkt setzen; den Radius gibt das Feld r in der Leiste":
        (
            "Cerchio di [Gleiten:sg] – fissare il suo centro; il campo r nella barra laterale dà "
            "il raggio"),
    "Gleitkörper ausgeschlossen": "[Gleitkörper:Sg] esclusa",
    "Gleitpolygon {name}, nach Janbu": "Poligono di [Gleiten:sg] {name}, secondo Janbu",
    (
        "Gleitpolygon – die Gleitfläche Punkt um Punkt, etwa längs einer weichen Schicht; "
        "gerechnet nach Janbu. Beide Enden auf oder über dem Gelände"):
        (
            "Poligono di [Gleiten:sg] – [Gleitfläche:il] punto per punto, ad esempio lungo uno "
            "strato tenero; calcolato secondo Janbu. Entrambe le estremità sopra o sul terreno"),
    "Grundwasser nach der raschen Absenkung": "[Grundwasser:Sg] dopo l’abbassamento rapido",
    "Grundwasser – der Spiegel, Punkt um Punkt von einem Rand des Schnitts zum anderen":
        "[Grundwasser:Sg] – il livello, punto per punto da [Rand:un] [Schnitt:del] all’altro",
    "Grundwasserspiegel {name}": "[Grundwasserspiegel:Sg] {name}",
    "Grundwasserspiegel, hangparallel strömend":
        "[Grundwasserspiegel:Sg], con flusso parallelo al versante",
    "Hier kreuzt die Gleitfläche eine Wand oder einen Anker, der hält, mit ΔR_d":
        "Qui [Gleitfläche:il] attraversa [Wand:un] o [Anker:un] che trattiene, con ΔR_d",
    "Hält keinen der gerechneten Gleitkörper – dazu muss eine Gleitfläche sie kreuzen.":
        (
            "Non trattiene nessuna delle [Gleitkörper:pl] calcolate – per questo [Gleitfläche:un] "
            "deve attraversarla."),
    (
        "Hält keinen der gerechneten Gleitkörper – dazu muss sein Kopf an einem liegen und dessen "
        "Gleitfläche ihn kreuzen."):
        (
            "Non trattiene nessuna delle [Gleitkörper:pl] calcolate – per questo la sua testa deve"
            " stare su una di esse e la sua [Gleitfläche:sg] deve attraversarlo."),
    "Hält {liste}.": "Trattiene {liste}.",
    (
        "Ihr oberes Ende ist ihr Kopf. Kreuzt eine Gleitfläche sie, hält ihr Teil darunter. Die "
        "Enden verschiebt man mit V."):
        (
            "La sua estremità superiore è la sua testa. Se [Gleitfläche:un] la attraversa, la sua "
            "parte sottostante trattiene. Le estremità si spostano con V."),
    (
        "In der Regel 0.8 bis 1.1 (SIA 267, Gl. (59)): wie viel von P_0 im Grenzzustand im Anker "
        "steckt"):
        (
            "Di regola da 0.8 a 1.1 (SIA 267, eq. (59)): quanto di P_0 si trova [Anker:nel] allo "
            "stato limite"),
    "Last auf dem Gelände": "[Last:Sg] sul terreno",
    "Last {name}: {wort}": "[Last:Sg] {name}: {wort}",
    (
        "Last – von einem Ende zum anderen; sie liegt lotrecht auf dem Gelände zwischen ihnen, q "
        "und ihre Art gibt die Leiste"):
        (
            "[Last:Sg] – da un’estremità all’altra; agisce verticalmente sul terreno tra di esse, "
            "la barra laterale dà q e il suo tipo"),
    (
        "Legt einen Gleitkreis an, der ausschliesst: der nächste ungünstigste Kreis des Rasters "
        "steht da"):
        (
            "Crea un cerchio di [Gleiten:sg] che esclude: compare il successivo cerchio più "
            "sfavorevole della griglia"),
    "Lotrecht, gleichmässig verteilt, je m² Grundriss":
        "Verticale, uniformemente distribuito, per m² di [Grundriss:sg]",
    (
        "Nach einer raschen Absenkung steht das freie Wasser bis hier; im Boden darüber folgt es "
        "nicht so rasch, der Porenwasserdruck gilt dort vom Gelände an. Ihre Punkte verschiebt man"
        " mit V."):
        (
            "Dopo un abbassamento rapido l’acqua libera arriva fin qui; nel terreno sopra non "
            "segue così rapidamente, la pressione interstiziale vale lì a partire dal terreno. I "
            "suoi punti si spostano con V."),
    (
        "Nicht nachgewiesen: jeder Gleitkörper eines Suchrasters, der zur Hälfte oder mehr in "
        "seinem liegt, fällt aus der Suche."):
        (
            "Non verificato: ogni [Gleitkörper:sg] di una griglia di ricerca che giace per metà o "
            "più nella sua esce dalla ricerca."),
    "Nie unter 1.35 (SIA 267, Gl. (57))": "Mai sotto 1.35 (SIA 267, eq. (57))",
    "Noch kein Ergebnis: der Hang rechnet, sobald nichts mehr fehlt.":
        "Ancora [Ergebnis:nessun]: il versante si calcola non appena non manca più nulla.",
    "Ob Wasser im Hang strömt – und wenn, parallel zu ihm":
        "Se l’acqua scorre nel versante – e se sì, parallela ad esso",
    "Ob der Kreis nachgewiesen wird oder die Suche der Suchraster begrenzt":
        "Se il cerchio viene verificato o limita la ricerca delle griglie di ricerca",
    (
        "Ob vom ungünstigsten Kreis aus auch ein Gleitpolygon gesucht wird, nach Janbu – in "
        "geschichtetem Boden lässt SIA 267, 14.4.3.4 Kreise allein nicht gelten"):
        (
            "Se a partire dal cerchio più sfavorevole si cerca anche un poligono di [Gleiten:sg] "
            "secondo Janbu – in un terreno stratificato SIA 267, 14.4.3.4 non ammette i soli "
            "cerchi"),
    (
        "Ob vom ungünstigsten Kreis des Rasters aus Mittelpunkt und Radius verschoben werden, bis "
        "kein Kreis daneben ungünstiger ist"):
        (
            "Se centro e raggio vengono spostati dal cerchio più sfavorevole della griglia finché "
            "nessun cerchio vicino è più sfavorevole"),
    "Rechnung": "[Berechnung:Sg]",
    "Schicht {name}: {boden}": "Strato {name}: {boden}",
    (
        "Schicht – die Linie ihrer Oberkante, Punkt um Punkt von einem Rand des Schnitts zum "
        "anderen; die oberste ist das Gelände"):
        (
            "Strato – la linea del suo limite superiore, punto per punto da [Rand:un] "
            "[Schnitt:del] all’altro; il più alto è il terreno"),
    "Schliesst aus: nicht nachgewiesen, begrenzt die Suche":
        "Esclude: non verificato, limita la ricerca",
    (
        "Sie liegt auf dem Gelände zwischen den x ihrer Enden, wo immer diese stehen. Die Enden "
        "verschiebt man mit V."):
        (
            "Agisce sul terreno tra le x delle sue estremità, ovunque si trovino. Le estremità si "
            "spostano con V."),
    "Suchraster {name}": "Griglia di ricerca {name}",
    "Suchraster {name}: je Mittelpunkt das kleinste F seiner Radien":
        "Griglia di ricerca {name}: per centro il minimo F dei suoi raggi",
    (
        "Suchraster – ein Viereck aus zwei Ecken, darin die Mittelpunkte der Kreise; ihre Zahl und"
        " die Radien gibt die Leiste"):
        (
            "Griglia di ricerca – un rettangolo da due [Ecke:pl], con i centri dei cerchi; la "
            "barra laterale dà il loro numero e i raggi"),
    "Unter dem Spiegel zählt jede Schicht gesättigt, mit γ_g. Seine Punkte verschiebt man mit V.":
        (
            "Sotto il livello ogni strato conta come saturo, con γ_g. I suoi punti si spostano con"
            " V."),
    "Wand {name}, Widerstand {widerstand}: {werte}":
        "[Wand:Sg] {name}, [Widerstand:sg] {widerstand}: {werte}",
    "Wand – etwa ein Baugrubenabschluss, vom Kopf zum Fuss; ihren Widerstand gibt die Leiste":
        (
            "[Wand:Sg] – ad esempio una paratia di scavo, dalla testa al piede; la barra laterale "
            "dà la sua [Widerstand:sg]"),
    "Wie lang sein Verankerungskörper ist: das letzte Stück des Ankers":
        "Quanto è lungo il suo bulbo di [Verankerung:sg]: l’ultimo tratto [Anker:del]",
    "Wie lange die Last liegt – und so, wie sie zählt":
        "Per quanto tempo agisce [Last:il] – e quindi come conta",
    "Wie weit die Anker einer Reihe auseinander liegen, quer zum Schnitt":
        "Quanto distano tra loro [Anker:i] di una fila, trasversalmente [Schnitt:al]",
    "Woher der Widerstand der Wand gegen einen Gleitkörper kommt":
        "Da dove viene [Widerstand:il] [Wand:del] contro [Gleitkörper:un]",
    "Zweck": "Scopo",
    "ausschliessen": "escludere",
    (
        "die Kräfte zwischen den Lamellen heben sich auf: eine Lamelle genügt, und ein Verfahren "
        "braucht es nicht – F ist ihr Scherwiderstand R durch das, was sie treibt, T"):
        (
            "le forze tra [Lamelle:i] si annullano: basta [Lamelle:un], e non serve "
            "[Verfahren:nessun] – F è la sua [Widerstand:sg] [Schub:al] R divisa per ciò che lo "
            "spinge, T"),
    (
        "drainiert mit φ'_k und c'_k oder undrainiert mit s_u,k, dazu γ über und γ_g unter dem "
        "Grundwasser – wie bei einer Schicht"):
        (
            "drenato con φ'_k e c'_k o non drenato con s_u,k, inoltre γ sopra e γ_g sotto "
            "[Grundwasser:il] – come per uno strato"),
    (
        "ein Hang, der sich nach beiden Seiten ohne Ende gleich fortsetzt, mit einer Gleitfläche "
        "parallel zum Gelände – etwa eine lange, flache Rutschung; Lasten, Wände und Anker hat er "
        "keine"):
        (
            "un versante che prosegue uguale senza fine da entrambi i lati, con [Gleitfläche:un] "
            "parallela al terreno – ad esempio una frana lunga e poco profonda; non ha [Last:pl], "
            "[Wand:pl] né [Anker:pl]"),
    "nachweisen": "verificare",
    (
        "ohne, oder parallel zum Hang strömend, sein Spiegel t_w lotrecht unter dem Gelände; liegt"
        " er nicht über der Gleitfläche, zählt er nicht"):
        (
            "senza, o scorrendo parallela al versante, il suo livello t_w verticalmente sotto il "
            "terreno; se non sta sopra [Gleitfläche:il], non conta"),
    (
        "was im Schnitt gezeichnet ist, bleibt und rechnet wieder, sobald die Böschung «beliebig» "
        "ist"):
        (
            "ciò che è disegnato in [Schnitt:sg] resta e viene ricalcolato non appena "
            "[Böschung:il] è «qualsiasi»"),
    "wie steil Gelände und Gleitfläche sind": "quanto sono ripidi il terreno e [Gleitfläche:il]",
    "wie tief die Gleitfläche liegt, lotrecht unter dem Gelände":
        "quanto è profonda [Gleitfläche:il], verticalmente sotto il terreno",
    "{bis} und mehr": "{bis} e oltre",
    "{koerper} mit ΔR_d = {delta} kN/m": "{koerper} con ΔR_d = {delta} kN/m",
    "{name} · ausgeschlossen": "{name} · escluso",
    "{name}: {boden}": "{name}: {boden}",
    "{teil} {koerper} mit ΔR_d = {delta} kN/m": "{teil} {koerper} con ΔR_d = {delta} kN/m",
    "{wort} – so viel hält {teil} dem Gleitkörper {koerper} entgegen":
        "{wort} – tanto {teil} oppone [Gleitkörper:al] {koerper}",
    "{name}: ΔR_d = {wert} kN/m": "{name}: ΔR_d = {wert} kN/m",
    "Der Boden – seine Raumlasten und seine Festigkeit stehen am Material":
        (
            "[Boden:Il] – i suoi [Raumlast:pl] e la sua [Scherfestigkeit:sg] sono definiti "
            "[Material:nel]"),
}
