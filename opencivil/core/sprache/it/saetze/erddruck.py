# Die Sätze aus opencivil/erddruck/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Aktiver Erddruck": "[Erddruck:Sg] attiva",
    "Aktiver Erddruck des Keils": "[Erddruck:Sg] attiva del cuneo",
    "Aktiver Erddruck nach Coulomb": "[Erddruck:Sg] attiva secondo Coulomb",
    (
        "An der geneigten Wand gilt K_0 wie an einer lotrechten, unter δ zur Normalen der Wand – "
        "nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Wand:Sul] inclinata K_0 vale come su [Wand:un] verticale, a δ dalla normale "
            "[Wand:al] – per impostazione, non verificato [Norm:nel]."),
    "Auflast am Keil nach Coulomb": "[Auflast:Sg] sul cuneo di Coulomb",
    (
        "Beim erhöhten aktiven Erddruck gleitet der Boden nicht: der Keil zeigt nur, wo der aktive"
        " Erddruck ihn gleiten liesse."):
        (
            "Con [Erddruck:il] attiva maggiorata [Boden:il] non scivola: il cuneo mostra solo dove"
            " [Erddruck:il] attiva lo farebbe scivolare."),
    "Beiwerte": "Coefficienti",
    (
        "Bis in die Tiefe, in der der aktive Erddruck mit Kohäsion null wird, gilt er ohne "
        "Kohäsion ({stelle}); dort springt er auf null und wächst mit dem Rechenwert weiter."):
        (
            "Fino alla profondità in cui [Erddruck:il] attiva con [Kohäsion:sg] diventa nulla, "
            "essa vale senza [Kohäsion:sg] ({stelle}); lì salta a zero e cresce poi con il valore "
            "calcolato."),
    "Boden mit ständiger Auflast": "[Boden:Sg] con [Auflast:sg] permanente",
    "Charakteristisch": "[charakteristischer Wert:Pl]",
    (
        "Das Gelände steigt mit β = {beta:.1f}° steiler an als φ'_k / 2 = {halb:.1f}° der Schicht "
        "{name}: für so steiles Gelände nennt {stelle} den erhöhten aktiven Erddruck oder den "
        "Ruhedruck."):
        (
            "Con β = {beta:.1f}° il terreno sale più ripido di φ'_k / 2 = {halb:.1f}° dello strato"
            " {name}: per un terreno così ripido {stelle} indica [Erddruck:il] attiva maggiorata o"
            " [Erddruck:il] a riposo."),
    "Das Wasser braucht eine Raumlast über null.":
        "L’acqua richiede [Raumlast:un] maggiore di zero.",
    "Das Wasser drückt normal zur Wand: lotrecht −tan α mal so viel wie waagrecht.":
        (
            "L’acqua spinge in direzione normale [Wand:al]: in verticale vale la componente "
            "orizzontale moltiplicata per −tan α."),
    (
        "Der Anteil μ ist nach Vorgabe, nicht nachgeschlagen; vorgegeben ist μ = 0.5, das Mittel "
        "aus aktivem Erddruck und Ruhedruck."):
        (
            "La quota μ è per impostazione, non verificata [Norm:nel]; l’impostazione è μ = 0.5, "
            "la media tra [Erddruck:il] attiva e [Erddruck:il] a riposo."),
    "Der Beiwert {zeichen} muss über null liegen.":
        "Il coefficiente {zeichen} deve essere maggiore di zero.",
    (
        "Der Erddruck ist eine Einwirkung aus dem Baugrund: gerechnet mit den charakteristischen "
        "Werten des Bodens ({stelle_k}), bemessen mit dem Lastbeiwert der SIA 260 ({stelle_f}). "
        "Die Partialfaktoren γ_φ und γ_c ({tabelle}) gehen darum nicht ein."):
        (
            "[Erddruck:Il] è [Einwirkung:un] [Baugrund:del]: calcolata con [charakteristischer "
            "Wert:i] [Boden:del] ({stelle_k}), dimensionata con il coefficiente di [Last:sg] della SIA "
            "260 ({stelle_f}). [Partialfaktor:I] γ_φ e γ_c ({tabelle}) quindi non intervengono."),
    (
        "Der Erdwiderstand ist ein Widerstand des Baugrunds: gerechnet mit den charakteristischen "
        "Werten des Bodens ({stelle_k}), bemessen mit γ_M ({stelle_m}). Die Partialfaktoren γ_φ "
        "und γ_c ({tabelle}) gehen darum nicht ein."):
        (
            "[Erdwiderstand:Il] è [Widerstand:un] [Baugrund:del]: calcolata con "
            "[charakteristischer Wert:i] [Boden:del] ({stelle_k}), dimensionata con γ_M "
            "({stelle_m}). [Partialfaktor:I] γ_φ e γ_c ({tabelle}) quindi non intervengono."),
    (
        "Der Erdwiderstand setzt eine Verschiebung der Wand gegen den Boden voraus, die zum "
        "Tragwerk passen muss; passt sie nicht, zählt weniger, oder der Boden wird als Teil des "
        "Tragwerks gerechnet ({stelle})."):
        (
            "[Erdwiderstand:Il] presuppone [Verschiebung:un] [Wand:del] verso [Boden:il] "
            "compatibile con [Tragwerk:il]; altrimenti conta di meno, oppure [Boden:il] è "
            "calcolato come parte [Tragwerk:del] ({stelle})."),
    (
        "Der Grundwasserspiegel liegt {hoehe:g} m über dem Kopf der Wand – höchstens reicht er bis"
        " zum Kopf, t_w = 0."):
        (
            "[Grundwasserspiegel:Il] si trova {hoehe:g} m sopra la testa [Wand:del] – al massimo "
            "arriva alla testa, t_w = 0."),
    "Der Ruhedruck rechnet ohne Kohäsion.":
        "[Erddruck:Il] a riposo si calcola senza [Kohäsion:sg].",
    "Der Verlauf ist nicht umgelagert; wie die Stützung der Wand ihn umlagert, sagt {stelle}.":
        (
            "La distribuzione non è ridistribuita; {stelle} indica come la puntellazione "
            "[Wand:del] la ridistribuisce."),
    (
        "Der Wasserdruck ist eine Einwirkung für sich; auf beiden Seiten einer Wand darf er "
        "denselben Lastbeiwert tragen ({stelle})."):
        (
            "La pressione dell’acqua è [Einwirkung:un] a sé; su entrambi i lati [Wand:del] può "
            "avere lo stesso coefficiente di [Last:sg] ({stelle})."),
    (
        "Die Auflast q gilt je Fläche im Grundriss. Am Keil nach Coulomb wächst sie wie sein "
        "Gewicht mit seiner Breite; aus dem Gleichgewicht des Keils ({kap}) drückt sie darum mit "
        "f_q · K · q, f_q = {f:.3f} – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Auflast:Il] q vale per metro quadrato in [Grundriss:sg]. Sul cuneo di Coulomb cresce"
            " come il suo peso con la sua larghezza; [Gleichgewicht:dal] del cuneo ({kap}) spinge "
            "quindi con f_q · K · q, f_q = {f:.3f} – per impostazione, non verificato [Norm:nel]."),
    (
        "Die Gleitfläche liefe parallel zum Gelände – der Keil endet nicht und wird nicht "
        "gezeichnet."):
        (
            "[Gleitfläche:Il] sarebbe parallela alla superficie del terreno – il cuneo non termina"
            " e non viene disegnato."),
    (
        "Die Grenzen der Schichten liegen auch unter geneigtem Gelände waagrecht; jede Schicht "
        "rechnet mit ihrem Beiwert und der Last der Schichten darüber ({kap}) – nach Vorgabe, "
        "nicht nachgeschlagen: das Buch zeigt Schichten nur unter waagrechtem Gelände."):
        (
            "I limiti degli strati sono orizzontali anche sotto un terreno inclinato; ogni strato "
            "si calcola con il proprio coefficiente e [Last:il] degli strati sovrastanti ({kap}) –"
            " per impostazione, non verificato [Norm:nel]: il libro mostra strati solo sotto un "
            "terreno orizzontale."),
    "Die Schicht {name} braucht eine Dicke über null.":
        "Lo strato {name} richiede uno spessore maggiore di zero.",
    "Die Schicht {name} braucht ihre Raumlasten γ und γ_g über null.":
        "Lo strato {name} richiede i suoi [Raumlast:pl] γ e γ_g maggiori di zero.",
    (
        "Die Schicht {name} ist gesättigt mit γ_g = {gamma_g:g} kN/m³ nicht schwerer als das "
        "Wasser mit γ_w = {gamma_w:g} kN/m³ – unter dem Grundwasserspiegel trüge sie nichts."):
        (
            "Saturo, con γ_g = {gamma_g:g} kN/m³, lo strato {name} non è più pesante dell’acqua "
            "con γ_w = {gamma_w:g} kN/m³ – sotto [Grundwasserspiegel:il] non porterebbe nulla."),
    (
        "Die Schicht {name} ist undrainiert: ohne Reibung gilt der Erddruck nur bei waagrechtem "
        "Gelände ({kap}), hier ist β = {beta:.1f}°."):
        (
            "Lo strato {name} è non drenato: senza attrito [Erddruck:il] vale solo per un terreno "
            "orizzontale ({kap}); qui β = {beta:.1f}°."),
    "Die Schicht {name}: Kohäsion und Scherfestigkeit können nicht negativ sein.":
        "Lo strato {name}: [Kohäsion:il] e [Scherfestigkeit:il] non possono essere negative.",
    "Die Schicht {name}: {grund}": "Lo strato {name}: {grund}",
    "Die Schicht {name}: φ'_k = {phi:g}° liegt nicht zwischen 0° und 90°.":
        "Lo strato {name}: φ'_k = {phi:g}° non è compreso tra 0° e 90°.",
    (
        "Die Schichten reichen bis {tiefe:g} m, die Wand bis {hoehe:g} m – eine Schicht ergänzen "
        "oder die unterste dicker machen."):
        (
            "Gli strati arrivano fino a {tiefe:g} m, [Wand:il] fino a {hoehe:g} m – aggiungere uno"
            " strato o rendere più spesso quello più basso."),
    "Die Wand braucht eine Höhe über null.": "[Wand:Il] richiede un’altezza maggiore di zero.",
    "Die Wand drückt in den Boden, bis er vor ihr gleitet: der Erdwiderstand":
        "[Wand:Il] spinge [Boden:nel] finché esso scivola davanti a essa: [Erdwiderstand:il]",
    "Die Wand gibt nach, bis der Boden hinter ihr gleitet":
        "[Wand:Il] cede finché [Boden:il] dietro di essa scivola",
    "Die Wand gibt nicht nach, der Boden bleibt in Ruhe":
        "[Wand:Il] non cede, [Boden:il] resta a riposo",
    "Die Wand gibt nur beschränkt nach: zwischen aktivem Erddruck und Ruhedruck":
        "[Wand:Il] cede solo in modo limitato: tra [Erddruck:il] attiva e [Erddruck:il] a riposo",
    (
        "Die Wand im Schnitt, je Meter Länge. Die Tiefe z zählt ab dem Kopf der Wand lotrecht nach"
        " unten; die Schichten liegen vom Kopf an waagrecht untereinander, das Gelände beginnt am "
        "Kopf und ist um β geneigt. Die Auflast liegt unbegrenzt und gleichmässig auf dem Gelände,"
        " je Fläche im Grundriss; unter dem Grundwasserspiegel steht das Wasser hydrostatisch."):
        (
            "[Wand:Il] in [Schnitt:sg], per metro di lunghezza. La profondità z si misura in "
            "verticale verso il basso dalla testa [Wand:del]; gli strati giacciono orizzontali uno"
            " sotto l’altro a partire dalla testa, il terreno inizia alla testa ed è inclinato di "
            "β. [Auflast:Il] è illimitato e uniforme sul terreno, per metro quadrato in "
            "[Grundriss:sg]; sotto [Grundwasserspiegel:il] l’acqua è idrostatica."),
    "Die Wand ist glatt: δ = 0 ({stelle}).": "[Wand:Il] è liscia: δ = 0 ({stelle}).",
    (
        "Die Wand ist rau: δ = 2/3 · φ'_k beim aktiven Erddruck, δ = β beim Ruhedruck, δ = −φ'_k /"
        " 2 beim Erdwiderstand ({stelle})."):
        (
            "[Wand:Il] è scabra: δ = 2/3 · φ'_k per [Erddruck:il] attiva, δ = β per [Erddruck:il] "
            "a riposo, δ = −φ'_k / 2 per [Erdwiderstand:il] ({stelle})."),
    "Die ständige Auflast kann nicht negativ sein.":
        "[Auflast:Il] permanente non può essere negativo.",
    "Die veränderliche Auflast kann nicht negativ sein.":
        "[Auflast:Il] variabile non può essere negativo.",
    (
        "Die veränderliche Auflast zählt im Erdwiderstand nicht: sie wirkt günstig und liegt nicht"
        " immer – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Auflast:Il] variabile non conta [Erdwiderstand:nel]: agisce in modo favorevole e non"
            " è sempre presente – per impostazione, non verificato [Norm:nel]."),
    (
        "Ecken des Gleitkeils, x waagrecht ab dem Kopf der Wand in den Boden, z ab dem Kopf nach "
        "unten, in m: {ecken}."):
        (
            "[Ecke:Pl] del cuneo di [Gleiten:sg], x in orizzontale dalla testa [Wand:del] verso"
            " [Boden:il], z verso il basso dalla testa, in m: {ecken}."),
    (
        "Eine undrainierte Schicht rechnet ohne Reibung, φ = 0, mit c = s_u,k und totalen "
        "Spannungen ({kap}): K_h = 1 und K_v = −tan α."):
        (
            "Uno strato non drenato si calcola senza attrito, φ = 0, con c = s_u,k e [Spannung:pl]"
            " totali ({kap}): K_h = 1 e K_v = −tan α."),
    "Erddruck lotrecht": "[Erddruck:Sg], verticale",
    "Erddruck waagrecht": "[Erddruck:Sg], orizzontale",
    "Erdwiderstand des Keils": "[Erdwiderstand:Sg] del cuneo",
    "Erdwiderstand lotrecht": "[Erdwiderstand:Sg], verticale",
    "Erdwiderstand nach Coulomb": "[Erdwiderstand:Sg] secondo Coulomb",
    "Erdwiderstand waagrecht": "[Erdwiderstand:Sg], orizzontale",
    "Erhöht aktiv, je Komponente": "Attiva maggiorata, per componente",
    "Gerechnet wird der Erdwiderstand.": "Si calcola [Erdwiderstand:il].",
    "Gerechnet wird der Ruhedruck.": "Si calcola [Erddruck:il] a riposo.",
    "Gerechnet wird der aktive Erddruck.": "Si calcola [Erddruck:il] attiva.",
    (
        "Gerechnet wird der erhöhte aktive Erddruck, mit μ = {mu:g} zwischen aktivem Erddruck und "
        "Ruhedruck."):
        (
            "Si calcola [Erddruck:il] attiva maggiorata, con μ = {mu:g} tra [Erddruck:il] attiva e"
            " [Erddruck:il] a riposo."),
    (
        "Hängt die Standfestigkeit am Erdwiderstand, liegt die Sohle vor der Wand um Δa tiefer: "
        "frei stehend 10 % der Wandhöhe, gestützt 10 % der Höhe zwischen der untersten Stütze und "
        "der Sohle, je höchstens 0.50 m ({stelle})."):
        (
            "Se la stabilità dipende [Erdwiderstand:dal], il fondo dello scavo davanti [Wand:al] "
            "si trova Δa più in basso: per [Wand:un] autoportante 10 % della sua altezza, per "
            "[Wand:un] puntellata 10 % dell’altezza tra il puntello più basso e il fondo dello "
            "scavo, al massimo 0.50 m in ciascun caso ({stelle})."),
    (
        "Im Buch steht im Nenner von l cos α statt cos ϑ ({kap}) – ein Druckfehler: für α = β = 0 "
        "gäbe das H / tan ϑ, die Gleitfläche ist aber H / sin ϑ lang. Hier steht cos ϑ."):
        (
            "Nel libro il denominatore di l contiene cos α invece di cos ϑ ({kap}) – un refuso: "
            "per α = β = 0 darebbe H / tan ϑ, ma [Gleitfläche:il] è lunga H / sin ϑ. Qui si usa "
            "cos ϑ."),
    (
        "In einer undrainierten Schicht gilt dasselbe mit s_u,k – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "In uno strato non drenato vale lo stesso con s_u,k – per impostazione, non verificato"
            " [Norm:nel]."),
    (
        "In einer undrainierten Schicht hängt ohne Reibung nur der Anteil der Kohäsion an ϑ: ϑ ist"
        " dort die Neigung, unter der sie am wenigsten trägt."):
        (
            "In uno strato non drenato, senza attrito, solo la quota [Kohäsion:del] dipende da ϑ: "
            "ϑ è lì l’inclinazione con cui essa porta di meno."),
    (
        "Je Schicht die Neigung ϑ, unter der ihr Keil ohne Kohäsion den grössten aktiven Erddruck "
        "gibt – derselbe Keil, aus dem ihr K kommt; die Kohäsion zählt danach für sich."):
        (
            "Per ogni strato l’inclinazione ϑ con cui il suo cuneo senza [Kohäsion:sg] dà "
            "[Erddruck:il] attiva massima – lo stesso cuneo da cui viene il suo K; [Kohäsion:il] "
            "conta poi a parte."),
    (
        "Je Schicht die Neigung ϑ, unter der ihr Keil ohne Kohäsion den kleinsten Erdwiderstand "
        "gibt – derselbe Keil, aus dem ihr K kommt; die Kohäsion zählt danach für sich."):
        (
            "Per ogni strato l’inclinazione ϑ con cui il suo cuneo senza [Kohäsion:sg] dà "
            "[Erdwiderstand:il] minima – lo stesso cuneo da cui viene il suo K; [Kohäsion:il] "
            "conta poi a parte."),
    "Jede Kraft mit allen ihren Komponenten mit demselben Beiwert ({stelle}).":
        "Ogni forza con tutte le sue componenti con lo stesso coefficiente ({stelle}).",
    (
        "K_ph,CK ist der Erdwiderstand nach Caquot-Kérisel mit gekrümmter Gleitfläche ({kap}, "
        "abgelesen, für φ' von 15° bis 45°). Mit ebener Gleitfläche gibt Coulomb mehr; bis |δ| ≤ "
        "φ'/2 bleibt der Unterschied klein, und es gilt Coulomb ({kap_eben})."):
        (
            "K_ph,CK è [Erdwiderstand:il] secondo Caquot-Kérisel con [Gleitfläche:un] curva "
            "({kap}, letta, per φ' da 15° a 45°). Con [Gleitfläche:un] piana Coulomb dà di più; "
            "fino a |δ| ≤ φ'/2 la differenza resta piccola, e vale Coulomb ({kap_eben})."),
    "Keil mit ebener Gleitfläche": "Cuneo con [Gleitfläche:un] piana",
    "Kraft und Angriffspunkt je Meter Wand": "Forza e punto di applicazione per metro di [Wand:sg]",
    (
        "Mit δ < 0 schiebt der Erdwiderstand die Wand nach oben: die lotrechten Kräfte an der "
        "Wand, ihr Gewicht mitgezählt, müssen nach unten zeigen, sonst ist die Wandreibung "
        "überschätzt ({stelle})."):
        (
            "Con δ < 0 [Erdwiderstand:il] spinge [Wand:il] verso l’alto: le forze verticali "
            "[Wand:sul], compreso il suo peso, devono essere dirette verso il basso, altrimenti "
            "l’attrito [Wand:sul] è sovrastimato ({stelle})."),
    "Neigung der Gleitfläche": "Inclinazione [Gleitfläche:del]",
    "Nicht gerechnet": "Non calcolato",
    "Noch keine Schicht – die Schichten hinter der Wand von oben nach unten eingeben.":
        "Ancora nessuno strato – inserire gli strati dietro [Wand:il] dall’alto verso il basso.",
    "Resultierende": "Risultanti",
    "Ruhedruck": "[Erddruck:Sg] a riposo",
    "Ruhedruckbeiwert für normal konsolidierten Boden":
        "Coefficiente di [Erddruck:sg] a riposo per [Boden:un] normalmente consolidato",
    "Spannungen im Boden": "[Spannung:Pl] [Boden:nel]",
    (
        "Steckt die Wand unten im Boden, gilt der Lastbeiwert nur über der Aushubkote; darunter "
        "zählt der aktive Erddruck charakteristisch ({stelle})."):
        (
            "Se [Wand:il] è infissa [Boden:nel] alla base, il coefficiente di [Last:sg] vale solo sopra"
            " la quota di scavo; al di sotto [Erddruck:il] attiva conta senza coefficiente ({stelle})."),
    (
        "Undrainiert steht statt σ'_v die totale Spannung σ_v, statt c'_k die Scherfestigkeit "
        "s_u,k, und das Wasser steckt in σ_v: es drückt dort nicht für sich ({kap})."):
        (
            "In condizioni non drenate [Spannung:il] totale σ_v sostituisce σ'_v, "
            "[Scherfestigkeit:il] s_u,k sostituisce c'_k, e l’acqua è compresa in σ_v: lì non "
            "spinge a parte ({kap})."),
    "Ursache": "Causa",
    "Vergleich mit gekrümmter Gleitfläche": "Confronto con [Gleitfläche:un] curva",
    "Verlauf über die Tiefe": "Distribuzione lungo la profondità",
    "Verlauf, charakteristisch": "Distribuzione, caratteristica",
    "Veränderliche Auflast": "[Auflast:Sg] variabile",
    (
        "Vom Fuss der Wand an läuft die Gleitfläche in jeder Schicht unter deren ϑ bis zur "
        "nächsten Grenze, in der obersten bis zum Gelände."):
        (
            "Dal piede [Wand:del] [Gleitfläche:il] sale in ogni strato con il suo ϑ fino al limite"
            " successivo, nel più alto fino alla superficie del terreno."),
    "Waagrecht und lotrecht": "Orizzontale e verticale",
    "Wand und Boden": "[Wand:Sg] e [Boden:sg]",
    "Was die veränderliche Auflast beiträgt, ist der Erddruck mit ihr weniger der ohne sie.":
        (
            "Il contributo [Auflast:del] variabile è [Erddruck:il] con esso meno quella senza di "
            "esso."),
    (
        "Was die veränderliche Auflast beiträgt, ist der Erddruck mit ihr weniger der ohne sie; wo"
        " sie die Zugzone verschiebt, kann das stellenweise negativ sein."):
        (
            "Il contributo [Auflast:del] variabile è [Erddruck:il] con esso meno quella senza di "
            "esso; dove esso sposta la zona di trazione, può essere localmente negativo."),
    "Wasserdruck waagrecht": "Pressione dell’acqua, orizzontale",
    (
        "Wird hinter der Wand verdichtet, ist auch der Verdichtungsdruck zu bedenken; stark "
        "verdichtet kann er über dem Ruhedruck liegen ({stelle})."):
        (
            "Se dietro [Wand:il] si compatta, occorre considerare anche la pressione di "
            "costipamento; con un forte costipamento può superare [Erddruck:il] a riposo "
            "({stelle})."),
    "Wo der Erddruck mit Kohäsion unter 5 kN/m² läge, gilt 5 kN/m²":
        "Dove [Erddruck:il] con [Kohäsion:sg] sarebbe sotto 5 kN/m², vale 5 kN/m²",
    (
        "Wo der Erddruck mit Kohäsion unter null läge, gilt er ohne Kohäsion; darunter springt er "
        "auf den Rechenwert"):
        (
            "Dove [Erddruck:il] con [Kohäsion:sg] sarebbe negativa, vale senza [Kohäsion:sg]; più "
            "in basso salta al valore calcolato"),
    (
        "Wo der aktive Erddruck mit Kohäsion unter 5 kN/m² läge, gilt 5 kN/m² ({stelle}). Bis "
        "wohin, ist nach Vorgabe, nicht nachgeschlagen: bis der Rechenwert 5 kN/m² erreicht – so "
        "springt der Verlauf nicht."):
        (
            "Dove [Erddruck:il] attiva con [Kohäsion:sg] sarebbe sotto 5 kN/m², vale 5 kN/m² "
            "({stelle}). Fin dove è per impostazione, non verificato [Norm:nel]: finché il valore "
            "calcolato raggiunge 5 kN/m² – così la distribuzione non salta."),
    "Zusammen": "Totale",
    "aktiv": "attiva",
    "c' = 0 bis zur Tiefe, wo der Rechenwert null wird":
        "c' = 0 fino alla profondità in cui il valore calcolato diventa nullo",
    "erhöht aktiv": "attiva maggiorata",
    "glatt": "liscia",
    "in Ruhe": "a riposo",
    "kein Grundwasser": "[Grundwasser:nessun]",
    "mindestens 5 kN/m²": "almeno 5 kN/m²",
    "passiv": "passiva",
    "rau": "scabra",
    "zählt nicht": "non conta",
    (
        "α ist positiv, wo der Kopf der Wand über den Boden hängt, β, wo das Gelände von der Wand "
        "weg steigt, δ, wo der Boden an der Wand absinkt ({stelle}). e_h drückt gegen die Wand, "
        "e_v ist positiv, wo der Boden die Wand nach unten zieht."):
        (
            "α è positivo dove la testa [Wand:del] sporge sopra [Boden:il], β dove il terreno sale"
            " allontanandosi [Wand:dal], δ dove [Boden:il] scende lungo [Wand:il] ({stelle}). e_h "
            "spinge contro [Wand:il], e_v è positivo dove [Boden:il] trascina [Wand:il] verso il "
            "basso."),
    (
        "δ = 0: eine glatte Wand, etwa beschichtet, oder kaum Verschiebung zwischen Wand und Boden"
        " ({stelle})"):
        (
            "δ = 0: [Wand:un] liscia, ad esempio rivestita, o quasi [Verschiebung:nessun] tra "
            "[Wand:il] e [Boden:il] ({stelle})"),
    "δ = 2/3 · φ'_k aktiv, δ = β beim Ruhedruck, δ = −φ'_k / 2 passiv ({stelle})":
        (
            "δ = 2/3 · φ'_k per [Erddruck:il] attiva, δ = β a riposo, δ = −φ'_k / 2 per "
            "[Erdwiderstand:il] ({stelle})"),
    (
        "μ = {mu:g} liegt nicht zwischen 0 und 1 – der erhöhte aktive Erddruck liegt zwischen "
        "aktivem Erddruck und Ruhedruck."):
        (
            "μ = {mu:g} non è compreso tra 0 e 1 – [Erddruck:il] attiva maggiorata sta tra "
            "[Erddruck:il] attiva e [Erddruck:il] a riposo."),
    "Ab dem Kopf der Wand lotrecht nach unten; t_w = 0: das Wasser steht bis zum Kopf":
        (
            "In verticale verso il basso dalla testa [Wand:del]; t_w = 0: l’acqua arriva fino alla"
            " testa"),
    "Anteil des Ruhedrucks": "Quota [Erddruck:del] a riposo",
    "Anteil des Ruhedrucks am erhöhten aktiven Erddruck":
        "Quota [Erddruck:del] a riposo [Erddruck:nel] attiva maggiorata",
    "Bemessungswert je Meter Wand, aus Boden und Auflast, mit γ_G,Q":
        "[Bemessungswert:Sg] per metro di [Wand:sg], dovuto [Boden:al] e [Auflast:al], con γ_G,Q",
    "Bemessungswert je Meter Wand, mit γ_G,Q; positiv, wo der Boden die Wand nach unten zieht":
        (
            "[Bemessungswert:Sg] per metro di [Wand:sg], con γ_G,Q; positivo dove [Boden:il] "
            "trascina [Wand:il] verso il basso"),
    "Bemessungswert je Meter Wand, mit γ_W": "[Bemessungswert:Sg] per metro di [Wand:sg], con γ_W",
    "Bemessungswert je Meter Wand: R_h,k / γ_M, ohne die veränderliche Auflast":
        "[Bemessungswert:Sg] per metro di [Wand:sg]: R_h,k / γ_M, senza [Auflast:il] variabile",
    "Bemessungswert je Meter Wand: R_v,k / γ_M; positiv, wo der Boden die Wand nach unten zieht":
        (
            "[Bemessungswert:Sg] per metro di [Wand:sg]: R_v,k / γ_M; positivo dove [Boden:il] "
            "trascina [Wand:il] verso il basso"),
    (
        "Ein Grundwasserspiegel hinter der Wand in der Tiefe t_w; darunter steht das Wasser "
        "hydrostatisch"):
        (
            "[Grundwasserspiegel:Un] dietro [Wand:il] alla profondità t_w; al di sotto l’acqua è "
            "idrostatica"),
    "Erddruck": "[Erddruck:Sg]",
    "Erddruck lotrecht, Bemessungswert": "[Erddruck:Sg], verticale, [Bemessungswert:sg]",
    "Erddruck waagrecht, Bemessungswert": "[Erddruck:Sg], orizzontale, [Bemessungswert:sg]",
    "Erddruck: {name}": "[Erddruck:Sg]: {name}",
    "Erdwiderstand lotrecht, Bemessungswert": "[Erdwiderstand:Sg], verticale, [Bemessungswert:sg]",
    "Erdwiderstand waagrecht, Bemessungswert":
        "[Erdwiderstand:Sg], orizzontale, [Bemessungswert:sg]",
    "Gelände und Auflast": "Terreno e [Auflast:sg]",
    "Gleichmässig und unbegrenzt, je m² Grundriss":
        "Uniforme e illimitato, per m² in [Grundriss:sg]",
    "Gleichmässig und unbegrenzt, je m² Grundriss – etwa Verkehr":
        "Uniforme e illimitato, per m² in [Grundriss:sg] – ad esempio il traffico",
    "Grenzzustand Typ 2, ungünstig wirkend": "Stato limite di tipo 2, ad effetto sfavorevole",
    "Grenzzustand Typ 2, ungünstig wirkend – auch für den Teil aus der veränderlichen Auflast":
        (
            "Stato limite di tipo 2, ad effetto sfavorevole – anche per la parte dovuta "
            "[Auflast:al] variabile"),
    "Hinter der Wand steht kein Grundwasser – oder tiefer als ihr Fuss":
        "Dietro [Wand:il] non c’è [Grundwasser:sg] – oppure si trova più in basso del suo piede",
    "Komponenten": "Componenti",
    "Lastbeiwert des Erddrucks": "Coefficiente di [Last:sg] [Erddruck:del]",
    "Lastbeiwert des Erddrucks aus Boden und Auflast":
        "Coefficiente di [Last:sg] [Erddruck:del] dovuta [Boden:al] e [Auflast:al]",
    "Lastbeiwert des Wasserdrucks": "Coefficiente di [Last:sg] della pressione dell’acqua",
    "Lastbeiwert des Wassers": "Coefficiente di [Last:sg] dell’acqua",
    "Lotrecht vom Kopf bis zum Fuss": "In verticale, dalla testa al piede",
    "Neigung der Wand": "Inclinazione [Wand:del]",
    "Neigung der Wand gegen die Lotrechte": "Inclinazione [Wand:del] rispetto alla verticale",
    "Neigung des Geländes hinter der Wand": "Inclinazione del terreno dietro [Wand:il]",
    "Positiv, wo das Gelände von der Wand weg steigt":
        "Positiva dove il terreno sale allontanandosi [Wand:dal]",
    "Positiv, wo der Kopf der Wand über den Boden hängt":
        "Positiva dove la testa [Wand:del] sporge sopra [Boden:il]",
    "R_d = R_k / γ_M": "R_d = R_k / γ_M",
    "Ständige Auflast": "[Auflast:Sg] permanente",
    "Ständige Auflast auf dem Gelände": "[Auflast:Sg] permanente sul terreno",
    "Tiefe des Grundwasserspiegels hinter der Wand":
        "Profondità [Grundwasserspiegel:del] dietro [Wand:il]",
    "Veränderliche Auflast auf dem Gelände": "[Auflast:Sg] variabile sul terreno",
    "Wasserdruck waagrecht, Bemessungswert":
        "Pressione dell’acqua, orizzontale, [Bemessungswert:sg]",
    "Widerstandsbeiwert des Erdwiderstands": "[Widerstandsbeiwert:Sg] [Erdwiderstand:del]",
    "Zugzone": "Zona di trazione",
    (
        "ab dem Kopf der Wand lotrecht nach unten; darunter steht das Wasser hydrostatisch und "
        "drückt auf die Wand"):
        (
            "in verticale verso il basso dalla testa [Wand:del]; al di sotto l’acqua è idrostatica"
            " e spinge [Wand:sul]"),
    (
        "an einer Grenze springt der Erddruck mit dem Beiwert der Schicht darunter; die Schichten "
        "darüber drücken wie eine Auflast ({stelle})"):
        (
            "a un limite [Erddruck:il] salta con il coefficiente dello strato sottostante; gli "
            "strati sovrastanti agiscono come [Auflast:un] ({stelle})"),
    "der Erdwiderstand ist ein Widerstand, R_d = R_k / γ_M: {wert:.2f} ({sia})":
        "[Erdwiderstand:il] è [Widerstand:un], R_d = R_k / γ_M: {wert:.2f} ({sia})",
    "der Erdwiderstand nach Coulomb, mit ebener Gleitfläche ({kap}; {sia})":
        "[Erdwiderstand:il] secondo Coulomb, con [Gleitfläche:un] piana ({kap}; {sia})",
    (
        "drainiert mit φ'_k und c'_k, undrainiert mit s_u,k ohne Reibung – dann nur bei "
        "waagrechtem Gelände ({stelle})"):
        (
            "drenato con φ'_k e c'_k, non drenato con s_u,k senza attrito – allora solo con "
            "terreno orizzontale ({stelle})"),
    (
        "e = e_a + μ · (e_0 − e_a), je Komponente; μ = {mu:g} nach Vorgabe – die Norm nennt keine "
        "Zahl"):
        (
            "e = e_a + μ · (e_0 − e_a), per componente; μ = {mu:g} per impostazione – [Norm:il] "
            "non indica alcun valore"),
    (
        "e = e_a + μ · (e_0 − e_a): 0 ist der aktive Erddruck, 1 der Ruhedruck – die Norm nennt "
        "keine Zahl"):
        (
            "e = e_a + μ · (e_0 − e_a): 0 è [Erddruck:il] attiva, 1 [Erddruck:il] a riposo – "
            "[Norm:il] non indica alcun valore"),
    "eine Flüssigkeit aus den Materialien; γ_w ist ihre Raumlast":
        "[Flüssigkeit:un] scelto tra [Material:i]; γ_w è il suo [Raumlast:sg]",
    "für den Erddruck aus Boden und Auflast, ungünstig, Typ 2: {wert:.2f} ({sia})":
        (
            "per [Erddruck:il] dovuta [Boden:al] e [Auflast:al], sfavorevole, tipo 2: {wert:.2f} "
            "({sia})"),
    "für den Wasserdruck, ungünstig, Typ 2: {wert:.2f} ({sia})":
        "per la pressione dell’acqua, sfavorevole, tipo 2: {wert:.2f} ({sia})",
    "gegen die Lotrechte, positiv, wo der Kopf der Wand über den Boden hängt ({stelle})":
        (
            "rispetto alla verticale, positiva dove la testa [Wand:del] sporge sopra [Boden:il] "
            "({stelle})"),
    (
        "gleichmässig und unbegrenzt auf dem Gelände, je m² Grundriss ({stelle}); q_Q zählt im "
        "Erdwiderstand nicht – dort wirkt sie günstig und liegt nicht immer"):
        (
            "uniforme e illimitato sul terreno, per m² in [Grundriss:sg] ({stelle}); q_Q non conta"
            " [Erdwiderstand:nel] – lì agisce in modo favorevole e non è sempre presente"),
    (
        "je Schicht ein Boden aus den Materialien: seine Raumlasten und seine Festigkeit gelten "
        "für sie"):
        (
            "per strato [Boden:un] scelto tra [Material:i]: i suoi [Raumlast:pl] e la sua "
            "[Scherfestigkeit:sg] valgono per esso"),
    "jede Kraft mit allen ihren Komponenten und demselben Beiwert ({sia})":
        "ogni forza con tutte le sue componenti e lo stesso coefficiente ({sia})",
    "lotrecht vom Kopf bis zum Fuss; gerechnet wird je Meter Wand":
        "in verticale, dalla testa al piede; si calcola per metro di [Wand:sg]",
    "mit K_0, ohne Kohäsion ({sia})": "con K_0, senza [Kohäsion:sg] ({sia})",
    "mit|wasser": "presente",
    "nach Coulomb, mit ebener Gleitfläche ({kap}; {sia})":
        "secondo Coulomb, con [Gleitfläche:un] piana ({kap}; {sia})",
    "positiv, wo das Gelände von der Wand weg ansteigt ({stelle})":
        "positiva dove il terreno sale allontanandosi [Wand:dal] ({stelle})",
    "rau: δ nach {sia}; glatt: δ = 0": "scabra: δ secondo {sia}; liscia: δ = 0",
    "unter dem Spiegel rechnet der Erddruck mit der gesättigten Raumlast unter Auftrieb":
        (
            "sotto [Grundwasserspiegel:il] [Erddruck:il] si calcola con [Raumlast:il] saturo, "
            "ridotto dalla spinta idrostatica"),
    (
        "vom Kopf der Wand an nach unten, mit waagrechten Grenzen; die unterste reicht mindestens "
        "bis zum Fuss"):
        (
            "dalla testa [Wand:del] verso il basso, con limiti orizzontali; il più basso arriva "
            "almeno fino al piede"),
    (
        "wo die Kohäsion den aktiven Erddruck rechnerisch unter null drückt: mindestens {e:g} "
        "kN/m² oder ohne Kohäsion ({sia})"):
        (
            "dove [Kohäsion:il] porterebbe [Erddruck:il] attiva sotto zero: almeno {e:g} kN/m² "
            "oppure senza [Kohäsion:sg] ({sia})"),
    "Die Wand rechnet nicht, obwohl sie beim Bauen rechnete.":
        "[Wand:Il] non si calcola, benché si calcolasse alla costruzione.",
    (
        "Die «Wand» ist eine gedachte Ebene im Boden: dort reibt Boden auf Boden, und der Erddruck"
        " wirkt parallel zum Gelände, δ = β ({kap})."):
        (
            "«[Wand:Il]» è una superficie fittizia [Boden:nel]: lì [Boden:il] sfrega [Boden:sul], "
            "e [Erddruck:il] agisce parallelamente al terreno, δ = β ({kap})."),
}
