---
erzeugt: 04d3f7a4b09d
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 5.3.6, Figur 5"
---
> [!info] Normstelle
> SIA 261:2020, 5.3.6, Figur 5

$$
q_{k,\max} = 2 \cdot q_k
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $q_k$ | Schneelast: Dach | kN/m² | [[Schneelast auf dem Dach]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
q_{k,\max} = 2 \cdot q_k = 2 \cdot 4.08\,\mathrm{kN}/\mathrm{m}^{2} = 8.16\,\mathrm{kN}/\mathrm{m}^{2}
$$

## Im Code

- [[opencivil.einwirkungen.herleitung#_sprung|_sprung]]

## Themen

- [[Schnee und Wind]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

An der Wand des höheren Baus liegt doppelt so viel Schnee wie sonst auf
dieser Dachseite ([[Schneelast auf dem Dach]]). Der Überschuss nimmt
geradlinig ab und ist nach [[Länge des Dreiecks am Höhensprung]] weg (SIA
261:2020, 5.3.6, Figur 5).
