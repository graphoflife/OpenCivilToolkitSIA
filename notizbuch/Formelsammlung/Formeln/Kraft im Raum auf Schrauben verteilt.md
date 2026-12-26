---
erzeugt: 30e3986d92bd
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Je Schraube, elastisch: r ab der Mitte, alle Schrauben gleich steif»*

$$
\vec{Q}_i = \frac{\vec{F}}{n} + \left(J^{-1} \cdot \vec{M}\right) \times \vec{r}_i \qquad J = \sum \left(r_i^{2} \cdot 1 - \vec{r}_i \, \vec{r}_i^{\,T}\right)
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#_verteilung_schreiben|_verteilung_schreiben]]

## Themen

- [[Schrauben]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Fuge überträgt im Raum eine Kraft mit drei Anteilen und ein Moment mit
dreien. Sind die Teile viel steifer als die Schrauben, verschieben und drehen
sie sich als Ganzes gegeneinander, und jede Schraube wehrt sich gleich stark in
alle Richtungen: die Kraft teilt sich gleichmässig, das Moment nach dem Abstand
von der Mitte. Der Vektor der Drehung ist das Moment, geteilt durch das
Trägheitsmoment der Gruppe; im Raum ist es eine Matrix.

In der Ebene wird daraus die vertraute Regel mit dem polaren Trägheitsmoment.
Stehen alle Schrauben auf einer Geraden, hat die Matrix um diese Gerade keinen
Widerstand: ein Moment darum können sie nicht aufnehmen, und der Nachweis bleibt
offen.
