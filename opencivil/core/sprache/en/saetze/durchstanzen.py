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
    "Bodenpressung": "[Boden:Sg] pressure",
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
    "Abstand der Stütze vom Plattenrand": "Distance of the [Stütze:sg] from the [Plattenrand:sg]",
    "Abstände ab Pilz": "Distances from the [Stahlpilz:sg]",
    "Abstände ab Stufe": "Distances from the step",
    "Abstände ab Stütze": "Distances from the [Stütze:sg]",
    (
        "An den Ecken grosser gestützter Flächen ballt sich die Querkraft: von einer geraden "
        "Strecke des Schnitts zählt nur, was höchstens 1.5·d_v von einer Ecke entfernt liegt."):
        (
            "At the [Ecke:pl] of large supported areas the [Querkraft:sg] concentrates: of a "
            "straight segment of the [Nachweisschnitt:sg] only the part at most 1.5·d_v from "
            "[Ecke:a] counts."),
    "An der Stufe von {b.titel}": "At the step of {b.titel}",
    (
        "An der Stufe von {b.titel} reicht der Beton allein nicht: dazu kommen {system.LEISTEN} "
        "ausserhalb des Bereichs. Der Bereich ist ihre gestützte Fläche; sie setzen an seiner "
        "Stufe an wie an einer Stütze und sind so hoch, wie die Platte jenseits dick ist. Es "
        "gelten die Werte des Schnitts an der Stufe – nach Vorgabe, nicht nachgeschlagen."):
        (
            "At the step of {b.titel} the [Beton:sg] alone is not sufficient: {system.LEISTEN} are"
            " added outside the zone. The zone is their supported area; they start at its step as "
            "at [Stütze:a] and are as high as the [Platte:sg] beyond is thick. The values of the "
            "[Nachweisschnitt:sg] at the step apply – by default, not looked up."),
    (
        "Angerechnet werden die {system.ELEMENT} zwischen 0.35·d_v und d_v vom Rand der gestützten"
        " Fläche: {vorschlag.anrechenbar} je Leiste."):
        (
            "The {system.ELEMENT} between 0.35·d_v and d_v from the [Rand:sg] of the supported "
            "area are counted: {vorschlag.anrechenbar} per rail."),
    "Anrechenbare Durchstanzbewehrung": "Effective [Durchstanzbewehrung:sg]",
    "Ausserhalb der Durchstanzbewehrung": "Outside the [Durchstanzbewehrung:sg]",
    "Beitrag der Bewehrung": "Contribution of the [Bewehrung:sg]",
    "Beiwert der Momentenübertragung": "Coefficient of [Moment:sg] transfer",
    "Beiwert für Bauteilgrösse, Plattenrotation und Grösstkorn":
        "Coefficient for [Bauteil:sg] size, [Platte:sg] [Verdrehung:sg] and [Grösstkorn:sg]",
    "Beiwert k_r an der Stufe, mit ihrem d": "Coefficient k_r at the step, with its d",
    "Beiwert k_r {wo}, mit dem d dort": "Coefficient k_r {wo}, with the d there",
    "Bemessungswert der Querkraft": "[Bemessungswert:Sg] of the [Querkraft:sg]",
    "Bemessungswert der Querkraft im Nachweisschnitt":
        "[Bemessungswert:Sg] of the [Querkraft:sg] in the [Nachweisschnitt:sg]",
    "Beton unter dem Pilz": "[Beton:Sg] below the [Stahlpilz:sg]",
    "Biegewiderstand im Stützstreifen in {k}":
        "[Biegewiderstand:Sg] in the [Stützstreifen:sg] in {k}",
    "Biegungen": "Bends",
    "Breite des Randstreifens in {k}: innen die halbe, aussen bis zum zweiten Plattenrand":
        (
            "Width of the [Rand:sg] strip in {k}: half on the inside, on the outside up to the "
            "second [Plattenrand:sg]"),
    "Breite des Stützstreifens": "Width of the [Stützstreifen:sg]",
    "Breite des Stützstreifens in {k}, senkrecht zum Rand":
        "Width of the [Stützstreifen:sg] in {k}, perpendicular to the [Rand:sg]",
    "Bügelschenkeln": "[Bügel:sg] legs",
    (
        "Dasselbe gilt an jedem Schnitt, {orte}, je mit seinem ΔV; es gilt die kleinste "
        "Stützenkraft. Massgebend ist hier der Schnitt {wo}."):
        (
            "The same applies to every [Nachweisschnitt:sg], {orte}, each with its own ΔV; the "
            "smallest [Stütze:sg] force applies. Here the [Nachweisschnitt:sg] {wo} governs."),
    (
        "Der Bereich trägt wie eine grosse gestützte Fläche: von einer Geraden des Schnitts zählt "
        "nur, was höchstens 1.5·d_v von einer Ecke entfernt liegt – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "The zone acts like a large supported area: of a straight line of the "
            "[Nachweisschnitt:sg] only the part at most 1.5·d_v from [Ecke:a] counts – by default,"
            " not looked up."),
    (
        "Der Schnitt endet am Plattenrand: so ist er kürzer als der geschlossene (Figur 22d). Was "
        "jenseits des Rands läge, zählt nicht."):
        (
            "The [Nachweisschnitt:sg] ends at the [Plattenrand:sg]: it is thus shorter than the "
            "closed one (Figure 22d). What would lie beyond the [Rand:sg] does not count."),
    (
        "Der erste {self.ELEMENT} steht 0.35·d_v vom Rand, so nah, wie er noch zählt, der zweite "
        "bei d_v, damit zwei Reihen zählen; danach folgen sie sich im grössten Abstand s_1 nach "
        "Tabelle 21 (nach Vorgabe, nicht nachgeschlagen; 5.5.3.8). Zwei {self.LINIEN} stehen beim "
        "zweiten {self.ELEMENT} höchstens 1.5·d_v auseinander (5.5.3.9)."):
        (
            "The first of the {self.ELEMENT} is placed 0.35·d_v from the [Rand:sg], as close as it"
            " still counts, the second at d_v, so that two rows count; after that they follow at "
            "the largest spacing s_1 according to Table 21 (by default, not looked up; 5.5.3.8). "
            "Two {self.LINIEN} are at most 1.5·d_v apart at the second of the {self.ELEMENT} "
            "(5.5.3.9)."),
    (
        "Der schwächste Schnitt um die Stütze rechnet überall mit demselben d: er läuft nicht "
        "durch verschiedene Dicken, und die Schnitte oben decken ihn."):
        (
            "The weakest [Nachweisschnitt:sg] around the [Stütze:sg] uses the same d everywhere: "
            "it does not pass through different thicknesses, and the [Nachweisschnitt:pl] above "
            "cover it."),
    (
        "Der äussere Schnitt läuft durch Stellen verschiedener Dicke: jedes Stück trägt mit k_r "
        "und d_v,out = d − c_v seiner Stelle, auch wo dort keine {system.ELEMENT} stehen; k_e gilt"
        " für den ganzen Schnitt – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The outer [Nachweisschnitt:sg] passes through places of different thickness: each "
            "piece carries with k_r and d_v,out = d − c_v of its place, even where there are no "
            "{system.ELEMENT}; k_e applies to the whole [Nachweisschnitt:sg] – by default, not "
            "looked up."),
    "Der äussere Schnitt läuft im Abstand 0.5·d_v,out um die äussersten {system.ELEMENT}.":
        (
            "The outer [Nachweisschnitt:sg] runs at a distance of 0.5·d_v,out around the outermost"
            " {system.ELEMENT}."),
    "Dicke im {b.titel}": "Thickness in {b.titel}",
    "Dicke im {b.titel}, Stufe {b.seite.beschriftung}":
        "Thickness in {b.titel}, step {b.seite.beschriftung}",
    (
        "Die Abstände sind die der Typen «D» nach dem Gutachten des Herstellers: 0.375·d zum "
        "ersten Anker, bis zum dritten 0.60·d, danach 0.75·d ({quelle}, nach Vorgabe, nicht "
        "nachgeschlagen). Zwei Leisten stehen beim zweiten Anker höchstens 1.5·d_v auseinander "
        "(5.5.3.9)."):
        (
            "The spacings are those of the “D” types according to the manufacturer’s expert "
            "opinion: 0.375·d to the first stud, up to the third 0.60·d, then 0.75·d ({quelle}, by"
            " default, not looked up). Two rails are at most 1.5·d_v apart at the second stud "
            "(5.5.3.9)."),
    "Die Bügel umfassen die Biegebewehrung oben und unten und sind dort verankert (5.5.3.10).":
        (
            "The [Bügel:pl] enclose the [Biegebewehrung:sg] at the top and bottom and are anchored"
            " there (5.5.3.10)."),
    (
        "Die Durchmesser nennt der Hersteller ({quelle}); genommen werden die, die Tabelle 21 "
        "zulässt (5.5.3.12)."):
        (
            "The diameters are given by the manufacturer ({quelle}); those permitted by Table 21 "
            "are used (5.5.3.12)."),
    (
        "Die Enden der Stege sind Ecken der gestützten Fläche: von einer Geraden zwischen ihnen "
        "zählt nur, was höchstens 1.5·d_v von einem Ende entfernt liegt."):
        (
            "The ends of the [Steg:pl] are [Ecke:pl] of the supported area: of a straight line "
            "between them only the part at most 1.5·d_v from an end counts."),
    "Die Näherung für k_e gilt für die gestützte Fläche, an jedem ihrer Schnitte (4.3.6.2.5).":
        (
            "The [Näherung:sg] for k_e applies to the supported area, at each of its "
            "[Nachweisschnitt:pl] (4.3.6.2.5)."),
    (
        "Die Querkraft im Nachweisschnitt um die Stütze, bei der der Schnitt {massgebend.wo} "
        "gerade hält"):
        (
            "The [Querkraft:sg] in the [Nachweisschnitt:sg] around the [Stütze:sg] at which the "
            "[Nachweisschnitt:sg] {massgebend.wo} just holds"),
    "Die Stütze steht in keinem Plattenbereich: an ihr gilt d der Platte.":
        (
            "The [Stütze:sg] is not in any zone of the [Platte:sg]: the d of the [Platte:sg] "
            "applies there."),
    (
        "Die festen Werte für k_e gelten nur für Flachdecken mit regelmässigem Stützenraster und "
        "ähnlich langen Feldern, deren Stützen biegesteif an die Platte anschliessen, aber keine "
        "Horizontalkräfte abtragen."):
        (
            "The fixed values for k_e only apply to flat [Platte:pl] with a regular [Stütze:sg] "
            "grid and [Feld:pl] of similar length, whose [Stütze:pl] are rigidly connected to the "
            "[Platte:sg] but do not carry horizontal forces."),
    "Die grösste Stützenkraft ohne Durchstanzbewehrung":
        "The largest [Stütze:sg] force without [Durchstanzbewehrung:sg]",
    "Die halbe Querkraft": "Half the [Querkraft:sg]",
    "Die kleinere Spannweite": "The smaller [Spannweite:sg]",
    (
        "Die {system.ELEMENT} sind aus {system.STAHL}: in (67) und (69) gilt ihre Fliessgrenze, "
        "nicht die der Biegebewehrung (4.3.6.5.4)."):
        (
            "The {system.ELEMENT} are made of {system.STAHL}: in (67) and (69) their "
            "[Fliessgrenze:sg] applies, not that of the [Biegebewehrung:sg] (4.3.6.5.4)."),
    "Durchmesser des flächengleichen Kreises": "Diameter of the circle of equal area",
    "Durchstanzbewehrung an der Fliessgrenze": "[Durchstanzbewehrung:Sg] at the [Fliessgrenze:sg]",
    "Durchstanzwiderstand an der Stufe": "[Durchstanzwiderstand:Sg] at the step",
    "Durchstanzwiderstand um den Stahlpilz, ohne Bewehrung":
        "[Durchstanzwiderstand:Sg] around the [Stahlpilz:sg], without [Bewehrung:sg]",
    "Eckstützen": "[Ecke:Sg] [Stütze:pl]",
    (
        "Ein Stahlpilz vergrössert die gestützte Fläche. Gewählt ist der kleinste, der zwischen "
        "die Überdeckungen passt – unten {unten:.0f} mm, oben {oben:.0f} mm, die Vorgaben der "
        "Software von AncoTech – und mit dem die Platte ausserhalb hält: {pilz.name} "
        "({produkte.QUELLE_ZEUS}). Seine gestützte Fläche reicht bis an die Enden der Stege "
        "(4.3.6.6.2). Den Widerstand des Pilzes selbst (4.3.6.6.1) bestätigt der Hersteller."):
        (
            "[Stahlpilz:A] enlarges the supported area. The smallest one is chosen that fits "
            "between the covers – {unten:.0f} mm at the bottom, {oben:.0f} mm at the top, the "
            "defaults of the AncoTech software – and with which the [Platte:sg] holds outside it: "
            "{pilz.name} ({produkte.QUELLE_ZEUS}). Its supported area extends to the ends of the "
            "[Steg:pl] (4.3.6.6.2). The [Widerstand:sg] of the [Stahlpilz:sg] itself (4.3.6.6.1) "
            "is confirmed by the manufacturer."),
    "Erfüllungsgrad am Schnitt {weg.NAME}":
        "[Erfüllungsgrad:Sg] at the [Nachweisschnitt:sg] {weg.NAME}",
    "Erfüllungsgrad an der Stufe von {b.titel}": "[Erfüllungsgrad:Sg] at the step of {b.titel}",
    "Erste Betondruckdiagonale": "First [Beton:sg] [Druckdiagonale:sg]",
    "Exzentrizität zum Schwerpunkt des Nachweisschnitts":
        "[Ausmitte:Sg] relative to the [Schwerpunkt:sg] of the [Nachweisschnitt:sg]",
    "Faktor der Norm in Gleichung (70)": "Factor of the [Norm:sg] in equation (70)",
    "Faktor des Produkts: c_v = {c_v:.0f} mm, d/10 = {d:.0f} mm, d/6 = {d2:.0f} mm":
        "Factor of the product: c_v = {c_v:.0f} mm, d/10 = {d:.0f} mm, d/6 = {d2:.0f} mm",
    "Fläche innerhalb des Nachweisschnitts": "Area inside the [Nachweisschnitt:sg]",
    "Fläche innerhalb des Schnitts, ohne Aussparungen":
        "Area inside the [Nachweisschnitt:sg], without [Aussparung:pl]",
    (
        "Für Bügel gilt in Gleichung (70) die 2 der Norm: mehr lässt 4.3.6.5.9 nur für Systeme zu,"
        " deren gleichwertige Sicherheit Versuche zeigen. Die Obergrenze ist 3.5."):
        (
            "For [Bügel:pl] the 2 of the [Norm:sg] applies in equation (70): 4.3.6.5.9 permits "
            "more only for systems whose equivalent safety is shown by tests. The upper limit is "
            "3.5."),
    (
        "Für HALFEN HDB nennt der Hersteller {produkte.HDB_FAKTOR:g} anstelle der 2 in Gleichung "
        "(70), nach einem Gutachten. Mehr als die 2 lässt 4.3.6.5.9 nur zu, wo Versuche die "
        "Sicherheit zeigen, meist mit strengeren Regeln für die Anordnung; beides stünde im "
        "Gutachten, und es liegt nicht vor. Darum stehen die Anker nach der Norm, und es gilt ihre"
        " 2. Die Obergrenze ist 3.5."):
        (
            "For HALFEN HDB the manufacturer gives {produkte.HDB_FAKTOR:g} instead of the 2 in "
            "equation (70), based on an expert opinion. 4.3.6.5.9 permits more than 2 only where "
            "tests show the safety, usually with stricter rules for the arrangement; both would be"
            " in the expert opinion, which is not available. The studs are therefore arranged "
            "according to the [Norm:sg], and its 2 applies. The upper limit is 3.5."),
    (
        "Für diese Platte gibt es kein HALFEN HDB: sie ist zu dünn (d < 140 mm, Tabelle 21), oder "
        "keine Leiste findet Platz."):
        (
            "There is no HALFEN HDB for this [Platte:sg]: it is too thin (d < 140 mm, Table 21), "
            "or no rail fits."),
    (
        "Für diese Platte gibt es kein ancoPLUS: sie ist zu dünn (d < 160 mm), keine lieferbare "
        "Höhe passt, oder keine Leiste findet Platz."):
        (
            "There is no ancoPLUS for this [Platte:sg]: it is too thin (d < 160 mm), no available "
            "height fits, or no rail fits."),
    (
        "Für diese Platte gibt es keine Bügel: sie ist zu dünn (d < 140 mm, Tabelle 21), oder "
        "keine Linie findet Platz."):
        (
            "There are no [Bügel:pl] for this [Platte:sg]: it is too thin (d < 140 mm, Table 21), "
            "or no line fits."),
    "Grenze der Breite des Stützstreifens am Plattenrand":
        "Limit of the width of the [Stützstreifen:sg] at the [Plattenrand:sg]",
    (
        "Grenze der Breite des Stützstreifens in {r.value} am Plattenrand: zwischen den Linien "
        "unter 45° von den inneren Ecken der Stütze"):
        (
            "Limit of the width of the [Stützstreifen:sg] in {r.value} at the [Plattenrand:sg]: "
            "between the lines at 45° from the inner [Ecke:pl] of the [Stütze:sg]"),
    (
        "Hinter einer Aussparung, die näher als 5·d_v am Schnitt liegt, zählt nicht, was zwischen "
        "den beiden Strahlen von der Stützenachse an ihr vorbei liegt."):
        (
            "Behind [Aussparung:a] closer than 5·d_v to the [Nachweisschnitt:sg], what lies "
            "between the two rays from the [Stütze:sg] [Achse:sg] past it does not count."),
    "Höhe der Anker: auf eine lieferbare Höhe abgerundet, die auf 5 mm endet":
        "Height of the studs: rounded down to an available height ending in 5 mm",
    "Höhe der Anker: der Platz zwischen den Überdeckungen, auf 5 mm abgerundet":
        "Height of the studs: the space between the covers, rounded down to 5 mm",
    "Höhe der Bügel: der ganze Platz zwischen den Überdeckungen":
        "Height of the [Bügel:pl]: the whole space between the covers",
    (
        "Im Schatten einer Aussparung zählt der Nachweisschnitt nicht (Figur 23d) – dort liegt "
        "auch keine Leiste: Bewehrung, die diesen Teil quert, trüge nichts zur gestützten Fläche."):
        (
            "In the shadow of [Aussparung:a] the [Nachweisschnitt:sg] does not count (Figure 23d) "
            "– no rail lies there either: [Bewehrung:sg] crossing this part would carry nothing to"
            " the supported area."),
    (
        "In (69) gilt dasselbe ψ wie für V_Rd,c an der Stufe: die Drehung der Platte um die "
        "Stütze; d ist das an der Stufe – nach Vorgabe, nicht nachgeschlagen."):
        (
            "In (69) the same ψ applies as for V_Rd,c at the step: the [Verdrehung:sg] of the "
            "[Platte:sg] around the [Stütze:sg]; d is the one at the step – by default, not looked"
            " up."),
    (
        "In (69) gilt dasselbe ψ wie für V_Rd,c: ψ ist die Drehung der Platte um die Stütze; d ist"
        " das an der Stütze – nach Vorgabe, nicht nachgeschlagen."):
        (
            "In (69) the same ψ applies as for V_Rd,c: ψ is the [Verdrehung:sg] of the [Platte:sg]"
            " around the [Stütze:sg]; d is the one at the [Stütze:sg] – by default, not looked up."),
    (
        "In Näherungsstufe 2 wachsen die Momente im Stützstreifen mit der Stützenkraft V_d, mit "
        "ihnen die Plattenrotation ψ, und V_Rd,c sinkt. Gesucht ist V_d mit V_d − ΔV = "
        "V_Rd,c(ψ(V_d)), durch Halbieren zwischen 0 und dem Widerstand bei ψ = 0, auf 1 N genau."):
        (
            "At [Näherung:sg] level 2 the [Moment:pl] in the [Stützstreifen:sg] grow with the "
            "[Stütze:sg] force V_d, and with them the [Platte:sg] [Verdrehung:sg] ψ, while V_Rd,c "
            "decreases. V_d is sought with V_d − ΔV = V_Rd,c(ψ(V_d)), by bisection between 0 and "
            "the [Widerstand:sg] at ψ = 0, to within 1 N."),
    "Innenstützen": "Interior [Stütze:pl]",
    (
        "Jenseits reicht {st.jenseits.titel} nicht d_v über die Stufe hinaus: der Riss endet dort,"
        " wo die Zugbewehrung höher liegt – nach Vorgabe, nicht nachgeschlagen."):
        (
            "Beyond the step, {st.jenseits.titel} does not extend d_v past it: the [Riss:sg] ends "
            "where the [Zugbewehrung:sg] lies higher – by default, not looked up."),
    (
        "Keine Leiste läuft über den Plattenrand oder durch eine Aussparung, auch nicht zwischen "
        "zwei {system.ELEMENTEN}; zu beiden hält sie die Überdeckung c_nom, sonst endet sie mit "
        "dem {system.ELEMENT} davor."):
        (
            "No rail runs over the [Plattenrand:sg] or through [Aussparung:a], not even between "
            "two {system.ELEMENTEN}; it keeps the cover c_nom from both, otherwise it ends with "
            "the last of the {system.ELEMENT} before them."),
    (
        "Keine Leiste läuft über den Plattenrand, durch eine Aussparung oder über die Stufe eines "
        "Plattenbereichs, auch nicht zwischen zwei {system.ELEMENTEN}; zu allen hält sie die "
        "Überdeckung c_nom, sonst endet sie mit dem {system.ELEMENT} davor – an Stufen nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "No rail runs over the [Plattenrand:sg], through [Aussparung:a] or over the step of a "
            "zone of the [Platte:sg], not even between two {system.ELEMENTEN}; it keeps the cover "
            "c_nom from all of them, otherwise it ends with the last of the {system.ELEMENT} "
            "before them – at steps by default, not looked up."),
    "Kennzahlen – {stelle.name}": "Key figures – {stelle.name}",
    "Massgebende Plattenrotation: die grössere":
        "Governing [Platte:sg] [Verdrehung:sg]: the larger one",
    (
        "Mehr als 2·k_r und 3.5 in Gleichung (70) lässt 4.3.6.5.9 nur für Systeme zu, deren "
        "gleichwertige Sicherheit Versuche zeigen. Das Gutachten von ancoPLUS lässt für "
        "Innenstützen und Wandenden 3·k_r zu, wenn die Köpfe auf der Druckseite höchstens d/10 "
        "tief liegen; bei d/6 gilt wieder 2·k_r, dazwischen linear. Für Rand- und Eckstützen "
        "bleibt es bei 2·k_r. Die Obergrenze bleibt 3.5."):
        (
            "4.3.6.5.9 permits more than 2·k_r and 3.5 in equation (70) only for systems whose "
            "equivalent safety is shown by tests. The ancoPLUS expert opinion permits 3·k_r for "
            "interior [Stütze:pl] and [Wand:sg] ends if the heads lie at most d/10 deep on the "
            "compression side; at d/6, 2·k_r applies again, linear in between. For [Rand:sg] and "
            "[Ecke:sg] [Stütze:pl] it remains 2·k_r. The upper limit remains 3.5."),
    "Mittlere statische Höhe der beiden Lagen der Zugbewehrung":
        "Mean [statische Höhe:sg] of the two layers of the [Zugbewehrung:sg]",
    "Mittleres Moment im Stützstreifen in {k}": "Mean [Moment:sg] in the [Stützstreifen:sg] in {k}",
    "Momentenübertragung": "[Moment:Sg] transfer",
    "Nachweisschnitt im Abstand d_v/2": "[Nachweisschnitt:Sg] at a distance of d_v/2",
    "Nachweisschnitt im Abstand d_v/2, soweit er in der Platte liegt":
        "[Nachweisschnitt:Sg] at a distance of d_v/2, as far as it lies within the [Platte:sg]",
    "Nachweisschnitt im Abstand d_v/2: zwei Geraden und zwei Halbkreise":
        "[Nachweisschnitt:Sg] at a distance of d_v/2: two straight lines and two semicircles",
    "Nachweisschnitt ohne das, was nicht zählt": "[Nachweisschnitt:Sg] without what does not count",
    "Nachweisschnitt um das Wandende: 1.5·d_v entlang der Wand":
        "[Nachweisschnitt:Sg] around the [Wand:sg] end: 1.5·d_v along the [Wand:sg]",
    "Nachweisschnitt um die Wandecke: je 1.5·d_v entlang der Wände":
        "[Nachweisschnitt:Sg] around the [Wand:sg] [Ecke:sg]: 1.5·d_v along each [Wand:sg]",
    "Nachweisschnitt, wirksam": "[Nachweisschnitt:Sg], effective",
    (
        "Neben der Stütze liegt ein Bereich mit eigener Dicke: ein Schnitt um sie kann durch "
        "verschiedene Dicken laufen. Hier steht der schwächste. Jedes Stück zählt mit k_r·d_v "
        "seiner Stelle, und der Schnitt hält 0.5·d_v Abstand zur Stütze und zu Teilen, die auf der"
        " Druckseite weiter vorstehen. Die Norm verlangt, alle möglichen Schnitte zu rechnen "
        "(4.3.6.2.7), regelt diese aber nicht im Einzelnen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "Next to the [Stütze:sg] lies a zone with its own thickness: a [Nachweisschnitt:sg] "
            "around the [Stütze:sg] can pass through different thicknesses. The weakest is shown "
            "here. Each piece counts with k_r·d_v of its place, and the [Nachweisschnitt:sg] keeps"
            " a distance of 0.5·d_v from the [Stütze:sg] and from parts that protrude further on "
            "the compression side. The [Norm:sg] requires all possible [Nachweisschnitt:pl] to be "
            "calculated (4.3.6.2.7), but does not govern them in detail – by default, not looked "
            "up."),
    (
        "Nicht geprüft: Einzellasten über 0.2·V_d, die näher als 3·d_v am Nachweisschnitt "
        "angreifen, verteilen die Querkraft im Schnitt ungleichmässig; das Werkzeug kennt solche "
        "Lasten nicht (4.3.6.2.3)."):
        (
            "Not checked: [Einzellast:pl] above 0.2·V_d acting closer than 3·d_v to the "
            "[Nachweisschnitt:sg] distribute the [Querkraft:sg] unevenly along it; the tool does "
            "not know such [Last:pl] (4.3.6.2.3)."),
    "Nichts mindert den Schnitt": "Nothing reduces the [Nachweisschnitt:sg]",
    "Näherung für Innenstützen mit grossen Aussparungen in Stützennähe":
        "[Näherung:Sg] for interior [Stütze:pl] with large [Aussparung:pl] near the [Stütze:sg]",
    "Näherung für {self.lage.mehrzahl}": "[Näherung:Sg] for {self.lage.mehrzahl}",
    "Plattenrotation in {k}": "[Platte:Sg] [Verdrehung:sg] in {k}",
    "Platz für die {system.ELEMENT} zwischen den Überdeckungen":
        "Space for the {system.ELEMENT} between the covers",
    "Querkraft ausserhalb": "[Querkraft:Sg] outside",
    "Querkraft für die Bewehrung gegen ihren Beitrag":
        "[Querkraft:Sg] for the [Bewehrung:sg] versus its contribution",
    "Querkraft für die Durchstanzbewehrung": "[Querkraft:Sg] for the [Durchstanzbewehrung:sg]",
    "Querkraft gegen Durchstanzwiderstand": "[Querkraft:Sg] versus [Durchstanzwiderstand:sg]",
    "Querkraft gegen den Widerstand am Schnitt {weg.NAME}":
        "[Querkraft:Sg] versus the [Widerstand:sg] at the [Nachweisschnitt:sg] {weg.NAME}",
    "Querkraft gegen den Widerstand an der Stufe von {st.bereich.titel}":
        "[Querkraft:Sg] versus the [Widerstand:sg] at the step of {st.bereich.titel}",
    "Querkraft gegen den Widerstand ausserhalb der Bewehrung":
        "[Querkraft:Sg] versus the [Widerstand:sg] outside the [Bewehrung:sg]",
    "Querkraft gegen den Widerstand um den Stahlpilz":
        "[Querkraft:Sg] versus the [Widerstand:sg] around the [Stahlpilz:sg]",
    "Querkraft gegen die erste Betondruckdiagonale":
        "[Querkraft:Sg] versus the first [Beton:sg] [Druckdiagonale:sg]",
    "Querkraft im Nachweisschnitt am Schnittpunkt":
        "[Querkraft:Sg] in the [Nachweisschnitt:sg] at the intersection",
    "Querkraft im Nachweisschnitt um die Stütze":
        "[Querkraft:Sg] in the [Nachweisschnitt:sg] around the [Stütze:sg]",
    "Querkraft im Nachweisschnitt, so gross wie V_Rd,c":
        "[Querkraft:Sg] in the [Nachweisschnitt:sg], as large as V_Rd,c",
    "Querkraft im Schnitt": "[Querkraft:Sg] in the [Nachweisschnitt:sg]",
    "Querkraft im Schnitt an der Stufe": "[Querkraft:Sg] in the [Nachweisschnitt:sg] at the step",
    "Querkraft im Schnitt um den Stahlpilz":
        "[Querkraft:Sg] in the [Nachweisschnitt:sg] around the [Stahlpilz:sg]",
    "Querkraft im Schnitt {NAME}": "[Querkraft:Sg] in the [Nachweisschnitt:sg] {NAME}",
    "Querkraft im äusseren Nachweisschnitt": "[Querkraft:Sg] in the outer [Nachweisschnitt:sg]",
    "Querkraft um den Stahlpilz": "[Querkraft:Sg] around the [Stahlpilz:sg]",
    "Randstützen": "[Rand:Sg] [Stütze:pl]",
    "Schnitt an der Stufe, soweit er in der Platte liegt":
        "[Nachweisschnitt:Sg] at the step, as far as it lies within the [Platte:sg]",
    "Schnitt um den Stahlpilz, soweit er in der Platte liegt":
        (
            "[Nachweisschnitt:Sg] around the [Stahlpilz:sg], as far as it lies within the "
            "[Platte:sg]"),
    "Spannung in der Durchstanzbewehrung": "[Spannung:Sg] in the [Durchstanzbewehrung:sg]",
    "Statische Höhe": "[statische Höhe:Sg]",
    "Statische Höhe an der Stufe": "[statische Höhe:Sg] at the step",
    "Statische Höhe an der Stütze": "[statische Höhe:Sg] at the [Stütze:sg]",
    "Statische Höhe der Lage in {k} (aussen)": "[statische Höhe:Sg] of the layer in {k} (outer)",
    "Statische Höhe der Lage in {k} (innen)": "[statische Höhe:Sg] of the layer in {k} (inner)",
    "Statische Höhe der Lage in {r.value} für die Plattenrotation":
        "[statische Höhe:Sg] of the layer in {r.value} for the [Platte:sg] [Verdrehung:sg]",
    "Statische Höhe für die Plattenrotation":
        "[statische Höhe:Sg] for the [Platte:sg] [Verdrehung:sg]",
    "Stützenkraft am Schnittpunkt": "[Stütze:Sg] force at the intersection",
    (
        "Um die Stütze schliesst kein Schnitt durch verschiedene Dicken: auf einem Strahl von ihr "
        "hält kein Punkt den Abstand zur Stütze und zu dickeren Teilen."):
        (
            "No [Nachweisschnitt:sg] through different thicknesses closes around the [Stütze:sg]: "
            "on a ray from it, no point keeps the distance to the [Stütze:sg] and to thicker "
            "parts."),
    "Verformungsvermögen: die halbe Querkraft gegen die fliessende Bewehrung":
        "[Verformungsvermögen:Sg]: half the [Querkraft:sg] versus the yielding [Bewehrung:sg]",
    (
        "Von den {anzahl} {system.LEISTEN} queren {vorschlag.zaehlend} den Nachweisschnitt, wo er "
        "zählt: n_L = {vorschlag.zaehlend}."):
        (
            "Of the {anzahl} {system.LEISTEN}, {vorschlag.zaehlend} cross the [Nachweisschnitt:sg]"
            " where it counts: n_L = {vorschlag.zaehlend}."),
    (
        "Von einer Geraden zwischen zwei äussersten {system.ELEMENTEN} zählen höchstens "
        "1.5·d_v,out von jedem Ende (Figur 26)."):
        (
            "Of a straight line between two outermost {system.ELEMENTEN}, at most 1.5·d_v,out from"
            " each end counts (Figure 26)."),
    (
        "Von einer Seite der Stütze zählt nur, was höchstens 1.5·d_v von ihren Ecken liegt, mit "
        "d_v der Stelle – wie um die Stütze."):
        (
            "Of one side of the [Stütze:sg] only what lies at most 1.5·d_v from its [Ecke:pl] "
            "counts, with d_v of the place – as around the [Stütze:sg]."),
    (
        "Von einer langen Seite zählt der Nachweisschnitt nur 1.5·d_v von jeder Ecke her (Figur "
        "23a); ebenso zählen nur die {system.LEISTEN}, die ihn dort queren. Die übrigen stehen "
        "trotzdem, denn zwei {system.LEISTEN} stehen höchstens e_max auseinander (5.5.3.9)."):
        (
            "Along a long side the [Nachweisschnitt:sg] only counts 1.5·d_v from each [Ecke:sg] "
            "(Figure 23a); likewise only the {system.LEISTEN} crossing it there count. The others "
            "are placed nonetheless, because two {system.LEISTEN} are at most e_max apart "
            "(5.5.3.9)."),
    "Vorgeschlagen werden Bügel": "Proposed: [Bügel:pl]",
    "Vorgeschlagen werden Bügel {wo}": "Proposed: [Bügel:pl] {wo}",
    "Vorgeschlagen wird HALFEN HDB von Leviat": "Proposed: HALFEN HDB by Leviat",
    "Vorgeschlagen wird HALFEN HDB von Leviat {wo}": "Proposed: HALFEN HDB by Leviat {wo}",
    "Vorgeschlagen wird ancoPLUS von AncoTech": "Proposed: ancoPLUS by AncoTech",
    "Vorgeschlagen wird ancoPLUS von AncoTech {wo}": "Proposed: ancoPLUS by AncoTech {wo}",
    "Wandecken": "[Wand:Sg] [Ecke:pl]",
    "Wandenden": "[Wand:Sg] ends",
    "Was hinter Aussparungen nicht zählt": "What does not count behind [Aussparung:pl]",
    "Was neben den Ecken nicht zählt": "What does not count beside the [Ecke:pl]",
    "Was vom {schnitt} {wo} zählt": "What counts of the {schnitt} {wo}",
    "Widerstand am Schnitt {weg.NAME}": "[Widerstand:Sg] at the [Nachweisschnitt:sg] {weg.NAME}",
    "Widerstand an der Stufe von {b.titel}": "[Widerstand:Sg] at the step of {b.titel}",
    "Widerstand ausserhalb": "[Widerstand:Sg] outside",
    "Widerstand der ersten Betondruckdiagonale an der gestützten Fläche":
        "[Widerstand:Sg] of the first [Beton:sg] [Druckdiagonale:sg] at the supported area",
    "Widerstand der ersten Betondruckdiagonale an der gestützten Fläche, um 30 % gemindert":
        (
            "[Widerstand:Sg] of the first [Beton:sg] [Druckdiagonale:sg] at the supported area, "
            "reduced by 30 %"),
    "Widerstand ohne Durchstanzbewehrung": "[Widerstand:Sg] without [Durchstanzbewehrung:sg]",
    "Widerstand um den Stahlpilz": "[Widerstand:Sg] around the [Stahlpilz:sg]",
    (
        "Wie viel Querkraft der Schnitt um die Stütze ohne Durchstanzbewehrung trägt, gleich "
        "welche Einwirkung es gibt: dort, wo die Querkraft so gross ist wie der Widerstand, den "
        "sie selbst zulässt. Geht die Querkraft eines Nachweises nicht darüber, braucht er keine "
        "Durchstanzbewehrung."):
        (
            "How much [Querkraft:sg] the [Nachweisschnitt:sg] around the [Stütze:sg] carries "
            "without [Durchstanzbewehrung:sg], whatever the [Einwirkung:sg]: where the "
            "[Querkraft:sg] is as large as the [Widerstand:sg] it itself permits. If the "
            "[Querkraft:sg] of [Nachweis:a] does not exceed this, it needs no "
            "[Durchstanzbewehrung:sg]."),
    "Wirksame statische Höhe": "[Schub:Sg]-resisting [statische Höhe:sg]",
    "Wirksame statische Höhe an der Stufe": "[Schub:Sg]-resisting [statische Höhe:sg] at the step",
    "Wirksame statische Höhe bis zur Unterkante des Pilzes":
        "[Schub:Sg]-resisting [statische Höhe:sg] down to the underside of the [Stahlpilz:sg]",
    "Wirksame statische Höhe bis zur Verankerung der {system.ELEMENT}":
        "[Schub:Sg]-resisting [statische Höhe:sg] up to the [Verankerung:sg] of the {system.ELEMENT}",
    "Wirksame statische Höhe {wo}, bis zur Verankerung auf der Druckseite":
        "[Schub:Sg]-resisting [statische Höhe:sg] {wo}, up to the [Verankerung:sg] on the compression side",
    "Wirksame statische Höhe: die gestützte Fläche reicht nicht in die Platte":
        "[Schub:Sg]-resisting [statische Höhe:sg]: the supported area does not extend into the [Platte:sg]",
    "Wirksamer Umfang des Nachweisschnitts": "Effective length of the [Nachweisschnitt:sg]",
    "Wirksamer Umfang des Schnitts an der Stufe":
        "Effective length of the [Nachweisschnitt:sg] at the step",
    "Wirksamer Umfang des Schnitts um den Stahlpilz":
        "Effective length of the [Nachweisschnitt:sg] around the [Stahlpilz:sg]",
    "Wirksamer Umfang des äusseren Nachweisschnitts":
        "Effective length of the outer [Nachweisschnitt:sg]",
    "Wirksamer Umfang {wo}": "Effective length {wo}",
    "an der Stufe von {bereich.titel}": "at the step of {bereich.titel}",
    "an der Stufe von {self.bereich.titel}": "at the step of {self.bereich.titel}",
    "an jeder Stufe": "at each step",
    "ausserhalb des Stahlpilzes": "outside the [Stahlpilz:sg]",
    (
        "c_v = {c_v:.0f} mm ≤ {grenze}: die {system.ELEMENT} sind auf der Druckseite genügend "
        "verankert (SIA 262:2025, 5.5.3.11)."):
        (
            "c_v = {c_v:.0f} mm ≤ {grenze}: the {system.ELEMENT} are sufficiently anchored on the "
            "compression side (SIA 262:2025, 5.5.3.11)."),
    "der Platte ausserhalb der Bereiche": "of the [Platte:sg] outside the zones",
    "die mittleren Momente im Stützstreifen nach den Gleichungen (62) bis (65).":
        "the mean [Moment:pl] in the [Stützstreifen:sg] according to equations (62) to (65).",
    (
        "e_u ist der Abstand zwischen der Resultierenden der Auflagerkraft – in der Stützenachse, "
        "verschoben um die Exzentrizität e_x, e_y – und dem Schwerpunkt der zählenden Teile des "
        "Nachweisschnitts."):
        (
            "e_u is the distance between the resultant of the [Auflagerkraft:sg] – on the "
            "[Stütze:sg] [Achse:sg], shifted by the [Ausmitte:sg] e_x, e_y – and the "
            "[Schwerpunkt:sg] of the counting parts of the [Nachweisschnitt:sg]."),
    (
        "für regelmässig gestützte Flachdecken mit 0.5 ≤ l_x/l_y ≤ 2 ohne grosse Umlagerung: "
        "m_sd/m_Rd = 1."):
        (
            "for regularly supported flat [Platte:pl] with 0.5 ≤ l_x/l_y ≤ 2 without significant "
            "redistribution: m_sd/m_Rd = 1."),
    "im {bereich.titel}": "in {bereich.titel}",
    "im {hoehe.rotation.titel}, der dünnsten Stelle um die Stütze":
        "in {hoehe.rotation.titel}, the thinnest place around the [Stütze:sg]",
    (
        "k_e nach (57) gilt für jeden Schnitt mit seiner eigenen Fläche und dem Schwerpunkt seiner"
        " zählenden Teile (4.3.6.2.3, 4.3.6.2.4)."):
        (
            "k_e according to (57) applies to each [Nachweisschnitt:sg] with its own area and the "
            "[Schwerpunkt:sg] of its counting parts (4.3.6.2.3, 4.3.6.2.4)."),
    (
        "l_min ist hier die kleinere der beiden eingegebenen Spannweiten, je die grössere der "
        "angrenzenden. Ist ein angrenzendes Feld kürzer, gilt seine Spannweite, und b_s wird "
        "kleiner (4.3.6.4.6)."):
        (
            "Here l_min is the smaller of the two entered [Spannweite:pl], each the larger of the "
            "adjacent ones. If an adjacent [Feld:sg] is shorter, its [Spannweite:sg] applies and "
            "b_s becomes smaller (4.3.6.4.6)."),
    (
        "m_sd kommt aus der ganzen Auflagerkraft V_d: Die Momente im Stützstreifen entstehen aus "
        "der ganzen Stützenkraft, wie im Modell des Skripts «Stahlbeton II, 7.4 Platten» (Folie "
        "28). Die Last innerhalb des Nachweisschnitts zieht nur die Querkraft im Nachweis ab "
        "(4.3.6.2.6)."):
        (
            "m_sd comes from the full [Auflagerkraft:sg] V_d: the [Moment:pl] in the "
            "[Stützstreifen:sg] arise from the full [Stütze:sg] force, as in the model of the "
            "course script “Stahlbeton II, 7.4 Platten” (slide 28). The [Last:sg] inside the "
            "[Nachweisschnitt:sg] is only deducted from the [Querkraft:sg] in the [Nachweis:sg] "
            "(4.3.6.2.6)."),
    (
        "r_s und die mittleren Momente im Stützstreifen aus einer Berechnung nach der "
        "Elastizitätstheorie; in (60) steht 1.2 statt 1.5 als erster Faktor."):
        (
            "r_s and the mean [Moment:pl] in the [Stützstreifen:sg] from a [Berechnung:sg] "
            "according to the theory of elasticity; in (60) the first factor is 1.2 instead of "
            "1.5."),
    "um die Stütze": "around the [Stütze:sg]",
    (
        "{b.titel} ist auf der Gegenseite dicker, wie eine Vertiefung (Figur 24c): ein Riss von "
        "der Druckseite endet an der Stufe, an der Zugbewehrung {jenseits}. Der Schnitt liegt "
        "0.5·d_v innerhalb des Bereichs, mit d_v der dünneren Platte; es gilt der schwächere "
        "Schnitt (4.3.6.2.7)."):
        (
            "{b.titel} is thicker on the opposite side, like a depression (Figure 24c): [Riss:a] "
            "from the compression side ends at the step, at the [Zugbewehrung:sg] {jenseits}. The "
            "[Nachweisschnitt:sg] lies 0.5·d_v inside the zone, with d_v of the thinner "
            "[Platte:sg]; the weaker [Nachweisschnitt:sg] applies (4.3.6.2.7)."),
    (
        "{kopf}: {name} aus {stahl}, {h_A} mm hoch, in Linien vom Rand der gestützten Fläche "
        "{abstaende} mm."):
        (
            "{kopf}: {name} of {stahl}, {h_A} mm high, in lines from the [Rand:sg] of the "
            "supported area {abstaende} mm."),
    (
        "{kopf}: {name} – Anker ⌀{phi:.0f} aus {stahl} mit h_A = {h_A} mm, vom Rand der gestützten"
        " Fläche {abstaende} mm."):
        (
            "{kopf}: {name} – studs ⌀{phi:.0f} of {stahl} with h_A = {h_A} mm, from the [Rand:sg] "
            "of the supported area {abstaende} mm."),
    (
        "{kopf}: {name}, aus {stahl} mit h_A = {h_A} mm, vom Rand der gestützten Fläche "
        "{abstaende} mm."):
        (
            "{kopf}: {name}, of {stahl} with h_A = {h_A} mm, from the [Rand:sg] of the supported "
            "area {abstaende} mm."),
    "{last} innerhalb des Schnitts an der Stufe":
        "{last} inside the [Nachweisschnitt:sg] at the step",
    "{last} innerhalb des Schnitts {NAME}": "{last} inside the [Nachweisschnitt:sg] {NAME}",
    "{linien} Bügelschenkel ⌀{phi:.0f}": "{linien} [Bügel:sg] legs ⌀{phi:.0f}",
    "{n.stelle.plattenart.last} innerhalb des Schnitts um den Stahlpilz":
        "{n.stelle.plattenart.last} inside the [Nachweisschnitt:sg] around the [Stahlpilz:sg]",
    "{n.stelle.plattenart.last} innerhalb des äusseren Schnitts":
        "{n.stelle.plattenart.last} inside the outer [Nachweisschnitt:sg]",
    "{titel}, im {b.titel}: d der Platte, um den Unterschied der Dicke verschoben":
        "{titel}, in {b.titel}: d of the [Platte:sg], shifted by the difference in thickness",
    "{titel}: die Summe der Stellen": "{titel}: the sum over the places",
    "{titel}: die der Platte": "{titel}: that of the [Platte:sg]",
    "{titel}: keine Flächenlast abgezogen": "{titel}: no [Flächenlast:sg] deducted",
    "Äusserer Nachweisschnitt, soweit er in der Platte liegt":
        "Outer [Nachweisschnitt:sg], as far as it lies within the [Platte:sg]",
    "äusseren Schnitt": "outer [Nachweisschnitt:sg]",
    "AncoTech, Gutachten Muttoni / Fernández Ruiz 2007 (07-A05-R1c) und Preisliste ancoPLUS":
        (
            "AncoTech, expert opinion Muttoni / Fernández Ruiz 2007 (07-A05-R1c) and ancoPLUS "
            "price list"),
    "AncoTech, Preisliste ZEUS 12.2018": "AncoTech, ZEUS price list 12.2018",
    "{b.titel} ist {mehr:.0f} mm dicker als {wo} um ihn.":
        "{b.titel} is {mehr:.0f} mm thicker than {wo} around it.",
    "{b.titel} ist {weniger:.0f} mm dünner als {wo} um ihn.":
        "{b.titel} is {weniger:.0f} mm thinner than {wo} around it.",
    "oben|platte": "at the top",
    "unten|platte": "at the bottom",
    "in x": "in x",
    "in y": "in y",
    (
        "Die Biegebewehrung in {k} ist zu stark für diese Platte: Die Druckzone wäre x = {x} mm "
        "hoch bei d = {d} mm, und es bliebe kein Biegewiderstand. Die Platte dicker machen oder "
        "weniger Bewehrung wählen."):
        (
            "The [Biegebewehrung:sg] in {k} is too strong for this [Platte:sg]: the [Druckzone:sg]"
            " would be x = {x} mm deep with d = {d} mm, and no [Biegewiderstand:sg] would remain. "
            "Make the [Platte:sg] thicker or choose less [Bewehrung:sg]."),
}
