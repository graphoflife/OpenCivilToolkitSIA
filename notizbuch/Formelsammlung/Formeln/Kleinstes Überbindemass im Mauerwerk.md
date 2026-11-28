---
erzeugt: 83c5ad2492d6
art: formel
tags: [formel]
normstelle: "SIA 266:2015, 5.1.1.2"
---
> [!info] Normstelle
> SIA 266:2015, 5.1.1.2

*In der Herleitung: «Kleinstes Überbindemass längs der Wand»*

$$
\ddot{u}_{min} = \frac{l_{St}}{5}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_{St}$ | Länge eines Steins | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\ddot{u}_{min} = \frac{l_{St}}{5} = \frac{300\,\mathrm{mm}}{5} = 60\,\mathrm{mm}
$$

## Im Code

- [[opencivil.mauerwerk.konstruktion#Ueberbindemass.stelle|Ueberbindemass.stelle]]

## Themen

- [[Mauerwerk]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Stossfugen zweier Lagen dürfen nicht übereinander liegen, sonst trennen
sie die Wand in Säulen, die einzeln tragen. Längs der Wand müssen sich die
Steine darum um mindestens ein Fünftel ihrer Länge überdecken (5.1.1.2);
im Verbandmauerwerk zusätzlich quer zur Wand um mindestens 40 mm (5.1.1.3),
damit die Schichten über die Dicke zusammenwirken.

Steinlänge und Überbindemass gibt man in der Kachel «Konstruktion» ein;
die Vorgabe, ein Stein von 300 mm, halb versetzt, ist nicht nachgeschlagen.
