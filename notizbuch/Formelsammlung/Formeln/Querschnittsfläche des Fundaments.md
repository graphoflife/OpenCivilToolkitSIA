---
erzeugt: 57d85f730ad8
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Querschnitt des Fundaments»*

$$
A_F = \left(h - h_P\right) \cdot \left(B + \frac{u}{2}\right) + \left(B + u\right) \cdot h_P
$$

*In der Herleitung: «Querschnitt des Fundaments»*

$$
A_F = B \cdot h
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | Höhe des Fundaments an der Stütze oder Wand | m | Vorgabe |
| $h_P$ | Dicke der Bodenplatte | m | Vorgabe |
| $B$ | Breite der Sohle | m | Vorgabe |
| $u$ | – | m | [[Ausgriff der geneigten Seite]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  A_F &= \left(h - h_P\right) \cdot \left(B + \frac{u}{2}\right) + \left(B + u\right) \cdot h_P \\
  &= \left(0.5\,\mathrm{m} - 0.3\,\mathrm{m}\right) \cdot \left(1.2\,\mathrm{m} + \frac{0.115\,\mathrm{m}}{2}\right) + \left(1.2\,\mathrm{m} + 0.115\,\mathrm{m}\right) \cdot 0.3\,\mathrm{m} \\
  &= 0.646\,\mathrm{m}^{2}
\end{aligned}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
A_F = B \cdot h = 3\,\mathrm{m} \cdot 0.35\,\mathrm{m} = 1.05\,\mathrm{m}^{2}
$$

## Im Code

- [[opencivil.fundament.herleitung#volumen_schreiben|volumen_schreiben]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Streifen rechnet je Meter Länge: an die Stelle des Volumens tritt die
Fläche seines Querschnitts $A_F$, und mit ihr gibt das
[[Gewicht des Fundaments]] eine Kraft je Meter. Als Rechteck ist sie
$B \cdot h$, beim breiten Streifen unter der Innenwand
$3.0 \cdot 0.35 = 1.05$ m².

Liegt der Streifen als Vertiefung in einer Bodenplatte und hat er geneigte
Seiten, wird er nach oben auf jeder Seite mit Platte um den
[[Ausgriff der geneigten Seite]] $u$ breiter. Liegt die Platte nur auf einer
Seite, wie bei der Aussenwand, ist der Teil unter der Platte ein Trapez mit
der mittleren Breite $B + u/2$, darüber liegt die Platte auf der Breite
$B + u$: im Beispiel 0.646 m². Trog und Anzug haben eigene Formeln, wie
beim [[Volumen]].
