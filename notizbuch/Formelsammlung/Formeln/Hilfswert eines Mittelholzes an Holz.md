---
erzeugt: c15b8b7ea538
art: formel
tags: [formel]
normstelle: "SIA 265:2012, Tabelle 41, (121)"
---
> [!info] Normstelle
> SIA 265:2012, Tabelle 41, (121)

*In der Herleitung: «Hilfswert je Fuge am Mittelholz»*

$$
k_{\beta,2} = k_{\beta,0} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_{\beta,0}$ | – | – | [[Hilfswert zweier dicker Hölzer]] |
| $t_2$ | – | mm | Zwischenwert |
| $t_{2,2}$ | – | mm | [[Mittelholz an Holz, volle Dicke]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
k_{\beta,2} = k_{\beta,0} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right) = 1.414 \cdot \min\left(1;\ \frac{120\,\mathrm{mm}}{64\,\mathrm{mm}}\right) = 1.414
$$

## Gebraucht von

- [[Hilfswerte aller Scherfugen, Holz an Holz]]

## Im Code

- [[opencivil.verbindungen.mittel.holz_an_holz#Laschentrag.hilfswerte_schreiben|Laschentrag.hilfswerte_schreiben]]

## Themen

- [[Bolzen im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Mittelholz hat keinen Knick wie das Seitenholz: von beiden Seiten gleich
belastet kann sich der Bolzen darin nicht schräg stellen. Unter der vollen Dicke
drückt er es überall zusammen, und der Hilfswert sinkt geradlinig auf null.
