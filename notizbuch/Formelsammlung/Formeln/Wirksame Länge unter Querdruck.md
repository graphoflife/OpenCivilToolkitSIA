---
erzeugt: 45e755848a3b
art: formel
tags: [formel]
normstelle: "SIA 265:2012, Anhang C, (139)"
---
> [!info] Normstelle
> SIA 265:2012, Anhang C, (139)

*In der Herleitung: «Länge in der Faser, die mitträgt»*

$$
l_{ef} = l_K + \min\left[30\,\mathrm{mm};\ l_K;\ \frac{l_1}{2};\ v_1\right] + \min\left[30\,\mathrm{mm};\ l_K;\ \frac{l_1}{2};\ v_2\right]
$$

*In der Herleitung: «Länge in der Faser, die mitträgt»*

$$
l_{ef} = l_K + \min\left[30\,\mathrm{mm};\ l_K;\ \frac{l_1}{2};\ v_1\right] + \min\left[30\,\mathrm{mm};\ l_K;\ \frac{l_1}{2}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_K$ | – | mm | Zwischenwert |
| $l_1$ | – | mm | Zwischenwert |
| $v_1$ | – | mm | Zwischenwert |
| $v_2$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  l_{ef} &= l_K + \min\left[30\,\mathrm{mm};\ l_K;\ \frac{l_1}{2};\ v_1\right] + \min\left[30\,\mathrm{mm};\ l_K;\ \frac{l_1}{2};\ v_2\right] \\
  &= 140\,\mathrm{mm} + \min\left[30\,\mathrm{mm};\ 140\,\mathrm{mm};\ \frac{2000\,\mathrm{mm}}{2};\ 20\,\mathrm{mm}\right] + \min\left[30\,\mathrm{mm};\ 140\,\mathrm{mm};\ \frac{2000\,\mathrm{mm}}{2};\ 200\,\mathrm{mm}\right] \\
  &= 190\,\mathrm{mm}
\end{aligned}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  l_{ef} &= l_K + \min\left[30\,\mathrm{mm};\ l_K;\ \frac{l_1}{2};\ v_1\right] + \min\left[30\,\mathrm{mm};\ l_K;\ \frac{l_1}{2}\right] \\
  &= 140\,\mathrm{mm} + \min\left[30\,\mathrm{mm};\ 140\,\mathrm{mm};\ \frac{3000\,\mathrm{mm}}{2};\ 0\,\mathrm{mm}\right] + \min\left[30\,\mathrm{mm};\ 140\,\mathrm{mm};\ \frac{3000\,\mathrm{mm}}{2}\right] \\
  &= 170\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Querdruckwiderstand nach Anhang C]]

## Im Code

- [[opencivil.verbindungen.nachweise_druck#Querdruck|Querdruck._anhang]]

## Themen

- [[Druck zwischen den Hölzern]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Fasern neben der Fläche tragen mit, aber nur ein kurzes Stück: höchstens
30 mm je Seite, nie mehr als die Fläche selbst lang ist oder als Holz da ist.
Steht nebenan die nächste Last, teilen sich beide den Platz dazwischen.
