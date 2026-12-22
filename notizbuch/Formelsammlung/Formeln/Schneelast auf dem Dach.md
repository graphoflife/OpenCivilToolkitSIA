---
erzeugt: 2bfb62c3424c
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 5.2.2, Gl. (9)"
---
> [!info] Normstelle
> SIA 261:2020, 5.2.2, Gl. (9)

*In der Herleitung: «Schneelast: Dach links»*

$$
q_{k,1} = \mu_{1,1} \cdot C_e \cdot C_T \cdot s_k
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\mu_{1,1}$ | – | – | [[Dachformbeiwert nach der Neigung]] |
| $C_e$ | – | – | Zwischenwert |
| $C_T$ | Thermischer Beiwert | – | Vorgabe |
| $s_k$ | Schneelast auf waagrechtem Gelände | kN/m² | [[Schneelast auf dem Gelände]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
q_{k,1} = \mu_{1,1} \cdot C_e \cdot C_T \cdot s_k = 0.8 \cdot 1 \cdot 1 \cdot 1.58\,\mathrm{kN}/\mathrm{m}^{2} = 1.26\,\mathrm{kN}/\mathrm{m}^{2}
$$

## Gebraucht von

- [[Schneehöhe auf dem Dach]]
- [[Schneelast am Höhensprung]]

## Im Code

- [[opencivil.einwirkungen.herleitung#_dach|_dach]]

## Themen

- [[Schnee und Wind]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die charakteristische Last auf dem Dach ist die auf dem Gelände
([[Schneelast auf dem Gelände]]), dreimal angepasst (SIA 261:2020, 5.2.2,
Gl. (9)): an die Dachform ([[Dachformbeiwert nach der Neigung]]), an die
Lage zum Wind mit $C_e$ – 0.8, wo er das Dach stark trifft, 1.0 normal,
1.2 im Schutz (5.2.4) – und an die Wärme aus dem Gebäude mit $C_T$, im
Allgemeinen 1.0 (5.2.5).

$q_k$ wirkt lotrecht und gilt je m² Grundriss. Auf einem Sparren unter 45°
verteilt sich dieselbe Last also auf die $\sqrt{2}$-fache Länge.

An einem Satteldach zählen drei Bilder (5.3.1, Figur 3): beide Seiten mit
ihrem $q_k$, und zweimal eine Seite nur mit der Hälfte, weil der Wind sie
freigeblasen hat. Für einen Rahmen ist oft eines der ungleichen Bilder
massgebend.
