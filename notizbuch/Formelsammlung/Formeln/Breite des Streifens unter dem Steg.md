---
erzeugt: 9950262650dd
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Streifen unter dem Steg, Breite»*

$$
b_s = \min\left[b_f;\ t_w + 2 \cdot c\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_f$ | – | mm | [[Länge des Streifens unter einem Flansch]] |
| $t_w$ | – | mm | Zwischenwert |
| $c$ | – | mm | [[Wirksamer Überstand eines Blechs]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
b_s = \min\left[b_f;\ t_w + 2 \cdot c\right] = \min\left[300\,\mathrm{mm};\ 9\,\mathrm{mm} + 2 \cdot 61.6\,\mathrm{mm}\right] = 132.2\,\mathrm{mm}
$$

## Gebraucht von

- [[Wirksame Fläche unter einer Fussplatte]]

## Im Code

- [[opencivil.verbindungen.arten.stuetzenfuss#Stuetzenfuss|Stuetzenfuss._flaeche_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Neben dem Steg drückt die Platte beidseits um den Überstand $c$ weiter, aber
nie breiter als der Streifen unter einem Flansch.
