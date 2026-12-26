---
erzeugt: 03cc03a618e9
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Der grösste Druck, als wäre er auf der ganzen Länge so gross; H zieht positiv»*

$$
F_{Ed} = \frac{6 \cdot M_{Ed}}{b_1} - H_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $b_1$ | – | mm | [[Länge des Stegs hinter einem Blech]] |
| $H_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{Ed} = \frac{6 \cdot M_{Ed}}{b_1} - H_{Ed} = \frac{6 \cdot 5\,\mathrm{kNm}}{300\,\mathrm{mm}} - 0\,\mathrm{kN} = 100\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_einleitung#Blecheinleitung|Blecheinleitung._druck]]

## Themen

- [[Steg hinter einem Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Moment eines Blechs drückt am einen Ende und zieht am anderen. Für das
Ausweichen gilt der grösste Druck auf der ganzen Länge: einfach und auf der
sicheren Seite. Zieht das Blech so stark, dass nirgends Druck bleibt, entfällt
der Nachweis.
