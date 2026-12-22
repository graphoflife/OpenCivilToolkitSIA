# Die Sätze aus opencivil/nachweis/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    " Geneigte Spannglieder: V_p = {befund_glieder_fall_name:.1f} kN.":
        " [Spannglied:Pl] inclinés : V_p = {befund_glieder_fall_name:.1f} kN.",
    "(25), Querkraft und Torsion zusammen.": "(25), [Querkraft:sg] et [Torsion:sg] combinés.",
    "(26) über die ganze Breite b": "(26) sur toute la largeur b",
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
    "Bezogene Druckzonenhöhe bei N_Ed = 0, {seite.beschriftung}":
        "[Druckzonenhöhe:Sg] relative pour N_Ed = 0, {seite.beschriftung}",
    "Bezogene Druckzonenhöhe – {l.nummer}. Lage": "[Druckzonenhöhe:Sg] relative – nappe {l.nummer}",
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
    "Momentenwiderstand bei N_Ed = 0, {seite.beschriftung}":
        "[Moment:Sg] résistant pour N_Ed = 0, {seite.beschriftung}",
    "Momentenwiderstand bei N_Ed = {n_ed:.1f} kN":
        "[Moment:Sg] résistant pour N_Ed = {n_ed:.1f} kN",
    "Momentenwiderstand, Zug oben": "[Moment:Sg] résistant, traction en haut",
    "Momentenwiderstand, Zug unten": "[Moment:Sg] résistant, traction en bas",
    "N_Ed = 0 – wie im Nachweis der Duktilität":
        "N_Ed = 0 – comme dans [Nachweis:le] [Duktilität:de]",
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
    "am Schnitt mit dem grössten S/b, {klasse}": "à [Schnitt:le] avec le plus grand S/b, {klasse}",
    "am gezeichneten Querschnitt": "sur [Querschnitt:le] dessinée",
    "am gezeichneten Querschnitt, {klasse}": "sur [Querschnitt:le] dessinée, {klasse}",
    "am wirksamen Querschnitt": "sur [Querschnitt:le] efficace",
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
    "Bewehrungsmass je Kubikmeter Beton, ohne Bügel":
        "Quantité [Bewehrung:de] par mètre cube [Beton:de], sans [Bügel:pl]",
    "Biegung im Holz": "[Biegung:Sg] dans [Holz:le]",
    "Biegung, ohne Normalkraft": "[Biegung:Sg], sans [Normalkraft:sg]",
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
    (
        " Liegen unten und oben verschiedene Stähle, hat jeder seine Grenze, und massgebend ist "
        "die gezogene Lage mit dem kleinsten Erfüllungsgrad."):
        (
            " Si des aciers différents se trouvent en bas et en haut, chacun a sa propre limite, "
            "et la nappe tendue au plus faible [Erfüllungsgrad:sg] est déterminante."),
    " – ein Rundrohr der Klasse 4: null": " – [Rohr:un] circulaire de [Sorte:sg] 4 : nulle",
    "(25): wie weit Querkraft und Torsion zusammen wachsen dürfen":
        "(25) : jusqu’où [Querkraft:le] et [Torsion:le] peuvent croître ensemble",
    (
        "(29) gilt für doppelsymmetrische Stahlprofile; für diesen Baustahl nennt die Norm keine "
        "Grenze. Verlangt ist darum volle Verdübelung (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "(29) s’applique aux [Profil:pl] en acier à double symétrie ; pour cet [Baustahl:sg], "
            "[Norm:le] ne donne aucune limite. Une [Verdübelung:sg] complète est donc exigée (par "
            "défaut, non vérifié dans [Norm:le])."),
    "(50): wie weit die Momente wachsen dürfen": "(50) : jusqu’où [Moment:les] peuvent croître",
    "(51): wie weit die Momente wachsen dürfen – es gilt die günstigere von (50) und (51)":
        (
            "(51) : jusqu’où [Moment:les] peuvent croître – la plus favorable de (50) et (51) "
            "s’applique"),
    ", am ganzen Querschnitt": ", sur [Querschnitt:le] entière",
    ", das Blech nur gezogen": ", [Blech:le] seulement tendue",
    ", jede mit ihrer mittleren Spannung": ", chacune avec sa [Spannung:sg] moyenne",
    "Abgeminderter Widerstand um die schwache Achse":
        "[Widerstand:Sg] réduite autour de [Achse:le] faible",
    "Abgeminderter Widerstand um die schwache Achse {w}":
        "[Widerstand:Sg] réduite autour de [Achse:le] faible {w}",
    "Abgeminderter Widerstand um die starke Achse":
        "[Widerstand:Sg] réduite autour de [Achse:le] fort",
    "Abgeminderter Widerstand um die starke Achse {s}":
        "[Widerstand:Sg] réduite autour de [Achse:le] fort {s}",
    "Abgewickelte Länge des Blechs je Rippe": "Longueur développée [Blech:du] par [Rippe:sg]",
    "Abminderung beim Kippen": "Réduction pour [Kippen:le]",
    "Abminderung beim Knicken": "Réduction pour [Knicken:le]",
    "Abminderung für S420 und S460, x_p/h über {vw.BETA_AB:g}":
        "Réduction pour S420 et S460, x_p/h au-delà de {vw.BETA_AB:g}",
    "Abminderungsbeiwert für S420 und S460": "Coefficient de réduction pour S420 et S460",
    "Abminderungsfaktor beim Knicken und Kippen":
        "Facteur de réduction pour [Knicken:le] et [Kippen:le]",
    "Abstand der Nulllinie vom gedrückten Rand des Betons":
        "Distance de [Nulllinie:le] [Rand:au] comprimé [Beton:du]",
    "Abstand der beiden Zustände längs des Bauteils, nach Vorgabe":
        "Distance entre les deux états le long [Bauteil:du], par défaut",
    "Abstand der weitesten Faser vom Schwerpunkt, in {quer}":
        "Distance de la fibre la plus éloignée [Schwerpunkt:au], selon {quer}",
    "Abstand des gezogenen Rands vom Schwerpunkt": "Distance [Rand:du] tendu [Schwerpunkt:au]",
    (
        "Am gezeichneten Querschnitt gilt jeder Knickfall in einer Richtung: der Zugseite, zu der "
        "sich der Stab biegt. Die Nulllinie bleibt dabei parallel zur Achse; das Moment um die "
        "andere Achse, das ein unsymmetrischer Querschnitt weckt, zählt nicht. d reicht vom "
        "gedrückten Rand bis zum entferntesten Stab in Zugrichtung."):
        (
            "Sur [Querschnitt:le] dessinée, chaque cas de [Knicken:sg] s’applique dans une "
            "direction : celle du côté tendu vers lequel [Stab:le] fléchit. [Nulllinie:Le] reste "
            "parallèle à [Achse:le] ; [Moment:le] autour de l’autre [Achse:sg], que fait naître "
            "[Querschnitt:un] non symétrique, ne compte pas. d va [Rand:du] comprimé jusqu’à "
            "[Stab:le] la plus éloignée dans la direction de la traction."),
    (
        "Am gezeichneten Querschnitt je Richtung: dasselbe Rissmoment wie beim spröden Versagen, "
        "gehalten gegen das Moment, bei dem der erste gezogene Stab seine zulässige Spannung "
        "erreicht. Das Rissmoment gehört dem ungerissenen Bruttoquerschnitt, das Moment der "
        "Bewehrung dem gerissenen – präzise, ohne Normalkraft, mit der Kriechzahl dieses "
        "Nachweises; die gedrückte Bewehrung wirkt mit."):
        (
            "Sur [Querschnitt:le] dessinée, par direction : le même [Rissmoment:sg] que pour "
            "[Bruch:le] fragile, comparé [Moment:au] pour lequel la première [Stab:sg] tendue "
            "atteint sa [Spannung:sg] admissible. [Rissmoment:Le] se rapporte à [Querschnitt:le] "
            "brute non fissurée, [Moment:le] repris par [Bewehrung:le] à [Querschnitt:le] fissurée"
            " – précis, sans [Normalkraft:sg], avec [Kriechzahl:le] de cette [Nachweis:sg] ; "
            "[Bewehrung:le] comprimée participe."),
    (
        "Am gezeichneten Querschnitt reisst der ganze Beton, und alle Stäbe teilen sich seine "
        "Risskraft, jeder bis zu seiner zulässigen Spannung."):
        (
            "Sur [Querschnitt:le] dessinée, [Riss:un] traverse tout [Beton:le], et toutes "
            "[Stab:les] se partagent sa force de fissuration, chacune jusqu’à sa [Spannung:sg] "
            "admissible."),
    (
        "Am gezeichneten Querschnitt reisst der ganze Beton, und alle Stäbe zusammen tragen seine "
        "Risskraft, jeder bis zu seinem f_yd."):
        (
            "Sur [Querschnitt:le] dessinée, [Riss:un] traverse tout [Beton:le], et toutes "
            "[Stab:les] reprennent ensemble sa force de fissuration, chacune jusqu’à son f_yd."),
    "An der Grenze: {staebe_stab_ort}": "À la limite : {staebe_stab_ort}",
    "Angenommene Teilung": "[Teilung:Sg] admis",
    "Ansatz": "Formulation",
    "Aufnehmbare Risskraft": "Force de fissuration reprenable",
    "Aufnehmbares Moment der Bewehrung": "[Moment:Sg] reprenable par [Bewehrung:le]",
    "Ausdehnung des Betons in y": "Étendue [Beton:du] selon y",
    "Ausdehnung des Betons in z": "Étendue [Beton:du] selon z",
    "Ausmitte läuft nicht ein → knickt. {grenze}":
        "[Ausmitte:Le] ne converge pas → flambe. {grenze}",
    "Ausmitten-Iteration bei N_Ed = {n:.1f} kN":
        "Itération sur [Ausmitte:le] pour N_Ed = {n:.1f} kN",
    (
        "Ausserhalb der Profile tragen Beton und Betonstahl nichts: die Dübel bleiben ohne "
        "Längsschub."):
        (
            "Hors [Profil:des], [Beton:le] et [Betonstahl:le] ne reprennent rien : [Dübel:les] "
            "restent sans [Längsschub:sg]."),
    "Bedingung": "Condition",
    "Bedingung der Duktilität": "Condition de [Duktilität:sg]",
    "Bei M + ΔM gibt es keine Gleichgewichtslage mehr: verglichen wird mit M − ΔM.":
        (
            "Pour M + ΔM, il n’existe plus de position [Gleichgewicht:de] : la comparaison se fait"
            " avec M − ΔM."),
    (
        "Bei dieser Normalkraft zeigt selbst das grösste Moment, das die Decke mit dieser Zugseite"
        " trägt, in die Gegenrichtung: in Richtung der Einwirkung trägt sie keines. Der Widerstand"
        " ist null."):
        (
            "Avec cet [Normalkraft:sg], même [Moment:le] le plus grand que [Decke:le] reprend avec"
            " ce côté tendu est dirigé en sens inverse : dans la direction de [Einwirkung:le], il "
            "n’en reprend aucun. [Widerstand:Le] est nulle."),
    "Bei negativem Moment zählt das Blech nicht, auch gezogen nicht (5.4.3.2).":
        "Sous [Moment:un] négatif, [Blech:le] ne compte pas, même tendue (5.4.3.2).",
    (
        "Beide Anteile gelten je Laufmeter, wie die Querkraft selbst; der Hebelarm der inneren "
        "Kräfte ist 0.9 · d. Gesucht wird ganzgradig zwischen α_min und α_max die Neigung mit dem "
        "grössten Widerstand V_Rd = min(V_Rd,s; V_Rd,c). Bei einer Normalzugkraft steilt sich die "
        "Druckdiagonale auf: α_min ist dann mindestens {ALPHA_ZUG}°, und α_max wird notfalls "
        "mitgehoben."):
        (
            "Les deux parts s’appliquent par mètre courant, comme [Querkraft:le] lui-même ; "
            "[Hebelarm:le] des forces intérieures vaut 0.9 · d. Entre α_min et α_max, par degrés "
            "entiers, on cherche l’inclinaison donnant [Widerstand:le] la plus grande V_Rd = "
            "min(V_Rd,s ; V_Rd,c). Sous [Zugkraft:un] normale, [Druckdiagonale:le] se redresse : "
            "α_min vaut alors au moins {ALPHA_ZUG}°, et α_max est relevé au besoin."),
    "Beide Lagen fliessen auf Zug": "Les deux nappes plastifient en traction",
    "Beide Querkräfte zusammen": "Les deux [Querkraft:pl] combinés",
    "Beim I und beim U beult der Steg nicht, solange":
        "Pour [Profil:les] en I et en U, [Steg:le] ne subit pas de [Beulen:sg] tant que",
    "Beiwert beim Kippen": "Coefficient pour [Kippen:le]",
    "Beiwert beim Knicken": "Coefficient pour [Knicken:le]",
    "Beiwert der Bemessungswerte": "Coefficient [Bemessungswert:des]",
    "Beiwert der Einwirkungsdauer": "Coefficient de durée de [Einwirkung:le]",
    "Beiwert der Geradheit": "Coefficient de rectitude",
    "Beiwert der Grenzschlankheiten, f_y in N/mm²":
        "Coefficient des limites [Schlankheit:de], f_y en N/mm²",
    "Beiwert der Interaktion": "Coefficient d’interaction",
    "Beiwert der Momentenverteilung": "Coefficient de répartition [Moment:des]",
    "Beiwert der Momentenverteilung beim Kippen":
        "Coefficient de répartition [Moment:des] pour [Kippen:le]",
    "Beiwert der Momentenverteilung um {achse}":
        "Coefficient de répartition [Moment:des] autour de {achse}",
    "Beiwert eingegeben: k = {beiwert:.2f} statt der Vorgabe {BEIWERT:.2f}.":
        "Coefficient saisi : k = {beiwert:.2f} au lieu de la valeur par défaut {BEIWERT:.2f}.",
    "Beiwert für d_p bis {bd.D_P_BIS:g} mm": "Coefficient pour d_p jusqu’à {bd.D_P_BIS:g} mm",
    "Beiwert für die Höhe in Biegerichtung":
        "Coefficient pour la hauteur dans le sens de [Biegung:le]",
    "Beiwert für die Plattendicke": "Coefficient pour l’épaisseur de [Platte:le]",
    "Beiwert für die rissaktive Dicke, {stoff.name}":
        "Coefficient pour l’épaisseur active vis-à-vis de la fissuration, {stoff.name}",
    "Beiwert k aus Versuchen": "Coefficient k issu d’essais",
    "Beiwert m aus Versuchen": "Coefficient m issu d’essais",
    "Bemessungssteifigkeit um {a}": "[Bemessungswert:Sg] de [Steifigkeit:le] autour de {a}",
    "Berücksichtigte Bewehrungslagen": "[Bewehrungslage:Pl] prises en compte",
    "Beton und Betonstahl ausserhalb der Profile bei voller Verdübelung, zusammen gedrückt":
        (
            "[Beton:Sg] et [Betonstahl:sg] hors [Profil:des] avec une [Verdübelung:sg] complète, "
            "comprimés ensemble"),
    "Beton und Betonstahl ausserhalb der Profile bei voller Verdübelung, zusammen gezogen":
        (
            "[Beton:Sg] et [Betonstahl:sg] hors [Profil:des] avec une [Verdübelung:sg] complète, "
            "tendus ensemble"),
    (
        "Beton und Betonstahl ausserhalb der Profile tragen zusammen nur diese Kraft, {stahl} den "
        "Rest von N_Ed; jeder Teil hat seine eigene Nulllinie, beide mit derselben Zugrichtung."):
        (
            "Hors [Profil:des], [Beton:le] et [Betonstahl:le] ne reprennent ensemble que cette "
            "force, {stahl} le reste de N_Ed ; chaque partie a son propre [Nulllinie:sg], toutes "
            "deux avec la même direction de traction."),
    "Beton über den Rippen": "[Beton:Sg] au-dessus [Rippe:des]",
    "Beton, Resultierende": "[Beton:Sg], résultante",
    "Betonfläche bis 250 mm vom Rand, {stoff.name}":
        "Aire [Beton:de] jusqu’à 250 mm [Rand:du], {stoff.name}",
    "Betonfläche {stoff.name}": "Aire [Beton:de] {stoff.name}",
    "Bewehrungsquerschnitt der zusammengefassten Lage": "Aire [Bewehrung:de] de la nappe regroupée",
    "Bezogene Druckzonenhöhe bei reiner Biegung":
        "[Druckzonenhöhe:Sg] relative en [Biegung:sg] pure",
    "Bezogene Schlankheit": "[Schlankheit:Sg] relatif",
    "Bezugsgrösse der Normalkraft": "Valeur de référence [Normalkraft:du]",
    "Bezugsgrösse des Moments": "Valeur de référence [Moment:du]",
    "Biegespannung um {a}": "[Spannung:Sg] [Biegung:de] autour de {a}",
    "Biegespannung um {a}, an der weitesten Faser":
        "[Spannung:Sg] [Biegung:de] autour de {a}, à la fibre extrême",
    "Biegewiderstand bei N = 0 in dieser Richtung":
        "[Biegewiderstand:Sg] pour N = 0 dans cette direction",
    "Biegewiderstand bis zum ersten Fliessen":
        "[Biegewiderstand:Sg] jusqu’à la première plastification",
    "Biegewiderstand des Brettschichtholzes": "[Biegewiderstand:Sg] [Holz:du] lamellé-collé",
    "Biegewiderstand des Querschnitts": "[Biegewiderstand:Sg] [Querschnitt:du]",
    "Biegewiderstand eines Holzquerschnitts":
        "[Biegewiderstand:Sg] d’une [Querschnitt:sg] en [Holz:sg]",
    "Biegewiderstand gegen Rissmoment": "[Biegewiderstand:Sg] face [Rissmoment:au]",
    "Biegewiderstand, {seite}": "[Biegewiderstand:Sg], {seite}",
    "Biegung um {a}": "[Biegung:Sg] autour de {a}",
    "Biegung und Druck": "[Biegung:Sg] et compression",
    "Biegung und Druck im Holz": "[Biegung:Sg] et compression dans [Holz:le]",
    "Biegung und Zug": "[Biegung:Sg] et traction",
    "Biegung und Zug im Holz": "[Biegung:Sg] et traction dans [Holz:le]",
    (
        "Bis zum Momentennullpunkt tragen die N Dübel eines Lastfalls N · P_Rd. Ist das weniger "
        "als die Kraft, die Beton und Betonstahl ausserhalb der Profile bei voller Verdübelung "
        "zusammen haben, rechnet der Fall mit Teilverdübelung (6.1.1.6): sie tragen dann nur N · "
        "P_Rd, und Stahl und Beton haben je ihre eigene Nulllinie. Am Momentennullpunkt trägt der "
        "Beton nichts (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "Jusqu’au point de [Moment:sg] nul, les N [Dübel:pl] d’un [Lastfall:sg] reprennent N ·"
            " P_Rd. Si c’est moins que la force qu’ont ensemble [Beton:le] et [Betonstahl:le] hors"
            " [Profil:des] avec une [Verdübelung:sg] complète, le cas est traité avec une "
            "[Verdübelung:sg] partielle (6.1.1.6) : ils ne reprennent alors que N · P_Rd, et "
            "l’acier et [Beton:le] ont chacun leur propre [Nulllinie:sg]. Au point de [Moment:sg] "
            "nul, [Beton:le] ne reprend rien (par défaut, non vérifié dans [Norm:le])."),
    "Bleche bei Biegung, {seite.beschriftung}": "[Blech:Pl] en [Biegung:sg], {seite.beschriftung}",
    "Bleche bei Druck": "[Blech:Pl] en compression",
    "Bleche im Fall": "[Blech:Pl] dans le cas",
    "Bleche im Lastfall": "[Blech:Pl] dans [Lastfall:le]",
    "Bleche im Lastfall, mit Teilverdübelung":
        "[Blech:Pl] dans [Lastfall:le], avec [Verdübelung:sg] partielle",
    "Breite der Decke, n · b_s": "Largeur [Decke:du], n · b_s",
    "Breite des Holzes auf dem Schnitt": "Largeur [Holz:du] dans [Schnitt:le]",
    "Breite des Profils": "Largeur [Profil:du]",
    "Breite des Rechtecks": "Largeur du rectangle",
    "Breite einer Rippe oben": "Largeur d’une [Rippe:sg] en haut",
    "Breite einer Rippe unten": "Largeur d’une [Rippe:sg] en bas",
    (
        "Bruchzustand: Zugrichtung n = ({n[0]:.3f}; {n[1]:.3f}), {richtung:.1f}° gegen die "
        "y-Achse. {lage}"):
        (
            "État de [Bruch:sg] : direction de traction n = ({n[0]:.3f} ; {n[1]:.3f}), "
            "{richtung:.1f}° à partir de [Achse:le] y. {lage}"),
    "Bügel in y als Stabzahl → kein Widerstand in y. Für y: Teilung in mm.":
        (
            "[Bügel:Pl] en y donnés en nombre de [Stab:pl] → [Widerstand:aucun] en y. Pour y : "
            "[Teilung:sg] en mm."),
    "Das Blech aus seinen Massen": "[Blech:Le] à partir de ses dimensions",
    (
        "Das Blech ist gleich dick, seine Fläche gleichmässig über die Abwicklung verteilt; Sicken"
        " und Ausrundungen zählen nicht (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "[Blech:Le] est d’épaisseur constante, son aire répartie uniformément sur la longueur "
            "développée ; les raidisseurs emboutis et les arrondis ne comptent pas (par défaut, "
            "non vérifié dans [Norm:le])."),
    "Das Blech je Rippe: Steg, Abwicklung, Dicke und Schwerpunkt":
        (
            "[Blech:Le] par [Rippe:sg] : [Steg:sg], longueur développée, épaisseur et "
            "[Schwerpunkt:sg]"),
    (
        "Das Integral über den Beton wird als Summe über {fasern} Fasern gleicher Dicke gebildet, "
        "jede mit der Spannung in ihrer Mitte; der Stahl kommt Lage für Lage dazu, und die von ihm"
        " verdrängte Betonfläche wird abgezogen, damit dieselbe Fläche nicht zweimal zählt."):
        (
            "L’intégrale sur [Beton:le] est formée comme somme sur {fasern} fibres de même "
            "épaisseur, chacune avec [Spannung:le] en son milieu ; l’acier s’ajoute nappe par "
            "nappe, et l’aire [Beton:de] qu’il occupe est déduite, afin que la même aire ne compte"
            " pas deux fois."),
    (
        "Das Integral über den Beton wird als Summe über {fasern} Fasern gleicher Dicke gebildet; "
        "der Stahl kommt Lage für Lage dazu. Wie in der Handrechnung zählt der Beton auch dort, wo"
        " der Stahl liegt."):
        (
            "L’intégrale sur [Beton:le] est formée comme somme sur {fasern} fibres de même "
            "épaisseur ; l’acier s’ajoute nappe par nappe. Comme dans [Handrechnung:le], "
            "[Beton:le] compte aussi là où se trouve l’acier."),
    (
        "Das Kriechen weicht den Beton auf: E_c,eff = E_cm/(1+φ), und die Wertigkeit ist "
        "E_s/E_c,eff. Ein grösseres φ senkt damit den Hebelarm und liegt auf der sicheren Seite."):
        (
            "[Kriechen:Le] assouplit [Beton:le] : E_c,eff = E_cm/(1+φ), et le coefficient "
            "d’équivalence vaut E_s/E_c,eff. Un φ plus grand réduit ainsi [Hebelarm:le] et va dans"
            " le sens de la sécurité."),
    "Das Moment ändert sich über Δx um": "Sur Δx, [Moment:le] varie de",
    "Das Profil allein: A_a f_yd": "[Profil:Le] seul : A_a f_yd",
    (
        "Das Rissmoment gilt für den ungerissenen Bruttoquerschnitt – den Zustand vor dem Riss. "
        "Der Widerstand dagegen wird am gerissenen Querschnitt bestimmt, also für den Augenblick "
        "danach. Dass zwei verschiedene Querschnitte auftreten, ist genau die Frage: reicht die "
        "Bewehrung für das, was der Beton abgibt?"):
        (
            "[Rissmoment:Le] vaut pour [Querschnitt:le] brute non fissurée – l’état avant "
            "[Riss:le]. [Widerstand:Le], en revanche, est déterminée sur [Querschnitt:le] "
            "fissurée, donc pour l’instant d’après. Que deux [Querschnitt:pl] différentes "
            "interviennent, c’est précisément la question : [Bewehrung:le] suffit-elle pour ce que"
            " [Beton:le] libère ?"),
    (
        "Das Suchfenster bleibt dabei innerhalb der Grenzdehnungen der Gesetze: der Beton an den "
        "Rändern bis {eps_c2d:.1f} ‰ und, ist der ganze Querschnitt gedrückt, im Punkt C bis "
        "ε_c1d; jeder Stahl an seiner Lage bis zu seiner Bruchdehnung ε_ud. Jenseits davon geben "
        "die Werkstoffgesetze null zurück, die Kraft wäre nicht mehr monoton, und die Suche liefe "
        "auf eine beliebige Stelle zu. Passt zu einer Krümmung kein Fenster mehr, gibt es keine "
        "Gleichgewichtslage – dann sagt der Nachweis das und rät nicht."):
        (
            "La fenêtre de recherche reste dans [Dehnung:les] limites des lois : [Beton:le] "
            "[Rand:aux] jusqu’à {eps_c2d:.1f} ‰ et, si toute [Querschnitt:le] est comprimée, au "
            "point C jusqu’à ε_c1d ; chaque acier à sa nappe jusqu’à son [Bruchdehnung:sg] ε_ud. "
            "Au-delà, [Werkstoffgesetz:les] renvoient zéro, la force ne serait plus monotone, et "
            "la recherche tendrait vers un point quelconque. Si plus aucune fenêtre ne convient à "
            "[Krümmung:un], il n’existe pas de position [Gleichgewicht:de] – [Nachweis:le] le dit "
            "alors et ne devine pas."),
    "Das Verfahren": "[Verfahren:Le]",
    "Dasselbe bei N_Ed: {_nulllinie_b_lage}": "De même pour N_Ed : {_nulllinie_b_lage}",
    "Dasselbe für die Imperfektion, mit ω = 1": "De même pour l’imperfection, avec ω = 1",
    "Dasselbe mit γ = 1, für die Schlankheit: Σ f_k A":
        "De même avec γ = 1, pour [Schlankheit:le] : Σ f_k A",
    "Dehnung der Zugbewehrung": "[Dehnung:Sg] de [Zugbewehrung:le]",
    "Dehnungsebene": "Plan [Dehnung:des]",
    "Dehnungsebene und innere Kräfte": "Plan [Dehnung:des] et forces intérieures",
    "Dekompressionsmoment": "[Moment:Sg] de décompression",
    "Dekompressionsmoment und Dehnung": "[Moment:Sg] de décompression et [Dehnung:sg]",
    (
        "Der Abstand a gilt im gleichwertigen Einfeld, wie eingegeben (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "La distance a s’applique dans [Feld:le] isostatique équivalente, telle que saisie "
            "(par défaut, non vérifié dans [Norm:le])."),
    (
        "Der Beiwert k der Grenze muss grösser als null und höchstens {HOECHSTENS:g} sein, "
        "angegeben ist {beiwert:g}."):
        (
            "Le coefficient k de la limite doit être supérieur à zéro et au plus égal à "
            "{HOECHSTENS:g} ; la valeur indiquée est {beiwert:g}."),
    (
        "Der Beton ist in {self.streifen} Fasern über die Höhe geteilt{mittel}, die Bewehrung "
        "zählt Lage für Lage, und an ihrer Stelle zählt der Stahl statt des Betons – auch die "
        "gedrückte Bewehrung wirkt mit. Den Widerstand bei einer Einwirkung sucht die Rechnung auf"
        " dem Rand selbst, zwischen zwei benachbarten Ebenen; was dort gilt, zeigt bei jeder "
        "Kombination die Probe."):
        (
            "[Beton:Le] est divisé en {self.streifen} fibres sur la hauteur{mittel}, "
            "[Bewehrung:le] compte nappe par nappe, et à son emplacement compte l’acier au lieu "
            "[Beton:du] – [Bewehrung:le] comprimée participe aussi. [Berechnung:Le] cherche "
            "[Widerstand:le] pour [Einwirkung:un] sur la frontière elle-même, entre deux plans "
            "voisins ; le contrôle montre pour chaque combinaison ce qui s’y applique."),
    (
        "Der Beton trägt keinen Zug; die Fläche des Betons ist ohne das, was Stahl und Stäbe in "
        "ihm einnehmen."):
        (
            "[Beton:Le] ne reprend pas de traction ; l’aire [Beton:du] exclut ce qu’y occupent "
            "l’acier et [Stab:les]."),
    (
        "Der Betonstahl hat ρ_s = {s_rho_s:.1f} % der Betonfläche und zählt mit höchstens "
        "{vs_bewehrung_bis:g} % ({vs.REFERENZ_BEWEHRUNG}): mit dem Anteil {s.anteil_s:.3f}, in "
        "N_pl, M_pl und EI."):
        (
            "[Betonstahl:Le] représente ρ_s = {s_rho_s:.1f} % de l’aire [Beton:du] et compte au "
            "plus pour {vs_bewehrung_bis:g} % ({vs.REFERENZ_BEWEHRUNG}) : avec la part "
            "{s.anteil_s:.3f}, dans N_pl, M_pl et EI."),
    (
        "Der Bruchzustand: jede Dehnungsebene, bei der ein Werkstoff an seiner Grenze steht und "
        "keiner darüber. Der Beton wird an seinem gedrücktesten Punkt bis -ε_c2d gestaucht, ganz "
        "gedrückt am C-Punkt bis -ε_c1d; die Bewehrung bis ±ε_ud. Gesucht wird die Ebene mit N = "
        "N_Ed, deren Moment in die Richtung der Einwirkung zeigt. Nachgewiesen wird nicht die "
        "Suche, sondern ihre Probe: die Kräfte jedes Teils und ihre Summen."):
        (
            "L’état de [Bruch:sg] : chaque plan [Dehnung:des] où [Werkstoff:un] atteint sa limite "
            "et aucun ne la dépasse. [Beton:Le] est raccourci en son point le plus comprimé "
            "jusqu’à -ε_c2d, entièrement comprimé au point C jusqu’à -ε_c1d ; [Bewehrung:le] "
            "jusqu’à ±ε_ud. On cherche le plan avec N = N_Ed dont [Moment:le] est dirigé dans la "
            "direction de [Einwirkung:le]. Ce qui est vérifié n’est pas la recherche, mais son "
            "contrôle : les forces de chaque partie et leurs sommes."),
    (
        "Der Druckgurt ohne Ausrundungen, die gedrückte Steghöhe die Hälfte der Höhe zwischen den "
        "Flanschen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Flansch:Le] comprimée sans arrondis, la hauteur comprimée de [Steg:le] égale à la "
            "moitié de la hauteur entre [Flansch:les] – par défaut, non vérifié dans [Norm:le]."),
    (
        "Der Druckgurt ohne Ausrundungen, die gedrückte Steghöhe die Hälfte der Höhe zwischen den "
        "Flanschen; im Rechteckrohr beide Stege – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Flansch:Le] comprimée sans arrondis, la hauteur comprimée de [Steg:le] égale à la "
            "moitié de la hauteur entre [Flansch:les] ; dans [Rohr:le] rectangulaire, les deux "
            "[Steg:pl] – par défaut, non vérifié dans [Norm:le]."),
    "Der Duktilitätsnachweis braucht mindestens eine Lage.":
        "[Nachweis:Le] de [Duktilität:sg] nécessite au moins une nappe.",
    (
        "Der Erfüllungsgrad ist ein Verhältnis von Normalkräften: N_Rd ist die grösste Druckkraft,"
        " unter der der Stab noch steht. Über Momente zu vergleichen ginge nur, solange es ein "
        "Gleichgewicht gibt – beim Knicken ist gerade das der Fall, der fehlt."):
        (
            "[Erfüllungsgrad:Le] est un quotient entre [Normalkraft:pl] : N_Rd est [Druckkraft:le]"
            " la plus grande sous laquelle [Stab:le] tient encore. Comparer par [Moment:les] ne "
            "serait possible que tant qu’il existe [Gleichgewicht:un] – pour [Knicken:le], c’est "
            "justement ce qui manque."),
    "Der Knicknachweis braucht mindestens einen Fall.":
        "[Nachweis:Le] [Knicken:au] nécessite au moins un cas.",
    (
        "Der Momentenwiderstand bei einer Druckkraft ist der Bruchzustand des Querschnitts in "
        "Biegerichtung, mit den Gesetzen des Widerstands – wie in der Tragsicherheit, mit der "
        "Nulllinie parallel zur Achse."):
        (
            "[Moment:Le] résistant sous [Druckkraft:un] est l’état de [Bruch:sg] [Querschnitt:du] "
            "dans le sens de [Biegung:le], avec les lois de [Widerstand:le] – comme pour "
            "[Tragsicherheit:le], avec [Nulllinie:le] parallèle à [Achse:le]."),
    (
        "Der Querschnitt bleibt eben (Bernoulli). Die Dehnung hängt nur vom Abstand v in "
        "Zugrichtung n ab, gemessen ab dem Schwerpunkt; die Nulllinie steht senkrecht zu n und "
        "darf schräg liegen. Zu jeder Dehnungsebene ergeben sich N, M_y und M_z durch Integration "
        "über die Fläche – als Summe über Streifen quer zu n, deren Grenzen auf jede Polygonecke "
        "fallen, und Stab für Stab."):
        (
            "[Querschnitt:Le] reste plane (Bernoulli). [Dehnung:Le] ne dépend que de la distance v"
            " dans la direction de traction n, mesurée depuis [Schwerpunkt:le] ; [Nulllinie:le] "
            "est perpendiculaire à n et peut être incliné. Pour chaque plan [Dehnung:des], N, M_y "
            "et M_z s’obtiennent par intégration sur l’aire – comme somme sur des bandes "
            "transversales à n, dont les limites tombent sur chaque [Ecke:sg] du polygone, et "
            "[Stab:sg] par [Stab:sg]."),
    (
        "Der Querschnitt bleibt eben (Bernoulli). Zu jeder Dehnungsebene ergeben sich Normalkraft "
        "und Moment aus den Spannungen über die Höhe; Zug ist positiv, das Moment bezieht sich auf"
        " die halbe Querschnittshöhe. Die Resistenzlinie ist der Rand aller zulässigen Ebenen: an "
        "ihm erreicht der Stahl ε_ud, der Beton am gedrückten Rand −ε_c2d oder, wenn der ganze "
        "Querschnitt gedrückt ist, im Punkt C −ε_c1d."):
        (
            "[Querschnitt:Le] reste plane (Bernoulli). Pour chaque plan [Dehnung:des], "
            "[Normalkraft:le] et [Moment:le] résultent [Spannung:des] sur la hauteur ; la traction"
            " est positive, [Moment:le] se rapporte à la mi-hauteur de [Querschnitt:le]. La courbe"
            " d’interaction est la frontière de tous les plans admissibles : sur elle, l’acier "
            "atteint ε_ud, [Beton:le] [Rand:au] comprimé −ε_c2d ou, si toute [Querschnitt:le] est "
            "comprimée, au point C −ε_c1d."),
    (
        "Der Querschnitt ist ein {stab.profil.name}: daraus kommen die Knickspannungskurven, die "
        "nicht gewählt sind, und der Druckgurt."):
        (
            "[Querschnitt:Le] est un {stab.profil.name} : en découlent les courbes de [Knicken:sg]"
            " non choisies, et [Flansch:le] comprimée."),
    (
        "Der Stab hat den gezeichneten Querschnitt. Je Achse für sich: wo er gedrückt ist und eine"
        " Knicklänge hat, mindert k_c die Druckfestigkeit; um die starke Achse, wo ein Moment über"
        " eine Kipplänge wirkt, mindert k_m die Biegefestigkeit. Dann (37) mit Druck, (38) ohne. "
        "Die Normalkraft bleibt, die Momente wachsen um λ, bis die Gleichung aufgeht."):
        (
            "[Stab:Le] a [Querschnitt:le] dessinée. Pour chaque [Achse:sg] séparément : là où elle"
            " est comprimée et a [Knicklänge:un], k_c réduit [Druckfestigkeit:le] ; autour de "
            "[Achse:le] fort, là où [Moment:un] agit sur [Kipplänge:un], k_m réduit "
            "[Widerstand:le] [Biegung:au]. Puis (37) avec compression, (38) sans. [Normalkraft:Le]"
            " reste, [Moment:les] croissent de λ jusqu’à ce que l’équation soit satisfaite."),
    (
        "Der Stab hat den gezeichneten Querschnitt. Je Fall zuerst die Klasse bei N_Ed und den "
        "Momenten 1. Ordnung, dann die Widerstände nach ihr: plastisch in den Klassen 1 und 2, "
        "elastisch in Klasse 3, am wirksamen Querschnitt in Klasse 4. Je Achse das Knicken nach "
        "der Knickspannungskurve, um die starke Achse das Kippen, dann das Zusammenwirken. Die "
        "Normalkraft bleibt, die Momente wachsen, bis die Gleichung aufgeht."):
        (
            "[Stab:Le] a [Querschnitt:le] dessinée. Pour chaque cas, d’abord [Sorte:le] pour N_Ed "
            "et [Moment:les] du premier ordre, puis [Widerstand:les] selon elle : plastiques dans "
            "[Sorte:les] 1 et 2, élastiques en [Sorte:sg] 3, sur [Querschnitt:le] efficace en "
            "[Sorte:sg] 4. Pour chaque [Achse:sg], [Knicken:le] selon la courbe de [Knicken:sg], "
            "autour de [Achse:le] fort [Kippen:le], puis l’interaction. [Normalkraft:Le] reste, "
            "[Moment:les] croissent jusqu’à ce que l’équation soit satisfaite."),
    "Der Verformungsnachweis braucht mindestens einen Fall.":
        "[Nachweis:Le] [Verformung:des] nécessite au moins un cas.",
    "Der Widerstand steht darum auf null.": "[Widerstand:Le] est donc fixée à zéro.",
    (
        "Der gerissene Querschnitt braucht Bewehrung, Breite und statische Höhe; ohne sie gibt es "
        "keine Nulllinie."):
        (
            "[Querschnitt:Le] fissurée nécessite [Bewehrung:un], une largeur et [statische "
            "Höhe:un] ; sans elles, il n’y a pas [Nulllinie:de]."),
    "Der kleinere Knickwiderstand": "[Widerstand:Le] [Knicken:au] la plus petite",
    "Dicke der Decke": "Épaisseur [Decke:du]",
    "Dicke des Blechs": "Épaisseur [Blech:du]",
    "Dicke des Flanschs": "Épaisseur [Flansch:du]",
    "Dickster Stab der Lage": "[Stab:Sg] la plus grosse de la nappe",
    "Dickster Stab der Tragrichtung": "[Stab:Sg] la plus grosse dans la direction porteuse",
    (
        "Die Ausmitten-Iteration darüber steht dagegen vollständig da, Durchlauf für Durchlauf: "
        "sie ist das Verfahren selbst, und dass sie einläuft, ist die Aussage des Nachweises."):
        (
            "L’itération sur [Ausmitte:le] qui s’y superpose figure en revanche en entier, passe "
            "par passe : elle est [Verfahren:le] elle-même, et qu’elle converge est ce qu’affirme "
            "[Nachweis:le]."),
    (
        "Die Bemessungswerte der Tabellen 6 und 7 gelten für Feuchteklasse 1 und ohne stossartige "
        "Einwirkung"):
        (
            "[Bemessungswert:Les] des tableaux 6 et 7 s’appliquent à [Feuchteklasse:le] 1 et sans "
            "[Einwirkung:sg] de choc"),
    (
        "Die Betondruckspannung verläuft dreieckig – null in der Nulllinie, am grössten an der "
        "gedrückten Kante. Ihre Resultierende liegt deshalb bei x/3 von dieser Kante."):
        (
            "[Spannung:Le] de compression [Beton:du] a une allure triangulaire – nulle sur "
            "[Nulllinie:le], maximale [Kante:au] comprimée. Sa résultante se trouve donc à x/3 de "
            "cette [Kante:sg]."),
    "Die Dehnung ist gleichmässig – keine Nulllinie.":
        "[Dehnung:Le] est uniforme – [Nulllinie:aucun].",
    (
        "Die Dehnung wächst linear in Zugrichtung, ε = ε_m + χ·v mit v ab dem Schwerpunkt. Zu "
        "jeder Druckkraft und jedem Moment finden zwei geschachtelte Suchen ε_m und χ, wie bei der"
        " Platte. Die Ausmitten-Iteration darüber steht vollständig da, Durchlauf für Durchlauf: "
        "sie ist das Verfahren selbst, und dass sie einläuft, ist die Aussage des Nachweises."):
        (
            "[Dehnung:Le] croît linéairement dans la direction de traction, ε = ε_m + χ·v avec v "
            "depuis [Schwerpunkt:le]. Pour chaque [Druckkraft:sg] et chaque [Moment:sg], deux "
            "recherches imbriquées trouvent ε_m et χ, comme pour [Platte:le]. L’itération sur "
            "[Ausmitte:le] qui s’y superpose figure en entier, passe par passe : elle est "
            "[Verfahren:le] elle-même, et qu’elle converge est ce qu’affirme [Nachweis:le]."),
    (
        "Die Dehnungsebene wird gesucht, nicht hergeleitet. Eine ebene Dehnungsverteilung hat zwei"
        " Unbekannte – die Dehnung in der Mittelebene ε_m und die Krümmung χ – und ihnen stehen "
        "zwei Gleichgewichtsbedingungen gegenüber: N und M. Geschlossen auflösen lässt sich das "
        "nicht, weil die Werkstoffgesetze nichtlinear sind."):
        (
            "Le plan [Dehnung:des] est recherché, non dérivé. Une distribution plane [Dehnung:des]"
            " a deux inconnues – [Dehnung:le] dans le plan moyen ε_m et [Krümmung:le] χ – "
            "auxquelles font face deux conditions [Gleichgewicht:de] : N et M. On ne peut pas "
            "résoudre cela sous forme fermée, car [Werkstoffgesetz:les] sont non linéaires."),
    (
        "Die Druckzone muss klein bleiben, damit der Stahl lange fliesst, bevor der Beton versagt:"
        " dann lassen sich Schnittgrössen umlagern. Gerechnet wird die Druckzonenhöhe bei reiner "
        "Biegung, je Lage einzeln, mit dem Spannungsblock und ohne Druckbewehrung."):
        (
            "[Druckzone:Le] doit rester petite pour que l’acier plastifie longtemps avant que "
            "[Beton:le] ne cède : [Schnittgrösse:les] peuvent alors être redistribués. On calcule "
            "[Druckzonenhöhe:le] en [Biegung:sg] pure, pour chaque nappe séparément, avec "
            "[Spannungsblock:le] et sans [Bewehrung:sg] comprimée."),
    "Die Eingabe '{b.name}' steht einmal als {vorhanden_b_name} und einmal als {b.wert_id} da.":
        (
            "[Eingabe:Le] « {b.name} » figure une fois comme {vorhanden_b_name} et une fois comme "
            "{b.wert_id}."),
    "Die Fläche des Betons ist ohne die Stäbe in ihm; das Blech liegt an seinem Rand.":
        (
            "L’aire [Beton:du] exclut [Stab:les] qu’il contient ; [Blech:le] se trouve à son "
            "[Rand:sg]."),
    (
        "Die Grenze hängt an der Fliessgrenze: mit der Vorgabe k = 0.35 ist sie bei B500 0.35, bei"
        " B700B 0.25. Ohne Nachweis des Verformungsvermögens gilt sie nur mit einem Stahl der "
        "Duktilitätsklasse B oder C und mit Beton bis C50/60. Mehr als k = {HOECHSTENS:g} lässt "
        "das Werkzeug nicht zu, darüber rät 4.1.4.2.6 ab."):
        (
            "La limite dépend de [Fliessgrenze:le] : avec la valeur par défaut k = 0.35, elle vaut"
            " 0.35 pour B500 et 0.25 pour B700B. Sans [Nachweis:sg] de [Verformungsvermögen:le], "
            "elle ne s’applique qu’avec un acier de [Sorte:sg] de [Duktilität:sg] B ou C et avec "
            "[Beton:un] jusqu’à C50/60. L’outil n’admet pas plus de k = {HOECHSTENS:g} ; au-delà, "
            "4.1.4.2.6 le déconseille."),
    (
        "Die Grenze nach Gl. (102) gilt für den Augenblick, in dem der Riss entsteht. Liegt die "
        "quasi-ständige Beanspruchung darüber – bei einer Platte im Feld der Regelfall –, hält die"
        " Bewehrung die verlangte Rissbreite nach Tabelle 17, Fussnote 1 nur mit mehr Stahl ein, "
        "als die Formel verlangt; wie viel, sagt die Norm nicht. Das Werkzeug prüft das nicht."):
        (
            "La limite selon l’éq. (102) s’applique à l’instant où [Riss:le] se forme. Si la "
            "sollicitation quasi permanente est supérieure – cas courant pour [Platte:un] en "
            "[Feld:sg] –, [Bewehrung:le] ne respecte [Rissbreite:le] exigée selon le tableau 17, "
            "note 1 qu’avec plus d’acier que la formule ne l’exige ; combien, [Norm:le] ne le dit "
            "pas. L’outil ne le vérifie pas."),
    (
        "Die Normalkraft liegt jenseits dessen, was der Querschnitt ganz gezogen oder ganz "
        "gedrückt aufnimmt – es gibt keinen Zustand mit diesem N."):
        (
            "[Normalkraft:Le] dépasse ce que [Querschnitt:le] reprend entièrement tendue ou "
            "entièrement comprimée – il n’existe aucun état avec ce N."),
    (
        "Die Normalkraft liegt jenseits dessen, was der Querschnitt gleichmässig gedehnt aufnimmt "
        "– es gibt keinen Bruchzustand mit diesem N."):
        (
            "[Normalkraft:Le] dépasse ce que [Querschnitt:le] reprend sous [Dehnung:un] uniforme –"
            " il n’existe aucun état de [Bruch:sg] avec ce N."),
    (
        "Die Nulllinie steht senkrecht zur Zugrichtung, {abstand:.1f} mm auf der Druckseite des "
        "Schwerpunkts."):
        (
            "[Nulllinie:Le] est perpendiculaire à la direction de traction, à {abstand:.1f} mm du "
            "côté comprimé [Schwerpunkt:du]."),
    (
        "Die Nulllinie steht senkrecht zur Zugrichtung, {abstand:.1f} mm auf der Zugseite des "
        "Schwerpunkts."):
        (
            "[Nulllinie:Le] est perpendiculaire à la direction de traction, à {abstand:.1f} mm du "
            "côté tendu [Schwerpunkt:du]."),
    (
        "Die Spannglieder mit Vordehnung drücken den Beton schon ohne Last, je mit ihrer Kraft "
        "nach allen Verlusten an ihrer Stelle: am Bruttoquerschnitt eine Normalkraft und ein "
        "Moment. Ihre Spannung an der Ecke, die reisst, kommt zu der aus der Einwirkung."):
        (
            "[Spannglied:Les] avec prédéformation compriment déjà [Beton:le] sans [Last:sg], "
            "chacun avec sa force après toutes les pertes à son emplacement : sur [Querschnitt:le]"
            " brute, [Normalkraft:un] et [Moment:un]. [Spannung:Le] qu’ils produisent à [Ecke:le] "
            "où se forme [Riss:le] s’ajoute à celle due à [Einwirkung:le]."),
    "Die Spannungen gelten mit der Nulllinie parallel zu y oder z und sind darum nur genähert.":
        (
            "[Spannung:Les] valent avec [Nulllinie:le] parallèle à y ou z et ne sont donc "
            "qu’approchées."),
    (
        "Die Stütze hat den gezeichneten Querschnitt und ist an ihren Enden seitlich "
        "unverschieblich gehalten. Vorweg der Querschnitt: seine Art nach Tabelle 7, was 5.3.1 und"
        " 5.3.2 von ihm verlangen und was er plastisch trägt. Je Fall knickt die Achse ohne Moment"
        " nach (15): die Normalkraft gegen χ_K N_pl,Rd. Um die Achse mit Moment wächst es nach "
        "(24), dazu kommt die Ersatzimperfektion der Tabelle 7; (25) hält das Moment 2. Ordnung "
        "gegen μ_d M_pl,Rd aus rechteckigen Spannungsblöcken. Zweiachsig zählen beide Achsen "
        "linear zusammen."):
        (
            "[Stütze:Le] a [Querschnitt:le] dessinée et est tenue latéralement de façon "
            "indéplaçable à ses extrémités. D’abord [Querschnitt:le] : son type selon le tableau "
            "7, ce que 5.3.1 et 5.3.2 exigent d’elle et ce qu’elle reprend plastiquement. Pour "
            "chaque cas, [Knicken:le] autour de [Achse:le] sans [Moment:sg] suit (15) : "
            "[Normalkraft:le] face à χ_K N_pl,Rd. Autour de [Achse:le] avec [Moment:sg], celui-ci "
            "croît selon (24), et s’y ajoute [Ersatzimperfektion:le] du tableau 7 ; (25) limite "
            "[Moment:le] du second ordre à μ_d M_pl,Rd issu [Spannungsblock:des]. En biaxial, les "
            "deux [Achse:pl] s’additionnent linéairement."),
    (
        "Die Verformung rechnet präzise, mit der Parabel und mit dem Bemessungswert des "
        "Elastizitätsmoduls E_cd = E_cm/γ_cE: für Druckglieder mit Einflüssen 2. Ordnung nennt SIA"
        " 262:2025, 4.2.1.17 als Regelwert γ_cE = 1.2. Kriechzahl und Werte wählt das Kapitel. Das"
        " Kriechen weicht den Beton auf: er verformt sich mehr, die Ausmitte zweiter Ordnung "
        "wächst, und der Stab knickt früher – φ = 0 läge dann auf der unsicheren Seite. Im Bereich"
        " der Gebrauchslasten unterscheidet sich die Parabel kaum vom linearen Gesetz, in der Nähe"
        " der Grenzlast erheblich, und genau dort entscheidet sich, ob es noch eine "
        "Gleichgewichtslage gibt. Den Spannungsblock gibt es hier nicht: mit ihm trüge auf flachen"
        " Stücken jede Krümmung dasselbe Moment, und die Ausmitte wäre nicht eindeutig."):
        (
            "[Verformung:Le] est calculée de façon précise, avec la parabole et avec "
            "[Bemessungswert:le] [Elastizitätsmodul:du] E_cd = E_cm/γ_cE : pour les éléments "
            "comprimés soumis à des effets du second ordre, SIA 262:2025, 4.2.1.17 donne comme "
            "valeur usuelle γ_cE = 1.2. Le chapitre choisit [Kriechzahl:le] et les valeurs. "
            "[Kriechen:Le] assouplit [Beton:le] : il se déforme davantage, [Ausmitte:le] du second"
            " ordre croît, et [Stab:le] flambe plus tôt – φ = 0 serait alors du côté de "
            "l’insécurité. Dans le domaine [Last:des] de service, la parabole diffère à peine de "
            "la loi linéaire, près de [Last:le] limite nettement, et c’est précisément là que se "
            "décide s’il existe encore une position [Gleichgewicht:de]. [Spannungsblock:Le] "
            "n’existe pas ici : avec lui, sur des tronçons plats, chaque [Krümmung:sg] porterait "
            "le même [Moment:sg], et [Ausmitte:le] ne serait pas univoque."),
    "Die Widerstände gelten mit der Nulllinie parallel zu y oder z und sind darum nur genähert.":
        (
            "[Widerstand:Les] valent avec [Nulllinie:le] parallèle à y ou z et ne sont donc "
            "qu’approchées."),
    "Die beiden Dehnungsebenen – ε_m im Schwerpunkt, χ positiv mit Zug unten":
        "Les deux plans [Dehnung:des] – ε_m [Schwerpunkt:au], χ positif avec traction en bas",
    (
        "Die grösste Kraft im Glied: mit Verbund bis zur Fliessgrenze, ohne Verbund die nach dem "
        "Spannen"):
        (
            "La plus grande force dans [Spannglied:le] : avec [Verbund:sg] jusqu’à "
            "[Fliessgrenze:le], sans [Verbund:sg] celle après la mise en tension"),
    (
        "Dieselbe Wahl wie die Tragsicherheit: der Momentenwiderstand bei der Druckkraft kommt aus"
        " deren Resistenzlinie."):
        (
            "Le même choix que pour [Tragsicherheit:le] : [Moment:le] résistant sous "
            "[Druckkraft:le] provient de sa courbe d’interaction."),
    (
        "Doppelsymmetrisch heisst: je Werkstoff liegt der Schwerpunkt höchstens "
        "{vs.SYMMETRIE_VERSATZ:g} mm neben der Mitte des Profils, und |I_yz| erreicht höchstens "
        "{vs_symmetrie_i_yz:g} % von √(I_y I_z). Die Theorie 2. Ordnung gilt immer, auch wo (21) "
        "sie erliesse; die Imperfektion wächst mit ω = 1 und wirkt zweiachsig in beiden Achsen "
        "zugleich. μ_d höchstens 1: ob das Moment aus der Normalkraft selbst entsteht, weiss das "
        "Werkzeug nicht. Zweiachsig gilt die Grenze von (25) für die Summe – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "À double symétrie signifie : pour chaque [Werkstoff:sg], [Schwerpunkt:le] se trouve "
            "au plus à {vs.SYMMETRIE_VERSATZ:g} mm du milieu [Profil:du], et |I_yz| atteint au "
            "plus {vs_symmetrie_i_yz:g} % de √(I_y I_z). La théorie du second ordre s’applique "
            "toujours, même là où (21) en dispenserait ; l’imperfection croît avec ω = 1 et agit "
            "en biaxial selon les deux [Achse:pl] à la fois. μ_d au plus 1 : l’outil ne sait pas "
            "si [Moment:le] naît de [Normalkraft:le] lui-même. En biaxial, la limite de (25) "
            "s’applique à la somme – par défaut, non vérifié dans [Norm:le]."),
    (
        "Doppelsymmetrisch: je Werkstoff liegt der Schwerpunkt in der Mitte des Profils, und I_yz "
        "ist null."):
        (
            "À double symétrie : pour chaque [Werkstoff:sg], [Schwerpunkt:le] se trouve au milieu "
            "[Profil:du], et I_yz est nul."),
    (
        "Doppelsymmetrisches I, Knicken aus der Ebene und Kippen nicht verhindert – y die starke "
        "Achse des Profils"):
        (
            "I à double symétrie, [Knicken:le] hors du plan et [Kippen:le] non empêchés – y "
            "[Achse:le] fort [Profil:du]"),
    (
        "Drei Festlegungen stecken in jeder Zahl unten, und alle drei sind Auslegung der Norm und "
        "nicht Rechnung. Erstens das Kriechen: angesetzt wird das φ dieses Kapitels. Ein grösseres"
        " φ weicht den Beton auf, die Druckzone wächst, der Hebelarm wird kleiner und die "
        "Stahlspannung damit grösser; mit φ = 0 gehen die Spannungen zurück, und der Nachweis geht"
        " leichter auf. Mit dem Spannungsblock hängt kein Gesetz am Modul – dort wirkt φ nicht."):
        (
            "Trois choix se trouvent dans chaque nombre ci-dessous, et tous trois relèvent de "
            "l’interprétation de [Norm:le], non [Berechnung:du]. Premièrement [Kriechen:le] : on "
            "applique le φ de ce chapitre. Un φ plus grand assouplit [Beton:le], [Druckzone:le] "
            "s’agrandit, [Hebelarm:le] diminue et [Spannung:le] de l’acier augmente donc ; avec φ "
            "= 0, [Spannung:les] diminuent, et [Nachweis:le] est plus facilement satisfaite. Avec "
            "[Spannungsblock:le], aucune loi ne dépend du module – φ n’y a pas d’effet."),
    (
        "Drittens die Grenze: σ_s,adm = f_yd − 80 N/mm², mit dem Bemessungswert, wie ihn die Norm "
        "in Tabelle 17 ausdrücklich nennt – für B500 sind das 355 N/mm². Das ist etwas anderes als"
        " das Fliessplateau oben: dort geht es darum, was der Stahl tut, hier darum, wie viel "
        "Abstand man davon verlangt."):
        (
            "Troisièmement, la limite : σ_s,adm = f_yd − 80 N/mm², avec [Bemessungswert:le], comme"
            " [Norm:le] l’indique expressément au tableau 17 – pour B500, cela fait 355 N/mm². "
            "C’est autre chose que le palier d’écoulement plus haut : là, il s’agit de ce que fait"
            " l’acier, ici de la marge que l’on exige vis-à-vis de lui."),
    "Druck allein, ohne Knicken": "Compression seule, sans [Knicken:sg]",
    "Druck im Holz, ohne Knicken": "Compression dans [Holz:le], sans [Knicken:sg]",
    (
        "Druck und zweiachsige Biegung im Stab – N_K,Rd das kleinere, M_Rd um die starke Achse "
        "M_D,Rd"):
        (
            "Compression et [Biegung:sg] biaxiale dans [Stab:le] – N_K,Rd la plus petite, M_Rd "
            "autour de [Achse:le] fort M_D,Rd"),
    "Druckfeld": "Champ de compression",
    (
        "Druckgurt: der Flansch {gurt.b:.0f} × {gurt.t_f:.1f} mm und ein Drittel der gedrückten "
        "Höhe {stege}, {drittel:.1f} × {gurt.t_w:.1f} mm."):
        (
            "[Flansch:Sg] comprimée : [Flansch:le] {gurt.b:.0f} × {gurt.t_f:.1f} mm et un tiers de"
            " la hauteur comprimée {stege}, {drittel:.1f} × {gurt.t_w:.1f} mm."),
    "Druckspannung": "[Spannung:Sg] de compression",
    "Druckwiderstand am wirksamen Querschnitt":
        "[Widerstand:Sg] en compression sur [Querschnitt:le] efficace",
    "Druckwiderstand des Querschnitts, je Baustahl mit seinem f_y":
        "[Widerstand:Sg] en compression [Querschnitt:du], chaque [Baustahl:sg] avec son f_y",
    "Druckwiderstand eines Holzquerschnitts":
        "[Widerstand:Sg] en compression d’une [Querschnitt:sg] en [Holz:sg]",
    "Druckwiderstand in Klasse 4, am wirksamen Querschnitt":
        "[Widerstand:Sg] en compression en [Sorte:sg] 4, sur [Querschnitt:le] efficace",
    "Druckwiderstand in Klasse {klasse}": "[Widerstand:Sg] en compression en [Sorte:sg] {klasse}",
    "Druckwiderstand, Σ A · f je Werkstoff":
        "[Widerstand:Sg] en compression, Σ A · f par [Werkstoff:sg]",
    "Druckwiderstand, Σ f A je Werkstoff":
        "[Widerstand:Sg] en compression, Σ f A par [Werkstoff:sg]",
    "Druckwiderstand: Σ A · f gedrückt": "[Widerstand:Sg] en compression : Σ A · f comprimé",
    (
        "Druckzone als Spannungsblock der Höhe 0.85·x mit durchgehend {self.beton_satz.beton}; "
        "gedrückter Stahl bleibt unberücksichtigt. Die Bewehrung ist je Seite zu einer Lage "
        "zusammengefasst, das Moment bezieht sich auf die halbe Querschnittshöhe."):
        (
            "[Druckzone:Sg] représentée par [Spannungsblock:un] de hauteur 0.85·x avec "
            "{self.beton_satz.beton} sur toute sa hauteur ; l’acier comprimé n’est pas pris en "
            "compte. [Bewehrung:Le] est regroupée en une seule nappe par côté, et [Moment:le] se "
            "rapporte à la mi-hauteur [Querschnitt:du]."),
    "Druckzonenhöhe aus dem Kräftegleichgewicht":
        "[Druckzonenhöhe:Sg] à partir de [Gleichgewicht:le] des forces",
    "Druckzonenhöhe bei reiner Biegung": "[Druckzonenhöhe:Sg] en [Biegung:sg] pure",
    "Duktilität je Richtung": "[Duktilität:Sg] par direction",
    "Duktilitätsnachweis – {querschnitt.name}":
        "[Nachweis:Sg] [Duktilität:de] – {querschnitt.name}",
    "Durchbiegung mit E_cm": "[Durchbiegung:Sg] avec E_cm",
    "Dübel für volle Verdübelung": "[Dübel:Pl] pour [Verdübelung:un] complète",
    "Dübel zwischen dem Schnitt und dem Momentennullpunkt":
        "[Dübel:Pl] entre [Schnitt:le] et le point de [Moment:sg] nul",
    "Eckpunkt": "Sommet",
    "Eckpunkte der Resistenzlinie aus Handrechnung":
        "Sommets de la courbe d’interaction selon [Handrechnung:le]",
    (
        "Ein Baustahl ist S420 oder S460, aber x_p/h = {b.x_p:.1f}/{b.h:.1f} = {b.verhaeltnis:.3f}"
        " ≤ {vw.BETA_AB:g}: β = 1."):
        (
            "[Baustahl:Un] est un S420 ou un S460, mais x_p/h = {b.x_p:.1f}/{b.h:.1f} = "
            "{b.verhaeltnis:.3f} ≤ {vw.BETA_AB:g} : β = 1."),
    (
        "Ein Querschnitt kann Schnittgrössen umlagern, wenn die Bewehrung fliesst, bevor der Beton"
        " bricht – dann ist die Druckzone klein. Gemessen wird das an x/d bei reiner Biegung: x "
        "ist der Abstand der Nulllinie vom gedrücktesten Betonpunkt, d der des Schwerpunkts der "
        "Zugbewehrung, beide senkrecht zur Nulllinie. Zur Zugbewehrung zählen die gedehnten Stäbe "
        "auf der gezogenen Seite des Schwerpunkts; liegen dort verschiedene Stähle, gilt die "
        "Grenze des festesten."):
        (
            "[Querschnitt:Un] peut redistribuer [Schnittgrösse:les] si [Bewehrung:le] se plastifie"
            " avant que [Beton:le] ne se rompe – [Druckzone:le] est alors petite. On le mesure par"
            " x/d en [Biegung:sg] pure : x est la distance [Nulllinie:du] au point [Beton:du] le "
            "plus comprimé, d celle [Schwerpunkt:du] [Zugbewehrung:du], toutes deux "
            "perpendiculairement [Nulllinie:au]. [Zugbewehrung:Le] comprend les [Stab:pl] "
            "allongées du côté tendu [Schwerpunkt:du] ; si des aciers différents s’y trouvent, la "
            "limite du plus résistant s’applique."),
    (
        "Ein geneigtes Spannglied trägt mit seiner lotrechten Kraft F·sin β_p einen Teil der "
        "Querkraft V_z; ist β_p positiv, wirkt sie wie ein positives V_z. Wirkt sie in einem "
        "Lastfall wie dessen V_z, trägt sie es mit, mit der Kraft nach allen Verlusten P∞; wirkt "
        "sie entgegen, kommt sie dazu, mit der grössten Kraft im Glied P_max. Die Wände tragen den"
        " Rest, und in der Torsion fehlt ihnen das Moment der lotrechten Kräfte um den "
        "Schwerpunkt. Gleichung (50) schreibt den mitgetragenen Teil dem Widerstand zu; hier "
        "mindert er die Kraft der Wände – an der Grenze dasselbe, und nur so verteilt er sich auf "
        "mehrere Wände."):
        (
            "[Spannglied:Un] incliné reprend, par sa force verticale F·sin β_p, une partie "
            "[Querkraft:du] V_z ; si β_p est positif, elle agit comme un V_z positif. Si, dans "
            "[Lastfall:un], elle agit dans le sens de son V_z, elle contribue à le reprendre, avec"
            " la force après toutes les pertes P∞ ; si elle agit en sens contraire, elle s’y "
            "ajoute, avec la plus grande force dans [Spannglied:le] P_max. [Wand:Les] reprennent "
            "le reste, et en [Torsion:sg] il leur manque [Moment:le] des forces verticales autour "
            "[Schwerpunkt:du]. L’équation (50) attribue la part ainsi reprise [Widerstand:au] ; "
            "ici, elle réduit la force [Wand:des] – à la limite, cela revient au même, et ce n’est"
            " qu’ainsi qu’elle se répartit sur plusieurs [Wand:pl]."),
    (
        "Ein zu schwach bewehrter Querschnitt reisst und versagt im selben Augenblick. Darum muss "
        "der bewehrte Querschnitt mehr tragen als der unbewehrte im Augenblick des Risses: M_Rd "
        "bei N = 0 mindestens das Rissmoment. Das Rissmoment gehört dem ungerissenen "
        "Bruttoquerschnitt; bei unsymmetrischer Form mit dem Deviationsmoment."):
        (
            "[Querschnitt:Un] trop faiblement armée se rompt dès la fissuration. C’est pourquoi "
            "[Querschnitt:le] armée doit porter plus que celle non armée à l’instant de la "
            "fissuration : M_Rd pour N = 0 au moins égal [Rissmoment:au]. [Rissmoment:Le] est "
            "celui [Querschnitt:du] brute non fissurée ; pour une forme non symétrique, avec le "
            "produit d’inertie."),
    "Einachsig bleibt die Nulllinie waagrecht, und M_z zählt nicht – wie in der Tragsicherheit.":
        (
            "Dans le cas uniaxial, [Nulllinie:le] reste horizontal et M_z ne compte pas – comme "
            "pour [Tragsicherheit:le]."),
    (
        "Einachsig: nachgewiesen wird M_y. Das M_z = {pl_m_z:.1f} kNm, das der unsymmetrische "
        "Querschnitt dabei weckt, wird übergangen."):
        (
            "Uniaxial : on vérifie M_y. Le M_z = {pl_m_z:.1f} kNm que [Querschnitt:le] non "
            "symétrique engendre ce faisant est ignoré."),
    (
        "Einachsig: nachgewiesen wird M_y. Das M_z = {punkt_m_z:.1f} kNm, das der unsymmetrische "
        "Querschnitt dabei weckt, wird übergangen."):
        (
            "Uniaxial : on vérifie M_y. Le M_z = {punkt_m_z:.1f} kNm que [Querschnitt:le] non "
            "symétrique engendre ce faisant est ignoré."),
    "Eine Resistenzlinie gibt es mit {arten} – nicht mit «{art}».":
        "Une courbe d’interaction existe avec {arten} – pas avec « {art} ».",
    (
        "Eine aufgezwungene Krümmung erzeugt beim Reissen ein Moment, das die Bewehrung übernehmen"
        " muss – ohne über die zulässige Stahlspannung zu kommen. Nicht zu verwechseln mit dem "
        "Nachweis gegen sprödes Versagen: dort steht der Biegewiderstand gegen das Rissmoment, "
        "hier die Stahlspannung gegen ihre Grenze."):
        (
            "[Krümmung:Un] imposée produit, lors de la fissuration, [Moment:un] que [Bewehrung:le]"
            " doit reprendre – sans dépasser [Spannung:le] admissible dans l’acier. À ne pas "
            "confondre avec [Nachweis:le] vis-à-vis [Bruch:du] fragile : là, [Biegewiderstand:le] "
            "est comparée [Rissmoment:au], ici [Spannung:le] dans l’acier à sa limite."),
    (
        "Eine aufgezwungene oder behinderte Verkürzung zieht den Querschnitt, bis er reisst. Die "
        "Kraft, die der Beton dabei abgibt, muss die Bewehrung übernehmen – ohne über die "
        "zulässige Stahlspannung zu kommen; so bleiben die Risse fein. Nicht zu verwechseln mit "
        "dem Nachweis gegen sprödes Versagen: dort steht der Widerstand gegen die "
        "Rissbeanspruchung."):
        (
            "Un raccourcissement imposé ou empêché met [Querschnitt:le] en traction jusqu’à la "
            "fissuration. La force que [Beton:le] libère alors doit être reprise par "
            "[Bewehrung:le] – sans dépasser [Spannung:le] admissible dans l’acier ; ainsi, "
            "[Riss:les] restent fines. À ne pas confondre avec [Nachweis:le] vis-à-vis [Bruch:du] "
            "fragile : là, [Widerstand:le] est comparée [Schnittgrösse:au] de fissuration."),
    (
        "Eine verschmierte Linie mit ihrer Fläche von Hand hat keinen Durchmesser – sie bekommt "
        "einen fiktiven, als lägen ihre Stäbe 150 mm auseinander (Annahme). Eine aus ⌀ und Teilung"
        " behält ihren ⌀."):
        (
            "Une ligne répartie dont l’aire est saisie à la main n’a pas de diamètre – elle en "
            "reçoit un fictif, comme si ses [Stab:pl] étaient espacées de 150 mm ([Annahme:sg]). "
            "Une ligne définie par ⌀ et [Teilung:sg] garde son ⌀."),
    "Einwirkung 1. Ordnung, ohne Imperfektion; eine Knicklänge null heisst gehalten":
        (
            "[Einwirkung:Sg] du premier ordre, sans imperfection ; [Knicklänge:un] nulle signifie "
            "maintenu"),
    "Einwirkung 1. Ordnung, ohne Imperfektionen; eine Länge null heisst gehalten":
        (
            "[Einwirkung:Sg] du premier ordre, sans imperfections ; une longueur nulle signifie "
            "maintenu"),
    "Einwirkung im normierten Diagramm": "[Einwirkung:Sg] dans [Diagramm:le] normé",
    "Einwirkung und Stab": "[Einwirkung:Sg] et [Stab:sg]",
    "Einwirkung und Stab – eine Länge null heisst gehalten":
        "[Einwirkung:Sg] et [Stab:sg] – une longueur nulle signifie maintenu",
    "Einwirkung und Stütze": "[Einwirkung:Sg] et [Stütze:sg]",
    "Einwirkung und System": "[Einwirkung:Sg] et système",
    "Elastischer Widerstand in Klasse 3": "[Widerstand:Sg] élastique en [Sorte:sg] 3",
    "Elastisches Widerstandsmoment": "[Widerstandsmoment:Sg] élastique",
    "Elastisches Widerstandsmoment um {s}, ganzer Querschnitt":
        "[Widerstandsmoment:Sg] élastique autour de {s}, [Querschnitt:sg] entière",
    "Elastisches Widerstandsmoment, ganzer Querschnitt":
        "[Widerstandsmoment:Sg] élastique, [Querschnitt:sg] entière",
    "Erfüllungsgrad bei fester Normalkraft und fester Richtung":
        "[Erfüllungsgrad:Sg] à [Normalkraft:sg] fixe et direction fixe",
    "Erfüllungsgrad bei fester Normalkraft – einachsig um y":
        "[Erfüllungsgrad:Sg] à [Normalkraft:sg] fixe – uniaxial autour de y",
    "Ersatzimperfektion": "[Ersatzimperfektion:Sg]",
    "Ersatzimperfektion um {achse}, Kurve {k.kurve}, Spalte EE":
        "[Ersatzimperfektion:Sg] autour de {achse}, courbe {k.kurve}, cas EE",
    "Ersatzimperfektion um {a}: Kurve {kurve}, L/{b.nenner:g}":
        "[Ersatzimperfektion:Sg] autour de {a} : courbe {kurve}, L/{b.nenner:g}",
    (
        "Erzeugt die gefundene Ebene die Einwirkung nicht, gibt es zu ihr keine Ebene, und der "
        "Nachweis sagt das, statt die Probe abzuhaken. Das kommt vor, wo ein Gesetz springt wie "
        "der Spannungsblock: bei viel Druck und wenig Moment liegt der Block immer ganz an einem "
        "Rand und gibt mehr Moment, als einwirkt."):
        (
            "Si le plan trouvé ne produit pas [Einwirkung:le], il n’existe pas de plan pour elle, "
            "et [Nachweis:le] le dit au lieu de cocher le contrôle. Cela arrive là où "
            "[Werkstoffgesetz:un] présente un saut, comme [Spannungsblock:le] : avec beaucoup de "
            "compression et peu [Moment:de], le bloc se trouve toujours entièrement contre "
            "[Rand:un] et donne plus [Moment:de] qu’il n’en agit."),
    "Es gibt keine Schubwand, die Querkraft oder Torsion aufnehmen könnte.":
        "Il n’y a [Schubwand:aucun] capable de reprendre [Querkraft:le] ou [Torsion:le].",
    "Exponent der Interaktion": "Exposant d’interaction",
    "Festigkeiten": "[Widerstand:Pl]",
    "Festigkeiten im plastischen Zustand – der Beton nur gedrückt{blech}":
        "[Widerstand:Pl] à l’état plastique – [Beton:le] seulement comprimé{blech}",
    "Festigkeiten je Werkstoff": "[Widerstand:Pl] par [Werkstoff:sg]",
    "Festigkeiten wie in den Kennzahlen: {teile}.":
        "[Widerstand:Pl] comme dans les indicateurs : {teile}.",
    "Fliessgrenze des Profils": "[Fliessgrenze:Sg] [Profil:du]",
    (
        "Fliesst die Bewehrung, bleibt ihre Spannung am Plateau stehen, während die Dehnung "
        "weiterwächst. Verglichen wird dann die Dehnung: ε_s gegen ε_s,adm = σ_s,adm / E_s. "
        "Solange der Stahl elastisch bleibt, ist das genau der Spannungsvergleich; fliesst er, "
        "fällt der Nachweis durch, und zwar um so deutlicher, je weiter er gedehnt ist."):
        (
            "Lorsque [Bewehrung:le] se plastifie, sa [Spannung:sg] reste sur le palier tandis que "
            "[Dehnung:le] continue de croître. On compare alors [Dehnung:le] : ε_s face à ε_s,adm "
            "= σ_s,adm / E_s. Tant que l’acier reste élastique, c’est exactement la comparaison "
            "des [Spannung:pl] ; s’il se plastifie, [Nachweis:le] n’est pas satisfaite, et "
            "d’autant plus nettement qu’il est allongé."),
    "Fläche aus Baustahl": "Aire [Baustahl:du]",
    "Fläche des Blechs über die Breite b": "Aire [Blech:du] sur la largeur b",
    "Fläche des Druckgurts": "Aire [Flansch:du] comprimée",
    "Fläche und Festigkeit je Werkstoff": "Aire et [Widerstand:sg] par [Werkstoff:sg]",
    "Folge läuft nicht ein → keine Gleichgewichtslage unter dieser Druckkraft.":
        (
            "La suite ne converge pas → aucune position [Gleichgewicht:de] sous cette "
            "[Druckkraft:sg]."),
    "Für den Längsschub fehlt noch {self.kennzahlen.laengsschub.fehlt_in_worten} – {KACHEL}.":
        (
            "Pour [Längsschub:le], il manque encore {self.kennzahlen.laengsschub.fehlt_in_worten} "
            "– {KACHEL}."),
    "Ganz einbetoniert: das lokale Beulen braucht keinen Nachweis (5.3.1.7).":
        (
            "Entièrement enrobé de [Beton:sg] : [Beulen:le] local ne nécessite pas [Nachweis:de] "
            "(5.3.1.7)."),
    "Gedrückt und frei gezeichnet: {namen} – höchstens Klasse {klasse}.":
        "Comprimé et dessiné librement : {namen} – au plus [Sorte:sg] {klasse}.",
    (
        "Gedrückt und frei gezeichnet: {namen} – wie sie gehalten sind, weiss das Werkzeug nicht: "
        "über Klasse 2."):
        (
            "Comprimé et dessiné librement : {namen} – l’outil ne sait pas comment ils sont "
            "maintenus : au-delà de [Sorte:le] 2."),
    "Gefundene Dehnungsebene": "Plan [Dehnung:des] trouvé",
    "Gefundene Dehnungsebene: Zugrichtung, Dehnung im Schwerpunkt, Krümmung":
        (
            "Plan [Dehnung:des] trouvé : direction de la traction, [Dehnung:sg] [Schwerpunkt:au], "
            "[Krümmung:sg]"),
    (
        "Gehalten, L_K,{a} = 0: das Moment wächst nicht, ohne Imperfektion – M_{a},Ed,II = "
        "|M_{a},Ed| = {b_m:.1f} kNm."):
        (
            "Maintenu, L_K,{a} = 0 : [Moment:le] ne croît pas, sans imperfection – M_{a},Ed,II = "
            "|M_{a},Ed| = {b_m:.1f} kNm."),
    "Gehalten, L_K,{a} = 0: kein Knicken um {a}, χ_K = 1.":
        "Maintenu, L_K,{a} = 0 : [Knicken:aucun] autour de {a}, χ_K = 1.",
    (
        "Gemindert: {namen}. Ein Teil eines Blechs zählt mit 1 − ρ; in den Tabellen steht, was die"
        " Querkraft nimmt, mit negativer Kraft."):
        (
            "Réduit : {namen}. Dans [Blech:un], une partie compte avec 1 − ρ ; les tableaux "
            "indiquent ce que prend [Querkraft:le], avec une force négative."),
    (
        "Gerechnet mit voller Verdübelung, wie 5.1.2.1 es annimmt: Stahl und Beton tragen "
        "zusammen, ohne Schlupf."):
        (
            "Calculé avec [Verdübelung:un] complète, comme le suppose 5.1.2.1 : l’acier et "
            "[Beton:le] portent ensemble, sans mouvement relatif."),
    (
        "Gerechnet wird am gerissenen Querschnitt: der Beton nimmt keinen Zug auf (SIA 262:2025, "
        "4.1.4.1.4), die Bewehrung wirkt auf Zug und auf Druck. Jeder gezogene Stab hält gegen "
        "seine Grenze; massgebend ist der mit dem kleinsten Erfüllungsgrad."):
        (
            "[Berechnung:Le] porte sur [Querschnitt:le] fissurée : [Beton:le] ne reprend pas de "
            "traction (SIA 262:2025, 4.1.4.1.4), [Bewehrung:le] agit en traction et en "
            "compression. Chaque [Stab:sg] tendue est comparée à sa limite ; est déterminante "
            "celle qui a [Erfüllungsgrad:le] le plus petit."),
    (
        "Gerechnet wird am gerissenen Querschnitt: der Beton nimmt keinen Zug auf (SIA 262:2025, "
        "4.1.4.1.4). Die Bewehrung wirkt auf Zug und auf Druck – nur in der Handrechnung zählt die"
        " gedrückte nicht. Gemessen wird an der am stärksten gezogenen Lage.{mehrere}"):
        (
            "[Berechnung:Le] porte sur [Querschnitt:le] fissurée : [Beton:le] ne reprend pas de "
            "traction (SIA 262:2025, 4.1.4.1.4). [Bewehrung:Le] agit en traction et en compression"
            " – seul [Handrechnung:le] ignore celle qui est comprimée. La mesure se fait à la "
            "nappe la plus tendue.{mehrere}"),
    (
        "Gesucht wird die Ebene, die N, M_y und M_z zugleich trägt. Zu einer festen Zugrichtung n "
        "ist es dieselbe Aufgabe wie bei der Platte: zwei geschachtelte Suchen finden ε_0 und κ, "
        "mit denen N und das Moment um die Nulllinie stimmen, {wie_gesucht_suche}. Übrig bleibt "
        "das Moment entlang der Nulllinie; die Zugrichtung wird gedreht, bis auch es stimmt – bei "
        "einem symmetrischen Querschnitt steht sie senkrecht zum Moment, bei einem unsymmetrischen"
        " nicht. Nachgewiesen wird das Ergebnis: die Probe, dass die Ebene die Einwirkung erzeugt."):
        (
            "On cherche le plan qui reprend à la fois N, M_y et M_z. Pour une direction de "
            "traction n fixe, c’est la même tâche que pour [Platte:le] : deux recherches "
            "imbriquées trouvent ε_0 et κ pour lesquels N et [Moment:le] autour [Nulllinie:du] "
            "concordent, {wie_gesucht_suche}. Il reste [Moment:le] le long [Nulllinie:du] ; la "
            "direction de traction est tournée jusqu’à ce qu’il concorde aussi – elle est "
            "perpendiculaire [Moment:au] si [Querschnitt:le] est symétrique, pas sinon. On vérifie"
            " [Ergebnis:le] : le contrôle que le plan produit [Einwirkung:le]."),
    (
        "Gesucht wird die grösste Druckkraft mit Gleichgewichtslage. Die gewollte Ausmitte e_1d "
        "bleibt dabei fest – sie gehört zum System und nicht zur Last, M_Ed,1 wächst also mit. Bei"
        " N = 0 trägt der Stab immer; von dort aus wird das Fenster halbiert, bis getragene und "
        "nicht getragene Kraft zusammenfallen."):
        (
            "On cherche la plus grande [Druckkraft:sg] avec position [Gleichgewicht:de]. "
            "[Ausmitte:Le] voulue e_1d reste fixe – elle appartient au système et non [Last:au], "
            "M_Ed,1 croît donc avec elle. Pour N = 0, [Stab:le] porte toujours ; à partir de là, "
            "l’intervalle est divisé par deux jusqu’à ce que la force reprise et la force non "
            "reprise coïncident."),
    (
        "Gesucht wird in zwei geschachtelten Suchen, {wie_gesucht_suche}. Innen: zu einer "
        "festgehaltenen Krümmung χ wird ε_m gesucht, bis N_int die verlangte Normalkraft trifft – "
        "das geht sicher, weil mehr Dehnung immer mehr Zug bedeutet. Aussen: mit diesem ε_m bleibt"
        " ein Moment übrig, und χ wird gesucht, bis auch M_int stimmt – hier trägt die Monotonie, "
        "dass mehr Krümmung mehr Moment heisst."):
        (
            "La recherche se fait par deux recherches imbriquées, {wie_gesucht_suche}. À "
            "l’intérieur : pour [Krümmung:un] χ fixée, on cherche ε_m jusqu’à ce que N_int "
            "atteigne [Normalkraft:le] demandé – cela réussit à coup sûr, car plus [Dehnung:de] "
            "signifie toujours plus de traction. À l’extérieur : avec cet ε_m, il reste "
            "[Moment:un], et on cherche χ jusqu’à ce que M_int concorde aussi – ici, c’est la "
            "monotonie qui porte : plus [Krümmung:de] signifie plus [Moment:de]."),
    "Gewollte Ausmitte": "[Ausmitte:Sg] voulue",
    "Gewollte Ausmitte und Ausmitte 2. Ordnung – allgemein":
        "[Ausmitte:Sg] voulue et [Ausmitte:sg] du second ordre – cas général",
    "Gezogene Bewehrung, je Element der ungünstigste Stab":
        "[Bewehrung:Sg] tendue, par élément [Stab:le] la plus défavorable",
    "Gleichmässiger Druck, ohne Bewehrung": "Compression uniforme, sans [Bewehrung:sg]",
    "Grenzen": "Limites",
    "Grenzkraft des Stabes": "Force limite [Stab:du]",
    "Grösste Druckkraft": "[Druckkraft:Sg] maximale",
    "Grösste Kraft eines geneigten Spannglieds": "Force maximale dans [Spannglied:un] incliné",
    "Grösste Kraft im Glied, {g.name}": "Force maximale dans [Spannglied:le], {g.name}",
    "Grösste Zugdehnung in der Bewehrung":
        "Plus grande [Dehnung:sg] de traction dans [Bewehrung:le]",
    "Grösste Zugkraft": "[Zugkraft:Sg] maximale",
    "Grösste Zugspannung in der Bewehrung":
        "Plus grande [Spannung:sg] de traction dans [Bewehrung:le]",
    "Hilfsgrösse der Nulllinie": "Grandeur auxiliaire [Nulllinie:du]",
    "Hilfswert beim Knicken": "Valeur auxiliaire pour [Knicken:le]",
    "Hilfswert um {a}, β_c für {self.holz.art.value}":
        "Valeur auxiliaire autour de {a}, β_c pour {self.holz.art.value}",
    (
        "Holz rechnet linear (SIA 265, 4.1.2): die Spannungen sind elastisch, am "
        "Bruttoquerschnitt. Was die Nachweise der Lastfälle, die Kennzahlen und der Stab daraus "
        "lesen, steht hier einmal."):
        (
            "[Holz:Le] est calculé linéairement (SIA 265, 4.1.2) : les [Spannung:pl] sont "
            "élastiques, sur [Querschnitt:le] brute. Ce que [Nachweis:les] [Lastfall:des], les "
            "indicateurs et [Stab:le] en tirent figure ici une seule fois."),
    "Holzquerschnitt": "[Querschnitt:Sg] en [Holz:sg]",
    "Holzquerschnitt – {analyse.name}": "[Querschnitt:Sg] en [Holz:sg] – {analyse.name}",
    "Häufiger Lastfall": "[Lastfall:Sg] fréquent",
    "Höhe der Druckzone": "[Druckzonenhöhe:Sg]",
    "Höhe des Brettschichtholzes, in z": "Hauteur [Holz:du] lamellé-collé, selon z",
    "Höhe des Profils": "Hauteur [Profil:du]",
    "Höhe des Querschnitts quer zur Nulllinie":
        "Hauteur [Querschnitt:du] perpendiculairement [Nulllinie:au]",
    "Höhe des Rechtecks": "Hauteur du rectangle",
    "Höhe {h_formatiert} mm, nicht unter 600 mm: k_h = 1":
        "Hauteur {h_formatiert} mm, pas inférieure à 600 mm : k_h = 1",
    "Höhenbeiwert unter 600 mm Höhe, für die Biegung um y":
        (
            "Coefficient de hauteur pour une hauteur inférieure à 600 mm, pour [Biegung:le] autour"
            " de y"),
    "Ideale Knicklast": "[Last:Sg] critique idéale de [Knicken:sg]",
    "Ideelle Kippspannung": "[Spannung:Sg] critique de [Kippen:sg]",
    "Ideelles Kippmoment": "[Moment:Sg] critique de [Kippen:sg]",
    "Ihr Moment um den Schwerpunkt": "Leur [Moment:sg] autour [Schwerpunkt:du]",
    (
        "Im Bereich negativer Momente lässt 6.1.1.6 keine Teilverdübelung zu: verlangt ist volle "
        "Verdübelung. Das Werkzeug sieht ihn, wo Beton und Betonstahl ausserhalb der Profile "
        "zusammen gezogen sind oder das Moment die Seite des Betons zieht (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "Dans la zone des [Moment:pl] négatifs, 6.1.1.6 n’admet pas [Verdübelung:de] "
            "partielle : [Verdübelung:un] complète est exigée. L’outil identifie cette zone là où "
            "[Beton:le] et [Betonstahl:le] hors des [Profil:pl] sont tendus ensemble ou là où "
            "[Moment:le] tend le côté [Beton:du] (par défaut, non vérifié dans [Norm:le])."),
    "Im Kasten, hier im Rechteckrohr": "Dans un caisson, ici dans [Rohr:le] rectangulaire",
    "Imperfektionsbeiwert beim Kippen": "Facteur d’imperfection pour [Kippen:le]",
    "Imperfektionsbeiwert der Knickspannungskurve":
        "Facteur d’imperfection de la courbe de [Knicken:sg]",
    "Imperfektionsbeiwert eines Walzprofils": "Facteur d’imperfection pour [Profil:un] laminé",
    "Innerer Hebelarm": "[Hebelarm:Sg] interne",
    (
        "Je Lastfall der plastische Zustand bei N_Ed, dessen Moment die Seite von M_y,Ed zieht – "
        "wie im Verbundträger: Blech und Betonstahl ganz gezogen, der Beton nur gedrückt, mit 0.85"
        " f_cd über die ganze Druckzone. Bei negativem Moment zählt das Blech nicht. Die "
        "Normalkraft bleibt, das Moment wächst, bis der Widerstand erreicht ist."):
        (
            "Pour chaque [Lastfall:sg], l’état plastique à N_Ed dont [Moment:le] tend le même côté"
            " que M_y,Ed – comme dans [Träger:un] mixte : [Blech:le] et [Betonstahl:le] "
            "entièrement tendus, [Beton:le] seulement comprimé, avec 0.85 f_cd sur toute "
            "[Druckzone:le]. Pour [Moment:un] négatif, [Blech:le] ne compte pas. [Normalkraft:Le] "
            "reste constant, [Moment:le] croît jusqu’à ce que [Widerstand:le] soit atteinte."),
    (
        "Je Lastfall der plastische Zustand bei N_Ed, dessen Moment in die Richtung der Einwirkung"
        " zeigt: Baustahl und Betonstahl ganz gezogen oder ganz gedrückt, der Beton nur gedrückt, "
        "mit 0.85 f_cd über die ganze Druckzone. Er gilt, wenn jedes Blech an seiner Nulllinie in "
        "Klasse 1 oder 2 liegt und gezogener Betonstahl in der Duktilitätsklasse B oder C ist. "
        "Grosse Querkraft mindert die Bleche, in denen sie steht, wie im Stahl. Die Normalkraft "
        "bleibt, das Moment wächst in seiner Richtung, bis der Widerstand erreicht ist."):
        (
            "Pour chaque [Lastfall:sg], l’état plastique à N_Ed dont [Moment:le] est orienté dans "
            "la direction [Einwirkung:du] : [Baustahl:le] et [Betonstahl:le] entièrement tendus ou"
            " entièrement comprimés, [Beton:le] seulement comprimé, avec 0.85 f_cd sur toute "
            "[Druckzone:le]. Il s’applique si chaque [Blech:sg] se trouve, pour son "
            "[Nulllinie:sg], en [Sorte:sg] 1 ou 2 et si [Betonstahl:le] tendu est en [Sorte:sg] de"
            " [Duktilität:sg] B ou C. Un grand [Querkraft:sg] réduit les [Blech:pl] dans "
            "lesquelles il agit, comme pour l’acier. [Normalkraft:Le] reste constant, [Moment:le] "
            "croît dans sa direction jusqu’à ce que [Widerstand:le] soit atteinte."),
    (
        "Je Lastfall die Querkraft V_z,Ed über die ganze Breite der Decke, gegen ihren "
        "Querkraftwiderstand und gegen den Längsschubwiderstand zwischen Blech und Beton – beide "
        "aus den Kennzahlen."):
        (
            "Pour chaque [Lastfall:sg], [Querkraft:le] V_z,Ed sur toute la largeur [Decke:du], "
            "face à sa [Querkraftwiderstand:sg] et à [Widerstand:le] [Längsschub:au] entre "
            "[Blech:le] et [Beton:le] – toutes deux tirées des indicateurs."),
    (
        "Je Lastfall die Schubspannung aus Querkraft nach Jourawski, τ = V/A_V, und aus Torsion am"
        " Rechteck, τ_tor = T/W_T. Dann die Gleichung, die der Lastfall braucht; mit beidem "
        "wachsen Querkraft und Torsion zusammen um λ."):
        (
            "Pour chaque [Lastfall:sg], [Schubspannung:le] due [Querkraft:au] selon Jourawski, τ ="
            " V/A_V, et due [Torsion:au] sur le rectangle, τ_tor = T/W_T. Puis l’équation dont "
            "[Lastfall:le] a besoin ; avec les deux, [Querkraft:le] et [Torsion:le] croissent "
            "ensemble de λ."),
    (
        "Je Lastfall die Spannungen am Bruttoquerschnitt, linear: aus der Normalkraft σ = N/A, aus"
        " jedem Moment σ_m = M/W. Dann die Gleichung, die der Lastfall braucht. Die Normalkraft "
        "bleibt, die Momente wachsen um λ, bis die Gleichung aufgeht."):
        (
            "Pour chaque [Lastfall:sg], les [Spannung:pl] sur [Querschnitt:le] brute, linéaires : "
            "issues [Normalkraft:du] σ = N/A et de chaque [Moment:sg] σ_m = M/W. Puis l’équation "
            "dont [Lastfall:le] a besoin. [Normalkraft:Le] reste constant, les [Moment:pl] "
            "croissent de λ jusqu’à ce que l’équation soit satisfaite."),
    (
        "Je Lastfall zuerst die Klasse: jedes Blech jedes Profils, plastisch an der Nulllinie, an "
        "der der Querschnitt bei N_Ed versagt, elastisch an den Spannungen, bei denen (54) gerade "
        "aufgeht. Dann der Widerstand nach der Klasse – plastisch, elastisch nach (54) oder am "
        "wirksamen Querschnitt nach (60). Die Normalkraft bleibt, das Moment wächst in seiner "
        "Richtung, bis der Widerstand erreicht ist."):
        (
            "Pour chaque [Lastfall:sg], d’abord [Sorte:le] : chaque [Blech:sg] de chaque "
            "[Profil:sg], en plastique à [Nulllinie:le] pour lequel [Querschnitt:le] se rompt sous"
            " N_Ed, en élastique aux [Spannung:pl] pour lesquelles (54) est tout juste satisfaite."
            " Puis [Widerstand:le] selon [Sorte:le] – plastique, élastique selon (54) ou sur "
            "[Querschnitt:le] efficace selon (60). [Normalkraft:Le] reste constant, [Moment:le] "
            "croît dans sa direction jusqu’à ce que [Widerstand:le] soit atteinte."),
    (
        "Je Profil allein, ohne Normalkraft und Biegung: kein Blech ist gedrückt, der Querschnitt "
        "rechnet plastisch. Beim I und beim U prüft (42), ob der Steg beulen kann; tut er es, "
        "trägt er nach (13). Die Wände eines Rechteckrohrs tragen je nach (13), Vollstahl mit dem "
        "ganzen Querschnitt. Zusammen tragen die Profile die Summe; frei gezeichnete Flächen "
        "tragen nichts."):
        (
            "Chaque [Profil:sg] seul, sans [Normalkraft:sg] ni [Biegung:sg] : [Blech:aucun] n’est "
            "comprimée, [Querschnitt:le] est calculée plastiquement. Pour le I et le U, (42) "
            "vérifie si [Steg:le] peut voiler ; si c’est le cas, elle porte selon (13). [Wand:Les]"
            " [Rohr:du] rectangulaire portent chacune selon (13), l’acier plein avec "
            "[Querschnitt:le] entière. Ensemble, [Profil:les] portent la somme ; les surfaces "
            "dessinées librement ne portent rien."),
    (
        "Je Richtung die Querkraft gegen den Widerstand der Profile aus den Kennzahlen. In einem "
        "Querschnitt aus Rundrohren zählt die Resultierende: ein Rundrohr trägt in jeder Richtung "
        "gleich."):
        (
            "Pour chaque direction, [Querkraft:le] face à [Widerstand:le] [Profil:des] tirée des "
            "indicateurs. Dans [Querschnitt:un] en [Rohr:pl] circulaires, c’est la résultante qui "
            "compte : [Rohr:un] circulaire porte de la même façon dans toutes les directions."),
    (
        "Je Seite zusammenfassen geht nur mit Lagen, die ihre Seite kennen – {len_ohne} kennen sie"
        " nicht."):
        (
            "Le regroupement par côté n’est possible qu’avec des nappes qui connaissent leur côté "
            "– {len_ohne} ne le connaissent pas."),
    "Je Wand ΔN_i = |q|·l·cot α, halb in jedem Gurt ({sw.REFERENZ_LAENGSZUG}).":
        (
            "Pour chaque [Wand:sg], ΔN_i = |q|·l·cot α, moitié dans chaque membrure "
            "({sw.REFERENZ_LAENGSZUG})."),
    "Je Wand: Kraft der Feder, ganze Kraft, Widerstand":
        "Pour chaque [Wand:sg] : force du ressort, force totale, [Widerstand:sg]",
    "Je Werkstoff, um die Mitte des Profils": "Par [Werkstoff:sg], autour du centre [Profil:du]",
    (
        "Jede Last allein, ohne Normalkraft, auf die Schubwände verteilt wie im Nachweis. Die "
        "Verteilung ist linear: eine Wand mit dem Widerstand V_Rd, auf die je Einheitslast die "
        "Kraft V₁ fällt, trägt V_Rd/V₁. Massgebend ist die Wand, die zuerst ihren Widerstand "
        "erreicht."):
        (
            "Chaque [Last:sg] seule, sans [Normalkraft:sg], répartie sur [Schubwand:les] comme "
            "dans [Nachweis:le]. La répartition est linéaire : [Wand:un] de [Widerstand:sg] V_Rd, "
            "qui reçoit la force V₁ par [Last:sg] unitaire, porte V_Rd/V₁. Est déterminante "
            "[Wand:le] qui atteint la première sa [Widerstand:sg]."),
    (
        "Jede Schubwand trägt eine Kraft entlang ihrer Achse; ihre Länge ist der Hebelarm des "
        "Fachwerks. Verteilt wird elastisch: der Querschnitt verschiebt sich, und jede Wand wehrt "
        "sich wie eine Feder mit der Steifigkeit b_w·l. Das Moment dieser Querkraftanteile um den "
        "Schwerpunkt ist der Versatz ΔT; den Rest der Torsion tragen die geschlossenen Zellen als "
        "Umlauf-Schubfluss nach Bredt, mehrzellig mit gleicher Verdrillung aller Zellen. Ohne "
        "Zelle trägt die Torsion über dieselben Federn mit Drehung. Die Wandkräfte ergeben so "
        "immer V_y, V_z und um den Schwerpunkt T. Eine gezeichnete Wand ist dort geteilt, wo eine "
        "andere auf ihr endet oder sie kreuzt (Wand 1.1, Wand 1.2 …): jede trägt so überall "
        "denselben Fluss und wird für sich nachgewiesen, mit ihrer ganzen Kraft, nicht je Meter – "
        "bei einer Zelle die Kraft aus der Querkraft und die aus der Torsion zusammen. In der "
        "Zusammenfassung steht die massgebende Wand."):
        (
            "Chaque [Schubwand:sg] porte une force le long de son [Achse:sg] ; sa longueur est "
            "[Hebelarm:le] [Fachwerk:du]. La répartition est élastique : [Querschnitt:le] se "
            "déplace, et chaque [Wand:sg] résiste comme un ressort de [Steifigkeit:sg] b_w·l. "
            "[Moment:Le] de ces parts [Querkraft:du] autour [Schwerpunkt:du] est le décalage ΔT ; "
            "le reste de [Torsion:le] est repris par les cellules fermées sous forme de "
            "[Schubfluss:sg] circulaire selon Bredt, pour plusieurs cellules avec la même "
            "[Torsion:sg] unitaire pour toutes. Sans cellule, [Torsion:le] est reprise par les "
            "mêmes ressorts avec [Verdrehung:un]. Les forces des [Wand:pl] donnent ainsi toujours "
            "V_y, V_z et, autour [Schwerpunkt:du], T. [Wand:Un] dessinée est divisée là où une "
            "autre s’y termine ou la croise ([Wand:Sg] 1.1, [Wand:Sg] 1.2 …) : chacune porte ainsi"
            " partout le même flux et est vérifiée séparément, avec toute sa force, non par mètre "
            "– pour une cellule, la force due [Querkraft:au] et celle due [Torsion:au] ensemble. "
            "Le résumé indique [Wand:le] déterminante."),
    (
        "Jeder gezogene Stab hält gegen seine eigene Grenze, mit seinem Durchmesser und dem f_ctm "
        "des Betons, in dem er liegt; massgebend ist der Stab mit dem kleinsten Erfüllungsgrad."):
        (
            "Chaque [Stab:sg] tendue est comparée à sa propre limite, avec son diamètre et le "
            "f_ctm [Beton:du] dans lequel elle se trouve ; est déterminante [Stab:le] qui a "
            "[Erfüllungsgrad:le] le plus petit."),
    (
        "Jedes Teil rechnet mit der Fliessgrenze seiner Dicke: ein Profil mit der seines dicksten "
        "Blechs, Vollstahl und eine frei gezeichnete Fläche mit der ihrer kleinsten Breite. Über "
        "40 mm gilt die rechte Spalte der Tabelle 1, auch über 100 mm, wo sie endet."):
        (
            "Chaque partie est calculée avec [Fliessgrenze:le] correspondant à son épaisseur : "
            "[Profil:un] avec celle de sa [Blech:sg] la plus épaisse, l’acier plein et une surface"
            " dessinée librement avec celle de leur plus petite largeur. Au-delà de 40 mm, ce sont"
            " les valeurs de droite du tableau 1 qui s’appliquent, même au-delà de 100 mm, où le "
            "tableau s’arrête."),
    (
        "Kammerbeton zählt zum Stahl: er ist mit dem Steg verbunden (5.2.1.2), nicht über die "
        "Dübel in der Fuge (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "[Beton:Le] entre [Flansch:les] compte avec l’acier : il est lié [Steg:au] (5.2.1.2), "
            "non par [Dübel:les] dans le joint (par défaut, non vérifié dans [Norm:le])."),
    (
        "Kein Knicken und kein Kippen: der Stab ist nicht gedrückt, wo er eine Knicklänge hat, und"
        " kein Moment um die starke Achse wirkt über eine Kipplänge."):
        (
            "[Knicken:Aucun] ni [Kippen:aucun] : [Stab:le] n’est pas comprimée là où elle a "
            "[Knicklänge:un], et [Moment:aucun] autour [Achse:du] fort n’agit sur [Kipplänge:un]."),
    "Kein Schnitt mit der Resistenzlinie → Einwirkung ausserhalb.":
        "Aucune intersection avec la courbe d’interaction → [Einwirkung:sg] à l’extérieur.",
    "Kein Stab ist gezogen – es gibt keine Zugspannung zu begrenzen.":
        "[Stab:Aucun] n’est tendue – il n’y a pas de [Spannung:sg] de traction à limiter.",
    "Keine Bewehrung auf der gezogenen Seite → kein Nachweis.":
        "[Bewehrung:Aucun] du côté tendu → [Nachweis:aucun].",
    "Keine Querkraft und keine Torsion → kein Schubfluss.":
        "[Querkraft:Aucun] et [Torsion:aucun] → [Schubfluss:aucun].",
    (
        "Keine geschlossene Zelle: Querkraft und Torsion tragen die Federn gemeinsam, mit "
        "Verschiebung und Drehung."):
        (
            "Aucune cellule fermée : les ressorts reprennent ensemble [Querkraft:le] et "
            "[Torsion:le], avec [Verschiebung:sg] et [Verdrehung:sg]."),
    "Kennzahlen – {analyse.name}": "Indicateurs – {analyse.name}",
    "Kippbeiwert": "Coefficient de [Kippen:sg]",
    "Kippen allein nach (9): M_Ed ≤ M_D,Rd": "[Kippen:Sg] seul selon (9) : M_Ed ≤ M_D,Rd",
    "Kippen nach (9)": "[Kippen:Sg] selon (9)",
    (
        "Kippen um die starke Achse {s}, Kipplänge L_D = {x.fall.L_D:.2f} m. Anhang B rechnet mit "
        "Gabellagern an den Enden des Felds und einer Last in der Stabachse."):
        (
            "[Kippen:Sg] autour [Achse:du] fort {s}, [Kipplänge:sg] L_D = {x.fall.L_D:.2f} m. "
            "L’annexe B suppose des [Auflager:pl] à fourche aux extrémités [Feld:du] et [Last:un] "
            "sur [Achse:le] [Stab:du]."),
    (
        "Kippen weist das Werkzeug beim Holz nur für ein Rechteck nach, mit (41). Ist der Stab "
        "seitlich gehalten, gilt die Kipplänge L_D = 0."):
        (
            "Pour [Holz:le], l’outil ne vérifie [Kippen:le] que pour un rectangle, avec (41). Si "
            "[Stab:le] est maintenue latéralement, [Kipplänge:le] L_D = 0 s’applique."),
    "Kippspannung": "[Spannung:Sg] de [Kippen:sg]",
    "Kippspannung des Rechtecks, Biegung um {a}":
        "[Spannung:Sg] de [Kippen:sg] du rectangle, [Biegung:sg] autour de {a}",
    "Kippwiderstand": "[Widerstand:Sg] [Kippen:au]",
    "Kippwiderstand für konstantes Moment": "[Widerstand:Sg] [Kippen:au] pour [Moment:un] constant",
    (
        "Klasse 3, (54): elastisch, bis die erste Faser fliesst – mit e, wo der Schwerpunkt neben "
        "dem Bezugspunkt liegt"):
        (
            "[Sorte:Sg] 3, (54) : élastique jusqu’à ce que la première fibre se plastifie – avec e"
            " là où [Schwerpunkt:le] ne coïncide pas avec le point de référence"),
    "Klasse 3: (50) mit den elastischen Widerständen (5.2.9).":
        "[Sorte:Sg] 3 : (50) avec les [Widerstand:pl] élastiques (5.2.9).",
    (
        "Klasse 4, (60) als Widerstände: am wirksamen Querschnitt, e vom Schwerpunkt seiner Fläche"
        " bei Druck"):
        (
            "[Sorte:Sg] 4, (60) comme [Widerstand:pl] : sur [Querschnitt:le] efficace, e depuis "
            "[Schwerpunkt:le] de son aire en compression"),
    "Klasse 4, (62) – in (63) steht der Faktor beim Glied um z":
        "[Sorte:Sg] 4, (62) – dans (63), le facteur porte sur le terme autour de z",
    "Klasse 4, ohne Moment, mit dem Versatz des wirksamen Schwerpunkts.":
        "[Sorte:Sg] 4, sans [Moment:sg], avec le décalage [Schwerpunkt:du] efficace.",
    (
        "Klasse 4: (60) am wirksamen Querschnitt – A_eff und die Verschiebung e_N seines "
        "Schwerpunkts bei reinem Druck, W_eff bei reiner Biegung zur Seite, die das Moment zieht. "
        "Bei Zug zählt der ganze Querschnitt."):
        (
            "[Sorte:Sg] 4 : (60) sur [Querschnitt:le] efficace – A_eff et le décalage e_N de son "
            "[Schwerpunkt:sg] en compression pure, W_eff en [Biegung:sg] pure vers le côté que "
            "[Moment:le] tend. En traction, [Querschnitt:le] entière compte."),
    "Kleinerer Knickwiderstand": "[Widerstand:Sg] [Knicken:au] la plus petite",
    "Kleinster Querkraftbewehrungsgehalt": "Taux minimal [Querkraftbewehrung:de]",
    "Kleinster Verdübelungsgrad, Profil doppelsymmetrisch":
        "Degré de [Verdübelung:sg] minimal, [Profil:sg] doublement symétrique",
    "Knickbeiwert": "Coefficient de [Knicken:sg]",
    "Knickbeiwert um {a}": "Coefficient de [Knicken:sg] autour de {a}",
    "Knicken eines Holzstabs unter Druck": "[Knicken:Sg] d’[Stab:un] en [Holz:sg] comprimée",
    "Knicken mit Biegung, je Achse": "[Knicken:Sg] avec [Biegung:sg], par [Achse:sg]",
    "Knicken um {a}": "[Knicken:Sg] autour de {a}",
    "Knicken und Biegung eines Holzstabs": "[Knicken:Sg] et [Biegung:sg] d’[Stab:un] en [Holz:sg]",
    "Knicken und Kippen eines Holzstabs": "[Knicken:Sg] et [Kippen:sg] d’[Stab:un] en [Holz:sg]",
    "Knicken unter zentrischem Druck": "[Knicken:Sg] sous compression centrée",
    "Knicklast um {achse}{ganz}": "[Last:Sg] de [Knicken:sg] autour de {achse}{ganz}",
    "Knicknachweis – {bauteil.name}": "[Nachweis:Sg] [Knicken:au] – {bauteil.name}",
    "Knickwiderstand um {achse}": "[Widerstand:Sg] [Knicken:au] autour de {achse}",
    "Knickwiderstand um {a}": "[Widerstand:Sg] [Knicken:au] autour de {a}",
    (
        "Kopfbolzendübel ⌀{k.d:g} mm, h_D = {k.h:g} mm – mindestens 4 d = {vd_laenge_in_d_k_d:g} "
        "mm: verformungsfähig ({vd.REFERENZ_LAENGE})."):
        (
            "[Dübel:Sg] goujon à tête ⌀{k.d:g} mm, h_D = {k.h:g} mm – au moins 4 d = "
            "{vd_laenge_in_d_k_d:g} mm : ductile ({vd.REFERENZ_LAENGE})."),
    "Kraft einer Wand: ihr Schubfluss über ihre Länge":
        "Force d’[Wand:un] : son [Schubfluss:sg] sur sa longueur",
    "Kraft im abgetrennten Teil bei M, Zug positiv":
        "Force dans la partie séparée en M, traction positive",
    "Kraft im abgetrennten Teil daneben, Zug positiv":
        "Force dans la partie séparée à côté, traction positive",
    "Kraft in Beton und Betonstahl ausserhalb der Profile, bei voller Verdübelung":
        (
            "Force dans [Beton:le] et [Betonstahl:le] hors [Profil:des], avec [Verdübelung:un] "
            "complète"),
    "Kritische Normalkraft": "[Normalkraft:Sg] critique",
    "Kritische Normalkraft für die Bemessung": "[Normalkraft:Sg] critique pour [Bemessung:le]",
    "Kritische Normalkraft um {a}": "[Normalkraft:Sg] critique autour de {a}",
    "Kritische Normalkraft um {a}, mit der Länge der Stütze":
        "[Normalkraft:Sg] critique autour de {a}, avec la longueur [Stütze:du]",
    "Kräfte im Bruchzustand – Beton als Resultierende, Bewehrung je Element":
        "Forces à l’état de [Bruch:sg] – [Beton:sg] comme résultante, [Bewehrung:sg] par élément",
    "Kräfte im plastischen Zustand – je Teil und Zone":
        "Forces à l’état plastique – par partie et par zone",
    "Kräfte im plastischen Zustand – je Teil und Zone, mit f_y je Baustahl":
        "Forces à l’état plastique – par partie et par zone, avec f_y par [Baustahl:sg]",
    "Kräfte im plastischen Zustand – je Teil und Zone, volle Verdübelung":
        "Forces à l’état plastique – par partie et par zone, [Verdübelung:sg] complète",
    "Kräfte im plastischen Zustand, {seite.beschriftung}":
        "Forces à l’état plastique, {seite.beschriftung}",
    "Kräfte in diesem Bruchzustand – Zug positiv, z ab Oberkante":
        "Forces dans cet état de [Bruch:sg] – traction positive, z depuis [Rand:le] supérieur",
    "Kräfte mal Hebelarm um die halbe Höhe": "Forces fois [Hebelarm:sg] autour de la mi-hauteur",
    "Kräfte mit Teilverdübelung – je Teil und Zone":
        "Forces avec [Verdübelung:sg] partielle – par partie et par zone",
    "Kräftegleichgewicht": "[Gleichgewicht:Sg] des forces",
    "Kräftegleichgewicht bei M_Ed = 0": "[Gleichgewicht:Sg] des forces pour M_Ed = 0",
    "Kurve {k.kurve}: {k.grund}": "Courbe {k.kurve} : {k.grund}",
    "Kurze Seite des Rechtecks": "Petit côté du rectangle",
    "Kürzester Abstand zur Resistenzlinie": "Distance la plus courte à la courbe d’interaction",
    "L/d_p ≤ {bd.SCHLANKHEIT:g}: die Durchbiegung muss nicht gerechnet werden (5.4.4.3).":
        (
            "L/d_p ≤ {bd.SCHLANKHEIT:g} : [Durchbiegung:le] n’a pas besoin d’être calculée "
            "(5.4.4.3)."),
    "L_e über {vd.L_E_BIS:g} m: volle Verdübelung verlangt":
        "L_e supérieur à {vd.L_E_BIS:g} m : [Verdübelung:sg] complète exigée",
    "Lage der Ecke, vom Schwerpunkt aus": "Position [Ecke:du], mesurée depuis [Schwerpunkt:le]",
    "Lage der plastischen Nulllinie": "Position [Nulllinie:du] plastique",
    "Lage neben dem Schwerpunkt, y - y_S, {g.name}": "Distance [Schwerpunkt:au], y - y_S, {g.name}",
    "Lage von {g.name}, vom Schwerpunkt aus":
        "Position de {g.name}, mesurée depuis [Schwerpunkt:le]",
    "Lange Seite des Rechtecks": "Grand côté du rectangle",
    "Lineares Zusammenwirken im Stahlquerschnitt":
        "Interaction linéaire dans [Querschnitt:le] en acier",
    "Lotrechte Kraft der Glieder, und welche Kraft im Glied zählt":
        "Force verticale [Spannglied:des], et quelle force compte dans [Spannglied:le]",
    "Lotrechte Kraft der geneigten Spannglieder": "Force verticale [Spannglied:des] inclinés",
    "Länge der Linie": "Longueur de la ligne",
    "Länge eines Stegs": "Longueur d’[Steg:un]",
    "Längsschub – m-k-Methode": "[Längsschub:Sg] – [Verfahren:sg] m-k",
    "Längsschubwiderstand zwischen Blech und Beton":
        "[Widerstand:Sg] [Längsschub:au] entre [Blech:le] et [Beton:le]",
    "Längszugkraft aus dem Druckfeld der Wände, je Wand in ihrer Mitte":
        (
            "[Zugkraft:Sg] longitudinale due au champ de compression [Wand:des], par [Wand:sg] en "
            "son milieu"),
    (
        "Massgebend ist der dickste Stab der Tragrichtung. Welche Lage die grösste Zugspannung "
        "trägt, wechselt mit dem Lastfall – bei einem Feldmoment die untere, bei einem Stützmoment"
        " die obere –, und der dickste Stab gibt die kleinste zulässige Spannung. Das liegt für "
        "beide auf der sicheren Seite."):
        (
            "[Stab:Le] la plus grosse de la direction porteuse est déterminante. La nappe qui "
            "reprend la plus grande [Spannung:sg] de traction change avec [Lastfall:le] – "
            "l’inférieure pour [Moment:un] en [Feld:sg], la supérieure pour [Moment:un] sur "
            "[Auflager:sg] –, et [Stab:le] la plus grosse donne la plus petite [Spannung:sg] "
            "admissible. C’est du côté de la sécurité pour les deux."),
    "Massgebend: {grenzen} auf der Grenzdehnung.": "Déterminant : {grenzen} à [Dehnung:le] limite.",
    "Massgebend: {w.name}.": "Déterminant : {w.name}.",
    "Massgebend: {zustand_staebe_erg_stelle}.": "Déterminant : {zustand_staebe_erg_stelle}.",
    (
        "Massiges Bauteil: es wirkt nur der Beton bis 250 mm vom Rand mit, und k_t gilt für "
        "höchstens 500 mm (SIA 262:2025, 4.4.2.3.7). Unter zentrischem Zug sind alle Ränder "
        "gezogen, auch die einer Aussparung; wo zwei Betone aneinandergrenzen, ist kein Rand."):
        (
            "[Bauteil:Un] massif : seul [Beton:le] jusqu’à 250 mm [Rand:du] participe, et k_t "
            "s’applique à 500 mm au plus (SIA 262:2025, 4.4.2.3.7). Sous une traction centrée, "
            "tous [Rand:les] sont tendus, y compris ceux d’[Aussparung:un] ; là où deux [Beton:pl]"
            " se touchent, il n’y a pas de [Rand:sg]."),
    (
        "Mehrere Betone: (30) mit {self_verbund_gruppen_g}, der am wenigsten trägt (nach Vorgabe, "
        "nicht nachgeschlagen)."):
        (
            "Plusieurs [Beton:pl] : (30) avec {self_verbund_gruppen_g}, celui qui porte le moins "
            "(par défaut, non vérifié dans [Norm:le])."),
    (
        "Mit Bügeln trägt das Fachwerk; gesucht wird ganzgradig zwischen α_min und α_max die "
        "Neigung mit dem grössten Widerstand. Ohne Normalkraft bleiben die Grenzen, wie sie "
        "eingegeben sind."):
        (
            "Avec [Bügel:des], [Fachwerk:le] reprend [Querkraft:le] ; on cherche en degrés "
            "entiers, entre α_min et α_max, l’inclinaison donnant [Widerstand:le] la plus grande. "
            "Sans [Normalkraft:sg], les limites restent telles qu’elles ont été saisies."),
    "Mit charakteristischen Werten, ohne γ: {namen} – so wählt es die Tragsicherheit.":
        (
            "Avec [charakteristischer Wert:des], sans γ : {namen} – selon le choix fait pour "
            "[Tragsicherheit:le]."),
    "Mit charakteristischen Werten, ohne γ_M1: {namen} – so wählt es die Tragsicherheit.":
        (
            "Avec [charakteristischer Wert:des], sans γ_M1 : {namen} – selon le choix fait pour "
            "[Tragsicherheit:le]."),
    (
        "Mit dem Spannungsblock trägt der Beton unter (1 − 0.85)·ε_c2d nichts. Unter Gebrauchslast"
        " liegt die Druckresultierende damit am Rand, und der Hebelarm wird beinahe d – die "
        "Stahlspannung kleiner, als der Querschnitt sie hat. Der Block ist ein Modell für den "
        "Bruch."):
        (
            "Avec [Spannungsblock:le], [Beton:le] ne reprend rien en dessous de (1 − 0.85)·ε_c2d. "
            "Sous [Last:les] de service, la résultante de compression se trouve donc [Rand:au], et"
            " [Hebelarm:le] devient presque d – [Spannung:le] dans l’acier plus petite que celle "
            "qu’a réellement [Querschnitt:le]. Le bloc représente l’état de [Bruch:sg]."),
    (
        "Mit der Handrechnung rechnet der Querschnitt wie die Resistenzlinie aus Handrechnung: der"
        " Beton als Spannungsblock, die gedrückte Bewehrung weggelassen, die Bewehrung jeder Seite"
        " zu einer Lage in ihrem Schwerpunkt zusammengefasst, und der Beton auch dort gezählt, wo "
        "der Stahl liegt."):
        (
            "Avec [Handrechnung:le], [Querschnitt:le] est calculée comme la courbe d’interaction "
            "issue [Handrechnung:du] : [Beton:le] en [Spannungsblock:sg], [Bewehrung:le] comprimée"
            " omise, [Bewehrung:le] de chaque côté réunie en une nappe à son [Schwerpunkt:sg], et "
            "[Beton:le] compté aussi là où se trouve l’acier."),
    "Mit mehreren Stählen fliesst zuerst die Faser mit dem kleinsten f_y/z: {werte} N/mm³.":
        (
            "Avec plusieurs aciers, la fibre ayant le plus petit f_y/z plastifie en premier : "
            "{werte} N/mm³."),
    "Mitwirkende Breite, b zwischen den theoretischen Scheibenschnittlinien":
        "Largeur efficace, b entre les lignes d’intersection théoriques [Blech:des]",
    "Mitwirkende Breiten bei Biegung, {seite.beschriftung}":
        "Largeurs efficaces en [Biegung:sg], {seite.beschriftung}",
    "Mitwirkende Breiten bei Druck": "Largeurs efficaces en compression",
    "Mitwirkende Breiten in Klasse 4": "Largeurs efficaces en [Sorte:sg] 4",
    "Moment aus der Vorspannung um {achse}": "[Moment:Sg] dû à [Vorspannung:le] autour de {achse}",
    "Moment bei grösster Zugkraft": "[Moment:Sg] pour [Zugkraft:le] maximale",
    "Moment der lotrechten Kraft der Glieder um den Schwerpunkt":
        "[Moment:Sg] de la force verticale [Spannglied:des] autour [Schwerpunkt:du]",
    "Moment in diesem Punkt": "[Moment:Sg] en ce point",
    "Moment nach Theorie 2. Ordnung um {a}": "[Moment:Sg] du second ordre autour de {a}",
    "Moment, bei dem der erste gezogene Stab σ_s,adm erreicht":
        "[Moment:Sg] pour lequel la première [Stab:sg] tendue atteint σ_s,adm",
    "Momentengleichgewicht um die halbe Höhe":
        "[Gleichgewicht:Sg] des [Moment:pl] autour de la mi-hauteur",
    "Momentenwiderstand bei reiner Biegung": "[Moment:Sg] résistant en [Biegung:sg] pure",
    "N_Ed jenseits der reinen Normalkraft-Tragfähigkeit.":
        "N_Ed au-delà de la capacité portante sous [Normalkraft:sg] pur.",
    (
        "N_Ed zählt mit Vorzeichen, Zug positiv: Druck hebt das Dekompressionsmoment und "
        "entlastet, Zug macht es negativ und vergrössert die Dehnung. Da der Widerstand über m_Ed "
        "und N_Ed von der Einwirkung abhängt, wird er für jede Kombination einzeln bestimmt."):
        (
            "N_Ed compte avec son signe, traction positive : la compression augmente [Moment:le] "
            "de décompression et soulage, la traction le rend négatif et augmente [Dehnung:le]. "
            "Comme [Widerstand:le] dépend de [Einwirkung:le] par m_Ed et N_Ed, elle est déterminée"
            " séparément pour chaque combinaison."),
    "N_Ed übersteigt N_pl,Rd, der Querschnitt trägt nichts mehr":
        "N_Ed dépasse N_pl,Rd, [Querschnitt:le] ne reprend plus rien",
    "N_Ed ≥ 0, kein Druck → kein Knicknachweis.":
        "N_Ed ≥ 0, pas de compression → pas de [Nachweis:sg] [Knicken:au].",
    (
        "Nachgewiesen wird am verformten System. Die Ausmitte zweiter Ordnung hängt von der "
        "Krümmung ab, die Krümmung vom Moment und das Moment wieder von der Ausmitte – also wird "
        "die Folge so lange durchlaufen, bis sie einläuft. Läuft sie nicht ein, gibt es keine "
        "Gleichgewichtslage: das System knickt."):
        (
            "[Nachweis:Le] se fait sur le système déformé. [Ausmitte:Le] du second ordre dépend de"
            " [Krümmung:le], [Krümmung:le] [Moment:du] et [Moment:le] à son tour de [Ausmitte:le] "
            "– on parcourt donc la suite jusqu’à ce qu’elle converge. Si elle ne converge pas, il "
            "n’y a pas de position d’[Gleichgewicht:sg] : le système flambe."),
    (
        "Nachgewiesen wird deshalb nicht der Weg, sondern das Ergebnis: dass die gefundene Ebene "
        "genau die angegebenen Schnittgrössen erzeugt. Diese Probe steht bei jedem Fall."):
        (
            "On vérifie donc non pas le chemin, mais [Ergebnis:le] : que le plan trouvé produit "
            "exactement [Schnittgrösse:les] donnés. Ce contrôle figure pour chaque cas."),
    "Nachweis – {fall.name}": "[Nachweis:Sg] – {fall.name}",
    "Nachweis – {k.name}": "[Nachweis:Sg] – {k.name}",
    (
        "Neben M gibt es keine Gleichgewichtslage mehr: der Querschnitt nimmt N und M gerade noch "
        "auf."):
        (
            "Juste au-delà de M, il n’y a plus de position d’[Gleichgewicht:sg] : [Querschnitt:le]"
            " reprend tout juste N et M."),
    "Negatives Moment ({seite})": "[Moment:Sg] négatif ({seite})",
    "Nenner der Ersatzimperfektion": "Dénominateur de [Ersatzimperfektion:le]",
    (
        "Nicht gerechnet: das Durchstanzen unter Einzellasten (27), die Endverankerung (5.4.3.6), "
        "der Bauzustand (5.4.4.4), die Mindestbewehrung über den Stützen (5.4.4.6) und die "
        "Schwingungen (5.4.4.7)."):
        (
            "Non calculés : [Durchstanzen:le] sous [Einzellast:des] (27), [Verankerung:le] "
            "d’extrémité (5.4.3.6), la phase de construction (5.4.4.4), [Mindestbewehrung:le] sur "
            "[Auflager:les] (5.4.4.6) et les vibrations (5.4.4.7)."),
    "Nominelle Dehnung der Zugbewehrung": "[Dehnung:Sg] nominale [Zugbewehrung:du]",
    "Normalkraft aus der Vorspannung": "[Normalkraft:Sg] dû à [Vorspannung:le]",
    "Normalkraft aus der Vorspannung, Druck negativ":
        "[Normalkraft:Sg] dû à [Vorspannung:le], compression négative",
    "Normalkraft in diesem Punkt": "[Normalkraft:Sg] en ce point",
    "Normalkraftwiderstand des Profils": "[Normalkraftwiderstand:Sg] [Profil:du]",
    "Normalkraftwiderstand eines Stahlquerschnitts":
        "[Normalkraftwiderstand:Sg] d’[Querschnitt:un] en acier",
    "Normalspannung": "[Spannung:Sg] normale",
    (
        "Normalzug: die Druckdiagonalen steilen sich auf, α mindestens {ALPHA_ZUG}° (SIA 262:2025,"
        " 4.3.3.3.3)."):
        (
            "Traction axiale : [Druckdiagonale:les] se redressent, α au moins {ALPHA_ZUG}° (SIA "
            "262:2025, 4.3.3.3.3)."),
    "Nulllinie auf halber Höhe": "[Nulllinie:Sg] à mi-hauteur",
    "Nulllinie des gerissenen Querschnitts": "[Nulllinie:Sg] de [Querschnitt:le] fissurée",
    "Nulllinie: {richtung}; gezogen ist, wo n_y y + n_z z > {linien[0][1].v:.1f} mm.":
        "[Nulllinie:Sg] : {richtung} ; tendu là où n_y y + n_z z > {linien[0][1].v:.1f} mm.",
    "Nulllinien, beide mit {richtung}: {linien}.":
        "[Nulllinie:Pl], tous deux avec {richtung} : {linien}.",
    "Nächster Punkt P der Resistenzlinie": "Point P le plus proche de la courbe d’interaction",
    "Ohne Betonstahl → kein Nachweis.": "Sans [Betonstahl:sg] → pas de [Nachweis:sg].",
    "Ohne Bewehrung lässt sich nichts von Hand rechnen.":
        "Sans [Bewehrung:sg], rien ne peut être calculé à la main.",
    "Ohne Bewehrung – {self.richtung.beschriftung}":
        "Sans [Bewehrung:sg] – {self.richtung.beschriftung}",
    "Ohne Lastfall gibt es nichts zu begrenzen.": "Sans [Lastfall:sg], il n’y a rien à limiter.",
    (
        "Ohne Moment gibt es keinen Bruchzustand im Schnitt: nachgewiesen wird die Normalkraft "
        "gegen die gleichmässige Dehnung."):
        (
            "Sans [Moment:sg], il n’y a pas d’état de [Bruch:sg] dans [Querschnitt:le] : on "
            "vérifie [Normalkraft:le] pour [Dehnung:un] uniforme."),
    (
        "Ohne Moment prüft das Werkzeug die Dübel nicht: (29) gilt dem Längsschub aus Biegung bis "
        "zum Momentennullpunkt (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "Sans [Moment:sg], l’outil ne vérifie pas [Dübel:les] : (29) porte sur [Längsschub:le]"
            " dû à [Biegung:le] jusqu’au point de [Moment:sg] nul (par défaut, non vérifié dans "
            "[Norm:le])."),
    "Ohne Querkraft ändert sich das Moment längs des Bauteils nicht: v = 0 in jedem Schnitt.":
        (
            "Sans [Querkraft:sg], [Moment:le] ne varie pas le long [Bauteil:du] : v = 0 dans "
            "chaque [Querschnitt:sg]."),
    "Ohne ausgefallene Nachweise gibt es nichts zu melden.":
        "Sans [Nachweis:pl] non effectuées, il n’y a rien à signaler.",
    "Ohne den Anteil nach Saint-Venant: der Querschnitt erfüllt Klasse 3 nicht":
        "Sans la part de Saint-Venant : [Querschnitt:le] ne satisfait pas [Sorte:le] 3",
    "Plastische Nulllinie bei N = 0: so viel Kraft gezogen wie gedrückt":
        "[Nulllinie:Sg] plastique pour N = 0 : autant de force tendue que comprimée",
    "Plastischer Biegewiderstand": "[Biegewiderstand:Sg] plastique",
    "Plastischer Biegewiderstand bei N_Ed": "[Biegewiderstand:Sg] plastique pour N_Ed",
    "Plastischer Biegewiderstand eines Stahlquerschnitts":
        "[Biegewiderstand:Sg] plastique d’[Querschnitt:un] en acier",
    "Plastischer Biegewiderstand mit β": "[Biegewiderstand:Sg] plastique avec β",
    "Plastischer Biegewiderstand um {a}, {seite.beschriftung}: {_nulllinie_b_lage}":
        (
            "[Biegewiderstand:Sg] plastique autour de {a}, {seite.beschriftung} : "
            "{_nulllinie_b_lage}"),
    "Plastischer Momentenwiderstand, mit β gemindert":
        "[Moment:Sg] résistant plastique, réduit par β",
    "Plastischer Momentenwiderstand, ohne β": "[Moment:Sg] résistant plastique, sans β",
    "Plastischer Momentenwiderstand, {seite.beschriftung}":
        "[Moment:Sg] résistant plastique, {seite.beschriftung}",
    "Plastischer Normalkraftwiderstand": "[Normalkraftwiderstand:Sg] plastique",
    "Plastischer Normalkraftwiderstand eines gefüllten Rohrs":
        "[Normalkraftwiderstand:Sg] plastique d’[Rohr:un] rempli",
    "Plastischer Normalkraftwiderstand im Verbund":
        "[Normalkraftwiderstand:Sg] plastique de [Querschnitt:le] mixte",
    "Plastischer Normalkraftwiderstand mit γ = 1":
        "[Normalkraftwiderstand:Sg] plastique avec γ = 1",
    "Plastischer Normalkraftwiderstand, Teil für Teil":
        "[Normalkraftwiderstand:Sg] plastique, partie par partie",
    "Plastischer Normalkraftwiderstand, Teil für Teil – der Beton im gefüllten Rohr mit 1.0":
        (
            "[Normalkraftwiderstand:Sg] plastique, partie par partie – [Beton:le] dans [Rohr:le] "
            "rempli avec 1.0"),
    "Plastischer Normalkraftwiderstand: Σ f_d A": "[Normalkraftwiderstand:Sg] plastique : Σ f_d A",
    "Plastischer Widerstand in Klasse {klasse}": "[Widerstand:Sg] plastique en [Sorte:sg] {klasse}",
    "Plastisches Widerstandsmoment": "[Widerstandsmoment:Sg] plastique",
    "Positives Moment ({seite})": "[Moment:Sg] positif ({seite})",
    "Probe: Moment um y": "Contrôle : [Moment:sg] autour de y",
    "Probe: Moment um {achse}": "Contrôle : [Moment:sg] autour de {achse}",
    "Probe: Normalkraft": "Contrôle : [Normalkraft:sg]",
    "Probe: die Ebene erzeugt die Einwirkung": "Contrôle : le plan produit [Einwirkung:le]",
    "Probe: die Ebene trägt genau die Einwirkung":
        "Contrôle : le plan reprend exactement [Einwirkung:le]",
    "Probe: die gefundene Ebene erzeugt die Schnittgrössen":
        "Contrôle : le plan trouvé produit [Schnittgrösse:les]",
    "Quasi-ständiger Lastfall": "[Lastfall:Sg] quasi permanent",
    "Querbewehrung y {anteil:.1f} % der Hauptbewehrung x":
        "[Bewehrung:Sg] transversale y {anteil:.1f} % de [Bewehrung:le] principale x",
    "Querkraft der Wände": "[Querkraft:Sg] [Wand:des]",
    "Querkraft der Wände neben geneigten Spanngliedern":
        "[Querkraft:Sg] [Wand:des] en plus [Spannglied:des] inclinés",
    "Querkraft des Falls": "[Querkraft:Sg] du cas",
    "Querkraft tragen nur Profile – der Querschnitt hat keines.":
        "Seuls des [Profil:pl] reprennent [Querkraft:le] – [Querschnitt:le] n’en a aucun.",
    "Querkraft tragen nur Profile – ohne Profil steht kein Querkraftwiderstand da.":
        (
            "Seuls des [Profil:pl] reprennent [Querkraft:le] – sans [Profil:sg], "
            "[Querkraftwiderstand:aucun] n’est indiquée."),
    "Querkraft tragen nur die Profile.": "Seuls [Profil:les] reprennent [Querkraft:le].",
    "Querkraft und Längsschub": "[Querkraft:Sg] et [Längsschub:sg]",
    "Querkraft und Längsschub – {analyse.name}":
        "[Querkraft:Sg] et [Längsschub:sg] – {analyse.name}",
    "Querkraft und Torsion der Schubwände": "[Querkraft:Sg] et [Torsion:sg] [Schubwand:des]",
    "Querkraft über die Federn der Wände": "[Querkraft:Sg] via les ressorts [Wand:des]",
    "Querkraft über die ganze Breite der Decke, als Betrag":
        "[Querkraft:Sg] sur toute la largeur [Decke:du], en valeur absolue",
    "Querkraftbewehrungsgehalt": "Taux d’[Querkraftbewehrung:sg]",
    "Querkraftnachweis {richtung.beschriftung} – {querschnitt.name}":
        "[Nachweis:Sg] [Querkraft:au] {richtung.beschriftung} – {querschnitt.name}",
    "Querkraftnachweis – {fall.name}": "[Nachweis:Sg] [Querkraft:au] – {fall.name}",
    "Querkraftwiderstand mit Bügeln bei N_Ed = 0":
        "[Querkraftwiderstand:Sg] avec [Bügel:pl] pour N_Ed = 0",
    "Querkraftwiderstand mit Bügeln, das Kleinere beider Seiten":
        "[Querkraftwiderstand:Sg] avec [Bügel:pl], la plus faible des deux côtés",
    "Querkraftwiderstand mit Querkraftbewehrung":
        "[Querkraftwiderstand:Sg] avec [Querkraftbewehrung:sg]",
    (
        "Querkraftwiderstand mit Querkraftbewehrung, Fachwerkmodell mit veränderlicher Neigung der"
        " Druckdiagonalen. Massgebend ist das Kleinere aus dem Widerstand der Bügel und dem der "
        "Druckdiagonalen; der Betonanteil ohne Bügel geht nicht zusätzlich ein."):
        (
            "[Querkraftwiderstand:Sg] avec [Querkraftbewehrung:sg], [Fachwerkmodell:sg] avec "
            "inclinaison variable [Druckdiagonale:des]. La plus petite valeur entre "
            "[Widerstand:le] [Bügel:des] et celle [Druckdiagonale:des] est déterminante ; la "
            "contribution [Beton:du] sans [Bügel:pl] ne s’y ajoute pas."),
    "Querkraftwiderstand ohne Querkraftbewehrung":
        "[Querkraftwiderstand:Sg] sans [Querkraftbewehrung:sg]",
    (
        "Querkraftwiderstand ohne Querkraftbewehrung. Massgebend sind die statische Höhe der "
        "gezogenen Bewehrung, die Grösstkorngrösse und die nominelle Dehnung der Zugbewehrung."):
        (
            "[Querkraftwiderstand:Sg] sans [Querkraftbewehrung:sg]. Sont déterminants [statische "
            "Höhe:le] de [Bewehrung:le] tendue, [Grösstkorn:le] et [Dehnung:le] nominale "
            "[Zugbewehrung:du]."),
    "Querkraftwiderstand über die Breite b: (26) mal b":
        "[Querkraftwiderstand:Sg] sur la largeur b : (26) fois b",
    "Querschnitt am verformten System": "[Querschnitt:Sg] sur le système déformé",
    "Querschnittsparameter": "Paramètre de [Querschnitt:sg]",
    "Querschnittsparameter, von {vs.DELTA_AB:g} bis {vs.DELTA_BIS:g}":
        "Paramètre de [Querschnitt:sg], de {vs.DELTA_AB:g} à {vs.DELTA_BIS:g}",
    "Rechenwahl – Kennzahlen": "Options de [Berechnung:sg] – indicateurs",
    "Rechenwahl – Verformung (e_2d)": "Options de [Berechnung:sg] – [Verformung:sg] (e_2d)",
    "Rechenwahl – Widerstand (N_Rd)": "Options de [Berechnung:sg] – [Widerstand:sg] (N_Rd)",
    "Rechenwahl – {titel}": "Options de [Berechnung:sg] – {titel}",
    "Reduzierte Kipplänge": "[Kipplänge:Sg] réduite",
    "Reiner Druck, gleichmässig gedehnt": "Compression pure, [Dehnung:sg] uniforme",
    "Reiner Zug, gleichmässig gedehnt": "Traction pure, [Dehnung:sg] uniforme",
    "Relative Schlankheit beim Kippen": "[Schlankheit:Sg] relatif pour [Kippen:le]",
    "Relative Schlankheit beim Knicken": "[Schlankheit:Sg] relatif pour [Knicken:le]",
    "Relative Schlankheit um {a}": "[Schlankheit:Sg] relatif autour de {a}",
    "Resistenzlinie aus Dehnungsebenen": "Courbe d’interaction à partir de plans de [Dehnung:pl]",
    "Resistenzlinie aus Handrechnung": "Courbe d’interaction par [Handrechnung:sg]",
    "Resultierende Querkraft im Rundrohr": "[Querkraft:Sg] résultant dans [Rohr:le] circulaire",
    "Rippenbreite": "Largeur [Rippe:de]",
    "Rippenbreite einer Blechverbunddecke": "Largeur [Rippe:de] d’[Blechverbunddecke:un]",
    "Rippenbreite, hinterschnitten: oben, wo die Rippe am schmalsten ist":
        "Largeur [Rippe:de], en queue d’aronde : en haut, là où [Rippe:le] est la plus étroite",
    "Rippenbreite, offen: auf halber Höhe der Rippe":
        "Largeur [Rippe:de], ouverte : à mi-hauteur [Rippe:du]",
    "Rissaktive Dicke: die kleinere Abmessung":
        "Épaisseur active pour la fissuration : la plus petite dimension",
    "Rissaktive Dicke: die kleinere Abmessung, höchstens 500 mm":
        "Épaisseur active pour la fissuration : la plus petite dimension, au plus 500 mm",
    "Rissaktive Plattendicke": "Épaisseur [Platte:de] active pour la fissuration",
    "Risskraft der gezogenen Querschnittshälfte":
        "Force de fissuration de la moitié tendue [Querschnitt:du]",
    "Risskraft des ganzen Querschnitts": "Force de fissuration de [Querschnitt:le] entière",
    "Rissmoment des ungerissenen Querschnitts": "[Rissmoment:Sg] de [Querschnitt:le] non fissurée",
    "Rissmoment des ungerissenen, vorgespannten Querschnitts":
        "[Rissmoment:Sg] de [Querschnitt:le] non fissurée et soumise à [Vorspannung:le]",
    "Saint-Venant-Anteil der ideellen Kippspannung":
        "Part de Saint-Venant de [Spannung:le] critique de [Kippen:sg]",
    "Saint-Venant-Anteil, mit K = I_T": "Part de Saint-Venant, avec K = I_T",
    "Schaftdurchmesser des Kopfbolzendübels": "Diamètre de la tige du goujon à tête",
    "Schiefe Biegung": "[Biegung:Sg] déviée",
    "Schlankheit beim Kippen": "[Schlankheit:Sg] pour [Kippen:le]",
    "Schlankheit beim Kippen, W nach der Klasse":
        "[Schlankheit:Sg] pour [Kippen:le], W selon [Sorte:le]",
    "Schlankheit beim Kippen, mit Σ f_y W": "[Schlankheit:Sg] pour [Kippen:le], avec Σ f_y W",
    "Schlankheit beim Knicken": "[Schlankheit:Sg] pour [Knicken:le]",
    "Schlankheit um {achse}": "[Schlankheit:Sg] autour de {achse}",
    "Schlankheit um {achse}, mit Σ f_y A": "[Schlankheit:Sg] autour de {achse}, avec Σ f_y A",
    "Schlankheit um {a}": "[Schlankheit:Sg] autour de {a}",
    "Schnittgrössen aus der Spannungsverteilung":
        "[Schnittgrösse:Pl] à partir de la répartition [Spannung:des]",
    "Schon die Normalkraft allein trägt nicht": "[Normalkraft:Le] seul n’est déjà pas repris",
    "Schon die Normalkraft allein trägt nicht: so weit müsste sie kleiner sein.":
        (
            "[Normalkraft:Le] seul n’est déjà pas repris : il devrait être plus petit de cette "
            "valeur."),
    "Schubbeulen des Blechs, ohne Quersteifen":
        "[Beulen:Sg] par [Schub:sg] [Blech:du], sans raidisseurs transversaux",
    "Schubfestigkeit, mit η": "[Scherfestigkeit:Sg], avec η",
    "Schubfluss aus der Kraft im abgetrennten Teil":
        "[Schubfluss:Sg] à partir de la force dans la partie séparée",
    "Schubfluss – die Kraft im abgetrennten Teil bei M und daneben":
        "[Schubfluss:Sg] – la force dans la partie séparée pour M et juste à côté",
    "Schubfluss – {analyse.name}": "[Schubfluss:Sg] – {analyse.name}",
    "Schubfläche für V_{r}: der Schnitt bei {r} = {schnitt.lage:.1f} mm":
        "Aire de [Schub:sg] pour V_{r} : [Schnitt:le] à {r} = {schnitt.lage:.1f} mm",
    "Schublänge einer Blechverbunddecke": "[Spannweite:Sg] de [Schub:sg] d’[Blechverbunddecke:un]",
    "Schublänge – der Abstand a der Einzellasten vom nächsten Auflager":
        (
            "[Spannweite:Sg] de [Schub:sg] – la distance a [Einzellast:des] à [Auflager:le] le "
            "plus proche"),
    "Schublänge, gleichmässig verteilt – {ls.feld.beschriftung}":
        "[Spannweite:Sg] de [Schub:sg], répartition uniforme – {ls.feld.beschriftung}",
    "Schubspannung aus Torsion, in der Mitte der langen Seite":
        "[Schubspannung:Sg] due à [Torsion:le], au milieu du grand côté",
    (
        "Schubspannung nach Jourawski – auf dem Schnitt quer zur Querkraft, auf dem S/b am "
        "grössten ist; S ist das statische Moment jenseits davon, b seine Breite"):
        (
            "[Schubspannung:Sg] selon Jourawski – sur [Schnitt:le] perpendiculaire [Querkraft:au] "
            "où S/b est maximal ; S est [Moment:le] statique au-delà, b sa largeur"),
    "Schubwiderstand, Betonstauchung": "[Widerstand:Sg] [Schub:au], écrasement [Beton:du]",
    "Schubwiderstand, Versagen des Dübels": "[Widerstand:Sg] [Schub:au], [Bruch:sg] [Dübel:du]",
    "Schubwände und ihre Steifigkeit": "[Schubwand:Pl] et leur [Steifigkeit:sg]",
    "Schwerpunkt der zusammengefassten Lage – {lage.text}":
        "[Schwerpunkt:Sg] de la nappe regroupée – {lage.text}",
    "Schwerpunkt des Blechs über seiner Unterkante":
        "[Schwerpunkt:Sg] [Blech:du] au-dessus de son [Kante:sg] inférieure",
    "So weit darf τ_d wachsen, mit der Torsion zusammen":
        "Jusqu’où τ_d peut croître, avec [Torsion:le]",
    "Spannung aus der Vorspannung an der Ecke": "[Spannung:Sg] due à [Vorspannung:le] à [Ecke:le]",
    "Spannung im ungerissenen Querschnitt": "[Spannung:Sg] dans [Querschnitt:le] non fissurée",
    "Spannung im ungerissenen Querschnitt, Nulllinie waagrecht":
        "[Spannung:Sg] dans [Querschnitt:le] non fissurée, [Nulllinie:sg] horizontal",
    "Sprödes Versagen je Richtung": "[Bruch:Sg] fragile par direction",
    "Stahl fliesst (σ_s = {erg_sigma_s:.0f} N/mm²) → Vergleich über die Dehnung.":
        "L’acier plastifie (σ_s = {erg_sigma_s:.0f} N/mm²) → comparaison par [Dehnung:le].",
    "Stahlfläche der Linie": "Aire d’acier de la ligne",
    "Stahlspannung, höchstens die Fliessgrenze":
        "[Spannung:Sg] dans l’acier, au plus [Fliessgrenze:le]",
    "Statische Höhe der Decke": "[statische Höhe:Sg] [Decke:du]",
    "Statische Höhe – bis zum Schwerpunkt des Blechs":
        "[statische Höhe:Sg] – jusqu’[Schwerpunkt:au] [Blech:du]",
    "Statisches Moment jenseits des Schnitts": "[Moment:Sg] statique au-delà de [Schnitt:le]",
    "Steifigkeit des Betons": "[Steifigkeit:Sg] [Beton:du]",
    "Stossartige Einwirkung: η_t = 1.4 hebt die Bemessungswerte":
        "[Einwirkung:Sg] de choc : η_t = 1.4 augmente [Bemessungswert:les]",
    "Stützpunkte der Interpolation": "Points d’interpolation",
    "Teile aus Baustahl": "Parties en [Baustahl:sg]",
    "Teilung aus der Stabzahl – {q.bezeichnung}":
        "[Teilung:Sg] à partir du nombre de [Stab:pl] – {q.bezeichnung}",
    "Teilung in y aus der Stabzahl": "[Teilung:Sg] en y à partir du nombre de [Stab:pl]",
    "Teilverdübelung": "[Verdübelung:Sg] partielle",
    "Torsion aus der lotrechten Kraft der Spannglieder":
        "[Torsion:Sg] due à la force verticale [Spannglied:des]",
    "Torsion der Wände": "[Torsion:Sg] [Wand:des]",
    "Torsion der Wände neben geneigten Spanngliedern":
        "[Torsion:Sg] [Wand:des] à côté [Spannglied:des] inclinés",
    "Torsion in den Zellen (Bredt, mehrzellig)":
        "[Torsion:Sg] dans les cellules (Bredt, multicellulaire)",
    "Torsionsbeiwert des Rechtecks": "Coefficient de [Torsion:sg] du rectangle",
    (
        "Torsionsbeiwert nach Saint-Venant: die grösste Schubspannung liegt in der Mitte der "
        "langen Seite"):
        (
            "Coefficient de [Torsion:sg] selon Saint-Venant : [Schubspannung:le] maximale se "
            "trouve au milieu du grand côté"),
    "Torsionswiderstandsmoment: τ_tor = T/W_T":
        "[Widerstandsmoment:Sg] en [Torsion:sg] : τ_tor = T/W_T",
    "Trägheitsmoment des Druckgurts, quer zum Flansch":
        "[Trägheitsmoment:Sg] [Flansch:du] comprimée, transversalement [Flansch:au]",
    "Trägheitsradius": "Rayon de giration",
    "Trägheitsradius des Druckgurts": "Rayon de giration [Flansch:du] comprimée",
    "Trägheitsradius um {a}": "Rayon de giration autour de {a}",
    "Um {achse}: gehalten, L_K,{achse} = 0 – kein Knicken um {achse}.":
        "Autour de {achse} : maintenu, L_K,{achse} = 0 – [Knicken:aucun] autour de {achse}.",
    "Um {a} trägt schon die Druckkraft allein nicht: so weit müsste sie kleiner sein.":
        (
            "Autour de {a}, [Druckkraft:le] seule n’est déjà pas reprise : voici de combien elle "
            "devrait être réduite."),
    "Umlauf-Schubfluss der Zellen (Bredt)": "[Schubfluss:Sg] de circulation des cellules (Bredt)",
    "Ungewollte Ausmitte": "[Ausmitte:Sg] non intentionnelle",
    "Ungewollte Ausmitte – allgemein": "[Ausmitte:Sg] non intentionnelle – cas général",
    (
        "Unter Zug reisst ein zu schwach bewehrter Querschnitt und versagt im selben Augenblick: "
        "die Kraft, die der Beton beim Reissen abgibt, kann die Bewehrung nicht übernehmen. "
        "Nachgewiesen wird darum, dass ihr Widerstand die Risskraft übertrifft – mit f_yd, nicht "
        "mit der zulässigen Spannung der Zwängung. Die Begrenzung massiger Bauteile auf 500 mm "
        "gilt der Rissbreite (SIA 262:2025, 4.4.2.3.7), nicht dem Widerstand: hier reisst der "
        "ganze Querschnitt."):
        (
            "En traction, [Querschnitt:un] trop faiblement armée cède à l’instant même de la "
            "fissuration : [Bewehrung:le] ne peut pas reprendre la force que [Beton:le] libère en "
            "se fissurant. On vérifie donc que [Widerstand:le] [Bewehrung:du] dépasse l’effort de "
            "fissuration – avec f_yd, et non avec [Spannung:le] admissible [Zwängung:du]. La "
            "limitation à 500 mm pour [Bauteil:les] massifs concerne [Rissbreite:le] (SIA "
            "262:2025, 4.4.2.3.7), et non [Widerstand:le] : ici, toute [Querschnitt:le] est "
            "fissurée."),
    (
        "Unter häufiger Einwirkung darf die Bewehrung nicht fliessen – sonst bleiben Risse und "
        "Durchbiegung dauerhaft."):
        (
            "Sous [Einwirkung:sg] fréquente, [Bewehrung:le] ne doit pas se plastifier – sinon "
            "[Riss:les] et [Durchbiegung:le] subsistent durablement."),
    (
        "Unter quasi-ständiger Einwirkung begrenzt die Stahlspannung die Rissbreite – dieselbe "
        "Grenze wie bei der Zwängung, nur dass die Spannung hier aus den Lasten kommt und nicht "
        "aus einer aufgezwungenen Verformung."):
        (
            "Sous [Einwirkung:sg] quasi permanente, [Spannung:le] dans l’acier limite "
            "[Rissbreite:le] – la même limite que pour [Zwängung:le], sauf qu’ici [Spannung:le] "
            "provient [Last:des] et non d’une [Verformung:sg] imposée."),
    (
        "Verdübelung voll angenommen, wie 5.1.2.1 es tut: Stahl und Beton tragen zusammen, ohne "
        "Schlupf. Die Dübel prüft das Werkzeug, wo in der Kachel «Verdübelung» Kopfbolzendübel "
        "gewählt sind."):
        (
            "[Verdübelung:Sg] supposée complète, comme le fait 5.1.2.1 : l’acier et [Beton:le] "
            "travaillent ensemble, sans [Gleiten:sg] relatif. L’outil vérifie [Dübel:les] là où "
            "des goujons à tête sont choisis dans la vignette « [Verdübelung:Sg] »."),
    "Vergrösserungsfaktor der Imperfektion": "Facteur d’amplification de l’imperfection",
    "Vergrösserungsfaktor um {a}": "Facteur d’amplification autour de {a}",
    "Versatz des wirksamen Schwerpunkts": "Décalage [Schwerpunkt:du] efficace",
    "Versatz: Moment der Querkraftanteile um den Schwerpunkt":
        "Décalage : [Moment:sg] des composantes [Querkraft:du] autour [Schwerpunkt:du]",
    "Verschiebung des Schwerpunkts im wirksamen Querschnitt":
        "Décalage [Schwerpunkt:du] dans [Querschnitt:le] efficace",
    "Verschiebung des Schwerpunkts in {achse}": "Décalage [Schwerpunkt:du] en {achse}",
    "Verschiebung des wirksamen Schwerpunkts in {achse}, bei Druck":
        "Décalage [Schwerpunkt:du] efficace en {achse}, en compression",
    "Volle Verdübelung verlangt": "[Verdübelung:Sg] complète exigée",
    (
        "Was der Holzquerschnitt aufnimmt, ohne Bezug auf einen Lastfall: je Beanspruchung allein,"
        " linear, mit den Bemessungswerten der Tabellen und η_w der Feuchteklasse – ohne "
        "stossartige Einwirkung. Knicken und Kippen gehören dem Stab und sind hier nicht dabei."):
        (
            "Ce que reprend [Querschnitt:le] en [Holz:sg], sans référence à [Lastfall:un] : chaque"
            " sollicitation seule, linéairement, avec [Bemessungswert:les] des tableaux et η_w "
            "[Feuchteklasse:du] – sans [Einwirkung:pl] de type choc. [Knicken:Le] et [Kippen:le] "
            "relèvent [Stab:du] et ne sont pas traités ici."),
    (
        "Was der Stahlquerschnitt aufnimmt, ohne Bezug auf einen Lastfall: die Querschnittsklasse "
        "bei Druck und bei Biegung, die Widerstände des Querschnitts gegen Zug, Druck und Biegung "
        "und, mit Profilen, gegen Querkraft. Knicken und Kippen gehören dem Stab und sind hier "
        "nicht dabei."):
        (
            "Ce que reprend [Querschnitt:le] en acier, sans référence à [Lastfall:un] : [Sorte:le]"
            " de [Querschnitt:sg] en compression et en [Biegung:sg], [Widerstand:les] "
            "[Querschnitt:du] à la traction, à la compression et [Biegung:au] et, avec "
            "[Profil:des], [Querkraft:au]. [Knicken:Le] et [Kippen:le] relèvent [Stab:du] et ne "
            "sont pas traités ici."),
    (
        "Was der Verbundquerschnitt aufnimmt, ohne Bezug auf einen Lastfall: die Widerstände gegen"
        " Zug, Druck und Biegung, plastisch nach SIA 264, und mit Profilen gegen Querkraft – die "
        "trägt der Stahl allein (4.3.2.2). Mit Kopfbolzendübeln dazu, was einer trägt. Knicken und"
        " Kippen gehören dem Träger und sind hier nicht dabei."):
        (
            "Ce que reprend [Querschnitt:le] mixte, sans référence à [Lastfall:un] : "
            "[Widerstand:les] à la traction, à la compression et [Biegung:au], plastiques selon "
            "SIA 264, et, avec [Profil:des], [Querkraft:au] – que l’acier reprend seul (4.3.2.2). "
            "Avec des goujons à tête, en plus ce que reprend un goujon. [Knicken:Le] et "
            "[Kippen:le] relèvent [Träger:du] et ne sont pas traités ici."),
    (
        "Was die Blechverbunddecke aufnimmt, ohne Bezug auf einen Lastfall: die Widerstände gegen "
        "Zug, Druck und Biegung, plastisch wie im Verbundträger, gegen Querkraft und gegen den "
        "Längsschub zwischen Blech und Beton nach der m-k-Methode – alle über die ganze "
        "gezeichnete Breite b. Dazu die Schlankheit L/d_p: bis 26 muss die Durchbiegung nicht "
        "gerechnet werden."):
        (
            "Ce que reprend [Blechverbunddecke:le], sans référence à [Lastfall:un] : "
            "[Widerstand:les] à la traction, à la compression et [Biegung:au], plastiques comme "
            "dans [Träger:le] mixte, [Querkraft:au] et [Längsschub:au] entre [Blech:le] et "
            "[Beton:le] selon [Verfahren:le] m-k – chacune sur la largeur dessinée b entière. En "
            "plus, [Schlankheit:le] L/d_p : jusqu’à 26, [Durchbiegung:le] n’a pas besoin d’être "
            "calculée."),
    "Was die Dübel bis zum Momentennullpunkt tragen":
        "Ce que reprennent [Dübel:les] jusqu’au point de [Moment:sg] nul",
    "Was die Dübel eines Lastfalls erlauben, rechnet sein Nachweis.":
        "Ce que permettent [Dübel:les] d’[Lastfall:un] est calculé dans sa [Nachweis:sg].",
    "Was die Dübel tragen – weniger als N_c,f": "Ce que reprennent [Dübel:les] – moins que N_c,f",
    "Was die Wände tragen: die Last ohne die lotrechte Kraft der Glieder":
        "Ce que reprennent [Wand:les] : [Last:le] sans la force verticale [Spannglied:des]",
    "Was die Wände von T tragen": "Part de T reprise par [Wand:les]",
    "Was die Wände von V_z tragen": "Part de V_z reprise par [Wand:les]",
    "Was die Zellen tragen": "Ce que reprennent les cellules",
    "Weiteste Faser": "Fibre la plus éloignée",
    "Weiteste Faser von der Nulllinie": "Fibre la plus éloignée de [Nulllinie:le]",
    "Welche Stäbe welche Grenze haben": "Quelles [Stab:pl] ont quelle limite",
    "Welche Werte angesetzt werden": "Quelles valeurs sont adoptées",
    "Werkstoff": "[Werkstoff:Sg]",
    "Werkstoffgesetze der Verformung": "[Werkstoffgesetz:Pl] pour [Verformung:le]",
    "Werkstoffgesetze im Gebrauchszustand": "[Werkstoffgesetz:Pl] à l’état de service",
    "Werkstoffgesetze im gerissenen Zustand": "[Werkstoffgesetz:Pl] à l’état fissuré",
    "Werkstoffgesetze – {titel}": "[Werkstoffgesetz:Pl] – {titel}",
    "Werte des Holzquerschnitts": "Valeurs [Querschnitt:du] en [Holz:sg]",
    "Wertigkeit im gerissenen Zustand": "Coefficient d’équivalence à l’état fissuré",
    "Widerstand der Bügel{zug}": "[Widerstand:Sg] [Bügel:des]{zug}",
    "Widerstand der Druckdiagonalen{zug}": "[Widerstand:Sg] [Druckdiagonale:des]{zug}",
    "Widerstand einer Wand (Fachwerk, ihre Länge l als Hebelarm)":
        "[Widerstand:Sg] d’[Wand:un] ([Fachwerk:sg], sa longueur l comme [Hebelarm:sg])",
    "Widerstand im normierten Diagramm": "[Widerstand:Sg] dans [Diagramm:le] normalisé",
    "Widerstand in Klasse 4, am wirksamen Querschnitt":
        "[Widerstand:Sg] en [Sorte:sg] 4, sur [Querschnitt:le] efficace",
    "Widerstand in der Richtung der Einwirkung":
        "[Widerstand:Sg] dans la direction [Einwirkung:du]",
    "Widerstand um {g.verstaerkt} mal 1 − N_Ed/N_cr,{g.verstaerkt}":
        "[Widerstand:sg] autour de {g.verstaerkt} multipliée par 1 − N_Ed/N_cr,{g.verstaerkt}",
    "Widerstandsbeiwert der Verdübelung": "[Widerstandsbeiwert:Sg] [Verdübelung:du]",
    "Widerstandsbeiwert für Verbund": "[Widerstandsbeiwert:Sg] pour la construction mixte",
    "Widerstandsbeiwert für Verbund, auch mit charakteristischen Werten":
        (
            "[Widerstandsbeiwert:Sg] pour la construction mixte, même avec [charakteristischer "
            "Wert:des]"),
    "Widerstandsbeiwert, auch mit charakteristischen Werten":
        "[Widerstandsbeiwert:Sg], même avec [charakteristischer Wert:des]",
    "Widerstandsmoment bis zur weitesten Faser":
        "[Widerstandsmoment:Sg] jusqu’à la fibre la plus éloignée",
    "Widerstandsmoment bis zur weitesten Faser, {stahl}":
        "[Widerstandsmoment:Sg] jusqu’à la fibre la plus éloignée, {stahl}",
    "Widerstandsmoment zum gezogenen Rand, Nulllinie waagrecht":
        "[Widerstandsmoment:Sg] vers [Rand:le] tendu, [Nulllinie:sg] horizontal",
    "Widerstandsmoment zum gezogensten Betonpunkt":
        "[Widerstandsmoment:Sg] vers le point le plus tendu [Beton:du]",
    "Widerstände in Klasse {x.klasse}: {wie}.": "[Widerstand:Pl] en [Sorte:sg] {x.klasse} : {wie}.",
    "Wie die Dehnungsebene gefunden wird": "Comment le plan [Dehnung:des] est trouvé",
    "Wie weit das Moment wachsen darf": "Jusqu’où [Moment:le] peut augmenter",
    "Wirksame Fläche": "Aire efficace",
    "Wirksame Fläche bei Druck": "Aire efficace en compression",
    "Wirksame Höhe, um die Einlage vermindert": "Hauteur efficace, réduite de l’élément noyé",
    "Wirksame Zugfestigkeit": "[Zugfestigkeit:Sg] effective",
    "Wirksamer Elastizitätsmodul": "[Elastizitätsmodul:Sg] effectif",
    "Wirksamer Elastizitätsmodul des Betons": "[Elastizitätsmodul:Sg] effectif [Beton:du]",
    "Wirksamer Elastizitätsmodul von {w.name}, mit dem Kriechen":
        "[Elastizitätsmodul:Sg] effectif de {w.name}, avec [Kriechen:le]",
    "Wirksamer Elastizitätsmodul {stoff.name}": "[Elastizitätsmodul:Sg] effectif {stoff.name}",
    "Wirksamer Modul der Parabel": "Module effectif de la parabole",
    "Wirksames Trägheitsmoment": "[Trägheitsmoment:Sg] efficace",
    "Wirksames Widerstandsmoment": "[Widerstandsmoment:Sg] efficace",
    "Wirksames Widerstandsmoment, {seite.beschriftung}":
        "[Widerstandsmoment:Sg] efficace, {seite.beschriftung}",
    (
        "Wächst das Moment längs des Bauteils, wächst auch die Kraft im Teil, den ein Schnitt "
        "abtrennt. Was sie auf einer Länge Δx gewinnt, kommt durch den Schnitt: der Schubfluss v ="
        " ΔF′/Δx, mit ΔM = V·Δx. F′ ist die Kraft im abgetrennten Teil, aus zwei Dehnungsebenen "
        "des ganzen Querschnitts – gerissen, mit waagrechter Nulllinie und der Rechenwahl des "
        "Falls. Elastisch ist das V·S′/I."):
        (
            "Si [Moment:le] croît le long [Bauteil:du], la force dans la partie que sépare "
            "[Schnitt:un] croît aussi. Ce qu’elle gagne sur une longueur Δx passe par "
            "[Schnitt:le] : [Schubfluss:le] v = ΔF′/Δx, avec ΔM = V·Δx. F′ est la force dans la "
            "partie séparée, tirée de deux plans [Dehnung:des] de toute [Querschnitt:le] – "
            "fissurée, avec [Nulllinie:un] horizontal et les options de [Berechnung:sg] du cas. En"
            " élasticité, c’est V·S′/I."),
    "Wölbanteil der ideellen Kippspannung":
        "Part de gauchissement de [Spannung:le] critique idéale [Kippen:de]",
    "Wölbanteil: Knickspannung des Druckgurts nach Euler":
        "Part de gauchissement : [Spannung:sg] de [Knicken:sg] d’Euler [Flansch:du] comprimée",
    "Zelle": "Cellule",
    "Zelle {k}": "Cellule {k}",
    (
        "Zu jedem Moment wird die Dehnungsebene gesucht, die es im Gleichgewicht hält; aus deren "
        "Krümmung folgt die nächste Ausmitte. Begonnen wird mit e_2d = 0, also ohne Verformung."):
        (
            "Pour chaque [Moment:sg], on cherche le plan [Dehnung:des] qui le maintient en "
            "[Gleichgewicht:sg] ; sa [Krümmung:sg] donne [Ausmitte:le] suivante. On commence avec "
            "e_2d = 0, donc sans [Verformung:sg]."),
    "Zug im Holz": "Traction dans [Holz:le]",
    "Zugehöriges Moment": "[Moment:Sg] associé",
    "Zugfestigkeit des Dübels, höchstens 500 N/mm²":
        "[Zugfestigkeit:Sg] [Dübel:du], au plus 500 N/mm²",
    "Zugrichtung n = ({n[0]:.3f}; {n[1]:.3f}), {winkel:.1f}° gegen die y-Achse":
        "Direction de traction n = ({n[0]:.3f} ; {n[1]:.3f}), {winkel:.1f}° avec [Achse:le] y",
    "Zugspannung": "[Spannung:Sg] de traction",
    "Zugwiderstand der Bewehrung": "[Widerstand:Sg] en traction [Bewehrung:du]",
    "Zugwiderstand der Lage": "[Widerstand:Sg] en traction de la nappe",
    "Zugwiderstand eines Holzquerschnitts":
        "[Widerstand:Sg] en traction d’[Querschnitt:un] en [Holz:sg]",
    "Zugwiderstand, am gezeichneten Querschnitt":
        "[Widerstand:Sg] en traction, sur [Querschnitt:le] dessinée",
    "Zugwiderstand, Σ A · f je Werkstoff":
        "[Widerstand:Sg] en traction, Σ A · f par [Werkstoff:sg]",
    "Zugwiderstand, Σ f A je Werkstoff": "[Widerstand:Sg] en traction, Σ f A par [Werkstoff:sg]",
    "Zugwiderstand: Σ A · f gezogen": "[Widerstand:Sg] en traction : Σ A · f tendu",
    "Zulässige Dehnung": "[Dehnung:Sg] admissible",
    "Zulässige Stahlspannung": "[Spannung:Sg] admissible dans l’acier",
    "Zulässige Stahlspannung (Rissbreite w_nom = {w_formatiert} mm)":
        "[Spannung:Sg] admissible dans l’acier ([Rissbreite:sg] w_nom = {w_formatiert} mm)",
    "Zulässige Stahlspannung (normale Anforderung)":
        "[Spannung:Sg] admissible dans l’acier (exigence normale)",
    "Zusammengefasste Bewehrung": "[Bewehrung:Sg] regroupée",
    "Zuwachs des Moments über Δx": "Accroissement [Moment:du] sur Δx",
    "Zweiachsig: beide Achsen linear zusammen":
        "Biaxial : les deux [Achse:pl] combinés linéairement",
    (
        "Zweiachsige Biegung: für (51) mit η = 1 – σ_cr,D = {m.sigma_cr:.1f} N/mm², λ̄_D = "
        "{m.lam:.3f}, χ_D = {m.chi:.3f}."):
        (
            "[Biegung:Sg] biaxiale : pour (51) avec η = 1 – σ_cr,D = {m.sigma_cr:.1f} N/mm², λ̄_D "
            "= {m.lam:.3f}, χ_D = {m.chi:.3f}."),
    (
        "Zweitens die Werkstoffgesetze: jeder Baustoff rechnet mit seinen Werten, wie oben gewählt"
        " – charakteristisch ohne Teilsicherheitsbeiwerte, mit Bemessungswerten mit ihnen. Ein "
        "Stahl mit f_yd hat sein Plateau dort: eine Stahlspannung darüber gibt es bei ihm nicht, "
        "und eine Grenze darüber kann nicht überschritten werden."):
        (
            "Deuxièmement, [Werkstoffgesetz:les] : chaque [Werkstoff:sg] est calculé avec ses "
            "propres valeurs, telles que choisies ci-dessus – caractéristiques sans "
            "[Partialfaktor:pl], [Bemessungswert:pl] avec eux. Un acier avec f_yd a son palier à "
            "ce niveau : une [Spannung:sg] dans l’acier au-delà n’existe pas pour lui, et une "
            "limite au-delà ne peut pas être dépassée."),
    (
        "Zweitens die Werkstoffgesetze: sie rechnen hier mit den Bemessungswerten f_cd und f_yd. "
        "Das Plateau des Stahls liegt damit bei f_yd – eine Stahlspannung darüber gibt es nicht, "
        "und eine Grenze darüber kann nicht überschritten werden."):
        (
            "Deuxièmement, [Werkstoffgesetz:les] : elles utilisent ici [Bemessungswert:les] f_cd "
            "et f_yd. Le palier de l’acier se situe donc à f_yd – il n’existe pas de [Spannung:sg]"
            " dans l’acier au-delà, et une limite au-delà ne peut pas être dépassée."),
    (
        "Zweitens die Werkstoffgesetze: sie rechnen ohne Teilsicherheitsbeiwerte. Der Stahl ist "
        "linear bis f_yk und fliesst dann, der Beton trägt höchstens f_ck. Die Norm verlangt im "
        "Gebrauch Mittelwerte (SIA 262:2025, 4.4.1.2). Einen Mittelwert der Fliessgrenze nennt sie"
        " nicht, darum f_yk. Beim Beton wäre es f_cm, das höher liegt: mit f_ck kommt der Beton "
        "früher an seine Grenze, und die Stahlspannung wird eher grösser – das liegt auf der "
        "sicheren Seite. Läge das Plateau des Stahls bei f_yd, bliebe jede Stahlspannung darunter,"
        " und eine Grenze darüber könnte nie überschritten werden."):
        (
            "Deuxièmement, [Werkstoffgesetz:les] : elles s’appliquent sans [Partialfaktor:pl]. "
            "L’acier est linéaire jusqu’à f_yk puis s’écoule ; [Beton:le] porte au plus f_ck. Pour"
            " [Gebrauchstauglichkeit:le], [Norm:le] exige [Mittelwert:des] (SIA 262:2025, "
            "4.4.1.2). Elle ne donne [Mittelwert:aucun] [Fliessgrenze:du], d’où f_yk. Pour "
            "[Beton:le], ce serait f_cm, qui est plus élevé : avec f_ck, [Beton:le] atteint plus "
            "tôt sa limite, et [Spannung:le] dans l’acier tend à être plus grande – c’est du côté "
            "de la sécurité. Si le palier de l’acier se situait à f_yd, toute [Spannung:sg] dans "
            "l’acier resterait en dessous, et une limite au-delà ne pourrait jamais être dépassée."),
    "aus der Vorspannung, an der Ecke": "de [Vorspannung:le], [Ecke:au]",
    (
        "beide {suche.wie}; beide beginnen bei der Ebene, die zuletzt gefunden wurde, und grenzen "
        "die Stelle von dort mit wachsenden Schritten ein"):
        (
            "les deux {suche.wie} ; les deux partent du plan trouvé en dernier et encadrent "
            "l’endroit à partir de là par pas croissants"),
    "beider Stege": "des deux [Steg:pl]",
    "beim Kippen": "pour [Kippen:le]",
    (
        "d wird von der gedrückten Randfaser aus gemessen: bei den unteren Lagen von der "
        "Oberkante, bei den oberen von der Unterkante. Grundbewehrung und Zulage einer Lage zählen"
        " mit ihrem gemeinsamen Schwerpunkt."):
        (
            "d se mesure depuis la fibre extrême comprimée : pour les nappes inférieures depuis la"
            " face supérieure, pour les nappes supérieures depuis la face inférieure. "
            "[Grundbewehrung:Le] et [Zulage:le] d’une nappe comptent avec leur [Schwerpunkt:sg] "
            "commun."),
    (
        "d_v = {d_v:.1f} mm ≤ 0 – die Einlage reicht über die ganze statische Höhe → ohne Bügel "
        "kein Querkraftwiderstand."):
        (
            "d_v = {d_v:.1f} mm ≤ 0 – l’élément noyé s’étend sur toute [statische Höhe:le] → sans "
            "[Bügel:pl], [Querkraftwiderstand:aucun]."),
    "den Querschnitt": "[Querschnitt:du]",
    "der Baustahl": "[Baustahl:le]",
    "der Stahl mit dem Kammerbeton": "l’acier avec [Beton:le] entre [Flansch:les]",
    "des Stegs": "[Steg:du]",
    "elastisch (5.2.9)": "élastique (5.2.9)",
    (
        "f_d gedrückt mit der Wahl der Tragsicherheit, f_k mit γ = 1; der Beton {beton}, ohne die "
        "Fläche von Profil und Stäben."):
        (
            "f_d en compression selon le choix de [Tragsicherheit:le], f_k avec γ = 1 ; [Beton:le]"
            " {beton}, sans la surface [Profil:du] et [Stab:des]."),
    "f_k ist {kennwerte}; γ ist {beiwerte}.": "f_k est {kennwerte} ; γ est {beiwerte}.",
    (
        "f_u = {k.f_u:g} N/mm² angegeben; (31) rechnet mit höchstens {vd.F_U_HOECHSTENS:g} N/mm² "
        "(6.1.2.1)."):
        (
            "f_u = {k.f_u:g} N/mm² indiqué ; (31) utilise au plus {vd.F_U_HOECHSTENS:g} N/mm² "
            "(6.1.2.1)."),
    "f_y in der Dicke der Gruppe": "f_y pour l’épaisseur du groupe",
    (
        "hier nicht mitgezählt – N_Riss gilt ohne Vorspannung, N_s,adm nur mit dem Betonstahl. Den"
        " Spannstahl mitzuzählen liesse {REFERENZ_SPANNSTAHL} zu; das Werkzeug tut es noch nicht."):
        (
            "non pris en compte ici – N_Riss s’entend sans [Vorspannung:sg], N_s,adm seulement "
            "avec [Betonstahl:le]. {REFERENZ_SPANNSTAHL} permettrait de prendre en compte "
            "[Spannstahl:le] ; l’outil ne le fait pas encore."),
    "häufig": "fréquent",
    "häufiger": "fréquente",
    "im gefüllten Rohr mit {vs.ROHR_FAKTOR:.1f} f_ck (5.3.2.5)":
        "dans [Rohr:le] rempli avec {vs.ROHR_FAKTOR:.1f} f_ck (5.3.2.5)",
    "in der Kachel «Längsschub»": "dans la vignette « [Längsschub:Sg] »",
    "kein Gleichgewicht": "[Gleichgewicht:aucun]",
    "keine Querbewehrung y": "[Bewehrung:aucun] transversale y",
    "mit Verbund bis zur Fliessgrenze": "avec [Verbund:sg], jusqu’à [Fliessgrenze:le]",
    (
        "nicht mitgezählt, weder ihre Vorspannung in N_Riss noch ihr Widerstand. Beides liesse "
        "{Zugversagen.REFERENZ} zu; das Werkzeug tut es noch nicht."):
        (
            "non pris en compte, ni leur [Vorspannung:sg] dans N_Riss ni leur [Widerstand:sg]. "
            "{Zugversagen.REFERENZ} permettrait les deux ; l’outil ne le fait pas encore."),
    "ohne Einwirkung": "sans [Einwirkung:sg]",
    "ohne Verbund die Kraft nach dem Spannen":
        "sans [Verbund:sg], la force après la mise en tension",
    "plastisch": "plastique",
    "reiner Druck, gleichmässig": "compression pure, uniforme",
    "reiner Zug, gleichmässig": "traction pure, uniforme",
    "trägt V_z mit → P∞": "contribue à reprendre V_z → P∞",
    "{achse.widerstand} aus den Teilkräften": "{achse.widerstand} à partir des forces partielles",
    "{b.gleichung}: Normalkraft allein": "{b.gleichung} : [Normalkraft:sg] seul",
    "{b.gleichung}: schon N_Ed allein überschreitet die Gleichung.":
        "{b.gleichung} : N_Ed seul dépasse déjà l’équation.",
    "{b.gleichung}: wie weit die Momente wachsen dürfen":
        "{b.gleichung} : jusqu’où [Moment:les] peuvent augmenter",
    "{beschriftung}: je Wand": "{beschriftung} : par [Wand:sg]",
    (
        "{f.rippen} Rippen im Abstand b_s = {f.b_s:g} mm, {hinterschnitten_if_f}; h = {f.h:g} mm, "
        "h_p = {f.h_p:g} mm, b_o = {f.b_o:g} mm, b_u = {f.b_u:g} mm, A_p = {f.A_p:g} mm² je m nach"
        " dem Datenblatt."):
        (
            "{f.rippen} [Rippe:pl] à l’entraxe b_s = {f.b_s:g} mm, {hinterschnitten_if_f} ; h = "
            "{f.h:g} mm, h_p = {f.h_p:g} mm, b_o = {f.b_o:g} mm, b_u = {f.b_u:g} mm, A_p = "
            "{f.A_p:g} mm² par m selon la fiche technique."),
    "{g.name}: verschmiert, als Stäbe mit 150 mm Teilung":
        "{g.name} : répartie, comme [Stab:pl] avec [Teilung:un] de 150 mm",
    "{name} gezogen {zug:.1f} N/mm²": "{name} en traction {zug:.1f} N/mm²",
    "{nummer}, {faktor}: ohne Moment – die Normalkraft dürfte das {g.alpha:.3f}-fache sein":
        (
            "{nummer}, {faktor} : sans [Moment:sg] – [Normalkraft:le] pourrait être multiplié par "
            "{g.alpha:.3f}"),
    (
        "{nummer}, {faktor}: schon die Normalkraft allein trägt nicht – sie dürfte das "
        "{g.alpha_N:.3f}-fache sein."):
        (
            "{nummer}, {faktor} : [Normalkraft:le] seul n’est déjà pas repris – il ne pourrait "
            "être multiplié que par {g.alpha_N:.3f}."),
    "{nummer}, {faktor}: wie weit die Momente wachsen dürfen":
        "{nummer}, {faktor} : jusqu’où [Moment:les] peuvent augmenter",
    "{nummer}. Lage ohne Bewehrung → kein Nachweis.":
        "Nappe {nummer} sans [Bewehrung:sg] → [Nachweis:aucun].",
    (
        "{n}. Lage: zwischen den Stäben bleibt kein Platz, lichter Abstand {_mm_licht} mm "
        "({REFERENZ_ABSTAND})."):
        (
            "Nappe {n} : il ne reste pas de place entre [Stab:les], distance libre {_mm_licht} mm "
            "({REFERENZ_ABSTAND})."),
    (
        "{omega.symbol} = {omega.groesse.si:.2f}: ab ρ′ = 5 % gibt (104) keinen positiven Faktor →"
        " kein Nachweis."):
        (
            "{omega.symbol} = {omega.groesse.si:.2f} : dès ρ′ = 5 %, (104) ne donne pas de facteur"
            " positif → [Nachweis:aucun]."),
    (
        "{querkraft} über der Hälfte von V_Rd: was die Bleche, in denen sie steht, für Normalkraft"
        " und Biegung verlieren"):
        (
            "{querkraft} au-delà de la moitié de V_Rd : ce que perdent pour [Normalkraft:le] et "
            "[Biegung:le] [Blech:les] dans lesquelles il agit"),
    (
        "{s.lage.beschreibung}, {s.art.value}: so kennt Tabelle 7 den Querschnitt "
        "({vs.REFERENZ_ART})."):
        (
            "{s.lage.beschreibung}, {s.art.value} : c’est ainsi que le tableau 7 désigne "
            "[Querschnitt:le] ({vs.REFERENZ_ART})."),
    "{s.name}: so lang trennt er Material von Material":
        "{s.name} : longueur sur laquelle il sépare [Material:sg] de [Material:sg]",
    "{seite.beschriftung}: kein gezogener Stab → x/d null.":
        "{seite.beschriftung} : [Stab:aucun] tendue → x/d nul.",
    "{self.THEMA}, je Stab": "{self.THEMA}, par [Stab:sg]",
    "{stand_rstrip} → kein Schubfluss.": "{stand_rstrip} → pas de [Schubfluss:sg].",
    "{titel}, Nulllinie gekippt": "{titel}, [Nulllinie:sg] incliné",
    "{titel}, {wie}, je Baustahl mit seinem f_y":
        "{titel}, {wie}, chaque [Baustahl:sg] avec son f_y",
    "{titel}: die Linie trifft {achse.gegen.name} = 0 nicht.":
        "{titel} : la ligne n’atteint pas {achse.gegen.name} = 0.",
    "{titel}: je Baustahl": "{titel} : par [Baustahl:sg]",
    "{titel}: je Werkstoff": "{titel} : par [Werkstoff:sg]",
    "{wd.ROHR_KLASSE_4} Der Widerstand steht darum auf null.":
        "{wd.ROHR_KLASSE_4} [Widerstand:Le] est donc mise à zéro.",
    "{wo} gezogen, wo n_y y + n_z z > {v:.1f} mm": "{wo} tendu là où n_y y + n_z z > {v:.1f} mm",
    "{x.gleichung} um {a}: die Druckkraft allein":
        "{x.gleichung} autour de {a} : [Druckkraft:le] seule",
    "{x.gleichung} um {a}: schon die Druckkraft allein trägt nicht":
        "{x.gleichung} autour de {a} : [Druckkraft:le] seule n’est déjà pas reprise",
    "{x.gleichung} um {a}: wie weit die Momente wachsen dürfen":
        "{x.gleichung} autour de {a} : jusqu’où [Moment:les] peuvent augmenter",
    "|N_Ed| erreicht N_cr,eff,{a}: die Stütze knickt aus, k wächst ohne Grenze.":
        "|N_Ed| atteint N_cr,eff,{a} : [Stütze:le] flambe, k croît sans limite.",
    (
        "Über alles h × b = {h:.0f} × {b:.0f} mm, h/b = {s.hb:.2f} – zulässig von {vs.HB_AB:g} bis"
        " {vs.HB_BIS:g} ({vs.REFERENZ_HB})."):
        (
            "Hors tout h × b = {h:.0f} × {b:.0f} mm, h/b = {s.hb:.2f} – admissible de {vs.HB_AB:g}"
            " à {vs.HB_BIS:g} ({vs.REFERENZ_HB})."),
    "ΔN aus Querkraft und Torsion": "ΔN dû [Querkraft:au] et [Torsion:au]",
    "α = {alpha_min}° … {alpha_max}° ganzgradig → grösster Widerstand bei α = {alpha}°.":
        (
            "α = {alpha_min}° … {alpha_max}° par degrés entiers → [Widerstand:le] maximale pour α "
            "= {alpha}°."),
    "γ_a = γ_M1 des Baustahls": "γ_a = γ_M1 [Baustahl:du]",
    "λ_rel,m nicht über 0.75: der Stab kippt nicht, k_m = 1":
        "λ_rel,m pas au-delà de 0.75 : [Stab:le] ne déverse pas, k_m = 1",
    "λ_rel,m über 1.4": "λ_rel,m au-delà de 1.4",
    "λ_rel,{a} nicht über {knapp_gl_lambda_0}: der Stab knickt nicht, k_c = 1":
        "λ_rel,{a} pas au-delà de {knapp_gl_lambda_0} : [Stab:le] ne flambe pas, k_c = 1",
    (
        "τ_cd bleibt ein Bemessungswert, auch wo die Tragsicherheit den Beton charakteristisch "
        "rechnet: (26) nennt nur ihn (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "τ_cd reste [Bemessungswert:un], même là où [Tragsicherheit:le] calcule [Beton:le] "
            "avec [charakteristischer Wert:des] : (26) ne donne que celle-ci (par défaut, non "
            "vérifié dans [Norm:le])."),
    (
        "ψ zählt beim Holz nicht: (37) und (38) nehmen das grösste Moment im Stab, wie es oben "
        "steht."):
        (
            "ψ ne compte pas pour [Holz:le] : (37) et (38) prennent [Moment:le] maximal dans "
            "[Stab:le], tel qu’indiqué plus haut."),
    "Unten liegen verschiedene Stähle – je Seite eine Lage im Schwerpunkt gibt es nur mit einem.":
        (
            "En bas : il y a des aciers différents – une seule nappe par côté [Schwerpunkt:au] "
            "n’est possible qu’avec un seul acier."),
    "Oben liegen verschiedene Stähle – je Seite eine Lage im Schwerpunkt gibt es nur mit einem.":
        (
            "En haut : il y a des aciers différents – une seule nappe par côté [Schwerpunkt:au] "
            "n’est possible qu’avec un seul acier."),
    "Links liegen verschiedene Stähle – je Seite eine Lage im Schwerpunkt gibt es nur mit einem.":
        (
            "À gauche : il y a des aciers différents – une seule nappe par côté [Schwerpunkt:au] "
            "n’est possible qu’avec un seul acier."),
    (
        "Rechts liegen verschiedene Stähle – je Seite eine Lage im Schwerpunkt gibt es nur mit "
        "einem."):
        (
            "À droite : il y a des aciers différents – une seule nappe par côté [Schwerpunkt:au] "
            "n’est possible qu’avec un seul acier."),
    "Unten: {was} – die Norm sieht mindestens {quer_anteil:.0f} % vor ({REFERENZ_QUER}).":
        "En bas : {was} – [Norm:le] prévoit au moins {quer_anteil:.0f} % ({REFERENZ_QUER}).",
    "Oben: {was} – die Norm sieht mindestens {quer_anteil:.0f} % vor ({REFERENZ_QUER}).":
        "En haut : {was} – [Norm:le] prévoit au moins {quer_anteil:.0f} % ({REFERENZ_QUER}).",
    "die Nulllinie {abstand:.1f} mm von der Mitte zur gedrückten Seite":
        "[Nulllinie:le] à {abstand:.1f} mm du milieu, vers le côté comprimé",
    "die Nulllinie {abstand:.1f} mm von der Mitte zur gezogenen Seite":
        "[Nulllinie:le] à {abstand:.1f} mm du milieu, vers le côté tendu",
    "Neigung, {name}": "Inclinaison, {name}",
    "beide {suche.wie}": "toutes deux {suche.wie}",
    "hinterschnitten": "en queue d’aronde",
    "offen": "ouvertes",
    "mit {faktor:g} f_ck": "avec {faktor:g} f_ck",
    "{querkraft}: {V_Ed} kN ≤ 0.5 · {V_Rd} kN – sie mindert nichts.":
        "{querkraft} : {V_Ed} kN ≤ 0.5 · {V_Rd} kN – il ne réduit rien.",
    "(15) um {a}": "(15) autour de {a}",
    "(24) um {a}: N_Ed erreicht N_cr,eff": "(24) autour de {a} : N_Ed atteint N_cr,eff",
    "(25) um {a}": "(25) autour de {a}",
    "(25) zweiachsig": "(25) biaxial",
    "(62) und (63)": "(62) et (63)",
    "Betonstauchung, {name}": "Écrasement [Beton:du], {name}",
    "Biegung, {seite.beschriftung}": "[Biegung:Sg], {seite.beschriftung}",
    "Druckwiderstand, {wie}": "[Widerstand:Sg] en compression, {wie}",
    "Zugwiderstand, {wie}": "[Widerstand:Sg] en traction, {wie}",
    "Klasse {klasse}, massgebend {massgebend}, bei N_Ed = {N:.1f} kN.":
        "[Sorte:Sg] {klasse}, déterminant {massgebend}, pour N_Ed = {N:.1f} kN.",
    "Klasse {klasse}, massgebend {massgebend}.": "[Sorte:Sg] {klasse}, déterminant {massgebend}.",
    "M_{a} (nachgewiesen)": "M_{a} (vérifié)",
    "N (nachgewiesen)": "N (vérifié)",
    "N_Ed = {N} kN (Zug) → α_min = {alpha_min}°, α_max = {alpha_max}°.":
        "N_Ed = {N} kN (traction) → α_min = {alpha_min}°, α_max = {alpha_max}°.",
    "Querkraftwiderstand ohne Bügel bei M_Ed = 0, das Kleinere beider Seiten":
        "[Querkraftwiderstand:Sg] sans [Bügel:pl] pour M_Ed = 0, la plus faible des deux côtés",
    "Querkraftwiderstand ohne Bügel bei M_Ed = M_Rd, das Kleinere beider Seiten":
        (
            "[Querkraftwiderstand:Sg] sans [Bügel:pl] pour M_Ed = M_Rd, la plus faible des deux "
            "côtés"),
    "Um {a}": "Autour de {a}",
    "um {a}": "autour de {a}",
    "Widerstand, {seite.beschriftung}": "[Widerstand:Sg], {seite.beschriftung}",
    "Widerstandsmoment, {seite.beschriftung}": "[Widerstandsmoment:Sg], {seite.beschriftung}",
    "|m_Ed| = {m_Ed} kNm ≤ m_Dd = {m_Dd} kNm → ungerissen, ε_v = 0.":
        "|m_Ed| = {m_Ed} kNm ≤ m_Dd = {m_Dd} kNm → non fissuré, ε_v = 0.",
    "quasi-ständiger": "quasi permanente",
    "wirkt V_z entgegen → P_max": "agit contre V_z → P_max",
    "x/d = {verhaeltnis:.3f} gegen {grenze:.3f}.": "x/d = {verhaeltnis:.3f} face à {grenze:.3f}.",
    "{beschriftung}, allein – massgebend {wand}": "{beschriftung}, seul – déterminant {wand}",
    "{gleichung} um {a}, bei N_Ed = {N:.1f} kN.":
        "{gleichung} autour de {a}, pour N_Ed = {N:.1f} kN.",
    "{gleichung} um {a}.": "{gleichung} autour de {a}.",
    "{glieder}.": "{glieder}.",
    "{name} (y = {y:.0f} mm, z = {z:.0f} mm)": "{name} (y = {y:.0f} mm, z = {z:.0f} mm)",
    "{name}, bei N_Ed = {N:.1f} kN.": "{name}, pour N_Ed = {N:.1f} kN.",
    "{schnitt} trennt ab: {teile} – A′ = {flaeche} mm².":
        "{schnitt} sépare : {teile} – A′ = {flaeche} mm².",
    "{tabelle}, freier Rand gedrückt": "{tabelle}, [Rand:sg] libre comprimé",
    "{titel}, zusammen": "{titel}, ensemble",
    "η = {eta:.2f}, verlangt {verlangt:.2f}.": "η = {eta:.2f}, requis {verlangt:.2f}.",
    "Bezogene Druckzonenhöhe bei N_Ed = 0, {zug}":
        "[Druckzonenhöhe:Sg] relative pour N_Ed = 0, {zug}",
    "Bezogene Druckzonenhöhe, {zug}": "[Druckzonenhöhe:Sg] relative, {zug}",
    "{zug} ohne x-Bewehrung → kein d, kein x/d dieser Seite.":
        "{zug} sans [Bewehrung:sg] en x → pas de d, pas de x/d de ce côté.",
    "{zug} ohne x-Bewehrung → kein d, kein Widerstand dieser Seite.":
        "{zug} sans [Bewehrung:sg] en x → pas de d, [Widerstand:aucun] de ce côté.",
    "{zug}, M_Ed = 0: ε_v = 0, k_d = 1": "{zug}, M_Ed = 0 : ε_v = 0, k_d = 1",
    "{zug}, M_Ed = M_Rd: Dehnung beim Fliessbeginn":
        "{zug}, M_Ed = M_Rd : [Dehnung:sg] au début de l’écoulement",
    "{zug}, M_Ed = M_Rd": "{zug}, M_Ed = M_Rd",
    "Vergrösserungsfaktor der Durchbiegung, {zug}":
        "Facteur d’amplification [Durchbiegung:du], {zug}",
    "Bewehrungsgehalt der Gegenseite, {zug}": "Taux [Bewehrung:de] du côté opposé, {zug}",
    "Vergrösserungsfaktor, {zug}": "Facteur d’amplification, {zug}",
    "Schwerpunkt der gezogenen Bewehrung, {zug}": "[Schwerpunkt:Sg] de [Zugbewehrung:le], {zug}",
    "Bewehrungsgehalt unten": "Taux [Bewehrung:de] en bas",
    "Bewehrungsgehalt oben": "Taux [Bewehrung:de] en haut",
    "{zug} ohne x-Bewehrung → kein Vergrösserungsfaktor, kein Nachweis.":
        "{zug} sans [Bewehrung:sg] x → pas de facteur d’amplification, pas de [Nachweis:sg].",
    "Wirksame Durchbiegung, {zug}": "[Durchbiegung:Sg] effective, {zug}",
    "Zugseite (unten) ohne Bewehrung → kein d, V_Rd = 0.":
        "Côté tendu (bas) sans [Bewehrung:sg] → pas de d, V_Rd = 0.",
    "Zugseite (oben) ohne Bewehrung → kein d, V_Rd = 0.":
        "Côté tendu (haut) sans [Bewehrung:sg] → pas de d, V_Rd = 0.",
    "bis zur weitesten Faser, ohne Kippen, mit k_h, {klasse}":
        "jusqu’à la fibre la plus éloignée, sans [Kippen:sg], avec k_h, {klasse}",
    "bis zur weitesten Faser, ohne Kippen, {klasse}":
        "jusqu’à la fibre la plus éloignée, sans [Kippen:sg], {klasse}",
    "Widerstand um {a} nach (25)": "[Widerstand:Sg] autour de {a} selon (25)",
    "Widerstand um {a} nach (25), S420 oder S460: 0.8":
        "[Widerstand:Sg] autour de {a} selon (25), S420 ou S460 : 0.8",
    "Zug allein": "Traction seule",
    "λ_rel,m zwischen 0.75 und 1.4": "λ_rel,m entre 0.75 et 1.4",
    "Rechnerische Überdeckung": "[Betonüberdeckung:Sg] de [Berechnung:sg]",
    "Verankerungslänge eines geraden Stabs": "[Verankerungslänge:Sg] d’[Stab:un] droite",
    "Fundament im Boden": "[Fundament:Sg] dans [Boden:le]",
    "Gegen den Boden": "Contre [Boden:le]",
    "Immer": "Toujours",
    "Nach der Umgebung": "Selon l’environnement",
    (
        "direkt auf den Boden betoniert mindestens {boden} mm, auf vorbereiteten Untergrund "
        "{untergrund} mm, auf eine ebene Sauberkeitsschicht wie nach der Umgebung ({stelle})"):
        (
            "bétonné directement contre [Boden:le] au moins {boden} mm, sur un support préparé "
            "{untergrund} mm, sur [Beton:un] de propreté plan comme selon l’environnement "
            "({stelle})"),
    (
        "mehr als das Grösstkorn und der Durchmesser der Stäbe; von allem gilt die grösste "
        "({stelle})"):
        (
            "plus que [Grösstkorn:le] et [Stabdurchmesser:le] ; la plus grande de toutes ces "
            "valeurs s’applique ({stelle})"),
    "meist XC2: nass, selten trocken ({stelle})":
        "généralement XC2 : humide, rarement sec ({stelle})",
    "{klassen}: {c} mm": "{klassen} : {c} mm",
    "{tabelle} ({stelle})": "{tabelle} ({stelle})",
    (
        "Die rissaktive Dicke t ist die kleinste Abmessung des Betons: bei einem vollen "
        "Querschnitt die kleinere Seite des umschreibenden Rechtecks, bei einem mit Stegen und "
        "Platten die dünnste Wand."):
        (
            "L’épaisseur t active vis-à-vis de la fissuration est la plus petite dimension "
            "[Beton:du] : pour une [Querschnitt:sg] pleine, le plus petit côté du rectangle "
            "circonscrit, pour une autre avec des [Steg:pl] et des [Platte:pl], [Wand:le] la plus "
            "mince."),
    "Rissaktive Dicke unter Biegung: höchstens die dünnste Wand im gezogenen Teil":
        (
            "Épaisseur active pour la fissuration en [Biegung:sg] : au plus [Wand:le] la plus "
            "mince de la partie tendue"),
    "Rissaktive Dicke: die dünnste Wand":
        "Épaisseur active pour la fissuration : [Wand:le] la plus mince",
    "Rissaktive Dicke: die dünnste Wand, höchstens 500 mm":
        "Épaisseur active pour la fissuration : [Wand:le] la plus mince, au plus 500 mm",
    "Dicke der dünnsten Wand": "Épaisseur de [Wand:le] la plus mince",
    "Längszugkraft aus der Querkraft, je zur Hälfte an beiden Gurten":
        "[Zugkraft:Sg] longitudinale due à [Querkraft:le], pour moitié à chaque membrure",
    (
        "Ein zu schwach bewehrter Querschnitt reisst und versagt im selben Augenblick. "
        "Nachgewiesen wird deshalb, dass der bewehrte Querschnitt mehr trägt als der unbewehrte im"
        " Augenblick des Risses: M_Rd(N_Ed = 0) ≥ M_Riss."):
        (
            "[Querschnitt:Un] trop faiblement armée se rompt dès la fissuration. On vérifie donc "
            "que [Querschnitt:le] armée porte plus que celle non armée à l’instant de la "
            "fissuration : M_Rd(N_Ed = 0) ≥ M_Riss."),
    "m_Rd(N_Ed) = {m_Rd:.1f} kNm ≤ m_Dd = {m_Dd:.1f} kNm → V_Rd nicht bestimmbar.":
        "m_Rd(N_Ed) = {m_Rd:.1f} kNm ≤ m_Dd = {m_Dd:.1f} kNm → V_Rd indéterminable.",
    (
        "|m_Ed| = {groesse_aus_si_abs_m_ed} kNm > m_Rd(N_Ed) = {m_rd_formatiert} kNm → Bewehrung "
        "fliesst, ε_v fest."):
        (
            "|m_Ed| = {groesse_aus_si_abs_m_ed} kNm > m_Rd(N_Ed) = {m_rd_formatiert} kNm → "
            "[Bewehrung:le] se plastifie, ε_v fixe."),
    (
        "Was der Querschnitt aufnimmt, ohne Bezug auf einen Lastfall: das Bewehrungsmass, die "
        "Widerstände bei N = 0 und bei reiner Normalkraft, die bezogene Druckzonenhöhe und, mit "
        "Schubwänden, der Widerstand gegen Querkraft und Torsion je allein. Gerechnet wird mit der"
        " Rechenart der Tragsicherheit und mit Bemessungswerten."):
        (
            "Ce que [Querschnitt:le] reprend, sans référence à [Lastfall:un] : la quantité "
            "[Bewehrung:de], [Widerstand:les] pour N = 0 et sous [Normalkraft:un] pur, "
            "[Druckzonenhöhe:le] relative et, avec [Schubwand:des], [Widerstand:le] [Querkraft:au]"
            " et à [Torsion:le], chacun isolément. Calculé avec le mode de [Berechnung:sg] de "
            "[Tragsicherheit:le] et avec [Bemessungswert:les]."),
    "N_Ed = 0, Dehnungsfächer mit der Rechenart der Tragsicherheit und mit Bemessungswerten":
        (
            "N_Ed = 0, éventail de [Dehnung:pl] selon le mode de [Berechnung:sg] de "
            "[Tragsicherheit:le], avec [Bemessungswert:les]"),
    "Rechenwahl – Bemessungswerte": "Options de [Berechnung:sg] – [Bemessungswert:pl]",
    "Resistenzlinie mit Bemessungswerten {richtung.beschriftung} – {querschnitt.name}":
        (
            "Courbe d’interaction avec [Bemessungswert:les] {richtung.beschriftung} – "
            "{querschnitt.name}"),
    "gleichmässige Dehnung, mit Bemessungswerten":
        "[Dehnung:sg] uniforme, avec [Bemessungswert:les]",
    (
        "Biegung und Normalkraft rechnen nicht mit Bemessungswerten. Sprödes Versagen und die "
        "Querkraft ohne Bügel brauchen aber M_Rd – es kommt aus dieser Linie."):
        (
            "[Biegung:Sg] et [Normalkraft:sg] ne sont pas calculés avec [Bemessungswert:les]. "
            "[Bruch:Le] fragile et [Querkraft:le] sans [Bügel:pl] exigent pourtant M_Rd – il "
            "provient de cette courbe."),
    (
        "Die Eckpunkte stehen schon oben, in der Handrechnung der Resistenzlinie mit "
        "Bemessungswerten."):
        (
            "Les sommets figurent plus haut, dans [Handrechnung:le] de la courbe d’interaction "
            "avec [Bemessungswert:les]."),
    (
        "Bruchzustand bei {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung} – die "
        "Dehnungsebene"):
        (
            "État de [Bruch:sg] pour {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung} –"
            " le plan [Dehnung:des]"),
    "Widerstand bei festgehaltenem {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung}":
        "[Widerstand:Sg] à {lauf.name}_{index} fixé = {_k_fest} {lauf.einheit.beschriftung}",
    (
        "Widerstand bei {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung} – ein Eckpunkt"
        " liegt genau dort"):
        (
            "[Widerstand:Sg] pour {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung} – un"
            " sommet s’y trouve exactement"),
    "{rd_name}_{index} = {rd} bei {ed_name}_{ed_index} = {ed}.":
        "{rd_name}_{index} = {rd} pour {ed_name}_{ed_index} = {ed}.",
    "Längszugkraft aus der Querkraft – {f.name}":
        "[Zugkraft:Sg] longitudinale due à [Querkraft:le] – {f.name}",
    "Normalkraft mit der Längszugkraft aus der Querkraft":
        "[Normalkraft:Sg] avec [Zugkraft:le] longitudinale due à [Querkraft:le]",
    "Über die Breite ein Zug in der Achse – er zählt bei Biegung und Normalkraft mit":
        (
            "Sur la largeur, une traction dans [Achse:le] – elle est comprise dans [Biegung:sg] et"
            " [Normalkraft:sg]"),
    (
        "Die Platte steht unter Zug. Er vergrössert die Durchbiegung, und der Faktor ω_w kennt ihn"
        " nicht (SIA 262:2025, 4.4.3.2.5)."):
        (
            "[Platte:Le] est tendue. La traction augmente [Durchbiegung:le], et le facteur ω_w "
            "n’en tient pas compte (SIA 262:2025, 4.4.3.2.5)."),
    "Vergrösserungsfaktor, gerissen – allgemein": "Facteur d’amplification, état fissuré – général",
    "Vergrösserungsfaktor, ungerissen": "Facteur d’amplification, état non fissuré",
    "Vergrösserungsfaktor, gerissen": "Facteur d’amplification, état fissuré",
    "Vergrösserungsfaktor, gerissen, {zug}": "Facteur d’amplification, état fissuré, {zug}",
    (
        "Die Durchbiegung w ist mit der Steifigkeit E_cm ermittelt: elastisch, am ungerissenen "
        "Querschnitt. Der Faktor ω_w der gezogenen Seite rechnet Risse und Kriechen unter "
        "Dauerlast dazu; die so vergrösserte Durchbiegung hält der Nachweis gegen L/350."):
        (
            "[Durchbiegung:Le] w est déterminée avec [Steifigkeit:le] E_cm : élastiquement, sur "
            "[Querschnitt:le] non fissurée. Le facteur ω_w du côté tendu y ajoute la fissuration "
            "et [Kriechen:le] sous [Last:un] de longue durée ; [Nachweis:le] compare "
            "[Durchbiegung:le] ainsi augmentée à L/350."),
    (
        "Ungerissen vergrössert nur das Kriechen die Durchbiegung: ω_I = 1 + φ. Für die weitgehend"
        " gerissene Platte gilt ω_II. Wie stark sie reisst, weiss man nicht genau; die wahre "
        "Durchbiegung liegt zwischen beiden, und gerechnet wird mit dem grösseren Faktor."):
        (
            "À l’état non fissuré, seul [Kriechen:le] augmente [Durchbiegung:le] : ω_I = 1 + φ. "
            "Pour [Platte:le] largement fissurée, ω_II s’applique. L’étendue de la fissuration "
            "n’est pas connue exactement ; [Durchbiegung:le] réelle se situe entre les deux, et "
            "l’on retient le plus grand facteur."),
    (
        "ΔN und ΔM rechnet «Querkraft und Torsion» für diesen Lastfall; hergeleitet steht dort nur"
        " der massgebende."):
        (
            "ΔN et ΔM sont calculés pour ce [Lastfall:sg] sous « [Querkraft:Sg] et "
            "[Torsion:sg] » ; seul le déterminant y est détaillé."),
}
