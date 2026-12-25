# Die Sätze aus opencivil/pfahl/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abminderung bis": "Reduction down to",
    "Abrostung aussen": "External [Abrostung:sg]",
    "Adhäsion": "Adhesion",
    "Allgemeines Abscheren: φ'_k und c'_k": "General [Schub:sg]: φ'_k and c'_k",
    "Angaben zum Pfahl": "[Pfahl:Sg] data",
    "Aussendurchmesser des Rohrs": "Outer diameter of the [Rohr:sg]",
    "Bemessungswert": "[Bemessungswert:Sg]",
    "Berechnung": "[Berechnung:Sg]",
    "Bettungskraft am Pfahl": "[Boden:Sg] reaction on the [Pfahl:sg]",
    "Bettungskraft dort, aus den Verläufen mit E_s,d":
        "[Boden:Sg] reaction there, from the profiles with E_s,d",
    "Biegewiderstand dort": "[Biegewiderstand:Sg] there",
    "Biegung im Pfahl": "[Biegung:Sg] in the [Pfahl:sg]",
    "Bohrpfahl": "[Bohrpfahl:Sg]",
    "Bohrpfahl aus Stahlbeton, längs bewehrt":
        "[Bohrpfahl:Sg] of [Stahlbeton:sg], longitudinally reinforced",
    (
        "Bohrpfahl: Fachwerk mit z = {HEBELARM:.1f}·d, die Wendel zu {round_wendel} % von Bügeln "
        "(SIA 262:2025, 4.3.3.4.4), α {ALPHA_MIN}° bis {ALPHA_MAX}°, unter Zug ab {ALPHA_ZUG}°; "
        "Mikropfahl: A_v·f_yd/√3 mit A_v = 2·A/π (SIA 263:2013, 5.1.4.1) – beides mal η_i"):
        (
            "[Bohrpfahl:Sg]: [Fachwerk:sg] with z = {HEBELARM:.1f}·d, the spiral counted as "
            "{round_wendel} % of [Bügel:pl] (SIA 262:2025, 4.3.3.4.4), α {ALPHA_MIN}° to "
            "{ALPHA_MAX}°, under tension from {ALPHA_ZUG}°; [Mikropfahl:sg]: A_v·f_yd/√3 with A_v "
            "= 2·A/π (SIA 263:2013, 5.1.4.1) – both multiplied by η_i"),
    "Bruch": "[Bruch:Sg]",
    (
        "Cassans Federn gelten für Bohrpfähle; der Mikropfahl rechnet mit denselben – nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "Cassan’s springs apply to [Bohrpfahl:pl]; the [Mikropfahl:sg] uses the same ones – by"
            " default, not looked up."),
    (
        "Das Buch sieht danach keine weitere Sicherheit am Spitzendruck vor; hier gelten η_a und "
        "γ_M,a der Norm trotzdem. X wird mit φ'_k abgelesen, nicht mit 2/3 davon – beides nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "According to the book, no further safety margin applies to the [Spitzendruck:sg]; "
            "here η_a and γ_M,a of the [Norm:sg] apply nonetheless. X is read with φ'_k, not with "
            "2/3 of it – both by default, not looked up."),
    (
        "Das Tragglied rechnet als Stahl nach SIA 262, mit dessen γ_s – nach Vorgabe, nicht "
        "nachgeschlagen; SIA 263 für Baustahl ist nicht eingearbeitet."):
        (
            "The steel element is calculated as steel according to SIA 262, with its γ_s – by "
            "default, not looked up; SIA 263 for [Baustahl:sg] is not implemented."),
    (
        "Der Beton ungerissen und ohne die Bewehrung, mit E_cm – nach Vorgabe, nicht "
        "nachgeschlagen. Gerissen ist der Pfahl weicher: die Verschiebungen werden grösser, die "
        "Momente etwas kleiner."):
        (
            "The [Beton:sg] uncracked and without the [Bewehrung:sg], with E_cm – by default, not "
            "looked up. Once cracked, the [Pfahl:sg] is softer: the [Verschiebung:pl] become "
            "larger, the [Moment:pl] somewhat smaller."),
    (
        "Der Boden gibt hier nach: die elastische Rechnung unterschätzt Verschiebung und Moment. "
        "Bettung und Widerstand müssen über die Tiefe zusammenpassen (SIA 267:2013, 9.5.4.5) – "
        "etwa mit einer grösseren Abminderung t_red nahe dem Terrain."):
        (
            "The [Boden:sg] yields here: the elastic [Berechnung:sg] underestimates [Verschiebung:sg] "
            "and [Moment:sg]. [Bettung:Sg] and [Widerstand:sg] must be consistent over the depth "
            "(SIA 267:2013, 9.5.4.5) – for instance with a larger reduction t_red near the [Boden:sg] "
            "surface."),
    "Der Fuss trägt nicht, nur der Mantel": "The toe does not carry, only the shaft",
    "Der Kopf dreht sich frei; ein Moment am Kopf ist eine Einwirkung":
        "The head rotates freely; a [Moment:sg] at the head is [Einwirkung:a]",
    (
        "Der Kopf dreht sich nicht, etwa in einer steifen Pfahlkopfplatte; das Moment dort ist die"
        " Reaktion"):
        (
            "The head does not rotate, for instance in a stiff [Pfahl:sg] cap; the [Moment:sg] "
            "there is the reaction"),
    (
        "Der Mörtel im Rohr zählt nicht – nach Vorgabe, nicht nachgeschlagen. SIA 267:2013, "
        "9.5.2.4.8, liesse ihn zu; nach SIA 262 gerechnet, endete mit ihm aber das Ganze bei "
        "−ε_c1d, und das Rohr flösse nicht mehr."):
        (
            "The [Mörtel:sg] in the [Rohr:sg] does not count – by default, not looked up. SIA "
            "267:2013, 9.5.2.4.8, would allow it; calculated according to SIA 262, however, the "
            "whole would then end at −ε_c1d, and the [Rohr:sg] would no longer yield."),
    "Dicke der #": "Thickness of #",
    (
        "Die Mechanismen, wie für kurze und lange Pfähle üblich, sind nach Vorgabe gewählt, nicht "
        "nachgeschlagen: die Norm verlangt nur, R_tr,k aus dem Erdwiderstand und dem inneren "
        "Widerstand zu bestimmen. Der Biegewiderstand zählt dabei charakteristisch, mal η_i."):
        (
            "The mechanisms, as usual for short and long [Pfahl:pl], are chosen by default, not "
            "looked up: the [Norm:sg] only requires R_tr,k to be determined from the "
            "[Erdwiderstand:sg] and the internal [Widerstand:sg]. The [Biegewiderstand:sg] counts "
            "as [charakteristischer Wert:a], multiplied by η_i."),
    (
        "Die Normalkraft allein ist mehr, als der Querschnitt trägt: der Pfahl hat keinen "
        "Biegewiderstand mehr."):
        (
            "The [Normalkraft:sg] alone exceeds what the [Querschnitt:sg] carries: the [Pfahl:sg] "
            "has no [Biegewiderstand:sg] left."),
    (
        "Die Querkraft erreicht mehr als die Hälfte ihres Widerstands: dort ist der "
        "Biegewiderstand des Stahls abzumindern (SIA 263:2013, 5.1.5.1) – hier nicht "
        "berücksichtigt."):
        (
            "The [Querkraft:sg] reaches more than half of its [Widerstand:sg]: there the "
            "[Biegewiderstand:sg] of the steel must be reduced (SIA 263:2013, 5.1.5.1) – not taken"
            " into account here."),
    (
        "Die Schicht unter dem Fuss ist mächtig genug, dass der Fuss sie nicht durchstanzt – die "
        "Voraussetzung des Spitzendrucks ({buch.KAP_MANTEL})."):
        (
            "The layer below the toe is thick enough that the toe does not punch through it – the "
            "prerequisite for the [Spitzendruck:sg] ({buch.KAP_MANTEL})."),
    (
        "Die Wendel steigt mehr als {S_W_REGEL:.2f} m je Gang; in der Regel nicht weiter, am Kopf "
        "enger ({REFERENZ_S_W})."):
        (
            "The spiral rises more than {S_W_REGEL:.2f} m per turn; as a rule not more, closer at "
            "the head ({REFERENZ_S_W})."),
    "Drehfeder, Kopf nicht verschoben": "Rotational spring, head not displaced",
    "Druckkraft am Kopf": "[Druckkraft:Sg] at the head",
    "Durchmesser der Längsstäbe": "Diameter of the longitudinal bars",
    "Durchmesser der Stäbe": "Diameter of the bars",
    "Durchmesser der Wendel": "Diameter of the spiral",
    "Durchmesser des Pfahls": "Diameter of the [Pfahl:sg]",
    "Durchmesser des Stabs": "Diameter of the bar",
    "Durchmesser des Verpresskörpers": "Diameter of the grout body",
    "Ein Stahlrohr; der Mörtel darin zählt nicht":
        "A steel [Rohr:sg]; the [Mörtel:sg] inside does not count",
    "Ein voller Stab aus Stahl": "A solid steel bar",
    "Erddruckbeiwert": "[Erddruck:Sg] coefficient",
    "Erdwiderstand": "[Erdwiderstand:Sg]",
    "Erdwiderstand dort, Bemessungswert": "[Erdwiderstand:Sg] there, [Bemessungswert:sg]",
    "Erfüllungsgrad Bettungskraft": "[Erfüllungsgrad:Sg], [Boden:sg] reaction",
    "Erfüllungsgrad Biegung im Pfahl": "[Erfüllungsgrad:Sg], [Biegung:sg] in the [Pfahl:sg]",
    "Erfüllungsgrad Querkraft im Pfahl": "[Erfüllungsgrad:Sg], [Querkraft:sg] in the [Pfahl:sg]",
    "Erfüllungsgrad {self.WORT}": "[Erfüllungsgrad:Sg] {self.WORT}",
    "Erfüllungsgrad äusserer Widerstand quer":
        "[Erfüllungsgrad:Sg], lateral external [Widerstand:sg]",
    (
        "Es trägt nur das Tragglied, nach der Abrostung; der Mörtel zählt nicht – nach Vorgabe, "
        "nicht nachgeschlagen, wie beim inneren Widerstand."):
        (
            "Only the steel element carries, after [Abrostung:sg]; the [Mörtel:sg] does not count "
            "– by default, not looked up, as for the internal [Widerstand:sg]."),
    "Folge": "Sequence",
    "Fuss": "Toe",
    "Ganghöhe der Wendel": "Pitch of the spiral",
    "Gelenk im Pfahl": "[Gelenk:Sg] in the [Pfahl:sg]",
    "Gelenke am Kopf und im Pfahl": "[Gelenk:Pl] at the head and in the [Pfahl:sg]",
    "H/y am Kopf, der sich frei dreht, mit E_s,k": "H/y at the head, free to rotate, with E_s,k",
    "H/y am Kopf, der sich nicht dreht – Steifigkeitsmatrix des Kopfs, mit E_s,k":
        "H/y at the head, not rotating – [Steifigkeit:sg] matrix of the head, with E_s,k",
    (
        "Hinten drückt der Boden aktiv nach, wo e_a positiv ist, sonst klafft ein Spalt; beide "
        "Drücke wirken auf {knapp_buch_breite_schmal} · D – nach Vorgabe, nicht nachgeschlagen. "
        "Das Buch nennt diese Breite für den passiven Druck vor einem schmalen Träger. So hebt "
        "sich undrainiert σ_v vorne und hinten auf, und p_E,k wächst nicht ohne Grenze mit der "
        "Tiefe."):
        (
            "At the back, the [Boden:sg] follows with active pressure where e_a is positive, otherwise a"
            " gap opens; both pressures act on {knapp_buch_breite_schmal} · D – by default, not "
            "looked up. The book gives this width for the passive pressure in front of a narrow "
            "[Träger:sg]. Thus, undrained, σ_v cancels out between front and back, and p_E,k does "
            "not grow without limit with depth."),
    "Innerer Pfahlwiderstand": "Internal [Widerstand:sg] of the [Pfahl:sg]",
    "Innerer Widerstand": "Internal [Widerstand:sg]",
    "Innerer Widerstand auf {was}": "Internal [Widerstand:sg] in {was}",
    "Innerer Widerstand auf {was}, Bemessungswert":
        "Internal [Widerstand:sg] in {was}, [Bemessungswert:sg]",
    "Innerer, Bemessungswert": "Internal, [Bemessungswert:sg]",
    (
        "Knicken ist nicht nachgewiesen. Ein schlanker Pfahl, der seitlich nicht oder nur schwach "
        "gebettet ist – in sehr weichem Boden, frei über dem Terrain –, kann knicken (SIA "
        "267:2013, 9.5.1.1)."):
        (
            "[Knicken:Sg] is not verified. A slender [Pfahl:sg] that is not, or only weakly, "
            "embedded laterally – in very soft [Boden:sg], free above the [Boden:sg] surface –, can buckle "
            "(SIA 267:2013, 9.5.1.1)."),
    "Kopf": "Head",
    "Kopplung am Kopf": "Coupling at the head",
    "Länge des Pfahls": "Length of the [Pfahl:sg]",
    (
        "Längs und quer getrennt: die Normalkraft verstärkt die Biegung nicht. Wächst die Wirkung "
        "nicht im Mass der Last, etwa durch Effekte zweiter Ordnung, verlangt die Norm eine eigene"
        " Untersuchung (SIA 267:2013, 9.5.3.4.3) – hier nach Vorgabe, nicht nachgeschlagen, ohne "
        "sie."):
        (
            "Axial and lateral separately: the [Normalkraft:sg] does not amplify the [Biegung:sg]."
            " If the effect does not grow in proportion to the [Last:sg], for instance through "
            "second-order effects, the [Norm:sg] requires a separate investigation (SIA 267:2013, "
            "9.5.3.4.3) – here by default, not looked up, without it."),
    "Längsfeder auf Druck": "Axial spring in compression",
    "Längsfeder auf Zug": "Axial spring in tension",
    "Längsfeder auf {was}": "Axial spring in {was}",
    "M im Pfahl": "M in the [Pfahl:sg]",
    "M/y am eingespannten Kopf – Steifigkeitsmatrix; negativ: das Moment hält gegen die Drehung":
        (
            "M/y at the fixed head – [Steifigkeit:sg] matrix; negative: the [Moment:sg] resists "
            "the [Verdrehung:sg]"),
    "M/θ am Kopf, der sich nicht verschiebt – Steifigkeitsmatrix, mit E_s,k":
        "M/θ at the head, not displaced – [Steifigkeit:sg] matrix, with E_s,k",
    "Mantel": "Shaft",
    "Mantelreibung": "[Mantelreibung:Sg]",
    "Mikropfahl": "[Mikropfahl:Sg]",
    "Mikropfahl: ein Tragglied aus Stahl im Verpresskörper":
        "[Mikropfahl:Sg]: a steel element in the grout body",
    "Moment am Kopf": "[Moment:Sg] at the head",
    "Moment dort, als Betrag": "[Moment:Sg] there, absolute value",
    "N/w am Kopf, mit E_s,k; der Fuss trägt mit, wo er trägt":
        "N/w at the head, with E_s,k; the toe contributes where it carries",
    (
        "Nach Vorgabe, nicht nachgeschlagen: A_v = 2 · A / π für Rohr und Vollstab – die Norm "
        "verlangt die Fläche, die in Richtung der Querkraft trägt; in dünnen Ringen mit gleich "
        "grossem Schubfluss trägt der Kreis mindestens so viel. Dazu f_yd nach SIA 262 statt f_y /"
        " γ_M1 nach SIA 263, wie längs."):
        (
            "By default, not looked up: A_v = 2 · A / π for [Rohr:sg] and solid bar – the "
            "[Norm:sg] requires the area that carries in the direction of the [Querkraft:sg]; in "
            "thin rings with equal [Schubfluss:sg], the circle carries at least as much. In "
            "addition f_yd according to SIA 262 instead of f_y / γ_M1 according to SIA 263, as in "
            "the axial direction."),
    (
        "Nach Vorgabe, nicht nachgeschlagen: gezogen ist die halbe Bewehrung, die Stäbe "
        "gleichmässig auf dem Kreis; b_w ist die Sehne auf der Höhe des Druckgurts; die Wendel ist"
        " aus dem Stahl der Längsbewehrung; α_min = 30° auch unter Druck. Die Querkraft zählt in "
        "jeder Tiefe, auch dort, wo SIA 262:2025, 4.3.3.4.1, nahe dem Kopf die im Abstand z · cot "
        "α gelten liesse."):
        (
            "By default, not looked up: half of the [Bewehrung:sg] is in tension, the bars evenly "
            "distributed on the circle; b_w is the chord at the level of the compression chord; "
            "the spiral is made of the steel of the [Längsbewehrung:sg]; α_min = 30° also under "
            "compression. The [Querkraft:sg] counts at every depth, including where SIA 262:2025, "
            "4.3.3.4.1, would allow the one at distance z · cot α to be used near the head."),
    "Neigung der Druckdiagonalen": "Inclination of the [Druckdiagonale:pl]",
    (
        "Neigung der Druckdiagonalen{wo}: ganzgradig zwischen {von}° und {bis}° die mit dem "
        "grössten Widerstand"):
        (
            "Inclination of the [Druckdiagonale:pl]{wo}: in whole degrees between {von}° and "
            "{bis}°, the one with the greatest [Widerstand:sg]"),
    "Normalkraft am Pfahlkopf, Druck positiv, Zug negativ":
        "[Normalkraft:Sg] at the [Pfahl:sg] head, compression positive, tension negative",
    "Quer": "Lateral",
    "Querfeder, Kopf eingespannt": "Lateral spring, head fixed",
    "Querfeder, Kopf frei drehbar": "Lateral spring, head free to rotate",
    "Querkraft am Kopf": "[Querkraft:Sg] at the head",
    "Querkraft am Pfahlkopf": "[Querkraft:Sg] at the [Pfahl:sg] head",
    "Querkraft dort, als Betrag": "[Querkraft:Sg] there, absolute value",
    "Querkraft im Pfahl": "[Querkraft:Sg] in the [Pfahl:sg]",
    "Querkraftwiderstand des Pfahls": "[Querkraftwiderstand:Sg] of the [Pfahl:sg]",
    "Querkraftwiderstand{wo}": "[Querkraftwiderstand:Sg]{wo}",
    "R_a,k aus den Schichten gerechnet": "R_a,k calculated from the layers",
    "R_a,k aus den Schichten, die Werte durch vergleichbare Erfahrung belegt":
        "R_a,k from the layers, the values supported by comparable experience",
    "R_a,k eingegeben: der kleinste Wert der dynamischen Versuche":
        "R_a,k entered: the smallest value of the dynamic tests",
    "R_a,k eingegeben: der kleinste Wert der statischen Versuche":
        "R_a,k entered: the smallest value of the static tests",
    (
        "R_a,k kommt aus einem Versuch: der Fuss zählt mit seiner Feder mit – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "R_a,k comes from a test: the toe is included with its spring – by default, not looked"
            " up."),
    "Rohr": "[Rohr:Sg]",
    (
        "Schicht {i}: K = {K:.2f} liegt über K_0 ≈ 1 − sin φ'_k = {K_0:.2f} "
        "({buch.KAP_RUHEDRUCK}). An einem Bohrpfahl erreicht K nach dem Buch höchstens etwa K_0, "
        "und K_0 wächst mit der Vorbelastung ({buch.KAP_MANTEL})."):
        (
            "Layer {i}: K = {K:.2f} is above K_0 ≈ 1 − sin φ'_k = {K_0:.2f} "
            "({buch.KAP_RUHEDRUCK}). According to the book, K reaches at most about K_0 on "
            "[Bohrpfahl:a], and K_0 increases with preloading ({buch.KAP_MANTEL})."),
    (
        "Schicht {schichten}: die Mantelreibung ist null eingegeben, der Mantel trägt dort nicht –"
        " auch längs keine Feder. Cassan zählt nur die Schicht, in der der Pfahl trägt "
        "({kapitel})."):
        (
            "Layer {schichten}: the [Mantelreibung:sg] is entered as zero, the shaft does not "
            "carry there – no axial spring either. Cassan counts only the layer in which the "
            "[Pfahl:sg] carries ({kapitel})."),
    "Spannung im Stahl auf {was}, als Betrag":
        "[Spannung:Sg] in the steel in {was}, absolute value",
    "Spitzendruck": "[Spitzendruck:Sg]",
    "Spitzendruck, charakteristisch": "[Spitzendruck:Sg], characteristic",
    "Steifigkeit": "[Steifigkeit:Sg]",
    "Tiefe des Grundwassers": "Depth of [Grundwasser:sg]",
    "Tiefe des Kopfs": "Depth of the head",
    "Tiefe des Pfahlkopfs unter Terrain": "Depth of the [Pfahl:sg] head below the [Boden:sg] surface",
    "Tiefe unter Terrain, bis zu der die Bettung quer von null an wächst":
        "Depth below the [Boden:sg] surface down to which the lateral [Bettung:sg] grows from zero",
    "Tiefen": "Depths",
    "Umrechnungsfaktor": "Conversion factor",
    "Umrechnungsfaktor des inneren Widerstands":
        "Conversion factor of the internal [Widerstand:sg]",
    (
        "Umrechnungsfaktor des inneren Widerstands, in der Regel höchstens {ETA_I_REGEL:.1f}, mit "
        "verlässlicher Prüfung der Integrität bis {ETA_I_HOECHSTENS:.1f} (SIA 267:2013, 9.5.2.4.4,"
        " 9.5.2.4.9)"):
        (
            "Conversion factor of the internal [Widerstand:sg], as a rule at most "
            "{ETA_I_REGEL:.1f}, with reliable integrity testing up to {ETA_I_HOECHSTENS:.1f} (SIA "
            "267:2013, 9.5.2.4.4, 9.5.2.4.9)"),
    "Umrechnungsfaktor des äusseren Widerstands":
        "Conversion factor of the external [Widerstand:sg]",
    "Umrechnungsfaktor des äusseren Widerstands quer":
        "Conversion factor of the lateral external [Widerstand:sg]",
    (
        "Umrechnungsfaktor des äusseren Widerstands, höchstens {berechnung} aus einer Berechnung, "
        "{erfahrung} aus Erfahrung oder einem dynamischen Versuch, {statisch} aus einem statischen"
        " Versuch (SIA 267:2013, 9.5.2.2.5); kleiner, wo die Zuverlässigkeit nicht hoch ist "
        "(9.5.2.2.6)"):
        (
            "Conversion factor of the external [Widerstand:sg], at most {berechnung} from "
            "[Berechnung:a], {erfahrung} from experience or a dynamic test, {statisch} from a "
            "static test (SIA 267:2013, 9.5.2.2.5); smaller where the reliability is not high "
            "(9.5.2.2.6)"),
    (
        "Umrechnungsfaktor quer: R_tr,k wird immer gerechnet, also höchstens "
        "{_eta_grundlage_berechnung} (SIA 267:2013, 9.5.2.3.2, 9.5.2.2.5)"):
        (
            "Lateral conversion factor: R_tr,k is always calculated, hence at most "
            "{_eta_grundlage_berechnung} (SIA 267:2013, 9.5.2.3.2, 9.5.2.2.5)"),
    (
        "Undrainiert ohne die Überlagerung am Fuss: sie hebt sich etwa mit dem Gewicht des Pfahls "
        "auf, das auch nicht in der Einwirkung steht – nach Vorgabe, nicht nachgeschlagen."):
        (
            "Undrained without the overburden at the toe: it roughly cancels out with the weight "
            "of the [Pfahl:sg], which is not included in the [Einwirkung:sg] either – by default, "
            "not looked up."),
    "V im Pfahl": "V in the [Pfahl:sg]",
    "Verpresskörper": "Grout body",
    "Vollstab": "Solid bar",
    "Wanddicke des Rohrs": "[Wand:Sg] thickness of the [Rohr:sg]",
    "Wandreibung": "Interface friction",
    "Widerstand auf Druck": "[Widerstand:Sg] in compression",
    "Widerstand auf Zug": "[Widerstand:Sg] in tension",
    "Widerstandsbeiwert auf Druck": "[Widerstandsbeiwert:Sg] in compression",
    "Widerstandsbeiwert auf Zug": "[Widerstandsbeiwert:Sg] in tension",
    "Widerstände": "[Widerstand:Pl]",
    (
        "Wie die Bettung nahe dem Terrain abnimmt, sagt die Norm nicht; hier linear von null am "
        "Terrain bis zum vollen Wert in t_red – nach Vorgabe, nicht nachgeschlagen. An der "
        "Oberfläche stützt der Boden nicht ({buch.KAP_QUER})."):
        (
            "The [Norm:sg] does not say how the [Bettung:sg] decreases near the [Boden:sg] surface; here"
            " linear from zero at the [Boden:sg] surface to the full value at t_red – by default, not "
            "looked up. At the surface, the [Boden:sg] does not hold the [Pfahl:sg] ({buch.KAP_QUER})."),
    "Z/w am Kopf, mit E_s,k; nur der Mantel": "Z/w at the head, with E_s,k; shaft only",
    "Z_Ed = −N_Ed ≤ R_a,d,Z (nur der Mantel) und ≤ R_i,d,Z (nur der Stahl)":
        "Z_Ed = −N_Ed ≤ R_a,d,Z (shaft only) and ≤ R_i,d,Z (steel only)",
    "Zahl der Längsstäbe": "Number of longitudinal bars",
    "Zahl der Stäbe": "Number of bars",
    "Zugkraft am Kopf": "[Zugkraft:Sg] at the head",
    "Zuschlag für die Korrosion statt weiteren Schutzes":
        "Allowance for corrosion instead of further protection",
    (
        "ab Oberkante Terrain nach unten: der Kopf in t_K, der Fuss in t_K + L, das Grundwasser in"
        " t_w"):
        (
            "from the [Boden:sg] surface downwards: the head at t_K, the toe at t_K + L, the "
            "[Grundwasser:sg] at t_w"),
    "am Bohrpfahl etwa 0.6 in weichem, 0.9 in steifem Ton":
        "on [Bohrpfahl:a] about 0.6 in soft, 0.9 in stiff clay",
    "an einem Bohrpfahl höchstens etwa K₀ = 1 − sin φ'_k":
        "on [Bohrpfahl:a] at most about K₀ = 1 − sin φ'_k",
    "an ihm tragen Mantel und Fuss": "shaft and toe carry on it",
    "aus der Grundlage": "from the basis",
    "darüber trägt der Boden nur als Auflast": "above it, the [Boden:sg] acts only as [Auflast:a]",
    "der Grenzwert {fuer}": "the limit {fuer}",
    "der kleinste gemessene Wert": "the smallest measured value",
    "die grösste längs des Pfahls; in der Regel höchstens 0.40 m, am Kopf 0.10 bis 0.15 m":
        "the largest along the [Pfahl:sg]; as a rule at most 0.40 m, at the head 0.10 to 0.15 m",
    (
        "drainiert (c·N_c + σ'_v·N_q)·X ({buch.KAP_SPITZE}), undrainiert s_u·N_c mit N_c ≤ "
        "{knapp_max_buch_nc_werte} ({buch.KAP_SPITZE_UNDRAINIERT}); örtliches Abscheren mit "
        "{_ABSCHEREN} von φ'_k und c'_k ({buch.KAP_ABSCHEREN})"):
        (
            "drained (c·N_c + σ'_v·N_q)·X ({buch.KAP_SPITZE}), undrained s_u·N_c with N_c ≤ "
            "{knapp_max_buch_nc_werte} ({buch.KAP_SPITZE_UNDRAINIERT}); local [Schub:sg] with "
            "{_ABSCHEREN} of φ'_k and c'_k ({buch.KAP_ABSCHEREN})"),
    "dynamischer Versuch": "dynamic test",
    "eine Flüssigkeit aus den Materialien; γ_w ist ihre Raumlast, beim Wasser {_wasser}":
        "[Flüssigkeit:a] from the [Material:pl]; γ_w is its [Raumlast:sg], for water {_wasser}",
    "es trägt nur das Tragglied aus Stahl, aussen um die Abrostung Δt verkleinert":
        "only the steel element carries, reduced on the outside by the [Abrostung:sg] Δt",
    (
        "frei drehbar: ein Moment am Kopf ist Einwirkung; eingespannt, etwa in einer steifen "
        "Pfahlkopfplatte: der Kopf dreht sich nicht, das Moment dort ist Reaktion"):
        (
            "free to rotate: a [Moment:sg] at the head is [Einwirkung:a]; fixed, for instance in a"
            " stiff [Pfahl:sg] cap: the head does not rotate, the [Moment:sg] there is a reaction"),
    "höchstens {Grundlage.BERECHNUNG.eta_grenze:.1f}: R_tr,k wird immer gerechnet":
        "at most {Grundlage.BERECHNUNG.eta_grenze:.1f}: R_tr,k is always calculated",
    "höchstens {grenze:.1f} {fuer}": "at most {grenze:.1f} {fuer}",
    (
        "in der Regel höchstens {ETA_I_REGEL}, mit verlässlicher Prüfung der Integrität bis "
        "{ETA_I_HOECHSTENS}"):
        (
            "as a rule at most {ETA_I_REGEL}, with reliable integrity testing up to "
            "{ETA_I_HOECHSTENS}"),
    (
        "in jeder Tiefe |M| ≤ η_i·M_Rd(N/η_i), mit der Normalkraft dort; im Bohrpfahl um die "
        "Längszugkraft aus der Querkraft vermindert, F_tVd = |V|·cot α (SIA 262:2025, 4.3.3.4.11)"):
        (
            "at every depth |M| ≤ η_i·M_Rd(N/η_i), with the [Normalkraft:sg] there; in the "
            "[Bohrpfahl:sg] reduced by the longitudinal [Zugkraft:sg] due to the [Querkraft:sg], "
            "F_tVd = |V|·cot α (SIA 262:2025, 4.3.3.4.11)"),
    (
        "in keiner Tiefe darf die Bettungskraft der Verläufe den Erdwiderstand p_E,d = "
        "η_a,tr·p_E,k/{GAMMA_M_QUER:.1f} übersteigen (SIA 267:2013, 9.5.4.5)"):
        (
            "at no depth may the [Boden:sg] reaction from the profiles exceed the [Erdwiderstand:sg] "
            "p_E,d = η_a,tr·p_E,k/{GAMMA_M_QUER:.1f} (SIA 267:2013, 9.5.4.5)"),
    "innerer Widerstand": "internal [Widerstand:sg]",
    "q_b,k eingegeben, etwa aus dem geotechnischen Bericht":
        "q_b,k entered, for instance from the geotechnical [Bericht:sg]",
    (
        "q_s,k = K·σ'_v·tan δ, mit δ = k_δ·φ'_k; rau δ ≈ φ'_k, K an einem Bohrpfahl höchstens etwa"
        " K₀ = 1 − sin φ'_k ({buch.KAP_MANTEL})"):
        (
            "q_s,k = K·σ'_v·tan δ, with δ = k_δ·φ'_k; rough δ ≈ φ'_k, K on [Bohrpfahl:a] at most "
            "about K₀ = 1 − sin φ'_k ({buch.KAP_MANTEL})"),
    "q_s,k eingegeben, etwa aus dem geotechnischen Bericht":
        "q_s,k entered, for instance from the geotechnical [Bericht:sg]",
    "statischer Versuch": "static test",
    "trägt nicht": "does not carry",
    "vergleichbare Erfahrung": "comparable experience",
    "verrohrt aussen an der Verrohrung, unverrohrt der des Bohrwerkzeugs":
        "cased, at the outside of the casing; uncased, that of the drilling tool",
    "vom Terrain an nach unten; unter dem Fuss muss noch Boden sein":
        "from the [Boden:sg] surface downwards; there must still be [Boden:sg] below the toe",
    (
        "{GAMMA_M_QUER:.1f}, der kleinste Wert der Norm ({GAMMA_M_QUER_REFERENZ}) – fest, keine "
        "Eingabe"):
        (
            "{GAMMA_M_QUER:.1f}, the smallest value of the [Norm:sg] ({GAMMA_M_QUER_REFERENZ}) – "
            "fixed, no [Eingabe:sg]"),
    "{druck:.1f} auf Druck, {zug:.1f} auf Zug (SIA 267:2013, 9.5.2.2.4) – fest, keine Eingabe":
        (
            "{druck:.1f} in compression, {zug:.1f} in tension (SIA 267:2013, 9.5.2.2.4) – fixed, "
            "no [Eingabe:sg]"),
    (
        "{k.name}: der Kopf ist eingespannt – M_Ed = {m:.1f} kNm zählt nicht, das Moment am Kopf "
        "ist die Reaktion."):
        (
            "{k.name}: the head is fixed – M_Ed = {m:.1f} kNm does not count, the [Moment:sg] at "
            "the head is the reaction."),
    (
        "|H_Ed| ≤ R_tr,d, dazu in jeder Tiefe die Bettungskraft ≤ p_E,d; ein Moment ohne Querkraft"
        " prüft nur die Bettungskraft"):
        (
            "|H_Ed| ≤ R_tr,d, plus at every depth the [Boden:sg] reaction ≤ p_E,d; a [Moment:sg] without"
            " [Querkraft:sg] checks only the [Boden:sg] reaction"),
    "Äusserer Pfahlwiderstand": "External [Widerstand:sg] of the [Pfahl:sg]",
    "Äusserer Pfahlwiderstand quer": "Lateral external [Widerstand:sg] of the [Pfahl:sg]",
    "Äusserer Widerstand": "External [Widerstand:sg]",
    "Äusserer Widerstand auf Druck": "External [Widerstand:sg] in compression",
    "Äusserer Widerstand auf Druck, Bemessungswert":
        "External [Widerstand:sg] in compression, [Bemessungswert:sg]",
    "Äusserer Widerstand auf Druck, aus dem Versuch":
        "External [Widerstand:sg] in compression, from the test",
    "Äusserer Widerstand auf Zug": "External [Widerstand:sg] in tension",
    "Äusserer Widerstand auf Zug, Bemessungswert":
        "External [Widerstand:sg] in tension, [Bemessungswert:sg]",
    "Äusserer Widerstand auf Zug, aus dem Versuch":
        "External [Widerstand:sg] in tension, from the test",
    "Äusserer Widerstand quer": "Lateral external [Widerstand:sg]",
    "Äusserer Widerstand quer, Bemessungswert":
        "Lateral external [Widerstand:sg], [Bemessungswert:sg]",
    "Äusserer, Bemessungswert": "External, [Bemessungswert:sg]",
    "Äusserer, charakteristisch": "External, characteristic",
    "Überdeckung der Wendel": "[Betonüberdeckung:Sg] of the spiral",
    "äusserer Widerstand": "external [Widerstand:sg]",
    "örtlich": "local",
    (
        "γ_E = {knapp_gamma_e} ist der kleinste Wert, den die Norm zulässt; sie verlangt ihn "
        "objektbezogen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "γ_E = {knapp_gamma_e} is the smallest value the [Norm:sg] allows; it requires the "
            "value to be set case by case – by default, not looked up."),
    (
        "γ_M,a = {knapp_gamma_m_quer} ist quer in der Regel der kleinste Wert; die Norm will den "
        "Bemessungswert je Objekt bestimmt haben. Die Bettungskraft steht mit denselben Beiwerten "
        "gegen den Erdwiderstand – beides nach Vorgabe, nicht nachgeschlagen."):
        (
            "γ_M,a = {knapp_gamma_m_quer} is, laterally, as a rule the smallest value; the "
            "[Norm:sg] wants the [Bemessungswert:sg] determined case by case. The [Boden:sg] reaction is"
            " compared with the [Erdwiderstand:sg] using the same factors – both by default, not "
            "looked up."),
    "η_a ist der Grenzwert der Grundlage.": "η_a is the limit of the basis.",
    "η_a ist der Grenzwert für «{self.pfahl.grundlage.beschriftung}». {GRENZWERT_GILT}":
        "η_a is the limit for “{self.pfahl.grundlage.beschriftung}”. {GRENZWERT_GILT}",
    "η_a von Hand, höchstens der Grenzwert der Grundlage.":
        "η_a by hand, at most the limit of the basis.",
    (
        "η_i über {ETA_I_REGEL:g} setzt eine verlässliche Prüfung der Integrität des ganzen Pfahls"
        " voraus (SIA 267:2013, 9.5.2.4.9)."):
        (
            "η_i above {ETA_I_REGEL:g} requires reliable integrity testing of the entire "
            "[Pfahl:sg] (SIA 267:2013, 9.5.2.4.9)."),
    "Adhäsion in der #, als Teil von s_u,k": "Adhesion in #, as a fraction of s_u,k",
    (
        "Der Grenzwert gilt, wenn R_a,k sehr zuverlässig bestimmt ist; sonst ist η_a kleiner (SIA "
        "267:2013, 9.5.2.2.6)."):
        (
            "The limit applies if R_a,k is determined very reliably; otherwise η_a is smaller (SIA"
            " 267:2013, 9.5.2.2.6)."),
    (
        "Der Mantel reicht vom Kopf in {fest_oben} m bis zum Fuss in {fest_unten} m unter Terrain;"
        " je Schicht ein Stück, am Grundwasserspiegel geteilt. Über dem Kopf trägt der Boden nur "
        "als Auflast."):
        (
            "The shaft extends from the head at {fest_oben} m to the toe at {fest_unten} m below "
            "the [Boden:sg] surface; one segment per layer, divided at the [Grundwasserspiegel:sg]. "
            "Above the head the [Boden:sg] acts only as [Auflast:a]."),
    "Erddruckbeiwert am Mantel in der #": "[Erddruck:Sg] coefficient at the shaft in #",
    (
        "Erdwiderstand p_E,k: vorne passiv, hinten aktiv, nach Rankine ohne Reibung am Pfahl – "
        "drainiert mit φ'_k und c'_k ({buch.KAP_ERDDRUCK}), undrainiert mit s_u,k "
        "({buch.KAP_ERDDRUCK_UNDRAINIERT}) –, beides auf der Breite {knapp_buch_breite_schmal}·D "
        "({buch.KAP_SCHMAL})"):
        (
            "[Erdwiderstand:Sg] p_E,k: passive at the front, active at the back, according to "
            "Rankine without friction on the [Pfahl:sg] – drained with φ'_k and c'_k "
            "({buch.KAP_ERDDRUCK}), undrained with s_u,k ({buch.KAP_ERDDRUCK_UNDRAINIERT}) –, both"
            " over the width {knapp_buch_breite_schmal}·D ({buch.KAP_SCHMAL})"),
    "Kohäsion der #, charakteristisch": "[Kohäsion:Sg] of #, characteristic",
    "Mantelreibung in der #, charakteristisch": "[Mantelreibung:Sg] in #, characteristic",
    (
        "Moment am frei drehbaren Kopf, positiv, wenn es dreht wie H_Ed über dem Kopf; am "
        "eingespannten Kopf ist das Moment Reaktion"):
        (
            "[Moment:Sg] at the freely rotating head, positive if it turns like H_Ed above the "
            "head; at a restrained head the [Moment:sg] is a reaction"),
    (
        "Quer belastet biegt sich der Pfahl: in jeder Tiefe wirken ein Moment und eine Querkraft, "
        "so wie die Steifigkeit sie gerechnet hat. Der Querschnitt muss beide tragen – das Moment "
        "zusammen mit der Normalkraft in derselben Tiefe, die Querkraft im Beton mit der Wendel "
        "oder im Stahl des Tragglieds. Beide Widerstände mindert η_i, wie längs."):
        (
            "Loaded laterally, the [Pfahl:sg] bends: at every depth a [Moment:sg] and a "
            "[Querkraft:sg] act, as the [Steifigkeit:sg] analysis has computed them. The "
            "[Querschnitt:sg] must carry both – the [Moment:sg] together with the [Normalkraft:sg]"
            " at the same depth, the [Querkraft:sg] in the [Beton:sg] with the spiral or in the "
            "steel element. η_i reduces both [Widerstand:pl], as in the longitudinal direction."),
    "Reibungswinkel Pfahl–Boden in der #, als Teil von φ'_k":
        "[Pfahl:Sg]–[Boden:sg] friction angle in #, as a fraction of φ'_k",
    "Reibungswinkel der #, charakteristisch": "[Reibungswinkel:Sg] of #, characteristic",
    "Setzung des Kopfs unter 1 MN {was}": "[Setzung:Sg] of the head under 1 MN {was}",
    "Undrainierte Scherfestigkeit der #, charakteristisch":
        "Undrained [Scherfestigkeit:sg] of #, characteristic",
    (
        "Widerstand quer: der kleinste Bruch – der ganze Pfahl gedreht oder verschoben, oder ein "
        "Gelenk, wo das Moment den Biegewiderstand erreicht (SIA 267:2013, 9.4.4.2.2); der "
        "Biegewiderstand mit f_ck und f_yk, mal η_i"):
        (
            "Lateral [Widerstand:sg]: the smallest [Bruch:sg] – the whole [Pfahl:sg] rotated or "
            "displaced, or [Gelenk:a] where the [Moment:sg] reaches the [Biegewiderstand:sg] (SIA "
            "267:2013, 9.4.4.2.2); the [Biegewiderstand:sg] with f_ck and f_yk, times η_i"),
    (
        "beim Bohrpfahl verrohrt aussen an der Verrohrung, unverrohrt der des Bohrwerkzeugs (SIA "
        "267:2013, 9.5.2.4.7); beim Mikropfahl der des Verpresskörpers"):
        (
            "for [Bohrpfahl:a], cased: at the outside of the casing; uncased: that of the drilling"
            " tool (SIA 267:2013, 9.5.2.4.7); for [Mikropfahl:a], that of the grout body"),
    (
        "bis in diese Tiefe unter Terrain wächst die Bettung quer linear von null an – die Norm "
        "verlangt nur, sie nahe der Oberfläche abzumindern (SIA 267:2013, 9.5.4.5)"):
        (
            "down to this depth below the [Boden:sg] surface the lateral [Bettung:sg] grows linearly "
            "from zero – the [Norm:sg] only requires it to be reduced near the surface (SIA "
            "267:2013, 9.5.4.5)"),
    (
        "mindestens 60 mm verrohrt, 60 mm unverrohrt in Fels oder hartem Boden, 75 mm unverrohrt "
        "in weichem Boden (SIA 267:2013, 9.6.3.2.6)"):
        (
            "at least 60 mm cased, 60 mm uncased in rock or hard [Boden:sg], 75 mm uncased in soft [Boden:sg] "
            "(SIA 267:2013, 9.6.3.2.6)"),
    (
        "q_s,k, etwa aus dem geotechnischen Bericht; eine Schicht, die nicht trägt, mit null – sie"
        " hat dann auch längs keine Feder"):
        (
            "q_s,k, for instance from the geotechnical [Bericht:sg]; a layer that does not carry, "
            "with zero – it then also has no spring in the longitudinal direction"),
    "für «{grundlage}»": "for “{grundlage}”",
    "q_s,k = α·s_u,k; {adhaesion} ({kapitel})": "q_s,k = α·s_u,k; {adhaesion} ({kapitel})",
    "|H_Ed| = {H_Ed} kN {zeichen} R_tr,d = {R_trd} kN ({bruch}).":
        "|H_Ed| = {H_Ed} kN {zeichen} R_tr,d = {R_trd} kN ({bruch}).",
    "Drehung des ganzen Pfahls": "[Verdrehung:Sg] of the whole [Pfahl:sg]",
    "Gelenk am Kopf, darunter Drehung": "[Gelenk:Sg] at the head, [Verdrehung:sg] below",
    "Verschiebung des ganzen Pfahls": "[Verschiebung:Sg] of the whole [Pfahl:sg]",
    "Pfahl: {name}": "[Pfahl:Sg]: {name}",
    ", unter Druck": ", in compression",
    ", unter Zug": ", in tension",
    "Allgemeines Abscheren: mit φ'_k und c'_k.": "General [Schub:sg]: with φ'_k and c'_k.",
    "Auf Zug trägt der Beton nichts.": "In tension, the [Beton:sg] carries nothing.",
    (
        "Auf Zug trägt nur der Mantel, mit derselben Mantelreibung wie auf Druck – nach Vorgabe, "
        "nicht nachgeschlagen. Ein Zugpfahl muss die Zugkraft über seine ganze Länge tragen (SIA "
        "267:2013, 9.5.3.4.2)."):
        (
            "In tension, only the shaft carries, with the same [Mantelreibung:sg] as in "
            "compression – by default, not looked up. A tension [Pfahl:sg] must carry the "
            "[Zugkraft:sg] over its whole length (SIA 267:2013, 9.5.3.4.2)."),
    "Bemessungswert auf Druck": "[Bemessungswert:Sg] in compression",
    "Bemessungswert auf Zug": "[Bemessungswert:Sg] in tension",
    "Bettung quer nahe dem Terrain abgemindert, z ab Terrain":
        "Lateral [Bettung:sg] reduced near the [Boden:sg] surface, z from the [Boden:sg] surface",
    "Bettung quer, je Meter Pfahl": "Lateral [Bettung:sg], per metre of [Pfahl:sg]",
    "Bettungskraft gegen Erdwiderstand": "[Boden:Sg] reaction against [Erdwiderstand:sg]",
    "Biegesteifigkeit des Pfahls": "[Biegesteifigkeit:Sg] of the [Pfahl:sg]",
    (
        "Biegewiderstand an Stützstellen der Normalkraft, dazwischen linear: er ist in N konkav, "
        "die Gerade liegt darunter"):
        (
            "[Biegewiderstand:Sg] at interpolation points of the [Normalkraft:sg], linear in "
            "between: it is concave in N, the straight line lies below it"),
    "Biegewiderstand des Pfahls im Bruch": "[Biegewiderstand:Sg] of the [Pfahl:sg] at [Bruch:sg]",
    "Biegewiderstand des Pfahls im Bruch, mit f_ck und f_yk":
        "[Biegewiderstand:Sg] of the [Pfahl:sg] at [Bruch:sg], with f_ck and f_yk",
    "Biegewiderstand dort, η_i · M_Rd({mit} / η_i), zwischen den Stützstellen gelesen":
        (
            "[Biegewiderstand:Sg] there, η_i · M_Rd({mit} / η_i), read between the interpolation "
            "points"),
    (
        "Biegewiderstand im Bruch, der kleinere: dazwischen ist er nicht kleiner, die Fläche der "
        "Widerstände ist konvex"):
        (
            "[Biegewiderstand:Sg] at [Bruch:sg], the smaller one: in between it is not smaller, "
            "the surface of the [Widerstand:pl] is convex"),
    "Breite des Stegs": "Width of the [Steg:sg]",
    (
        "Breite des Stegs: die Sehne des Kreises auf der Höhe des Druckgurts, die kleinste "
        "zwischen den Gurten"):
        (
            "Width of the [Steg:sg]: the chord of the circle at the level of the compression "
            "chord, the smallest between the chords"),
    "Brüche": "[Bruch:Pl]",
    "Charakteristischer äusserer Widerstand": "Characteristic external [Widerstand:sg]",
    "Dehnsteifigkeit des Pfahls": "Axial [Steifigkeit:sg] of the [Pfahl:sg]",
    "Dehnung im Bruchzustand auf {was}": "[Dehnung:Sg] at [Bruch:sg] in {was}",
    "Dehnung im Bruchzustand auf {was}, über den Querschnitt gleich":
        "[Dehnung:Sg] at [Bruch:sg] in {was}, uniform over the [Querschnitt:sg]",
    "Der Fuss drückt nur: auf Zug hat er keine Feder.":
        "The toe only presses: in tension it has no spring.",
    (
        "Der Fuss steht in {tiefe} m unter Terrain in Schicht {nummer}, {schicht.name}; sie reicht"
        " noch {rest} m tiefer."):
        (
            "The toe stands {tiefe} m below the [Boden:sg] surface in layer {nummer}, {schicht.name}; it"
            " extends a further {rest} m down."),
    "Der Fuss trägt nicht: er hat keine Feder.": "The toe does not carry: it has no spring.",
    "Der Fuss trägt nicht: nur der Mantel.": "The toe does not carry: only the shaft.",
    (
        "Der Pfahl gibt seine Last über den Mantel und den Fuss an den Boden ab. Am Mantel reibt "
        "er an jeder Schicht, durch die er geht; am Fuss drückt er auf die Schicht, in der er "
        "steht. Die Summe ist der charakteristische äussere Widerstand. Auf Zug trägt nur der "
        "Mantel. Der Bemessungswert folgt mit zwei Faktoren der Norm: der Umrechnungsfaktor η_a "
        "sagt, wie verlässlich der Widerstand bestimmt ist – aus einer Berechnung am wenigsten, "
        "aus einem statischen Versuch am meisten –, der Widerstandsbeiwert γ_M,a deckt die "
        "Streuung des Bodens und der Ausführung."):
        (
            "The [Pfahl:sg] transfers its [Last:sg] to the [Boden:sg] through the shaft and the toe. "
            "Along the shaft it rubs against every layer it passes through; at the toe it presses "
            "on the layer in which it stands. The sum is the characteristic external "
            "[Widerstand:sg]. In tension, only the shaft carries. The [Bemessungswert:sg] follows "
            "with two factors of the [Norm:sg]: the conversion factor η_a states how reliably the "
            "[Widerstand:sg] is determined – least from [Berechnung:a], most from a static test –,"
            " the [Widerstandsbeiwert:sg] γ_M,a covers the scatter of the [Boden:sg] and of the "
            "execution."),
    "Der Pfahl ist nicht gehalten: keine Bettung und keine Feder am Fuss.":
        "The [Pfahl:sg] is not restrained: no [Bettung:sg] and no spring at the toe.",
    (
        (
            "Der Pfahl steht im Boden wie ein Stab auf Federn. Längs halten ihn die Reibung am "
            "Mantel und der Druck am Fuss, quer drückt er gegen den Boden neben sich. Wie stark "
            "die Federn sind, folgt aus dem Steifemodul der Schichten: am Mantel und am Fuss nach "
            "Cassan, quer nach der Norm. Die Federn am Kopf – wie weit er sich unter einer Last "
            "setzt, verschiebt und dreht – braucht das Modell des Tragwerks darüber; sie gelten "
            "mit dem charakteristischen Modul. Für die Schnittkräfte rechnet die Norm mit einem "
            "kleineren: in weicherem Boden weicht der Pfahl weiter aus und biegt sich stärker.")):
        (
            "The [Pfahl:sg] stands in the [Boden:sg] like [Stab:a] on springs. Axially it is held by the"
            " friction on the shaft and the pressure at the toe; laterally it presses against the "
            "[Boden:sg] beside it. How stiff the springs are follows from the [Steifigkeit:sg] modulus of"
            " the layers: at the shaft and the toe according to Cassan, laterally according to the"
            " [Norm:sg]. The springs at the head – how far it settles, moves and rotates under "
            "[Last:a] – are needed by the model of the [Tragwerk:sg] above; they apply with the "
            "characteristic modulus. For the [Schnittgrösse:pl] the [Norm:sg] uses a smaller one: "
            "in softer [Boden:sg] the [Pfahl:sg] gives way further and bends more."),
    (
        "Der Pfahl trägt die Querkraft wie der Steg eines Balkens: schräge Druckdiagonalen im "
        "Beton, die Wendel als Zugglied, die Längsstäbe als Gurt."):
        (
            "The [Pfahl:sg] carries the [Querkraft:sg] like the [Steg:sg] of [Balken:a]: inclined "
            "[Druckdiagonale:pl] in the [Beton:sg], the spiral as [Zugband:a], the longitudinal bars as "
            "a chord."),
    "Der ganze Pfahl verschoben": "The whole [Pfahl:sg] displaced",
    "Der kleinste Bruch: {bruch.was}": "The smallest [Bruch:sg]: {bruch.was}",
    "Die Brüche an ihrer ungünstigsten Lage, s ab Kopf":
        "The [Bruch:pl] at their most unfavourable position, s from the head",
    (
        "Die {zahl} Stäbe liegen gleichmässig auf diesem Kreis; sie verdrängen den Beton, in dem "
        "sie liegen."):
        (
            "The {zahl} bars lie evenly spaced on this circle; they displace the [Beton:sg] in "
            "which they lie."),
    "Drehfeder, Kopf nicht verschoben: aus k_h = K_HH − K_HM² / K_MM":
        "Rotational spring, head not displaced: from k_h = K_HH − K_HM² / K_MM",
    "Druck|richtung": "compression",
    "Zug|richtung": "tension",
    "Ein Pfahlnachweis braucht mindestens eine Kombination.":
        "[Nachweis:A] of a [Pfahl:sg] needs at least one combination.",
    "Einbindung in die Schicht am Fuss": "Embedment in the layer at the toe",
    (
        "Eingespannter Kopf: ein Gelenk am Kopf und darunter der Pfahl um s_r gedreht, oder ein "
        "zweites Gelenk in s_h; s ab Kopf"):
        (
            "Fixed head: [Gelenk:a] at the head and below it the [Pfahl:sg] rotated about s_r, or "
            "a second [Gelenk:sg] at s_h; s from the head"),
    "Einwirkung gegen Widerstand auf {was}": "[Einwirkung:Sg] against [Widerstand:sg] in {was}",
    "Einzugeben ist der kleinste Querschnitt längs des Pfahls (SIA 267:2013, 9.5.2.4.5).":
        (
            "The smallest [Querschnitt:sg] along the [Pfahl:sg] is to be entered (SIA 267:2013, "
            "9.5.2.4.5)."),
    (
        "Erddruck drainiert, vorne passiv und hinten aktiv: wirksame Spannungen, ohne Reibung am "
        "Pfahl"):
        (
            "Drained [Erddruck:sg], passive in front and active behind: effective [Spannung:pl], "
            "without friction on the [Pfahl:sg]"),
    "Erddruck undrainiert, vorne passiv und hinten aktiv: totale Spannungen":
        "Undrained [Erddruck:sg], passive in front and active behind: total [Spannung:pl]",
    (
        "Erdwiderstand am Pfahl, charakteristisch, z ab Terrain – geteilt an den Schichten, am "
        "Wasser und wo e_a null wird"):
        (
            "[Erdwiderstand:Sg] on the [Pfahl:sg], characteristic, z from the [Boden:sg] surface – "
            "divided at the layers, at the water and where e_a becomes zero"),
    "Erdwiderstand dort, charakteristisch": "[Erdwiderstand:Sg] there, characteristic",
    "Erdwiderstand je Meter Pfahl: vor dem schmalen Pfahl auf der dreifachen Breite":
        (
            "[Erdwiderstand:Sg] per metre of [Pfahl:sg]: in front of the narrow [Pfahl:sg], over "
            "three times its width"),
    (
        "Es trägt nur das Tragglied aus Stahl, aussen um die Abrostung Δt verkleinert (SIA "
        "267:2013, 9.5.2.4.8; 9.6.1.5.2)."):
        (
            "Only the steel element carries, reduced on the outside by the [Abrostung:sg] Δt (SIA "
            "267:2013, 9.5.2.4.8; 9.6.1.5.2)."),
    "Feder am Fuss": "Spring at the toe",
    "Feder am Fuss, in Schicht {nummer}: A_b · R / D mit R = {R} · E_s,k":
        "Spring at the toe, in layer {nummer}: A_b · R / D with R = {R} · E_s,k",
    "Feder am Mantel je Meter Pfahl, für Bohrpfähle":
        "Spring on the shaft per metre of [Pfahl:sg], for [Bohrpfahl:pl]",
    "Federn am Kopf": "Springs at the head",
    "Federn je Schicht, charakteristisch, ohne Abminderung":
        "Springs per layer, characteristic, without reduction",
    "Fläche der Längsbewehrung": "Area of the [Längsbewehrung:sg]",
    "Fläche des Fusses": "Area of the toe",
    "Fläche des Pfahlquerschnitts": "Area of the [Pfahl:sg] [Querschnitt:sg]",
    "Fläche des Tragrohrs": "Area of the [Rohr:sg]",
    "Fläche des Tragrohrs nach der Abrostung": "Area of the [Rohr:sg] after [Abrostung:sg]",
    "Fläche des Tragstabs": "Area of the solid bar",
    "Fläche des Tragstabs nach der Abrostung": "Area of the solid bar after [Abrostung:sg]",
    "Form- und Tiefenfaktor": "Shape and depth factor",
    "Form- und Tiefenfaktor, abgelesen nach φ'_k und h/D":
        "Shape and depth factor, read from φ'_k and h/D",
    (
        "Frei drehbarer Kopf: der ganze Pfahl um s_r gedreht, oder ein Gelenk in s_h; s ab Kopf, e"
        " = M_Ed / H_Ed"):
        (
            "Head free to rotate: the whole [Pfahl:sg] rotated about s_r, or [Gelenk:a] at s_h; s "
            "from the head, e = M_Ed / H_Ed"),
    "Gebetteter Stab: längs die Setzung w, quer die Verschiebung y":
        "[Stab:Sg] on [Bettung:a]: axially the [Setzung:sg] w, laterally the [Verschiebung:sg] y",
    (
        (
            "Gelöst mit finiten Elementen: Knoten an jeder Grenze einer Schicht und bei t_red, "
            "dazwischen gleich weit, längs mit linearem, quer mit kubischem Ansatz; die "
            "abgeminderte Bettung wächst in jedem Element linear. Mit dem charakteristischen "
            "Steifemodul (SIA 267:2013, 5.3.2.8), unter einer Probelast von 1 MN am Kopf – das "
            "System ist linear, jede Last gibt dieselbe Feder.")):
        (
            "Solved with finite elements: [Knoten:pl] at every layer boundary and at t_red, "
            "equally spaced in between, with linear shape functions axially and cubic ones "
            "laterally; the reduced [Bettung:sg] grows linearly in each element. With the "
            "characteristic [Steifigkeit:sg] modulus (SIA 267:2013, 5.3.2.8), under a test "
            "[Last:sg] of 1 MN at the head – the system is linear, every [Last:sg] gives the same "
            "spring."),
    "H_Ed ist negativ: der Widerstand quer gilt in beide Richtungen, es zählt der Betrag.":
        (
            "H_Ed is negative: the lateral [Widerstand:sg] applies in both directions, the "
            "absolute value counts."),
    "Innerer Pfahlwiderstand quer": "Lateral internal [Widerstand:sg] of the [Pfahl:sg]",
    "Innerer Widerstand quer": "Lateral internal [Widerstand:sg]",
    "Innerer Widerstand quer – {k.name}": "Lateral internal [Widerstand:sg] – {k.name}",
    "Innerer Widerstand quer – {pfahl.name}": "Lateral internal [Widerstand:sg] – {pfahl.name}",
    (
        "Je Mechanismus leistet die Last dieselbe Arbeit, die Boden und Gelenke verzehren. s_r und"
        " s_h liegen dort, wo H am kleinsten wird, gesucht auf Knoten höchstens 1 cm auseinander; "
        "unter einem Gelenk steht der Pfahl still. Der kleinste Bruch ist R_tr,k."):
        (
            "For each mechanism, the [Last:sg] does the same work that the [Boden:sg] and the "
            "[Gelenk:pl] dissipate. s_r and s_h lie where H becomes smallest, searched on "
            "[Knoten:pl] at most 1 cm apart; below [Gelenk:a] the [Pfahl:sg] stands still. The "
            "smallest [Bruch:sg] is R_tr,k."),
    (
        "K_HH, K_HM und K_MM bilden die Steifigkeitsmatrix des Kopfs: H = K_HH · y + K_HM · θ, M ="
        " K_HM · y + K_MM · θ. Das Moment dreht wie H, wenn es über dem Kopf angreift; K_HM ist "
        "darum negativ."):
        (
            "K_HH, K_HM and K_MM form the [Steifigkeit:sg] matrix of the head: H = K_HH · y + K_HM"
            " · θ, M = K_HM · y + K_MM · θ. The [Moment:sg] turns in the same sense as H when it "
            "acts above the head; K_HM is therefore negative."),
    "Kohäsion am Fuss": "[Kohäsion:Sg] at the toe",
    "Kohäsion für örtliches Abscheren": "[Kohäsion:Sg] for local [Schub:sg]",
    "Länge der Elemente, höchstens": "Length of the elements, at most",
    "Längs: Setzung des Kopfs und Kraft am Fuss":
        "Axial: [Setzung:sg] of the head and force at the toe",
    "Längszugkraft aus der Querkraft": "Longitudinal [Zugkraft:sg] from the [Querkraft:sg]",
    "Längszugkraft aus der Querkraft, je zur Hälfte an beiden Gurten: ein Zug in der Achse":
        (
            "Longitudinal [Zugkraft:sg] from the [Querkraft:sg], half at each chord: a tension in "
            "the [Achse:sg]"),
    "Mantelreibung drainiert, σ'_v in der Mitte des Stücks":
        "Drained [Mantelreibung:sg], σ'_v at the middle of the segment",
    "Mantelreibung je Stück": "[Mantelreibung:Sg] per segment",
    "Mantelreibung undrainiert": "Undrained [Mantelreibung:sg]",
    "Mantelreibung über die Länge": "[Mantelreibung:Sg] over the length",
    "Mantelwiderstand": "Shaft [Widerstand:sg]",
    "Materialwiderstand auf Druck: Beton ohne die Stäbe, dazu die Stäbe":
        (
            "[Material:Sg] [Widerstand:sg] in compression: [Beton:sg] without the bars, plus the "
            "bars"),
    "Materialwiderstand auf {was}": "[Material:Sg] [Widerstand:sg] in {was}",
    "Materialwiderstand auf {was}: nur der Stahl":
        "[Material:Sg] [Widerstand:sg] in {was}: steel only",
    "Moment am eingespannten Kopf unter H = 1 MN": "[Moment:Sg] at the fixed head under H = 1 MN",
    "Moment gegen Biegewiderstand": "[Moment:Sg] against [Biegewiderstand:sg]",
    "N_Ed ist negativ: der Pfahl wird gezogen, mit Z_Ed = −N_Ed.":
        "N_Ed is negative: the [Pfahl:sg] is in tension, with Z_Ed = −N_Ed.",
    "Normalkraft dort, Druck positiv": "[Normalkraft:Sg] there, compression positive",
    "Normalkraft mit der Längszugkraft": "[Normalkraft:Sg] with the longitudinal [Zugkraft:sg]",
    "Normalkraft, mit der der Querschnitt biegt":
        "[Normalkraft:Sg] with which the [Querschnitt:sg] bends",
    "Oberkante der Schicht {i}": "Top of layer {i}",
    "Ohne Querkraft am Kopf kein Widerstand quer: das Moment allein prüft nur die Bettungskraft.":
        (
            "Without [Querkraft:a] at the head, no lateral [Widerstand:sg]: the [Moment:sg] alone "
            "checks only the [Boden:sg] reaction."),
    "Pfahlsteifigkeit": "[Pfahl:Sg] [Steifigkeit:sg]",
    (
        "Quer zur Achse hält den Pfahl der Boden neben ihm. Gibt der Boden nach, dreht oder "
        "verschiebt sich der ganze Pfahl, oder er knickt in einem Gelenk, wo das Moment so gross "
        "wird, wie er tragen kann. Die Querkraft, bei der das zuerst geschieht, ist der "
        "charakteristische Widerstand quer; der Bemessungswert folgt wie längs mit η_a und γ_M,a. "
        "Dazu darf der Pfahl den Boden nirgends stärker drücken, als dieser hält: die "
        "Bettungskraft aus der Steifigkeit gegen den Erdwiderstand, in jeder Tiefe."):
        (
            "Transverse to its [Achse:sg], the [Pfahl:sg] is held by the [Boden:sg] beside it. If the "
            "[Boden:sg] gives way, the whole [Pfahl:sg] rotates or moves, or it kinks at [Gelenk:a] "
            "where the [Moment:sg] becomes as large as it can carry. The [Querkraft:sg] at which "
            "this happens first is the characteristic lateral [Widerstand:sg]; the "
            "[Bemessungswert:sg] follows as for the axial case with η_a and γ_M,a. In addition, "
            "the [Pfahl:sg] must nowhere press the [Boden:sg] harder than it can hold: the [Boden:sg] reaction"
            " from the [Steifigkeit:sg] against the [Erdwiderstand:sg], at every depth."),
    "Quer: am Kopf und die grössten Werte über die Tiefe, z ab Terrain":
        "Lateral: at the head and the largest values over the depth, z from the [Boden:sg] surface",
    "Querkraft am Kopf, als Betrag": "[Querkraft:Sg] at the head, absolute value",
    "Querkraft gegen Querkraftwiderstand": "[Querkraft:Sg] against [Querkraftwiderstand:sg]",
    "Querkraft gegen Widerstand quer": "[Querkraft:Sg] against lateral [Widerstand:sg]",
    "Querkraftwiderstand des Tragglieds: der Stahl fliesst auf Schub bei f_yd / √3":
        (
            "[Querkraftwiderstand:Sg] of the steel element: the steel yields in [Schub:sg] at f_yd"
            " / √3"),
    "Querschnitt der Wendel": "[Querschnitt:Sg] of the spiral",
    "Querschnitt der Wendel: sie kreuzt den Schnitt zweimal":
        "[Querschnitt:Sg] of the spiral: it crosses the [Schnitt:sg] twice",
    "Querschnitt des Tragglieds": "[Querschnitt:Sg] of the steel element",
    "Querschnitt des Tragglieds nach der Abrostung – aus dem inneren Widerstand":
        (
            "[Querschnitt:Sg] of the steel element after [Abrostung:sg] – from the internal "
            "[Widerstand:sg]"),
    (
        "R_a,k ist eingegeben, Grundlage: {grundlage}. Er ist der kleinste gemessene Wert (SIA "
        "267:2013, 9.4.4.1.6)."):
        (
            "R_a,k is entered, basis: {grundlage}. It is the smallest measured value (SIA "
            "267:2013, 9.4.4.1.6)."),
    "Radius des Bewehrungskreises": "Radius of the [Bewehrung:sg] circle",
    "Radius des Kreises, auf dem die Längsstäbe liegen":
        "Radius of the circle on which the longitudinal bars lie",
    "Radius des Kreises, auf dem die Längsstäbe liegen – aus dem inneren Widerstand":
        (
            "Radius of the circle on which the longitudinal bars lie – from the internal "
            "[Widerstand:sg]"),
    "Reibungswinkel am Fuss": "[Reibungswinkel:Sg] at the toe",
    "Reibungswinkel für örtliches Abscheren": "[Reibungswinkel:Sg] for local [Schub:sg]",
    "Spannung im Beton auf Druck, als Betrag":
        "[Spannung:Sg] in the [Beton:sg] in compression, absolute value",
    "Spitzendruck, drainiert": "[Spitzendruck:Sg], drained",
    "Spitzendruck, undrainiert": "[Spitzendruck:Sg], undrained",
    "Spitzenwiderstand": "Toe [Widerstand:sg]",
    "Statische Höhe des Pfahls": "[statische Höhe:Sg] of the [Pfahl:sg]",
    "Statische Höhe: bis zum Schwerpunkt der Stäbe in der gezogenen Hälfte":
        "[statische Höhe:Sg]: to the [Schwerpunkt:sg] of the bars in the tension half",
    "Steifigkeit – {pfahl.name}": "[Steifigkeit:Sg] – {pfahl.name}",
    "Tiefe des Fusses": "Depth of the toe",
    "Tiefe unter Terrain, wo das Moment dem Biegewiderstand am nächsten kommt":
        (
            "Depth below the [Boden:sg] surface where the [Moment:sg] comes closest to the "
            "[Biegewiderstand:sg]"),
    "Tiefe unter Terrain, wo die Bettungskraft dem Erdwiderstand am nächsten kommt":
        (
            "Depth below the [Boden:sg] surface where the [Boden:sg] reaction comes closest to the "
            "[Erdwiderstand:sg]"),
    "Tiefe unter Terrain, wo die Querkraft dem Widerstand am nächsten kommt":
        (
            "Depth below the [Boden:sg] surface where the [Querkraft:sg] comes closest to the "
            "[Widerstand:sg]"),
    "Tragfähigkeitsfaktor undrainiert, abgelesen nach L/D, höchstens 9":
        "Undrained [Tragfähigkeitsfaktor:sg], read from L/D, at most 9",
    "Tragfähigkeitsfaktor, undrainiert": "[Tragfähigkeitsfaktor:Sg], undrained",
    "Umfang des Pfahls": "Perimeter of the [Pfahl:sg]",
    "Verformungen und Schnittkräfte je Kombination":
        "[Verformung:Pl] and [Schnittgrösse:pl] per combination",
    "Steifemodul der Tragsicherheit: hier führt zu wenig Steifigkeit zum Versagen":
        (
            "[Steifigkeit:Sg] modulus for [Tragsicherheit:sg]: here too little [Steifigkeit:sg] "
            "leads to [Bruch:sg]"),
    "Verschiebung des eingespannten Kopfs unter H = 1 MN":
        "[Verschiebung:Sg] of the fixed head under H = 1 MN",
    "Verschiebung des frei drehbaren Kopfs unter H = 1 MN":
        "[Verschiebung:Sg] of the head free to rotate under H = 1 MN",
    "Widerstand der Druckdiagonalen": "[Widerstand:Sg] of the [Druckdiagonale:pl]",
    "Widerstand der Druckdiagonalen{wo}": "[Widerstand:Sg] of the [Druckdiagonale:pl]{wo}",
    "Widerstand der Wendel": "[Widerstand:Sg] of the spiral",
    "Widerstand der Wendel{wo}: 70 % senkrechter Bügel":
        "[Widerstand:Sg] of the spiral{wo}: 70 % of vertical [Bügel:pl]",
    "Widerstandsbeiwert quer": "Lateral [Widerstandsbeiwert:sg]",
    "Wirksame Schubfläche": "Effective [Schub:sg] area",
    "Wirksame Schubfläche des runden Tragglieds":
        "Effective [Schub:sg] area of the round steel element",
    "Wirksame Spannung am Fuss": "Effective [Spannung:sg] at the toe",
    (
        "h/D = {h_d:.2f} liegt ausserhalb von Bild 12.4 ({von:g} bis {bis:g}): X gilt am Rand, zu "
        "gross."):
        (
            "h/D = {h_d:.2f} lies outside Fig. 12.4 ({von:g} to {bis:g}): X applies at the "
            "boundary, too large."),
    "h/D = {h_d:.2f} liegt ausserhalb von Bild 12.4 ({von:g} bis {bis:g}): X gilt am Rand.":
        "h/D = {h_d:.2f} lies outside Fig. 12.4 ({von:g} to {bis:g}): X applies at the boundary.",
    (
        "φ'_k = {phi:.1f}° liegt ausserhalb von Bild 12.4 ({von:g}° bis {bis:g}°): X gilt am Rand,"
        " zu gross."):
        (
            "φ'_k = {phi:.1f}° lies outside Fig. 12.4 ({von:g}° to {bis:g}°): X applies at the "
            "boundary, too large."),
    "φ'_k = {phi:.1f}° liegt ausserhalb von Bild 12.4 ({von:g}° bis {bis:g}°): X gilt am Rand.":
        (
            "φ'_k = {phi:.1f}° lies outside Fig. 12.4 ({von:g}° to {bis:g}°): X applies at the "
            "boundary."),
    "z = {z:g} m liegt unter der untersten Schicht.": "z = {z:g} m lies below the lowest layer.",
    "Äusserer Widerstand auf Druck, charakteristisch":
        "External [Widerstand:sg] in compression, characteristic",
    "Äusserer Widerstand auf Zug, charakteristisch: nur der Mantel":
        "External [Widerstand:sg] in tension, characteristic: shaft only",
    "Äusserer Widerstand quer – {k.name}": "Lateral external [Widerstand:sg] – {k.name}",
    "Äusserer Widerstand quer – {pfahl.name}": "Lateral external [Widerstand:sg] – {pfahl.name}",
    "Äusserer Widerstand quer, charakteristisch":
        "Lateral external [Widerstand:sg], characteristic",
    (
        "Örtliches Abscheren: bis der Boden am Fuss ganz bricht, müsste sich der Pfahl stark "
        "setzen. Darum zählen nur 2/3 von φ'_k und c'_k ({kap})."):
        (
            "Local [Schub:sg]: before the [Boden:sg] at the toe fails completely, the [Pfahl:sg] would "
            "have to settle considerably. Therefore only 2/3 of φ'_k and c'_k count ({kap})."),
    (
        "Der Pfahl selbst muss die Kraft tragen, die er an den Boden abgibt. Sein Querschnitt "
        "trägt sie nach SIA 262: ganz gestaucht oder ganz gedehnt, jeder Werkstoff mit seinem "
        "Gesetz und bis zu seiner Grenze. Ganz gedrückt darf der Beton nur bis −ε_c1d gestaucht "
        "werden, und der Stahl darin nicht weiter. Der Umrechnungsfaktor η_i deckt, was die "
        "Herstellung im Boden dem Querschnitt antun kann, ohne dass man es sieht: Fehlstellen im "
        "Beton, verschobene Bewehrung."):
        (
            "The [Pfahl:sg] itself must carry the force it transfers to the [Boden:sg]. Its "
            "[Querschnitt:sg] carries it according to SIA 262: fully compressed or fully "
            "elongated, each [Werkstoff:sg] with its law and up to its limit. Under full "
            "compression, the [Beton:sg] may only be shortened to −ε_c1d, and the steel within it "
            "no further. The conversion factor η_i covers what the installation in the [Boden:sg] can do"
            " to the [Querschnitt:sg] without it being visible: defects in the [Beton:sg], "
            "displaced [Bewehrung:sg]."),
    "Der innere Widerstand quer braucht eine Kombination, die den Pfahl quer belastet.":
        (
            "The lateral internal [Widerstand:sg] needs a combination that acts laterally on the "
            "[Pfahl:sg]."),
    "Der äussere Widerstand quer braucht eine Kombination, die den Pfahl quer belastet.":
        (
            "The lateral external [Widerstand:sg] needs a combination that acts laterally on the "
            "[Pfahl:sg]."),
    "Hebel des Moments über dem Kopf": "[Hebelarm:Sg] of the [Moment:sg] above the head",
    "Hebelarm der inneren Kräfte": "[Hebelarm:Sg] of the [Schnittgrösse:pl]",
    "Keine Kombination belastet den Pfahl quer.":
        "No combination acts laterally on the [Pfahl:sg].",
    "Kopplung: das Moment am eingespannten Kopf je Verschiebung":
        "Coupling: the [Moment:sg] at the fixed head per [Verschiebung:sg]",
    "q_b,k aus der Schicht am Fuss (Kap. 12.5)": "q_b,k from the layer at the toe (ch. 12.5)",
    "Örtliches Abscheren: 2/3 von φ'_k und c'_k (Kap. 9.2.7, 12.5)":
        "Local [Schub:sg]: 2/3 of φ'_k and c'_k (ch. 9.2.7, 12.5)",
    "N_Ed ≤ R_a,d und N_Ed ≤ R_i,d": "N_Ed ≤ R_a,d and N_Ed ≤ R_i,d",
    "eingegeben": "entered",
    "q_s,k = K · σ'_v · tan δ oder α · s_u,k ({kap})":
        "q_s,k = K · σ'_v · tan δ or α · s_u,k ({kap})",
    "frei drehbar": "free to rotate",
    "rau etwa 1": "rough about 1",
    "γ_M,a quer": "γ_M,a transverse",
    "allgemein": "general",
    "Raumlast der # unter dem Grundwasser": "[Raumlast:Sg] of # below the [Grundwasser:sg]",
    "Raumlast der # über dem Grundwasser": "[Raumlast:Sg] of # above the [Grundwasser:sg]",
    "Steifemodul der #, charakteristisch": "[Steifigkeit:Sg] modulus of #, characteristic",
    (
        "Steifemodul: am Mantel die Feder {knapp_buch_cassan_mantel}·E_s,k, am Fuss "
        "{knapp_buch_cassan_fuss}·E_s,k (Cassan, {buch.KAP_FEDERN}), quer k_s = E_s,k/D (SIA "
        "267:2013, 9.5.4.5, (53)); in der Tragsicherheit E_s,k/{GAMMA_E:.1f} ({GAMMA_E_REFERENZ})"):
        (
            "[Steifigkeit:Sg] modulus: on the shaft the spring {knapp_buch_cassan_mantel}·E_s,k, "
            "at the toe {knapp_buch_cassan_fuss}·E_s,k (Cassan, {buch.KAP_FEDERN}), lateral k_s = "
            "E_s,k/D (SIA 267:2013, 9.5.4.5, (53)); for [Tragsicherheit:sg] E_s,k/{GAMMA_E:.1f} "
            "({GAMMA_E_REFERENZ})"),
    (
        "Wirksame Spannung aus dem Gewicht des Bodens darüber, je Schicht über dem Grundwasser mit"
        " γ, darunter mit γ_g"):
        (
            "Effective [Spannung:sg] from the weight of the [Boden:sg] above, per layer with γ "
            "above the [Grundwasser:sg] and with γ_g below it"),
    (
        "ab Oberkante Terrain bis zum höchsten Grundwasserspiegel; darunter zählt in den Schichten"
        " γ_g − γ_w"):
        (
            "from the [Boden:sg] surface down to the highest [Grundwasserspiegel:sg]; below it, "
            "γ_g − γ_w counts in the layers"),
    "die Raumlasten des Bodens über und unter dem Wasser; darunter zählt γ_g − γ_w":
        "the [Raumlast:pl] of the [Boden:sg] above and below the water; below, γ_g − γ_w counts",
    (
        "je Schicht ein Boden aus den Materialien: seine Raumlasten, seine Festigkeit und sein "
        "Steifemodul gelten für die Schicht"):
        (
            "per layer [Boden:a] from the [Material:pl]: its [Raumlast:pl], its strength and its "
            "[Steifigkeit:sg] modulus apply to the layer"),
}
