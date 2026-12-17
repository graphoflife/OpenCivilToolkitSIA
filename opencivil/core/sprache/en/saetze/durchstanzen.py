# Die Sätze aus opencivil/durchstanzen/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abmessung der Stütze": "Dimension of the [Stütze:sg]",
    "Abmessung der Stütze in x": "Dimension of the [Stütze:sg] in x",
    "Abmessung der Stütze in y": "Dimension of the [Stütze:sg] in y",
    "Abmessung in x": "Dimension in x",
    "Abmessung in y": "Dimension in y",
    "Abstand der Verankerung der Durchstanzbewehrung von der Druckseite, {plattenart.druckseite}":
        (
            "Distance of the [Verankerung:sg] of the [Durchstanzbewehrung:sg] from the compression"
            " side, {plattenart.druckseite}"),
    "Abstand vom linken Plattenrand": "Distance from the left [Plattenrand:sg]",
    "Abstand vom linken Rand": "Distance from the left [Rand:sg]",
    "Abstand vom unteren Plattenrand": "Distance from the lower [Plattenrand:sg]",
    "Abstand vom unteren Rand": "Distance from the lower [Rand:sg]",
    "Abstand zum Momentennullpunkt in x": "Distance to the point of zero [Moment:sg] in x",
    "Abstand zum Momentennullpunkt in y": "Distance to the point of zero [Moment:sg] in y",
    "Abstand zum Momentennullpunkt in {k}": "Distance to the point of zero [Moment:sg] in {k}",
    "Abstand zum Momentennullpunkt in {k}: am Plattenrand mindestens 2/3 · b_sr":
        (
            "Distance to the point of zero [Moment:sg] in {k}: at the [Plattenrand:sg] at least "
            "2/3 · b_sr"),
    (
        "An {f.lage.mehrzahl} rechnet das Werkzeug Plattenbereiche noch nicht: "
        "{aufgezaehlt_b_titel_for_b} gehen nicht ein."):
        (
            "For {f.lage.mehrzahl}, the tool does not yet calculate [Platte:sg] zones: "
            "{aufgezaehlt_b_titel_for_b} are not included."),
    "Angaben zur Durchstanzstelle": "Data for the [Durchstanzen:sg] location",
    "Ankerköpfe": "Stud heads",
    "Ankern": "studs",
    (
        "Auch kein ZEUS-Stahlpilz reicht, der in diese Platte passt. Eine grössere Stütze, eine "
        "dickere Platte oder ein besserer Beton."):
        (
            "No ZEUS [Stahlpilz:sg] that fits into this [Platte:sg] is sufficient either. A larger"
            " [Stütze:sg], a thicker [Platte:sg] or a better [Beton:sg]."),
    "Auflagerkraft": "[Auflagerkraft:Sg]",
    (
        "Bei d = {d:.0f} mm lässt Tabelle 21 weniger zu, als das Produkt vorsieht: {zu_viel} (SIA "
        "262:2025, 5.5.3.8, 5.5.3.12). Ob das Gutachten des Herstellers das deckt (4.3.6.5.6), ist"
        " zu prüfen."):
        (
            "At d = {d:.0f} mm, Table 21 allows less than the product provides: {zu_viel} (SIA "
            "262:2025, 5.5.3.8, 5.5.3.12). Whether the manufacturer’s expert opinion covers this "
            "(4.3.6.5.6) must be checked."),
    "Beitrag der Durchstanzbewehrung": "Contribution of the [Durchstanzbewehrung:sg]",
    "Beitrag der Durchstanzbewehrung, um 30 % gemindert":
        "Contribution of the [Durchstanzbewehrung:sg], reduced by 30 %",
    "Beiwert": "Coefficient",
    "Bemessungswert der Auflagerkraft": "[Bemessungswert:Sg] of the [Auflagerkraft:sg]",
    "Bemessungswert, abgezogen innerhalb des Nachweisschnitts":
        "[Bemessungswert:Sg], deducted within the [Nachweisschnitt:sg]",
    "Bereich {self.name}": "Zone {self.name}",
    "Betondruckdiagonale": "[Beton:Sg] [Druckdiagonale:sg]",
    "Bewehrung in {k} je Meter": "[Bewehrung:Sg] in {k} per metre",
    "Biegebewehrung": "[Biegebewehrung:Sg]",
    "Bodenplatte": "Base [Platte:sg]",
    "Bodenpressung": "Soil pressure",
    "Bügelschenkel": "[Bügel:Sg] legs",
    "Die Stufe liegt auf der Seite der Stütze, wie ein Stützenkopf":
        "The step lies on the side of the [Stütze:sg], like a [Stütze:sg] head",
    "Die Stufe liegt gegenüber der Stütze, wie eine Vertiefung":
        "The step lies opposite the [Stütze:sg], like a depression",
    (
        "Die erste Betondruckdiagonale an der gestützten Fläche bricht vor der Bewehrung: mehr "
        "Durchstanzbewehrung hilft nicht."):
        (
            "The first [Beton:sg] [Druckdiagonale:sg] at the supported area fails before the "
            "[Bewehrung:sg]: more [Durchstanzbewehrung:sg] does not help."),
    "Doppelkreuz": "Double cross",
    "Druckzonenhöhe in {k}, je Meter": "[Druckzonenhöhe:Sg] in {k}, per metre",
    "Durchmesser der Stütze": "Diameter of the [Stütze:sg]",
    "Durchstanzbewehrung": "[Durchstanzbewehrung:Sg]",
    "Durchstanzen – {stelle.name}": "[Durchstanzen:Sg] – {stelle.name}",
    "Durchstanzstelle": "[Durchstanzen:Sg] location",
    "Durchstanzwiderstand": "[Durchstanzwiderstand:Sg]",
    "Durchstanzwiderstand am Schnitt {NAME}": "[Durchstanzwiderstand:Sg] at [Schnitt:sg] {NAME}",
    "Durchstanzwiderstand am Schnittpunkt": "[Durchstanzwiderstand:Sg] at the intersection",
    "Durchstanzwiderstand im äusseren Nachweisschnitt":
        "[Durchstanzwiderstand:Sg] in the outer [Nachweisschnitt:sg]",
    "Durchstanzwiderstand ohne Durchstanzbewehrung":
        "[Durchstanzwiderstand:Sg] without [Durchstanzbewehrung:sg]",
    "Durchstanzwiderstand {wo}": "[Durchstanzwiderstand:Sg] {wo}",
    "Eckstütze": "[Ecke:Sg] [Stütze:sg]",
    "Eigengewicht und Nutzlast": "[Eigengewicht:Sg] and [Nutzlast:sg]",
    "Erfüllungsgrad Durchstanzen ohne Durchstanzbewehrung":
        "[Erfüllungsgrad:Sg], [Durchstanzen:sg] without [Durchstanzbewehrung:sg]",
    "Erfüllungsgrad Verformungsvermögen": "[Erfüllungsgrad:Sg], [Verformungsvermögen:sg]",
    "Erfüllungsgrad ausserhalb der Durchstanzbewehrung oder des Stahlpilzes":
        "[Erfüllungsgrad:Sg] outside the [Durchstanzbewehrung:sg] or the [Stahlpilz:sg]",
    "Erfüllungsgrad der Durchstanzbewehrung": "[Erfüllungsgrad:Sg] of the [Durchstanzbewehrung:sg]",
    "Erfüllungsgrad erste Betondruckdiagonale":
        "[Erfüllungsgrad:Sg], first [Beton:sg] [Druckdiagonale:sg]",
    "Erfüllungsgrad {was} {wo}": "[Erfüllungsgrad:Sg] {was} {wo}",
    "Exzentrizität der Auflagerkraft": "[Ausmitte:Sg] of the [Auflagerkraft:sg]",
    "Exzentrizität der Auflagerkraft in x": "[Ausmitte:Sg] of the [Auflagerkraft:sg] in x",
    "Exzentrizität der Auflagerkraft in y": "[Ausmitte:Sg] of the [Auflagerkraft:sg] in y",
    "Figur 24a": "Figure 24a",
    "Figur 24c": "Figure 24c",
    "Flächenlast im Nachweisschnitt: {plattenart.last}":
        "[Flächenlast:Sg] within the [Nachweisschnitt:sg]: {plattenart.last}",
    "Für {f.lage.mehrzahl} schlägt das Werkzeug noch keine Durchstanzbewehrung vor.":
        "For {f.lage.mehrzahl}, the tool does not yet propose any [Durchstanzbewehrung:sg].",
    (
        "Für {s.flaeche.lage.mehrzahl} nennt 4.3.6.4.7 keine Momente im Stützstreifen: gerechnet "
        "wie in {stufe.beschriftung}, mit m_sd/m_Rd = 1."):
        (
            "For {s.flaeche.lage.mehrzahl}, 4.3.6.4.7 gives no [Moment:pl] in the "
            "[Stützstreifen:sg]: calculated as in {stufe.beschriftung}, with m_sd/m_Rd = 1."),
    "Gegenseite": "Opposite side",
    "Gestützte Fläche": "Supported area",
    "Grösstkorn": "[Grösstkorn:Sg]",
    "Innenstütze": "Interior [Stütze:sg]",
    "Köpfe": "Heads",
    "Leiste": "Rail",
    "Leisten": "Rails",
    (
        "Mit Plattenbereichen sucht das Werkzeug noch keinen Stahlpilz. Eine grössere Stütze, ein "
        "dickerer Bereich um sie oder ein besserer Beton."):
        (
            "With [Platte:sg] regions, the tool does not yet look for [Stahlpilz:a]. A larger "
            "[Stütze:sg], a thicker region around it or a better [Beton:sg]."),
    "Mittleres Moment im Stützstreifen, x": "Mean [Moment:sg] in the [Stützstreifen:sg], x",
    "Mittleres Moment im Stützstreifen, y": "Mean [Moment:sg] in the [Stützstreifen:sg], y",
    "Moment im Stützstreifen in x": "[Moment:Sg] in the [Stützstreifen:sg] in x",
    "Moment im Stützstreifen in y": "[Moment:Sg] in the [Stützstreifen:sg] in y",
    "Momentennullpunkt in x": "Point of zero [Moment:sg] in x",
    "Momentennullpunkt in y": "Point of zero [Moment:sg] in y",
    "Nachweisschnitt": "[Nachweisschnitt:Sg]",
    "Näherung nach 4.3.6.2.5": "[Näherung:Sg] according to 4.3.6.2.5",
    "Näherungsstufe {self.value}": "[Näherung:Sg] level {self.value}",
    (
        "Ohne Durchstanzbewehrung, die Bedingung (67) erfüllt, braucht es eine Sicherung gegen "
        "Totaleinsturz nach 4.3.6.7 (4.3.6.1.3)."):
        (
            "Without [Durchstanzbewehrung:sg] satisfying condition (67), protection against total "
            "collapse according to 4.3.6.7 is required (4.3.6.1.3)."),
    "Ovalstütze": "Oval [Stütze:sg]",
    "Plattenrotation": "[Platte:Sg] [Verdrehung:sg]",
    "Randstütze": "[Rand:Sg] [Stütze:sg]",
    "Rechteckstütze": "Rectangular [Stütze:sg]",
    "Reihen {s_1:.0f} mm statt höchstens {grenze:.0f} mm auseinander":
        "Rows {s_1:.0f} mm apart instead of at most {grenze:.0f} mm",
    "Rundstütze": "Circular [Stütze:sg]",
    "Schnitt {NAME}": "[Schnitt:Sg] {NAME}",
    "Schnitt {NAME}, soweit er in der Platte liegt":
        "[Schnitt:Sg] {NAME}, as far as it lies within the [Platte:sg]",
    "Schnitt {weg.NAME}": "[Schnitt:Sg] {weg.NAME}",
    "Spannweite in x": "[Spannweite:Sg] in x",
    "Spannweite in y": "[Spannweite:Sg] in y",
    "Stababstand in x": "[Teilung:Sg] in x",
    "Stababstand in y": "[Teilung:Sg] in y",
    "Stabdurchmesser in x": "[Stabdurchmesser:Sg] in x",
    "Stabdurchmesser in y": "[Stabdurchmesser:Sg] in y",
    "Stahlpilz": "[Stahlpilz:Sg]",
    (
        "Stahlpilze sind im Katalog nur für Innenstützen. Eine grössere Stütze, eine dickere "
        "Platte oder ein besserer Beton."):
        (
            "The catalogue has [Stahlpilz:pl] only for interior [Stütze:pl]. A larger [Stütze:sg],"
            " a thicker [Platte:sg] or a better [Beton:sg]."),
    "V_d = {V_d} kN > V_Rd,c = {V_Rd} kN an der Stufe.":
        "V_d = {V_d} kN > V_Rd,c = {V_Rd} kN at the step.",
    "V_d = {V_d} kN ≤ V_Rd,c = {V_Rd} kN an der Stufe.":
        "V_d = {V_d} kN ≤ V_Rd,c = {V_Rd} kN at the step.",
    (
        "V_d = {v_formatiert} kN {if_v_erfuellt_else} V_Rd,c = {v_rd_c_formatiert} kN am Schnitt "
        "{weg.NAME}."):
        (
            "V_d = {v_formatiert} kN {if_v_erfuellt_else} V_Rd,c = {v_rd_c_formatiert} kN at "
            "[Schnitt:sg] {weg.NAME}."),
    "Verformungsvermögen": "[Verformungsvermögen:Sg]",
    "Wand {{t}} mm": "[Wand:Sg] {{t}} mm",
    "Wandecke": "[Wand:Sg] [Ecke:sg]",
    "Widerstand der ersten Betondruckdiagonale":
        "[Widerstand:Sg] of the first [Beton:sg] [Druckdiagonale:sg]",
    "am Schnitt {weg.NAME}": "at [Schnitt:sg] {weg.NAME}",
    "aus der Exzentrizität, Gleichung (57)": "from the [Ausmitte:sg], equation (57)",
    "ausserhalb der Durchstanzbewehrung": "outside the [Durchstanzbewehrung:sg]",
    "c, c_v, q_d und die Biegebewehrung gelten jetzt für die {self.beschriftung} – prüfen.":
        "c, c_v, q_d and the [Biegebewehrung:sg] now apply to {self.beschriftung} – check.",
    (
        "c_v = {c_v:.0f} mm > {grenze}: die Verankerung der {system.ELEMENT} liegt auf der "
        "Druckseite zu tief, (68) und (70) tragen 30 % weniger (SIA 262:2025, 5.5.3.11). Die "
        "{system.VERANKERUNG} höher setzen, wenn die Überdeckung es zulässt."):
        (
            "c_v = {c_v:.0f} mm > {grenze}: the [Verankerung:sg] of the {system.ELEMENT} lies too "
            "deep on the compression side, (68) and (70) give 30 % less (SIA 262:2025, 5.5.3.11). "
            "Place the {system.VERANKERUNG} higher if the [Betonüberdeckung:sg] allows it."),
    "der Durchstanzbewehrung": "of the [Durchstanzbewehrung:sg]",
    "der Platte": "of the [Platte:sg]",
    "die Platte": "the [Platte:sg]",
    (
        "die grösste Querkraft im Nachweisschnitt ohne Durchstanzbewehrung, mit ψ aus derselben "
        "Stützenkraft"):
        (
            "the largest [Querkraft:sg] in the [Nachweisschnitt:sg] without "
            "[Durchstanzbewehrung:sg], with ψ from the same [Stütze:sg] force"),
    (
        "die grösste Querkraft im Nachweisschnitt ohne Durchstanzbewehrung; ψ hängt in "
        "{self.stufe.beschriftung} nicht von der Stützenkraft ab"):
        (
            "the largest [Querkraft:sg] in the [Nachweisschnitt:sg] without "
            "[Durchstanzbewehrung:sg]; in {self.stufe.beschriftung}, ψ does not depend on the "
            "[Stütze:sg] force"),
    "erste Betondruckdiagonale": "first [Beton:sg] [Druckdiagonale:sg]",
    (
        "gemessen ab ihrer Oberfläche (SIA 262:2025, Figur 26); über d_v/6 tragen die "
        "{regeln.ELEMENT} 30 % weniger (5.5.3.11)"):
        (
            "measured from its surface (SIA 262:2025, Figure 26); above d_v/6 the {regeln.ELEMENT}"
            " carry 30 % less (5.5.3.11)"),
    (
        "m_sd > m_Rd in {k}: die Biegebewehrung im Stützstreifen genügt nicht – der Biegenachweis "
        "gehört dazu."):
        (
            "m_sd > m_Rd in {k}: the [Biegebewehrung:sg] in the [Stützstreifen:sg] is not "
            "sufficient – the [Nachweis:sg] for [Biegung:sg] is required as well."),
    "mit Durchstanzbewehrung": "with [Durchstanzbewehrung:sg]",
    "ohne Durchstanzbewehrung": "without [Durchstanzbewehrung:sg]",
    "um den Stahlpilz": "around the [Stahlpilz:sg]",
    "zur Stütze hin": "towards the [Stütze:sg]",
    (
        "{bereiche} {n:liegt|liegen} mehr als {weite:g}·d neben der Stütze und den Bereichen um "
        "sie: so weit draussen wird kein Schnitt ohne Durchstanzbewehrung massgebend, in diese "
        "Schnitte {n:geht er|gehen sie} nicht ein – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{bereiche} {n:lies|lie} more than {weite:g}·d from the [Stütze:sg] and the regions "
            "around it: that far out, no [Schnitt:sg] without [Durchstanzbewehrung:sg] governs, so"
            " {n:it is|they are} not included in these [Schnitt:pl] – by default, not looked up."),
    (
        "{bereiche} {n:liegt|liegen} mehr als {weite:g}·d neben der Stütze: so weit draussen wird "
        "kein Schnitt ohne Durchstanzbewehrung massgebend, in diese Schnitte {n:geht er|gehen sie}"
        " nicht ein – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{bereiche} {n:lies|lie} more than {weite:g}·d from the [Stütze:sg]: that far out, no "
            "[Schnitt:sg] without [Durchstanzbewehrung:sg] governs, so {n:it is|they are} not "
            "included in these [Schnitt:pl] – by default, not looked up."),
    (
        "{innen} ist auf der Gegenseite dicker, reicht aber nicht d_v über die Stütze hinaus: der "
        "Riss um sie endete jenseits der Stufe, wo die Zugbewehrung höher liegt. An der Stütze "
        "gilt darum d der Platte – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{innen} is thicker on the opposite side but does not extend d_v beyond the "
            "[Stütze:sg]: the [Riss:sg] around it would end beyond the step, where the "
            "[Zugbewehrung:sg] lies higher. At the [Stütze:sg], d of the [Platte:sg] therefore "
            "applies – by default, not looked up."),
    (
        "{innen} ist auf der Gegenseite dicker, reicht aber nicht d_v über die Stütze hinaus: der "
        "Riss um sie endete jenseits der Stufe, wo die Zugbewehrung höher liegt. An der Stütze "
        "gilt darum d im {wirksam} – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{innen} is thicker on the opposite side but does not extend d_v beyond the "
            "[Stütze:sg]: the [Riss:sg] around it would end beyond the step, where the "
            "[Zugbewehrung:sg] lies higher. At the [Stütze:sg], d in {wirksam} therefore applies –"
            " by default, not looked up."),
    "{n} × HDB ⌀{phi:.0f} mit {anzahl} Ankern": "{n} × HDB ⌀{phi:.0f} with {anzahl} studs",
    "{s.plattenart.last} innerhalb des Nachweisschnitts":
        "{s.plattenart.last} within the [Nachweisschnitt:sg]",
    "{self.stelle.plattenart.last} innerhalb des Nachweisschnitts":
        "{self.stelle.plattenart.last} within the [Nachweisschnitt:sg]",
    (
        "{stelle.flaeche.lage.beschriftung}, {stelle.plattenart.beschriftung}, Beton "
        "{stelle.beton.name}"):
        (
            "{stelle.flaeche.lage.beschriftung}, {stelle.plattenart.beschriftung}, [Beton:sg] "
            "{stelle.beton.name}"),
    "{wo} schlägt das Werkzeug noch keine Durchstanzbewehrung vor.":
        "{wo}, the tool does not yet propose any [Durchstanzbewehrung:sg].",
    (
        "{wo} zählen die {system.LEISTEN} an der Stütze nicht, und eigene schlägt das Werkzeug "
        "dort noch nicht vor."):
        (
            "{wo}, the {system.LEISTEN} at the [Stütze:sg] do not count, and the tool does not yet"
            " propose its own there."),
    "Überdeckung der Zugbewehrung {plattenart.zugseite}":
        "[Betonüberdeckung:Sg] of the [Zugbewehrung:sg] {plattenart.zugseite}",
    "Überdeckung {plattenart.zugseite}": "[Betonüberdeckung:Sg] {plattenart.zugseite}",
    "äusseren": "outer",
    (
        "ψ = {psi_formatiert} ≤ {ROTATION_MINDEST:.3f}: das Verformungsvermögen ist ohne "
        "Durchstanzbewehrung nach Gleichung (67) nicht nachgewiesen – sonst sind die "
        "aufgezwungenen Verformungen nach 4.1.2 zu berücksichtigen (4.3.6.1.2)."):
        (
            "ψ = {psi_formatiert} ≤ {ROTATION_MINDEST:.3f}: without [Durchstanzbewehrung:sg], the "
            "[Verformungsvermögen:sg] is not verified according to equation (67) – otherwise the "
            "imposed [Verformung:pl] must be taken into account according to 4.1.2 (4.3.6.1.2)."),
    "⌀{phi:.0f} statt höchstens ⌀{grenze:.0f}": "⌀{phi:.0f} instead of at most ⌀{grenze:.0f}",
    "Anker|durchstanzen": "studs",
    "durch verschiedene Dicken": "through different thicknesses",
    "Breite des Stützstreifens in {k}": "Width of the [Stützstreifen:sg] in {k}",
    "Durchstanzbewehrung an der Stufe von {b.titel}":
        "[Durchstanzbewehrung:Sg] at the step of {b.titel}",
    (
        "In {self.stufe.beschriftung} hängt ψ nicht von der Stützenkraft ab, V_Rd,c gilt für jede."
        " Hier steht, bis zu welcher Stützenkraft V_d es ohne Durchstanzbewehrung geht: V_d − ΔV ="
        " V_Rd,c."):
        (
            "For {self.stufe.beschriftung}, ψ does not depend on the [Stütze:sg] force, V_Rd,c "
            "applies to any. Shown here is the [Stütze:sg] force V_d up to which no "
            "[Durchstanzbewehrung:sg] is needed: V_d − ΔV = V_Rd,c."),
    "Querkraft an der Stufe von {b.titel}": "[Querkraft:Sg] at the step of {b.titel}",
    "Querkraft im Schnitt {weg.NAME}": "[Querkraft:Sg] in [Schnitt:sg] {weg.NAME}",
    (
        "Um den Pilz reicht der Beton allein nicht: dazu kommen {n.stelle.system.regeln.LEISTEN}, "
        "bündig an den Pilz, mit den Nachweisen der Durchstanzbewehrung (4.3.6.5.1)."):
        (
            "Around the [Stahlpilz:sg] the [Beton:sg] alone is not sufficient: "
            "{n.stelle.system.regeln.LEISTEN} are added, flush with the [Stahlpilz:sg], with the "
            "[Nachweis:pl] of the [Durchstanzbewehrung:sg] (4.3.6.5.1)."),
    (
        "{b.titel} ist auf der Gegenseite dicker (Figur 24c), reicht aber nicht d_v über die "
        "Stütze hinaus: innerhalb seiner Stufe ist kein Platz für einen eigenen Schnitt. Der "
        "Schnitt um die Stütze rechnet schon mit d {jenseits}."):
        (
            "{b.titel} is thicker on the opposite side (Figure 24c) but does not extend d_v beyond"
            " the [Stütze:sg]: within its step there is no room for a separate [Schnitt:sg]. The "
            "[Schnitt:sg] around the [Stütze:sg] already uses d {jenseits}."),
    (
        "{b.titel} ist zur Stütze hin dicker, wie ein Stützenkopf (Figur 24a): ausserhalb seiner "
        "Stufe beginnt ein Riss auf der Druckseite {jenseits}. Der Schnitt liegt 0.5·d_v "
        "ausserhalb des Bereichs, um seine konvexe Hülle, mit d_v der dünneren Platte; es gilt der"
        " schwächere Schnitt (4.3.6.2.7)."):
        (
            "{b.titel} is thicker towards the [Stütze:sg], like a [Stütze:sg] head (Figure 24a): "
            "outside its step a [Riss:sg] starts on the compression side {jenseits}. The "
            "[Schnitt:sg] lies 0.5·d_v outside the zone, around its convex hull, with d_v of the "
            "thinner [Platte:sg]; the weaker [Schnitt:sg] governs (4.3.6.2.7)."),
    (
        "{f.lage.beschriftung} einer {s.plattenart.beschriftung}. Die Querkraft fliesst im Bereich"
        " der gestützten Fläche auf einen Kegel zu; ohne Durchstanzbewehrung trägt ihn der Beton "
        "allein. Wie viel, hängt davon ab, wie stark sich die Platte über der Stütze verdreht: je "
        "grösser die Rotation ψ, desto breiter der kritische Schubriss und desto kleiner k_r."):
        (
            "{f.lage.beschriftung} of a {s.plattenart.beschriftung}. The [Querkraft:sg] flows "
            "towards a cone in the region of the supported area; without [Durchstanzbewehrung:sg] "
            "the [Beton:sg] alone carries it. How much depends on how strongly the [Platte:sg] "
            "rotates over the [Stütze:sg]: the larger the [Verdrehung:sg] ψ, the wider the "
            "critical [Schub:sg] [Riss:sg] and the smaller k_r."),
    (
        "ψ rechnet mit d {wo}: mit der kleinsten statischen Höhe dreht sich die Platte am meisten "
        "– das liegt auf der sicheren Seite. Dasselbe ψ gilt an jedem Schnitt; k_r rechnet je "
        "Schnitt mit dessen d."):
        (
            "ψ uses d {wo}: with the smallest [statische Höhe:sg] the [Platte:sg] rotates most – "
            "this is on the safe side. The same ψ applies at every [Schnitt:sg]; k_r uses the d of"
            " each [Schnitt:sg]."),
    "Kein HALFEN HDB erfüllt alle Bedingungen; gerechnet ist der stärkste Versuch.":
        "No HALFEN HDB meets all conditions; the strongest attempt is calculated.",
    "Kein HALFEN HDB passt in diese Platte.": "No HALFEN HDB fits into this [Platte:sg].",
    "Kein ancoPLUS erfüllt alle Bedingungen; gerechnet ist der stärkste Versuch.":
        "No ancoPLUS meets all conditions; the strongest attempt is calculated.",
    "Kein ancoPLUS passt in diese Platte.": "No ancoPLUS fits into this [Platte:sg].",
    "Keine Bügel erfüllen alle Bedingungen; gerechnet ist der stärkste Versuch.":
        "No [Bügel:pl] meet all conditions; the strongest attempt is calculated.",
    "Keine Bügel passen in diese Platte.": "No [Bügel:pl] fit into this [Platte:sg].",
    "an der Stütze": "at the [Stütze:sg]",
    "den Stufen der Bereiche": "the steps of the zones",
    "neben der Stütze": "next to the [Stütze:sg]",
    "seiner Stufe": "its step",
    "{bereich} ist zu klein für {leisten} {wo}": "{bereich} is too small for {leisten} {wo}",
    "{grund}: mit c_nom Abstand zu {stufe} behält keine {leiste} genug {element}.":
        "{grund}: at a distance c_nom from {stufe}, no {leiste} keeps enough {element}.",
    "{wo} ist zu wenig Platz für {leisten}": "{wo} there is too little space for {leisten}",
    "{verankerung} von {seite}": "{verankerung} from the {seite}",
    "Kreuz": "Cross",
    "H-Kreuz": "H-cross",
    "ZEUS {art} {s} × {s} mm, h = {h} mm": "ZEUS {art} {s} × {s} mm, h = {h} mm",
    "ZEUS {art} {s} × {s} mm, h = {h} mm, g = {g} mm":
        "ZEUS {art} {s} × {s} mm, h = {h} mm, g = {g} mm",
    "Durchstanzen: {name}": "[Durchstanzen:Sg]: {name}",
}
