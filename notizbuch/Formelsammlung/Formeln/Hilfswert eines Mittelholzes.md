---
erzeugt: 21b6cfd520b8
art: formel
tags: [formel]
normstelle: "SIA 265:2012, Tabelle 42, (131)"
---
> [!info] Normstelle
> SIA 265:2012, Tabelle 42, (131)

*In der Herleitung: «Hilfswert je Fuge am Mittelholz»*

$$
k_{\beta,2} = 2 \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_2$ | – | mm | Zwischenwert |
| $t_{2,2}$ | – | mm | [[Holzdicke für vollen Widerstand]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
k_{\beta,2} = 2 \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right) = 2 \cdot \min\left(1;\ \frac{75\,\mathrm{mm}}{106.3\,\mathrm{mm}}\right) = 1.411
$$

## Gebraucht von

- [[Hilfswerte aller Scherfugen, mehrere Bleche]]

## Im Code

- [[opencivil.verbindungen.mittel.stabduebel#Schlitztrag.hilfswerte_schreiben|Schlitztrag.hilfswerte_schreiben]]

## Themen

- [[Stabdübel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Holz zwischen zwei Blechen wird von beiden Seiten gehalten. Ist es dick
genug, bildet der Stabdübel an jeder Fuge ein Fliessgelenk, und der Beiwert ist
2. Ist es dünner, drückt der Stabdübel das Holz auf seiner ganzen Dicke
zusammen, und der Widerstand sinkt im Verhältnis der Dicken.
