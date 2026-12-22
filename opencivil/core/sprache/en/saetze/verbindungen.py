# Die Sätze aus opencivil/verbindungen/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abscheren der Schrauben": "Shearing of the [Schraube:pl]",
    "Abstand der Schrauben nebeneinander": "Spacing of the [Schraube:pl] side by side",
    "Abstand der Schrauben übereinander": "Spacing of the [Schraube:pl] one above the other",
    "Abstände der Schrauben": "Distances of the [Schraube:pl]",
    "Am äussersten Punkt der Naht.": "At the outermost point of the [Naht:sg].",
    "An der Naht": "At the [Naht:sg]",
    "Angaben zur Verbindung": "Data for the connection",
    "Anteil längs der Querkraft, aus V und M": "Component along the [Querkraft:sg], from V and M",
    "Anteil längs des Trägers, aus N und M": "Component along the [Träger:sg], from N and M",
    "Auf halber Höhe des Trägers": "At mid-height of the [Träger:sg]",
    "Beide zusammen, linear": "Both together, linearly",
    "Beides": "Both",
    "Beidseits des Blechs, über seine ganze Höhe":
        "On both sides of the [Blech:sg], over its full height",
    "Blech und Naht": "[Blech:Sg] and [Naht:sg]",
    "Blech und Naht tragen V · z, die Schrauben nur V":
        "[Blech:Sg] and [Naht:sg] carry V · z, the [Schraube:pl] only V",
    "Blechdicke": "[Blech:Sg] thickness",
    (
        "Das Blech ist {h_p:.0f} mm hoch, der Steg des {profil} ist aber nur über {platz:.0f} mm "
        "gerade."):
        (
            "The [Blech:sg] is {h_p:.0f} mm high, but the [Steg:sg] of the {profil} is straight "
            "over {platz:.0f} mm only."),
    (
        "Das Blech sitzt {versatz:.0f} mm neben der Achse des Trägers: eine Normalkraft bringt "
        "dazu das Moment N · {versatz:.0f} mm in Schrauben und Naht."):
        (
            "The [Blech:sg] sits {versatz:.0f} mm off the [Achse:sg] of the [Träger:sg]: "
            "[Normalkraft:a] therefore adds the [Moment:sg] N · {versatz:.0f} mm in the "
            "[Schraube:pl] and the [Naht:sg]."),
    "Das Blech steht auf dem Flansch, in der Ebene des Stegs":
        "The [Blech:sg] stands on the [Flansch:sg], in the plane of the [Steg:sg]",
    "Das Blech steht auf dem Steg, zwischen den Flanschen der Stütze":
        "The [Blech:sg] stands on the [Steg:sg], between the [Flansch:pl] of the [Stütze:sg]",
    "Das Blech steht auf dem Steg, zwischen den Flanschen des Hauptträgers":
        (
            "The [Blech:sg] stands on the [Steg:sg], between the [Flansch:pl] of the main "
            "[Träger:sg]"),
    "Das Gelenk kann an der Naht oder in den Schrauben liegen: beide tragen V · z, je für sich.":
        (
            "The [Gelenk:sg] can lie at the [Naht:sg] or in the [Schraube:pl]: both carry V · z, "
            "each on its own."),
    "Das Gelenk liegt an der Naht: die Schrauben tragen V · z.":
        "The [Gelenk:sg] lies at the [Naht:sg]: the [Schraube:pl] carry V · z.",
    "Das Gelenk liegt in den Schrauben: Blech und Naht tragen V · z.":
        "The [Gelenk:sg] lies in the [Schraube:pl]: [Blech:sg] and [Naht:sg] carry V · z.",
    "Das Knicken des Blechs unter Druck.": "[Knicken:Sg] of the [Blech:sg] in compression.",
    "Der Abstand {zeichen} ist für {groesse} zu klein: mindestens {ab:.0f} mm ({stelle}).":
        "The distance {zeichen} is too small for {groesse}: at least {ab:.0f} mm ({stelle}).",
    "Der Anschluss ist länger als 15 · d": "The connection is longer than 15 · d",
    "Der Hauptträger selbst, auch seine Verdrehung durch den einseitigen Anschluss.":
        "The main [Träger:sg] itself, including its twisting due to the one-sided connection.",
    "Der Versatz zwischen der Mitte des Stegs und der Mitte des Blechs.":
        "The offset between the centre of the [Steg:sg] and the centre of the [Blech:sg].",
    (
        "Der {traeger} passt nicht zwischen die Flansche des {profil}: dort sind {platz:.0f} mm "
        "frei, er braucht {breit:.0f} mm. Ein Spalt g ab {vor:.0f} mm lässt ihn davor enden."):
        (
            "The {traeger} does not fit between the [Flansch:pl] of the {profil}: {platz:.0f} mm "
            "are free there, it needs {breit:.0f} mm. A gap g from {vor:.0f} mm lets it end in "
            "front of them."),
    "Dicke der Kehlnaht, auf jeder Seite des Blechs":
        "Throat thickness of the [Kehlnaht:sg], on each side of the [Blech:sg]",
    "Dicke des Fahnenblechs": "Thickness of the [Fahnenblech:sg]",
    "Die Masse passen nicht zusammen.": "The dimensions do not fit together.",
    (
        "Die Naht ist schwächer als das Blech: erst ab a = {voll:.1f} mm fliesst das Blech vor "
        "ihr. Verdreht sich der Träger stark, reisst sie zuerst."):
        (
            "The [Naht:sg] is weaker than the [Blech:sg]: only from a = {voll:.1f} mm does the "
            "[Blech:sg] yield before it. If the [Träger:sg] rotates strongly, the [Naht:sg] tears "
            "first."),
    "Die Schrauben tragen V · z, die Naht nur V":
        "The [Schraube:pl] carry V · z, the [Naht:sg] only V",
    "Die Stütze selbst, auch ihr Moment aus dem Anschluss neben ihrer Achse.":
        (
            "The [Stütze:sg] itself, including its [Moment:sg] from the connection beside its "
            "[Achse:sg]."),
    "Eigene Abstände": "Own distances",
    "Eigene Lage": "Own position",
    (
        "Eine Kehlnaht ist in der Regel höchstens 0.7-mal so dick wie das dünnere Teil, hier "
        "{bis:.1f} mm ({stelle})."):
        (
            "[Kehlnaht:A] is as a rule at most 0.7 times as thick as the thinner part, here "
            "{bis:.1f} mm ({stelle})."),
    "Eine Naht unter {ab:.0f} mm Länge zählt nicht ({stelle}).":
        "[Naht:A] shorter than {ab:.0f} mm does not count ({stelle}).",
    "Ende des Blechs": "End of the [Blech:sg]",
    "Ende des Trägers": "End of the [Träger:sg]",
    "Ermüdung, Erdbeben und Brand.": "Fatigue, [Erdbeben:sg] and [Brand:sg].",
    "Flansch der Stütze": "[Flansch:Sg] of the [Stütze:sg]",
    "Frei, ab den Mindestabständen der Tabelle 17": "Free, from the minimum distances of table 17",
    "Für Teile dieser Dicke empfiehlt die Norm eine Kehlnaht ab {ab:.0f} mm ({stelle}).":
        (
            "For parts of this thickness the [Norm:sg] recommends [Kehlnaht:a] from {ab:.0f} mm "
            "({stelle})."),
    "Gewinde": "Thread",
    "Grösste Normalspannung im Blech": "Largest normal [Spannung:sg] in the [Blech:sg]",
    "Hebelarm von der Naht zu den Schrauben":
        "[Hebelarm:Sg] from the [Naht:sg] to the [Schraube:pl]",
    "Höhe des Blechs": "Height of the [Blech:sg]",
    "Im Steg beidseits des Blechs.": "In the [Steg:sg] on both sides of the [Blech:sg].",
    "Im vollen Querschnitt des Blechs.": "In the full [Querschnitt:sg] of the [Blech:sg].",
    "In den Schrauben": "In the [Schraube:pl]",
    "In der Mitte": "In the middle",
    "In der Regel 510 N/mm²; für S460 mindestens so viel wie der Stahl":
        "As a rule 510 N/mm²; for S460 at least as much as the steel",
    "In der am stärksten belasteten Schraube.": "In the most heavily loaded [Schraube:sg].",
    "Je Naht am äussersten Punkt, aus N und M":
        "Per [Naht:sg] at the outermost point, from N and M",
    "Je Naht aus V": "Per [Naht:sg] from V",
    "Kehlnaht": "[Kehlnaht:Sg]",
    "Kippen des Trägers: das Blech hält ihn nur, wo es sitzt.":
        "[Kippen:Sg] of the [Träger:sg]: the [Blech:sg] holds it only where it sits.",
    "Kraft der am stärksten belasteten Schraube": "Force of the most heavily loaded [Schraube:sg]",
    "Kraft je Länge gegen Widerstand der Naht":
        "Force per length against [Widerstand:sg] of the [Naht:sg]",
    "Lochleibung": "[Lochleibung:Sg]",
    "Lässt den Träger sich verdrehen und gleicht Toleranzen aus":
        "Lets the [Träger:sg] rotate and takes up tolerances",
    "M an der Naht [kNm]": "M at the [Naht:sg] [kNm]",
    "M in den Schrauben [kNm]": "M in the [Schraube:pl] [kNm]",
    "Massgebend: {ort}.": "Governing: {ort}.",
    "Nach Tabelle 17 der SIA 263, zu jedem Rand das grössere e_1":
        "According to table 17 of SIA 263, the larger e_1 to every [Rand:sg]",
    "Nebeneinander": "Side by side",
    "Nicht geprüft": "Not verified",
    "Querkraft gegen Schubwiderstand": "[Querkraft:Sg] against [Schub:sg] [Widerstand:sg]",
    "Querschnitt des Schafts": "[Querschnitt:Sg] of the shank",
    "Rand oben, unten": "[Rand:Sg] at top, bottom",
    "Randabstand im Blech oben und unten": "[Rand:Sg] distance in the [Blech:sg] at top and bottom",
    "Randabstand im Blech zu seinem Ende": "[Rand:Sg] distance in the [Blech:sg] to its end",
    "Randabstand im Steg zum Ende des Trägers":
        "[Rand:Sg] distance in the [Steg:sg] to the end of the [Träger:sg]",
    "Resultierende je Länge": "Resultant per length",
    "Riss durch die Löcher": "Tearing through the holes",
    "Schaft": "Shank",
    "Schnitt durch das Blech": "[Schnitt:Sg] through the [Blech:sg]",
    "Schrauben und Naht je mit ihrem ungünstigen Moment, auf der sicheren Seite":
        "[Schraube:Pl] and [Naht:sg] each with their unfavourable [Moment:sg], on the safe side",
    "Schraubenbild": "[Schraubenbild:Sg]",
    "Schub im Steg beidseits des Blechs":
        "[Schub:Sg] in the [Steg:sg] on both sides of the [Blech:sg]",
    "Schubspannung im Blech, gleichmässig verteilt":
        "[Schubspannung:Sg] in the [Blech:sg], uniformly distributed",
    "Spalt zwischen dem Träger und dem tragenden Bauteil":
        "Gap between the [Träger:sg] and the supporting [Bauteil:sg]",
    "Spalt|fahnenblech": "Gap",
    "Spannung im Blech": "[Spannung:Sg] in the [Blech:sg]",
    (
        "Stahl–Stahl, gelenkig: ein Blech an Stütze oder Hauptträger geschweisst, der Steg des "
        "Trägers daran geschraubt"):
        (
            "Steel to steel, pinned: [Blech:a] welded to [Stütze:a] or main [Träger:sg], the "
            "[Steg:sg] of the [Träger:sg] bolted to it"),
    "Steg am Blech": "[Steg:Sg] at the [Blech:sg]",
    "Steg der Stütze": "[Steg:Sg] of the [Stütze:sg]",
    "Steg des Trägers": "[Steg:Sg] of the [Träger:sg]",
    "Steg eines Hauptträgers": "[Steg:Sg] of a main [Träger:sg]",
    "Tragendes Bauteil": "Supporting [Bauteil:sg]",
    "Unter Druck kann das Blech ausknicken – das ist hier nicht geprüft.":
        "In compression the [Blech:sg] can buckle – that is not verified here.",
    (
        "V greift um den Hebelarm z neben der Naht an. Liegt das Gelenk an der Naht, tragen die "
        "Schrauben das Moment, liegt es in den Schrauben, tragen es Blech und Naht. «Beides» "
        "rechnet beide Fälle"):
        (
            "V acts beside the [Naht:sg], at the [Hebelarm:sg] z. If the [Gelenk:sg] lies at the "
            "[Naht:sg], the [Schraube:pl] carry the [Moment:sg]; if it lies in the [Schraube:pl], "
            "[Blech:sg] and [Naht:sg] carry it. “Both” calculates both cases"),
    "Vergleichsspannung": "Equivalent [Spannung:sg]",
    "Vergleichsspannung gegen Streckgrenze": "Equivalent [Spannung:sg] against [Fliessgrenze:sg]",
    "Was": "What",
    "Was wo wirkt": "What acts where",
    (
        "Zug, Druck oder ein Moment an der Naht biegen den Steg quer – dafür gibt die SIA 263 "
        "keine Formel, und das ist hier nicht geprüft."):
        (
            "Tension, compression or [Moment:a] at the [Naht:sg] bend the [Steg:sg] transversely –"
            " SIA 263 gives no formula for that, and it is not verified here."),
    "Zugfestigkeit der Schraube, Klasse {klasse}":
        "[Zugfestigkeit:Sg] of the [Schraube:sg], class {klasse}",
    "das Blech ist so hoch, wie die Schrauben mit ihren Randabständen es brauchen":
        "the [Blech:sg] is as high as the [Schraube:pl] with their [Rand:sg] distances need it",
    "die Dicke der Naht, nicht ihre Schenkellänge; sie liegt auf beiden Seiten des Blechs":
        (
            "the throat thickness of the [Naht:sg], not its leg length; it lies on both sides of "
            "the [Blech:sg]"),
    (
        "die Normalkraft, Zug ist positiv. Unter Druck prüft die App das Knicken des Blechs nicht "
        "und sagt es"):
        (
            "the [Normalkraft:sg], tension is positive. In compression the app does not verify "
            "[Knicken:sg] of the [Blech:sg] and says so"),
    "die Querkraft; ihr Vorzeichen spielt keine Rolle":
        "the [Querkraft:sg]; its sign does not matter",
    "die Schraube schert durch ihr Gewinde: der kleinere Querschnitt zählt":
        "the [Schraube:sg] shears through its thread: the smaller [Querschnitt:sg] counts",
    "die Stütze oder der Hauptträger, ein I-Profil mit eigenem Stahl":
        "the [Stütze:sg] or the main [Träger:sg], an I [Profil:sg] with its own steel",
    (
        "dürfen kleiner sein als die üblichen, aber nicht kleiner als die Mindestabstände: ein zu "
        "kleiner steht im Bild rot"):
        (
            "may be smaller than the usual ones, but not smaller than the minimum distances: one "
            "that is too small is shown in red in the picture"),
    "ein Block reisst aus, unter V": "a block tears out, under V",
    "ein Block reisst aus, unter Zug": "a block tears out, under tension",
    "je Kombination die Bemessungswerte am Ende des Trägers":
        "for each combination the [Bemessungswert:pl] at the end of the [Träger:sg]",
    "vom Ende des Trägers zur ersten Schraube":
        "from the end of the [Träger:sg] to the first [Schraube:sg]",
    "vom Rand des Blechs zur Schraube: oben und unten, und zu seinem Ende":
        (
            "from the [Rand:sg] of the [Blech:sg] to the [Schraube:sg]: at top and bottom, and to "
            "its end"),
    "was angeschlossen wird, ein I-Profil": "what is being connected, an I [Profil:sg]",
    "zwischen den Schrauben: übereinander und nebeneinander":
        "between the [Schraube:pl]: one above the other and side by side",
    "{blech}: Fläche ohne die Löcher": "{blech}: area without the holes",
    "{blech}: Lochleibung längs der Querkraft":
        "{blech}: [Lochleibung:sg] along the [Querkraft:sg]",
    "{blech}: Lochleibung längs des Trägers": "{blech}: [Lochleibung:sg] along the [Träger:sg]",
    "{blech}: Widerstandsmoment ohne die Löcher":
        "{blech}: [Widerstandsmoment:sg] without the holes",
    "{blech}: beide Richtungen zusammen": "{blech}: both directions together",
    "{blech}: {riss}": "{blech}: {riss}",
    "Übereinander": "One above the other",
    "Üblich": "Usual",
    "Ab Oberkante": "From the top [Kante:sg]",
    (
        "Das Blech ist {h_p:.0f} mm hoch und passt so nicht zwischen die Flansche des {profil}: "
        "gerade ist der Steg über {platz:.0f} mm, ab {ab:.0f} mm unter der Oberkante."):
        (
            "The [Blech:sg] is {h_p:.0f} mm high and so does not fit between the [Flansch:pl] of "
            "the {profil}: the [Steg:sg] is straight over {platz:.0f} mm, from {ab:.0f} mm below "
            "the top [Kante:sg]."),
    "Das Gewinde reicht bis in die Fuge: der Spannungsquerschnitt trägt":
        "The thread reaches into the [Schub:sg] plane: the [Spannung:sg] area carries",
    (
        "Der Stahl ist fester als das Schweissgut: f_uE muss mindestens {f_u:.0f} N/mm² sein "
        "({stelle})."):
        (
            "The steel is stronger than the [Naht:sg] metal: f_uE must be at least {f_u:.0f} N/mm²"
            " ({stelle})."),
    (
        "Die Schrauben scheren ab, bevor sich ein Loch weitet: der Anschluss kann sich wenig "
        "verdrehen. Dünnere Bleche oder stärkere Schrauben machen ihn weicher."):
        (
            "The [Schraube:pl] [Schub:sg] off before a hole widens: the connection can rotate "
            "little. Thinner [Blech:pl] or stronger [Schraube:pl] make it softer."),
    "Eine Lochreihe: das Übliche, der Träger kann sich gut verdrehen":
        "One line of holes: the usual choice, the [Träger:sg] can rotate well",
    "In der Fuge liegt der glatte Schaft: der volle Querschnitt trägt":
        "The plain shank lies in the [Schub:sg] plane: the full [Querschnitt:sg] carries",
    (
        "M16 bis M24 in 8.8, das Gewinde in der Scherfuge; die Schrauben gehen einschnittig durch "
        "Steg und Blech"):
        (
            "M16 to M24 in 8.8, with the thread in the [Schub:sg] plane; the [Schraube:pl] pass "
            "through [Steg:sg] and [Blech:sg] in single [Schub:sg]"),
    "Mit dem Abstand von der Oberkante des Trägers":
        "With the distance from the top [Kante:sg] of the [Träger:sg]",
    "Regelabstände": "Usual distances",
    "Scherwiderstand einer Schraube, je Fuge":
        "[Schub:Sg] [Widerstand:sg] of [Schraube:a], per [Schub:sg] plane",
    "Scherwiderstand, abgemindert": "[Schub:Sg] [Widerstand:sg], reduced",
    "Schraubenkraft gegen Scherwiderstand":
        "[Schraube:Sg] force against [Schub:sg] [Widerstand:sg]",
    "Schub durch die Lochreihe": "[Schub:Sg] through the line of holes",
    "Schweissgut": "[Naht:Sg] metal",
    "Spannungsquerschnitt {groesse}": "[Spannung:Sg] area {groesse}",
    "Von der Oberkante des Trägers zum Blech":
        "From the top [Kante:sg] of the [Träger:sg] to the [Blech:sg]",
    "Widerstand einer Kehlnaht je Länge, Schenkelschnitt":
        "[Widerstand:Sg] of [Kehlnaht:a] per length, measured along the leg",
    "Widerstand einer Kehlnaht je Länge, Wurzelschnitt":
        "[Widerstand:Sg] of [Kehlnaht:a] per length, measured through the throat",
    "Zugfestigkeit des Schweissguts": "[Zugfestigkeit:Sg] of the [Naht:sg] metal",
    "Zwei Lochreihen nebeneinander: mehr Schrauben, aber steifer":
        "Two lines of holes side by side: more [Schraube:pl], but stiffer",
    "die Fuge liegt im glatten Schaft; das muss auf der Baustelle stimmen":
        "the [Schub:sg] plane lies in the plain shank; that must be true on site",
    "{blech}, in der Lochreihe": "{blech}, in the line of holes",
    "{blech}: Biegung in der Lochreihe": "{blech}: [Biegung:sg] in the line of holes",
    "{blech}: Scherfläche, ohne Abzug der Löcher":
        "{blech}: [Schub:sg] area, without deducting the holes",
    "{blech}: Zug in der Lochreihe": "{blech}: tension in the line of holes",
    (
        "{traeger} an {tragend}, {anschluss}: ein Fahnenblech mit {n} {n:Schraube|Schrauben} "
        "{schraube}, einschnittig."):
        (
            "{traeger} to {tragend}, {anschluss}: [Fahnenblech:a] with {n} {n:bolt|bolts} "
            "{schraube}, in single [Schub:sg]."),
}
