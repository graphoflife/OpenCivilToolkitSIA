---
erzeugt: b31e295f01e8
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 4.2.6, (26)"
---
> [!info] Normstelle
> SIA 265:2012, 4.2.6, (26)

*In der Herleitung: «Oder an seinen beiden Flanken auf Abscheren, bis zum Hirnholz»*

$$
R_{v,d} = \eta_w \cdot 2 \cdot 0.6 \cdot f_{v,d} \cdot b \cdot l
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{v,d}$ | Bemessungswert der Schubfestigkeit | N/mm² | Vorgabe |
| $b$ | – | mm | Zwischenwert |
| $l$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.6 \cdot f_{v,d,\text{C24}} \cdot b \cdot l \\
  &= 1 \cdot 2 \cdot 0.6 \cdot 1.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 30\,\mathrm{mm} \cdot 345\,\mathrm{mm} \\
  &= 18.6\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_holz#HolzImAnschluss._block|HolzImAnschluss._block]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Statt hinten abzureissen, kann der Block an seinen beiden Flanken abscheren, bis
zum Hirnholz. Vollholz hat dort Risse vom Trocknen: es zählt nur 60 % der
Schubfestigkeit, beim Brettschichtholz sind es 80 %.
