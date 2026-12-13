# Die Sätze aus opencivil/durchstanzen/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abmessung der Stütze": "Dimensione [Stütze:del]",
    "Abmessung der Stütze in x": "Dimensione [Stütze:del] in x",
    "Abmessung der Stütze in y": "Dimensione [Stütze:del] in y",
    "Abmessung in x": "Dimensione in x",
    "Abmessung in y": "Dimensione in y",
    "Abstand der Verankerung der Durchstanzbewehrung von der Druckseite, {plattenart.druckseite}":
        (
            "Distanza [Verankerung:del] [Durchstanzbewehrung:del] dal lato compresso, "
            "{plattenart.druckseite}"),
    "Abstand vom linken Plattenrand": "Distanza [Plattenrand:dal] sinistro",
    "Abstand vom linken Rand": "Distanza [Rand:dal] sinistro",
    "Abstand vom unteren Plattenrand": "Distanza [Plattenrand:dal] inferiore",
    "Abstand vom unteren Rand": "Distanza [Rand:dal] inferiore",
    "Abstand zum Momentennullpunkt in x": "Distanza dal punto di [Moment:sg] nullo in x",
    "Abstand zum Momentennullpunkt in y": "Distanza dal punto di [Moment:sg] nullo in y",
    "Abstand zum Momentennullpunkt in {k}": "Distanza dal punto di [Moment:sg] nullo in {k}",
    "Abstand zum Momentennullpunkt in {k}: am Plattenrand mindestens 2/3 · b_sr":
        "Distanza dal punto di [Moment:sg] nullo in {k}: [Plattenrand:al] almeno 2/3 · b_sr",
    (
        "An {f.lage.mehrzahl} rechnet das Werkzeug Plattenbereiche noch nicht: "
        "{aufgezaehlt_b_titel_for_b} gehen nicht ein."):
        (
            "Per {f.lage.mehrzahl} lo strumento non calcola ancora zone di [Platte:sg]: "
            "{aufgezaehlt_b_titel_for_b} non vengono considerate."),
    "Angaben zur Durchstanzstelle": "Dati del punto di [Durchstanzen:sg]",
    "Ankerköpfe": "Teste dei pioli",
    "Ankern": "pioli",
    (
        "Auch kein ZEUS-Stahlpilz reicht, der in diese Platte passt. Eine grössere Stütze, eine "
        "dickere Platte oder ein besserer Beton."):
        (
            "Non basta neppure [Stahlpilz:nessun] ZEUS compatibile con questa [Platte:sg]. "
            "[Stütze:Un] più grande, [Platte:un] più spessa o [Beton:un] migliore."),
    "Auflagerkraft": "[Auflagerkraft:Sg]",
    (
        "Bei d = {d:.0f} mm lässt Tabelle 21 weniger zu, als das Produkt vorsieht: {zu_viel} (SIA "
        "262:2025, 5.5.3.8, 5.5.3.12). Ob das Gutachten des Herstellers das deckt (4.3.6.5.6), ist"
        " zu prüfen."):
        (
            "Con d = {d:.0f} mm la tabella 21 ammette meno di quanto previsto dal prodotto: "
            "{zu_viel} (SIA 262:2025, 5.5.3.8, 5.5.3.12). Occorre verificare se la perizia del "
            "produttore lo copre (4.3.6.5.6)."),
    "Beitrag der Durchstanzbewehrung": "Contributo [Durchstanzbewehrung:del]",
    "Beitrag der Durchstanzbewehrung, um 30 % gemindert":
        "Contributo [Durchstanzbewehrung:del], ridotto del 30 %",
    "Beiwert": "Coefficiente",
    "Bemessungswert der Auflagerkraft": "[Bemessungswert:Sg] [Auflagerkraft:del]",
    "Bemessungswert, abgezogen innerhalb des Nachweisschnitts":
        "[Bemessungswert:Sg], detratto all’interno [Nachweisschnitt:del]",
    "Bereich {self.name}": "Zona {self.name}",
    "Betondruckdiagonale": "[Druckdiagonale:Sg] di [Beton:sg]",
    "Bewehrung in {k} je Meter": "[Bewehrung:Sg] in {k} per metro",
    "Biegebewehrung": "[Biegebewehrung:Sg]",
    "Bodenplatte": "Platea",
    "Bodenpressung": "Pressione sul terreno",
    "Bügelschenkel": "Bracci [Bügel:dei]",
    "Die Stufe liegt auf der Seite der Stütze, wie ein Stützenkopf":
        "Il gradino si trova dal lato [Stütze:del], come un capitello",
    "Die Stufe liegt gegenüber der Stütze, wie eine Vertiefung":
        "Il gradino si trova dal lato opposto [Stütze:al], come un incavo",
    (
        "Die erste Betondruckdiagonale an der gestützten Fläche bricht vor der Bewehrung: mehr "
        "Durchstanzbewehrung hilft nicht."):
        (
            "La prima [Druckdiagonale:sg] di [Beton:sg] sulla superficie sostenuta si rompe prima "
            "[Bewehrung:del]: più [Durchstanzbewehrung:sg] non aiuta."),
    "Doppelkreuz": "Doppia croce",
    "Druckzonenhöhe in {k}, je Meter": "[Druckzonenhöhe:Sg] in {k}, per metro",
    "Durchmesser der Stütze": "Diametro [Stütze:del]",
    "Durchstanzbewehrung": "[Durchstanzbewehrung:Sg]",
    "Durchstanzen – {stelle.name}": "[Durchstanzen:Sg] – {stelle.name}",
    "Durchstanzstelle": "Punto di [Durchstanzen:sg]",
    "Durchstanzwiderstand": "[Durchstanzwiderstand:Sg]",
    "Durchstanzwiderstand am Schnitt {NAME}": "[Durchstanzwiderstand:Sg] [Schnitt:nel] {NAME}",
    "Durchstanzwiderstand am Schnittpunkt": "[Durchstanzwiderstand:Sg] nel punto di intersezione",
    "Durchstanzwiderstand im äusseren Nachweisschnitt":
        "[Durchstanzwiderstand:Sg] [Nachweisschnitt:nel] esterna",
    "Durchstanzwiderstand ohne Durchstanzbewehrung":
        "[Durchstanzwiderstand:Sg] senza [Durchstanzbewehrung:sg]",
    "Durchstanzwiderstand {wo}": "[Durchstanzwiderstand:Sg] {wo}",
    "Eckstütze": "[Stütze:Sg] d’[Ecke:sg]",
    "Eigengewicht und Nutzlast": "[Eigengewicht:Sg] e [Nutzlast:sg]",
    "Erfüllungsgrad Durchstanzen ohne Durchstanzbewehrung":
        "[Erfüllungsgrad:Sg], [Durchstanzen:sg] senza [Durchstanzbewehrung:sg]",
    "Erfüllungsgrad Verformungsvermögen": "[Erfüllungsgrad:Sg], [Verformungsvermögen:sg]",
    "Erfüllungsgrad ausserhalb der Durchstanzbewehrung oder des Stahlpilzes":
        "[Erfüllungsgrad:Sg] all’esterno [Durchstanzbewehrung:del] o [Stahlpilz:del]",
    "Erfüllungsgrad der Durchstanzbewehrung": "[Erfüllungsgrad:Sg] [Durchstanzbewehrung:del]",
    "Erfüllungsgrad erste Betondruckdiagonale":
        "[Erfüllungsgrad:Sg], prima [Druckdiagonale:sg] di [Beton:sg]",
    "Erfüllungsgrad {was} {wo}": "[Erfüllungsgrad:Sg] {was} {wo}",
    "Exzentrizität der Auflagerkraft": "[Ausmitte:Sg] [Auflagerkraft:del]",
    "Exzentrizität der Auflagerkraft in x": "[Ausmitte:Sg] [Auflagerkraft:del] in x",
    "Exzentrizität der Auflagerkraft in y": "[Ausmitte:Sg] [Auflagerkraft:del] in y",
    "Figur 24a": "Figura 24a",
    "Figur 24c": "Figura 24c",
    "Flächenlast im Nachweisschnitt: {plattenart.last}":
        "[Flächenlast:Sg] [Nachweisschnitt:nel]: {plattenart.last}",
    "Für {f.lage.mehrzahl} schlägt das Werkzeug noch keine Durchstanzbewehrung vor.":
        "Per {f.lage.mehrzahl} lo strumento non propone ancora [Durchstanzbewehrung:nessun].",
    (
        "Für {s.flaeche.lage.mehrzahl} nennt 4.3.6.4.7 keine Momente im Stützstreifen: gerechnet "
        "wie in {stufe.beschriftung}, mit m_sd/m_Rd = 1."):
        (
            "Per {s.flaeche.lage.mehrzahl} 4.3.6.4.7 non indica [Moment:nessun] "
            "[Stützstreifen:nel]: calcolato come per {stufe.beschriftung}, con m_sd/m_Rd = 1."),
    "Gegenseite": "Lato opposto",
    "Gestützte Fläche": "Superficie d’[Auflager:sg]",
    "Grösstkorn": "[Grösstkorn:Sg]",
    "Innenstütze": "[Stütze:Sg] interno",
    "Köpfe": "Teste",
    "Leiste": "Listello",
    "Leisten": "Listelli",
    (
        "Mit Plattenbereichen sucht das Werkzeug noch keinen Stahlpilz. Eine grössere Stütze, ein "
        "dickerer Bereich um sie oder ein besserer Beton."):
        (
            "Con zone [Platte:del] lo strumento non cerca ancora [Stahlpilz:un]. [Stütze:Un] più "
            "grande, una zona più spessa attorno ad esso o [Beton:un] migliore."),
    "Mittleres Moment im Stützstreifen, x": "[Moment:Sg] medio [Stützstreifen:nel], x",
    "Mittleres Moment im Stützstreifen, y": "[Moment:Sg] medio [Stützstreifen:nel], y",
    "Moment im Stützstreifen in x": "[Moment:Sg] [Stützstreifen:nel] in x",
    "Moment im Stützstreifen in y": "[Moment:Sg] [Stützstreifen:nel] in y",
    "Momentennullpunkt in x": "Punto di [Moment:sg] nullo in x",
    "Momentennullpunkt in y": "Punto di [Moment:sg] nullo in y",
    "Nachweisschnitt": "[Nachweisschnitt:Sg]",
    "Näherung nach 4.3.6.2.5": "[Näherung:Sg] secondo 4.3.6.2.5",
    "Näherungsstufe {self.value}": "Livello di [Näherung:sg] {self.value}",
    (
        "Ohne Durchstanzbewehrung, die Bedingung (67) erfüllt, braucht es eine Sicherung gegen "
        "Totaleinsturz nach 4.3.6.7 (4.3.6.1.3)."):
        (
            "Senza [Durchstanzbewehrung:sg] che soddisfi la condizione (67), serve una protezione "
            "contro il collasso totale secondo 4.3.6.7 (4.3.6.1.3)."),
    "Ovalstütze": "[Stütze:Sg] ovale",
    "Plattenrotation": "[Verdrehung:Sg] [Platte:del]",
    "Randstütze": "[Stütze:Sg] di [Rand:sg]",
    "Rechteckstütze": "[Stütze:Sg] rettangolare",
    "Reihen {s_1:.0f} mm statt höchstens {grenze:.0f} mm auseinander":
        "Righe distanti {s_1:.0f} mm invece di al massimo {grenze:.0f} mm",
    "Rundstütze": "[Stütze:Sg] circolare",
    "Schnitt {NAME}": "[Schnitt:Sg] {NAME}",
    "Schnitt {NAME}, soweit er in der Platte liegt":
        "[Schnitt:Sg] {NAME}, per la parte che si trova [Platte:nel]",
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
            "Nel catalogo [Stahlpilz:i] sono previsti solo per [Stütze:pl] interni. [Stütze:Un] "
            "più grande, [Platte:un] più spessa o [Beton:un] migliore."),
    "V_d = {V_d} kN > V_Rd,c = {V_Rd} kN an der Stufe.":
        "V_d = {V_d} kN > V_Rd,c = {V_Rd} kN al gradino.",
    "V_d = {V_d} kN ≤ V_Rd,c = {V_Rd} kN an der Stufe.":
        "V_d = {V_d} kN ≤ V_Rd,c = {V_Rd} kN al gradino.",
    (
        "V_d = {v_formatiert} kN {if_v_erfuellt_else} V_Rd,c = {v_rd_c_formatiert} kN am Schnitt "
        "{weg.NAME}."):
        (
            "V_d = {v_formatiert} kN {if_v_erfuellt_else} V_Rd,c = {v_rd_c_formatiert} kN "
            "[Schnitt:al] {weg.NAME}."),
    "Verformungsvermögen": "[Verformungsvermögen:Sg]",
    "Wand {{t}} mm": "[Wand:Sg] {{t}} mm",
    "Wandecke": "[Ecke:Sg] di [Wand:sg]",
    "Widerstand der ersten Betondruckdiagonale":
        "[Widerstand:Sg] della prima [Druckdiagonale:sg] in [Beton:sg]",
    "am Schnitt {weg.NAME}": "[Schnitt:al] {weg.NAME}",
    "aus der Exzentrizität, Gleichung (57)": "[Ausmitte:dal], equazione (57)",
    "ausserhalb der Durchstanzbewehrung": "all’esterno [Durchstanzbewehrung:del]",
    "c, c_v, q_d und die Biegebewehrung gelten jetzt für die {self.beschriftung} – prüfen.":
        "c, c_v, q_d e [Biegebewehrung:il] valgono ora per {self.beschriftung} – verificare.",
    (
        "c_v = {c_v:.0f} mm > {grenze}: die Verankerung der {system.ELEMENT} liegt auf der "
        "Druckseite zu tief, (68) und (70) tragen 30 % weniger (SIA 262:2025, 5.5.3.11). Die "
        "{system.VERANKERUNG} höher setzen, wenn die Überdeckung es zulässt."):
        (
            "c_v = {c_v:.0f} mm > {grenze}: [Verankerung:il] dei {system.ELEMENT} è troppo "
            "profondo sul lato compresso, (68) e (70) portano il 30 % in meno (SIA 262:2025, "
            "5.5.3.11). Collocare i {system.VERANKERUNG} più in alto, se [Betonüberdeckung:il] lo "
            "consente."),
    "der Durchstanzbewehrung": "[Durchstanzbewehrung:del]",
    "der Platte": "[Platte:del]",
    "die Platte": "[Platte:il]",
    (
        "die grösste Querkraft im Nachweisschnitt ohne Durchstanzbewehrung, mit ψ aus derselben "
        "Stützenkraft"):
        (
            "la massima [Querkraft:sg] [Nachweisschnitt:nel] senza [Durchstanzbewehrung:sg], con ψ"
            " dalla stessa forza [Stütze:del]"),
    (
        "die grösste Querkraft im Nachweisschnitt ohne Durchstanzbewehrung; ψ hängt in "
        "{self.stufe.beschriftung} nicht von der Stützenkraft ab"):
        (
            "la massima [Querkraft:sg] [Nachweisschnitt:nel] senza [Durchstanzbewehrung:sg]; per "
            "{self.stufe.beschriftung} ψ non dipende dalla forza [Stütze:del]"),
    "erste Betondruckdiagonale": "prima [Druckdiagonale:sg] in [Beton:sg]",
    (
        "gemessen ab ihrer Oberfläche (SIA 262:2025, Figur 26); über d_v/6 tragen die "
        "{regeln.ELEMENT} 30 % weniger (5.5.3.11)"):
        (
            "misurato dalla sua superficie (SIA 262:2025, figura 26); oltre d_v/6 i "
            "{regeln.ELEMENT} portano il 30 % in meno (5.5.3.11)"),
    (
        "m_sd > m_Rd in {k}: die Biegebewehrung im Stützstreifen genügt nicht – der Biegenachweis "
        "gehört dazu."):
        (
            "m_sd > m_Rd in {k}: [Biegebewehrung:il] [Stützstreifen:nel] non basta – ne fa parte "
            "anche [Nachweis:il] a [Biegung:sg]."),
    "mit Durchstanzbewehrung": "con [Durchstanzbewehrung:sg]",
    "ohne Durchstanzbewehrung": "senza [Durchstanzbewehrung:sg]",
    "um den Stahlpilz": "attorno [Stahlpilz:al]",
    "zur Stütze hin": "verso [Stütze:il]",
    (
        "{bereiche} {n:liegt|liegen} mehr als {weite:g}·d neben der Stütze und den Bereichen um "
        "sie: so weit draussen wird kein Schnitt ohne Durchstanzbewehrung massgebend, in diese "
        "Schnitte {n:geht er|gehen sie} nicht ein – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{bereiche} {n:si trova|si trovano} a più di {weite:g}·d [Stütze:dal] e dalle zone "
            "attorno ad esso: così lontano [Schnitt:nessun] senza [Durchstanzbewehrung:sg] è "
            "determinante, quindi {n:non entra|non entrano} in queste [Schnitt:pl] – per "
            "impostazione, non verificato [Norm:nel]."),
    (
        "{bereiche} {n:liegt|liegen} mehr als {weite:g}·d neben der Stütze: so weit draussen wird "
        "kein Schnitt ohne Durchstanzbewehrung massgebend, in diese Schnitte {n:geht er|gehen sie}"
        " nicht ein – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{bereiche} {n:si trova|si trovano} a più di {weite:g}·d [Stütze:dal]: così lontano "
            "[Schnitt:nessun] senza [Durchstanzbewehrung:sg] è determinante, quindi {n:non "
            "entra|non entrano} in queste [Schnitt:pl] – per impostazione, non verificato "
            "[Norm:nel]."),
    (
        "{innen} ist auf der Gegenseite dicker, reicht aber nicht d_v über die Stütze hinaus: der "
        "Riss um sie endete jenseits der Stufe, wo die Zugbewehrung höher liegt. An der Stütze "
        "gilt darum d der Platte – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{innen} è più spessa sul lato opposto, ma non si estende di d_v oltre [Stütze:il]: "
            "[Riss:il] attorno ad esso terminerebbe oltre il gradino, dove [Zugbewehrung:il] è più"
            " alta. [Stütze:Al] vale quindi d [Platte:del] – per impostazione, non verificato "
            "[Norm:nel]."),
    (
        "{innen} ist auf der Gegenseite dicker, reicht aber nicht d_v über die Stütze hinaus: der "
        "Riss um sie endete jenseits der Stufe, wo die Zugbewehrung höher liegt. An der Stütze "
        "gilt darum d im {wirksam} – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{innen} è più spessa sul lato opposto, ma non si estende di d_v oltre [Stütze:il]: "
            "[Riss:il] attorno ad esso terminerebbe oltre il gradino, dove [Zugbewehrung:il] è più"
            " alta. [Stütze:Al] vale quindi d in {wirksam} – per impostazione, non verificato "
            "[Norm:nel]."),
    "{n} × HDB ⌀{phi:.0f} mit {anzahl} Ankern": "{n} × HDB ⌀{phi:.0f} con {anzahl} pioli",
    "{s.plattenart.last} innerhalb des Nachweisschnitts":
        "{s.plattenart.last} all’interno [Nachweisschnitt:del]",
    "{self.stelle.plattenart.last} innerhalb des Nachweisschnitts":
        "{self.stelle.plattenart.last} all’interno [Nachweisschnitt:del]",
    (
        "{stelle.flaeche.lage.beschriftung}, {stelle.plattenart.beschriftung}, Beton "
        "{stelle.beton.name}"):
        (
            "{stelle.flaeche.lage.beschriftung}, {stelle.plattenart.beschriftung}, [Beton:sg] "
            "{stelle.beton.name}"),
    "{wo} schlägt das Werkzeug noch keine Durchstanzbewehrung vor.":
        "{wo} lo strumento non propone ancora [Durchstanzbewehrung:nessun].",
    (
        "{wo} zählen die {system.LEISTEN} an der Stütze nicht, und eigene schlägt das Werkzeug "
        "dort noch nicht vor."):
        (
            "{wo} i {system.LEISTEN} [Stütze:al] non contano, e lo strumento non ne propone ancora"
            " di propri lì."),
    "Überdeckung der Zugbewehrung {plattenart.zugseite}":
        "[Betonüberdeckung:Sg] [Zugbewehrung:del] {plattenart.zugseite}",
    "Überdeckung {plattenart.zugseite}": "[Betonüberdeckung:Sg] {plattenart.zugseite}",
    "äusseren": "esterno",
    (
        "ψ = {psi_formatiert} ≤ {ROTATION_MINDEST:.3f}: das Verformungsvermögen ist ohne "
        "Durchstanzbewehrung nach Gleichung (67) nicht nachgewiesen – sonst sind die "
        "aufgezwungenen Verformungen nach 4.1.2 zu berücksichtigen (4.3.6.1.2)."):
        (
            "ψ = {psi_formatiert} ≤ {ROTATION_MINDEST:.3f}: senza [Durchstanzbewehrung:sg] "
            "[Verformungsvermögen:il] non è verificata secondo l’equazione (67) – altrimenti "
            "occorre considerare le [Verformung:pl] impresse secondo 4.1.2 (4.3.6.1.2)."),
    "⌀{phi:.0f} statt höchstens ⌀{grenze:.0f}": "⌀{phi:.0f} invece di al massimo ⌀{grenze:.0f}",
    "Anker|durchstanzen": "pioli",
    "durch verschiedene Dicken": "attraverso spessori diversi",
}
