---
erzeugt: 36c1e762897e
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.5.3.7"
---
> [!info] Normstelle
> SIA 262:2025, 5.5.3.7

*In der Herleitung: «Beginn der Verankerung, von der Achse»*

$$
x_A = \min\left[\frac{c_x}{2} + 3 \cdot d_v;\ \frac{B_x}{2}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $c_x$ | Breite der Stütze in x | m | Vorgabe |
| $d_v$ | – | mm | [[Mittlere statische Höhe]] |
| $B_x$ | Länge der Sohle in x | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
x_A = \min\left[\frac{c_x}{2} + 3 \cdot d_v;\ \frac{B_x}{2}\right] = \min\left[\frac{0.4\,\mathrm{m}}{2} + 3 \cdot 534\,\mathrm{mm};\ \frac{2.6\,\mathrm{m}}{2}\right] = 1.3\,\mathrm{m}
$$

## Gebraucht von

- [[Gerade Länge der Verankerung]]

## Im Code

- [[opencivil.fundament.konstruktiv#Verankerung.ein_teil|Verankerung.ein_teil]]

## Themen

- [[Verankerung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die untere Bewehrung muss ihre volle Kraft von der Stütze bis ein Stück
jenseits des Nachweisschnitts des Durchstanzens behalten; erst dahinter zählt
ihre Verankerung. Nach SIA 262:2025, 5.5.3.7 beginnt sie $2.5 \cdot d_v$
jenseits dieses Schnitts, also $3 \cdot d_v$ vom Rand der Stütze. Von der
Achse aus sind das $c/2 + 3 \cdot d_v$; reicht das über den Rand der Sohle
hinaus, beginnt sie am Rand, $x_A = B/2$.

Im Beispiel ist $0.2 + 3 \cdot 0.534 = 1.80$ m mehr als $B_x/2 = 1.3$ m: für
gerade Stäbe bleibt keine Länge ([[Gerade Länge der Verankerung]]), und es
braucht aufgebogene Stäbe, deren lotrechter Schenkel zählt. Am Einzelfundament
misst $d_v$ bis zur [[Mittlere statische Höhe|Mitte beider unteren Lagen]]; am
Streifen gilt die Regel sinngemäss, mit der statischen Höhe der Bewehrung quer
zur Wand.
