---
erzeugt: a14d04ce86f5
art: formel
tags: [formel]
normstelle: "Kap. 11.4"
---
> [!info] Normstelle
> Kap. 11.4

*In der Herleitung: «Kernweite»*

$$
e_K = \frac{B}{6}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $B$ | Breite der Sohle | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
e_K = \frac{B}{6} = \frac{1.2\,\mathrm{m}}{6} = 200\,\mathrm{mm}
$$

## Im Code

- [[opencivil.geotechnik.ausmitte#kern_schreiben|kern_schreiben]]

## Themen

- [[Resultierende im Kern]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Kern ist der Bereich, in dem die Resultierende liegen darf, ohne dass die
Fuge klafft. Am Streifen ist es ein Band um die Achse, $B/6$ zu jeder Seite:
bei $|e| = B/6$ wird die Trapezformel
$\frac{N}{B}\left(1 - 6\frac{|e|}{B}\right)$ am fernen Rand gerade null
(Kap. 11.4). Im Beispiel, $B = 1.2$ m, sind das 200 mm.

Im Gebrauch soll die Resultierende im Kern liegen (SIA 267:2013, 8.5.4.7):
dann liegt der Streifen auf seiner ganzen Breite auf. Fürs [[Kippen]] in der
Tragsicherheit gilt die doppelte Weite, $B/3$.
