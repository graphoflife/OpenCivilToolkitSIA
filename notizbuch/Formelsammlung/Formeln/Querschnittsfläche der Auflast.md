---
erzeugt: 2f3af90f7a1b
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Auflast nur ausserhalb der Wand, auf der Seite ohne Platte»*

$$
A_A = h_A \cdot \frac{B - c}{2}
$$

*In der Herleitung: «Auflast über dem Fundament, ohne die Stütze»*

$$
A_A = h_A \cdot \left(A - A_c\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h_A$ | Höhe der Auflast über dem Fundament | m | Vorgabe |
| $B$ | Breite der Sohle | m | Vorgabe |
| $c$ | Dicke der Wand | m | Vorgabe |
| $A$ | – | m² | [[Fläche der Sohle]] |
| $A_c$ | – | m² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
A_A = h_A \cdot \frac{B - c}{2} = 0.5\,\mathrm{m} \cdot \frac{1.2\,\mathrm{m} - 0.3\,\mathrm{m}}{2} = 0.225\,\mathrm{m}^{2}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
A_A = h_A \cdot \left(A - A_c\right) = 0.45\,\mathrm{m} \cdot \left(3\,\mathrm{m}^{2} - 0.25\,\mathrm{m}^{2}\right) = 1.238\,\mathrm{m}^{2}
$$

## Im Code

- [[opencivil.fundament.herleitung#gewicht_schreiben|gewicht_schreiben]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Auch die Auflast rechnet der Streifen je Meter: statt eines Volumens die
Fläche $A_A$ im Querschnitt, die Höhe $h_A$ über der Oberseite mal deren
Breite ohne die Wand. Mit der Raumlast der Auflast gibt sie das
[[Gewicht der Auflast]] je Meter. Bei der Aussenwand ist die Oberseite
1.32 m breit, mit der Platte über dem Umriss der Vertiefung, die Wand nimmt
0.3 m weg: $A_A = 0.5 \cdot (1.32 - 0.3) = 0.508$ m².

Die Höhe $h_A$ gilt über die ganze Oberseite, auf beiden Seiten der Wand,
auch wo aussen Erde und innen nur ein Bodenaufbau liegt – nach Vorgabe, nicht
nachgeschlagen. Wo das Gewicht hilft, beim Kippen und beim Kern, gibt man
darum besser die kleinere Höhe ein.
