---
erzeugt: 18d7606e647f
art: modul
tags: [modul]
---
> [!abstract] opencivil/analytisch/__init__.py
> das Balkensystem analytisch: Formeln statt Zahlen.
> Paket [[opencivil]] · [Quelltext](../../opencivil/analytisch/__init__.py)

## VERANTWORTUNG

Ein ebenes Stabwerk ohne Querschnitt und Material, ganz in Zeichen: Knoten
auf Vielfachen von L, je Stab ein Vielfaches von EI und EA, Lasten als
Vielfache von q, F und M. Die Ergebnisse sind Formeln – genau, mit
Bruechen und Wurzeln ([[opencivil.algebra]]).

Das Modell steht in [[opencivil.analytisch.modell|modell]], gerechnet wird in
[[opencivil.analytisch.rechnung|rechnung]], die Verlaeufe laengs der Staebe
kommen aus [[opencivil.analytisch.verlauf|verlauf]].

## Module

- [[opencivil.analytisch.darstellung]] – die Ergebnisse als Formeln: LaTeX und Klartext.
- [[opencivil.analytisch.extremwerte]] – wo ein Verlauf am groessten und am kleinsten ist, wenn das feststeht.
- [[opencivil.analytisch.herleitung]] – wie das Balkensystem analytisch seine Rechnung aufschreibt.
- [[opencivil.analytisch.modell]] – das ebene Stabwerk in Zeichen: Vielfache von L, EI, EA, k, q, F und M.
- [[opencivil.analytisch.rechnung]] – das analytische Balkensystem gerechnet: genau und in Zeichen.
- [[opencivil.analytisch.verlauf]] – Polynome mit Formeln als Koeffizienten: Lasten und Verlaeufe eines Stabs.
- [[opencivil.analytisch.werk]] – das Balkensystem analytisch im Rechenwerk.
