---
erzeugt: ff026f28e040
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Streifen unter dem Steg, Länge zwischen den Flanschstreifen»*

$$
l_s = h - 2 \cdot t_f - 2 \cdot \min\left[c;\ \frac{h}{2} - t_f\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | – | mm | Zwischenwert |
| $t_f$ | – | mm | Zwischenwert |
| $c$ | – | mm | [[Wirksamer Überstand eines Blechs]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  l_s &= h - 2 \cdot t_f - 2 \cdot \min\left[c;\ \frac{h}{2} - t_f\right] \\
  &= 200\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} - 2 \cdot \min\left[61.6\,\mathrm{mm};\ \frac{200\,\mathrm{mm}}{2} - 15\,\mathrm{mm}\right] \\
  &= 46.8\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Wirksame Fläche unter einer Fussplatte]]

## Im Code

- [[opencivil.verbindungen.arten.stuetzenfuss#Stuetzenfuss|Stuetzenfuss._flaeche_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Was zwischen den beiden Flanschstreifen übrig bleibt. Ist die Platte dick,
stossen diese in der Mitte zusammen, und die Länge ist null.
