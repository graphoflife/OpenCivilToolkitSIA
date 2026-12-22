"""
opencivil/einwirkungen/hilfe.py -- was hinter dem Fragezeichen der Kacheln steht.

VERANTWORTUNG:
Die Hilfe je Kapitel der Maske -- Ort, Gebäude, Dach, Höhensprung, Wind --, je mit
ihren Zeilen und, wo es eine gibt, der Formel, wie beim Erddruck
(:mod:`opencivil.erddruck.hilfe`). Die Seite zeigt sie nur. Jede Zahl darin
ist die Konstante, mit der der Kern rechnet.
"""

from __future__ import annotations

from typing import Dict

from opencivil.core.sprache import T, normstelle
from opencivil.einwirkungen import schnee, wind

#: Was ein Kapitel zeigt: ``zeilen`` je Zeichen und Satz, dazu ``formel``.
HILFE: Dict[str, dict] = {
    "ort": {
        "zeilen": [
            ["H_M", T("Höhe des Standorts über Meer; über {grenze:g} m gelten die Schneelasten der "
                      "Norm nicht ({stelle})", grenze=schnee.HOECHSTE_LAGE,
                      stelle=normstelle(schnee.SIA_GRENZEN))],
            [T("Zuschlag"), T("aus der Karte der Norm ablesen ({stelle}): In schneereichen Gegenden "
                              "zählt der Ort höher, als er liegt, in schneearmen tiefer",
                              stelle=normstelle(schnee.SIA_KARTE))],
            ["C_e", T("0.8, wo der Wind den Schnee vom Dach bläst, 1.2, wo er geschützt liegen "
                      "bleibt ({stelle})", stelle=normstelle(schnee.SIA_LAGE))],
        ],
        "formel": r"s_k = \left[1 + \left(\frac{h_0}{350}\right)^2\right] \cdot 0.4 \ge 0.9"
                  r"\ \mathrm{kN/m^2}",
    },
    "gebaeude": {
        "zeilen": [
            ["b", T("längs des Firsts; bei einem Flachdach eine der beiden Seiten")],
            ["d", T("quer zum First – so liegt der Schnitt im Bild")],
            ["h", T("vom Boden bis zum höchsten Punkt des Dachs, nur für den Wind: Dort gilt der "
                    "Staudruck, für das ganze Gebäude ({stelle})",
                    stelle=normstelle(wind.SIA_HOEHE))],
            [T("Grosse Dächer"), T("Ist ein fast waagrechtes Dach in beiden Richtungen länger als "
                                   "{ab:g} m, steigt μ₁ von 0.8 auf 1.0 ({stelle})",
                                   ab=schnee.GROSS_AB, stelle=normstelle(schnee.SIA_GROSS))],
        ],
    },
    "dach": {
        "zeilen": [
            ["α", T("gegen die Waagrechte: bis {voll:g}° liegt der Schnee ganz, von {null:g}° an "
                    "gleitet er ab ({stelle})", voll=schnee.NEIGUNG_VOLL, null=schnee.NEIGUNG_NULL,
                    stelle=normstelle(schnee.SIA_DACHFORM))],
            [T("Schneefang"), T("Wird der Schnee gehalten, auch von einer Brüstung, gilt μ₁ = 0.8 "
                                "bei jeder Neigung ({stelle})",
                                stelle=normstelle(schnee.SIA_SCHNEEFANG))],
            ["C_T", T("kleiner als 1.0 nur, wo viel Wärme durch das Dach geht, etwa bei Glas über "
                      "geheizten Räumen – auch wenn die Heizung ausfällt ({stelle})",
                      stelle=normstelle(schnee.SIA_THERMISCH))],
        ],
        "formel": r"q_k = \mu \cdot C_e \cdot C_T \cdot s_k",
    },
    "hoehensprung": {
        "zeilen": [
            ["Δh", T("vom Dach bis zum Dachrand des höheren Baus; das Dreieck reicht doppelt so weit "
                     "({stelle})", stelle=normstelle(schnee.SIA_SPRUNG))],
        ],
        "formel": r"l_s = 2 \cdot \Delta h",
    },
    "wind": {
        "zeilen": [
            ["q_p0", T("in der Karte der Norm am Standort ablesen ({stelle}); auf Kämmen und in den "
                       "Übergangszonen gilt ein anderer Wert",
                       stelle=normstelle(wind.SIA_WINDKARTE))],
            [T("Gelände"), T("je rauher der Boden rundherum, desto schwächer der Wind: Am Seeufer "
                             "ist der Staudruck fast doppelt so gross wie mitten in der Stadt "
                             "({stelle})", stelle=normstelle(wind.SIA_PROFIL))],
            [T("Beiwerte"), T("Die Norm gibt sie nur für bestimmte Formen. Das Werkzeug nimmt die, "
                              "der das Gebäude am nächsten kommt; eine andere lässt sich wählen "
                              "({stelle})", stelle=normstelle(wind.SIA_ANHANG_C))],
            [T("Undicht"), T("Durch Tore und Fugen drückt der Wind auch innen gegen die Wände, je "
                             "nachdem, auf welcher Seite sie liegen")],
            ["c_d", T("1.0 bis {bis:g} m Höhe, und mit Wänden oder Rahmen bis {hoch:g} m, solange "
                      "das Gebäude nicht höher ist als viermal seine Länge ({stelle})",
                      bis=wind.C_D_BIS, hoch=wind.C_D_WAENDE_BIS, stelle=normstelle(wind.SIA_C_D))],
        ],
        "formel": r"q_p = c_h \cdot q_{p0} \qquad q_{ek} = c_{pe} \cdot q_p",
    },
}
