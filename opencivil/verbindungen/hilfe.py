"""
opencivil/verbindungen/hilfe.py -- was die Hilfe mehrerer Arten einer Verbindung teilt.

VERANTWORTUNG:
Was hinter dem Fragezeichen eines Kapitels steht, sagt jede Art selbst
(:attr:`~opencivil.verbindungen.bauteil.Verbindung.HILFE`): was seine Zahlen
heissen und woher die Vorgaben kommen. Hier stehen die Kapitel und Zeilen, die
bei mehreren gleich sind.
"""

from __future__ import annotations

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
KNOTENBLECH = {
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
KNOTENBLECH_KRAFT = {
    "zeilen": [
        [T("Was"), T("je Kombination die Bemessungswerte der Kraft im Stab")],
        ["N", T("die Normalkraft, Zug ist positiv. Unter Druck knickt vielleicht das Blech vor dem Stab: das ist "
                "gerechnet, wo der Stab es beidseits fasst. Das Knicken des Stabs prüft die App nicht")],
    ],
}
