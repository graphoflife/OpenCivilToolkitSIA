---
erzeugt: cd4c7457497f
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.9.1.1"
---
> [!info] Normstelle
> SIA 265:2012, 6.9.1.1

*In der Herleitung: «Was die Stirn trägt, längs der Faser gedrückt»*

$$
R_{c,0,d} = 0.8 \cdot \eta_w \cdot f_{c,0,d} \cdot b_K \cdot l_K
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{c,0,d}$ | Bemessungswert der Druckfestigkeit in Faserrichtung | N/mm² | Vorgabe |
| $b_K$ | – | mm | Zwischenwert |
| $l_K$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  R_{c,0,d} &= 0.8 \cdot \eta_w \cdot f_{c,0,d} \cdot b_K \cdot l_K \\
  &= 0.8 \cdot 1 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} \\
  &= 227.4\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_druck#Querdruck|Querdruck._stirn]]

## Themen

- [[Druck zwischen den Hölzern]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Längs der Faser trägt Holz am meisten. Stösst die Stirn gegen ein anderes Holz,
greifen die harten Jahrringe in die weichen des Gegenübers und drücken sich ein:
darum zählen nur 80 % der Druckfestigkeit.
