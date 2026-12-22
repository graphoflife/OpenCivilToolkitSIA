---
erzeugt: 5c6ba387c3b5
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.4.1.3"
---
> [!info] Normstelle
> SIA 262:2025, 4.4.1.3

*In der Herleitung: «Rissaktive Dicke unter Biegung: höchstens die dünnste Wand im gezogenen Teil»*

$$
t = \min\left[\frac{h}{3};\ t_w\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | Ausdehnung des Betons in Zugrichtung | mm | Zwischenwert |
| $t_w$ | Dicke der dünnsten Wand | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
t = \min\left[\frac{h}{3};\ t_w\right] = \min\left[\frac{600\,\mathrm{mm}}{3};\ 150\,\mathrm{mm}\right] = 150\,\mathrm{mm}
$$

## Im Code

- [[opencivil.nachweis.rissgroessen#protokoll_dicke_unter_biegung|protokoll_dicke_unter_biegung]]

## Themen

- [[Sprödes Versagen je Richtung]]
- [[Zwängung auf Biegung]]
- [[Spannung-Dehnung-Analyse]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein dickes Bauteil reisst nicht über die ganze Dicke zugleich, und der
[[Beiwert für die Dicke]] mindert darum seine Zugfestigkeit. Massgebend ist
die kleinste Abmessung des gezogenen Teils; bei Platten und Rechtecken unter
Biegung ist es ein Drittel der Höhe (SIA 262:2025, 4.4.1.3).

Hat der Querschnitt Stege und Platten, ist der gezogene Teil dünner als die
Höhe vermuten lässt. Beim Plattenbalken mit einem Steg von 200 mm, 1000 mm
hoch, zieht ein positives Moment am Steg: $t = 200$ mm statt
$1000/3 = 333$ mm. Damit steigt $k_t$ von 0.857 auf 0.909, und mit ihm
das Rissmoment.

$t_w$ misst das Werkzeug in der Zeichnung: von jedem gezogenen Stück des
Rands senkrecht durch den Beton bis zum nächsten Rand, davon das kleinste.
Ein voller Querschnitt – Rechteck, Trapez, Kreis – hat keine Wände; dort
bleibt es beim Drittel der Höhe.
