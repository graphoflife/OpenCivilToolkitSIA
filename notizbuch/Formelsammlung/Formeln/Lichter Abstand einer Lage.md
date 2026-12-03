---
erzeugt: a19c7111a2dc
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Lichter Abstand – 1. Lage»*

$$
a_{1,y} = s_{1,y,g} - \varnothing_{1,y,g}
$$

*In der Herleitung: «Lichter Abstand – 2. Lage»*

$$
a_{2,x} = \frac{s_{2,x,g}}{2} - \frac{\varnothing_{2,x,g} + \varnothing_{2,x,z}}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $s_{1,y,g}$ | Teilung 1. Lage Grundbewehrung | mm | Vorgabe |
| $\varnothing_{1,y,g}$ | Stabdurchmesser 1. Lage Grundbewehrung | mm | Vorgabe |
| $s_{2,x,g}$ | Teilung 2. Lage Grundbewehrung | mm | Vorgabe |
| $\varnothing_{2,x,g}$ | Stabdurchmesser 2. Lage Grundbewehrung | mm | Vorgabe |
| $\varnothing_{2,x,z}$ | Stabdurchmesser 2. Lage Zulage | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
a_{1,y} = s_{1,y,g} - \varnothing_{1,y,g} = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
a_{2,x} = \frac{s_{2,x,g}}{2} - \frac{\varnothing_{2,x,g} + \varnothing_{2,x,z}}{2} = \frac{150\,\mathrm{mm}}{2} - \frac{18\,\mathrm{mm} + 12\,\mathrm{mm}}{2} = 60\,\mathrm{mm}
$$

## Im Code

- [[opencivil.nachweis.konstruktive_regeln#KonstruktiveRegeln._abstand|KonstruktiveRegeln._abstand]]

## Themen

- [[Konstruktive Regeln]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der lichte Abstand ist der freie Raum zwischen zwei Stäben, von Oberfläche
zu Oberfläche: die Teilung weniger ein Durchmesser. Mit Zulage liegen
Grund- und Zulagestäbe abwechselnd (siehe
[[Grösster Achsabstand einer Lage]]); der engste Zwischenraum ist dann der
halbe Achsabstand der engeren Reihe weniger die halben Durchmesser der
beiden Stäbe.

Ist er null oder kleiner, hat zwischen den Stäben kein Beton Platz. Die
Regel fällt dann mit dem Erfüllungsgrad null, ohne Vergleich – mit einem
negativen Abstand ergäbe der Vergleich einen unendlichen Grad. Sonst steht
er gegen den [[Kleinster lichter Abstand der Bewehrung|kleinsten lichten Abstand]].
