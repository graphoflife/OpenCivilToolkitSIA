---
erzeugt: 8bfab9d1c376
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Raumlast des Stahlbetons»*

$$
\gamma_c = \rho_{sb} \cdot g
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\rho_{sb}$ | Dichte des Stahlbetons | kg/m³ | Vorgabe |
| $g$ | Erdbeschleunigung | m/s² | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\gamma_c = \rho_{sb} \cdot g = 2500\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} = 25\,\mathrm{kN}/\mathrm{m}^{3}
$$

## Gebraucht von

- [[Gewicht der Fussplatte einer Stützmauer]]
- [[Gewicht der Wand einer Stützmauer]]

## Im Code

- [[opencivil.stuetzmauer.herleitung#_gewicht_winkel|_gewicht_winkel]]

## Themen

- [[Stützmauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Dichte des Stahlbetons kommt aus dem gewählten Beton, die
Erdbeschleunigung ist hier 10 m/s². Mit 2500 kg/m³ sind das 25 kN/m³. Damit
wiegen die [[Gewicht der Wand einer Stützmauer|Wand]] und die
[[Gewicht der Fussplatte einer Stützmauer|Fussplatte]].
