---
erzeugt: f42b95878066
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Grenze der Ausmitte im Gebrauch»*

$$
e_{max} = \frac{d}{3}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d$ | – | m | [[Dicke einer Schwergewichtsmauer in der Fuge]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
e_{max} = \frac{d}{3} = \frac{2\,\mathrm{m}}{3} = 0.667\,\mathrm{m}
$$

## Im Code

- [[opencivil.stuetzmauer.unbewehrt#Klaffen.in_der_fuge|Klaffen.in_der_fuge]]

## Themen

- [[Klaffende Fuge in der Mauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Verlässt die Resultierende den Kern, $|e| > d/6$, klafft die Fuge auf der
Gegenseite, und der Druck darin ist ein Dreieck mit der Länge
$3 \cdot (d/2 - |e|)$. Bei $|e| = d/3$ ist es $d/2$ lang: die Fuge klafft genau
bis zur Mitte. Mehr lässt die App im Gebrauch nicht zu. Diese Grenze gilt
nach Vorgabe; beim unbewehrten Beton nennt die Norm keine
([[Annahmen]]).
