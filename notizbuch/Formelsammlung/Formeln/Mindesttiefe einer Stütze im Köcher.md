---
erzeugt: 3d9eb861389f
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «So tief soll sie mindestens stecken»*

$$
t_{min} = \max\left[k_t \cdot h;\ 500\,\mathrm{mm}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_t$ | – | – | [[Beiwert der Tiefe einer Stütze im Köcher]] |
| $h$ | Höhe der Stütze, in der Richtung der Querkraft | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
t_{min} = \max\left[k_t \cdot h;\ 500\,\mathrm{mm}\right] = \max\left[2.28 \cdot 400\,\mathrm{mm};\ 500\,\mathrm{mm}\right] = 912\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#Einbindetiefe.fall|Einbindetiefe.fall]]

## Themen

- [[Tiefe der Stütze im Köcher]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Höhe der Stütze mal ihr Beiwert, aber nie weniger als 500 mm. Steckt sie
weniger tief, werden die Kräfte im Köcher rasch grösser, und die Stäbe der
Stütze finden kaum Platz, sich zu verankern.
