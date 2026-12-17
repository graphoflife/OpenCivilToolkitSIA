# Die Sätze aus opencivil/pfahl/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abminderung bis": "Riduzione fino a",
    "Abrostung aussen": "[Abrostung:Sg] esterna",
    "Adhäsion": "Adesione",
    "Allgemeines Abscheren: φ'_k und c'_k": "[Schub:Sg] generale: φ'_k e c'_k",
    "Angaben zum Pfahl": "Dati [Pfahl:del]",
    "Aussendurchmesser des Rohrs": "Diametro esterno [Rohr:del]",
    "Bemessungswert": "[Bemessungswert:Sg]",
    "Berechnung": "[Berechnung:Sg]",
    "Bettungskraft am Pfahl": "Reazione del terreno [Pfahl:sul]",
    "Bettungskraft dort, aus den Verläufen mit E_s,d":
        "Reazione del terreno in quel punto, dai profili con E_s,d",
    "Biegewiderstand dort": "[Biegewiderstand:Sg] in quel punto",
    "Biegung im Pfahl": "[Biegung:Sg] [Pfahl:nel]",
    "Bohrpfahl": "[Bohrpfahl:Sg]",
    "Bohrpfahl aus Stahlbeton, längs bewehrt":
        "[Bohrpfahl:Sg] in [Stahlbeton:sg], armato longitudinalmente",
    (
        "Bohrpfahl: Fachwerk mit z = {HEBELARM:.1f}·d, die Wendel zu {round_wendel} % von Bügeln "
        "(SIA 262:2025, 4.3.3.4.4), α {ALPHA_MIN}° bis {ALPHA_MAX}°, unter Zug ab {ALPHA_ZUG}°; "
        "Mikropfahl: A_v·f_yd/√3 mit A_v = 2·A/π (SIA 263:2013, 5.1.4.1) – beides mal η_i"):
        (
            "[Bohrpfahl:Sg]: [Fachwerk:sg] con z = {HEBELARM:.1f}·d, la spirale contata al "
            "{round_wendel} % come [Bügel:pl] (SIA 262:2025, 4.3.3.4.4), α da {ALPHA_MIN}° a "
            "{ALPHA_MAX}°, in trazione da {ALPHA_ZUG}°; [Mikropfahl:sg]: A_v·f_yd/√3 con A_v = "
            "2·A/π (SIA 263:2013, 5.1.4.1) – entrambi moltiplicati per η_i"),
    "Bruch": "[Bruch:Sg]",
    (
        "Cassans Federn gelten für Bohrpfähle; der Mikropfahl rechnet mit denselben – nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "Le molle di Cassan valgono per [Bohrpfahl:i]; [Mikropfahl:il] usa le stesse – per "
            "impostazione, non verificato [Norm:nel]."),
    (
        "Das Buch sieht danach keine weitere Sicherheit am Spitzendruck vor; hier gelten η_a und "
        "γ_M,a der Norm trotzdem. X wird mit φ'_k abgelesen, nicht mit 2/3 davon – beides nach "
        "Vorgabe, nicht nachgeschlagen."):
        (
            "Il libro non prevede poi alcuna ulteriore sicurezza [Spitzendruck:sul]; qui valgono "
            "comunque η_a e γ_M,a [Norm:del]. X viene letto con φ'_k, non con i suoi 2/3 – "
            "entrambi per impostazione, non verificati [Norm:nel]."),
    (
        "Das Tragglied rechnet als Stahl nach SIA 262, mit dessen γ_s – nach Vorgabe, nicht "
        "nachgeschlagen; SIA 263 für Baustahl ist nicht eingearbeitet."):
        (
            "L’elemento portante è calcolato come acciaio secondo SIA 262, con il suo γ_s – per "
            "impostazione, non verificato [Norm:nel]; la SIA 263 per [Baustahl:il] non è "
            "implementata."),
    (
        "Der Beton ungerissen und ohne die Bewehrung, mit E_cm – nach Vorgabe, nicht "
        "nachgeschlagen. Gerissen ist der Pfahl weicher: die Verschiebungen werden grösser, die "
        "Momente etwas kleiner."):
        (
            "[Beton:Il] non fessurato e senza [Bewehrung:il], con E_cm – per impostazione, non "
            "verificato [Norm:nel]. Fessurato, [Pfahl:il] è più cedevole: [Verschiebung:i] "
            "aumentano, [Moment:i] diminuiscono leggermente."),
    (
        "Der Boden gibt hier nach: die elastische Rechnung unterschätzt Verschiebung und Moment. "
        "Bettung und Widerstand müssen über die Tiefe zusammenpassen (SIA 267:2013, 9.5.4.5) – "
        "etwa mit einer grösseren Abminderung t_red nahe dem Terrain."):
        (
            "Qui il terreno cede: [Berechnung:il] elastico sottostima [Verschiebung:il] e "
            "[Moment:il]. [Bettung:Il] e [Widerstand:il] devono essere coerenti lungo la "
            "profondità (SIA 267:2013, 9.5.4.5) – ad esempio con una riduzione t_red maggiore "
            "vicino alla superficie del terreno."),
    "Der Fuss trägt nicht, nur der Mantel": "Il piede non porta, solo il fusto",
    "Der Kopf dreht sich frei; ein Moment am Kopf ist eine Einwirkung":
        "La testa ruota liberamente; [Moment:un] in testa è [Einwirkung:un]",
    (
        "Der Kopf dreht sich nicht, etwa in einer steifen Pfahlkopfplatte; das Moment dort ist die"
        " Reaktion"):
        (
            "La testa non ruota, ad esempio in un plinto rigido su [Pfahl:pl]; [Moment:il] in quel"
            " punto è la reazione"),
    (
        "Der Mörtel im Rohr zählt nicht – nach Vorgabe, nicht nachgeschlagen. SIA 267:2013, "
        "9.5.2.4.8, liesse ihn zu; nach SIA 262 gerechnet, endete mit ihm aber das Ganze bei "
        "−ε_c1d, und das Rohr flösse nicht mehr."):
        (
            "[Mörtel:Il] [Rohr:nel] non conta – per impostazione, non verificato [Norm:nel]. SIA "
            "267:2013, 9.5.2.4.8, la ammetterebbe; calcolato secondo SIA 262, però, l’insieme si "
            "fermerebbe a −ε_c1d e [Rohr:il] non si snerverebbe più."),
    "Dicke der #": "Spessore di #",
    (
        "Die Mechanismen, wie für kurze und lange Pfähle üblich, sind nach Vorgabe gewählt, nicht "
        "nachgeschlagen: die Norm verlangt nur, R_tr,k aus dem Erdwiderstand und dem inneren "
        "Widerstand zu bestimmen. Der Biegewiderstand zählt dabei charakteristisch, mal η_i."):
        (
            "I meccanismi, usuali per [Pfahl:i] corti e lunghi, sono scelti per impostazione, non "
            "verificati [Norm:nel]: [Norm:il] chiede solo di determinare R_tr,k "
            "[Erdwiderstand:dal] e [Widerstand:dal] interna. [Biegewiderstand:Il] vi conta come "
            "[charakteristischer Wert:sg], moltiplicata per η_i."),
    (
        "Die Normalkraft allein ist mehr, als der Querschnitt trägt: der Pfahl hat keinen "
        "Biegewiderstand mehr."):
        (
            "[Normalkraft:Il] da solo supera quanto porta [Querschnitt:il]: [Pfahl:il] non ha più "
            "[Biegewiderstand:sg]."),
    (
        "Die Querkraft erreicht mehr als die Hälfte ihres Widerstands: dort ist der "
        "Biegewiderstand des Stahls abzumindern (SIA 263:2013, 5.1.5.1) – hier nicht "
        "berücksichtigt."):
        (
            "[Querkraft:Il] supera la metà della sua [Widerstand:sg]: in quel punto "
            "[Biegewiderstand:il] dell’acciaio va ridotta (SIA 263:2013, 5.1.5.1) – qui non "
            "considerato."),
    (
        "Die Schicht unter dem Fuss ist mächtig genug, dass der Fuss sie nicht durchstanzt – die "
        "Voraussetzung des Spitzendrucks ({buch.KAP_MANTEL})."):
        (
            "Lo strato sotto il piede è abbastanza spesso perché il piede non lo punzoni – il "
            "presupposto [Spitzendruck:del] ({buch.KAP_MANTEL})."),
    (
        "Die Wendel steigt mehr als {S_W_REGEL:.2f} m je Gang; in der Regel nicht weiter, am Kopf "
        "enger ({REFERENZ_S_W})."):
        (
            "La spirale sale più di {S_W_REGEL:.2f} m per spira; di regola non di più, più fitta "
            "in testa ({REFERENZ_S_W})."),
    "Drehfeder, Kopf nicht verschoben": "Molla rotazionale, testa non spostata",
    "Druckkraft am Kopf": "[Druckkraft:Sg] in testa",
    "Durchmesser der Längsstäbe": "[Stabdurchmesser:Sg] longitudinale",
    "Durchmesser der Stäbe": "[Stabdurchmesser:Sg]",
    "Durchmesser der Wendel": "Diametro della spirale",
    "Durchmesser des Pfahls": "Diametro [Pfahl:del]",
    "Durchmesser des Stabs": "[Stabdurchmesser:Sg]",
    "Durchmesser des Verpresskörpers": "Diametro del bulbo di iniezione",
    "Ein Stahlrohr; der Mörtel darin zählt nicht":
        "[Rohr:Un] in acciaio; [Mörtel:il] all’interno non conta",
    "Ein voller Stab aus Stahl": "Una barra piena in acciaio",
    "Erddruckbeiwert": "Coefficiente di [Erddruck:sg]",
    "Erdwiderstand": "[Erdwiderstand:Sg]",
    "Erdwiderstand dort, Bemessungswert": "[Erdwiderstand:Sg] in quel punto, [Bemessungswert:sg]",
    "Erfüllungsgrad Bettungskraft": "[Erfüllungsgrad:Sg], reazione del terreno",
    "Erfüllungsgrad Biegung im Pfahl": "[Erfüllungsgrad:Sg], [Biegung:sg] [Pfahl:nel]",
    "Erfüllungsgrad Querkraft im Pfahl": "[Erfüllungsgrad:Sg], [Querkraft:sg] [Pfahl:nel]",
    "Erfüllungsgrad {self.WORT}": "[Erfüllungsgrad:Sg] {self.WORT}",
    "Erfüllungsgrad äusserer Widerstand quer":
        "[Erfüllungsgrad:Sg], [Widerstand:sg] esterna trasversale",
    (
        "Es trägt nur das Tragglied, nach der Abrostung; der Mörtel zählt nicht – nach Vorgabe, "
        "nicht nachgeschlagen, wie beim inneren Widerstand."):
        (
            "Porta solo l’elemento portante, dedotta [Abrostung:il]; [Mörtel:il] non conta – per "
            "impostazione, non verificato [Norm:nel], come per [Widerstand:il] interna."),
    "Festigkeit": "[Widerstand:Sg]",
    "Folge": "Successione",
    "Fuss": "Piede",
    "Ganghöhe der Wendel": "Passo della spirale",
    "Gelenk im Pfahl": "[Gelenk:Sg] [Pfahl:nel]",
    "Gelenke am Kopf und im Pfahl": "[Gelenk:Pl] in testa e [Pfahl:nel]",
    "H/y am Kopf, der sich frei dreht, mit E_s,k": "H/y in testa, libera di ruotare, con E_s,k",
    "H/y am Kopf, der sich nicht dreht – Steifigkeitsmatrix des Kopfs, mit E_s,k":
        "H/y in testa, che non ruota – matrice di [Steifigkeit:sg] della testa, con E_s,k",
    (
        "Hinten drückt der Boden aktiv nach, wo e_a positiv ist, sonst klafft ein Spalt; beide "
        "Drücke wirken auf {knapp_buch_breite_schmal} · D – nach Vorgabe, nicht nachgeschlagen. "
        "Das Buch nennt diese Breite für den passiven Druck vor einem schmalen Träger. So hebt "
        "sich undrainiert σ_v vorne und hinten auf, und p_E,k wächst nicht ohne Grenze mit der "
        "Tiefe."):
        (
            "Dietro, il terreno spinge attivamente dove e_a è positivo, altrimenti si apre un "
            "distacco; entrambe le pressioni agiscono su {knapp_buch_breite_schmal} · D – per "
            "impostazione, non verificato [Norm:nel]. Il libro indica questa larghezza per la "
            "pressione passiva davanti a [Träger:un] stretta. Così, in condizioni non drenate, σ_v"
            " si annulla tra davanti e dietro, e p_E,k non cresce senza limite con la profondità."),
    "Innerer Pfahlwiderstand": "[Widerstand:Sg] interna [Pfahl:del]",
    "Innerer Widerstand": "[Widerstand:Sg] interna",
    "Innerer Widerstand auf {was}": "[Widerstand:Sg] interna a {was}",
    "Innerer Widerstand auf {was}, Bemessungswert":
        "[Widerstand:Sg] interna a {was}, [Bemessungswert:sg]",
    "Innerer, Bemessungswert": "Interna, [Bemessungswert:sg]",
    "Kap. 12.5, Bild 12.4": "Kap. 12.5, fig. 12.4",
    "Kap. 12.5, Bild 12.5": "Kap. 12.5, fig. 12.5",
    "Kap. 12.8, Bild 12.9": "Kap. 12.8, fig. 12.9",
    (
        "Knicken ist nicht nachgewiesen. Ein schlanker Pfahl, der seitlich nicht oder nur schwach "
        "gebettet ist – in sehr weichem Boden, frei über dem Terrain –, kann knicken (SIA "
        "267:2013, 9.5.1.1)."):
        (
            "[Knicken:Il] non è verificata. [Pfahl:Un] snello, non o solo debolmente trattenuto "
            "lateralmente dal terreno – in terreno molto molle, libero sopra la superficie del "
            "terreno –, può sbandare (SIA 267:2013, 9.5.1.1)."),
    "Kopf": "Testa",
    "Kopplung am Kopf": "Accoppiamento in testa",
    "Länge des Pfahls": "Lunghezza [Pfahl:del]",
    (
        "Längs und quer getrennt: die Normalkraft verstärkt die Biegung nicht. Wächst die Wirkung "
        "nicht im Mass der Last, etwa durch Effekte zweiter Ordnung, verlangt die Norm eine eigene"
        " Untersuchung (SIA 267:2013, 9.5.3.4.3) – hier nach Vorgabe, nicht nachgeschlagen, ohne "
        "sie."):
        (
            "Assiale e trasversale separati: [Normalkraft:il] non amplifica [Biegung:il]. Se "
            "l’effetto non cresce in proporzione [Last:al], ad esempio per effetti del secondo "
            "ordine, [Norm:il] richiede un’indagine specifica (SIA 267:2013, 9.5.3.4.3) – qui per "
            "impostazione, non verificato [Norm:nel], senza di essa."),
    "Längsfeder auf Druck": "Molla assiale a compressione",
    "Längsfeder auf Zug": "Molla assiale a trazione",
    "Längsfeder auf {was}": "Molla assiale a {was}",
    "M im Pfahl": "M [Pfahl:nel]",
    "M/y am eingespannten Kopf – Steifigkeitsmatrix; negativ: das Moment hält gegen die Drehung":
        (
            "M/y in testa incastrata – matrice di [Steifigkeit:sg]; negativo: [Moment:il] si "
            "oppone [Verdrehung:al]"),
    "M/θ am Kopf, der sich nicht verschiebt – Steifigkeitsmatrix, mit E_s,k":
        "M/θ in testa, non spostata – matrice di [Steifigkeit:sg], con E_s,k",
    "Mantel": "Fusto",
    "Mantelreibung": "[Mantelreibung:Sg]",
    "Mikropfahl": "[Mikropfahl:Sg]",
    "Mikropfahl: ein Tragglied aus Stahl im Verpresskörper":
        "[Mikropfahl:Sg]: un elemento portante in acciaio nel bulbo di iniezione",
    "Moment am Kopf": "[Moment:Sg] in testa",
    "Moment dort, als Betrag": "[Moment:Sg] in quel punto, in valore assoluto",
    "N/w am Kopf, mit E_s,k; der Fuss trägt mit, wo er trägt":
        "N/w in testa, con E_s,k; il piede contribuisce dove porta",
    (
        "Nach Vorgabe, nicht nachgeschlagen: A_v = 2 · A / π für Rohr und Vollstab – die Norm "
        "verlangt die Fläche, die in Richtung der Querkraft trägt; in dünnen Ringen mit gleich "
        "grossem Schubfluss trägt der Kreis mindestens so viel. Dazu f_yd nach SIA 262 statt f_y /"
        " γ_M1 nach SIA 263, wie längs."):
        (
            "Per impostazione, non verificato [Norm:nel]: A_v = 2 · A / π per [Rohr:il] e la barra"
            " piena – [Norm:il] richiede l’area che porta nella direzione [Querkraft:del]; in "
            "anelli sottili con [Schubfluss:sg] uguale, il cerchio porta almeno altrettanto. "
            "Inoltre f_yd secondo SIA 262 invece di f_y / γ_M1 secondo SIA 263, come in direzione "
            "assiale."),
    (
        "Nach Vorgabe, nicht nachgeschlagen: gezogen ist die halbe Bewehrung, die Stäbe "
        "gleichmässig auf dem Kreis; b_w ist die Sehne auf der Höhe des Druckgurts; die Wendel ist"
        " aus dem Stahl der Längsbewehrung; α_min = 30° auch unter Druck. Die Querkraft zählt in "
        "jeder Tiefe, auch dort, wo SIA 262:2025, 4.3.3.4.1, nahe dem Kopf die im Abstand z · cot "
        "α gelten liesse."):
        (
            "Per impostazione, non verificato [Norm:nel]: è tesa metà [Bewehrung:del], le barre "
            "distribuite uniformemente sul cerchio; b_w è la corda all’altezza del corrente "
            "compresso; la spirale è dell’acciaio [Längsbewehrung:del]; α_min = 30° anche a "
            "compressione. [Querkraft:Il] conta a ogni profondità, anche dove SIA 262:2025, "
            "4.3.3.4.1, vicino alla testa ammetterebbe quella a distanza z · cot α."),
    "Neigung der Druckdiagonalen": "Inclinazione [Druckdiagonale:dei]",
    (
        "Neigung der Druckdiagonalen{wo}: ganzgradig zwischen {von}° und {bis}° die mit dem "
        "grössten Widerstand"):
        (
            "Inclinazione [Druckdiagonale:dei]{wo}: a gradi interi tra {von}° e {bis}°, quella con"
            " [Widerstand:il] maggiore"),
    "Normalkraft am Pfahlkopf, Druck positiv, Zug negativ":
        "[Normalkraft:Sg] in testa [Pfahl:al], compressione positiva, trazione negativa",
    "Quer": "Trasversale",
    "Querfeder, Kopf eingespannt": "Molla trasversale, testa incastrata",
    "Querfeder, Kopf frei drehbar": "Molla trasversale, testa libera di ruotare",
    "Querkraft am Kopf": "[Querkraft:Sg] in testa",
    "Querkraft am Pfahlkopf": "[Querkraft:Sg] in testa [Pfahl:al]",
    "Querkraft dort, als Betrag": "[Querkraft:Sg] in quel punto, in valore assoluto",
    "Querkraft im Pfahl": "[Querkraft:Sg] [Pfahl:nel]",
    "Querkraftwiderstand des Pfahls": "[Querkraftwiderstand:Sg] [Pfahl:del]",
    "Querkraftwiderstand{wo}": "[Querkraftwiderstand:Sg]{wo}",
    "R_a,k aus den Schichten gerechnet": "R_a,k calcolato dagli strati",
    "R_a,k aus den Schichten, die Werte durch vergleichbare Erfahrung belegt":
        "R_a,k dagli strati, i valori comprovati da esperienza comparabile",
    "R_a,k eingegeben: der kleinste Wert der dynamischen Versuche":
        "R_a,k inserito: il valore minimo delle prove dinamiche",
    "R_a,k eingegeben: der kleinste Wert der statischen Versuche":
        "R_a,k inserito: il valore minimo delle prove statiche",
    (
        "R_a,k kommt aus einem Versuch: der Fuss zählt mit seiner Feder mit – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "R_a,k deriva da una prova: il piede è considerato con la sua molla – per "
            "impostazione, non verificato [Norm:nel]."),
    "Raumlast": "[Raumlast:Sg]",
    "Raumlast der #": "[Raumlast:Sg] di #",
    "Rohr": "[Rohr:Sg]",
    (
        "Schicht {i}: K = {K:.2f} liegt über K_0 ≈ 1 − sin φ'_k = {K_0:.2f} "
        "({buch.KAP_RUHEDRUCK}). An einem Bohrpfahl erreicht K nach dem Buch höchstens etwa K_0, "
        "und K_0 wächst mit der Vorbelastung ({buch.KAP_MANTEL})."):
        (
            "Strato {i}: K = {K:.2f} supera K_0 ≈ 1 − sin φ'_k = {K_0:.2f} ({buch.KAP_RUHEDRUCK})."
            " Secondo il libro, in [Bohrpfahl:un] K raggiunge al massimo circa K_0, e K_0 cresce "
            "con la preconsolidazione ({buch.KAP_MANTEL})."),
    (
        "Schicht {schichten}: die Mantelreibung ist null eingegeben, der Mantel trägt dort nicht –"
        " auch längs keine Feder. Cassan zählt nur die Schicht, in der der Pfahl trägt "
        "({kapitel})."):
        (
            "Strato {schichten}: [Mantelreibung:il] è inserito pari a zero, il fusto lì non porta "
            "– nemmeno una molla assiale. Cassan conta solo lo strato in cui [Pfahl:il] porta "
            "({kapitel})."),
    "Spannung im Stahl auf {was}, als Betrag":
        "[Spannung:Sg] nell’acciaio a {was}, in valore assoluto",
    "Spitzendruck": "[Spitzendruck:Sg]",
    "Spitzendruck, charakteristisch": "[Spitzendruck:Sg], caratteristica",
    "Steifigkeit": "[Steifigkeit:Sg]",
    "Tiefe des Grundwassers": "Profondità [Grundwasser:del]",
    "Tiefe des Kopfs": "Profondità della testa",
    "Tiefe des Pfahlkopfs unter Terrain":
        "Profondità della testa [Pfahl:del] sotto la superficie del terreno",
    "Tiefe unter Terrain, bis zu der die Bettung quer von null an wächst":
        (
            "Profondità sotto la superficie del terreno fino alla quale [Bettung:il] trasversale "
            "cresce da zero"),
    "Tiefen": "Profondità",
    "Umrechnungsfaktor": "Fattore di conversione",
    "Umrechnungsfaktor des inneren Widerstands": "Fattore di conversione [Widerstand:del] interna",
    (
        "Umrechnungsfaktor des inneren Widerstands, in der Regel höchstens {ETA_I_REGEL:.1f}, mit "
        "verlässlicher Prüfung der Integrität bis {ETA_I_HOECHSTENS:.1f} (SIA 267:2013, 9.5.2.4.4,"
        " 9.5.2.4.9)"):
        (
            "Fattore di conversione [Widerstand:del] interna, di regola al massimo "
            "{ETA_I_REGEL:.1f}, con un controllo affidabile dell’integrità fino a "
            "{ETA_I_HOECHSTENS:.1f} (SIA 267:2013, 9.5.2.4.4, 9.5.2.4.9)"),
    "Umrechnungsfaktor des äusseren Widerstands": "Fattore di conversione [Widerstand:del] esterna",
    "Umrechnungsfaktor des äusseren Widerstands quer":
        "Fattore di conversione [Widerstand:del] esterna trasversale",
    (
        "Umrechnungsfaktor des äusseren Widerstands, höchstens {berechnung} aus einer Berechnung, "
        "{erfahrung} aus Erfahrung oder einem dynamischen Versuch, {statisch} aus einem statischen"
        " Versuch (SIA 267:2013, 9.5.2.2.5); kleiner, wo die Zuverlässigkeit nicht hoch ist "
        "(9.5.2.2.6)"):
        (
            "Fattore di conversione [Widerstand:del] esterna, al massimo {berechnung} da "
            "[Berechnung:un], {erfahrung} dall’esperienza o da una prova dinamica, {statisch} da "
            "una prova statica (SIA 267:2013, 9.5.2.2.5); minore dove l’affidabilità non è elevata"
            " (9.5.2.2.6)"),
    (
        "Umrechnungsfaktor quer: R_tr,k wird immer gerechnet, also höchstens "
        "{_eta_grundlage_berechnung} (SIA 267:2013, 9.5.2.3.2, 9.5.2.2.5)"):
        (
            "Fattore di conversione trasversale: R_tr,k è sempre calcolato, quindi al massimo "
            "{_eta_grundlage_berechnung} (SIA 267:2013, 9.5.2.3.2, 9.5.2.2.5)"),
    (
        "Undrainiert ohne die Überlagerung am Fuss: sie hebt sich etwa mit dem Gewicht des Pfahls "
        "auf, das auch nicht in der Einwirkung steht – nach Vorgabe, nicht nachgeschlagen."):
        (
            "In condizioni non drenate, senza il peso del terreno sovrastante al piede: si "
            "compensa all’incirca con il peso [Pfahl:del], che non figura nemmeno [Einwirkung:nel]"
            " – per impostazione, non verificato [Norm:nel]."),
    "V im Pfahl": "V [Pfahl:nel]",
    "Verformungsmodul": "Modulo di [Verformung:sg]",
    (
        "Verformungsmodul: am Mantel die Feder {knapp_buch_cassan_mantel}·E_s,k, am Fuss "
        "{knapp_buch_cassan_fuss}·E_s,k (Cassan, {buch.KAP_FEDERN}), quer k_s = E_s,k/D (SIA "
        "267:2013, 9.5.4.5, (53)); in der Tragsicherheit E_s,k/{GAMMA_E:.1f} ({GAMMA_E_REFERENZ})"):
        (
            "Modulo di [Verformung:sg]: sul fusto la molla {knapp_buch_cassan_mantel}·E_s,k, al "
            "piede {knapp_buch_cassan_fuss}·E_s,k (Cassan, {buch.KAP_FEDERN}), trasversalmente k_s"
            " = E_s,k/D (SIA 267:2013, 9.5.4.5, (53)); per [Tragsicherheit:il] E_s,k/{GAMMA_E:.1f}"
            " ({GAMMA_E_REFERENZ})"),
    "Verpresskörper": "Bulbo di iniezione",
    "Vollstab": "Barra piena",
    "Wanddicke des Rohrs": "Spessore [Wand:del] [Rohr:del]",
    "Wandreibung": "Attrito d’interfaccia",
    "Widerstand auf Druck": "[Widerstand:Sg] a compressione",
    "Widerstand auf Zug": "[Widerstand:Sg] a trazione",
    "Widerstandsbeiwert auf Druck": "[Widerstandsbeiwert:Sg] a compressione",
    "Widerstandsbeiwert auf Zug": "[Widerstandsbeiwert:Sg] a trazione",
    "Widerstände": "[Widerstand:Pl]",
    (
        "Wie die Bettung nahe dem Terrain abnimmt, sagt die Norm nicht; hier linear von null am "
        "Terrain bis zum vollen Wert in t_red – nach Vorgabe, nicht nachgeschlagen. An der "
        "Oberfläche stützt der Boden nicht ({buch.KAP_QUER})."):
        (
            "[Norm:Il] non dice come [Bettung:il] diminuisca vicino alla superficie del terreno; "
            "qui lineare da zero in superficie fino al valore pieno in t_red – per impostazione, "
            "non verificato [Norm:nel]. In superficie il terreno non trattiene [Pfahl:il] "
            "({buch.KAP_QUER})."),
    "Z/w am Kopf, mit E_s,k; nur der Mantel": "Z/w in testa, con E_s,k; solo il fusto",
    "Z_Ed = −N_Ed ≤ R_a,d,Z (nur der Mantel) und ≤ R_i,d,Z (nur der Stahl)":
        "Z_Ed = −N_Ed ≤ R_a,d,Z (solo il fusto) e ≤ R_i,d,Z (solo l’acciaio)",
    "Zahl der Längsstäbe": "Numero di barre longitudinali",
    "Zahl der Stäbe": "Numero di barre",
    "Zugkraft am Kopf": "[Zugkraft:Sg] in testa",
    "Zuschlag für die Korrosion statt weiteren Schutzes":
        "Sovraspessore per la corrosione invece di un’ulteriore protezione",
    "\\text{{Druck}}\\ [\\mathrm{{kN}}]": "\\text{{Compressione}}\\ [\\mathrm{{kN}}]",
    (
        "ab Oberkante Terrain bis zum höchsten Grundwasserspiegel; darunter zählt in den Schichten"
        " γ − γ_w"):
        (
            "dalla superficie del terreno fino [Grundwasserspiegel:al] più alto; al di sotto, "
            "negli strati conta γ − γ_w"),
    (
        "ab Oberkante Terrain nach unten: der Kopf in t_K, der Fuss in t_K + L, das Grundwasser in"
        " t_w"):
        (
            "dalla superficie del terreno verso il basso: la testa a t_K, il piede a t_K + L, "
            "[Grundwasser:il] a t_w"),
    "am Bohrpfahl etwa 0.6 in weichem, 0.9 in steifem Ton":
        "in [Bohrpfahl:un] circa 0.6 in argilla tenera, 0.9 in argilla consistente",
    "an einem Bohrpfahl höchstens etwa K₀ = 1 − sin φ'_k":
        "in [Bohrpfahl:un] al massimo circa K₀ = 1 − sin φ'_k",
    "an ihm tragen Mantel und Fuss": "su di esso portano fusto e piede",
    "aus der Grundlage": "dalla base",
    "darüber trägt der Boden nur als Auflast":
        "al di sopra il terreno agisce solo come [Auflast:sg]",
    "der Grenzwert {fuer}": "il valore limite {fuer}",
    "der kleinste gemessene Wert": "il valore minimo misurato",
    "die grösste längs des Pfahls; in der Regel höchstens 0.40 m, am Kopf 0.10 bis 0.15 m":
        "il massimo lungo [Pfahl:il]; di regola al massimo 0.40 m, in testa da 0.10 a 0.15 m",
    (
        "drainiert (c·N_c + σ'_v·N_q)·X ({buch.KAP_SPITZE}), undrainiert s_u·N_c mit N_c ≤ "
        "{knapp_max_buch_nc_werte} ({buch.KAP_SPITZE_UNDRAINIERT}); örtliches Abscheren mit "
        "{_ABSCHEREN} von φ'_k und c'_k ({buch.KAP_ABSCHEREN})"):
        (
            "drenato (c·N_c + σ'_v·N_q)·X ({buch.KAP_SPITZE}), non drenato s_u·N_c con N_c ≤ "
            "{knapp_max_buch_nc_werte} ({buch.KAP_SPITZE_UNDRAINIERT}); [Schub:sg] locale con "
            "{_ABSCHEREN} di φ'_k e c'_k ({buch.KAP_ABSCHEREN})"),
    "dynamischer Versuch": "prova dinamica",
    "eine Flüssigkeit aus den Materialien; γ_w ist ihre Raumlast, beim Wasser {_wasser}":
        "[Flüssigkeit:un] tra [Material:i]; γ_w è il suo [Raumlast:sg], per l’acqua {_wasser}",
    "eine Raumlast über und unter dem Wasser; darunter zählt γ − γ_w":
        "[Raumlast:un] sopra e sotto l’acqua; al di sotto conta γ − γ_w",
    "es trägt nur das Tragglied aus Stahl, aussen um die Abrostung Δt verkleinert":
        "porta solo l’elemento portante in acciaio, ridotto all’esterno [Abrostung:del] Δt",
    (
        "frei drehbar: ein Moment am Kopf ist Einwirkung; eingespannt, etwa in einer steifen "
        "Pfahlkopfplatte: der Kopf dreht sich nicht, das Moment dort ist Reaktion"):
        (
            "libera di ruotare: [Moment:un] in testa è [Einwirkung:un]; incastrata, ad esempio in "
            "un plinto rigido su [Pfahl:pl]: la testa non ruota, [Moment:il] in quel punto è una "
            "reazione"),
    (
        "für die Federn: am Mantel {knapp_buch_cassan_mantel}·E, am Fuss "
        "{knapp_buch_cassan_fuss}·E (Cassan, Kap. 12.8), quer E/D (SIA 267:2013, (53))"):
        (
            "per le molle: sul fusto {knapp_buch_cassan_mantel}·E, al piede "
            "{knapp_buch_cassan_fuss}·E (Cassan, Kap. 12.8), trasversalmente E/D (SIA 267:2013, "
            "(53))"),
    "höchstens {Grundlage.BERECHNUNG.eta_grenze:.1f}: R_tr,k wird immer gerechnet":
        "al massimo {Grundlage.BERECHNUNG.eta_grenze:.1f}: R_tr,k è sempre calcolato",
    "höchstens {grenze:.1f} {fuer}": "al massimo {grenze:.1f} {fuer}",
    (
        "in der Regel höchstens {ETA_I_REGEL}, mit verlässlicher Prüfung der Integrität bis "
        "{ETA_I_HOECHSTENS}"):
        (
            "di regola al massimo {ETA_I_REGEL}, con un controllo affidabile dell’integrità fino a"
            " {ETA_I_HOECHSTENS}"),
    (
        "in jeder Tiefe |M| ≤ η_i·M_Rd(N/η_i), mit der Normalkraft dort; im Bohrpfahl um die "
        "Längszugkraft aus der Querkraft vermindert, F_tVd = |V|·cot α (SIA 262:2025, 4.3.3.4.11)"):
        (
            "a ogni profondità |M| ≤ η_i·M_Rd(N/η_i), con [Normalkraft:il] in quel punto; "
            "[Bohrpfahl:nel] ridotto [Zugkraft:del] longitudinale dovuta [Querkraft:al], F_tVd = "
            "|V|·cot α (SIA 262:2025, 4.3.3.4.11)"),
    (
        "in keiner Tiefe darf die Bettungskraft der Verläufe den Erdwiderstand p_E,d = "
        "η_a,tr·p_E,k/{GAMMA_M_QUER:.1f} übersteigen (SIA 267:2013, 9.5.4.5)"):
        (
            "a nessuna profondità la reazione del terreno dei profili può superare "
            "[Erdwiderstand:il] p_E,d = η_a,tr·p_E,k/{GAMMA_M_QUER:.1f} (SIA 267:2013, 9.5.4.5)"),
    "innerer Widerstand": "[Widerstand:sg] interna",
    "q_b,k aus der Schicht am Fuss (Kap. 12.5)": "q_b,k dallo strato al piede (Kap. 12.5)",
    "q_b,k eingegeben, etwa aus dem geotechnischen Bericht":
        "q_b,k inserito, ad esempio [Bericht:dal] geotecnica",
    (
        "q_s,k = K·σ'_v·tan δ, mit δ = k_δ·φ'_k; rau δ ≈ φ'_k, K an einem Bohrpfahl höchstens etwa"
        " K₀ = 1 − sin φ'_k ({buch.KAP_MANTEL})"):
        (
            "q_s,k = K·σ'_v·tan δ, con δ = k_δ·φ'_k; scabro δ ≈ φ'_k, K in [Bohrpfahl:un] al "
            "massimo circa K₀ = 1 − sin φ'_k ({buch.KAP_MANTEL})"),
    "q_s,k eingegeben, etwa aus dem geotechnischen Bericht":
        "q_s,k inserito, ad esempio [Bericht:dal] geotecnica",
    "statischer Versuch": "prova statica",
    "trägt nicht": "non porta",
    "vergleichbare Erfahrung": "esperienza comparabile",
    "verrohrt aussen an der Verrohrung, unverrohrt der des Bohrwerkzeugs":
        (
            "con camicia, all’esterno della camicia; senza camicia, quello dell’utensile di "
            "perforazione"),
    "vom Terrain an nach unten; unter dem Fuss muss noch Boden sein":
        "dalla superficie del terreno verso il basso; sotto il piede deve esserci ancora terreno",
    "zählt am Fuss und im Erdwiderstand quer": "conta al piede e [Erdwiderstand:nel] trasversale",
    (
        "{GAMMA_M_QUER:.1f}, der kleinste Wert der Norm ({GAMMA_M_QUER_REFERENZ}) – fest, keine "
        "Eingabe"):
        (
            "{GAMMA_M_QUER:.1f}, il valore minimo [Norm:del] ({GAMMA_M_QUER_REFERENZ}) – fisso, "
            "[Eingabe:nessun]"),
    "{druck:.1f} auf Druck, {zug:.1f} auf Zug (SIA 267:2013, 9.5.2.2.4) – fest, keine Eingabe":
        (
            "{druck:.1f} a compressione, {zug:.1f} a trazione (SIA 267:2013, 9.5.2.2.4) – fisso, "
            "[Eingabe:nessun]"),
    (
        "{k.name}: der Kopf ist eingespannt – M_Ed = {m:.1f} kNm zählt nicht, das Moment am Kopf "
        "ist die Reaktion."):
        (
            "{k.name}: la testa è incastrata – M_Ed = {m:.1f} kNm non conta, [Moment:il] in testa "
            "è la reazione."),
    (
        "|H_Ed| ≤ R_tr,d, dazu in jeder Tiefe die Bettungskraft ≤ p_E,d; ein Moment ohne Querkraft"
        " prüft nur die Bettungskraft"):
        (
            "|H_Ed| ≤ R_tr,d, inoltre a ogni profondità la reazione del terreno ≤ p_E,d; "
            "[Moment:un] senza [Querkraft:sg] controlla solo la reazione del terreno"),
    "Äusserer Pfahlwiderstand": "[Widerstand:Sg] esterna [Pfahl:del]",
    "Äusserer Pfahlwiderstand quer": "[Widerstand:Sg] esterna trasversale [Pfahl:del]",
    "Äusserer Widerstand": "[Widerstand:Sg] esterna",
    "Äusserer Widerstand auf Druck": "[Widerstand:Sg] esterna a compressione",
    "Äusserer Widerstand auf Druck, Bemessungswert":
        "[Widerstand:Sg] esterna a compressione, [Bemessungswert:sg]",
    "Äusserer Widerstand auf Druck, aus dem Versuch":
        "[Widerstand:Sg] esterna a compressione, dalla prova",
    "Äusserer Widerstand auf Zug": "[Widerstand:Sg] esterna a trazione",
    "Äusserer Widerstand auf Zug, Bemessungswert":
        "[Widerstand:Sg] esterna a trazione, [Bemessungswert:sg]",
    "Äusserer Widerstand auf Zug, aus dem Versuch":
        "[Widerstand:Sg] esterna a trazione, dalla prova",
    "Äusserer Widerstand quer": "[Widerstand:Sg] esterna trasversale",
    "Äusserer Widerstand quer, Bemessungswert":
        "[Widerstand:Sg] esterna trasversale, [Bemessungswert:sg]",
    "Äusserer, Bemessungswert": "Esterna, [Bemessungswert:sg]",
    "Äusserer, charakteristisch": "Esterna, caratteristica",
    "Örtliches Abscheren: 2/3 von φ'_k und c'_k (Kap. 9.2.7, 12.5)":
        "[Schub:Sg] locale: 2/3 di φ'_k e c'_k (Kap. 9.2.7, 12.5)",
    "Überdeckung der Wendel": "[Betonüberdeckung:Sg] della spirale",
    "äusserer Widerstand": "[Widerstand:sg] esterna",
    "örtlich": "locale",
    (
        "γ_E = {knapp_gamma_e} ist der kleinste Wert, den die Norm zulässt; sie verlangt ihn "
        "objektbezogen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "γ_E = {knapp_gamma_e} è il valore minimo ammesso [Norm:dal]; essa lo richiede fissato"
            " caso per caso – per impostazione, non verificato [Norm:nel]."),
    (
        "γ_M,a = {knapp_gamma_m_quer} ist quer in der Regel der kleinste Wert; die Norm will den "
        "Bemessungswert je Objekt bestimmt haben. Die Bettungskraft steht mit denselben Beiwerten "
        "gegen den Erdwiderstand – beides nach Vorgabe, nicht nachgeschlagen."):
        (
            "γ_M,a = {knapp_gamma_m_quer} è, trasversalmente, di regola il valore minimo; "
            "[Norm:il] chiede di determinare [Bemessungswert:il] caso per caso. La reazione del "
            "terreno è confrontata con [Erdwiderstand:il] con gli stessi coefficienti – entrambi "
            "per impostazione, non verificati [Norm:nel]."),
    "η_a ist der Grenzwert der Grundlage.": "η_a è il valore limite della base.",
    "η_a ist der Grenzwert für «{self.pfahl.grundlage.beschriftung}». {GRENZWERT_GILT}":
        "η_a è il valore limite per «{self.pfahl.grundlage.beschriftung}». {GRENZWERT_GILT}",
    "η_a von Hand, höchstens der Grenzwert der Grundlage.":
        "η_a inserito a mano, al massimo il valore limite della base.",
    (
        "η_i über {ETA_I_REGEL:g} setzt eine verlässliche Prüfung der Integrität des ganzen Pfahls"
        " voraus (SIA 267:2013, 9.5.2.4.9)."):
        (
            "η_i superiore a {ETA_I_REGEL:g} presuppone un controllo affidabile dell’integrità "
            "dell’intero [Pfahl:sg] (SIA 267:2013, 9.5.2.4.9)."),
    "Adhäsion in der #, als Teil von s_u,k": "Adesione in #, come quota di s_u,k",
    (
        "Der Grenzwert gilt, wenn R_a,k sehr zuverlässig bestimmt ist; sonst ist η_a kleiner (SIA "
        "267:2013, 9.5.2.2.6)."):
        (
            "Il valore limite vale se R_a,k è determinato in modo molto affidabile; altrimenti η_a"
            " è minore (SIA 267:2013, 9.5.2.2.6)."),
    (
        "Der Mantel reicht vom Kopf in {fest_oben} m bis zum Fuss in {fest_unten} m unter Terrain;"
        " je Schicht ein Stück, am Grundwasserspiegel geteilt. Über dem Kopf trägt der Boden nur "
        "als Auflast."):
        (
            "Il fusto va dalla testa a {fest_oben} m fino al piede a {fest_unten} m sotto la "
            "superficie del terreno; un tratto per strato, diviso [Grundwasserspiegel:al]. Sopra "
            "la testa il terreno agisce solo come [Auflast:sg]."),
    "Erddruckbeiwert am Mantel in der #": "Coefficiente di [Erddruck:sg] sul fusto in #",
    (
        "Erdwiderstand p_E,k: vorne passiv, hinten aktiv, nach Rankine ohne Reibung am Pfahl – "
        "drainiert mit φ'_k und c'_k ({buch.KAP_ERDDRUCK}), undrainiert mit s_u,k "
        "({buch.KAP_ERDDRUCK_UNDRAINIERT}) –, beides auf der Breite {knapp_buch_breite_schmal}·D "
        "({buch.KAP_SCHMAL})"):
        (
            "[Erdwiderstand:Sg] p_E,k: passiva davanti, attiva dietro, secondo Rankine senza "
            "attrito [Pfahl:sul] – drenata con φ'_k e c'_k ({buch.KAP_ERDDRUCK}), non drenata con "
            "s_u,k ({buch.KAP_ERDDRUCK_UNDRAINIERT}) –, entrambe sulla larghezza "
            "{knapp_buch_breite_schmal}·D ({buch.KAP_SCHMAL})"),
    "Kohäsion der #, charakteristisch": "[Kohäsion:Sg] di #, caratteristica",
    "Mantelreibung in der #, charakteristisch": "[Mantelreibung:Sg] in #, caratteristico",
    (
        "Moment am frei drehbaren Kopf, positiv, wenn es dreht wie H_Ed über dem Kopf; am "
        "eingespannten Kopf ist das Moment Reaktion"):
        (
            "[Moment:Sg] alla testa libera di ruotare, positivo se ruota come H_Ed sopra la testa;"
            " con la testa incastrata [Moment:il] è una reazione"),
    (
        "Quer belastet biegt sich der Pfahl: in jeder Tiefe wirken ein Moment und eine Querkraft, "
        "so wie die Steifigkeit sie gerechnet hat. Der Querschnitt muss beide tragen – das Moment "
        "zusammen mit der Normalkraft in derselben Tiefe, die Querkraft im Beton mit der Wendel "
        "oder im Stahl des Tragglieds. Beide Widerstände mindert η_i, wie längs."):
        (
            "Caricato trasversalmente, [Pfahl:il] si flette: a ogni profondità agiscono "
            "[Moment:un] e [Querkraft:un], come li ha calcolati [Steifigkeit:il]. [Querschnitt:Il]"
            " deve portare entrambi – [Moment:il] insieme [Normalkraft:al] alla stessa profondità,"
            " [Querkraft:il] [Beton:nel] con la spirale o nell’acciaio dell’elemento portante. η_i"
            " riduce entrambe [Widerstand:i], come in direzione longitudinale."),
    "Reibungswinkel Pfahl–Boden in der #, als Teil von φ'_k":
        "Attrito [Pfahl:sg]–terreno in #, come quota di φ'_k",
    "Reibungswinkel der #, charakteristisch": "[Reibungswinkel:Sg] di #, caratteristico",
    "Setzung des Kopfs unter 1 MN {was}": "[Setzung:Sg] della testa sotto 1 MN {was}",
    "Undrainierte Scherfestigkeit der #, charakteristisch":
        "[Scherfestigkeit:Sg] non drenata di #, caratteristica",
    "Verformungsmodul der #, charakteristisch": "Modulo di [Verformung:sg] di #, caratteristico",
    (
        "Widerstand quer: der kleinste Bruch – der ganze Pfahl gedreht oder verschoben, oder ein "
        "Gelenk, wo das Moment den Biegewiderstand erreicht (SIA 267:2013, 9.4.4.2.2); der "
        "Biegewiderstand mit f_ck und f_yk, mal η_i"):
        (
            "[Widerstand:Sg] trasversale: [Bruch:il] minima – [Pfahl:il] intero ruotato o "
            "traslato, oppure [Gelenk:un] dove [Moment:il] raggiunge [Biegewiderstand:il] (SIA "
            "267:2013, 9.4.4.2.2); [Biegewiderstand:il] con f_ck e f_yk, moltiplicata per η_i"),
    (
        "beim Bohrpfahl verrohrt aussen an der Verrohrung, unverrohrt der des Bohrwerkzeugs (SIA "
        "267:2013, 9.5.2.4.7); beim Mikropfahl der des Verpresskörpers"):
        (
            "per [Bohrpfahl:un], con camicia: all’esterno della camicia; senza camicia: quello "
            "dell’utensile di perforazione (SIA 267:2013, 9.5.2.4.7); per [Mikropfahl:un], quello "
            "del bulbo di iniezione"),
    (
        "bis in diese Tiefe unter Terrain wächst die Bettung quer linear von null an – die Norm "
        "verlangt nur, sie nahe der Oberfläche abzumindern (SIA 267:2013, 9.5.4.5)"):
        (
            "fino a questa profondità sotto la superficie del terreno [Bettung:il] trasversale "
            "cresce linearmente da zero – [Norm:il] richiede solo di ridurla vicino alla "
            "superficie (SIA 267:2013, 9.5.4.5)"),
    (
        "mindestens 60 mm verrohrt, 60 mm unverrohrt in Fels oder hartem Boden, 75 mm unverrohrt "
        "in weichem Boden (SIA 267:2013, 9.6.3.2.6)"):
        (
            "almeno 60 mm con camicia, 60 mm senza camicia in roccia o terreno duro, 75 mm senza "
            "camicia in terreno tenero (SIA 267:2013, 9.6.3.2.6)"),
    (
        "q_s,k, etwa aus dem geotechnischen Bericht; eine Schicht, die nicht trägt, mit null – sie"
        " hat dann auch längs keine Feder"):
        (
            "q_s,k, ad esempio [Bericht:dal] geotecnica; uno strato che non porta, con zero – "
            "allora non ha nemmeno una molla in direzione longitudinale"),
    "für «{grundlage}»": "per «{grundlage}»",
    "q_s,k = α·s_u,k; {adhaesion} ({kapitel})": "q_s,k = α·s_u,k; {adhaesion} ({kapitel})",
    "|H_Ed| = {H_Ed} kN {zeichen} R_tr,d = {R_trd} kN ({bruch}).":
        "|H_Ed| = {H_Ed} kN {zeichen} R_tr,d = {R_trd} kN ({bruch}).",
    "Drehung des ganzen Pfahls": "[Verdrehung:Sg] di tutto [Pfahl:il]",
    "Gelenk am Kopf, darunter Drehung": "[Gelenk:Sg] in testa, [Verdrehung:sg] al di sotto",
    "Verschiebung des ganzen Pfahls": "[Verschiebung:Sg] di tutto [Pfahl:il]",
    "Pfahl: {name}": "[Pfahl:Sg]: {name}",
}
