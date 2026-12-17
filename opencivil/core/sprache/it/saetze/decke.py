# Die Sätze aus opencivil/decke/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "am Rand": "[Rand:al]",
    "Das Linienlager «{l.name}» liegt neben den Platten – es trägt nichts.":
        "[Auflager:Il] lineare «{l.name}» si trova fuori [Platte:dai] – non porta nulla.",
    "Das Linienlager «{w.name}» hat keine Länge.":
        "[Auflager:Il] lineare «{w.name}» non ha lunghezza.",
    "Das Linienlager «{w.name}» hält weder Höhe noch Drehung – es trägt nichts.":
        (
            "[Auflager:Il] lineare «{w.name}» non trattiene né [Verschiebung:il] verticale né "
            "[Verdrehung:il] – non porta nulla."),
    "Das Netz folgt {fehlend} Stücken einer Linie nicht genau – eine Ecke ist zu spitz.":
        (
            "La maglia non segue esattamente {fehlend} tratti di una linea – [Ecke:un] è troppo "
            "acuto."),
    (
        "Das gäbe {len_feld} Streifen – mehr als {STREIFEN_HOECHSTENS}. Bitte die Streifenbreite "
        "grösser wählen."):
        (
            "Ne risulterebbero {len_feld} strisce – più di {STREIFEN_HOECHSTENS}. Scegliere una "
            "larghezza della striscia maggiore."),
    "Der Beton der Platte «{p.name}» braucht einen Elastizitätsmodul.":
        "[Beton:Il] [Platte:del] «{p.name}» richiede [Elastizitätsmodul:un].",
    "Der Durchlaufträger steht nicht im Gleichgewicht: am Ende V = {V:.6g} N, M = {M:.6g} Nm.":
        (
            "[Durchlaufträger:Il] non è in [Gleichgewicht:sg]: all’estremità V = {V:.6g} N, M = "
            "{M:.6g} Nm."),
    "Der Rand der Platte «{p.name}» schneidet sich selbst.":
        "[Rand:Il] [Platte:del] «{p.name}» si interseca.",
    "Der Rand der Zone «{z.name}» schneidet sich selbst.":
        "[Rand:Il] della zona «{z.name}» si interseca.",
    "Der Träger «{u.name}» hat keine Länge.": "[Träger:Il] «{u.name}» non ha lunghezza.",
    "Der Träger «{u.name}» heisst wie ein Feldstreifen – bitte umbenennen.":
        "[Träger:Il] «{u.name}» ha lo stesso nome di una striscia di [Feld:sg] – rinominarla.",
    "Der Träger «{u.name}» liegt auf keiner Platte.":
        "[Träger:Il] «{u.name}» non poggia su [Platte:nessun].",
    "Die Einzellast «{last.name}» braucht eine Verteilfläche.":
        "[Einzellast:Il] «{last.name}» richiede una superficie di ripartizione.",
    "Die Flächenlast «{last.name}» hat keine Fläche.":
        "[Flächenlast:Il] «{last.name}» non ha superficie.",
    "Die Last «{last.name}» liegt auf der Platte «{last.platte}», die es nicht gibt.":
        "[Last:Il] «{last.name}» poggia [Platte:sul] «{last.platte}», che non esiste.",
    (
        "Die Last «{name}» liegt zum Teil neben den Platten: {kn_abs_gesamt_getragen} kN trägt "
        "niemand."):
        (
            "[Last:Il] «{name}» si trova in parte fuori [Platte:dai]: {kn_abs_gesamt_getragen} kN "
            "non sono portati da nulla."),
    (
        "Die Linienlast «{last.name}» liegt zum Teil neben den Platten: {kn_abs_gesamt_getragen} "
        "kN trägt niemand."):
        (
            "[Linienlast:Il] «{last.name}» si trova in parte fuori [Platte:dai]: "
            "{kn_abs_gesamt_getragen} kN non sono portati da nulla."),
    "Die Platte linear elastisch und ungerissen, mit finiten Elementen – auch die Durchbiegung":
        (
            "[Platte:Il] elastica lineare e non fessurata, agli elementi finiti – anche "
            "[Durchbiegung:il]"),
    "Die Platte «{p.name}» hat keine Fläche.": "[Platte:Il] «{p.name}» non ha superficie.",
    "Die Platten «{a}» und «{b}» überlappen sich.": "[Platte:I] «{a}» e «{b}» si sovrappongono.",
    (
        "Die Probe geht nicht auf: die Lager tragen {self_lagerkraft:.6g} kN, {worauf} liegen "
        "{self_summe_self_daneben:.6g} kN."):
        (
            "Il controllo non torna: [Auflager:i] portano {self_lagerkraft:.6g} kN, mentre "
            "{worauf} gravano {self_summe_self_daneben:.6g} kN."),
    "Die Stütze «{s.name}» steht neben den Platten – sie trägt nichts.":
        "[Stütze:Il] «{s.name}» si trova fuori [Platte:dai] – non porta nulla.",
    "Die Träger «{a.name}» und «{b.name}» liegen parallel übereinander.":
        "[Träger:I] «{a.name}» e «{b.name}» sono sovrapposte in parallelo.",
    "Die Zone «{namen[0]}» zählt": "La zona «{namen[0]}» conta",
    "Die Zonen {namen} zählen": "Le zone {namen} contano",
    "Die Zonen «{a}» und «{b}» überlappen sich.": "Le zone «{a}» e «{b}» si sovrappongono.",
    "Eigengewicht {p.name}": "[Eigengewicht:Sg] {p.name}",
    "Eigengewicht {u.name}": "[Eigengewicht:Sg] {u.name}",
    (
        "Eine Stütze hält als Punkt: über ihr wachsen die Momente mit feinerem Netz ohne Grenze, "
        "und ihre Werte dort hängen von der Netzweite ab."):
        (
            "[Stütze:Un] trattiene [Platte:il] in un solo punto: sopra di esso [Moment:i] crescono"
            " senza limite con una maglia più fine, e i loro valori lì dipendono dalla dimensione "
            "della maglia."),
    "Jede Last in Streifen zweier Richtungen, für die Tragsicherheit":
        "Ogni [Last:sg] in strisce in due direzioni, per [Tragsicherheit:il]",
    (
        "Mit der Netzweite {decke.netzweite:g} m hätte das Netz etwa {zahl} Knoten – mehr als "
        "{KNOTEN_HOECHSTENS}. Bitte die Netzweite mindestens {_weite_fuer_decke:g} m wählen."):
        (
            "Con una dimensione della maglia di {decke.netzweite:g} m la maglia avrebbe circa "
            "{zahl} [Knoten:pl] – più di {KNOTEN_HOECHSTENS}. Scegliere una dimensione della "
            "maglia di almeno {_weite_fuer_decke:g} m."),
    "Noch keine Platte – mit «Platte» zeichnen.":
        "Ancora [Platte:nessun] – disegnare con «[Platte:Sg]».",
    (
        "Platte {platte}: auf {fest_a} m² gibt {wer} {fest_anteil} % der Last in {r}, aber {wo} – "
        "dieser Teil fällt aus."):
        (
            "[Platte:Sg] {platte}: su {fest_a} m², {wer} assegna il {fest_anteil} % [Last:del] a "
            "{r}, ma {wo} – questa parte va persa."),
    (
        "Platte {platte}: auf {fest_a} m² trägt keine Richtung – {wo}. Dort fällt die Last aus; es"
        " fehlt ein Lager oder ein Träger."):
        (
            "[Platte:Sg] {platte}: su {fest_a} m² nessuna direzione porta – {wo}. Lì [Last:il] va "
            "perso; manca [Auflager:un] o [Träger:un]."),
    "Streifenmethode": "[Verfahren:Sg] delle strisce",
    "{was} «{name}» liegt zum Teil neben den Platten: {kn_abs_gesamt_getragen} kN trägt niemand.":
        (
            "{was} «{name}» si trova in parte fuori [Platte:dai]: {kn_abs_gesamt_getragen} kN non "
            "sono portati da nulla."),
    "{wer} nur in der Streifenmethode: die FEM teilt die Last nicht auf.":
        "{wer} solo [Verfahren:nel] delle strisce: la FEM non ripartisce [Last:il].",
    "Überall derselbe Anteil in Richtung 1 – ausser in den Zonen":
        "Ovunque la stessa quota in direzione 1 – tranne nelle zone",
    "über Stützen": "[Stütze:sui]",
    (
        "Je Stelle nach ihren Lagern: zum nahen Rand, sonst mehr in die kürzere Spannweite (Folie "
        "31) – mit Bändern durch die Stützen und an offenen Rändern"):
        (
            "In ogni punto secondo i suoi [Auflager:pl]: verso [Rand:il] vicino, altrimenti di più"
            " [Spannweite:nel] più corta (lucido 31) – con fasce attraverso [Stütze:i] e [Rand:ai]"
            " aperti"),
    "Decke: {name}": "[Decke:Sg]: {name}",
    "Auf {n} Streifen liegt Last, aber sie liegen auf keiner Platte.":
        "Su {n} strisce agisce [Last:un], ma non poggiano su [Platte:nessun].",
    "Auf «{name}» liegt Last, aber er liegt auf keiner Platte.":
        "Su «{name}» agisce [Last:un], ma non poggia su [Platte:nessun].",
    "Aufteilung fest: {eins} % der Last in Richtung 1, {zwei} % in Richtung 2.":
        "Ripartizione fissa: {eins} % [Last:del] in direzione 1, {zwei} % in direzione 2.",
    (
        "Automatisch, nach Folie 31 verallgemeinert: je Zelle zweier Feldstreifen trägt die "
        "Richtung, die Lager hat; trägt keine, fällt die Last dort aus. Tragen beide, geht die "
        "Last zum nahen Rand, wenn sie näher als ein Viertel der kürzeren Spannweite an einem "
        "Lager liegt, nahe zweier Ränder je zur Hälfte. Sonst geht sie mehr in die kürzere "
        "Spannweite: bei gleichen je zur Hälfte, ab dem Verhältnis {ganz_ab} ganz, dazwischen "
        "geradlinig. Ein Kragarm zählt doppelt (nach Vorgabe; die Norm lässt jede Aufteilung zu, "
        "die im Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2)."):
        (
            "Automatico, generalizzato dalla diapositiva 31: in ogni cella di due strisce di "
            "[Feld:sg] porta la direzione che ha [Auflager:pl]; se nessuna porta, [Last:il] lì va "
            "perso. Se portano entrambe, [Last:il] va verso [Rand:il] vicino quando si trova a "
            "meno di un quarto [Spannweite:del] più corta da un [Auflager:sg], per metà verso "
            "ciascuno quando è vicino a due [Rand:pl]. Altrimenti va di più [Spannweite:nel] più "
            "corta: per metà in ciascuna se sono uguali, interamente dal rapporto {ganz_ab} in "
            "poi, linearmente nel mezzo. [Kragarm:Un] conta doppio (per impostazione; [Norm:il] "
            "ammette ogni ripartizione in [Gleichgewicht:sg], SIA 262:2025, 4.1.4.2.2)."),
    "Band": "Fascia",
    "Band {art}": "Fascia {art}",
    "Bänder, von der Rechnung gelegt": "Fasce, poste [Berechnung:dal]",
    "Das Eigengewicht je m² ist ρ · g · h, mit der Dichte des Stahlbetons und g = 10 m/s².":
        "[Eigengewicht:Il] per m² è ρ · g · h, con la densità [Stahlbeton:del] e g = 10 m/s².",
    (
        "Das Gefälle der gemittelten Momente je Dreieck gibt die Querkräfte, an den Knoten ebenso "
        "gemittelt. An einem Rand, einem Lager und einer Stütze sind sie mit einem groben Netz "
        "ungenauer als im Feld."):
        (
            "Il gradiente dei [Moment:pl] mediati per triangolo dà [Querkraft:i], mediate allo "
            "stesso modo [Knoten:nei]. A [Rand:un], a [Auflager:un] e a [Stütze:un] sono meno "
            "precise con una maglia grossolana che in [Feld:sg]."),
    (
        "Das Netz hat {knoten} Knoten und {dreiecke} Dreiecke, ihre Seiten höchstens {weite} m "
        "lang. Es folgt den Rändern der Platten, den Linienlagern, den Trägern und den "
        "Linienlasten; jede Stütze ist einer seiner Knoten."):
        (
            "La maglia ha {knoten} [Knoten:pl] e {dreiecke} triangoli, con lati lunghi al più "
            "{weite} m. Segue [Rand:i] [Platte:dei], [Auflager:i] lineari, [Träger:i] e "
            "[Linienlast:i]; ogni [Stütze:sg] è uno dei suoi [Knoten:pl]."),
    (
        "Der Balken ist so steif wie das Rechteck b × (h + h_T) ohne den Teil, den die Platte "
        "schon trägt. M und V des Trägers sind die des Balkens und die der Platte über seine "
        "Breite: b mal das Mittel von m_t und v_t quer zu ihm, in seiner Richtung (nach Vorgabe, "
        "nicht nachgeschlagen). Die Querkraft des Balkens ist je Stück zwischen zwei Knoten fest; "
        "an einem Lager ist sie aus den zwei Stücken daneben linear bis zu ihm verlängert."):
        (
            "[Balken:Il] è rigida quanto il rettangolo b × (h + h_T) senza la parte che "
            "[Platte:il] porta già. M e V [Träger:del] sono quelli [Balken:del] insieme a quelli "
            "[Platte:del] sulla sua larghezza: b per la media di m_t e v_t trasversalmente a essa,"
            " nella sua direzione (per impostazione, non verificato). [Querkraft:Il] [Balken:del] "
            "è costante per tratto tra due [Knoten:pl]; a un [Auflager:sg] è prolungata "
            "linearmente fino a esso dai due tratti adiacenti."),
    "Der Streifen «{name}» trägt nicht – {warum}": "La striscia «{name}» non porta – {warum}",
    (
        "Die Bänder legt die Rechnung selbst, weil sie automatisch aufteilt: durch jede Stütze in "
        "den Richtungen der Platte, von Lager zu Lager, und innen an jedem offenen Rand – einem "
        "freien Rand, einem Lochrand, einer Fuge zu einer Platte mit anderen Richtungen –, wo die "
        "Streifen quer dazu schon ein Lager haben. Jedes Band liegt auf mindestens zwei Lagern; "
        "ein Träger oder eine Wand längs ersetzt es. Ein Band liegt auf den Trägern, die es "
        "kreuzt, und ein Band am Rand auf einem über Stützen (nach Vorgabe; die Norm lässt jede "
        "Aufteilung zu, die im Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2)."):
        (
            "[Berechnung:Il] pone da sé le fasce, perché ripartisce automaticamente: attraverso "
            "ogni [Stütze:sg] nelle direzioni [Platte:del], da [Auflager:sg] ad [Auflager:sg], e "
            "all’interno lungo ogni [Rand:sg] aperto – [Rand:un] libero, [Rand:un] di un’apertura,"
            " un giunto con [Platte:un] di altre direzioni –, dove le strisce trasversali hanno "
            "già [Auflager:un]. Ogni fascia poggia su almeno due [Auflager:pl]; [Träger:un] o "
            "[Wand:un] longitudinale la sostituisce. Una fascia poggia [Träger:sui] che "
            "attraversa, e una fascia [Rand:al] su una fascia sopra [Stütze:i] (per impostazione; "
            "[Norm:il] ammette ogni ripartizione in [Gleichgewicht:sg], SIA 262:2025, 4.1.4.2.2)."),
    "Die Last": "[Last:Il]",
    "Die Linienlast": "[Linienlast:Il]",
    "Die Momente der Platte aus ihrer Krümmung, nach Kirchhoff":
        "[Moment:I] [Platte:del] dalla sua [Krümmung:sg], secondo Kirchhoff",
    (
        "Die Platte {platten} trägt schief zu x und y: ihre Streifen geben Drillmomente m_xy, bei "
        "45° halb so gross wie das Moment des Streifens. Die linearisierte Fliessbedingung gilt "
        "nur näherungsweise und nur, solange die Drillmomente mässig bleiben (SIA 262:2025, "
        "4.3.2.6); wo die Hauptmomente deutlich schräg zur Bewehrung in x und y stehen, gehört das"
        " eigens in die Bemessung (4.3.2.5)."):
        (
            "[Platte:Il] {platten} porta obliquamente rispetto a x e y: le sue strisce danno "
            "[Torsionsmoment:pl] m_xy, a 45° pari alla metà [Moment:del] della striscia. La "
            "condizione di snervamento linearizzata vale solo approssimativamente e solo finché "
            "[Torsionsmoment:i] restano moderati (SIA 262:2025, 4.3.2.6); dove [Moment:i] "
            "principali sono nettamente obliqui rispetto [Bewehrung:al] in x e y, ciò va trattato "
            "a parte [Bemessung:nel] (4.3.2.5)."),
    (
        "Die Platten {platten} tragen schief zu x und y: ihre Streifen geben Drillmomente m_xy, "
        "bei 45° halb so gross wie das Moment des Streifens. Die linearisierte Fliessbedingung "
        "gilt nur näherungsweise und nur, solange die Drillmomente mässig bleiben (SIA 262:2025, "
        "4.3.2.6); wo die Hauptmomente deutlich schräg zur Bewehrung in x und y stehen, gehört das"
        " eigens in die Bemessung (4.3.2.5)."):
        (
            "[Platte:I] {platten} portano obliquamente rispetto a x e y: le loro strisce danno "
            "[Torsionsmoment:pl] m_xy, a 45° pari alla metà [Moment:del] della striscia. La "
            "condizione di snervamento linearizzata vale solo approssimativamente e solo finché "
            "[Torsionsmoment:i] restano moderati (SIA 262:2025, 4.3.2.6); dove [Moment:i] "
            "principali sono nettamente obliqui rispetto [Bewehrung:al] in x e y, ciò va trattato "
            "a parte [Bemessung:nel] (4.3.2.5)."),
    "Die Platte «{name}» ist nicht genug gehalten – sie könnte sich frei bewegen.":
        "[Platte:Il] «{name}» non è trattenuta a sufficienza – potrebbe muoversi liberamente.",
    "Die Platten {namen} sind nicht genug gehalten – sie könnten sich frei bewegen.":
        "[Platte:I] {namen} non sono trattenute a sufficienza – potrebbero muoversi liberamente.",
    (
        "Die Platten tragen in verschiedenen Richtungen: {richtungen}. Die Aufteilung gilt je "
        "Platte in ihren zwei Richtungen."):
        (
            "[Platte:I] portano in direzioni diverse: {richtungen}. La ripartizione vale per ogni "
            "[Platte:sg] nelle sue due direzioni."),
    "Die Querkräfte aus dem Gefälle der Momente": "[Querkraft:I] dal gradiente dei [Moment:pl]",
    (
        "Die Richtungen der Platte {platten} wählt die Rechnung selbst, entlang der Ränder: "
        "Richtung 1 läuft parallel zu den meisten Metern Rand – ein Rand quer dazu zählt mit, denn"
        " Richtung 2 steht rechtwinklig darauf. Platten, die aneinanderstossen, bekommen dieselben"
        " Richtungen, damit die Streifen über die Fuge laufen (nach Vorgabe; die Norm lässt jede "
        "Aufteilung zu, die im Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2)."):
        (
            "[Berechnung:Il] sceglie da sé le direzioni [Platte:del] {platten}, lungo [Rand:i]: la"
            " direzione 1 è parallela al maggior numero di metri di [Rand:sg] – [Rand:un] "
            "trasversale conta anch’esso, perché la direzione 2 gli è perpendicolare. [Platte:I] "
            "contigue ricevono le stesse direzioni, affinché le strisce passino sopra il giunto "
            "(per impostazione; [Norm:il] ammette ogni ripartizione in [Gleichgewicht:sg], SIA "
            "262:2025, 4.1.4.2.2)."),
    (
        "Die Richtungen der Platten {platten} wählt die Rechnung selbst, entlang der Ränder: "
        "Richtung 1 läuft parallel zu den meisten Metern Rand – ein Rand quer dazu zählt mit, denn"
        " Richtung 2 steht rechtwinklig darauf. Platten, die aneinanderstossen, bekommen dieselben"
        " Richtungen, damit die Streifen über die Fuge laufen (nach Vorgabe; die Norm lässt jede "
        "Aufteilung zu, die im Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2)."):
        (
            "[Berechnung:Il] sceglie da sé le direzioni [Platte:dei] {platten}, lungo [Rand:i]: la"
            " direzione 1 è parallela al maggior numero di metri di [Rand:sg] – [Rand:un] "
            "trasversale conta anch’esso, perché la direzione 2 gli è perpendicolare. [Platte:I] "
            "contigue ricevono le stesse direzioni, affinché le strisce passino sopra il giunto "
            "(per impostazione; [Norm:il] ammette ogni ripartizione in [Gleichgewicht:sg], SIA "
            "262:2025, 4.1.4.2.2)."),
    "Durchlaufträger, je Meter ihrer Breite":
        "[Durchlaufträger:Pl], per metro della loro larghezza",
    (
        "Ebenso m_max, das Moment, das ein eingespanntes Lager hält, mit dem Vorzeichen der "
        "Platte: negativ, wo es oben zieht. Liegt Platte zu beiden Seiten, hält es nur den "
        "Unterschied ihrer Momente; dann gilt das Vorzeichen der Seite, die stärker zieht."):
        (
            "Allo stesso modo m_max, [Moment:il] trattenuto da un [Auflager:sg] incastrato, con il"
            " segno [Platte:del]: negativo dove tende in alto. Se c’è [Platte:un] su entrambi i "
            "lati, trattiene solo la differenza dei loro [Moment:pl]; vale allora il segno del "
            "lato che tende di più."),
    "Ein Flächenlager drückt gleichmässig über seine Breite l":
        "[Auflager:Un] superficiale preme uniformemente sulla sua larghezza l",
    (
        "Ein Streifen der Breite b in der Richtung φ gegen x trägt mit M und V; je Meter sind das "
        "m und v. An einer Stelle zählen alle Streifen über ihr: je Richtung ein Feldstreifen und "
        "jeder Träger, in dessen Fläche sie liegt."):
        (
            "Una striscia di larghezza b nella direzione φ rispetto a x porta con M e V; per metro"
            " questi sono m e v. In un punto contano tutte le strisce sopra di esso: una striscia "
            "di [Feld:sg] per direzione e ogni [Träger:sg] nella cui superficie esso si trova."),
    (
        "Ein Träger oder Stützenbereich trägt einen Streifen nicht in einem Punkt: seine "
        "Lagerkraft R drückt gleichmässig über die Breite l, die beide teilen. Beim Träger wird "
        "diese Pressung zu seiner Last."):
        (
            "[Träger:Un] o un’area [Stütze:del] non porta una striscia in un punto: la sua "
            "[Auflagerkraft:sg] R preme uniformemente sulla larghezza l che entrambi condividono. "
            "Per [Träger:un], questa pressione diventa il suo [Last:sg]."),
    "Ein Träger: Balken in der Mittelebene und Platte über seine Breite b":
        "[Träger:Un]: [Balken:sg] a metà spessore e [Platte:sg] sulla sua larghezza b",
    "Eine Stütze hält die Platte in ihrer Mitte, als Punkt; ihr Querschnitt zählt dabei nicht.":
        (
            "[Stütze:Un] trattiene [Platte:il] nel suo centro, come un punto; la sua "
            "[Querschnitt:sg] non conta."),
    "Erdbeschleunigung für das Eigengewicht (nach Vorgabe des Benutzers)":
        "Accelerazione di gravità per [Eigengewicht:il] (secondo l’utente)",
    "Erforderliche Biegewiderstände": "[Biegewiderstand:Pl] richieste",
    "Erforderliche Biegewiderstände, linearisierte Fliessbedingung":
        "[Biegewiderstand:Pl] richieste, condizione di snervamento linearizzata",
    "Erforderliche Biegewiderstände, ohne Lastverteilelemente":
        "[Biegewiderstand:Pl] richieste, senza elementi di ripartizione [Last:dei]",
    "Es fallen aus: {kraefte}.": "Vanno persi: {kraefte}.",
    "FEM der Decke": "FEM [Decke:del]",
    (
        "FEM: die ganze Platte linear elastisch und ungerissen, mit E_cm und ν_c ihres Betons (SIA"
        " 262:2025, 4.1.4.1.1 und 4.1.4.1.3; ν_c nach 3.1.2.3.5), als dünne Platte nach Kirchhoff "
        "aus Dreiecken DKT (Batoz, Bathe und Ho 1980). Die Lager halten, wie sie gezeichnet sind: "
        "ein Linienlager die Höhe und, eingespannt, die Drehung quer zu ihm; eine Stütze nur ihren"
        " Punkt. Ein Träger mit Höhe ist ein Balken in der Mittelebene der Platte, ohne "
        "Torsionssteifigkeit; ohne Höhe trägt an seiner Stelle nur die Platte. Umgelagert wird "
        "nichts."):
        (
            "FEM: [Platte:il] intera lineare elastica e non fessurata, con E_cm e ν_c del suo "
            "[Beton:sg] (SIA 262:2025, 4.1.4.1.1 e 4.1.4.1.3; ν_c secondo 3.1.2.3.5), come "
            "[Platte:sg] sottile di Kirchhoff in triangoli DKT (Batoz, Bathe e Ho 1980). "
            "[Auflager:I] trattengono come sono disegnati: un [Auflager:sg] lineare "
            "[Verschiebung:il] verticale e, se incastrato, [Verdrehung:il] trasversale a esso; "
            "[Stütze:un] solo il suo punto. [Träger:Un] con altezza è [Balken:un] a metà spessore "
            "[Platte:del], senza [Steifigkeit:sg] a [Torsion:sg]; senza altezza, al suo posto "
            "porta solo [Platte:il]. Nulla viene ridistribuito."),
    "Fern der Lager, in die kürzere Spannweite":
        "Lontano [Auflager:dai], [Spannweite:nel] più corta",
    (
        "Gerechnet wird von unten nach oben: zuerst die Feldstreifen, dann die Bänder und die "
        "Träger, die tiefere Stufe zuerst: {reihe}. Was ein Durchlaufträger an Lagerkraft abgibt, "
        "ist die Last dessen, auf dem er liegt."):
        (
            "Si procede dal basso verso l’alto: prima le strisce di [Feld:sg], poi le fasce e "
            "[Träger:i], prima il livello inferiore: {reihe}. Ciò che [Durchlaufträger:un] cede "
            "come [Auflagerkraft:sg] è il [Last:sg] di quella su cui poggia."),
    (
        "Gerechnet wird von unten nach oben: zuerst die Feldstreifen, dann die Bänder, die tiefere"
        " Stufe zuerst: {reihe}. Was ein Durchlaufträger an Lagerkraft abgibt, ist die Last "
        "dessen, auf dem er liegt."):
        (
            "Si procede dal basso verso l’alto: prima le strisce di [Feld:sg], poi le fasce, prima"
            " il livello inferiore: {reihe}. Ciò che [Durchlaufträger:un] cede come "
            "[Auflagerkraft:sg] è il [Last:sg] di quella su cui poggia."),
    (
        "Gerechnet wird von unten nach oben: zuerst die Feldstreifen, dann die Träger, die tiefere"
        " Stufe zuerst: {reihe}. Was ein Durchlaufträger an Lagerkraft abgibt, ist die Last "
        "dessen, auf dem er liegt."):
        (
            "Si procede dal basso verso l’alto: prima le strisce di [Feld:sg], poi [Träger:i], "
            "prima il livello inferiore: {reihe}. Ciò che [Durchlaufträger:un] cede come "
            "[Auflagerkraft:sg] è il [Last:sg] di quella su cui poggia."),
    (
        "Gesucht am Schwerpunkt jeder Zelle der Bilder und an den Stellen, an denen ein "
        "Durchlaufträger springt oder Querkraft oder Last null werden."):
        (
            "Cercato [Schwerpunkt:nel] di ogni cella dei grafici e nei punti in cui "
            "[Durchlaufträger:un] ha un salto o [Querkraft:il] o [Last:il] si annulla."),
    (
        "Gesucht an jedem Knoten des Netzes: über ein Dreieck ist jede Grösse linear, das Grösste "
        "liegt also an einer Ecke."):
        (
            "Cercato in ogni [Knoten:sg] della maglia: su un triangolo ogni grandezza è lineare, "
            "la maggiore si trova quindi in [Ecke:un]."),
    "In allen Fällen": "In tutti i casi",
    (
        "Je Richtung sind die Streifen höchstens {breite} m breit; geteilt wird an jeder Ecke "
        "einer Platte, jedem Rand eines Trägers und Stützenbereichs und jedem Ende eines "
        "Linienlagers."):
        (
            "In ogni direzione le strisce sono larghe al più {breite} m; vengono divise in ogni "
            "[Ecke:sg] di una [Platte:sg], in ogni [Rand:sg] di una [Träger:sg] e di un’area "
            "[Stütze:del] e in ogni estremità di un [Auflager:sg] lineare."),
    "Kombination «{name}»": "Combinazione «{name}»",
    "Kombination «{name}»: keine Beiwerte – sie ist leer.":
        "Combinazione «{name}»: nessun coefficiente – è vuota.",
    "Kombination «{name}»: {summe}": "Combinazione «{name}»: {summe}",
    "Lager [kN/m]": "[Auflager:Pl] [kN/m]",
    "Last und Lagerkräfte je Fall": "[Last:Sg] e [Auflagerkraft:pl] per caso",
    "Lasten, nach unten positiv": "[Last:Pl], positivi verso il basso",
    "Lastverteilelemente: was der Bereich zusätzlich braucht":
        "Elementi di ripartizione [Last:dei]: ciò di cui l’area ha bisogno in più",
    (
        "Längs eines Linienlagers gehört zu jedem Knoten das Stück bis zur Mitte der Kanten "
        "daneben; was er trägt, verteilt sich gleichmässig darüber, ausgeglichen mit seinen "
        "Nachbarn mitten im Lager. An den Enden, an einer Ecke und wo ein anderes Lager anstösst, "
        "greift die Kraft im Punkt an."):
        (
            "Lungo un [Auflager:sg] lineare, a ogni [Knoten:sg] appartiene il tratto fino a metà "
            "degli [Kante:pl] adiacenti; ciò che porta si distribuisce uniformemente su di esso, "
            "compensato con i suoi vicini nel mezzo [Auflager:del]. Alle estremità, in [Ecke:un] e"
            " dove confina un altro [Auflager:sg], la forza agisce nel punto."),
    (
        "Längs eines Linienlagers gibt jeder Durchlaufträger seine Kraft gleichmässig über das "
        "Stück ab, über das er geht; wo zwei dasselbe Stück tragen, zählen beide."):
        (
            "Lungo un [Auflager:sg] lineare, ogni [Durchlaufträger:sg] cede la sua forza "
            "uniformemente sul tratto che attraversa; dove due portano lo stesso tratto, contano "
            "entrambe."),
    "Momente positiv mit Zug unten.": "[Moment:Pl] positivi con trazione in basso.",
    "Namen": "Nomi",
    "Nichts trägt in diesem Fall.": "Nulla porta in questo caso.",
    "Ohne Last.": "Senza [Last:sg].",
    "Ohne Last: {namen}.": "Senza [Last:sg]: {namen}.",
    "Ort": "Posizione",
    (
        "Q ist die Last auf dem Durchlaufträger, mit dem, was tiefere Durchlaufträger in ihn "
        "geben. s misst längs der Richtung φ des Durchlaufträgers, s = x · cos φ + y · sin φ: in x"
        " ist s = x, in y ist s = y. Nebeneinander liegende Durchlaufträger, die dasselbe tragen, "
        "stehen in einer Zeile."):
        (
            "Q è [Last:il] [Durchlaufträger:sul], compreso ciò che vi cedono [Durchlaufträger:i] "
            "inferiori. s si misura lungo la direzione φ [Durchlaufträger:del], s = x · cos φ + y "
            "· sin φ: in x s = x, in y s = y. [Durchlaufträger:I] adiacenti che portano lo stesso "
            "stanno in una sola riga."),
    (
        "Streifenmethode (Stahlbeton II, 7.2 Platten, Folien 27 bis 39): jede Last geht in "
        "Streifen zweier Richtungen zu den Lagern; die Streifen selbst tragen ohne Drillmoment. "
        "Das ist eine Gleichgewichtslösung nach der statischen Methode und damit ein unterer "
        "Grenzwert der Traglast (SIA 262:2025, 4.1.4.2.2) – für die Tragsicherheit (4.1.4.2.1), "
        "und nur, wenn das Verformungsvermögen gesichert ist (4.1.4.2.4). Statisch unbestimmte "
        "Streifen sind elastisch gelöst, mit E_cm · h³/12 je Meter der ungerissenen Platte "
        "(4.1.4.1.3); ein Träger trägt als Flächenlager mit gleichmässiger Pressung über seine "
        "Breite (Folie 33)."):
        (
            "[Verfahren:Sg] delle strisce (Stahlbeton II, 7.2 Platten, diapositive 27 a 39): ogni "
            "[Last:sg] va verso [Auflager:i] in strisce di due direzioni; le strisce stesse "
            "portano senza [Torsionsmoment:sg]. È una soluzione di [Gleichgewicht:sg] secondo "
            "[Verfahren:il] statico e quindi un limite inferiore [Last:del] ultimo (SIA 262:2025, "
            "4.1.4.2.2) – per [Tragsicherheit:il] (4.1.4.2.1), e solo se [Verformungsvermögen:il] "
            "è garantita (4.1.4.2.4). Le strisce iperstatiche sono risolte elasticamente, con E_cm"
            " · h³/12 per metro [Platte:del] non fessurata (4.1.4.1.3); [Träger:un] porta come "
            "[Auflager:sg] superficiale con pressione uniforme sulla sua larghezza (diapositiva "
            "33)."),
    "Stufe {stufe:g}": "Livello {stufe:g}",
    "Träger, über ihre ganze Breite": "[Träger:Pl], su tutta la loro larghezza",
    "Was ein Lastverteilelement l_x × l_y zusätzlich braucht":
        "Ciò di cui un elemento di ripartizione [Last:dei] l_x × l_y ha bisogno in più",
    "Zonen – sie gehen der Aufteilung vor": "Zone – prevalgono sulla ripartizione",
    "auf den Durchlaufträgern": "[Durchlaufträger:sui]",
    "auf den Platten": "[Platte:sui]",
    "bis": "a",
    "von": "da",
    "die Zone {name}": "la zona {name}",
    "die feste Aufteilung": "la ripartizione fissa",
    "die ganze Platte": "tutta [Platte:il]",
    "er liegt auf nichts.": "non poggia su nulla.",
    "er liegt nur auf «{lager}», und nichts hält seine Drehung.":
        "poggia solo su «{lager}», e nulla ne trattiene [Verdrehung:il].",
    "erforderlich": "richiesto",
    "hält sie nichts in der Höhe": "nulla la trattiene in altezza",
    "in Richtung 1": "in direzione 1",
    "in Richtung 2": "in direzione 2",
    "in der Platte": "[Platte:nel]",
    "in {richtungen} {warum}": "in {richtungen} {warum}",
    "jede Platte": "ogni [Platte:sg]",
    "kleinst": "minimo",
    "liegt sie auf nichts": "non poggia su nulla",
    "liegt sie nur auf «{lager}», und nichts hält ihre Drehung":
        "poggia solo su «{lager}», e nulla ne trattiene [Verdrehung:il]",
    "nichts hält ihn in der Höhe.": "nulla la trattiene in altezza.",
    "nichts hält sie in der Höhe.": "nulla le trattiene in altezza.",
    "oben, in x": "in alto, in x",
    "oben, in y": "in alto, in y",
    "unten, in x": "in basso, in x",
    "unten, in y": "in basso, in y",
    "r_max ist der Wert mit dem grössten Betrag.": "r_max è il valore con il modulo maggiore.",
    "sie liegen auf nichts.": "non poggiano su nulla.",
    "sie liegen nur auf «{lager}», und nichts hält ihre Drehung.":
        "poggiano solo su «{lager}», e nulla ne trattiene [Verdrehung:il].",
    (
        "u misst längs des Trägers ab seinem Anfang. V ist die Querkraft mit dem grössten Betrag, "
        "positiv, wo das Moment längs u wächst."):
        (
            "u si misura lungo [Träger:il] dal suo inizio. V è [Querkraft:il] con il modulo "
            "maggiore, positiva dove [Moment:il] cresce lungo u."),
    (
        "w ist die Durchbiegung, nach unten positiv; m_x > 0 zieht unten. Im Dreieck DKT ändern "
        "sich die Neigungen von w quadratisch, die Krümmungen und Momente also linear. An jedem "
        "Knoten gilt das Mittel der Dreiecke um ihn, nach ihrer Fläche – ausser über ein Lager, "
        "einen Träger, eine Linienlast oder die Fuge zweier verschieden steifer Platten hinweg: "
        "dort behält jede Seite ihren Wert (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "w è [Durchbiegung:il], positiva verso il basso; m_x > 0 tende in basso. Nel triangolo"
            " DKT le pendenze di w variano quadraticamente, [Krümmung:i] e [Moment:i] quindi "
            "linearmente. In ogni [Knoten:sg] vale la media dei triangoli che lo circondano, "
            "pesata sulla loro area – tranne attraverso [Auflager:un], [Träger:un], "
            "[Linienlast:un] o il giunto tra due [Platte:pl] di [Steifigkeit:sg] diversa: lì ogni "
            "lato mantiene il suo valore (per impostazione, non verificato)."),
    "wo": "dove",
    "{beiwert:g} · «{name}»": "{beiwert:g} · «{name}»",
    "{kraft} kN fallen aus.": "{kraft} kN vanno persi.",
    "{name} ({stufe})": "{name} ({stufe})",
    "{n} Streifen tragen nicht – {warum}": "{n} strisce non portano – {warum}",
    "{ort}, verteilt über {lx} × {ly} m": "{ort}, distribuito su {lx} × {ly} m",
    "«{name}» {kraft} kN": "«{name}» {kraft} kN",
    (
        "Über einer Stütze nehmen die Streifen die Stützenkraft Q als gleichmässige Pressung im "
        "Stützenbereich ab; damit sie als Punkt hineinpasst, braucht der Bereich die Widerstände "
        "oben. Unter einer Einzellast Q tauschen oben und unten."):
        (
            "Sopra un [Stütze:sg] le strisce riprendono la forza [Stütze:del] Q come pressione "
            "uniforme nell’area [Stütze:del]; perché vi entri come un punto, l’area ha bisogno "
            "delle [Widerstand:pl] in alto. Sotto [Einzellast:un] Q, alto e basso si scambiano."),
    "Schnittkräfte der Platte, je Meter": "[Schnittgrösse:Pl] [Platte:del], per metro",
    "Vom Streifen zur Platte: je Meter, in den Achsen x und y":
        "Dalla striscia [Platte:al]: per metro, [Achse:nei] x e y",
}
