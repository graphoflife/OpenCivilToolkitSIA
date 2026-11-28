"""
opencivil/boeschung -- die Stabilität einer Böschung, im Schnitt.

VERANTWORTUNG:
Eine Böschung, gezeichnet aus Schichten und Grundwasser, und was an ihr
gerechnet wird -- nach SIA 267:2013 und dem Buch von Lang, Huder, Amann und
Puzrin, «Bodenmechanik und Grundbau», 8. Aufl. 2007, Kap. 9.1. Gebaut wird
in Schritten (Plan vom 2026-11-27, Schritt 15); bis jetzt:

    modell.py      die Böschung: Schichten als Linien ihrer Oberkante, je mit
                   ihrem Boden, das Grundwasser, das Gelände
    pruefen.py     was an der Zeichnung nicht stimmt oder fehlt
    werk.py        die Böschung im Rechenwerk, mit ihrem Befund
    herleitung.py  wie sie ihre Rechnung aufschreibt

Die Gleitkreise und Nachweise kommen in den nächsten Schritten.
"""
