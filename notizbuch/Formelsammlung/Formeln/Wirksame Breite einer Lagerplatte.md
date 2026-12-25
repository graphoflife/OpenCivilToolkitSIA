---
erzeugt: 4572044bb247
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Breite, auf der die Platte drückt»*

$$
b_{eff} = \min\left[b_p;\ t_w + 2 \cdot c_w;\ b + 2 \cdot c_p\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_p$ | Breite der Lagerplatte, quer zum Träger | mm | Vorgabe |
| $t_w$ | – | mm | Zwischenwert |
| $c_w$ | – | mm | [[Wirksamer Überstand von Flansch und Lagerplatte]] |
| $b$ | – | mm | Zwischenwert |
| $c_p$ | – | mm | [[Wirksamer Überstand eines Blechs]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  b_{eff} &= \min\left[b_p;\ t_w + 2 \cdot c_w;\ b + 2 \cdot c_p\right] \\
  &= \min\left[200\,\mathrm{mm};\ 7.1\,\mathrm{mm} + 2 \cdot 55.9\,\mathrm{mm};\ 150\,\mathrm{mm} + 2 \cdot 49.3\,\mathrm{mm}\right] \\
  &= 118.9\,\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.stahlauflager#Stahlauflager|Stahlauflager._flaeche_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Drei Grenzen: die Platte selbst, was Flansch und Platte zusammen neben dem Steg
halten, und was die Platte allein neben dem Flansch hält.
