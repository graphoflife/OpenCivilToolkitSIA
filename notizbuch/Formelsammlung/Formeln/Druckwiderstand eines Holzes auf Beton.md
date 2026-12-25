---
erzeugt: 88a60e139d35
art: formel
tags: [formel]
normstelle: ["SIA 265:2012, 6.9.1.3", "SIA 265:2012, 4.2.2.2, (11)"]
---
> [!info] Normstellen
> SIA 265:2012, 6.9.1.3 · SIA 265:2012, 4.2.2.2, (11)

*In der Herleitung: «Was die Stirn auf Stahl trägt, längs der Faser gedrückt»*

$$
R_{H,d} = \eta_w \cdot f_{c,0,d} \cdot A_H
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{c,0,d}$ | Bemessungswert der Druckfestigkeit in Faserrichtung | N/mm² | Vorgabe |
| $A_H$ | – | mm² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
R_{H,d} = \eta_w \cdot f_{c,0,d} \cdot A_H = 0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 19600\,\mathrm{mm}^{2} = 227.4\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_holzfuss#Holzpressung.am_fuss|Holzpressung.am_fuss]]

## Themen

- [[Druck im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Längs der Faser trägt Holz rund sechsmal so viel wie quer dazu: eine Stütze steht auf
ihren Fasern, eine Schwelle liegt darauf. Stösst Holz auf Holz, drücken sich die
harten Jahrringe ineinander, und die Stirn trägt nur das 0.8-Fache. Stahl und Beton
geben nicht nach; dort zählt die ganze Festigkeit.
