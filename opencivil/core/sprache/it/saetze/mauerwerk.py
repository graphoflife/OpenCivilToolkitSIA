# Die Sätze aus opencivil/mauerwerk/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bemessungswerte": "[Bemessungswert:Pl]",
    "Länge eines Steins": "Lunghezza di [Mauerstein:un]",
    "Längs der Wand": "Lungo [Wand:il]",
    "Masse": "Dimensioni",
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
    ", Zeile {zeile}": ", riga {zeile}",
    "Am Fuss des Pfeilers wirkt keine Normalkraft: E_d/R_d = 0.":
        "Al piede [Pfeiler:del] non agisce alcuno [Normalkraft:sg]: E_d/R_d = 0.",
    "Am Kopf greifen keine Lasten an, nur das Eigengewicht, mittig: e_o = 0.":
        "In testa non agiscono [Last:pl], solo [Eigengewicht:il], centrato: e_o = 0.",
    "Am Kopf ist der Pfeiler nicht gedrückt: dort trägt er nichts.":
        "In testa [Pfeiler:il] non è compresso: lì non porta nulla.",
    (
        "Auf der Länge l_2 findet die Wand unter N_xd kein Gleichgewicht – siehe den Nachweis der "
        "Normalkraft: vereinfacht t_nom = 0.25 · t_w (4.3.3.1)."):
        (
            "Sulla lunghezza l_2 [Wand:il] non trova [Gleichgewicht:sg] sotto N_xd – vedi "
            "[Nachweis:il] [Normalkraft:del]: semplificato t_nom = 0.25 · t_w (4.3.3.1)."),
    "Auflagerlänge des Sturzes": "Lunghezza d’appoggio [Sturz:del]",
    "Ausmitte am Fuss, Vorgabe der Wand": "[Ausmitte:Sg] al piede, dato [Wand:del]",
    "Ausmitte am Kopf": "[Ausmitte:Sg] in testa",
    "Ausmitte am Kopf – sie bleibt, wenn die Lasten wachsen":
        "[Ausmitte:Sg] in testa – resta invariata quando [Last:i] aumentano",
    "Ausmitte der Wand unter Normalkraft und Querlast, w(x) nach Figur 3":
        (
            "[Ausmitte:Sg] [Wand:del] sotto [Normalkraft:sg] e [Querlast:sg], w(x) secondo la "
            "figura 3"),
    "Ausnutzungsgrad im Brand": "Grado di utilizzo in caso di [Brand:sg]",
    (
        "Bei k_N = {k} erreicht die Ausmitte {wo} mit {e_max:.0f} mm die Grenze nach Gl. (6) und "
        "Figur 4."):
        (
            "Con k_N = {k} [Ausmitte:il] {wo} raggiunge il limite secondo l’eq. (6) e la figura 4 "
            "con {e_max:.0f} mm."),
    "Beide Enden": "Entrambe le estremità",
    "Beiwert der Normalkraft nach Theorie 2. Ordnung":
        "Coefficiente [Normalkraft:del] secondo la teoria del secondo ordine",
    "Beiwert der Normalkraft, gerechnet nach Theorie 2. Ordnung":
        "Coefficiente [Normalkraft:del], calcolato secondo la teoria del secondo ordine",
    "Beiwert der Rissbreite": "Coefficiente dell’[Rissbreite:sg]",
    "Beiwert der Teilflächenpressung": "Coefficiente di pressione localizzata",
    "Bemessungswert des Reibungsbeiwerts in den Lagerfugen, aus dem Mauerwerk":
        "[Bemessungswert:Sg] del coefficiente d’attrito nei [Lagerfuge:pl], dalla [Mauerwerk:sg]",
    "Bezugsbreite eines Pfeilers aus {befund.sorte}, allseitig verputzt":
        "Larghezza di riferimento di [Pfeiler:un] in {befund.sorte}, intonacato su tutti i lati",
    "Bezugsbreite eines Pfeilers aus {befund.sorte}, unverputzt":
        "Larghezza di riferimento di [Pfeiler:un] in {befund.sorte}, senza [Verputz:sg]",
    "Bezugsbreite im Brand": "Larghezza di riferimento in caso di [Brand:sg]",
    "Bezugswert der Knicklänge": "Valore di riferimento della [Knicklänge:sg]",
    "Breite des Pfeilers": "Larghezza [Pfeiler:del]",
    (
        "Breite, von der der Pfeiler Querlast bekommt: von {links:.2f} m bis {rechts:.2f} m, bis "
        "zur Mitte der Öffnungen neben ihm, am Ende der Wand bis zu diesem"):
        (
            "Larghezza da cui [Pfeiler:il] riceve [Querlast:sg]: da {links:.2f} m a {rechts:.2f} "
            "m, fino a metà delle [Öffnung:pl] adiacenti, all’estremità [Wand:del] fino a questa"),
    (
        "Das Erdbeben wirkt in beiden Richtungen. {richtungen}. Massgebend ist die erste, sie "
        "steht hier."):
        (
            "[Erdbeben:Il] agisce in entrambe le direzioni. {richtungen}. Determinante è la prima,"
            " riportata qui."),
    (
        "Das Moment in der Wandebene dehnt einen Rand des Pfeilers, die Normalkraft drückt ihn "
        "zusammen. Bleibt mehr Dehnung, als Tabelle 8 zulässt, reisst die Lagerfuge dort auf."):
        (
            "[Moment:Il] complanare [Wand:al] allunga [Rand:un] [Pfeiler:del], [Normalkraft:il] lo"
            " comprime. Se resta più [Dehnung:sg] di quanto ammette la tabella 8, [Lagerfuge:il] "
            "lì si apre."),
    (
        "Den Lastabtrag in der Wand regelt die Norm nicht; so verteilt das Werkzeug die Lasten "
        "nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Norm:Il] non regola la discesa [Last:dei] [Wand:nel]; lo strumento ripartisce così "
            "[Last:i] per impostazione, non verificato [Norm:nel]."),
    "Der Kopf ist eingespannt: das Moment der Ausmitten der Lasten nimmt die Einspannung auf.":
        (
            "La testa è incastrata: [Einspannung:il] assorbe [Moment:il] delle [Ausmitte:pl] "
            "[Last:dei]."),
    (
        "Der Pfeiler trägt auch Schub, und die Normalkraft steht quer zur Wand ausmittig: statt "
        "Gl. (11) gilt Gl. (17), mit der gedrückten Länge l_2 statt l_w (4.3.3.1)."):
        (
            "[Pfeiler:Il] porta anche [Schub:sg], e [Normalkraft:il] è eccentrico trasversalmente "
            "[Wand:al]: invece dell’eq. (11) vale l’eq. (17), con la lunghezza compressa l_2 "
            "invece di l_w (4.3.3.1)."),
    (
        "Der Pfeiler {pf.name} ist {ende.wo} nicht gedrückt: ohne Normalkraft trägt unbewehrtes "
        "Mauerwerk keinen Schub (SIA 266:2015, 4.1.2) – nicht erfüllt."):
        (
            "[Pfeiler:Il] {pf.name} non è compresso {ende.wo}: senza [Normalkraft:sg] "
            "[Mauerwerk:il] non armata non porta [Schub:sg] (SIA 266:2015, 4.1.2) – non "
            "soddisfatto."),
    "Der Rand bleibt an beiden Enden gedrückt, keine Zugdehnung.":
        "[Rand:Il] resta compresso a entrambe le estremità, nessuna [Dehnung:sg] di trazione.",
    "Der Rand bleibt {ende.wo} gedrückt.": "[Rand:Il] resta compresso {ende.wo}.",
    "Dicke, auf der die Strebe trägt": "Spessore su cui porta [Druckstrebe:il]",
    "Die Ausmitte der verformten Wand, nirgends grösser":
        "[Ausmitte:Il] [Wand:del] deformata, in nessun punto maggiore",
    (
        "Die Ausmitte liegt über 0.375 · t_w = {grenze:.0f} mm, wo Figur 3 endet: die Rissbreite "
        "lässt sich nicht rechnen."):
        (
            "[Ausmitte:Il] supera 0.375 · t_w = {grenze:.0f} mm, dove finisce la figura 3: "
            "[Rissbreite:il] non si può calcolare."),
    (
        "Die Lasten gehen lotrecht nach unten. Was über einem Pfeiler liegt, trägt er, samt seinem"
        " eigenen Gewicht. Was über einer Öffnung liegt, trägt ihr Sturz: über einem seiner "
        "Auflager ganz dieses, über der Öffnung als einfacher Balken zwischen den Mitten der "
        "Auflager. Seine Auflagerkräfte gehen weiter nach unten, in den Pfeiler darunter oder auf "
        "den nächsten Sturz. Was unter einer Öffnung liegt, etwa eine Brüstung, geht neben den "
        "Pfeilern in den Fuss. Die Ausmitte einer Last wirkt am Kopf der Pfeiler, die sie tragen; "
        "ein Sturz wiegt wie Mauerwerk. Die Ausmitte am Kopf ist die der Lasten allein: das "
        "Eigengewicht kommt erst darunter dazu."):
        (
            "[Last:I] scendono verticalmente. Ciò che sta sopra [Pfeiler:un] è portato da esso, "
            "insieme al suo peso. Ciò che sta sopra [Öffnung:un] è portato dal suo [Sturz:sg]: "
            "sopra uno dei suoi [Auflager:pl] interamente da questo, sopra [Öffnung:il] come "
            "[Balken:sg] semplice tra i centri degli [Auflager:pl]. Le sue [Auflagerkraft:pl] "
            "scendono ulteriormente, nel [Pfeiler:sg] sottostante o sull’[Sturz:sg] successivo. "
            "Ciò che sta sotto [Öffnung:un], per esempio un parapetto, scende al piede accanto ai "
            "[Pfeiler:pl]. [Ausmitte:Il] di [Last:un] agisce in testa ai [Pfeiler:pl] che lo "
            "portano; [Sturz:un] pesa come la [Mauerwerk:sg]. [Ausmitte:Il] in testa è quella dei "
            "soli [Last:pl]: [Eigengewicht:il] si aggiunge solo sotto."),
    "Die Lastfälle charakteristisch, die Kombinationen mit ihren Beiwerten.":
        (
            "[Lastfall:I] con i loro [charakteristischer Wert:pl], le combinazioni con i loro "
            "coefficienti."),
    (
        "Die Querkraft geht mit der Normalkraft als geneigte Druckstrebe durch den Pfeiler. "
        "Geneigt trägt Mauerwerk nur f_yd (Figur 7), und an seinen Enden nur auf der gedrückten "
        "Länge l_2, wo die Resultierende hinkommt. Darum vergleicht der Nachweis Normalkräfte: je "
        "schräger die Strebe, desto weniger Normalkraft trägt sie."):
        (
            "[Querkraft:Il] attraversa [Pfeiler:il] insieme allo [Normalkraft:sg] come "
            "[Druckstrebe:sg] inclinato. Se inclinata, [Mauerwerk:il] porta solo f_yd (figura 7), "
            "e alle sue estremità solo sulla lunghezza compressa l_2, dove arriva la risultante. "
            "Per questo [Nachweis:il] confronta [Normalkraft:pl]: più [Druckstrebe:il] è "
            "inclinato, meno [Normalkraft:sg] porta."),
    (
        "Die Querlast p = {p_q:.2f} kN/m² auf der Breite b_q = {b_q:.2f} m, von der der Pfeiler "
        "sie bekommt, gibt in halber Höhe die Ausmitte p · b_q · h_w²/(8 · N_m) = {e_1:.1f} mm "
        "nach Theorie 1. Ordnung; die Rechnung nimmt sie in die verformte Wand mit (4.4.4)."):
        (
            "[Querlast:Il] p = {p_q:.2f} kN/m² sulla larghezza b_q = {b_q:.2f} m da cui "
            "[Pfeiler:il] lo riceve dà a metà altezza [Ausmitte:il] p · b_q · h_w²/(8 · N_m) = "
            "{e_1:.1f} mm secondo la teoria del primo ordine; [Berechnung:il] la include nella "
            "[Wand:sg] deformata (4.4.4)."),
    (
        "Die Steine zweier Lagen müssen sich überdecken, damit die Stossfugen nicht übereinander "
        "liegen und die Wand als Ganzes trägt: längs der Wand um einen Teil der Länge eines "
        "Steins, im Verband auch quer zur Wand."):
        (
            "[Mauerstein:I] di due corsi devono sovrapporsi, affinché [Stossfuge:i] non siano "
            "allineati e [Wand:il] porti come un tutto: lungo [Wand:il] di una parte della "
            "lunghezza di [Mauerstein:un], nella [Mauerwerk:sg] ammorsata anche trasversalmente "
            "[Wand:al]."),
    (
        "Die Stossfugen sind nicht vollfugig vermauert: ein waagrechtes Gewölbe ginge durch sie "
        "({REFERENZ_VOLLFUGIG}) und zählt nicht."):
        (
            "[Stossfuge:I] non sono completamente riempiti: [Gewölbe:un] orizzontale li "
            "attraverserebbe ({REFERENZ_VOLLFUGIG}) e non conta."),
    "Die Wand hat Öffnungen: das waagrechte Gewölbe zählt nur ohne – nach Vorgabe.":
        (
            "[Wand:Il] ha [Öffnung:pl]: [Gewölbe:il] orizzontale conta solo senza – per "
            "impostazione."),
    "Die Wand ist nicht links und rechts gehalten: kein waagrechtes Gewölbe.":
        "[Wand:Il] non è trattenuta a sinistra e a destra: [Gewölbe:nessun] orizzontale.",
    "Die Wand rechnet nicht: {erste.text}": "[Wand:Il] non si calcola: {erste.text}",
    (
        "Die Wand schwingt so wie das Gebäude, T_a = T_1: dann ist die Klammer der Gl. (49) am "
        "grössten, und ihre untere Grenze gilt nie – nach Vorgabe, nicht nachgeschlagen, auch für "
        "eine tragende Wand. Die Kraft wirkt in beiden Richtungen."):
        (
            "[Wand:Il] vibra come [Gebäude:il], T_a = T_1: allora la parentesi dell’eq. (49) è "
            "massima, e il suo limite inferiore non vale mai – per impostazione, non verificato "
            "[Norm:nel], anche per [Wand:un] portante. La forza agisce in entrambe le direzioni."),
    "Die Wand trägt ausser ihrem Eigengewicht Lasten":
        "[Wand:Il] porta [Last:pl] oltre al proprio [Eigengewicht:sg]",
    (
        "Die waagrechten Lasten nimmt die Wand als Scheibe auf. Über den Öffnungen ist sie starr –"
        " Stürze, Mauerwerk und Decke –, und dort greifen die Lasten an. Jeder Pfeiler ist am Fuss"
        " der Wand eingespannt und oben an den starren Teil angeschlossen, am oberen Rand der "
        "höchsten Öffnung neben ihm; Brüstungen zählen nicht. Er wirkt ungerissen, mit E_xd · I "
        "auf Biegung, G_d · A / 1.2 auf Schub und E_xd · A längs. Steht nur ein Pfeiler da, ist er"
        " ein Kragarm; mit mehreren kippt die Wand, und die Pfeiler bekommen dazu Normalkräfte – "
        "sie stehen schon in der Normalkraft am Fuss. Die lotrechten Lasten stehen nicht immer "
        "über der Mitte der Pfeiler, die sie tragen; ihr Moment M_v um diese Mitten gleicht der "
        "starre Teil aus und gibt es den Pfeilern nach ihrer Biegesteifigkeit, je b³, an Fuss und "
        "Kopf. Am Kopf ist das Moment das am Fuss weniger V · h_P. Die Normalkraft am Kopf ist, "
        "was von oben in den Pfeiler geht: sein eigenes Gewicht kommt erst darunter dazu, ebenso, "
        "was der Sturz einer tieferen Öffnung abgibt."):
        (
            "[Wand:Il] riprende [Last:i] orizzontali come [Scheibe:sg]. Sopra le [Öffnung:pl] è "
            "rigida – [Sturz:pl], [Mauerwerk:sg] e [Decke:sg] –, e lì agiscono [Last:i]. Ogni "
            "[Pfeiler:sg] è incastrato al piede [Wand:del] e collegato in alto alla parte rigida, "
            "al [Rand:sg] superiore della più alta [Öffnung:sg] adiacente; i parapetti non "
            "contano. Agisce non fessurato, con E_xd · I a [Biegung:sg], G_d · A / 1.2 a "
            "[Schub:sg] e E_xd · A in senso assiale. Se c’è un solo [Pfeiler:sg], è [Kragarm:un]; "
            "con più, [Wand:il] si ribalta e [Pfeiler:i] ricevono in aggiunta [Normalkraft:pl] – "
            "sono già compresi nello [Normalkraft:sg] al piede. [Last:I] verticali non stanno "
            "sempre sopra il centro dei [Pfeiler:pl] che li portano; il loro [Moment:sg] M_v "
            "attorno a questi centri è equilibrato dalla parte rigida, che lo ripartisce ai "
            "[Pfeiler:pl] secondo la loro [Biegesteifigkeit:sg], proporzionale a b³, al piede e in"
            " testa. In testa [Moment:il] è quello al piede meno V · h_P. [Normalkraft:Il] in "
            "testa è ciò che entra dall’alto nel [Pfeiler:sg]: il suo peso si aggiunge solo sotto,"
            " come pure ciò che trasmette [Sturz:il] di [Öffnung:un] più bassa."),
    "Druckfestigkeit der Wand": "[Druckfestigkeit:Sg] [Wand:del]",
    "Druckfestigkeit der Wand parallel zu den Lagerfugen":
        "[Druckfestigkeit:Sg] [Wand:del] parallela ai [Lagerfuge:pl]",
    (
        "Durchbiegung der Wand als waagrechter Streifen zwischen den Rändern, elastisch und "
        "ungerissen, mit E_xd"):
        (
            "[Durchbiegung:Sg] [Wand:del] come striscia orizzontale tra i [Rand:pl], elastica e "
            "non fessurata, con E_xd"),
    "Durchbiegung des waagrechten Streifens": "[Durchbiegung:Sg] della striscia orizzontale",
    "E_d/R_d < {AUSNUTZUNG}: t_F gilt, wie es in der Tabelle steht.":
        "E_d/R_d < {AUSNUTZUNG}: t_F vale come indicato nella tabella.",
    (
        "E_d/R_d lässt sich nicht bestimmen – {aus.begruendung} Das Werkzeug nimmt an, der Grad "
        "liege nicht unter {AUSNUTZUNG}."):
        (
            "E_d/R_d non si può determinare – {aus.begruendung} Lo strumento assume che il grado "
            "non sia inferiore a {AUSNUTZUNG}."),
    "E_d/R_d ≥ {AUSNUTZUNG} und keine höhere Klasse: t_F + 25 mm.":
        "E_d/R_d ≥ {AUSNUTZUNG} e nessuna durata superiore: t_F + 25 mm.",
    "E_d/R_d ≥ {AUSNUTZUNG}: die nächsthöhere Klasse oder 25 mm mehr – das Kleinere genügt":
        (
            "E_d/R_d ≥ {AUSNUTZUNG}: la durata immediatamente superiore o 25 mm in più – basta il "
            "valore minore"),
    "Eigengewicht der Wand je m² Ansicht": "[Eigengewicht:Sg] [Wand:del] per m² di [Ansicht:sg]",
    "Eigengewicht der Wand je m² Ansicht, aus der Dichte ihres Mauerwerks":
        (
            "[Eigengewicht:Sg] [Wand:del] per m² di [Ansicht:sg], dalla massa volumica della sua "
            "[Mauerwerk:sg]"),
    (
        "Ein Sturz liegt an seinen Enden auf dem Mauerwerk auf und drückt es dort auf der Fläche "
        "A_0 = a · t_w. Liegt die Fläche mitten in einer grösseren, verteilt sich der Druck, und "
        "das Mauerwerk trägt mehr; am Rand der Öffnung kann er das nicht."):
        (
            "[Sturz:Un] poggia alle sue estremità sulla [Mauerwerk:sg] e la comprime sulla "
            "superficie A_0 = a · t_w. Se la superficie sta al centro di una più grande, la "
            "pressione si ripartisce e [Mauerwerk:il] porta di più; al [Rand:sg] dell’[Öffnung:sg]"
            " non può farlo."),
    (
        "Ein eingespannter Rand dreht sich nicht: dort ist w' = 0, und seine Ausmitte folgt aus "
        "dem Gleichgewicht. Die Wand ist in {knicken.TEILE} gleiche Stücke geteilt; die "
        "Normalkraft wächst in Schritten, die Ausmitten der Lasten bleiben, bis die Wand kein "
        "Gleichgewicht mehr findet oder ihre Ausmitte die Grenze erreicht."):
        (
            "[Rand:Un] incastrato non ruota: lì w' = 0, e la sua [Ausmitte:sg] risulta "
            "dall’[Gleichgewicht:sg]. [Wand:Il] è divisa in {knicken.TEILE} parti uguali; "
            "[Normalkraft:il] cresce a passi, le [Ausmitte:pl] [Last:dei] restano, finché "
            "[Wand:il] non trova più [Gleichgewicht:sg] o la sua [Ausmitte:sg] raggiunge il "
            "limite."),
    "Eine Last schiebt die Wand in ihrer Ebene: eine Schubwand":
        "[Last:Un] agisce complanare [Wand:al]: [Schubwand:un]",
    (
        "Eine Querlast wirkt gleichmässig über die ganze Wand, je m² Ansicht. Die von Hand ist "
        "positiv zur Seite, von der aus man die Ansicht sieht; die des Erdbebens wirkt in beiden "
        "Richtungen und steht als Betrag da. Was sie bewirkt, sagt der Nachweis «Querlast»."):
        (
            "[Querlast:Un] agisce uniformemente su tutta [Wand:il], per m² di [Ansicht:sg]. Quello"
            " inserito a mano è positivo verso il lato da cui si guarda [Ansicht:il]; quello del "
            "[Erdbeben:sg] agisce in entrambe le direzioni ed è indicato in valore assoluto. Il "
            "suo effetto lo indica [Nachweis:il] «[Querlast:Sg]»."),
    (
        "Eine Wand aus unbewehrtem Mauerwerk nach SIA 266:2015, gezeichnet in der Ansicht. "
        "Kohäsion und Zugfestigkeit des Mauerwerks zählen nicht (4.1.2), und quer zu ihrer Ebene "
        "ist die Wand gehalten (4.1.4). Die Zeichen der Norm: x steht senkrecht zu den Lagerfugen,"
        " also lotrecht, y längs der Wand (Figur 1)."):
        (
            "[Wand:Un] in [Mauerwerk:sg] non armata secondo SIA 266:2015, disegnata in "
            "[Ansicht:sg]. [Kohäsion:Il] e [Zugfestigkeit:il] della [Mauerwerk:sg] non contano "
            "(4.1.2), e in direzione trasversale [Wand:il] è trattenuta (4.1.4). I simboli "
            "[Norm:del]: x è perpendicolare ai [Lagerfuge:pl], quindi verticale, y lungo [Wand:il]"
            " (figura 1)."),
    (
        "Eine tragende Wand aus Mauerwerk braucht eine kleinste Dicke, absolut und im Verhältnis "
        "zur Höhe des Stockwerks; eine, die Schub in ihrer Ebene trägt, eine grössere."):
        (
            "[Wand:Un] portante in [Mauerwerk:sg] richiede uno spessore minimo, assoluto e in "
            "rapporto all’altezza del [Geschoss:sg]; quella che porta [Schub:sg] complanare, uno "
            "maggiore."),
    "Elastizitätsmodul der Wand": "[Elastizitätsmodul:Sg] [Wand:del]",
    "Erdbeben quer zur Wand – {q.name}": "[Erdbeben:Sg] trasversale [Wand:al] – {q.name}",
    "Ersatzkraft des Erdbebens je m² Wand":
        "[Ersatzkraft:Sg] del [Erdbeben:sg] per m² di [Wand:sg]",
    "Ersatzkraft des Erdbebens je m² Wand, mit T_a = T_1":
        "[Ersatzkraft:Sg] del [Erdbeben:sg] per m² di [Wand:sg], con T_a = T_1",
    "Es trägt das stärkere der beiden Gewölbe": "Porta la più resistente delle due [Gewölbe:pl]",
    "Es zählt die kürzere gedrückte Länge, die {ende.wo}.":
        "Conta la lunghezza compressa più corta, quella {ende.wo}.",
    "Fläche des Auflagers": "Superficie dell’[Auflager:sg]",
    "Fläche des Pfeilers": "Superficie [Pfeiler:del]",
    "Fläche mit demselben Schwerpunkt": "Superficie con lo stesso [Schwerpunkt:sg]",
    "Fläche mit demselben Schwerpunkt: am Rand der Öffnung A_0 selbst":
        "Superficie con lo stesso [Schwerpunkt:sg]: al [Rand:sg] dell’[Öffnung:sg], A_0 stessa",
    (
        "Für Verbandmauerwerk gelten alle Werte der Tabelle 7 mal {faktor} ({REFERENZ_VERBAND}); "
        "μ_d bleibt."):
        (
            "Per la [Mauerwerk:sg] ammorsata tutti i valori della tabella 7 sono moltiplicati per "
            "{faktor} ({REFERENZ_VERBAND}); μ_d resta."),
    "Für den Gebrauch ebenso E_xk und G_k – nach Vorgabe, nicht nachgeschlagen; φ bleibt.":
        (
            "Per l’[Gebrauchstauglichkeit:sg] lo stesso vale per E_xk e G_k – per impostazione, "
            "non verificato [Norm:nel]; φ resta."),
    "Gedrückte Länge am Kopf": "Lunghezza compressa in testa",
    "Gedrückte Länge {ende.wo}": "Lunghezza compressa {ende.wo}",
    (
        "Gefordert: {klasse}, nach der Zeile «{bauteil}» ({REFERENZ_BAUTEILE}). Mauerwerk "
        "{befund.mauerwerk}{wo}, {verputz}."):
        (
            "Richiesto: {klasse}, secondo la riga «{bauteil}» ({REFERENZ_BAUTEILE}). "
            "[Mauerwerk:Sg] {befund.mauerwerk}{wo}, {verputz}."),
    (
        "Geprüft wird am Fuss und am Kopf des Pfeilers, je mit ihrer Normalkraft und ihrem Moment:"
        " am Kopf fehlt der Normalkraft das Gewicht des Pfeilers, und im Rahmen mit dem starren "
        "Teil über den Öffnungen ist das Moment dort oft fast so gross wie am Fuss. Das strengere "
        "Ende urteilt."):
        (
            "Si controlla al piede e in testa [Pfeiler:del], ciascuno con il proprio "
            "[Normalkraft:sg] e [Moment:sg]: in testa allo [Normalkraft:sg] manca il peso "
            "[Pfeiler:del], e nel [Rahmen:sg] con la parte rigida sopra le [Öffnung:pl] "
            "[Moment:il] lì è spesso quasi grande come al piede. Decide l’estremità più severa."),
    (
        "Gerechnet wird immer nach Theorie 2. Ordnung, wie bei der Normalkraft: Gl. (19) und (20) "
        "erlaubten sonst, ihre Effekte zu vernachlässigen – so liegt die Rechnung auf der sicheren"
        " Seite. Dass Kopf, Fuss und gehaltene Ränder die Kräfte der Gewölbe aufnehmen und "
        "weiterleiten (4.3.4.5), prüft das Werkzeug nicht."):
        (
            "Si calcola sempre secondo la teoria del secondo ordine, come per lo [Normalkraft:sg]:"
            " le eq. (19) e (20) permetterebbero altrimenti di trascurarne gli effetti – così "
            "[Berechnung:il] resta dalla parte della sicurezza. Lo strumento non controlla che "
            "testa, piede e [Rand:pl] trattenuti assorbano e trasmettano le forze delle "
            "[Gewölbe:pl] (4.3.4.5)."),
    "Gleichgewicht der verformten Wand: Ausmitte der Last und Auslenkung w":
        (
            "[Gleichgewicht:Sg] della [Wand:sg] deformata: [Ausmitte:sg] del [Last:sg] e "
            "sbandamento w"),
    (
        "Grösste Ausmitte der verformten Wand unter N_xd, auf der Länge l_2 nach Theorie 2. "
        "Ordnung gerechnet"):
        (
            "Massima [Ausmitte:sg] della [Wand:sg] deformata sotto N_xd, calcolata sulla lunghezza"
            " l_2 secondo la teoria del secondo ordine"),
    "Grösste Ausmitte der verformten Wand, {wo}, nach Theorie 2. Ordnung":
        (
            "Massima [Ausmitte:sg] della [Wand:sg] deformata, {wo}, secondo la teoria del secondo "
            "ordine"),
    "Grösste Ausmitte quer zur Wand unter N_xd":
        "Massima [Ausmitte:sg] trasversale [Wand:al] sotto N_xd",
    "Grösste Ausmitte, Betrag": "Massima [Ausmitte:sg], valore assoluto",
    (
        "Grösste Querlast, die das lotrechte Gewölbe unter N_m trägt, nach Theorie 2. Ordnung "
        "gerechnet"):
        (
            "Massimo [Querlast:sg] che [Gewölbe:il] verticale porta sotto N_m, calcolato secondo "
            "la teoria del secondo ordine"),
    "Grösste Stockwerksverschiebung, {anteil:g} · h_w mit h_w = {r.hoehe:.2f} m":
        "Massimo [Verschiebung:sg] di interpiano, {anteil:g} · h_w con h_w = {r.hoehe:.2f} m",
    "Höhe der Wand": "Altezza [Wand:del]",
    "Höhe der Wand über dem Fundament": "Altezza [Wand:del] sopra la [Fundament:sg]",
    "Höhe des Pfeilers": "Altezza [Pfeiler:del]",
    "Höhe des Pfeilers bis zum starren Teil über den Öffnungen":
        "Altezza [Pfeiler:del] fino alla parte rigida sopra le [Öffnung:pl]",
    (
        "Ihr Widerstand, gerechnet wie im Nachweis der Normalkraft, mit den Ausmitten dieser "
        "Kombination"):
        (
            "La sua [Widerstand:sg], calcolata come [Nachweis:nel] [Normalkraft:del], con le "
            "[Ausmitte:pl] di questa combinazione"),
    (
        "Im Brand erwärmt sich die Wand von einer Seite oder von beiden. Wie dick sie sein muss, "
        "damit sie die geforderte Zeit trägt oder Flammen und Hitze zurückhält, nennt Tabelle 10 "
        "je Art der Steine, mit und ohne Verputz."):
        (
            "In caso di [Brand:sg] [Wand:il] si riscalda da un lato o da entrambi. Lo spessore "
            "necessario affinché porti per il tempo richiesto o trattenga fiamme e calore è dato "
            "dalla tabella 10 per ogni tipo di [Mauerstein:sg], con e senza [Verputz:sg]."),
    "In der Ebene der Wand": "Complanare [Wand:al]",
    "Kleinste Dicke einer tragenden Wand": "Spessore minimo di [Wand:un] portante",
    "Kleinstes Überbindemass längs der Wand": "Sovrapposizione minima lungo [Wand:il]",
    "Kleinstes Überbindemass quer zur Wand, im Verband":
        "Sovrapposizione minima trasversale [Wand:al], [Mauerwerk:sg] ammorsata",
    (
        "Kopf {w.kopf.beschriftung}, Fuss {w.fuss.beschriftung}; links {w.links.beschriftung}, "
        "rechts {w.rechts.beschriftung}."):
        (
            "Testa {w.kopf.beschriftung}, piede {w.fuss.beschriftung}; a sinistra "
            "{w.links.beschriftung}, a destra {w.rechts.beschriftung}."),
    "Kraft des Sturzauflagers, aus dem Lastabtrag":
        "Forza all’[Auflager:sg] [Sturz:del], dalla discesa [Last:dei]",
    "Kräfte der Sturzauflager, in kN": "Forze agli [Auflager:pl] degli [Sturz:pl], in kN",
    "Krümmung der Wand unter der Ausmitte e_z, bis e_z = 0.375 · t_w":
        "[Krümmung:Sg] [Wand:del] sotto [Ausmitte:il] e_z, fino a e_z = 0.375 · t_w",
    (
        "L/t_w = {schlankheit:.2f} > 15: Gl. (19) gilt nicht, das waagrechte Gewölbe zählt nicht –"
        " nach Vorgabe, nicht nachgeschlagen."):
        (
            "L/t_w = {schlankheit:.2f} > 15: l’eq. (19) non vale, [Gewölbe:il] orizzontale non "
            "conta – per impostazione, non verificato [Norm:nel]."),
    (
        "L/t_w = {schlankheit:.2f} ≤ 15 ({REFERENZ_GL_19}) und w_d ≤ 0.002 · L = {grenze:.2f} mm: "
        "die Effekte 2. Ordnung bleiben weg (4.3.4.1)."):
        (
            "L/t_w = {schlankheit:.2f} ≤ 15 ({REFERENZ_GL_19}) e w_d ≤ 0.002 · L = {grenze:.2f} "
            "mm: gli effetti del secondo ordine sono trascurati (4.3.4.1)."),
    "Lastabtrag": "Discesa [Last:dei]",
    (
        "Liegt eine Decke nur auf einem Teil einer Aussenwand, etwa hinter einer Dämmung am Rand, "
        "drückt sie die Wand ausmittig. Eine dünne Aussenwand muss die Decke darum über ihre ganze"
        " Dicke tragen, eine dickere genügend tief."):
        (
            "Se [Decke:un] poggia solo su una parte di [Wand:un] esterna, per esempio dietro un "
            "isolamento al [Rand:sg], carica [Wand:il] in modo eccentrico. [Wand:Un] esterna "
            "sottile deve quindi portare [Decke:il] su tutto il suo spessore, una più spessa per "
            "una profondità sufficiente."),
    "MURINOX für {t:.0f} mm, Edelstahl": "MURINOX per {t:.0f} mm, acciaio inossidabile",
    "Massgebend ist «{b.titel}».": "Determinante è «{b.titel}».",
    "Mauerwerkswand": "[Wand:Sg] in [Mauerwerk:sg]",
    "Mindestbreite des Pfeilers im Brand": "Larghezza minima [Pfeiler:del] in caso di [Brand:sg]",
    "Mindestdicke der nächsthöheren Klasse":
        "Spessore minimo della durata immediatamente superiore",
    "Mindestdicke für {zeile} {minuten}, Zeile {tabellenzeile}, {verputz}":
        "Spessore minimo per {zeile} {minuten}, riga {tabellenzeile}, {verputz}",
    "Mindestdicke für {zeile} {naechste}, die nächsthöhere Klasse":
        "Spessore minimo per {zeile} {naechste}, la durata immediatamente superiore",
    "Mindestdicke im Brand, ausgenutzt":
        "Spessore minimo in caso di [Brand:sg], fortemente sollecitata",
    "Mindestfläche des Pfeilers im Brand": "Superficie minima [Pfeiler:del] in caso di [Brand:sg]",
    "Moment der Ausmitten am Kopf": "[Moment:Sg] delle [Ausmitte:pl] in testa",
    "Moment der Ausmitten am Kopf der Pfeiler, in kNm":
        "[Moment:Sg] delle [Ausmitte:pl] in testa ai [Pfeiler:pl], in kNm",
    "Moment der Ausmitten der Lasten am Kopf, aus dem Lastabtrag":
        "[Moment:Sg] delle [Ausmitte:pl] [Last:dei] in testa, dalla discesa [Last:dei]",
    (
        "Moment der lotrechten Lasten um die Mitten der Pfeiler, die sie tragen, positiv, wenn sie"
        " rechts davon stehen, in kNm"):
        (
            "[Moment:Sg] [Last:dei] verticali attorno ai centri dei [Pfeiler:pl] che li portano, "
            "positivo se si trovano alla loro destra, in kNm"),
    (
        "Moment in der Wandebene am Fuss der Pfeiler, positiv, wenn es die Resultierende nach "
        "rechts schiebt, in kNm"):
        (
            "[Moment:Sg] complanare [Wand:al] al piede dei [Pfeiler:pl], positivo se sposta la "
            "risultante verso destra, in kNm"),
    "Moment in der Wandebene am Kopf der Pfeiler, ebenso gezählt, in kNm":
        (
            "[Moment:Sg] complanare [Wand:al] in testa ai [Pfeiler:pl], stessa convenzione di "
            "segno, in kNm"),
    "Moment in der Wandebene am Kopf des Pfeilers":
        "[Moment:Sg] complanare [Wand:al] in testa [Pfeiler:al]",
    (
        "Moment in der Wandebene am Kopf des Pfeilers, M_z − V · h, aus der Scheibe – positiv, "
        "wenn es die Resultierende nach rechts schiebt"):
        (
            "[Moment:Sg] complanare [Wand:al] in testa [Pfeiler:al], M_z − V · h, dalla "
            "[Scheibe:sg] – positivo se sposta la risultante verso destra"),
    "Moment in der Wandebene {ende.wo} des Pfeilers, M_z1 + V · h, aus der Scheibe – sein Betrag":
        (
            "[Moment:Sg] complanare [Wand:al] {ende.wo} [Pfeiler:del], M_z1 + V · h, dalla "
            "[Scheibe:sg] – il suo valore assoluto"),
    "Moment in der Wandebene {ende.wo} des Pfeilers, M_z1, aus der Scheibe – sein Betrag":
        (
            "[Moment:Sg] complanare [Wand:al] {ende.wo} [Pfeiler:del], M_z1, dalla [Scheibe:sg] – "
            "il suo valore assoluto"),
    "Moment in der Wandebene {ende.wo} des Pfeilers, aus dem Lastabtrag – sein Betrag":
        (
            "[Moment:Sg] complanare [Wand:al] {ende.wo} [Pfeiler:del], dalla discesa [Last:dei] – "
            "il suo valore assoluto"),
    "Neigung der Druckstrebe": "Inclinazione del [Druckstrebe:sg]",
    "Neigung der Druckstrebe gegen die Lotrechte, in Grad":
        "Inclinazione del [Druckstrebe:sg] rispetto alla verticale, in gradi",
    (
        "Noch keine Kombination des Gebrauchs – Rissbreite und Verformungen bleiben ungeprüft. "
        "Unter «Lastkombinationen» bei einer die Art «Gebrauch» wählen."):
        (
            "Ancora nessuna combinazione di [Gebrauchstauglichkeit:sg] – [Rissbreite:il] e le "
            "[Verformung:pl] restano non verificate. In «[Lastkombination:Pl]» scegliere per una "
            "di esse il tipo «[Gebrauchstauglichkeit:Sg]»."),
    (
        "Noch keine Kombination des Gebrauchs – sie gibt die Lasten im Brand. Unter "
        "«Lastkombinationen» bei einer die Art «Gebrauch» wählen."):
        (
            "Ancora nessuna combinazione di [Gebrauchstauglichkeit:sg] – fornisce [Last:i] in caso"
            " di [Brand:sg]. In «[Lastkombination:Pl]» scegliere per una di esse il tipo "
            "«[Gebrauchstauglichkeit:Sg]»."),
    "Normalkraft am Fuss der Pfeiler, Druck positiv, in kN":
        "[Normalkraft:Sg] al piede dei [Pfeiler:pl], compressione positiva, in kN",
    "Normalkraft am Fuss des Pfeilers in dieser Kombination, aus dem Lastabtrag":
        (
            "[Normalkraft:Sg] al piede [Pfeiler:del] in questa combinazione, dalla discesa "
            "[Last:dei]"),
    "Normalkraft am Fuss des Pfeilers, aus dem Lastabtrag":
        "[Normalkraft:Sg] al piede [Pfeiler:del], dalla discesa [Last:dei]",
    "Normalkraft am Kopf der Pfeiler, Druck positiv, in kN":
        "[Normalkraft:Sg] in testa ai [Pfeiler:pl], compressione positiva, in kN",
    "Normalkraft am Kopf des Pfeilers": "[Normalkraft:Sg] in testa [Pfeiler:al]",
    "Normalkraft am Kopf des Pfeilers, aus dem Lastabtrag":
        "[Normalkraft:Sg] in testa [Pfeiler:al], dalla discesa [Last:dei]",
    "Normalkraft aus den Lasten allein, ohne das Eigengewicht der Wand, aus dem Lastabtrag":
        (
            "[Normalkraft:Sg] dovuto ai soli [Last:pl], senza [Eigengewicht:il] [Wand:del], dalla "
            "discesa [Last:dei]"),
    "Normalkraft aus den Lasten am Kopf der Pfeiler, ohne Eigengewicht, in kN":
        (
            "[Normalkraft:Sg] dovuto ai [Last:pl] in testa ai [Pfeiler:pl], senza "
            "[Eigengewicht:sg], in kN"),
    "Normalkraft aus den Lasten am Kopf, ohne Eigengewicht":
        "[Normalkraft:Sg] dovuto ai [Last:pl] in testa, senza [Eigengewicht:sg]",
    "Normalkraft aus den Lasten, ohne Eigengewicht":
        "[Normalkraft:Sg] dovuto ai [Last:pl], senza [Eigengewicht:sg]",
    (
        "Normalkraft aus den waagrechten Lasten, Druck positiv, in kN – schon in der Normalkraft "
        "am Fuss"):
        (
            "[Normalkraft:Sg] dovuto ai [Last:pl] orizzontali, compressione positiva, in kN – già "
            "compreso nello [Normalkraft:sg] al piede"),
    "Normalkraft im Brand am Fuss des Pfeilers":
        "[Normalkraft:Sg] in caso di [Brand:sg] al piede [Pfeiler:del]",
    "Normalkraft in halber Höhe": "[Normalkraft:Sg] a metà altezza",
    (
        "Normalkraft in halber Höhe: die Lasten am Kopf und die Hälfte des Eigengewichts, das bis "
        "zum Fuss dazukommt"):
        (
            "[Normalkraft:Sg] a metà altezza: [Last:i] in testa e la metà del [Eigengewicht:sg] "
            "che si aggiunge fino al piede"),
    "Ohne Normalkraft in halber Höhe trägt das lotrechte Gewölbe nichts.":
        "Senza [Normalkraft:sg] a metà altezza [Gewölbe:il] verticale non porta nulla.",
    "Pfeiler der Scheibe – h_P vom Fuss der Wand bis zum starren Teil, dazu ihr Anteil an M_v":
        (
            "[Pfeiler:Pl] della [Scheibe:sg] – h_P dal piede [Wand:del] fino alla parte rigida, "
            "con la loro quota di M_v"),
    "Pfeiler – zwischen den Öffnungen und an den Enden der Wand":
        "[Pfeiler:Pl] – tra le [Öffnung:pl] e alle estremità [Wand:del]",
    (
        "Quer zu ihrer Ebene trägt eine Wand aus unbewehrtem Mauerwerk über Druckgewölbe: lotrecht"
        " zwischen Kopf und Fuss mit ihrer Normalkraft, und waagrecht zwischen gehaltenen Rändern "
        "(Figur 11). Das lotrechte Gewölbe ist die verformte Wand: die Querlast gibt ihr eine "
        "Ausmitte dazu, und wie bei der Normalkraft darf diese nirgends über die Grenze der Figur "
        "4."):
        (
            "In direzione trasversale [Wand:un] in [Mauerwerk:sg] non armata porta mediante "
            "[Gewölbe:pl] compresse: verticalmente tra testa e piede con il suo [Normalkraft:sg], "
            "e orizzontalmente tra [Rand:pl] trattenuti (figura 11). [Gewölbe:Il] verticale è "
            "[Wand:il] deformata: [Querlast:il] le aggiunge [Ausmitte:un], e come per lo "
            "[Normalkraft:sg] questa non deve in nessun punto superare il limite della figura 4."),
    (
        "Quer zur Wand steht die Normalkraft mittig: die Strebe trägt auf der ganzen Dicke, t_nom "
        "= t_w (4.3.2)."):
        (
            "Trasversalmente [Wand:al] lo [Normalkraft:sg] è centrato: [Druckstrebe:il] porta su "
            "tutto lo spessore, t_nom = t_w (4.3.2)."),
    "Querkraft des Pfeilers": "[Querkraft:Sg] [Pfeiler:del]",
    "Querkraft des Pfeilers in der Wandebene, aus dem Lastabtrag – ihr Betrag":
        (
            "[Querkraft:Sg] [Pfeiler:del] complanare [Wand:al], dalla discesa [Last:dei] – il suo "
            "valore assoluto"),
    "Querkraft des Pfeilers, aus der Scheibe – nach rechts positiv":
        "[Querkraft:Sg] [Pfeiler:del], dalla [Scheibe:sg] – positiva verso destra",
    "Querkraft in der Wandebene, positiv nach rechts, in kN":
        "[Querkraft:Sg] complanare [Wand:al], positiva verso destra, in kN",
    "Querlast aus dem Erdbeben in der Kombination":
        "[Querlast:Sg] dovuto al [Erdbeben:sg] nella combinazione",
    (
        "Querlast aus dem Erdbeben in der Kombination, in beiden Richtungen – hergeleitet bei der "
        "Wand"):
        (
            "[Querlast:Sg] dovuto al [Erdbeben:sg] nella combinazione, in entrambe le direzioni – "
            "derivato per [Wand:il]"),
    "Querlast je m² Wand, in kN/m²": "[Querlast:Sg] per m² di [Wand:sg], in kN/m²",
    "Querlast von Hand in der Kombination": "[Querlast:Sg] inserito a mano nella combinazione",
    "Querlast von Hand in der Kombination, positiv zur Seite, von der aus man die Ansicht sieht":
        (
            "[Querlast:Sg] inserito a mano nella combinazione, positivo verso il lato da cui si "
            "guarda [Ansicht:il]"),
    "R_d = 0: der Pfeiler trägt diese Last nicht – E_d/R_d liegt über {AUSNUTZUNG}.":
        "R_d = 0: [Pfeiler:il] non porta questo [Last:sg] – E_d/R_d supera {AUSNUTZUNG}.",
    (
        "Rechnet das Gebäude im Erdbeben mit q = 2.0, darf jede Wand, die zur Tragsicherheit "
        "zählt, nur mässig gedrückt sein. Dazu muss das Gebäude regelmässig sein nach SIA 261 – "
        "das prüft das Werkzeug hier nicht."):
        (
            "Se [Gebäude:il] è calcolato al [Erdbeben:sg] con q = 2.0, ogni [Wand:sg] che "
            "contribuisce alla [Tragsicherheit:sg] può essere solo moderatamente compressa. "
            "Inoltre [Gebäude:il] deve essere regolare secondo SIA 261 – lo strumento qui non lo "
            "controlla."),
    "Reibungsbeiwert der Lagerfugen": "Coefficiente d’attrito dei [Lagerfuge:pl]",
    (
        "Schon die Ausmitte der Lasten liegt über der Grenze der Figur 4: der Pfeiler trägt keine "
        "Normalkraft."):
        (
            "Già [Ausmitte:il] [Last:dei] supera il limite della figura 4: [Pfeiler:il] non porta "
            "alcuno [Normalkraft:sg]."),
    (
        "Schon ohne Querlast hält die Wand N_m nicht – siehe den Nachweis der Normalkraft: das "
        "lotrechte Gewölbe trägt nichts."):
        (
            "Già senza [Querlast:sg] [Wand:il] non regge N_m – vedi [Nachweis:il] "
            "[Normalkraft:del]: [Gewölbe:il] verticale non porta nulla."),
    "Schon unter der kleinsten Last findet die Wand kein Gleichgewicht.":
        "Già sotto il minimo [Last:sg] [Wand:il] non trova [Gleichgewicht:sg].",
    "Schubmodul der Wand": "Modulo di [Schub:sg] [Wand:del]",
    "So stark darf ein Pfeiler höchstens gedrückt sein, wenn das Gebäude mit q = 2.0 rechnet":
        (
            "Compressione massima ammessa per [Pfeiler:un] quando [Gebäude:il] è calcolato con q ="
            " 2.0"),
    "Spannweite des waagrechten Gewölbes": "[Spannweite:Sg] della [Gewölbe:sg] orizzontale",
    "Spannweite des waagrechten Gewölbes, von Rand zu Rand":
        "[Spannweite:Sg] della [Gewölbe:sg] orizzontale, da [Rand:sg] a [Rand:sg]",
    (
        "Steht die Normalkraft ausserhalb des Kerns, öffnet sich die Lagerfuge auf der anderen "
        "Seite. Die rechnerische Rissbreite ist die Dehnung dieses Randes, über eine Lage "
        "summiert: aus der Krümmung, wo die Wand am stärksten ausweicht, und einer Druckzone, in "
        "der die Spannung linear wächst."):
        (
            "Se lo [Normalkraft:sg] si trova fuori dal [Kern:sg], [Lagerfuge:il] si apre "
            "sull’altro lato. [Rissbreite:Il] calcolata è la [Dehnung:sg] di questo [Rand:sg], "
            "sommata su un corso: dalla [Krümmung:sg] dove [Wand:il] si inflette di più, e da "
            "[Druckzone:un] in cui la [Spannung:sg] cresce linearmente."),
    (
        "Steiler als arctan μ_d kann die Druckstrebe nicht stehen: sonst gleitet der Pfeiler in "
        "einer Lagerfuge. Die Reibung trägt μ_d · N_xd."):
        (
            "[Druckstrebe:Il] non può essere più inclinato di arctan μ_d: altrimenti [Pfeiler:il] "
            "scorre in [Lagerfuge:un]. L’attrito porta μ_d · N_xd."),
    "Unter N_xd ist die Ausmitte {wo} am grössten, {e_max:.0f} mm.":
        "Sotto N_xd [Ausmitte:il] è massima {wo}, {e_max:.0f} mm.",
    (
        "Unter der Last des Gebrauchs findet die Wand kein Gleichgewicht: die Rissbreite lässt "
        "sich nicht rechnen – siehe den Nachweis der Normalkraft."):
        (
            "Sotto il [Last:sg] di [Gebrauchstauglichkeit:sg] [Wand:il] non trova "
            "[Gleichgewicht:sg]: [Rissbreite:il] non si può calcolare – vedi [Nachweis:il] "
            "[Normalkraft:del]."),
    (
        "Unter der Normalkraft biegt sich eine Wand aus, und die Ausmitte wächst. Der Pfeiler "
        "hält, solange er sich im Gleichgewicht verformen kann, ohne dass die Ausmitte irgendwo "
        "die Grenze der Figur 4 überschreitet. Die grösste Normalkraft, bei der das gerade noch "
        "gilt, ist k_N · l_w · t_w · f_xd."):
        (
            "Sotto lo [Normalkraft:sg] [Wand:un] si inflette e [Ausmitte:il] cresce. [Pfeiler:Il] "
            "regge finché può deformarsi in [Gleichgewicht:sg] senza che [Ausmitte:il] superi in "
            "alcun punto il limite della figura 4. Il massimo [Normalkraft:sg] per cui ciò vale "
            "ancora è k_N · l_w · t_w · f_xd."),
    (
        "Unter p_Rd,v erreicht die Ausmitte {wo} mit {e_max:.0f} mm die Grenze nach Gl. (6) und "
        "Figur 4."):
        (
            "Sotto p_Rd,v [Ausmitte:il] {wo} raggiunge il limite secondo l’eq. (6) e la figura 4 "
            "con {e_max:.0f} mm."),
    "Verhaltensbeiwert der Wand": "[Verhaltensbeiwert:Sg] della [Wand:sg]",
    "Vollfugig vermauert gilt das grössere f_yd der Tabelle 7.":
        "Con giunti completamente riempiti vale il maggiore f_yd della tabella 7.",
    (
        "Was die Wand in ihrer Ebene schiebt, verschiebt ihre Krone gegen den Fuss: jeder Pfeiler "
        "biegt sich unter der Querkraft und dem Moment an seinem Kopf, und er verformt sich auf "
        "Schub."):
        (
            "Ciò che spinge [Wand:il] in senso complanare sposta il coronamento rispetto al piede:"
            " ogni [Pfeiler:sg] si inflette sotto la [Querkraft:sg] e [Moment:il] in testa, e si "
            "deforma a [Schub:sg]."),
    "Widerstand des waagrechten Gewölbes": "[Widerstand:Sg] della [Gewölbe:sg] orizzontale",
    (
        "Widerstand des waagrechten Gewölbes: ein Bogen mit drei Gelenken, an jedem über t_w/2 mit"
        " f_yd gedrückt"):
        (
            "[Widerstand:Sg] della [Gewölbe:sg] orizzontale: un arco a tre [Gelenk:pl], compresso "
            "in ciascuna su t_w/2 con f_yd"),
    "Widerstand gegen Gleiten: Gl. (14), V_d / N_xd ≤ μ_d, nach V_d aufgelöst":
        "[Widerstand:Sg] allo [Gleiten:sg]: eq. (14), V_d / N_xd ≤ μ_d, risolta rispetto a V_d",
    (
        "Wie die Wand als Scheibe trägt, regelt die Norm nicht; so verteilt das Werkzeug die "
        "waagrechten Lasten nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Norm:Il] non regola come [Wand:il] porta come [Scheibe:sg]; lo strumento ripartisce "
            "così [Last:i] orizzontali per impostazione, non verificato [Norm:nel]."),
    "Zuschlag zur Dicke": "Supplemento di spessore",
    (
        "a_D = {a_D} mm ist grösser als die Wand dick ist, t_w = {t_w} mm – so tief kann die Decke"
        " nicht einbinden."):
        (
            "a_D = {a_D} mm è maggiore dello spessore [Wand:del], t_w = {t_w} mm – [Decke:il] non "
            "può appoggiare così in profondità."),
    "aussen, ganz": "esterno, intero",
    "aussen, teilweise": "esterno, parziale",
    "beidseitig": "su entrambi i lati",
    "frei": "libero",
    "ganze Wand": "intera [Wand:sg]",
    "h_w / h_Ed = {schlankheit:.2f} – die Schlankheit, nach der Figur 19 ordnet.":
        (
            "h_w / h_Ed = {schlankheit:.2f} – la [Schlankheit:sg] secondo cui è ordinata la figura"
            " 19."),
    (
        "h_w = {h:.2f} m > {grenze:g} · t_w = {grenze_t:.2f} m: für so schlanke Wände gilt Tabelle"
        " 10 nicht ({REFERENZ_SCHLANKHEIT}) – der Feuerwiderstand ist anders nachzuweisen, etwa "
        "mit einer Prüfung."):
        (
            "h_w = {h:.2f} m > {grenze:g} · t_w = {grenze_t:.2f} m: per [Wand:pl] così snelle la "
            "tabella 10 non vale ({REFERENZ_SCHLANKHEIT}) – la [Widerstand:sg] al fuoco va "
            "dimostrata in altro modo, per esempio con una prova."),
    "hoch": "elevata",
    "ist kein Rechteck mit waagrechten und senkrechten Seiten":
        "non è un rettangolo con lati orizzontali e verticali",
    (
        "k_N = 1: bis zur vollen Druckfestigkeit des Querschnitts findet die Wand ein "
        "Gleichgewicht (Gl. (7))."):
        (
            "k_N = 1: fino alla piena [Druckfestigkeit:sg] della [Querschnitt:sg] [Wand:il] trova "
            "un [Gleichgewicht:sg] (eq. (7))."),
    "keiner": "nessuna",
    (
        "l_2 ≤ 0: die Resultierende liegt ausserhalb des Pfeilers – er kippt, und die Strebe trägt"
        " nichts."):
        (
            "l_2 ≤ 0: la risultante sta fuori dal [Pfeiler:sg] – si ribalta, e [Druckstrebe:il] "
            "non porta nulla."),
    "l_2 ≤ 0: die Resultierende liegt ausserhalb des Pfeilers – er kippt.":
        "l_2 ≤ 0: la risultante sta fuori dal [Pfeiler:sg] – si ribalta.",
    "mit Verputz": "con [Verputz:sg]",
    "neben den Pfeilern": "accanto ai [Pfeiler:pl]",
    "nicht vollfugig": "non completamente riempiti",
    "ohne Verputz": "senza [Verputz:sg]",
    "ohne Verputz – er zählt nur mit vollfugigen Stossfugen ({REFERENZ_VERPUTZ})":
        (
            "senza [Verputz:sg] – conta solo con [Stossfuge:pl] completamente riempiti "
            "({REFERENZ_VERPUTZ})"),
    "ohne|verputz": "senza",
    "t_w > {ganz_bis:.0f} mm: so tief bindet die Decke in der Regel mindestens ein":
        "t_w > {ganz_bis:.0f} mm: [Decke:il] appoggia di regola almeno a questa profondità",
    (
        "t_w ≤ {ganz_bis:.0f} mm: die Decke bindet über die ganze Dicke der Wand ein "
        "({REFERENZ_DECKE})."):
        (
            "t_w ≤ {ganz_bis:.0f} mm: [Decke:il] appoggia su tutto lo spessore [Wand:del] "
            "({REFERENZ_DECKE})."),
    "tragend, nicht raumabschliessend": "portante, non separante",
    "tragend, raumabschliessend": "portante, separante",
    "unbelastet, raumabschliessend": "non portante, separante",
    "unter {namen}": "sotto {namen}",
    "vollfugig": "completamente riempiti",
    "vorfabriziert": "prefabbricato",
    (
        "w_d > 0.002 · L = {grenze:.2f} mm: Gl. (20) gilt nicht, das waagrechte Gewölbe zählt "
        "nicht – nach Vorgabe, nicht nachgeschlagen."):
        (
            "w_d > 0.002 · L = {grenze:.2f} mm: l’eq. (20) non vale, [Gewölbe:il] orizzontale non "
            "conta – per impostazione, non verificato [Norm:nel]."),
    "{hoehe:.2f} m über dem Fuss": "{hoehe:.2f} m sopra il piede",
    (
        "{pf.name} ist {pf_b:.0f} mm breit, schmaler als 1 m: ein Pfeiler, Zeile R "
        "({REFERENZ_PFEILER})."):
        (
            "{pf.name} è largo {pf_b:.0f} mm, meno di 1 m: [Pfeiler:un], riga R "
            "({REFERENZ_PFEILER})."),
    "{stueck} {stueck:Stab|Stäbe} à {STAB:.2f} m": "{stueck} {stueck:barra|barre} da {STAB:.2f} m",
    "{titel}; Festigkeiten und Moduln in N/mm²": "{titel}; [Widerstand:pl] e moduli in N/mm²",
    "{w.mauerung.beschriftung}, die Stossfugen {w.stossfugen.beschriftung} vermauert.":
        "{w.mauerung.beschriftung}, [Stossfuge:i] {w.stossfugen.beschriftung}.",
    "{was}, Anforderung {befund.wand.anforderung.beschriftung}":
        "{was}, requisito {befund.wand.anforderung.beschriftung}",
    "Öffnungen – über jeder ein Sturz, a ist seine Auflagerlänge":
        "[Öffnung:Pl] – sopra ciascuna [Sturz:un], a è la sua lunghezza d’appoggio",
    "Über k_N = {k} findet die Wand kein Gleichgewicht mehr: sie knickt.":
        "Oltre k_N = {k} [Wand:il] non trova più [Gleichgewicht:sg]: si instabilizza.",
    "Über p_Rd,v findet die Wand kein Gleichgewicht mehr.":
        "Oltre p_Rd,v [Wand:il] non trova più [Gleichgewicht:sg].",
    "AGZ; Handbuch, S. 21": "AGZ; manuale, pag. 21",
    "Ancotech; Handbuch, S. 35": "Ancotech; manuale, pag. 35",
    "Handbuch, S. 30 und 67": "manuale, pagg. 30 e 67",
    "Handbuch, S. 33–34; SIA 266:2015, 5.2.2.3": "manuale, pagg. 33–34; SIA 266:2015, 5.2.2.3",
    (
        "Mauerwerk {befund.mauerwerk}, {w.mauerung.beschriftung} – f, E und G mal {faktor:.2f}, "
        "Stossfugen {w.stossfugen.beschriftung}"):
        (
            "[Mauerwerk:Sg] {befund.mauerwerk}, {w.mauerung.beschriftung} – f, E e G moltiplicati "
            "per {faktor:.2f}, [Stossfuge:pl] {w.stossfugen.beschriftung}"),
    (
        "Mauerwerk {befund.mauerwerk}, {w.mauerung.beschriftung}, Stossfugen "
        "{w.stossfugen.beschriftung}"):
        (
            "[Mauerwerk:Sg] {befund.mauerwerk}, {w.mauerung.beschriftung}, [Stossfuge:pl] "
            "{w.stossfugen.beschriftung}"),
    "Murfor {draht:.0f}/{breite:.0f}, feuerverzinkt":
        "Murfor {draht:.0f}/{breite:.0f}, zincato a caldo",
    "Stahlton-Sturzbrett {formate}": "Tavola [Sturz:del] Stahlton {formate}",
    "links – rechts [m]": "sinistra – destra [m]",
    "unten – oben [m]": "basso – alto [m]",
    "zwischen": "tra",
    "{links} | {rechts}": "{links} | {rechts}",
    "{oeffnung} links": "{oeffnung} sinistra",
    "{oeffnung} rechts": "{oeffnung} destra",
    "|e_z| ≤ t_w/6 = {grenze:.1f} mm – die Lagerfuge bleibt ganz gedrückt, kein Riss.":
        (
            "|e_z| ≤ t_w/6 = {grenze:.1f} mm – [Lagerfuge:il] resta interamente compresso, "
            "[Riss:nessun]."),
    "Rand links": "[Rand:Sg] sinistro",
    "Rand rechts": "[Rand:Sg] destro",
}
