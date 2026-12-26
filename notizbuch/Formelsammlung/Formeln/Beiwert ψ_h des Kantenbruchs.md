---
erzeugt: 37a092ea297c
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.2.5, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.2.5, aus zweiter Hand

*In der Herleitung: «Beiwert für dünnen Beton»*

$$
\psi_{h,V} = \max\left[\sqrt{\frac{1.5 \cdot c_1}{d_W}};\ 1\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $c_1$ | – | mm | Zwischenwert |
| $d_W$ | Dicke des Betons hinter der Platte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\psi_{h,V} = \max\left[\sqrt{\frac{1.5 \cdot c_1}{d_W}};\ 1\right] = \max\left[\sqrt{\frac{1.5 \cdot 1500\,\mathrm{mm}}{300\,\mathrm{mm}}};\ 1\right] = 2.74
$$

## Gebraucht von

- [[Kantenbruch vor mehreren Kopfbolzen]]

## Im Code

- [[opencivil.verbindungen.mittel.kopfbolzen#kante_schreiben|kante_schreiben]]

## Themen

- [[Beton auf Schub]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Ausbruch ist 1.5 · c_1 tief. Ist der Beton dünner, zählt die Fläche mit
seiner Dicke; damit ist der Verlust zu gross gerechnet, und dieser Beiwert gibt
einen Teil zurück.
