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
    "Bettungskraft am Pfahl": "Soil reaction on the [Pfahl:sg]",
    "Bettungskraft dort, aus den Verläufen mit E_s,d":
        "Soil reaction there, from the profiles with E_s,d",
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
            "The soil yields here: the elastic [Berechnung:sg] underestimates [Verschiebung:sg] "
            "and [Moment:sg]. [Bettung:Sg] and [Widerstand:sg] must be consistent over the depth "
            "(SIA 267:2013, 9.5.4.5) – for instance with a larger reduction t_red near the soil "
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
    "Erfüllungsgrad Bettungskraft": "[Erfüllungsgrad:Sg], soil reaction",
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
    "Festigkeit": "Strength",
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
            "At the back, the soil follows with active pressure where e_a is positive, otherwise a"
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
    "Kap. 12.5, Bild 12.4": "Kap. 12.5, Fig. 12.4",
    "Kap. 12.5, Bild 12.5": "Kap. 12.5, Fig. 12.5",
    "Kap. 12.8, Bild 12.9": "Kap. 12.8, Fig. 12.9",
    (
        "Knicken ist nicht nachgewiesen. Ein schlanker Pfahl, der seitlich nicht oder nur schwach "
        "gebettet ist – in sehr weichem Boden, frei über dem Terrain –, kann knicken (SIA "
        "267:2013, 9.5.1.1)."):
        (
            "[Knicken:Sg] is not verified. A slender [Pfahl:sg] that is not, or only weakly, "
            "embedded laterally – in very soft soil, free above the soil surface –, can buckle "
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
    "Raumlast": "[Raumlast:Sg]",
    "Raumlast der #": "[Raumlast:Sg] of #",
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
    "Tiefe des Pfahlkopfs unter Terrain": "Depth of the [Pfahl:sg] head below the soil surface",
    "Tiefe unter Terrain, bis zu der die Bettung quer von null an wächst":
        "Depth below the soil surface down to which the lateral [Bettung:sg] grows from zero",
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
    "Verformungsmodul": "[Verformung:Sg] modulus",
    (
        "Verformungsmodul: am Mantel die Feder {knapp_buch_cassan_mantel}·E_s,k, am Fuss "
        "{knapp_buch_cassan_fuss}·E_s,k (Cassan, {buch.KAP_FEDERN}), quer k_s = E_s,k/D (SIA "
        "267:2013, 9.5.4.5, (53)); in der Tragsicherheit E_s,k/{GAMMA_E:.1f} ({GAMMA_E_REFERENZ})"):
        (
            "[Verformung:Sg] modulus: on the shaft the spring {knapp_buch_cassan_mantel}·E_s,k, at"
            " the toe {knapp_buch_cassan_fuss}·E_s,k (Cassan, {buch.KAP_FEDERN}), lateral k_s = "
            "E_s,k/D (SIA 267:2013, 9.5.4.5, (53)); for [Tragsicherheit:sg] E_s,k/{GAMMA_E:.1f} "
            "({GAMMA_E_REFERENZ})"),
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
            "The [Norm:sg] does not say how the [Bettung:sg] decreases near the soil surface; here"
            " linear from zero at the soil surface to the full value at t_red – by default, not "
            "looked up. At the surface, the soil does not hold the [Pfahl:sg] ({buch.KAP_QUER})."),
    "Z/w am Kopf, mit E_s,k; nur der Mantel": "Z/w at the head, with E_s,k; shaft only",
    "Z_Ed = −N_Ed ≤ R_a,d,Z (nur der Mantel) und ≤ R_i,d,Z (nur der Stahl)":
        "Z_Ed = −N_Ed ≤ R_a,d,Z (shaft only) and ≤ R_i,d,Z (steel only)",
    "Zahl der Längsstäbe": "Number of longitudinal bars",
    "Zahl der Stäbe": "Number of bars",
    "Zugkraft am Kopf": "[Zugkraft:Sg] at the head",
    "Zuschlag für die Korrosion statt weiteren Schutzes":
        "Allowance for corrosion instead of further protection",
    "\\text{{Druck}}\\ [\\mathrm{{kN}}]": "\\text{{Compression}}\\ [\\mathrm{{kN}}]",
    (
        "ab Oberkante Terrain bis zum höchsten Grundwasserspiegel; darunter zählt in den Schichten"
        " γ − γ_w"):
        (
            "from the soil surface down to the highest [Grundwasserspiegel:sg]; below it, γ − γ_w "
            "counts in the layers"),
    (
        "ab Oberkante Terrain nach unten: der Kopf in t_K, der Fuss in t_K + L, das Grundwasser in"
        " t_w"):
        (
            "from the soil surface downwards: the head at t_K, the toe at t_K + L, the "
            "[Grundwasser:sg] at t_w"),
    "am Bohrpfahl etwa 0.6 in weichem, 0.9 in steifem Ton":
        "on [Bohrpfahl:a] about 0.6 in soft, 0.9 in stiff clay",
    "an einem Bohrpfahl höchstens etwa K₀ = 1 − sin φ'_k":
        "on [Bohrpfahl:a] at most about K₀ = 1 − sin φ'_k",
    "an ihm tragen Mantel und Fuss": "shaft and toe carry on it",
    "aus der Grundlage": "from the basis",
    "darüber trägt der Boden nur als Auflast": "above it, the soil acts only as [Auflast:a]",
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
    "eine Raumlast über und unter dem Wasser; darunter zählt γ − γ_w":
        "[Raumlast:a] above and below the water; below, γ − γ_w counts",
    "es trägt nur das Tragglied aus Stahl, aussen um die Abrostung Δt verkleinert":
        "only the steel element carries, reduced on the outside by the [Abrostung:sg] Δt",
    (
        "frei drehbar: ein Moment am Kopf ist Einwirkung; eingespannt, etwa in einer steifen "
        "Pfahlkopfplatte: der Kopf dreht sich nicht, das Moment dort ist Reaktion"):
        (
            "free to rotate: a [Moment:sg] at the head is [Einwirkung:a]; fixed, for instance in a"
            " stiff [Pfahl:sg] cap: the head does not rotate, the [Moment:sg] there is a reaction"),
    (
        "für die Federn: am Mantel {knapp_buch_cassan_mantel}·E, am Fuss "
        "{knapp_buch_cassan_fuss}·E (Cassan, Kap. 12.8), quer E/D (SIA 267:2013, (53))"):
        (
            "for the springs: on the shaft {knapp_buch_cassan_mantel}·E, at the toe "
            "{knapp_buch_cassan_fuss}·E (Cassan, Kap. 12.8), lateral E/D (SIA 267:2013, (53))"),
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
            "at no depth may the soil reaction from the profiles exceed the [Erdwiderstand:sg] "
            "p_E,d = η_a,tr·p_E,k/{GAMMA_M_QUER:.1f} (SIA 267:2013, 9.5.4.5)"),
    "innerer Widerstand": "internal [Widerstand:sg]",
    "q_b,k aus der Schicht am Fuss (Kap. 12.5)": "q_b,k from the layer at the toe (Kap. 12.5)",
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
        "from the soil surface downwards; there must still be soil below the toe",
    "zählt am Fuss und im Erdwiderstand quer":
        "counts at the toe and in the lateral [Erdwiderstand:sg]",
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
            "|H_Ed| ≤ R_tr,d, plus at every depth the soil reaction ≤ p_E,d; a [Moment:sg] without"
            " [Querkraft:sg] checks only the soil reaction"),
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
    "Örtliches Abscheren: 2/3 von φ'_k und c'_k (Kap. 9.2.7, 12.5)":
        "Local [Schub:sg]: 2/3 of φ'_k and c'_k (Kap. 9.2.7, 12.5)",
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
            "[Norm:sg] wants the [Bemessungswert:sg] determined case by case. The soil reaction is"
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
            "the soil surface; one segment per layer, divided at the [Grundwasserspiegel:sg]. "
            "Above the head the soil acts only as [Auflast:a]."),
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
        "[Pfahl:Sg]–soil friction angle in #, as a fraction of φ'_k",
    "Reibungswinkel der #, charakteristisch": "[Reibungswinkel:Sg] of #, characteristic",
    "Setzung des Kopfs unter 1 MN {was}": "[Setzung:Sg] of the head under 1 MN {was}",
    "Undrainierte Scherfestigkeit der #, charakteristisch":
        "Undrained [Scherfestigkeit:sg] of #, characteristic",
    "Verformungsmodul der #, charakteristisch": "[Verformung:Sg] modulus of #, characteristic",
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
            "down to this depth below the soil surface the lateral [Bettung:sg] grows linearly "
            "from zero – the [Norm:sg] only requires it to be reduced near the surface (SIA "
            "267:2013, 9.5.4.5)"),
    (
        "mindestens 60 mm verrohrt, 60 mm unverrohrt in Fels oder hartem Boden, 75 mm unverrohrt "
        "in weichem Boden (SIA 267:2013, 9.6.3.2.6)"):
        (
            "at least 60 mm cased, 60 mm uncased in rock or hard soil, 75 mm uncased in soft soil "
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
}
