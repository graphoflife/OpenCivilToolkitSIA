---
erzeugt: 5c835c7abc32
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Gewicht der Mauer»*

$$
G_M = \gamma_c \cdot \frac{d_o + B}{2} \cdot H
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\gamma_c$ | – | kN/m³ | [[Raumlast des unbewehrten Betons einer Stützmauer]] |
| $d_o$ | Breite der Mauer oben | m | Vorgabe |
| $B$ | – | m | [[Breite der Sohle einer Schwergewichtsmauer]] |
| $H$ | Höhe der Mauer von der Sohle bis zur Oberkante | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
G_M = \gamma_c \cdot \frac{d_o + B}{2} \cdot H = 24\,\mathrm{kN}/\mathrm{m}^{3} \cdot \frac{0.5\,\mathrm{m} + 2\,\mathrm{m}}{2} \cdot 3\,\mathrm{m} = 90\,\mathrm{kN}/\mathrm{m}
$$

## Im Code

- [[opencivil.stuetzmauer.herleitung#_gewichte|_gewichte]]

## Themen

- [[Stützmauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Mauer ist im Schnitt ein Trapez, oben $d_o$ und unten $B$ breit. Ihr
Gewicht hält alles: mit 24 kN/m³, 0.5 m, 2.0 m und 3 m Höhe sind es 90 kN je
Meter Mauer. Sein Schwerpunkt liegt je weiter von der Vorderkante weg, desto
besser; darum hilft es, vorn auszuladen.
