# Die Sätze aus opencivil/nachweis/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    " Geneigte Spannglieder: V_p = {befund_glieder_fall_name:.1f} kN.":
        " [Spannglied:Pl] inclinati: V_p = {befund_glieder_fall_name:.1f} kN.",
    "(25), Querkraft und Torsion zusammen.": "(25), [Querkraft:sg] e [Torsion:sg] combinate.",
    "(26) über die ganze Breite b": "(26) su tutta la larghezza b",
    ", volle Verdübelung": ", [Verdübelung:sg] completa",
    "; im Rechteckrohr beide Stege": "; [Rohr:nel] rettangolare entrambe le [Steg:pl]",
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
    "Bezogene Druckzonenhöhe bei N_Ed = 0, Zug {seite}":
        "[Druckzonenhöhe:Sg] relativa con N_Ed = 0, trazione {seite}",
    "Bezogene Druckzonenhöhe bei N_Ed = 0, {seite.beschriftung}":
        "[Druckzonenhöhe:Sg] relativa con N_Ed = 0, {seite.beschriftung}",
    "Bezogene Druckzonenhöhe – {l.nummer}. Lage":
        "[Druckzonenhöhe:Sg] relativa – strato {l.nummer}",
    "Bezogene Druckzonenhöhe, Zug {seite}": "[Druckzonenhöhe:Sg] relativa, trazione {seite}",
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
    "Klasse {x.klasse}, massgebend {massgebend}{bei}.":
        "[Sorte:Sg] {x.klasse}, determinante {massgebend}{bei}.",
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
        "[Moment:Sg] resistente con N_Ed = 0, trazione sopra",
    "Momentenwiderstand bei N_Ed = 0, Zug unten":
        "[Moment:Sg] resistente con N_Ed = 0, trazione sotto",
    "Momentenwiderstand bei N_Ed = 0, Zug {seite}":
        "[Moment:Sg] resistente con N_Ed = 0, trazione {seite}",
    "Momentenwiderstand bei N_Ed = 0, {seite.beschriftung}":
        "[Moment:Sg] resistente con N_Ed = 0, {seite.beschriftung}",
    "Momentenwiderstand bei N_Ed = {n_ed:.1f} kN":
        "[Moment:Sg] resistente con N_Ed = {n_ed:.1f} kN",
    "Momentenwiderstand, Zug oben": "[Moment:Sg] resistente, trazione sopra",
    "Momentenwiderstand, Zug unten": "[Moment:Sg] resistente, trazione sotto",
    "N_Ed = 0 – wie im Nachweis der Duktilität":
        "N_Ed = 0 – come [Nachweis:nel] di [Duktilität:sg]",
    "N_Ed = 0, Dehnungsfächer mit der Rechenwahl der Tragsicherheit":
        (
            "N_Ed = 0, ventaglio di [Dehnung:pl] con le opzioni di [Berechnung:sg] "
            "[Tragsicherheit:del]"),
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
    "Querkraftwiderstand ohne Bügel {titel}, das Kleinere beider Seiten":
        "[Querkraftwiderstand:Sg] senza [Bügel:pl] {titel}, la minore dei due lati",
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
    "Tabelle ": "Tabella ",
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
    "Vergrösserungsfaktor der Durchbiegung, Zug {seite}":
        "Fattore di amplificazione [Durchbiegung:del], trazione {seite}",
    "Vergrösserungsfaktor, Zug {seite}": "Fattore di amplificazione, trazione {seite}",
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
    "Widerstand um {a} nach (25){hoch}": "[Widerstand:Sg] attorno a {a} secondo (25){hoch}",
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
    "\\text{{Grenzen}}\\ 1 / 2": "\\text{{Limiti}}\\ 1 / 2",
    "\\text{{Grenzen}}\\ 1 / 2 / 3": "\\text{{Limiti}}\\ 1 / 2 / 3",
    "am Schnitt mit dem grössten S/b, {klasse}": "[Schnitt:nel] con S/b massimo, {klasse}",
    "am gezeichneten Querschnitt": "[Querschnitt:sul] disegnata",
    "am gezeichneten Querschnitt, {klasse}": "[Querschnitt:sul] disegnata, {klasse}",
    "am wirksamen Querschnitt": "[Querschnitt:sul] efficace",
    "bis zur weitesten Faser, ohne Kippen{mit}, {klasse}":
        "fino alla fibra più lontana, senza [Kippen:sg]{mit}, {klasse}",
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
    "gleichmässige Dehnung – wie der M-N-Nachweis bei reiner Normalkraft":
        "[Dehnung:sg] uniforme – come [Nachweis:il] M-N con [Normalkraft:sg] puro",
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
    "nach Vorgabe, nicht nachgeschlagen": "per impostazione, non verificato [Norm:nel]",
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
    "Bewehrungsgehalt der Gegenseite, Zug {seite}":
        "Percentuale di [Bewehrung:sg] del lato opposto, trazione {seite}",
    "Bewehrungsgehalt {seite}": "Percentuale di [Bewehrung:sg] {seite}",
    "Bewehrungsmass je Kubikmeter Beton, ohne Bügel":
        "Quantità di [Bewehrung:sg] per metro cubo di [Beton:sg], senza [Bügel:pl]",
    "Biegung im Holz": "[Biegung:Sg] [Holz:nel]",
    "Biegung, ohne Normalkraft": "[Biegung:Sg], senza [Normalkraft:sg]",
    (
        "Die Durchbiegung w ist mit der Steifigkeit E_cm ermittelt: elastisch, am ungerissenen "
        "Querschnitt. Der Faktor ω_w der gezogenen Seite führt sie auf die gerissene Platte unter "
        "Dauerlast; die so vergrösserte Durchbiegung hält der Nachweis gegen L/350."):
        (
            "[Durchbiegung:Il] w è determinata con [Steifigkeit:il] E_cm: in modo elastico, "
            "[Querschnitt:sul] non fessurata. Il fattore ω_w del lato teso la riporta [Platte:al] "
            "fessurata sotto [Last:un] di lunga durata; [Nachweis:il] confronta [Durchbiegung:il] "
            "così aumentata con L/350."),
    (
        "Die Eckpunkte stammen aus der Handrechnung der Tragsicherheit – sie rechnet ebenso, von "
        "Hand mit Bemessungswerten."):
        (
            "I vertici provengono [Handrechnung:dal] per [Tragsicherheit:il] – esso calcola allo "
            "stesso modo, a mano con [Bemessungswert:i]."),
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
    "Schwerpunkt der gezogenen Bewehrung, Zug {seite}":
        "[Schwerpunkt:Sg] [Zugbewehrung:del], trazione {seite}",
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
    "Vergrösserungsfaktor der Durchbiegung – allgemein":
        "Fattore di amplificazione [Durchbiegung:del] – generale",
    (
        "Was der Querschnitt aufnimmt, ohne Bezug auf einen Lastfall: das Bewehrungsmass, die "
        "Widerstände bei N = 0 und bei reiner Normalkraft, die bezogene Druckzonenhöhe und, mit "
        "Schubwänden, der Widerstand gegen Querkraft und Torsion je allein. Gerechnet wird mit der"
        " Rechenwahl der Tragsicherheit."):
        (
            "Ciò che [Querschnitt:il] riprende, senza riferimento a [Lastfall:un]: la quantità di "
            "[Bewehrung:sg], [Widerstand:i] con N = 0 e con solo [Normalkraft:sg], "
            "[Druckzonenhöhe:il] relativa e, con [Schubwand:pl], [Widerstand:il] [Querkraft:al] e "
            "[Torsion:al], ciascuna da sola. Calcolato con le opzioni di [Berechnung:sg] per "
            "[Tragsicherheit:il]."),
    (
        "Was die Platte in x aufnimmt, ohne Bezug auf eine Einwirkung: die Eckwerte der "
        "Handrechnung mit Bemessungswerten und der Querkraftwiderstand ohne Normalkraft. Wo eine "
        "Seite massgebend ist, gilt das Kleinere beider Seiten."):
        (
            "Ciò che [Platte:il] riprende in x, senza riferimento a [Einwirkung:un]: i valori ai "
            "vertici [Handrechnung:del] con [Bemessungswert:i] e [Querkraftwiderstand:il] senza "
            "[Normalkraft:sg]. Dove un lato è determinante, vale il minore dei due lati."),
    "Widerstand bei festgehaltenem {lauf.name}_Ed": "[Widerstand:Sg] con {lauf.name}_Ed fissato",
    "Widerstand bei festgehaltenem {lauf.name}_Ed = {_k_fest} {lauf.einheit.beschriftung}":
        "[Widerstand:Sg] con {lauf.name}_Ed fissato = {_k_fest} {lauf.einheit.beschriftung}",
    "Wirksame Durchbiegung, Zug {fall.zugseite}":
        "[Durchbiegung:Sg] efficace, trazione {fall.zugseite}",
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
}
