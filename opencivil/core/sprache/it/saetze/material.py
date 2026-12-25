# Die Sätze aus opencivil/material/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "{art:m=Neuer|f=Neue|n=Neues} {art}": "{art:m=Nuovo|f=Nuova} {art}",
    "{art:m=Eigener|f=Eigene|n=Eigenes} {art}": "{art:Sg} {art:m=personalizzato|f=personalizzata}",
    "{art:einen}": "{art:un}",
    "{art:keinen}": "{art:nessun}",
    "{art:kein}": "{art:nessun}",
    "{arten:kein}": "{arten:nessun}",
    "Beton": "[Beton:Sg]",
    "Betonstahl": "[Betonstahl:Sg]",
    "Mauerwerk": "[Mauerwerk:Sg]",
    "Stab": "[Stab:Sg]",
    "Baustahl": "[Baustahl:Sg]",
    "Beiwert des Elastizitätsmoduls je nach Gestein":
        "Coefficiente [Elastizitätsmodul:del] secondo l’aggregato",
    "Beiwert für die Dauer der Einwirkung": "Coefficiente per la durata [Einwirkung:del]",
    "Beiwert zur Berücksichtigung der Festigkeitsminderung":
        "Coefficiente che tiene conto della riduzione [Widerstand:del]",
    "Bemessungswert der Betondruckfestigkeit":
        "[Bemessungswert:Sg] [Druckfestigkeit:del] [Beton:del]",
    "Bemessungswert der Biegefestigkeit": "[Bemessungswert:Sg] [Widerstand:del] [Biegung:al]",
    "Bemessungswert der Bruchdehnung": "[Bemessungswert:Sg] [Bruchdehnung:del]",
    "Bemessungswert der Dehnung bei Höchstlast":
        "[Bemessungswert:Sg] [Dehnung:del] sotto [Last:sg] massimo",
    "Bemessungswert der Druckfestigkeit in Faserrichtung":
        "[Bemessungswert:Sg] [Druckfestigkeit:del] parallela alla fibratura",
    "Bemessungswert der Druckfestigkeit quer zur Faser":
        "[Bemessungswert:Sg] [Druckfestigkeit:del] perpendicolare alla fibratura",
    "Bemessungswert der Druckfestigkeit senkrecht zu den Lagerfugen":
        "[Bemessungswert:Sg] [Druckfestigkeit:del] perpendicolare [Lagerfuge:ai]",
    "Bemessungswert der Druckfestigkeit senkrecht zu den Stossfugen":
        "[Bemessungswert:Sg] [Druckfestigkeit:del] perpendicolare [Stossfuge:ai]",
    "Bemessungswert der Druckfestigkeit senkrecht zu den Stossfugen, vollfugig vermauert":
        (
            "[Bemessungswert:Sg] [Druckfestigkeit:del] perpendicolare [Stossfuge:ai], "
            "completamente riempiti"),
    "Bemessungswert der Fliessgrenze": "[Bemessungswert:Sg] [Fliessgrenze:del]",
    "Bemessungswert der Fliessgrenze auf Druck":
        "[Bemessungswert:Sg] [Fliessgrenze:del] a compressione",
    "Bemessungswert der Schubfestigkeit": "[Bemessungswert:Sg] [Scherfestigkeit:del]",
    "Bemessungswert der Schubspannungsgrenze": "[Bemessungswert:Sg] [Schubspannung:del] limite",
    "Bemessungswert der Streckgrenze": "[Bemessungswert:Sg] [Fliessgrenze:del]",
    "Bemessungswert der Zugfestigkeit in Faserrichtung":
        "[Bemessungswert:Sg] [Zugfestigkeit:del] parallela alla fibratura",
    "Bemessungswert der Zugfestigkeit quer zur Faser":
        "[Bemessungswert:Sg] [Zugfestigkeit:del] perpendicolare alla fibratura",
    "Bemessungswert des Elastizitätsmoduls": "[Bemessungswert:Sg] [Elastizitätsmodul:del]",
    "Bemessungswert des Elastizitätsmoduls senkrecht zu den Lagerfugen":
        "[Bemessungswert:Sg] [Elastizitätsmodul:del] perpendicolarmente [Lagerfuge:ai]",
    "Bemessungswert des Reibungsbeiwerts in den Lagerfugen":
        "[Bemessungswert:Sg] del coefficiente d’attrito [Lagerfuge:nei]",
    "Bemessungswert des Schubmoduls": "[Bemessungswert:Sg] del modulo di [Schub:sg]",
    "Bemessungswerte nach SIA 265:2012 für Feuchteklasse 1, die Dichte nach SIA 261:2020":
        (
            "[Bemessungswert:Pl] secondo SIA 265:2012 per [Feuchteklasse:il] 1, massa volumica "
            "secondo SIA 261:2020"),
    "Biegefestigkeit, kennzeichnend": "[Widerstand:Sg] [Biegung:al], [charakteristischer Wert:sg]",
    "Biegezugfestigkeit senkrecht zu den Lagerfugen, kennzeichnend":
        (
            "[Zugfestigkeit:Sg] per [Biegung:sg] perpendicolarmente [Lagerfuge:ai], "
            "[charakteristischer Wert:sg]"),
    "Bruchdehnung des Betons": "[Dehnung:Sg] ultima [Beton:del]",
    "Charakteristische Fliessgrenze": "[charakteristischer Wert:Sg] [Fliessgrenze:del]",
    "Charakteristische Fliessgrenze auf Druck":
        "[charakteristischer Wert:Sg] [Fliessgrenze:del] a compressione",
    "Charakteristische Zylinderdruckfestigkeit":
        "[charakteristischer Wert:Sg] [Druckfestigkeit:del] cilindrica",
    "Dehnung am Ende des ansteigenden Astes": "[Dehnung:Sg] alla fine del ramo ascendente",
    "Dehnung bei Höchstlast": "[Dehnung:Sg] sotto [Last:sg] massimo",
    "Dehnung beim Zugbruch in Faserrichtung":
        "[Dehnung:Sg] a [Bruch:sg] per trazione parallela alla fibratura",
    "Dichte der Flüssigkeit": "Massa volumica [Flüssigkeit:del]",
    "Dichte des Baustahls": "Massa volumica [Baustahl:del]",
    "Dichte des Betons, unbewehrt": "Massa volumica [Beton:del], non armato",
    "Dichte des Stahlbetons": "Massa volumica [Stahlbeton:del]",
    "Dichte des Stahls": "Massa volumica dell’acciaio",
    "Dichte für das Eigengewicht": "Massa volumica per [Eigengewicht:il]",
    "Dichte nach Vorgabe, die Raumlast mit g = 10 m/s²":
        "Massa volumica predefinita, [Raumlast:sg] con g = 10 m/s²",
    "Draht": "Filo",
    "Druckfestigkeit in Faserrichtung, kennzeichnend":
        "[Druckfestigkeit:Sg] parallela alla fibratura, [charakteristischer Wert:sg]",
    "Druckfestigkeit senkrecht zu den Lagerfugen, kennzeichnend":
        "[Druckfestigkeit:Sg] perpendicolare [Lagerfuge:ai], [charakteristischer Wert:sg]",
    "Druckfestigkeit senkrecht zu den Stossfugen, kennzeichnend":
        "[Druckfestigkeit:Sg] perpendicolare [Stossfuge:ai], [charakteristischer Wert:sg]",
    "Druckfestigkeit senkrecht zu den Stossfugen, vollfugig vermauert, kennzeichnend":
        (
            "[Druckfestigkeit:Sg] perpendicolare [Stossfuge:ai], completamente riempiti, "
            "[charakteristischer Wert:sg]"),
    "Drähte": "Fili",
    "Elastizitätsmodul des Baustahls": "[Elastizitätsmodul:Sg] [Baustahl:del]",
    "Elastizitätsmodul des Betonstahls": "[Elastizitätsmodul:Sg] [Betonstahl:del]",
    "Elastizitätsmodul des Stahls": "[Elastizitätsmodul:Sg] dell’acciaio",
    "Elastizitätsmodul in Faserrichtung, 5%-Fraktil":
        "[Elastizitätsmodul:Sg] parallelo alla fibratura, frattile 5%",
    "Elastizitätsmodul in Faserrichtung, Mittelwert":
        "[Elastizitätsmodul:Sg] parallelo alla fibratura, [Mittelwert:sg]",
    "Elastizitätsmodul quer zur Faser, Mittelwert":
        "[Elastizitätsmodul:Sg] perpendicolare alla fibratura, [Mittelwert:sg]",
    "Elastizitätsmodul senkrecht zu den Lagerfugen, kennzeichnend":
        "[Elastizitätsmodul:Sg] perpendicolarmente [Lagerfuge:ai], [charakteristischer Wert:sg]",
    "Elastizitätsmodul von Drähten und Stäben": "[Elastizitätsmodul:Sg] di fili e barre",
    "Elastizitätsmodul von Litzen": "[Elastizitätsmodul:Sg] [Litze:dei]",
    "Endkriechwert, Richtwert": "[Kriechzahl:Sg] finale, valore indicativo",
    "Erdbeschleunigung": "Accelerazione di gravità",
    "Fliessdehnung": "[Fliessdehnung:Sg]",
    "Fliessdehnung (Bemessungswert)": "[Fliessdehnung:Sg] ([Bemessungswert:sg])",
    "Fliessdehnung des Baustahls": "[Fliessdehnung:Sg] [Baustahl:del]",
    "Fliessdehnung des Profilblechstahls": "[Fliessdehnung:Sg] [Profilblechstahl:del]",
    "Fliessdehnung von Drähten und Stäben (Bemessungswert)":
        "[Fliessdehnung:Sg] di fili e barre ([Bemessungswert:sg])",
    "Fliessdehnung von Litzen (Bemessungswert)":
        "[Fliessdehnung:Sg] [Litze:dei] ([Bemessungswert:sg])",
    "Fliessgrenze (0.1-%-Dehngrenze)": "[Fliessgrenze:Sg] (limite convenzionale allo 0.1%)",
    "Fliessschubspannung": "[Schubspannung:Sg] di snervamento",
    "Fliessschubspannung {DICK}": "[Schubspannung:Sg] di snervamento {DICK}",
    "Flüssigkeit": "[Flüssigkeit:Sg]",
    "Grenzdehnung des Baustahls": "[Dehnung:Sg] limite [Baustahl:del]",
    "Grenzdehnung des Profilblechstahls": "[Dehnung:Sg] limite [Profilblechstahl:del]",
    "Grenzstauchung des Holzes, elastisch-plastisch":
        "Accorciamento ultimo [Holz:del], elastico-plastico",
    "Holz": "[Holz:Sg]",
    "Kennwerte des Standardmauerwerks nach SIA 266:2015, die Dichte nach Vorgabe":
        "[Kennwert:Pl] [Mauerwerk:del] standard secondo SIA 266:2015, massa volumica predefinita",
    "Kennwerte nach SIA 262:2025": "[Kennwert:Pl] secondo SIA 262:2025",
    "Kennwerte nach SIA 262:2025, die Dichte nach Vorgabe":
        "[Kennwert:Pl] secondo SIA 262:2025, massa volumica predefinita",
    "Kennwerte nach SIA 262:2025, die Dichten und k_E nach Vorgabe":
        "[Kennwert:Pl] secondo SIA 262:2025, masse volumiche e k_E predefinite",
    "Kennwerte nach SIA 263:2013": "[Kennwert:Pl] secondo SIA 263:2013",
    "Kennwerte nach SIA 264:2014, E_a nach SIA 263:2013":
        "[Kennwert:Pl] secondo SIA 264:2014, E_a secondo SIA 263:2013",
    "Klasse {self.value}": "[Feuchteklasse:Sg] {self.value}",
    "Krümmungsbeiwert der Spannungs-Dehnungs-Beziehung":
        "Coefficiente di [Krümmung:sg] del legame [Spannung:sg]-[Dehnung:sg]",
    "Litze": "[Litze:Sg]",
    "Litzen": "[Litze:Pl]",
    "Mittelwert der Zugfestigkeit": "[Mittelwert:Sg] [Zugfestigkeit:del]",
    "Mittelwert der Zylinderdruckfestigkeit": "[Mittelwert:Sg] [Druckfestigkeit:del] cilindrica",
    "Mittelwert des Elastizitätsmoduls": "[Mittelwert:Sg] [Elastizitätsmodul:del]",
    "Mittelwert des Schubmoduls": "[Mittelwert:Sg] del modulo di [Schub:sg]",
    "Nass: feucht oder im Wasser – im Mittel über 20 %.":
        "Bagnato: umido o in acqua – in media oltre il 20 %.",
    (
        "Nur zum Teil geschützt oder dem Wetter ausgesetzt, etwa unter einem offenen Dach – im "
        "Mittel 12 bis 20 %."):
        (
            "Protetto solo in parte o esposto alle intemperie, ad es. sotto una tettoia aperta – "
            "in media dal 12 al 20 %."),
    "Profilblechstahl": "[Profilblechstahl:Sg]",
    "Querdehnungszahl des Baustahls": "Coefficiente di Poisson [Baustahl:del]",
    "Querdehnungszahl des Betons": "Coefficiente di Poisson [Beton:del]",
    "Raumlast der Flüssigkeit": "[Raumlast:Sg] [Flüssigkeit:del]",
    "Rohdichte, 5%-Fraktil": "Massa volumica, frattile 5%",
    "Schubmodul des Baustahls": "Modulo di [Schub:sg] [Baustahl:del]",
    "Schubmodul, Mittelwert": "Modulo di [Schub:sg], [Mittelwert:sg]",
    "Schubmodul, kennzeichnend": "Modulo di [Schub:sg], [charakteristischer Wert:sg]",
    "Spannstahl": "[Spannstahl:Sg]",
    "Stauchung an der Druckgrenze in Faserrichtung":
        "Accorciamento al limite di compressione parallelamente alla fibratura",
    "Streckgrenze": "[Fliessgrenze:Sg]",
    "Streckgrenze des Profilblechstahls": "[Fliessgrenze:Sg] [Profilblechstahl:del]",
    "Streckgrenze {DICK}": "[Fliessgrenze:Sg] {DICK}",
    "Stäbe": "Barre",
    "Teilsicherheitsbeiwert für Beton": "[Partialfaktor:Sg] per [Beton:il]",
    "Teilsicherheitsbeiwert für Betonstahl": "[Partialfaktor:Sg] per [Betonstahl:il]",
    "Teilsicherheitsbeiwert für Spannstahl": "[Partialfaktor:Sg] per [Spannstahl:il]",
    "Teilsicherheitsbeiwert für den Elastizitätsmodul, Druckglieder mit Einflüssen 2. Ordnung":
        (
            "[Partialfaktor:Sg] per [Elastizitätsmodul:il], elementi compressi con effetti del "
            "secondo ordine"),
    (
        "Vor Regen und Wetter geschützt, etwa in einem Innenraum – im Mittel höchstens 12 % "
        "Holzfeuchte."):
        (
            "Protetto dalla pioggia e dalle intemperie, ad es. in un locale interno – in media al "
            "massimo il 12 % di umidità [Holz:del]."),
    "Widerstandsbeiwert des Mauerwerks": "[Widerstandsbeiwert:Sg] [Mauerwerk:del]",
    "Widerstandsbeiwert des Profilblechstahls": "[Widerstandsbeiwert:Sg] [Profilblechstahl:del]",
    "Widerstandsbeiwert durch Umrechnungsfaktor, in den Bemessungswerten enthalten":
        "[Widerstandsbeiwert:Sg] tramite fattore di conversione, incluso [Bemessungswert:nei]",
    "Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise":
        "[Widerstandsbeiwert:Sg] per [Nachweis:pl] di [Widerstand:sg] e di stabilità",
    "Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt":
        "[Widerstandsbeiwert:Sg] per mezzi d’unione e [Querschnitt:sg] netta",
    "Zugfestigkeit": "[Zugfestigkeit:Sg]",
    "Zugfestigkeit {DICK}": "[Zugfestigkeit:Sg] {DICK}",
    "etwa Anprall, Erdbeben oder dynamische Lasten aus dem Strassenverkehr":
        "ad es. urto, [Erdbeben:sg] o [Last:pl] dinamici dovuti al traffico stradale",
    "für 40 mm < t ≤ 100 mm": "per 40 mm < t ≤ 100 mm",
    (
        "Kennwerte nach SIA 269/2:2011, Tabelle 8 – Stahl II a und II b der SIA 162 von 1956 –, "
        "wenn bekannt ist, wann er hergestellt wurde, die Sorte an ihren Rippen erkannt und der "
        "Stahl unbeschädigt ist (3.3.1); die Dehnungen der Duktilitätsklasse B nach SIA 262:2025, "
        "die Dichte nach Vorgabe"):
        (
            "[Kennwert:Pl] secondo SIA 269/2:2011, tabella 8 – acciaio II a e II b della SIA 162 "
            "del 1956 –, se è noto quando è stato prodotto, [Sorte:il] è stata riconosciuta dalle "
            "sue [Rippe:pl] e l’acciaio non è danneggiato (3.3.1); [Dehnung:i] [Sorte:del] di "
            "[Duktilität:sg] B secondo SIA 262:2025, la massa volumica per impostazione"),
    "{art}: E_p = {E_p:.0f} N/mm² ({referenz})": "{art}: E_p = {E_p:.0f} N/mm² ({referenz})",
    "Backsteine": "Mattoni in laterizio",
    "Leichtbacksteine": "Mattoni leggeri in laterizio",
    "Zementsteine": "Blocchi di cemento",
    "Leichtzementsteine": "Blocchi leggeri di cemento",
    "Kalksandsteine": "Mattoni silico-calcarei",
    "Porenbetonsteine": "Blocchi di [Beton:sg] cellulare",
    "Porenbetonleichtsteine": "Blocchi leggeri di [Beton:sg] cellulare",
    "gebrannte Steine": "elementi cotti",
    "zementgebundene Steine": "elementi legati con cemento",
    "hydrothermisch gebundene Steine": "elementi a legame idrotermale",
    "Vollholz aus Nadelholz": "[Holz:Sg] massiccio di conifera",
    "Vollholz aus Laubholz": "[Holz:Sg] massiccio di latifoglia",
    "Brettschichtholz aus Nadelholz": "[Holz:Sg] lamellare incollato di conifera",
    "Baustoff": "[Material:Sg]",
    "Baustoff '{name}' kennt keinen Kennwert '{kurzname}'.":
        "[Material:Il] «{name}» non ha [Kennwert:nessun] «{kurzname}».",
    "Fuer '{name}' fehlt der Zahlenwert des Kennwerts '{kurzname}'.":
        "Per «{name}» manca il valore numerico [Kennwert:del] «{kurzname}».",
    "Kennwert '{kurzname}' von '{name}' verweist auf unbekannte Kennwerte {fehlend}.":
        "[Kennwert:Sg] «{kurzname}» di «{name}» rimanda a [Kennwert:pl] sconosciute {fehlend}.",
    "Unbekannte Sorte '{sorte}' für {art}. Verfügbar: {liste}.":
        "[Sorte:Sg] «{sorte}» sconosciuta per {art}. Disponibili: {liste}.",
    (
        "Ein Zugglied aus {sorte} lässt SIA 265 nicht zu ({stelle}): mit Zug ist «{name}» hier "
        "eines."):
        (
            "La SIA 265 non ammette [Zugband:un] in {sorte} ({stelle}): con trazione, «{name}» qui "
            "lo è."),
    (
        "Nach Vorgabe, nicht nachgeschlagen: die Norm lässt den Druck fliessen, wo das Bauteil "
        "plastisch stauchen kann, und nennt keine Grenze. Die Linie endet bei {stauchbarkeit:g} "
        "Stauchungen an der Druckgrenze."):
        (
            "Per impostazione, non verificato [Norm:nel]: [Norm:il] lascia snervare la "
            "compressione dove [Bauteil:il] può accorciarsi plasticamente, e non indica alcun "
            "limite. La linea termina all’accorciamento al limite di compressione moltiplicato per"
            " {stauchbarkeit:g}."),
    (
        "Nach Vorgabe, nicht nachgeschlagen: die Norm nennt keine Grenzdehnung. Die Linie endet "
        "bei {duktilitaet:g} Fliessdehnungen – so weit dehnen sich die Sorten der Tabelle 1 nach "
        "3.2.2.4 mindestens."):
        (
            "Per impostazione, non verificato [Norm:nel]: [Norm:il] non indica alcuna [Dehnung:sg]"
            " limite. La linea termina [Fliessdehnung:al] moltiplicata per {duktilitaet:g} – "
            "almeno tanto si allungano le [Sorte:pl] della tabella 1 secondo 3.2.2.4."),
    (
        "Nach Vorgabe, nicht nachgeschlagen: die Norm nennt keine Grenzdehnung. Die Linie endet "
        "wie beim Baustahl bei {duktilitaet:g} Fliessdehnungen."):
        (
            "Per impostazione, non verificato [Norm:nel]: [Norm:il] non indica alcuna [Dehnung:sg]"
            " limite. Come per [Baustahl:il], la linea termina [Fliessdehnung:al] moltiplicata per"
            " {duktilitaet:g}."),
    "Lockergestein": "[Lockergestein:Sg]",
    "Raumlast unter dem Grundwasser, gesättigt": "[Raumlast:Sg] sotto [Grundwasser:il], saturo",
    "Raumlast über dem Grundwasser, feucht": "[Raumlast:Sg] sopra [Grundwasser:il], umido",
    "Steifemodul E_s,k": "Modulo di [Steifigkeit:sg] E_s,k",
    "Steifemodul, charakteristisch": "Modulo di [Steifigkeit:sg], caratteristico",
    "Zusammendrückungsmodul M'_E": "Modulo di compressibilità M'_E",
    "Zusammendrückungsmodul M_E": "Modulo di compressibilità M_E",
    "Zusammendrückungsmodul, Erstbelastung": "Modulo di compressibilità, primo [Last:sg]",
    "Zusammendrückungsmodul, Wiederbelastung": "Modulo di compressibilità, ricarico",
    "Kennwerte nach Vorgabe, nicht nachgeschlagen":
        "[Kennwert:Pl] per impostazione, non verificate [Norm:nel]",
}
