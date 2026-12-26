---
erzeugt: ee52499c41c9
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.2.5, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.2.5, aus zweiter Hand

*In der Herleitung: «Beiwert für einen zweiten nahen Rand»*

$$
\psi_{s,V} = \min\left[0.7 + 0.3 \cdot \frac{c_2}{1.5 \cdot c_1};\ 1\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $c_2$ | – | mm | Zwischenwert |
| $c_1$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  \psi_{s,V} &= \min\left[0.7 + 0.3 \cdot \frac{c_2}{1.5 \cdot c_1};\ 1\right] \\
  &= \min\left[0.7 + 0.3 \cdot \frac{1500\,\mathrm{mm}}{1.5 \cdot 1500\,\mathrm{mm}};\ 1\right] \\
  &= 0.9
\end{aligned}
$$

## Gebraucht von

- [[Kantenbruch vor mehreren Kopfbolzen]]

## Im Code

- [[opencivil.verbindungen.mittel.kopfbolzen#kante_schreiben|kante_schreiben]]

## Themen

- [[Beton auf Schub]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Steht neben der Kante, zu der die Querkraft drückt, ein zweiter Rand nahe, in
einer Ecke etwa, so ist der Ausbruch gestört. Ab 1.5 · c_1 merkt er nichts mehr
davon.
