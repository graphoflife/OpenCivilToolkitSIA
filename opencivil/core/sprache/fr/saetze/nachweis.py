# Die Sätze aus opencivil/nachweis/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    " Geneigte Spannglieder: V_p = {befund_glieder_fall_name:.1f} kN.":
        " [Spannglied:Pl] inclinés : V_p = {befund_glieder_fall_name:.1f} kN.",
    "(25), Querkraft und Torsion zusammen.": "(25), [Querkraft:sg] et [Torsion:sg] combinés.",
    "(26) über die ganze Breite b": "(26) sur toute la largeur b",
    ", volle Verdübelung": ", [Verdübelung:sg] complète",
    "; im Rechteckrohr beide Stege": " ; dans [Rohr:le] rectangulaire les deux [Steg:pl]",
    "Abminderung {wo}": "Réduction {wo}",
    "Abstand der Momentennullpunkte": "Distance entre les points de [Moment:sg] nul",
    "Ausnutzung, zweiachsig": "Taux d’utilisation, biaxial",
    "Baustahl und Betonstahl – der Beton trägt keinen Zug":
        "[Baustahl:Sg] et [Betonstahl:sg] – [Beton:le] ne reprend pas de traction",
    "Bedeutung": "Signification",
    "Bei N_Ed = {n:.1f} kN, in der Richtung des Moments.":
        "Pour N_Ed = {n:.1f} kN, dans la direction [Moment:du].",
    "Beiwert der Holzfeuchte": "Coefficient d’humidité [Holz:du]",
    "Beiwert der Interaktion um {a}, höchstens 1":
        "Coefficient d’interaction autour de {a}, au plus 1",
    "Beiwert {wo}": "Coefficient {wo}",
    "Beton mit f_ck = {f_ck:g} N/mm² über C50/60":
        "[Beton:Sg] avec f_ck = {f_ck:g} N/mm² au-delà de C50/60",
    "Beton und Betonstahl – das Blech zählt gedrückt nicht":
        "[Beton:Sg] et [Betonstahl:sg] – [Blech:le] ne compte pas en compression",
    "Betonstahl {stahl.name}": "[Betonstahl:Sg] {stahl.name}",
    "Bewehrungsmass": "Quantité [Bewehrung:de]",
    "Bewehrungsmass je Kubikmeter Beton": "Quantité [Bewehrung:de] par mètre cube [Beton:de]",
    "Bezogene Druckzonenhöhe": "[Druckzonenhöhe:Sg] relative",
    "Bezogene Druckzonenhöhe bei N_Ed = 0, Zug {seite}":
        "[Druckzonenhöhe:Sg] relative pour N_Ed = 0, traction {seite}",
    "Bezogene Druckzonenhöhe bei N_Ed = 0, {seite.beschriftung}":
        "[Druckzonenhöhe:Sg] relative pour N_Ed = 0, {seite.beschriftung}",
    "Bezogene Druckzonenhöhe – {l.nummer}. Lage": "[Druckzonenhöhe:Sg] relative – nappe {l.nummer}",
    "Bezogene Druckzonenhöhe, Zug {seite}": "[Druckzonenhöhe:Sg] relative, traction {seite}",
    "Bezogene Druckzonenhöhe, {seite.beschriftung}":
        "[Druckzonenhöhe:Sg] relative, {seite.beschriftung}",
    "Bezogene Schlankheit um {a}, höchstens {vs.LAMBDA_BIS:g}":
        "[Schlankheit:Sg] relatif autour de {a}, au plus {vs.LAMBDA_BIS:g}",
    "Biegesteifigkeit": "[Biegesteifigkeit:Sg]",
    "Biegesteifigkeit um {a}, für die Schlankheit":
        "[Biegesteifigkeit:Sg] autour de {a}, pour [Schlankheit:le]",
    "Biegewiderstand um {a}": "[Biegewiderstand:Sg] autour de {a}",
    "Biegewiderstand um {a}, mit dem Höhenbeiwert":
        "[Biegewiderstand:Sg] autour de {a}, avec le coefficient de hauteur",
    "Biegung": "[Biegung:Sg]",
    "Biegung und Normalkraft": "[Biegung:Sg] et [Normalkraft:sg]",
    "Biegung und Normalkraft – {analyse.name}": "[Biegung:Sg] et [Normalkraft:sg] – {analyse.name}",
    "Blech": "[Blech:Sg]",
    "Blech und Betonstahl – der Beton trägt keinen Zug":
        "[Blech:Sg] et [Betonstahl:sg] – [Beton:le] ne reprend pas de traction",
    "Bügel: ρ_w = {rho} < ρ_w,min = {rho_min} ({referenz}).":
        "[Bügel:Pl] : ρ_w = {rho} < ρ_w,min = {rho_min} ({referenz}).",
    "Bügel: ρ_w = {rho} ≥ ρ_w,min = {rho_min}.": "[Bügel:Pl] : ρ_w = {rho} ≥ ρ_w,min = {rho_min}.",
    "Bügelgehalt": "Taux d’[Bügel:pl]",
    "Das Rohr kippt mit dem α_D der Walzprofile – nach Vorgabe, nicht nachgeschlagen.":
        (
            "Pour [Kippen:le], [Rohr:le] prend l’α_D des [Profil:pl] laminés – par défaut, non "
            "vérifié dans [Norm:le]."),
    (
        "Das Rundrohr gilt als warmgefertigt, Kurve a – nach Vorgabe, nicht nachgeschlagen. Für "
        "ein kaltgefertigtes Kurve c wählen."):
        (
            "[Rohr:Le] circulaire est considéré comme fini à chaud, courbe a – par défaut, non "
            "vérifié dans [Norm:le]. Pour [Rohr:un] formé à froid, choisir la courbe c."),
    (
        "Den Nettoquerschnitt nach (39) prüft das Werkzeug nicht: gerechnet wird der gezeichnete "
        "Querschnitt nach (38) – nach Vorgabe, nicht nachgeschlagen."):
        (
            "L’outil ne vérifie pas [Querschnitt:le] nette selon (39) : [Berechnung:le] porte sur "
            "[Querschnitt:le] dessinée selon (38) – par défaut, non vérifié dans [Norm:le]."),
    (
        "Der wirksame Querschnitt entsteht in einem Schritt aus den Spannungen des "
        "Bruttoquerschnitts; je Blech fällt ein Streifen der gedrückten Zone weg, beim einseitig "
        "gehaltenen am freien Ende – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Querschnitt:Le] efficace est obtenue en une seule étape à partir [Spannung:des] "
            "[Querschnitt:du] brute ; dans chaque [Blech:sg], une bande [Druckzone:du] est "
            "supprimée, à l’extrémité libre pour [Blech:un] maintenue d’un seul côté – par défaut,"
            " non vérifié dans [Norm:le]."),
    "Deviationsmoment": "Produit d’inertie",
    (
        "Die Biegespannung je Achse an der weitesten Faser, y und z als Hauptachsen – beim "
        "Rechteck M/W, bei einem anderen Querschnitt auf der sicheren Seite (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "[Spannung:Le] [Biegung:de] par [Achse:sg] à la fibre extrême, y et z comme [Achse:pl]"
            " principaux – M/W pour un rectangle, du côté de la sécurité pour [Querschnitt:un] "
            "d’une autre forme (par défaut, non vérifié dans [Norm:le])."),
    (
        "Die Klasse an der plastischen Nulllinie des Lastfalls – nach Vorgabe, nicht "
        "nachgeschlagen: die Norm sagt nicht, bei welcher Laststufe α gilt."):
        (
            "[Sorte:Le] à [Nulllinie:le] plastique [Lastfall:du] – par défaut, non vérifié dans "
            "[Norm:le] : [Norm:le] ne dit pas à quel niveau [Last:de] α s’applique."),
    (
        "Die Klasse je Lastfall aus diesen beiden Zuständen – nach Vorgabe, nicht nachgeschlagen: "
        "die Norm sagt nicht, bei welcher Laststufe α und ψ gelten."):
        (
            "[Sorte:Le] par [Lastfall:sg] à partir de ces deux états – par défaut, non vérifié "
            "dans [Norm:le] : [Norm:le] ne dit pas à quel niveau [Last:de] α et ψ s’appliquent."),
    (
        "Die Kriechzahl φ ist eine Annahme, Vorgabe {KRIECHZAHL:g}: sie hängt von Feuchte, "
        "Abmessungen, Betonfestigkeit und dem Alter bei Belastung ab (SIA 262:2025, 3.1.2.5.1; "
        "3.1.2.6.2, (13)) – prüfen, ob sie zum Bauteil passt. Das Schwinden rechnet das Werkzeug "
        "nicht."):
        (
            "[Kriechzahl:Le] φ est [Annahme:un], valeur par défaut {KRIECHZAHL:g} : il dépend de "
            "l’humidité, des dimensions, [Druckfestigkeit:du] [Beton:du] et de l’âge au chargement"
            " (SIA 262:2025, 3.1.2.5.1 ; 3.1.2.6.2, (13)) – vérifier qu’il convient [Bauteil:au]. "
            "L’outil ne calcule pas [Schwinden:le]."),
    (
        "Die Lamellen liegen parallel zu y: k_h gilt für die Biegung um y, mit der Höhe in z – "
        "nach Vorgabe, nicht nachgeschlagen. k_sys nimmt das Werkzeug nicht."):
        (
            "Les lamelles sont parallèles à y : k_h s’applique à [Biegung:le] autour de y, avec la"
            " hauteur selon z – par défaut, non vérifié dans [Norm:le]. L’outil ne prend pas en "
            "compte k_sys."),
    (
        "Die Stablänge in Figur 3 ist die Knicklänge; χ_D mindert in (62) und (63) den Widerstand "
        "um die starke Achse – nach Vorgabe, nicht nachgeschlagen."):
        (
            "La longueur [Stab:de] de la figure 3 est [Knicklänge:le] ; dans (62) et (63), χ_D "
            "réduit [Widerstand:le] autour de [Achse:le] fort – par défaut, non vérifié dans "
            "[Norm:le]."),
    (
        "Die relative Schlankheit beim Knicken und beim Kippen mit f_c,0,k, f_m,k und E_0,05 aus "
        "Anhang B, ohne η_w; beim Brettschichtholz mindert k_h auch in (37) und (38) – nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "[Schlankheit:Le] relatif pour [Knicken:le] et [Kippen:le] avec f_c,0,k, f_m,k et "
            "E_0,05 de l’annexe B, sans η_w ; pour [Holz:le] lamellé-collé, k_h réduit aussi dans "
            "(37) et (38) – par défaut, non vérifié dans [Norm:le]."),
    (
        "Dieselbe Minderung für jedes Profil und jede Richtung, auch für die Normalkraft, und in "
        "den Klassen 3 und 4 statt der Vergleichsspannung – nach Vorgabe, nicht nachgeschlagen."):
        (
            "La même réduction pour chaque [Profil:sg] et chaque direction, aussi pour "
            "[Normalkraft:le], et dans [Sorte:les] 3 et 4 au lieu [Spannung:du] équivalente – par "
            "défaut, non vérifié dans [Norm:le]."),
    "Druckdiagonale": "[Druckdiagonale:Sg]",
    "Druckwiderstand": "[Widerstand:Sg] en compression",
    "Druckwiderstand bei M_Ed = 0": "[Widerstand:Sg] en compression pour M_Ed = 0",
    "Druckwiderstand bei gleichmässiger Dehnung":
        "[Widerstand:Sg] en compression pour [Dehnung:un] uniforme",
    "Druckwiderstand der Blechverbunddecke, ohne Knicken":
        "[Widerstand:Sg] en compression [Blechverbunddecke:du], sans [Knicken:sg]",
    "Druckwiderstand des Querschnitts": "[Widerstand:Sg] en compression [Querschnitt:du]",
    "Druckwiderstand des Querschnitts, ohne Knicken":
        "[Widerstand:Sg] en compression [Querschnitt:du], sans [Knicken:sg]",
    "Druckwiderstand des Verbundquerschnitts, ohne Knicken":
        "[Widerstand:Sg] en compression [Querschnitt:du] mixte, sans [Knicken:sg]",
    "Druckwiderstand, ohne Knicken": "[Widerstand:Sg] en compression, sans [Knicken:sg]",
    "Druckzonenhöhe": "[Druckzonenhöhe:Sg]",
    "Duktilität": "[Duktilität:Sg]",
    "Duktilität – {analyse.name}": "[Duktilität:Sg] – {analyse.name}",
    "Duktilität – {nummer}. Lage": "[Duktilität:Sg] – nappe {nummer}",
    "Dübel": "[Dübel:Pl]",
    "Dübelwiderstand": "[Widerstand:Sg] [Dübel:du]",
    "Ebene": "Plan",
    (
        "Ein Profil rechnet ganz mit der Fliessgrenze seines dicksten Blechs, Vollstahl und eine "
        "frei gezeichnete Fläche mit der ihrer kleinsten Breite – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "[Profil:Un] est calculé entièrement avec [Fliessgrenze:le] de sa [Blech:sg] la plus "
            "épaisse, l’acier plein et une surface dessinée librement avec celle de leur plus "
            "petite largeur – par défaut, non vérifié dans [Norm:le]."),
    "Einlage {einlage_formatiert} mm {if_d_v_d_else} d/6 = {groesse_aus_si_d_mm} mm.":
        "Élément noyé {einlage_formatiert} mm {if_d_v_d_else} d/6 = {groesse_aus_si_d_mm} mm.",
    "Element": "Élément",
    "Elemente": "Éléments",
    "Erfüllungsgrad Biegung und Normalkraft":
        "[Erfüllungsgrad:Sg], [Biegung:sg] et [Normalkraft:sg]",
    "Erfüllungsgrad Bügelgehalt": "[Erfüllungsgrad:Sg], taux d’[Bügel:pl]",
    "Erfüllungsgrad Duktilität": "[Erfüllungsgrad:Sg], [Duktilität:sg]",
    "Erfüllungsgrad Knicken": "[Erfüllungsgrad:Sg], [Knicken:sg]",
    "Erfüllungsgrad Längsschub": "[Erfüllungsgrad:Sg], [Längsschub:sg]",
    "Erfüllungsgrad Querkraft": "[Erfüllungsgrad:Sg], [Querkraft:sg]",
    "Erfüllungsgrad Querkraft und Torsion": "[Erfüllungsgrad:Sg], [Querkraft:sg] et [Torsion:sg]",
    "Erfüllungsgrad Querkraft {richtung.beschriftung}":
        "[Erfüllungsgrad:Sg], [Querkraft:sg] {richtung.beschriftung}",
    "Erfüllungsgrad Teilung – {l.nummer}. Lage":
        "[Erfüllungsgrad:Sg], [Teilung:sg] – nappe {l.nummer}",
    "Erfüllungsgrad Verdübelung": "[Erfüllungsgrad:Sg], [Verdübelung:sg]",
    "Erfüllungsgrad Verformung": "[Erfüllungsgrad:Sg], [Verformung:sg]",
    "Erfüllungsgrad lichter Abstand – {l.nummer}. Lage":
        "[Erfüllungsgrad:Sg], distance libre – nappe {l.nummer}",
    "Erfüllungsgrad sprödes Versagen": "[Erfüllungsgrad:Sg], [Bruch:sg] fragile",
    "Erfüllungsgrad {benennung} – {n}. Lage": "[Erfüllungsgrad:Sg], {benennung} – nappe {n}",
    "Erfüllungsgrad {benennung} – {n}. Lage {r}":
        "[Erfüllungsgrad:Sg], {benennung} – nappe {n} {r}",
    "Erfüllungsgrad {f.art} {richtung.beschriftung} – {f.fall} (keine Bewehrung)":
        "[Erfüllungsgrad:Sg], {f.art} {richtung.beschriftung} – {f.fall} (pas [Bewehrung:de])",
    "Erfüllungsgrad {grenze.thema}{ort.beschriftung}":
        "[Erfüllungsgrad:Sg], {grenze.thema}{ort.beschriftung}",
    "Erfüllungsgrad {richtung.beschriftung}": "[Erfüllungsgrad:Sg] {richtung.beschriftung}",
    "Erfüllungsgrad {self.BENENNUNG}": "[Erfüllungsgrad:Sg], {self.BENENNUNG}",
    "Erfüllungsgrad {self.BENENNUNG} – ganzer Querschnitt":
        "[Erfüllungsgrad:Sg], {self.BENENNUNG} – [Querschnitt:sg] entière",
    "Erfüllungsgrad {self.langname}": "[Erfüllungsgrad:Sg], {self.langname}",
    "Erhöht": "Accrue",
    "Feuchteklasse {self.feuchte.value} (Tabelle 3): {self.feuchte.erklaerung}":
        "[Feuchteklasse:Sg] {self.feuchte.value} (tableau 3) : {self.feuchte.erklaerung}",
    "Feuchteklasse {werte.feuchte.value}": "[Feuchteklasse:Sg] {werte.feuchte.value}",
    (
        "Frei gezeichnet aus Baustahl: {namen}. Wie diese Flächen gehalten sind, weiss das "
        "Werkzeug nicht: wo sie gedrückt sind, liegen sie über Klasse 2, und der "
        "Verbundquerschnitt rechnet dort nicht plastisch. Querkraft tragen nur Profile."):
        (
            "Dessiné librement en [Baustahl:sg] : {namen}. L’outil ne sait pas comment ces "
            "surfaces sont maintenues : là où elles sont comprimées, elles dépassent [Sorte:le] 2,"
            " et [Querschnitt:le] mixte n’y est pas calculée plastiquement. Seuls [Profil:les] "
            "reprennent [Querkraft:le]."),
    (
        "Frei gezeichnet: {namen}. Wie diese Flächen gehalten sind, weiss das Werkzeug nicht: wo "
        "sie gedrückt sind, rechnet der Querschnitt höchstens elastisch, in Klasse 3, und ihr "
        "Beulen ist nicht geprüft. {schub_satz}"):
        (
            "Dessiné librement : {namen}. L’outil ne sait pas comment ces surfaces sont "
            "maintenues : là où elles sont comprimées, [Querschnitt:le] est calculée au plus "
            "élastiquement, en [Sorte:sg] 3, et leur [Beulen:sg] n’est pas vérifié. {schub_satz}"),
    "Für (29) fehlt diesem Lastfall noch L_e, der Abstand der Momentennullpunkte.":
        (
            "Pour (29), il manque encore à ce [Lastfall:sg] L_e, la distance entre les points de "
            "[Moment:sg] nul."),
    "Für den Längsschub fehlt noch {ls.fehlt_in_worten} – {KACHEL}.":
        "Pour [Längsschub:le], il manque encore {ls.fehlt_in_worten} – {KACHEL}.",
    "Für die Schlankheit L/d_p fehlt noch die Spannweite L – {KACHEL}.":
        "Pour [Schlankheit:le] L/d_p, il manque encore [Spannweite:le] L – {KACHEL}.",
    (
        "Gegen das lokale Beulen: {zeichen} = {wert:.1f}, höchstens {wie} = {grenze:.1f} mit ε = "
        "{s.eps:.3f} ({vs.REFERENZ_BEULEN})."):
        (
            "Contre [Beulen:le] local : {zeichen} = {wert:.1f}, au plus {wie} = {grenze:.1f} avec "
            "ε = {s.eps:.3f} ({vs.REFERENZ_BEULEN})."),
    "Geneigte Spannglieder": "[Spannglied:Pl] inclinés",
    (
        "Gerissen: x = {erg_x:.1f} mm, z = {erg_hebelarm:.1f} mm, σ_s,adm = {erg_sigma_s_adm:.0f} "
        "N/mm² → M_s,adm = {erg_m_s_adm:.1f} kNm {if_v_erfuellt_else} M_Riss = "
        "{m_riss_groesse_si:.1f} kNm."):
        (
            "Fissuré : x = {erg_x:.1f} mm, z = {erg_hebelarm:.1f} mm, σ_s,adm = "
            "{erg_sigma_s_adm:.0f} N/mm² → M_s,adm = {erg_m_s_adm:.1f} kNm {if_v_erfuellt_else} "
            "M_Riss = {m_riss_groesse_si:.1f} kNm."),
    (
        "Gezogenster Betonpunkt: y = {ecke.punkt[0]:g} mm, z = {ecke.punkt[1]:g} mm "
        "({ecke.stoff.name})."):
        (
            "Point [Beton:du] le plus tendu : y = {ecke.punkt[0]:g} mm, z = {ecke.punkt[1]:g} mm "
            "({ecke.stoff.name})."),
    "Glied": "[Spannglied:Sg]",
    "Grenze": "Limite",
    "Grenze der bezogenen Druckzonenhöhe": "Limite de [Druckzonenhöhe:le] relative",
    "Grenze in (25)": "Limite dans (25)",
    "Grenzen nach": "Limites selon",
    "Grösse": "Grandeur",
    "Grösste aufnehmbare Druckkraft": "[Druckkraft:Sg] maximale pouvant être reprise",
    "Grösste aufnehmbare Druckkraft ({richtung.beschriftung})":
        "[Druckkraft:Sg] maximale pouvant être reprise ({richtung.beschriftung})",
    "Grösste aufnehmbare Zugkraft": "[Zugkraft:Sg] maximale pouvant être reprise",
    "Grösste aufnehmbare Zugkraft ({richtung.beschriftung})":
        "[Zugkraft:Sg] maximale pouvant être reprise ({richtung.beschriftung})",
    "Grösster Achsabstand – {n}. Lage": "Entraxe maximal – nappe {n}",
    "Grösster negativer Momentenwiderstand ({richtung.beschriftung})":
        "[Moment:Sg] résistant négatif maximal ({richtung.beschriftung})",
    "Grösster positiver Momentenwiderstand ({richtung.beschriftung})":
        "[Moment:Sg] résistant positif maximal ({richtung.beschriftung})",
    "Handrechnung mit Bemessungswerten": "[Handrechnung:Sg] avec [Bemessungswert:des]",
    "Hoch": "Élevée",
    "Höhenbeiwert des Brettschichtholzes": "Coefficient de hauteur [Holz:du] lamellé-collé",
    (
        "In Klasse 4 zählt der ganze Druckgurt, obwohl Anhang B.5 nur die mitwirkenden Teile "
        "zulässt: ohne die übrigen wäre sein Trägheitsradius grösser – eine Vereinfachung auf der "
        "sicheren Seite."):
        (
            "En [Sorte:sg] 4, toute [Flansch:le] comprimée compte, bien que l’annexe B.5 n’admette"
            " que les parties participantes : sans les autres, son rayon de giration serait plus "
            "grand – une simplification du côté de la sécurité."),
    "Je Richtung gegen V_Rd der Profile.": "Par direction, comparé à V_Rd [Profil:des].",
    "Keine Bewehrung in {self.richtung.beschriftung} → Widerstand 0, nicht erfüllt.":
        "[Bewehrung:Aucun] en {self.richtung.beschriftung} → [Widerstand:sg] 0, non satisfait.",
    "Keine Zugbewehrung unter x = h/2 → Eckpunkt x = h/2 entfällt.":
        "[Zugbewehrung:Aucun] sous x = h/2 → le sommet x = h/2 disparaît.",
    "Kennzahlen": "Indicateurs",
    "Kippen": "[Kippen:Sg]",
    "Kippen eines Holzträgers": "[Kippen:Sg] d’[Träger:un] en [Holz:sg]",
    "Kipplänge": "[Kipplänge:Sg]",
    "Klasse": "[Sorte:Sg]",
    "Klasse {x.klasse}, massgebend {massgebend}{bei}.":
        "[Sorte:Sg] {x.klasse}, déterminant {massgebend}{bei}.",
    "Klasse {x.klasse}, ohne Moment.": "[Sorte:Sg] {x.klasse}, sans [Moment:sg].",
    "Klasse {x.klasse}, {if_vier_else}, bei N_Ed = {x_n:.1f} kN.":
        "[Sorte:Sg] {x.klasse}, {if_vier_else}, pour N_Ed = {x_n:.1f} kN.",
    "Klasse {x.klasse}: schon N_Ed allein überschreitet den Widerstand.":
        "[Sorte:Sg] {x.klasse} : N_Ed seul dépasse déjà [Widerstand:le].",
    "Klasse {x.klasse}: schon N_Ed allein überschreitet {if_vier_else}.":
        "[Sorte:Sg] {x.klasse} : N_Ed seul dépasse déjà {if_vier_else}.",
    "Kleinster Verdübelungsgrad": "Degré de [Verdübelung:sg] minimal",
    "Kleinster lichter Abstand – {n}. Lage": "Distance libre minimale – nappe {n}",
    "Knicken": "[Knicken:Sg]",
    "Knicken und Kippen": "[Knicken:Sg] et [Kippen:sg]",
    "Knicken – {fall.name}": "[Knicken:Sg] – {fall.name}",
    "Knicken – {fall.name}, {fall.richtung.beschriftung}":
        "[Knicken:Sg] – {fall.name}, {fall.richtung.beschriftung}",
    "Knickwiderstand": "[Widerstand:Sg] [Knicken:au]",
    "Konstruktive Regeln": "Règles constructives",
    "Kopfbolzendübel": "Goujons à tête",
    "Kriechzahl": "[Kriechzahl:Sg]",
    (
        "Kürzester Abstand (normiert) a = {abstand:.3f}; nächster Punkt N = {_in_stelle_geo}, M = "
        "{_in_stelle_geo_moment}."):
        (
            "Distance la plus courte (normée) a = {abstand:.3f} ; point le plus proche N = "
            "{_in_stelle_geo}, M = {_in_stelle_geo_moment}."),
    (
        "L/d_p liegt über {bd.SCHLANKHEIT:g}: die Durchbiegung ist zu rechnen (5.4.4.2) – das "
        "Werkzeug rechnet sie für die Decke noch nicht."):
        (
            "L/d_p dépasse {bd.SCHLANKHEIT:g} : [Durchbiegung:le] doit être calculée (5.4.4.2) – "
            "l’outil ne la calcule pas encore pour [Decke:le]."),
    "Lastfall «{fall.name}»": "[Lastfall:Sg] « {fall.name} »",
    "Lichter Abstand": "Distance libre",
    "Lichter Abstand – {n}. Lage": "Distance libre – nappe {n}",
    "Länge der Stütze": "Longueur [Stütze:du]",
    "Längsschub": "[Längsschub:Sg]",
    "Längsschubwiderstand": "[Widerstand:Sg] [Längsschub:au]",
    "Längsschubwiderstand nach der m-k-Methode":
        "[Widerstand:Sg] [Längsschub:au] selon [Verfahren:le] m-k",
    "Längszugkraft": "[Zugkraft:Sg] longitudinale",
    "Längszugkraft aus Querkraft und Torsion – {f.name}":
        "[Zugkraft:Sg] longitudinale due [Querkraft:au] et à [Torsion:le] – {f.name}",
    "M-N-Nachweis {richtung.beschriftung} – {querschnitt.name}":
        "[Nachweis:Sg] M-N {richtung.beschriftung} – {querschnitt.name}",
    "M_Rd bei N = 0 gegen das Rissmoment.": "M_Rd pour N = 0 comparé [Rissmoment:au].",
    "Massgebend {w.name}, α = {r.alpha}°.{glieder}":
        "Déterminant {w.name}, α = {r.alpha}°.{glieder}",
    (
        "Mit Querkraft in y und in z zählt τ_d = √(τ_y² + τ_z²), als lägen die beiden grössten "
        "Schubspannungen an derselben Stelle – nach Vorgabe, nicht nachgeschlagen."):
        (
            "Avec [Querkraft:un] selon y et selon z, on prend τ_d = √(τ_y² + τ_z²), comme si les "
            "deux plus grandes [Schubspannung:pl] se trouvaient au même endroit – par défaut, non "
            "vérifié dans [Norm:le]."),
    "Mit mehreren Baustählen λ̄_K = √(Σ f_y A/N_cr) – nach Vorgabe, nicht nachgeschlagen.":
        (
            "Avec plusieurs [Baustahl:pl], λ̄_K = √(Σ f_y A/N_cr) – par défaut, non vérifié dans "
            "[Norm:le]."),
    (
        "Mit ω < 1 gilt (50) im Stab; den Querschnitt am Stabende mit dem grössten Moment weist "
        "die Tragsicherheit nach – dafür einen Lastfall mit N_Ed und diesem Moment anlegen."):
        (
            "Avec ω < 1, (50) s’applique dans [Stab:le] ; [Querschnitt:le] à l’extrémité [Stab:du]"
            " avec [Moment:le] le plus grand est couverte par [Nachweis:le] [Tragsicherheit:de] – "
            "pour cela, créer [Lastfall:un] avec N_Ed et ce [Moment:sg]."),
    "Moment der Längszugkraft um y – {f.name}":
        "[Moment:Sg] [Zugkraft:du] longitudinale autour de y – {f.name}",
    "Moment der Längszugkraft um z – {f.name}":
        "[Moment:Sg] [Zugkraft:du] longitudinale autour de z – {f.name}",
    "Moment konstant": "[Moment:Sg] constant",
    "Moment nach Theorie 2. Ordnung": "[Moment:Sg] du second ordre",
    "Momentenwiderstand": "[Moment:Sg] résistant",
    "Momentenwiderstand bei N = 0, negativ ({richtung.beschriftung})":
        "[Moment:Sg] résistant pour N = 0, négatif ({richtung.beschriftung})",
    "Momentenwiderstand bei N = 0, positiv ({richtung.beschriftung})":
        "[Moment:Sg] résistant pour N = 0, positif ({richtung.beschriftung})",
    "Momentenwiderstand bei N = 0, {seite.beschriftung}":
        "[Moment:Sg] résistant pour N = 0, {seite.beschriftung}",
    "Momentenwiderstand bei N_Ed ({richtung.beschriftung}) – {k.name}":
        "[Moment:Sg] résistant pour N_Ed ({richtung.beschriftung}) – {k.name}",
    "Momentenwiderstand bei N_Ed = 0": "[Moment:Sg] résistant pour N_Ed = 0",
    "Momentenwiderstand bei N_Ed = 0, Zug oben":
        "[Moment:Sg] résistant pour N_Ed = 0, traction en haut",
    "Momentenwiderstand bei N_Ed = 0, Zug unten":
        "[Moment:Sg] résistant pour N_Ed = 0, traction en bas",
    "Momentenwiderstand bei N_Ed = 0, Zug {seite}":
        "[Moment:Sg] résistant pour N_Ed = 0, traction {seite}",
    "Momentenwiderstand bei N_Ed = 0, {seite.beschriftung}":
        "[Moment:Sg] résistant pour N_Ed = 0, {seite.beschriftung}",
    "Momentenwiderstand bei N_Ed = {n_ed:.1f} kN":
        "[Moment:Sg] résistant pour N_Ed = {n_ed:.1f} kN",
    "Momentenwiderstand, Zug oben": "[Moment:Sg] résistant, traction en haut",
    "Momentenwiderstand, Zug unten": "[Moment:Sg] résistant, traction en bas",
    "N_Ed = 0 – wie im Nachweis der Duktilität":
        "N_Ed = 0 – comme dans [Nachweis:le] [Duktilität:de]",
    "N_Ed = 0, Dehnungsfächer mit der Rechenwahl der Tragsicherheit":
        (
            "N_Ed = 0, éventail de [Dehnung:pl] avec les options de [Berechnung:sg] "
            "[Tragsicherheit:de]"),
    "N_Ed = 0, M_Ed = 0 – das Kleinere beider Seiten":
        "N_Ed = 0, M_Ed = 0 – le plus petit des deux côtés",
    "N_Ed = 0, M_Ed = M_Rd – das Kleinere beider Seiten":
        "N_Ed = 0, M_Ed = M_Rd – le plus petit des deux côtés",
    "N_Ed = 0, günstigste Neigung – das Kleinere beider Seiten":
        "N_Ed = 0, inclinaison la plus favorable – le plus petit des deux côtés",
    (
        "N_Ed = {fall_n_ed_formatiert_kn} kN: keine Gleichgewichtslage → knickt. "
        "N_{self.widerstand.index} = grösste Druckkraft, bei der der Stab steht."):
        (
            "N_Ed = {fall_n_ed_formatiert_kn} kN : aucune position [Gleichgewicht:de] → flambe. "
            "N_{self.widerstand.index} = plus grande [Druckkraft:sg] pour laquelle [Stab:le] reste"
            " stable."),
    "N_Ed jenseits der reinen Normalkraft.": "N_Ed au-delà [Normalkraft:du] pur.",
    (
        "Nicht gedrückt: die Stütze knickt nicht. Biegung allein weist die Tragsicherheit je "
        "Lastfall nach."):
        (
            "Non comprimée : [Stütze:le] ne flambe pas. [Nachweis:Le] [Tragsicherheit:de] couvre "
            "[Biegung:le] seule par [Lastfall:sg]."),
    "Normal": "Normale",
    "Normalkraft konstant": "[Normalkraft:Sg] constant",
    "Normalkraftwiderstand": "[Normalkraftwiderstand:Sg]",
    "Ohne Bewehrung {richtung.beschriftung} – {querschnitt.name}":
        "Sans [Bewehrung:sg] {richtung.beschriftung} – {querschnitt.name}",
    "Plastisch": "Plastique",
    "Plastisch, Klasse {x.klasse}, bei N_Ed = {x_n:.1f} kN.":
        "Plastique, [Sorte:sg] {x.klasse}, pour N_Ed = {x_n:.1f} kN.",
    "Plastischer Momentenwiderstand": "[Moment:Sg] résistant plastique",
    "Plastischer Momentenwiderstand bei N = 0, {seite.beschriftung}":
        "[Moment:Sg] résistant plastique pour N = 0, {seite.beschriftung}",
    "Profilblech": "[Blech:Sg] profilée",
    "Punkt": "Point",
    "Querkraft": "[Querkraft:Sg]",
    "Querkraft in {r}: je Profil": "[Querkraft:Sg] en {r} : par [Profil:sg]",
    "Querkraft und Torsion": "[Querkraft:Sg] et [Torsion:sg]",
    "Querkraft und Torsion – {analyse.name}": "[Querkraft:Sg] et [Torsion:sg] – {analyse.name}",
    "Querkraft – {self.richtung.beschriftung}": "[Querkraft:Sg] – {self.richtung.beschriftung}",
    "Querkraftwiderstand": "[Querkraftwiderstand:Sg]",
    "Querkraftwiderstand der Decke über ihre Breite b":
        "[Querkraftwiderstand:Sg] [Decke:du] sur sa largeur b",
    "Querkraftwiderstand in y": "[Querkraftwiderstand:Sg] en y",
    "Querkraftwiderstand in z": "[Querkraftwiderstand:Sg] en z",
    "Querkraftwiderstand in {r}": "[Querkraftwiderstand:Sg] en {r}",
    "Querkraftwiderstand in {r}, Stahl allein": "[Querkraftwiderstand:Sg] en {r}, acier seul",
    "Querkraftwiderstand in {r}, alle Profile zusammen":
        "[Querkraftwiderstand:Sg] en {r}, tous [Profil:les] ensemble",
    "Querkraftwiderstand in {r}, allein": "[Querkraftwiderstand:Sg] en {r}, seul",
    "Querkraftwiderstand mit Bügeln": "[Querkraftwiderstand:Sg] avec [Bügel:pl]",
    "Querkraftwiderstand mit Bügeln bei der günstigsten Neigung, N_Ed = 0":
        "[Querkraftwiderstand:Sg] avec [Bügel:pl] pour l’inclinaison la plus favorable, N_Ed = 0",
    "Querkraftwiderstand ohne Bügel bei M_Ed = 0 und N_Ed = 0":
        "[Querkraftwiderstand:Sg] sans [Bügel:pl] pour M_Ed = 0 et N_Ed = 0",
    "Querkraftwiderstand ohne Bügel bei M_Ed = M_Rd und N_Ed = 0":
        "[Querkraftwiderstand:Sg] sans [Bügel:pl] pour M_Ed = M_Rd et N_Ed = 0",
    "Querkraftwiderstand ohne Bügel {titel}, das Kleinere beider Seiten":
        "[Querkraftwiderstand:Sg] sans [Bügel:pl] {titel}, la plus faible des deux côtés",
    "Querkraftwiderstand ohne Bügel, grösster":
        "[Querkraftwiderstand:Sg] sans [Bügel:pl], maximale",
    "Querkraftwiderstand ohne Bügel, kleinster bei elastischer Bewehrung":
        "[Querkraftwiderstand:Sg] sans [Bügel:pl], minimale avec [Bewehrung:sg] élastique",
    "Querkraftwiderstand {richtung.beschriftung} – {f.name}":
        "[Querkraftwiderstand:Sg] {richtung.beschriftung} – {f.name}",
    "Querkraftwiderstand{zug}": "[Querkraftwiderstand:Sg]{zug}",
    "Querschnittsanalyse «{self.analyse.name}»": "[Querschnittsanalyse:Sg] « {self.analyse.name} »",
    "Querschnittsklasse": "[Sorte:Sg] de [Querschnitt:sg]",
    "Querschnittsklasse bei Biegung, {seite.beschriftung}":
        "[Sorte:Sg] de [Querschnitt:sg] en [Biegung:sg], {seite.beschriftung}",
    "Querschnittsklasse bei Druck": "[Sorte:Sg] de [Querschnitt:sg] en compression",
    "Querschnittsklasse – massgebend {wer}": "[Sorte:Sg] de [Querschnitt:sg] – déterminant : {wer}",
    "Querschnittsklasse, Druck": "[Sorte:Sg] de [Querschnitt:sg], compression",
    (
        "Rechenwahl für N_Rd(M_Ed = N_Ed·e_tot), ohne Handrechnung; Vorgabe "
        "{WIDERSTAND.arten.vorgabe.kurz}, {WIDERSTAND.saetze.vorgabe.kurz}"):
        (
            "Options de [Berechnung:sg] pour N_Rd(M_Ed = N_Ed·e_tot), sans [Handrechnung:sg] ; par"
            " défaut {WIDERSTAND.arten.vorgabe.kurz}, {WIDERSTAND.saetze.vorgabe.kurz}"),
    "Reine Normalkraft": "[Normalkraft:Sg] pur",
    "Reine Normalkraft.": "[Normalkraft:Sg] pur.",
    "Reine Normalkraft: gegen die gleichmässige Dehnung.":
        "[Normalkraft:Sg] pur : face à [Dehnung:le] uniforme.",
    "Rippenabstand": "Entraxe [Rippe:des]",
    "Riss": "[Riss:Sg]",
    "Risse: Häufige Lastfälle": "[Riss:Pl] : [Lastfall:pl] fréquents",
    "Risse: Quasi-ständige Lastfälle": "[Riss:Pl] : [Lastfall:pl] quasi permanents",
    "Risse: Zwängung Biegung": "[Riss:Pl] : [Zwängung:sg], [Biegung:sg]",
    "Risse: Zwängung Normalkraft": "[Riss:Pl] : [Zwängung:sg], [Normalkraft:sg]",
    "Rissnormalkraft": "[Normalkraft:Sg] de fissuration",
    "Schiefstellung": "Inclinaison",
    "Schlankheit": "[Schlankheit:Sg]",
    "Schlankheit der Decke": "[Schlankheit:Sg] [Decke:du]",
    (
        "Schlankheit um {achse}: λ_K = L_K/i = {k.schlankheit:.0f}, über 200. Ein Haupttragelement"
        " sollte in der Regel nicht so schlank sein, Verbände und Nebentragelemente nicht über 250"
        " ({st.REFERENZ_SCHLANKHEIT})."):
        (
            "[Schlankheit:Sg] autour de {achse} : λ_K = L_K/i = {k.schlankheit:.0f}, supérieur à "
            "200. Un élément porteur principal ne devrait en général pas être aussi élancé, les "
            "contreventements et éléments porteurs secondaires pas au-delà de 250 "
            "({st.REFERENZ_SCHLANKHEIT})."),
    "Schub": "[Schub:Sg]",
    "Schub aus Querkraft": "[Schub:Sg] dû [Querkraft:au]",
    "Schub aus Querkraft im Holz": "[Schub:Sg] dû [Querkraft:au] dans [Holz:le]",
    "Schub aus Torsion": "[Schub:Sg] dû [Torsion:au]",
    "Schub aus Torsion im Holz": "[Schub:Sg] dû [Torsion:au] dans [Holz:le]",
    "Schub und Torsion": "[Schub:Sg] et [Torsion:sg]",
    "Schubfestigkeit im Lastfall": "[Scherfestigkeit:Sg] dans [Lastfall:le]",
    "Schubfluss im {s.name}, {f.name}": "[Schubfluss:Sg] dans {s.name}, {f.name}",
    "Schubfläche für eine Querkraft in {r}": "Aire de [Schub:sg] pour [Querkraft:un] en {r}",
    "Schublänge": "[Spannweite:Sg] de [Schub:sg]",
    "Schubspannung aus Querkraft, bis (25) aufgeht":
        "[Schubspannung:Sg] due [Querkraft:au], jusqu’à ce que (25) soit satisfaite",
    "Schubspannung aus Torsion": "[Schubspannung:Sg] due [Torsion:au]",
    "Schubspannung aus V_{r}": "[Schubspannung:Sg] due à V_{r}",
    "Schubspannung aus V_{r}, nach Jourawski": "[Schubspannung:Sg] due à V_{r}, selon Jourawski",
    "Schubspannung aus beiden Querkräften": "[Schubspannung:Sg] due aux deux [Querkraft:pl]",
    "Schubspannung im {s.name}, {f.name}": "[Schubspannung:Sg] dans {s.name}, {f.name}",
    "Schubspannung über b_i": "[Schubspannung:Sg] sur b_i",
    "Schubwiderstand eines Kopfbolzendübels": "[Widerstand:Sg] [Schub:au] d’un goujon à tête",
    (
        "Schubwände bei der günstigsten Neigung, allein und mit N_Ed = 0 – bis die erste Wand "
        "ihren Widerstand erreicht"):
        (
            "[Schubwand:Pl] pour l’inclinaison la plus favorable, seules et avec N_Ed = 0 – "
            "jusqu’à ce que la première [Wand:sg] atteigne sa [Widerstand:sg]"),
    "Seite": "Côté",
    "Spannstahl {staehle} in der Zugzone – die Regel gilt für Betonstahl der Klassen B und C":
        (
            "[Spannstahl:Sg] {staehle} dans la zone tendue – la règle s’applique [Betonstahl:au] "
            "des [Sorte:pl] B et C"),
    "Spannweite": "[Spannweite:Sg]",
    "Sprödes Versagen": "[Bruch:Sg] fragile",
    "Sprödes Versagen unter Zug": "[Bruch:Sg] fragile en traction",
    "Sprödes Versagen {richtung.beschriftung} – {querschnitt.name}":
        "[Bruch:Sg] fragile {richtung.beschriftung} – {querschnitt.name}",
    "Sprödes Versagen – {analyse.name}": "[Bruch:Sg] fragile – {analyse.name}",
    "Sprödes Versagen – {nummer}. Lage {r}": "[Bruch:Sg] fragile – nappe {nummer} {r}",
    "Sprödes Versagen – {self.richtung.beschriftung}":
        "[Bruch:Sg] fragile – {self.richtung.beschriftung}",
    (
        "Stabil nach {len_gg_schritte} Durchläufen: e_0d + e_1d + e_2d = {erg_e_0d:.1f} + "
        "{erg_e_1d:.1f} + {erg_e_2d:.1f} mm → M_Ed,II = {erg_m_ges:.1f} kNm, M_{idx} = "
        "{erg_m_rd:.1f} kNm. {grenze}"):
        (
            "Stable après {len_gg_schritte} itérations : e_0d + e_1d + e_2d = {erg_e_0d:.1f} + "
            "{erg_e_1d:.1f} + {erg_e_2d:.1f} mm → M_Ed,II = {erg_m_ges:.1f} kNm, M_{idx} = "
            "{erg_m_rd:.1f} kNm. {grenze}"),
    (
        "Stahl fliesst (ε_s = {erg_eps_s:.2f} ‰ > ε_y = {erg_eps_y:.2f} ‰): ε_s {zeichen} ε_s,adm "
        "= {erg_eps_s_adm:.2f} ‰."):
        (
            "L’acier plastifie (ε_s = {erg_eps_s:.2f} ‰ > ε_y = {erg_eps_y:.2f} ‰) : ε_s {zeichen}"
            " ε_s,adm = {erg_eps_s_adm:.2f} ‰."),
    "Stahldichte {STAHLDICHTE:g} kg/m³ – Längsbewehrung, ohne Bügel":
        "Masse volumique de l’acier {STAHLDICHTE:g} kg/m³ – [Längsbewehrung:sg], sans [Bügel:pl]",
    "Stahlquerschnitt": "[Querschnitt:Sg] en acier",
    "Stahlspannung": "[Spannung:Sg] dans l’acier",
    "Stahlspannung aus Rissbreite": "[Spannung:Sg] dans l’acier selon [Rissbreite:le]",
    "Stahlspannung gegen Fliessen": "[Spannung:Sg] dans l’acier vis-à-vis de l’écoulement",
    "Stahlspannung unter {g.einwirkung} Einwirkung{ort.titelzusatz}":
        "[Spannung:Sg] dans l’acier sous [Einwirkung:sg] {g.einwirkung}{ort.titelzusatz}",
    "Stahlspannung unter {grenze.einwirkung} Einwirkung{ort.beschriftung} – {ort.name}":
        (
            "[Spannung:Sg] dans l’acier sous [Einwirkung:sg] {grenze.einwirkung}{ort.beschriftung}"
            " – {ort.name}"),
    "Ständiger Anteil der Normalkraft": "Part permanente [Normalkraft:du]",
    "Tabelle": "Tableau",
    "Tabelle ": "Tableau ",
    "Teil": "Partie",
    "Teilung – {n}. Lage": "[Teilung:Sg] – nappe {n}",
    "Teilverdübelt": "[Verdübelung:Sg] partielle",
    "Torsionswiderstand": "[Widerstand:Sg] [Torsion:au]",
    "Torsionswiderstand, allein": "[Widerstand:Sg] [Torsion:au], seule",
    "Torsionswiderstandsmoment des Rechtecks":
        "[Widerstandsmoment:Sg] en [Torsion:sg] du rectangle",
    "Trägheitsmoment um y": "[Trägheitsmoment:Sg] autour de y",
    "Trägheitsmoment um z": "[Trägheitsmoment:Sg] autour de z",
    "V_L,Rd nach der m-k-Methode (28).": "V_L,Rd selon [Verfahren:le] m-k (28).",
    "V_Rd nach (26) über b = {self.kennzahlen.form.breite:g} mm.":
        "V_Rd selon (26) sur b = {self.kennzahlen.form.breite:g} mm.",
    "Verbund": "[Verbund:Sg]",
    "Verbundquerschnitt": "[Querschnitt:Sg] mixte",
    "Verbundstütze": "[Verbundstütze:Sg]",
    "Verdübelung": "[Verdübelung:Sg]",
    "Verdübelungsgrad": "Degré de [Verdübelung:sg]",
    "Verformung – {fall.name}": "[Verformung:Sg] – {fall.name}",
    "Verformung – {querschnitt.name}": "[Verformung:Sg] – {querschnitt.name}",
    "Vergrösserungsfaktor": "Facteur d’amplification",
    "Vergrösserungsfaktor der Durchbiegung": "Facteur d’amplification [Durchbiegung:du]",
    "Vergrösserungsfaktor der Durchbiegung, Zug {seite}":
        "Facteur d’amplification [Durchbiegung:du], traction {seite}",
    "Vergrösserungsfaktor, Zug {seite}": "Facteur d’amplification, traction {seite}",
    "Verhältnis der Endmomente": "Quotient [Moment:des] d’extrémité",
    "Verlangter Verdübelungsgrad": "Degré de [Verdübelung:sg] requis",
    "Versagen des Dübels": "[Bruch:Sg] [Dübel:du]",
    (
        "Vollstahl hat keine Bleche, die beulen: {voll} {n:zählt|zählen} in Klasse 1 und "
        "{n:trägt|tragen} die Querkraft mit dem ganzen Querschnitt, A_v = A – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "L’acier plein n’a pas de [Blech:pl] qui voilent : {voll} {n:compte|comptent} en "
            "[Sorte:sg] 1 et {n:reprend|reprennent} [Querkraft:le] avec [Querschnitt:le] entière, "
            "A_v = A – par défaut, non vérifié dans [Norm:le]."),
    "Werte": "Valeurs",
    "Widerstand": "[Widerstand:Sg]",
    "Widerstand nach (25)": "[Widerstand:Sg] selon (25)",
    "Widerstand um {a} nach (25){hoch}": "[Widerstand:Sg] autour de {a} selon (25){hoch}",
    "Widerstandsmoment": "[Widerstandsmoment:Sg]",
    "Widerstandsmoment um {a}": "[Widerstandsmoment:Sg] autour de {a}",
    "Widerstandsmoment um {a}, bis zur weitesten Faser":
        "[Widerstandsmoment:Sg] autour de {a}, jusqu’à la fibre la plus éloignée",
    "Zugwiderstand": "[Widerstand:Sg] en traction",
    "Zugwiderstand bei M_Ed = 0": "[Widerstand:Sg] en traction pour M_Ed = 0",
    "Zugwiderstand bei gleichmässiger Dehnung":
        "[Widerstand:Sg] en traction pour [Dehnung:un] uniforme",
    "Zugwiderstand der Blechverbunddecke": "[Widerstand:Sg] en traction [Blechverbunddecke:du]",
    "Zugwiderstand des Querschnitts": "[Widerstand:Sg] en traction [Querschnitt:du]",
    "Zugwiderstand des Verbundquerschnitts": "[Widerstand:Sg] en traction [Querschnitt:du] mixte",
    "Zwängung auf Biegung": "[Zwängung:Sg] en [Biegung:sg]",
    "\\text{{Grenzen}}\\ 1 / 2": "\\text{{Limites}}\\ 1 / 2",
    "\\text{{Grenzen}}\\ 1 / 2 / 3": "\\text{{Limites}}\\ 1 / 2 / 3",
    "am Schnitt mit dem grössten S/b, {klasse}": "à [Schnitt:le] avec le plus grand S/b, {klasse}",
    "am gezeichneten Querschnitt": "sur [Querschnitt:le] dessinée",
    "am gezeichneten Querschnitt, {klasse}": "sur [Querschnitt:le] dessinée, {klasse}",
    "am wirksamen Querschnitt": "sur [Querschnitt:le] efficace",
    "bis zur weitesten Faser, ohne Kippen{mit}, {klasse}":
        "jusqu’à la fibre la plus éloignée, sans [Kippen:sg]{mit}, {klasse}",
    "bis {bd.SCHLANKHEIT:g} muss die Durchbiegung nicht gerechnet werden":
        "jusqu’à {bd.SCHLANKHEIT:g}, [Durchbiegung:le] n’a pas besoin d’être calculée",
    (
        "d_p = {f.d_p:.1f} mm liegt über {bd.D_P_BIS:g} mm: dann gelten für die Querkraft die "
        "Regeln der SIA 262 (5.4.3.3), und die rechnet das Werkzeug für die Decke noch nicht."):
        (
            "d_p = {f.d_p:.1f} mm dépasse {bd.D_P_BIS:g} mm : les règles de la SIA 262 (5.4.3.3) "
            "s’appliquent alors [Querkraft:au], et l’outil ne les calcule pas encore pour "
            "[Decke:le]."),
    (
        "d_p über {bd.D_P_BIS:g} mm: für die Querkraft gilt SIA 262, das rechnet das Werkzeug für "
        "die Decke noch nicht."):
        (
            "d_p supérieur à {bd.D_P_BIS:g} mm : la SIA 262 s’applique [Querkraft:au], ce que "
            "l’outil ne calcule pas encore pour [Decke:le]."),
    "das ungünstigste gedrückte Blech": "[Blech:le] comprimée la plus défavorable",
    "der kleinere aus Betonstauchung und Versagen des Dübels":
        "la plus petite entre l’écrasement [Beton:du] et [Bruch:le] [Dübel:du]",
    (
        "e_2d immer {VERFORMUNG.arten.vorgabe.kurz}; φ und Werte nach Wahl, Vorgabe "
        "{VERFORMUNG.saetze.vorgabe.mit_kennwerten}"):
        (
            "e_2d toujours {VERFORMUNG.arten.vorgabe.kurz} ; φ et valeurs au choix, par défaut "
            "{VERFORMUNG.saetze.vorgabe.mit_kennwerten}"),
    "ganzer Querschnitt": "[Querschnitt:sg] entière",
    "gedrückt": "comprimé",
    "gleichmässige Dehnung – wie der M-N-Nachweis bei reiner Normalkraft":
        "[Dehnung:sg] uniforme – comme [Nachweis:le] M-N sous [Normalkraft:sg] pur",
    "grösste Druckkraft": "[Druckkraft:sg] maximale",
    "grösste Druckkraft mit Gleichgewichtslage":
        "[Druckkraft:sg] maximale avec position [Gleichgewicht:de]",
    "grösste Zugkraft": "[Zugkraft:sg] maximale",
    "in der Mitte der langen Seite, {klasse}": "au milieu du grand côté, {klasse}",
    (
        "je Material nach Rechenwahl; Vorgabe {VORGABE.saetze.vorgabe.mit_kennwerten}, "
        "{VORGABE.arten.vorgabe.kurz}"):
        (
            "par [Material:sg] selon les options de [Berechnung:sg] ; par défaut "
            "{VORGABE.saetze.vorgabe.mit_kennwerten}, {VORGABE.arten.vorgabe.kurz}"),
    "je Profil allein, zusammen – der Stahl allein":
        "par [Profil:sg] seul, ensemble – l’acier seul",
    "je Profil allein, zusammen – ohne freie Flächen":
        "par [Profil:sg] seul, ensemble – sans surfaces libres",
    "je Stahl aus seinem f_yd": "par acier à partir de son f_yd",
    (
        "je Wahl, nur {Rechenart.PARABEL.kurz} → E_c,eff = E_cd / (1 + φ) in der Verformung, E_cm "
        "/ (1 + φ) im Widerstand"):
        (
            "au choix, seulement {Rechenart.PARABEL.kurz} → E_c,eff = E_cd / (1 + φ) dans "
            "[Verformung:le], E_cm / (1 + φ) dans [Widerstand:le]"),
    "kürzester Abstand": "distance la plus courte",
    "nach Rechenwahl → E_c,eff = E_cm / (1 + φ), nur {Rechenart.PARABEL.kurz}":
        (
            "selon les options de [Berechnung:sg] → E_c,eff = E_cm / (1 + φ), seulement "
            "{Rechenart.PARABEL.kurz}"),
    "nach Vorgabe, nicht nachgeschlagen": "par défaut, non vérifié dans [Norm:le]",
    "ohne Kippen – plastisch, elastisch oder wirksam nach der Klasse{nachsatz}":
        "sans [Kippen:sg] – plastique, élastique ou efficace selon [Sorte:le]{nachsatz}",
    "ohne Knicken, in Klasse 4 am wirksamen Querschnitt{nachsatz}":
        "sans [Knicken:sg], en [Sorte:sg] 4 sur [Querschnitt:le] efficace{nachsatz}",
    "ohne Knicken, {klasse}": "sans [Knicken:sg], {klasse}",
    "ohne Normalkraft": "sans [Normalkraft:sg]",
    "plastisch, mit dem Blech": "plastique, avec [Blech:le]",
    "plastisch, ohne Knicken – null, wo ein Blech über Klasse 2 liegt":
        "plastique, sans [Knicken:sg] – nul si [Blech:un] dépasse [Sorte:le] 2",
    "plastisch, ohne das Blech (5.4.3.2)": "plastique, sans [Blech:le] (5.4.3.2)",
    "plastisch, volle Verdübelung, ohne Kippen – null, wo er so nicht gilt":
        (
            "plastique, [Verdübelung:sg] complète, sans [Kippen:sg] – nul là où il ne s’applique "
            "pas ainsi"),
    "sprödes Versagen": "[Bruch:sg] fragile",
    "sprödes Versagen unter Zug": "[Bruch:sg] fragile en traction",
    "verformtes System: e_0d + e_1d + e_2d, iteriert über die Krümmung":
        "système déformé : e_0d + e_1d + e_2d, itéré sur [Krümmung:le]",
    (
        "w ist mit der Steifigkeit E_cm ermittelt, also mit γ_cE = 1.0 (SIA 262:2025, 4.2.1.16). "
        "Grenzwert w_max = L/{GRENZE:g} nach SIA 260:2013, Anhang A, Tabelle 3: unter häufiger "
        "Last, für Funktionstüchtigkeit und Komfort. Die Tabelle meint dort nur einen Teil der "
        "Durchbiegung, was nach dem Einbau dazukommt oder was die veränderlichen Lasten bewirken; "
        "gehalten wird die ganze samt Kriechen, das liegt sicher. Welches Kriterium gilt, legt das"
        " Projekt fest (SIA 262:2025, 4.4.3.2.1)."):
        (
            "w est déterminé avec [Steifigkeit:le] E_cm, donc avec γ_cE = 1.0 (SIA 262:2025, "
            "4.2.1.16). Valeur limite w_max = L/{GRENZE:g} selon SIA 260:2013, annexe A, tableau "
            "3 : sous [Last:sg] fréquente, pour l’aptitude fonctionnelle et le confort. Le tableau"
            " ne vise là qu’une partie [Durchbiegung:du], ce qui s’ajoute après la mise en place "
            "ou ce que provoquent [Last:les] variables ; on limite la totalité, [Kriechen:sg] "
            "compris, ce qui est du côté de la sécurité. Le critère applicable est fixé par "
            "[Projekt:le] (SIA 262:2025, 4.4.3.2.1)."),
    "zwischen Blech und Beton, über die ganze Breite b":
        "entre [Blech:sg] et [Beton:sg], sur toute la largeur b",
    (
        "{_namen_analyse}: im Gleichgewicht mit ihrer Kraft gerechnet. Wie weit ihre Spannung "
        "dabei zunimmt, prüft das Werkzeug noch nicht – mitzählen darf der Spannstahl, solange "
        "sein Zuwachs unter der zulässigen Stahlspannung und σ_p unter f_pd bleibt "
        "({REFERENZ_SPANNSTAHL})."):
        (
            "{_namen_analyse} : calculés en [Gleichgewicht:sg] avec leur force. L’outil ne vérifie"
            " pas encore de combien leur [Spannung:sg] augmente – [Spannstahl:le] peut être pris "
            "en compte tant que son accroissement reste inférieur à [Spannung:le] admissible dans "
            "l’acier et σ_p inférieure à f_pd ({REFERENZ_SPANNSTAHL})."),
    "{b.gleichung}, Normalkraft allein.": "{b.gleichung}, [Normalkraft:sg] seul.",
    "{beschriftung} der Schubwände, allein": "{beschriftung} [Schubwand:des], seules",
    "{fall.regel} {fall.lage}. Lage": "{fall.regel} nappe {fall.lage}",
    (
        "{grund} → kein Nachweis über x/d. Umlagern nur mit einem Nachweis des "
        "Verformungsvermögens (SIA 262:2025, 4.1.4.2.6)."):
        (
            "{grund} → [Nachweis:aucun] par x/d. Redistribution seulement avec [Nachweis:un] "
            "[Verformungsvermögen:du] (SIA 262:2025, 4.1.4.2.6)."),
    "{lage.nummer}. Lage": "Nappe {lage.nummer}",
    "{name} gedrückt {druck:.1f} N/mm²": "{name} comprimé {druck:.1f} N/mm²",
    "{name} gezogen {zug:.1f}, gedrückt {druck:.1f} N/mm²":
        "{name} tendu {zug:.1f}, comprimé {druck:.1f} N/mm²",
    "{n}. Lage: Stäbe {weit} mm auseinander > s_max = {smax} mm ({referenz}).":
        "Nappe {n} : [Stab:pl] espacées de {weit} mm > s_max = {smax} mm ({referenz}).",
    "{n}. Lage: Stäbe {weit} mm auseinander ≤ s_max = {smax} mm.":
        "Nappe {n} : [Stab:pl] espacées de {weit} mm ≤ s_max = {smax} mm.",
    "{n}. Lage: lichter Abstand {licht} mm < a_min = {a_min} mm ({referenz}).":
        "Nappe {n} : distance libre {licht} mm < a_min = {a_min} mm ({referenz}).",
    "{n}. Lage: lichter Abstand {licht} mm ≥ a_min = {a_min} mm.":
        "Nappe {n} : distance libre {licht} mm ≥ a_min = {a_min} mm.",
    "{s.name}: Länge, auf der er Material von Material trennt":
        "{s.name} : longueur sur laquelle [Schnitt:le] sépare [Material:sg] de [Material:sg]",
    "{self.BENENNUNG} – {nummer}. Lage {self.richtung.value}":
        "{self.BENENNUNG} – nappe {nummer} {self.richtung.value}",
    "{self.THEMA} – {nummer}. Lage {self.richtung.value}":
        "{self.THEMA} – nappe {nummer} {self.richtung.value}",
    "{staehle}: Duktilitätsklasse A": "{staehle} : [Sorte:sg] de [Duktilität:sg] A",
    "{vw.UEBER_KLASSE_2} Massgebend: {wer}. {AUF_NULL}":
        "{vw.UEBER_KLASSE_2} Déterminant : {wer}. {AUF_NULL}",
    "{was} des Bruttoquerschnitts": "{was} [Querschnitt:du] brute",
    (
        "{was} ⌀{phi}: dicker als {grenze} mm – die Norm sieht das nur ausnahmsweise vor "
        "({referenz})."):
        (
            "{was} ⌀{phi} : plus gros que {grenze} mm – [Norm:le] ne le prévoit "
            "qu’exceptionnellement ({referenz})."),
    (
        "{was} ⌀{phi}: dicker als {grenze} mm – so dicke Stäbe sieht die Norm nicht vor "
        "({referenz})."):
        (
            "{was} ⌀{phi} : plus gros que {grenze} mm – [Norm:le] ne prévoit pas de [Stab:pl] "
            "aussi grosses ({referenz})."),
    "{wie}, Klasse {klasse_text_x_klasse}, bei N_Ed = {x_n:.1f} kN.":
        "{wie}, [Sorte:sg] {klasse_text_x_klasse}, pour N_Ed = {x_n:.1f} kN.",
    "über 2": "au-delà de 2",
    (
        "Δx = 10 mm, ΔM mit dem Vorzeichen von M, ohne Moment positiv; ohne Gleichgewichtslage bei"
        " M + ΔM der Schritt zurück (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "Δx = 10 mm, ΔM avec le signe de M, positif sans [Moment:sg] ; sans position "
            "[Gleichgewicht:de] pour M + ΔM, le pas en arrière (par défaut, non vérifié dans "
            "[Norm:le])."),
    (
        "ψ = {psi:.2f} liegt unter −0.5, wo (94) endet: η bleibt beim Wert für −0.5 – nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "ψ = {psi:.2f} est inférieur à −0.5, où (94) s’arrête : η reste à la valeur pour −0.5 "
            "– par défaut, non vérifié dans [Norm:le]."),
    "Trägheitsmoment von {name} um {a}": "[Trägheitsmoment:Sg] de {name} autour de {a}",
    "Plastisch, bei N_Ed = {N:.1f} kN, ohne das Blech.":
        "Plastique, pour N_Ed = {N:.1f} kN, sans [Blech:le].",
    "Plastisch, bei N_Ed = {N:.1f} kN.": "Plastique, pour N_Ed = {N:.1f} kN.",
    "Querschnitt '{name}': die Lagen {lagen} gibt es nicht.":
        "[Querschnitt:Le] « {name} » : les [Bewehrungslage:pl] {lagen} n’existent pas.",
    "Querschnitt '{name}': {thema} bekommt nur Lagen mit Stahl, die {lagen} Lage hat keinen.":
        (
            "[Querschnitt:Le] « {name} » : {thema} ne prend que des [Bewehrungslage:pl] avec de "
            "l’acier – la [Bewehrungslage:sg] {lagen} n’en a pas."),
    "Beiwert der Gesteinskörnung": "Coefficient du granulat",
    "Beiwert für den Querkraftwiderstand": "Coefficient pour [Querkraftwiderstand:le]",
    "Bewehrungsgehalt der Gegenseite, Zug {seite}":
        "Taux [Bewehrung:de] du côté opposé, traction en {seite}",
    "Bewehrungsgehalt {seite}": "Taux [Bewehrung:de] en {seite}",
    "Bewehrungsmass je Kubikmeter Beton, ohne Bügel":
        "Quantité [Bewehrung:de] par mètre cube [Beton:de], sans [Bügel:pl]",
    "Biegung im Holz": "[Biegung:Sg] dans [Holz:le]",
    "Biegung, ohne Normalkraft": "[Biegung:Sg], sans [Normalkraft:sg]",
    (
        "Die Durchbiegung w ist mit der Steifigkeit E_cm ermittelt: elastisch, am ungerissenen "
        "Querschnitt. Der Faktor ω_w der gezogenen Seite führt sie auf die gerissene Platte unter "
        "Dauerlast; die so vergrösserte Durchbiegung hält der Nachweis gegen L/350."):
        (
            "[Durchbiegung:Le] w est déterminée avec [Steifigkeit:le] E_cm : élastiquement, sur "
            "[Querschnitt:le] non fissurée. Le facteur ω_w du côté tendu la reporte sur "
            "[Platte:le] fissurée sous [Last:un] de longue durée ; [Nachweis:le] compare "
            "[Durchbiegung:le] ainsi augmentée à L/350."),
    (
        "Die Eckpunkte stammen aus der Handrechnung der Tragsicherheit – sie rechnet ebenso, von "
        "Hand mit Bemessungswerten."):
        (
            "Les sommets proviennent [Handrechnung:du] de [Tragsicherheit:le] – il calcule de la "
            "même manière, à la main avec [Bemessungswert:des]."),
    (
        "Die Lastfälle mit «({anteil:g} %)» im Namen sind die Kombinationen der Tragsicherheit mit"
        " {anteil:g} % ihrer Schnittgrössen – eine Annahme des Werkzeugs, keine Kombination nach "
        "SIA 260:2013 (4.4.4.4, (21), (22)). Dort hängt der Anteil von Eigenlast, Nutzlast und "
        "ihren Beiwerten ψ ab (Anhang A, Tabelle 2): mit γ_G = 1.35 und γ_Q = 1.5 etwa bei Wohnen,"
        " g = 5 und q = 2 kN/m², 62 % häufig und 57 % quasi-ständig, unter Eigenlast allein 74 %. "
        "Der Anteil lässt sich je Bauteil ändern; eigene Gebrauchsfälle stehen daneben."):
        (
            "Les [Lastfall:pl] avec « ({anteil:g} %) » dans leur nom sont les combinaisons de "
            "[Tragsicherheit:le] avec {anteil:g} % de leurs [Schnittgrösse:pl] – [Annahme:un] de "
            "l’outil, pas une combinaison selon SIA 260:2013 (4.4.4.4, (21), (22)). Là, la part "
            "dépend [Eigengewicht:du], de [Nutzlast:le] et de leurs coefficients ψ (annexe A, "
            "tableau 2) : avec γ_G = 1.35 et γ_Q = 1.5, par exemple pour l’habitation, g = 5 et q "
            "= 2 kN/m², 62 % fréquente et 57 % quasi permanente, sous [Eigengewicht:le] seul 74 %."
            " La part peut être modifiée par [Bauteil:sg] ; des cas propres "
            "[Gebrauchstauglichkeit:de] figurent à côté."),
    (
        "Drei Regeln der Norm hält die Bewehrung einer Platte ein, gleich wie sie belastet ist: "
        "die Stäbe der Hauptbewehrung liegen nicht zu weit auseinander, keine zwei Stäbe einer "
        "Lage liegen zu nah beieinander, und wo Bügel liegen, sind es nicht zu wenige. Die Teilung"
        " gilt im Bereich der grössten Beanspruchung; als dieser Bereich gilt der Querschnitt der "
        "Platte – wo er es nicht ist, schaltet man die Regeln aus."):
        (
            "[Bewehrung:Le] [Platte:du] respecte trois règles [Norm:du], quelle que soit sa "
            "sollicitation : les [Stab:pl] de [Bewehrung:le] principale ne sont pas trop espacées,"
            " deux [Stab:pl] d’une même nappe ne sont pas trop proches, et là où il y a "
            "[Bügel:des], ils ne sont pas trop peu nombreux. [Teilung:Le] s’applique dans la zone "
            "la plus sollicitée ; cette zone est [Querschnitt:le] [Platte:du] – là où ce n’est pas"
            " le cas, on désactive les règles."),
    (
        "Drittens die Grenze: dieselbe wie bei der Zwängung, mit f_yk und bei erhöhter und hoher "
        "Anforderung zusätzlich begrenzt durch die Rissbreite. {ort.regel_der_rissbreite}"):
        (
            "Troisièmement, la limite : la même que pour [Zwängung:le], avec f_yk et, pour des "
            "exigences accrues et élevées, limitée en plus par [Rissbreite:le]. "
            "{ort.regel_der_rissbreite}"),
    "Durchbiegung gegen Grenzwert": "[Durchbiegung:Sg] comparée à la valeur limite",
    "Dübel bis zum Momentennullpunkt, wie angegeben":
        "[Dübel:Pl] jusqu’au point de [Moment:sg] nul, comme indiqué",
    (
        "Eine Blechverbunddecke trägt in Richtung ihrer Rippen (5.4.1.1): nachgewiesen werden N, "
        "M_y und V_z über die ganze gezeichnete Breite b – M_z, V_y und T nicht."):
        (
            "[Blechverbunddecke:Un] porte dans la direction de ses [Rippe:pl] (5.4.1.1) : N, M_y "
            "et V_z sont vérifiés sur toute la largeur dessinée b – M_z, V_y et T ne le sont pas."),
    (
        "Eine Durchbiegung, mit der Steifigkeit E_cm ermittelt, gilt für die ungerissene Platte. "
        "Die gerissene ist weicher, und unter Dauerlast kriecht der Beton; um wie viel beides die "
        "Durchbiegung vergrössert, schätzt der Faktor ω_w. Er hängt nur an der Platte und an der "
        "Seite, die gezogen wird: ω_w für Zug unten, ω_w′ für Zug oben."):
        (
            "[Durchbiegung:Un] déterminée avec [Steifigkeit:le] E_cm vaut pour [Platte:le] non "
            "fissurée. Celle qui est fissurée est plus souple, et sous [Last:un] de longue durée "
            "[Beton:le] subit [Kriechen:du] ; le facteur ω_w estime de combien les deux augmentent"
            " [Durchbiegung:le]. Il ne dépend que [Platte:du] et du côté tendu : ω_w pour la "
            "traction en bas, ω_w′ pour la traction en haut."),
    (
        "Eine Linie aus Dehnungsebenen gibt es mit Block oder Parabel, nicht mit "
        "«{wahl.art.beschriftung}»."):
        (
            "Une ligne de plans de [Dehnung:pl] existe avec bloc ou parabole, pas avec "
            "« {wahl.art.beschriftung} »."),
    (
        "Für diesen Lastfall fehlt noch die Zahl der Dübel bis zum Momentennullpunkt – Biegung und"
        " Normalkraft rechnen mit voller Verdübelung."):
        (
            "Pour ce [Lastfall:sg], le nombre de [Dübel:pl] jusqu’au point de [Moment:sg] nul "
            "manque encore – [Biegung:le] et [Normalkraft:le] sont calculés avec [Verdübelung:un] "
            "complète."),
    (
        "Gerechnet in x, je Seite mit x-Bewehrung – einmal je Platte, nicht je Fall. ρ ist der "
        "Gehalt der gezogenen Seite, ρ′ der der Gegenseite; beide beziehen sich auf die statische "
        "Höhe d der gezogenen Seite. Die x-Bewehrung einer Seite zählt zusammen, in ihrem "
        "Schwerpunkt. Die Kriechzahl ist nach 3.1.2.6 zu wählen; die Vorgabe ist 2."):
        (
            "Calculé en x, pour chaque côté avec [Bewehrung:de] en x – une fois par [Platte:sg], "
            "pas par cas. ρ est le taux du côté tendu, ρ′ celui du côté opposé ; tous deux se "
            "rapportent à [statische Höhe:le] d du côté tendu. [Bewehrung:Le] en x d’un côté "
            "compte comme un tout, en son [Schwerpunkt:sg]. [Kriechzahl:Le] est à choisir selon "
            "3.1.2.6 ; la valeur par défaut est 2."),
    "Grenzwert der Durchbiegung": "Valeur limite de [Durchbiegung:le]",
    (
        "Grundbewehrung und Zulage liegen abwechselnd: jeder Stab der weiter geteilten Reihe "
        "mitten zwischen zwei Stäben der enger geteilten – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Grundbewehrung:Sg] et [Zulage:sg] alternent : chaque [Stab:sg] de la rangée la plus "
            "espacée se trouve au milieu entre deux [Stab:pl] de la rangée la plus serrée – par "
            "défaut, non vérifié dans [Norm:le]."),
    "Grösste Teilung der Hauptbewehrung": "[Teilung:Sg] maximal de [Bewehrung:le] principale",
    (
        "Nichts trägt hier Zug: der Beton nicht, das Blech zählt bei negativem Moment nicht "
        "(5.4.3.2), und Betonstahl liegt keiner in der Decke. Der Widerstand ist null."):
        (
            "Rien ne reprend de traction ici : ni [Beton:le], ni [Blech:le], qui ne compte pas "
            "sous [Moment:un] négatif (5.4.3.2), et il n’y a [Betonstahl:aucun] dans [Decke:le]. "
            "[Widerstand:Le] vaut zéro."),
    (
        "Ohne Bügel hängt der Widerstand am Moment: am grössten bei M_Ed = 0, wo die Dehnung null "
        "ist. Solange die Bewehrung elastisch bleibt, ist er am kleinsten bei M_Ed = M_Rd, wo sie "
        "zu fliessen beginnt und die Dehnung f_yd/E_s erreicht; darf sie plastisch werden, gilt "
        "1.5·f_yd/E_s, und er liegt tiefer. Je Seite gilt ihre statische Höhe."):
        (
            "Sans [Bügel:pl], [Widerstand:le] dépend [Moment:du] : elle est maximale pour M_Ed = "
            "0, où [Dehnung:le] est nulle. Tant que [Bewehrung:le] reste élastique, elle est "
            "minimale pour M_Ed = M_Rd, où l’acier commence à s’écouler et [Dehnung:le] atteint "
            "f_yd/E_s ; si [Bewehrung:le] peut se plastifier, 1.5·f_yd/E_s s’applique, et "
            "[Widerstand:le] est plus faible. Pour chaque côté, c’est sa [statische Höhe:sg] qui "
            "compte."),
    (
        "Ohne Kriechen gerechnet, φ = 0: SIA 262:2025, 4.3.7.2 verlangt beim Druckglied Kriechen "
        "und Schwinden – φ = 0 heisst, die Last wirkt nur kurz."):
        (
            "Calculé sans [Kriechen:sg], φ = 0 : SIA 262:2025, 4.3.7.2 exige [Kriechen:le] et "
            "[Schwinden:le] pour l’élément comprimé – φ = 0 signifie que [Last:le] n’agit que "
            "brièvement."),
    (
        "Plastisch, Klasse 1 oder 2: jeder Teil ganz gezogen oder ganz gedrückt, getrennt an einer"
        " geraden Nulllinie – ein Spannungszustand im Gleichgewicht, der nirgends f_y "
        "überschreitet. Gesucht ist die Nulllinie mit N = N_Ed, deren Moment in die Richtung der "
        "Einwirkung zeigt; nachgewiesen wird ihre Probe."):
        (
            "Plastique, [Sorte:sg] 1 ou 2 : chaque partie entièrement tendue ou entièrement "
            "comprimée, séparées par [Nulllinie:un] droit – un état de [Spannung:pl] en "
            "[Gleichgewicht:sg] qui ne dépasse nulle part f_y. On cherche [Nulllinie:le] avec N = "
            "N_Ed dont [Moment:le] pointe dans la direction de [Einwirkung:le] ; c’est son "
            "contrôle qui est vérifié."),
    "Querkraft, Betrag": "[Querkraft:Sg], valeur absolue",
    "Querkraftwiderstand ohne Bügel bei N_Ed = 0":
        "[Querkraftwiderstand:Sg] sans [Bügel:pl] pour N_Ed = 0",
    (
        "Querschnitt '{querschnitt.name}': in {richtung.beschriftung} ist keine der gewählten "
        "Lagen vorhanden."):
        (
            "[Querschnitt:Sg] « {querschnitt.name} » : aucune des [Bewehrungslage:pl] choisies "
            "n’existe en {richtung.beschriftung}."),
    (
        "Querschnitt '{querschnitt.name}': in {richtung.beschriftung} liegt keine Bewehrung, ein "
        "Nachweis ist dort nicht möglich."):
        (
            "[Querschnitt:Sg] « {querschnitt.name} » : il n’y a [Bewehrung:aucun] en "
            "{richtung.beschriftung}, [Nachweis:aucun] n’y est possible."),
    "Querschnitt '{querschnitt.name}': in {richtung.beschriftung} liegt keine Bewehrung.":
        (
            "[Querschnitt:Sg] « {querschnitt.name} » : il n’y a [Bewehrung:aucun] en "
            "{richtung.beschriftung}."),
    (
        "Querschnitt '{querschnitt.name}': ohne Bewehrung in x-Richtung ist kein Knicknachweis "
        "möglich."):
        (
            "[Querschnitt:Sg] « {querschnitt.name} » : sans [Bewehrung:sg] en direction x, "
            "[Nachweis:aucun] [Knicken:du] n’est possible."),
    "Schwerpunkt der gezogenen Bewehrung, Zug {seite}":
        "[Schwerpunkt:Sg] de [Zugbewehrung:le], traction en {seite}",
    "Teilung der Hauptbewehrung": "[Teilung:Sg] de [Bewehrung:le] principale",
    (
        "Torsion weist das Werkzeug bei der Blechverbunddecke nicht nach: sie trägt in Richtung "
        "ihrer Rippen (5.4.1.1)."):
        (
            "L’outil ne vérifie pas [Torsion:le] pour [Blechverbunddecke:le] : elle porte dans la "
            "direction de ses [Rippe:pl] (5.4.1.1)."),
    (
        "Torsion weist das Werkzeug beim Holz nur für ein Rechteck nach, die Seiten parallel zu y "
        "und z: für einen anderen Querschnitt gibt es keine Formel für τ_tor (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "Pour [Holz:le], l’outil ne vérifie [Torsion:le] que pour un rectangle aux côtés "
            "parallèles à y et z : pour [Querschnitt:un] autre, il n’existe pas de formule pour "
            "τ_tor (par défaut, non vérifié dans [Norm:le])."),
    (
        "Torsion weist das Werkzeug beim Stahlquerschnitt nicht nach: SIA 263 nennt in 5.1 bis 5.3"
        " keinen Torsionswiderstand des Querschnitts (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "L’outil ne vérifie pas [Torsion:le] pour [Querschnitt:un] en acier : SIA 263 ne "
            "donne, en 5.1 à 5.3, aucune [Widerstand:sg] [Querschnitt:du] à [Torsion:le] (par "
            "défaut, non vérifié dans [Norm:le])."),
    (
        "Torsion weist das Werkzeug beim Verbundquerschnitt nicht nach (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "L’outil ne vérifie pas [Torsion:le] pour [Querschnitt:un] mixte (par défaut, non "
            "vérifié dans [Norm:le])."),
    "Vergrösserungsfaktor der Durchbiegung – allgemein":
        "Facteur d’amplification de [Durchbiegung:le] – général",
    (
        "Was der Querschnitt aufnimmt, ohne Bezug auf einen Lastfall: das Bewehrungsmass, die "
        "Widerstände bei N = 0 und bei reiner Normalkraft, die bezogene Druckzonenhöhe und, mit "
        "Schubwänden, der Widerstand gegen Querkraft und Torsion je allein. Gerechnet wird mit der"
        " Rechenwahl der Tragsicherheit."):
        (
            "Ce que [Querschnitt:le] reprend, sans référence à [Lastfall:un] : la quantité "
            "[Bewehrung:de], [Widerstand:les] pour N = 0 et sous [Normalkraft:un] pur, "
            "[Druckzonenhöhe:le] relative et, avec [Schubwand:des], [Widerstand:le] [Querkraft:au]"
            " et à [Torsion:le], chacun isolément. Calculé avec les options de [Berechnung:sg] de "
            "[Tragsicherheit:le]."),
    (
        "Was die Platte in x aufnimmt, ohne Bezug auf eine Einwirkung: die Eckwerte der "
        "Handrechnung mit Bemessungswerten und der Querkraftwiderstand ohne Normalkraft. Wo eine "
        "Seite massgebend ist, gilt das Kleinere beider Seiten."):
        (
            "Ce que [Platte:le] reprend en x, sans référence à [Einwirkung:un] : les valeurs aux "
            "sommets [Handrechnung:du] avec [Bemessungswert:des] et [Querkraftwiderstand:le] sans "
            "[Normalkraft:sg]. Là où un côté est déterminant, la plus petite valeur des deux côtés"
            " s’applique."),
    "Widerstand bei festgehaltenem {lauf.name}_Ed": "[Widerstand:Sg] à {lauf.name}_Ed fixé",
    "Widerstand bei festgehaltenem {lauf.name}_Ed = {_k_fest} {lauf.einheit.beschriftung}":
        "[Widerstand:Sg] à {lauf.name}_Ed fixé = {_k_fest} {lauf.einheit.beschriftung}",
    "Wirksame Durchbiegung, Zug {fall.zugseite}":
        "[Durchbiegung:Sg] effective, traction en {fall.zugseite}",
    "Wirksame Höhe (Einlage nicht massgebend)": "Hauteur efficace (insert non déterminant)",
    "Zu N und M gibt es keine Gleichgewichtslage: der Querschnitt nimmt sie nicht auf.":
        (
            "Pour N et M, il n’y a aucune position [Gleichgewicht:de] : [Querschnitt:le] ne les "
            "reprend pas."),
    "ε_m = {eps_m:.4f} ‰, χ = {chi:.5f} 1/m. {satz}":
        "ε_m = {eps_m:.4f} ‰, χ = {chi:.5f} 1/m. {satz}",
    "Keine Dehnungsebene für M = {M} kNm, N = {N} kN → nicht aufnehmbar.":
        "Aucun plan [Dehnung:des] pour M = {M} kNm, N = {N} kN → non reprenable.",
    (
        "α = {alpha}°: V_Rd,s = {V_Rd_s:.1f} kN/m, V_Rd,c = {V_Rd_c:.1f} kN/m → massgebend "
        "{massgebend}."):
        (
            "α = {alpha}° : V_Rd,s = {V_Rd_s:.1f} kN/m, V_Rd,c = {V_Rd_c:.1f} kN/m → déterminant :"
            " {massgebend}."),
    (
        "{name} erreicht σ_s,adm = {sigma:.0f} N/mm² bei M_s,adm = {M_s_adm:.1f} kNm {zeichen} "
        "M_Riss = {M_Riss:.1f} kNm."):
        (
            "{name} atteint σ_s,adm = {sigma:.0f} N/mm² pour M_s,adm = {M_s_adm:.1f} kNm {zeichen}"
            " M_Riss = {M_Riss:.1f} kNm."),
    "Keine Dehnungsebene für N = {N:.1f} kN, {momente} → nicht aufnehmbar.":
        "Aucun plan [Dehnung:des] pour N = {N:.1f} kN, {momente} → non reprenable.",
    "bei N_Ed = {N:.1f} kN": "pour N_Ed = {N:.1f} kN",
    "{gleichung}, {bei}.": "{gleichung}, {bei}.",
    "Schub aus Querkraft und Torsion": "[Schub:Sg] dû [Querkraft:au] et à [Torsion:le]",
    "Schub aus Querkraft und Torsion im Holz":
        "[Schub:Sg] dû [Querkraft:au] et à [Torsion:le] dans [Holz:le]",
    "{gleichung}, {was}.": "{gleichung}, {was}.",
    "Beulen": "[Beulen:Sg]",
    "gezogen": "tendu",
    "je": "par",
    "wo sie": "là où il porte une part de",
    "wo sie entgegen wirkt": "là où il s’y oppose",
    "mitträgt": "lui aussi",
}
