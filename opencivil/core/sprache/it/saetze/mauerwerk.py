# Die Sätze aus opencivil/mauerwerk/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bemessungswerte": "[Bemessungswert:Pl]",
    "Länge eines Steins": "Lunghezza di [Mauerstein:un]",
    "Längs der Wand": "Lungo [Wand:il]",
    "Masse": "Dimensioni",
    (
        "Mauerwerk {befund.mauerwerk}, {w.mauerung.beschriftung}{verband}, Stossfugen "
        "{w.stossfugen.beschriftung}"):
        (
            "[Mauerwerk:Sg] {befund.mauerwerk}, {w.mauerung.beschriftung}{verband}, [Stossfuge:pl]"
            " {w.stossfugen.beschriftung}"),
    "Mauerwerk «{befund.mauerwerk}»": "[Mauerwerk:Sg] «{befund.mauerwerk}»",
    "Meist so dick, wie die Steine der Sorte sind – eine andere Dicke geht auch.":
        (
            "Di solito spessa quanto [Mauerstein:i] di questo tipo – va bene anche un altro "
            "spessore."),
    "Menge": "Quantità",
    "Mindestdicke einer Schubwand": "Spessore minimo di [Schubwand:un]",
    "Mindestdicke einer tragenden Wand": "Spessore minimo di [Wand:un] portante",
    "Mindestdicke im Brand": "Spessore minimo in caso di [Brand:sg]",
    "Moment in der Wandebene {ende.wo}, Betrag":
        "[Moment:Sg] complanare [Wand:al] {ende.wo}, valore assoluto",
    (
        "Murinox gibt es für Wände von {murinox_dicken:.0f} bis {murinox_dicken2:.0f} mm "
        "(Ancotech), nicht für t_w = {t:.0f} mm."):
        (
            "Murinox esiste per [Wand:pl] da {murinox_dicken:.0f} a {murinox_dicken2:.0f} mm "
            "(Ancotech), non per t_w = {t:.0f} mm."),
    "Noch keine Wand – ihren Umriss mit dem Werkzeug «Wand» zeichnen.":
        "Ancora [Wand:nessun] – disegnarne il contorno con lo strumento «[Wand:Sg]».",
    "Normalkraft am Fuss des Pfeilers": "[Normalkraft:Sg] al piede [Pfeiler:del]",
    "Normalkraft {ende.wo} des Pfeilers": "[Normalkraft:Sg] {ende.wo} [Pfeiler:del]",
    "Normalkraft {ende.wo} des Pfeilers, aus dem Lastabtrag":
        "[Normalkraft:Sg] {ende.wo} [Pfeiler:del], dalla discesa [Last:dei]",
    "Normalkraftniveau": "Livello di [Normalkraft:sg]",
    "Normalkraftniveau des Pfeilers": "Livello di [Normalkraft:sg] [Pfeiler:del]",
    "Normalkraftwiderstand des Pfeilers": "[Normalkraftwiderstand:Sg] [Pfeiler:del]",
    "Pfeiler": "[Pfeiler:Sg]",
    "Produkt": "Prodotto",
    "Produkte": "Prodotti",
    "Quelle": "Fonte",
    "Quer zur Wand": "Trasversale [Wand:al]",
    "Quer zur Wand, im Verband": "Trasversale [Wand:al], [Mauerwerk:sg] ammorsata",
    "Querkraft in der Wandebene, Betrag": "[Querkraft:Sg] complanare [Wand:al], valore assoluto",
    "Querlast der Kombination, Betrag": "[Querlast:Sg] della combinazione, valore assoluto",
    "Querlast der Kombination, {seite}": "[Querlast:Sg] della combinazione, {seite}",
    "Querlast der Kombination, {seite} – die massgebende Richtung":
        "[Querlast:Sg] della combinazione, {seite} – la direzione determinante",
    "Rand {seite}": "[Rand:Sg] {seite}",
    "Randdehnung": "[Dehnung:Sg] [Rand:al]",
    "Randzugdehnung {ende.wo}": "[Dehnung:Sg] di trazione [Rand:al] {ende.wo}",
    "Rechnerische Rissbreite": "[Rissbreite:Sg] calcolata",
    "Rissbreite": "[Rissbreite:Sg]",
    "Ränder": "[Rand:Pl]",
    "Schichthöhe": "Altezza del corso",
    "Schubwand": "[Schubwand:Sg]",
    (
        "Steht die Normalkraft quer zur Wand ausmittig, rechnet das Werkzeug den einfachen "
        "Nachweis der Gl. (13) mit der Dicke t_nom nach 4.3.3.1 statt mit Figur 9: der erweiterte "
        "Nachweis nach 4.3.2.3 legt der Strebe nur Druck zu – nach Vorgabe, nicht nachgeschlagen, "
        "auf der sicheren Seite."):
        (
            "Se [Normalkraft:il] è eccentrico trasversalmente [Wand:al], lo strumento esegue "
            "[Nachweis:il] semplice dell’eq. (13) con lo spessore t_nom secondo 4.3.3.1 invece "
            "della figura 9: [Nachweis:il] estesa secondo 4.3.2.3 aggiunge solo compressione "
            "[Druckstrebe:al] – per impostazione, non verificato [Norm:nel], a favore di "
            "sicurezza."),
    "Steinlänge": "Lunghezza [Mauerstein:del]",
    "Stockwerksverschiebung": "[Verschiebung:Sg] di interpiano",
    "Stockwerksverschiebung, Betrag": "[Verschiebung:Sg] di interpiano, valore assoluto",
    "Sturz": "[Sturz:Sg]",
    "Teilflächenpressung": "Pressione localizzata",
    "Teilweise eingebunden": "Parzialmente inserito",
    (
        "Tragend ist eine Wand, die ausser ihrem Eigengewicht Lasten trägt; als Stockwerkshöhe "
        "gilt die Höhe der Wand h_w – nach Vorgabe, nicht nachgeschlagen."):
        (
            "È portante [Wand:un] che porta [Last:pl] oltre [Eigengewicht:al]; come altezza di "
            "[Geschoss:sg] vale l’altezza [Wand:del] h_w – per impostazione, non verificato "
            "[Norm:nel]."),
    "Tragende Wand": "[Wand:Sg] portante",
    "Tragsicherheit": "[Tragsicherheit:Sg]",
    "Um wie viel die Stossfugen zweier Lagen längs der Wand versetzt sind.":
        "Di quanto [Stossfuge:i] di due corsi sono sfalsati lungo [Wand:il].",
    "Verbandmauerwerk": "[Mauerwerk:Sg] ammorsata",
    "Wandende": "Estremità [Wand:del]",
    "Widerstand der Druckstrebe": "[Widerstand:Sg] [Druckstrebe:del]",
    "Widerstand des Auflagers": "[Widerstand:Sg] [Auflager:del]",
    "Widerstand des lotrechten Gewölbes": "[Widerstand:Sg] [Gewölbe:del] verticale",
    "Widerstand gegen Gleiten": "[Widerstand:Sg] [Gleiten:al]",
    "Widerstand gegen Querlast": "[Widerstand:Sg] [Querlast:al]",
    "Wie lang ein Stein längs der Wand ist.": "Lunghezza di [Mauerstein:un] lungo [Wand:il].",
    "Wie tief die Decke von innen in die Wand greift.":
        "Quanto [Decke:il] penetra [Wand:nel] dall’interno.",
    "Wie weit sich die Steine zweier Lagen quer zur Wand überdecken.":
        "Di quanto [Mauerstein:i] di due corsi si sovrappongono trasversalmente [Wand:al].",
    "Zeichen": "Simbolo",
    "am Fuss": "al piede",
    "am Kopf": "in testa",
    "trägt Lasten": "porta [Last:pl]",
    "trägt ausser ihrem Eigengewicht nichts": "non porta nulla oltre [Eigengewicht:al]",
    "zur Seite, von der aus man die Ansicht sieht": "verso il lato da cui si guarda [Ansicht:il]",
    "zur anderen Seite": "verso l’altro lato",
    "{ANKER_JE_RAND} Stück": "{ANKER_JE_RAND} pezzi",
    "{len_formate} Stück": "{len_formate} pezzi",
    (
        "{o.name}: Das Sturzbrett liegt je Seite nur a = {o_a:.0f} mm auf; verlangt sind "
        "{auflager:.0f} mm (Handbuch, S. 21)."):
        (
            "{o.name}: La tavola [Sturz:del] appoggia solo per a = {o_a:.0f} mm per lato; ne sono "
            "richiesti {auflager:.0f} mm (manuale, pag. 21)."),
    "{o.name}: Kein Sturzbrett ist {erforderlich:.2f} m lang – b + 2·a mit b = {b:.2f} m.":
        (
            "{o.name}: Nessuna tavola [Sturz:del] è lunga {erforderlich:.2f} m – b + 2·a con b = "
            "{b:.2f} m."),
    "{o.name}: {L:.2f} m lang gibt es das Sturzbrett nur auf schriftliche Bestellung (AGZ).":
        (
            "{o.name}: Una tavola [Sturz:del] lunga {L:.2f} m è disponibile solo su ordinazione "
            "scritta (AGZ)."),
    (
        "{q.name}: in {wo} braucht das Mauerwerk ein erhöhtes Verformungsvermögen "
        "({REFERENZ_VERFORMUNG}) – das prüft das Werkzeug nicht."):
        (
            "{q.name}: in {wo} [Mauerwerk:il] richiede [Verformungsvermögen:un] maggiore "
            "({REFERENZ_VERFORMUNG}) – lo strumento non lo controlla."),
    (
        "{q.name}: mit q = 2.5 muss das erhöhte Verformungsvermögen durch Versuche an Schubwänden "
        "nachgewiesen sein (SIA 266:2015, 4.7.2) – das prüft das Werkzeug nicht."):
        (
            "{q.name}: con q = 2.5 [Verformungsvermögen:il] maggiore deve essere dimostrata "
            "mediante prove su [Schubwand:pl] (SIA 266:2015, 4.7.2) – lo strumento non lo "
            "controlla."),
    "{steine} sind meist {liste} mm dick – eine Wand von {t_mm:g} mm ist unüblich.":
        "{steine} sono di solito spessi {liste} mm – [Wand:un] di {t_mm:g} mm è insolita.",
    (
        "Über den Sturzbrettern trägt das Mauerwerk mit: dort auch die Stossfugen voll vermörteln "
        "(SIA 266:2015, 5.3.4; Handbuch, S. 21) und die Bretter, bis die Übermauerung trägt, "
        "höchstens alle {UNTERSTELLEN:.2f} m unterstellen (Handbuch, S. 21)."):
        (
            "Sopra le tavole [Sturz:del] collabora anche [Mauerwerk:il]: lì riempire completamente"
            " di [Mörtel:sg] anche [Stossfuge:i] (SIA 266:2015, 5.3.4; manuale, pag. 21) e "
            "puntellare le tavole almeno ogni {UNTERSTELLEN:.2f} m finché [Mauerwerk:il] "
            "soprastante non porta (manuale, pag. 21)."),
    "Überbindemass": "Sovrapposizione",
    "Überbindemass quer": "Sovrapposizione trasversale",
    "Überbindemass quer zur Wand": "Sovrapposizione trasversale [Wand:al]",
    "ü": "ü",
    " und schliesst einen Raum ab": " e ha funzione separante",
    "Angaben zur Wand": "Dati [Wand:del]",
    (
        "Anker braucht ein Rand, der an eine schon stehende Wand oder Stütze stösst; ist er mit "
        "ihr im Verband gemauert, braucht es keine. Zulässig sind je Anker: {typen} – Lasten des "
        "Gebrauchs, kein Widerstand der Bemessung; die Anker sind nicht nachgewiesen."):
        (
            "Servono ancoranti a [Rand:un] che confina con [Wand:un] o [Stütze:un] già esistente; "
            "se vi è ammorsato, non ne servono. Ammissibili per ancorante: {typen} – [Last:pl] di "
            "servizio, non [Widerstand:pl] di [Bemessung:sg]; gli ancoranti non sono verificati."),
    "Anschlussanker AM, AB oder AS": "Ancorante di collegamento AM, AB o AS",
    "Ausmitte am Fuss": "[Ausmitte:Sg] al piede",
    "Ausmitte der Normalkraft am Fuss": "[Ausmitte:Sg] [Normalkraft:del] al piede",
    (
        "B_yd = E_xd · I_y wie in Gl. (8) und Figur 5, ohne den Faktor √(1 − N_x/(2 · A_x · f_xk))"
        " der Figur 3; die Normalkraft über die ganze Höhe so gross wie am Fuss; ein Gelenk, das "
        "sich bei e_z = 0.375 · t_w weiter drehen könnte, zählt nicht – nach Vorgabe, nicht "
        "nachgeschlagen, die beiden letzten auf der sicheren Seite."):
        (
            "B_yd = E_xd · I_y come nell’eq. (8) e nella figura 5, senza il fattore √(1 − N_x/(2 ·"
            " A_x · f_xk)) della figura 3; [Normalkraft:il] su tutta l’altezza grande quanto al "
            "piede; [Gelenk:un] che potrebbe ruotare ancora con e_z = 0.375 · t_w non conta – per "
            "impostazione, non verificato [Norm:nel], gli ultimi due a favore di sicurezza."),
    "Bemessungswerte, für den Gebrauch die kennzeichnenden Moduln und φ":
        "[Bemessungswert:Pl], per [Gebrauchstauglichkeit:il] i moduli caratteristici e φ",
    "Betonsturz": "[Sturz:Sg] in [Beton:sg]",
    "Breite des Pfeilers, Gl. (25)": "Larghezza [Pfeiler:del], eq. (25)",
    (
        "Das Mauerwerk «{name}» hat {kurz} = {werte_kurz:g} N/mm² – {REFERENZ_MINDESTWERTE} "
        "verlangt mindestens {mindest:g} N/mm²."):
        (
            "[Mauerwerk:Il] «{name}» ha {kurz} = {werte_kurz:g} N/mm² – {REFERENZ_MINDESTWERTE} "
            "richiede almeno {mindest:g} N/mm²."),
    (
        "Das lotrechte Gewölbe rechnet über die ganze Höhe mit der Normalkraft in halber Höhe, "
        "N_m; ein Pfeiler bekommt die Querlast bis zur Mitte der Öffnungen neben ihm, am Ende der "
        "Wand bis zu diesem; das waagrechte Gewölbe ist ein Bogen mit drei Gelenken, an jedem über"
        " t_w/2 gedrückt, und zählt nur ohne Öffnungen; es gilt das stärkere Gewölbe, nicht beide "
        "zusammen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Gewölbe:Il] verticale si calcola su tutta l’altezza con [Normalkraft:il] a metà "
            "altezza, N_m; [Pfeiler:un] riceve [Querlast:il] fino a metà [Öffnung:dei] adiacenti, "
            "e all’estremità [Wand:del] fino a questa; [Gewölbe:il] orizzontale è un arco a tre "
            "[Gelenk:pl], compresso su t_w/2 in ciascuna, e conta solo senza [Öffnung:pl]; vale "
            "[Gewölbe:il] più resistente, non entrambe insieme – per impostazione, non verificato "
            "[Norm:nel]."),
    "Deckeneinbindung": "Inserimento [Decke:del]",
    "Der Rand endet frei.": "[Rand:Il] è libero.",
    (
        "Der Sturz ist so breit wie die Wand, und sein Auflager endet am Rand der Öffnung: die "
        "Fläche A_1 mit demselben Schwerpunkt ist A_0 selbst – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Sturz:Il] è largo quanto [Wand:il], e il suo [Auflager:sg] termina [Rand:al] "
            "[Öffnung:del]: l’area A_1 con lo stesso [Schwerpunkt:sg] è A_0 stessa – per "
            "impostazione, non verificato [Norm:nel]."),
    "Der Sturz über {o.name} reicht in die Öffnung {x.name}.":
        "[Sturz:Il] sopra {o.name} sporge [Öffnung:nel] {x.name}.",
    "Der Sturz über {o.name} reicht über die Wand hinaus: {_wohin_wand_sturz}.":
        "[Sturz:Il] sopra {o.name} sporge oltre [Wand:il]: {_wohin_wand_sturz}.",
    (
        "Der Verputz zählt nicht, denn die Stossfugen sind nicht vollfugig (4.6.2.4): Tabelle 10 "
        "ohne Verputz."):
        (
            "[Verputz:Il] non conta, perché [Stossfuge:i] non sono completamente riempiti "
            "(4.6.2.4): tabella 10 senza [Verputz:sg]."),
    "Dicke der Wand": "Spessore [Wand:del]",
    "Dicke der Wand, Gl. (24)": "Spessore [Wand:del], eq. (24)",
    (
        "Die Breite des Pfeilers gilt als l_w, seine Höhe bis zum starren Teil über den Öffnungen "
        "als h; die Verschiebung misst sich an der Höhe der Wand h_w – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "La larghezza [Pfeiler:del] si assume come l_w, la sua altezza fino alla parte rigida "
            "sopra [Öffnung:i] come h; [Verschiebung:il] si misura rispetto all’altezza [Wand:del]"
            " h_w – per impostazione, non verificato [Norm:nel]."),
    (
        "Die Breite des Pfeilers gilt als l_w. Gl. (23) nennt nur den Fuss, mit dem Moment M_z1 + "
        "V · h; am Kopf gilt sie mit M_z1 und der Normalkraft dort – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "La larghezza [Pfeiler:del] si assume come l_w. L’eq. (23) considera solo il piede, "
            "con [Moment:il] M_z1 + V · h; in testa vale con M_z1 e [Normalkraft:il] lì presente –"
            " per impostazione, non verificato [Norm:nel]."),
    "Die Lagerfuge bleibt ganz gedrückt, kein Riss.":
        "[Lagerfuge:Il] resta interamente compresso, [Riss:nessun].",
    (
        "Die Lagerfugenbewehrung liegt in der Lagerfuge unter jeder Brüstung und reicht "
        "{UEBERSTAND:.1f} m beidseitig über die Öffnung hinaus, die Stäbe ohne Übergreifen gezählt"
        " – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Bewehrung:Il] [Lagerfuge:dei] si trova [Lagerfuge:nel] sotto ogni parapetto e sporge"
            " di {UEBERSTAND:.1f} m oltre [Öffnung:il] su entrambi i lati, le barre contate senza "
            "sovrapposizione – per impostazione, non verificato [Norm:nel]."),
    "Die Last {last.name} liegt in der Öffnung {o.name}.":
        "[Last:Il] {last.name} si trova [Öffnung:nel] {o.name}.",
    "Die Last {last.name} liegt nicht ganz auf der Wand.":
        "[Last:Il] {last.name} non si trova interamente [Wand:sul].",
    (
        "Die Last {last.name} schiebt waagrecht tiefer als der obere Rand der Öffnung "
        "{hoechste.name} – das Werkzeug rechnet waagrechte Lasten nur über den Öffnungen, wo die "
        "Wand zusammenhält, etwa an der Decke."):
        (
            "[Last:Il] {last.name} spinge orizzontalmente più in basso [Rand:del] superiore "
            "[Öffnung:del] {hoechste.name} – lo strumento considera [Last:i] orizzontali solo "
            "sopra [Öffnung:i], dove [Wand:il] è solidale, ad esempio all’altezza [Decke:del]."),
    (
        "Die Lasten im Brand sind die einer Kombination des Gebrauchs: quasi-ständig, wie im Brand"
        " nach {REFERENZ_LASTEN}, ohne den Brand selbst. R_d ist der Widerstand bei "
        "Normaltemperatur, gerechnet wie im Nachweis der Normalkraft mit den Ausmitten dieser "
        "Kombination. Ein Pfeiler unter 1 m Breite gilt als Pfeiler nach 4.6.1.3 – Zeile R, auch "
        "in einer raumabschliessenden Wand –, und Gl. (25) und (26) gelten mit dem t_F, das nach "
        "4.6.2.2 gilt; ein verputzter Pfeiler gilt als allseitig verputzt – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "[Last:I] in caso d’[Brand:sg] sono quelli di una combinazione di servizio: quasi "
            "permanente, come in caso d’[Brand:sg] secondo {REFERENZ_LASTEN}, senza [Brand:il] "
            "stesso. R_d è [Widerstand:il] a temperatura normale, calcolata come [Nachweis:nel] "
            "[Normalkraft:del] con [Ausmitte:i] di questa combinazione. [Pfeiler:Un] di larghezza "
            "inferiore a 1 m vale come [Pfeiler:sg] secondo 4.6.1.3 – riga R, anche in [Wand:un] "
            "separante –, e le eq. (25) e (26) valgono con il t_F valido secondo 4.6.2.2; "
            "[Pfeiler:un] intonacato si considera intonacato su tutti i lati – per impostazione, "
            "non verificato [Norm:nel]."),
    (
        "Die Normalkraft in halber Höhe gilt über die ganze Höhe; eine Drehung, die eine Decke der"
        " Wand aufzwingt, zählt nicht (4.4.1.2); über 0.375 · t_w, wo Figur 3 endet, lässt sich "
        "der Nachweis nicht führen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Normalkraft:Il] a metà altezza vale su tutta l’altezza; [Verdrehung:un] imposta "
            "[Wand:al] da [Decke:un] non conta (4.4.1.2); oltre 0.375 · t_w, dove finisce la "
            "figura 3, [Nachweis:il] non si può eseguire – per impostazione, non verificato "
            "[Norm:nel]."),
    (
        "Die Stossfugen sind nicht ganz mit Mörtel gefüllt, etwa knirsch vermauert – f_yd der "
        "Tabelle 7."):
        (
            "[Stossfuge:I] non sono completamente riempiti di [Mörtel:sg], ad esempio a giunti "
            "accostati – f_yd della tabella 7."),
    "Die Sturzbretter decken {gedeckt:.0f} der {t:.0f} mm der Wand.":
        "Le tavole per [Sturz:pl] coprono {gedeckt:.0f} dei {t:.0f} mm [Wand:del].",
    "Die Stürze über {a.name} und {b.name} überschneiden sich.":
        "[Sturz:I] sopra {a.name} e {b.name} si sovrappongono.",
    "Die Wand ist nicht verputzt, oder der Verputz zählt nicht.":
        "[Wand:Il] non è intonacata, oppure [Verputz:il] non conta.",
    "Die Wand ist so dick, wie ein Stein breit oder lang ist.":
        "[Wand:Il] è spessa quanto [Mauerstein:un] è largo o lungo.",
    (
        "Die Wand ist vor Regen und Frost weitgehend sicher, ein Riss schadet nichts und darf zu "
        "sehen sein"):
        (
            "[Wand:Il] è in gran parte al riparo da pioggia e gelo, [Riss:un] non nuoce e può "
            "essere visibile"),
    "Die Wand kann sich hier drehen, etwa unter einer Decke, die nur aufliegt.":
        "[Wand:Il] può ruotare qui, ad esempio sotto [Decke:un] semplicemente appoggiato.",
    "Die Wand kann sich hier nicht drehen.": "[Wand:Il] non può ruotare qui.",
    "Die Wand steht im Gebäude – wie weit eine Decke in sie einbindet, regelt die Norm nicht.":
        (
            "[Wand:Il] si trova all’interno [Gebäude:del] – [Norm:il] non regola quanto [Decke:un]"
            " vi penetri."),
    (
        "Die Wand steht in rauem Wetter, ein Riss zöge Schäden nach sich, oder er soll fürs Auge "
        "schmal bleiben"):
        (
            "[Wand:Il] è esposta alle intemperie, [Riss:un] provocherebbe danni, oppure deve "
            "restare sottile per l’aspetto"),
    "Die Wand trennt keine Brandabschnitte: im Brand muss sie nur tragen – R.":
        (
            "[Wand:Il] non separa compartimenti antincendio: in caso d’[Brand:sg] deve solo "
            "portare – R."),
    (
        "Die Wand trennt zwei Brandabschnitte: sie hält Flammen und Hitze zurück – EI, und trägt "
        "sie Lasten, REI."):
        (
            "[Wand:Il] separa due compartimenti antincendio: trattiene fiamme e calore – EI, e se "
            "porta [Last:pl], REI."),
    "Die Wand widersteht einem Brand {self.value} Minuten lang.":
        "[Wand:Il] resiste a [Brand:un] per {self.value} minuti.",
    (
        "Die Wand {erste.name} {KEIN_RECHTECK} – eine schräge Krone, etwa die eines Giebels, "
        "rechnet das Werkzeug noch nicht."):
        (
            "[Wand:Il] {erste.name} {KEIN_RECHTECK} – lo strumento non tratta ancora un "
            "coronamento inclinato, come quello di un timpano."),
    (
        "Die Wand {tragend} und schliesst keinen Raum ab: für sie nennt Tabelle 10 keine Dicke – "
        "kein Nachweis."):
        (
            "[Wand:Il] {tragend} e non ha funzione separante: la tabella 10 non indica alcuno "
            "spessore – [Nachweis:nessun]."),
    "Die Wand {tragend}{abschluss}: {b} {minuten} nach Tabelle 10.":
        "[Wand:Il] {tragend}{abschluss}: {b} {minuten} secondo la tabella 10.",
    (
        "Die gedrückte Länge gilt an Fuss und Kopf, je mit ihrem N_xd und M_z2d; es zählt die "
        "kürzere, mit N_xd am Fuss – nach Vorgabe, nicht nachgeschlagen, auf der sicheren Seite."):
        (
            "La lunghezza compressa si determina al piede e in testa, ciascuna con il proprio N_xd"
            " e M_z2d; conta la più corta, con N_xd al piede – per impostazione, non verificato "
            "[Norm:nel], a favore di sicurezza."),
    "Die Öffnung {o.name} reicht über die Wand hinaus.":
        "[Öffnung:Il] {o.name} sporge oltre [Wand:il].",
    "Die Öffnung {o.name} {KEIN_RECHTECK}.": "[Öffnung:Il] {o.name} {KEIN_RECHTECK}.",
    "Die Öffnungen {a.name} und {b.name} überschneiden sich.":
        "[Öffnung:I] {a.name} e {b.name} si sovrappongono.",
    "Druckstrebe {ende.wo}": "[Druckstrebe:Sg] {ende.wo}",
    (
        "Edelstahl, weil die Wand mit hoher Anforderung im Gebrauch als bewittert gilt – nach "
        "Vorgabe, nicht nachgeschlagen; dort rät SIA 266:2015, 5.2.2.2 zu nicht rostendem Stahl."):
        (
            "Acciaio inossidabile, perché [Wand:il] con requisiti elevati di "
            "[Gebrauchstauglichkeit:sg] è considerata esposta alle intemperie – per impostazione, "
            "non verificato [Norm:nel]; in tal caso SIA 266:2015, 5.2.2.2 raccomanda l’acciaio "
            "inossidabile."),
    "Ein Sturz aus Stahlbeton, an Ort gegossen oder versetzt.":
        "[Sturz:Un] in [Stahlbeton:sg], gettato sul posto o posato.",
    "Ein vorfabrizierter Sturz, etwa ein Sturzbrett mit Mauerwerk darüber.":
        (
            "[Sturz:Un] prefabbricato, ad esempio una tavola per [Sturz:pl] con [Mauerwerk:sg] "
            "sopra."),
    "Einbindetiefe der Decke": "[Einbindetiefe:Sg] [Decke:del]",
    "Eine Aussenwand: eine Decke liegt über ihre ganze Dicke auf, oder es liegt keine auf ihr.":
        (
            "[Wand:Un] esterna: [Decke:un] appoggia su tutto il suo spessore, oppure nessuno vi "
            "appoggia."),
    (
        "Eine Last quer zur Wand, je m² Ansicht, etwa Wind – positiv zur Seite, von der aus man "
        "die Ansicht sieht."):
        (
            "[Last:Un] trasversale [Wand:al], per m² di [Ansicht:sg], ad esempio [Wind:il] – "
            "positivo verso il lato da cui si guarda [Ansicht:il]."),
    (
        "Eine Querwand oder ein Pfeiler hält den Rand quer zur Wand: er trägt Querlast über ein "
        "waagrechtes Gewölbe ab."):
        (
            "[Wand:Un] trasversale o [Pfeiler:un] trattiene [Rand:il] trasversalmente [Wand:al]: "
            "esso porta [Querlast:il] tramite [Gewölbe:un] orizzontale."),
    "Eine Wand hat einen Umriss: {u.name} ist einer zu viel.":
        "[Wand:Un] ha un solo contorno: {u.name} è di troppo.",
    "Einheit": "[Einheit:Sg]",
    "Einsteinmauerwerk": "[Mauerwerk:Sg] a una testa",
    "Endkriechwert": "[Kriechzahl:Sg] finale",
    "Erfüllungsgrad {self.LANGNAME}": "[Erfüllungsgrad:Sg] {self.LANGNAME}",
    "Feuerwiderstand": "[Widerstand:Sg] al fuoco",
    "Fläche des Pfeilers, Gl. (26)": "Area [Pfeiler:del], eq. (26)",
    (
        "Für t_w = {t:.0f} mm gibt es kein Sturzbrett: das schmalste ist {sturzbretter_breite:.0f}"
        " mm breit."):
        (
            "Per t_w = {t:.0f} mm non esiste una tavola per [Sturz:pl]: la più stretta è larga "
            "{sturzbretter_breite:.0f} mm."),
    (
        "Für t_w = {t:.0f} mm ist Murfor zu breit: neben dem Stab braucht es je Seite "
        "{deckung:.0f} mm Mörtel (SIA 266:2015, 5.2.2.3)."):
        (
            "Per t_w = {t:.0f} mm Murfor è troppo largo: accanto alla barra servono {deckung:.0f} "
            "mm di [Mörtel:sg] per lato (SIA 266:2015, 5.2.2.3)."),
    "Ganz eingebunden": "Completamente inserito",
    "Gebrauch": "[Gebrauchstauglichkeit:Sg]",
    "Gewicht": "Peso",
    "Gleiten": "[Gleiten:Sg]",
    "Gleiten {ende.wo}": "[Gleiten:Sg] {ende.wo}",
    "Grenze des Normalkraftniveaus": "Limite del livello di [Normalkraft:sg]",
    "Grösste Randzugdehnung": "[Dehnung:Sg] massima di trazione al lembo",
    "Grösste Rissbreite": "[Rissbreite:Sg] massima",
    "Grösste Stockwerksverschiebung": "[Verschiebung:Sg] massimo di [Geschoss:sg]",
    "Höhe des Gebäudes": "Altezza [Gebäude:del]",
    "Im Allgemeinen.": "In generale.",
    "Innenwand": "[Wand:Sg] interna",
    (
        "Je Rand {ANKER_JE_RAND} Anker, {ankerlaenge:.0f} mm lang, weil die Wand als ein Geschoss "
        "gilt – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{ANKER_JE_RAND} ancoranti per [Rand:sg], lunghi {ankerlaenge:.0f} mm, perché "
            "[Wand:il] conta come un solo [Geschoss:sg] – per impostazione, non verificato "
            "[Norm:nel]."),
    "Kein Feuerwiderstand gefordert – das Werkzeug prüft keinen.":
        "[Widerstand:Nessun] al fuoco richiesta – lo strumento non ne controlla alcuna.",
    "Kleinste Einbindetiefe der Decke": "[Einbindetiefe:Sg] minima [Decke:del]",
    "Kleinstes Überbindemass": "Sovrapposizione minima",
    "Kleinstes Überbindemass quer zur Wand": "Sovrapposizione minima trasversale [Wand:al]",
    "Konstruktion": "Disposizioni costruttive",
    "Kraft des Sturzauflagers": "Forza [Auflager:al] [Sturz:del]",
    "Lager- und Stossfugen sind ganz mit Mörtel gefüllt – das grössere f_yd der Tabelle 7.":
        (
            "[Lagerfuge:I] e [Stossfuge:i] sono completamente riempiti di [Mörtel:sg] – il f_yd "
            "maggiore della tabella 7."),
    "Bauwerksklasse {klasse}": "[Bauwerksklasse:sg] {klasse}",
    "Bauwerksklasse {klasse} und Zone {zone}":
        "[Bauwerksklasse:sg] {klasse} e [Erdbebenzone:sg] {zone}",
    (
        "Am Kopf des Pfeilers {pf.name} drücken die Lasten nicht: unbewehrtes Mauerwerk trägt "
        "keinen Zug (SIA 266:2015, 4.1.2) – nicht erfüllt."):
        (
            "In testa [Pfeiler:al] {pf.name} [Last:i] non comprimono: [Mauerwerk:il] non armata "
            "non porta trazione (SIA 266:2015, 4.1.2) – non soddisfatto."),
    (
        "Auf beiden Seiten mindestens 10 mm mineralischer Verputz – er zählt im Brand nur, wo auch"
        " die Stossfugen vollfugig sind."):
        (
            "Almeno 10 mm di [Verputz:sg] minerale su entrambi i lati – in caso di [Brand:sg] "
            "conta solo dove anche [Stossfuge:i] sono completamente riempiti."),
    "Breite, von der der Pfeiler Querlast bekommt":
        "Larghezza di cui [Pfeiler:il] riprende [Querlast:il]",
    (
        "Das Gebäude ist regelmässig nach SIA 261, und jede Wand erfüllt Gl. (27) – das Werkzeug "
        "prüft Gl. (27) an jedem Pfeiler."):
        (
            "[Gebäude:Il] è regolare secondo SIA 261 e ogni [Wand:sg] soddisfa l’eq. (27) – lo "
            "strumento controlla l’eq. (27) su ogni [Pfeiler:sg]."),
    (
        "Die Ersatzkraft des Erdbebens quer zur Wand aus ihrem Eigengewicht, nach SIA 261:2020, "
        "Gl. (49) – in beiden Richtungen."):
        (
            "[Ersatzkraft:Il] sismica trasversale [Wand:al] dovuta al suo [Eigengewicht:sg], "
            "secondo SIA 261:2020, eq. (49) – in entrambe le direzioni."),
    (
        "Eine Aussenwand: die Decke liegt nur auf einem Teil ihrer Dicke, etwa hinter einer "
        "Dämmung am Rand – wie tief, sagt die Einbindetiefe a_D (5.1.3.4)."):
        (
            "[Wand:Un] esterna: [Decke:il] poggia solo su una parte del suo spessore, per esempio "
            "dietro un isolamento [Rand:al] – quanto in profondità, lo dice [Einbindetiefe:il] a_D"
            " (5.1.3.4)."),
    (
        "Mauerwerk mit erhöhtem Verformungsvermögen, durch Versuche nachgewiesen (4.7.2) – das "
        "prüft das Werkzeug nicht."):
        (
            "[Mauerwerk:Sg] con [Verformungsvermögen:sg] maggiore, comprovata da prove (4.7.2) – "
            "lo strumento non lo controlla."),
    (
        "Mit den Bemessungswerten der Lasten, etwa 1.35 · g + 1.5 · q: Normalkraft, Teilflächen, "
        "Schub, Querlast und Erdbeben."):
        (
            "Con [Bemessungswert:i] [Last:dei], ad es. 1.35 · g + 1.5 · q: [Normalkraft:sg], "
            "superfici parziali, [Schub:sg], [Querlast:sg] e [Erdbeben:sg]."),
    (
        "Quasi-ständig, etwa g + 0.3 · q: Rissbreite, Stockwerksverschiebung und Randdehnung nach "
        "Tabelle 8, dazu die Lasten im Brand."):
        (
            "Quasi permanente, ad es. g + 0.3 · q: [Rissbreite:sg], [Verschiebung:sg] di "
            "interpiano e [Dehnung:sg] [Rand:al] secondo la tabella 8, inoltre [Last:i] in caso di"
            " [Brand:sg]."),
    (
        "Quer zur Wand, positiv zur Seite, von der aus man die Ansicht sieht – etwa wenn die Wand "
        "nicht mittig auf der Decke darunter steht."):
        (
            "Trasversalmente [Wand:al], positivo verso il lato da cui si guarda [Ansicht:il] – ad "
            "es. quando [Wand:il] non è centrata [Decke:sul] sottostante."),
    (
        "Wie hoch eine Lage ist, Stein und Lagerfuge: über sie summiert sich die Dehnung des "
        "gezogenen Randes zur Rissbreite."):
        (
            "Altezza di un corso, [Mauerstein:sg] e [Lagerfuge:sg]: su di esso [Dehnung:il] "
            "[Rand:del] teso si somma fino a dare [Rissbreite:il]."),
    (
        "Über die Dicke liegen mehrere Steine, die sich quer und längs überlappen – alle "
        "Bemessungswerte der Tabelle 7 mal 0.85."):
        (
            "Nello spessore si trovano più [Mauerstein:pl] che si sovrappongono in senso "
            "trasversale e longitudinale – tutti [Bemessungswert:i] della tabella 7 moltiplicati "
            "per 0.85."),
    "{wann}: r ≤ {r:.2f} mm, v ≤ {v:g} · h_w, ε ≤ {epsilon:.1f} ‰.":
        "{wann}: r ≤ {r:.2f} mm, v ≤ {v:g} · h_w, ε ≤ {epsilon:.1f} ‰.",
    "an eine Betonwand, gedübelt": "a [Wand:un] in [Beton:sg], fissato con tasselli",
    "an eine Betonwand, die Schiene einbetoniert":
        "a [Wand:un] in [Beton:sg], binario annegato nel getto",
    "{typ} {wo}, V = {v:.1f} kN, Z = {z:.1f} kN": "{typ} {wo}, V = {v:.1f} kN, Z = {z:.1f} kN",
    "an Mauerwerk": "[Mauerwerk:al]",
    "Quellen: {quellen}.": "Fonti: {quellen}.",
    "Mauerwerk: {name}": "[Mauerwerk:Sg]: {name}",
}
