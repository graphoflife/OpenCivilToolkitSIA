# Die Sätze aus opencivil/web/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    " – {urteil}, ": " – {urteil}, ",
    "'{kennung}' ist kein Balkensystem.": "« {kennung} » n’est pas [Balkensystem:un].",
    "'{kennung}' ist kein Fachwerkmodell.": "« {kennung} » n’est pas [Fachwerkmodell:un].",
    "Baustahl – elastisch-plastisch": "[Baustahl:Sg] – élastique-plastique",
    "Bemessungswert {d} oder charakteristischer {k}":
        "[Bemessungswert:Sg] {d} ou [charakteristischer Wert:sg] {k}",
    "Beton – Parabel-Rechteck-Beziehung": "[Beton:Sg] – loi parabole-rectangle",
    "Betonstahl – bilineare Beziehung": "[Betonstahl:Sg] – loi bilinéaire",
    "Der Anfrage «{name}» {n:fehlt|fehlen} {fehlt}.":
        "{n:Il manque le champ|Il manque les champs} {fehlt} à la requête « {name} ».",
    "Der Einsetzpunkt muss zwei Zahlen haben.": "Le point d’insertion doit avoir deux nombres.",
    "Der Wert des Schnitts ist keine Zahl: {wert!r}.":
        "La valeur du découpage n’est pas un nombre : {wert!r}.",
    "Der äquivalente E-Modul der Platte oder Querschnittsanalyse bei N und M":
        "Le module E équivalent [Platte:du] ou [Querschnittsanalyse:du] sous N et M",
    "Die Anfrage «{name}» kennt {fremd} nicht – sie nimmt keine.":
        "La requête « {name} » ne connaît pas {fremd} – elle n’en prend aucun.",
    "Die Anfrage «{name}» kennt {fremd} nicht – sie nimmt {namen}.":
        "La requête « {name} » ne connaît pas {fremd} – elle prend {namen}.",
    "Die Masse einer Vorlage müssen Zahlen sein.":
        "Les dimensions d’[Vorlage:un] doivent être des nombres.",
    "Die Stahlfläche der ganzen Linie, von Hand":
        "L’aire d’acier de toute la ligne, saisie à la main",
    "Drillmoment m_xy": "[Torsionsmoment:Sg] m_xy",
    "E_cm des Betons, den der Querschnitt mitbringt": "E_cm [Beton:du] fourni par [Querschnitt:le]",
    "Ein Balkensystem lässt sich «teilen» oder «umkehren», nicht «{aktion}».":
        (
            "[Balkensystem:Un] peut être « teilen » (divisé) ou « umkehren » (inversé), pas "
            "« {aktion} »."),
    "Ein Profil dreht sich um {drehungen} Grad.": "[Profil:Un] tourne de {drehungen} degrés.",
    "Ein Punkt zum Teilen hat hier {soll} Zahlen, nicht {ist}.":
        "Ici, un point de division a {soll} nombres, pas {ist}.",
    "Eine Liste von Einträgen «{liste}» hat ein Projekt nicht.":
        "[Projekt:Un] ne contient pas de liste « {liste} » avec [Eintrag:des].",
    "Einen Fall «{fall}» gibt es in «{teil.eintrag.name}» nicht. Gerechnet sind: {gerechnet}.":
        (
            "Il n’y a pas de cas « {fall} » dans « {teil.eintrag.name} ». Cas calculés : "
            "{gerechnet}."),
    "Erforderlicher Biegewiderstand m_xu, unten: m_x + |m_xy|":
        "[Biegewiderstand:Sg] requise m_xu, face inférieure : m_x + |m_xy|",
    "Erforderlicher Biegewiderstand m_yu, unten: m_y + |m_xy|":
        "[Biegewiderstand:Sg] requise m_yu, face inférieure : m_y + |m_xy|",
    "Erforderlicher Biegewiderstand m′_xu, oben: −m_x + |m_xy|":
        "[Biegewiderstand:Sg] requise m′_xu, face supérieure : −m_x + |m_xy|",
    "Erforderlicher Biegewiderstand m′_yu, oben: −m_y + |m_xy|":
        "[Biegewiderstand:Sg] requise m′_yu, face supérieure : −m_y + |m_xy|",
    "Es halten {wer}.": "Retiennent : {wer}.",
    "Es zählt der Lastfall {lastfall}.": "[Lastfall:Le] {lastfall} est déterminant.",
    (
        "F = {F} mit den Bemessungswerten der Festigkeit, Erfüllungsgrad F / γ_R = {grad} – "
        "{urteil}."):
        (
            "F = {F} avec [Bemessungswert:les] [Widerstand:du], [Erfüllungsgrad:sg] F / γ_R = "
            "{grad} – {urteil}."),
    "Geschnitten wird bei {groessen}, nicht bei '{fest}'.":
        "Le découpage se fait selon {groessen}, pas selon « {fest} ».",
    (
        "Gezeichnet für Drähte und Stäbe, E_p = {E_p:.0f} N/mm². Litzen steigen mit E_p = "
        "{E_litze:.0f} N/mm² flacher an und fliessen ab ε_pd = {eps_litze:.2f} ‰ statt "
        "{eps_pd:.2f} ‰ (SIA 262:2025, 3.3.2.4)."):
        (
            "Tracé pour les fils et [Stab:les], E_p = {E_p:.0f} N/mm². [Litze:Les] présentent une "
            "pente plus faible avec E_p = {E_litze:.0f} N/mm² et s’écoulent dès ε_pd = "
            "{eps_litze:.2f} ‰ au lieu de {eps_pd:.2f} ‰ (SIA 262:2025, 3.3.2.4)."),
    "Hauptquerkraft v_0": "[Querkraft:Sg] principal v_0",
    "Holz – linear bis zum Bruch": "[Holz:Sg] – linéaire jusqu’[Bruch:au]",
    "In der Anfrage «{name}» muss «{feld.name}» {feld.art.wort} sein, nicht {wert}.":
        "Dans la requête « {name} », « {feld.name} » doit être {feld.art.wort}, pas {wert}.",
    "Lager längs": "[Auflager:Sg] longitudinal",
    "Lager quer": "[Auflager:Sg] transversal",
    "Lager quer y": "[Auflager:Sg] transversal y",
    "Lager quer z": "[Auflager:Sg] transversal z",
    "Lagerkräfte": "[Auflagerkraft:Pl]",
    "Längs der Linie: fest oder gebettet": "Le long de la ligne : fixe ou sur [Bettung:sg]",
    "Massgebend: {nachweis}, {fall} – {urteil}, ": "Déterminant : {nachweis}, {fall} – {urteil}, ",
    "Moment M": "[Moment:Sg] M",
    "Moment M_y": "[Moment:Sg] M_y",
    "Moment M_z": "[Moment:Sg] M_z",
    "Moment m_x": "[Moment:Sg] m_x",
    "Moment m_y": "[Moment:Sg] m_y",
    "Normalkraft N": "[Normalkraft:Sg] N",
    "Ohne Kombination kein Nachweis.": "Sans combinaison, pas [Nachweis:de].",
    "OpenCivilToolkitSIA – Berechnung nach den Normen des SIA":
        "OpenCivilToolkitSIA – [Berechnung:sg] selon [Norm:les] SIA",
    "Profilblechstahl – elastisch-plastisch": "[Profilblechstahl:Sg] – élastique-plastique",
    (
        "Quer zur Linie, auf der Seite der gestrichelten Faser: fest – der Stab biegt sich nicht "
        "–, oder gebettet"):
        (
            "Transversalement à la ligne, du côté de la fibre en traitillé : fixe – [Stab:le] ne "
            "fléchit pas –, ou sur [Bettung:sg]"),
    "Quer zur Linie, in y des Stabs: fest oder gebettet":
        "Transversalement à la ligne, en y [Stab:du] : fixe ou sur [Bettung:sg]",
    "Quer zur Linie, in z des Stabs – zur gestrichelten Faser: fest oder gebettet":
        (
            "Transversalement à la ligne, en z [Stab:du] – vers la fibre en traitillé : fixe ou "
            "sur [Bettung:sg]"),
    "Querkraft V": "[Querkraft:Sg] V",
    "Querkraft V_y": "[Querkraft:Sg] V_y",
    "Querkraft V_z": "[Querkraft:Sg] V_z",
    "Querkraft v_x": "[Querkraft:Sg] v_x",
    "Querkraft v_y": "[Querkraft:Sg] v_y",
    "Spannstahl – bilineare Beziehung": "[Spannstahl:Sg] – loi bilinéaire",
    "Stäbe ⌀ im Abstand s über die Länge L, verschmiert: L/s · π⌀²/4":
        "[Stab:Pl] ⌀ espacées de s sur la longueur L, réparties : L/s · π⌀²/4",
    "Torsionsmoment T": "[Torsionsmoment:Sg] T",
    "Um {d}° gegen den Uhrzeigersinn gedreht": "Tourné de {d}° dans le sens antihoraire",
    "Unbekannte Ziele: {ziele}": "Cibles inconnues : {ziele}",
    "Verdrehung": "[Verdrehung:Sg]",
    "Verdrehung φ": "[Verdrehung:Sg] φ",
    "Verschiebung": "[Verschiebung:Sg]",
    (
        "Wo das Bauteil plastisch stauchen kann ({referenz}): bei f_c,0,d waagrecht bis ε_cu = "
        "{eps_cu:.2f} ‰."):
        (
            "Là où [Bauteil:le] peut se raccourcir plastiquement ({referenz}) : horizontale à "
            "f_c,0,d jusqu’à ε_cu = {eps_cu:.2f} ‰."),
    "Zum Teilen fehlt die Stelle: «stelle», «anteil» oder «punkt».":
        "Il manque la position de division : « stelle », « anteil » ou « punkt ».",
    "auf Druck elastisch-plastisch": "élastique-plastique en compression",
    "ein Objekt": "un objet",
    "ein Projekt (ein Objekt)": "[Projekt:un] (un objet)",
    "ein Text": "un texte",
    "eine Liste, je Eintrag {wort}": "une liste, chaque [Eintrag:sg] étant {wort}",
    "eine Zahl": "un nombre",
    "eine ganze Zahl": "un nombre entier",
    "längs": "longitudinal",
    "true oder false": "true ou false",
    "vereinfacht (Spannungsblock)": "simplifié ([Spannungsblock:sg])",
    "{grund} → kein Nachweis.": "{grund} → pas [Nachweis:de].",
    "{name} mit ΔR_d = {delta} kN/m": "{name} avec ΔR_d = {delta} kN/m",
    "{wer}: {urteil}, {grad}": "{wer} : {urteil}, {grad}",
    "{wo} hat keine Lastfälle.": "{wo} n’a [Lastfall:aucun].",
    "«{teil.eintrag.name}» hat keine Bilder je Fall.":
        "« {teil.eintrag.name} » n’a pas d’images par cas.",
    "η_t = {eta:g}: eine Einwirkung, die nicht stossartig ist":
        "η_t = {eta:g} : [Einwirkung:un] qui n’est pas de type choc",
    (
        "σ = 0 bis {blockanteil:.2f}·ε_c2d, darüber f_cd. Entspricht der Druckzone {BLOCKANTEIL}·x"
        " der Handrechnung."):
        (
            "σ = 0 jusqu’à {blockanteil:.2f}·ε_c2d, f_cd au-delà. Correspond [Druckzone:au] "
            "{BLOCKANTEIL}·x [Handrechnung:du]."),
    "⌀ und Teilung": "⌀ et [Teilung:sg]",
    " ({bruch})": " ({bruch})",
    "; in «{name}» ": " ; dans « {name} » ",
    "Alle Nachweise erfüllt, kleinstes {alpha}.":
        "Toutes [Nachweis:les] satisfaites, plus petit {alpha}.",
    "Am Schnitt {weg} {V_d}, {V_Rd}.": "Dans [Schnitt:le] {weg} {V_d}, {V_Rd}.",
    "An der Stufe von {bereich} kein eigener Schnitt: innerhalb ist kein Platz für ihn.":
        (
            "Au ressaut de {bereich}, [Schnitt:aucun] propre : il n’y a pas de place pour elle à "
            "l’intérieur."),
    "An der Stufe von {bereich} {V_d}, {V_Rd}.": "Au ressaut de {bereich} {V_d}, {V_Rd}.",
    "Auf Druck {R_a} und {R_i}, auf Zug {R_a_zug} und {R_i_zug}.":
        "En compression {R_a} et {R_i}, en traction {R_a_zug} et {R_i_zug}.",
    "Aus dem Versuch {R_druck} auf Druck und {R_zug} auf Zug.":
        "D’après l’essai {R_druck} en compression et {R_zug} en traction.",
    "Beton {beton}, Längsbewehrung {stahl}.": "[Beton:Sg] {beton}, [Längsbewehrung:sg] {stahl}.",
    "Blass: Punkte mit anderem N.": "En pâle : points avec un autre N.",
    (
        "Daneben je Richtung die Querkraft V und das Moment M des Kerns, unter jedem Geschoss; der"
        " Kragarm ist unten eingespannt. Angeschrieben ist der Wert am Fuss, M am Fuss ist {M_0}."):
        (
            "À côté, pour chaque direction, [Querkraft:le] V et [Moment:le] M [Kern:du], sous "
            "chaque [Geschoss:sg] ; [Kragarm:le] est encastré en bas. La valeur indiquée est celle"
            " au pied ; M au pied vaut {M_0}."),
    (
        "Davon zählen {zaehlen} in (68); die übrigen {nicht}, blass, queren den Schnitt, wo er "
        "nicht zählt (Figur 23a)."):
        (
            "Comptent dans (68) : {zaehlen} ; les {nicht} autres, en pâle, traversent [Schnitt:le]"
            " là où elle ne compte pas (figure 23a)."),
    "Der Zustand der Suche ist nicht lesbar.": "L’état de la recherche n’est pas lisible.",
    (
        "Die Leiste mit den meisten Ankern, längs geschnitten, massstäblich bis auf die Köpfe: "
        "Anker {phi} aus {stahl}, {h_A}."):
        (
            "Le rail avec le plus de goujons, coupé en long, à l’échelle sauf les têtes : goujons "
            "{phi} en {stahl}, {h_A}."),
    (
        "Die Leiste steht in {bereich}, {h} mm dick; rechts seine Stufe, dahinter {h_stufe:.0f} "
        "mm. Von der Stufe bleibt sie c_nom weg."):
        (
            "Le rail se trouve dans {bereich}, d’une épaisseur de {h} mm ; à droite son ressaut, "
            "au-delà {h_stufe:.0f} mm. Il reste à c_nom du ressaut."),
    (
        "Die Leiste steht in {bereich}, {h} mm dick; seine Stufe liegt weiter draussen. Von der "
        "Stufe bleibt sie c_nom weg."):
        (
            "Le rail se trouve dans {bereich}, d’une épaisseur de {h} mm ; son ressaut se trouve "
            "plus à l’extérieur. Il reste à c_nom du ressaut."),
    (
        "Die Linie mit den meisten Bügelschenkeln, längs geschnitten, massstäblich bis auf die "
        "Biegungen: Bügelschenkel {phi} aus {stahl}, {h_A}."):
        (
            "La ligne avec le plus de branches [Bügel:de], coupée en long, à l’échelle sauf les "
            "coudes : branches [Bügel:de] {phi} en {stahl}, {h_A}."),
    (
        "Die Linie steht in {bereich}, {h} mm dick; rechts seine Stufe, dahinter {h_stufe:.0f} mm."
        " Von der Stufe bleibt sie c_nom weg."):
        (
            "La ligne se trouve dans {bereich}, d’une épaisseur de {h} mm ; à droite son ressaut, "
            "au-delà {h_stufe:.0f} mm. Elle reste à c_nom du ressaut."),
    (
        "Die Linie steht in {bereich}, {h} mm dick; seine Stufe liegt weiter draussen. Von der "
        "Stufe bleibt sie c_nom weg."):
        (
            "La ligne se trouve dans {bereich}, d’une épaisseur de {h} mm ; son ressaut se trouve "
            "plus à l’extérieur. Elle reste à c_nom du ressaut."),
    (
        "Die Linie zeigt {J} über die Tiefe: {formel}. Am Fuss der untersten Schicht noch "
        "{J_fuss}; darunter gilt der Baugrund als unzusammendrückbar."):
        (
            "La ligne montre {J} sur la profondeur : {formel}. Au pied de la couche la plus basse,"
            " encore {J_fuss} ; en dessous, [Baugrund:le] est considéré comme incompressible."),
    "Die übrigen Nachweise erfüllt, kleinstes {alpha}.":
        "Les autres [Nachweis:pl] satisfaites, plus petit {alpha}.",
    (
        "Durchstanzbewehrung an der Stufe von {bereich}: {name} im Abstand {abstaende} von der "
        "Stufe."):
        (
            "[Durchstanzbewehrung:Sg] au ressaut de {bereich} : {name} à une distance {abstaende} "
            "du ressaut."),
    "Durchstanzbewehrung: {name} im Abstand {abstaende} vom Rand der Stütze.":
        "[Durchstanzbewehrung:Sg] : {name} à une distance {abstaende} [Rand:du] de [Stütze:le].",
    "Durchstanzbewehrung: {name} im Abstand {abstaende} vom Rand des Pilzes.":
        (
            "[Durchstanzbewehrung:Sg] : {name} à une distance {abstaende} [Rand:du] de "
            "[Stahlpilz:le]."),
    (
        "Es trägt nur das Tragglied aus {stahl}, aussen um die Abrostung {dt} verkleinert: "
        "gestrichelt (SIA 267:2013, 9.5.2.4.8)."):
        (
            "Seul l’élément porteur en {stahl} porte, réduit à l’extérieur de [Abrostung:le] "
            "{dt} : en tirets (SIA 267:2013, 9.5.2.4.8)."),
    "Es trägt nur das Tragglied aus {stahl}; ohne Abrostung, {dt}.":
        "Seul l’élément porteur en {stahl} porte ; sans [Abrostung:sg], {dt}.",
    (
        "Gestrichelt, so weit sie ins Bild fallen, die Grenzen: neben M und V der Widerstand des "
        "Pfahls mit der Normalkraft in derselben Tiefe, neben p der Erdwiderstand {p_E}."):
        (
            "En tirets, dans la mesure où elles entrent dans l’image, les limites : à côté de M et"
            " V, [Widerstand:le] [Pfahl:du] avec [Normalkraft:le] à la même profondeur, à côté de "
            "p, [Erdwiderstand:le] {p_E}."),
    (
        "Gestrichelt, was nicht zählt: weiter als {grenze} von den Ecken grosser Stützen und "
        "entlang von Wänden, und was hinter Aussparungen liegt."):
        (
            "En tirets, ce qui ne compte pas : plus loin que {grenze} [Ecke:des] de grandes "
            "[Stütze:pl] et le long [Wand:des], et ce qui se trouve derrière [Aussparung:des]."),
    "Getönt die Plattenbereiche mit ihrer Dicke; an der Stütze gilt {d}.":
        (
            "En teinte, les zones de [Platte:sg] avec leur épaisseur ; à [Stütze:le], {d} "
            "s’applique."),
    "Gleitkörper nach Prandtl: {H} unter der Sohle, {L} neben ihr":
        "[Gleitkörper:Sg] selon Prandtl : {H} sous [Fundamentsohle:le], {L} à côté d’elle",
    "Gleitkörper nach Prandtl: {H} unter der Sohle, {L} neben ihr – gezeichnet für {ohne}":
        (
            "[Gleitkörper:Sg] selon Prandtl : {H} sous [Fundamentsohle:le], {L} à côté d’elle – "
            "dessinée pour {ohne}"),
    (
        "Hinterlegt, wo sie zählen: von {von} bis {bis} vom Rand der gestützten Fläche – {n} je "
        "Leiste (Gleichung (68))."):
        (
            "En fond, là où ils comptent : de {von} à {bis} [Rand:du] de la surface "
            "d’[Auflager:sg] – {n} par rail (équation (68))."),
    (
        "Hinterlegt, wo sie zählen: von {von} bis {bis} vom Rand der gestützten Fläche – {n} je "
        "Linie (Gleichung (68))."):
        (
            "En fond, là où elles comptent : de {von} à {bis} [Rand:du] de la surface "
            "d’[Auflager:sg] – {n} par ligne (équation (68))."),
    (
        "Je Geschoss sein Kern im Grundriss, verkleinert und alle im selben Massstab, x nach "
        "rechts und y nach oben: {wo}. Am Fuss die Nummern seiner getrennten Teile, wo er aus "
        "mehreren besteht."):
        (
            "Pour chaque [Geschoss:sg], son [Kern:sg] en [Grundriss:sg], réduit et tous à la même "
            "échelle, x vers la droite et y vers le haut : {wo}. Au pied, les numéros de ses "
            "parties séparées, là où il en compte plusieurs."),
    (
        "Je Geschoss sein Kern im Grundriss, verkleinert und alle im selben Massstab, x nach "
        "rechts und y nach oben: «{kern}» in jedem. Am Fuss die Nummern seiner getrennten Teile, "
        "wo er aus mehreren besteht."):
        (
            "Pour chaque [Geschoss:sg], son [Kern:sg] en [Grundriss:sg], réduit et tous à la même "
            "échelle, x vers la droite et y vers le haut : « {kern} » dans chacun. Au pied, les "
            "numéros de ses parties séparées, là où il en compte plusieurs."),
    "Leer: die des ersten Falls, «{name}».": "Vides : ceux du premier cas, « {name} ».",
    "Leer: ohne Fall N = 0.": "Vides : sans cas, N = 0.",
    "Links der Stahlpilz {pilz}: an ihm setzen die Bügel an.":
        "À gauche [Stahlpilz:le] {pilz} : [Bügel:les] s’y raccordent.",
    "Links der Stahlpilz {pilz}: an ihm setzen die Leisten an.":
        "À gauche [Stahlpilz:le] {pilz} : les rails s’y raccordent.",
    "Länge des Fundaments {L}, senkrecht zum Bild.":
        "Longueur de [Fundament:le] {L}, perpendiculaire à l’image.",
    "Länge des Fundaments {L}, senkrecht zum Schnitt.":
        "Longueur de [Fundament:le] {L}, perpendiculaire à [Schnitt:le].",
    (
        "Mantel {R_s} und Fuss {R_b}: {R_a}. Rechts der Achse die Mantelreibung {q_s} je Stück, "
        "unten der Spitzendruck {q_b}."):
        (
            "Fût {R_s} et pied {R_b} : {R_a}. À droite de [Achse:le], [Mantelreibung:le] {q_s} par"
            " tronçon, en bas [Spitzendruck:le] {q_b}."),
    "Masse in mm, massstäblich.": "Cotes en mm, à l’échelle.",
    "Mit charakteristischen Werten der Festigkeit F = {F}.":
        "Avec [charakteristischer Wert:des] de [Scherfestigkeit:le] F = {F}.",
    "Nachweisschnitt im Abstand {abstand} um die gestützte Fläche; wirksam {u} mit {k_e}.":
        (
            "[Nachweisschnitt:Sg] à une distance {abstand} autour de la surface d’[Auflager:sg] ; "
            "effectif {u} avec {k_e}."),
    "Nicht alle Nachweise erfüllt, kleinstes {alpha}.":
        "[Nachweis:Les] ne sont pas toutes satisfaites, plus petit {alpha}.",
    "Nicht gerechnet.": "Pas calculé.",
    "Ohne Bewehrung {vergleich}.": "Sans [Bewehrung:sg] {vergleich}.",
    "Ohne Schicht keine Setzung.": "Sans couche, [Setzung:aucun].",
    "Quer, in «{name}» ": "Transversalement, dans « {name} » ",
    "Querkraft und Torsion sind nicht nachgewiesen → kein Schubfluss.":
        "[Querkraft:Le] et [Torsion:le] ne sont pas vérifiés → [Schubfluss:aucun].",
    "Richtung {r}: {vergleich}{urteil}{grad} (39).":
        "Direction {r} : {vergleich}{urteil}{grad} (39).",
    (
        "Schnitt an der Stufe von {bereich} ({farbe}) im Abstand {abstand} ausserhalb des "
        "Bereichs, mit {d_v} der dünneren Platte."):
        (
            "[Schnitt:Sg] au ressaut de {bereich} ({farbe}) à une distance {abstand} à l’extérieur"
            " de la zone, avec {d_v} de [Platte:le] plus mince."),
    (
        "Schnitt an der Stufe von {bereich} ({farbe}) im Abstand {abstand} innerhalb des Bereichs,"
        " mit {d_v} der dünneren Platte."):
        (
            "[Schnitt:Sg] au ressaut de {bereich} ({farbe}) à une distance {abstand} à l’intérieur"
            " de la zone, avec {d_v} de [Platte:le] plus mince."),
    (
        "Schnitt {weg} ({farbe}): der schwächste um die Stütze; jedes Stück zählt mit {k_r_d_v} "
        "seiner Stelle."):
        (
            "[Schnitt:Sg] {weg} ({farbe}) : la plus faible autour de [Stütze:le] ; chaque tronçon "
            "compte avec {k_r_d_v} de son emplacement."),
    (
        "Stahlpilz: {pilz}. Seine gestützte Fläche reicht bis an die Enden der Stege; der Schnitt "
        "um sie (violett) liegt {abstand} weit aussen. Den Widerstand des Pilzes selbst bestätigt "
        "der Hersteller."):
        (
            "[Stahlpilz:Sg] : {pilz}. Sa surface d’[Auflager:sg] s’étend jusqu’aux extrémités "
            "[Steg:des] ; [Schnitt:le] qui l’entoure (en violet) se trouve {abstand} plus à "
            "l’extérieur. [Widerstand:Le] de [Stahlpilz:le] elle-même est confirmée par le "
            "fabricant."),
    (
        "Tragsicherheit, mit {E_sd}; der Kopf eingespannt. Die Tiefe z ab Terrain, die Querkraft H"
        " in Richtung von y, das Moment dreht wie H über dem Kopf."):
        (
            "[Tragsicherheit:Sg], avec {E_sd} ; la tête encastrée. La profondeur z sous le "
            "terrain, [Querkraft:le] H dans la direction de y, [Moment:le] tourne comme H "
            "au-dessus de la tête."),
    (
        "Tragsicherheit, mit {E_sd}; der Kopf frei drehbar. Die Tiefe z ab Terrain, die Querkraft "
        "H in Richtung von y, das Moment dreht wie H über dem Kopf."):
        (
            "[Tragsicherheit:Sg], avec {E_sd} ; la tête libre de tourner. La profondeur z sous le "
            "terrain, [Querkraft:le] H dans la direction de y, [Moment:le] tourne comme H "
            "au-dessus de la tête."),
    "Um den Pilz ohne Bewehrung: {V_d}, {V_Rd}.":
        "Autour de [Stahlpilz:le] sans [Bewehrung:sg] : {V_d}, {V_Rd}.",
    "Um die Stütze {V_d}, {V_Rd}.": "Autour de [Stütze:le] {V_d}, {V_Rd}.",
    "Undrainiert: kein Gleitkörper gezeichnet.": "Non drainé : [Gleitkörper:aucun] dessinée.",
    "blau": "bleu",
    "braun": "brun",
    "gehalten": "retenu",
    "grün": "vert",
    "keine Einwirkung": "[Einwirkung:aucun]",
    "türkis": "turquoise",
    "{S_d}, {F_d}, {M_0} – mit q = 1.0 für Abheben und Kippen (16.5.1.9): {F_d_1}, {M_0_1}.":
        (
            "{S_d}, {F_d}, {M_0} – avec q = 1.0 pour le soulèvement et le renversement "
            "(16.5.1.9) : {F_d_1}, {M_0_1}."),
    "{geschosse}: {grund}.": "{geschosse} : {grund}.",
    "{gruende} Die Nachweise mit Durchstanzbewehrung sind darum nicht geführt.":
        "{gruende} [Nachweis:Les] avec [Durchstanzbewehrung:sg] ne sont donc pas effectuées.",
    (
        "{name}: {N_Ed} · {T_Ed} · {delta_R} – die Kräfte im Verhältnis zueinander, nicht im "
        "Massstab der Längen"):
        (
            "{name} : {N_Ed} · {T_Ed} · {delta_R} – les forces en proportion les unes des autres, "
            "pas à l’échelle des longueurs"),
    "{raster}; es zählen {zaehlen}.": "{raster} ; {zaehlen} comptent.",
    "{titel} ({figur})": "{titel} ({figur})",
    "{urteil}: {gruende}.": "{urteil} : {gruende}.",
    "«{kern}» in {geschosse}": "« {kern} » dans {geschosse}",
    "Äusserer Schnitt (orange) im Abstand {abstand} um die äussersten Anker: {u}, {V_d}, {V_Rd}.":
        (
            "[Schnitt:Sg] extérieure (orange) à une distance {abstand} autour des goujons les plus"
            " extérieurs : {u}, {V_d}, {V_Rd}."),
    (
        "Äusserer Schnitt (orange) im Abstand {abstand} um die äussersten Bügelschenkel: {u}, "
        "{V_d}, {V_Rd}."):
        (
            "[Schnitt:Sg] extérieure (orange) à une distance {abstand} autour des branches "
            "[Bügel:de] les plus extérieures : {u}, {V_d}, {V_Rd}."),
    "normal": "normale",
    "stossartig": "de type choc",
    "{erklaerung} η_w = {eta_w:g} ({tabelle}).": "{erklaerung} η_w = {eta_w:g} ({tabelle}).",
    "{erklaerung} – γ_f = {gamma_f:.1f}": "{erklaerung} – γ_f = {gamma_f:.1f}",
    "{stellung}, η_w = {eta_w:g}": "{stellung}, η_w = {eta_w:g}",
    "η_t = {eta:g}: stossartig, {beispiele} ({referenz})":
        "η_t = {eta:g} : de type choc, {beispiele} ({referenz})",
    "Schlaff: gerechnet unter der Mitte – dort ist die Setzung am grössten (Kap. 8.10).":
        (
            "Souple : calculé sous le centre – c’est là que [Setzung:le] est le plus grand (chap. "
            "8.10)."),
    (
        "Starr: gerechnet im Punkt K, {x} längs {L} und {y} längs {B} von einer Ecke – seine "
        "Setzung ist die mittlere des Fundaments (Kap. 8.10, Bild 8.15)."):
        (
            "Rigide : calculé au point K, {x} le long de {L} et {y} le long de {B} depuis "
            "[Ecke:un] – son [Setzung:sg] est [Setzung:le] moyen de [Fundament:le] (chap. 8.10, "
            "figure 8.15)."),
    "Form mit {bezuege}": "Forme avec {bezuege}",
    "Verschiebung u_x": "[Verschiebung:Sg] u_x",
    "Verschiebung u_z": "[Verschiebung:Sg] u_z",
    "eine Zahl oder ein Bruch als Text wie «1/3»":
        "un nombre ou une fraction sous forme de texte, comme « 1/3 »",
    "{wo} hat keine Schichten.": "{wo} n’a pas de couches.",
    "Aussen daran der Wasserdruck.": "À l’extérieur, la pression de l’eau.",
    "Beim Ruhedruck gleitet der Boden nicht – es gibt keinen Gleitkeil.":
        "Au repos, [Boden:le] ne glisse pas – il n’y a pas de coin de [Gleiten:sg].",
    "Bemessungswerte je Meter Wand: {werte}.":
        "[Bemessungswert:Les] par mètre de [Wand:sg] : {werte}.",
    "Charakteristisch {E_h} und {E_v}, in der Tiefe {z}.":
        "[charakteristischer Wert:Les] {E_h} et {E_v}, à la profondeur {z}.",
    "Das Wasser {W}, in der Tiefe {z}.": "L’eau {W}, à la profondeur {z}.",
    "Heller der Teil aus der veränderlichen Auflast.":
        "Plus clair : la part due à [Auflast:le] variable.",
    "Links der Erddruck waagrecht, charakteristisch, in kN/m².":
        "À gauche, [Erddruck:le] horizontale, caractéristique, en kN/m².",
    "Links der Erdwiderstand waagrecht, charakteristisch, in kN/m².":
        "À gauche, [Erdwiderstand:le] horizontale, caractéristique, en kN/m².",
    (
        "Starr: gerechnet im Punkt K, {y} vom Rand des Streifens – seine Setzung ist die mittlere "
        "des Fundaments (Kap. 8.10, Bild 8.15)."):
        (
            "Rigide : calculé au point K, à {y} [Rand:du] de la semelle filante – son [Setzung:sg]"
            " est [Setzung:le] moyen de [Fundament:le] (chap. 8.10, figure 8.15)."),
    "Streifen, senkrecht zum Bild unendlich lang: Kräfte und Widerstände je Meter.":
        (
            "Semelle filante, infiniment longue perpendiculairement à l’image : forces et "
            "[Widerstand:pl] par mètre."),
    "Streifen, senkrecht zum Schnitt unendlich lang.":
        "Semelle filante, infiniment longue perpendiculairement [Schnitt:au].",
    "Ausmittig um {e_b} und {e_L}: gerechnet auf {b} und {L}, wo die Last mittig steht.":
        "Excentrée de {e_b} et {e_L} : [Berechnung:sg] sur {b} et {L}, où [Last:le] est centrée.",
    "Ausmittig um {e_b}: gerechnet auf {b}, wo die Last mittig steht.":
        "Excentrée de {e_b} : [Berechnung:sg] sur {b}, où [Last:le] est centrée.",
    (
        "Auf der Schräge wird weiter geschnitten: im Schnitt kurze Striche an ihr, im Grundriss "
        "zart die weiteren Nachweisschnitte."):
        (
            "Sur la partie inclinée, d’autres [Schnitt:pl] sont vérifiées : dans [Schnitt:le], de "
            "courts traits sur celle-ci ; dans [Grundriss:le], en trait fin, les autres "
            "[Nachweisschnitt:pl]."),
    (
        "Gestrichelt die Schnitte der Biegung, strichpunktiert die der Querkraft; die Pressung mit"
        " dem Gewicht von Fundament und Auflast."):
        (
            "En tirets, [Schnitt:les] de [Biegung:sg], en trait mixte, celles [Querkraft:du] ; la "
            "pression avec le poids [Fundament:du] et [Auflast:du]."),
    "Im Grundriss die Nachweisschnitte des Durchstanzens, der erste d_v/2 um die Stütze.":
        (
            "Dans [Grundriss:le], [Nachweisschnitt:les] [Durchstanzen:du], la première à d_v/2 "
            "autour [Stütze:du]."),
    "In der Bodenplatte ihr Schnitt, 0.5·d_v innerhalb der Vertiefung, wo die Platte einspringt.":
        (
            "Dans le radier, sa [Nachweisschnitt:sg], 0.5·d_v à l’intérieur de la surépaisseur, là"
            " où commence le radier, plus mince."),
    "Streifen, senkrecht zum Schnitt unendlich lang: Kräfte und Pressung je Meter.":
        (
            "[Fundament:Sg] filante, infiniment longue perpendiculairement à [Schnitt:le] : forces"
            " et pression par mètre."),
    "{name}, {faktor}: {N} – die Resultierende liegt nicht innerhalb der Sohle, keine Pressung.":
        (
            "{name}, {faktor} : {N} – la résultante ne se trouve pas à l’intérieur de "
            "[Fundamentsohle:le], pas de pression."),
    "{name}, {faktor}: {N}, {sigma}": "{name}, {faktor} : {N}, {sigma}",
    "Die Stäbe {stab} enden gerade: {l_g} bis vor den Rand fassen {l_bd}.":
        "[Stab:Les] {stab} se terminent droit : {l_g} jusqu’[Rand:au] suffisent pour {l_bd}.",
    "Die Stäbe {stab} sind am Rand aufgebogen und oben weitergeführt, {l_o}; {l_bd}.":
        "[Stab:Les] {stab} sont relevées [Rand:au] et prolongées en haut, {l_o} ; {l_bd}.",
    "Die Stäbe {stab} sind am Rand aufgebogen, {l_s}; {l_bd}.":
        "[Stab:Les] {stab} sont relevées [Rand:au], {l_s} ; {l_bd}.",
    "Charakteristische Schneelasten in kN/m² Grundriss; auf dem Gelände liegen {s_k}.":
        "[Schneelast:Pl] caractéristiques en kN/m² en plan ; sur le terrain : {s_k}.",
    "Kragt das Dach aus, kommt an seinem Rand der Überhang dazu: {Q}.":
        "Si [Dach:le] est en saillie, le débord s’ajoute à son [Rand:sg] : {Q}.",
    (
        "Lastmodell 2: Der Wind hat von einer Seite die Hälfte des Schnees weggetragen. Jedes der "
        "drei Bilder kann massgebend sein."):
        (
            "Schéma [Last:de] 2 : [Wind:le] a emporté la moitié [Schnee:du] d’un côté. Chacune des"
            " trois images peut être déterminante."),
    "Neben dem höheren Bau liegen {q}, das Dreieck reicht {l_s} weit.":
        "À côté [Gebäude:du] plus haut : {q}, et le triangle s’étend sur {l_s}.",
    "Reduktionsbeiwerte {psi_0}, {psi_1} und {psi_2}.":
        "Coefficients de réduction {psi_0}, {psi_1} et {psi_2}.",
    "Beiwerte der Tabelle {nummer}: {form}.": "Coefficients du tableau {nummer} : {form}.",
    "Charakteristische Winddrücke in kN/m², Druck positiv, Sog negativ; der Staudruck ist {q_p}.":
        (
            "Pressions caractéristiques [Wind:du] en kN/m², pression positive, succion négative ; "
            "[Staudruck:le] est {q_p}."),
    "Kräfte auf das ganze Gebäude: {Q_1} quer, {Q_2} längs, {Q_3} lotrecht.":
        (
            "Forces sur l’ensemble [Gebäude:du] : {Q_1} transversale, {Q_2} longitudinale, {Q_3} "
            "verticale."),
    (
        "Gestrichelt die gedachte Ebene am Ende der Fussplatte, rechts daran der Erddruck "
        "waagrecht, charakteristisch, in kN/m²; heller der Teil aus der veränderlichen Auflast."):
        (
            "En tirets, le plan fictif à l’extrémité de la semelle ; à sa droite, [Erddruck:le] "
            "horizontale, caractéristique, en kN/m² ; plus claire, la part due à [Auflast:le] "
            "variable."),
    "{fall}: {N}, {T}, {M} – die Resultierende liegt nicht innerhalb der Sohle, keine Pressung.":
        (
            "{fall} : {N}, {T}, {M} – la résultante ne se trouve pas dans [Fundamentsohle:le], pas"
            " de pression."),
    "{fall}: {N}, {T}, {M}, {e}, {sigma}": "{fall} : {N}, {T}, {M}, {e}, {sigma}",
    (
        "Die Pfeile sind die Gewichte, charakteristisch; unter der Sohle die Pressung mit den "
        "Beiwerten des gewählten Falls und wo ihre Resultierende steht. Alles je Meter Mauer."):
        (
            "Les vecteurs sont les poids, caractéristiques ; sous [Fundamentsohle:le], la pression"
            " avec les coefficients du cas choisi et l’endroit où agit sa résultante. Tout par "
            "mètre de mur."),
    "Kern|sohle": "[Querschnittskern:Sg]",
    "Gewicht ungünstig": "Poids défavorable",
    "Gewicht günstig": "Poids favorable",
    (
        "Bewehrung: Wand hinten {wh}, vorn {wv}; Fussplatte oben {po}, unten {pu}; längs {l} auf "
        "jeder Seite."):
        (
            "[Bewehrung:Sg] : [Wand:sg] à l’arrière {wh}, à l’avant {wv} ; semelle en haut {po}, "
            "en bas {pu} ; longitudinale {l} sur chaque face."),
    (
        "An der Rückseite der Erddruck waagrecht, charakteristisch, in kN/m²; heller der Teil aus "
        "der veränderlichen Auflast."):
        (
            "À la face arrière, [Erddruck:le] horizontale, caractéristique, en kN/m² ; plus "
            "claire, la part due à [Auflast:le] variable."),
    "Unbewehrter Beton, die Betonierfugen: {flaeche}.":
        "[Beton:Sg] non armé, [Betonierfuge:sg] {flaeche}.",
    "γ {gamma:.2f} · ψ₀ {psi_0:.2f} · ψ₁ {psi_1:.2f} · ψ₂ {psi_2:.2f}":
        "γ {gamma:.2f} · ψ₀ {psi_0:.2f} · ψ₁ {psi_1:.2f} · ψ₂ {psi_2:.2f}",
    "γ {sup:.2f} oder {inf:.2f}": "γ {sup:.2f} ou {inf:.2f}",
    "Eine Grösse «{groesse}» hat dieses System nicht. Möglich sind: {groessen}.":
        "Ce système n’a pas de grandeur « {groesse} ». Sont possibles : {groessen}.",
    "Eine Umhüllende gibt es nur im Balkensystem und im 3D-Balkensystem.":
        "Une enveloppe n’existe que dans [Balkensystem:le] et [Balkensystem:le] 3D.",
    "Am meisten bekommt eine Schraube in «{name}»: {F}, mit {M} in den Schrauben.":
        (
            "[Schraube:Le] le plus sollicité l’est dans « {name} » : {F}, avec {M} dans "
            "[Schraube:les]."),
    "Der Hebelarm von der Naht zu den Schrauben ist {z}.":
        "[Hebelarm:Le] entre [Naht:le] et [Schraube:les] est de {z}.",
    (
        "Hervorgehoben ist die Fläche, die drückt: neben Flansch und Steg reicht sie höchstens {c}"
        " weit."):
        (
            "L’aire qui appuie est mise en évidence : à côté [Flansch:du] et [Steg:du], elle "
            "s’étend sur {c} au plus."),
    "In der Mitte belastet trägt sie {N}.": "Chargée au milieu, elle porte {N}.",
    (
        "Die strichpunktierte Linie ist die Systemlinie. An der hintersten Schraube trägt das "
        "Knotenblech auf der Breite {b}."):
        (
            "La ligne en trait mixte est [Systemlinie:le]. Au droit [Schraube:du] le plus en "
            "arrière, [Knotenblech:le] porte sur la largeur {b}."),
    "Am meisten bekommt eine Schraube in «{name}»: {F}.":
        "[Schraube:Un] reçoit le plus dans « {name} » : {F}.",
    "Die Platte ist {b} breit und kragt neben dem Steg {a} bis zu den Schrauben aus.":
        (
            "[Stirnplatte:Le] a une largeur de {b} et dépasse de {a} à côté [Steg:du] jusqu’aux "
            "[Schraube:pl]."),
    "Am Trägersteg bekommt eine Schraube am meisten in «{name}»: {F}, mit {M} in allen zusammen.":
        (
            "Sur [Steg:le] [Träger:du], [Schraube:un] reçoit le plus dans « {name} » : {F}, avec "
            "{M} dans tous ensemble."),
    (
        "Am tragenden Bauteil bekommt eine am meisten in «{name}»: {F}, mit {M} in den Schrauben "
        "eines Winkels."):
        (
            "Sur [Bauteil:le] porteur, il reçoit le plus dans « {name} » : {F}, avec {M} dans "
            "[Schraube:les] d’[Winkelprofil:un]."),
    "Am meisten bekommt ein Stift in «{name}»: {F}, mit {M} in allen zusammen.":
        "Une tige reçoit le plus dans « {name} » : {F}, avec {M} dans toutes ensemble.",
    "Der Hebelarm vom Gelenk zu den Stiften ist {z}.":
        "[Hebelarm:Le] entre [Gelenk:le] et les tiges est de {z}.",
    "Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen auf einer Seite.":
        (
            "[Schraube:Un] est le plus sollicité dans « {name} » : {F}, avec {M} dans tous ceux "
            "d’un côté."),
    (
        "Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu den Bolzen "
        "ist {z}."):
        (
            "La moitié droite de l’aboutage est représentée. [Hebelarm:Le] de son milieu "
            "[Schraube:aux] est de {z}."),
    "Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen zusammen.":
        "[Schraube:Un] est le plus sollicité dans « {name} » : {F}, avec {M} dans tous ensemble.",
    "Hervorgehoben ist die Fläche, die drückt: {b} breit und {l} lang.":
        "La surface qui appuie est mise en évidence : {b} de largeur et {l} de longueur.",
    "Hervorgehoben ist die Stirn, die drückt. Das Vorholz schert auf {a} ab.":
        "Le bout qui appuie est mis en évidence. Le débord cède par [Schub:sg] sur {a}.",
    "Am meisten Zug bekommen die Anker in «{name}»: {T_Ed} auf einer Seite, {F} je Anker.":
        (
            "[Ankerschraube:Les] reçoivent le plus de traction dans « {name} » : {T_Ed} d’un côté,"
            " {F} par [Ankerschraube:sg]."),
    "Hervorgehoben sind die Streifen, die unter den Flanschen drücken: jeder trägt {C}.":
        "En évidence, les bandes qui appuient sous [Flansch:les] : chacune porte {C}.",
    "Durch die Fuge gehen im Streifen {A}, auf alle Lagen zusammen.":
        "Dans la bande, {A} traversent le joint, toutes nappes confondues.",
    "Der Stützenschuh ist nicht gezeichnet: seine Form steht im Datenblatt.":
        "Le pied de poteau n’est pas dessiné : sa forme figure dans la fiche technique.",
    (
        "Hervorgehoben ist die Fläche, die drückt: neben der Stütze reicht sie höchstens {c} weit."
        " Sie trägt {N}."):
        (
            "En évidence, la surface qui appuie : à côté [Stütze:du], elle s’étend sur {c} au "
            "plus. Elle porte {N}."),
    "Unter der Schwelle tragen Mörtel und Beton {N} im Streifen.":
        "Sous [Schwelle:le], [Mörtel:sg] et [Beton:sg] portent {N} dans la bande.",
    "Die Anker sind nur angedeutet: ihre Form steht im Datenblatt.":
        "[Verankerung:Les] ne sont qu’indiqués : leur forme figure dans la fiche technique.",
    (
        "Am meisten bekommt ein Flansch des Trägers in «{name}»: {H}. Im Schubfeld der Stütze "
        "wirkt dann {V}."):
        (
            "C’est dans « {name} » qu’[Flansch:un] [Träger:du] reçoit le plus : {H}. Dans "
            "[Schubfeld:le] [Stütze:du] agit alors {V}."),
    (
        "Am meisten bekommen die Laschen an einem Flansch in «{name}»: {F}. Den Schrauben am Steg "
        "bleiben {V} und {M}."):
        (
            "[Lasche:Les] sur une [Flansch:sg] reçoivent le plus dans « {name} » : {F}. Il reste "
            "{V} et {M} pour [Schraube:les] sur [Steg:le]."),
    (
        "In «{name}» gehen {N} durch die Fuge von Stück zu Stück. Die Laschen halten quer {V} und "
        "tragen das Moment {M}."):
        (
            "Dans « {name} », {N} passe d’une pièce à l’autre par contact. [Lasche:Les] tiennent "
            "{V} transversalement et portent [Moment:le] {M}."),
    "Am meisten bekommen die Schrauben in «{name}»: {druck} Druck je Schraube.":
        "Les vis reçoivent le plus dans « {name} » : {druck} de compression par vis.",
    "Am meisten bekommen die Schrauben in «{name}»: {zug} Zug je Schraube.":
        "Les vis reçoivent le plus dans « {name} » : {zug} de traction par vis.",
    "Am meisten bekommen die Schrauben in «{name}»: {zug} Zug und {druck} Druck je Schraube.":
        (
            "Les vis reçoivent le plus dans « {name} » : {zug} de traction et {druck} de "
            "compression par vis."),
    (
        "Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit {M} in allen "
        "zusammen."):
        (
            "Les deux clous d’un endroit reçoivent le plus dans « {name} » : {F}, avec {M} dans "
            "tous ensemble."),
    "Der Hebelarm vom Gelenk zu den Nägeln ist {z}. Ein Nagel steckt {s} tief im Holz.":
        (
            "[Hebelarm:Le] entre [Gelenk:le] et les clous est de {z}. Un clou pénètre de {s} dans "
            "[Holz:le]."),
    (
        "Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit {M} in allen auf "
        "einer Seite."):
        (
            "Les deux clous d’un endroit reçoivent le plus dans « {name} » : {F}, avec {M} dans "
            "tous ceux d’un côté."),
    (
        "Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu den Nägeln "
        "ist {z}. Ein Nagel steckt {s} tief im Stab."):
        (
            "La moitié droite de l’aboutage est représentée. [Hebelarm:Le] de son milieu aux clous"
            " est de {z}. Un clou pénètre de {s} dans [Stab:le]."),
    (
        "Das Blechteil ist nur angedeutet: wie dick es ist und wo genau seine Nägel sitzen, steht "
        "im Datenblatt."):
        (
            "La pièce en [Blech:sg] n’est qu’esquissée : son épaisseur et la position exacte de "
            "ses clous figurent dans la fiche technique."),
    "Hervorgehoben ist die Fläche, die drückt: sie trägt {N}. Der Steg darüber leitet {F} ein.":
        (
            "L’aire qui appuie est mise en évidence : elle porte {N}. [Steg:Le] au-dessus "
            "introduit {F}."),
    (
        "In der Ansicht zeigt die Linie, wie die Last in die Stütze geht; oben hält sie das "
        "Zugband mit {A}. Die Bügel sind nicht gezeichnet."):
        (
            "Sur l’élévation, la ligne montre comment [Last:le] passe dans [Stütze:le] ; en haut, "
            "[Zugband:le] avec {A} la retient. Les [Bügel:pl] ne sont pas dessinés."),
    (
        "In der Ansicht zeigt die Linie, wie die Auflagerkraft nach oben zu den Bügeln geht. Diese"
        " haben zusammen {A}, das Zugband der Nase {B}. Die übrigen Bügel sind nicht gezeichnet."):
        (
            "Sur l’élévation, la ligne montre comment [Auflagerkraft:le] monte vers les "
            "[Bügel:pl]. Ceux-ci ont au total {A}, [Zugband:le] du nez {B}. Les autres [Bügel:pl] "
            "ne sont pas dessinés."),
    (
        "Im Schnitt zeigt die Linie, wo die Querkraft angreift. Die Bolzen halten {h} tief, und "
        "der Beton bricht mit ihnen bis {c} daneben aus."):
        (
            "Dans [Schnitt:le], la ligne montre où agit [Querkraft:le]. Les goujons tiennent à {h}"
            " de profondeur, et [Beton:le] s’arrache avec eux jusqu’à {c} à côté."),
    (
        "Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten ebenso auf der anderen Seite: "
        "die zwei Kräfte liegen {z} auseinander."):
        (
            "En haut, [Stütze:le] appuie contre [Wand:le] sur une hauteur de {h}, et de même en "
            "bas de l’autre côté : les deux forces sont distantes de {z}."),
    (
        "Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten geht die Kraft am Fuss in die "
        "Platte: die zwei liegen {z} auseinander."):
        (
            "En haut, [Stütze:le] appuie contre [Wand:le] sur une hauteur de {h} ; en bas, la "
            "force passe dans la [Platte:sg] au pied : les deux sont distantes de {z}."),
    "Unter dem Knoten wirkt in der Stütze {N}, zwischen den Anschlüssen höchstens {V}.":
        "Sous [Knoten:le], {N} agit dans [Stütze:le] ; entre les raccords, au plus {V}.",
    (
        "Die strichpunktierte Linie ist die Systemlinie. Am Anfang des Rohrs trägt das Knotenblech"
        " auf der Breite {b}."):
        (
            "La ligne en trait mixte est [Systemlinie:le]. Au début [Rohr:du], [Knotenblech:le] "
            "porte sur la largeur {b}."),
    "Am meisten geht in «{name}» durch eine Fuge: {F}.":
        "Dans « {name} », la plus grande force dans une liaison est {F}.",
}
