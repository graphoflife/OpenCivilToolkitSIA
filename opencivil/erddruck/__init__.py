"""
opencivil/erddruck -- der Erddruck auf eine Wand, im Schnitt.

VERANTWORTUNG:
Eine Wand mit dem Boden dahinter in Schichten, und was auf sie drückt:
aktiver Erddruck, erhöht aktiver, Ruhedruck oder Erdwiderstand, dazu das
Wasser -- nach SIA 261:2020, 4.3, SIA 267:2013, 12.4 und dem Buch von Lang,
Huder, Amann und Puzrin, «Bodenmechanik und Grundbau», 8. Aufl. 2007,
Kap. 9.3, 10.3 und 14.5. Bis jetzt der Kern:

    wand.py        die Wand und ihre Schichten, gerechnet: Beiwerte,
                   Verlauf über die Tiefe, Resultierende, Gleitkeil
    herleitung.py  wie sie ihre Rechnung aufschreibt

Die Regeln selbst -- Beiwerte nach Coulomb, Ruhedruck, Gleitfläche --
stehen in :mod:`opencivil.geotechnik.erddruck`, für jede App. Der Eintrag
im Projekt, das Rechenwerk und die Seite kommen im nächsten Schritt.
"""
