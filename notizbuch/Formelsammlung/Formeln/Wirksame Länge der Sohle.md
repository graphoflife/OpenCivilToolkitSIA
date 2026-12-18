---
erzeugt: 11cab80bf984
art: formel
tags: [formel]
normstelle: "SIA 267:2013, Figur 4"
---
> [!info] Normstelle
> SIA 267:2013, Figur 4

*In der Herleitung: «Wirksame Länge»*

$$
L' = L - 2 \cdot \left|e_L\right|
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $L$ | Länge des Fundaments | m | Vorgabe |
| $e_L$ | Ausmitte der Last an der Sohle | m | [[Ausmitte an der Sohle]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
L' = L - 2 \cdot \left|e_L\right| = 3\,\mathrm{m} - 2 \cdot \left|0.4\,\mathrm{m}\right| = 2.2\,\mathrm{m}
$$

## Im Code

- [[opencivil.geotechnik.ausmitte#wirksam_schreiben|wirksam_schreiben]]

## Themen

- [[Grundbruch]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie die [[Wirksame Breite der Sohle|wirksame Breite]], in der anderen
Richtung: das Moment $M_L$ um die Querachse schiebt die Last längs, und die
Länge, über der sie mittig steht, ist um $2\,|e_L|$ kürzer
(SIA 267:2013, Figur 4). Am Streifen gibt es sie nicht: er rechnet je Meter.
