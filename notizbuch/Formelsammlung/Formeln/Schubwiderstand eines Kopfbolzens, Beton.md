---
erzeugt: fa050b2827f3
art: formel
tags: [formel]
normstelle: "SIA 264:2014, 6.1.2.1, (30) und (31)"
---
> [!info] Normstelle
> SIA 264:2014, 6.1.2.1, (30) und (31)

*In der Herleitung: «Was der Beton vor einem Bolzen auf Schub trägt»*

$$
P_{Rd,c} = \frac{0.29 \cdot \left(d\right)^{2} \cdot \sqrt{f_{ck} \cdot E_{cm}}}{1.25}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d$ | Durchmesser des Schafts | mm | Vorgabe |
| $f_{ck}$ | Charakteristische Zylinderdruckfestigkeit | N/mm² | Vorgabe |
| $E_{cm}$ | Mittelwert des Elastizitätsmoduls | N/mm² | [[Mittelwert des Elastizitätsmoduls]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  P_{Rd,c} &= \frac{0.29 \cdot \left(d\right)^{2} \cdot \sqrt{f_{ck} \cdot E_{cm}}}{1.25} \\
  &= \frac{0.29 \cdot \left(22\,\mathrm{mm}\right)^{2} \cdot \sqrt{30\,\mathrm{N}/\mathrm{mm}^{2} \cdot 33620\,\mathrm{N}/\mathrm{mm}^{2}}}{1.25} \\
  &= 112.8\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.mittel.kopfbolzen#stauchung_schreiben|stauchung_schreiben]]

## Themen

- [[Beton auf Schub]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Bolzen unter Schub zerdrückt vor seinem Fuss den Beton. Was dieser trägt,
hängt von seiner Festigkeit und seiner Steifigkeit ab, und vom Quadrat des
Durchmessers.
