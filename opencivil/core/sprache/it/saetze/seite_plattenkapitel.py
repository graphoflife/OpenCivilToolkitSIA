# Die Sätze aus web/js/plattenkapitel*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "5.2.3.2 – Grundbewehrung und Zulage liegen abwechselnd (nach Vorgabe)":
        "5.2.3.2 – [Grundbewehrung:Il] e [Zulage:il] si alternano (per impostazione predefinita)",
    "5.5.3.4 mit Gl. (116) aus 5.5.2.2; eine Bügelzahl in y gilt über b":
        "5.5.3.4 con l’eq. (116) da 5.5.2.2; un numero di [Bügel:pl] in y vale su b",
    "Abminderung f_cd in der Druckdiagonalen": "Riduzione di f_cd [Druckdiagonale:nel]",
    "Abminderung f_cd in der Druckdiagonalen; nur mit Bügeln":
        "Riduzione di f_cd [Druckdiagonale:nel]; solo con [Bügel:pl]",
    (
        "Als Bereich der grössten Beanspruchung gilt die ganze Platte – wo sie es nicht ist, "
        "ausschalten. Grundbewehrung und Zulage liegen abwechselnd."):
        (
            "Tutta [Platte:il] è considerata zona più sollecitata – disattivare dove non lo è. "
            "[Grundbewehrung:Il] e [Zulage:il] si alternano."),
    "Begrenzung der Durchbiegung": "Limitazione [Durchbiegung:del]",
    "Bemessung (f_cd, f_yd)": "[Bemessung:Sg] (f_cd, f_yd)",
    "Bemessungsmoment in kNm": "[Bemessungswert:Sg] [Moment:del], in kNm",
    "Bezeichnung der Einwirkung": "Denominazione [Einwirkung:del]",
    "Bezeichnung des Verformungsfalls": "Denominazione del caso di [Verformung:sg]",
    "Breite oder Höhe der Einlage, das Grössere – über d/6 vermindert es d":
        "Larghezza o altezza dell’inserto, la maggiore – oltre d/6 riduce d",
    "Breite oder Höhe der Einlage, das Grössere. Über d/6 gilt d_v = d − e":
        "Larghezza o altezza dell’inserto, la maggiore. Oltre d/6 vale d_v = d − e",
    "Bügel, wo welche liegen, mindestens ρ_w,min nach Gl. (116)":
        "[Bügel:Pl], dove presenti, almeno ρ_w,min secondo l’eq. (116)",
    "Der Kern nennt die Materialien, sobald die Platte rechnet.":
        (
            "Il motore di [Berechnung:sg] indica [Material:i] non appena [Platte:il] viene "
            "calcolata."),
    "Drillung": "[Torsion:Sg] [Platte:del]",
    "Druckzone aus Kräftegleichgewicht bei M_Ed = 0; beide x-Lagen, gezeigt die ungünstigere":
        (
            "[Druckzone:Sg] dall’[Gleichgewicht:sg] delle forze con M_Ed = 0; entrambi gli strati "
            "x, mostrato il più sfavorevole"),
    "Durchbiegung w in mm, mit der Steifigkeit E_cm ermittelt":
        "[Durchbiegung:Sg] w in mm, determinata con [Steifigkeit:il] E_cm",
    "Einlage, grösstes Mass": "Inserto, dimensione massima",
    "Einwirkung entfernen": "Rimuovere [Einwirkung:il]",
    "Grösste Neigung der Druckdiagonalen, ganze °":
        "Inclinazione massima [Druckdiagonale:dei], in ° interi",
    "Hinweise": "[Hinweis:Pl]",
    "In welcher Tragrichtung nachgewiesen wird – Klicken schaltet um":
        "Direzione portante in cui si effettua [Nachweis:il] – clic per cambiare",
    "Kein Knicknachweis (nur x).": "Nessuna [Nachweis:sg] all’[Knicken:sg] (solo x).",
    "Kleinste Neigung der Druckdiagonalen, ganze °":
        "Inclinazione minima [Druckdiagonale:dei], in ° interi",
    "Kriechzahl φ im Vergrösserungsfaktor ω_w":
        "[Kriechzahl:Sg] φ nel fattore di amplificazione ω_w",
    "M, N je b = {b} mm": "M, N per b = {b} mm",
    "Moment unter häufiger Einwirkung, in kNm":
        "[Moment:Sg] sotto [Einwirkung:un] frequente, in kNm",
    "Moment unter quasi-ständiger Einwirkung, in kNm":
        "[Moment:Sg] sotto [Einwirkung:un] quasi permanente, in kNm",
    "Neigung": "Inclinazione",
    "Noch kein Verformungsfall (nur x).": "Ancora nessun caso di [Verformung:sg] (solo x).",
    "Normalkraft in kN – Zug positiv, Druck negativ":
        "[Normalkraft:Sg] in kN – trazione positiva, compressione negativa",
    "Normalkraft unter häufiger Einwirkung, in kN – Zug positiv":
        "[Normalkraft:Sg] sotto [Einwirkung:un] frequente, in kN – trazione positiva",
    "Normalkraft unter quasi-ständiger Einwirkung, in kN – Zug positiv":
        "[Normalkraft:Sg] sotto [Einwirkung:un] quasi permanente, in kN – trazione positiva",
    "Normalkraft: –; Biegung: eigenes φ → n = E_s/E_cm · (1 + φ)":
        "[Normalkraft:Sg]: –; [Biegung:sg]: φ proprio → n = E_s/E_cm · (1 + φ)",
    "Nur Tragrichtung x; es zählt die ungünstigere x-Lage":
        "Solo direzione portante x; è determinante lo strato x più sfavorevole",
    "Ohne Einwirkung kein Nachweis.": "Senza [Einwirkung:sg] nessuna [Nachweis:sg].",
    "Querkraft in kN/m – 0 heisst: kein Querkraftnachweis":
        "[Querkraft:Sg] in kN/m – 0 significa: nessuna [Nachweis:sg] [Querkraft:al]",
    "Querkraft mit Bügeln": "[Querkraft:Sg] con [Bügel:pl]",
    "Querkraft ohne Bügel": "[Querkraft:Sg] senza [Bügel:pl]",
    "Resistenzlinie nach Rechenwahl; Vorgabe Handrechnung: Block 0.85·x, Druckstahl weggelassen":
        (
            "Curva di interazione secondo le opzioni di [Berechnung:sg]; predefinito "
            "[Handrechnung:sg]: blocco 0.85·x, acciaio compresso trascurato"),
    "Risskraft des ungerissenen Querschnitts gegen A_s bei σ_s,adm":
        "Forza di fessurazione [Querschnitt:del] non fessurata rispetto ad A_s con σ_s,adm",
    "SIA 262:2025, 5.5.3.1 – nur x, im Bereich der grössten Beanspruchung":
        "SIA 262:2025, 5.5.3.1 – solo x, nella zona più sollecitata",
    "Spannung-Dehnung-Analysen": "Analisi [Spannung:sg]-[Dehnung:sg]",
    "Spannweite L in m – der Grenzwert ist L/350": "[Spannweite:Sg] L in m – il limite è L/350",
    "Stahlspannung am gerissenen Querschnitt, an der am stärksten gezogenen Lage":
        "[Spannung:Sg] nell’acciaio [Querschnitt:del] fessurata, nello strato più teso",
    "Stäbe über ⌀30: 5.2.1; Querbewehrung: 5.5.3.2":
        "Barre oltre ⌀30: 5.2.1; [Bewehrung:sg] trasversale: 5.5.3.2",
    "Teilung der x-Lagen höchstens min(1.2 · h; 300 mm)":
        "[Teilung:Sg] degli strati x al massimo min(1.2 · h; 300 mm)",
    "Teilung, lichter Abstand und Bügelgehalt":
        "[Teilung:Sg], distanza libera e percentuale di [Bügel:pl]",
    "Tragsicherheitsnachweise": "[Nachweis:Pl] della [Tragsicherheit:sg]",
    "Trag­sicherheit": "[Tragsicherheit:Sg]",
    "Verformungsfall entfernen": "Rimuovere il caso di [Verformung:sg]",
    (
        "Verletzt die Bewehrung eine Regel, ist sie rot; die Bewehrungssuche hält sie ein. Stäbe "
        "über ⌀30 und eine Querbewehrung unter 20 % der Hauptbewehrung ihrer Seite stehen grau bei"
        " der Bewehrung: dort lässt die Norm Ausnahmen zu."):
        (
            "Se [Bewehrung:il] viola una regola, è in rosso; la ricerca [Bewehrung:del] le "
            "rispetta. Le barre oltre ⌀30 e [Bewehrung:un] trasversale inferiore al 20 % "
            "[Bewehrung:del] principale del suo lato sono in grigio presso [Bewehrung:il]: lì "
            "[Norm:il] ammette eccezioni."),
    "Weg": "Procedimento",
    "Werkzeug": "Strumento",
    "Widerstand gleich gewählt wie die Tragsicherheit: deren Linie":
        "[Widerstand:Sg] scelta come per [Tragsicherheit:il]: la sua curva",
    "Wofür": "Serve per",
    "Zug oben: danach richtet sich ω_w – Klicken schaltet um":
        "Trazione in alto: ω_w dipende da essa – clic per cambiare",
    "Zug unten: danach richtet sich ω_w – Klicken schaltet um":
        "Trazione in basso: ω_w dipende da essa – clic per cambiare",
    "alle Lagen und die Bügel": "tutti gli strati e [Bügel:i]",
    "alle Verformungsfälle dieser Platte: ω_w wird je gezogene Seite einmal gerechnet":
        (
            "tutti i casi di [Verformung:sg] di questa [Platte:sg]: ω_w è calcolato singolarmente "
            "per ogni lato teso"),
    "f_ctm, f_yk; σ_s,adm nach Tab. 17 und Rissanforderung":
        "f_ctm, f_yk; σ_s,adm secondo la tab. 17 e il requisito di fessurazione",
    "gilt erst mit Bügeln": "vale solo con [Bügel:pl]",
    "gilt nicht: es liegen Bügel": "non vale: ci sono [Bügel:pl]",
    (
        "je x-Lage A_s·f_yd gegen die Risskraft ihrer Hälfte, über die ganze Dicke (ohne "
        "Begrenzung auf 500 mm)"):
        (
            "per strato x A_s·f_yd rispetto alla forza di fessurazione della sua metà, su tutto lo"
            " spessore (senza limitazione a 500 mm)"),
    "keine x-Bewehrung": "nessuna [Bewehrung:sg] x",
    "lichter Abstand in jeder Lage mindestens max(D_max; ⌀; 20 mm)":
        "distanza libera in ogni strato almeno max(D_max; ⌀; 20 mm)",
    "nach Rechenwahl, nur präzise → E_c,eff = E_cm / (1 + φ)":
        "secondo le opzioni di [Berechnung:sg], solo preciso → E_c,eff = E_cm / (1 + φ)",
    (
        "nicht gerechnet – ein Drillmoment selbst zum Moment zählen: m_xd + |m_xyd| ≤ m_xRd (SIA "
        "262:2025, 4.3.2.6)"):
        (
            "non calcolato – sommare da sé [Torsionsmoment:un] al [Moment:sg]: m_xd + |m_xyd| ≤ "
            "m_xRd (SIA 262:2025, 4.3.2.6)"),
    "nur Tragrichtung x": "solo direzione portante x",
    "nur massige Bauteile: je Rand 250 mm Zugzone, k_t für 500 mm (SIA 262:2025, 4.4.2.3.7)":
        (
            "solo [Bauteil:pl] massicci: zona tesa di 250 mm per [Rand:sg], k_t per 500 mm (SIA "
            "262:2025, 4.4.2.3.7)"),
    "oben im Fenster, für alle Fälle der Platte; Vorgabe 2":
        "in alto nella finestra, per tutti i casi [Platte:del]; predefinito 2",
    "oben|rand": "sopra",
    "unten|rand": "sotto",
    "w in mm · L in m · nur x": "w in mm · L in m · solo x",
    "w mit E_cm ermittelt, mal Vergrösserungsfaktor ω_w der gezogenen Seite":
        "w determinato con E_cm, moltiplicato per il fattore di amplificazione ω_w del lato teso",
    "w mit der Steifigkeit E_cm ermitteln.": "Determinare w con [Steifigkeit:il] E_cm.",
    "w_max = L/350 – SIA 260:2013, Tab. 3: häufige Last, Funktionstüchtigkeit und Komfort":
        "w_max = L/350 – SIA 260:2013, tab. 3: [Last:sg] frequente, funzionalità e comfort",
    "{bezug} in x, je {y} mm in y": "{bezug} in x, per {y} mm in y",
    "{bezug} · V je m": "{bezug} · V per m",
    "{n} {n:Einwirkung|Einwirkungen}": "{n} {n:azione|azioni}",
    "α_eff = Widerstand / Einwirkung ≥ 1": "α_eff = [Widerstand:sg] / [Einwirkung:sg] ≥ 1",
    "σ_s,adm mit dem dicksten Stab der Tragrichtung":
        "σ_s,adm con la barra più grossa della direzione portante",
    (
        "M-N je Material nach Rechenwahl: Bemessung (f_cd, f_yd → M_Rd), charakteristisch (f_ck, "
        "f_yk → M_Rk), gemischt M_R; V immer mit Bemessungswerten"):
        (
            "M-N per [Material:sg] secondo le opzioni di [Berechnung:sg]: [Bemessung:sg] (f_cd, "
            "f_yd → M_Rd), caratteristico (f_ck, f_yk → M_Rk), misto M_R; V sempre con "
            "[Bemessungswert:i]"),
    "M_Rd bei N = 0 gegen Rissmoment des ungerissenen Querschnitts":
        "M_Rd con N = 0 rispetto [Rissmoment:al] [Querschnitt:del] non fessurata",
    "M_Rd immer mit Bemessungswerten (f_cd, f_yd), M_Riss Mittelwert (f_ctm)":
        "M_Rd sempre con [Bemessungswert:i] (f_cd, f_yd), M_Riss [Mittelwert:sg] (f_ctm)",
    "ohne Bügel k_d·τ_cd·d_v mit m_Rd, mit Bügeln Fachwerk bei günstigster Neigung":
        (
            "senza [Bügel:pl] k_d·τ_cd·d_v con m_Rd, con [Bügel:pl], [Fachwerk:un] "
            "all’inclinazione più favorevole"),
    "nur mit Bügeln: ΔN = |V|·cot α, halb in jedem Gurt; geht in M-N ein":
        "solo con [Bügel:pl]: ΔN = |V|·cot α, metà in ogni corrente; entra in M-N",
    (
        "das Grössere von ungerissen (103) und gerissen (104), SIA 262:2025, 4.4.3.2 – je Platte "
        "und gezogene Seite einmal gerechnet"):
        (
            "il maggiore fra non fessurato (103) e fessurato (104), SIA 262:2025, 4.4.3.2 – "
            "calcolato singolarmente per ogni [Platte:sg] e lato teso"),
    "den Vergrösserungsfaktor ω_w (SIA 262:2025, 4.4.3.2, Gl. (103) und (104))":
        "il fattore di amplificazione ω_w (SIA 262:2025, 4.4.3.2, eq. (103) e (104))",
}
