# Die Sätze aus opencivil/spannungsanalyse/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Aus Randdehnungen": "[Dehnung:Dai] [Rand:ai]",
    "Dehnung {paar.bezugsort} ohne Normalkraft, unter dem festen Moment":
        "[Dehnung:Sg] {paar.bezugsort} senza [Normalkraft:sg], sotto [Moment:il] fisso",
    (
        "Die Nulllinie ist um {winkel}° gegen die Achse der Biegung gedreht, im Gegenuhrzeigersinn"
        " positiv: so bleibt kein Moment um die andere Achse. Das Bild zeigt den Schnitt senkrecht"
        " zu ihr, Krümmung und Tiefe gelten in dieser Richtung."):
        (
            "[Nulllinie:Il] è ruotato di {winkel}° rispetto [Achse:al] di [Biegung:sg], positivo "
            "in senso antiorario: così non rimane alcun [Moment:sg] attorno all’altro [Achse:sg]. "
            "La figura mostra [Schnitt:il] perpendicolare a esso; [Krümmung:il] e la profondità "
            "valgono in questa direzione."),
    "Ende": "Fine",
    "Fliessbeginn": "Inizio dello snervamento",
    (
        "Mit der {block}·x-Vereinfachung trägt der Beton unter {rest:.2f}·ε_c2d nichts: über dem "
        "Riss ist die Linie weicher als der Querschnitt, ihr Ende ist der Widerstand der "
        "Vereinfachung. Die Kriechzahl wirkt bei ihr nur auf den ungerissenen Teil."):
        (
            "Con la semplificazione {block}·x [Beton:il] non porta nulla al di sotto di "
            "{rest:.2f}·ε_c2d: oltre la fessurazione la curva è più cedevole [Querschnitt:del], e "
            "la sua fine è [Widerstand:il] della semplificazione. [Kriechzahl:Il] agisce in tal "
            "caso solo sulla parte non fessurata."),
    "Moment für E_eq, {name}": "[Moment:Sg] per E_eq, {name}",
    "Normalkraft für E_eq, {name}": "[Normalkraft:Sg] per E_eq, {name}",
    "auf halber Höhe": "a metà altezza",
    "im Schwerpunkt": "[Schwerpunkt:nel]",
    "Äquivalenter E-Modul": "[Elastizitätsmodul:Sg] equivalente",
    "Äquivalenter E-Modul über dem Moment":
        "[Elastizitätsmodul:Sg] equivalente in funzione [Moment:del]",
    "Äquivalenter E-Modul über der Normalkraft":
        "[Elastizitätsmodul:Sg] equivalente in funzione [Normalkraft:del]",
    (
        "Der Fliessbeginn ist der Punkt, an dem die am stärksten gezogene Lage die Fliessdehnung "
        "erreicht. Danach wächst die Kraft nur noch wenig: die Druckzone wird kleiner, der "
        "Hebelarm grösser, und der Beton füllt sein Gesetz, bis eine Grenzdehnung erreicht ist. Im"
        " Bild heisst die Kraft beim Fliessbeginn M_y bzw. N_y, am Ende M_Rd bzw. N_Rd – mit "
        "charakteristischen Werten Rk statt Rd. Das Ende ist der Widerstand der Tragsicherheit, "
        "wenn sie dieselbe Rechenwahl trifft."):
        (
            "L’inizio dello snervamento è il punto in cui lo strato più teso raggiunge "
            "[Fliessdehnung:il]. In seguito la forza cresce solo di poco: [Druckzone:il] diventa "
            "più piccola, [Hebelarm:il] più grande, e [Beton:il] sfrutta il suo "
            "[Werkstoffgesetz:sg] finché si raggiunge una [Dehnung:sg] limite. Nella figura la "
            "forza all’inizio dello snervamento si chiama M_y o N_y, alla fine M_Rd o N_Rd – con "
            "[charakteristischer Wert:i] Rk invece di Rd. La fine è [Widerstand:il] "
            "[Tragsicherheit:del] quando questa usa le stesse opzioni di [Berechnung:sg]."),
    (
        "E_eq: der E-Modul, den der reine Betonquerschnitt – ungerissen, ohne Stahl, elastisch – "
        "bräuchte, um sich gleich stark zu verformen; gezählt ab dem Zustand ohne laufende Kraft."):
        (
            "E_eq: il modulo E di cui avrebbe bisogno [Querschnitt:il] di solo [Beton:sg] – non "
            "fessurata, senza acciaio, elastica – per deformarsi altrettanto; contato a partire "
            "dallo stato senza la forza corrente."),
    "Platte «{self.platte.name}»": "[Platte:Sg] «{self.platte.name}»",
    "{name} bei {wert} ‰": "{name} a {wert} ‰",
    "Abstand des gedrückten Rands vom Schwerpunkt, negativ":
        "Distanza [Rand:del] compresso [Schwerpunkt:dal], negativa",
    "Abstand des oberen Rands vom Schwerpunkt": "Distanza [Rand:del] superiore [Schwerpunkt:dal]",
    (
        "Am Ende ist die Nulllinie um ϑ gegen die Achse der Biegung gedreht, im Gegenuhrzeigersinn"
        " positiv: so bleibt kein Moment um die andere Achse. Die Randdehnungen gelten senkrecht "
        "zu ihr, über die Tiefe h_ϑ des Querschnitts in dieser Richtung."):
        (
            "Alla fine [Nulllinie:il] è ruotato di ϑ rispetto [Achse:al] di [Biegung:sg], positivo"
            " in senso antiorario: così non resta alcun [Moment:sg] attorno all’altro [Achse:sg]. "
            "Le [Dehnung:pl] di [Rand:sg] valgono perpendicolarmente a esso, sulla profondità h_ϑ "
            "[Querschnitt:del] in questa direzione."),
    "Ausdehnung des Betons in Zugrichtung": "Estensione [Beton:del] nella direzione della trazione",
    "Ausdehnung des Betons quer zur Zugrichtung":
        "Estensione [Beton:del] trasversalmente alla direzione della trazione",
    "Ausdehnung des Querschnitts in Zugrichtung":
        "Estensione [Querschnitt:del] nella direzione della trazione",
    "Beiwert für die Tiefe in Biegerichtung":
        "Coefficiente per la profondità nella direzione [Biegung:del]",
    "Beiwert für die rissaktive Dicke": "Coefficiente per lo spessore attivo alla fessurazione",
    "Bis zum Bruch fliesst kein Stahl: der Beton versagt zuerst.":
        "Nessun acciaio snerva fino [Bruch:al]: [Beton:il] cede per primo.",
    "Bis zum Bruch fliesst keine Faser: der Querschnitt bleibt linear, bis er bricht.":
        "Nessuna fibra snerva fino [Bruch:al]: [Querschnitt:il] resta lineare finché si rompe.",
    "Bruttoquerschnitt: Fläche": "[Querschnitt:Sg] lorda: area",
    "Bruttoquerschnitt: Trägheitsmoment": "[Querschnitt:Sg] lorda: [Trägheitsmoment:sg]",
    "Das Holz rechnet immer mit Bemessungswerten.": "[Holz:Il] usa sempre [Bemessungswert:pl].",
    "Das Moment liegt nicht über dem Rissmoment: der Querschnitt gilt ungerissen.":
        "[Moment:Il] non supera [Rissmoment:il]: [Querschnitt:il] è considerata non fessurata.",
    "Das Moment liegt über dem Rissmoment: der Querschnitt gilt gerissen.":
        "[Moment:Il] supera [Rissmoment:il]: [Querschnitt:il] è considerata fessurata.",
    (
        "Das Moment um die andere Achse, das ein unsymmetrischer Querschnitt dabei weckt, zählt "
        "nicht."):
        (
            "[Moment:Il] attorno all’altro [Achse:sg] che genera [Querschnitt:un] asimmetrica non "
            "conta."),
    "Dehnung bei Fliessbeginn": "[Dehnung:Sg] all’inizio dello snervamento",
    "Dehnung bei Fliessbeginn, {name}": "[Dehnung:Sg] all’inizio dello snervamento, {name}",
    (
        "Der Fliessbeginn ist der Punkt, an dem die erste Faser ihren elastischen Bereich "
        "verlässt: Baustahl auf Zug oder Druck, Holz auf Druck. Danach wächst die Kraft nur noch "
        "wenig, bis eine Grenzdehnung erreicht ist. Im Bild heisst die Kraft beim Fliessbeginn M_y"
        " bzw. N_y, am Ende M_Rd bzw. N_Rd – mit charakteristischen Werten Rk statt Rd."):
        (
            "L’inizio dello snervamento è il punto in cui la prima fibra lascia il suo campo "
            "elastico: [Baustahl:il] a trazione o a compressione, [Holz:il] a compressione. Poi la"
            " forza cresce solo di poco, finché è raggiunta una [Dehnung:sg] ultima. Nel grafico "
            "la forza all’inizio dello snervamento si chiama M_y o N_y, alla fine M_Rd o N_Rd – "
            "con [charakteristischer Wert:pl] Rk invece di Rd."),
    "Der Querschnitt hat keine Bewehrung – ohne sie gibt es nichts zum Auswerten.":
        "[Querschnitt:Il] non ha [Bewehrung:sg] – senza di essa non c’è nulla da valutare.",
    (
        "Der Spannungsblock ist ein Modell für den Bruch: unter (1 − 0.85)·ε_c2d trägt der Beton "
        "darin nichts. Über dem Riss ist die Linie mit ihm darum weicher als der Querschnitt; ihr "
        "Ende ist der Widerstand der 0.85·x-Vereinfachung. Ein Modul hängt an ihm nicht: die "
        "Kriechzahl wirkt nur auf den ungerissenen Teil."):
        (
            "[Spannungsblock:Il] è una schematizzazione per [Bruch:il]: sotto (1 − 0.85)·ε_c2d "
            "[Beton:il] non vi porta nulla. Oltre [Riss:il], la linea che lo usa è quindi più "
            "cedevole [Querschnitt:del]; la sua fine è [Widerstand:il] della semplificazione "
            "0.85·x. Nessun modulo ne dipende: [Kriechzahl:il] agisce solo sulla parte non "
            "fessurata."),
    (
        "Der Streifen b ist keine Abmessung der Platte: in ihrer Ebene ist sie unbegrenzt. Darum "
        "ist t = h."):
        (
            "La striscia b non è una dimensione [Platte:del]: lateralmente è illimitata. Perciò t "
            "= h."),
    (
        "Der reine Betonquerschnitt ist der Bruttoquerschnitt, um die Achse der Biegung: I_c = "
        "{zeichen}."):
        (
            "[Querschnitt:Il] di solo [Beton:sg] è [Querschnitt:il] lorda, attorno [Achse:al] di "
            "[Biegung:sg]: I_c = {zeichen}."),
    (
        "Der reine Betonquerschnitt ist der Bruttoquerschnitt. Unter reiner Biegung kippt auch "
        "seine Nulllinie, und senkrecht zur Achse der Biegung krümmt er sich darum stärker, als I "
        "allein sagt: wie ein Querschnitt mit I_c. Sonst zeigte ein ungerissener unsymmetrischer "
        "Querschnitt schon seiner Form wegen einen kleineren Modul."):
        (
            "[Querschnitt:Il] di solo [Beton:sg] è [Querschnitt:il] lorda. Sotto [Biegung:sg] pura"
            " anche il suo [Nulllinie:sg] si inclina, e perpendicolarmente [Achse:al] di "
            "[Biegung:sg] essa si curva quindi più di quanto dica I da solo: come [Querschnitt:un]"
            " con I_c. Altrimenti [Querschnitt:un] non fessurata asimmetrica mostrerebbe un modulo"
            " minore già per la sua forma."),
    "Der reine Betonquerschnitt ist der Bruttoquerschnitt: A_c = {zeichen}.":
        "[Querschnitt:Il] di solo [Beton:sg] è [Querschnitt:il] lorda: A_c = {zeichen}.",
    (
        "Der äquivalente E-Modul eines Stabs: der Modul, den ein reiner, ungerissener "
        "Betonquerschnitt bräuchte, um sich unter dem Moment gleich stark zu krümmen wie der "
        "bewehrte. An derselben Stelle wie die Linie M–E_eq der Spannung-Dehnung-Analyse: "
        "ungerissen bis zum Rissmoment, darüber gerissen, gezählt ab der Krümmung ohne Moment. Er "
        "gilt für EA und EI jedes Stabs mit diesem Querschnitt und seinem Material."):
        (
            "Il modulo E equivalente di un’[Stab:sg]: il modulo di cui avrebbe bisogno "
            "[Querschnitt:un] di solo [Beton:sg], non fessurata, per curvarsi sotto [Moment:il] "
            "quanto quella armata. Nello stesso punto della linea M–E_eq dell’analisi "
            "[Spannung:sg]-[Dehnung:sg]: non fessurata fino [Rissmoment:al], fessurata oltre, "
            "contata dalla [Krümmung:sg] senza [Moment:sg]. Vale per EA ed EI di ogni [Stab:sg] "
            "con questa [Querschnitt:sg] e il suo [Material:sg]."),
    (
        "Der äquivalente E-Modul ist der Modul, den derselbe Querschnitt bräuchte, um sich unter "
        "der laufenden Kraft linear-elastisch gleich stark zu verformen. Solange keine Faser "
        "fliesst, ist es {text}."):
        (
            "Il modulo E equivalente è il modulo di cui la stessa [Querschnitt:sg] avrebbe bisogno"
            " per deformarsi altrettanto, in modo lineare elastico, sotto la forza variabile. "
            "Finché nessuna fibra snerva, vale {text}."),
    (
        "Der äquivalente E-Modul ist der Modul, den ein reiner Betonquerschnitt bräuchte – "
        "ungerissen, ohne Stahl, elastisch –, um sich unter der laufenden Kraft gleich stark zu "
        "verformen wie der bewehrte Querschnitt."):
        (
            "Il modulo E equivalente è il modulo di cui avrebbe bisogno [Querschnitt:un] di solo "
            "[Beton:sg] – non fessurata, senza acciaio, elastica – per deformarsi sotto la forza "
            "variabile quanto [Querschnitt:il] armata."),
    "Der äquivalente Modul an den Ecken der Linie": "Il modulo equivalente nei vertici della linea",
    (
        "Die Linie endet bei der grössten Verformung, zu der es noch ein Gleichgewicht gibt – dort"
        " erreicht die erste Faser die Grenze ihres Gesetzes, wie oben angegeben."):
        (
            "La linea termina alla massima [Verformung:sg] per cui esiste ancora un "
            "[Gleichgewicht:sg] – lì la prima fibra raggiunge il limite del suo legame, come "
            "indicato sopra."),
    (
        "Die Nulllinie bleibt parallel zur Achse der Biegung: gezogen wird der Rand {unten}, "
        "gedrückt der Rand {oben}."):
        (
            "[Nulllinie:Il] resta parallelo [Achse:al] di [Biegung:sg]: [Rand:il] {unten} è teso, "
            "[Rand:il] {oben} compresso."),
    "E-Modul, {name}": "Modulo E, {name}",
    "E-Modul, «{name}» (E_eq)": "Modulo E, «{name}» (E_eq)",
    (
        "E_eq: der E-Modul, den derselbe Querschnitt linear-elastisch bräuchte, um sich gleich "
        "stark zu verformen; gezählt ab dem Zustand ohne laufende Kraft. Solange keine Faser "
        "fliesst, ist es {text}."):
        (
            "E_eq: il modulo E di cui la stessa [Querschnitt:sg] avrebbe bisogno, in modo lineare "
            "elastico, per deformarsi altrettanto; contato dallo stato senza la forza variabile. "
            "Finché nessuna fibra snerva, vale {text}."),
    (
        "Eine Spannung-Dehnung-Analyse hält nichts gegen etwas: sie zeigt, was der Querschnitt "
        "tut. Gerechnet wird mit dem Faserintegral der Nachweise und mit den Werkstoffgesetzen, "
        "die die Analyse wählt."):
        (
            "Un’analisi [Spannung:sg]-[Dehnung:sg] non confronta nulla con nulla: mostra ciò che "
            "fa [Querschnitt:il]. Usa l’integrazione per fibre delle [Nachweis:pl] e i "
            "[Werkstoffgesetz:pl] scelti dall’analisi."),
    "Fläche des Querschnitts": "Area [Querschnitt:del]",
    "Gerissen (Zustand II)": "Fessurato (stato II)",
    (
        "Gezählt wird ab dem Zustand ohne laufende Kraft: was die festgehaltene Kraft allein "
        "verformt, kann ein solcher Querschnitt nicht abbilden. Ist sie null, ist es genau M = "
        "E·I·χ bzw. N = E·A·ε."):
        (
            "Si conta dallo stato senza la forza variabile: ciò che la forza mantenuta deforma da "
            "sola non può essere rappresentato da una tale [Querschnitt:sg]. Se è nulla, è "
            "esattamente M = E·I·χ o N = E·A·ε."),
    "Grenzdehnungen am Ende der Linie": "[Dehnung:Pl] ultime alla fine della linea",
    "Grösste Dehnung auf halber Höhe": "Massima [Dehnung:sg] a metà altezza",
    "Grösste Dehnung im Schwerpunkt": "Massima [Dehnung:sg] [Schwerpunkt:nel]",
    "Grösste Krümmung": "Massima [Krümmung:sg]",
    "In {richtung} liegt keine Bewehrung – ohne sie gibt es keinen Querschnitt zum Auswerten.":
        (
            "In {richtung} non c’è [Bewehrung:sg] – senza di essa non c’è [Querschnitt:sg] da "
            "valutare."),
    "Kein E_eq: {grund}": "Nessun E_eq: {grund}",
    (
        "Keine Faser fliesst: das Holz rechnet linear bis zum Bruch, und die Linie bleibt gerade "
        "bis zu ihrem Ende."):
        (
            "Nessuna fibra snerva: [Holz:il] è lineare fino [Bruch:al], e la linea resta retta "
            "fino alla sua fine."),
    "Krümmung bei M": "[Krümmung:Sg] con M",
    "Krümmung ohne Moment": "[Krümmung:Sg] senza [Moment:sg]",
    "Krümmung ohne Moment, unter der festen Normalkraft":
        "[Krümmung:Sg] senza [Moment:sg], sotto [Normalkraft:il] fisso",
    "Massgebend: {grenze}.": "Determinante: {grenze}.",
    "Mit charakteristischen Werten: f_ck statt f_cd, f_yk statt f_yd.":
        "Con [charakteristischer Wert:pl]: f_ck invece di f_cd, f_yk invece di f_yd.",
    "Mit charakteristischen Werten: f_y statt f_yd.":
        "Con [charakteristischer Wert:pl]: f_y invece di f_yd.",
    (
        "Mit gemischten Werten: jeder Baustahl rechnet mit seinem Wertesatz, wie gewählt. Ein "
        "Widerstand heisst darum weder Rd noch Rk, sondern schlicht R."):
        (
            "Con valori misti: ogni [Baustahl:sg] usa il proprio insieme di valori, come scelto. "
            "[Widerstand:Un] non si chiama quindi né Rd né Rk, ma semplicemente R."),
    (
        "Mit gemischten Werten: jeder Baustoff rechnet mit seinem Wertesatz, wie gewählt. Ein "
        "Widerstand heisst darum weder Rd noch Rk, sondern schlicht R."):
        (
            "Con valori misti: ogni [Material:sg] usa il proprio insieme di valori, come scelto. "
            "[Widerstand:Un] non si chiama quindi né Rd né Rk, ma semplicemente R."),
    "Moment für E_eq, «{name}»": "[Moment:Sg] per E_eq, «{name}»",
    "Neigung der Nulllinie am Ende": "Inclinazione [Nulllinie:del] alla fine",
    "Normalkraft für E_eq, «{name}»": "[Normalkraft:Sg] per E_eq, «{name}»",
    "Reiner Betonquerschnitt": "[Querschnitt:Sg] di solo [Beton:sg]",
    "Rissmoment bei der Normalkraft": "[Rissmoment:Sg] con [Normalkraft:il]",
    "Rissmoment bei dieser Normalkraft": "[Rissmoment:Sg] con questo [Normalkraft:sg]",
    "Rissnormalkraft beim Moment": "[Normalkraft:Sg] di fessurazione con [Moment:il]",
    (
        "Schon ohne Moment gibt es keine Gleichgewichtslage – die Normalkraft allein übersteigt, "
        "was der Querschnitt aufnimmt."):
        (
            "Già senza [Moment:sg] non c’è una posizione di [Gleichgewicht:sg] – [Normalkraft:il] "
            "da solo supera ciò che [Querschnitt:il] riprende."),
    (
        "Schon ohne Normalkraft gibt es keine Gleichgewichtslage – das Moment allein übersteigt, "
        "was der Querschnitt aufnimmt."):
        (
            "Già senza [Normalkraft:sg] non c’è una posizione di [Gleichgewicht:sg] – [Moment:il] "
            "da solo supera ciò che [Querschnitt:il] riprende."),
    "Schon unter der festgehaltenen Kraft allein fliesst der Querschnitt.":
        "[Querschnitt:Il] snerva già sotto la sola forza mantenuta.",
    "Tiefe des Querschnitts senkrecht zur Nulllinie":
        "Profondità [Querschnitt:del] perpendicolare [Nulllinie:al]",
    "Trägheitsmoment des Querschnitts": "[Trägheitsmoment:Sg] [Querschnitt:del]",
    "Trägheitsmoment unter reiner Biegung": "[Trägheitsmoment:Sg] sotto [Biegung:sg] pura",
    "Ungerissen (Zustand I)": "Non fessurato (stato I)",
    (
        "Unter reiner Biegung kippt die Nulllinie, und senkrecht zur Achse der Biegung krümmt sich"
        " der Querschnitt darum stärker, als I allein sagt: wie einer mit I_red. Sonst zeigte ein "
        "unsymmetrischer Querschnitt schon seiner Form wegen einen kleineren Modul."):
        (
            "Sotto [Biegung:sg] pura [Nulllinie:il] si inclina, e perpendicolarmente [Achse:al] di"
            " [Biegung:sg] [Querschnitt:il] si curva quindi più di quanto dica I da solo: come una"
            " con I_red. Altrimenti [Querschnitt:un] asimmetrica mostrerebbe un modulo minore già "
            "per la sua forma."),
    "Werkstoffgesetz {name}": "[Werkstoffgesetz:Sg] {name}",
    "Widerstandsmoment zum gezogenen Rand": "[Widerstandsmoment:Sg] rispetto [Rand:al] teso",
    (
        "Zu dieser Kombination gibt es keine Gleichgewichtslage: der Querschnitt nimmt sie nicht "
        "auf."):
        (
            "Per questa combinazione non c’è una posizione di [Gleichgewicht:sg]: [Querschnitt:il]"
            " non la riprende."),
    "aus dem Moment allein": "dovuta [Moment:al] solo",
    (
        "bei diesem Moment gibt es keine Gleichgewichtslage – es übersteigt den Biegewiderstand "
        "bei dieser Normalkraft."):
        (
            "con questo [Moment:sg] non c’è una posizione di [Gleichgewicht:sg] – supera "
            "[Biegewiderstand:il] con questo [Normalkraft:sg]."),
    "bei einer Platte zieht das Moment für E_eq unten – ein negatives Moment hat keines.":
        (
            "per una [Platte:sg] [Moment:il] per E_eq tende in basso – [Moment:un] negativo non ne"
            " ha."),
    "das gibt es bisher nur für einen {stahlbeton}, und «{name}» ist ein {bauweise}.":
        "per ora esiste solo per {stahlbeton}, e «{name}» è {bauweise}.",
    "der Querschnitt hat keine Bewehrung – ohne sie gibt es keine Momenten-Krümmungs-Linie.":
        (
            "[Querschnitt:il] non ha [Bewehrung:sg] – senza di essa non c’è una linea "
            "[Moment:sg]-[Krümmung:sg]."),
    "die Dicke der Platte": "lo spessore [Platte:del]",
    "gerissen, beim Riss": "fessurato, alla fessurazione",
    "in x-Richtung liegt keine Bewehrung – ohne sie gibt es keine Momenten-Krümmungs-Linie.":
        (
            "non c’è [Bewehrung:sg] in direzione x – senza di essa non c’è una linea "
            "[Moment:sg]-[Krümmung:sg]."),
    "reiner Betonquerschnitt": "[Querschnitt:sg] di solo [Beton:sg]",
    (
        "schon ohne Moment gibt es keine Gleichgewichtslage – die Normalkraft allein übersteigt, "
        "was der Querschnitt aufnimmt."):
        (
            "già senza [Moment:sg] non c’è una posizione di [Gleichgewicht:sg] – [Normalkraft:il] "
            "da solo supera ciò che [Querschnitt:il] riprende."),
    "ungerissen, beim Riss": "non fessurato, alla fessurazione",
    "unter diesem Moment krümmt sich der Querschnitt nicht.":
        "sotto questo [Moment:sg] [Querschnitt:il] non si curva.",
    "x-Richtung, Zug unten": "direzione x, trazione in basso",
    "{name} bei {eps}, gilt ab {grenze}": "{name} a {eps}, valido da {grenze}",
    "{name} bei {eps}, gilt bis {grenze}": "{name} a {eps}, valido fino a {grenze}",
    "{quelle}, {seite}, {wahl}.": "{quelle}, {seite}, {wahl}.",
    "Äquivalenter E-Modul, «{name}»": "Modulo E equivalente, «{name}»",
    (
        "Am Bruttoquerschnitt reisst der gezogene Rand, wenn N/A + M/W = f_ct,eff; W gehört zu "
        "diesem Rand, v_z ist sein Abstand vom Schwerpunkt."):
        (
            "[Querschnitt:Sul] lorda, si forma [Riss:un] [Rand:al] teso quando N/A + M/W = "
            "f_ct,eff; W appartiene a questo [Rand:sg], v_z è la sua distanza [Schwerpunkt:dal]."),
    (
        "Das Rissmoment liegt über dem Biegewiderstand: bis zum Bruch bleibt der Querschnitt "
        "ungerissen, und reisst er, trägt er das Rissmoment nicht. Bei N = 0 prüft genau das der "
        "Nachweis gegen sprödes Versagen."):
        (
            "[Rissmoment:Il] supera [Biegewiderstand:il]: fino [Bruch:al] [Querschnitt:il] resta "
            "non fessurata, e appena si forma [Riss:un] non porta [Rissmoment:il]. Con N = 0 è "
            "esattamente ciò che controlla [Nachweis:il] contro [Bruch:il] fragile."),
    (
        "Den gerissenen Teil rechnet die Linie über die Verformung, nicht über die Kraft: zu jeder"
        " Krümmung (bei der N-ε-Linie: zu jeder Dehnung) wird die Ebene gesucht, die die "
        "festgehaltene Grösse trägt. Sie endet bei der grössten Verformung, zu der es noch ein "
        "Gleichgewicht gibt – dort ist die erste Grenzdehnung erreicht. Es sind dieselben Grenzen "
        "wie im Dehnungsfächer der genauen M-N-Linie."):
        (
            "La linea calcola la parte fessurata tramite [Verformung:il], non tramite la forza: "
            "per ogni [Krümmung:sg] (per la linea N-ε: per ogni [Dehnung:sg]) si cerca la "
            "distribuzione delle [Dehnung:pl] che porta la grandezza mantenuta. Termina alla "
            "massima [Verformung:sg] per cui esiste ancora un [Gleichgewicht:sg] – lì è raggiunta "
            "la prima [Dehnung:sg] ultima. Sono gli stessi limiti dei campi di [Dehnung:sg] della "
            "linea M-N esatta."),
    "Der Stahl fliesst schon, wenn der Querschnitt reisst.":
        "L’acciaio snerva già quando si forma la prima [Riss:sg] [Querschnitt:nel].",
    (
        "Die Betone rechnen je mit ihrer Rechenart; gezeigt ist das Gesetz des Betons, der zuerst "
        "reisst."):
        (
            "Ogni [Beton:sg] calcola con la propria modalità; è mostrato il legame [Beton:del] in "
            "cui si forma la prima [Riss:sg]."),
    (
        "Die Ebene liegt ausserhalb dessen, wofür die Werkstoffgesetze gelten: {grenzen}. Jenseits"
        " davon geben sie null zurück, und die Spannungen unten sind keine Aussage mehr."):
        (
            "La distribuzione delle [Dehnung:pl] si trova fuori dal campo di validità dei "
            "[Werkstoffgesetz:pl]: {grenzen}. Oltre, restituiscono zero, e le [Spannung:pl] qui "
            "sotto non hanno più significato."),
    (
        "Die Rissnormalkraft liegt über dem Zugwiderstand: bis zum Bruch bleibt der Querschnitt "
        "ungerissen, und reisst er, trägt er die Rissnormalkraft nicht."):
        (
            "[Normalkraft:Il] di fessurazione supera [Widerstand:il] a trazione: fino [Bruch:al] "
            "[Querschnitt:il] resta non fessurata, e appena si forma [Riss:un] non porta "
            "[Normalkraft:il] di fessurazione."),
    (
        "Ohne Beton reisst der Querschnitt nicht: er hat einen Zustand, und die Linie läuft von "
        "Anfang an über die Verformung. Zu jeder Krümmung (bei der N-ε-Linie: zu jeder Dehnung) "
        "wird die Ebene gesucht, die die festgehaltene Grösse trägt."):
        (
            "Senza [Beton:sg] [Querschnitt:nel] non si forma [Riss:nessun]: ha un solo stato, e la"
            " linea procede fin dall’inizio tramite [Verformung:il]. Per ogni [Krümmung:sg] (per "
            "la linea N-ε: per ogni [Dehnung:sg]) si cerca la distribuzione delle [Dehnung:pl] che"
            " porta la grandezza mantenuta."),
    "Schon das Moment allein reisst den Querschnitt auf: die ganze Linie gilt gerissen.":
        (
            "Già [Moment:il] da solo provoca [Riss:un] [Querschnitt:nel]: tutta la linea è "
            "considerata fessurata."),
    (
        "Schon die Vorspannung, mit dem Moment, reisst den Querschnitt auf: die ganze Linie gilt "
        "gerissen."):
        (
            "Già [Vorspannung:il], con [Moment:il], provoca [Riss:un] [Querschnitt:nel]: tutta la "
            "linea è considerata fessurata."),
    (
        "Schon die Vorspannung, mit der Normalkraft, reisst den Querschnitt auf: die ganze Linie "
        "gilt gerissen."):
        (
            "Già [Vorspannung:il], con [Normalkraft:il], provoca [Riss:un] [Querschnitt:nel]: "
            "tutta la linea è considerata fessurata."),
    "Schon die Zugkraft allein reisst den Querschnitt auf: die ganze Linie gilt gerissen.":
        (
            "Già [Zugkraft:il] da sola provoca [Riss:un] [Querschnitt:nel]: tutta la linea è "
            "considerata fessurata."),
    "Spannung aus dem Moment an der Ecke, die zuerst reisst":
        "[Spannung:Sg] dovuta [Moment:al] nel vertice in cui si forma la prima [Riss:sg]",
    (
        "Ungerissen (Zustand I) trägt der Beton Druck und Zug, linear mit E_c,eff – bis zum Riss: "
        "wo der Querschnitt reisst, sagt die Rissbedingung am Bruttoquerschnitt, und nur dort "
        "zählt die Zugfestigkeit. Darüber gilt der ungerissene Zustand nicht mehr, auch nicht zum "
        "Vergleich. Gerissen (Zustand II) trägt der Beton keinen Zug, und im Druck gilt das Gesetz"
        " der gewählten Rechenart."):
        (
            "Non fessurato (stato I) [Beton:il] porta compressione e trazione, linearmente con "
            "E_c,eff – fino [Riss:al]: dove si forma [Riss:il] [Querschnitt:nel] lo dice la "
            "condizione di fessurazione [Querschnitt:sul] lorda, e solo lì conta "
            "[Zugfestigkeit:il]. Oltre, lo stato non fessurato non vale più, neppure per "
            "confronto. Fessurato (stato II) [Beton:il] non porta trazione, e a compressione vale "
            "il legame della modalità di [Berechnung:sg] scelta."),
    (
        "Unter 1 rechnet die Parabel k_σ nicht: dort hätte ihr Nenner im ansteigenden Ast eine "
        "Nullstelle. So weit kommt es mit dem kriechweichen Modul und charakteristischen Werten; "
        "mit k_σ = 1 ist der Beton bis f_c bei ε_c1d linear."):
        (
            "Sotto 1 la parabola k_σ non calcola: il suo denominatore avrebbe uno zero nel ramo "
            "crescente. Ciò accade con il modulo ridotto [Kriechzahl:dal] e [charakteristischer "
            "Wert:pl]; con k_σ = 1 [Beton:il] è lineare fino a f_c per ε_c1d."),
    (
        "Unter reiner Biegung kippt die Nulllinie, bis kein Moment um die andere Achse bleibt. Am "
        "ungerissenen Bruttoquerschnitt hängt die Spannung dann auch vom Deviationsmoment I_yz ab,"
        " und es reisst die Ecke zuerst, die ihre Zugfestigkeit zuerst erreicht – bei einem "
        "unsymmetrischen Querschnitt eine Ecke, nicht der ganze Rand."):
        (
            "Sotto [Biegung:sg] pura [Nulllinie:il] si inclina finché non resta alcun [Moment:sg] "
            "attorno all’altro [Achse:sg]. [Querschnitt:Sul] lorda non fessurata [Spannung:il] "
            "dipende allora anche dal prodotto d’inerzia I_yz, e la prima [Riss:sg] si forma nel "
            "vertice che raggiunge per primo la sua [Zugfestigkeit:sg] – per [Querschnitt:un] "
            "asimmetrica in un vertice, non tutto [Rand:il]."),
    "schon die Normalkraft allein reisst den Querschnitt auf – ohne Moment gibt es kein E_eq.":
        (
            "già [Normalkraft:il] da solo provoca [Riss:un] [Querschnitt:nel] – senza [Moment:sg] "
            "non c’è E_eq."),
    "Aus N und M": "Da N e M",
    "Normalkraft-Dehnungs-Linie": "Curva [Normalkraft:sg]–[Dehnung:sg]",
    "ε oben/unten": "ε sopra/sotto",
    "Momenten-Krümmungs-Linie": "Curva [Moment:sg]–[Krümmung:sg]",
    "Rissaktive Dicke unter Zug: die kleinste Abmessung":
        "Spessore attivo per la fessurazione a trazione: la dimensione minima",
    "die kleinste Abmessung des Betons": "la dimensione minima [Beton:del]",
    (
        "Dieselbe Rissbedingung, nach der Normalkraft aufgelöst. Unter Zug gilt k_t für die "
        "rissaktive Dicke t, {dicke} – nicht für die unter Biegung wie beim Rissmoment. Ein "
        "negatives Moment zieht den anderen Rand: dann gilt dessen Abstand."):
        (
            "La stessa condizione di fessurazione, risolta rispetto [Normalkraft:al]. A trazione "
            "k_t vale per lo spessore attivo t, {dicke} – non per quello a [Biegung:sg] come per "
            "[Rissmoment:il]. [Moment:Un] negativo tende l’altro [Rand:sg]: vale allora la sua "
            "distanza."),
}
