---
erzeugt: f52e7570d347
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.4.3.2.4, (103)"
---
> [!info] Normstelle
> SIA 262:2025, 4.4.3.2.4, (103)

*In der Herleitung: «Vergrösserungsfaktor, ungerissen»*

$$
\omega_{I} = 1 + \varphi
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\varphi$ | Kriechzahl | – | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\omega_{I} = 1 + \varphi = 1 + 2 = 3
$$

## Gebraucht von

- [[Vergrösserungsfaktor der Durchbiegung]]

## Im Code

- [[opencivil.nachweis.verformung#Vergroesserungsfaktor.rechne|Vergroesserungsfaktor.rechne]]

## Themen

- [[Verformung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Reisst die Platte nicht, bleibt ihre Steifigkeit, wie sie ist. Unter
Dauerlast kriecht der Beton aber weiter: zur Verformung beim Belasten kommt
mit der Zeit das φ-fache dazu, zusammen das (1 + φ)-fache. Mit φ = 2 wird die
Durchbiegung dreimal so gross.

Die Bewehrung zählt hier nicht. Darum gilt für beide Seiten dieselbe Zahl.
Sie ist die untere Grenze: weniger biegt sich die Platte unter Dauerlast
nicht. Der [[Vergrösserungsfaktor der Durchbiegung]] fällt nie darunter.
