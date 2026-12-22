# Die Sätze aus opencivil/stuetzmauer/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "1.0 ist der volle Wert, auf der sicheren Seite":
        "1.0 è il valore pieno, a favore di sicurezza",
    "Ab dem Gelände vorn nach unten": "Dal terreno davanti verso il basso",
    "Ab der Oberkante der Mauer nach unten": "Dalla sommità del muro verso il basso",
    "An der Sohle, aus der Rechnung der Mauer – {fall}.":
        "Alla base, [Berechnung:dal] del muro – {fall}.",
    "Angaben zur Stützmauer": "Dati del muro di sostegno",
    "Anteil der veränderlichen Lasten im Gebrauch": "Quota [Last:dei] variabili in esercizio",
    "Auch für den Teil aus der veränderlichen Auflast":
        "Anche per la parte dovuta [Auflast:al] variabile",
    "Auch für die ständige Kraft und das ständige Moment am Kopf":
        "Anche per la forza permanente e [Moment:il] permanente in testa",
    "Auftrieb": "Sottospinta",
    "Auftrieb unter der Sohle": "Sottospinta sotto [Fundamentsohle:il]",
    "Auftrieb, günstig": "Sottospinta, favorevole",
    (
        "Das Gelände vorn liegt dafür um Δa = {da:.2f} m tiefer, 10 % der Höhe der Mauer, "
        "höchstens 0.50 m ({stelle}). Der Erdwiderstand zählt nur gegen das Gleiten und im "
        "Grundbruch, an einer glatten Wand und ohne sein Moment: das ist die sichere Seite."):
        (
            "Per questo il terreno davanti è più basso di Δa = {da:.2f} m, il 10 % dell’altezza "
            "del muro, al massimo 0.50 m ({stelle}). [Erdwiderstand:Il] conta solo contro "
            "[Gleiten:il] e [Grundbruch:nel], su una faccia liscia e senza il suo [Moment:sg]: è a"
            " favore di sicurezza."),
    "Das Grundwasser steht vorn höher als hinten: der Wasserdruck vorn stützt die Mauer.":
        (
            "[Grundwasser:Il] è più alta davanti che dietro: la pressione dell’acqua davanti "
            "sostiene il muro."),
    (
        "Der Erdwiderstand gibt nichts: das Gelände vorn liegt für ihn um Δa = {da:.2f} m tiefer "
        "({stelle}), und so tief reicht der Fuss nicht."):
        (
            "[Erdwiderstand:Il] non dà nulla: per essa il terreno davanti è più basso di Δa = "
            "{da:.2f} m ({stelle}), e il piede non arriva così in profondità."),
    "Dicke der Fussplatte": "Spessore della soletta di base",
    "Dicke der Wand oben": "Spessore [Wand:del] in alto",
    "Dicke der Wand unten, an der Fussplatte": "Spessore [Wand:del] in basso, alla soletta di base",
    (
        "Die Fussplatte ist mit h_F = {h_F:g} m so dick wie die ganze Mauer mit H = {H:g} m: für "
        "die Wand bleibt nichts."):
        (
            "Con h_F = {h_F:g} m la soletta di base è spessa quanto l’intero muro con H = {H:g} m:"
            " per [Wand:il] non resta nulla."),
    (
        "Die Mauer im Schnitt, je Meter Länge. x zählt ab der Vorderkante der Sohle nach hinten, "
        "die Tiefe ab der Oberkante der Mauer nach unten; die Schichten liegen waagrecht, vorn wie"
        " hinten."):
        (
            "Il muro in [Schnitt:sg], per metro di lunghezza. x conta [Kante:dal] anteriore "
            "[Fundamentsohle:del] verso il retro, la profondità dalla sommità del muro verso il "
            "basso; gli strati sono orizzontali, davanti come dietro."),
    "Die Rückseite ist lotrecht, die Vorderseite geneigt":
        "La faccia posteriore è verticale, quella anteriore inclinata",
    (
        "Die Sohle liegt t = {t:g} m unter dem Gelände vorn, die Mauer ist nur H = {H:g} m hoch: "
        "sie stützte nichts."):
        (
            "[Fundamentsohle:Il] si trova a t = {t:g} m sotto il terreno davanti, il muro è alto "
            "solo H = {H:g} m: non sosterrebbe nulla."),
    "Die Wand ist oben mit d_o = {d_o:g} m dicker als unten mit d_u = {d_u:g} m.":
        "[Wand:Il] è più spessa in alto, d_o = {d_o:g} m, che in basso, d_u = {d_u:g} m.",
    "Drückt nach unten, in der Mitte der Wand": "Preme verso il basso, al centro [Wand:del]",
    "Einwirkungen, charakteristisch, und ihre Beiwerte":
        "[Einwirkung:Pl], caratteristiche, e i loro coefficienti",
    "Erddruck auf die Mauer": "[Erddruck:Sg] sul muro",
    "Erddruck aus veränderlicher Auflast": "[Erddruck:Sg] dovuta [Auflast:al] variabile",
    "Erddruck für die Standsicherheit": "[Erddruck:Sg] per la stabilità",
    "Erdwiderstand vor dem Fuss": "[Erdwiderstand:Sg] davanti al piede",
    "Erdwiderstand vor dem Fuss, R_d": "[Erdwiderstand:Sg] davanti al piede, R_d",
    "Fussplatte": "Soletta di base",
    (
        "Für das Kippen, Grenzzustand Typ 1: das Gewicht günstig; eine veränderliche lotrechte "
        "Last zählt nur, wo sie die Ausmitte vergrössert."):
        (
            "Per il ribaltamento, stato limite di tipo 1: il peso favorevole; [Last:un] verticale "
            "variabile conta solo dove aumenta [Ausmitte:il]."),
    "Gebrauch, für den Kern": "Esercizio, per [Querschnittskern:il]",
    "Gebrauch, für die Setzung": "Esercizio, per [Setzung:il]",
    "Gewicht der Fussplatte": "Peso della soletta di base",
    "Gewicht der Wand": "Peso [Wand:del]",
    "Gewicht günstig, γ_G,inf": "Peso favorevole, γ_G,inf",
    "Gewicht ungünstig, γ_G,sup": "Peso sfavorevole, γ_G,sup",
    "Gewichte": "Pesi",
    "Gewichte und ihre Lage": "I pesi e la loro posizione",
    "Grenzzustand Typ 2, hinten und vorn derselbe":
        "Stato limite di tipo 2, lo stesso dietro e davanti",
    (
        "Hinten und vorn drückt das Wasser waagrecht, mit demselben Lastbeiwert ({stelle}). Unter "
        "der Sohle hebt es, zwischen beiden Spiegeln geradlinig verteilt – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "Dietro e davanti l’acqua spinge orizzontalmente, con lo stesso coefficiente di "
            "[Last:sg] ({stelle}). Sotto [Fundamentsohle:il] solleva, distribuita linearmente tra "
            "i due livelli dell’acqua – per impostazione, non verificato [Norm:nel]."),
    "Höhe der Mauer von der Sohle bis zur Oberkante":
        "Altezza del muro [Fundamentsohle:dal] alla sommità",
    (
        "Im Gebrauch, für den Kern: alles einfach, die veränderlichen Lasten mal ψ; eine "
        "veränderliche lotrechte Last zählt nur, wo sie die Ausmitte vergrössert."):
        (
            "In esercizio, per [Querschnittskern:il]: tutto con coefficiente 1, [Last:i] variabili"
            " moltiplicati per ψ; [Last:un] verticale variabile conta solo dove aumenta "
            "[Ausmitte:il]."),
    "Im Gebrauch, für die Setzung: alles einfach, die veränderlichen Lasten mal ψ.":
        (
            "In esercizio, per [Setzung:il]: tutto con coefficiente 1, [Last:i] variabili "
            "moltiplicati per ψ."),
    "Kippen der Mauer": "Ribaltamento del muro",
    "Kippen, Typ 1": "Ribaltamento, tipo 1",
    "Kippt die Mauer nach vorn": "Fa ribaltare il muro in avanti",
    "Kippt die Mauer nach vorn, etwa der Holm eines Geländers":
        "Fa ribaltare il muro in avanti, per esempio il corrimano di un parapetto",
    "Kräfte an der Sohle": "Forze alla base",
    "Körper": "Corpo",
    "Last am Kopf": "[Last:Sg] in testa",
    "Lastbeiwert des Auftriebs, günstig": "Coefficiente di [Last:sg] della sottospinta, favorevole",
    "Lastbeiwert des Wassers für das Kippen":
        "Coefficiente di [Last:sg] dell’acqua per il ribaltamento",
    "Länge der Fussplatte hinter der Wand": "Lunghezza della soletta di base dietro [Wand:il]",
    "Länge der Fussplatte vor der Wand": "Lunghezza della soletta di base davanti [Wand:al]",
    "Moment um die Mitte der Sohle, positiv nach vorn":
        "[Moment:Sg] attorno al centro [Fundamentsohle:del], positivo in avanti",
    "Moment, ständig": "[Moment:Sg], permanente",
    "Moment, veränderlich": "[Moment:Sg], variabile",
    (
        "N drückt nach unten, T schiebt nach vorn, M dreht um die Mitte der Sohle und ist positiv,"
        " wo es die Pressung an der Vorderkante hebt. Alle Kräfte je Meter Mauer."):
        (
            "N preme verso il basso, T spinge in avanti, M ruota attorno al centro "
            "[Fundamentsohle:del] ed è positivo dove aumenta la pressione [Kante:al] anteriore. "
            "Tutte le forze per metro di muro."),
    "Neigung des Geländes hinter der Mauer": "Inclinazione del terreno dietro il muro",
    "Normalkraft, ständig": "[Normalkraft:Sg], permanente",
    "Normalkraft, veränderlich": "[Normalkraft:Sg], variabile",
    (
        "Ob der ganze Hang mit der Mauer abrutscht, prüft diese App nicht: das rechnet die App "
        "«Böschung»."):
        (
            "Questa app non controlla se l’intero pendio scivola con il muro: lo calcola l’app "
            "«[Böschung:Sg]»."),
    "Ohne Druck an der Sohle hebt die Mauer ab.":
        "Senza compressione alla base il muro si solleva.",
    (
        "Ohne Grundwasser: eine Drainage hält das Wasser hinter der Mauer unter der Sohle. Der "
        "Grundbruch rechnet mit einem Spiegel auf ihrer Höhe."):
        (
            "Senza [Grundwasser:sg]: un drenaggio mantiene l’acqua dietro il muro sotto "
            "[Fundamentsohle:il]. [Grundbruch:Il] si calcola con un livello dell’acqua alla sua "
            "altezza."),
    "Platte hinten": "Soletta dietro",
    "Platte vorn": "Soletta davanti",
    "Raumlast des Stahlbetons": "Peso per volume [Stahlbeton:del]",
    "Schiebt die Mauer nach vorn": "Spinge il muro in avanti",
    "Schiebt die Mauer nach vorn, etwa der Wind auf eine Wand darüber":
        "Spinge il muro in avanti, per esempio [Wind:il] su una barriera sovrastante",
    "Schub in der Sohle": "[Schub:Sg] alla base",
    "Spiegel hinten": "Livello dell’acqua dietro",
    "Spiegel vorn": "Livello dell’acqua davanti",
    "Standsicherheit": "Stabilità",
    "Steigt von der Oberkante der Mauer an nach hinten":
        "Sale verso il retro a partire dalla sommità del muro",
    "Ständig am Kopf": "Permanente in testa",
    "Ständig, lotrecht": "Permanente, verticale",
    "Ständige Auflast auf der Fussplatte": "[Auflast:Sg] permanente sulla soletta di base",
    "Ständige Kraft und Moment am Kopf": "Forza e [Moment:sg] permanenti in testa",
    "Ständige Normalkraft am Kopf": "[Normalkraft:Sg] permanente in testa",
    "Ständige Normalkraft am Kopf der Mauer": "[Normalkraft:Sg] permanente in testa al muro",
    "Ständige waagrechte Kraft am Kopf der Mauer": "Forza orizzontale permanente in testa al muro",
    "Ständiges Moment am Kopf der Mauer": "[Moment:Sg] permanente in testa al muro",
    "Summe an der Sohle": "Somma alla base",
    "Tiefe der Sohle unter dem Gelände vorn":
        "Profondità [Fundamentsohle:del] sotto il terreno davanti",
    "Tiefe des Grundwasserspiegels hinter der Mauer":
        "Profondità [Grundwasserspiegel:del] dietro il muro",
    "Tiefe des Grundwasserspiegels vor der Mauer":
        "Profondità [Grundwasserspiegel:del] davanti al muro",
    "Unter dem Gelände vor der Mauer, es liegt waagrecht":
        "Sotto il terreno davanti al muro, che è orizzontale",
    "Veränderlich am Kopf": "Variabile in testa",
    "Veränderlich, lotrecht": "Variabile, verticale",
    "Veränderliche Auflast auf der Fussplatte": "[Auflast:Sg] variabile sulla soletta di base",
    "Veränderliche Kraft und Moment am Kopf": "Forza e [Moment:sg] variabili in testa",
    "Veränderliche Normalkraft am Kopf": "[Normalkraft:Sg] variabile in testa",
    "Veränderliche Normalkraft am Kopf der Mauer": "[Normalkraft:Sg] variabile in testa al muro",
    "Veränderliche waagrechte Kraft am Kopf der Mauer":
        "Forza orizzontale variabile in testa al muro",
    "Veränderliches Moment am Kopf der Mauer": "[Moment:Sg] variabile in testa al muro",
    "Von der Sohle bis zur Oberkante der Wand": "[Fundamentsohle:Dal] alla sommità [Wand:del]",
    "Waagrecht, ständig": "Orizzontale, permanente",
    "Waagrecht, veränderlich": "Orizzontale, variabile",
    "Wasser beim Kippen": "Acqua nel ribaltamento",
    "Wasserdruck": "Pressione dell’acqua",
    "Wasserdruck hinten": "Pressione dell’acqua dietro",
    "Wasserdruck vorn": "Pressione dell’acqua davanti",
    "Wo das Gewicht ungünstig wirkt": "Dove il peso agisce sfavorevolmente",
    "der Wasserdruck wirkt hinten und vorn, der Auftrieb unter der Sohle":
        (
            "la pressione dell’acqua agisce dietro e davanti, la sottospinta sotto "
            "[Fundamentsohle:il]"),
    "die Rückseite der Wand ist lotrecht, die Vorderseite geneigt, wo beide verschieden sind":
        (
            "la faccia posteriore [Wand:del] è verticale, quella anteriore inclinata dove i due "
            "valori sono diversi"),
    (
        "die Schichten enden {tiefe:.2f} m unter der Oberkante der Mauer, die Sohle liegt {H:.2f} "
        "m tief – unter «Schichten» eine Schicht anlegen oder dicker machen"):
        (
            "gli strati finiscono a {tiefe:.2f} m sotto la sommità del muro, [Fundamentsohle:il] è"
            " a {H:.2f} m di profondità – sotto «Strati» aggiungere uno strato o ispessirne uno"),
    (
        "eine Drainage hält das Wasser unter der Sohle; der Grundbruch rechnet mit einem Spiegel "
        "auf ihrer Höhe"):
        (
            "un drenaggio mantiene l’acqua sotto [Fundamentsohle:il]; [Grundbruch:il] si calcola "
            "con un livello dell’acqua alla sua altezza"),
    "hinten ab der Oberkante der Mauer, vorn ab dem Gelände vorn":
        "dietro dalla sommità del muro, davanti dal terreno davanti",
    "in der Regel aktiv: die Mauer darf sich etwas bewegen":
        "di regola attiva: il muro può spostarsi un poco",
    (
        "je Meter Mauer: N drückt nach unten, H schiebt nach vorn, M kippt nach vorn – alle "
        "ungünstig und nicht negativ"):
        (
            "per metro di muro: N preme verso il basso, H spinge in avanti, M fa ribaltare in "
            "avanti – tutti sfavorevoli e non negativi"),
    (
        "mit der mittleren Pressung im Gebrauch: bis zur Spannung vor dem Aushub als "
        "Wiederbelastung, darüber als Erstbelastung"):
        (
            "con la pressione media in esercizio: fino [Spannung:al] di prima dello scavo come "
            "ricarico, oltre come primo caricamento"),
    "steigt von der Oberkante der Mauer an nach hinten; vorn liegt das Gelände waagrecht":
        "sale verso il retro a partire dalla sommità del muro; davanti il terreno è orizzontale",
    (
        "ungünstig {sup:.2f}, günstig {inf:.2f} – Grundbruch und Gleiten rechnen mit beiden; beim "
        "Kippen {kipp:.2f} ({stelle})"):
        (
            "sfavorevole {sup:.2f}, favorevole {inf:.2f} – [Grundbruch:il] e [Gleiten:il] si "
            "calcolano con entrambi; per il ribaltamento {kipp:.2f} ({stelle})"),
    (
        "von der Oberkante der Mauer an nach unten, mit waagrechten Grenzen, bis unter die Sohle; "
        "dieselben Schichten gelten vorn"):
        (
            "dalla sommità del muro verso il basso, con limiti orizzontali, fin sotto "
            "[Fundamentsohle:il]; gli stessi strati valgono davanti"),
    "von der Sohle bis zur Oberkante der Wand; gerechnet wird je Meter Mauer":
        "[Fundamentsohle:dal] alla sommità [Wand:del]; tutto si calcola per metro di muro",
    (
        "vor dem Fuss, nur gegen das Gleiten und im Grundbruch, das Gelände vorn um 10 % der Höhe "
        "tiefer ({stelle})"):
        (
            "davanti al piede, solo contro [Gleiten:il] e [Grundbruch:nel], il terreno davanti più"
            " basso del 10 % dell’altezza del muro ({stelle})"),
    "welcher Teil der veränderlichen Lasten im Gebrauch zählt":
        "quale quota [Last:dei] variabili conta in esercizio",
    "γ_Q": "γ_Q",
    "ψ im Gebrauch": "ψ in esercizio",
    (
        "Der Boden auf der Fussplatte zählt als Gewicht, über dem Grundwasser mit γ, darunter mit "
        "γ_g. Ein Gewicht im Abstand x von der Vorderkante dreht mit G · (B/2 − x) um die Mitte "
        "der Sohle."):
        (
            "[Boden:Il] sulla soletta di base conta come peso, sopra [Grundwasser:il] con γ, sotto"
            " con γ_g. Un peso alla distanza x [Kante:dal] anteriore ruota con G · (B/2 − x) "
            "attorno al centro [Fundamentsohle:del]."),
    "Der Boden darauf hält die Mauer": "[Boden:Il] sopra di essa trattiene il muro",
    (
        "Der Boden unter der Sohle trägt undrainiert: Grundbruch und Gleiten rechnen mit totalen "
        "Spannungen, und der Auftrieb zählt dort nicht."):
        (
            "[Boden:Il] sotto [Fundamentsohle:il] porta in condizioni non drenate: [Grundbruch:il]"
            " e [Gleiten:il] si calcolano in [Spannung:pl] totali, e lì la sottospinta non conta."),
    (
        "Der Erddruck wirkt auf eine gedachte lotrechte Ebene am hinteren Ende der Fussplatte, von"
        " der Sohle bis zum Gelände darüber, parallel zum Gelände; der Boden davor zählt als "
        "Gewicht (nach Vorgabe, nicht nachgeschlagen). Das Buch nimmt dafür eine schräge Ebene "
        "({kap}): bei langer Fussplatte geben beide dasselbe, bei kurzer liegt die lotrechte auf "
        "der sicheren Seite."):
        (
            "[Erddruck:Il] agisce su una superficie verticale fittizia all’estremità posteriore "
            "della soletta di base, [Fundamentsohle:dal] fino al terreno soprastante, "
            "parallelamente al terreno; [Boden:il] davanti a essa conta come peso (per "
            "impostazione, non verificato [Norm:nel]). Il libro usa invece una superficie "
            "inclinata ({kap}): con una soletta di base lunga entrambe danno lo stesso, con una "
            "corta quella verticale è a favore di sicurezza."),
    (
        "Der Erdwiderstand vor dem Fuss trägt nur, wenn dieser Boden immer liegen bleibt und die "
        "Mauer sich etwas gegen ihn verschieben darf."):
        (
            "[Erdwiderstand:Il] davanti al piede agisce solo se [Boden:il] rimane sempre al suo "
            "posto e se il muro può spostarsi un poco contro di esso."),
    (
        "Die Fussplatte ist gegenüber dem Boden nicht starr, K < {grenze} ({stelle}): die Pressung"
        " ist nicht eben, und die Setzung rechnet schlaff, unter der Mitte."):
        (
            "La soletta di base non è rigida rispetto [Boden:al], K < {grenze} ({stelle}): la "
            "pressione non è lineare, e [Setzung:il] si calcola come flessibile, sotto il centro."),
    "Die Fussplatte ist starr, K ≥ {grenze} ({stelle}): sie drückt eben auf den Boden.":
        (
            "La soletta di base è rigida, K ≥ {grenze} ({stelle}): preme in modo lineare "
            "[Boden:sul]."),
    "Erddruck aus Boden und ständiger Auflast":
        "[Erddruck:Sg] dovuta [Boden:al] e [Auflast:al] permanente",
    "der Boden unter der Sohle trägt den Grundbruch, die ab der Sohle gehen in die Setzung ein":
        (
            "[Boden:il] sotto [Fundamentsohle:il] vale per [Grundbruch:il], gli strati a partire "
            "[Fundamentsohle:dal] entrano [Setzung:nel]"),
    "für den Erddruck aus Boden und Auflast: {wert:.2f}":
        "per [Erddruck:il] dovuta [Boden:al] e [Auflast:al]: {wert:.2f}",
    (
        "je länger die Platte hinten, desto mehr Boden hält die Mauer: das hilft gegen Gleiten und"
        " Kippen"):
        (
            "più lunga è la soletta dietro, più [Boden:sg] trattiene il muro: questo aiuta contro "
            "[Gleiten:il] e il ribaltamento"),
    (
        "lotrecht am hinteren Ende der Fussplatte, der Erddruck parallel zum Gelände; der Boden "
        "davor zählt als Gewicht"):
        (
            "verticale all’estremità posteriore della soletta di base, [Erddruck:il] parallela al "
            "terreno; [Boden:il] davanti conta come peso"),
    (
        "und Gleiten, mit dem Boden unter der Sohle und den Kräften an der Sohle, das Gewicht "
        "einmal ungünstig und einmal günstig"):
        (
            "e [Gleiten:sg], con [Boden:il] sotto [Fundamentsohle:il] e le forze alla base, il "
            "peso prima sfavorevole e poi favorevole"),
    "vom Gelände vorn bis zur Sohle; der Boden darüber hilft im Grundbruch":
        (
            "dal terreno davanti fino [Fundamentsohle:al]; [Boden:il] soprastante aiuta "
            "[Grundbruch:nel]"),
    (
        "womit die Schicht auf die Mauer drückt; womit der Boden unter der Sohle trägt, steht bei "
        "«Grundbruch und Setzung»"):
        (
            "ciò con cui lo strato spinge sul muro; ciò con cui [Boden:il] sotto "
            "[Fundamentsohle:il] resiste sta sotto «[Grundbruch:Sg] e [Setzung:sg]»"),
    "Boden auf der Fussplatte hinten": "[Boden:Sg] sulla soletta di base dietro",
    "Boden auf der Fussplatte vorn": "[Boden:Sg] sulla soletta di base davanti",
    "Boden über der Oberkante der Mauer": "[Boden:Sg] sopra la sommità del muro",
    "Am Anschnitt, Zug: {lage}.": "Al filo, trazione: {lage}.",
    "{s:.2f} m vom Anschnitt, Zug: {lage}.": "A {s:.2f} m dal filo, trazione: {lage}.",
    "Beton und Gebrauch": "[Beton:Sg] ed esercizio",
    (
        "Beton und Gebrauch rechnen mit dem aktiven Erddruck; die Norm verlangt im Gebrauch in der"
        " Regel mindestens den erhöhten ({stelle})."):
        (
            "[Beton:Il] e l’esercizio si calcolano con [Erddruck:il] attiva; in esercizio "
            "[Norm:il] richiede di regola almeno quella maggiorata ({stelle})."),
    "Dicke der Wand am Schnitt": "Spessore [Wand:del] [Schnitt:al]",
    "Die Eisen quer zur Mauer liegen aussen: ihre statische Höhe ist grösser.":
        (
            "Le barre trasversali al muro stanno all’esterno: la loro [statische Höhe:sg] è "
            "maggiore."),
    "Die Längseisen liegen aussen: das hält Risse aus Zwang feiner.":
        (
            "Le barre longitudinali stanno all’esterno: così [Riss:i] per [Zwängung:sg] restano "
            "più sottili."),
    (
        "Die Fussplatte hinten hängt an der Wand, statt auf ihr zu lagern: geschnitten wird darum "
        "schon am Anschnitt und nicht erst d_v/2 davor (nach Vorgabe, nicht nachgeschlagen), dazu "
        "an {n} Stellen weiter aussen; hier die massgebende."):
        (
            "La soletta di base dietro è appesa [Wand:al] invece di appoggiarvi: si esamina perciò"
            " già al filo e non solo a d_v/2 da esso (per impostazione, non verificato "
            "[Norm:nel]), e in {n} punti più all’esterno; qui quello determinante."),
    (
        "Die Fussplatte ist mit h_F = {h_F:g} m zu dünn: Überdeckung und Stäbe beider Seiten "
        "brauchen {tiefe:.3f} m."):
        (
            "La soletta di base con h_F = {h_F:g} m è troppo sottile: [Betonüberdeckung:sg] e "
            "barre delle due facce richiedono {tiefe:.3f} m."),
    (
        "Die Wand ist mit d_o = {d_o:g} m zu dünn: Überdeckung und Stäbe beider Seiten brauchen "
        "{tiefe:.3f} m."):
        (
            "[Wand:Il] con d_o = {d_o:g} m è troppo sottile: [Betonüberdeckung:sg] e barre delle "
            "due facce richiedono {tiefe:.3f} m."),
    "Die Fälle der Fussplatte: Kräfte an der Sohle und ihre Pressung":
        "I casi della soletta di base: forze alla base e la loro pressione",
    (
        "Die Längseisen sind weniger als {anteil:.0f} % der Bewehrung quer dazu: {a:.0f} gegen "
        "{b:.0f} mm²/m ({stelle})."):
        (
            "Le barre longitudinali sono meno del {anteil:.0f} % [Bewehrung:del] trasversale: "
            "{a:.0f} contro {b:.0f} mm²/m ({stelle})."),
    (
        "Die Resultierende verlässt die Sohle ({fall}): so steht die Mauer nicht. Eine breitere "
        "Fussplatte hilft."):
        (
            "La risultante esce dalla base ({fall}): così il muro non sta in piedi. Una soletta di"
            " base più larga aiuta."),
    "Erddruck auf die Rückseite der Wand, charakteristisch, z ab der Oberkante":
        "[Erddruck:Sg] sulla faccia posteriore [Wand:del], caratteristica, z dalla sommità",
    "Erddruck für Beton und Gebrauch": "[Erddruck:Sg] per [Beton:il] e l’esercizio",
    "Erddruck lotrecht am Ende der Fussplatte":
        "[Erddruck:Sg] verticale all’estremità della soletta di base",
    "Fussplatte hinten": "Soletta di base dietro",
    "Fussplatte vorn": "Soletta di base davanti",
    "Fussplatte oben": "Soletta di base in alto",
    "Fussplatte unten": "Soletta di base in basso",
    "Fussplatte längs": "Soletta di base, longitudinale",
    "Wand längs": "[Wand:Sg], longitudinale",
    "Wand hinten": "Faccia posteriore [Wand:del]",
    "Wand vorn": "Faccia anteriore [Wand:del]",
    "Platte oben": "Soletta in alto",
    "Platte unten": "Soletta in basso",
    "Längs": "Longitudinale",
    "Längseisen": "Barre longitudinali",
    "Geschnitten am Anschnitt und an {n} Stellen bis zum freien Ende; hier die massgebende.":
        "Esaminato al filo e in {n} punti fino all’estremità libera; qui quello determinante.",
    "Geschnitten d_v/2 vom Anschnitt und an {n} Stellen weiter aussen; hier die massgebende.":
        "Esaminato a d_v/2 dal filo e in {n} punti più all’esterno; qui quello determinante.",
    "In Wand und Fussplatte, auf jeder Seite": "[Wand:Nel] e nella soletta di base, su ogni faccia",
    "Kräfte in Wand und Fussplatte": "Forze [Wand:nel] e nella soletta di base",
    "Massgebend: {fall}. Die Pressung dazu steht bei «Kräfte in Wand und Fussplatte».":
        (
            "Determinante: {fall}. La pressione corrispondente è indicata sotto «Forze [Wand:nel] "
            "e nella soletta di base»."),
    "Moment am Schnitt, mit den Beiwerten": "[Moment:Sg] [Schnitt:al], con i coefficienti",
    "Querkraft am Schnitt, mit den Beiwerten": "[Querkraft:Sg] [Schnitt:al], con i coefficienti",
    (
        "Nicht gerechnet sind der Druck, den das Verdichten hinter der Wand gibt ({stelle}), und "
        "die Ecke: wie die Stäbe der Wand in der Fussplatte verankert sind."):
        (
            "Non sono calcolati la pressione dovuta alla compattazione dietro [Wand:il] ({stelle})"
            " né [Ecke:il]: come le barre [Wand:del] sono ancorate nella soletta di base."),
    "Schnitt durch die Fussplatte, hinter der Rückseite der Wand":
        "[Schnitt:Sg] nella soletta di base, dietro la faccia posteriore [Wand:del]",
    "Schnitt durch die Fussplatte, vor der Vorderseite der Wand":
        "[Schnitt:Sg] nella soletta di base, davanti alla faccia anteriore [Wand:del]",
    "Schnitt durch die Wand, über der Oberseite der Fussplatte":
        "[Schnitt:Sg] [Wand:nel], sopra la faccia superiore della soletta di base",
    "Statische Höhe, die Längseisen liegen aussen":
        "[statische Höhe:Sg], barre longitudinali all’esterno",
    "Was jenseits des Schnitts wirkt; positiv, wo es an der Lage «{lage}» zieht":
        "Ciò che agisce oltre [Schnitt:il]; positivo dove tende «{lage}»",
    "Zusammen dreht das Moment sein Vorzeichen: es zieht an der Lage «{lage}».":
        "In totale [Moment:il] cambia segno: tende «{lage}».",
    "aussen|laengseisen": "all’esterno",
    "innen|laengseisen": "all’interno",
    "begrenzt Risse aus Zwang": "limita [Riss:i] per [Zwängung:sg]",
    (
        "in Wand und Fussplatte auf jeder Seite dieselben; sie begrenzen Risse, die quer durch die"
        " Mauer laufen"):
        (
            "le stesse su ogni faccia [Wand:del] e della soletta di base; limitano [Riss:i] che "
            "attraversano il muro"),
    (
        "in der Regel mindestens erhöht aktiv, weil hinter der Mauer verdichtet wird ({stelle}); "
        "im Beton mit γ_G,Q"):
        (
            "di regola almeno attiva maggiorata, perché dietro il muro si compatta ({stelle}); "
            "[Beton:nel] con γ_G,Q"),
    "trägt den Boden auf der Platte hinter der Wand":
        "porta [Boden:il] sulla soletta dietro [Wand:il]",
    "trägt die Pressung unter der Platte vor der Wand":
        "porta la pressione sotto la soletta davanti [Wand:al]",
    "zieht am Fuss der Wand am meisten, dort drückt der Boden":
        "è più tesa al piede [Wand:del], dal lato dove spinge [Boden:il]",
    "{fall}, mit: {lasten}": "{fall}, con: {lasten}",
    "{fall}, ohne veränderliche lotrechte Last": "{fall}, senza [Last:sg] verticale variabile",
    (
        "{was}: die Stäbe liegen {s:.0f} mm auseinander, die Norm sieht höchstens {s_max:.0f} mm "
        "vor ({stelle})."):
        (
            "{was}: le barre distano {s:.0f} mm, [Norm:il] prevede al massimo {s_max:.0f} mm "
            "({stelle})."),
    "Überdeckung der Wand": "[Betonüberdeckung:Sg] [Wand:del]",
    "Überdeckung der Wand, vorn und hinten": "[Betonüberdeckung:Sg] [Wand:del], davanti e dietro",
    "Überdeckung der Fussplatte oben": "[Betonüberdeckung:Sg] della soletta di base in alto",
    "Überdeckung der Fussplatte unten": "[Betonüberdeckung:Sg] della soletta di base in basso",
    "Durchmesser der Längseisen": "Diametro delle barre longitudinali",
    "Teilung der Längseisen": "[Teilung:Sg] delle barre longitudinali",
    "Ø Wand hinten": "Ø [Wand:sg] dietro",
    "Teilung Wand hinten": "[Teilung:Sg] [Wand:sg] dietro",
    "Durchmesser der Bewehrung in der Wand hinten": "Diametro [Bewehrung:del] [Wand:del], dietro",
    "Teilung der Bewehrung in der Wand hinten": "[Teilung:Sg] [Bewehrung:del] [Wand:del], dietro",
    "Ø Wand vorn": "Ø [Wand:sg] davanti",
    "Teilung Wand vorn": "[Teilung:Sg] [Wand:sg] davanti",
    "Durchmesser der Bewehrung in der Wand vorn": "Diametro [Bewehrung:del] [Wand:del], davanti",
    "Teilung der Bewehrung in der Wand vorn": "[Teilung:Sg] [Bewehrung:del] [Wand:del], davanti",
    "Ø Platte oben": "Ø soletta in alto",
    "Teilung Platte oben": "[Teilung:Sg] soletta in alto",
    "Durchmesser der Bewehrung in der Fussplatte oben":
        "Diametro [Bewehrung:del] nella soletta di base in alto",
    "Teilung der Bewehrung in der Fussplatte oben":
        "[Teilung:Sg] [Bewehrung:del] nella soletta di base in alto",
    "Ø Platte unten": "Ø soletta in basso",
    "Teilung Platte unten": "[Teilung:Sg] soletta in basso",
    "Durchmesser der Bewehrung in der Fussplatte unten":
        "Diametro [Bewehrung:del] nella soletta di base in basso",
    "Teilung der Bewehrung in der Fussplatte unten":
        "[Teilung:Sg] [Bewehrung:del] nella soletta di base in basso",
    (
        "Die Fussplatte kragt vor und hinter der Wand aus. Von oben drücken ihr Gewicht, der "
        "Boden, die Auflast und am hinteren Ende der Erddruck lotrecht, von unten die Pressung und"
        " der Auftrieb. Gerechnet wird mit γ_G,sup = {sup:.2f} und γ_G,inf = {inf:.2f}, je mit und"
        " ohne jede veränderliche lotrechte Last mit γ_Q = {Q:.2f}. Waagrechte Kräfte in der "
        "Platte zählen nicht – nach Vorgabe, nicht nachgeschlagen."):
        (
            "La soletta di base sporge liberamente davanti e dietro [Wand:il]. Dall’alto agiscono "
            "il suo peso, [Boden:il], [Auflast:il] e, all’estremità posteriore, la parte verticale"
            " [Erddruck:del]; dal basso la pressione e la sottospinta. Si calcola con γ_G,sup = "
            "{sup:.2f} e γ_G,inf = {inf:.2f}, sempre con e senza ciascun [Last:sg] verticale "
            "variabile con γ_Q = {Q:.2f}. Le forze orizzontali nella soletta non contano – per "
            "impostazione, non verificato [Norm:nel]."),
    (
        "Die Wand kragt aus der Fussplatte aus. Auf ihre Rückseite wirkt der Erddruck für Beton "
        "und Gebrauch, von der Oberkante der Mauer an und parallel zum Gelände, dazu das Wasser "
        "hinten und was am Kopf wirkt. Boden und Wasser vor der Wand und ihre Normalkraft helfen "
        "und zählen nicht – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Wand:Il] si alza liberamente dalla soletta di base, in cui è incastrata. Sulla sua "
            "faccia posteriore agisce [Erddruck:il] per [Beton:il] e l’esercizio, dalla sommità "
            "del muro e parallelamente al terreno, più l’acqua dietro e ciò che agisce in testa. "
            "[Boden:Il] e l’acqua davanti [Wand:al] e il suo [Normalkraft:sg] aiutano e non "
            "contano – per impostazione, non verificato [Norm:nel]."),
    "Hier kragt nichts aus.": "Qui non sporge nulla.",
    "Pressung unter der Sohle, bemessen": "Pressione sotto [Fundamentsohle:il], con i coefficienti",
    "Ausladung der Rückseite nach unten": "Sporgenza della faccia posteriore verso il basso",
    "Ausladung der Vorderseite nach unten": "Sporgenza della faccia anteriore verso il basso",
    "Ausladung hinten": "Sporgenza posteriore",
    "Ausladung vorn": "Sporgenza anteriore",
    "Ausmitte in der Fuge": "[Ausmitte:Sg] nel giunto",
    "Beiwert der Reibung, Betonierfuge {flaeche}":
        "Coefficiente di attrito, giunto di ripresa {flaeche}",
    "Betonierfugen": "Giunti di ripresa",
    "Boden auf der Vorderseite": "[Boden:Sg] sulla faccia anteriore",
    "Breite der Mauer oben": "Larghezza del muro in alto",
    "Der Beton ist nicht nachbehandelt": "La superficie [Beton:del] resta senza trattamento",
    (
        "Der Boden auf einer geneigten Vorderseite zählt als Gewicht, über dem Grundwasser mit γ, "
        "darunter mit γ_g. Ein Gewicht im Abstand x von der Vorderkante dreht mit G · (B/2 − x) um"
        " die Mitte der Sohle."):
        (
            "[Boden:Il] su una faccia anteriore inclinata conta come peso, sopra [Grundwasser:il] "
            "con γ, sotto con γ_g. Un peso alla distanza x [Kante:dal] anteriore ruota con G · "
            "(B/2 − x) attorno al centro [Fundamentsohle:del]."),
    (
        "Der Erddruck wirkt direkt auf die Rückseite der Mauer, geneigt, wo sie es ist, mit der "
        "Reibung einer rauen Wand ({stelle})."):
        (
            "[Erddruck:Il] agisce direttamente sulla faccia posteriore del muro, inclinata dove lo"
            " è la faccia, con l’attrito di un muro ruvido ({stelle})."),
    "Dicke der Mauer in der Fuge": "Spessore del muro al giunto",
    "Die Ausmitte höchstens so gross, wie der Beton trägt":
        "[Ausmitte:Sg] al massimo quanto [Beton:il] può portare",
    "Die Fuge klafft höchstens bis zur Mitte": "Il giunto si apre al massimo fino a metà",
    (
        "Die Fugen, z ab der Oberkante: Dicke, Kräfte im Fall mit der grössten Ausmitte und die "
        "Ausmitte im Gebrauch"):
        (
            "I giunti, z dall’alto: spessore, forze nel caso con la massima [Ausmitte:sg] e "
            "[Ausmitte:sg] in esercizio"),
    "Die Oberfläche ist stark aufgeraut": "La superficie è fortemente irruvidita",
    "Die Resultierende verlässt die Fuge: nichts drückt sie zusammen.":
        "La risultante esce dal giunto: nulla lo comprime.",
    "Die Rückseite läuft mit a_H = {a_H:g} m so weit nach vorn, dass unten keine Breite bleibt.":
        (
            "Con a_H = {a_H:g} m la faccia posteriore avanza tanto che in basso non resta alcuna "
            "larghezza."),
    "Druck in der Fuge, hier positiv": "Compressione nel giunto, qui positiva",
    "Druckfestigkeit des unbewehrten Betons": "[Druckfestigkeit:Sg] [Beton:del] non armato",
    "Eine bewehrte Wand auf einer Fussplatte: der Boden auf der Platte hält sie.":
        "Un muro armato su una soletta di base: [Boden:il] sulla soletta lo trattiene.",
    "Eine dicke Mauer aus unbewehrtem Beton: ihr eigenes Gewicht hält sie.":
        "Un muro spesso in [Beton:sg] non armato: il suo stesso peso lo trattiene.",
    "Exzentrischer Druck in der Mauer": "Compressione eccentrica nel muro",
    "Für Grundbruch und Gleiten: das Gewicht günstig, ohne die veränderlichen lotrechten Lasten.":
        (
            "Per [Grundbruch:il] e [Gleiten:il]: il peso favorevole, senza [Last:i] verticali "
            "variabili."),
    (
        "Für Grundbruch und Gleiten: das Gewicht ungünstig, mit den veränderlichen lotrechten "
        "Lasten."):
        (
            "Per [Grundbruch:il] e [Gleiten:il]: il peso sfavorevole, con [Last:i] verticali "
            "variabili."),
    "Gedrückte Breite der Fuge": "Larghezza compressa del giunto",
    "Gewicht der Mauer": "Peso del muro",
    "Grenze der Ausmitte im Gebrauch": "Limite [Ausmitte:del] in esercizio",
    "Grösste Ausmitte, die der Beton trägt": "Massima [Ausmitte:sg] che [Beton:il] può portare",
    (
        "Im Gebrauch darf eine Fuge in der Mauer höchstens bis zur Mitte klaffen – nach Vorgabe, "
        "nicht nachgeschlagen: beim unbewehrten Beton ({stelle}) steht keine Grenze."):
        (
            "In esercizio un giunto nel muro può aprirsi al massimo fino a metà – secondo "
            "indicazione, non cercato nella fonte: per [Beton:il] non armato ({stelle}) non è dato"
            " alcun limite."),
    (
        "Im Gebrauch verschiebt sich die Mauer weniger, und hinter ihr wird verdichtet: dort gilt "
        "in der Regel mindestens der erhöhte aktive Erddruck ({stelle}). Mit ihm rechnet auch der "
        "Beton."):
        (
            "In esercizio il muro si sposta meno, e dietro di esso si compatta: lì vale di regola "
            "almeno [Erddruck:il] attiva maggiorata ({stelle}). Con essa si calcola anche "
            "[Beton:il]."),
    "Klaffende Fuge in der Mauer": "Giunto aperto nel muro",
    "Kräfte in der Mauer": "Forze nel muro",
    "Lastbeiwert der veränderlichen Lasten ausser dem Erddruck":
        "Coefficiente di [Last:sg] [Last:dei] variabili diversi [Erddruck:dal]",
    "Massgebend: {fall}.": "Determinante: {fall}.",
    "Mauer|koerper": "Muro",
    "Moment um die Mitte der Fuge, positiv nach vorn":
        "[Moment:Sg] attorno al centro del giunto, positivo in avanti",
    "Nicht gerechnet ist der Druck, den das Verdichten hinter der Mauer gibt ({stelle}).":
        "Non è calcolata la pressione dovuta alla compattazione dietro il muro ({stelle}).",
    "Normalkraft in der Fuge": "[Normalkraft:Sg] nel giunto",
    (
        "Ohne Bewehrung verteilt nichts die Risse aus Schwinden und Temperatur: Dilatationsfugen "
        "quer zur Mauer helfen ({stelle})."):
        (
            "Senza [Bewehrung:sg] nulla distribuisce [Riss:i] dovute [Schwinden:al] e alla "
            "temperatura: aiutano giunti di dilatazione trasversali al muro ({stelle})."),
    "Ohne Druck in der Fuge hebt die Mauer dort ab.":
        "Senza compressione nel giunto il muro lì si solleva.",
    "Raumlast des unbewehrten Betons": "Peso per volume [Beton:del] non armato",
    "Rückseite": "Faccia posteriore",
    "Schon mittig trägt der Beton die Normalkraft nicht.":
        "Anche se centrato, [Normalkraft:il] è troppo grande per [Beton:il].",
    (
        "So viel weiter hinten als oben steht die Rückseite an der Sohle; negativ, wo sich die "
        "Mauer an den Boden lehnt"):
        (
            "Di quanto la faccia posteriore sta più indietro alla base che in alto; negativo dove "
            "il muro si addossa [Boden:al]"),
    "So viel weiter vorn als oben steht die Vorderseite an der Sohle":
        "Di quanto la faccia anteriore sta più avanti alla base che in alto",
    "Tiefe der Fuge unter der Oberkante der Mauer":
        "Profondità del giunto sotto la sommità del muro",
    "Was über der Fuge wirkt, charakteristisch, und die Beiwerte":
        "Ciò che agisce sopra il giunto, caratteristico, e i coefficienti",
    "auf dem Gelände hinter der Mauer; über einer Fussplatte zählt q_Q nur, wo sie schadet":
        "sul terreno dietro il muro; sopra una soletta di base q_Q conta solo dove è sfavorevole",
    "der Erddruck wirkt direkt auf sie, mit der Reibung einer rauen Wand ({stelle})":
        (
            "[Erddruck:il] agisce direttamente su di essa, con l’attrito di un muro ruvido "
            "({stelle})"),
    "glatt|fuge": "liscio",
    "rau|fuge": "ruvido",
    "sehr glatt": "molto liscio",
    "verzahnt": "dentato",
    (
        "wie weit die Rückseite unten weiter hinten steht als oben; negativ lehnt sich die Mauer "
        "an den Boden, und der Erddruck wird kleiner"):
        (
            "di quanto la faccia posteriore sta più indietro in basso che in alto; se negativo, il"
            " muro si addossa [Boden:al] e [Erddruck:il] diminuisce"),
    (
        "wie weit die Vorderseite unten weiter vorn steht als oben: das hilft am meisten, weil es "
        "die Kante, um die die Mauer kippt, nach vorn rückt"):
        (
            "di quanto la faccia anteriore sta più avanti in basso che in alto: è ciò che aiuta di"
            " più, perché sposta in avanti [Kante:il] attorno a cui il muro si ribalta"),
    "{z:.2f} m unter der Oberkante der Mauer.": "{z:.2f} m sotto la sommità del muro.",
    "Abscheren in der Mauer": "[Schub:Sg] nel muro",
    "Gegen eine Schalung aus Stahl, Kunststoff oder behandeltem Holz betoniert":
        "Gettato contro una cassaforma in acciaio, plastica o [Holz:sg] trattato",
    "Schub gegen Widerstand der Fuge": "[Schub:Sg] contro [Widerstand:il] del giunto",
    "Schub in der Fuge": "[Schub:Sg] nel giunto",
    "Schubfestigkeit der Fuge": "[Scherfestigkeit:Sg] del giunto",
    "Schubnocken, mindestens 10 mm tief": "Denti profondi almeno 10 mm",
    (
        "Unbewehrter Beton passt für massive Teile, die vor allem Druck tragen, ohne wesentliches "
        "Erdbeben und ohne Zwang ({stelle}). Seine Zugfestigkeit zählt nicht."):
        (
            "[Beton:Il] non armato è adatto a elementi massicci soprattutto compressi, senza "
            "[Erdbeben:sg] rilevante e senza [Zwängung:sg] ({stelle}). [Zugfestigkeit:Il] non "
            "conta."),
    "Widerstand gegen Abscheren": "[Widerstand:Sg] del giunto [Schub:al]",
    "wo eine Etappe auf der andern steht: je rauer, desto mehr Schub trägt die Fuge ({stelle})":
        (
            "dove una tappa di getto poggia su un’altra: più il giunto è ruvido, meglio porta "
            "[Schub:il] ({stelle})"),
    (
        "Der Beton zieht nicht: die Druckzone liegt mitten um die Resultierende und ist d − 2·|e| "
        "breit. Mit ihrer vollen Festigkeit folgt daraus die grösste Ausmitte."):
        (
            "[Beton:Il] non porta trazione: [Druckzone:il] è centrata sulla risultante ed è larga "
            "d − 2·|e|. Con la sua piena [Druckfestigkeit:sg] ne segue la massima [Ausmitte:sg]."),
    "Beiwert der Haftung, Betonierfuge {flaeche}":
        "Coefficiente di adesione, giunto di ripresa {flaeche}",
    (
        "Geschnitten in {n} waagrechten Fugen gleichen Abstands, die unterste an der Sohle; hier "
        "die massgebende."):
        (
            "Esaminato in {n} giunti equidistanti e orizzontali, il più basso alla base; qui "
            "quello determinante."),
    (
        "Geschnitten wird in {n} waagrechten Fugen gleichen Abstands. Über jeder wirkt, was an der"
        " Sohle auf die ganze Mauer wirkt, mit dem Erddruck für Beton und Gebrauch; auch in die "
        "Fuge drückt das Wasser. Gerechnet wird mit γ_G,sup = {sup:.2f} und γ_G,inf = {inf:.2f}, "
        "je mit und ohne die veränderliche Normalkraft am Kopf mit γ_Q = {Q:.2f} – nach Vorgabe, "
        "nicht nachgeschlagen."):
        (
            "Il muro si esamina in {n} giunti equidistanti e orizzontali. Sopra ciascuno agisce "
            "ciò che agisce alla base su tutto il muro, con [Erddruck:il] per [Beton:il] e "
            "l’esercizio; l’acqua preme anche nel giunto. Si calcola con γ_G,sup = {sup:.2f} e "
            "γ_G,inf = {inf:.2f}, sia con sia senza [Normalkraft:il] variabile in testa con γ_Q = "
            "{Q:.2f} – secondo indicazione, non cercato nella fonte."),
}
