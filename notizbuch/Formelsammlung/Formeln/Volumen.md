---
erzeugt: a79497501f04
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Volumen des Fundaments»*

$$
V_F = B_x \cdot B_y \cdot h
$$

*In der Herleitung: «Volumen des Fundaments»*

$$
V_F = \frac{h - h_P}{6} \cdot \left[B_x \cdot B_y + 4 \cdot \left(B_x + u\right) \cdot \left(B_y + u\right) + \left(B_x + 2 \cdot u\right) \cdot \left(B_y + 2 \cdot u\right)\right] + \left(B_x + 2 \cdot u\right) \cdot \left(B_y + 2 \cdot u\right) \cdot h_P
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $B_x$ | Länge der Sohle in x | m | Vorgabe |
| $B_y$ | Länge der Sohle in y | m | Vorgabe |
| $h$ | Höhe des Fundaments an der Stütze oder Wand | m | Vorgabe |
| $h_P$ | Dicke der Bodenplatte | m | Vorgabe |
| $u$ | – | m | [[Ausgriff der geneigten Seite]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_F = B_x \cdot B_y \cdot h = 2.6\,\mathrm{m} \cdot 2.2\,\mathrm{m} \cdot 0.6\,\mathrm{m} = 3.432\,\mathrm{m}^{3}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  V_F &= \frac{h - h_P}{6} \cdot \left[B_x \cdot B_y + 4 \cdot \left(B_x + u\right) \cdot \left(B_y + u\right) + \left(B_x + 2 \cdot u\right) \cdot \left(B_y + 2 \cdot u\right)\right] + \left(B_x + 2 \cdot u\right) \cdot \left(B_y + 2 \cdot u\right) \cdot h_P \\
  &= \frac{0.7\,\mathrm{m} - 0.3\,\mathrm{m}}{6} \cdot \left[2.2\,\mathrm{m} \cdot 2.2\,\mathrm{m} + 4 \cdot \left(2.2\,\mathrm{m} + 0.231\,\mathrm{m}\right) \cdot \left(2.2\,\mathrm{m} + 0.231\,\mathrm{m}\right) + \left(2.2\,\mathrm{m} + 2 \cdot 0.231\,\mathrm{m}\right) \cdot \left(2.2\,\mathrm{m} + 2 \cdot 0.231\,\mathrm{m}\right)\right] + \left(2.2\,\mathrm{m} + 2 \cdot 0.231\,\mathrm{m}\right) \cdot \left(2.2\,\mathrm{m} + 2 \cdot 0.231\,\mathrm{m}\right) \cdot 0.3\,\mathrm{m} \\
  &= 4.497\,\mathrm{m}^{3}
\end{aligned}
$$

## Gebraucht von

- [[Gewicht des Fundaments]]

## Im Code

- [[opencivil.fundament.herleitung#volumen_schreiben|volumen_schreiben]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Volumen des Betons gibt das [[Gewicht des Fundaments]]. Beim Quader ist
es $B_x \cdot B_y \cdot h$. Liegt das Fundament als Vertiefung in einer
Bodenplatte und sind seine Seiten geneigt, wird es nach oben je Seite um
den [[Ausgriff der geneigten Seite]] $u$ breiter: unten ein Pyramidenstumpf
bis zur Unterkante der Platte, darüber das Stück Platte über seinem Umriss.
Den Stumpf rechnet die Keplersche Fassregel, ein Sechstel der Höhe mal die
Summe aus Fläche unten, vierfacher Fläche auf halber Höhe und Fläche oben;
für diesen Körper ist sie genau.

Im Beispiel der Vertiefung, 2.2 × 2.2 m mit $u = 0.231$ m: 4.497 m³. Der
Streifen rechnet je Meter mit der [[Querschnittsfläche des Fundaments]]. Trog und Anzug haben
eigene Formeln; das Prüfprojekt zeigt sie nicht.
