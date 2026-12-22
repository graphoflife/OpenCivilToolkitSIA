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
    "Erdwiderstand vor dem Fuss": "[Erdwiderstand:Sg] in front of the foot",
    "Erdwiderstand vor dem Fuss, R_d": "[Erdwiderstand:Sg] in front of the foot, R_d",
    "Fussplatte": "Base [Platte:sg]",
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
    "Am Anschnitt, Zug: {lage}.": "At the face, tension: {lage}.",
    "{s:.2f} m vom Anschnitt, Zug: {lage}.": "{s:.2f} m from the face, tension: {lage}.",
    "Beton und Gebrauch": "[Beton:Sg] and service",
    (
        "Beton und Gebrauch rechnen mit dem aktiven Erddruck; die Norm verlangt im Gebrauch in der"
        " Regel mindestens den erhöhten ({stelle})."):
        (
            "The [Beton:sg] and service checks use the active [Erddruck:sg]; in service, the "
            "[Norm:sg] as a rule requires at least the increased one ({stelle})."),
    "Dicke der Wand am Schnitt": "Thickness of the stem at the [Schnitt:sg]",
    "Die Eisen quer zur Mauer liegen aussen: ihre statische Höhe ist grösser.":
        (
            "The bars across the retaining [Wand:sg] are outside: their [statische Höhe:sg] is "
            "larger."),
    "Die Längseisen liegen aussen: das hält Risse aus Zwang feiner.":
        "The longitudinal bars are outside: this keeps [Riss:pl] under [Zwängung:sg] finer.",
    (
        "Die Fussplatte hinten hängt an der Wand, statt auf ihr zu lagern: geschnitten wird darum "
        "schon am Anschnitt und nicht erst d_v/2 davor (nach Vorgabe, nicht nachgeschlagen), dazu "
        "an {n} Stellen weiter aussen; hier die massgebende."):
        (
            "The rear base [Platte:sg] hangs from the stem instead of resting on it: it is "
            "therefore checked right at the face and not only d_v/2 from it (by default, not "
            "looked up), and at {n} places further out; the governing one is shown here."),
    (
        "Die Fussplatte ist mit h_F = {h_F:g} m zu dünn: Überdeckung und Stäbe beider Seiten "
        "brauchen {tiefe:.3f} m."):
        (
            "The base [Platte:sg] with h_F = {h_F:g} m is too thin: [Betonüberdeckung:sg] and bars"
            " of both faces need {tiefe:.3f} m."),
    (
        "Die Wand ist mit d_o = {d_o:g} m zu dünn: Überdeckung und Stäbe beider Seiten brauchen "
        "{tiefe:.3f} m."):
        (
            "The stem with d_o = {d_o:g} m is too thin: [Betonüberdeckung:sg] and bars of both "
            "faces need {tiefe:.3f} m."),
    "Die Fälle der Fussplatte: Kräfte an der Sohle und ihre Pressung":
        (
            "The cases of the base [Platte:sg]: forces at the [Fundamentsohle:sg] and their "
            "contact pressure"),
    (
        "Die Längseisen sind weniger als {anteil:.0f} % der Bewehrung quer dazu: {a:.0f} gegen "
        "{b:.0f} mm²/m ({stelle})."):
        (
            "The longitudinal bars are less than {anteil:.0f} % of the [Bewehrung:sg] across them:"
            " {a:.0f} against {b:.0f} mm²/m ({stelle})."),
    (
        "Die Resultierende verlässt die Sohle ({fall}): so steht die Mauer nicht. Eine breitere "
        "Fussplatte hilft."):
        (
            "The resultant leaves the [Fundamentsohle:sg] ({fall}): the retaining [Wand:sg] does "
            "not stand like this. A wider base [Platte:sg] helps."),
    "Erddruck auf die Rückseite der Wand, charakteristisch, z ab der Oberkante":
        "[Erddruck:Sg] on the rear face of the stem, characteristic, z from the top",
    "Erddruck für Beton und Gebrauch": "[Erddruck:Sg] for [Beton:sg] and service",
    "Erddruck lotrecht am Ende der Fussplatte":
        "Vertical [Erddruck:sg] at the end of the base [Platte:sg]",
    "Fussplatte hinten": "Base [Platte:sg] behind",
    "Fussplatte vorn": "Base [Platte:sg] in front",
    "Fussplatte oben": "Base [Platte:sg], top",
    "Fussplatte unten": "Base [Platte:sg], bottom",
    "Fussplatte längs": "Base [Platte:sg], longitudinal",
    "Wand längs": "Stem, longitudinal",
    "Wand hinten": "Rear face of the stem",
    "Wand vorn": "Front face of the stem",
    "Platte oben": "Base, top",
    "Platte unten": "Base, bottom",
    "Längs": "Longitudinal",
    "Längseisen": "Longitudinal bars",
    "Geschnitten am Anschnitt und an {n} Stellen bis zum freien Ende; hier die massgebende.":
        (
            "Checked at the face and at {n} places up to the free end; the governing one is shown "
            "here."),
    "Geschnitten d_v/2 vom Anschnitt und an {n} Stellen weiter aussen; hier die massgebende.":
        (
            "Checked at d_v/2 from the face and at {n} places further out; the governing one is "
            "shown here."),
    "In Wand und Fussplatte, auf jeder Seite": "In the stem and the base [Platte:sg], on each face",
    "Kräfte in Wand und Fussplatte": "Forces in the stem and the base [Platte:sg]",
    "Massgebend: {fall}. Die Pressung dazu steht bei «Kräfte in Wand und Fussplatte».":
        (
            "Governing: {fall}. The contact pressure for it is given under “Forces in the stem and"
            " the base [Platte:sg]”."),
    "Moment am Schnitt, mit den Beiwerten": "[Moment:Sg] at the [Schnitt:sg], with the factors",
    "Querkraft am Schnitt, mit den Beiwerten":
        "[Querkraft:Sg] at the [Schnitt:sg], with the factors",
    (
        "Nicht gerechnet sind der Druck, den das Verdichten hinter der Wand gibt ({stelle}), und "
        "die Ecke: wie die Stäbe der Wand in der Fussplatte verankert sind."):
        (
            "Not computed are the pressure caused by compacting behind the stem ({stelle}), and "
            "the [Ecke:sg]: how the bars of the stem are anchored in the base [Platte:sg]."),
    "Schnitt durch die Fussplatte, hinter der Rückseite der Wand":
        "[Schnitt:Sg] through the base [Platte:sg], behind the rear face of the stem",
    "Schnitt durch die Fussplatte, vor der Vorderseite der Wand":
        "[Schnitt:Sg] through the base [Platte:sg], in front of the front face of the stem",
    "Schnitt durch die Wand, über der Oberseite der Fussplatte":
        "[Schnitt:Sg] through the stem, above the top of the base [Platte:sg]",
    "Statische Höhe, die Längseisen liegen aussen":
        "[statische Höhe:Sg], the longitudinal bars are outside",
    "Was jenseits des Schnitts wirkt; positiv, wo es an der Lage «{lage}» zieht":
        "What acts beyond the [Schnitt:sg]; positive where it causes tension at “{lage}”",
    "Zusammen dreht das Moment sein Vorzeichen: es zieht an der Lage «{lage}».":
        "In total the [Moment:sg] changes its sign: it causes tension at “{lage}”.",
    "aussen|laengseisen": "outside",
    "innen|laengseisen": "inside",
    "begrenzt Risse aus Zwang": "limits [Riss:pl] under [Zwängung:sg]",
    (
        "in Wand und Fussplatte auf jeder Seite dieselben; sie begrenzen Risse, die quer durch die"
        " Mauer laufen"):
        (
            "the same on each face of the stem and the base [Platte:sg]; they limit [Riss:pl] "
            "running across the retaining [Wand:sg]"),
    (
        "in der Regel mindestens erhöht aktiv, weil hinter der Mauer verdichtet wird ({stelle}); "
        "im Beton mit γ_G,Q"):
        (
            "as a rule at least increased active, because the backfill is compacted ({stelle}); in"
            " the [Beton:sg] with γ_G,Q"),
    "trägt den Boden auf der Platte hinter der Wand":
        "carries the [Boden:sg] on the base behind the stem",
    "trägt die Pressung unter der Platte vor der Wand":
        "carries the contact pressure below the base in front of the stem",
    "zieht am Fuss der Wand am meisten, dort drückt der Boden":
        "is in tension most at the foot of the stem, on the side where the [Boden:sg] presses",
    "{fall}, mit: {lasten}": "{fall}, with: {lasten}",
    "{fall}, ohne veränderliche lotrechte Last": "{fall}, without variable vertical [Last:sg]",
    (
        "{was}: die Stäbe liegen {s:.0f} mm auseinander, die Norm sieht höchstens {s_max:.0f} mm "
        "vor ({stelle})."):
        (
            "{was}: the bars are {s:.0f} mm apart, the [Norm:sg] provides for at most {s_max:.0f} "
            "mm ({stelle})."),
    "Überdeckung der Wand": "[Betonüberdeckung:Sg] of the stem",
    "Überdeckung der Wand, vorn und hinten": "[Betonüberdeckung:Sg] of the stem, front and rear",
    "Überdeckung der Fussplatte oben": "[Betonüberdeckung:Sg] at the top of the base [Platte:sg]",
    "Überdeckung der Fussplatte unten":
        "[Betonüberdeckung:Sg] at the bottom of the base [Platte:sg]",
    "Durchmesser der Längseisen": "Diameter of the longitudinal bars",
    "Teilung der Längseisen": "[Teilung:Sg] of the longitudinal bars",
    "Ø Wand hinten": "Ø stem rear",
    "Teilung Wand hinten": "[Teilung:Sg] stem rear",
    "Durchmesser der Bewehrung in der Wand hinten":
        "Diameter of the [Bewehrung:sg] at the rear face of the stem",
    "Teilung der Bewehrung in der Wand hinten":
        "[Teilung:Sg] of the [Bewehrung:sg] at the rear face of the stem",
    "Ø Wand vorn": "Ø stem front",
    "Teilung Wand vorn": "[Teilung:Sg] stem front",
    "Durchmesser der Bewehrung in der Wand vorn":
        "Diameter of the [Bewehrung:sg] at the front face of the stem",
    "Teilung der Bewehrung in der Wand vorn":
        "[Teilung:Sg] of the [Bewehrung:sg] at the front face of the stem",
    "Ø Platte oben": "Ø base top",
    "Teilung Platte oben": "[Teilung:Sg] base top",
    "Durchmesser der Bewehrung in der Fussplatte oben":
        "Diameter of the [Bewehrung:sg] at the top of the base [Platte:sg]",
    "Teilung der Bewehrung in der Fussplatte oben":
        "[Teilung:Sg] of the [Bewehrung:sg] at the top of the base [Platte:sg]",
    "Ø Platte unten": "Ø base bottom",
    "Teilung Platte unten": "[Teilung:Sg] base bottom",
    "Durchmesser der Bewehrung in der Fussplatte unten":
        "Diameter of the [Bewehrung:sg] at the bottom of the base [Platte:sg]",
    "Teilung der Bewehrung in der Fussplatte unten":
        "[Teilung:Sg] of the [Bewehrung:sg] at the bottom of the base [Platte:sg]",
    "Pressung unter der Sohle, bemessen":
        "Contact pressure below the [Fundamentsohle:sg], with the factors",
    (
        "Die Fussplatte kragt vor und hinter der Wand aus. Von oben drücken ihr Gewicht, der "
        "Boden, die Auflast und am hinteren Ende der Erddruck lotrecht, von unten die Pressung und"
        " der Auftrieb. Gerechnet wird mit γ_G,sup = {sup:.2f} und γ_G,inf = {inf:.2f}, je mit und"
        " ohne jede veränderliche lotrechte Last mit γ_Q = {Q:.2f}. Waagrechte Kräfte in der "
        "Platte zählen nicht – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The base [Platte:sg] extends freely in front of and behind the stem. Its weight, the "
            "[Boden:sg], the [Auflast:sg] and, at the rear end, the vertical part of the "
            "[Erddruck:sg] press from above; the contact pressure and the uplift act from below. "
            "The [Berechnung:sg] uses γ_G,sup = {sup:.2f} and γ_G,inf = {inf:.2f}, each with and "
            "without every variable vertical [Last:sg] with γ_Q = {Q:.2f}. Horizontal forces in "
            "the base do not count – by default, not looked up."),
    (
        "Die Wand kragt aus der Fussplatte aus. Auf ihre Rückseite wirkt der Erddruck für Beton "
        "und Gebrauch, von der Oberkante der Mauer an und parallel zum Gelände, dazu das Wasser "
        "hinten und was am Kopf wirkt. Boden und Wasser vor der Wand und ihre Normalkraft helfen "
        "und zählen nicht – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The stem rises freely from the base [Platte:sg]. On its rear face acts the "
            "[Erddruck:sg] for [Beton:sg] and service, from the top of the retaining [Wand:sg] "
            "downwards and parallel to the terrain, together with the water behind and what acts "
            "at the top. [Boden:Sg] and water in front of the stem and its [Normalkraft:sg] help "
            "and do not count – by default, not looked up."),
    "Hier kragt nichts aus.": "Nothing extends here.",
    "Ausladung der Rückseite nach unten": "Projection of the rear face towards the bottom",
    "Ausladung der Vorderseite nach unten": "Projection of the front face towards the bottom",
    "Ausladung hinten": "Projection behind",
    "Ausladung vorn": "Projection in front",
    "Ausmitte in der Fuge": "[Ausmitte:Sg] in the joint",
    "Beiwert der Haftung, Betonierfuge {flaeche}": "Adhesion factor, construction joint: {flaeche}",
    "Beiwert der Reibung, Betonierfuge {flaeche}": "Friction factor, construction joint: {flaeche}",
    "Betonierfugen": "Construction joints",
    "Boden auf der Vorderseite": "[Boden:Sg] on the front face",
    "Breite der Mauer oben": "Width of the retaining [Wand:sg] at the top",
    "Der Beton ist nicht nachbehandelt": "The surface of the [Beton:sg] is left untreated",
    (
        "Der Beton zieht nicht: die Druckzone liegt mitten um die Resultierende und ist d − 2·|e| "
        "breit. Mit ihrer vollen Festigkeit folgt daraus die grösste Ausmitte."):
        (
            "The [Beton:sg] carries no tension: the [Druckzone:sg] lies centrally about the "
            "resultant and is d − 2·|e| wide. At its full strength, this gives the largest "
            "[Ausmitte:sg]."),
    (
        "Der Boden auf einer geneigten Vorderseite zählt als Gewicht, über dem Grundwasser mit γ, "
        "darunter mit γ_g. Ein Gewicht im Abstand x von der Vorderkante dreht mit G · (B/2 − x) um"
        " die Mitte der Sohle."):
        (
            "The [Boden:sg] on an inclined front face counts as weight, above the [Grundwasser:sg]"
            " with γ, below it with γ_g. A weight at the distance x from the front [Kante:sg] "
            "turns with G · (B/2 − x) about the middle of the [Fundamentsohle:sg]."),
    (
        "Der Erddruck wirkt direkt auf die Rückseite der Mauer, geneigt, wo sie es ist, mit der "
        "Reibung einer rauen Wand ({stelle})."):
        (
            "The [Erddruck:sg] acts directly on the rear face of the retaining [Wand:sg], inclined"
            " where the face is, with the friction of a rough [Wand:sg] ({stelle})."),
    "Dicke der Mauer in der Fuge": "Thickness of the retaining [Wand:sg] at the joint",
    "Die Ausmitte höchstens so gross, wie der Beton trägt":
        "[Ausmitte:Sg] at most as large as the [Beton:sg] can carry",
    "Die Fuge klafft höchstens bis zur Mitte": "The joint opens at most up to its middle",
    (
        "Die Fugen, z ab der Oberkante: Dicke, Kräfte im Fall mit der grössten Ausmitte und die "
        "Ausmitte im Gebrauch"):
        (
            "The joints, z from the top: thickness, forces in the case with the largest "
            "[Ausmitte:sg], and the [Ausmitte:sg] in service"),
    "Die Oberfläche ist stark aufgeraut": "The surface is strongly roughened",
    "Die Resultierende verlässt die Fuge: nichts drückt sie zusammen.":
        "The resultant leaves the joint: nothing presses it together.",
    "Die Rückseite läuft mit a_H = {a_H:g} m so weit nach vorn, dass unten keine Breite bleibt.":
        (
            "With a_H = {a_H:g} m, the rear face runs so far forwards that no width is left at the"
            " bottom."),
    "Druck in der Fuge, hier positiv": "Compression in the joint, positive here",
    "Druckfestigkeit des unbewehrten Betons": "[Druckfestigkeit:Sg] of the unreinforced [Beton:sg]",
    "Eine bewehrte Wand auf einer Fussplatte: der Boden auf der Platte hält sie.":
        "A reinforced stem on a base [Platte:sg]: the [Boden:sg] on the [Platte:sg] holds it.",
    "Eine dicke Mauer aus unbewehrtem Beton: ihr eigenes Gewicht hält sie.":
        "A thick [Wand:sg] of unreinforced [Beton:sg]: its own weight holds it.",
    "Exzentrischer Druck in der Mauer": "Eccentric compression in the retaining [Wand:sg]",
    "Für Grundbruch und Gleiten: das Gewicht günstig, ohne die veränderlichen lotrechten Lasten.":
        (
            "For [Grundbruch:sg] and [Gleiten:sg]: the weight favourable, without the variable "
            "vertical [Last:pl]."),
    (
        "Für Grundbruch und Gleiten: das Gewicht ungünstig, mit den veränderlichen lotrechten "
        "Lasten."):
        (
            "For [Grundbruch:sg] and [Gleiten:sg]: the weight unfavourable, with the variable "
            "vertical [Last:pl]."),
    "Gedrückte Breite der Fuge": "Compressed width of the joint",
    (
        "Geschnitten in {n} waagrechten Fugen gleichen Abstands, die unterste an der Sohle; hier "
        "die massgebende."):
        (
            "Checked at {n} evenly spaced horizontal joints, the lowest one at the "
            "[Fundamentsohle:sg]; the governing one is shown here."),
    (
        "Geschnitten wird in {n} waagrechten Fugen gleichen Abstands. Über jeder wirkt, was an der"
        " Sohle auf die ganze Mauer wirkt, mit dem Erddruck für Beton und Gebrauch; auch in die "
        "Fuge drückt das Wasser. Gerechnet wird mit γ_G,sup = {sup:.2f} und γ_G,inf = {inf:.2f}, "
        "je mit und ohne die veränderliche Normalkraft am Kopf mit γ_Q = {Q:.2f} – nach Vorgabe, "
        "nicht nachgeschlagen."):
        (
            "The retaining [Wand:sg] is checked at {n} evenly spaced horizontal joints. Above each"
            " one acts what acts on the whole [Wand:sg] at the [Fundamentsohle:sg], with the "
            "[Erddruck:sg] for [Beton:sg] and service; the water also presses into the joint. It "
            "is computed with γ_G,sup = {sup:.2f} and γ_G,inf = {inf:.2f}, each with and without "
            "the variable [Normalkraft:sg] at the head with γ_Q = {Q:.2f} – as specified, not "
            "looked up."),
    "Gewicht der Mauer": "Weight of the retaining [Wand:sg]",
    "Grenze der Ausmitte im Gebrauch": "Limit of the [Ausmitte:sg] in service",
    "Grösste Ausmitte, die der Beton trägt": "Largest [Ausmitte:sg] the [Beton:sg] can carry",
    (
        "Im Gebrauch verschiebt sich die Mauer weniger, und hinter ihr wird verdichtet: dort gilt "
        "in der Regel mindestens der erhöhte aktive Erddruck ({stelle}). Mit ihm rechnet auch der "
        "Beton."):
        (
            "In service, the retaining [Wand:sg] moves less, and the backfill is compacted: as a "
            "rule, at least the increased active [Erddruck:sg] applies there ({stelle}). The "
            "[Beton:sg] is computed with it too."),
    "Klaffende Fuge in der Mauer": "Open joint in the retaining [Wand:sg]",
    "Kräfte in der Mauer": "Forces in the retaining [Wand:sg]",
    "Lastbeiwert der veränderlichen Lasten ausser dem Erddruck":
        "[Last:Sg] factor of the variable [Last:pl] other than the [Erddruck:sg]",
    "Massgebend: {fall}.": "Governing: {fall}.",
    "Mauer|koerper": "Retaining [Wand:sg]",
    "Moment um die Mitte der Fuge, positiv nach vorn":
        "[Moment:Sg] about the middle of the joint, positive forwards",
    "Nicht gerechnet ist der Druck, den das Verdichten hinter der Mauer gibt ({stelle}).":
        (
            "Not computed is the pressure caused by compacting behind the retaining [Wand:sg] "
            "({stelle})."),
    "Normalkraft in der Fuge": "[Normalkraft:Sg] in the joint",
    (
        "Ohne Bewehrung verteilt nichts die Risse aus Schwinden und Temperatur: Dilatationsfugen "
        "quer zur Mauer helfen ({stelle})."):
        (
            "Without [Bewehrung:sg], nothing distributes the [Riss:pl] from [Schwinden:sg] and "
            "temperature: movement joints across the retaining [Wand:sg] help ({stelle})."),
    "Ohne Druck in der Fuge hebt die Mauer dort ab.":
        "Without compression in the joint, the retaining [Wand:sg] lifts off there.",
    "Raumlast des unbewehrten Betons": "Weight density of the unreinforced [Beton:sg]",
    "Rückseite": "Rear face",
    "Schon mittig trägt der Beton die Normalkraft nicht.":
        "Even when centred, the [Normalkraft:sg] is too large for the [Beton:sg].",
    (
        "So viel weiter hinten als oben steht die Rückseite an der Sohle; negativ, wo sich die "
        "Mauer an den Boden lehnt"):
        (
            "How much further back the rear face stands at the [Fundamentsohle:sg] than at the "
            "top; negative where the retaining [Wand:sg] leans on the [Boden:sg]"),
    "So viel weiter vorn als oben steht die Vorderseite an der Sohle":
        (
            "How much further forwards the front face stands at the [Fundamentsohle:sg] than at "
            "the top"),
    "Tiefe der Fuge unter der Oberkante der Mauer":
        "Depth of the joint below the top of the retaining [Wand:sg]",
    "Was über der Fuge wirkt, charakteristisch, und die Beiwerte":
        "What acts above the joint, characteristic, and the factors",
    "auf dem Gelände hinter der Mauer; über einer Fussplatte zählt q_Q nur, wo sie schadet":
        (
            "on the terrain behind the retaining [Wand:sg]; above a base [Platte:sg], q_Q counts "
            "only where it is unfavourable"),
    "der Erddruck wirkt direkt auf sie, mit der Reibung einer rauen Wand ({stelle})":
        (
            "the [Erddruck:sg] acts directly on it, with the friction of a rough [Wand:sg] "
            "({stelle})"),
    "glatt|fuge": "smooth",
    "rau|fuge": "rough",
    "sehr glatt": "very smooth",
    "verzahnt": "keyed",
    (
        "wie weit die Rückseite unten weiter hinten steht als oben; negativ lehnt sich die Mauer "
        "an den Boden, und der Erddruck wird kleiner"):
        (
            "how much further back the rear face stands at the bottom than at the top; if "
            "negative, the retaining [Wand:sg] leans on the [Boden:sg], and the [Erddruck:sg] "
            "becomes smaller"),
    (
        "wie weit die Vorderseite unten weiter vorn steht als oben: das hilft am meisten, weil es "
        "die Kante, um die die Mauer kippt, nach vorn rückt"):
        (
            "how much further forwards the front face stands at the bottom than at the top: this "
            "helps most, because it moves the [Kante:sg] about which the retaining [Wand:sg] "
            "overturns forwards"),
    "{z:.2f} m unter der Oberkante der Mauer.":
        "{z:.2f} m below the top of the retaining [Wand:sg].",
    "Abscheren in der Mauer": "[Schub:Sg] in the retaining [Wand:sg]",
    "Gegen eine Schalung aus Stahl, Kunststoff oder behandeltem Holz betoniert":
        "Cast against formwork of steel, plastic or treated [Holz:sg]",
    (
        "Im Gebrauch darf eine Fuge in der Mauer höchstens bis zur Mitte klaffen – nach Vorgabe, "
        "nicht nachgeschlagen: beim unbewehrten Beton ({stelle}) steht keine Grenze."):
        (
            "In service, a joint in the retaining [Wand:sg] may open at most up to its middle – as"
            " specified, not looked up: for unreinforced [Beton:sg] ({stelle}), no limit is given."),
    "Schub gegen Widerstand der Fuge": "[Schub:Sg] against the [Widerstand:sg] of the joint",
    "Schub in der Fuge": "[Schub:Sg] in the joint",
    "Schubfestigkeit der Fuge": "[Scherfestigkeit:Sg] of the joint",
    "Schubnocken, mindestens 10 mm tief": "[Schub:Sg] keys, at least 10 mm deep",
    (
        "Unbewehrter Beton passt für massive Teile, die vor allem Druck tragen, ohne wesentliches "
        "Erdbeben und ohne Zwang ({stelle}). Seine Zugfestigkeit zählt nicht."):
        (
            "Unreinforced [Beton:sg] suits massive parts that mainly carry compression, without a "
            "significant [Erdbeben:sg] and without [Zwängung:sg] ({stelle}). Its "
            "[Zugfestigkeit:sg] does not count."),
    "Widerstand gegen Abscheren": "[Schub:Sg] [Widerstand:sg] of the joint",
    "wo eine Etappe auf der andern steht: je rauer, desto mehr Schub trägt die Fuge ({stelle})":
        (
            "where one casting stage stands on another: the rougher the joint, the more [Schub:sg]"
            " it carries ({stelle})"),
}
