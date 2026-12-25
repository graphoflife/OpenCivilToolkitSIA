---
erzeugt: fdd5caea9e3c
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Von der Achse der Stütze zur Mitte des Drucks»*

$$
z_c = \frac{h}{2} + \min\left[c;\ \frac{h_p - h}{2}\right] - \frac{d_f}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | – | mm | Zwischenwert |
| $c$ | – | mm | [[Wirksamer Überstand eines Blechs]] |
| $h_p$ | Länge der Fussplatte, in der Richtung des Stegs | mm | Vorgabe |
| $d_f$ | – | mm | [[Tiefe des Streifens unter einem Flansch]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  z_c &= \frac{h}{2} + \min\left[c;\ \frac{h_p - h}{2}\right] - \frac{d_f}{2} \\
  &= \frac{200\,\mathrm{mm}}{2} + \min\left[73.9\,\mathrm{mm};\ \frac{400\,\mathrm{mm} - 200\,\mathrm{mm}}{2}\right] - \frac{162.8\,\mathrm{mm}}{2} \\
  &= 92.5\,\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.einspannung#Eingespannt._flaeche_schreiben|Eingespannt._flaeche_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Platte drückt neben dem Flansch bis zum Abstand $c$, innen und aussen. Steht
aussen weniger Platte über, wird der Streifen schmaler, und seine Mitte rückt
nach innen.
