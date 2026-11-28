"""
opencivil/boeschung -- die Stabilität einer Böschung, im Schnitt.

VERANTWORTUNG:
Eine Böschung, gezeichnet aus Schichten und Grundwasser, und was an ihr
gerechnet wird -- nach SIA 267:2013 und dem Buch von Lang, Huder, Amann und
Puzrin, «Bodenmechanik und Grundbau», 8. Aufl. 2007, Kap. 9.1. Gebaut wird
in Schritten (Plan vom 2026-11-27, Schritt 15); bis jetzt:

    modell.py      die Böschung: Schichten als Linien ihrer Oberkante, je mit
                   ihrem Boden, das Grundwasser, das Gelände, die Gleitkreise
    pruefen.py     was an der Zeichnung nicht stimmt oder fehlt
    lamellen.py    der Gleitkörper eines Kreises, in Lamellen geschnitten
    verfahren.py   seine Sicherheit F nach Bishop oder Fellenius
    nachweis.py    der Geländebruch je Gleitkreis, Grenzzustand Typ 3
    werk.py        die Böschung im Rechenwerk, mit ihrem Befund
    herleitung.py  wie sie ihre Rechnung aufschreibt

Das Raster der Mittelpunkte und die Suche, Polygone nach Janbu, Wand und
Anker, die rasche Absenkung, das Erdbeben und die unendlich lange Böschung
kommen in den nächsten Schritten.
"""
