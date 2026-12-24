---
erzeugt: 71632a79b47a
art: formel
tags: [formel]
normstelle: ["SIA 265:2012, Tabelle 41, (120)", "SIA 265:2012, Tabelle 41, (124)"]
---
> [!info] Normstellen
> SIA 265:2012, Tabelle 41, (120) · SIA 265:2012, Tabelle 41, (124)

*In der Herleitung: «Hilfswert je Fuge am Seitenholz»*

$$
k_{\beta,1} = k_{\beta,0} \cdot \left(0.6 + 0.4 \cdot \frac{t_1 - t_{1,1}}{t_{1,2} - t_{1,1}}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_{\beta,0}$ | – | – | [[Hilfswert zweier dicker Hölzer]] |
| $t_1$ | – | mm | Zwischenwert |
| $t_{1,1}$ | – | mm | [[Seitenholz an Holz, ab dem der Stift sich biegt]] |
| $t_{1,2}$ | – | mm | [[Seitenholz an Holz, volle Dicke]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  k_{\beta,1} &= k_{\beta,0} \cdot \left(0.6 + 0.4 \cdot \frac{t_1 - t_{1,1}}{t_{1,2} - t_{1,1}}\right) \\
  &= 1.443 \cdot \left(0.6 + 0.4 \cdot \frac{60\,\mathrm{mm} - 31.4\,\mathrm{mm}}{89.9\,\mathrm{mm} - 31.4\,\mathrm{mm}}\right) \\
  &= 1.148
\end{aligned}
$$

## Gebraucht von

- [[Hilfswert der Scherfuge zweier Hölzer]]
- [[Hilfswerte aller Scherfugen, Holz an Holz]]

## Im Code

- [[opencivil.verbindungen.mittel.holz_an_holz#Holztrag._mit_knick_schreiben|Holztrag._mit_knick_schreiben]]

## Themen

- [[Bolzen im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwischen der Dicke, ab der sich der Bolzen einmal biegt, und der, ab der er sich
zweimal biegt, wächst der Hilfswert geradlinig von 60 auf 100 %.
