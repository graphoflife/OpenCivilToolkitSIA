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
}
