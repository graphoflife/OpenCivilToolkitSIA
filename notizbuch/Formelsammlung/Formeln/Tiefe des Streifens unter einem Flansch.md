---
erzeugt: afa07f814dc8
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Streifen unter einem Flansch, Tiefe»*

$$
d_f = t_f + \min\left[c;\ \frac{h_p - h}{2}\right] + \min\left[c;\ \frac{h}{2} - t_f\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_f$ | – | mm | Zwischenwert |
| $c$ | – | mm | [[Wirksamer Überstand eines Blechs]] |
| $h_p$ | Länge der Fussplatte, in der Richtung des Stegs | mm | Vorgabe |
| $h$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  d_f &= t_f + \min\left[c;\ \frac{h_p - h}{2}\right] + \min\left[c;\ \frac{h}{2} - t_f\right] \\
  &= 15\,\mathrm{mm} + \min\left[61.6\,\mathrm{mm};\ \frac{300\,\mathrm{mm} - 200\,\mathrm{mm}}{2}\right] + \min\left[61.6\,\mathrm{mm};\ \frac{200\,\mathrm{mm}}{2} - 15\,\mathrm{mm}\right] \\
  &= 126.6\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Hebelarm des Drucks unter einem Flansch]]
- [[Wirksame Fläche unter einer Fussplatte]]

## Im Code

- [[opencivil.verbindungen.arten.stuetzenfuss#Stuetzenfuss._flansch_schreiben|Stuetzenfuss._flansch_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Dicke des Flanschs, dazu nach aussen und nach innen der Überstand $c$: aussen
höchstens bis an den Rand der Platte, innen höchstens bis zur Mitte des Profils.
