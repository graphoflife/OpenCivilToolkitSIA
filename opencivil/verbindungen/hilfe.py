"""
opencivil/verbindungen/hilfe.py -- die Hilfe je Kapitel der Maske einer Verbindung.

VERANTWORTUNG:
Was hinter dem Fragezeichen eines Kapitels steht: was seine Zahlen heissen
und woher die Vorgaben kommen. Was die Oberfläche dazu setzt, steht dort.
"""

from __future__ import annotations

from typing import Dict

from opencivil.core.sprache import T

HILFE: Dict[str, dict] = {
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
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte am Ende des Trägers")],
            ["V", T("die Querkraft; ihr Vorzeichen spielt keine Rolle")],
            ["N", T("die Normalkraft, Zug ist positiv. Unter Druck prüft die App das Knicken des "
                    "Blechs nicht und sagt es")],
        ],
    },
}
