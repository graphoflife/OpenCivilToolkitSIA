"""
opencivil/einwirkungen -- Lasten, die der Ort und die Form eines Gebäudes geben, nach SIA 261:2020.

    schnee.py       die Schneelast auf dem Gelände und auf dem Dach (Kap. 5)
    wind.py         die Windlast: Staudruck, Drücke, Kräfte (Kap. 6)
    windbeiwerte.py die Tabellen 31 bis 41 des Anhangs C
    werk.py         ein Gebäude mit seinen Lasten im Rechenwerk
    herleitung.py   wie es den Schnee aufschreibt
    windherleitung.py  und den Wind
    nutzlast.py     Nutzlasten in Gebäuden (Kap. 8) und ihre ψ
    kombinationen.py  welche Kombinationen sich aus den Einwirkungen bilden (SIA 260)
    lastwahl.py     welche Last ein Stab oder eine Decke davon nimmt
    hilfe.py        was hinter dem Fragezeichen der Kacheln steht

Einen Nachweis führt hier nichts: Schnee und Wind sind Einwirkungen für andere
Bauteile, wie der Erddruck.
"""
