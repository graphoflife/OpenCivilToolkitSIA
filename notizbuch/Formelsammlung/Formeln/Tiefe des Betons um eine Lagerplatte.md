---
erzeugt: 7d7031335d92
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Tiefe des Betons, in dessen Mitte die Platte liegt»*

$$
d_c = l_p + 2 \cdot \min\left[a_R;\ d - a_R - l_p\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_p$ | Länge der Lagerplatte, längs des Trägers | mm | Vorgabe |
| $a_R$ | Abstand der Lagerplatte vom vorderen Rand des Betons | mm | Vorgabe |
| $d$ | Tiefe des Betons, längs des Trägers | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  d_c &= l_p + 2 \cdot \min\left[a_R;\ d - a_R - l_p\right] \\
  &= 150\,\mathrm{mm} + 2 \cdot \min\left[40\,\mathrm{mm};\ 250\,\mathrm{mm} - 40\,\mathrm{mm} - 150\,\mathrm{mm}\right] \\
  &= 230\,\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.stahlauflager#Stahlauflager.form_schreiben|Stahlauflager.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die örtliche Pressung setzt voraus, dass der Beton auf beiden Seiten der Platte
gleich weit reicht. Liegt sie näher an der Kante, zählt darum hinten nur so viel
Beton wie vorn.
