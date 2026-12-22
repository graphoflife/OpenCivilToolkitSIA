"""
opencivil/stuetzmauer -- eine Stützmauer im Schnitt, je Meter.

VERANTWORTUNG:
Der Rechenkern der App «Stützmauer»: eine Winkelstützmauer aus Stahlbeton
mit dem Boden dahinter, ihre Gewichte, der Erddruck und die Kräfte an der
Sohle -- nach SIA 267:2013, Kap. 12, SIA 260:2013, Tabelle 1, und dem Buch
von Lang, Huder, Amann und Puzrin, «Bodenmechanik und Grundbau», 8. Aufl.
2007, Kap. 9.3.

    geometrie.py   die Form und ihre Körper: Beton und Boden, je mit
                   Gewicht und Lage
    kraefte.py     Erddruck, Wasser und Lasten am Kopf, und was davon je
                   Sohlfall an der Sohle wirkt
    bauteil.py     die Mauer im Rechenwerk mit ihren Vorgaben
    herleitung.py  was die Rechnung aufschreibt
    baugrund.py    die Nachweise an der Sohle: Kippen und Kern
    hilfe.py       was hinter dem Fragezeichen der Maske steht

Den Erddruck rechnet :mod:`opencivil.erddruck.wand`; Grundbruch, Gleiten
und Setzung rechnen ihre Apps, an die die Mauer sie gibt
(:mod:`opencivil.projekt.aufbau.stuetzmauer`).
"""
