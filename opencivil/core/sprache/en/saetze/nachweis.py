# Die Sätze aus opencivil/nachweis/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    " Geneigte Spannglieder: V_p = {befund_glieder_fall_name:.1f} kN.":
        " Inclined [Spannglied:pl]: V_p = {befund_glieder_fall_name:.1f} kN.",
    "(25), Querkraft und Torsion zusammen.": "(25), [Querkraft:sg] and [Torsion:sg] combined.",
    "(26) über die ganze Breite b": "(26) over the full width b",
    "Abminderung {wo}": "Reduction {wo}",
    "Abstand der Momentennullpunkte": "Distance between points of zero [Moment:sg]",
    "Ausnutzung, zweiachsig": "Utilisation, biaxial",
    "Baustahl und Betonstahl – der Beton trägt keinen Zug":
        "[Baustahl:Sg] and [Betonstahl:sg] – the [Beton:sg] carries no tension",
    "Bedeutung": "Meaning",
    "Bei N_Ed = {n:.1f} kN, in der Richtung des Moments.":
        "At N_Ed = {n:.1f} kN, in the direction of the [Moment:sg].",
    "Beiwert der Holzfeuchte": "Coefficient for the moisture content of [Holz:sg]",
    "Beiwert der Interaktion um {a}, höchstens 1": "Interaction coefficient about {a}, at most 1",
    "Beiwert {wo}": "Coefficient {wo}",
    "Beton mit f_ck = {f_ck:g} N/mm² über C50/60":
        "[Beton:Sg] with f_ck = {f_ck:g} N/mm² above C50/60",
    "Beton und Betonstahl – das Blech zählt gedrückt nicht":
        "[Beton:Sg] and [Betonstahl:sg] – the [Blech:sg] does not count in compression",
    "Betonstahl {stahl.name}": "[Betonstahl:Sg] {stahl.name}",
    "Bewehrungsmass": "[Bewehrung:Sg] quantity",
    "Bewehrungsmass je Kubikmeter Beton": "[Bewehrung:Sg] quantity per cubic metre of [Beton:sg]",
    "Bezogene Druckzonenhöhe": "Relative [Druckzonenhöhe:sg]",
    "Bezogene Druckzonenhöhe bei N_Ed = 0, {seite.beschriftung}":
        "Relative [Druckzonenhöhe:sg] at N_Ed = 0, {seite.beschriftung}",
    "Bezogene Druckzonenhöhe – {l.nummer}. Lage": "Relative [Druckzonenhöhe:sg] – layer {l.nummer}",
    "Bezogene Druckzonenhöhe, {seite.beschriftung}":
        "Relative [Druckzonenhöhe:sg], {seite.beschriftung}",
    "Bezogene Schlankheit um {a}, höchstens {vs.LAMBDA_BIS:g}":
        "Relative [Schlankheit:sg] about {a}, at most {vs.LAMBDA_BIS:g}",
    "Biegesteifigkeit": "[Biegesteifigkeit:Sg]",
    "Biegesteifigkeit um {a}, für die Schlankheit":
        "[Biegesteifigkeit:Sg] about {a}, for the [Schlankheit:sg]",
    "Biegewiderstand um {a}": "[Biegewiderstand:Sg] about {a}",
    "Biegewiderstand um {a}, mit dem Höhenbeiwert":
        "[Biegewiderstand:Sg] about {a}, with the depth factor",
    "Biegung": "[Biegung:Sg]",
    "Biegung und Normalkraft": "[Biegung:Sg] and [Normalkraft:sg]",
    "Biegung und Normalkraft – {analyse.name}":
        "[Biegung:Sg] and [Normalkraft:sg] – {analyse.name}",
    "Blech": "[Blech:Sg]",
    "Blech und Betonstahl – der Beton trägt keinen Zug":
        "[Blech:Sg] and [Betonstahl:sg] – the [Beton:sg] carries no tension",
    "Bügel: ρ_w = {rho} < ρ_w,min = {rho_min} ({referenz}).":
        "[Bügel:Pl]: ρ_w = {rho} < ρ_w,min = {rho_min} ({referenz}).",
    "Bügel: ρ_w = {rho} ≥ ρ_w,min = {rho_min}.": "[Bügel:Pl]: ρ_w = {rho} ≥ ρ_w,min = {rho_min}.",
    "Bügelgehalt": "[Bügel:Sg] ratio",
    "Das Rohr kippt mit dem α_D der Walzprofile – nach Vorgabe, nicht nachgeschlagen.":
        (
            "The [Rohr:sg] uses the α_D of rolled [Profil:pl] for [Kippen:sg] – by default, not "
            "looked up."),
    (
        "Das Rundrohr gilt als warmgefertigt, Kurve a – nach Vorgabe, nicht nachgeschlagen. Für "
        "ein kaltgefertigtes Kurve c wählen."):
        (
            "The circular [Rohr:sg] is taken as hot-finished, curve a – by default, not looked up."
            " For a cold-formed one, choose curve c."),
    (
        "Den Nettoquerschnitt nach (39) prüft das Werkzeug nicht: gerechnet wird der gezeichnete "
        "Querschnitt nach (38) – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The tool does not check the net [Querschnitt:sg] according to (39): the drawn "
            "[Querschnitt:sg] according to (38) is used – by default, not looked up."),
    (
        "Der wirksame Querschnitt entsteht in einem Schritt aus den Spannungen des "
        "Bruttoquerschnitts; je Blech fällt ein Streifen der gedrückten Zone weg, beim einseitig "
        "gehaltenen am freien Ende – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The effective [Querschnitt:sg] is obtained in one step from the [Spannung:pl] of the "
            "gross [Querschnitt:sg]; in each [Blech:sg] a strip of the [Druckzone:sg] is removed, "
            "at the free end for one supported on one side only – by default, not looked up."),
    "Deviationsmoment": "Product of inertia",
    (
        "Die Biegespannung je Achse an der weitesten Faser, y und z als Hauptachsen – beim "
        "Rechteck M/W, bei einem anderen Querschnitt auf der sicheren Seite (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "The [Biegung:sg] [Spannung:sg] per [Achse:sg] at the extreme fibre, with y and z as "
            "principal [Achse:pl] – M/W for a rectangle, on the safe side for any other "
            "[Querschnitt:sg] (by default, not looked up)."),
    (
        "Die Klasse an der plastischen Nulllinie des Lastfalls – nach Vorgabe, nicht "
        "nachgeschlagen: die Norm sagt nicht, bei welcher Laststufe α gilt."):
        (
            "The class at the plastic [Nulllinie:sg] of the [Lastfall:sg] – by default, not looked"
            " up: the [Norm:sg] does not say at which [Last:sg] level α applies."),
    (
        "Die Klasse je Lastfall aus diesen beiden Zuständen – nach Vorgabe, nicht nachgeschlagen: "
        "die Norm sagt nicht, bei welcher Laststufe α und ψ gelten."):
        (
            "The class per [Lastfall:sg] from these two states – by default, not looked up: the "
            "[Norm:sg] does not say at which [Last:sg] level α and ψ apply."),
    (
        "Die Kriechzahl φ ist eine Annahme, Vorgabe {KRIECHZAHL:g}: sie hängt von Feuchte, "
        "Abmessungen, Betonfestigkeit und dem Alter bei Belastung ab (SIA 262:2025, 3.1.2.5.1; "
        "3.1.2.6.2, (13)) – prüfen, ob sie zum Bauteil passt. Das Schwinden rechnet das Werkzeug "
        "nicht."):
        (
            "The [Kriechzahl:sg] φ is an [Annahme:sg], default {KRIECHZAHL:g}: it depends on "
            "humidity, dimensions, [Beton:sg] strength and the age at loading (SIA 262:2025, "
            "3.1.2.5.1; 3.1.2.6.2, (13)) – check that it suits the [Bauteil:sg]. The tool does not"
            " calculate [Schwinden:sg]."),
    (
        "Die Lamellen liegen parallel zu y: k_h gilt für die Biegung um y, mit der Höhe in z – "
        "nach Vorgabe, nicht nachgeschlagen. k_sys nimmt das Werkzeug nicht."):
        (
            "The laminations are parallel to y: k_h applies to [Biegung:sg] about y, with the "
            "depth in z – by default, not looked up. The tool does not apply k_sys."),
    (
        "Die Stablänge in Figur 3 ist die Knicklänge; χ_D mindert in (62) und (63) den Widerstand "
        "um die starke Achse – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The [Stab:sg] length in Figure 3 is the [Knicklänge:sg]; in (62) and (63), χ_D "
            "reduces the [Widerstand:sg] about the strong [Achse:sg] – by default, not looked up."),
    (
        "Die relative Schlankheit beim Knicken und beim Kippen mit f_c,0,k, f_m,k und E_0,05 aus "
        "Anhang B, ohne η_w; beim Brettschichtholz mindert k_h auch in (37) und (38) – nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "The relative [Schlankheit:sg] for [Knicken:sg] and [Kippen:sg] with f_c,0,k, f_m,k "
            "and E_0,05 from Annex B, without η_w; for glued laminated [Holz:sg], k_h also reduces"
            " in (37) and (38) – by default, not looked up."),
    (
        "Dieselbe Minderung für jedes Profil und jede Richtung, auch für die Normalkraft, und in "
        "den Klassen 3 und 4 statt der Vergleichsspannung – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The same reduction for every [Profil:sg] and every direction, also for the "
            "[Normalkraft:sg], and in classes 3 and 4 instead of the equivalent [Spannung:sg] – by"
            " default, not looked up."),
    "Druckdiagonale": "[Druckdiagonale:Sg]",
    "Druckwiderstand": "Compressive [Widerstand:sg]",
    "Druckwiderstand bei M_Ed = 0": "Compressive [Widerstand:sg] at M_Ed = 0",
    "Druckwiderstand bei gleichmässiger Dehnung":
        "Compressive [Widerstand:sg] at uniform [Dehnung:sg]",
    "Druckwiderstand der Blechverbunddecke, ohne Knicken":
        "Compressive [Widerstand:sg] of the [Blechverbunddecke:sg], without [Knicken:sg]",
    "Druckwiderstand des Querschnitts": "Compressive [Widerstand:sg] of the [Querschnitt:sg]",
    "Druckwiderstand des Querschnitts, ohne Knicken":
        "Compressive [Widerstand:sg] of the [Querschnitt:sg], without [Knicken:sg]",
    "Druckwiderstand des Verbundquerschnitts, ohne Knicken":
        "Compressive [Widerstand:sg] of the composite [Querschnitt:sg], without [Knicken:sg]",
    "Druckwiderstand, ohne Knicken": "Compressive [Widerstand:sg], without [Knicken:sg]",
    "Druckzonenhöhe": "[Druckzonenhöhe:Sg]",
    "Duktilität": "[Duktilität:Sg]",
    "Duktilität – {analyse.name}": "[Duktilität:Sg] – {analyse.name}",
    "Duktilität – {nummer}. Lage": "[Duktilität:Sg] – layer {nummer}",
    "Dübel": "[Dübel:Pl]",
    "Dübelwiderstand": "[Dübel:Sg] [Widerstand:sg]",
    "Ebene": "Plane",
    (
        "Ein Profil rechnet ganz mit der Fliessgrenze seines dicksten Blechs, Vollstahl und eine "
        "frei gezeichnete Fläche mit der ihrer kleinsten Breite – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "A [Profil:sg] uses throughout the [Fliessgrenze:sg] of its thickest [Blech:sg]; solid"
            " steel and a freely drawn area use that of their smallest width – by default, not "
            "looked up."),
    "Einlage {einlage_formatiert} mm {if_d_v_d_else} d/6 = {groesse_aus_si_d_mm} mm.":
        "Embedded item {einlage_formatiert} mm {if_d_v_d_else} d/6 = {groesse_aus_si_d_mm} mm.",
    "Element": "Element",
    "Elemente": "Elements",
    "Erfüllungsgrad Biegung und Normalkraft":
        "[Erfüllungsgrad:Sg], [Biegung:sg] and [Normalkraft:sg]",
    "Erfüllungsgrad Bügelgehalt": "[Erfüllungsgrad:Sg], [Bügel:sg] ratio",
    "Erfüllungsgrad Duktilität": "[Erfüllungsgrad:Sg], [Duktilität:sg]",
    "Erfüllungsgrad Knicken": "[Erfüllungsgrad:Sg], [Knicken:sg]",
    "Erfüllungsgrad Längsschub": "[Erfüllungsgrad:Sg], [Längsschub:sg]",
    "Erfüllungsgrad Querkraft": "[Erfüllungsgrad:Sg], [Querkraft:sg]",
    "Erfüllungsgrad Querkraft und Torsion": "[Erfüllungsgrad:Sg], [Querkraft:sg] and [Torsion:sg]",
    "Erfüllungsgrad Querkraft {richtung.beschriftung}":
        "[Erfüllungsgrad:Sg], [Querkraft:sg] {richtung.beschriftung}",
    "Erfüllungsgrad Teilung – {l.nummer}. Lage":
        "[Erfüllungsgrad:Sg], [Teilung:sg] – layer {l.nummer}",
    "Erfüllungsgrad Verdübelung": "[Erfüllungsgrad:Sg], [Verdübelung:sg]",
    "Erfüllungsgrad Verformung": "[Erfüllungsgrad:Sg], [Verformung:sg]",
    "Erfüllungsgrad lichter Abstand – {l.nummer}. Lage":
        "[Erfüllungsgrad:Sg], clear spacing – layer {l.nummer}",
    "Erfüllungsgrad sprödes Versagen": "[Erfüllungsgrad:Sg], brittle [Bruch:sg]",
    "Erfüllungsgrad {benennung} – {n}. Lage": "[Erfüllungsgrad:Sg], {benennung} – layer {n}",
    "Erfüllungsgrad {benennung} – {n}. Lage {r}":
        "[Erfüllungsgrad:Sg], {benennung} – layer {n} {r}",
    "Erfüllungsgrad {f.art} {richtung.beschriftung} – {f.fall} (keine Bewehrung)":
        "[Erfüllungsgrad:Sg], {f.art} {richtung.beschriftung} – {f.fall} (no [Bewehrung:sg])",
    "Erfüllungsgrad {grenze.thema}{ort.beschriftung}":
        "[Erfüllungsgrad:Sg], {grenze.thema}{ort.beschriftung}",
    "Erfüllungsgrad {richtung.beschriftung}": "[Erfüllungsgrad:Sg] {richtung.beschriftung}",
    "Erfüllungsgrad {self.BENENNUNG}": "[Erfüllungsgrad:Sg], {self.BENENNUNG}",
    "Erfüllungsgrad {self.BENENNUNG} – ganzer Querschnitt":
        "[Erfüllungsgrad:Sg], {self.BENENNUNG} – whole [Querschnitt:sg]",
    "Erfüllungsgrad {self.langname}": "[Erfüllungsgrad:Sg], {self.langname}",
    "Erhöht": "Increased",
    "Feuchteklasse {self.feuchte.value} (Tabelle 3): {self.feuchte.erklaerung}":
        "[Feuchteklasse:Sg] {self.feuchte.value} (Table 3): {self.feuchte.erklaerung}",
    "Feuchteklasse {werte.feuchte.value}": "[Feuchteklasse:Sg] {werte.feuchte.value}",
    (
        "Frei gezeichnet aus Baustahl: {namen}. Wie diese Flächen gehalten sind, weiss das "
        "Werkzeug nicht: wo sie gedrückt sind, liegen sie über Klasse 2, und der "
        "Verbundquerschnitt rechnet dort nicht plastisch. Querkraft tragen nur Profile."):
        (
            "Freely drawn in [Baustahl:sg]: {namen}. The tool does not know how these areas are "
            "restrained: where they are in compression, they are above class 2, and the composite "
            "[Querschnitt:sg] is not calculated plastically there. Only [Profil:pl] carry "
            "[Querkraft:sg]."),
    (
        "Frei gezeichnet: {namen}. Wie diese Flächen gehalten sind, weiss das Werkzeug nicht: wo "
        "sie gedrückt sind, rechnet der Querschnitt höchstens elastisch, in Klasse 3, und ihr "
        "Beulen ist nicht geprüft. {schub_satz}"):
        (
            "Freely drawn: {namen}. The tool does not know how these areas are restrained: where "
            "they are in compression, the [Querschnitt:sg] is calculated at most elastically, in "
            "class 3, and their [Beulen:sg] is not checked. {schub_satz}"),
    "Für (29) fehlt diesem Lastfall noch L_e, der Abstand der Momentennullpunkte.":
        (
            "For (29), this [Lastfall:sg] still lacks L_e, the distance between points of zero "
            "[Moment:sg]."),
    "Für den Längsschub fehlt noch {ls.fehlt_in_worten} – {KACHEL}.":
        "For [Längsschub:sg], {ls.fehlt_in_worten} is still missing – {KACHEL}.",
    "Für die Schlankheit L/d_p fehlt noch die Spannweite L – {KACHEL}.":
        "For the [Schlankheit:sg] L/d_p, the [Spannweite:sg] L is still missing – {KACHEL}.",
    (
        "Gegen das lokale Beulen: {zeichen} = {wert:.1f}, höchstens {wie} = {grenze:.1f} mit ε = "
        "{s.eps:.3f} ({vs.REFERENZ_BEULEN})."):
        (
            "Against local [Beulen:sg]: {zeichen} = {wert:.1f}, at most {wie} = {grenze:.1f} with "
            "ε = {s.eps:.3f} ({vs.REFERENZ_BEULEN})."),
    "Geneigte Spannglieder": "Inclined [Spannglied:pl]",
    (
        "Gerissen: x = {erg_x:.1f} mm, z = {erg_hebelarm:.1f} mm, σ_s,adm = {erg_sigma_s_adm:.0f} "
        "N/mm² → M_s,adm = {erg_m_s_adm:.1f} kNm {if_v_erfuellt_else} M_Riss = "
        "{m_riss_groesse_si:.1f} kNm."):
        (
            "Cracked: x = {erg_x:.1f} mm, z = {erg_hebelarm:.1f} mm, σ_s,adm = "
            "{erg_sigma_s_adm:.0f} N/mm² → M_s,adm = {erg_m_s_adm:.1f} kNm {if_v_erfuellt_else} "
            "M_Riss = {m_riss_groesse_si:.1f} kNm."),
    (
        "Gezogenster Betonpunkt: y = {ecke.punkt[0]:g} mm, z = {ecke.punkt[1]:g} mm "
        "({ecke.stoff.name})."):
        (
            "Most tensioned [Beton:sg] point: y = {ecke.punkt[0]:g} mm, z = {ecke.punkt[1]:g} mm "
            "({ecke.stoff.name})."),
    "Glied": "[Spannglied:Sg]",
    "Grenze": "Limit",
    "Grenze der bezogenen Druckzonenhöhe": "Limit of the relative [Druckzonenhöhe:sg]",
    "Grenze in (25)": "Limit in (25)",
    "Grenzen nach": "Limits according to",
    "Grösse": "Quantity",
    "Grösste aufnehmbare Druckkraft": "Maximum [Druckkraft:sg] that can be resisted",
    "Grösste aufnehmbare Druckkraft ({richtung.beschriftung})":
        "Maximum [Druckkraft:sg] that can be resisted ({richtung.beschriftung})",
    "Grösste aufnehmbare Zugkraft": "Maximum [Zugkraft:sg] that can be resisted",
    "Grösste aufnehmbare Zugkraft ({richtung.beschriftung})":
        "Maximum [Zugkraft:sg] that can be resisted ({richtung.beschriftung})",
    "Grösster Achsabstand – {n}. Lage": "Maximum centre-to-centre spacing – layer {n}",
    "Grösster negativer Momentenwiderstand ({richtung.beschriftung})":
        "Largest negative [Moment:sg] [Widerstand:sg] ({richtung.beschriftung})",
    "Grösster positiver Momentenwiderstand ({richtung.beschriftung})":
        "Largest positive [Moment:sg] [Widerstand:sg] ({richtung.beschriftung})",
    "Handrechnung mit Bemessungswerten": "[Handrechnung:Sg] with [Bemessungswert:pl]",
    "Hoch": "High",
    "Höhenbeiwert des Brettschichtholzes": "Depth factor of glued laminated [Holz:sg]",
    (
        "In Klasse 4 zählt der ganze Druckgurt, obwohl Anhang B.5 nur die mitwirkenden Teile "
        "zulässt: ohne die übrigen wäre sein Trägheitsradius grösser – eine Vereinfachung auf der "
        "sicheren Seite."):
        (
            "In class 4 the whole compression [Flansch:sg] counts, although Annex B.5 only allows "
            "the effective parts: without the others its radius of gyration would be larger – a "
            "simplification on the safe side."),
    "Je Richtung gegen V_Rd der Profile.": "Per direction against V_Rd of the [Profil:pl].",
    "Keine Bewehrung in {self.richtung.beschriftung} → Widerstand 0, nicht erfüllt.":
        "No [Bewehrung:sg] in {self.richtung.beschriftung} → [Widerstand:sg] 0, not satisfied.",
    "Keine Zugbewehrung unter x = h/2 → Eckpunkt x = h/2 entfällt.":
        "No [Zugbewehrung:sg] below x = h/2 → vertex x = h/2 is dropped.",
    "Kennzahlen": "Key figures",
    "Kippen": "[Kippen:Sg]",
    "Kippen eines Holzträgers": "[Kippen:Sg] of a [Holz:sg] [Balken:sg]",
    "Kipplänge": "[Kipplänge:Sg]",
    "Klasse": "Class",
    "Klasse {x.klasse}, ohne Moment.": "Class {x.klasse}, without [Moment:sg].",
    "Klasse {x.klasse}, {if_vier_else}, bei N_Ed = {x_n:.1f} kN.":
        "Class {x.klasse}, {if_vier_else}, at N_Ed = {x_n:.1f} kN.",
    "Klasse {x.klasse}: schon N_Ed allein überschreitet den Widerstand.":
        "Class {x.klasse}: N_Ed alone already exceeds the [Widerstand:sg].",
    "Klasse {x.klasse}: schon N_Ed allein überschreitet {if_vier_else}.":
        "Class {x.klasse}: N_Ed alone already exceeds {if_vier_else}.",
    "Kleinster Verdübelungsgrad": "Minimum degree of [Verdübelung:sg]",
    "Kleinster lichter Abstand – {n}. Lage": "Minimum clear spacing – layer {n}",
    "Knicken": "[Knicken:Sg]",
    "Knicken und Kippen": "[Knicken:Sg] and [Kippen:sg]",
    "Knicken – {fall.name}": "[Knicken:Sg] – {fall.name}",
    "Knicken – {fall.name}, {fall.richtung.beschriftung}":
        "[Knicken:Sg] – {fall.name}, {fall.richtung.beschriftung}",
    "Knickwiderstand": "[Knicken:Sg] [Widerstand:sg]",
    "Konstruktive Regeln": "Detailing rules",
    "Kopfbolzendübel": "Headed studs",
    "Kriechzahl": "[Kriechzahl:Sg]",
    (
        "Kürzester Abstand (normiert) a = {abstand:.3f}; nächster Punkt N = {_in_stelle_geo}, M = "
        "{_in_stelle_geo_moment}."):
        (
            "Shortest distance (normalised) a = {abstand:.3f}; nearest point N = {_in_stelle_geo},"
            " M = {_in_stelle_geo_moment}."),
    (
        "L/d_p liegt über {bd.SCHLANKHEIT:g}: die Durchbiegung ist zu rechnen (5.4.4.2) – das "
        "Werkzeug rechnet sie für die Decke noch nicht."):
        (
            "L/d_p exceeds {bd.SCHLANKHEIT:g}: the [Durchbiegung:sg] must be calculated (5.4.4.2) "
            "– the tool does not yet calculate it for the [Decke:sg]."),
    "Lastfall «{fall.name}»": "[Lastfall:Sg] “{fall.name}”",
    "Lichter Abstand": "Clear spacing",
    "Lichter Abstand – {n}. Lage": "Clear spacing – layer {n}",
    "Länge der Stütze": "Length of the [Stütze:sg]",
    "Längsschub": "[Längsschub:Sg]",
    "Längsschubwiderstand": "[Längsschub:Sg] [Widerstand:sg]",
    "Längsschubwiderstand nach der m-k-Methode":
        "[Längsschub:Sg] [Widerstand:sg] using the m-k [Verfahren:sg]",
    "Längszugkraft": "Longitudinal [Zugkraft:sg]",
    "Längszugkraft aus Querkraft und Torsion – {f.name}":
        "Longitudinal [Zugkraft:sg] from [Querkraft:sg] and [Torsion:sg] – {f.name}",
    "M-N-Nachweis {richtung.beschriftung} – {querschnitt.name}":
        "M-N [Nachweis:sg] {richtung.beschriftung} – {querschnitt.name}",
    "M_Rd bei N = 0 gegen das Rissmoment.": "M_Rd at N = 0 against the [Rissmoment:sg].",
    "Massgebend {w.name}, α = {r.alpha}°.{glieder}": "Governing {w.name}, α = {r.alpha}°.{glieder}",
    (
        "Mit Querkraft in y und in z zählt τ_d = √(τ_y² + τ_z²), als lägen die beiden grössten "
        "Schubspannungen an derselben Stelle – nach Vorgabe, nicht nachgeschlagen."):
        (
            "With [Querkraft:sg] in y and in z, τ_d = √(τ_y² + τ_z²) is used, as if the two "
            "largest [Schubspannung:pl] occurred at the same point – by default, not looked up."),
    "Mit mehreren Baustählen λ̄_K = √(Σ f_y A/N_cr) – nach Vorgabe, nicht nachgeschlagen.":
        "With several [Baustahl:pl], λ̄_K = √(Σ f_y A/N_cr) – by default, not looked up.",
    (
        "Mit ω < 1 gilt (50) im Stab; den Querschnitt am Stabende mit dem grössten Moment weist "
        "die Tragsicherheit nach – dafür einen Lastfall mit N_Ed und diesem Moment anlegen."):
        (
            "With ω < 1, (50) applies within the [Stab:sg]; the [Querschnitt:sg] at the [Stab:sg] "
            "end with the largest [Moment:sg] is covered by the [Tragsicherheit:sg] [Nachweis:sg] "
            "– create a [Lastfall:sg] with N_Ed and this [Moment:sg] for it."),
    "Moment der Längszugkraft um y – {f.name}":
        "[Moment:Sg] of the longitudinal [Zugkraft:sg] about y – {f.name}",
    "Moment der Längszugkraft um z – {f.name}":
        "[Moment:Sg] of the longitudinal [Zugkraft:sg] about z – {f.name}",
    "Moment konstant": "Constant [Moment:sg]",
    "Moment nach Theorie 2. Ordnung": "Second-order [Moment:sg]",
    "Momentenwiderstand": "[Moment:Sg] [Widerstand:sg]",
    "Momentenwiderstand bei N = 0, negativ ({richtung.beschriftung})":
        "[Moment:Sg] [Widerstand:sg] at N = 0, negative ({richtung.beschriftung})",
    "Momentenwiderstand bei N = 0, positiv ({richtung.beschriftung})":
        "[Moment:Sg] [Widerstand:sg] at N = 0, positive ({richtung.beschriftung})",
    "Momentenwiderstand bei N = 0, {seite.beschriftung}":
        "[Moment:Sg] [Widerstand:sg] at N = 0, {seite.beschriftung}",
    "Momentenwiderstand bei N_Ed ({richtung.beschriftung}) – {k.name}":
        "[Moment:Sg] [Widerstand:sg] at N_Ed ({richtung.beschriftung}) – {k.name}",
    "Momentenwiderstand bei N_Ed = 0": "[Moment:Sg] [Widerstand:sg] at N_Ed = 0",
    "Momentenwiderstand bei N_Ed = 0, Zug oben":
        "[Moment:Sg] [Widerstand:sg] at N_Ed = 0, tension at top",
    "Momentenwiderstand bei N_Ed = 0, Zug unten":
        "[Moment:Sg] [Widerstand:sg] at N_Ed = 0, tension at bottom",
    "Momentenwiderstand bei N_Ed = 0, {seite.beschriftung}":
        "[Moment:Sg] [Widerstand:sg] at N_Ed = 0, {seite.beschriftung}",
    "Momentenwiderstand bei N_Ed = {n_ed:.1f} kN":
        "[Moment:Sg] [Widerstand:sg] at N_Ed = {n_ed:.1f} kN",
    "Momentenwiderstand, Zug oben": "[Moment:Sg] [Widerstand:sg], tension at top",
    "Momentenwiderstand, Zug unten": "[Moment:Sg] [Widerstand:sg], tension at bottom",
    "N_Ed = 0 – wie im Nachweis der Duktilität":
        "N_Ed = 0 – as in the [Duktilität:sg] [Nachweis:sg]",
    "N_Ed = 0, M_Ed = 0 – das Kleinere beider Seiten":
        "N_Ed = 0, M_Ed = 0 – the smaller of both sides",
    "N_Ed = 0, M_Ed = M_Rd – das Kleinere beider Seiten":
        "N_Ed = 0, M_Ed = M_Rd – the smaller of both sides",
    "N_Ed = 0, günstigste Neigung – das Kleinere beider Seiten":
        "N_Ed = 0, most favourable inclination – the smaller of both sides",
    (
        "N_Ed = {fall_n_ed_formatiert_kn} kN: keine Gleichgewichtslage → knickt. "
        "N_{self.widerstand.index} = grösste Druckkraft, bei der der Stab steht."):
        (
            "N_Ed = {fall_n_ed_formatiert_kn} kN: no position of [Gleichgewicht:sg] → buckles. "
            "N_{self.widerstand.index} = largest [Druckkraft:sg] at which the [Stab:sg] remains "
            "stable."),
    "N_Ed jenseits der reinen Normalkraft.": "N_Ed beyond pure [Normalkraft:sg].",
    (
        "Nicht gedrückt: die Stütze knickt nicht. Biegung allein weist die Tragsicherheit je "
        "Lastfall nach."):
        (
            "Not in compression: the [Stütze:sg] does not buckle. The [Tragsicherheit:sg] "
            "[Nachweis:sg] covers [Biegung:sg] alone per [Lastfall:sg]."),
    "Normal": "Normal",
    "Normalkraft konstant": "Constant [Normalkraft:sg]",
    "Normalkraftwiderstand": "[Normalkraftwiderstand:Sg]",
    "Ohne Bewehrung {richtung.beschriftung} – {querschnitt.name}":
        "Without [Bewehrung:sg] {richtung.beschriftung} – {querschnitt.name}",
    "Plastisch": "Plastic",
    "Plastisch, Klasse {x.klasse}, bei N_Ed = {x_n:.1f} kN.":
        "Plastic, class {x.klasse}, at N_Ed = {x_n:.1f} kN.",
    "Plastischer Momentenwiderstand": "Plastic [Moment:sg] [Widerstand:sg]",
    "Plastischer Momentenwiderstand bei N = 0, {seite.beschriftung}":
        "Plastic [Moment:sg] [Widerstand:sg] at N = 0, {seite.beschriftung}",
    "Profilblech": "Profiled sheeting",
    "Punkt": "Point",
    "Querkraft": "[Querkraft:Sg]",
    "Querkraft in {r}: je Profil": "[Querkraft:Sg] in {r}: per [Profil:sg]",
    "Querkraft und Torsion": "[Querkraft:Sg] and [Torsion:sg]",
    "Querkraft und Torsion – {analyse.name}": "[Querkraft:Sg] and [Torsion:sg] – {analyse.name}",
    "Querkraft – {self.richtung.beschriftung}": "[Querkraft:Sg] – {self.richtung.beschriftung}",
    "Querkraftwiderstand": "[Querkraftwiderstand:Sg]",
    "Querkraftwiderstand der Decke über ihre Breite b":
        "[Querkraftwiderstand:Sg] of the [Decke:sg] over its width b",
    "Querkraftwiderstand in y": "[Querkraftwiderstand:Sg] in y",
    "Querkraftwiderstand in z": "[Querkraftwiderstand:Sg] in z",
    "Querkraftwiderstand in {r}": "[Querkraftwiderstand:Sg] in {r}",
    "Querkraftwiderstand in {r}, Stahl allein": "[Querkraftwiderstand:Sg] in {r}, steel alone",
    "Querkraftwiderstand in {r}, alle Profile zusammen":
        "[Querkraftwiderstand:Sg] in {r}, all [Profil:pl] together",
    "Querkraftwiderstand in {r}, allein": "[Querkraftwiderstand:Sg] in {r}, alone",
    "Querkraftwiderstand mit Bügeln": "[Querkraftwiderstand:Sg] with [Bügel:pl]",
    "Querkraftwiderstand mit Bügeln bei der günstigsten Neigung, N_Ed = 0":
        "[Querkraftwiderstand:Sg] with [Bügel:pl] at the most favourable inclination, N_Ed = 0",
    "Querkraftwiderstand ohne Bügel bei M_Ed = 0 und N_Ed = 0":
        "[Querkraftwiderstand:Sg] without [Bügel:pl] at M_Ed = 0 and N_Ed = 0",
    "Querkraftwiderstand ohne Bügel bei M_Ed = M_Rd und N_Ed = 0":
        "[Querkraftwiderstand:Sg] without [Bügel:pl] at M_Ed = M_Rd and N_Ed = 0",
    "Querkraftwiderstand ohne Bügel, grösster":
        "[Querkraftwiderstand:Sg] without [Bügel:pl], maximum",
    "Querkraftwiderstand ohne Bügel, kleinster bei elastischer Bewehrung":
        "[Querkraftwiderstand:Sg] without [Bügel:pl], minimum with elastic [Bewehrung:sg]",
    "Querkraftwiderstand {richtung.beschriftung} – {f.name}":
        "[Querkraftwiderstand:Sg] {richtung.beschriftung} – {f.name}",
    "Querkraftwiderstand{zug}": "[Querkraftwiderstand:Sg]{zug}",
    "Querschnittsanalyse «{self.analyse.name}»": "[Querschnittsanalyse:Sg] “{self.analyse.name}”",
    "Querschnittsklasse": "[Querschnitt:Sg] class",
    "Querschnittsklasse bei Biegung, {seite.beschriftung}":
        "[Querschnitt:Sg] class in [Biegung:sg], {seite.beschriftung}",
    "Querschnittsklasse bei Druck": "[Querschnitt:Sg] class in compression",
    "Querschnittsklasse – massgebend {wer}": "[Querschnitt:Sg] class – governing: {wer}",
    "Querschnittsklasse, Druck": "[Querschnitt:Sg] class, compression",
    (
        "Rechenwahl für N_Rd(M_Ed = N_Ed·e_tot), ohne Handrechnung; Vorgabe "
        "{WIDERSTAND.arten.vorgabe.kurz}, {WIDERSTAND.saetze.vorgabe.kurz}"):
        (
            "[Berechnung:Sg] options for N_Rd(M_Ed = N_Ed·e_tot), without [Handrechnung:sg]; "
            "default {WIDERSTAND.arten.vorgabe.kurz}, {WIDERSTAND.saetze.vorgabe.kurz}"),
    "Reine Normalkraft": "Pure [Normalkraft:sg]",
    "Reine Normalkraft.": "Pure [Normalkraft:sg].",
    "Reine Normalkraft: gegen die gleichmässige Dehnung.":
        "Pure [Normalkraft:sg]: against the uniform [Dehnung:sg].",
    "Rippenabstand": "[Rippe:Sg] spacing",
    "Riss": "[Riss:Sg]",
    "Risse: Häufige Lastfälle": "[Riss:Pl]: frequent [Lastfall:pl]",
    "Risse: Quasi-ständige Lastfälle": "[Riss:Pl]: quasi-permanent [Lastfall:pl]",
    "Risse: Zwängung Biegung": "[Riss:Pl]: [Zwängung:sg], [Biegung:sg]",
    "Risse: Zwängung Normalkraft": "[Riss:Pl]: [Zwängung:sg], [Normalkraft:sg]",
    "Rissnormalkraft": "Cracking [Normalkraft:sg]",
    "Schiefstellung": "Inclination",
    "Schlankheit": "[Schlankheit:Sg]",
    "Schlankheit der Decke": "[Schlankheit:Sg] of the [Decke:sg]",
    (
        "Schlankheit um {achse}: λ_K = L_K/i = {k.schlankheit:.0f}, über 200. Ein Haupttragelement"
        " sollte in der Regel nicht so schlank sein, Verbände und Nebentragelemente nicht über 250"
        " ({st.REFERENZ_SCHLANKHEIT})."):
        (
            "[Schlankheit:Sg] about {achse}: λ_K = L_K/i = {k.schlankheit:.0f}, above 200. A "
            "primary structural element should generally not be this slender, bracing and "
            "secondary elements not above 250 ({st.REFERENZ_SCHLANKHEIT})."),
    "Schub": "[Schub:Sg]",
    "Schub aus Querkraft": "[Schub:Sg] from [Querkraft:sg]",
    "Schub aus Querkraft im Holz": "[Schub:Sg] from [Querkraft:sg] in the [Holz:sg]",
    "Schub aus Torsion": "[Schub:Sg] from [Torsion:sg]",
    "Schub aus Torsion im Holz": "[Schub:Sg] from [Torsion:sg] in the [Holz:sg]",
    "Schub und Torsion": "[Schub:Sg] and [Torsion:sg]",
    "Schubfestigkeit im Lastfall": "[Scherfestigkeit:Sg] in the [Lastfall:sg]",
    "Schubfluss im {s.name}, {f.name}": "[Schubfluss:Sg] in {s.name}, {f.name}",
    "Schubfläche für eine Querkraft in {r}": "[Schub:Sg] area for [Querkraft:a] in {r}",
    "Schublänge": "[Schub:Sg] [Spannweite:sg]",
    "Schubspannung aus Querkraft, bis (25) aufgeht":
        "[Schubspannung:Sg] from [Querkraft:sg], until (25) is satisfied",
    "Schubspannung aus Torsion": "[Schubspannung:Sg] from [Torsion:sg]",
    "Schubspannung aus V_{r}": "[Schubspannung:Sg] from V_{r}",
    "Schubspannung aus V_{r}, nach Jourawski":
        "[Schubspannung:Sg] from V_{r}, according to Jourawski",
    "Schubspannung aus beiden Querkräften": "[Schubspannung:Sg] from both [Querkraft:pl]",
    "Schubspannung im {s.name}, {f.name}": "[Schubspannung:Sg] in {s.name}, {f.name}",
    "Schubspannung über b_i": "[Schubspannung:Sg] over b_i",
    "Schubwiderstand eines Kopfbolzendübels": "[Schub:Sg] [Widerstand:sg] of a headed stud",
    (
        "Schubwände bei der günstigsten Neigung, allein und mit N_Ed = 0 – bis die erste Wand "
        "ihren Widerstand erreicht"):
        (
            "[Schubwand:Pl] at the most favourable inclination, alone and with N_Ed = 0 – until "
            "the first [Wand:sg] reaches its [Widerstand:sg]"),
    "Seite": "Side",
    "Spannstahl {staehle} in der Zugzone – die Regel gilt für Betonstahl der Klassen B und C":
        (
            "[Spannstahl:Sg] {staehle} in the tension zone – the rule applies to [Betonstahl:sg] "
            "of classes B and C"),
    "Spannweite": "[Spannweite:Sg]",
    "Sprödes Versagen": "Brittle [Bruch:sg]",
    "Sprödes Versagen unter Zug": "Brittle [Bruch:sg] in tension",
    "Sprödes Versagen {richtung.beschriftung} – {querschnitt.name}":
        "Brittle [Bruch:sg] {richtung.beschriftung} – {querschnitt.name}",
    "Sprödes Versagen – {analyse.name}": "Brittle [Bruch:sg] – {analyse.name}",
    "Sprödes Versagen – {nummer}. Lage {r}": "Brittle [Bruch:sg] – layer {nummer} {r}",
    "Sprödes Versagen – {self.richtung.beschriftung}":
        "Brittle [Bruch:sg] – {self.richtung.beschriftung}",
    (
        "Stabil nach {len_gg_schritte} Durchläufen: e_0d + e_1d + e_2d = {erg_e_0d:.1f} + "
        "{erg_e_1d:.1f} + {erg_e_2d:.1f} mm → M_Ed,II = {erg_m_ges:.1f} kNm, M_{idx} = "
        "{erg_m_rd:.1f} kNm. {grenze}"):
        (
            "Stable after {len_gg_schritte} iterations: e_0d + e_1d + e_2d = {erg_e_0d:.1f} + "
            "{erg_e_1d:.1f} + {erg_e_2d:.1f} mm → M_Ed,II = {erg_m_ges:.1f} kNm, M_{idx} = "
            "{erg_m_rd:.1f} kNm. {grenze}"),
    (
        "Stahl fliesst (ε_s = {erg_eps_s:.2f} ‰ > ε_y = {erg_eps_y:.2f} ‰): ε_s {zeichen} ε_s,adm "
        "= {erg_eps_s_adm:.2f} ‰."):
        (
            "Steel yields (ε_s = {erg_eps_s:.2f} ‰ > ε_y = {erg_eps_y:.2f} ‰): ε_s {zeichen} "
            "ε_s,adm = {erg_eps_s_adm:.2f} ‰."),
    "Stahldichte {STAHLDICHTE:g} kg/m³ – Längsbewehrung, ohne Bügel":
        "Steel density {STAHLDICHTE:g} kg/m³ – [Längsbewehrung:sg], without [Bügel:pl]",
    "Stahlquerschnitt": "Steel [Querschnitt:sg]",
    "Stahlspannung": "Steel [Spannung:sg]",
    "Stahlspannung aus Rissbreite": "Steel [Spannung:sg] from [Rissbreite:sg]",
    "Stahlspannung gegen Fliessen": "Steel [Spannung:sg] against yielding",
    "Stahlspannung unter {g.einwirkung} Einwirkung{ort.titelzusatz}":
        "Steel [Spannung:sg] under {g.einwirkung} [Einwirkung:sg]{ort.titelzusatz}",
    "Stahlspannung unter {grenze.einwirkung} Einwirkung{ort.beschriftung} – {ort.name}":
        (
            "Steel [Spannung:sg] under {grenze.einwirkung} [Einwirkung:sg]{ort.beschriftung} – "
            "{ort.name}"),
    "Ständiger Anteil der Normalkraft": "Permanent part of the [Normalkraft:sg]",
    "Tabelle": "Table",
    "Teil": "Part",
    "Teilung – {n}. Lage": "[Teilung:Sg] – layer {n}",
    "Teilverdübelt": "Partial [Verdübelung:sg]",
    "Torsionswiderstand": "Torsional [Widerstand:sg]",
    "Torsionswiderstand, allein": "Torsional [Widerstand:sg], alone",
    "Torsionswiderstandsmoment des Rechtecks": "Torsional [Widerstandsmoment:sg] of the rectangle",
    "Trägheitsmoment um y": "[Trägheitsmoment:Sg] about y",
    "Trägheitsmoment um z": "[Trägheitsmoment:Sg] about z",
    "V_L,Rd nach der m-k-Methode (28).": "V_L,Rd by the m-k [Verfahren:sg] (28).",
    "V_Rd nach (26) über b = {self.kennzahlen.form.breite:g} mm.":
        "V_Rd to (26) over b = {self.kennzahlen.form.breite:g} mm.",
    "Verbund": "[Verbund:Sg]",
    "Verbundquerschnitt": "Composite [Querschnitt:sg]",
    "Verbundstütze": "[Verbundstütze:Sg]",
    "Verdübelung": "[Verdübelung:Sg]",
    "Verdübelungsgrad": "Degree of [Verdübelung:sg]",
    "Verformung – {fall.name}": "[Verformung:Sg] – {fall.name}",
    "Verformung – {querschnitt.name}": "[Verformung:Sg] – {querschnitt.name}",
    "Vergrösserungsfaktor": "Amplification factor",
    "Vergrösserungsfaktor der Durchbiegung": "Amplification factor of the [Durchbiegung:sg]",
    "Verhältnis der Endmomente": "Ratio of the end [Moment:pl]",
    "Verlangter Verdübelungsgrad": "Required degree of [Verdübelung:sg]",
    "Versagen des Dübels": "[Bruch:Sg] of the [Dübel:sg]",
    (
        "Vollstahl hat keine Bleche, die beulen: {voll} {n:zählt|zählen} in Klasse 1 und "
        "{n:trägt|tragen} die Querkraft mit dem ganzen Querschnitt, A_v = A – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "Solid steel has no [Blech:pl] that buckle: {voll} {n:counts|count} as class 1 and "
            "{n:carries|carry} the [Querkraft:sg] with the entire [Querschnitt:sg], A_v = A – by "
            "default, not looked up."),
    "Werte": "Values",
    "Widerstand": "[Widerstand:Sg]",
    "Widerstand nach (25)": "[Widerstand:Sg] to (25)",
    "Widerstandsmoment": "[Widerstandsmoment:Sg]",
    "Widerstandsmoment um {a}": "[Widerstandsmoment:Sg] about {a}",
    "Widerstandsmoment um {a}, bis zur weitesten Faser":
        "[Widerstandsmoment:Sg] about {a}, to the outermost fibre",
    "Zugwiderstand": "Tensile [Widerstand:sg]",
    "Zugwiderstand bei M_Ed = 0": "Tensile [Widerstand:sg] at M_Ed = 0",
    "Zugwiderstand bei gleichmässiger Dehnung": "Tensile [Widerstand:sg] at uniform [Dehnung:sg]",
    "Zugwiderstand der Blechverbunddecke": "Tensile [Widerstand:sg] of the [Blechverbunddecke:sg]",
    "Zugwiderstand des Querschnitts": "Tensile [Widerstand:sg] of the [Querschnitt:sg]",
    "Zugwiderstand des Verbundquerschnitts":
        "Tensile [Widerstand:sg] of the composite [Querschnitt:sg]",
    "Zwängung auf Biegung": "[Zwängung:Sg] in [Biegung:sg]",
    "am Schnitt mit dem grössten S/b, {klasse}":
        "at the [Schnitt:sg] with the largest S/b, {klasse}",
    "am gezeichneten Querschnitt": "on the drawn [Querschnitt:sg]",
    "am gezeichneten Querschnitt, {klasse}": "on the drawn [Querschnitt:sg], {klasse}",
    "am wirksamen Querschnitt": "on the effective [Querschnitt:sg]",
    "bis {bd.SCHLANKHEIT:g} muss die Durchbiegung nicht gerechnet werden":
        "up to {bd.SCHLANKHEIT:g} the [Durchbiegung:sg] need not be calculated",
    (
        "d_p = {f.d_p:.1f} mm liegt über {bd.D_P_BIS:g} mm: dann gelten für die Querkraft die "
        "Regeln der SIA 262 (5.4.3.3), und die rechnet das Werkzeug für die Decke noch nicht."):
        (
            "d_p = {f.d_p:.1f} mm exceeds {bd.D_P_BIS:g} mm: then the rules of SIA 262 (5.4.3.3) "
            "apply to the [Querkraft:sg], and the tool does not yet calculate these for the "
            "[Decke:sg]."),
    (
        "d_p über {bd.D_P_BIS:g} mm: für die Querkraft gilt SIA 262, das rechnet das Werkzeug für "
        "die Decke noch nicht."):
        (
            "d_p above {bd.D_P_BIS:g} mm: SIA 262 applies to the [Querkraft:sg], which the tool "
            "does not yet calculate for the [Decke:sg]."),
    "das ungünstigste gedrückte Blech": "the most unfavourable [Blech:sg] in compression",
    "der kleinere aus Betonstauchung und Versagen des Dübels":
        "the smaller of [Beton:sg] crushing and [Bruch:sg] of the [Dübel:sg]",
    (
        "e_2d immer {VERFORMUNG.arten.vorgabe.kurz}; φ und Werte nach Wahl, Vorgabe "
        "{VERFORMUNG.saetze.vorgabe.mit_kennwerten}"):
        (
            "e_2d always {VERFORMUNG.arten.vorgabe.kurz}; φ and values as chosen, default "
            "{VERFORMUNG.saetze.vorgabe.mit_kennwerten}"),
    "ganzer Querschnitt": "entire [Querschnitt:sg]",
    "gedrückt": "in compression",
    "grösste Druckkraft": "maximum [Druckkraft:sg]",
    "grösste Druckkraft mit Gleichgewichtslage":
        "maximum [Druckkraft:sg] with a position of [Gleichgewicht:sg]",
    "grösste Zugkraft": "maximum [Zugkraft:sg]",
    "in der Mitte der langen Seite, {klasse}": "at the middle of the long side, {klasse}",
    (
        "je Material nach Rechenwahl; Vorgabe {VORGABE.saetze.vorgabe.mit_kennwerten}, "
        "{VORGABE.arten.vorgabe.kurz}"):
        (
            "per [Material:sg] according to the [Berechnung:sg] options; default "
            "{VORGABE.saetze.vorgabe.mit_kennwerten}, {VORGABE.arten.vorgabe.kurz}"),
    "je Profil allein, zusammen – der Stahl allein":
        "per [Profil:sg] alone, together – the steel alone",
    "je Profil allein, zusammen – ohne freie Flächen":
        "per [Profil:sg] alone, together – without free areas",
    "je Stahl aus seinem f_yd": "per steel from its f_yd",
    (
        "je Wahl, nur {Rechenart.PARABEL.kurz} → E_c,eff = E_cd / (1 + φ) in der Verformung, E_cm "
        "/ (1 + φ) im Widerstand"):
        (
            "as chosen, only {Rechenart.PARABEL.kurz} → E_c,eff = E_cd / (1 + φ) in the "
            "[Verformung:sg], E_cm / (1 + φ) in the [Widerstand:sg]"),
    "kürzester Abstand": "shortest distance",
    "nach Rechenwahl → E_c,eff = E_cm / (1 + φ), nur {Rechenart.PARABEL.kurz}":
        (
            "according to the [Berechnung:sg] options → E_c,eff = E_cm / (1 + φ), only "
            "{Rechenart.PARABEL.kurz}"),
    "ohne Kippen – plastisch, elastisch oder wirksam nach der Klasse{nachsatz}":
        "without [Kippen:sg] – plastic, elastic or effective according to the class{nachsatz}",
    "ohne Knicken, in Klasse 4 am wirksamen Querschnitt{nachsatz}":
        "without [Knicken:sg], in class 4 on the effective [Querschnitt:sg]{nachsatz}",
    "ohne Knicken, {klasse}": "without [Knicken:sg], {klasse}",
    "ohne Normalkraft": "without [Normalkraft:sg]",
    "plastisch, mit dem Blech": "plastic, with the [Blech:sg]",
    "plastisch, ohne Knicken – null, wo ein Blech über Klasse 2 liegt":
        "plastic, without [Knicken:sg] – zero where [Blech:a] is above class 2",
    "plastisch, ohne das Blech (5.4.3.2)": "plastic, without the [Blech:sg] (5.4.3.2)",
    "plastisch, volle Verdübelung, ohne Kippen – null, wo er so nicht gilt":
        (
            "plastic, full [Verdübelung:sg], without [Kippen:sg] – zero where it does not apply as"
            " such"),
    "sprödes Versagen": "brittle [Bruch:sg]",
    "sprödes Versagen unter Zug": "brittle [Bruch:sg] in tension",
    "verformtes System: e_0d + e_1d + e_2d, iteriert über die Krümmung":
        "deformed system: e_0d + e_1d + e_2d, iterated over the [Krümmung:sg]",
    (
        "w ist mit der Steifigkeit E_cm ermittelt, also mit γ_cE = 1.0 (SIA 262:2025, 4.2.1.16). "
        "Grenzwert w_max = L/{GRENZE:g} nach SIA 260:2013, Anhang A, Tabelle 3: unter häufiger "
        "Last, für Funktionstüchtigkeit und Komfort. Die Tabelle meint dort nur einen Teil der "
        "Durchbiegung, was nach dem Einbau dazukommt oder was die veränderlichen Lasten bewirken; "
        "gehalten wird die ganze samt Kriechen, das liegt sicher. Welches Kriterium gilt, legt das"
        " Projekt fest (SIA 262:2025, 4.4.3.2.1)."):
        (
            "w is determined with the [Steifigkeit:sg] E_cm, i.e. with γ_cE = 1.0 (SIA 262:2025, "
            "4.2.1.16). Limit w_max = L/{GRENZE:g} to SIA 260:2013, Annex A, Table 3: under "
            "frequent [Last:sg], for functionality and comfort. There the table refers to only "
            "part of the [Durchbiegung:sg], what is added after installation or what the variable "
            "[Last:pl] cause; the whole [Durchbiegung:sg] including [Kriechen:sg] is limited, "
            "which is on the safe side. Which criterion applies is set by the [Projekt:sg] (SIA "
            "262:2025, 4.4.3.2.1)."),
    "zwischen Blech und Beton, über die ganze Breite b":
        "between [Blech:sg] and [Beton:sg], over the entire width b",
    (
        "{_namen_analyse}: im Gleichgewicht mit ihrer Kraft gerechnet. Wie weit ihre Spannung "
        "dabei zunimmt, prüft das Werkzeug noch nicht – mitzählen darf der Spannstahl, solange "
        "sein Zuwachs unter der zulässigen Stahlspannung und σ_p unter f_pd bleibt "
        "({REFERENZ_SPANNSTAHL})."):
        (
            "{_namen_analyse}: calculated in [Gleichgewicht:sg] with their force. How far their "
            "[Spannung:sg] increases in the process is not yet checked by the tool – the "
            "[Spannstahl:sg] may be counted as long as its increase stays below the permissible "
            "steel [Spannung:sg] and σ_p below f_pd ({REFERENZ_SPANNSTAHL})."),
    "{b.gleichung}, Normalkraft allein.": "{b.gleichung}, [Normalkraft:sg] alone.",
    "{beschriftung} der Schubwände, allein": "{beschriftung} of the [Schubwand:pl], alone",
    "{fall.regel} {fall.lage}. Lage": "{fall.regel} layer {fall.lage}",
    (
        "{grund} → kein Nachweis über x/d. Umlagern nur mit einem Nachweis des "
        "Verformungsvermögens (SIA 262:2025, 4.1.4.2.6)."):
        (
            "{grund} → no [Nachweis:sg] via x/d. Redistribution only with [Nachweis:a] of the "
            "[Verformungsvermögen:sg] (SIA 262:2025, 4.1.4.2.6)."),
    "{lage.nummer}. Lage": "Layer {lage.nummer}",
    "{name} gedrückt {druck:.1f} N/mm²": "{name} in compression {druck:.1f} N/mm²",
    "{name} gezogen {zug:.1f}, gedrückt {druck:.1f} N/mm²":
        "{name} in tension {zug:.1f}, in compression {druck:.1f} N/mm²",
    "{n}. Lage: Stäbe {weit} mm auseinander > s_max = {smax} mm ({referenz}).":
        "Layer {n}: bars {weit} mm apart > s_max = {smax} mm ({referenz}).",
    "{n}. Lage: Stäbe {weit} mm auseinander ≤ s_max = {smax} mm.":
        "Layer {n}: bars {weit} mm apart ≤ s_max = {smax} mm.",
    "{n}. Lage: lichter Abstand {licht} mm < a_min = {a_min} mm ({referenz}).":
        "Layer {n}: clear spacing {licht} mm < a_min = {a_min} mm ({referenz}).",
    "{n}. Lage: lichter Abstand {licht} mm ≥ a_min = {a_min} mm.":
        "Layer {n}: clear spacing {licht} mm ≥ a_min = {a_min} mm.",
    "{s.name}: Länge, auf der er Material von Material trennt":
        "{s.name}: length along which it separates [Material:sg] from [Material:sg]",
    "{self.BENENNUNG} – {nummer}. Lage {self.richtung.value}":
        "{self.BENENNUNG} – layer {nummer} {self.richtung.value}",
    "{self.THEMA} – {nummer}. Lage {self.richtung.value}":
        "{self.THEMA} – layer {nummer} {self.richtung.value}",
    "{staehle}: Duktilitätsklasse A": "{staehle}: [Duktilität:sg] class A",
    "{vw.UEBER_KLASSE_2} Massgebend: {wer}. {AUF_NULL}":
        "{vw.UEBER_KLASSE_2} Governing: {wer}. {AUF_NULL}",
    "{was} des Bruttoquerschnitts": "{was} of the gross [Querschnitt:sg]",
    (
        "{was} ⌀{phi}: dicker als {grenze} mm – die Norm sieht das nur ausnahmsweise vor "
        "({referenz})."):
        (
            "{was} ⌀{phi}: thicker than {grenze} mm – the [Norm:sg] provides for this only in "
            "exceptional cases ({referenz})."),
    (
        "{was} ⌀{phi}: dicker als {grenze} mm – so dicke Stäbe sieht die Norm nicht vor "
        "({referenz})."):
        (
            "{was} ⌀{phi}: thicker than {grenze} mm – the [Norm:sg] does not provide for bars this"
            " thick ({referenz})."),
    "{wie}, Klasse {klasse_text_x_klasse}, bei N_Ed = {x_n:.1f} kN.":
        "{wie}, class {klasse_text_x_klasse}, at N_Ed = {x_n:.1f} kN.",
    "über 2": "above 2",
    (
        "Δx = 10 mm, ΔM mit dem Vorzeichen von M, ohne Moment positiv; ohne Gleichgewichtslage bei"
        " M + ΔM der Schritt zurück (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "Δx = 10 mm, ΔM with the sign of M, positive without [Moment:sg]; without a position "
            "of [Gleichgewicht:sg] at M + ΔM, the step backwards (by default, not looked up)."),
    (
        "ψ = {psi:.2f} liegt unter −0.5, wo (94) endet: η bleibt beim Wert für −0.5 – nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "ψ = {psi:.2f} is below −0.5, where (94) ends: η stays at the value for −0.5 – by "
            "default, not looked up."),
    "Trägheitsmoment von {name} um {a}": "[Trägheitsmoment:Sg] of {name} about {a}",
    "Plastisch, bei N_Ed = {N:.1f} kN, ohne das Blech.":
        "Plastic, at N_Ed = {N:.1f} kN, without the [Blech:sg].",
    "Plastisch, bei N_Ed = {N:.1f} kN.": "Plastic, at N_Ed = {N:.1f} kN.",
    "Querschnitt '{name}': die Lagen {lagen} gibt es nicht.":
        "[Querschnitt:Sg] “{name}”: the [Bewehrungslage:pl] {lagen} do not exist.",
    "Querschnitt '{name}': {thema} bekommt nur Lagen mit Stahl, die {lagen} Lage hat keinen.":
        (
            "[Querschnitt:Sg] “{name}”: {thema} only takes [Bewehrungslage:pl] with steel – "
            "[Bewehrungslage:sg] {lagen} has none."),
    "Beiwert der Gesteinskörnung": "Aggregate factor",
    "Beiwert für den Querkraftwiderstand": "Factor for the [Querkraftwiderstand:sg]",
    "Bewehrungsmass je Kubikmeter Beton, ohne Bügel":
        "[Bewehrung:Sg] quantity per cubic metre of [Beton:sg], without [Bügel:pl]",
    "Biegung im Holz": "[Biegung:Sg] in [Holz:sg]",
    "Biegung, ohne Normalkraft": "[Biegung:Sg], without [Normalkraft:sg]",
    (
        "Die Lastfälle mit «({anteil:g} %)» im Namen sind die Kombinationen der Tragsicherheit mit"
        " {anteil:g} % ihrer Schnittgrössen – eine Annahme des Werkzeugs, keine Kombination nach "
        "SIA 260:2013 (4.4.4.4, (21), (22)). Dort hängt der Anteil von Eigenlast, Nutzlast und "
        "ihren Beiwerten ψ ab (Anhang A, Tabelle 2): mit γ_G = 1.35 und γ_Q = 1.5 etwa bei Wohnen,"
        " g = 5 und q = 2 kN/m², 62 % häufig und 57 % quasi-ständig, unter Eigenlast allein 74 %. "
        "Der Anteil lässt sich je Bauteil ändern; eigene Gebrauchsfälle stehen daneben."):
        (
            "The [Lastfall:pl] with “({anteil:g} %)” in their name are the [Tragsicherheit:sg] "
            "combinations with {anteil:g} % of their [Schnittgrösse:pl] – [Annahme:a] of the tool,"
            " not a combination according to SIA 260:2013 (4.4.4.4, (21), (22)). There the "
            "proportion depends on the [Eigengewicht:sg], the [Nutzlast:sg] and their factors ψ "
            "(Annex A, table 2): with γ_G = 1.35 and γ_Q = 1.5, for housing for instance, g = 5 "
            "and q = 2 kN/m², 62 % frequent and 57 % quasi-permanent, under [Eigengewicht:sg] "
            "alone 74 %. The proportion can be changed per [Bauteil:sg]; your own "
            "[Gebrauchstauglichkeit:sg] cases are listed alongside."),
    (
        "Drei Regeln der Norm hält die Bewehrung einer Platte ein, gleich wie sie belastet ist: "
        "die Stäbe der Hauptbewehrung liegen nicht zu weit auseinander, keine zwei Stäbe einer "
        "Lage liegen zu nah beieinander, und wo Bügel liegen, sind es nicht zu wenige. Die Teilung"
        " gilt im Bereich der grössten Beanspruchung; als dieser Bereich gilt der Querschnitt der "
        "Platte – wo er es nicht ist, schaltet man die Regeln aus."):
        (
            "The [Bewehrung:sg] of a [Platte:sg] complies with three rules of the [Norm:sg], "
            "however it is loaded: the bars of the main [Bewehrung:sg] are not too far apart, no "
            "two bars of one layer are too close together, and where there are [Bügel:pl], there "
            "are not too few. The [Teilung:sg] applies in the region of highest demand; this "
            "region is taken to be the [Querschnitt:sg] of the [Platte:sg] – where it is not, the "
            "rules are switched off."),
    (
        "Drittens die Grenze: dieselbe wie bei der Zwängung, mit f_yk und bei erhöhter und hoher "
        "Anforderung zusätzlich begrenzt durch die Rissbreite. {ort.regel_der_rissbreite}"):
        (
            "Third, the limit: the same as for [Zwängung:sg], with f_yk and, for increased and "
            "high requirements, additionally limited by the [Rissbreite:sg]. "
            "{ort.regel_der_rissbreite}"),
    "Durchbiegung gegen Grenzwert": "[Durchbiegung:Sg] against limit",
    "Dübel bis zum Momentennullpunkt, wie angegeben":
        "[Dübel:Pl] up to the point of zero [Moment:sg], as entered",
    (
        "Eine Blechverbunddecke trägt in Richtung ihrer Rippen (5.4.1.1): nachgewiesen werden N, "
        "M_y und V_z über die ganze gezeichnete Breite b – M_z, V_y und T nicht."):
        (
            "[Blechverbunddecke:A] carries in the direction of its [Rippe:pl] (5.4.1.1): N, M_y "
            "and V_z are verified over the whole drawn width b – M_z, V_y and T are not."),
    (
        "Eine Durchbiegung, mit der Steifigkeit E_cm ermittelt, gilt für die ungerissene Platte. "
        "Die gerissene ist weicher, und unter Dauerlast kriecht der Beton; um wie viel beides die "
        "Durchbiegung vergrössert, schätzt der Faktor ω_w. Er hängt nur an der Platte und an der "
        "Seite, die gezogen wird: ω_w für Zug unten, ω_w′ für Zug oben."):
        (
            "[Durchbiegung:A] determined with the [Steifigkeit:sg] E_cm applies to the uncracked "
            "[Platte:sg]. The cracked one is softer, and under sustained [Last:sg] the [Beton:sg] "
            "undergoes [Kriechen:sg]; the factor ω_w estimates by how much both increase the "
            "[Durchbiegung:sg]. It depends only on the [Platte:sg] and on the side in tension: ω_w"
            " for tension at the bottom, ω_w′ for tension at the top."),
    (
        "Eine Linie aus Dehnungsebenen gibt es mit Block oder Parabel, nicht mit "
        "«{wahl.art.beschriftung}»."):
        (
            "A line of [Dehnung:sg] planes exists with block or parabola, not with "
            "“{wahl.art.beschriftung}”."),
    (
        "Für diesen Lastfall fehlt noch die Zahl der Dübel bis zum Momentennullpunkt – Biegung und"
        " Normalkraft rechnen mit voller Verdübelung."):
        (
            "For this [Lastfall:sg] the number of [Dübel:pl] up to the point of zero [Moment:sg] "
            "is still missing – [Biegung:sg] and [Normalkraft:sg] are calculated with full "
            "[Verdübelung:sg]."),
    (
        "Gerechnet in x, je Seite mit x-Bewehrung – einmal je Platte, nicht je Fall. ρ ist der "
        "Gehalt der gezogenen Seite, ρ′ der der Gegenseite; beide beziehen sich auf die statische "
        "Höhe d der gezogenen Seite. Die x-Bewehrung einer Seite zählt zusammen, in ihrem "
        "Schwerpunkt. Die Kriechzahl ist nach 3.1.2.6 zu wählen; die Vorgabe ist 2."):
        (
            "Calculated in x, for each side with [Bewehrung:sg] in x – once per [Platte:sg], not "
            "per case. ρ is the ratio of the side in tension, ρ′ that of the opposite side; both "
            "refer to the [statische Höhe:sg] d of the side in tension. The [Bewehrung:sg] in x of"
            " one side counts together, at its [Schwerpunkt:sg]. The [Kriechzahl:sg] is to be "
            "chosen according to 3.1.2.6; the default is 2."),
    "Grenzwert der Durchbiegung": "Limit of the [Durchbiegung:sg]",
    (
        "Grundbewehrung und Zulage liegen abwechselnd: jeder Stab der weiter geteilten Reihe "
        "mitten zwischen zwei Stäben der enger geteilten – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Grundbewehrung:Sg] and [Zulage:sg] alternate: each bar of the more widely spaced row"
            " lies midway between two bars of the more closely spaced one – by default, not looked"
            " up."),
    "Grösste Teilung der Hauptbewehrung": "Largest [Teilung:sg] of the main [Bewehrung:sg]",
    (
        "Nichts trägt hier Zug: der Beton nicht, das Blech zählt bei negativem Moment nicht "
        "(5.4.3.2), und Betonstahl liegt keiner in der Decke. Der Widerstand ist null."):
        (
            "Nothing carries tension here: not the [Beton:sg], the [Blech:sg] does not count under"
            " negative [Moment:sg] (5.4.3.2), and there is no [Betonstahl:sg] in the [Decke:sg]. "
            "The [Widerstand:sg] is zero."),
    (
        "Ohne Bügel hängt der Widerstand am Moment: am grössten bei M_Ed = 0, wo die Dehnung null "
        "ist. Solange die Bewehrung elastisch bleibt, ist er am kleinsten bei M_Ed = M_Rd, wo sie "
        "zu fliessen beginnt und die Dehnung f_yd/E_s erreicht; darf sie plastisch werden, gilt "
        "1.5·f_yd/E_s, und er liegt tiefer. Je Seite gilt ihre statische Höhe."):
        (
            "Without [Bügel:pl] the [Widerstand:sg] depends on the [Moment:sg]: largest at M_Ed = "
            "0, where the [Dehnung:sg] is zero. As long as the [Bewehrung:sg] remains elastic, it "
            "is smallest at M_Ed = M_Rd, where the steel starts to yield and the [Dehnung:sg] "
            "reaches f_yd/E_s; if the [Bewehrung:sg] may become plastic, 1.5·f_yd/E_s applies, and"
            " the [Widerstand:sg] is lower. For each side, its [statische Höhe:sg] applies."),
    (
        "Ohne Kriechen gerechnet, φ = 0: SIA 262:2025, 4.3.7.2 verlangt beim Druckglied Kriechen "
        "und Schwinden – φ = 0 heisst, die Last wirkt nur kurz."):
        (
            "Calculated without [Kriechen:sg], φ = 0: SIA 262:2025, 4.3.7.2 requires [Kriechen:sg]"
            " and [Schwinden:sg] for a [Stab:sg] in compression – φ = 0 means the [Last:sg] acts "
            "only briefly."),
    (
        "Plastisch, Klasse 1 oder 2: jeder Teil ganz gezogen oder ganz gedrückt, getrennt an einer"
        " geraden Nulllinie – ein Spannungszustand im Gleichgewicht, der nirgends f_y "
        "überschreitet. Gesucht ist die Nulllinie mit N = N_Ed, deren Moment in die Richtung der "
        "Einwirkung zeigt; nachgewiesen wird ihre Probe."):
        (
            "Plastic, class 1 or 2: each part fully in tension or fully in compression, separated "
            "at a straight [Nulllinie:sg] – a [Spannung:sg] state in [Gleichgewicht:sg] that "
            "nowhere exceeds f_y. The [Nulllinie:sg] sought has N = N_Ed and a [Moment:sg] "
            "pointing in the direction of the [Einwirkung:sg]; its check is what is verified."),
    "Querkraft, Betrag": "[Querkraft:Sg], magnitude",
    "Querkraftwiderstand ohne Bügel bei N_Ed = 0":
        "[Querkraftwiderstand:Sg] without [Bügel:pl] at N_Ed = 0",
    (
        "Querschnitt '{querschnitt.name}': in {richtung.beschriftung} ist keine der gewählten "
        "Lagen vorhanden."):
        (
            "[Querschnitt:Sg] “{querschnitt.name}”: none of the selected [Bewehrungslage:pl] "
            "exists in {richtung.beschriftung}."),
    (
        "Querschnitt '{querschnitt.name}': in {richtung.beschriftung} liegt keine Bewehrung, ein "
        "Nachweis ist dort nicht möglich."):
        (
            "[Querschnitt:Sg] “{querschnitt.name}”: there is no [Bewehrung:sg] in "
            "{richtung.beschriftung}, a [Nachweis:sg] is not possible there."),
    "Querschnitt '{querschnitt.name}': in {richtung.beschriftung} liegt keine Bewehrung.":
        (
            "[Querschnitt:Sg] “{querschnitt.name}”: there is no [Bewehrung:sg] in "
            "{richtung.beschriftung}."),
    (
        "Querschnitt '{querschnitt.name}': ohne Bewehrung in x-Richtung ist kein Knicknachweis "
        "möglich."):
        (
            "[Querschnitt:Sg] “{querschnitt.name}”: without [Bewehrung:sg] in the x direction, no "
            "[Knicken:sg] [Nachweis:sg] is possible."),
    "Teilung der Hauptbewehrung": "[Teilung:Sg] of the main [Bewehrung:sg]",
    (
        "Torsion weist das Werkzeug bei der Blechverbunddecke nicht nach: sie trägt in Richtung "
        "ihrer Rippen (5.4.1.1)."):
        (
            "The tool does not verify [Torsion:sg] for the [Blechverbunddecke:sg]: it carries in "
            "the direction of its [Rippe:pl] (5.4.1.1)."),
    (
        "Torsion weist das Werkzeug beim Holz nur für ein Rechteck nach, die Seiten parallel zu y "
        "und z: für einen anderen Querschnitt gibt es keine Formel für τ_tor (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "For [Holz:sg], the tool verifies [Torsion:sg] only for a rectangle with sides "
            "parallel to y and z: for any other [Querschnitt:sg] there is no formula for τ_tor (by"
            " default, not looked up)."),
    (
        "Torsion weist das Werkzeug beim Stahlquerschnitt nicht nach: SIA 263 nennt in 5.1 bis 5.3"
        " keinen Torsionswiderstand des Querschnitts (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "The tool does not verify [Torsion:sg] for a steel [Querschnitt:sg]: SIA 263 gives no "
            "torsional [Widerstand:sg] of the [Querschnitt:sg] in 5.1 to 5.3 (by default, not "
            "looked up)."),
    (
        "Torsion weist das Werkzeug beim Verbundquerschnitt nicht nach (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "The tool does not verify [Torsion:sg] for a composite [Querschnitt:sg] (by default, "
            "not looked up)."),
    (
        "Was die Platte in x aufnimmt, ohne Bezug auf eine Einwirkung: die Eckwerte der "
        "Handrechnung mit Bemessungswerten und der Querkraftwiderstand ohne Normalkraft. Wo eine "
        "Seite massgebend ist, gilt das Kleinere beider Seiten."):
        (
            "What the [Platte:sg] resists in x, without reference to [Einwirkung:a]: the values at"
            " the vertices of the [Handrechnung:sg] with [Bemessungswert:pl] and the "
            "[Querkraftwiderstand:sg] without [Normalkraft:sg]. Where one side governs, the "
            "smaller of both sides applies."),
    "Widerstand bei festgehaltenem {lauf.name}_Ed": "[Widerstand:Sg] at fixed {lauf.name}_Ed",
    "Wirksame Höhe (Einlage nicht massgebend)":
        "Effective [Schub:sg] depth (embedded item not governing)",
    "Zu N und M gibt es keine Gleichgewichtslage: der Querschnitt nimmt sie nicht auf.":
        (
            "There is no [Gleichgewicht:sg] position for N and M: the [Querschnitt:sg] cannot "
            "resist them."),
    (
        "α = {alpha}°: V_Rd,s = {V_Rd_s:.1f} kN/m, V_Rd,c = {V_Rd_c:.1f} kN/m → massgebend "
        "{massgebend}."):
        (
            "α = {alpha}°: V_Rd,s = {V_Rd_s:.1f} kN/m, V_Rd,c = {V_Rd_c:.1f} kN/m → governing: "
            "{massgebend}."),
    "ε_m = {eps_m:.4f} ‰, χ = {chi:.5f} 1/m. {satz}":
        "ε_m = {eps_m:.4f} ‰, χ = {chi:.5f} 1/m. {satz}",
    "Keine Dehnungsebene für M = {M} kNm, N = {N} kN → nicht aufnehmbar.":
        "No [Dehnung:sg] plane for M = {M} kNm, N = {N} kN → cannot be resisted.",
    (
        "{name} erreicht σ_s,adm = {sigma:.0f} N/mm² bei M_s,adm = {M_s_adm:.1f} kNm {zeichen} "
        "M_Riss = {M_Riss:.1f} kNm."):
        (
            "{name} reaches σ_s,adm = {sigma:.0f} N/mm² at M_s,adm = {M_s_adm:.1f} kNm {zeichen} "
            "M_Riss = {M_Riss:.1f} kNm."),
    "Keine Dehnungsebene für N = {N:.1f} kN, {momente} → nicht aufnehmbar.":
        "No [Dehnung:sg] plane for N = {N:.1f} kN, {momente} → cannot be resisted.",
    "bei N_Ed = {N:.1f} kN": "at N_Ed = {N:.1f} kN",
    "{gleichung}, {bei}.": "{gleichung}, {bei}.",
    "Schub aus Querkraft und Torsion": "[Schub:Sg] from [Querkraft:sg] and [Torsion:sg]",
    "Schub aus Querkraft und Torsion im Holz":
        "[Schub:Sg] from [Querkraft:sg] and [Torsion:sg] in the [Holz:sg]",
    "{gleichung}, {was}.": "{gleichung}, {was}.",
    "Beulen": "[Beulen:Sg]",
    "gezogen": "in tension",
    "je": "per",
    "wo sie": "where it carries part of",
    "wo sie entgegen wirkt": "where it acts against it",
    "mitträgt": "too",
    (
        " Liegen unten und oben verschiedene Stähle, hat jeder seine Grenze, und massgebend ist "
        "die gezogene Lage mit dem kleinsten Erfüllungsgrad."):
        (
            " If different steels lie at the bottom and top, each has its own limit, and the "
            "governing one is the layer in tension with the lowest [Erfüllungsgrad:sg]."),
    " – ein Rundrohr der Klasse 4: null": " – a class 4 circular [Rohr:sg]: zero",
    "(25): wie weit Querkraft und Torsion zusammen wachsen dürfen":
        "(25): how far [Querkraft:sg] and [Torsion:sg] may grow together",
    (
        "(29) gilt für doppelsymmetrische Stahlprofile; für diesen Baustahl nennt die Norm keine "
        "Grenze. Verlangt ist darum volle Verdübelung (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "(29) applies to doubly symmetric steel [Profil:pl]; for this [Baustahl:sg] the "
            "[Norm:sg] gives no limit. Full [Verdübelung:sg] is therefore required (by default, "
            "not looked up)."),
    "(50): wie weit die Momente wachsen dürfen": "(50): how far the [Moment:pl] may grow",
    "(51): wie weit die Momente wachsen dürfen – es gilt die günstigere von (50) und (51)":
        "(51): how far the [Moment:pl] may grow – the more favourable of (50) and (51) applies",
    ", am ganzen Querschnitt": ", on the entire [Querschnitt:sg]",
    ", das Blech nur gezogen": ", the [Blech:sg] in tension only",
    ", jede mit ihrer mittleren Spannung": ", each with its mean [Spannung:sg]",
    "Abgeminderter Widerstand um die schwache Achse":
        "Reduced [Widerstand:sg] about the weak [Achse:sg]",
    "Abgeminderter Widerstand um die schwache Achse {w}":
        "Reduced [Widerstand:sg] about the weak [Achse:sg] {w}",
    "Abgeminderter Widerstand um die starke Achse":
        "Reduced [Widerstand:sg] about the strong [Achse:sg]",
    "Abgeminderter Widerstand um die starke Achse {s}":
        "Reduced [Widerstand:sg] about the strong [Achse:sg] {s}",
    "Abgewickelte Länge des Blechs je Rippe": "Developed length of the [Blech:sg] per [Rippe:sg]",
    "Abminderung beim Kippen": "Reduction for [Kippen:sg]",
    "Abminderung beim Knicken": "Reduction for [Knicken:sg]",
    "Abminderung für S420 und S460, x_p/h über {vw.BETA_AB:g}":
        "Reduction for S420 and S460, x_p/h above {vw.BETA_AB:g}",
    "Abminderungsbeiwert für S420 und S460": "Reduction coefficient for S420 and S460",
    "Abminderungsfaktor beim Knicken und Kippen":
        "Reduction factor for [Knicken:sg] and [Kippen:sg]",
    "Abstand der Nulllinie vom gedrückten Rand des Betons":
        "Distance of the [Nulllinie:sg] from the compressed [Rand:sg] of the [Beton:sg]",
    "Abstand der beiden Zustände längs des Bauteils, nach Vorgabe":
        "Distance between the two states along the [Bauteil:sg], by default",
    "Abstand der weitesten Faser vom Schwerpunkt, in {quer}":
        "Distance of the outermost fibre from the [Schwerpunkt:sg], in {quer}",
    "Abstand des gezogenen Rands vom Schwerpunkt":
        "Distance of the [Rand:sg] in tension from the [Schwerpunkt:sg]",
    (
        "Am gezeichneten Querschnitt gilt jeder Knickfall in einer Richtung: der Zugseite, zu der "
        "sich der Stab biegt. Die Nulllinie bleibt dabei parallel zur Achse; das Moment um die "
        "andere Achse, das ein unsymmetrischer Querschnitt weckt, zählt nicht. d reicht vom "
        "gedrückten Rand bis zum entferntesten Stab in Zugrichtung."):
        (
            "On the drawn [Querschnitt:sg], each buckling case acts in one direction: towards the "
            "tension side to which the [Stab:sg] bends. The [Nulllinie:sg] stays parallel to the "
            "[Achse:sg]; the [Moment:sg] about the other [Achse:sg] that an unsymmetrical "
            "[Querschnitt:sg] produces does not count. d extends from the compressed [Rand:sg] to "
            "the farthest bar in the direction of tension."),
    (
        "Am gezeichneten Querschnitt je Richtung: dasselbe Rissmoment wie beim spröden Versagen, "
        "gehalten gegen das Moment, bei dem der erste gezogene Stab seine zulässige Spannung "
        "erreicht. Das Rissmoment gehört dem ungerissenen Bruttoquerschnitt, das Moment der "
        "Bewehrung dem gerissenen – präzise, ohne Normalkraft, mit der Kriechzahl dieses "
        "Nachweises; die gedrückte Bewehrung wirkt mit."):
        (
            "On the drawn [Querschnitt:sg], per direction: the same [Rissmoment:sg] as for brittle"
            " [Bruch:sg], compared with the [Moment:sg] at which the first bar in tension reaches "
            "its permissible [Spannung:sg]. The [Rissmoment:sg] belongs to the uncracked gross "
            "[Querschnitt:sg], the [Moment:sg] of the [Bewehrung:sg] to the cracked one – precise,"
            " without [Normalkraft:sg], with the [Kriechzahl:sg] of this [Nachweis:sg]; the "
            "[Bewehrung:sg] in compression contributes."),
    (
        "Am gezeichneten Querschnitt reisst der ganze Beton, und alle Stäbe teilen sich seine "
        "Risskraft, jeder bis zu seiner zulässigen Spannung."):
        (
            "On the drawn [Querschnitt:sg] [Riss:a] runs through the entire [Beton:sg], and all "
            "bars share its cracking force, each up to its permissible [Spannung:sg]."),
    (
        "Am gezeichneten Querschnitt reisst der ganze Beton, und alle Stäbe zusammen tragen seine "
        "Risskraft, jeder bis zu seinem f_yd."):
        (
            "On the drawn [Querschnitt:sg] [Riss:a] runs through the entire [Beton:sg], and all "
            "bars together carry its cracking force, each up to its f_yd."),
    "An der Grenze: {staebe_stab_ort}": "At the limit: {staebe_stab_ort}",
    "Angenommene Teilung": "Assumed [Teilung:sg]",
    "Ansatz": "Approach",
    "Aufnehmbare Risskraft": "Cracking force that can be resisted",
    "Aufnehmbares Moment der Bewehrung": "[Moment:Sg] that the [Bewehrung:sg] can resist",
    "Ausdehnung des Betons in y": "Extent of the [Beton:sg] in y",
    "Ausdehnung des Betons in z": "Extent of the [Beton:sg] in z",
    "Ausmitte läuft nicht ein → knickt. {grenze}":
        "[Ausmitte:Sg] does not converge → buckles. {grenze}",
    "Ausmitten-Iteration bei N_Ed = {n:.1f} kN":
        "Iteration of the [Ausmitte:sg] at N_Ed = {n:.1f} kN",
    (
        "Ausserhalb der Profile tragen Beton und Betonstahl nichts: die Dübel bleiben ohne "
        "Längsschub."):
        (
            "Outside the [Profil:pl], [Beton:sg] and [Betonstahl:sg] carry nothing: the [Dübel:pl]"
            " remain without [Längsschub:sg]."),
    "Bedingung": "Condition",
    "Bedingung der Duktilität": "[Duktilität:Sg] condition",
    "Bei M + ΔM gibt es keine Gleichgewichtslage mehr: verglichen wird mit M − ΔM.":
        (
            "At M + ΔM there is no longer any [Gleichgewicht:sg] position: the comparison is made "
            "with M − ΔM."),
    (
        "Bei dieser Normalkraft zeigt selbst das grösste Moment, das die Decke mit dieser Zugseite"
        " trägt, in die Gegenrichtung: in Richtung der Einwirkung trägt sie keines. Der Widerstand"
        " ist null."):
        (
            "At this [Normalkraft:sg], even the largest [Moment:sg] that the [Decke:sg] carries "
            "with this tension side points in the opposite direction: in the direction of the "
            "[Einwirkung:sg] it carries none. The [Widerstand:sg] is zero."),
    "Bei negativem Moment zählt das Blech nicht, auch gezogen nicht (5.4.3.2).":
        (
            "Under a negative [Moment:sg] the [Blech:sg] does not count, not even in tension "
            "(5.4.3.2)."),
    (
        "Beide Anteile gelten je Laufmeter, wie die Querkraft selbst; der Hebelarm der inneren "
        "Kräfte ist 0.9 · d. Gesucht wird ganzgradig zwischen α_min und α_max die Neigung mit dem "
        "grössten Widerstand V_Rd = min(V_Rd,s; V_Rd,c). Bei einer Normalzugkraft steilt sich die "
        "Druckdiagonale auf: α_min ist dann mindestens {ALPHA_ZUG}°, und α_max wird notfalls "
        "mitgehoben."):
        (
            "Both parts apply per metre run, like the [Querkraft:sg] itself; the [Hebelarm:sg] of "
            "the inner forces is 0.9 · d. Between α_min and α_max, in whole degrees, the "
            "inclination with the largest [Widerstand:sg] V_Rd = min(V_Rd,s; V_Rd,c) is sought. "
            "Under an axial [Zugkraft:sg] the [Druckdiagonale:sg] becomes steeper: α_min is then "
            "at least {ALPHA_ZUG}°, and α_max is raised with it if necessary."),
    "Beide Lagen fliessen auf Zug": "Both layers yield in tension",
    "Beide Querkräfte zusammen": "Both [Querkraft:pl] combined",
    "Beim I und beim U beult der Steg nicht, solange":
        "For the I and U [Profil:pl], the [Steg:sg] does not buckle as long as",
    "Beiwert beim Kippen": "Coefficient for [Kippen:sg]",
    "Beiwert beim Knicken": "Coefficient for [Knicken:sg]",
    "Beiwert der Bemessungswerte": "Coefficient for the [Bemessungswert:pl]",
    "Beiwert der Einwirkungsdauer": "Coefficient for the duration of the [Einwirkung:sg]",
    "Beiwert der Geradheit": "Straightness coefficient",
    "Beiwert der Grenzschlankheiten, f_y in N/mm²":
        "Coefficient for the [Schlankheit:sg] limits, f_y in N/mm²",
    "Beiwert der Interaktion": "Interaction coefficient",
    "Beiwert der Momentenverteilung": "Coefficient for the [Moment:sg] distribution",
    "Beiwert der Momentenverteilung beim Kippen":
        "Coefficient for the [Moment:sg] distribution for [Kippen:sg]",
    "Beiwert der Momentenverteilung um {achse}":
        "Coefficient for the [Moment:sg] distribution about {achse}",
    "Beiwert eingegeben: k = {beiwert:.2f} statt der Vorgabe {BEIWERT:.2f}.":
        "Coefficient entered: k = {beiwert:.2f} instead of the default {BEIWERT:.2f}.",
    "Beiwert für d_p bis {bd.D_P_BIS:g} mm": "Coefficient for d_p up to {bd.D_P_BIS:g} mm",
    "Beiwert für die Höhe in Biegerichtung":
        "Coefficient for the depth in the direction of [Biegung:sg]",
    "Beiwert für die Plattendicke": "Coefficient for the [Platte:sg] thickness",
    "Beiwert für die rissaktive Dicke, {stoff.name}":
        "Coefficient for the thickness active in cracking, {stoff.name}",
    "Beiwert k aus Versuchen": "Coefficient k from tests",
    "Beiwert m aus Versuchen": "Coefficient m from tests",
    "Bemessungssteifigkeit um {a}": "[Bemessungswert:Sg] of the [Steifigkeit:sg] about {a}",
    "Berücksichtigte Bewehrungslagen": "[Bewehrungslage:Pl] considered",
    "Beton und Betonstahl ausserhalb der Profile bei voller Verdübelung, zusammen gedrückt":
        (
            "[Beton:Sg] and [Betonstahl:sg] outside the [Profil:pl] with full [Verdübelung:sg], "
            "together in compression"),
    "Beton und Betonstahl ausserhalb der Profile bei voller Verdübelung, zusammen gezogen":
        (
            "[Beton:Sg] and [Betonstahl:sg] outside the [Profil:pl] with full [Verdübelung:sg], "
            "together in tension"),
    (
        "Beton und Betonstahl ausserhalb der Profile tragen zusammen nur diese Kraft, {stahl} den "
        "Rest von N_Ed; jeder Teil hat seine eigene Nulllinie, beide mit derselben Zugrichtung."):
        (
            "Outside the [Profil:pl], [Beton:sg] and [Betonstahl:sg] together carry only this "
            "force, {stahl} the rest of N_Ed; each part has its own [Nulllinie:sg], both with the "
            "same direction of tension."),
    "Beton über den Rippen": "[Beton:Sg] above the [Rippe:pl]",
    "Beton, Resultierende": "[Beton:Sg], resultant",
    "Betonfläche bis 250 mm vom Rand, {stoff.name}":
        "[Beton:Sg] area up to 250 mm from the [Rand:sg], {stoff.name}",
    "Betonfläche {stoff.name}": "[Beton:Sg] area {stoff.name}",
    "Bewehrungsquerschnitt der zusammengefassten Lage": "[Bewehrung:Sg] area of the combined layer",
    "Bezogene Druckzonenhöhe bei reiner Biegung":
        "Relative [Druckzonenhöhe:sg] in pure [Biegung:sg]",
    "Bezogene Schlankheit": "Relative [Schlankheit:sg]",
    "Bezugsgrösse der Normalkraft": "Reference value of the [Normalkraft:sg]",
    "Bezugsgrösse des Moments": "Reference value of the [Moment:sg]",
    "Biegespannung um {a}": "[Biegung:Sg] [Spannung:sg] about {a}",
    "Biegespannung um {a}, an der weitesten Faser":
        "[Biegung:Sg] [Spannung:sg] about {a}, at the outermost fibre",
    "Biegewiderstand bei N = 0 in dieser Richtung":
        "[Biegewiderstand:Sg] at N = 0 in this direction",
    "Biegewiderstand bis zum ersten Fliessen": "[Biegewiderstand:Sg] up to first yield",
    "Biegewiderstand des Brettschichtholzes": "[Biegewiderstand:Sg] of glued laminated [Holz:sg]",
    "Biegewiderstand des Querschnitts": "[Biegewiderstand:Sg] of the [Querschnitt:sg]",
    "Biegewiderstand eines Holzquerschnitts":
        "[Biegewiderstand:Sg] of a [Holz:sg] [Querschnitt:sg]",
    "Biegewiderstand gegen Rissmoment": "[Biegewiderstand:Sg] against [Rissmoment:sg]",
    "Biegewiderstand, {seite}": "[Biegewiderstand:Sg], {seite}",
    "Biegung um {a}": "[Biegung:Sg] about {a}",
    "Biegung und Druck": "[Biegung:Sg] and compression",
    "Biegung und Druck im Holz": "[Biegung:Sg] and compression in [Holz:sg]",
    "Biegung und Zug": "[Biegung:Sg] and tension",
    "Biegung und Zug im Holz": "[Biegung:Sg] and tension in [Holz:sg]",
    (
        "Bis zum Momentennullpunkt tragen die N Dübel eines Lastfalls N · P_Rd. Ist das weniger "
        "als die Kraft, die Beton und Betonstahl ausserhalb der Profile bei voller Verdübelung "
        "zusammen haben, rechnet der Fall mit Teilverdübelung (6.1.1.6): sie tragen dann nur N · "
        "P_Rd, und Stahl und Beton haben je ihre eigene Nulllinie. Am Momentennullpunkt trägt der "
        "Beton nichts (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "Up to the point of zero [Moment:sg], the N [Dübel:pl] of [Lastfall:a] carry N · P_Rd."
            " If that is less than the force that [Beton:sg] and [Betonstahl:sg] outside the "
            "[Profil:pl] have together with full [Verdübelung:sg], the case is calculated with "
            "partial [Verdübelung:sg] (6.1.1.6): they then carry only N · P_Rd, and steel and "
            "[Beton:sg] each have their own [Nulllinie:sg]. At the point of zero [Moment:sg] the "
            "[Beton:sg] carries nothing (by default, not looked up)."),
    "Bleche bei Biegung, {seite.beschriftung}":
        "[Blech:Pl] under [Biegung:sg], {seite.beschriftung}",
    "Bleche bei Druck": "[Blech:Pl] under compression",
    "Bleche im Fall": "[Blech:Pl] in the case",
    "Bleche im Lastfall": "[Blech:Pl] in the [Lastfall:sg]",
    "Bleche im Lastfall, mit Teilverdübelung":
        "[Blech:Pl] in the [Lastfall:sg], with partial [Verdübelung:sg]",
    "Breite der Decke, n · b_s": "Width of the [Decke:sg], n · b_s",
    "Breite des Holzes auf dem Schnitt": "Width of the [Holz:sg] at the [Schnitt:sg]",
    "Breite des Profils": "Width of the [Profil:sg]",
    "Breite des Rechtecks": "Width of the rectangle",
    "Breite einer Rippe oben": "Width of [Rippe:a] at the top",
    "Breite einer Rippe unten": "Width of [Rippe:a] at the bottom",
    (
        "Bruchzustand: Zugrichtung n = ({n[0]:.3f}; {n[1]:.3f}), {richtung:.1f}° gegen die "
        "y-Achse. {lage}"):
        (
            "[Bruch:Sg] state: direction of tension n = ({n[0]:.3f}; {n[1]:.3f}), {richtung:.1f}° "
            "to the y-[Achse:sg]. {lage}"),
    "Bügel in y als Stabzahl → kein Widerstand in y. Für y: Teilung in mm.":
        (
            "[Bügel:Pl] in y given as a number of bars → no [Widerstand:sg] in y. For y: "
            "[Teilung:sg] in mm."),
    "Das Blech aus seinen Massen": "The [Blech:sg] from its dimensions",
    (
        "Das Blech ist gleich dick, seine Fläche gleichmässig über die Abwicklung verteilt; Sicken"
        " und Ausrundungen zählen nicht (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "The [Blech:sg] has a uniform thickness, its area evenly distributed over the "
            "developed length; embossments and fillets do not count (by default, not looked up)."),
    "Das Blech je Rippe: Steg, Abwicklung, Dicke und Schwerpunkt":
        (
            "The [Blech:sg] per [Rippe:sg]: [Steg:sg], developed length, thickness and "
            "[Schwerpunkt:sg]"),
    (
        "Das Integral über den Beton wird als Summe über {fasern} Fasern gleicher Dicke gebildet, "
        "jede mit der Spannung in ihrer Mitte; der Stahl kommt Lage für Lage dazu, und die von ihm"
        " verdrängte Betonfläche wird abgezogen, damit dieselbe Fläche nicht zweimal zählt."):
        (
            "The integral over the [Beton:sg] is formed as a sum over {fasern} fibres of equal "
            "thickness, each with the [Spannung:sg] at its middle; the steel is added layer by "
            "layer, and the [Beton:sg] area it displaces is subtracted so that the same area does "
            "not count twice."),
    (
        "Das Integral über den Beton wird als Summe über {fasern} Fasern gleicher Dicke gebildet; "
        "der Stahl kommt Lage für Lage dazu. Wie in der Handrechnung zählt der Beton auch dort, wo"
        " der Stahl liegt."):
        (
            "The integral over the [Beton:sg] is formed as a sum over {fasern} fibres of equal "
            "thickness; the steel is added layer by layer. As in the [Handrechnung:sg], the "
            "[Beton:sg] also counts where the steel lies."),
    (
        "Das Kriechen weicht den Beton auf: E_c,eff = E_cm/(1+φ), und die Wertigkeit ist "
        "E_s/E_c,eff. Ein grösseres φ senkt damit den Hebelarm und liegt auf der sicheren Seite."):
        (
            "[Kriechen:Sg] softens the [Beton:sg]: E_c,eff = E_cm/(1+φ), and the modular ratio is "
            "E_s/E_c,eff. A larger φ thus lowers the [Hebelarm:sg] and is on the safe side."),
    "Das Moment ändert sich über Δx um": "Over Δx the [Moment:sg] changes by",
    "Das Profil allein: A_a f_yd": "The [Profil:sg] alone: A_a f_yd",
    (
        "Das Rissmoment gilt für den ungerissenen Bruttoquerschnitt – den Zustand vor dem Riss. "
        "Der Widerstand dagegen wird am gerissenen Querschnitt bestimmt, also für den Augenblick "
        "danach. Dass zwei verschiedene Querschnitte auftreten, ist genau die Frage: reicht die "
        "Bewehrung für das, was der Beton abgibt?"):
        (
            "The [Rissmoment:sg] applies to the uncracked gross [Querschnitt:sg] – the state "
            "before the [Riss:sg]. The [Widerstand:sg], by contrast, is determined on the cracked "
            "[Querschnitt:sg], that is for the instant just after. That two different "
            "[Querschnitt:pl] appear is precisely the question: is the [Bewehrung:sg] enough for "
            "what the [Beton:sg] releases?"),
    (
        "Das Suchfenster bleibt dabei innerhalb der Grenzdehnungen der Gesetze: der Beton an den "
        "Rändern bis {eps_c2d:.1f} ‰ und, ist der ganze Querschnitt gedrückt, im Punkt C bis "
        "ε_c1d; jeder Stahl an seiner Lage bis zu seiner Bruchdehnung ε_ud. Jenseits davon geben "
        "die Werkstoffgesetze null zurück, die Kraft wäre nicht mehr monoton, und die Suche liefe "
        "auf eine beliebige Stelle zu. Passt zu einer Krümmung kein Fenster mehr, gibt es keine "
        "Gleichgewichtslage – dann sagt der Nachweis das und rät nicht."):
        (
            "The search window stays within the limiting [Dehnung:pl] of the laws: the [Beton:sg] "
            "at the [Rand:pl] up to {eps_c2d:.1f} ‰ and, if the whole [Querschnitt:sg] is in "
            "compression, at point C up to ε_c1d; each steel at its layer up to its "
            "[Bruchdehnung:sg] ε_ud. Beyond that the [Werkstoffgesetz:pl] return zero, the force "
            "would no longer be monotonic, and the search would run towards an arbitrary point. If"
            " no window fits [Krümmung:a] any more, there is no [Gleichgewicht:sg] position – then"
            " the [Nachweis:sg] says so and does not guess."),
    "Das Verfahren": "The [Verfahren:sg]",
    "Dasselbe bei N_Ed: {_nulllinie_b_lage}": "The same at N_Ed: {_nulllinie_b_lage}",
    "Dasselbe für die Imperfektion, mit ω = 1": "The same for the imperfection, with ω = 1",
    "Dasselbe mit γ = 1, für die Schlankheit: Σ f_k A":
        "The same with γ = 1, for the [Schlankheit:sg]: Σ f_k A",
    "Dehnung der Zugbewehrung": "[Dehnung:Sg] of the [Zugbewehrung:sg]",
    "Dehnungsebene": "[Dehnung:Sg] plane",
    "Dehnungsebene und innere Kräfte": "[Dehnung:Sg] plane and inner forces",
    "Dekompressionsmoment": "Decompression [Moment:sg]",
    "Dekompressionsmoment und Dehnung": "Decompression [Moment:sg] and [Dehnung:sg]",
    (
        "Der Abstand a gilt im gleichwertigen Einfeld, wie eingegeben (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "The distance a applies in the equivalent single [Feld:sg], as entered (by default, "
            "not looked up)."),
    (
        "Der Beiwert k der Grenze muss grösser als null und höchstens {HOECHSTENS:g} sein, "
        "angegeben ist {beiwert:g}."):
        (
            "The coefficient k of the limit must be greater than zero and at most {HOECHSTENS:g}; "
            "{beiwert:g} was given."),
    (
        "Der Beton ist in {self.streifen} Fasern über die Höhe geteilt{mittel}, die Bewehrung "
        "zählt Lage für Lage, und an ihrer Stelle zählt der Stahl statt des Betons – auch die "
        "gedrückte Bewehrung wirkt mit. Den Widerstand bei einer Einwirkung sucht die Rechnung auf"
        " dem Rand selbst, zwischen zwei benachbarten Ebenen; was dort gilt, zeigt bei jeder "
        "Kombination die Probe."):
        (
            "The [Beton:sg] is divided into {self.streifen} fibres over the depth{mittel}, the "
            "[Bewehrung:sg] counts layer by layer, and in its place the steel counts instead of "
            "the [Beton:sg] – the [Bewehrung:sg] in compression also contributes. The "
            "[Berechnung:sg] seeks the [Widerstand:sg] for [Einwirkung:a] on the boundary itself, "
            "between two neighbouring planes; what applies there is shown by the check for each "
            "combination."),
    (
        "Der Beton trägt keinen Zug; die Fläche des Betons ist ohne das, was Stahl und Stäbe in "
        "ihm einnehmen."):
        (
            "The [Beton:sg] carries no tension; the [Beton:sg] area excludes what steel and bars "
            "occupy in it."),
    (
        "Der Betonstahl hat ρ_s = {s_rho_s:.1f} % der Betonfläche und zählt mit höchstens "
        "{vs_bewehrung_bis:g} % ({vs.REFERENZ_BEWEHRUNG}): mit dem Anteil {s.anteil_s:.3f}, in "
        "N_pl, M_pl und EI."):
        (
            "The [Betonstahl:sg] has ρ_s = {s_rho_s:.1f} % of the [Beton:sg] area and counts with "
            "at most {vs_bewehrung_bis:g} % ({vs.REFERENZ_BEWEHRUNG}): with the share "
            "{s.anteil_s:.3f}, in N_pl, M_pl and EI."),
    (
        "Der Bruchzustand: jede Dehnungsebene, bei der ein Werkstoff an seiner Grenze steht und "
        "keiner darüber. Der Beton wird an seinem gedrücktesten Punkt bis -ε_c2d gestaucht, ganz "
        "gedrückt am C-Punkt bis -ε_c1d; die Bewehrung bis ±ε_ud. Gesucht wird die Ebene mit N = "
        "N_Ed, deren Moment in die Richtung der Einwirkung zeigt. Nachgewiesen wird nicht die "
        "Suche, sondern ihre Probe: die Kräfte jedes Teils und ihre Summen."):
        (
            "The [Bruch:sg] state: every [Dehnung:sg] plane at which one [Werkstoff:sg] is at its "
            "limit and none beyond it. The [Beton:sg] is shortened at its most compressed point "
            "down to -ε_c2d, when entirely in compression at point C down to -ε_c1d; the "
            "[Bewehrung:sg] up to ±ε_ud. The plane sought has N = N_Ed and [Moment:a] pointing in "
            "the direction of the [Einwirkung:sg]. What is verified is not the search but its "
            "check: the forces of each part and their sums."),
    (
        "Der Druckgurt ohne Ausrundungen, die gedrückte Steghöhe die Hälfte der Höhe zwischen den "
        "Flanschen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The compression [Flansch:sg] without fillets, the compressed [Steg:sg] depth half the"
            " depth between the [Flansch:pl] – by default, not looked up."),
    (
        "Der Druckgurt ohne Ausrundungen, die gedrückte Steghöhe die Hälfte der Höhe zwischen den "
        "Flanschen; im Rechteckrohr beide Stege – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The compression [Flansch:sg] without fillets, the compressed [Steg:sg] depth half the"
            " depth between the [Flansch:pl]; in the rectangular [Rohr:sg] both [Steg:pl] – by "
            "default, not looked up."),
    "Der Duktilitätsnachweis braucht mindestens eine Lage.":
        "The [Duktilität:sg] [Nachweis:sg] needs at least one layer.",
    (
        "Der Erfüllungsgrad ist ein Verhältnis von Normalkräften: N_Rd ist die grösste Druckkraft,"
        " unter der der Stab noch steht. Über Momente zu vergleichen ginge nur, solange es ein "
        "Gleichgewicht gibt – beim Knicken ist gerade das der Fall, der fehlt."):
        (
            "The [Erfüllungsgrad:sg] is a ratio of [Normalkraft:pl]: N_Rd is the largest "
            "[Druckkraft:sg] under which the [Stab:sg] still stands. Comparing via [Moment:pl] "
            "would only be possible as long as there is [Gleichgewicht:sg] – with [Knicken:sg] "
            "that is exactly what is missing."),
    "Der Knicknachweis braucht mindestens einen Fall.":
        "The [Knicken:sg] [Nachweis:sg] needs at least one case.",
    (
        "Der Momentenwiderstand bei einer Druckkraft ist der Bruchzustand des Querschnitts in "
        "Biegerichtung, mit den Gesetzen des Widerstands – wie in der Tragsicherheit, mit der "
        "Nulllinie parallel zur Achse."):
        (
            "The resisting [Moment:sg] under [Druckkraft:a] is the [Bruch:sg] state of the "
            "[Querschnitt:sg] in the direction of [Biegung:sg], with the laws of the "
            "[Widerstand:sg] – as in the [Tragsicherheit:sg], with the [Nulllinie:sg] parallel to "
            "the [Achse:sg]."),
    (
        "Der Querschnitt bleibt eben (Bernoulli). Die Dehnung hängt nur vom Abstand v in "
        "Zugrichtung n ab, gemessen ab dem Schwerpunkt; die Nulllinie steht senkrecht zu n und "
        "darf schräg liegen. Zu jeder Dehnungsebene ergeben sich N, M_y und M_z durch Integration "
        "über die Fläche – als Summe über Streifen quer zu n, deren Grenzen auf jede Polygonecke "
        "fallen, und Stab für Stab."):
        (
            "The [Querschnitt:sg] remains plane (Bernoulli). The [Dehnung:sg] depends only on the "
            "distance v in the direction of tension n, measured from the [Schwerpunkt:sg]; the "
            "[Nulllinie:sg] is perpendicular to n and may be inclined. For each [Dehnung:sg] "
            "plane, N, M_y and M_z follow by integration over the area – as a sum over strips "
            "across n whose boundaries fall on every polygon [Ecke:sg], and bar by bar."),
    (
        "Der Querschnitt bleibt eben (Bernoulli). Zu jeder Dehnungsebene ergeben sich Normalkraft "
        "und Moment aus den Spannungen über die Höhe; Zug ist positiv, das Moment bezieht sich auf"
        " die halbe Querschnittshöhe. Die Resistenzlinie ist der Rand aller zulässigen Ebenen: an "
        "ihm erreicht der Stahl ε_ud, der Beton am gedrückten Rand −ε_c2d oder, wenn der ganze "
        "Querschnitt gedrückt ist, im Punkt C −ε_c1d."):
        (
            "The [Querschnitt:sg] remains plane (Bernoulli). For each [Dehnung:sg] plane, "
            "[Normalkraft:sg] and [Moment:sg] follow from the [Spannung:pl] over the depth; "
            "tension is positive, the [Moment:sg] refers to half the depth of the "
            "[Querschnitt:sg]. The interaction curve is the boundary of all admissible planes: on "
            "it the steel reaches ε_ud, the [Beton:sg] at the compressed [Rand:sg] −ε_c2d or, if "
            "the whole [Querschnitt:sg] is in compression, at point C −ε_c1d."),
    (
        "Der Querschnitt ist ein {stab.profil.name}: daraus kommen die Knickspannungskurven, die "
        "nicht gewählt sind, und der Druckgurt."):
        (
            "The [Querschnitt:sg] is a {stab.profil.name}: from it come the buckling curves that "
            "are not selected, and the compression [Flansch:sg]."),
    (
        "Der Stab hat den gezeichneten Querschnitt. Je Achse für sich: wo er gedrückt ist und eine"
        " Knicklänge hat, mindert k_c die Druckfestigkeit; um die starke Achse, wo ein Moment über"
        " eine Kipplänge wirkt, mindert k_m die Biegefestigkeit. Dann (37) mit Druck, (38) ohne. "
        "Die Normalkraft bleibt, die Momente wachsen um λ, bis die Gleichung aufgeht."):
        (
            "The [Stab:sg] has the drawn [Querschnitt:sg]. For each [Achse:sg] separately: where "
            "it is in compression and has [Knicklänge:a], k_c reduces the [Druckfestigkeit:sg]; "
            "about the strong [Achse:sg], where [Moment:a] acts over [Kipplänge:a], k_m reduces "
            "the [Biegung:sg] strength. Then (37) with compression, (38) without. The "
            "[Normalkraft:sg] stays, the [Moment:pl] grow by λ until the equation is satisfied."),
    (
        "Der Stab hat den gezeichneten Querschnitt. Je Fall zuerst die Klasse bei N_Ed und den "
        "Momenten 1. Ordnung, dann die Widerstände nach ihr: plastisch in den Klassen 1 und 2, "
        "elastisch in Klasse 3, am wirksamen Querschnitt in Klasse 4. Je Achse das Knicken nach "
        "der Knickspannungskurve, um die starke Achse das Kippen, dann das Zusammenwirken. Die "
        "Normalkraft bleibt, die Momente wachsen, bis die Gleichung aufgeht."):
        (
            "The [Stab:sg] has the drawn [Querschnitt:sg]. For each case, first the class at N_Ed "
            "and the first-order [Moment:pl], then the [Widerstand:pl] according to it: plastic in"
            " classes 1 and 2, elastic in class 3, on the effective [Querschnitt:sg] in class 4. "
            "For each [Achse:sg], [Knicken:sg] according to the buckling curve, about the strong "
            "[Achse:sg] [Kippen:sg], then the interaction. The [Normalkraft:sg] stays, the "
            "[Moment:pl] grow until the equation is satisfied."),
    "Der Verformungsnachweis braucht mindestens einen Fall.":
        "The [Verformung:sg] [Nachweis:sg] needs at least one case.",
    "Der Widerstand steht darum auf null.": "The [Widerstand:sg] is therefore set to zero.",
    (
        "Der gerissene Querschnitt braucht Bewehrung, Breite und statische Höhe; ohne sie gibt es "
        "keine Nulllinie."):
        (
            "The cracked [Querschnitt:sg] needs [Bewehrung:sg], width and [statische Höhe:sg]; "
            "without them there is no [Nulllinie:sg]."),
    "Der kleinere Knickwiderstand": "The smaller [Knicken:sg] [Widerstand:sg]",
    "Dicke der Decke": "Thickness of the [Decke:sg]",
    "Dicke des Blechs": "Thickness of the [Blech:sg]",
    "Dicke des Flanschs": "Thickness of the [Flansch:sg]",
    "Dickster Stab der Lage": "Thickest bar of the layer",
    "Dickster Stab der Tragrichtung": "Thickest bar in the carrying direction",
    (
        "Die Ausmitten-Iteration darüber steht dagegen vollständig da, Durchlauf für Durchlauf: "
        "sie ist das Verfahren selbst, und dass sie einläuft, ist die Aussage des Nachweises."):
        (
            "The iteration of the [Ausmitte:sg] above it, by contrast, is shown in full, pass by "
            "pass: it is the [Verfahren:sg] itself, and that it converges is the statement of the "
            "[Nachweis:sg]."),
    (
        "Die Bemessungswerte der Tabellen 6 und 7 gelten für Feuchteklasse 1 und ohne stossartige "
        "Einwirkung"):
        (
            "The [Bemessungswert:pl] of Tables 6 and 7 apply to [Feuchteklasse:sg] 1 and without "
            "impact [Einwirkung:sg]"),
    (
        "Die Betondruckspannung verläuft dreieckig – null in der Nulllinie, am grössten an der "
        "gedrückten Kante. Ihre Resultierende liegt deshalb bei x/3 von dieser Kante."):
        (
            "The [Beton:sg] compressive [Spannung:sg] is triangular – zero at the [Nulllinie:sg], "
            "largest at the compressed [Kante:sg]. Its resultant therefore lies at x/3 from this "
            "[Kante:sg]."),
    "Die Dehnung ist gleichmässig – keine Nulllinie.":
        "The [Dehnung:sg] is uniform – no [Nulllinie:sg].",
    (
        "Die Dehnung wächst linear in Zugrichtung, ε = ε_m + χ·v mit v ab dem Schwerpunkt. Zu "
        "jeder Druckkraft und jedem Moment finden zwei geschachtelte Suchen ε_m und χ, wie bei der"
        " Platte. Die Ausmitten-Iteration darüber steht vollständig da, Durchlauf für Durchlauf: "
        "sie ist das Verfahren selbst, und dass sie einläuft, ist die Aussage des Nachweises."):
        (
            "The [Dehnung:sg] grows linearly in the direction of tension, ε = ε_m + χ·v with v "
            "from the [Schwerpunkt:sg]. For each [Druckkraft:sg] and each [Moment:sg], two nested "
            "searches find ε_m and χ, as for the [Platte:sg]. The iteration of the [Ausmitte:sg] "
            "above it is shown in full, pass by pass: it is the [Verfahren:sg] itself, and that it"
            " converges is the statement of the [Nachweis:sg]."),
    (
        "Die Dehnungsebene wird gesucht, nicht hergeleitet. Eine ebene Dehnungsverteilung hat zwei"
        " Unbekannte – die Dehnung in der Mittelebene ε_m und die Krümmung χ – und ihnen stehen "
        "zwei Gleichgewichtsbedingungen gegenüber: N und M. Geschlossen auflösen lässt sich das "
        "nicht, weil die Werkstoffgesetze nichtlinear sind."):
        (
            "The [Dehnung:sg] plane is sought, not derived. A plane [Dehnung:sg] distribution has "
            "two unknowns – the [Dehnung:sg] at the mid-plane ε_m and the [Krümmung:sg] χ – and "
            "they are matched by two conditions of [Gleichgewicht:sg]: N and M. This cannot be "
            "solved in closed form, because the [Werkstoffgesetz:pl] are non-linear."),
    (
        "Die Druckzone muss klein bleiben, damit der Stahl lange fliesst, bevor der Beton versagt:"
        " dann lassen sich Schnittgrössen umlagern. Gerechnet wird die Druckzonenhöhe bei reiner "
        "Biegung, je Lage einzeln, mit dem Spannungsblock und ohne Druckbewehrung."):
        (
            "The [Druckzone:sg] must stay small so that the steel yields for a long time before "
            "the [Beton:sg] fails: then [Schnittgrösse:pl] can be redistributed. The "
            "[Druckzonenhöhe:sg] is calculated in pure [Biegung:sg], for each layer separately, "
            "with the [Spannungsblock:sg] and without compression [Bewehrung:sg]."),
    "Die Eingabe '{b.name}' steht einmal als {vorhanden_b_name} und einmal als {b.wert_id} da.":
        "The [Eingabe:sg] “{b.name}” appears once as {vorhanden_b_name} and once as {b.wert_id}.",
    "Die Fläche des Betons ist ohne die Stäbe in ihm; das Blech liegt an seinem Rand.":
        "The [Beton:sg] area excludes the bars in it; the [Blech:sg] lies at its [Rand:sg].",
    (
        "Die Grenze hängt an der Fliessgrenze: mit der Vorgabe k = 0.35 ist sie bei B500 0.35, bei"
        " B700B 0.25. Ohne Nachweis des Verformungsvermögens gilt sie nur mit einem Stahl der "
        "Duktilitätsklasse B oder C und mit Beton bis C50/60. Mehr als k = {HOECHSTENS:g} lässt "
        "das Werkzeug nicht zu, darüber rät 4.1.4.2.6 ab."):
        (
            "The limit depends on the [Fliessgrenze:sg]: with the default k = 0.35 it is 0.35 for "
            "B500 and 0.25 for B700B. Without [Nachweis:a] of the [Verformungsvermögen:sg] it "
            "applies only with a steel of [Duktilität:sg] class B or C and with [Beton:sg] up to "
            "C50/60. The tool does not allow more than k = {HOECHSTENS:g}; 4.1.4.2.6 advises "
            "against going beyond it."),
    (
        "Die Grenze nach Gl. (102) gilt für den Augenblick, in dem der Riss entsteht. Liegt die "
        "quasi-ständige Beanspruchung darüber – bei einer Platte im Feld der Regelfall –, hält die"
        " Bewehrung die verlangte Rissbreite nach Tabelle 17, Fussnote 1 nur mit mehr Stahl ein, "
        "als die Formel verlangt; wie viel, sagt die Norm nicht. Das Werkzeug prüft das nicht."):
        (
            "The limit according to Eq. (102) applies to the instant at which the [Riss:sg] forms."
            " If the quasi-permanent loading lies above it – the usual case for [Platte:a] in the "
            "[Feld:sg] –, the [Bewehrung:sg] only keeps to the required [Rissbreite:sg] according "
            "to Table 17, footnote 1 with more steel than the formula requires; how much, the "
            "[Norm:sg] does not say. The tool does not check this."),
    (
        "Die Normalkraft liegt jenseits dessen, was der Querschnitt ganz gezogen oder ganz "
        "gedrückt aufnimmt – es gibt keinen Zustand mit diesem N."):
        (
            "The [Normalkraft:sg] lies beyond what the [Querschnitt:sg] resists entirely in "
            "tension or entirely in compression – there is no state with this N."),
    (
        "Die Normalkraft liegt jenseits dessen, was der Querschnitt gleichmässig gedehnt aufnimmt "
        "– es gibt keinen Bruchzustand mit diesem N."):
        (
            "The [Normalkraft:sg] lies beyond what the [Querschnitt:sg] resists under uniform "
            "[Dehnung:sg] – there is no [Bruch:sg] state with this N."),
    (
        "Die Nulllinie steht senkrecht zur Zugrichtung, {abstand:.1f} mm auf der Druckseite des "
        "Schwerpunkts."):
        (
            "The [Nulllinie:sg] is perpendicular to the direction of tension, {abstand:.1f} mm on "
            "the compression side of the [Schwerpunkt:sg]."),
    (
        "Die Nulllinie steht senkrecht zur Zugrichtung, {abstand:.1f} mm auf der Zugseite des "
        "Schwerpunkts."):
        (
            "The [Nulllinie:sg] is perpendicular to the direction of tension, {abstand:.1f} mm on "
            "the tension side of the [Schwerpunkt:sg]."),
    (
        "Die Spannglieder mit Vordehnung drücken den Beton schon ohne Last, je mit ihrer Kraft "
        "nach allen Verlusten an ihrer Stelle: am Bruttoquerschnitt eine Normalkraft und ein "
        "Moment. Ihre Spannung an der Ecke, die reisst, kommt zu der aus der Einwirkung."):
        (
            "The prestrained [Spannglied:pl] already compress the [Beton:sg] without [Last:sg], "
            "each with its force after all losses at its location: on the gross [Querschnitt:sg] "
            "[Normalkraft:a] and [Moment:a]. The [Spannung:sg] they cause at the [Ecke:sg] where "
            "the [Riss:sg] forms is added to that from the [Einwirkung:sg]."),
    "Die Spannungen gelten mit der Nulllinie parallel zu y oder z und sind darum nur genähert.":
        (
            "The [Spannung:pl] apply with the [Nulllinie:sg] parallel to y or z and are therefore "
            "only approximate."),
    (
        "Die Stütze hat den gezeichneten Querschnitt und ist an ihren Enden seitlich "
        "unverschieblich gehalten. Vorweg der Querschnitt: seine Art nach Tabelle 7, was 5.3.1 und"
        " 5.3.2 von ihm verlangen und was er plastisch trägt. Je Fall knickt die Achse ohne Moment"
        " nach (15): die Normalkraft gegen χ_K N_pl,Rd. Um die Achse mit Moment wächst es nach "
        "(24), dazu kommt die Ersatzimperfektion der Tabelle 7; (25) hält das Moment 2. Ordnung "
        "gegen μ_d M_pl,Rd aus rechteckigen Spannungsblöcken. Zweiachsig zählen beide Achsen "
        "linear zusammen."):
        (
            "The [Stütze:sg] has the drawn [Querschnitt:sg] and is held laterally immovable at its"
            " ends. First the [Querschnitt:sg]: its type according to Table 7, what 5.3.1 and "
            "5.3.2 require of it and what it carries plastically. For each case, [Knicken:sg] "
            "about the [Achse:sg] without [Moment:sg] follows (15): the [Normalkraft:sg] against "
            "χ_K N_pl,Rd. About the [Achse:sg] with [Moment:sg], the [Moment:sg] grows according "
            "to (24), plus the [Ersatzimperfektion:sg] of Table 7; (25) holds the second-order "
            "[Moment:sg] against μ_d M_pl,Rd from [Spannungsblock:pl]. Biaxially, both [Achse:pl] "
            "add up linearly."),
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
            "The [Verformung:sg] is calculated precisely, with the parabola and with the "
            "[Bemessungswert:sg] of the [Elastizitätsmodul:sg] E_cd = E_cm/γ_cE: for compressed "
            "[Stab:pl] with second-order effects, SIA 262:2025, 4.2.1.17 gives γ_cE = 1.2 as the "
            "usual value. The chapter chooses the [Kriechzahl:sg] and the values. [Kriechen:Sg] "
            "softens the [Beton:sg]: it deforms more, the second-order [Ausmitte:sg] grows, and "
            "the [Stab:sg] buckles earlier – φ = 0 would then be on the unsafe side. In the range "
            "of service [Last:pl] the parabola hardly differs from the linear law, near the "
            "ultimate [Last:sg] considerably, and it is exactly there that it is decided whether a"
            " position of [Gleichgewicht:sg] still exists. The [Spannungsblock:sg] is not "
            "available here: with it, every [Krümmung:sg] on flat portions would carry the same "
            "[Moment:sg], and the [Ausmitte:sg] would not be unique."),
    "Die Widerstände gelten mit der Nulllinie parallel zu y oder z und sind darum nur genähert.":
        (
            "The [Widerstand:pl] apply with the [Nulllinie:sg] parallel to y or z and are "
            "therefore only approximate."),
    "Die beiden Dehnungsebenen – ε_m im Schwerpunkt, χ positiv mit Zug unten":
        (
            "The two [Dehnung:sg] planes – ε_m at the [Schwerpunkt:sg], χ positive with tension at"
            " the bottom"),
    (
        "Die grösste Kraft im Glied: mit Verbund bis zur Fliessgrenze, ohne Verbund die nach dem "
        "Spannen"):
        (
            "The largest force in the [Spannglied:sg]: with [Verbund:sg] up to the "
            "[Fliessgrenze:sg], without [Verbund:sg] the force after stressing"),
    (
        "Dieselbe Wahl wie die Tragsicherheit: der Momentenwiderstand bei der Druckkraft kommt aus"
        " deren Resistenzlinie."):
        (
            "The same choice as the [Tragsicherheit:sg]: the resisting [Moment:sg] at the "
            "[Druckkraft:sg] comes from its interaction curve."),
    (
        "Doppelsymmetrisch heisst: je Werkstoff liegt der Schwerpunkt höchstens "
        "{vs.SYMMETRIE_VERSATZ:g} mm neben der Mitte des Profils, und |I_yz| erreicht höchstens "
        "{vs_symmetrie_i_yz:g} % von √(I_y I_z). Die Theorie 2. Ordnung gilt immer, auch wo (21) "
        "sie erliesse; die Imperfektion wächst mit ω = 1 und wirkt zweiachsig in beiden Achsen "
        "zugleich. μ_d höchstens 1: ob das Moment aus der Normalkraft selbst entsteht, weiss das "
        "Werkzeug nicht. Zweiachsig gilt die Grenze von (25) für die Summe – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "Doubly symmetric means: for each [Werkstoff:sg] the [Schwerpunkt:sg] lies at most "
            "{vs.SYMMETRIE_VERSATZ:g} mm from the middle of the [Profil:sg], and |I_yz| reaches at"
            " most {vs_symmetrie_i_yz:g} % of √(I_y I_z). Second-order theory always applies, even"
            " where (21) would waive it; the imperfection grows with ω = 1 and acts biaxially in "
            "both [Achse:pl] at once. μ_d at most 1: whether the [Moment:sg] arises from the "
            "[Normalkraft:sg] itself, the tool does not know. Biaxially, the limit of (25) applies"
            " to the sum – by default, not looked up."),
    (
        "Doppelsymmetrisch: je Werkstoff liegt der Schwerpunkt in der Mitte des Profils, und I_yz "
        "ist null."):
        (
            "Doubly symmetric: for each [Werkstoff:sg] the [Schwerpunkt:sg] lies at the middle of "
            "the [Profil:sg], and I_yz is zero."),
    (
        "Doppelsymmetrisches I, Knicken aus der Ebene und Kippen nicht verhindert – y die starke "
        "Achse des Profils"):
        (
            "Doubly symmetric I, out-of-plane [Knicken:sg] and [Kippen:sg] not prevented – y the "
            "strong [Achse:sg] of the [Profil:sg]"),
    (
        "Drei Festlegungen stecken in jeder Zahl unten, und alle drei sind Auslegung der Norm und "
        "nicht Rechnung. Erstens das Kriechen: angesetzt wird das φ dieses Kapitels. Ein grösseres"
        " φ weicht den Beton auf, die Druckzone wächst, der Hebelarm wird kleiner und die "
        "Stahlspannung damit grösser; mit φ = 0 gehen die Spannungen zurück, und der Nachweis geht"
        " leichter auf. Mit dem Spannungsblock hängt kein Gesetz am Modul – dort wirkt φ nicht."):
        (
            "Three choices are in every number below, and all three are interpretation of the "
            "[Norm:sg], not [Berechnung:sg]. First, [Kriechen:sg]: the φ of this chapter is "
            "applied. A larger φ softens the [Beton:sg], the [Druckzone:sg] grows, the "
            "[Hebelarm:sg] becomes smaller and the steel [Spannung:sg] thus larger; with φ = 0 the"
            " [Spannung:pl] decrease and the [Nachweis:sg] is satisfied more easily. With the "
            "[Spannungsblock:sg] no law depends on the modulus – there φ has no effect."),
    (
        "Drittens die Grenze: σ_s,adm = f_yd − 80 N/mm², mit dem Bemessungswert, wie ihn die Norm "
        "in Tabelle 17 ausdrücklich nennt – für B500 sind das 355 N/mm². Das ist etwas anderes als"
        " das Fliessplateau oben: dort geht es darum, was der Stahl tut, hier darum, wie viel "
        "Abstand man davon verlangt."):
        (
            "Third, the limit: σ_s,adm = f_yd − 80 N/mm², with the [Bemessungswert:sg] as the "
            "[Norm:sg] explicitly states in Table 17 – for B500 that is 355 N/mm². This is "
            "something other than the yield plateau above: there it is about what the steel does, "
            "here about how much margin from it is required."),
    "Druck allein, ohne Knicken": "Compression alone, without [Knicken:sg]",
    "Druck im Holz, ohne Knicken": "Compression in [Holz:sg], without [Knicken:sg]",
    (
        "Druck und zweiachsige Biegung im Stab – N_K,Rd das kleinere, M_Rd um die starke Achse "
        "M_D,Rd"):
        (
            "Compression and biaxial [Biegung:sg] in the [Stab:sg] – N_K,Rd the smaller, M_Rd "
            "about the strong [Achse:sg] M_D,Rd"),
    "Druckfeld": "Compression field",
    (
        "Druckgurt: der Flansch {gurt.b:.0f} × {gurt.t_f:.1f} mm und ein Drittel der gedrückten "
        "Höhe {stege}, {drittel:.1f} × {gurt.t_w:.1f} mm."):
        (
            "Compression [Flansch:sg]: the [Flansch:sg] {gurt.b:.0f} × {gurt.t_f:.1f} mm and a "
            "third of the compressed depth {stege}, {drittel:.1f} × {gurt.t_w:.1f} mm."),
    "Druckspannung": "Compressive [Spannung:sg]",
    "Druckwiderstand am wirksamen Querschnitt":
        "Compressive [Widerstand:sg] on the effective [Querschnitt:sg]",
    "Druckwiderstand des Querschnitts, je Baustahl mit seinem f_y":
        "Compressive [Widerstand:sg] of the [Querschnitt:sg], each [Baustahl:sg] with its f_y",
    "Druckwiderstand eines Holzquerschnitts":
        "Compressive [Widerstand:sg] of a [Holz:sg] [Querschnitt:sg]",
    "Druckwiderstand in Klasse 4, am wirksamen Querschnitt":
        "Compressive [Widerstand:sg] in class 4, on the effective [Querschnitt:sg]",
    "Druckwiderstand in Klasse {klasse}": "Compressive [Widerstand:sg] in class {klasse}",
    "Druckwiderstand, Σ A · f je Werkstoff":
        "Compressive [Widerstand:sg], Σ A · f per [Werkstoff:sg]",
    "Druckwiderstand, Σ f A je Werkstoff": "Compressive [Widerstand:sg], Σ f A per [Werkstoff:sg]",
    "Druckwiderstand: Σ A · f gedrückt": "Compressive [Widerstand:sg]: Σ A · f in compression",
    (
        "Druckzone als Spannungsblock der Höhe 0.85·x mit durchgehend {self.beton_satz.beton}; "
        "gedrückter Stahl bleibt unberücksichtigt. Die Bewehrung ist je Seite zu einer Lage "
        "zusammengefasst, das Moment bezieht sich auf die halbe Querschnittshöhe."):
        (
            "[Druckzone:Sg] as a [Spannungsblock:sg] of depth 0.85·x with {self.beton_satz.beton} "
            "throughout; steel in compression is disregarded. The [Bewehrung:sg] is combined into "
            "one layer per side, and the [Moment:sg] refers to half the depth of the "
            "[Querschnitt:sg]."),
    "Druckzonenhöhe aus dem Kräftegleichgewicht":
        "[Druckzonenhöhe:Sg] from the [Gleichgewicht:sg] of forces",
    "Druckzonenhöhe bei reiner Biegung": "[Druckzonenhöhe:Sg] under pure [Biegung:sg]",
    "Duktilität je Richtung": "[Duktilität:Sg] per direction",
    "Duktilitätsnachweis – {querschnitt.name}":
        "[Duktilität:Sg] [Nachweis:sg] – {querschnitt.name}",
    "Durchbiegung mit E_cm": "[Durchbiegung:Sg] with E_cm",
    "Dübel für volle Verdübelung": "[Dübel:Pl] for full [Verdübelung:sg]",
    "Dübel zwischen dem Schnitt und dem Momentennullpunkt":
        "[Dübel:Pl] between the [Schnitt:sg] and the point of zero [Moment:sg]",
    "Eckpunkt": "Vertex",
    "Eckpunkte der Resistenzlinie aus Handrechnung":
        "Vertices of the interaction curve from the [Handrechnung:sg]",
    (
        "Ein Baustahl ist S420 oder S460, aber x_p/h = {b.x_p:.1f}/{b.h:.1f} = {b.verhaeltnis:.3f}"
        " ≤ {vw.BETA_AB:g}: β = 1."):
        (
            "One [Baustahl:sg] is S420 or S460, but x_p/h = {b.x_p:.1f}/{b.h:.1f} = "
            "{b.verhaeltnis:.3f} ≤ {vw.BETA_AB:g}: β = 1."),
    (
        "Ein Querschnitt kann Schnittgrössen umlagern, wenn die Bewehrung fliesst, bevor der Beton"
        " bricht – dann ist die Druckzone klein. Gemessen wird das an x/d bei reiner Biegung: x "
        "ist der Abstand der Nulllinie vom gedrücktesten Betonpunkt, d der des Schwerpunkts der "
        "Zugbewehrung, beide senkrecht zur Nulllinie. Zur Zugbewehrung zählen die gedehnten Stäbe "
        "auf der gezogenen Seite des Schwerpunkts; liegen dort verschiedene Stähle, gilt die "
        "Grenze des festesten."):
        (
            "[Querschnitt:A] can redistribute [Schnittgrösse:pl] if the [Bewehrung:sg] yields "
            "before the [Beton:sg] fails – the [Druckzone:sg] is then small. This is measured by "
            "x/d under pure [Biegung:sg]: x is the distance of the [Nulllinie:sg] from the most "
            "compressed point of the [Beton:sg], d that of the [Schwerpunkt:sg] of the "
            "[Zugbewehrung:sg], both perpendicular to the [Nulllinie:sg]. The [Zugbewehrung:sg] "
            "comprises the elongated bars on the tension side of the [Schwerpunkt:sg]; if "
            "different steels lie there, the limit of the strongest applies."),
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
            "An inclined [Spannglied:sg] carries part of the [Querkraft:sg] V_z with its vertical "
            "force F·sin β_p; if β_p is positive, it acts like a positive V_z. If in a "
            "[Lastfall:sg] it acts like that case’s V_z, it helps carry it, with the force after "
            "all losses P∞; if it acts against it, it is added, with the largest force in the "
            "[Spannglied:sg] P_max. The [Wand:pl] carry the rest, and in [Torsion:sg] they lack "
            "the [Moment:sg] of the vertical forces about the [Schwerpunkt:sg]. Equation (50) "
            "assigns the part it helps carry to the [Widerstand:sg]; here it reduces the force in "
            "the [Wand:pl] – the same at the limit, and only in this way is it distributed over "
            "several [Wand:pl]."),
    (
        "Ein zu schwach bewehrter Querschnitt reisst und versagt im selben Augenblick. Darum muss "
        "der bewehrte Querschnitt mehr tragen als der unbewehrte im Augenblick des Risses: M_Rd "
        "bei N = 0 mindestens das Rissmoment. Das Rissmoment gehört dem ungerissenen "
        "Bruttoquerschnitt; bei unsymmetrischer Form mit dem Deviationsmoment."):
        (
            "[Querschnitt:A] with too little [Bewehrung:sg] fails as soon as cracking occurs. The "
            "reinforced [Querschnitt:sg] must therefore carry more than the unreinforced one when "
            "cracking occurs: M_Rd at N = 0 at least equal to the [Rissmoment:sg]. The "
            "[Rissmoment:sg] belongs to the uncracked gross [Querschnitt:sg]; for an unsymmetrical"
            " shape, with the product of inertia."),
    "Einachsig bleibt die Nulllinie waagrecht, und M_z zählt nicht – wie in der Tragsicherheit.":
        (
            "Uniaxially, the [Nulllinie:sg] stays horizontal and M_z does not count – as for "
            "[Tragsicherheit:sg]."),
    (
        "Einachsig: nachgewiesen wird M_y. Das M_z = {pl_m_z:.1f} kNm, das der unsymmetrische "
        "Querschnitt dabei weckt, wird übergangen."):
        (
            "Uniaxial: M_y is verified. The M_z = {pl_m_z:.1f} kNm that the unsymmetrical "
            "[Querschnitt:sg] produces in doing so is disregarded."),
    (
        "Einachsig: nachgewiesen wird M_y. Das M_z = {punkt_m_z:.1f} kNm, das der unsymmetrische "
        "Querschnitt dabei weckt, wird übergangen."):
        (
            "Uniaxial: M_y is verified. The M_z = {punkt_m_z:.1f} kNm that the unsymmetrical "
            "[Querschnitt:sg] produces in doing so is disregarded."),
    "Eine Resistenzlinie gibt es mit {arten} – nicht mit «{art}».":
        "An interaction curve exists with {arten} – not with “{art}”.",
    (
        "Eine aufgezwungene Krümmung erzeugt beim Reissen ein Moment, das die Bewehrung übernehmen"
        " muss – ohne über die zulässige Stahlspannung zu kommen. Nicht zu verwechseln mit dem "
        "Nachweis gegen sprödes Versagen: dort steht der Biegewiderstand gegen das Rissmoment, "
        "hier die Stahlspannung gegen ihre Grenze."):
        (
            "An imposed [Krümmung:sg] produces, on cracking, a [Moment:sg] that the [Bewehrung:sg]"
            " must take up – without exceeding the permissible steel [Spannung:sg]. Not to be "
            "confused with the [Nachweis:sg] against brittle [Bruch:sg]: there the "
            "[Biegewiderstand:sg] is compared with the [Rissmoment:sg], here the steel "
            "[Spannung:sg] with its limit."),
    (
        "Eine aufgezwungene oder behinderte Verkürzung zieht den Querschnitt, bis er reisst. Die "
        "Kraft, die der Beton dabei abgibt, muss die Bewehrung übernehmen – ohne über die "
        "zulässige Stahlspannung zu kommen; so bleiben die Risse fein. Nicht zu verwechseln mit "
        "dem Nachweis gegen sprödes Versagen: dort steht der Widerstand gegen die "
        "Rissbeanspruchung."):
        (
            "An imposed or restrained shortening puts the [Querschnitt:sg] in tension until "
            "cracking occurs. The force that the [Beton:sg] releases in doing so must be taken up "
            "by the [Bewehrung:sg] – without exceeding the permissible steel [Spannung:sg]; this "
            "keeps the [Riss:pl] fine. Not to be confused with the [Nachweis:sg] against brittle "
            "[Bruch:sg]: there the [Widerstand:sg] is compared with the [Schnittgrösse:sg] at "
            "cracking."),
    (
        "Eine verschmierte Linie mit ihrer Fläche von Hand hat keinen Durchmesser – sie bekommt "
        "einen fiktiven, als lägen ihre Stäbe 150 mm auseinander (Annahme). Eine aus ⌀ und Teilung"
        " behält ihren ⌀."):
        (
            "A smeared line with its area entered by hand has no diameter – it is given a "
            "fictitious one, as if its bars were 150 mm apart ([Annahme:sg]). One defined by ⌀ and"
            " [Teilung:sg] keeps its ⌀."),
    "Einwirkung 1. Ordnung, ohne Imperfektion; eine Knicklänge null heisst gehalten":
        (
            "First-order [Einwirkung:sg], without imperfection; a [Knicklänge:sg] of zero means "
            "restrained"),
    "Einwirkung 1. Ordnung, ohne Imperfektionen; eine Länge null heisst gehalten":
        "First-order [Einwirkung:sg], without imperfections; a length of zero means restrained",
    "Einwirkung im normierten Diagramm": "[Einwirkung:Sg] in the normalised [Diagramm:sg]",
    "Einwirkung und Stab": "[Einwirkung:Sg] and [Stab:sg]",
    "Einwirkung und Stab – eine Länge null heisst gehalten":
        "[Einwirkung:Sg] and [Stab:sg] – a length of zero means restrained",
    "Einwirkung und Stütze": "[Einwirkung:Sg] and [Stütze:sg]",
    "Einwirkung und System": "[Einwirkung:Sg] and system",
    "Elastischer Widerstand in Klasse 3": "Elastic [Widerstand:sg] in class 3",
    "Elastisches Widerstandsmoment": "Elastic [Widerstandsmoment:sg]",
    "Elastisches Widerstandsmoment um {s}, ganzer Querschnitt":
        "Elastic [Widerstandsmoment:sg] about {s}, entire [Querschnitt:sg]",
    "Elastisches Widerstandsmoment, ganzer Querschnitt":
        "Elastic [Widerstandsmoment:sg], entire [Querschnitt:sg]",
    "Erfüllungsgrad bei fester Normalkraft und fester Richtung":
        "[Erfüllungsgrad:Sg] at fixed [Normalkraft:sg] and fixed direction",
    "Erfüllungsgrad bei fester Normalkraft – einachsig um y":
        "[Erfüllungsgrad:Sg] at fixed [Normalkraft:sg] – uniaxial about y",
    "Ersatzimperfektion": "[Ersatzimperfektion:Sg]",
    "Ersatzimperfektion um {achse}, Kurve {k.kurve}, Spalte EE":
        "[Ersatzimperfektion:Sg] about {achse}, curve {k.kurve}, case EE",
    "Ersatzimperfektion um {a}: Kurve {kurve}, L/{b.nenner:g}":
        "[Ersatzimperfektion:Sg] about {a}: curve {kurve}, L/{b.nenner:g}",
    (
        "Erzeugt die gefundene Ebene die Einwirkung nicht, gibt es zu ihr keine Ebene, und der "
        "Nachweis sagt das, statt die Probe abzuhaken. Das kommt vor, wo ein Gesetz springt wie "
        "der Spannungsblock: bei viel Druck und wenig Moment liegt der Block immer ganz an einem "
        "Rand und gibt mehr Moment, als einwirkt."):
        (
            "If the plane found does not produce the [Einwirkung:sg], there is no plane for it, "
            "and the [Nachweis:sg] says so instead of ticking off the check. This happens where a "
            "[Werkstoffgesetz:sg] jumps, like the [Spannungsblock:sg]: with much compression and "
            "little [Moment:sg], the block always lies entirely at one [Rand:sg] and gives more "
            "[Moment:sg] than is acting."),
    "Es gibt keine Schubwand, die Querkraft oder Torsion aufnehmen könnte.":
        "There is no [Schubwand:sg] that could resist [Querkraft:sg] or [Torsion:sg].",
    "Exponent der Interaktion": "Interaction exponent",
    "Festigkeiten": "Strengths",
    "Festigkeiten im plastischen Zustand – der Beton nur gedrückt{blech}":
        "Strengths in the plastic state – [Beton:sg] in compression only{blech}",
    "Festigkeiten je Werkstoff": "Strengths per [Werkstoff:sg]",
    "Festigkeiten wie in den Kennzahlen: {teile}.": "Strengths as in the key figures: {teile}.",
    "Fliessgrenze des Profils": "[Fliessgrenze:Sg] of the [Profil:sg]",
    (
        "Fliesst die Bewehrung, bleibt ihre Spannung am Plateau stehen, während die Dehnung "
        "weiterwächst. Verglichen wird dann die Dehnung: ε_s gegen ε_s,adm = σ_s,adm / E_s. "
        "Solange der Stahl elastisch bleibt, ist das genau der Spannungsvergleich; fliesst er, "
        "fällt der Nachweis durch, und zwar um so deutlicher, je weiter er gedehnt ist."):
        (
            "When the [Bewehrung:sg] yields, its [Spannung:sg] stays on the plateau while the "
            "[Dehnung:sg] keeps growing. The [Dehnung:sg] is then compared: ε_s against ε_s,adm = "
            "σ_s,adm / E_s. As long as the steel remains elastic, this is exactly the comparison "
            "of [Spannung:pl]; if it yields, the [Nachweis:sg] fails, and the more clearly the "
            "further it is strained."),
    "Fläche aus Baustahl": "Area of [Baustahl:sg]",
    "Fläche des Blechs über die Breite b": "Area of the [Blech:sg] over the width b",
    "Fläche des Druckgurts": "Area of the compression [Flansch:sg]",
    "Fläche und Festigkeit je Werkstoff": "Area and strength per [Werkstoff:sg]",
    "Folge läuft nicht ein → keine Gleichgewichtslage unter dieser Druckkraft.":
        (
            "Sequence does not converge → no position of [Gleichgewicht:sg] under this "
            "[Druckkraft:sg]."),
    "Für den Längsschub fehlt noch {self.kennzahlen.laengsschub.fehlt_in_worten} – {KACHEL}.":
        (
            "For [Längsschub:sg], {self.kennzahlen.laengsschub.fehlt_in_worten} is still missing –"
            " {KACHEL}."),
    "Ganz einbetoniert: das lokale Beulen braucht keinen Nachweis (5.3.1.7).":
        "Fully encased in [Beton:sg]: local [Beulen:sg] needs no [Nachweis:sg] (5.3.1.7).",
    "Gedrückt und frei gezeichnet: {namen} – höchstens Klasse {klasse}.":
        "In compression and freely drawn: {namen} – at most class {klasse}.",
    (
        "Gedrückt und frei gezeichnet: {namen} – wie sie gehalten sind, weiss das Werkzeug nicht: "
        "über Klasse 2."):
        (
            "In compression and freely drawn: {namen} – the tool does not know how they are "
            "restrained: above class 2."),
    "Gefundene Dehnungsebene": "[Dehnung:Sg] plane found",
    "Gefundene Dehnungsebene: Zugrichtung, Dehnung im Schwerpunkt, Krümmung":
        (
            "[Dehnung:Sg] plane found: tension direction, [Dehnung:sg] at the [Schwerpunkt:sg], "
            "[Krümmung:sg]"),
    (
        "Gehalten, L_K,{a} = 0: das Moment wächst nicht, ohne Imperfektion – M_{a},Ed,II = "
        "|M_{a},Ed| = {b_m:.1f} kNm."):
        (
            "Restrained, L_K,{a} = 0: the [Moment:sg] does not grow, without imperfection – "
            "M_{a},Ed,II = |M_{a},Ed| = {b_m:.1f} kNm."),
    "Gehalten, L_K,{a} = 0: kein Knicken um {a}, χ_K = 1.":
        "Restrained, L_K,{a} = 0: no [Knicken:sg] about {a}, χ_K = 1.",
    (
        "Gemindert: {namen}. Ein Teil eines Blechs zählt mit 1 − ρ; in den Tabellen steht, was die"
        " Querkraft nimmt, mit negativer Kraft."):
        (
            "Reduced: {namen}. A part of a [Blech:sg] counts with 1 − ρ; the tables show what the "
            "[Querkraft:sg] takes as a negative force."),
    (
        "Gerechnet mit voller Verdübelung, wie 5.1.2.1 es annimmt: Stahl und Beton tragen "
        "zusammen, ohne Schlupf."):
        (
            "Calculated with full [Verdübelung:sg], as 5.1.2.1 assumes: steel and [Beton:sg] act "
            "together, without slip."),
    (
        "Gerechnet wird am gerissenen Querschnitt: der Beton nimmt keinen Zug auf (SIA 262:2025, "
        "4.1.4.1.4), die Bewehrung wirkt auf Zug und auf Druck. Jeder gezogene Stab hält gegen "
        "seine Grenze; massgebend ist der mit dem kleinsten Erfüllungsgrad."):
        (
            "The [Berechnung:sg] uses the cracked [Querschnitt:sg]: the [Beton:sg] takes no "
            "tension (SIA 262:2025, 4.1.4.1.4), the [Bewehrung:sg] acts in tension and in "
            "compression. Each bar in tension is checked against its limit; the one with the "
            "smallest [Erfüllungsgrad:sg] governs."),
    (
        "Gerechnet wird am gerissenen Querschnitt: der Beton nimmt keinen Zug auf (SIA 262:2025, "
        "4.1.4.1.4). Die Bewehrung wirkt auf Zug und auf Druck – nur in der Handrechnung zählt die"
        " gedrückte nicht. Gemessen wird an der am stärksten gezogenen Lage.{mehrere}"):
        (
            "The [Berechnung:sg] uses the cracked [Querschnitt:sg]: the [Beton:sg] takes no "
            "tension (SIA 262:2025, 4.1.4.1.4). The [Bewehrung:sg] acts in tension and in "
            "compression – only in the [Handrechnung:sg] does the compressed part not count. The "
            "measurement is taken at the most highly tensioned layer.{mehrere}"),
    (
        "Gesucht wird die Ebene, die N, M_y und M_z zugleich trägt. Zu einer festen Zugrichtung n "
        "ist es dieselbe Aufgabe wie bei der Platte: zwei geschachtelte Suchen finden ε_0 und κ, "
        "mit denen N und das Moment um die Nulllinie stimmen, {wie_gesucht_suche}. Übrig bleibt "
        "das Moment entlang der Nulllinie; die Zugrichtung wird gedreht, bis auch es stimmt – bei "
        "einem symmetrischen Querschnitt steht sie senkrecht zum Moment, bei einem unsymmetrischen"
        " nicht. Nachgewiesen wird das Ergebnis: die Probe, dass die Ebene die Einwirkung erzeugt."):
        (
            "The plane sought is the one that carries N, M_y and M_z at the same time. For a fixed"
            " tension direction n it is the same task as for the [Platte:sg]: two nested searches "
            "find ε_0 and κ for which N and the [Moment:sg] about the [Nulllinie:sg] match, "
            "{wie_gesucht_suche}. What remains is the [Moment:sg] along the [Nulllinie:sg]; the "
            "tension direction is rotated until it matches too – for a symmetrical "
            "[Querschnitt:sg] it is perpendicular to the [Moment:sg], for an unsymmetrical one it "
            "is not. The [Ergebnis:sg] is verified: the check that the plane produces the "
            "[Einwirkung:sg]."),
    (
        "Gesucht wird die grösste Druckkraft mit Gleichgewichtslage. Die gewollte Ausmitte e_1d "
        "bleibt dabei fest – sie gehört zum System und nicht zur Last, M_Ed,1 wächst also mit. Bei"
        " N = 0 trägt der Stab immer; von dort aus wird das Fenster halbiert, bis getragene und "
        "nicht getragene Kraft zusammenfallen."):
        (
            "The largest [Druckkraft:sg] with a position of [Gleichgewicht:sg] is sought. The "
            "intended [Ausmitte:sg] e_1d stays fixed – it belongs to the system and not to the "
            "[Last:sg], so M_Ed,1 grows with it. At N = 0 the [Stab:sg] always carries; from there"
            " the interval is halved until the carried and the non-carried force coincide."),
    (
        "Gesucht wird in zwei geschachtelten Suchen, {wie_gesucht_suche}. Innen: zu einer "
        "festgehaltenen Krümmung χ wird ε_m gesucht, bis N_int die verlangte Normalkraft trifft – "
        "das geht sicher, weil mehr Dehnung immer mehr Zug bedeutet. Aussen: mit diesem ε_m bleibt"
        " ein Moment übrig, und χ wird gesucht, bis auch M_int stimmt – hier trägt die Monotonie, "
        "dass mehr Krümmung mehr Moment heisst."):
        (
            "The search uses two nested searches, {wie_gesucht_suche}. Inner: for a fixed "
            "[Krümmung:sg] χ, ε_m is sought until N_int matches the required [Normalkraft:sg] – "
            "this is certain to work, because more [Dehnung:sg] always means more tension. Outer: "
            "with this ε_m a [Moment:sg] remains, and χ is sought until M_int matches too – here "
            "it relies on the monotonicity that more [Krümmung:sg] means more [Moment:sg]."),
    "Gewollte Ausmitte": "Intended [Ausmitte:sg]",
    "Gewollte Ausmitte und Ausmitte 2. Ordnung – allgemein":
        "Intended [Ausmitte:sg] and second-order [Ausmitte:sg] – general",
    "Gezogene Bewehrung, je Element der ungünstigste Stab":
        "[Bewehrung:Sg] in tension, per element the most unfavourable bar",
    "Gleichmässiger Druck, ohne Bewehrung": "Uniform compression, without [Bewehrung:sg]",
    "Grenzen": "Limits",
    "Grenzkraft des Stabes": "Limit force of the [Stab:sg]",
    "Grösste Druckkraft": "Maximum [Druckkraft:sg]",
    "Grösste Kraft eines geneigten Spannglieds": "Maximum force of an inclined [Spannglied:sg]",
    "Grösste Kraft im Glied, {g.name}": "Maximum force in the [Spannglied:sg], {g.name}",
    "Grösste Zugdehnung in der Bewehrung": "Largest tensile [Dehnung:sg] in the [Bewehrung:sg]",
    "Grösste Zugkraft": "Maximum [Zugkraft:sg]",
    "Grösste Zugspannung in der Bewehrung": "Largest tensile [Spannung:sg] in the [Bewehrung:sg]",
    "Hilfsgrösse der Nulllinie": "Auxiliary quantity for the [Nulllinie:sg]",
    "Hilfswert beim Knicken": "Auxiliary value for [Knicken:sg]",
    "Hilfswert um {a}, β_c für {self.holz.art.value}":
        "Auxiliary value about {a}, β_c for {self.holz.art.value}",
    (
        "Holz rechnet linear (SIA 265, 4.1.2): die Spannungen sind elastisch, am "
        "Bruttoquerschnitt. Was die Nachweise der Lastfälle, die Kennzahlen und der Stab daraus "
        "lesen, steht hier einmal."):
        (
            "[Holz:Sg] is calculated linearly (SIA 265, 4.1.2): the [Spannung:pl] are elastic, on "
            "the gross [Querschnitt:sg]. What the [Nachweis:pl] of the [Lastfall:pl], the key "
            "figures and the [Stab:sg] take from it is set out here once."),
    "Holzquerschnitt": "[Holz:Sg] [Querschnitt:sg]",
    "Holzquerschnitt – {analyse.name}": "[Holz:Sg] [Querschnitt:sg] – {analyse.name}",
    "Häufiger Lastfall": "Frequent [Lastfall:sg]",
    "Höhe der Druckzone": "[Druckzonenhöhe:Sg]",
    "Höhe des Brettschichtholzes, in z": "Depth of the glued laminated [Holz:sg], in z",
    "Höhe des Profils": "Depth of the [Profil:sg]",
    "Höhe des Querschnitts quer zur Nulllinie":
        "Depth of the [Querschnitt:sg] perpendicular to the [Nulllinie:sg]",
    "Höhe des Rechtecks": "Depth of the rectangle",
    "Höhe {h_formatiert} mm, nicht unter 600 mm: k_h = 1":
        "Depth {h_formatiert} mm, not less than 600 mm: k_h = 1",
    "Höhenbeiwert unter 600 mm Höhe, für die Biegung um y":
        "Depth factor below 600 mm depth, for [Biegung:sg] about y",
    "Ideale Knicklast": "Ideal buckling [Last:sg]",
    "Ideelle Kippspannung": "Ideal [Kippen:sg] [Spannung:sg]",
    "Ideelles Kippmoment": "Ideal [Kippen:sg] [Moment:sg]",
    "Ihr Moment um den Schwerpunkt": "Their [Moment:sg] about the [Schwerpunkt:sg]",
    (
        "Im Bereich negativer Momente lässt 6.1.1.6 keine Teilverdübelung zu: verlangt ist volle "
        "Verdübelung. Das Werkzeug sieht ihn, wo Beton und Betonstahl ausserhalb der Profile "
        "zusammen gezogen sind oder das Moment die Seite des Betons zieht (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "In the region of negative [Moment:pl], 6.1.1.6 does not permit partial "
            "[Verdübelung:sg]: full [Verdübelung:sg] is required. The tool identifies this region "
            "where [Beton:sg] and [Betonstahl:sg] outside the [Profil:pl] are in tension together "
            "or where the [Moment:sg] puts the [Beton:sg] side in tension (by default, not looked "
            "up)."),
    "Im Kasten, hier im Rechteckrohr": "In a box, here in the rectangular [Rohr:sg]",
    "Imperfektionsbeiwert beim Kippen": "Imperfection factor for [Kippen:sg]",
    "Imperfektionsbeiwert der Knickspannungskurve": "Imperfection factor of the buckling curve",
    "Imperfektionsbeiwert eines Walzprofils": "Imperfection factor of a rolled [Profil:sg]",
    "Innerer Hebelarm": "Internal [Hebelarm:sg]",
    (
        "Je Lastfall der plastische Zustand bei N_Ed, dessen Moment die Seite von M_y,Ed zieht – "
        "wie im Verbundträger: Blech und Betonstahl ganz gezogen, der Beton nur gedrückt, mit 0.85"
        " f_cd über die ganze Druckzone. Bei negativem Moment zählt das Blech nicht. Die "
        "Normalkraft bleibt, das Moment wächst, bis der Widerstand erreicht ist."):
        (
            "For each [Lastfall:sg], the plastic state at N_Ed whose [Moment:sg] puts the same "
            "side in tension as M_y,Ed – as in a composite [Träger:sg]: [Blech:sg] and "
            "[Betonstahl:sg] fully in tension, the [Beton:sg] in compression only, with 0.85 f_cd "
            "over the whole [Druckzone:sg]. With a negative [Moment:sg], the [Blech:sg] does not "
            "count. The [Normalkraft:sg] stays, the [Moment:sg] grows until the [Widerstand:sg] is"
            " reached."),
    (
        "Je Lastfall der plastische Zustand bei N_Ed, dessen Moment in die Richtung der Einwirkung"
        " zeigt: Baustahl und Betonstahl ganz gezogen oder ganz gedrückt, der Beton nur gedrückt, "
        "mit 0.85 f_cd über die ganze Druckzone. Er gilt, wenn jedes Blech an seiner Nulllinie in "
        "Klasse 1 oder 2 liegt und gezogener Betonstahl in der Duktilitätsklasse B oder C ist. "
        "Grosse Querkraft mindert die Bleche, in denen sie steht, wie im Stahl. Die Normalkraft "
        "bleibt, das Moment wächst in seiner Richtung, bis der Widerstand erreicht ist."):
        (
            "For each [Lastfall:sg], the plastic state at N_Ed whose [Moment:sg] points in the "
            "direction of the [Einwirkung:sg]: [Baustahl:sg] and [Betonstahl:sg] fully in tension "
            "or fully in compression, the [Beton:sg] in compression only, with 0.85 f_cd over the "
            "whole [Druckzone:sg]. It applies if every [Blech:sg] is in class 1 or 2 at its "
            "[Nulllinie:sg] and [Betonstahl:sg] in tension is in [Duktilität:sg] class B or C. "
            "Large [Querkraft:sg] reduces the [Blech:pl] in which it acts, as for steel. The "
            "[Normalkraft:sg] stays, the [Moment:sg] grows in its direction until the "
            "[Widerstand:sg] is reached."),
    (
        "Je Lastfall die Querkraft V_z,Ed über die ganze Breite der Decke, gegen ihren "
        "Querkraftwiderstand und gegen den Längsschubwiderstand zwischen Blech und Beton – beide "
        "aus den Kennzahlen."):
        (
            "For each [Lastfall:sg], the [Querkraft:sg] V_z,Ed over the whole width of the "
            "[Decke:sg], against its [Querkraftwiderstand:sg] and against the [Längsschub:sg] "
            "[Widerstand:sg] between [Blech:sg] and [Beton:sg] – both from the key figures."),
    (
        "Je Lastfall die Schubspannung aus Querkraft nach Jourawski, τ = V/A_V, und aus Torsion am"
        " Rechteck, τ_tor = T/W_T. Dann die Gleichung, die der Lastfall braucht; mit beidem "
        "wachsen Querkraft und Torsion zusammen um λ."):
        (
            "For each [Lastfall:sg], the [Schubspannung:sg] from [Querkraft:sg] according to "
            "Jourawski, τ = V/A_V, and from [Torsion:sg] on the rectangle, τ_tor = T/W_T. Then the"
            " equation the [Lastfall:sg] requires; where both are present, [Querkraft:sg] and "
            "[Torsion:sg] grow together by λ."),
    (
        "Je Lastfall die Spannungen am Bruttoquerschnitt, linear: aus der Normalkraft σ = N/A, aus"
        " jedem Moment σ_m = M/W. Dann die Gleichung, die der Lastfall braucht. Die Normalkraft "
        "bleibt, die Momente wachsen um λ, bis die Gleichung aufgeht."):
        (
            "For each [Lastfall:sg], the [Spannung:pl] on the gross [Querschnitt:sg], linear: from"
            " the [Normalkraft:sg] σ = N/A, from each [Moment:sg] σ_m = M/W. Then the equation the"
            " [Lastfall:sg] requires. The [Normalkraft:sg] stays, the [Moment:pl] grow by λ until "
            "the equation is satisfied."),
    (
        "Je Lastfall zuerst die Klasse: jedes Blech jedes Profils, plastisch an der Nulllinie, an "
        "der der Querschnitt bei N_Ed versagt, elastisch an den Spannungen, bei denen (54) gerade "
        "aufgeht. Dann der Widerstand nach der Klasse – plastisch, elastisch nach (54) oder am "
        "wirksamen Querschnitt nach (60). Die Normalkraft bleibt, das Moment wächst in seiner "
        "Richtung, bis der Widerstand erreicht ist."):
        (
            "For each [Lastfall:sg], first the class: every [Blech:sg] of every [Profil:sg], "
            "plastically at the [Nulllinie:sg] at which the [Querschnitt:sg] fails under N_Ed, "
            "elastically at the [Spannung:pl] at which (54) is just satisfied. Then the "
            "[Widerstand:sg] according to the class – plastic, elastic according to (54) or on the"
            " effective [Querschnitt:sg] according to (60). The [Normalkraft:sg] stays, the "
            "[Moment:sg] grows in its direction until the [Widerstand:sg] is reached."),
    (
        "Je Profil allein, ohne Normalkraft und Biegung: kein Blech ist gedrückt, der Querschnitt "
        "rechnet plastisch. Beim I und beim U prüft (42), ob der Steg beulen kann; tut er es, "
        "trägt er nach (13). Die Wände eines Rechteckrohrs tragen je nach (13), Vollstahl mit dem "
        "ganzen Querschnitt. Zusammen tragen die Profile die Summe; frei gezeichnete Flächen "
        "tragen nichts."):
        (
            "Each [Profil:sg] alone, without [Normalkraft:sg] and [Biegung:sg]: no [Blech:sg] is "
            "in compression, the [Querschnitt:sg] is calculated plastically. For the I and the U, "
            "(42) checks whether the [Steg:sg] can buckle; if it does, it carries according to "
            "(13). The [Wand:pl] of a rectangular [Rohr:sg] each carry according to (13), solid "
            "steel with the entire [Querschnitt:sg]. Together the [Profil:pl] carry the sum; "
            "freely drawn areas carry nothing."),
    (
        "Je Richtung die Querkraft gegen den Widerstand der Profile aus den Kennzahlen. In einem "
        "Querschnitt aus Rundrohren zählt die Resultierende: ein Rundrohr trägt in jeder Richtung "
        "gleich."):
        (
            "For each direction, the [Querkraft:sg] against the [Widerstand:sg] of the [Profil:pl]"
            " from the key figures. In a [Querschnitt:sg] of circular [Rohr:pl], the resultant "
            "counts: a circular [Rohr:sg] carries equally in every direction."),
    (
        "Je Seite zusammenfassen geht nur mit Lagen, die ihre Seite kennen – {len_ohne} kennen sie"
        " nicht."):
        (
            "Combining per side only works with layers that know their side – {len_ohne} of them "
            "do not."),
    "Je Wand ΔN_i = |q|·l·cot α, halb in jedem Gurt ({sw.REFERENZ_LAENGSZUG}).":
        "For each [Wand:sg] ΔN_i = |q|·l·cot α, half in each chord ({sw.REFERENZ_LAENGSZUG}).",
    "Je Wand: Kraft der Feder, ganze Kraft, Widerstand":
        "For each [Wand:sg]: spring force, total force, [Widerstand:sg]",
    "Je Werkstoff, um die Mitte des Profils":
        "Per [Werkstoff:sg], about the centre of the [Profil:sg]",
    (
        "Jede Last allein, ohne Normalkraft, auf die Schubwände verteilt wie im Nachweis. Die "
        "Verteilung ist linear: eine Wand mit dem Widerstand V_Rd, auf die je Einheitslast die "
        "Kraft V₁ fällt, trägt V_Rd/V₁. Massgebend ist die Wand, die zuerst ihren Widerstand "
        "erreicht."):
        (
            "Each [Last:sg] alone, without [Normalkraft:sg], distributed to the [Schubwand:pl] as "
            "in the [Nachweis:sg]. The distribution is linear: [Wand:a] with the [Widerstand:sg] "
            "V_Rd that receives the force V₁ under a [Last:sg] of magnitude 1 carries V_Rd/V₁. The"
            " [Wand:sg] that first reaches its [Widerstand:sg] governs."),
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
            "Each [Schubwand:sg] carries a force along its [Achse:sg]; its length is the "
            "[Hebelarm:sg] of the [Fachwerk:sg]. The distribution is elastic: the [Querschnitt:sg]"
            " displaces, and each [Wand:sg] resists like a spring with the [Steifigkeit:sg] b_w·l."
            " The [Moment:sg] of these [Querkraft:sg] shares about the [Schwerpunkt:sg] is the "
            "offset ΔT; the rest of the [Torsion:sg] is carried by the closed cells as circulating"
            " [Schubfluss:sg] according to Bredt, for several cells with equal twist of all cells."
            " Without a cell, the [Torsion:sg] is carried by the same springs with "
            "[Verdrehung:sg]. The [Wand:sg] forces thus always give V_y, V_z and, about the "
            "[Schwerpunkt:sg], T. A drawn [Wand:sg] is divided where another one ends on it or "
            "crosses it ([Wand:Sg] 1.1, [Wand:Sg] 1.2 …): each thus carries the same flow "
            "everywhere and is verified on its own, with its whole force, not per metre – for a "
            "cell, the force from the [Querkraft:sg] and that from the [Torsion:sg] together. The "
            "summary shows the governing [Wand:sg]."),
    (
        "Jeder gezogene Stab hält gegen seine eigene Grenze, mit seinem Durchmesser und dem f_ctm "
        "des Betons, in dem er liegt; massgebend ist der Stab mit dem kleinsten Erfüllungsgrad."):
        (
            "Each bar in tension is checked against its own limit, with its diameter and the f_ctm"
            " of the [Beton:sg] in which it lies; the bar with the smallest [Erfüllungsgrad:sg] "
            "governs."),
    (
        "Jedes Teil rechnet mit der Fliessgrenze seiner Dicke: ein Profil mit der seines dicksten "
        "Blechs, Vollstahl und eine frei gezeichnete Fläche mit der ihrer kleinsten Breite. Über "
        "40 mm gilt die rechte Spalte der Tabelle 1, auch über 100 mm, wo sie endet."):
        (
            "Each part is calculated with the [Fliessgrenze:sg] for its thickness: a [Profil:sg] "
            "with that of its thickest [Blech:sg], solid steel and a freely drawn area with that "
            "of their smallest width. Above 40 mm the right-hand values of Table 1 apply, also "
            "above 100 mm, where the table ends."),
    (
        "Kammerbeton zählt zum Stahl: er ist mit dem Steg verbunden (5.2.1.2), nicht über die "
        "Dübel in der Fuge (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "The [Beton:sg] between the [Flansch:pl] counts with the steel: it is connected to the"
            " [Steg:sg] (5.2.1.2), not via the [Dübel:pl] in the joint (by default, not looked "
            "up)."),
    (
        "Kein Knicken und kein Kippen: der Stab ist nicht gedrückt, wo er eine Knicklänge hat, und"
        " kein Moment um die starke Achse wirkt über eine Kipplänge."):
        (
            "No [Knicken:sg] and no [Kippen:sg]: the [Stab:sg] is not in compression where it has "
            "a [Knicklänge:sg], and no [Moment:sg] about the strong [Achse:sg] acts over a "
            "[Kipplänge:sg]."),
    "Kein Schnitt mit der Resistenzlinie → Einwirkung ausserhalb.":
        "No intersection with the interaction curve → [Einwirkung:sg] outside.",
    "Kein Stab ist gezogen – es gibt keine Zugspannung zu begrenzen.":
        "No bar is in tension – there is no tensile [Spannung:sg] to limit.",
    "Keine Bewehrung auf der gezogenen Seite → kein Nachweis.":
        "No [Bewehrung:sg] on the tension side → no [Nachweis:sg].",
    "Keine Querkraft und keine Torsion → kein Schubfluss.":
        "No [Querkraft:sg] and no [Torsion:sg] → no [Schubfluss:sg].",
    (
        "Keine geschlossene Zelle: Querkraft und Torsion tragen die Federn gemeinsam, mit "
        "Verschiebung und Drehung."):
        (
            "No closed cell: the springs carry [Querkraft:sg] and [Torsion:sg] together, with "
            "[Verschiebung:sg] and [Verdrehung:sg]."),
    "Kennzahlen – {analyse.name}": "Key figures – {analyse.name}",
    "Kippbeiwert": "[Kippen:Sg] factor",
    "Kippen allein nach (9): M_Ed ≤ M_D,Rd": "[Kippen:Sg] alone according to (9): M_Ed ≤ M_D,Rd",
    "Kippen nach (9)": "[Kippen:Sg] according to (9)",
    (
        "Kippen um die starke Achse {s}, Kipplänge L_D = {x.fall.L_D:.2f} m. Anhang B rechnet mit "
        "Gabellagern an den Enden des Felds und einer Last in der Stabachse."):
        (
            "[Kippen:Sg] about the strong [Achse:sg] {s}, [Kipplänge:sg] L_D = {x.fall.L_D:.2f} m."
            " Annex B assumes fork [Auflager:pl] at the ends of the [Feld:sg] and a [Last:sg] on "
            "the [Achse:sg] of the [Stab:sg]."),
    (
        "Kippen weist das Werkzeug beim Holz nur für ein Rechteck nach, mit (41). Ist der Stab "
        "seitlich gehalten, gilt die Kipplänge L_D = 0."):
        (
            "For [Holz:sg], the tool verifies [Kippen:sg] only for a rectangle, with (41). If the "
            "[Stab:sg] is laterally restrained, the [Kipplänge:sg] L_D = 0 applies."),
    "Kippspannung": "[Kippen:Sg] [Spannung:sg]",
    "Kippspannung des Rechtecks, Biegung um {a}":
        "[Kippen:Sg] [Spannung:sg] of the rectangle, [Biegung:sg] about {a}",
    "Kippwiderstand": "[Kippen:Sg] [Widerstand:sg]",
    "Kippwiderstand für konstantes Moment": "[Kippen:Sg] [Widerstand:sg] for constant [Moment:sg]",
    (
        "Klasse 3, (54): elastisch, bis die erste Faser fliesst – mit e, wo der Schwerpunkt neben "
        "dem Bezugspunkt liegt"):
        (
            "Class 3, (54): elastic until the first fibre yields – with e where the "
            "[Schwerpunkt:sg] lies beside the reference point"),
    "Klasse 3: (50) mit den elastischen Widerständen (5.2.9).":
        "Class 3: (50) with the elastic [Widerstand:pl] (5.2.9).",
    (
        "Klasse 4, (60) als Widerstände: am wirksamen Querschnitt, e vom Schwerpunkt seiner Fläche"
        " bei Druck"):
        (
            "Class 4, (60) as [Widerstand:pl]: on the effective [Querschnitt:sg], e from the "
            "[Schwerpunkt:sg] of its area under compression"),
    "Klasse 4, (62) – in (63) steht der Faktor beim Glied um z":
        "Class 4, (62) – in (63) the factor is on the term about z",
    "Klasse 4, ohne Moment, mit dem Versatz des wirksamen Schwerpunkts.":
        "Class 4, without [Moment:sg], with the offset of the effective [Schwerpunkt:sg].",
    (
        "Klasse 4: (60) am wirksamen Querschnitt – A_eff und die Verschiebung e_N seines "
        "Schwerpunkts bei reinem Druck, W_eff bei reiner Biegung zur Seite, die das Moment zieht. "
        "Bei Zug zählt der ganze Querschnitt."):
        (
            "Class 4: (60) on the effective [Querschnitt:sg] – A_eff and the shift e_N of its "
            "[Schwerpunkt:sg] under pure compression, W_eff under pure [Biegung:sg] towards the "
            "side that the [Moment:sg] puts in tension. In tension the entire [Querschnitt:sg] "
            "counts."),
    "Kleinerer Knickwiderstand": "Smaller [Knicken:sg] [Widerstand:sg]",
    "Kleinster Querkraftbewehrungsgehalt": "Minimum [Querkraftbewehrung:sg] ratio",
    "Kleinster Verdübelungsgrad, Profil doppelsymmetrisch":
        "Minimum degree of [Verdübelung:sg], doubly symmetrical [Profil:sg]",
    "Knickbeiwert": "[Knicken:Sg] coefficient",
    "Knickbeiwert um {a}": "[Knicken:Sg] coefficient about {a}",
    "Knicken eines Holzstabs unter Druck": "[Knicken:Sg] of a [Holz:sg] [Stab:sg] in compression",
    "Knicken mit Biegung, je Achse": "[Knicken:Sg] with [Biegung:sg], per [Achse:sg]",
    "Knicken um {a}": "[Knicken:Sg] about {a}",
    "Knicken und Biegung eines Holzstabs": "[Knicken:Sg] and [Biegung:sg] of a [Holz:sg] [Stab:sg]",
    "Knicken und Kippen eines Holzstabs": "[Knicken:Sg] and [Kippen:sg] of a [Holz:sg] [Stab:sg]",
    "Knicken unter zentrischem Druck": "[Knicken:Sg] under concentric compression",
    "Knicklast um {achse}{ganz}": "Buckling [Last:sg] about {achse}{ganz}",
    "Knicknachweis – {bauteil.name}": "[Knicken:Sg] [Nachweis:sg] – {bauteil.name}",
    "Knickwiderstand um {achse}": "[Knicken:Sg] [Widerstand:sg] about {achse}",
    "Knickwiderstand um {a}": "[Knicken:Sg] [Widerstand:sg] about {a}",
    (
        "Kopfbolzendübel ⌀{k.d:g} mm, h_D = {k.h:g} mm – mindestens 4 d = {vd_laenge_in_d_k_d:g} "
        "mm: verformungsfähig ({vd.REFERENZ_LAENGE})."):
        (
            "Headed stud [Dübel:sg] ⌀{k.d:g} mm, h_D = {k.h:g} mm – at least 4 d = "
            "{vd_laenge_in_d_k_d:g} mm: ductile ({vd.REFERENZ_LAENGE})."),
    "Kraft einer Wand: ihr Schubfluss über ihre Länge":
        "Force of a [Wand:sg]: its [Schubfluss:sg] over its length",
    "Kraft im abgetrennten Teil bei M, Zug positiv":
        "Force in the separated part at M, tension positive",
    "Kraft im abgetrennten Teil daneben, Zug positiv":
        "Force in the separated part next to it, tension positive",
    "Kraft in Beton und Betonstahl ausserhalb der Profile, bei voller Verdübelung":
        (
            "Force in [Beton:sg] and [Betonstahl:sg] outside the [Profil:pl], with full "
            "[Verdübelung:sg]"),
    "Kritische Normalkraft": "Critical [Normalkraft:sg]",
    "Kritische Normalkraft für die Bemessung": "Critical [Normalkraft:sg] for [Bemessung:sg]",
    "Kritische Normalkraft um {a}": "Critical [Normalkraft:sg] about {a}",
    "Kritische Normalkraft um {a}, mit der Länge der Stütze":
        "Critical [Normalkraft:sg] about {a}, with the length of the [Stütze:sg]",
    "Kräfte im Bruchzustand – Beton als Resultierende, Bewehrung je Element":
        "Forces in the [Bruch:sg] state – [Beton:sg] as a resultant, [Bewehrung:sg] per element",
    "Kräfte im plastischen Zustand – je Teil und Zone":
        "Forces in the plastic state – per part and zone",
    "Kräfte im plastischen Zustand – je Teil und Zone, mit f_y je Baustahl":
        "Forces in the plastic state – per part and zone, with f_y per [Baustahl:sg]",
    "Kräfte im plastischen Zustand – je Teil und Zone, volle Verdübelung":
        "Forces in the plastic state – per part and zone, full [Verdübelung:sg]",
    "Kräfte im plastischen Zustand, {seite.beschriftung}":
        "Forces in the plastic state, {seite.beschriftung}",
    "Kräfte in diesem Bruchzustand – Zug positiv, z ab Oberkante":
        "Forces in this [Bruch:sg] state – tension positive, z from the top [Rand:sg]",
    "Kräfte mal Hebelarm um die halbe Höhe": "Forces times [Hebelarm:sg] about mid-depth",
    "Kräfte mit Teilverdübelung – je Teil und Zone":
        "Forces with partial [Verdübelung:sg] – per part and zone",
    "Kräftegleichgewicht": "[Gleichgewicht:Sg] of forces",
    "Kräftegleichgewicht bei M_Ed = 0": "[Gleichgewicht:Sg] of forces at M_Ed = 0",
    "Kurve {k.kurve}: {k.grund}": "Curve {k.kurve}: {k.grund}",
    "Kurze Seite des Rechtecks": "Short side of the rectangle",
    "Kürzester Abstand zur Resistenzlinie": "Shortest distance to the interaction curve",
    "L/d_p ≤ {bd.SCHLANKHEIT:g}: die Durchbiegung muss nicht gerechnet werden (5.4.4.3).":
        "L/d_p ≤ {bd.SCHLANKHEIT:g}: the [Durchbiegung:sg] need not be calculated (5.4.4.3).",
    "L_e über {vd.L_E_BIS:g} m: volle Verdübelung verlangt":
        "L_e above {vd.L_E_BIS:g} m: full [Verdübelung:sg] required",
    "Lage der Ecke, vom Schwerpunkt aus":
        "Position of the [Ecke:sg], measured from the [Schwerpunkt:sg]",
    "Lage der plastischen Nulllinie": "Position of the plastic [Nulllinie:sg]",
    "Lage neben dem Schwerpunkt, y - y_S, {g.name}":
        "Offset from the [Schwerpunkt:sg], y - y_S, {g.name}",
    "Lage von {g.name}, vom Schwerpunkt aus":
        "Position of {g.name}, measured from the [Schwerpunkt:sg]",
    "Lange Seite des Rechtecks": "Long side of the rectangle",
    "Lineares Zusammenwirken im Stahlquerschnitt":
        "Linear interaction in the steel [Querschnitt:sg]",
    "Lotrechte Kraft der Glieder, und welche Kraft im Glied zählt":
        "Vertical force of the [Spannglied:pl], and which force in the [Spannglied:sg] counts",
    "Lotrechte Kraft der geneigten Spannglieder": "Vertical force of the inclined [Spannglied:pl]",
    "Länge der Linie": "Length of the line",
    "Länge eines Stegs": "Length of [Steg:a]",
    "Längsschub – m-k-Methode": "[Längsschub:Sg] – m-k [Verfahren:sg]",
    "Längsschubwiderstand zwischen Blech und Beton":
        "[Längsschub:Sg] [Widerstand:sg] between [Blech:sg] and [Beton:sg]",
    "Längszugkraft aus dem Druckfeld der Wände, je Wand in ihrer Mitte":
        (
            "Longitudinal [Zugkraft:sg] from the compression field of the [Wand:pl], per [Wand:sg]"
            " at its centre"),
    (
        "Massgebend ist der dickste Stab der Tragrichtung. Welche Lage die grösste Zugspannung "
        "trägt, wechselt mit dem Lastfall – bei einem Feldmoment die untere, bei einem Stützmoment"
        " die obere –, und der dickste Stab gibt die kleinste zulässige Spannung. Das liegt für "
        "beide auf der sicheren Seite."):
        (
            "The thickest bar in the spanning direction governs. Which layer carries the largest "
            "tensile [Spannung:sg] changes with the [Lastfall:sg] – the bottom one for a [Feld:sg]"
            " [Moment:sg], the top one for a [Auflager:sg] [Moment:sg] –, and the thickest bar "
            "gives the smallest permissible [Spannung:sg]. This is on the safe side for both."),
    "Massgebend: {grenzen} auf der Grenzdehnung.":
        "Governing: {grenzen} at the limiting [Dehnung:sg].",
    "Massgebend: {w.name}.": "Governing: {w.name}.",
    "Massgebend: {zustand_staebe_erg_stelle}.": "Governing: {zustand_staebe_erg_stelle}.",
    (
        "Massiges Bauteil: es wirkt nur der Beton bis 250 mm vom Rand mit, und k_t gilt für "
        "höchstens 500 mm (SIA 262:2025, 4.4.2.3.7). Unter zentrischem Zug sind alle Ränder "
        "gezogen, auch die einer Aussparung; wo zwei Betone aneinandergrenzen, ist kein Rand."):
        (
            "Massive [Bauteil:sg]: only the [Beton:sg] up to 250 mm from the [Rand:sg] "
            "contributes, and k_t applies to at most 500 mm (SIA 262:2025, 4.4.2.3.7). Under "
            "concentric tension all [Rand:pl] are in tension, including those of [Aussparung:a]; "
            "where two [Beton:pl] meet, there is no [Rand:sg]."),
    (
        "Mehrere Betone: (30) mit {self_verbund_gruppen_g}, der am wenigsten trägt (nach Vorgabe, "
        "nicht nachgeschlagen)."):
        (
            "Several [Beton:pl]: (30) with {self_verbund_gruppen_g}, the one that carries least "
            "(by default, not looked up)."),
    (
        "Mit Bügeln trägt das Fachwerk; gesucht wird ganzgradig zwischen α_min und α_max die "
        "Neigung mit dem grössten Widerstand. Ohne Normalkraft bleiben die Grenzen, wie sie "
        "eingegeben sind."):
        (
            "With [Bügel:pl], the [Fachwerk:sg] carries the [Querkraft:sg]; the inclination with "
            "the largest [Widerstand:sg] is searched in whole degrees between α_min and α_max. "
            "Without [Normalkraft:sg], the limits remain as entered."),
    "Mit charakteristischen Werten, ohne γ: {namen} – so wählt es die Tragsicherheit.":
        (
            "With [charakteristischer Wert:pl], without γ: {namen} – as chosen for the "
            "[Tragsicherheit:sg]."),
    "Mit charakteristischen Werten, ohne γ_M1: {namen} – so wählt es die Tragsicherheit.":
        (
            "With [charakteristischer Wert:pl], without γ_M1: {namen} – as chosen for the "
            "[Tragsicherheit:sg]."),
    (
        "Mit dem Spannungsblock trägt der Beton unter (1 − 0.85)·ε_c2d nichts. Unter Gebrauchslast"
        " liegt die Druckresultierende damit am Rand, und der Hebelarm wird beinahe d – die "
        "Stahlspannung kleiner, als der Querschnitt sie hat. Der Block ist ein Modell für den "
        "Bruch."):
        (
            "With the [Spannungsblock:sg], the [Beton:sg] carries nothing below (1 − 0.85)·ε_c2d. "
            "Under service [Last:pl], the compressive resultant therefore lies at the [Rand:sg], "
            "and the [Hebelarm:sg] becomes almost d – the steel [Spannung:sg] smaller than the "
            "[Querschnitt:sg] actually has. The block models the [Bruch:sg] state."),
    (
        "Mit der Handrechnung rechnet der Querschnitt wie die Resistenzlinie aus Handrechnung: der"
        " Beton als Spannungsblock, die gedrückte Bewehrung weggelassen, die Bewehrung jeder Seite"
        " zu einer Lage in ihrem Schwerpunkt zusammengefasst, und der Beton auch dort gezählt, wo "
        "der Stahl liegt."):
        (
            "With the [Handrechnung:sg], the [Querschnitt:sg] is calculated like the interaction "
            "curve from [Handrechnung:sg]: the [Beton:sg] as [Spannungsblock:sg], the "
            "[Bewehrung:sg] in compression omitted, the [Bewehrung:sg] of each side combined into "
            "one layer at its [Schwerpunkt:sg], and the [Beton:sg] also counted where the steel "
            "lies."),
    "Mit mehreren Stählen fliesst zuerst die Faser mit dem kleinsten f_y/z: {werte} N/mm³.":
        "With several steels, the fibre with the smallest f_y/z yields first: {werte} N/mm³.",
    "Mitwirkende Breite, b zwischen den theoretischen Scheibenschnittlinien":
        "Effective width, b between the theoretical intersection lines of the [Blech:pl]",
    "Mitwirkende Breiten bei Biegung, {seite.beschriftung}":
        "Effective widths in [Biegung:sg], {seite.beschriftung}",
    "Mitwirkende Breiten bei Druck": "Effective widths in compression",
    "Mitwirkende Breiten in Klasse 4": "Effective widths in class 4",
    "Moment aus der Vorspannung um {achse}": "[Moment:Sg] from [Vorspannung:sg] about {achse}",
    "Moment bei grösster Zugkraft": "[Moment:Sg] at maximum [Zugkraft:sg]",
    "Moment der lotrechten Kraft der Glieder um den Schwerpunkt":
        "[Moment:Sg] of the vertical force of the [Spannglied:pl] about the [Schwerpunkt:sg]",
    "Moment in diesem Punkt": "[Moment:Sg] at this point",
    "Moment nach Theorie 2. Ordnung um {a}": "Second-order [Moment:sg] about {a}",
    "Moment, bei dem der erste gezogene Stab σ_s,adm erreicht":
        "[Moment:Sg] at which the first bar in tension reaches σ_s,adm",
    "Momentengleichgewicht um die halbe Höhe": "[Moment:Sg] [Gleichgewicht:sg] about mid-height",
    "Momentenwiderstand bei reiner Biegung": "[Moment:Sg] [Widerstand:sg] under pure [Biegung:sg]",
    "N_Ed jenseits der reinen Normalkraft-Tragfähigkeit.":
        "N_Ed beyond the capacity under pure [Normalkraft:sg].",
    (
        "N_Ed zählt mit Vorzeichen, Zug positiv: Druck hebt das Dekompressionsmoment und "
        "entlastet, Zug macht es negativ und vergrössert die Dehnung. Da der Widerstand über m_Ed "
        "und N_Ed von der Einwirkung abhängt, wird er für jede Kombination einzeln bestimmt."):
        (
            "N_Ed counts with its sign, tension positive: compression raises the decompression "
            "[Moment:sg] and relieves, tension makes it negative and increases the [Dehnung:sg]. "
            "Since the [Widerstand:sg] depends on the [Einwirkung:sg] through m_Ed and N_Ed, it is"
            " determined separately for each combination."),
    "N_Ed übersteigt N_pl,Rd, der Querschnitt trägt nichts mehr":
        "N_Ed exceeds N_pl,Rd, the [Querschnitt:sg] carries nothing more",
    "N_Ed ≥ 0, kein Druck → kein Knicknachweis.":
        "N_Ed ≥ 0, no compression → no [Knicken:sg] [Nachweis:sg].",
    (
        "Nachgewiesen wird am verformten System. Die Ausmitte zweiter Ordnung hängt von der "
        "Krümmung ab, die Krümmung vom Moment und das Moment wieder von der Ausmitte – also wird "
        "die Folge so lange durchlaufen, bis sie einläuft. Läuft sie nicht ein, gibt es keine "
        "Gleichgewichtslage: das System knickt."):
        (
            "The [Nachweis:sg] is carried out on the deformed system. The second-order "
            "[Ausmitte:sg] depends on the [Krümmung:sg], the [Krümmung:sg] on the [Moment:sg] and "
            "the [Moment:sg] in turn on the [Ausmitte:sg] – so the sequence is iterated until it "
            "converges. If it does not converge, there is no position of [Gleichgewicht:sg]: the "
            "system buckles."),
    (
        "Nachgewiesen wird deshalb nicht der Weg, sondern das Ergebnis: dass die gefundene Ebene "
        "genau die angegebenen Schnittgrössen erzeugt. Diese Probe steht bei jedem Fall."):
        (
            "What is verified is therefore not the path but the [Ergebnis:sg]: that the plane "
            "found produces exactly the given [Schnittgrösse:pl]. This check appears for every "
            "case."),
    "Nachweis – {fall.name}": "[Nachweis:Sg] – {fall.name}",
    "Nachweis – {k.name}": "[Nachweis:Sg] – {k.name}",
    (
        "Neben M gibt es keine Gleichgewichtslage mehr: der Querschnitt nimmt N und M gerade noch "
        "auf."):
        (
            "Just beyond M there is no longer a position of [Gleichgewicht:sg]: the "
            "[Querschnitt:sg] just barely resists N and M."),
    "Negatives Moment ({seite})": "Negative [Moment:sg] ({seite})",
    "Nenner der Ersatzimperfektion": "Denominator of the [Ersatzimperfektion:sg]",
    (
        "Nicht gerechnet: das Durchstanzen unter Einzellasten (27), die Endverankerung (5.4.3.6), "
        "der Bauzustand (5.4.4.4), die Mindestbewehrung über den Stützen (5.4.4.6) und die "
        "Schwingungen (5.4.4.7)."):
        (
            "Not calculated: [Durchstanzen:sg] under [Einzellast:pl] (27), end [Verankerung:sg] "
            "(5.4.3.6), the construction stage (5.4.4.4), [Mindestbewehrung:sg] over the "
            "[Auflager:pl] (5.4.4.6) and vibrations (5.4.4.7)."),
    "Nominelle Dehnung der Zugbewehrung": "Nominal [Dehnung:sg] of the [Zugbewehrung:sg]",
    "Normalkraft aus der Vorspannung": "[Normalkraft:Sg] from [Vorspannung:sg]",
    "Normalkraft aus der Vorspannung, Druck negativ":
        "[Normalkraft:Sg] from [Vorspannung:sg], compression negative",
    "Normalkraft in diesem Punkt": "[Normalkraft:Sg] at this point",
    "Normalkraftwiderstand des Profils": "[Normalkraftwiderstand:Sg] of the [Profil:sg]",
    "Normalkraftwiderstand eines Stahlquerschnitts":
        "[Normalkraftwiderstand:Sg] of a steel [Querschnitt:sg]",
    "Normalspannung": "Normal [Spannung:sg]",
    (
        "Normalzug: die Druckdiagonalen steilen sich auf, α mindestens {ALPHA_ZUG}° (SIA 262:2025,"
        " 4.3.3.3.3)."):
        (
            "Axial tension: the [Druckdiagonale:pl] become steeper, α at least {ALPHA_ZUG}° (SIA "
            "262:2025, 4.3.3.3.3)."),
    "Nulllinie auf halber Höhe": "[Nulllinie:Sg] at mid-height",
    "Nulllinie des gerissenen Querschnitts": "[Nulllinie:Sg] of the cracked [Querschnitt:sg]",
    "Nulllinie: {richtung}; gezogen ist, wo n_y y + n_z z > {linien[0][1].v:.1f} mm.":
        "[Nulllinie:Sg]: {richtung}; in tension where n_y y + n_z z > {linien[0][1].v:.1f} mm.",
    "Nulllinien, beide mit {richtung}: {linien}.":
        "[Nulllinie:Pl], both with {richtung}: {linien}.",
    "Nächster Punkt P der Resistenzlinie": "Nearest point P of the interaction curve",
    "Ohne Betonstahl → kein Nachweis.": "Without [Betonstahl:sg] → no [Nachweis:sg].",
    "Ohne Bewehrung lässt sich nichts von Hand rechnen.":
        "Without [Bewehrung:sg], nothing can be calculated by hand.",
    "Ohne Bewehrung – {self.richtung.beschriftung}":
        "Without [Bewehrung:sg] – {self.richtung.beschriftung}",
    "Ohne Lastfall gibt es nichts zu begrenzen.":
        "Without [Lastfall:a], there is nothing to limit.",
    (
        "Ohne Moment gibt es keinen Bruchzustand im Schnitt: nachgewiesen wird die Normalkraft "
        "gegen die gleichmässige Dehnung."):
        (
            "Without [Moment:sg], there is no [Bruch:sg] state in the [Querschnitt:sg]: the "
            "[Normalkraft:sg] is verified against uniform [Dehnung:sg]."),
    (
        "Ohne Moment prüft das Werkzeug die Dübel nicht: (29) gilt dem Längsschub aus Biegung bis "
        "zum Momentennullpunkt (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "Without [Moment:sg], the tool does not check the [Dübel:pl]: (29) addresses the "
            "[Längsschub:sg] from [Biegung:sg] up to the point of zero [Moment:sg] (by default, "
            "not looked up)."),
    "Ohne Querkraft ändert sich das Moment längs des Bauteils nicht: v = 0 in jedem Schnitt.":
        (
            "Without [Querkraft:sg], the [Moment:sg] does not change along the [Bauteil:sg]: v = 0"
            " in every [Querschnitt:sg]."),
    "Ohne ausgefallene Nachweise gibt es nichts zu melden.":
        "Without [Nachweis:pl] that dropped out, there is nothing to mention.",
    "Ohne den Anteil nach Saint-Venant: der Querschnitt erfüllt Klasse 3 nicht":
        "Without the Saint-Venant part: the [Querschnitt:sg] does not meet class 3",
    "Plastische Nulllinie bei N = 0: so viel Kraft gezogen wie gedrückt":
        "Plastic [Nulllinie:sg] at N = 0: as much force in tension as in compression",
    "Plastischer Biegewiderstand": "Plastic [Biegewiderstand:sg]",
    "Plastischer Biegewiderstand bei N_Ed": "Plastic [Biegewiderstand:sg] at N_Ed",
    "Plastischer Biegewiderstand eines Stahlquerschnitts":
        "Plastic [Biegewiderstand:sg] of a steel [Querschnitt:sg]",
    "Plastischer Biegewiderstand mit β": "Plastic [Biegewiderstand:sg] with β",
    "Plastischer Biegewiderstand um {a}, {seite.beschriftung}: {_nulllinie_b_lage}":
        "Plastic [Biegewiderstand:sg] about {a}, {seite.beschriftung}: {_nulllinie_b_lage}",
    "Plastischer Momentenwiderstand, mit β gemindert":
        "Plastic [Moment:sg] [Widerstand:sg], reduced with β",
    "Plastischer Momentenwiderstand, ohne β": "Plastic [Moment:sg] [Widerstand:sg], without β",
    "Plastischer Momentenwiderstand, {seite.beschriftung}":
        "Plastic [Moment:sg] [Widerstand:sg], {seite.beschriftung}",
    "Plastischer Normalkraftwiderstand": "Plastic [Normalkraftwiderstand:sg]",
    "Plastischer Normalkraftwiderstand eines gefüllten Rohrs":
        "Plastic [Normalkraftwiderstand:sg] of a filled [Rohr:sg]",
    "Plastischer Normalkraftwiderstand im Verbund":
        "Plastic [Normalkraftwiderstand:sg] of the composite [Querschnitt:sg]",
    "Plastischer Normalkraftwiderstand mit γ = 1": "Plastic [Normalkraftwiderstand:sg] with γ = 1",
    "Plastischer Normalkraftwiderstand, Teil für Teil":
        "Plastic [Normalkraftwiderstand:sg], part by part",
    "Plastischer Normalkraftwiderstand, Teil für Teil – der Beton im gefüllten Rohr mit 1.0":
        (
            "Plastic [Normalkraftwiderstand:sg], part by part – the [Beton:sg] in the filled "
            "[Rohr:sg] with 1.0"),
    "Plastischer Normalkraftwiderstand: Σ f_d A": "Plastic [Normalkraftwiderstand:sg]: Σ f_d A",
    "Plastischer Widerstand in Klasse {klasse}": "Plastic [Widerstand:sg] in class {klasse}",
    "Plastisches Widerstandsmoment": "Plastic [Widerstandsmoment:sg]",
    "Positives Moment ({seite})": "Positive [Moment:sg] ({seite})",
    "Probe: Moment um y": "Check: [Moment:sg] about y",
    "Probe: Moment um {achse}": "Check: [Moment:sg] about {achse}",
    "Probe: Normalkraft": "Check: [Normalkraft:sg]",
    "Probe: die Ebene erzeugt die Einwirkung": "Check: the plane produces the [Einwirkung:sg]",
    "Probe: die Ebene trägt genau die Einwirkung":
        "Check: the plane resists exactly the [Einwirkung:sg]",
    "Probe: die gefundene Ebene erzeugt die Schnittgrössen":
        "Check: the plane found produces the [Schnittgrösse:pl]",
    "Quasi-ständiger Lastfall": "Quasi-permanent [Lastfall:sg]",
    "Querbewehrung y {anteil:.1f} % der Hauptbewehrung x":
        "Transverse [Bewehrung:sg] y {anteil:.1f} % of the main [Bewehrung:sg] x",
    "Querkraft der Wände": "[Querkraft:Sg] of the [Wand:pl]",
    "Querkraft der Wände neben geneigten Spanngliedern":
        "[Querkraft:Sg] of the [Wand:pl] alongside inclined [Spannglied:pl]",
    "Querkraft des Falls": "[Querkraft:Sg] of the case",
    "Querkraft tragen nur Profile – der Querschnitt hat keines.":
        "Only [Profil:pl] carry [Querkraft:sg] – the [Querschnitt:sg] has none.",
    "Querkraft tragen nur Profile – ohne Profil steht kein Querkraftwiderstand da.":
        (
            "Only [Profil:pl] carry [Querkraft:sg] – without [Profil:a] there is no "
            "[Querkraftwiderstand:sg]."),
    "Querkraft tragen nur die Profile.": "Only the [Profil:pl] carry [Querkraft:sg].",
    "Querkraft und Längsschub": "[Querkraft:Sg] and [Längsschub:sg]",
    "Querkraft und Längsschub – {analyse.name}":
        "[Querkraft:Sg] and [Längsschub:sg] – {analyse.name}",
    "Querkraft und Torsion der Schubwände": "[Querkraft:Sg] and [Torsion:sg] of the [Schubwand:pl]",
    "Querkraft über die Federn der Wände": "[Querkraft:Sg] via the springs of the [Wand:pl]",
    "Querkraft über die ganze Breite der Decke, als Betrag":
        "[Querkraft:Sg] over the entire width of the [Decke:sg], as absolute value",
    "Querkraftbewehrungsgehalt": "[Querkraftbewehrung:Sg] ratio",
    "Querkraftnachweis {richtung.beschriftung} – {querschnitt.name}":
        "[Querkraft:Sg] [Nachweis:sg] {richtung.beschriftung} – {querschnitt.name}",
    "Querkraftnachweis – {fall.name}": "[Querkraft:Sg] [Nachweis:sg] – {fall.name}",
    "Querkraftwiderstand mit Bügeln bei N_Ed = 0":
        "[Querkraftwiderstand:Sg] with [Bügel:pl] at N_Ed = 0",
    "Querkraftwiderstand mit Bügeln, das Kleinere beider Seiten":
        "[Querkraftwiderstand:Sg] with [Bügel:pl], the smaller of both sides",
    "Querkraftwiderstand mit Querkraftbewehrung":
        "[Querkraftwiderstand:Sg] with [Querkraftbewehrung:sg]",
    (
        "Querkraftwiderstand mit Querkraftbewehrung, Fachwerkmodell mit veränderlicher Neigung der"
        " Druckdiagonalen. Massgebend ist das Kleinere aus dem Widerstand der Bügel und dem der "
        "Druckdiagonalen; der Betonanteil ohne Bügel geht nicht zusätzlich ein."):
        (
            "[Querkraftwiderstand:Sg] with [Querkraftbewehrung:sg], [Fachwerkmodell:sg] with "
            "variable inclination of the [Druckdiagonale:pl]. The smaller of the [Widerstand:sg] "
            "of the [Bügel:pl] and that of the [Druckdiagonale:pl] governs; the [Beton:sg] "
            "contribution without [Bügel:pl] is not added."),
    "Querkraftwiderstand ohne Querkraftbewehrung":
        "[Querkraftwiderstand:Sg] without [Querkraftbewehrung:sg]",
    (
        "Querkraftwiderstand ohne Querkraftbewehrung. Massgebend sind die statische Höhe der "
        "gezogenen Bewehrung, die Grösstkorngrösse und die nominelle Dehnung der Zugbewehrung."):
        (
            "[Querkraftwiderstand:Sg] without [Querkraftbewehrung:sg]. The governing parameters "
            "are the [statische Höhe:sg] of the [Bewehrung:sg] in tension, the [Grösstkorn:sg] and"
            " the nominal [Dehnung:sg] of the [Zugbewehrung:sg]."),
    "Querkraftwiderstand über die Breite b: (26) mal b":
        "[Querkraftwiderstand:Sg] over the width b: (26) times b",
    "Querschnitt am verformten System": "[Querschnitt:Sg] on the deformed system",
    "Querschnittsparameter": "[Querschnitt:Sg] parameter",
    "Querschnittsparameter, von {vs.DELTA_AB:g} bis {vs.DELTA_BIS:g}":
        "[Querschnitt:Sg] parameter, from {vs.DELTA_AB:g} to {vs.DELTA_BIS:g}",
    "Rechenwahl – Kennzahlen": "[Berechnung:Sg] options – key figures",
    "Rechenwahl – Verformung (e_2d)": "[Berechnung:Sg] options – [Verformung:sg] (e_2d)",
    "Rechenwahl – Widerstand (N_Rd)": "[Berechnung:Sg] options – [Widerstand:sg] (N_Rd)",
    "Rechenwahl – {titel}": "[Berechnung:Sg] options – {titel}",
    "Reduzierte Kipplänge": "Reduced [Kipplänge:sg]",
    "Reiner Druck, gleichmässig gedehnt": "Pure compression, uniform [Dehnung:sg]",
    "Reiner Zug, gleichmässig gedehnt": "Pure tension, uniform [Dehnung:sg]",
    "Relative Schlankheit beim Kippen": "Relative [Schlankheit:sg] for [Kippen:sg]",
    "Relative Schlankheit beim Knicken": "Relative [Schlankheit:sg] for [Knicken:sg]",
    "Relative Schlankheit um {a}": "Relative [Schlankheit:sg] about {a}",
    "Resistenzlinie aus Dehnungsebenen": "Interaction curve from [Dehnung:sg] planes",
    "Resistenzlinie aus Handrechnung": "Interaction curve from [Handrechnung:sg]",
    "Resultierende Querkraft im Rundrohr": "Resultant [Querkraft:sg] in the circular [Rohr:sg]",
    "Rippenbreite": "[Rippe:Sg] width",
    "Rippenbreite einer Blechverbunddecke": "[Rippe:Sg] width of [Blechverbunddecke:a]",
    "Rippenbreite, hinterschnitten: oben, wo die Rippe am schmalsten ist":
        "[Rippe:Sg] width, re-entrant: at the top, where the [Rippe:sg] is narrowest",
    "Rippenbreite, offen: auf halber Höhe der Rippe":
        "[Rippe:Sg] width, open: at mid-height of the [Rippe:sg]",
    "Rissaktive Dicke: die kleinere Abmessung": "[Riss:Sg]-active thickness: the smaller dimension",
    "Rissaktive Dicke: die kleinere Abmessung, höchstens 500 mm":
        "[Riss:Sg]-active thickness: the smaller dimension, at most 500 mm",
    "Rissaktive Plattendicke": "[Riss:Sg]-active [Platte:sg] thickness",
    "Risskraft der gezogenen Querschnittshälfte":
        "Cracking force of the half of the [Querschnitt:sg] in tension",
    "Risskraft des ganzen Querschnitts": "Cracking force of the entire [Querschnitt:sg]",
    "Rissmoment des ungerissenen Querschnitts": "[Rissmoment:Sg] of the uncracked [Querschnitt:sg]",
    "Rissmoment des ungerissenen, vorgespannten Querschnitts":
        "[Rissmoment:Sg] of the uncracked, prestressed [Querschnitt:sg]",
    "Saint-Venant-Anteil der ideellen Kippspannung":
        "Saint-Venant part of the ideal [Kippen:sg] [Spannung:sg]",
    "Saint-Venant-Anteil, mit K = I_T": "Saint-Venant part, with K = I_T",
    "Schaftdurchmesser des Kopfbolzendübels": "Shank diameter of the headed stud",
    "Schiefe Biegung": "Biaxial [Biegung:sg]",
    "Schlankheit beim Kippen": "[Schlankheit:Sg] for [Kippen:sg]",
    "Schlankheit beim Kippen, W nach der Klasse":
        "[Schlankheit:Sg] for [Kippen:sg], W according to the class",
    "Schlankheit beim Kippen, mit Σ f_y W": "[Schlankheit:Sg] for [Kippen:sg], with Σ f_y W",
    "Schlankheit beim Knicken": "[Schlankheit:Sg] for [Knicken:sg]",
    "Schlankheit um {achse}": "[Schlankheit:Sg] about {achse}",
    "Schlankheit um {achse}, mit Σ f_y A": "[Schlankheit:Sg] about {achse}, with Σ f_y A",
    "Schlankheit um {a}": "[Schlankheit:Sg] about {a}",
    "Schnittgrössen aus der Spannungsverteilung":
        "[Schnittgrösse:Pl] from the [Spannung:sg] distribution",
    "Schon die Normalkraft allein trägt nicht":
        "The [Normalkraft:sg] alone already cannot be resisted",
    "Schon die Normalkraft allein trägt nicht: so weit müsste sie kleiner sein.":
        (
            "The [Normalkraft:sg] alone already cannot be resisted: it would have to be this much "
            "smaller."),
    "Schubbeulen des Blechs, ohne Quersteifen":
        "[Schub:Sg] buckling of the [Blech:sg], without transverse [Steife:pl]",
    "Schubfestigkeit, mit η": "[Scherfestigkeit:Sg], with η",
    "Schubfluss aus der Kraft im abgetrennten Teil":
        "[Schubfluss:Sg] from the force in the separated part",
    "Schubfluss – die Kraft im abgetrennten Teil bei M und daneben":
        "[Schubfluss:Sg] – the force in the separated part at M and next to it",
    "Schubfluss – {analyse.name}": "[Schubfluss:Sg] – {analyse.name}",
    "Schubfläche für V_{r}: der Schnitt bei {r} = {schnitt.lage:.1f} mm":
        "[Schub:Sg] area for V_{r}: the [Schnitt:sg] at {r} = {schnitt.lage:.1f} mm",
    "Schublänge einer Blechverbunddecke": "[Schub:Sg] [Spannweite:sg] of [Blechverbunddecke:a]",
    "Schublänge – der Abstand a der Einzellasten vom nächsten Auflager":
        (
            "[Schub:Sg] [Spannweite:sg] – the distance a of the [Einzellast:pl] from the nearest "
            "[Auflager:sg]"),
    "Schublänge, gleichmässig verteilt – {ls.feld.beschriftung}":
        "[Schub:Sg] [Spannweite:sg], uniformly distributed – {ls.feld.beschriftung}",
    "Schubspannung aus Torsion, in der Mitte der langen Seite":
        "[Schubspannung:Sg] from [Torsion:sg], at the middle of the long side",
    (
        "Schubspannung nach Jourawski – auf dem Schnitt quer zur Querkraft, auf dem S/b am "
        "grössten ist; S ist das statische Moment jenseits davon, b seine Breite"):
        (
            "[Schubspannung:Sg] according to Jourawski – on the [Schnitt:sg] transverse to the "
            "[Querkraft:sg] on which S/b is greatest; S is the first [Moment:sg] of area beyond "
            "it, b its width"),
    "Schubwiderstand, Betonstauchung": "[Schub:Sg] [Widerstand:sg], [Beton:sg] crushing",
    "Schubwiderstand, Versagen des Dübels":
        "[Schub:Sg] [Widerstand:sg], [Bruch:sg] of the [Dübel:sg]",
    "Schubwände und ihre Steifigkeit": "[Schubwand:Pl] and their [Steifigkeit:sg]",
    "Schwerpunkt der zusammengefassten Lage – {lage.text}":
        "[Schwerpunkt:Sg] of the combined layer – {lage.text}",
    "Schwerpunkt des Blechs über seiner Unterkante":
        "[Schwerpunkt:Sg] of the [Blech:sg] above its bottom [Kante:sg]",
    "So weit darf τ_d wachsen, mit der Torsion zusammen":
        "This is how far τ_d may increase, together with the [Torsion:sg]",
    "Spannung aus der Vorspannung an der Ecke":
        "[Spannung:Sg] from [Vorspannung:sg] at the [Ecke:sg]",
    "Spannung im ungerissenen Querschnitt": "[Spannung:Sg] in the uncracked [Querschnitt:sg]",
    "Spannung im ungerissenen Querschnitt, Nulllinie waagrecht":
        "[Spannung:Sg] in the uncracked [Querschnitt:sg], [Nulllinie:sg] horizontal",
    "Sprödes Versagen je Richtung": "Brittle [Bruch:sg] per direction",
    "Stahl fliesst (σ_s = {erg_sigma_s:.0f} N/mm²) → Vergleich über die Dehnung.":
        "Steel yields (σ_s = {erg_sigma_s:.0f} N/mm²) → comparison via the [Dehnung:sg].",
    "Stahlfläche der Linie": "Steel area of the line",
    "Stahlspannung, höchstens die Fliessgrenze":
        "Steel [Spannung:sg], at most the [Fliessgrenze:sg]",
    "Statische Höhe der Decke": "[statische Höhe:Sg] of the [Decke:sg]",
    "Statische Höhe – bis zum Schwerpunkt des Blechs":
        "[statische Höhe:Sg] – to the [Schwerpunkt:sg] of the [Blech:sg]",
    "Statisches Moment jenseits des Schnitts": "First [Moment:sg] of area beyond the [Schnitt:sg]",
    "Steifigkeit des Betons": "[Steifigkeit:Sg] of the [Beton:sg]",
    "Stossartige Einwirkung: η_t = 1.4 hebt die Bemessungswerte":
        "Impact [Einwirkung:sg]: η_t = 1.4 raises the [Bemessungswert:pl]",
    "Stützpunkte der Interpolation": "Interpolation points",
    "Teile aus Baustahl": "Parts of [Baustahl:sg]",
    "Teilung aus der Stabzahl – {q.bezeichnung}":
        "[Teilung:Sg] from the number of bars – {q.bezeichnung}",
    "Teilung in y aus der Stabzahl": "[Teilung:Sg] in y from the number of bars",
    "Teilverdübelung": "Partial [Verdübelung:sg]",
    "Torsion aus der lotrechten Kraft der Spannglieder":
        "[Torsion:Sg] from the vertical force of the [Spannglied:pl]",
    "Torsion der Wände": "[Torsion:Sg] of the [Wand:pl]",
    "Torsion der Wände neben geneigten Spanngliedern":
        "[Torsion:Sg] of the [Wand:pl] next to inclined [Spannglied:pl]",
    "Torsion in den Zellen (Bredt, mehrzellig)": "[Torsion:Sg] in the cells (Bredt, multi-cell)",
    "Torsionsbeiwert des Rechtecks": "[Torsion:Sg] coefficient of the rectangle",
    (
        "Torsionsbeiwert nach Saint-Venant: die grösste Schubspannung liegt in der Mitte der "
        "langen Seite"):
        (
            "[Torsion:Sg] coefficient according to Saint-Venant: the largest [Schubspannung:sg] "
            "occurs at the middle of the long side"),
    "Torsionswiderstandsmoment: τ_tor = T/W_T": "Torsional [Widerstandsmoment:sg]: τ_tor = T/W_T",
    "Trägheitsmoment des Druckgurts, quer zum Flansch":
        "[Trägheitsmoment:Sg] of the compression [Flansch:sg], transverse to the [Flansch:sg]",
    "Trägheitsradius": "Radius of gyration",
    "Trägheitsradius des Druckgurts": "Radius of gyration of the compression [Flansch:sg]",
    "Trägheitsradius um {a}": "Radius of gyration about {a}",
    "Um {achse}: gehalten, L_K,{achse} = 0 – kein Knicken um {achse}.":
        "About {achse}: restrained, L_K,{achse} = 0 – no [Knicken:sg] about {achse}.",
    "Um {a} trägt schon die Druckkraft allein nicht: so weit müsste sie kleiner sein.":
        (
            "About {a}, even the [Druckkraft:sg] alone is not carried: this is how much smaller it"
            " would have to be."),
    "Umlauf-Schubfluss der Zellen (Bredt)": "Circulating [Schubfluss:sg] of the cells (Bredt)",
    "Ungewollte Ausmitte": "Unintended [Ausmitte:sg]",
    "Ungewollte Ausmitte – allgemein": "Unintended [Ausmitte:sg] – general",
    (
        "Unter Zug reisst ein zu schwach bewehrter Querschnitt und versagt im selben Augenblick: "
        "die Kraft, die der Beton beim Reissen abgibt, kann die Bewehrung nicht übernehmen. "
        "Nachgewiesen wird darum, dass ihr Widerstand die Risskraft übertrifft – mit f_yd, nicht "
        "mit der zulässigen Spannung der Zwängung. Die Begrenzung massiger Bauteile auf 500 mm "
        "gilt der Rissbreite (SIA 262:2025, 4.4.2.3.7), nicht dem Widerstand: hier reisst der "
        "ganze Querschnitt."):
        (
            "Under tension, a [Querschnitt:sg] with too little [Bewehrung:sg] fails at the very "
            "instant cracking occurs: the [Bewehrung:sg] cannot take over the force that the "
            "[Beton:sg] releases on cracking. The [Nachweis:sg] therefore shows that the "
            "[Widerstand:sg] of the [Bewehrung:sg] exceeds the cracking force – with f_yd, not "
            "with the permissible [Spannung:sg] for [Zwängung:sg]. The limitation of massive "
            "[Bauteil:pl] to 500 mm concerns the [Rissbreite:sg] (SIA 262:2025, 4.4.2.3.7), not "
            "the [Widerstand:sg]: here the entire [Querschnitt:sg] is cracked."),
    (
        "Unter häufiger Einwirkung darf die Bewehrung nicht fliessen – sonst bleiben Risse und "
        "Durchbiegung dauerhaft."):
        (
            "Under frequent [Einwirkung:sg], the [Bewehrung:sg] must not yield – otherwise "
            "[Riss:pl] and [Durchbiegung:sg] remain permanently."),
    (
        "Unter quasi-ständiger Einwirkung begrenzt die Stahlspannung die Rissbreite – dieselbe "
        "Grenze wie bei der Zwängung, nur dass die Spannung hier aus den Lasten kommt und nicht "
        "aus einer aufgezwungenen Verformung."):
        (
            "Under quasi-permanent [Einwirkung:sg], the steel [Spannung:sg] limits the "
            "[Rissbreite:sg] – the same limit as for [Zwängung:sg], except that the [Spannung:sg] "
            "here comes from the [Last:pl] and not from an imposed [Verformung:sg]."),
    (
        "Verdübelung voll angenommen, wie 5.1.2.1 es tut: Stahl und Beton tragen zusammen, ohne "
        "Schlupf. Die Dübel prüft das Werkzeug, wo in der Kachel «Verdübelung» Kopfbolzendübel "
        "gewählt sind."):
        (
            "Full [Verdübelung:sg] assumed, as 5.1.2.1 does: steel and [Beton:sg] act together, "
            "without slip. The tool checks the [Dübel:pl] where headed studs are chosen in the "
            "tile “[Verdübelung:Sg]”."),
    "Vergrösserungsfaktor der Imperfektion": "Amplification factor of the imperfection",
    "Vergrösserungsfaktor um {a}": "Amplification factor about {a}",
    "Versatz des wirksamen Schwerpunkts": "Offset of the effective [Schwerpunkt:sg]",
    "Versatz: Moment der Querkraftanteile um den Schwerpunkt":
        "Offset: [Moment:sg] of the [Querkraft:sg] components about the [Schwerpunkt:sg]",
    "Verschiebung des Schwerpunkts im wirksamen Querschnitt":
        "Shift of the [Schwerpunkt:sg] in the effective [Querschnitt:sg]",
    "Verschiebung des Schwerpunkts in {achse}": "Shift of the [Schwerpunkt:sg] in {achse}",
    "Verschiebung des wirksamen Schwerpunkts in {achse}, bei Druck":
        "Shift of the effective [Schwerpunkt:sg] in {achse}, under compression",
    "Volle Verdübelung verlangt": "Full [Verdübelung:sg] required",
    (
        "Was der Holzquerschnitt aufnimmt, ohne Bezug auf einen Lastfall: je Beanspruchung allein,"
        " linear, mit den Bemessungswerten der Tabellen und η_w der Feuchteklasse – ohne "
        "stossartige Einwirkung. Knicken und Kippen gehören dem Stab und sind hier nicht dabei."):
        (
            "What the [Holz:sg] [Querschnitt:sg] resists, without reference to a [Lastfall:sg]: "
            "each [Schnittgrösse:sg] on its own, linear, with the [Bemessungswert:pl] from the "
            "tables and η_w of the [Feuchteklasse:sg] – without impact [Einwirkung:pl]. "
            "[Knicken:Sg] and [Kippen:sg] belong to the [Stab:sg] and are not included here."),
    (
        "Was der Stahlquerschnitt aufnimmt, ohne Bezug auf einen Lastfall: die Querschnittsklasse "
        "bei Druck und bei Biegung, die Widerstände des Querschnitts gegen Zug, Druck und Biegung "
        "und, mit Profilen, gegen Querkraft. Knicken und Kippen gehören dem Stab und sind hier "
        "nicht dabei."):
        (
            "What the steel [Querschnitt:sg] resists, without reference to a [Lastfall:sg]: the "
            "[Querschnitt:sg] class in compression and in [Biegung:sg], the [Widerstand:pl] of the"
            " [Querschnitt:sg] to tension, compression and [Biegung:sg] and, with [Profil:pl], to "
            "[Querkraft:sg]. [Knicken:Sg] and [Kippen:sg] belong to the [Stab:sg] and are not "
            "included here."),
    (
        "Was der Verbundquerschnitt aufnimmt, ohne Bezug auf einen Lastfall: die Widerstände gegen"
        " Zug, Druck und Biegung, plastisch nach SIA 264, und mit Profilen gegen Querkraft – die "
        "trägt der Stahl allein (4.3.2.2). Mit Kopfbolzendübeln dazu, was einer trägt. Knicken und"
        " Kippen gehören dem Träger und sind hier nicht dabei."):
        (
            "What the composite [Querschnitt:sg] resists, without reference to a [Lastfall:sg]: "
            "the [Widerstand:pl] to tension, compression and [Biegung:sg], plastic according to "
            "SIA 264, and, with [Profil:pl], to [Querkraft:sg] – carried by the steel alone "
            "(4.3.2.2). With headed studs, also what one stud carries. [Knicken:Sg] and "
            "[Kippen:sg] belong to the [Träger:sg] and are not included here."),
    (
        "Was die Blechverbunddecke aufnimmt, ohne Bezug auf einen Lastfall: die Widerstände gegen "
        "Zug, Druck und Biegung, plastisch wie im Verbundträger, gegen Querkraft und gegen den "
        "Längsschub zwischen Blech und Beton nach der m-k-Methode – alle über die ganze "
        "gezeichnete Breite b. Dazu die Schlankheit L/d_p: bis 26 muss die Durchbiegung nicht "
        "gerechnet werden."):
        (
            "What the [Blechverbunddecke:sg] resists, without reference to a [Lastfall:sg]: the "
            "[Widerstand:pl] to tension, compression and [Biegung:sg], plastic as in the composite"
            " [Träger:sg], to [Querkraft:sg] and to [Längsschub:sg] between [Blech:sg] and "
            "[Beton:sg] using the m-k [Verfahren:sg] – all over the full drawn width b. In "
            "addition the [Schlankheit:sg] L/d_p: up to 26, the [Durchbiegung:sg] need not be "
            "calculated."),
    "Was die Dübel bis zum Momentennullpunkt tragen":
        "What the [Dübel:pl] carry up to the point of zero [Moment:sg]",
    "Was die Dübel eines Lastfalls erlauben, rechnet sein Nachweis.":
        "What the [Dübel:pl] of a [Lastfall:sg] allow is calculated in its [Nachweis:sg].",
    "Was die Dübel tragen – weniger als N_c,f": "What the [Dübel:pl] carry – less than N_c,f",
    "Was die Wände tragen: die Last ohne die lotrechte Kraft der Glieder":
        (
            "What the [Wand:pl] carry: the [Last:sg] without the vertical force of the "
            "[Spannglied:pl]"),
    "Was die Wände von T tragen": "What the [Wand:pl] carry of T",
    "Was die Wände von V_z tragen": "What the [Wand:pl] carry of V_z",
    "Was die Zellen tragen": "What the cells carry",
    "Weiteste Faser": "Outermost fibre",
    "Weiteste Faser von der Nulllinie": "Outermost fibre from the [Nulllinie:sg]",
    "Welche Stäbe welche Grenze haben": "Which bars have which limit",
    "Welche Werte angesetzt werden": "Which values are used",
    "Werkstoff": "[Werkstoff:Sg]",
    "Werkstoffgesetze der Verformung": "[Werkstoffgesetz:Pl] for the [Verformung:sg]",
    "Werkstoffgesetze im Gebrauchszustand": "[Werkstoffgesetz:Pl] in the service state",
    "Werkstoffgesetze im gerissenen Zustand": "[Werkstoffgesetz:Pl] in the cracked state",
    "Werkstoffgesetze – {titel}": "[Werkstoffgesetz:Pl] – {titel}",
    "Werte des Holzquerschnitts": "Values of the [Holz:sg] [Querschnitt:sg]",
    "Wertigkeit im gerissenen Zustand": "Modular ratio in the cracked state",
    "Widerstand der Bügel{zug}": "[Widerstand:Sg] of the [Bügel:pl]{zug}",
    "Widerstand der Druckdiagonalen{zug}": "[Widerstand:Sg] of the [Druckdiagonale:pl]{zug}",
    "Widerstand einer Wand (Fachwerk, ihre Länge l als Hebelarm)":
        "[Widerstand:Sg] of a [Wand:sg] ([Fachwerk:sg], its length l as [Hebelarm:sg])",
    "Widerstand im normierten Diagramm": "[Widerstand:Sg] in the normalised [Diagramm:sg]",
    "Widerstand in Klasse 4, am wirksamen Querschnitt":
        "[Widerstand:Sg] in class 4, on the effective [Querschnitt:sg]",
    "Widerstand in der Richtung der Einwirkung":
        "[Widerstand:Sg] in the direction of the [Einwirkung:sg]",
    "Widerstand um {g.verstaerkt} mal 1 − N_Ed/N_cr,{g.verstaerkt}":
        "[Widerstand:sg] about {g.verstaerkt} times 1 − N_Ed/N_cr,{g.verstaerkt}",
    "Widerstandsbeiwert der Verdübelung": "[Widerstandsbeiwert:Sg] of the [Verdübelung:sg]",
    "Widerstandsbeiwert für Verbund": "[Widerstandsbeiwert:Sg] for composite construction",
    "Widerstandsbeiwert für Verbund, auch mit charakteristischen Werten":
        (
            "[Widerstandsbeiwert:Sg] for composite construction, also with [charakteristischer "
            "Wert:pl]"),
    "Widerstandsbeiwert, auch mit charakteristischen Werten":
        "[Widerstandsbeiwert:Sg], also with [charakteristischer Wert:pl]",
    "Widerstandsmoment bis zur weitesten Faser": "[Widerstandsmoment:Sg] to the outermost fibre",
    "Widerstandsmoment bis zur weitesten Faser, {stahl}":
        "[Widerstandsmoment:Sg] to the outermost fibre, {stahl}",
    "Widerstandsmoment zum gezogenen Rand, Nulllinie waagrecht":
        "[Widerstandsmoment:Sg] to the tension [Rand:sg], [Nulllinie:sg] horizontal",
    "Widerstandsmoment zum gezogensten Betonpunkt":
        "[Widerstandsmoment:Sg] to the most highly tensioned point of the [Beton:sg]",
    "Widerstände in Klasse {x.klasse}: {wie}.": "[Widerstand:Pl] in class {x.klasse}: {wie}.",
    "Wie die Dehnungsebene gefunden wird": "How the [Dehnung:sg] plane is found",
    "Wie weit das Moment wachsen darf": "How far the [Moment:sg] may increase",
    "Wirksame Fläche": "Effective area",
    "Wirksame Fläche bei Druck": "Effective area under compression",
    "Wirksame Höhe, um die Einlage vermindert": "Effective height, reduced by the embedded item",
    "Wirksame Zugfestigkeit": "Effective [Zugfestigkeit:sg]",
    "Wirksamer Elastizitätsmodul": "Effective [Elastizitätsmodul:sg]",
    "Wirksamer Elastizitätsmodul des Betons": "Effective [Elastizitätsmodul:sg] of the [Beton:sg]",
    "Wirksamer Elastizitätsmodul von {w.name}, mit dem Kriechen":
        "Effective [Elastizitätsmodul:sg] of {w.name}, with [Kriechen:sg]",
    "Wirksamer Elastizitätsmodul {stoff.name}": "Effective [Elastizitätsmodul:sg] {stoff.name}",
    "Wirksamer Modul der Parabel": "Effective modulus of the parabola",
    "Wirksames Trägheitsmoment": "Effective [Trägheitsmoment:sg]",
    "Wirksames Widerstandsmoment": "Effective [Widerstandsmoment:sg]",
    "Wirksames Widerstandsmoment, {seite.beschriftung}":
        "Effective [Widerstandsmoment:sg], {seite.beschriftung}",
    (
        "Wächst das Moment längs des Bauteils, wächst auch die Kraft im Teil, den ein Schnitt "
        "abtrennt. Was sie auf einer Länge Δx gewinnt, kommt durch den Schnitt: der Schubfluss v ="
        " ΔF′/Δx, mit ΔM = V·Δx. F′ ist die Kraft im abgetrennten Teil, aus zwei Dehnungsebenen "
        "des ganzen Querschnitts – gerissen, mit waagrechter Nulllinie und der Rechenwahl des "
        "Falls. Elastisch ist das V·S′/I."):
        (
            "If the [Moment:sg] grows along the [Bauteil:sg], the force in the part separated by a"
            " cut grows as well. What it gains over a length Δx passes through the cut: the "
            "[Schubfluss:sg] v = ΔF′/Δx, with ΔM = V·Δx. F′ is the force in the separated part, "
            "from two [Dehnung:sg] planes of the whole [Querschnitt:sg] – cracked, with a "
            "horizontal [Nulllinie:sg] and the [Berechnung:sg] options of the case. Elastically, "
            "this is V·S′/I."),
    "Wölbanteil der ideellen Kippspannung":
        "Warping component of the elastic critical [Kippen:sg] [Spannung:sg]",
    "Wölbanteil: Knickspannung des Druckgurts nach Euler":
        "Warping component: Euler [Knicken:sg] [Spannung:sg] of the compression [Flansch:sg]",
    "Zelle": "Cell",
    "Zelle {k}": "Cell {k}",
    (
        "Zu jedem Moment wird die Dehnungsebene gesucht, die es im Gleichgewicht hält; aus deren "
        "Krümmung folgt die nächste Ausmitte. Begonnen wird mit e_2d = 0, also ohne Verformung."):
        (
            "For each [Moment:sg], the [Dehnung:sg] plane that keeps it in [Gleichgewicht:sg] is "
            "sought; its [Krümmung:sg] gives the next [Ausmitte:sg]. The iteration starts with "
            "e_2d = 0, i.e. without [Verformung:sg]."),
    "Zug im Holz": "Tension in [Holz:sg]",
    "Zugehöriges Moment": "Associated [Moment:sg]",
    "Zugfestigkeit des Dübels, höchstens 500 N/mm²":
        "[Zugfestigkeit:Sg] of the [Dübel:sg], at most 500 N/mm²",
    "Zugrichtung n = ({n[0]:.3f}; {n[1]:.3f}), {winkel:.1f}° gegen die y-Achse":
        "Tension direction n = ({n[0]:.3f}; {n[1]:.3f}), {winkel:.1f}° to the y [Achse:sg]",
    "Zugspannung": "Tensile [Spannung:sg]",
    "Zugwiderstand der Bewehrung": "Tensile [Widerstand:sg] of the [Bewehrung:sg]",
    "Zugwiderstand der Lage": "Tensile [Widerstand:sg] of the layer",
    "Zugwiderstand eines Holzquerschnitts":
        "Tensile [Widerstand:sg] of a [Holz:sg] [Querschnitt:sg]",
    "Zugwiderstand, am gezeichneten Querschnitt":
        "Tensile [Widerstand:sg], on the drawn [Querschnitt:sg]",
    "Zugwiderstand, Σ A · f je Werkstoff": "Tensile [Widerstand:sg], Σ A · f per [Werkstoff:sg]",
    "Zugwiderstand, Σ f A je Werkstoff": "Tensile [Widerstand:sg], Σ f A per [Werkstoff:sg]",
    "Zugwiderstand: Σ A · f gezogen": "Tensile [Widerstand:sg]: Σ A · f in tension",
    "Zulässige Dehnung": "Permissible [Dehnung:sg]",
    "Zulässige Stahlspannung": "Permissible steel [Spannung:sg]",
    "Zulässige Stahlspannung (Rissbreite w_nom = {w_formatiert} mm)":
        "Permissible steel [Spannung:sg] ([Rissbreite:sg] w_nom = {w_formatiert} mm)",
    "Zulässige Stahlspannung (normale Anforderung)":
        "Permissible steel [Spannung:sg] (normal requirement)",
    "Zusammengefasste Bewehrung": "Combined [Bewehrung:sg]",
    "Zuwachs des Moments über Δx": "Increase in the [Moment:sg] over Δx",
    "Zweiachsig: beide Achsen linear zusammen": "Biaxial: both [Achse:pl] combined linearly",
    (
        "Zweiachsige Biegung: für (51) mit η = 1 – σ_cr,D = {m.sigma_cr:.1f} N/mm², λ̄_D = "
        "{m.lam:.3f}, χ_D = {m.chi:.3f}."):
        (
            "Biaxial [Biegung:sg]: for (51) with η = 1 – σ_cr,D = {m.sigma_cr:.1f} N/mm², λ̄_D = "
            "{m.lam:.3f}, χ_D = {m.chi:.3f}."),
    (
        "Zweitens die Werkstoffgesetze: jeder Baustoff rechnet mit seinen Werten, wie oben gewählt"
        " – charakteristisch ohne Teilsicherheitsbeiwerte, mit Bemessungswerten mit ihnen. Ein "
        "Stahl mit f_yd hat sein Plateau dort: eine Stahlspannung darüber gibt es bei ihm nicht, "
        "und eine Grenze darüber kann nicht überschritten werden."):
        (
            "Second, the [Werkstoffgesetz:pl]: each [Werkstoff:sg] is calculated with its own "
            "values, as chosen above – characteristic ones without [Partialfaktor:pl], "
            "[Bemessungswert:pl] with them. A steel with f_yd has its plateau there: a steel "
            "[Spannung:sg] above it does not occur for it, and a limit above it cannot be "
            "exceeded."),
    (
        "Zweitens die Werkstoffgesetze: sie rechnen hier mit den Bemessungswerten f_cd und f_yd. "
        "Das Plateau des Stahls liegt damit bei f_yd – eine Stahlspannung darüber gibt es nicht, "
        "und eine Grenze darüber kann nicht überschritten werden."):
        (
            "Second, the [Werkstoffgesetz:pl]: here they use the [Bemessungswert:pl] f_cd and "
            "f_yd. The plateau of the steel is thus at f_yd – there is no steel [Spannung:sg] "
            "above it, and a limit above it cannot be exceeded."),
    (
        "Zweitens die Werkstoffgesetze: sie rechnen ohne Teilsicherheitsbeiwerte. Der Stahl ist "
        "linear bis f_yk und fliesst dann, der Beton trägt höchstens f_ck. Die Norm verlangt im "
        "Gebrauch Mittelwerte (SIA 262:2025, 4.4.1.2). Einen Mittelwert der Fliessgrenze nennt sie"
        " nicht, darum f_yk. Beim Beton wäre es f_cm, das höher liegt: mit f_ck kommt der Beton "
        "früher an seine Grenze, und die Stahlspannung wird eher grösser – das liegt auf der "
        "sicheren Seite. Läge das Plateau des Stahls bei f_yd, bliebe jede Stahlspannung darunter,"
        " und eine Grenze darüber könnte nie überschritten werden."):
        (
            "Second, the [Werkstoffgesetz:pl]: they are used without [Partialfaktor:pl]. The steel"
            " is linear up to f_yk and then yields; the [Beton:sg] carries at most f_ck. For "
            "[Gebrauchstauglichkeit:sg], the [Norm:sg] requires [Mittelwert:pl] (SIA 262:2025, "
            "4.4.1.2). It gives no [Mittelwert:sg] of the [Fliessgrenze:sg], hence f_yk. For the "
            "[Beton:sg] it would be f_cm, which is higher: with f_ck the [Beton:sg] reaches its "
            "limit earlier, and the steel [Spannung:sg] tends to be larger – this is on the safe "
            "side. If the plateau of the steel were at f_yd, every steel [Spannung:sg] would stay "
            "below it, and a limit above it could never be exceeded."),
    "aus der Vorspannung, an der Ecke": "from [Vorspannung:sg], at the [Ecke:sg]",
    (
        "beide {suche.wie}; beide beginnen bei der Ebene, die zuletzt gefunden wurde, und grenzen "
        "die Stelle von dort mit wachsenden Schritten ein"):
        (
            "both {suche.wie}; both start from the plane found last and narrow down the location "
            "from there in growing steps"),
    "beider Stege": "of both [Steg:pl]",
    "beim Kippen": "for [Kippen:sg]",
    (
        "d wird von der gedrückten Randfaser aus gemessen: bei den unteren Lagen von der "
        "Oberkante, bei den oberen von der Unterkante. Grundbewehrung und Zulage einer Lage zählen"
        " mit ihrem gemeinsamen Schwerpunkt."):
        (
            "d is measured from the extreme compression fibre: for the bottom layers from the top "
            "face, for the top layers from the bottom face. [Grundbewehrung:Sg] and [Zulage:sg] of"
            " a layer count with their common [Schwerpunkt:sg]."),
    (
        "d_v = {d_v:.1f} mm ≤ 0 – die Einlage reicht über die ganze statische Höhe → ohne Bügel "
        "kein Querkraftwiderstand."):
        (
            "d_v = {d_v:.1f} mm ≤ 0 – the embedded item extends over the full [statische Höhe:sg] "
            "→ without [Bügel:pl] no [Querkraftwiderstand:sg]."),
    "den Querschnitt": "of the [Querschnitt:sg]",
    "der Baustahl": "the [Baustahl:sg]",
    "der Stahl mit dem Kammerbeton": "the steel with the [Beton:sg] between the [Flansch:pl]",
    "des Stegs": "of the [Steg:sg]",
    "elastisch (5.2.9)": "elastic (5.2.9)",
    (
        "f_d gedrückt mit der Wahl der Tragsicherheit, f_k mit γ = 1; der Beton {beton}, ohne die "
        "Fläche von Profil und Stäben."):
        (
            "f_d in compression as chosen for [Tragsicherheit:sg], f_k with γ = 1; the [Beton:sg] "
            "{beton}, without the area of the [Profil:sg] and the bars."),
    "f_k ist {kennwerte}; γ ist {beiwerte}.": "f_k is {kennwerte}; γ is {beiwerte}.",
    (
        "f_u = {k.f_u:g} N/mm² angegeben; (31) rechnet mit höchstens {vd.F_U_HOECHSTENS:g} N/mm² "
        "(6.1.2.1)."):
        "f_u = {k.f_u:g} N/mm² entered; (31) uses at most {vd.F_U_HOECHSTENS:g} N/mm² (6.1.2.1).",
    "f_y in der Dicke der Gruppe": "f_y at the thickness of the group",
    (
        "hier nicht mitgezählt – N_Riss gilt ohne Vorspannung, N_s,adm nur mit dem Betonstahl. Den"
        " Spannstahl mitzuzählen liesse {REFERENZ_SPANNSTAHL} zu; das Werkzeug tut es noch nicht."):
        (
            "not counted here – N_Riss applies without [Vorspannung:sg], N_s,adm only with the "
            "[Betonstahl:sg]. {REFERENZ_SPANNSTAHL} would allow counting the [Spannstahl:sg]; the "
            "tool does not do so yet."),
    "häufig": "frequent",
    "häufiger": "frequent",
    "im gefüllten Rohr mit {vs.ROHR_FAKTOR:.1f} f_ck (5.3.2.5)":
        "in the filled [Rohr:sg] with {vs.ROHR_FAKTOR:.1f} f_ck (5.3.2.5)",
    "in der Kachel «Längsschub»": "in the tile “[Längsschub:Sg]”",
    "kein Gleichgewicht": "no [Gleichgewicht:sg]",
    "keine Querbewehrung y": "no transverse [Bewehrung:sg] y",
    "mit Verbund bis zur Fliessgrenze": "bonded, up to the [Fliessgrenze:sg]",
    (
        "nicht mitgezählt, weder ihre Vorspannung in N_Riss noch ihr Widerstand. Beides liesse "
        "{Zugversagen.REFERENZ} zu; das Werkzeug tut es noch nicht."):
        (
            "not counted, neither their [Vorspannung:sg] in N_Riss nor their [Widerstand:sg]. "
            "{Zugversagen.REFERENZ} would allow both; the tool does not do so yet."),
    "ohne Einwirkung": "without [Einwirkung:sg]",
    "ohne Verbund die Kraft nach dem Spannen": "unbonded, the force after stressing",
    "plastisch": "plastic",
    "reiner Druck, gleichmässig": "pure compression, uniform",
    "reiner Zug, gleichmässig": "pure tension, uniform",
    "trägt V_z mit → P∞": "helps carry V_z → P∞",
    "{achse.widerstand} aus den Teilkräften": "{achse.widerstand} from the partial forces",
    "{b.gleichung}: Normalkraft allein": "{b.gleichung}: [Normalkraft:sg] alone",
    "{b.gleichung}: schon N_Ed allein überschreitet die Gleichung.":
        "{b.gleichung}: N_Ed alone already exceeds the equation.",
    "{b.gleichung}: wie weit die Momente wachsen dürfen":
        "{b.gleichung}: how far the [Moment:pl] may increase",
    "{beschriftung}: je Wand": "{beschriftung}: per [Wand:sg]",
    (
        "{f.rippen} Rippen im Abstand b_s = {f.b_s:g} mm, {hinterschnitten_if_f}; h = {f.h:g} mm, "
        "h_p = {f.h_p:g} mm, b_o = {f.b_o:g} mm, b_u = {f.b_u:g} mm, A_p = {f.A_p:g} mm² je m nach"
        " dem Datenblatt."):
        (
            "{f.rippen} [Rippe:pl] at a spacing of b_s = {f.b_s:g} mm, {hinterschnitten_if_f}; h ="
            " {f.h:g} mm, h_p = {f.h_p:g} mm, b_o = {f.b_o:g} mm, b_u = {f.b_u:g} mm, A_p = "
            "{f.A_p:g} mm² per m according to the data sheet."),
    "{g.name}: verschmiert, als Stäbe mit 150 mm Teilung":
        "{g.name}: smeared, as bars with 150 mm [Teilung:sg]",
    "{name} gezogen {zug:.1f} N/mm²": "{name} in tension {zug:.1f} N/mm²",
    "{nummer}, {faktor}: ohne Moment – die Normalkraft dürfte das {g.alpha:.3f}-fache sein":
        (
            "{nummer}, {faktor}: without [Moment:sg] – the [Normalkraft:sg] could be multiplied by"
            " {g.alpha:.3f}"),
    (
        "{nummer}, {faktor}: schon die Normalkraft allein trägt nicht – sie dürfte das "
        "{g.alpha_N:.3f}-fache sein."):
        (
            "{nummer}, {faktor}: even the [Normalkraft:sg] alone is not carried – it could only be"
            " multiplied by {g.alpha_N:.3f}."),
    "{nummer}, {faktor}: wie weit die Momente wachsen dürfen":
        "{nummer}, {faktor}: how far the [Moment:pl] may increase",
    "{nummer}. Lage ohne Bewehrung → kein Nachweis.":
        "Layer {nummer} without [Bewehrung:sg] → no [Nachweis:sg].",
    (
        "{n}. Lage: zwischen den Stäben bleibt kein Platz, lichter Abstand {_mm_licht} mm "
        "({REFERENZ_ABSTAND})."):
        (
            "Layer {n}: no space remains between the bars, clear spacing {_mm_licht} mm "
            "({REFERENZ_ABSTAND})."),
    (
        "{omega.symbol} = {omega.groesse.si:.2f}: ab ρ′ = 5 % gibt (104) keinen positiven Faktor →"
        " kein Nachweis."):
        (
            "{omega.symbol} = {omega.groesse.si:.2f}: from ρ′ = 5 %, (104) gives no positive "
            "factor → no [Nachweis:sg]."),
    (
        "{querkraft} über der Hälfte von V_Rd: was die Bleche, in denen sie steht, für Normalkraft"
        " und Biegung verlieren"):
        (
            "{querkraft} above half of V_Rd: what the [Blech:pl] in which it acts lose for "
            "[Normalkraft:sg] and [Biegung:sg]"),
    (
        "{s.lage.beschreibung}, {s.art.value}: so kennt Tabelle 7 den Querschnitt "
        "({vs.REFERENZ_ART})."):
        (
            "{s.lage.beschreibung}, {s.art.value}: this is how Table 7 classifies the "
            "[Querschnitt:sg] ({vs.REFERENZ_ART})."),
    "{s.name}: so lang trennt er Material von Material":
        "{s.name}: the length over which it separates [Material:sg] from [Material:sg]",
    "{seite.beschriftung}: kein gezogener Stab → x/d null.":
        "{seite.beschriftung}: no bar in tension → x/d zero.",
    "{self.THEMA}, je Stab": "{self.THEMA}, per bar",
    "{stand_rstrip} → kein Schubfluss.": "{stand_rstrip} → no [Schubfluss:sg].",
    "{titel}, Nulllinie gekippt": "{titel}, [Nulllinie:sg] inclined",
    "{titel}, {wie}, je Baustahl mit seinem f_y": "{titel}, {wie}, each [Baustahl:sg] with its f_y",
    "{titel}: die Linie trifft {achse.gegen.name} = 0 nicht.":
        "{titel}: the line does not reach {achse.gegen.name} = 0.",
    "{titel}: je Baustahl": "{titel}: per [Baustahl:sg]",
    "{titel}: je Werkstoff": "{titel}: per [Werkstoff:sg]",
    "{wd.ROHR_KLASSE_4} Der Widerstand steht darum auf null.":
        "{wd.ROHR_KLASSE_4} The [Widerstand:sg] is therefore set to zero.",
    "{wo} gezogen, wo n_y y + n_z z > {v:.1f} mm":
        "{wo} in tension where n_y y + n_z z > {v:.1f} mm",
    "{x.gleichung} um {a}: die Druckkraft allein":
        "{x.gleichung} about {a}: the [Druckkraft:sg] alone",
    "{x.gleichung} um {a}: schon die Druckkraft allein trägt nicht":
        "{x.gleichung} about {a}: even the [Druckkraft:sg] alone is not carried",
    "{x.gleichung} um {a}: wie weit die Momente wachsen dürfen":
        "{x.gleichung} about {a}: how far the [Moment:pl] may increase",
    "|N_Ed| erreicht N_cr,eff,{a}: die Stütze knickt aus, k wächst ohne Grenze.":
        "|N_Ed| reaches N_cr,eff,{a}: the [Stütze:sg] buckles, k grows without limit.",
    (
        "Über alles h × b = {h:.0f} × {b:.0f} mm, h/b = {s.hb:.2f} – zulässig von {vs.HB_AB:g} bis"
        " {vs.HB_BIS:g} ({vs.REFERENZ_HB})."):
        (
            "Overall h × b = {h:.0f} × {b:.0f} mm, h/b = {s.hb:.2f} – permissible from "
            "{vs.HB_AB:g} to {vs.HB_BIS:g} ({vs.REFERENZ_HB})."),
    "ΔN aus Querkraft und Torsion": "ΔN from [Querkraft:sg] and [Torsion:sg]",
    "α = {alpha_min}° … {alpha_max}° ganzgradig → grösster Widerstand bei α = {alpha}°.":
        (
            "α = {alpha_min}° … {alpha_max}° in whole degrees → largest [Widerstand:sg] at α = "
            "{alpha}°."),
    "γ_a = γ_M1 des Baustahls": "γ_a = γ_M1 of the [Baustahl:sg]",
    "λ_rel,m nicht über 0.75: der Stab kippt nicht, k_m = 1":
        "λ_rel,m not above 0.75: the [Stab:sg] does not buckle laterally, k_m = 1",
    "λ_rel,m über 1.4": "λ_rel,m above 1.4",
    "λ_rel,{a} nicht über {knapp_gl_lambda_0}: der Stab knickt nicht, k_c = 1":
        "λ_rel,{a} not above {knapp_gl_lambda_0}: the [Stab:sg] does not buckle, k_c = 1",
    (
        "τ_cd bleibt ein Bemessungswert, auch wo die Tragsicherheit den Beton charakteristisch "
        "rechnet: (26) nennt nur ihn (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "τ_cd remains a [Bemessungswert:sg], even where the [Beton:sg] is taken with "
            "[charakteristischer Wert:pl] for [Tragsicherheit:sg]: (26) gives only this value (by "
            "default, not looked up)."),
    (
        "ψ zählt beim Holz nicht: (37) und (38) nehmen das grösste Moment im Stab, wie es oben "
        "steht."):
        (
            "ψ does not count for [Holz:sg]: (37) and (38) take the largest [Moment:sg] in the "
            "[Stab:sg], as stated above."),
    "Unten liegen verschiedene Stähle – je Seite eine Lage im Schwerpunkt gibt es nur mit einem.":
        (
            "Bottom: different steels are present – a single layer per side at the "
            "[Schwerpunkt:sg] is only possible with one steel."),
    "Oben liegen verschiedene Stähle – je Seite eine Lage im Schwerpunkt gibt es nur mit einem.":
        (
            "Top: different steels are present – a single layer per side at the [Schwerpunkt:sg] "
            "is only possible with one steel."),
    "Links liegen verschiedene Stähle – je Seite eine Lage im Schwerpunkt gibt es nur mit einem.":
        (
            "Left: different steels are present – a single layer per side at the [Schwerpunkt:sg] "
            "is only possible with one steel."),
    (
        "Rechts liegen verschiedene Stähle – je Seite eine Lage im Schwerpunkt gibt es nur mit "
        "einem."):
        (
            "Right: different steels are present – a single layer per side at the [Schwerpunkt:sg]"
            " is only possible with one steel."),
    "Unten: {was} – die Norm sieht mindestens {quer_anteil:.0f} % vor ({REFERENZ_QUER}).":
        "Bottom: {was} – the [Norm:sg] requires at least {quer_anteil:.0f} % ({REFERENZ_QUER}).",
    "Oben: {was} – die Norm sieht mindestens {quer_anteil:.0f} % vor ({REFERENZ_QUER}).":
        "Top: {was} – the [Norm:sg] requires at least {quer_anteil:.0f} % ({REFERENZ_QUER}).",
    "die Nulllinie {abstand:.1f} mm von der Mitte zur gedrückten Seite":
        "the [Nulllinie:sg] {abstand:.1f} mm from the centre towards the compressed side",
    "die Nulllinie {abstand:.1f} mm von der Mitte zur gezogenen Seite":
        "the [Nulllinie:sg] {abstand:.1f} mm from the centre towards the tension side",
    "Neigung, {name}": "Inclination, {name}",
    "beide {suche.wie}": "both {suche.wie}",
    "hinterschnitten": "re-entrant",
    "offen": "open",
    "mit {faktor:g} f_ck": "with {faktor:g} f_ck",
    "{querkraft}: {V_Ed} kN ≤ 0.5 · {V_Rd} kN – sie mindert nichts.":
        "{querkraft}: {V_Ed} kN ≤ 0.5 · {V_Rd} kN – it reduces nothing.",
    "(15) um {a}": "(15) about {a}",
    "(24) um {a}: N_Ed erreicht N_cr,eff": "(24) about {a}: N_Ed reaches N_cr,eff",
    "(25) um {a}": "(25) about {a}",
    "(25) zweiachsig": "(25) biaxial",
    "(62) und (63)": "(62) and (63)",
    "Betonstauchung, {name}": "[Beton:Sg] crushing, {name}",
    "Biegung, {seite.beschriftung}": "[Biegung:Sg], {seite.beschriftung}",
    "Druckwiderstand, {wie}": "Compressive [Widerstand:sg], {wie}",
    "Zugwiderstand, {wie}": "Tensile [Widerstand:sg], {wie}",
    "Klasse {klasse}, massgebend {massgebend}, bei N_Ed = {N:.1f} kN.":
        "Class {klasse}, governing {massgebend}, at N_Ed = {N:.1f} kN.",
    "Klasse {klasse}, massgebend {massgebend}.": "Class {klasse}, governing {massgebend}.",
    "M_{a} (nachgewiesen)": "M_{a} (verified)",
    "N (nachgewiesen)": "N (verified)",
    "N_Ed = {N} kN (Zug) → α_min = {alpha_min}°, α_max = {alpha_max}°.":
        "N_Ed = {N} kN (tension) → α_min = {alpha_min}°, α_max = {alpha_max}°.",
    "Querkraftwiderstand ohne Bügel bei M_Ed = 0, das Kleinere beider Seiten":
        "[Querkraftwiderstand:Sg] without [Bügel:pl] at M_Ed = 0, the smaller of both sides",
    "Querkraftwiderstand ohne Bügel bei M_Ed = M_Rd, das Kleinere beider Seiten":
        "[Querkraftwiderstand:Sg] without [Bügel:pl] at M_Ed = M_Rd, the smaller of both sides",
    "Um {a}": "About {a}",
    "um {a}": "about {a}",
    "Widerstand, {seite.beschriftung}": "[Widerstand:Sg], {seite.beschriftung}",
    "Widerstandsmoment, {seite.beschriftung}": "[Widerstandsmoment:Sg], {seite.beschriftung}",
    "|m_Ed| = {m_Ed} kNm ≤ m_Dd = {m_Dd} kNm → ungerissen, ε_v = 0.":
        "|m_Ed| = {m_Ed} kNm ≤ m_Dd = {m_Dd} kNm → uncracked, ε_v = 0.",
    "quasi-ständiger": "quasi-permanent",
    "wirkt V_z entgegen → P_max": "acts against V_z → P_max",
    "x/d = {verhaeltnis:.3f} gegen {grenze:.3f}.": "x/d = {verhaeltnis:.3f} against {grenze:.3f}.",
    "{beschriftung}, allein – massgebend {wand}": "{beschriftung}, alone – governing {wand}",
    "{gleichung} um {a}, bei N_Ed = {N:.1f} kN.": "{gleichung} about {a}, at N_Ed = {N:.1f} kN.",
    "{gleichung} um {a}.": "{gleichung} about {a}.",
    "{glieder}.": "{glieder}.",
    "{name} (y = {y:.0f} mm, z = {z:.0f} mm)": "{name} (y = {y:.0f} mm, z = {z:.0f} mm)",
    "{name}, bei N_Ed = {N:.1f} kN.": "{name}, at N_Ed = {N:.1f} kN.",
    "{schnitt} trennt ab: {teile} – A′ = {flaeche} mm².":
        "{schnitt} cuts off: {teile} – A′ = {flaeche} mm².",
    "{tabelle}, freier Rand gedrückt": "{tabelle}, free [Rand:sg] in compression",
    "{titel}, zusammen": "{titel}, combined",
    "η = {eta:.2f}, verlangt {verlangt:.2f}.": "η = {eta:.2f}, required {verlangt:.2f}.",
    "Bezogene Druckzonenhöhe bei N_Ed = 0, {zug}":
        "Relative [Druckzonenhöhe:sg] at N_Ed = 0, {zug}",
    "Bezogene Druckzonenhöhe, {zug}": "Relative [Druckzonenhöhe:sg], {zug}",
    "{zug} ohne x-Bewehrung → kein d, kein x/d dieser Seite.":
        "{zug} without [Bewehrung:sg] in x → no d, no x/d on this side.",
    "{zug} ohne x-Bewehrung → kein d, kein Widerstand dieser Seite.":
        "{zug} without [Bewehrung:sg] in x → no d, no [Widerstand:sg] on this side.",
    "{zug}, M_Ed = 0: ε_v = 0, k_d = 1": "{zug}, M_Ed = 0: ε_v = 0, k_d = 1",
    "{zug}, M_Ed = M_Rd: Dehnung beim Fliessbeginn":
        "{zug}, M_Ed = M_Rd: [Dehnung:sg] at the onset of yielding",
    "{zug}, M_Ed = M_Rd": "{zug}, M_Ed = M_Rd",
    "Vergrösserungsfaktor der Durchbiegung, {zug}":
        "Amplification factor of the [Durchbiegung:sg], {zug}",
    "Bewehrungsgehalt der Gegenseite, {zug}": "[Bewehrung:Sg] ratio of the opposite side, {zug}",
    "Vergrösserungsfaktor, {zug}": "Amplification factor, {zug}",
    "Schwerpunkt der gezogenen Bewehrung, {zug}":
        "[Schwerpunkt:Sg] of the [Zugbewehrung:sg], {zug}",
    "Bewehrungsgehalt unten": "[Bewehrung:Sg] ratio at bottom",
    "Bewehrungsgehalt oben": "[Bewehrung:Sg] ratio at top",
    "{zug} ohne x-Bewehrung → kein Vergrösserungsfaktor, kein Nachweis.":
        "{zug} without x [Bewehrung:sg] → no amplification factor, no [Nachweis:sg].",
    "Wirksame Durchbiegung, {zug}": "Effective [Durchbiegung:sg], {zug}",
    "Zugseite (unten) ohne Bewehrung → kein d, V_Rd = 0.":
        "Tension side (bottom) without [Bewehrung:sg] → no d, V_Rd = 0.",
    "Zugseite (oben) ohne Bewehrung → kein d, V_Rd = 0.":
        "Tension side (top) without [Bewehrung:sg] → no d, V_Rd = 0.",
    "bis zur weitesten Faser, ohne Kippen, mit k_h, {klasse}":
        "to the outermost fibre, without [Kippen:sg], with k_h, {klasse}",
    "bis zur weitesten Faser, ohne Kippen, {klasse}":
        "to the outermost fibre, without [Kippen:sg], {klasse}",
    "Widerstand um {a} nach (25)": "[Widerstand:Sg] about {a} to (25)",
    "Widerstand um {a} nach (25), S420 oder S460: 0.8":
        "[Widerstand:Sg] about {a} to (25), S420 or S460: 0.8",
    "Zug allein": "Tension alone",
    "λ_rel,m zwischen 0.75 und 1.4": "λ_rel,m between 0.75 and 1.4",
    "Rechnerische Überdeckung": "Calculated [Betonüberdeckung:sg]",
    "Verankerungslänge eines geraden Stabs": "[Verankerungslänge:Sg] of a straight bar",
    "Fundament im Boden": "[Fundament:Sg] in the [Boden:sg]",
    "Gegen den Boden": "Against the [Boden:sg]",
    "Immer": "Always",
    "Nach der Umgebung": "By environment",
    (
        "direkt auf den Boden betoniert mindestens {boden} mm, auf vorbereiteten Untergrund "
        "{untergrund} mm, auf eine ebene Sauberkeitsschicht wie nach der Umgebung ({stelle})"):
        (
            "cast directly against the [Boden:sg] at least {boden} mm, on a prepared subgrade "
            "{untergrund} mm, on a level blinding layer as by environment ({stelle})"),
    (
        "mehr als das Grösstkorn und der Durchmesser der Stäbe; von allem gilt die grösste "
        "({stelle})"):
        (
            "more than the [Grösstkorn:sg] and the [Stabdurchmesser:sg]; the largest of all "
            "governs ({stelle})"),
    "meist XC2: nass, selten trocken ({stelle})": "usually XC2: wet, rarely dry ({stelle})",
    "{klassen}: {c} mm": "{klassen}: {c} mm",
    "{tabelle} ({stelle})": "{tabelle} ({stelle})",
    (
        "Die rissaktive Dicke t ist die kleinste Abmessung des Betons: bei einem vollen "
        "Querschnitt die kleinere Seite des umschreibenden Rechtecks, bei einem mit Stegen und "
        "Platten die dünnste Wand."):
        (
            "The thickness t active in cracking is the smallest dimension of the [Beton:sg]: for a"
            " solid [Querschnitt:sg] the smaller side of the circumscribing rectangle, for one "
            "with [Steg:pl] and [Platte:pl] the thinnest [Wand:sg]."),
    "Rissaktive Dicke unter Biegung: höchstens die dünnste Wand im gezogenen Teil":
        (
            "[Riss:Sg]-active thickness in [Biegung:sg]: at most the thinnest [Wand:sg] in the "
            "part in tension"),
    "Rissaktive Dicke: die dünnste Wand": "[Riss:Sg]-active thickness: the thinnest [Wand:sg]",
    "Rissaktive Dicke: die dünnste Wand, höchstens 500 mm":
        "[Riss:Sg]-active thickness: the thinnest [Wand:sg], at most 500 mm",
    "Dicke der dünnsten Wand": "Thickness of the thinnest [Wand:sg]",
    "Längszugkraft aus der Querkraft, je zur Hälfte an beiden Gurten":
        "Longitudinal [Zugkraft:sg] from the [Querkraft:sg], half at each chord",
    (
        "Ein zu schwach bewehrter Querschnitt reisst und versagt im selben Augenblick. "
        "Nachgewiesen wird deshalb, dass der bewehrte Querschnitt mehr trägt als der unbewehrte im"
        " Augenblick des Risses: M_Rd(N_Ed = 0) ≥ M_Riss."):
        (
            "[Querschnitt:A] with too little [Bewehrung:sg] fails as soon as cracking occurs. It "
            "is therefore verified that the reinforced [Querschnitt:sg] carries more than the "
            "unreinforced one when cracking occurs: M_Rd(N_Ed = 0) ≥ M_Riss."),
    "m_Rd(N_Ed) = {m_Rd:.1f} kNm ≤ m_Dd = {m_Dd:.1f} kNm → V_Rd nicht bestimmbar.":
        "m_Rd(N_Ed) = {m_Rd:.1f} kNm ≤ m_Dd = {m_Dd:.1f} kNm → V_Rd indeterminable.",
    (
        "|m_Ed| = {groesse_aus_si_abs_m_ed} kNm > m_Rd(N_Ed) = {m_rd_formatiert} kNm → Bewehrung "
        "fliesst, ε_v fest."):
        (
            "|m_Ed| = {groesse_aus_si_abs_m_ed} kNm > m_Rd(N_Ed) = {m_rd_formatiert} kNm → "
            "[Bewehrung:sg] yields, ε_v fixed."),
    (
        "Was der Querschnitt aufnimmt, ohne Bezug auf einen Lastfall: das Bewehrungsmass, die "
        "Widerstände bei N = 0 und bei reiner Normalkraft, die bezogene Druckzonenhöhe und, mit "
        "Schubwänden, der Widerstand gegen Querkraft und Torsion je allein. Gerechnet wird mit der"
        " Rechenart der Tragsicherheit und mit Bemessungswerten."):
        (
            "What the [Querschnitt:sg] resists, without reference to a [Lastfall:sg]: the "
            "[Bewehrung:sg] quantity, the [Widerstand:pl] at N = 0 and under pure "
            "[Normalkraft:sg], the relative [Druckzonenhöhe:sg] and, with [Schubwand:pl], the "
            "[Widerstand:sg] against [Querkraft:sg] and [Torsion:sg], each on its own. Calculated "
            "in the [Berechnung:sg] mode of the [Tragsicherheit:sg], with [Bemessungswert:pl]."),
    "N_Ed = 0, Dehnungsfächer mit der Rechenart der Tragsicherheit und mit Bemessungswerten":
        (
            "N_Ed = 0, [Dehnung:sg] fan in the [Berechnung:sg] mode of the [Tragsicherheit:sg], "
            "with [Bemessungswert:pl]"),
    "Rechenwahl – Bemessungswerte": "[Berechnung:Sg] options – [Bemessungswert:pl]",
    "Resistenzlinie mit Bemessungswerten {richtung.beschriftung} – {querschnitt.name}":
        "Interaction curve with [Bemessungswert:pl] {richtung.beschriftung} – {querschnitt.name}",
    "gleichmässige Dehnung, mit Bemessungswerten": "uniform [Dehnung:sg], with [Bemessungswert:pl]",
    (
        "Biegung und Normalkraft rechnen nicht mit Bemessungswerten. Sprödes Versagen und die "
        "Querkraft ohne Bügel brauchen aber M_Rd – es kommt aus dieser Linie."):
        (
            "[Biegung:Sg] and [Normalkraft:sg] are not calculated with [Bemessungswert:pl]. "
            "Brittle [Bruch:sg] and [Querkraft:sg] without [Bügel:pl] need M_Rd, however – it "
            "comes from this curve."),
    (
        "Die Eckpunkte stehen schon oben, in der Handrechnung der Resistenzlinie mit "
        "Bemessungswerten."):
        (
            "The vertices are given above, in the [Handrechnung:sg] of the interaction curve with "
            "[Bemessungswert:pl]."),
    (
        "Bruchzustand bei {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung} – die "
        "Dehnungsebene"):
        (
            "[Bruch:Sg] state at {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung} – the"
            " [Dehnung:sg] plane"),
    "Widerstand bei festgehaltenem {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung}":
        "[Widerstand:Sg] at fixed {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung}",
    (
        "Widerstand bei {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung} – ein Eckpunkt"
        " liegt genau dort"):
        (
            "[Widerstand:Sg] at {lauf.name}_{index} = {_k_fest} {lauf.einheit.beschriftung} – a "
            "vertex lies exactly there"),
    "{rd_name}_{index} = {rd} bei {ed_name}_{ed_index} = {ed}.":
        "{rd_name}_{index} = {rd} at {ed_name}_{ed_index} = {ed}.",
    "Längszugkraft aus der Querkraft – {f.name}":
        "Longitudinal [Zugkraft:sg] from the [Querkraft:sg] – {f.name}",
    "Normalkraft mit der Längszugkraft aus der Querkraft":
        "[Normalkraft:Sg] with the longitudinal [Zugkraft:sg] from the [Querkraft:sg]",
    "Über die Breite ein Zug in der Achse – er zählt bei Biegung und Normalkraft mit":
        (
            "Over the width, a tension in the [Achse:sg] – it is included in [Biegung:sg] and "
            "[Normalkraft:sg]"),
    (
        "Die Platte steht unter Zug. Er vergrössert die Durchbiegung, und der Faktor ω_w kennt ihn"
        " nicht (SIA 262:2025, 4.4.3.2.5)."):
        (
            "The [Platte:sg] is in tension. This increases the [Durchbiegung:sg], and the factor "
            "ω_w does not account for it (SIA 262:2025, 4.4.3.2.5)."),
    "Vergrösserungsfaktor, gerissen – allgemein": "Amplification factor, cracked – general",
    "Vergrösserungsfaktor, ungerissen": "Amplification factor, uncracked",
    "Vergrösserungsfaktor, gerissen": "Amplification factor, cracked",
    "Vergrösserungsfaktor, gerissen, {zug}": "Amplification factor, cracked, {zug}",
    (
        "Die Durchbiegung w ist mit der Steifigkeit E_cm ermittelt: elastisch, am ungerissenen "
        "Querschnitt. Der Faktor ω_w der gezogenen Seite rechnet Risse und Kriechen unter "
        "Dauerlast dazu; die so vergrösserte Durchbiegung hält der Nachweis gegen L/350."):
        (
            "The [Durchbiegung:sg] w is determined with the [Steifigkeit:sg] E_cm: elastically, on"
            " the uncracked [Querschnitt:sg]. The factor ω_w of the side in tension adds cracking "
            "and [Kriechen:sg] under sustained [Last:sg]; the [Nachweis:sg] compares the "
            "[Durchbiegung:sg] thus increased with L/350."),
    (
        "Ungerissen vergrössert nur das Kriechen die Durchbiegung: ω_I = 1 + φ. Für die weitgehend"
        " gerissene Platte gilt ω_II. Wie stark sie reisst, weiss man nicht genau; die wahre "
        "Durchbiegung liegt zwischen beiden, und gerechnet wird mit dem grösseren Faktor."):
        (
            "Uncracked, only [Kriechen:sg] increases the [Durchbiegung:sg]: ω_I = 1 + φ. For the "
            "largely cracked [Platte:sg], ω_II applies. The extent of cracking is not known "
            "exactly; the true [Durchbiegung:sg] lies between the two, and the larger factor is "
            "used."),
    (
        "ΔN und ΔM rechnet «Querkraft und Torsion» für diesen Lastfall; hergeleitet steht dort nur"
        " der massgebende."):
        (
            "ΔN and ΔM are computed for this [Lastfall:sg] under “[Querkraft:Sg] and "
            "[Torsion:sg]”; only the governing one is written out there."),
}
