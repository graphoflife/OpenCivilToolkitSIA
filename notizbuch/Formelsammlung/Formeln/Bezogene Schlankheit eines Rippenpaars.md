---
erzeugt: 0c2645fad702
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.5.1.3, (7)"
---
> [!info] Normstelle
> SIA 263:2013, 4.5.1.3, (7)

*In der Herleitung: «Bezogene Schlankheit»*

$$
\bar\lambda_{K,o} = \frac{L_K}{\pi \cdot i_{R,o}} \cdot \sqrt{\frac{f_{y}}{E_{a}}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $L_K$ | – | mm | [[Knicklänge einer Rippe]] |
| $i_{R,o}$ | – | mm | [[Trägheitsradius eines Rippenpaars mit Steg]] |
| $f_{y}$ | Streckgrenze | N/mm² | Vorgabe |
| $E_{a}$ | Elastizitätsmodul des Baustahls | N/mm² | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\bar\lambda_{K,o} = \frac{L_K}{\pi \cdot i_{R,o}} \cdot \sqrt{\frac{f_{y,\text{S355}}}{E_{a,\text{S355}}}} = \frac{135\,\mathrm{mm}}{\pi \cdot 48.4\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.036
$$

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten._druck_schreiben|Rahmenknoten._druck_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Rippenpaar mit seinem Stück Steg ist ein kurzer Stab, der quer zum Steg
ausweicht. Die Schlankheit ist dieselbe wie bei jedem Stab, siehe
[[Schlankheit beim Knicken]]. Bei üblichen Massen liegt sie unter 0.2, und es
knickt nichts.
