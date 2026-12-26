---
erzeugt: a22af41aae24
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Druck unter dem stärker belasteten Flansch»*

$$
C_{Ed} = \frac{N_{Ed}}{2} + \frac{M_{Ed}}{2 \cdot z_c}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $z_c$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
C_{Ed} = \frac{N_{Ed}}{2} + \frac{M_{Ed}}{2 \cdot z_c} = \frac{357.6\,\mathrm{kN}}{2} + \frac{4.24\,\mathrm{kNm}}{2 \cdot 92.5\,\mathrm{mm}} = 201.7\,\mathrm{kN}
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
