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
    "Bodenpressung": "Pression du sol",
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
}
