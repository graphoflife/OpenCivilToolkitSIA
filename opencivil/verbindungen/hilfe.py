"""
opencivil/verbindungen/hilfe.py -- die Hilfe je Kapitel der Maske einer Verbindung.

VERANTWORTUNG:
Was hinter dem Fragezeichen eines Kapitels steht, je Art: was seine Zahlen
heissen und woher die Vorgaben kommen. Was die Oberfläche dazu setzt, steht dort.
"""

from __future__ import annotations

from typing import Dict

from opencivil.core.sprache import T

#: Das Holz an Blechen, in Schlitzen oder aussen.
HOLZENDE = {
    "zeilen": [
        [T("Gelenk"), T("der Punkt auf der Achse des Holzes, an dem V, N und M gelten. Bis "
                        "zu den Stiften kommt das Moment V · z dazu")],
        [T("Feuchteklasse"), T("feuchtes Holz trägt weniger: jeder Widerstand am Holz geht "
                               "mit η_w")],
        [T("Verstärkung"), T("sitzen die Stifte nahe am beanspruchten Rand, reissen sie "
                             "das Holz quer zur Faser auf. Den Widerstand der Verstärkung "
                             "gibt der Hersteller an")],
    ],
}

#: Die Abstände von Stabdübeln und Bolzen.
STIFTABSTAENDE = {
    "zeilen": [
        [T("Eigene Abstände"), T("dürfen kleiner sein als die üblichen, aber nicht kleiner "
                                 "als die Mindestabstände: ein zu kleiner steht im Bild "
                                 "rot")],
        ["a_1", T("längs der Faser, von Stift zu Stift")],
        ["a_2", T("quer zur Faser, von Reihe zu Reihe")],
        ["a_3", T("bis zum Hirnholz; unter Zug mindestens 80 mm")],
        [T("Rand"), T("oben und unten ergibt er sich aus der Höhe des Holzes. Ohne "
                      "Querkraft und Moment darf er kleiner sein")],
    ],
}

#: Bolzen im Holz.
BOLZEN = {
    "zeilen": [
        [T("Üblich"), T("M12 bis M20 in 4.6 oder 8.8. Ein Passbolzen oder Stabdübel trägt gleich viel, "
                        "gibt aber weniger nach: sein Loch hat kein Spiel")],
        [T("Festigkeitsklasse"), T("8.8 trägt höchstens 1.4-mal so viel wie 4.6, und nur in dickerem "
                                   "Holz")],
        [T("Hintereinander"), T("mehrere in einer Reihe tragen je weniger, darum hilft eine Reihe mehr "
                                "als eine Spalte mehr")],
    ],
}

#: Wann das Holz für Nägel vorgebohrt ist.
VORGEBOHRT = [T("Vorgebohrt"), T("nötig in schwerem Holz, etwa Eiche oder Buche. Die Nägel dürfen dann "
                                 "näher beieinander stehen")]

#: Was das Holz neben einer gedrückten Fläche hilft.
VORHOLZ = [T("Vorholz"), T("geht das Holz auf beiden Seiten mindestens 100 mm weiter, helfen die Fasern "
                           "daneben mit, und es trägt mehr")]

#: Wie der Querdruck gerechnet wird.
QUERDRUCK = (
    [T("Verfahren"), T("beide stehen in der Norm. Mit dem Anhang C zählt eine etwas längere Fläche "
                       "mit einem kleineren Wert: das hilft bei kurzen Auflagern")],
    [T("Eindrückung"), T("Holz bricht quer zur Faser nicht, es drückt sich ein. Wo grössere "
                         "Eindrückungen dem Tragwerk nicht schaden, lässt die Norm mehr zu: das muss "
                         "nachgewiesen sein")],
)

#: Was am Gelenk eines Holzes an Blechen wirkt.
KOMBINATIONEN_AM_HOLZ = {
    "zeilen": [
        [T("Was"), T("je Kombination die Bemessungswerte am Gelenk")],
        ["V", T("die Querkraft, positiv, wenn sie mit dem Hebelarm z Zug unten macht")],
        ["N", T("die Normalkraft, Zug ist positiv. Unter Druck prüft die App das Knicken "
                "der Bleche nicht und sagt es")],
        ["M", T("ein Moment am Gelenk, positiv mit Zug unten; ohne biegesteifen Anschluss "
                "null")],
        [T("stossartig"), T("etwa Anprall oder Erdbeben: das Holz trägt mehr, η_t = 1.4")],
    ],
}


#: Was ein Nebenträger mit seinem Hauptträger macht, und wo er sitzt.
VERDREHEN = [T("Verdrehen"), T("der Nebenträger hängt an einer Seite und dreht den Hauptträger: das prüft "
                               "die App nicht")]
BUENDIG = [T("Nebenträger tiefer um"), T("null, wo beide oben bündig sind")]

#: Was für ein Wert im Datenblatt eines Formteils steht.
WERT_IM_DATENBLATT = [T("Wert"), T("europäische Bewertungen (ETA) nennen R_k, Schweizer Tabellen oft schon R_d. "
                                   "Aus R_k macht die App den Bemessungswert")]

#: Je Kombination, was ein Nebenträger bringt.
KOMBINATIONEN_IN_DER_FUGE = {
    "zeilen": [
        [T("Was"), T("je Kombination die Bemessungswerte in der Fuge")],
        ["V", T("die Querkraft des Nebenträgers, nach unten positiv")],
        ["N", T("die Normalkraft, Zug ist positiv")],
    ],
}


#: Was ein Trägerstoss und ein Stützenstoss gleich haben.
STOSS_ABSTAENDE = {
    "zeilen": [
        [T("Eigene Abstände"), T("dürfen kleiner sein als die üblichen, aber nicht kleiner "
                                 "als die Mindestabstände: ein zu kleiner steht im Bild "
                                 "rot")],
        ["w", T("so gross, dass die Mutter neben der Ausrundung und den Laschen am Steg Platz hat")],
        ["p_1", T("hintereinander, am Flansch und am Steg gleich")],
        ["p_z", T("am Steg übereinander: je weiter auseinander, desto mehr Moment tragen sie")],
        ["e_1", T("vom Loch zum Ende der Laschen und des Profils, am Steg auch nach oben und unten")],
    ],
}

STOSS_AM_STEG = {
    "zeilen": [
        [T("Moment"), T("der Steg trägt je nach Profil 5 bis 20 % davon. Tragen nur die Flansche, werden "
                        "ihre Laschen stärker und die Schrauben am Steg weniger")],
        [T("Dicke"), T("üblich ist jede etwas dicker als der halbe Steg, mindestens 6 mm")],
    ],
}


#: Was der gelenkige und der eingespannte Stützenfuss gleich haben: der Beton, und was V hält.
FUSS_BETON = {
    "zeilen": [
        [T("Mörtel"), T("er zählt mit 60 % seiner Festigkeit und ist oft schwächer als der "
                        "Beton darunter")],
        ["L, B, H", T("der Beton unter der Stütze. Ist er grösser als die Platte, trägt er "
                      "unter ihr mehr als f_cd, höchstens dreimal so viel")],
        [T("Am Rand"), T("steht die Stütze nicht in der Mitte, zählt je Richtung der doppelte "
                         "Abstand von ihrer Achse zum näheren Rand")],
    ],
}

FUSS_VOM_KNOTEN = {
    "zeilen": [
        [T("Wozu"), T("Streben oder Träger gleich über der Fussplatte: der Stahlknoten zählt sie zusammen, und der "
                      "Fuss bekommt, was in der Stütze bleibt")],
        [T("Höhe z"), T("wo die Unterkante der Fussplatte liegt, im selben Mass wie die Höhen im Knoten. Tiefer als "
                        "alles, was dort sitzt, und die Dicke der Platte dazu")],
        [T("Moment"), T("die Querkraft unter dem Knoten gibt bis zur Fussplatte ein Moment: je höher er sitzt, desto "
                        "grösser")],
        [T("Stütze"), T("dasselbe Profil und derselbe Stahl wie im Knoten")],
        [T("Name"), T("jede Kombination des Knotens gilt auch hier, unter demselben Namen")],
    ],
}
FUSS_SCHUB = [
    [T("Reibung"), T("sie zählt nur mit dem Druck derselben Kombination: es braucht auch "
                     "eine mit dem kleinsten N, das mit V zusammen wirkt")],
    [T("Knagge"), T("sie hält V allein, die Reibung zählt nicht dazu. Ihr Steg liegt in "
                    "der Richtung von V")],
]

#: Holz auf Beton: wie nass es wird, was es hält, und was in der Fuge wirkt.
FEUCHTE_AM_FUSS = [T("Feuchteklasse"), T("am Boden wird Holz leicht nass: feucht trägt es weniger. Eine Lage, die das "
                                         "Wasser vom Beton abhält, gehört immer dazu")]

HOLZFUSS_HALT = [
    [T("Reibung"), T("sie zählt nur mit dem Druck derselben Kombination: es braucht auch "
                     "eine mit dem kleinsten N, das mit V zusammen wirkt")],
    [T("Nach Datenblatt"), T("für ein Produkt. Sein Widerstand muss das Holz, den Stahl und den Beton umfassen: "
                             "was einen Anker aus dem Beton reisst, rechnet die App nicht")],
]

KOMBINATIONEN_AUF_BETON = {
    "zeilen": [
        [T("Was"), T("je Kombination die Bemessungswerte in der Fuge über dem Mörtel")],
        ["V", T("die Querkraft; ihr Vorzeichen spielt keine Rolle")],
        ["N", T("die Normalkraft, Druck ist negativ. Zug hebt das Holz ab und braucht ein Produkt")],
        [T("stossartig"), T("etwa Anprall oder Erdbeben: das Holz trägt mehr, η_t = 1.4")],
    ],
}

#: Bei jeder Art mit einem Träger dieselbe.
AUSKLINKUNG = {
    "zeilen": [
        [T("Wozu"), T("liegen Neben- und Hauptträger oben bündig, stossen ihre Flansche zusammen: man "
                      "schneidet den des Nebenträgers weg")],
        ["l_A", T("vom Ende des Trägers aus. Am Ende der Ausklinkung wirkt V mal dem Weg von der "
                  "Auflagerkraft bis dorthin als Moment")],
        ["h_o, h_u", T("mindestens so tief wie Flansch und Ausrundung; der Block, der unter V "
                       "ausreisst, geht nur bis zu dieser Kante")],
    ],
}

#: Die beiden Betone und die Fläche dazwischen.
FUGE = [
    [T("Oberfläche"), T("glatt heisst: abgezogen und nicht weiter behandelt. Als rau zählt sie erst mit "
                        "Erhebungen von mindestens 6 mm auf höchstens 40 mm Länge")],
    [T("Sauber und feucht"), T("davon geht jede Stufe aus. Schlämme oder Staub in der Fuge, und sie "
                               "hält weniger")],
    [T("Streifen"), T("die Kräfte gelten für diese Breite. Mit 1000 mm sind es Kräfte je Meter")],
    [T("Beton"), T("in der Fuge zählt der schwächere, und nur mit der Hälfte seiner Druckfestigkeit")],
]

#: Was für die Stäbe in jeder Fuge gilt.
FUGENSTAEBE = [
    [T("Wozu"), T("sie halten die Fuge zusammen: je mehr sie drücken, desto mehr Reibung. Sie zählen mit "
                  "dem 0.8-Fachen ihrer Fliessgrenze")],
    [T("Ende unten"), T("ein Haken spart 15 Durchmesser Länge, kürzer als 10 wird es nie")],
]

#: Was am Knotenblech und an seiner Naht gleich ist, welcher Stab auch daran sitzt.
_KNOTENBLECH = {
    "zeilen": [
        [T("Stahl an der Naht"), T("der Gurt oder die Stütze, an die das Blech geschweisst "
                                   "ist. Das Bauteil selbst prüft die App nicht")],
        ["α, g", T("der Winkel zwischen Stab und Naht, und auf der Systemlinie der Abstand "
                   "von der Naht bis zum Stab")],
        ["b_K, l_K", T("so breit ist das Blech an seinem Ende, und so lang die Naht; "
                       "dazwischen sind die Ränder gerade")],
        ["e_N", T("liegt die Mitte der Naht neben der Systemlinie, bekommt die Naht ein "
                  "Moment")],
    ],
}

#: Die Kraft in einem Stab an einem Knotenblech.
_KNOTENBLECH_KRAFT = {
    "zeilen": [
        [T("Was"), T("je Kombination die Bemessungswerte der Kraft im Stab")],
        ["N", T("die Normalkraft, Zug ist positiv. Unter Druck knickt vielleicht das Blech vor dem Stab: das ist "
                "gerechnet, wo der Stab es beidseits fasst. Das Knicken des Stabs prüft die App nicht")],
    ],
}

HILFE: Dict[str, Dict[str, dict]] = {
    "fahnenblech": {
        "bauteile": {
            "zeilen": [
                [T("Träger"), T("was angeschlossen wird, ein I-Profil")],
                [T("Tragendes Bauteil"), T("die Stütze oder der Hauptträger, ein I-Profil mit eigenem "
                                           "Stahl")],
            ],
        },
        "schrauben": {
            "zeilen": [
                [T("Üblich"), T("M16 bis M24 in 8.8, das Gewinde in der Scherfuge; die Schrauben gehen "
                                "einschnittig durch Steg und Blech")],
                [T("Gewinde"), T("die Schraube schert durch ihr Gewinde: der kleinere Querschnitt "
                                 "zählt")],
                [T("Schaft"), T("die Fuge liegt im glatten Schaft; das muss auf der Baustelle "
                                "stimmen")],
            ],
        },
        "abstaende": {
            "zeilen": [
                [T("Eigene Abstände"), T("dürfen kleiner sein als die üblichen, aber nicht kleiner als "
                                         "die Mindestabstände: ein zu kleiner steht im Bild rot")],
                ["e_1, e_2", T("vom Rand des Blechs zur Schraube: oben und unten, und zu seinem "
                               "Ende")],
                ["e_T", T("vom Ende des Trägers zur ersten Schraube")],
                ["p_1, p_2", T("zwischen den Schrauben: übereinander und nebeneinander")],
            ],
        },
        "blech": {
            "zeilen": [
                [T("Höhe"), T("das Blech ist so hoch, wie die Schrauben mit ihren Randabständen es "
                              "brauchen")],
                [T("Gelenk"), T("V greift um den Hebelarm z neben der Naht an. Liegt das Gelenk an der "
                                "Naht, tragen die Schrauben das Moment, liegt es in den Schrauben, "
                                "tragen es Blech und Naht. «Beides» rechnet beide Fälle")],
                ["a", T("die Dicke der Naht, nicht ihre Schenkellänge; sie liegt auf beiden Seiten des "
                        "Blechs")],
            ],
        },
        "ausklinkung": AUSKLINKUNG,
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte am Ende des Trägers")],
                ["V", T("die Querkraft; ihr Vorzeichen spielt keine Rolle")],
                ["N", T("die Normalkraft, Zug ist positiv. Unter Druck prüft die App das Knicken des "
                        "Blechs nicht und sagt es")],
            ],
        },
    },
    "stirnplatte": {
        "bauteile": {
            "zeilen": [
                [T("Träger"), T("was angeschlossen wird, ein I-Profil")],
                [T("Tragendes Bauteil"), T("die Stütze oder der Hauptträger, ein I-Profil mit eigenem "
                                           "Stahl")],
            ],
        },
        "schrauben": {
            "zeilen": [
                [T("Üblich"), T("M16 bis M24 in 8.8, das Gewinde in der Scherfuge, beidseits des "
                                "Stegs gleich viele")],
                [T("Gewinde"), T("die Schraube schert durch ihr Gewinde: der kleinere Querschnitt "
                                 "zählt")],
                [T("Schaft"), T("die Fuge liegt im glatten Schaft; das muss auf der Baustelle "
                                "stimmen")],
            ],
        },
        "abstaende": {
            "zeilen": [
                [T("Eigene Abstände"), T("dürfen kleiner sein als die üblichen, aber nicht kleiner als "
                                         "die Mindestabstände: ein zu kleiner steht im Bild rot")],
                ["w", T("von Spalte zu Spalte, über den Steg. Die Muttern brauchen Platz neben Steg "
                        "und Naht, am Flansch einer Stütze auch neben deren Ausrundung")],
                ["p_1", T("von Schraube zu Schraube, übereinander")],
                ["e_1, e_2", T("von der Schraube zum Rand der Platte: oben und unten, und zur "
                               "Seite")],
            ],
        },
        "blech": {
            "zeilen": [
                [T("Höhe"), T("die Platte ist so hoch, wie die Schrauben mit ihren Randabständen es "
                              "brauchen, und lässt die Flansche frei")],
                [T("Dicke"), T("dünn ist gut: die Platte biegt sich, und der Träger kann sich "
                               "verdrehen")],
                ["a", T("die Dicke der Naht, nicht ihre Schenkellänge; sie liegt auf beiden Seiten "
                        "des Stegs")],
            ],
        },
        "ausklinkung": AUSKLINKUNG,
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte am Ende des Trägers")],
                ["V", T("die Querkraft; ihr Vorzeichen spielt keine Rolle")],
                ["N", T("die Normalkraft, Zug ist positiv. Druck geht durch Kontakt; Zug biegt die "
                        "Platte, und dafür gibt die Norm keine Formel: der Nachweis bleibt offen")],
            ],
        },
    },
    "winkelanschluss": {
        "bauteile": {
            "zeilen": [
                [T("Träger"), T("was angeschlossen wird, ein I-Profil")],
                [T("Tragendes Bauteil"), T("die Stütze oder der Hauptträger, ein I-Profil mit eigenem "
                                           "Stahl")],
            ],
        },
        "winkel": {
            "zeilen": [
                [T("Zwei Winkel"), T("üblich: die Schrauben im Trägersteg scheren zweimal ab, und "
                                     "nichts zieht den Träger zur Seite")],
                ["w_1", T("von der Fläche des tragenden Bauteils zu den Schrauben im Trägersteg. V "
                          "mal w_1 ist ihr Moment")],
                ["w_2", T("vom Trägersteg zu den Schrauben am tragenden Bauteil, in jedem Winkel "
                          "gleich")],
                ["g", T("zwischen dem Ende des Trägers und dem tragenden Bauteil; er nimmt "
                        "Toleranzen auf und lässt den Träger sich verdrehen")],
            ],
        },
        "schrauben": {
            "zeilen": [
                [T("Üblich"), T("M16 bis M24 in 8.8, das Gewinde in der Scherfuge, in beiden "
                                "Schenkeln gleich viele")],
                [T("Gewinde"), T("die Schraube schert durch ihr Gewinde: der kleinere Querschnitt "
                                 "zählt")],
                [T("Schaft"), T("die Fuge liegt im glatten Schaft; das muss auf der Baustelle "
                                "stimmen")],
            ],
        },
        "abstaende": {
            "zeilen": [
                [T("Eigene Abstände"), T("dürfen kleiner sein als die üblichen, aber nicht kleiner als "
                                         "die Mindestabstände: ein zu kleiner steht im Bild rot")],
                ["p_1", T("von Schraube zu Schraube, übereinander")],
                ["e_1", T("von der Schraube zum oberen und unteren Rand des Winkels")],
            ],
        },
        "ausklinkung": AUSKLINKUNG,
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte am Ende des Trägers")],
                ["V", T("die Querkraft; ihr Vorzeichen spielt keine Rolle")],
                ["N", T("die Normalkraft, Zug ist positiv. Zug biegt die Winkel auf, Druck kann sie "
                        "ausknicken; für beides gibt die Norm keine Formel, und der Nachweis bleibt "
                        "offen")],
            ],
        },
    },
    "knotenblech": {
        "stab": {
            "zeilen": [
                [T("Zwei Stäbe"), T("beidseits des Blechs: die Schrauben scheren zweimal ab, und "
                                    "nichts sitzt neben der Mitte des Blechs")],
                [T("Wurzelmass"), T("vom Rücken des Winkels zu den Schrauben; sie sitzen weit genug "
                                    "neben der Ausrundung, dass der Schlüssel Platz hat")],
                [T("Systemlinie"), T("die Linie des Stabs im Fachwerk. Auf der Schwerachse bekommen "
                                     "die Schrauben ein Moment dazu, weil sie daneben sitzen: das "
                                     "ist die sichere Seite. Auf den Schrauben bekommt es der "
                                     "Stab")],
            ],
        },
        "schrauben": {
            "zeilen": [
                [T("Üblich"), T("M16 bis M24 in 8.8, das Gewinde in der Scherfuge, in einer Reihe "
                                "längs des Stabs")],
                [T("Hintereinander"), T("mindestens zwei, damit sich der Stab nicht dreht. Mehr "
                                        "Schrauben machen auch den Streifen breiter, der im Blech "
                                        "trägt")],
            ],
        },
        "abstaende": {
            "zeilen": [
                [T("Eigene Abstände"), T("dürfen kleiner sein als die üblichen, aber nicht kleiner als "
                                         "die Mindestabstände: ein zu kleiner steht im Bild rot")],
                ["p_1", T("von Schraube zu Schraube, längs des Stabs")],
                ["e_1", T("vom Ende des Stabs zur ersten Schraube")],
                ["e_K", T("von der letzten Schraube zum Ende des Blechs")],
            ],
        },
        "blech": _KNOTENBLECH,
        "kombinationen": _KNOTENBLECH_KRAFT,
    },
    "rohranschluss": {
        "rohr": {
            "zeilen": [
                [T("Reihe"), T("Rechteckrohre warm- oder kaltgefertigt, oder Rundrohre")],
                [T("Seite am Blech"), T("nur bei ungleichen Seiten: welche in der Ebene des Blechs liegt. So weit "
                                        "liegen die Nähte auseinander")],
            ],
        },
        "schlitz": {
            "zeilen": [
                ["l_S", T("so lang ist jede der vier Nähte. Kurze Nähte schwächen auch das Rohr: seine Wände neben dem "
                          "Blech müssen dann allein tragen")],
                ["s_R", T("der Schlitz, 1 bis 2 mm breiter als das Blech. Um ihn ist das Rohr am Ende der Nähte "
                          "schwächer")],
                ["a_R", T("die Nähte zwischen Rohr und Blech, zwei auf jeder Seite")],
            ],
        },
        "blech": _KNOTENBLECH,
        "kombinationen": _KNOTENBLECH_KRAFT,
    },
    "traegerstoss": {
        "bauteile": {
            "zeilen": [
                [T("Träger"), T("ein I-Profil, auf beiden Seiten des Stosses dasselbe")],
                [T("Wo stossen"), T("am besten dort, wo das Moment klein ist: im Durchlaufträger etwa bei einem "
                                    "Fünftel der Spannweite neben der Stütze")],
            ],
        },
        "schrauben": {
            "zeilen": [
                [T("Am Flansch"), T("je Seite des Stosses zwei Reihen, eine auf jeder Seite des Stegs. Sie "
                                    "übertragen die Zug- und die Druckkraft aus dem Moment")],
                [T("Am Steg"), T("sie scheren immer in zwei Fugen ab. Zwei hintereinander helfen gegen das Moment, "
                                 "das die Querkraft neben der Mitte des Stosses macht")],
            ],
        },
        "abstaende": STOSS_ABSTAENDE,
        "am_flansch": {
            "zeilen": [
                [T("Aussen und innen"), T("so scheren die Schrauben in zwei Fugen ab, und der Stoss wird kürzer. "
                                          "Aussen und innen soll etwa gleich viel Blech liegen")],
                [T("Dicke"), T("die Laschen zusammen etwa so stark wie der Flansch, in gleichem Stahl also etwas "
                               "mehr Fläche als er: die Löcher schwächen auch sie")],
            ],
        },
        "am_steg": STOSS_AM_STEG,
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte in der Mitte des Stosses")],
                ["V", T("die Querkraft; ihr Vorzeichen spielt keine Rolle")],
                ["N", T("die Normalkraft im Träger, Zug ist positiv")],
                ["M", T("das Moment; ob oben oder unten Zug ist, spielt keine Rolle")],
            ],
        },
    },
    "stuetzenstoss": {
        "stuetze": {
            "zeilen": [
                [T("Stütze"), T("ein I-Profil, unter und über dem Stoss dasselbe")],
                [T("Wo stossen"), T("gleich über einer Decke, wo die Stütze seitlich gehalten ist: dort biegt sie "
                                    "sich beim Knicken am wenigsten")],
            ],
        },
        "druck": {
            "zeilen": [
                [T("Durch Kontakt"), T("üblich: die Enden werden gesägt, und die Laschen bleiben kurz. Erlaubt nur "
                                       "neben einem seitlich gehaltenen Punkt")],
                [T("Durch die Laschen"), T("braucht keine ebenen Enden, aber viel mehr Schrauben: der ganze Druck "
                                           "muss über die Fuge")],
                [T("Zug"), T("geht immer durch die Laschen, etwa wenn der Wind abhebt")],
            ],
        },
        "schrauben": {
            "zeilen": [
                [T("Am Flansch"), T("je Seite des Stosses zwei Reihen, eine auf jeder Seite des Stegs. Bei Kontakt "
                                    "tragen sie nur das Moment und Zug")],
                [T("Am Steg"), T("sie tragen die Querkraft und scheren immer in zwei Fugen ab")],
            ],
        },
        "abstaende": STOSS_ABSTAENDE,
        "am_flansch": {
            "zeilen": [
                [T("Dicke"), T("bei Kontakt meist so dick wie der halbe Flansch, mindestens 8 mm. Geht der Druck "
                               "durch die Laschen, zusammen etwa so stark wie der Flansch")],
            ],
        },
        "am_steg": STOSS_AM_STEG,
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte in der Mitte des Stosses")],
                ["N", T("die Normalkraft in der Stütze: Druck ist negativ, etwa −800")],
                ["V", T("die Querkraft; bei Kontakt zählen mindestens 2.5 % des Drucks")],
                ["M", T("das Moment um die starke Achse, mit dem Anteil aus der Verformung (Theorie 2. Ordnung)")],
            ],
        },
    },
    "rahmenknoten": {
        "bauteile": {
            "zeilen": [
                [T("Träger"), T("was angeschlossen wird, ein I-Profil")],
                [T("Stütze"), T("ein I-Profil mit eigenem Stahl. Der Träger ist an ihren Flansch geschweisst, "
                                "nicht an ihren Steg")],
            ],
        },
        "naehte": {
            "zeilen": [
                [T("Am Flansch"), T("die Kraft geht nur auf der Breite durch, auf der die Stütze gegenhält: vor "
                                    "ihrem Steg und vor den Rippen")],
                [T("Durchgeschweisst"), T("so stark wie der Flansch selbst, aber teurer. In S235 sind es auch zwei "
                                          "Kehlnähte ab etwa der halben Dicke des Flanschs, in festerem Stahl "
                                          "müssen sie dicker sein")],
                [T("Am Steg"), T("diese Naht trägt die Querkraft und den Teil des Moments, der durch den Steg "
                                 "geht")],
            ],
        },
        "stuetze": {
            "zeilen": [
                [T("Stütze endet"), T("dort trägt ihr Steg am oberen Flansch weniger: ein Überstand hilft")],
                ["η_S", T("wie stark der Flansch der Stütze am Knoten gedrückt ist, von 0 bis 1. Viel Druck lässt "
                          "ihren Steg früher ausweichen. Mit Rippen spielt die Zahl keine Rolle")],
            ],
        },
        "rippen": {
            "zeilen": [
                [T("Wozu"), T("sie bringen die Kraft der Flansche in den Steg der Stütze. Ohne sie ist oft er "
                              "die Schwachstelle, vor allem bei einer HEA")],
                [T("Masse"), T("üblich etwa so breit wie der Träger und so dick wie sein Flansch")],
                [T("Was sie nicht tun"), T("das Schubfeld verstärken sie nicht")],
            ],
        },
        "schubfeld": {
            "zeilen": [
                [T("Was"), T("der Steg der Stütze zwischen den Flanschen des Trägers. Das ganze Moment geht dort "
                             "als Schub durch, auf nur einer Trägerhöhe")],
                [T("Stegblech"), T("auf den Steg geschweisst, etwas höher als der Träger. Es macht das Schubfeld "
                                   "stärker; gegen das Ausweichen des Stegs zählt es hier nicht")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte an der Fläche der Stütze, nicht in ihrer "
                             "Achse")],
                ["V", T("die Querkraft; ihr Vorzeichen spielt keine Rolle")],
                ["N", T("die Normalkraft im Träger, Zug ist positiv")],
                ["M", T("das Moment, positiv mit Zug unten. In einem Rahmen ist es unter Eigengewicht meist "
                        "negativ")],
            ],
        },
    },
    "schlitzblech": {
        "holz": HOLZENDE,
        "stabduebel": {
            "zeilen": [
                [T("Üblich"), T("⌀12 bis ⌀16 aus S235, das Holz ist vorgebohrt")],
                [T("Hintereinander"), T("mehrere in einer Reihe tragen je weniger, darum hilft eine "
                                        "Reihe mehr als eine Spalte mehr")],
            ],
        },
        "abstaende": STIFTABSTAENDE,
        "bleche": {
            "zeilen": [
                [T("Anzahl"), T("jedes Blech gibt zwei Scherfugen mehr, macht aber das Holz "
                                "dazwischen dünner")],
                [T("Schlitz"), T("geht über die ganze Höhe des Holzes, üblich 2 mm breiter als das "
                                 "Blech")],
                [T("Teilung"), T("gleichmässig bekommt jedes Blech gleich viel Holz. Weit daneben "
                                 "gibt die Norm keine Formel, und die App sagt es")],
            ],
        },
        "kombinationen": KOMBINATIONEN_AM_HOLZ,
    },
    "aussenbleche": {
        "holz": HOLZENDE,
        "bolzen": BOLZEN,
        "abstaende": STIFTABSTAENDE,
        "bleche": {
            "zeilen": [
                [T("Was"), T("zwei gleiche Bleche, je eines auf jeder Seite des Holzes. Jedes bekommt "
                             "die Hälfte")],
                [T("Üblich"), T("5 bis 10 mm dick; zusammen tragen sie meist viel mehr als das Holz")],
            ],
        },
        "kombinationen": KOMBINATIONEN_AM_HOLZ,
    },
    "lochblech": {
        "holz": HOLZENDE,
        "naegel": {
            "zeilen": [
                [T("Was"), T("Rillennägel, auf jeder Seite gleich viele an denselben Stellen. Reihen und "
                             "Spalten gelten je Seite")],
                [T("Länge"), T("voll trägt ein Nagel ab 9 Durchmessern im Holz, längs der Faser steigt es "
                               "bis 12. Zu lange kommen denen der anderen Seite zu nahe")],
                VORGEBOHRT,
                [T("Hintereinander"), T("mehrere in einer Reihe tragen je weniger, darum hilft eine "
                                        "Reihe mehr als eine Spalte mehr")],
            ],
        },
        "abstaende": {
            "zeilen": [
                [T("Eigene Abstände"), T("dürfen kleiner sein als die üblichen, aber nicht kleiner "
                                         "als die Mindestabstände: ein zu kleiner steht im Bild "
                                         "rot")],
                ["a_1", T("längs der Faser, von Nagel zu Nagel: ein Vielfaches des Lochrasters")],
                ["a_2", T("quer zur Faser, von Reihe zu Reihe: ebenso")],
                ["a_3", T("bis zum Hirnholz. Reissen die Blöcke mit den Nägeln aus, hilft hier am "
                          "meisten")],
                [T("Rand"), T("oben und unten ergibt er sich aus der Höhe des Holzes. Ohne "
                              "Querkraft und Moment darf er kleiner sein")],
            ],
        },
        "bleche": {
            "zeilen": [
                [T("Was"), T("zwei gleiche Lochbleche, je eines auf jeder Seite des Holzes. Jedes bekommt "
                             "die Hälfte")],
                [T("Üblich"), T("1.5 bis 3 mm dick, Löcher von 5 mm für Nägel ⌀4, im Raster von 20 mm. "
                                "Ab 2 mm tragen die Nägel mehr")],
                [T("Baustahl"), T("Lochbleche sind oft aus S250GD. Seine Zugfestigkeit von 330 N/mm² ist "
                                  "kleiner als die von S235: beide Werte am Material eintragen")],
            ],
        },
        "kombinationen": KOMBINATIONEN_AM_HOLZ,
    },
    "laschenstoss": {
        "holz": {
            "zeilen": [
                [T("Mitte des Stosses"), T("dort gelten V, N und M. Bis zu den Bolzen kommt das Moment "
                                           "V · z dazu. Gerechnet ist eine Seite, die andere ist "
                                           "gleich")],
                *HOLZENDE["zeilen"][1:],
            ],
        },
        "laschen": {
            "zeilen": [
                [T("Was"), T("zwei gleiche Laschen aus Holz, so hoch wie der Stab, je eine auf jeder "
                             "Seite. Jede bekommt die Hälfte")],
                [T("Üblich"), T("je halb so dick wie der Stab. Unter Zug braucht es oft mehr: die "
                                "Bolzen ziehen an der Innenseite der Lasche und biegen sie")],
            ],
        },
        "bolzen": BOLZEN,
        "abstaende": STIFTABSTAENDE,
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte in der Mitte des Stosses")],
                ["V", T("die Querkraft, positiv, wenn sie mit dem Hebelarm z Zug unten macht")],
                ["N", T("die Normalkraft, Zug ist positiv. Auch ein Druck geht ganz über die Bolzen, "
                        "nicht von Stab zu Stab")],
                ["M", T("ein Moment, positiv mit Zug unten")],
                KOMBINATIONEN_AM_HOLZ["zeilen"][-1],
            ],
        },
    },
    "nagelstoss": {
        "holz": {
            "zeilen": [
                [T("Mitte des Stosses"), T("dort gelten V, N und M. Bis zu den Nägeln kommt das Moment "
                                           "V · z dazu. Gerechnet ist eine Seite, die andere ist "
                                           "gleich")],
                *HOLZENDE["zeilen"][1:],
            ],
        },
        "laschen": {
            "zeilen": [
                [T("Was"), T("zwei gleiche Laschen aus Holz, so hoch wie der Stab, je eine auf jeder "
                             "Seite. Jede bekommt die Hälfte")],
                [T("Üblich"), T("mindestens 9 Nageldurchmesser dick, sonst tragen die Nägel weniger. "
                                "Unter Zug braucht es oft mehr: die Nägel ziehen an der Innenseite der "
                                "Lasche und biegen sie")],
            ],
        },
        "naegel": {
            "zeilen": [
                [T("Was"), T("auf jeder Seite gleich viele, an denselben Stellen. Reihen und Spalten "
                             "gelten je Lasche und je Seite des Stosses")],
                [T("Länge"), T("die Lasche und mindestens 9 Durchmesser im Stab. Zu lange kommen denen der "
                               "anderen Seite zu nahe")],
                [T("Schaft"), T("mit Rillen trägt ein Nagel ohne Vorbohrung längs der Faser etwas mehr, "
                                "vorgebohrt etwas weniger")],
                VORGEBOHRT,
                [T("Hintereinander"), T("mehrere in einer Reihe tragen je weniger, darum hilft eine "
                                        "Reihe mehr als eine Spalte mehr")],
            ],
        },
        "abstaende": {
            "zeilen": [
                [T("Eigene Abstände"), T("dürfen kleiner sein als die üblichen, aber nicht kleiner "
                                         "als die Mindestabstände: ein zu kleiner steht im Bild "
                                         "rot")],
                ["a_1", T("längs der Faser, von Nagel zu Nagel")],
                ["a_2", T("quer zur Faser, von Reihe zu Reihe")],
                ["a_3", T("bis zum Hirnholz. Reissen die Blöcke mit den Nägeln aus, hilft hier am "
                          "meisten")],
                STIFTABSTAENDE["zeilen"][-1],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte in der Mitte des Stosses")],
                ["V", T("die Querkraft, positiv, wenn sie mit dem Hebelarm z Zug unten macht")],
                ["N", T("die Normalkraft, Zug ist positiv. Auch ein Druck geht ganz über die Nägel, "
                        "nicht von Stab zu Stab")],
                ["M", T("ein Moment, positiv mit Zug unten")],
                KOMBINATIONEN_AM_HOLZ["zeilen"][-1],
            ],
        },
    },
    "gekreuzt": {
        "holz": {
            "zeilen": [
                [T("Der Stab"), T("das Holz, das hier endet: V, N und M sind seine Kräfte, im "
                                  "Schnittpunkt der beiden Achsen. Dort liegt auch die Mitte der "
                                  "Bolzen")],
                *HOLZENDE["zeilen"][1:],
            ],
        },
        "zweites": {
            "zeilen": [
                [T("Was"), T("das Holz, an dem der Stab hängt. Es läuft auf beiden Seiten weiter")],
                [T("Winkel"), T("vom Stab aus nach oben gedreht. Bei 90° drückt der Bolzen hier quer "
                                "zur Faser, wenn er im Stab längs drückt: das trägt weniger")],
                [T("Querzug"), T("zieht der Stab quer zur Faser, reisst er dieses Holz auf. Sitzen "
                                 "die Bolzen weit genug vom gezogenen Rand weg, braucht es "
                                 "keine Verstärkung")],
            ],
        },
        "bolzen": BOLZEN,
        "abstaende": {
            "zeilen": [
                [T("Zwei Hölzer"), T("die Abstände müssen in beiden stimmen. Darum sind die üblichen "
                                     "in beide Richtungen gleich")],
                *STIFTABSTAENDE["zeilen"],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte am Ende des Stabs")],
                ["V", T("die Querkraft des Stabs, quer zu seiner Faser")],
                ["N", T("die Normalkraft des Stabs, Zug ist positiv")],
                ["M", T("ein Moment, das die Bolzen drehen; in einem Gelenk null")],
                KOMBINATIONEN_AM_HOLZ["zeilen"][-1],
            ],
        },
    },
    "schwelle": {
        "stuetze": {
            "zeilen": [
                [T("Stirn"), T("die Stütze drückt mit ihrer Stirn längs der Faser: dort trägt sie viel "
                               "mehr als die Schwelle quer dazu")],
                [T("Breite"), T("ist eines der Hölzer schmaler, drückt es nur dort, wo beide liegen")],
            ],
        },
        "schwelle": {"zeilen": [VORHOLZ, *QUERDRUCK]},
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination der Bemessungswert in der Achse der Stütze")],
                ["N", T("die Normalkraft, Druck ist negativ. Zug hebt die Stütze ab: das prüft die App "
                        "nicht und sagt es")],
            ],
        },
    },
    "holzauflager": {
        "traeger": {
            "zeilen": [
                [T("Was"), T("der Träger, der hier endet oder durchläuft. Geprüft ist nur sein "
                             "Auflager, nicht seine Biegung im Feld")],
            ],
        },
        "auflager": {
            "zeilen": [
                [T("Unterlage"), T("einen Unterzug drückt der Träger quer zur Faser, eine Stütze an "
                                   "ihrer Stirn")],
                [T("Überstand"), T("geht der Träger mindestens 100 mm über das Auflager hinaus, trägt "
                                   "Vollholz mehr")],
                *QUERDRUCK,
            ],
        },
        "ausklinkung": {
            "zeilen": [
                [T("Unten"), T("an der Ecke zieht die Auflagerkraft das Holz quer zur Faser auf. Schon "
                               "eine kleine Ausklinkung kostet darum viel")],
                [T("Oben"), T("hier drückt das Auflager die Ecke zusammen: es zählt nur, dass der "
                              "Träger weniger hoch ist")],
                [T("Verstärkung"), T("etwa Vollgewindeschrauben dicht an der Ecke, senkrecht zur "
                                     "Faser. Ihren Widerstand gibt der Hersteller an")],
                [T("Grenzen"), T("die Norm rechnet nur Ausklinkungen bis zur halben Höhe, mit der "
                                 "Auflagerkraft höchstens 0.4 · h neben der Ecke")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination der Bemessungswert der ganzen Kraft, die der Träger hier "
                             "abgibt")],
                ["V", T("nach unten positiv. Eine, die den Träger abhebt, prüft die App nicht und sagt "
                        "es")],
            ],
        },
    },
    "vollgewinde": {
        "nebentraeger": {
            "zeilen": [
                [T("Feuchteklasse"), T("durch das Hirnholz dürfen Schrauben nur in den Klassen 1 und 2")],
                [T("Gegen Querzug"), T("reichen die Schrauben über weniger als 70 % der Höhe, kann das Holz "
                                       "aufreissen: dann braucht es eine Verstärkung, etwa Schrauben quer zur "
                                       "Faser neben dem Anschluss")],
            ],
        },
        "haupttraeger": {
            "zeilen": [
                VERDREHEN,
                BUENDIG,
            ],
        },
        "schrauben": {
            "zeilen": [
                [T("Winkel"), T("je steiler die Schrauben, desto mehr Querkraft tragen sie; je flacher, desto "
                                "weiter liegt ihr Gewinde hinter dem Hirnholz")],
                [T("Gewinde"), T("die Schraube braucht mindestens beide Längen zusammen. Am meisten trägt sie, "
                                 "wo sie in beiden Hölzern gleich gut hält")],
                [T("Nur nach Norm"), T("die SIA 265 verlangt, dass die Schraube nicht reisst und nicht knickt, "
                                       "nennt aber keinen Widerstand dafür. Dieser Nachweis bleibt offen")],
                [T("Nach Datenblatt"), T("die Widerstände der Schraube und ihre kleineren Abstände stehen in "
                                         "ihrer Zulassung")],
            ],
        },
        "anordnung": {
            "zeilen": [
                [T("Gekreuzt"), T("eine Schraube des Paars zieht, die andere drückt: zusammen tragen sie wie ein "
                                  "kleines Fachwerk")],
                [T("Nur auf Zug"), T("die Schrauben ziehen die Hölzer aneinander, den Rest trägt der Druck in "
                                     "der Fuge. Abheben hält das nicht")],
                [T("In der Höhe"), T("die Schrauben gehen in der Mitte des Nebenträgers durch die Fuge")],
            ],
        },
        "kombinationen": KOMBINATIONEN_IN_DER_FUGE,
    },
    "versatz": {
        "strebe": {
            "zeilen": [
                [T("Winkel"), T("zwischen den Achsen der beiden Hölzer. Je flacher die Strebe, desto "
                                "mehr schiebt sie das Holz davor weg")],
                [T("Breite"), T("ist eines der Hölzer schmaler, drückt es nur dort, wo beide liegen")],
            ],
        },
        "gurt": {
            "zeilen": [
                [T("Vorholz"), T("das Holz zwischen dem Einschnitt und dem Ende des Gurts. Ist es zu "
                                 "kurz, schert es ab; die Norm verlangt mindestens 150 mm")],
                [T("Restquerschnitt"), T("unter dem Einschnitt bleibt weniger Holz für den Zug, den "
                                         "die Strebe in den Gurt bringt")],
            ],
        },
        "einschnitt": {
            "zeilen": [
                [T("Einfach"), T("die Stirn halbiert den stumpfen Winkel zwischen Strebe und Gurt: so "
                                 "drückt sie auf beide Hölzer gleich schräg")],
                [T("Doppelt"), T("die hintere Stirn steht rechtwinklig zur Strebe. Beide drücken "
                                 "zusammen, dafür müssen sie genau passen")],
                [T("Grenzen"), T("ein einfacher Einschnitt geht höchstens auf ein Viertel der Höhe, bei "
                                 "steilen Streben auf ein Sechstel")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination der Bemessungswert in der Achse der Strebe")],
                ["N", T("die Normalkraft, Druck ist negativ. Zug zieht die Strebe heraus: das prüft die "
                        "App nicht und sagt es")],
            ],
        },
    },
    "balkenschuh": {
        "nebentraeger": {
            "zeilen": [
                [T("Lage"), T("er liegt auf dem Boden des Schuhs. Eine Last nach unten drückt ihn hinein, nur "
                              "eine, die abhebt, zieht an den Nägeln")],
                [T("Gegen Querzug"), T("eine Verstärkung gilt für beide Träger. Am Hauptträger braucht es sie, "
                                       "wo die Nägel über weniger als 70 % seiner Höhe reichen")],
            ],
        },
        "haupttraeger": {
            "zeilen": [
                VERDREHEN,
                BUENDIG,
                [T("Querzug"), T("die Nägel ziehen den Hauptträger nach unten. Je höher der oberste sitzt, "
                                 "desto weniger reisst das Holz auf")],
            ],
        },
        "schuh": {
            "zeilen": [
                [T("Höhe"), T("mindestens zwei Drittel des Nebenträgers, sonst kann er sich im Schuh "
                              "verdrehen")],
                WERT_IM_DATENBLATT,
                [T("Nach oben und längs"), T("viele Schuhe tragen auch dort etwas. Ohne Angabe bleibt es "
                                             "null, und eine solche Kraft bleibt offen")],
                [T("Datenblatt"), T("Produkt, Grösse und Nagelung gehören dazu: voll oder nur zum Teil genagelt "
                                    "macht einen grossen Unterschied")],
            ],
        },
        "kombinationen": KOMBINATIONEN_IN_DER_FUGE,
    },
    "winkelverbinder": {
        "oben": {
            "zeilen": [
                [T("Lage"), T("es liegt quer auf dem unteren. Eine Last nach unten geht direkt ins untere Holz, "
                              "die Winkel halten nur, was abhebt oder schiebt")],
                [T("Gegen Querzug"), T("hebt das Holz ab, ziehen die Nägel beide Hölzer quer zur Faser "
                                       "auseinander. Die Verstärkung gilt für beide")],
            ],
        },
        "unten": {
            "zeilen": [
                [T("Druck"), T("die Fläche ist b mal b_2, ohne Zuschlag für das Holz daneben. Genauer rechnet es "
                               "das Trägerauflager")],
            ],
        },
        "winkel": {
            "zeilen": [
                [T("Zwei"), T("einander gegenüber halten sie das Holz in der Mitte. Ein einzelner zieht daneben: "
                              "dann muss etwas anderes das Verdrehen halten")],
                WERT_IM_DATENBLATT,
                [T("Je Winkel"), T("nennt das Datenblatt den Wert für ein Paar, gibt man die Hälfte ein")],
                [T("Nägel nach unten"), T("sie stecken von oben im unteren Holz. Reichen sie über weniger als "
                                          "70 % seiner Höhe, braucht es beim Abheben eine Verstärkung")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte in der Fuge")],
                ["V", T("was das obere Holz nach unten drückt; negativ, wo es abhebt")],
                ["N", T("was es längs seiner Achse schiebt, in beiden Richtungen gleich")],
            ],
        },
    },
    "stuetzenfuss": {
        "platte": {
            "zeilen": [
                [T("Dicke"), T("eine dünne Platte biegt sich neben Flansch und Steg weg und drückt "
                               "dort nicht: je dicker, desto grösser die Fläche, die trägt")],
                [T("Über die Naht"), T("die Kehlnaht trägt den ganzen Druck")],
                [T("Über Kontakt"), T("das Ende der Stütze muss eben aufliegen; die Naht hält dann "
                                      "V, mindestens aber 2.5 % des Drucks quer dazu")],
            ],
        },
        "beton": FUSS_BETON,
        "vom_knoten": FUSS_VOM_KNOTEN,
        "schub": {
            "zeilen": [
                *FUSS_SCHUB,
                [T("Moment"), T("die Knagge gibt V tiefer ab, als es ankommt. Der Druck rückt darum "
                                "ein wenig neben die Mitte; ist er zu klein dafür, braucht es "
                                "Anker")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte an der Unterkante der Fussplatte")],
                ["V", T("die Querkraft; ihr Vorzeichen spielt keine Rolle")],
                ["N", T("die Normalkraft, Druck ist negativ. Zug braucht Anker im Beton: dafür gibt "
                        "es den eingespannten Stützenfuss")],
            ],
        },
    },
    "einspannung": {
        "platte": {
            "zeilen": [
                [T("Länge"), T("in der Richtung des Stegs. Je länger, desto weiter aussen stehen die "
                               "Anker und desto weniger ziehen sie – aber desto mehr biegt sich die "
                               "Platte")],
                [T("Dicke"), T("sie muss zwei Dinge halten: den Druck neben dem einen Flansch und den "
                               "Zug der Anker neben dem anderen")],
            ],
        },
        "anker": {
            "zeilen": [
                [T("Gerippter Stab"), T("ein Betonstahl mit Gewinde, der gerade im Fundament steckt und "
                                        "neben einem Stab der Bewehrung liegt. Er braucht viel Tiefe: "
                                        "der Stahl muss fliessen, bevor er aus dem Beton reisst")],
                [T("Nach Datenblatt"), T("für ein Produkt. Sein Widerstand gilt für Stahl und Beton "
                                         "zusammen und hängt an Abständen und Rändern")],
                [T("Ankerschraube"), T("geprüft ist nur ihr Gewinde. Was sie im Beton hält, bleibt "
                                       "offen: SIA 262 und SIA 263 sagen es nicht")],
                [T("Wo"), T("ausserhalb des Flanschs und nicht breiter als er: nur so trägt die Platte "
                            "ihren Zug zur Stütze")],
            ],
        },
        "beton": FUSS_BETON,
        "vom_knoten": FUSS_VOM_KNOTEN,
        "schub": {
            "zeilen": [
                *FUSS_SCHUB,
                [T("Moment"), T("die Knagge gibt V tiefer ab, als es ankommt: was daraus entsteht, "
                                "kommt zu M dazu")],
                [T("Anker"), T("sie halten nur Zug, nie V")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte an der Unterkante der Fussplatte")],
                ["V", T("die Querkraft längs des Stegs; ihr Vorzeichen spielt keine Rolle")],
                ["N", T("die Normalkraft, Druck ist negativ. Der kleinste Druck gibt oft den grössten "
                        "Zug in den Ankern: es braucht auch diese Kombination")],
                ["M", T("das Moment um die starke Achse; sein Vorzeichen spielt keine Rolle, weil auf "
                        "beiden Seiten gleich viele Anker stehen")],
            ],
        },
    },
    "stahlauflager": {
        "bauteile": {
            "zeilen": [
                [T("Träger"), T("ein I-Profil, ohne Rippen über dem Auflager")],
                [T("Steg"), T("er leitet die Auflagerkraft ein. Reicht er nicht, hilft eine längere Platte oder "
                              "ein Träger mit dickerem Steg")],
            ],
        },
        "platte": {
            "zeilen": [
                [T("Dicke"), T("neben dem Steg biegen sich Flansch und Platte weg: je dicker die Platte, desto "
                               "breiter drückt sie")],
                [T("Länge"), T("der Träger verdreht sich und drückt vorn mehr als hinten. Gerechnet ist mit den "
                               "vorderen zwei Dritteln")],
                [T("Überstand"), T("geht der Träger hinter der Platte weiter, trägt sein Steg mehr: am Ende weicht "
                                   "er früher aus")],
            ],
        },
        "beton": {
            "zeilen": [
                [T("Mörtel"), T("er zählt mit 60 % seiner Festigkeit und ist oft schwächer als der "
                                "Beton darunter")],
                [T("Randabstand"), T("liegt die Platte nahe an der Kante, trägt der Beton unter ihr kaum mehr als "
                                     "f_cd, und die Kante kann abplatzen")],
                [T("Am Rand"), T("liegt die Platte quer zum Träger nicht in der Mitte, zählt für B der doppelte "
                                 "Abstand von ihrer Achse zum näheren Rand")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte am Auflager")],
                ["V", T("die Auflagerkraft, nach unten positiv. Hebt der Träger ab, braucht es Anker im Beton")],
                ["N", T("die Kraft längs des Trägers. Sie hält nur die Reibung, mit der Auflagerkraft derselben "
                        "Kombination")],
            ],
        },
    },
    "holzstuetze": {
        "stuetze": {"zeilen": [FEUCHTE_AM_FUSS]},
        "platte": {
            "zeilen": [
                [T("Wozu"), T("die Stirn des Holzes trägt mehr als der Mörtel: die Platte verteilt den Druck")],
                [T("Dicke"), T("je dicker, desto weiter drückt sie neben der Stütze. Eine dünne biegt sich, und "
                               "nur die Mitte trägt")],
            ],
        },
        "beton": FUSS_BETON,
        "halt": {"zeilen": [*HOLZFUSS_HALT,
                            [T("Zusammen"), T("Querkraft und Zug zählen am selben Produkt zusammen. Manches "
                                              "Datenblatt lässt mehr zu")]]},
        "kombinationen": KOMBINATIONEN_AUF_BETON,
    },
    "schwellebeton": {
        "schwelle": {
            "zeilen": [
                [T("Streifen"), T("die Kräfte gelten für diese Länge. Mit 1000 mm sind es Kräfte je Meter")],
                FEUCHTE_AM_FUSS,
            ],
        },
        "beton": {
            "zeilen": [
                [T("Mörtel"), T("er zählt mit 60 % seiner Festigkeit. Meist ist trotzdem das Holz schwächer: quer "
                                "zur Faser trägt es wenig")],
            ],
        },
        "halt": {"zeilen": [*HOLZFUSS_HALT,
                            [T("Abstand der Anker"), T("im Streifen zählen so viele Anker, wie ihr Abstand "
                                                       "hineinpasst, auch Bruchteile")]]},
        "kombinationen": KOMBINATIONEN_AUF_BETON,
    },
    "betonierfuge": {
        "fuge": {"zeilen": FUGE},
        "staebe": {
            "zeilen": [
                *FUGENSTAEBE,
                [T("Ohne"), T("dann halten nur Haftung und Druck. Das bricht ohne Vorwarnung: nur für kleine "
                              "Kräfte")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte für einen Streifen")],
                ["V", T("die Kraft in der Fuge; ihr Vorzeichen spielt keine Rolle")],
                ["N", T("die Kraft quer zur Fuge, Druck ist negativ. Druck hilft der Reibung: es braucht auch die "
                        "Kombination mit dem kleinsten")],
            ],
        },
    },
    "bewehrungsanschluss": {
        "fuge": {"zeilen": FUGE},
        "staebe": {
            "zeilen": [
                *FUGENSTAEBE,
                [T("Länge oben"), T("dort übergreifen sie mit der Bewehrung der Wand: gerade, gleich dick und "
                                    "gleich verteilt")],
                [T("Stahl könnte fliessen"), T("ja, wo sich im Tragwerk ein Fliessgelenk bilden darf oder man es "
                                               "nicht ausschliessen kann: der Stoss muss dann das 1.2-Fache halten")],
                [T("Unfallgefahr"), T("aus dem Fundament ragende Stäbe brauchen auf der Baustelle einen Schutz, etwa "
                                      "Haken oder Kappen")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte für einen Streifen")],
                ["V", T("die Kraft in der Fuge; ihr Vorzeichen spielt keine Rolle")],
                ["N", T("die Kraft quer zur Fuge, Druck ist negativ. Druck hilft der Reibung: es braucht auch die "
                        "Kombination mit dem kleinsten")],
                ["M", T("das Moment um die Mitte der Dicke; sein Vorzeichen spielt keine Rolle, weil beide Lagen "
                        "gleich sind")],
            ],
        },
    },
    "konsole": {
        "konsole": {
            "zeilen": [
                [T("Kurz"), T("eine Konsole ist kurz, wo die Last näher an der Stütze steht, als die Konsole hoch ist. "
                              "Sonst ist sie ein Kragarm")],
                [T("Höhe"), T("je höher, desto steiler die Strebe und desto kleiner der Zug oben")],
                [T("Vorn"), T("unten darf sie abgeschrägt sein; vorn bleibt sie mindestens halb so hoch")],
            ],
        },
        "last": {
            "zeilen": [
                [T("Abstand"), T("bis zur Mitte der Lagerplatte. Verdreht sich der Träger darauf, steht die Last "
                                 "weiter vorn: dann den grösseren Abstand eingeben")],
                [T("Lagerplatte"), T("wie lang und breit das Lager drückt, etwa ein Elastomer")],
            ],
        },
        "zugband": {
            "zeilen": [
                [T("Stäbe"), T("oben in einer Lage. Eine liegende Schlaufe zählt als zwei Stäbe")],
                [T("Ende"), T("mit Haken sind sie auf beiden Seiten abgebogen. Eine liegende Schlaufe biegt auch ab "
                              "und zählt wie ein Haken")],
                [T("In der Stütze"), T("die Länge zählt ab der Konsole. Geht das Zugband auf der anderen Seite weiter, "
                                       "die ganze Dicke der Stütze eingeben")],
                [T("Bügel"), T("darunter braucht es liegende Bügel, zusammen etwa ein Viertel des Zugbands")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte auf der Lagerplatte")],
                ["V", T("die Last, nach unten positiv")],
                ["N", T("die Kraft waagrecht, aus Reibung am Lager, Temperatur und Schwinden. Wo man sie nicht kennt, "
                        "rechnet man oft mit einem Fünftel der Last")],
            ],
        },
    },
    "betonauflager": {
        "traeger": {
            "zeilen": [
                [T("Nase"), T("was am Ende über der Ausklinkung vom Träger bleibt. Je höher sie ist, desto kleiner der "
                              "Zug in ihr")],
                [T("Länge"), T("hinter dem Lager müssen die Stäbe noch Platz haben, um ihre Kraft abzugeben")],
            ],
        },
        "lager": {
            "zeilen": [
                [T("Abstand"), T("so klein wie möglich: er dreht an der Nase. Verschiebt sich das Lager oder verdreht "
                                 "sich der Träger, den grösseren Abstand eingeben")],
                [T("Lagerplatte"), T("wie lang und breit das Lager drückt, etwa ein Elastomer")],
            ],
        },
        "nase": {
            "zeilen": [
                [T("Stäbe"), T("unten in der Nase, in einer Lage. Eine liegende Schlaufe zählt als zwei Stäbe")],
                [T("Im Träger"), T("sie gehen gerade weiter und müssen hinter den Bügeln noch lang genug sein")],
                [T("Bügel"), T("in der Nase braucht es dazu liegende Bügel, zusammen etwa ein Viertel des Zugbands")],
            ],
        },
        "aufhaengung": {
            "zeilen": [
                [T("Wozu"), T("gleich hinter der Ausklinkung tragen sie die ganze Auflagerkraft vom unteren Rand des "
                              "Trägers nach oben")],
                [T("Lage"), T("dicht an der Ausklinkung und dicht beieinander: liegt ihre Mitte weiter hinten, wächst "
                              "der Zug in der Nase")],
                [T("Dazu"), T("die Bügel für die Querkraft des Trägers sind andere; sie beginnen dahinter")],
            ],
        },
        "unten": {
            "zeilen": [
                [T("Welche"), T("die Stäbe unten im Träger, die bis zur Ausklinkung reichen")],
                [T("Ende"), T("bis zur Stirne ist wenig Platz: meist brauchen sie Haken oder liegende Schlaufen")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte am Lager")],
                ["V", T("die Auflagerkraft, positiv, wenn der Träger aufliegt")],
                ["N", T("die Kraft waagrecht, aus Reibung am Lager, Temperatur und Schwinden. Wo man sie nicht kennt, "
                        "rechnet man oft mit einem Fünftel der Last")],
            ],
        },
    },
    "ankerplatte": {
        "blech": {
            "zeilen": [
                [T("Blech"), T("steht senkrecht auf der Platte, in ihrer Mitte. Daran hängt der Träger, etwa mit "
                               "Schrauben: die prüft ein Fahnenblech")],
                [T("Abstand der Querkraft"), T("je weiter vor der Platte sie angreift, desto mehr ziehen die oberen "
                                               "Bolzen")],
            ],
        },
        "platte": {
            "zeilen": [
                [T("Dicke"), T("sie bringt den Zug der Bolzen zum Blech und drückt an dessen Ende auf den Beton: "
                               "beides will eine dicke Platte")],
                [T("Lage"), T("bündig mit der Oberfläche des Betons, einbetoniert")],
            ],
        },
        "bolzen": {
            "zeilen": [
                [T("Bolzen"), T("mit Kopf, auf die Rückseite geschweisst: zwei Reihen, in jeder gleich viele")],
                [T("Länge"), T("sie zählt am meisten: der Beton bricht als Kegel aus, und doppelt so tief trägt er "
                               "fast dreimal so viel")],
                [T("Kopf"), T("Durchmesser und Höhe aus dem Datenblatt")],
            ],
        },
        "beton": {
            "zeilen": [
                [T("Ränder"), T("nahe an einer Kante bricht der Beton viel früher aus. Weit weg heisst: über zehnmal "
                                "so weit, wie die Bolzen tief sind")],
                [T("Gerissen"), T("ein Riss durch die Bolzen nimmt dem Beton rund ein Drittel. Ungerissen gilt nur, wo "
                                  "er immer gedrückt ist")],
                [T("Quelle"), T("für den Beton nennt keine Norm des SIA eine Formel. Gerechnet ist nach der "
                                "SN EN 1992-4, aus zweiter Hand")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte am Blech")],
                ["V", T("die Querkraft längs der Platte, nach unten positiv")],
                ["N", T("Zug von der Wand weg positiv, auf der Höhe der Mitte der Platte")],
            ],
        },
    },
    "koecher": {
        "stuetze": {
            "zeilen": [
                [T("Stütze"), T("vorgefertigt, rechteckig. Die Höhe liegt in der Richtung, in der sie sich neigt")],
                [T("Beton"), T("der des Köchers. Der Beton der Stütze ist mindestens so fest")],
            ],
        },
        "koecher": {
            "zeilen": [
                [T("Schalung"), T("rau heisst verzahnt, an der Stütze und am Köcher. Dann reicht eine kleinere Tiefe, "
                                  "und unten braucht es keine Ringe")],
                [T("Tiefe"), T("sie zählt am meisten: doppelt so tief, und die Kräfte im Köcher sind halb so gross")],
                [T("Mörtelfuge"), T("der Verguss, Beton oder Mörtel, rund um die Stütze und unter ihr. Er trägt hier "
                                    "nur 60 % seiner Festigkeit")],
            ],
        },
        "ringe": {
            "zeilen": [
                [T("Ringe"), T("sie bringen die Kraft der Stütze in die Längswände, und in der Querwand halten sie "
                               "deren Biegung")],
                [T("Lage"), T("oben und unten je in einem Drittel der Tiefe, gleichmässig verteilt")],
            ],
        },
        "senkrecht": {
            "zeilen": [
                [T("Stäbe"), T("sie halten den Köcher auf der Fundamentplatte. Gezählt sind die auf einer Seite: in "
                               "der Querwand und ihren Ecken")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination die Bemessungswerte am oberen Rand des Köchers")],
                ["V", T("die Querkraft der Stütze")],
                ["N", T("Druck negativ. Je weniger Druck, desto tiefer muss sie stecken")],
                ["M", T("das Moment der Stütze; auf welche Seite, ist gleich")],
            ],
        },
    },
    "stahlknoten": {
        "stuetze": {
            "zeilen": [
                [T("Profil"), T("dasselbe wie in den Verbindungen, die an ihr sitzen, und derselbe Stahl")],
                [T("Stütze endet"), T("über dem Knoten ist dann nichts, und die Kombinationen sind die der "
                                      "Anschlüsse")],
            ],
        },
        "anschluesse": {
            "zeilen": [
                [T("Was"), T("Verbindungen aus diesem Projekt: Fahnenblech, kurze Stirnplatte, Winkelanschluss, Stab "
                             "oder Rohr an Knotenblech oder Rahmenknoten. Jede weist sich bei sich nach")],
                [T("Seite"), T("wie in der Ansicht auf den Steg der Stütze: links und rechts sind ihre Flansche, vorn "
                               "und hinten ihr Steg")],
                [T("Höhe z"), T("wo die Achse des Trägers sitzt, bei einer Strebe ihre Systemlinie an der Stütze. "
                                "Null ist, wo man will")],
                [T("Blech am Steg"), T("biegt ihn zwischen den Flanschen: eine Strebe gehört darum an den Flansch, wo "
                                       "es geht")],
                [T("Zweimal dieselbe"), T("geht: etwa derselbe Träger links und rechts")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination, was in der Stütze gleich über dem obersten Anschluss wirkt")],
                [T("Name"), T("die Kräfte der Anschlüsse kommen aus ihrer Kombination mit demselben Namen. Aus einem "
                              "Balkensystem zählt der Name, den sie dort hat")],
                ["V", T("nach rechts positiv")],
                ["N", T("Druck negativ")],
                ["M", T("mit Zug am rechten Flansch positiv")],
                [T("Aus dem Balkensystem"), T("den Anfang der Stütze über dem Knoten wählen, von unten nach oben "
                                              "gezeichnet: dann stimmen die Vorzeichen")],
            ],
        },
    },
    "freierknoten": {
        "teile": {
            "zeilen": [
                [T("Teil", zusammenhang="knoten"),
                 T("ein Stab oder ein Blech, gerade, mit einem Anfang und einem Ende. Ein Stab reicht nur "
                   "so weit, wie er im Bild zu sehen sein soll")],
                [T("Lage"), T("wo die Mitte seines Querschnitts anfängt: x nach rechts, y vom Betrachter weg, z nach "
                              "oben")],
                [T("Richtung"), T("α ist die Steigung, φ die Drehung im Grundriss. Mit α = 90° steht eine Stütze, ihr "
                                  "Steg in der Bildebene")],
                [T("Um die Achse"), T("ρ dreht den Querschnitt: ein Blech, das ungedreht steht, liegt mit "
                                    "ρ = 90° flach")],
                [T("Berühren"), T("Teile, die verbunden sind, liegen aneinander. Ein Blech von 12 mm neben einem von "
                                  "10 mm steht darum 11 mm daneben")],
            ],
        },
        "fugen": {
            "zeilen": [
                [T("Naht"), T("läuft an den gewählten Kanten des ersten Teils, beidseitig, und nur, wo dort das zweite "
                              "anliegt")],
                [T("Schrauben"), T("gehen durch beide Teile. Ihr Bild misst sich am ersten: x ab seinem Anfang, e "
                                   "neben seiner Achse")],
                [T("Zwei Wege"), T("hängt ein Teil doppelt, sagt das Gleichgewicht allein nicht, wie viel wo "
                                   "durchgeht. Diese Fugen bleiben offen")],
            ],
        },
        "enden": {
            "zeilen": [
                [T("Gehalten"), T("ein Ende, meist das untere der Stütze. Es nimmt alles auf, was an den anderen "
                                  "wirkt")],
                [T("Kombinationen"), T("ihre V, N und M wirken am gewählten Ende")],
                [T("Gelenk"), T("wo ein Träger gelenkig sitzt, ist sein Moment null. Dort gelten V und N: der Abstand "
                                "vom Ende rückt sie bis zum Gelenk")],
                [T("Weitere Kräfte"), T("an den übrigen Enden, je zu einer Kombination")],
                [T("Vorzeichen"), T("in den Achsen des Teils: N zieht positiv, V_z drückt nach unten, M_y zieht "
                                    "unten")],
            ],
        },
        "kombinationen": {
            "zeilen": [
                [T("Was"), T("je Kombination, was am gewählten Ende wirkt, in den Achsen dieses Teils")],
                ["V", T("die Querkraft in der Höhe des Querschnitts, nach unten positiv")],
                ["N", T("Zug positiv")],
                ["M", T("mit Zug unten positiv")],
                [T("Gleichgewicht"), T("was in der Stütze weitergeht, etwa die Last von oben, gehört als weitere Kraft "
                                       "an ihr oberes Ende")],
            ],
        },
    },
}
