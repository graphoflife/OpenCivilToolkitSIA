---
erzeugt: 6c2c0a655b6f
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Fläche, die unter der Platte drückt»*

$$
A_{eff} = \min\left[b + 2 \cdot c;\ b_p\right] \cdot \min\left[h + 2 \cdot c;\ h_p\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | Breite der Stütze | mm | Vorgabe |
| $c$ | – | mm | [[Wirksamer Überstand eines Blechs]] |
| $b_p$ | Breite der Fussplatte, längs b | mm | Vorgabe |
| $h$ | Tiefe der Stütze | mm | Vorgabe |
| $h_p$ | Länge der Fussplatte, längs h | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  A_{eff} &= \min\left[b + 2 \cdot c;\ b_p\right] \cdot \min\left[h + 2 \cdot c;\ h_p\right] \\
  &= \min\left[140\,\mathrm{mm} + 2 \cdot 37\,\mathrm{mm};\ 180\,\mathrm{mm}\right] \cdot \min\left[140\,\mathrm{mm} + 2 \cdot 37\,\mathrm{mm};\ 180\,\mathrm{mm}\right] \\
  &= 32400\,\mathrm{mm}^{2}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.holzstuetze#Holzstuetze.form_schreiben|Holzstuetze.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Platte ragt neben der Stütze vor und biegt sich dort nach oben. Sie zählt nur so weit,
wie sie dabei elastisch bleibt, und nie weiter, als sie reicht. Eine doppelt so dicke
Platte drückt doppelt so weit.
