# Die Sätze aus web/js/querschnittsanalyse*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "die Decke trägt in Richtung ihrer Rippen: N, M_y und V_z über die ganze Breite b (5.4.1.1)":
        (
            "[Decke:il] porta nella direzione delle sue [Rippe:pl]: N, M_y e V_z su tutta la "
            "larghezza b (5.4.1.1)"),
    (
        "plastisch wie der Verbundträger: der Beton mit 0.85 · f_cd nur gedrückt, Blech und "
        "Betonstahl gezogen; bei negativem Moment ohne das Blech (5.4.3.2)"):
        (
            "plastico come [Träger:il] mista: [Beton:il] con 0.85 · f_cd solo compresso, "
            "[Blech:il] e [Betonstahl:il] tesi; con [Moment:un] negativo senza [Blech:il] "
            "(5.4.3.2)"),
    (
        "V_Rd = k_d · τ_cd · d_p · b_0 / b_s je Breite, mit k_d = 0.8 bis d_p = 150 mm (26) – "
        "darüber grau"):
        (
            "V_Rd = k_d · τ_cd · d_p · b_0 / b_s per larghezza, con k_d = 0.8 fino a d_p = 150 mm "
            "(26) – oltre, in grigio"),
    "V_L,Rd nach der m-k-Methode (28) – was er braucht, steht in der Kachel «Längsschub»":
        (
            "V_L,Rd secondo [Verfahren:il] m-k (28) – ciò che gli serve è nel riquadro "
            "«[Längsschub:Sg]»"),
    "je Material nach Wahl, oben in diesem Fenster":
        "per [Material:sg] secondo la scelta, in alto in questa finestra",
    "linear am Bruttoquerschnitt: N/A, je Achse M/W an der weitesten Faser":
        "lineare [Querschnitt:sul] lorda: N/A, per [Achse:sg] M/W alla fibra più esterna",
    "Zug (6), Druck (10), Biegung (14), Biegung mit Zug (21) oder mit Druck (22)":
        (
            "Trazione (6), compressione (10), [Biegung:sg] (14), [Biegung:sg] con trazione (21) o "
            "con compressione (22)"),
    "τ = V·S/(I·b) nach Jourawski; Torsion nur am Rechteck – (23), (24), (25)":
        "τ = V·S/(I·b) secondo Jourawski; [Torsion:sg] solo per il rettangolo – (23), (24), (25)",
    "Brettschichtholz unter 600 mm Höhe: f_m,d um y mal k_h (5)":
        "[Holz:Sg] lamellare sotto 600 mm di altezza: f_m,d attorno a y per k_h (5)",
    "η_w der Feuchteklasse, mal η_t = 1.4 in einem stossartigen Fall (2.2.6)":
        "η_w [Feuchteklasse:del], per η_t = 1.4 in un caso d’urto (2.2.6)",
    (
        "Stahl und Beton tragen zusammen, ohne Schlupf (5.1.2.1); ob Dübel dafür reichen, prüft "
        "das Werkzeug dann nicht"):
        (
            "Acciaio e [Beton:sg] lavorano insieme, senza [Gleiten:sg] (5.1.2.1); se [Dübel:i] "
            "bastano, lo strumento allora non lo controlla"),
    "voll": "completa",
    (
        "je Kopfbolzendübel der kleinere aus Betonstauchung (30) und Versagen des Dübels (31), mit"
        " γ_v = 1.25"):
        (
            "per piolo con testa il minore tra lo schiacciamento [Beton:del] (30) e [Bruch:il] del"
            " piolo (31), con γ_v = 1.25"),
    "je Lastfall: die Dübel zwischen seinem Schnitt und dem nächsten Momentennullpunkt":
        (
            "per [Lastfall:sg]: [Dübel:i] tra la sua [Schnitt:sg] e il punto di [Moment:sg] nullo "
            "più vicino"),
    "N · P_Rd gegen die Kraft im Beton bei voller Verdübelung: η = N / N_f":
        "N · P_Rd rispetto alla forza [Beton:nel] con [Verdübelung:sg] completa: η = N / N_f",
    (
        "positives Moment und ein doppelsymmetrisches Profil: (29) mit L_e, dem Abstand der "
        "Momentennullpunkte; sonst 1 – negativ ist ein Moment, das die Seite des Betons zieht"):
        (
            "[Moment:sg] positivo e [Profil:un] a doppia simmetria: (29) con L_e, la distanza tra "
            "i punti di [Moment:sg] nullo; altrimenti 1 – un [Moment:sg] è negativo se tende il "
            "lato [Beton:del]"),
    "teilweise": "parziale",
    (
        "unter der vollen Verdübelung trägt der Beton nur N · P_Rd: Beton und Stahl je mit ihrer "
        "Nulllinie (6.1.1.6)"):
        (
            "sotto la [Verdübelung:sg] completa [Beton:il] porta solo N · P_Rd: [Beton:sg] e "
            "acciaio, ciascuno con il proprio [Nulllinie:sg] (6.1.1.6)"),
    "wie feucht das Holz im Bauwerk im Mittel ist – SIA 265, Tabelle 3":
        "quanto è umido in media [Holz:il] [Bauwerk:nel] – SIA 265, tabella 3",
    "mindert jeden Bemessungswert des Holzes: 1.0, 0.8, 0.6 – Tabelle 4":
        "riduce ogni [Bemessungswert:sg] [Holz:del]: 1.0, 0.8, 0.6 – tabella 4",
    "Analysen": "Analisi",
    "die Spannung-Dehnung-Analysen rechnen ohne η_w":
        "le analisi [Spannung:sg]-[Dehnung:sg] calcolano senza η_w",
    "reine Biegung (N = 0) je Richtung: Zug unten, oben, links, rechts":
        (
            "[Biegung:sg] pura (N = 0) per direzione: trazione in basso, in alto, a sinistra, a "
            "destra"),
    (
        "senkrecht zur Nulllinie, ab dem gedrücktesten Betonpunkt; d bis zum Schwerpunkt der "
        "gezogenen Stäbe"):
        (
            "perpendicolare [Nulllinie:al], dal punto [Beton:del] più compresso; d fino "
            "[Schwerpunkt:al] delle barre tese"),
    "nur Zug unten und oben": "solo trazione in basso e in alto",
    "M_Rd bei N = 0 je Richtung gegen das Rissmoment des Bruttoquerschnitts":
        "M_Rd con N = 0 per direzione rispetto [Rissmoment:al] [Querschnitt:del] lorda",
    "M_Rd nach Werkstoffwahl, M_Riss mit f_ct,eff = k_t·f_ctm":
        "M_Rd secondo la scelta [Werkstoff:dei], M_Riss con f_ct,eff = k_t·f_ctm",
    (
        "der ganze Querschnitt reisst: Σ A_c·k_t·f_ctm, t = kleinere Abmessung; gegen alle Stäbe "
        "mit f_yd, ohne Begrenzung auf 500 mm"):
        (
            "tutta [Querschnitt:il] è fessurata: Σ A_c·k_t·f_ctm, t = dimensione minore; rispetto "
            "a tutte le barre con f_yd, senza limitazione a 500 mm"),
    "je Fall zur gewählten Zugseite": "per caso, verso il lato teso scelto",
    "vom gedrückten Rand bis zum entferntesten Stab in Zugrichtung":
        "[Rand:dal] compresso fino alla barra più lontana in direzione della trazione",
    "der ganze Querschnitt reisst: Σ A_c·k_t·f_ctm, t = kleinere Abmessung; gegen alle Stäbe":
        (
            "tutta [Querschnitt:il] è fessurata: Σ A_c·k_t·f_ctm, t = dimensione minore; rispetto "
            "a tutte le barre"),
    "nur massige Bauteile: Beton bis 250 mm vom Rand, k_t für 500 mm (SIA 262:2025, 4.4.2.3.7)":
        (
            "solo [Bauteil:pl] massicci: [Beton:il] fino a 250 mm [Rand:dal], k_t per 500 mm (SIA "
            "262:2025, 4.4.2.3.7)"),
    (
        "je Richtung M_Riss wie beim spröden Versagen, gegen das Moment, bei dem der erste "
        "gezogene Stab σ_s,adm erreicht – gerissen, präzise, eigenes φ"):
        (
            "per direzione M_Riss come per [Bruch:il] fragile, rispetto [Moment:al] al quale la "
            "prima barra tesa raggiunge σ_s,adm – fessurato, preciso, φ proprio"),
    "je Stab nach Tab. 17 mit seinem ⌀; verschmiert: fiktiver ⌀ bei 150 mm Teilung":
        (
            "per barra secondo la tabella 17 con il suo ⌀; distribuita: ⌀ fittizio con "
            "[Teilung:un] di 150 mm"),
    "Ebene am gerissenen Querschnitt; schief dreht die Nulllinie, bis N, M_y und M_z stimmen":
        (
            "Distribuzione piana [Dehnung:dei] [Querschnitt:sul] fessurata; in obliquo "
            "[Nulllinie:il] ruota finché N, M_y e M_z coincidono"),
    "je gezogenem Stab aus der Rissbreite, mit seinem ⌀; massgebend der kleinste Erfüllungsgrad":
        "per barra tesa [Rissbreite:dal], con il suo ⌀; determinante [Erfüllungsgrad:il] minimo",
    "Ebene am gerissenen Querschnitt, wie quasi-ständig":
        (
            "Distribuzione piana [Dehnung:dei] [Querschnitt:sul] fessurata, come per quasi "
            "permanente"),
    "eine Linie über dem Querschnitt, Länge = Hebelarm":
        "una linea [Querschnitt:sul], lunghezza = [Hebelarm:sg]",
    "ganzgradig zwischen α_min und α_max; bei Normalzug α_min mindestens 40°":
        "in gradi interi tra α_min e α_max; con trazione assiale α_min almeno 40°",
    "Längszug": "Trazione longitudinale",
    "ΔN = |V|·cot α je Wand, in der Wandmitte; geht in M-N ein":
        "ΔN = |V|·cot α per [Wand:sg], a metà [Wand:del]; entra in M-N",
    (
        "Im Verbund rechnet der Querschnitt plastisch: der Beton mit 0.85 · f_cd über die ganze "
        "Druckzone und ohne Zug, Baustahl und Betonstahl mit ihrer Fliessgrenze (SIA 264, "
        "5.1.2.1). Eine Rechenart des Betons gibt es darum hier nicht."):
        (
            "Nella struttura mista [Querschnitt:il] si calcola in modo plastico: [Beton:il] con "
            "0.85 · f_cd su tutta [Druckzone:il] e senza trazione, [Baustahl:il] e [Betonstahl:il]"
            " con il loro [Fliessgrenze:sg] (SIA 264, 5.1.2.1). Qui non c’è quindi un modo di "
            "[Berechnung:sg] [Beton:del]."),
    (
        "Die Blechverbunddecke rechnet plastisch wie der Verbundträger: der Beton mit 0.85 · f_cd "
        "über die ganze Druckzone und ohne Zug, Betonstahl und Blech mit ihrer Fliessgrenze – das "
        "Blech nur gezogen und bei negativem Moment gar nicht (SIA 264, 5.4.3.2). Eine Rechenart "
        "des Betons gibt es darum hier nicht."):
        (
            "[Blechverbunddecke:Il] si calcola in modo plastico come [Träger:il] mista: [Beton:il]"
            " con 0.85 · f_cd su tutta [Druckzone:il] e senza trazione, [Betonstahl:il] e "
            "[Blech:il] con il loro [Fliessgrenze:sg] – [Blech:il] solo tesa, e per nulla con "
            "[Moment:un] negativo (SIA 264, 5.4.3.2). Qui non c’è quindi un modo di "
            "[Berechnung:sg] [Beton:del]."),
    "Kopfbolzendübel zwischen diesem Schnitt und dem nächsten Momentennullpunkt – N in (29)":
        (
            "Pioli con testa tra questa [Schnitt:sg] e il punto di [Moment:sg] nullo più vicino – "
            "N in (29)"),
    (
        "Abstand der Momentennullpunkte – im positiven Moment bestimmt er den kleinsten "
        "Verdübelungsgrad (29)"):
        (
            "Distanza tra i punti di [Moment:sg] nullo – con [Moment:un] positivo determina il "
            "grado di [Verdübelung:sg] minimo (29)"),
    "y nach rechts, z nach oben, mm": "y verso destra, z verso l’alto, mm",
    "Querkraft und Torsion: Fachwerk je Wand":
        "[Querkraft:Sg] e [Torsion:sg]: [Fachwerk:sg] per [Wand:sg]",
    "Kleinste Neigung der Druckdiagonalen, ganze °; bei Normalzug mindestens 40°":
        "Inclinazione minima [Druckdiagonale:dei], ° interi; con trazione assiale almeno 40°",
    "Längszugkraft aus Querkraft und Torsion berücksichtigen":
        "Considerare [Zugkraft:il] longitudinale dovuta [Querkraft:al] e [Torsion:al]",
    "Ohne Lastfall kein Nachweis.": "Senza [Lastfall:sg] [Nachweis:nessun].",
    "Zug unten und oben": "Trazione in basso e in alto",
    "Zug unten, oben, links, rechts": "Trazione in basso, in alto, a sinistra, a destra",
    "M_y > 0 Zug unten": "M_y > 0 trazione in basso",
    "N > 0 Zug": "N > 0 trazione",
    "M_z > 0 Zug links": "M_z > 0 trazione a sinistra",
    "V_y nach rechts": "V_y verso destra",
    "T im Gegenuhrzeigersinn": "T in senso antiorario",
    "V_z nach oben": "V_z verso l’alto",
    "Vorzeichen: {teile}": "Convenzione dei segni: {teile}",
    "Zug: M_y > 0": "Trazione: M_y > 0",
    "Zug: M_z > 0": "Trazione: M_z > 0",
    "N > 0: Zug. Bezugspunkt: Schwerpunkt S":
        "N > 0: trazione. Punto di riferimento: [Schwerpunkt:sg] S",
    "Feuchteklasse nach SIA 265": "[Feuchteklasse:Sg] secondo SIA 265",
    "Feuchte­klasse": "[Feuchteklasse:Sg]",
    "Feuchteklasse": "[Feuchteklasse:Sg]",
    "Wie feucht das Holz im Bauwerk im Mittel ist":
        "Quanto è umido in media [Holz:il] [Bauwerk:nel]",
    "Durchmesser des Schafts": "Diametro del gambo",
    "Länge des Dübels, aufgeschweisst, mit dem Kopf":
        "Lunghezza del piolo, saldato, testa compresa",
    "Zugfestigkeit des Dübelstahls – Vorgabe nach SIA 263, Tabelle 3":
        (
            "[Zugfestigkeit:Sg] dell’acciaio dei pioli – valore predefinito secondo SIA 263, "
            "tabella 3"),
    (
        "Wie viele Dübel bis zum Momentennullpunkt sitzen und wie weit die Momentennullpunkte "
        "auseinander liegen, steht je Lastfall in der Tragsicherheit."):
        (
            "Quanti [Dübel:pl] ci sono fino al punto di [Moment:sg] nullo e quanto distano tra "
            "loro i punti di [Moment:sg] nullo è indicato per [Lastfall:sg] [Tragsicherheit:nel]."),
    "Verdübelung nach SIA 264": "[Verdübelung:Sg] secondo SIA 264",
    "Ver­dübelung": "[Verdübelung:Sg]",
    "Stahl und Beton voll verdübelt angenommen oder mit Kopfbolzendübeln gerechnet":
        (
            "Acciaio e [Beton:sg] supposti in [Verdübelung:sg] completa, o calcolati con pioli con"
            " testa"),
    "Kopfbolzen ⌀{d} × {h} mm": "Piolo con testa ⌀{d} × {h} mm",
    "Zugseite: die Seite, die ein positives Moment zieht":
        "Lato teso: il lato teso da [Moment:un] positivo",
    "N in kN · M in kNm": "N in kN · M in kNm",
    "Unter Biegung mit den Rechenwerten der Tragsicherheit, unter Zug mit f_yd.":
        "A [Biegung:sg] con [Bemessungswert:i] [Tragsicherheit:del], a trazione con f_yd.",
    "Zugseite: die Seite, zu der sich der Stab biegt":
        "Lato teso: il lato verso cui si inflette [Stab:il]",
    "Kein Knicknachweis.": "[Nachweis:Nessun] [Knicken:al].",
    "Dehnungsebene über Fasern; schief: die Nulllinie dreht, bis M_Rd in Richtung M_Ed zeigt":
        (
            "Distribuzione piana [Dehnung:dei] sulle fibre; in obliquo: [Nulllinie:il] ruota "
            "finché M_Rd punta nella direzione di M_Ed"),
    "{titel}, unter häufiger Einwirkung": "{titel}, sotto [Einwirkung:sg] frequente",
    "{titel}, unter quasi-ständiger Einwirkung": "{titel}, sotto [Einwirkung:sg] quasi permanente",
    "elastisch auf die Schubwände verteilt (Federn b_w·l), Zellen nach Bredt; je Wand Fachwerk":
        (
            "distribuito elasticamente [Schubwand:sui] (molle b_w·l), celle secondo Bredt; "
            "[Fachwerk:un] per [Wand:sg]"),
    "je Blech jedes Profils aus c/t, im Lastfall; frei gezeichnet und gedrückt höchstens 3":
        (
            "per [Blech:sg] di ogni [Profil:sg] da c/t, [Lastfall:nel]; disegnata liberamente e "
            "compressa, al massimo 3"),
    (
        "Klasse 1 und 2 plastisch, die Nulllinie dreht, bis M_Rd in Richtung M_Ed zeigt; 3 "
        "elastisch (54); 4 am wirksamen Querschnitt (60)"):
        (
            "[Sorte:Pl] 1 e 2 plastiche, [Nulllinie:il] ruota finché M_Rd punta nella direzione di"
            " M_Ed; 3 elastica (54); 4 [Querschnitt:sul] efficace (60)"),
    (
        "je Richtung gegen V_Rd der Profile; über der Hälfte von V_Rd tragen die Bleche, in denen "
        "sie steht, für M-N nur noch 1 − (V/V_Rd)²"):
        (
            "per direzione rispetto a V_Rd [Profil:dei]; oltre la metà di V_Rd [Blech:i] che lo "
            "portano contano per M-N solo 1 − (V/V_Rd)²"),
    "nicht nachgewiesen – SIA 263 nennt keinen Torsionswiderstand des Querschnitts":
        (
            "non verificato – la SIA 263 non indica [Widerstand:nessun] [Torsion:al] "
            "[Querschnitt:del]"),
    "je Baustahl nach Wahl, oben in diesem Fenster":
        "per [Baustahl:sg] secondo la scelta, in alto in questa finestra",
    (
        "je Blech jedes Profils aus c/t an der plastischen Nulllinie des Lastfalls; über Klasse 2 "
        "rechnet der Verbund noch nicht"):
        (
            "per [Blech:sg] di ogni [Profil:sg] da c/t [Nulllinie:al] plastico [Lastfall:del]; "
            "oltre [Sorte:il] 2 la struttura mista non si calcola ancora"),
    "Kammerbeton": "[Beton:Sg] di riempimento",
    (
        "deckt Beton im I-Profil den Flansch innen oder den Steg beidseits, gelten die Grenzen der"
        " Tabelle 3 und von 5.2.1.3"):
        (
            "se [Beton:il] [Profil:nel] a I copre [Flansch:il] all’interno o [Steg:il] su entrambi"
            " i lati, valgono i limiti della tabella 3 e di 5.2.1.3"),
    (
        "plastisch: der Beton mit 0.85 · f_cd und nur auf Druck; die Nulllinie dreht, bis M_Rd in "
        "Richtung M_Ed zeigt"):
        (
            "plastico: [Beton:il] con 0.85 · f_cd e solo a compressione; [Nulllinie:il] ruota "
            "finché M_Rd punta nella direzione di M_Ed"),
    (
        "mit Kopfbolzendübeln je Lastfall: η = N · P_Rd / |N_c,f| gegen η_min (29); reichen sie "
        "nicht für die volle Verdübelung, rechnet M-N mit Teilverdübelung (6.1.1.6)"):
        (
            "con pioli con testa per [Lastfall:sg]: η = N · P_Rd / |N_c,f| rispetto a η_min (29); "
            "se non bastano per [Verdübelung:un] completa, M-N si calcola con [Verdübelung:sg] "
            "parziale (6.1.1.6)"),
    "Baustahl S420 und S460: M_pl,Rd mal β, wenn x_p/h über 0.15 liegt (Figur 1)":
        "[Baustahl:Sg] S420 e S460: M_pl,Rd per β se x_p/h supera 0.15 (figura 1)",
    "zieht ihn ein Moment, rechnet es plastisch nur mit Klasse B oder C (5.1.2.3)":
        "se è teso da [Moment:un], [Berechnung:sg] plastico solo con [Sorte:sg] B o C (5.1.2.3)",
    (
        "der Stahl allein, je Richtung gegen V_Rd der Profile; über der Hälfte von V_Rd tragen die"
        " Bleche, in denen sie steht, für M-N nur noch 1 − (V/V_Rd)²"):
        (
            "l’acciaio da solo, per direzione rispetto a V_Rd [Profil:dei]; oltre la metà di V_Rd "
            "[Blech:i] che lo portano contano per M-N solo 1 − (V/V_Rd)²"),
    "nicht nachgewiesen": "non verificato",
}
