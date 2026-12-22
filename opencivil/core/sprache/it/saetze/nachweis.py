# Die Sätze aus opencivil/nachweis/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    " Geneigte Spannglieder: V_p = {befund_glieder_fall_name:.1f} kN.":
        " [Spannglied:Pl] inclinati: V_p = {befund_glieder_fall_name:.1f} kN.",
    "(25), Querkraft und Torsion zusammen.": "(25), [Querkraft:sg] e [Torsion:sg] combinate.",
    "(26) über die ganze Breite b": "(26) su tutta la larghezza b",
    "Abminderung {wo}": "Riduzione {wo}",
    "Abstand der Momentennullpunkte": "Distanza tra i punti di [Moment:sg] nullo",
    "Ausnutzung, zweiachsig": "Grado di utilizzo, biassiale",
    "Baustahl und Betonstahl – der Beton trägt keinen Zug":
        "[Baustahl:Sg] e [Betonstahl:sg] – [Beton:il] non porta trazione",
    "Bedeutung": "Significato",
    "Bei N_Ed = {n:.1f} kN, in der Richtung des Moments.":
        "Con N_Ed = {n:.1f} kN, nella direzione [Moment:del].",
    "Beiwert der Holzfeuchte": "Coefficiente di umidità [Holz:del]",
    "Beiwert der Interaktion um {a}, höchstens 1":
        "Coefficiente di interazione attorno a {a}, al massimo 1",
    "Beiwert {wo}": "Coefficiente {wo}",
    "Beton mit f_ck = {f_ck:g} N/mm² über C50/60":
        "[Beton:Sg] con f_ck = {f_ck:g} N/mm² oltre C50/60",
    "Beton und Betonstahl – das Blech zählt gedrückt nicht":
        "[Beton:Sg] e [Betonstahl:sg] – [Blech:il] non conta in compressione",
    "Betonstahl {stahl.name}": "[Betonstahl:Sg] {stahl.name}",
    "Bewehrungsmass": "Quantità di [Bewehrung:sg]",
    "Bewehrungsmass je Kubikmeter Beton": "Quantità di [Bewehrung:sg] per metro cubo di [Beton:sg]",
    "Bezogene Druckzonenhöhe": "[Druckzonenhöhe:Sg] relativa",
    "Bezogene Druckzonenhöhe bei N_Ed = 0, {seite.beschriftung}":
        "[Druckzonenhöhe:Sg] relativa con N_Ed = 0, {seite.beschriftung}",
    "Bezogene Druckzonenhöhe – {l.nummer}. Lage":
        "[Druckzonenhöhe:Sg] relativa – strato {l.nummer}",
    "Bezogene Druckzonenhöhe, {seite.beschriftung}":
        "[Druckzonenhöhe:Sg] relativa, {seite.beschriftung}",
    "Bezogene Schlankheit um {a}, höchstens {vs.LAMBDA_BIS:g}":
        "[Schlankheit:Sg] relativa attorno a {a}, al massimo {vs.LAMBDA_BIS:g}",
    "Biegesteifigkeit": "[Biegesteifigkeit:Sg]",
    "Biegesteifigkeit um {a}, für die Schlankheit":
        "[Biegesteifigkeit:Sg] attorno a {a}, per [Schlankheit:il]",
    "Biegewiderstand um {a}": "[Biegewiderstand:Sg] attorno a {a}",
    "Biegewiderstand um {a}, mit dem Höhenbeiwert":
        "[Biegewiderstand:Sg] attorno a {a}, con il coefficiente di altezza",
    "Biegung": "[Biegung:Sg]",
    "Biegung und Normalkraft": "[Biegung:Sg] e [Normalkraft:sg]",
    "Biegung und Normalkraft – {analyse.name}": "[Biegung:Sg] e [Normalkraft:sg] – {analyse.name}",
    "Blech": "[Blech:Sg]",
    "Blech und Betonstahl – der Beton trägt keinen Zug":
        "[Blech:Sg] e [Betonstahl:sg] – [Beton:il] non porta trazione",
    "Bügel: ρ_w = {rho} < ρ_w,min = {rho_min} ({referenz}).":
        "[Bügel:Pl]: ρ_w = {rho} < ρ_w,min = {rho_min} ({referenz}).",
    "Bügel: ρ_w = {rho} ≥ ρ_w,min = {rho_min}.": "[Bügel:Pl]: ρ_w = {rho} ≥ ρ_w,min = {rho_min}.",
    "Bügelgehalt": "Percentuale di [Bügel:pl]",
    "Das Rohr kippt mit dem α_D der Walzprofile – nach Vorgabe, nicht nachgeschlagen.":
        (
            "Per [Kippen:il], [Rohr:il] usa l’α_D dei [Profil:pl] laminati – per impostazione, non"
            " verificato [Norm:nel]."),
    (
        "Das Rundrohr gilt als warmgefertigt, Kurve a – nach Vorgabe, nicht nachgeschlagen. Für "
        "ein kaltgefertigtes Kurve c wählen."):
        (
            "[Rohr:Il] circolare è considerato finito a caldo, curva a – per impostazione, non "
            "verificato [Norm:nel]. Per [Rohr:un] formato a freddo scegliere la curva c."),
    (
        "Den Nettoquerschnitt nach (39) prüft das Werkzeug nicht: gerechnet wird der gezeichnete "
        "Querschnitt nach (38) – nach Vorgabe, nicht nachgeschlagen."):
        (
            "Lo strumento non controlla [Querschnitt:il] netta secondo (39): si calcola "
            "[Querschnitt:il] disegnata secondo (38) – per impostazione, non verificato "
            "[Norm:nel]."),
    (
        "Der wirksame Querschnitt entsteht in einem Schritt aus den Spannungen des "
        "Bruttoquerschnitts; je Blech fällt ein Streifen der gedrückten Zone weg, beim einseitig "
        "gehaltenen am freien Ende – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Querschnitt:Il] efficace si ottiene in un solo passo [Spannung:dai] "
            "[Querschnitt:del] lorda; in ogni [Blech:sg] cade una striscia [Druckzone:del], "
            "all’estremità libera per quella vincolata su un solo lato – per impostazione, non "
            "verificato [Norm:nel]."),
    "Deviationsmoment": "Prodotto d’inerzia",
    (
        "Die Biegespannung je Achse an der weitesten Faser, y und z als Hauptachsen – beim "
        "Rechteck M/W, bei einem anderen Querschnitt auf der sicheren Seite (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "[Spannung:Il] di [Biegung:sg] per [Achse:sg] alla fibra estrema, y e z come "
            "[Achse:pl] principali – M/W per il rettangolo, a favore di sicurezza per "
            "[Querschnitt:un] di altra forma (per impostazione, non verificato [Norm:nel])."),
    (
        "Die Klasse an der plastischen Nulllinie des Lastfalls – nach Vorgabe, nicht "
        "nachgeschlagen: die Norm sagt nicht, bei welcher Laststufe α gilt."):
        (
            "[Sorte:Il] [Nulllinie:al] plastico [Lastfall:del] – per impostazione, non verificato "
            "[Norm:nel]: [Norm:il] non dice a quale livello di [Last:sg] valga α."),
    (
        "Die Klasse je Lastfall aus diesen beiden Zuständen – nach Vorgabe, nicht nachgeschlagen: "
        "die Norm sagt nicht, bei welcher Laststufe α und ψ gelten."):
        (
            "[Sorte:Il] per [Lastfall:sg] da questi due stati – per impostazione, non verificato "
            "[Norm:nel]: [Norm:il] non dice a quale livello di [Last:sg] valgano α e ψ."),
    (
        "Die Kriechzahl φ ist eine Annahme, Vorgabe {KRIECHZAHL:g}: sie hängt von Feuchte, "
        "Abmessungen, Betonfestigkeit und dem Alter bei Belastung ab (SIA 262:2025, 3.1.2.5.1; "
        "3.1.2.6.2, (13)) – prüfen, ob sie zum Bauteil passt. Das Schwinden rechnet das Werkzeug "
        "nicht."):
        (
            "[Kriechzahl:Il] φ è [Annahme:un], valore predefinito {KRIECHZAHL:g}: dipende da "
            "umidità, dimensioni, [Druckfestigkeit:sg] [Beton:del] ed età all’applicazione "
            "[Last:del] (SIA 262:2025, 3.1.2.5.1; 3.1.2.6.2, (13)) – verificare che sia adatto "
            "[Bauteil:al]. Lo strumento non calcola [Schwinden:il]."),
    (
        "Die Lamellen liegen parallel zu y: k_h gilt für die Biegung um y, mit der Höhe in z – "
        "nach Vorgabe, nicht nachgeschlagen. k_sys nimmt das Werkzeug nicht."):
        (
            "Le lamelle sono parallele a y: k_h vale per [Biegung:il] attorno a y, con l’altezza "
            "in z – per impostazione, non verificato [Norm:nel]. Lo strumento non considera k_sys."),
    (
        "Die Stablänge in Figur 3 ist die Knicklänge; χ_D mindert in (62) und (63) den Widerstand "
        "um die starke Achse – nach Vorgabe, nicht nachgeschlagen."):
        (
            "La lunghezza [Stab:del] nella figura 3 è [Knicklänge:il]; in (62) e (63) χ_D riduce "
            "[Widerstand:il] attorno [Achse:al] forte – per impostazione, non verificato "
            "[Norm:nel]."),
    (
        "Die relative Schlankheit beim Knicken und beim Kippen mit f_c,0,k, f_m,k und E_0,05 aus "
        "Anhang B, ohne η_w; beim Brettschichtholz mindert k_h auch in (37) und (38) – nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "[Schlankheit:Il] relativa per [Knicken:il] e [Kippen:il] con f_c,0,k, f_m,k e E_0,05 "
            "dall’allegato B, senza η_w; per [Holz:il] lamellare incollato k_h riduce anche in "
            "(37) e (38) – per impostazione, non verificato [Norm:nel]."),
    (
        "Dieselbe Minderung für jedes Profil und jede Richtung, auch für die Normalkraft, und in "
        "den Klassen 3 und 4 statt der Vergleichsspannung – nach Vorgabe, nicht nachgeschlagen."):
        (
            "La stessa riduzione per ogni [Profil:sg] e ogni direzione, anche per "
            "[Normalkraft:il], e [Sorte:nei] 3 e 4 invece [Spannung:del] equivalente – per "
            "impostazione, non verificato [Norm:nel]."),
    "Druckdiagonale": "[Druckdiagonale:Sg]",
    "Druckwiderstand": "[Widerstand:Sg] a compressione",
    "Druckwiderstand bei M_Ed = 0": "[Widerstand:Sg] a compressione con M_Ed = 0",
    "Druckwiderstand bei gleichmässiger Dehnung":
        "[Widerstand:Sg] a compressione con [Dehnung:sg] uniforme",
    "Druckwiderstand der Blechverbunddecke, ohne Knicken":
        "[Widerstand:Sg] a compressione [Blechverbunddecke:del], senza [Knicken:sg]",
    "Druckwiderstand des Querschnitts": "[Widerstand:Sg] a compressione [Querschnitt:del]",
    "Druckwiderstand des Querschnitts, ohne Knicken":
        "[Widerstand:Sg] a compressione [Querschnitt:del], senza [Knicken:sg]",
    "Druckwiderstand des Verbundquerschnitts, ohne Knicken":
        "[Widerstand:Sg] a compressione [Querschnitt:del] mista, senza [Knicken:sg]",
    "Druckwiderstand, ohne Knicken": "[Widerstand:Sg] a compressione, senza [Knicken:sg]",
    "Druckzonenhöhe": "[Druckzonenhöhe:Sg]",
    "Duktilität": "[Duktilität:Sg]",
    "Duktilität – {analyse.name}": "[Duktilität:Sg] – {analyse.name}",
    "Duktilität – {nummer}. Lage": "[Duktilität:Sg] – strato {nummer}",
    "Dübel": "[Dübel:Pl]",
    "Dübelwiderstand": "[Widerstand:Sg] [Dübel:del]",
    "Ebene": "Stato deformativo",
    (
        "Ein Profil rechnet ganz mit der Fliessgrenze seines dicksten Blechs, Vollstahl und eine "
        "frei gezeichnete Fläche mit der ihrer kleinsten Breite – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "[Profil:Un] è calcolato interamente con [Fliessgrenze:il] della sua [Blech:sg] più "
            "spessa, l’acciaio pieno e una superficie disegnata liberamente con quello della loro "
            "larghezza minima – per impostazione, non verificato [Norm:nel]."),
    "Einlage {einlage_formatiert} mm {if_d_v_d_else} d/6 = {groesse_aus_si_d_mm} mm.":
        (
            "Elemento annegato {einlage_formatiert} mm {if_d_v_d_else} d/6 = {groesse_aus_si_d_mm}"
            " mm."),
    "Element": "Elemento",
    "Elemente": "Elementi",
    "Erfüllungsgrad Biegung und Normalkraft":
        "[Erfüllungsgrad:Sg], [Biegung:sg] e [Normalkraft:sg]",
    "Erfüllungsgrad Bügelgehalt": "[Erfüllungsgrad:Sg], percentuale di [Bügel:pl]",
    "Erfüllungsgrad Duktilität": "[Erfüllungsgrad:Sg], [Duktilität:sg]",
    "Erfüllungsgrad Knicken": "[Erfüllungsgrad:Sg], [Knicken:sg]",
    "Erfüllungsgrad Längsschub": "[Erfüllungsgrad:Sg], [Längsschub:sg]",
    "Erfüllungsgrad Querkraft": "[Erfüllungsgrad:Sg], [Querkraft:sg]",
    "Erfüllungsgrad Querkraft und Torsion": "[Erfüllungsgrad:Sg], [Querkraft:sg] e [Torsion:sg]",
    "Erfüllungsgrad Querkraft {richtung.beschriftung}":
        "[Erfüllungsgrad:Sg], [Querkraft:sg] {richtung.beschriftung}",
    "Erfüllungsgrad Teilung – {l.nummer}. Lage":
        "[Erfüllungsgrad:Sg], [Teilung:sg] – strato {l.nummer}",
    "Erfüllungsgrad Verdübelung": "[Erfüllungsgrad:Sg], [Verdübelung:sg]",
    "Erfüllungsgrad Verformung": "[Erfüllungsgrad:Sg], [Verformung:sg]",
    "Erfüllungsgrad lichter Abstand – {l.nummer}. Lage":
        "[Erfüllungsgrad:Sg], distanza libera – strato {l.nummer}",
    "Erfüllungsgrad sprödes Versagen": "[Erfüllungsgrad:Sg], [Bruch:sg] fragile",
    "Erfüllungsgrad {benennung} – {n}. Lage": "[Erfüllungsgrad:Sg], {benennung} – strato {n}",
    "Erfüllungsgrad {benennung} – {n}. Lage {r}":
        "[Erfüllungsgrad:Sg], {benennung} – strato {n} {r}",
    "Erfüllungsgrad {f.art} {richtung.beschriftung} – {f.fall} (keine Bewehrung)":
        "[Erfüllungsgrad:Sg], {f.art} {richtung.beschriftung} – {f.fall} ([Bewehrung:nessun])",
    "Erfüllungsgrad {grenze.thema}{ort.beschriftung}":
        "[Erfüllungsgrad:Sg], {grenze.thema}{ort.beschriftung}",
    "Erfüllungsgrad {richtung.beschriftung}": "[Erfüllungsgrad:Sg] {richtung.beschriftung}",
    "Erfüllungsgrad {self.BENENNUNG}": "[Erfüllungsgrad:Sg], {self.BENENNUNG}",
    "Erfüllungsgrad {self.BENENNUNG} – ganzer Querschnitt":
        "[Erfüllungsgrad:Sg], {self.BENENNUNG} – [Querschnitt:sg] intera",
    "Erfüllungsgrad {self.langname}": "[Erfüllungsgrad:Sg], {self.langname}",
    "Erhöht": "Accresciuta",
    "Feuchteklasse {self.feuchte.value} (Tabelle 3): {self.feuchte.erklaerung}":
        "[Feuchteklasse:Sg] {self.feuchte.value} (tabella 3): {self.feuchte.erklaerung}",
    "Feuchteklasse {werte.feuchte.value}": "[Feuchteklasse:Sg] {werte.feuchte.value}",
    (
        "Frei gezeichnet aus Baustahl: {namen}. Wie diese Flächen gehalten sind, weiss das "
        "Werkzeug nicht: wo sie gedrückt sind, liegen sie über Klasse 2, und der "
        "Verbundquerschnitt rechnet dort nicht plastisch. Querkraft tragen nur Profile."):
        (
            "Disegnato liberamente in [Baustahl:sg]: {namen}. Lo strumento non sa come sono "
            "vincolate queste superfici: dove sono compresse, superano [Sorte:il] 2, e lì "
            "[Querschnitt:il] mista non viene calcolata plasticamente. Solo [Profil:i] portano "
            "[Querkraft:il]."),
    (
        "Frei gezeichnet: {namen}. Wie diese Flächen gehalten sind, weiss das Werkzeug nicht: wo "
        "sie gedrückt sind, rechnet der Querschnitt höchstens elastisch, in Klasse 3, und ihr "
        "Beulen ist nicht geprüft. {schub_satz}"):
        (
            "Disegnato liberamente: {namen}. Lo strumento non sa come sono vincolate queste "
            "superfici: dove sono compresse, [Querschnitt:il] è calcolata al massimo "
            "elasticamente, in [Sorte:sg] 3, e il loro [Beulen:sg] non è verificato. {schub_satz}"),
    "Für (29) fehlt diesem Lastfall noch L_e, der Abstand der Momentennullpunkte.":
        (
            "Per (29) a questo [Lastfall:sg] manca ancora L_e, la distanza tra i punti di "
            "[Moment:sg] nullo."),
    "Für den Längsschub fehlt noch {ls.fehlt_in_worten} – {KACHEL}.":
        "Per [Längsschub:il] manca ancora {ls.fehlt_in_worten} – {KACHEL}.",
    "Für die Schlankheit L/d_p fehlt noch die Spannweite L – {KACHEL}.":
        "Per [Schlankheit:il] L/d_p manca ancora [Spannweite:il] L – {KACHEL}.",
    (
        "Gegen das lokale Beulen: {zeichen} = {wert:.1f}, höchstens {wie} = {grenze:.1f} mit ε = "
        "{s.eps:.3f} ({vs.REFERENZ_BEULEN})."):
        (
            "Contro [Beulen:il] locale: {zeichen} = {wert:.1f}, al massimo {wie} = {grenze:.1f} "
            "con ε = {s.eps:.3f} ({vs.REFERENZ_BEULEN})."),
    "Geneigte Spannglieder": "[Spannglied:Pl] inclinati",
    (
        "Gerissen: x = {erg_x:.1f} mm, z = {erg_hebelarm:.1f} mm, σ_s,adm = {erg_sigma_s_adm:.0f} "
        "N/mm² → M_s,adm = {erg_m_s_adm:.1f} kNm {if_v_erfuellt_else} M_Riss = "
        "{m_riss_groesse_si:.1f} kNm."):
        (
            "Fessurato: x = {erg_x:.1f} mm, z = {erg_hebelarm:.1f} mm, σ_s,adm = "
            "{erg_sigma_s_adm:.0f} N/mm² → M_s,adm = {erg_m_s_adm:.1f} kNm {if_v_erfuellt_else} "
            "M_Riss = {m_riss_groesse_si:.1f} kNm."),
    (
        "Gezogenster Betonpunkt: y = {ecke.punkt[0]:g} mm, z = {ecke.punkt[1]:g} mm "
        "({ecke.stoff.name})."):
        (
            "Punto [Beton:del] più teso: y = {ecke.punkt[0]:g} mm, z = {ecke.punkt[1]:g} mm "
            "({ecke.stoff.name})."),
    "Glied": "[Spannglied:Sg]",
    "Grenze": "Limite",
    "Grenze der bezogenen Druckzonenhöhe": "Limite [Druckzonenhöhe:del] relativa",
    "Grenze in (25)": "Limite in (25)",
    "Grenzen nach": "Limiti secondo",
    "Grösse": "Grandezza",
    "Grösste aufnehmbare Druckkraft": "[Druckkraft:Sg] massima sopportabile",
    "Grösste aufnehmbare Druckkraft ({richtung.beschriftung})":
        "[Druckkraft:Sg] massima sopportabile ({richtung.beschriftung})",
    "Grösste aufnehmbare Zugkraft": "[Zugkraft:Sg] massima sopportabile",
    "Grösste aufnehmbare Zugkraft ({richtung.beschriftung})":
        "[Zugkraft:Sg] massima sopportabile ({richtung.beschriftung})",
    "Grösster Achsabstand – {n}. Lage": "[Teilung:Sg] massimo – strato {n}",
    "Grösster negativer Momentenwiderstand ({richtung.beschriftung})":
        "[Moment:Sg] resistente negativo massimo ({richtung.beschriftung})",
    "Grösster positiver Momentenwiderstand ({richtung.beschriftung})":
        "[Moment:Sg] resistente positivo massimo ({richtung.beschriftung})",
    "Handrechnung mit Bemessungswerten": "[Handrechnung:Sg] con [Bemessungswert:i]",
    "Hoch": "Elevata",
    "Höhenbeiwert des Brettschichtholzes": "Coefficiente di altezza [Holz:del] lamellare incollato",
    (
        "In Klasse 4 zählt der ganze Druckgurt, obwohl Anhang B.5 nur die mitwirkenden Teile "
        "zulässt: ohne die übrigen wäre sein Trägheitsradius grösser – eine Vereinfachung auf der "
        "sicheren Seite."):
        (
            "In [Sorte:sg] 4 conta tutta [Flansch:il] compressa, benché l’allegato B.5 ammetta "
            "solo le parti collaboranti: senza le altre il suo raggio d’inerzia sarebbe maggiore –"
            " una semplificazione a favore di sicurezza."),
    "Je Richtung gegen V_Rd der Profile.": "Per direzione rispetto a V_Rd [Profil:dei].",
    "Keine Bewehrung in {self.richtung.beschriftung} → Widerstand 0, nicht erfüllt.":
        (
            "[Bewehrung:Nessun] in {self.richtung.beschriftung} → [Widerstand:sg] 0, non "
            "soddisfatto."),
    "Keine Zugbewehrung unter x = h/2 → Eckpunkt x = h/2 entfällt.":
        "[Zugbewehrung:Nessun] sotto x = h/2 → il vertice x = h/2 decade.",
    "Kennzahlen": "Indicatori",
    "Kippen": "[Kippen:Sg]",
    "Kippen eines Holzträgers": "[Kippen:Sg] di [Träger:un] in [Holz:sg]",
    "Kipplänge": "[Kipplänge:Sg]",
    "Klasse": "[Sorte:Sg]",
    "Klasse {x.klasse}, ohne Moment.": "[Sorte:Sg] {x.klasse}, senza [Moment:sg].",
    "Klasse {x.klasse}, {if_vier_else}, bei N_Ed = {x_n:.1f} kN.":
        "[Sorte:Sg] {x.klasse}, {if_vier_else}, con N_Ed = {x_n:.1f} kN.",
    "Klasse {x.klasse}: schon N_Ed allein überschreitet den Widerstand.":
        "[Sorte:Sg] {x.klasse}: già N_Ed da solo supera [Widerstand:il].",
    "Klasse {x.klasse}: schon N_Ed allein überschreitet {if_vier_else}.":
        "[Sorte:Sg] {x.klasse}: già N_Ed da solo supera {if_vier_else}.",
    "Kleinster Verdübelungsgrad": "Grado di [Verdübelung:sg] minimo",
    "Kleinster lichter Abstand – {n}. Lage": "Distanza libera minima – strato {n}",
    "Knicken": "[Knicken:Sg]",
    "Knicken und Kippen": "[Knicken:Sg] e [Kippen:sg]",
    "Knicken – {fall.name}": "[Knicken:Sg] – {fall.name}",
    "Knicken – {fall.name}, {fall.richtung.beschriftung}":
        "[Knicken:Sg] – {fall.name}, {fall.richtung.beschriftung}",
    "Knickwiderstand": "[Widerstand:Sg] [Knicken:al]",
    "Konstruktive Regeln": "Regole costruttive",
    "Kopfbolzendübel": "Pioli con testa",
    "Kriechzahl": "[Kriechzahl:Sg]",
    (
        "Kürzester Abstand (normiert) a = {abstand:.3f}; nächster Punkt N = {_in_stelle_geo}, M = "
        "{_in_stelle_geo_moment}."):
        (
            "Distanza minima (normalizzata) a = {abstand:.3f}; punto più vicino N = "
            "{_in_stelle_geo}, M = {_in_stelle_geo_moment}."),
    (
        "L/d_p liegt über {bd.SCHLANKHEIT:g}: die Durchbiegung ist zu rechnen (5.4.4.2) – das "
        "Werkzeug rechnet sie für die Decke noch nicht."):
        (
            "L/d_p supera {bd.SCHLANKHEIT:g}: [Durchbiegung:il] va calcolata (5.4.4.2) – lo "
            "strumento non la calcola ancora per [Decke:il]."),
    "Lastfall «{fall.name}»": "[Lastfall:Sg] «{fall.name}»",
    "Lichter Abstand": "Distanza libera",
    "Lichter Abstand – {n}. Lage": "Distanza libera – strato {n}",
    "Länge der Stütze": "Lunghezza [Stütze:del]",
    "Längsschub": "[Längsschub:Sg]",
    "Längsschubwiderstand": "[Widerstand:Sg] [Längsschub:al]",
    "Längsschubwiderstand nach der m-k-Methode":
        "[Widerstand:Sg] [Längsschub:al] secondo [Verfahren:il] m-k",
    "Längszugkraft": "[Zugkraft:Sg] longitudinale",
    "Längszugkraft aus Querkraft und Torsion – {f.name}":
        "[Zugkraft:Sg] longitudinale da [Querkraft:sg] e [Torsion:sg] – {f.name}",
    "M-N-Nachweis {richtung.beschriftung} – {querschnitt.name}":
        "[Nachweis:Sg] M-N {richtung.beschriftung} – {querschnitt.name}",
    "M_Rd bei N = 0 gegen das Rissmoment.": "M_Rd con N = 0 rispetto [Rissmoment:al].",
    "Massgebend {w.name}, α = {r.alpha}°.{glieder}":
        "Determinante {w.name}, α = {r.alpha}°.{glieder}",
    (
        "Mit Querkraft in y und in z zählt τ_d = √(τ_y² + τ_z²), als lägen die beiden grössten "
        "Schubspannungen an derselben Stelle – nach Vorgabe, nicht nachgeschlagen."):
        (
            "Con [Querkraft:sg] in y e in z vale τ_d = √(τ_y² + τ_z²), come se le due "
            "[Schubspannung:pl] massime si trovassero nello stesso punto – per impostazione, non "
            "verificato [Norm:nel]."),
    "Mit mehreren Baustählen λ̄_K = √(Σ f_y A/N_cr) – nach Vorgabe, nicht nachgeschlagen.":
        (
            "Con più [Baustahl:pl], λ̄_K = √(Σ f_y A/N_cr) – per impostazione, non verificato "
            "[Norm:nel]."),
    (
        "Mit ω < 1 gilt (50) im Stab; den Querschnitt am Stabende mit dem grössten Moment weist "
        "die Tragsicherheit nach – dafür einen Lastfall mit N_Ed und diesem Moment anlegen."):
        (
            "Con ω < 1 vale (50) [Stab:nel]; [Querschnitt:il] all’estremità [Stab:del] con "
            "[Moment:il] massimo rientra [Nachweis:nel] di [Tragsicherheit:sg] – a tal fine creare"
            " [Lastfall:un] con N_Ed e questo [Moment:sg]."),
    "Moment der Längszugkraft um y – {f.name}":
        "[Moment:Sg] [Zugkraft:del] longitudinale attorno a y – {f.name}",
    "Moment der Längszugkraft um z – {f.name}":
        "[Moment:Sg] [Zugkraft:del] longitudinale attorno a z – {f.name}",
    "Moment konstant": "[Moment:Sg] costante",
    "Moment nach Theorie 2. Ordnung": "[Moment:Sg] del secondo ordine",
    "Momentenwiderstand": "[Moment:Sg] resistente",
    "Momentenwiderstand bei N = 0, negativ ({richtung.beschriftung})":
        "[Moment:Sg] resistente con N = 0, negativo ({richtung.beschriftung})",
    "Momentenwiderstand bei N = 0, positiv ({richtung.beschriftung})":
        "[Moment:Sg] resistente con N = 0, positivo ({richtung.beschriftung})",
    "Momentenwiderstand bei N = 0, {seite.beschriftung}":
        "[Moment:Sg] resistente con N = 0, {seite.beschriftung}",
    "Momentenwiderstand bei N_Ed ({richtung.beschriftung}) – {k.name}":
        "[Moment:Sg] resistente con N_Ed ({richtung.beschriftung}) – {k.name}",
    "Momentenwiderstand bei N_Ed = 0": "[Moment:Sg] resistente con N_Ed = 0",
    "Momentenwiderstand bei N_Ed = 0, Zug oben":
        "[Moment:Sg] resistente con N_Ed = 0, trazione in alto",
    "Momentenwiderstand bei N_Ed = 0, Zug unten":
        "[Moment:Sg] resistente con N_Ed = 0, trazione in basso",
    "Momentenwiderstand bei N_Ed = 0, {seite.beschriftung}":
        "[Moment:Sg] resistente con N_Ed = 0, {seite.beschriftung}",
    "Momentenwiderstand bei N_Ed = {n_ed:.1f} kN":
        "[Moment:Sg] resistente con N_Ed = {n_ed:.1f} kN",
    "Momentenwiderstand, Zug oben": "[Moment:Sg] resistente, trazione in alto",
    "Momentenwiderstand, Zug unten": "[Moment:Sg] resistente, trazione in basso",
    "N_Ed = 0 – wie im Nachweis der Duktilität":
        "N_Ed = 0 – come [Nachweis:nel] di [Duktilität:sg]",
    "N_Ed = 0, M_Ed = 0 – das Kleinere beider Seiten":
        "N_Ed = 0, M_Ed = 0 – il minore dei due lati",
    "N_Ed = 0, M_Ed = M_Rd – das Kleinere beider Seiten":
        "N_Ed = 0, M_Ed = M_Rd – il minore dei due lati",
    "N_Ed = 0, günstigste Neigung – das Kleinere beider Seiten":
        "N_Ed = 0, inclinazione più favorevole – il minore dei due lati",
    (
        "N_Ed = {fall_n_ed_formatiert_kn} kN: keine Gleichgewichtslage → knickt. "
        "N_{self.widerstand.index} = grösste Druckkraft, bei der der Stab steht."):
        (
            "N_Ed = {fall_n_ed_formatiert_kn} kN: nessuna posizione di [Gleichgewicht:sg] → si "
            "instabilizza. N_{self.widerstand.index} = massima [Druckkraft:sg] alla quale "
            "[Stab:il] resta stabile."),
    "N_Ed jenseits der reinen Normalkraft.": "N_Ed oltre [Normalkraft:il] puro.",
    (
        "Nicht gedrückt: die Stütze knickt nicht. Biegung allein weist die Tragsicherheit je "
        "Lastfall nach."):
        (
            "Non compresso: [Stütze:il] non si instabilizza. [Nachweis:Il] di [Tragsicherheit:sg] "
            "copre [Biegung:il] da sola per ogni [Lastfall:sg]."),
    "Normal": "Normale",
    "Normalkraft konstant": "[Normalkraft:Sg] costante",
    "Normalkraftwiderstand": "[Normalkraftwiderstand:Sg]",
    "Ohne Bewehrung {richtung.beschriftung} – {querschnitt.name}":
        "Senza [Bewehrung:sg] {richtung.beschriftung} – {querschnitt.name}",
    "Plastisch": "Plastico",
    "Plastisch, Klasse {x.klasse}, bei N_Ed = {x_n:.1f} kN.":
        "Plastico, [Sorte:sg] {x.klasse}, con N_Ed = {x_n:.1f} kN.",
    "Plastischer Momentenwiderstand": "[Moment:Sg] resistente plastico",
    "Plastischer Momentenwiderstand bei N = 0, {seite.beschriftung}":
        "[Moment:Sg] resistente plastico con N = 0, {seite.beschriftung}",
    "Profilblech": "[Blech:Sg] grecata",
    "Punkt": "Punto",
    "Querkraft": "[Querkraft:Sg]",
    "Querkraft in {r}: je Profil": "[Querkraft:Sg] in {r}: per [Profil:sg]",
    "Querkraft und Torsion": "[Querkraft:Sg] e [Torsion:sg]",
    "Querkraft und Torsion – {analyse.name}": "[Querkraft:Sg] e [Torsion:sg] – {analyse.name}",
    "Querkraft – {self.richtung.beschriftung}": "[Querkraft:Sg] – {self.richtung.beschriftung}",
    "Querkraftwiderstand": "[Querkraftwiderstand:Sg]",
    "Querkraftwiderstand der Decke über ihre Breite b":
        "[Querkraftwiderstand:Sg] [Decke:del] sulla sua larghezza b",
    "Querkraftwiderstand in y": "[Querkraftwiderstand:Sg] in y",
    "Querkraftwiderstand in z": "[Querkraftwiderstand:Sg] in z",
    "Querkraftwiderstand in {r}": "[Querkraftwiderstand:Sg] in {r}",
    "Querkraftwiderstand in {r}, Stahl allein": "[Querkraftwiderstand:Sg] in {r}, solo acciaio",
    "Querkraftwiderstand in {r}, alle Profile zusammen":
        "[Querkraftwiderstand:Sg] in {r}, tutti [Profil:i] insieme",
    "Querkraftwiderstand in {r}, allein": "[Querkraftwiderstand:Sg] in {r}, da solo",
    "Querkraftwiderstand mit Bügeln": "[Querkraftwiderstand:Sg] con [Bügel:pl]",
    "Querkraftwiderstand mit Bügeln bei der günstigsten Neigung, N_Ed = 0":
        "[Querkraftwiderstand:Sg] con [Bügel:pl] all’inclinazione più favorevole, N_Ed = 0",
    "Querkraftwiderstand ohne Bügel bei M_Ed = 0 und N_Ed = 0":
        "[Querkraftwiderstand:Sg] senza [Bügel:pl] con M_Ed = 0 e N_Ed = 0",
    "Querkraftwiderstand ohne Bügel bei M_Ed = M_Rd und N_Ed = 0":
        "[Querkraftwiderstand:Sg] senza [Bügel:pl] con M_Ed = M_Rd e N_Ed = 0",
    "Querkraftwiderstand ohne Bügel, grösster":
        "[Querkraftwiderstand:Sg] senza [Bügel:pl], massima",
    "Querkraftwiderstand ohne Bügel, kleinster bei elastischer Bewehrung":
        "[Querkraftwiderstand:Sg] senza [Bügel:pl], minima con [Bewehrung:sg] elastica",
    "Querkraftwiderstand {richtung.beschriftung} – {f.name}":
        "[Querkraftwiderstand:Sg] {richtung.beschriftung} – {f.name}",
    "Querkraftwiderstand{zug}": "[Querkraftwiderstand:Sg]{zug}",
    "Querschnittsanalyse «{self.analyse.name}»": "[Querschnittsanalyse:Sg] «{self.analyse.name}»",
    "Querschnittsklasse": "[Sorte:Sg] [Querschnitt:del]",
    "Querschnittsklasse bei Biegung, {seite.beschriftung}":
        "[Sorte:Sg] [Querschnitt:del] a [Biegung:sg], {seite.beschriftung}",
    "Querschnittsklasse bei Druck": "[Sorte:Sg] [Querschnitt:del] a compressione",
    "Querschnittsklasse – massgebend {wer}": "[Sorte:Sg] [Querschnitt:del] – determinante: {wer}",
    "Querschnittsklasse, Druck": "[Sorte:Sg] [Querschnitt:del], compressione",
    (
        "Rechenwahl für N_Rd(M_Ed = N_Ed·e_tot), ohne Handrechnung; Vorgabe "
        "{WIDERSTAND.arten.vorgabe.kurz}, {WIDERSTAND.saetze.vorgabe.kurz}"):
        (
            "Opzioni di [Berechnung:sg] per N_Rd(M_Ed = N_Ed·e_tot), senza [Handrechnung:sg]; "
            "predefinito {WIDERSTAND.arten.vorgabe.kurz}, {WIDERSTAND.saetze.vorgabe.kurz}"),
    "Reine Normalkraft": "[Normalkraft:Sg] puro",
    "Reine Normalkraft.": "[Normalkraft:Sg] puro.",
    "Reine Normalkraft: gegen die gleichmässige Dehnung.":
        "[Normalkraft:Sg] puro: rispetto [Dehnung:al] uniforme.",
    "Rippenabstand": "Passo [Rippe:dei]",
    "Riss": "[Riss:Sg]",
    "Risse: Häufige Lastfälle": "[Riss:Pl]: [Lastfall:pl] frequenti",
    "Risse: Quasi-ständige Lastfälle": "[Riss:Pl]: [Lastfall:pl] quasi permanenti",
    "Risse: Zwängung Biegung": "[Riss:Pl]: [Zwängung:sg], [Biegung:sg]",
    "Risse: Zwängung Normalkraft": "[Riss:Pl]: [Zwängung:sg], [Normalkraft:sg]",
    "Rissnormalkraft": "[Normalkraft:Sg] di fessurazione",
    "Schiefstellung": "Inclinazione",
    "Schlankheit": "[Schlankheit:Sg]",
    "Schlankheit der Decke": "[Schlankheit:Sg] [Decke:del]",
    (
        "Schlankheit um {achse}: λ_K = L_K/i = {k.schlankheit:.0f}, über 200. Ein Haupttragelement"
        " sollte in der Regel nicht so schlank sein, Verbände und Nebentragelemente nicht über 250"
        " ({st.REFERENZ_SCHLANKHEIT})."):
        (
            "[Schlankheit:Sg] attorno a {achse}: λ_K = L_K/i = {k.schlankheit:.0f}, oltre 200. Un "
            "elemento portante principale di regola non dovrebbe essere così snello, i controventi"
            " e gli elementi portanti secondari non oltre 250 ({st.REFERENZ_SCHLANKHEIT})."),
    "Schub": "[Schub:Sg]",
    "Schub aus Querkraft": "[Schub:Sg] dovuto [Querkraft:al]",
    "Schub aus Querkraft im Holz": "[Schub:Sg] dovuto [Querkraft:al] [Holz:nel]",
    "Schub aus Torsion": "[Schub:Sg] dovuto [Torsion:al]",
    "Schub aus Torsion im Holz": "[Schub:Sg] dovuto [Torsion:al] [Holz:nel]",
    "Schub und Torsion": "[Schub:Sg] e [Torsion:sg]",
    "Schubfestigkeit im Lastfall": "[Scherfestigkeit:Sg] [Lastfall:nel]",
    "Schubfluss im {s.name}, {f.name}": "[Schubfluss:Sg] in {s.name}, {f.name}",
    "Schubfläche für eine Querkraft in {r}": "Area di [Schub:sg] per [Querkraft:un] in {r}",
    "Schublänge": "[Spannweite:Sg] di [Schub:sg]",
    "Schubspannung aus Querkraft, bis (25) aufgeht":
        "[Schubspannung:Sg] dovuta [Querkraft:al], finché (25) è soddisfatta",
    "Schubspannung aus Torsion": "[Schubspannung:Sg] dovuta [Torsion:al]",
    "Schubspannung aus V_{r}": "[Schubspannung:Sg] dovuta a V_{r}",
    "Schubspannung aus V_{r}, nach Jourawski":
        "[Schubspannung:Sg] dovuta a V_{r}, secondo Jourawski",
    "Schubspannung aus beiden Querkräften": "[Schubspannung:Sg] dovuta a entrambe [Querkraft:i]",
    "Schubspannung im {s.name}, {f.name}": "[Schubspannung:Sg] in {s.name}, {f.name}",
    "Schubspannung über b_i": "[Schubspannung:Sg] su b_i",
    "Schubwiderstand eines Kopfbolzendübels": "[Widerstand:Sg] a [Schub:sg] di un piolo con testa",
    (
        "Schubwände bei der günstigsten Neigung, allein und mit N_Ed = 0 – bis die erste Wand "
        "ihren Widerstand erreicht"):
        (
            "[Schubwand:Pl] all’inclinazione più favorevole, da sole e con N_Ed = 0 – finché la "
            "prima [Wand:sg] raggiunge la sua [Widerstand:sg]"),
    "Seite": "Lato",
    "Spannstahl {staehle} in der Zugzone – die Regel gilt für Betonstahl der Klassen B und C":
        (
            "[Spannstahl:Sg] {staehle} nella zona tesa – la regola vale per [Betonstahl:il] delle "
            "[Sorte:pl] B e C"),
    "Spannweite": "[Spannweite:Sg]",
    "Sprödes Versagen": "[Bruch:Sg] fragile",
    "Sprödes Versagen unter Zug": "[Bruch:Sg] fragile a trazione",
    "Sprödes Versagen {richtung.beschriftung} – {querschnitt.name}":
        "[Bruch:Sg] fragile {richtung.beschriftung} – {querschnitt.name}",
    "Sprödes Versagen – {analyse.name}": "[Bruch:Sg] fragile – {analyse.name}",
    "Sprödes Versagen – {nummer}. Lage {r}": "[Bruch:Sg] fragile – strato {nummer} {r}",
    "Sprödes Versagen – {self.richtung.beschriftung}":
        "[Bruch:Sg] fragile – {self.richtung.beschriftung}",
    (
        "Stabil nach {len_gg_schritte} Durchläufen: e_0d + e_1d + e_2d = {erg_e_0d:.1f} + "
        "{erg_e_1d:.1f} + {erg_e_2d:.1f} mm → M_Ed,II = {erg_m_ges:.1f} kNm, M_{idx} = "
        "{erg_m_rd:.1f} kNm. {grenze}"):
        (
            "Stabile dopo {len_gg_schritte} iterazioni: e_0d + e_1d + e_2d = {erg_e_0d:.1f} + "
            "{erg_e_1d:.1f} + {erg_e_2d:.1f} mm → M_Ed,II = {erg_m_ges:.1f} kNm, M_{idx} = "
            "{erg_m_rd:.1f} kNm. {grenze}"),
    (
        "Stahl fliesst (ε_s = {erg_eps_s:.2f} ‰ > ε_y = {erg_eps_y:.2f} ‰): ε_s {zeichen} ε_s,adm "
        "= {erg_eps_s_adm:.2f} ‰."):
        (
            "L’acciaio snerva (ε_s = {erg_eps_s:.2f} ‰ > ε_y = {erg_eps_y:.2f} ‰): ε_s {zeichen} "
            "ε_s,adm = {erg_eps_s_adm:.2f} ‰."),
    "Stahldichte {STAHLDICHTE:g} kg/m³ – Längsbewehrung, ohne Bügel":
        (
            "Massa volumica dell’acciaio {STAHLDICHTE:g} kg/m³ – [Längsbewehrung:sg], senza "
            "[Bügel:pl]"),
    "Stahlquerschnitt": "[Querschnitt:Sg] in acciaio",
    "Stahlspannung": "[Spannung:Sg] nell’acciaio",
    "Stahlspannung aus Rissbreite": "[Spannung:Sg] nell’acciaio in base [Rissbreite:al]",
    "Stahlspannung gegen Fliessen": "[Spannung:Sg] nell’acciaio rispetto allo snervamento",
    "Stahlspannung unter {g.einwirkung} Einwirkung{ort.titelzusatz}":
        "[Spannung:Sg] nell’acciaio sotto [Einwirkung:sg] {g.einwirkung}{ort.titelzusatz}",
    "Stahlspannung unter {grenze.einwirkung} Einwirkung{ort.beschriftung} – {ort.name}":
        (
            "[Spannung:Sg] nell’acciaio sotto [Einwirkung:sg] "
            "{grenze.einwirkung}{ort.beschriftung} – {ort.name}"),
    "Ständiger Anteil der Normalkraft": "Quota permanente [Normalkraft:del]",
    "Tabelle": "Tabella",
    "Teil": "Parte",
    "Teilung – {n}. Lage": "[Teilung:Sg] – strato {n}",
    "Teilverdübelt": "[Verdübelung:Sg] parziale",
    "Torsionswiderstand": "[Widerstand:Sg] [Torsion:al]",
    "Torsionswiderstand, allein": "[Widerstand:Sg] [Torsion:al], da sola",
    "Torsionswiderstandsmoment des Rechtecks":
        "[Widerstandsmoment:Sg] a [Torsion:sg] del rettangolo",
    "Trägheitsmoment um y": "[Trägheitsmoment:Sg] attorno a y",
    "Trägheitsmoment um z": "[Trägheitsmoment:Sg] attorno a z",
    "V_L,Rd nach der m-k-Methode (28).": "V_L,Rd secondo [Verfahren:il] m-k (28).",
    "V_Rd nach (26) über b = {self.kennzahlen.form.breite:g} mm.":
        "V_Rd secondo (26) su b = {self.kennzahlen.form.breite:g} mm.",
    "Verbund": "[Verbund:Sg]",
    "Verbundquerschnitt": "[Querschnitt:Sg] mista",
    "Verbundstütze": "[Verbundstütze:Sg]",
    "Verdübelung": "[Verdübelung:Sg]",
    "Verdübelungsgrad": "Grado di [Verdübelung:sg]",
    "Verformung – {fall.name}": "[Verformung:Sg] – {fall.name}",
    "Verformung – {querschnitt.name}": "[Verformung:Sg] – {querschnitt.name}",
    "Vergrösserungsfaktor": "Fattore di amplificazione",
    "Vergrösserungsfaktor der Durchbiegung": "Fattore di amplificazione [Durchbiegung:del]",
    "Verhältnis der Endmomente": "Rapporto [Moment:dei] d’estremità",
    "Verlangter Verdübelungsgrad": "Grado di [Verdübelung:sg] richiesto",
    "Versagen des Dübels": "[Bruch:Sg] [Dübel:del]",
    (
        "Vollstahl hat keine Bleche, die beulen: {voll} {n:zählt|zählen} in Klasse 1 und "
        "{n:trägt|tragen} die Querkraft mit dem ganzen Querschnitt, A_v = A – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "L’acciaio pieno non ha [Blech:pl] che si imbozzano: {voll} {n:rientra|rientrano} "
            "[Sorte:nel] 1 e {n:porta|portano} [Querkraft:il] con [Querschnitt:il] intera, A_v = A"
            " – per impostazione, non verificato [Norm:nel]."),
    "Werte": "Valori",
    "Widerstand": "[Widerstand:Sg]",
    "Widerstand nach (25)": "[Widerstand:Sg] secondo (25)",
    "Widerstandsmoment": "[Widerstandsmoment:Sg]",
    "Widerstandsmoment um {a}": "[Widerstandsmoment:Sg] attorno a {a}",
    "Widerstandsmoment um {a}, bis zur weitesten Faser":
        "[Widerstandsmoment:Sg] attorno a {a}, fino alla fibra più lontana",
    "Zugwiderstand": "[Widerstand:Sg] a trazione",
    "Zugwiderstand bei M_Ed = 0": "[Widerstand:Sg] a trazione con M_Ed = 0",
    "Zugwiderstand bei gleichmässiger Dehnung":
        "[Widerstand:Sg] a trazione con [Dehnung:sg] uniforme",
    "Zugwiderstand der Blechverbunddecke": "[Widerstand:Sg] a trazione [Blechverbunddecke:del]",
    "Zugwiderstand des Querschnitts": "[Widerstand:Sg] a trazione [Querschnitt:del]",
    "Zugwiderstand des Verbundquerschnitts": "[Widerstand:Sg] a trazione [Querschnitt:del] mista",
    "Zwängung auf Biegung": "[Zwängung:Sg] a [Biegung:sg]",
    "am Schnitt mit dem grössten S/b, {klasse}": "[Schnitt:nel] con S/b massimo, {klasse}",
    "am gezeichneten Querschnitt": "[Querschnitt:sul] disegnata",
    "am gezeichneten Querschnitt, {klasse}": "[Querschnitt:sul] disegnata, {klasse}",
    "am wirksamen Querschnitt": "[Querschnitt:sul] efficace",
    "bis {bd.SCHLANKHEIT:g} muss die Durchbiegung nicht gerechnet werden":
        "fino a {bd.SCHLANKHEIT:g} non occorre calcolare [Durchbiegung:il]",
    (
        "d_p = {f.d_p:.1f} mm liegt über {bd.D_P_BIS:g} mm: dann gelten für die Querkraft die "
        "Regeln der SIA 262 (5.4.3.3), und die rechnet das Werkzeug für die Decke noch nicht."):
        (
            "d_p = {f.d_p:.1f} mm supera {bd.D_P_BIS:g} mm: per [Querkraft:il] valgono allora le "
            "regole della SIA 262 (5.4.3.3), che lo strumento non calcola ancora per [Decke:il]."),
    (
        "d_p über {bd.D_P_BIS:g} mm: für die Querkraft gilt SIA 262, das rechnet das Werkzeug für "
        "die Decke noch nicht."):
        (
            "d_p oltre {bd.D_P_BIS:g} mm: per [Querkraft:il] vale la SIA 262, che lo strumento non"
            " calcola ancora per [Decke:il]."),
    "das ungünstigste gedrückte Blech": "[Blech:il] compressa più sfavorevole",
    "der kleinere aus Betonstauchung und Versagen des Dübels":
        "la minore tra lo schiacciamento [Beton:del] e [Bruch:il] [Dübel:del]",
    (
        "e_2d immer {VERFORMUNG.arten.vorgabe.kurz}; φ und Werte nach Wahl, Vorgabe "
        "{VERFORMUNG.saetze.vorgabe.mit_kennwerten}"):
        (
            "e_2d sempre {VERFORMUNG.arten.vorgabe.kurz}; φ e valori a scelta, predefinito "
            "{VERFORMUNG.saetze.vorgabe.mit_kennwerten}"),
    "ganzer Querschnitt": "[Querschnitt:sg] intera",
    "gedrückt": "compresso",
    "grösste Druckkraft": "[Druckkraft:sg] massima",
    "grösste Druckkraft mit Gleichgewichtslage":
        "[Druckkraft:sg] massima con posizione di [Gleichgewicht:sg]",
    "grösste Zugkraft": "[Zugkraft:sg] massima",
    "in der Mitte der langen Seite, {klasse}": "al centro del lato lungo, {klasse}",
    (
        "je Material nach Rechenwahl; Vorgabe {VORGABE.saetze.vorgabe.mit_kennwerten}, "
        "{VORGABE.arten.vorgabe.kurz}"):
        (
            "per [Material:sg] secondo le opzioni di [Berechnung:sg]; predefinito "
            "{VORGABE.saetze.vorgabe.mit_kennwerten}, {VORGABE.arten.vorgabe.kurz}"),
    "je Profil allein, zusammen – der Stahl allein":
        "per [Profil:sg] da solo, insieme – il solo acciaio",
    "je Profil allein, zusammen – ohne freie Flächen":
        "per [Profil:sg] da solo, insieme – senza superfici libere",
    "je Stahl aus seinem f_yd": "per acciaio dal suo f_yd",
    (
        "je Wahl, nur {Rechenart.PARABEL.kurz} → E_c,eff = E_cd / (1 + φ) in der Verformung, E_cm "
        "/ (1 + φ) im Widerstand"):
        (
            "a scelta, solo {Rechenart.PARABEL.kurz} → E_c,eff = E_cd / (1 + φ) [Verformung:nel], "
            "E_cm / (1 + φ) [Widerstand:nel]"),
    "kürzester Abstand": "distanza minima",
    "nach Rechenwahl → E_c,eff = E_cm / (1 + φ), nur {Rechenart.PARABEL.kurz}":
        (
            "secondo le opzioni di [Berechnung:sg] → E_c,eff = E_cm / (1 + φ), solo "
            "{Rechenart.PARABEL.kurz}"),
    "ohne Kippen – plastisch, elastisch oder wirksam nach der Klasse{nachsatz}":
        "senza [Kippen:sg] – plastico, elastico o efficace secondo [Sorte:il]{nachsatz}",
    "ohne Knicken, in Klasse 4 am wirksamen Querschnitt{nachsatz}":
        "senza [Knicken:sg], [Sorte:nel] 4 [Querschnitt:sul] efficace{nachsatz}",
    "ohne Knicken, {klasse}": "senza [Knicken:sg], {klasse}",
    "ohne Normalkraft": "senza [Normalkraft:sg]",
    "plastisch, mit dem Blech": "plastico, con [Blech:il]",
    "plastisch, ohne Knicken – null, wo ein Blech über Klasse 2 liegt":
        "plastico, senza [Knicken:sg] – nullo se [Blech:un] supera [Sorte:il] 2",
    "plastisch, ohne das Blech (5.4.3.2)": "plastico, senza [Blech:il] (5.4.3.2)",
    "plastisch, volle Verdübelung, ohne Kippen – null, wo er so nicht gilt":
        "plastico, [Verdübelung:sg] completa, senza [Kippen:sg] – nullo dove non vale così",
    "sprödes Versagen": "[Bruch:sg] fragile",
    "sprödes Versagen unter Zug": "[Bruch:sg] fragile a trazione",
    "verformtes System: e_0d + e_1d + e_2d, iteriert über die Krümmung":
        "sistema deformato: e_0d + e_1d + e_2d, iterato [Krümmung:sul]",
    (
        "w ist mit der Steifigkeit E_cm ermittelt, also mit γ_cE = 1.0 (SIA 262:2025, 4.2.1.16). "
        "Grenzwert w_max = L/{GRENZE:g} nach SIA 260:2013, Anhang A, Tabelle 3: unter häufiger "
        "Last, für Funktionstüchtigkeit und Komfort. Die Tabelle meint dort nur einen Teil der "
        "Durchbiegung, was nach dem Einbau dazukommt oder was die veränderlichen Lasten bewirken; "
        "gehalten wird die ganze samt Kriechen, das liegt sicher. Welches Kriterium gilt, legt das"
        " Projekt fest (SIA 262:2025, 4.4.3.2.1)."):
        (
            "w è determinato con [Steifigkeit:il] E_cm, quindi con γ_cE = 1.0 (SIA 262:2025, "
            "4.2.1.16). Valore limite w_max = L/{GRENZE:g} secondo SIA 260:2013, allegato A, "
            "tabella 3: sotto [Last:sg] frequente, per la funzionalità e il comfort. La tabella "
            "intende lì solo una parte [Durchbiegung:del], quanto si aggiunge dopo la posa o "
            "quanto provocano [Last:i] variabili; si limita quella totale, compresa [Kriechen:il],"
            " il che è a favore della sicurezza. Quale criterio valga lo stabilisce [Projekt:il] "
            "(SIA 262:2025, 4.4.3.2.1)."),
    "zwischen Blech und Beton, über die ganze Breite b":
        "tra [Blech:sg] e [Beton:sg], su tutta la larghezza b",
    (
        "{_namen_analyse}: im Gleichgewicht mit ihrer Kraft gerechnet. Wie weit ihre Spannung "
        "dabei zunimmt, prüft das Werkzeug noch nicht – mitzählen darf der Spannstahl, solange "
        "sein Zuwachs unter der zulässigen Stahlspannung und σ_p unter f_pd bleibt "
        "({REFERENZ_SPANNSTAHL})."):
        (
            "{_namen_analyse}: calcolati in [Gleichgewicht:sg] con la loro forza. Lo strumento non"
            " controlla ancora di quanto aumenti la loro [Spannung:sg] – [Spannstahl:il] può "
            "essere considerato finché il suo incremento resta sotto [Spannung:il] ammissibile "
            "dell’acciaio e σ_p sotto f_pd ({REFERENZ_SPANNSTAHL})."),
    "{b.gleichung}, Normalkraft allein.": "{b.gleichung}, solo [Normalkraft:sg].",
    "{beschriftung} der Schubwände, allein": "{beschriftung} [Schubwand:dei], da sole",
    "{fall.regel} {fall.lage}. Lage": "{fall.regel} strato {fall.lage}",
    (
        "{grund} → kein Nachweis über x/d. Umlagern nur mit einem Nachweis des "
        "Verformungsvermögens (SIA 262:2025, 4.1.4.2.6)."):
        (
            "{grund} → [Nachweis:nessun] tramite x/d. Ridistribuzione solo con [Nachweis:un] "
            "[Verformungsvermögen:del] (SIA 262:2025, 4.1.4.2.6)."),
    "{lage.nummer}. Lage": "Strato {lage.nummer}",
    "{name} gedrückt {druck:.1f} N/mm²": "{name} compresso {druck:.1f} N/mm²",
    "{name} gezogen {zug:.1f}, gedrückt {druck:.1f} N/mm²":
        "{name} teso {zug:.1f}, compresso {druck:.1f} N/mm²",
    "{n}. Lage: Stäbe {weit} mm auseinander > s_max = {smax} mm ({referenz}).":
        "Strato {n}: barre distanti {weit} mm > s_max = {smax} mm ({referenz}).",
    "{n}. Lage: Stäbe {weit} mm auseinander ≤ s_max = {smax} mm.":
        "Strato {n}: barre distanti {weit} mm ≤ s_max = {smax} mm.",
    "{n}. Lage: lichter Abstand {licht} mm < a_min = {a_min} mm ({referenz}).":
        "Strato {n}: distanza libera {licht} mm < a_min = {a_min} mm ({referenz}).",
    "{n}. Lage: lichter Abstand {licht} mm ≥ a_min = {a_min} mm.":
        "Strato {n}: distanza libera {licht} mm ≥ a_min = {a_min} mm.",
    "{s.name}: Länge, auf der er Material von Material trennt":
        "{s.name}: lunghezza lungo la quale [Schnitt:il] separa [Material:sg] da [Material:sg]",
    "{self.BENENNUNG} – {nummer}. Lage {self.richtung.value}":
        "{self.BENENNUNG} – strato {nummer} {self.richtung.value}",
    "{self.THEMA} – {nummer}. Lage {self.richtung.value}":
        "{self.THEMA} – strato {nummer} {self.richtung.value}",
    "{staehle}: Duktilitätsklasse A": "{staehle}: [Sorte:sg] di [Duktilität:sg] A",
    "{vw.UEBER_KLASSE_2} Massgebend: {wer}. {AUF_NULL}":
        "{vw.UEBER_KLASSE_2} Determinante: {wer}. {AUF_NULL}",
    "{was} des Bruttoquerschnitts": "{was} [Querschnitt:del] lorda",
    (
        "{was} ⌀{phi}: dicker als {grenze} mm – die Norm sieht das nur ausnahmsweise vor "
        "({referenz})."):
        (
            "{was} ⌀{phi}: più spesso di {grenze} mm – [Norm:il] lo prevede solo eccezionalmente "
            "({referenz})."),
    (
        "{was} ⌀{phi}: dicker als {grenze} mm – so dicke Stäbe sieht die Norm nicht vor "
        "({referenz})."):
        (
            "{was} ⌀{phi}: più spesso di {grenze} mm – [Norm:il] non prevede barre così spesse "
            "({referenz})."),
    "{wie}, Klasse {klasse_text_x_klasse}, bei N_Ed = {x_n:.1f} kN.":
        "{wie}, [Sorte:sg] {klasse_text_x_klasse}, con N_Ed = {x_n:.1f} kN.",
    "über 2": "oltre 2",
    (
        "Δx = 10 mm, ΔM mit dem Vorzeichen von M, ohne Moment positiv; ohne Gleichgewichtslage bei"
        " M + ΔM der Schritt zurück (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "Δx = 10 mm, ΔM con il segno di M, positivo senza [Moment:sg]; senza posizione di "
            "[Gleichgewicht:sg] con M + ΔM, il passo indietro (per impostazione, non verificato "
            "[Norm:nel])."),
    (
        "ψ = {psi:.2f} liegt unter −0.5, wo (94) endet: η bleibt beim Wert für −0.5 – nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "ψ = {psi:.2f} è inferiore a −0.5, dove (94) termina: η resta al valore per −0.5 – per"
            " impostazione, non verificato [Norm:nel]."),
    "Trägheitsmoment von {name} um {a}": "[Trägheitsmoment:Sg] di {name} attorno a {a}",
    "Plastisch, bei N_Ed = {N:.1f} kN, ohne das Blech.":
        "Plastico, con N_Ed = {N:.1f} kN, senza [Blech:il].",
    "Plastisch, bei N_Ed = {N:.1f} kN.": "Plastico, con N_Ed = {N:.1f} kN.",
    "Querschnitt '{name}': die Lagen {lagen} gibt es nicht.":
        "[Querschnitt:Il] «{name}»: gli [Bewehrungslage:pl] {lagen} non esistono.",
    "Querschnitt '{name}': {thema} bekommt nur Lagen mit Stahl, die {lagen} Lage hat keinen.":
        (
            "[Querschnitt:Il] «{name}»: {thema} prende solo [Bewehrungslage:pl] con acciaio – lo "
            "[Bewehrungslage:sg] {lagen} non ne ha."),
    "Beiwert der Gesteinskörnung": "Coefficiente dell’aggregato",
    "Beiwert für den Querkraftwiderstand": "Coefficiente per [Querkraftwiderstand:il]",
    "Bewehrungsmass je Kubikmeter Beton, ohne Bügel":
        "Quantità di [Bewehrung:sg] per metro cubo di [Beton:sg], senza [Bügel:pl]",
    "Biegung im Holz": "[Biegung:Sg] [Holz:nel]",
    "Biegung, ohne Normalkraft": "[Biegung:Sg], senza [Normalkraft:sg]",
    (
        "Die Lastfälle mit «({anteil:g} %)» im Namen sind die Kombinationen der Tragsicherheit mit"
        " {anteil:g} % ihrer Schnittgrössen – eine Annahme des Werkzeugs, keine Kombination nach "
        "SIA 260:2013 (4.4.4.4, (21), (22)). Dort hängt der Anteil von Eigenlast, Nutzlast und "
        "ihren Beiwerten ψ ab (Anhang A, Tabelle 2): mit γ_G = 1.35 und γ_Q = 1.5 etwa bei Wohnen,"
        " g = 5 und q = 2 kN/m², 62 % häufig und 57 % quasi-ständig, unter Eigenlast allein 74 %. "
        "Der Anteil lässt sich je Bauteil ändern; eigene Gebrauchsfälle stehen daneben."):
        (
            "I [Lastfall:pl] con «({anteil:g} %)» nel nome sono le combinazioni per "
            "[Tragsicherheit:il] con {anteil:g} % delle loro [Schnittgrösse:pl] – [Annahme:un] "
            "dello strumento, non una combinazione secondo SIA 260:2013 (4.4.4.4, (21), (22)). Lì "
            "la quota dipende [Eigengewicht:dal], [Nutzlast:dal] e dai loro coefficienti ψ "
            "(allegato A, tabella 2): con γ_G = 1.35 e γ_Q = 1.5, ad esempio per l’abitazione, g ="
            " 5 e q = 2 kN/m², 62 % frequente e 57 % quasi permanente, sotto [Eigengewicht:il] da "
            "solo 74 %. La quota si può modificare per ogni [Bauteil:sg]; i propri casi di "
            "[Gebrauchstauglichkeit:sg] stanno accanto."),
    (
        "Drei Regeln der Norm hält die Bewehrung einer Platte ein, gleich wie sie belastet ist: "
        "die Stäbe der Hauptbewehrung liegen nicht zu weit auseinander, keine zwei Stäbe einer "
        "Lage liegen zu nah beieinander, und wo Bügel liegen, sind es nicht zu wenige. Die Teilung"
        " gilt im Bereich der grössten Beanspruchung; als dieser Bereich gilt der Querschnitt der "
        "Platte – wo er es nicht ist, schaltet man die Regeln aus."):
        (
            "[Bewehrung:Il] [Platte:del] rispetta tre regole [Norm:del], comunque sia caricata: le"
            " barre [Bewehrung:del] principale non sono troppo distanti, nessuna coppia di barre "
            "di uno strato è troppo vicina, e dove ci sono [Bügel:pl], sono in numero sufficiente."
            " [Teilung:Il] vale nella zona più sollecitata; come tale zona vale [Querschnitt:il] "
            "[Platte:del] – dove non lo è, si disattivano le regole."),
    (
        "Drittens die Grenze: dieselbe wie bei der Zwängung, mit f_yk und bei erhöhter und hoher "
        "Anforderung zusätzlich begrenzt durch die Rissbreite. {ort.regel_der_rissbreite}"):
        (
            "In terzo luogo il limite: lo stesso che per [Zwängung:il], con f_yk e, per requisiti "
            "accresciuti ed elevati, limitato inoltre [Rissbreite:dal]. {ort.regel_der_rissbreite}"),
    "Durchbiegung gegen Grenzwert": "[Durchbiegung:Sg] rispetto al valore limite",
    "Dübel bis zum Momentennullpunkt, wie angegeben":
        "[Dübel:Pl] fino al punto di [Moment:sg] nullo, come indicato",
    (
        "Eine Blechverbunddecke trägt in Richtung ihrer Rippen (5.4.1.1): nachgewiesen werden N, "
        "M_y und V_z über die ganze gezeichnete Breite b – M_z, V_y und T nicht."):
        (
            "[Blechverbunddecke:Un] porta nella direzione delle sue [Rippe:pl] (5.4.1.1): si "
            "verificano N, M_y e V_z sull’intera larghezza disegnata b – M_z, V_y e T no."),
    (
        "Eine Durchbiegung, mit der Steifigkeit E_cm ermittelt, gilt für die ungerissene Platte. "
        "Die gerissene ist weicher, und unter Dauerlast kriecht der Beton; um wie viel beides die "
        "Durchbiegung vergrössert, schätzt der Faktor ω_w. Er hängt nur an der Platte und an der "
        "Seite, die gezogen wird: ω_w für Zug unten, ω_w′ für Zug oben."):
        (
            "[Durchbiegung:Un] determinata con [Steifigkeit:il] E_cm vale per [Platte:il] non "
            "fessurata. Quella fessurata è più deformabile, e sotto [Last:un] di lunga durata "
            "[Beton:il] subisce [Kriechen:sg]; il fattore ω_w stima di quanto entrambi aumentano "
            "[Durchbiegung:il]. Dipende solo [Platte:dal] e dal lato teso: ω_w per trazione in "
            "basso, ω_w′ per trazione in alto."),
    (
        "Eine Linie aus Dehnungsebenen gibt es mit Block oder Parabel, nicht mit "
        "«{wahl.art.beschriftung}»."):
        (
            "Una linea di distribuzioni lineari di [Dehnung:sg] esiste con blocco o parabola, non "
            "con «{wahl.art.beschriftung}»."),
    (
        "Für diesen Lastfall fehlt noch die Zahl der Dübel bis zum Momentennullpunkt – Biegung und"
        " Normalkraft rechnen mit voller Verdübelung."):
        (
            "Per questo [Lastfall:sg] manca ancora il numero di [Dübel:pl] fino al punto di "
            "[Moment:sg] nullo – [Biegung:il] e [Normalkraft:il] sono calcolati con "
            "[Verdübelung:un] completa."),
    (
        "Gerechnet in x, je Seite mit x-Bewehrung – einmal je Platte, nicht je Fall. ρ ist der "
        "Gehalt der gezogenen Seite, ρ′ der der Gegenseite; beide beziehen sich auf die statische "
        "Höhe d der gezogenen Seite. Die x-Bewehrung einer Seite zählt zusammen, in ihrem "
        "Schwerpunkt. Die Kriechzahl ist nach 3.1.2.6 zu wählen; die Vorgabe ist 2."):
        (
            "Calcolato in x, per ogni lato con [Bewehrung:sg] in x – per [Platte:sg] e non per "
            "caso. ρ è la percentuale del lato teso, ρ′ quella del lato opposto; entrambe si "
            "riferiscono [statische Höhe:al] d del lato teso. [Bewehrung:Il] in x di un lato conta"
            " come un tutto, nel suo [Schwerpunkt:sg]. [Kriechzahl:Il] va scelto secondo 3.1.2.6; "
            "il valore predefinito è 2."),
    "Grenzwert der Durchbiegung": "Valore limite [Durchbiegung:del]",
    (
        "Grundbewehrung und Zulage liegen abwechselnd: jeder Stab der weiter geteilten Reihe "
        "mitten zwischen zwei Stäben der enger geteilten – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Grundbewehrung:Sg] e [Zulage:sg] si alternano: ogni barra della fila più distanziata"
            " sta a metà tra due barre di quella più fitta – per impostazione, non verificato "
            "[Norm:nel]."),
    "Grösste Teilung der Hauptbewehrung": "[Teilung:Sg] massimo [Bewehrung:del] principale",
    (
        "Nichts trägt hier Zug: der Beton nicht, das Blech zählt bei negativem Moment nicht "
        "(5.4.3.2), und Betonstahl liegt keiner in der Decke. Der Widerstand ist null."):
        (
            "Qui nulla porta trazione: non [Beton:il], [Blech:il] non conta con [Moment:sg] "
            "negativo (5.4.3.2), e [Decke:nel] non c’è [Betonstahl:nessun]. [Widerstand:Il] vale "
            "zero."),
    (
        "Ohne Bügel hängt der Widerstand am Moment: am grössten bei M_Ed = 0, wo die Dehnung null "
        "ist. Solange die Bewehrung elastisch bleibt, ist er am kleinsten bei M_Ed = M_Rd, wo sie "
        "zu fliessen beginnt und die Dehnung f_yd/E_s erreicht; darf sie plastisch werden, gilt "
        "1.5·f_yd/E_s, und er liegt tiefer. Je Seite gilt ihre statische Höhe."):
        (
            "Senza [Bügel:pl] [Widerstand:il] dipende [Moment:dal]: è massima con M_Ed = 0, dove "
            "[Dehnung:il] è nulla. Finché [Bewehrung:il] resta elastica, è minima con M_Ed = M_Rd,"
            " dove l’acciaio inizia a snervarsi e [Dehnung:il] raggiunge f_yd/E_s; se "
            "[Bewehrung:il] può plasticizzarsi, vale 1.5·f_yd/E_s, e [Widerstand:il] è più bassa. "
            "Per ogni lato vale la sua [statische Höhe:sg]."),
    (
        "Ohne Kriechen gerechnet, φ = 0: SIA 262:2025, 4.3.7.2 verlangt beim Druckglied Kriechen "
        "und Schwinden – φ = 0 heisst, die Last wirkt nur kurz."):
        (
            "Calcolato senza [Kriechen:sg], φ = 0: SIA 262:2025, 4.3.7.2 richiede per l’elemento "
            "compresso [Kriechen:il] e [Schwinden:il] – φ = 0 significa che [Last:il] agisce solo "
            "per breve tempo."),
    (
        "Plastisch, Klasse 1 oder 2: jeder Teil ganz gezogen oder ganz gedrückt, getrennt an einer"
        " geraden Nulllinie – ein Spannungszustand im Gleichgewicht, der nirgends f_y "
        "überschreitet. Gesucht ist die Nulllinie mit N = N_Ed, deren Moment in die Richtung der "
        "Einwirkung zeigt; nachgewiesen wird ihre Probe."):
        (
            "Plastico, [Sorte:sg] 1 o 2: ogni parte interamente tesa o interamente compressa, "
            "separate da [Nulllinie:un] retto – uno stato di [Spannung:sg] in [Gleichgewicht:sg] "
            "che in nessun punto supera f_y. Si cerca [Nulllinie:il] con N = N_Ed il cui "
            "[Moment:sg] è diretto come [Einwirkung:il]; [Nachweis:il] verte sul suo controllo."),
    "Querkraft, Betrag": "[Querkraft:Sg], valore assoluto",
    "Querkraftwiderstand ohne Bügel bei N_Ed = 0":
        "[Querkraftwiderstand:Sg] senza [Bügel:pl] con N_Ed = 0",
    (
        "Querschnitt '{querschnitt.name}': in {richtung.beschriftung} ist keine der gewählten "
        "Lagen vorhanden."):
        (
            "[Querschnitt:Sg] «{querschnitt.name}»: in {richtung.beschriftung} non c’è nessuno "
            "degli [Bewehrungslage:pl] scelti."),
    (
        "Querschnitt '{querschnitt.name}': in {richtung.beschriftung} liegt keine Bewehrung, ein "
        "Nachweis ist dort nicht möglich."):
        (
            "[Querschnitt:Sg] «{querschnitt.name}»: in {richtung.beschriftung} non c’è "
            "[Bewehrung:nessun], lì [Nachweis:nessun] è possibile."),
    "Querschnitt '{querschnitt.name}': in {richtung.beschriftung} liegt keine Bewehrung.":
        (
            "[Querschnitt:Sg] «{querschnitt.name}»: in {richtung.beschriftung} non c’è "
            "[Bewehrung:nessun]."),
    (
        "Querschnitt '{querschnitt.name}': ohne Bewehrung in x-Richtung ist kein Knicknachweis "
        "möglich."):
        (
            "[Querschnitt:Sg] «{querschnitt.name}»: senza [Bewehrung:sg] in direzione x non è "
            "possibile [Nachweis:nessun] [Knicken:del]."),
    "Teilung der Hauptbewehrung": "[Teilung:Sg] [Bewehrung:del] principale",
    (
        "Torsion weist das Werkzeug bei der Blechverbunddecke nicht nach: sie trägt in Richtung "
        "ihrer Rippen (5.4.1.1)."):
        (
            "Lo strumento non esegue [Nachweis:il] [Torsion:del] per [Blechverbunddecke:il]: essa "
            "porta nella direzione delle sue [Rippe:pl] (5.4.1.1)."),
    (
        "Torsion weist das Werkzeug beim Holz nur für ein Rechteck nach, die Seiten parallel zu y "
        "und z: für einen anderen Querschnitt gibt es keine Formel für τ_tor (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "Per [Holz:il], lo strumento esegue [Nachweis:il] [Torsion:del] solo per un rettangolo"
            " con i lati paralleli a y e z: per [Querschnitt:un] diversa non esiste una formula "
            "per τ_tor (per impostazione, non verificato [Norm:nel])."),
    (
        "Torsion weist das Werkzeug beim Stahlquerschnitt nicht nach: SIA 263 nennt in 5.1 bis 5.3"
        " keinen Torsionswiderstand des Querschnitts (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "Lo strumento non esegue [Nachweis:il] [Torsion:del] per [Querschnitt:un] in acciaio: "
            "SIA 263 non indica in 5.1–5.3 alcuna [Widerstand:sg] torsionale [Querschnitt:del] "
            "(per impostazione, non verificato [Norm:nel])."),
    (
        "Torsion weist das Werkzeug beim Verbundquerschnitt nicht nach (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "Lo strumento non esegue [Nachweis:il] [Torsion:del] per [Querschnitt:un] mista (per "
            "impostazione, non verificato [Norm:nel])."),
    (
        "Was die Platte in x aufnimmt, ohne Bezug auf eine Einwirkung: die Eckwerte der "
        "Handrechnung mit Bemessungswerten und der Querkraftwiderstand ohne Normalkraft. Wo eine "
        "Seite massgebend ist, gilt das Kleinere beider Seiten."):
        (
            "Ciò che [Platte:il] riprende in x, senza riferimento a [Einwirkung:un]: i valori ai "
            "vertici [Handrechnung:del] con [Bemessungswert:i] e [Querkraftwiderstand:il] senza "
            "[Normalkraft:sg]. Dove un lato è determinante, vale il minore dei due lati."),
    "Widerstand bei festgehaltenem {lauf.name}_Ed": "[Widerstand:Sg] con {lauf.name}_Ed fissato",
    "Wirksame Höhe (Einlage nicht massgebend)": "Altezza efficace (inserto non determinante)",
    "Zu N und M gibt es keine Gleichgewichtslage: der Querschnitt nimmt sie nicht auf.":
        (
            "Per N e M non esiste una configurazione di [Gleichgewicht:sg]: [Querschnitt:il] non "
            "li riprende."),
    (
        "α = {alpha}°: V_Rd,s = {V_Rd_s:.1f} kN/m, V_Rd,c = {V_Rd_c:.1f} kN/m → massgebend "
        "{massgebend}."):
        (
            "α = {alpha}°: V_Rd,s = {V_Rd_s:.1f} kN/m, V_Rd,c = {V_Rd_c:.1f} kN/m → determinante: "
            "{massgebend}."),
    "ε_m = {eps_m:.4f} ‰, χ = {chi:.5f} 1/m. {satz}":
        "ε_m = {eps_m:.4f} ‰, χ = {chi:.5f} 1/m. {satz}",
    "Keine Dehnungsebene für M = {M} kNm, N = {N} kN → nicht aufnehmbar.":
        (
            "Nessuna distribuzione piana [Dehnung:dei] per M = {M} kNm, N = {N} kN → non "
            "sopportabile."),
    (
        "{name} erreicht σ_s,adm = {sigma:.0f} N/mm² bei M_s,adm = {M_s_adm:.1f} kNm {zeichen} "
        "M_Riss = {M_Riss:.1f} kNm."):
        (
            "{name} raggiunge σ_s,adm = {sigma:.0f} N/mm² con M_s,adm = {M_s_adm:.1f} kNm "
            "{zeichen} M_Riss = {M_Riss:.1f} kNm."),
    "Keine Dehnungsebene für N = {N:.1f} kN, {momente} → nicht aufnehmbar.":
        (
            "Nessuna distribuzione piana [Dehnung:dei] per N = {N:.1f} kN, {momente} → non "
            "sopportabile."),
    "bei N_Ed = {N:.1f} kN": "con N_Ed = {N:.1f} kN",
    "{gleichung}, {bei}.": "{gleichung}, {bei}.",
    "Schub aus Querkraft und Torsion": "[Schub:Sg] dovuto [Querkraft:al] e [Torsion:al]",
    "Schub aus Querkraft und Torsion im Holz":
        "[Schub:Sg] dovuto [Querkraft:al] e [Torsion:al] [Holz:nel]",
    "{gleichung}, {was}.": "{gleichung}, {was}.",
    "Beulen": "[Beulen:Sg]",
    "gezogen": "teso",
    "je": "per",
    "wo sie": "dove porta una parte di",
    "wo sie entgegen wirkt": "dove vi si oppone",
    "mitträgt": "anch’esso",
    (
        " Liegen unten und oben verschiedene Stähle, hat jeder seine Grenze, und massgebend ist "
        "die gezogene Lage mit dem kleinsten Erfüllungsgrad."):
        (
            " Se in basso e in alto si trovano acciai diversi, ognuno ha il proprio limite, e "
            "determinante è lo strato teso con il [Erfüllungsgrad:sg] minimo."),
    " – ein Rundrohr der Klasse 4: null": " – [Rohr:un] circolare di [Sorte:sg] 4: nulla",
    "(25): wie weit Querkraft und Torsion zusammen wachsen dürfen":
        "(25): fin dove [Querkraft:il] e [Torsion:il] possono crescere insieme",
    (
        "(29) gilt für doppelsymmetrische Stahlprofile; für diesen Baustahl nennt die Norm keine "
        "Grenze. Verlangt ist darum volle Verdübelung (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "(29) vale per [Profil:pl] in acciaio a doppia simmetria; per questo [Baustahl:sg] "
            "[Norm:il] non indica alcun limite. È quindi richiesta [Verdübelung:un] completa (per "
            "impostazione, non verificato [Norm:nel])."),
    "(50): wie weit die Momente wachsen dürfen": "(50): fin dove possono crescere [Moment:i]",
    "(51): wie weit die Momente wachsen dürfen – es gilt die günstigere von (50) und (51)":
        "(51): fin dove possono crescere [Moment:i] – vale la più favorevole tra (50) e (51)",
    ", am ganzen Querschnitt": ", sull’intera [Querschnitt:sg]",
    ", das Blech nur gezogen": ", [Blech:il] solo tesa",
    ", jede mit ihrer mittleren Spannung": ", ognuna con la sua [Spannung:sg] media",
    "Abgeminderter Widerstand um die schwache Achse":
        "[Widerstand:Sg] ridotta attorno [Achse:al] debole",
    "Abgeminderter Widerstand um die schwache Achse {w}":
        "[Widerstand:Sg] ridotta attorno [Achse:al] debole {w}",
    "Abgeminderter Widerstand um die starke Achse":
        "[Widerstand:Sg] ridotta attorno [Achse:al] forte",
    "Abgeminderter Widerstand um die starke Achse {s}":
        "[Widerstand:Sg] ridotta attorno [Achse:al] forte {s}",
    "Abgewickelte Länge des Blechs je Rippe": "Lunghezza sviluppata [Blech:del] per [Rippe:sg]",
    "Abminderung beim Kippen": "Riduzione per [Kippen:il]",
    "Abminderung beim Knicken": "Riduzione per [Knicken:il]",
    "Abminderung für S420 und S460, x_p/h über {vw.BETA_AB:g}":
        "Riduzione per S420 e S460, x_p/h oltre {vw.BETA_AB:g}",
    "Abminderungsbeiwert für S420 und S460": "Coefficiente di riduzione per S420 e S460",
    "Abminderungsfaktor beim Knicken und Kippen":
        "Fattore di riduzione per [Knicken:il] e [Kippen:il]",
    "Abstand der Nulllinie vom gedrückten Rand des Betons":
        "Distanza [Nulllinie:del] [Rand:dal] compresso [Beton:del]",
    "Abstand der beiden Zustände längs des Bauteils, nach Vorgabe":
        "Distanza tra i due stati lungo [Bauteil:il], per impostazione",
    "Abstand der weitesten Faser vom Schwerpunkt, in {quer}":
        "Distanza della fibra più lontana [Schwerpunkt:dal], in {quer}",
    "Abstand des gezogenen Rands vom Schwerpunkt": "Distanza [Rand:del] teso [Schwerpunkt:dal]",
    (
        "Am gezeichneten Querschnitt gilt jeder Knickfall in einer Richtung: der Zugseite, zu der "
        "sich der Stab biegt. Die Nulllinie bleibt dabei parallel zur Achse; das Moment um die "
        "andere Achse, das ein unsymmetrischer Querschnitt weckt, zählt nicht. d reicht vom "
        "gedrückten Rand bis zum entferntesten Stab in Zugrichtung."):
        (
            "[Querschnitt:Sul] disegnata ogni caso di [Knicken:sg] vale in una direzione: quella "
            "del lato teso verso cui si inflette [Stab:il]. [Nulllinie:Il] resta parallelo "
            "[Achse:al]; [Moment:il] attorno all’altro [Achse:sg], che [Querschnitt:un] non "
            "simmetrica genera, non conta. d va [Rand:dal] compresso fino alla barra più lontana "
            "nella direzione della trazione."),
    (
        "Am gezeichneten Querschnitt je Richtung: dasselbe Rissmoment wie beim spröden Versagen, "
        "gehalten gegen das Moment, bei dem der erste gezogene Stab seine zulässige Spannung "
        "erreicht. Das Rissmoment gehört dem ungerissenen Bruttoquerschnitt, das Moment der "
        "Bewehrung dem gerissenen – präzise, ohne Normalkraft, mit der Kriechzahl dieses "
        "Nachweises; die gedrückte Bewehrung wirkt mit."):
        (
            "[Querschnitt:Sul] disegnata, per direzione: lo stesso [Rissmoment:sg] [Bruch:del] "
            "fragile, confrontato con [Moment:il] per cui la prima barra tesa raggiunge la sua "
            "[Spannung:sg] ammissibile. [Rissmoment:Il] appartiene [Querschnitt:al] lorda non "
            "fessurata, [Moment:il] [Bewehrung:del] a quella fessurata – preciso, senza "
            "[Normalkraft:sg], con [Kriechzahl:il] di questa [Nachweis:sg]; [Bewehrung:il] "
            "compressa collabora."),
    (
        "Am gezeichneten Querschnitt reisst der ganze Beton, und alle Stäbe teilen sich seine "
        "Risskraft, jeder bis zu seiner zulässigen Spannung."):
        (
            "[Querschnitt:Sul] disegnata [Riss:un] attraversa tutto [Beton:il], e tutte le barre "
            "si ripartiscono la sua forza di fessurazione, ognuna fino alla sua [Spannung:sg] "
            "ammissibile."),
    (
        "Am gezeichneten Querschnitt reisst der ganze Beton, und alle Stäbe zusammen tragen seine "
        "Risskraft, jeder bis zu seinem f_yd."):
        (
            "[Querschnitt:Sul] disegnata [Riss:un] attraversa tutto [Beton:il], e tutte le barre "
            "insieme portano la sua forza di fessurazione, ognuna fino al suo f_yd."),
    "An der Grenze: {staebe_stab_ort}": "Al limite: {staebe_stab_ort}",
    "Angenommene Teilung": "[Teilung:Sg] assunto",
    "Ansatz": "Formulazione",
    "Aufnehmbare Risskraft": "Forza di fessurazione sopportabile",
    "Aufnehmbares Moment der Bewehrung": "[Moment:Sg] sopportabile [Bewehrung:dal]",
    "Ausdehnung des Betons in y": "Estensione [Beton:del] in y",
    "Ausdehnung des Betons in z": "Estensione [Beton:del] in z",
    "Ausmitte läuft nicht ein → knickt. {grenze}":
        "[Ausmitte:Il] non converge → si instabilizza. {grenze}",
    "Ausmitten-Iteration bei N_Ed = {n:.1f} kN": "Iterazione [Ausmitte:del] con N_Ed = {n:.1f} kN",
    (
        "Ausserhalb der Profile tragen Beton und Betonstahl nichts: die Dübel bleiben ohne "
        "Längsschub."):
        (
            "Al di fuori [Profil:dei], [Beton:il] e [Betonstahl:il] non portano nulla: [Dübel:i] "
            "restano senza [Längsschub:sg]."),
    "Bedingung": "Condizione",
    "Bedingung der Duktilität": "Condizione di [Duktilität:sg]",
    "Bei M + ΔM gibt es keine Gleichgewichtslage mehr: verglichen wird mit M − ΔM.":
        (
            "Con M + ΔM non esiste più una configurazione di [Gleichgewicht:sg]: il confronto "
            "avviene con M − ΔM."),
    (
        "Bei dieser Normalkraft zeigt selbst das grösste Moment, das die Decke mit dieser Zugseite"
        " trägt, in die Gegenrichtung: in Richtung der Einwirkung trägt sie keines. Der Widerstand"
        " ist null."):
        (
            "Con questo [Normalkraft:sg], persino [Moment:il] massimo che [Decke:il] porta con "
            "questo lato teso è rivolto in direzione opposta: nella direzione [Einwirkung:del] non"
            " ne porta nessuno. [Widerstand:Il] è nulla."),
    "Bei negativem Moment zählt das Blech nicht, auch gezogen nicht (5.4.3.2).":
        "Con [Moment:un] negativo [Blech:il] non conta, nemmeno se tesa (5.4.3.2).",
    (
        "Beide Anteile gelten je Laufmeter, wie die Querkraft selbst; der Hebelarm der inneren "
        "Kräfte ist 0.9 · d. Gesucht wird ganzgradig zwischen α_min und α_max die Neigung mit dem "
        "grössten Widerstand V_Rd = min(V_Rd,s; V_Rd,c). Bei einer Normalzugkraft steilt sich die "
        "Druckdiagonale auf: α_min ist dann mindestens {ALPHA_ZUG}°, und α_max wird notfalls "
        "mitgehoben."):
        (
            "Entrambe le parti valgono per metro lineare, come [Querkraft:il] stessa; "
            "[Hebelarm:il] delle forze interne è 0.9 · d. Tra α_min e α_max si cerca, a gradi "
            "interi, l’inclinazione con [Widerstand:il] massima V_Rd = min(V_Rd,s; V_Rd,c). Con "
            "[Zugkraft:un] assiale [Druckdiagonale:il] diventa più ripida: α_min è allora almeno "
            "{ALPHA_ZUG}°, e α_max viene alzato se necessario."),
    "Beide Lagen fliessen auf Zug": "Entrambi gli strati snervano a trazione",
    "Beide Querkräfte zusammen": "Entrambe le [Querkraft:pl] insieme",
    "Beim I und beim U beult der Steg nicht, solange":
        "Per [Profil:i] a I e a U [Steg:il] non s’imbozza finché",
    "Beiwert beim Kippen": "Coefficiente per [Kippen:il]",
    "Beiwert beim Knicken": "Coefficiente per [Knicken:il]",
    "Beiwert der Bemessungswerte": "Coefficiente [Bemessungswert:dei]",
    "Beiwert der Einwirkungsdauer": "Coefficiente di durata [Einwirkung:del]",
    "Beiwert der Geradheit": "Coefficiente di rettilineità",
    "Beiwert der Grenzschlankheiten, f_y in N/mm²":
        "Coefficiente dei limiti di [Schlankheit:sg], f_y in N/mm²",
    "Beiwert der Interaktion": "Coefficiente di interazione",
    "Beiwert der Momentenverteilung": "Coefficiente di distribuzione [Moment:dei]",
    "Beiwert der Momentenverteilung beim Kippen":
        "Coefficiente di distribuzione [Moment:dei] per [Kippen:il]",
    "Beiwert der Momentenverteilung um {achse}":
        "Coefficiente di distribuzione [Moment:dei] attorno a {achse}",
    "Beiwert eingegeben: k = {beiwert:.2f} statt der Vorgabe {BEIWERT:.2f}.":
        "Coefficiente inserito: k = {beiwert:.2f} invece del valore predefinito {BEIWERT:.2f}.",
    "Beiwert für d_p bis {bd.D_P_BIS:g} mm": "Coefficiente per d_p fino a {bd.D_P_BIS:g} mm",
    "Beiwert für die Höhe in Biegerichtung":
        "Coefficiente per l’altezza nella direzione di [Biegung:sg]",
    "Beiwert für die Plattendicke": "Coefficiente per lo spessore [Platte:del]",
    "Beiwert für die rissaktive Dicke, {stoff.name}":
        "Coefficiente per lo spessore attivo ai fini della fessurazione, {stoff.name}",
    "Beiwert k aus Versuchen": "Coefficiente k da prove",
    "Beiwert m aus Versuchen": "Coefficiente m da prove",
    "Bemessungssteifigkeit um {a}": "[Bemessungswert:Sg] [Steifigkeit:del] attorno a {a}",
    "Berücksichtigte Bewehrungslagen": "[Bewehrungslage:Pl] considerati",
    "Beton und Betonstahl ausserhalb der Profile bei voller Verdübelung, zusammen gedrückt":
        (
            "[Beton:Sg] e [Betonstahl:sg] al di fuori [Profil:dei] con [Verdübelung:sg] completa, "
            "compressi insieme"),
    "Beton und Betonstahl ausserhalb der Profile bei voller Verdübelung, zusammen gezogen":
        (
            "[Beton:Sg] e [Betonstahl:sg] al di fuori [Profil:dei] con [Verdübelung:sg] completa, "
            "tesi insieme"),
    (
        "Beton und Betonstahl ausserhalb der Profile tragen zusammen nur diese Kraft, {stahl} den "
        "Rest von N_Ed; jeder Teil hat seine eigene Nulllinie, beide mit derselben Zugrichtung."):
        (
            "Al di fuori [Profil:dei], [Beton:il] e [Betonstahl:il] portano insieme solo questa "
            "forza, {stahl} il resto di N_Ed; ogni parte ha il proprio [Nulllinie:sg], entrambi "
            "con la stessa direzione di trazione."),
    "Beton über den Rippen": "[Beton:Sg] sopra [Rippe:i]",
    "Beton, Resultierende": "[Beton:Sg], risultante",
    "Betonfläche bis 250 mm vom Rand, {stoff.name}":
        "Area di [Beton:sg] fino a 250 mm [Rand:dal], {stoff.name}",
    "Betonfläche {stoff.name}": "Area di [Beton:sg] {stoff.name}",
    "Bewehrungsquerschnitt der zusammengefassten Lage":
        "Area di [Bewehrung:sg] dello strato riunito",
    "Bezogene Druckzonenhöhe bei reiner Biegung":
        "[Druckzonenhöhe:Sg] relativa in [Biegung:sg] pura",
    "Bezogene Schlankheit": "[Schlankheit:Sg] relativa",
    "Bezugsgrösse der Normalkraft": "Valore di riferimento [Normalkraft:del]",
    "Bezugsgrösse des Moments": "Valore di riferimento [Moment:del]",
    "Biegespannung um {a}": "[Spannung:Sg] di [Biegung:sg] attorno a {a}",
    "Biegespannung um {a}, an der weitesten Faser":
        "[Spannung:Sg] di [Biegung:sg] attorno a {a}, alla fibra più lontana",
    "Biegewiderstand bei N = 0 in dieser Richtung":
        "[Biegewiderstand:Sg] con N = 0 in questa direzione",
    "Biegewiderstand bis zum ersten Fliessen": "[Biegewiderstand:Sg] fino al primo snervamento",
    "Biegewiderstand des Brettschichtholzes": "[Biegewiderstand:Sg] [Holz:del] lamellare incollato",
    "Biegewiderstand des Querschnitts": "[Biegewiderstand:Sg] [Querschnitt:del]",
    "Biegewiderstand eines Holzquerschnitts":
        "[Biegewiderstand:Sg] di [Querschnitt:un] in [Holz:sg]",
    "Biegewiderstand gegen Rissmoment": "[Biegewiderstand:Sg] rispetto [Rissmoment:al]",
    "Biegewiderstand, {seite}": "[Biegewiderstand:Sg], {seite}",
    "Biegung um {a}": "[Biegung:Sg] attorno a {a}",
    "Biegung und Druck": "[Biegung:Sg] e compressione",
    "Biegung und Druck im Holz": "[Biegung:Sg] e compressione [Holz:nel]",
    "Biegung und Zug": "[Biegung:Sg] e trazione",
    "Biegung und Zug im Holz": "[Biegung:Sg] e trazione [Holz:nel]",
    (
        "Bis zum Momentennullpunkt tragen die N Dübel eines Lastfalls N · P_Rd. Ist das weniger "
        "als die Kraft, die Beton und Betonstahl ausserhalb der Profile bei voller Verdübelung "
        "zusammen haben, rechnet der Fall mit Teilverdübelung (6.1.1.6): sie tragen dann nur N · "
        "P_Rd, und Stahl und Beton haben je ihre eigene Nulllinie. Am Momentennullpunkt trägt der "
        "Beton nichts (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "Fino al punto di [Moment:sg] nullo gli N [Dübel:pl] di [Lastfall:un] portano N · "
            "P_Rd. Se ciò è meno della forza che [Beton:il] e [Betonstahl:il] al di fuori "
            "[Profil:dei] hanno insieme con [Verdübelung:sg] completa, il caso viene trattato con "
            "[Verdübelung:sg] parziale (6.1.1.6): essi portano allora solo N · P_Rd, e acciaio e "
            "[Beton:sg] hanno ciascuno il proprio [Nulllinie:sg]. Al punto di [Moment:sg] nullo "
            "[Beton:il] non porta nulla (per impostazione, non verificato [Norm:nel])."),
    "Bleche bei Biegung, {seite.beschriftung}": "[Blech:Pl] a [Biegung:sg], {seite.beschriftung}",
    "Bleche bei Druck": "[Blech:Pl] a compressione",
    "Bleche im Fall": "[Blech:Pl] nel caso",
    "Bleche im Lastfall": "[Blech:Pl] [Lastfall:nel]",
    "Bleche im Lastfall, mit Teilverdübelung":
        "[Blech:Pl] [Lastfall:nel], con [Verdübelung:sg] parziale",
    "Breite der Decke, n · b_s": "Larghezza [Decke:del], n · b_s",
    "Breite des Holzes auf dem Schnitt": "Larghezza [Holz:del] [Schnitt:nel]",
    "Breite des Profils": "Larghezza [Profil:del]",
    "Breite des Rechtecks": "Larghezza del rettangolo",
    "Breite einer Rippe oben": "Larghezza di [Rippe:un] in alto",
    "Breite einer Rippe unten": "Larghezza di [Rippe:un] in basso",
    (
        "Bruchzustand: Zugrichtung n = ({n[0]:.3f}; {n[1]:.3f}), {richtung:.1f}° gegen die "
        "y-Achse. {lage}"):
        (
            "Stato di [Bruch:sg]: direzione di trazione n = ({n[0]:.3f}; {n[1]:.3f}), "
            "{richtung:.1f}° rispetto [Achse:al] y. {lage}"),
    "Bügel in y als Stabzahl → kein Widerstand in y. Für y: Teilung in mm.":
        (
            "[Bügel:Pl] in y come numero di barre → [Widerstand:nessun] in y. Per y: [Teilung:sg] "
            "in mm."),
    "Das Blech aus seinen Massen": "[Blech:Il] dalle sue dimensioni",
    (
        "Das Blech ist gleich dick, seine Fläche gleichmässig über die Abwicklung verteilt; Sicken"
        " und Ausrundungen zählen nicht (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "[Blech:Il] ha spessore costante, la sua area è distribuita uniformemente sulla "
            "lunghezza sviluppata; gli irrigidimenti stampati e i raccordi non contano (per "
            "impostazione, non verificato [Norm:nel])."),
    "Das Blech je Rippe: Steg, Abwicklung, Dicke und Schwerpunkt":
        "[Blech:Il] per [Rippe:sg]: [Steg:sg], lunghezza sviluppata, spessore e [Schwerpunkt:sg]",
    (
        "Das Integral über den Beton wird als Summe über {fasern} Fasern gleicher Dicke gebildet, "
        "jede mit der Spannung in ihrer Mitte; der Stahl kommt Lage für Lage dazu, und die von ihm"
        " verdrängte Betonfläche wird abgezogen, damit dieselbe Fläche nicht zweimal zählt."):
        (
            "L’integrale [Beton:sul] è formato come somma su {fasern} fibre di uguale spessore, "
            "ognuna con [Spannung:il] al suo centro; l’acciaio si aggiunge strato per strato, e "
            "l’area di [Beton:sg] che esso occupa viene sottratta, affinché la stessa area non "
            "conti doppiamente."),
    (
        "Das Integral über den Beton wird als Summe über {fasern} Fasern gleicher Dicke gebildet; "
        "der Stahl kommt Lage für Lage dazu. Wie in der Handrechnung zählt der Beton auch dort, wo"
        " der Stahl liegt."):
        (
            "L’integrale [Beton:sul] è formato come somma su {fasern} fibre di uguale spessore; "
            "l’acciaio si aggiunge strato per strato. Come [Handrechnung:nel], [Beton:il] conta "
            "anche dove si trova l’acciaio."),
    (
        "Das Kriechen weicht den Beton auf: E_c,eff = E_cm/(1+φ), und die Wertigkeit ist "
        "E_s/E_c,eff. Ein grösseres φ senkt damit den Hebelarm und liegt auf der sicheren Seite."):
        (
            "[Kriechen:Il] rende più cedevole [Beton:il]: E_c,eff = E_cm/(1+φ), e il coefficiente "
            "di omogeneizzazione è E_s/E_c,eff. Un φ maggiore riduce quindi [Hebelarm:il] ed è a "
            "favore di sicurezza."),
    "Das Moment ändert sich über Δx um": "Su Δx [Moment:il] varia di",
    "Das Profil allein: A_a f_yd": "[Profil:Il] da solo: A_a f_yd",
    (
        "Das Rissmoment gilt für den ungerissenen Bruttoquerschnitt – den Zustand vor dem Riss. "
        "Der Widerstand dagegen wird am gerissenen Querschnitt bestimmt, also für den Augenblick "
        "danach. Dass zwei verschiedene Querschnitte auftreten, ist genau die Frage: reicht die "
        "Bewehrung für das, was der Beton abgibt?"):
        (
            "[Rissmoment:Il] vale per [Querschnitt:il] lorda non fessurata – lo stato prima "
            "[Riss:del]. [Widerstand:Il] invece è determinata [Querschnitt:sul] fessurata, cioè "
            "per l’istante successivo. Che compaiano due [Querschnitt:pl] diverse è proprio la "
            "questione: [Bewehrung:il] basta per ciò che [Beton:il] rilascia?"),
    (
        "Das Suchfenster bleibt dabei innerhalb der Grenzdehnungen der Gesetze: der Beton an den "
        "Rändern bis {eps_c2d:.1f} ‰ und, ist der ganze Querschnitt gedrückt, im Punkt C bis "
        "ε_c1d; jeder Stahl an seiner Lage bis zu seiner Bruchdehnung ε_ud. Jenseits davon geben "
        "die Werkstoffgesetze null zurück, die Kraft wäre nicht mehr monoton, und die Suche liefe "
        "auf eine beliebige Stelle zu. Passt zu einer Krümmung kein Fenster mehr, gibt es keine "
        "Gleichgewichtslage – dann sagt der Nachweis das und rät nicht."):
        (
            "La finestra di ricerca resta entro [Dehnung:i] limite delle leggi: [Beton:il] "
            "[Rand:ai] fino a {eps_c2d:.1f} ‰ e, se tutta [Querschnitt:il] è compressa, nel punto "
            "C fino a ε_c1d; ogni acciaio nel suo strato fino al suo [Bruchdehnung:sg] ε_ud. "
            "Oltre, [Werkstoffgesetz:i] restituiscono zero, la forza non sarebbe più monotona e la"
            " ricerca tenderebbe verso un punto qualsiasi. Se nessuna finestra si adatta più a "
            "[Krümmung:un], non esiste una configurazione di [Gleichgewicht:sg] – allora "
            "[Nachweis:il] lo dice e non tira a indovinare."),
    "Das Verfahren": "[Verfahren:Il]",
    "Dasselbe bei N_Ed: {_nulllinie_b_lage}": "Lo stesso con N_Ed: {_nulllinie_b_lage}",
    "Dasselbe für die Imperfektion, mit ω = 1": "Lo stesso per l’imperfezione, con ω = 1",
    "Dasselbe mit γ = 1, für die Schlankheit: Σ f_k A":
        "Lo stesso con γ = 1, per [Schlankheit:il]: Σ f_k A",
    "Dehnung der Zugbewehrung": "[Dehnung:Sg] [Zugbewehrung:del]",
    "Dehnungsebene": "Distribuzione piana [Dehnung:dei]",
    "Dehnungsebene und innere Kräfte": "Distribuzione piana [Dehnung:dei] e forze interne",
    "Dekompressionsmoment": "[Moment:Sg] di decompressione",
    "Dekompressionsmoment und Dehnung": "[Moment:Sg] di decompressione e [Dehnung:sg]",
    (
        "Der Abstand a gilt im gleichwertigen Einfeld, wie eingegeben (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "La distanza a vale [Feld:nel] singola equivalente, come inserita (per impostazione, "
            "non verificato [Norm:nel])."),
    (
        "Der Beiwert k der Grenze muss grösser als null und höchstens {HOECHSTENS:g} sein, "
        "angegeben ist {beiwert:g}."):
        (
            "Il coefficiente k del limite deve essere maggiore di zero e al massimo "
            "{HOECHSTENS:g}; è stato indicato {beiwert:g}."),
    (
        "Der Beton ist in {self.streifen} Fasern über die Höhe geteilt{mittel}, die Bewehrung "
        "zählt Lage für Lage, und an ihrer Stelle zählt der Stahl statt des Betons – auch die "
        "gedrückte Bewehrung wirkt mit. Den Widerstand bei einer Einwirkung sucht die Rechnung auf"
        " dem Rand selbst, zwischen zwei benachbarten Ebenen; was dort gilt, zeigt bei jeder "
        "Kombination die Probe."):
        (
            "[Beton:Il] è suddiviso in {self.streifen} fibre sull’altezza{mittel}, [Bewehrung:il] "
            "conta strato per strato, e al suo posto conta l’acciaio invece [Beton:del] – anche "
            "[Bewehrung:il] compressa collabora. [Berechnung:Il] cerca [Widerstand:il] per "
            "[Einwirkung:un] sul contorno stesso, tra due distribuzioni vicine; ciò che vale lì è "
            "mostrato dalla prova per ogni combinazione."),
    (
        "Der Beton trägt keinen Zug; die Fläche des Betons ist ohne das, was Stahl und Stäbe in "
        "ihm einnehmen."):
        (
            "[Beton:Il] non porta trazione; l’area [Beton:del] esclude ciò che vi occupano acciaio"
            " e barre."),
    (
        "Der Betonstahl hat ρ_s = {s_rho_s:.1f} % der Betonfläche und zählt mit höchstens "
        "{vs_bewehrung_bis:g} % ({vs.REFERENZ_BEWEHRUNG}): mit dem Anteil {s.anteil_s:.3f}, in "
        "N_pl, M_pl und EI."):
        (
            "[Betonstahl:Il] ha ρ_s = {s_rho_s:.1f} % dell’area [Beton:del] e conta al massimo con"
            " {vs_bewehrung_bis:g} % ({vs.REFERENZ_BEWEHRUNG}): con la quota {s.anteil_s:.3f}, in "
            "N_pl, M_pl e EI."),
    (
        "Der Bruchzustand: jede Dehnungsebene, bei der ein Werkstoff an seiner Grenze steht und "
        "keiner darüber. Der Beton wird an seinem gedrücktesten Punkt bis -ε_c2d gestaucht, ganz "
        "gedrückt am C-Punkt bis -ε_c1d; die Bewehrung bis ±ε_ud. Gesucht wird die Ebene mit N = "
        "N_Ed, deren Moment in die Richtung der Einwirkung zeigt. Nachgewiesen wird nicht die "
        "Suche, sondern ihre Probe: die Kräfte jedes Teils und ihre Summen."):
        (
            "Lo stato di [Bruch:sg]: ogni distribuzione piana [Dehnung:dei] in cui [Werkstoff:un] "
            "è al suo limite e nessuno lo supera. [Beton:Il] è accorciato nel suo punto più "
            "compresso fino a -ε_c2d, interamente compresso nel punto C fino a -ε_c1d; "
            "[Bewehrung:il] fino a ±ε_ud. Si cerca la distribuzione con N = N_Ed il cui "
            "[Moment:sg] è rivolto nella direzione [Einwirkung:del]. Ciò che si dimostra non è la "
            "ricerca, ma la sua prova: le forze di ogni parte e le loro somme."),
    (
        "Der Druckgurt ohne Ausrundungen, die gedrückte Steghöhe die Hälfte der Höhe zwischen den "
        "Flanschen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Flansch:Il] compressa senza raccordi, l’altezza compressa [Steg:del] pari a metà "
            "dell’altezza tra [Flansch:i] – per impostazione, non verificato [Norm:nel]."),
    (
        "Der Druckgurt ohne Ausrundungen, die gedrückte Steghöhe die Hälfte der Höhe zwischen den "
        "Flanschen; im Rechteckrohr beide Stege – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Flansch:Il] compressa senza raccordi, l’altezza compressa [Steg:del] pari a metà "
            "dell’altezza tra [Flansch:i]; [Rohr:nel] rettangolare entrambe [Steg:i] – per "
            "impostazione, non verificato [Norm:nel]."),
    "Der Duktilitätsnachweis braucht mindestens eine Lage.":
        "[Nachweis:Il] di [Duktilität:sg] richiede almeno uno strato.",
    (
        "Der Erfüllungsgrad ist ein Verhältnis von Normalkräften: N_Rd ist die grösste Druckkraft,"
        " unter der der Stab noch steht. Über Momente zu vergleichen ginge nur, solange es ein "
        "Gleichgewicht gibt – beim Knicken ist gerade das der Fall, der fehlt."):
        (
            "[Erfüllungsgrad:Il] è un quoziente tra [Normalkraft:pl]: N_Rd è [Druckkraft:il] "
            "massima sotto cui [Stab:il] sta ancora in piedi. Confrontare tramite [Moment:i] "
            "sarebbe possibile solo finché esiste [Gleichgewicht:un] – per [Knicken:il] è proprio "
            "ciò che manca."),
    "Der Knicknachweis braucht mindestens einen Fall.":
        "[Nachweis:Il] [Knicken:al] richiede almeno un caso.",
    (
        "Der Momentenwiderstand bei einer Druckkraft ist der Bruchzustand des Querschnitts in "
        "Biegerichtung, mit den Gesetzen des Widerstands – wie in der Tragsicherheit, mit der "
        "Nulllinie parallel zur Achse."):
        (
            "[Moment:Il] resistente con [Druckkraft:un] è lo stato di [Bruch:sg] [Querschnitt:del]"
            " nella direzione di [Biegung:sg], con le leggi [Widerstand:del] – come per "
            "[Tragsicherheit:il], con [Nulllinie:il] parallelo [Achse:al]."),
    (
        "Der Querschnitt bleibt eben (Bernoulli). Die Dehnung hängt nur vom Abstand v in "
        "Zugrichtung n ab, gemessen ab dem Schwerpunkt; die Nulllinie steht senkrecht zu n und "
        "darf schräg liegen. Zu jeder Dehnungsebene ergeben sich N, M_y und M_z durch Integration "
        "über die Fläche – als Summe über Streifen quer zu n, deren Grenzen auf jede Polygonecke "
        "fallen, und Stab für Stab."):
        (
            "[Querschnitt:Il] resta piana (Bernoulli). [Dehnung:Il] dipende solo dalla distanza v "
            "nella direzione di trazione n, misurata [Schwerpunkt:dal]; [Nulllinie:il] è "
            "perpendicolare a n e può essere inclinato. Per ogni distribuzione piana [Dehnung:dei]"
            " N, M_y e M_z risultano per integrazione sull’area – come somma su strisce "
            "trasversali a n, i cui limiti cadono su ogni [Ecke:sg] del poligono, e barra per "
            "barra."),
    (
        "Der Querschnitt bleibt eben (Bernoulli). Zu jeder Dehnungsebene ergeben sich Normalkraft "
        "und Moment aus den Spannungen über die Höhe; Zug ist positiv, das Moment bezieht sich auf"
        " die halbe Querschnittshöhe. Die Resistenzlinie ist der Rand aller zulässigen Ebenen: an "
        "ihm erreicht der Stahl ε_ud, der Beton am gedrückten Rand −ε_c2d oder, wenn der ganze "
        "Querschnitt gedrückt ist, im Punkt C −ε_c1d."):
        (
            "[Querschnitt:Il] resta piana (Bernoulli). Per ogni distribuzione piana [Dehnung:dei] "
            "[Normalkraft:il] e [Moment:il] risultano [Spannung:dai] lungo l’altezza; la trazione "
            "è positiva, [Moment:il] si riferisce a metà altezza [Querschnitt:del]. La curva di "
            "interazione è il contorno di tutte le distribuzioni ammissibili: su di esso l’acciaio"
            " raggiunge ε_ud, [Beton:il] [Rand:al] compresso −ε_c2d o, se tutta [Querschnitt:il] è"
            " compressa, nel punto C −ε_c1d."),
    (
        "Der Querschnitt ist ein {stab.profil.name}: daraus kommen die Knickspannungskurven, die "
        "nicht gewählt sind, und der Druckgurt."):
        (
            "[Querschnitt:Il] è un {stab.profil.name}: ne derivano le curve di [Knicken:sg] non "
            "scelte e [Flansch:il] compressa."),
    (
        "Der Stab hat den gezeichneten Querschnitt. Je Achse für sich: wo er gedrückt ist und eine"
        " Knicklänge hat, mindert k_c die Druckfestigkeit; um die starke Achse, wo ein Moment über"
        " eine Kipplänge wirkt, mindert k_m die Biegefestigkeit. Dann (37) mit Druck, (38) ohne. "
        "Die Normalkraft bleibt, die Momente wachsen um λ, bis die Gleichung aufgeht."):
        (
            "[Stab:Il] ha [Querschnitt:il] disegnata. Per ogni [Achse:sg] separatamente: dove è "
            "compressa e ha [Knicklänge:un], k_c riduce [Druckfestigkeit:il]; attorno [Achse:al] "
            "forte, dove [Moment:un] agisce su [Kipplänge:un], k_m riduce [Widerstand:il] "
            "[Biegung:al]. Poi (37) con compressione, (38) senza. [Normalkraft:Il] resta, "
            "[Moment:i] crescono di λ finché l’equazione è soddisfatta."),
    (
        "Der Stab hat den gezeichneten Querschnitt. Je Fall zuerst die Klasse bei N_Ed und den "
        "Momenten 1. Ordnung, dann die Widerstände nach ihr: plastisch in den Klassen 1 und 2, "
        "elastisch in Klasse 3, am wirksamen Querschnitt in Klasse 4. Je Achse das Knicken nach "
        "der Knickspannungskurve, um die starke Achse das Kippen, dann das Zusammenwirken. Die "
        "Normalkraft bleibt, die Momente wachsen, bis die Gleichung aufgeht."):
        (
            "[Stab:Il] ha [Querschnitt:il] disegnata. Per ogni caso prima [Sorte:il] con N_Ed e "
            "[Moment:i] del primo ordine, poi [Widerstand:i] secondo essa: plastiche [Sorte:nei] 1"
            " e 2, elastiche in [Sorte:sg] 3, [Querschnitt:sul] efficace in [Sorte:sg] 4. Per ogni"
            " [Achse:sg] [Knicken:il] secondo la curva di [Knicken:sg], attorno [Achse:al] forte "
            "[Kippen:il], poi l’interazione. [Normalkraft:Il] resta, [Moment:i] crescono finché "
            "l’equazione è soddisfatta."),
    "Der Verformungsnachweis braucht mindestens einen Fall.":
        "[Nachweis:Il] [Verformung:dei] richiede almeno un caso.",
    "Der Widerstand steht darum auf null.": "[Widerstand:Il] è quindi posta a zero.",
    (
        "Der gerissene Querschnitt braucht Bewehrung, Breite und statische Höhe; ohne sie gibt es "
        "keine Nulllinie."):
        (
            "[Querschnitt:Il] fessurata richiede [Bewehrung:sg], larghezza e [statische Höhe:sg]; "
            "senza di esse non esiste [Nulllinie:un]."),
    "Der kleinere Knickwiderstand": "[Widerstand:Il] [Knicken:al] minore",
    "Dicke der Decke": "Spessore [Decke:del]",
    "Dicke des Blechs": "Spessore [Blech:del]",
    "Dicke des Flanschs": "Spessore [Flansch:del]",
    "Dickster Stab der Lage": "Barra più grossa dello strato",
    "Dickster Stab der Tragrichtung": "Barra più grossa nella direzione portante",
    (
        "Die Ausmitten-Iteration darüber steht dagegen vollständig da, Durchlauf für Durchlauf: "
        "sie ist das Verfahren selbst, und dass sie einläuft, ist die Aussage des Nachweises."):
        (
            "L’iterazione [Ausmitte:del] che vi si sovrappone è invece riportata per intero, passo"
            " per passo: è [Verfahren:il] stesso, e che converga è ciò che afferma [Nachweis:il]."),
    (
        "Die Bemessungswerte der Tabellen 6 und 7 gelten für Feuchteklasse 1 und ohne stossartige "
        "Einwirkung"):
        (
            "[Bemessungswert:I] delle tabelle 6 e 7 valgono per [Feuchteklasse:il] 1 e senza "
            "[Einwirkung:sg] impulsiva"),
    (
        "Die Betondruckspannung verläuft dreieckig – null in der Nulllinie, am grössten an der "
        "gedrückten Kante. Ihre Resultierende liegt deshalb bei x/3 von dieser Kante."):
        (
            "[Spannung:Il] di compressione [Beton:del] ha andamento triangolare – nulla "
            "[Nulllinie:sul], massima [Kante:sul] compresso. La sua risultante si trova quindi a "
            "x/3 da questo [Kante:sg]."),
    "Die Dehnung ist gleichmässig – keine Nulllinie.":
        "[Dehnung:Il] è uniforme – [Nulllinie:nessun].",
    (
        "Die Dehnung wächst linear in Zugrichtung, ε = ε_m + χ·v mit v ab dem Schwerpunkt. Zu "
        "jeder Druckkraft und jedem Moment finden zwei geschachtelte Suchen ε_m und χ, wie bei der"
        " Platte. Die Ausmitten-Iteration darüber steht vollständig da, Durchlauf für Durchlauf: "
        "sie ist das Verfahren selbst, und dass sie einläuft, ist die Aussage des Nachweises."):
        (
            "[Dehnung:Il] cresce linearmente nella direzione di trazione, ε = ε_m + χ·v con v "
            "[Schwerpunkt:dal]. Per ogni [Druckkraft:sg] e ogni [Moment:sg] due ricerche annidate "
            "trovano ε_m e χ, come per [Platte:il]. L’iterazione [Ausmitte:del] che vi si "
            "sovrappone è riportata per intero, passo per passo: è [Verfahren:il] stesso, e che "
            "converga è ciò che afferma [Nachweis:il]."),
    (
        "Die Dehnungsebene wird gesucht, nicht hergeleitet. Eine ebene Dehnungsverteilung hat zwei"
        " Unbekannte – die Dehnung in der Mittelebene ε_m und die Krümmung χ – und ihnen stehen "
        "zwei Gleichgewichtsbedingungen gegenüber: N und M. Geschlossen auflösen lässt sich das "
        "nicht, weil die Werkstoffgesetze nichtlinear sind."):
        (
            "La distribuzione piana [Dehnung:dei] viene cercata, non derivata. Una distribuzione "
            "piana [Dehnung:dei] ha due incognite – [Dehnung:il] a metà altezza ε_m e "
            "[Krümmung:il] χ – a cui si contrappongono due condizioni di [Gleichgewicht:sg]: N e "
            "M. Non si può risolvere in forma chiusa, perché [Werkstoffgesetz:i] sono non lineari."),
    (
        "Die Druckzone muss klein bleiben, damit der Stahl lange fliesst, bevor der Beton versagt:"
        " dann lassen sich Schnittgrössen umlagern. Gerechnet wird die Druckzonenhöhe bei reiner "
        "Biegung, je Lage einzeln, mit dem Spannungsblock und ohne Druckbewehrung."):
        (
            "[Druckzone:Il] deve restare piccola affinché l’acciaio snervi a lungo prima che "
            "[Beton:il] ceda: allora [Schnittgrösse:i] si possono ridistribuire. Si calcola "
            "[Druckzonenhöhe:il] in [Biegung:sg] pura, per ogni strato separatamente, con "
            "[Spannungsblock:il] e senza [Bewehrung:sg] compressa."),
    "Die Eingabe '{b.name}' steht einmal als {vorhanden_b_name} und einmal als {b.wert_id} da.":
        "[Eingabe:Il] «{b.name}» compare sia come {vorhanden_b_name} sia come {b.wert_id}.",
    "Die Fläche des Betons ist ohne die Stäbe in ihm; das Blech liegt an seinem Rand.":
        "L’area [Beton:del] esclude le barre in esso; [Blech:il] si trova sul suo [Rand:sg].",
    (
        "Die Grenze hängt an der Fliessgrenze: mit der Vorgabe k = 0.35 ist sie bei B500 0.35, bei"
        " B700B 0.25. Ohne Nachweis des Verformungsvermögens gilt sie nur mit einem Stahl der "
        "Duktilitätsklasse B oder C und mit Beton bis C50/60. Mehr als k = {HOECHSTENS:g} lässt "
        "das Werkzeug nicht zu, darüber rät 4.1.4.2.6 ab."):
        (
            "Il limite dipende [Fliessgrenze:dal]: con il valore predefinito k = 0.35 vale 0.35 "
            "per B500 e 0.25 per B700B. Senza [Nachweis:un] [Verformungsvermögen:del] vale solo "
            "con un acciaio di [Sorte:sg] di [Duktilität:sg] B o C e con [Beton:un] fino a C50/60."
            " Lo strumento non ammette più di k = {HOECHSTENS:g}; oltre, 4.1.4.2.6 lo sconsiglia."),
    (
        "Die Grenze nach Gl. (102) gilt für den Augenblick, in dem der Riss entsteht. Liegt die "
        "quasi-ständige Beanspruchung darüber – bei einer Platte im Feld der Regelfall –, hält die"
        " Bewehrung die verlangte Rissbreite nach Tabelle 17, Fussnote 1 nur mit mehr Stahl ein, "
        "als die Formel verlangt; wie viel, sagt die Norm nicht. Das Werkzeug prüft das nicht."):
        (
            "Il limite secondo l’eq. (102) vale per l’istante in cui si forma [Riss:il]. Se "
            "l’effetto quasi permanente [Einwirkung:dei] è superiore – caso usuale per [Platte:un]"
            " in [Feld:sg] –, [Bewehrung:il] rispetta [Rissbreite:il] richiesta secondo la tabella"
            " 17, annotazione 1 solo con più acciaio di quanto richieda la formula; quanto, "
            "[Norm:il] non lo dice. Lo strumento non lo controlla."),
    (
        "Die Normalkraft liegt jenseits dessen, was der Querschnitt ganz gezogen oder ganz "
        "gedrückt aufnimmt – es gibt keinen Zustand mit diesem N."):
        (
            "[Normalkraft:Il] va oltre ciò che [Querschnitt:il] sopporta interamente tesa o "
            "interamente compressa – non esiste alcuno stato con questo N."),
    (
        "Die Normalkraft liegt jenseits dessen, was der Querschnitt gleichmässig gedehnt aufnimmt "
        "– es gibt keinen Bruchzustand mit diesem N."):
        (
            "[Normalkraft:Il] va oltre ciò che [Querschnitt:il] sopporta con [Dehnung:un] uniforme"
            " – non esiste alcuno stato di [Bruch:sg] con questo N."),
    (
        "Die Nulllinie steht senkrecht zur Zugrichtung, {abstand:.1f} mm auf der Druckseite des "
        "Schwerpunkts."):
        (
            "[Nulllinie:Il] è perpendicolare alla direzione di trazione, {abstand:.1f} mm sul lato"
            " compresso [Schwerpunkt:del]."),
    (
        "Die Nulllinie steht senkrecht zur Zugrichtung, {abstand:.1f} mm auf der Zugseite des "
        "Schwerpunkts."):
        (
            "[Nulllinie:Il] è perpendicolare alla direzione di trazione, {abstand:.1f} mm sul lato"
            " teso [Schwerpunkt:del]."),
    (
        "Die Spannglieder mit Vordehnung drücken den Beton schon ohne Last, je mit ihrer Kraft "
        "nach allen Verlusten an ihrer Stelle: am Bruttoquerschnitt eine Normalkraft und ein "
        "Moment. Ihre Spannung an der Ecke, die reisst, kommt zu der aus der Einwirkung."):
        (
            "[Spannglied:I] con predeformazione comprimono già [Beton:il] senza [Last:sg], ognuno "
            "con la sua forza dopo tutte le perdite nella sua posizione: [Querschnitt:sul] lorda "
            "[Normalkraft:un] e [Moment:un]. [Spannung:Il] che producono [Ecke:nel] in cui si "
            "forma [Riss:il] si somma a quella dovuta [Einwirkung:al]."),
    "Die Spannungen gelten mit der Nulllinie parallel zu y oder z und sind darum nur genähert.":
        (
            "[Spannung:I] valgono con [Nulllinie:il] parallelo a y o z e sono quindi solo "
            "approssimate."),
    (
        "Die Stütze hat den gezeichneten Querschnitt und ist an ihren Enden seitlich "
        "unverschieblich gehalten. Vorweg der Querschnitt: seine Art nach Tabelle 7, was 5.3.1 und"
        " 5.3.2 von ihm verlangen und was er plastisch trägt. Je Fall knickt die Achse ohne Moment"
        " nach (15): die Normalkraft gegen χ_K N_pl,Rd. Um die Achse mit Moment wächst es nach "
        "(24), dazu kommt die Ersatzimperfektion der Tabelle 7; (25) hält das Moment 2. Ordnung "
        "gegen μ_d M_pl,Rd aus rechteckigen Spannungsblöcken. Zweiachsig zählen beide Achsen "
        "linear zusammen."):
        (
            "[Stütze:Il] ha [Querschnitt:il] disegnata ed è trattenuto lateralmente in modo "
            "inamovibile alle sue estremità. Anzitutto [Querschnitt:il]: il suo tipo secondo la "
            "tabella 7, ciò che 5.3.1 e 5.3.2 ne richiedono e ciò che porta plasticamente. Per "
            "ogni caso [Knicken:il] attorno [Achse:al] senza [Moment:sg] segue (15): "
            "[Normalkraft:il] rispetto a χ_K N_pl,Rd. Attorno [Achse:al] con [Moment:sg] questo "
            "cresce secondo (24), e vi si aggiunge [Ersatzimperfektion:il] della tabella 7; (25) "
            "limita [Moment:il] del secondo ordine a μ_d M_pl,Rd ricavato [Spannungsblock:dai]. "
            "Biassialmente entrambi [Achse:i] si sommano linearmente."),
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
            "[Verformung:Il] è calcolata in modo preciso, con la parabola e con "
            "[Bemessungswert:il] [Elastizitätsmodul:del] E_cd = E_cm/γ_cE: per elementi compressi "
            "con effetti del secondo ordine SIA 262:2025, 4.2.1.17 indica come valore usuale γ_cE "
            "= 1.2. Il capitolo sceglie [Kriechzahl:il] e i valori. [Kriechen:Il] rende più "
            "cedevole [Beton:il]: si deforma di più, [Ausmitte:il] del secondo ordine cresce e "
            "[Stab:il] si instabilizza prima – φ = 0 sarebbe allora a sfavore di sicurezza. Nel "
            "campo [Last:dei] di servizio la parabola differisce appena dalla legge lineare, "
            "vicino [Last:al] limite in modo considerevole, ed è proprio lì che si decide se "
            "esiste ancora una configurazione di [Gleichgewicht:sg]. [Spannungsblock:Il] qui non "
            "esiste: con esso, su tratti piatti ogni [Krümmung:sg] porterebbe lo stesso "
            "[Moment:sg] e [Ausmitte:il] non sarebbe univoca."),
    "Die Widerstände gelten mit der Nulllinie parallel zu y oder z und sind darum nur genähert.":
        (
            "[Widerstand:I] valgono con [Nulllinie:il] parallelo a y o z e sono quindi solo "
            "approssimate."),
    "Die beiden Dehnungsebenen – ε_m im Schwerpunkt, χ positiv mit Zug unten":
        (
            "Le due distribuzioni piane [Dehnung:dei] – ε_m [Schwerpunkt:nel], χ positivo con "
            "trazione in basso"),
    (
        "Die grösste Kraft im Glied: mit Verbund bis zur Fliessgrenze, ohne Verbund die nach dem "
        "Spannen"):
        (
            "La forza massima [Spannglied:nel]: con [Verbund:sg] fino [Fliessgrenze:al], senza "
            "[Verbund:sg] quella dopo il tesaggio"),
    (
        "Dieselbe Wahl wie die Tragsicherheit: der Momentenwiderstand bei der Druckkraft kommt aus"
        " deren Resistenzlinie."):
        (
            "La stessa scelta [Tragsicherheit:del]: [Moment:il] resistente con [Druckkraft:il] "
            "proviene dalla sua curva di interazione."),
    (
        "Doppelsymmetrisch heisst: je Werkstoff liegt der Schwerpunkt höchstens "
        "{vs.SYMMETRIE_VERSATZ:g} mm neben der Mitte des Profils, und |I_yz| erreicht höchstens "
        "{vs_symmetrie_i_yz:g} % von √(I_y I_z). Die Theorie 2. Ordnung gilt immer, auch wo (21) "
        "sie erliesse; die Imperfektion wächst mit ω = 1 und wirkt zweiachsig in beiden Achsen "
        "zugleich. μ_d höchstens 1: ob das Moment aus der Normalkraft selbst entsteht, weiss das "
        "Werkzeug nicht. Zweiachsig gilt die Grenze von (25) für die Summe – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "Doppiamente simmetrico significa: per ogni [Werkstoff:sg] [Schwerpunkt:il] si trova "
            "al massimo a {vs.SYMMETRIE_VERSATZ:g} mm dal centro [Profil:del], e |I_yz| raggiunge "
            "al massimo {vs_symmetrie_i_yz:g} % di √(I_y I_z). La teoria del secondo ordine vale "
            "sempre, anche dove (21) la escluderebbe; l’imperfezione cresce con ω = 1 e agisce "
            "biassialmente secondo entrambi [Achse:i] contemporaneamente. μ_d al massimo 1: se "
            "[Moment:il] nasca [Normalkraft:dal] stesso, lo strumento non lo sa. Biassialmente il "
            "limite di (25) vale per la somma – per impostazione, non verificato [Norm:nel]."),
    (
        "Doppelsymmetrisch: je Werkstoff liegt der Schwerpunkt in der Mitte des Profils, und I_yz "
        "ist null."):
        (
            "Doppiamente simmetrico: per ogni [Werkstoff:sg] [Schwerpunkt:il] si trova al centro "
            "[Profil:del], e I_yz è nullo."),
    (
        "Doppelsymmetrisches I, Knicken aus der Ebene und Kippen nicht verhindert – y die starke "
        "Achse des Profils"):
        (
            "I doppiamente simmetrico, [Knicken:il] laterale e [Kippen:il] non impediti – y "
            "[Achse:il] forte [Profil:del]"),
    (
        "Drei Festlegungen stecken in jeder Zahl unten, und alle drei sind Auslegung der Norm und "
        "nicht Rechnung. Erstens das Kriechen: angesetzt wird das φ dieses Kapitels. Ein grösseres"
        " φ weicht den Beton auf, die Druckzone wächst, der Hebelarm wird kleiner und die "
        "Stahlspannung damit grösser; mit φ = 0 gehen die Spannungen zurück, und der Nachweis geht"
        " leichter auf. Mit dem Spannungsblock hängt kein Gesetz am Modul – dort wirkt φ nicht."):
        (
            "Tre scelte stanno in ogni numero sotto, e tutte e tre sono interpretazione [Norm:del]"
            " e non [Berechnung:sg]. Primo, [Kriechen:il]: si applica il φ di questo capitolo. Un "
            "φ maggiore rende più cedevole [Beton:il], [Druckzone:il] cresce, [Hebelarm:il] "
            "diminuisce e [Spannung:il] dell’acciaio aumenta quindi; con φ = 0 [Spannung:i] "
            "diminuiscono e [Nachweis:il] è soddisfatta più facilmente. Con [Spannungsblock:il] "
            "nessuna legge dipende dal modulo – lì φ non ha effetto."),
    (
        "Drittens die Grenze: σ_s,adm = f_yd − 80 N/mm², mit dem Bemessungswert, wie ihn die Norm "
        "in Tabelle 17 ausdrücklich nennt – für B500 sind das 355 N/mm². Das ist etwas anderes als"
        " das Fliessplateau oben: dort geht es darum, was der Stahl tut, hier darum, wie viel "
        "Abstand man davon verlangt."):
        (
            "Terzo, il limite: σ_s,adm = f_yd − 80 N/mm², con [Bemessungswert:il], come [Norm:il] "
            "indica espressamente nella tabella 17 – per B500 sono 355 N/mm². È qualcosa di "
            "diverso dal plateau di snervamento sopra: lì si tratta di ciò che fa l’acciaio, qui "
            "di quanto margine se ne richiede."),
    "Druck allein, ohne Knicken": "Compressione sola, senza [Knicken:sg]",
    "Druck im Holz, ohne Knicken": "Compressione [Holz:nel], senza [Knicken:sg]",
    (
        "Druck und zweiachsige Biegung im Stab – N_K,Rd das kleinere, M_Rd um die starke Achse "
        "M_D,Rd"):
        (
            "Compressione e [Biegung:sg] biassiale [Stab:nel] – N_K,Rd la minore, M_Rd attorno "
            "[Achse:al] forte M_D,Rd"),
    "Druckfeld": "Campo di compressione",
    (
        "Druckgurt: der Flansch {gurt.b:.0f} × {gurt.t_f:.1f} mm und ein Drittel der gedrückten "
        "Höhe {stege}, {drittel:.1f} × {gurt.t_w:.1f} mm."):
        (
            "[Flansch:Sg] compressa: [Flansch:il] {gurt.b:.0f} × {gurt.t_f:.1f} mm e un terzo "
            "dell’altezza compressa {stege}, {drittel:.1f} × {gurt.t_w:.1f} mm."),
    "Druckspannung": "[Spannung:Sg] di compressione",
    "Druckwiderstand am wirksamen Querschnitt":
        "[Widerstand:Sg] a compressione [Querschnitt:sul] efficace",
    "Druckwiderstand des Querschnitts, je Baustahl mit seinem f_y":
        "[Widerstand:Sg] a compressione [Querschnitt:del], ogni [Baustahl:sg] con il suo f_y",
    "Druckwiderstand eines Holzquerschnitts":
        "[Widerstand:Sg] a compressione di [Querschnitt:un] in [Holz:sg]",
    "Druckwiderstand in Klasse 4, am wirksamen Querschnitt":
        "[Widerstand:Sg] a compressione in [Sorte:sg] 4, [Querschnitt:sul] efficace",
    "Druckwiderstand in Klasse {klasse}": "[Widerstand:Sg] a compressione in [Sorte:sg] {klasse}",
    "Druckwiderstand, Σ A · f je Werkstoff":
        "[Widerstand:Sg] a compressione, Σ A · f per [Werkstoff:sg]",
    "Druckwiderstand, Σ f A je Werkstoff":
        "[Widerstand:Sg] a compressione, Σ f A per [Werkstoff:sg]",
    "Druckwiderstand: Σ A · f gedrückt": "[Widerstand:Sg] a compressione: Σ A · f compresso",
    (
        "Druckzone als Spannungsblock der Höhe 0.85·x mit durchgehend {self.beton_satz.beton}; "
        "gedrückter Stahl bleibt unberücksichtigt. Die Bewehrung ist je Seite zu einer Lage "
        "zusammengefasst, das Moment bezieht sich auf die halbe Querschnittshöhe."):
        (
            "[Druckzone:Sg] come [Spannungsblock:un] di altezza 0.85·x con {self.beton_satz.beton}"
            " costante; l’acciaio compresso non è considerato. [Bewehrung:Il] è riunita in un solo"
            " strato per lato, e [Moment:il] è riferito a metà altezza [Querschnitt:del]."),
    "Druckzonenhöhe aus dem Kräftegleichgewicht":
        "[Druckzonenhöhe:Sg] [Gleichgewicht:dal] delle forze",
    "Druckzonenhöhe bei reiner Biegung": "[Druckzonenhöhe:Sg] in [Biegung:sg] pura",
    "Duktilität je Richtung": "[Duktilität:Sg] per direzione",
    "Duktilitätsnachweis – {querschnitt.name}":
        "[Nachweis:Sg] di [Duktilität:sg] – {querschnitt.name}",
    "Durchbiegung mit E_cm": "[Durchbiegung:Sg] con E_cm",
    "Dübel für volle Verdübelung": "[Dübel:Pl] per [Verdübelung:sg] completa",
    "Dübel zwischen dem Schnitt und dem Momentennullpunkt":
        "[Dübel:Pl] tra [Schnitt:il] e il punto di [Moment:sg] nullo",
    "Eckpunkt": "Vertice",
    "Eckpunkte der Resistenzlinie aus Handrechnung":
        "Vertici della curva di interazione [Handrechnung:dal]",
    (
        "Ein Baustahl ist S420 oder S460, aber x_p/h = {b.x_p:.1f}/{b.h:.1f} = {b.verhaeltnis:.3f}"
        " ≤ {vw.BETA_AB:g}: β = 1."):
        (
            "[Baustahl:Un] è S420 o S460, ma x_p/h = {b.x_p:.1f}/{b.h:.1f} = {b.verhaeltnis:.3f} ≤"
            " {vw.BETA_AB:g}: β = 1."),
    (
        "Ein Querschnitt kann Schnittgrössen umlagern, wenn die Bewehrung fliesst, bevor der Beton"
        " bricht – dann ist die Druckzone klein. Gemessen wird das an x/d bei reiner Biegung: x "
        "ist der Abstand der Nulllinie vom gedrücktesten Betonpunkt, d der des Schwerpunkts der "
        "Zugbewehrung, beide senkrecht zur Nulllinie. Zur Zugbewehrung zählen die gedehnten Stäbe "
        "auf der gezogenen Seite des Schwerpunkts; liegen dort verschiedene Stähle, gilt die "
        "Grenze des festesten."):
        (
            "[Querschnitt:Un] può ridistribuire [Schnittgrösse:i] se [Bewehrung:il] snerva prima "
            "che [Beton:il] si rompa – [Druckzone:il] è allora piccola. Lo si misura con x/d in "
            "[Biegung:sg] pura: x è la distanza [Nulllinie:del] dal punto più compresso "
            "[Beton:del], d quella [Schwerpunkt:del] [Zugbewehrung:del], entrambe perpendicolari "
            "[Nulllinie:al]. [Zugbewehrung:Il] comprende le barre allungate sul lato teso "
            "[Schwerpunkt:del]; se vi si trovano acciai diversi, vale il limite del più "
            "resistente."),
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
            "[Spannglied:Un] inclinato porta, con la sua forza verticale F·sin β_p, una parte "
            "[Querkraft:del] V_z; se β_p è positivo, essa agisce come un V_z positivo. Se in "
            "[Lastfall:un] agisce come il suo V_z, contribuisce a portarlo, con la forza dopo "
            "tutte le perdite P∞; se agisce in senso contrario, si aggiunge, con la forza massima "
            "[Spannglied:nel] P_max. [Wand:I] portano il resto, e [Torsion:nel] manca loro "
            "[Moment:il] delle forze verticali rispetto [Schwerpunkt:al]. L’equazione (50) "
            "attribuisce la parte così portata [Widerstand:al]; qui essa riduce la forza "
            "[Wand:dei] – al limite è lo stesso, e solo così si ripartisce su più [Wand:pl]."),
    (
        "Ein zu schwach bewehrter Querschnitt reisst und versagt im selben Augenblick. Darum muss "
        "der bewehrte Querschnitt mehr tragen als der unbewehrte im Augenblick des Risses: M_Rd "
        "bei N = 0 mindestens das Rissmoment. Das Rissmoment gehört dem ungerissenen "
        "Bruttoquerschnitt; bei unsymmetrischer Form mit dem Deviationsmoment."):
        (
            "[Querschnitt:Un] armata troppo debolmente cede già alla fessurazione. Perciò "
            "[Querschnitt:il] armata deve portare più di quella non armata nell’istante della "
            "fessurazione: M_Rd con N = 0 almeno pari [Rissmoment:al]. [Rissmoment:Il] è quello "
            "[Querschnitt:del] lorda non fessurata; per una forma non simmetrica, con il prodotto "
            "d’inerzia."),
    "Einachsig bleibt die Nulllinie waagrecht, und M_z zählt nicht – wie in der Tragsicherheit.":
        (
            "Nel caso monoassiale [Nulllinie:il] resta orizzontale e M_z non conta – come per "
            "[Tragsicherheit:il]."),
    (
        "Einachsig: nachgewiesen wird M_y. Das M_z = {pl_m_z:.1f} kNm, das der unsymmetrische "
        "Querschnitt dabei weckt, wird übergangen."):
        (
            "Monoassiale: [Nachweis:il] riguarda M_y. Il M_z = {pl_m_z:.1f} kNm che "
            "[Querschnitt:il] non simmetrica genera in tal caso viene trascurato."),
    (
        "Einachsig: nachgewiesen wird M_y. Das M_z = {punkt_m_z:.1f} kNm, das der unsymmetrische "
        "Querschnitt dabei weckt, wird übergangen."):
        (
            "Monoassiale: [Nachweis:il] riguarda M_y. Il M_z = {punkt_m_z:.1f} kNm che "
            "[Querschnitt:il] non simmetrica genera in tal caso viene trascurato."),
    "Eine Resistenzlinie gibt es mit {arten} – nicht mit «{art}».":
        "Una curva di interazione esiste con {arten} – non con «{art}».",
    (
        "Eine aufgezwungene Krümmung erzeugt beim Reissen ein Moment, das die Bewehrung übernehmen"
        " muss – ohne über die zulässige Stahlspannung zu kommen. Nicht zu verwechseln mit dem "
        "Nachweis gegen sprödes Versagen: dort steht der Biegewiderstand gegen das Rissmoment, "
        "hier die Stahlspannung gegen ihre Grenze."):
        (
            "[Krümmung:Un] imposta genera, alla fessurazione, [Moment:un] che [Bewehrung:il] deve "
            "riprendere – senza superare [Spannung:il] ammissibile nell’acciaio. Da non confondere"
            " con [Nachweis:il] contro [Bruch:il] fragile: là [Biegewiderstand:il] è confrontata "
            "con [Rissmoment:il], qui [Spannung:il] nell’acciaio con il suo limite."),
    (
        "Eine aufgezwungene oder behinderte Verkürzung zieht den Querschnitt, bis er reisst. Die "
        "Kraft, die der Beton dabei abgibt, muss die Bewehrung übernehmen – ohne über die "
        "zulässige Stahlspannung zu kommen; so bleiben die Risse fein. Nicht zu verwechseln mit "
        "dem Nachweis gegen sprödes Versagen: dort steht der Widerstand gegen die "
        "Rissbeanspruchung."):
        (
            "Un accorciamento impresso o impedito tende [Querschnitt:il] fino alla fessurazione. "
            "La forza che [Beton:il] cede in tal modo deve essere ripresa [Bewehrung:dal] – senza "
            "superare [Spannung:il] ammissibile nell’acciaio; così [Riss:i] restano sottili. Da "
            "non confondere con [Nachweis:il] contro [Bruch:il] fragile: là [Widerstand:il] è "
            "confrontata con [Schnittgrösse:il] di fessurazione."),
    (
        "Eine verschmierte Linie mit ihrer Fläche von Hand hat keinen Durchmesser – sie bekommt "
        "einen fiktiven, als lägen ihre Stäbe 150 mm auseinander (Annahme). Eine aus ⌀ und Teilung"
        " behält ihren ⌀."):
        (
            "Una linea distribuita con l’area inserita a mano non ha diametro – ne riceve uno "
            "fittizio, come se le sue barre distassero 150 mm ([Annahme:sg]). Una linea definita "
            "da ⌀ e [Teilung:sg] mantiene il suo ⌀."),
    "Einwirkung 1. Ordnung, ohne Imperfektion; eine Knicklänge null heisst gehalten":
        (
            "[Einwirkung:Sg] del primo ordine, senza imperfezione; [Knicklänge:un] nulla significa"
            " vincolato"),
    "Einwirkung 1. Ordnung, ohne Imperfektionen; eine Länge null heisst gehalten":
        (
            "[Einwirkung:Sg] del primo ordine, senza imperfezioni; una lunghezza nulla significa "
            "vincolato"),
    "Einwirkung im normierten Diagramm": "[Einwirkung:Sg] [Diagramm:nel] normalizzato",
    "Einwirkung und Stab": "[Einwirkung:Sg] e [Stab:sg]",
    "Einwirkung und Stab – eine Länge null heisst gehalten":
        "[Einwirkung:Sg] e [Stab:sg] – una lunghezza nulla significa vincolato",
    "Einwirkung und Stütze": "[Einwirkung:Sg] e [Stütze:sg]",
    "Einwirkung und System": "[Einwirkung:Sg] e sistema",
    "Elastischer Widerstand in Klasse 3": "[Widerstand:Sg] elastica in [Sorte:sg] 3",
    "Elastisches Widerstandsmoment": "[Widerstandsmoment:Sg] elastico",
    "Elastisches Widerstandsmoment um {s}, ganzer Querschnitt":
        "[Widerstandsmoment:Sg] elastico attorno a {s}, [Querschnitt:sg] intera",
    "Elastisches Widerstandsmoment, ganzer Querschnitt":
        "[Widerstandsmoment:Sg] elastico, [Querschnitt:sg] intera",
    "Erfüllungsgrad bei fester Normalkraft und fester Richtung":
        "[Erfüllungsgrad:Sg] con [Normalkraft:sg] fisso e direzione fissa",
    "Erfüllungsgrad bei fester Normalkraft – einachsig um y":
        "[Erfüllungsgrad:Sg] con [Normalkraft:sg] fisso – monoassiale attorno a y",
    "Ersatzimperfektion": "[Ersatzimperfektion:Sg]",
    "Ersatzimperfektion um {achse}, Kurve {k.kurve}, Spalte EE":
        "[Ersatzimperfektion:Sg] attorno a {achse}, curva {k.kurve}, colonna EE",
    "Ersatzimperfektion um {a}: Kurve {kurve}, L/{b.nenner:g}":
        "[Ersatzimperfektion:Sg] attorno a {a}: curva {kurve}, L/{b.nenner:g}",
    (
        "Erzeugt die gefundene Ebene die Einwirkung nicht, gibt es zu ihr keine Ebene, und der "
        "Nachweis sagt das, statt die Probe abzuhaken. Das kommt vor, wo ein Gesetz springt wie "
        "der Spannungsblock: bei viel Druck und wenig Moment liegt der Block immer ganz an einem "
        "Rand und gibt mehr Moment, als einwirkt."):
        (
            "Se la distribuzione piana trovata non genera [Einwirkung:il], per essa non esiste "
            "alcuna distribuzione piana, e [Nachweis:il] lo dice invece di spuntare il controllo. "
            "Ciò accade dove [Werkstoffgesetz:un] presenta un salto, come [Spannungsblock:il]: con"
            " molta compressione e poco [Moment:sg], il blocco si trova sempre interamente su "
            "[Rand:un] e dà più [Moment:sg] di quanto agisca."),
    "Es gibt keine Schubwand, die Querkraft oder Torsion aufnehmen könnte.":
        "Non c’è [Schubwand:nessun] che possa riprendere [Querkraft:il] o [Torsion:il].",
    "Exponent der Interaktion": "Esponente di interazione",
    "Festigkeiten": "[Widerstand:Pl]",
    "Festigkeiten im plastischen Zustand – der Beton nur gedrückt{blech}":
        "[Widerstand:Pl] allo stato plastico – [Beton:il] solo compresso{blech}",
    "Festigkeiten je Werkstoff": "[Widerstand:Pl] per [Werkstoff:sg]",
    "Festigkeiten wie in den Kennzahlen: {teile}.":
        "[Widerstand:Pl] come negli indicatori: {teile}.",
    "Fliessgrenze des Profils": "[Fliessgrenze:Sg] [Profil:del]",
    (
        "Fliesst die Bewehrung, bleibt ihre Spannung am Plateau stehen, während die Dehnung "
        "weiterwächst. Verglichen wird dann die Dehnung: ε_s gegen ε_s,adm = σ_s,adm / E_s. "
        "Solange der Stahl elastisch bleibt, ist das genau der Spannungsvergleich; fliesst er, "
        "fällt der Nachweis durch, und zwar um so deutlicher, je weiter er gedehnt ist."):
        (
            "Se [Bewehrung:il] snerva, la sua [Spannung:sg] resta ferma sul plateau mentre "
            "[Dehnung:il] continua a crescere. Si confronta allora [Dehnung:il]: ε_s rispetto a "
            "ε_s,adm = σ_s,adm / E_s. Finché l’acciaio resta elastico, è esattamente il confronto "
            "delle [Spannung:pl]; se snerva, [Nachweis:il] non è soddisfatta, e tanto più "
            "nettamente quanto più è allungato."),
    "Fläche aus Baustahl": "Area [Baustahl:del]",
    "Fläche des Blechs über die Breite b": "Area [Blech:del] sulla larghezza b",
    "Fläche des Druckgurts": "Area [Flansch:del] compressa",
    "Fläche und Festigkeit je Werkstoff": "Area e [Widerstand:sg] per [Werkstoff:sg]",
    "Folge läuft nicht ein → keine Gleichgewichtslage unter dieser Druckkraft.":
        (
            "La successione non converge → nessuna posizione di [Gleichgewicht:sg] sotto questa "
            "[Druckkraft:sg]."),
    "Für den Längsschub fehlt noch {self.kennzahlen.laengsschub.fehlt_in_worten} – {KACHEL}.":
        (
            "Per [Längsschub:il] manca ancora {self.kennzahlen.laengsschub.fehlt_in_worten} – "
            "{KACHEL}."),
    "Ganz einbetoniert: das lokale Beulen braucht keinen Nachweis (5.3.1.7).":
        (
            "Interamente rivestito di [Beton:sg]: [Beulen:il] locale non richiede [Nachweis:sg] "
            "(5.3.1.7)."),
    "Gedrückt und frei gezeichnet: {namen} – höchstens Klasse {klasse}.":
        "Compresso e disegnato liberamente: {namen} – al massimo [Sorte:sg] {klasse}.",
    (
        "Gedrückt und frei gezeichnet: {namen} – wie sie gehalten sind, weiss das Werkzeug nicht: "
        "über Klasse 2."):
        (
            "Compresso e disegnato liberamente: {namen} – lo strumento non sa come sono vincolati:"
            " oltre [Sorte:il] 2."),
    "Gefundene Dehnungsebene": "Distribuzione piana [Dehnung:dei] trovata",
    "Gefundene Dehnungsebene: Zugrichtung, Dehnung im Schwerpunkt, Krümmung":
        (
            "Distribuzione piana [Dehnung:dei] trovata: direzione della trazione, [Dehnung:sg] "
            "[Schwerpunkt:nel], [Krümmung:sg]"),
    (
        "Gehalten, L_K,{a} = 0: das Moment wächst nicht, ohne Imperfektion – M_{a},Ed,II = "
        "|M_{a},Ed| = {b_m:.1f} kNm."):
        (
            "Vincolato, L_K,{a} = 0: [Moment:il] non cresce, senza imperfezione – M_{a},Ed,II = "
            "|M_{a},Ed| = {b_m:.1f} kNm."),
    "Gehalten, L_K,{a} = 0: kein Knicken um {a}, χ_K = 1.":
        "Vincolato, L_K,{a} = 0: [Knicken:nessun] attorno a {a}, χ_K = 1.",
    (
        "Gemindert: {namen}. Ein Teil eines Blechs zählt mit 1 − ρ; in den Tabellen steht, was die"
        " Querkraft nimmt, mit negativer Kraft."):
        (
            "Ridotti: {namen}. Una parte di [Blech:un] conta con 1 − ρ; nelle tabelle compare, con"
            " forza negativa, ciò che prende [Querkraft:il]."),
    (
        "Gerechnet mit voller Verdübelung, wie 5.1.2.1 es annimmt: Stahl und Beton tragen "
        "zusammen, ohne Schlupf."):
        (
            "Calcolato con [Verdübelung:sg] completa, come assume 5.1.2.1: acciaio e [Beton:sg] "
            "portano insieme, senza movimento relativo."),
    (
        "Gerechnet wird am gerissenen Querschnitt: der Beton nimmt keinen Zug auf (SIA 262:2025, "
        "4.1.4.1.4), die Bewehrung wirkt auf Zug und auf Druck. Jeder gezogene Stab hält gegen "
        "seine Grenze; massgebend ist der mit dem kleinsten Erfüllungsgrad."):
        (
            "Si calcola [Querschnitt:sul] fessurata: [Beton:il] non porta trazione (SIA 262:2025, "
            "4.1.4.1.4), [Bewehrung:il] agisce a trazione e a compressione. Ogni barra tesa è "
            "confrontata con il proprio limite; è determinante quella con [Erfüllungsgrad:il] "
            "minimo."),
    (
        "Gerechnet wird am gerissenen Querschnitt: der Beton nimmt keinen Zug auf (SIA 262:2025, "
        "4.1.4.1.4). Die Bewehrung wirkt auf Zug und auf Druck – nur in der Handrechnung zählt die"
        " gedrückte nicht. Gemessen wird an der am stärksten gezogenen Lage.{mehrere}"):
        (
            "Si calcola [Querschnitt:sul] fessurata: [Beton:il] non porta trazione (SIA 262:2025, "
            "4.1.4.1.4). [Bewehrung:Il] agisce a trazione e a compressione – solo "
            "[Handrechnung:nel] quella compressa non conta. Si misura allo strato più "
            "teso.{mehrere}"),
    (
        "Gesucht wird die Ebene, die N, M_y und M_z zugleich trägt. Zu einer festen Zugrichtung n "
        "ist es dieselbe Aufgabe wie bei der Platte: zwei geschachtelte Suchen finden ε_0 und κ, "
        "mit denen N und das Moment um die Nulllinie stimmen, {wie_gesucht_suche}. Übrig bleibt "
        "das Moment entlang der Nulllinie; die Zugrichtung wird gedreht, bis auch es stimmt – bei "
        "einem symmetrischen Querschnitt steht sie senkrecht zum Moment, bei einem unsymmetrischen"
        " nicht. Nachgewiesen wird das Ergebnis: die Probe, dass die Ebene die Einwirkung erzeugt."):
        (
            "Si cerca la distribuzione piana che porta insieme N, M_y e M_z. Per una direzione di "
            "trazione n fissa è lo stesso compito che per [Platte:il]: due ricerche annidate "
            "trovano ε_0 e κ per cui N e [Moment:il] attorno [Nulllinie:al] coincidono, "
            "{wie_gesucht_suche}. Resta [Moment:il] lungo [Nulllinie:il]; la direzione di trazione"
            " viene ruotata finché coincide anch’esso – se [Querschnitt:il] è simmetrica, è "
            "perpendicolare [Moment:al], altrimenti no. Viene controllato [Ergebnis:il]: la prova "
            "che la distribuzione piana generi [Einwirkung:il]."),
    (
        "Gesucht wird die grösste Druckkraft mit Gleichgewichtslage. Die gewollte Ausmitte e_1d "
        "bleibt dabei fest – sie gehört zum System und nicht zur Last, M_Ed,1 wächst also mit. Bei"
        " N = 0 trägt der Stab immer; von dort aus wird das Fenster halbiert, bis getragene und "
        "nicht getragene Kraft zusammenfallen."):
        (
            "Si cerca la massima [Druckkraft:sg] con posizione di [Gleichgewicht:sg]. "
            "[Ausmitte:Il] voluta e_1d resta fissa – appartiene al sistema e non [Last:al], quindi"
            " M_Ed,1 cresce con essa. Con N = 0 [Stab:il] porta sempre; da lì l’intervallo viene "
            "dimezzato finché la forza portata e quella non portata coincidono."),
    (
        "Gesucht wird in zwei geschachtelten Suchen, {wie_gesucht_suche}. Innen: zu einer "
        "festgehaltenen Krümmung χ wird ε_m gesucht, bis N_int die verlangte Normalkraft trifft – "
        "das geht sicher, weil mehr Dehnung immer mehr Zug bedeutet. Aussen: mit diesem ε_m bleibt"
        " ein Moment übrig, und χ wird gesucht, bis auch M_int stimmt – hier trägt die Monotonie, "
        "dass mehr Krümmung mehr Moment heisst."):
        (
            "Si cerca con due ricerche annidate, {wie_gesucht_suche}. Interna: per [Krümmung:un] χ"
            " fissata si cerca ε_m finché N_int raggiunge [Normalkraft:il] richiesto – ciò riesce "
            "sicuramente, perché più [Dehnung:sg] significa sempre più trazione. Esterna: con "
            "questo ε_m resta [Moment:un], e si cerca χ finché anche M_int coincide – qui regge la"
            " monotonia per cui più [Krümmung:sg] significa più [Moment:sg]."),
    "Gewollte Ausmitte": "[Ausmitte:Sg] voluta",
    "Gewollte Ausmitte und Ausmitte 2. Ordnung – allgemein":
        "[Ausmitte:Sg] voluta ed [Ausmitte:sg] del secondo ordine – caso generale",
    "Gezogene Bewehrung, je Element der ungünstigste Stab":
        "[Bewehrung:Sg] tesa, per elemento la barra più sfavorevole",
    "Gleichmässiger Druck, ohne Bewehrung": "Compressione uniforme, senza [Bewehrung:sg]",
    "Grenzen": "Limiti",
    "Grenzkraft des Stabes": "Forza limite [Stab:del]",
    "Grösste Druckkraft": "[Druckkraft:Sg] massima",
    "Grösste Kraft eines geneigten Spannglieds": "Forza massima di [Spannglied:un] inclinato",
    "Grösste Kraft im Glied, {g.name}": "Forza massima [Spannglied:nel], {g.name}",
    "Grösste Zugdehnung in der Bewehrung": "Massima [Dehnung:sg] di trazione [Bewehrung:nel]",
    "Grösste Zugkraft": "[Zugkraft:Sg] massima",
    "Grösste Zugspannung in der Bewehrung": "Massima [Spannung:sg] di trazione [Bewehrung:nel]",
    "Hilfsgrösse der Nulllinie": "Grandezza ausiliaria [Nulllinie:del]",
    "Hilfswert beim Knicken": "Valore ausiliario per [Knicken:il]",
    "Hilfswert um {a}, β_c für {self.holz.art.value}":
        "Valore ausiliario attorno a {a}, β_c per {self.holz.art.value}",
    (
        "Holz rechnet linear (SIA 265, 4.1.2): die Spannungen sind elastisch, am "
        "Bruttoquerschnitt. Was die Nachweise der Lastfälle, die Kennzahlen und der Stab daraus "
        "lesen, steht hier einmal."):
        (
            "[Holz:Il] è calcolato in modo lineare (SIA 265, 4.1.2): le [Spannung:pl] sono "
            "elastiche, [Querschnitt:sul] lorda. Ciò che [Nachweis:i] [Lastfall:dei], gli "
            "indicatori e [Stab:il] ne ricavano è riportato qui, e solo qui."),
    "Holzquerschnitt": "[Querschnitt:Sg] in [Holz:sg]",
    "Holzquerschnitt – {analyse.name}": "[Querschnitt:Sg] in [Holz:sg] – {analyse.name}",
    "Häufiger Lastfall": "[Lastfall:Sg] frequente",
    "Höhe der Druckzone": "[Druckzonenhöhe:Sg]",
    "Höhe des Brettschichtholzes, in z": "Altezza [Holz:del] lamellare incollato, in z",
    "Höhe des Profils": "Altezza [Profil:del]",
    "Höhe des Querschnitts quer zur Nulllinie":
        "Altezza [Querschnitt:del] perpendicolare [Nulllinie:al]",
    "Höhe des Rechtecks": "Altezza del rettangolo",
    "Höhe {h_formatiert} mm, nicht unter 600 mm: k_h = 1":
        "Altezza {h_formatiert} mm, non inferiore a 600 mm: k_h = 1",
    "Höhenbeiwert unter 600 mm Höhe, für die Biegung um y":
        "Coefficiente di altezza per altezze inferiori a 600 mm, per [Biegung:il] attorno a y",
    "Ideale Knicklast": "[Last:Sg] critico ideale di [Knicken:sg]",
    "Ideelle Kippspannung": "[Spannung:Sg] critica di [Kippen:sg]",
    "Ideelles Kippmoment": "[Moment:Sg] critico di [Kippen:sg]",
    "Ihr Moment um den Schwerpunkt": "Il loro [Moment:sg] rispetto [Schwerpunkt:al]",
    (
        "Im Bereich negativer Momente lässt 6.1.1.6 keine Teilverdübelung zu: verlangt ist volle "
        "Verdübelung. Das Werkzeug sieht ihn, wo Beton und Betonstahl ausserhalb der Profile "
        "zusammen gezogen sind oder das Moment die Seite des Betons zieht (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "Nella zona dei [Moment:pl] negativi, 6.1.1.6 non ammette [Verdübelung:sg] parziale: è"
            " richiesta [Verdübelung:un] completa. Lo strumento individua questa zona dove "
            "[Beton:il] e [Betonstahl:il] fuori [Profil:dai] sono tesi insieme o dove [Moment:il] "
            "tende il lato [Beton:del] (per impostazione, non verificato [Norm:nel])."),
    "Im Kasten, hier im Rechteckrohr": "In un cassone, qui [Rohr:nel] rettangolare",
    "Imperfektionsbeiwert beim Kippen": "Fattore di imperfezione per [Kippen:il]",
    "Imperfektionsbeiwert der Knickspannungskurve":
        "Fattore di imperfezione della curva di [Knicken:sg]",
    "Imperfektionsbeiwert eines Walzprofils": "Fattore di imperfezione di [Profil:un] laminato",
    "Innerer Hebelarm": "[Hebelarm:Sg] interno",
    (
        "Je Lastfall der plastische Zustand bei N_Ed, dessen Moment die Seite von M_y,Ed zieht – "
        "wie im Verbundträger: Blech und Betonstahl ganz gezogen, der Beton nur gedrückt, mit 0.85"
        " f_cd über die ganze Druckzone. Bei negativem Moment zählt das Blech nicht. Die "
        "Normalkraft bleibt, das Moment wächst, bis der Widerstand erreicht ist."):
        (
            "Per ogni [Lastfall:sg], lo stato plastico con N_Ed il cui [Moment:sg] tende lo stesso"
            " lato di M_y,Ed – come in [Träger:un] mista: [Blech:il] e [Betonstahl:il] interamente"
            " tesi, [Beton:il] solo compresso, con 0.85 f_cd su tutta [Druckzone:il]. Con "
            "[Moment:un] negativo [Blech:il] non conta. [Normalkraft:Il] resta costante, "
            "[Moment:il] cresce finché si raggiunge [Widerstand:il]."),
    (
        "Je Lastfall der plastische Zustand bei N_Ed, dessen Moment in die Richtung der Einwirkung"
        " zeigt: Baustahl und Betonstahl ganz gezogen oder ganz gedrückt, der Beton nur gedrückt, "
        "mit 0.85 f_cd über die ganze Druckzone. Er gilt, wenn jedes Blech an seiner Nulllinie in "
        "Klasse 1 oder 2 liegt und gezogener Betonstahl in der Duktilitätsklasse B oder C ist. "
        "Grosse Querkraft mindert die Bleche, in denen sie steht, wie im Stahl. Die Normalkraft "
        "bleibt, das Moment wächst in seiner Richtung, bis der Widerstand erreicht ist."):
        (
            "Per ogni [Lastfall:sg], lo stato plastico con N_Ed il cui [Moment:sg] è orientato "
            "nella direzione [Einwirkung:del]: [Baustahl:il] e [Betonstahl:il] interamente tesi o "
            "interamente compressi, [Beton:il] solo compresso, con 0.85 f_cd su tutta "
            "[Druckzone:il]. Vale se ogni [Blech:sg] si trova, rispetto al suo [Nulllinie:sg], in "
            "[Sorte:sg] 1 o 2 e se [Betonstahl:il] teso è in [Sorte:sg] di [Duktilität:sg] B o C. "
            "Una grande [Querkraft:sg] riduce le [Blech:pl] in cui agisce, come per l’acciaio. "
            "[Normalkraft:Il] resta costante, [Moment:il] cresce nella sua direzione finché si "
            "raggiunge [Widerstand:il]."),
    (
        "Je Lastfall die Querkraft V_z,Ed über die ganze Breite der Decke, gegen ihren "
        "Querkraftwiderstand und gegen den Längsschubwiderstand zwischen Blech und Beton – beide "
        "aus den Kennzahlen."):
        (
            "Per ogni [Lastfall:sg], [Querkraft:il] V_z,Ed su tutta la larghezza [Decke:del], "
            "rispetto alla sua [Querkraftwiderstand:sg] e alla [Widerstand:sg] [Längsschub:al] tra"
            " [Blech:il] e [Beton:il] – entrambe dagli indicatori."),
    (
        "Je Lastfall die Schubspannung aus Querkraft nach Jourawski, τ = V/A_V, und aus Torsion am"
        " Rechteck, τ_tor = T/W_T. Dann die Gleichung, die der Lastfall braucht; mit beidem "
        "wachsen Querkraft und Torsion zusammen um λ."):
        (
            "Per ogni [Lastfall:sg], [Schubspannung:il] dovuta [Querkraft:al] secondo Jourawski, τ"
            " = V/A_V, e dovuta [Torsion:al] sul rettangolo, τ_tor = T/W_T. Poi l’equazione di cui"
            " ha bisogno [Lastfall:il]; con entrambi, [Querkraft:il] e [Torsion:il] crescono "
            "insieme di λ."),
    (
        "Je Lastfall die Spannungen am Bruttoquerschnitt, linear: aus der Normalkraft σ = N/A, aus"
        " jedem Moment σ_m = M/W. Dann die Gleichung, die der Lastfall braucht. Die Normalkraft "
        "bleibt, die Momente wachsen um λ, bis die Gleichung aufgeht."):
        (
            "Per ogni [Lastfall:sg], le [Spannung:pl] [Querschnitt:sul] lorda, lineari: "
            "[Normalkraft:dal] σ = N/A, da ogni [Moment:sg] σ_m = M/W. Poi l’equazione di cui ha "
            "bisogno [Lastfall:il]. [Normalkraft:Il] resta costante, i [Moment:pl] crescono di λ "
            "finché l’equazione è soddisfatta."),
    (
        "Je Lastfall zuerst die Klasse: jedes Blech jedes Profils, plastisch an der Nulllinie, an "
        "der der Querschnitt bei N_Ed versagt, elastisch an den Spannungen, bei denen (54) gerade "
        "aufgeht. Dann der Widerstand nach der Klasse – plastisch, elastisch nach (54) oder am "
        "wirksamen Querschnitt nach (60). Die Normalkraft bleibt, das Moment wächst in seiner "
        "Richtung, bis der Widerstand erreicht ist."):
        (
            "Per ogni [Lastfall:sg], prima [Sorte:il]: ogni [Blech:sg] di ogni [Profil:sg], "
            "plasticamente [Nulllinie:al] in corrispondenza del quale [Querschnitt:il] cede sotto "
            "N_Ed, elasticamente alle [Spannung:pl] per cui (54) è appena soddisfatta. Poi "
            "[Widerstand:il] secondo [Sorte:il] – plastica, elastica secondo (54) o "
            "[Querschnitt:sul] efficace secondo (60). [Normalkraft:Il] resta costante, [Moment:il]"
            " cresce nella sua direzione finché si raggiunge [Widerstand:il]."),
    (
        "Je Profil allein, ohne Normalkraft und Biegung: kein Blech ist gedrückt, der Querschnitt "
        "rechnet plastisch. Beim I und beim U prüft (42), ob der Steg beulen kann; tut er es, "
        "trägt er nach (13). Die Wände eines Rechteckrohrs tragen je nach (13), Vollstahl mit dem "
        "ganzen Querschnitt. Zusammen tragen die Profile die Summe; frei gezeichnete Flächen "
        "tragen nichts."):
        (
            "Ogni [Profil:sg] da solo, senza [Normalkraft:sg] e [Biegung:sg]: [Blech:nessun] è "
            "compressa, [Querschnitt:il] è calcolata plasticamente. Per l’I e l’U, (42) controlla "
            "se [Steg:il] può imbozzarsi; se lo fa, porta secondo (13). [Wand:I] [Rohr:del] "
            "rettangolare portano ciascuna secondo (13), l’acciaio pieno con [Querschnitt:il] "
            "intera. Insieme [Profil:i] portano la somma; le superfici disegnate liberamente non "
            "portano nulla."),
    (
        "Je Richtung die Querkraft gegen den Widerstand der Profile aus den Kennzahlen. In einem "
        "Querschnitt aus Rundrohren zählt die Resultierende: ein Rundrohr trägt in jeder Richtung "
        "gleich."):
        (
            "Per ogni direzione, [Querkraft:il] rispetto alla [Widerstand:sg] [Profil:dei] "
            "ricavata dagli indicatori. In [Querschnitt:un] di [Rohr:pl] circolari conta la "
            "risultante: [Rohr:un] circolare porta allo stesso modo in ogni direzione."),
    (
        "Je Seite zusammenfassen geht nur mit Lagen, die ihre Seite kennen – {len_ohne} kennen sie"
        " nicht."):
        (
            "Il raggruppamento per lato è possibile solo con strati che conoscono il proprio lato "
            "– {len_ohne} non lo conoscono."),
    "Je Wand ΔN_i = |q|·l·cot α, halb in jedem Gurt ({sw.REFERENZ_LAENGSZUG}).":
        "Per ogni [Wand:sg] ΔN_i = |q|·l·cot α, metà in ogni corrente ({sw.REFERENZ_LAENGSZUG}).",
    "Je Wand: Kraft der Feder, ganze Kraft, Widerstand":
        "Per ogni [Wand:sg]: forza della molla, forza totale, [Widerstand:sg]",
    "Je Werkstoff, um die Mitte des Profils": "Per [Werkstoff:sg], attorno al centro [Profil:del]",
    (
        "Jede Last allein, ohne Normalkraft, auf die Schubwände verteilt wie im Nachweis. Die "
        "Verteilung ist linear: eine Wand mit dem Widerstand V_Rd, auf die je Einheitslast die "
        "Kraft V₁ fällt, trägt V_Rd/V₁. Massgebend ist die Wand, die zuerst ihren Widerstand "
        "erreicht."):
        (
            "Ogni [Last:sg] da solo, senza [Normalkraft:sg], ripartito [Schubwand:sui] come "
            "[Nachweis:nel]. La ripartizione è lineare: [Wand:un] con [Widerstand:sg] V_Rd, sulla "
            "quale per [Last:sg] unitario cade la forza V₁, porta V_Rd/V₁. È determinante "
            "[Wand:il] che raggiunge per prima la sua [Widerstand:sg]."),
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
            "Ogni [Schubwand:sg] porta una forza lungo il proprio [Achse:sg]; la sua lunghezza è "
            "[Hebelarm:il] [Fachwerk:del]. La ripartizione è elastica: [Querschnitt:il] si sposta,"
            " e ogni [Wand:sg] reagisce come una molla con [Steifigkeit:sg] b_w·l. [Moment:Il] di "
            "queste quote [Querkraft:del] rispetto [Schwerpunkt:al] è lo scostamento ΔT; il resto "
            "[Torsion:del] è portato dalle celle chiuse come [Schubfluss:sg] circolatorio secondo "
            "Bredt, con più celle con uguale [Torsion:sg] unitaria per tutte. Senza cella "
            "[Torsion:il] è portata dalle stesse molle con [Verdrehung:sg]. Le forze delle "
            "[Wand:pl] danno così sempre V_y, V_z e, rispetto [Schwerpunkt:al], T. [Wand:Un] "
            "disegnata è suddivisa dove un’altra termina su di essa o la incrocia ([Wand:Sg] 1.1, "
            "[Wand:Sg] 1.2 …): ciascuna porta così ovunque lo stesso flusso e viene verificata a "
            "sé, con tutta la sua forza, non per metro – per una cella, la forza dovuta "
            "[Querkraft:al] e quella dovuta [Torsion:al] insieme. Il riepilogo indica [Wand:il] "
            "determinante."),
    (
        "Jeder gezogene Stab hält gegen seine eigene Grenze, mit seinem Durchmesser und dem f_ctm "
        "des Betons, in dem er liegt; massgebend ist der Stab mit dem kleinsten Erfüllungsgrad."):
        (
            "Ogni barra tesa è confrontata con il proprio limite, con il suo diametro e il f_ctm "
            "[Beton:del] in cui si trova; è determinante la barra con [Erfüllungsgrad:il] minimo."),
    (
        "Jedes Teil rechnet mit der Fliessgrenze seiner Dicke: ein Profil mit der seines dicksten "
        "Blechs, Vollstahl und eine frei gezeichnete Fläche mit der ihrer kleinsten Breite. Über "
        "40 mm gilt die rechte Spalte der Tabelle 1, auch über 100 mm, wo sie endet."):
        (
            "Ogni parte è calcolata con [Fliessgrenze:il] relativo al suo spessore: [Profil:un] "
            "con quello della sua [Blech:sg] più spessa, l’acciaio pieno e una superficie "
            "disegnata liberamente con quello della loro larghezza minima. Oltre 40 mm vale la "
            "colonna destra della tabella 1, anche oltre 100 mm, dove essa termina."),
    (
        "Kammerbeton zählt zum Stahl: er ist mit dem Steg verbunden (5.2.1.2), nicht über die "
        "Dübel in der Fuge (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "[Beton:Il] tra [Flansch:i] conta con l’acciaio: è collegato [Steg:al] (5.2.1.2), non "
            "tramite [Dübel:i] nel giunto (per impostazione, non verificato [Norm:nel])."),
    (
        "Kein Knicken und kein Kippen: der Stab ist nicht gedrückt, wo er eine Knicklänge hat, und"
        " kein Moment um die starke Achse wirkt über eine Kipplänge."):
        (
            "[Knicken:Nessun] e [Kippen:nessun]: [Stab:il] non è compressa dove ha "
            "[Knicklänge:un], e [Moment:nessun] attorno [Achse:al] forte agisce su [Kipplänge:un]."),
    "Kein Schnitt mit der Resistenzlinie → Einwirkung ausserhalb.":
        "Nessuna intersezione con la curva di interazione → [Einwirkung:sg] all’esterno.",
    "Kein Stab ist gezogen – es gibt keine Zugspannung zu begrenzen.":
        "Nessuna barra è tesa – non c’è [Spannung:sg] di trazione da limitare.",
    "Keine Bewehrung auf der gezogenen Seite → kein Nachweis.":
        "[Bewehrung:Nessun] sul lato teso → [Nachweis:nessun].",
    "Keine Querkraft und keine Torsion → kein Schubfluss.":
        "[Querkraft:Nessun] e [Torsion:nessun] → [Schubfluss:nessun].",
    (
        "Keine geschlossene Zelle: Querkraft und Torsion tragen die Federn gemeinsam, mit "
        "Verschiebung und Drehung."):
        (
            "Nessuna cella chiusa: le molle portano insieme [Querkraft:il] e [Torsion:il], con "
            "[Verschiebung:sg] e [Verdrehung:sg]."),
    "Kennzahlen – {analyse.name}": "Indicatori – {analyse.name}",
    "Kippbeiwert": "Coefficiente di [Kippen:sg]",
    "Kippen allein nach (9): M_Ed ≤ M_D,Rd": "[Kippen:Sg] da solo secondo (9): M_Ed ≤ M_D,Rd",
    "Kippen nach (9)": "[Kippen:Sg] secondo (9)",
    (
        "Kippen um die starke Achse {s}, Kipplänge L_D = {x.fall.L_D:.2f} m. Anhang B rechnet mit "
        "Gabellagern an den Enden des Felds und einer Last in der Stabachse."):
        (
            "[Kippen:Sg] attorno [Achse:al] forte {s}, [Kipplänge:sg] L_D = {x.fall.L_D:.2f} m. "
            "L’allegato B assume [Auflager:pl] a forcella alle estremità [Feld:del] e [Last:un] "
            "[Achse:sul] [Stab:del]."),
    (
        "Kippen weist das Werkzeug beim Holz nur für ein Rechteck nach, mit (41). Ist der Stab "
        "seitlich gehalten, gilt die Kipplänge L_D = 0."):
        (
            "Per [Holz:il], lo strumento esegue [Nachweis:il] [Kippen:del] solo per un rettangolo,"
            " con (41). Se [Stab:il] è vincolata lateralmente, vale [Kipplänge:il] L_D = 0."),
    "Kippspannung": "[Spannung:Sg] di [Kippen:sg]",
    "Kippspannung des Rechtecks, Biegung um {a}":
        "[Spannung:Sg] di [Kippen:sg] del rettangolo, [Biegung:sg] attorno a {a}",
    "Kippwiderstand": "[Widerstand:Sg] [Kippen:al]",
    "Kippwiderstand für konstantes Moment": "[Widerstand:Sg] [Kippen:al] per [Moment:sg] costante",
    (
        "Klasse 3, (54): elastisch, bis die erste Faser fliesst – mit e, wo der Schwerpunkt neben "
        "dem Bezugspunkt liegt"):
        (
            "[Sorte:Sg] 3, (54): elastica finché la prima fibra snerva – con e dove "
            "[Schwerpunkt:il] non coincide con il punto di riferimento"),
    "Klasse 3: (50) mit den elastischen Widerständen (5.2.9).":
        "[Sorte:Sg] 3: (50) con le [Widerstand:pl] elastiche (5.2.9).",
    (
        "Klasse 4, (60) als Widerstände: am wirksamen Querschnitt, e vom Schwerpunkt seiner Fläche"
        " bei Druck"):
        (
            "[Sorte:Sg] 4, (60) come [Widerstand:pl]: [Querschnitt:sul] efficace, e "
            "[Schwerpunkt:dal] della sua area a compressione"),
    "Klasse 4, (62) – in (63) steht der Faktor beim Glied um z":
        "[Sorte:Sg] 4, (62) – in (63) il fattore sta sul termine attorno a z",
    "Klasse 4, ohne Moment, mit dem Versatz des wirksamen Schwerpunkts.":
        "[Sorte:Sg] 4, senza [Moment:sg], con lo scostamento [Schwerpunkt:del] efficace.",
    (
        "Klasse 4: (60) am wirksamen Querschnitt – A_eff und die Verschiebung e_N seines "
        "Schwerpunkts bei reinem Druck, W_eff bei reiner Biegung zur Seite, die das Moment zieht. "
        "Bei Zug zählt der ganze Querschnitt."):
        (
            "[Sorte:Sg] 4: (60) [Querschnitt:sul] efficace – A_eff e lo scostamento e_N del suo "
            "[Schwerpunkt:sg] a compressione pura, W_eff a [Biegung:sg] pura verso il lato teso "
            "[Moment:dal]. A trazione conta [Querschnitt:il] intera."),
    "Kleinerer Knickwiderstand": "[Widerstand:Sg] [Knicken:al] minore",
    "Kleinster Querkraftbewehrungsgehalt": "Percentuale minima di [Querkraftbewehrung:sg]",
    "Kleinster Verdübelungsgrad, Profil doppelsymmetrisch":
        "Grado di [Verdübelung:sg] minimo, [Profil:sg] doppiamente simmetrico",
    "Knickbeiwert": "Coefficiente di [Knicken:sg]",
    "Knickbeiwert um {a}": "Coefficiente di [Knicken:sg] attorno a {a}",
    "Knicken eines Holzstabs unter Druck": "[Knicken:Sg] di [Stab:un] in [Holz:sg] compressa",
    "Knicken mit Biegung, je Achse": "[Knicken:Sg] con [Biegung:sg], per [Achse:sg]",
    "Knicken um {a}": "[Knicken:Sg] attorno a {a}",
    "Knicken und Biegung eines Holzstabs": "[Knicken:Sg] e [Biegung:sg] di [Stab:un] in [Holz:sg]",
    "Knicken und Kippen eines Holzstabs": "[Knicken:Sg] e [Kippen:sg] di [Stab:un] in [Holz:sg]",
    "Knicken unter zentrischem Druck": "[Knicken:Sg] sotto compressione centrata",
    "Knicklast um {achse}{ganz}": "[Last:Sg] di [Knicken:sg] attorno a {achse}{ganz}",
    "Knicknachweis – {bauteil.name}": "[Nachweis:Sg] di [Knicken:sg] – {bauteil.name}",
    "Knickwiderstand um {achse}": "[Widerstand:Sg] [Knicken:al] attorno a {achse}",
    "Knickwiderstand um {a}": "[Widerstand:Sg] [Knicken:al] attorno a {a}",
    (
        "Kopfbolzendübel ⌀{k.d:g} mm, h_D = {k.h:g} mm – mindestens 4 d = {vd_laenge_in_d_k_d:g} "
        "mm: verformungsfähig ({vd.REFERENZ_LAENGE})."):
        (
            "[Dübel:Sg] a piolo con testa ⌀{k.d:g} mm, h_D = {k.h:g} mm – almeno 4 d = "
            "{vd_laenge_in_d_k_d:g} mm: duttile ({vd.REFERENZ_LAENGE})."),
    "Kraft einer Wand: ihr Schubfluss über ihre Länge":
        "Forza di [Wand:un]: il suo [Schubfluss:sg] sulla sua lunghezza",
    "Kraft im abgetrennten Teil bei M, Zug positiv":
        "Forza nella parte separata in M, trazione positiva",
    "Kraft im abgetrennten Teil daneben, Zug positiv":
        "Forza nella parte separata accanto, trazione positiva",
    "Kraft in Beton und Betonstahl ausserhalb der Profile, bei voller Verdübelung":
        "Forza [Beton:nel] e [Betonstahl:nel] fuori [Profil:dai], con [Verdübelung:sg] completa",
    "Kritische Normalkraft": "[Normalkraft:Sg] critico",
    "Kritische Normalkraft für die Bemessung": "[Normalkraft:Sg] critico per [Bemessung:il]",
    "Kritische Normalkraft um {a}": "[Normalkraft:Sg] critico attorno a {a}",
    "Kritische Normalkraft um {a}, mit der Länge der Stütze":
        "[Normalkraft:Sg] critico attorno a {a}, con la lunghezza [Stütze:del]",
    "Kräfte im Bruchzustand – Beton als Resultierende, Bewehrung je Element":
        (
            "Forze allo stato di [Bruch:sg] – [Beton:sg] come risultante, [Bewehrung:sg] per "
            "elemento"),
    "Kräfte im plastischen Zustand – je Teil und Zone":
        "Forze allo stato plastico – per parte e zona",
    "Kräfte im plastischen Zustand – je Teil und Zone, mit f_y je Baustahl":
        "Forze allo stato plastico – per parte e zona, con f_y per [Baustahl:sg]",
    "Kräfte im plastischen Zustand – je Teil und Zone, volle Verdübelung":
        "Forze allo stato plastico – per parte e zona, [Verdübelung:sg] completa",
    "Kräfte im plastischen Zustand, {seite.beschriftung}":
        "Forze allo stato plastico, {seite.beschriftung}",
    "Kräfte in diesem Bruchzustand – Zug positiv, z ab Oberkante":
        "Forze in questo stato di [Bruch:sg] – trazione positiva, z [Rand:dal] superiore",
    "Kräfte mal Hebelarm um die halbe Höhe": "Forze per [Hebelarm:sg] rispetto a metà altezza",
    "Kräfte mit Teilverdübelung – je Teil und Zone":
        "Forze con [Verdübelung:sg] parziale – per parte e zona",
    "Kräftegleichgewicht": "[Gleichgewicht:Sg] delle forze",
    "Kräftegleichgewicht bei M_Ed = 0": "[Gleichgewicht:Sg] delle forze con M_Ed = 0",
    "Kurve {k.kurve}: {k.grund}": "Curva {k.kurve}: {k.grund}",
    "Kurze Seite des Rechtecks": "Lato corto del rettangolo",
    "Kürzester Abstand zur Resistenzlinie": "Distanza minima dalla curva di interazione",
    "L/d_p ≤ {bd.SCHLANKHEIT:g}: die Durchbiegung muss nicht gerechnet werden (5.4.4.3).":
        "L/d_p ≤ {bd.SCHLANKHEIT:g}: non occorre calcolare [Durchbiegung:il] (5.4.4.3).",
    "L_e über {vd.L_E_BIS:g} m: volle Verdübelung verlangt":
        "L_e oltre {vd.L_E_BIS:g} m: richiesta [Verdübelung:sg] completa",
    "Lage der Ecke, vom Schwerpunkt aus": "Posizione [Ecke:del], misurata [Schwerpunkt:dal]",
    "Lage der plastischen Nulllinie": "Posizione [Nulllinie:del] plastico",
    "Lage neben dem Schwerpunkt, y - y_S, {g.name}":
        "Distanza [Schwerpunkt:dal], y - y_S, {g.name}",
    "Lage von {g.name}, vom Schwerpunkt aus": "Posizione di {g.name}, misurata [Schwerpunkt:dal]",
    "Lange Seite des Rechtecks": "Lato lungo del rettangolo",
    "Lineares Zusammenwirken im Stahlquerschnitt":
        "Interazione lineare [Querschnitt:nel] in acciaio",
    "Lotrechte Kraft der Glieder, und welche Kraft im Glied zählt":
        "Forza verticale [Spannglied:dei], e quale forza conta [Spannglied:nel]",
    "Lotrechte Kraft der geneigten Spannglieder": "Forza verticale [Spannglied:dei] inclinati",
    "Länge der Linie": "Lunghezza della linea",
    "Länge eines Stegs": "Lunghezza di [Steg:un]",
    "Längsschub – m-k-Methode": "[Längsschub:Sg] – [Verfahren:sg] m-k",
    "Längsschubwiderstand zwischen Blech und Beton":
        "[Widerstand:Sg] [Längsschub:al] tra [Blech:il] e [Beton:il]",
    "Längszugkraft aus dem Druckfeld der Wände, je Wand in ihrer Mitte":
        (
            "[Zugkraft:Sg] longitudinale dovuta al campo di compressione [Wand:dei], per [Wand:sg]"
            " nella sua mezzeria"),
    (
        "Massgebend ist der dickste Stab der Tragrichtung. Welche Lage die grösste Zugspannung "
        "trägt, wechselt mit dem Lastfall – bei einem Feldmoment die untere, bei einem Stützmoment"
        " die obere –, und der dickste Stab gibt die kleinste zulässige Spannung. Das liegt für "
        "beide auf der sicheren Seite."):
        (
            "Determinante è la barra più grossa della direzione portante. Quale strato porta la "
            "massima [Spannung:sg] di trazione cambia con [Lastfall:il] – per [Moment:un] in "
            "[Feld:sg] quello inferiore, per [Moment:un] [Auflager:sul] quello superiore –, e la "
            "barra più grossa dà la minima [Spannung:sg] ammissibile. Ciò è a favore della "
            "sicurezza per entrambi."),
    "Massgebend: {grenzen} auf der Grenzdehnung.": "Determinante: {grenzen} [Dehnung:al] limite.",
    "Massgebend: {w.name}.": "Determinante: {w.name}.",
    "Massgebend: {zustand_staebe_erg_stelle}.": "Determinante: {zustand_staebe_erg_stelle}.",
    (
        "Massiges Bauteil: es wirkt nur der Beton bis 250 mm vom Rand mit, und k_t gilt für "
        "höchstens 500 mm (SIA 262:2025, 4.4.2.3.7). Unter zentrischem Zug sind alle Ränder "
        "gezogen, auch die einer Aussparung; wo zwei Betone aneinandergrenzen, ist kein Rand."):
        (
            "[Bauteil:Un] massiccio: collabora solo [Beton:il] fino a 250 mm [Rand:dal], e k_t "
            "vale per al massimo 500 mm (SIA 262:2025, 4.4.2.3.7). Sotto trazione centrata tutti "
            "[Rand:i] sono tesi, anche quelli di [Aussparung:un]; dove due [Beton:pl] si toccano, "
            "non c’è [Rand:nessun]."),
    (
        "Mehrere Betone: (30) mit {self_verbund_gruppen_g}, der am wenigsten trägt (nach Vorgabe, "
        "nicht nachgeschlagen)."):
        (
            "Più [Beton:pl]: (30) con {self_verbund_gruppen_g}, quello che porta meno (per "
            "impostazione, non verificato [Norm:nel])."),
    (
        "Mit Bügeln trägt das Fachwerk; gesucht wird ganzgradig zwischen α_min und α_max die "
        "Neigung mit dem grössten Widerstand. Ohne Normalkraft bleiben die Grenzen, wie sie "
        "eingegeben sind."):
        (
            "Con [Bügel:pl], [Fachwerk:il] porta [Querkraft:il]; si cerca a gradi interi tra α_min"
            " e α_max l’inclinazione con [Widerstand:il] maggiore. Senza [Normalkraft:sg], i "
            "limiti restano come inseriti."),
    "Mit charakteristischen Werten, ohne γ: {namen} – so wählt es die Tragsicherheit.":
        (
            "Con [charakteristischer Wert:pl], senza γ: {namen} – secondo la scelta fatta per "
            "[Tragsicherheit:il]."),
    "Mit charakteristischen Werten, ohne γ_M1: {namen} – so wählt es die Tragsicherheit.":
        (
            "Con [charakteristischer Wert:pl], senza γ_M1: {namen} – secondo la scelta fatta per "
            "[Tragsicherheit:il]."),
    (
        "Mit dem Spannungsblock trägt der Beton unter (1 − 0.85)·ε_c2d nichts. Unter Gebrauchslast"
        " liegt die Druckresultierende damit am Rand, und der Hebelarm wird beinahe d – die "
        "Stahlspannung kleiner, als der Querschnitt sie hat. Der Block ist ein Modell für den "
        "Bruch."):
        (
            "Con [Spannungsblock:il], [Beton:il] non porta nulla al di sotto di (1 − 0.85)·ε_c2d. "
            "Sotto [Last:i] di esercizio la risultante di compressione si trova quindi [Rand:sul],"
            " e [Hebelarm:il] diventa quasi d – [Spannung:il] nell’acciaio minore di quella che ha"
            " davvero [Querschnitt:il]. Il blocco rappresenta lo stato di [Bruch:sg]."),
    (
        "Mit der Handrechnung rechnet der Querschnitt wie die Resistenzlinie aus Handrechnung: der"
        " Beton als Spannungsblock, die gedrückte Bewehrung weggelassen, die Bewehrung jeder Seite"
        " zu einer Lage in ihrem Schwerpunkt zusammengefasst, und der Beton auch dort gezählt, wo "
        "der Stahl liegt."):
        (
            "Con [Handrechnung:il], [Querschnitt:il] si calcola come la curva di interazione "
            "[Handrechnung:dal]: [Beton:il] come [Spannungsblock:sg], [Bewehrung:il] compressa "
            "trascurata, [Bewehrung:il] di ogni lato riunita in uno strato nel suo "
            "[Schwerpunkt:sg], e [Beton:il] contato anche dove si trova l’acciaio."),
    "Mit mehreren Stählen fliesst zuerst die Faser mit dem kleinsten f_y/z: {werte} N/mm³.":
        "Con più acciai snerva per prima la fibra con il minimo f_y/z: {werte} N/mm³.",
    "Mitwirkende Breite, b zwischen den theoretischen Scheibenschnittlinien":
        "Larghezza efficace, b tra le linee d’intersezione teoriche [Blech:dei]",
    "Mitwirkende Breiten bei Biegung, {seite.beschriftung}":
        "Larghezze efficaci a [Biegung:sg], {seite.beschriftung}",
    "Mitwirkende Breiten bei Druck": "Larghezze efficaci a compressione",
    "Mitwirkende Breiten in Klasse 4": "Larghezze efficaci [Sorte:nel] 4",
    "Moment aus der Vorspannung um {achse}":
        "[Moment:Sg] dovuto [Vorspannung:al] attorno a {achse}",
    "Moment bei grösster Zugkraft": "[Moment:Sg] con [Zugkraft:sg] massima",
    "Moment der lotrechten Kraft der Glieder um den Schwerpunkt":
        "[Moment:Sg] della forza verticale [Spannglied:dei] attorno [Schwerpunkt:al]",
    "Moment in diesem Punkt": "[Moment:Sg] in questo punto",
    "Moment nach Theorie 2. Ordnung um {a}": "[Moment:Sg] del secondo ordine attorno a {a}",
    "Moment, bei dem der erste gezogene Stab σ_s,adm erreicht":
        "[Moment:Sg] al quale la prima barra tesa raggiunge σ_s,adm",
    "Momentengleichgewicht um die halbe Höhe":
        "[Gleichgewicht:Sg] [Moment:dei] attorno a metà altezza",
    "Momentenwiderstand bei reiner Biegung": "[Moment:Sg] resistente a [Biegung:sg] pura",
    "N_Ed jenseits der reinen Normalkraft-Tragfähigkeit.":
        "N_Ed oltre la capacità portante a [Normalkraft:sg] puro.",
    (
        "N_Ed zählt mit Vorzeichen, Zug positiv: Druck hebt das Dekompressionsmoment und "
        "entlastet, Zug macht es negativ und vergrössert die Dehnung. Da der Widerstand über m_Ed "
        "und N_Ed von der Einwirkung abhängt, wird er für jede Kombination einzeln bestimmt."):
        (
            "N_Ed conta con il suo segno, trazione positiva: la compressione aumenta [Moment:il] "
            "di decompressione e scarica, la trazione lo rende negativo e aumenta [Dehnung:il]. "
            "Poiché [Widerstand:il] dipende [Einwirkung:dal] tramite m_Ed e N_Ed, essa viene "
            "determinata separatamente per ogni combinazione."),
    "N_Ed übersteigt N_pl,Rd, der Querschnitt trägt nichts mehr":
        "N_Ed supera N_pl,Rd, [Querschnitt:il] non porta più nulla",
    "N_Ed ≥ 0, kein Druck → kein Knicknachweis.":
        "N_Ed ≥ 0, nessuna compressione → [Nachweis:nessun] [Knicken:al].",
    (
        "Nachgewiesen wird am verformten System. Die Ausmitte zweiter Ordnung hängt von der "
        "Krümmung ab, die Krümmung vom Moment und das Moment wieder von der Ausmitte – also wird "
        "die Folge so lange durchlaufen, bis sie einläuft. Läuft sie nicht ein, gibt es keine "
        "Gleichgewichtslage: das System knickt."):
        (
            "[Nachweis:Il] si esegue sul sistema deformato. [Ausmitte:Il] del secondo ordine "
            "dipende [Krümmung:dal], [Krümmung:il] [Moment:dal] e [Moment:il] di nuovo "
            "[Ausmitte:dal] – si ripete quindi la successione finché converge. Se non converge, "
            "non esiste una posizione di [Gleichgewicht:sg]: il sistema si instabilizza."),
    (
        "Nachgewiesen wird deshalb nicht der Weg, sondern das Ergebnis: dass die gefundene Ebene "
        "genau die angegebenen Schnittgrössen erzeugt. Diese Probe steht bei jedem Fall."):
        (
            "Si controlla quindi non il percorso, ma [Ergebnis:il]: che lo stato deformativo "
            "trovato produca esattamente [Schnittgrösse:i] indicate. Questo controllo compare per "
            "ogni caso."),
    "Nachweis – {fall.name}": "[Nachweis:Sg] – {fall.name}",
    "Nachweis – {k.name}": "[Nachweis:Sg] – {k.name}",
    (
        "Neben M gibt es keine Gleichgewichtslage mehr: der Querschnitt nimmt N und M gerade noch "
        "auf."):
        (
            "Appena oltre M non esiste più una posizione di [Gleichgewicht:sg]: [Querschnitt:il] "
            "sopporta appena N e M."),
    "Negatives Moment ({seite})": "[Moment:Sg] negativo ({seite})",
    "Nenner der Ersatzimperfektion": "Denominatore [Ersatzimperfektion:del]",
    (
        "Nicht gerechnet: das Durchstanzen unter Einzellasten (27), die Endverankerung (5.4.3.6), "
        "der Bauzustand (5.4.4.4), die Mindestbewehrung über den Stützen (5.4.4.6) und die "
        "Schwingungen (5.4.4.7)."):
        (
            "Non calcolati: [Durchstanzen:il] sotto [Einzellast:i] (27), [Verankerung:il] "
            "d’estremità (5.4.3.6), la fase costruttiva (5.4.4.4), [Mindestbewehrung:il] sopra "
            "[Auflager:i] (5.4.4.6) e le vibrazioni (5.4.4.7)."),
    "Nominelle Dehnung der Zugbewehrung": "[Dehnung:Sg] nominale [Zugbewehrung:del]",
    "Normalkraft aus der Vorspannung": "[Normalkraft:Sg] dovuto [Vorspannung:al]",
    "Normalkraft aus der Vorspannung, Druck negativ":
        "[Normalkraft:Sg] dovuto [Vorspannung:al], compressione negativa",
    "Normalkraft in diesem Punkt": "[Normalkraft:Sg] in questo punto",
    "Normalkraftwiderstand des Profils": "[Normalkraftwiderstand:Sg] [Profil:del]",
    "Normalkraftwiderstand eines Stahlquerschnitts":
        "[Normalkraftwiderstand:Sg] di [Querschnitt:un] in acciaio",
    "Normalspannung": "[Spannung:Sg] normale",
    (
        "Normalzug: die Druckdiagonalen steilen sich auf, α mindestens {ALPHA_ZUG}° (SIA 262:2025,"
        " 4.3.3.3.3)."):
        (
            "Trazione assiale: [Druckdiagonale:i] diventano più ripide, α almeno {ALPHA_ZUG}° (SIA"
            " 262:2025, 4.3.3.3.3)."),
    "Nulllinie auf halber Höhe": "[Nulllinie:Sg] a metà altezza",
    "Nulllinie des gerissenen Querschnitts": "[Nulllinie:Sg] [Querschnitt:del] fessurata",
    "Nulllinie: {richtung}; gezogen ist, wo n_y y + n_z z > {linien[0][1].v:.1f} mm.":
        "[Nulllinie:Sg]: {richtung}; è teso dove n_y y + n_z z > {linien[0][1].v:.1f} mm.",
    "Nulllinien, beide mit {richtung}: {linien}.":
        "[Nulllinie:Pl], entrambi con {richtung}: {linien}.",
    "Nächster Punkt P der Resistenzlinie": "Punto P più vicino della curva di interazione",
    "Ohne Betonstahl → kein Nachweis.": "Senza [Betonstahl:sg] → [Nachweis:nessun].",
    "Ohne Bewehrung lässt sich nichts von Hand rechnen.":
        "Senza [Bewehrung:sg] non si può calcolare nulla a mano.",
    "Ohne Bewehrung – {self.richtung.beschriftung}":
        "Senza [Bewehrung:sg] – {self.richtung.beschriftung}",
    "Ohne Lastfall gibt es nichts zu begrenzen.": "Senza [Lastfall:sg] non c’è nulla da limitare.",
    (
        "Ohne Moment gibt es keinen Bruchzustand im Schnitt: nachgewiesen wird die Normalkraft "
        "gegen die gleichmässige Dehnung."):
        (
            "Senza [Moment:sg] non c’è stato di [Bruch:sg] [Querschnitt:nel]: si controlla "
            "[Normalkraft:il] rispetto [Dehnung:al] uniforme."),
    (
        "Ohne Moment prüft das Werkzeug die Dübel nicht: (29) gilt dem Längsschub aus Biegung bis "
        "zum Momentennullpunkt (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "Senza [Moment:sg] lo strumento non controlla [Dübel:i]: (29) riguarda [Längsschub:il]"
            " dovuto [Biegung:al] fino al punto di [Moment:sg] nullo (per impostazione, non "
            "verificato [Norm:nel])."),
    "Ohne Querkraft ändert sich das Moment längs des Bauteils nicht: v = 0 in jedem Schnitt.":
        (
            "Senza [Querkraft:sg], [Moment:il] non varia lungo [Bauteil:il]: v = 0 in ogni "
            "[Querschnitt:sg]."),
    "Ohne ausgefallene Nachweise gibt es nichts zu melden.":
        "Senza [Nachweis:pl] non eseguite non c’è nulla da segnalare.",
    "Ohne den Anteil nach Saint-Venant: der Querschnitt erfüllt Klasse 3 nicht":
        "Senza la quota di Saint-Venant: [Querschnitt:il] non soddisfa [Sorte:il] 3",
    "Plastische Nulllinie bei N = 0: so viel Kraft gezogen wie gedrückt":
        "[Nulllinie:Sg] plastico con N = 0: tanta forza tesa quanta compressa",
    "Plastischer Biegewiderstand": "[Biegewiderstand:Sg] plastica",
    "Plastischer Biegewiderstand bei N_Ed": "[Biegewiderstand:Sg] plastica con N_Ed",
    "Plastischer Biegewiderstand eines Stahlquerschnitts":
        "[Biegewiderstand:Sg] plastica di [Querschnitt:un] in acciaio",
    "Plastischer Biegewiderstand mit β": "[Biegewiderstand:Sg] plastica con β",
    "Plastischer Biegewiderstand um {a}, {seite.beschriftung}: {_nulllinie_b_lage}":
        "[Biegewiderstand:Sg] plastica attorno a {a}, {seite.beschriftung}: {_nulllinie_b_lage}",
    "Plastischer Momentenwiderstand, mit β gemindert":
        "[Moment:Sg] resistente plastico, ridotto con β",
    "Plastischer Momentenwiderstand, ohne β": "[Moment:Sg] resistente plastico, senza β",
    "Plastischer Momentenwiderstand, {seite.beschriftung}":
        "[Moment:Sg] resistente plastico, {seite.beschriftung}",
    "Plastischer Normalkraftwiderstand": "[Normalkraftwiderstand:Sg] plastica",
    "Plastischer Normalkraftwiderstand eines gefüllten Rohrs":
        "[Normalkraftwiderstand:Sg] plastica di [Rohr:un] riempito",
    "Plastischer Normalkraftwiderstand im Verbund":
        "[Normalkraftwiderstand:Sg] plastica [Querschnitt:del] mista",
    "Plastischer Normalkraftwiderstand mit γ = 1": "[Normalkraftwiderstand:Sg] plastica con γ = 1",
    "Plastischer Normalkraftwiderstand, Teil für Teil":
        "[Normalkraftwiderstand:Sg] plastica, parte per parte",
    "Plastischer Normalkraftwiderstand, Teil für Teil – der Beton im gefüllten Rohr mit 1.0":
        (
            "[Normalkraftwiderstand:Sg] plastica, parte per parte – [Beton:il] [Rohr:nel] riempito"
            " con 1.0"),
    "Plastischer Normalkraftwiderstand: Σ f_d A": "[Normalkraftwiderstand:Sg] plastica: Σ f_d A",
    "Plastischer Widerstand in Klasse {klasse}": "[Widerstand:Sg] plastica [Sorte:nel] {klasse}",
    "Plastisches Widerstandsmoment": "[Widerstandsmoment:Sg] plastico",
    "Positives Moment ({seite})": "[Moment:Sg] positivo ({seite})",
    "Probe: Moment um y": "Controllo: [Moment:sg] attorno a y",
    "Probe: Moment um {achse}": "Controllo: [Moment:sg] attorno a {achse}",
    "Probe: Normalkraft": "Controllo: [Normalkraft:sg]",
    "Probe: die Ebene erzeugt die Einwirkung":
        "Controllo: lo stato deformativo produce [Einwirkung:il]",
    "Probe: die Ebene trägt genau die Einwirkung":
        "Controllo: lo stato deformativo sopporta esattamente [Einwirkung:il]",
    "Probe: die gefundene Ebene erzeugt die Schnittgrössen":
        "Controllo: lo stato deformativo trovato produce [Schnittgrösse:i]",
    "Quasi-ständiger Lastfall": "[Lastfall:Sg] quasi permanente",
    "Querbewehrung y {anteil:.1f} % der Hauptbewehrung x":
        "[Bewehrung:Sg] trasversale y {anteil:.1f} % [Bewehrung:del] principale x",
    "Querkraft der Wände": "[Querkraft:Sg] [Wand:dei]",
    "Querkraft der Wände neben geneigten Spanngliedern":
        "[Querkraft:Sg] [Wand:dei] accanto [Spannglied:ai] inclinati",
    "Querkraft des Falls": "[Querkraft:Sg] del caso",
    "Querkraft tragen nur Profile – der Querschnitt hat keines.":
        "Solo [Profil:i] portano [Querkraft:il] – [Querschnitt:il] non ne ha alcuno.",
    "Querkraft tragen nur Profile – ohne Profil steht kein Querkraftwiderstand da.":
        (
            "Solo [Profil:i] portano [Querkraft:il] – senza [Profil:sg] non c’è "
            "[Querkraftwiderstand:nessun]."),
    "Querkraft tragen nur die Profile.": "Solo [Profil:i] portano [Querkraft:il].",
    "Querkraft und Längsschub": "[Querkraft:Sg] e [Längsschub:sg]",
    "Querkraft und Längsschub – {analyse.name}":
        "[Querkraft:Sg] e [Längsschub:sg] – {analyse.name}",
    "Querkraft und Torsion der Schubwände": "[Querkraft:Sg] e [Torsion:sg] [Schubwand:dei]",
    "Querkraft über die Federn der Wände": "[Querkraft:Sg] tramite le molle [Wand:dei]",
    "Querkraft über die ganze Breite der Decke, als Betrag":
        "[Querkraft:Sg] sull’intera larghezza [Decke:del], in valore assoluto",
    "Querkraftbewehrungsgehalt": "Percentuale di [Querkraftbewehrung:sg]",
    "Querkraftnachweis {richtung.beschriftung} – {querschnitt.name}":
        "[Nachweis:Sg] [Querkraft:al] {richtung.beschriftung} – {querschnitt.name}",
    "Querkraftnachweis – {fall.name}": "[Nachweis:Sg] [Querkraft:al] – {fall.name}",
    "Querkraftwiderstand mit Bügeln bei N_Ed = 0":
        "[Querkraftwiderstand:Sg] con [Bügel:pl] e N_Ed = 0",
    "Querkraftwiderstand mit Bügeln, das Kleinere beider Seiten":
        "[Querkraftwiderstand:Sg] con [Bügel:pl], la minore dei due lati",
    "Querkraftwiderstand mit Querkraftbewehrung":
        "[Querkraftwiderstand:Sg] con [Querkraftbewehrung:sg]",
    (
        "Querkraftwiderstand mit Querkraftbewehrung, Fachwerkmodell mit veränderlicher Neigung der"
        " Druckdiagonalen. Massgebend ist das Kleinere aus dem Widerstand der Bügel und dem der "
        "Druckdiagonalen; der Betonanteil ohne Bügel geht nicht zusätzlich ein."):
        (
            "[Querkraftwiderstand:Sg] con [Querkraftbewehrung:sg], [Fachwerkmodell:sg] con "
            "inclinazione variabile [Druckdiagonale:dei]. Determinante è la minore tra "
            "[Widerstand:il] [Bügel:dei] e quella [Druckdiagonale:dei]; il contributo [Beton:del] "
            "senza [Bügel:pl] non si aggiunge."),
    "Querkraftwiderstand ohne Querkraftbewehrung":
        "[Querkraftwiderstand:Sg] senza [Querkraftbewehrung:sg]",
    (
        "Querkraftwiderstand ohne Querkraftbewehrung. Massgebend sind die statische Höhe der "
        "gezogenen Bewehrung, die Grösstkorngrösse und die nominelle Dehnung der Zugbewehrung."):
        (
            "[Querkraftwiderstand:Sg] senza [Querkraftbewehrung:sg]. Sono determinanti [statische "
            "Höhe:il] [Bewehrung:del] tesa, [Grösstkorn:il] e [Dehnung:il] nominale "
            "[Zugbewehrung:del]."),
    "Querkraftwiderstand über die Breite b: (26) mal b":
        "[Querkraftwiderstand:Sg] sulla larghezza b: (26) per b",
    "Querschnitt am verformten System": "[Querschnitt:Sg] sul sistema deformato",
    "Querschnittsparameter": "Parametro [Querschnitt:del]",
    "Querschnittsparameter, von {vs.DELTA_AB:g} bis {vs.DELTA_BIS:g}":
        "Parametro [Querschnitt:del], da {vs.DELTA_AB:g} a {vs.DELTA_BIS:g}",
    "Rechenwahl – Kennzahlen": "Opzioni di [Berechnung:sg] – indicatori",
    "Rechenwahl – Verformung (e_2d)": "Opzioni di [Berechnung:sg] – [Verformung:sg] (e_2d)",
    "Rechenwahl – Widerstand (N_Rd)": "Opzioni di [Berechnung:sg] – [Widerstand:sg] (N_Rd)",
    "Rechenwahl – {titel}": "Opzioni di [Berechnung:sg] – {titel}",
    "Reduzierte Kipplänge": "[Kipplänge:Sg] ridotta",
    "Reiner Druck, gleichmässig gedehnt": "Compressione pura, [Dehnung:sg] uniforme",
    "Reiner Zug, gleichmässig gedehnt": "Trazione pura, [Dehnung:sg] uniforme",
    "Relative Schlankheit beim Kippen": "[Schlankheit:Sg] relativa per [Kippen:il]",
    "Relative Schlankheit beim Knicken": "[Schlankheit:Sg] relativa per [Knicken:il]",
    "Relative Schlankheit um {a}": "[Schlankheit:Sg] relativa attorno a {a}",
    "Resistenzlinie aus Dehnungsebenen":
        "Curva di interazione da distribuzioni piane [Dehnung:dei]",
    "Resistenzlinie aus Handrechnung": "Curva di interazione [Handrechnung:dal]",
    "Resultierende Querkraft im Rundrohr": "[Querkraft:Sg] risultante [Rohr:nel] circolare",
    "Rippenbreite": "Larghezza [Rippe:del]",
    "Rippenbreite einer Blechverbunddecke": "Larghezza [Rippe:del] di [Blechverbunddecke:un]",
    "Rippenbreite, hinterschnitten: oben, wo die Rippe am schmalsten ist":
        "Larghezza [Rippe:del], a coda di rondine: in alto, dove [Rippe:il] è più stretta",
    "Rippenbreite, offen: auf halber Höhe der Rippe":
        "Larghezza [Rippe:del], aperta: a metà altezza [Rippe:del]",
    "Rissaktive Dicke: die kleinere Abmessung":
        "Spessore attivo per la fessurazione: la dimensione minore",
    "Rissaktive Dicke: die kleinere Abmessung, höchstens 500 mm":
        "Spessore attivo per la fessurazione: la dimensione minore, al massimo 500 mm",
    "Rissaktive Plattendicke": "Spessore [Platte:del] attivo per la fessurazione",
    "Risskraft der gezogenen Querschnittshälfte":
        "Forza di fessurazione della metà tesa [Querschnitt:del]",
    "Risskraft des ganzen Querschnitts": "Forza di fessurazione [Querschnitt:del] intera",
    "Rissmoment des ungerissenen Querschnitts": "[Rissmoment:Sg] [Querschnitt:del] non fessurata",
    "Rissmoment des ungerissenen, vorgespannten Querschnitts":
        "[Rissmoment:Sg] [Querschnitt:del] non fessurata e precompressa",
    "Saint-Venant-Anteil der ideellen Kippspannung":
        "Quota di Saint-Venant [Spannung:del] critica di [Kippen:sg]",
    "Saint-Venant-Anteil, mit K = I_T": "Quota di Saint-Venant, con K = I_T",
    "Schaftdurchmesser des Kopfbolzendübels": "Diametro del gambo del piolo con testa",
    "Schiefe Biegung": "[Biegung:Sg] deviata",
    "Schlankheit beim Kippen": "[Schlankheit:Sg] per [Kippen:il]",
    "Schlankheit beim Kippen, W nach der Klasse":
        "[Schlankheit:Sg] per [Kippen:il], W secondo [Sorte:il]",
    "Schlankheit beim Kippen, mit Σ f_y W": "[Schlankheit:Sg] per [Kippen:il], con Σ f_y W",
    "Schlankheit beim Knicken": "[Schlankheit:Sg] per [Knicken:il]",
    "Schlankheit um {achse}": "[Schlankheit:Sg] attorno a {achse}",
    "Schlankheit um {achse}, mit Σ f_y A": "[Schlankheit:Sg] attorno a {achse}, con Σ f_y A",
    "Schlankheit um {a}": "[Schlankheit:Sg] attorno a {a}",
    "Schnittgrössen aus der Spannungsverteilung":
        "[Schnittgrösse:Pl] dalla distribuzione [Spannung:dei]",
    "Schon die Normalkraft allein trägt nicht": "Già [Normalkraft:il] da solo non è sopportato",
    "Schon die Normalkraft allein trägt nicht: so weit müsste sie kleiner sein.":
        (
            "Già [Normalkraft:il] da solo non è sopportato: dovrebbe essere minore di questa "
            "quantità."),
    "Schubbeulen des Blechs, ohne Quersteifen":
        "[Beulen:Sg] per [Schub:sg] [Blech:del], senza irrigidimenti trasversali",
    "Schubfestigkeit, mit η": "[Scherfestigkeit:Sg], con η",
    "Schubfluss aus der Kraft im abgetrennten Teil":
        "[Schubfluss:Sg] dalla forza nella parte separata",
    "Schubfluss – die Kraft im abgetrennten Teil bei M und daneben":
        "[Schubfluss:Sg] – la forza nella parte separata con M e subito accanto",
    "Schubfluss – {analyse.name}": "[Schubfluss:Sg] – {analyse.name}",
    "Schubfläche für V_{r}: der Schnitt bei {r} = {schnitt.lage:.1f} mm":
        "Area di [Schub:sg] per V_{r}: [Schnitt:il] a {r} = {schnitt.lage:.1f} mm",
    "Schublänge einer Blechverbunddecke": "[Spannweite:Sg] di [Schub:sg] di [Blechverbunddecke:un]",
    "Schublänge – der Abstand a der Einzellasten vom nächsten Auflager":
        (
            "[Spannweite:Sg] di [Schub:sg] – la distanza a [Einzellast:dei] [Auflager:dal] più "
            "vicino"),
    "Schublänge, gleichmässig verteilt – {ls.feld.beschriftung}":
        "[Spannweite:Sg] di [Schub:sg], distribuzione uniforme – {ls.feld.beschriftung}",
    "Schubspannung aus Torsion, in der Mitte der langen Seite":
        "[Schubspannung:Sg] dovuta [Torsion:al], al centro del lato lungo",
    (
        "Schubspannung nach Jourawski – auf dem Schnitt quer zur Querkraft, auf dem S/b am "
        "grössten ist; S ist das statische Moment jenseits davon, b seine Breite"):
        (
            "[Schubspannung:Sg] secondo Jourawski – [Schnitt:sul] trasversale [Querkraft:al] su "
            "cui S/b è massimo; S è [Moment:il] statico oltre essa, b la sua larghezza"),
    "Schubwiderstand, Betonstauchung": "[Widerstand:Sg] a [Schub:sg], schiacciamento [Beton:del]",
    "Schubwiderstand, Versagen des Dübels": "[Widerstand:Sg] a [Schub:sg], [Bruch:sg] [Dübel:del]",
    "Schubwände und ihre Steifigkeit": "[Schubwand:Pl] e la loro [Steifigkeit:sg]",
    "Schwerpunkt der zusammengefassten Lage – {lage.text}":
        "[Schwerpunkt:Sg] dello strato riunito – {lage.text}",
    "Schwerpunkt des Blechs über seiner Unterkante":
        "[Schwerpunkt:Sg] [Blech:del] sopra il suo [Kante:sg] inferiore",
    "So weit darf τ_d wachsen, mit der Torsion zusammen":
        "Fin dove può crescere τ_d, insieme [Torsion:al]",
    "Spannung aus der Vorspannung an der Ecke": "[Spannung:Sg] dovuta [Vorspannung:al] [Ecke:nel]",
    "Spannung im ungerissenen Querschnitt": "[Spannung:Sg] [Querschnitt:nel] non fessurata",
    "Spannung im ungerissenen Querschnitt, Nulllinie waagrecht":
        "[Spannung:Sg] [Querschnitt:nel] non fessurata, [Nulllinie:sg] orizzontale",
    "Sprödes Versagen je Richtung": "[Bruch:Sg] fragile per direzione",
    "Stahl fliesst (σ_s = {erg_sigma_s:.0f} N/mm²) → Vergleich über die Dehnung.":
        "L’acciaio snerva (σ_s = {erg_sigma_s:.0f} N/mm²) → confronto tramite [Dehnung:il].",
    "Stahlfläche der Linie": "Area d’acciaio della linea",
    "Stahlspannung, höchstens die Fliessgrenze":
        "[Spannung:Sg] nell’acciaio, al massimo [Fliessgrenze:il]",
    "Statische Höhe der Decke": "[statische Höhe:Sg] [Decke:del]",
    "Statische Höhe – bis zum Schwerpunkt des Blechs":
        "[statische Höhe:Sg] – fino [Schwerpunkt:al] [Blech:del]",
    "Statisches Moment jenseits des Schnitts": "[Moment:Sg] statico oltre [Schnitt:il]",
    "Steifigkeit des Betons": "[Steifigkeit:Sg] [Beton:del]",
    "Stossartige Einwirkung: η_t = 1.4 hebt die Bemessungswerte":
        "[Einwirkung:Sg] impulsiva: η_t = 1.4 aumenta [Bemessungswert:i]",
    "Stützpunkte der Interpolation": "Punti di interpolazione",
    "Teile aus Baustahl": "Parti in [Baustahl:sg]",
    "Teilung aus der Stabzahl – {q.bezeichnung}":
        "[Teilung:Sg] dal numero di barre – {q.bezeichnung}",
    "Teilung in y aus der Stabzahl": "[Teilung:Sg] in y dal numero di barre",
    "Teilverdübelung": "[Verdübelung:Sg] parziale",
    "Torsion aus der lotrechten Kraft der Spannglieder":
        "[Torsion:Sg] dovuta alla forza verticale [Spannglied:dei]",
    "Torsion der Wände": "[Torsion:Sg] [Wand:dei]",
    "Torsion der Wände neben geneigten Spanngliedern":
        "[Torsion:Sg] [Wand:dei] accanto [Spannglied:ai] inclinati",
    "Torsion in den Zellen (Bredt, mehrzellig)": "[Torsion:Sg] nelle celle (Bredt, pluricellulare)",
    "Torsionsbeiwert des Rechtecks": "Coefficiente di [Torsion:sg] del rettangolo",
    (
        "Torsionsbeiwert nach Saint-Venant: die grösste Schubspannung liegt in der Mitte der "
        "langen Seite"):
        (
            "Coefficiente di [Torsion:sg] secondo Saint-Venant: [Schubspannung:il] massima si "
            "trova a metà del lato lungo"),
    "Torsionswiderstandsmoment: τ_tor = T/W_T":
        "[Widerstandsmoment:Sg] a [Torsion:sg]: τ_tor = T/W_T",
    "Trägheitsmoment des Druckgurts, quer zum Flansch":
        "[Trägheitsmoment:Sg] [Flansch:del] compressa, trasversalmente [Flansch:al]",
    "Trägheitsradius": "Raggio d’inerzia",
    "Trägheitsradius des Druckgurts": "Raggio d’inerzia [Flansch:del] compressa",
    "Trägheitsradius um {a}": "Raggio d’inerzia attorno a {a}",
    "Um {achse}: gehalten, L_K,{achse} = 0 – kein Knicken um {achse}.":
        "Attorno a {achse}: vincolato, L_K,{achse} = 0 – [Knicken:nessun] attorno a {achse}.",
    "Um {a} trägt schon die Druckkraft allein nicht: so weit müsste sie kleiner sein.":
        (
            "Attorno a {a} già [Druckkraft:il] da sola non è sopportata: ecco di quanto dovrebbe "
            "essere ridotta."),
    "Umlauf-Schubfluss der Zellen (Bredt)": "[Schubfluss:Sg] circolatorio delle celle (Bredt)",
    "Ungewollte Ausmitte": "[Ausmitte:Sg] non intenzionale",
    "Ungewollte Ausmitte – allgemein": "[Ausmitte:Sg] non intenzionale – caso generale",
    (
        "Unter Zug reisst ein zu schwach bewehrter Querschnitt und versagt im selben Augenblick: "
        "die Kraft, die der Beton beim Reissen abgibt, kann die Bewehrung nicht übernehmen. "
        "Nachgewiesen wird darum, dass ihr Widerstand die Risskraft übertrifft – mit f_yd, nicht "
        "mit der zulässigen Spannung der Zwängung. Die Begrenzung massiger Bauteile auf 500 mm "
        "gilt der Rissbreite (SIA 262:2025, 4.4.2.3.7), nicht dem Widerstand: hier reisst der "
        "ganze Querschnitt."):
        (
            "A trazione, [Querschnitt:un] armata troppo debolmente cede nell’istante stesso della "
            "fessurazione: [Bewehrung:il] non può assumere la forza che [Beton:il] rilascia "
            "fessurandosi. Si dimostra quindi che [Widerstand:il] [Bewehrung:del] superi la forza "
            "di fessurazione – con f_yd, non con [Spannung:il] ammissibile [Zwängung:del]. La "
            "limitazione a 500 mm per [Bauteil:i] massicci riguarda [Rissbreite:il] (SIA 262:2025,"
            " 4.4.2.3.7), non [Widerstand:il]: qui [Querschnitt:il] intera è fessurata."),
    (
        "Unter häufiger Einwirkung darf die Bewehrung nicht fliessen – sonst bleiben Risse und "
        "Durchbiegung dauerhaft."):
        (
            "Sotto [Einwirkung:sg] frequente [Bewehrung:il] non deve snervarsi – altrimenti "
            "[Riss:i] e [Durchbiegung:il] restano permanenti."),
    (
        "Unter quasi-ständiger Einwirkung begrenzt die Stahlspannung die Rissbreite – dieselbe "
        "Grenze wie bei der Zwängung, nur dass die Spannung hier aus den Lasten kommt und nicht "
        "aus einer aufgezwungenen Verformung."):
        (
            "Sotto [Einwirkung:sg] quasi permanente [Spannung:il] nell’acciaio limita "
            "[Rissbreite:il] – lo stesso limite che per [Zwängung:il], solo che qui [Spannung:il] "
            "proviene [Last:dai] e non da una [Verformung:sg] impressa."),
    (
        "Verdübelung voll angenommen, wie 5.1.2.1 es tut: Stahl und Beton tragen zusammen, ohne "
        "Schlupf. Die Dübel prüft das Werkzeug, wo in der Kachel «Verdübelung» Kopfbolzendübel "
        "gewählt sind."):
        (
            "[Verdübelung:Sg] assunta completa, come fa 5.1.2.1: acciaio e [Beton:sg] portano "
            "insieme, senza [Gleiten:sg] relativo. Lo strumento controlla [Dübel:i] dove nel "
            "riquadro «[Verdübelung:Sg]» sono scelti pioli con testa."),
    "Vergrösserungsfaktor der Imperfektion": "Fattore di amplificazione dell’imperfezione",
    "Vergrösserungsfaktor um {a}": "Fattore di amplificazione attorno a {a}",
    "Versatz des wirksamen Schwerpunkts": "Scostamento [Schwerpunkt:del] efficace",
    "Versatz: Moment der Querkraftanteile um den Schwerpunkt":
        "Scostamento: [Moment:sg] delle componenti [Querkraft:del] attorno [Schwerpunkt:al]",
    "Verschiebung des Schwerpunkts im wirksamen Querschnitt":
        "[Verschiebung:Sg] [Schwerpunkt:del] [Querschnitt:nel] efficace",
    "Verschiebung des Schwerpunkts in {achse}": "[Verschiebung:Sg] [Schwerpunkt:del] in {achse}",
    "Verschiebung des wirksamen Schwerpunkts in {achse}, bei Druck":
        "[Verschiebung:Sg] [Schwerpunkt:del] efficace in {achse}, a compressione",
    "Volle Verdübelung verlangt": "[Verdübelung:Sg] completa richiesta",
    (
        "Was der Holzquerschnitt aufnimmt, ohne Bezug auf einen Lastfall: je Beanspruchung allein,"
        " linear, mit den Bemessungswerten der Tabellen und η_w der Feuchteklasse – ohne "
        "stossartige Einwirkung. Knicken und Kippen gehören dem Stab und sind hier nicht dabei."):
        (
            "Ciò che [Querschnitt:il] in [Holz:sg] sopporta, senza riferimento a [Lastfall:un]: "
            "ogni [Schnittgrösse:sg] da sola, in modo lineare, con [Bemessungswert:i] delle "
            "tabelle e η_w [Feuchteklasse:del] – senza [Einwirkung:pl] impulsive. [Knicken:Il] e "
            "[Kippen:il] riguardano [Stab:il] e qui non sono considerati."),
    (
        "Was der Stahlquerschnitt aufnimmt, ohne Bezug auf einen Lastfall: die Querschnittsklasse "
        "bei Druck und bei Biegung, die Widerstände des Querschnitts gegen Zug, Druck und Biegung "
        "und, mit Profilen, gegen Querkraft. Knicken und Kippen gehören dem Stab und sind hier "
        "nicht dabei."):
        (
            "Ciò che [Querschnitt:il] in acciaio sopporta, senza riferimento a [Lastfall:un]: "
            "[Sorte:il] [Querschnitt:del] a compressione e a [Biegung:sg], [Widerstand:i] "
            "[Querschnitt:del] a trazione, compressione e [Biegung:sg] e, con [Profil:pl], "
            "[Querkraft:al]. [Knicken:Il] e [Kippen:il] riguardano [Stab:il] e qui non sono "
            "considerati."),
    (
        "Was der Verbundquerschnitt aufnimmt, ohne Bezug auf einen Lastfall: die Widerstände gegen"
        " Zug, Druck und Biegung, plastisch nach SIA 264, und mit Profilen gegen Querkraft – die "
        "trägt der Stahl allein (4.3.2.2). Mit Kopfbolzendübeln dazu, was einer trägt. Knicken und"
        " Kippen gehören dem Träger und sind hier nicht dabei."):
        (
            "Ciò che [Querschnitt:il] mista sopporta, senza riferimento a [Lastfall:un]: "
            "[Widerstand:i] a trazione, compressione e [Biegung:sg], plastiche secondo SIA 264, e,"
            " con [Profil:pl], [Querkraft:al] – che porta il solo acciaio (4.3.2.2). Con pioli con"
            " testa, inoltre ciò che porta un piolo. [Knicken:Il] e [Kippen:il] riguardano "
            "[Träger:il] e qui non sono considerati."),
    (
        "Was die Blechverbunddecke aufnimmt, ohne Bezug auf einen Lastfall: die Widerstände gegen "
        "Zug, Druck und Biegung, plastisch wie im Verbundträger, gegen Querkraft und gegen den "
        "Längsschub zwischen Blech und Beton nach der m-k-Methode – alle über die ganze "
        "gezeichnete Breite b. Dazu die Schlankheit L/d_p: bis 26 muss die Durchbiegung nicht "
        "gerechnet werden."):
        (
            "Ciò che [Blechverbunddecke:il] sopporta, senza riferimento a [Lastfall:un]: "
            "[Widerstand:i] a trazione, compressione e [Biegung:sg], plastiche come [Träger:nel] "
            "mista, [Querkraft:al] e [Längsschub:al] tra [Blech:il] e [Beton:il] secondo "
            "[Verfahren:il] m-k – tutte sull’intera larghezza disegnata b. Inoltre "
            "[Schlankheit:il] L/d_p: fino a 26 non occorre calcolare [Durchbiegung:il]."),
    "Was die Dübel bis zum Momentennullpunkt tragen":
        "Ciò che portano [Dübel:i] fino al punto di [Moment:sg] nullo",
    "Was die Dübel eines Lastfalls erlauben, rechnet sein Nachweis.":
        "Ciò che permettono [Dübel:i] di [Lastfall:un] lo calcola la sua [Nachweis:sg].",
    "Was die Dübel tragen – weniger als N_c,f": "Ciò che portano [Dübel:i] – meno di N_c,f",
    "Was die Wände tragen: die Last ohne die lotrechte Kraft der Glieder":
        "Ciò che portano [Wand:i]: [Last:il] senza la forza verticale [Spannglied:dei]",
    "Was die Wände von T tragen": "Quota di T portata [Wand:dai]",
    "Was die Wände von V_z tragen": "Quota di V_z portata [Wand:dai]",
    "Was die Zellen tragen": "Ciò che portano le celle",
    "Weiteste Faser": "Fibra più lontana",
    "Weiteste Faser von der Nulllinie": "Fibra più lontana [Nulllinie:dal]",
    "Welche Stäbe welche Grenze haben": "Quali barre hanno quale limite",
    "Welche Werte angesetzt werden": "Quali valori si adottano",
    "Werkstoff": "[Werkstoff:Sg]",
    "Werkstoffgesetze der Verformung": "[Werkstoffgesetz:Pl] per [Verformung:il]",
    "Werkstoffgesetze im Gebrauchszustand": "[Werkstoffgesetz:Pl] allo stato di servizio",
    "Werkstoffgesetze im gerissenen Zustand": "[Werkstoffgesetz:Pl] allo stato fessurato",
    "Werkstoffgesetze – {titel}": "[Werkstoffgesetz:Pl] – {titel}",
    "Werte des Holzquerschnitts": "Valori [Querschnitt:del] in [Holz:sg]",
    "Wertigkeit im gerissenen Zustand": "Coefficiente di omogeneizzazione allo stato fessurato",
    "Widerstand der Bügel{zug}": "[Widerstand:Sg] [Bügel:dei]{zug}",
    "Widerstand der Druckdiagonalen{zug}": "[Widerstand:Sg] [Druckdiagonale:dei]{zug}",
    "Widerstand einer Wand (Fachwerk, ihre Länge l als Hebelarm)":
        "[Widerstand:Sg] di [Wand:un] ([Fachwerk:sg], la sua lunghezza l come [Hebelarm:sg])",
    "Widerstand im normierten Diagramm": "[Widerstand:Sg] [Diagramm:nel] normalizzato",
    "Widerstand in Klasse 4, am wirksamen Querschnitt":
        "[Widerstand:Sg] [Sorte:nel] 4, [Querschnitt:sul] efficace",
    "Widerstand in der Richtung der Einwirkung": "[Widerstand:Sg] nella direzione [Einwirkung:del]",
    "Widerstand um {g.verstaerkt} mal 1 − N_Ed/N_cr,{g.verstaerkt}":
        "[Widerstand:sg] attorno a {g.verstaerkt} moltiplicata per 1 − N_Ed/N_cr,{g.verstaerkt}",
    "Widerstandsbeiwert der Verdübelung": "[Widerstandsbeiwert:Sg] [Verdübelung:del]",
    "Widerstandsbeiwert für Verbund": "[Widerstandsbeiwert:Sg] per le strutture miste",
    "Widerstandsbeiwert für Verbund, auch mit charakteristischen Werten":
        "[Widerstandsbeiwert:Sg] per le strutture miste, anche con [charakteristischer Wert:i]",
    "Widerstandsbeiwert, auch mit charakteristischen Werten":
        "[Widerstandsbeiwert:Sg], anche con [charakteristischer Wert:i]",
    "Widerstandsmoment bis zur weitesten Faser":
        "[Widerstandsmoment:Sg] fino alla fibra più lontana",
    "Widerstandsmoment bis zur weitesten Faser, {stahl}":
        "[Widerstandsmoment:Sg] fino alla fibra più lontana, {stahl}",
    "Widerstandsmoment zum gezogenen Rand, Nulllinie waagrecht":
        "[Widerstandsmoment:Sg] verso [Rand:il] teso, [Nulllinie:sg] orizzontale",
    "Widerstandsmoment zum gezogensten Betonpunkt":
        "[Widerstandsmoment:Sg] verso il punto più teso [Beton:del]",
    "Widerstände in Klasse {x.klasse}: {wie}.": "[Widerstand:Pl] [Sorte:nel] {x.klasse}: {wie}.",
    "Wie die Dehnungsebene gefunden wird": "Come si trova la distribuzione piana [Dehnung:dei]",
    "Wie weit das Moment wachsen darf": "Fin dove può crescere [Moment:il]",
    "Wirksame Fläche": "Area efficace",
    "Wirksame Fläche bei Druck": "Area efficace a compressione",
    "Wirksame Höhe, um die Einlage vermindert": "Altezza efficace, ridotta dell’elemento annegato",
    "Wirksame Zugfestigkeit": "[Zugfestigkeit:Sg] efficace",
    "Wirksamer Elastizitätsmodul": "[Elastizitätsmodul:Sg] efficace",
    "Wirksamer Elastizitätsmodul des Betons": "[Elastizitätsmodul:Sg] efficace [Beton:del]",
    "Wirksamer Elastizitätsmodul von {w.name}, mit dem Kriechen":
        "[Elastizitätsmodul:Sg] efficace di {w.name}, con [Kriechen:il]",
    "Wirksamer Elastizitätsmodul {stoff.name}": "[Elastizitätsmodul:Sg] efficace {stoff.name}",
    "Wirksamer Modul der Parabel": "Modulo efficace della parabola",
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
            "Se [Moment:il] cresce lungo [Bauteil:il], cresce anche la forza nella parte che "
            "[Schnitt:un] separa. Ciò che essa guadagna su una lunghezza Δx passa attraverso "
            "[Schnitt:il]: [Schubfluss:il] v = ΔF′/Δx, con ΔM = V·Δx. F′ è la forza nella parte "
            "separata, da due distribuzioni piane [Dehnung:dei] dell’intera [Querschnitt:sg] – "
            "fessurata, con [Nulllinie:un] orizzontale e le opzioni di [Berechnung:sg] del caso. "
            "In campo elastico è V·S′/I."),
    "Wölbanteil der ideellen Kippspannung":
        "Quota di ingobbamento [Spannung:del] critica ideale di [Kippen:sg]",
    "Wölbanteil: Knickspannung des Druckgurts nach Euler":
        "Quota di ingobbamento: [Spannung:sg] critica euleriana [Flansch:del] compressa",
    "Zelle": "Cella",
    "Zelle {k}": "Cella {k}",
    (
        "Zu jedem Moment wird die Dehnungsebene gesucht, die es im Gleichgewicht hält; aus deren "
        "Krümmung folgt die nächste Ausmitte. Begonnen wird mit e_2d = 0, also ohne Verformung."):
        (
            "Per ogni [Moment:sg] si cerca la distribuzione piana [Dehnung:dei] che lo mantiene in"
            " [Gleichgewicht:sg]; dalla sua [Krümmung:sg] segue [Ausmitte:il] successiva. Si "
            "comincia con e_2d = 0, cioè senza [Verformung:sg]."),
    "Zug im Holz": "Trazione [Holz:nel]",
    "Zugehöriges Moment": "[Moment:Sg] associato",
    "Zugfestigkeit des Dübels, höchstens 500 N/mm²":
        "[Zugfestigkeit:Sg] [Dübel:del], al massimo 500 N/mm²",
    "Zugrichtung n = ({n[0]:.3f}; {n[1]:.3f}), {winkel:.1f}° gegen die y-Achse":
        "Direzione di trazione n = ({n[0]:.3f}; {n[1]:.3f}), {winkel:.1f}° rispetto [Achse:al] y",
    "Zugspannung": "[Spannung:Sg] di trazione",
    "Zugwiderstand der Bewehrung": "[Widerstand:Sg] a trazione [Bewehrung:del]",
    "Zugwiderstand der Lage": "[Widerstand:Sg] a trazione dello strato",
    "Zugwiderstand eines Holzquerschnitts":
        "[Widerstand:Sg] a trazione di [Querschnitt:un] in [Holz:sg]",
    "Zugwiderstand, am gezeichneten Querschnitt":
        "[Widerstand:Sg] a trazione, [Querschnitt:sul] disegnata",
    "Zugwiderstand, Σ A · f je Werkstoff": "[Widerstand:Sg] a trazione, Σ A · f per [Werkstoff:sg]",
    "Zugwiderstand, Σ f A je Werkstoff": "[Widerstand:Sg] a trazione, Σ f A per [Werkstoff:sg]",
    "Zugwiderstand: Σ A · f gezogen": "[Widerstand:Sg] a trazione: Σ A · f in trazione",
    "Zulässige Dehnung": "[Dehnung:Sg] ammissibile",
    "Zulässige Stahlspannung": "[Spannung:Sg] ammissibile nell’acciaio",
    "Zulässige Stahlspannung (Rissbreite w_nom = {w_formatiert} mm)":
        "[Spannung:Sg] ammissibile nell’acciaio ([Rissbreite:sg] w_nom = {w_formatiert} mm)",
    "Zulässige Stahlspannung (normale Anforderung)":
        "[Spannung:Sg] ammissibile nell’acciaio (requisito normale)",
    "Zusammengefasste Bewehrung": "[Bewehrung:Sg] raggruppata",
    "Zuwachs des Moments über Δx": "Incremento [Moment:del] su Δx",
    "Zweiachsig: beide Achsen linear zusammen":
        "Biassiale: entrambi [Achse:i] combinati linearmente",
    (
        "Zweiachsige Biegung: für (51) mit η = 1 – σ_cr,D = {m.sigma_cr:.1f} N/mm², λ̄_D = "
        "{m.lam:.3f}, χ_D = {m.chi:.3f}."):
        (
            "[Biegung:Sg] biassiale: per (51) con η = 1 – σ_cr,D = {m.sigma_cr:.1f} N/mm², λ̄_D = "
            "{m.lam:.3f}, χ_D = {m.chi:.3f}."),
    (
        "Zweitens die Werkstoffgesetze: jeder Baustoff rechnet mit seinen Werten, wie oben gewählt"
        " – charakteristisch ohne Teilsicherheitsbeiwerte, mit Bemessungswerten mit ihnen. Ein "
        "Stahl mit f_yd hat sein Plateau dort: eine Stahlspannung darüber gibt es bei ihm nicht, "
        "und eine Grenze darüber kann nicht überschritten werden."):
        (
            "In secondo luogo [Werkstoffgesetz:i]: ogni [Werkstoff:sg] si calcola con i propri "
            "valori, come scelti sopra – caratteristici senza [Partialfaktor:pl], "
            "[Bemessungswert:pl] con essi. Un acciaio con f_yd ha lì il suo plateau: una "
            "[Spannung:sg] nell’acciaio superiore non esiste per esso, e un limite superiore non "
            "può essere superato."),
    (
        "Zweitens die Werkstoffgesetze: sie rechnen hier mit den Bemessungswerten f_cd und f_yd. "
        "Das Plateau des Stahls liegt damit bei f_yd – eine Stahlspannung darüber gibt es nicht, "
        "und eine Grenze darüber kann nicht überschritten werden."):
        (
            "In secondo luogo [Werkstoffgesetz:i]: qui usano [Bemessungswert:i] f_cd e f_yd. Il "
            "plateau dell’acciaio si trova quindi a f_yd – non esiste una [Spannung:sg] "
            "nell’acciaio superiore, e un limite superiore non può essere superato."),
    (
        "Zweitens die Werkstoffgesetze: sie rechnen ohne Teilsicherheitsbeiwerte. Der Stahl ist "
        "linear bis f_yk und fliesst dann, der Beton trägt höchstens f_ck. Die Norm verlangt im "
        "Gebrauch Mittelwerte (SIA 262:2025, 4.4.1.2). Einen Mittelwert der Fliessgrenze nennt sie"
        " nicht, darum f_yk. Beim Beton wäre es f_cm, das höher liegt: mit f_ck kommt der Beton "
        "früher an seine Grenze, und die Stahlspannung wird eher grösser – das liegt auf der "
        "sicheren Seite. Läge das Plateau des Stahls bei f_yd, bliebe jede Stahlspannung darunter,"
        " und eine Grenze darüber könnte nie überschritten werden."):
        (
            "In secondo luogo [Werkstoffgesetz:i]: si applicano senza [Partialfaktor:pl]. "
            "L’acciaio è lineare fino a f_yk e poi si snerva; [Beton:il] porta al massimo f_ck. "
            "Per [Gebrauchstauglichkeit:il] [Norm:il] richiede [Mittelwert:pl] (SIA 262:2025, "
            "4.4.1.2). Non indica [Mittelwert:nessun] [Fliessgrenze:del], perciò f_yk. Per "
            "[Beton:il] sarebbe f_cm, che è più alto: con f_ck [Beton:il] raggiunge prima il suo "
            "limite, e [Spannung:il] nell’acciaio tende a essere maggiore – ciò è a favore di "
            "sicurezza. Se il plateau dell’acciaio fosse a f_yd, ogni [Spannung:sg] nell’acciaio "
            "resterebbe al di sotto, e un limite superiore non potrebbe mai essere superato."),
    "aus der Vorspannung, an der Ecke": "[Vorspannung:dal], [Ecke:nel]",
    (
        "beide {suche.wie}; beide beginnen bei der Ebene, die zuletzt gefunden wurde, und grenzen "
        "die Stelle von dort mit wachsenden Schritten ein"):
        (
            "entrambe {suche.wie}; entrambe partono dalla distribuzione trovata per ultima e da lì"
            " circoscrivono il punto con passi crescenti"),
    "beider Stege": "di entrambe [Steg:i]",
    "beim Kippen": "per [Kippen:il]",
    (
        "d wird von der gedrückten Randfaser aus gemessen: bei den unteren Lagen von der "
        "Oberkante, bei den oberen von der Unterkante. Grundbewehrung und Zulage einer Lage zählen"
        " mit ihrem gemeinsamen Schwerpunkt."):
        (
            "d si misura dalla fibra estrema compressa: per gli strati inferiori dal lembo "
            "superiore, per quelli superiori dal lembo inferiore. [Grundbewehrung:Il] e "
            "[Zulage:il] di uno strato contano con il loro [Schwerpunkt:sg] comune."),
    (
        "d_v = {d_v:.1f} mm ≤ 0 – die Einlage reicht über die ganze statische Höhe → ohne Bügel "
        "kein Querkraftwiderstand."):
        (
            "d_v = {d_v:.1f} mm ≤ 0 – l’elemento annegato si estende su tutta [statische Höhe:il] "
            "→ senza [Bügel:pl] [Querkraftwiderstand:nessun]."),
    "den Querschnitt": "[Querschnitt:del]",
    "der Baustahl": "[Baustahl:il]",
    "der Stahl mit dem Kammerbeton": "l’acciaio con [Beton:il] tra [Flansch:i]",
    "des Stegs": "[Steg:del]",
    "elastisch (5.2.9)": "elastico (5.2.9)",
    (
        "f_d gedrückt mit der Wahl der Tragsicherheit, f_k mit γ = 1; der Beton {beton}, ohne die "
        "Fläche von Profil und Stäben."):
        (
            "f_d a compressione con la scelta per [Tragsicherheit:il], f_k con γ = 1; [Beton:il] "
            "{beton}, senza l’area [Profil:del] e delle barre."),
    "f_k ist {kennwerte}; γ ist {beiwerte}.": "f_k è {kennwerte}; γ è {beiwerte}.",
    (
        "f_u = {k.f_u:g} N/mm² angegeben; (31) rechnet mit höchstens {vd.F_U_HOECHSTENS:g} N/mm² "
        "(6.1.2.1)."):
        (
            "f_u = {k.f_u:g} N/mm² indicato; (31) usa al massimo {vd.F_U_HOECHSTENS:g} N/mm² "
            "(6.1.2.1)."),
    "f_y in der Dicke der Gruppe": "f_y per lo spessore del gruppo",
    (
        "hier nicht mitgezählt – N_Riss gilt ohne Vorspannung, N_s,adm nur mit dem Betonstahl. Den"
        " Spannstahl mitzuzählen liesse {REFERENZ_SPANNSTAHL} zu; das Werkzeug tut es noch nicht."):
        (
            "qui non considerati – N_Riss vale senza [Vorspannung:sg], N_s,adm solo con "
            "[Betonstahl:il]. {REFERENZ_SPANNSTAHL} permetterebbe di considerare [Spannstahl:il]; "
            "lo strumento non lo fa ancora."),
    "häufig": "frequente",
    "häufiger": "frequente",
    "im gefüllten Rohr mit {vs.ROHR_FAKTOR:.1f} f_ck (5.3.2.5)":
        "[Rohr:nel] riempito con {vs.ROHR_FAKTOR:.1f} f_ck (5.3.2.5)",
    "in der Kachel «Längsschub»": "nel riquadro «[Längsschub:Sg]»",
    "kein Gleichgewicht": "[Gleichgewicht:nessun]",
    "keine Querbewehrung y": "[Bewehrung:nessun] trasversale y",
    "mit Verbund bis zur Fliessgrenze": "con [Verbund:sg], fino [Fliessgrenze:al]",
    (
        "nicht mitgezählt, weder ihre Vorspannung in N_Riss noch ihr Widerstand. Beides liesse "
        "{Zugversagen.REFERENZ} zu; das Werkzeug tut es noch nicht."):
        (
            "non considerati, né la loro [Vorspannung:sg] in N_Riss né la loro [Widerstand:sg]. "
            "{Zugversagen.REFERENZ} permetterebbe entrambe le cose; lo strumento non lo fa ancora."),
    "ohne Einwirkung": "senza [Einwirkung:sg]",
    "ohne Verbund die Kraft nach dem Spannen": "senza [Verbund:sg], la forza dopo la tesatura",
    "plastisch": "plastico",
    "reiner Druck, gleichmässig": "compressione pura, uniforme",
    "reiner Zug, gleichmässig": "trazione pura, uniforme",
    "trägt V_z mit → P∞": "contribuisce a portare V_z → P∞",
    "{achse.widerstand} aus den Teilkräften": "{achse.widerstand} dalle forze parziali",
    "{b.gleichung}: Normalkraft allein": "{b.gleichung}: [Normalkraft:sg] da solo",
    "{b.gleichung}: schon N_Ed allein überschreitet die Gleichung.":
        "{b.gleichung}: già N_Ed da solo supera l’equazione.",
    "{b.gleichung}: wie weit die Momente wachsen dürfen":
        "{b.gleichung}: fin dove possono crescere [Moment:i]",
    "{beschriftung}: je Wand": "{beschriftung}: per [Wand:sg]",
    (
        "{f.rippen} Rippen im Abstand b_s = {f.b_s:g} mm, {hinterschnitten_if_f}; h = {f.h:g} mm, "
        "h_p = {f.h_p:g} mm, b_o = {f.b_o:g} mm, b_u = {f.b_u:g} mm, A_p = {f.A_p:g} mm² je m nach"
        " dem Datenblatt."):
        (
            "{f.rippen} [Rippe:pl] a distanza b_s = {f.b_s:g} mm, {hinterschnitten_if_f}; h = "
            "{f.h:g} mm, h_p = {f.h_p:g} mm, b_o = {f.b_o:g} mm, b_u = {f.b_u:g} mm, A_p = "
            "{f.A_p:g} mm² per m secondo la scheda tecnica."),
    "{g.name}: verschmiert, als Stäbe mit 150 mm Teilung":
        "{g.name}: distribuita, come barre con [Teilung:sg] di 150 mm",
    "{name} gezogen {zug:.1f} N/mm²": "{name} a trazione {zug:.1f} N/mm²",
    "{nummer}, {faktor}: ohne Moment – die Normalkraft dürfte das {g.alpha:.3f}-fache sein":
        (
            "{nummer}, {faktor}: senza [Moment:sg] – [Normalkraft:il] potrebbe essere moltiplicato"
            " per {g.alpha:.3f}"),
    (
        "{nummer}, {faktor}: schon die Normalkraft allein trägt nicht – sie dürfte das "
        "{g.alpha_N:.3f}-fache sein."):
        (
            "{nummer}, {faktor}: già [Normalkraft:il] da solo non è sopportato – potrebbe essere "
            "moltiplicato solo per {g.alpha_N:.3f}."),
    "{nummer}, {faktor}: wie weit die Momente wachsen dürfen":
        "{nummer}, {faktor}: fin dove possono crescere [Moment:i]",
    "{nummer}. Lage ohne Bewehrung → kein Nachweis.":
        "Strato {nummer} senza [Bewehrung:sg] → [Nachweis:nessun].",
    (
        "{n}. Lage: zwischen den Stäben bleibt kein Platz, lichter Abstand {_mm_licht} mm "
        "({REFERENZ_ABSTAND})."):
        (
            "Strato {n}: tra le barre non resta spazio, distanza libera {_mm_licht} mm "
            "({REFERENZ_ABSTAND})."),
    (
        "{omega.symbol} = {omega.groesse.si:.2f}: ab ρ′ = 5 % gibt (104) keinen positiven Faktor →"
        " kein Nachweis."):
        (
            "{omega.symbol} = {omega.groesse.si:.2f}: da ρ′ = 5 % (104) non dà alcun fattore "
            "positivo → [Nachweis:nessun]."),
    (
        "{querkraft} über der Hälfte von V_Rd: was die Bleche, in denen sie steht, für Normalkraft"
        " und Biegung verlieren"):
        (
            "{querkraft} oltre la metà di V_Rd: ciò che perdono per [Normalkraft:il] e "
            "[Biegung:il] [Blech:i] in cui essa agisce"),
    (
        "{s.lage.beschreibung}, {s.art.value}: so kennt Tabelle 7 den Querschnitt "
        "({vs.REFERENZ_ART})."):
        (
            "{s.lage.beschreibung}, {s.art.value}: così la tabella 7 identifica [Querschnitt:il] "
            "({vs.REFERENZ_ART})."),
    "{s.name}: so lang trennt er Material von Material":
        "{s.name}: lunghezza su cui separa [Material:sg] da [Material:sg]",
    "{seite.beschriftung}: kein gezogener Stab → x/d null.":
        "{seite.beschriftung}: nessuna barra tesa → x/d nullo.",
    "{self.THEMA}, je Stab": "{self.THEMA}, per barra",
    "{stand_rstrip} → kein Schubfluss.": "{stand_rstrip} → nessun [Schubfluss:sg].",
    "{titel}, Nulllinie gekippt": "{titel}, [Nulllinie:sg] inclinato",
    "{titel}, {wie}, je Baustahl mit seinem f_y":
        "{titel}, {wie}, ogni [Baustahl:sg] con il suo f_y",
    "{titel}: die Linie trifft {achse.gegen.name} = 0 nicht.":
        "{titel}: la linea non raggiunge {achse.gegen.name} = 0.",
    "{titel}: je Baustahl": "{titel}: per [Baustahl:sg]",
    "{titel}: je Werkstoff": "{titel}: per [Werkstoff:sg]",
    "{wd.ROHR_KLASSE_4} Der Widerstand steht darum auf null.":
        "{wd.ROHR_KLASSE_4} [Widerstand:Il] è quindi posta a zero.",
    "{wo} gezogen, wo n_y y + n_z z > {v:.1f} mm": "{wo} teso dove n_y y + n_z z > {v:.1f} mm",
    "{x.gleichung} um {a}: die Druckkraft allein":
        "{x.gleichung} attorno a {a}: [Druckkraft:il] da sola",
    "{x.gleichung} um {a}: schon die Druckkraft allein trägt nicht":
        "{x.gleichung} attorno a {a}: già [Druckkraft:il] da sola non è sopportata",
    "{x.gleichung} um {a}: wie weit die Momente wachsen dürfen":
        "{x.gleichung} attorno a {a}: fin dove possono crescere [Moment:i]",
    "|N_Ed| erreicht N_cr,eff,{a}: die Stütze knickt aus, k wächst ohne Grenze.":
        "|N_Ed| raggiunge N_cr,eff,{a}: [Stütze:il] sbanda, k cresce senza limite.",
    (
        "Über alles h × b = {h:.0f} × {b:.0f} mm, h/b = {s.hb:.2f} – zulässig von {vs.HB_AB:g} bis"
        " {vs.HB_BIS:g} ({vs.REFERENZ_HB})."):
        (
            "Ingombro totale h × b = {h:.0f} × {b:.0f} mm, h/b = {s.hb:.2f} – ammissibile da "
            "{vs.HB_AB:g} a {vs.HB_BIS:g} ({vs.REFERENZ_HB})."),
    "ΔN aus Querkraft und Torsion": "ΔN dovuto [Querkraft:al] e [Torsion:al]",
    "α = {alpha_min}° … {alpha_max}° ganzgradig → grösster Widerstand bei α = {alpha}°.":
        (
            "α = {alpha_min}° … {alpha_max}° a gradi interi → [Widerstand:il] massima con α = "
            "{alpha}°."),
    "γ_a = γ_M1 des Baustahls": "γ_a = γ_M1 [Baustahl:del]",
    "λ_rel,m nicht über 0.75: der Stab kippt nicht, k_m = 1":
        "λ_rel,m non oltre 0.75: [Stab:il] non svergola, k_m = 1",
    "λ_rel,m über 1.4": "λ_rel,m oltre 1.4",
    "λ_rel,{a} nicht über {knapp_gl_lambda_0}: der Stab knickt nicht, k_c = 1":
        "λ_rel,{a} non oltre {knapp_gl_lambda_0}: [Stab:il] non sbanda, k_c = 1",
    (
        "τ_cd bleibt ein Bemessungswert, auch wo die Tragsicherheit den Beton charakteristisch "
        "rechnet: (26) nennt nur ihn (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "τ_cd resta [Bemessungswert:un], anche dove [Tragsicherheit:il] calcola [Beton:il] con"
            " [charakteristischer Wert:i]: (26) indica solo questo (per impostazione, non "
            "verificato [Norm:nel])."),
    (
        "ψ zählt beim Holz nicht: (37) und (38) nehmen das grösste Moment im Stab, wie es oben "
        "steht."):
        (
            "ψ non conta per [Holz:il]: (37) e (38) prendono [Moment:il] massimo [Stab:nel], come "
            "indicato sopra."),
    "Unten liegen verschiedene Stähle – je Seite eine Lage im Schwerpunkt gibt es nur mit einem.":
        (
            "Sotto: ci sono acciai diversi – un solo strato per lato [Schwerpunkt:nel] è possibile"
            " solo con un unico acciaio."),
    "Oben liegen verschiedene Stähle – je Seite eine Lage im Schwerpunkt gibt es nur mit einem.":
        (
            "Sopra: ci sono acciai diversi – un solo strato per lato [Schwerpunkt:nel] è possibile"
            " solo con un unico acciaio."),
    "Links liegen verschiedene Stähle – je Seite eine Lage im Schwerpunkt gibt es nur mit einem.":
        (
            "A sinistra: ci sono acciai diversi – un solo strato per lato [Schwerpunkt:nel] è "
            "possibile solo con un unico acciaio."),
    (
        "Rechts liegen verschiedene Stähle – je Seite eine Lage im Schwerpunkt gibt es nur mit "
        "einem."):
        (
            "A destra: ci sono acciai diversi – un solo strato per lato [Schwerpunkt:nel] è "
            "possibile solo con un unico acciaio."),
    "Unten: {was} – die Norm sieht mindestens {quer_anteil:.0f} % vor ({REFERENZ_QUER}).":
        "Sotto: {was} – [Norm:il] prevede almeno {quer_anteil:.0f} % ({REFERENZ_QUER}).",
    "Oben: {was} – die Norm sieht mindestens {quer_anteil:.0f} % vor ({REFERENZ_QUER}).":
        "Sopra: {was} – [Norm:il] prevede almeno {quer_anteil:.0f} % ({REFERENZ_QUER}).",
    "die Nulllinie {abstand:.1f} mm von der Mitte zur gedrückten Seite":
        "[Nulllinie:il] a {abstand:.1f} mm dal centro verso il lato compresso",
    "die Nulllinie {abstand:.1f} mm von der Mitte zur gezogenen Seite":
        "[Nulllinie:il] a {abstand:.1f} mm dal centro verso il lato teso",
    "Neigung, {name}": "Inclinazione, {name}",
    "beide {suche.wie}": "entrambe {suche.wie}",
    "hinterschnitten": "a coda di rondine",
    "offen": "aperte",
    "mit {faktor:g} f_ck": "con {faktor:g} f_ck",
    "{querkraft}: {V_Ed} kN ≤ 0.5 · {V_Rd} kN – sie mindert nichts.":
        "{querkraft}: {V_Ed} kN ≤ 0.5 · {V_Rd} kN – non riduce nulla.",
    "(15) um {a}": "(15) attorno a {a}",
    "(24) um {a}: N_Ed erreicht N_cr,eff": "(24) attorno a {a}: N_Ed raggiunge N_cr,eff",
    "(25) um {a}": "(25) attorno a {a}",
    "(25) zweiachsig": "(25) biassiale",
    "(62) und (63)": "(62) e (63)",
    "Betonstauchung, {name}": "Schiacciamento [Beton:del], {name}",
    "Biegung, {seite.beschriftung}": "[Biegung:Sg], {seite.beschriftung}",
    "Druckwiderstand, {wie}": "[Widerstand:Sg] a compressione, {wie}",
    "Zugwiderstand, {wie}": "[Widerstand:Sg] a trazione, {wie}",
    "Klasse {klasse}, massgebend {massgebend}, bei N_Ed = {N:.1f} kN.":
        "[Sorte:Sg] {klasse}, determinante {massgebend}, con N_Ed = {N:.1f} kN.",
    "Klasse {klasse}, massgebend {massgebend}.": "[Sorte:Sg] {klasse}, determinante {massgebend}.",
    "M_{a} (nachgewiesen)": "M_{a} (verificato)",
    "N (nachgewiesen)": "N (verificato)",
    "N_Ed = {N} kN (Zug) → α_min = {alpha_min}°, α_max = {alpha_max}°.":
        "N_Ed = {N} kN (trazione) → α_min = {alpha_min}°, α_max = {alpha_max}°.",
    "Querkraftwiderstand ohne Bügel bei M_Ed = 0, das Kleinere beider Seiten":
        "[Querkraftwiderstand:Sg] senza [Bügel:pl] con M_Ed = 0, la minore dei due lati",
    "Querkraftwiderstand ohne Bügel bei M_Ed = M_Rd, das Kleinere beider Seiten":
        "[Querkraftwiderstand:Sg] senza [Bügel:pl] con M_Ed = M_Rd, la minore dei due lati",
    "Um {a}": "Attorno a {a}",
    "um {a}": "attorno a {a}",
    "Widerstand, {seite.beschriftung}": "[Widerstand:Sg], {seite.beschriftung}",
    "Widerstandsmoment, {seite.beschriftung}": "[Widerstandsmoment:Sg], {seite.beschriftung}",
    "|m_Ed| = {m_Ed} kNm ≤ m_Dd = {m_Dd} kNm → ungerissen, ε_v = 0.":
        "|m_Ed| = {m_Ed} kNm ≤ m_Dd = {m_Dd} kNm → non fessurato, ε_v = 0.",
    "quasi-ständiger": "quasi permanente",
    "wirkt V_z entgegen → P_max": "agisce contro V_z → P_max",
    "x/d = {verhaeltnis:.3f} gegen {grenze:.3f}.":
        "x/d = {verhaeltnis:.3f} rispetto a {grenze:.3f}.",
    "{beschriftung}, allein – massgebend {wand}": "{beschriftung}, da solo – determinante {wand}",
    "{gleichung} um {a}, bei N_Ed = {N:.1f} kN.":
        "{gleichung} attorno a {a}, con N_Ed = {N:.1f} kN.",
    "{gleichung} um {a}.": "{gleichung} attorno a {a}.",
    "{glieder}.": "{glieder}.",
    "{name} (y = {y:.0f} mm, z = {z:.0f} mm)": "{name} (y = {y:.0f} mm, z = {z:.0f} mm)",
    "{name}, bei N_Ed = {N:.1f} kN.": "{name}, con N_Ed = {N:.1f} kN.",
    "{schnitt} trennt ab: {teile} – A′ = {flaeche} mm².":
        "{schnitt} separa: {teile} – A′ = {flaeche} mm².",
    "{tabelle}, freier Rand gedrückt": "{tabelle}, [Rand:sg] libero compresso",
    "{titel}, zusammen": "{titel}, insieme",
    "η = {eta:.2f}, verlangt {verlangt:.2f}.": "η = {eta:.2f}, richiesto {verlangt:.2f}.",
    "Bezogene Druckzonenhöhe bei N_Ed = 0, {zug}":
        "[Druckzonenhöhe:Sg] relativa con N_Ed = 0, {zug}",
    "Bezogene Druckzonenhöhe, {zug}": "[Druckzonenhöhe:Sg] relativa, {zug}",
    "{zug} ohne x-Bewehrung → kein d, kein x/d dieser Seite.":
        "{zug} senza [Bewehrung:sg] in x → nessun d, nessun x/d su questo lato.",
    "{zug} ohne x-Bewehrung → kein d, kein Widerstand dieser Seite.":
        "{zug} senza [Bewehrung:sg] in x → nessun d, [Widerstand:nessun] su questo lato.",
    "{zug}, M_Ed = 0: ε_v = 0, k_d = 1": "{zug}, M_Ed = 0: ε_v = 0, k_d = 1",
    "{zug}, M_Ed = M_Rd: Dehnung beim Fliessbeginn":
        "{zug}, M_Ed = M_Rd: [Dehnung:sg] all’inizio dello snervamento",
    "{zug}, M_Ed = M_Rd": "{zug}, M_Ed = M_Rd",
    "Vergrösserungsfaktor der Durchbiegung, {zug}":
        "Fattore di amplificazione [Durchbiegung:del], {zug}",
    "Bewehrungsgehalt der Gegenseite, {zug}":
        "Percentuale di [Bewehrung:sg] del lato opposto, {zug}",
    "Vergrösserungsfaktor, {zug}": "Fattore di amplificazione, {zug}",
    "Schwerpunkt der gezogenen Bewehrung, {zug}": "[Schwerpunkt:Sg] [Zugbewehrung:del], {zug}",
    "Bewehrungsgehalt unten": "Percentuale di [Bewehrung:sg] in basso",
    "Bewehrungsgehalt oben": "Percentuale di [Bewehrung:sg] in alto",
    "{zug} ohne x-Bewehrung → kein Vergrösserungsfaktor, kein Nachweis.":
        "{zug} senza [Bewehrung:sg] x → nessun fattore di amplificazione, nessuna [Nachweis:sg].",
    "Wirksame Durchbiegung, {zug}": "[Durchbiegung:Sg] efficace, {zug}",
    "Zugseite (unten) ohne Bewehrung → kein d, V_Rd = 0.":
        "Lato teso (in basso) senza [Bewehrung:sg] → nessun d, V_Rd = 0.",
    "Zugseite (oben) ohne Bewehrung → kein d, V_Rd = 0.":
        "Lato teso (in alto) senza [Bewehrung:sg] → nessun d, V_Rd = 0.",
    "bis zur weitesten Faser, ohne Kippen, mit k_h, {klasse}":
        "fino alla fibra più lontana, senza [Kippen:sg], con k_h, {klasse}",
    "bis zur weitesten Faser, ohne Kippen, {klasse}":
        "fino alla fibra più lontana, senza [Kippen:sg], {klasse}",
    "Widerstand um {a} nach (25)": "[Widerstand:Sg] attorno a {a} secondo (25)",
    "Widerstand um {a} nach (25), S420 oder S460: 0.8":
        "[Widerstand:Sg] attorno a {a} secondo (25), S420 o S460: 0.8",
    "Zug allein": "Trazione sola",
    "λ_rel,m zwischen 0.75 und 1.4": "λ_rel,m tra 0.75 e 1.4",
    "Rechnerische Überdeckung": "[Betonüberdeckung:Sg] di [Berechnung:sg]",
    "Verankerungslänge eines geraden Stabs": "[Verankerungslänge:Sg] di una barra diritta",
    "Fundament im Boden": "[Fundament:Sg] [Boden:nel]",
    "Gegen den Boden": "Contro [Boden:il]",
    "Immer": "Sempre",
    "Nach der Umgebung": "Secondo l’ambiente",
    (
        "mehr als das Grösstkorn und der Durchmesser der Stäbe; von allem gilt die grösste "
        "({stelle})"):
        "più [Grösstkorn:del] e [Stabdurchmesser:del]; vale il maggiore di tutti ({stelle})",
    "meist XC2: nass, selten trocken ({stelle})":
        "di solito XC2: bagnato, raramente asciutto ({stelle})",
    "{klassen}: {c} mm": "{klassen}: {c} mm",
    "{tabelle} ({stelle})": "{tabelle} ({stelle})",
    (
        "direkt auf den Boden betoniert mindestens {boden} mm, auf vorbereiteten Untergrund "
        "{untergrund} mm, auf eine ebene Sauberkeitsschicht wie nach der Umgebung ({stelle})"):
        (
            "gettato direttamente contro [Boden:il] almeno {boden} mm, su un sottofondo preparato "
            "{untergrund} mm, su un magrone ben spianato come secondo l’ambiente ({stelle})"),
    (
        "Die rissaktive Dicke t ist die kleinste Abmessung des Betons: bei einem vollen "
        "Querschnitt die kleinere Seite des umschreibenden Rechtecks, bei einem mit Stegen und "
        "Platten die dünnste Wand."):
        (
            "Lo spessore t attivo ai fini della fessurazione è la dimensione minima [Beton:del]: "
            "per una [Querschnitt:sg] piena il lato minore del rettangolo circoscritto, per una "
            "con [Steg:pl] e [Platte:pl] [Wand:il] più sottile."),
    "Rissaktive Dicke unter Biegung: höchstens die dünnste Wand im gezogenen Teil":
        (
            "Spessore attivo per la fessurazione a [Biegung:sg]: al massimo [Wand:il] più sottile "
            "della parte tesa"),
    "Rissaktive Dicke: die dünnste Wand":
        "Spessore attivo per la fessurazione: [Wand:il] più sottile",
    "Rissaktive Dicke: die dünnste Wand, höchstens 500 mm":
        "Spessore attivo per la fessurazione: [Wand:il] più sottile, al massimo 500 mm",
    "Dicke der dünnsten Wand": "Spessore [Wand:del] più sottile",
    "Längszugkraft aus der Querkraft, je zur Hälfte an beiden Gurten":
        "[Zugkraft:Sg] longitudinale dovuta alla [Querkraft:sg], per metà a ciascun corrente",
    (
        "Ein zu schwach bewehrter Querschnitt reisst und versagt im selben Augenblick. "
        "Nachgewiesen wird deshalb, dass der bewehrte Querschnitt mehr trägt als der unbewehrte im"
        " Augenblick des Risses: M_Rd(N_Ed = 0) ≥ M_Riss."):
        (
            "[Querschnitt:Un] armata troppo debolmente cede già alla fessurazione. Si dimostra "
            "quindi che [Querschnitt:il] armata porti più di quella non armata nell’istante della "
            "fessurazione: M_Rd(N_Ed = 0) ≥ M_Riss."),
    "m_Rd(N_Ed) = {m_Rd:.1f} kNm ≤ m_Dd = {m_Dd:.1f} kNm → V_Rd nicht bestimmbar.":
        "m_Rd(N_Ed) = {m_Rd:.1f} kNm ≤ m_Dd = {m_Dd:.1f} kNm → V_Rd non determinabile.",
    (
        "|m_Ed| = {groesse_aus_si_abs_m_ed} kNm > m_Rd(N_Ed) = {m_rd_formatiert} kNm → Bewehrung "
        "fliesst, ε_v fest."):
        (
            "|m_Ed| = {groesse_aus_si_abs_m_ed} kNm > m_Rd(N_Ed) = {m_rd_formatiert} kNm → "
            "[Bewehrung:il] si snerva, ε_v fisso."),
    (
        "Was der Querschnitt aufnimmt, ohne Bezug auf einen Lastfall: das Bewehrungsmass, die "
        "Widerstände bei N = 0 und bei reiner Normalkraft, die bezogene Druckzonenhöhe und, mit "
        "Schubwänden, der Widerstand gegen Querkraft und Torsion je allein. Gerechnet wird mit der"
        " Rechenart der Tragsicherheit und mit Bemessungswerten."):
        (
            "Ciò che [Querschnitt:il] riprende, senza riferimento a [Lastfall:un]: la quantità di "
            "[Bewehrung:sg], [Widerstand:i] con N = 0 e con solo [Normalkraft:sg], "
            "[Druckzonenhöhe:il] relativa e, con [Schubwand:pl], [Widerstand:il] [Querkraft:al] e "
            "[Torsion:al], ciascuna da sola. Calcolato con la modalità di [Berechnung:sg] scelta "
            "per [Tragsicherheit:il] e con [Bemessungswert:i]."),
    "N_Ed = 0, Dehnungsfächer mit der Rechenart der Tragsicherheit und mit Bemessungswerten":
        (
            "N_Ed = 0, ventaglio di [Dehnung:pl] nella modalità di [Berechnung:sg] scelta per "
            "[Tragsicherheit:il], con [Bemessungswert:i]"),
    "Rechenwahl – Bemessungswerte": "Opzioni di [Berechnung:sg] – [Bemessungswert:pl]",
    "Resistenzlinie mit Bemessungswerten {richtung.beschriftung} – {querschnitt.name}":
        (
            "Curva di interazione con [Bemessungswert:i] {richtung.beschriftung} – "
            "{querschnitt.name}"),
    "gleichmässige Dehnung, mit Bemessungswerten": "[Dehnung:sg] uniforme, con [Bemessungswert:i]",
    (
        "Biegung und Normalkraft rechnen nicht mit Bemessungswerten. Sprödes Versagen und die "
        "Querkraft ohne Bügel brauchen aber M_Rd – es kommt aus dieser Linie."):
        (
            "[Biegung:Sg] e [Normalkraft:sg] non sono calcolati con [Bemessungswert:i]. [Bruch:Il]"
            " fragile e [Querkraft:il] senza [Bügel:pl] richiedono però M_Rd – proviene da questa "
            "curva."),
    (
        "Die Eckpunkte stehen schon oben, in der Handrechnung der Resistenzlinie mit "
        "Bemessungswerten."):
        (
            "I vertici figurano più sopra, [Handrechnung:nel] della curva di interazione con "
            "[Bemessungswert:i]."),
    (
        "Bruchzustand bei {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung} – die "
        "Dehnungsebene"):
        (
            "Stato di [Bruch:sg] con {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung} –"
            " la distribuzione piana [Dehnung:dei]"),
    "Widerstand bei festgehaltenem {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung}":
        "[Widerstand:Sg] con {lauf.name}_{index} fissato = {_k_fest} {lauf.einheit.beschriftung}",
    (
        "Widerstand bei {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung} – ein Eckpunkt"
        " liegt genau dort"):
        (
            "[Widerstand:Sg] con {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung} – un "
            "vertice si trova esattamente lì"),
    "{rd_name}_{index} = {rd} bei {ed_name}_{ed_index} = {ed}.":
        "{rd_name}_{index} = {rd} con {ed_name}_{ed_index} = {ed}.",
    "Längszugkraft aus der Querkraft – {f.name}":
        "[Zugkraft:Sg] longitudinale dovuta alla [Querkraft:sg] – {f.name}",
    "Normalkraft mit der Längszugkraft aus der Querkraft":
        "[Normalkraft:Sg] con la [Zugkraft:sg] longitudinale dovuta alla [Querkraft:sg]",
    "Über die Breite ein Zug in der Achse – er zählt bei Biegung und Normalkraft mit":
        (
            "Sulla larghezza, una trazione [Achse:nel] – è compresa in [Biegung:sg] e "
            "[Normalkraft:sg]"),
    (
        "Die Platte steht unter Zug. Er vergrössert die Durchbiegung, und der Faktor ω_w kennt ihn"
        " nicht (SIA 262:2025, 4.4.3.2.5)."):
        (
            "[Platte:Il] è tesa. La trazione aumenta [Durchbiegung:il], e il fattore ω_w non ne "
            "tiene conto (SIA 262:2025, 4.4.3.2.5)."),
    (
        "Ungerissen vergrössert nur das Kriechen die Durchbiegung: ω_I = 1 + φ. Für die weitgehend"
        " gerissene Platte gilt ω_II. Wie stark sie reisst, weiss man nicht genau; die wahre "
        "Durchbiegung liegt zwischen beiden, und gerechnet wird mit dem grösseren Faktor."):
        (
            "Allo stato non fessurato solo [Kriechen:il] aumenta [Durchbiegung:il]: ω_I = 1 + φ. "
            "Per [Platte:il] in gran parte fessurata vale ω_II. Quanto si fessuri non è noto con "
            "esattezza; [Durchbiegung:il] reale sta fra i due, e si calcola con il fattore "
            "maggiore."),
    "Vergrösserungsfaktor, gerissen – allgemein":
        "Fattore di amplificazione, stato fessurato – generale",
    "Vergrösserungsfaktor, ungerissen": "Fattore di amplificazione, stato non fessurato",
    "Vergrösserungsfaktor, gerissen": "Fattore di amplificazione, stato fessurato",
    "Vergrösserungsfaktor, gerissen, {zug}": "Fattore di amplificazione, stato fessurato, {zug}",
    (
        "Die Durchbiegung w ist mit der Steifigkeit E_cm ermittelt: elastisch, am ungerissenen "
        "Querschnitt. Der Faktor ω_w der gezogenen Seite rechnet Risse und Kriechen unter "
        "Dauerlast dazu; die so vergrösserte Durchbiegung hält der Nachweis gegen L/350."):
        (
            "[Durchbiegung:Il] w è determinata con [Steifigkeit:il] E_cm: in modo elastico, "
            "[Querschnitt:sul] non fessurata. Il fattore ω_w del lato teso vi aggiunge la "
            "fessurazione e [Kriechen:il] sotto [Last:un] di lunga durata; [Nachweis:il] confronta"
            " [Durchbiegung:il] così aumentata con L/350."),
    (
        "ΔN und ΔM rechnet «Querkraft und Torsion» für diesen Lastfall; hergeleitet steht dort nur"
        " der massgebende."):
        (
            "ΔN e ΔM sono calcolati per questo [Lastfall:sg] sotto «[Querkraft:Sg] e "
            "[Torsion:sg]»; lì è riportato per esteso solo quello determinante."),
}
