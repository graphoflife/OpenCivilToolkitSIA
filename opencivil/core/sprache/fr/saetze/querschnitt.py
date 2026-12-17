# Die Sätze aus opencivil/querschnitt/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abmessungen": "Dimensions",
    "Abmessungen – Beton {beton_name}": "Dimensions – [Beton:sg] {beton_name}",
    "Abminderung der Betondruckfestigkeit in der Druckdiagonalen":
        "Réduction de [Druckfestigkeit:le] [Beton:du] dans [Druckdiagonale:les]",
    "Angabe": "Indication",
    "Angaben zum Querschnitt": "Données [Querschnitt:de]",
    "Anzahl Stäbe": "Nombre de [Stab:pl]",
    "Auf Druck elastisch-plastisch": "Élastique-plastique en compression",
    "Aufbeton": "[Beton:Sg] rapporté",
    "Bemessung": "[Bemessung:Sg]",
    "Betrachtete Breite (x)": "Largeur considérée (x)",
    "Betrachtete Breite (y)": "Largeur considérée (y)",
    "Bewehrung": "[Bewehrung:Sg]",
    "Bewehrung und Schubwände": "[Bewehrung:Sg] et [Schubwand:pl]",
    "Bewehrungsquerschnitt {bezeichnung}": "[Querschnitt:Sg] [Bewehrung:de] {bezeichnung}",
    "Breite": "Largeur",
    "Breite Obergurt": "Largeur [Flansch:du] supérieure",
    "Breite Untergurt": "Largeur [Flansch:du] inférieure",
    "Breite oben": "Largeur supérieure",
    "Breite unten": "Largeur inférieure",
    "Bruttoquerschnitt": "[Querschnitt:Sg] brute",
    "Bügelteilung in x-Richtung": "[Teilung:Sg] [Bügel:des] dans la direction x",
    "Bügelzahl über die betrachtete Breite": "Nombre d’[Bügel:pl] sur la largeur considérée",
    "Das Glied dehnt sich mit dem Beton an seiner Stelle ({REFERENZ_VORDEHNUNG}).":
        "[Spannglied:Le] s’allonge avec [Beton:le] à son emplacement ({REFERENZ_VORDEHNUNG}).",
    "Dicke Obergurt": "Épaisseur [Flansch:du] supérieure",
    "Dicke Untergurt": "Épaisseur [Flansch:du] inférieure",
    "Dicke oben": "Épaisseur supérieure",
    "Dicke unten": "Épaisseur inférieure",
    "Die Fläche A_p eingegeben, dazu nur die Art: von ihr hängt E_p ab (SIA 262:2025, 3.3.2.4).":
        "L’aire A_p saisie, avec seulement le type : E_p en dépend (SIA 262:2025, 3.3.2.4).",
    (
        "Die Spannung nach allen Verlusten als Anteil von σ_p0, höchstens 1 – Vorgabe "
        "{ANTEIL_NACH_VERLUSTEN:.2f}, nach Vorgabe, nicht nachgeschlagen; die Verluste hängen am "
        "Bauwerk (SIA 262:2025, 4.1.5.3)"):
        (
            "[Spannung:Le] après toutes les pertes, en fraction de σ_p0, au plus 1 – valeur par "
            "défaut {ANTEIL_NACH_VERLUSTEN:.2f}, par défaut, non vérifié dans [Norm:le] ; les "
            "pertes dépendent [Bauwerk:du] (SIA 262:2025, 4.1.5.3)"),
    (
        "Die Spannung nach dem Spannen als Anteil von f_pk, höchstens 1 – Vorgabe "
        "{ANTEIL_SPANNEN:.2f}, nach Vorgabe, nicht nachgeschlagen"):
        (
            "[Spannung:Le] après la mise en tension, en fraction de f_pk, au plus 1 – valeur par "
            "défaut {ANTEIL_SPANNEN:.2f}, par défaut, non vérifié dans [Norm:le]"),
    (
        "Die Vordehnung ist σ_p∞/E_p: die Stauchung des Betons beim Vorspannen fällt weg "
        "({NACH_VORGABE})."):
        (
            "Le pré-allongement vaut σ_p∞/E_p : le raccourcissement [Beton:du] lors de "
            "[Vorspannung:le] est négligé ({NACH_VORGABE})."),
    "Durchmesser {name}": "Diamètre {name}",
    "Erzeugnis": "Produit",
    "Es wirkt die Kraft nach allen Verlusten, ohne Zuwachs ({REFERENZ_OHNE_VERBUND}).":
        (
            "C’est la force après toutes les pertes qui agit, sans accroissement "
            "({REFERENZ_OHNE_VERBUND})."),
    "Flanschbreite": "Largeur [Flansch:du]",
    "Flanschdicke": "Épaisseur [Flansch:du]",
    "Fläche des Bruttoquerschnitts": "Aire [Querschnitt:du] brute",
    (
        "Geneigt zählt ein Glied im Biegewiderstand und im Gebrauch, als läge es längs: cos β_p ≈ "
        "1, bis {grenze:.0f}° mindestens {cos:.2f} ({vorgabe}). Seine lotrechte Kraft nimmt der "
        "Nachweis der Querkraft mit ({guenstig}; {unguenstig})."):
        (
            "Incliné, [Spannglied:un] compte dans [Biegewiderstand:le] et en service comme s’il "
            "était longitudinal : cos β_p ≈ 1, jusqu’à {grenze:.0f}° au moins {cos:.2f} "
            "({vorgabe}). [Nachweis:Le] [Querkraft:du] prend en compte sa force verticale "
            "({guenstig} ; {unguenstig})."),
    "Grundbewehrung": "[Grundbewehrung:Sg]",
    "Grösste Neigung der Druckdiagonalen": "Inclinaison maximale [Druckdiagonale:des]",
    "Grösstes Mass der Einlage (Breite oder Höhe)":
        "Plus grande dimension de l’élément incorporé (largeur ou hauteur)",
    "Grösstkorndurchmesser": "[Grösstkorn:Sg]",
    "Hand": "Manuel",
    "Handrechnung": "[Handrechnung:Sg]",
    "Hohlkasten": "Caisson",
    "Höhe": "Hauteur",
    "Höhe der Distanzhalter": "Hauteur des distanceurs",
    "Höhe der Distanzhalter (OK innere untere bis UK innere obere Lage)":
        (
            "Hauteur des distanceurs (dessus de la nappe inférieure intérieure à dessous de la "
            "nappe supérieure intérieure)"),
    (
        "I_T nach St. Venant am Bruttoquerschnitt, ungerissen und ohne Bewehrung, numerisch aus "
        "der Spannungsfunktion von Prandtl (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "I_T selon Saint-Venant sur [Querschnitt:le] brute, non fissurée et sans "
            "[Bewehrung:sg], calculé numériquement à partir de la fonction [Spannung:de] de "
            "Prandtl (par défaut, non vérifié dans [Norm:le])."),
    "Kleinste Neigung der Druckdiagonalen": "Inclinaison minimale [Druckdiagonale:des]",
    "Kreis": "Cercle",
    "Linear bis zum Bruch": "Linéaire jusqu’à [Bruch:le]",
    (
        "Mit der {self.beschriftung} gibt es zu dieser Einwirkung keine Dehnungsebene – präzise "
        "rechnen."):
        (
            "Avec {self.beschriftung}, il n’existe aucun plan [Dehnung:des] pour cette "
            "[Einwirkung:sg] – calculer de manière précise."),
    (
        "Neigung gegen die Stabachse in Grad, höchstens {GRENZE_NEIGUNG:.0f}° – positiv, wo die "
        "lotrechte Kraft des Glieds wie ein positives V_z wirkt: dann trägt sie es mit "
        "({REFERENZ_GUENSTIG}); wirkt sie entgegen, vergrössert sie die Kraft der Wände "
        "({REFERENZ_UNGUENSTIG})."):
        (
            "Inclinaison relative à [Achse:le] [Stab:du] en degrés, au plus {GRENZE_NEIGUNG:.0f}° "
            "– positive là où la force verticale [Spannglied:du] agit comme un V_z positif : elle "
            "contribue alors à le reprendre ({REFERENZ_GUENSTIG}) ; si elle s’y oppose, elle "
            "augmente la force [Wand:des] ({REFERENZ_UNGUENSTIG})."),
    "OK innere untere Lage bis UK innere obere Lage":
        "Dessus de la nappe inférieure intérieure à dessous de la nappe supérieure intérieure",
    "Platte mit Aufbeton": "[Platte:Sg] avec [Beton:sg] rapporté",
    "Plattendicke": "Épaisseur [Platte:du]",
    "Präzise ohne Vereinfachung": "Précis, sans simplification",
    (
        "Querschnitt '{self.name}': die {self_lagen_unten_nummer}. und die "
        "{self_lagen_oben_nummer}. Lage müssen entgegengesetzte Richtungen haben."):
        (
            "[Querschnitt:Sg] « {self.name} » : les nappes {self_lagen_unten_nummer} et "
            "{self_lagen_oben_nummer} doivent avoir des directions opposées."),
    "Querschnitt des Spannstahls": "[Querschnitt:Sg] [Spannstahl:du]",
    "Querschnitt eines Bügelschenkels": "[Querschnitt:Sg] d’une branche [Bügel:de]",
    "Rechteck": "Rectangle",
    "SIA 265:2012, 3.1.2.2 – die Grenzstauchung nach Vorgabe":
        "SIA 265:2012, 3.1.2.2 – le raccourcissement limite par défaut",
    "Schlaff zählt die Neigung nicht: sie steht mit der Vorspannung in den Lastfällen.":
        (
            "Non précontraint, l’inclinaison ne compte pas : elle figure avec [Vorspannung:le] "
            "dans [Lastfall:les]."),
    "Schubwände": "[Schubwand:Pl]",
    "Schwerpunkt, y": "[Schwerpunkt:Sg], y",
    "Schwerpunkt, z": "[Schwerpunkt:Sg], z",
    "Spannglieder": "[Spannglied:Pl]",
    "Spannkraft nach allen Verlusten": "Force [Vorspannung:de] après toutes les pertes",
    "Spannung nach allen Verlusten": "[Spannung:Sg] après toutes les pertes",
    "Spannung nach dem Spannen": "[Spannung:Sg] après la mise en tension",
    "Stabdurchmesser": "[Stabdurchmesser:Sg]",
    "Stabdurchmesser {bezeichnung}": "[Stabdurchmesser:Sg] {bezeichnung}",
    "Stahldichte {STAHLDICHTE:g} kg/m³": "Masse volumique de l’acier {STAHLDICHTE:g} kg/m³",
    "Stahlfläche der Bewehrung": "Aire d’acier [Bewehrung:du]",
    "Stegbreite": "Largeur [Steg:du]",
    "Teilung {bezeichnung}": "[Teilung:Sg] {bezeichnung}",
    "Teilung {name}": "[Teilung:Sg] {name}",
    "Tiefe {bezeichnung} ab Oberkante": "Profondeur {bezeichnung} depuis le dessus",
    "Torsionsträgheitsmoment": "[Trägheitsmoment:Sg] de [Torsion:sg]",
    "Torsionsträgheitsmoment nach St. Venant":
        "[Trägheitsmoment:Sg] de [Torsion:sg] selon Saint-Venant",
    "Trapez": "Trapèze",
    "Vordehnung": "Pré-allongement",
    "Wanddicke": "Épaisseur de [Wand:sg]",
    "Woraus der Aufbeton ist – die Platte darunter aus dem Material oben":
        (
            "[Material:Sg] [Beton:du] rapporté – [Platte:le] en dessous prend [Material:le] "
            "ci-dessus"),
    "\\text{{Achse}}\\ [\\mathrm{{mm}}]": "\\text{{[Achse:Sg]}}\\ [\\mathrm{{mm}}]",
    "\\text{{Lage}}\\ [\\mathrm{{mm}}]": "\\text{{Position}}\\ [\\mathrm{{mm}}]",
    "gemischte Werte": "valeurs mixtes",
    "mit Verbund": "avec [Verbund:sg]",
    "mit Vordehnung": "avec pré-allongement",
    "ohne Bügel": "sans [Bügel:pl]",
    "ohne Verbund": "sans [Verbund:sg]",
    "präzise": "précis",
    "schlaff mit Restfestigkeit": "non précontraint avec [Widerstand:sg] résiduelle",
    "{art}, Rand {seite}": "{art}, [Rand:sg] {seite}",
    "{art}, äusserste Lage {seite}": "{art}, nappe extrême {seite}",
    (
        "{glieder}: k_p∞ = {anteil:.2f} nach Vorgabe, {verlust:.0f} % Verlust – die Verluste "
        "hängen am Bauwerk ({referenz}), die Vorgabe ersetzt ihre Rechnung nicht."):
        (
            "{glieder} : k_p∞ = {anteil:.2f} par défaut, {verlust:.0f} % de perte – les pertes "
            "dépendent [Bauwerk:du] ({referenz}), la valeur par défaut n’en remplace pas "
            "[Berechnung:le]."),
    "{lage.nummer}. Lage {art.beschriftung}": "nappe {lage.nummer} {art.beschriftung}",
    "{len_punkte} Stäbe, Abstand {abstand:.0f} mm":
        "{len_punkte} [Stab:pl], entraxe {abstand:.0f} mm",
    "{name}: Punkt {i} und Punkt {j} liegen aufeinander.":
        "{name} : les points {i} et {j} sont confondus.",
    "Überdeckung": "[Betonüberdeckung:Sg]",
    "β_p > 0: die lotrechte Kraft des Glieds wirkt wie ein positives V_z.":
        "β_p > 0 : la force verticale [Spannglied:du] agit comme un V_z positif.",
    "Gemeinsamer Schwerpunkt der Lage": "[Schwerpunkt:Sg] commun de la nappe",
    "Querschnitt '{self.name}': die Lagen müssen von 1 bis {LAGENZAHL} durchnummeriert sein.":
        (
            "[Querschnitt:Sg] « {self.name} » : les nappes doivent être numérotées sans "
            "interruption de 1 à {LAGENZAHL}."),
    (
        "Querschnitt '{self.name}': es müssen genau {LAGENZAHL} Lagen angegeben werden, erhalten: "
        "{len_self_lagen}."):
        (
            "[Querschnitt:Sg] « {self.name} » : exactement {LAGENZAHL} nappes doivent être "
            "indiquées, reçu : {len_self_lagen}."),
    "Querschnitt '{self.name}': ohne Bewehrung lässt sich kein Widerstand bestimmen.":
        (
            "[Querschnitt:Sg] « {self.name} » : sans [Bewehrung:sg], [Widerstand:aucun] ne peut "
            "être déterminée."),
    "charakteristisch": "caractéristique",
    (
        "der Teil auf der Seite des Pfeils hängt noch ausserhalb der Strecke am Rest – sie muss "
        "ganz durch den Querschnitt gehen"):
        (
            "la partie du côté indiqué par la pointe reste reliée au reste au-delà du segment – "
            "celui-ci doit traverser entièrement [Querschnitt:le]"),
    "x-Richtung": "direction x",
    "y-Richtung": "direction y",
    "Bewehrung der Lage": "[Bewehrung:Sg] de la nappe",
    "Bewehrungsquerschnitt über die Breite b": "[Querschnitt:Sg] [Bewehrung:de] sur la largeur b",
    "Bügelteilung in y-Richtung": "[Teilung:Sg] [Bügel:des] en direction y",
    (
        "Die Vorspannung steht schon als Einwirkung in den Lastfällen, samt dem, was ihre Neigung "
        "zur Querkraft beiträgt: das Glied trägt nur noch, was über σ_p∞ hinausgeht "
        "({REFERENZ_EINWIRKUNG})."):
        (
            "[Vorspannung:Le] figure déjà comme [Einwirkung:un] dans [Lastfall:les], y compris ce "
            "que son inclinaison apporte [Querkraft:au] : [Spannglied:le] ne reprend plus que ce "
            "qui dépasse σ_p∞ ({REFERENZ_EINWIRKUNG})."),
    (
        "Die Vorspannung zählt zum Widerstand: das Glied trägt schon σ_p∞, bevor eine Last wirkt –"
        " die Lastfälle ohne Vorspannung eingeben ({REFERENZ_WIDERSTAND})."):
        (
            "[Vorspannung:Le] compte dans [Widerstand:le] : [Spannglied:le] porte déjà σ_p∞ avant "
            "qu’[Last:un] n’agisse – saisir [Lastfall:les] sans [Vorspannung:sg] "
            "({REFERENZ_WIDERSTAND})."),
    (
        "Drähte, Litzen oder Stäbe, die Tabelle 7 für die Sorte nennt, je mit ihrer Fläche aus der"
        " Tabelle, und wie viele davon ({TABELLE_7})."):
        (
            "Fils, [Litze:pl] ou [Stab:pl] que le tableau 7 indique pour [Sorte:le], chacun avec "
            "son aire selon le tableau, et leur nombre ({TABELLE_7})."),
    "Zug links": "traction à gauche",
    "Zug rechts": "traction à droite",
    "{art}, Punkt C": "{art}, point C",
    "Einen Querschnitt aus {teile} rechnet das Werkzeug nicht.":
        "L’outil ne calcule pas [Querschnitt:un] composée de {teile}.",
    "{art} ({namen})": "{art} ({namen})",
    "{kurz} (f_c{k}, f_y{k})": "{kurz} (f_c{k}, f_y{k})",
    "{name} trennt nichts ab: {grund}.": "{name} ne sépare rien : {grund}.",
    "-Vereinfachung": "-simplification",
    "OK innere untere Lage": "Face supérieure [Bewehrungslage:du] inférieure intérieure",
    "UK innere obere Lage": "Face inférieure [Bewehrungslage:du] supérieure intérieure",
    "Zug, gerissen": "traction, fissuré",
    "auf|laenge": "sur",
    "entspannt": "détendu",
    "gedrückt: trägt nicht": "comprimé : ne porte pas",
    "gedrückt: weggelassen": "comprimé : omis",
    "jenseits der Bruchdehnung": "au-delà [Bruchdehnung:du]",
    "jenseits der Bruchstauchung": "au-delà [Dehnung:du] ultime en compression",
    "jenseits der Grenzdehnung": "au-delà [Dehnung:du] limite",
    "sonst (gebrochen)": "sinon (rompu)",
    "verschmiert": "réparti",
    "verschmiert:": "réparti :",
}
