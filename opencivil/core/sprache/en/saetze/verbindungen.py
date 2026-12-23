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
    "Abstand der Stabdübel längs der Faser": "Spacing of the [Stabdübel:pl] parallel to the grain",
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
    "Das Holz ist dünn: es bricht, bevor sich der Stabdübel biegt.":
        "The [Holz:sg] is thin: it fails before the [Stabdübel:sg] bends.",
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
    "Der Stabdübel biegt sich, bevor das Holz bricht.":
        "The [Stabdübel:sg] bends before the [Holz:sg] fails.",
    "Des ganzen Anschlusses, mit der Holzfeuchte – für eine Feder im Balkensystem":
        (
            "Of the whole connection, with the moisture of the [Holz:sg] – for a spring in the "
            "[Balkensystem:sg]"),
    "Dicke des Mittelholzes": "Thickness of the middle [Holz:sg]",
    "Dicke des Seitenholzes": "Thickness of the side [Holz:sg]",
    "Dicke eines Schlitzblechs": "Thickness of [Schlitzblech:a]",
    "Die Stabdübel reichen über {anteil:.0f} % der Höhe: ab 70 % braucht es keine Verstärkung.":
        (
            "The [Stabdübel:pl] extend over {anteil:.0f} % of the depth: from 70 % no "
            "strengthening is needed."),
    (
        "Die Stabdübel reissen das Holz mit {F:.1f} kN quer zur Faser auf. Die SIA 265 von 2012 "
        "verlangt hier eine Verstärkung, etwa mit Vollgewindeschrauben."):
        (
            "The [Stabdübel:pl] split the [Holz:sg] perpendicular to the grain with {F:.1f} kN. "
            "SIA 265 of 2012 requires strengthening here, for example with "
            "[Vollgewindeschraube:pl]."),
    (
        "Die Stabdübel sind gleich lang wie das Holz breit, das Holz ist vorgebohrt, und das Loch "
        "im Blech ist 1 mm grösser als der Stabdübel ({stelle})."):
        (
            "The [Stabdübel:pl] are as long as the [Holz:sg] is wide, the [Holz:sg] is predrilled,"
            " and the hole in the [Blech:sg] is 1 mm larger than the [Stabdübel:sg] ({stelle})."),
    (
        "Die Stabdübel sitzen {versatz:.0f} mm neben der Achse des Holzes: eine Normalkraft bringt"
        " dazu das Moment N · {versatz:.0f} mm."):
        (
            "The [Stabdübel:pl] sit {versatz:.0f} mm off the [Achse:sg] of the [Holz:sg]: "
            "[Normalkraft:a] therefore adds the [Moment:sg] N · {versatz:.0f} mm."),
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
    "Durchmesser der Stabdübel": "Diameter of the [Stabdübel:pl]",
    "Dünner bricht nur das Holz": "If thinner, only the [Holz:sg] fails",
    "Eigene Teilung": "Own arrangement of the slots",
    "Ein Blech in der Mitte: das Übliche bis etwa 160 mm Holzbreite":
        "One [Blech:sg] in the middle: the usual choice up to about 160 mm [Holz:sg] width",
    "Ein Holz an Blechen aus Stahl": "[Holz:Sg] on steel [Blech:pl]",
    "Ein Stabdübel allein hält das Holz nicht gegen Verdrehen: es braucht mindestens zwei.":
        (
            "A single [Stabdübel:sg] does not hold the [Holz:sg] against [Verdrehung:sg]: at least"
            " two are needed."),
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
    "Fliessmoment des Stabdübels": "Yield [Moment:sg] of the [Stabdübel:sg]",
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
    "Grösste Querkraft im Holz, zwischen den Stabdübeln":
        "Largest [Querkraft:sg] in the [Holz:sg], between the [Stabdübel:pl]",
    "Hebelarm vom Gelenk zu den Stabdübeln":
        "[Hebelarm:Sg] from the [Gelenk:sg] to the [Stabdübel:pl]",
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
    "Kraft des am stärksten ausgenützten Stabdübels":
        "Force of the most highly utilised [Stabdübel:sg]",
    "Kraft gegen Widerstand eines Stabdübels": "Force against [Widerstand:sg] of a [Stabdübel:sg]",
    "Lochleibungsfestigkeit längs der Faser, vorgebohrt":
        "Embedment strength parallel to the grain, predrilled",
    "Längs der Faser": "Parallel to the grain",
    "M in den Stabdübeln [kNm]": "M in the [Stabdübel:pl] [kNm]",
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
    "Nur ein Stabdübel in Faserrichtung": "Only one [Stabdübel:sg] in the [Faserrichtung:sg]",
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
    "Verschiebungsmodul je Stabdübel und Fuge, längs der Faser":
        "Slip modulus per [Stabdübel:sg] and joint, parallel to the grain",
    "Verstärkung": "Strengthening",
    "Verstärkung gegen Querzug nach: {quelle}.":
        "Strengthening against [Querzug:sg] according to: {quelle}.",
    "Vier Bleche: acht Scherfugen je Stabdübel":
        "Four [Blech:pl]: eight [Schub:sg] planes per [Stabdübel:sg]",
    "Vom Gelenk bis zum Hirnholz": "From the [Gelenk:sg] to the [Hirnholz:sg]",
    "Vom beanspruchten Rand bis zum entferntesten Stabdübel":
        "From the loaded [Rand:sg] to the farthest [Stabdübel:sg]",
    "Von der Oberkante des Holzes zur obersten Reihe":
        "From the top [Kante:sg] of the [Holz:sg] to the top row",
    "Was die Stabdübel quer zur Faser bringen":
        "What the [Stabdübel:pl] apply perpendicular to the grain",
    "Widerstand der Verstärkung gegen Querzug, als Bemessungswert":
        "[Widerstand:Sg] of the strengthening against [Querzug:sg], as [Bemessungswert:a]",
    "Widerstand eines Stabdübels, alle Fugen zusammen":
        "[Widerstand:Sg] of a [Stabdübel:sg], all joints together",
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
    "der Block mit den Stabdübeln, der ausreisst":
        "the block with the [Stabdübel:pl] that tears out",
    (
        "der Punkt auf der Achse des Holzes, an dem V, N und M gelten. Bis zu den Stabdübeln kommt"
        " das Moment V · z dazu"):
        (
            "the point on the [Achse:sg] of the [Holz:sg] at which V, N and M apply. Up to the "
            "[Stabdübel:pl] the [Moment:sg] V · z is added"),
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
    "längs der Faser, von Stabdübel zu Stabdübel":
        "parallel to the grain, from [Stabdübel:sg] to [Stabdübel:sg]",
    (
        "oben und unten ergibt er sich aus der Höhe des Holzes. Ohne Querkraft und Moment darf er "
        "kleiner sein"):
        (
            "at the top and bottom it follows from the depth of the [Holz:sg]. Without "
            "[Querkraft:sg] and [Moment:sg] it may be smaller"),
    "quer zur Faser, von Reihe zu Reihe": "perpendicular to the grain, from row to row",
    (
        "sitzen die Stabdübel nahe am beanspruchten Rand, reissen sie das Holz quer zur Faser auf."
        " Den Widerstand der Verstärkung gibt der Hersteller an"):
        (
            "if the [Stabdübel:pl] sit close to the loaded [Rand:sg], they split the [Holz:sg] "
            "perpendicular to the grain. The manufacturer gives the [Widerstand:sg] of the "
            "strengthening"),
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
}
