---
erzeugt: 168e9d2d1324
art: formel
tags: [formel]
normstelle: "SIA 265:2012, Tabelle 42, (129)"
---
> [!info] Normstelle
> SIA 265:2012, Tabelle 42, (129)

*In der Herleitung: «Hilfswert je Fuge am Seitenholz»*

$$
k_{\beta,1} = 1.2 + 0.8 \cdot \frac{t_1 - t_{1,1}}{t_{1,2} - t_{1,1}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_1$ | – | mm | Zwischenwert |
| $t_{1,1}$ | – | mm | [[Holzdicke, ab der ein Stabdübel sich biegt]] |
| $t_{1,2}$ | – | mm | [[Holzdicke für vollen Widerstand]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
k_{\beta,1} = 1.2 + 0.8 \cdot \frac{t_1 - t_{1,1}}{t_{1,2} - t_{1,1}} = 1.2 + 0.8 \cdot \frac{65\,\mathrm{mm} - 24.6\,\mathrm{mm}}{69.6\,\mathrm{mm} - 24.6\,\mathrm{mm}} = 1.918
$$

## Gebraucht von

- [[Hilfswerte aller Scherfugen, ein Blech]]

## Im Code

- [[opencivil.verbindungen.mittel.stabduebel#Schlitztrag.hilfswerte_schreiben|Schlitztrag.hilfswerte_schreiben]]

## Themen

- [[Stabdübel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwischen der Dicke, ab der sich der Stabdübel überhaupt biegt, und jener, ab
der er voll trägt, wächst der Beiwert geradlinig von 1.2 auf 2. Dünner gilt
[[Hilfswert eines dünnen Seitenholzes]].
