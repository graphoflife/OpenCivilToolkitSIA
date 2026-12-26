---
erzeugt: a8b8255745ba
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.10.2, (51); 5.1.10.4"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.10.2, (51); 5.1.10.4

*In der Herleitung: «Druck und Biegung zusammen, mit ω = 1»*

$$
\eta = \frac{\sigma_{K,Ed}}{\sigma_{K,Rd}} + \frac{1}{1 - \frac{\sigma_{K,Ed}}{\sigma_{cr}}} \cdot \frac{\sigma_{z}}{f_{yd}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\sigma_{K,Ed}$ | – | N/mm² | [[Druckspannung in einem Blech am freien Knoten]], [[Druckspannung im Streifen eines Blechs]] |
| $\sigma_{K,Rd}$ | – | N/mm² | [[Knickspannung eines Blechs]] |
| $\sigma_{cr}$ | – | N/mm² | [[Kritische Spannung eines Blechs]] |
| $\sigma_{z}$ | – | N/mm² | [[Biegespannung quer zu einem Blech]] |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  \eta &= \frac{\sigma_{K,Ed}}{\sigma_{K,Rd}} + \frac{1}{1 - \frac{\sigma_{K,Ed}}{\sigma_{cr}}} \cdot \frac{\sigma_{z}}{f_{yd}} \\
  &= \frac{29.1\,\mathrm{N}/\mathrm{mm}^{2}}{137.7\,\mathrm{N}/\mathrm{mm}^{2}} + \frac{1}{1 - \frac{29.1\,\mathrm{N}/\mathrm{mm}^{2}}{224.5\,\mathrm{N}/\mathrm{mm}^{2}}} \cdot \frac{41\,\mathrm{N}/\mathrm{mm}^{2}}{338\,\mathrm{N}/\mathrm{mm}^{2}} \\
  &= 0.35
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freiesknicken._stelle|Freiesknicken._stelle]]

## Themen

- [[Knicken der Bleche]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein gedrücktes Blech, das sich quer biegt, weicht weiter aus, und der Druck
bekommt einen grösseren Hebel. Das sagt der Beiwert vor der Biegung: er wächst,
je näher der Druck an die kritische Spannung kommt. Die Biegung zählt elastisch
und mit ihrem grössten Wert auf der ganzen Länge.
