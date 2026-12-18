---
erzeugt: 44326d3cf769
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.2.5.8"
---
> [!info] Normstelle
> SIA 262:2025, 5.2.5.8

*In der Herleitung: «Mit Endhaken: um 15·Ø kürzer, mindestens 10·Ø»*

$$
l_{bd,red} = \max\left[l_{bd} - 15 \cdot \varnothing_x;\ 10 \cdot \varnothing_x\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_{bd}$ | – | mm | [[Verankerungslänge nach Näherungsstufe 2]] |
| $\varnothing_x$ | Durchmesser der Querbewehrung unten | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  l_{bd,red} &= \max\left[l_{bd} - 15 \cdot \varnothing_x;\ 10 \cdot \varnothing_x\right] \\
  &= \max\left[292\,\mathrm{mm} - 15 \cdot 12\,\mathrm{mm};\ 10 \cdot 12\,\mathrm{mm}\right] \\
  &= 120\,\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.nachweis.verankerung#schreiben|schreiben]]

## Themen

- [[Verankerung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Endhaken hält den Stab am Ende fest: er stützt sich im Beton ab und
übernimmt einen Teil der Kraft, die sonst über die gerade Länge in den
Beton ginge. Darum darf die Verankerungslänge um $15 \cdot \varnothing$
kürzer sein, nie aber kürzer als $10 \cdot \varnothing$
(SIA 262:2025, 5.2.5.8). Als Endhaken zählt eine Biegung um mindestens
135° mit einem Schenkel von $5 \cdot \varnothing$, mindestens 50 mm.

Im Beispiel, Ø 12: $292 - 15 \cdot 12 = 112$ mm, doch mindestens
$10 \cdot 12 = 120$ mm – die Untergrenze gilt. Dieselbe Minderung erlaubt
die Norm unter Querdruck; den Druck der Sohlpressung rechnet das Werkzeug
aber nicht an, nach Vorgabe, nicht nachgeschlagen.
