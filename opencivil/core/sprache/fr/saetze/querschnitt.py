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
    "Das Glied dehnt sich mit dem Beton an seiner Stelle ({referenz}).":
        "[Spannglied:Le] s’allonge avec [Beton:le] à son emplacement ({referenz}).",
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
    "Es wirkt die Kraft nach allen Verlusten, ohne Zuwachs ({referenz}).":
        (
            "C’est la force après toutes les pertes qui agit, sans accroissement "
            "({referenz})."),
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
    "Querschnittsanalyse: {name}": "[Querschnittsanalyse:Sg] : {name}",
    "Plattenanalyse: {name}": "Analyse [Platte:du] : {name}",
    "1 Stab": "1 [Stab:sg]",
    "Anteil von f_pk nach dem Spannen": "Fraction de f_pk après la mise en tension",
    "Anteil von σ_p0 nach allen Verlusten": "Fraction de σ_p0 après toutes les pertes",
    "Anzahl der Drähte, Litzen oder Stäbe": "Nombre de fils, de [Litze:pl] ou de [Stab:pl]",
    "Auf der Linie bleibt kein Stab: ein Feld, beide Enden frei.":
        (
            "Il ne reste aucune [Stab:sg] sur la ligne : un seul intervalle, les deux extrémités "
            "libres."),
    "Baustahl, elastisch-plastisch": "[Baustahl:Sg], élastique-plastique",
    "Beiwert der Parabel": "Coefficient de la parabole",
    "Bemessungswert der Streckgrenze für t > {DICK_AB:g} mm":
        "[Bemessungswert:Sg] de la limite d’élasticité pour t > {DICK_AB:g} mm",
    "Bemessungswert der Streckgrenze, {name}":
        "[Bemessungswert:Sg] de la limite d’élasticité, {name}",
    "Beton ungerissen, in Druck und Zug": "[Beton:Sg] non fissuré, en compression et en traction",
    "Beton, Parabel-Rechteck": "[Beton:Sg], parabole-rectangle",
    "Beton, Spannungsblock {BLOCKANTEIL}·x": "[Beton:Sg], [Spannungsblock:sg] {BLOCKANTEIL}·x",
    "Beton, linear in Druck und Zug": "[Beton:Sg], linéaire en compression et en traction",
    "Betonstahl nur auf Zug": "[Betonstahl:Sg] en traction seulement",
    "Bewehrung nur auf einer Seite → keine Distanzhalter.":
        "[Bewehrung:Sg] d’un seul côté → pas de distanciers.",
    "Bewehrungslagen": "[Bewehrungslage:Pl]",
    "Bewehrungsquerschnitt aus der Stabzahl": "Aire [Bewehrung:du] à partir du nombre de [Stab:pl]",
    "Bilineare Beziehung des Betonstahls": "Relation bilinéaire [Betonstahl:du]",
    "Bilineare Beziehung des Spannstahls": "Relation bilinéaire [Spannstahl:du]",
    "Blechverbundquerschnitt": "[Querschnitt:Sg] de [Blechverbunddecke:sg]",
    "Bügelquerschnitt je Länge einer Schubwand (n Schnitte)":
        "Aire [Bügel:des] par longueur [Schubwand:de] (n brins)",
    "Das Polygon hat keine Fläche.": "Le polygone n’a pas d’aire.",
    "Der Flansch h_f muss dünner sein als die Höhe h.":
        "[Flansch:Le] h_f doit être plus mince que la hauteur h.",
    "Die Gurte h_o und h_u müssen zusammen dünner sein als die Höhe h.":
        "[Flansch:Les] h_o et h_u doivent ensemble être plus minces que la hauteur h.",
    "Die Stablinie hat keine Länge.": "La ligne de [Stab:pl] n’a pas de longueur.",
    "Die Stabzahl der Linie muss ganz sein.":
        "Le nombre de [Stab:pl] de la ligne doit être entier.",
    "Die Stabzahl der Linie muss grösser als null sein.":
        "Le nombre de [Stab:pl] de la ligne doit être supérieur à zéro.",
    "Die Stahlfläche der Linie muss grösser als null sein.":
        "L’aire d’acier de la ligne doit être supérieure à zéro.",
    (
        "Die Stäbe {l.name} liegen ineinander – ihr Abstand {abstand:.0f} mm ist kleiner als ihr "
        "Durchmesser {d:g} mm."):
        (
            "Les [Stab:pl] {l.name} se chevauchent – leur écartement {abstand:.0f} mm est "
            "inférieur à leur diamètre {d:g} mm."),
    "Die Wände müssen dünner sein als die halbe Breite und Höhe.":
        "[Wand:Les] doivent être plus minces que la moitié de la largeur et de la hauteur.",
    "Die beiden Gitter": "Les deux grilles",
    "Die gefundene Dehnungsebene erzeugt diese Einwirkung nicht.":
        "Le plan [Dehnung:des] trouvé ne produit pas cette [Einwirkung:sg].",
    "Doppel-T": "Double T",
    (
        "Ein einzelner Stab kann nicht zugleich am Anfang und am Ende liegen. Starteisen oder "
        "Endeisen ausschalten."):
        (
            "Une seule [Stab:sg] ne peut pas se trouver à la fois au début et à la fin. Désactiver"
            " la [Stab:sg] de début ou de fin."),
    "Elastisch-plastische Beziehung des Baustahls": "Relation élastique-plastique [Baustahl:du]",
    "Elastisch-plastische Beziehung des Holzes": "Relation élastique-plastique [Holz:du]",
    "Elastisch-plastische Beziehung des Profilblechstahls":
        "Relation élastique-plastique [Profilblechstahl:du]",
    "Es gibt kein Polygon mit Material – nichts, was trägt.":
        "Il n’y a aucun polygone avec [Material:sg] – rien qui porte.",
    "Fläche und Schwerpunkt eines Polygons (Satz von Gauss)":
        "Aire et [Schwerpunkt:sg] d’un polygone (théorème de Gauss)",
    "Gitter": "Grille",
    "Holz, auf Druck elastisch-plastisch": "[Holz:Sg], élastique-plastique en compression",
    "Holz, linear": "[Holz:Sg], linéaire",
    "Kein Betonstahl gezeichnet.": "Aucun [Betonstahl:sg] dessiné.",
    "Keine Bewehrung gezeichnet.": "[Bewehrung:Aucun] dessinée.",
    "Keine Vorlage '{schluessel}' (bekannt sind: {bekannt}).":
        "Aucun [Vorlage:sg] « {schluessel} » (connus : {bekannt}).",
    "Lineare Beziehung des Holzes": "Relation linéaire [Holz:du]",
    "Noch nichts mit Material gezeichnet.": "Rien n’est encore dessiné avec [Material:un].",
    "Parabel-Rechteck-Beziehung des Betons": "Relation parabole-rectangle [Beton:du]",
    "Polygone des Querschnitts": "Polygones [Querschnitt:du]",
    "Profilblechstahl, elastisch-plastisch": "[Profilblechstahl:Sg], élastique-plastique",
    "Querschnitt eines Drahts, einer Litze oder eines Stabs":
        "Aire d’un fil, [Litze:un] ou [Stab:un]",
    "Rand ohne Bewehrung": "[Rand:Sg] sans [Bewehrung:sg]",
    "Randabstand [mm]": "Distance [Rand:au] [mm]",
    "Randabstände, Tiefen ab Oberkante und Bewehrungsquerschnitte":
        "Distances [Rand:au], profondeurs depuis la face supérieure et aires [Bewehrung:de]",
    "Spannstahl, bilinear": "[Spannstahl:Sg], bilinéaire",
    "Spannungen nach dem Spannen und nach allen Verlusten, aus den Faktoren des Glieds":
        (
            "[Spannung:Pl] après la mise en tension et après toutes les pertes, à partir des "
            "facteurs [Spannglied:du]"),
    "Spannungsblock des Betons": "[Spannungsblock:Sg] [Beton:du]",
    "Stahl, bilinear": "Acier, bilinéaire",
    "Stahl, nur auf Zug": "Acier, en traction seulement",
    "Stahlbetonquerschnitt": "[Querschnitt:Sg] en [Stahlbeton:sg]",
    "Teilung einer Stablinie: gleiche Felder, auf die Länge gerundet":
        "[Teilung:Sg] d’une ligne de [Stab:pl] : intervalles égaux, arrondis à la longueur",
    "Verschmierte Stäbe: ⌀ im Abstand s über die Länge L":
        "[Stab:Pl] réparties : ⌀ à l’écartement s sur la longueur L",
    "Werkstoffgesetz {name}, {rechenart}": "[Werkstoffgesetz:Sg] {name}, {rechenart}",
    "Werte des Betons": "Valeurs [Beton:du]",
    "Werte des Holzes": "Valeurs [Holz:du]",
    "Werte des Spannglieds": "Valeurs [Spannglied:du]",
    "Werte des Spannstahls": "Valeurs [Spannstahl:du]",
    "Werte des Stahls": "Valeurs de l’acier",
    "Wirkung": "Effet",
    "Zellen": "Cellules",
    "elastisch-plastisch": "élastique-plastique",
    "er hat keine Länge": "elle n’a pas de longueur",
    "fein": "fine",
    "grob": "grossière",
    "liegt in": "se trouve dans",
    "linear": "linéaire",
    "mit Material": "avec [Material:sg]",
    "nach links": "vers la gauche",
    "nach links oben": "vers le haut à gauche",
    "nach links unten": "vers le bas à gauche",
    "nach oben": "vers le haut",
    "nach rechts": "vers la droite",
    "nach rechts oben": "vers le haut à droite",
    "nach rechts unten": "vers le bas à droite",
    "nach unten": "vers le bas",
    "Statische Höhe der Lage unten, ab dem gedrückten Rand oben":
        "[statische Höhe:Sg] de la nappe inférieure, depuis [Rand:le] supérieur comprimé",
    "Statische Höhe der Lage oben, ab dem gedrückten Rand unten":
        "[statische Höhe:Sg] de la nappe supérieure, depuis [Rand:le] inférieur comprimé",
    "Statische Höhe der Lage links, ab dem gedrückten Rand rechts":
        "[statische Höhe:Sg] de la nappe de gauche, depuis [Rand:le] droit comprimé",
    "Statische Höhe der Lage rechts, ab dem gedrückten Rand links":
        "[statische Höhe:Sg] de la nappe de droite, depuis [Rand:le] gauche comprimé",
    "{anteil}·x-Vereinfachung": "Simplification {anteil}·x",
    (
        "{a} und {b} überlappen sich teilweise. Polygone dürfen sich berühren oder ganz ineinander"
        " liegen, aber nicht teilweise überlappen."):
        (
            "{a} et {b} se chevauchent partiellement. Des polygones peuvent se toucher ou se "
            "trouver entièrement l’un dans l’autre, mais pas se chevaucher partiellement."),
    "{heisst} muss eine Zahl sein, nicht {wert:g}.": "{heisst} doit être un nombre, pas {wert:g}.",
    "{n:g} Stk": "{n:g} pces",
    "{name} (Sorte {sorte})": "{name} ([Sorte:sg] {sorte})",
    "{name} (y = {y:g}, z = {z:g} mm) liegt nicht ganz im Beton. Bewehrung muss im Beton liegen.":
        (
            "{name} (y = {y:g}, z = {z:g} mm) ne se trouve pas entièrement dans [Beton:le]. "
            "[Bewehrung:Le] doit se trouver dans [Beton:le]."),
    (
        "{name} (y = {y:g}, z = {z:g} mm) liegt nicht ganz im Beton. Ein Spannglied muss im Beton "
        "liegen."):
        (
            "{name} (y = {y:g}, z = {z:g} mm) ne se trouve pas entièrement dans [Beton:le]. "
            "[Spannglied:Un] doit se trouver dans [Beton:le]."),
    "{name} hat keine Länge.": "{name} n’a pas de longueur.",
    (
        "{name} liegt auf dem Stahl von {stahl} und ersetzte ihn dort. Beton, der ein Rohr füllt, "
        "liegt ganz in seinem Loch."):
        (
            "{name} se trouve sur l’acier de {stahl} et le remplacerait à cet endroit. [Beton:Le] "
            "qui remplit [Rohr:un] se trouve entièrement dans son vide."),
    (
        "{name} liegt in keinem Polygon mit Material. Eine Aussparung nimmt Fläche weg – sie muss "
        "in einer liegen."):
        (
            "{name} ne se trouve dans aucun polygone avec [Material:sg]. [Aussparung:Un] retire de"
            " l’aire – il doit se trouver dans un polygone."),
    "{name} liegt nicht ganz im Beton.": "{name} ne se trouve pas entièrement dans [Beton:le].",
    "{name}, {k}. Stab (y = {y:.1f}, z = {z:.1f} mm) liegt nicht ganz im Beton.":
        (
            "{name}, [Stab:sg] {k} (y = {y:.1f}, z = {z:.1f} mm) ne se trouve pas entièrement dans"
            " [Beton:le]."),
    "{name}: Grenze nach dem Spannen": "{name} : limite après la mise en tension",
    "{name}: Mindestspannung nach allen Verlusten":
        "{name} : [Spannung:sg] minimale après toutes les pertes",
    "{name}: Vordehnung, mit dem Modul der {art}":
        "{name} : pré-allongement, avec le module des {art}",
    "{name}: das Polygon hat keine Fläche.": "{name} : le polygone n’a pas d’aire.",
    "{name}: der Durchmesser der verschmierten Stäbe muss grösser als null sein.":
        "{name} : le diamètre des [Stab:pl] réparties doit être supérieur à zéro.",
    "{name}: der Durchmesser muss grösser als null sein.":
        "{name} : le diamètre doit être supérieur à zéro.",
    "{name}: die Bügelteilung muss grösser als null sein.":
        "{name} : [Teilung:le] [Bügel:des] doit être supérieur à zéro.",
    "{name}: die Dicke muss grösser als null sein.":
        "{name} : l’épaisseur doit être supérieure à zéro.",
    (
        "{name}: die Kanten {i} und {j} kreuzen sich. Ein Polygon darf sich nicht selbst "
        "überschneiden."):
        (
            "{name} : [Kante:les] {i} et {j} se croisent. Un polygone ne doit pas se recouper "
            "lui-même."),
    (
        "{name}: die Länge der verschmierten Stäbe muss grösser als null sein – leer gilt die der "
        "Linie."):
        (
            "{name} : la longueur des [Stab:pl] réparties doit être supérieure à zéro – vide, "
            "celle de la ligne s’applique."),
    "{name}: die Teilung der verschmierten Stäbe muss grösser als null sein.":
        "{name} : [Teilung:le] des [Stab:pl] réparties doit être supérieur à zéro.",
    "{name}: ein Polygon braucht mindestens drei Punkte.":
        "{name} : un polygone nécessite au moins trois points.",
    "{name}: nach allen Verlusten": "{name} : après toutes les pertes",
    "{name}: nach allen Verlusten, nach Vorgabe": "{name} : après toutes les pertes, par défaut",
    "{name}: nach dem Spannen": "{name} : après la mise en tension",
    "{name}: nach dem Spannen, nach Vorgabe": "{name} : après la mise en tension, par défaut",
    "{name}: {art} aus {stoff}, die Fläche eingegeben": "{name} : {art} en {stoff}, aire saisie",
    "{name}: {stuecke} aus {stoff}": "{name} : {stuecke} en {stoff}",
    "{nennt} gibt es nicht als {art} ({tabelle}) – eine Art wählen":
        "{nennt} n’existe pas en {art} ({tabelle}) – choisir un type",
    "{nennt} gibt es nicht mit ⌀{durchmesser:g} mm ({tabelle}) – einen Durchmesser wählen":
        "{nennt} n’existe pas avec ⌀{durchmesser:g} mm ({tabelle}) – choisir un diamètre",
    "{nummer}. Lage (oben, {richtung})": "Nappe {nummer} (en haut, {richtung})",
    "{nummer}. Lage (unten, {richtung})": "Nappe {nummer} (en bas, {richtung})",
    "{titel}: Beiwert der Parabel": "{titel} : coefficient de la parabole",
    "Überdeckungen": "[Betonüberdeckung:Pl]",
    (
        "σ_p0 = {p0:.0f} N/mm² liegt über min(0.75·f_pk; 0.85·f_p0.1k) = {grenze:.0f} N/mm² "
        "({referenz})"):
        (
            "σ_p0 = {p0:.0f} N/mm² dépasse min(0.75·f_pk ; 0.85·f_p0.1k) = {grenze:.0f} N/mm² "
            "({referenz})"),
    "σ_p∞ = {pinf:.0f} N/mm² liegt unter 0.45·f_pk = {grenze:.0f} N/mm² ({referenz})":
        "σ_p∞ = {pinf:.0f} N/mm² est inférieure à 0.45·f_pk = {grenze:.0f} N/mm² ({referenz})",
    (
        "Bei einem Spannglied ist ε die Dehnung des Betons an seiner Stelle: mit Verbund ist der "
        "Stahl um seine Vordehnung ε_p mehr gedehnt, ohne Verbund hängt seine Spannung nicht an ε."):
        (
            "Pour [Spannglied:un], ε est [Dehnung:le] [Beton:du] à son emplacement : avec "
            "[Verbund:sg], l’acier est allongé en plus de son pré-allongement ε_p ; sans "
            "[Verbund:sg], sa [Spannung:sg] ne dépend pas de ε."),
    "Der Querschnitt hat keine Fläche.": "[Querschnitt:Le] n’a pas d’aire.",
    (
        "Der Querschnitt ist gezeichnet: Polygone, jedes mit seinem Material. Liegt ein Polygon "
        "ganz in einem anderen, ersetzt es dieses dort – eine Aussparung nimmt die Fläche weg. y "
        "zeigt nach rechts, z nach oben; alle Masse in Millimetern."):
        (
            "[Querschnitt:Le] est dessinée : des polygones, chacun avec son [Material:sg]. Si un "
            "polygone se trouve entièrement dans un autre, il le remplace à cet endroit – "
            "[Aussparung:un] retire l’aire. y pointe vers la droite, z vers le haut ; toutes les "
            "cotes en millimètres."),
    "Der Querschnitt ist zu niedrig für Überdeckung, Bügel und Stäbe oben und unten.":
        (
            "[Querschnitt:Le] est trop basse pour [Betonüberdeckung:le], [Bügel:les] et [Stab:les]"
            " en haut et en bas."),
    "Der Steg b_w muss schmaler sein als beide Gurte.":
        "[Steg:Le] b_w doit être plus étroite que les deux [Flansch:pl].",
    "Der Steg b_w muss schmaler sein als der Flansch b.":
        "[Steg:Le] b_w doit être plus étroite que [Flansch:le] b.",
    (
        "Die Stäbe {l.name} passen nicht in den Querschnitt – Überdeckung, Bügel oder Durchmesser "
        "sind zu gross."):
        (
            "Les [Stab:pl] {l.name} n’entrent pas dans [Querschnitt:le] – [Betonüberdeckung:le], "
            "[Bügel:les] ou le diamètre sont trop grands."),
    "Die Teilung der Linie muss grösser als null sein.":
        "[Teilung:Le] de la ligne doit être supérieur à zéro.",
    "Die Torsion konvergiert nicht in {hoechstens} Schritten.":
        "[Berechnung:Le] de [Torsion:le] ne converge pas en {hoechstens} pas.",
    (
        "Die Zugkraft im Spannstahl zählt zum Widerstand des Querschnitts; die Lastfälle stehen "
        "darum ohne Vorspannung da. Mit Verbund dehnt sich ein Glied mit dem Beton an seiner "
        "Stelle und trägt dazu seine Vordehnung: bei der Dehnung null des Querschnitts schon σ_p∞."
        " Ohne Verbund wirkt die Kraft nach allen Verlusten, ohne Zuwachs. Schlaff angesetzt – "
        "wenn die Vorspannung schon als Einwirkung in den Lastfällen steht – trägt ein Glied nur, "
        "was über σ_p∞ hinausgeht."):
        (
            "[Zugkraft:Le] dans [Spannstahl:le] compte dans [Widerstand:le] [Querschnitt:du] ; "
            "[Lastfall:les] sont donc donnés sans [Vorspannung:sg]. Avec [Verbund:sg], "
            "[Spannglied:un] s’allonge avec [Beton:le] à son emplacement et y ajoute son "
            "pré-allongement : à [Dehnung:sg] nulle [Querschnitt:du], il porte déjà σ_p∞. Sans "
            "[Verbund:sg], la force après toutes les pertes agit, sans accroissement. Pris comme "
            "passif – si [Vorspannung:le] figure déjà comme [Einwirkung:sg] dans [Lastfall:les] –,"
            " [Spannglied:un] ne porte que ce qui dépasse σ_p∞."),
    "Grenzen der Spannung nach dem Spannen und nach allen Verlusten":
        "Limites de [Spannung:le] après la mise en tension et après toutes les pertes",
    (
        "Querschnitt, Vordehnung und Spannkraft eines Glieds – A_p aus n Drähten, Litzen oder "
        "Stäben oder eingegeben"):
        (
            "Aire, pré-allongement et force de [Vorspannung:sg] [Spannglied:du] – A_p à partir de "
            "n fils, [Litze:pl] ou [Stab:pl], ou saisie"),
    "Spannglied im Querschnitt": "[Spannglied:Sg] dans [Querschnitt:le]",
    "Spannungsfunktion von Prandtl; am Rand des Hohlraums k ist φ = φ_k":
        "Fonction de [Spannung:sg] de Prandtl ; sur [Rand:le] de la cavité k, φ = φ_k",
    "T-Balken": "[Balken:Sg] en T",
    "Torsionsträgheitsmoment aus der Spannungsfunktion":
        "[Trägheitsmoment:Sg] de [Torsion:sg] à partir de la fonction de [Spannung:sg]",
    "Torsionsträgheitsmoment, nach Richardson aus beiden Gittern":
        (
            "[Trägheitsmoment:Sg] de [Torsion:sg], par extrapolation de Richardson à partir des "
            "deux grilles"),
    "er trennt nirgends Material von Material – er muss durch den Querschnitt gehen":
        (
            "elle ne sépare nulle part [Material:sg] de [Material:sg] – elle doit traverser "
            "[Querschnitt:le]"),
    "{name}: Spannkraft nach allen Verlusten":
        "{name} : force de [Vorspannung:sg] après toutes les pertes",
    (
        "{titel}: schlaff und ohne Verbund – das Glied trägt über die angesetzte Vorspannung "
        "hinaus nichts ({referenz})."):
        (
            "{titel} : passif et sans [Verbund:sg] – [Spannglied:le] ne porte rien au-delà de "
            "[Vorspannung:le] prise en compte ({referenz})."),
    (
        "Für ein beliebiges Polygon gibt es keine Formel für I_T. Gerechnet wird mit der "
        "Spannungsfunktion φ von Prandtl, auf einem Gitter: seine Linien laufen durch jede "
        "waagrechte und lotrechte Kante, je Zelle gibt es einen Wert, und eine schräge Kante wird "
        "zwischen zwei Zellmitten genau geschnitten. Am Rand eines Hohlraums ist φ fest, und "
        "hinaus fliesst so viel, wie der Hohlraum Fläche hat. Der Fehler fällt mit dem Quadrat der"
        " Zellgrösse; ein zweites Gitter, jede Zelle halbiert, hebt ihn heraus."):
        (
            "Pour un polygone quelconque, il n’existe pas de formule pour I_T. [Berechnung:Le] "
            "utilise la fonction de [Spannung:sg] φ de Prandtl sur une grille : ses lignes passent"
            " par chaque [Kante:sg] horizontale et verticale, chaque cellule a une valeur, et "
            "[Kante:un] inclinée est coupée exactement entre deux centres de cellule. Sur "
            "[Rand:le] d’une cavité, φ est constant, et il en sort autant que la cavité a d’aire. "
            "L’erreur décroît avec le carré de la taille des cellules ; une seconde grille, chaque"
            " cellule divisée par deux, l’élimine."),
    "Trägheitsmomente eines Polygons, bezogen auf den Schwerpunkt":
        "[Trägheitsmoment:Pl] d’un polygone, relatifs [Schwerpunkt:au]",
    "{name} liegt nicht ganz im Beton. Eine Schubwand wird von Gurt zu Gurt im Beton gezeichnet.":
        (
            "{name} ne se trouve pas entièrement dans [Beton:le]. [Schubwand:Un] se dessine "
            "d’[Flansch:sg] à [Flansch:sg] dans [Beton:le]."),
    (
        "Die Querkraft quer zu allen Schubwänden kann keine Wand aufnehmen. Eine Wand in dieser "
        "Richtung zeichnen."):
        (
            "Aucune [Wand:sg] ne peut reprendre [Querkraft:le] transversal à tous [Schubwand:les]."
            " Dessiner une [Wand:sg] dans cette direction."),
    (
        "Die Torsion braucht Schubwände, die eine Zelle umschliessen, oder mindestens drei Wände, "
        "die sich nicht in einem Punkt treffen."):
        (
            "[Torsion:Le] exige [Schubwand:des] qui entourent une cellule, ou au moins trois "
            "[Wand:pl] qui ne se coupent pas en un même point."),
    "Es gibt keine Schubwand.": "Il n’y a [Schubwand:aucun].",
    "{name} ({herkunft})": "{name} ({herkunft})",
    "{name}.{teil}": "{name}.{teil}",
    "schlaff|spannglied": "non précontraint",
    "{art}, Rand oben": "{art}, [Rand:sg] supérieur",
    "{art}, Rand unten": "{art}, [Rand:sg] inférieur",
    "{art}, Rand links": "{art}, [Rand:sg] gauche",
    "{art}, Rand rechts": "{art}, [Rand:sg] droit",
    "{art}, äusserste Lage oben": "{art}, nappe extrême en haut",
    "{art}, äusserste Lage unten": "{art}, nappe extrême en bas",
    "{art}, äusserste Lage links": "{art}, nappe extrême à gauche",
    "{art}, äusserste Lage rechts": "{art}, nappe extrême à droite",
    "gemischt": "mixte",
    "mit|verbund": "adhérent",
    "ohne|verbund": "non adhérent",
    "Auf der Linie lägen {n} Stäbe, höchstens {grenze} sind vorgesehen.":
        "Il y aurait {n} [Stab:pl] sur la ligne, {grenze} au plus sont prévues.",
    (
        "Die Druckdiagonale ist mit α = {alpha}° flacher als {ALPHA_MIN}°. Das gilt nur bei "
        "deutlichem Längsdruck ({REFERENZ_ALPHA_MIN})."):
        (
            "Avec α = {alpha}°, [Druckdiagonale:le] est plus plate que {ALPHA_MIN}°. Cela ne vaut "
            "que sous une nette compression longitudinale ({REFERENZ_ALPHA_MIN})."),
}
