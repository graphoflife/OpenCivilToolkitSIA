# Die Sätze aus web/js/querschnittsanalyse*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "die Decke trägt in Richtung ihrer Rippen: N, M_y und V_z über die ganze Breite b (5.4.1.1)":
        (
            "[Decke:le] porte dans la direction de ses [Rippe:pl] : N, M_y et V_z sur toute la "
            "largeur b (5.4.1.1)"),
    (
        "plastisch wie der Verbundträger: der Beton mit 0.85 · f_cd nur gedrückt, Blech und "
        "Betonstahl gezogen; bei negativem Moment ohne das Blech (5.4.3.2)"):
        (
            "plastique comme [Träger:le] mixte : [Beton:le] avec 0.85 · f_cd seulement comprimé, "
            "[Blech:le] et [Betonstahl:le] tendus ; sous [Moment:un] négatif sans [Blech:le] "
            "(5.4.3.2)"),
    (
        "V_Rd = k_d · τ_cd · d_p · b_0 / b_s je Breite, mit k_d = 0.8 bis d_p = 150 mm (26) – "
        "darüber grau"):
        (
            "V_Rd = k_d · τ_cd · d_p · b_0 / b_s par largeur, avec k_d = 0.8 jusqu’à d_p = 150 mm "
            "(26) – en gris au-delà"),
    "V_L,Rd nach der m-k-Methode (28) – was er braucht, steht in der Kachel «Längsschub»":
        (
            "V_L,Rd selon [Verfahren:le] m-k (28) – ce qu’il lui faut figure dans la vignette "
            "« [Längsschub:Sg] »"),
    "je Material nach Wahl, oben in diesem Fenster":
        "par [Material:sg] selon le choix, en haut de cette fenêtre",
    "linear am Bruttoquerschnitt: N/A, je Achse M/W an der weitesten Faser":
        "linéaire sur [Querschnitt:le] brute : N/A, par [Achse:sg] M/W à la fibre extrême",
    "Zug (6), Druck (10), Biegung (14), Biegung mit Zug (21) oder mit Druck (22)":
        (
            "Traction (6), compression (10), [Biegung:sg] (14), [Biegung:sg] avec traction (21) ou"
            " avec compression (22)"),
    "τ = V·S/(I·b) nach Jourawski; Torsion nur am Rechteck – (23), (24), (25)":
        (
            "τ = V·S/(I·b) selon Jourawski ; [Torsion:sg] seulement pour un rectangle – (23), "
            "(24), (25)"),
    "Brettschichtholz unter 600 mm Höhe: f_m,d um y mal k_h (5)":
        "[Holz:Sg] lamellé-collé de moins de 600 mm de hauteur : f_m,d autour de y fois k_h (5)",
    "η_w der Feuchteklasse, mal η_t = 1.4 in einem stossartigen Fall (2.2.6)":
        "η_w de [Feuchteklasse:le], fois η_t = 1.4 dans un cas de choc (2.2.6)",
    (
        "Stahl und Beton tragen zusammen, ohne Schlupf (5.1.2.1); ob Dübel dafür reichen, prüft "
        "das Werkzeug dann nicht"):
        (
            "L’acier et [Beton:le] travaillent ensemble, sans [Gleiten:sg] (5.1.2.1) ; si "
            "[Dübel:les] y suffisent, l’outil ne le vérifie alors pas"),
    "voll": "complète",
    (
        "je Kopfbolzendübel der kleinere aus Betonstauchung (30) und Versagen des Dübels (31), mit"
        " γ_v = 1.25"):
        (
            "par goujon à tête, la plus petite valeur entre l’écrasement [Beton:du] (30) et "
            "[Bruch:le] du goujon (31), avec γ_v = 1.25"),
    "je Lastfall: die Dübel zwischen seinem Schnitt und dem nächsten Momentennullpunkt":
        (
            "par [Lastfall:sg] : [Dübel:les] entre sa [Schnitt:sg] et le point de [Moment:sg] nul "
            "le plus proche"),
    "N · P_Rd gegen die Kraft im Beton bei voller Verdübelung: η = N / N_f":
        "N · P_Rd face à la force dans [Beton:le] pour [Verdübelung:un] complète : η = N / N_f",
    (
        "positives Moment und ein doppelsymmetrisches Profil: (29) mit L_e, dem Abstand der "
        "Momentennullpunkte; sonst 1 – negativ ist ein Moment, das die Seite des Betons zieht"):
        (
            "[Moment:sg] positif et [Profil:un] doublement symétrique : (29) avec L_e, la distance"
            " entre les points de [Moment:sg] nul ; sinon 1 – un [Moment:sg] est négatif s’il tend"
            " le côté [Beton:du]"),
    "teilweise": "partielle",
    (
        "unter der vollen Verdübelung trägt der Beton nur N · P_Rd: Beton und Stahl je mit ihrer "
        "Nulllinie (6.1.1.6)"):
        (
            "en deçà de [Verdübelung:le] complète, [Beton:le] ne reprend que N · P_Rd : [Beton:le]"
            " et l’acier, chacun avec son [Nulllinie:sg] (6.1.1.6)"),
    "wie feucht das Holz im Bauwerk im Mittel ist – SIA 265, Tabelle 3":
        "l’humidité moyenne [Holz:du] dans [Bauwerk:le] – SIA 265, tableau 3",
    "mindert jeden Bemessungswert des Holzes: 1.0, 0.8, 0.6 – Tabelle 4":
        "réduit chaque [Bemessungswert:sg] [Holz:du] : 1.0, 0.8, 0.6 – tableau 4",
    "Analysen": "Analyses",
    "die Spannung-Dehnung-Analysen rechnen ohne η_w":
        "les analyses [Spannung:sg]-[Dehnung:sg] calculent sans η_w",
    "reine Biegung (N = 0) je Richtung: Zug unten, oben, links, rechts":
        "[Biegung:sg] pure (N = 0) par direction : traction en bas, en haut, à gauche, à droite",
    (
        "senkrecht zur Nulllinie, ab dem gedrücktesten Betonpunkt; d bis zum Schwerpunkt der "
        "gezogenen Stäbe"):
        (
            "perpendiculaire [Nulllinie:au], depuis le point [Beton:du] le plus comprimé ; d "
            "jusqu’[Schwerpunkt:au] des [Stab:pl] tendues"),
    "nur Zug unten und oben": "traction en bas et en haut seulement",
    "M_Rd bei N = 0 je Richtung gegen das Rissmoment des Bruttoquerschnitts":
        "M_Rd pour N = 0 par direction face [Rissmoment:au] de [Querschnitt:le] brute",
    "M_Rd nach Werkstoffwahl, M_Riss mit f_ct,eff = k_t·f_ctm":
        "M_Rd selon le choix [Werkstoff:des], M_Riss avec f_ct,eff = k_t·f_ctm",
    "je Fall zur gewählten Zugseite": "par cas, vers le côté tendu choisi",
    "vom gedrückten Rand bis zum entferntesten Stab in Zugrichtung":
        (
            "[Rand:du] comprimé jusqu’à la [Stab:sg] la plus éloignée dans la direction de la "
            "traction"),
    "nur massige Bauteile: Beton bis 250 mm vom Rand, k_t für 500 mm (SIA 262:2025, 4.4.2.3.7)":
        (
            "seulement [Bauteil:les] massifs : [Beton:le] jusqu’à 250 mm [Rand:du], k_t pour 500 "
            "mm (SIA 262:2025, 4.4.2.3.7)"),
    (
        "je Richtung M_Riss wie beim spröden Versagen, gegen das Moment, bei dem der erste "
        "gezogene Stab σ_s,adm erreicht – gerissen, präzise, eigenes φ"):
        (
            "par direction M_Riss comme pour [Bruch:le] fragile, face [Moment:au] pour lequel la "
            "première [Stab:sg] tendue atteint σ_s,adm – fissuré, précis, φ propre"),
    "je Stab nach Tab. 17 mit seinem ⌀; verschmiert: fiktiver ⌀ bei 150 mm Teilung":
        (
            "par [Stab:sg] selon le tableau 17 avec son ⌀ ; répartie : ⌀ fictif pour [Teilung:un] "
            "de 150 mm"),
    "Ebene am gerissenen Querschnitt; schief dreht die Nulllinie, bis N, M_y und M_z stimmen":
        (
            "Plan sur [Querschnitt:le] fissurée ; en oblique, [Nulllinie:le] tourne jusqu’à ce que"
            " N, M_y et M_z concordent"),
    "je gezogenem Stab aus der Rissbreite, mit seinem ⌀; massgebend der kleinste Erfüllungsgrad":
        (
            "par [Stab:sg] tendue à partir de [Rissbreite:le], avec son ⌀ ; déterminant : le plus "
            "petit [Erfüllungsgrad:sg]"),
    "Ebene am gerissenen Querschnitt, wie quasi-ständig":
        "Plan sur [Querschnitt:le] fissurée, comme pour quasi permanent",
    "eine Linie über dem Querschnitt, Länge = Hebelarm":
        "une ligne sur [Querschnitt:le], longueur = [Hebelarm:sg]",
    "ganzgradig zwischen α_min und α_max; bei Normalzug α_min mindestens 40°":
        "en degrés entiers entre α_min et α_max ; en traction axiale, α_min au moins 40°",
    "Längszug": "Traction longitudinale",
    "ΔN = |V|·cot α je Wand, in der Wandmitte; geht in M-N ein":
        "ΔN = |V|·cot α par [Wand:sg], au milieu de [Wand:le] ; entre dans M-N",
    (
        "Im Verbund rechnet der Querschnitt plastisch: der Beton mit 0.85 · f_cd über die ganze "
        "Druckzone und ohne Zug, Baustahl und Betonstahl mit ihrer Fliessgrenze (SIA 264, "
        "5.1.2.1). Eine Rechenart des Betons gibt es darum hier nicht."):
        (
            "En construction mixte, [Querschnitt:le] se calcule plastiquement : [Beton:le] avec "
            "0.85 · f_cd sur toute [Druckzone:le] et sans traction, [Baustahl:le] et "
            "[Betonstahl:le] avec leur [Fliessgrenze:sg] (SIA 264, 5.1.2.1). Il n’y a donc pas ici"
            " de mode de [Berechnung:sg] pour [Beton:le]."),
    (
        "Die Blechverbunddecke rechnet plastisch wie der Verbundträger: der Beton mit 0.85 · f_cd "
        "über die ganze Druckzone und ohne Zug, Betonstahl und Blech mit ihrer Fliessgrenze – das "
        "Blech nur gezogen und bei negativem Moment gar nicht (SIA 264, 5.4.3.2). Eine Rechenart "
        "des Betons gibt es darum hier nicht."):
        (
            "[Blechverbunddecke:Le] se calcule plastiquement comme [Träger:le] mixte : [Beton:le] "
            "avec 0.85 · f_cd sur toute [Druckzone:le] et sans traction, [Betonstahl:le] et "
            "[Blech:le] avec leur [Fliessgrenze:sg] – [Blech:le] seulement tendue, et pas du tout "
            "sous [Moment:un] négatif (SIA 264, 5.4.3.2). Il n’y a donc pas ici de mode de "
            "[Berechnung:sg] pour [Beton:le]."),
    "Kopfbolzendübel zwischen diesem Schnitt und dem nächsten Momentennullpunkt – N in (29)":
        (
            "Goujons à tête entre cette [Schnitt:sg] et le point de [Moment:sg] nul le plus proche"
            " – N dans (29)"),
    (
        "Abstand der Momentennullpunkte – im positiven Moment bestimmt er den kleinsten "
        "Verdübelungsgrad (29)"):
        (
            "Distance entre les points de [Moment:sg] nul – sous [Moment:un] positif, elle "
            "détermine le degré de [Verdübelung:sg] minimal (29)"),
    "y nach rechts, z nach oben, mm": "y vers la droite, z vers le haut, mm",
    "Querkraft und Torsion: Fachwerk je Wand":
        "[Querkraft:Sg] et [Torsion:sg] : [Fachwerk:sg] par [Wand:sg]",
    "Kleinste Neigung der Druckdiagonalen, ganze °; bei Normalzug mindestens 40°":
        "Inclinaison minimale [Druckdiagonale:des], ° entiers ; en traction axiale au moins 40°",
    "Längszugkraft aus Querkraft und Torsion berücksichtigen":
        "Tenir compte de [Zugkraft:le] longitudinale due [Querkraft:au] et [Torsion:au]",
    "Ohne Lastfall kein Nachweis.": "Sans [Lastfall:sg], pas [Nachweis:de].",
    "Zug unten und oben": "Traction en bas et en haut",
    "Zug unten, oben, links, rechts": "Traction en bas, en haut, à gauche, à droite",
    "M_y > 0 Zug unten": "M_y > 0 traction en bas",
    "N > 0 Zug": "N > 0 traction",
    "M_z > 0 Zug links": "M_z > 0 traction à gauche",
    "V_y nach rechts": "V_y vers la droite",
    "T im Gegenuhrzeigersinn": "T dans le sens antihoraire",
    "V_z nach oben": "V_z vers le haut",
    "Vorzeichen: {teile}": "Convention de signes : {teile}",
    "Zug: M_y > 0": "Traction : M_y > 0",
    "Zug: M_z > 0": "Traction : M_z > 0",
    "N > 0: Zug. Bezugspunkt: Schwerpunkt S":
        "N > 0 : traction. Point de référence : [Schwerpunkt:sg] S",
    "Feuchteklasse nach SIA 265": "[Feuchteklasse:Sg] selon SIA 265",
    "Feuchte­klasse": "[Feuchteklasse:Sg]",
    "Feuchteklasse": "[Feuchteklasse:Sg]",
    "Wie feucht das Holz im Bauwerk im Mittel ist": "Humidité moyenne [Holz:du] dans [Bauwerk:le]",
    "Durchmesser des Schafts": "Diamètre de la tige",
    "Länge des Dübels, aufgeschweisst, mit dem Kopf": "Longueur du goujon, soudé, tête comprise",
    "Zugfestigkeit des Dübelstahls – Vorgabe nach SIA 263, Tabelle 3":
        "[Zugfestigkeit:Sg] de l’acier des goujons – valeur par défaut selon SIA 263, tableau 3",
    (
        "Wie viele Dübel bis zum Momentennullpunkt sitzen und wie weit die Momentennullpunkte "
        "auseinander liegen, steht je Lastfall in der Tragsicherheit."):
        (
            "Le nombre de [Dübel:pl] jusqu’au point de [Moment:sg] nul et la distance entre les "
            "points de [Moment:sg] nul figurent par [Lastfall:sg] sous [Tragsicherheit:le]."),
    "Verdübelung nach SIA 264": "[Verdübelung:Sg] selon SIA 264",
    "Ver­dübelung": "[Verdübelung:Sg]",
    "Stahl und Beton voll verdübelt angenommen oder mit Kopfbolzendübeln gerechnet":
        (
            "Acier et [Beton:sg] supposés en [Verdübelung:sg] complète, ou calculés avec des "
            "goujons à tête"),
    "Kopfbolzen ⌀{d} × {h} mm": "Goujon à tête ⌀{d} × {h} mm",
    "Zugseite: die Seite, die ein positives Moment zieht":
        "Côté tendu : le côté que tend [Moment:un] positif",
    "N in kN · M in kNm": "N en kN · M en kNm",
    "Unter Biegung mit den Rechenwerten der Tragsicherheit, unter Zug mit f_yd.":
        (
            "En [Biegung:sg] avec [Bemessungswert:les] de [Tragsicherheit:le], en traction avec "
            "f_yd."),
    "Zugseite: die Seite, zu der sich der Stab biegt":
        "Côté tendu : le côté vers lequel [Stab:le] fléchit",
    "Kein Knicknachweis.": "Pas [Nachweis:de] [Knicken:au].",
    "Dehnungsebene über Fasern; schief: die Nulllinie dreht, bis M_Rd in Richtung M_Ed zeigt":
        (
            "Plan [Dehnung:des] sur fibres ; oblique : [Nulllinie:le] tourne jusqu’à ce que M_Rd "
            "soit dirigé selon M_Ed"),
    "{titel}, unter häufiger Einwirkung": "{titel}, sous [Einwirkung:sg] fréquente",
    "{titel}, unter quasi-ständiger Einwirkung": "{titel}, sous [Einwirkung:sg] quasi permanente",
    "elastisch auf die Schubwände verteilt (Federn b_w·l), Zellen nach Bredt; je Wand Fachwerk":
        (
            "réparti élastiquement sur [Schubwand:les] (ressorts b_w·l), cellules selon Bredt ; "
            "[Fachwerk:un] par [Wand:sg]"),
    "je Blech jedes Profils aus c/t, im Lastfall; frei gezeichnet und gedrückt höchstens 3":
        (
            "par [Blech:sg] de chaque [Profil:sg] à partir de c/t, dans [Lastfall:le] ; dessinée "
            "librement et comprimée, au plus 3"),
    (
        "Klasse 1 und 2 plastisch, die Nulllinie dreht, bis M_Rd in Richtung M_Ed zeigt; 3 "
        "elastisch (54); 4 am wirksamen Querschnitt (60)"):
        (
            "[Sorte:Pl] 1 et 2 plastiques, [Nulllinie:le] tourne jusqu’à ce que M_Rd soit dirigé "
            "selon M_Ed ; 3 élastique (54) ; 4 sur [Querschnitt:le] efficace (60)"),
    (
        "je Richtung gegen V_Rd der Profile; über der Hälfte von V_Rd tragen die Bleche, in denen "
        "sie steht, für M-N nur noch 1 − (V/V_Rd)²"):
        (
            "par direction face à V_Rd [Profil:des] ; au-delà de la moitié de V_Rd, [Blech:les] "
            "qui le reprennent ne portent plus que 1 − (V/V_Rd)² pour M-N"),
    "nicht nachgewiesen – SIA 263 nennt keinen Torsionswiderstand des Querschnitts":
        "non vérifié – la SIA 263 ne donne [Widerstand:aucun] [Torsion:au] [Querschnitt:du]",
    "je Baustahl nach Wahl, oben in diesem Fenster":
        "par [Baustahl:sg] selon le choix, en haut de cette fenêtre",
    (
        "je Blech jedes Profils aus c/t an der plastischen Nulllinie des Lastfalls; über Klasse 2 "
        "rechnet der Verbund noch nicht"):
        (
            "par [Blech:sg] de chaque [Profil:sg] à partir de c/t, à [Nulllinie:le] plastique "
            "[Lastfall:du] ; au-delà de [Sorte:le] 2, le mixte ne se calcule pas encore"),
    "Kammerbeton": "[Beton:Sg] de remplissage",
    (
        "deckt Beton im I-Profil den Flansch innen oder den Steg beidseits, gelten die Grenzen der"
        " Tabelle 3 und von 5.2.1.3"):
        (
            "si [Beton:du] dans [Profil:le] en I recouvre [Flansch:le] à l’intérieur ou [Steg:le] "
            "des deux côtés, les limites du tableau 3 et de 5.2.1.3 s’appliquent"),
    (
        "plastisch: der Beton mit 0.85 · f_cd und nur auf Druck; die Nulllinie dreht, bis M_Rd in "
        "Richtung M_Ed zeigt"):
        (
            "plastique : [Beton:le] avec 0.85 · f_cd et seulement en compression ; [Nulllinie:le] "
            "tourne jusqu’à ce que M_Rd soit dirigé selon M_Ed"),
    (
        "mit Kopfbolzendübeln je Lastfall: η = N · P_Rd / |N_c,f| gegen η_min (29); reichen sie "
        "nicht für die volle Verdübelung, rechnet M-N mit Teilverdübelung (6.1.1.6)"):
        (
            "avec goujons à tête par [Lastfall:sg] : η = N · P_Rd / |N_c,f| face à η_min (29) ; "
            "s’ils ne suffisent pas pour [Verdübelung:un] complète, M-N se calcule en "
            "[Verdübelung:sg] partielle (6.1.1.6)"),
    "Baustahl S420 und S460: M_pl,Rd mal β, wenn x_p/h über 0.15 liegt (Figur 1)":
        "[Baustahl:Sg] S420 et S460 : M_pl,Rd fois β si x_p/h dépasse 0.15 (figure 1)",
    "zieht ihn ein Moment, rechnet es plastisch nur mit Klasse B oder C (5.1.2.3)":
        (
            "s’il est tendu par [Moment:un], [Berechnung:sg] plastique seulement en [Sorte:sg] B "
            "ou C (5.1.2.3)"),
    (
        "der Stahl allein, je Richtung gegen V_Rd der Profile; über der Hälfte von V_Rd tragen die"
        " Bleche, in denen sie steht, für M-N nur noch 1 − (V/V_Rd)²"):
        (
            "l’acier seul, par direction face à V_Rd [Profil:des] ; au-delà de la moitié de V_Rd, "
            "[Blech:les] qui le reprennent ne portent plus que 1 − (V/V_Rd)² pour M-N"),
    "nicht nachgewiesen": "non vérifié",
    "der ganze Querschnitt reisst: Σ A_c·k_t·f_ctm, t = kleinste Abmessung; gegen alle Stäbe":
        (
            "toute [Querschnitt:le] est fissurée : Σ A_c·k_t·f_ctm, t = plus petite dimension ; "
            "face à toutes les [Stab:pl]"),
    (
        "der ganze Querschnitt reisst: Σ A_c·k_t·f_ctm, t = kleinste Abmessung; gegen alle Stäbe "
        "mit f_yd, ohne Begrenzung auf 500 mm"):
        (
            "toute [Querschnitt:le] est fissurée : Σ A_c·k_t·f_ctm, t = plus petite dimension ; "
            "face à toutes les [Stab:pl] avec f_yd, sans limitation à 500 mm"),
}
