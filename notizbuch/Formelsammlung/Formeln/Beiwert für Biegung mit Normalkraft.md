---
erzeugt: 93da8e449955
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.6.2, (45)"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.6.2, (45)

*In der Herleitung: «Beiwert aus a, dem Anteil des Stegs an der Fläche»*

$$
\xi = \frac{1}{1 - 0.5 \cdot a}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a$ | – | – | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\xi = \frac{1}{1 - 0.5 \cdot a} = \frac{1}{1 - 0.5 \cdot 0.257} = 1.148
$$

## Gebraucht von

- [[Biegewiderstand einer Stütze neben einer Normalkraft]]

## Im Code

- [[opencivil.verbindungen.nachweise_stahlknoten#Knotenstuetze._mit_normalkraft|Knotenstuetze._mit_normalkraft]]

## Themen

- [[Stütze am Knoten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine kleine Normalkraft braucht nur die Mitte des Stegs, und die trägt zum
Moment wenig bei. Darum sinkt der Biegewiderstand erst, wenn $n$ grösser wird;
je dicker der Steg im Verhältnis, desto später.
