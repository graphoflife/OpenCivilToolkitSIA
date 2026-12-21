# Die Sätze aus opencivil/durchstanzen/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abmessung der Stütze": "Dimension [Stütze:du]",
    "Abmessung der Stütze in x": "Dimension [Stütze:du] en x",
    "Abmessung der Stütze in y": "Dimension [Stütze:du] en y",
    "Abmessung in x": "Dimension en x",
    "Abmessung in y": "Dimension en y",
    "Abstand der Verankerung der Durchstanzbewehrung von der Druckseite, {plattenart.druckseite}":
        (
            "Distance de [Verankerung:le] [Durchstanzbewehrung:du] à la face comprimée, "
            "{plattenart.druckseite}"),
    "Abstand vom linken Plattenrand": "Distance [Plattenrand:au] gauche",
    "Abstand vom linken Rand": "Distance [Rand:au] gauche",
    "Abstand vom unteren Plattenrand": "Distance [Plattenrand:au] inférieur",
    "Abstand vom unteren Rand": "Distance [Rand:au] inférieur",
    "Abstand zum Momentennullpunkt in x": "Distance au point de [Moment:sg] nul en x",
    "Abstand zum Momentennullpunkt in y": "Distance au point de [Moment:sg] nul en y",
    "Abstand zum Momentennullpunkt in {k}": "Distance au point de [Moment:sg] nul en {k}",
    "Abstand zum Momentennullpunkt in {k}: am Plattenrand mindestens 2/3 · b_sr":
        "Distance au point de [Moment:sg] nul en {k} : [Plattenrand:au] au moins 2/3 · b_sr",
    (
        "An {f.lage.mehrzahl} rechnet das Werkzeug Plattenbereiche noch nicht: "
        "{aufgezaehlt_b_titel_for_b} gehen nicht ein."):
        (
            "Pour {f.lage.mehrzahl}, l’outil ne calcule pas encore de zones de [Platte:sg] : "
            "{aufgezaehlt_b_titel_for_b} ne sont pas prises en compte."),
    "Angaben zur Durchstanzstelle": "Données du point de [Durchstanzen:sg]",
    "Ankerköpfe": "Têtes des goujons",
    "Ankern": "goujons",
    (
        "Auch kein ZEUS-Stahlpilz reicht, der in diese Platte passt. Eine grössere Stütze, eine "
        "dickere Platte oder ein besserer Beton."):
        (
            "[Stahlpilz:Aucun] ZEUS compatible avec cette [Platte:sg] ne suffit non plus. "
            "[Stütze:Un] plus grande, [Platte:un] plus épaisse ou [Beton:un] de meilleure qualité."),
    "Auflagerkraft": "[Auflagerkraft:Sg]",
    (
        "Bei d = {d:.0f} mm lässt Tabelle 21 weniger zu, als das Produkt vorsieht: {zu_viel} (SIA "
        "262:2025, 5.5.3.8, 5.5.3.12). Ob das Gutachten des Herstellers das deckt (4.3.6.5.6), ist"
        " zu prüfen."):
        (
            "Pour d = {d:.0f} mm, le tableau 21 admet moins que ce que prévoit le produit : "
            "{zu_viel} (SIA 262:2025, 5.5.3.8, 5.5.3.12). Il faut vérifier si l’expertise du "
            "fabricant le couvre (4.3.6.5.6)."),
    "Beitrag der Durchstanzbewehrung": "Contribution de [Durchstanzbewehrung:le]",
    "Beitrag der Durchstanzbewehrung, um 30 % gemindert":
        "Contribution de [Durchstanzbewehrung:le], réduite de 30 %",
    "Beiwert": "Coefficient",
    "Bemessungswert der Auflagerkraft": "[Bemessungswert:Sg] [Auflagerkraft:du]",
    "Bemessungswert, abgezogen innerhalb des Nachweisschnitts":
        "[Bemessungswert:Sg], déduite à l’intérieur de [Nachweisschnitt:le]",
    "Bereich {self.name}": "Zone {self.name}",
    "Betondruckdiagonale": "[Druckdiagonale:Sg] [Beton:de]",
    "Bewehrung in {k} je Meter": "[Bewehrung:Sg] en {k} par mètre",
    "Biegebewehrung": "[Biegebewehrung:Sg]",
    "Bodenplatte": "Radier",
    "Bodenpressung": "Pression [Boden:du]",
    "Bügelschenkel": "Branches [Bügel:de]",
    "Die Stufe liegt auf der Seite der Stütze, wie ein Stützenkopf":
        "Le ressaut se trouve du côté de [Stütze:le], comme un chapiteau",
    "Die Stufe liegt gegenüber der Stütze, wie eine Vertiefung":
        "Le ressaut se trouve à l’opposé de [Stütze:le], comme un creux",
    (
        "Die erste Betondruckdiagonale an der gestützten Fläche bricht vor der Bewehrung: mehr "
        "Durchstanzbewehrung hilft nicht."):
        (
            "La première [Druckdiagonale:sg] [Beton:de] à la surface appuyée cède avant "
            "[Bewehrung:le] : davantage [Durchstanzbewehrung:de] n’aide pas."),
    "Doppelkreuz": "Double croix",
    "Druckzonenhöhe in {k}, je Meter": "[Druckzonenhöhe:Sg] en {k}, par mètre",
    "Durchmesser der Stütze": "Diamètre [Stütze:du]",
    "Durchstanzbewehrung": "[Durchstanzbewehrung:Sg]",
    "Durchstanzen – {stelle.name}": "[Durchstanzen:Sg] – {stelle.name}",
    "Durchstanzstelle": "Point de [Durchstanzen:sg]",
    "Durchstanzwiderstand": "[Durchstanzwiderstand:Sg]",
    "Durchstanzwiderstand am Schnitt {NAME}": "[Durchstanzwiderstand:Sg] dans [Schnitt:le] {NAME}",
    "Durchstanzwiderstand am Schnittpunkt": "[Durchstanzwiderstand:Sg] au point d’intersection",
    "Durchstanzwiderstand im äusseren Nachweisschnitt":
        "[Durchstanzwiderstand:Sg] dans [Nachweisschnitt:le] extérieure",
    "Durchstanzwiderstand ohne Durchstanzbewehrung":
        "[Durchstanzwiderstand:Sg] sans [Durchstanzbewehrung:sg]",
    "Durchstanzwiderstand {wo}": "[Durchstanzwiderstand:Sg] {wo}",
    "Eckstütze": "[Stütze:Sg] [Ecke:de]",
    "Eigengewicht und Nutzlast": "[Eigengewicht:Sg] et [Nutzlast:sg]",
    "Erfüllungsgrad Durchstanzen ohne Durchstanzbewehrung":
        "[Erfüllungsgrad:Sg], [Durchstanzen:sg] sans [Durchstanzbewehrung:sg]",
    "Erfüllungsgrad Verformungsvermögen": "[Erfüllungsgrad:Sg], [Verformungsvermögen:sg]",
    "Erfüllungsgrad ausserhalb der Durchstanzbewehrung oder des Stahlpilzes":
        "[Erfüllungsgrad:Sg] à l’extérieur de [Durchstanzbewehrung:le] ou de [Stahlpilz:le]",
    "Erfüllungsgrad der Durchstanzbewehrung": "[Erfüllungsgrad:Sg] [Durchstanzbewehrung:du]",
    "Erfüllungsgrad erste Betondruckdiagonale":
        "[Erfüllungsgrad:Sg], première [Druckdiagonale:sg] [Beton:de]",
    "Erfüllungsgrad {was} {wo}": "[Erfüllungsgrad:Sg] {was} {wo}",
    "Exzentrizität der Auflagerkraft": "[Ausmitte:Sg] de [Auflagerkraft:le]",
    "Exzentrizität der Auflagerkraft in x": "[Ausmitte:Sg] de [Auflagerkraft:le] en x",
    "Exzentrizität der Auflagerkraft in y": "[Ausmitte:Sg] de [Auflagerkraft:le] en y",
    "Figur 24a": "Figure 24a",
    "Figur 24c": "Figure 24c",
    "Flächenlast im Nachweisschnitt: {plattenart.last}":
        "[Flächenlast:Sg] dans [Nachweisschnitt:le] : {plattenart.last}",
    "Für {f.lage.mehrzahl} schlägt das Werkzeug noch keine Durchstanzbewehrung vor.":
        "Pour {f.lage.mehrzahl}, l’outil ne propose pas encore [Durchstanzbewehrung:de].",
    (
        "Für {s.flaeche.lage.mehrzahl} nennt 4.3.6.4.7 keine Momente im Stützstreifen: gerechnet "
        "wie in {stufe.beschriftung}, mit m_sd/m_Rd = 1."):
        (
            "Pour {s.flaeche.lage.mehrzahl}, 4.3.6.4.7 ne donne [Moment:aucun] dans "
            "[Stützstreifen:le] : calculé comme pour {stufe.beschriftung}, avec m_sd/m_Rd = 1."),
    "Gegenseite": "Côté opposé",
    "Gestützte Fläche": "Surface d’[Auflager:sg]",
    "Grösstkorn": "[Grösstkorn:Sg]",
    "Innenstütze": "[Stütze:Sg] intérieure",
    "Köpfe": "Têtes",
    "Leiste": "Rail",
    "Leisten": "Rails",
    (
        "Mit Plattenbereichen sucht das Werkzeug noch keinen Stahlpilz. Eine grössere Stütze, ein "
        "dickerer Bereich um sie oder ein besserer Beton."):
        (
            "Avec des zones de [Platte:sg], l’outil ne cherche pas encore [Stahlpilz:de]. "
            "[Stütze:Un] plus grande, une zone plus épaisse autour d’elle ou [Beton:un] meilleur."),
    "Mittleres Moment im Stützstreifen, x": "[Moment:Sg] moyen dans [Stützstreifen:le], x",
    "Mittleres Moment im Stützstreifen, y": "[Moment:Sg] moyen dans [Stützstreifen:le], y",
    "Moment im Stützstreifen in x": "[Moment:Sg] dans [Stützstreifen:le] en x",
    "Moment im Stützstreifen in y": "[Moment:Sg] dans [Stützstreifen:le] en y",
    "Momentennullpunkt in x": "Point de [Moment:sg] nul en x",
    "Momentennullpunkt in y": "Point de [Moment:sg] nul en y",
    "Nachweisschnitt": "[Nachweisschnitt:Sg]",
    "Näherung nach 4.3.6.2.5": "[Näherung:Sg] selon 4.3.6.2.5",
    "Näherungsstufe {self.value}": "Niveau d’[Näherung:sg] {self.value}",
    (
        "Ohne Durchstanzbewehrung, die Bedingung (67) erfüllt, braucht es eine Sicherung gegen "
        "Totaleinsturz nach 4.3.6.7 (4.3.6.1.3)."):
        (
            "Sans [Durchstanzbewehrung:sg] satisfaisant à la condition (67), une sécurité contre "
            "l’effondrement total selon 4.3.6.7 est nécessaire (4.3.6.1.3)."),
    "Ovalstütze": "[Stütze:Sg] ovale",
    "Plattenrotation": "[Verdrehung:Sg] [Platte:du]",
    "Randstütze": "[Stütze:Sg] de [Rand:sg]",
    "Rechteckstütze": "[Stütze:Sg] rectangulaire",
    "Reihen {s_1:.0f} mm statt höchstens {grenze:.0f} mm auseinander":
        "Rangées espacées de {s_1:.0f} mm au lieu de {grenze:.0f} mm au plus",
    "Rundstütze": "[Stütze:Sg] circulaire",
    "Schnitt {NAME}": "[Schnitt:Sg] {NAME}",
    "Schnitt {NAME}, soweit er in der Platte liegt":
        "[Schnitt:Sg] {NAME}, pour la partie située dans [Platte:le]",
    "Schnitt {weg.NAME}": "[Schnitt:Sg] {weg.NAME}",
    "Spannweite in x": "[Spannweite:Sg] en x",
    "Spannweite in y": "[Spannweite:Sg] en y",
    "Stababstand in x": "[Teilung:Sg] en x",
    "Stababstand in y": "[Teilung:Sg] en y",
    "Stabdurchmesser in x": "[Stabdurchmesser:Sg] en x",
    "Stabdurchmesser in y": "[Stabdurchmesser:Sg] en y",
    "Stahlpilz": "[Stahlpilz:Sg]",
    (
        "Stahlpilze sind im Katalog nur für Innenstützen. Eine grössere Stütze, eine dickere "
        "Platte oder ein besserer Beton."):
        (
            "Le catalogue ne contient [Stahlpilz:des] que pour [Stütze:les] intérieures. "
            "[Stütze:Un] plus grande, [Platte:un] plus épaisse ou [Beton:un] meilleur."),
    "V_d = {V_d} kN > V_Rd,c = {V_Rd} kN an der Stufe.":
        "V_d = {V_d} kN > V_Rd,c = {V_Rd} kN au ressaut.",
    "V_d = {V_d} kN ≤ V_Rd,c = {V_Rd} kN an der Stufe.":
        "V_d = {V_d} kN ≤ V_Rd,c = {V_Rd} kN au ressaut.",
    (
        "V_d = {v_formatiert} kN {if_v_erfuellt_else} V_Rd,c = {v_rd_c_formatiert} kN am Schnitt "
        "{weg.NAME}."):
        (
            "V_d = {v_formatiert} kN {if_v_erfuellt_else} V_Rd,c = {v_rd_c_formatiert} kN à "
            "[Schnitt:le] {weg.NAME}."),
    "Verformungsvermögen": "[Verformungsvermögen:Sg]",
    "Wand {{t}} mm": "[Wand:Sg] {{t}} mm",
    "Wandecke": "[Ecke:Sg] de [Wand:sg]",
    "Widerstand der ersten Betondruckdiagonale":
        "[Widerstand:Sg] de la première [Druckdiagonale:sg] en [Beton:sg]",
    "am Schnitt {weg.NAME}": "à [Schnitt:le] {weg.NAME}",
    "aus der Exzentrizität, Gleichung (57)": "à partir de [Ausmitte:le], équation (57)",
    "ausserhalb der Durchstanzbewehrung": "en dehors de [Durchstanzbewehrung:le]",
    "c, c_v, q_d und die Biegebewehrung gelten jetzt für die {self.beschriftung} – prüfen.":
        (
            "c, c_v, q_d et [Biegebewehrung:le] valent maintenant pour {self.beschriftung} – à "
            "vérifier."),
    (
        "c_v = {c_v:.0f} mm > {grenze}: die Verankerung der {system.ELEMENT} liegt auf der "
        "Druckseite zu tief, (68) und (70) tragen 30 % weniger (SIA 262:2025, 5.5.3.11). Die "
        "{system.VERANKERUNG} höher setzen, wenn die Überdeckung es zulässt."):
        (
            "c_v = {c_v:.0f} mm > {grenze} : [Verankerung:le] des {system.ELEMENT} se trouve trop "
            "profond du côté comprimé, (68) et (70) reprennent 30 % de moins (SIA 262:2025, "
            "5.5.3.11). Placer les {system.VERANKERUNG} plus haut si [Betonüberdeckung:le] le "
            "permet."),
    "der Durchstanzbewehrung": "[Durchstanzbewehrung:du]",
    "der Platte": "[Platte:du]",
    "die Platte": "[Platte:le]",
    (
        "die grösste Querkraft im Nachweisschnitt ohne Durchstanzbewehrung, mit ψ aus derselben "
        "Stützenkraft"):
        (
            "le plus grand [Querkraft:sg] dans [Nachweisschnitt:le] sans [Durchstanzbewehrung:sg],"
            " avec ψ issu de la même force dans [Stütze:le]"),
    (
        "die grösste Querkraft im Nachweisschnitt ohne Durchstanzbewehrung; ψ hängt in "
        "{self.stufe.beschriftung} nicht von der Stützenkraft ab"):
        (
            "le plus grand [Querkraft:sg] dans [Nachweisschnitt:le] sans "
            "[Durchstanzbewehrung:sg] ; pour {self.stufe.beschriftung}, ψ ne dépend pas de la "
            "force dans [Stütze:le]"),
    "erste Betondruckdiagonale": "première [Druckdiagonale:sg] en [Beton:sg]",
    (
        "gemessen ab ihrer Oberfläche (SIA 262:2025, Figur 26); über d_v/6 tragen die "
        "{regeln.ELEMENT} 30 % weniger (5.5.3.11)"):
        (
            "mesuré depuis sa surface (SIA 262:2025, figure 26) ; au-delà de d_v/6, les "
            "{regeln.ELEMENT} reprennent 30 % de moins (5.5.3.11)"),
    (
        "m_sd > m_Rd in {k}: die Biegebewehrung im Stützstreifen genügt nicht – der Biegenachweis "
        "gehört dazu."):
        (
            "m_sd > m_Rd en {k} : [Biegebewehrung:le] dans [Stützstreifen:le] ne suffit pas – "
            "[Nachweis:le] à [Biegung:le] en fait partie."),
    "mit Durchstanzbewehrung": "avec [Durchstanzbewehrung:sg]",
    "ohne Durchstanzbewehrung": "sans [Durchstanzbewehrung:sg]",
    "um den Stahlpilz": "autour de [Stahlpilz:le]",
    "zur Stütze hin": "vers [Stütze:le]",
    (
        "{bereiche} {n:liegt|liegen} mehr als {weite:g}·d neben der Stütze und den Bereichen um "
        "sie: so weit draussen wird kein Schnitt ohne Durchstanzbewehrung massgebend, in diese "
        "Schnitte {n:geht er|gehen sie} nicht ein – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{bereiche} {n:se trouve|se trouvent} à plus de {weite:g}·d de [Stütze:le] et des "
            "zones qui l’entourent : aussi loin, [Schnitt:aucun] sans [Durchstanzbewehrung:sg] "
            "n’est déterminante, {n:elle n’entre|elles n’entrent} donc pas dans ces [Schnitt:pl] –"
            " par défaut, non vérifié dans [Norm:le]."),
    (
        "{bereiche} {n:liegt|liegen} mehr als {weite:g}·d neben der Stütze: so weit draussen wird "
        "kein Schnitt ohne Durchstanzbewehrung massgebend, in diese Schnitte {n:geht er|gehen sie}"
        " nicht ein – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{bereiche} {n:se trouve|se trouvent} à plus de {weite:g}·d de [Stütze:le] : aussi "
            "loin, [Schnitt:aucun] sans [Durchstanzbewehrung:sg] n’est déterminante, {n:elle "
            "n’entre|elles n’entrent} donc pas dans ces [Schnitt:pl] – par défaut, non vérifié "
            "dans [Norm:le]."),
    (
        "{innen} ist auf der Gegenseite dicker, reicht aber nicht d_v über die Stütze hinaus: der "
        "Riss um sie endete jenseits der Stufe, wo die Zugbewehrung höher liegt. An der Stütze "
        "gilt darum d der Platte – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{innen} est plus épaisse du côté opposé, mais ne dépasse pas [Stütze:le] de d_v : "
            "[Riss:le] autour d’elle se terminerait au-delà du ressaut, là où [Zugbewehrung:le] "
            "est plus haute. Au droit de [Stütze:le], on prend donc le d [Platte:du] – par défaut,"
            " non vérifié dans [Norm:le]."),
    (
        "{innen} ist auf der Gegenseite dicker, reicht aber nicht d_v über die Stütze hinaus: der "
        "Riss um sie endete jenseits der Stufe, wo die Zugbewehrung höher liegt. An der Stütze "
        "gilt darum d im {wirksam} – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{innen} est plus épaisse du côté opposé, mais ne dépasse pas [Stütze:le] de d_v : "
            "[Riss:le] autour d’elle se terminerait au-delà du ressaut, là où [Zugbewehrung:le] "
            "est plus haute. Au droit de [Stütze:le], on prend donc le d de {wirksam} – par "
            "défaut, non vérifié dans [Norm:le]."),
    "{n} × HDB ⌀{phi:.0f} mit {anzahl} Ankern": "{n} × HDB ⌀{phi:.0f} à {anzahl} goujons",
    "{s.plattenart.last} innerhalb des Nachweisschnitts":
        "{s.plattenart.last} à l’intérieur de [Nachweisschnitt:le]",
    "{self.stelle.plattenart.last} innerhalb des Nachweisschnitts":
        "{self.stelle.plattenart.last} à l’intérieur de [Nachweisschnitt:le]",
    (
        "{stelle.flaeche.lage.beschriftung}, {stelle.plattenart.beschriftung}, Beton "
        "{stelle.beton.name}"):
        (
            "{stelle.flaeche.lage.beschriftung}, {stelle.plattenart.beschriftung}, [Beton:sg] "
            "{stelle.beton.name}"),
    "{wo} schlägt das Werkzeug noch keine Durchstanzbewehrung vor.":
        "{wo}, l’outil ne propose pas encore [Durchstanzbewehrung:de].",
    (
        "{wo} zählen die {system.LEISTEN} an der Stütze nicht, und eigene schlägt das Werkzeug "
        "dort noch nicht vor."):
        (
            "{wo}, les {system.LEISTEN} à [Stütze:le] ne comptent pas, et l’outil n’en propose pas"
            " encore d’autres à cet endroit."),
    "Überdeckung der Zugbewehrung {plattenart.zugseite}":
        "[Betonüberdeckung:Sg] [Zugbewehrung:du] {plattenart.zugseite}",
    "Überdeckung {plattenart.zugseite}": "[Betonüberdeckung:Sg] {plattenart.zugseite}",
    "äusseren": "extérieure",
    (
        "ψ = {psi_formatiert} ≤ {ROTATION_MINDEST:.3f}: das Verformungsvermögen ist ohne "
        "Durchstanzbewehrung nach Gleichung (67) nicht nachgewiesen – sonst sind die "
        "aufgezwungenen Verformungen nach 4.1.2 zu berücksichtigen (4.3.6.1.2)."):
        (
            "ψ = {psi_formatiert} ≤ {ROTATION_MINDEST:.3f} : sans [Durchstanzbewehrung:sg], "
            "[Verformungsvermögen:le] n’est pas vérifiée selon l’équation (67) – sinon, il faut "
            "tenir compte [Zwängung:des] selon 4.1.2 (4.3.6.1.2)."),
    "⌀{phi:.0f} statt höchstens ⌀{grenze:.0f}": "⌀{phi:.0f} au lieu de ⌀{grenze:.0f} au plus",
    "Anker|durchstanzen": "goujons",
    "durch verschiedene Dicken": "à travers des épaisseurs différentes",
    "Breite des Stützstreifens in {k}": "Largeur [Stützstreifen:du] en {k}",
    "Durchstanzbewehrung an der Stufe von {b.titel}":
        "[Durchstanzbewehrung:Sg] au ressaut de {b.titel}",
    (
        "In {self.stufe.beschriftung} hängt ψ nicht von der Stützenkraft ab, V_Rd,c gilt für jede."
        " Hier steht, bis zu welcher Stützenkraft V_d es ohne Durchstanzbewehrung geht: V_d − ΔV ="
        " V_Rd,c."):
        (
            "Pour {self.stufe.beschriftung}, ψ ne dépend pas de la force dans [Stütze:le], V_Rd,c "
            "vaut pour toutes. On indique ici jusqu’à quelle force V_d dans [Stütze:le] on peut se"
            " passer [Durchstanzbewehrung:de] : V_d − ΔV = V_Rd,c."),
    "Querkraft an der Stufe von {b.titel}": "[Querkraft:Sg] au ressaut de {b.titel}",
    "Querkraft im Schnitt {weg.NAME}": "[Querkraft:Sg] dans [Schnitt:le] {weg.NAME}",
    (
        "Um den Pilz reicht der Beton allein nicht: dazu kommen {n.stelle.system.regeln.LEISTEN}, "
        "bündig an den Pilz, mit den Nachweisen der Durchstanzbewehrung (4.3.6.5.1)."):
        (
            "Autour de [Stahlpilz:le], [Beton:le] seul ne suffit pas : s’y ajoutent les "
            "{n.stelle.system.regeln.LEISTEN}, posés contre [Stahlpilz:le], avec [Nachweis:les] "
            "[Durchstanzbewehrung:de] (4.3.6.5.1)."),
    (
        "{b.titel} ist auf der Gegenseite dicker (Figur 24c), reicht aber nicht d_v über die "
        "Stütze hinaus: innerhalb seiner Stufe ist kein Platz für einen eigenen Schnitt. Der "
        "Schnitt um die Stütze rechnet schon mit d {jenseits}."):
        (
            "{b.titel} a une épaisseur plus grande du côté opposé (figure 24c), mais ne dépasse "
            "pas [Stütze:le] de d_v : à l’intérieur de son ressaut, il n’y a pas de place pour "
            "[Schnitt:un] propre. [Schnitt:Le] autour de [Stütze:le] calcule déjà avec d "
            "{jenseits}."),
    (
        "{b.titel} ist zur Stütze hin dicker, wie ein Stützenkopf (Figur 24a): ausserhalb seiner "
        "Stufe beginnt ein Riss auf der Druckseite {jenseits}. Der Schnitt liegt 0.5·d_v "
        "ausserhalb des Bereichs, um seine konvexe Hülle, mit d_v der dünneren Platte; es gilt der"
        " schwächere Schnitt (4.3.6.2.7)."):
        (
            "{b.titel} a une épaisseur plus grande vers [Stütze:le], comme un chapiteau (figure "
            "24a) : à l’extérieur de son ressaut, [Riss:un] s’amorce sur la face comprimée "
            "{jenseits}. [Schnitt:Le] se trouve à 0.5·d_v à l’extérieur de la zone, autour de son "
            "enveloppe convexe, avec d_v de [Platte:le] plus mince ; [Schnitt:le] la plus faible "
            "est déterminante (4.3.6.2.7)."),
    (
        "{f.lage.beschriftung} einer {s.plattenart.beschriftung}. Die Querkraft fliesst im Bereich"
        " der gestützten Fläche auf einen Kegel zu; ohne Durchstanzbewehrung trägt ihn der Beton "
        "allein. Wie viel, hängt davon ab, wie stark sich die Platte über der Stütze verdreht: je "
        "grösser die Rotation ψ, desto breiter der kritische Schubriss und desto kleiner k_r."):
        (
            "{f.lage.beschriftung}, {s.plattenart.beschriftung}. [Querkraft:Le] converge vers un "
            "cône dans la région de la surface d’[Auflager:sg] ; sans [Durchstanzbewehrung:sg], "
            "[Beton:le] le reprend seul. La part reprise dépend de combien [Platte:le] tourne "
            "au-dessus de [Stütze:le] : plus [Verdrehung:le] ψ est grande, plus [Riss:le] critique"
            " [Schub:de] est large et plus k_r est petit."),
    (
        "ψ rechnet mit d {wo}: mit der kleinsten statischen Höhe dreht sich die Platte am meisten "
        "– das liegt auf der sicheren Seite. Dasselbe ψ gilt an jedem Schnitt; k_r rechnet je "
        "Schnitt mit dessen d."):
        (
            "ψ est calculé avec d {wo} : avec [statische Höhe:le] la plus petite, [Platte:le] "
            "tourne le plus – c’est du côté de la sécurité. Le même ψ vaut pour chaque "
            "[Schnitt:sg] ; k_r est calculé pour chaque [Schnitt:sg] avec son d."),
    "Kein HALFEN HDB erfüllt alle Bedingungen; gerechnet ist der stärkste Versuch.":
        "Aucun HALFEN HDB ne remplit toutes les conditions ; on retient l’essai le plus fort.",
    "Kein HALFEN HDB passt in diese Platte.":
        "Aucun HALFEN HDB ne trouve place dans cette [Platte:sg].",
    "Kein ancoPLUS erfüllt alle Bedingungen; gerechnet ist der stärkste Versuch.":
        "Aucun ancoPLUS ne remplit toutes les conditions ; on retient l’essai le plus fort.",
    "Kein ancoPLUS passt in diese Platte.":
        "Aucun ancoPLUS ne trouve place dans cette [Platte:sg].",
    "Keine Bügel erfüllen alle Bedingungen; gerechnet ist der stärkste Versuch.":
        (
            "Aucune disposition [Bügel:de] ne remplit toutes les conditions ; on retient l’essai "
            "le plus fort."),
    "Keine Bügel passen in diese Platte.":
        "Aucune disposition [Bügel:de] ne trouve place dans cette [Platte:sg].",
    "an der Stütze": "à [Stütze:le]",
    "den Stufen der Bereiche": "aux paliers des zones",
    "neben der Stütze": "à côté [Stütze:du]",
    "seiner Stufe": "son palier",
    "{bereich} ist zu klein für {leisten} {wo}": "{bereich} est trop petit pour des {leisten} {wo}",
    "{grund}: mit c_nom Abstand zu {stufe} behält keine {leiste} genug {element}.":
        (
            "{grund} : à la distance c_nom {stufe}, aucun élément « {leiste} » ne garde assez de "
            "{element}."),
    "{wo} ist zu wenig Platz für {leisten}": "{wo}, la place manque pour des {leisten}",
    "{verankerung} von {seite}": "{verankerung} depuis le {seite}",
    "Kreuz": "Croix",
    "H-Kreuz": "Croix en H",
    "ZEUS {art} {s} × {s} mm, h = {h} mm": "ZEUS {art} {s} × {s} mm, h = {h} mm",
    "ZEUS {art} {s} × {s} mm, h = {h} mm, g = {g} mm":
        "ZEUS {art} {s} × {s} mm, h = {h} mm, g = {g} mm",
    "Durchstanzen: {name}": "[Durchstanzen:Sg] : {name}",
    "Abstand der Stütze vom Plattenrand": "Distance de [Stütze:le] au [Plattenrand:sg]",
    "Abstände ab Pilz": "Distances depuis [Stahlpilz:le]",
    "Abstände ab Stufe": "Distances depuis le ressaut",
    "Abstände ab Stütze": "Distances depuis [Stütze:le]",
    (
        "An den Ecken grosser gestützter Flächen ballt sich die Querkraft: von einer geraden "
        "Strecke des Schnitts zählt nur, was höchstens 1.5·d_v von einer Ecke entfernt liegt."):
        (
            "Aux [Ecke:pl] des grandes surfaces appuyées, [Querkraft:le] se concentre : d’un "
            "segment droit de la [Nachweisschnitt:sg], seule compte la partie située à au plus "
            "1.5·d_v d’[Ecke:un]."),
    "An der Stufe von {b.titel}": "Au ressaut de {b.titel}",
    (
        "An der Stufe von {b.titel} reicht der Beton allein nicht: dazu kommen {system.LEISTEN} "
        "ausserhalb des Bereichs. Der Bereich ist ihre gestützte Fläche; sie setzen an seiner "
        "Stufe an wie an einer Stütze und sind so hoch, wie die Platte jenseits dick ist. Es "
        "gelten die Werte des Schnitts an der Stufe – nach Vorgabe, nicht nachgeschlagen."):
        (
            "Au ressaut de {b.titel}, le [Beton:sg] seul ne suffit pas : des {system.LEISTEN} s’y "
            "ajoutent à l’extérieur de la zone. La zone est leur surface appuyée ; ils partent de "
            "son ressaut comme d’[Stütze:un] et sont aussi hauts que [Platte:le] au-delà est "
            "épaisse. Les valeurs de la [Nachweisschnitt:sg] au ressaut s’appliquent – par défaut,"
            " non vérifié dans [Norm:le]."),
    (
        "Angerechnet werden die {system.ELEMENT} zwischen 0.35·d_v und d_v vom Rand der gestützten"
        " Fläche: {vorschlag.anrechenbar} je Leiste."):
        (
            "Sont pris en compte les {system.ELEMENT} situés entre 0.35·d_v et d_v du [Rand:sg] de"
            " la surface appuyée : {vorschlag.anrechenbar} par rail."),
    "Anrechenbare Durchstanzbewehrung": "[Durchstanzbewehrung:Sg] prise en compte",
    "Ausserhalb der Durchstanzbewehrung": "À l’extérieur de l’[Durchstanzbewehrung:sg]",
    "Beitrag der Bewehrung": "Contribution de l’[Bewehrung:sg]",
    "Beiwert der Momentenübertragung": "Coefficient de transmission du [Moment:sg]",
    "Beiwert für Bauteilgrösse, Plattenrotation und Grösstkorn":
        (
            "Coefficient pour la taille de l’[Bauteil:sg], la [Verdrehung:sg] [Platte:du] et le "
            "[Grösstkorn:sg]"),
    "Beiwert k_r an der Stufe, mit ihrem d": "Coefficient k_r au ressaut, avec son d",
    "Beiwert k_r {wo}, mit dem d dort": "Coefficient k_r {wo}, avec le d à cet endroit",
    "Bemessungswert der Querkraft": "[Bemessungswert:Sg] [Querkraft:du]",
    "Bemessungswert der Querkraft im Nachweisschnitt":
        "[Bemessungswert:Sg] [Querkraft:du] dans la [Nachweisschnitt:sg]",
    "Beton unter dem Pilz": "[Beton:Sg] sous la [Stahlpilz:sg]",
    "Biegewiderstand im Stützstreifen in {k}":
        "[Biegewiderstand:Sg] dans [Stützstreifen:le] en {k}",
    "Biegungen": "Coudes",
    "Breite des Randstreifens in {k}: innen die halbe, aussen bis zum zweiten Plattenrand":
        (
            "Largeur de la bande de [Rand:sg] en {k} : la moitié à l’intérieur, à l’extérieur "
            "jusqu’au second [Plattenrand:sg]"),
    "Breite des Stützstreifens": "Largeur de la [Stützstreifen:sg]",
    "Breite des Stützstreifens in {k}, senkrecht zum Rand":
        "Largeur de la [Stützstreifen:sg] en {k}, perpendiculaire au [Rand:sg]",
    "Bügelschenkeln": "branches [Bügel:de]",
    (
        "Dasselbe gilt an jedem Schnitt, {orte}, je mit seinem ΔV; es gilt die kleinste "
        "Stützenkraft. Massgebend ist hier der Schnitt {wo}."):
        (
            "Il en va de même pour chaque [Nachweisschnitt:sg], {orte}, chacune avec son ΔV ; la "
            "plus petite force dans [Stütze:le] s’applique. Ici, la [Nachweisschnitt:sg] {wo} est "
            "déterminante."),
    (
        "Der Bereich trägt wie eine grosse gestützte Fläche: von einer Geraden des Schnitts zählt "
        "nur, was höchstens 1.5·d_v von einer Ecke entfernt liegt – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "La zone porte comme une grande surface appuyée : d’une droite de la "
            "[Nachweisschnitt:sg], seule compte la partie située à au plus 1.5·d_v d’[Ecke:un] – "
            "par défaut, non vérifié dans [Norm:le]."),
    (
        "Der Schnitt endet am Plattenrand: so ist er kürzer als der geschlossene (Figur 22d). Was "
        "jenseits des Rands läge, zählt nicht."):
        (
            "La [Nachweisschnitt:sg] s’arrête au [Plattenrand:sg] : elle est ainsi plus courte que"
            " la fermée (figure 22d). Ce qui se trouverait au-delà du [Rand:sg] ne compte pas."),
    (
        "Der erste {self.ELEMENT} steht 0.35·d_v vom Rand, so nah, wie er noch zählt, der zweite "
        "bei d_v, damit zwei Reihen zählen; danach folgen sie sich im grössten Abstand s_1 nach "
        "Tabelle 21 (nach Vorgabe, nicht nachgeschlagen; 5.5.3.8). Zwei {self.LINIEN} stehen beim "
        "zweiten {self.ELEMENT} höchstens 1.5·d_v auseinander (5.5.3.9)."):
        (
            "Le premier des {self.ELEMENT} se trouve à 0.35·d_v du [Rand:sg], aussi près qu’il "
            "compte encore, le deuxième à d_v, afin que deux rangées comptent ; ensuite ils se "
            "suivent à l’espacement maximal s_1 selon le tableau 21 (par défaut, non vérifié dans "
            "[Norm:le] ; 5.5.3.8). Deux {self.LINIEN} sont distants d’au plus 1.5·d_v au deuxième "
            "des {self.ELEMENT} (5.5.3.9)."),
    (
        "Der schwächste Schnitt um die Stütze rechnet überall mit demselben d: er läuft nicht "
        "durch verschiedene Dicken, und die Schnitte oben decken ihn."):
        (
            "La [Nachweisschnitt:sg] la plus faible autour de [Stütze:le] calcule partout avec le "
            "même d : elle ne traverse pas d’épaisseurs différentes, et les [Nachweisschnitt:pl] "
            "ci-dessus la couvrent."),
    (
        "Der äussere Schnitt läuft durch Stellen verschiedener Dicke: jedes Stück trägt mit k_r "
        "und d_v,out = d − c_v seiner Stelle, auch wo dort keine {system.ELEMENT} stehen; k_e gilt"
        " für den ganzen Schnitt – nach Vorgabe, nicht nachgeschlagen."):
        (
            "La [Nachweisschnitt:sg] extérieure traverse des endroits d’épaisseurs différentes : "
            "chaque morceau porte avec k_r et d_v,out = d − c_v de son endroit, même là où il n’y "
            "a pas de {system.ELEMENT} ; k_e vaut pour toute la [Nachweisschnitt:sg] – par défaut,"
            " non vérifié dans [Norm:le]."),
    "Der äussere Schnitt läuft im Abstand 0.5·d_v,out um die äussersten {system.ELEMENT}.":
        (
            "La [Nachweisschnitt:sg] extérieure passe à la distance 0.5·d_v,out autour des "
            "{system.ELEMENT} les plus extérieurs."),
    "Dicke im {b.titel}": "Épaisseur dans {b.titel}",
    "Dicke im {b.titel}, Stufe {b.seite.beschriftung}":
        "Épaisseur dans {b.titel}, ressaut {b.seite.beschriftung}",
    (
        "Die Abstände sind die der Typen «D» nach dem Gutachten des Herstellers: 0.375·d zum "
        "ersten Anker, bis zum dritten 0.60·d, danach 0.75·d ({quelle}, nach Vorgabe, nicht "
        "nachgeschlagen). Zwei Leisten stehen beim zweiten Anker höchstens 1.5·d_v auseinander "
        "(5.5.3.9)."):
        (
            "Les distances sont celles des types « D » selon l’expertise du fabricant : 0.375·d "
            "jusqu’au premier goujon, jusqu’au troisième 0.60·d, ensuite 0.75·d ({quelle}, par "
            "défaut, non vérifié dans [Norm:le]). Deux rails sont distants d’au plus 1.5·d_v au "
            "deuxième goujon (5.5.3.9)."),
    "Die Bügel umfassen die Biegebewehrung oben und unten und sind dort verankert (5.5.3.10).":
        (
            "[Bügel:Les] entourent [Biegebewehrung:le] en haut et en bas et y sont ancrés "
            "(5.5.3.10)."),
    (
        "Die Durchmesser nennt der Hersteller ({quelle}); genommen werden die, die Tabelle 21 "
        "zulässt (5.5.3.12)."):
        (
            "Les diamètres sont indiqués par le fabricant ({quelle}) ; on retient ceux qu’admet le"
            " tableau 21 (5.5.3.12)."),
    (
        "Die Enden der Stege sind Ecken der gestützten Fläche: von einer Geraden zwischen ihnen "
        "zählt nur, was höchstens 1.5·d_v von einem Ende entfernt liegt."):
        (
            "Les extrémités des [Steg:pl] sont des [Ecke:pl] de la surface appuyée : d’une droite "
            "entre elles, seule compte la partie située à au plus 1.5·d_v d’une extrémité."),
    "Die Näherung für k_e gilt für die gestützte Fläche, an jedem ihrer Schnitte (4.3.6.2.5).":
        (
            "L’[Näherung:sg] pour k_e vaut pour la surface appuyée, à chacune de ses "
            "[Nachweisschnitt:pl] (4.3.6.2.5)."),
    (
        "Die Querkraft im Nachweisschnitt um die Stütze, bei der der Schnitt {massgebend.wo} "
        "gerade hält"):
        (
            "[Querkraft:Le] dans la [Nachweisschnitt:sg] autour de [Stütze:le] pour lequel la "
            "[Nachweisschnitt:sg] {massgebend.wo} tient tout juste"),
    "Die Stütze steht in keinem Plattenbereich: an ihr gilt d der Platte.":
        (
            "[Stütze:Le] ne se trouve dans aucune zone de la [Platte:sg] : le d de la [Platte:sg] "
            "s’y applique."),
    (
        "Die festen Werte für k_e gelten nur für Flachdecken mit regelmässigem Stützenraster und "
        "ähnlich langen Feldern, deren Stützen biegesteif an die Platte anschliessen, aber keine "
        "Horizontalkräfte abtragen."):
        (
            "Les valeurs fixes de k_e ne valent que pour des [Platte:pl] plates à trame de "
            "[Stütze:pl] régulière et [Feld:pl] de longueurs semblables, dont [Stütze:les] sont "
            "liées rigidement à [Platte:le] mais ne reprennent pas de forces horizontales."),
    "Die grösste Stützenkraft ohne Durchstanzbewehrung":
        "La plus grande force dans [Stütze:le] sans [Durchstanzbewehrung:sg]",
    "Die halbe Querkraft": "La moitié de l’[Querkraft:sg]",
    "Die kleinere Spannweite": "La plus petite [Spannweite:sg]",
    (
        "Die {system.ELEMENT} sind aus {system.STAHL}: in (67) und (69) gilt ihre Fliessgrenze, "
        "nicht die der Biegebewehrung (4.3.6.5.4)."):
        (
            "Les {system.ELEMENT} sont en {system.STAHL} : dans (67) et (69), c’est leur "
            "[Fliessgrenze:sg] qui s’applique, pas celle de l’[Biegebewehrung:sg] (4.3.6.5.4)."),
    "Durchmesser des flächengleichen Kreises": "Diamètre du cercle de même aire",
    "Durchstanzbewehrung an der Fliessgrenze": "[Durchstanzbewehrung:Sg] à la [Fliessgrenze:sg]",
    "Durchstanzwiderstand an der Stufe": "[Durchstanzwiderstand:Sg] au ressaut",
    "Durchstanzwiderstand um den Stahlpilz, ohne Bewehrung":
        "[Durchstanzwiderstand:Sg] autour de la [Stahlpilz:sg], sans [Bewehrung:sg]",
    "Eckstützen": "[Stütze:Pl] d’[Ecke:sg]",
    (
        "Ein Stahlpilz vergrössert die gestützte Fläche. Gewählt ist der kleinste, der zwischen "
        "die Überdeckungen passt – unten {unten:.0f} mm, oben {oben:.0f} mm, die Vorgaben der "
        "Software von AncoTech – und mit dem die Platte ausserhalb hält: {pilz.name} "
        "({produkte.QUELLE_ZEUS}). Seine gestützte Fläche reicht bis an die Enden der Stege "
        "(4.3.6.6.2). Den Widerstand des Pilzes selbst (4.3.6.6.1) bestätigt der Hersteller."):
        (
            "[Stahlpilz:Un] agrandit la surface appuyée. On choisit la plus petite qui trouve "
            "place entre les [Betonüberdeckung:pl] – en bas {unten:.0f} mm, en haut {oben:.0f} mm,"
            " les valeurs par défaut du logiciel d’AncoTech – et avec laquelle [Platte:le] tient à"
            " l’extérieur : {pilz.name} ({produkte.QUELLE_ZEUS}). Sa surface appuyée s’étend "
            "jusqu’aux extrémités des [Steg:pl] (4.3.6.6.2). La [Widerstand:sg] de la "
            "[Stahlpilz:sg] elle-même (4.3.6.6.1) est confirmée par le fabricant."),
    "Erfüllungsgrad am Schnitt {weg.NAME}":
        "[Erfüllungsgrad:Sg] à la [Nachweisschnitt:sg] {weg.NAME}",
    "Erfüllungsgrad an der Stufe von {b.titel}": "[Erfüllungsgrad:Sg] au ressaut de {b.titel}",
    "Erste Betondruckdiagonale": "Première [Druckdiagonale:sg] en [Beton:sg]",
    "Exzentrizität zum Schwerpunkt des Nachweisschnitts":
        "[Ausmitte:Sg] relative au [Schwerpunkt:sg] de la [Nachweisschnitt:sg]",
    "Faktor der Norm in Gleichung (70)": "Facteur de [Norm:le] dans l’équation (70)",
    "Faktor des Produkts: c_v = {c_v:.0f} mm, d/10 = {d:.0f} mm, d/6 = {d2:.0f} mm":
        "Facteur du produit : c_v = {c_v:.0f} mm, d/10 = {d:.0f} mm, d/6 = {d2:.0f} mm",
    "Fläche innerhalb des Nachweisschnitts": "Surface à l’intérieur de la [Nachweisschnitt:sg]",
    "Fläche innerhalb des Schnitts, ohne Aussparungen":
        "Surface à l’intérieur de la [Nachweisschnitt:sg], sans [Aussparung:pl]",
    (
        "Für Bügel gilt in Gleichung (70) die 2 der Norm: mehr lässt 4.3.6.5.9 nur für Systeme zu,"
        " deren gleichwertige Sicherheit Versuche zeigen. Die Obergrenze ist 3.5."):
        (
            "Pour [Bügel:les], le 2 de [Norm:le] s’applique dans l’équation (70) : 4.3.6.5.9 "
            "n’admet davantage que pour des systèmes dont des essais montrent une sécurité "
            "équivalente. La limite supérieure est 3.5."),
    (
        "Für HALFEN HDB nennt der Hersteller {produkte.HDB_FAKTOR:g} anstelle der 2 in Gleichung "
        "(70), nach einem Gutachten. Mehr als die 2 lässt 4.3.6.5.9 nur zu, wo Versuche die "
        "Sicherheit zeigen, meist mit strengeren Regeln für die Anordnung; beides stünde im "
        "Gutachten, und es liegt nicht vor. Darum stehen die Anker nach der Norm, und es gilt ihre"
        " 2. Die Obergrenze ist 3.5."):
        (
            "Pour HALFEN HDB, le fabricant indique {produkte.HDB_FAKTOR:g} au lieu du 2 dans "
            "l’équation (70), sur la base d’une expertise. 4.3.6.5.9 n’admet plus que 2 que là où "
            "des essais montrent la sécurité, le plus souvent avec des règles de disposition plus "
            "strictes ; les deux figureraient dans l’expertise, qui n’est pas disponible. Les "
            "goujons sont donc disposés selon [Norm:le], et son 2 s’applique. La limite supérieure"
            " est 3.5."),
    (
        "Für diese Platte gibt es kein HALFEN HDB: sie ist zu dünn (d < 140 mm, Tabelle 21), oder "
        "keine Leiste findet Platz."):
        (
            "Il n’y a pas de HALFEN HDB pour cette [Platte:sg] : elle est trop mince (d < 140 mm, "
            "tableau 21), ou aucun rail ne trouve place."),
    (
        "Für diese Platte gibt es kein ancoPLUS: sie ist zu dünn (d < 160 mm), keine lieferbare "
        "Höhe passt, oder keine Leiste findet Platz."):
        (
            "Il n’y a pas d’ancoPLUS pour cette [Platte:sg] : elle est trop mince (d < 160 mm), "
            "aucune hauteur disponible ne convient, ou aucun rail ne trouve place."),
    (
        "Für diese Platte gibt es keine Bügel: sie ist zu dünn (d < 140 mm, Tabelle 21), oder "
        "keine Linie findet Platz."):
        (
            "Il n’y a pas d’[Bügel:pl] pour cette [Platte:sg] : elle est trop mince (d < 140 mm, "
            "tableau 21), ou aucune ligne ne trouve place."),
    "Grenze der Breite des Stützstreifens am Plattenrand":
        "Limite de la largeur de la [Stützstreifen:sg] au [Plattenrand:sg]",
    (
        "Grenze der Breite des Stützstreifens in {r.value} am Plattenrand: zwischen den Linien "
        "unter 45° von den inneren Ecken der Stütze"):
        (
            "Limite de la largeur de la [Stützstreifen:sg] en {r.value} au [Plattenrand:sg] : "
            "entre les lignes à 45° partant des [Ecke:pl] intérieurs de [Stütze:le]"),
    (
        "Hinter einer Aussparung, die näher als 5·d_v am Schnitt liegt, zählt nicht, was zwischen "
        "den beiden Strahlen von der Stützenachse an ihr vorbei liegt."):
        (
            "Derrière [Aussparung:un] situé à moins de 5·d_v de la [Nachweisschnitt:sg], ce qui se"
            " trouve entre les deux rayons issus [Achse:du] [Stütze:du] qui le frôlent ne compte "
            "pas."),
    "Höhe der Anker: auf eine lieferbare Höhe abgerundet, die auf 5 mm endet":
        (
            "Hauteur des goujons : arrondie vers le bas à une hauteur disponible se terminant par "
            "5 mm"),
    "Höhe der Anker: der Platz zwischen den Überdeckungen, auf 5 mm abgerundet":
        (
            "Hauteur des goujons : l’espace entre les [Betonüberdeckung:pl], arrondi vers le bas à"
            " 5 mm"),
    "Höhe der Bügel: der ganze Platz zwischen den Überdeckungen":
        "Hauteur des [Bügel:pl] : tout l’espace entre les [Betonüberdeckung:pl]",
    (
        "Im Schatten einer Aussparung zählt der Nachweisschnitt nicht (Figur 23d) – dort liegt "
        "auch keine Leiste: Bewehrung, die diesen Teil quert, trüge nichts zur gestützten Fläche."):
        (
            "Dans l’ombre d’[Aussparung:un], la [Nachweisschnitt:sg] ne compte pas (figure 23d) – "
            "aucun rail n’y est posé non plus : de l’[Bewehrung:sg] traversant cette partie ne "
            "porterait rien vers la surface appuyée."),
    (
        "In (69) gilt dasselbe ψ wie für V_Rd,c an der Stufe: die Drehung der Platte um die "
        "Stütze; d ist das an der Stufe – nach Vorgabe, nicht nachgeschlagen."):
        (
            "Dans (69), le même ψ que pour V_Rd,c au ressaut s’applique : la [Verdrehung:sg] de la"
            " [Platte:sg] autour de [Stütze:le] ; d est celui au ressaut – par défaut, non vérifié"
            " dans [Norm:le]."),
    (
        "In (69) gilt dasselbe ψ wie für V_Rd,c: ψ ist die Drehung der Platte um die Stütze; d ist"
        " das an der Stütze – nach Vorgabe, nicht nachgeschlagen."):
        (
            "Dans (69), le même ψ que pour V_Rd,c s’applique : ψ est la [Verdrehung:sg] de la "
            "[Platte:sg] autour de [Stütze:le] ; d est celui à [Stütze:le] – par défaut, non "
            "vérifié dans [Norm:le]."),
    (
        "In Näherungsstufe 2 wachsen die Momente im Stützstreifen mit der Stützenkraft V_d, mit "
        "ihnen die Plattenrotation ψ, und V_Rd,c sinkt. Gesucht ist V_d mit V_d − ΔV = "
        "V_Rd,c(ψ(V_d)), durch Halbieren zwischen 0 und dem Widerstand bei ψ = 0, auf 1 N genau."):
        (
            "Au niveau d’[Näherung:sg] 2, [Moment:les] dans [Stützstreifen:le] croissent avec la "
            "force dans [Stütze:le] V_d, et avec eux la [Verdrehung:sg] [Platte:du] ψ, tandis que "
            "V_Rd,c diminue. On cherche V_d avec V_d − ΔV = V_Rd,c(ψ(V_d)), par dichotomie entre 0"
            " et la [Widerstand:sg] pour ψ = 0, à 1 N près."),
    "Innenstützen": "[Stütze:Pl] intérieures",
    (
        "Jenseits reicht {st.jenseits.titel} nicht d_v über die Stufe hinaus: der Riss endet dort,"
        " wo die Zugbewehrung höher liegt – nach Vorgabe, nicht nachgeschlagen."):
        (
            "Au-delà du ressaut, {st.jenseits.titel} ne s’étend pas de d_v : la [Riss:sg] s’arrête"
            " là où l’[Zugbewehrung:sg] est plus haute – par défaut, non vérifié dans [Norm:le]."),
    (
        "Keine Leiste läuft über den Plattenrand oder durch eine Aussparung, auch nicht zwischen "
        "zwei {system.ELEMENTEN}; zu beiden hält sie die Überdeckung c_nom, sonst endet sie mit "
        "dem {system.ELEMENT} davor."):
        (
            "Aucun rail ne passe par-dessus le [Plattenrand:sg] ou à travers [Aussparung:un], pas "
            "même entre deux {system.ELEMENTEN} ; il garde [Betonüberdeckung:le] c_nom envers les "
            "deux, sinon il se termine avec le dernier des {system.ELEMENT} avant eux."),
    (
        "Keine Leiste läuft über den Plattenrand, durch eine Aussparung oder über die Stufe eines "
        "Plattenbereichs, auch nicht zwischen zwei {system.ELEMENTEN}; zu allen hält sie die "
        "Überdeckung c_nom, sonst endet sie mit dem {system.ELEMENT} davor – an Stufen nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "Aucun rail ne passe par-dessus le [Plattenrand:sg], à travers [Aussparung:un] ou "
            "par-dessus le ressaut d’une zone de la [Platte:sg], pas même entre deux "
            "{system.ELEMENTEN} ; il garde [Betonüberdeckung:le] c_nom envers tous, sinon il se "
            "termine avec le dernier des {system.ELEMENT} avant eux – aux ressauts par défaut, non"
            " vérifié dans [Norm:le]."),
    "Kennzahlen – {stelle.name}": "Indicateurs – {stelle.name}",
    "Massgebende Plattenrotation: die grössere":
        "[Verdrehung:Sg] déterminante [Platte:du] : la plus grande",
    (
        "Mehr als 2·k_r und 3.5 in Gleichung (70) lässt 4.3.6.5.9 nur für Systeme zu, deren "
        "gleichwertige Sicherheit Versuche zeigen. Das Gutachten von ancoPLUS lässt für "
        "Innenstützen und Wandenden 3·k_r zu, wenn die Köpfe auf der Druckseite höchstens d/10 "
        "tief liegen; bei d/6 gilt wieder 2·k_r, dazwischen linear. Für Rand- und Eckstützen "
        "bleibt es bei 2·k_r. Die Obergrenze bleibt 3.5."):
        (
            "4.3.6.5.9 n’admet plus que 2·k_r et 3.5 dans l’équation (70) que pour des systèmes "
            "dont des essais montrent une sécurité équivalente. L’expertise d’ancoPLUS admet 3·k_r"
            " pour [Stütze:les] intérieures et les extrémités de [Wand:sg] si les têtes se "
            "trouvent à au plus d/10 de profondeur côté comprimé ; à d/6, 2·k_r s’applique de "
            "nouveau, linéairement entre les deux. Pour [Stütze:les] de [Rand:sg] et d’[Ecke:sg], "
            "on reste à 2·k_r. La limite supérieure reste 3.5."),
    "Mittlere statische Höhe der beiden Lagen der Zugbewehrung":
        "[statische Höhe:Sg] moyenne des deux nappes de l’[Zugbewehrung:sg]",
    "Mittleres Moment im Stützstreifen in {k}": "[Moment:Sg] moyen dans [Stützstreifen:le] en {k}",
    "Momentenübertragung": "Transmission du [Moment:sg]",
    "Nachweisschnitt im Abstand d_v/2": "[Nachweisschnitt:Sg] à la distance d_v/2",
    "Nachweisschnitt im Abstand d_v/2, soweit er in der Platte liegt":
        (
            "[Nachweisschnitt:Sg] à la distance d_v/2, pour autant qu’elle se trouve dans "
            "[Platte:le]"),
    "Nachweisschnitt im Abstand d_v/2: zwei Geraden und zwei Halbkreise":
        "[Nachweisschnitt:Sg] à la distance d_v/2 : deux droites et deux demi-cercles",
    "Nachweisschnitt ohne das, was nicht zählt": "[Nachweisschnitt:Sg] sans ce qui ne compte pas",
    "Nachweisschnitt um das Wandende: 1.5·d_v entlang der Wand":
        "[Nachweisschnitt:Sg] autour de l’extrémité de [Wand:sg] : 1.5·d_v le long de [Wand:le]",
    "Nachweisschnitt um die Wandecke: je 1.5·d_v entlang der Wände":
        (
            "[Nachweisschnitt:Sg] autour [Ecke:du] de [Wand:sg] : 1.5·d_v le long de chaque "
            "[Wand:sg]"),
    "Nachweisschnitt, wirksam": "[Nachweisschnitt:Sg], efficace",
    (
        "Neben der Stütze liegt ein Bereich mit eigener Dicke: ein Schnitt um sie kann durch "
        "verschiedene Dicken laufen. Hier steht der schwächste. Jedes Stück zählt mit k_r·d_v "
        "seiner Stelle, und der Schnitt hält 0.5·d_v Abstand zur Stütze und zu Teilen, die auf der"
        " Druckseite weiter vorstehen. Die Norm verlangt, alle möglichen Schnitte zu rechnen "
        "(4.3.6.2.7), regelt diese aber nicht im Einzelnen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "À côté de [Stütze:le] se trouve une zone d’épaisseur propre : une "
            "[Nachweisschnitt:sg] autour d’elle peut traverser des épaisseurs différentes. La plus"
            " faible figure ici. Chaque morceau compte avec k_r·d_v de son endroit, et la "
            "[Nachweisschnitt:sg] garde une distance de 0.5·d_v à [Stütze:le] et aux parties qui "
            "dépassent davantage côté comprimé. [Norm:Le] exige de calculer toutes les "
            "[Nachweisschnitt:pl] possibles (4.3.6.2.7), mais ne les règle pas en détail – par "
            "défaut, non vérifié dans [Norm:le]."),
    (
        "Nicht geprüft: Einzellasten über 0.2·V_d, die näher als 3·d_v am Nachweisschnitt "
        "angreifen, verteilen die Querkraft im Schnitt ungleichmässig; das Werkzeug kennt solche "
        "Lasten nicht (4.3.6.2.3)."):
        (
            "Non vérifié : des [Einzellast:pl] supérieures à 0.2·V_d agissant à moins de 3·d_v de "
            "la [Nachweisschnitt:sg] répartissent [Querkraft:le] de manière inégale le long de "
            "celle-ci ; l’outil ne connaît pas de telles [Last:pl] (4.3.6.2.3)."),
    "Nichts mindert den Schnitt": "Rien ne réduit la [Nachweisschnitt:sg]",
    "Näherung für Innenstützen mit grossen Aussparungen in Stützennähe":
        (
            "[Näherung:Sg] pour [Stütze:les] intérieures avec de grands [Aussparung:pl] près de "
            "[Stütze:le]"),
    "Näherung für {self.lage.mehrzahl}": "[Näherung:Sg] pour {self.lage.mehrzahl}",
    "Plattenrotation in {k}": "[Verdrehung:Sg] [Platte:du] en {k}",
    "Platz für die {system.ELEMENT} zwischen den Überdeckungen":
        "Place pour les {system.ELEMENT} entre les [Betonüberdeckung:pl]",
    "Querkraft ausserhalb": "[Querkraft:Sg] à l’extérieur",
    "Querkraft für die Bewehrung gegen ihren Beitrag":
        "[Querkraft:Sg] pour l’[Bewehrung:sg] face à sa contribution",
    "Querkraft für die Durchstanzbewehrung": "[Querkraft:Sg] pour l’[Durchstanzbewehrung:sg]",
    "Querkraft gegen Durchstanzwiderstand": "[Querkraft:Sg] face à la [Durchstanzwiderstand:sg]",
    "Querkraft gegen den Widerstand am Schnitt {weg.NAME}":
        "[Querkraft:Sg] face à la [Widerstand:sg] à la [Nachweisschnitt:sg] {weg.NAME}",
    "Querkraft gegen den Widerstand an der Stufe von {st.bereich.titel}":
        "[Querkraft:Sg] face à la [Widerstand:sg] au ressaut de {st.bereich.titel}",
    "Querkraft gegen den Widerstand ausserhalb der Bewehrung":
        "[Querkraft:Sg] face à la [Widerstand:sg] à l’extérieur de l’[Bewehrung:sg]",
    "Querkraft gegen den Widerstand um den Stahlpilz":
        "[Querkraft:Sg] face à la [Widerstand:sg] autour de la [Stahlpilz:sg]",
    "Querkraft gegen die erste Betondruckdiagonale":
        "[Querkraft:Sg] face à la première [Druckdiagonale:sg] en [Beton:sg]",
    "Querkraft im Nachweisschnitt am Schnittpunkt":
        "[Querkraft:Sg] dans la [Nachweisschnitt:sg] au point d’intersection",
    "Querkraft im Nachweisschnitt um die Stütze":
        "[Querkraft:Sg] dans la [Nachweisschnitt:sg] autour de [Stütze:le]",
    "Querkraft im Nachweisschnitt, so gross wie V_Rd,c":
        "[Querkraft:Sg] dans la [Nachweisschnitt:sg], aussi grand que V_Rd,c",
    "Querkraft im Schnitt": "[Querkraft:Sg] dans la [Nachweisschnitt:sg]",
    "Querkraft im Schnitt an der Stufe": "[Querkraft:Sg] dans la [Nachweisschnitt:sg] au ressaut",
    "Querkraft im Schnitt um den Stahlpilz":
        "[Querkraft:Sg] dans la [Nachweisschnitt:sg] autour de la [Stahlpilz:sg]",
    "Querkraft im Schnitt {NAME}": "[Querkraft:Sg] dans la [Nachweisschnitt:sg] {NAME}",
    "Querkraft im äusseren Nachweisschnitt":
        "[Querkraft:Sg] dans la [Nachweisschnitt:sg] extérieure",
    "Querkraft um den Stahlpilz": "[Querkraft:Sg] autour de la [Stahlpilz:sg]",
    "Randstützen": "[Stütze:Pl] de [Rand:sg]",
    "Schnitt an der Stufe, soweit er in der Platte liegt":
        "[Nachweisschnitt:Sg] au ressaut, pour autant qu’elle se trouve dans [Platte:le]",
    "Schnitt um den Stahlpilz, soweit er in der Platte liegt":
        (
            "[Nachweisschnitt:Sg] autour de la [Stahlpilz:sg], pour autant qu’elle se trouve dans "
            "[Platte:le]"),
    "Spannung in der Durchstanzbewehrung": "[Spannung:Sg] dans l’[Durchstanzbewehrung:sg]",
    "Statische Höhe": "[statische Höhe:Sg]",
    "Statische Höhe an der Stufe": "[statische Höhe:Sg] au ressaut",
    "Statische Höhe an der Stütze": "[statische Höhe:Sg] à [Stütze:le]",
    "Statische Höhe der Lage in {k} (aussen)":
        "[statische Höhe:Sg] de la nappe en {k} (extérieure)",
    "Statische Höhe der Lage in {k} (innen)": "[statische Höhe:Sg] de la nappe en {k} (intérieure)",
    "Statische Höhe der Lage in {r.value} für die Plattenrotation":
        "[statische Höhe:Sg] de la nappe en {r.value} pour la [Verdrehung:sg] [Platte:du]",
    "Statische Höhe für die Plattenrotation":
        "[statische Höhe:Sg] pour la [Verdrehung:sg] [Platte:du]",
    "Stützenkraft am Schnittpunkt": "Force dans [Stütze:le] au point d’intersection",
    (
        "Um die Stütze schliesst kein Schnitt durch verschiedene Dicken: auf einem Strahl von ihr "
        "hält kein Punkt den Abstand zur Stütze und zu dickeren Teilen."):
        (
            "Aucune [Nachweisschnitt:sg] à travers des épaisseurs différentes ne se ferme autour "
            "de [Stütze:le] : sur un rayon issu d’elle, aucun point ne garde la distance à "
            "[Stütze:le] et aux parties plus épaisses."),
    "Verformungsvermögen: die halbe Querkraft gegen die fliessende Bewehrung":
        (
            "[Verformungsvermögen:Sg] : la moitié de l’[Querkraft:sg] face à l’[Bewehrung:sg] "
            "plastifiée"),
    (
        "Von den {anzahl} {system.LEISTEN} queren {vorschlag.zaehlend} den Nachweisschnitt, wo er "
        "zählt: n_L = {vorschlag.zaehlend}."):
        (
            "Sur les {anzahl} {system.LEISTEN}, {vorschlag.zaehlend} traversent la "
            "[Nachweisschnitt:sg] là où elle compte : n_L = {vorschlag.zaehlend}."),
    (
        "Von einer Geraden zwischen zwei äussersten {system.ELEMENTEN} zählen höchstens "
        "1.5·d_v,out von jedem Ende (Figur 26)."):
        (
            "D’une droite entre deux {system.ELEMENTEN} les plus extérieurs, comptent au plus "
            "1.5·d_v,out depuis chaque extrémité (figure 26)."),
    (
        "Von einer Seite der Stütze zählt nur, was höchstens 1.5·d_v von ihren Ecken liegt, mit "
        "d_v der Stelle – wie um die Stütze."):
        (
            "D’un côté de [Stütze:le], seul compte ce qui se trouve à au plus 1.5·d_v de ses "
            "[Ecke:pl], avec d_v de l’endroit – comme autour de [Stütze:le]."),
    (
        "Von einer langen Seite zählt der Nachweisschnitt nur 1.5·d_v von jeder Ecke her (Figur "
        "23a); ebenso zählen nur die {system.LEISTEN}, die ihn dort queren. Die übrigen stehen "
        "trotzdem, denn zwei {system.LEISTEN} stehen höchstens e_max auseinander (5.5.3.9)."):
        (
            "Le long d’un grand côté, la [Nachweisschnitt:sg] ne compte que sur 1.5·d_v depuis "
            "chaque [Ecke:sg] (figure 23a) ; de même, seuls comptent les {system.LEISTEN} qui la "
            "traversent là. Les autres sont tout de même posés, car deux {system.LEISTEN} sont "
            "distants d’au plus e_max (5.5.3.9)."),
    "Vorgeschlagen werden Bügel": "Proposition : [Bügel:pl]",
    "Vorgeschlagen werden Bügel {wo}": "Proposition : [Bügel:pl] {wo}",
    "Vorgeschlagen wird HALFEN HDB von Leviat": "Proposition : HALFEN HDB de Leviat",
    "Vorgeschlagen wird HALFEN HDB von Leviat {wo}": "Proposition : HALFEN HDB de Leviat {wo}",
    "Vorgeschlagen wird ancoPLUS von AncoTech": "Proposition : ancoPLUS d’AncoTech",
    "Vorgeschlagen wird ancoPLUS von AncoTech {wo}": "Proposition : ancoPLUS d’AncoTech {wo}",
    "Wandecken": "[Ecke:Pl] de [Wand:pl]",
    "Wandenden": "Extrémités de [Wand:pl]",
    "Was hinter Aussparungen nicht zählt": "Ce qui ne compte pas derrière des [Aussparung:pl]",
    "Was neben den Ecken nicht zählt": "Ce qui ne compte pas à côté des [Ecke:pl]",
    "Was vom {schnitt} {wo} zählt": "Ce qui compte de la {schnitt} {wo}",
    "Widerstand am Schnitt {weg.NAME}": "[Widerstand:Sg] à la [Nachweisschnitt:sg] {weg.NAME}",
    "Widerstand an der Stufe von {b.titel}": "[Widerstand:Sg] au ressaut de {b.titel}",
    "Widerstand ausserhalb": "[Widerstand:Sg] à l’extérieur",
    "Widerstand der ersten Betondruckdiagonale an der gestützten Fläche":
        "[Widerstand:Sg] de la première [Druckdiagonale:sg] en [Beton:sg] à la surface appuyée",
    "Widerstand der ersten Betondruckdiagonale an der gestützten Fläche, um 30 % gemindert":
        (
            "[Widerstand:Sg] de la première [Druckdiagonale:sg] en [Beton:sg] à la surface "
            "appuyée, réduite de 30 %"),
    "Widerstand ohne Durchstanzbewehrung": "[Widerstand:Sg] sans [Durchstanzbewehrung:sg]",
    "Widerstand um den Stahlpilz": "[Widerstand:Sg] autour de la [Stahlpilz:sg]",
    (
        "Wie viel Querkraft der Schnitt um die Stütze ohne Durchstanzbewehrung trägt, gleich "
        "welche Einwirkung es gibt: dort, wo die Querkraft so gross ist wie der Widerstand, den "
        "sie selbst zulässt. Geht die Querkraft eines Nachweises nicht darüber, braucht er keine "
        "Durchstanzbewehrung."):
        (
            "Combien d’[Querkraft:sg] la [Nachweisschnitt:sg] autour de [Stütze:le] porte sans "
            "[Durchstanzbewehrung:sg], quelle que soit l’[Einwirkung:sg] : là où [Querkraft:le] "
            "est aussi grand que la [Widerstand:sg] qu’il admet lui-même. Si [Querkraft:le] "
            "d’[Nachweis:un] ne dépasse pas cette valeur, elle n’a pas besoin "
            "d’[Durchstanzbewehrung:sg]."),
    "Wirksame statische Höhe": "[statische Höhe:Sg] efficace",
    "Wirksame statische Höhe an der Stufe": "[statische Höhe:Sg] efficace au ressaut",
    "Wirksame statische Höhe bis zur Unterkante des Pilzes":
        "[statische Höhe:Sg] efficace jusqu’à la face inférieure de la [Stahlpilz:sg]",
    "Wirksame statische Höhe bis zur Verankerung der {system.ELEMENT}":
        "[statische Höhe:Sg] efficace jusqu’à l’[Verankerung:sg] des {system.ELEMENT}",
    "Wirksame statische Höhe {wo}, bis zur Verankerung auf der Druckseite":
        "[statische Höhe:Sg] efficace {wo}, jusqu’à l’[Verankerung:sg] côté comprimé",
    "Wirksame statische Höhe: die gestützte Fläche reicht nicht in die Platte":
        "[statische Höhe:Sg] efficace : la surface appuyée ne pénètre pas dans [Platte:le]",
    "Wirksamer Umfang des Nachweisschnitts": "Périmètre efficace de la [Nachweisschnitt:sg]",
    "Wirksamer Umfang des Schnitts an der Stufe":
        "Périmètre efficace de la [Nachweisschnitt:sg] au ressaut",
    "Wirksamer Umfang des Schnitts um den Stahlpilz":
        "Périmètre efficace de la [Nachweisschnitt:sg] autour de la [Stahlpilz:sg]",
    "Wirksamer Umfang des äusseren Nachweisschnitts":
        "Périmètre efficace de la [Nachweisschnitt:sg] extérieure",
    "Wirksamer Umfang {wo}": "Périmètre efficace {wo}",
    "an der Stufe von {bereich.titel}": "au ressaut de {bereich.titel}",
    "an der Stufe von {self.bereich.titel}": "au ressaut de {self.bereich.titel}",
    "an jeder Stufe": "à chaque ressaut",
    "ausserhalb des Stahlpilzes": "à l’extérieur de la [Stahlpilz:sg]",
    (
        "c_v = {c_v:.0f} mm ≤ {grenze}: die {system.ELEMENT} sind auf der Druckseite genügend "
        "verankert (SIA 262:2025, 5.5.3.11)."):
        (
            "c_v = {c_v:.0f} mm ≤ {grenze} : les {system.ELEMENT} sont suffisamment ancrés côté "
            "comprimé (SIA 262:2025, 5.5.3.11)."),
    "der Platte ausserhalb der Bereiche": "de la [Platte:sg] hors des zones",
    "die mittleren Momente im Stützstreifen nach den Gleichungen (62) bis (65).":
        "[Moment:les] moyens dans [Stützstreifen:le] selon les équations (62) à (65).",
    (
        "e_u ist der Abstand zwischen der Resultierenden der Auflagerkraft – in der Stützenachse, "
        "verschoben um die Exzentrizität e_x, e_y – und dem Schwerpunkt der zählenden Teile des "
        "Nachweisschnitts."):
        (
            "e_u est la distance entre la résultante de la [Auflagerkraft:sg] – sur [Achse:le] de "
            "[Stütze:le], décalée de l’[Ausmitte:sg] e_x, e_y – et le [Schwerpunkt:sg] des parties"
            " comptées de la [Nachweisschnitt:sg]."),
    (
        "für regelmässig gestützte Flachdecken mit 0.5 ≤ l_x/l_y ≤ 2 ohne grosse Umlagerung: "
        "m_sd/m_Rd = 1."):
        (
            "pour des [Platte:pl] plates appuyées régulièrement avec 0.5 ≤ l_x/l_y ≤ 2 sans "
            "redistribution importante : m_sd/m_Rd = 1."),
    "im {bereich.titel}": "dans {bereich.titel}",
    "im {hoehe.rotation.titel}, der dünnsten Stelle um die Stütze":
        "dans {hoehe.rotation.titel}, l’endroit le plus mince autour de [Stütze:le]",
    (
        "k_e nach (57) gilt für jeden Schnitt mit seiner eigenen Fläche und dem Schwerpunkt seiner"
        " zählenden Teile (4.3.6.2.3, 4.3.6.2.4)."):
        (
            "k_e selon (57) vaut pour chaque [Nachweisschnitt:sg] avec sa propre surface et le "
            "[Schwerpunkt:sg] de ses parties comptées (4.3.6.2.3, 4.3.6.2.4)."),
    (
        "l_min ist hier die kleinere der beiden eingegebenen Spannweiten, je die grössere der "
        "angrenzenden. Ist ein angrenzendes Feld kürzer, gilt seine Spannweite, und b_s wird "
        "kleiner (4.3.6.4.6)."):
        (
            "Ici, l_min est la plus petite des deux [Spannweite:pl] saisies, chacune la plus "
            "grande des adjacentes. Si [Feld:un] adjacente est plus courte, sa [Spannweite:sg] "
            "s’applique, et b_s diminue (4.3.6.4.6)."),
    (
        "m_sd kommt aus der ganzen Auflagerkraft V_d: Die Momente im Stützstreifen entstehen aus "
        "der ganzen Stützenkraft, wie im Modell des Skripts «Stahlbeton II, 7.4 Platten» (Folie "
        "28). Die Last innerhalb des Nachweisschnitts zieht nur die Querkraft im Nachweis ab "
        "(4.3.6.2.6)."):
        (
            "m_sd provient de la [Auflagerkraft:sg] V_d entière : [Moment:les] dans "
            "[Stützstreifen:le] naissent de la force entière dans [Stütze:le], comme le montre le "
            "cours « Stahlbeton II, 7.4 Platten » (diapositive 28). La [Last:sg] à l’intérieur de "
            "la [Nachweisschnitt:sg] n’est déduite que de l’[Querkraft:sg] dans [Nachweis:le] "
            "(4.3.6.2.6)."),
    (
        "r_s und die mittleren Momente im Stützstreifen aus einer Berechnung nach der "
        "Elastizitätstheorie; in (60) steht 1.2 statt 1.5 als erster Faktor."):
        (
            "r_s et [Moment:les] moyens dans [Stützstreifen:le] issus d’[Berechnung:un] selon la "
            "théorie de l’élasticité ; dans (60), le premier facteur est 1.2 au lieu de 1.5."),
    "um die Stütze": "autour de [Stütze:le]",
    (
        "{b.titel} ist auf der Gegenseite dicker, wie eine Vertiefung (Figur 24c): ein Riss von "
        "der Druckseite endet an der Stufe, an der Zugbewehrung {jenseits}. Der Schnitt liegt "
        "0.5·d_v innerhalb des Bereichs, mit d_v der dünneren Platte; es gilt der schwächere "
        "Schnitt (4.3.6.2.7)."):
        (
            "{b.titel} est plus épaisse du côté opposé, comme un creux (figure 24c) : [Riss:un] "
            "partant du côté comprimé s’arrête au ressaut, à l’[Zugbewehrung:sg] {jenseits}. La "
            "[Nachweisschnitt:sg] se trouve à 0.5·d_v à l’intérieur de la zone, avec d_v de la "
            "[Platte:sg] la plus mince ; la [Nachweisschnitt:sg] la plus faible s’applique "
            "(4.3.6.2.7)."),
    (
        "{kopf}: {name} aus {stahl}, {h_A} mm hoch, in Linien vom Rand der gestützten Fläche "
        "{abstaende} mm."):
        (
            "{kopf} : {name} en {stahl}, hauts de {h_A} mm, en lignes depuis le [Rand:sg] de la "
            "surface appuyée {abstaende} mm."),
    (
        "{kopf}: {name} – Anker ⌀{phi:.0f} aus {stahl} mit h_A = {h_A} mm, vom Rand der gestützten"
        " Fläche {abstaende} mm."):
        (
            "{kopf} : {name} – goujons ⌀{phi:.0f} en {stahl} avec h_A = {h_A} mm, depuis le "
            "[Rand:sg] de la surface appuyée {abstaende} mm."),
    (
        "{kopf}: {name}, aus {stahl} mit h_A = {h_A} mm, vom Rand der gestützten Fläche "
        "{abstaende} mm."):
        (
            "{kopf} : {name}, en {stahl} avec h_A = {h_A} mm, depuis le [Rand:sg] de la surface "
            "appuyée {abstaende} mm."),
    "{last} innerhalb des Schnitts an der Stufe":
        "{last} à l’intérieur de la [Nachweisschnitt:sg] au ressaut",
    "{last} innerhalb des Schnitts {NAME}":
        "{last} à l’intérieur de la [Nachweisschnitt:sg] {NAME}",
    "{linien} Bügelschenkel ⌀{phi:.0f}": "{linien} branches [Bügel:de] ⌀{phi:.0f}",
    "{n.stelle.plattenart.last} innerhalb des Schnitts um den Stahlpilz":
        (
            "{n.stelle.plattenart.last} à l’intérieur de la [Nachweisschnitt:sg] autour de la "
            "[Stahlpilz:sg]"),
    "{n.stelle.plattenart.last} innerhalb des äusseren Schnitts":
        "{n.stelle.plattenart.last} à l’intérieur de la [Nachweisschnitt:sg] extérieure",
    "{titel}, im {b.titel}: d der Platte, um den Unterschied der Dicke verschoben":
        "{titel}, dans {b.titel} : d de la [Platte:sg], décalé de la différence d’épaisseur",
    "{titel}: die Summe der Stellen": "{titel} : la somme des endroits",
    "{titel}: die der Platte": "{titel} : celle de la [Platte:sg]",
    "{titel}: keine Flächenlast abgezogen": "{titel} : aucune [Flächenlast:sg] déduite",
    "Äusserer Nachweisschnitt, soweit er in der Platte liegt":
        "[Nachweisschnitt:Sg] extérieure, pour autant qu’elle se trouve dans [Platte:le]",
    "äusseren Schnitt": "[Nachweisschnitt:sg] extérieure",
    "AncoTech, Gutachten Muttoni / Fernández Ruiz 2007 (07-A05-R1c) und Preisliste ancoPLUS":
        (
            "AncoTech, expertise Muttoni / Fernández Ruiz 2007 (07-A05-R1c) et liste de prix "
            "ancoPLUS"),
    "AncoTech, Preisliste ZEUS 12.2018": "AncoTech, liste de prix ZEUS 12.2018",
    "{b.titel} ist {mehr:.0f} mm dicker als {wo} um ihn.":
        "{b.titel} est plus épaisse de {mehr:.0f} mm que {wo} autour d’elle.",
    "{b.titel} ist {weniger:.0f} mm dünner als {wo} um ihn.":
        "{b.titel} est plus mince de {weniger:.0f} mm que {wo} autour d’elle.",
    "oben|platte": "en haut",
    "unten|platte": "en bas",
    "in x": "en x",
    "in y": "en y",
    (
        "Die Biegebewehrung in {k} ist zu stark für diese Platte: Die Druckzone wäre x = {x} mm "
        "hoch bei d = {d} mm, und es bliebe kein Biegewiderstand. Die Platte dicker machen oder "
        "weniger Bewehrung wählen."):
        (
            "[Biegebewehrung:le] en {k} est trop forte pour cette [Platte:sg] : [Druckzone:le] "
            "aurait une hauteur x = {x} mm pour d = {d} mm, et il ne resterait rien pour "
            "[Biegewiderstand:le]. Choisir une [Platte:sg] plus épaisse ou moins [Bewehrung:de]."),
}
