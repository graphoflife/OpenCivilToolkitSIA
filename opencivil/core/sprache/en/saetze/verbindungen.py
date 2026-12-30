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
    "{blech}: Widerstandsmoment ohne die Löcher":
        "{blech}: [Widerstandsmoment:sg] without the holes",
    "{blech}: beide Richtungen zusammen": "{blech}: both directions together",
    "{blech}: {riss}": "{blech}: {riss}",
    "Übereinander": "One above the other",
    "Üblich": "Usual",
    "Ab Oberkante": "From the top [Kante:sg]",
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
    "360 N/mm² für S235, 510 N/mm² für S355": "360 N/mm² for S235, 510 N/mm² for S355",
    (
        "Ab a/h = 0.7 braucht es keine Verstärkung gegen Querzug (nach Vorgabe, aus dem Anhang D.2"
        " geschlossen)."):
        (
            "From a/h = 0.7 no strengthening against [Querzug:sg] is needed (as specified, "
            "inferred from Annex D.2)."),
    "Ab dieser Dicke trägt das Mittelholz voll":
        "From this thickness on the middle [Holz:sg] carries fully",
    "Ab dieser Dicke trägt das Seitenholz voll":
        "From this thickness on the side [Holz:sg] carries fully",
    "Abstand der Reihen quer zur Faser": "Spacing of the rows perpendicular to the grain",
    "Abstände der Stabdübel": "Spacings of the [Stabdübel:pl]",
    (
        "Alle Kräfte hier gelten für das am stärksten belastete Blech: es bekommt {anteil:.0f} % "
        "der ganzen."):
        (
            "All forces here apply to the most heavily loaded [Blech:sg]: it takes {anteil:.0f} % "
            "of the total."),
    "Anteil an der Höhe": "Share of the depth",
    "Auf halber Höhe des Holzes": "At mid-depth of the [Holz:sg]",
    "Beiwerte und Durchmesser": "Factors and diameters",
    "Biegewiderstand des Restquerschnitts": "[Biegewiderstand:Sg] of the net [Querschnitt:sg]",
    "Bis zum Hirnholz": "To the [Hirnholz:sg]",
    "Breite des Holzes": "Width of the [Holz:sg]",
    "Breite eines Schlitzes": "Width of a slot",
    "Das Blech ist höher als das Holz und steht daraus vor.":
        "The [Blech:sg] is deeper than the [Holz:sg] and protrudes from it.",
    "Das Blech von {t:.0f} mm passt nicht in den Schlitz von {s:.0f} mm.":
        "The [Blech:sg] of {t:.0f} mm does not fit into the slot of {s:.0f} mm.",
    "Das Gelenk ist der Punkt, an dem V, N und M gelten":
        "The [Gelenk:sg] is the point at which V, N and M apply",
    "Das Holz neben dem Anschluss, auch sein Knicken und Kippen.":
        "The [Holz:sg] beside the connection, including its [Knicken:sg] and [Kippen:sg].",
    "Das Holz zwischen den Blechen ist doppelt so dick wie aussen":
        "The [Holz:sg] between the [Blech:pl] is twice as thick as outside",
    "Das Knicken der Bleche unter Druck.": "[Knicken:Sg] of the [Blech:pl] in compression.",
    "Das Seitenholz ist dick genug": "The side [Holz:sg] is thick enough",
    "Davon reisst das Holz auf": "Of this, the part that splits the [Holz:sg]",
    "Der Abstand {zeichen} im Blech ist zu klein: mindestens {ab:.0f} mm.":
        "The distance {zeichen} in the [Blech:sg] is too small: at least {ab:.0f} mm.",
    "Der Block hält hinten auf Zug, zwischen den Reihen":
        "The block holds at the back in tension, between the rows",
    "Des ganzen Anschlusses, mit der Holzfeuchte – für eine Feder im Balkensystem":
        (
            "Of the whole connection, with the moisture of the [Holz:sg] – for a spring in the "
            "[Balkensystem:sg]"),
    "Dicke des Mittelholzes": "Thickness of the middle [Holz:sg]",
    "Dicke des Seitenholzes": "Thickness of the side [Holz:sg]",
    "Dicke eines Schlitzblechs": "Thickness of [Schlitzblech:a]",
    (
        "Die Stabdübel sind gleich lang wie das Holz breit, das Holz ist vorgebohrt, und das Loch "
        "im Blech ist 1 mm grösser als der Stabdübel ({stelle})."):
        (
            "The [Stabdübel:pl] are as long as the [Holz:sg] is wide, the [Holz:sg] is predrilled,"
            " and the hole in the [Blech:sg] is 1 mm larger than the [Stabdübel:sg] ({stelle})."),
    "Die Verstärkung nimmt den Querzug allein auf.":
        "The strengthening alone takes the [Querzug:sg].",
    (
        "Die oberste Reihe ist zu nah am Rand des Holzes: {ist:.0f} mm, es braucht mindestens "
        "{ab:.0f} mm ({stelle})."):
        (
            "The top row is too close to the [Rand:sg] of the [Holz:sg]: {ist:.0f} mm, at least "
            "{ab:.0f} mm is needed ({stelle})."),
    (
        "Die unterste Reihe ist zu nah am Rand des Holzes: {ist:.0f} mm, es braucht mindestens "
        "{ab:.0f} mm ({stelle})."):
        (
            "The bottom row is too close to the [Rand:sg] of the [Holz:sg]: {ist:.0f} mm, at least"
            " {ab:.0f} mm is needed ({stelle})."),
    "Drei Bleche: sechs Scherfugen je Stabdübel":
        "Three [Blech:pl]: six [Schub:sg] planes per [Stabdübel:sg]",
    "Druck und Biegung zusammen": "Compression and [Biegung:sg] together",
    "Druckwiderstand des Restquerschnitts, ohne Knicken":
        "Compressive [Widerstand:sg] of the net [Querschnitt:sg], without [Knicken:sg]",
    "Dünner bricht nur das Holz": "If thinner, only the [Holz:sg] fails",
    "Eigene Teilung": "Own arrangement of the slots",
    "Ein Blech in der Mitte: das Übliche bis etwa 160 mm Holzbreite":
        "One [Blech:sg] in the middle: the usual choice up to about 160 mm [Holz:sg] width",
    "Ein Holz an Blechen aus Stahl": "[Holz:Sg] on steel [Blech:pl]",
    (
        "Ein bis vier Bleche in Schlitzen im Holz, mit Stabdübeln: für Zug, Druck, Querkraft und "
        "Moment"):
        (
            "One to four [Blech:pl] in slots in the [Holz:sg], with [Stabdübel:pl]: for tension, "
            "compression, [Querkraft:sg] and [Moment:sg]"),
    "Etwa Vollgewindeschrauben quer zur Faser, mit ihrem Widerstand vom Hersteller":
        (
            "For example [Vollgewindeschraube:pl] perpendicular to the grain, with their "
            "[Widerstand:sg] from the manufacturer"),
    "Frei, ab den Mindestabständen der Tabelle 20": "Free, from the minimum distances of Table 20",
    (
        "Für diese Teilung gibt die Norm keine Formel: das Mittelholz ist {v:.1f}-mal so dick wie "
        "das Seitenholz. Es braucht das 2- bis 2.8-Fache – oder überall mindestens {voll:.0f} mm."):
        (
            "The [Norm:sg] gives no formula for this arrangement: the middle [Holz:sg] is {v:.1f} "
            "times as thick as the side [Holz:sg]. It takes 2 to 2.8 times – or at least "
            "{voll:.0f} mm everywhere."),
    "Gelenk bis Hirnholz": "[Gelenk:Sg] to [Hirnholz:sg]",
    (
        "Gelenkig: ein Blech an Stütze oder Hauptträger geschweisst, der Steg des Trägers daran "
        "geschraubt"):
        (
            "Pinned: [Blech:a] welded to [Stütze:a] or main [Träger:sg], with the [Steg:sg] of the"
            " [Träger:sg] bolted to it"),
    "Gleichmässig": "Even",
    "Hilfswert je Fuge am Mittelholz": "Auxiliary value per joint at the middle [Holz:sg]",
    "Hilfswert je Fuge am Seitenholz": "Auxiliary value per joint at the side [Holz:sg]",
    "Hintereinander": "One behind the other",
    "Hintereinander, längs der Faser": "One behind the other, parallel to the grain",
    "Holz im Anschluss": "[Holz:Sg] in the connection",
    "Höhe des Holzes": "Depth of the [Holz:sg]",
    (
        "In einem Fachwerk, das mit Gelenken gerechnet ist, die Abminderung für die Biegung der "
        "Stäbe ({stelle})."):
        (
            "In [Fachwerk:a] calculated with [Gelenk:pl], the reduction for the [Biegung:sg] of "
            "the [Stab:pl] ({stelle})."),
    "Keine": "None",
    "Lochleibungsfestigkeit längs der Faser, vorgebohrt":
        "Embedment strength parallel to the grain, predrilled",
    "Längs der Faser": "Parallel to the grain",
    "Mehrere hintereinander tragen je weniger": "Several one behind the other each carry less",
    "Mit Verstärkung": "With strengthening",
    "Mit dem Abstand von der Oberkante des Holzes":
        "With the distance from the top [Kante:sg] of the [Holz:sg]",
    "Mit der Dicke t_1 des Seitenholzes": "With the thickness t_1 of the side [Holz:sg]",
    "Moment im Holz, um den Schwerpunkt des Restquerschnitts":
        "[Moment:Sg] in the [Holz:sg], about the [Schwerpunkt:sg] of the net [Querschnitt:sg]",
    "Nach Tabelle 20 der SIA 265, quer zur Faser 4 statt 3 Durchmesser":
        "According to Table 20 of SIA 265, perpendicular to the grain 4 instead of 3 diameters",
    "Neben den Schlitzen bleibt kein Holz: es ist {b:.0f} mm breit.":
        "No [Holz:sg] is left beside the slots: it is {b:.0f} mm wide.",
    "Nur das Holz selbst": "Only the [Holz:sg] itself",
    "Oder an seinen beiden Flanken auf Abscheren, bis zum Hirnholz":
        "Or on its two sides in [Schub:sg], up to the [Hirnholz:sg]",
    "Quer zur Faser": "Perpendicular to the grain",
    "Querzug gegen die Verstärkung": "[Querzug:Sg] against the strengthening",
    "Querzug im Holz": "[Querzug:Sg] in the [Holz:sg]",
    "Rand": "[Rand:Sg]",
    "Restquerschnitt, ohne Schlitze und Löcher": "Net [Querschnitt:sg], without slots and holes",
    "Schlitz": "Slot",
    "Schlitzbleche": "[Schlitzblech:Pl]",
    "Schnitt durch die Stabdübel": "[Schnitt:Sg] through the [Stabdübel:pl]",
    "Schräg zur Faser, geradlinig dazwischen": "Oblique to the grain, linear in between",
    "Schubwiderstand des Restquerschnitts":
        "[Schub:Sg] [Widerstand:sg] of the net [Querschnitt:sg]",
    "Seitenholz": "Side [Holz:sg]",
    "Stabdübel im Holz": "[Stabdübel:Pl] in the [Holz:sg]",
    "Stahl–Holz": "Steel–[Holz:sg]",
    "Stahl–Stahl": "Steel–steel",
    "Verstärkung": "Strengthening",
    "Verstärkung gegen Querzug nach: {quelle}.":
        "Strengthening against [Querzug:sg] according to: {quelle}.",
    "Vier Bleche: acht Scherfugen je Stabdübel":
        "Four [Blech:pl]: eight [Schub:sg] planes per [Stabdübel:sg]",
    "Vom Gelenk bis zum Hirnholz": "From the [Gelenk:sg] to the [Hirnholz:sg]",
    "Von der Oberkante des Holzes zur obersten Reihe":
        "From the top [Kante:sg] of the [Holz:sg] to the top row",
    "Widerstand der Verstärkung gegen Querzug, als Bemessungswert":
        "[Widerstand:Sg] of the strengthening against [Querzug:sg], as [Bemessungswert:a]",
    "Widerstand quer": "Transverse [Widerstand:sg]",
    "Widerstandsmoment des Restquerschnitts, an der weitesten Faser":
        "[Widerstandsmoment:Sg] of the net [Querschnitt:sg], at the outermost fibre",
    "Wie die Bleche auf der anderen Seite befestigt sind.":
        "How the [Blech:pl] are fixed on the other side.",
    "Winkel der Kraft zur Faser": "Inclination of the force to the grain",
    "Zugfestigkeit des Stabdübels": "[Zugfestigkeit:Sg] of the [Stabdübel:sg]",
    "Zugwiderstand des Restquerschnitts": "Tensile [Widerstand:sg] of the net [Querschnitt:sg]",
    "Zum Widerstand der Verstärkung fehlt noch, woher er kommt.":
        "For the [Widerstand:sg] of the strengthening, its source is still missing.",
    "Zwei Bleche: vier Scherfugen je Stabdübel":
        "Two [Blech:pl]: four [Schub:sg] planes per [Stabdübel:sg]",
    "Zwei Fugen aussen, die übrigen innen": "Two joints outside, the others inside",
    "Zwei Scherfugen": "Two [Schub:sg] planes",
    "bis zum Hirnholz; unter Zug mindestens 80 mm":
        "to the [Hirnholz:sg]; in tension at least 80 mm",
    "der Restquerschnitt unter N und M": "the net [Querschnitt:sg] under N and M",
    "der Restquerschnitt unter V": "the net [Querschnitt:sg] under V",
    (
        "die Normalkraft, Zug ist positiv. Unter Druck prüft die App das Knicken der Bleche nicht "
        "und sagt es"):
        (
            "the [Normalkraft:sg], tension is positive. In compression the app does not verify "
            "[Knicken:sg] of the [Blech:pl] and says so"),
    "die Querkraft, positiv, wenn sie mit dem Hebelarm z Zug unten macht":
        (
            "the [Querkraft:sg], positive if it causes tension at the bottom with the "
            "[Hebelarm:sg] z"),
    "ein Moment am Gelenk, positiv mit Zug unten; ohne biegesteifen Anschluss null":
        (
            "[Moment:a] at the [Gelenk:sg], positive with tension at the bottom; zero without a "
            "rigid connection"),
    "etwa Anprall oder Erdbeben: das Holz trägt mehr, η_t = 1.4":
        "for example collision or [Erdbeben:sg]: the [Holz:sg] carries more, η_t = 1.4",
    "feuchtes Holz trägt weniger: jeder Widerstand am Holz geht mit η_w":
        "moist [Holz:sg] carries less: every [Widerstand:sg] of the [Holz:sg] includes η_w",
    "geht über die ganze Höhe des Holzes, üblich 2 mm breiter als das Blech":
        "runs over the full depth of the [Holz:sg], usually 2 mm wider than the [Blech:sg]",
    (
        "gleichmässig bekommt jedes Blech gleich viel Holz. Weit daneben gibt die Norm keine "
        "Formel, und die App sagt es"):
        (
            "if even, every [Blech:sg] gets the same amount of [Holz:sg]. Far from that the "
            "[Norm:sg] gives no formula, and the app says so"),
    "je Kombination die Bemessungswerte am Gelenk":
        "per combination the [Bemessungswert:pl] at the [Gelenk:sg]",
    "jedes Blech gibt zwei Scherfugen mehr, macht aber das Holz dazwischen dünner":
        "every [Blech:sg] adds two [Schub:sg] planes, but makes the [Holz:sg] in between thinner",
    (
        "oben und unten ergibt er sich aus der Höhe des Holzes. Ohne Querkraft und Moment darf er "
        "kleiner sein"):
        (
            "at the top and bottom it follows from the depth of the [Holz:sg]. Without "
            "[Querkraft:sg] and [Moment:sg] it may be smaller"),
    "quer zur Faser, von Reihe zu Reihe": "perpendicular to the grain, from row to row",
    (
        "{holz}, {b:.0f} × {h:.0f} mm: {bleche} {bleche:Schlitzblech|Schlitzbleche} mit {n} "
        "Stabdübeln {duebel}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm: {bleche} {bleche:slotted-in plate|slotted-in plates} "
            "with {n} [Stabdübel:pl] {duebel}."),
    "Üblich 2 mm mehr als das Blech": "Usually 2 mm more than the [Blech:sg]",
    "⌀12 bis ⌀16 aus S235, das Holz ist vorgebohrt":
        "⌀12 to ⌀16 in S235, the [Holz:sg] is predrilled",
    (
        "Bis zum Hirnholz sind es nur {ist:.0f} mm: eine Scherfläche zählt erst ab {ab:.0f} mm "
        "({stelle}). Mehr Spalten oder ein grösserer Abstand a_3 helfen."):
        (
            "It is only {ist:.0f} mm to the [Hirnholz:sg]: a [Schub:sg] surface only counts from "
            "{ab:.0f} mm ({stelle}). More [Stabdübel:pl] one behind the other or a larger distance"
            " a_3 help."),
    "Von der vordersten Spalte bis zum Hirnholz":
        "From the foremost [Stabdübel:pl] to the [Hirnholz:sg]",
    "Zwei Stahlprofile": "Two steel [Profil:pl]",
    "mehrere in einer Reihe tragen je weniger, darum hilft eine Reihe mehr als eine Spalte mehr":
        (
            "several in one row each carry less, so one more row helps more than one more "
            "[Stabdübel:sg] in every row"),
    "Fussplatte|stahl": "[Fussplatte:Sg]",
    "Dicke der Fussplatte|stahl": "Thickness of the [Fussplatte:sg]",
    "Am Rand": "Near the [Rand:sg]",
    "Am Zylinder, aus dem Datenblatt; mindestens 20 N/mm²":
        "On the cylinder, from the data sheet; at least 20 N/mm²",
    "Ansicht, in der Richtung von V": "Elevation, in the direction of V",
    "Beton vor der Knagge": "[Beton:Sg] in front of the [Knagge:sg]",
    "Breite der Fussplatte, in der Richtung der Flansche":
        "Width of the [Fussplatte:sg], in the direction of the [Flansch:pl]",
    "Breite der Platte": "Width of the [Fussplatte:sg]",
    "Breite des Betons": "Width of the [Beton:sg]",
    "Breite des Betons unter der Stütze, in der Richtung der Flansche":
        "Width of the [Beton:sg] under the [Stütze:sg], in the direction of the [Flansch:pl]",
    (
        "Darunter eine Knagge aus {profil}, ihr Steg in der Richtung von V, aus dem Stahl der "
        "Platte."):
        (
            "Below it [Knagge:a] made of {profil}, its [Steg:sg] in the direction of V, in the "
            "steel of the [Fussplatte:sg]."),
    "Das Ende der Stütze ist eben gesägt und liegt auf: die Naht hält nur noch quer":
        (
            "The end of the [Stütze:sg] is sawn flat and rests on it: the [Naht:sg] only holds "
            "sideways"),
    (
        "Das Fundament selbst: Biegung, Durchstanzen und die Bewehrung gegen den Querzug unter der"
        " Platte."):
        (
            "The [Fundament:sg] itself: [Biegung:sg], [Durchstanzen:sg] and the [Bewehrung:sg] "
            "against the transverse tension under the [Fussplatte:sg]."),
    "Der Ausbruch der Betonkante vor der Knagge, und wie der Beton ihre Kraft weiter trägt.":
        (
            "The breakout of the [Beton:sg] [Kante:sg] in front of the [Knagge:sg], and how the "
            "[Beton:sg] carries its force further."),
    "Der Beton ist schmaler als die Fussplatte: {zeichen} muss mindestens {ab:.0f} mm sein.":
        (
            "The [Beton:sg] is narrower than the [Fussplatte:sg]: {zeichen} must be at least "
            "{ab:.0f} mm."),
    (
        "Der Druck geht über Kontakt in die Fussplatte: das Ende der Stütze liegt eben auf "
        "({stelle})."):
        (
            "The compression goes into the [Fussplatte:sg] by contact: the end of the [Stütze:sg] "
            "rests flat on it ({stelle})."),
    "Der Mörtel gehört dazu, zählt aber nicht": "The [Mörtel:sg] is included, but does not count",
    "Dicke der Kehlnaht rings um die Knagge":
        "Throat thickness of the [Kehlnaht:sg] all around the [Knagge:sg]",
    "Dicke der Kehlnaht rings um die Stütze":
        "Throat thickness of the [Kehlnaht:sg] all around the [Stütze:sg]",
    "Dicke der Mörtelfuge": "Thickness of the [Mörtel:sg] joint",
    "Dicke der Platte": "Thickness of the [Fussplatte:sg]",
    "Die Anker: sie halten den Fuss beim Montieren und zählen hier nicht.":
        "The anchor [Schraube:pl]: they hold the base during erection and do not count here.",
    (
        "Die Aussparung um die Knagge ist mit dem Mörtel vergossen, und der Beton nimmt ihre Kraft"
        " mit seiner Bewehrung auf ({stelle})."):
        (
            "The pocket around the [Knagge:sg] is filled with the [Mörtel:sg], and the [Beton:sg] "
            "takes its force with its [Bewehrung:sg] ({stelle})."),
    (
        "Die Fussplatte ist zu klein: {zeichen} muss für {profil} und ihre Naht mindestens "
        "{ab:.0f} mm sein."):
        (
            "The [Fussplatte:sg] is too small: {zeichen} must be at least {ab:.0f} mm for {profil}"
            " and its [Naht:sg]."),
    "Die Kehlnaht ringsum trägt den ganzen Druck":
        "The [Kehlnaht:sg] all around carries the whole compression",
    "Die Knagge geht durch den ganzen Beton: l_K muss weniger als {bis:.0f} mm sein.":
        "The [Knagge:sg] goes through the whole [Beton:sg]: l_K must be less than {bis:.0f} mm.",
    "Die Knagge steckt ganz im Mörtel: l_K muss mehr als {ab:.0f} mm sein.":
        "The [Knagge:sg] lies entirely in the [Mörtel:sg]: l_K must be more than {ab:.0f} mm.",
    "Die Knagge {profil} hat mit ihrer Naht unter der Fussplatte keinen Platz.":
        "The [Knagge:sg] {profil} with its [Naht:sg] does not fit under the [Fussplatte:sg].",
    "Die Platte reibt auf dem Mörtel: es zählt nur der Druck, der gleichzeitig wirkt":
        (
            "The [Fussplatte:sg] rubs on the [Mörtel:sg]: only the compression acting at the same "
            "time counts"),
    "Die Stütze biegt sich um ihre schwache Achse, etwa in einem Verband":
        "The [Stütze:sg] bends about its weak [Achse:sg], for example in a bracing",
    "Die Stütze biegt sich um ihre starke Achse":
        "The [Stütze:sg] bends about its strong [Achse:sg]",
    "Die Stütze selbst, auch ihr Knicken.": "The [Stütze:sg] itself, including its [Knicken:sg].",
    "Druck gegen Widerstand": "Compression against [Widerstand:sg]",
    "Druck unter der Fussplatte": "Compression under the [Fussplatte:sg]",
    "Druckfestigkeit des Mörtels, charakteristisch":
        "[Druckfestigkeit:Sg] of the [Mörtel:sg], characteristic",
    "Druckfestigkeit des Mörtels, gerechnet wie Beton":
        "[Druckfestigkeit:Sg] of the [Mörtel:sg], calculated like [Beton:sg]",
    "Durch Reibung.": "By friction.",
    "Ein Bauteil aus Stahl auf oder an Beton": "A steel element on or against [Beton:sg]",
    "Ein Stück I-Profil unter der Platte drückt gegen den Beton und hält V allein":
        (
            "A piece of I [Profil:sg] under the [Fussplatte:sg] presses against the [Beton:sg] and"
            " holds V alone"),
    "Eine Mörtelfuge soll höchstens 15 % ihrer Breite dick sein, hier {bis:.0f} mm ({stelle}).":
        (
            "A [Mörtel:sg] joint should be at most 15 % of its width thick, here {bis:.0f} mm "
            "({stelle})."),
    "Flansche der Knagge": "[Flansch:Pl] of the [Knagge:sg]",
    "Fläche der Fussplatte": "Area of the [Fussplatte:sg]",
    "Fläche, die drückt": "Area in compression",
    "Für Stahl auf Mörtel nennen SIA 262 und SIA 263 keinen Wert":
        "For steel on [Mörtel:sg], SIA 262 and SIA 263 give no value",
    "Gelenkig: eine Fussplatte auf Mörtel, die Querkraft durch Reibung oder über eine Knagge":
        (
            "Pinned: [Fussplatte:a] on [Mörtel:sg], the [Querkraft:sg] by friction or through "
            "[Knagge:a]"),
    "Grundriss, mit der Fläche, die drückt": "[Grundriss:Sg], with the area in compression",
    "Hebelarm bis zur Mitte des Drucks vor der Knagge":
        "[Hebelarm:Sg] to the centre of the pressure in front of the [Knagge:sg]",
    "Höchstens 15 % der kleineren Seite der Platte":
        "At most 15 % of the smaller side of the [Fussplatte:sg]",
    "Höhe des Betons": "Depth of the [Beton:sg]",
    "Höhe des Betons unter der Stütze": "Depth of the [Beton:sg] under the [Stütze:sg]",
    "In der Richtung der Flansche": "In the direction of the [Flansch:pl]",
    "In der Richtung der Flansche, die Stütze in der Mitte":
        "In the direction of the [Flansch:pl], the [Stütze:sg] in the centre",
    "In der Richtung des Stegs": "In the direction of the [Steg:sg]",
    "In der Richtung des Stegs, die Stütze in der Mitte":
        "In the direction of the [Steg:sg], the [Stütze:sg] in the centre",
    "Je dicker, desto weiter drückt sie neben Flansch und Steg":
        "The thicker, the further it presses beside [Flansch:sg] and [Steg:sg]",
    "Kehlnähte am Fuss": "[Kehlnaht:Pl] at the base",
    "Knagge": "[Knagge:Sg]",
    "Knagge: Kraft je Länge am Steg, aus V":
        "[Knagge:Sg]: force per length at the [Steg:sg], from V",
    "Knagge: Kraft je Länge an einem Flansch, aus dem Moment":
        "[Knagge:Sg]: force per length at one [Flansch:sg], from the [Moment:sg]",
    "Länge der Fussplatte, in der Richtung des Stegs":
        "Length of the [Fussplatte:sg], in the direction of the [Steg:sg]",
    "Länge der Knagge": "Length of the [Knagge:sg]",
    "Länge der Knagge ab der Fussplatte": "Length of the [Knagge:sg] from the [Fussplatte:sg]",
    "Länge der Platte": "Length of the [Fussplatte:sg]",
    "Länge des Betons": "Length of the [Beton:sg]",
    "Länge des Betons unter der Stütze, in der Richtung des Stegs":
        "Length of the [Beton:sg] under the [Stütze:sg], in the direction of the [Steg:sg]",
    "Längs der Flansche": "Along the [Flansch:pl]",
    "Längs des Stegs": "Along the [Steg:sg]",
    "M aus der Knagge [kNm]": "M from the [Knagge:sg] [kNm]",
    "Moment in der Knagge an der Fussplatte":
        "[Moment:Sg] in the [Knagge:sg] at the [Fussplatte:sg]",
    "Moment, das ihre Flansche tragen": "[Moment:Sg] carried by its [Flansch:pl]",
    "Mörtel": "[Mörtel:Sg]",
    "Mörtel und Beton": "[Mörtel:Sg] and [Beton:sg]",
    "Mörtelfestigkeit": "[Mörtel:Sg] strength",
    "Mörtelfuge": "[Mörtel:Sg] joint",
    "Naht am Flansch der Knagge": "[Naht:Sg] at the [Flansch:sg] of the [Knagge:sg]",
    "Naht am Steg der Knagge": "[Naht:Sg] at the [Steg:sg] of the [Knagge:sg]",
    "Naht an der Stütze": "[Naht:Sg] at the [Stütze:sg]",
    "Naht der Knagge": "[Naht:Sg] of the [Knagge:sg]",
    "Naht in der Richtung von V: an beiden Flanschen":
        "[Naht:Sg] in the direction of V: at both [Flansch:pl]",
    "Naht in der Richtung von V: beidseits des Stegs":
        "[Naht:Sg] in the direction of V: on both sides of the [Steg:sg]",
    "Naht rings um die Stütze": "[Naht:Sg] all around the [Stütze:sg]",
    "Normalkraft je Länge, auf die Naht ringsum":
        "[Normalkraft:Sg] per length, on the [Naht:sg] all around",
    "Ohne Druck gibt es keine Reibung: V braucht eine Knagge.":
        "Without compression there is no friction: V needs [Knagge:a].",
    "Querkraft am Fuss": "[Querkraft:Sg] at the base",
    "Querkraft gegen Druck vor der Knagge":
        "[Querkraft:Sg] against the pressure in front of the [Knagge:sg]",
    "Querkraft gegen Reibung": "[Querkraft:Sg] against friction",
    "Querkraft je Länge, auf die Nähte in ihrer Richtung":
        "[Querkraft:Sg] per length, on the [Naht:pl] in its direction",
    "Querkraft, die ihr Steg trägt": "[Querkraft:Sg] carried by its [Steg:sg]",
    "Reibbeiwert": "Friction coefficient",
    "Reibbeiwert zwischen Fussplatte und Mörtel":
        "Friction coefficient between [Fussplatte:sg] and [Mörtel:sg]",
    "Reibung": "Friction",
    "Reibung unter der Fussplatte, mit dem Druck dieser Kombination":
        "Friction under the [Fussplatte:sg], with the compression of this combination",
    "Rings um die Stütze": "All around the [Stütze:sg]",
    "So weit neben Flansch und Steg drückt die Platte, elastisch":
        "How far beside [Flansch:sg] and [Steg:sg] the [Fussplatte:sg] presses, elastically",
    "So weit neben dem Steg drückt der Flansch der Knagge, elastisch":
        "How far beside the [Steg:sg] the [Flansch:sg] of the [Knagge:sg] presses, elastically",
    "Stahl–Beton": "Steel–[Beton:sg]",
    "Steg der Knagge": "[Steg:Sg] of the [Knagge:sg]",
    "Streifen am Rand, der nicht drückt: der Rest hat dort seinen Schwerpunkt":
        (
            "Strip at the [Rand:sg] that does not press: the remainder has its [Schwerpunkt:sg] "
            "there"),
    "Streifen unter dem Steg, Breite": "Strip under the [Steg:sg], width",
    "Streifen unter dem Steg, Länge zwischen den Flanschstreifen":
        "Strip under the [Steg:sg], length between the strips of the [Flansch:pl]",
    "Streifen unter einem Flansch, Länge": "Strip under one [Flansch:sg], length",
    "Streifen unter einem Flansch, Tiefe": "Strip under one [Flansch:sg], depth",
    "Tiefe der Knagge im Beton, ohne den Mörtel":
        "Depth of the [Knagge:sg] in the [Beton:sg], without the [Mörtel:sg]",
    "Unter Flanschen und Steg der Stütze.":
        "Under the [Flansch:pl] and [Steg:sg] of the [Stütze:sg].",
    "Was die Naht quer zur Stütze mindestens hält":
        "What the [Naht:sg] must at least hold across the [Stütze:sg]",
    "Was die wirksame Fläche trägt": "What the effective area carries",
    "Was unter der Platte drücken darf: Beton oder Mörtel":
        "Permitted pressure under the [Fussplatte:sg]: [Beton:sg] or [Mörtel:sg]",
    "Was vor der Knagge drücken darf: Beton oder Verguss, ohne Erhöhung":
        "Permitted pressure in front of the [Knagge:sg]: [Beton:sg] or grout, without increase",
    "Wie die Knagge die Fussplatte biegt.": "How the [Knagge:sg] bends the [Fussplatte:sg].",
    "Wie weit der Druck neben die Mitte rückt": "How far the compression moves off the centre",
    "Wirksame Breite der Knagge": "Effective width of the [Knagge:sg]",
    (
        "das Ende der Stütze muss eben aufliegen; die Naht hält dann V, mindestens aber 2.5 % des "
        "Drucks quer dazu"):
        (
            "the end of the [Stütze:sg] must rest flat; the [Naht:sg] then holds V, but at least "
            "2.5 % of the compression across it"),
    (
        "der Beton unter der Stütze. Ist er grösser als die Platte, trägt er unter ihr mehr als "
        "f_cd, höchstens dreimal so viel"):
        (
            "the [Beton:sg] under the [Stütze:sg]. If it is larger than the [Fussplatte:sg], it "
            "carries more than f_cd below it, at most three times as much"),
    "die Kehlnaht trägt den ganzen Druck": "the [Kehlnaht:sg] carries the whole compression",
    (
        "die Knagge gibt V tiefer ab, als es ankommt. Der Druck rückt darum ein wenig neben die "
        "Mitte; ist er zu klein dafür, braucht es Anker"):
        (
            "the [Knagge:sg] releases V lower down than it arrives. The compression therefore "
            "moves a little off the centre; if it is too small for that, anchor [Schraube:pl] are "
            "needed"),
    (
        "eine dünne Platte biegt sich neben Flansch und Steg weg und drückt dort nicht: je dicker,"
        " desto grösser die Fläche, die trägt"):
        (
            "a thin [Fussplatte:sg] bends away beside [Flansch:sg] and [Steg:sg] and does not "
            "press there: the thicker, the larger the area that carries"),
    "er zählt mit 60 % seiner Festigkeit und ist oft schwächer als der Beton darunter":
        "it counts with 60 % of its strength and is often weaker than the [Beton:sg] below",
    "je Kombination die Bemessungswerte an der Unterkante der Fussplatte":
        "per combination the [Bemessungswert:pl] at the underside of the [Fussplatte:sg]",
    "sie hält V allein, die Reibung zählt nicht dazu. Ihr Steg liegt in der Richtung von V":
        (
            "it holds V alone, friction does not count in addition. Its [Steg:sg] lies in the "
            "direction of V"),
    (
        "sie zählt nur mit dem Druck derselben Kombination: es braucht auch eine mit dem kleinsten"
        " N, das mit V zusammen wirkt"):
        (
            "it counts only with the compression of the same combination: one with the smallest N "
            "acting together with V is needed too"),
    (
        "steht die Stütze nicht in der Mitte, zählt je Richtung der doppelte Abstand von ihrer "
        "Achse zum näheren Rand"):
        (
            "if the [Stütze:sg] is not in the centre, twice the distance from its [Achse:sg] to "
            "the nearer [Rand:sg] counts in each direction"),
    (
        "{stuetze} auf einer Fussplatte {h_p:.0f} × {b_p:.0f} × {t:.0f} mm, auf {t_m:.0f} mm "
        "Mörtel. N und V gelten an der Unterkante der Platte."):
        (
            "{stuetze} on [Fussplatte:a] {h_p:.0f} × {b_p:.0f} × {t:.0f} mm, on {t_m:.0f} mm of "
            "[Mörtel:sg]. N and V apply at the underside of the [Fussplatte:sg]."),
    "Über Kontakt": "By contact",
    "Über die Naht": "Through the [Naht:sg]",
    "Abstand der Schrauben längs des Stabs": "Spacing of the [Schraube:pl] along the [Stab:sg]",
    "Abstand der Schrauben von der Schwerachse":
        "Distance of the [Schraube:pl] from the [Schwerachse:sg]",
    (
        "An der Naht teilt sich N nach dem Winkel α: N · sin α quer zu ihr, N · cos α längs. Liegt"
        " ihre Mitte neben der Systemlinie, kommt das Moment N · sin α · e_N dazu."):
        (
            "At the [Naht:sg], N splits according to the angle α: N · sin α across it, N · cos α "
            "along it. If its centre lies beside the [Systemlinie:sg], the [Moment:sg] N · sin α ·"
            " e_N is added."),
    "Anteil längs des Stabs, aus N und M": "Component along the [Stab:sg], from N and M",
    "Anteil quer zum Stab, aus V und M": "Component across the [Stab:sg], from V and M",
    "Auf den Schrauben": "On the [Schraube:pl]",
    "Auf der Schwerachse": "On the [Schwerachse:sg]",
    "Breite am Ende": "Width at the end",
    "Breite des Blechs an seinem Ende, quer zum Stab":
        "Width of the [Blech:sg] at its end, across the [Stab:sg]",
    "Breite des Flachstahls": "Width of the flat bar",
    "Breite, die im Knotenblech an der hintersten Schraube trägt":
        "Width that carries in the [Knotenblech:sg] at the rearmost [Schraube:sg]",
    "Das Knicken des Stabs.": "The [Knicken:sg] of the [Stab:sg].",
    "Der Gurt oder die Stütze an der Naht.": "The chord or the [Stütze:sg] at the [Naht:sg].",
    "Der kürzere": "The shorter one",
    "Der kürzere Schenkel liegt am Blech": "The shorter leg lies against the [Blech:sg]",
    "Der längere": "The longer one",
    "Der längere Schenkel liegt am Blech": "The longer leg lies against the [Blech:sg]",
    "Dicke des Flachstahls": "Thickness of the flat bar",
    "Dicke des Knotenblechs": "Thickness of the [Knotenblech:sg]",
    "Die Biegung des Stabs, weil seine Schrauben neben der Schwerachse sitzen.":
        (
            "The [Biegung:sg] of the [Stab:sg], because its [Schraube:pl] sit beside the "
            "[Schwerachse:sg]."),
    (
        "Die Kraft des Stabs liegt auf den Schrauben. Das Moment aus ihrem Abstand zur Schwerachse"
        " gehört in den Nachweis des Stabs."):
        (
            "The force of the [Stab:sg] lies on the [Schraube:pl]. The [Moment:sg] from their "
            "distance to the [Schwerachse:sg] belongs in the [Nachweis:sg] of the [Stab:sg]."),
    (
        "Die Kraft des Stabs liegt auf seiner Schwerachse. Die Schrauben sitzen daneben und tragen"
        " dazu das Moment N · e_r."):
        (
            "The force of the [Stab:sg] lies on its [Schwerachse:sg]. The [Schraube:pl] sit beside"
            " it and also carry the [Moment:sg] N · e_r."),
    (
        "Die Schrauben klemmen {dicke:.0f} mm, mehr als fünfmal ihren Durchmesser: dann braucht es"
        " vorgespannte hochfeste ({stelle})."):
        (
            "The [Schraube:pl] clamp {dicke:.0f} mm, more than five times their diameter: "
            "preloaded high-strength ones are then needed ({stelle})."),
    (
        "Die Schrauben sitzen auf der Ausrundung des Winkels: das Wurzelmass w muss mindestens "
        "{ab:.0f} mm sein."):
        (
            "The [Schraube:pl] sit on the root radius of the [Winkelprofil:sg]: the gauge w must "
            "be at least {ab:.0f} mm."),
    "Die Schrauben sitzen in der Mitte": "The [Schraube:pl] sit in the middle",
    (
        "Die Schrauben tragen dazu das Moment aus ihrem Abstand zur Schwerachse, auf der sicheren "
        "Seite"):
        (
            "The [Schraube:pl] also carry the [Moment:sg] from their distance to the "
            "[Schwerachse:sg], on the safe side"),
    "Die Schrauben tragen nur N; das Moment trägt der Stab, in seinem eigenen Nachweis":
        (
            "The [Schraube:pl] only carry N; the [Stab:sg] carries the [Moment:sg], in its own "
            "[Nachweis:sg]"),
    "Ein Schenkel liegt am Knotenblech": "One leg lies against the [Knotenblech:sg]",
    (
        "Ein Winkel oder Flachstahl eines Verbands, mit einer Reihe Schrauben an einem "
        "angeschweissten Blech: für Zug und Druck"):
        (
            "[Winkelprofil:A] or a flat bar of a bracing, with one row of [Schraube:pl] on a "
            "welded [Blech:sg]: for tension and compression"),
    "Ende des Stabs": "End of the [Stab:sg]",
    (
        "Im Knotenblech bleibt neben der hintersten Schraube nichts, das trägt: mehr Schrauben "
        "oder ein grösserer Abstand p_1 helfen."):
        (
            "In the [Knotenblech:sg], nothing that carries remains beside the rearmost "
            "[Schraube:sg]: more [Schraube:pl] or a larger spacing p_1 help."),
    "Knotenblech": "[Knotenblech:Sg]",
    "Knotenblech und Naht": "[Knotenblech:Sg] and [Naht:sg]",
    "Länge der Naht": "Length of the [Naht:sg]",
    "Längs der Naht [kN]": "Along the [Naht:sg] [kN]",
    "Naht bis Stab": "[Naht:Sg] to [Stab:sg]",
    (
        "Naht und Blech passen so nicht zusammen: das Blech muss neben dem Stab von der Naht bis "
        "zu seinem Ende reichen."):
        (
            "The [Naht:sg] and the [Blech:sg] do not fit together like this: beside the [Stab:sg],"
            " the [Blech:sg] must reach from the [Naht:sg] to its end."),
    "Neben der Ausrundung muss der Schlüssel Platz haben":
        "The spanner needs room beside the root radius",
    "Null, wo die Systemlinie die Mitte der Naht trifft; positiv zum Stab hin":
        (
            "Zero where the [Systemlinie:sg] meets the middle of the [Naht:sg]; positive towards "
            "the [Stab:sg]"),
    "Nur für Zug: unter Druck knickt er früh":
        "For tension only: under compression it buckles early",
    "Ob neben der Ausrundung des Winkels Platz für den Schlüssel ist.":
        "Whether there is room for the spanner beside the root radius of the [Winkelprofil:sg].",
    "Quer zur Naht [kN]": "Across the [Naht:sg] [kN]",
    "Riss durch die hinterste Schraube": "Tear through the rearmost [Schraube:sg]",
    "Riss durch die vorderste Schraube": "Tear through the foremost [Schraube:sg]",
    "Schraubenreihe": "Row of [Schraube:pl]",
    "Stahl an der Naht": "Steel at the [Naht:sg]",
    "Systemlinie": "[Systemlinie:Sg]",
    "Versatz der Naht": "Offset of the [Naht:sg]",
    "Vom Rücken des Winkels zu den Schrauben":
        "From the heel of the [Winkelprofil:sg] to the [Schraube:pl]",
    "Vom Rücken des Winkels zu seiner Schwerachse":
        "From the heel of the [Winkelprofil:sg] to its [Schwerachse:sg]",
    "Von der Naht zum Ende des Stabs, auf der Systemlinie":
        "From the [Naht:sg] to the end of the [Stab:sg], on the [Systemlinie:sg]",
    "Von der Systemlinie zur Mitte der Naht, längs der Naht":
        "From the [Systemlinie:sg] to the middle of the [Naht:sg], along the [Naht:sg]",
    "Winkel zur Naht": "Angle to the [Naht:sg]",
    "Winkel zwischen Stab und Naht": "Angle between [Stab:sg] and [Naht:sg]",
    "Winkel|stahlprofil": "[Winkelprofil:Sg]",
    "Wurzelmass": "Gauge",
    "Zwei Stäbe": "Two [Stab:pl]",
    "an der Naht": "at the [Naht:sg]",
    (
        "der Gurt oder die Stütze, an die das Blech geschweisst ist. Das Bauteil selbst prüft die "
        "App nicht"):
        (
            "the chord or the [Stütze:sg] to which the [Blech:sg] is welded. The app does not "
            "check that [Bauteil:sg] itself"),
    (
        "der Winkel zwischen Stab und Naht, und auf der Systemlinie der Abstand von der Naht bis "
        "zum Stab"):
        (
            "the angle between [Stab:sg] and [Naht:sg], and on the [Systemlinie:sg] the distance "
            "from the [Naht:sg] to the [Stab:sg]"),
    "der volle Querschnitt fliesst": "the full [Querschnitt:sg] yields",
    (
        "die Linie des Stabs im Fachwerk. Auf der Schwerachse bekommen die Schrauben ein Moment "
        "dazu, weil sie daneben sitzen: das ist die sichere Seite. Auf den Schrauben bekommt es "
        "der Stab"):
        (
            "the line of the [Stab:sg] in the [Fachwerk:sg]. On the [Schwerachse:sg], the "
            "[Schraube:pl] get [Moment:a] as well, because they sit beside it: that is the safe "
            "side. On the [Schraube:pl], the [Stab:sg] gets it"),
    "ein Block reisst aus dem Schenkel": "a block tears out of the leg",
    "im Streifen hinter den Schrauben": "in the strip behind the [Schraube:pl]",
    "liegt die Mitte der Naht neben der Systemlinie, bekommt die Naht ein Moment":
        (
            "if the middle of the [Naht:sg] lies beside the [Systemlinie:sg], the [Naht:sg] gets "
            "[Moment:a]"),
    (
        "mindestens zwei, damit sich der Stab nicht dreht. Mehr Schrauben machen auch den Streifen"
        " breiter, der im Blech trägt"):
        (
            "at least two, so that the [Stab:sg] does not rotate. More [Schraube:pl] also widen "
            "the strip that carries in the [Blech:sg]"),
    "vom Ende des Stabs zur ersten Schraube":
        "from the end of the [Stab:sg] to the first [Schraube:sg]",
    (
        "vom Rücken des Winkels zu den Schrauben; sie sitzen weit genug neben der Ausrundung, dass"
        " der Schlüssel Platz hat"):
        (
            "from the heel of the [Winkelprofil:sg] to the [Schraube:pl]; they sit far enough "
            "beside the root radius to leave room for the spanner"),
    "von Schraube zu Schraube, längs des Stabs":
        "from [Schraube:sg] to [Schraube:sg], along the [Stab:sg]",
    "von der letzten Schraube zum Ende des Blechs":
        "from the last [Schraube:sg] to the end of the [Blech:sg]",
    "{blech}: Kraft in einem von {anzahl}": "{blech}: force in one of {anzahl}",
    "{blech}: Lochleibung längs des Stabs": "{blech}: [Lochleibung:sg] along the [Stab:sg]",
    "{blech}: Lochleibung quer zum Stab": "{blech}: [Lochleibung:sg] across the [Stab:sg]",
    "Auf einer Seite des Blechs: jede Schraube schert einmal ab":
        "On one side of the [Blech:sg]: each [Schraube:sg] is in single [Schub:sg]",
    "Beidseits des Blechs: jede Schraube schert zweimal ab":
        "On both sides of the [Blech:sg]: each [Schraube:sg] is in double [Schub:sg]",
    "Der Stab stösst mit einer Ecke an die Naht: g muss mindestens {ab:.0f} mm sein.":
        "[Ecke:A] of the [Stab:sg] runs into the [Naht:sg]: g must be at least {ab:.0f} mm.",
    (
        "Eine Schraube liegt nur {ist:.0f} mm vom Rand des Knotenblechs, mindestens sind es "
        "{ab:.0f} mm ({stelle}). Ein breiteres Blech oder eine längere Naht hilft."):
        (
            "[Schraube:A] lies only {ist:.0f} mm from the [Rand:sg] of the [Knotenblech:sg]; the "
            "minimum is {ab:.0f} mm ({stelle}). A wider [Blech:sg] or a longer [Naht:sg] helps."),
    (
        "Im Knotenblech breitet sich die Kraft ab der vordersten Schraube unter 30° aus, höchstens"
        " bis zum näheren Rand; c ist der Abstand bis dorthin."):
        (
            "In the [Knotenblech:sg], the force spreads at 30° from the foremost [Schraube:sg], at"
            " most to the nearer [Rand:sg]; c is the distance to it."),
    "Kraft je Scherfuge": "Force per [Schub:sg] plane",
    "M16 bis M24 in 8.8, das Gewinde in der Scherfuge, in einer Reihe längs des Stabs":
        "M16 to M24 in 8.8, the thread in the [Schub:sg] plane, in one row along the [Stab:sg]",
    "Randabstand zum Ende des Stabs": "[Rand:Sg] distance to the end of the [Stab:sg]",
    "Schnitt durch die Schrauben": "[Schnitt:Sg] through the [Schraube:pl]",
    (
        "beidseits des Blechs: die Schrauben scheren zweimal ab, und nichts sitzt neben der Mitte "
        "des Blechs"):
        (
            "on both sides of the [Blech:sg]: the [Schraube:pl] are in double [Schub:sg], and "
            "nothing sits beside the middle of the [Blech:sg]"),
    "je Kombination die Bemessungswerte der Kraft im Stab":
        "for each combination, the [Bemessungswert:pl] of the force in the [Stab:sg]",
    (
        "so breit ist das Blech an seinem Ende, und so lang die Naht; dazwischen sind die Ränder "
        "gerade"):
        (
            "the width of the [Blech:sg] at its end, and the length of the [Naht:sg]; the "
            "[Rand:pl] between them are straight"),
    (
        "{stab} an einem Knotenblech von {t:.0f} mm, mit {n} Schrauben {schraube} hintereinander, "
        "einschnittig."):
        (
            "{stab} on [Knotenblech:a] of {t:.0f} mm, with {n} [Schraube:pl] {schraube} in a row, "
            "in single [Schub:sg]."),
    (
        "{stab} beidseits eines Knotenblechs von {t:.0f} mm, mit {n} Schrauben {schraube} "
        "hintereinander, zweischnittig."):
        (
            "{stab} on both sides of [Knotenblech:a] of {t:.0f} mm, with {n} [Schraube:pl] "
            "{schraube} in a row, in double [Schub:sg]."),
    "Abstand der beiden Spalten, quer zum Steg":
        "Spacing of the two vertical lines of [Schraube:pl], across the [Steg:sg]",
    "Beidseits des Stegs, über die ganze Höhe der Platte":
        "On both sides of the [Steg:sg], over the full height of the [Stirnplatte:sg]",
    (
        "Der {traeger} passt mit seiner Platte nicht zwischen die Flansche des {profil}: dort sind"
        " {platz:.0f} mm frei, er braucht {breit:.0f} mm."):
        (
            "The {traeger} with its [Stirnplatte:sg] does not fit between the [Flansch:pl] of the "
            "{profil}: {platz:.0f} mm are free there, it needs {breit:.0f} mm."),
    "Dicke der Kehlnaht, auf jeder Seite des Stegs":
        "Throat thickness of the [Kehlnaht:sg], on each side of the [Steg:sg]",
    "Dicke der Stirnplatte": "Thickness of the [Stirnplatte:sg]",
    "Die Muttern haben neben dem Steg keinen Platz: w muss mindestens {ab:.0f} mm sein.":
        "The nuts have no room beside the [Steg:sg]: w must be at least {ab:.0f} mm.",
    (
        "Die Naht ist schwächer als der Steg: erst ab a = {voll:.1f} mm fliesst der Steg vor ihr. "
        "Verdreht sich der Träger stark, reisst sie zuerst."):
        (
            "The [Naht:sg] is weaker than the [Steg:sg]: only from a = {voll:.1f} mm does the "
            "[Steg:sg] yield before it. If the [Träger:sg] rotates strongly, the [Naht:sg] tears "
            "first."),
    (
        "Die Platte ist dicker als der halbe Durchmesser der Schrauben: sie biegt sich wenig, und "
        "der Anschluss spannt den Träger etwas ein. Bis {bis:.0f} mm bleibt er weich."):
        (
            "The [Stirnplatte:sg] is thicker than half the diameter of the [Schraube:pl]: it bends"
            " little, and the connection restrains the [Träger:sg] somewhat. Up to {bis:.0f} mm it"
            " stays flexible."),
    (
        "Die Platte ist nur am Steg geschweisst und biegt sich, wenn sich der Träger verdreht: das"
        " Gelenk liegt an ihr. V verteilt sich gleichmässig auf alle Schrauben."):
        (
            "The [Stirnplatte:sg] is welded only to the [Steg:sg] and bends when the [Träger:sg] "
            "rotates: the [Gelenk:sg] lies at it. V is distributed evenly over all [Schraube:pl]."),
    (
        "Die Platte sitzt {versatz:.0f} mm neben der Achse des Trägers: eine Normalkraft bringt "
        "dazu das Moment N · {versatz:.0f} mm in Steg und Naht."):
        (
            "The [Stirnplatte:sg] sits {versatz:.0f} mm off the [Achse:sg] of the [Träger:sg]: "
            "[Normalkraft:a] therefore adds the [Moment:sg] N · {versatz:.0f} mm in the [Steg:sg] "
            "and the [Naht:sg]."),
    "Dünn genug, dass sie sich biegt und der Träger sich verdrehen kann: 8 bis 12 mm sind üblich":
        "Thin enough to bend so that the [Träger:sg] can rotate: 8 to 12 mm are usual",
    "Höhe der Platte": "Height of the [Stirnplatte:sg]",
    (
        "Im Flansch des {profil} bleiben neben den Schrauben {rand:.0f} mm bis zum Rand, nötig "
        "sind {ab:.0f} mm ({stelle})."):
        (
            "In the [Flansch:sg] of the {profil}, {rand:.0f} mm remain beside the [Schraube:pl] up"
            " to the [Rand:sg]; {ab:.0f} mm are needed ({stelle})."),
    (
        "Jede Hälfte der Platte trägt V/2 vom Steg zu ihren Schrauben, mit dem Moment V/2 · b_a in"
        " ihrer Ebene."):
        (
            "Each half of the [Stirnplatte:sg] carries V/2 from the [Steg:sg] to its "
            "[Schraube:pl], with the [Moment:sg] V/2 · b_a in its plane."),
    "Kippen des Trägers: die Platte hält ihn nur, wo sie sitzt.":
        "[Kippen:Sg] of the [Träger:sg]: the [Stirnplatte:sg] holds it only where it sits.",
    "M in der Platte [kNm]": "M in the [Stirnplatte:sg] [kNm]",
    "M16 bis M24 in 8.8, das Gewinde in der Scherfuge, beidseits des Stegs gleich viele":
        (
            "M16 to M24 in 8.8, with the thread in the [Schub:sg] plane, the same number on both "
            "sides of the [Steg:sg]"),
    "Platte und Naht": "[Stirnplatte:Sg] and [Naht:sg]",
    "Rand seitlich": "Side [Rand:sg]",
    "Randabstand in der Platte oben und unten":
        "[Rand:Sg] distance in the [Stirnplatte:sg] at the top and bottom",
    "Randabstand in der Platte zur Seite": "[Rand:Sg] distance in the [Stirnplatte:sg] to the side",
    "Schrauben übereinander, je Seite des Stegs":
        "[Schraube:Pl] one above the other, per side of the [Steg:sg]",
    "Schub durch beide Lochreihen": "[Schub:Sg] through both lines of holes",
    "So weit, dass Schraube und Schlüssel neben Steg, Naht und Ausrundung Platz haben":
        (
            "Far enough apart that [Schraube:sg] and wrench have room beside [Steg:sg], [Naht:sg] "
            "and root fillet"),
    "Steg des Hauptträgers": "[Steg:Sg] of the main [Träger:sg]",
    "Stirnplatte": "[Stirnplatte:Sg]",
    "Vom Steg zu den Schrauben einer Seite": "From the [Steg:sg] to the [Schraube:pl] on one side",
    "Von der Oberkante des Trägers zur Platte":
        "From the top [Kante:sg] of the [Träger:sg] to the [Stirnplatte:sg]",
    "beidseits reisst ein Block aus, unter V": "a block tears out on both sides, under V",
    "die Dicke der Naht, nicht ihre Schenkellänge; sie liegt auf beiden Seiten des Stegs":
        (
            "the throat thickness of the [Naht:sg], not its leg length; it lies on both sides of "
            "the [Steg:sg]"),
    (
        "die Platte ist so hoch, wie die Schrauben mit ihren Randabständen es brauchen, und lässt "
        "die Flansche frei"):
        (
            "the [Stirnplatte:sg] is as high as the [Schraube:pl] with their [Rand:sg] distances "
            "need, and leaves the [Flansch:pl] free"),
    "dünn ist gut: die Platte biegt sich, und der Träger kann sich verdrehen":
        "thin is good: the [Stirnplatte:sg] bends, and the [Träger:sg] can rotate",
    "im Steg des Trägers neben der Naht":
        "in the [Steg:sg] of the [Träger:sg] beside the [Naht:sg]",
    "in der Platte neben dem Steg": "in the [Stirnplatte:sg] beside the [Steg:sg]",
    "von Schraube zu Schraube, übereinander":
        "from [Schraube:sg] to [Schraube:sg], one above the other",
    (
        "von Spalte zu Spalte, über den Steg. Die Muttern brauchen Platz neben Steg und Naht, am "
        "Flansch einer Stütze auch neben deren Ausrundung"):
        (
            "from one vertical line to the other, across the [Steg:sg]. The nuts need room beside "
            "[Steg:sg] and [Naht:sg], and on the [Flansch:sg] of [Stütze:a] also beside its root "
            "fillet"),
    "von der Schraube zum Rand der Platte: oben und unten, und zur Seite":
        (
            "from the [Schraube:sg] to the [Rand:sg] of the [Stirnplatte:sg]: at the top and "
            "bottom, and to the side"),
    (
        "{traeger} an {tragend}, {anschluss}: eine kurze Stirnplatte mit 2 × {n} Schrauben "
        "{schraube}, einschnittig."):
        (
            "{traeger} to {tragend}, {anschluss}: a short [Stirnplatte:sg] with 2 × {n} "
            "[Schraube:pl] {schraube}, in single [Schub:sg]."),
    "Über den Steg": "Across the [Steg:sg]",
    "Blick auf die Platte": "[Ansicht:Sg] of the [Stirnplatte:sg]",
    "Druck geht durch Kontakt vom Steg über die Platte in das tragende Bauteil.":
        (
            "Compression passes by contact from the [Steg:sg] through the [Stirnplatte:sg] into "
            "the supporting [Bauteil:sg]."),
    (
        "Gelenkig: eine Platte am Ende des Trägers, nur an seinen Steg geschweisst und an Stütze "
        "oder Hauptträger geschraubt"):
        (
            "Pinned: [Stirnplatte:a] on the [Träger:sg], welded only to its [Steg:sg] and bolted "
            "to [Stütze:a] or main [Träger:sg]"),
    (
        "die Normalkraft, Zug ist positiv. Druck geht durch Kontakt; Zug biegt die Platte, und "
        "dafür gibt die Norm keine Formel: der Nachweis bleibt offen"):
        (
            "the [Normalkraft:sg], tension is positive. Compression passes by contact; tension "
            "bends the [Stirnplatte:sg], and the [Norm:sg] gives no formula for that: the "
            "[Nachweis:sg] stays open"),
    (
        "Druck biegt den Steg des tragenden Bauteils quer – dafür gibt die SIA 263 keine Formel, "
        "und das ist hier nicht geprüft."):
        (
            "Compression bends the [Steg:sg] of the supporting [Bauteil:sg] transversely – SIA 263"
            " gives no formula for that, and it is not verified here."),
    "Ein zweiter Träger auf der anderen Seite des Stegs: der Steg bekommt dann beide Querkräfte.":
        (
            "A second [Träger:sg] on the other side of the [Steg:sg]: the [Steg:sg] then receives "
            "both [Querkraft:pl]."),
    "Am Ende der Ausklinkung trägt nur, was vom Träger übrig ist, ohne seine Ausrundungen.":
        (
            "At the end of the [Ausklinkung:sg], only what is left of the [Träger:sg] carries, "
            "without its root fillets."),
    "Am Ende der Ausklinkung.": "At the end of the [Ausklinkung:sg].",
    "Ausklinkung": "[Ausklinkung:Sg]",
    "Beide Flansche fallen weg: am Ende bleibt nur der Steg":
        "Both [Flansch:pl] are cut away: only the [Steg:sg] remains at the end",
    "Das Beulen des Stegs neben der Ausklinkung, und dass der Träger dort leichter kippt.":
        (
            "[Beulen:Sg] of the [Steg:sg] beside the [Ausklinkung:sg], and that the [Träger:sg] is"
            " more prone to [Kippen:sg] there."),
    "Der Träger behält beide Flansche bis zu seinem Ende":
        "The [Träger:sg] keeps both [Flansch:pl] up to its end",
    "Der obere Flansch fällt weg, damit beide Träger oben bündig sind":
        "The top [Flansch:sg] is cut away so that both [Träger:pl] are flush at the top",
    (
        "Die Ausklinkung muss mindestens {ab:.0f} mm lang sein, damit der {traeger} vor den "
        "Flanschen des {profil} bleibt."):
        (
            "The [Ausklinkung:sg] must be at least {ab:.0f} mm long so that the {traeger} stays in"
            " front of the [Flansch:pl] of the {profil}."),
    (
        "Die Ausklinkung muss mindestens {ab:.0f} mm tief sein: so weit reichen Flansch und "
        "Ausrundung des {profil}."):
        (
            "The [Ausklinkung:sg] must be at least {ab:.0f} mm deep: that is how far the "
            "[Flansch:sg] and root fillet of the {profil} reach."),
    "Die Ecke der Ausklinkung ist ausgerundet, mit einem Radius von mindestens 5 mm ({stelle}).":
        (
            "The inner [Ecke:sg] of the [Ausklinkung:sg] is rounded, with a radius of at least 5 "
            "mm ({stelle})."),
    "Fläche des Stegs": "Area of the [Steg:sg]",
    "Fläche von Steg und Flansch": "Area of [Steg:sg] and [Flansch:sg]",
    "Höhe des Stegs, der übrig ist": "Height of the [Steg:sg] that is left",
    "Länge der Ausklinkung, ab dem Ende des Trägers":
        "Length of the [Ausklinkung:sg], from the end of the [Träger:sg]",
    "Mindestens Flansch und Ausrundung des Trägers":
        "At least the [Flansch:sg] and root fillet of the [Träger:sg]",
    "Moment am Ende der Ausklinkung": "[Moment:Sg] at the end of the [Ausklinkung:sg]",
    "Nicht ausgeklinkt": "Not notched",
    "Oben und unten ausgeklinkt": "Notched top and bottom",
    "Schubspannung im Steg, gleichmässig verteilt":
        "[Schubspannung:Sg] in the [Steg:sg], uniformly distributed",
    "Schwerpunkt, ab der Kante der Ausklinkung":
        "[Schwerpunkt:Sg], from the [Kante:sg] of the [Ausklinkung:sg]",
    (
        "So lang, dass der Träger vor dem Flansch des Hauptträgers bleibt; je kürzer, desto "
        "kleiner das Moment an ihrem Ende"):
        (
            "Long enough that the [Träger:sg] stays in front of the [Flansch:sg] of the main "
            "[Träger:sg]; the shorter, the smaller the [Moment:sg] at its end"),
    "Tiefe der Ausklinkung oben, ab der Oberkante des Trägers":
        "Depth of the [Ausklinkung:sg] at the top, from the top [Kante:sg] of the [Träger:sg]",
    "Tiefe der Ausklinkung unten, ab der Unterkante des Trägers":
        (
            "Depth of the [Ausklinkung:sg] at the bottom, from the bottom [Kante:sg] of the "
            "[Träger:sg]"),
    "Tiefe oben": "Depth at the top",
    "Tiefe unten": "Depth at the bottom",
    "Träger an der Ausklinkung": "[Träger:Sg] at the [Ausklinkung:sg]",
    "Trägheitsmoment": "[Trägheitsmoment:Sg]",
    "Vom Schwerpunkt des Rests zur Achse des Trägers":
        "From the [Schwerpunkt:sg] of what is left to the [Achse:sg] of the [Träger:sg]",
    "Widerstandsmoment an der Kante der Ausklinkung":
        "[Widerstandsmoment:Sg] at the [Kante:sg] of the [Ausklinkung:sg]",
    "Widerstandsmoment des Stegs": "[Widerstandsmoment:Sg] of the [Steg:sg]",
    "Wozu": "What for",
    (
        "liegen Neben- und Hauptträger oben bündig, stossen ihre Flansche zusammen: man schneidet "
        "den des Nebenträgers weg"):
        (
            "if the secondary and main [Träger:pl] are flush at the top, their [Flansch:pl] "
            "collide: the one of the secondary [Träger:sg] is cut away"),
    (
        "mindestens so tief wie Flansch und Ausrundung; der Block, der unter V ausreisst, geht nur"
        " bis zu dieser Kante"):
        (
            "at least as deep as [Flansch:sg] and root fillet; the block that tears out under V "
            "only reaches up to this [Kante:sg]"),
    "Grösste Normalspannung an der Kante der Ausklinkung":
        "Largest normal [Spannung:sg] at the [Kante:sg] of the [Ausklinkung:sg]",
    "Von der Auflagerkraft bis ans Ende der Ausklinkung":
        "From the [Auflagerkraft:sg] to the end of the [Ausklinkung:sg]",
    (
        "vom Ende des Trägers aus. Am Ende der Ausklinkung wirkt V mal dem Weg von der "
        "Auflagerkraft bis dorthin als Moment"):
        (
            "from the end of the [Träger:sg]. At the end of the [Ausklinkung:sg], V times the "
            "distance from the [Auflagerkraft:sg] to there acts as [Moment:a]"),
    "Am Trägersteg": "At the [Steg:sg] of the [Träger:sg]",
    "Am tragenden Bauteil": "At the supporting [Bauteil:sg]",
    "Auf einer Seite des Stegs: jede Schraube im Steg schert einmal ab":
        (
            "On one side of the [Steg:sg]: each [Schraube:sg] in the [Steg:sg] is in single "
            "[Schub:sg]"),
    "Beidseits des Stegs: jede Schraube im Steg schert zweimal ab":
        (
            "On both sides of the [Steg:sg]: each [Schraube:sg] in the [Steg:sg] is in double "
            "[Schub:sg]"),
    "Das Knicken der Schenkel unter Druck.": "[Knicken:Sg] of the legs under compression.",
    "Das Verdrehen des Winkels, weil er nur auf einer Seite des Stegs liegt.":
        (
            "The twisting of the [Winkelprofil:sg], because it lies on only one side of the "
            "[Steg:sg]."),
    (
        "Der Anschluss ist {h_p:.0f} mm hoch und passt so nicht auf den ausgeklinkten Steg des "
        "{profil}: gerade ist er über {platz:.0f} mm, ab {ab:.0f} mm unter der Oberkante."):
        (
            "The connection is {h_p:.0f} mm high and does not fit onto the notched [Steg:sg] of "
            "the {profil}: it is straight over {platz:.0f} mm, from {ab:.0f} mm below the top "
            "[Kante:sg]."),
    (
        "Der Anschluss ist {h_p:.0f} mm hoch und passt so nicht zwischen die Flansche des "
        "{profil}: gerade ist der Steg über {platz:.0f} mm, ab {ab:.0f} mm unter der Oberkante."):
        (
            "The connection is {h_p:.0f} mm high and does not fit between the [Flansch:pl] of the "
            "{profil}: the [Steg:sg] is straight over {platz:.0f} mm, from {ab:.0f} mm below the "
            "top [Kante:sg]."),
    "Der Träger liegt zwischen den Flanschen der Stütze":
        "The [Träger:sg] lies between the [Flansch:pl] of the [Stütze:sg]",
    "Der Träger liegt zwischen den Flanschen des Hauptträgers":
        "The [Träger:sg] lies between the [Flansch:pl] of the main [Träger:sg]",
    (
        "Der Winkel trägt V aus der Mitte des Trägerstegs. Seine Schrauben am tragenden Bauteil "
        "bekommen dazu das Moment V · z_2 in der Ebene des Schenkels."):
        (
            "The [Winkelprofil:sg] carries V from the middle of the [Steg:sg] of the [Träger:sg]. "
            "Its [Schraube:pl] at the supporting [Bauteil:sg] additionally get the [Moment:sg] V ·"
            " z_2 in the plane of the leg."),
    "Der kürzere Schenkel liegt am Trägersteg":
        "The shorter leg lies against the [Steg:sg] of the [Träger:sg]",
    "Der längere Schenkel liegt am Trägersteg":
        "The longer leg lies against the [Steg:sg] of the [Träger:sg]",
    (
        "Der {traeger} passt mit seinen Winkeln nicht zwischen die Flansche des {profil}: dort "
        "sind {platz:.0f} mm frei, er braucht {breit:.0f} mm."):
        (
            "The {traeger} with its [Winkelprofil:pl] does not fit between the [Flansch:pl] of the"
            " {profil}: {platz:.0f} mm are free there, it needs {breit:.0f} mm."),
    (
        "Die Muttern haben neben der Ausrundung keinen Platz: {zeichen} muss mindestens {ab:.0f} "
        "mm sein."):
        "The nuts have no room beside the root fillet: {zeichen} must be at least {ab:.0f} mm.",
    (
        "Die Schenkel am tragenden Bauteil biegen sich, wenn sich der Träger verdreht: das Gelenk "
        "liegt an ihnen. Die Schrauben am Trägersteg tragen dazu das Moment V · w_1."):
        (
            "The legs at the supporting [Bauteil:sg] bend when the [Träger:sg] rotates: the "
            "[Gelenk:sg] lies at them. The [Schraube:pl] at the [Steg:sg] of the [Träger:sg] "
            "additionally carry the [Moment:sg] V · w_1."),
    "Die Schrauben sitzen beidseits des Stegs der Stütze":
        "The [Schraube:pl] sit on both sides of the [Steg:sg] of the [Stütze:sg]",
    (
        "Die Winkel sitzen {versatz:.0f} mm neben der Achse des Trägers: eine Normalkraft bringt "
        "dazu das Moment N · {versatz:.0f} mm in die Schrauben am Trägersteg."):
        (
            "The [Winkelprofil:pl] sit {versatz:.0f} mm off the [Achse:sg] of the [Träger:sg]: "
            "[Normalkraft:a] additionally brings the [Moment:sg] N · {versatz:.0f} mm into the "
            "[Schraube:pl] at the [Steg:sg] of the [Träger:sg]."),
    (
        "Gelenkig: ein oder zwei Winkel, an den Steg des Trägers und an Stütze oder Hauptträger "
        "geschraubt, ohne Naht"):
        (
            "Pinned: one or two [Winkelprofil:pl], bolted to the [Steg:sg] of the [Träger:sg] and "
            "to [Stütze:a] or main [Träger:sg], without [Naht:a]"),
    (
        "Jeder Winkel trägt V/2. Seine Schrauben am tragenden Bauteil bekommen dazu das Moment V/2"
        " · w_2 in der Ebene des Schenkels und tragen es allein."):
        (
            "Each [Winkelprofil:sg] carries V/2. Its [Schraube:pl] at the supporting [Bauteil:sg] "
            "additionally get the [Moment:sg] V/2 · w_2 in the plane of the leg and carry it "
            "alone."),
    "Kippen des Trägers: die Winkel halten ihn nur, wo sie sitzen.":
        "[Kippen:Sg] of the [Träger:sg]: the [Winkelprofil:pl] only hold it where they sit.",
    (
        "Kürzer heisst weniger Moment in den Schrauben; neben der Ausrundung muss die Mutter Platz"
        " haben"):
        (
            "Shorter means less [Moment:sg] in the [Schraube:pl]; the nut must have room beside "
            "the root fillet"),
    "Lotrechter Anteil, aus V und M": "Vertical component, from V and M",
    "Länge der Winkel": "Length of the [Winkelprofil:pl]",
    "M in den Schrauben am Trägersteg [kNm]":
        "M in the [Schraube:pl] at the [Steg:sg] of the [Träger:sg] [kNm]",
    "M in dessen Schrauben am tragenden Bauteil [kNm]":
        "M in its [Schraube:pl] at the supporting [Bauteil:sg] [kNm]",
    "M16 bis M24 in 8.8, das Gewinde in der Scherfuge, in beiden Schenkeln gleich viele":
        "M16 to M24 in 8.8, the thread in the [Schub:sg] plane, the same number in both legs",
    "Normalkraft am tragenden Bauteil": "[Normalkraft:Sg] at the supporting [Bauteil:sg]",
    "Ob die Schrauben der beiden Schenkel und der Schlüssel aneinander vorbeikommen.":
        "Whether the [Schraube:pl] of the two legs and the spanner clear each other.",
    "Randabstand im Schenkel am Trägersteg":
        "[Rand:Sg] distance in the leg at the [Steg:sg] of the [Träger:sg]",
    "Randabstand im Schenkel am tragenden Bauteil":
        "[Rand:Sg] distance in the leg at the supporting [Bauteil:sg]",
    "Randabstand im Trägersteg, bis zu seinem Ende":
        "[Rand:Sg] distance in the [Steg:sg] of the [Träger:sg], up to its end",
    "Randabstand im Winkel oben und unten":
        "[Rand:Sg] distance in the [Winkelprofil:sg] at the top and bottom",
    "Schnitt durch die Winkel": "[Schnitt:Sg] through the [Winkelprofil:pl]",
    "Schrauben übereinander, in jedem Schenkel": "[Schraube:Pl] one above the other, in each leg",
    "V je Winkel [kN]": "V per [Winkelprofil:sg] [kN]",
    "Vom Rücken des Winkels zu den Schrauben am tragenden Bauteil":
        (
            "From the heel of the [Winkelprofil:sg] to the [Schraube:pl] at the supporting "
            "[Bauteil:sg]"),
    "Vom Rücken des Winkels zu den Schrauben im Trägersteg":
        (
            "From the heel of the [Winkelprofil:sg] to the [Schraube:pl] in the [Steg:sg] of the "
            "[Träger:sg]"),
    "Von der Mitte des Trägerstegs zu den Schrauben am tragenden Bauteil":
        (
            "From the middle of the [Steg:sg] of the [Träger:sg] to the [Schraube:pl] at the "
            "supporting [Bauteil:sg]"),
    "Von der Oberkante des Trägers zum Winkel":
        "From the top [Kante:sg] of the [Träger:sg] to the [Winkelprofil:sg]",
    "Waagrechter Anteil, aus M": "Horizontal component, from M",
    "Winkel am Trägersteg": "[Winkelprofil:Sg] at the [Steg:sg] of the [Träger:sg]",
    "Winkel am tragenden Bauteil": "[Winkelprofil:Sg] at the supporting [Bauteil:sg]",
    (
        "Zug biegt, was ans tragende Bauteil geschraubt ist, und zieht an den Schrauben, mit "
        "Hebelkräften dazu – dafür gibt die SIA 263 keine Formel, und das ist hier nicht geprüft."):
        (
            "Tension bends what is bolted to the supporting [Bauteil:sg] and pulls on the "
            "[Schraube:pl], with prying forces on top – SIA 263 gives no formula for that, and it "
            "is not verified here."),
    "Zwei Winkel": "Two [Winkelprofil:pl]",
    (
        "die Normalkraft, Zug ist positiv. Zug biegt die Winkel auf, Druck kann sie ausknicken; "
        "für beides gibt die Norm keine Formel, und der Nachweis bleibt offen"):
        (
            "the [Normalkraft:sg], tension is positive. Tension bends the [Winkelprofil:pl] open, "
            "compression can buckle them; the [Norm:sg] gives no formula for either, and the "
            "[Nachweis:sg] stays open"),
    "im Schenkel am Trägersteg": "in the leg at the [Steg:sg] of the [Träger:sg]",
    "im Schenkel am tragenden Bauteil": "in the leg at the supporting [Bauteil:sg]",
    "in den Schrauben am Trägersteg": "in the [Schraube:pl] at the [Steg:sg] of the [Träger:sg]",
    "in den Schrauben eines Winkels am tragenden Bauteil":
        "in the [Schraube:pl] of one [Winkelprofil:sg] at the supporting [Bauteil:sg]",
    "vom Trägersteg zu den Schrauben am tragenden Bauteil, in jedem Winkel gleich":
        (
            "from the [Steg:sg] of the [Träger:sg] to the [Schraube:pl] at the supporting "
            "[Bauteil:sg], the same in each [Winkelprofil:sg]"),
    (
        "von der Fläche des tragenden Bauteils zu den Schrauben im Trägersteg. V mal w_1 ist ihr "
        "Moment"):
        (
            "from the face of the supporting [Bauteil:sg] to the [Schraube:pl] in the [Steg:sg] of"
            " the [Träger:sg]. V times w_1 is their [Moment:sg]"),
    "von der Schraube zum oberen und unteren Rand des Winkels":
        "from the [Schraube:sg] to the top and bottom [Rand:sg] of the [Winkelprofil:sg]",
    (
        "zwischen dem Ende des Trägers und dem tragenden Bauteil; er nimmt Toleranzen auf und "
        "lässt den Träger sich verdrehen"):
        (
            "between the end of the [Träger:sg] and the supporting [Bauteil:sg]; it takes up "
            "tolerances and lets the [Träger:sg] rotate"),
    "{blech}: Fläche ohne die Löcher, alle {n} zusammen":
        "{blech}: area without the holes, all {n} together",
    "{blech}: Lochleibung lotrecht": "{blech}: [Lochleibung:sg] vertical",
    "{blech}: Lochleibung waagrecht": "{blech}: [Lochleibung:sg] horizontal",
    "{blech}: Widerstandsmoment ohne die Löcher, alle {n} zusammen":
        "{blech}: [Widerstandsmoment:sg] without the holes, all {n} together",
    (
        "{traeger} an {tragend}, {anschluss}: ein Winkel {winkel}, je Schenkel {n} Schrauben "
        "{schraube}, einschnittig."):
        (
            "{traeger} to {tragend}, {anschluss}: one [Winkelprofil:sg] {winkel}, {n} "
            "[Schraube:pl] {schraube} per leg, in single [Schub:sg]."),
    (
        "{traeger} an {tragend}, {anschluss}: zwei Winkel {winkel}, je Schenkel {n} Schrauben "
        "{schraube}, am Trägersteg zweischnittig."):
        (
            "{traeger} to {tragend}, {anschluss}: two [Winkelprofil:pl] {winkel}, {n} "
            "[Schraube:pl] {schraube} per leg, in double [Schub:sg] at the [Steg:sg] of the "
            "[Träger:sg]."),
    (
        "üblich: die Schrauben im Trägersteg scheren zweimal ab, und nichts zieht den Träger zur "
        "Seite"):
        (
            "usual: the [Schraube:pl] in the [Steg:sg] of the [Träger:sg] are in double "
            "[Schub:sg], and nothing pulls the [Träger:sg] sideways"),
    "5 bis 10 mm dick; zusammen tragen sie meist viel mehr als das Holz":
        "5 to 10 mm thick; together they usually carry far more than the [Holz:sg]",
    "8.8 trägt höchstens 1.4-mal so viel wie 4.6, und nur in dickerem Holz":
        "8.8 carries at most 1.4 times as much as 4.6, and only in thicker [Holz:sg]",
    "Ab dieser Dicke trägt das Holz voll": "From this thickness on the [Holz:sg] carries fully",
    "Abstand untereinander, längs der Faser": "Spacing between them, parallel to the grain",
    "Abstände der Bolzen": "Distances of the [Schraube:pl]",
    "Bolzen im Holz": "[Schraube:Pl] in the [Holz:sg]",
    "Das Holz ist dünn: es bricht, bevor sich der Stift biegt.":
        "The [Holz:sg] is thin: it fails before the fastener bends.",
    "Der Stift biegt sich, bevor das Holz bricht.":
        "The fastener bends before the [Holz:sg] fails.",
    "Dicke eines Blechs": "Thickness of [Blech:a]",
    (
        "Die Stifte sitzen {versatz:.0f} mm neben der Achse des Holzes: eine Normalkraft bringt "
        "dazu das Moment N · {versatz:.0f} mm."):
        (
            "The fasteners sit {versatz:.0f} mm off the [Achse:sg] of the [Holz:sg]: "
            "[Normalkraft:a] therefore adds the [Moment:sg] N · {versatz:.0f} mm."),
    "Durchmesser der Stifte": "Diameter of the fasteners",
    "Ein einzelner Stift hält das Holz nicht gegen Verdrehen: es braucht mindestens zwei.":
        (
            "A single fastener does not hold the [Holz:sg] against [Verdrehung:sg]: at least two "
            "are needed."),
    "Fliessmoment des Stifts": "Yield [Moment:sg] of the fastener",
    "Grösste Querkraft im Holz, zwischen den Stiften":
        "Largest [Querkraft:sg] in the [Holz:sg], between the fasteners",
    "Hebelarm vom Gelenk zu den Stiften": "[Hebelarm:Sg] from the [Gelenk:sg] to the fasteners",
    "Hilfswert je Scherfuge": "Auxiliary value per [Schub:sg] plane",
    (
        "Holz und Bleche sind miteinander gebohrt, das Loch ist überall 1 mm grösser als der "
        "Bolzen ({stelle}), und in den Fugen liegt der glatte Schaft."):
        (
            "The [Holz:sg] and the [Blech:pl] are drilled together, the hole is everywhere 1 mm "
            "larger than the [Schraube:sg] ({stelle}), and the plain shank lies in the [Schub:sg] "
            "planes."),
    "Kraft des am stärksten ausgenützten Stifts": "Force of the most highly utilised fastener",
    "Kraft gegen Widerstand eines Stifts": "Force against [Widerstand:sg] of a fastener",
    "M in den Stiften [kNm]": "M in the fasteners [kNm]",
    (
        "M12 bis M20 in 4.6 oder 8.8. Ein Passbolzen oder Stabdübel trägt gleich viel, gibt aber "
        "weniger nach: sein Loch hat kein Spiel"):
        (
            "M12 to M20 in 4.6 or 8.8. A fitted [Schraube:sg] or [Stabdübel:a] carries the same "
            "but yields less: its hole has no clearance"),
    "Nur ein Stift in Faserrichtung": "Only one fastener in the [Faserrichtung:sg]",
    "Restquerschnitt, ohne die Löcher": "Net [Querschnitt:sg], without the holes",
    "Schnitt durch die Bolzen": "[Schnitt:Sg] through the [Schraube:pl]",
    "Verschiebungsmodul je Stift und Fuge, längs der Faser":
        "Slip modulus per fastener and joint, parallel to the grain",
    "Widerstand eines Stifts, alle Fugen zusammen":
        "[Widerstand:Sg] of a fastener, all joints together",
    "Zugfestigkeit der Bolzen": "[Zugfestigkeit:Sg] of the [Schraube:pl]",
    "Zur Verschiebung kommt der Schlupf dazu, das halbe bis ganze Lochspiel ({stelle}).":
        (
            "The [Verschiebung:sg] is increased by the slip, half to all of the hole clearance "
            "({stelle})."),
    "Zwei Bleche aussen am Holz, mit Bolzen durch alles: für Zug, Druck, Querkraft und Moment":
        (
            "Two [Blech:pl] outside on the [Holz:sg], with [Schraube:pl] through everything: for "
            "tension, compression, [Querkraft:sg] and [Moment:sg]"),
    "der Block mit den Stiften, der ausreisst": "the block with the fasteners that tears out",
    (
        "der Punkt auf der Achse des Holzes, an dem V, N und M gelten. Bis zu den Stiften kommt "
        "das Moment V · z dazu"):
        (
            "the point on the [Achse:sg] of the [Holz:sg] at which V, N and M apply. Up to the "
            "fasteners the [Moment:sg] V · z is added"),
    "längs der Faser, von Stift zu Stift": "parallel to the grain, from fastener to fastener",
    (
        "sitzen die Stifte nahe am beanspruchten Rand, reissen sie das Holz quer zur Faser auf. "
        "Den Widerstand der Verstärkung gibt der Hersteller an"):
        (
            "if the fasteners sit close to the loaded [Rand:sg], they split the [Holz:sg] "
            "perpendicular to the grain. The manufacturer gives the [Widerstand:sg] of the "
            "strengthening"),
    "zwei gleiche Bleche, je eines auf jeder Seite des Holzes. Jedes bekommt die Hälfte":
        "two identical [Blech:pl], one on each side of the [Holz:sg]. Each receives half",
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Blechen von {t:.0f} mm, mit {n} Bolzen "
        "{bolzen} {klasse}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, between two [Blech:pl] of {t:.0f} mm, with {n} "
            "[Schraube:pl] {bolzen} {klasse}."),
    "Alle zusammen, linear": "All together, linearly",
    "Das Knicken der Laschen unter Druck.": "[Knicken:Sg] of the [Lasche:pl] in compression.",
    "Dicke einer Lasche": "Thickness of one [Lasche:sg]",
    "Die Kraft greift an der Fuge an: das biegt das Holz quer":
        "The force acts at the interface: that bends the [Holz:sg] sideways",
    "Die halbe Fuge zwischen den Stäben, null, wo sie sich berühren":
        "Half the gap between the [Stab:pl], zero where they touch",
    (
        "Ein Stab in der Länge gestossen, mit zwei Laschen aus Holz und Bolzen durch alle drei: "
        "für Zug, Druck, Querkraft und Moment"):
        (
            "[Stab:A] spliced lengthwise, with two [Lasche:pl] of [Holz:sg] and [Schraube:pl] "
            "through all three: for tension, compression, [Querkraft:sg] and [Moment:sg]"),
    "Einer Seite, mit der Holzfeuchte – der ganze Stoss ist halb so steif":
        "Of one side, with the moisture of the [Holz:sg] – the whole splice is half as stiff",
    "Hebelarm von der Mitte des Stosses zu den Bolzen":
        "[Hebelarm:Sg] from the middle of the splice to the [Schraube:pl]",
    "Hilfswert, wenn beide Hölzer dick genug sind":
        "Auxiliary value when both [Holz:pl] are thick enough",
    "Holz–Holz": "[Holz:Sg]–[Holz:sg]",
    "Laschen": "[Lasche:Pl]",
    "Mitte bis Hirnholz": "Middle to [Hirnholz:sg]",
    "Mitte des Stosses": "Middle of the splice",
    "Mittelholz zu Seitenholz": "Middle [Holz:sg] to side [Holz:sg]",
    (
        "Stab und Laschen sind miteinander gebohrt, 1 mm grösser als der Bolzen ({stelle}). In den"
        " Fugen liegt der glatte Schaft, unter Kopf und Mutter je eine Unterlagsscheibe. Dass die "
        "Stäbe aufeinander drücken, zählt nicht."):
        (
            "[Stab:Sg] and [Lasche:pl] are drilled together, 1 mm larger than the [Schraube:sg] "
            "({stelle}). The smooth shank lies in the interfaces, with a washer under head and "
            "nut. That the [Stab:pl] press against each other does not count."),
    "Von der Mitte des Stosses bis zum Hirnholz":
        "From the middle of the splice to the [Hirnholz:sg]",
    "Zwei Hölzer, ohne Bleche dazwischen": "Two [Holz:pl], without steel between them",
    "der Stab": "the [Stab:sg]",
    (
        "die Normalkraft, Zug ist positiv. Auch ein Druck geht ganz über die Bolzen, nicht von "
        "Stab zu Stab"):
        (
            "the [Normalkraft:sg], tension is positive. Compression too goes entirely through the "
            "[Schraube:pl], not from [Stab:sg] to [Stab:sg]"),
    (
        "dort gelten V, N und M. Bis zu den Bolzen kommt das Moment V · z dazu. Gerechnet ist eine"
        " Seite, die andere ist gleich"):
        (
            "V, N and M apply there. Up to the [Schraube:pl] the [Moment:sg] V · z is added. One "
            "side is calculated, the other is the same"),
    "ein Moment, positiv mit Zug unten": "[Moment:a], positive with tension at the bottom",
    "eine Lasche": "one [Lasche:sg]",
    "je Kombination die Bemessungswerte in der Mitte des Stosses":
        "for each combination the [Bemessungswert:pl] in the middle of the splice",
    (
        "je halb so dick wie der Stab. Unter Zug braucht es oft mehr: die Bolzen ziehen an der "
        "Innenseite der Lasche und biegen sie"):
        (
            "each half as thick as the [Stab:sg]. In tension more is often needed: the "
            "[Schraube:pl] pull at the inner face of the [Lasche:sg] and bend it"),
    (
        "zwei gleiche Laschen aus Holz, so hoch wie der Stab, je eine auf jeder Seite. Jede "
        "bekommt die Hälfte"):
        (
            "two equal [Lasche:pl] of [Holz:sg], as deep as the [Stab:sg], one on each side. Each "
            "takes half"),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Laschen aus {lasche} von {t:.0f} mm, auf "
        "jeder Seite des Stosses mit {n} Bolzen {bolzen} {klasse}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, between two [Lasche:pl] of {lasche}, {t:.0f} mm thick, "
            "on each side of the splice with {n} [Schraube:pl] {bolzen} {klasse}."),
    "Biegewiderstand des Restquerschnitts quer":
        "[Biegewiderstand:Sg] of the net [Querschnitt:sg], sideways",
    "Zwei Scherfugen, je mit dem kleineren Hilfswert":
        "Two [Schub:sg] planes, each with the smaller auxiliary value",
    "Ab dieser Dicke trägt das zweite Holz voll":
        "From this thickness the second [Holz:sg] carries fully",
    "Abstand der Reihen, quer zur Faser des Stabs":
        "Distance between the rows, perpendicular to the grain of the [Stab:sg]",
    "Abstand untereinander, längs der Faser des Stabs":
        "Distance between them, along the grain of the [Stab:sg]",
    "Breite des zweiten Holzes, bei zweien die eines einzelnen":
        "Width of the second [Holz:sg]; where there are two, that of a single one",
    "Das Verdrehen der Hölzer um ihre eigene Achse, weil sie nebeneinander liegen.":
        (
            "The twisting of the [Holz:pl] about their own [Achse:sg], because they lie side by "
            "side."),
    "Das zweite Holz besteht aus zwei gleichen, der Stab liegt dazwischen":
        "The second [Holz:sg] consists of two equal ones, the [Stab:sg] lies between them",
    "Das zweite Holz ist dick genug": "The second [Holz:sg] is thick enough",
    (
        "Das zweite Holz unter seinen eigenen Kräften, geschwächt durch die Löcher; auch, dass es "
        "auf beiden Seiten weit genug weiterläuft."):
        (
            "The second [Holz:sg] under its own forces, weakened by the holes; also that it "
            "continues far enough on both sides."),
    "Der Stab": "The [Stab:sg]",
    "Der Stab besteht aus zwei gleichen Hölzern, eines auf jeder Seite des zweiten":
        "The [Stab:sg] consists of two equal [Holz:pl], one on each side of the second",
    "Der ganzen Kreuzung längs des Stabs, mit der Holzfeuchte":
        "Of the whole crossing along the [Stab:sg], with the moisture of the [Holz:sg]",
    (
        "Die Hölzer sind miteinander gebohrt, 1 mm grösser als der Bolzen ({stelle}). In den Fugen"
        " liegt der glatte Schaft, unter Kopf und Mutter je eine Unterlagsscheibe. Dass die Hölzer"
        " aufeinander reiben, zählt nicht."):
        (
            "The [Holz:pl] are drilled together, 1 mm larger than the [Schraube:sg] ({stelle}). "
            "The smooth shank lies in the interfaces, with a washer under head and nut. Friction "
            "between the [Holz:pl] does not count."),
    "Ein einzelner Bolzen trägt kein Moment: es braucht mindestens zwei.":
        "A single [Schraube:sg] carries no [Moment:sg]: at least two are needed.",
    "Eine Scherfuge, mit dem kleineren Hilfswert":
        "One [Schub:sg] plane, with the smaller auxiliary value",
    (
        "Eine Zange aus zweimal {holz}, je {b:.0f} × {h:.0f} mm, um {zweites}, {b_2:.0f} × "
        "{h_2:.0f} mm, unter {gamma:.0f}°, mit {n} {bolzen} {klasse}."):
        (
            "A pair of {holz}, each {b:.0f} × {h:.0f} mm, around {zweites}, {b_2:.0f} × {h_2:.0f} "
            "mm, at {gamma:.0f}°, with {n} {bolzen} {klasse}."),
    "Frei, ab den Mindestabständen der Tabelle 20 in beiden Hölzern":
        "Free, from the minimum distances of Table 20 in both [Holz:pl]",
    "Hilfswert am zweiten Holz": "Auxiliary value at the second [Holz:sg]",
    "Höhe des zweiten Holzes, quer zu seiner Faser":
        "Depth of the second [Holz:sg], perpendicular to its grain",
    "Ihr Winkel zur Faser des zweiten Holzes":
        "Its inclination to the grain of the second [Holz:sg]",
    (
        "Im zweiten Holz ist ein Bolzen zu nah am Rand: {ist:.0f} mm, es braucht mindestens "
        "{ab:.0f} mm ({stelle})."):
        (
            "In the second [Holz:sg] [Schraube:a] is too close to the [Rand:sg]: {ist:.0f} mm, at "
            "least {ab:.0f} mm is needed ({stelle})."),
    "Im zweiten Holz liegt die Kraft schräg oder quer":
        "In the second [Holz:sg] the force lies oblique or perpendicular to the grain",
    (
        "Im zweiten Holz sind zwei Bolzen zu nah beieinander: {ist:.0f} mm, es braucht in dieser "
        "Richtung mindestens {ab:.0f} mm ({stelle})."):
        (
            "In the second [Holz:sg] two [Schraube:pl] are too close together: {ist:.0f} mm, at "
            "least {ab:.0f} mm is needed in this direction ({stelle})."),
    "Längs des Stabs": "Along the [Stab:sg]",
    (
        "Nach Tabelle 20 der SIA 265, in beide Richtungen 7 Durchmesser: quer zum einen Holz ist "
        "oft längs zum anderen"):
        (
            "According to Table 20 of SIA 265, 7 diameters in both directions: perpendicular to "
            "one [Holz:sg] is often along the other"),
    "Quer zum Stab": "Perpendicular to the [Stab:sg]",
    "Querzug": "[Querzug:Sg]",
    "Richtung der Kraft, vom Stab aus nach oben gedreht":
        "Direction of the force, rotated upwards from the [Stab:sg]",
    "Stab als Zange": "[Stab:Sg] as a pair",
    "Stab in der Mitte": "[Stab:Sg] in the middle",
    "Vom Stab aus nach oben gedreht, 90° ist rechtwinklig":
        "Rotated upwards from the [Stab:sg], 90° is perpendicular",
    "Von der äussersten Spalte bis zum Hirnholz des Stabs":
        "From the outermost [Schraube:pl] to the [Hirnholz:sg] of the [Stab:sg]",
    "Winkel": "Inclination",
    "Winkel zum Stab": "Inclination to the [Stab:sg]",
    "Winkel zwischen Stab und zweitem Holz": "Inclination between [Stab:sg] and second [Holz:sg]",
    "Zwei Hölzer": "Two [Holz:pl]",
    "Zwei Hölzer liegen aneinander: eine Scherfuge":
        "Two [Holz:pl] lie against each other: one [Schub:sg] plane",
    (
        "Zwei Hölzer unter einem Winkel, nebeneinander oder eines als Zange um das andere, mit "
        "Bolzen"):
        (
            "Two [Holz:pl] crossing, side by side or one as a pair around the other, with "
            "[Schraube:pl]"),
    "Zweites Holz zum ersten": "Second [Holz:sg] to first",
    "das Holz, an dem der Stab hängt. Es läuft auf beiden Seiten weiter":
        "the [Holz:sg] to which the [Stab:sg] is attached. It continues on both sides",
    (
        "das Holz, das hier endet: V, N und M sind seine Kräfte, im Schnittpunkt der beiden "
        "Achsen. Dort liegt auch die Mitte der Bolzen"):
        (
            "the [Holz:sg] that ends here: V, N and M are its forces, where the two [Achse:pl] "
            "cross. The centre of the [Schraube:pl] lies there too"),
    "das zweite Holz": "the second [Holz:sg]",
    "die Abstände müssen in beiden stimmen. Darum sind die üblichen in beide Richtungen gleich":
        (
            "the distances must be right in both. That is why the usual ones are the same in both "
            "directions"),
    "die Normalkraft des Stabs, Zug ist positiv":
        "the [Normalkraft:sg] of the [Stab:sg], tension is positive",
    "die Querkraft des Stabs, quer zu seiner Faser":
        "the [Querkraft:sg] of the [Stab:sg], perpendicular to its grain",
    "ein Holz des Stabs": "one [Holz:sg] of the [Stab:sg]",
    "ein Holz des zweiten": "one [Holz:sg] of the second",
    "ein Moment, das die Bolzen drehen; in einem Gelenk null":
        "[Moment:a] that turns the [Schraube:pl]; zero in [Gelenk:a]",
    "je Kombination die Bemessungswerte am Ende des Stabs":
        "for each combination the [Bemessungswert:pl] at the end of the [Stab:sg]",
    (
        "vom Stab aus nach oben gedreht. Bei 90° drückt der Bolzen hier quer zur Faser, wenn er im"
        " Stab längs drückt: das trägt weniger"):
        (
            "rotated upwards from the [Stab:sg]. At 90° the [Schraube:sg] presses perpendicular to"
            " the grain here when it presses along it in the [Stab:sg]: that carries less"),
    (
        "zieht der Stab quer zur Faser, reisst er dieses Holz auf. Sitzen die Bolzen weit genug "
        "vom gezogenen Rand weg, braucht es keine Verstärkung"):
        (
            "if the [Stab:sg] pulls perpendicular to the grain, it splits this [Holz:sg]. If the "
            "[Schraube:pl] sit far enough from the pulled [Rand:sg], no strengthening is needed"),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, neben {zweites}, {b_2:.0f} × {h_2:.0f} mm, unter "
        "{gamma:.0f}°, mit {n} {bolzen} {klasse}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, beside {zweites}, {b_2:.0f} × {h_2:.0f} mm, at "
            "{gamma:.0f}°, with {n} {bolzen} {klasse}."),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zweimal {zweites}, je {b_2:.0f} × {h_2:.0f} mm, "
        "unter {gamma:.0f}°, mit {n} {bolzen} {klasse}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, between two {zweites}, each {b_2:.0f} × {h_2:.0f} mm, "
            "at {gamma:.0f}°, with {n} {bolzen} {klasse}."),
    (
        "V, N und M gelten im Schnittpunkt der Achsen. Dort liegt die Mitte der Bolzen: es gibt "
        "keinen Hebelarm."):
        (
            "V, N and M apply where the [Achse:pl] cross. The centre of the [Schraube:pl] lies "
            "there: there is no [Hebelarm:sg]."),
    (
        "Am Material «{name}» ist f_c,90,d auf {ist:.2f} N/mm² geändert. Das zählt hier nicht: für"
        " diese Lage gilt der Wert der Norm für {sorte}."):
        (
            "In the [Material:sg] “{name}”, f_c,90,d has been changed to {ist:.2f} N/mm². That "
            "does not count here: for this position the value of the [Norm:sg] for {sorte} "
            "applies."),
    "Auf der Seite des Auflagers: an der Ecke reisst der Träger quer zur Faser auf":
        (
            "On the side of the [Auflager:sg]: at the [Ecke:sg] the [Träger:sg] splits "
            "perpendicular to the grain"),
    "Auf der anderen Seite: das Auflager drückt die Ecke zusammen":
        "On the other side: the [Auflager:sg] presses the [Ecke:sg] together",
    "Auflager": "[Auflager:Sg]",
    "Auflager bis Ecke": "[Auflager:Sg] to [Ecke:sg]",
    "Beiwert für die Lage der Fläche": "Factor for the position of the area",
    "Bis zum nächsten Träger": "To the next [Träger:sg]",
    "Bis zur nächsten Fläche": "To the next area",
    "Bis zur nächsten Stütze": "To the next [Stütze:sg]",
    "Breite der Schwelle": "Width of the [Schwelle:sg]",
    "Breite der Stütze, quer zum Träger": "Width of the [Stütze:sg], across the [Träger:sg]",
    "Breite der Stütze, quer zur Schwelle": "Width of the [Stütze:sg], across the [Schwelle:sg]",
    "Breite des Trägers": "Width of the [Träger:sg]",
    "Breite des Unterzugs, längs des Trägers":
        "Width of the downstand [Balken:sg], along the [Träger:sg]",
    "Darf grösser sein": "May be larger",
    "Der Träger liegt mit seiner ganzen Höhe auf": "The [Träger:sg] bears with its full depth",
    "Der Träger selbst, auch sein Kippen am Auflager.":
        "The [Träger:sg] itself, including its overturning at the [Auflager:sg].",
    "Der Unterzug selbst.": "The downstand [Balken:sg] itself.",
    "Die Ausklinkung ist so tief wie der Träger hoch: es bleibt nichts übrig.":
        "The [Ausklinkung:sg] is as deep as the [Träger:sg]: nothing is left.",
    "Die Biegung im Rest des Trägers an der Ecke der Ausklinkung.":
        (
            "The [Biegung:sg] in what is left of the [Träger:sg] at the [Ecke:sg] of the "
            "[Ausklinkung:sg]."),
    "Die Kontaktfläche mit einer Festigkeit, die vom Vorholz abhängt":
        "The contact area with a strength that depends on the projection",
    (
        "Die Norm rechnet eine Ausklinkung nur bis zur halben Trägerhöhe und bis zu einem Abstand "
        "c von 0.4 · h ({stelle}): hier c = {c:.0f} mm, erlaubt sind {bis:.0f} mm."):
        (
            "The [Norm:sg] covers [Ausklinkung:a] only up to half the depth of the [Träger:sg] and"
            " up to a distance c of 0.4 · h ({stelle}): here c = {c:.0f} mm, {bis:.0f} mm is "
            "allowed."),
    "Die Stirn einer Stütze aus Holz: sie wird längs der Faser gedrückt":
        "The end of a [Holz:sg] [Stütze:sg]: it is compressed along the grain",
    (
        "Diese Kraft hebt den Träger ab: das braucht eine Verankerung, und die ist hier nicht "
        "geprüft."):
        (
            "This force lifts the [Träger:sg] off: that needs [Verankerung:a], which is not "
            "checked here."),
    "Druck zwischen den Hölzern": "Compression between the [Holz:pl]",
    "Druckfestigkeit quer zur Faser für dieses Verfahren":
        "[Druckfestigkeit:Sg] perpendicular to the grain for this [Verfahren:sg]",
    "Druckfestigkeit quer zur Faser, am Ende eines Trägers":
        "[Druckfestigkeit:Sg] perpendicular to the grain, at the end of [Träger:a]",
    "Druckfestigkeit quer zur Faser, mit Vorholz auf beiden Seiten":
        "[Druckfestigkeit:Sg] perpendicular to the grain, with a projection on both sides",
    "Ein Holz, das quer zum Träger durchläuft: auch es wird quer zur Faser gedrückt":
        (
            "[Holz:A] that runs through across the [Träger:sg]: it too is compressed perpendicular"
            " to the grain"),
    (
        "Ein Träger aus Holz liegt auf einem Unterzug oder einer Stütze, mit oder ohne "
        "Ausklinkung: für die Auflagerkraft"):
        (
            "A [Holz:sg] [Träger:sg] rests on a downstand [Balken:sg] or [Stütze:a], with or "
            "without [Ausklinkung:a]: for the [Auflagerkraft:sg]"),
    "Eindrückung": "Indentation",
    "Eine Fläche, die in der Faser bis 30 mm weiter reicht, mit einem Beiwert":
        "An area that extends up to 30 mm further along the grain, with a factor",
    "Eine Stütze aus Holz steht auf einem liegenden Holz und drückt es quer zur Faser: für Druck":
        (
            "A [Holz:sg] [Stütze:sg] stands on a horizontal [Holz:sg] and compresses it "
            "perpendicular to the grain: for compression"),
    "Festwert der Holzart": "Constant of the [Holz:sg] species",
    (
        "Für Laubholz nennt die Norm keinen Beiwert ({stelle}): diese Ausklinkung braucht eine "
        "Verstärkung."):
        (
            "For hardwood the [Norm:sg] gives no factor ({stelle}): this [Ausklinkung:sg] needs "
            "strengthening."),
    "Grössere Eindrückungen des Holzes schaden dem Tragwerk nicht: das ist nachgewiesen.":
        (
            "Larger indentations of the [Holz:sg] do not harm the [Tragwerk:sg]: this has been "
            "demonstrated."),
    (
        "Holz bricht quer zur Faser nicht, es drückt sich ein. Wo grössere Eindrückungen dem "
        "Tragwerk nicht schaden, lässt die Norm mehr zu: das muss nachgewiesen sein"):
        (
            "[Holz:Sg] does not break perpendicular to the grain, it gets indented. Where larger "
            "indentations do not harm the [Tragwerk:sg], the [Norm:sg] allows more: this must be "
            "demonstrated"),
    "Höhe der Schwelle": "Depth of the [Schwelle:sg]",
    "Höhe des Trägers": "Depth of the [Träger:sg]",
    "Höhe des Unterzugs": "Depth of the downstand [Balken:sg]",
    "Höhe, die über dem Auflager bleibt": "Depth left above the [Auflager:sg]",
    "Keine Minderung: das Auflager drückt die Ecke zusammen":
        "No reduction: the [Auflager:sg] presses the [Ecke:sg] together",
    "Keine Minderung: die Verstärkung nimmt den Querzug":
        "No reduction: the strengthening takes the [Querzug:sg]",
    "Keine|ausklinkung": "None",
    "Klein halten": "Keep small",
    "Lichter Abstand zum nächsten Träger auf dem Unterzug":
        "Clear distance to the next [Träger:sg] on the downstand [Balken:sg]",
    "Lichter Abstand zur nächsten Kontaktfläche am Träger":
        "Clear distance to the next contact area on the [Träger:sg]",
    "Lichter Abstand zur nächsten Stütze auf der Schwelle":
        "Clear distance to the next [Stütze:sg] on the [Schwelle:sg]",
    "Länge in der Faser, die mitträgt": "Length along the grain that contributes",
    "Längs der Schwelle": "Along the [Schwelle:sg]",
    "Minderung, weil die Ecke das Holz quer zur Faser aufreisst":
        "Reduction because the [Ecke:sg] splits the [Holz:sg] perpendicular to the grain",
    "Mit dem Anhang C": "With Annex C",
    "Mit den Tabellen 6 und 7": "With Tables 6 and 7",
    "Mit den gewöhnlichen Werten": "With the usual values",
    (
        "Mit den höheren Werten: nur, wo nachgewiesen ist, dass grössere Eindrückungen dem "
        "Tragwerk nicht schaden"):
        (
            "With the higher values: only where it has been demonstrated that larger indentations "
            "do not harm the [Tragwerk:sg]"),
    (
        "Neben der Fläche geht das Holz nicht auf beiden Seiten mindestens 100 mm weiter: es gilt "
        "der allgemeine Wert."):
        (
            "Beside the area the [Holz:sg] does not continue at least 100 mm on both sides: the "
            "general value applies."),
    "Quer zur Schwelle": "Across the [Schwelle:sg]",
    "Querkraft an der Ausklinkung": "[Querkraft:Sg] at the [Ausklinkung:sg]",
    "Querkraft, die der Rest des Trägers trägt":
        "[Querkraft:Sg] carried by what is left of the [Träger:sg]",
    "Querzug gegen Widerstand der Verstärkung":
        "[Querzug:Sg] against [Widerstand:sg] of the strengthening",
    "Schnitt quer zum Träger": "[Schnitt:Sg] across the [Träger:sg]",
    "Schnitt quer zur Schwelle": "[Schnitt:Sg] across the [Schwelle:sg]",
    "Schwelle": "[Schwelle:Sg]",
    "So weit geht die Schwelle neben der Stütze weiter":
        "How far the [Schwelle:sg] continues beside the [Stütze:sg]",
    "Stirn": "End face",
    "Stütze quer zum Träger": "[Stütze:Sg] across the [Träger:sg]",
    (
        "Stütze {b:.0f} × {h:.0f} mm aus {holz} auf einer Schwelle {b_2:.0f} × {h_2:.0f} mm aus "
        "{holz_2}. N wirkt in der Achse der Stütze."):
        (
            "[Stütze:Sg] {b:.0f} × {h:.0f} mm of {holz} on [Schwelle:a] {b_2:.0f} × {h_2:.0f} mm "
            "of {holz_2}. N acts on the [Achse:sg] of the [Stütze:sg]."),
    "Tiefe der Ausklinkung": "Depth of the [Ausklinkung:sg]",
    "Tiefe der Stütze, längs der Schwelle": "Depth of the [Stütze:sg], along the [Schwelle:sg]",
    "Unterzug": "Downstand [Balken:sg]",
    "Unterzug, Breite": "Downstand [Balken:sg], width",
    "Unterzug, Höhe": "Downstand [Balken:sg], depth",
    "Unterzug, Vorholz links": "Downstand [Balken:sg], projection left",
    "Unterzug, Vorholz rechts": "Downstand [Balken:sg], projection right",
    "Vom Rand der Fläche bis zum Ende des Trägers":
        "From the [Rand:sg] of the area to the end of the [Träger:sg]",
    "Vom Rand des Auflagers bis zur Ecke der Ausklinkung":
        "From the [Rand:sg] of the [Auflager:sg] to the [Ecke:sg] of the [Ausklinkung:sg]",
    "Von der Auflagerkraft bis zur Ecke der Ausklinkung":
        "From the [Auflagerkraft:sg] to the [Ecke:sg] of the [Ausklinkung:sg]",
    "Vorholz": "Projection",
    "Vorholz der Schwelle links der Stütze":
        "Projection of the [Schwelle:sg] to the left of the [Stütze:sg]",
    "Vorholz der Schwelle rechts der Stütze":
        "Projection of the [Schwelle:sg] to the right of the [Stütze:sg]",
    "Vorholz des Unterzugs auf der anderen Seite des Trägers":
        "Projection of the downstand [Balken:sg] on the other side of the [Träger:sg]",
    "Vorholz des Unterzugs auf der einen Seite des Trägers":
        "Projection of the downstand [Balken:sg] on one side of the [Träger:sg]",
    "Vorholz links": "Projection left",
    "Vorholz rechts": "Projection right",
    "Was den Träger seitlich hält, und eine Kraft, die ihn abhebt.":
        "What holds the [Träger:sg] sideways, and a force that lifts it off.",
    "Was die Kontaktfläche trägt, quer zur Faser gedrückt":
        "What the contact area carries, compressed perpendicular to the grain",
    "Was die Stirn trägt, längs der Faser gedrückt":
        "What the end face carries, compressed along the grain",
    "Was die Stütze seitlich hält, und eine Kraft, die sie abhebt.":
        "What holds the [Stütze:sg] sideways, and a force that lifts it off.",
    "Was die Verstärkung quer zur Faser halten muss":
        "What the strengthening has to hold perpendicular to the grain",
    "Was die wirksame Fläche trägt, quer zur Faser gedrückt":
        "What the effective area carries, compressed perpendicular to the grain",
    "Was unter der Schwelle liegt.": "What lies under the [Schwelle:sg].",
    (
        "Wie die Verstärkung eingebaut ist: dicht an der Ecke und mindestens über 70 % der "
        "Trägerhöhe."):
        (
            "How the strengthening is installed: close to the [Ecke:sg] and over at least 70 % of "
            "the depth of the [Träger:sg]."),
    "Zug hebt die Stütze ab: das braucht eine Verankerung, und die ist hier nicht geprüft.":
        (
            "Tension lifts the [Stütze:sg] off: that needs [Verankerung:a], which is not checked "
            "here."),
    (
        "an der Ecke zieht die Auflagerkraft das Holz quer zur Faser auf. Schon eine kleine "
        "Ausklinkung kostet darum viel"):
        (
            "at the [Ecke:sg] the [Auflagerkraft:sg] pulls the [Holz:sg] apart perpendicular to "
            "the grain. Even a small [Ausklinkung:sg] therefore costs a lot"),
    (
        "beide stehen in der Norm. Mit dem Anhang C zählt eine etwas längere Fläche mit einem "
        "kleineren Wert: das hilft bei kurzen Auflagern"):
        (
            "both are in the [Norm:sg]. With Annex C a slightly longer area counts with a smaller "
            "value: this helps with short [Auflager:pl]"),
    "der Rest des Trägers": "what is left of the [Träger:sg]",
    "der Träger": "the [Träger:sg]",
    (
        "der Träger, der hier endet oder durchläuft. Geprüft ist nur sein Auflager, nicht seine "
        "Biegung im Feld"):
        (
            "the [Träger:sg] that ends here or runs through. Only its [Auflager:sg] is checked, "
            "not its [Biegung:sg] in the [Feld:sg]"),
    "der Unterzug": "the downstand [Balken:sg]",
    (
        "die Norm rechnet nur Ausklinkungen bis zur halben Höhe, mit der Auflagerkraft höchstens "
        "0.4 · h neben der Ecke"):
        (
            "the [Norm:sg] covers only [Ausklinkung:pl] up to half the depth, with the "
            "[Auflagerkraft:sg] at most 0.4 · h from the [Ecke:sg]"),
    (
        "die Normalkraft, Druck ist negativ. Zug hebt die Stütze ab: das prüft die App nicht und "
        "sagt es"):
        (
            "the [Normalkraft:sg], compression is negative. Tension lifts the [Stütze:sg] off: the"
            " app does not check that and says so"),
    "die Schwelle": "the [Schwelle:sg]",
    "die Stirn der Stütze": "the end face of the [Stütze:sg]",
    (
        "die Stütze drückt mit ihrer Stirn längs der Faser: dort trägt sie viel mehr als die "
        "Schwelle quer dazu"):
        (
            "the [Stütze:sg] presses with its end face along the grain: there it carries much more"
            " than the [Schwelle:sg] does across it"),
    "die Verstärkung": "the strengthening",
    "einen Unterzug drückt der Träger quer zur Faser, eine Stütze an ihrer Stirn":
        (
            "the [Träger:sg] compresses a downstand [Balken:sg] perpendicular to the grain, "
            "[Stütze:a] at its end face"),
    (
        "etwa Vollgewindeschrauben dicht an der Ecke, senkrecht zur Faser. Ihren Widerstand gibt "
        "der Hersteller an"):
        (
            "for example [Vollgewindeschraube:pl] close to the [Ecke:sg], perpendicular to the "
            "grain. The manufacturer gives their [Widerstand:sg]"),
    (
        "geht das Holz auf beiden Seiten mindestens 100 mm weiter, helfen die Fasern daneben mit, "
        "und es trägt mehr"):
        (
            "if the [Holz:sg] continues at least 100 mm on both sides, the fibres beside it help, "
            "and it carries more"),
    "hier drückt das Auflager die Ecke zusammen: es zählt nur, dass der Träger weniger hoch ist":
        (
            "here the [Auflager:sg] presses the [Ecke:sg] together: all that counts is that the "
            "[Träger:sg] is less deep"),
    "ist eines der Hölzer schmaler, drückt es nur dort, wo beide liegen":
        "if one of the [Holz:pl] is narrower, it presses only where both lie",
    "je Kombination der Bemessungswert der ganzen Kraft, die der Träger hier abgibt":
        (
            "per combination, the [Bemessungswert:sg] of the full force the [Träger:sg] transfers "
            "here"),
    "je Kombination der Bemessungswert in der Achse der Stütze":
        "per combination, the [Bemessungswert:sg] on the [Achse:sg] of the [Stütze:sg]",
    "nach unten positiv. Eine, die den Träger abhebt, prüft die App nicht und sagt es":
        (
            "positive downwards. The app does not check one that lifts the [Träger:sg] off, and "
            "says so"),
    "Überstand": "Projection",
    "Überstand des Trägers über das Auflager hinaus":
        "Projection of the [Träger:sg] beyond the [Auflager:sg]",
    "Auflagerlänge": "[Auflager:Sg] length",
    "Auflagerlänge, längs des Trägers": "[Auflager:Sg] length, along the [Träger:sg]",
    (
        "Der Träger kann höchstens auf der ganzen Breite des Unterzugs aufliegen: {ist:.0f} mm "
        "Auflagerlänge auf {bis:.0f} mm."):
        (
            "The [Träger:sg] can rest at most on the full width of the downstand [Balken:sg]: "
            "{ist:.0f} mm [Auflager:sg] length on {bis:.0f} mm."),
    (
        "Träger {b:.0f} × {h:.0f} mm aus {holz}, {l:.0f} mm aufgelegt auf eine {b_S:.0f} mm breite"
        " Stütze aus {holz_2}. V ist die ganze Kraft, die er hier abgibt."):
        (
            "[Träger:Sg] {b:.0f} × {h:.0f} mm of {holz}, resting over {l:.0f} mm on a {b_S:.0f} mm"
            " wide [Stütze:sg] of {holz_2}. V is the full force it transfers here."),
    (
        "Träger {b:.0f} × {h:.0f} mm aus {holz}, {l:.0f} mm aufgelegt auf einen Unterzug {b_2:.0f}"
        " × {h_2:.0f} mm aus {holz_2}. V ist die ganze Kraft, die er hier abgibt."):
        (
            "[Träger:Sg] {b:.0f} × {h:.0f} mm of {holz}, resting over {l:.0f} mm on a downstand "
            "[Balken:sg] {b_2:.0f} × {h_2:.0f} mm of {holz_2}. V is the full force it transfers "
            "here."),
    "Unterlage": "Rests on",
    "geht der Träger mindestens 100 mm über das Auflager hinaus, trägt Vollholz mehr":
        (
            "if the [Träger:sg] extends at least 100 mm beyond the [Auflager:sg], solid [Holz:sg] "
            "carries more"),
    "Auf dieser Länge kann das Holz vor der Strebe abscheren":
        "Over this length, the [Holz:sg] in front of the [Druckstrebe:sg] can fail in [Schub:sg]",
    "Beide Einschnitte zusammen": "Both cuts together",
    "Breite der Strebe": "Width of the [Druckstrebe:sg]",
    "Breite des Gurts": "Width of the chord",
    "Das Vorholz ist zu kurz: mindestens {ab:.0f} mm ({stelle}).":
        "The projection is too short: at least {ab:.0f} mm ({stelle}).",
    (
        "Der Einschnitt ist länger, als die Strebe breit auf dem Gurt steht: weniger tief "
        "schneiden oder eine höhere Strebe wählen."):
        (
            "The cut is longer than the length over which the [Druckstrebe:sg] stands on the "
            "chord: cut less deep or choose a deeper [Druckstrebe:sg]."),
    (
        "Der Gurt neben dem Einschnitt, und was die Kraft quer zu ihm hält: sein Auflager gehört "
        "unter den Schnittpunkt der Achsen."):
        (
            "The chord beside the cut, and what holds the force perpendicular to it: its "
            "[Auflager:sg] belongs under the point where the [Achse:pl] meet."),
    "Der hintere Einschnitt muss mehr als {um:.0f} mm tiefer sein als der vordere ({stelle}).":
        "The rear cut must be more than {um:.0f} mm deeper than the front one ({stelle}).",
    "Die Strebe selbst, auch ihr Knicken.":
        "The [Druckstrebe:sg] itself, including its [Knicken:sg].",
    "Doppelt": "Double",
    "Druck am Versatz": "Compression at the [Versatz:sg]",
    "Druckfestigkeit schräg zur Faser, Holz auf Holz":
        "[Druckfestigkeit:Sg] at an inclination to the grain, [Holz:sg] on [Holz:sg]",
    (
        "Ein Einschnitt von {ist:.0f} mm ist zu tief: hier sind höchstens {bis:.0f} mm erlaubt "
        "({stelle})."):
        "A cut of {ist:.0f} mm is too deep: at most {bis:.0f} mm is allowed here ({stelle}).",
    "Ein Einschnitt vorn an der Strebe": "One cut at the front of the [Druckstrebe:sg]",
    "Eine Strebe aus Holz drückt in einem Einschnitt auf einen Gurt, nur über Kontakt: für Druck":
        (
            "A [Holz:sg] [Druckstrebe:sg] presses on a chord in a cut, by contact only: for "
            "compression"),
    "Einfach": "Single",
    "Einschnitt": "Cut",
    "Gurt": "Chord",
    "Gurt am Versatz": "Chord at the [Versatz:sg]",
    "Höhe der Strebe, quer zu ihrer Achse":
        "Depth of the [Druckstrebe:sg], perpendicular to its [Achse:sg]",
    "Höhe des Gurts": "Depth of the chord",
    "Höhe, die unter dem Einschnitt bleibt": "Depth that remains below the cut",
    "Kraft in der Strebe, bei der das Vorholz abschert":
        "Force in the [Druckstrebe:sg] at which the projection fails in [Schub:sg]",
    "Länge, auf der das Vorholz abschert": "Length over which the projection fails in [Schub:sg]",
    "Moment, weil der Zug in der Achse des ganzen Gurts angreift":
        "[Moment:Sg], because the tension acts in the [Achse:sg] of the full chord",
    "Restquerschnitt": "Remaining [Querschnitt:sg]",
    "Schnitt quer zum Gurt": "[Schnitt:Sg] perpendicular to the chord",
    "Strebe": "[Druckstrebe:Sg]",
    (
        "Strebe {b:.0f} × {d:.0f} mm aus {holz}, unter {beta:.0f}° auf einem Gurt {b_2:.0f} × "
        "{h:.0f} mm aus {holz_2}. N ist die Kraft in der Strebe."):
        (
            "[Druckstrebe:Sg] {b:.0f} × {d:.0f} mm of {holz}, at {beta:.0f}° on a chord {b_2:.0f} "
            "× {h:.0f} mm of {holz_2}. N is the force in the [Druckstrebe:sg]."),
    "Tiefe des Einschnitts": "Depth of the cut",
    "Tiefe des hinteren Einschnitts": "Depth of the rear cut",
    "Tiefe des vorderen Einschnitts": "Depth of the front cut",
    "Tiefe hinten": "Depth, rear",
    "Tiefe vorn": "Depth, front",
    "Vorholz des Gurts, von seinem Ende bis zum Einschnitt":
        "Projection of the chord, from its end to the cut",
    "Was der Gurt unter der ganzen Strebe trägt":
        "What the chord carries under the full [Druckstrebe:sg]",
    "Was die Stirn des Einschnitts trägt": "What the end face of the cut carries",
    "Was die Strebe seitlich hält und gegen Abheben sichert, etwa ein Bolzen.":
        (
            "What holds the [Druckstrebe:sg] sideways and secures it against uplift, for example a"
            " [Schraube:sg]."),
    "Widerstandsmoment des Restquerschnitts":
        "[Widerstandsmoment:Sg] of the remaining [Querschnitt:sg]",
    "Winkel zum Gurt": "Inclination to the chord",
    "Winkel zwischen Strebe und Gurt": "Inclination between [Druckstrebe:sg] and chord",
    "Winkel zwischen der Kraft und der Faser an der Stirn":
        "Inclination between the force and the grain at the end face",
    (
        "Zug zieht die Strebe aus dem Versatz: das braucht eine andere Verbindung, und die ist "
        "hier nicht geprüft."):
        (
            "Tension pulls the [Druckstrebe:sg] out of the [Versatz:sg]: that needs a different "
            "connection, and it is not checked here."),
    "Zug, den die Strebe in den Gurt bringt":
        "Tension that the [Druckstrebe:sg] brings into the chord",
    "Zwei Einschnitte hintereinander, der hintere tiefer: für grössere Kräfte":
        "Two cuts one behind the other, the rear one deeper: for larger forces",
    (
        "das Holz zwischen dem Einschnitt und dem Ende des Gurts. Ist es zu kurz, schert es ab; "
        "die Norm verlangt mindestens 150 mm"):
        (
            "the [Holz:sg] between the cut and the end of the chord. If it is too short, it fails "
            "in [Schub:sg]; the [Norm:sg] requires at least 150 mm"),
    "das Vorholz, auf Abscheren": "the projection, in [Schub:sg]",
    "der Gurt unter der Strebe": "the chord under the [Druckstrebe:sg]",
    "der Rest des Gurts am Einschnitt": "the rest of the chord at the cut",
    (
        "die Normalkraft, Druck ist negativ. Zug zieht die Strebe heraus: das prüft die App nicht "
        "und sagt es"):
        (
            "the [Normalkraft:sg], compression is negative. Tension pulls the [Druckstrebe:sg] "
            "out: the app does not check that and says so"),
    "die Stirn des Einschnitts, im Gurt": "the end face of the cut, in the chord",
    "die Stirn des Einschnitts, in der Strebe": "the end face of the cut, in the [Druckstrebe:sg]",
    (
        "die hintere Stirn steht rechtwinklig zur Strebe. Beide drücken zusammen, dafür müssen sie"
        " genau passen"):
        (
            "the rear end face is perpendicular to the [Druckstrebe:sg]. Both press together, so "
            "they must fit exactly"),
    (
        "ein einfacher Einschnitt geht höchstens auf ein Viertel der Höhe, bei steilen Streben auf"
        " ein Sechstel"):
        (
            "a single cut goes at most to a quarter of the depth, for steep [Druckstrebe:pl] to a "
            "sixth"),
    "unter dem Einschnitt bleibt weniger Holz für den Zug, den die Strebe in den Gurt bringt":
        (
            "below the cut less [Holz:sg] remains for the tension that the [Druckstrebe:sg] brings"
            " into the chord"),
    (
        "zwischen den Achsen der beiden Hölzer. Je flacher die Strebe, desto mehr schiebt sie das "
        "Holz davor weg"):
        (
            "between the [Achse:pl] of the two pieces. The flatter the [Druckstrebe:sg], the more "
            "it pushes away the [Holz:sg] in front of it"),
    "je Kombination der Bemessungswert in der Achse der Strebe":
        "per combination, the [Bemessungswert:sg] on the [Achse:sg] of the [Druckstrebe:sg]",
    (
        "die Stirn halbiert den stumpfen Winkel zwischen Strebe und Gurt: so drückt sie auf beide "
        "Hölzer gleich schräg"):
        (
            "the end face halves the obtuse inclination between [Druckstrebe:sg] and chord: this "
            "way it presses on both pieces equally inclined"),
    "Ab der Oberfläche, neben der Bewehrung des Fundaments; ein Haken zählt nicht":
        (
            "From the surface, next to the [Bewehrung:sg] of the [Fundament:sg]; a hook does not "
            "count"),
    "Abstand der Anker": "Spacing of the [Ankerschraube:pl]",
    "Abstand der Anker untereinander, längs des Flanschs":
        "Spacing of the [Ankerschraube:pl] from each other, along the [Flansch:sg]",
    "Abstand der Anker vom Rand der Platte, in der Richtung des Stegs":
        (
            "Distance of the [Ankerschraube:pl] from the [Rand:sg] of the [Fussplatte:sg], in the "
            "direction of the [Steg:sg]"),
    "Abstand vom Rand": "Distance from the [Rand:sg]",
    "Abstand zur Bewehrung": "Distance to the [Bewehrung:sg]",
    "Als Bemessungswert, für Stahl und Beton, mit diesen Abständen und Rändern":
        (
            "As [Bemessungswert:a], for the steel and the [Beton:sg], with these spacings and "
            "[Rand:pl]"),
    "Am Flansch, auf der Seite der Anker.":
        "At the [Flansch:sg], on the side of the [Ankerschraube:pl].",
    "Am stärker belasteten Flansch zusammen": "Together at the more heavily loaded [Flansch:sg]",
    "Anker auf Zug": "[Ankerschraube:Pl] in tension",
    "Anker je Seite der Stütze": "[Ankerschraube:Pl] per side of the [Stütze:sg]",
    "Ankerschraube": "[Ankerschraube:Sg]",
    "Auf der anderen Seite stehen gleich viele": "There are just as many on the other side",
    "Beide Flansche drücken, der eine mehr.": "Both [Flansch:pl] press, one of them more.",
    "Beide Flansche drücken: Die Anker bekommen keinen Zug.":
        "Both [Flansch:pl] press: the [Ankerschraube:pl] get no tension.",
    (
        "Biegesteif: eine Fussplatte auf Mörtel, mit Ankern auf beiden Seiten der Stütze, für "
        "Druck, Zug, Querkraft und Moment"):
        (
            "Rigid: [Fussplatte:a] on [Mörtel:sg], with [Ankerschraube:pl] on both sides of the "
            "[Stütze:sg], for compression, tension, [Querkraft:sg] and [Moment:sg]"),
    "Biegung der Fussplatte": "[Biegung:Sg] of the [Fussplatte:sg]",
    "Breite der Platte, die den Zug zum Flansch trägt: je Anker unter 45°":
        (
            "Width of the [Fussplatte:sg] that carries the tension to the [Flansch:sg]: at 45° for"
            " each [Ankerschraube:sg]"),
    (
        "Das Gewinde hält. Was eine Ankerschraube aus dem Beton reisst, sagen SIA 262 und SIA 263 "
        "nicht ({stelle}): das ist hier nicht geprüft."):
        (
            "The thread holds. What pulls [Ankerschraube:a] out of the [Beton:sg] is not covered "
            "by SIA 262 and SIA 263 ({stelle}): this is not checked here."),
    "Die Anker gehen durch den ganzen Beton: l_v muss weniger als {bis:.0f} mm sein.":
        (
            "The [Ankerschraube:pl] go through the entire [Beton:sg]: l_v must be less than "
            "{bis:.0f} mm."),
    (
        "Die Anker sind gerippte Stäbe aus {stahl} mit geschnittenem Gewinde. Verankert wird ihre "
        "Fliessgrenze, nicht nur der Zug, der wirkt: der Stahl gibt so vor dem Beton nach "
        "({stelle})."):
        (
            "The [Ankerschraube:pl] are ribbed bars made of {stahl} with a cut thread. Their "
            "[Fliessgrenze:sg] is anchored, not only the tension that acts: this way the steel "
            "yields before the [Beton:sg] ({stelle})."),
    (
        "Die Anker stehen breiter als der Flansch: bei {n} je Seite darf p_A höchstens {bis:.0f} "
        "mm sein."):
        (
            "The [Ankerschraube:pl] stand wider than the [Flansch:sg]: with {n} per side, p_A may "
            "be at most {bis:.0f} mm."),
    "Die Anker stehen zu nah am Rand der Platte: b_p muss mindestens {ab:.0f} mm sein.":
        (
            "The [Ankerschraube:pl] are too close to the [Rand:sg] of the [Fussplatte:sg]: b_p "
            "must be at least {ab:.0f} mm."),
    (
        "Die Anker stehen zu nah: {zeichen} muss für {groesse} mindestens {ab:.0f} mm sein "
        "({stelle})."):
        (
            "The [Ankerschraube:pl] are too close: {zeichen} must be at least {ab:.0f} mm for "
            "{groesse} ({stelle})."),
    (
        "Die Knagge gibt V tiefer ab, als es ankommt. Das Moment daraus hält dieser Druck nicht im"
        " Gleichgewicht: es bräuchte Anker auf Zug, und die sind hier nicht geprüft. Dafür gibt es"
        " den eingespannten Stützenfuss."):
        (
            "The [Knagge:sg] passes V on lower down than it arrives. This compression does not "
            "balance the resulting [Moment:sg]: [Ankerschraube:pl] in tension would be needed, and"
            " they are not checked here. For that there is the fixed [Stützenfuss:sg]."),
    "Die Knagge {profil} stösst an die Anker.":
        "The [Knagge:sg] {profil} collides with the [Ankerschraube:pl].",
    (
        "Die Platte hält die Anker allein, als Kragarm ab dem Flansch. Ihr Rand muss sich dafür "
        "nicht abstützen: darum keine Hebelkräfte in den Ankern."):
        (
            "The [Fussplatte:sg] holds the [Ankerschraube:pl] on its own, as [Kragarm:a] from the "
            "[Flansch:sg]. Its [Rand:sg] need not rest on anything for this: hence no prying "
            "forces in the [Ankerschraube:pl]."),
    (
        "Die Querbewehrung am Stoss der Anker ({stelle}), und wie das Fundament ihren Zug "
        "weiterträgt."):
        (
            "The transverse [Bewehrung:sg] at the splice of the [Ankerschraube:pl] ({stelle}), and"
            " how the [Fundament:sg] carries their tension onwards."),
    "Die Stäbe liegen auseinander: um ihren Achsabstand länger":
        "The bars lie apart: longer by the distance between their [Achse:pl]",
    "Die ganze Platte hebt ab: Unter ihr drückt nichts.":
        "The whole [Fussplatte:sg] lifts off: nothing presses under it.",
    "Druck unter dem Flansch": "Compression under the [Flansch:sg]",
    "Druck unter dem Flansch, im Gleichgewicht mit den Ankern":
        "Compression under the [Flansch:sg], in [Gleichgewicht:sg] with the [Ankerschraube:pl]",
    "Druck unter dem stärker belasteten Flansch":
        "Compression under the more heavily loaded [Flansch:sg]",
    "C am Flansch [kN]": "C at the [Flansch:sg] [kN]",
    "Durchmesser des gerippten Stabs": "Diameter of the ribbed bar",
    "Ein Betonstahl mit Gewinde, der mit der Bewehrung des Fundaments übergreift":
        (
            "[Betonstahl:A] bar with a thread that laps with the [Bewehrung:sg] of the "
            "[Fundament:sg]"),
    "Ein Flansch drückt, auf der anderen Seite ziehen die Anker.":
        "One [Flansch:sg] presses, on the other side the [Ankerschraube:pl] pull.",
    "Ein Gewinde {groesse} passt nicht auf einen Stab ⌀{D:.0f}: er muss mindestens so dick sein.":
        "A thread {groesse} does not fit on a bar ⌀{D:.0f}: the bar must be at least as thick.",
    "Ein Moment um die schwache Achse und eine Querkraft längs der Flansche.":
        "[Moment:A] about the weak [Achse:sg] and [Querkraft:a] along the [Flansch:pl].",
    "Ein Produkt mit seinem Widerstand im Beton, als Bemessungswert vom Hersteller":
        (
            "A product with its [Widerstand:sg] in the [Beton:sg], as [Bemessungswert:a] from the "
            "manufacturer"),
    "Gerippter Stab": "Ribbed bar",
    "Gewinde des Ankers": "Thread of the [Ankerschraube:sg]",
    "Kraft je Länge an einem Flansch, aus dem Moment":
        "Force per length at one [Flansch:sg], from the [Moment:sg]",
    "Lichter Abstand der Anker zu den Stäben im Fundament":
        "Clear distance of the [Ankerschraube:pl] to the bars in the [Fundament:sg]",
    "Länge der Anker im Beton": "Length of the [Ankerschraube:pl] in the [Beton:sg]",
    "Länge der Anker im Beton, gerade":
        "Length of the [Ankerschraube:pl] in the [Beton:sg], straight",
    "Länge im Beton": "Length in the [Beton:sg]",
    "Längs des Flanschs": "Along the [Flansch:sg]",
    "M unter der Platte [kNm]": "M under the [Fussplatte:sg] [kNm]",
    "Moment in der Platte am Flansch": "[Moment:Sg] in the [Fussplatte:sg] at the [Flansch:sg]",
    "Moment unter der Platte, mit dem der Knagge":
        "[Moment:Sg] under the [Fussplatte:sg], including that of the [Knagge:sg]",
    "Moment, das die Platte plastisch trägt":
        "[Moment:Sg] that the [Fussplatte:sg] carries plastically",
    (
        "N und M gehen als Kräftepaar in den Beton: Druck unter einem Flansch, Zug in den Ankern "
        "der anderen Seite. Was unter dem Steg drückt, zählt nicht."):
        (
            "N and M go into the [Beton:sg] as a couple: compression under one [Flansch:sg], "
            "tension in the [Ankerschraube:pl] on the other side. What presses under the [Steg:sg]"
            " does not count."),
    "Nach Datenblatt": "According to data sheet",
    "Nach dem Datenblatt des Ankers.": "According to the data sheet of the [Ankerschraube:sg].",
    "Naht am Flansch der Stütze": "[Naht:Sg] at the [Flansch:sg] of the [Stütze:sg]",
    "Naht am Steg der Stütze": "[Naht:Sg] at the [Steg:sg] of the [Stütze:sg]",
    (
        "Neben den Ankern bleibt kein Platz für die Stäbe des Fundaments: p_A muss mehr als "
        "{ab:.0f} mm sein."):
        (
            "There is no room next to the [Ankerschraube:pl] for the bars of the [Fundament:sg]: "
            "p_A must be more than {ab:.0f} mm."),
    "Null, wo sie sich berühren; über 50 mm oder 4 · Ø wird der Stoss länger":
        "Zero where they touch; beyond 50 mm or 4 · Ø the splice gets longer",
    "Nötige gegen vorhandene Länge im Beton": "Required versus available length in the [Beton:sg]",
    "Ob der Widerstand aus dem Datenblatt für diese Abstände, Ränder und diesen Beton gilt.":
        (
            "Whether the [Widerstand:sg] from the data sheet applies to these spacings, [Rand:pl] "
            "and this [Beton:sg]."),
    "Resultierende je Länge am Steg": "Resultant per length at the [Steg:sg]",
    "Stosslänge mit der Bewehrung des Fundaments":
        "Lap length with the [Bewehrung:sg] of the [Fundament:sg]",
    "Unter dem Gewinde, mindestens so dick wie dieses": "Below the thread, at least as thick as it",
    "Von der Achse der Stütze zu den Ankern":
        "From the [Achse:sg] of the [Stütze:sg] to the [Ankerschraube:pl]",
    "Von der Achse der Stütze zur Mitte des Drucks":
        "From the [Achse:sg] of the [Stütze:sg] to the centre of the compression",
    "Was das Gewinde eines Ankers trägt": "What the thread of [Ankerschraube:a] carries",
    "Was der Streifen unter einem Flansch trägt": "What the strip under one [Flansch:sg] carries",
    "Widerstand der Anker nach: {quelle}.":
        "[Widerstand:Sg] of the [Ankerschraube:pl] according to: {quelle}.",
    "Widerstand je Anker": "[Widerstand:Sg] per [Ankerschraube:sg]",
    "Wie weit sich der Fuss verdreht: ganz starr ist er nie.":
        "How far the base rotates: it is never perfectly rigid.",
    (
        "Zug am Fuss braucht Anker, und die sind hier nicht geprüft: Dafür gibt es den "
        "eingespannten Stützenfuss."):
        (
            "Tension at the base needs [Ankerschraube:pl], and they are not checked here: for that"
            " there is the fixed [Stützenfuss:sg]."),
    "Zug der Anker auf einer Seite, mit dem Zug der Stütze":
        "Tension of the [Ankerschraube:pl] on one side, with the tension of the [Stütze:sg]",
    "Zug der Anker auf einer Seite: was der Druck der Stütze nicht hält":
        (
            "Tension of the [Ankerschraube:pl] on one side: what the compression of the "
            "[Stütze:sg] does not hold"),
    "T der Anker [kN]": "T of the [Ankerschraube:pl] [kN]",
    "Zug einer Ankerreihe: die Stütze zieht, und unter ihr drückt nichts":
        (
            "Tension of one row of [Ankerschraube:pl]: the [Stütze:sg] pulls, and nothing presses "
            "under it"),
    "Zug gegen Widerstand": "Tension versus [Widerstand:sg]",
    "Zug je Anker": "Tension per [Ankerschraube:sg]",
    "Zugfestigkeit des Betonstahls, mindestens":
        "[Zugfestigkeit:Sg] of the [Betonstahl:sg], at least",
    "Zugwiderstand je Anker nach Datenblatt":
        "Tension [Widerstand:sg] per [Ankerschraube:sg] according to the data sheet",
    "Zum Widerstand der Anker fehlt noch, woher er kommt.":
        "For the [Widerstand:sg] of the [Ankerschraube:pl], its source is still missing.",
    (
        "Zwischen Flansch und Ankern ist zu wenig Platz: e_A darf höchstens {bis:.0f} mm sein, "
        "oder die Platte wird länger."):
        (
            "There is too little room between the [Flansch:sg] and the [Ankerschraube:pl]: e_A may"
            " be at most {bis:.0f} mm, or the [Fussplatte:sg] gets longer."),
    (
        "ausserhalb des Flanschs und nicht breiter als er: nur so trägt die Platte ihren Zug zur "
        "Stütze"):
        (
            "outside the [Flansch:sg] and not wider than it: only then does the [Fussplatte:sg] "
            "carry their tension to the [Stütze:sg]"),
    (
        "das Moment um die starke Achse; sein Vorzeichen spielt keine Rolle, weil auf beiden "
        "Seiten gleich viele Anker stehen"):
        (
            "the [Moment:sg] about the strong [Achse:sg]; its sign does not matter, because there "
            "are equally many [Ankerschraube:pl] on both sides"),
    (
        "die Normalkraft, Druck ist negativ. Der kleinste Druck gibt oft den grössten Zug in den "
        "Ankern: es braucht auch diese Kombination"):
        (
            "the [Normalkraft:sg], compression is negative. The smallest compression often gives "
            "the largest tension in the [Ankerschraube:pl]: this combination is needed too"),
    (
        "die Normalkraft, Druck ist negativ. Zug braucht Anker im Beton: dafür gibt es den "
        "eingespannten Stützenfuss"):
        (
            "the [Normalkraft:sg], compression is negative. Tension needs [Ankerschraube:pl] in "
            "the [Beton:sg]: for that there is the fixed [Stützenfuss:sg]"),
    "die Querkraft längs des Stegs; ihr Vorzeichen spielt keine Rolle":
        "the [Querkraft:sg] along the [Steg:sg]; its sign does not matter",
    (
        "ein Betonstahl mit Gewinde, der gerade im Fundament steckt und neben einem Stab der "
        "Bewehrung liegt. Er braucht viel Tiefe: der Stahl muss fliessen, bevor er aus dem Beton "
        "reisst"):
        (
            "[Betonstahl:a] bar with a thread that sits straight in the [Fundament:sg], next to a "
            "bar of the [Bewehrung:sg]. It needs a lot of depth: the steel has to yield before it "
            "tears out of the [Beton:sg]"),
    (
        "für ein Produkt. Sein Widerstand gilt für Stahl und Beton zusammen und hängt an Abständen"
        " und Rändern"):
        (
            "for a product. Its [Widerstand:sg] applies to steel and [Beton:sg] together and "
            "depends on spacings and [Rand:pl]"),
    (
        "geprüft ist nur ihr Gewinde. Was sie im Beton hält, bleibt offen: SIA 262 und SIA 263 "
        "sagen es nicht"):
        (
            "only its thread is checked. What holds it in the [Beton:sg] stays open: SIA 262 and "
            "SIA 263 do not say"),
    (
        "in der Richtung des Stegs. Je länger, desto weiter aussen stehen die Anker und desto "
        "weniger ziehen sie – aber desto mehr biegt sich die Platte"):
        (
            "in the direction of the [Steg:sg]. The longer it is, the further out the "
            "[Ankerschraube:pl] stand and the less they pull – but the more the [Fussplatte:sg] "
            "bends"),
    "sie halten nur Zug, nie V": "they hold only tension, never V",
    (
        "sie muss zwei Dinge halten: den Druck neben dem einen Flansch und den Zug der Anker neben"
        " dem anderen"):
        (
            "it has to hold two things: the compression next to one [Flansch:sg] and the tension "
            "of the [Ankerschraube:pl] next to the other"),
    (
        "{stuetze} auf einer Fussplatte {h_p:.0f} × {b_p:.0f} × {t:.0f} mm, auf {t_m:.0f} mm "
        "Mörtel, mit {n} Ankern {groesse} auf jeder Seite. N, V und M gelten an der Unterkante der"
        " Platte, V längs des Stegs und M um die starke Achse."):
        (
            "{stuetze} on [Fussplatte:a] {h_p:.0f} × {b_p:.0f} × {t:.0f} mm, on {t_m:.0f} mm of "
            "[Mörtel:sg], with {n} [Ankerschraube:pl] {groesse} on each side. N, V and M apply at "
            "the underside of the [Fussplatte:sg], V along the [Steg:sg] and M about the strong "
            "[Achse:sg]."),
    "Mit Kopf oder Ankerplatte im Beton: was der Beton hält, bleibt offen":
        "With a head or a steel disc in the [Beton:sg]: what the [Beton:sg] holds stays open",
    "Vom Flansch zu den Ankern: so weit kragt die Platte aus":
        "From the [Flansch:sg] to the [Ankerschraube:pl]: how far the [Fussplatte:sg] overhangs",
    "die Knagge gibt V tiefer ab, als es ankommt: was daraus entsteht, kommt zu M dazu":
        (
            "the [Knagge:sg] passes V on lower down than it arrives: the effect of this is added "
            "to M"),
    "Anker|fuss": "[Ankerschraube:Pl]",
    "1000 mm: dann sind N, V und M Werte je Meter": "1000 mm: N, V and M are then values per metre",
    "Abstand der Stäbe von Achse zu Achse": "Distance between the bars, centre to centre",
    "Am Ende abgebogen: das spart 15 Durchmesser Länge":
        "Bent at the end: this saves a length of 15 diameters",
    "An beiden Seiten": "On both sides",
    (
        "Beton {oben} auf {unten}, die Fuge {d:.0f} mm dick. N, V und M gelten für einen Streifen "
        "von {b:.0f} mm, N in der Mitte der Dicke."):
        (
            "[Beton:Sg] {oben} on {unten}, the joint {d:.0f} mm thick. N, V and M apply to a strip"
            " of {b:.0f} mm, N at mid-thickness."),
    "Beton–Beton": "[Beton:Sg]–[Beton:sg]",
    "Breite des Streifens, für den die Kräfte gelten":
        "Width of the strip to which the forces apply",
    "Der Stahl könnte hier fliessen: der Stoss hält mehr als seine Fliessgrenze":
        "The steel could yield here: the lap holds more than its [Fliessgrenze:sg]",
    "Der Zug ist grösser, als die Stäbe tragen.": "The tension is greater than the bars can carry.",
    "Der Zug öffnet die Fuge: keine Haftung": "Tension opens the joint: no adhesion",
    "Dicke der Fuge, in der Richtung von V": "Thickness of the joint, in the direction of V",
    "Die Bauteile neben der Fuge, auch ihre Querkraft.":
        "The parts next to the joint, including their [Querkraft:sg].",
    "Die Bewehrung über der Fuge ist gleich dick, gleich verteilt und liegt an den Stäben an.":
        (
            "The [Bewehrung:sg] above the joint has the same diameter and spacing and touches the "
            "bars."),
    "Die Fuge haftet auf der ganzen Dicke": "The joint adheres over the full thickness",
    "Die Fuge ist offen: Nur die Stäbe halten.": "The joint is open: only the bars hold.",
    "Die Fuge trägt schon Normalkraft und Moment nicht: für V bleibt nichts.":
        "The joint already fails under [Normalkraft:sg] and [Moment:sg]: nothing is left for V.",
    "Die Fuge von oben, ein Streifen b": "The joint from above, a strip b",
    "Die Oberfläche des älteren Betons ist {flaeche}, dazu sauber und feucht ({stelle}).":
        "The surface of the older [Beton:sg] is {flaeche}, and also clean and moist ({stelle}).",
    (
        "Die Querbewehrung am Stoss ({stelle}), und wie der untere Beton den Zug der Stäbe "
        "weiterträgt."):
        (
            "The transverse [Bewehrung:sg] at the lap ({stelle}), and how the lower [Beton:sg] "
            "carries the tension of the bars onwards."),
    "Die Stäbe gehen durch den ganzen unteren Beton: l_u muss weniger als {bis:.0f} mm sein.":
        "The bars go through the whole lower [Beton:sg]: l_u must be less than {bis:.0f} mm.",
    "Die Stäbe haben in der Dicke keinen Platz: d muss mehr als {ab:.0f} mm sein.":
        "The bars do not fit into the thickness: d must be more than {ab:.0f} mm.",
    (
        "Die Stäbe stehen quer zur Fuge und haben guten Verbund. Verankert wird ihre Fliessgrenze,"
        " nicht nur die Kraft, die wirkt."):
        (
            "The bars are perpendicular to the joint and have good [Verbund:sg]. What is anchored "
            "is their [Fliessgrenze:sg], not only the force that acts."),
    "Die Stäbe stehen zu dicht: s muss mehr als {ab:.0f} mm sein.":
        "The bars are too close together: s must be more than {ab:.0f} mm.",
    "Die ganze Fuge drückt.": "The whole joint is in compression.",
    "Druck gegen Widerstand der Fuge": "Compression against [Widerstand:sg] of the joint",
    "Druckfestigkeit in der Fuge, mit dem schwächeren Beton":
        "[Druckfestigkeit:Sg] in the joint, with the weaker [Beton:sg]",
    "Durch die Fuge gehen keine Stäbe.": "No bars go through the joint.",
    "Durchmesser der Stäbe durch die Fuge": "Diameter of the bars through the joint",
    "Ein Moment in der Fuge: dafür gibt es den Bewehrungsanschluss.":
        (
            "A [Moment:sg] in the joint: for this there is the connection with "
            "[Anschlussbewehrung:pl]."),
    (
        "Eine Fuge unter Schub, durch Haftung und Reibung, mit Stäben quer durch sie oder ohne: "
        "für Querkraft, Druck und Zug"):
        (
            "A joint in [Schub:sg], by adhesion and friction, with or without bars across it: for "
            "[Querkraft:sg], compression and tension"),
    "Eine Lage in der Mitte der Dicke": "One layer at mid-thickness",
    (
        "Eine Wand auf ihrem Fundament: Stäbe, die unten verankert sind und oben mit der Bewehrung"
        " übergreifen, für Druck, Zug, Querkraft und Moment"):
        (
            "A [Wand:sg] on its [Fundament:sg]: bars that are anchored below and lap with the "
            "[Bewehrung:sg] above, for compression, tension, [Querkraft:sg] and [Moment:sg]"),
    "Ende unten": "Lower end",
    "Etwa die Dicke des Fundaments": "For example the thickness of the [Fundament:sg]",
    "Fuge": "Joint",
    "Gedrückte Breite: nur dort haftet die Fuge":
        "Compressed width: only there does the joint adhere",
    "Gerade": "Straight",
    "Haftung und Reibung zusammen, höchstens was der Beton neben der Fuge trägt":
        "Adhesion and friction together, at most what the [Beton:sg] next to the joint carries",
    "Höhe des Betons unter der Fuge": "Depth of the [Beton:sg] below the joint",
    "Höhe des unteren Betons": "Depth of the lower [Beton:sg]",
    "Lichter Abstand der Stösse, beide Stäbe gleich dick":
        "Clear distance between the laps, both bars equally thick",
    "Länge der Stäbe": "Length of the bars",
    "Länge der Stäbe unter der Fuge": "Length of the bars below the joint",
    "Länge der Stäbe über der Fuge": "Length of the bars above the joint",
    "Länge oben": "Length above",
    "Länge unten": "Length below",
    "Mit Haken": "With hook",
    "Mit Haken am Ende: 15 Durchmesser kürzer": "With a hook at the end: 15 diameters shorter",
    "Moment gegen Widerstand der Fuge": "[Moment:Sg] against [Widerstand:sg] of the joint",
    "Moment, das die Fuge mit dieser Normalkraft trägt, um ihre Mitte":
        "[Moment:Sg] the joint carries with this [Normalkraft:sg], about its middle",
    "Nichts drückt die Fuge zusammen: weder Haftung noch Reibung.":
        "Nothing presses the joint together: neither adhesion nor friction.",
    "Normalkraft und Moment in der Fuge": "[Normalkraft:Sg] and [Moment:sg] in the joint",
    "Nötige Länge gegen Länge der Stäbe": "Required length against length of the bars",
    "Oberfläche": "Surface",
    "Ohne": "Without",
    "Ohne Haken: die ganze Länge muss gerade Platz haben":
        "Without hook: the full length must fit in straight",
    "Sauber und feucht": "Clean and moist",
    "Schnitt durch die Fuge": "[Schnitt:Sg] through the joint",
    "Schon der Druck allein ist zu gross für die Fuge.":
        "The compression alone is already too great for the joint.",
    "Schwinden und Temperatur, die Rissbreite und ob die Fuge dicht ist.":
        (
            "[Schwinden:Sg] and temperature, the [Rissbreite:sg] and whether the joint is "
            "watertight."),
    "Senkrecht ab der Fuge, ohne das abgebogene Stück":
        "Perpendicular from the joint, without the bent part",
    "Stahl könnte fliessen": "Steel could yield",
    "Stosslänge mit der Bewehrung über der Fuge":
        "Lap length with the [Bewehrung:sg] above the joint",
    "Stäbe beider Lagen": "Bars of both layers",
    "Stäbe durch die Fuge": "Bars through the joint",
    "Stäbe einer Lage im Streifen": "Bars of one layer in the strip",
    "Tiefe der gedrückten Zone, wenn alles ausgenützt ist":
        "Depth of the compressed zone when everything is fully used",
    "Unfallgefahr": "Risk of accident",
    "Was die Fuge auf Druck trägt": "What the joint carries in compression",
    "Was die Fuge zusammendrückt: der Druck, und was die Stäbe noch übrig haben":
        "What presses the joint together: the compression, and what the bars have left",
    "Was die Stäbe für Moment und Normalkraft schon brauchen":
        "What the bars already need for [Moment:sg] and [Normalkraft:sg]",
    "Was die Stäbe für den Zug schon brauchen": "What the bars already need for the tension",
    "Was eine Lage zieht": "What one layer can pull",
    "Zug der stärker belasteten Lage: in der Fuge drückt nichts mehr":
        (
            "Tension of the more heavily loaded layer: nothing in the joint is in compression any "
            "more"),
    "Zug einer Lage: die gedrückte Zone reicht höchstens bis d_s/2":
        "Tension of one layer: the compressed zone reaches at most to d_s/2",
    "Zug gegen Widerstand der Stäbe": "Tension against [Widerstand:sg] of the bars",
    "Zug öffnet die Fuge: ohne Stäbe hält ihn nichts.":
        "Tension opens the joint: without bars nothing holds it.",
    "Zugfestigkeit der Stäbe in der Fuge": "[Zugfestigkeit:Sg] of the bars in the joint",
    "Zwei Lagen, je eine an jeder Seite, beide gleich":
        "Two layers, one on each side, both the same",
    (
        "aus dem Fundament ragende Stäbe brauchen auf der Baustelle einen Schutz, etwa Haken oder "
        "Kappen"):
        "bars sticking out of the [Fundament:sg] need protection on site, such as hooks or caps",
    (
        "das Moment um die Mitte der Dicke; sein Vorzeichen spielt keine Rolle, weil beide Lagen "
        "gleich sind"):
        (
            "the [Moment:sg] about mid-thickness; its sign does not matter, because both layers "
            "are the same"),
    "davon geht jede Stufe aus. Schlämme oder Staub in der Fuge, und sie hält weniger":
        "every level assumes this. With laitance or dust in the joint, it holds less",
    "die Kraft in der Fuge; ihr Vorzeichen spielt keine Rolle":
        "the force along the joint; its sign does not matter",
    (
        "die Kraft quer zur Fuge, Druck ist negativ. Druck hilft der Reibung: es braucht auch die "
        "Kombination mit dem kleinsten"):
        (
            "the force perpendicular to the joint, compression is negative. Compression helps "
            "friction: the combination with the smallest one is needed too"),
    "die Kräfte gelten für diese Breite. Mit 1000 mm sind es Kräfte je Meter":
        "the forces apply to this width. With 1000 mm they are forces per metre",
    "dort übergreifen sie mit der Bewehrung der Wand: gerade, gleich dick und gleich verteilt":
        (
            "there they lap with the [Bewehrung:sg] of the [Wand:sg]: straight, with the same "
            "diameter and spacing"),
    "ein Haken spart 15 Durchmesser Länge, kürzer als 10 wird es nie":
        "a hook saves a length of 15 diameters, but it never gets shorter than 10",
    "in der Fuge zählt der schwächere, und nur mit der Hälfte seiner Druckfestigkeit":
        "in the joint the weaker one counts, and only with half its [Druckfestigkeit:sg]",
    "je Kombination die Bemessungswerte für einen Streifen":
        "per combination the [Bemessungswert:pl] for one strip",
    (
        "sie halten die Fuge zusammen: je mehr sie drücken, desto mehr Reibung. Sie zählen mit dem"
        " 0.8-Fachen ihrer Fliessgrenze"):
        (
            "they hold the joint together: the more they press, the more friction. They count with"
            " 0.8 times their [Fliessgrenze:sg]"),
    "unter der Fuge": "below the joint",
    "Überdeckung der Stäbe zur Seite": "Cover of the bars to the side",
    "über der Fuge": "above the joint",
    "dann halten nur Haftung und Druck. Das bricht ohne Vorwarnung: nur für kleine Kräfte":
        "then only adhesion and compression hold. That fails suddenly: only for small forces",
    (
        "glatt heisst: abgezogen und nicht weiter behandelt. Als rau zählt sie erst mit Erhebungen"
        " von mindestens 6 mm auf höchstens 40 mm Länge"):
        (
            "smooth means: levelled off and not treated further. It only counts as rough with "
            "bumps of at least 6 mm over a length of at most 40 mm"),
    (
        "ja, wo sich im Tragwerk ein Fliessgelenk bilden darf oder man es nicht ausschliessen "
        "kann: der Stoss muss dann das 1.2-Fache halten"):
        (
            "yes, where the [Tragwerk:sg] may deform plastically here or this cannot be ruled out:"
            " the lap must then hold 1.2 times as much"),
    "Abstand der Anker längs der Schwelle": "Distance between the anchors along the [Schwelle:sg]",
    "Ansicht, ein Streifen l": "Elevation, a strip l",
    "Bemessungswert aus dem Datenblatt, für Holz und Beton":
        "[Bemessungswert:Sg] from the data sheet, for [Holz:sg] and [Beton:sg]",
    "Bemessungswert aus dem Datenblatt; 0, wenn es keinen nennt":
        "[Bemessungswert:Sg] from the data sheet; 0 if it gives none",
    "Breite der Fussplatte, längs b": "Width of the [Fussplatte:sg], along b",
    "Breite der Stütze": "Width of the [Stütze:sg]",
    "Breite des Betons unter der Stütze, längs b":
        "Width of the [Beton:sg] under the [Stütze:sg], along b",
    "Das Kippen der Schwelle, wenn V quer zu ihr wirkt.":
        "Overturning of the [Schwelle:sg] when V acts across it.",
    "Der Rand des Betons neben der Schwelle, und das Fundament selbst.":
        (
            "The [Beton:sg] beside the [Schwelle:sg] near its end face, and the [Fundament:sg] "
            "itself."),
    "Die Schwelle zwischen den Ankern und unter ihren Unterlagsscheiben, wenn sie abhebt.":
        "The [Schwelle:sg] between the anchors and under their washers when it lifts off.",
    "Druck auf Mörtel und Beton": "Compression on [Mörtel:sg] and [Beton:sg]",
    "Druck im Holz": "Compression in the [Holz:sg]",
    "Ein Holz, das auf Beton steht oder liegt":
        "A piece of [Holz:sg] standing or lying on [Beton:sg]",
    "Ein Stützenschuh, ein Winkel oder ein Anker, mit seinem Widerstand vom Hersteller":
        "A post base, a bracket or an anchor, with its [Widerstand:sg] from the manufacturer",
    (
        "Ein liegendes Holz auf Mörtel, etwa unter einer Holzwand, gehalten durch Reibung oder "
        "durch Anker nach Datenblatt"):
        (
            "A horizontal piece of [Holz:sg] on [Mörtel:sg], for example under a [Holz:sg] "
            "[Wand:sg], held by friction or by anchors from a data sheet"),
    (
        "Gelenkig: eine Fussplatte auf Mörtel, gegen Querkraft und Abheben Reibung oder ein "
        "Stützenschuh nach Datenblatt"):
        (
            "Pinned: [Fussplatte:a] on [Mörtel:sg], held against [Querkraft:sg] and uplift by "
            "friction or by a post base from a data sheet"),
    "Holz–Beton": "[Holz:Sg]–[Beton:sg]",
    "Höchstens 15 % der Breite der Schwelle": "At most 15 % of the width of the [Schwelle:sg]",
    "In der Richtung von b": "In the direction of b",
    "In der Richtung von b, die Stütze in der Mitte":
        "In the direction of b, the [Stütze:sg] in the middle",
    "In der Richtung von h": "In the direction of h",
    "In der Richtung von h, die Stütze in der Mitte":
        "In the direction of h, the [Stütze:sg] in the middle",
    "Je dicker, desto weiter drückt sie neben der Stütze":
        "The thicker it is, the further it bears beside the [Stütze:sg]",
    "Länge der Fussplatte, längs h": "Length of the [Fussplatte:sg], along h",
    "Länge des Betons unter der Stütze, längs h":
        "Length of the [Beton:sg] under the [Stütze:sg], along h",
    "Länge des Streifens, für den die Kräfte gelten":
        "Length of the strip for which the forces apply",
    "Mit 1000 mm sind es Kräfte je Meter": "With 1000 mm they are forces per metre",
    "Nach dem Datenblatt des Produkts.": "From the data sheet of the product.",
    "Nur der Druck, der gleichzeitig wirkt: für kleine Querkräfte, und nie gegen Abheben":
        (
            "Only the compression acting at the same time: for small [Querkraft:pl], and never "
            "against uplift"),
    "Ohne Druck gibt es keine Reibung: V braucht ein Produkt.":
        "Without compression there is no friction: V needs a product.",
    "Querkraft und Abheben": "[Querkraft:Sg] and uplift",
    "Querkraft und Abheben am Holz": "[Querkraft:Sg] and uplift at the [Holz:sg]",
    "Querkraft und Zug zusammen": "[Querkraft:Sg] and tension together",
    "Querkraft und Zug zählen am selben Produkt zusammen. Manches Datenblatt lässt mehr zu":
        (
            "[Querkraft:Sg] and tension on the same product are added up. Some data sheets allow "
            "more"),
    "Reibbeiwert zwischen Holz oder Stahl und Mörtel":
        "Friction coefficient between [Holz:sg] or steel and [Mörtel:sg]",
    "Reibung mit dem Druck dieser Kombination": "Friction with the compression of this combination",
    "einen Wert dafür nennen weder SIA 262 noch SIA 265": "SIA 262 and SIA 265 give no value for this",
    (
        "Schwelle {b:.0f} × {h:.0f} mm aus {holz} auf {t_m:.0f} mm Mörtel. N und V gelten für "
        "einen Streifen von {l:.0f} mm, an der Unterkante der Schwelle, N in ihrer Mitte."):
        (
            "[Schwelle:Sg] {b:.0f} × {h:.0f} mm of {holz} on {t_m:.0f} mm of [Mörtel:sg]. N and V "
            "apply to a strip of {l:.0f} mm, at the underside of the [Schwelle:sg], N at its "
            "middle."),
    "So weit neben der Stütze drückt die Platte, elastisch":
        "How far beside the [Stütze:sg] the [Fussplatte:sg] bears, elastically",
    (
        "Stütze {b:.0f} × {h:.0f} mm aus {holz} auf einer Fussplatte {b_p:.0f} × {h_p:.0f} × "
        "{t:.0f} mm, auf {t_m:.0f} mm Mörtel. N und V gelten an der Unterkante der Platte, N in "
        "der Achse der Stütze."):
        (
            "[Stütze:Sg] {b:.0f} × {h:.0f} mm of {holz} on [Fussplatte:a] {b_p:.0f} × {h_p:.0f} × "
            "{t:.0f} mm, on {t_m:.0f} mm of [Mörtel:sg]. N and V apply at the underside of the "
            "[Fussplatte:sg], N on the [Achse:sg] of the [Stütze:sg]."),
    "Tiefe der Stütze": "Depth of the [Stütze:sg]",
    "Von Anker zu Anker": "From anchor to anchor",
    "Was Mörtel und Beton unter dieser Fläche tragen":
        "What [Mörtel:sg] and [Beton:sg] carry under this area",
    "Was die Schwelle trägt, auf ganzer Länge quer zur Faser gedrückt":
        "What the [Schwelle:sg] carries, compressed across the grain over its full length",
    "Was unter dem Holz drücken darf: Beton oder Mörtel":
        "Permitted pressure under the [Holz:sg]: [Beton:sg] or [Mörtel:sg]",
    (
        "Was von oben auf die Schwelle drückt: eine einzelne Stütze braucht dort weniger Fläche. "
        "Das rechnet die Art «Stütze auf Schwelle»."):
        (
            "What presses on the [Schwelle:sg] from above: a single [Stütze:sg] uses less area "
            "there. The type “[Stütze:Sg] on [Schwelle:sg]” calculates that."),
    "Widerstand der Anker im Streifen gegen Zug":
        "[Widerstand:Sg] of the anchors in the strip to tension",
    "Widerstand der Anker im Streifen gegen die Querkraft":
        "[Widerstand:Sg] of the anchors in the strip to the [Querkraft:sg]",
    "Widerstand des Stützenschuhs gegen Zug": "[Widerstand:Sg] of the post base to tension",
    "Widerstand des Stützenschuhs gegen die Querkraft":
        "[Widerstand:Sg] of the post base to the [Querkraft:sg]",
    "Widerstand eines Ankers der Schwelle gegen Zug":
        "[Widerstand:Sg] of one anchor of the [Schwelle:sg] to tension",
    "Widerstand eines Ankers der Schwelle gegen die Querkraft":
        "[Widerstand:Sg] of one anchor of the [Schwelle:sg] to the [Querkraft:sg]",
    "Widerstand gegen V": "[Widerstand:Sg] to V",
    "Widerstand gegen Zug": "[Widerstand:Sg] to tension",
    (
        "Wie die Stütze am Stützenschuh hängt: das steckt im Widerstand aus dem Datenblatt. Ein "
        "Blech im Holz mit Stabdübeln rechnet die Art «Schlitzblech»."):
        (
            "How the [Stütze:sg] is fixed to the post base: that is part of the [Widerstand:sg] "
            "from the data sheet. The type “[Schlitzblech:Sg]” calculates [Blech:a] in the "
            "[Holz:sg] with [Stabdübel:pl]."),
    "Wie viel vom Widerstand des Produkts Querkraft und Zug zusammen brauchen":
        "How much of the [Widerstand:sg] of the product [Querkraft:sg] and tension need together",
    (
        "Zug hebt das Holz ab, und Reibung hält ihn nicht: es braucht ein Produkt mit einem "
        "Widerstand aus dem Datenblatt."):
        (
            "Tension lifts the [Holz:sg] off, and friction does not hold it: a product with "
            "[Widerstand:a] from the data sheet is needed."),
    "Zug hebt das Holz ab, und das Produkt hat keinen Widerstand dagegen.":
        "Tension lifts the [Holz:sg] off, and the product has no [Widerstand:sg] to it.",
    "Zum Widerstand des Produkts fehlt noch, woher er kommt.":
        "The source of the [Widerstand:sg] of the product is still missing.",
    "die Kräfte gelten für diese Länge. Mit 1000 mm sind es Kräfte je Meter":
        "the forces apply to this length. With 1000 mm they are forces per metre",
    "die Normalkraft, Druck ist negativ. Zug hebt das Holz ab und braucht ein Produkt":
        (
            "the [Normalkraft:sg], compression is negative. Tension lifts the [Holz:sg] off and "
            "needs a product"),
    (
        "er zählt mit 60 % seiner Festigkeit. Meist ist trotzdem das Holz schwächer: quer zur "
        "Faser trägt es wenig"):
        (
            "it counts with 60 % of its strength. The [Holz:sg] is still usually weaker: across "
            "the grain it carries little"),
    (
        "für ein Produkt. Sein Widerstand muss das Holz, den Stahl und den Beton umfassen: was "
        "einen Anker aus dem Beton reisst, rechnet die App nicht"):
        (
            "for a product. Its [Widerstand:sg] must cover the [Holz:sg], the steel and the "
            "[Beton:sg]: the app does not calculate what tears an anchor out of the [Beton:sg]"),
    "im Streifen zählen so viele Anker, wie ihr Abstand hineinpasst, auch Bruchteile":
        "in the strip, as many anchors count as their distance fits into it, fractions included",
    "je Kombination die Bemessungswerte in der Fuge über dem Mörtel":
        "for each combination, the [Bemessungswert:pl] in the joint above the [Mörtel:sg]",
    (
        "je dicker, desto weiter drückt sie neben der Stütze. Eine dünne biegt sich, und nur die "
        "Mitte trägt"):
        (
            "the thicker it is, the further it bears beside the [Stütze:sg]. A thin one bends, and"
            " only the middle carries"),
    "Die Stirn der Stütze ist eben gesägt und liegt ganz auf.":
        "The [Hirnholz:sg] of the [Stütze:sg] is sawn flat and bears fully.",
    "Die Stütze steht über die Fussplatte vor: {zeichen} muss mindestens {ab:.0f} mm sein.":
        (
            "The [Stütze:sg] extends beyond the [Fussplatte:sg]: {zeichen} must be at least "
            "{ab:.0f} mm."),
    "Ein Stützenschuh, der die Platte vom Beton abhebt: sein Rohr oder Stab unter Druck.":
        "A post base that raises the [Fussplatte:sg] off the [Beton:sg]: its rod in compression.",
    "Fläche, die unter der Platte drückt": "Area in compression under the [Fussplatte:sg]",
    "Fläche, die unter der Schwelle drückt": "Area in compression under the [Schwelle:sg]",
    "Stirn der Stütze": "[Hirnholz:Sg] of the [Stütze:sg]",
    "Was die Stirn auf Stahl trägt, längs der Faser gedrückt":
        "What the [Hirnholz:sg] carries on steel, compressed along the grain",
    "die Stirn des Holzes trägt mehr als der Mörtel: die Platte verteilt den Druck":
        (
            "the [Hirnholz:sg] of the [Holz:sg] carries more than the [Mörtel:sg]: the "
            "[Fussplatte:sg] spreads the compression"),
    (
        "am Boden wird Holz leicht nass: feucht trägt es weniger. Eine Lage, die das Wasser vom "
        "Beton abhält, gehört immer dazu"):
        (
            "low down, [Holz:sg] easily gets wet: when damp it carries less. A layer that keeps "
            "the water from the [Beton:sg] out always belongs there"),
    "Bewehrungs­anschluss": "Connection with [Anschlussbewehrung:pl]",
    "Abminderung nach der Knickspannungskurve c": "Reduction by buckling curve c",
    "Am Ende der Stütze gilt ein Teil: halb am Rand, ganz ab ihrer halben Höhe":
        (
            "At the end of the [Stütze:sg] only part of it counts: half at the very end, all of it"
            " from half its depth on"),
    "Am Flansch": "At the [Flansch:sg]",
    "Am Flansch der Stütze, je Länge in vier Nähten":
        "At the [Flansch:sg] of the [Stütze:sg], per length in four [Naht:pl]",
    (
        "Am Flansch zum Träger hin, aus N und M der Stütze; 1 liegt immer auf der sicheren Seite, "
        "unter 0.5 ändert sich nichts mehr"):
        (
            "In the [Flansch:sg] facing the [Träger:sg], from N and M of the [Stütze:sg]; 1 is "
            "always on the safe side, below 0.5 nothing changes any more"),
    "Am Steg": "At the [Steg:sg]",
    "Am Steg der Stütze, je Länge in vier Nähten":
        "At the [Steg:sg] of the [Stütze:sg], per length in four [Naht:pl]",
    "Am oberen Flansch des Trägers": "At the top [Flansch:sg] of the [Träger:sg]",
    "Am unteren Flansch des Trägers": "At the bottom [Flansch:sg] of the [Träger:sg]",
    "An jedem Flansch des Trägers": "At each [Flansch:sg] of the [Träger:sg]",
    "Auf Druck überträgt der Flansch": "In compression the [Flansch:sg] transfers",
    "Auf Zug überträgt der Flansch": "In tension the [Flansch:sg] transfers",
    "Auf beiden Seiten des Stegs": "On both sides of the [Steg:sg]",
    "Auf beiden Seiten jeder Rippe, an den Flanschen und am Steg":
        "On both sides of each [Steife:sg], at the [Flansch:pl] and at the [Steg:sg]",
    "Aussen und innen am Flansch, je eine Kehlnaht":
        "[Kehlnaht:A] on the outside and one on the inside of the [Flansch:sg]",
    "Aussen und innen an jedem Flansch": "On the outside and inside of each [Flansch:sg]",
    "Beide Flansche tragen gleich viel.": "Both [Flansch:pl] carry the same.",
    "Beidseits des Stegs, auf der Höhe beider Flansche des Trägers":
        "On both sides of the [Steg:sg], level with both [Flansch:pl] of the [Träger:sg]",
    "Beiwert für die Druckspannung in der Stütze":
        "Factor for the compressive [Spannung:sg] in the [Stütze:sg]",
    "Beiwert für die Länge, auf der die Kraft angreift":
        "Factor for the length over which the force acts",
    "Beiwert für die Schlankheit des Flanschs":
        "Factor for the [Schlankheit:sg] of the [Flansch:sg]",
    "Beiwert für die Schlankheit des Stegs": "Factor for the [Schlankheit:sg] of the [Steg:sg]",
    (
        "Biegesteif: Flansche und Steg des Trägers an den Flansch einer Stütze geschweisst, mit "
        "oder ohne Rippen, für Moment, Querkraft und Normalkraft"):
        (
            "Rigid: [Flansch:pl] and [Steg:sg] of the [Träger:sg] welded to the [Flansch:sg] of "
            "[Stütze:a], with or without [Steife:pl], for [Moment:sg], [Querkraft:sg] and "
            "[Normalkraft:sg]"),
    "Biegewiderstand des Knotens": "[Biegewiderstand:Sg] of the joint",
    "Breite einer Rippe, ab dem Steg der Stütze":
        "Width of [Steife:a], from the [Steg:sg] of the [Stütze:sg]",
    "Breite eines Stegblechs, quer zur Stütze": "Width of [Stegblech:a], across the [Stütze:sg]",
    "Breite, auf der der Flansch des Trägers mitträgt":
        "Width over which the [Flansch:sg] of the [Träger:sg] is effective",
    "Breite, auf der der Flansch des Trägers mitträgt, von den Rippen gehalten":
        (
            "Width over which the [Flansch:sg] of the [Träger:sg] is effective, held by the "
            "[Steife:pl]"),
    "Breite, auf der der Steg der Stütze mitträgt":
        "Width over which the [Steg:sg] of the [Stütze:sg] is effective",
    "Breite, auf der der Steg der Stütze mitträgt, bis zu ihrem Ende":
        "Width over which the [Steg:sg] of the [Stütze:sg] is effective, up to its end",
    (
        "Das Moment geht als Kräftepaar durch die Flansche, dazu trägt der Steg elastisch mit. "
        "Eine Normalkraft geht je zur Hälfte durch die Flansche, die Querkraft durch den Steg."):
        (
            "The [Moment:sg] passes through the [Flansch:pl] as a couple, and the [Steg:sg] "
            "contributes elastically. Half of [Normalkraft:a] passes through each [Flansch:sg], "
            "the [Querkraft:sg] through the [Steg:sg]."),
    (
        "Das Stegblech ist so dünn, dass es unter Schub beulen kann: t_S muss mindestens {ab:.1f} "
        "mm sein."):
        (
            "The [Stegblech:sg] is so thin that it may buckle in [Schub:sg]: t_S must be at least "
            "{ab:.1f} mm."),
    (
        "Das Stegblech passt nicht zwischen die Ausrundungen der {profil}: b_S darf höchstens "
        "{bis:.0f} mm sein."):
        (
            "The [Stegblech:sg] does not fit between the root radii of the {profil}: b_S may be at"
            " most {bis:.0f} mm."),
    "Der Flansch des Trägers, bis er fliesst":
        "The [Flansch:sg] of the [Träger:sg], until it yields",
    "Der Steg der Stütze nimmt die Kräfte der Flansche allein":
        "The [Steg:sg] of the [Stütze:sg] takes the forces of the [Flansch:pl] alone",
    "Der Steg der Stütze trägt den Schub allein":
        "The [Steg:sg] of the [Stütze:sg] carries the [Schub:sg] alone",
    "Der Steg der Stütze und die beiden Rippen, bis sie fliessen":
        "The [Steg:sg] of the [Stütze:sg] and the two [Steife:pl], until they yield",
    "Der Steg der Stütze, bis er ausweicht": "The [Steg:sg] of the [Stütze:sg], until it buckles",
    "Der Steg der Stütze, bis er fliesst": "The [Steg:sg] of the [Stütze:sg], until it yields",
    "Der schwächere der beiden Flansche": "The weaker of the two [Flansch:pl]",
    "Dicke der Kehlnaht um ein Stegblech":
        "Throat thickness of the [Kehlnaht:sg] around [Stegblech:a]",
    "Dicke der Kehlnähte am Steg des Trägers":
        "Throat thickness of the [Kehlnaht:pl] at the [Steg:sg] of the [Träger:sg]",
    "Dicke der Kehlnähte an den Flanschen des Trägers":
        "Throat thickness of the [Kehlnaht:pl] at the [Flansch:pl] of the [Träger:sg]",
    "Dicke der Kehlnähte an den Rippen": "Throat thickness of the [Kehlnaht:pl] at the [Steife:pl]",
    "Dicke der Rippen": "Thickness of the [Steife:pl]",
    "Dicke eines Stegblechs": "Thickness of [Stegblech:a]",
    (
        "Die Flansche sind durchgeschweisst: die Naht trägt so viel wie der schwächere Teil und "
        "braucht keinen eigenen Nachweis."):
        (
            "The [Flansch:pl] have full-penetration [Naht:pl]: they carry as much as the weaker "
            "part and need no [Nachweis:sg] of their own."),
    "Die Hälfte der Normalkraft in jedem Flansch":
        "Half of the [Normalkraft:sg] in each [Flansch:sg]",
    (
        "Die Naht trägt V und den Teil des Moments, der durch den Steg geht: {M_w:.1f} kNm von "
        "{M:.1f} kNm."):
        (
            "The [Naht:sg] carries V and the part of the [Moment:sg] that passes through the "
            "[Steg:sg]: {M_w:.1f} kNm of {M:.1f} kNm."),
    (
        "Die Querkraft der Stütze entlastet das Schubfeld in der Regel. Sie ist hier nicht "
        "abgezogen."):
        (
            "The [Querkraft:sg] of the [Stütze:sg] usually relieves the [Schubfeld:sg]. It is not "
            "deducted here."),
    "Die Rippen mit dem Streifen, bis sie knicken":
        "The [Steife:pl] with the strip, until they buckle",
    (
        "Die Rippen sind schmaler als die Ausrundung der {profil}: b_R muss mehr als {ab:.0f} mm "
        "sein."):
        (
            "The [Steife:pl] are narrower than the root radius of the {profil}: b_R must be more "
            "than {ab:.0f} mm."),
    "Die Rippen sind so schlank, dass sie örtlich beulen: t_R muss mindestens {ab:.1f} mm sein.":
        (
            "The [Steife:pl] are so slender that they buckle locally: t_R must be at least "
            "{ab:.1f} mm."),
    "Die Stütze geht über und unter dem Träger weiter":
        "The [Stütze:sg] continues above and below the [Träger:sg]",
    "Druckspannung in der Stütze": "Compressive [Spannung:sg] in the [Stütze:sg]",
    "Durchgeschweisst": "Full penetration",
    "Ein Blech auf einer Seite des Stegs": "One [Blech:sg] on one side of the [Steg:sg]",
    "Ein Stegblech": "One [Stegblech:sg]",
    (
        "Ein zweiter Träger auf der anderen Seite der Stütze: das Schubfeld bekommt dann beide "
        "Momente, je nach ihrer Richtung zusammen oder gegeneinander."):
        (
            "A second [Träger:sg] on the other side of the [Stütze:sg]: the [Schubfeld:sg] then "
            "gets both [Moment:pl], adding up or cancelling out depending on their direction."),
    "Fläche der Rippen mit diesem Streifen": "Area of the [Steife:pl] with this strip",
    "Je ein Blech auf beiden Seiten des Stegs": "One [Blech:sg] on each side of the [Steg:sg]",
    "Kehlnaht am Flansch": "[Kehlnaht:Sg] at the [Flansch:sg]",
    "Kehlnaht am Steg": "[Kehlnaht:Sg] at the [Steg:sg]",
    "Kehlnähte": "[Kehlnaht:Pl]",
    "Knicklänge der Rippen": "[Knicklänge:Sg] of the [Steife:pl]",
    "Kraft im Flansch [kN]": "Force in the [Flansch:sg] [kN]",
    "Kraft im Flansch gegen Widerstand": "Force in the [Flansch:sg] against [Widerstand:sg]",
    "Kraft im stärker belasteten Flansch": "Force in the more heavily loaded [Flansch:sg]",
    "Kraft je Länge in den Nähten": "Force per length in the [Naht:pl]",
    "Länge der beiden Nähte, aussen und innen am Flansch":
        "Length of the two [Naht:pl], on the outside and inside of the [Flansch:sg]",
    "Längsdruckspannung in der Stütze am Knoten, bezogen auf f_y/γ_M1":
        (
            "Longitudinal compressive [Spannung:sg] in the [Stütze:sg] at the joint, relative to "
            "f_y/γ_M1"),
    "Massgebend ist der gedrückte Flansch.": "The [Flansch:sg] in compression governs.",
    "Massgebend ist der gezogene Flansch.": "The [Flansch:sg] in tension governs.",
    "Mit Rippen": "With [Steife:pl]",
    "Naht der Stegbleche": "[Naht:Sg] of the [Stegblech:pl]",
    "Nähte am Träger": "[Naht:Pl] at the [Träger:sg]",
    "Nähte der Rippen": "[Naht:Pl] of the [Steife:pl]",
    "Ob die Flansche von Träger und Stütze seitlich gehalten sind.":
        "Whether the [Flansch:pl] of [Träger:sg] and [Stütze:sg] are held laterally.",
    "Ohne Rippen": "Without [Steife:pl]",
    "Ohne Stegblech": "Without [Stegblech:sg]",
    "Rings um das Blech": "All around the [Blech:sg]",
    "Rippen|knoten": "[Steife:Pl]",
    "Schon die Normalkraft allein ist zu viel.": "The [Normalkraft:sg] alone is already too much.",
    "Schub gegen Schubwiderstand": "[Schub:Sg] against [Widerstand:sg]",
    "Schub im Schubfeld [kN]": "[Schub:Sg] in the [Schubfeld:sg] [kN]",
    "Schub im Schubfeld, ohne die Querkraft der Stütze":
        "[Schub:Sg] in the [Schubfeld:sg], without the [Querkraft:sg] of the [Stütze:sg]",
    "Schub in einem Stegblech": "[Schub:Sg] in [Stegblech:a]",
    "Schubfeld in der Stütze": "[Schubfeld:Sg] in the [Stütze:sg]",
    (
        "Schubfeld und Steg der Stütze sind zugleich über die Hälfte ausgenützt. Wie sich beides "
        "am selben Ort beeinflusst, ist nicht gerechnet: Rippen oder ein Stegblech schaffen "
        "Abstand."):
        (
            "[Schubfeld:Sg] and [Steg:sg] of the [Stütze:sg] are both used to more than half. How "
            "the two affect each other at the same place is not calculated: [Steife:pl] or "
            "[Stegblech:a] give some margin."),
    "Schubfläche der Stütze": "[Schub:Sg] area of the [Stütze:sg]",
    "So stark wie der Flansch selbst: die Naht braucht keinen eigenen Nachweis":
        "As strong as the [Flansch:sg] itself: the [Naht:sg] needs no [Nachweis:sg] of its own",
    "Stegblech": "[Stegblech:Sg]",
    "Stegbleche": "[Stegblech:Pl]",
    "Streifen des Stegs, der mit den Rippen knickt":
        "Strip of the [Steg:sg] that buckles with the [Steife:pl]",
    "Stütze am Knoten": "[Stütze:Sg] at the joint",
    "Stütze endet": "[Stütze:Sg] ends",
    "Stütze läuft durch": "[Stütze:Sg] continues",
    "Träger und Stütze selbst, auch das Moment, das die Stütze aus dem Träger bekommt.":
        (
            "[Träger:Sg] and [Stütze:sg] themselves, including the [Moment:sg] the [Stütze:sg] "
            "gets from the [Träger:sg]."),
    "Trägheitsradius quer zum Steg": "Radius of gyration across the [Steg:sg]",
    "Unter der Normalkraft allein.": "Under the [Normalkraft:sg] alone.",
    "Was der Steg der Stütze im Schubfeld trägt":
        "What the [Steg:sg] of the [Stütze:sg] carries in the [Schubfeld:sg]",
    "Was der Steg des Trägers vom Moment trägt":
        "What the [Steg:sg] of the [Träger:sg] carries of the [Moment:sg]",
    "Was der gedrückte Flansch für das Moment behält":
        "What the [Flansch:sg] in compression has left for the [Moment:sg]",
    "Was der gezogene Flansch für das Moment behält":
        "What the [Flansch:sg] in tension has left for the [Moment:sg]",
    "Was die Stegbleche dazu tragen": "What the [Stegblech:pl] add",
    "Was die beiden Rippen davon nehmen": "What the two [Steife:pl] take of it",
    "Was sie nicht tun": "What they do not do",
    "Wie weit sich der Knoten verdreht: ganz starr ist er nur mit Rippen und starkem Schubfeld.":
        (
            "How far the joint rotates: it is fully rigid only with [Steife:pl] and a strong "
            "[Schubfeld:sg]."),
    "Zwischen den Achsen der Flansche des Trägers":
        "Between the [Achse:pl] of the [Flansch:pl] of the [Träger:sg]",
    "Zwischen den Ausrundungen der Stütze; hoch geht es bis über beide Flansche des Trägers":
        (
            "Between the root radii of the [Stütze:sg]; in height it extends beyond both "
            "[Flansch:pl] of the [Träger:sg]"),
    "am Flansch der Stütze": "at the [Flansch:sg] of the [Stütze:sg]",
    "am Steg der Stütze": "at the [Steg:sg] of the [Stütze:sg]",
    (
        "auf den Steg geschweisst, etwas höher als der Träger. Es macht das Schubfeld stärker; "
        "gegen das Ausweichen des Stegs zählt es hier nicht"):
        (
            "welded onto the [Steg:sg], a little taller than the [Träger:sg]. It makes the "
            "[Schubfeld:sg] stronger; it does not count here against buckling of the [Steg:sg]"),
    "das Moment, positiv mit Zug unten. In einem Rahmen ist es unter Eigengewicht meist negativ":
        (
            "the [Moment:sg], positive with tension at the bottom. In [Rahmen:a] it is mostly "
            "negative under [Eigengewicht:sg]"),
    "das Schubfeld verstärken sie nicht": "they do not strengthen the [Schubfeld:sg]",
    (
        "der Steg der Stütze zwischen den Flanschen des Trägers. Das ganze Moment geht dort als "
        "Schub durch, auf nur einer Trägerhöhe"):
        (
            "the [Steg:sg] of the [Stütze:sg] between the [Flansch:pl] of the [Träger:sg]. The "
            "whole [Moment:sg] passes through it as [Schub:sg], over just the depth of the "
            "[Träger:sg]"),
    (
        "die Kraft geht nur auf der Breite durch, auf der die Stütze gegenhält: vor ihrem Steg und"
        " vor den Rippen"):
        (
            "the force passes only over the width where the [Stütze:sg] holds against it: in front"
            " of its [Steg:sg] and of the [Steife:pl]"),
    "die Normalkraft im Träger, Zug ist positiv":
        "the [Normalkraft:sg] in the [Träger:sg], tension is positive",
    "diese Naht trägt die Querkraft und den Teil des Moments, der durch den Steg geht":
        (
            "this [Naht:sg] carries the [Querkraft:sg] and the part of the [Moment:sg] that passes"
            " through the [Steg:sg]"),
    "dort trägt ihr Steg am oberen Flansch weniger: ein Überstand hilft":
        "there its [Steg:sg] carries less at the top [Flansch:sg]: a projection helps",
    (
        "ein I-Profil mit eigenem Stahl. Der Träger ist an ihren Flansch geschweisst, nicht an "
        "ihren Steg"):
        (
            "an I-shape with its own steel. The [Träger:sg] is welded to its [Flansch:sg], not to "
            "its [Steg:sg]"),
    "je Kombination die Bemessungswerte an der Fläche der Stütze, nicht in ihrer Achse":
        (
            "for each combination the [Bemessungswert:pl] at the face of the [Stütze:sg], not in "
            "its [Achse:sg]"),
    (
        "sie bringen die Kraft der Flansche in den Steg der Stütze. Ohne sie ist oft er die "
        "Schwachstelle, vor allem bei einer HEA"):
        (
            "they bring the force of the [Flansch:pl] into the [Steg:sg] of the [Stütze:sg]. "
            "Without them it is often the weak point, above all in an HEA"),
    (
        "so stark wie der Flansch selbst, aber teurer. In S235 sind es auch zwei Kehlnähte ab etwa"
        " der halben Dicke des Flanschs, in festerem Stahl müssen sie dicker sein"):
        (
            "as strong as the [Flansch:sg] itself, but more expensive. In S235 two [Kehlnaht:pl] "
            "of about half the [Flansch:sg] thickness are as strong too; in stronger steel they "
            "must be thicker"),
    (
        "wie stark der Flansch der Stütze am Knoten gedrückt ist, von 0 bis 1. Viel Druck lässt "
        "ihren Steg früher ausweichen. Mit Rippen spielt die Zahl keine Rolle"):
        (
            "how strongly the [Flansch:sg] of the [Stütze:sg] is compressed at the joint, from 0 "
            "to 1. High compression makes its [Steg:sg] buckle earlier. With [Steife:pl] the "
            "number plays no part"),
    (
        "{traeger}, biegesteif an den Flansch einer Stütze {stuetze} geschweisst. N, V und M "
        "gelten an der Fläche der Stütze."):
        (
            "{traeger}, rigidly welded to the [Flansch:sg] of [Stütze:a] {stuetze}. N, V and M "
            "apply at the face of the [Stütze:sg]."),
    "Überstand oben": "Projection at the top",
    "Üblich etwa so dick wie der Flansch des Trägers":
        "Usually about as thick as the [Flansch:sg] of the [Träger:sg]",
    "üblich etwa so breit wie der Träger und so dick wie sein Flansch":
        "usually about as wide as the [Träger:sg] and as thick as its [Flansch:sg]",
    "Biegung im Knoten": "[Biegung:Sg] in the joint",
    (
        "Die Rippen gehen von Flansch zu Flansch, und ihre Ecken sind bei der Ausrundung der "
        "Stütze ausgespart."):
        (
            "The [Steife:pl] run from [Flansch:sg] to [Flansch:sg], and they are cut away at the "
            "root radius of the [Stütze:sg]."),
    (
        "Die Rippen stehen über den Flansch der {profil} hinaus: b_R darf höchstens {bis:.0f} mm "
        "sein."):
        (
            "The [Steife:pl] extend beyond the [Flansch:sg] of the {profil}: b_R may be at most "
            "{bis:.0f} mm."),
    "Eine Rahmenecke: die Stütze hört über dem Träger auf":
        "[Ecke:A] of [Rahmen:a]: the [Stütze:sg] stops above the [Träger:sg]",
    "Eine auf jeder Seite des Stegs; ihre Ecken sind bei der Ausrundung ausgespart":
        "One on each side of the [Steg:sg]; they are cut away at the root radius",
    "Kraft je Länge auf jedem Rand des Blechs": "Force per length on each side of the [Blech:sg]",
    "Schnitt über dem Träger": "[Schnitt:Sg] above the [Träger:sg]",
    "Schubfeld mit Verstärkung": "[Schubfeld:Sg] with strengthening",
    "Von der Oberkante des Trägers zum Ende der Stütze":
        "From the top of the [Träger:sg] to the end of the [Stütze:sg]",
    (
        "Über dem Träger hat die äussere Naht keinen Platz: c_o muss mindestens {ab:.0f} mm sein, "
        "oder die Flansche sind durchgeschweisst."):
        (
            "Above the [Träger:sg] there is no room for the outer [Naht:sg]: c_o must be at least "
            "{ab:.0f} mm, or the [Flansch:pl] need full penetration."),
    "5 bis 10 mm sind üblich, damit sich die Stücke einpassen lassen":
        "5 to 10 mm are usual, so that the pieces can be fitted in",
    "Abstand der Schrauben am Steg übereinander":
        "Spacing of the [Schraube:pl] at the [Steg:sg], one above the other",
    "Abstand der beiden Reihen am Flansch, quer zum Steg":
        "Distance between the two rows at the [Flansch:sg], across the [Steg:sg]",
    "Am Flansch hintereinander": "At the [Flansch:sg], in line",
    "Am Steg hintereinander": "At the [Steg:sg], in line",
    "Am Steg übereinander": "At the [Steg:sg], one above the other",
    "Auch Druck geht ganz durch die Laschen: in der Fuge berühren sich die Stücke nicht.":
        (
            "Compression too passes entirely through the [Lasche:pl]: the pieces do not touch in "
            "the gap."),
    "Auf jeder Seite des Stosses zwei Reihen, eine auf jeder Seite des Stegs":
        "On each side of the splice two rows, one on each side of the [Steg:sg]",
    (
        "Aussen liegen {aussen:.0f} mm² Blech, innen {innen:.0f} mm²: bei so verschiedenen Flächen"
        " teilt sich die Kraft nicht mehr hälftig, wie hier gerechnet."):
        (
            "There are {aussen:.0f} mm² of [Blech:sg] outside and {innen:.0f} mm² inside: with "
            "areas so different the force no longer splits in half, as calculated here."),
    "Aussen und innen": "Outside and inside",
    "Beide Flansche sind gedrückt.": "Both [Flansch:pl] are in compression.",
    (
        "Biegesteif: zwei Stücke desselben Trägers, mit Laschen an Flanschen und Steg "
        "zusammengeschraubt, für Moment, Querkraft und Normalkraft"):
        (
            "Rigid: two pieces of the same [Träger:sg], bolted together with [Lasche:pl] at the "
            "[Flansch:pl] and the [Steg:sg], for [Moment:sg], [Querkraft:sg] and [Normalkraft:sg]"),
    "Biegung quer zum Steg und Torsion.": "[Biegung:Sg] across the [Steg:sg] and [Torsion:sg].",
    "Breite aussen": "Width outside",
    "Breite der Laschen aussen am Flansch": "Width of the [Lasche:pl] outside the [Flansch:sg]",
    "Breite einer Lasche innen am Flansch, ab seinem Rand":
        "Width of one [Lasche:sg] inside the [Flansch:sg], from its [Rand:sg]",
    "Breite innen": "Width inside",
    (
        "Das Rutschen im Spiel der Löcher: der Träger knickt am Stoss etwas ab. Wo das stört, "
        "braucht es vorgespannte Schrauben, die nicht gleiten."):
        (
            "Slip within the hole clearance: the [Träger:sg] gets a slight kink at the splice. "
            "Where that matters, it takes preloaded [Schraube:pl] that do not slip."),
    "Dazu innen zwei schmale, beidseits des Stegs: die Schrauben scheren in zwei Fugen ab":
        (
            "In addition two narrow ones inside, on both sides of the [Steg:sg]: the [Schraube:pl]"
            " work in two [Schub:sg] planes"),
    "Der Flansch reisst durch die Löcher": "The [Flansch:sg] tears through the holes",
    "der Flansch reisst durch die Löcher": "the [Flansch:sg] tears through the holes",
    (
        "Der Träger selbst, auch sein Kippen: der Stoss gehört dorthin, wo er seitlich gehalten "
        "oder wenig beansprucht ist."):
        (
            "The [Träger:sg] itself, including its [Kippen:sg]: the splice belongs where it is "
            "held laterally or lightly loaded."),
    "Der volle Flansch fliesst": "The full [Flansch:sg] yields",
    "der volle Flansch fliesst": "the full [Flansch:sg] yields",
    "Dicke aussen": "Thickness outside",
    "Dicke der Laschen aussen am Flansch": "Thickness of the [Lasche:pl] outside the [Flansch:sg]",
    "Dicke der Laschen innen am Flansch": "Thickness of the [Lasche:pl] inside the [Flansch:sg]",
    "Dicke einer Lasche am Steg": "Thickness of one [Lasche:sg] at the [Steg:sg]",
    "Dicke innen": "Thickness inside",
    "Die Flansche tragen das ganze Moment als Kräftepaar, der Steg die Querkraft.":
        (
            "The [Flansch:pl] carry the whole [Moment:sg] as a force couple, the [Steg:sg] the "
            "[Querkraft:sg]."),
    "Die Lasche ist breiter als der Flansch: b_L darf höchstens {bis:.0f} mm sein.":
        "The [Lasche:sg] is wider than the [Flansch:sg]: b_L may be at most {bis:.0f} mm.",
    (
        "Die Laschen am Steg passen nicht zwischen die Ausrundungen: sie sind {h:.0f} mm hoch, "
        "Platz ist für {platz:.0f} mm."):
        (
            "The [Lasche:pl] at the [Steg:sg] do not fit between the root radii: they are {h:.0f} "
            "mm high, there is room for {platz:.0f} mm."),
    "Die Laschen an den Flanschen tragen das ganze Moment, die am Steg nur die Querkraft":
        (
            "The [Lasche:pl] at the [Flansch:pl] carry the whole [Moment:sg], those at the "
            "[Steg:sg] only the [Querkraft:sg]"),
    (
        "Die Laschen an einem Flansch sind schwächer als er selbst: sie fliessen bei {laschen:.0f}"
        " kN, er bei {flansch:.0f} kN."):
        (
            "The [Lasche:pl] at one [Flansch:sg] are weaker than the [Flansch:sg] itself: they "
            "yield at {laschen:.0f} kN, it does at {flansch:.0f} kN."),
    "Die Laschen aussen und die beiden innen bekommen je die halbe Kraft eines Flanschs.":
        (
            "The outer [Lasche:pl] and the two inner ones each take half the force of a "
            "[Flansch:sg]."),
    "Die Laschen innen stossen an die Ausrundung: b_I darf höchstens {bis:.0f} mm sein.":
        "The inner [Lasche:pl] run into the root radius: b_I may be at most {bis:.0f} mm.",
    (
        "Die Schrauben am Steg sitzen neben der Mitte des Stosses: die Querkraft bringt ihnen dazu"
        " das Moment V · e_S."):
        (
            "The [Schraube:pl] at the [Steg:sg] sit beside the middle of the splice: the "
            "[Querkraft:sg] adds the [Moment:sg] V · e_S to them."),
    (
        "Die obersten und untersten Schrauben am Steg sind den Schrauben am Flansch im Weg: es "
        "braucht am Steg weniger übereinander oder ein grösseres w."):
        (
            "The top and bottom [Schraube:pl] at the [Steg:sg] are in the way of the [Schraube:pl]"
            " at the [Flansch:sg]: use fewer one above the other at the [Steg:sg] or a larger w."),
    "Druck im Flansch [kN]": "Compression in the [Flansch:sg] [kN]",
    "Druck in den Laschen": "Compression in the [Lasche:pl]",
    "Druckspannung gegen Knickspannung":
        "Compressive [Spannung:sg] against [Knicken:sg] [Spannung:sg]",
    "Druckspannung in der Lasche": "Compressive [Spannung:sg] in the [Lasche:sg]",
    "Druckspannung: aussen und innen je die halbe Kraft":
        "Compressive [Spannung:sg]: half the force outside, half inside",
    "Eine auf jeder Seite des Stegs, bis vor die Ausrundung":
        "One on each side of the [Steg:sg], up to the root radius",
    "Eine auf jeder Seite des Stegs; ihre Höhe folgt aus den Schrauben":
        "One on each side of the [Steg:sg]; their height follows from the [Schraube:pl]",
    "Flansch des Trägers": "[Flansch:Sg] of the [Träger:sg]",
    "Flansch ohne die Löcher": "[Flansch:Sg] without the holes",
    "Flansche und Steg": "[Flansch:Pl] and [Steg:sg]",
    "Fuge zwischen den beiden Trägern": "Gap between the two [Träger:pl]",
    "Grösste Druckspannung in den beiden Laschen":
        "Largest compressive [Spannung:sg] in the two [Lasche:pl]",
    "Höchstens so breit wie der Flansch": "At most as wide as the [Flansch:sg]",
    "Höhe der Laschen am Steg": "Height of the [Lasche:pl] at the [Steg:sg]",
    "Je Flansch eine Lasche auf seiner Aussenseite: die Schrauben scheren in einer Fuge ab":
        (
            "One [Lasche:sg] per [Flansch:sg], on its outer face: the [Schraube:pl] work in one "
            "[Schub:sg] plane"),
    "Jeder Teil nimmt so viel vom Moment, wie seiner Steifigkeit entspricht":
        "Each part takes as much of the [Moment:sg] as its [Steifigkeit:sg] calls for",
    "Keine Lasche ist gedrückt.": "No [Lasche:sg] is in compression.",
    "Kraft im gedrückten Flansch": "Force in the [Flansch:sg] in compression",
    "Kraft im gezogenen Flansch": "Force in the [Flansch:sg] in tension",
    "Lasche am Steg": "[Lasche:Sg] at the [Steg:sg]",
    "Lasche aussen": "Outer [Lasche:sg]",
    "Lasche aussen: die halbe Kraft": "Outer [Lasche:sg]: half the force",
    "Laschen am Flansch": "[Lasche:Pl] at the [Flansch:sg]",
    "Laschen am Steg": "[Lasche:Pl] at the [Steg:sg]",
    "Laschen innen": "Inner [Lasche:pl]",
    "Laschen innen: zusammen die halbe Kraft": "Inner [Lasche:pl]: half the force together",
    "Länge der Laschen am Flansch": "Length of the [Lasche:pl] at the [Flansch:sg]",
    "Länge der Laschen am Steg": "Length of the [Lasche:pl] at the [Steg:sg]",
    "M in den Schrauben am Steg [kNm]": "M in the [Schraube:pl] at the [Steg:sg] [kNm]",
    "Moment am äussersten Loch, höchstens": "[Moment:Sg] at the outermost hole, at most",
    (
        "Moment und Normalkraft verteilen sich nach der Steifigkeit auf Flansche und Steg, die "
        "Querkraft geht durch den Steg."):
        (
            "[Moment:Sg] and [Normalkraft:sg] are shared between [Flansch:pl] and [Steg:sg] by "
            "[Steifigkeit:sg], the [Querkraft:sg] goes through the [Steg:sg]."),
    (
        "Neben den Schrauben ist die Lasche am Flansch zu schmal: b_L muss mindestens {ab:.0f} mm "
        "sein ({stelle})."):
        (
            "Beside the [Schraube:pl] the [Lasche:sg] at the [Flansch:sg] is too narrow: b_L must "
            "be at least {ab:.0f} mm ({stelle})."),
    (
        "Neben den Schrauben sind die Laschen innen zu schmal: b_I muss mindestens {ab:.0f} mm "
        "sein ({stelle})."):
        (
            "Beside the [Schraube:pl] the inner [Lasche:pl] are too narrow: b_I must be at least "
            "{ab:.0f} mm ({stelle})."),
    "Nur aussen": "Outside only",
    "Nur die Flansche": "Only the [Flansch:pl]",
    "Riss durch die ersten beiden Schrauben": "Tearing through the first two [Schraube:pl]",
    "Schrauben hintereinander am Flansch, in jeder der zwei Reihen einer Seite":
        "[Schraube:Pl] in line at the [Flansch:sg], in each of the two rows of one side",
    "Schrauben hintereinander am Steg, auf einer Seite des Stosses":
        "[Schraube:Pl] in line at the [Steg:sg], on one side of the splice",
    "Schrauben im Stoss": "[Schraube:Pl] in the splice",
    "Schrauben übereinander am Steg": "[Schraube:Pl] one above the other at the [Steg:sg]",
    "Teil der Normalkraft, der durch den Steg geht":
        "Part of the [Normalkraft:sg] that goes through the [Steg:sg]",
    "Teil des Moments, der durch den Steg geht":
        "Part of the [Moment:sg] that goes through the [Steg:sg]",
    "Von der Mitte des Stosses zum Schwerpunkt der Schrauben am Steg":
        (
            "From the middle of the splice to the [Schwerpunkt:sg] of the [Schraube:pl] at the "
            "[Steg:sg]"),
    "Wo stossen": "Where to splice",
    "Zug im Flansch [kN]": "Tension in the [Flansch:sg] [kN]",
    "Zug im Flansch am Stoss": "Tension in the [Flansch:sg] at the splice",
    "Zwischen den Achsen der Flansche": "Between the centre lines of the [Flansch:pl]",
    "am Steg": "at the [Steg:sg]",
    "am Steg übereinander: je weiter auseinander, desto mehr Moment tragen sie":
        (
            "one above the other at the [Steg:sg]: the further apart, the more [Moment:sg] they "
            "carry"),
    (
        "am besten dort, wo das Moment klein ist: im Durchlaufträger etwa bei einem Fünftel der "
        "Spannweite neben der Stütze"):
        (
            "best where the [Moment:sg] is small: in a [Durchlaufträger:sg] at about one fifth of "
            "the [Spannweite:sg] beside the [Stütze:sg]"),
    "am gedrückten Flansch": "at the [Flansch:sg] in compression",
    "am gezogenen Flansch": "at the [Flansch:sg] in tension",
    "das Moment; ob oben oder unten Zug ist, spielt keine Rolle":
        "the [Moment:sg]; whether the tension is at top or bottom does not matter",
    "das Stück zwischen den Schrauben reisst aus": "the piece between the [Schraube:pl] tears out",
    (
        "der Steg trägt je nach Profil 5 bis 20 % davon. Tragen nur die Flansche, werden ihre "
        "Laschen stärker und die Schrauben am Steg weniger"):
        (
            "the [Steg:sg] carries 5 to 20 % of it, depending on the [Profil:sg]. If only the "
            "[Flansch:pl] carry it, their [Lasche:pl] get stronger and the [Schraube:pl] at the "
            "[Steg:sg] fewer"),
    "die Streifen neben den Schrauben reissen aus": "the strips beside the [Schraube:pl] tear out",
    "die schmaleren Streifen neben den Schrauben reissen aus":
        "the narrower strips beside the [Schraube:pl] tear out",
    "ein I-Profil, auf beiden Seiten des Stosses dasselbe":
        "an I-[Profil:sg], the same on both sides of the splice",
    "in den Laschen am Steg": "in the [Lasche:pl] at the [Steg:sg]",
    "in den Laschen innen": "in the inner [Lasche:pl]",
    "in den beiden Laschen am Steg": "in the two [Lasche:pl] at the [Steg:sg]",
    "in der Lasche aussen": "in the outer [Lasche:sg]",
    (
        "sie scheren immer in zwei Fugen ab. Zwei hintereinander helfen gegen das Moment, das die "
        "Querkraft neben der Mitte des Stosses macht"):
        (
            "they always work in two [Schub:sg] planes. Two in line help against the [Moment:sg] "
            "that the [Querkraft:sg] causes beside the middle of the splice"),
    "so gross, dass die Mutter neben der Ausrundung und den Laschen am Steg Platz hat":
        (
            "large enough for the nut to fit beside the root radius and the [Lasche:pl] at the "
            "[Steg:sg]"),
    (
        "so scheren die Schrauben in zwei Fugen ab, und der Stoss wird kürzer. Aussen und innen "
        "soll etwa gleich viel Blech liegen"):
        (
            "then the [Schraube:pl] work in two [Schub:sg] planes and the splice gets shorter. "
            "There should be about as much [Blech:sg] inside as outside"),
    (
        "{profil}, gestossen mit Laschen an beiden Flanschen und am Steg. Je Seite des Stosses {n}"
        " Schrauben {schraube} an jedem Flansch und {m} am Steg."):
        (
            "{profil}, spliced with [Lasche:pl] at both [Flansch:pl] and at the [Steg:sg]. Per "
            "side of the splice {n} [Schraube:pl] {schraube} at each [Flansch:sg] and {m} at the "
            "[Steg:sg]."),
    "üblich ist jede etwas dicker als der halbe Steg, mindestens 6 mm":
        "usually each is a little thicker than half the [Steg:sg], at least 6 mm",
    "Blick auf den oberen Flansch": "[Ansicht:Sg] of the top [Flansch:sg]",
    (
        "die Laschen zusammen etwa so stark wie der Flansch, in gleichem Stahl also etwas mehr "
        "Fläche als er: die Löcher schwächen auch sie"):
        (
            "the [Lasche:pl] together about as strong as the [Flansch:sg], so in the same steel "
            "quality a little more area than it has: the holes weaken them too"),
    (
        "je Seite des Stosses zwei Reihen, eine auf jeder Seite des Stegs. Sie übertragen die Zug-"
        " und die Druckkraft aus dem Moment"):
        (
            "two rows per side of the splice, one on each side of the [Steg:sg]. They transfer the"
            " tension and the compression from the [Moment:sg]"),
    "Abstand der Schrauben hintereinander, am Flansch und am Steg":
        "Spacing of the [Schraube:pl] in line, at the [Flansch:sg] and at the [Steg:sg]",
    "Randabstand am Ende der Laschen und des Profils, am Steg auch oben und unten":
        (
            "Distance to the end of the [Lasche:pl] and the [Profil:sg], at the [Steg:sg] also at "
            "top and bottom"),
    "hintereinander, am Flansch und am Steg gleich":
        "in line, the same at the [Flansch:sg] and at the [Steg:sg]",
    "vom Loch zum Ende der Laschen und des Profils, am Steg auch nach oben und unten":
        (
            "from the hole to the end of the [Lasche:pl] and the [Profil:sg], at the [Steg:sg] "
            "also upwards and downwards"),
    "Blick auf den Flansch": "[Ansicht:Sg] of the [Flansch:sg]",
    (
        "Das Rutschen im Spiel der Löcher: die Stütze knickt am Stoss etwas ab. Wo das stört, "
        "braucht es vorgespannte Schrauben, die nicht gleiten."):
        (
            "Slip within the hole clearance: the [Stütze:sg] gets a slight kink at the splice. "
            "Where that matters, it takes preloaded [Schraube:pl] that do not slip."),
    (
        "Die Laschen tragen das ganze Moment, als gäbe es keinen Druck, der es entlastet. Quer "
        "halten sie in jeder Richtung mindestens 2.5 % des Drucks."):
        (
            "The [Lasche:pl] carry the whole [Moment:sg], as if there were no compression to "
            "relieve it. Crosswise they hold at least 2.5 % of the compression in every direction."),
    "Die Stücke liegen mit dem ganzen Querschnitt auf":
        "The pieces are in contact over the whole [Querschnitt:sg]",
    (
        "Die Stücke sind eben gesägt und stehen aufeinander: die Laschen halten Moment, Zug und "
        "Querkraft"):
        (
            "The pieces are sawn flat and stand on each other: the [Lasche:pl] hold [Moment:sg], "
            "tension and [Querkraft:sg]"),
    "Druck durch Kontakt [kN]": "Compression through contact [kN]",
    (
        "Druck geht durch die Fuge, von Stück zu Stück. Das ist nur dort erlaubt, wo die Stütze "
        "gleich neben dem Stoss seitlich gehalten ist, und mit ebenen Enden."):
        (
            "Compression goes through the contact faces, from piece to piece. That is allowed only"
            " where the [Stütze:sg] is held laterally right next to the splice, and with flat "
            "ends."),
    "Druck in der Fuge gegen Widerstand": "Compression at the contact against [Widerstand:sg]",
    "Durch Kontakt": "Through contact",
    "Durch die Laschen": "Through the [Lasche:pl]",
    "Fuge zwischen den beiden Stücken": "Gap between the two pieces",
    "Kontakt in der Fuge": "Contact at the splice",
    "So viel halten die Laschen quer mindestens, in jeder Richtung":
        "The [Lasche:pl] hold at least this much crosswise, in every direction",
    "V in den Laschen [kN]": "V in the [Lasche:pl] [kN]",
    (
        "Zwei Stücke derselben Stütze, mit Laschen verschraubt; der Druck geht durch die Laschen "
        "oder durch Kontakt"):
        (
            "Two pieces of the same [Stütze:sg], bolted together with [Lasche:pl]; compression "
            "goes through the [Lasche:pl] or through contact"),
    "Zwischen den Stücken bleibt eine Fuge, und die Laschen tragen alles":
        "A gap remains between the pieces, and the [Lasche:pl] carry everything",
    "braucht keine ebenen Enden, aber viel mehr Schrauben: der ganze Druck muss über die Fuge":
        (
            "needs no flat ends, but many more [Schraube:pl]: all the compression has to cross the"
            " gap"),
    "die Normalkraft in der Stütze: Druck ist negativ, etwa −800":
        "the [Normalkraft:sg] in the [Stütze:sg]: compression is negative, e.g. −800",
    "die Querkraft; bei Kontakt zählen mindestens 2.5 % des Drucks":
        "the [Querkraft:sg]; with contact at least 2.5 % of the compression counts",
    "ein I-Profil, unter und über dem Stoss dasselbe":
        "an I-[Profil:sg], the same below and above the splice",
    "geht immer durch die Laschen, etwa wenn der Wind abhebt":
        "always goes through the [Lasche:pl], for instance under uplift",
    (
        "je Seite des Stosses zwei Reihen, eine auf jeder Seite des Stegs. Bei Kontakt tragen sie "
        "nur das Moment und Zug"):
        (
            "two rows per side of the splice, one on each side of the [Steg:sg]. With contact they"
            " carry only the [Moment:sg] and tension"),
    "sie tragen die Querkraft und scheren immer in zwei Fugen ab":
        "they carry the [Querkraft:sg] and always work in two [Schub:sg] planes",
    (
        "üblich: die Enden werden gesägt, und die Laschen bleiben kurz. Erlaubt nur neben einem "
        "seitlich gehaltenen Punkt"):
        (
            "usual: the ends are sawn and the [Lasche:pl] stay short. Allowed only next to a point"
            " held laterally"),
    (
        "bei Kontakt meist so dick wie der halbe Flansch, mindestens 8 mm. Geht der Druck durch "
        "die Laschen, zusammen etwa so stark wie der Flansch"):
        (
            "with contact mostly half as thick as the [Flansch:sg], at least 8 mm. If compression "
            "goes through the [Lasche:pl], together about as strong as the [Flansch:sg]"),
    (
        "Die Stütze selbst, auch ihr Knicken: M und N im Stoss sind die Werte aus der Rechnung, "
        "die es enthält, mit dem Moment aus der Verformung."):
        (
            "The [Stütze:sg] itself, including its [Knicken:sg]: M and N at the splice are the "
            "values from the analysis that covers it, including second-order effects."),
    (
        "Ob die Enden eben genug sind und sich beim Bauen nicht verschieben: das gehört in die "
        "Pläne und in die Kontrolle."):
        (
            "Whether the ends are flat enough and do not shift during erection: that has to be "
            "specified and inspected."),
    "das Moment um die starke Achse, mit dem Anteil aus der Verformung (Theorie 2. Ordnung)":
        "the [Moment:sg] about the major [Achse:sg], including second-order effects",
    (
        "gleich über einer Decke, wo die Stütze seitlich gehalten ist: dort biegt sie sich beim "
        "Knicken am wenigsten"):
        (
            "just above a [Decke:sg], where the [Stütze:sg] is held laterally: there it bends "
            "least when it buckles"),
    "Abstand der Reihen übereinander, in der Fuge gemessen":
        "Spacing of the rows one above the other, measured in the joint",
    "Abstand der beiden Schrauben eines Paars, wo sie sich kreuzen":
        "Distance between the two screws of a pair where they cross",
    "Abstand gleich gerichteter Schrauben nebeneinander":
        "Spacing of screws with the same direction, side by side",
    "Alle Schrauben der Verbindung": "All the screws of the connection",
    "Alle gleich gerichtet: sie ziehen den Nebenträger hoch und an den Hauptträger":
        (
            "All in the same direction: they pull the secondary [Träger:sg] up and against the "
            "main [Träger:sg]"),
    "Ausziehfestigkeit rechtwinklig zur Faser": "Withdrawal strength perpendicular to the grain",
    "Breite des Hauptträgers": "Width of the main [Träger:sg]",
    "Breite des Nebenträgers": "Width of the secondary [Träger:sg]",
    "Höhe des Hauptträgers": "Height of the main [Träger:sg]",
    "Höhe des Nebenträgers": "Height of the secondary [Träger:sg]",
    "Das Gewinde im Hauptträger ist zu kurz: mindestens {ab:.0f} mm ({stelle}).":
        "The thread in the main [Träger:sg] is too short: at least {ab:.0f} mm ({stelle}).",
    (
        "Das Gewinde im Nebenträger ist zu kurz: durch das Hirnholz braucht es mindestens {ab:.0f}"
        " mm ({stelle})."):
        (
            "The thread in the secondary [Träger:sg] is too short: through the [Hirnholz:sg] at "
            "least {ab:.0f} mm are needed ({stelle})."),
    "Der Anschluss reicht über {anteil:.0f} % der Höhe: ab 70 % braucht es keine Verstärkung.":
        (
            "The connection extends over {anteil:.0f} % of the height: from 70 % on no "
            "strengthening is needed."),
    (
        "Der Anschluss reisst das Holz mit {F:.1f} kN quer zur Faser auf. Die SIA 265 von 2012 "
        "verlangt hier eine Verstärkung, etwa mit Vollgewindeschrauben."):
        (
            "The connection splits the [Holz:sg] with {F:.1f} kN perpendicular to the grain. SIA "
            "265 of 2012 requires strengthening here, for example with [Vollgewindeschraube:pl]."),
    "Der Hauptträger auf Verdrehen: der Nebenträger hängt nur an einer Seite.":
        "The main [Träger:sg] in [Torsion:sg]: the secondary [Träger:sg] hangs on one side only.",
    "Der Hauptträger ist für diese Schrauben zu schmal: mindestens {ab:.0f} mm ({stelle}).":
        "The main [Träger:sg] is too narrow for these screws: at least {ab:.0f} mm ({stelle}).",
    "Der Nebenträger ist für diese Schrauben zu niedrig: mindestens {ab:.0f} mm ({stelle}).":
        (
            "The secondary [Träger:sg] is not high enough for these screws: at least {ab:.0f} mm "
            "({stelle})."),
    (
        "Der Schwerpunkt des Gewindes liegt im Nebenträger nur {ist:.0f} mm hinter dem Hirnholz, "
        "es braucht {ab:.0f} mm: längere Schrauben oder ein flacherer Winkel helfen."):
        (
            "The centre of the thread in the secondary [Träger:sg] lies only {ist:.0f} mm behind "
            "the [Hirnholz:sg], {ab:.0f} mm are needed: longer screws or a flatter inclination "
            "help."),
    (
        "Der Zug zieht die Hölzer auseinander: Schrauben, die alle auf Zug stehen, brauchen Druck "
        "in der Fuge. Gekreuzte Schrauben tragen auch Zug."):
        (
            "The tension pulls the [Holz:pl] apart: screws that all work in tension need "
            "compression in the joint. Crossed screws also carry tension."),
    "Die Hölzer neben dem Anschluss, auch die Querkraft im Nebenträger.":
        (
            "The [Holz:pl] beside the connection, including the [Querkraft:sg] in the secondary "
            "[Träger:sg]."),
    (
        "Die Querkraft hebt den Nebenträger an: Schrauben, die alle auf Zug stehen, halten nur "
        "nach unten. Gekreuzte Schrauben tragen in beide Richtungen."):
        (
            "The [Querkraft:sg] lifts the secondary [Träger:sg]: screws that all work in tension "
            "hold only downwards. Crossed screws carry in both directions."),
    (
        "Die Schrauben eines Paars kreuzen sich zu nah: es braucht mindestens {ab:.0f} mm von "
        "Achse zu Achse."):
        (
            "The screws of a pair cross too closely: at least {ab:.0f} mm from [Achse:sg] to "
            "[Achse:sg] are needed."),
    (
        "Die Schrauben schauen aus dem Nebenträger: mit {l:.0f} mm Gewinde reichen sie in der Höhe"
        " {ist:.0f} mm von seiner Mitte weg, Platz sind {bis:.0f} mm."):
        (
            "The screws stick out of the secondary [Träger:sg]: with {l:.0f} mm of thread they "
            "reach {ist:.0f} mm from its middle in height, there is room for {bis:.0f} mm."),
    (
        "Die Schrauben schauen hinten aus dem Hauptträger: sie reichen {ist:.0f} mm tief, er ist "
        "{bis:.0f} mm breit."):
        (
            "The screws stick out at the back of the main [Träger:sg]: they reach {ist:.0f} mm "
            "deep, it is {bis:.0f} mm wide."),
    (
        "Die Schrauben schauen oben aus dem Hauptträger: sie brauchen {ist:.0f} mm über der Mitte "
        "des Nebenträgers, Platz sind {bis:.0f} mm."):
        (
            "The screws stick out at the top of the main [Träger:sg]: they need {ist:.0f} mm above"
            " the middle of the secondary [Träger:sg], there is room for {bis:.0f} mm."),
    (
        "Die Schrauben schauen unten aus dem Hauptträger: sie brauchen {ist:.0f} mm unter der "
        "Mitte des Nebenträgers, Platz sind {bis:.0f} mm."):
        (
            "The screws stick out at the bottom of the main [Träger:sg]: they need {ist:.0f} mm "
            "below the middle of the secondary [Träger:sg], there is room for {bis:.0f} mm."),
    (
        "Die äussersten Schrauben sind zu nah am Rand des Nebenträgers: {ist:.0f} mm, es braucht "
        "mindestens {ab:.0f} mm ({stelle})."):
        (
            "The outermost screws are too close to the [Rand:sg] of the secondary [Träger:sg]: "
            "{ist:.0f} mm, at least {ab:.0f} mm are needed ({stelle})."),
    "Druck je Schraube [kN]": "Compression per screw [kN]",
    "Zug je Schraube [kN]": "Tension per screw [kN]",
    (
        "Ein Nebenträger stirnseitig an einem Hauptträger, mit schrägen Schrauben durch die Fuge: "
        "für Querkraft und Normalkraft"):
        (
            "A secondary [Träger:sg] with its end face against a main [Träger:sg], with inclined "
            "screws through the joint: for [Querkraft:sg] and [Normalkraft:sg]"),
    "Gekreuzt": "Crossed",
    "Nur auf Zug": "Tension only",
    "Gewinde im Hauptträger": "Thread in the main [Träger:sg]",
    "Gewinde im Nebenträger": "Thread in the secondary [Träger:sg]",
    "Gewinde im Hauptträger, längs der Schraube": "Thread in the main [Träger:sg], along the screw",
    "Gewinde im Nebenträger, längs der Schraube":
        "Thread in the secondary [Träger:sg], along the screw",
    "Gewinde im Holz": "Thread in the [Holz:sg]",
    "Grösster Druck in einer Schraube gegen ihren Knickwiderstand":
        "Largest compression in a screw against its [Widerstand:sg] to [Knicken:sg]",
    "Grösster Zug in einer Schraube gegen ihren Zugwiderstand":
        "Largest tension in a screw against its tensile [Widerstand:sg]",
    "Hauptträger": "Main [Träger:sg]",
    "Nebenträger": "Secondary [Träger:sg]",
    "der Hauptträger": "the main [Träger:sg]",
    "der Nebenträger": "the secondary [Träger:sg]",
    "Hirnholz ab": "[Hirnholz:Sg] from",
    "Kreuzende ab": "Crossing from",
    (
        "Im Hauptträger liegt der Schwerpunkt eines Gewindes zu nah am Rand: {ist:.0f} mm, es "
        "braucht mindestens {ab:.0f} mm ({stelle})."):
        (
            "In the main [Träger:sg] the centre of a thread lies too close to the [Rand:sg]: "
            "{ist:.0f} mm, at least {ab:.0f} mm are needed ({stelle})."),
    (
        "Im Nebenträger liegt der Schwerpunkt eines Gewindes zu nah am Rand: {ist:.0f} mm, es "
        "braucht mindestens {ab:.0f} mm ({stelle})."):
        (
            "In the secondary [Träger:sg] the centre of a thread lies too close to the [Rand:sg]: "
            "{ist:.0f} mm, at least {ab:.0f} mm are needed ({stelle})."),
    "Im Paar": "Within the pair",
    "In der Feuchteklasse 3 sind Schrauben durch das Hirnholz nicht zulässig ({stelle}).":
        "In [Feuchteklasse:sg] 3, screws through the [Hirnholz:sg] are not permitted ({stelle}).",
    "In der Höhe": "In height",
    (
        "Je Paar eine Schraube auf Zug und eine auf Druck: trägt Querkraft in beide Richtungen, "
        "dazu Zug und Druck"):
        (
            "Per pair one screw in tension and one in compression: carries [Querkraft:sg] in both "
            "directions, plus tension and compression"),
    (
        "Jede Schraube wirkt nur in ihrer Achse, und alle gleich gerichteten gleich stark. Reibung"
        " in der Fuge zählt nicht mit."):
        (
            "Each screw acts only along its [Achse:sg], and all with the same direction equally. "
            "Friction in the joint does not count."),
    "Knickwiderstand einer Schraube im Holz, als Bemessungswert":
        "[Widerstand:Sg] to [Knicken:sg] of a screw in the [Holz:sg], as [Bemessungswert:a]",
    "Zugwiderstand einer Schraube, als Bemessungswert":
        "Tensile [Widerstand:sg] of a screw, as [Bemessungswert:a]",
    "Kraft gegen Widerstand einer Schraube": "Force against [Widerstand:sg] of a screw",
    "Kraft in der am stärksten belasteten Schraube": "Force in the most heavily loaded screw",
    "Mindestabstand vom Hirnholz zum Schwerpunkt des Gewindes":
        "Minimum distance from the [Hirnholz:sg] to the centre of the thread",
    "Mindestabstand zweier Schrauben, die sich kreuzen":
        "Minimum distance between two screws that cross",
    "Mindestabstände nach Tabelle 36; Zug und Knicken der Schraube bleiben offen":
        (
            "Minimum distances according to Table 36; tension and [Knicken:sg] of the screw remain"
            " open"),
    "Nebeneinander stehen die Schrauben zu eng: hier braucht es mindestens {ab:.0f} mm.":
        "Side by side the screws are too close: at least {ab:.0f} mm are needed here.",
    (
        "Übereinander stehen die Schrauben zu eng: unter diesem Winkel braucht es mindestens "
        "{ab:.0f} mm ({stelle})."):
        (
            "One above the other the screws are too close: with this inclination at least {ab:.0f}"
            " mm are needed ({stelle})."),
    "Nebenträger tiefer um": "Secondary [Träger:sg] lower by",
    (
        "Nebenträger {b:.0f} × {h:.0f} mm aus {holz}, stirnseitig an einem Hauptträger {b_2:.0f} ×"
        " {h_2:.0f} mm aus {holz_2}. V und N wirken in der Fuge, in der Mitte der Schrauben."):
        (
            "Secondary [Träger:sg] {b:.0f} × {h:.0f} mm of {holz}, with its end face against a "
            "main [Träger:sg] {b_2:.0f} × {h_2:.0f} mm of {holz_2}. V and N act in the joint, at "
            "the middle of the screws."),
    "Nenndurchmesser der Schrauben": "Nominal diameter of the screws",
    "Paare nebeneinander": "Pairs side by side",
    "Paare übereinander": "Pairs one above the other",
    "Scherfestigkeit am Gewinde, unter diesem Winkel":
        "[Schub:Sg] strength at the thread, with this inclination",
    "Schräge Schrauben": "Inclined screws",
    "Verdrehen": "Twisting",
    "Vom beanspruchten Rand bis zum entferntesten Verbindungsmittel":
        "From the loaded [Rand:sg] to the furthest fastener",
    "Von der Oberkante des Hauptträgers bis zur Oberkante des Nebenträgers":
        "From the top of the main [Träger:sg] to the top of the secondary [Träger:sg]",
    "Was das Gewinde einer Schraube hält, auf Ausziehen und Eindrücken":
        "What the thread of a screw holds, against pulling out and pushing in",
    "Was der Anschluss quer zur Faser bringt":
        "What the connection brings perpendicular to the grain",
    "Was die schrägen Schrauben in die Fuge drücken":
        "What the inclined screws press into the joint",
    "Widerstände der Schraube nach: {quelle}.":
        "[Widerstand:Pl] of the screw according to: {quelle}.",
    (
        "Wie weit der Hauptträger neben den Schrauben weitergeht: bis zu seinem Ende braucht es "
        "zehn Durchmesser."):
        (
            "How far the main [Träger:sg] continues beside the screws: up to its end ten diameters"
            " are needed."),
    "Winkel zwischen Schraube und Achse des Nebenträgers":
        "Inclination of the screw to the [Achse:sg] of the secondary [Träger:sg]",
    "Winkel zwischen Schraube und Faser": "Inclination of the screw to the grain",
    "Zu den Widerständen der Schraube fehlt noch, woher sie kommen: Produkt und Datenblatt.":
        (
            "For the [Widerstand:pl] of the screw the source is still missing: product and data "
            "sheet."),
    "Zug in einer Schraube: alle zusammen heben V": "Tension in a screw: all together lift V",
    "Zug und Knicken der Schrauben": "Tension and [Knicken:sg] of the screws",
    "Zug- und Knickwiderstand der Schraube und ihre Mindestabstände vom Hersteller":
        (
            "[Widerstand:Pl] of the screw to tension and [Knicken:sg] and its minimum distances "
            "from the manufacturer"),
    "das Knicken der Schraube": "the [Knicken:sg] of the screw",
    "der Zug in der Schraube": "the tension in the screw",
    "der Nebenträger hängt an einer Seite und dreht den Hauptträger: das prüft die App nicht":
        (
            "the secondary [Träger:sg] hangs on one side and twists the main [Träger:sg]: the app "
            "does not check this"),
    "die Normalkraft, Zug ist positiv": "the [Normalkraft:sg], tension is positive",
    "die Querkraft des Nebenträgers, nach unten positiv":
        "the [Querkraft:sg] of the secondary [Träger:sg], positive downwards",
    (
        "die SIA 265 verlangt, dass die Schraube nicht reisst und nicht knickt, nennt aber keinen "
        "Widerstand dafür. Dieser Nachweis bleibt offen"):
        (
            "SIA 265 requires that the screw neither tears nor buckles but gives no "
            "[Widerstand:sg] for it. This [Nachweis:sg] remains open"),
    (
        "die Schraube braucht mindestens beide Längen zusammen. Am meisten trägt sie, wo sie in "
        "beiden Hölzern gleich gut hält"):
        (
            "the screw needs at least both lengths together. It carries most where it holds "
            "equally well in both [Holz:pl]"),
    "die Schrauben gehen in der Mitte des Nebenträgers durch die Fuge":
        "the screws pass through the joint at the middle of the secondary [Träger:sg]",
    (
        "die Schrauben ziehen die Hölzer aneinander, den Rest trägt der Druck in der Fuge. Abheben"
        " hält das nicht"):
        (
            "the screws pull the [Holz:pl] together, the compression in the joint carries the "
            "rest. This does not hold against uplift"),
    "die Widerstände der Schraube und ihre kleineren Abstände stehen in ihrer Zulassung":
        "the [Widerstand:pl] of the screw and its smaller distances are given in its approval",
    "durch das Hirnholz dürfen Schrauben nur in den Klassen 1 und 2":
        "screws may go through the [Hirnholz:sg] only in classes 1 and 2",
    (
        "eine Schraube des Paars zieht, die andere drückt: zusammen tragen sie wie ein kleines "
        "Fachwerk"):
        (
            "one screw of the pair pulls, the other pushes: together they carry like a small "
            "[Fachwerk:sg]"),
    "je Kombination die Bemessungswerte in der Fuge":
        "for each combination the [Bemessungswert:pl] in the joint",
    (
        "je steiler die Schrauben, desto mehr Querkraft tragen sie; je flacher, desto weiter liegt"
        " ihr Gewinde hinter dem Hirnholz"):
        (
            "the steeper the screws, the more [Querkraft:sg] they carry; the flatter, the further "
            "their thread lies behind the [Hirnholz:sg]"),
    "null, wo beide oben bündig sind": "zero where both are flush at the top",
    (
        "reichen die Schrauben über weniger als 70 % der Höhe, kann das Holz aufreissen: dann "
        "braucht es eine Verstärkung, etwa Schrauben quer zur Faser neben dem Anschluss"):
        (
            "if the screws extend over less than 70 % of the height, the [Holz:sg] may split: then"
            " strengthening is needed, for example screws perpendicular to the grain beside the "
            "connection"),
    (
        "{n} {n:Vollgewindeschraube|Vollgewindeschrauben} {d}, das Gewinde mindestens {l:.0f} mm "
        "lang: {l_1:.0f} mm im Nebenträger und {l_2:.0f} mm im Hauptträger."):
        (
            "{n} {n:fully threaded screw|fully threaded screws} {d}, the thread at least {l:.0f} "
            "mm long: {l_1:.0f} mm in the secondary [Träger:sg] and {l_2:.0f} mm in the main "
            "[Träger:sg]."),
    "Blick auf die Fuge": "[Ansicht:Sg] of the joint",
    (
        "Der Kern des Gewindes misst 0.6 bis 0.75 vom Nenndurchmesser: nur dafür gilt die "
        "Ausziehfestigkeit der Norm."):
        (
            "The thread root measures 0.6 to 0.75 of the nominal diameter: the withdrawal strength"
            " of the [Norm:sg] is valid only for that."),
    (
        "Die Norm verlangt den Nachweis ({stelle}), nennt aber keinen Widerstand: mit «Nach "
        "Datenblatt» lassen sich Zug und Knicken der gewählten Schraube eingeben."):
        (
            "The [Norm:sg] requires this [Nachweis:sg] ({stelle}) but gives no [Widerstand:sg]: "
            "with “According to data sheet”, tension and [Knicken:sg] of the chosen screw can be "
            "entered."),
    "Nur nach Norm": "According to the [Norm:sg] only",
    "Vollgewinde­schrauben": "[Vollgewindeschraube:Pl]",
    (
        "1.5 bis 3 mm dick, Löcher von 5 mm für Nägel ⌀4, im Raster von 20 mm. Ab 2 mm tragen die "
        "Nägel mehr"):
        (
            "1.5 to 3 mm thick, holes of 5 mm for ⌀4 nails, in a grid of 20 mm. From 2 mm the "
            "nails carry more"),
    "Abstand der Löcher im Blech, in beiden Richtungen":
        "Spacing of the holes in the [Blech:sg], in both directions",
    "Abstände der Nägel": "Distances of the nails",
    "Beide Blöcke halten hinten auf Zug": "Both blocks hold at the back in tension",
    "Das Blech hat überall Löcher, auch wo kein Nagel steckt":
        "The [Blech:sg] has holes everywhere, also where there is no nail",
    "Das Loch im Blech ist kleiner als der Nagel: {loch:.1f} statt mindestens {d:.1f} mm.":
        (
            "The hole in the [Blech:sg] is smaller than the nail: {loch:.1f} instead of at least "
            "{d:.1f} mm."),
    "Das Lochraster muss grösser sein als ein Loch.":
        "The hole spacing must be larger than a hole.",
    "Der Abstand {zeichen} ist zu gross: höchstens {bis:.0f} mm ({stelle}).":
        "The distance {zeichen} is too large: at most {bis:.0f} mm ({stelle}).",
    "Der Abstand {zeichen} trifft das Lochraster von {raster:.0f} mm nicht.":
        "The distance {zeichen} does not match the hole spacing of {raster:.0f} mm.",
    (
        "Die Nägel sind zu kurz: sie stecken {ist:.0f} mm im Holz, es braucht mindestens {ab:.0f} "
        "mm ({stelle})."):
        (
            "The nails are too short: they go {ist:.0f} mm into the [Holz:sg], at least {ab:.0f} "
            "mm is needed ({stelle})."),
    "Die Nägel stecken tief genug für den vollen Widerstand.":
        "The nails go deep enough for the full [Widerstand:sg].",
    "Die Nägel stecken weniger als 9 Durchmesser tief und tragen darum weniger.":
        "The nails go less than 9 diameters deep and therefore carry less.",
    (
        "Die Nägel von beiden Seiten kommen sich zu nahe: von der Spitze bis zur anderen Seite "
        "braucht es mehr als {ab:.0f} mm, da sind {ist:.0f} mm ({stelle}). Kürzere Nägel oder ein "
        "breiteres Holz helfen."):
        (
            "The nails from the two sides come too close to each other: from the tip to the other "
            "side more than {ab:.0f} mm is needed, there are {ist:.0f} mm ({stelle}). Shorter "
            "nails or a wider [Holz:sg] help."),
    "Die kleinsten der SIA 265, aufgerundet auf ein Lochraster von 20 mm":
        "The smallest of SIA 265, rounded up to a hole spacing of 20 mm",
    "Direkt eingeschlagen: üblich, bis ρ_k = 420 kg/m³":
        "Driven directly: usual, up to ρ_k = 420 kg/m³",
    "Durchmesser der Löcher im Blech": "Diameter of the holes in the [Blech:sg]",
    "Ein Lochblech trägt nur zwischen den Löchern":
        "A perforated [Blech:sg] carries only between the holes",
    "Frei, ab den Mindestabständen der SIA 265": "Free, from the minimum distances of SIA 265",
    (
        "Holz mit einer Rohdichte ρ_k von {rho:.0f} kg/m³ ist vorzubohren: ohne geht es nur bis "
        "{bis:.0f} kg/m³ ({stelle})."):
        (
            "[Holz:Sg] with a density ρ_k of {rho:.0f} kg/m³ must be predrilled: without, it is "
            "only possible up to {bis:.0f} kg/m³ ({stelle})."),
    "Im Blech, mit allen seinen Löchern.": "In the [Blech:sg], with all its holes.",
    "In schwererem Holz nötig: die Abstände dürfen kleiner sein":
        "Needed in heavier [Holz:sg]: the distances may be smaller",
    "Kraft an der am stärksten ausgenützten Stelle, für zwei Nägel":
        "Force at the most utilised position, for two nails",
    "Kraft gegen Widerstand einer Stelle": "Force against [Widerstand:sg] of one position",
    (
        "Lochbleche sind oft aus S250GD. Seine Zugfestigkeit von 330 N/mm² ist kleiner als die von"
        " S235: beide Werte am Material eintragen"):
        (
            "Perforated [Blech:pl] are often made of S250GD. Its [Zugfestigkeit:sg] of 330 N/mm² "
            "is smaller than that of S235: enter both values in the [Material:sg]"),
    "Lochdurchmesser": "Hole diameter",
    "Lochleibungsfestigkeit längs der Faser, nicht vorgebohrt":
        "Embedment strength parallel to the grain, not predrilled",
    "Länge eines Nagels": "Length of a nail",
    "Längs der Faser: ab 12 Durchmessern Tiefe, mit dickem Blech":
        "Parallel to the grain: from a depth of 12 diameters, with a thick [Blech:sg]",
    "Längs der Faser: mit tiefen Nägeln und dickem Blech mehr":
        "Parallel to the grain: more with deep nails and a thick [Blech:sg]",
    "Nägel im Holz": "Nails in the [Holz:sg]",
    "Oder auf Abscheren, am Boden und an beiden Flanken":
        "Or in [Schub:sg], at the bottom and on both sides",
    "Ohne Vorbohrung": "Without predrilling",
    "Querschnitt: Nägel bis 5 mm ohne Vorbohrung schwächen ihn nicht":
        "[Querschnitt:Sg]: nails up to 5 mm without predrilling do not weaken it",
    (
        "Rillennägel, auf jeder Seite gleich viele an denselben Stellen. Reihen und Spalten gelten"
        " je Seite"):
        (
            "Ringed nails, the same number on each side at the same positions. The rows and the "
            "nails one behind the other apply per side"),
    "Schnitt durch die Nägel": "[Schnitt:Sg] through the nails",
    "Seine Breite, neben den Nägeln": "Its width, beside the nails",
    "Seine Länge bis zum Hirnholz, neben den Nägeln":
        "Its length up to the [Hirnholz:sg], beside the nails",
    "So tief reicht der Block, der auf jeder Seite ausreisst":
        "This is how deep the block goes that tears out on each side",
    "So tief steckt ein Nagel im Holz": "This is how deep a nail goes into the [Holz:sg]",
    "Verschiebungsmodul je Nagel und Fuge, längs der Faser":
        "Slip modulus per nail and joint, parallel to the grain",
    "Vorgebohrt": "Predrilled",
    "Weniger als 9 Durchmesser tief: im Verhältnis weniger":
        "Less than 9 diameters deep: proportionally less",
    "Widerstand einer Stelle: zwei Nägel, von jeder Seite einer":
        "[Widerstand:Sg] of one position: two nails, one from each side",
    "Zugfestigkeit der Nägel, mindestens": "[Zugfestigkeit:Sg] of the nails, at least",
    (
        "Zwei dünne Lochbleche aussen am Holz, von beiden Seiten genagelt: für Zug, Querkraft und "
        "Moment"):
        (
            "Two thin perforated [Blech:pl] outside on the [Holz:sg], nailed from both sides: for "
            "tension, [Querkraft:sg] and [Moment:sg]"),
    "bis zum Hirnholz. Reissen die Blöcke mit den Nägeln aus, hilft hier am meisten":
        (
            "to the [Hirnholz:sg]. If the blocks with the nails tear out, more distance here helps"
            " the most"),
    "die Blöcke mit den Nägeln, die ausreissen": "the blocks with the nails that tear out",
    "längs der Faser, von Nagel zu Nagel: ein Vielfaches des Lochrasters":
        "parallel to the grain, from nail to nail: a multiple of the hole spacing",
    (
        "nötig in schwerem Holz, etwa Eiche oder Buche. Die Nägel dürfen dann näher beieinander "
        "stehen"):
        (
            "needed in heavy [Holz:sg], for example oak or beech. The nails may then stand closer "
            "together"),
    "quer zur Faser, von Reihe zu Reihe: ebenso":
        "perpendicular to the grain, from row to row: likewise",
    (
        "voll trägt ein Nagel ab 9 Durchmessern im Holz, längs der Faser steigt es bis 12. Zu "
        "lange kommen denen der anderen Seite zu nahe"):
        (
            "a nail carries fully from 9 diameters in the [Holz:sg], parallel to the grain it "
            "increases up to 12. Nails that are too long come too close to those of the other side"),
    "zwei gleiche Lochbleche, je eines auf jeder Seite des Holzes. Jedes bekommt die Hälfte":
        (
            "two identical perforated [Blech:pl], one on each side of the [Holz:sg]. Each receives"
            " half"),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Lochblechen von {t:.1f} mm, auf jeder Seite "
        "mit {n} Rillennägeln {nagel}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, between two perforated [Blech:pl] of {t:.1f} mm, with "
            "{n} ringed nails {nagel} on each side."),
    (
        "Das Holz ist vorgebohrt. In den Fugen liegt der volle Schaft, und die Nägel haben "
        "mindestens 600 N/mm² Zugfestigkeit und auf 8 Durchmessern Rillen ({stelle})."):
        (
            "The [Holz:sg] is predrilled. The full shank lies in the joints, and the nails have a "
            "[Zugfestigkeit:sg] of at least 600 N/mm² and rings over 8 diameters ({stelle})."),
    (
        "Die Nägel sind ohne Vorbohrung eingeschlagen, rechtwinklig zur Faser. Sie haben "
        "mindestens 600 N/mm² Zugfestigkeit und auf 8 Durchmessern Rillen ({stelle})."):
        (
            "The nails are driven without predrilling, at right angles to the grain. They have a "
            "[Zugfestigkeit:sg] of at least 600 N/mm² and rings over 8 diameters ({stelle})."),
    "Der gewöhnliche Nagel": "The ordinary nail",
    "Die Laschen sind dünner als 9 Durchmesser, darum tragen die Nägel weniger.":
        "The [Lasche:pl] are thinner than 9 diameters, so the nails carry less.",
    (
        "Die Laschen sind zu dünn für diese Nägel: {ist:.0f} mm, es braucht mindestens {ab:.0f} mm"
        " ({stelle})."):
        (
            "The [Lasche:pl] are too thin for these nails: {ist:.0f} mm, at least {ab:.0f} mm is "
            "needed ({stelle})."),
    (
        "Die Nägel sind ohne Vorbohrung eingeschlagen, rechtwinklig zur Faser, und haben "
        "mindestens 600 N/mm² Zugfestigkeit ({stelle}). Dass die Stäbe aufeinander drücken, zählt "
        "nicht."):
        (
            "The nails are driven without predrilling, at right angles to the grain, and have a "
            "[Zugfestigkeit:sg] of at least 600 N/mm² ({stelle}). That the [Stab:pl] press against"
            " each other does not count."),
    (
        "Stab und Laschen sind vorgebohrt. In den Fugen liegt der volle Schaft, und die Nägel "
        "haben mindestens 600 N/mm² Zugfestigkeit ({stelle}). Dass die Stäbe aufeinander drücken, "
        "zählt nicht."):
        (
            "[Stab:Sg] and [Lasche:pl] are predrilled. The full shank lies in the joints, and the "
            "nails have a [Zugfestigkeit:sg] of at least 600 N/mm² ({stelle}). That the [Stab:pl] "
            "press against each other does not count."),
    "Die kleinsten der SIA 265, aufgerundet auf 5 mm":
        "The smallest of SIA 265, rounded up to 5 mm",
    (
        "Ein Stab in der Länge gestossen, mit zwei Laschen aus Holz, von beiden Seiten genagelt: "
        "für Zug, Druck, Querkraft und Moment"):
        (
            "[Stab:A] spliced lengthwise, with two [Lasche:pl] of [Holz:sg], nailed from both "
            "sides: for tension, compression, [Querkraft:sg] and [Moment:sg]"),
    "Eine Lasche unter 9 Durchmessern Dicke: im Verhältnis weniger":
        "[Lasche:A] less than 9 diameters thick: proportionally less",
    "Glatt": "Smooth",
    "Hebelarm von der Mitte des Stosses zu den Nägeln":
        "[Hebelarm:Sg] from the middle of the splice to the nails",
    "Hält besser: trägt längs der Faser etwas mehr":
        "Holds better: carries slightly more parallel to the grain",
    "In jeder Richtung zur Faser gleich": "The same in every direction to the grain",
    "Mit Rillen": "With rings",
    "So tief reicht der Block, der ausreisst": "This is how deep the block goes that tears out",
    "Zur Verschiebung kommt der Schlupf dazu, etwa 0.5 bis 1 mm ({stelle}).":
        "The [Verschiebung:sg] is increased by the slip, about 0.5 to 1 mm ({stelle}).",
    "der Block mit den Nägeln, der ausreisst": "the block with the nails that tears out",
    (
        "die Lasche und mindestens 9 Durchmesser im Stab. Zu lange kommen denen der anderen Seite "
        "zu nahe"):
        (
            "the [Lasche:sg] and at least 9 diameters in the [Stab:sg]. Nails that are too long "
            "come too close to those from the other side"),
    (
        "die Normalkraft, Zug ist positiv. Auch ein Druck geht ganz über die Nägel, nicht von Stab"
        " zu Stab"):
        (
            "the [Normalkraft:sg], tension is positive. Compression too goes entirely through the "
            "nails, not from [Stab:sg] to [Stab:sg]"),
    (
        "dort gelten V, N und M. Bis zu den Nägeln kommt das Moment V · z dazu. Gerechnet ist eine"
        " Seite, die andere ist gleich"):
        (
            "V, N and M apply there. Up to the nails the [Moment:sg] V · z is added. One side is "
            "calculated, the other is the same"),
    "längs der Faser, von Nagel zu Nagel": "parallel to the grain, from nail to nail",
    (
        "mindestens 9 Nageldurchmesser dick, sonst tragen die Nägel weniger. Unter Zug braucht es "
        "oft mehr: die Nägel ziehen an der Innenseite der Lasche und biegen sie"):
        (
            "at least 9 nail diameters thick, otherwise the nails carry less. In tension more is "
            "often needed: the nails pull at the inner face of the [Lasche:sg] and bend it"),
    (
        "mit Rillen trägt ein Nagel ohne Vorbohrung längs der Faser etwas mehr, vorgebohrt etwas "
        "weniger"):
        (
            "with rings a nail carries slightly more parallel to the grain without predrilling, "
            "slightly less when predrilled"),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Laschen aus {lasche} von {t:.0f} mm. Durch "
        "jede Lasche gehen auf jeder Seite des Stosses {n} Rillennägel {nagel}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, between two [Lasche:pl] of {lasche}, {t:.0f} mm thick. "
            "Through each [Lasche:sg] go {n} ring shank nails {nagel} on each side of the splice."),
    (
        "{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Laschen aus {lasche} von {t:.0f} mm. Durch "
        "jede Lasche gehen auf jeder Seite des Stosses {n} glatte Nägel {nagel}."):
        (
            "{holz}, {b:.0f} × {h:.0f} mm, between two [Lasche:pl] of {lasche}, {t:.0f} mm thick. "
            "Through each [Lasche:sg] go {n} smooth nails {nagel} on each side of the splice."),
    (
        "auf jeder Seite gleich viele, an denselben Stellen. Reihen und Spalten gelten je Lasche "
        "und je Seite des Stosses"):
        (
            "the same number on each side, at the same positions. The numbers apply per "
            "[Lasche:sg] and per side of the splice"),
    "0, wenn das Datenblatt keinen nennt": "0 if the data sheet gives none",
    "Beide Richtungen zusammen": "Both directions together",
    "Datenblatt": "Data sheet",
    "Der Nebenträger drückt nach unten, und der Widerstand dagegen ist null.":
        "The secondary [Träger:sg] presses down, and the [Widerstand:sg] to that is zero.",
    (
        "Der Nebenträger reicht {ist:.0f} mm unter den Hauptträger: dort findet der Schuh keinen "
        "Halt."):
        (
            "The secondary [Träger:sg] reaches {ist:.0f} mm below the main [Träger:sg]: the hanger"
            " has nothing to be fixed to there."),
    "Der Nebenträger zieht am Schuh, und der Schuh hat keinen Widerstand dagegen.":
        (
            "The secondary [Träger:sg] pulls on the hanger, and the hanger has no [Widerstand:sg] "
            "to that."),
    "Der Schuh ist höher als der Nebenträger: höchstens {bis:.0f} mm.":
        "The hanger is higher than the secondary [Träger:sg]: at most {bis:.0f} mm.",
    (
        "Der Schuh ist {h_S:.0f} mm hoch, seine Nägel sitzen {z_u:.0f} bis {z_o:.0f} mm über der "
        "Unterkante des Nebenträgers."):
        (
            "The hanger is {h_S:.0f} mm high, its nails sit {z_u:.0f} to {z_o:.0f} mm above the "
            "bottom of the secondary [Träger:sg]."),
    "Der oberste Nagel sitzt über dem Schuh: höchstens {bis:.0f} mm.":
        "The highest nail sits above the hanger: at most {bis:.0f} mm.",
    "Der unterste Nagel sitzt über dem obersten.": "The lowest nail sits above the highest.",
    "Die Querkraft hebt den Nebenträger an, und der Schuh hat keinen Widerstand dagegen.":
        (
            "The [Querkraft:sg] lifts the secondary [Träger:sg], and the hanger has no "
            "[Widerstand:sg] to that."),
    (
        "Ein Nebenträger liegt in einem genagelten Blechschuh am Hauptträger: für Querkraft, mit "
        "den Widerständen aus dem Datenblatt"):
        (
            "A secondary [Träger:sg] sits in a nailed metal hanger on the main [Träger:sg]: for "
            "[Querkraft:sg], with the [Widerstand:pl] from the data sheet"),
    "Eine Kraft quer zum Nebenträger.": "A force sideways on the secondary [Träger:sg].",
    (
        "Es gilt, was der Anbieter des Schuhs vorgibt ({stelle}): seine Widerstände schliessen "
        "Blech, Nägel und den Druck auf dem Boden des Schuhs ein."):
        (
            "What the supplier of the hanger specifies applies ({stelle}): its [Widerstand:pl] "
            "include the metal, the nails and the pressure on the seat of the hanger."),
    "Formteil nach Datenblatt": "Metal connector per data sheet",
    "Höhe des Balkenschuhs, vom Boden aus": "Height of the [Balkenschuh:sg], from its seat",
    "Höhe des Schuhs": "Height of hanger",
    "Kennzeichnend": "Characteristic",
    "Kraft gegen Widerstand": "Force against [Widerstand:sg]",
    "Nach oben": "Upwards",
    "Nach unten": "Downwards",
    "Nach oben und längs": "Upwards and lengthwise",
    (
        "Nebenträger {b:.0f} × {h:.0f} mm aus {holz}, stirnseitig in einem Balkenschuh an einem "
        "Hauptträger {b_2:.0f} × {h_2:.0f} mm aus {holz_2}. V und N wirken in der Fuge."):
        (
            "Secondary [Träger:sg] {b:.0f} × {h:.0f} mm of {holz}, with its end in [Balkenschuh:a]"
            " on a main [Träger:sg] {b_2:.0f} × {h_2:.0f} mm of {holz_2}. V and N act in the "
            "joint."),
    "Ob Nägel, Hölzer und Einbau so sind, wie es das Datenblatt des Schuhs verlangt.":
        "Whether nails, [Holz:pl] and installation are as the data sheet of the hanger requires.",
    "Oberster Nagel": "Highest nail",
    "Unterster Nagel": "Lowest nail",
    (
        "Produkt, Grösse und Nagelung gehören dazu: voll oder nur zum Teil genagelt macht einen "
        "grossen Unterschied"):
        (
            "product, size and nailing belong here: fully or only partly nailed makes a big "
            "difference"),
    "R_d, mit allen Beiwerten: die App ändert ihn nicht mehr":
        "R_d, with all coefficients: the app no longer changes it",
    (
        "R_k, wie in einer europäischen Bewertung: die App teilt durch 1.7 und rechnet Feuchte und"
        " Dauer ein"):
        (
            "R_k, as in a European assessment: the app divides by 1.7 and includes moisture and "
            "duration"),
    "Von der Unterkante des Nebenträgers zum obersten Nagel":
        "From the bottom of the secondary [Träger:sg] to the highest nail",
    "Von der Unterkante des Nebenträgers zum untersten Nagel":
        "From the bottom of the secondary [Träger:sg] to the lowest nail",
    "Was der Schuh längs des Nebenträgers hält":
        "What the hanger holds along the secondary [Träger:sg]",
    "Was der Schuh nach oben hält": "What the hanger holds against uplift",
    "Was der Schuh nach unten trägt": "What the hanger carries downwards",
    "Was die Hölzer aneinander drückt": "What presses the [Holz:pl] together",
    "Widerstand gegen Abheben": "[Widerstand:Sg] to uplift",
    "Widerstand gegen Zug längs des Nebenträgers":
        "[Widerstand:Sg] to tension along the secondary [Träger:sg]",
    "Widerstände nach: {quelle}.": "[Widerstand:Pl] according to: {quelle}.",
    "Wie viel vom Widerstand beide Richtungen zusammen brauchen":
        "How much of the [Widerstand:sg] both directions use together",
    "Zu den Widerständen fehlt noch, woher sie kommen: Produkt und Datenblatt.":
        "The source of the [Widerstand:pl] is still missing: product and data sheet.",
    "Zug am Schuh [kN]": "Tension on hanger [kN]",
    (
        "die Nägel ziehen den Hauptträger nach unten. Je höher der oberste sitzt, desto weniger "
        "reisst das Holz auf"):
        (
            "the nails pull the main [Träger:sg] down. The higher the highest one sits, the less "
            "the [Holz:sg] splits"),
    (
        "europäische Bewertungen (ETA) nennen R_k, Schweizer Tabellen oft schon R_d. Aus R_k macht"
        " die App den Bemessungswert"):
        (
            "European assessments (ETA) give R_k, Swiss tables often already R_d. From R_k the app"
            " derives the [Bemessungswert:sg]"),
    "mindestens zwei Drittel des Nebenträgers, sonst kann er sich im Schuh verdrehen":
        "at least two thirds of the secondary [Träger:sg], otherwise it can twist in the hanger",
    (
        "viele Schuhe tragen auch dort etwas. Ohne Angabe bleibt es null, und eine solche Kraft "
        "bleibt offen"):
        (
            "many hangers carry something there too. Without a value it stays zero, and such a "
            "force remains open"),
    (
        "Der Schuh reicht über {anteil:.0f} % der Höhe: unter zwei Dritteln hält er den "
        "Nebenträger nicht gegen Verdrehen, das braucht dann einen eigenen Halt."):
        (
            "The hanger covers {anteil:.0f} % of the height: below two thirds it does not hold the"
            " secondary [Träger:sg] against twisting, which must then be prevented separately."),
    "Widerstand gegen eine Last nach unten": "[Widerstand:Sg] to a downward [Last:sg]",
    (
        "eine Verstärkung gilt für beide Träger. Am Hauptträger braucht es sie, wo die Nägel über "
        "weniger als 70 % seiner Höhe reichen"):
        (
            "a strengthening applies to both [Träger:pl]. The main [Träger:sg] needs it where the "
            "nails reach over less than 70 % of its height"),
    (
        "er liegt auf dem Boden des Schuhs. Eine Last nach unten drückt ihn hinein, nur eine, die "
        "abhebt, zieht an den Nägeln"):
        (
            "it rests on the seat of the hanger. A downward [Last:sg] presses it in, only an "
            "uplifting one pulls on the nails"),
    "Alle Teile zusammen": "All parts together",
    "Auf beiden Seiten des oberen Holzes, einander gegenüber":
        "On both sides of the upper [Holz:sg], facing each other",
    "Breite des oberen Holzes": "Width of the upper [Holz:sg]",
    "Breite des unteren Holzes": "Width of the lower [Holz:sg]",
    "Höhe des oberen Holzes": "Height of the upper [Holz:sg]",
    "Höhe des unteren Holzes": "Height of the lower [Holz:sg]",
    "Das obere Holz hebt ab, und die Winkel haben keinen Widerstand dagegen.":
        (
            "The upper [Holz:sg] lifts off, and the [Winkelverbinder:pl] have no [Widerstand:sg] "
            "to that."),
    "Das obere Holz schiebt längs, und die Winkel haben keinen Widerstand dagegen.":
        (
            "The upper [Holz:sg] pushes lengthwise, and the [Winkelverbinder:pl] have no "
            "[Widerstand:sg] to that."),
    "Der Querzug im unteren Holz aus der Kraft längs des oberen.":
        "The [Querzug:sg] in the lower [Holz:sg] due to the force along the upper one.",
    "Der oberste Nagel sitzt über dem oberen Holz: höchstens {bis:.0f} mm.":
        "The highest nail sits above the upper [Holz:sg]: at most {bis:.0f} mm.",
    "Die Hölzer neben dem Anschluss.": "The [Holz:pl] beside the connection.",
    "Die Nägel schauen unten aus dem unteren Holz: höchstens {bis:.0f} mm.":
        "The nails stick out at the bottom of the lower [Holz:sg]: at most {bis:.0f} mm.",
    (
        "Ein Holz liegt quer auf einem anderen, mit einem oder zwei Winkeln gehalten: gegen "
        "Abheben und eine Kraft längs, mit den Widerständen aus dem Datenblatt"):
        (
            "One [Holz:sg] lies across another, held by one or two [Winkelverbinder:pl]: against "
            "uplift and a lengthwise force, with the [Widerstand:pl] from the data sheet"),
    (
        "Ein einzelner Winkel zieht neben der Mitte: das obere Holz darf sich dabei nicht drehen "
        "können."):
        (
            "A single [Winkelverbinder:sg] pulls off-centre: the upper [Holz:sg] must not be able "
            "to turn."),
    "Eine Kraft quer zum oberen Holz.": "A force sideways on the upper [Holz:sg].",
    (
        "Es gilt, was der Anbieter des Winkels vorgibt ({stelle}): seine Widerstände schliessen "
        "Blech und Nägel ein. Drückt das obere Holz nach unten, geht das von Holz zu Holz."):
        (
            "What the supplier of the [Winkelverbinder:sg] specifies applies ({stelle}): its "
            "[Widerstand:pl] include the metal and the nails. Where the upper [Holz:sg] presses "
            "down, this goes from [Holz:sg] to [Holz:sg]."),
    "Je Winkel": "Per [Winkelverbinder:sg]",
    "Längs an den Winkeln [kN]": "Lengthwise on [Winkelverbinder:pl] [kN]",
    "Nur auf einer Seite des oberen Holzes": "Only on one side of the upper [Holz:sg]",
    "Nägel nach unten": "Nails downwards",
    "Ob Nägel, Hölzer und Einbau so sind, wie es das Datenblatt des Winkels verlangt.":
        (
            "Whether nails, [Holz:pl] and installation are as the data sheet of the "
            "[Winkelverbinder:sg] requires."),
    (
        "Oben {b:.0f} × {h:.0f} mm aus {holz}, quer auf {b_2:.0f} × {h_2:.0f} mm aus {holz_2}, "
        "gehalten mit {n} {n:Winkel|Winkeln}. V und N wirken in der Fuge."):
        (
            "On top {b:.0f} × {h:.0f} mm of {holz}, across {b_2:.0f} × {h_2:.0f} mm of {holz_2}, "
            "held by {n} {n:[Winkelverbinder:sg]|[Winkelverbinder:pl]}. V and N act in the joint."),
    "Oberes Holz": "Upper [Holz:sg]",
    "Unteres Holz": "Lower [Holz:sg]",
    "das obere Holz": "the upper [Holz:sg]",
    "das untere Holz": "the lower [Holz:sg]",
    "Von der Fuge zwischen den Hölzern zum obersten Nagel":
        "From the joint between the [Holz:pl] to the highest nail",
    "Was ein Winkel gegen Abheben hält": "What one [Winkelverbinder:sg] holds against uplift",
    "Was ein Winkel längs des oberen Holzes hält":
        "What one [Winkelverbinder:sg] holds along the upper [Holz:sg]",
    "Widerstand eines Winkels gegen Abheben":
        "[Widerstand:Sg] of one [Winkelverbinder:sg] to uplift",
    "Widerstand eines Winkels längs des oberen Holzes":
        "[Widerstand:Sg] of one [Winkelverbinder:sg] along the upper [Holz:sg]",
    "Wie tief die Nägel von oben ins untere Holz reichen":
        "How deep the nails reach into the lower [Holz:sg] from above",
    "Winkel­verbinder": "[Winkelverbinder:Pl]",
    "Einer|winkel": "One",
    "Zwei|winkel": "Two",
    (
        "einander gegenüber halten sie das Holz in der Mitte. Ein einzelner zieht daneben: dann "
        "muss etwas anderes das Verdrehen halten"):
        (
            "facing each other they hold the [Holz:sg] in the middle. A single one pulls beside "
            "it: something else must then prevent turning"),
    (
        "es liegt quer auf dem unteren. Eine Last nach unten geht direkt ins untere Holz, die "
        "Winkel halten nur, was abhebt oder schiebt"):
        (
            "it lies across the lower one. A downward [Last:sg] goes straight into the lower "
            "[Holz:sg], the [Winkelverbinder:pl] only hold what lifts or pushes"),
    (
        "hebt das Holz ab, ziehen die Nägel beide Hölzer quer zur Faser auseinander. Die "
        "Verstärkung gilt für beide"):
        (
            "where the [Holz:sg] lifts off, the nails pull both [Holz:pl] apart across the grain. "
            "The strengthening applies to both"),
    "nennt das Datenblatt den Wert für ein Paar, gibt man die Hälfte ein":
        "if the data sheet gives the value for a pair, enter half of it",
    (
        "sie stecken von oben im unteren Holz. Reichen sie über weniger als 70 % seiner Höhe, "
        "braucht es beim Abheben eine Verstärkung"):
        (
            "they sit in the lower [Holz:sg] from above. Where they reach over less than 70 % of "
            "its height, uplift requires a strengthening"),
    "was das obere Holz nach unten drückt; negativ, wo es abhebt":
        "what presses the upper [Holz:sg] down; negative where it lifts off",
    "was es längs seiner Achse schiebt, in beiden Richtungen gleich":
        "what pushes it along its [Achse:sg], the same both ways",
    "Schnitt durch das obere Holz": "[Schnitt:Sg] through the upper [Holz:sg]",
    (
        "die Fläche ist b mal b_2, ohne Zuschlag für das Holz daneben. Genauer rechnet es das "
        "Trägerauflager"):
        (
            "the area is b times b_2, without an allowance for the [Holz:sg] beside it. The type "
            "for the [Auflager:sg] of [Träger:a] is more precise"),
    "Auflagerkraft gegen Widerstand": "[Auflagerkraft:Sg] against [Widerstand:sg]",
    "Bis der Steg ausweicht": "Until the [Steg:sg] buckles",
    "Bis der Steg fliesst": "Until the [Steg:sg] yields",
    "Breite der Lagerplatte, quer zum Träger":
        "Width of the [Lagerplatte:sg], across the [Träger:sg]",
    "Breite des Betons, quer zum Träger": "Width of the [Beton:sg], across the [Träger:sg]",
    "Breite, auf der der Steg mitträgt, bis zum Ende des Trägers":
        "Width over which the [Steg:sg] helps carry, up to the end of the [Träger:sg]",
    "Der Beton ist schmaler als die Lagerplatte: B muss mindestens {ab:.0f} mm sein.":
        "The [Beton:sg] is narrower than the [Lagerplatte:sg]: B must be at least {ab:.0f} mm.",
    "Der Steg, bis er ausweicht": "The [Steg:sg], until it buckles",
    "Der Steg, bis er fliesst": "The [Steg:sg], until it yields",
    (
        "Der Träger endet hier: sein Flansch hat über dem Auflager keine Längsspannung. Rippen hat"
        " er keine."):
        (
            "The [Träger:sg] ends here: its [Flansch:sg] has no longitudinal [Spannung:sg] above "
            "the [Auflager:sg]. It has no [Steife:pl]."),
    (
        "Der Träger selbst: Biegung, Querkraft und Kippen. Am Auflager muss ihn etwas gegen "
        "Verdrehen halten."):
        (
            "The [Träger:sg] itself: [Biegung:sg], [Querkraft:sg] and [Kippen:sg]. At the "
            "[Auflager:sg], something must keep it from twisting."),
    "Dicke der Lagerplatte|stahl": "Thickness of the [Lagerplatte:sg]",
    "Die Lagerplatte steht hinten über den Beton vor: d muss mindestens {ab:.0f} mm sein.":
        (
            "The [Lagerplatte:sg] sticks out beyond the [Beton:sg] at the back: d must be at least"
            " {ab:.0f} mm."),
    (
        "Die Querzugkräfte unter der Lagerplatte nehmen Querdruck oder Bewehrung auf, wie 4.2.1.11"
        " es verlangt."):
        (
            "The splitting forces below the [Lagerplatte:sg] are taken by transverse compression "
            "or [Bewehrung:sg], as 4.2.1.11 requires."),
    "Druck unter der Lagerplatte": "Pressure under the [Lagerplatte:sg]",
    (
        "Ein Träger liegt mit seinem Ende auf einer Lagerplatte und Mörtel, etwa auf einer Wand: "
        "für die Auflagerkraft"):
        (
            "[Träger:A] rests with its end on [Lagerplatte:a] and [Mörtel:sg], for example on "
            "[Wand:a]: for the [Auflagerkraft:sg]"),
    "Eine Kraft quer zum Träger.": "A force across the [Träger:sg].",
    "Fläche der Lagerplatte": "Area of the [Lagerplatte:sg]",
    "Höhe des Betons unter der Lagerplatte": "Height of the [Beton:sg] below the [Lagerplatte:sg]",
    "Je dicker, desto breiter drückt sie neben dem Steg":
        "The thicker it is, the wider it presses beside the [Steg:sg]",
    "Kraft längs des Trägers": "Force along the [Träger:sg]",
    "Kraft längs gegen Reibung": "Force along against friction",
    "Lagerplatte|stahl": "[Lagerplatte:Sg]",
    "Länge der Lagerplatte, längs des Trägers":
        "Length of the [Lagerplatte:sg], along the [Träger:sg]",
    "Länge, auf der sie drückt: der Träger verdreht sich und drückt vorn mehr":
        "Length over which it presses: the [Träger:sg] rotates and presses more at the front",
    "Längs des Trägers": "Along the [Träger:sg]",
    "Längs des Trägers, etwa die Dicke der Wand":
        "Along the [Träger:sg], for example the thickness of the [Wand:sg]",
    "Ohne Druck gibt es keine Reibung.": "Without pressure there is no friction.",
    "Quer zum Träger": "Across the [Träger:sg]",
    "Reibbeiwert zwischen Lagerplatte und Mörtel":
        "Friction coefficient between [Lagerplatte:sg] and [Mörtel:sg]",
    "Reibung unter der Lagerplatte, mit der Auflagerkraft dieser Kombination":
        "Friction under the [Lagerplatte:sg], with the [Auflagerkraft:sg] of this combination",
    "Steg über dem Auflager": "[Steg:Sg] above the [Auflager:sg]",
    "Tiefe des Betons": "Depth of the [Beton:sg]",
    "Tiefe des Betons, längs des Trägers": "Depth of the [Beton:sg], along the [Träger:sg]",
    (
        "Wie der Träger an der Lagerplatte hält, etwa mit zwei Nähten. Auch eine Kraft längs muss "
        "dort durch."):
        (
            "How the [Träger:sg] is fixed to the [Lagerplatte:sg], for example with two [Naht:pl]."
            " A force along it must pass there too."),
    "Wie weit der Träger hinter der Lagerplatte weitergeht":
        "How far the [Träger:sg] continues behind the [Lagerplatte:sg]",
    "der Steg fliesst": "the [Steg:sg] yields",
    "der Steg weicht aus": "the [Steg:sg] buckles",
    (
        "die Kraft längs des Trägers. Sie hält nur die Reibung, mit der Auflagerkraft derselben "
        "Kombination"):
        (
            "the force along the [Träger:sg]. Only friction resists it, with the "
            "[Auflagerkraft:sg] of the same combination"),
    "je Kombination die Bemessungswerte am Auflager":
        "for each combination, the [Bemessungswert:pl] at the [Auflager:sg]",
    (
        "{traeger} auf einer Lagerplatte {l_p:.0f} × {b_p:.0f} × {t:.0f} mm, auf {t_m:.0f} mm "
        "Mörtel. V ist die Auflagerkraft, nach unten positiv; N wirkt längs des Trägers."):
        (
            "{traeger} on [Lagerplatte:a] {l_p:.0f} × {b_p:.0f} × {t:.0f} mm, on {t_m:.0f} mm of "
            "[Mörtel:sg]. V is the [Auflagerkraft:sg], positive downwards; N acts along the "
            "[Träger:sg]."),
    "Abstand der Lagerplatte vom vorderen Rand des Betons":
        "Distance of the [Lagerplatte:sg] from the front [Rand:sg] of the [Beton:sg]",
    "Am Ende des Trägers gilt ein Teil: halb am Rand, ganz ab seiner halben Höhe":
        (
            "At the end of the [Träger:sg] a part applies: half at the [Rand:sg], all of it from "
            "half its height on"),
    "Bis zum Ende des Trägers; 0, wo er mit der Platte aufhört":
        "Up to the end of the [Träger:sg]; 0 where it stops with the [Lagerplatte:sg]",
    "Breite, auf der die Platte drückt": "Width over which the [Lagerplatte:sg] presses",
    (
        "Der Beton selbst: die Last neben der Mitte der Wand, die Bewehrung gegen den Querzug und "
        "das Abplatzen der Kante vor der Platte."):
        (
            "The [Beton:sg] itself: the [Last:sg] beside the middle of the [Wand:sg], the "
            "[Bewehrung:sg] against splitting, and the spalling of the [Rand:sg] in front of the "
            "[Lagerplatte:sg]."),
    "Der Träger hebt ab: das braucht Anker im Beton, und die sind hier nicht geprüft.":
        (
            "The [Träger:sg] lifts off: this needs [Ankerschraube:pl] in the [Beton:sg], and these"
            " are not checked here."),
    "Quer zum Träger, die Platte in der Mitte":
        "Across the [Träger:sg], the [Lagerplatte:sg] in the middle",
    "Randabstand": "Distance from the [Rand:sg]",
    "So weit neben dem Flansch drückt die Platte allein, elastisch":
        "This far beside the [Flansch:sg] the [Lagerplatte:sg] presses alone, elastic",
    "So weit neben dem Steg drücken Flansch und Platte zusammen, elastisch":
        (
            "This far beside the [Steg:sg] the [Flansch:sg] and the [Lagerplatte:sg] press "
            "together, elastic"),
    "Tiefe des Betons, in dessen Mitte die Platte liegt":
        "Depth of the [Beton:sg] with the [Lagerplatte:sg] in its middle",
    "Vom vorderen Rand des Betons bis zur Platte":
        "From the front [Rand:sg] of the [Beton:sg] to the [Lagerplatte:sg]",
    "Was die Fläche trägt, die unter der Platte drückt":
        "What the area pressing under the [Lagerplatte:sg] carries",
    "die Auflagerkraft, nach unten positiv. Hebt der Träger ab, braucht es Anker im Beton":
        (
            "the [Auflagerkraft:sg], positive downwards. If the [Träger:sg] lifts off, "
            "[Ankerschraube:pl] in the [Beton:sg] are needed"),
    (
        "er leitet die Auflagerkraft ein. Reicht er nicht, hilft eine längere Platte oder ein "
        "Träger mit dickerem Steg"):
        (
            "it introduces the [Auflagerkraft:sg]. If it is not enough, a longer [Lagerplatte:sg] "
            "or [Träger:a] with a thicker [Steg:sg] helps"),
    (
        "geht der Träger hinter der Platte weiter, trägt sein Steg mehr: am Ende weicht er früher "
        "aus"):
        (
            "if the [Träger:sg] continues behind the [Lagerplatte:sg], its [Steg:sg] carries more:"
            " at the end it buckles earlier"),
    (
        "liegt die Platte nahe an der Kante, trägt der Beton unter ihr kaum mehr als f_cd, und die"
        " Kante kann abplatzen"):
        (
            "if the [Lagerplatte:sg] lies close to the [Rand:sg], the [Beton:sg] below it carries "
            "hardly more than f_cd, and the [Rand:sg] can spall"),
    (
        "liegt die Platte quer zum Träger nicht in der Mitte, zählt für B der doppelte Abstand von"
        " ihrer Achse zum näheren Rand"):
        (
            "if the [Lagerplatte:sg] is not in the middle across the [Träger:sg], B counts as "
            "twice the distance from its [Achse:sg] to the nearer [Rand:sg]"),
    (
        "neben dem Steg biegen sich Flansch und Platte weg: je dicker die Platte, desto breiter "
        "drückt sie"):
        (
            "beside the [Steg:sg], [Flansch:sg] and [Lagerplatte:sg] bend away: the thicker the "
            "[Lagerplatte:sg], the wider it presses"),
    (
        "der Träger verdreht sich und drückt vorn mehr als hinten. Gerechnet ist mit den vorderen "
        "zwei Dritteln"):
        (
            "the [Träger:sg] rotates and presses more at the front than at the back. Only the "
            "front two thirds count"),
    "ein I-Profil, ohne Rippen über dem Auflager":
        "an I-[Profil:sg], without [Steife:pl] above the [Auflager:sg]",
    "Abstand der Last": "Distance of the [Last:sg]",
    "Abstand der Last von der Stütze": "Distance of the [Last:sg] from the [Stütze:sg]",
    "Auskragung": "Projection",
    "Bis zu diesen Stäben, nicht bis zu den Bügeln": "Up to these bars, not to the [Bügel:pl]",
    "Breite der Konsole": "Width of the [Konsole:sg]",
    "Breite der Lagerplatte, quer zur Konsole":
        "Width of the [Lagerplatte:sg], across the [Konsole:sg]",
    "Das Zugband liegt oben und hat mässigen Verbund.":
        "The [Zugband:sg] lies at the top and has moderate [Verbund:sg].",
    "Das Zugband liegt zu tief: die Konsole muss höher sein, oder die Überdeckung kleiner.":
        "The [Zugband:sg] is too low: the [Konsole:sg] must be deeper, or the cover smaller.",
    "Dicke der Stütze": "Thickness of the [Stütze:sg]",
    "Dicke der Stütze, in der Richtung der Konsole":
        "Thickness of the [Stütze:sg], in the direction of the [Konsole:sg]",
    "Die Konsole ist schmaler als die Lagerplatte: b muss mindestens {ab:.0f} mm sein.":
        "The [Konsole:sg] is narrower than the [Lagerplatte:sg]: b must be at least {ab:.0f} mm.",
    "Die Lagerplatte reicht in die Stütze: a_c muss mindestens {ab:.0f} mm sein.":
        "The [Lagerplatte:sg] reaches into the [Stütze:sg]: a_c must be at least {ab:.0f} mm.",
    "Die Lagerplatte steht vorn über die Konsole vor: l_K muss mindestens {ab:.0f} mm sein.":
        (
            "The [Lagerplatte:sg] sticks out beyond the front of the [Konsole:sg]: l_K must be at "
            "least {ab:.0f} mm."),
    "Die Last geht in einer schrägen Strebe nach unten in die Stütze, oben hält sie das Zugband.":
        (
            "The [Last:sg] goes down into the [Stütze:sg] through an inclined [Druckstrebe:sg]; at"
            " the top the [Zugband:sg] holds it."),
    "Die Rissbreite. Wie die Last auf die Lagerplatte kommt, und eine Kraft quer zur Konsole.":
        (
            "The [Rissbreite:sg]. How the [Last:sg] gets onto the [Lagerplatte:sg], and a force "
            "across the [Konsole:sg]."),
    (
        "Die Strebe liegt flacher als 45°: das ist ein Kragarm, mit Biegung und Querkraft zu "
        "rechnen."):
        (
            "The [Druckstrebe:sg] is flatter than 45°: this is [Kragarm:a], to be designed for "
            "[Biegung:sg] and [Querkraft:sg]."),
    "Die Stäbe des Zugbands haben nebeneinander keinen Platz: b muss mehr als {ab:.0f} mm sein.":
        "The bars of the [Zugband:sg] do not fit side by side: b must be more than {ab:.0f} mm.",
    (
        "Die Stäbe des Zugbands liegen dicht: zwischen ihnen sind {ist:.0f} mm frei, es sollen "
        "mindestens {ab:.0f} mm sein ({stelle})."):
        (
            "The bars of the [Zugband:sg] are close together: {ist:.0f} mm are free between them, "
            "it should be at least {ab:.0f} mm ({stelle})."),
    "Die Stäbe stehen hinten aus der Stütze: l_S darf höchstens {bis:.0f} mm sein.":
        "The bars stick out of the back of the [Stütze:sg]: l_S may be at most {bis:.0f} mm.",
    "Die Stütze ist mindestens so breit": "The [Stütze:sg] is at least this wide",
    (
        "Die Stütze: ihr Moment aus der Last neben ihrer Achse, die Umlenkung des Zugbands in ihr "
        "und ihre Bügel."):
        (
            "The [Stütze:sg]: its [Moment:sg] from the [Last:sg] beside its [Achse:sg], how the "
            "[Zugband:sg] is turned inside it, and its [Bügel:pl]."),
    (
        "Die liegenden Bügel, welche die Strebe zusammenhalten: üblich ist zusammen mindestens ein"
        " Viertel des Zugbands, über die Höhe unter ihm verteilt."):
        (
            "The horizontal [Bügel:pl] that hold the [Druckstrebe:sg] together: usual is a total "
            "of at least a quarter of the [Zugband:sg], spread over the depth below it."),
    "Druck gegen Widerstand der Strebe":
        "Compression against [Widerstand:sg] of the [Druckstrebe:sg]",
    "Druck in der Strebe": "Compression in the [Druckstrebe:sg]",
    "Durchmesser der Stäbe des Zugbands": "Diameter of the bars of the [Zugband:sg]",
    (
        "Eine Konsole {l_K:.0f} mm vor der Stütze, {h:.0f} mm hoch und {b:.0f} mm breit. V ist die"
        " Last auf der Lagerplatte, nach unten positiv; N wirkt waagrecht an der Oberfläche der "
        "Konsole."):
        (
            "[Konsole:A] projecting {l_K:.0f} mm from the [Stütze:sg], {h:.0f} mm deep and {b:.0f}"
            " mm wide. V is the [Last:sg] on the [Lagerplatte:sg], positive downwards; N acts "
            "horizontally at the surface of the [Konsole:sg]."),
    "Eine Kraft längs ohne Last ist hier nicht geprüft.":
        "A force along without [Last:sg] is not checked here.",
    "Festigkeit der Strebe: Bewehrung quert sie schief":
        "Strength of the [Druckstrebe:sg]: [Bewehrung:sg] crosses it obliquely",
    "Gleich hoch wie an der Stütze, wo sie unten nicht abgeschrägt ist":
        "As deep as at the [Stütze:sg] where it is not sloped at the bottom",
    "Hebelarm der Last bis zur Mitte dieses Drucks":
        "[Hebelarm:Sg] of the [Last:sg] to the middle of this pressure",
    "Höhe an der Stütze": "Depth at the [Stütze:sg]",
    "Höhe der Konsole an der Stütze": "Depth of the [Konsole:sg] at the [Stütze:sg]",
    "Höhe der Konsole vorn": "Depth of the [Konsole:sg] at the front",
    "Höhe vom Zugband bis unten": "Depth from the [Zugband:sg] to the bottom",
    "Höhe vorn": "Depth at the front",
    "Ihre Breite: im Knoten breitet sie sich 1 : 2 aus":
        "Its width: in the [Knoten:sg] it spreads 1 : 2",
    "In der Richtung der Konsole": "In the direction of the [Konsole:sg]",
    "In einer Lage; eine liegende Schlaufe zählt als zwei":
        "In one layer; a horizontal loop counts as two",
    "Lagerplatte": "[Lagerplatte:Sg]",
    "Last gegen Widerstand": "[Last:Sg] against [Widerstand:sg]",
    "Last und Lagerplatte": "[Last:Sg] and [Lagerplatte:sg]",
    "Länge der Lagerplatte, in der Richtung der Konsole":
        "Length of the [Lagerplatte:sg], in the direction of the [Konsole:sg]",
    "Länge der Stäbe in der Stütze": "Length of the bars in the [Stütze:sg]",
    "Länge in der Stütze": "Length in the [Stütze:sg]",
    "N zählt in beiden Richtungen als Zug von der Stütze weg.":
        "N counts in both directions as a pull away from the [Stütze:sg].",
    "Quer zur Konsole": "Across the [Konsole:sg]",
    "Querschnitt des Zugbands": "Area of the [Zugband:sg]",
    "Schräge Strebe": "Inclined [Druckstrebe:sg]",
    "So breit drückt die Strebe unten in die Stütze":
        "This wide the [Druckstrebe:sg] presses into the [Stütze:sg] at the bottom",
    "Stahlspannung im Zugband": "Steel [Spannung:sg] in the [Zugband:sg]",
    "Stäbe des Zugbands": "Bars of the [Zugband:sg]",
    "Verankerung des Zugbands": "[Verankerung:Sg] of the [Zugband:sg]",
    "Vom inneren Rand der Lagerplatte bis zum Ende der Stäbe":
        "From the inner [Rand:sg] of the [Lagerplatte:sg] to the end of the bars",
    "Von der Stütze bis zur Mitte der Lagerplatte":
        "From the [Stütze:sg] to the middle of the [Lagerplatte:sg]",
    "Vorn": "Front",
    "Vorn ist die Konsole höher als an der Stütze: h_v darf höchstens {bis:.0f} mm sein.":
        (
            "The [Konsole:sg] is deeper at the front than at the [Stütze:sg]: h_v may be at most "
            "{bis:.0f} mm."),
    (
        "Vorn ist die Konsole weniger als halb so hoch wie an der Stütze: die Strebe könnte unter "
        "der Lagerplatte unten austreten."):
        (
            "At the front the [Konsole:sg] is less than half as deep as at the [Stütze:sg]: the "
            "[Druckstrebe:sg] could come out at the bottom below the [Lagerplatte:sg]."),
    "Waagrecht ab der Konsole, ohne das abgebogene Stück":
        "Horizontally from the [Konsole:sg], without the bent part",
    "Was die Strebe trägt": "What the [Druckstrebe:sg] carries",
    "Was die Stäbe halten": "What the bars hold",
    "Winkel der Strebe gegen die Waagrechte":
        "Inclination of the [Druckstrebe:sg] to the horizontal",
    "Zug im Zugband, dazu die Kraft längs": "Tension in the [Zugband:sg], plus the force along",
    "Zug im Zugband, wie dort hergeleitet": "Tension in the [Zugband:sg], as derived there",
    "Zugband": "[Zugband:Sg]",
    (
        "bis zur Mitte der Lagerplatte. Verdreht sich der Träger darauf, steht die Last weiter "
        "vorn: dann den grösseren Abstand eingeben"):
        (
            "to the middle of the [Lagerplatte:sg]. If the [Träger:sg] rotates on it, the "
            "[Last:sg] sits further out: then enter the larger distance"),
    "darunter braucht es liegende Bügel, zusammen etwa ein Viertel des Zugbands":
        (
            "below it, horizontal [Bügel:pl] are needed, in total about a quarter of the "
            "[Zugband:sg]"),
    (
        "die Kraft waagrecht, aus Reibung am Lager, Temperatur und Schwinden. Wo man sie nicht "
        "kennt, rechnet man oft mit einem Fünftel der Last"):
        (
            "the horizontal force, from friction at the [Lager:sg], temperature and "
            "[Schwinden:sg]. Where it is not known, a fifth of the [Last:sg] is often used"),
    "die Last, nach unten positiv": "the [Last:sg], positive downwards",
    (
        "die Länge zählt ab der Konsole. Geht das Zugband auf der anderen Seite weiter, die ganze "
        "Dicke der Stütze eingeben"):
        (
            "the length counts from the [Konsole:sg]. If the [Zugband:sg] continues on the other "
            "side, enter the whole thickness of the [Stütze:sg]"),
    "in der Konsole": "in the [Konsole:sg]",
    "in der Stütze": "in the [Stütze:sg]",
    "je Kombination die Bemessungswerte auf der Lagerplatte":
        "for each combination the [Bemessungswert:pl] on the [Lagerplatte:sg]",
    "je höher, desto steiler die Strebe und desto kleiner der Zug oben":
        "the deeper, the steeper the [Druckstrebe:sg] and the smaller the tension at the top",
    (
        "mit Haken sind sie auf beiden Seiten abgebogen. Eine liegende Schlaufe biegt auch ab und "
        "zählt wie ein Haken"):
        "with hooks they are bent at both ends. A horizontal loop bends too and counts as a hook",
    "oben in einer Lage. Eine liegende Schlaufe zählt als zwei Stäbe":
        "at the top in one layer. A horizontal loop counts as two bars",
    "unten darf sie abgeschrägt sein; vorn bleibt sie mindestens halb so hoch":
        "at the bottom it may be sloped; at the front it stays at least half as deep",
    "wie lang und breit das Lager drückt, etwa ein Elastomer":
        "how long and wide the [Lager:sg] presses, for example an elastomer",
    "Überdeckung des Zugbands, oben, zur Seite und vorn":
        "Cover of the [Zugband:sg], at the top, side and front",
    (
        "Das Abplatzen der Ecke vor der Lagerplatte, und wo die Stäbe abgebogen sind, der Beton in"
        " der Biegung."):
        (
            "The spalling of the [Ecke:sg] in front of the [Lagerplatte:sg] and, where the bars "
            "are bent, the [Beton:sg] inside the bend."),
    "Wie weit die Konsole vor die Stütze steht":
        "How far the [Konsole:sg] sticks out from the [Stütze:sg]",
    (
        "Eine kurze Konsole an einer Stütze, mit einer Last auf einer Lagerplatte: eine schräge "
        "Strebe und oben ein Zugband"):
        (
            "A short [Konsole:sg] on [Stütze:a], with [Last:a] on [Lagerplatte:a]: an inclined "
            "[Druckstrebe:sg] and [Zugband:a] at the top"),
    (
        "eine Konsole ist kurz, wo die Last näher an der Stütze steht, als die Konsole hoch ist. "
        "Sonst ist sie ein Kragarm"):
        (
            "[Konsole:a] is short where the [Last:sg] is closer to the [Stütze:sg] than the "
            "[Konsole:sg] is deep. Otherwise it is [Kragarm:a]"),
    "Kurz": "Short",
    "Druck an der Lagerplatte": "Pressure at the [Lagerplatte:sg]",
    "Festigkeit an der Lagerplatte: das Zugband quert den Druck rechtwinklig":
        (
            "Strength at the [Lagerplatte:sg]: the [Zugband:sg] crosses the compression at a right"
            " angle"),
    "Was der Beton an der Lagerplatte trägt": "What the [Beton:sg] at the [Lagerplatte:sg] carries",
    "Die Last hebt ab: das ist hier nicht geprüft.":
        "The [Last:sg] lifts off: this is not checked here.",
    "So hoch drückt sie am anderen Ende waagrecht":
        "This deep it presses horizontally at the other end",
    "Dicke der Strebe an der Lagerplatte, das Zugband in der Mitte des Knotens":
        (
            "Thickness of the [Druckstrebe:sg] at the [Lagerplatte:sg], with the [Zugband:sg] in "
            "the middle of the [Knoten:sg]"),
    "Zu niedrig oder zu schmal: die Strebe findet kein Gleichgewicht.":
        "Too shallow or too narrow: the [Druckstrebe:sg] finds no [Gleichgewicht:sg].",
    "Abstand des Lagers": "Distance of the [Lager:sg]",
    "Achse zu Achse": "[Achse:Sg] to [Achse:sg]",
    "Aufhängebewehrung": "Hanger [Bewehrung:sg]",
    "Aufhängung": "Hangers",
    "Auflagerkraft gegen Widerstand der Bügel":
        "[Auflagerkraft:Sg] against [Widerstand:sg] of the [Bügel:pl]",
    "Beton an Beton: Fugen, Anschlüsse, Konsolen und Auflager":
        "[Beton:Sg] on [Beton:sg]: joints, connections, [Konsole:pl] and [Auflager:pl]",
    "Bis zu seiner Achse; so nahe wie möglich": "To its [Achse:sg]; as close as possible",
    "Breite des Trägers und der Nase": "Width of the [Träger:sg] and the nib",
    "Bügel der Aufhängung": "[Bügel:Pl] of the hangers",
    "Das Zugband endet in der Aufhängung: l_S muss mehr als {ab:.0f} mm sein.":
        "The [Zugband:sg] ends within the hangers: l_S must be more than {ab:.0f} mm.",
    "Das Zugband hat mässigen Verbund, die Stäbe unten im Träger guten.":
        (
            "The [Zugband:sg] has moderate [Verbund:sg], the bars at the bottom of the [Träger:sg]"
            " good [Verbund:sg]."),
    "Das Zugband liegt zu hoch: die Nase muss höher sein, oder die Überdeckung kleiner.":
        "The [Zugband:sg] is too high: the nib must be deeper, or the cover smaller.",
    "Dazu": "In addition",
    (
        "Der Träger hinter der Aufhängung: Biegung und Querkraft, und ob seine Bügel eine Strebe "
        "unter 45° erlauben."):
        (
            "The [Träger:sg] behind the hangers: [Biegung:sg] and [Querkraft:sg], and whether its "
            "[Bügel:pl] allow [Druckstrebe:a] at 45°."),
    "Der Träger ist schmaler als die Lagerplatte: b muss mindestens {ab:.0f} mm sein.":
        "The [Träger:sg] is narrower than the [Lagerplatte:sg]: b must be at least {ab:.0f} mm.",
    "Der erste Bügel hat zu wenig Überdeckung: e_1 muss mindestens {ab:.0f} mm sein.":
        "The first [Bügel:sg] has too little cover: e_1 must be at least {ab:.0f} mm.",
    (
        "Die Auflagerkraft geht in einer schrägen Strebe nach oben zur Aufhängung, unten in der "
        "Nase hält sie das Zugband."):
        (
            "The [Auflagerkraft:sg] goes up to the hangers through an inclined [Druckstrebe:sg]; "
            "at the bottom of the nib the [Zugband:sg] holds it."),
    (
        "Die Bügel der Aufhängung tragen die ganze Auflagerkraft; hinter ihnen steht die Strebe im"
        " Träger unter 45°."):
        (
            "The [Bügel:pl] of the hangers carry the whole [Auflagerkraft:sg]; behind them the "
            "[Druckstrebe:sg] in the [Träger:sg] stands at 45°."),
    "Die Bügel haben hintereinander keinen Platz: s_h muss mehr als {ab:.0f} mm sein.":
        "The [Bügel:pl] do not fit one behind the other: s_h must be more than {ab:.0f} mm.",
    "Die Lagerplatte steht über das Ende der Nase vor: l_N muss mindestens {ab:.0f} mm sein.":
        (
            "The [Lagerplatte:sg] sticks out beyond the end of the nib: l_N must be at least "
            "{ab:.0f} mm."),
    "Die Nase ist so hoch wie der Träger: h muss unter {bis:.0f} mm sein.":
        "The nib is as deep as the [Träger:sg]: h must be below {bis:.0f} mm.",
    (
        "Die liegenden Bügel in der Nase, welche die Strebe zusammenhalten: üblich ist zusammen "
        "mindestens ein Viertel des Zugbands."):
        (
            "The horizontal [Bügel:pl] in the nib that hold the [Druckstrebe:sg] together: usual "
            "is a total of at least a quarter of the [Zugband:sg]."),
    "Durchmesser der Bügel": "Diameter of the [Bügel:pl]",
    "Durchmesser der Stäbe unten im Träger":
        "Diameter of the bars at the bottom of the [Träger:sg]",
    (
        "Ein Träger liegt mit einer Nase auf, mit weniger Höhe als er selbst hat: Bügel hängen die"
        " Auflagerkraft dahinter auf"):
        (
            "[Träger:A] rests on a nib that is shallower than the [Träger:sg] itself: behind it, "
            "[Bügel:pl] hang up the [Auflagerkraft:sg]"),
    (
        "Ein Träger von {h_T:.0f} mm Höhe liegt mit einer Nase auf, {h:.0f} mm hoch und {l:.0f} mm"
        " lang. V ist die Auflagerkraft, positiv, wenn er aufliegt; N wirkt waagrecht am Lager."):
        (
            "[Träger:A] {h_T:.0f} mm deep rests on a nib, {h:.0f} mm deep and {l:.0f} mm long. V "
            "is the [Auflagerkraft:sg], positive when it bears; N acts horizontally at the "
            "[Lager:sg]."),
    "Erster Bügel": "First [Bügel:sg]",
    "Hebelarm der Auflagerkraft bis zur Mitte der Aufhängung":
        "[Hebelarm:Sg] of the [Auflagerkraft:sg] to the middle of the hangers",
    "Höhe der Nase": "Depth of the nib",
    "Höhe vom Zugband bis zur Oberfläche": "Depth from the [Zugband:sg] to the surface",
    "Im Träger": "In the [Träger:sg]",
    "Jeder mit zwei Schenkeln, um die Stäbe oben und unten":
        "Each with two legs, around the bars at the top and bottom",
    "Lager und Lagerplatte": "[Lager:Sg] and [Lagerplatte:sg]",
    "Länge der Nase": "Length of the nib",
    "Länge im Träger": "Length in the [Träger:sg]",
    "N zählt in beiden Richtungen als Zug an der Nase.":
        "N counts in both directions as a pull on the nib.",
    "Nase": "Nib",
    "Querschnitt der Bügel, je zwei Schenkel": "Area of the [Bügel:pl], two legs each",
    "Querschnitt der Stäbe unten": "Area of the bars at the bottom",
    "Schnitt durch die Aufhängung": "[Schnitt:Sg] through the hangers",
    "Stahlspannung in den Stäben unten": "Steel [Spannung:sg] in the bars at the bottom",
    "Stäbe unten": "Bars at the bottom",
    "Stäbe unten im Träger": "Bars at the bottom of the [Träger:sg]",
    "Stäbe unten im Träger, bis zur Stirne":
        "Bars at the bottom of the [Träger:sg], up to its end face",
    "Träger und Nase": "[Träger:Sg] and nib",
    "Unten, zur Seite und an den Enden, auch bei den Stäben unten im Träger":
        "At the bottom, side and ends, also for the bars at the bottom of the [Träger:sg]",
    "Verankerung der Stäbe unten": "[Verankerung:Sg] of the bars at the bottom",
    "Von der Stirne bis hinter die Aufhängung": "From the end face to behind the hangers",
    "Was die Bügel aufhängen": "What the [Bügel:pl] hang up",
    "Was hinter der Aufhängung bleibt": "What remains behind the hangers",
    "Welche": "Which ones",
    "Wie die Bügel oben und unten verankert sind: sie umfassen dort Stäbe.":
        "How the [Bügel:pl] are anchored at the top and bottom: they enclose bars there.",
    "Zug in den Stäben unten, die Strebe im Träger unter 45°":
        "Tension in the bars at the bottom, with the [Druckstrebe:sg] in the [Träger:sg] at 45°",
    "Zugband der Nase": "[Zugband:Sg] of the nib",
    "bis zur Stirne ist wenig Platz: meist brauchen sie Haken oder liegende Schlaufen":
        "there is little room up to the end face: they usually need hooks or horizontal loops",
    "die Auflagerkraft, positiv, wenn der Träger aufliegt":
        "the [Auflagerkraft:sg], positive when the [Träger:sg] bears",
    "die Bügel für die Querkraft des Trägers sind andere; sie beginnen dahinter":
        (
            "the [Bügel:pl] for the [Querkraft:sg] of the [Träger:sg] are different ones; they "
            "start behind"),
    "hinter dem Lager müssen die Stäbe noch Platz haben, um ihre Kraft abzugeben":
        "beyond the [Lager:sg] the bars still need room to hand over their force",
    "im Träger": "in the [Träger:sg]",
    "in der Nase": "in the nib",
    "in der Nase braucht es dazu liegende Bügel, zusammen etwa ein Viertel des Zugbands":
        (
            "in the nib, horizontal [Bügel:pl] are needed as well, in total about a quarter of the"
            " [Zugband:sg]"),
    "je Kombination die Bemessungswerte am Lager":
        "for each combination the [Bemessungswert:pl] at the [Lager:sg]",
    "sie gehen gerade weiter und müssen hinter den Bügeln noch lang genug sein":
        "they continue straight and must still be long enough behind the [Bügel:pl]",
    (
        "so klein wie möglich: er dreht an der Nase. Verschiebt sich das Lager oder verdreht sich "
        "der Träger, den grösseren Abstand eingeben"):
        (
            "as small as possible: it turns the nib. If the [Lager:sg] shifts or the [Träger:sg] "
            "rotates, enter the larger distance"),
    "unten in der Nase, in einer Lage. Eine liegende Schlaufe zählt als zwei Stäbe":
        "at the bottom of the nib, in one layer. A horizontal loop counts as two bars",
    "{n} Stäbe ⌀{D:.0f} haben nebeneinander keinen Platz: b muss mehr als {ab:.0f} mm sein.":
        "{n} bars ⌀{D:.0f} do not fit side by side: b must be more than {ab:.0f} mm.",
    (
        "{n} Stäbe ⌀{D:.0f} liegen dicht: zwischen ihnen sind {ist:.0f} mm frei, es sollen "
        "mindestens {ab:.0f} mm sein ({stelle})."):
        (
            "{n} bars ⌀{D:.0f} are close together: {ist:.0f} mm are free between them, it should "
            "be at least {ab:.0f} mm ({stelle})."),
    "Überdeckung aller Stäbe": "Cover of all bars",
    "Ab der Ausklinkung, unter den Bügeln durch":
        "From the [Ausklinkung:sg], passing below the [Bügel:pl]",
    "Abstand der Bügel": "Spacing of the [Bügel:pl]",
    "Abstand der Bügel unter sich": "Spacing of the [Bügel:pl] between each other",
    "Abstand des Lagers von der Ausklinkung":
        "Distance of the [Lager:sg] from the [Ausklinkung:sg]",
    "Abstand des ersten Bügels von der Ausklinkung":
        "Distance of the first [Bügel:sg] from the [Ausklinkung:sg]",
    (
        "Das Abplatzen der Ecke hinter der Lagerplatte, das Lager selbst und eine Kraft quer zum "
        "Träger."):
        (
            "The spalling of the [Ecke:sg] behind the [Lagerplatte:sg], the [Lager:sg] itself, and"
            " a force across the [Träger:sg]."),
    "Die Lagerplatte reicht in die Ausklinkung: a_c muss mindestens {ab:.0f} mm sein.":
        (
            "The [Lagerplatte:sg] reaches past the [Ausklinkung:sg]: a_c must be at least {ab:.0f}"
            " mm."),
    (
        "Die Rissbreite in der Ecke der Ausklinkung. Schräge Stäbe dort helfen, zählen hier aber "
        "nicht."):
        (
            "The [Rissbreite:sg] in the [Ecke:sg] of the [Ausklinkung:sg]. Inclined bars there "
            "help, but do not count here."),
    "Höhe des Trägers hinter der Ausklinkung":
        "Depth of the [Träger:sg] behind the [Ausklinkung:sg]",
    "Länge der Stäbe im Träger, ab der Ausklinkung":
        "Length of the bars in the [Träger:sg], from the [Ausklinkung:sg]",
    "Nur die, welche bis zur Ausklinkung reichen": "Only those that reach the [Ausklinkung:sg]",
    "Von der Ausklinkung bis zum Ende des Trägers":
        "From the [Ausklinkung:sg] to the end of the [Träger:sg]",
    "Von der Ausklinkung bis zur Mitte der Aufhängung":
        "From the [Ausklinkung:sg] to the middle of the hangers",
    "Von der Ausklinkung bis zur Mitte der Lagerplatte":
        "From the [Ausklinkung:sg] to the middle of the [Lagerplatte:sg]",
    "Was über der Ausklinkung bleibt": "What remains above the [Ausklinkung:sg]",
    (
        "dicht an der Ausklinkung und dicht beieinander: liegt ihre Mitte weiter hinten, wächst "
        "der Zug in der Nase"):
        (
            "close to the [Ausklinkung:sg] and close together: if their middle is further back, "
            "the tension in the nib grows"),
    "die Stäbe unten im Träger, die bis zur Ausklinkung reichen":
        "the bars at the bottom of the [Träger:sg] that reach the [Ausklinkung:sg]",
    (
        "gleich hinter der Ausklinkung tragen sie die ganze Auflagerkraft vom unteren Rand des "
        "Trägers nach oben"):
        (
            "right behind the [Ausklinkung:sg] they carry the whole [Auflagerkraft:sg] between the"
            " top and the bottom of the [Träger:sg]"),
    (
        "was am Ende über der Ausklinkung vom Träger bleibt. Je höher sie ist, desto kleiner der "
        "Zug in ihr"):
        (
            "what remains of the [Träger:sg] at its end above the [Ausklinkung:sg]. The deeper it "
            "is, the smaller the tension in it"),
    "Abstand der Bolzen nebeneinander": "Distance between studs side by side",
    "Abstand der Querkraft": "Distance of the [Querkraft:sg]",
    "Abstand der Querkraft von der Platte":
        "Distance of the [Querkraft:sg] from the [Ankerplatte:sg]",
    "Abstand der zwei Reihen": "Distance between the two rows",
    "Alle Bolzen teilen sich die Querkraft gleich; Reibung zählt nicht.":
        "All studs share the [Querkraft:sg] equally; friction does not count.",
    "Am Blech, auf der Seite, auf der die Bolzen mehr ziehen.":
        "At the [Blech:sg], on the side where the studs pull more.",
    "Am Ende des Blechs, auf der gedrückten Seite.":
        "At the end of the [Blech:sg], on the compressed side.",
    "am Kopf eines Bolzens": "at the head of a stud",
    "Ansicht von vorn": "Elevation from the front",
    (
        "Auf der einen Seite ziehen die Bolzen, auf der anderen drückt die Platte am Ende des "
        "Blechs mit f_cd auf den Beton."):
        (
            "On one side the studs pull; on the other, the [Ankerplatte:sg] presses on the "
            "[Beton:sg] with f_cd at the end of the [Blech:sg]."),
    "Ausbruch des Betons": "Breakout of the [Beton:sg]",
    "Ausbruch nach hinten": "Breakout to the rear",
    "Aus dem Datenblatt": "From the data sheet",
    "Beides zusammen gegen eins": "Both together against one",
    "Beide zusammen, als Teil der Last, die der Beton trägt":
        "Both together, as a share of the [Last:sg] that the [Beton:sg] carries",
    "Beiwert für die Richtung von V zur Kante":
        "Factor for the direction of V relative to the [Rand:sg]",
    "Beiwert für dünnen Beton": "Factor for thin [Beton:sg]",
    "Beiwert für einen nahen Rand": "Factor for a close [Rand:sg]",
    "Beiwert für einen zweiten nahen Rand": "Factor for a second close [Rand:sg]",
    "Beiwert für kurze Bolzen in dichter Bewehrung":
        "Factor for short studs in dense [Bewehrung:sg]",
    "Beiwert, weil eine Reihe mehr zieht als die andere":
        "Factor because one row pulls more than the other",
    "Beton auf Schub": "[Beton:Sg] in [Schub:sg]",
    "Beton auf Zug": "[Beton:Sg] in tension",
    "Beton auf Zug und Schub": "[Beton:Sg] in tension and [Schub:sg]",
    "Beton um die Platte": "[Beton:Sg] around the [Ankerplatte:sg]",
    "Biegung der Ankerplatte": "[Biegung:Sg] of the [Ankerplatte:sg]",
    "Bis der Beton mit den Bolzen ausbricht": "Until the [Beton:sg] breaks out with the studs",
    "Bis der Kopf durch den Beton zieht": "Until the head pulls through the [Beton:sg]",
    "Bis die Bolzen den Beton nach hinten ausbrechen":
        "Until the studs pry out the [Beton:sg] to the rear",
    "Bis die Kante des Betons ausbricht": "Until the [Rand:sg] of the [Beton:sg] breaks out",
    "Bis dorthin, wo sie angreift, etwa bis zu den Schrauben":
        "To where it acts, for instance to the [Schraube:pl]",
    "Bolzen nebeneinander": "Studs side by side",
    "Breite, auf der die Platte den Zug der Bolzen zum Blech trägt":
        "Width over which the [Ankerplatte:sg] carries the pull of the studs to the [Blech:sg]",
    "Breite der Ankerplatte": "Width of the [Ankerplatte:sg]",
    "Breite des Streifens, der drückt": "Width of the strip that presses",
    "bündig mit der Oberfläche des Betons, einbetoniert":
        "flush with the surface of the [Beton:sg], cast in",
    "Das Blech ist höher als die Ankerplatte: h_P muss mindestens {ab:.0f} mm sein.":
        "The [Blech:sg] is higher than the [Ankerplatte:sg]: h_P must be at least {ab:.0f} mm.",
    (
        "Das Spalten des Betons. Bügel dicht neben den Bolzen helfen gegen alles, was ausbricht; "
        "sie zählen hier nicht."):
        (
            "The splitting of the [Beton:sg]. [Bügel:Pl] close to the studs help against "
            "everything that breaks out; they do not count here."),
    "Der Anschluss am Blech selbst, etwa seine Schrauben: das sagt ein Fahnenblech.":
        (
            "The connection at the [Blech:sg] itself, for instance its [Schraube:pl]: a "
            "[Fahnenblech:sg] tells that."),
    "Der Ausbruch der Kante vor einem Bolzen allein, in N und mm":
        "The breakout of the [Rand:sg] in front of a single stud, in N and mm",
    "Der Beton um die Bolzen bleibt ungerissen.":
        "The [Beton:sg] around the studs stays uncracked.",
    "Der Druck hat unter der Platte keinen Platz: sie muss höher oder dicker sein.":
        (
            "There is no room for the compression under the [Ankerplatte:sg]: it must be higher or"
            " thicker."),
    "Der Druck in ihm": "The compression in it",
    "Der Kegel eines Bolzens allein, in N und mm": "The cone of a single stud, in N and mm",
    "Der Kopf ist nicht breiter als der Schaft: d_K muss mehr als {ab:.0f} mm sein.":
        "The head is no wider than the shank: d_K must be more than {ab:.0f} mm.",
    "Dicke der Ankerplatte": "Thickness of the [Ankerplatte:sg]",
    "Dicke des Betons": "Thickness of the [Beton:sg]",
    "Dicke des Betons hinter der Platte": "Thickness of the [Beton:sg] behind the [Ankerplatte:sg]",
    (
        "Die Bolzen liegen neben dem Ende des Blechs, dort hält die Platte sie nicht: h_B muss "
        "mehr als {ab:.0f} mm sein."):
        (
            "The studs lie beyond the end of the [Blech:sg], where the [Ankerplatte:sg] does not "
            "hold them: h_B must be more than {ab:.0f} mm."),
    "Die Bolzen reichen durch den Beton: d_W muss mehr als {ab:.0f} mm sein.":
        "The studs reach through the [Beton:sg]: d_W must be more than {ab:.0f} mm.",
    "Die Bolzen sind zu kurz: h muss mindestens {ab:.0f} mm sein ({stelle}).":
        "The studs are too short: h must be at least {ab:.0f} mm ({stelle}).",
    "Die Bolzen sitzen hinter dem Blech: g muss grösser sein.":
        "The studs sit behind the [Blech:sg]: g must be larger.",
    "Die Bolzen stehen dicht: {zeichen} soll mindestens {ab:.0f} mm sein ({stelle}).":
        "The studs are close together: {zeichen} should be at least {ab:.0f} mm ({stelle}).",
    "Die Fläche aller zusammen, bis zu den Rändern des Betons":
        "The area of all together, up to the [Rand:pl] of the [Beton:sg]",
    "Die Köpfe stossen aneinander: g und p müssen mehr als {ab:.0f} mm sein.":
        "The heads touch each other: g and p must be more than {ab:.0f} mm.",
    "Die Platte drückt: die Bolzen ziehen nicht.":
        "The [Ankerplatte:sg] presses: the studs do not pull.",
    "Die Platte drückt mit der ganzen Normalkraft":
        "The [Ankerplatte:sg] presses with the whole [Normalkraft:sg]",
    "die Querkraft längs der Platte, nach unten positiv":
        "the [Querkraft:sg] along the [Ankerplatte:sg], positive downwards",
    "Die Schweissung der Bolzen auf der Platte.":
        "The welding of the studs to the [Ankerplatte:sg].",
    "Die Streckgrenze der Bolzen ist grösser als ihre Zugfestigkeit.":
        "The [Fliessgrenze:sg] of the studs is greater than their [Zugfestigkeit:sg].",
    "Die Wand oder Stütze: wie sie V, N und das Moment weiterträgt, und ihre Bewehrung.":
        (
            "The [Wand:sg] or [Stütze:sg]: how it carries V, N and the [Moment:sg] on, and its "
            "[Bewehrung:sg]."),
    "Dorthin drückt eine Querkraft nach unten": "A downward [Querkraft:sg] presses towards it",
    "Druck unter der Ankerplatte": "Compression under the [Ankerplatte:sg]",
    "Durch die Bolzen kann ein Riss im Beton gehen.":
        "A [Riss:sg] in the [Beton:sg] can run through the studs.",
    "Durchmesser des Kopfs": "Diameter of the head",
    "Durchmesser und Höhe aus dem Datenblatt": "diameter and height from the data sheet",
    "Eine Kraft quer zum Blech und ein Moment aus dem Träger.":
        "A force across the [Blech:sg] and a [Moment:sg] from the [Träger:sg].",
    (
        "ein Riss durch die Bolzen nimmt dem Beton rund ein Drittel. Ungerissen gilt nur, wo er "
        "immer gedrückt ist"):
        (
            "a [Riss:sg] through the studs takes about a third from the [Beton:sg]. Uncracked "
            "applies only where it is always compressed"),
    "Etwa die Dicke der Wand": "For instance the thickness of the [Wand:sg]",
    (
        "für den Beton nennt keine Norm des SIA eine Formel. Gerechnet ist nach der SN EN 1992-4, "
        "aus zweiter Hand"):
        (
            "for the [Beton:sg], no SIA [Norm:sg] gives a formula. The check follows SN EN 1992-4,"
            " from a secondary source"),
    "Gerissen": "Cracked",
    "Hochzahl zum Durchmesser": "Exponent of the diameter",
    "Hochzahl zur Länge": "Exponent of the length",
    "Höhe der Ankerplatte": "Height of the [Ankerplatte:sg]",
    "Höhe des Blechs, längs der Platte": "Height of the [Blech:sg], along the [Ankerplatte:sg]",
    "Höhe des Kopfs": "Height of the head",
    "Im Schaft eines Bolzens.": "In the shank of a stud.",
    "Im Zweifel: der Beton kann dort, wo die Bolzen sitzen, einen Riss haben":
        "If in doubt: the [Beton:sg] can have a [Riss:sg] where the studs sit",
    "je Kombination die Bemessungswerte am Blech":
        "for each combination, the [Bemessungswert:pl] at the [Blech:sg]",
    "je weiter vor der Platte sie angreift, desto mehr ziehen die oberen Bolzen":
        "the further in front of the [Ankerplatte:sg] it acts, the more the upper studs pull",
    "Kante, zu der die Querkraft drückt": "[Rand:sg] towards which the [Querkraft:sg] presses",
    "Kopf ⌀": "Head ⌀",
    "Kopfbolzen": "Headed studs",
    "Kopfbolzen nebeneinander, in jeder der zwei Reihen":
        "Headed studs side by side, in each of the two rows",
    "Kopfhöhe": "Head height",
    "Kraft je Bolzen gegen Widerstand": "Force per stud against [Widerstand:sg]",
    "Länge der Bolzen mit Kopf, nach dem Schweissen":
        "Length of the studs with head, after welding",
    "Mindestens 350 N/mm² ist üblich": "At least 350 N/mm² is usual",
    "Mindestens 450 N/mm² ist üblich": "At least 450 N/mm² is usual",
    "mit Kopf, auf die Rückseite geschweisst: zwei Reihen, in jeder gleich viele":
        "with a head, welded to the back: two rows, the same number in each",
    "Moment in der Platte am Blech, aus den Bolzen einer Seite":
        "[Moment:Sg] in the [Ankerplatte:sg] at the [Blech:sg], from the studs of one side",
    (
        "nahe an einer Kante bricht der Beton viel früher aus. Weit weg heisst: über zehnmal so "
        "weit, wie die Bolzen tief sind"):
        (
            "close to an [Rand:sg] the [Beton:sg] breaks out much earlier. Far away means: more "
            "than ten times as far as the studs are deep"),
    "Nur, wo der Beton in jedem Zustand gedrückt bleibt":
        "Only where the [Beton:sg] stays compressed in every state",
    "Oben und unten je eine Reihe": "One row at the top and one at the bottom",
    "Ohne Querkraft zählt nur der Zug.": "Without [Querkraft:sg], only the tension counts.",
    "Querschnitt eines Bolzens": "[Querschnitt:Sg] of a stud",
    "Rand oben": "[Rand:Sg] at top",
    "Rand unten": "[Rand:Sg] at bottom",
    "Schaft ⌀": "Shank ⌀",
    "Schnitt längs des Blechs": "[Schnitt:Sg] along the [Blech:sg]",
    "Schub im Beton, ausgenützt": "[Schub:Sg] in the [Beton:sg], utilised",
    "Schub je Bolzen, auf alle verteilt": "[Schub:Sg] per stud, spread over all",
    "Seine Fläche an der Oberfläche": "Its area at the surface",
    "Seine Fläche in der Kante, bis zu den Rändern des Betons":
        "Its area at the [Rand:sg], up to the ends of the [Beton:sg]",
    "seitliche Kante": "side [Rand:sg]",
    (
        "sie bringt den Zug der Bolzen zum Blech und drückt an dessen Ende auf den Beton: beides "
        "will eine dicke Platte"):
        (
            "it brings the pull of the studs to the [Blech:sg] and presses on the [Beton:sg] at "
            "its end: both call for a thick [Ankerplatte:sg]"),
    "Sie ist weiter weg als 10 · h_ef und 60 · d und zählt nicht ({stelle}).":
        "It is further away than 10 · h_ef and 60 · d and does not count ({stelle}).",
    (
        "sie zählt am meisten: der Beton bricht als Kegel aus, und doppelt so tief trägt er fast "
        "dreimal so viel"):
        (
            "it matters most: the [Beton:sg] breaks out as a cone, and twice as deep it carries "
            "almost three times as much"),
    "So hoch darf der gedrückte Streifen sein, um die Last herum":
        "How high the compressed strip may be, around the [Last:sg]",
    "So hoch darf er höchstens sein: bis zur Mitte der Platte":
        "How high it may be at most: up to the middle of the [Ankerplatte:sg]",
    "So weit neben dem Blech drückt die Platte noch, elastisch":
        "How far beside the [Blech:sg] the [Ankerplatte:sg] still presses, elastically",
    "Stahl der Kopfbolzen": "Steel of the headed studs",
    (
        "steht senkrecht auf der Platte, in ihrer Mitte. Daran hängt der Träger, etwa mit "
        "Schrauben: die prüft ein Fahnenblech"):
        (
            "stands at right angles on the [Ankerplatte:sg], in its middle. The [Träger:sg] hangs "
            "on it, for instance with [Schraube:pl]: a [Fahnenblech:sg] checks those"),
    "Streckgrenze der Bolzen": "[Fliessgrenze:Sg] of the studs",
    "Tiefe der Bolzen, bis unter den Kopf": "Depth of the studs, to the underside of the head",
    "Ungerissen": "Uncracked",
    "Unter der Platte drückt nichts.": "Nothing presses under the [Ankerplatte:sg].",
    "V greift neben der Platte an und dreht an ihr":
        "V acts beside the [Ankerplatte:sg] and turns it",
    "Von den äussersten Bolzen zum seitlichen Rand des Betons":
        "From the outermost studs to the side [Rand:sg] of the [Beton:sg]",
    "Von den gezogenen Bolzen bis zum äusseren Ende des Drucks":
        "From the pulled studs to the outer end of the compression",
    "Von den oberen Bolzen zum oberen Rand des Betons":
        "From the upper studs to the top [Rand:sg] of the [Beton:sg]",
    "Von den unteren Bolzen zum unteren Rand des Betons":
        "From the lower studs to the bottom [Rand:sg] of the [Beton:sg]",
    "Von der Achse der Bolzen; wo es keinen gibt, eine grosse Zahl":
        "From the [Achse:sg] of the studs; where there is none, a large number",
    "Von der Mitte der Platte bis zum äusseren Ende des Drucks":
        "From the middle of the [Ankerplatte:sg] to the outer end of the compression",
    "vor einem Bolzen": "in front of a stud",
    (
        "Was der Beton auf Zug und an seinen Kanten hält, folgt der SN EN 1992-4 aus zweiter Hand:"
        " die Norm selbst lag nicht vor."):
        (
            "What the [Beton:sg] holds in tension and at its [Rand:pl] follows SN EN 1992-4 from a"
            " secondary source: the [Norm:sg] itself was not available."),
    "Was der Beton dort trägt": "What the [Beton:sg] carries there",
    "Was der Beton vor einem Bolzen auf Schub trägt":
        "What the [Beton:sg] in front of a stud carries in [Schub:sg]",
    "Was der Schaft auf Schub trägt": "What the shank carries in [Schub:sg]",
    "Was der Schaft auf Zug trägt": "What the shank carries in tension",
    "Widerstandsbeiwert des Bolzens auf Zug": "[Widerstandsbeiwert:Sg] of the stud in tension",
    "Wie hoch der gedrückte Streifen ist": "How high the compressed strip is",
    "Womit der Kopf auf den Beton drückt": "Area with which the head presses on the [Beton:sg]",
    "Zug beider Reihen zusammen": "Tension of both rows together",
    "Zug der einen Reihe": "Tension of the one row",
    "Zug der einen Reihe, wie unter «{nachweis}»": "Tension of the one row, as under “{nachweis}”",
    "Zug der stärker gezogenen Reihe: unter der Platte drückt nichts":
        "Tension of the more heavily pulled row: nothing presses under the [Ankerplatte:sg]",
    "Zug im Beton, ausgenützt": "Tension in the [Beton:sg], utilised",
    "Zug je Bolzen": "Tension per stud",
    "Zug und Schub zusammen, quadratisch": "Tension and [Schub:sg] together, quadratic",
    "Zug von der Wand weg positiv, auf der Höhe der Mitte der Platte":
        "tension away from the [Wand:sg] positive, at mid-height of the [Ankerplatte:sg]",
    "Zum näheren Rand; die Rechnung nimmt ihn auf beiden Seiten an":
        "To the closer [Rand:sg]; the check assumes it on both sides",
    "Der Zug im Beton ist nicht geprüft: ein Rand ist zu nahe.":
        "The tension in the [Beton:sg] is not checked: an [Rand:sg] is too close.",
    "Die Bolzen stehen seitlich über die Platte vor: b_P muss mindestens {ab:.0f} mm sein.":
        (
            "The studs stick out sideways beyond the [Ankerplatte:sg]: b_P must be at least "
            "{ab:.0f} mm."),
    (
        "Eine Platte {h:.0f} × {b:.0f} × {t:.0f} mm mit zwei Reihen zu {n} Kopfbolzen ⌀{d:.0f}, "
        "daran ein Blech von {h_B:.0f} × {t_B:.0f} mm. V wirkt {e:.0f} mm vor der Platte, nach "
        "unten positiv; N zieht auf der Höhe ihrer Mitte."):
        (
            "An [Ankerplatte:sg] of {h:.0f} × {b:.0f} × {t:.0f} mm with two rows of {n} headed "
            "studs ⌀{d:.0f}, and on it a [Blech:sg] of {h_B:.0f} × {t_B:.0f} mm. V acts {e:.0f} mm"
            " in front of the [Ankerplatte:sg], positive downwards; N pulls at mid-height."),
    (
        "Eine Platte mit Kopfbolzen, bündig in die Wand einbetoniert, daran ein geschweisstes "
        "Blech: für Querkraft und Zug"):
        (
            "An [Ankerplatte:sg] with headed studs, cast flush into the [Wand:sg], with a "
            "[Blech:sg] welded to it: for [Querkraft:sg] and tension"),
    (
        "Ein Rand ist näher als die halbe Tiefe der Bolzen: ihre Köpfe können den Beton dort zur "
        "Seite sprengen ({stelle}), und das ist hier nicht geprüft."):
        (
            "An [Rand:sg] is closer than half the depth of the studs: their heads can burst the "
            "[Beton:sg] sideways there ({stelle}), and that is not checked here."),
    "Je mit dem Knappsten aus den zwei Nachweisen davor.":
        "Each with the tightest case of the two [Nachweis:pl] before.",
    "Auf allen vier Seiten gleich; üblich sind mindestens 200 mm":
        "The same on all four sides; at least 200 mm is usual",
    "Ausmitte der Last, bezogen auf die Höhe der Stütze":
        "[Ausmitte:Sg] of the [Last:sg], relative to the depth of the [Stütze:sg]",
    (
        "Beide Flächen sind verzahnt, etwa mit einem Wellblech geschalt: Stütze und Köcher wirken "
        "zusammen"):
        (
            "Both faces are keyed, for example cast against corrugated sheet: [Stütze:sg] and "
            "[Köcher:sg] act together"),
    "Biegung der Querwand": "[Biegung:Sg] of the transverse [Wand:sg]",
    "Breite der Stütze, quer zur Querkraft": "Width of the [Stütze:sg], across the [Querkraft:sg]",
    "Breite des Köchers quer zur Querkraft, aussen":
        "Outer width of the [Köcher:sg] across the [Querkraft:sg]",
    "Der Beton der Stütze ist mindestens so fest wie der des Köchers.":
        "The [Beton:sg] of the [Stütze:sg] is at least as strong as that of the [Köcher:sg].",
    "Der Köcher von oben": "The [Köcher:sg] from above",
    "Dicke der Wände des Köchers": "Thickness of the [Wand:pl] of the [Köcher:sg]",
    (
        "Die Normalkraft geht ganz durch den Fuss der Stütze. Dass sie den Köcher niederdrückt, "
        "zählt bei seinen Stäben nicht."):
        (
            "The whole [Normalkraft:sg] goes through the foot of the [Stütze:sg]. That it presses "
            "the [Köcher:sg] down does not count for its bars."),
    "Die Querwand ist zu dünn für so viele Ringe: der Beton findet kein Gleichgewicht.":
        (
            "The transverse [Wand:sg] is too thin for so many hoops: the [Beton:sg] finds no "
            "[Gleichgewicht:sg]."),
    "Die Ringe haben in einem Drittel der Tiefe keinen Platz: t muss mehr als {ab:.0f} mm sein.":
        "The hoops do not fit within a third of the depth: t must be more than {ab:.0f} mm.",
    (
        "Die Ringe liegen dicht: zwischen ihnen sind {ist:.0f} mm frei, es sollen mindestens "
        "{ab:.0f} mm sein ({stelle})."):
        (
            "The hoops are close together: {ist:.0f} mm is clear between them, it should be at "
            "least {ab:.0f} mm ({stelle})."),
    "Die Rissbreite, das Fundament und der Baugrund.":
        "The [Rissbreite:sg], the [Fundament:sg] and the [Baugrund:sg].",
    (
        "Die Stütze selbst. Im Köcher ist ihre Querkraft viel grösser als darüber: so gross wie "
        "die Kraft, mit der sie unten gegen die Wand drückt."):
        (
            "The [Stütze:sg] itself. Inside the [Köcher:sg] its [Querkraft:sg] is much larger than"
            " above: as large as the force with which it presses against the [Wand:sg] at the "
            "bottom."),
    "Die Stütze zieht nach oben: wie der Verguss sie hält, ist hier nicht geprüft.":
        "The [Stütze:sg] pulls upwards: how the grout holds it is not checked here.",
    (
        "Die Verankerung der Ringe und der senkrechten Stäbe, und wo Stäbe abgebogen sind, der "
        "Beton in der Biegung."):
        (
            "The [Verankerung:sg] of the hoops and of the vertical bars, and where bars are bent, "
            "the [Beton:sg] inside the bend."),
    "Die Wand ist zu dünn für ihre Stäbe: d_w muss mindestens {ab:.0f} mm sein.":
        "The [Wand:sg] is too thin for its bars: d_w must be at least {ab:.0f} mm.",
    "Die Zeit vor dem Verguss, wenn die Stütze nur auf Keilen steht.":
        "The time before grouting, when the [Stütze:sg] stands on wedges only.",
    "Druck der Stütze gegen den Köcher": "Pressure of the [Stütze:sg] against the [Köcher:sg]",
    "Druck negativ. Je weniger Druck, desto tiefer muss sie stecken":
        "compression negative. The less compression, the deeper it has to sit",
    "Druck unter dem Fuss der Stütze": "Pressure under the foot of the [Stütze:sg]",
    "Durchmesser der Ringe": "Diameter of the hoops",
    "Durchmesser der senkrechten Stäbe": "Diameter of the vertical bars",
    "Ein Moment quer dazu zur gleichen Zeit.":
        "A [Moment:sg] in the other direction at the same time.",
    (
        "Eine Stütze {h:.0f} × {b:.0f} mm steckt {t:.0f} mm tief in einem Köcher mit glatten "
        "Flächen und Wänden von {d_w:.0f} mm. N, V und M gelten an seinem oberen Rand."):
        (
            "A [Stütze:sg] {h:.0f} × {b:.0f} mm sits {t:.0f} mm deep in a [Köcher:sg] with smooth "
            "faces and [Wand:pl] of {d_w:.0f} mm. N, V and M apply at its top [Rand:sg]."),
    (
        "Eine Stütze {h:.0f} × {b:.0f} mm steckt {t:.0f} mm tief in einem Köcher mit rauen Flächen"
        " und Wänden von {d_w:.0f} mm. N, V und M gelten an seinem oberen Rand."):
        (
            "A [Stütze:sg] {h:.0f} × {b:.0f} mm sits {t:.0f} mm deep in a [Köcher:sg] with keyed "
            "faces and [Wand:pl] of {d_w:.0f} mm. N, V and M apply at its top [Rand:sg]."),
    (
        "Eine vorgefertigte Stütze steckt in einem Becher aus Beton auf dem Fundament und ist "
        "darin vergossen: eingespannt"):
        (
            "A precast [Stütze:sg] sits in a cup of [Beton:sg] on the [Fundament:sg] and is "
            "grouted into it: fixed at its base"),
    "Gedrückte Dicke der Querwand innen":
        "Compressed thickness on the inside of the transverse [Wand:sg]",
    "Geschlossen, aussen in den Wänden; innere zählen nicht":
        "Closed, near the outer faces of the [Wand:pl]; inner ones do not count",
    "Höhe der Stütze": "Depth of the [Stütze:sg]",
    "Höhe der Stütze, in der Richtung der Querkraft":
        "Depth of the [Stütze:sg], in the direction of the [Querkraft:sg]",
    "Im Zweifel: der Verguss gibt nur Druck weiter, oben und unten braucht es Ringe":
        (
            "If in doubt: the grout passes on compression only, and hoops are needed at the top "
            "and at the bottom"),
    "In der Richtung von V": "In the direction of V",
    "Quer zu V": "Across V",
    "Keine Normalkraft drückt die Stütze in den Köcher: es braucht die grösste Tiefe.":
        (
            "No [Normalkraft:sg] presses the [Stütze:sg] into the [Köcher:sg]: the largest depth "
            "is needed."),
    "Kraft gegen Widerstand der Ringe": "Force against [Widerstand:sg] of the hoops",
    "Köcher und Verguss": "[Köcher:Sg] and grout",
    "Liegende Ringe": "Horizontal hoops",
    "Liegende Ringe im oberen Drittel": "Horizontal hoops in the top third",
    "Liegende Ringe im unteren Drittel": "Horizontal hoops in the bottom third",
    "Länge des Köchers in der Richtung der Querkraft, aussen":
        "Outer length of the [Köcher:sg] in the direction of the [Querkraft:sg]",
    "M und V drehen die Stütze im gleichen Sinn, auch wo ihre Vorzeichen es anders sagen.":
        "M and V turn the [Stütze:sg] the same way, even where their signs say otherwise.",
    "Moment gegen Widerstand der Querwand":
        "[Moment:Sg] against [Widerstand:sg] of the transverse [Wand:sg]",
    "Normalkraft gegen Widerstand": "[Normalkraft:Sg] against [Widerstand:sg]",
    "Nur bei glatter Schalung nötig": "Only needed with smooth faces",
    "Nötige Tiefe gegen Tiefe des Köchers": "Required depth against depth of the [Köcher:sg]",
    "Obere Kraft gegen Widerstand des Vergusses":
        "Upper force against [Widerstand:sg] of the grout",
    "Querschnitt der Ringe aussen in der Querwand":
        "Area of the hoops near the outer face of the transverse [Wand:sg]",
    "Querschnitt der Ringe, je ein Schenkel in jeder Längswand":
        "Area of the hoops, one leg in each longitudinal [Wand:sg]",
    "Querschnitt der senkrechten Stäbe auf einer Seite": "Area of the vertical bars on one side",
    "Rau": "Keyed",
    "Ringe": "Hoops",
    "Ringe oben": "Hoops at the top",
    "Ringe oben im Köcher": "Hoops at the top of the [Köcher:sg]",
    "Ringe unten": "Hoops at the bottom",
    "Ringe unten im Köcher": "Hoops at the bottom of the [Köcher:sg]",
    "Rund um die Stütze gleich, üblich sind 50 bis 100 mm":
        "The same all round the [Stütze:sg]; 50 to 100 mm is usual",
    "Schalung": "Formwork",
    "Schnitt in der Richtung der Querkraft": "[Schnitt:Sg] in the direction of the [Querkraft:sg]",
    "Senkrechte Stäbe": "Vertical bars",
    "Senkrechte Stäbe des Köchers": "Vertical bars of the [Köcher:sg]",
    "Senkrechte Stäbe des Köchers auf der gezogenen Seite":
        "Vertical bars of the [Köcher:sg] on the tension side",
    "So stark drückt die Stütze oben gegen den Köcher":
        "How hard the [Stütze:sg] presses against the [Köcher:sg] at the top",
    "So stark drückt die Stütze unten auf der anderen Seite":
        "How hard the [Stütze:sg] presses at the bottom on the other side",
    "So steil steht die Strebe in den Längswänden":
        "How steep the [Druckstrebe:sg] is in the longitudinal [Wand:pl]",
    "So tief soll sie mindestens stecken": "How deep it should sit at least",
    "So vielmal die Höhe der Stütze": "How many times the depth of the [Stütze:sg]",
    "So vielmal die Höhe der Stütze, bei glatter Schalung 40 % mehr":
        "How many times the depth of the [Stütze:sg], 40 % more with smooth faces",
    "Strebe in den Längswänden": "[Druckstrebe:Sg] in the longitudinal [Wand:pl]",
    "Stäbe je Seite": "Bars per side",
    "Tiefe der Stütze im Köcher": "Depth of the [Stütze:sg] in the [Köcher:sg]",
    "Vom oberen Rand bis zum Fuss der Stütze":
        "From the top [Rand:sg] to the foot of the [Stütze:sg]",
    "Von innen bis zu den Ringen": "From the inner face to the hoops",
    "Was der Verguss im oberen Drittel trägt": "What the grout carries in the top third",
    "Was der Verguss unter der Stütze trägt": "What the grout carries under the [Stütze:sg]",
    "Was die Querwand hält": "What the transverse [Wand:sg] holds",
    "Was die Ringe halten": "What the hoops hold",
    "Was im Verguss drücken darf: der Beton des Köchers oder der Verguss":
        "What may press in the grout: the [Beton:sg] of the [Köcher:sg] or the grout",
    "Was sie in beiden Wänden zusammen trägt": "What it carries in both [Wand:pl] together",
    "Wie tief die Stütze im Köcher steckt": "How deep the [Stütze:sg] sits in the [Köcher:sg]",
    "Zug in den senkrechten Stäben": "Tension in the vertical bars",
    "das Moment der Stütze; auf welche Seite, ist gleich":
        "the [Moment:sg] of the [Stütze:sg]; which way it turns does not matter",
    (
        "der Verguss, Beton oder Mörtel, rund um die Stütze und unter ihr. Er trägt hier nur 60 % "
        "seiner Festigkeit"):
        (
            "the grout, [Beton:sg] or [Mörtel:sg], all round the [Stütze:sg] and under it. It "
            "carries only 60 % of its strength here"),
    "der des Köchers. Der Beton der Stütze ist mindestens so fest":
        "that of the [Köcher:sg]. The [Beton:sg] of the [Stütze:sg] is at least as strong",
    "die Querkraft der Stütze": "the [Querkraft:sg] of the [Stütze:sg]",
    "je Kombination die Bemessungswerte am oberen Rand des Köchers":
        "for each combination, the [Bemessungswert:pl] at the top [Rand:sg] of the [Köcher:sg]",
    "oben und unten je in einem Drittel der Tiefe, gleichmässig verteilt":
        "at the top and at the bottom, each within a third of the depth, evenly spread",
    (
        "rau heisst verzahnt, an der Stütze und am Köcher. Dann reicht eine kleinere Tiefe, und "
        "unten braucht es keine Ringe"):
        (
            "keyed means ribbed, on the [Stütze:sg] and on the [Köcher:sg]. Then a smaller depth "
            "is enough, and no hoops are needed at the bottom"),
    (
        "sie bringen die Kraft der Stütze in die Längswände, und in der Querwand halten sie deren "
        "Biegung"):
        (
            "they bring the force of the [Stütze:sg] into the longitudinal [Wand:pl], and in the "
            "transverse [Wand:sg] they take its [Biegung:sg]"),
    "sie zählt am meisten: doppelt so tief, und die Kräfte im Köcher sind halb so gross":
        "it counts the most: twice as deep, and the forces in the [Köcher:sg] are half as large",
    "vorgefertigt, rechteckig. Die Höhe liegt in der Richtung, in der sie sich neigt":
        "precast, rectangular. The depth lies in the direction in which it leans",
    (
        "Bei rauer Schalung geht die untere Kraft in die Fundamentplatte: hier braucht es keine "
        "Ringe."):
        (
            "With keyed faces, the lower force goes into the [Fundament:sg] [Platte:sg]: no hoops "
            "are needed here."),
    "Das Durchstanzen der Fundamentplatte: bei glatter Schalung vom Fuss der Stütze aus.":
        (
            "[Durchstanzen:Sg] of the [Fundament:sg] [Platte:sg]: with smooth faces, starting from"
            " the foot of the [Stütze:sg]."),
    (
        "Das Durchstanzen der Fundamentplatte: bei rauer Schalung vom Köcher aus. Und wie die "
        "Stäbe der Stütze ihren Zug über den Verguss an die senkrechten Stäbe des Köchers geben."):
        (
            "[Durchstanzen:Sg] of the [Fundament:sg] [Platte:sg]: with keyed faces, starting from "
            "the [Köcher:sg]. And how the bars of the [Stütze:sg] pass their tension through the "
            "grout to the vertical bars of the [Köcher:sg]."),
    "In der Querwand und ihren Ecken; auf der anderen Seite stehen gleich viele":
        "In the transverse [Wand:sg] and its [Ecke:pl]; there are as many on the other side",
    "Moment in der Mitte der Querwand; die Last verteilt sich auf die Breite des Lochs":
        (
            "[Moment:Sg] at the middle of the transverse [Wand:sg]; the [Last:sg] spreads over the"
            " width of the [Öffnung:sg]"),
    (
        "sie halten den Köcher auf der Fundamentplatte. Gezählt sind die auf einer Seite: in der "
        "Querwand und ihren Ecken"):
        (
            "they hold the [Köcher:sg] down on the [Fundament:sg] [Platte:sg]. Those on one side "
            "are counted: in the transverse [Wand:sg] and its [Ecke:pl]"),
    "Überdeckung der Ringe, aussen und oben":
        "[Betonüberdeckung:Sg] of the hoops, outside and at the top",
    "Am Steg der Stütze, vom Betrachter weg":
        "At the [Steg:sg] of the [Stütze:sg], away from the viewer",
    "Am Steg der Stütze, zum Betrachter hin":
        "At the [Steg:sg] of the [Stütze:sg], towards the viewer",
    "Am linken Flansch der Stütze": "At the left [Flansch:sg] of the [Stütze:sg]",
    "Am rechten Flansch der Stütze": "At the right [Flansch:sg] of the [Stütze:sg]",
    "Ansicht auf den Flansch der Stütze": "[Ansicht:Sg] of the [Flansch:sg] of the [Stütze:sg]",
    "Ansicht auf den Steg der Stütze": "[Ansicht:Sg] of the [Steg:sg] of the [Stütze:sg]",
    "Ausnützung durch N allein": "Utilisation by N alone",
    "Beiwert aus a, dem Anteil des Stegs an der Fläche":
        "Coefficient from a, the share of the [Steg:sg] in the area",
    "Biegewiderstand neben N": "[Biegewiderstand:Sg] alongside N",
    "Biegewiderstand um die schwache Achse": "[Biegewiderstand:Sg] about the weak [Achse:sg]",
    "Biegewiderstand um die starke Achse": "[Biegewiderstand:Sg] about the strong [Achse:sg]",
    "Bleche der Stütze": "[Blech:Pl] of the [Stütze:sg]",
    "Das Knicken der Stütze: hier zählen nur ihre Querschnitte am Knoten.":
        "The [Knicken:sg] of the [Stütze:sg]: only its [Querschnitt:pl] at the joint count here.",
    "Der Steg mit den Stegblechen im Schubfeld":
        "The [Steg:sg] with the [Stegblech:pl] in the [Schubfeld:sg]",
    (
        "Die Stütze endet hier, «{name}» rechnet aber mit einer, die über ihm weitergeht: dort "
        "«Stütze endet» wählen."):
        (
            "The [Stütze:sg] ends here, but “{name}” assumes one that continues above it: select "
            "“[Stütze:Sg] ends” there."),
    "Die Stütze von oben nach unten": "The [Stütze:sg] from top to bottom",
    (
        "Ein Träger ohne Moment drückt neben der Achse der Stütze auf sie: mit seiner Querkraft "
        "mal dem Abstand bis zu seinem Gelenk biegt er sie."):
        (
            "[Träger:A] without [Moment:sg] presses on the [Stütze:sg] beside its [Achse:sg]: it "
            "bends it with its [Querkraft:sg] times the distance to its [Gelenk:sg]."),
    (
        "Ein biegesteifer Träger gibt sein Moment als Kräftepaar in seinen Flanschen ab. Zwischen "
        "ihnen zählt nur der Schub im Steg; das Moment ist darüber und darunter geführt."):
        (
            "A rigidly connected [Träger:sg] passes on its [Moment:sg] as a couple in its "
            "[Flansch:pl]. Between them only the [Schub:sg] in the [Steg:sg] counts; the "
            "[Moment:sg] is checked above and below."),
    "Eine Stütze {stuetze} mit {n} {n:Anschluss|Anschlüssen}.":
        "[Stütze:A] {stuetze} with {n} {n:attachment|attachments}.",
    "Einwirkung gegen Widerstand der Stütze":
        "[Einwirkung:Sg] against [Widerstand:sg] of the [Stütze:sg]",
    (
        "Gleichgewicht von oben nach unten: F_i lotrecht nach oben, H_i waagrecht nach rechts, s_i"
        " ab der Achse der Stütze"):
        (
            "[Gleichgewicht:Sg] from top to bottom: F_i vertical upwards, H_i horizontal to the "
            "right, s_i from the [Achse:sg] of the [Stütze:sg]"),
    "Grösster Schub im Steg [kN]": "Largest [Schub:sg] in the [Steg:sg] [kN]",
    "Hinten": "Back",
    "Lochleibung im Steg der Stütze": "[Lochleibung:Sg] in the [Steg:sg] of the [Stütze:sg]",
    "M unten [kNm]": "M at the bottom [kNm]",
    "N oben [kN]": "N at the top [kN]",
    "N unten [kN]": "N at the bottom [kN]",
    "V unten [kN]": "V at the bottom [kN]",
    (
        "Mehrere Anschlüsse an derselben Stütze, von links, rechts, vorn und hinten: ihre Kräfte "
        "zusammen in der Stütze"):
        (
            "Several attachments on the same [Stütze:sg], from the left, right, front and back: "
            "their forces together in the [Stütze:sg]"),
    "N und M zusammen, linear": "N and M together, linear",
    (
        "N, V und M der Stütze gelten gleich über dem obersten Anschluss, und jeder Anschluss "
        "bringt die Kräfte seiner Kombination mit demselben Namen."):
        (
            "N, V and M of the [Stütze:sg] apply just above the topmost attachment, and each "
            "attachment brings the forces of its combination with the same name."),
    "Neben der Querkraft in den Flanschen": "Alongside the [Querkraft:sg] in the [Flansch:pl]",
    "Neben der Querkraft, im selben Verhältnis wie plastisch":
        "Alongside the [Querkraft:sg], in the same ratio as in the plastic case",
    "Neben der Querkraft: die Flansche ganz, der Steg nur zum Teil":
        "Alongside the [Querkraft:sg]: the [Flansch:pl] in full, the [Steg:sg] only in part",
    "Schub im Steg links und rechts neben dem kürzeren Blech":
        "[Schub:Sg] in the [Steg:sg] to the left and right of the shorter [Blech:sg]",
    "Schub in der Stütze": "[Schub:Sg] in the [Stütze:sg]",
    "Steg von beiden Seiten": "[Steg:Sg] from both sides",
    "Was an der Stütze sitzt": "What sits on the [Stütze:sg]",
    "Was der Steg der Stütze auf Schub trägt":
        "What the [Steg:sg] of the [Stütze:sg] carries in [Schub:sg]",
    "Was die Flansche der Stütze auf Schub tragen":
        "What the [Flansch:pl] of the [Stütze:sg] carry in [Schub:sg]",
    (
        "Was die Anschlüsse in die Stütze bringen: H waagrecht, F lotrecht nach oben, dazu das "
        "Moment um ihre Achse"):
        (
            "What the attachments bring into the [Stütze:sg]: H horizontal, F vertical upwards, "
            "plus the [Moment:sg] about its [Achse:sg]"),
    "Zweimal dieselbe": "The same one twice",
    "dasselbe wie in den Verbindungen, die an ihr sitzen, und derselbe Stahl":
        "the same as in the connections that sit on it, and the same steel",
    (
        "den Anfang der Stütze über dem Knoten wählen, von unten nach oben gezeichnet: dann "
        "stimmen die Vorzeichen"):
        (
            "select the start of the [Stütze:sg] above the joint, drawn from bottom to top: then "
            "the signs are right"),
    (
        "die Kräfte der Anschlüsse kommen aus ihrer Kombination mit demselben Namen. Aus einem "
        "Balkensystem zählt der Name, den sie dort hat"):
        (
            "the forces of the attachments come from their combination with the same name. From "
            "[Balkensystem:a], the name it has there counts"),
    "geht: etwa derselbe Träger links und rechts":
        "is possible: for instance the same [Träger:sg] on the left and right",
    "je Kombination, was in der Stütze gleich über dem obersten Anschluss wirkt":
        "for each combination, what acts in the [Stütze:sg] just above the topmost attachment",
    "mit Zug am rechten Flansch positiv": "positive with tension in the right [Flansch:sg]",
    "nach rechts positiv": "positive to the right",
    (
        "wie in der Ansicht auf den Steg der Stütze: links und rechts sind ihre Flansche, vorn und"
        " hinten ihr Steg"):
        (
            "as in the [Ansicht:sg] of the [Steg:sg] of the [Stütze:sg]: left and right are its "
            "[Flansch:pl], front and back its [Steg:sg]"),
    (
        "wo die Achse des Trägers sitzt, bei einer Strebe ihre Systemlinie an der Stütze. Null "
        "ist, wo man will"):
        (
            "where the [Achse:sg] of the [Träger:sg] sits, for a brace its [Systemlinie:sg] at the"
            " [Stütze:sg]. Zero is wherever you like"),
    "z = {z:.0f} mm, gleich darunter": "z = {z:.0f} mm, just below",
    "z = {z:.0f} mm, gleich darüber": "z = {z:.0f} mm, just above",
    "z = {z:.0f} mm, im Schubfeld": "z = {z:.0f} mm, in the [Schubfeld:sg]",
    "{einer} und {anderer}": "{einer} and {anderer}",
    "{name}, am Steg": "{name}, at the [Steg:sg]",
    "{name}: was der Steg von beiden Seiten bekommt":
        "{name}: what the [Steg:sg] receives from both sides",
    (
        "«{einer}» und «{anderer}» sitzen am selben Stück Steg, aber nicht mit denselben "
        "Schrauben. Was der Steg dann von beiden Seiten trägt, ist nicht geprüft."):
        (
            "“{einer}” and “{anderer}” sit on the same piece of [Steg:sg], but not with the same "
            "[Schraube:pl]. What the [Steg:sg] then carries from both sides is not checked."),
    (
        "«{einer}» und «{anderer}» überdecken sich auf derselben Seite: sie brauchen mindestens "
        "{um:.0f} mm mehr Abstand in der Höhe."):
        (
            "“{einer}” and “{anderer}” overlap on the same side: they need at least {um:.0f} mm "
            "more distance in height."),
    "«{name}» ist ein Anschluss am Flansch der Stütze: er sitzt links oder rechts.":
        "“{name}” attaches to the [Flansch:sg] of the [Stütze:sg]: it sits on the left or right.",
    "«{name}» ist ein Anschluss am Steg der Stütze: er sitzt vorn oder hinten.":
        "“{name}” attaches to the [Steg:sg] of the [Stütze:sg]: it sits at the front or back.",
    "über dem Knoten ist dann nichts, und die Kombinationen sind die der Anschlüsse":
        (
            "there is then nothing above the joint, and the combinations are those of the "
            "attachments"),
    "Die Anschlüsse selbst: jeder weist sich bei sich nach.":
        "The attachments themselves: each is checked at its own connection.",
    (
        "Die Kräfte eines Trägers gelten an der Fläche der Stütze. Ein Balkensystem nennt sie in "
        "ihrer Achse: das Moment in der Stütze weicht dann um die Querkraft mal diesen Abstand vom"
        " System ab."):
        (
            "The forces of [Träger:a] apply at the face of the [Stütze:sg]. [Balkensystem:A] gives"
            " them on its [Achse:sg]: the [Moment:sg] in the [Stütze:sg] then differs from the "
            "system by the [Querkraft:sg] times this distance."),
    (
        "Die Stütze ist hier Klasse 4: ihr Blech beult, bevor es fliesst. Das rechnet die App "
        "«Querschnittsanalyse», dieser Nachweis nicht."):
        (
            "The [Stütze:sg] is class 4 here: its [Blech:sg] buckles before it yields. The app "
            "“[Querschnittsanalyse:Sg]” covers that, this [Nachweis:sg] does not."),
    "Massgebend ist der Schnitt {ort}.": "The cut at {ort} governs.",
    "{name}: was eine Schraube von beiden Seiten auf den Steg drückt":
        "{name}: what [Schraube:a] presses on the [Steg:sg] from both sides",
    "Am Rohr: {hinweis}": "At the [Rohr:sg]: {hinweis}",
    "Block im Knotenblech": "Block in the [Knotenblech:sg]",
    "Breite des Schlitzes im Rohr": "Width of the slot in the [Rohr:sg]",
    "Breite, die im Knotenblech am Anfang des Rohrs trägt":
        "Width that carries in the [Knotenblech:sg] at the start of the [Rohr:sg]",
    "Das Rohr kommt der Naht des Blechs zu nah: g muss mindestens {ab:.0f} mm sein.":
        (
            "The [Rohr:sg] comes too close to the [Naht:sg] of the [Blech:sg]: g must be at least "
            "{ab:.0f} mm."),
    "Das volle Rohr fliesst": "The full [Rohr:sg] yields",
    "Der Block zwischen den Nähten.": "The block between the [Naht:pl].",
    "Der Schlitz ist mehr als halb so breit wie das Rohr.":
        "The slot is more than half as wide as the [Rohr:sg].",
    "Dicke der Kehlnähte am Rohr": "Throat thickness of the [Kehlnaht:pl] at the [Rohr:sg]",
    (
        "Die Nähte sind kürzer, als das Rohr in der Ebene des Blechs breit ist, {ab:.0f} mm: für "
        "das Ende des Schlitzes gibt es dann keinen Beiwert. Längere Nähte helfen."):
        (
            "The [Naht:pl] are shorter than the width of the [Rohr:sg] in the plane of the "
            "[Blech:sg], {ab:.0f} mm: there is then no coefficient for the end of the slot. Longer"
            " [Naht:pl] help."),
    "Die kürzere|seite": "The shorter",
    "Die längere Seite liegt in der Ebene des Blechs: die Nähte liegen weiter auseinander":
        "The longer side lies in the plane of the [Blech:sg]: the [Naht:pl] are further apart",
    "Die längere|seite": "The longer",
    "Druck am Ende des Schlitzes": "Compression at the end of the slot",
    (
        "Eine Strebe aus einem Rohr, am Ende geschlitzt und mit vier Nähten an ein Blech "
        "geschweisst: für Zug und Druck"):
        (
            "A brace made of [Rohr:a], slotted at its end and welded to [Blech:a] with four "
            "[Naht:pl]: for tension and compression"),
    "Etwas mehr als die Dicke des Blechs": "Slightly more than the thickness of the [Blech:sg]",
    "Fläche des Rohrs ohne die beiden Schlitze": "Area of the [Rohr:sg] without the two slots",
    (
        "Im Knotenblech breitet sich die Kraft vom Ende des Blechs bis zum Anfang des Rohrs unter "
        "30° aus, höchstens bis zum näheren Rand; c ist der Abstand bis dorthin."):
        (
            "In the [Knotenblech:sg], the force spreads at 30° from the end of the [Blech:sg] to "
            "the start of the [Rohr:sg], at most to the nearer [Rand:sg]; c is the distance to it."),
    "In allen vier Nähten gleich.": "The same in all four [Naht:pl].",
    "Je Naht, auf ihrer ganzen Länge gleich": "Per [Naht:sg], uniform along its whole length",
    "Kehlnaht am Rohr": "[Kehlnaht:Sg] at the [Rohr:sg]",
    "Länge der Nähte": "Length of the [Naht:pl]",
    "Länge jeder der vier Nähte am Rohr": "Length of each of the four [Naht:pl] at the [Rohr:sg]",
    "Mindestens so lang, wie das Rohr in der Ebene des Blechs breit ist":
        "At least as long as the [Rohr:sg] is wide in the plane of the [Blech:sg]",
    "Nähte am Rohr": "[Naht:Pl] at the [Rohr:sg]",
    "Rechteckrohre warm- oder kaltgefertigt, oder Rundrohre":
        "rectangular [Rohr:pl], hot-finished or cold-formed, or round [Rohr:pl]",
    "Rohr am Schlitz": "[Rohr:Sg] at the slot",
    "Schlitz und Nähte": "Slot and [Naht:pl]",
    "Schub in der Wand des Rohrs neben den vier Nähten":
        "[Schub:Sg] in the [Wand:sg] of the [Rohr:sg] beside the four [Naht:pl]",
    "Schubverzug: ab {ab:.0f} mm Naht trägt ein Rundrohr am Schlitz voll":
        (
            "[Schub:Sg] lag: from {ab:.0f} mm of [Naht:sg], a round [Rohr:sg] carries fully at the"
            " slot"),
    "Schubverzug: welcher Teil des Rohrs am Ende des Schlitzes trägt":
        "[Schub:Sg] lag: which part of the [Rohr:sg] carries at the end of the slot",
    "Seite am Blech": "Side at the [Blech:sg]",
    "Unter Druck reisst nichts aus.": "In compression nothing tears out.",
    "Von der Mitte des Blechs zum Schwerpunkt des halben Rohrs":
        "From the middle of the [Blech:sg] to the [Schwerpunkt:sg] of half the [Rohr:sg]",
    "Zug am Ende des Schlitzes": "Tension at the end of the slot",
    "Zug gegen Widerstand des Blocks": "Tension against [Widerstand:sg] of the block",
    "Zug quer zwischen den Nähten, Schub längs neben ihnen":
        "Tension across, between the [Naht:pl], [Schub:sg] along them",
    "am Ende des Schlitzes": "at the end of the slot",
    "das volle Rohr": "the full [Rohr:sg]",
    "die Nähte zwischen Rohr und Blech, zwei auf jeder Seite":
        "the [Naht:pl] between [Rohr:sg] and [Blech:sg], two on each side",
    "die Wand des Rohrs neben den Nähten": "the [Wand:sg] of the [Rohr:sg] beside the [Naht:pl]",
    "im Streifen am Anfang des Rohrs": "in the strip at the start of the [Rohr:sg]",
    (
        "nur bei ungleichen Seiten: welche in der Ebene des Blechs liegt. So weit liegen die Nähte"
        " auseinander"):
        (
            "only for unequal sides: which one lies in the plane of the [Blech:sg]. That is how "
            "far apart the [Naht:pl] are"),
    (
        "so lang ist jede der vier Nähte. Kurze Nähte schwächen auch das Rohr: seine Wände neben "
        "dem Blech müssen dann allein tragen"):
        (
            "the length of each of the four [Naht:pl]. Short [Naht:pl] also weaken the [Rohr:sg]: "
            "its [Wand:pl] next to the [Blech:sg] must then carry alone"),
    (
        "{rohr} mit einem Schlitz über einem Knotenblech von {t:.0f} mm, mit vier Kehlnähten von "
        "je {l:.0f} mm."):
        (
            "{rohr} with a slot over [Knotenblech:a] of {t:.0f} mm, with four [Kehlnaht:pl] of "
            "{l:.0f} mm each."),
    (
        "Das Blech steht neben dem Rohr zu wenig vor: von der Achse des Stabs zu seinem Rand sind "
        "es {ist:.0f} mm, mit der Naht braucht es {ab:.0f} mm."):
        (
            "The [Blech:sg] extends too little beside the [Rohr:sg]: it is {ist:.0f} mm from the "
            "[Achse:sg] of the [Stab:sg] to its [Rand:sg]; with the [Naht:sg], {ab:.0f} mm are "
            "needed."),
    "Die kürzere Seite liegt in der Ebene des Blechs: das Rohr steht weiter vor":
        "The shorter side lies in the plane of the [Blech:sg]: the [Rohr:sg] stands out further",
    "Schnitt längs, von oben": "[Schnitt:Sg] lengthwise, from above",
    (
        "der Schlitz, 1 bis 2 mm breiter als das Blech. Um ihn ist das Rohr am Ende der Nähte "
        "schwächer"):
        (
            "the slot, 1 to 2 mm wider than the [Blech:sg]. It makes the [Rohr:sg] weaker at the "
            "end of the [Naht:pl]"),
    "Biegung des Stegs": "[Biegung:Sg] of the [Steg:sg]",
    "Dasselbe, wenn von beiden Seiten gleich viel drückt":
        "The same, when both sides press equally",
    "Der Steg zwischen den Flanschen": "The [Steg:sg] between the [Flansch:pl]",
    "Der gemeinsame Teil drückt von beiden Seiten, der Rest von einer":
        "The common part presses from both sides, the rest from one",
    "Der grösste Druck, als wäre er auf der ganzen Länge so gross; H zieht positiv":
        (
            "The largest compression, as if it were that large over the whole length; H is "
            "positive when it pulls"),
    "Die kürzere der beiden Längen, auf denen gedrückt wird":
        "The shorter of the two lengths being pressed on",
    "Druck gegen das Ausweichen des Stegs": "Compression against buckling of the [Steg:sg]",
    "Druck von beiden Seiten": "Compression from both sides",
    "Enden des Blechs, hinter denen der Steg weitergeht, bis die Fliesslinien schliessen":
        "Ends of the [Blech:sg] beyond which the [Steg:sg] continues until the yield lines close",
    "Fliesslinien um das Blech, an den Flanschen gelenkig":
        "Yield lines around the [Blech:sg], hinged at the [Flansch:pl]",
    "Länge, auf der der Steg trägt": "Length over which the [Steg:sg] carries",
    "Längs zum Flansch": "Along the [Flansch:sg]",
    "Quer zum Flansch, am stärker belasteten Ende":
        "Across the [Flansch:sg], at the more heavily loaded end",
    (
        "So weit trägt der Steg über das Blech hinaus mit: 5 · t_f, höchstens bis zum Ende der "
        "Stütze und bis zur halben Lücke zum nächsten Anschluss"):
        (
            "How far the [Steg:sg] helps beyond the [Blech:sg]: 5 · t_f, at most to the end of the"
            " [Stütze:sg] and to half the gap to the next attachment"),
    "Steg hinter einem Blech": "[Steg:Sg] behind [Blech:a]",
    "Vom Blech bis zum Flansch": "From the [Blech:sg] to the [Flansch:sg]",
    "Was quer am Steg zieht, das Moment als gleich grosse Kraft auf der ganzen Länge":
        (
            "What pulls across the [Steg:sg], the [Moment:sg] as a uniform force over the whole "
            "length"),
    "Wie ein geschraubter Anschluss den Flansch oder den Steg der Stütze örtlich biegt.":
        (
            "How a bolted attachment locally bends the [Flansch:sg] or the [Steg:sg] of the "
            "[Stütze:sg]."),
    "Zug am Steg gegen seine Biegung": "Pull on the [Steg:sg] against its [Biegung:sg]",
    "{name}, Ausweichen": "{name}, buckling",
    "{name}, Fliessen": "{name}, yielding",
    "{name}, z = {z:.0f} mm": "{name}, z = {z:.0f} mm",
    "Blech am Steg": "[Blech:Sg] on the [Steg:sg]",
    "biegt ihn zwischen den Flanschen: eine Strebe gehört darum an den Flansch, wo es geht":
        (
            "bends it between the [Flansch:pl]: a brace therefore belongs on the [Flansch:sg] "
            "where possible"),
    (
        "Der Steg der Stütze ist weich und dreht mit: die Querkraft eines Fahnenblechs biegt ihn "
        "nicht. Ihr Moment tragen seine Schrauben, dafür liegt sein Gelenk «An der Naht» oder ist "
        "«Beides»."):
        (
            "The [Steg:sg] of the [Stütze:sg] is soft and turns along: the [Querkraft:sg] of "
            "[Fahnenblech:a] does not bend it. Its [Moment:sg] is carried by the [Schraube:pl], so"
            " the [Gelenk:sg] there must be “At the [Naht:sg]” or “Both”."),
    "Druckspannung der Stütze in diesem Flansch, bezogen auf f_yd":
        "Compressive [Spannung:sg] of the [Stütze:sg] in this [Flansch:sg], relative to f_yd",
    "Fliessmoment des Stegs je Länge, neben der Längsspannung":
        "Yield [Moment:sg] of the [Steg:sg] per length, alongside the longitudinal [Spannung:sg]",
    "Längsspannung der Stütze an dieser Stelle, bezogen auf f_yd":
        "Longitudinal [Spannung:sg] of the [Stütze:sg] at this point, relative to f_yd",
    (
        "Verbindungen aus diesem Projekt: Fahnenblech, kurze Stirnplatte, Winkelanschluss, Stab "
        "oder Rohr an Knotenblech oder Rahmenknoten. Jede weist sich bei sich nach"):
        (
            "Connections from this [Projekt:sg]: [Fahnenblech:sg], short [Stirnplatte:sg], angle "
            "cleats, [Stab:sg] or [Rohr:sg] on [Knotenblech:a] or [Rahmenknoten:sg]. Each is "
            "checked on its own"),
    "Bezogene Schlankheit des Blechs quer zu seiner Ebene":
        "Relative [Schlankheit:sg] of the [Blech:sg] perpendicular to its plane",
    "Das Blech ist nicht gedrückt.": "The [Blech:sg] is not in compression.",
    (
        "Der Stab liegt nur auf einer Seite des Blechs und biegt es unter Druck quer – das ist "
        "hier nicht geprüft. Mit einem Stab auf beiden Seiten geht der Nachweis."):
        (
            "The [Stab:sg] lies on one side of the [Blech:sg] only and bends it out of plane in "
            "compression – this is not checked here. With [Stab:a] on both sides the [Nachweis:sg]"
            " works."),
    "Druckspannung im Streifen am Anfang des Stabs":
        "Compressive [Spannung:sg] in the strip at the start of the [Stab:sg]",
    "Druckspannung, bei der es knickt": "Compressive [Spannung:sg] at which it buckles",
    "Freies Blech zwischen der Naht und dem Stab, in seiner Achse":
        "Free [Blech:sg] between the [Naht:sg] and the [Stab:sg], along its [Achse:sg]",
    "Knicken des Knotenblechs": "[Knicken:Sg] of the [Knotenblech:sg]",
    "Knicklänge: das Ende des Stabs kann quer ausweichen":
        "[Knicklänge:Sg]: the end of the [Stab:sg] can move sideways",
    (
        "die Normalkraft, Zug ist positiv. Unter Druck knickt vielleicht das Blech vor dem Stab: "
        "das ist gerechnet, wo der Stab es beidseits fasst. Das Knicken des Stabs prüft die App "
        "nicht"):
        (
            "the [Normalkraft:sg], tension is positive. In compression the [Blech:sg] may buckle "
            "before the [Stab:sg]: this is computed where the [Stab:sg] holds it on both sides. "
            "The app does not check [Knicken:sg] of the [Stab:sg]"),
    (
        "Alles geht durch die Stütze: ein Knotenblech, das auch an der Fussplatte angeschweisst "
        "ist, gibt ihr hier nichts direkt ab."):
        (
            "Everything passes through the [Stütze:sg]: [Knotenblech:a] that is also welded to the"
            " [Fussplatte:sg] passes nothing on to it directly here."),
    "Aus dem Stahlknoten kommt keine Kombination.": "No combination comes from the steel joint.",
    (
        "Aus dem Stahlknoten «{system}»: je Kombination, was unter seinem untersten Anschluss in "
        "der Stütze bleibt, bis zur Unterkante der Fussplatte. Jede ist eine Kombination dieses "
        "Fusses."):
        (
            "From the steel joint “{system}”: for each combination, what remains in the "
            "[Stütze:sg] below its lowest attachment, down to the underside of the "
            "[Fussplatte:sg]. Each is a combination of this base."),
    "Kräfte aus dem Stahlknoten": "Forces from the steel joint",
    (
        "Streben oder Träger gleich über der Fussplatte: der Stahlknoten zählt sie zusammen, und "
        "der Fuss bekommt, was in der Stütze bleibt"):
        (
            "braces or [Träger:pl] just above the [Fussplatte:sg]: the steel joint adds them up, "
            "and the base gets what remains in the [Stütze:sg]"),
    (
        "Zwischen dem untersten Anschluss und der Fussplatte wirkt nichts: N und V bleiben gleich,"
        " M ändert sich um V mal die Höhe. Ob die Stütze dort dieses Moment trägt, prüft der Fuss "
        "nicht."):
        (
            "Nothing acts between the lowest attachment and the [Fussplatte:sg]: N and V stay the "
            "same, M changes by V times the height. Whether the [Stütze:sg] carries this "
            "[Moment:sg] there is not checked by the base."),
    "dasselbe Profil und derselbe Stahl wie im Knoten":
        "the same [Profil:sg] and the same steel as in the [Knoten:sg]",
    (
        "die Querkraft unter dem Knoten gibt bis zur Fussplatte ein Moment: je höher er sitzt, "
        "desto grösser"):
        (
            "the [Querkraft:sg] below the [Knoten:sg] gives [Moment:a] down to the "
            "[Fussplatte:sg]: the higher it sits, the larger"),
    "jede Kombination des Knotens gilt auch hier, unter demselben Namen":
        "every combination of the [Knoten:sg] also applies here, under the same name",
    (
        "wo die Unterkante der Fussplatte liegt, im selben Mass wie die Höhen im Knoten. Tiefer "
        "als alles, was dort sitzt, und die Dicke der Platte dazu"):
        (
            "where the underside of the [Fussplatte:sg] lies, measured like the heights in the "
            "[Knoten:sg]. Lower than everything that sits there, plus the thickness of the "
            "[Fussplatte:sg]"),
    "Abscheren und Zug zusammen": "Shearing and tension together",
    "Am Ende des Stabs gilt ein Teil: halb am Rand, ganz ab seiner halben Höhe":
        (
            "At the end of the [Stab:sg] a part applies: half at the [Rand:sg], all of it from "
            "half its height on"),
    "Am Loch gilt der kleinere Wert": "At the hole the smaller value applies",
    "An der am stärksten beanspruchten Stelle: x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm":
        "At the most highly loaded place: x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm",
    "Beide Richtungen zusammen, quadratisch": "Both directions together, squared",
    "Berühren": "Touching",
    "Blech {b:.0f} × {t:.0f} mm": "[Blech:Sg] {b:.0f} × {t:.0f} mm",
    "Das Kippen hoher, schlanker Bleche unter Biegung.":
        "The [Kippen:sg] of deep, slender [Blech:pl] in [Biegung:sg].",
    "Das Knicken und Kippen der Stäbe: hier zählen nur ihre Querschnitte am Knoten.":
        (
            "The [Knicken:sg] and [Kippen:sg] of the [Stab:pl]: here only their [Querschnitt:pl] "
            "at the joint count."),
    "Das andere Ende": "The other end",
    "Der Streifen ohne seine Löcher": "The strip without its holes",
    "Der grösste Druck an seinem Rand, als stünde das ganze Blech unter ihm":
        "The largest compression at its [Rand:sg], as if the whole [Blech:sg] were under it",
    "Der grösste Druck, als wäre er auf der ganzen Länge so gross":
        "The largest compression, as if it were that large over the whole length",
    "Der volle Streifen": "The full strip",
    "Die Kraft greift neben der Ebene des Blechs an und biegt es quer":
        "The force acts beside the plane of the [Blech:sg] and bends it sideways",
    "Die Schrauben stehen {ist:.0f} mm auseinander; {groesse} braucht mindestens {soll:.0f} mm.":
        "The [Schraube:pl] are {ist:.0f} mm apart; {groesse} needs at least {soll:.0f} mm.",
    "Die Teile: x nach rechts, y vom Betrachter weg, z nach oben":
        "The parts: x to the right, y away from the viewer, z upwards",
    "Druck und Biegung zusammen, mit ω = 1": "Compression and [Biegung:sg] together, with ω = 1",
    "Druckspannung im Streifen": "Compression per area in the strip",
    "Durch Steg oder Blech": "Through [Steg:sg] or [Blech:sg]",
    "Durch einen Flansch": "Through [Flansch:a]",
    "Ein I-Profil oder ein Rechteckrohr aus der Tabelle":
        "An I [Profil:sg] or a rectangular hollow one from the table",
    "Ein rechteckiges Blech": "A rectangular [Blech:sg]",
    "Eindeutig": "Unique",
    "Elastisches Widerstandsmoment, in der Ebene des Stegs oder Blechs":
        "Elastic [Widerstandsmoment:sg], in the plane of the [Steg:sg] or [Blech:sg]",
    "Elastisches Widerstandsmoment, quer dazu":
        "Elastic [Widerstandsmoment:sg], perpendicular to it",
    "Enden des Blechs, hinter denen die Wand weitergeht, bis die Fliesslinien schliessen":
        "Ends of the [Blech:sg] beyond which the side continues until the yield lines close",
    "Flansch": "[Flansch:Sg]",
    "Fliesslinien um das Blech, an den Rändern der Wand gelenkig":
        "Yield lines around the [Blech:sg], hinged at the [Rand:pl] of the side",
    "Fliessmoment der Wand je Länge, neben der Längsspannung":
        "Yield [Moment:sg] of the side per length, besides the longitudinal force in it",
    "Gleichgewicht": "[Gleichgewicht:Sg]",
    "In der Höhe des Profils": "In the depth of the [Profil:sg]",
    "In der Längsrichtung des Schraubenbilds": "Along the [Schraubenbild:sg]",
    "In ihrer Achse": "Along its [Achse:sg]",
    (
        "In «{teil}» sind die Schrauben {ist:.0f} mm vom Rand; {groesse} braucht mindestens "
        "{soll:.0f} mm."):
        (
            "In “{teil}” the [Schraube:pl] are {ist:.0f} mm from the [Rand:sg]; {groesse} needs at"
            " least {soll:.0f} mm."),
    "Je Länge, elastisch: r ab der Mitte, alle Nähte gleich steif":
        "Per length, elastic: r from the centre, all [Naht:pl] equally stiff",
    "Je Schraube, elastisch: r ab der Mitte, alle Schrauben gleich steif":
        "Per [Schraube:sg], elastic: r from the centre, all [Schraube:pl] equally stiff",
    "Kehlnaht {a:.0f} mm, zusammen {l:.0f} mm lang":
        "[Kehlnaht:Sg] {a:.0f} mm, {l:.0f} mm long in all",
    "Kehlnähte an den Kanten eines Teils": "[Kehlnaht:Pl] at the [Kante:pl] of a part",
    "Knicken der Bleche": "[Knicken:Sg] of the [Blech:pl]",
    "Knicklänge: das eine Ende kann quer ausweichen": "[Knicklänge:Sg]: one end can move sideways",
    "Kraft gegen Widerstand der Naht": "Force against [Widerstand:sg] of the [Naht:sg]",
    "Kraft gegen Widerstand der Wand": "Force against [Widerstand:sg] of the side",
    "Kraft quer zur Wand gegen ihre Biegung":
        "Force perpendicular to the side against its [Biegung:sg]",
    "Kritische Spannung": "Critical [Spannung:sg]",
    "Lochleibung gegen ihren Widerstand": "[Lochleibung:Sg] against its [Widerstand:sg]",
    "Länge aller Nähte dieser Fuge": "Length of all [Naht:pl] of this fastening",
    "Längs, an der oberen Kante eines Blechs": "Along, at the upper [Kante:sg] of [Blech:a]",
    "Längs, an der unteren Kante eines Blechs": "Along, at the lower [Kante:sg] of [Blech:a]",
    "Längsspannung des Stabs an dieser Stelle, bezogen auf f_yd":
        "Longitudinal [Spannung:sg] of the [Stab:sg] at this place, relative to f_yd",
    "Längsspannung, alles zusammen": "Longitudinal [Spannung:sg], all together",
    "Moment um die Kante des Blechs, ohne das aus dem Versatz gezogener Bleche":
        (
            "[Moment:Sg] about the [Kante:sg] of the [Blech:sg], without the one from the offset "
            "of [Blech:pl] in tension"),
    "Moment, das am einen Ende des Blechs zieht und am andern drückt":
        "[Moment:Sg] that pulls at one end of the [Blech:sg] and pushes at the other",
    "Moment, das den Steg oder das Blech in seiner Ebene biegt":
        "[Moment:Sg] that bends the [Steg:sg] or the [Blech:sg] in its plane",
    "Moment, das den Teil verdreht": "[Moment:Sg] that twists the part",
    "Moment, das ihn quer dazu biegt": "[Moment:Sg] that bends it perpendicular to that",
    "Naht": "[Naht:Sg]",
    (
        "Ob sich Teile durchdringen, und ob man die Schrauben anziehen und die Nähte schweissen "
        "kann."):
        (
            "Whether parts run into each other, and whether the [Schraube:pl] can be tightened and"
            " the [Naht:pl] welded."),
    "Ohne das Moment aus dem Versatz der Bleche: sie werden gezogen und richten sich auf.":
        (
            "Without the [Moment:sg] from the offset of the [Blech:pl]: they are pulled and "
            "straighten."),
    "Quer dazu": "Perpendicular to it",
    (
        "Quer zum Flansch, am stärker belasteten Ende; ein Moment um die Kante biegt den Steg "
        "plastisch"):
        (
            "Perpendicular to the [Flansch:sg], at the more heavily loaded end; a [Moment:sg] "
            "about the [Kante:sg] bends the [Steg:sg] plastically"),
    "Quer zum Steg eines Profils oder zur Fläche eines Blechs":
        "Perpendicular to the [Steg:sg] of [Profil:a] or to the face of [Blech:a]",
    (
        "Quer zur Achse der am stärksten belasteten Schraube: x = {x:.0f}, y = {y:.0f}, z = "
        "{z:.0f} mm"):
        (
            "Perpendicular to the [Achse:sg] of the most heavily loaded [Schraube:sg]: x = "
            "{x:.0f}, y = {y:.0f}, z = {z:.0f} mm"),
    "Querkraft längs des Stegs oder Blechs": "[Querkraft:Sg] along the [Steg:sg] or [Blech:sg]",
    "Querkraft quer zum Steg oder Blech":
        "[Querkraft:Sg] perpendicular to the [Steg:sg] or [Blech:sg]",
    "Rings um das Ende, an dem sein Punkt x, y, z liegt":
        "Around the end where its point x, y, z lies",
    "Rings um das andere Ende": "Around the other end",
    "Riss und Fliessen neben den Fugen": "Tearing and yielding next to the fastenings",
    "Schnitte der Teile": "Cuts through the parts",
    "Schrauben an «{teil}»: eine liegt neben seiner Wand.":
        "[Schraube:Pl] on “{teil}”: one lies beside its side.",
    "Schrauben an «{teil}»: eine trifft «{an}» nicht, oder schräg.":
        "[Schraube:Pl] on “{teil}”: one misses “{an}”, or meets it at a slant.",
    "Schrauben an «{teil}»: nicht alle gehen durch dieselben Wände.":
        "[Schraube:Pl] on “{teil}”: not all of them go through the same sides.",
    "Schrauben an «{teil}»: «{an}» liegt dort nicht an, sondern {luft:.1f} mm daneben.":
        "[Schraube:Pl] on “{teil}”: “{an}” does not touch there but lies {luft:.1f} mm away.",
    "Schrauben durch beide Teile": "[Schraube:Pl] through both parts",
    "Abscheren gegen Scherwiderstand": "Shearing against the [Widerstand:sg] to it",
    "Beiwert für die Längsspannung im Stab":
        "Factor for the longitudinal [Spannung:sg] in the [Stab:sg]",
    (
        "Der Block, der gegen den Rand hin ausreisst: gezogen zwischen den {n} "
        "{n:Schraube|Schrauben} einer Reihe, geschert auf beiden Seiten"):
        (
            "The block that tears out towards the [Rand:sg]: pulled between the {n} "
            "{n:[Schraube:sg]|[Schraube:pl]} of a row, sheared off on both sides"),
    "Schub in der Wand auf beiden Seiten der Naht":
        "[Schub:Sg] in the side on both sides of the [Naht:sg]",
    "Schubfläche des Stegs oder Blechs": "[Schub:Sg] area of the [Steg:sg] or [Blech:sg]",
    "Schubfläche quer zum Steg oder Blech":
        "[Schub:Sg] area perpendicular to the [Steg:sg] or [Blech:sg]",
    "Schubspannung, alles zusammen": "[Schubspannung:Sg], all together",
    "So breit ist die Wand zwischen dem, was sie hält":
        "This is how wide the side is between what holds it",
    "So weit trägt der Steg über das Blech hinaus mit: 5 · t_f, höchstens bis zum Ende des Stabs":
        (
            "This is how far the [Steg:sg] helps beyond the [Blech:sg]: 5 · t_f, at most to the "
            "end of the [Stab:sg]"),
    "Streifen, auf den sich die Kraft unter 30° ausbreitet":
        "Strip onto which the force spreads at 30°",
    (
        "Streifen, auf den sich die Kraft unter 30° ausbreitet: {w:.0f} mm breit am Anfang, über "
        "{l:.0f} mm, höchstens so breit wie die Wand"):
        (
            "Strip onto which the force spreads at 30°: {w:.0f} mm wide at the start, over {l:.0f}"
            " mm, at most as wide as the side"),
    (
        "Stäbe und Bleche selbst im Raum hinlegen und mit Nähten und Schrauben verbinden: für "
        "Knoten, die es hier nicht fertig gibt"):
        (
            "Place [Stab:pl] and [Blech:pl] in space yourself and connect them with [Naht:pl] and "
            "[Schraube:pl]: for joints that are not available ready-made here"),
    (
        "Teile, die verbunden sind, liegen aneinander. Ein Blech von 12 mm neben einem von 10 mm "
        "steht darum 11 mm daneben"):
        (
            "Parts that are connected touch each other. A [Blech:sg] of 12 mm next to one of 10 mm"
            " is therefore 11 mm to the side"),
    "Um die Achse": "About the [Achse:sg]",
    "Vom Blech bis dorthin, als stünde es in der Mitte":
        "From the [Blech:sg] to there, as if it stood in the middle",
    "Wand hinter einem Blech": "Side behind [Blech:a]",
    "Wand|stahlbau": "Side",
    "Was an den Enden wirkt, in den Achsen des Teils, x ab seinem Anfang":
        "What acts at the ends, in the [Achse:pl] of the part, x from its start",
    "Was die Fuge in dieser Richtung auf die Wand gibt":
        "What the fastening puts on the side in this direction",
    "Was die Fuge überträgt, in ihrer Mitte x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm":
        "What the fastening transfers, at its centre x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm",
    "Was die Schraube bei x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm auf den Rand des Lochs drückt":
        (
            "What the [Schraube:sg] at x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm presses onto the "
            "[Rand:sg] of the hole"),
    (
        "Was durch einen Schnitt geht, sagt das Gleichgewicht der losen Seite: jede Fuge greift an"
        " ihren Teilen in einem Punkt an, in ihrer Mitte."):
        (
            "What passes through a cut follows from the [Gleichgewicht:sg] of the free side: every"
            " fastening acts on its parts at one point, its centre."),
    "Was quer an der Wand zieht oder drückt, die Momente als gleich grosse Kräfte":
        "What pulls or pushes sideways on the side, the [Moment:pl] as equivalent forces",
    "Was sie verbindet, und ob das Gleichgewicht allein die Kraft darin sagt":
        "What connects them, and whether [Gleichgewicht:sg] alone gives the force in it",
    "Weitere Kräfte": "Further forces",
    "Widerstand gegen Verdrehen: Moment durch Schubspannung":
        "[Widerstand:Sg] to twisting: [Moment:sg] divided by [Schubspannung:sg]",
    "Wie sehr jede Stelle ausgenützt ist": "How far each place is utilised",
    "Wie sehr sich der Knoten verformt und dreht.": "How much the joint deforms and rotates.",
    "Wie ungleich eine Kraft in einem Teil steht, das nur an seinen Rändern geschweisst ist.":
        "How unevenly a force is spread in a part that is welded only along its [Rand:pl].",
    "Wo sein Punkt x, y, z liegt": "Where its point x, y, z lies",
    "Womit": "With what",
    "Woraus": "Made of what",
    "Zeigt nach x, y, z": "Points towards x, y, z",
    "Zugwiderstand einer Schraube": "Tensile [Widerstand:sg] of [Schraube:a]",
    "Zusammen, unabhängig von der Richtung": "Together, regardless of direction",
    "Zwei Wege": "Two paths",
    "an den übrigen Enden, je zu einer Kombination":
        "at the remaining ends, each belonging to one combination",
    "die Querkraft in der Höhe des Querschnitts, nach unten positiv":
        "the [Querkraft:sg] in the depth of the [Querschnitt:sg], positive downwards",
    "ein Ende, meist das untere der Stütze. Es nimmt alles auf, was an den anderen wirkt":
        (
            "one end, usually the lower one of the [Stütze:sg]. It takes everything that acts at "
            "the others"),
    (
        "ein Stab oder ein Blech, gerade, mit einem Anfang und einem Ende. Ein Stab reicht nur so "
        "weit, wie er im Bild zu sehen sein soll"):
        (
            "[Stab:a] or [Blech:a], straight, with a start and an end. [Stab:A] only reaches as "
            "far as it should be seen in the picture"),
    (
        "gehen durch beide Teile. Ihr Bild misst sich am ersten: x ab seinem Anfang, e neben "
        "seiner Achse"):
        (
            "go through both parts. Their pattern is measured on the first: x from its start, e "
            "beside its [Achse:sg]"),
    (
        "hängt ein Teil doppelt, sagt das Gleichgewicht allein nicht, wie viel wo durchgeht. Diese"
        " Fugen bleiben offen"):
        (
            "if a part is held twice, [Gleichgewicht:sg] alone does not say how much goes where. "
            "These fastenings remain open"),
    "ihre V, N und M wirken am gewählten Ende": "their V, N and M act at the chosen end",
    "in den Achsen des Teils: N zieht positiv, V_z drückt nach unten, M_y zieht unten":
        (
            "in the [Achse:pl] of the part: N positive in tension, V_z pushes down, M_y puts the "
            "bottom in tension"),
    "je Kombination, was am gewählten Ende wirkt, in den Achsen dieses Teils":
        "per combination, what acts at the chosen end, in the [Achse:pl] of this part",
    (
        "läuft an den gewählten Kanten des ersten Teils, beidseitig, und nur, wo dort das zweite "
        "anliegt"):
        (
            "runs along the chosen [Kante:pl] of the first part, on both sides, and only where the"
            " second one touches there"),
    "mit Zug unten positiv": "positive with tension at the bottom",
    "noch nicht gewählt, welches Ende gehalten ist": "it has not been chosen yet which end is held",
    (
        "was in der Stütze weitergeht, etwa die Last von oben, gehört als weitere Kraft an ihr "
        "oberes Ende"):
        (
            "what continues in the [Stütze:sg], such as the [Last:sg] from above, belongs as a "
            "further force at its upper end"),
    "wo die Mitte seines Querschnitts anfängt: x nach rechts, y vom Betrachter weg, z nach oben":
        (
            "where the centre of its [Querschnitt:sg] starts: x to the right, y away from the "
            "viewer, z upwards"),
    (
        "wo ein Träger gelenkig sitzt, ist sein Moment null. Dort gelten V und N: der Abstand vom "
        "Ende rückt sie bis zum Gelenk"):
        (
            "where a [Träger:sg] is hinged, its [Moment:sg] is zero. V and N apply there: the "
            "distance from the end moves them to the [Gelenk:sg]"),
    "{fuge}: der Streifen in «{teil}»": "{fuge}: the strip in “{teil}”",
    (
        "{namen} {n:hängt|hängen} noch nicht am gehaltenen Teil – eine Naht oder Schrauben "
        "dazwischen setzen"):
        (
            "{namen} {n:is|are} not yet connected to the held part – put a [Naht:sg] or "
            "[Schraube:pl] in between"),
    "{name}, Ausweichen des Stegs": "{name}, buckling of the [Steg:sg]",
    "{name}, Biegung der Wand": "{name}, [Biegung:sg] of the side",
    "{name}, Fliessen des Stegs": "{name}, yielding of the [Steg:sg]",
    "{name}, Schub neben der Naht": "{name}, [Schub:sg] next to the [Naht:sg]",
    "{n} {n:Schraube|Schrauben} {name}": "{n} {n:[Schraube:sg]|[Schraube:pl]} {name}",
    "{ort}, ohne die Löcher": "{ort}, without the holes",
    "{teil} an {an}": "{teil} to {an}",
    "{teil}, zwischen {von:.0f} und {bis:.0f} mm": "{teil}, between {von:.0f} and {bis:.0f} mm",
    "{teil}, {x:.0f} mm vom Anfang": "{teil}, {x:.0f} mm from the start",
    (
        "«{name}»: die Kraft hat hier zwei Wege. Wie sie sich teilt, sagt das Gleichgewicht allein"
        " nicht."):
        (
            "“{name}”: the force has two paths here. How it divides, [Gleichgewicht:sg] alone does"
            " not say."),
    (
        "«{name}»: die Schrauben stehen in einer einzigen Linie und tragen um sie kein Moment. "
        "Eine zweite Reihe setzen."):
        (
            "“{name}”: the [Schraube:pl] stand in a single line and carry no [Moment:sg] about it."
            " Add a second row."),
    (
        "«{name}»: die Schrauben ziehen an den Blechen und biegen sie. Was die Bleche dabei tragen"
        " und wie viel Kraft das den Schrauben zusätzlich bringt, ist nicht geprüft."):
        (
            "“{name}”: the [Schraube:pl] pull on the [Blech:pl] and bend them. What the [Blech:pl]"
            " carry in doing so and how much extra force this gives the [Schraube:pl] is not "
            "checked."),
    (
        "«{name}»: eine Kraft trifft quer auf «{teil}». Wie sie sich dort örtlich verteilt, ist "
        "nicht geprüft."):
        "“{name}”: a force meets “{teil}” sideways. How it spreads locally there is not checked.",
    "«{name}»: eine einzelne Schraube trägt kein Moment. Mindestens zwei setzen.":
        "“{name}”: a single [Schraube:sg] carries no [Moment:sg]. Use at least two.",
    "«{teil}» ist ein Stab: Nähte längs «Oben» und «Unten» gibt es nur an einem Blech.":
        "“{teil}” is [Stab:a]: [Naht:pl] along “Top” and “Bottom” exist only on [Blech:a].",
    (
        "«{teil}» ist hier Klasse 4: sein Blech beult, bevor es fliesst. Das rechnet die App "
        "«Querschnittsanalyse», dieser Nachweis nicht."):
        (
            "“{teil}” falls into category 4 here: its [Blech:sg] buckles before it yields. The app"
            " “[Querschnittsanalyse:Sg]” calculates that, this check does not."),
    (
        "«{teil}» liegt mit seiner Kante «{kante}» nicht an «{an}» an: dort braucht eine Naht "
        "mindestens {ab:.0f} mm."):
        (
            "“{teil}” does not touch “{an}” with its [Kante:sg] “{kante}”: a [Naht:sg] needs at "
            "least {ab:.0f} mm there."),
    "«{teil}»: noch keine Kante für die Naht gewählt.":
        "“{teil}”: no [Kante:sg] chosen for the [Naht:sg] yet.",
    "ρ dreht den Querschnitt: ein Blech, das ungedreht steht, liegt mit ρ = 90° flach":
        (
            "ρ turns the [Querschnitt:sg]: a [Blech:sg] that stands upright unturned lies flat "
            "with ρ = 90°"),
    (
        "«{name}»: die Naht liegt auf einer einzigen Linie und trägt um sie kein Moment. Eine "
        "zweite Kante schweissen."):
        (
            "“{name}”: the [Naht:sg] lies on a single line and carries no [Moment:sg] about it. "
            "Add one at a second [Kante:sg]."),
    (
        "α ist die Steigung, φ die Drehung im Grundriss. Mit α = 90° steht eine Stütze, ihr Steg "
        "in der Bildebene"):
        (
            "α says how steeply it rises, φ how far it is turned in plan. With α = 90° a "
            "[Stütze:sg] stands upright, its [Steg:sg] in the picture plane"),
    "Streifen um die Schrauben: neben den äussersten je 1.5 · d_0, höchstens bis zum Rand":
        (
            "Strip around the [Schraube:pl]: 1.5 · d_0 beside each outermost one, at most to the "
            "[Rand:sg]"),
    (
        "Der Block, der bis zum Rand neben den Schrauben abreisst und nur auf einer Seite geschert"
        " ist"):
        (
            "The block that tears off to the [Rand:sg] beside the [Schraube:pl] and is sheared off"
            " on one side only"),
    (
        "Die Löcher liegen neben der Mitte: die Schwerachse rückt um {x:.1f} mm, und die Momente "
        "gelten um sie."):
        (
            "The [Aussparung:pl] lie beside the centre: the [Schwerachse:sg] moves by {x:.1f} mm, "
            "and the [Moment:pl] are taken about it."),
    (
        "Zieht eine Kraft an zwei Blechen, die flach aufeinander liegen, richten sie sich auf: ihr"
        " Versatz biegt sie dann nicht quer. Drückt sie, zählt er ganz. Ein eigenes Moment zählt "
        "immer."):
        (
            "If a force pulls on two [Blech:pl] lying flat on each other, they straighten: their "
            "offset then does not bend them sideways. If it pushes, the offset counts in full. "
            "[Moment:A] of its own always counts."),
    "{teil}, so breit wie die Naht an «{an}»": "{teil}, as wide as the [Naht:sg] at “{an}”",
    "{teil}, zwischen {von:.0f} und {bis:.0f} mm über dem unteren Rand":
        "{teil}, between {von:.0f} and {bis:.0f} mm above the lower [Rand:sg]",
    "{teil}, {x:.0f} mm über dem unteren Rand": "{teil}, {x:.0f} mm above the lower [Rand:sg]",
    (
        "«{name}»: das Blech ist fast so breit wie die Wand, auf der es steht. Was dann ihre "
        "Ränder tragen, ist nicht geprüft."):
        (
            "“{name}”: the [Blech:sg] is almost as wide as the side it stands on. What its "
            "[Rand:pl] then carry is not checked."),
    (
        "«{name}»: eine Kraft geht in den Rand von «{teil}». Wie sie sich von dort verteilt, ist "
        "nicht geprüft."):
        (
            "“{name}”: a force enters the [Rand:sg] of “{teil}”. How it spreads from there is not "
            "checked."),
    (
        "«{teil}» liegt an «{an}» nur zum Teil an. Wie viel sein Querschnitt dort noch trägt, ist "
        "nicht geprüft."):
        (
            "“{teil}” touches “{an}” only in part. How much its [Querschnitt:sg] still carries "
            "there is not checked."),
    (
        "Von der Stelle, die es hält, so weit der Druck reicht, mit den gedrückten Blechen, die in"
        " seiner Ebene anschliessen"):
        (
            "From the place that holds it, as far as the compression reaches, with the compressed "
            "[Blech:pl] that adjoin in its plane"),
    "Am Halt": "At the held end",
    "stossartig": "impact-like",
    "Am meisten bekommt eine Schraube in «{name}»: {F}, mit {M} in den Schrauben.":
        (
            "The most heavily loaded [Schraube:sg] is in “{name}”: {F}, with {M} in the "
            "[Schraube:pl]."),
    "Der Hebelarm von der Naht zu den Schrauben ist {z}.":
        "The [Hebelarm:sg] from the [Naht:sg] to the [Schraube:pl] is {z}.",
    (
        "Hervorgehoben ist die Fläche, die drückt: neben Flansch und Steg reicht sie höchstens {c}"
        " weit."):
        (
            "Highlighted is the area in compression: beside [Flansch:sg] and [Steg:sg] it extends "
            "{c} at most."),
    "In der Mitte belastet trägt sie {N}.": "Loaded at the centre, it carries {N}.",
    (
        "Die strichpunktierte Linie ist die Systemlinie. An der hintersten Schraube trägt das "
        "Knotenblech auf der Breite {b}."):
        (
            "The dash-dotted line is the [Systemlinie:sg]. At the rearmost [Schraube:sg] the "
            "[Knotenblech:sg] carries over the width {b}."),
    "Am meisten bekommt eine Schraube in «{name}»: {F}.":
        "[Schraube:A] receives the most in “{name}”: {F}.",
    "Die Platte ist {b} breit und kragt neben dem Steg {a} bis zu den Schrauben aus.":
        (
            "The [Stirnplatte:sg] is {b} wide and extends {a} beside the [Steg:sg] up to the "
            "[Schraube:pl]."),
    "Am Trägersteg bekommt eine Schraube am meisten in «{name}»: {F}, mit {M} in allen zusammen.":
        (
            "At the [Steg:sg] of the [Träger:sg], [Schraube:a] gets the most in “{name}”: {F}, "
            "with {M} in all together."),
    (
        "Am tragenden Bauteil bekommt eine am meisten in «{name}»: {F}, mit {M} in den Schrauben "
        "eines Winkels."):
        (
            "At the supporting [Bauteil:sg], it gets the most in “{name}”: {F}, with {M} in the "
            "[Schraube:pl] of one [Winkelprofil:sg]."),
    "Am meisten bekommt ein Stift in «{name}»: {F}, mit {M} in allen zusammen.":
        "One fastener receives most in “{name}”: {F}, with {M} in all of them together.",
    "Der Hebelarm vom Gelenk zu den Stiften ist {z}.":
        "The [Hebelarm:sg] from the [Gelenk:sg] to the fasteners is {z}.",
    "Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen auf einer Seite.":
        "[Schraube:A] takes the most in “{name}”: {F}, with {M} in all on one side.",
    (
        "Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu den Bolzen "
        "ist {z}."):
        (
            "The right half of the splice is shown. The [Hebelarm:sg] from its middle to the "
            "[Schraube:pl] is {z}."),
    "Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen zusammen.":
        "[Schraube:A] takes the most in “{name}”: {F}, with {M} in all together.",
    "Hervorgehoben ist die Fläche, die drückt: {b} breit und {l} lang.":
        "Highlighted is the area that presses: {b} wide and {l} long.",
    "Hervorgehoben ist die Stirn, die drückt. Das Vorholz schert auf {a} ab.":
        "The end face that presses is highlighted. The projection fails in [Schub:sg] over {a}.",
    "Am meisten Zug bekommen die Anker in «{name}»: {T_Ed} auf einer Seite, {F} je Anker.":
        (
            "The [Ankerschraube:pl] get the most tension in “{name}”: {T_Ed} on one side, {F} per "
            "[Ankerschraube:sg]."),
    "Hervorgehoben sind die Streifen, die unter den Flanschen drücken: jeder trägt {C}.":
        "Highlighted are the strips that press under the [Flansch:pl]: each carries {C}.",
    "Durch die Fuge gehen im Streifen {A}, auf alle Lagen zusammen.":
        "Through the joint go {A} in the strip, all layers together.",
    "Der Stützenschuh ist nicht gezeichnet: seine Form steht im Datenblatt.":
        "The post base is not drawn: its shape is in the data sheet.",
    "Die Anker sind nur angedeutet: ihre Form steht im Datenblatt.":
        "The anchors are only indicated: their shape is in the data sheet.",
    "Unter der Schwelle tragen Mörtel und Beton {N} im Streifen.":
        "Under the [Schwelle:sg], [Mörtel:sg] and [Beton:sg] carry {N} in the strip.",
    (
        "Hervorgehoben ist die Fläche, die drückt: neben der Stütze reicht sie höchstens {c} weit."
        " Sie trägt {N}."):
        (
            "Highlighted is the area in compression: beside the [Stütze:sg] it extends at most "
            "{c}. It carries {N}."),
    (
        "Am meisten bekommt ein Flansch des Trägers in «{name}»: {H}. Im Schubfeld der Stütze "
        "wirkt dann {V}."):
        (
            "[Flansch:A] of the [Träger:sg] gets the most in “{name}”: {H}. {V} then acts in the "
            "[Schubfeld:sg] of the [Stütze:sg]."),
    (
        "Am meisten bekommen die Laschen an einem Flansch in «{name}»: {F}. Den Schrauben am Steg "
        "bleiben {V} und {M}."):
        (
            "The [Lasche:pl] at one [Flansch:sg] get the most in “{name}”: {F}. The [Schraube:pl] "
            "at the [Steg:sg] are left with {V} and {M}."),
    (
        "In «{name}» gehen {N} durch die Fuge von Stück zu Stück. Die Laschen halten quer {V} und "
        "tragen das Moment {M}."):
        (
            "In “{name}” {N} goes through the contact faces from piece to piece. The [Lasche:pl] "
            "hold {V} crosswise and carry the [Moment:sg] {M}."),
    "Am meisten bekommen die Schrauben in «{name}»: {druck} Druck je Schraube.":
        "The screws receive the most in “{name}”: {druck} of compression per screw.",
    "Am meisten bekommen die Schrauben in «{name}»: {zug} Zug je Schraube.":
        "The screws receive the most in “{name}”: {zug} of tension per screw.",
    "Am meisten bekommen die Schrauben in «{name}»: {zug} Zug und {druck} Druck je Schraube.":
        (
            "The screws receive the most in “{name}”: {zug} of tension and {druck} of compression "
            "per screw."),
    (
        "Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit {M} in allen "
        "zusammen."):
        (
            "The two nails of one position receive most in “{name}”: {F}, with {M} in all of them "
            "together."),
    "Der Hebelarm vom Gelenk zu den Nägeln ist {z}. Ein Nagel steckt {s} tief im Holz.":
        (
            "The [Hebelarm:sg] from the [Gelenk:sg] to the nails is {z}. A nail goes {s} into the "
            "[Holz:sg]."),
    (
        "Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit {M} in allen auf "
        "einer Seite."):
        (
            "The two nails of one position receive most in “{name}”: {F}, with {M} in all on one "
            "side."),
    (
        "Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu den Nägeln "
        "ist {z}. Ein Nagel steckt {s} tief im Stab."):
        (
            "The right half of the splice is shown. The [Hebelarm:sg] from its middle to the nails"
            " is {z}. A nail goes {s} deep into the [Stab:sg]."),
    (
        "Das Blechteil ist nur angedeutet: wie dick es ist und wo genau seine Nägel sitzen, steht "
        "im Datenblatt."):
        (
            "The metal part is only indicated: how thick it is and where exactly its nails sit is "
            "given in the data sheet."),
    "Hervorgehoben ist die Fläche, die drückt: sie trägt {N}. Der Steg darüber leitet {F} ein.":
        (
            "Highlighted is the area that presses: it carries {N}. The [Steg:sg] above introduces "
            "{F}."),
    (
        "In der Ansicht zeigt die Linie, wie die Last in die Stütze geht; oben hält sie das "
        "Zugband mit {A}. Die Bügel sind nicht gezeichnet."):
        (
            "In the elevation, the line shows how the [Last:sg] goes into the [Stütze:sg]; at the "
            "top the [Zugband:sg] with {A} holds it. The [Bügel:pl] are not drawn."),
    (
        "In der Ansicht zeigt die Linie, wie die Auflagerkraft nach oben zu den Bügeln geht. Diese"
        " haben zusammen {A}, das Zugband der Nase {B}. Die übrigen Bügel sind nicht gezeichnet."):
        (
            "In the elevation, the line shows how the [Auflagerkraft:sg] goes up to the "
            "[Bügel:pl]. These have {A} in total, the [Zugband:sg] of the nib {B}. The other "
            "[Bügel:pl] are not drawn."),
    (
        "Im Schnitt zeigt die Linie, wo die Querkraft angreift. Die Bolzen halten {h} tief, und "
        "der Beton bricht mit ihnen bis {c} daneben aus."):
        (
            "In the [Schnitt:sg], the line shows where the [Querkraft:sg] acts. The studs hold {h}"
            " deep, and the [Beton:sg] breaks out with them up to {c} beside them."),
    (
        "Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten ebenso auf der anderen Seite: "
        "die zwei Kräfte liegen {z} auseinander."):
        (
            "At the top, the [Stütze:sg] presses against the [Wand:sg] over a height of {h}, and "
            "likewise at the bottom on the other side: the two forces are {z} apart."),
    (
        "Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten geht die Kraft am Fuss in die "
        "Platte: die zwei liegen {z} auseinander."):
        (
            "At the top, the [Stütze:sg] presses against the [Wand:sg] over a height of {h}; at "
            "the bottom, the force goes into the [Platte:sg] at its foot: the two are {z} apart."),
    "Unter dem Knoten wirkt in der Stütze {N}, zwischen den Anschlüssen höchstens {V}.":
        "Below the joint, {N} acts in the [Stütze:sg]; between the attachments at most {V}.",
    (
        "Die strichpunktierte Linie ist die Systemlinie. Am Anfang des Rohrs trägt das Knotenblech"
        " auf der Breite {b}."):
        (
            "The dash-dotted line is the [Systemlinie:sg]. At the start of the [Rohr:sg] the "
            "[Knotenblech:sg] carries over the width {b}."),
    "Am meisten geht in «{name}» durch eine Fuge: {F}.":
        "In “{name}”, the most that goes through one fastening is {F}.",
}
