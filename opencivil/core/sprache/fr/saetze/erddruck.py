# Die Sätze aus opencivil/erddruck/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Aktiver Erddruck": "[Erddruck:Sg] active",
    "Aktiver Erddruck des Keils": "[Erddruck:Sg] active du coin",
    "Aktiver Erddruck nach Coulomb": "[Erddruck:Sg] active selon Coulomb",
    (
        "An der geneigten Wand gilt K_0 wie an einer lotrechten, unter δ zur Normalen der Wand – "
        "nach Vorgabe, nicht nachgeschlagen."):
        (
            "Sur [Wand:le] inclinée, K_0 vaut comme sur [Wand:un] verticale, à δ de la normale à "
            "[Wand:le] – par défaut, non vérifié dans [Norm:le]."),
    "Auflast am Keil nach Coulomb": "[Auflast:Sg] sur le coin de Coulomb",
    (
        "Beim erhöhten aktiven Erddruck gleitet der Boden nicht: der Keil zeigt nur, wo der aktive"
        " Erddruck ihn gleiten liesse."):
        (
            "Avec [Erddruck:le] active majorée, [Boden:le] ne glisse pas : le coin montre seulement où"
            " [Erddruck:le] active le ferait glisser."),
    "Beiwerte": "Coefficients",
    (
        "Bis in die Tiefe, in der der aktive Erddruck mit Kohäsion null wird, gilt er ohne "
        "Kohäsion ({stelle}); dort springt er auf null und wächst mit dem Rechenwert weiter."):
        (
            "Jusqu’à la profondeur où [Erddruck:le] active avec [Kohäsion:sg] devient nulle, elle "
            "s’applique sans [Kohäsion:sg] ({stelle}) ; là, elle saute à zéro et croît ensuite "
            "avec la valeur calculée."),
    "Boden mit ständiger Auflast": "[Boden:Sg] avec [Auflast:sg] permanente",
    "Charakteristisch": "[charakteristischer Wert:Pl]",
    (
        "Das Gelände steigt mit β = {beta:.1f}° steiler an als φ'_k / 2 = {halb:.1f}° der Schicht "
        "{name}: für so steiles Gelände nennt {stelle} den erhöhten aktiven Erddruck oder den "
        "Ruhedruck."):
        (
            "Avec β = {beta:.1f}°, le terrain monte plus fortement que φ'_k / 2 = {halb:.1f}° de "
            "la couche {name} : pour un terrain aussi raide, {stelle} indique [Erddruck:le] active"
            " majorée ou [Erddruck:le] au repos."),
    "Das Wasser braucht eine Raumlast über null.":
        "L’eau doit avoir [Raumlast:un] supérieure à zéro.",
    "Das Wasser drückt normal zur Wand: lotrecht −tan α mal so viel wie waagrecht.":
        (
            "L’eau pousse perpendiculairement à [Wand:le] : verticalement −tan α fois autant "
            "qu’horizontalement."),
    (
        "Der Anteil μ ist nach Vorgabe, nicht nachgeschlagen; vorgegeben ist μ = 0.5, das Mittel "
        "aus aktivem Erddruck und Ruhedruck."):
        (
            "La part μ est fixée par défaut, non vérifiée dans [Norm:le] ; par défaut, μ = 0.5, la"
            " moyenne de [Erddruck:le] active et de [Erddruck:le] au repos."),
    "Der Beiwert {zeichen} muss über null liegen.":
        "Le coefficient {zeichen} doit être supérieur à zéro.",
    (
        "Der Erddruck ist eine Einwirkung aus dem Baugrund: gerechnet mit den charakteristischen "
        "Werten des Bodens ({stelle_k}), bemessen mit dem Lastbeiwert der SIA 260 ({stelle_f}). "
        "Die Partialfaktoren γ_φ und γ_c ({tabelle}) gehen darum nicht ein."):
        (
            "[Erddruck:Le] est [Einwirkung:un] [Baugrund:du] : calculée avec [charakteristischer "
            "Wert:les] [Boden:du] ({stelle_k}), dimensionnée avec le coefficient de [Last:sg] de la SIA "
            "260 ({stelle_f}). [Partialfaktor:Les] γ_φ et γ_c ({tabelle}) n’interviennent donc "
            "pas."),
    (
        "Der Erdwiderstand ist ein Widerstand des Baugrunds: gerechnet mit den charakteristischen "
        "Werten des Bodens ({stelle_k}), bemessen mit γ_M ({stelle_m}). Die Partialfaktoren γ_φ "
        "und γ_c ({tabelle}) gehen darum nicht ein."):
        (
            "[Erdwiderstand:Le] est [Widerstand:un] [Baugrund:du] : calculée avec "
            "[charakteristischer Wert:les] [Boden:du] ({stelle_k}), dimensionnée avec γ_M "
            "({stelle_m}). [Partialfaktor:Les] γ_φ et γ_c ({tabelle}) n’interviennent donc pas."),
    (
        "Der Erdwiderstand setzt eine Verschiebung der Wand gegen den Boden voraus, die zum "
        "Tragwerk passen muss; passt sie nicht, zählt weniger, oder der Boden wird als Teil des "
        "Tragwerks gerechnet ({stelle})."):
        (
            "[Erdwiderstand:Le] suppose [Verschiebung:un] de [Wand:le] vers [Boden:le] compatible avec"
            " [Tragwerk:le] ; sinon, elle compte moins, ou [Boden:le] est calculé comme partie de "
            "[Tragwerk:le] ({stelle})."),
    (
        "Der Grundwasserspiegel liegt {hoehe:g} m über dem Kopf der Wand – höchstens reicht er bis"
        " zum Kopf, t_w = 0."):
        (
            "[Grundwasserspiegel:Le] se trouve {hoehe:g} m au-dessus de la tête de [Wand:le] – il "
            "atteint au plus la tête, t_w = 0."),
    "Der Ruhedruck rechnet ohne Kohäsion.": "[Erddruck:Le] au repos se calcule sans [Kohäsion:sg].",
    "Der Verlauf ist nicht umgelagert; wie die Stützung der Wand ihn umlagert, sagt {stelle}.":
        (
            "La répartition n’est pas redistribuée ; {stelle} indique comment l’étayage de "
            "[Wand:le] la redistribue."),
    (
        "Der Wasserdruck ist eine Einwirkung für sich; auf beiden Seiten einer Wand darf er "
        "denselben Lastbeiwert tragen ({stelle})."):
        (
            "La pression de l’eau est [Einwirkung:un] à part entière ; des deux côtés [Wand:du], "
            "elle peut porter le même coefficient de [Last:sg] ({stelle})."),
    (
        "Die Auflast q gilt je Fläche im Grundriss. Am Keil nach Coulomb wächst sie wie sein "
        "Gewicht mit seiner Breite; aus dem Gleichgewicht des Keils ({kap}) drückt sie darum mit "
        "f_q · K · q, f_q = {f:.3f} – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Auflast:Le] q s’applique par mètre carré en [Grundriss:sg]. Sur le coin de Coulomb, "
            "elle croît comme son poids avec sa largeur ; d’après [Gleichgewicht:le] du coin "
            "({kap}), elle pousse donc avec f_q · K · q, f_q = {f:.3f} – par défaut, non vérifié "
            "dans [Norm:le]."),
    (
        "Die Gleitfläche liefe parallel zum Gelände – der Keil endet nicht und wird nicht "
        "gezeichnet."):
        (
            "[Gleitfläche:Le] serait parallèle au terrain – le coin ne se termine pas et n’est pas"
            " dessiné."),
    (
        "Die Grenzen der Schichten liegen auch unter geneigtem Gelände waagrecht; jede Schicht "
        "rechnet mit ihrem Beiwert und der Last der Schichten darüber ({kap}) – nach Vorgabe, "
        "nicht nachgeschlagen: das Buch zeigt Schichten nur unter waagrechtem Gelände."):
        (
            "Les limites des couches restent horizontales même sous un terrain incliné ; chaque "
            "couche se calcule avec son propre coefficient et [Last:le] des couches au-dessus "
            "({kap}) – par défaut, non vérifié dans [Norm:le] : le livre ne montre des couches que"
            " sous un terrain horizontal."),
    "Die Schicht {name} braucht eine Dicke über null.":
        "La couche {name} doit avoir une épaisseur supérieure à zéro.",
    "Die Schicht {name} braucht ihre Raumlasten γ und γ_g über null.":
        "La couche {name} doit avoir ses [Raumlast:pl] γ et γ_g supérieures à zéro.",
    (
        "Die Schicht {name} ist gesättigt mit γ_g = {gamma_g:g} kN/m³ nicht schwerer als das "
        "Wasser mit γ_w = {gamma_w:g} kN/m³ – unter dem Grundwasserspiegel trüge sie nichts."):
        (
            "Saturée, avec γ_g = {gamma_g:g} kN/m³, la couche {name} n’est pas plus lourde que "
            "l’eau avec γ_w = {gamma_w:g} kN/m³ – sous [Grundwasserspiegel:le], elle ne porterait "
            "rien."),
    (
        "Die Schicht {name} ist undrainiert: ohne Reibung gilt der Erddruck nur bei waagrechtem "
        "Gelände ({kap}), hier ist β = {beta:.1f}°."):
        (
            "La couche {name} est non drainée : sans frottement, [Erddruck:le] ne vaut que pour un"
            " terrain horizontal ({kap}) ; ici, β = {beta:.1f}°."),
    "Die Schicht {name}: Kohäsion und Scherfestigkeit können nicht negativ sein.":
        "La couche {name} : [Kohäsion:le] et [Scherfestigkeit:le] ne peuvent pas être négatives.",
    "Die Schicht {name}: {grund}": "La couche {name} : {grund}",
    "Die Schicht {name}: φ'_k = {phi:g}° liegt nicht zwischen 0° und 90°.":
        "La couche {name} : φ'_k = {phi:g}° n’est pas comprise entre 0° et 90°.",
    (
        "Die Schichten reichen bis {tiefe:g} m, die Wand bis {hoehe:g} m – eine Schicht ergänzen "
        "oder die unterste dicker machen."):
        (
            "Les couches descendent jusqu’à {tiefe:g} m, [Wand:le] jusqu’à {hoehe:g} m – ajouter "
            "une couche ou épaissir la plus basse."),
    "Die Wand braucht eine Höhe über null.": "[Wand:Le] doit avoir une hauteur supérieure à zéro.",
    "Die Wand drückt in den Boden, bis er vor ihr gleitet: der Erdwiderstand":
        "[Wand:Le] pousse contre [Boden:le] jusqu’à ce qu’il glisse devant elle : [Erdwiderstand:le]",
    "Die Wand gibt nach, bis der Boden hinter ihr gleitet":
        "[Wand:Le] cède jusqu’à ce que [Boden:le] derrière elle glisse",
    "Die Wand gibt nicht nach, der Boden bleibt in Ruhe":
        "[Wand:Le] ne cède pas, [Boden:le] reste au repos",
    "Die Wand gibt nur beschränkt nach: zwischen aktivem Erddruck und Ruhedruck":
        (
            "[Wand:Le] ne cède que de façon limitée : entre [Erddruck:le] active et [Erddruck:le] "
            "au repos"),
    (
        "Die Wand im Schnitt, je Meter Länge. Die Tiefe z zählt ab dem Kopf der Wand lotrecht nach"
        " unten; die Schichten liegen vom Kopf an waagrecht untereinander, das Gelände beginnt am "
        "Kopf und ist um β geneigt. Die Auflast liegt unbegrenzt und gleichmässig auf dem Gelände,"
        " je Fläche im Grundriss; unter dem Grundwasserspiegel steht das Wasser hydrostatisch."):
        (
            "[Wand:Le] en [Schnitt:sg], par mètre de longueur. La profondeur z se mesure "
            "verticalement vers le bas depuis la tête de [Wand:le] ; les couches se superposent "
            "horizontalement depuis la tête, le terrain commence à la tête et est incliné de β. "
            "[Auflast:Le] est illimitée et uniforme sur le terrain, par mètre carré en "
            "[Grundriss:sg] ; sous [Grundwasserspiegel:le], l’eau est hydrostatique."),
    "Die Wand ist glatt: δ = 0 ({stelle}).": "[Wand:Le] est lisse : δ = 0 ({stelle}).",
    (
        "Die Wand ist rau: δ = 2/3 · φ'_k beim aktiven Erddruck, δ = β beim Ruhedruck, δ = −φ'_k /"
        " 2 beim Erdwiderstand ({stelle})."):
        (
            "[Wand:Le] est rugueuse : δ = 2/3 · φ'_k pour [Erddruck:le] active, δ = β pour "
            "[Erddruck:le] au repos, δ = −φ'_k / 2 pour [Erdwiderstand:le] ({stelle})."),
    "Die ständige Auflast kann nicht negativ sein.":
        "[Auflast:Le] permanente ne peut pas être négative.",
    "Die veränderliche Auflast kann nicht negativ sein.":
        "[Auflast:Le] variable ne peut pas être négative.",
    (
        "Die veränderliche Auflast zählt im Erdwiderstand nicht: sie wirkt günstig und liegt nicht"
        " immer – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Auflast:Le] variable ne compte pas dans [Erdwiderstand:le] : elle agit favorablement"
            " et n’est pas toujours présente – par défaut, non vérifié dans [Norm:le]."),
    (
        "Ecken des Gleitkeils, x waagrecht ab dem Kopf der Wand in den Boden, z ab dem Kopf nach "
        "unten, in m: {ecken}."):
        (
            "[Ecke:Pl] du coin de [Gleiten:sg], x horizontalement depuis la tête de [Wand:le] vers"
            " [Boden:le], z vers le bas depuis la tête, en m : {ecken}."),
    (
        "Eine undrainierte Schicht rechnet ohne Reibung, φ = 0, mit c = s_u,k und totalen "
        "Spannungen ({kap}): K_h = 1 und K_v = −tan α."):
        (
            "Une couche non drainée se calcule sans frottement, φ = 0, avec c = s_u,k et en "
            "[Spannung:pl] totales ({kap}) : K_h = 1 et K_v = −tan α."),
    "Erddruck lotrecht": "[Erddruck:Sg], verticale",
    "Erddruck waagrecht": "[Erddruck:Sg], horizontale",
    "Erdwiderstand des Keils": "[Erdwiderstand:Sg] du coin",
    "Erdwiderstand lotrecht": "[Erdwiderstand:Sg], verticale",
    "Erdwiderstand nach Coulomb": "[Erdwiderstand:Sg] selon Coulomb",
    "Erdwiderstand waagrecht": "[Erdwiderstand:Sg], horizontale",
    "Erhöht aktiv, je Komponente": "Active majorée, par composante",
    "Gerechnet wird der Erdwiderstand.": "On calcule [Erdwiderstand:le].",
    "Gerechnet wird der Ruhedruck.": "On calcule [Erddruck:le] au repos.",
    "Gerechnet wird der aktive Erddruck.": "On calcule [Erddruck:le] active.",
    (
        "Gerechnet wird der erhöhte aktive Erddruck, mit μ = {mu:g} zwischen aktivem Erddruck und "
        "Ruhedruck."):
        (
            "On calcule [Erddruck:le] active majorée, avec μ = {mu:g} entre [Erddruck:le] active "
            "et [Erddruck:le] au repos."),
    (
        "Hängt die Standfestigkeit am Erdwiderstand, liegt die Sohle vor der Wand um Δa tiefer: "
        "frei stehend 10 % der Wandhöhe, gestützt 10 % der Höhe zwischen der untersten Stütze und "
        "der Sohle, je höchstens 0.50 m ({stelle})."):
        (
            "Si la stabilité dépend de [Erdwiderstand:le], le fond de fouille devant [Wand:le] se "
            "situe Δa plus bas : pour [Wand:un] autoportante 10 % de sa hauteur, pour [Wand:un] "
            "étayée 10 % de la hauteur entre l’étai le plus bas et le fond de fouille, au plus "
            "0.50 m dans chaque cas ({stelle})."),
    (
        "Im Buch steht im Nenner von l cos α statt cos ϑ ({kap}) – ein Druckfehler: für α = β = 0 "
        "gäbe das H / tan ϑ, die Gleitfläche ist aber H / sin ϑ lang. Hier steht cos ϑ."):
        (
            "Dans le livre, le dénominateur de l contient cos α au lieu de cos ϑ ({kap}) – une "
            "coquille : pour α = β = 0, cela donnerait H / tan ϑ, alors que [Gleitfläche:le] "
            "mesure H / sin ϑ. Ici figure cos ϑ."),
    (
        "In einer undrainierten Schicht gilt dasselbe mit s_u,k – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "Dans une couche non drainée, il en va de même avec s_u,k – par défaut, non vérifié "
            "dans [Norm:le]."),
    (
        "In einer undrainierten Schicht hängt ohne Reibung nur der Anteil der Kohäsion an ϑ: ϑ ist"
        " dort die Neigung, unter der sie am wenigsten trägt."):
        (
            "Dans une couche non drainée, sans frottement, seule la part de [Kohäsion:le] dépend "
            "de ϑ : ϑ y est l’inclinaison sous laquelle elle porte le moins."),
    (
        "Je Schicht die Neigung ϑ, unter der ihr Keil ohne Kohäsion den grössten aktiven Erddruck "
        "gibt – derselbe Keil, aus dem ihr K kommt; die Kohäsion zählt danach für sich."):
        (
            "Pour chaque couche, l’inclinaison ϑ sous laquelle son coin sans [Kohäsion:sg] donne "
            "[Erddruck:le] active la plus grande – le même coin dont provient son K ; "
            "[Kohäsion:le] compte ensuite séparément."),
    (
        "Je Schicht die Neigung ϑ, unter der ihr Keil ohne Kohäsion den kleinsten Erdwiderstand "
        "gibt – derselbe Keil, aus dem ihr K kommt; die Kohäsion zählt danach für sich."):
        (
            "Pour chaque couche, l’inclinaison ϑ sous laquelle son coin sans [Kohäsion:sg] donne "
            "[Erdwiderstand:le] la plus petite – le même coin dont provient son K ; [Kohäsion:le] "
            "compte ensuite séparément."),
    "Jede Kraft mit allen ihren Komponenten mit demselben Beiwert ({stelle}).":
        "Chaque force avec toutes ses composantes affectée du même coefficient ({stelle}).",
    (
        "K_ph,CK ist der Erdwiderstand nach Caquot-Kérisel mit gekrümmter Gleitfläche ({kap}, "
        "abgelesen, für φ' von 15° bis 45°). Mit ebener Gleitfläche gibt Coulomb mehr; bis |δ| ≤ "
        "φ'/2 bleibt der Unterschied klein, und es gilt Coulomb ({kap_eben})."):
        (
            "K_ph,CK est [Erdwiderstand:le] selon Caquot-Kérisel avec [Gleitfläche:un] courbe "
            "({kap}, lue, pour φ' de 15° à 45°). Avec [Gleitfläche:un] plane, Coulomb donne "
            "davantage ; jusqu’à |δ| ≤ φ'/2, l’écart reste faible, et Coulomb s’applique "
            "({kap_eben})."),
    "Keil mit ebener Gleitfläche": "Coin avec [Gleitfläche:un] plane",
    "Kraft und Angriffspunkt je Meter Wand": "Force et point d’application par mètre de [Wand:sg]",
    (
        "Mit δ < 0 schiebt der Erdwiderstand die Wand nach oben: die lotrechten Kräfte an der "
        "Wand, ihr Gewicht mitgezählt, müssen nach unten zeigen, sonst ist die Wandreibung "
        "überschätzt ({stelle})."):
        (
            "Avec δ < 0, [Erdwiderstand:le] pousse [Wand:le] vers le haut : les forces verticales "
            "sur [Wand:le], son poids compris, doivent être dirigées vers le bas, sinon le "
            "frottement de [Wand:sg] est surestimé ({stelle})."),
    "Neigung der Gleitfläche": "Inclinaison de [Gleitfläche:le]",
    "Nicht gerechnet": "Non calculé",
    "Noch keine Schicht – die Schichten hinter der Wand von oben nach unten eingeben.":
        "Pas encore de couche – saisir les couches derrière [Wand:le] de haut en bas.",
    "Resultierende": "Résultantes",
    "Ruhedruck": "[Erddruck:Sg] au repos",
    "Ruhedruckbeiwert für normal konsolidierten Boden":
        "Coefficient de [Erddruck:sg] au repos pour [Boden:un] normalement consolidé",
    "Spannungen im Boden": "[Spannung:Pl] dans [Boden:le]",
    (
        "Steckt die Wand unten im Boden, gilt der Lastbeiwert nur über der Aushubkote; darunter "
        "zählt der aktive Erddruck charakteristisch ({stelle})."):
        (
            "Si [Wand:le] est encastrée dans [Boden:le] en pied, le coefficient de [Last:sg] ne s’applique"
            " qu’au-dessus du niveau de fouille ; en dessous, [Erddruck:le] active compte sans "
            "coefficient ({stelle})."),
    (
        "Undrainiert steht statt σ'_v die totale Spannung σ_v, statt c'_k die Scherfestigkeit "
        "s_u,k, und das Wasser steckt in σ_v: es drückt dort nicht für sich ({kap})."):
        (
            "En non drainé, [Spannung:le] totale σ_v remplace σ'_v, [Scherfestigkeit:le] s_u,k "
            "remplace c'_k, et l’eau est comprise dans σ_v : elle n’y pousse pas séparément "
            "({kap})."),
    "Ursache": "Cause",
    "Vergleich mit gekrümmter Gleitfläche": "Comparaison avec [Gleitfläche:un] courbe",
    "Verlauf über die Tiefe": "Répartition sur la profondeur",
    "Verlauf, charakteristisch": "Répartition, caractéristique",
    "Veränderliche Auflast": "[Auflast:Sg] variable",
    (
        "Vom Fuss der Wand an läuft die Gleitfläche in jeder Schicht unter deren ϑ bis zur "
        "nächsten Grenze, in der obersten bis zum Gelände."):
        (
            "Depuis le pied de [Wand:le], [Gleitfläche:le] monte dans chaque couche selon son ϑ "
            "jusqu’à la limite suivante, dans la plus haute jusqu’au terrain."),
    "Waagrecht und lotrecht": "Horizontal et vertical",
    "Wand und Boden": "[Wand:Sg] et [Boden:sg]",
    "Was die veränderliche Auflast beiträgt, ist der Erddruck mit ihr weniger der ohne sie.":
        (
            "La contribution de [Auflast:le] variable est [Erddruck:le] avec elle moins celle sans"
            " elle."),
    (
        "Was die veränderliche Auflast beiträgt, ist der Erddruck mit ihr weniger der ohne sie; wo"
        " sie die Zugzone verschiebt, kann das stellenweise negativ sein."):
        (
            "La contribution de [Auflast:le] variable est [Erddruck:le] avec elle moins celle sans"
            " elle ; là où elle déplace la zone de traction, elle peut être localement négative."),
    "Wasserdruck waagrecht": "Pression de l’eau, horizontale",
    (
        "Wird hinter der Wand verdichtet, ist auch der Verdichtungsdruck zu bedenken; stark "
        "verdichtet kann er über dem Ruhedruck liegen ({stelle})."):
        (
            "Si l’on compacte derrière [Wand:le], la pression de compactage est aussi à prendre en"
            " compte ; en cas de fort compactage, elle peut dépasser [Erddruck:le] au repos "
            "({stelle})."),
    "Wo der Erddruck mit Kohäsion unter 5 kN/m² läge, gilt 5 kN/m²":
        "Là où [Erddruck:le] avec [Kohäsion:sg] serait inférieure à 5 kN/m², 5 kN/m² s’applique",
    (
        "Wo der Erddruck mit Kohäsion unter null läge, gilt er ohne Kohäsion; darunter springt er "
        "auf den Rechenwert"):
        (
            "Là où [Erddruck:le] avec [Kohäsion:sg] serait négative, elle s’applique sans "
            "[Kohäsion:sg] ; plus bas, elle saute à la valeur calculée"),
    (
        "Wo der aktive Erddruck mit Kohäsion unter 5 kN/m² läge, gilt 5 kN/m² ({stelle}). Bis "
        "wohin, ist nach Vorgabe, nicht nachgeschlagen: bis der Rechenwert 5 kN/m² erreicht – so "
        "springt der Verlauf nicht."):
        (
            "Là où [Erddruck:le] active avec [Kohäsion:sg] serait inférieure à 5 kN/m², 5 kN/m² "
            "s’applique ({stelle}). Jusqu’où est fixé par défaut, non vérifié dans [Norm:le] : "
            "jusqu’à ce que la valeur calculée atteigne 5 kN/m² – ainsi la répartition ne saute "
            "pas."),
    "Zusammen": "Total",
    "aktiv": "active",
    "c' = 0 bis zur Tiefe, wo der Rechenwert null wird":
        "c' = 0 jusqu’à la profondeur où la valeur calculée devient nulle",
    "erhöht aktiv": "active majorée",
    "glatt": "lisse",
    "in Ruhe": "au repos",
    "kein Grundwasser": "[Grundwasser:aucun]",
    "mindestens 5 kN/m²": "au moins 5 kN/m²",
    "passiv": "passive",
    "rau": "rugueuse",
    "zählt nicht": "ne compte pas",
    (
        "α ist positiv, wo der Kopf der Wand über den Boden hängt, β, wo das Gelände von der Wand "
        "weg steigt, δ, wo der Boden an der Wand absinkt ({stelle}). e_h drückt gegen die Wand, "
        "e_v ist positiv, wo der Boden die Wand nach unten zieht."):
        (
            "α est positif là où la tête de [Wand:le] surplombe [Boden:le], β là où le terrain monte "
            "en s’éloignant de [Wand:le], δ là où [Boden:le] descend le long de [Wand:le] ({stelle}). "
            "e_h pousse contre [Wand:le], e_v est positif là où [Boden:le] entraîne [Wand:le] vers le "
            "bas."),
    (
        "δ = 0: eine glatte Wand, etwa beschichtet, oder kaum Verschiebung zwischen Wand und Boden"
        " ({stelle})"):
        (
            "δ = 0 : [Wand:un] lisse, par exemple revêtue, ou presque [Verschiebung:aucun] entre "
            "[Wand:le] et [Boden:le] ({stelle})"),
    "δ = 2/3 · φ'_k aktiv, δ = β beim Ruhedruck, δ = −φ'_k / 2 passiv ({stelle})":
        (
            "δ = 2/3 · φ'_k pour [Erddruck:le] active, δ = β au repos, δ = −φ'_k / 2 pour "
            "[Erdwiderstand:le] ({stelle})"),
    (
        "μ = {mu:g} liegt nicht zwischen 0 und 1 – der erhöhte aktive Erddruck liegt zwischen "
        "aktivem Erddruck und Ruhedruck."):
        (
            "μ = {mu:g} n’est pas compris entre 0 et 1 – [Erddruck:le] active majorée se situe "
            "entre [Erddruck:le] active et [Erddruck:le] au repos."),
    "Ab dem Kopf der Wand lotrecht nach unten; t_w = 0: das Wasser steht bis zum Kopf":
        (
            "Verticalement vers le bas depuis la tête de [Wand:le] ; t_w = 0 : l’eau monte jusqu’à"
            " la tête"),
    "Anteil des Ruhedrucks": "Part [Erddruck:du] au repos",
    "Anteil des Ruhedrucks am erhöhten aktiven Erddruck":
        "Part [Erddruck:du] au repos dans [Erddruck:le] active majorée",
    "Bemessungswert je Meter Wand, aus Boden und Auflast, mit γ_G,Q":
        (
            "[Bemessungswert:Sg] par mètre de [Wand:sg], issue [Boden:du] et de [Auflast:le], avec"
            " γ_G,Q"),
    "Bemessungswert je Meter Wand, mit γ_G,Q; positiv, wo der Boden die Wand nach unten zieht":
        (
            "[Bemessungswert:Sg] par mètre de [Wand:sg], avec γ_G,Q ; positive là où [Boden:le] "
            "entraîne [Wand:le] vers le bas"),
    "Bemessungswert je Meter Wand, mit γ_W": "[Bemessungswert:Sg] par mètre de [Wand:sg], avec γ_W",
    "Bemessungswert je Meter Wand: R_h,k / γ_M, ohne die veränderliche Auflast":
        "[Bemessungswert:Sg] par mètre de [Wand:sg] : R_h,k / γ_M, sans [Auflast:le] variable",
    "Bemessungswert je Meter Wand: R_v,k / γ_M; positiv, wo der Boden die Wand nach unten zieht":
        (
            "[Bemessungswert:Sg] par mètre de [Wand:sg] : R_v,k / γ_M ; positive là où [Boden:le] "
            "entraîne [Wand:le] vers le bas"),
    (
        "Ein Grundwasserspiegel hinter der Wand in der Tiefe t_w; darunter steht das Wasser "
        "hydrostatisch"):
        (
            "[Grundwasserspiegel:Un] derrière [Wand:le] à la profondeur t_w ; en dessous, l’eau "
            "est hydrostatique"),
    "Erddruck": "[Erddruck:Sg]",
    "Erddruck lotrecht, Bemessungswert": "[Erddruck:Sg], verticale, [Bemessungswert:sg]",
    "Erddruck waagrecht, Bemessungswert": "[Erddruck:Sg], horizontale, [Bemessungswert:sg]",
    "Erddruck: {name}": "[Erddruck:Sg] : {name}",
    "Erdwiderstand lotrecht, Bemessungswert": "[Erdwiderstand:Sg], verticale, [Bemessungswert:sg]",
    "Erdwiderstand waagrecht, Bemessungswert":
        "[Erdwiderstand:Sg], horizontale, [Bemessungswert:sg]",
    "Gelände und Auflast": "Terrain et [Auflast:sg]",
    "Gleichmässig und unbegrenzt, je m² Grundriss":
        "Uniforme et illimitée, par m² en [Grundriss:sg]",
    "Gleichmässig und unbegrenzt, je m² Grundriss – etwa Verkehr":
        "Uniforme et illimitée, par m² en [Grundriss:sg] – par exemple le trafic",
    "Grenzzustand Typ 2, ungünstig wirkend": "État limite de type 2, à effet défavorable",
    "Grenzzustand Typ 2, ungünstig wirkend – auch für den Teil aus der veränderlichen Auflast":
        (
            "État limite de type 2, à effet défavorable – aussi pour la part due à [Auflast:le] "
            "variable"),
    "Hinter der Wand steht kein Grundwasser – oder tiefer als ihr Fuss":
        "Derrière [Wand:le] ne se trouve [Grundwasser:aucun] – ou plus bas que son pied",
    "Komponenten": "Composantes",
    "Lastbeiwert des Erddrucks": "Coefficient de [Last:sg] [Erddruck:du]",
    "Lastbeiwert des Erddrucks aus Boden und Auflast":
        "Coefficient de [Last:sg] [Erddruck:du] due [Boden:au] et à [Auflast:le]",
    "Lastbeiwert des Wasserdrucks": "Coefficient de [Last:sg] de la pression de l’eau",
    "Lastbeiwert des Wassers": "Coefficient de [Last:sg] de l’eau",
    "Lotrecht vom Kopf bis zum Fuss": "Verticalement, de la tête au pied",
    "Neigung der Wand": "Inclinaison [Wand:du]",
    "Neigung des Geländes hinter der Wand": "Inclinaison du terrain derrière [Wand:le]",
    "Positiv, wo das Gelände von der Wand weg steigt":
        "Positive là où le terrain monte en s’éloignant de [Wand:le]",
    "Positiv, wo der Kopf der Wand über den Boden hängt":
        "Positive là où la tête de [Wand:le] surplombe [Boden:le]",
    "R_d = R_k / γ_M": "R_d = R_k / γ_M",
    "Ständige Auflast": "[Auflast:Sg] permanente",
    "Ständige Auflast auf dem Gelände": "[Auflast:Sg] permanente sur le terrain",
    "Tiefe des Grundwasserspiegels hinter der Wand":
        "Profondeur [Grundwasserspiegel:du] derrière [Wand:le]",
    "Veränderliche Auflast auf dem Gelände": "[Auflast:Sg] variable sur le terrain",
    "Wasserdruck waagrecht, Bemessungswert": "Pression de l’eau, horizontale, [Bemessungswert:sg]",
    "Widerstandsbeiwert des Erdwiderstands": "[Widerstandsbeiwert:Sg] de [Erdwiderstand:le]",
    "Zugzone": "Zone de traction",
    (
        "ab dem Kopf der Wand lotrecht nach unten; darunter steht das Wasser hydrostatisch und "
        "drückt auf die Wand"):
        (
            "verticalement vers le bas depuis la tête de [Wand:le] ; en dessous, l’eau est "
            "hydrostatique et pousse sur [Wand:le]"),
    (
        "an einer Grenze springt der Erddruck mit dem Beiwert der Schicht darunter; die Schichten "
        "darüber drücken wie eine Auflast ({stelle})"):
        (
            "à une limite, [Erddruck:le] saute avec le coefficient de la couche du dessous ; les "
            "couches du dessus agissent comme [Auflast:un] ({stelle})"),
    "der Erdwiderstand ist ein Widerstand, R_d = R_k / γ_M: {wert:.2f} ({sia})":
        "[Erdwiderstand:le] est [Widerstand:un], R_d = R_k / γ_M : {wert:.2f} ({sia})",
    "der Erdwiderstand nach Coulomb, mit ebener Gleitfläche ({kap}; {sia})":
        "[Erdwiderstand:le] selon Coulomb, avec [Gleitfläche:un] plane ({kap} ; {sia})",
    (
        "drainiert mit φ'_k und c'_k, undrainiert mit s_u,k ohne Reibung – dann nur bei "
        "waagrechtem Gelände ({stelle})"):
        (
            "drainé avec φ'_k et c'_k, non drainé avec s_u,k sans frottement – alors seulement "
            "avec un terrain horizontal ({stelle})"),
    (
        "e = e_a + μ · (e_0 − e_a), je Komponente; μ = {mu:g} nach Vorgabe – die Norm nennt keine "
        "Zahl"):
        (
            "e = e_a + μ · (e_0 − e_a), par composante ; μ = {mu:g} par défaut – [Norm:le] ne "
            "donne pas de valeur"),
    (
        "e = e_a + μ · (e_0 − e_a): 0 ist der aktive Erddruck, 1 der Ruhedruck – die Norm nennt "
        "keine Zahl"):
        (
            "e = e_a + μ · (e_0 − e_a) : 0 est [Erddruck:le] active, 1 [Erddruck:le] au repos – "
            "[Norm:le] ne donne pas de valeur"),
    "eine Flüssigkeit aus den Materialien; γ_w ist ihre Raumlast":
        "[Flüssigkeit:un] choisi parmi [Material:les] ; γ_w est sa [Raumlast:sg]",
    "für den Erddruck aus Boden und Auflast, ungünstig, Typ 2: {wert:.2f} ({sia})":
        (
            "pour [Erddruck:le] due [Boden:au] et à [Auflast:le], défavorable, type 2 : {wert:.2f}"
            " ({sia})"),
    "für den Wasserdruck, ungünstig, Typ 2: {wert:.2f} ({sia})":
        "pour la pression de l’eau, défavorable, type 2 : {wert:.2f} ({sia})",
    (
        "gleichmässig und unbegrenzt auf dem Gelände, je m² Grundriss ({stelle}); q_Q zählt im "
        "Erdwiderstand nicht – dort wirkt sie günstig und liegt nicht immer"):
        (
            "uniforme et illimitée sur le terrain, par m² en [Grundriss:sg] ({stelle}) ; q_Q ne "
            "compte pas dans [Erdwiderstand:le] – elle y agit favorablement et n’est pas toujours "
            "présente"),
    (
        "je Schicht ein Boden aus den Materialien: seine Raumlasten und seine Festigkeit gelten "
        "für sie"):
        (
            "par couche, [Boden:un] choisi parmi [Material:les] : ses [Raumlast:pl] et sa "
            "[Scherfestigkeit:sg] valent pour elle"),
    "jede Kraft mit allen ihren Komponenten und demselben Beiwert ({sia})":
        "chaque force avec toutes ses composantes et le même coefficient ({sia})",
    "lotrecht vom Kopf bis zum Fuss; gerechnet wird je Meter Wand":
        "verticalement, de la tête au pied ; on calcule par mètre de [Wand:sg]",
    "mit K_0, ohne Kohäsion ({sia})": "avec K_0, sans [Kohäsion:sg] ({sia})",
    "mit|wasser": "présente",
    "nach Coulomb, mit ebener Gleitfläche ({kap}; {sia})":
        "selon Coulomb, avec [Gleitfläche:un] plane ({kap} ; {sia})",
    "positiv, wo das Gelände von der Wand weg ansteigt ({stelle})":
        "positive là où le terrain monte en s’éloignant de [Wand:le] ({stelle})",
    "rau: δ nach {sia}; glatt: δ = 0": "rugueuse : δ selon {sia} ; lisse : δ = 0",
    "unter dem Spiegel rechnet der Erddruck mit der gesättigten Raumlast unter Auftrieb":
        (
            "sous [Grundwasserspiegel:le], [Erddruck:le] se calcule avec [Raumlast:le] saturée, "
            "sous poussée d’Archimède"),
    (
        "vom Kopf der Wand an nach unten, mit waagrechten Grenzen; die unterste reicht mindestens "
        "bis zum Fuss"):
        (
            "depuis la tête de [Wand:le] vers le bas, avec des limites horizontales ; la plus "
            "basse descend au moins jusqu’au pied"),
    (
        "wo die Kohäsion den aktiven Erddruck rechnerisch unter null drückt: mindestens {e:g} "
        "kN/m² oder ohne Kohäsion ({sia})"):
        (
            "là où [Kohäsion:le] ferait passer [Erddruck:le] active sous zéro : au moins {e:g} "
            "kN/m² ou sans [Kohäsion:sg] ({sia})"),
    "Neigung der Wand gegen die Lotrechte": "Inclinaison [Wand:du], comptée depuis la verticale",
    "gegen die Lotrechte, positiv, wo der Kopf der Wand über den Boden hängt ({stelle})":
        (
            "comptée depuis la verticale, positive là où la tête de [Wand:le] surplombe [Boden:le]"
            " ({stelle})"),
    "Die Wand rechnet nicht, obwohl sie beim Bauen rechnete.":
        "[Wand:Le] ne se calcule pas, alors qu’elle se calculait à la construction.",
    (
        "Die «Wand» ist eine gedachte Ebene im Boden: dort reibt Boden auf Boden, und der Erddruck"
        " wirkt parallel zum Gelände, δ = β ({kap})."):
        (
            "« [Wand:Le] » est un plan fictif dans [Boden:le] : [Boden:sg] y frotte contre "
            "[Boden:sg], et [Erddruck:le] agit parallèlement au terrain, δ = β ({kap})."),
}
