# Die Sätze aus opencivil/material/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "{art:m=Neuer|f=Neue|n=Neues} {art}": "{art:m=Nouveau|m'=Nouvel|f=Nouvelle} {art}",
    "{art:m=Eigener|f=Eigene|n=Eigenes} {art}": "{art:Sg} {art:m=personnalisé|f=personnalisée}",
    "{art:einen}": "{art:un}",
    "{art:keinen}": "{art:aucun}",
    "{art:kein}": "{art:aucun}",
    "{arten:kein}": "{arten:aucun}",
    "Beton": "[Beton:Sg]",
    "Betonstahl": "[Betonstahl:Sg]",
    "Mauerwerk": "[Mauerwerk:Sg]",
    "Stab": "[Stab:Sg]",
    "Baustahl": "[Baustahl:Sg]",
    "Beiwert des Elastizitätsmoduls je nach Gestein":
        "Coefficient [Elastizitätsmodul:du] selon le granulat",
    "Beiwert für die Dauer der Einwirkung": "Coefficient pour la durée [Einwirkung:du]",
    "Beiwert zur Berücksichtigung der Festigkeitsminderung":
        "Coefficient tenant compte de la réduction [Widerstand:du]",
    "Bemessungswert der Betondruckfestigkeit":
        "[Bemessungswert:Sg] [Druckfestigkeit:du] [Beton:du]",
    "Bemessungswert der Biegefestigkeit": "[Bemessungswert:Sg] [Widerstand:du] [Biegung:au]",
    "Bemessungswert der Bruchdehnung": "[Bemessungswert:Sg] [Bruchdehnung:du]",
    "Bemessungswert der Dehnung bei Höchstlast":
        "[Bemessungswert:Sg] [Dehnung:du] sous [Last:sg] maximale",
    "Bemessungswert der Druckfestigkeit in Faserrichtung":
        "[Bemessungswert:Sg] [Druckfestigkeit:du] parallèle au fil",
    "Bemessungswert der Druckfestigkeit quer zur Faser":
        "[Bemessungswert:Sg] [Druckfestigkeit:du] perpendiculaire au fil",
    "Bemessungswert der Druckfestigkeit senkrecht zu den Lagerfugen":
        "[Bemessungswert:Sg] [Druckfestigkeit:du] perpendiculaire [Lagerfuge:aux]",
    "Bemessungswert der Druckfestigkeit senkrecht zu den Stossfugen":
        "[Bemessungswert:Sg] [Druckfestigkeit:du] perpendiculaire [Stossfuge:aux]",
    "Bemessungswert der Druckfestigkeit senkrecht zu den Stossfugen, vollfugig vermauert":
        (
            "[Bemessungswert:Sg] [Druckfestigkeit:du] perpendiculaire [Stossfuge:aux], entièrement"
            " remplis"),
    "Bemessungswert der Fliessgrenze": "[Bemessungswert:Sg] [Fliessgrenze:du]",
    "Bemessungswert der Fliessgrenze auf Druck":
        "[Bemessungswert:Sg] [Fliessgrenze:du] en compression",
    "Bemessungswert der Schubfestigkeit": "[Bemessungswert:Sg] [Scherfestigkeit:du]",
    "Bemessungswert der Schubspannungsgrenze":
        "[Bemessungswert:Sg] [Spannung:du] limite [Schub:de]",
    "Bemessungswert der Streckgrenze": "[Bemessungswert:Sg] de la limite d’élasticité",
    "Bemessungswert der Zugfestigkeit in Faserrichtung":
        "[Bemessungswert:Sg] [Zugfestigkeit:du] parallèle au fil",
    "Bemessungswert der Zugfestigkeit quer zur Faser":
        "[Bemessungswert:Sg] [Zugfestigkeit:du] perpendiculaire au fil",
    "Bemessungswert des Elastizitätsmoduls": "[Bemessungswert:Sg] [Elastizitätsmodul:du]",
    "Bemessungswert des Elastizitätsmoduls senkrecht zu den Lagerfugen":
        "[Bemessungswert:Sg] [Elastizitätsmodul:du] perpendiculairement [Lagerfuge:aux]",
    "Bemessungswert des Reibungsbeiwerts in den Lagerfugen":
        "[Bemessungswert:Sg] du coefficient de frottement dans [Lagerfuge:les]",
    "Bemessungswert des Schubmoduls": "[Bemessungswert:Sg] du module [Schub:de]",
    "Bemessungswerte nach SIA 265:2012 für Feuchteklasse 1, die Dichte nach SIA 261:2020":
        (
            "[Bemessungswert:Pl] selon SIA 265:2012 pour [Feuchteklasse:le] 1, masse volumique "
            "selon SIA 261:2020"),
    "Biegefestigkeit, kennzeichnend": "[Widerstand:Sg] [Biegung:au], [charakteristischer Wert:sg]",
    "Biegezugfestigkeit senkrecht zu den Lagerfugen, kennzeichnend":
        (
            "[Zugfestigkeit:Sg] par [Biegung:sg] perpendiculairement [Lagerfuge:aux], "
            "[charakteristischer Wert:sg]"),
    "Bruchdehnung des Betons": "[Dehnung:Sg] ultime [Beton:du]",
    "Charakteristische Fliessgrenze": "[charakteristischer Wert:Sg] [Fliessgrenze:du]",
    "Charakteristische Fliessgrenze auf Druck":
        "[charakteristischer Wert:Sg] [Fliessgrenze:du] en compression",
    "Charakteristische Zylinderdruckfestigkeit":
        "[charakteristischer Wert:Sg] [Druckfestigkeit:du] sur cylindre",
    "Dehnung am Ende des ansteigenden Astes": "[Dehnung:Sg] à la fin de la branche ascendante",
    "Dehnung bei Höchstlast": "[Dehnung:Sg] sous [Last:sg] maximale",
    "Dehnung beim Zugbruch in Faserrichtung":
        "[Dehnung:Sg] [Bruch:au] en traction parallèle au fil",
    "Dichte der Flüssigkeit": "Masse volumique [Flüssigkeit:du]",
    "Dichte des Baustahls": "Masse volumique [Baustahl:du]",
    "Dichte des Betons, unbewehrt": "Masse volumique [Beton:du], non armé",
    "Dichte des Stahlbetons": "Masse volumique [Stahlbeton:du]",
    "Dichte des Stahls": "Masse volumique de l’acier",
    "Dichte für das Eigengewicht": "Masse volumique pour [Eigengewicht:le]",
    "Dichte nach Vorgabe, die Raumlast mit g = 10 m/s²":
        "Masse volumique par défaut, [Raumlast:sg] avec g = 10 m/s²",
    "Draht": "Fil",
    "Druckfestigkeit in Faserrichtung, kennzeichnend":
        "[Druckfestigkeit:Sg] parallèle au fil, [charakteristischer Wert:sg]",
    "Druckfestigkeit senkrecht zu den Lagerfugen, kennzeichnend":
        "[Druckfestigkeit:Sg] perpendiculaire [Lagerfuge:aux], [charakteristischer Wert:sg]",
    "Druckfestigkeit senkrecht zu den Stossfugen, kennzeichnend":
        "[Druckfestigkeit:Sg] perpendiculaire [Stossfuge:aux], [charakteristischer Wert:sg]",
    "Druckfestigkeit senkrecht zu den Stossfugen, vollfugig vermauert, kennzeichnend":
        (
            "[Druckfestigkeit:Sg] perpendiculaire [Stossfuge:aux], entièrement remplis, "
            "[charakteristischer Wert:sg]"),
    "Drähte": "Fils",
    "Elastizitätsmodul des Baustahls": "[Elastizitätsmodul:Sg] [Baustahl:du]",
    "Elastizitätsmodul des Betonstahls": "[Elastizitätsmodul:Sg] [Betonstahl:du]",
    "Elastizitätsmodul des Stahls": "[Elastizitätsmodul:Sg] de l’acier",
    "Elastizitätsmodul in Faserrichtung, 5%-Fraktil":
        "[Elastizitätsmodul:Sg] parallèle au fil, fractile 5 %",
    "Elastizitätsmodul in Faserrichtung, Mittelwert":
        "[Elastizitätsmodul:Sg] parallèle au fil, [Mittelwert:sg]",
    "Elastizitätsmodul quer zur Faser, Mittelwert":
        "[Elastizitätsmodul:Sg] perpendiculaire au fil, [Mittelwert:sg]",
    "Elastizitätsmodul senkrecht zu den Lagerfugen, kennzeichnend":
        (
            "[Elastizitätsmodul:Sg] perpendiculairement [Lagerfuge:aux], [charakteristischer "
            "Wert:sg]"),
    "Elastizitätsmodul von Drähten und Stäben": "[Elastizitätsmodul:Sg] des fils et [Stab:des]",
    "Elastizitätsmodul von Litzen": "[Elastizitätsmodul:Sg] [Litze:des]",
    "Endkriechwert, Richtwert": "[Kriechzahl:Sg] final, valeur indicative",
    "Erdbeschleunigung": "Accélération de la pesanteur",
    "Fliessdehnung": "[Fliessdehnung:Sg]",
    "Fliessdehnung (Bemessungswert)": "[Fliessdehnung:Sg] ([Bemessungswert:sg])",
    "Fliessdehnung des Baustahls": "[Fliessdehnung:Sg] [Baustahl:du]",
    "Fliessdehnung des Profilblechstahls": "[Fliessdehnung:Sg] [Profilblechstahl:du]",
    "Fliessdehnung von Drähten und Stäben (Bemessungswert)":
        "[Fliessdehnung:Sg] des fils et [Stab:des] ([Bemessungswert:sg])",
    "Fliessdehnung von Litzen (Bemessungswert)":
        "[Fliessdehnung:Sg] [Litze:des] ([Bemessungswert:sg])",
    "Fliessgrenze (0.1-%-Dehngrenze)": "[Fliessgrenze:Sg] (limite conventionnelle à 0.1 %)",
    "Fliessschubspannung": "[Schubspannung:Sg] à la limite d’élasticité",
    "Fliessschubspannung {DICK}": "[Schubspannung:Sg] à la limite d’élasticité {DICK}",
    "Flüssigkeit": "[Flüssigkeit:Sg]",
    "Grenzdehnung des Baustahls": "[Dehnung:Sg] limite [Baustahl:du]",
    "Grenzdehnung des Profilblechstahls": "[Dehnung:Sg] limite [Profilblechstahl:du]",
    "Grenzstauchung des Holzes, elastisch-plastisch":
        "Raccourcissement ultime [Holz:du], élastique-plastique",
    "Holz": "[Holz:Sg]",
    "Kennwerte des Standardmauerwerks nach SIA 266:2015, die Dichte nach Vorgabe":
        "[Kennwert:Pl] [Mauerwerk:du] standard selon SIA 266:2015, masse volumique par défaut",
    "Kennwerte nach SIA 262:2025": "[Kennwert:Pl] selon SIA 262:2025",
    "Kennwerte nach SIA 262:2025, die Dichte nach Vorgabe":
        "[Kennwert:Pl] selon SIA 262:2025, masse volumique par défaut",
    "Kennwerte nach SIA 262:2025, die Dichten und k_E nach Vorgabe":
        "[Kennwert:Pl] selon SIA 262:2025, masses volumiques et k_E par défaut",
    "Kennwerte nach SIA 263:2013": "[Kennwert:Pl] selon SIA 263:2013",
    "Kennwerte nach SIA 264:2014, E_a nach SIA 263:2013":
        "[Kennwert:Pl] selon SIA 264:2014, E_a selon SIA 263:2013",
    "Klasse {self.value}": "[Feuchteklasse:Sg] {self.value}",
    "Krümmungsbeiwert der Spannungs-Dehnungs-Beziehung":
        "Coefficient de [Krümmung:sg] de la loi [Spannung:sg]-[Dehnung:sg]",
    "Litze": "[Litze:Sg]",
    "Litzen": "[Litze:Pl]",
    "Mittelwert der Zugfestigkeit": "[Mittelwert:Sg] [Zugfestigkeit:du]",
    "Mittelwert der Zylinderdruckfestigkeit": "[Mittelwert:Sg] [Druckfestigkeit:du] sur cylindre",
    "Mittelwert des Elastizitätsmoduls": "[Mittelwert:Sg] [Elastizitätsmodul:du]",
    "Mittelwert des Schubmoduls": "[Mittelwert:Sg] du module [Schub:de]",
    "Nass: feucht oder im Wasser – im Mittel über 20 %.":
        "Mouillé : humide ou dans l’eau – en moyenne plus de 20 %.",
    (
        "Nur zum Teil geschützt oder dem Wetter ausgesetzt, etwa unter einem offenen Dach – im "
        "Mittel 12 bis 20 %."):
        (
            "Protégé en partie seulement ou exposé aux intempéries, p. ex. sous un toit ouvert – "
            "en moyenne 12 à 20 %."),
    "Profilblechstahl": "[Profilblechstahl:Sg]",
    "Querdehnungszahl des Baustahls": "Coefficient de Poisson [Baustahl:du]",
    "Querdehnungszahl des Betons": "Coefficient de Poisson [Beton:du]",
    "Raumlast der Flüssigkeit": "[Raumlast:Sg] [Flüssigkeit:du]",
    "Rohdichte, 5%-Fraktil": "Masse volumique, fractile 5 %",
    "Schubmodul des Baustahls": "Module [Schub:de] [Baustahl:du]",
    "Schubmodul, Mittelwert": "Module [Schub:de], [Mittelwert:sg]",
    "Schubmodul, kennzeichnend": "Module [Schub:de], [charakteristischer Wert:sg]",
    "Spannstahl": "[Spannstahl:Sg]",
    "Stauchung an der Druckgrenze in Faserrichtung":
        "Raccourcissement à la limite de compression parallèlement au fil",
    "Streckgrenze": "Limite d’élasticité",
    "Streckgrenze des Profilblechstahls": "Limite d’élasticité [Profilblechstahl:du]",
    "Streckgrenze {DICK}": "Limite d’élasticité {DICK}",
    "Stäbe": "[Stab:Pl]",
    "Teilsicherheitsbeiwert für Beton": "[Partialfaktor:Sg] pour [Beton:le]",
    "Teilsicherheitsbeiwert für Betonstahl": "[Partialfaktor:Sg] pour [Betonstahl:le]",
    "Teilsicherheitsbeiwert für Spannstahl": "[Partialfaktor:Sg] pour [Spannstahl:le]",
    "Teilsicherheitsbeiwert für den Elastizitätsmodul, Druckglieder mit Einflüssen 2. Ordnung":
        (
            "[Partialfaktor:Sg] pour [Elastizitätsmodul:le], éléments comprimés avec effets du "
            "second ordre"),
    (
        "Vor Regen und Wetter geschützt, etwa in einem Innenraum – im Mittel höchstens 12 % "
        "Holzfeuchte."):
        (
            "Protégé de la pluie et des intempéries, p. ex. dans un local intérieur – en moyenne "
            "au plus 12 % d’humidité [Holz:du]."),
    "Widerstandsbeiwert des Mauerwerks": "[Widerstandsbeiwert:Sg] [Mauerwerk:du]",
    "Widerstandsbeiwert des Profilblechstahls": "[Widerstandsbeiwert:Sg] [Profilblechstahl:du]",
    "Widerstandsbeiwert durch Umrechnungsfaktor, in den Bemessungswerten enthalten":
        "[Widerstandsbeiwert:Sg] par facteur de conversion, inclus dans [Bemessungswert:les]",
    "Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise":
        "[Widerstandsbeiwert:Sg] pour [Nachweis:les] [Widerstand:de] et de stabilité",
    "Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt":
        "[Widerstandsbeiwert:Sg] pour moyens d’assemblage et [Querschnitt:sg] nette",
    "Zugfestigkeit": "[Zugfestigkeit:Sg]",
    "Zugfestigkeit {DICK}": "[Zugfestigkeit:Sg] {DICK}",
    "etwa Anprall, Erdbeben oder dynamische Lasten aus dem Strassenverkehr":
        "p. ex. choc, [Erdbeben:sg] ou [Last:pl] dynamiques dues au trafic routier",
    "für 40 mm < t ≤ 100 mm": "pour 40 mm < t ≤ 100 mm",
    (
        "Kennwerte nach SIA 269/2:2011, Tabelle 8 – Stahl II a und II b der SIA 162 von 1956 –, "
        "wenn bekannt ist, wann er hergestellt wurde, die Sorte an ihren Rippen erkannt und der "
        "Stahl unbeschädigt ist (3.3.1); die Dehnungen der Duktilitätsklasse B nach SIA 262:2025, "
        "die Dichte nach Vorgabe"):
        (
            "[Kennwert:Pl] selon SIA 269/2:2011, tableau 8 – acier II a et II b de la SIA 162 de "
            "1956 –, si l’on sait quand il a été fabriqué, que [Sorte:le] a été reconnue à ses "
            "[Rippe:pl] et que l’acier n’est pas endommagé (3.3.1) ; [Dehnung:les] de [Sorte:le] "
            "de [Duktilität:sg] B selon SIA 262:2025, la masse volumique par défaut"),
    "{art}: E_p = {E_p:.0f} N/mm² ({referenz})": "{art} : E_p = {E_p:.0f} N/mm² ({referenz})",
    "Backsteine": "Briques de terre cuite",
    "Leichtbacksteine": "Briques légères de terre cuite",
    "Zementsteine": "Blocs de ciment",
    "Leichtzementsteine": "Blocs légers de ciment",
    "Kalksandsteine": "Briques silico-calcaires",
    "Porenbetonsteine": "Blocs de [Beton:sg] cellulaire",
    "Porenbetonleichtsteine": "Blocs légers de [Beton:sg] cellulaire",
    "gebrannte Steine": "éléments cuits",
    "zementgebundene Steine": "éléments liés au ciment",
    "hydrothermisch gebundene Steine": "éléments à liaison hydrothermale",
    "Vollholz aus Nadelholz": "[Holz:Sg] massif résineux",
    "Vollholz aus Laubholz": "[Holz:Sg] massif feuillu",
    "Brettschichtholz aus Nadelholz": "[Holz:Sg] lamellé-collé résineux",
    "Baustoff": "[Material:Sg]",
    "Baustoff '{name}' kennt keinen Kennwert '{kurzname}'.":
        "[Material:Le] « {name} » n’a pas de [Kennwert:sg] « {kurzname} ».",
    "Fuer '{name}' fehlt der Zahlenwert des Kennwerts '{kurzname}'.":
        "Pour « {name} », la valeur numérique de [Kennwert:le] « {kurzname} » manque.",
    "Kennwert '{kurzname}' von '{name}' verweist auf unbekannte Kennwerte {fehlend}.":
        (
            "[Kennwert:Sg] « {kurzname} » de « {name} » renvoie à des [Kennwert:pl] inconnues "
            "{fehlend}."),
    "Unbekannte Sorte '{sorte}' für {art}. Verfügbar: {liste}.":
        "[Sorte:Sg] « {sorte} » inconnue pour {art}. Disponibles : {liste}.",
    (
        "Ein Zugglied aus {sorte} lässt SIA 265 nicht zu ({stelle}): mit Zug ist «{name}» hier "
        "eines."):
        (
            "SIA 265 n’admet pas de [Zugband:sg] en {sorte} ({stelle}) : avec de la traction, « {name} »"
            " en est un ici."),
    (
        "Nach Vorgabe, nicht nachgeschlagen: die Norm lässt den Druck fliessen, wo das Bauteil "
        "plastisch stauchen kann, und nennt keine Grenze. Die Linie endet bei {stauchbarkeit:g} "
        "Stauchungen an der Druckgrenze."):
        (
            "Par défaut, non vérifié dans [Norm:le] : [Norm:le] laisse la compression s’écouler là"
            " où [Bauteil:le] peut se raccourcir plastiquement, et ne donne aucune limite. La "
            "ligne s’arrête à {stauchbarkeit:g} fois le raccourcissement à la limite de "
            "compression."),
    (
        "Nach Vorgabe, nicht nachgeschlagen: die Norm nennt keine Grenzdehnung. Die Linie endet "
        "bei {duktilitaet:g} Fliessdehnungen – so weit dehnen sich die Sorten der Tabelle 1 nach "
        "3.2.2.4 mindestens."):
        (
            "Par défaut, non vérifié dans [Norm:le] : [Norm:le] ne donne pas de [Dehnung:sg] "
            "limite. La ligne s’arrête à {duktilitaet:g} fois [Fliessdehnung:le] – c’est au moins "
            "l’allongement des [Sorte:pl] du tableau 1 selon 3.2.2.4."),
    (
        "Nach Vorgabe, nicht nachgeschlagen: die Norm nennt keine Grenzdehnung. Die Linie endet "
        "wie beim Baustahl bei {duktilitaet:g} Fliessdehnungen."):
        (
            "Par défaut, non vérifié dans [Norm:le] : [Norm:le] ne donne pas de [Dehnung:sg] "
            "limite. Comme pour [Baustahl:le], la ligne s’arrête à {duktilitaet:g} fois "
            "[Fliessdehnung:le]."),
    "Lockergestein": "[Lockergestein:Sg]",
    "Raumlast unter dem Grundwasser, gesättigt": "[Raumlast:Sg] sous [Grundwasser:le], saturée",
    "Raumlast über dem Grundwasser, feucht": "[Raumlast:Sg] au-dessus de [Grundwasser:le], humide",
    "Steifemodul E_s,k": "Module de [Steifigkeit:sg] E_s,k",
    "Steifemodul, charakteristisch": "Module de [Steifigkeit:sg], caractéristique",
    "Zusammendrückungsmodul M'_E": "Module de compressibilité M'_E",
    "Zusammendrückungsmodul M_E": "Module de compressibilité M_E",
    "Zusammendrückungsmodul, Erstbelastung": "Module de compressibilité, premier chargement",
    "Zusammendrückungsmodul, Wiederbelastung": "Module de compressibilité, rechargement",
    "Kennwerte nach Vorgabe, nicht nachgeschlagen":
        "[Kennwert:Pl] par défaut, non vérifiées dans [Norm:le]",
}
