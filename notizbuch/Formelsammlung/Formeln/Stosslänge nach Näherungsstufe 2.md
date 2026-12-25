---
erzeugt: 0cada31b395a
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.2.6.6"
---
> [!info] Normstelle
> SIA 262:2025, 5.2.6.6

*In der Herleitung: «Stosslänge mit der Bewehrung des Fundaments»*

$$
l_{sd} = \max\left[1.2 \cdot l_{bd};\ 15 \cdot \varnothing_A\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_{bd}$ | – | mm | [[Verankerungslänge nach Näherungsstufe 2]] |
| $\varnothing_A$ | Durchmesser des gerippten Stabs | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
l_{sd} = \max\left[1.2 \cdot l_{bd};\ 15 \cdot \varnothing_A\right] = \max\left[1.2 \cdot 674\,\mathrm{mm};\ 15 \cdot 20\,\mathrm{mm}\right] = 808\,\mathrm{mm}
$$

## Gebraucht von

- [[Stosslänge weit auseinander liegender Stäbe]]

## Im Code

- [[opencivil.verbindungen.mittel.anker#stosslaenge_schreiben|stosslaenge_schreiben]]

## Themen

- [[Anker auf Zug]]
- [[Länge der Stäbe]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wo sich Stäbe übergreifen, drücken zwei Verankerungen auf denselben Beton. Darum
ist der Stoss länger als die Verankerung eines einzelnen Stabs.
