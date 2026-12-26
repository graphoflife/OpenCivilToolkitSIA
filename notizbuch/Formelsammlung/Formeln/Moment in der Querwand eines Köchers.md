---
erzeugt: f36d6d7e1c52
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Moment in der Mitte der Querwand; die Last verteilt sich auf die Breite des Lochs»*

$$
M_{w,Ed} = \frac{H_o \cdot b_0}{8}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $H_o$ | – | kN | [[Obere Kraft in einem Köcher]] |
| $b_0$ | – | mm | [[Äussere Breite eines Köchers]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{w,Ed} = \frac{H_o \cdot b_0}{8} = \frac{274.3\,\mathrm{kN} \cdot 1050\,\mathrm{mm}}{8} = 36\,\mathrm{kNm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#Querwand.im_koecher|Querwand.im_koecher]]

## Themen

- [[Biegung der Querwand]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Querwand ist ein Balken zwischen den zwei Längswänden. Die Stütze drückt in
ihrer Mitte dagegen; im Verguss breitet sich der Druck aus und verteilt sich auf
die Breite des Lochs. Das gibt in der Mitte ein Achtel der Kraft mal der
äusseren Breite.
