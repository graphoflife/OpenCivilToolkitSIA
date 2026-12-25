---
erzeugt: 2f0d77f32c28
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Streifen unter einem Flansch, Länge»*

$$
b_f = \min\left[b_p;\ b + 2 \cdot c\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_p$ | Breite der Fussplatte, in der Richtung der Flansche | mm | Vorgabe |
| $b$ | – | mm | Zwischenwert |
| $c$ | – | mm | [[Wirksamer Überstand eines Blechs]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
b_f = \min\left[b_p;\ b + 2 \cdot c\right] = \min\left[300\,\mathrm{mm};\ 200\,\mathrm{mm} + 2 \cdot 61.6\,\mathrm{mm}\right] = 300\,\mathrm{mm}
$$

## Gebraucht von

- [[Breite des Streifens unter dem Steg]]
- [[Wirksame Fläche unter einer Fussplatte]]

## Im Code

- [[opencivil.verbindungen.arten.stuetzenfuss#Stuetzenfuss._flansch_schreiben|Stuetzenfuss._flansch_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Streifen reicht seitlich um den Überstand $c$ über den Flansch hinaus,
höchstens bis an den Rand der Platte.
