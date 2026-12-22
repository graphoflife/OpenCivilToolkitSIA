---
erzeugt: e9c9998b87e3
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 5.3.7"
---
> [!info] Normstelle
> SIA 261:2020, 5.3.7

$$
Q_{k,\mathrm{U}} = \left(\frac{h_S}{2}\right)^2 \cdot \gamma_S
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h_S$ | Schneehöhe auf dem Dach | m | [[Schneehöhe auf dem Dach]] |
| $\gamma_S$ | Raumlast des Schnees | kN/m³ | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
Q_{k,\mathrm{U}} = \left(\frac{h_S}{2}\right)^2 \cdot \gamma_S = \left(\frac{1.36\,\mathrm{m}}{2}\right)^2 \cdot 3\,\mathrm{kN}/\mathrm{m}^{3} = 1.39\,\mathrm{kN}/\mathrm{m}
$$

## Im Code

- [[opencivil.einwirkungen.herleitung#_ueberhang|_ueberhang]]

## Themen

- [[Schnee und Wind]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Über 800 m Meereshöhe wächst der Schnee über den Rand auskragender
Dachteile hinaus. Gerechnet wird mit einem Körper, halb so hoch und halb so
breit wie die Schneehöhe auf dem Dach ([[Schneehöhe auf dem Dach]]), mit
derselben Raumlast (SIA 261:2020, 5.3.7). $Q_{k,\mathrm{U}}$ ist sein
Gewicht je Meter Rand und wirkt als Linienlast dort, zusätzlich zu $q_k$.
