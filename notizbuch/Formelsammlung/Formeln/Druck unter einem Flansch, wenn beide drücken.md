---
erzeugt: 53d783804cca
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Druck unter dem stärker belasteten Flansch»*

$$
C_{Ed} = \frac{N_{Ed}}{2} + \frac{M_{ges}}{2 \cdot z_c}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $M_{ges}$ | – | kNm | [[Moment unter einer Fussplatte mit Knagge]] |
| $z_c$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
C_{Ed} = \frac{N_{Ed}}{2} + \frac{M_{ges}}{2 \cdot z_c} = \frac{700\,\mathrm{kN}}{2} + \frac{27.8\,\mathrm{kNm}}{2 \cdot 93.1\,\mathrm{mm}} = 499.3\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_einspannung#Einspanndruck|Einspanndruck._druck]]

## Themen

- [[Druck unter dem Flansch]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Solange $M \leq N \cdot z_c$ ist, hält der Druck allein das Moment: beide Flansche
drücken, der eine mehr. An der Grenze drückt der andere gerade nicht mehr, und die
Anker beginnen zu ziehen.
