"""
opencivil/analytisch -- das Balkensystem analytisch: Formeln statt Zahlen.

VERANTWORTUNG:
Ein ebenes Stabwerk ohne Querschnitt und Material, ganz in Zeichen: Knoten
auf Vielfachen von L, je Stab ein Vielfaches von EI und EA, Lasten als
Vielfache von q, F und M. Die Ergebnisse sind Formeln -- genau, mit
Bruechen und Wurzeln (:mod:`opencivil.algebra`).

Das Modell steht in :mod:`~opencivil.analytisch.modell`, gerechnet wird in
:mod:`~opencivil.analytisch.rechnung`, die Verlaeufe laengs der Staebe
kommen aus :mod:`~opencivil.analytisch.verlauf`.
"""
