---
erzeugt: 6457919d3dd2
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Je Länge, elastisch: r ab der Mitte, alle Nähte gleich steif»*

$$
\vec{q} = \frac{\vec{F}}{\ell} + \left(J^{-1} \cdot \vec{M}\right) \times \vec{r} \qquad J = \int \left(r^{2} \cdot 1 - \vec{r} \, \vec{r}^{\,T}\right) ds
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#_verteilung_schreiben|_verteilung_schreiben]]

## Themen

- [[Kehlnähte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Dieselbe Überlegung wie bei den Schrauben, nur zählt jede Naht mit ihrer Länge
statt mit eins. Aus der Summe wird ein Integral über alle Nähte der Fuge. Der
grösste Wert steht immer am Ende einer Naht, weil die Drehung mit dem Abstand
von der Mitte gerade wächst; darum genügt es, die Enden anzusehen.

Eine einzelne gerade Naht trägt um sich selbst kein Moment. Läuft sie auf beiden
Seiten eines Blechs, liegen die zwei Nähte um die Dicke auseinander und tragen
es doch.
