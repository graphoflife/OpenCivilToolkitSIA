---
erzeugt: 926d6889de03
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 4.2.4.1, (21)"
---
> [!info] Normstelle
> SIA 265:2012, 4.2.4.1, (21)

*In der Herleitung: «Zugwiderstand des Restquerschnitts»*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot b_2 \cdot h_{net}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{t,0,d}$ | Bemessungswert der Zugfestigkeit in Faserrichtung | N/mm² | Vorgabe |
| $b_2$ | Breite des Gurts | mm | Vorgabe |
| $h_{net}$ | – | mm | [[Resthöhe unter einem Versatz]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot b_2 \cdot h_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 160\,\mathrm{mm} = 268.8\,\mathrm{kN}
$$

## Gebraucht von

- [[Ausnützung, linear zusammengezählt]]

## Im Code

- [[opencivil.verbindungen.nachweise_versatz#Versatzgurt._rest|Versatzgurt._rest]]

## Themen

- [[Gurt am Versatz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Zugfestigkeit längs der Faser auf der Fläche, die unter dem Einschnitt übrig
bleibt.
