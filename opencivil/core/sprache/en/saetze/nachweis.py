# Die Sätze aus opencivil/nachweis/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    " Geneigte Spannglieder: V_p = {befund_glieder_fall_name:.1f} kN.":
        " Inclined [Spannglied:pl]: V_p = {befund_glieder_fall_name:.1f} kN.",
    "(25), Querkraft und Torsion zusammen.": "(25), [Querkraft:sg] and [Torsion:sg] combined.",
    "(26) über die ganze Breite b": "(26) over the full width b",
    ", ohne das Blech.": ", without the [Blech:sg].",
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
}
