# Die Sätze aus opencivil/stuetzmauer/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "1.0 ist der volle Wert, auf der sicheren Seite": "1.0 is the full value, on the safe side",
    "Ab dem Gelände vorn nach unten": "From the terrain in front downwards",
    "Ab der Oberkante der Mauer nach unten": "From the top of the retaining [Wand:sg] downwards",
    "An der Sohle, aus der Rechnung der Mauer – {fall}.":
        (
            "At the [Fundamentsohle:sg], from the [Berechnung:sg] of the retaining [Wand:sg] – "
            "{fall}."),
    "Angaben zur Stützmauer": "Data of the retaining [Wand:sg]",
    "Anteil der veränderlichen Lasten im Gebrauch": "Share of the variable [Last:pl] in service",
    "Auch für den Teil aus der veränderlichen Auflast":
        "Also for the part from the variable [Auflast:sg]",
    "Auch für die ständige Kraft und das ständige Moment am Kopf":
        "Also for the permanent force and the permanent [Moment:sg] at the head",
    "Auftrieb": "Uplift",
    "Auftrieb unter der Sohle": "Uplift below the [Fundamentsohle:sg]",
    "Auftrieb, günstig": "Uplift, favourable",
    "Boden auf der Fussplatte hinten": "[Boden:Sg] on the base [Platte:sg] behind",
    "Boden auf der Fussplatte vorn": "[Boden:Sg] on the base [Platte:sg] in front",
    "Boden über der Oberkante der Mauer": "[Boden:Sg] above the top of the retaining [Wand:sg]",
    (
        "Das Gelände vorn liegt dafür um Δa = {da:.2f} m tiefer, 10 % der Höhe der Mauer, "
        "höchstens 0.50 m ({stelle}). Der Erdwiderstand zählt nur gegen das Gleiten und im "
        "Grundbruch, an einer glatten Wand und ohne sein Moment: das ist die sichere Seite."):
        (
            "For this, the terrain in front is Δa = {da:.2f} m lower, 10 % of the height of the "
            "retaining [Wand:sg], at most 0.50 m ({stelle}). The [Erdwiderstand:sg] counts only "
            "against [Gleiten:sg] and in [Grundbruch:sg], on a smooth face and without its "
            "[Moment:sg]: that is the safe side."),
    (
        "Der Boden auf der Fussplatte zählt als Gewicht, über dem Grundwasser mit γ, darunter mit "
        "γ_g. Ein Gewicht im Abstand x von der Vorderkante dreht mit G · (B/2 − x) um die Mitte "
        "der Sohle."):
        (
            "The [Boden:sg] on the base [Platte:sg] counts as weight, above the [Grundwasser:sg] "
            "with γ, below it with γ_g. A weight at the distance x from the front [Kante:sg] turns"
            " with G · (B/2 − x) about the middle of the [Fundamentsohle:sg]."),
    "Der Boden darauf hält die Mauer": "The [Boden:sg] on it holds the retaining [Wand:sg]",
    (
        "Der Boden unter der Sohle trägt undrainiert: Grundbruch und Gleiten rechnen mit totalen "
        "Spannungen, und der Auftrieb zählt dort nicht."):
        (
            "The [Boden:sg] below the [Fundamentsohle:sg] acts undrained: [Grundbruch:sg] and "
            "[Gleiten:sg] are computed with total [Spannung:pl], and the uplift does not count "
            "there."),
    (
        "Der Erddruck wirkt auf eine gedachte lotrechte Ebene am hinteren Ende der Fussplatte, von"
        " der Sohle bis zum Gelände darüber, parallel zum Gelände; der Boden davor zählt als "
        "Gewicht (nach Vorgabe, nicht nachgeschlagen). Das Buch nimmt dafür eine schräge Ebene "
        "({kap}): bei langer Fussplatte geben beide dasselbe, bei kurzer liegt die lotrechte auf "
        "der sicheren Seite."):
        (
            "The [Erddruck:sg] acts on an imaginary vertical plane at the rear end of the base "
            "[Platte:sg], from the [Fundamentsohle:sg] up to the terrain above it, parallel to the"
            " terrain; the [Boden:sg] in front of it counts as weight (by default, not looked up)."
            " The book uses an inclined plane instead ({kap}): with a long base [Platte:sg] both "
            "give the same, with a short one the vertical plane is on the safe side."),
    (
        "Der Erdwiderstand gibt nichts: das Gelände vorn liegt für ihn um Δa = {da:.2f} m tiefer "
        "({stelle}), und so tief reicht der Fuss nicht."):
        (
            "The [Erdwiderstand:sg] gives nothing: for it, the terrain in front is Δa = {da:.2f} m"
            " lower ({stelle}), and the foot does not reach that deep."),
    (
        "Der Erdwiderstand vor dem Fuss trägt nur, wenn dieser Boden immer liegen bleibt und die "
        "Mauer sich etwas gegen ihn verschieben darf."):
        (
            "The [Erdwiderstand:sg] in front of the foot acts only if this [Boden:sg] always "
            "remains in place and the retaining [Wand:sg] may move slightly against it."),
    "Dicke der Fussplatte": "Thickness of the base [Platte:sg]",
    "Dicke der Wand oben": "Thickness of the stem at the top",
    "Dicke der Wand unten, an der Fussplatte":
        "Thickness of the stem at the bottom, at the base [Platte:sg]",
    (
        "Die Fussplatte ist gegenüber dem Boden nicht starr, K < {grenze} ({stelle}): die Pressung"
        " ist nicht eben, und die Setzung rechnet schlaff, unter der Mitte."):
        (
            "The base [Platte:sg] is not rigid relative to the [Boden:sg], K < {grenze} "
            "({stelle}): the contact pressure is not linear, and the [Setzung:sg] is computed as "
            "flexible, below the middle."),
    (
        "Die Fussplatte ist mit h_F = {h_F:g} m so dick wie die ganze Mauer mit H = {H:g} m: für "
        "die Wand bleibt nichts."):
        (
            "With h_F = {h_F:g} m, the base [Platte:sg] is as thick as the whole retaining "
            "[Wand:sg] with H = {H:g} m: nothing remains for the stem."),
    "Die Fussplatte ist starr, K ≥ {grenze} ({stelle}): sie drückt eben auf den Boden.":
        (
            "The base [Platte:sg] is rigid, K ≥ {grenze} ({stelle}): it presses linearly on the "
            "[Boden:sg]."),
    (
        "Die Mauer im Schnitt, je Meter Länge. x zählt ab der Vorderkante der Sohle nach hinten, "
        "die Tiefe ab der Oberkante der Mauer nach unten; die Schichten liegen waagrecht, vorn wie"
        " hinten."):
        (
            "The retaining [Wand:sg] in [Schnitt:sg], per metre of length. x counts from the front"
            " [Kante:sg] of the [Fundamentsohle:sg] backwards, the depth from the top of the "
            "retaining [Wand:sg] downwards; the layers are horizontal, in front as well as behind."),
    "Die Rückseite ist lotrecht, die Vorderseite geneigt":
        "The rear face is vertical, the front face inclined",
    "Die Wand ist oben mit d_o = {d_o:g} m dicker als unten mit d_u = {d_u:g} m.":
        "The stem is thicker at the top, d_o = {d_o:g} m, than at the bottom, d_u = {d_u:g} m.",
    "Drückt nach unten, in der Mitte der Wand": "Presses downwards, in the middle of the stem",
    "Einwirkungen, charakteristisch, und ihre Beiwerte":
        "[Einwirkung:Pl], characteristic, and their factors",
    "Erddruck auf die Mauer": "[Erddruck:Sg] on the retaining [Wand:sg]",
    "Erddruck aus Boden und ständiger Auflast":
        "[Erddruck:Sg] from [Boden:sg] and permanent [Auflast:sg]",
    "Erddruck aus veränderlicher Auflast": "[Erddruck:Sg] from variable [Auflast:sg]",
    "Erddruck für die Standsicherheit": "[Erddruck:Sg] for stability",
    "Erddruck im Gebrauch": "[Erddruck:Sg] in service",
    "Erdwiderstand vor dem Fuss": "[Erdwiderstand:Sg] in front of the foot",
    "Erdwiderstand vor dem Fuss, R_d": "[Erdwiderstand:Sg] in front of the foot, R_d",
    "Fussplatte": "Base [Platte:sg]",
    (
        "Für Grundbruch und Gleiten: das Gewicht günstig, ohne die veränderliche Auflast auf der "
        "Fussplatte."):
        (
            "For [Grundbruch:sg] and [Gleiten:sg]: the weight favourable, without the variable "
            "[Auflast:sg] on the base [Platte:sg]."),
    (
        "Für Grundbruch und Gleiten: das Gewicht ungünstig, mit der veränderlichen Auflast auf der"
        " Fussplatte."):
        (
            "For [Grundbruch:sg] and [Gleiten:sg]: the weight unfavourable, with the variable "
            "[Auflast:sg] on the base [Platte:sg]."),
    (
        "Für das Kippen, Grenzzustand Typ 1: das Gewicht günstig; eine veränderliche lotrechte "
        "Last zählt nur, wo sie die Ausmitte vergrössert."):
        (
            "For overturning, limit state type 1: the weight favourable; a variable vertical "
            "[Last:sg] counts only where it increases the [Ausmitte:sg]."),
    "Gebrauch, für den Kern": "Service, for the [Querschnittskern:sg]",
    "Gebrauch, für die Setzung": "Service, for the [Setzung:sg]",
    "Gewicht der Fussplatte": "Weight of the base [Platte:sg]",
    "Gewicht der Wand": "Weight of the stem",
    "Gewicht günstig, γ_G,inf": "Weight favourable, γ_G,inf",
    "Gewicht ungünstig, γ_G,sup": "Weight unfavourable, γ_G,sup",
    "Gewichte": "Weights",
    "Gewichte und ihre Lage": "Weights and their position",
    "Grenzzustand Typ 2, hinten und vorn derselbe":
        "Limit state type 2, the same behind and in front",
    (
        "Hinten und vorn drückt das Wasser waagrecht, mit demselben Lastbeiwert ({stelle}). Unter "
        "der Sohle hebt es, zwischen beiden Spiegeln geradlinig verteilt – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "Behind and in front, the water presses horizontally, with the same [Last:sg] factor "
            "({stelle}). Below the [Fundamentsohle:sg] it lifts, distributed linearly between the "
            "two water levels – by default, not looked up."),
    "Höhe der Mauer von der Sohle bis zur Oberkante":
        "Height of the retaining [Wand:sg] from the [Fundamentsohle:sg] to the top",
    (
        "Im Gebrauch rechnet die Mauer mit dem aktiven Erddruck; die Norm verlangt dort in der "
        "Regel mindestens den erhöhten ({stelle})."):
        (
            "In service, the retaining [Wand:sg] is computed with the active [Erddruck:sg]; there,"
            " the [Norm:sg] as a rule requires at least the increased one ({stelle})."),
    (
        "Im Gebrauch verschiebt sich die Mauer weniger, und hinter ihr wird verdichtet: dort gilt "
        "in der Regel mindestens der erhöhte aktive Erddruck ({stelle})."):
        (
            "In service, the retaining [Wand:sg] moves less, and the backfill is compacted: as a "
            "rule, at least the increased active [Erddruck:sg] applies there ({stelle})."),
    (
        "Im Gebrauch, für den Kern: alles einfach, die veränderlichen Lasten mal ψ; eine "
        "veränderliche lotrechte Last zählt nur, wo sie die Ausmitte vergrössert."):
        (
            "In service, for the [Querschnittskern:sg]: everything with a factor of 1, the "
            "variable [Last:pl] times ψ; a variable vertical [Last:sg] counts only where it "
            "increases the [Ausmitte:sg]."),
    "Im Gebrauch, für die Setzung: alles einfach, die veränderlichen Lasten mal ψ.":
        (
            "In service, for the [Setzung:sg]: everything with a factor of 1, the variable "
            "[Last:pl] times ψ."),
    "Kippen der Mauer": "Overturning of the retaining [Wand:sg]",
    "Kippen, Typ 1": "Overturning, type 1",
    "Kippt die Mauer nach vorn": "Tilts the retaining [Wand:sg] forwards",
    "Kippt die Mauer nach vorn, etwa der Holm eines Geländers":
        "Tilts the retaining [Wand:sg] forwards, such as the handrail of a railing",
    "Kräfte an der Sohle": "Forces at the [Fundamentsohle:sg]",
    "Körper": "Body",
    "Last am Kopf": "[Last:Sg] at the head",
    "Lastbeiwert der veränderlichen Lasten auf der Fussplatte und am Kopf":
        "[Last:Sg] factor of the variable [Last:pl] on the base [Platte:sg] and at the head",
    "Lastbeiwert des Auftriebs, günstig": "[Last:Sg] factor of the uplift, favourable",
    "Lastbeiwert des Wassers für das Kippen": "[Last:Sg] factor of the water for overturning",
    "Länge der Fussplatte hinter der Wand": "Length of the base [Platte:sg] behind the stem",
    "Länge der Fussplatte vor der Wand": "Length of the base [Platte:sg] in front of the stem",
    "Moment um die Mitte der Sohle, positiv nach vorn":
        "[Moment:Sg] about the middle of the [Fundamentsohle:sg], positive forwards",
    "Moment, ständig": "[Moment:Sg], permanent",
    "Moment, veränderlich": "[Moment:Sg], variable",
    (
        "N drückt nach unten, T schiebt nach vorn, M dreht um die Mitte der Sohle und ist positiv,"
        " wo es die Pressung an der Vorderkante hebt. Alle Kräfte je Meter Mauer."):
        (
            "N presses downwards, T pushes forwards, M turns about the middle of the "
            "[Fundamentsohle:sg] and is positive where it raises the contact pressure at the front"
            " [Kante:sg]. All forces per metre of retaining [Wand:sg]."),
    "Neigung des Geländes hinter der Mauer":
        "Inclination of the terrain behind the retaining [Wand:sg]",
    "Normalkraft, ständig": "[Normalkraft:Sg], permanent",
    "Normalkraft, veränderlich": "[Normalkraft:Sg], variable",
    (
        "Ob der ganze Hang mit der Mauer abrutscht, prüft diese App nicht: das rechnet die App "
        "«Böschung»."):
        (
            "Whether the whole hillside slides together with the retaining [Wand:sg] is not "
            "checked by this app: the app “[Böschung:Sg]” computes that."),
    "Ohne Druck an der Sohle hebt die Mauer ab.":
        "Without compression at the [Fundamentsohle:sg], the retaining [Wand:sg] lifts off.",
    (
        "Ohne Grundwasser: eine Drainage hält das Wasser hinter der Mauer unter der Sohle. Der "
        "Grundbruch rechnet mit einem Spiegel auf ihrer Höhe."):
        (
            "Without [Grundwasser:sg]: a drain keeps the water behind the retaining [Wand:sg] "
            "below the [Fundamentsohle:sg]. The [Grundbruch:sg] is computed with a water level at "
            "its height."),
    "Platte hinten": "[Platte:Sg] behind",
    "Platte vorn": "[Platte:Sg] in front",
    "Raumlast des Stahlbetons": "Weight density of the [Stahlbeton:sg]",
    "Schiebt die Mauer nach vorn": "Pushes the retaining [Wand:sg] forwards",
    "Schiebt die Mauer nach vorn, etwa der Wind auf eine Wand darüber":
        "Pushes the retaining [Wand:sg] forwards, such as the [Wind:sg] on a barrier above it",
    "Schub in der Sohle": "[Schub:Sg] in the [Fundamentsohle:sg]",
    "Spiegel hinten": "Water level behind",
    "Spiegel vorn": "Water level in front",
    "Standsicherheit": "Stability",
    "Steigt von der Oberkante der Mauer an nach hinten":
        "Rises backwards from the top of the retaining [Wand:sg]",
    "Ständig am Kopf": "Permanent at the head",
    "Ständig, lotrecht": "Permanent, vertical",
    "Ständige Auflast auf der Fussplatte": "Permanent [Auflast:sg] on the base [Platte:sg]",
    "Ständige Kraft und Moment am Kopf": "Permanent force and [Moment:sg] at the head",
    "Ständige Normalkraft am Kopf": "Permanent [Normalkraft:sg] at the head",
    "Ständige Normalkraft am Kopf der Mauer":
        "Permanent [Normalkraft:sg] at the head of the retaining [Wand:sg]",
    "Ständige waagrechte Kraft am Kopf der Mauer":
        "Permanent horizontal force at the head of the retaining [Wand:sg]",
    "Ständiges Moment am Kopf der Mauer":
        "Permanent [Moment:sg] at the head of the retaining [Wand:sg]",
    "Summe an der Sohle": "Sum at the [Fundamentsohle:sg]",
    "Tiefe der Sohle unter dem Gelände vorn":
        "Depth of the [Fundamentsohle:sg] below the terrain in front",
    "Tiefe des Grundwasserspiegels hinter der Mauer":
        "Depth of the [Grundwasserspiegel:sg] behind the retaining [Wand:sg]",
    "Tiefe des Grundwasserspiegels vor der Mauer":
        "Depth of the [Grundwasserspiegel:sg] in front of the retaining [Wand:sg]",
    "Unter dem Gelände vor der Mauer, es liegt waagrecht":
        "Below the terrain in front of the retaining [Wand:sg], which is horizontal",
    "Veränderlich am Kopf": "Variable at the head",
    "Veränderlich, lotrecht": "Variable, vertical",
    "Veränderliche Auflast auf der Fussplatte": "Variable [Auflast:sg] on the base [Platte:sg]",
    "Veränderliche Kraft und Moment am Kopf": "Variable force and [Moment:sg] at the head",
    "Veränderliche Normalkraft am Kopf": "Variable [Normalkraft:sg] at the head",
    "Veränderliche Normalkraft am Kopf der Mauer":
        "Variable [Normalkraft:sg] at the head of the retaining [Wand:sg]",
    "Veränderliche waagrechte Kraft am Kopf der Mauer":
        "Variable horizontal force at the head of the retaining [Wand:sg]",
    "Veränderliches Moment am Kopf der Mauer":
        "Variable [Moment:sg] at the head of the retaining [Wand:sg]",
    "Von der Sohle bis zur Oberkante der Wand":
        "From the [Fundamentsohle:sg] to the top of the stem",
    "Waagrecht, ständig": "Horizontal, permanent",
    "Waagrecht, veränderlich": "Horizontal, variable",
    "Wasser beim Kippen": "Water in overturning",
    "Wasserdruck": "Water pressure",
    "Wasserdruck hinten": "Water pressure behind",
    "Wasserdruck vorn": "Water pressure in front",
    "Wo das Gewicht ungünstig wirkt": "Where the weight acts unfavourably",
    "auf dem Gelände hinter der Mauer; über der Fussplatte zählt q_Q nur, wo sie schadet":
        (
            "on the terrain behind the retaining [Wand:sg]; above the base [Platte:sg], q_Q counts"
            " only where it is unfavourable"),
    "der Boden unter der Sohle trägt den Grundbruch, die ab der Sohle gehen in die Setzung ein":
        (
            "the [Boden:sg] below the [Fundamentsohle:sg] carries the [Grundbruch:sg], those from "
            "the [Fundamentsohle:sg] downwards enter into the [Setzung:sg]"),
    "der Wasserdruck wirkt hinten und vorn, der Auftrieb unter der Sohle":
        "the water pressure acts behind and in front, the uplift below the [Fundamentsohle:sg]",
    "die Rückseite der Wand ist lotrecht, die Vorderseite geneigt, wo beide verschieden sind":
        "the rear face of the stem is vertical, the front face inclined where the two differ",
    (
        "die Schichten enden {tiefe:.2f} m unter der Oberkante der Mauer, die Sohle liegt {H:.2f} "
        "m tief – unter «Schichten» eine Schicht anlegen oder dicker machen"):
        (
            "the layers end {tiefe:.2f} m below the top of the retaining [Wand:sg], the "
            "[Fundamentsohle:sg] is {H:.2f} m deep – under “Layers”, add a layer or make one "
            "thicker"),
    (
        "eine Drainage hält das Wasser unter der Sohle; der Grundbruch rechnet mit einem Spiegel "
        "auf ihrer Höhe"):
        (
            "a drain keeps the water below the [Fundamentsohle:sg]; the [Grundbruch:sg] is "
            "computed with a water level at its height"),
    "für den Erddruck aus Boden und Auflast: {wert:.2f}":
        "for the [Erddruck:sg] from [Boden:sg] and [Auflast:sg]: {wert:.2f}",
    "hinten ab der Oberkante der Mauer, vorn ab dem Gelände vorn":
        "behind from the top of the retaining [Wand:sg], in front from the terrain in front",
    "in der Regel aktiv: die Mauer darf sich etwas bewegen":
        "as a rule active: the retaining [Wand:sg] may move slightly",
    "in der Regel mindestens erhöht aktiv, weil hinter der Mauer verdichtet wird ({stelle})":
        "as a rule at least increased active, because the backfill is compacted ({stelle})",
    (
        "je Meter Mauer: N drückt nach unten, H schiebt nach vorn, M kippt nach vorn – alle "
        "ungünstig und nicht negativ"):
        (
            "per metre of retaining [Wand:sg]: N presses downwards, H pushes forwards, M tilts "
            "forwards – all unfavourable and not negative"),
    (
        "je länger die Platte hinten, desto mehr Boden hält die Mauer: das hilft gegen Gleiten und"
        " Kippen"):
        (
            "the longer the [Platte:sg] behind, the more [Boden:sg] holds the retaining [Wand:sg]:"
            " that helps against [Gleiten:sg] and overturning"),
    (
        "lotrecht am hinteren Ende der Fussplatte, der Erddruck parallel zum Gelände; der Boden "
        "davor zählt als Gewicht"):
        (
            "vertical at the rear end of the base [Platte:sg], the [Erddruck:sg] parallel to the "
            "terrain; the [Boden:sg] in front of it counts as weight"),
    (
        "mit der mittleren Pressung im Gebrauch: bis zur Spannung vor dem Aushub als "
        "Wiederbelastung, darüber als Erstbelastung"):
        (
            "with the mean contact pressure in service: up to the [Spannung:sg] before excavation "
            "as reloading, above it as first loading"),
    "steigt von der Oberkante der Mauer an nach hinten; vorn liegt das Gelände waagrecht":
        (
            "rises backwards from the top of the retaining [Wand:sg]; in front the terrain is "
            "horizontal"),
    (
        "und Gleiten, mit dem Boden unter der Sohle und den Kräften an der Sohle, das Gewicht "
        "einmal ungünstig und einmal günstig"):
        (
            "and [Gleiten:sg], with the [Boden:sg] below the [Fundamentsohle:sg] and the forces at"
            " the [Fundamentsohle:sg], the weight once unfavourable and once favourable"),
    (
        "ungünstig {sup:.2f}, günstig {inf:.2f} – Grundbruch und Gleiten rechnen mit beiden; beim "
        "Kippen {kipp:.2f} ({stelle})"):
        (
            "unfavourable {sup:.2f}, favourable {inf:.2f} – [Grundbruch:sg] and [Gleiten:sg] are "
            "computed with both; for overturning {kipp:.2f} ({stelle})"),
    "vom Gelände vorn bis zur Sohle; der Boden darüber hilft im Grundbruch":
        (
            "from the terrain in front to the [Fundamentsohle:sg]; the [Boden:sg] above it helps "
            "in [Grundbruch:sg]"),
    (
        "von der Oberkante der Mauer an nach unten, mit waagrechten Grenzen, bis unter die Sohle; "
        "dieselben Schichten gelten vorn"):
        (
            "from the top of the retaining [Wand:sg] downwards, with horizontal boundaries, to "
            "below the [Fundamentsohle:sg]; the same layers apply in front"),
    "von der Sohle bis zur Oberkante der Wand; gerechnet wird je Meter Mauer":
        (
            "from the [Fundamentsohle:sg] to the top of the stem; everything is computed per metre"
            " of retaining [Wand:sg]"),
    (
        "vor dem Fuss, nur gegen das Gleiten und im Grundbruch, das Gelände vorn um 10 % der Höhe "
        "tiefer ({stelle})"):
        (
            "in front of the foot, only against [Gleiten:sg] and in [Grundbruch:sg], the terrain "
            "in front lower by 10 % of the height of the retaining [Wand:sg] ({stelle})"),
    "welcher Teil der veränderlichen Lasten im Gebrauch zählt":
        "which share of the variable [Last:pl] counts in service",
    (
        "womit die Schicht auf die Mauer drückt; womit der Boden unter der Sohle trägt, steht bei "
        "«Grundbruch und Setzung»"):
        (
            "what the layer presses on the retaining [Wand:sg] with; what the [Boden:sg] below the"
            " [Fundamentsohle:sg] resists with is under “[Grundbruch:Sg] and [Setzung:sg]”"),
    "γ_Q": "γ_Q",
    "ψ im Gebrauch": "ψ in service",
    "Das Grundwasser steht vorn höher als hinten: der Wasserdruck vorn stützt die Mauer.":
        (
            "The [Grundwasser:sg] is higher in front than behind: the water pressure in front "
            "holds the retaining [Wand:sg]."),
    (
        "Die Sohle liegt t = {t:g} m unter dem Gelände vorn, die Mauer ist nur H = {H:g} m hoch: "
        "sie stützte nichts."):
        (
            "The [Fundamentsohle:sg] lies t = {t:g} m below the terrain in front, the retaining "
            "[Wand:sg] is only H = {H:g} m high: it would hold nothing back."),
}
