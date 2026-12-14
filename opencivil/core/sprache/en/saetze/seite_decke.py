# Die Sätze aus web/js/decke*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Anlegen unter «Lastfälle».": "Create under “[Lastfall:Pl]”.",
    "Aufteilung": "Distribution",
    "Bereich {lx} × {ly} m": "Region {lx} × {ly} m",
    "Bänder": "Bands",
    (
        "Bänder legt die Rechnung selbst: durch jede Stütze und an freien Rändern und Lochrändern "
        "– fein gestrichelt im Grundriss."):
        (
            "The [Berechnung:sg] places bands itself: through every [Stütze:sg] and along free "
            "[Rand:pl] and hole [Rand:pl] – finely dashed in the [Grundriss:sg]."),
    "Bänder {breite} m": "Bands {breite} m",
    "Den Verlauf längs eines Linienlagers zeigt das Bild «Lager» unter «Diagramme».":
        (
            "The distribution along a line [Auflager:sg] is shown by the plot “[Auflager:Pl]” "
            "under “[Diagramm:Pl]”."),
    (
        "Die Lager tragen die ganze Last ausser dem, was neben den Platten liegt oder auf einem "
        "Streifen, der nicht trägt."):
        (
            "The [Auflager:pl] carry the whole [Last:sg] except what lies outside the [Platte:pl] "
            "or on a strip that does not carry."),
    (
        "Die Lager tragen die ganze Last ausser dem, was neben den Platten liegt oder auf einem "
        "Teil, der sich frei bewegen könnte."):
        (
            "The [Auflager:pl] carry the whole [Last:sg] except what lies outside the [Platte:pl] "
            "or on a part that could move freely."),
    (
        "Die Platte rechnet linear elastisch und ungerissen, mit E_cm und ν_c ihres Betons. Eine "
        "Stütze hält sie als Punkt, ein Träger ist ein Balken in ihr."):
        (
            "The [Platte:sg] is computed linear elastic and uncracked, with E_cm and ν_c of its "
            "[Beton:sg]. [Stütze:A] holds it as a point, [Träger:a] is [Balken:a] within it."),
    "Die Zonen zählen nur in der Streifenmethode.":
        "The zones count only in the strip [Verfahren:sg].",
    "Dieser Anteil der Last geht in Richtung 1, der Rest in Richtung 2":
        "This share of the [Last:sg] goes in direction 1, the rest in direction 2",
    "Ergebnisse": "[Ergebnis:Pl]",
    "FEM · Netz {weite} m": "FEM · mesh {weite} m",
    "FEM: die Platte linear elastisch, D = E_cm · h³ / (12 · (1 − ν_c²))":
        "FEM: the [Platte:sg] linear elastic, D = E_cm · h³ / (12 · (1 − ν_c²))",
    "Farben": "Colours",
    "Feldstreifen": "[Feld:Sg] strips",
    "Gestrichelt die Stützenbereiche: über sie geben die Streifen ihre Last an die Stützen ab.":
        (
            "Dashed: the [Stütze:sg] regions, through which the strips transfer their [Last:sg] to"
            " the [Stütze:pl]."),
    "In einer Zone gilt ihr eigener Anteil – gezeichnet im Fenster mit «Zone».":
        "In a zone its own share applies – drawn in the window with “Zone”.",
    "Je Platte die Dichte des Stahlbetons mal g = 10 m/s² mal ihre Dicke":
        (
            "For each [Platte:sg], the density of the [Stahlbeton:sg] times g = 10 m/s² times its "
            "thickness"),
    "Lastaufteilung": "[Last:Sg] distribution",
    "Lasten und Lagerkräfte": "[Last:Pl] and [Auflagerkraft:pl]",
    "Meldungen zu den Fällen": "Messages on the cases",
    (
        "Moment und Querkraft eines Trägers über seine ganze Breite, in kNm und kN – sein Balken "
        "und die Platte über seine Breite b zusammen"):
        (
            "[Moment:Sg] and [Querkraft:sg] of [Träger:a] over its whole width, in kNm and kN – "
            "its [Balken:sg] and the [Platte:sg] over its width b together"),
    (
        "Moment und Querkraft eines Trägers über seine ganze Breite, in kNm und kN – wie er als "
        "Durchlaufträger gerechnet ist, auf seinen Lagern"):
        (
            "[Moment:Sg] and [Querkraft:sg] of [Träger:a] over its whole width, in kNm and kN – as"
            " computed as [Durchlaufträger:a] on its [Auflager:pl]"),
    "Netz": "Mesh",
    "Noch keine Platte.": "No [Platte:sg] yet.",
    "Q = {q} kN über {lx} × {ly} m": "Q = {q} kN over {lx} × {ly} m",
    "Richtungen automatisch": "Directions automatic",
    "Richtungen von Hand": "Directions by hand",
    "Richtungen {r1}°, {r2}° automatisch": "Directions {r1}°, {r2}° automatic",
    "Richtungen {r1}°, {r2}° von Hand": "Directions {r1}°, {r2}° by hand",
    "So breit sind die Bänder, die die Rechnung an offenen Rändern und über Stützen legt":
        (
            "This is the width of the bands the [Berechnung:sg] places along open [Rand:pl] and "
            "over [Stütze:pl]"),
    "So breit sind die Streifen höchstens – schmaler, wo eine Ecke oder ein Lager sie teilt":
        "The strips are at most this wide – narrower where [Ecke:a] or [Auflager:a] divides them",
    (
        "So weit liegen die Knoten des Netzes höchstens auseinander – feiner rechnet genauer und "
        "länger"):
        (
            "The maximum distance between the [Knoten:pl] of the mesh – finer computes more "
            "accurately and longer"),
    "Streifen": "Strips",
    "Streifenmethode · {breite} m": "Strip [Verfahren:sg] · {breite} m",
    (
        "Streifenmethode: jede Last in Streifen zweier Richtungen; die Streifen tragen ohne "
        "Drillmoment, schiefe Richtungen geben in x, y ein m_xy"):
        (
            "Strip [Verfahren:sg]: each [Last:sg] in strips of two directions; the strips carry "
            "without twisting [Moment:sg], skew directions give an m_xy in x, y"),
    "Stufe {stufe}": "Level {stufe}",
    "Träger {name}": "[Träger:Sg] {name}",
    "Wie die Decke gerechnet wird": "How the [Decke:sg] is computed",
    "Wie die Last ausserhalb der Zonen auf die zwei Richtungen geht":
        "How the [Last:sg] outside the zones is split between the two directions",
    "Wo": "Where",
    "Zeichnen im Fenster mit «Platte».": "Draw in the window with “[Platte:Sg]”.",
    "an einem Knoten, b_x × b_y; die Streifen geben ihre Last über den Stützenbereich ab":
        (
            "at [Knoten:a], b_x × b_y; the strips transfer their [Last:sg] through the [Stütze:sg]"
            " region"),
    "an einem Knoten: sie hält die Platte dort als Punkt":
        "at [Knoten:a]: it holds the [Platte:sg] there as a point",
    "automatisch": "automatic",
    "das Drillmoment je Meter": "the twisting [Moment:sg] per metre",
    "das Drillmoment je Meter: nur, wo ein Streifen schief zu x und y trägt":
        "the twisting [Moment:sg] per metre: only where a strip carries skew to x and y",
    (
        "der grösste und der kleinste Wert, mit Punkt an seiner Stelle; über einer Zelle der Wert "
        "in ihrer Mitte"):
        (
            "the largest and the smallest value, with a dot at its location; over a cell the value"
            " at its centre"),
    "die Durchbiegung in mm, positiv nach unten – nur in der FEM":
        "the [Durchbiegung:sg] in mm, positive downwards – only in the FEM",
    "die Momente je Meter in x und y, positiv mit Zug unten":
        "the [Moment:pl] per metre in x and y, positive with tension at the bottom",
    (
        "die Momente je Meter in x und y, positiv mit Zug unten – bei schiefen Streifen aus m_η "
        "umgerechnet"):
        (
            "the [Moment:pl] per metre in x and y, positive with tension at the bottom – for skew "
            "strips converted from m_η"),
    "die Platte mit finiten Elementen, wie sie sich elastisch verformt – auch die Durchbiegung":
        (
            "the [Platte:sg] with finite elements, as it deforms elastically – including the "
            "[Durchbiegung:sg]"),
    "die Querkräfte je Meter und die Hauptquerkraft v_0 = √(v_x² + v_y²)":
        "the [Querkraft:pl] per metre and the principal [Querkraft:sg] v_0 = √(v_x² + v_y²)",
    (
        "die erforderlichen Biegewiderstände je Meter nach der linearisierten Fliessbedingung, SIA"
        " 262:2025, 4.3.2.6, (34): unten m_x + |m_xy|, oben −m_x + |m_xy|, in y ebenso – null, wo "
        "keiner nötig ist"):
        (
            "the required [Biegewiderstand:pl] per metre according to the linearised yield "
            "condition, SIA 262:2025, 4.3.2.6, (34): bottom m_x + |m_xy|, top −m_x + |m_xy|, "
            "likewise in y – zero where none is needed"),
    (
        "die erforderlichen Biegewiderstände je Meter nach der linearisierten Fliessbedingung, SIA"
        " 262:2025, 4.3.2.6, (34): unten m_x + |m_xy|, oben −m_x + |m_xy|, in y ebenso – null, wo "
        "keiner nötig ist; ohne die Lastverteilelemente über Stützen und Einzellasten, die im "
        "Bericht stehen"):
        (
            "the required [Biegewiderstand:pl] per metre according to the linearised yield "
            "condition, SIA 262:2025, 4.3.2.6, (34): bottom m_x + |m_xy|, top −m_x + |m_xy|, "
            "likewise in y – zero where none is needed; without the [Last:sg] distribution "
            "elements over [Stütze:pl] and [Einzellast:pl], which are in the [Bericht:sg]"),
    "dort geht ihr Anteil der Last in Richtung 1, der Rest in Richtung 2":
        "there its share of the [Last:sg] goes in direction 1, the rest in direction 2",
    "ein Balken in der Platte: b × (h + h_T) ohne den Teil der Platte, ohne Drillsteifigkeit":
        (
            "[Balken:a] in the [Platte:sg]: b × (h + h_T) without the part of the [Platte:sg], "
            "without torsional [Steifigkeit:sg]"),
    (
        "ein Umriss mit Dicke und Beton – E_cm und Gewicht vom Beton, mit g = 10 m/s²; ihre "
        "Streifen tragen in Richtung 1 und 2, in Grad gegen x"):
        (
            "an outline with thickness and [Beton:sg] – E_cm and weight from the [Beton:sg], with "
            "g = 10 m/s²; its strips carry in directions 1 and 2, in degrees from x"),
    "ein Umriss mit Dicke und Beton – E_cm, ν_c und Gewicht vom Beton, mit g = 10 m/s²":
        (
            "an outline with thickness and [Beton:sg] – E_cm, ν_c and weight from the [Beton:sg], "
            "with g = 10 m/s²"),
    (
        "ein Unterzug oder ein Überzug, h_T über oder unter die Platte: die FEM rechnet ihn als "
        "Balken in der Platte. Sein M und V unter «Ergebnisse», aus Balken und Platte über seine "
        "Breite b"):
        (
            "a downstand or upstand [Balken:sg], h_T below or above the [Platte:sg]: the FEM "
            "computes it as [Balken:a] in the [Platte:sg]. Its M and V under “[Ergebnis:Pl]”, from"
            " [Balken:sg] and [Platte:sg] over its width b"),
    (
        "ein Unterzug oder ein Überzug: die Streifenmethode rechnet ihn als starken Streifen der "
        "Breite b in der Platte – er liegt auf Lagern, Stützen und Trägern höherer Stufe. Sein M "
        "und V unter «Ergebnisse»"):
        (
            "a downstand or upstand [Balken:sg]: the strip [Verfahren:sg] computes it as a strong "
            "strip of width b in the [Platte:sg] – it rests on [Auflager:pl], [Stütze:pl] and "
            "[Träger:pl] of a higher level. Its M and V under “[Ergebnis:Pl]”"),
    (
        "eine Linie, längs der ein Ergebnisbild die Schnittkraft wie an einem Balken zeigt – er "
        "rechnet nicht mit"):
        (
            "a line along which a [Ergebnis:sg] plot shows the [Schnittgrösse:sg] as on [Balken:a]"
            " – it does not enter the [Berechnung:sg]"),
    (
        "eine Wand oder ein Rand: vertikal gehalten, eingespannt oder beides – eingespannt allein "
        "wie eine Symmetrieachse"):
        (
            "[Wand:a] or [Rand:a]: vertically restrained, fixed or both – fixed alone like an "
            "[Achse:sg] of symmetry"),
    "fest": "fixed",
    "ganze Platte": "whole [Platte:sg]",
    "gehen beidem vor: dort gilt ihr Anteil – zu zeichnen im Fenster mit «Zone»":
        (
            "take precedence over both: their share applies there – to be drawn in the window with"
            " “Zone”"),
    "halten die Platte als Punkt: über ihnen wachsen die Momente mit feinerem Netz ohne Grenze":
        (
            "hold the [Platte:sg] as a point: above them the [Moment:pl] grow without limit as the"
            " mesh gets finer"),
    "hält nichts": "restrains nothing",
    (
        "höchstens so breit; geteilt wird zudem an jeder Ecke, jedem Rand eines Trägers und "
        "Stützenbereichs und jedem Ende eines Linienlagers"):
        (
            "at most this wide; in addition, they are divided at every [Ecke:sg], every [Rand:sg] "
            "of [Träger:a] or [Stütze:sg] region and every end of a line [Auflager:sg]"),
    (
        "in jeder Zelle ein Verlauf – längs eines Streifens glatt, quer springen die Werte an den "
        "Grenzen der Streifen, weil jeder seinen Teil der Last trägt"):
        (
            "a gradient in every cell – smooth along a strip, across it the values jump at the "
            "strip boundaries, because each carries its own part of the [Last:sg]"),
    (
        "je Linienlager der Verlauf seiner Kraft über die Länge; darunter je Lager die Summe, "
        "eingespannt auch sein Moment, negativ, wo es oben zieht"):
        (
            "for each line [Auflager:sg] the distribution of its force along its length; below, "
            "for each [Auflager:sg] the sum, if fixed also its [Moment:sg], negative where it "
            "pulls at the top"),
    (
        "je Stelle die Richtung, die Lager hat – trägt keine, fällt die Last dort aus; tragen "
        "beide, nahe einem Rand (ein Viertel der kürzeren Spannweite) zu ihm, in den Ecken je zur "
        "Hälfte, sonst mehr in die kürzere Spannweite – je ungleicher die Spannweiten, desto mehr;"
        " Folie 31, verallgemeinert nach Vorgabe"):
        (
            "at each point the direction that has [Auflager:pl] – if neither carries, the "
            "[Last:sg] drops out there; if both carry, near [Rand:a] (a quarter of the shorter "
            "[Spannweite:sg]) towards it, in the [Ecke:pl] half each, otherwise more into the "
            "shorter [Spannweite:sg] – the more unequal the [Spannweite:pl], the more; slide 31, "
            "generalised by default"),
    "jede Last in Streifen zweier Richtungen – ein Gleichgewicht für die Tragsicherheit":
        "each [Last:sg] in strips of two directions – [Gleichgewicht:a] for [Tragsicherheit:sg]",
    "kein Beton": "no [Beton:sg]",
    "kein Lastfall": "no [Lastfall:sg]",
    (
        "linear elastisch und ungerissen, mit E_cm und ν_c ihres Betons; Dreiecke nach Kirchhoff "
        "(DKT) – umgelagert wird nichts"):
        (
            "linear elastic and uncracked, with E_cm and ν_c of its [Beton:sg]; Kirchhoff "
            "triangles (DKT) – nothing is redistributed"),
    "längs Schnitt {name}": "along [Schnitt:sg] {name}",
    "neben den Platten": "outside the [Platte:pl]",
    "nicht getragen": "not carried",
    (
        "nur bei «automatisch»: die Rechnung legt sie selbst – durch jede Stütze, von Lager zu "
        "Lager, und an freien Rändern und Lochrändern, wo die Streifen quer dazu schon ein Lager "
        "haben. Ein Band liegt auf zwei Lagern oder mehr; ein eigener Träger oder eine Wand längs "
        "ersetzt es. Im Grundriss fein gestrichelt, nach Vorgabe"):
        (
            "only with “automatic”: the [Berechnung:sg] places them itself – through every "
            "[Stütze:sg], from [Auflager:sg] to [Auflager:sg], and along free [Rand:pl] and hole "
            "[Rand:pl] where the strips across them already have [Auflager:a]. A band rests on two"
            " [Auflager:pl] or more; a separate [Träger:sg] or [Wand:a] along it replaces it. "
            "Finely dashed in the [Grundriss:sg], by default"),
    (
        "so weit liegen die Knoten des Netzes höchstens auseinander – feiner rechnet genauer, aber"
        " länger; mehr als 3000 Knoten rechnet sie nicht"):
        (
            "the maximum distance between the [Knoten:pl] of the mesh – finer computes more "
            "accurately, but longer; it does not compute more than 3000 [Knoten:pl]"),
    "vertikal": "vertical",
    "vertikal, eingespannt": "vertical, fixed",
    "x nach rechts, y nach oben, in m; Dicken und Stützen in mm":
        "x to the right, y upwards, in m; thicknesses and [Stütze:pl] in mm",
    "x nach rechts, y nach oben, m": "x to the right, y upwards, m",
    "zählen nur in der Streifenmethode": "count only in the strip [Verfahren:sg]",
    "zählt nur in der Streifenmethode": "counts only in the strip [Verfahren:sg]",
    "{knoten} Knoten, {dreiecke} Dreiecke, höchstens {weite} m auseinander.":
        "{knoten} [Knoten:pl], {dreiecke} triangles, at most {weite} m apart.",
    (
        "Über die ganze Platte, längs eines Schnitts – zu zeichnen im Fenster mit «Schnitt» – oder"
        " in einem Träger: M und V über seine ganze Breite"):
        (
            "Over the whole [Platte:sg], along a [Schnitt:sg] – to be drawn in the window with "
            "“[Schnitt:Sg]” – or in [Träger:a]: M and V over its whole width"),
    (
        "über die ganze Platte, längs eines Schnitts oder in einem Träger – längs wie an einem "
        "Balken, positive Werte unten, die Stelle s ab seinem Anfang. Ein Schnitt zeigt die Lager,"
        " die er kreuzt, und die Träger und Bänder, durch die er läuft, als Fläche"):
        (
            "over the whole [Platte:sg], along a [Schnitt:sg] or in [Träger:a] – along it as on "
            "[Balken:a], positive values at the bottom, the position s from its start. A "
            "[Schnitt:sg] shows the [Auflager:pl] it crosses, and the [Träger:pl] and bands it "
            "runs through, as an area"),
    (
        "über jedem Dreieck des Netzes linear zwischen den Werten an seinen Ecken – an einem "
        "Knoten gemittelt über die Dreiecke um ihn, ausser über Lager, Träger und Linienlasten "
        "hinweg"):
        (
            "over each triangle of the mesh linear between the values at its [Ecke:pl] – at "
            "[Knoten:a] averaged over the triangles around it, except across [Auflager:pl], "
            "[Träger:pl] and [Linienlast:pl]"),
    "überall derselbe Anteil in Richtung 1": "the same share in direction 1 everywhere",
}
