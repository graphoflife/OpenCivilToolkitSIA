# Die Sätze aus web/js/plattenkapitel*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "5.2.3.2 – Grundbewehrung und Zulage liegen abwechselnd (nach Vorgabe)":
        "5.2.3.2 – [Grundbewehrung:Le] et [Zulage:le] alternent (par défaut)",
    "5.5.3.4 mit Gl. (116) aus 5.5.2.2; eine Bügelzahl in y gilt über b":
        "5.5.3.4 avec l’éq. (116) de 5.5.2.2 ; [Bügel:les] comptés en y valent sur b",
    "Abminderung f_cd in der Druckdiagonalen": "Réduction de f_cd dans [Druckdiagonale:le]",
    "Abminderung f_cd in der Druckdiagonalen; nur mit Bügeln":
        "Réduction de f_cd dans [Druckdiagonale:le] ; seulement avec [Bügel:des]",
    (
        "Als Bereich der grössten Beanspruchung gilt die ganze Platte – wo sie es nicht ist, "
        "ausschalten. Grundbewehrung und Zulage liegen abwechselnd."):
        (
            "Toute [Platte:le] est considérée comme zone la plus sollicitée – désactiver là où "
            "elle ne l’est pas. [Grundbewehrung:Le] et [Zulage:le] alternent."),
    "Begrenzung der Durchbiegung": "Limitation [Durchbiegung:du]",
    "Bemessung (f_cd, f_yd)": "[Bemessung:Sg] (f_cd, f_yd)",
    "Bemessungsmoment in kNm": "[Bemessungswert:Sg] [Moment:du], en kNm",
    "Bezeichnung der Einwirkung": "Désignation de [Einwirkung:le]",
    "Bezeichnung des Verformungsfalls": "Désignation du cas [Verformung:de]",
    "Breite oder Höhe der Einlage, das Grössere – über d/6 vermindert es d":
        "Largeur ou hauteur de l’insert, la plus grande – au-delà de d/6, elle réduit d",
    "Breite oder Höhe der Einlage, das Grössere. Über d/6 gilt d_v = d − e":
        "Largeur ou hauteur de l’insert, la plus grande. Au-delà de d/6, d_v = d − e",
    "Bügel, wo welche liegen, mindestens ρ_w,min nach Gl. (116)":
        "[Bügel:Pl], là où il y en a, au moins ρ_w,min selon l’éq. (116)",
    "Der Kern nennt die Materialien, sobald die Platte rechnet.":
        "Le moteur de [Berechnung:sg] indique [Material:les] dès que [Platte:le] est calculée.",
    "Drillung": "[Torsion:Sg] [Platte:du]",
    "Druckzone aus Kräftegleichgewicht bei M_Ed = 0; beide x-Lagen, gezeigt die ungünstigere":
        (
            "[Druckzone:Sg] par [Gleichgewicht:le] des forces pour M_Ed = 0 ; les deux nappes x, "
            "la plus défavorable affichée"),
    "Durchbiegung w in mm, mit der Steifigkeit E_cm ermittelt":
        "[Durchbiegung:Sg] w en mm, déterminée avec [Steifigkeit:le] E_cm",
    "Einlage, grösstes Mass": "Insert, plus grande dimension",
    "Einwirkung entfernen": "Retirer [Einwirkung:le]",
    "Grösste Neigung der Druckdiagonalen, ganze °":
        "Inclinaison maximale [Druckdiagonale:des], en ° entiers",
    "Hinweise": "[Hinweis:Pl]",
    "In welcher Tragrichtung nachgewiesen wird – Klicken schaltet um":
        "Direction porteuse dans laquelle on vérifie – cliquer pour basculer",
    "Kein Knicknachweis (nur x).": "Aucune [Nachweis:sg] au [Knicken:sg] (x seulement).",
    "Kleinste Neigung der Druckdiagonalen, ganze °":
        "Inclinaison minimale [Druckdiagonale:des], en ° entiers",
    "Kriechzahl φ im Vergrösserungsfaktor ω_w":
        "[Kriechzahl:Sg] φ dans le facteur d’amplification ω_w",
    "M, N je b = {b} mm": "M, N par b = {b} mm",
    "Moment unter häufiger Einwirkung, in kNm":
        "[Moment:Sg] sous [Einwirkung:un] fréquente, en kNm",
    "Moment unter quasi-ständiger Einwirkung, in kNm":
        "[Moment:Sg] sous [Einwirkung:un] quasi permanente, en kNm",
    "Neigung": "Inclinaison",
    "Noch kein Verformungsfall (nur x).": "Pas encore de cas [Verformung:de] (x seulement).",
    "Normalkraft in kN – Zug positiv, Druck negativ":
        "[Normalkraft:Sg] en kN – traction positive, compression négative",
    "Normalkraft unter häufiger Einwirkung, in kN – Zug positiv":
        "[Normalkraft:Sg] sous [Einwirkung:un] fréquente, en kN – traction positive",
    "Normalkraft unter quasi-ständiger Einwirkung, in kN – Zug positiv":
        "[Normalkraft:Sg] sous [Einwirkung:un] quasi permanente, en kN – traction positive",
    "Normalkraft: –; Biegung: eigenes φ → n = E_s/E_cm · (1 + φ)":
        "[Normalkraft:Sg] : – ; [Biegung:sg] : φ propre → n = E_s/E_cm · (1 + φ)",
    "Nur Tragrichtung x; es zählt die ungünstigere x-Lage":
        "Direction porteuse x seulement ; la nappe x la plus défavorable est déterminante",
    "Ohne Einwirkung kein Nachweis.": "Sans [Einwirkung:sg], pas [Nachweis:de].",
    "Querkraft in kN/m – 0 heisst: kein Querkraftnachweis":
        "[Querkraft:Sg] en kN/m – 0 signifie : pas [Nachweis:de] [Querkraft:au]",
    "Querkraft mit Bügeln": "[Querkraft:Sg] avec [Bügel:des]",
    "Querkraft ohne Bügel": "[Querkraft:Sg] sans [Bügel:pl]",
    "Resistenzlinie nach Rechenwahl; Vorgabe Handrechnung: Block 0.85·x, Druckstahl weggelassen":
        (
            "Courbe d’interaction selon les options de [Berechnung:sg] ; par défaut "
            "[Handrechnung:sg] : bloc 0.85·x, acier comprimé négligé"),
    "Risskraft des ungerissenen Querschnitts gegen A_s bei σ_s,adm":
        "Force de fissuration de [Querschnitt:le] non fissurée comparée à A_s pour σ_s,adm",
    "SIA 262:2025, 5.5.3.1 – nur x, im Bereich der grössten Beanspruchung":
        "SIA 262:2025, 5.5.3.1 – x seulement, dans la zone la plus sollicitée",
    "Spannung-Dehnung-Analysen": "Analyses [Spannung:sg]-[Dehnung:sg]",
    "Spannweite L in m – der Grenzwert ist L/350": "[Spannweite:Sg] L en m – la limite est L/350",
    "Stahlspannung am gerissenen Querschnitt, an der am stärksten gezogenen Lage":
        "[Spannung:Sg] dans l’acier de [Querschnitt:le] fissurée, dans la nappe la plus tendue",
    "Stäbe über ⌀30: 5.2.1; Querbewehrung: 5.5.3.2":
        "[Stab:Pl] de plus de ⌀30 : 5.2.1 ; [Bewehrung:sg] transversale : 5.5.3.2",
    "Teilung der x-Lagen höchstens min(1.2 · h; 300 mm)":
        "[Teilung:Sg] des nappes x au plus min(1.2 · h ; 300 mm)",
    "Teilung, lichter Abstand und Bügelgehalt":
        "[Teilung:Sg], distance libre et taux [Querkraftbewehrung:de]",
    "Tragsicherheitsnachweise": "[Nachweis:Pl] de [Tragsicherheit:le]",
    "Trag­sicherheit": "[Tragsicherheit:Sg]",
    "Verformungsfall entfernen": "Retirer le cas [Verformung:de]",
    (
        "Verletzt die Bewehrung eine Regel, ist sie rot; die Bewehrungssuche hält sie ein. Stäbe "
        "über ⌀30 und eine Querbewehrung unter 20 % der Hauptbewehrung ihrer Seite stehen grau bei"
        " der Bewehrung: dort lässt die Norm Ausnahmen zu."):
        (
            "Si [Bewehrung:le] enfreint une règle, elle est en rouge ; la recherche [Bewehrung:de]"
            " les respecte. [Stab:Les] de plus de ⌀30 et [Bewehrung:un] transversale inférieure à "
            "20 % [Bewehrung:de] principale de son côté sont en gris auprès [Bewehrung:de] : là, "
            "[Norm:le] admet des exceptions."),
    "Weg": "Démarche",
    "Werkzeug": "Outil",
    "Widerstand gleich gewählt wie die Tragsicherheit: deren Linie":
        "[Widerstand:Sg] choisie comme pour [Tragsicherheit:le] : sa courbe",
    "Wofür": "Utilisé pour",
    "Zug oben: danach richtet sich ω_w – Klicken schaltet um":
        "Traction en haut : ω_w en dépend – cliquer pour basculer",
    "Zug unten: danach richtet sich ω_w – Klicken schaltet um":
        "Traction en bas : ω_w en dépend – cliquer pour basculer",
    "alle Lagen und die Bügel": "toutes les nappes et [Bügel:les]",
    "alle Verformungsfälle dieser Platte: ω_w wird je gezogene Seite einmal gerechnet":
        (
            "tous les cas [Verformung:de] de cette [Platte:sg] : ω_w est calculé une fois par côté"
            " tendu"),
    "f_ctm, f_yk; σ_s,adm nach Tab. 17 und Rissanforderung":
        "f_ctm, f_yk ; σ_s,adm selon le tab. 17 et l’exigence de fissuration",
    "gilt erst mit Bügeln": "ne s’applique qu’avec [Bügel:des]",
    "gilt nicht: es liegen Bügel": "ne s’applique pas : il y a [Bügel:des]",
    (
        "je x-Lage A_s·f_yd gegen die Risskraft ihrer Hälfte, über die ganze Dicke (ohne "
        "Begrenzung auf 500 mm)"):
        (
            "par nappe x A_s·f_yd comparé à la force de fissuration de sa moitié, sur toute "
            "l’épaisseur (sans limitation à 500 mm)"),
    "keine x-Bewehrung": "[Bewehrung:aucun] x",
    "lichter Abstand in jeder Lage mindestens max(D_max; ⌀; 20 mm)":
        "distance libre dans chaque nappe au moins max(D_max ; ⌀ ; 20 mm)",
    "nach Rechenwahl, nur präzise → E_c,eff = E_cm / (1 + φ)":
        "selon les options de [Berechnung:sg], seulement précis → E_c,eff = E_cm / (1 + φ)",
    (
        "nicht gerechnet – ein Drillmoment selbst zum Moment zählen: m_xd + |m_xyd| ≤ m_xRd (SIA "
        "262:2025, 4.3.2.6)"):
        (
            "non calculé – ajouter soi-même [Torsionsmoment:un] au [Moment:sg] : m_xd + |m_xyd| ≤ "
            "m_xRd (SIA 262:2025, 4.3.2.6)"),
    "nur Tragrichtung x": "direction porteuse x seulement",
    "nur massige Bauteile: je Rand 250 mm Zugzone, k_t für 500 mm (SIA 262:2025, 4.4.2.3.7)":
        (
            "[Bauteil:pl] massifs seulement : zone tendue de 250 mm par [Rand:sg], k_t pour 500 mm"
            " (SIA 262:2025, 4.4.2.3.7)"),
    "oben im Fenster, für alle Fälle der Platte; Vorgabe 2":
        "en haut de la fenêtre, pour tous les cas [Platte:du] ; par défaut 2",
    "oben|rand": "haut",
    "unten|rand": "bas",
    "w in mm · L in m · nur x": "w en mm · L en m · x seulement",
    "w mit E_cm ermittelt, mal Vergrösserungsfaktor ω_w der gezogenen Seite":
        "w déterminé avec E_cm, multiplié par le facteur d’amplification ω_w du côté tendu",
    "w mit der Steifigkeit E_cm ermitteln.": "Déterminer w avec [Steifigkeit:le] E_cm.",
    "w_max = L/350 – SIA 260:2013, Tab. 3: häufige Last, Funktionstüchtigkeit und Komfort":
        "w_max = L/350 – SIA 260:2013, tab. 3 : [Last:sg] fréquente, fonctionnalité et confort",
    "{bezug} in x, je {y} mm in y": "{bezug} en x, par {y} mm en y",
    "{bezug} · V je m": "{bezug} · V par m",
    "{n} {n:Einwirkung|Einwirkungen}": "{n} {n:action|actions}",
    "α_eff = Widerstand / Einwirkung ≥ 1": "α_eff = [Widerstand:sg] / [Einwirkung:sg] ≥ 1",
    "σ_s,adm mit dem dicksten Stab der Tragrichtung":
        "σ_s,adm avec [Stab:le] la plus grosse de la direction porteuse",
    (
        "M-N je Material nach Rechenwahl: Bemessung (f_cd, f_yd → M_Rd), charakteristisch (f_ck, "
        "f_yk → M_Rk), gemischt M_R; V immer mit Bemessungswerten"):
        (
            "M-N par [Material:sg] selon les options de [Berechnung:sg] : [Bemessung:sg] (f_cd, "
            "f_yd → M_Rd), caractéristique (f_ck, f_yk → M_Rk), mixte M_R ; V toujours avec "
            "[Bemessungswert:les]"),
    "M_Rd bei N = 0 gegen Rissmoment des ungerissenen Querschnitts":
        "M_Rd pour N = 0, comparé [Rissmoment:au] de [Querschnitt:le] non fissurée",
    "M_Rd immer mit Bemessungswerten (f_cd, f_yd), M_Riss Mittelwert (f_ctm)":
        "M_Rd toujours avec [Bemessungswert:les] (f_cd, f_yd), M_Riss [Mittelwert:sg] (f_ctm)",
    "ohne Bügel k_d·τ_cd·d_v mit m_Rd, mit Bügeln Fachwerk bei günstigster Neigung":
        (
            "sans [Bügel:pl] k_d·τ_cd·d_v avec m_Rd, avec [Bügel:des], [Fachwerk:un] à "
            "l’inclinaison la plus favorable"),
    "nur mit Bügeln: ΔN = |V|·cot α, halb in jedem Gurt; geht in M-N ein":
        (
            "seulement avec [Bügel:des] : ΔN = |V|·cot α, moitié dans chaque membrure ; entre dans"
            " M-N"),
    (
        "das Grössere von ungerissen (103) und gerissen (104), SIA 262:2025, 4.4.3.2 – je Platte "
        "und gezogene Seite einmal gerechnet"):
        (
            "la plus grande valeur entre non fissuré (103) et fissuré (104), SIA 262:2025, 4.4.3.2"
            " – calculé une fois par [Platte:sg] et par côté tendu"),
    "den Vergrösserungsfaktor ω_w (SIA 262:2025, 4.4.3.2, Gl. (103) und (104))":
        "le facteur d’amplification ω_w (SIA 262:2025, 4.4.3.2, éq. (103) et (104))",
}
