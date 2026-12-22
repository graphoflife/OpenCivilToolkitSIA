"""
opencivil/einwirkungen/hilfe.py -- was hinter dem Fragezeichen der Kacheln steht.

VERANTWORTUNG:
Die Hilfe je Kapitel der Maske -- Ort, Gebäude, Dach, Höhensprung --, je mit
ihren Zeilen und, wo es eine gibt, der Formel, wie beim Erddruck
(:mod:`opencivil.erddruck.hilfe`). Die Seite zeigt sie nur. Jede Zahl darin
ist die Konstante, mit der der Kern rechnet.
"""

from __future__ import annotations

from typing import Dict

from opencivil.core.sprache import T, normstelle
from opencivil.einwirkungen import schnee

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
}
