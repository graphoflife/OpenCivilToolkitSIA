# Die Sätze aus web/js/qa*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Nulllinie": "[Nulllinie:Sg]",
    "Überdeckung beachten": "Respect cover",
    (
        "Die Bewehrung so verschieben, dass sie mit ihrem Radius gerade ganz in der Überdeckung "
        "liegt"):
        "Move the [Bewehrung:sg] so that, radius included, it just respects the cover",
    "Fläche bilden": "Create area",
    (
        "Die geschlossenen Hilfslinien werden eine {entsteht} – wie die Vorgabe des Werkzeugs "
        "Polygon"):
        "The closed auxiliary lines become {entsteht} – like the default of the Polygon tool",
    "Die Zeichnung wird noch geprüft – gleich noch einmal.":
        "The [Zeichnung:sg] is still being checked – try again shortly.",
    "Die Bewehrung liegt schon in der Überdeckung.":
        "The [Bewehrung:sg] already respects the cover.",
    "Für diese Bewehrung gilt keine Überdeckung, oder das Polygon ist dafür zu klein.":
        "No cover applies to this [Bewehrung:sg], or the polygon is too small for it.",
    "Das System, dessen Stellen Lastfälle dieser Analyse sind – leer: keines":
        "The system whose positions are [Lastfall:pl] of this analysis – empty: none",
    "Kein System gewählt – die Analyse rechnet nur ihre eigenen Lastfälle.":
        "No system selected – the analysis only computes its own [Lastfall:pl].",
    "Noch kein Balkensystem im Projekt.": "No [Balkensystem:sg] in the [Projekt:sg] yet.",
    "kein System": "no system",
    "wird gerechnet": "computing",
    "{n} {n:Stelle|Stellen}": "{n} {n:position|positions}",
    "keine Stelle": "no position",
    "Aus dem Balken­system": "From the [Balkensystem:sg]",
    "Lastfälle aus dem Balkensystem": "[Lastfall:Pl] from the [Balkensystem:sg]",
    "N, V in kN · M, T in kNm": "N, V in kN · M, T in kNm",
    (
        "alle mit dieser Analyse als Querschnitt – auch einer, der später dazukommt – oder "
        "gewählte, mit welchem Querschnitt auch immer"):
        (
            "all with this analysis as [Querschnitt:sg] – including one added later – or selected "
            "ones, with whatever [Querschnitt:sg]"),
    "Stellen": "Positions",
    (
        "je Kombination über die Stäbe zusammen; was überall null ist, gibt keine, und eine "
        "Stelle, die mehreres zugleich ist, steht einmal da"):
        (
            "per combination, over all [Stab:pl] together; whatever is zero everywhere gives none,"
            " and a position that is several at once appears once"),
    (
        "wo eine Schnittgrösse springt, sagt der Name die Seite: links zum Anfang des Stabs hin, "
        "rechts zu seinem Ende; gilt der Extremwert auf beiden Seiten, zählen beide"):
        (
            "where [Schnittgrösse:a] jumps, the name states the side: left towards the start of "
            "the [Stab:sg], right towards its end; if the extreme value holds on both sides, both "
            "count"),
    (
        "der Querschnitt vom Anfang des Stabs her gesehen, unten auf der gestrichelten Faser: M_z "
        "und V_y kehren sich um"):
        (
            "the [Querschnitt:sg] seen from the start of the [Stab:sg], with the dashed fibre at "
            "the bottom: M_z and V_y change sign"),
    "nur die Kombinationen des Systems, nicht seine einzelnen Lastfälle":
        "only the combinations of the system, not its individual [Lastfall:pl]",
    "{name} – eben": "{name} – planar",
    "{name} – räumlich": "{name} – spatial",
    "Welche Stäbe des Systems ihre Stellen geben":
        "Which [Stab:pl] of the system provide their positions",
    "Das System hat noch keinen Stab.": "The system has no [Stab:sg] yet.",
    "Stab {kennung}": "[Stab:Sg] {kennung}",
    "Die Stellen stehen da, sobald die Analyse rechnet.":
        "The positions appear as soon as the analysis computes.",
    "Wird gerechnet …": "Computing …",
    "Gerechnet: {staebe}.": "Computed: {staebe}.",
    "Hinterschnittenes Blech: t = {dicke} mm, e = {e} mm, A = {a} mm² über die Breite b":
        "Re-entrant [Blech:sg]: t = {dicke} mm, e = {e} mm, A = {a} mm² over the width b",
    "Offenes Blech: t = {dicke} mm, e = {e} mm, A = {a} mm² über die Breite b":
        "Open [Blech:sg]: t = {dicke} mm, e = {e} mm, A = {a} mm² over the width b",
    "Ecke": "[Ecke:Sg]",
    "{name}: {stahl}, verschmiert": "{name}: {stahl}, smeared",
    "Stäbe {stahl}": "Bars {stahl}",
    "verschmiert {stahl}": "smeared {stahl}",
    "Spannglieder {stahl}": "[Spannglied:Pl] {stahl}",
    "S: y = {y} mm, z = {z} mm · Masse in mm": "S: y = {y} mm, z = {z} mm · dimensions in mm",
    "Bruchzustand {name}": "[Bruch:Sg] state {name}",
    "ε = {eps} ‰ (Zug)": "ε = {eps} ‰ (tension)",
    "ε = {eps} ‰ (Druck)": "ε = {eps} ‰ (compression)",
    "ε = {eps} ‰ – die Dehnung des Betons an seiner Stelle":
        "ε = {eps} ‰ – the [Dehnung:sg] of the [Beton:sg] at its position",
    "Druckzone, x = {x} mm": "[Druckzone:Sg], x = {x} mm",
    "Stab gezogen": "Bar in tension",
    "Stab gedrückt": "Bar in compression",
    "Schubfluss {name}": "[Schubfluss:Sg] {name}",
    "Pfeile: Schubfluss q in kN/m, in seiner Richtung":
        "Arrows: [Schubfluss:sg] q in kN/m, in its direction",
    "Geneigte Spannglieder: V_p = {v} kN – die Wände tragen V_z − V_p":
        "Inclined [Spannglied:pl]: V_p = {v} kN – the [Wand:pl] carry V_z − V_p",
    "Grösse auf der senkrechten Achse": "Quantity on the vertical [Achse:sg]",
    "Grösse auf der waagrechten Achse": "Quantity on the horizontal [Achse:sg]",
    "Einachsig: M_y über N, die Nulllinie bleibt waagrecht; M_z zählt nicht.":
        "Uniaxial: M_y against N, the [Nulllinie:sg] stays horizontal; M_z does not count.",
    "x-Achse": "x [Achse:sg]",
    "y-Achse": "y [Achse:sg]",
    "bei {zeichen} =": "at {zeichen} =",
    "Fester Wert von {zeichen} in {einheit}; die Fläche wird dort geschnitten":
        "Fixed value of {zeichen} in {einheit}; the surface is cut there",
    "Bei {schnitt} gibt es keinen Bruchzustand": "At {schnitt} there is no [Bruch:sg] state",
    "Kein Bruchzustand": "No [Bruch:sg] state",
    "Die Ebene trifft die Fläche der Widerstände nicht.":
        "The plane does not intersect the surface of the [Widerstand:pl].",
    "Interaktionsdiagramm {y} über {x}": "Interaction [Diagramm:sg] {y} against {x}",
    "liegt nicht in dieser Ebene ({groesse} = {wert})":
        "does not lie in this plane ({groesse} = {wert})",
    "Klick: Schnitt durch diesen Lastfall ({groesse} = {wert})":
        "Click: [Schnitt:sg] through this [Lastfall:sg] ({groesse} = {wert})",
    "Bruchzustände, Nulllinie waagrecht": "[Bruch:Sg] states, [Nulllinie:sg] horizontal",
    "Bruchzustände bei {schnitt}": "[Bruch:Sg] states at {schnitt}",
    "blass: anderes {groesse} – Klick legt den Schnitt durch ihn":
        "faded: different {groesse} – a click places the [Schnitt:sg] through it",
    "– – –  Weg zum Widerstand des Nachweises":
        "– – –  Path to the [Widerstand:sg] of the [Nachweis:sg]",
    "Kein Interaktionsdiagramm.": "No interaction [Diagramm:sg].",
    "Der Schnitt für die neuen Achsen wird gerechnet …":
        "The [Schnitt:sg] for the new [Achse:pl] is being computed …",
    "Interaktionsdiagramm": "Interaction [Diagramm:sg]",
    "Lastfall wählen": "Select [Lastfall:sg]",
    "Diagramme werden gerechnet …": "[Diagramm:Pl] are being computed …",
    "(mit Längszugkraft)": "(with longitudinal [Zugkraft:sg])",
    "wird nachgeführt …": "updating …",
    "Bruchzustand": "[Bruch:Sg] state",
    "Kein Bruchzustand.": "No [Bruch:sg] state.",
    (
        "Überdeckung c: das Polygon erscheint so weit nach innen gerückt – eine Aussparung nach "
        "aussen –, mit Ecken zum Fangen. 0: nicht. Rechnet nicht mit."):
        (
            "Cover c: the polygon appears offset inwards by this amount – [Aussparung:a] outwards "
            "–, with [Ecke:pl] to snap to. 0: not shown. Has no effect on the [Ergebnis:pl]."),
    "Flächen": "Areas",
    "Die Überdeckung ist zu gross: vom Polygon bleibt nichts übrig.":
        "The cover is too large: nothing remains of the polygon.",
    "Fläche {material}": "Area {material}",
    "Punktbewehrung": "Point [Bewehrung:sg]",
    "Stab ⌀{d}": "Bar ⌀{d}",
    "{n} ⌀{d} @ {teilung} (gewählt {gewaehlt})": "{n} ⌀{d} @ {teilung} (selected {gewaehlt})",
    "Eine Stahlfläche, über die Linie verschmiert": "A steel area, smeared over the line",
    "n Stäbe, gleich verteilt": "n bars, evenly distributed",
    "Stäbe im Abstand s – gerundet auf einen, der aufgeht":
        "Bars at spacing s – rounded to one that fits evenly",
    (
        "Die gewählten unterscheiden sich in der Art – erst eine wählen, dann gelten ihre Felder "
        "für alle."):
        "The selected ones differ in type – choose one type first, then its fields apply to all.",
    "Wie die Stäbe auf der Linie verteilt sind": "How the bars are distributed along the line",
    "Wie die Stahlfläche angegeben ist": "How the steel area is specified",
    "Stahlfläche der ganzen Linie": "Steel area of the whole line",
    "Gewünschte Teilung": "Desired [Teilung:sg]",
    "Abstand der Stäbe": "Spacing of the bars",
    "Länge, über die die Stäbe liegen – leer: die der Linie":
        "Length over which the bars lie – empty: that of the line",
    "Die verschmierte Stahlfläche L/s · π⌀²/4 – vom Kern gerechnet":
        "The smeared steel area L/s · π⌀²/4 – computed by the [Kern:sg]",
    "Starteisen": "Start bar",
    "Ein Stab genau am Anfang der Linie – aus: der Anfang bleibt frei":
        "A bar exactly at the start of the line – off: the start stays free",
    "Endeisen": "End bar",
    "Ein Stab genau am Ende der Linie – aus: das Ende bleibt frei":
        "A bar exactly at the end of the line – off: the end stays free",
    "Linienbewehrung": "Line [Bewehrung:sg]",
    "Dicke der Schubwand": "Thickness of the [Schubwand:sg]",
    "Bügel ⌀": "[Bügel:Sg] ⌀",
    "Bügeldurchmesser; 0: ohne Bügel": "[Bügel:Sg] diameter; 0: without [Bügel:pl]",
    "Bügelteilung in Längsrichtung": "[Bügel:Sg] spacing in the longitudinal direction",
    "Schnitte|buegel": "Legs",
    "Wie viele Bügelschenkel die Wand kreuzen": "How many [Bügel:sg] legs cross the [Wand:sg]",
    (
        "Das Holz rechnet linear, mit den Bemessungswerten der Norm und dem η_w der Feuchteklasse "
        "– ein stossartiger Fall dazu mit η_t."):
        (
            "The [Holz:sg] is calculated linearly, with the [Bemessungswert:pl] of the [Norm:sg] "
            "and the η_w of the [Feuchteklasse:sg] – an impact case additionally with η_t."),
    "Dauer der Einwirkung – stossartig hebt die Bemessungswerte des Holzes":
        (
            "Duration of the [Einwirkung:sg] – impact raises the [Bemessungswert:pl] of the "
            "[Holz:sg]"),
    "einachsig": "uniaxial",
    "Nur um y: die Nulllinie bleibt waagrecht; M_z und V_y zählen nicht":
        "About y only: the [Nulllinie:sg] stays horizontal; M_z and V_y do not count",
    "zweiachsig": "biaxial",
    "N, M_y und M_z gleichzeitig: die Nulllinie liegt schief":
        "N, M_y and M_z simultaneously: the [Nulllinie:sg] is inclined",
    "Nur um y gebogen oder um beide Achsen": "Bent about y only or about both [Achse:pl]",
    "Längsschub nach SIA 264": "[Längsschub:Sg] according to SIA 264",
    "Längs­schub": "[Längsschub:Sg]",
    "aus dem Datenblatt des Blechs, aus Versuchen ermittelt – k darf negativ sein":
        "from the data sheet of the [Blech:sg], determined by tests – k may be negative",
    (
        "gleichmässige Last: ein Viertel der Spannweite; zwei Einzellasten: ihr Abstand a vom "
        "Auflager"):
        (
            "uniform [Last:sg]: a quarter of the [Spannweite:sg]; two [Einzellast:pl]: their "
            "distance a from the [Auflager:sg]"),
    "Feld|balken": "[Feld:Sg]",
    "durchlaufend gilt das Endfeld als Einfeld mit 0.9 L, ein Innenfeld mit 0.8 L (5.4.3.5)":
        (
            "if continuous, an end [Feld:sg] counts as a simply supported [Feld:sg] with 0.9 L, an"
            " inner [Feld:sg] with 0.8 L (5.4.3.5)"),
    "bis 26 muss die Durchbiegung nicht gerechnet werden (5.4.4.3)":
        "up to 26, the [Durchbiegung:sg] need not be calculated (5.4.4.3)",
    "Beiwert m der m-k-Methode, aus dem Datenblatt des Blechs (28)":
        "Coefficient m of the m-k [Verfahren:sg], from the data sheet of the [Blech:sg] (28)",
    "Beiwert k der m-k-Methode, aus dem Datenblatt des Blechs (28) – er darf negativ sein":
        (
            "Coefficient k of the m-k [Verfahren:sg], from the data sheet of the [Blech:sg] (28) –"
            " it may be negative"),
    "Spannweite des Felds – für die Schublänge und die Schlankheit L/d_p":
        "[Spannweite:Sg] – for the [Schub:sg] [Spannweite:sg] and the [Schlankheit:sg] L/d_p",
    "Abstand der beiden Einzellasten vom nächsten Auflager, höchstens L/2 – die Schublänge":
        (
            "Distance of the two [Einzellast:pl] from the nearest [Auflager:sg], at most L/2 – the"
            " [Schub:sg] [Spannweite:sg]"),
    "Wo das Feld der Decke liegt – danach die Spannweite für den Längsschub":
        (
            "Where the [Feld:sg] of the [Decke:sg] lies – this sets the [Spannweite:sg] for "
            "[Längsschub:sg]"),
    "Wie die Last auf dem Feld steht – danach die Schublänge":
        "How the [Last:sg] is placed on the [Feld:sg] – this sets the [Schub:sg] [Spannweite:sg]",
    "{fehlt} – bis dahin wird der Längsschub nicht nachgewiesen.":
        "{fehlt} – until then, [Längsschub:sg] is not verified.",
    "Stahlprofil": "Steel [Profil:sg]",
    "Gespiegelt an der senkrechten Achse durch die Mitte – beim U der Rücken rechts":
        (
            "Mirrored about the vertical [Achse:sg] through the centre – for a U, the back on the "
            "right"),
    "Um die Mitte gedreht, gegen den Uhrzeigersinn": "Rotated about the centre, anticlockwise",
    "Gespiegelt": "Mirrored",
    (
        "Die gewählten sind verschiedene Profile – eine Reihe wählen, dann gilt für alle ihr "
        "kleinstes, beim Vollstahl seine Vorgabe."):
        (
            "The selected ones are different [Profil:pl] – choose a series, then its smallest "
            "applies to all, for solid steel its default."),
    "Der Pfeil zeigt links der Zeichenrichtung":
        "The arrow points to the left of the direction it was drawn in",
    "Der Pfeil zeigt rechts der Zeichenrichtung":
        "The arrow points to the right of the direction it was drawn in",
    "Pfeil": "Arrow",
    "Wohin der Pfeil zeigt: auf den Teil, den der Schnitt abtrennt":
        "Where the arrow points: to the part that the [Schnitt:sg] cuts off",
    "b_i = {breite} mm · A′ = {flaeche} mm² abgetrennt":
        "b_i = {breite} mm · A′ = {flaeche} mm² cut off",
    (
        "Eine Strecke quer durch den Querschnitt. Der Pfeil zeigt auf den Teil, den sie abtrennt –"
        " zuerst links der Zeichenrichtung; gewählt dreht ihn der Schalter um. Gerechnet wird mit "
        "ihm der Schubfluss, in der Kachel «Schubfluss»."):
        (
            "A line segment across the [Querschnitt:sg]. The arrow points to the part it cuts off "
            "– at first to the left of the direction it was drawn in; once selected, the switch "
            "reverses it. It is used to calculate the [Schubfluss:sg], in the tile "
            "“[Schubfluss:Sg]”."),
    (
        "Schnitt: eine Strecke quer durch den Querschnitt – der Pfeil zeigt auf den Teil, durch "
        "dessen Rand der Schubfluss geht"):
        (
            "[Schnitt:Sg]: a line segment across the [Querschnitt:sg] – the arrow points to the "
            "part through whose [Rand:sg] the [Schubfluss:sg] passes"),
    "die Länge, auf der der Schnitt Material von Material trennt":
        "the length along which the [Schnitt:sg] separates [Material:sg] from [Material:sg]",
    "kein Schnitt": "no [Schnitt:sg]",
    "Normalkraft – Zug positiv": "[Normalkraft:Sg] – tension positive",
    "Moment um y – positiv zieht es unten":
        "[Moment:Sg] about y – positive causes tension at the bottom",
    "{titel}, in {einheit}": "{titel}, in {einheit}",
    "Bezeichnung des Lastfalls": "Designation of the [Lastfall:sg]",
    "Lastfall entfernen": "Remove [Lastfall:sg]",
    (
        "Je Schnitt der Zeichnung und je Lastfall: der Schubfluss v, die Kraft je Meter, die durch"
        " den Schnitt in den abgetrennten Teil geht, und τ = v/b_i über seine Länge im Material. "
        "Nur die Einwirkung, ohne Widerstand. Die Ergebnisse stehen in der Zusammenfassung."):
        (
            "For each [Schnitt:sg] of the [Zeichnung:sg] and each [Lastfall:sg]: the "
            "[Schubfluss:sg] v, the force per metre passing through the [Schnitt:sg] into the part"
            " cut off, and τ = v/b_i over its length in the [Material:sg]. Only the "
            "[Einwirkung:sg], without [Widerstand:sg]. The [Ergebnis:pl] are in the summary."),
    "Noch kein Lastfall.": "No [Lastfall:sg] yet.",
    "Schubfluss in den Schnitten": "[Schubfluss:Sg] in the [Schnitt:pl]",
    "N und V_z in kN · M_y in kNm · einachsig um y":
        "N and V_z in kN · M_y in kNm · uniaxial about y",
    "eine Strecke quer durch den Querschnitt; der Pfeil zeigt auf den Teil, den sie abtrennt":
        "a line segment across the [Querschnitt:sg]; the arrow points to the part it cuts off",
    (
        "wächst M über Δx = 10 mm um V·Δx, wächst die Kraft F′ im abgetrennten Teil um ΔF′ – sie "
        "kommt durch den Schnitt"):
        (
            "if M grows by V·Δx over Δx = 10 mm, the force F′ in the part cut off grows by ΔF′ – "
            "it comes through the [Schnitt:sg]"),
    (
        "aus zwei Dehnungsebenen des ganzen Querschnitts, gerissen, mit der Rechenwahl des Falls; "
        "elastisch ist v = V·S′/I"):
        (
            "from two [Dehnung:sg] planes of the whole [Querschnitt:sg], cracked, with the "
            "[Berechnung:sg] option of the case; elastically v = V·S′/I"),
    "Erst einen Spannstahl wählen – dann seine Drähte, Litzen oder Stäbe.":
        "First select a [Spannstahl:sg] – then its wires, [Litze:pl] or bars.",
    "Die gewählten haben verschiedene Spannstähle – erst einen wählen, dann ihr Erzeugnis.":
        (
            "The selected ones have different [Spannstahl:pl] – first select one, then their "
            "product."),
    "{bezeichnung}: ⌀{d} mm, {a} mm² je {art}": "{bezeichnung}: ⌀{d} mm, {a} mm² per {art}",
    "{art}: Durchmesser in mm nach Tabelle 7": "{art}: diameter in mm according to Table 7",
    "Die gewählten unterscheiden sich im Erzeugnis – was man wählt, gilt für alle.":
        "The selected ones differ in product – whatever you select applies to all.",
    "Woher die Fläche des Glieds kommt": "Where the area of the [Spannglied:sg] comes from",
    "Wie das Glied im Widerstand zählt": "How the [Spannglied:sg] counts in the [Widerstand:sg]",
    "Ob das Glied mit dem Beton verbunden ist":
        "Whether the [Spannglied:sg] is bonded to the [Beton:sg]",
    (
        "Die gewählten unterscheiden sich in der Menge – erst eine wählen, dann gelten ihre Felder"
        " für alle."):
        "The selected ones differ in quantity – first select one, then its fields apply to all.",
    "Wie viele Drähte, Litzen oder Stäbe das Glied hat":
        "How many wires, [Litze:pl] or bars the [Spannglied:sg] has",
    "Die gewählten haben verschiedene Spannstähle – erst einen wählen, dann ihre Art.":
        "The selected ones have different [Spannstahl:pl] – first select one, then their type.",
    "Die Fläche des ganzen Glieds": "The area of the whole [Spannglied:sg]",
    "Draht, Litze oder Stab: daran hängt E_p": "Wire, [Litze:sg] or bar: E_p depends on it",
    "β_p = {neigung}° · lotrecht P∞·sin β_p = {v} kN":
        "β_p = {neigung}° · vertical P∞·sin β_p = {v} kN",
    "Spannglied {glied}": "[Spannglied:Sg] {glied}",
    "Spannstahl: ein Spannglied je Klick – Drähte, Litzen oder Stäbe":
        "[Spannstahl:Sg]: one [Spannglied:sg] per click – wires, [Litze:pl] or bars",
    "Gerechnet mit den Rechenwerten der Tragsicherheit.":
        "Calculated with the [Bemessungswert:pl] for [Tragsicherheit:sg].",
    "Ohne Fall kein Nachweis.": "No case, no [Nachweis:sg].",
    "Knickspannungskurve um {achse}": "Buckling curve about {achse}",
    "Knickspannungskurve um {achse} nach Figur 7: aus dem Profil oder gewählt":
        "Buckling curve about {achse} according to Figure 7: from the [Profil:sg] or selected",
    "Kurve {kurve}: {grund}": "Curve {kurve}: {grund}",
    "Ohne einzelnes Profil gibt Figur 7 keine Kurve.":
        "Without a single [Profil:sg], Figure 7 gives no curve.",
    (
        "Kriechzahl φ(t,t_0) des Betons für die Verbundstütze – null rechnet ohne Kriechen (SIA "
        "264, (19))"):
        (
            "[Kriechzahl:Sg] φ(t,t_0) of the [Beton:sg] for the [Verbundstütze:sg] – zero "
            "calculates without [Kriechen:sg] (SIA 264, (19))"),
    (
        "ψ: das kleinere Endmoment durch das grössere. ψ = 1: konstantes Moment, die Vorgabe; ψ = "
        "0: dreieckig; ψ = −1: gegenläufig"):
        (
            "ψ: the smaller end [Moment:sg] divided by the larger. ψ = 1: constant [Moment:sg], "
            "the default; ψ = 0: triangular; ψ = −1: opposite"),
    (
        "ψ ist das Verhältnis der Endmomente: das kleinere durch das grössere, mit Vorzeichen – "
        "von −1 bis 1. Die Vorgabe ψ = 1, ein konstantes Moment, ist der ungünstigste Fall; mit "
        "Querlast oder verschieblich gilt ebenfalls 1 ({referenz})."):
        (
            "ψ is the ratio of the end [Moment:pl]: the smaller divided by the larger, with sign –"
            " from −1 to 1. The default ψ = 1, a constant [Moment:sg], is the most unfavourable "
            "case; with a [Querlast:sg] or sway, 1 also applies ({referenz})."),
    "Bezeichnung des Falls": "Designation of the case",
    "Fall entfernen": "Remove case",
    "SIA 263, 5.1.9.1 und Anhang B.6": "SIA 263, 5.1.9.1 and Annex B.6",
    "SIA 264, (24), mit ω nach SIA 263, 5.1.9.1":
        "SIA 264, (24), with ω according to SIA 263, 5.1.9.1",
    "Knicken und Kippen nach SIA 263": "[Knicken:Sg] and [Kippen:sg] according to SIA 263",
    "N negativ: Druck · eine Länge null heisst gehalten":
        "N negative: compression · a length of zero means restrained",
    "Knickkurve fehlt": "Buckling curve missing",
    "Knicken und Kippen nach SIA 265": "[Knicken:Sg] and [Kippen:sg] according to SIA 265",
    "Verbundstütze nach SIA 264": "[Verbundstütze:Sg] according to SIA 264",
    "N negativ: Druck · eine Knicklänge null heisst gehalten":
        "N negative: compression · a [Knicklänge:sg] of zero means restrained",
    "im Fall aus c/t wie in der Tragsicherheit, bei N_Ed und den Momenten 1. Ordnung":
        "in the case from c/t as in [Tragsicherheit:sg], at N_Ed and the first-order [Moment:pl]",
    "je Achse χ_K aus der Schlankheit und der Kurve: N_K,Rd = χ_K · f_y · A / γ_M1 (7)":
        (
            "per [Achse:sg] χ_K from the [Schlankheit:sg] and the curve: N_K,Rd = χ_K · f_y · A / "
            "γ_M1 (7)"),
    (
        "um die starke Achse, wo ein Moment um sie wirkt: M_cr nach Anhang B, η aus ψ; M_D,Rd = "
        "χ_D · W · f_y / γ_M1 (9)"):
        (
            "about the strong [Achse:sg], where a [Moment:sg] acts about it: M_cr according to "
            "Annex B, η from ψ; M_D,Rd = χ_D · W · f_y / γ_M1 (9)"),
    (
        "Klassen 1 bis 3 nach (50), ein I-Walzprofil auch nach (51) – es gilt die günstigere; "
        "Klasse 4 nach (62) und (63)"):
        (
            "classes 1 to 3 according to (50), a rolled I-[Profil:sg] also according to (51) – the"
            " more favourable applies; class 4 according to (62) and (63)"),
    "gehalten: um diese Achse knickt der Stab nicht, oder er kippt nicht":
        (
            "restrained: the [Stab:sg] does not buckle about this [Achse:sg], or it does not "
            "buckle laterally"),
    (
        "Verhältnis der Endmomente, −1 bis 1, im Bild über den Fällen: konstantes Moment 1; mit "
        "Querlast oder verschieblich ebenfalls 1. Die Vorgabe 1 ist der ungünstigste Wert"):
        (
            "Ratio of the end [Moment:pl], −1 to 1, in the figure above the cases: constant "
            "[Moment:sg] 1; with a [Querlast:sg] or sway also 1. The default 1 is the most "
            "unfavourable value"),
    "N_Ed bleibt, die Momente wachsen, bis die Gleichung aufgeht":
        "N_Ed stays, the [Moment:pl] grow until the equation is satisfied",
    "je Achse k_c aus λ_rel = λ/π · √(f_c,0,k / E_0,05), (30) und (31)":
        "per [Achse:sg] k_c from λ_rel = λ/π · √(f_c,0,k / E_0,05), (30) and (31)",
    "nur ein Rechteck, wo ein Moment um die starke Achse wirkt: k_m aus σ_m,crit (39) bis (41)":
        (
            "only a rectangle, where a [Moment:sg] acts about the strong [Achse:sg]: k_m from "
            "σ_m,crit (39) to (41)"),
    "je Achse für sich: (29) mit Druck allein, (37) mit Druck und Biegung, (38) ohne Druck":
        (
            "each [Achse:sg] separately: (29) with compression alone, (37) with compression and "
            "[Biegung:sg], (38) without compression"),
    (
        "ein I-Profil ganz einbetoniert oder kammerbetoniert, oder ein Rohr mit Beton gefüllt "
        "(Tabelle 7) – doppelsymmetrisch, 0.2 ≤ h/b ≤ 5 und 0.2 ≤ δ ≤ 0.9"):
        (
            "an I-[Profil:sg] fully encased or partially encased, or a [Rohr:sg] filled with "
            "[Beton:sg] (Table 7) – doubly symmetric, 0.2 ≤ h/b ≤ 5 and 0.2 ≤ δ ≤ 0.9"),
    (
        "die Achse ohne Moment: N_Ed ≤ χ_K · N_pl,Rd (15), λ̄ aus (EI)_eff mit 0.6 · E_c,eff (17),"
        " höchstens 2"):
        (
            "the [Achse:sg] without [Moment:sg]: N_Ed ≤ χ_K · N_pl,Rd (15), λ̄ from (EI)_eff with "
            "0.6 · E_c,eff (17), at most 2"),
    (
        "die Achse mit Moment: M_Ed,II = k · M_Ed + k_0 · N_Ed · e_0, k nach (24), e_0 nach "
        "Tabelle 7 – gegen 0.9 · μ_d · M_pl,Rd (25), mit S420 und S460 0.8"):
        (
            "the [Achse:sg] with [Moment:sg]: M_Ed,II = k · M_Ed + k_0 · N_Ed · e_0, k according "
            "to (24), e_0 according to Table 7 – against 0.9 · μ_d · M_pl,Rd (25), with S420 and "
            "S460 0.8"),
    "beide Achsen linear zusammen (5.3.5): Σ M_Ed,II / (μ_d · M_pl,Rd) ≤ 0.9":
        "both [Achse:pl] combined linearly (5.3.5): Σ M_Ed,II / (μ_d · M_pl,Rd) ≤ 0.9",
    "Länge der Stütze zwischen ihren seitlich unverschieblich gehaltenen Enden – für k und e_0":
        "Length of the [Stütze:sg] between its laterally restrained ends – for k and e_0",
    "Kriechzahl des Betons: E_c,eff = E_cm / (1 + N_G,Ed/N_Ed · φ) (19)":
        "[Kriechzahl:Sg] of the [Beton:sg]: E_c,eff = E_cm / (1 + N_G,Ed/N_Ed · φ) (19)",
    "gehalten: um diese Achse knickt die Stütze nicht, und ihr Moment wächst nicht":
        (
            "restrained: the [Stütze:sg] does not buckle about this [Achse:sg], and its "
            "[Moment:sg] does not grow"),
    (
        "Als Verbundstütze rechnet ein einziges I-Profil oder Rohr der Profiltabelle: ganz "
        "einbetoniert, kammerbetoniert oder mit Beton gefüllt (Tabelle 7). Ihre Enden sind "
        "seitlich unverschieblich gehalten. Gerechnet wird mit den Rechenwerten der "
        "Tragsicherheit, der Beton im gefüllten Rohr mit 1.0 · f_cd."):
        (
            "A single I-[Profil:sg] or [Rohr:sg] from the [Profil:sg] table is calculated as a "
            "[Verbundstütze:sg]: fully encased, partially encased or filled with [Beton:sg] (Table"
            " 7). Its ends are laterally restrained. The [Berechnung:sg] uses the "
            "[Bemessungswert:pl] for [Tragsicherheit:sg], the [Beton:sg] in the filled [Rohr:sg] "
            "with 1.0 · f_cd."),
    "Bruttoquerschnitt, vom Kern gerechnet": "Gross [Querschnitt:sg], calculated by the [Kern:sg]",
    "nimmt Fläche weg": "removes area",
    "Stahlprofile": "Steel [Profil:pl]",
    "Blechverbunddecken": "[Blechverbunddecke:Pl]",
    "b_w {dicke} · ⌀{d} @ {s} · {schnitte}-schnittig": "b_w {dicke} · ⌀{d} @ {s} · {schnitte} legs",
    "Hilfslinien": "Auxiliary lines",
    "Blech­verbund­decke": "[Blechverbunddecke:Sg]",
    "Blechverbunddecke: Beton auf einem Profilblech, die Masse aus dem Datenblatt":
        (
            "[Blechverbunddecke:Sg]: [Beton:sg] on profiled steel sheeting, the dimensions from "
            "the data sheet"),
    "Die Ecke links unten – die Unterkante der Rippen – kommt an den Punkt":
        "The bottom left [Ecke:sg] – the underside of the [Rippe:pl] – goes to the point",
    (
        "Vorlage: ein Querschnitt zum Anfangen, etwa Rechteck, T-Balken oder Kreis – mit Bewehrung"
        " je Lage"):
        (
            "[Vorlage:Sg]: a [Querschnitt:sg] to start with, such as rectangle, T-[Balken:sg] or "
            "circle – with [Bewehrung:sg] per layer"),
    "Die Ecke unten links kommt an den Punkt": "The bottom left [Ecke:sg] goes to the point",
    "{was}: Einsetzpunkt": "{was}: insertion point",
    "{hinweis} · Enter ohne Zahlen: Ursprung": "{hinweis} · Enter without numbers: origin",
    "Woraus die Flächen der Vorlage sind – so auch die nächste gezeichnete":
        "What the areas of the [Vorlage:sg] are made of – likewise the next one drawn",
    "Bewehrung und Schubwände liegen nur im Beton – die Vorlage kommt ohne.":
        (
            "[Bewehrung:Sg] and [Schubwand:pl] lie only in [Beton:sg] – the [Vorlage:sg] comes "
            "without them."),
    "Bewehrung liegt nur im Beton – die Vorlage kommt ohne.":
        "[Bewehrung:Sg] lies only in [Beton:sg] – the [Vorlage:sg] comes without it.",
    "Woraus das Profil ist": "What the [Profil:sg] is made of",
    "Stahlprofil: ein Walzprofil der Tabelle aus Baustahl, gedreht und gespiegelt":
        (
            "Steel [Profil:sg]: a rolled [Profil:sg] from the table, made of [Baustahl:sg], "
            "rotated and mirrored"),
    "Die Mitte des Profils kommt an den Punkt": "The centre of the [Profil:sg] goes to the point",
    "Querschnitt zeichnen": "Draw [Querschnitt:sg]",
    (
        "Querschnitt zeichnen: Ecke um Ecke eine Fläche aus Beton, Baustahl oder Holz – ohne "
        "Material eine Aussparung"):
        (
            "Draw [Querschnitt:sg]: [Ecke:sg] by [Ecke:sg] an area of [Beton:sg], [Baustahl:sg] or"
            " [Holz:sg] – without [Material:sg] [Aussparung:a]"),
    "Bewehrung: eine Linie mit Stäben oder einzelne Stäbe":
        "[Bewehrung:Sg]: a line of bars or single bars",
    "Schubwand: eine Wand mit Bügeln, für Querkraft und Torsion":
        "[Schubwand:Sg]: a [Wand:sg] with [Bügel:pl], for [Querkraft:sg] and [Torsion:sg]",
    "Hilfspunkt: ein Knoten ohne Element, zum Fangen":
        "Auxiliary point: a [Knoten:sg] without element, for snapping",
    "Ein Knoten ohne Element: daran fängt der Zeiger.":
        "[Knoten:A] without an element: the pointer snaps to it.",
    "Hilfslinie: rechnet nicht mit – geschlossen wird sie zur Fläche":
        "Auxiliary line: not part of the [Berechnung:sg] – closed, it becomes an area",
    "Rechnet nicht mit. Gewählt und geschlossen, werden Hilfslinien zu einer Fläche.":
        "Not part of the [Berechnung:sg]. Selected and closed, auxiliary lines become an area.",
    "Der Kern liest die Zeichnung …": "The [Kern:sg] is reading the [Zeichnung:sg] …",
    "Linienbewehrung: Stäbe auf einer Linie, nach Anzahl, Teilung oder verschmiert":
        "Line [Bewehrung:sg]: bars along a line, by number, [Teilung:sg] or smeared",
    "Punktbewehrung: ein Stab je Klick": "Point [Bewehrung:sg]: one bar per click",
    "Wie die Bewehrung gezeichnet wird": "How the [Bewehrung:sg] is drawn",
    "{name}: V_Ed = {V_Ed} kN, V_Rd = {V_Rd} kN, α_eff = {grad} (α = {alpha}°)":
        "{name}: V_Ed = {V_Ed} kN, V_Rd = {V_Rd} kN, α_eff = {grad} (α = {alpha}°)",
    "{name}: ⌀{d} {stahl}": "{name}: ⌀{d} {stahl}",
    "Das sind die äussersten Werte. Gerechnet sind alle {n} Stellen.":
        "These are the extreme values. All {n} positions are computed.",
    (
        "Je Kombination des Systems die massgebenden Stellen der Stäbe: grösstes und kleinstes "
        "M_y, M_z und N, grösstes |V_z|, |V_y| und |T|, je mit den übrigen Schnittgrössen dort. "
        "Jede ist ein Lastfall der Nachweise, für die ihre Kombination gilt, neben den eigenen; "
        "gezeigt wird der massgebende."):
        (
            "For each combination of the system, the governing positions of the [Stab:pl]: largest"
            " and smallest M_y, M_z and N, largest |V_z|, |V_y| and |T|, each with the other "
            "[Schnittgrösse:pl] there. Each one is [Lastfall:a] of the [Nachweis:pl] its "
            "combination applies to, alongside the analysis’s own; the governing one is shown."),
    (
        "häufige Stellen gehen in das Fliessen, quasi-ständige in die Stahlspannung aus der "
        "Rissbreite; seltene zählen am Querschnitt nicht. Hat das System eine Art nicht, bleibt "
        "der Anteil der Tragsicherheit"):
        (
            "frequent positions go into the yielding check, quasi-permanent ones into the steel "
            "[Spannung:sg] from the [Rissbreite:sg]; characteristic ones do not count for the "
            "[Querschnitt:sg]. If the system lacks a type, the share of [Tragsicherheit:sg] "
            "remains"),
    "ihre Stellen sind Lastfälle jedes Nachweises der Tragsicherheit":
        "their positions are [Lastfall:pl] of every [Nachweis:sg] for [Tragsicherheit:sg]",
    "{n} weitere {n:Stelle|Stellen} aus dem Balkensystem gerechnet":
        "{n} more {n:position|positions} from the [Balkensystem:sg] computed",
}
