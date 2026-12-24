---
erzeugt: b5ed17aad5b4
art: formel
tags: [formel]
normstelle: "SIA 265:2012, Tabelle 42, (128)"
---
> [!info] Normstelle
> SIA 265:2012, Tabelle 42, (128)

*In der Herleitung: «Hilfswert je Scherfuge»*

$$
k_\beta = \sqrt{2} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_2$ | – | mm | Zwischenwert |
| $t_{2,2}$ | – | mm | [[Holzdicke für vollen Widerstand]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
k_\beta = \sqrt{2} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right) = \sqrt{2} \cdot \min\left(1;\ \frac{120\,\mathrm{mm}}{63.9\,\mathrm{mm}}\right) = 1.414
$$

## Im Code

- [[opencivil.verbindungen.mittel.stabduebel#Aussentrag.hilfswerte_schreiben|Aussentrag.hilfswerte_schreiben]]

## Themen

- [[Bolzen im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Liegen die Bleche aussen, sitzt der Stift in ihren dünnen Löchern fast wie in
einem Gelenk: er kann sich dort drehen. Darum bildet sich nur in der Mitte des
Holzes ein Fliessgelenk, und der Beiwert ist höchstens $\sqrt{2}$ statt 2 wie
bei einem Blech im Schlitz.

Ist das Holz dünner, drückt der Stift es auf der ganzen Dicke zusammen, bevor er
sich biegt. Der Beiwert sinkt dann im Verhältnis der Dicken.
