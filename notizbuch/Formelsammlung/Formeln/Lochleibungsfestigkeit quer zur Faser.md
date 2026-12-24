---
erzeugt: 3b16b67eb6de
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.1.4.3, Tabelle 18"
---
> [!info] Normstelle
> SIA 265:2012, 6.1.4.3, Tabelle 18

*In der Herleitung: «Quer zur Faser»*

$$
f_{h,2,90,k} = \frac{f_{h,2,0,k}}{1.35 + 0.015 \cdot d} \quad \left(f_{h,2,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{h,2,0,k}$ | – | N/mm² | [[Lochleibungsfestigkeit längs der Faser]] |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  f_{h,2,90,k} &= \frac{f_{h,2,0,k}}{1.35 + 0.015 \cdot d} \\
  &= \frac{27.42}{1.35 + 0.015 \cdot 12} \\
  &= 17.92\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(f_{h,2,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

## Gebraucht von

- [[Lochleibungsfestigkeit schräg zur Faser]]

## Im Code

- [[opencivil.verbindungen.mittel.stabduebel#_lochleibung_schreiben|_lochleibung_schreiben]]

## Themen

- [[Bolzen im Holz]]
- [[Stabdübel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Quer zur Faser gibt das Holz schneller nach. Bei Laubholz ist der Unterschied
kleiner, dort steht 0.9 statt 1.35.
