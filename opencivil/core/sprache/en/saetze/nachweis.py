# Die Sätze aus opencivil/nachweis/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    " Geneigte Spannglieder: V_p = {befund_glieder_fall_name:.1f} kN.":
        " Inclined [Spannglied:pl]: V_p = {befund_glieder_fall_name:.1f} kN.",
    "(25), Querkraft und Torsion zusammen.": "(25), [Querkraft:sg] and [Torsion:sg] combined.",
    "(26) über die ganze Breite b": "(26) over the full width b",
    ", volle Verdübelung": ", full [Verdübelung:sg]",
    "; im Rechteckrohr beide Stege": "; in the rectangular [Rohr:sg] both [Steg:pl]",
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
    "Bezogene Druckzonenhöhe bei N_Ed = 0, Zug {seite}":
        "Relative [Druckzonenhöhe:sg] at N_Ed = 0, tension {seite}",
    "Bezogene Druckzonenhöhe bei N_Ed = 0, {seite.beschriftung}":
        "Relative [Druckzonenhöhe:sg] at N_Ed = 0, {seite.beschriftung}",
    "Bezogene Druckzonenhöhe – {l.nummer}. Lage": "Relative [Druckzonenhöhe:sg] – layer {l.nummer}",
    "Bezogene Druckzonenhöhe, Zug {seite}": "Relative [Druckzonenhöhe:sg], tension {seite}",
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
    "Klasse {x.klasse}, massgebend {massgebend}{bei}.":
        "Class {x.klasse}, governing {massgebend}{bei}.",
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
    "Momentenwiderstand bei N_Ed = 0, Zug {seite}":
        "[Moment:Sg] [Widerstand:sg] at N_Ed = 0, tension {seite}",
    "Momentenwiderstand bei N_Ed = 0, {seite.beschriftung}":
        "[Moment:Sg] [Widerstand:sg] at N_Ed = 0, {seite.beschriftung}",
    "Momentenwiderstand bei N_Ed = {n_ed:.1f} kN":
        "[Moment:Sg] [Widerstand:sg] at N_Ed = {n_ed:.1f} kN",
    "Momentenwiderstand, Zug oben": "[Moment:Sg] [Widerstand:sg], tension at top",
    "Momentenwiderstand, Zug unten": "[Moment:Sg] [Widerstand:sg], tension at bottom",
    "N_Ed = 0 – wie im Nachweis der Duktilität":
        "N_Ed = 0 – as in the [Duktilität:sg] [Nachweis:sg]",
    "N_Ed = 0, Dehnungsfächer mit der Rechenwahl der Tragsicherheit":
        "N_Ed = 0, [Dehnung:sg] fan with the [Tragsicherheit:sg] [Berechnung:sg] options",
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
    "Querkraftwiderstand ohne Bügel {titel}, das Kleinere beider Seiten":
        "[Querkraftwiderstand:Sg] without [Bügel:pl] {titel}, the smaller of both sides",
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
    "Tabelle ": "Table ",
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
    "Vergrösserungsfaktor der Durchbiegung, Zug {seite}":
        "Amplification factor of the [Durchbiegung:sg], tension {seite}",
    "Vergrösserungsfaktor, Zug {seite}": "Amplification factor, tension {seite}",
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
    "Widerstand um {a} nach (25){hoch}": "[Widerstand:Sg] about {a} to (25){hoch}",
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
    "\\text{{Grenzen}}\\ 1 / 2": "\\text{{Limits}}\\ 1 / 2",
    "\\text{{Grenzen}}\\ 1 / 2 / 3": "\\text{{Limits}}\\ 1 / 2 / 3",
    "am Schnitt mit dem grössten S/b, {klasse}":
        "at the [Schnitt:sg] with the largest S/b, {klasse}",
    "am gezeichneten Querschnitt": "on the drawn [Querschnitt:sg]",
    "am gezeichneten Querschnitt, {klasse}": "on the drawn [Querschnitt:sg], {klasse}",
    "am wirksamen Querschnitt": "on the effective [Querschnitt:sg]",
    "bis zur weitesten Faser, ohne Kippen{mit}, {klasse}":
        "to the outermost fibre, without [Kippen:sg]{mit}, {klasse}",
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
    "gleichmässige Dehnung – wie der M-N-Nachweis bei reiner Normalkraft":
        "uniform [Dehnung:sg] – like the M-N [Nachweis:sg] under pure [Normalkraft:sg]",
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
    "nach Vorgabe, nicht nachgeschlagen": "by default, not looked up",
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
    "Bewehrungsgehalt der Gegenseite, Zug {seite}":
        "[Bewehrung:Sg] ratio of the opposite side, tension at {seite}",
    "Bewehrungsgehalt {seite}": "[Bewehrung:Sg] ratio at {seite}",
    "Bewehrungsmass je Kubikmeter Beton, ohne Bügel":
        "[Bewehrung:Sg] quantity per cubic metre of [Beton:sg], without [Bügel:pl]",
    "Biegung im Holz": "[Biegung:Sg] in [Holz:sg]",
    "Biegung, ohne Normalkraft": "[Biegung:Sg], without [Normalkraft:sg]",
    (
        "Die Durchbiegung w ist mit der Steifigkeit E_cm ermittelt: elastisch, am ungerissenen "
        "Querschnitt. Der Faktor ω_w der gezogenen Seite führt sie auf die gerissene Platte unter "
        "Dauerlast; die so vergrösserte Durchbiegung hält der Nachweis gegen L/350."):
        (
            "The [Durchbiegung:sg] w is determined with the [Steifigkeit:sg] E_cm: elastically, on"
            " the uncracked [Querschnitt:sg]. The factor ω_w of the side in tension carries it "
            "over to the cracked [Platte:sg] under sustained [Last:sg]; the [Nachweis:sg] compares"
            " the [Durchbiegung:sg] thus increased with L/350."),
    (
        "Die Eckpunkte stammen aus der Handrechnung der Tragsicherheit – sie rechnet ebenso, von "
        "Hand mit Bemessungswerten."):
        (
            "The vertices come from the [Handrechnung:sg] for [Tragsicherheit:sg] – it calculates "
            "in the same way, by hand with [Bemessungswert:pl]."),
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
    "Schwerpunkt der gezogenen Bewehrung, Zug {seite}":
        "[Schwerpunkt:Sg] of the [Zugbewehrung:sg], tension at {seite}",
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
    "Vergrösserungsfaktor der Durchbiegung – allgemein":
        "Magnification factor of the [Durchbiegung:sg] – general",
    (
        "Was der Querschnitt aufnimmt, ohne Bezug auf einen Lastfall: das Bewehrungsmass, die "
        "Widerstände bei N = 0 und bei reiner Normalkraft, die bezogene Druckzonenhöhe und, mit "
        "Schubwänden, der Widerstand gegen Querkraft und Torsion je allein. Gerechnet wird mit der"
        " Rechenwahl der Tragsicherheit."):
        (
            "What the [Querschnitt:sg] resists, without reference to a [Lastfall:sg]: the "
            "[Bewehrung:sg] quantity, the [Widerstand:pl] at N = 0 and under pure "
            "[Normalkraft:sg], the relative [Druckzonenhöhe:sg] and, with [Schubwand:pl], the "
            "[Widerstand:sg] against [Querkraft:sg] and [Torsion:sg], each on its own. Calculated "
            "with the [Tragsicherheit:sg] [Berechnung:sg] options."),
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
    "Widerstand bei festgehaltenem {lauf.name}_Ed = {_k_fest} {lauf.einheit.beschriftung}":
        "[Widerstand:Sg] at fixed {lauf.name}_Ed = {_k_fest} {lauf.einheit.beschriftung}",
    "Wirksame Durchbiegung, Zug {fall.zugseite}":
        "Effective [Durchbiegung:sg], tension at {fall.zugseite}",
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
}
