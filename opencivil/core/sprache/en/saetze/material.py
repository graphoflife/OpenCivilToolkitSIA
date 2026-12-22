# Die Sätze aus opencivil/material/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "{art:m=Neuer|f=Neue|n=Neues} {art}": "New {art}",
    "{art:m=Eigener|f=Eigene|n=Eigenes} {art}": "Custom {art}",
    "{art:einen}": "{art:a}",
    "{art:keinen}": "no {art}",
    "{art:kein}": "no {art}",
    "{arten:kein}": "no {arten}",
    "Beton": "[Beton:Sg]",
    "Betonstahl": "[Betonstahl:Sg]",
    "Mauerwerk": "[Mauerwerk:Sg]",
    "Stab": "[Stab:Sg]",
    "Baustahl": "[Baustahl:Sg]",
    "Beiwert des Elastizitätsmoduls je nach Gestein":
        "Coefficient for the [Elastizitätsmodul:sg] depending on the aggregate",
    "Beiwert für die Dauer der Einwirkung": "Coefficient for the duration of the [Einwirkung:sg]",
    "Beiwert zur Berücksichtigung der Festigkeitsminderung":
        "Coefficient accounting for the reduction in strength",
    "Bemessungswert der Betondruckfestigkeit":
        "[Bemessungswert:Sg] of the [Beton:sg] [Druckfestigkeit:sg]",
    "Bemessungswert der Biegefestigkeit": "[Bemessungswert:Sg] of the [Biegung:sg] strength",
    "Bemessungswert der Bruchdehnung": "[Bemessungswert:Sg] of the [Bruchdehnung:sg]",
    "Bemessungswert der Dehnung bei Höchstlast":
        "[Bemessungswert:Sg] of the [Dehnung:sg] at maximum [Last:sg]",
    "Bemessungswert der Druckfestigkeit in Faserrichtung":
        "[Bemessungswert:Sg] of the [Druckfestigkeit:sg] parallel to the grain",
    "Bemessungswert der Druckfestigkeit quer zur Faser":
        "[Bemessungswert:Sg] of the [Druckfestigkeit:sg] perpendicular to the grain",
    "Bemessungswert der Druckfestigkeit senkrecht zu den Lagerfugen":
        "[Bemessungswert:Sg] of the [Druckfestigkeit:sg] perpendicular to the [Lagerfuge:pl]",
    "Bemessungswert der Druckfestigkeit senkrecht zu den Stossfugen":
        "[Bemessungswert:Sg] of the [Druckfestigkeit:sg] perpendicular to the [Stossfuge:pl]",
    "Bemessungswert der Druckfestigkeit senkrecht zu den Stossfugen, vollfugig vermauert":
        (
            "[Bemessungswert:Sg] of the [Druckfestigkeit:sg] perpendicular to the [Stossfuge:pl], "
            "fully filled"),
    "Bemessungswert der Fliessgrenze": "[Bemessungswert:Sg] of the [Fliessgrenze:sg]",
    "Bemessungswert der Fliessgrenze auf Druck":
        "[Bemessungswert:Sg] of the [Fliessgrenze:sg] in compression",
    "Bemessungswert der Schubfestigkeit": "[Bemessungswert:Sg] of the [Scherfestigkeit:sg]",
    "Bemessungswert der Schubspannungsgrenze":
        "[Bemessungswert:Sg] of the limiting [Schubspannung:sg]",
    "Bemessungswert der Streckgrenze": "[Bemessungswert:Sg] of the [Fliessgrenze:sg]",
    "Bemessungswert der Zugfestigkeit in Faserrichtung":
        "[Bemessungswert:Sg] of the [Zugfestigkeit:sg] parallel to the grain",
    "Bemessungswert der Zugfestigkeit quer zur Faser":
        "[Bemessungswert:Sg] of the [Zugfestigkeit:sg] perpendicular to the grain",
    "Bemessungswert des Elastizitätsmoduls": "[Bemessungswert:Sg] of the [Elastizitätsmodul:sg]",
    "Bemessungswert des Elastizitätsmoduls senkrecht zu den Lagerfugen":
        "[Bemessungswert:Sg] of the [Elastizitätsmodul:sg] perpendicular to the [Lagerfuge:pl]",
    "Bemessungswert des Reibungsbeiwerts in den Lagerfugen":
        "[Bemessungswert:Sg] of the coefficient of friction in the [Lagerfuge:pl]",
    "Bemessungswert des Schubmoduls": "[Bemessungswert:Sg] of the [Schub:sg] modulus",
    "Bemessungswerte nach SIA 265:2012 für Feuchteklasse 1, die Dichte nach SIA 261:2020":
        "[Bemessungswert:Pl] to SIA 265:2012 for [Feuchteklasse:sg] 1, density to SIA 261:2020",
    "Biegefestigkeit, kennzeichnend": "[Biegung:Sg] strength, [charakteristischer Wert:sg]",
    "Biegezugfestigkeit senkrecht zu den Lagerfugen, kennzeichnend":
        (
            "Flexural [Zugfestigkeit:sg] perpendicular to the [Lagerfuge:pl], [charakteristischer "
            "Wert:sg]"),
    "Bruchdehnung des Betons": "[Bruchdehnung:Sg] of [Beton:sg]",
    "Charakteristische Fliessgrenze": "Characteristic [Fliessgrenze:sg]",
    "Charakteristische Fliessgrenze auf Druck": "Characteristic [Fliessgrenze:sg] in compression",
    "Charakteristische Zylinderdruckfestigkeit": "Characteristic cylinder [Druckfestigkeit:sg]",
    "Dehnung am Ende des ansteigenden Astes": "[Dehnung:Sg] at the end of the ascending branch",
    "Dehnung bei Höchstlast": "[Dehnung:Sg] at maximum [Last:sg]",
    "Dehnung beim Zugbruch in Faserrichtung":
        "[Dehnung:Sg] at tensile [Bruch:sg] parallel to the grain",
    "Dichte der Flüssigkeit": "Density of the [Flüssigkeit:sg]",
    "Dichte des Baustahls": "Density of [Baustahl:sg]",
    "Dichte des Betons, unbewehrt": "Density of [Beton:sg], unreinforced",
    "Dichte des Stahlbetons": "Density of [Stahlbeton:sg]",
    "Dichte des Stahls": "Density of the steel",
    "Dichte für das Eigengewicht": "Density for the [Eigengewicht:sg]",
    "Dichte nach Vorgabe, die Raumlast mit g = 10 m/s²":
        "Density by default, [Raumlast:sg] with g = 10 m/s²",
    "Draht": "Wire",
    "Druckfestigkeit in Faserrichtung, kennzeichnend":
        "[Druckfestigkeit:Sg] parallel to the grain, [charakteristischer Wert:sg]",
    "Druckfestigkeit senkrecht zu den Lagerfugen, kennzeichnend":
        "[Druckfestigkeit:Sg] perpendicular to the [Lagerfuge:pl], [charakteristischer Wert:sg]",
    "Druckfestigkeit senkrecht zu den Stossfugen, kennzeichnend":
        "[Druckfestigkeit:Sg] perpendicular to the [Stossfuge:pl], [charakteristischer Wert:sg]",
    "Druckfestigkeit senkrecht zu den Stossfugen, vollfugig vermauert, kennzeichnend":
        (
            "[Druckfestigkeit:Sg] perpendicular to the [Stossfuge:pl], fully filled, "
            "[charakteristischer Wert:sg]"),
    "Drähte": "Wires",
    "Elastizitätsmodul des Baustahls": "[Elastizitätsmodul:Sg] of [Baustahl:sg]",
    "Elastizitätsmodul des Betonstahls": "[Elastizitätsmodul:Sg] of [Betonstahl:sg]",
    "Elastizitätsmodul des Stahls": "[Elastizitätsmodul:Sg] of the steel",
    "Elastizitätsmodul in Faserrichtung, 5%-Fraktil":
        "[Elastizitätsmodul:Sg] parallel to the grain, 5% fractile",
    "Elastizitätsmodul in Faserrichtung, Mittelwert":
        "[Elastizitätsmodul:Sg] parallel to the grain, [Mittelwert:sg]",
    "Elastizitätsmodul quer zur Faser, Mittelwert":
        "[Elastizitätsmodul:Sg] perpendicular to the grain, [Mittelwert:sg]",
    "Elastizitätsmodul senkrecht zu den Lagerfugen, kennzeichnend":
        (
            "[Elastizitätsmodul:Sg] perpendicular to the [Lagerfuge:pl], [charakteristischer "
            "Wert:sg]"),
    "Elastizitätsmodul von Drähten und Stäben": "[Elastizitätsmodul:Sg] of wires and bars",
    "Elastizitätsmodul von Litzen": "[Elastizitätsmodul:Sg] of [Litze:pl]",
    "Endkriechwert, Richtwert": "Final [Kriechzahl:sg], guide value",
    "Erdbeschleunigung": "Acceleration due to gravity",
    "Fliessdehnung": "[Fliessdehnung:Sg]",
    "Fliessdehnung (Bemessungswert)": "[Fliessdehnung:Sg] ([Bemessungswert:sg])",
    "Fliessdehnung des Baustahls": "[Fliessdehnung:Sg] of [Baustahl:sg]",
    "Fliessdehnung des Profilblechstahls": "[Fliessdehnung:Sg] of [Profilblechstahl:sg]",
    "Fliessdehnung von Drähten und Stäben (Bemessungswert)":
        "[Fliessdehnung:Sg] of wires and bars ([Bemessungswert:sg])",
    "Fliessdehnung von Litzen (Bemessungswert)":
        "[Fliessdehnung:Sg] of [Litze:pl] ([Bemessungswert:sg])",
    "Fliessgrenze (0.1-%-Dehngrenze)": "[Fliessgrenze:Sg] (0.1% proof strength)",
    "Fliessschubspannung": "Yield [Schubspannung:sg]",
    "Fliessschubspannung {DICK}": "Yield [Schubspannung:sg] {DICK}",
    "Flüssigkeit": "[Flüssigkeit:Sg]",
    "Grenzdehnung des Baustahls": "Ultimate [Dehnung:sg] of [Baustahl:sg]",
    "Grenzdehnung des Profilblechstahls": "Ultimate [Dehnung:sg] of [Profilblechstahl:sg]",
    "Grenzstauchung des Holzes, elastisch-plastisch":
        "Ultimate compressive [Dehnung:sg] of [Holz:sg], elastic-plastic",
    "Holz": "[Holz:Sg]",
    "Kennwerte des Standardmauerwerks nach SIA 266:2015, die Dichte nach Vorgabe":
        "[Kennwert:Pl] of [Norm:sg] [Mauerwerk:sg] to SIA 266:2015, density by default",
    "Kennwerte nach SIA 262:2025": "[Kennwert:Pl] to SIA 262:2025",
    "Kennwerte nach SIA 262:2025, die Dichte nach Vorgabe":
        "[Kennwert:Pl] to SIA 262:2025, density by default",
    "Kennwerte nach SIA 262:2025, die Dichten und k_E nach Vorgabe":
        "[Kennwert:Pl] to SIA 262:2025, densities and k_E by default",
    "Kennwerte nach SIA 263:2013": "[Kennwert:Pl] to SIA 263:2013",
    "Kennwerte nach SIA 264:2014, E_a nach SIA 263:2013":
        "[Kennwert:Pl] to SIA 264:2014, E_a to SIA 263:2013",
    "Klasse {self.value}": "[Feuchteklasse:Sg] {self.value}",
    "Krümmungsbeiwert der Spannungs-Dehnungs-Beziehung":
        "[Krümmung:Sg] coefficient of the [Spannung:sg]-[Dehnung:sg] relationship",
    "Litze": "[Litze:Sg]",
    "Litzen": "[Litze:Pl]",
    "Mittelwert der Zugfestigkeit": "[Mittelwert:Sg] of the [Zugfestigkeit:sg]",
    "Mittelwert der Zylinderdruckfestigkeit":
        "[Mittelwert:Sg] of the cylinder [Druckfestigkeit:sg]",
    "Mittelwert des Elastizitätsmoduls": "[Mittelwert:Sg] of the [Elastizitätsmodul:sg]",
    "Mittelwert des Schubmoduls": "[Mittelwert:Sg] of the [Schub:sg] modulus",
    "Nass: feucht oder im Wasser – im Mittel über 20 %.":
        "Wet: damp or in water – on average above 20 %.",
    (
        "Nur zum Teil geschützt oder dem Wetter ausgesetzt, etwa unter einem offenen Dach – im "
        "Mittel 12 bis 20 %."):
        (
            "Only partly protected or exposed to the weather, e.g. under an open [Dach:sg] – on average"
            " 12 to 20 %."),
    "Profilblechstahl": "[Profilblechstahl:Sg]",
    "Querdehnungszahl des Baustahls": "Poisson’s ratio of [Baustahl:sg]",
    "Querdehnungszahl des Betons": "Poisson’s ratio of [Beton:sg]",
    "Raumlast der Flüssigkeit": "[Raumlast:Sg] of the [Flüssigkeit:sg]",
    "Rohdichte, 5%-Fraktil": "Density, 5% fractile",
    "Schubmodul des Baustahls": "[Schub:Sg] modulus of [Baustahl:sg]",
    "Schubmodul, Mittelwert": "[Schub:Sg] modulus, [Mittelwert:sg]",
    "Schubmodul, kennzeichnend": "[Schub:Sg] modulus, [charakteristischer Wert:sg]",
    "Spannstahl": "[Spannstahl:Sg]",
    "Stauchung an der Druckgrenze in Faserrichtung":
        "Compressive [Dehnung:sg] at the compression limit parallel to the grain",
    "Streckgrenze": "[Fliessgrenze:Sg]",
    "Streckgrenze des Profilblechstahls": "[Fliessgrenze:Sg] of [Profilblechstahl:sg]",
    "Streckgrenze {DICK}": "[Fliessgrenze:Sg] {DICK}",
    "Stäbe": "Bars",
    "Teilsicherheitsbeiwert für Beton": "[Partialfaktor:Sg] for [Beton:sg]",
    "Teilsicherheitsbeiwert für Betonstahl": "[Partialfaktor:Sg] for [Betonstahl:sg]",
    "Teilsicherheitsbeiwert für Spannstahl": "[Partialfaktor:Sg] for [Spannstahl:sg]",
    "Teilsicherheitsbeiwert für den Elastizitätsmodul, Druckglieder mit Einflüssen 2. Ordnung":
        (
            "[Partialfaktor:Sg] for the [Elastizitätsmodul:sg], compression [Stab:pl] with "
            "second-order effects"),
    (
        "Vor Regen und Wetter geschützt, etwa in einem Innenraum – im Mittel höchstens 12 % "
        "Holzfeuchte."):
        (
            "Protected from rain and weather, e.g. indoors – on average at most 12 % [Holz:sg] "
            "moisture content."),
    "Widerstandsbeiwert des Mauerwerks": "[Widerstandsbeiwert:Sg] of [Mauerwerk:sg]",
    "Widerstandsbeiwert des Profilblechstahls": "[Widerstandsbeiwert:Sg] of [Profilblechstahl:sg]",
    "Widerstandsbeiwert durch Umrechnungsfaktor, in den Bemessungswerten enthalten":
        "[Widerstandsbeiwert:Sg] via conversion factor, included in the [Bemessungswert:pl]",
    "Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise":
        "[Widerstandsbeiwert:Sg] for strength and stability [Nachweis:pl]",
    "Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt":
        "[Widerstandsbeiwert:Sg] for fasteners and net [Querschnitt:sg]",
    "Zugfestigkeit": "[Zugfestigkeit:Sg]",
    "Zugfestigkeit {DICK}": "[Zugfestigkeit:Sg] {DICK}",
    "etwa Anprall, Erdbeben oder dynamische Lasten aus dem Strassenverkehr":
        "e.g. impact, [Erdbeben:pl] or dynamic [Last:pl] from road traffic",
    "für 40 mm < t ≤ 100 mm": "for 40 mm < t ≤ 100 mm",
    (
        "Kennwerte nach SIA 269/2:2011, Tabelle 8 – Stahl II a und II b der SIA 162 von 1956 –, "
        "wenn bekannt ist, wann er hergestellt wurde, die Sorte an ihren Rippen erkannt und der "
        "Stahl unbeschädigt ist (3.3.1); die Dehnungen der Duktilitätsklasse B nach SIA 262:2025, "
        "die Dichte nach Vorgabe"):
        (
            "[Kennwert:Pl] according to SIA 269/2:2011, Table 8 – steel II a and II b of SIA 162 "
            "of 1956 –, if it is known when it was produced, the [Sorte:sg] has been identified by"
            " its [Rippe:pl] and the steel is undamaged (3.3.1); the [Dehnung:pl] of "
            "[Duktilität:sg] class B according to SIA 262:2025, the density by default"),
    "{art}: E_p = {E_p:.0f} N/mm² ({referenz})": "{art}: E_p = {E_p:.0f} N/mm² ({referenz})",
    "Backsteine": "Clay bricks",
    "Leichtbacksteine": "Lightweight clay bricks",
    "Zementsteine": "Cement blocks",
    "Leichtzementsteine": "Lightweight cement blocks",
    "Kalksandsteine": "Calcium silicate bricks",
    "Porenbetonsteine": "Autoclaved aerated [Beton:sg] blocks",
    "Porenbetonleichtsteine": "Lightweight autoclaved aerated [Beton:sg] blocks",
    "gebrannte Steine": "fired bricks",
    "zementgebundene Steine": "cement-bound blocks",
    "hydrothermisch gebundene Steine": "hydrothermally bound blocks",
    "Vollholz aus Nadelholz": "Solid softwood [Holz:sg]",
    "Vollholz aus Laubholz": "Solid hardwood [Holz:sg]",
    "Brettschichtholz aus Nadelholz": "Glued laminated softwood [Holz:sg]",
    "Baustoff": "[Material:Sg]",
    "Baustoff '{name}' kennt keinen Kennwert '{kurzname}'.":
        "[Material:Sg] “{name}” has no [Kennwert:sg] “{kurzname}”.",
    "Fuer '{name}' fehlt der Zahlenwert des Kennwerts '{kurzname}'.":
        "For “{name}”, the numerical value of the [Kennwert:sg] “{kurzname}” is missing.",
    "Kennwert '{kurzname}' von '{name}' verweist auf unbekannte Kennwerte {fehlend}.":
        "[Kennwert:Sg] “{kurzname}” of “{name}” refers to unknown [Kennwert:pl] {fehlend}.",
    "Unbekannte Sorte '{sorte}' für {art}. Verfügbar: {liste}.":
        "Unknown [Sorte:sg] “{sorte}” for {art}. Available: {liste}.",
    (
        "Ein Zugglied aus {sorte} lässt SIA 265 nicht zu ({stelle}): mit Zug ist «{name}» hier "
        "eines."):
        "SIA 265 does not permit {sorte} in tension ({stelle}): “{name}” is in tension here.",
    (
        "Nach Vorgabe, nicht nachgeschlagen: die Norm lässt den Druck fliessen, wo das Bauteil "
        "plastisch stauchen kann, und nennt keine Grenze. Die Linie endet bei {stauchbarkeit:g} "
        "Stauchungen an der Druckgrenze."):
        (
            "By default, not looked up: the [Norm:sg] lets compression yield where the "
            "[Bauteil:sg] can shorten plastically, and gives no limit. The line ends at "
            "{stauchbarkeit:g} times the [Dehnung:sg] at the compressive limit."),
    (
        "Nach Vorgabe, nicht nachgeschlagen: die Norm nennt keine Grenzdehnung. Die Linie endet "
        "bei {duktilitaet:g} Fliessdehnungen – so weit dehnen sich die Sorten der Tabelle 1 nach "
        "3.2.2.4 mindestens."):
        (
            "By default, not looked up: the [Norm:sg] gives no ultimate [Dehnung:sg]. The line "
            "ends at {duktilitaet:g} times the [Fliessdehnung:sg] – the [Sorte:pl] of Table 1 "
            "stretch at least this far according to 3.2.2.4."),
    (
        "Nach Vorgabe, nicht nachgeschlagen: die Norm nennt keine Grenzdehnung. Die Linie endet "
        "wie beim Baustahl bei {duktilitaet:g} Fliessdehnungen."):
        (
            "By default, not looked up: the [Norm:sg] gives no ultimate [Dehnung:sg]. As for "
            "[Baustahl:sg], the line ends at {duktilitaet:g} times the [Fliessdehnung:sg]."),
    "Kennwerte nach Vorgabe, nicht nachgeschlagen": "[Kennwert:Pl] by default, not looked up",
    "Lockergestein": "[Lockergestein:Sg]",
    "Raumlast unter dem Grundwasser, gesättigt":
        "[Raumlast:Sg] below the [Grundwasser:sg], saturated",
    "Raumlast über dem Grundwasser, feucht": "[Raumlast:Sg] above the [Grundwasser:sg], moist",
    "Steifemodul E_s,k": "[Steifigkeit:Sg] modulus E_s,k",
    "Steifemodul, charakteristisch": "[Steifigkeit:Sg] modulus, characteristic",
    "Zusammendrückungsmodul M'_E": "Modulus of compressibility M'_E",
    "Zusammendrückungsmodul M_E": "Modulus of compressibility M_E",
    "Zusammendrückungsmodul, Erstbelastung": "Modulus of compressibility, first loading",
    "Zusammendrückungsmodul, Wiederbelastung": "Modulus of compressibility, reloading",
}
