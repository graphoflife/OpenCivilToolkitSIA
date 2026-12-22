# Die Sätze aus web/js/qa*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Nulllinie": "[Nulllinie:Sg]",
    "Überdeckung beachten": "Respecter [Betonüberdeckung:le]",
    (
        "Die Bewehrung so verschieben, dass sie mit ihrem Radius gerade ganz in der Überdeckung "
        "liegt"):
        (
            "Déplacer [Bewehrung:le] pour que, rayon compris, elle respecte tout juste "
            "[Betonüberdeckung:le]"),
    "Fläche bilden": "Créer une surface",
    (
        "Die geschlossenen Hilfslinien werden eine {entsteht} – wie die Vorgabe des Werkzeugs "
        "Polygon"):
        (
            "Les lignes auxiliaires fermées deviennent {entsteht} – comme le réglage par défaut de"
            " l’outil Polygone"),
    "Die Zeichnung wird noch geprüft – gleich noch einmal.":
        "[Zeichnung:Le] est encore en cours de contrôle – réessayer dans un instant.",
    "Die Bewehrung liegt schon in der Überdeckung.":
        "[Bewehrung:Le] respecte déjà [Betonüberdeckung:le].",
    "Für diese Bewehrung gilt keine Überdeckung, oder das Polygon ist dafür zu klein.":
        (
            "[Betonüberdeckung:Aucun] ne s’applique à cette [Bewehrung:sg], ou le polygone est "
            "trop petit pour cela."),
    "Das System, dessen Stellen Lastfälle dieser Analyse sind – leer: keines":
        "Le système dont les positions sont des [Lastfall:pl] de cette analyse – vide : aucun",
    "Kein System gewählt – die Analyse rechnet nur ihre eigenen Lastfälle.":
        "Aucun système choisi – l’analyse ne calcule que ses propres [Lastfall:pl].",
    "Noch kein Balkensystem im Projekt.": "Pas encore [Balkensystem:de] dans [Projekt:le].",
    "kein System": "aucun système",
    "wird gerechnet": "[Berechnung:sg] en cours",
    "{n} {n:Stelle|Stellen}": "{n} {n:position|positions}",
    "keine Stelle": "aucune position",
    "Aus dem Balken­system": "Depuis [Balkensystem:le]",
    "Lastfälle aus dem Balkensystem": "[Lastfall:Pl] issus [Balkensystem:du]",
    "N, V in kN · M, T in kNm": "N, V en kN · M, T en kNm",
    (
        "alle mit dieser Analyse als Querschnitt – auch einer, der später dazukommt – oder "
        "gewählte, mit welchem Querschnitt auch immer"):
        (
            "toutes celles qui ont cette analyse pour [Querschnitt:sg] – même une qui s’ajoute "
            "plus tard – ou celles choisies, quelle que soit [Querschnitt:le]"),
    "Stellen": "Positions",
    (
        "je Kombination über die Stäbe zusammen; was überall null ist, gibt keine, und eine "
        "Stelle, die mehreres zugleich ist, steht einmal da"):
        (
            "par combinaison, sur l’ensemble [Stab:des] ; ce qui est nul partout n’en donne "
            "aucune, et une position qui est plusieurs à la fois n’apparaît qu’une fois"),
    (
        "wo eine Schnittgrösse springt, sagt der Name die Seite: links zum Anfang des Stabs hin, "
        "rechts zu seinem Ende; gilt der Extremwert auf beiden Seiten, zählen beide"):
        (
            "là où [Schnittgrösse:un] fait un saut, le nom indique le côté : gauche vers le début "
            "de [Stab:le], droite vers sa fin ; si la valeur extrême vaut des deux côtés, les deux"
            " comptent"),
    (
        "der Querschnitt vom Anfang des Stabs her gesehen, unten auf der gestrichelten Faser: M_z "
        "und V_y kehren sich um"):
        (
            "[Querschnitt:le] observée depuis le début de [Stab:le], la fibre en traitillé en "
            "bas : M_z et V_y changent de signe"),
    "nur die Kombinationen des Systems, nicht seine einzelnen Lastfälle":
        "seulement les combinaisons du système, pas ses [Lastfall:pl] individuels",
    "{name} – eben": "{name} – plan",
    "{name} – räumlich": "{name} – spatial",
    "Welche Stäbe des Systems ihre Stellen geben":
        "Quelles [Stab:pl] du système fournissent leurs positions",
    "Das System hat noch keinen Stab.": "Le système n’a pas encore [Stab:de].",
    "Stab {kennung}": "[Stab:Sg] {kennung}",
    "Die Stellen stehen da, sobald die Analyse rechnet.":
        "Les positions apparaissent dès que l’analyse calcule.",
    "Wird gerechnet …": "[Berechnung:Sg] en cours …",
    "Gerechnet: {staebe}.": "Calculé : {staebe}.",
    "Hinterschnittenes Blech: t = {dicke} mm, e = {e} mm, A = {a} mm² über die Breite b":
        "[Blech:Sg] à profil rentrant : t = {dicke} mm, e = {e} mm, A = {a} mm² sur la largeur b",
    "Offenes Blech: t = {dicke} mm, e = {e} mm, A = {a} mm² über die Breite b":
        "[Blech:Sg] à profil ouvert : t = {dicke} mm, e = {e} mm, A = {a} mm² sur la largeur b",
    "Ecke": "[Ecke:Sg]",
    "{name}: {stahl}, verschmiert": "{name} : {stahl}, réparti",
    "Stäbe {stahl}": "[Stab:Pl] {stahl}",
    "verschmiert {stahl}": "réparti {stahl}",
    "Spannglieder {stahl}": "[Spannglied:Pl] {stahl}",
    "S: y = {y} mm, z = {z} mm · Masse in mm": "S : y = {y} mm, z = {z} mm · cotes en mm",
    "Bruchzustand {name}": "État de [Bruch:sg] {name}",
    "ε = {eps} ‰ (Zug)": "ε = {eps} ‰ (traction)",
    "ε = {eps} ‰ (Druck)": "ε = {eps} ‰ (compression)",
    "ε = {eps} ‰ – die Dehnung des Betons an seiner Stelle":
        "ε = {eps} ‰ – [Dehnung:le] [Beton:du] à sa position",
    "Druckzone, x = {x} mm": "[Druckzone:Sg], x = {x} mm",
    "Stab gezogen": "[Stab:Sg] tendue",
    "Stab gedrückt": "[Stab:Sg] comprimée",
    "Schubfluss {name}": "[Schubfluss:Sg] {name}",
    "Pfeile: Schubfluss q in kN/m, in seiner Richtung":
        "Vecteurs : [Schubfluss:sg] q en kN/m, dans son sens",
    "Geneigte Spannglieder: V_p = {v} kN – die Wände tragen V_z − V_p":
        "[Spannglied:Pl] inclinés : V_p = {v} kN – [Wand:les] reprennent V_z − V_p",
    "Grösse auf der senkrechten Achse": "Grandeur sur [Achse:le] vertical",
    "Grösse auf der waagrechten Achse": "Grandeur sur [Achse:le] horizontal",
    "Einachsig: M_y über N, die Nulllinie bleibt waagrecht; M_z zählt nicht.":
        "Uniaxial : M_y en fonction de N, [Nulllinie:le] reste horizontal ; M_z ne compte pas.",
    "x-Achse": "[Achse:Sg] x",
    "y-Achse": "[Achse:Sg] y",
    "bei {zeichen} =": "pour {zeichen} =",
    "Fester Wert von {zeichen} in {einheit}; die Fläche wird dort geschnitten":
        "Valeur fixe de {zeichen} en {einheit} ; la surface y est coupée",
    "Bei {schnitt} gibt es keinen Bruchzustand":
        "Pour {schnitt}, il n’y a pas d’état de [Bruch:sg]",
    "Kein Bruchzustand": "Pas d’état de [Bruch:sg]",
    "Die Ebene trifft die Fläche der Widerstände nicht.":
        "Le plan ne rencontre pas la surface [Widerstand:des].",
    "Interaktionsdiagramm {y} über {x}": "[Diagramm:Sg] d’interaction {y} en fonction de {x}",
    "liegt nicht in dieser Ebene ({groesse} = {wert})":
        "ne se trouve pas dans ce plan ({groesse} = {wert})",
    "Klick: Schnitt durch diesen Lastfall ({groesse} = {wert})":
        "Clic : [Schnitt:sg] par ce [Lastfall:sg] ({groesse} = {wert})",
    "Bruchzustände, Nulllinie waagrecht": "États de [Bruch:sg], [Nulllinie:sg] horizontal",
    "Bruchzustände bei {schnitt}": "États de [Bruch:sg] pour {schnitt}",
    "blass: anderes {groesse} – Klick legt den Schnitt durch ihn":
        "pâle : autre {groesse} – un clic y place [Schnitt:le]",
    "– – –  Weg zum Widerstand des Nachweises":
        "– – –  Chemin vers [Widerstand:le] de [Nachweis:le]",
    "Kein Interaktionsdiagramm.": "Pas [Diagramm:de] d’interaction.",
    "Der Schnitt für die neuen Achsen wird gerechnet …":
        "[Berechnung:Sg] de [Schnitt:le] pour les nouveaux [Achse:pl] en cours …",
    "Interaktionsdiagramm": "[Diagramm:Sg] d’interaction",
    "Lastfall wählen": "Choisir [Lastfall:un]",
    "Diagramme werden gerechnet …": "[Berechnung:Sg] [Diagramm:des] en cours …",
    "(mit Längszugkraft)": "(avec [Zugkraft:sg] longitudinale)",
    "wird nachgeführt …": "mise à jour …",
    "Bruchzustand": "État de [Bruch:sg]",
    "Kein Bruchzustand.": "Pas d’état de [Bruch:sg].",
    (
        "Überdeckung c: das Polygon erscheint so weit nach innen gerückt – eine Aussparung nach "
        "aussen –, mit Ecken zum Fangen. 0: nicht. Rechnet nicht mit."):
        (
            "[Betonüberdeckung:Sg] c : le polygone apparaît décalé d’autant vers l’intérieur – "
            "[Aussparung:un] vers l’extérieur –, avec [Ecke:des] pour l’accrochage. 0 : non. Sans "
            "effet sur les [Ergebnis:pl]."),
    "Flächen": "Surfaces",
    "Die Überdeckung ist zu gross: vom Polygon bleibt nichts übrig.":
        "[Betonüberdeckung:Le] est trop grand : il ne reste rien du polygone.",
    "Fläche {material}": "Surface {material}",
    "Punktbewehrung": "[Bewehrung:Sg] ponctuelle",
    "Stab ⌀{d}": "[Stab:Sg] ⌀{d}",
    "{n} ⌀{d} @ {teilung} (gewählt {gewaehlt})": "{n} ⌀{d} @ {teilung} (choisi {gewaehlt})",
    "Eine Stahlfläche, über die Linie verschmiert": "Une aire d’acier, répartie sur la ligne",
    "n Stäbe, gleich verteilt": "n [Stab:pl], réparties uniformément",
    "Stäbe im Abstand s – gerundet auf einen, der aufgeht":
        "[Stab:Pl] à l’entraxe s – arrondi à une valeur qui tombe juste",
    (
        "Die gewählten unterscheiden sich in der Art – erst eine wählen, dann gelten ihre Felder "
        "für alle."):
        (
            "Les éléments choisis diffèrent par leur type – choisir d’abord un type, ses champs "
            "valent alors pour tous."),
    "Wie die Stäbe auf der Linie verteilt sind": "Comment [Stab:les] sont réparties sur la ligne",
    "Wie die Stahlfläche angegeben ist": "Comment l’aire d’acier est indiquée",
    "Stahlfläche der ganzen Linie": "Aire d’acier de toute la ligne",
    "Gewünschte Teilung": "[Teilung:Sg] souhaité",
    "Abstand der Stäbe": "Entraxe [Stab:des]",
    "Länge, über die die Stäbe liegen – leer: die der Linie":
        "Longueur sur laquelle se trouvent [Stab:les] – vide : celle de la ligne",
    "Die verschmierte Stahlfläche L/s · π⌀²/4 – vom Kern gerechnet":
        "L’aire d’acier répartie L/s · π⌀²/4 – calculée par [Kern:le]",
    "Starteisen": "[Stab:Sg] initiale",
    "Ein Stab genau am Anfang der Linie – aus: der Anfang bleibt frei":
        "[Stab:Un] exactement au début de la ligne – désactivé : le début reste libre",
    "Endeisen": "[Stab:Sg] finale",
    "Ein Stab genau am Ende der Linie – aus: das Ende bleibt frei":
        "[Stab:Un] exactement à la fin de la ligne – désactivé : la fin reste libre",
    "Linienbewehrung": "[Bewehrung:Sg] linéaire",
    "Dicke der Schubwand": "Épaisseur de [Schubwand:le]",
    "Bügel ⌀": "[Bügel:Sg] ⌀",
    "Bügeldurchmesser; 0: ohne Bügel": "Diamètre [Bügel:des] ; 0 : sans [Bügel:pl]",
    "Bügelteilung in Längsrichtung": "[Teilung:Sg] [Bügel:des] dans le sens longitudinal",
    "Schnitte|buegel": "Brins",
    "Wie viele Bügelschenkel die Wand kreuzen": "Combien de brins [Bügel:de] traversent [Wand:le]",
    (
        "Das Holz rechnet linear, mit den Bemessungswerten der Norm und dem η_w der Feuchteklasse "
        "– ein stossartiger Fall dazu mit η_t."):
        (
            "[Holz:Le] est calculé linéairement, avec [Bemessungswert:les] de [Norm:le] et le η_w "
            "de [Feuchteklasse:le] – un cas de choc en plus avec η_t."),
    "Dauer der Einwirkung – stossartig hebt die Bemessungswerte des Holzes":
        "Durée de [Einwirkung:le] – le choc relève [Bemessungswert:les] [Holz:du]",
    "einachsig": "uniaxial",
    "Nur um y: die Nulllinie bleibt waagrecht; M_z und V_y zählen nicht":
        "Autour de y seulement : [Nulllinie:le] reste horizontal ; M_z et V_y ne comptent pas",
    "zweiachsig": "biaxial",
    "N, M_y und M_z gleichzeitig: die Nulllinie liegt schief":
        "N, M_y et M_z simultanément : [Nulllinie:le] est incliné",
    "Nur um y gebogen oder um beide Achsen":
        "Fléchi autour de y seulement ou autour des deux [Achse:pl]",
    "Längsschub nach SIA 264": "[Längsschub:Sg] selon SIA 264",
    "Längs­schub": "[Längsschub:Sg]",
    "aus dem Datenblatt des Blechs, aus Versuchen ermittelt – k darf negativ sein":
        "selon la fiche technique de [Blech:le], déterminés par essais – k peut être négatif",
    (
        "gleichmässige Last: ein Viertel der Spannweite; zwei Einzellasten: ihr Abstand a vom "
        "Auflager"):
        (
            "[Last:sg] uniforme : un quart de [Spannweite:le] ; deux [Einzellast:pl] : leur "
            "distance a [Auflager:au]"),
    "Feld|balken": "[Feld:Sg]",
    "durchlaufend gilt das Endfeld als Einfeld mit 0.9 L, ein Innenfeld mit 0.8 L (5.4.3.5)":
        (
            "en cas de continuité, [Feld:le] de rive compte comme [Feld:un] isostatique de 0.9 L, "
            "[Feld:un] intérieure de 0.8 L (5.4.3.5)"),
    "bis 26 muss die Durchbiegung nicht gerechnet werden (5.4.4.3)":
        "jusqu’à 26, [Durchbiegung:le] n’a pas besoin d’être calculée (5.4.4.3)",
    "Beiwert m der m-k-Methode, aus dem Datenblatt des Blechs (28)":
        "Coefficient m de [Verfahren:le] m-k, selon la fiche technique de [Blech:le] (28)",
    "Beiwert k der m-k-Methode, aus dem Datenblatt des Blechs (28) – er darf negativ sein":
        (
            "Coefficient k de [Verfahren:le] m-k, selon la fiche technique de [Blech:le] (28) – il"
            " peut être négatif"),
    "Spannweite des Felds – für die Schublänge und die Schlankheit L/d_p":
        (
            "[Spannweite:Sg] de [Feld:le] – pour [Spannweite:le] de [Schub:sg] et [Schlankheit:le]"
            " L/d_p"),
    "Abstand der beiden Einzellasten vom nächsten Auflager, höchstens L/2 – die Schublänge":
        (
            "Distance des deux [Einzellast:pl] [Auflager:au] le plus proche, au plus L/2 – "
            "[Spannweite:le] de [Schub:sg]"),
    "Wo das Feld der Decke liegt – danach die Spannweite für den Längsschub":
        "Où se trouve [Feld:le] [Decke:du] – elle fixe [Spannweite:le] pour [Längsschub:le]",
    "Wie die Last auf dem Feld steht – danach die Schublänge":
        "Comment [Last:le] est placée sur [Feld:le] – elle fixe [Spannweite:le] de [Schub:sg]",
    "{fehlt} – bis dahin wird der Längsschub nicht nachgewiesen.":
        "{fehlt} – d’ici là, [Längsschub:le] n’est pas vérifié.",
    "Stahlprofil": "[Profil:Sg] en acier",
    "Gespiegelt an der senkrechten Achse durch die Mitte – beim U der Rücken rechts":
        (
            "En miroir autour de [Achse:le] vertical passant par le centre – pour un U, le dos à "
            "droite"),
    "Um die Mitte gedreht, gegen den Uhrzeigersinn":
        "Tourné autour du centre, dans le sens antihoraire",
    "Gespiegelt": "En miroir",
    (
        "Die gewählten sind verschiedene Profile – eine Reihe wählen, dann gilt für alle ihr "
        "kleinstes, beim Vollstahl seine Vorgabe."):
        (
            "Les éléments choisis sont des [Profil:pl] différents – choisir une série : son plus "
            "petit vaut alors pour tous, pour l’acier plein sa valeur par défaut."),
    "Der Pfeil zeigt links der Zeichenrichtung": "La pointe indique la gauche du sens du tracé",
    "Der Pfeil zeigt rechts der Zeichenrichtung": "La pointe indique la droite du sens du tracé",
    "Pfeil": "Pointe",
    "Wohin der Pfeil zeigt: auf den Teil, den der Schnitt abtrennt":
        "Où la pointe est dirigée : vers la partie que [Schnitt:le] sépare",
    "b_i = {breite} mm · A′ = {flaeche} mm² abgetrennt":
        "b_i = {breite} mm · A′ = {flaeche} mm² séparés",
    (
        "Eine Strecke quer durch den Querschnitt. Der Pfeil zeigt auf den Teil, den sie abtrennt –"
        " zuerst links der Zeichenrichtung; gewählt dreht ihn der Schalter um. Gerechnet wird mit "
        "ihm der Schubfluss, in der Kachel «Schubfluss»."):
        (
            "Un segment à travers [Querschnitt:le]. La pointe indique la partie qu’il sépare – "
            "d’abord à gauche du sens du tracé ; une fois sélectionné, le sélecteur l’inverse. Il "
            "sert à calculer [Schubfluss:le], dans la vignette « [Schubfluss:Sg] »."),
    (
        "Schnitt: eine Strecke quer durch den Querschnitt – der Pfeil zeigt auf den Teil, durch "
        "dessen Rand der Schubfluss geht"):
        (
            "[Schnitt:Sg] : un segment à travers [Querschnitt:le] – la pointe indique la partie "
            "par [Rand:le] de laquelle passe [Schubfluss:le]"),
    "die Länge, auf der der Schnitt Material von Material trennt":
        "la longueur sur laquelle [Schnitt:le] sépare [Material:sg] de [Material:sg]",
    "kein Schnitt": "[Schnitt:aucun]",
    "Normalkraft – Zug positiv": "[Normalkraft:Sg] – traction positive",
    "Moment um y – positiv zieht es unten":
        "[Moment:Sg] autour de y – positif, il tend la fibre inférieure",
    "{titel}, in {einheit}": "{titel}, en {einheit}",
    "Bezeichnung des Lastfalls": "Désignation [Lastfall:du]",
    "Lastfall entfernen": "Supprimer [Lastfall:le]",
    (
        "Je Schnitt der Zeichnung und je Lastfall: der Schubfluss v, die Kraft je Meter, die durch"
        " den Schnitt in den abgetrennten Teil geht, und τ = v/b_i über seine Länge im Material. "
        "Nur die Einwirkung, ohne Widerstand. Die Ergebnisse stehen in der Zusammenfassung."):
        (
            "Pour chaque [Schnitt:sg] [Zeichnung:du] et chaque [Lastfall:sg] : [Schubfluss:le] v, "
            "la force par mètre qui passe par [Schnitt:le] dans la partie séparée, et τ = v/b_i "
            "sur sa longueur dans [Material:le]. Seulement [Einwirkung:le], sans [Widerstand:sg]. "
            "[Ergebnis:Les] figurent dans le résumé."),
    "Noch kein Lastfall.": "Pas encore [Lastfall:de].",
    "Schubfluss in den Schnitten": "[Schubfluss:Sg] dans [Schnitt:les]",
    "N und V_z in kN · M_y in kNm · einachsig um y":
        "N et V_z en kN · M_y en kNm · uniaxial autour de y",
    "eine Strecke quer durch den Querschnitt; der Pfeil zeigt auf den Teil, den sie abtrennt":
        "un segment à travers [Querschnitt:le] ; la pointe indique la partie qu’il sépare",
    (
        "wächst M über Δx = 10 mm um V·Δx, wächst die Kraft F′ im abgetrennten Teil um ΔF′ – sie "
        "kommt durch den Schnitt"):
        (
            "si M croît de V·Δx sur Δx = 10 mm, la force F′ dans la partie séparée croît de ΔF′ – "
            "elle passe par [Schnitt:le]"),
    (
        "aus zwei Dehnungsebenen des ganzen Querschnitts, gerissen, mit der Rechenwahl des Falls; "
        "elastisch ist v = V·S′/I"):
        (
            "de deux plans de [Dehnung:pl] de [Querschnitt:le] entière, fissurée, avec le choix de"
            " [Berechnung:sg] du cas ; en élastique, v = V·S′/I"),
    "Erst einen Spannstahl wählen – dann seine Drähte, Litzen oder Stäbe.":
        "Choisir d’abord [Spannstahl:un] – puis ses fils, [Litze:pl] ou [Stab:pl].",
    "Die gewählten haben verschiedene Spannstähle – erst einen wählen, dann ihr Erzeugnis.":
        (
            "Les éléments choisis ont des [Spannstahl:pl] différents – en choisir d’abord un, puis"
            " leur produit."),
    "{bezeichnung}: ⌀{d} mm, {a} mm² je {art}": "{bezeichnung} : ⌀{d} mm, {a} mm² par {art}",
    "{art}: Durchmesser in mm nach Tabelle 7": "{art} : diamètre en mm selon le tableau 7",
    "Die gewählten unterscheiden sich im Erzeugnis – was man wählt, gilt für alle.":
        "Les éléments choisis diffèrent par le produit – ce que l’on choisit vaut pour tous.",
    "Woher die Fläche des Glieds kommt": "D’où vient l’aire [Spannglied:du]",
    "Wie das Glied im Widerstand zählt": "Comment [Spannglied:le] compte dans [Widerstand:le]",
    "Ob das Glied mit dem Beton verbunden ist": "Si [Spannglied:le] est adhérent [Beton:au]",
    (
        "Die gewählten unterscheiden sich in der Menge – erst eine wählen, dann gelten ihre Felder"
        " für alle."):
        (
            "Les éléments choisis diffèrent par la quantité – en choisir d’abord une, puis ses "
            "champs valent pour tous."),
    "Wie viele Drähte, Litzen oder Stäbe das Glied hat":
        "Nombre de fils, de [Litze:pl] ou de [Stab:pl] [Spannglied:du]",
    "Die gewählten haben verschiedene Spannstähle – erst einen wählen, dann ihre Art.":
        (
            "Les éléments choisis ont des [Spannstahl:pl] différents – en choisir d’abord un, puis"
            " leur type."),
    "Die Fläche des ganzen Glieds": "L’aire [Spannglied:du] entier",
    "Draht, Litze oder Stab: daran hängt E_p": "Fil, [Litze:sg] ou [Stab:sg] : E_p en dépend",
    "β_p = {neigung}° · lotrecht P∞·sin β_p = {v} kN":
        "β_p = {neigung}° · verticale P∞·sin β_p = {v} kN",
    "Spannglied {glied}": "[Spannglied:Sg] {glied}",
    "Spannstahl: ein Spannglied je Klick – Drähte, Litzen oder Stäbe":
        "[Spannstahl:Sg] : [Spannglied:un] par clic – fils, [Litze:pl] ou [Stab:pl]",
    "Gerechnet mit den Rechenwerten der Tragsicherheit.":
        "Calculé avec [Bemessungswert:les] de [Tragsicherheit:le].",
    "Ohne Fall kein Nachweis.": "Sans cas, [Nachweis:aucun].",
    "Knickspannungskurve um {achse}": "Courbe de [Knicken:sg] autour de {achse}",
    "Knickspannungskurve um {achse} nach Figur 7: aus dem Profil oder gewählt":
        (
            "Courbe de [Knicken:sg] autour de {achse} selon la figure 7 : d’après [Profil:le] ou "
            "choisie"),
    "Kurve {kurve}: {grund}": "Courbe {kurve} : {grund}",
    "Ohne einzelnes Profil gibt Figur 7 keine Kurve.":
        "Sans [Profil:un] unique, la figure 7 ne donne aucune courbe.",
    (
        "Kriechzahl φ(t,t_0) des Betons für die Verbundstütze – null rechnet ohne Kriechen (SIA "
        "264, (19))"):
        (
            "[Kriechzahl:Sg] φ(t,t_0) [Beton:du] pour [Verbundstütze:le] – zéro calcule sans "
            "[Kriechen:sg] (SIA 264, (19))"),
    (
        "ψ: das kleinere Endmoment durch das grössere. ψ = 1: konstantes Moment, die Vorgabe; ψ = "
        "0: dreieckig; ψ = −1: gegenläufig"):
        (
            "ψ : [Moment:le] d’extrémité le plus petit divisé par le plus grand. ψ = 1 : "
            "[Moment:sg] constant, la valeur par défaut ; ψ = 0 : triangulaire ; ψ = −1 : de sens "
            "opposés"),
    (
        "ψ ist das Verhältnis der Endmomente: das kleinere durch das grössere, mit Vorzeichen – "
        "von −1 bis 1. Die Vorgabe ψ = 1, ein konstantes Moment, ist der ungünstigste Fall; mit "
        "Querlast oder verschieblich gilt ebenfalls 1 ({referenz})."):
        (
            "ψ est le quotient [Moment:des] d’extrémité : le plus petit divisé par le plus grand, "
            "avec son signe – de −1 à 1. La valeur par défaut ψ = 1, [Moment:un] constant, est le "
            "cas le plus défavorable ; avec [Querlast:un] ou pour un système déplaçable, 1 "
            "s’applique également ({referenz})."),
    "Bezeichnung des Falls": "Désignation du cas",
    "Fall entfernen": "Supprimer le cas",
    "SIA 263, 5.1.9.1 und Anhang B.6": "SIA 263, 5.1.9.1 et annexe B.6",
    "SIA 264, (24), mit ω nach SIA 263, 5.1.9.1": "SIA 264, (24), avec ω selon SIA 263, 5.1.9.1",
    "Knicken und Kippen nach SIA 263": "[Knicken:Sg] et [Kippen:sg] selon SIA 263",
    "N negativ: Druck · eine Länge null heisst gehalten":
        "N négatif : compression · une longueur nulle signifie maintenu",
    "Knickkurve fehlt": "Courbe de [Knicken:sg] manquante",
    "Knicken und Kippen nach SIA 265": "[Knicken:Sg] et [Kippen:sg] selon SIA 265",
    "Verbundstütze nach SIA 264": "[Verbundstütze:Sg] selon SIA 264",
    "N negativ: Druck · eine Knicklänge null heisst gehalten":
        "N négatif : compression · [Knicklänge:un] nulle signifie maintenu",
    "im Fall aus c/t wie in der Tragsicherheit, bei N_Ed und den Momenten 1. Ordnung":
        (
            "dans le cas, à partir de c/t comme en [Tragsicherheit:sg], pour N_Ed et [Moment:les] "
            "du 1er ordre"),
    "je Achse χ_K aus der Schlankheit und der Kurve: N_K,Rd = χ_K · f_y · A / γ_M1 (7)":
        (
            "par [Achse:sg] χ_K à partir de [Schlankheit:le] et de la courbe : N_K,Rd = χ_K · f_y "
            "· A / γ_M1 (7)"),
    (
        "um die starke Achse, wo ein Moment um sie wirkt: M_cr nach Anhang B, η aus ψ; M_D,Rd = "
        "χ_D · W · f_y / γ_M1 (9)"):
        (
            "autour de [Achse:le] fort, où [Moment:un] agit autour de lui : M_cr selon l’annexe B,"
            " η d’après ψ ; M_D,Rd = χ_D · W · f_y / γ_M1 (9)"),
    (
        "Klassen 1 bis 3 nach (50), ein I-Walzprofil auch nach (51) – es gilt die günstigere; "
        "Klasse 4 nach (62) und (63)"):
        (
            "[Sorte:pl] 1 à 3 selon (50), [Profil:un] laminé en I aussi selon (51) – la plus "
            "favorable s’applique ; [Sorte:sg] 4 selon (62) et (63)"),
    "gehalten: um diese Achse knickt der Stab nicht, oder er kippt nicht":
        "maintenu : [Stab:le] ne flambe pas autour de cet [Achse:sg], ou il ne déverse pas",
    (
        "Verhältnis der Endmomente, −1 bis 1, im Bild über den Fällen: konstantes Moment 1; mit "
        "Querlast oder verschieblich ebenfalls 1. Die Vorgabe 1 ist der ungünstigste Wert"):
        (
            "Quotient [Moment:des] d’extrémité, −1 à 1, dans la figure au-dessus des cas : "
            "[Moment:sg] constant 1 ; avec [Querlast:un] ou système déplaçable également 1. La "
            "valeur par défaut 1 est la plus défavorable"),
    "N_Ed bleibt, die Momente wachsen, bis die Gleichung aufgeht":
        "N_Ed reste, [Moment:les] croissent jusqu’à ce que l’équation soit satisfaite",
    "je Achse k_c aus λ_rel = λ/π · √(f_c,0,k / E_0,05), (30) und (31)":
        "par [Achse:sg] k_c à partir de λ_rel = λ/π · √(f_c,0,k / E_0,05), (30) et (31)",
    "nur ein Rechteck, wo ein Moment um die starke Achse wirkt: k_m aus σ_m,crit (39) bis (41)":
        (
            "seulement un rectangle, où [Moment:un] agit autour de [Achse:le] fort : k_m d’après "
            "σ_m,crit (39) à (41)"),
    "je Achse für sich: (29) mit Druck allein, (37) mit Druck und Biegung, (38) ohne Druck":
        (
            "chaque [Achse:sg] séparément : (29) avec compression seule, (37) avec compression et "
            "[Biegung:sg], (38) sans compression"),
    (
        "ein I-Profil ganz einbetoniert oder kammerbetoniert, oder ein Rohr mit Beton gefüllt "
        "(Tabelle 7) – doppelsymmetrisch, 0.2 ≤ h/b ≤ 5 und 0.2 ≤ δ ≤ 0.9"):
        (
            "[Profil:un] en I entièrement enrobé ou partiellement enrobé, ou [Rohr:un] rempli "
            "[Beton:de] (tableau 7) – doublement symétrique, 0.2 ≤ h/b ≤ 5 et 0.2 ≤ δ ≤ 0.9"),
    (
        "die Achse ohne Moment: N_Ed ≤ χ_K · N_pl,Rd (15), λ̄ aus (EI)_eff mit 0.6 · E_c,eff (17),"
        " höchstens 2"):
        (
            "[Achse:le] sans [Moment:sg] : N_Ed ≤ χ_K · N_pl,Rd (15), λ̄ d’après (EI)_eff avec 0.6"
            " · E_c,eff (17), au plus 2"),
    (
        "die Achse mit Moment: M_Ed,II = k · M_Ed + k_0 · N_Ed · e_0, k nach (24), e_0 nach "
        "Tabelle 7 – gegen 0.9 · μ_d · M_pl,Rd (25), mit S420 und S460 0.8"):
        (
            "[Achse:le] avec [Moment:sg] : M_Ed,II = k · M_Ed + k_0 · N_Ed · e_0, k selon (24), "
            "e_0 selon le tableau 7 – comparé à 0.9 · μ_d · M_pl,Rd (25), avec S420 et S460 0.8"),
    "beide Achsen linear zusammen (5.3.5): Σ M_Ed,II / (μ_d · M_pl,Rd) ≤ 0.9":
        "les deux [Achse:pl] combinés linéairement (5.3.5) : Σ M_Ed,II / (μ_d · M_pl,Rd) ≤ 0.9",
    "Länge der Stütze zwischen ihren seitlich unverschieblich gehaltenen Enden – für k und e_0":
        "Longueur de [Stütze:le] entre ses extrémités maintenues latéralement – pour k et e_0",
    "Kriechzahl des Betons: E_c,eff = E_cm / (1 + N_G,Ed/N_Ed · φ) (19)":
        "[Kriechzahl:Sg] [Beton:du] : E_c,eff = E_cm / (1 + N_G,Ed/N_Ed · φ) (19)",
    "gehalten: um diese Achse knickt die Stütze nicht, und ihr Moment wächst nicht":
        (
            "maintenu : [Stütze:le] ne flambe pas autour de cet [Achse:sg], et son [Moment:sg] ne "
            "croît pas"),
    (
        "Als Verbundstütze rechnet ein einziges I-Profil oder Rohr der Profiltabelle: ganz "
        "einbetoniert, kammerbetoniert oder mit Beton gefüllt (Tabelle 7). Ihre Enden sind "
        "seitlich unverschieblich gehalten. Gerechnet wird mit den Rechenwerten der "
        "Tragsicherheit, der Beton im gefüllten Rohr mit 1.0 · f_cd."):
        (
            "Est calculé comme [Verbundstütze:sg] un seul [Profil:sg] en I ou [Rohr:sg] de la "
            "table [Profil:des] : entièrement enrobé, partiellement enrobé ou rempli [Beton:de] "
            "(tableau 7). Ses extrémités sont maintenues latéralement. [Berechnung:Le] utilise "
            "[Bemessungswert:les] de [Tragsicherheit:le], [Beton:le] dans [Rohr:le] rempli avec "
            "1.0 · f_cd."),
    "Bruttoquerschnitt, vom Kern gerechnet": "[Querschnitt:Sg] brute, calculée par [Kern:le]",
    "nimmt Fläche weg": "retranche de l’aire",
    "Stahlprofile": "[Profil:Pl] en acier",
    "Blechverbunddecken": "[Blechverbunddecke:Pl]",
    "b_w {dicke} · ⌀{d} @ {s} · {schnitte}-schnittig":
        "b_w {dicke} · ⌀{d} @ {s} · {schnitte} brins",
    "Hilfslinien": "Lignes auxiliaires",
    "Blech­verbund­decke": "[Blechverbunddecke:Sg]",
    "Blechverbunddecke: Beton auf einem Profilblech, die Masse aus dem Datenblatt":
        (
            "[Blechverbunddecke:Sg] : [Beton:sg] sur [Blech:un] profilée, les dimensions selon la "
            "fiche technique"),
    "Die Ecke links unten – die Unterkante der Rippen – kommt an den Punkt":
        "[Ecke:Le] inférieur gauche – la face inférieure [Rippe:des] – vient au point",
    (
        "Vorlage: ein Querschnitt zum Anfangen, etwa Rechteck, T-Balken oder Kreis – mit Bewehrung"
        " je Lage"):
        (
            "[Vorlage:Sg] : [Querschnitt:un] pour commencer, comme rectangle, [Balken:sg] en T ou "
            "cercle – avec [Bewehrung:sg] par nappe"),
    "Die Ecke unten links kommt an den Punkt": "[Ecke:Le] inférieur gauche vient au point",
    "{was}: Einsetzpunkt": "{was} : point d’insertion",
    "{hinweis} · Enter ohne Zahlen: Ursprung": "{hinweis} · Enter sans nombres : origine",
    "Woraus die Flächen der Vorlage sind – so auch die nächste gezeichnete":
        "En quoi sont les surfaces [Vorlage:du] – de même la prochaine dessinée",
    "Bewehrung und Schubwände liegen nur im Beton – die Vorlage kommt ohne.":
        (
            "[Bewehrung:Le] et [Schubwand:les] ne se trouvent que dans [Beton:le] – [Vorlage:le] "
            "vient sans elles."),
    "Bewehrung liegt nur im Beton – die Vorlage kommt ohne.":
        "[Bewehrung:Le] ne se trouve que dans [Beton:le] – [Vorlage:le] vient sans elle.",
    "Woraus das Profil ist": "En quoi est [Profil:le]",
    "Stahlprofil: ein Walzprofil der Tabelle aus Baustahl, gedreht und gespiegelt":
        (
            "[Profil:Sg] en acier : [Profil:un] laminé de la table, en [Baustahl:sg], tourné et en"
            " miroir"),
    "Die Mitte des Profils kommt an den Punkt": "Le centre [Profil:du] vient au point",
    "Querschnitt zeichnen": "Dessiner [Querschnitt:un]",
    (
        "Querschnitt zeichnen: Ecke um Ecke eine Fläche aus Beton, Baustahl oder Holz – ohne "
        "Material eine Aussparung"):
        (
            "Dessiner [Querschnitt:un] : [Ecke:sg] après [Ecke:sg] une surface [Beton:de], "
            "[Baustahl:de] ou [Holz:de] – sans [Material:sg] [Aussparung:un]"),
    "Bewehrung: eine Linie mit Stäben oder einzelne Stäbe":
        "[Bewehrung:Sg] : une ligne de [Stab:pl] ou [Stab:des] isolées",
    "Schubwand: eine Wand mit Bügeln, für Querkraft und Torsion":
        "[Schubwand:Sg] : [Wand:un] avec [Bügel:pl], pour [Querkraft:sg] et [Torsion:sg]",
    "Hilfspunkt: ein Knoten ohne Element, zum Fangen":
        "Point auxiliaire : [Knoten:un] sans élément, pour l’accrochage",
    "Ein Knoten ohne Element: daran fängt der Zeiger.":
        "[Knoten:Un] sans élément : le pointeur s’y accroche.",
    "Hilfslinie: rechnet nicht mit – geschlossen wird sie zur Fläche":
        "Ligne auxiliaire : n’entre pas dans [Berechnung:le] – fermée, elle devient une surface",
    "Rechnet nicht mit. Gewählt und geschlossen, werden Hilfslinien zu einer Fläche.":
        (
            "N’entre pas dans [Berechnung:le]. Sélectionnées et fermées, les lignes auxiliaires "
            "deviennent une surface."),
    "Der Kern liest die Zeichnung …": "[Kern:Le] lit [Zeichnung:le] …",
    "Linienbewehrung: Stäbe auf einer Linie, nach Anzahl, Teilung oder verschmiert":
        (
            "[Bewehrung:Sg] linéaire : [Stab:pl] sur une ligne, par nombre, par [Teilung:sg] ou "
            "répartie"),
    "Punktbewehrung: ein Stab je Klick": "[Bewehrung:Sg] ponctuelle : une [Stab:sg] par clic",
    "Wie die Bewehrung gezeichnet wird": "Comment [Bewehrung:le] est dessinée",
    "{name}: V_Ed = {V_Ed} kN, V_Rd = {V_Rd} kN, α_eff = {grad} (α = {alpha}°)":
        "{name} : V_Ed = {V_Ed} kN, V_Rd = {V_Rd} kN, α_eff = {grad} (α = {alpha}°)",
    "{name}: ⌀{d} {stahl}": "{name} : ⌀{d} {stahl}",
    "Das sind die äussersten Werte. Gerechnet sind alle {n} Stellen.":
        "Ce sont les valeurs extrêmes. Les {n} positions sont toutes calculées.",
    (
        "Je Kombination des Systems die massgebenden Stellen der Stäbe: grösstes und kleinstes "
        "M_y, M_z und N, grösstes |V_z|, |V_y| und |T|, je mit den übrigen Schnittgrössen dort. "
        "Jede ist ein Lastfall der Nachweise, für die ihre Kombination gilt, neben den eigenen; "
        "gezeigt wird der massgebende."):
        (
            "Pour chaque combinaison du système, les positions déterminantes [Stab:des] : M_y, M_z"
            " et N maximaux et minimaux, |V_z|, |V_y| et |T| maximaux, chacun avec "
            "[Schnittgrösse:les] restants à cet endroit. Chacune est [Lastfall:un] [Nachweis:des] "
            "auxquelles sa combinaison s’applique, en plus de ceux de l’analyse ; seul le "
            "déterminant est montré."),
    (
        "häufige Stellen gehen in das Fliessen, quasi-ständige in die Stahlspannung aus der "
        "Rissbreite; seltene zählen am Querschnitt nicht. Hat das System eine Art nicht, bleibt "
        "der Anteil der Tragsicherheit"):
        (
            "les positions fréquentes entrent dans l’écoulement, les quasi permanentes dans "
            "[Spannung:le] de l’acier issue [Rissbreite:du] ; les rares ne comptent pas pour "
            "[Querschnitt:le]. S’il manque un type au système, la part [Tragsicherheit:du] reste"),
    "ihre Stellen sind Lastfälle jedes Nachweises der Tragsicherheit":
        "leurs positions sont [Lastfall:des] pour chaque [Nachweis:sg] [Tragsicherheit:du]",
    "{n} weitere {n:Stelle|Stellen} aus dem Balkensystem gerechnet":
        "{n} {n:autre position|autres positions} [Balkensystem:du] {n:calculée|calculées}",
}
