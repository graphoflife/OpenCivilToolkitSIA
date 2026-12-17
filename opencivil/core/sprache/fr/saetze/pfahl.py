# Die Sätze aus opencivil/pfahl/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abminderung bis": "Réduction jusqu’à",
    "Abrostung aussen": "[Abrostung:Sg] extérieure",
    "Adhäsion": "Adhésion",
    "Allgemeines Abscheren: φ'_k und c'_k": "[Schub:Sg] généralisé : φ'_k et c'_k",
    "Angaben zum Pfahl": "Données [Pfahl:du]",
    "Aussendurchmesser des Rohrs": "Diamètre extérieur [Rohr:du]",
    "Bemessungswert": "[Bemessungswert:Sg]",
    "Berechnung": "[Berechnung:Sg]",
    "Bettungskraft am Pfahl": "Réaction du sol sur [Pfahl:le]",
    "Bettungskraft dort, aus den Verläufen mit E_s,d":
        "Réaction du sol à cet endroit, d’après les profils avec E_s,d",
    "Biegewiderstand dort": "[Biegewiderstand:Sg] à cet endroit",
    "Biegung im Pfahl": "[Biegung:Sg] dans [Pfahl:le]",
    "Bohrpfahl": "[Bohrpfahl:Sg]",
    "Bohrpfahl aus Stahlbeton, längs bewehrt":
        "[Bohrpfahl:Sg] en [Stahlbeton:sg], armé longitudinalement",
    (
        "Bohrpfahl: Fachwerk mit z = {HEBELARM:.1f}·d, die Wendel zu {round_wendel} % von Bügeln "
        "(SIA 262:2025, 4.3.3.4.4), α {ALPHA_MIN}° bis {ALPHA_MAX}°, unter Zug ab {ALPHA_ZUG}°; "
        "Mikropfahl: A_v·f_yd/√3 mit A_v = 2·A/π (SIA 263:2013, 5.1.4.1) – beides mal η_i"):
        (
            "[Bohrpfahl:Sg] : [Fachwerk:sg] avec z = {HEBELARM:.1f}·d, la spirale comptée à "
            "{round_wendel} % comme [Bügel:pl] (SIA 262:2025, 4.3.3.4.4), α de {ALPHA_MIN}° à "
            "{ALPHA_MAX}°, sous traction dès {ALPHA_ZUG}° ; [Mikropfahl:sg] : A_v·f_yd/√3 avec A_v"
            " = 2·A/π (SIA 263:2013, 5.1.4.1) – les deux multipliés par η_i"),
    "Bruch": "[Bruch:Sg]",
    (
        "Cassans Federn gelten für Bohrpfähle; der Mikropfahl rechnet mit denselben – nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "Les ressorts de Cassan valent pour [Bohrpfahl:les] ; [Mikropfahl:le] utilise les "
            "mêmes – par défaut, non vérifié dans [Norm:le]."),
    (
        "Das Buch sieht danach keine weitere Sicherheit am Spitzendruck vor; hier gelten η_a und "
        "γ_M,a der Norm trotzdem. X wird mit φ'_k abgelesen, nicht mit 2/3 davon – beides nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "Le livre ne prévoit ensuite aucune sécurité supplémentaire sur [Spitzendruck:le] ; "
            "ici, η_a et γ_M,a de [Norm:le] s’appliquent malgré tout. X est lu avec φ'_k, et non "
            "avec 2/3 de celui-ci – les deux par défaut, non vérifiés dans [Norm:le]."),
    (
        "Das Tragglied rechnet als Stahl nach SIA 262, mit dessen γ_s – nach Vorgabe, nicht "
        "nachgeschlagen; SIA 263 für Baustahl ist nicht eingearbeitet."):
        (
            "L’élément porteur est calculé comme acier selon SIA 262, avec son γ_s – par défaut, "
            "non vérifié dans [Norm:le] ; la SIA 263 pour [Baustahl:le] n’est pas intégrée."),
    (
        "Der Beton ungerissen und ohne die Bewehrung, mit E_cm – nach Vorgabe, nicht "
        "nachgeschlagen. Gerissen ist der Pfahl weicher: die Verschiebungen werden grösser, die "
        "Momente etwas kleiner."):
        (
            "[Beton:Le] non fissuré et sans [Bewehrung:le], avec E_cm – par défaut, non vérifié "
            "dans [Norm:le]. Fissuré, [Pfahl:le] est plus souple : [Verschiebung:les] augmentent, "
            "[Moment:les] diminuent un peu."),
    (
        "Der Boden gibt hier nach: die elastische Rechnung unterschätzt Verschiebung und Moment. "
        "Bettung und Widerstand müssen über die Tiefe zusammenpassen (SIA 267:2013, 9.5.4.5) – "
        "etwa mit einer grösseren Abminderung t_red nahe dem Terrain."):
        (
            "Le sol cède ici : [Berechnung:le] élastique sous-estime [Verschiebung:le] et "
            "[Moment:le]. [Bettung:Le] et [Widerstand:le] doivent concorder sur la profondeur (SIA"
            " 267:2013, 9.5.4.5) – par exemple avec une réduction t_red plus grande près du "
            "terrain."),
    "Der Fuss trägt nicht, nur der Mantel": "Le pied ne porte pas, seul le fût porte",
    "Der Kopf dreht sich frei; ein Moment am Kopf ist eine Einwirkung":
        "La tête tourne librement ; [Moment:un] en tête est [Einwirkung:un]",
    (
        "Der Kopf dreht sich nicht, etwa in einer steifen Pfahlkopfplatte; das Moment dort ist die"
        " Reaktion"):
        (
            "La tête ne tourne pas, par exemple dans une semelle rigide sur [Pfahl:pl] ; "
            "[Moment:le] y est la réaction"),
    (
        "Der Mörtel im Rohr zählt nicht – nach Vorgabe, nicht nachgeschlagen. SIA 267:2013, "
        "9.5.2.4.8, liesse ihn zu; nach SIA 262 gerechnet, endete mit ihm aber das Ganze bei "
        "−ε_c1d, und das Rohr flösse nicht mehr."):
        (
            "[Mörtel:Le] dans [Rohr:le] ne compte pas – par défaut, non vérifié dans [Norm:le]. "
            "SIA 267:2013, 9.5.2.4.8, l’admettrait ; mais calculé selon SIA 262, l’ensemble "
            "s’arrêterait alors à −ε_c1d, et [Rohr:le] ne plastifierait plus."),
    "Dicke der #": "Épaisseur de #",
    (
        "Die Mechanismen, wie für kurze und lange Pfähle üblich, sind nach Vorgabe gewählt, nicht "
        "nachgeschlagen: die Norm verlangt nur, R_tr,k aus dem Erdwiderstand und dem inneren "
        "Widerstand zu bestimmen. Der Biegewiderstand zählt dabei charakteristisch, mal η_i."):
        (
            "Les mécanismes, usuels pour [Pfahl:les] courts et longs, sont choisis par défaut, non"
            " vérifiés dans [Norm:le] : [Norm:le] exige seulement de déterminer R_tr,k à partir de"
            " [Erdwiderstand:le] et de [Widerstand:le] interne. [Biegewiderstand:Le] y compte "
            "comme [charakteristischer Wert:sg], multipliée par η_i."),
    (
        "Die Normalkraft allein ist mehr, als der Querschnitt trägt: der Pfahl hat keinen "
        "Biegewiderstand mehr."):
        (
            "[Normalkraft:Le] seul dépasse ce que porte [Querschnitt:le] : [Pfahl:le] n’a plus "
            "[Biegewiderstand:de]."),
    (
        "Die Querkraft erreicht mehr als die Hälfte ihres Widerstands: dort ist der "
        "Biegewiderstand des Stahls abzumindern (SIA 263:2013, 5.1.5.1) – hier nicht "
        "berücksichtigt."):
        (
            "[Querkraft:Le] atteint plus de la moitié de sa [Widerstand:sg] : à cet endroit, "
            "[Biegewiderstand:le] de l’acier doit être réduite (SIA 263:2013, 5.1.5.1) – non pris "
            "en compte ici."),
    (
        "Die Schicht unter dem Fuss ist mächtig genug, dass der Fuss sie nicht durchstanzt – die "
        "Voraussetzung des Spitzendrucks ({buch.KAP_MANTEL})."):
        (
            "La couche sous le pied est assez épaisse pour que le pied ne la poinçonne pas – la "
            "condition préalable [Spitzendruck:du] ({buch.KAP_MANTEL})."),
    (
        "Die Wendel steigt mehr als {S_W_REGEL:.2f} m je Gang; in der Regel nicht weiter, am Kopf "
        "enger ({REFERENZ_S_W})."):
        (
            "La spirale monte de plus de {S_W_REGEL:.2f} m par spire ; en règle générale pas "
            "davantage, plus serrée en tête ({REFERENZ_S_W})."),
    "Drehfeder, Kopf nicht verschoben": "Ressort rotationnel, tête non déplacée",
    "Druckkraft am Kopf": "[Druckkraft:Sg] en tête",
    "Durchmesser der Längsstäbe": "Diamètre [Stab:des] longitudinales",
    "Durchmesser der Stäbe": "Diamètre [Stab:des]",
    "Durchmesser der Wendel": "Diamètre de la spirale",
    "Durchmesser des Pfahls": "Diamètre [Pfahl:du]",
    "Durchmesser des Stabs": "Diamètre [Stab:du]",
    "Durchmesser des Verpresskörpers": "Diamètre du corps d’injection",
    "Ein Stahlrohr; der Mörtel darin zählt nicht":
        "[Rohr:Un] en acier ; [Mörtel:le] à l’intérieur ne compte pas",
    "Ein voller Stab aus Stahl": "[Stab:Un] pleine en acier",
    "Erddruckbeiwert": "Coefficient de [Erddruck:sg]",
    "Erdwiderstand": "[Erdwiderstand:Sg]",
    "Erdwiderstand dort, Bemessungswert": "[Erdwiderstand:Sg] à cet endroit, [Bemessungswert:sg]",
    "Erfüllungsgrad Bettungskraft": "[Erfüllungsgrad:Sg], réaction du sol",
    "Erfüllungsgrad Biegung im Pfahl": "[Erfüllungsgrad:Sg], [Biegung:sg] dans [Pfahl:le]",
    "Erfüllungsgrad Querkraft im Pfahl": "[Erfüllungsgrad:Sg], [Querkraft:sg] dans [Pfahl:le]",
    "Erfüllungsgrad {self.WORT}": "[Erfüllungsgrad:Sg] {self.WORT}",
    "Erfüllungsgrad äusserer Widerstand quer":
        "[Erfüllungsgrad:Sg], [Widerstand:sg] externe transversale",
    (
        "Es trägt nur das Tragglied, nach der Abrostung; der Mörtel zählt nicht – nach Vorgabe, "
        "nicht nachgeschlagen, wie beim inneren Widerstand."):
        (
            "Seul l’élément porteur porte, après déduction de [Abrostung:le] ; [Mörtel:le] ne "
            "compte pas – par défaut, non vérifié dans [Norm:le], comme pour [Widerstand:le] "
            "interne."),
    "Festigkeit": "[Widerstand:Sg]",
    "Folge": "Succession",
    "Fuss": "Pied",
    "Ganghöhe der Wendel": "Pas de la spirale",
    "Gelenk im Pfahl": "[Gelenk:Sg] dans [Pfahl:le]",
    "Gelenke am Kopf und im Pfahl": "[Gelenk:Pl] en tête et dans [Pfahl:le]",
    "H/y am Kopf, der sich frei dreht, mit E_s,k": "H/y en tête, libre de tourner, avec E_s,k",
    "H/y am Kopf, der sich nicht dreht – Steifigkeitsmatrix des Kopfs, mit E_s,k":
        "H/y en tête, qui ne tourne pas – matrice de [Steifigkeit:sg] de la tête, avec E_s,k",
    (
        "Hinten drückt der Boden aktiv nach, wo e_a positiv ist, sonst klafft ein Spalt; beide "
        "Drücke wirken auf {knapp_buch_breite_schmal} · D – nach Vorgabe, nicht nachgeschlagen. "
        "Das Buch nennt diese Breite für den passiven Druck vor einem schmalen Träger. So hebt "
        "sich undrainiert σ_v vorne und hinten auf, und p_E,k wächst nicht ohne Grenze mit der "
        "Tiefe."):
        (
            "À l’arrière, le sol pousse activement là où e_a est positif, sinon un vide s’ouvre ; "
            "les deux pressions agissent sur {knapp_buch_breite_schmal} · D – par défaut, non "
            "vérifié dans [Norm:le]. Le livre indique cette largeur pour la pression passive "
            "devant [Träger:un] étroite. Ainsi, en conditions non drainées, σ_v s’annule entre "
            "l’avant et l’arrière, et p_E,k ne croît pas sans limite avec la profondeur."),
    "Innerer Pfahlwiderstand": "[Widerstand:Sg] interne [Pfahl:du]",
    "Innerer Widerstand": "[Widerstand:Sg] interne",
    "Innerer Widerstand auf {was}": "[Widerstand:Sg] interne en {was}",
    "Innerer Widerstand auf {was}, Bemessungswert":
        "[Widerstand:Sg] interne en {was}, [Bemessungswert:sg]",
    "Innerer, Bemessungswert": "Interne, [Bemessungswert:sg]",
    "Kap. 12.5, Bild 12.4": "Kap. 12.5, fig. 12.4",
    "Kap. 12.5, Bild 12.5": "Kap. 12.5, fig. 12.5",
    "Kap. 12.8, Bild 12.9": "Kap. 12.8, fig. 12.9",
    (
        "Knicken ist nicht nachgewiesen. Ein schlanker Pfahl, der seitlich nicht oder nur schwach "
        "gebettet ist – in sehr weichem Boden, frei über dem Terrain –, kann knicken (SIA "
        "267:2013, 9.5.1.1)."):
        (
            "[Knicken:Le] n’est pas vérifié. [Pfahl:Un] élancé, pas ou peu tenu latéralement par "
            "le sol – dans un sol très mou, libre au-dessus du terrain –, peut flamber (SIA "
            "267:2013, 9.5.1.1)."),
    "Kopf": "Tête",
    "Kopplung am Kopf": "Couplage en tête",
    "Länge des Pfahls": "Longueur [Pfahl:du]",
    (
        "Längs und quer getrennt: die Normalkraft verstärkt die Biegung nicht. Wächst die Wirkung "
        "nicht im Mass der Last, etwa durch Effekte zweiter Ordnung, verlangt die Norm eine eigene"
        " Untersuchung (SIA 267:2013, 9.5.3.4.3) – hier nach Vorgabe, nicht nachgeschlagen, ohne "
        "sie."):
        (
            "Axial et transversal séparés : [Normalkraft:le] n’amplifie pas [Biegung:le]. Si "
            "l’effet ne croît pas en proportion de [Last:le], par exemple par des effets du second"
            " ordre, [Norm:le] exige une étude spécifique (SIA 267:2013, 9.5.3.4.3) – ici par "
            "défaut, non vérifié dans [Norm:le], sans elle."),
    "Längsfeder auf Druck": "Ressort axial en compression",
    "Längsfeder auf Zug": "Ressort axial en traction",
    "Längsfeder auf {was}": "Ressort axial en {was}",
    "M im Pfahl": "M dans [Pfahl:le]",
    "M/y am eingespannten Kopf – Steifigkeitsmatrix; negativ: das Moment hält gegen die Drehung":
        (
            "M/y en tête encastrée – matrice de [Steifigkeit:sg] ; négatif : [Moment:le] s’oppose "
            "à [Verdrehung:le]"),
    "M/θ am Kopf, der sich nicht verschiebt – Steifigkeitsmatrix, mit E_s,k":
        "M/θ en tête, non déplacée – matrice de [Steifigkeit:sg], avec E_s,k",
    "Mantel": "Fût",
    "Mantelreibung": "[Mantelreibung:Sg]",
    "Mikropfahl": "[Mikropfahl:Sg]",
    "Mikropfahl: ein Tragglied aus Stahl im Verpresskörper":
        "[Mikropfahl:Sg] : un élément porteur en acier dans le corps d’injection",
    "Moment am Kopf": "[Moment:Sg] en tête",
    "Moment dort, als Betrag": "[Moment:Sg] à cet endroit, en valeur absolue",
    "N/w am Kopf, mit E_s,k; der Fuss trägt mit, wo er trägt":
        "N/w en tête, avec E_s,k ; le pied contribue là où il porte",
    (
        "Nach Vorgabe, nicht nachgeschlagen: A_v = 2 · A / π für Rohr und Vollstab – die Norm "
        "verlangt die Fläche, die in Richtung der Querkraft trägt; in dünnen Ringen mit gleich "
        "grossem Schubfluss trägt der Kreis mindestens so viel. Dazu f_yd nach SIA 262 statt f_y /"
        " γ_M1 nach SIA 263, wie längs."):
        (
            "Par défaut, non vérifié dans [Norm:le] : A_v = 2 · A / π pour [Rohr:le] et [Stab:le] "
            "pleine – [Norm:le] exige l’aire qui porte dans la direction [Querkraft:du] ; dans des"
            " anneaux minces à [Schubfluss:sg] égal, le cercle porte au moins autant. En outre, "
            "f_yd selon SIA 262 au lieu de f_y / γ_M1 selon SIA 263, comme en direction axiale."),
    (
        "Nach Vorgabe, nicht nachgeschlagen: gezogen ist die halbe Bewehrung, die Stäbe "
        "gleichmässig auf dem Kreis; b_w ist die Sehne auf der Höhe des Druckgurts; die Wendel ist"
        " aus dem Stahl der Längsbewehrung; α_min = 30° auch unter Druck. Die Querkraft zählt in "
        "jeder Tiefe, auch dort, wo SIA 262:2025, 4.3.3.4.1, nahe dem Kopf die im Abstand z · cot "
        "α gelten liesse."):
        (
            "Par défaut, non vérifié dans [Norm:le] : la moitié de [Bewehrung:le] est tendue, "
            "[Stab:les] réparties uniformément sur le cercle ; b_w est la corde à la hauteur de la"
            " membrure comprimée ; la spirale est faite de l’acier de [Längsbewehrung:le] ; α_min "
            "= 30° aussi en compression. [Querkraft:Le] compte à chaque profondeur, même là où SIA"
            " 262:2025, 4.3.3.4.1, permettrait près de la tête de prendre celui à la distance z · "
            "cot α."),
    "Neigung der Druckdiagonalen": "Inclinaison [Druckdiagonale:des]",
    (
        "Neigung der Druckdiagonalen{wo}: ganzgradig zwischen {von}° und {bis}° die mit dem "
        "grössten Widerstand"):
        (
            "Inclinaison [Druckdiagonale:des]{wo} : en degrés entiers entre {von}° et {bis}°, "
            "celle qui donne [Widerstand:le] la plus grande"),
    "Normalkraft am Pfahlkopf, Druck positiv, Zug negativ":
        "[Normalkraft:Sg] en tête [Pfahl:du], compression positive, traction négative",
    "Quer": "Transversal",
    "Querfeder, Kopf eingespannt": "Ressort transversal, tête encastrée",
    "Querfeder, Kopf frei drehbar": "Ressort transversal, tête libre de tourner",
    "Querkraft am Kopf": "[Querkraft:Sg] en tête",
    "Querkraft am Pfahlkopf": "[Querkraft:Sg] en tête [Pfahl:du]",
    "Querkraft dort, als Betrag": "[Querkraft:Sg] à cet endroit, en valeur absolue",
    "Querkraft im Pfahl": "[Querkraft:Sg] dans [Pfahl:le]",
    "Querkraftwiderstand des Pfahls": "[Querkraftwiderstand:Sg] [Pfahl:du]",
    "Querkraftwiderstand{wo}": "[Querkraftwiderstand:Sg]{wo}",
    "R_a,k aus den Schichten gerechnet": "R_a,k calculé à partir des couches",
    "R_a,k aus den Schichten, die Werte durch vergleichbare Erfahrung belegt":
        "R_a,k à partir des couches, les valeurs étayées par une expérience comparable",
    "R_a,k eingegeben: der kleinste Wert der dynamischen Versuche":
        "R_a,k saisi : la plus petite valeur des essais dynamiques",
    "R_a,k eingegeben: der kleinste Wert der statischen Versuche":
        "R_a,k saisi : la plus petite valeur des essais statiques",
    (
        "R_a,k kommt aus einem Versuch: der Fuss zählt mit seiner Feder mit – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "R_a,k provient d’un essai : le pied est pris en compte avec son ressort – par défaut,"
            " non vérifié dans [Norm:le]."),
    "Raumlast": "[Raumlast:Sg]",
    "Raumlast der #": "[Raumlast:Sg] de #",
    "Rohr": "[Rohr:Sg]",
    (
        "Schicht {i}: K = {K:.2f} liegt über K_0 ≈ 1 − sin φ'_k = {K_0:.2f} "
        "({buch.KAP_RUHEDRUCK}). An einem Bohrpfahl erreicht K nach dem Buch höchstens etwa K_0, "
        "und K_0 wächst mit der Vorbelastung ({buch.KAP_MANTEL})."):
        (
            "Couche {i} : K = {K:.2f} dépasse K_0 ≈ 1 − sin φ'_k = {K_0:.2f} "
            "({buch.KAP_RUHEDRUCK}). Selon le livre, K atteint au plus environ K_0 sur "
            "[Bohrpfahl:un], et K_0 croît avec la préconsolidation ({buch.KAP_MANTEL})."),
    (
        "Schicht {schichten}: die Mantelreibung ist null eingegeben, der Mantel trägt dort nicht –"
        " auch längs keine Feder. Cassan zählt nur die Schicht, in der der Pfahl trägt "
        "({kapitel})."):
        (
            "Couche {schichten} : [Mantelreibung:le] est saisi nul, le fût n’y porte pas – pas de "
            "ressort axial non plus. Cassan ne compte que la couche dans laquelle [Pfahl:le] porte"
            " ({kapitel})."),
    "Spannung im Stahl auf {was}, als Betrag":
        "[Spannung:Sg] dans l’acier en {was}, en valeur absolue",
    "Spitzendruck": "[Spitzendruck:Sg]",
    "Spitzendruck, charakteristisch": "[Spitzendruck:Sg], caractéristique",
    "Steifigkeit": "[Steifigkeit:Sg]",
    "Tiefe des Grundwassers": "Profondeur de [Grundwasser:le]",
    "Tiefe des Kopfs": "Profondeur de la tête",
    "Tiefe des Pfahlkopfs unter Terrain": "Profondeur de la tête [Pfahl:du] sous le terrain",
    "Tiefe unter Terrain, bis zu der die Bettung quer von null an wächst":
        "Profondeur sous le terrain jusqu’à laquelle [Bettung:le] transversal croît depuis zéro",
    "Tiefen": "Profondeurs",
    "Umrechnungsfaktor": "Facteur de conversion",
    "Umrechnungsfaktor des inneren Widerstands": "Facteur de conversion de [Widerstand:le] interne",
    (
        "Umrechnungsfaktor des inneren Widerstands, in der Regel höchstens {ETA_I_REGEL:.1f}, mit "
        "verlässlicher Prüfung der Integrität bis {ETA_I_HOECHSTENS:.1f} (SIA 267:2013, 9.5.2.4.4,"
        " 9.5.2.4.9)"):
        (
            "Facteur de conversion de [Widerstand:le] interne, en règle générale au plus "
            "{ETA_I_REGEL:.1f}, avec un contrôle fiable de l’intégrité jusqu’à "
            "{ETA_I_HOECHSTENS:.1f} (SIA 267:2013, 9.5.2.4.4, 9.5.2.4.9)"),
    "Umrechnungsfaktor des äusseren Widerstands":
        "Facteur de conversion de [Widerstand:le] externe",
    "Umrechnungsfaktor des äusseren Widerstands quer":
        "Facteur de conversion de [Widerstand:le] externe transversale",
    (
        "Umrechnungsfaktor des äusseren Widerstands, höchstens {berechnung} aus einer Berechnung, "
        "{erfahrung} aus Erfahrung oder einem dynamischen Versuch, {statisch} aus einem statischen"
        " Versuch (SIA 267:2013, 9.5.2.2.5); kleiner, wo die Zuverlässigkeit nicht hoch ist "
        "(9.5.2.2.6)"):
        (
            "Facteur de conversion de [Widerstand:le] externe, au plus {berechnung} d’après "
            "[Berechnung:un], {erfahrung} d’après l’expérience ou un essai dynamique, {statisch} "
            "d’après un essai statique (SIA 267:2013, 9.5.2.2.5) ; plus petit là où la fiabilité "
            "n’est pas élevée (9.5.2.2.6)"),
    (
        "Umrechnungsfaktor quer: R_tr,k wird immer gerechnet, also höchstens "
        "{_eta_grundlage_berechnung} (SIA 267:2013, 9.5.2.3.2, 9.5.2.2.5)"):
        (
            "Facteur de conversion transversal : R_tr,k est toujours calculé, donc au plus "
            "{_eta_grundlage_berechnung} (SIA 267:2013, 9.5.2.3.2, 9.5.2.2.5)"),
    (
        "Undrainiert ohne die Überlagerung am Fuss: sie hebt sich etwa mit dem Gewicht des Pfahls "
        "auf, das auch nicht in der Einwirkung steht – nach Vorgabe, nicht nachgeschlagen."):
        (
            "En conditions non drainées, sans le poids des terres sus-jacentes au pied : il se "
            "compense à peu près avec le poids [Pfahl:du], qui ne figure pas non plus dans "
            "[Einwirkung:le] – par défaut, non vérifié dans [Norm:le]."),
    "V im Pfahl": "V dans [Pfahl:le]",
    "Verformungsmodul": "Module de [Verformung:sg]",
    (
        "Verformungsmodul: am Mantel die Feder {knapp_buch_cassan_mantel}·E_s,k, am Fuss "
        "{knapp_buch_cassan_fuss}·E_s,k (Cassan, {buch.KAP_FEDERN}), quer k_s = E_s,k/D (SIA "
        "267:2013, 9.5.4.5, (53)); in der Tragsicherheit E_s,k/{GAMMA_E:.1f} ({GAMMA_E_REFERENZ})"):
        (
            "Module de [Verformung:sg] : sur le fût le ressort {knapp_buch_cassan_mantel}·E_s,k, "
            "au pied {knapp_buch_cassan_fuss}·E_s,k (Cassan, {buch.KAP_FEDERN}), transversalement "
            "k_s = E_s,k/D (SIA 267:2013, 9.5.4.5, (53)) ; pour [Tragsicherheit:le] "
            "E_s,k/{GAMMA_E:.1f} ({GAMMA_E_REFERENZ})"),
    "Verpresskörper": "Corps d’injection",
    "Vollstab": "[Stab:Sg] pleine",
    "Wanddicke des Rohrs": "Épaisseur de [Wand:sg] [Rohr:du]",
    "Wandreibung": "Frottement d’interface",
    "Widerstand auf Druck": "[Widerstand:Sg] en compression",
    "Widerstand auf Zug": "[Widerstand:Sg] en traction",
    "Widerstandsbeiwert auf Druck": "[Widerstandsbeiwert:Sg] en compression",
    "Widerstandsbeiwert auf Zug": "[Widerstandsbeiwert:Sg] en traction",
    "Widerstände": "[Widerstand:Pl]",
    (
        "Wie die Bettung nahe dem Terrain abnimmt, sagt die Norm nicht; hier linear von null am "
        "Terrain bis zum vollen Wert in t_red – nach Vorgabe, nicht nachgeschlagen. An der "
        "Oberfläche stützt der Boden nicht ({buch.KAP_QUER})."):
        (
            "[Norm:Le] ne dit pas comment [Bettung:le] diminue près du terrain ; ici, linéaire de "
            "zéro au terrain jusqu’à la pleine valeur en t_red – par défaut, non vérifié dans "
            "[Norm:le]. À la surface, le sol ne retient pas [Pfahl:le] ({buch.KAP_QUER})."),
    "Z/w am Kopf, mit E_s,k; nur der Mantel": "Z/w en tête, avec E_s,k ; fût seulement",
    "Z_Ed = −N_Ed ≤ R_a,d,Z (nur der Mantel) und ≤ R_i,d,Z (nur der Stahl)":
        "Z_Ed = −N_Ed ≤ R_a,d,Z (fût seulement) et ≤ R_i,d,Z (acier seulement)",
    "Zahl der Längsstäbe": "Nombre de [Stab:pl] longitudinales",
    "Zahl der Stäbe": "Nombre de [Stab:pl]",
    "Zugkraft am Kopf": "[Zugkraft:Sg] en tête",
    "Zuschlag für die Korrosion statt weiteren Schutzes":
        "Supplément pour la corrosion au lieu d’une autre protection",
    "\\text{{Druck}}\\ [\\mathrm{{kN}}]": "\\text{{Compression}}\\ [\\mathrm{{kN}}]",
    (
        "ab Oberkante Terrain bis zum höchsten Grundwasserspiegel; darunter zählt in den Schichten"
        " γ − γ_w"):
        (
            "depuis la surface du terrain jusqu’[Grundwasserspiegel:au] le plus haut ; en dessous,"
            " γ − γ_w compte dans les couches"),
    (
        "ab Oberkante Terrain nach unten: der Kopf in t_K, der Fuss in t_K + L, das Grundwasser in"
        " t_w"):
        (
            "depuis la surface du terrain vers le bas : la tête à t_K, le pied à t_K + L, "
            "[Grundwasser:le] à t_w"),
    "am Bohrpfahl etwa 0.6 in weichem, 0.9 in steifem Ton":
        "sur [Bohrpfahl:un] environ 0.6 dans l’argile molle, 0.9 dans l’argile raide",
    "an einem Bohrpfahl höchstens etwa K₀ = 1 − sin φ'_k":
        "sur [Bohrpfahl:un] au plus environ K₀ = 1 − sin φ'_k",
    "an ihm tragen Mantel und Fuss": "le fût et le pied y portent",
    "aus der Grundlage": "d’après la base",
    "darüber trägt der Boden nur als Auflast": "au-dessus, le sol n’agit que comme [Auflast:sg]",
    "der Grenzwert {fuer}": "la valeur limite {fuer}",
    "der kleinste gemessene Wert": "la plus petite valeur mesurée",
    "die grösste längs des Pfahls; in der Regel höchstens 0.40 m, am Kopf 0.10 bis 0.15 m":
        (
            "le plus grand le long [Pfahl:du] ; en règle générale au plus 0.40 m, en tête 0.10 à "
            "0.15 m"),
    (
        "drainiert (c·N_c + σ'_v·N_q)·X ({buch.KAP_SPITZE}), undrainiert s_u·N_c mit N_c ≤ "
        "{knapp_max_buch_nc_werte} ({buch.KAP_SPITZE_UNDRAINIERT}); örtliches Abscheren mit "
        "{_ABSCHEREN} von φ'_k und c'_k ({buch.KAP_ABSCHEREN})"):
        (
            "drainé (c·N_c + σ'_v·N_q)·X ({buch.KAP_SPITZE}), non drainé s_u·N_c avec N_c ≤ "
            "{knapp_max_buch_nc_werte} ({buch.KAP_SPITZE_UNDRAINIERT}) ; [Schub:sg] local avec "
            "{_ABSCHEREN} de φ'_k et c'_k ({buch.KAP_ABSCHEREN})"),
    "dynamischer Versuch": "essai dynamique",
    "eine Flüssigkeit aus den Materialien; γ_w ist ihre Raumlast, beim Wasser {_wasser}":
        "[Flüssigkeit:un] parmi [Material:les] ; γ_w est sa [Raumlast:sg], pour l’eau {_wasser}",
    "eine Raumlast über und unter dem Wasser; darunter zählt γ − γ_w":
        "[Raumlast:un] au-dessus et au-dessous de l’eau ; en dessous, γ − γ_w compte",
    "es trägt nur das Tragglied aus Stahl, aussen um die Abrostung Δt verkleinert":
        "seul l’élément porteur en acier porte, diminué à l’extérieur de [Abrostung:le] Δt",
    (
        "frei drehbar: ein Moment am Kopf ist Einwirkung; eingespannt, etwa in einer steifen "
        "Pfahlkopfplatte: der Kopf dreht sich nicht, das Moment dort ist Reaktion"):
        (
            "libre de tourner : [Moment:un] en tête est [Einwirkung:un] ; encastrée, par exemple "
            "dans une semelle rigide sur [Pfahl:pl] : la tête ne tourne pas, [Moment:le] y est une"
            " réaction"),
    (
        "für die Federn: am Mantel {knapp_buch_cassan_mantel}·E, am Fuss "
        "{knapp_buch_cassan_fuss}·E (Cassan, Kap. 12.8), quer E/D (SIA 267:2013, (53))"):
        (
            "pour les ressorts : sur le fût {knapp_buch_cassan_mantel}·E, au pied "
            "{knapp_buch_cassan_fuss}·E (Cassan, Kap. 12.8), transversalement E/D (SIA 267:2013, "
            "(53))"),
    "höchstens {Grundlage.BERECHNUNG.eta_grenze:.1f}: R_tr,k wird immer gerechnet":
        "au plus {Grundlage.BERECHNUNG.eta_grenze:.1f} : R_tr,k est toujours calculé",
    "höchstens {grenze:.1f} {fuer}": "au plus {grenze:.1f} {fuer}",
    (
        "in der Regel höchstens {ETA_I_REGEL}, mit verlässlicher Prüfung der Integrität bis "
        "{ETA_I_HOECHSTENS}"):
        (
            "en règle générale au plus {ETA_I_REGEL}, avec un contrôle fiable de l’intégrité "
            "jusqu’à {ETA_I_HOECHSTENS}"),
    (
        "in jeder Tiefe |M| ≤ η_i·M_Rd(N/η_i), mit der Normalkraft dort; im Bohrpfahl um die "
        "Längszugkraft aus der Querkraft vermindert, F_tVd = |V|·cot α (SIA 262:2025, 4.3.3.4.11)"):
        (
            "à chaque profondeur |M| ≤ η_i·M_Rd(N/η_i), avec [Normalkraft:le] à cet endroit ; dans"
            " [Bohrpfahl:le], réduit de [Zugkraft:le] longitudinale due à [Querkraft:le], F_tVd = "
            "|V|·cot α (SIA 262:2025, 4.3.3.4.11)"),
    (
        "in keiner Tiefe darf die Bettungskraft der Verläufe den Erdwiderstand p_E,d = "
        "η_a,tr·p_E,k/{GAMMA_M_QUER:.1f} übersteigen (SIA 267:2013, 9.5.4.5)"):
        (
            "à aucune profondeur, la réaction du sol des profils ne doit dépasser "
            "[Erdwiderstand:le] p_E,d = η_a,tr·p_E,k/{GAMMA_M_QUER:.1f} (SIA 267:2013, 9.5.4.5)"),
    "innerer Widerstand": "[Widerstand:sg] interne",
    "q_b,k aus der Schicht am Fuss (Kap. 12.5)": "q_b,k d’après la couche au pied (Kap. 12.5)",
    "q_b,k eingegeben, etwa aus dem geotechnischen Bericht":
        "q_b,k saisi, par exemple d’après [Bericht:le] géotechnique",
    (
        "q_s,k = K·σ'_v·tan δ, mit δ = k_δ·φ'_k; rau δ ≈ φ'_k, K an einem Bohrpfahl höchstens etwa"
        " K₀ = 1 − sin φ'_k ({buch.KAP_MANTEL})"):
        (
            "q_s,k = K·σ'_v·tan δ, avec δ = k_δ·φ'_k ; rugueux δ ≈ φ'_k, K sur [Bohrpfahl:un] au "
            "plus environ K₀ = 1 − sin φ'_k ({buch.KAP_MANTEL})"),
    "q_s,k eingegeben, etwa aus dem geotechnischen Bericht":
        "q_s,k saisi, par exemple d’après [Bericht:le] géotechnique",
    "statischer Versuch": "essai statique",
    "trägt nicht": "ne porte pas",
    "vergleichbare Erfahrung": "expérience comparable",
    "verrohrt aussen an der Verrohrung, unverrohrt der des Bohrwerkzeugs":
        "tubé, à l’extérieur du tubage ; non tubé, celui de l’outil de forage",
    "vom Terrain an nach unten; unter dem Fuss muss noch Boden sein":
        "depuis le terrain vers le bas ; sous le pied, il doit encore y avoir du sol",
    "zählt am Fuss und im Erdwiderstand quer":
        "compte au pied et dans [Erdwiderstand:le] transversale",
    (
        "{GAMMA_M_QUER:.1f}, der kleinste Wert der Norm ({GAMMA_M_QUER_REFERENZ}) – fest, keine "
        "Eingabe"):
        (
            "{GAMMA_M_QUER:.1f}, la plus petite valeur de [Norm:le] ({GAMMA_M_QUER_REFERENZ}) – "
            "fixe, [Eingabe:aucun]"),
    "{druck:.1f} auf Druck, {zug:.1f} auf Zug (SIA 267:2013, 9.5.2.2.4) – fest, keine Eingabe":
        (
            "{druck:.1f} en compression, {zug:.1f} en traction (SIA 267:2013, 9.5.2.2.4) – fixe, "
            "[Eingabe:aucun]"),
    (
        "{k.name}: der Kopf ist eingespannt – M_Ed = {m:.1f} kNm zählt nicht, das Moment am Kopf "
        "ist die Reaktion."):
        (
            "{k.name} : la tête est encastrée – M_Ed = {m:.1f} kNm ne compte pas, [Moment:le] en "
            "tête est la réaction."),
    (
        "|H_Ed| ≤ R_tr,d, dazu in jeder Tiefe die Bettungskraft ≤ p_E,d; ein Moment ohne Querkraft"
        " prüft nur die Bettungskraft"):
        (
            "|H_Ed| ≤ R_tr,d, et à chaque profondeur la réaction du sol ≤ p_E,d ; [Moment:un] sans"
            " [Querkraft:sg] ne vérifie que la réaction du sol"),
    "Äusserer Pfahlwiderstand": "[Widerstand:Sg] externe [Pfahl:du]",
    "Äusserer Pfahlwiderstand quer": "[Widerstand:Sg] externe transversale [Pfahl:du]",
    "Äusserer Widerstand": "[Widerstand:Sg] externe",
    "Äusserer Widerstand auf Druck": "[Widerstand:Sg] externe en compression",
    "Äusserer Widerstand auf Druck, Bemessungswert":
        "[Widerstand:Sg] externe en compression, [Bemessungswert:sg]",
    "Äusserer Widerstand auf Druck, aus dem Versuch":
        "[Widerstand:Sg] externe en compression, d’après l’essai",
    "Äusserer Widerstand auf Zug": "[Widerstand:Sg] externe en traction",
    "Äusserer Widerstand auf Zug, Bemessungswert":
        "[Widerstand:Sg] externe en traction, [Bemessungswert:sg]",
    "Äusserer Widerstand auf Zug, aus dem Versuch":
        "[Widerstand:Sg] externe en traction, d’après l’essai",
    "Äusserer Widerstand quer": "[Widerstand:Sg] externe transversale",
    "Äusserer Widerstand quer, Bemessungswert":
        "[Widerstand:Sg] externe transversale, [Bemessungswert:sg]",
    "Äusserer, Bemessungswert": "Externe, [Bemessungswert:sg]",
    "Äusserer, charakteristisch": "Externe, caractéristique",
    "Örtliches Abscheren: 2/3 von φ'_k und c'_k (Kap. 9.2.7, 12.5)":
        "[Schub:Sg] local : 2/3 de φ'_k et c'_k (Kap. 9.2.7, 12.5)",
    "Überdeckung der Wendel": "[Betonüberdeckung:Sg] de la spirale",
    "äusserer Widerstand": "[Widerstand:sg] externe",
    "örtlich": "local",
    (
        "γ_E = {knapp_gamma_e} ist der kleinste Wert, den die Norm zulässt; sie verlangt ihn "
        "objektbezogen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "γ_E = {knapp_gamma_e} est la plus petite valeur admise par [Norm:le] ; elle exige de "
            "la fixer au cas par cas – par défaut, non vérifié dans [Norm:le]."),
    (
        "γ_M,a = {knapp_gamma_m_quer} ist quer in der Regel der kleinste Wert; die Norm will den "
        "Bemessungswert je Objekt bestimmt haben. Die Bettungskraft steht mit denselben Beiwerten "
        "gegen den Erdwiderstand – beides nach Vorgabe, nicht nachgeschlagen."):
        (
            "γ_M,a = {knapp_gamma_m_quer} est, transversalement, en règle générale la plus petite "
            "valeur ; [Norm:le] demande de déterminer [Bemessungswert:le] au cas par cas. La "
            "réaction du sol est comparée à [Erdwiderstand:le] avec les mêmes coefficients – les "
            "deux par défaut, non vérifiés dans [Norm:le]."),
    "η_a ist der Grenzwert der Grundlage.": "η_a est la valeur limite de la base.",
    "η_a ist der Grenzwert für «{self.pfahl.grundlage.beschriftung}». {GRENZWERT_GILT}":
        "η_a est la valeur limite pour « {self.pfahl.grundlage.beschriftung} ». {GRENZWERT_GILT}",
    "η_a von Hand, höchstens der Grenzwert der Grundlage.":
        "η_a saisi à la main, au plus la valeur limite de la base.",
    (
        "η_i über {ETA_I_REGEL:g} setzt eine verlässliche Prüfung der Integrität des ganzen Pfahls"
        " voraus (SIA 267:2013, 9.5.2.4.9)."):
        (
            "η_i supérieur à {ETA_I_REGEL:g} suppose un contrôle fiable de l’intégrité de tout "
            "[Pfahl:le] (SIA 267:2013, 9.5.2.4.9)."),
    "Adhäsion in der #, als Teil von s_u,k": "Adhésion dans #, comme part de s_u,k",
    (
        "Der Grenzwert gilt, wenn R_a,k sehr zuverlässig bestimmt ist; sonst ist η_a kleiner (SIA "
        "267:2013, 9.5.2.2.6)."):
        (
            "La valeur limite s’applique si R_a,k est déterminée de façon très fiable ; sinon, η_a"
            " est plus petit (SIA 267:2013, 9.5.2.2.6)."),
    (
        "Der Mantel reicht vom Kopf in {fest_oben} m bis zum Fuss in {fest_unten} m unter Terrain;"
        " je Schicht ein Stück, am Grundwasserspiegel geteilt. Über dem Kopf trägt der Boden nur "
        "als Auflast."):
        (
            "Le fût s’étend de la tête à {fest_oben} m jusqu’au pied à {fest_unten} m sous le "
            "terrain ; un tronçon par couche, divisé [Grundwasserspiegel:au]. Au-dessus de la "
            "tête, le sol n’agit que comme [Auflast:sg]."),
    "Erddruckbeiwert am Mantel in der #": "Coefficient de [Erddruck:sg] sur le fût dans #",
    (
        "Erdwiderstand p_E,k: vorne passiv, hinten aktiv, nach Rankine ohne Reibung am Pfahl – "
        "drainiert mit φ'_k und c'_k ({buch.KAP_ERDDRUCK}), undrainiert mit s_u,k "
        "({buch.KAP_ERDDRUCK_UNDRAINIERT}) –, beides auf der Breite {knapp_buch_breite_schmal}·D "
        "({buch.KAP_SCHMAL})"):
        (
            "[Erdwiderstand:Sg] p_E,k : passive à l’avant, active à l’arrière, selon Rankine sans "
            "frottement sur [Pfahl:le] – drainée avec φ'_k et c'_k ({buch.KAP_ERDDRUCK}), non "
            "drainée avec s_u,k ({buch.KAP_ERDDRUCK_UNDRAINIERT}) –, les deux sur la largeur "
            "{knapp_buch_breite_schmal}·D ({buch.KAP_SCHMAL})"),
    "Kohäsion der #, charakteristisch": "[Kohäsion:Sg] de #, caractéristique",
    "Mantelreibung in der #, charakteristisch": "[Mantelreibung:Sg] dans #, caractéristique",
    (
        "Moment am frei drehbaren Kopf, positiv, wenn es dreht wie H_Ed über dem Kopf; am "
        "eingespannten Kopf ist das Moment Reaktion"):
        (
            "[Moment:Sg] à la tête libre de tourner, positif s’il tourne comme H_Ed au-dessus de "
            "la tête ; à la tête encastrée, [Moment:le] est une réaction"),
    (
        "Quer belastet biegt sich der Pfahl: in jeder Tiefe wirken ein Moment und eine Querkraft, "
        "so wie die Steifigkeit sie gerechnet hat. Der Querschnitt muss beide tragen – das Moment "
        "zusammen mit der Normalkraft in derselben Tiefe, die Querkraft im Beton mit der Wendel "
        "oder im Stahl des Tragglieds. Beide Widerstände mindert η_i, wie längs."):
        (
            "Chargé transversalement, [Pfahl:le] fléchit : à chaque profondeur agissent "
            "[Moment:un] et [Querkraft:un], tels que [Steifigkeit:le] les a calculés. "
            "[Querschnitt:Le] doit reprendre les deux – [Moment:le] avec [Normalkraft:le] à la "
            "même profondeur, [Querkraft:le] dans [Beton:le] avec la spirale ou dans l’acier de "
            "l’élément porteur. η_i réduit les deux [Widerstand:pl], comme dans le sens "
            "longitudinal."),
    "Reibungswinkel Pfahl–Boden in der #, als Teil von φ'_k":
        "Frottement [Pfahl:sg]–sol dans #, comme part de φ'_k",
    "Reibungswinkel der #, charakteristisch": "[Reibungswinkel:Sg] de #, caractéristique",
    "Setzung des Kopfs unter 1 MN {was}": "[Setzung:Sg] de la tête sous 1 MN {was}",
    "Undrainierte Scherfestigkeit der #, charakteristisch":
        "[Scherfestigkeit:Sg] non drainée de #, caractéristique",
    "Verformungsmodul der #, charakteristisch": "Module de [Verformung:sg] de #, caractéristique",
    (
        "Widerstand quer: der kleinste Bruch – der ganze Pfahl gedreht oder verschoben, oder ein "
        "Gelenk, wo das Moment den Biegewiderstand erreicht (SIA 267:2013, 9.4.4.2.2); der "
        "Biegewiderstand mit f_ck und f_yk, mal η_i"):
        (
            "[Widerstand:Sg] transversale : [Bruch:le] la plus faible – [Pfahl:le] entier tourné "
            "ou déplacé, ou [Gelenk:un] là où [Moment:le] atteint [Biegewiderstand:le] (SIA "
            "267:2013, 9.4.4.2.2) ; [Biegewiderstand:le] avec f_ck et f_yk, multipliée par η_i"),
    (
        "beim Bohrpfahl verrohrt aussen an der Verrohrung, unverrohrt der des Bohrwerkzeugs (SIA "
        "267:2013, 9.5.2.4.7); beim Mikropfahl der des Verpresskörpers"):
        (
            "pour [Bohrpfahl:un], tubé : à l’extérieur du tubage ; non tubé : celui de l’outil de "
            "forage (SIA 267:2013, 9.5.2.4.7) ; pour [Mikropfahl:un], celui du corps d’injection"),
    (
        "bis in diese Tiefe unter Terrain wächst die Bettung quer linear von null an – die Norm "
        "verlangt nur, sie nahe der Oberfläche abzumindern (SIA 267:2013, 9.5.4.5)"):
        (
            "jusqu’à cette profondeur sous le terrain, [Bettung:le] transversal croît linéairement"
            " depuis zéro – [Norm:le] exige seulement de le réduire près de la surface (SIA "
            "267:2013, 9.5.4.5)"),
    (
        "mindestens 60 mm verrohrt, 60 mm unverrohrt in Fels oder hartem Boden, 75 mm unverrohrt "
        "in weichem Boden (SIA 267:2013, 9.6.3.2.6)"):
        (
            "au moins 60 mm tubé, 60 mm non tubé dans le rocher ou un sol dur, 75 mm non tubé dans"
            " un sol meuble (SIA 267:2013, 9.6.3.2.6)"),
    (
        "q_s,k, etwa aus dem geotechnischen Bericht; eine Schicht, die nicht trägt, mit null – sie"
        " hat dann auch längs keine Feder"):
        (
            "q_s,k, par exemple d’après [Bericht:le] géotechnique ; une couche qui ne porte pas, "
            "avec zéro – elle n’a alors pas non plus de ressort dans le sens longitudinal"),
    "|H_Ed| = {H_Ed} kN {zeichen} R_tr,d = {R_trd} kN ({bruch}).":
        "|H_Ed| = {H_Ed} kN {zeichen} R_tr,d = {R_trd} kN ({bruch}).",
    "Drehung des ganzen Pfahls": "[Verdrehung:Sg] de tout [Pfahl:le]",
    "Gelenk am Kopf, darunter Drehung": "[Gelenk:Sg] en tête, [Verdrehung:sg] en dessous",
    "Verschiebung des ganzen Pfahls": "[Verschiebung:Sg] de tout [Pfahl:le]",
    "für «{grundlage}»": "pour « {grundlage} »",
    "q_s,k = α·s_u,k; {adhaesion} ({kapitel})": "q_s,k = α·s_u,k ; {adhaesion} ({kapitel})",
    "Pfahl: {name}": "[Pfahl:Sg] : {name}",
}
