---
erzeugt: 0e8c3675d524
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Moment, das die Fuge mit dieser Normalkraft trägt, um ihre Mitte»*

$$
M_{Rd} = \left(Z_{Rd} + P_{Ed}\right) \cdot \frac{d - x_R}{2} + Z_{Rd} \cdot z_s
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $Z_{Rd}$ | – | kN | [[Zug einer Lage neben der gedrückten Zone]] |
| $P_{Ed}$ | – | kN | [[Druck aus der Normalkraft]] |
| $d$ | Dicke der Fuge, in der Richtung von V | mm | Vorgabe |
| $x_R$ | – | mm | [[Gedrückte Zone einer Fuge]] |
| $z_s$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  M_{Rd} &= \left(Z_{Rd} + P_{Ed}\right) \cdot \frac{d - x_R}{2} + Z_{Rd} \cdot z_s \\
  &= \left(262.3\,\mathrm{kN} + 150\,\mathrm{kN}\right) \cdot \frac{250\,\mathrm{mm} - 41.2\,\mathrm{mm}}{2} + 262.3\,\mathrm{kN} \cdot 84\,\mathrm{mm} \\
  &= 65.1\,\mathrm{kNm}
\end{aligned}
$$

## Gebraucht von

- [[Erfüllungsgrad]]

## Im Code

- [[opencivil.verbindungen.nachweise_fuge#Fugenmoment|Fugenmoment._moment]]

## Themen

- [[Normalkraft und Moment in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Drei Kräfte halten das Moment: der Druck der Fuge am einen Rand, der Zug der Stäbe
am anderen und die Normalkraft in der Mitte. Ihre Momente um die Mitte der Dicke
zusammen sind der Widerstand. Eine Wand mit Last von oben trägt darum mehr Moment
als dieselbe Wand ohne.
