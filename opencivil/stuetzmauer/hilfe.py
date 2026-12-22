"""
opencivil/stuetzmauer/hilfe.py -- was hinter dem Fragezeichen einer Stützmauer steht.

VERANTWORTUNG:
Die Hilfe je Kapitel der Maske einer Stützmauer, je mit ihren Zeilen. Die
Seite zeigt sie nur (web/js/stuetzmauer.js, ``katalog.stuetzmauer.hilfe``),
wie beim Erddruck (:mod:`opencivil.erddruck.hilfe`). Jede Zahl darin ist
die Konstante, mit der der Kern rechnet.
"""

from __future__ import annotations

from typing import Dict

from opencivil.core.sprache import T, normstelle
from opencivil.geotechnik import erddruck as regeln
from opencivil.stuetzmauer.bauteil import REFERENZ_GAMMA_INF
from opencivil.stuetzmauer.herleitung import (
    REFERENZ_ERHOEHT, REFERENZ_REIBUNG, REFERENZ_ZUSCHLAG,
)
from opencivil.stuetzmauer.fugen import REFERENZ_FUGE
from opencivil.stuetzmauer.kraefte import Beiwerte

_BEIWERTE = Beiwerte()

#: Was unter «Erddruck» für beide Bauarten gilt.
_ERDDRUCK = [
    [T("Standsicherheit"), T("in der Regel aktiv: die Mauer darf sich etwas bewegen")],
    [T("Beton und Gebrauch"), T("in der Regel mindestens erhöht aktiv, weil hinter der "
                                "Mauer verdichtet wird ({stelle}); im Beton mit γ_G,Q",
                                stelle=normstelle(REFERENZ_ERHOEHT))],
    [T("Erdwiderstand"), T("vor dem Fuss, nur gegen das Gleiten und im Grundbruch, das "
                           "Gelände vorn um 10 % der Höhe tiefer ({stelle})",
                           stelle=normstelle(REFERENZ_ZUSCHLAG))],
]

#: Was ein Kapitel zeigt: ``zeilen`` je Zeichen und Satz.
HILFE: Dict[str, dict] = {
    "form": {
        "zeilen": [
            ["H", T("von der Sohle bis zur Oberkante der Wand; gerechnet wird je Meter Mauer")],
            ["d_o, d_u", T("die Rückseite der Wand ist lotrecht, die Vorderseite geneigt, wo beide "
                           "verschieden sind")],
            ["l_H", T("je länger die Platte hinten, desto mehr Boden hält die Mauer: das hilft "
                      "gegen Gleiten und Kippen")],
        ],
    },
    "form_gewicht": {
        "zeilen": [
            ["H", T("von der Sohle bis zur Oberkante der Wand; gerechnet wird je Meter Mauer")],
            ["a_V", T("wie weit die Vorderseite unten weiter vorn steht als oben: das hilft am "
                      "meisten, weil es die Kante, um die die Mauer kippt, nach vorn rückt")],
            ["a_H", T("wie weit die Rückseite unten weiter hinten steht als oben; negativ lehnt "
                      "sich die Mauer an den Boden, und der Erddruck wird kleiner")],
            [T("Betonierfugen"), T("wo eine Etappe auf der andern steht: je rauer, desto mehr "
                                   "Schub trägt die Fuge ({stelle})",
                                   stelle=normstelle(REFERENZ_FUGE))],
        ],
    },
    "gelaende": {
        "zeilen": [
            ["β", T("steigt von der Oberkante der Mauer an nach hinten; vorn liegt das Gelände "
                    "waagrecht")],
            ["q_G, q_Q", T("auf dem Gelände hinter der Mauer; über einer Fussplatte zählt q_Q "
                           "nur, wo sie schadet")],
            ["t", T("vom Gelände vorn bis zur Sohle; der Boden darüber hilft im Grundbruch")],
        ],
    },
    "schichten": {
        "zeilen": [
            [T("Folge"), T("von der Oberkante der Mauer an nach unten, mit waagrechten Grenzen, bis "
                           "unter die Sohle; dieselben Schichten gelten vorn")],
            [T("Boden"), T("der Boden unter der Sohle trägt den Grundbruch, die ab der Sohle gehen "
                           "in die Setzung ein")],
            [T("Verhalten"), T("womit die Schicht auf die Mauer drückt; womit der Boden unter der "
                               "Sohle trägt, steht bei «Grundbruch und Setzung»")],
        ],
    },
    "grundwasser": {
        "zeilen": [
            [T("ohne"), T("eine Drainage hält das Wasser unter der Sohle; der Grundbruch rechnet "
                          "mit einem Spiegel auf ihrer Höhe")],
            [T("mit"), T("der Wasserdruck wirkt hinten und vorn, der Auftrieb unter der Sohle")],
            ["t_w, t₁", T("hinten ab der Oberkante der Mauer, vorn ab dem Gelände vorn")],
        ],
    },
    "kopf": {
        "zeilen": [
            [T("Richtung"), T("je Meter Mauer: N drückt nach unten, H schiebt nach vorn, M kippt "
                              "nach vorn – alle ungünstig und nicht negativ")],
        ],
    },
    "erddruck": {
        "zeilen": [
            [T("Ebene"), T("lotrecht am hinteren Ende der Fussplatte, der Erddruck parallel zum "
                           "Gelände; der Boden davor zählt als Gewicht")],
            *_ERDDRUCK,
        ],
    },
    "erddruck_gewicht": {
        "zeilen": [
            [T("Rückseite"), T("der Erddruck wirkt direkt auf sie, mit der Reibung einer rauen "
                               "Wand ({stelle})", stelle=normstelle(REFERENZ_REIBUNG))],
            *_ERDDRUCK,
        ],
    },
    "bewehrung": {
        "zeilen": [
            [T("Wand hinten"), T("zieht am Fuss der Wand am meisten, dort drückt der Boden")],
            [T("Platte oben"), T("trägt den Boden auf der Platte hinter der Wand")],
            [T("Platte unten"), T("trägt die Pressung unter der Platte vor der Wand")],
            [T("Wand vorn"), T("begrenzt Risse aus Zwang")],
            [T("Längs"), T("in Wand und Fussplatte auf jeder Seite dieselben; sie begrenzen Risse, "
                           "die quer durch die Mauer laufen")],
        ],
    },
    "beiwerte": {
        "zeilen": [
            [T("Gewicht"), T("ungünstig {sup:.2f}, günstig {inf:.2f} – Grundbruch und Gleiten "
                             "rechnen mit beiden; beim Kippen {kipp:.2f} ({stelle})",
                             sup=_BEIWERTE.gamma_G_sup, inf=_BEIWERTE.gamma_G_inf,
                             kipp=_BEIWERTE.gamma_G_kipp, stelle=normstelle(REFERENZ_GAMMA_INF))],
            ["γ_G,Q", T("für den Erddruck aus Boden und Auflast: {wert:.2f}",
                        wert=_BEIWERTE.gamma_GQ)],
            ["γ_M", T("der Erdwiderstand ist ein Widerstand, R_d = R_k / γ_M: {wert:.2f} ({sia})",
                      wert=_BEIWERTE.gamma_M, sia=regeln.SIA_WIDERSTAND)],
            ["ψ", T("welcher Teil der veränderlichen Lasten im Gebrauch zählt")],
        ],
    },
    "geotechnik": {
        "zeilen": [
            [T("Grundbruch"), T("und Gleiten, mit dem Boden unter der Sohle und den Kräften an der "
                                "Sohle, das Gewicht einmal ungünstig und einmal günstig")],
            [T("Setzung"), T("mit der mittleren Pressung im Gebrauch: bis zur Spannung vor dem "
                             "Aushub als Wiederbelastung, darüber als Erstbelastung")],
        ],
    },
}
