---
erzeugt: ff1051464725
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Arbeitsgleiche Knotenkräfte der Lasten auf einem Stab»*

$$
f_i = \int_0^{\ell} N_i(x) \cdot p(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

## Im Code

- [[opencivil.analytisch.herleitung|_ansaetze]]

## Themen

- [[Balkensystem analytisch]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Last zwischen den Enden eines Stabs wirkt auf das Gleichungssystem wie
Kräfte an seinen Knoten, die dieselbe Arbeit leisten: die Formfunktion
$N_i$ eines Freiheitsgrads mal der Last, über den Stab integriert. Für
eine Einzellast $P_j$ an der Stelle $a_j$ wird die Formfunktion dort
ausgewertet, für ein Moment $M_j$ ihre Ableitung, die Drehung.

Mit Zahlen rechnet das Balkensystem dieses Integral nach Gauss. Hier sind
Last und Formfunktion Polynome in $x$ – eine Gleich- oder Trapezlast ist
linear, die Formfunktionen sind kubisch –, und das Integral eines Polynoms
ist genau: so stehen etwa $qL/2$ und $qL^2/12$ als Brüche da, ohne
Rundung.
