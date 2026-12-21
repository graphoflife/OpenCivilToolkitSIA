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
    "Breite des Stützstreifens in {k}": "Larghezza [Stützstreifen:del] in {k}",
    "Durchstanzbewehrung an der Stufe von {b.titel}":
        "[Durchstanzbewehrung:Sg] al gradino di {b.titel}",
    (
        "In {self.stufe.beschriftung} hängt ψ nicht von der Stützenkraft ab, V_Rd,c gilt für jede."
        " Hier steht, bis zu welcher Stützenkraft V_d es ohne Durchstanzbewehrung geht: V_d − ΔV ="
        " V_Rd,c."):
        (
            "Per {self.stufe.beschriftung} ψ non dipende dalla forza [Stütze:nel], V_Rd,c vale per"
            " ognuna. Qui è indicato fino a quale forza V_d [Stütze:nel] si può fare a meno "
            "[Durchstanzbewehrung:del]: V_d − ΔV = V_Rd,c."),
    "Querkraft an der Stufe von {b.titel}": "[Querkraft:Sg] al gradino di {b.titel}",
    "Querkraft im Schnitt {weg.NAME}": "[Querkraft:Sg] [Schnitt:nel] {weg.NAME}",
    (
        "Um den Pilz reicht der Beton allein nicht: dazu kommen {n.stelle.system.regeln.LEISTEN}, "
        "bündig an den Pilz, mit den Nachweisen der Durchstanzbewehrung (4.3.6.5.1)."):
        (
            "Attorno [Stahlpilz:al] [Beton:il] da solo non basta: si aggiungono i "
            "{n.stelle.system.regeln.LEISTEN}, a filo [Stahlpilz:del], con [Nachweis:i] "
            "[Durchstanzbewehrung:del] (4.3.6.5.1)."),
    (
        "{b.titel} ist auf der Gegenseite dicker (Figur 24c), reicht aber nicht d_v über die "
        "Stütze hinaus: innerhalb seiner Stufe ist kein Platz für einen eigenen Schnitt. Der "
        "Schnitt um die Stütze rechnet schon mit d {jenseits}."):
        (
            "{b.titel} ha uno spessore maggiore sul lato opposto (figura 24c), ma non si estende "
            "per d_v oltre [Stütze:il]: all’interno del suo gradino non c’è spazio per "
            "[Schnitt:un] propria. [Schnitt:Il] attorno [Stütze:al] calcola già con d {jenseits}."),
    (
        "{b.titel} ist zur Stütze hin dicker, wie ein Stützenkopf (Figur 24a): ausserhalb seiner "
        "Stufe beginnt ein Riss auf der Druckseite {jenseits}. Der Schnitt liegt 0.5·d_v "
        "ausserhalb des Bereichs, um seine konvexe Hülle, mit d_v der dünneren Platte; es gilt der"
        " schwächere Schnitt (4.3.6.2.7)."):
        (
            "{b.titel} ha uno spessore maggiore verso [Stütze:il], come un capitello (figura 24a):"
            " all’esterno del suo gradino inizia [Riss:un] sul lato compresso {jenseits}. "
            "[Schnitt:Il] si trova a 0.5·d_v all’esterno della zona, attorno al suo inviluppo "
            "convesso, con d_v [Platte:del] più sottile; vale [Schnitt:il] più debole (4.3.6.2.7)."),
    (
        "{f.lage.beschriftung} einer {s.plattenart.beschriftung}. Die Querkraft fliesst im Bereich"
        " der gestützten Fläche auf einen Kegel zu; ohne Durchstanzbewehrung trägt ihn der Beton "
        "allein. Wie viel, hängt davon ab, wie stark sich die Platte über der Stütze verdreht: je "
        "grösser die Rotation ψ, desto breiter der kritische Schubriss und desto kleiner k_r."):
        (
            "{f.lage.beschriftung}, {s.plattenart.beschriftung}. [Querkraft:Il] converge verso un "
            "cono nella zona della superficie d’[Auflager:sg]; senza [Durchstanzbewehrung:sg] lo "
            "porta [Beton:il] da solo. Quanto, dipende da quanto ruota [Platte:il] sopra "
            "[Stütze:il]: più grande è [Verdrehung:il] ψ, più larga è [Riss:il] critica a "
            "[Schub:sg] e più piccolo è k_r."),
    (
        "ψ rechnet mit d {wo}: mit der kleinsten statischen Höhe dreht sich die Platte am meisten "
        "– das liegt auf der sicheren Seite. Dasselbe ψ gilt an jedem Schnitt; k_r rechnet je "
        "Schnitt mit dessen d."):
        (
            "ψ si calcola con d {wo}: con [statische Höhe:il] minima [Platte:il] ruota di più – "
            "ciò è a favore di sicurezza. Lo stesso ψ vale per ogni [Schnitt:sg]; k_r si calcola "
            "per ogni [Schnitt:sg] con il suo d."),
    "Kein HALFEN HDB erfüllt alle Bedingungen; gerechnet ist der stärkste Versuch.":
        "Nessun HALFEN HDB soddisfa tutte le condizioni; è calcolato il tentativo più forte.",
    "Kein HALFEN HDB passt in diese Platte.":
        "Nessun HALFEN HDB trova posto in questa [Platte:sg].",
    "Kein ancoPLUS erfüllt alle Bedingungen; gerechnet ist der stärkste Versuch.":
        "Nessun ancoPLUS soddisfa tutte le condizioni; è calcolato il tentativo più forte.",
    "Kein ancoPLUS passt in diese Platte.": "Nessun ancoPLUS trova posto in questa [Platte:sg].",
    "Keine Bügel erfüllen alle Bedingungen; gerechnet ist der stärkste Versuch.":
        (
            "Nessuna disposizione di [Bügel:pl] soddisfa tutte le condizioni; è calcolato il "
            "tentativo più forte."),
    "Keine Bügel passen in diese Platte.":
        "Nessuna disposizione di [Bügel:pl] trova posto in questa [Platte:sg].",
    "an der Stütze": "[Stütze:al]",
    "den Stufen der Bereiche": "ai gradini delle zone",
    "neben der Stütze": "accanto [Stütze:al]",
    "seiner Stufe": "il suo gradino",
    "{bereich} ist zu klein für {leisten} {wo}": "{bereich} è troppo piccolo per {leisten} {wo}",
    "{grund}: mit c_nom Abstand zu {stufe} behält keine {leiste} genug {element}.":
        (
            "{grund}: alla distanza c_nom {stufe}, nessun elemento «{leiste}» conserva abbastanza "
            "{element}."),
    "{wo} ist zu wenig Platz für {leisten}": "{wo} lo spazio non basta per {leisten}",
    "{verankerung} von {seite}": "{verankerung} da {seite}",
    "Kreuz": "Croce",
    "H-Kreuz": "Croce ad H",
    "ZEUS {art} {s} × {s} mm, h = {h} mm": "ZEUS {art} {s} × {s} mm, h = {h} mm",
    "ZEUS {art} {s} × {s} mm, h = {h} mm, g = {g} mm":
        "ZEUS {art} {s} × {s} mm, h = {h} mm, g = {g} mm",
    "Durchstanzen: {name}": "[Durchstanzen:Sg]: {name}",
    "Abstand der Stütze vom Plattenrand": "Distanza [Stütze:del] dal [Plattenrand:sg]",
    "Abstände ab Pilz": "Distanze dal [Stahlpilz:sg]",
    "Abstände ab Stufe": "Distanze dal gradino",
    "Abstände ab Stütze": "Distanze dal [Stütze:sg]",
    (
        "An den Ecken grosser gestützter Flächen ballt sich die Querkraft: von einer geraden "
        "Strecke des Schnitts zählt nur, was höchstens 1.5·d_v von einer Ecke entfernt liegt."):
        (
            "Agli [Ecke:pl] delle grandi superfici sostenute la [Querkraft:sg] si concentra: di un"
            " tratto rettilineo della [Nachweisschnitt:sg] conta solo ciò che dista al massimo "
            "1.5·d_v da [Ecke:un]."),
    "An der Stufe von {b.titel}": "Al gradino di {b.titel}",
    (
        "An der Stufe von {b.titel} reicht der Beton allein nicht: dazu kommen {system.LEISTEN} "
        "ausserhalb des Bereichs. Der Bereich ist ihre gestützte Fläche; sie setzen an seiner "
        "Stufe an wie an einer Stütze und sind so hoch, wie die Platte jenseits dick ist. Es "
        "gelten die Werte des Schnitts an der Stufe – nach Vorgabe, nicht nachgeschlagen."):
        (
            "Al gradino di {b.titel} il [Beton:sg] da solo non basta: si aggiungono "
            "{system.LEISTEN} all’esterno della zona. La zona è la loro superficie sostenuta; "
            "partono dal suo gradino come da [Stütze:un] e sono alti quanto è spessa [Platte:il] "
            "al di là. Valgono i valori della [Nachweisschnitt:sg] al gradino – per impostazione, "
            "non verificato [Norm:nel]."),
    (
        "Angerechnet werden die {system.ELEMENT} zwischen 0.35·d_v und d_v vom Rand der gestützten"
        " Fläche: {vorschlag.anrechenbar} je Leiste."):
        (
            "Sono computati i {system.ELEMENT} tra 0.35·d_v e d_v dal [Rand:sg] della superficie "
            "sostenuta: {vorschlag.anrechenbar} per listello."),
    "Anrechenbare Durchstanzbewehrung": "[Durchstanzbewehrung:Sg] computabile",
    "Ausserhalb der Durchstanzbewehrung": "All’esterno dell’[Durchstanzbewehrung:sg]",
    "Beitrag der Bewehrung": "Contributo dell’[Bewehrung:sg]",
    "Beiwert der Momentenübertragung": "Coefficiente di trasmissione del [Moment:sg]",
    "Beiwert für Bauteilgrösse, Plattenrotation und Grösstkorn":
        (
            "Coefficiente per dimensione dell’[Bauteil:sg], [Verdrehung:sg] [Platte:del] e "
            "[Grösstkorn:sg]"),
    "Beiwert k_r an der Stufe, mit ihrem d": "Coefficiente k_r al gradino, con il suo d",
    "Beiwert k_r {wo}, mit dem d dort": "Coefficiente k_r {wo}, con il d in quel punto",
    "Bemessungswert der Querkraft": "[Bemessungswert:Sg] della [Querkraft:sg]",
    "Bemessungswert der Querkraft im Nachweisschnitt":
        "[Bemessungswert:Sg] della [Querkraft:sg] [Nachweisschnitt:nel]",
    "Beton unter dem Pilz": "[Beton:Sg] sotto il [Stahlpilz:sg]",
    "Biegewiderstand im Stützstreifen in {k}": "[Biegewiderstand:Sg] [Stützstreifen:nel] in {k}",
    "Biegungen": "Piegature",
    "Breite des Randstreifens in {k}: innen die halbe, aussen bis zum zweiten Plattenrand":
        (
            "Larghezza della striscia di [Rand:sg] in {k}: all’interno la metà, all’esterno fino "
            "al secondo [Plattenrand:sg]"),
    "Breite des Stützstreifens": "Larghezza della [Stützstreifen:sg]",
    "Breite des Stützstreifens in {k}, senkrecht zum Rand":
        "Larghezza della [Stützstreifen:sg] in {k}, perpendicolare al [Rand:sg]",
    "Bügelschenkeln": "bracci [Bügel:dei]",
    (
        "Dasselbe gilt an jedem Schnitt, {orte}, je mit seinem ΔV; es gilt die kleinste "
        "Stützenkraft. Massgebend ist hier der Schnitt {wo}."):
        (
            "Lo stesso vale per ogni [Nachweisschnitt:sg], {orte}, ciascuna con il suo ΔV; vale la"
            " minima forza [Stütze:del]. Qui è determinante la [Nachweisschnitt:sg] {wo}."),
    (
        "Der Bereich trägt wie eine grosse gestützte Fläche: von einer Geraden des Schnitts zählt "
        "nur, was höchstens 1.5·d_v von einer Ecke entfernt liegt – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "La zona porta come una grande superficie sostenuta: di una retta della "
            "[Nachweisschnitt:sg] conta solo ciò che dista al massimo 1.5·d_v da [Ecke:un] – per "
            "impostazione, non verificato [Norm:nel]."),
    (
        "Der Schnitt endet am Plattenrand: so ist er kürzer als der geschlossene (Figur 22d). Was "
        "jenseits des Rands läge, zählt nicht."):
        (
            "La [Nachweisschnitt:sg] termina al [Plattenrand:sg]: è quindi più corta di quella "
            "chiusa (figura 22d). Ciò che starebbe oltre il [Rand:sg] non conta."),
    (
        "Der erste {self.ELEMENT} steht 0.35·d_v vom Rand, so nah, wie er noch zählt, der zweite "
        "bei d_v, damit zwei Reihen zählen; danach folgen sie sich im grössten Abstand s_1 nach "
        "Tabelle 21 (nach Vorgabe, nicht nachgeschlagen; 5.5.3.8). Zwei {self.LINIEN} stehen beim "
        "zweiten {self.ELEMENT} höchstens 1.5·d_v auseinander (5.5.3.9)."):
        (
            "Il primo dei {self.ELEMENT} sta a 0.35·d_v dal [Rand:sg], vicino quanto ancora conta,"
            " il secondo a d_v, affinché contino due righe; poi si susseguono alla distanza "
            "massima s_1 secondo la tabella 21 (per impostazione, non verificato [Norm:nel]; "
            "5.5.3.8). Due {self.LINIEN} distano al massimo 1.5·d_v al secondo dei {self.ELEMENT} "
            "(5.5.3.9)."),
    (
        "Der schwächste Schnitt um die Stütze rechnet überall mit demselben d: er läuft nicht "
        "durch verschiedene Dicken, und die Schnitte oben decken ihn."):
        (
            "La [Nachweisschnitt:sg] più debole attorno al [Stütze:sg] calcola ovunque con lo "
            "stesso d: non attraversa spessori diversi, e le [Nachweisschnitt:pl] sopra la "
            "coprono."),
    (
        "Der äussere Schnitt läuft durch Stellen verschiedener Dicke: jedes Stück trägt mit k_r "
        "und d_v,out = d − c_v seiner Stelle, auch wo dort keine {system.ELEMENT} stehen; k_e gilt"
        " für den ganzen Schnitt – nach Vorgabe, nicht nachgeschlagen."):
        (
            "La [Nachweisschnitt:sg] esterna attraversa punti di spessore diverso: ogni tratto "
            "porta con k_r e d_v,out = d − c_v del suo punto, anche dove non ci sono "
            "{system.ELEMENT}; k_e vale per tutta la [Nachweisschnitt:sg] – per impostazione, non "
            "verificato [Norm:nel]."),
    "Der äussere Schnitt läuft im Abstand 0.5·d_v,out um die äussersten {system.ELEMENT}.":
        (
            "La [Nachweisschnitt:sg] esterna corre a distanza 0.5·d_v,out attorno ai "
            "{system.ELEMENT} più esterni."),
    "Dicke im {b.titel}": "Spessore in {b.titel}",
    "Dicke im {b.titel}, Stufe {b.seite.beschriftung}":
        "Spessore in {b.titel}, gradino {b.seite.beschriftung}",
    (
        "Die Abstände sind die der Typen «D» nach dem Gutachten des Herstellers: 0.375·d zum "
        "ersten Anker, bis zum dritten 0.60·d, danach 0.75·d ({quelle}, nach Vorgabe, nicht "
        "nachgeschlagen). Zwei Leisten stehen beim zweiten Anker höchstens 1.5·d_v auseinander "
        "(5.5.3.9)."):
        (
            "Le distanze sono quelle dei tipi «D» secondo la perizia del produttore: 0.375·d fino "
            "al primo piolo, fino al terzo 0.60·d, poi 0.75·d ({quelle}, per impostazione, non "
            "verificato [Norm:nel]). Due listelli distano al massimo 1.5·d_v al secondo piolo "
            "(5.5.3.9)."),
    "Die Bügel umfassen die Biegebewehrung oben und unten und sind dort verankert (5.5.3.10).":
        (
            "Le [Bügel:pl] racchiudono [Biegebewehrung:il] sopra e sotto e vi sono ancorate "
            "(5.5.3.10)."),
    (
        "Die Durchmesser nennt der Hersteller ({quelle}); genommen werden die, die Tabelle 21 "
        "zulässt (5.5.3.12)."):
        (
            "I diametri sono indicati dal produttore ({quelle}); si prendono quelli ammessi dalla "
            "tabella 21 (5.5.3.12)."),
    (
        "Die Enden der Stege sind Ecken der gestützten Fläche: von einer Geraden zwischen ihnen "
        "zählt nur, was höchstens 1.5·d_v von einem Ende entfernt liegt."):
        (
            "Le estremità delle [Steg:pl] sono [Ecke:pl] della superficie sostenuta: di una retta "
            "tra esse conta solo ciò che dista al massimo 1.5·d_v da un’estremità."),
    "Die Näherung für k_e gilt für die gestützte Fläche, an jedem ihrer Schnitte (4.3.6.2.5).":
        (
            "L’[Näherung:sg] per k_e vale per la superficie sostenuta, in ciascuna delle sue "
            "[Nachweisschnitt:pl] (4.3.6.2.5)."),
    (
        "Die Querkraft im Nachweisschnitt um die Stütze, bei der der Schnitt {massgebend.wo} "
        "gerade hält"):
        (
            "La [Querkraft:sg] [Nachweisschnitt:nel] attorno al [Stütze:sg] per cui la "
            "[Nachweisschnitt:sg] {massgebend.wo} regge appena"),
    "Die Stütze steht in keinem Plattenbereich: an ihr gilt d der Platte.":
        (
            "[Stütze:Il] non si trova in alcuna zona della [Platte:sg]: lì vale il d della "
            "[Platte:sg]."),
    (
        "Die festen Werte für k_e gelten nur für Flachdecken mit regelmässigem Stützenraster und "
        "ähnlich langen Feldern, deren Stützen biegesteif an die Platte anschliessen, aber keine "
        "Horizontalkräfte abtragen."):
        (
            "I valori fissi di k_e valgono solo per [Platte:pl] piane con maglia regolare di "
            "[Stütze:pl] e [Feld:pl] di lunghezza simile, i cui [Stütze:pl] sono collegati "
            "rigidamente alla [Platte:sg] ma non trasmettono forze orizzontali."),
    "Die grösste Stützenkraft ohne Durchstanzbewehrung":
        "La massima forza [Stütze:del] senza [Durchstanzbewehrung:sg]",
    "Die halbe Querkraft": "Metà della [Querkraft:sg]",
    "Die kleinere Spannweite": "La [Spannweite:sg] minore",
    (
        "Die {system.ELEMENT} sind aus {system.STAHL}: in (67) und (69) gilt ihre Fliessgrenze, "
        "nicht die der Biegebewehrung (4.3.6.5.4)."):
        (
            "I {system.ELEMENT} sono in {system.STAHL}: in (67) e (69) vale il loro "
            "[Fliessgrenze:sg], non quello dell’[Biegebewehrung:sg] (4.3.6.5.4)."),
    "Durchmesser des flächengleichen Kreises": "Diametro del cerchio di uguale area",
    "Durchstanzbewehrung an der Fliessgrenze": "[Durchstanzbewehrung:Sg] al [Fliessgrenze:sg]",
    "Durchstanzwiderstand an der Stufe": "[Durchstanzwiderstand:Sg] al gradino",
    "Durchstanzwiderstand um den Stahlpilz, ohne Bewehrung":
        "[Durchstanzwiderstand:Sg] attorno al [Stahlpilz:sg], senza [Bewehrung:sg]",
    "Eckstützen": "[Stütze:Pl] d’[Ecke:sg]",
    (
        "Ein Stahlpilz vergrössert die gestützte Fläche. Gewählt ist der kleinste, der zwischen "
        "die Überdeckungen passt – unten {unten:.0f} mm, oben {oben:.0f} mm, die Vorgaben der "
        "Software von AncoTech – und mit dem die Platte ausserhalb hält: {pilz.name} "
        "({produkte.QUELLE_ZEUS}). Seine gestützte Fläche reicht bis an die Enden der Stege "
        "(4.3.6.6.2). Den Widerstand des Pilzes selbst (4.3.6.6.1) bestätigt der Hersteller."):
        (
            "[Stahlpilz:Un] ingrandisce la superficie sostenuta. È scelto il più piccolo che sta "
            "tra i [Betonüberdeckung:pl] – sotto {unten:.0f} mm, sopra {oben:.0f} mm, i valori "
            "predefiniti del software di AncoTech – e con cui [Platte:il] regge all’esterno: "
            "{pilz.name} ({produkte.QUELLE_ZEUS}). La sua superficie sostenuta arriva fino alle "
            "estremità delle [Steg:pl] (4.3.6.6.2). La [Widerstand:sg] del [Stahlpilz:sg] stesso "
            "(4.3.6.6.1) è confermata dal produttore."),
    "Erfüllungsgrad am Schnitt {weg.NAME}":
        "[Erfüllungsgrad:Sg] alla [Nachweisschnitt:sg] {weg.NAME}",
    "Erfüllungsgrad an der Stufe von {b.titel}": "[Erfüllungsgrad:Sg] al gradino di {b.titel}",
    "Erste Betondruckdiagonale": "Prima [Druckdiagonale:sg] in [Beton:sg]",
    "Exzentrizität zum Schwerpunkt des Nachweisschnitts":
        "[Ausmitte:Sg] rispetto al [Schwerpunkt:sg] della [Nachweisschnitt:sg]",
    "Faktor der Norm in Gleichung (70)": "Fattore [Norm:del] nell’equazione (70)",
    "Faktor des Produkts: c_v = {c_v:.0f} mm, d/10 = {d:.0f} mm, d/6 = {d2:.0f} mm":
        "Fattore del prodotto: c_v = {c_v:.0f} mm, d/10 = {d:.0f} mm, d/6 = {d2:.0f} mm",
    "Fläche innerhalb des Nachweisschnitts": "Superficie all’interno della [Nachweisschnitt:sg]",
    "Fläche innerhalb des Schnitts, ohne Aussparungen":
        "Superficie all’interno della [Nachweisschnitt:sg], senza [Aussparung:pl]",
    (
        "Für Bügel gilt in Gleichung (70) die 2 der Norm: mehr lässt 4.3.6.5.9 nur für Systeme zu,"
        " deren gleichwertige Sicherheit Versuche zeigen. Die Obergrenze ist 3.5."):
        (
            "Per le [Bügel:pl] nell’equazione (70) vale il 2 [Norm:del]: 4.3.6.5.9 ammette di più "
            "solo per sistemi la cui sicurezza equivalente è dimostrata da prove. Il limite "
            "superiore è 3.5."),
    (
        "Für HALFEN HDB nennt der Hersteller {produkte.HDB_FAKTOR:g} anstelle der 2 in Gleichung "
        "(70), nach einem Gutachten. Mehr als die 2 lässt 4.3.6.5.9 nur zu, wo Versuche die "
        "Sicherheit zeigen, meist mit strengeren Regeln für die Anordnung; beides stünde im "
        "Gutachten, und es liegt nicht vor. Darum stehen die Anker nach der Norm, und es gilt ihre"
        " 2. Die Obergrenze ist 3.5."):
        (
            "Per HALFEN HDB il produttore indica {produkte.HDB_FAKTOR:g} invece del 2 "
            "nell’equazione (70), sulla base di una perizia. 4.3.6.5.9 ammette più di 2 solo dove "
            "prove dimostrano la sicurezza, per lo più con regole più severe per la disposizione; "
            "entrambe sarebbero nella perizia, che non è disponibile. Perciò i pioli sono disposti"
            " secondo [Norm:il], e vale il suo 2. Il limite superiore è 3.5."),
    (
        "Für diese Platte gibt es kein HALFEN HDB: sie ist zu dünn (d < 140 mm, Tabelle 21), oder "
        "keine Leiste findet Platz."):
        (
            "Per questa [Platte:sg] non c’è HALFEN HDB: è troppo sottile (d < 140 mm, tabella 21),"
            " o nessun listello trova posto."),
    (
        "Für diese Platte gibt es kein ancoPLUS: sie ist zu dünn (d < 160 mm), keine lieferbare "
        "Höhe passt, oder keine Leiste findet Platz."):
        (
            "Per questa [Platte:sg] non c’è ancoPLUS: è troppo sottile (d < 160 mm), nessuna "
            "altezza disponibile va bene, o nessun listello trova posto."),
    (
        "Für diese Platte gibt es keine Bügel: sie ist zu dünn (d < 140 mm, Tabelle 21), oder "
        "keine Linie findet Platz."):
        (
            "Per questa [Platte:sg] non ci sono [Bügel:pl]: è troppo sottile (d < 140 mm, tabella "
            "21), o nessuna linea trova posto."),
    "Grenze der Breite des Stützstreifens am Plattenrand":
        "Limite della larghezza della [Stützstreifen:sg] al [Plattenrand:sg]",
    (
        "Grenze der Breite des Stützstreifens in {r.value} am Plattenrand: zwischen den Linien "
        "unter 45° von den inneren Ecken der Stütze"):
        (
            "Limite della larghezza della [Stützstreifen:sg] in {r.value} al [Plattenrand:sg]: tra"
            " le linee a 45° dagli [Ecke:pl] interni [Stütze:del]"),
    (
        "Hinter einer Aussparung, die näher als 5·d_v am Schnitt liegt, zählt nicht, was zwischen "
        "den beiden Strahlen von der Stützenachse an ihr vorbei liegt."):
        (
            "Dietro [Aussparung:un] più vicino di 5·d_v alla [Nachweisschnitt:sg] non conta ciò "
            "che sta tra i due raggi [Achse:dal] [Stütze:del] che lo sfiorano."),
    "Höhe der Anker: auf eine lieferbare Höhe abgerundet, die auf 5 mm endet":
        (
            "Altezza dei pioli: arrotondata per difetto a un’altezza disponibile che termina con 5"
            " mm"),
    "Höhe der Anker: der Platz zwischen den Überdeckungen, auf 5 mm abgerundet":
        (
            "Altezza dei pioli: lo spazio tra i [Betonüberdeckung:pl], arrotondato per difetto a 5"
            " mm"),
    "Höhe der Bügel: der ganze Platz zwischen den Überdeckungen":
        "Altezza delle [Bügel:pl]: tutto lo spazio tra i [Betonüberdeckung:pl]",
    (
        "Im Schatten einer Aussparung zählt der Nachweisschnitt nicht (Figur 23d) – dort liegt "
        "auch keine Leiste: Bewehrung, die diesen Teil quert, trüge nichts zur gestützten Fläche."):
        (
            "Nell’ombra di [Aussparung:un] la [Nachweisschnitt:sg] non conta (figura 23d) – lì non"
            " c’è nemmeno un listello: [Bewehrung:un] che attraversa questa parte non porterebbe "
            "nulla alla superficie sostenuta."),
    (
        "In (69) gilt dasselbe ψ wie für V_Rd,c an der Stufe: die Drehung der Platte um die "
        "Stütze; d ist das an der Stufe – nach Vorgabe, nicht nachgeschlagen."):
        (
            "In (69) vale lo stesso ψ di V_Rd,c al gradino: la [Verdrehung:sg] della [Platte:sg] "
            "attorno al [Stütze:sg]; d è quello al gradino – per impostazione, non verificato "
            "[Norm:nel]."),
    (
        "In (69) gilt dasselbe ψ wie für V_Rd,c: ψ ist die Drehung der Platte um die Stütze; d ist"
        " das an der Stütze – nach Vorgabe, nicht nachgeschlagen."):
        (
            "In (69) vale lo stesso ψ di V_Rd,c: ψ è la [Verdrehung:sg] della [Platte:sg] attorno "
            "al [Stütze:sg]; d è quello al [Stütze:sg] – per impostazione, non verificato "
            "[Norm:nel]."),
    (
        "In Näherungsstufe 2 wachsen die Momente im Stützstreifen mit der Stützenkraft V_d, mit "
        "ihnen die Plattenrotation ψ, und V_Rd,c sinkt. Gesucht ist V_d mit V_d − ΔV = "
        "V_Rd,c(ψ(V_d)), durch Halbieren zwischen 0 und dem Widerstand bei ψ = 0, auf 1 N genau."):
        (
            "Al livello di [Näherung:sg] 2 [Moment:i] [Stützstreifen:nel] crescono con la forza "
            "[Stütze:del] V_d, e con essi la [Verdrehung:sg] [Platte:del] ψ, mentre V_Rd,c "
            "diminuisce. Si cerca V_d con V_d − ΔV = V_Rd,c(ψ(V_d)), per bisezione tra 0 e la "
            "[Widerstand:sg] a ψ = 0, con precisione di 1 N."),
    "Innenstützen": "[Stütze:Pl] interni",
    (
        "Jenseits reicht {st.jenseits.titel} nicht d_v über die Stufe hinaus: der Riss endet dort,"
        " wo die Zugbewehrung höher liegt – nach Vorgabe, nicht nachgeschlagen."):
        (
            "Oltre il gradino {st.jenseits.titel} non si estende di d_v: la [Riss:sg] termina dove"
            " l’[Zugbewehrung:sg] sta più in alto – per impostazione, non verificato [Norm:nel]."),
    (
        "Keine Leiste läuft über den Plattenrand oder durch eine Aussparung, auch nicht zwischen "
        "zwei {system.ELEMENTEN}; zu beiden hält sie die Überdeckung c_nom, sonst endet sie mit "
        "dem {system.ELEMENT} davor."):
        (
            "Nessun listello supera il [Plattenrand:sg] o attraversa [Aussparung:un], nemmeno tra "
            "due {system.ELEMENTEN}; da entrambi mantiene [Betonüberdeckung:il] c_nom, altrimenti "
            "termina con l’ultimo dei {system.ELEMENT} prima di essi."),
    (
        "Keine Leiste läuft über den Plattenrand, durch eine Aussparung oder über die Stufe eines "
        "Plattenbereichs, auch nicht zwischen zwei {system.ELEMENTEN}; zu allen hält sie die "
        "Überdeckung c_nom, sonst endet sie mit dem {system.ELEMENT} davor – an Stufen nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "Nessun listello supera il [Plattenrand:sg], attraversa [Aussparung:un] o supera il "
            "gradino di una zona della [Platte:sg], nemmeno tra due {system.ELEMENTEN}; da tutti "
            "mantiene [Betonüberdeckung:il] c_nom, altrimenti termina con l’ultimo dei "
            "{system.ELEMENT} prima di essi – ai gradini per impostazione, non verificato "
            "[Norm:nel]."),
    "Kennzahlen – {stelle.name}": "Indicatori – {stelle.name}",
    "Massgebende Plattenrotation: die grössere":
        "[Verdrehung:Sg] determinante [Platte:del]: la maggiore",
    (
        "Mehr als 2·k_r und 3.5 in Gleichung (70) lässt 4.3.6.5.9 nur für Systeme zu, deren "
        "gleichwertige Sicherheit Versuche zeigen. Das Gutachten von ancoPLUS lässt für "
        "Innenstützen und Wandenden 3·k_r zu, wenn die Köpfe auf der Druckseite höchstens d/10 "
        "tief liegen; bei d/6 gilt wieder 2·k_r, dazwischen linear. Für Rand- und Eckstützen "
        "bleibt es bei 2·k_r. Die Obergrenze bleibt 3.5."):
        (
            "4.3.6.5.9 ammette più di 2·k_r e 3.5 nell’equazione (70) solo per sistemi la cui "
            "sicurezza equivalente è dimostrata da prove. La perizia di ancoPLUS ammette 3·k_r per"
            " [Stütze:pl] interni ed estremità di [Wand:sg] se le teste si trovano al massimo a "
            "d/10 di profondità sul lato compresso; a d/6 vale di nuovo 2·k_r, nel mezzo "
            "linearmente. Per [Stütze:pl] di [Rand:sg] e d’[Ecke:sg] resta 2·k_r. Il limite "
            "superiore resta 3.5."),
    "Mittlere statische Höhe der beiden Lagen der Zugbewehrung":
        "[statische Höhe:Sg] media dei due strati dell’[Zugbewehrung:sg]",
    "Mittleres Moment im Stützstreifen in {k}": "[Moment:Sg] medio [Stützstreifen:nel] in {k}",
    "Momentenübertragung": "Trasmissione del [Moment:sg]",
    "Nachweisschnitt im Abstand d_v/2": "[Nachweisschnitt:Sg] a distanza d_v/2",
    "Nachweisschnitt im Abstand d_v/2, soweit er in der Platte liegt":
        "[Nachweisschnitt:Sg] a distanza d_v/2, in quanto si trova nella [Platte:sg]",
    "Nachweisschnitt im Abstand d_v/2: zwei Geraden und zwei Halbkreise":
        "[Nachweisschnitt:Sg] a distanza d_v/2: due rette e due semicerchi",
    "Nachweisschnitt ohne das, was nicht zählt": "[Nachweisschnitt:Sg] senza ciò che non conta",
    "Nachweisschnitt um das Wandende: 1.5·d_v entlang der Wand":
        "[Nachweisschnitt:Sg] attorno all’estremità di [Wand:sg]: 1.5·d_v lungo [Wand:il]",
    "Nachweisschnitt um die Wandecke: je 1.5·d_v entlang der Wände":
        "[Nachweisschnitt:Sg] attorno [Ecke:al] di [Wand:sg]: 1.5·d_v lungo ciascuna [Wand:sg]",
    "Nachweisschnitt, wirksam": "[Nachweisschnitt:Sg], efficace",
    (
        "Neben der Stütze liegt ein Bereich mit eigener Dicke: ein Schnitt um sie kann durch "
        "verschiedene Dicken laufen. Hier steht der schwächste. Jedes Stück zählt mit k_r·d_v "
        "seiner Stelle, und der Schnitt hält 0.5·d_v Abstand zur Stütze und zu Teilen, die auf der"
        " Druckseite weiter vorstehen. Die Norm verlangt, alle möglichen Schnitte zu rechnen "
        "(4.3.6.2.7), regelt diese aber nicht im Einzelnen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "Accanto al [Stütze:sg] si trova una zona di spessore proprio: una "
            "[Nachweisschnitt:sg] attorno a esso può attraversare spessori diversi. Qui è "
            "riportata la più debole. Ogni tratto conta con k_r·d_v del suo punto, e la "
            "[Nachweisschnitt:sg] mantiene una distanza di 0.5·d_v dal [Stütze:sg] e dalle parti "
            "che sporgono di più sul lato compresso. [Norm:Il] richiede di calcolare tutte le "
            "[Nachweisschnitt:pl] possibili (4.3.6.2.7), ma non le regola nel dettaglio – per "
            "impostazione, non verificato [Norm:nel]."),
    (
        "Nicht geprüft: Einzellasten über 0.2·V_d, die näher als 3·d_v am Nachweisschnitt "
        "angreifen, verteilen die Querkraft im Schnitt ungleichmässig; das Werkzeug kennt solche "
        "Lasten nicht (4.3.6.2.3)."):
        (
            "Non verificato: [Einzellast:pl] superiori a 0.2·V_d che agiscono a meno di 3·d_v "
            "dalla [Nachweisschnitt:sg] ripartiscono la [Querkraft:sg] in modo non uniforme lungo "
            "di essa; lo strumento non conosce tali [Last:pl] (4.3.6.2.3)."),
    "Nichts mindert den Schnitt": "Nulla riduce la [Nachweisschnitt:sg]",
    "Näherung für Innenstützen mit grossen Aussparungen in Stützennähe":
        "[Näherung:Sg] per [Stütze:pl] interni con grandi [Aussparung:pl] vicino al [Stütze:sg]",
    "Näherung für {self.lage.mehrzahl}": "[Näherung:Sg] per {self.lage.mehrzahl}",
    "Plattenrotation in {k}": "[Verdrehung:Sg] [Platte:del] in {k}",
    "Platz für die {system.ELEMENT} zwischen den Überdeckungen":
        "Spazio per i {system.ELEMENT} tra i [Betonüberdeckung:pl]",
    "Querkraft ausserhalb": "[Querkraft:Sg] all’esterno",
    "Querkraft für die Bewehrung gegen ihren Beitrag":
        "[Querkraft:Sg] per l’[Bewehrung:sg] a fronte del suo contributo",
    "Querkraft für die Durchstanzbewehrung": "[Querkraft:Sg] per l’[Durchstanzbewehrung:sg]",
    "Querkraft gegen Durchstanzwiderstand":
        "[Querkraft:Sg] a fronte della [Durchstanzwiderstand:sg]",
    "Querkraft gegen den Widerstand am Schnitt {weg.NAME}":
        "[Querkraft:Sg] a fronte della [Widerstand:sg] alla [Nachweisschnitt:sg] {weg.NAME}",
    "Querkraft gegen den Widerstand an der Stufe von {st.bereich.titel}":
        "[Querkraft:Sg] a fronte della [Widerstand:sg] al gradino di {st.bereich.titel}",
    "Querkraft gegen den Widerstand ausserhalb der Bewehrung":
        "[Querkraft:Sg] a fronte della [Widerstand:sg] all’esterno dell’[Bewehrung:sg]",
    "Querkraft gegen den Widerstand um den Stahlpilz":
        "[Querkraft:Sg] a fronte della [Widerstand:sg] attorno al [Stahlpilz:sg]",
    "Querkraft gegen die erste Betondruckdiagonale":
        "[Querkraft:Sg] a fronte della prima [Druckdiagonale:sg] in [Beton:sg]",
    "Querkraft im Nachweisschnitt am Schnittpunkt":
        "[Querkraft:Sg] [Nachweisschnitt:nel] al punto di intersezione",
    "Querkraft im Nachweisschnitt um die Stütze":
        "[Querkraft:Sg] [Nachweisschnitt:nel] attorno al [Stütze:sg]",
    "Querkraft im Nachweisschnitt, so gross wie V_Rd,c":
        "[Querkraft:Sg] [Nachweisschnitt:nel], grande quanto V_Rd,c",
    "Querkraft im Schnitt": "[Querkraft:Sg] [Nachweisschnitt:nel]",
    "Querkraft im Schnitt an der Stufe": "[Querkraft:Sg] [Nachweisschnitt:nel] al gradino",
    "Querkraft im Schnitt um den Stahlpilz":
        "[Querkraft:Sg] [Nachweisschnitt:nel] attorno al [Stahlpilz:sg]",
    "Querkraft im Schnitt {NAME}": "[Querkraft:Sg] [Nachweisschnitt:nel] {NAME}",
    "Querkraft im äusseren Nachweisschnitt": "[Querkraft:Sg] [Nachweisschnitt:nel] esterna",
    "Querkraft um den Stahlpilz": "[Querkraft:Sg] attorno al [Stahlpilz:sg]",
    "Randstützen": "[Stütze:Pl] di [Rand:sg]",
    "Schnitt an der Stufe, soweit er in der Platte liegt":
        "[Nachweisschnitt:Sg] al gradino, in quanto si trova nella [Platte:sg]",
    "Schnitt um den Stahlpilz, soweit er in der Platte liegt":
        "[Nachweisschnitt:Sg] attorno al [Stahlpilz:sg], in quanto si trova nella [Platte:sg]",
    "Spannung in der Durchstanzbewehrung": "[Spannung:Sg] nell’[Durchstanzbewehrung:sg]",
    "Statische Höhe": "[statische Höhe:Sg]",
    "Statische Höhe an der Stufe": "[statische Höhe:Sg] al gradino",
    "Statische Höhe an der Stütze": "[statische Höhe:Sg] al [Stütze:sg]",
    "Statische Höhe der Lage in {k} (aussen)": "[statische Höhe:Sg] dello strato in {k} (esterno)",
    "Statische Höhe der Lage in {k} (innen)": "[statische Höhe:Sg] dello strato in {k} (interno)",
    "Statische Höhe der Lage in {r.value} für die Plattenrotation":
        "[statische Höhe:Sg] dello strato in {r.value} per la [Verdrehung:sg] [Platte:del]",
    "Statische Höhe für die Plattenrotation":
        "[statische Höhe:Sg] per la [Verdrehung:sg] [Platte:del]",
    "Stützenkraft am Schnittpunkt": "Forza [Stütze:del] al punto di intersezione",
    (
        "Um die Stütze schliesst kein Schnitt durch verschiedene Dicken: auf einem Strahl von ihr "
        "hält kein Punkt den Abstand zur Stütze und zu dickeren Teilen."):
        (
            "Nessuna [Nachweisschnitt:sg] attraverso spessori diversi si chiude attorno al "
            "[Stütze:sg]: su un raggio da esso nessun punto mantiene la distanza dal [Stütze:sg] e"
            " dalle parti più spesse."),
    "Verformungsvermögen: die halbe Querkraft gegen die fliessende Bewehrung":
        (
            "[Verformungsvermögen:Sg]: metà della [Querkraft:sg] a fronte dell’[Bewehrung:sg] "
            "snervata"),
    (
        "Von den {anzahl} {system.LEISTEN} queren {vorschlag.zaehlend} den Nachweisschnitt, wo er "
        "zählt: n_L = {vorschlag.zaehlend}."):
        (
            "Dei {anzahl} {system.LEISTEN}, {vorschlag.zaehlend} attraversano la "
            "[Nachweisschnitt:sg] dove conta: n_L = {vorschlag.zaehlend}."),
    (
        "Von einer Geraden zwischen zwei äussersten {system.ELEMENTEN} zählen höchstens "
        "1.5·d_v,out von jedem Ende (Figur 26)."):
        (
            "Di una retta tra due {system.ELEMENTEN} più esterni contano al massimo 1.5·d_v,out da"
            " ciascuna estremità (figura 26)."),
    (
        "Von einer Seite der Stütze zählt nur, was höchstens 1.5·d_v von ihren Ecken liegt, mit "
        "d_v der Stelle – wie um die Stütze."):
        (
            "Di un lato [Stütze:del] conta solo ciò che dista al massimo 1.5·d_v dai suoi "
            "[Ecke:pl], con d_v del punto – come attorno al [Stütze:sg]."),
    (
        "Von einer langen Seite zählt der Nachweisschnitt nur 1.5·d_v von jeder Ecke her (Figur "
        "23a); ebenso zählen nur die {system.LEISTEN}, die ihn dort queren. Die übrigen stehen "
        "trotzdem, denn zwei {system.LEISTEN} stehen höchstens e_max auseinander (5.5.3.9)."):
        (
            "Lungo un lato lungo la [Nachweisschnitt:sg] conta solo per 1.5·d_v da ciascun "
            "[Ecke:sg] (figura 23a); allo stesso modo contano solo i {system.LEISTEN} che la "
            "attraversano lì. Gli altri sono comunque posati, perché due {system.LEISTEN} distano "
            "al massimo e_max (5.5.3.9)."),
    "Vorgeschlagen werden Bügel": "Proposta: [Bügel:pl]",
    "Vorgeschlagen werden Bügel {wo}": "Proposta: [Bügel:pl] {wo}",
    "Vorgeschlagen wird HALFEN HDB von Leviat": "Proposta: HALFEN HDB di Leviat",
    "Vorgeschlagen wird HALFEN HDB von Leviat {wo}": "Proposta: HALFEN HDB di Leviat {wo}",
    "Vorgeschlagen wird ancoPLUS von AncoTech": "Proposta: ancoPLUS di AncoTech",
    "Vorgeschlagen wird ancoPLUS von AncoTech {wo}": "Proposta: ancoPLUS di AncoTech {wo}",
    "Wandecken": "[Ecke:Pl] di [Wand:pl]",
    "Wandenden": "Estremità di [Wand:pl]",
    "Was hinter Aussparungen nicht zählt": "Ciò che non conta dietro i [Aussparung:pl]",
    "Was neben den Ecken nicht zählt": "Ciò che non conta accanto agli [Ecke:pl]",
    "Was vom {schnitt} {wo} zählt": "Ciò che conta della {schnitt} {wo}",
    "Widerstand am Schnitt {weg.NAME}": "[Widerstand:Sg] alla [Nachweisschnitt:sg] {weg.NAME}",
    "Widerstand an der Stufe von {b.titel}": "[Widerstand:Sg] al gradino di {b.titel}",
    "Widerstand ausserhalb": "[Widerstand:Sg] all’esterno",
    "Widerstand der ersten Betondruckdiagonale an der gestützten Fläche":
        "[Widerstand:Sg] della prima [Druckdiagonale:sg] in [Beton:sg] alla superficie sostenuta",
    "Widerstand der ersten Betondruckdiagonale an der gestützten Fläche, um 30 % gemindert":
        (
            "[Widerstand:Sg] della prima [Druckdiagonale:sg] in [Beton:sg] alla superficie "
            "sostenuta, ridotta del 30 %"),
    "Widerstand ohne Durchstanzbewehrung": "[Widerstand:Sg] senza [Durchstanzbewehrung:sg]",
    "Widerstand um den Stahlpilz": "[Widerstand:Sg] attorno al [Stahlpilz:sg]",
    (
        "Wie viel Querkraft der Schnitt um die Stütze ohne Durchstanzbewehrung trägt, gleich "
        "welche Einwirkung es gibt: dort, wo die Querkraft so gross ist wie der Widerstand, den "
        "sie selbst zulässt. Geht die Querkraft eines Nachweises nicht darüber, braucht er keine "
        "Durchstanzbewehrung."):
        (
            "Quanta [Querkraft:sg] porta la [Nachweisschnitt:sg] attorno al [Stütze:sg] senza "
            "[Durchstanzbewehrung:sg], qualunque sia l’[Einwirkung:sg]: là dove la [Querkraft:sg] "
            "è grande quanto la [Widerstand:sg] che essa stessa ammette. Se la [Querkraft:sg] di "
            "[Nachweis:un] non la supera, non serve [Durchstanzbewehrung:sg]."),
    "Wirksame statische Höhe": "[statische Höhe:Sg] efficace",
    "Wirksame statische Höhe an der Stufe": "[statische Höhe:Sg] efficace al gradino",
    "Wirksame statische Höhe bis zur Unterkante des Pilzes":
        "[statische Höhe:Sg] efficace fino al lato inferiore del [Stahlpilz:sg]",
    "Wirksame statische Höhe bis zur Verankerung der {system.ELEMENT}":
        "[statische Höhe:Sg] efficace fino all’[Verankerung:sg] dei {system.ELEMENT}",
    "Wirksame statische Höhe {wo}, bis zur Verankerung auf der Druckseite":
        "[statische Höhe:Sg] efficace {wo}, fino all’[Verankerung:sg] sul lato compresso",
    "Wirksame statische Höhe: die gestützte Fläche reicht nicht in die Platte":
        "[statische Höhe:Sg] efficace: la superficie sostenuta non entra nella [Platte:sg]",
    "Wirksamer Umfang des Nachweisschnitts": "Perimetro efficace della [Nachweisschnitt:sg]",
    "Wirksamer Umfang des Schnitts an der Stufe":
        "Perimetro efficace della [Nachweisschnitt:sg] al gradino",
    "Wirksamer Umfang des Schnitts um den Stahlpilz":
        "Perimetro efficace della [Nachweisschnitt:sg] attorno al [Stahlpilz:sg]",
    "Wirksamer Umfang des äusseren Nachweisschnitts":
        "Perimetro efficace della [Nachweisschnitt:sg] esterna",
    "Wirksamer Umfang {wo}": "Perimetro efficace {wo}",
    "an der Stufe von {bereich.titel}": "al gradino di {bereich.titel}",
    "an der Stufe von {self.bereich.titel}": "al gradino di {self.bereich.titel}",
    "an jeder Stufe": "a ogni gradino",
    "ausserhalb des Stahlpilzes": "all’esterno del [Stahlpilz:sg]",
    (
        "c_v = {c_v:.0f} mm ≤ {grenze}: die {system.ELEMENT} sind auf der Druckseite genügend "
        "verankert (SIA 262:2025, 5.5.3.11)."):
        (
            "c_v = {c_v:.0f} mm ≤ {grenze}: i {system.ELEMENT} sono sufficientemente ancorati sul "
            "lato compresso (SIA 262:2025, 5.5.3.11)."),
    "der Platte ausserhalb der Bereiche": "della [Platte:sg] al di fuori delle zone",
    "die mittleren Momente im Stützstreifen nach den Gleichungen (62) bis (65).":
        "[Moment:i] medi [Stützstreifen:nel] secondo le equazioni da (62) a (65).",
    (
        "e_u ist der Abstand zwischen der Resultierenden der Auflagerkraft – in der Stützenachse, "
        "verschoben um die Exzentrizität e_x, e_y – und dem Schwerpunkt der zählenden Teile des "
        "Nachweisschnitts."):
        (
            "e_u è la distanza tra la risultante della [Auflagerkraft:sg] – [Achse:sul] "
            "[Stütze:del], spostata dell’[Ausmitte:sg] e_x, e_y – e il [Schwerpunkt:sg] delle "
            "parti computate della [Nachweisschnitt:sg]."),
    (
        "für regelmässig gestützte Flachdecken mit 0.5 ≤ l_x/l_y ≤ 2 ohne grosse Umlagerung: "
        "m_sd/m_Rd = 1."):
        (
            "per [Platte:pl] piane sostenute regolarmente con 0.5 ≤ l_x/l_y ≤ 2 senza grande "
            "ridistribuzione: m_sd/m_Rd = 1."),
    "im {bereich.titel}": "in {bereich.titel}",
    "im {hoehe.rotation.titel}, der dünnsten Stelle um die Stütze":
        "in {hoehe.rotation.titel}, il punto più sottile attorno al [Stütze:sg]",
    (
        "k_e nach (57) gilt für jeden Schnitt mit seiner eigenen Fläche und dem Schwerpunkt seiner"
        " zählenden Teile (4.3.6.2.3, 4.3.6.2.4)."):
        (
            "k_e secondo (57) vale per ogni [Nachweisschnitt:sg] con la propria superficie e il "
            "[Schwerpunkt:sg] delle sue parti computate (4.3.6.2.3, 4.3.6.2.4)."),
    (
        "l_min ist hier die kleinere der beiden eingegebenen Spannweiten, je die grössere der "
        "angrenzenden. Ist ein angrenzendes Feld kürzer, gilt seine Spannweite, und b_s wird "
        "kleiner (4.3.6.4.6)."):
        (
            "Qui l_min è la minore delle due [Spannweite:pl] inserite, ciascuna la maggiore di "
            "quelle adiacenti. Se [Feld:un] adiacente è più corta, vale la sua [Spannweite:sg], e "
            "b_s diminuisce (4.3.6.4.6)."),
    (
        "m_sd kommt aus der ganzen Auflagerkraft V_d: Die Momente im Stützstreifen entstehen aus "
        "der ganzen Stützenkraft, wie im Modell des Skripts «Stahlbeton II, 7.4 Platten» (Folie "
        "28). Die Last innerhalb des Nachweisschnitts zieht nur die Querkraft im Nachweis ab "
        "(4.3.6.2.6)."):
        (
            "m_sd deriva dall’intera [Auflagerkraft:sg] V_d: [Moment:i] [Stützstreifen:nel] "
            "nascono dall’intera forza [Stütze:del], come nella dispensa «Stahlbeton II, 7.4 "
            "Platten» (lucido 28). Il [Last:sg] all’interno della [Nachweisschnitt:sg] è dedotto "
            "solo dalla [Querkraft:sg] [Nachweis:nel] (4.3.6.2.6)."),
    (
        "r_s und die mittleren Momente im Stützstreifen aus einer Berechnung nach der "
        "Elastizitätstheorie; in (60) steht 1.2 statt 1.5 als erster Faktor."):
        (
            "r_s e [Moment:i] medi [Stützstreifen:nel] da [Berechnung:un] secondo la teoria "
            "dell’elasticità; in (60) il primo fattore è 1.2 invece di 1.5."),
    "um die Stütze": "attorno al [Stütze:sg]",
    (
        "{b.titel} ist auf der Gegenseite dicker, wie eine Vertiefung (Figur 24c): ein Riss von "
        "der Druckseite endet an der Stufe, an der Zugbewehrung {jenseits}. Der Schnitt liegt "
        "0.5·d_v innerhalb des Bereichs, mit d_v der dünneren Platte; es gilt der schwächere "
        "Schnitt (4.3.6.2.7)."):
        (
            "{b.titel} è più spessa sul lato opposto, come un incavo (figura 24c): [Riss:un] dal "
            "lato compresso termina al gradino, all’[Zugbewehrung:sg] {jenseits}. La "
            "[Nachweisschnitt:sg] si trova 0.5·d_v all’interno della zona, con d_v della "
            "[Platte:sg] più sottile; vale la [Nachweisschnitt:sg] più debole (4.3.6.2.7)."),
    (
        "{kopf}: {name} aus {stahl}, {h_A} mm hoch, in Linien vom Rand der gestützten Fläche "
        "{abstaende} mm."):
        (
            "{kopf}: {name} in {stahl}, alti {h_A} mm, in linee dal [Rand:sg] della superficie "
            "sostenuta {abstaende} mm."),
    (
        "{kopf}: {name} – Anker ⌀{phi:.0f} aus {stahl} mit h_A = {h_A} mm, vom Rand der gestützten"
        " Fläche {abstaende} mm."):
        (
            "{kopf}: {name} – pioli ⌀{phi:.0f} in {stahl} con h_A = {h_A} mm, dal [Rand:sg] della "
            "superficie sostenuta {abstaende} mm."),
    (
        "{kopf}: {name}, aus {stahl} mit h_A = {h_A} mm, vom Rand der gestützten Fläche "
        "{abstaende} mm."):
        (
            "{kopf}: {name}, in {stahl} con h_A = {h_A} mm, dal [Rand:sg] della superficie "
            "sostenuta {abstaende} mm."),
    "{last} innerhalb des Schnitts an der Stufe":
        "{last} all’interno della [Nachweisschnitt:sg] al gradino",
    "{last} innerhalb des Schnitts {NAME}": "{last} all’interno della [Nachweisschnitt:sg] {NAME}",
    "{linien} Bügelschenkel ⌀{phi:.0f}": "{linien} bracci [Bügel:dei] ⌀{phi:.0f}",
    "{n.stelle.plattenart.last} innerhalb des Schnitts um den Stahlpilz":
        (
            "{n.stelle.plattenart.last} all’interno della [Nachweisschnitt:sg] attorno al "
            "[Stahlpilz:sg]"),
    "{n.stelle.plattenart.last} innerhalb des äusseren Schnitts":
        "{n.stelle.plattenart.last} all’interno della [Nachweisschnitt:sg] esterna",
    "{titel}, im {b.titel}: d der Platte, um den Unterschied der Dicke verschoben":
        "{titel}, in {b.titel}: d della [Platte:sg], spostato della differenza di spessore",
    "{titel}: die Summe der Stellen": "{titel}: la somma dei punti",
    "{titel}: die der Platte": "{titel}: quella della [Platte:sg]",
    "{titel}: keine Flächenlast abgezogen": "{titel}: nessun [Flächenlast:sg] dedotto",
    "Äusserer Nachweisschnitt, soweit er in der Platte liegt":
        "[Nachweisschnitt:Sg] esterna, in quanto si trova nella [Platte:sg]",
    "äusseren Schnitt": "[Nachweisschnitt:sg] esterna",
    "AncoTech, Gutachten Muttoni / Fernández Ruiz 2007 (07-A05-R1c) und Preisliste ancoPLUS":
        "AncoTech, perizia Muttoni / Fernández Ruiz 2007 (07-A05-R1c) e listino prezzi ancoPLUS",
    "AncoTech, Preisliste ZEUS 12.2018": "AncoTech, listino prezzi ZEUS 12.2018",
    "{b.titel} ist {mehr:.0f} mm dicker als {wo} um ihn.":
        "{b.titel} è più spessa di {mehr:.0f} mm in confronto con {wo} attorno a essa.",
    "{b.titel} ist {weniger:.0f} mm dünner als {wo} um ihn.":
        "{b.titel} è più sottile di {weniger:.0f} mm in confronto con {wo} attorno a essa.",
    "oben|platte": "superiore",
    "unten|platte": "inferiore",
    "in x": "in x",
    "in y": "in y",
    (
        "Die Biegebewehrung in {k} ist zu stark für diese Platte: Die Druckzone wäre x = {x} mm "
        "hoch bei d = {d} mm, und es bliebe kein Biegewiderstand. Die Platte dicker machen oder "
        "weniger Bewehrung wählen."):
        (
            "[Biegebewehrung:il] in {k} è troppo forte per questa [Platte:sg]: [Druckzone:il] "
            "sarebbe alta x = {x} mm con d = {d} mm, e non resterebbe nulla per "
            "[Biegewiderstand:il]. Scegliere una [Platte:sg] più spessa o meno [Bewehrung:sg]."),
}
