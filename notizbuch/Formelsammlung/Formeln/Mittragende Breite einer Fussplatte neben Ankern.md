---
erzeugt: 21fdd7a62191
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Breite der Platte, die den Zug zum Flansch trägt: je Anker unter 45°»*

$$
b_t = \min\left[b;\ \left(n_A - 1\right) \cdot \min\left[p_A;\ d + 2 \cdot m\right] + 2 \cdot \min\left[\frac{d}{2} + m;\ \frac{b_p - \left(n_A - 1\right) \cdot p_A}{2}\right]\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | – | mm | Zwischenwert |
| $n_A$ | Anker je Seite der Stütze | – | Vorgabe |
| $p_A$ | Abstand der Anker untereinander, längs des Flanschs | mm | Vorgabe |
| $d$ | – | mm | Zwischenwert |
| $m$ | – | mm | [[Auskragung einer Fussplatte bis zu den Ankern]] |
| $b_p$ | Breite der Fussplatte, in der Richtung der Flansche | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  b_t &= \min\left[b;\ \left(n_A - 1\right) \cdot \min\left[p_A;\ d + 2 \cdot m\right] + 2 \cdot \min\left[\frac{d}{2} + m;\ \frac{b_p - \left(n_A - 1\right) \cdot p_A}{2}\right]\right] \\
  &= \min\left[200\,\mathrm{mm};\ \left(2 - 1\right) \cdot \min\left[150\,\mathrm{mm};\ 20\,\mathrm{mm} + 2 \cdot 50\,\mathrm{mm}\right] + 2 \cdot \min\left[\frac{20\,\mathrm{mm}}{2} + 50\,\mathrm{mm};\ \frac{300\,\mathrm{mm} - \left(2 - 1\right) \cdot 150\,\mathrm{mm}}{2}\right]\right] \\
  &= 200\,\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.einspannung#Eingespannt._flaeche_schreiben|Eingespannt._flaeche_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Kraft eines Ankers breitet sich bis zum Flansch unter 45° aus, nach jeder
Seite um $m$. Wo sich zwei Streifen überschneiden, zählt die Platte nur einmal, und
am Rand hört sie auf. Mehr als die Breite des Flanschs hält nicht mit.
