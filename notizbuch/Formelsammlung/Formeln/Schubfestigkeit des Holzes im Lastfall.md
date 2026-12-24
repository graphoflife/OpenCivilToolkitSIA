---
erzeugt: 9bfe6d37fe27
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 3.3.2; 3.4.2.2"
---
> [!info] Normstelle
> SIA 265:2012, 3.3.2; 3.4.2.2

*In der Herleitung: «Schubfestigkeit, mit η»*

$$
\eta f_{v,d} = \eta_w \cdot f_{v,d}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Zwischenwert |
| $f_{v,d}$ | Bemessungswert der Schubfestigkeit | N/mm² | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\eta f_{v,d} = \eta_w \cdot f_{v,d,\text{GL24h}} = 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} = 1.44\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Im Code

- [[opencivil.nachweis.qa_holz#HolzSchubQA|HolzSchubQA._ein_fall]]

## Themen

- [[Holzquerschnitt]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Schubfestigkeit der Tabelle mit dem η des Falls – siehe
[[Beiwert der Bemessungswerte des Holzes]].
