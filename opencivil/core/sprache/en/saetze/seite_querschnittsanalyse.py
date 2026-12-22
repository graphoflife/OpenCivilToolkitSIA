# Die Sätze aus web/js/querschnittsanalyse*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "die Decke trägt in Richtung ihrer Rippen: N, M_y und V_z über die ganze Breite b (5.4.1.1)":
        (
            "the [Decke:sg] carries in the direction of its [Rippe:pl]: N, M_y and V_z over the "
            "full width b (5.4.1.1)"),
    (
        "plastisch wie der Verbundträger: der Beton mit 0.85 · f_cd nur gedrückt, Blech und "
        "Betonstahl gezogen; bei negativem Moment ohne das Blech (5.4.3.2)"):
        (
            "plastic like the composite [Balken:sg]: the [Beton:sg] at 0.85 · f_cd in compression "
            "only, [Blech:sg] and [Betonstahl:sg] in tension; under a negative [Moment:sg] without"
            " the [Blech:sg] (5.4.3.2)"),
    (
        "V_Rd = k_d · τ_cd · d_p · b_0 / b_s je Breite, mit k_d = 0.8 bis d_p = 150 mm (26) – "
        "darüber grau"):
        (
            "V_Rd = k_d · τ_cd · d_p · b_0 / b_s per width, with k_d = 0.8 up to d_p = 150 mm (26)"
            " – grey above that"),
    "V_L,Rd nach der m-k-Methode (28) – was er braucht, steht in der Kachel «Längsschub»":
        "V_L,Rd by the m-k [Verfahren:sg] (28) – what it needs is in the tile “[Längsschub:Sg]”",
    "je Material nach Wahl, oben in diesem Fenster":
        "per [Material:sg] as selected, at the top of this window",
    "linear am Bruttoquerschnitt: N/A, je Achse M/W an der weitesten Faser":
        "linear on the gross [Querschnitt:sg]: N/A, per [Achse:sg] M/W at the extreme fibre",
    "Zug (6), Druck (10), Biegung (14), Biegung mit Zug (21) oder mit Druck (22)":
        (
            "Tension (6), compression (10), [Biegung:sg] (14), [Biegung:sg] with tension (21) or "
            "with compression (22)"),
    "τ = V·S/(I·b) nach Jourawski; Torsion nur am Rechteck – (23), (24), (25)":
        "τ = V·S/(I·b) after Jourawski; [Torsion:sg] only for a rectangle – (23), (24), (25)",
    "Brettschichtholz unter 600 mm Höhe: f_m,d um y mal k_h (5)":
        "Glulam below 600 mm depth: f_m,d about y times k_h (5)",
    "η_w der Feuchteklasse, mal η_t = 1.4 in einem stossartigen Fall (2.2.6)":
        "η_w of the [Feuchteklasse:sg], times η_t = 1.4 in an impact case (2.2.6)",
    (
        "Stahl und Beton tragen zusammen, ohne Schlupf (5.1.2.1); ob Dübel dafür reichen, prüft "
        "das Werkzeug dann nicht"):
        (
            "Steel and [Beton:sg] act together, without slip (5.1.2.1); whether the [Dübel:pl] "
            "suffice for this is then not checked by the tool"),
    "voll": "full",
    (
        "je Kopfbolzendübel der kleinere aus Betonstauchung (30) und Versagen des Dübels (31), mit"
        " γ_v = 1.25"):
        (
            "per headed stud the smaller of [Beton:sg] crushing (30) and [Bruch:sg] of the stud "
            "(31), with γ_v = 1.25"),
    "je Lastfall: die Dübel zwischen seinem Schnitt und dem nächsten Momentennullpunkt":
        (
            "per [Lastfall:sg]: the [Dübel:pl] between its [Schnitt:sg] and the nearest point of "
            "zero [Moment:sg]"),
    "N · P_Rd gegen die Kraft im Beton bei voller Verdübelung: η = N / N_f":
        "N · P_Rd against the force in the [Beton:sg] at full [Verdübelung:sg]: η = N / N_f",
    (
        "positives Moment und ein doppelsymmetrisches Profil: (29) mit L_e, dem Abstand der "
        "Momentennullpunkte; sonst 1 – negativ ist ein Moment, das die Seite des Betons zieht"):
        (
            "positive [Moment:sg] and a doubly symmetric [Profil:sg]: (29) with L_e, the distance "
            "between the points of zero [Moment:sg]; otherwise 1 – a [Moment:sg] is negative if it"
            " puts the [Beton:sg] side in tension"),
    "teilweise": "partial",
    (
        "unter der vollen Verdübelung trägt der Beton nur N · P_Rd: Beton und Stahl je mit ihrer "
        "Nulllinie (6.1.1.6)"):
        (
            "below full [Verdübelung:sg] the [Beton:sg] carries only N · P_Rd: [Beton:sg] and "
            "steel, each with its own [Nulllinie:sg] (6.1.1.6)"),
    "wie feucht das Holz im Bauwerk im Mittel ist – SIA 265, Tabelle 3":
        "how moist the [Holz:sg] is on average in the [Tragwerk:sg] – SIA 265, Table 3",
    "mindert jeden Bemessungswert des Holzes: 1.0, 0.8, 0.6 – Tabelle 4":
        "reduces every [Bemessungswert:sg] of the [Holz:sg]: 1.0, 0.8, 0.6 – Table 4",
    "Analysen": "Analyses",
    "die Spannung-Dehnung-Analysen rechnen ohne η_w":
        "the [Spannung:sg]-[Dehnung:sg] analyses work without η_w",
    "reine Biegung (N = 0) je Richtung: Zug unten, oben, links, rechts":
        "pure [Biegung:sg] (N = 0) per direction: tension at bottom, top, left, right",
    (
        "senkrecht zur Nulllinie, ab dem gedrücktesten Betonpunkt; d bis zum Schwerpunkt der "
        "gezogenen Stäbe"):
        (
            "perpendicular to the [Nulllinie:sg], from the most compressed [Beton:sg] point; d to "
            "the [Schwerpunkt:sg] of the bars in tension"),
    "nur Zug unten und oben": "tension at bottom and top only",
    "M_Rd bei N = 0 je Richtung gegen das Rissmoment des Bruttoquerschnitts":
        "M_Rd at N = 0 per direction against the [Rissmoment:sg] of the gross [Querschnitt:sg]",
    "M_Rd nach Werkstoffwahl, M_Riss mit f_ct,eff = k_t·f_ctm":
        "M_Rd according to the selected [Werkstoff:pl], M_Riss with f_ct,eff = k_t·f_ctm",
    "je Fall zur gewählten Zugseite": "per case, towards the selected tension side",
    "vom gedrückten Rand bis zum entferntesten Stab in Zugrichtung":
        "from the compressed [Rand:sg] to the farthest bar in the direction of tension",
    "nur massige Bauteile: Beton bis 250 mm vom Rand, k_t für 500 mm (SIA 262:2025, 4.4.2.3.7)":
        (
            "massive [Bauteil:pl] only: [Beton:sg] up to 250 mm from the [Rand:sg], k_t for 500 mm"
            " (SIA 262:2025, 4.4.2.3.7)"),
    (
        "je Richtung M_Riss wie beim spröden Versagen, gegen das Moment, bei dem der erste "
        "gezogene Stab σ_s,adm erreicht – gerissen, präzise, eigenes φ"):
        (
            "per direction M_Riss as for brittle [Bruch:sg], against the [Moment:sg] at which the "
            "first bar in tension reaches σ_s,adm – cracked, precise, own φ"),
    "je Stab nach Tab. 17 mit seinem ⌀; verschmiert: fiktiver ⌀ bei 150 mm Teilung":
        "per bar according to Table 17 with its ⌀; smeared: notional ⌀ at 150 mm [Teilung:sg]",
    "Ebene am gerissenen Querschnitt; schief dreht die Nulllinie, bis N, M_y und M_z stimmen":
        (
            "Plane on the cracked [Querschnitt:sg]; when oblique, the [Nulllinie:sg] rotates until"
            " N, M_y and M_z match"),
    "je gezogenem Stab aus der Rissbreite, mit seinem ⌀; massgebend der kleinste Erfüllungsgrad":
        (
            "per bar in tension from the [Rissbreite:sg], with its ⌀; the smallest "
            "[Erfüllungsgrad:sg] governs"),
    "Ebene am gerissenen Querschnitt, wie quasi-ständig":
        "Plane on the cracked [Querschnitt:sg], as for quasi-permanent",
    "eine Linie über dem Querschnitt, Länge = Hebelarm":
        "a line on the [Querschnitt:sg], length = [Hebelarm:sg]",
    "ganzgradig zwischen α_min und α_max; bei Normalzug α_min mindestens 40°":
        "in whole degrees between α_min and α_max; under axial tension α_min at least 40°",
    "Längszug": "Longitudinal tension",
    "ΔN = |V|·cot α je Wand, in der Wandmitte; geht in M-N ein":
        "ΔN = |V|·cot α per [Wand:sg], at the middle of the [Wand:sg]; included in M-N",
    (
        "Im Verbund rechnet der Querschnitt plastisch: der Beton mit 0.85 · f_cd über die ganze "
        "Druckzone und ohne Zug, Baustahl und Betonstahl mit ihrer Fliessgrenze (SIA 264, "
        "5.1.2.1). Eine Rechenart des Betons gibt es darum hier nicht."):
        (
            "In composite construction the [Querschnitt:sg] is calculated plastically: the "
            "[Beton:sg] with 0.85 · f_cd over the whole [Druckzone:sg] and without tension, "
            "[Baustahl:sg] and [Betonstahl:sg] with their [Fliessgrenze:sg] (SIA 264, 5.1.2.1). "
            "There is therefore no [Berechnung:sg] mode for the [Beton:sg] here."),
    (
        "Die Blechverbunddecke rechnet plastisch wie der Verbundträger: der Beton mit 0.85 · f_cd "
        "über die ganze Druckzone und ohne Zug, Betonstahl und Blech mit ihrer Fliessgrenze – das "
        "Blech nur gezogen und bei negativem Moment gar nicht (SIA 264, 5.4.3.2). Eine Rechenart "
        "des Betons gibt es darum hier nicht."):
        (
            "The [Blechverbunddecke:sg] is calculated plastically like the composite [Balken:sg]: "
            "the [Beton:sg] with 0.85 · f_cd over the whole [Druckzone:sg] and without tension, "
            "[Betonstahl:sg] and [Blech:sg] with their [Fliessgrenze:sg] – the [Blech:sg] in "
            "tension only and not at all under a negative [Moment:sg] (SIA 264, 5.4.3.2). There is"
            " therefore no [Berechnung:sg] mode for the [Beton:sg] here."),
    "Kopfbolzendübel zwischen diesem Schnitt und dem nächsten Momentennullpunkt – N in (29)":
        (
            "Headed studs between this [Schnitt:sg] and the nearest point of zero [Moment:sg] – N "
            "in (29)"),
    (
        "Abstand der Momentennullpunkte – im positiven Moment bestimmt er den kleinsten "
        "Verdübelungsgrad (29)"):
        (
            "Distance between the points of zero [Moment:sg] – under a positive [Moment:sg] it "
            "governs the minimum degree of [Verdübelung:sg] (29)"),
    "y nach rechts, z nach oben, mm": "y to the right, z upwards, mm",
    "Querkraft und Torsion: Fachwerk je Wand":
        "[Querkraft:Sg] and [Torsion:sg]: [Fachwerk:sg] per [Wand:sg]",
    "Kleinste Neigung der Druckdiagonalen, ganze °; bei Normalzug mindestens 40°":
        (
            "Smallest inclination of the [Druckdiagonale:pl], whole °; under axial tension at "
            "least 40°"),
    "Längszugkraft aus Querkraft und Torsion berücksichtigen":
        "Include the longitudinal [Zugkraft:sg] from [Querkraft:sg] and [Torsion:sg]",
    "Ohne Lastfall kein Nachweis.": "No [Lastfall:sg], no [Nachweis:sg].",
    "Zug unten und oben": "Tension at bottom and top",
    "Zug unten, oben, links, rechts": "Tension at bottom, top, left, right",
    "M_y > 0 Zug unten": "M_y > 0 tension at bottom",
    "N > 0 Zug": "N > 0 tension",
    "M_z > 0 Zug links": "M_z > 0 tension at left",
    "V_y nach rechts": "V_y to the right",
    "T im Gegenuhrzeigersinn": "T anticlockwise",
    "V_z nach oben": "V_z upwards",
    "Vorzeichen: {teile}": "Sign convention: {teile}",
    "Zug: M_y > 0": "Tension: M_y > 0",
    "Zug: M_z > 0": "Tension: M_z > 0",
    "N > 0: Zug. Bezugspunkt: Schwerpunkt S": "N > 0: tension. Reference point: [Schwerpunkt:sg] S",
    "Feuchteklasse nach SIA 265": "[Feuchteklasse:Sg] according to SIA 265",
    "Feuchte­klasse": "[Feuchteklasse:Sg]",
    "Feuchteklasse": "[Feuchteklasse:Sg]",
    "Wie feucht das Holz im Bauwerk im Mittel ist":
        "How moist the [Holz:sg] is on average in the [Tragwerk:sg]",
    "Durchmesser des Schafts": "Diameter of the shank",
    "Länge des Dübels, aufgeschweisst, mit dem Kopf":
        "Length of the stud, as welded, including the head",
    "Zugfestigkeit des Dübelstahls – Vorgabe nach SIA 263, Tabelle 3":
        "[Zugfestigkeit:Sg] of the stud steel – default according to SIA 263, Table 3",
    (
        "Wie viele Dübel bis zum Momentennullpunkt sitzen und wie weit die Momentennullpunkte "
        "auseinander liegen, steht je Lastfall in der Tragsicherheit."):
        (
            "How many [Dübel:pl] sit up to the point of zero [Moment:sg], and how far apart the "
            "points of zero [Moment:sg] are, is given per [Lastfall:sg] under [Tragsicherheit:sg]."),
    "Verdübelung nach SIA 264": "[Verdübelung:Sg] according to SIA 264",
    "Ver­dübelung": "[Verdübelung:Sg]",
    "Stahl und Beton voll verdübelt angenommen oder mit Kopfbolzendübeln gerechnet":
        "Steel and [Beton:sg] assumed fully connected, or calculated with headed studs",
    "Kopfbolzen ⌀{d} × {h} mm": "Headed stud ⌀{d} × {h} mm",
    "Zugseite: die Seite, die ein positives Moment zieht":
        "Tension side: the side put in tension by a positive [Moment:sg]",
    "N in kN · M in kNm": "N in kN · M in kNm",
    "Unter Biegung mit den Rechenwerten der Tragsicherheit, unter Zug mit f_yd.":
        (
            "Under [Biegung:sg] with the [Bemessungswert:pl] of [Tragsicherheit:sg], under tension"
            " with f_yd."),
    "Zugseite: die Seite, zu der sich der Stab biegt":
        "Tension side: the side towards which the [Stab:sg] bends",
    "Kein Knicknachweis.": "No [Knicken:sg] [Nachweis:sg].",
    "Dehnungsebene über Fasern; schief: die Nulllinie dreht, bis M_Rd in Richtung M_Ed zeigt":
        (
            "[Dehnung:Sg] plane over fibres; oblique: the [Nulllinie:sg] rotates until M_Rd points"
            " in the direction of M_Ed"),
    "{titel}, unter häufiger Einwirkung": "{titel}, under frequent [Einwirkung:pl]",
    "{titel}, unter quasi-ständiger Einwirkung": "{titel}, under quasi-permanent [Einwirkung:pl]",
    "elastisch auf die Schubwände verteilt (Federn b_w·l), Zellen nach Bredt; je Wand Fachwerk":
        (
            "distributed elastically to the [Schubwand:pl] (springs b_w·l), cells after Bredt; "
            "[Fachwerk:a] per [Wand:sg]"),
    "je Blech jedes Profils aus c/t, im Lastfall; frei gezeichnet und gedrückt höchstens 3":
        (
            "per [Blech:sg] of each [Profil:sg] from c/t, in the [Lastfall:sg]; freely drawn and "
            "in compression at most 3"),
    (
        "Klasse 1 und 2 plastisch, die Nulllinie dreht, bis M_Rd in Richtung M_Ed zeigt; 3 "
        "elastisch (54); 4 am wirksamen Querschnitt (60)"):
        (
            "Class 1 and 2 plastic, the [Nulllinie:sg] rotates until M_Rd points in the direction "
            "of M_Ed; 3 elastic (54); 4 on the effective [Querschnitt:sg] (60)"),
    (
        "je Richtung gegen V_Rd der Profile; über der Hälfte von V_Rd tragen die Bleche, in denen "
        "sie steht, für M-N nur noch 1 − (V/V_Rd)²"):
        (
            "per direction against V_Rd of the [Profil:pl]; above half of V_Rd, the [Blech:pl] "
            "carrying it count for M-N with only 1 − (V/V_Rd)²"),
    "nicht nachgewiesen – SIA 263 nennt keinen Torsionswiderstand des Querschnitts":
        "not verified – SIA 263 gives no [Torsion:sg] [Widerstand:sg] for the [Querschnitt:sg]",
    "je Baustahl nach Wahl, oben in diesem Fenster":
        "per [Baustahl:sg] as selected, at the top of this window",
    (
        "je Blech jedes Profils aus c/t an der plastischen Nulllinie des Lastfalls; über Klasse 2 "
        "rechnet der Verbund noch nicht"):
        (
            "per [Blech:sg] of each [Profil:sg] from c/t at the plastic [Nulllinie:sg] of the "
            "[Lastfall:sg]; above class 2, composite is not calculated yet"),
    "Kammerbeton": "Infill [Beton:sg]",
    (
        "deckt Beton im I-Profil den Flansch innen oder den Steg beidseits, gelten die Grenzen der"
        " Tabelle 3 und von 5.2.1.3"):
        (
            "if [Beton:sg] in the I-[Profil:sg] covers the inside of the [Flansch:sg] or both "
            "sides of the [Steg:sg], the limits of Table 3 and of 5.2.1.3 apply"),
    (
        "plastisch: der Beton mit 0.85 · f_cd und nur auf Druck; die Nulllinie dreht, bis M_Rd in "
        "Richtung M_Ed zeigt"):
        (
            "plastic: the [Beton:sg] at 0.85 · f_cd and in compression only; the [Nulllinie:sg] "
            "rotates until M_Rd points in the direction of M_Ed"),
    (
        "mit Kopfbolzendübeln je Lastfall: η = N · P_Rd / |N_c,f| gegen η_min (29); reichen sie "
        "nicht für die volle Verdübelung, rechnet M-N mit Teilverdübelung (6.1.1.6)"):
        (
            "with headed studs per [Lastfall:sg]: η = N · P_Rd / |N_c,f| against η_min (29); if "
            "they do not suffice for full [Verdübelung:sg], M-N is calculated with partial "
            "[Verdübelung:sg] (6.1.1.6)"),
    "Baustahl S420 und S460: M_pl,Rd mal β, wenn x_p/h über 0.15 liegt (Figur 1)":
        "[Baustahl:Sg] S420 and S460: M_pl,Rd times β if x_p/h exceeds 0.15 (Figure 1)",
    "zieht ihn ein Moment, rechnet es plastisch nur mit Klasse B oder C (5.1.2.3)":
        (
            "if a [Moment:sg] puts it in tension, plastic [Berechnung:sg] only with class B or C "
            "(5.1.2.3)"),
    (
        "der Stahl allein, je Richtung gegen V_Rd der Profile; über der Hälfte von V_Rd tragen die"
        " Bleche, in denen sie steht, für M-N nur noch 1 − (V/V_Rd)²"):
        (
            "the steel alone, per direction against V_Rd of the [Profil:pl]; above half of V_Rd, "
            "the [Blech:pl] carrying it count for M-N with only 1 − (V/V_Rd)²"),
    "nicht nachgewiesen": "not verified",
    "der ganze Querschnitt reisst: Σ A_c·k_t·f_ctm, t = kleinste Abmessung; gegen alle Stäbe":
        (
            "the whole [Querschnitt:sg] is cracked: Σ A_c·k_t·f_ctm, t = smallest dimension; "
            "against all bars"),
    (
        "der ganze Querschnitt reisst: Σ A_c·k_t·f_ctm, t = kleinste Abmessung; gegen alle Stäbe "
        "mit f_yd, ohne Begrenzung auf 500 mm"):
        (
            "the whole [Querschnitt:sg] is cracked: Σ A_c·k_t·f_ctm, t = smallest dimension; "
            "against all bars at f_yd, without the limit of 500 mm"),
}
