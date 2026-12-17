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
    "Das Glied dehnt sich mit dem Beton an seiner Stelle ({REFERENZ_VORDEHNUNG}).":
        (
            "The [Spannglied:sg] elongates together with the [Beton:sg] at its location "
            "({REFERENZ_VORDEHNUNG})."),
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
    "Es wirkt die Kraft nach allen Verlusten, ohne Zuwachs ({REFERENZ_OHNE_VERBUND}).":
        "The force after all losses acts, without increase ({REFERENZ_OHNE_VERBUND}).",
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
    "SIA 265:2012, 3.1.2.2 – die Grenzstauchung nach Vorgabe":
        "SIA 265:2012, 3.1.2.2 – the limit compressive [Dehnung:sg] by default",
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
    "{art}, Rand {seite}": "{art}, [Rand:sg] {seite}",
    "{art}, äusserste Lage {seite}": "{art}, outermost layer {seite}",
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
}
