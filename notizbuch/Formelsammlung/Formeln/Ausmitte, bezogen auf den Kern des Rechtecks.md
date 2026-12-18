---
erzeugt: d301c8d534c2
art: formel
tags: [formel]
normstelle: "Kap. 11.4"
---
> [!info] Normstelle
> Kap. 11.4

*In der Herleitung: «Ausmitte, bezogen auf den Kern»*

$$
\eta_K = \frac{\left|e_x\right|}{B_x} + \frac{\left|e_y\right|}{B_y}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $e_x$ | Ausmitte der Last an der Sohle | m | [[Ausmitte an der Sohle]] |
| $B_x$ | Länge der Sohle in x | m | Vorgabe |
| $e_y$ | Ausmitte der Last an der Sohle | m | [[Ausmitte an der Sohle]] |
| $B_y$ | Länge der Sohle in y | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\eta_K = \frac{\left|e_x\right|}{B_x} + \frac{\left|e_y\right|}{B_y} = \frac{\left|0.038\,\mathrm{m}\right|}{2.6\,\mathrm{m}} + \frac{\left|0\,\mathrm{m}\right|}{2.2\,\mathrm{m}} = 0.015
$$

## Im Code

- [[opencivil.geotechnik.ausmitte#kern_schreiben|kern_schreiben]]

## Themen

- [[Resultierende im Kern]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Im Gebrauch soll die ganze Sohle gedrückt bleiben, die Fuge also nicht klaffen
(SIA 267:2013, 8.5.4.7). Eine Formel nennt die Norm dafür nicht; sie folgt aus
der [[Kleinste Pressung im Kern|kleinsten Pressung]] des Trapezes. An der
Ecke, die der Last am fernsten liegt, ist sie
$\frac{N}{A}\left(1 - 6\frac{|e_x|}{B_x} - 6\frac{|e_y|}{B_y}\right)$, und die
bleibt positiv, solange $\eta_K \le 1/6$ (Kap. 11.4).

Der Kern des Rechtecks ist damit eine Raute mit den Spitzen bei $B_x/6$ und
$B_y/6$ auf den Achsen. Liegt die Last auf einer Achse, ist das die bekannte
Kernweite; am Streifen gilt die [[Kernweite am Streifen]]. Im Beispiel ist
$\eta_K = 0.038/2.6 = 0.015$, die Resultierende liegt weit im Kern.
