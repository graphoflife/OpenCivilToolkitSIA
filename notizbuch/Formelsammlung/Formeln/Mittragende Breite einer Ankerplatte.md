---
erzeugt: 2494742a9599
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Breite, auf der die Platte den Zug der Bolzen zum Blech trägt»*

$$
b_t = \min\left[m_1;\ \frac{p}{2}\right] + \min\left[m_1;\ \frac{h_B - p}{2}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $m_1$ | – | mm | Zwischenwert |
| $p$ | Abstand der zwei Reihen | mm | Vorgabe |
| $h_B$ | Höhe des Blechs, längs der Platte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  b_t &= \min\left[m_1;\ \frac{p}{2}\right] + \min\left[m_1;\ \frac{h_B - p}{2}\right] \\
  &= \min\left[54\,\mathrm{mm};\ \frac{160\,\mathrm{mm}}{2}\right] + \min\left[54\,\mathrm{mm};\ \frac{220\,\mathrm{mm} - 160\,\mathrm{mm}}{2}\right] \\
  &= 84\,\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.ankerplatte#Ankerplatte.form_schreiben|Ankerplatte.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Zug eines Bolzens breitet sich unter 45° aus, bis er am Blech ist. Zur Mitte
hin zählt höchstens der halbe Abstand der zwei Reihen, zum Ende hin höchstens
das, was vom Blech noch da ist: darüber hinaus hält niemand die Platte.
