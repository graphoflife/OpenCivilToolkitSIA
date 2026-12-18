---
erzeugt: 7526a192638c
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.1.4.2.5"
---
> [!info] Normstelle
> SIA 262:2025, 4.1.4.2.5

*In der Herleitung: «Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug unten»*

$$
\left(x/d\right)^{+} = \frac{x^{+}}{d_{2,x}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $x^{+}$ | Höhe der Druckzone | mm | [[Druckzonenhöhe aus dem Kräftegleichgewicht]] |
| $d_{2,x}$ | – | mm | [[Statische Höhe]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\left(x/d\right)^{+} = \frac{x^{+}}{d_{2,x}} = \frac{62.7\,\mathrm{mm}}{243.1\,\mathrm{mm}} = 0.258
$$

## Im Code

- [[opencivil.fundament.biegung#Druckzonenhoehe.ein_teil|Druckzonenhoehe.ein_teil]]
- [[opencivil.nachweis.duktilitaet#Duktilitaet.protokoll_lage|Duktilitaet.protokoll_lage]]
- [[opencivil.nachweis.kennzahlen#Plattenkennzahlen._handrechnung|Plattenkennzahlen._handrechnung]]
- [[opencivil.nachweis.qa_kennzahlen#KennzahlenQA|KennzahlenQA._biegung]]

## Themen

- [[Kennzahlen]]
- [[Duktilität]]
- [[Druckzonenhöhe]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Druckzonenhöhe im Verhältnis zur statischen Höhe der Lage. Über die
Ebenheit des Querschnitts ist sie mit den Dehnungen verknüpft: bei
Randstauchung $\varepsilon_{cu}$ ist die Stahldehnung
$\varepsilon_{cu}\,(1 - x/d)/(x/d)$. Ein kleines $x/d$ heisst grosse
Stahldehnung, also viel Fliessen vor dem Bruch – deshalb die Grenze in der
[[Bedingung der Duktilität]].
