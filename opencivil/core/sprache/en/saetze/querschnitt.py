# Die Sätze aus opencivil/querschnitt/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abmessungen": "Dimensions",
    "Abmessungen – Beton {beton_name}": "Dimensions – [Beton:sg] {beton_name}",
    "Abminderung der Betondruckfestigkeit in der Druckdiagonalen":
        "Reduction of the [Beton:sg] [Druckfestigkeit:sg] in the [Druckdiagonale:pl]",
    "Angabe": "Specification",
    "Angaben zum Querschnitt": "[Querschnitt:Sg] data",
    "Anzahl Stäbe": "Number of bars",
    "Auf Druck elastisch-plastisch": "Elastic-plastic in compression",
    "Aufbeton": "Topping [Beton:sg]",
    "Bemessung": "[Bemessung:Sg]",
    "Betrachtete Breite (x)": "Considered width (x)",
    "Betrachtete Breite (y)": "Considered width (y)",
    "Bewehrung": "[Bewehrung:Sg]",
    "Bewehrung und Schubwände": "[Bewehrung:Sg] and [Schubwand:pl]",
    "Bewehrungsquerschnitt {bezeichnung}": "[Bewehrung:Sg] area {bezeichnung}",
    "Breite": "Width",
    "Breite Obergurt": "Top [Flansch:sg] width",
    "Breite Untergurt": "Bottom [Flansch:sg] width",
    "Breite oben": "Top width",
    "Breite unten": "Bottom width",
    "Bruttoquerschnitt": "Gross [Querschnitt:sg]",
    "Bügelteilung in x-Richtung": "[Bügel:Sg] spacing in the x-direction",
    "Bügelzahl über die betrachtete Breite": "Number of [Bügel:pl] over the considered width",
    "Das Glied dehnt sich mit dem Beton an seiner Stelle ({referenz}).":
        (
            "The [Spannglied:sg] elongates together with the [Beton:sg] at its location "
            "({referenz})."),
    "Dicke Obergurt": "Top [Flansch:sg] thickness",
    "Dicke Untergurt": "Bottom [Flansch:sg] thickness",
    "Dicke oben": "Top thickness",
    "Dicke unten": "Bottom thickness",
    "Die Fläche A_p eingegeben, dazu nur die Art: von ihr hängt E_p ab (SIA 262:2025, 3.3.2.4).":
        "The area A_p entered, plus only the type: E_p depends on it (SIA 262:2025, 3.3.2.4).",
    (
        "Die Spannung nach allen Verlusten als Anteil von σ_p0, höchstens 1 – Vorgabe "
        "{ANTEIL_NACH_VERLUSTEN:.2f}, nach Vorgabe, nicht nachgeschlagen; die Verluste hängen am "
        "Bauwerk (SIA 262:2025, 4.1.5.3)"):
        (
            "The [Spannung:sg] after all losses as a fraction of σ_p0, at most 1 – default "
            "{ANTEIL_NACH_VERLUSTEN:.2f}, by default, not looked up; the losses depend on the "
            "[Bauwerk:sg] (SIA 262:2025, 4.1.5.3)"),
    (
        "Die Spannung nach dem Spannen als Anteil von f_pk, höchstens 1 – Vorgabe "
        "{ANTEIL_SPANNEN:.2f}, nach Vorgabe, nicht nachgeschlagen"):
        (
            "The [Spannung:sg] after tensioning as a fraction of f_pk, at most 1 – default "
            "{ANTEIL_SPANNEN:.2f}, by default, not looked up"),
    (
        "Die Vordehnung ist σ_p∞/E_p: die Stauchung des Betons beim Vorspannen fällt weg "
        "({NACH_VORGABE})."):
        (
            "The prestrain is σ_p∞/E_p: the shortening of the [Beton:sg] during [Vorspannung:sg] "
            "is neglected ({NACH_VORGABE})."),
    "Durchmesser {name}": "Diameter {name}",
    "Erzeugnis": "Product",
    "Es wirkt die Kraft nach allen Verlusten, ohne Zuwachs ({referenz}).":
        "The force after all losses acts, without increase ({referenz}).",
    "Flanschbreite": "[Flansch:Sg] width",
    "Flanschdicke": "[Flansch:Sg] thickness",
    "Fläche des Bruttoquerschnitts": "Area of the gross [Querschnitt:sg]",
    (
        "Geneigt zählt ein Glied im Biegewiderstand und im Gebrauch, als läge es längs: cos β_p ≈ "
        "1, bis {grenze:.0f}° mindestens {cos:.2f} ({vorgabe}). Seine lotrechte Kraft nimmt der "
        "Nachweis der Querkraft mit ({guenstig}; {unguenstig})."):
        (
            "An inclined [Spannglied:sg] counts in the [Biegewiderstand:sg] and in service as if "
            "it lay longitudinally: cos β_p ≈ 1, up to {grenze:.0f}° at least {cos:.2f} "
            "({vorgabe}). Its vertical force is included in the [Nachweis:sg] of the "
            "[Querkraft:sg] ({guenstig}; {unguenstig})."),
    "Grundbewehrung": "[Grundbewehrung:Sg]",
    "Grösste Neigung der Druckdiagonalen": "Largest inclination of the [Druckdiagonale:pl]",
    "Grösstes Mass der Einlage (Breite oder Höhe)":
        "Largest dimension of the embedded item (width or height)",
    "Grösstkorndurchmesser": "[Grösstkorn:Sg]",
    "Hand": "Hand",
    "Handrechnung": "[Handrechnung:Sg]",
    "Hohlkasten": "Hollow box",
    "Höhe": "Height",
    "Höhe der Distanzhalter": "Height of the spacers",
    "Höhe der Distanzhalter (OK innere untere bis UK innere obere Lage)":
        (
            "Height of the spacers (top of the inner bottom layer to underside of the inner top "
            "layer)"),
    (
        "I_T nach St. Venant am Bruttoquerschnitt, ungerissen und ohne Bewehrung, numerisch aus "
        "der Spannungsfunktion von Prandtl (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "I_T according to St. Venant on the gross [Querschnitt:sg], uncracked and without "
            "[Bewehrung:sg], computed numerically from Prandtl’s [Spannung:sg] function (by "
            "default, not looked up)."),
    "Kleinste Neigung der Druckdiagonalen": "Smallest inclination of the [Druckdiagonale:pl]",
    "Kreis": "Circle",
    "Linear bis zum Bruch": "Linear up to [Bruch:sg]",
    (
        "Mit der {self.beschriftung} gibt es zu dieser Einwirkung keine Dehnungsebene – präzise "
        "rechnen."):
        (
            "With the {self.beschriftung}, there is no [Dehnung:sg] plane for this [Einwirkung:sg]"
            " – calculate precisely."),
    (
        "Neigung gegen die Stabachse in Grad, höchstens {GRENZE_NEIGUNG:.0f}° – positiv, wo die "
        "lotrechte Kraft des Glieds wie ein positives V_z wirkt: dann trägt sie es mit "
        "({REFERENZ_GUENSTIG}); wirkt sie entgegen, vergrössert sie die Kraft der Wände "
        "({REFERENZ_UNGUENSTIG})."):
        (
            "Inclination to the [Stab:sg] [Achse:sg] in degrees, at most {GRENZE_NEIGUNG:.0f}° – "
            "positive where the vertical force of the [Spannglied:sg] acts like a positive V_z: it"
            " then helps carry it ({REFERENZ_GUENSTIG}); if it acts against it, it increases the "
            "force in the [Wand:pl] ({REFERENZ_UNGUENSTIG})."),
    "OK innere untere Lage bis UK innere obere Lage":
        "Top of the inner bottom layer to underside of the inner top layer",
    "Platte mit Aufbeton": "[Platte:Sg] with topping [Beton:sg]",
    "Plattendicke": "[Platte:Sg] thickness",
    "Präzise ohne Vereinfachung": "Precise, without simplification",
    (
        "Querschnitt '{self.name}': die {self_lagen_unten_nummer}. und die "
        "{self_lagen_oben_nummer}. Lage müssen entgegengesetzte Richtungen haben."):
        (
            "[Querschnitt:Sg] “{self.name}”: layers {self_lagen_unten_nummer} and "
            "{self_lagen_oben_nummer} must have opposite directions."),
    "Querschnitt des Spannstahls": "[Querschnitt:Sg] of the [Spannstahl:sg]",
    "Querschnitt eines Bügelschenkels": "[Querschnitt:Sg] of one [Bügel:sg] leg",
    "Rechteck": "Rectangle",
    "Schlaff zählt die Neigung nicht: sie steht mit der Vorspannung in den Lastfällen.":
        (
            "Unstressed, the inclination does not count: it is included with the [Vorspannung:sg] "
            "in the [Lastfall:pl]."),
    "Schubwände": "[Schubwand:Pl]",
    "Schwerpunkt, y": "[Schwerpunkt:Sg], y",
    "Schwerpunkt, z": "[Schwerpunkt:Sg], z",
    "Spannglieder": "[Spannglied:Pl]",
    "Spannkraft nach allen Verlusten": "[Vorspannung:Sg] force after all losses",
    "Spannung nach allen Verlusten": "[Spannung:Sg] after all losses",
    "Spannung nach dem Spannen": "[Spannung:Sg] after tensioning",
    "Stabdurchmesser": "[Stabdurchmesser:Sg]",
    "Stabdurchmesser {bezeichnung}": "[Stabdurchmesser:Sg] {bezeichnung}",
    "Stahldichte {STAHLDICHTE:g} kg/m³": "Steel density {STAHLDICHTE:g} kg/m³",
    "Stahlfläche der Bewehrung": "Steel area of the [Bewehrung:sg]",
    "Stegbreite": "[Steg:Sg] width",
    "Teilung {bezeichnung}": "[Teilung:Sg] {bezeichnung}",
    "Teilung {name}": "[Teilung:Sg] {name}",
    "Tiefe {bezeichnung} ab Oberkante": "Depth {bezeichnung} from the top",
    "Torsionsträgheitsmoment": "[Torsion:Sg] constant",
    "Torsionsträgheitsmoment nach St. Venant": "[Torsion:Sg] constant according to St. Venant",
    "Trapez": "Trapezoid",
    "Vordehnung": "Prestrain",
    "Wanddicke": "[Wand:Sg] thickness",
    "Woraus der Aufbeton ist – die Platte darunter aus dem Material oben":
        (
            "What the topping [Beton:sg] is made of – the [Platte:sg] below uses the [Material:sg]"
            " above"),
    "\\text{{Achse}}\\ [\\mathrm{{mm}}]": "\\text{{[Achse:Sg]}}\\ [\\mathrm{{mm}}]",
    "\\text{{Lage}}\\ [\\mathrm{{mm}}]": "\\text{{Position}}\\ [\\mathrm{{mm}}]",
    "gemischte Werte": "mixed values",
    "mit Verbund": "with [Verbund:sg]",
    "mit Vordehnung": "with prestrain",
    "ohne Bügel": "without [Bügel:pl]",
    "ohne Verbund": "without [Verbund:sg]",
    "präzise": "precise",
    "schlaff mit Restfestigkeit": "unstressed with residual strength",
    (
        "{glieder}: k_p∞ = {anteil:.2f} nach Vorgabe, {verlust:.0f} % Verlust – die Verluste "
        "hängen am Bauwerk ({referenz}), die Vorgabe ersetzt ihre Rechnung nicht."):
        (
            "{glieder}: k_p∞ = {anteil:.2f} by default, {verlust:.0f} % loss – the losses depend "
            "on the [Bauwerk:sg] ({referenz}); the default does not replace their [Berechnung:sg]."),
    "{lage.nummer}. Lage {art.beschriftung}": "layer {lage.nummer} {art.beschriftung}",
    "{len_punkte} Stäbe, Abstand {abstand:.0f} mm": "{len_punkte} bars, spacing {abstand:.0f} mm",
    "{name}: Punkt {i} und Punkt {j} liegen aufeinander.":
        "{name}: point {i} and point {j} coincide.",
    "Überdeckung": "[Betonüberdeckung:Sg]",
    "β_p > 0: die lotrechte Kraft des Glieds wirkt wie ein positives V_z.":
        "β_p > 0: the vertical force of the [Spannglied:sg] acts like a positive V_z.",
    "Gemeinsamer Schwerpunkt der Lage": "Common [Schwerpunkt:sg] of the layer",
    "Querschnitt '{self.name}': die Lagen müssen von 1 bis {LAGENZAHL} durchnummeriert sein.":
        (
            "[Querschnitt:Sg] “{self.name}”: the layers must be numbered consecutively from 1 to "
            "{LAGENZAHL}."),
    (
        "Querschnitt '{self.name}': es müssen genau {LAGENZAHL} Lagen angegeben werden, erhalten: "
        "{len_self_lagen}."):
        (
            "[Querschnitt:Sg] “{self.name}”: exactly {LAGENZAHL} layers must be given, received: "
            "{len_self_lagen}."),
    "Querschnitt '{self.name}': ohne Bewehrung lässt sich kein Widerstand bestimmen.":
        (
            "[Querschnitt:Sg] “{self.name}”: without [Bewehrung:sg], no [Widerstand:sg] can be "
            "determined."),
    "charakteristisch": "characteristic",
    (
        "der Teil auf der Seite des Pfeils hängt noch ausserhalb der Strecke am Rest – sie muss "
        "ganz durch den Querschnitt gehen"):
        (
            "the part on the side of the arrow is still attached to the rest beyond the line "
            "segment – it must pass completely through the [Querschnitt:sg]"),
    "x-Richtung": "x direction",
    "y-Richtung": "y direction",
    "Bewehrung der Lage": "[Bewehrung:Sg] of the layer",
    "Bewehrungsquerschnitt über die Breite b": "[Bewehrung:Sg] area over the width b",
    "Bügelteilung in y-Richtung": "[Bügel:Sg] spacing in the y direction",
    (
        "Die Vorspannung steht schon als Einwirkung in den Lastfällen, samt dem, was ihre Neigung "
        "zur Querkraft beiträgt: das Glied trägt nur noch, was über σ_p∞ hinausgeht "
        "({REFERENZ_EINWIRKUNG})."):
        (
            "The [Vorspannung:sg] is already included as [Einwirkung:a] in the [Lastfall:pl], "
            "together with what its inclination contributes to the [Querkraft:sg]: the "
            "[Spannglied:sg] only carries what exceeds σ_p∞ ({REFERENZ_EINWIRKUNG})."),
    (
        "Die Vorspannung zählt zum Widerstand: das Glied trägt schon σ_p∞, bevor eine Last wirkt –"
        " die Lastfälle ohne Vorspannung eingeben ({REFERENZ_WIDERSTAND})."):
        (
            "The [Vorspannung:sg] counts towards the [Widerstand:sg]: the [Spannglied:sg] already "
            "carries σ_p∞ before any [Last:sg] acts – enter the [Lastfall:pl] without "
            "[Vorspannung:sg] ({REFERENZ_WIDERSTAND})."),
    (
        "Drähte, Litzen oder Stäbe, die Tabelle 7 für die Sorte nennt, je mit ihrer Fläche aus der"
        " Tabelle, und wie viele davon ({TABELLE_7})."):
        (
            "Wires, [Litze:pl] or bars that table 7 lists for the [Sorte:sg], each with its area "
            "from the table, and how many of them ({TABELLE_7})."),
    "Zug links": "tension on the left",
    "Zug rechts": "tension on the right",
    "{art}, Punkt C": "{art}, point C",
    "Einen Querschnitt aus {teile} rechnet das Werkzeug nicht.":
        "The tool does not calculate [Querschnitt:a] made of {teile}.",
    "{art} ({namen})": "{art} ({namen})",
    "{kurz} (f_c{k}, f_y{k})": "{kurz} (f_c{k}, f_y{k})",
    "{name} trennt nichts ab: {grund}.": "{name} separates nothing: {grund}.",
    "-Vereinfachung": "-simplification",
    "OK innere untere Lage": "Top of inner bottom [Bewehrungslage:sg]",
    "UK innere obere Lage": "Bottom of inner top [Bewehrungslage:sg]",
    "Zug, gerissen": "tension, cracked",
    "auf|laenge": "over",
    "entspannt": "slack",
    "gedrückt: trägt nicht": "compressed: carries nothing",
    "gedrückt: weggelassen": "compressed: omitted",
    "jenseits der Bruchdehnung": "beyond the [Bruchdehnung:sg]",
    "jenseits der Bruchstauchung": "beyond the ultimate compressive [Dehnung:sg]",
    "jenseits der Grenzdehnung": "beyond the ultimate [Dehnung:sg]",
    "sonst (gebrochen)": "otherwise (failed)",
    "verschmiert": "smeared",
    "verschmiert:": "smeared:",
    "Querschnittsanalyse: {name}": "[Querschnittsanalyse:Sg]: {name}",
    "Plattenanalyse: {name}": "Analysis of [Platte:sg]: {name}",
    "1 Stab": "1 bar",
    "Anteil von f_pk nach dem Spannen": "Fraction of f_pk after tensioning",
    "Anteil von σ_p0 nach allen Verlusten": "Fraction of σ_p0 after all losses",
    "Anzahl der Drähte, Litzen oder Stäbe": "Number of wires, [Litze:pl] or bars",
    "Auf der Linie bleibt kein Stab: ein Feld, beide Enden frei.":
        "No bar remains on the line: one interval, both ends left free.",
    "Baustahl, elastisch-plastisch": "[Baustahl:Sg], elastic-plastic",
    "Beiwert der Parabel": "Parabola coefficient",
    "Beton ungerissen, in Druck und Zug": "[Beton:Sg] uncracked, in compression and tension",
    "Beton, Parabel-Rechteck": "[Beton:Sg], parabola-rectangle",
    "Beton, Spannungsblock {BLOCKANTEIL}·x": "[Beton:Sg], [Spannungsblock:sg] {BLOCKANTEIL}·x",
    "Beton, linear in Druck und Zug": "[Beton:Sg], linear in compression and tension",
    "Betonstahl nur auf Zug": "[Betonstahl:Sg] in tension only",
    "Bewehrung nur auf einer Seite → keine Distanzhalter.":
        "[Bewehrung:Sg] on one side only → no spacers.",
    "Bewehrungslagen": "[Bewehrungslage:Pl]",
    "Bewehrungsquerschnitt aus der Stabzahl": "Area of [Bewehrung:sg] from the number of bars",
    "Bilineare Beziehung des Betonstahls": "Bilinear relationship of [Betonstahl:sg]",
    "Bilineare Beziehung des Spannstahls": "Bilinear relationship of [Spannstahl:sg]",
    "Blechverbundquerschnitt": "[Blechverbunddecke:Sg] [Querschnitt:sg]",
    "Bügelquerschnitt je Länge einer Schubwand (n Schnitte)":
        "[Bügel:Sg] area per length of a [Schubwand:sg] (n legs)",
    "Das Polygon hat keine Fläche.": "The polygon has no area.",
    "Der Flansch h_f muss dünner sein als die Höhe h.":
        "The [Flansch:sg] h_f must be thinner than the height h.",
    "Der Querschnitt hat keine Fläche.": "The [Querschnitt:sg] has no area.",
    (
        "Der Querschnitt ist gezeichnet: Polygone, jedes mit seinem Material. Liegt ein Polygon "
        "ganz in einem anderen, ersetzt es dieses dort – eine Aussparung nimmt die Fläche weg. y "
        "zeigt nach rechts, z nach oben; alle Masse in Millimetern."):
        (
            "The [Querschnitt:sg] is drawn: polygons, each with its [Material:sg]. If a polygon "
            "lies entirely inside another, it replaces it there – a [Aussparung:sg] removes the "
            "area. y points to the right, z upwards; all dimensions in millimetres."),
    "Der Querschnitt ist zu niedrig für Überdeckung, Bügel und Stäbe oben und unten.":
        "The [Querschnitt:sg] is too low for cover, [Bügel:pl] and bars at the top and bottom.",
    "Der Steg b_w muss schmaler sein als beide Gurte.":
        "The [Steg:sg] b_w must be narrower than both [Flansch:pl].",
    "Der Steg b_w muss schmaler sein als der Flansch b.":
        "The [Steg:sg] b_w must be narrower than the [Flansch:sg] b.",
    "Die Gurte h_o und h_u müssen zusammen dünner sein als die Höhe h.":
        "The [Flansch:pl] h_o and h_u together must be thinner than the height h.",
    "Die Stablinie hat keine Länge.": "The bar line has no length.",
    "Die Stabzahl der Linie muss ganz sein.":
        "The number of bars on the line must be a whole number.",
    "Die Stabzahl der Linie muss grösser als null sein.":
        "The number of bars on the line must be greater than zero.",
    "Die Stahlfläche der Linie muss grösser als null sein.":
        "The steel area of the line must be greater than zero.",
    (
        "Die Stäbe {l.name} liegen ineinander – ihr Abstand {abstand:.0f} mm ist kleiner als ihr "
        "Durchmesser {d:g} mm."):
        (
            "The bars {l.name} overlap – their spacing {abstand:.0f} mm is smaller than their "
            "diameter {d:g} mm."),
    (
        "Die Stäbe {l.name} passen nicht in den Querschnitt – Überdeckung, Bügel oder Durchmesser "
        "sind zu gross."):
        (
            "The bars {l.name} do not fit into the [Querschnitt:sg] – cover, [Bügel:pl] or "
            "diameter too large."),
    "Die Teilung der Linie muss grösser als null sein.":
        "The [Teilung:sg] of the line must be greater than zero.",
    "Die Wände müssen dünner sein als die halbe Breite und Höhe.":
        "The [Wand:pl] must be thinner than half the width and height.",
    "Die beiden Gitter": "The two grids",
    "Die gefundene Dehnungsebene erzeugt diese Einwirkung nicht.":
        "The [Dehnung:sg] plane found does not produce this [Einwirkung:sg].",
    (
        "Ein einzelner Stab kann nicht zugleich am Anfang und am Ende liegen. Starteisen oder "
        "Endeisen ausschalten."):
        (
            "A single bar cannot lie at both the start and the end. Switch off the start bar or "
            "the end bar."),
    "Elastisch-plastische Beziehung des Baustahls": "Elastic-plastic relationship of [Baustahl:sg]",
    "Elastisch-plastische Beziehung des Holzes": "Elastic-plastic relationship of [Holz:sg]",
    "Elastisch-plastische Beziehung des Profilblechstahls":
        "Elastic-plastic relationship of [Profilblechstahl:sg]",
    "Fläche und Schwerpunkt eines Polygons (Satz von Gauss)":
        "Area and [Schwerpunkt:sg] of a polygon (Gauss’s theorem)",
    "Gitter": "Grid",
    "Grenzen der Spannung nach dem Spannen und nach allen Verlusten":
        "Limits of the [Spannung:sg] after tensioning and after all losses",
    "Holz, auf Druck elastisch-plastisch": "[Holz:Sg], elastic-plastic in compression",
    "Holz, linear": "[Holz:Sg], linear",
    "Kein Betonstahl gezeichnet.": "No [Betonstahl:sg] drawn.",
    "Keine Bewehrung gezeichnet.": "No [Bewehrung:sg] drawn.",
    "Keine Vorlage '{schluessel}' (bekannt sind: {bekannt}).":
        "No [Vorlage:sg] “{schluessel}” (known: {bekannt}).",
    "Lineare Beziehung des Holzes": "Linear relationship of [Holz:sg]",
    "Noch nichts mit Material gezeichnet.": "Nothing drawn with [Material:sg] yet.",
    "Parabel-Rechteck-Beziehung des Betons": "Parabola-rectangle relationship of [Beton:sg]",
    "Polygone des Querschnitts": "Polygons of the [Querschnitt:sg]",
    "Profilblechstahl, elastisch-plastisch": "[Profilblechstahl:Sg], elastic-plastic",
    "Querschnitt eines Drahts, einer Litze oder eines Stabs":
        "Area of a wire, a [Litze:sg] or a bar",
    "Rand ohne Bewehrung": "[Rand:Sg] without [Bewehrung:sg]",
    "Randabstand [mm]": "Distance from [Rand:sg] [mm]",
    "Randabstände, Tiefen ab Oberkante und Bewehrungsquerschnitte":
        "Distances from [Rand:sg], depths from the top face and areas of [Bewehrung:sg]",
    "Spannglied im Querschnitt": "[Spannglied:Sg] in the [Querschnitt:sg]",
    "Spannstahl, bilinear": "[Spannstahl:Sg], bilinear",
    "Spannungen nach dem Spannen und nach allen Verlusten, aus den Faktoren des Glieds":
        (
            "[Spannung:Pl] after tensioning and after all losses, from the factors of the "
            "[Spannglied:sg]"),
    "Spannungsblock des Betons": "[Spannungsblock:Sg] of [Beton:sg]",
    "Stahl, bilinear": "Steel, bilinear",
    "Stahl, nur auf Zug": "Steel, in tension only",
    "Stahlbetonquerschnitt": "[Stahlbeton:Sg] [Querschnitt:sg]",
    "Teilung einer Stablinie: gleiche Felder, auf die Länge gerundet":
        "[Teilung:Sg] of a bar line: equal intervals, rounded to the length",
    "Trägheitsmomente eines Polygons, bezogen auf den Schwerpunkt":
        "[Trägheitsmoment:Pl] of a polygon, about the [Schwerpunkt:sg]",
    "Verschmierte Stäbe: ⌀ im Abstand s über die Länge L":
        "Smeared bars: ⌀ at spacing s over the length L",
    "Werkstoffgesetz {name}, {rechenart}": "[Werkstoffgesetz:Sg] {name}, {rechenart}",
    "Werte des Betons": "Values of [Beton:sg]",
    "Werte des Holzes": "Values of [Holz:sg]",
    "Werte des Spannglieds": "Values of the [Spannglied:sg]",
    "Werte des Spannstahls": "Values of [Spannstahl:sg]",
    "Werte des Stahls": "Values of the steel",
    "Wirkung": "Effect",
    "Zellen": "Cells",
    "elastisch-plastisch": "elastic-plastic",
    "er hat keine Länge": "it has no length",
    "er trennt nirgends Material von Material – er muss durch den Querschnitt gehen":
        (
            "nowhere does it separate [Material:sg] from [Material:sg] – it must pass through the "
            "[Querschnitt:sg]"),
    "fein": "fine",
    "grob": "coarse",
    "liegt in": "lies in",
    "linear": "linear",
    "mit Material": "with [Material:sg]",
    "nach links": "to the left",
    "nach links oben": "to the upper left",
    "nach links unten": "to the lower left",
    "nach oben": "upwards",
    "nach rechts": "to the right",
    "nach rechts oben": "to the upper right",
    "nach rechts unten": "to the lower right",
    "nach unten": "downwards",
    "Statische Höhe der Lage unten, ab dem gedrückten Rand oben":
        "[statische Höhe:Sg] of the bottom layer, from the compressed top [Rand:sg]",
    "Statische Höhe der Lage oben, ab dem gedrückten Rand unten":
        "[statische Höhe:Sg] of the top layer, from the compressed bottom [Rand:sg]",
    "Statische Höhe der Lage links, ab dem gedrückten Rand rechts":
        "[statische Höhe:Sg] of the left layer, from the compressed right [Rand:sg]",
    "Statische Höhe der Lage rechts, ab dem gedrückten Rand links":
        "[statische Höhe:Sg] of the right layer, from the compressed left [Rand:sg]",
    "{anteil}·x-Vereinfachung": "{anteil}·x simplification",
    (
        "{a} und {b} überlappen sich teilweise. Polygone dürfen sich berühren oder ganz ineinander"
        " liegen, aber nicht teilweise überlappen."):
        (
            "{a} and {b} partially overlap. Polygons may touch or lie entirely inside one another,"
            " but not partially overlap."),
    "{heisst} muss eine Zahl sein, nicht {wert:g}.": "{heisst} must be a number, not {wert:g}.",
    "{n:g} Stk": "{n:g} pcs",
    "{name} (Sorte {sorte})": "{name} ([Sorte:sg] {sorte})",
    "{name} (y = {y:g}, z = {z:g} mm) liegt nicht ganz im Beton. Bewehrung muss im Beton liegen.":
        (
            "{name} (y = {y:g}, z = {z:g} mm) does not lie entirely within the [Beton:sg]. "
            "[Bewehrung:Sg] must lie within the [Beton:sg]."),
    (
        "{name} (y = {y:g}, z = {z:g} mm) liegt nicht ganz im Beton. Ein Spannglied muss im Beton "
        "liegen."):
        (
            "{name} (y = {y:g}, z = {z:g} mm) does not lie entirely within the [Beton:sg]. A "
            "[Spannglied:sg] must lie within the [Beton:sg]."),
    "{name} hat keine Länge.": "{name} has no length.",
    (
        "{name} liegt auf dem Stahl von {stahl} und ersetzte ihn dort. Beton, der ein Rohr füllt, "
        "liegt ganz in seinem Loch."):
        (
            "{name} lies on the steel of {stahl} and would replace it there. [Beton:Sg] filling a "
            "[Rohr:sg] lies entirely within its hole."),
    (
        "{name} liegt in keinem Polygon mit Material. Eine Aussparung nimmt Fläche weg – sie muss "
        "in einer liegen."):
        (
            "{name} does not lie in any polygon with [Material:sg]. A [Aussparung:sg] removes area"
            " – it must lie inside one."),
    "{name} liegt nicht ganz im Beton.": "{name} does not lie entirely within the [Beton:sg].",
    "{name} liegt nicht ganz im Beton. Eine Schubwand wird von Gurt zu Gurt im Beton gezeichnet.":
        (
            "{name} does not lie entirely within the [Beton:sg]. A [Schubwand:sg] is drawn from "
            "[Flansch:sg] to [Flansch:sg] within the [Beton:sg]."),
    "{name}, {k}. Stab (y = {y:.1f}, z = {z:.1f} mm) liegt nicht ganz im Beton.":
        (
            "{name}, bar {k} (y = {y:.1f}, z = {z:.1f} mm) does not lie entirely within the "
            "[Beton:sg]."),
    "{name}: Grenze nach dem Spannen": "{name}: limit after tensioning",
    "{name}: Mindestspannung nach allen Verlusten":
        "{name}: minimum [Spannung:sg] after all losses",
    "{name}: das Polygon hat keine Fläche.": "{name}: the polygon has no area.",
    "{name}: der Durchmesser der verschmierten Stäbe muss grösser als null sein.":
        "{name}: the diameter of the smeared bars must be greater than zero.",
    "{name}: der Durchmesser muss grösser als null sein.":
        "{name}: the diameter must be greater than zero.",
    "{name}: die Bügelteilung muss grösser als null sein.":
        "{name}: the [Bügel:sg] spacing must be greater than zero.",
    "{name}: die Dicke muss grösser als null sein.":
        "{name}: the thickness must be greater than zero.",
    (
        "{name}: die Kanten {i} und {j} kreuzen sich. Ein Polygon darf sich nicht selbst "
        "überschneiden."):
        "{name}: [Kante:pl] {i} and {j} cross. A polygon must not intersect itself.",
    (
        "{name}: die Länge der verschmierten Stäbe muss grösser als null sein – leer gilt die der "
        "Linie."):
        (
            "{name}: the length of the smeared bars must be greater than zero – if empty, that of "
            "the line applies."),
    "{name}: die Teilung der verschmierten Stäbe muss grösser als null sein.":
        "{name}: the [Teilung:sg] of the smeared bars must be greater than zero.",
    "{name}: ein Polygon braucht mindestens drei Punkte.":
        "{name}: a polygon needs at least three points.",
    "{name}: nach allen Verlusten": "{name}: after all losses",
    "{name}: nach allen Verlusten, nach Vorgabe": "{name}: after all losses, by default",
    "{name}: nach dem Spannen": "{name}: after tensioning",
    "{name}: nach dem Spannen, nach Vorgabe": "{name}: after tensioning, by default",
    "{name}: {art} aus {stoff}, die Fläche eingegeben": "{name}: {art} of {stoff}, area entered",
    "{name}: {stuecke} aus {stoff}": "{name}: {stuecke} of {stoff}",
    "{nennt} gibt es nicht als {art} ({tabelle}) – eine Art wählen":
        "{nennt} does not exist as {art} ({tabelle}) – choose a type",
    "{nennt} gibt es nicht mit ⌀{durchmesser:g} mm ({tabelle}) – einen Durchmesser wählen":
        "{nennt} does not exist with ⌀{durchmesser:g} mm ({tabelle}) – choose a diameter",
    "{nummer}. Lage (oben, {richtung})": "Layer {nummer} (top, {richtung})",
    "{nummer}. Lage (unten, {richtung})": "Layer {nummer} (bottom, {richtung})",
    "{titel}: Beiwert der Parabel": "{titel}: parabola coefficient",
    (
        "{titel}: schlaff und ohne Verbund – das Glied trägt über die angesetzte Vorspannung "
        "hinaus nichts ({referenz})."):
        (
            "{titel}: unstressed and without [Verbund:sg] – the [Spannglied:sg] carries nothing "
            "beyond the [Vorspannung:sg] applied ({referenz})."),
    "Überdeckungen": "Covers",
    (
        "σ_p0 = {p0:.0f} N/mm² liegt über min(0.75·f_pk; 0.85·f_p0.1k) = {grenze:.0f} N/mm² "
        "({referenz})"):
        (
            "σ_p0 = {p0:.0f} N/mm² is above min(0.75·f_pk; 0.85·f_p0.1k) = {grenze:.0f} N/mm² "
            "({referenz})"),
    "σ_p∞ = {pinf:.0f} N/mm² liegt unter 0.45·f_pk = {grenze:.0f} N/mm² ({referenz})":
        "σ_p∞ = {pinf:.0f} N/mm² is below 0.45·f_pk = {grenze:.0f} N/mm² ({referenz})",
    (
        "Bei einem Spannglied ist ε die Dehnung des Betons an seiner Stelle: mit Verbund ist der "
        "Stahl um seine Vordehnung ε_p mehr gedehnt, ohne Verbund hängt seine Spannung nicht an ε."):
        (
            "For a [Spannglied:sg], ε is the [Dehnung:sg] of the [Beton:sg] at its location: with "
            "[Verbund:sg] the steel is strained more by its pre-[Dehnung:sg] ε_p, without "
            "[Verbund:sg] its [Spannung:sg] does not depend on ε."),
    "Bemessungswert der Streckgrenze für t > {DICK_AB:g} mm":
        "[Bemessungswert:Sg] of the [Fliessgrenze:sg] for t > {DICK_AB:g} mm",
    "Bemessungswert der Streckgrenze, {name}":
        "[Bemessungswert:Sg] of the [Fliessgrenze:sg], {name}",
    "Die Torsion konvergiert nicht in {hoechstens} Schritten.":
        "The [Torsion:sg] [Berechnung:sg] does not converge in {hoechstens} steps.",
    (
        "Die Zugkraft im Spannstahl zählt zum Widerstand des Querschnitts; die Lastfälle stehen "
        "darum ohne Vorspannung da. Mit Verbund dehnt sich ein Glied mit dem Beton an seiner "
        "Stelle und trägt dazu seine Vordehnung: bei der Dehnung null des Querschnitts schon σ_p∞."
        " Ohne Verbund wirkt die Kraft nach allen Verlusten, ohne Zuwachs. Schlaff angesetzt – "
        "wenn die Vorspannung schon als Einwirkung in den Lastfällen steht – trägt ein Glied nur, "
        "was über σ_p∞ hinausgeht."):
        (
            "The [Zugkraft:sg] in the [Spannstahl:sg] counts towards the [Widerstand:sg] of the "
            "[Querschnitt:sg]; the [Lastfall:pl] are therefore given without [Vorspannung:sg]. "
            "With [Verbund:sg], a [Spannglied:sg] elongates with the [Beton:sg] at its location "
            "and adds its pre-[Dehnung:sg]: at zero [Dehnung:sg] of the [Querschnitt:sg] it "
            "already carries σ_p∞. Without [Verbund:sg], the force after all losses acts, without "
            "increase. Taken as unstressed – when the [Vorspannung:sg] is already an "
            "[Einwirkung:sg] in the [Lastfall:pl] – a [Spannglied:sg] carries only what exceeds "
            "σ_p∞."),
    "Doppel-T": "I-[Balken:sg]",
    "Es gibt kein Polygon mit Material – nichts, was trägt.":
        "There is no polygon with [Material:sg] – nothing to carry anything.",
    (
        "Querschnitt, Vordehnung und Spannkraft eines Glieds – A_p aus n Drähten, Litzen oder "
        "Stäben oder eingegeben"):
        (
            "Area, pre-[Dehnung:sg] and [Vorspannung:sg] force of a [Spannglied:sg] – A_p from n "
            "wires, [Litze:pl] or bars, or entered"),
    "Spannungsfunktion von Prandtl; am Rand des Hohlraums k ist φ = φ_k":
        "Prandtl’s [Spannung:sg] function; on the [Rand:sg] of cavity k, φ = φ_k",
    "T-Balken": "T-[Balken:sg]",
    "Torsionsträgheitsmoment aus der Spannungsfunktion":
        "[Torsion:Sg] constant from the [Spannung:sg] function",
    "Torsionsträgheitsmoment, nach Richardson aus beiden Gittern":
        "[Torsion:Sg] constant, by Richardson extrapolation from both grids",
    "{name}: Spannkraft nach allen Verlusten": "{name}: [Vorspannung:sg] force after all losses",
    "{name}: Vordehnung, mit dem Modul der {art}":
        "{name}: pre-[Dehnung:sg], with the modulus of the {art}",
    (
        "Für ein beliebiges Polygon gibt es keine Formel für I_T. Gerechnet wird mit der "
        "Spannungsfunktion φ von Prandtl, auf einem Gitter: seine Linien laufen durch jede "
        "waagrechte und lotrechte Kante, je Zelle gibt es einen Wert, und eine schräge Kante wird "
        "zwischen zwei Zellmitten genau geschnitten. Am Rand eines Hohlraums ist φ fest, und "
        "hinaus fliesst so viel, wie der Hohlraum Fläche hat. Der Fehler fällt mit dem Quadrat der"
        " Zellgrösse; ein zweites Gitter, jede Zelle halbiert, hebt ihn heraus."):
        (
            "For an arbitrary polygon there is no formula for I_T. The [Berechnung:sg] uses "
            "Prandtl’s [Spannung:sg] function φ on a grid: its lines run through every horizontal "
            "and vertical [Kante:sg], each cell has one value, and an inclined [Kante:sg] is cut "
            "exactly between two cell centres. On the [Rand:sg] of a cavity φ is constant, and as "
            "much flows out as the cavity has area. The error falls with the square of the cell "
            "size; a second grid, with each cell halved, eliminates it."),
    (
        "Die Querkraft quer zu allen Schubwänden kann keine Wand aufnehmen. Eine Wand in dieser "
        "Richtung zeichnen."):
        (
            "No [Wand:sg] can resist the [Querkraft:sg] across all [Schubwand:pl]. Draw a "
            "[Wand:sg] in this direction."),
    (
        "Die Torsion braucht Schubwände, die eine Zelle umschliessen, oder mindestens drei Wände, "
        "die sich nicht in einem Punkt treffen."):
        (
            "[Torsion:Sg] needs [Schubwand:pl] that enclose a cell, or at least three [Wand:pl] "
            "that do not meet in one point."),
    "Es gibt keine Schubwand.": "There is no [Schubwand:sg].",
    "{name} ({herkunft})": "{name} ({herkunft})",
    "{name}.{teil}": "{name}.{teil}",
    "schlaff|spannglied": "unstressed",
    "{art}, Rand oben": "{art}, top [Rand:sg]",
    "{art}, Rand unten": "{art}, bottom [Rand:sg]",
    "{art}, Rand links": "{art}, left [Rand:sg]",
    "{art}, Rand rechts": "{art}, right [Rand:sg]",
    "{art}, äusserste Lage oben": "{art}, outermost layer at top",
    "{art}, äusserste Lage unten": "{art}, outermost layer at bottom",
    "{art}, äusserste Lage links": "{art}, outermost layer on the left",
    "{art}, äusserste Lage rechts": "{art}, outermost layer on the right",
    "gemischt": "mixed",
    "mit|verbund": "bonded",
    "ohne|verbund": "unbonded",
    "Auf der Linie lägen {n} Stäbe, höchstens {grenze} sind vorgesehen.":
        "There would be {n} [Stab:pl] on the line, at most {grenze} are provided for.",
    (
        "Die Druckdiagonale ist mit α = {alpha}° flacher als {ALPHA_MIN}°. Das gilt nur bei "
        "deutlichem Längsdruck ({REFERENZ_ALPHA_MIN})."):
        (
            "With α = {alpha}°, the [Druckdiagonale:sg] is flatter than {ALPHA_MIN}°. This is "
            "valid only under marked longitudinal compression ({REFERENZ_ALPHA_MIN})."),
}
