---
erzeugt: 18cf64edce05
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.2.2.2, Figur 25"
---
> [!info] Normstelle
> SIA 263:2013, 6.2.2.2, Figur 25

*In der Herleitung: «Der Anschluss ist länger als 15 · d»*

$$
\beta_{Lf} = 1 - \frac{L_j - 15 \cdot d}{200 \cdot d}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $L_j$ | – | mm | Zwischenwert |
| $d$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\beta_{Lf} = 1 - \frac{L_j - 15 \cdot d}{200 \cdot d} = 1 - \frac{455\,\mathrm{mm} - 15 \cdot 20\,\mathrm{mm}}{200 \cdot 20\,\mathrm{mm}} = 0.961
$$

## Gebraucht von

- [[Scherwiderstand, abgemindert]]

## Im Code

- [[opencivil.verbindungen.mittel.schraube#abscheren_schreiben|abscheren_schreiben]]

## Themen

- [[Abscheren der Schrauben]]
- [[Schrauben]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Sitzen viele Schrauben hintereinander, bekommen die an den Enden mehr Kraft als
die in der Mitte: das Blech dehnt sich dazwischen. In einem kurzen Anschluss
gleicht sich das beim Fliessen aus, in einem langen reisst die äusserste
Schraube vorher. Ab dem 15-Fachen des Durchmessers zählt darum jede Schraube
etwas weniger.
