---
erzeugt: 9c9c419f002e
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 5.3.7"
---
> [!info] Normstelle
> SIA 261:2020, 5.3.7

$$
h_S = \frac{q_k}{\gamma_S}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $q_k$ | Schneelast: Dach | kN/m² | [[Schneelast auf dem Dach]] |
| $\gamma_S$ | Raumlast des Schnees | kN/m³ | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
h_S = \frac{q_k}{\gamma_S} = \frac{4.08\,\mathrm{kN}/\mathrm{m}^{2}}{3\,\mathrm{kN}/\mathrm{m}^{3}} = 1.36\,\mathrm{m}
$$

## Gebraucht von

- [[Schneeüberhang am Dachrand]]

## Im Code

- [[opencivil.einwirkungen.herleitung#_ueberhang|_ueberhang]]

## Themen

- [[Schnee und Wind]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie hoch der Schnee auf dem Dach liegt, folgt aus seiner Last
([[Schneelast auf dem Dach]]) und seiner Raumlast $\gamma_S$ = 3 kN/m³ (SIA
261:2020, 5.3.7). Gebraucht wird die Höhe nur für den Überhang
([[Schneeüberhang am Dachrand]]); bei zwei Dachseiten zählt die mit der
grösseren Last.
