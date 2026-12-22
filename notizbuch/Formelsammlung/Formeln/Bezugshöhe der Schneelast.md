---
erzeugt: 504fce243a99
art: formel
tags: [formel]
normstelle: "SIA 261:2020, Anhang D"
---
> [!info] Normstelle
> SIA 261:2020, Anhang D

*In der Herleitung: «Bezugshöhe»*

$$
h_0 = H_M + \Delta h_0
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $H_M$ | Meereshöhe des Standorts | m | Vorgabe |
| $\Delta h_0$ | Zuschlag zur Meereshöhe | m | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
h_0 = H_M + \Delta h_0 = 600\,\mathrm{m} + 0\,\mathrm{m} = 600\,\mathrm{m}
$$

## Gebraucht von

- [[Reduktionsbeiwerte des Schnees]]
- [[Schneelast auf dem Gelände]]

## Im Code

- [[opencivil.einwirkungen.herleitung#_gelaende|_gelaende]]

## Themen

- [[Schnee und Wind]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie viel Schnee liegt, hängt nicht nur an der Meereshöhe $H_M$: am
Alpennordhang fällt mehr als im Wallis auf gleicher Höhe. Die Norm drückt
das als Zuschlag $\Delta h_0$ aus, den man in der Karte des Anhangs D am
Standort abliest: −200, 0, +200, +400 oder +500 m. Ein Ort auf 600 m mit
+400 m zählt also wie einer auf 1000 m. Die Karte gehört der Norm und steht
nicht im Werkzeug.

Mit $h_0$ rechnen die Last auf dem Gelände ([[Schneelast auf dem Gelände]])
und die Reduktionsbeiwerte ([[Reduktionsbeiwerte des Schnees]]). Die beiden
Grenzen der Meereshöhe, 800 m für den Überhang und 2000 m für die
Gültigkeit, meinen dagegen $H_M$ selbst.
