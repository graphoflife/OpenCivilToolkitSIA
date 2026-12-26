---
erzeugt: 7115a47bfec4
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «So stark drückt die Stütze oben gegen den Köcher»*

$$
H_o = \frac{3}{2} \cdot \frac{M_{Ed}}{t} + \frac{5}{4} \cdot V_{Ed}
$$

*In der Herleitung: «So stark drückt die Stütze oben gegen den Köcher»*

$$
H_o = \frac{6}{5} \cdot \frac{M_{Ed}}{t} + \frac{6}{5} \cdot V_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $t$ | Wie tief die Stütze im Köcher steckt | mm | Vorgabe |
| $V_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
H_o = \frac{3}{2} \cdot \frac{M_{Ed}}{t} + \frac{5}{4} \cdot V_{Ed} = \frac{3}{2} \cdot \frac{150\,\mathrm{kNm}}{950\,\mathrm{mm}} + \frac{5}{4} \cdot 30\,\mathrm{kN} = 274.3\,\mathrm{kN}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
H_o = \frac{6}{5} \cdot \frac{M_{Ed}}{t} + \frac{6}{5} \cdot V_{Ed} = \frac{6}{5} \cdot \frac{150\,\mathrm{kNm}}{750\,\mathrm{mm}} + \frac{6}{5} \cdot 30\,\mathrm{kN} = 276\,\mathrm{kN}
$$

## Gebraucht von

- [[Druck in der Strebe eines Köchers]]
- [[Moment in der Querwand eines Köchers]]
- [[Senkrechter Zug in einem Köcher]]
- [[Untere Kraft in einem Köcher]]

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#kraft_oben_schreiben|kraft_oben_schreiben]]

## Themen

- [[Druck der Stütze gegen den Köcher]]
- [[Ringe oben im Köcher]]
- [[Ringe unten im Köcher]]
- [[Biegung der Querwand]]
- [[Strebe in den Längswänden]]
- [[Senkrechte Stäbe des Köchers]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Stütze will sich im Köcher drehen und stützt sich oben und unten an
entgegengesetzten Wänden ab. Bei glatten Flächen liegen die zwei Kräfte zwei
Drittel der Tiefe auseinander, bei rauen fünf Sechstel. Die Querkraft kommt
dazu: sie greift am oberen Rand an und dreht im gleichen Sinn.
