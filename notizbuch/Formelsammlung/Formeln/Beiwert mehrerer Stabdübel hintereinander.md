---
erzeugt: 628e7dde6543
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.1.4.2, (86)"
---
> [!info] Normstelle
> SIA 265:2012, 6.1.4.2, (86)

*In der Herleitung: «Mehrere hintereinander tragen je weniger»*

$$
k_{red} = \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $n$ | – | – | Zwischenwert |
| $a_1$ | Abstand untereinander, längs der Faser | mm | Vorgabe |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |
| $\alpha$ | – | ° | Zwischenwert, [[Winkel zwischen Kraft und Faser]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 4^{-0.1} \cdot \sqrt[4]{\frac{85\,\mathrm{mm}}{10 \cdot 12\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.799
\end{aligned}
$$

## Gebraucht von

- [[Widerstand eines Stabdübels im Holz]]
- [[Widerstand zweier Nägel an einer Stelle]]

## Im Code

- [[opencivil.verbindungen.mittel.stabduebel#reihe_schreiben|reihe_schreiben]]

## Themen

- [[Stabdübel im Holz]]
- [[Bolzen im Holz]]
- [[Nägel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Stehen mehrere Stabdübel in Faserrichtung hintereinander, tragen sie nicht
gleich viel, und das Holz kann entlang der Reihe spalten. Je mehr und je enger,
desto kleiner der Beiwert. Quer zur Faser gibt es diesen Einfluss nicht;
dazwischen wird geradlinig übergeleitet.

Eine Reihe mehr hilft darum mehr als eine Spalte mehr.
