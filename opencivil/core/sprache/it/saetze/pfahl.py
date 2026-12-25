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
    "es trägt nur das Tragglied aus Stahl, aussen um die Abrostung Δt verkleinert":
        "porta solo l’elemento portante in acciaio, ridotto all’esterno [Abrostung:del] Δt",
    (
        "frei drehbar: ein Moment am Kopf ist Einwirkung; eingespannt, etwa in einer steifen "
        "Pfahlkopfplatte: der Kopf dreht sich nicht, das Moment dort ist Reaktion"):
        (
            "libera di ruotare: [Moment:un] in testa è [Einwirkung:un]; incastrata, ad esempio in "
            "un plinto rigido su [Pfahl:pl]: la testa non ruota, [Moment:il] in quel punto è una "
            "reazione"),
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
    ", unter Druck": ", a compressione",
    ", unter Zug": ", a trazione",
    "Allgemeines Abscheren: mit φ'_k und c'_k.": "[Schub:Sg] generale: con φ'_k e c'_k.",
    "Auf Zug trägt der Beton nichts.": "A trazione [Beton:il] non porta nulla.",
    "Bemessungswert auf Druck": "[Bemessungswert:Sg] a compressione",
    "Bemessungswert auf Zug": "[Bemessungswert:Sg] a trazione",
    "Bettung quer nahe dem Terrain abgemindert, z ab Terrain":
        (
            "[Bettung:Sg] trasversale ridotta vicino alla superficie del terreno, z dalla "
            "superficie del terreno"),
    "Bettung quer, je Meter Pfahl": "[Bettung:Sg] trasversale, per metro di [Pfahl:sg]",
    "Bettungskraft gegen Erdwiderstand": "Reazione del terreno rispetto alla [Erdwiderstand:sg]",
    "Biegesteifigkeit des Pfahls": "[Biegesteifigkeit:Sg] [Pfahl:del]",
    (
        "Biegewiderstand an Stützstellen der Normalkraft, dazwischen linear: er ist in N konkav, "
        "die Gerade liegt darunter"):
        (
            "[Biegewiderstand:Sg] nei punti di interpolazione [Normalkraft:del], lineare nel "
            "mezzo: è concava in N, la retta sta al di sotto"),
    "Biegewiderstand des Pfahls im Bruch": "[Biegewiderstand:Sg] [Pfahl:del] a [Bruch:sg]",
    "Biegewiderstand des Pfahls im Bruch, mit f_ck und f_yk":
        "[Biegewiderstand:Sg] [Pfahl:del] a [Bruch:sg], con f_ck e f_yk",
    "Biegewiderstand dort, η_i · M_Rd({mit} / η_i), zwischen den Stützstellen gelesen":
        (
            "[Biegewiderstand:Sg] in quel punto, η_i · M_Rd({mit} / η_i), letta tra i punti di "
            "interpolazione"),
    (
        "Biegewiderstand im Bruch, der kleinere: dazwischen ist er nicht kleiner, die Fläche der "
        "Widerstände ist konvex"):
        (
            "[Biegewiderstand:Sg] a [Bruch:sg], la minore: nel mezzo non è minore, la superficie "
            "delle [Widerstand:pl] è convessa"),
    "Breite des Stegs": "Larghezza [Steg:del]",
    (
        "Breite des Stegs: die Sehne des Kreises auf der Höhe des Druckgurts, die kleinste "
        "zwischen den Gurten"):
        (
            "Larghezza [Steg:del]: la corda del cerchio all’altezza del corrente compresso, la "
            "minore tra i correnti"),
    "Brüche": "[Bruch:Pl]",
    "Charakteristischer äusserer Widerstand": "[Widerstand:Sg] esterna caratteristica",
    "Dehnsteifigkeit des Pfahls": "[Steifigkeit:Sg] assiale [Pfahl:del]",
    "Dehnung im Bruchzustand auf {was}": "[Dehnung:Sg] a [Bruch:sg] a {was}",
    "Dehnung im Bruchzustand auf {was}, über den Querschnitt gleich":
        "[Dehnung:Sg] a [Bruch:sg] a {was}, uniforme sulla [Querschnitt:sg]",
    "Der Fuss drückt nur: auf Zug hat er keine Feder.":
        "Il piede lavora solo a compressione: a trazione non ha alcuna molla.",
    (
        "Der Fuss steht in {tiefe} m unter Terrain in Schicht {nummer}, {schicht.name}; sie reicht"
        " noch {rest} m tiefer."):
        (
            "Il piede si trova {tiefe} m sotto la superficie del terreno nello strato {nummer}, "
            "{schicht.name}; esso prosegue ancora {rest} m più in basso."),
    "Der Fuss trägt nicht: er hat keine Feder.": "Il piede non porta: non ha alcuna molla.",
    "Der Fuss trägt nicht: nur der Mantel.": "Il piede non porta: solo il fusto.",
    (
        "Der Pfahl gibt seine Last über den Mantel und den Fuss an den Boden ab. Am Mantel reibt "
        "er an jeder Schicht, durch die er geht; am Fuss drückt er auf die Schicht, in der er "
        "steht. Die Summe ist der charakteristische äussere Widerstand. Auf Zug trägt nur der "
        "Mantel. Der Bemessungswert folgt mit zwei Faktoren der Norm: der Umrechnungsfaktor η_a "
        "sagt, wie verlässlich der Widerstand bestimmt ist – aus einer Berechnung am wenigsten, "
        "aus einem statischen Versuch am meisten –, der Widerstandsbeiwert γ_M,a deckt die "
        "Streuung des Bodens und der Ausführung."):
        (
            "[Pfahl:Il] trasmette il suo [Last:sg] al terreno attraverso il fusto e il piede. "
            "Lungo il fusto attrita contro ogni strato che attraversa; al piede preme sullo strato"
            " in cui si trova. La somma è la [Widerstand:sg] esterna caratteristica. A trazione "
            "porta solo il fusto. [Bemessungswert:Il] risulta da due fattori [Norm:del]: il "
            "fattore di conversione η_a dice quanto affidabilmente è determinata la "
            "[Widerstand:sg] – meno da [Berechnung:un], più da una prova statica –, "
            "[Widerstandsbeiwert:il] γ_M,a copre la dispersione del terreno e dell’esecuzione."),
    "Der Pfahl ist nicht gehalten: keine Bettung und keine Feder am Fuss.":
        "[Pfahl:Il] non è trattenuto: [Bettung:nessun] e nessuna molla al piede.",
    (
        "Der Pfahl selbst muss die Kraft tragen, die er an den Boden abgibt. Sein Querschnitt "
        "trägt sie nach SIA 262: ganz gestaucht oder ganz gedehnt, jeder Werkstoff mit seinem "
        "Gesetz und bis zu seiner Grenze. Ganz gedrückt darf der Beton nur bis −ε_c1d gestaucht "
        "werden, und der Stahl darin nicht weiter. Der Umrechnungsfaktor η_i deckt, was die "
        "Herstellung im Boden dem Querschnitt antun kann, ohne dass man es sieht: Fehlstellen im "
        "Beton, verschobene Bewehrung."):
        (
            "[Pfahl:Il] stesso deve portare la forza che trasmette al terreno. La sua "
            "[Querschnitt:sg] la porta secondo la SIA 262: interamente accorciata o interamente "
            "allungata, ogni [Werkstoff:sg] con la sua legge e fino al suo limite. Interamente "
            "compresso, [Beton:il] può essere accorciato solo fino a −ε_c1d, e l’acciaio al suo "
            "interno non oltre. Il fattore di conversione η_i copre ciò che la realizzazione nel "
            "terreno può causare alla [Querschnitt:sg] senza che lo si veda: difetti [Beton:nel], "
            "[Bewehrung:sg] spostata."),
    (
        "Der Pfahl trägt die Querkraft wie der Steg eines Balkens: schräge Druckdiagonalen im "
        "Beton, die Wendel als Zugglied, die Längsstäbe als Gurt."):
        (
            "[Pfahl:Il] porta la [Querkraft:sg] come [Steg:il] di [Balken:un]: [Druckdiagonale:pl]"
            " inclinate [Beton:nel], la spirale come [Zugband:sg], le barre longitudinali come "
            "corrente."),
    "Der ganze Pfahl verschoben": "Tutto [Pfahl:il] spostato",
    "Der innere Widerstand quer braucht eine Kombination, die den Pfahl quer belastet.":
        (
            "La [Widerstand:sg] interna trasversale richiede una combinazione che solleciti "
            "[Pfahl:il] trasversalmente."),
    "Der kleinste Bruch: {bruch.was}": "La [Bruch:sg] minima: {bruch.was}",
    "Der äussere Widerstand quer braucht eine Kombination, die den Pfahl quer belastet.":
        (
            "La [Widerstand:sg] esterna trasversale richiede una combinazione che solleciti "
            "[Pfahl:il] trasversalmente."),
    "Die Brüche an ihrer ungünstigsten Lage, s ab Kopf":
        "Le [Bruch:pl] nella loro posizione più sfavorevole, s dalla testa",
    (
        "Die {zahl} Stäbe liegen gleichmässig auf diesem Kreis; sie verdrängen den Beton, in dem "
        "sie liegen."):
        (
            "Le {zahl} barre sono distribuite uniformemente su questo cerchio; esse sostituiscono "
            "[Beton:il] in cui si trovano."),
    "Drehfeder, Kopf nicht verschoben: aus k_h = K_HH − K_HM² / K_MM":
        "Molla rotazionale, testa non spostata: da k_h = K_HH − K_HM² / K_MM",
    "Druck|richtung": "compressione",
    "Zug|richtung": "trazione",
    "Ein Pfahlnachweis braucht mindestens eine Kombination.":
        "[Nachweis:Un] di [Pfahl:sg] richiede almeno una combinazione.",
    "Einbindung in die Schicht am Fuss": "Penetrazione nello strato al piede",
    (
        "Eingespannter Kopf: ein Gelenk am Kopf und darunter der Pfahl um s_r gedreht, oder ein "
        "zweites Gelenk in s_h; s ab Kopf"):
        (
            "Testa incastrata: [Gelenk:un] in testa e sotto [Pfahl:il] ruotato attorno a s_r, "
            "oppure una seconda [Gelenk:sg] in s_h; s dalla testa"),
    "Einwirkung gegen Widerstand auf {was}":
        "[Einwirkung:Sg] rispetto alla [Widerstand:sg] a {was}",
    "Einzugeben ist der kleinste Querschnitt längs des Pfahls (SIA 267:2013, 9.5.2.4.5).":
        "Va inserita la [Querschnitt:sg] minima lungo [Pfahl:il] (SIA 267:2013, 9.5.2.4.5).",
    (
        "Erddruck drainiert, vorne passiv und hinten aktiv: wirksame Spannungen, ohne Reibung am "
        "Pfahl"):
        (
            "[Erddruck:Sg] drenata, passiva davanti e attiva dietro: [Spannung:pl] efficaci, senza"
            " attrito [Pfahl:sul]"),
    "Erddruck undrainiert, vorne passiv und hinten aktiv: totale Spannungen":
        "[Erddruck:Sg] non drenata, passiva davanti e attiva dietro: [Spannung:pl] totali",
    (
        "Erdwiderstand am Pfahl, charakteristisch, z ab Terrain – geteilt an den Schichten, am "
        "Wasser und wo e_a null wird"):
        (
            "[Erdwiderstand:Sg] [Pfahl:sul], caratteristica, z dalla superficie del terreno – "
            "suddivisa agli strati, all’acqua e dove e_a si annulla"),
    "Erdwiderstand dort, charakteristisch": "[Erdwiderstand:Sg] in quel punto, caratteristica",
    (
        "Es trägt nur das Tragglied aus Stahl, aussen um die Abrostung Δt verkleinert (SIA "
        "267:2013, 9.5.2.4.8; 9.6.1.5.2)."):
        (
            "Porta solo l’elemento portante in acciaio, ridotto all’esterno [Abrostung:del] Δt "
            "(SIA 267:2013, 9.5.2.4.8; 9.6.1.5.2)."),
    "Feder am Fuss": "Molla al piede",
    "Feder am Fuss, in Schicht {nummer}: A_b · R / D mit R = {R} · E_s,k":
        "Molla al piede, nello strato {nummer}: A_b · R / D con R = {R} · E_s,k",
    "Feder am Mantel je Meter Pfahl, für Bohrpfähle":
        "Molla sul fusto per metro di [Pfahl:sg], per [Bohrpfahl:i]",
    "Federn am Kopf": "Molle in testa",
    "Federn je Schicht, charakteristisch, ohne Abminderung":
        "Molle per strato, caratteristiche, senza riduzione",
    "Fläche der Längsbewehrung": "Area [Längsbewehrung:del]",
    "Fläche des Fusses": "Area del piede",
    "Fläche des Pfahlquerschnitts": "Area [Querschnitt:del] [Pfahl:del]",
    "Fläche des Tragrohrs": "Area [Rohr:del]",
    "Fläche des Tragrohrs nach der Abrostung": "Area [Rohr:del] dopo la [Abrostung:sg]",
    "Fläche des Tragstabs": "Area della barra piena",
    "Fläche des Tragstabs nach der Abrostung": "Area della barra piena dopo la [Abrostung:sg]",
    "Form- und Tiefenfaktor": "Fattore di forma e di profondità",
    "Form- und Tiefenfaktor, abgelesen nach φ'_k und h/D":
        "Fattore di forma e di profondità, letto in funzione di φ'_k e h/D",
    (
        "Frei drehbarer Kopf: der ganze Pfahl um s_r gedreht, oder ein Gelenk in s_h; s ab Kopf, e"
        " = M_Ed / H_Ed"):
        (
            "Testa libera di ruotare: tutto [Pfahl:il] ruotato attorno a s_r, oppure [Gelenk:un] "
            "in s_h; s dalla testa, e = M_Ed / H_Ed"),
    "Gebetteter Stab: längs die Setzung w, quer die Verschiebung y":
        (
            "[Stab:Sg] su [Bettung:un]: in senso assiale [Setzung:il] w, in senso trasversale "
            "[Verschiebung:il] y"),
    (
        (
            "Gelöst mit finiten Elementen: Knoten an jeder Grenze einer Schicht und bei t_red, "
            "dazwischen gleich weit, längs mit linearem, quer mit kubischem Ansatz; die "
            "abgeminderte Bettung wächst in jedem Element linear. Mit dem charakteristischen "
            "Steifemodul (SIA 267:2013, 5.3.2.8), unter einer Probelast von 1 MN am Kopf – das "
            "System ist linear, jede Last gibt dieselbe Feder.")):
        (
            "Risolto con elementi finiti: [Knoten:pl] a ogni limite di strato e a t_red, "
            "equidistanti nel mezzo, con funzioni di forma lineari in senso assiale e cubiche in "
            "senso trasversale; la [Bettung:sg] ridotta cresce linearmente in ogni elemento. Con "
            "il modulo di [Steifigkeit:sg] caratteristico (SIA 267:2013, 5.3.2.8), sotto [Last:un] "
            "di prova di 1 MN in testa – il sistema è lineare, ogni [Last:sg] dà la stessa molla."),
    "H_Ed ist negativ: der Widerstand quer gilt in beide Richtungen, es zählt der Betrag.":
        (
            "H_Ed è negativo: la [Widerstand:sg] trasversale vale in entrambe le direzioni, conta "
            "il valore assoluto."),
    "Hebelarm der inneren Kräfte": "[Hebelarm:Sg] delle forze interne",
    "Innerer Pfahlwiderstand quer": "[Widerstand:Sg] interna trasversale [Pfahl:del]",
    "Innerer Widerstand quer": "[Widerstand:Sg] interna trasversale",
    "Innerer Widerstand quer – {k.name}": "[Widerstand:Sg] interna trasversale – {k.name}",
    "Innerer Widerstand quer – {pfahl.name}": "[Widerstand:Sg] interna trasversale – {pfahl.name}",
    (
        "Je Mechanismus leistet die Last dieselbe Arbeit, die Boden und Gelenke verzehren. s_r und"
        " s_h liegen dort, wo H am kleinsten wird, gesucht auf Knoten höchstens 1 cm auseinander; "
        "unter einem Gelenk steht der Pfahl still. Der kleinste Bruch ist R_tr,k."):
        (
            "Per ogni meccanismo [Last:il] compie lo stesso lavoro che il terreno e [Gelenk:i] "
            "dissipano. s_r e s_h si trovano dove H diventa minimo, cercati su [Knoten:pl] "
            "distanti al massimo 1 cm; sotto [Gelenk:un] [Pfahl:il] resta fermo. La [Bruch:sg] "
            "minima è R_tr,k."),
    (
        "K_HH, K_HM und K_MM bilden die Steifigkeitsmatrix des Kopfs: H = K_HH · y + K_HM · θ, M ="
        " K_HM · y + K_MM · θ. Das Moment dreht wie H, wenn es über dem Kopf angreift; K_HM ist "
        "darum negativ."):
        (
            "K_HH, K_HM e K_MM formano la matrice di [Steifigkeit:sg] della testa: H = K_HH · y + "
            "K_HM · θ, M = K_HM · y + K_MM · θ. [Moment:Il] ruota nello stesso verso di H quando "
            "agisce sopra la testa; K_HM è quindi negativo."),
    "Keine Kombination belastet den Pfahl quer.":
        "Nessuna combinazione sollecita [Pfahl:il] trasversalmente.",
    "Kohäsion am Fuss": "[Kohäsion:Sg] al piede",
    "Kohäsion für örtliches Abscheren": "[Kohäsion:Sg] per [Schub:il] locale",
    "Kopplung: das Moment am eingespannten Kopf je Verschiebung":
        "Accoppiamento: [Moment:il] in testa incastrata per [Verschiebung:sg] unitario",
    "Länge der Elemente, höchstens": "Lunghezza degli elementi, al massimo",
    "Längs: Setzung des Kopfs und Kraft am Fuss":
        "Assiale: [Setzung:sg] della testa e forza al piede",
    "Längszugkraft aus der Querkraft": "[Zugkraft:Sg] longitudinale dovuta alla [Querkraft:sg]",
    "Längszugkraft aus der Querkraft, je zur Hälfte an beiden Gurten: ein Zug in der Achse":
        (
            "[Zugkraft:Sg] longitudinale dovuta alla [Querkraft:sg], per metà a ciascun corrente: "
            "una trazione [Achse:nel]"),
    "Mantelreibung drainiert, σ'_v in der Mitte des Stücks":
        "[Mantelreibung:Sg] drenato, σ'_v al centro del tratto",
    "Mantelreibung je Stück": "[Mantelreibung:Sg] per tratto",
    "Mantelreibung undrainiert": "[Mantelreibung:Sg] non drenato",
    "Mantelreibung über die Länge": "[Mantelreibung:Sg] lungo la lunghezza",
    "Mantelwiderstand": "[Widerstand:Sg] del fusto",
    "Materialwiderstand auf Druck: Beton ohne die Stäbe, dazu die Stäbe":
        "[Widerstand:Sg] [Material:del] a compressione: [Beton:sg] senza le barre, più le barre",
    "Materialwiderstand auf {was}": "[Widerstand:Sg] [Material:del] a {was}",
    "Materialwiderstand auf {was}: nur der Stahl":
        "[Widerstand:Sg] [Material:del] a {was}: solo l’acciaio",
    "Moment am eingespannten Kopf unter H = 1 MN": "[Moment:Sg] in testa incastrata sotto H = 1 MN",
    "Moment gegen Biegewiderstand": "[Moment:Sg] rispetto alla [Biegewiderstand:sg]",
    "N_Ed ist negativ: der Pfahl wird gezogen, mit Z_Ed = −N_Ed.":
        "N_Ed è negativo: [Pfahl:il] è teso, con Z_Ed = −N_Ed.",
    "Normalkraft dort, Druck positiv": "[Normalkraft:Sg] in quel punto, compressione positiva",
    "Normalkraft mit der Längszugkraft": "[Normalkraft:Sg] con la [Zugkraft:sg] longitudinale",
    "Normalkraft, mit der der Querschnitt biegt":
        "[Normalkraft:Sg] con cui la [Querschnitt:sg] si inflette",
    "Oberkante der Schicht {i}": "Limite superiore dello strato {i}",
    "Pfahlsteifigkeit": "[Steifigkeit:Sg] [Pfahl:del]",
    (
        "Quer zur Achse hält den Pfahl der Boden neben ihm. Gibt der Boden nach, dreht oder "
        "verschiebt sich der ganze Pfahl, oder er knickt in einem Gelenk, wo das Moment so gross "
        "wird, wie er tragen kann. Die Querkraft, bei der das zuerst geschieht, ist der "
        "charakteristische Widerstand quer; der Bemessungswert folgt wie längs mit η_a und γ_M,a. "
        "Dazu darf der Pfahl den Boden nirgends stärker drücken, als dieser hält: die "
        "Bettungskraft aus der Steifigkeit gegen den Erdwiderstand, in jeder Tiefe."):
        (
            "Trasversalmente [Achse:al], [Pfahl:il] è trattenuto dal terreno accanto. Se il "
            "terreno cede, tutto [Pfahl:il] ruota o si sposta, oppure si piega in [Gelenk:un] dove"
            " [Moment:il] raggiunge quanto può portare. La [Querkraft:sg] alla quale ciò avviene "
            "per primo è la [Widerstand:sg] trasversale caratteristica; [Bemessungswert:il] segue "
            "come in senso assiale con η_a e γ_M,a. Inoltre [Pfahl:il] non deve premere in nessun "
            "punto il terreno più di quanto esso regga: la reazione del terreno dalla "
            "[Steifigkeit:sg] rispetto alla [Erdwiderstand:sg], a ogni profondità."),
    "Quer: am Kopf und die grössten Werte über die Tiefe, z ab Terrain":
        (
            "Trasversale: in testa e i valori massimi lungo la profondità, z dalla superficie del "
            "terreno"),
    "Querkraft am Kopf, als Betrag": "[Querkraft:Sg] in testa, in valore assoluto",
    "Querkraft gegen Querkraftwiderstand": "[Querkraft:Sg] rispetto alla [Querkraftwiderstand:sg]",
    "Querkraft gegen Widerstand quer": "[Querkraft:Sg] rispetto alla [Widerstand:sg] trasversale",
    "Querkraftwiderstand des Tragglieds: der Stahl fliesst auf Schub bei f_yd / √3":
        (
            "[Querkraftwiderstand:Sg] dell’elemento portante: l’acciaio snerva a [Schub:sg] a f_yd"
            " / √3"),
    "Querschnitt der Wendel": "[Querschnitt:Sg] della spirale",
    "Querschnitt des Tragglieds": "[Querschnitt:Sg] dell’elemento portante",
    "Querschnitt des Tragglieds nach der Abrostung – aus dem inneren Widerstand":
        (
            "[Querschnitt:Sg] dell’elemento portante dopo la [Abrostung:sg] – dalla "
            "[Widerstand:sg] interna"),
    (
        "R_a,k ist eingegeben, Grundlage: {grundlage}. Er ist der kleinste gemessene Wert (SIA "
        "267:2013, 9.4.4.1.6)."):
        (
            "R_a,k è inserito, base: {grundlage}. È il valore minimo misurato (SIA 267:2013, "
            "9.4.4.1.6)."),
    "Radius des Bewehrungskreises": "Raggio del cerchio [Bewehrung:del]",
    "Radius des Kreises, auf dem die Längsstäbe liegen":
        "Raggio del cerchio su cui si trovano le barre longitudinali",
    "Radius des Kreises, auf dem die Längsstäbe liegen – aus dem inneren Widerstand":
        (
            "Raggio del cerchio su cui si trovano le barre longitudinali – dalla [Widerstand:sg] "
            "interna"),
    "Reibungswinkel am Fuss": "[Reibungswinkel:Sg] al piede",
    "Reibungswinkel für örtliches Abscheren": "[Reibungswinkel:Sg] per [Schub:il] locale",
    "Spannung im Beton auf Druck, als Betrag":
        "[Spannung:Sg] [Beton:nel] a compressione, in valore assoluto",
    "Spitzendruck, drainiert": "[Spitzendruck:Sg], drenata",
    "Spitzendruck, undrainiert": "[Spitzendruck:Sg], non drenata",
    "Spitzenwiderstand": "[Widerstand:Sg] al piede",
    "Statische Höhe des Pfahls": "[statische Höhe:Sg] [Pfahl:del]",
    "Statische Höhe: bis zum Schwerpunkt der Stäbe in der gezogenen Hälfte":
        "[statische Höhe:Sg]: fino [Schwerpunkt:al] delle barre nella metà tesa",
    "Steifigkeit – {pfahl.name}": "[Steifigkeit:Sg] – {pfahl.name}",
    "Tiefe des Fusses": "Profondità del piede",
    "Tiefe unter Terrain, wo das Moment dem Biegewiderstand am nächsten kommt":
        (
            "Profondità sotto la superficie del terreno dove [Moment:il] si avvicina di più alla "
            "[Biegewiderstand:sg]"),
    "Tiefe unter Terrain, wo die Bettungskraft dem Erdwiderstand am nächsten kommt":
        (
            "Profondità sotto la superficie del terreno dove la reazione del terreno si avvicina "
            "di più alla [Erdwiderstand:sg]"),
    "Tiefe unter Terrain, wo die Querkraft dem Widerstand am nächsten kommt":
        (
            "Profondità sotto la superficie del terreno dove la [Querkraft:sg] si avvicina di più "
            "alla [Widerstand:sg]"),
    "Tragfähigkeitsfaktor undrainiert, abgelesen nach L/D, höchstens 9":
        "[Tragfähigkeitsfaktor:Sg] non drenato, letto in funzione di L/D, al massimo 9",
    "Tragfähigkeitsfaktor, undrainiert": "[Tragfähigkeitsfaktor:Sg], non drenato",
    "Umfang des Pfahls": "Perimetro [Pfahl:del]",
    "Verformungen und Schnittkräfte je Kombination":
        "[Verformung:Pl] e [Schnittgrösse:pl] per combinazione",
    "Steifemodul der Tragsicherheit: hier führt zu wenig Steifigkeit zum Versagen":
        (
            "Modulo di [Steifigkeit:sg] per la [Tragsicherheit:sg]: qui una [Steifigkeit:sg] troppo"
            " bassa porta [Bruch:al]"),
    "Verschiebung des eingespannten Kopfs unter H = 1 MN":
        "[Verschiebung:Sg] della testa incastrata sotto H = 1 MN",
    "Verschiebung des frei drehbaren Kopfs unter H = 1 MN":
        "[Verschiebung:Sg] della testa libera di ruotare sotto H = 1 MN",
    "Widerstand der Druckdiagonalen": "[Widerstand:Sg] [Druckdiagonale:dei]",
    "Widerstand der Druckdiagonalen{wo}": "[Widerstand:Sg] [Druckdiagonale:dei]{wo}",
    "Widerstand der Wendel": "[Widerstand:Sg] della spirale",
    "Widerstand der Wendel{wo}: 70 % senkrechter Bügel":
        "[Widerstand:Sg] della spirale{wo}: 70 % di [Bügel:pl] verticali",
    "Widerstandsbeiwert quer": "[Widerstandsbeiwert:Sg] trasversale",
    "Wirksame Schubfläche": "Area di [Schub:sg] efficace",
    "Wirksame Schubfläche des runden Tragglieds":
        "Area di [Schub:sg] efficace dell’elemento portante circolare",
    "Wirksame Spannung am Fuss": "[Spannung:Sg] efficace al piede",
    (
        "h/D = {h_d:.2f} liegt ausserhalb von Bild 12.4 ({von:g} bis {bis:g}): X gilt am Rand, zu "
        "gross."):
        (
            "h/D = {h_d:.2f} è al di fuori della fig. 12.4 (da {von:g} a {bis:g}): X vale al "
            "limite, troppo grande."),
    "h/D = {h_d:.2f} liegt ausserhalb von Bild 12.4 ({von:g} bis {bis:g}): X gilt am Rand.":
        "h/D = {h_d:.2f} è al di fuori della fig. 12.4 (da {von:g} a {bis:g}): X vale al limite.",
    (
        "φ'_k = {phi:.1f}° liegt ausserhalb von Bild 12.4 ({von:g}° bis {bis:g}°): X gilt am Rand,"
        " zu gross."):
        (
            "φ'_k = {phi:.1f}° è al di fuori della fig. 12.4 (da {von:g}° a {bis:g}°): X vale al "
            "limite, troppo grande."),
    "φ'_k = {phi:.1f}° liegt ausserhalb von Bild 12.4 ({von:g}° bis {bis:g}°): X gilt am Rand.":
        (
            "φ'_k = {phi:.1f}° è al di fuori della fig. 12.4 (da {von:g}° a {bis:g}°): X vale al "
            "limite."),
    "z = {z:g} m liegt unter der untersten Schicht.":
        "z = {z:g} m si trova sotto lo strato più profondo.",
    "Äusserer Widerstand auf Druck, charakteristisch":
        "[Widerstand:Sg] esterna a compressione, caratteristica",
    "Äusserer Widerstand auf Zug, charakteristisch: nur der Mantel":
        "[Widerstand:Sg] esterna a trazione, caratteristica: solo il fusto",
    "Äusserer Widerstand quer – {k.name}": "[Widerstand:Sg] esterna trasversale – {k.name}",
    "Äusserer Widerstand quer – {pfahl.name}": "[Widerstand:Sg] esterna trasversale – {pfahl.name}",
    "Äusserer Widerstand quer, charakteristisch":
        "[Widerstand:Sg] esterna trasversale, caratteristica",
    (
        "Örtliches Abscheren: bis der Boden am Fuss ganz bricht, müsste sich der Pfahl stark "
        "setzen. Darum zählen nur 2/3 von φ'_k und c'_k ({kap})."):
        (
            "[Schub:Sg] locale: prima che il terreno al piede si rompa del tutto, [Pfahl:il] "
            "dovrebbe cedere fortemente. Per questo contano solo 2/3 di φ'_k e c'_k ({kap})."),
    (
        "Auf Zug trägt nur der Mantel, mit derselben Mantelreibung wie auf Druck – nach Vorgabe, "
        "nicht nachgeschlagen. Ein Zugpfahl muss die Zugkraft über seine ganze Länge tragen (SIA "
        "267:2013, 9.5.3.4.2)."):
        (
            "A trazione porta solo il fusto, con lo stesso [Mantelreibung:sg] che a compressione –"
            " per impostazione, non verificato [Norm:nel]. [Pfahl:Un] a trazione deve portare "
            "[Zugkraft:il] su tutta la sua lunghezza (SIA 267:2013, 9.5.3.4.2)."),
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
            "[Pfahl:Il] sta nel terreno come [Stab:un] su molle. In senso assiale lo trattengono "
            "l’attrito sul fusto e la pressione al piede; in senso trasversale preme contro il "
            "terreno accanto. La rigidità delle molle deriva dal modulo di [Steifigkeit:sg] degli "
            "strati: al fusto e al piede secondo Cassan, in senso trasversale secondo [Norm:il]. "
            "Le molle in testa – quanto essa cede, si sposta e ruota sotto [Last:un] – servono "
            "alla modellazione [Tragwerk:del] soprastante; valgono con il modulo caratteristico. "
            "Per [Schnittgrösse:i] [Norm:il] usa un modulo minore: in un terreno più tenero "
            "[Pfahl:il] cede di più e si inflette maggiormente."),
    "Erdwiderstand je Meter Pfahl: vor dem schmalen Pfahl auf der dreifachen Breite":
        (
            "[Erdwiderstand:Sg] per metro di [Pfahl:sg]: davanti [Pfahl:al] stretto, su una "
            "larghezza tripla"),
    "Hebel des Moments über dem Kopf": "[Hebelarm:Sg] [Moment:del] sopra la testa",
    "Ohne Querkraft am Kopf kein Widerstand quer: das Moment allein prüft nur die Bettungskraft.":
        (
            "Senza [Querkraft:sg] in testa, [Widerstand:nessun] trasversale: [Moment:il] da solo "
            "controlla solo la reazione del terreno."),
    "Querschnitt der Wendel: sie kreuzt den Schnitt zweimal":
        "[Querschnitt:Sg] della spirale: essa taglia la [Schnitt:sg] in due punti",
    "q_b,k aus der Schicht am Fuss (Kap. 12.5)": "q_b,k dallo strato al piede (cap. 12.5)",
    "Örtliches Abscheren: 2/3 von φ'_k und c'_k (Kap. 9.2.7, 12.5)":
        "[Schub:Sg] locale: 2/3 di φ'_k e c'_k (cap. 9.2.7, 12.5)",
    "N_Ed ≤ R_a,d und N_Ed ≤ R_i,d": "N_Ed ≤ R_a,d e N_Ed ≤ R_i,d",
    "eingegeben": "inserito",
    "q_s,k = K · σ'_v · tan δ oder α · s_u,k ({kap})":
        "q_s,k = K · σ'_v · tan δ o α · s_u,k ({kap})",
    "frei drehbar": "libero di ruotare",
    "rau etwa 1": "ruvido circa 1",
    "γ_M,a quer": "γ_M,a trasversale",
    "allgemein": "generale",
    "Raumlast der # unter dem Grundwasser": "[Raumlast:Sg] di # sotto [Grundwasser:il]",
    "Raumlast der # über dem Grundwasser": "[Raumlast:Sg] di # sopra [Grundwasser:il]",
    "Steifemodul der #, charakteristisch": "Modulo di [Steifigkeit:sg] di #, caratteristico",
    (
        "Steifemodul: am Mantel die Feder {knapp_buch_cassan_mantel}·E_s,k, am Fuss "
        "{knapp_buch_cassan_fuss}·E_s,k (Cassan, {buch.KAP_FEDERN}), quer k_s = E_s,k/D (SIA "
        "267:2013, 9.5.4.5, (53)); in der Tragsicherheit E_s,k/{GAMMA_E:.1f} ({GAMMA_E_REFERENZ})"):
        (
            "Modulo di [Steifigkeit:sg]: sul fusto la molla {knapp_buch_cassan_mantel}·E_s,k, al "
            "piede {knapp_buch_cassan_fuss}·E_s,k (Cassan, {buch.KAP_FEDERN}), trasversalmente k_s"
            " = E_s,k/D (SIA 267:2013, 9.5.4.5, (53)); per [Tragsicherheit:il] E_s,k/{GAMMA_E:.1f}"
            " ({GAMMA_E_REFERENZ})"),
    (
        "Wirksame Spannung aus dem Gewicht des Bodens darüber, je Schicht über dem Grundwasser mit"
        " γ, darunter mit γ_g"):
        (
            "[Spannung:Sg] efficace dovuta al peso [Boden:del] soprastante, per strato con γ sopra"
            " [Grundwasser:il] e con γ_g al di sotto"),
    (
        "ab Oberkante Terrain bis zum höchsten Grundwasserspiegel; darunter zählt in den Schichten"
        " γ_g − γ_w"):
        (
            "dalla superficie del terreno fino [Grundwasserspiegel:al] più alto; al di sotto, "
            "negli strati conta γ_g − γ_w"),
    "die Raumlasten des Bodens über und unter dem Wasser; darunter zählt γ_g − γ_w":
        "[Raumlast:i] [Boden:del] sopra e sotto l’acqua; al di sotto conta γ_g − γ_w",
    (
        "je Schicht ein Boden aus den Materialien: seine Raumlasten, seine Festigkeit und sein "
        "Steifemodul gelten für die Schicht"):
        (
            "per strato [Boden:un] scelto tra [Material:i]: i suoi [Raumlast:pl], la sua "
            "[Scherfestigkeit:sg] e il suo modulo di [Steifigkeit:sg] valgono per lo strato"),
}
