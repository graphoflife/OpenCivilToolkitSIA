# Die Sätze aus opencivil/erddruck/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Aktiver Erddruck": "Active [Erddruck:sg]",
    "Aktiver Erddruck des Keils": "Active [Erddruck:sg] of the wedge",
    "Aktiver Erddruck nach Coulomb": "Active [Erddruck:sg] according to Coulomb",
    (
        "An der geneigten Wand gilt K_0 wie an einer lotrechten, unter δ zur Normalen der Wand – "
        "nach Vorgabe, nicht nachgeschlagen."):
        (
            "On the inclined [Wand:sg], K_0 applies as on a vertical one, at δ to the normal of "
            "the [Wand:sg] – by default, not looked up."),
    "Auflast am Keil nach Coulomb": "[Auflast:Sg] on the Coulomb wedge",
    (
        "Beim erhöhten aktiven Erddruck gleitet der Boden nicht: der Keil zeigt nur, wo der aktive"
        " Erddruck ihn gleiten liesse."):
        (
            "With increased active [Erddruck:sg], the [Boden:sg] does not slide: the wedge only shows "
            "where the active [Erddruck:sg] would let it slide."),
    "Beiwerte": "Coefficients",
    (
        "Bis in die Tiefe, in der der aktive Erddruck mit Kohäsion null wird, gilt er ohne "
        "Kohäsion ({stelle}); dort springt er auf null und wächst mit dem Rechenwert weiter."):
        (
            "Down to the depth at which the active [Erddruck:sg] with [Kohäsion:sg] becomes zero, "
            "it applies without [Kohäsion:sg] ({stelle}); there it jumps to zero and then grows "
            "with the computed value."),
    "Boden mit ständiger Auflast": "[Boden:Sg] with permanent [Auflast:sg]",
    "Charakteristisch": "[charakteristischer Wert:Pl]",
    (
        "Das Gelände steigt mit β = {beta:.1f}° steiler an als φ'_k / 2 = {halb:.1f}° der Schicht "
        "{name}: für so steiles Gelände nennt {stelle} den erhöhten aktiven Erddruck oder den "
        "Ruhedruck."):
        (
            "With β = {beta:.1f}°, the terrain surface rises more steeply than φ'_k / 2 = "
            "{halb:.1f}° of the layer {name}: for terrain this steep, {stelle} names increased "
            "active [Erddruck:sg] or [Erddruck:sg] at rest."),
    "Das Wasser braucht eine Raumlast über null.": "The water needs [Raumlast:a] above zero.",
    "Das Wasser drückt normal zur Wand: lotrecht −tan α mal so viel wie waagrecht.":
        (
            "The water presses normal to the [Wand:sg]: vertically −tan α times as much as "
            "horizontally."),
    (
        "Der Anteil μ ist nach Vorgabe, nicht nachgeschlagen; vorgegeben ist μ = 0.5, das Mittel "
        "aus aktivem Erddruck und Ruhedruck."):
        (
            "The share μ is by default, not looked up; the default is μ = 0.5, the mean of active "
            "[Erddruck:sg] and [Erddruck:sg] at rest."),
    "Der Beiwert {zeichen} muss über null liegen.": "The coefficient {zeichen} must be above zero.",
    (
        "Der Erddruck ist eine Einwirkung aus dem Baugrund: gerechnet mit den charakteristischen "
        "Werten des Bodens ({stelle_k}), bemessen mit dem Lastbeiwert der SIA 260 ({stelle_f}). "
        "Die Partialfaktoren γ_φ und γ_c ({tabelle}) gehen darum nicht ein."):
        (
            "The [Erddruck:sg] is [Einwirkung:a] from the [Baugrund:sg]: calculated with the "
            "[charakteristischer Wert:pl] of the [Boden:sg] ({stelle_k}), factored with the [Last:sg] "
            "factor of SIA 260 ({stelle_f}). The [Partialfaktor:pl] γ_φ and γ_c ({tabelle}) "
            "therefore do not enter."),
    (
        "Der Erdwiderstand ist ein Widerstand des Baugrunds: gerechnet mit den charakteristischen "
        "Werten des Bodens ({stelle_k}), bemessen mit γ_M ({stelle_m}). Die Partialfaktoren γ_φ "
        "und γ_c ({tabelle}) gehen darum nicht ein."):
        (
            "The [Erdwiderstand:sg] is [Widerstand:a] of the [Baugrund:sg]: calculated with the "
            "[charakteristischer Wert:pl] of the [Boden:sg] ({stelle_k}), factored with γ_M "
            "({stelle_m}). The [Partialfaktor:pl] γ_φ and γ_c ({tabelle}) therefore do not enter."),
    (
        "Der Erdwiderstand setzt eine Verschiebung der Wand gegen den Boden voraus, die zum "
        "Tragwerk passen muss; passt sie nicht, zählt weniger, oder der Boden wird als Teil des "
        "Tragwerks gerechnet ({stelle})."):
        (
            "The [Erdwiderstand:sg] requires [Verschiebung:a] of the [Wand:sg] towards the [Boden:sg] "
            "that must suit the [Tragwerk:sg]; if it does not, less counts, or the [Boden:sg] is "
            "calculated as part of the [Tragwerk:sg] ({stelle})."),
    (
        "Der Grundwasserspiegel liegt {hoehe:g} m über dem Kopf der Wand – höchstens reicht er bis"
        " zum Kopf, t_w = 0."):
        (
            "The [Grundwasserspiegel:sg] lies {hoehe:g} m above the top of the [Wand:sg] – at most"
            " it reaches the top, t_w = 0."),
    "Der Ruhedruck rechnet ohne Kohäsion.":
        "The [Erddruck:sg] at rest is calculated without [Kohäsion:sg].",
    "Der Verlauf ist nicht umgelagert; wie die Stützung der Wand ihn umlagert, sagt {stelle}.":
        (
            "The distribution is not redistributed; {stelle} states how the propping of the "
            "[Wand:sg] redistributes it."),
    (
        "Der Wasserdruck ist eine Einwirkung für sich; auf beiden Seiten einer Wand darf er "
        "denselben Lastbeiwert tragen ({stelle})."):
        (
            "The water pressure is [Einwirkung:a] of its own; on both sides of [Wand:a] it may "
            "carry the same [Last:sg] factor ({stelle})."),
    (
        "Die Auflast q gilt je Fläche im Grundriss. Am Keil nach Coulomb wächst sie wie sein "
        "Gewicht mit seiner Breite; aus dem Gleichgewicht des Keils ({kap}) drückt sie darum mit "
        "f_q · K · q, f_q = {f:.3f} – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The [Auflast:sg] q applies per square metre in [Grundriss:sg]. On the Coulomb wedge "
            "it grows with the wedge’s width, like its weight; from the [Gleichgewicht:sg] of the "
            "wedge ({kap}) it therefore presses with f_q · K · q, f_q = {f:.3f} – by default, not "
            "looked up."),
    (
        "Die Gleitfläche liefe parallel zum Gelände – der Keil endet nicht und wird nicht "
        "gezeichnet."):
        (
            "The [Gleitfläche:sg] would run parallel to the terrain surface – the wedge has no end"
            " and is not drawn."),
    (
        "Die Grenzen der Schichten liegen auch unter geneigtem Gelände waagrecht; jede Schicht "
        "rechnet mit ihrem Beiwert und der Last der Schichten darüber ({kap}) – nach Vorgabe, "
        "nicht nachgeschlagen: das Buch zeigt Schichten nur unter waagrechtem Gelände."):
        (
            "The layer boundaries are horizontal even below an inclined terrain surface; each "
            "layer is calculated with its own coefficient and the [Last:sg] of the layers above "
            "({kap}) – by default, not looked up: the book shows layers only below a horizontal "
            "terrain surface."),
    "Die Schicht {name} braucht eine Dicke über null.":
        "The layer {name} needs a thickness above zero.",
    "Die Schicht {name} braucht ihre Raumlasten γ und γ_g über null.":
        "The layer {name} needs its [Raumlast:pl] γ and γ_g above zero.",
    (
        "Die Schicht {name} ist gesättigt mit γ_g = {gamma_g:g} kN/m³ nicht schwerer als das "
        "Wasser mit γ_w = {gamma_w:g} kN/m³ – unter dem Grundwasserspiegel trüge sie nichts."):
        (
            "Saturated, with γ_g = {gamma_g:g} kN/m³, the layer {name} is not heavier than the "
            "water with γ_w = {gamma_w:g} kN/m³ – below the [Grundwasserspiegel:sg] it would carry"
            " nothing."),
    (
        "Die Schicht {name} ist undrainiert: ohne Reibung gilt der Erddruck nur bei waagrechtem "
        "Gelände ({kap}), hier ist β = {beta:.1f}°."):
        (
            "The layer {name} is undrained: without friction, the [Erddruck:sg] applies only to a "
            "horizontal terrain surface ({kap}); here β = {beta:.1f}°."),
    "Die Schicht {name}: Kohäsion und Scherfestigkeit können nicht negativ sein.":
        "The layer {name}: [Kohäsion:sg] and [Scherfestigkeit:sg] cannot be negative.",
    "Die Schicht {name}: {grund}": "The layer {name}: {grund}",
    "Die Schicht {name}: φ'_k = {phi:g}° liegt nicht zwischen 0° und 90°.":
        "The layer {name}: φ'_k = {phi:g}° is not between 0° and 90°.",
    (
        "Die Schichten reichen bis {tiefe:g} m, die Wand bis {hoehe:g} m – eine Schicht ergänzen "
        "oder die unterste dicker machen."):
        (
            "The layers reach down to {tiefe:g} m, the [Wand:sg] to {hoehe:g} m – add a layer or "
            "make the lowest one thicker."),
    "Die Wand braucht eine Höhe über null.": "The [Wand:sg] needs a height above zero.",
    "Die Wand drückt in den Boden, bis er vor ihr gleitet: der Erdwiderstand":
        (
            "The [Wand:sg] pushes into the [Boden:sg] until it slides in front of it: the "
            "[Erdwiderstand:sg]"),
    "Die Wand gibt nach, bis der Boden hinter ihr gleitet":
        "The [Wand:sg] yields until the [Boden:sg] behind it slides",
    "Die Wand gibt nicht nach, der Boden bleibt in Ruhe":
        "The [Wand:sg] does not yield, the [Boden:sg] stays at rest",
    "Die Wand gibt nur beschränkt nach: zwischen aktivem Erddruck und Ruhedruck":
        (
            "The [Wand:sg] yields only to a limited extent: between active [Erddruck:sg] and "
            "[Erddruck:sg] at rest"),
    (
        "Die Wand im Schnitt, je Meter Länge. Die Tiefe z zählt ab dem Kopf der Wand lotrecht nach"
        " unten; die Schichten liegen vom Kopf an waagrecht untereinander, das Gelände beginnt am "
        "Kopf und ist um β geneigt. Die Auflast liegt unbegrenzt und gleichmässig auf dem Gelände,"
        " je Fläche im Grundriss; unter dem Grundwasserspiegel steht das Wasser hydrostatisch."):
        (
            "The [Wand:sg] in [Schnitt:sg], per metre of length. The depth z is measured "
            "vertically downwards from the top of the [Wand:sg]; the layers lie horizontally one "
            "below the other from the top, the terrain surface starts at the top and is inclined "
            "at β. The [Auflast:sg] lies unlimited and uniform on the terrain surface, per square "
            "metre in [Grundriss:sg]; below the [Grundwasserspiegel:sg], the water is hydrostatic."),
    "Die Wand ist glatt: δ = 0 ({stelle}).": "The [Wand:sg] is smooth: δ = 0 ({stelle}).",
    (
        "Die Wand ist rau: δ = 2/3 · φ'_k beim aktiven Erddruck, δ = β beim Ruhedruck, δ = −φ'_k /"
        " 2 beim Erdwiderstand ({stelle})."):
        (
            "The [Wand:sg] is rough: δ = 2/3 · φ'_k for active [Erddruck:sg], δ = β for "
            "[Erddruck:sg] at rest, δ = −φ'_k / 2 for [Erdwiderstand:sg] ({stelle})."),
    "Die ständige Auflast kann nicht negativ sein.":
        "The permanent [Auflast:sg] cannot be negative.",
    "Die veränderliche Auflast kann nicht negativ sein.":
        "The variable [Auflast:sg] cannot be negative.",
    (
        "Die veränderliche Auflast zählt im Erdwiderstand nicht: sie wirkt günstig und liegt nicht"
        " immer – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The variable [Auflast:sg] does not count in the [Erdwiderstand:sg]: it acts "
            "favourably and is not always present – by default, not looked up."),
    (
        "Ecken des Gleitkeils, x waagrecht ab dem Kopf der Wand in den Boden, z ab dem Kopf nach "
        "unten, in m: {ecken}."):
        (
            "[Ecke:Pl] of the [Gleiten:sg] wedge, x horizontally from the top of the [Wand:sg] "
            "into the [Boden:sg], z downwards from the top, in m: {ecken}."),
    (
        "Eine undrainierte Schicht rechnet ohne Reibung, φ = 0, mit c = s_u,k und totalen "
        "Spannungen ({kap}): K_h = 1 und K_v = −tan α."):
        (
            "An undrained layer is calculated without friction, φ = 0, with c = s_u,k and total "
            "[Spannung:pl] ({kap}): K_h = 1 and K_v = −tan α."),
    "Erddruck lotrecht": "[Erddruck:Sg], vertical",
    "Erddruck waagrecht": "[Erddruck:Sg], horizontal",
    "Erdwiderstand des Keils": "[Erdwiderstand:Sg] of the wedge",
    "Erdwiderstand lotrecht": "[Erdwiderstand:Sg], vertical",
    "Erdwiderstand nach Coulomb": "[Erdwiderstand:Sg] according to Coulomb",
    "Erdwiderstand waagrecht": "[Erdwiderstand:Sg], horizontal",
    "Erhöht aktiv, je Komponente": "Increased active, per component",
    "Gerechnet wird der Erdwiderstand.": "The [Erdwiderstand:sg] is calculated.",
    "Gerechnet wird der Ruhedruck.": "The [Erddruck:sg] at rest is calculated.",
    "Gerechnet wird der aktive Erddruck.": "The active [Erddruck:sg] is calculated.",
    (
        "Gerechnet wird der erhöhte aktive Erddruck, mit μ = {mu:g} zwischen aktivem Erddruck und "
        "Ruhedruck."):
        (
            "The increased active [Erddruck:sg] is calculated, with μ = {mu:g} between active "
            "[Erddruck:sg] and [Erddruck:sg] at rest."),
    (
        "Hängt die Standfestigkeit am Erdwiderstand, liegt die Sohle vor der Wand um Δa tiefer: "
        "frei stehend 10 % der Wandhöhe, gestützt 10 % der Höhe zwischen der untersten Stütze und "
        "der Sohle, je höchstens 0.50 m ({stelle})."):
        (
            "If the stability depends on the [Erdwiderstand:sg], the excavation level in front of "
            "the [Wand:sg] lies Δa lower: for a free-standing [Wand:sg] 10 % of its height, for a "
            "propped one 10 % of the height between the lowest prop and the excavation level, at "
            "most 0.50 m in each case ({stelle})."),
    (
        "Im Buch steht im Nenner von l cos α statt cos ϑ ({kap}) – ein Druckfehler: für α = β = 0 "
        "gäbe das H / tan ϑ, die Gleitfläche ist aber H / sin ϑ lang. Hier steht cos ϑ."):
        (
            "In the book, the denominator of l has cos α instead of cos ϑ ({kap}) – a misprint: "
            "for α = β = 0 that would give H / tan ϑ, but the [Gleitfläche:sg] is H / sin ϑ long. "
            "Here cos ϑ is used."),
    (
        "In einer undrainierten Schicht gilt dasselbe mit s_u,k – nach Vorgabe, nicht "
        "nachgeschlagen."):
        "In an undrained layer, the same applies with s_u,k – by default, not looked up.",
    (
        "In einer undrainierten Schicht hängt ohne Reibung nur der Anteil der Kohäsion an ϑ: ϑ ist"
        " dort die Neigung, unter der sie am wenigsten trägt."):
        (
            "In an undrained layer without friction, only the share of the [Kohäsion:sg] depends "
            "on ϑ: there, ϑ is the inclination at which it carries least."),
    (
        "Je Schicht die Neigung ϑ, unter der ihr Keil ohne Kohäsion den grössten aktiven Erddruck "
        "gibt – derselbe Keil, aus dem ihr K kommt; die Kohäsion zählt danach für sich."):
        (
            "For each layer, the inclination ϑ at which its wedge without [Kohäsion:sg] gives the "
            "largest active [Erddruck:sg] – the same wedge from which its K comes; the "
            "[Kohäsion:sg] then counts separately."),
    (
        "Je Schicht die Neigung ϑ, unter der ihr Keil ohne Kohäsion den kleinsten Erdwiderstand "
        "gibt – derselbe Keil, aus dem ihr K kommt; die Kohäsion zählt danach für sich."):
        (
            "For each layer, the inclination ϑ at which its wedge without [Kohäsion:sg] gives the "
            "smallest [Erdwiderstand:sg] – the same wedge from which its K comes; the "
            "[Kohäsion:sg] then counts separately."),
    "Jede Kraft mit allen ihren Komponenten mit demselben Beiwert ({stelle}).":
        "Each force with all its components with the same coefficient ({stelle}).",
    (
        "K_ph,CK ist der Erdwiderstand nach Caquot-Kérisel mit gekrümmter Gleitfläche ({kap}, "
        "abgelesen, für φ' von 15° bis 45°). Mit ebener Gleitfläche gibt Coulomb mehr; bis |δ| ≤ "
        "φ'/2 bleibt der Unterschied klein, und es gilt Coulomb ({kap_eben})."):
        (
            "K_ph,CK is the [Erdwiderstand:sg] according to Caquot-Kérisel with a curved "
            "[Gleitfläche:sg] ({kap}, read off, for φ' from 15° to 45°). With a plane "
            "[Gleitfläche:sg], Coulomb gives more; up to |δ| ≤ φ'/2 the difference stays small, "
            "and Coulomb applies ({kap_eben})."),
    "Keil mit ebener Gleitfläche": "Wedge with a plane [Gleitfläche:sg]",
    "Kraft und Angriffspunkt je Meter Wand":
        "Force and point of application per metre of [Wand:sg]",
    (
        "Mit δ < 0 schiebt der Erdwiderstand die Wand nach oben: die lotrechten Kräfte an der "
        "Wand, ihr Gewicht mitgezählt, müssen nach unten zeigen, sonst ist die Wandreibung "
        "überschätzt ({stelle})."):
        (
            "With δ < 0, the [Erdwiderstand:sg] pushes the [Wand:sg] upwards: the vertical forces "
            "on the [Wand:sg], including its weight, must point downwards, otherwise the [Wand:sg]"
            " friction is overestimated ({stelle})."),
    "Neigung der Gleitfläche": "Inclination of the [Gleitfläche:sg]",
    "Nicht gerechnet": "Not calculated",
    "Noch keine Schicht – die Schichten hinter der Wand von oben nach unten eingeben.":
        "No layer yet – enter the layers behind the [Wand:sg] from top to bottom.",
    "Resultierende": "Resultants",
    "Ruhedruck": "[Erddruck:Sg] at rest",
    "Ruhedruckbeiwert für normal konsolidierten Boden":
        "Coefficient of [Erddruck:sg] at rest for normally consolidated [Boden:sg]",
    "Spannungen im Boden": "[Spannung:Pl] in the [Boden:sg]",
    (
        "Steckt die Wand unten im Boden, gilt der Lastbeiwert nur über der Aushubkote; darunter "
        "zählt der aktive Erddruck charakteristisch ({stelle})."):
        (
            "If the [Wand:sg] is embedded in the [Boden:sg] at its base, the [Last:sg] factor applies "
            "only above the excavation level; below it, the active [Erddruck:sg] counts unfactored"
            " ({stelle})."),
    (
        "Undrainiert steht statt σ'_v die totale Spannung σ_v, statt c'_k die Scherfestigkeit "
        "s_u,k, und das Wasser steckt in σ_v: es drückt dort nicht für sich ({kap})."):
        (
            "Undrained, the total [Spannung:sg] σ_v replaces σ'_v, the [Scherfestigkeit:sg] s_u,k "
            "replaces c'_k, and the water is contained in σ_v: there it does not press separately "
            "({kap})."),
    "Ursache": "Cause",
    "Vergleich mit gekrümmter Gleitfläche": "Comparison with a curved [Gleitfläche:sg]",
    "Verlauf über die Tiefe": "Distribution over the depth",
    "Verlauf, charakteristisch": "Distribution, characteristic",
    "Veränderliche Auflast": "Variable [Auflast:sg]",
    (
        "Vom Fuss der Wand an läuft die Gleitfläche in jeder Schicht unter deren ϑ bis zur "
        "nächsten Grenze, in der obersten bis zum Gelände."):
        (
            "From the foot of the [Wand:sg], the [Gleitfläche:sg] runs in each layer at that "
            "layer’s ϑ up to the next boundary, in the top layer up to the terrain surface."),
    "Waagrecht und lotrecht": "Horizontal and vertical",
    "Wand und Boden": "[Wand:Sg] and [Boden:sg]",
    "Was die veränderliche Auflast beiträgt, ist der Erddruck mit ihr weniger der ohne sie.":
        (
            "What the variable [Auflast:sg] contributes is the [Erddruck:sg] with it minus that "
            "without it."),
    (
        "Was die veränderliche Auflast beiträgt, ist der Erddruck mit ihr weniger der ohne sie; wo"
        " sie die Zugzone verschiebt, kann das stellenweise negativ sein."):
        (
            "What the variable [Auflast:sg] contributes is the [Erddruck:sg] with it minus that "
            "without it; where it shifts the tension zone, this can be negative in places."),
    "Wasserdruck waagrecht": "Water pressure, horizontal",
    (
        "Wird hinter der Wand verdichtet, ist auch der Verdichtungsdruck zu bedenken; stark "
        "verdichtet kann er über dem Ruhedruck liegen ({stelle})."):
        (
            "If the backfill behind the [Wand:sg] is compacted, the compaction pressure must also "
            "be considered; with heavy compaction it can exceed the [Erddruck:sg] at rest "
            "({stelle})."),
    "Wo der Erddruck mit Kohäsion unter 5 kN/m² läge, gilt 5 kN/m²":
        "Where the [Erddruck:sg] with [Kohäsion:sg] would be below 5 kN/m², 5 kN/m² applies",
    (
        "Wo der Erddruck mit Kohäsion unter null läge, gilt er ohne Kohäsion; darunter springt er "
        "auf den Rechenwert"):
        (
            "Where the [Erddruck:sg] with [Kohäsion:sg] would be below zero, it applies without "
            "[Kohäsion:sg]; below that, it jumps to the computed value"),
    (
        "Wo der aktive Erddruck mit Kohäsion unter 5 kN/m² läge, gilt 5 kN/m² ({stelle}). Bis "
        "wohin, ist nach Vorgabe, nicht nachgeschlagen: bis der Rechenwert 5 kN/m² erreicht – so "
        "springt der Verlauf nicht."):
        (
            "Where the active [Erddruck:sg] with [Kohäsion:sg] would be below 5 kN/m², 5 kN/m² "
            "applies ({stelle}). How far down is by default, not looked up: until the computed "
            "value reaches 5 kN/m² – so the distribution does not jump."),
    "Zusammen": "Total",
    "aktiv": "active",
    "c' = 0 bis zur Tiefe, wo der Rechenwert null wird":
        "c' = 0 down to the depth where the computed value becomes zero",
    "erhöht aktiv": "increased active",
    "glatt": "smooth",
    "in Ruhe": "at rest",
    "kein Grundwasser": "no [Grundwasser:sg]",
    "mindestens 5 kN/m²": "at least 5 kN/m²",
    "passiv": "passive",
    "rau": "rough",
    "zählt nicht": "does not count",
    (
        "α ist positiv, wo der Kopf der Wand über den Boden hängt, β, wo das Gelände von der Wand "
        "weg steigt, δ, wo der Boden an der Wand absinkt ({stelle}). e_h drückt gegen die Wand, "
        "e_v ist positiv, wo der Boden die Wand nach unten zieht."):
        (
            "α is positive where the top of the [Wand:sg] overhangs the [Boden:sg], β where the terrain "
            "surface rises away from the [Wand:sg], δ where the [Boden:sg] settles along the [Wand:sg] "
            "({stelle}). e_h presses against the [Wand:sg], e_v is positive where the [Boden:sg] drags "
            "the [Wand:sg] downwards."),
    (
        "δ = 0: eine glatte Wand, etwa beschichtet, oder kaum Verschiebung zwischen Wand und Boden"
        " ({stelle})"):
        (
            "δ = 0: a smooth [Wand:sg], for instance coated, or hardly any [Verschiebung:sg] "
            "between the [Wand:sg] and the [Boden:sg] ({stelle})"),
    "δ = 2/3 · φ'_k aktiv, δ = β beim Ruhedruck, δ = −φ'_k / 2 passiv ({stelle})":
        "δ = 2/3 · φ'_k active, δ = β at rest, δ = −φ'_k / 2 passive ({stelle})",
    (
        "μ = {mu:g} liegt nicht zwischen 0 und 1 – der erhöhte aktive Erddruck liegt zwischen "
        "aktivem Erddruck und Ruhedruck."):
        (
            "μ = {mu:g} is not between 0 and 1 – the increased active [Erddruck:sg] lies between "
            "active [Erddruck:sg] and [Erddruck:sg] at rest."),
    "Ab dem Kopf der Wand lotrecht nach unten; t_w = 0: das Wasser steht bis zum Kopf":
        "Vertically downwards from the top of the [Wand:sg]; t_w = 0: the water reaches the top",
    "Anteil des Ruhedrucks": "Share of the [Erddruck:sg] at rest",
    "Anteil des Ruhedrucks am erhöhten aktiven Erddruck":
        "Share of the [Erddruck:sg] at rest in the increased active [Erddruck:sg]",
    "Bemessungswert je Meter Wand, aus Boden und Auflast, mit γ_G,Q":
        (
            "[Bemessungswert:Sg] per metre of [Wand:sg], from [Boden:sg] and [Auflast:sg], with "
            "γ_G,Q"),
    "Bemessungswert je Meter Wand, mit γ_G,Q; positiv, wo der Boden die Wand nach unten zieht":
        (
            "[Bemessungswert:Sg] per metre of [Wand:sg], with γ_G,Q; positive where the [Boden:sg]"
            " pulls the [Wand:sg] downwards"),
    "Bemessungswert je Meter Wand, mit γ_W": "[Bemessungswert:Sg] per metre of [Wand:sg], with γ_W",
    "Bemessungswert je Meter Wand: R_h,k / γ_M, ohne die veränderliche Auflast":
        (
            "[Bemessungswert:Sg] per metre of [Wand:sg]: R_h,k / γ_M, without the variable "
            "[Auflast:sg]"),
    "Bemessungswert je Meter Wand: R_v,k / γ_M; positiv, wo der Boden die Wand nach unten zieht":
        (
            "[Bemessungswert:Sg] per metre of [Wand:sg]: R_v,k / γ_M; positive where the "
            "[Boden:sg] pulls the [Wand:sg] downwards"),
    (
        "Ein Grundwasserspiegel hinter der Wand in der Tiefe t_w; darunter steht das Wasser "
        "hydrostatisch"):
        (
            "[Grundwasserspiegel:A] behind the [Wand:sg] at depth t_w; below it, the water is "
            "hydrostatic"),
    "Erddruck": "[Erddruck:Sg]",
    "Erddruck lotrecht, Bemessungswert": "[Erddruck:Sg], vertical, [Bemessungswert:sg]",
    "Erddruck waagrecht, Bemessungswert": "[Erddruck:Sg], horizontal, [Bemessungswert:sg]",
    "Erddruck: {name}": "[Erddruck:Sg]: {name}",
    "Erdwiderstand lotrecht, Bemessungswert": "[Erdwiderstand:Sg], vertical, [Bemessungswert:sg]",
    "Erdwiderstand waagrecht, Bemessungswert":
        "[Erdwiderstand:Sg], horizontal, [Bemessungswert:sg]",
    "Gelände und Auflast": "Terrain and [Auflast:sg]",
    "Gleichmässig und unbegrenzt, je m² Grundriss":
        "Uniform and unbounded, per m² in [Grundriss:sg]",
    "Gleichmässig und unbegrenzt, je m² Grundriss – etwa Verkehr":
        "Uniform and unbounded, per m² in [Grundriss:sg] – such as traffic",
    "Grenzzustand Typ 2, ungünstig wirkend": "Limit state type 2, acting unfavourably",
    "Grenzzustand Typ 2, ungünstig wirkend – auch für den Teil aus der veränderlichen Auflast":
        (
            "Limit state type 2, acting unfavourably – also for the part from the variable "
            "[Auflast:sg]"),
    "Hinter der Wand steht kein Grundwasser – oder tiefer als ihr Fuss":
        "There is no [Grundwasser:sg] behind the [Wand:sg] – or it lies deeper than its foot",
    "Komponenten": "Components",
    "Lastbeiwert des Erddrucks": "[Last:Sg] factor of the [Erddruck:sg]",
    "Lastbeiwert des Erddrucks aus Boden und Auflast":
        "[Last:Sg] factor of the [Erddruck:sg] from [Boden:sg] and [Auflast:sg]",
    "Lastbeiwert des Wasserdrucks": "[Last:Sg] factor of the water pressure",
    "Lastbeiwert des Wassers": "[Last:Sg] factor of the water",
    "Lotrecht vom Kopf bis zum Fuss": "Vertical, from the top to the foot",
    "Neigung der Wand": "Inclination of the [Wand:sg]",
    "Neigung der Wand gegen die Lotrechte": "Inclination of the [Wand:sg] from the vertical",
    "Neigung des Geländes hinter der Wand": "Inclination of the terrain behind the [Wand:sg]",
    "Positiv, wo das Gelände von der Wand weg steigt":
        "Positive where the terrain rises away from the [Wand:sg]",
    "Positiv, wo der Kopf der Wand über den Boden hängt":
        "Positive where the top of the [Wand:sg] overhangs the [Boden:sg]",
    "R_d = R_k / γ_M": "R_d = R_k / γ_M",
    "Ständige Auflast": "Permanent [Auflast:sg]",
    "Ständige Auflast auf dem Gelände": "Permanent [Auflast:sg] on the terrain",
    "Tiefe des Grundwasserspiegels hinter der Wand":
        "Depth of the [Grundwasserspiegel:sg] behind the [Wand:sg]",
    "Veränderliche Auflast auf dem Gelände": "Variable [Auflast:sg] on the terrain",
    "Wasserdruck waagrecht, Bemessungswert": "Water pressure, horizontal, [Bemessungswert:sg]",
    "Widerstandsbeiwert des Erdwiderstands": "[Widerstandsbeiwert:Sg] of the [Erdwiderstand:sg]",
    "Zugzone": "Tension zone",
    (
        "ab dem Kopf der Wand lotrecht nach unten; darunter steht das Wasser hydrostatisch und "
        "drückt auf die Wand"):
        (
            "vertically downwards from the top of the [Wand:sg]; below it, the water is "
            "hydrostatic and presses on the [Wand:sg]"),
    (
        "an einer Grenze springt der Erddruck mit dem Beiwert der Schicht darunter; die Schichten "
        "darüber drücken wie eine Auflast ({stelle})"):
        (
            "at a boundary, the [Erddruck:sg] jumps with the coefficient of the layer below; the "
            "layers above act like [Auflast:a] ({stelle})"),
    "der Erdwiderstand ist ein Widerstand, R_d = R_k / γ_M: {wert:.2f} ({sia})":
        "the [Erdwiderstand:sg] is [Widerstand:a], R_d = R_k / γ_M: {wert:.2f} ({sia})",
    "der Erdwiderstand nach Coulomb, mit ebener Gleitfläche ({kap}; {sia})":
        (
            "the [Erdwiderstand:sg] according to Coulomb, with a plane [Gleitfläche:sg] ({kap}; "
            "{sia})"),
    (
        "drainiert mit φ'_k und c'_k, undrainiert mit s_u,k ohne Reibung – dann nur bei "
        "waagrechtem Gelände ({stelle})"):
        (
            "drained with φ'_k and c'_k, undrained with s_u,k without friction – then only with "
            "horizontal terrain ({stelle})"),
    (
        "e = e_a + μ · (e_0 − e_a), je Komponente; μ = {mu:g} nach Vorgabe – die Norm nennt keine "
        "Zahl"):
        (
            "e = e_a + μ · (e_0 − e_a), per component; μ = {mu:g} by default – the [Norm:sg] gives"
            " no number"),
    (
        "e = e_a + μ · (e_0 − e_a): 0 ist der aktive Erddruck, 1 der Ruhedruck – die Norm nennt "
        "keine Zahl"):
        (
            "e = e_a + μ · (e_0 − e_a): 0 is the active [Erddruck:sg], 1 the [Erddruck:sg] at rest"
            " – the [Norm:sg] gives no number"),
    "eine Flüssigkeit aus den Materialien; γ_w ist ihre Raumlast":
        "[Flüssigkeit:a] from the [Material:pl]; γ_w is its [Raumlast:sg]",
    "für den Erddruck aus Boden und Auflast, ungünstig, Typ 2: {wert:.2f} ({sia})":
        (
            "for the [Erddruck:sg] from [Boden:sg] and [Auflast:sg], unfavourable, type 2: "
            "{wert:.2f} ({sia})"),
    "für den Wasserdruck, ungünstig, Typ 2: {wert:.2f} ({sia})":
        "for the water pressure, unfavourable, type 2: {wert:.2f} ({sia})",
    "gegen die Lotrechte, positiv, wo der Kopf der Wand über den Boden hängt ({stelle})":
        (
            "from the vertical, positive where the top of the [Wand:sg] overhangs the [Boden:sg] "
            "({stelle})"),
    (
        "gleichmässig und unbegrenzt auf dem Gelände, je m² Grundriss ({stelle}); q_Q zählt im "
        "Erdwiderstand nicht – dort wirkt sie günstig und liegt nicht immer"):
        (
            "uniform and unbounded on the terrain, per m² in [Grundriss:sg] ({stelle}); q_Q does "
            "not count in the [Erdwiderstand:sg] – there it acts favourably and is not always "
            "present"),
    (
        "je Schicht ein Boden aus den Materialien: seine Raumlasten und seine Festigkeit gelten "
        "für sie"):
        (
            "per layer, [Boden:a] from the [Material:pl]: its [Raumlast:pl] and its strength apply"
            " to it"),
    "jede Kraft mit allen ihren Komponenten und demselben Beiwert ({sia})":
        "each force with all its components and the same coefficient ({sia})",
    "lotrecht vom Kopf bis zum Fuss; gerechnet wird je Meter Wand":
        "vertical, from the top to the foot; everything is computed per metre of [Wand:sg]",
    "mit K_0, ohne Kohäsion ({sia})": "with K_0, without [Kohäsion:sg] ({sia})",
    "mit|wasser": "present",
    "nach Coulomb, mit ebener Gleitfläche ({kap}; {sia})":
        "according to Coulomb, with a plane [Gleitfläche:sg] ({kap}; {sia})",
    "positiv, wo das Gelände von der Wand weg ansteigt ({stelle})":
        "positive where the terrain rises away from the [Wand:sg] ({stelle})",
    "rau: δ nach {sia}; glatt: δ = 0": "rough: δ according to {sia}; smooth: δ = 0",
    "unter dem Spiegel rechnet der Erddruck mit der gesättigten Raumlast unter Auftrieb":
        (
            "below the [Grundwasserspiegel:sg], the [Erddruck:sg] uses the saturated [Raumlast:sg]"
            " under buoyancy"),
    (
        "vom Kopf der Wand an nach unten, mit waagrechten Grenzen; die unterste reicht mindestens "
        "bis zum Fuss"):
        (
            "from the top of the [Wand:sg] downwards, with horizontal boundaries; the lowest "
            "reaches at least to the foot"),
    (
        "wo die Kohäsion den aktiven Erddruck rechnerisch unter null drückt: mindestens {e:g} "
        "kN/m² oder ohne Kohäsion ({sia})"):
        (
            "where the [Kohäsion:sg] would push the active [Erddruck:sg] below zero: at least "
            "{e:g} kN/m² or without [Kohäsion:sg] ({sia})"),
    "Die Wand rechnet nicht, obwohl sie beim Bauen rechnete.":
        "The [Wand:sg] does not compute, although it did when it was built.",
    (
        "Die «Wand» ist eine gedachte Ebene im Boden: dort reibt Boden auf Boden, und der Erddruck"
        " wirkt parallel zum Gelände, δ = β ({kap})."):
        (
            "The “[Wand:sg]” is an imaginary plane in the [Boden:sg]: [Boden:sg] rubs against "
            "[Boden:sg] there, and the [Erddruck:sg] acts parallel to the terrain, δ = β ({kap})."),
}
