# Die Sätze aus web/js/plattenkapitel*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "5.2.3.2 – Grundbewehrung und Zulage liegen abwechselnd (nach Vorgabe)":
        "5.2.3.2 – [Grundbewehrung:sg] and [Zulage:sg] alternate (by default)",
    "5.5.3.4 mit Gl. (116) aus 5.5.2.2; eine Bügelzahl in y gilt über b":
        "5.5.3.4 with Eq. (116) from 5.5.2.2; a number of [Bügel:pl] in y applies over b",
    "Abminderung f_cd in der Druckdiagonalen": "Reduction of f_cd in the [Druckdiagonale:sg]",
    "Abminderung f_cd in der Druckdiagonalen; nur mit Bügeln":
        "Reduction of f_cd in the [Druckdiagonale:sg]; only with [Bügel:pl]",
    (
        "Als Bereich der grössten Beanspruchung gilt die ganze Platte – wo sie es nicht ist, "
        "ausschalten. Grundbewehrung und Zulage liegen abwechselnd."):
        (
            "The whole [Platte:sg] is taken as the zone of maximum stressing – switch off where it"
            " is not. [Grundbewehrung:Sg] and [Zulage:sg] alternate."),
    "Begrenzung der Durchbiegung": "Limitation of [Durchbiegung:sg]",
    "Bemessung (f_cd, f_yd)": "[Bemessung:Sg] (f_cd, f_yd)",
    "Bemessungsmoment in kNm": "[Bemessungswert:Sg] of the [Moment:sg], in kNm",
    "Bezeichnung der Einwirkung": "Name of the [Einwirkung:sg]",
    "Bezeichnung des Verformungsfalls": "Name of the [Verformung:sg] case",
    "Breite oder Höhe der Einlage, das Grössere – über d/6 vermindert es d":
        "Width or height of the embedded item, whichever is greater – above d/6 it reduces d",
    "Breite oder Höhe der Einlage, das Grössere. Über d/6 gilt d_v = d − e":
        (
            "Width or height of the embedded item, whichever is greater. Above d/6, d_v = d − e "
            "applies"),
    "Bügel, wo welche liegen, mindestens ρ_w,min nach Gl. (116)":
        "[Bügel:Pl], where present, at least ρ_w,min per Eq. (116)",
    "Der Kern nennt die Materialien, sobald die Platte rechnet.":
        (
            "The [Berechnung:sg] engine lists the [Material:pl] as soon as the [Platte:sg] is "
            "computed."),
    "Drillung": "Twist",
    "Druckzone aus Kräftegleichgewicht bei M_Ed = 0; beide x-Lagen, gezeigt die ungünstigere":
        (
            "[Druckzone:Sg] from force [Gleichgewicht:sg] at M_Ed = 0; both x layers, the less "
            "favourable one shown"),
    "Durchbiegung w in mm, mit der Steifigkeit E_cm ermittelt":
        "[Durchbiegung:Sg] w in mm, determined with the [Steifigkeit:sg] E_cm",
    "Einlage, grösstes Mass": "Embedded item, largest dimension",
    "Einwirkung entfernen": "Remove [Einwirkung:sg]",
    "Grösste Neigung der Druckdiagonalen, ganze °":
        "Largest inclination of the [Druckdiagonale:pl], whole °",
    "Hinweise": "[Hinweis:Pl]",
    "In welcher Tragrichtung nachgewiesen wird – Klicken schaltet um":
        "Spanning direction in which the [Nachweis:sg] is carried out – click to switch",
    "Kein Knicknachweis (nur x).": "No [Knicken:sg] [Nachweis:sg] (x only).",
    "Kleinste Neigung der Druckdiagonalen, ganze °":
        "Smallest inclination of the [Druckdiagonale:pl], whole °",
    "Kriechzahl φ im Vergrösserungsfaktor ω_w": "[Kriechzahl:Sg] φ in the amplification factor ω_w",
    "M, N je b = {b} mm": "M, N per b = {b} mm",
    "Moment unter häufiger Einwirkung, in kNm":
        "[Moment:Sg] under frequent [Einwirkung:sg], in kNm",
    "Moment unter quasi-ständiger Einwirkung, in kNm":
        "[Moment:Sg] under quasi-permanent [Einwirkung:sg], in kNm",
    "Neigung": "Inclination",
    "Noch kein Verformungsfall (nur x).": "No [Verformung:sg] case yet (x only).",
    "Normalkraft in kN – Zug positiv, Druck negativ":
        "[Normalkraft:Sg] in kN – tension positive, compression negative",
    "Normalkraft unter häufiger Einwirkung, in kN – Zug positiv":
        "[Normalkraft:Sg] under frequent [Einwirkung:sg], in kN – tension positive",
    "Normalkraft unter quasi-ständiger Einwirkung, in kN – Zug positiv":
        "[Normalkraft:Sg] under quasi-permanent [Einwirkung:sg], in kN – tension positive",
    "Normalkraft: –; Biegung: eigenes φ → n = E_s/E_cm · (1 + φ)":
        "[Normalkraft:Sg]: –; [Biegung:sg]: own φ → n = E_s/E_cm · (1 + φ)",
    "Nur Tragrichtung x; es zählt die ungünstigere x-Lage":
        "Spanning direction x only; the less favourable x layer governs",
    "Ohne Einwirkung kein Nachweis.": "No [Einwirkung:sg], no [Nachweis:sg].",
    "Querkraft in kN/m – 0 heisst: kein Querkraftnachweis":
        "[Querkraft:Sg] in kN/m – 0 means: no [Querkraft:sg] [Nachweis:sg]",
    "Querkraft mit Bügeln": "[Querkraft:Sg] with [Bügel:pl]",
    "Querkraft ohne Bügel": "[Querkraft:Sg] without [Bügel:pl]",
    "Resistenzlinie nach Rechenwahl; Vorgabe Handrechnung: Block 0.85·x, Druckstahl weggelassen":
        (
            "Interaction curve as chosen in the [Berechnung:sg] options; default "
            "[Handrechnung:sg]: block 0.85·x, compression steel neglected"),
    "Risskraft des ungerissenen Querschnitts gegen A_s bei σ_s,adm":
        "Cracking force of the uncracked [Querschnitt:sg] against A_s at σ_s,adm",
    "SIA 262:2025, 5.5.3.1 – nur x, im Bereich der grössten Beanspruchung":
        "SIA 262:2025, 5.5.3.1 – x only, in the zone of maximum stressing",
    "Spannung-Dehnung-Analysen": "[Spannung:Sg]-[Dehnung:sg] analyses",
    "Spannweite L in m – der Grenzwert ist L/350": "[Spannweite:Sg] L in m – the limit is L/350",
    "Stahlspannung am gerissenen Querschnitt, an der am stärksten gezogenen Lage":
        "Steel [Spannung:sg] in the cracked [Querschnitt:sg], at the layer in greatest tension",
    "Stäbe über ⌀30: 5.2.1; Querbewehrung: 5.5.3.2":
        "Bars over ⌀30: 5.2.1; transverse [Bewehrung:sg]: 5.5.3.2",
    "Teilung der x-Lagen höchstens min(1.2 · h; 300 mm)":
        "Spacing of the x layers at most min(1.2 · h; 300 mm)",
    "Teilung, lichter Abstand und Bügelgehalt": "Spacing, clear distance and [Bügel:sg] ratio",
    "Tragsicherheitsnachweise": "[Tragsicherheit:Sg] [Nachweis:pl]",
    "Trag­sicherheit": "[Tragsicherheit:Sg]",
    "Verformungsfall entfernen": "Remove [Verformung:sg] case",
    (
        "Verletzt die Bewehrung eine Regel, ist sie rot; die Bewehrungssuche hält sie ein. Stäbe "
        "über ⌀30 und eine Querbewehrung unter 20 % der Hauptbewehrung ihrer Seite stehen grau bei"
        " der Bewehrung: dort lässt die Norm Ausnahmen zu."):
        (
            "If the [Bewehrung:sg] breaks a rule, it is shown in red; the [Bewehrung:sg] search "
            "complies with them. Bars over ⌀30 and transverse [Bewehrung:sg] below 20 % of the "
            "main [Bewehrung:sg] on its side are shown in grey at the [Bewehrung:sg]: there the "
            "[Norm:sg] allows exceptions."),
    "Weg": "Approach",
    "Werkzeug": "Tool",
    "Widerstand gleich gewählt wie die Tragsicherheit: deren Linie":
        "[Widerstand:Sg] chosen as for [Tragsicherheit:sg]: its curve",
    "Wofür": "Used for",
    "Zug oben: danach richtet sich ω_w – Klicken schaltet um":
        "Tension at top: ω_w depends on it – click to switch",
    "Zug unten: danach richtet sich ω_w – Klicken schaltet um":
        "Tension at bottom: ω_w depends on it – click to switch",
    "alle Lagen und die Bügel": "all layers and the [Bügel:pl]",
    "alle Verformungsfälle dieser Platte: ω_w wird je gezogene Seite einmal gerechnet":
        "all [Verformung:sg] cases of this [Platte:sg]: ω_w is computed once per tension side",
    "f_ctm, f_yk; σ_s,adm nach Tab. 17 und Rissanforderung":
        "f_ctm, f_yk; σ_s,adm per Table 17 and [Riss:sg] requirement",
    "gilt erst mit Bügeln": "applies only with [Bügel:pl]",
    "gilt nicht: es liegen Bügel": "does not apply: there are [Bügel:pl]",
    (
        "je x-Lage A_s·f_yd gegen die Risskraft ihrer Hälfte, über die ganze Dicke (ohne "
        "Begrenzung auf 500 mm)"):
        (
            "per x layer A_s·f_yd against the cracking force of its half, over the full thickness "
            "(without the 500 mm limit)"),
    "keine x-Bewehrung": "no x [Bewehrung:sg]",
    "lichter Abstand in jeder Lage mindestens max(D_max; ⌀; 20 mm)":
        "clear distance in each layer at least max(D_max; ⌀; 20 mm)",
    "nach Rechenwahl, nur präzise → E_c,eff = E_cm / (1 + φ)":
        "as chosen in the [Berechnung:sg] options, precise only → E_c,eff = E_cm / (1 + φ)",
    (
        "nicht gerechnet – ein Drillmoment selbst zum Moment zählen: m_xd + |m_xyd| ≤ m_xRd (SIA "
        "262:2025, 4.3.2.6)"):
        (
            "not computed – add any twisting [Moment:sg] to the [Moment:sg] yourself: m_xd + "
            "|m_xyd| ≤ m_xRd (SIA 262:2025, 4.3.2.6)"),
    "nur Tragrichtung x": "spanning direction x only",
    "nur massige Bauteile: je Rand 250 mm Zugzone, k_t für 500 mm (SIA 262:2025, 4.4.2.3.7)":
        (
            "massive [Bauteil:pl] only: 250 mm tension zone per [Rand:sg], k_t for 500 mm (SIA "
            "262:2025, 4.4.2.3.7)"),
    "oben im Fenster, für alle Fälle der Platte; Vorgabe 2":
        "at the top of the window, for all cases of the [Platte:sg]; default 2",
    "oben|rand": "top",
    "unten|rand": "bottom",
    "w in mm · L in m · nur x": "w in mm · L in m · x only",
    "w mit E_cm ermittelt, mal Vergrösserungsfaktor ω_w der gezogenen Seite":
        "w determined with E_cm, times the amplification factor ω_w of the tension side",
    "w mit der Steifigkeit E_cm ermitteln.": "Determine w with the [Steifigkeit:sg] E_cm.",
    "w_max = L/350 – SIA 260:2013, Tab. 3: häufige Last, Funktionstüchtigkeit und Komfort":
        "w_max = L/350 – SIA 260:2013, Table 3: frequent [Last:sg], functionality and comfort",
    "{bezug} in x, je {y} mm in y": "{bezug} in x, per {y} mm in y",
    "{bezug} · V je m": "{bezug} · V per m",
    "{n} {n:Einwirkung|Einwirkungen}": "{n} {n:action|actions}",
    "α_eff = Widerstand / Einwirkung ≥ 1": "α_eff = [Widerstand:sg] / [Einwirkung:sg] ≥ 1",
    "σ_s,adm mit dem dicksten Stab der Tragrichtung":
        "σ_s,adm with the thickest bar of the spanning direction",
    (
        "M-N je Material nach Rechenwahl: Bemessung (f_cd, f_yd → M_Rd), charakteristisch (f_ck, "
        "f_yk → M_Rk), gemischt M_R; V immer mit Bemessungswerten"):
        (
            "M-N per [Material:sg] as chosen in the [Berechnung:sg] options: [Bemessung:sg] (f_cd,"
            " f_yd → M_Rd), characteristic (f_ck, f_yk → M_Rk), mixed M_R; V always with "
            "[Bemessungswert:pl]"),
    "M_Rd bei N = 0 gegen Rissmoment des ungerissenen Querschnitts":
        "M_Rd at N = 0 against the [Rissmoment:sg] of the uncracked [Querschnitt:sg]",
    "M_Rd immer mit Bemessungswerten (f_cd, f_yd), M_Riss Mittelwert (f_ctm)":
        "M_Rd always with [Bemessungswert:pl] (f_cd, f_yd), M_Riss [Mittelwert:sg] (f_ctm)",
    "ohne Bügel k_d·τ_cd·d_v mit m_Rd, mit Bügeln Fachwerk bei günstigster Neigung":
        (
            "without [Bügel:pl] k_d·τ_cd·d_v with m_Rd, with [Bügel:pl], [Fachwerk:a] at the most "
            "favourable inclination"),
    "nur mit Bügeln: ΔN = |V|·cot α, halb in jedem Gurt; geht in M-N ein":
        "only with [Bügel:pl]: ΔN = |V|·cot α, half in each chord; included in M-N",
    (
        "das Grössere von ungerissen (103) und gerissen (104), SIA 262:2025, 4.4.3.2 – je Platte "
        "und gezogene Seite einmal gerechnet"):
        (
            "the larger of uncracked (103) and cracked (104), SIA 262:2025, 4.4.3.2 – computed "
            "once per [Platte:sg] and tension side"),
    "den Vergrösserungsfaktor ω_w (SIA 262:2025, 4.4.3.2, Gl. (103) und (104))":
        "the amplification factor ω_w (SIA 262:2025, 4.4.3.2, Eq. (103) and (104))",
}
