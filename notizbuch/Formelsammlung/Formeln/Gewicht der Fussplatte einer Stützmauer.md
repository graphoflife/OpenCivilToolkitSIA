---
erzeugt: 27c8535cff82
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Gewicht der Fussplatte»*

$$
G_F = \gamma_c \cdot B \cdot h_F
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\gamma_c$ | – | kN/m³ | [[Raumlast des Stahlbetons einer Stützmauer]] |
| $B$ | – | m | [[Breite der Sohle einer Winkelstützmauer]] |
| $h_F$ | Dicke der Fussplatte | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
G_F = \gamma_c \cdot B \cdot h_F = 25\,\mathrm{kN}/\mathrm{m}^{3} \cdot 3.1\,\mathrm{m} \cdot 0.4\,\mathrm{m} = 31\,\mathrm{kN}/\mathrm{m}
$$

## Im Code

- [[opencivil.stuetzmauer.herleitung#_gewicht_winkel|_gewicht_winkel]]

## Themen

- [[Stützmauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Fussplatte ist ein Rechteck $B \cdot h_F$ und wiegt je Meter Mauer
$\gamma_c$ mal diese Fläche. Ihr Gewicht steht in der Mitte der Sohle und
dreht darum nicht: es vergrössert $N$, aber nicht $M$. Im Beispiel sind es
31 kN/m.
