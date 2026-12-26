---
erzeugt: d3eea35cc649
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «So vielmal die Höhe der Stütze, bei glatter Schalung 40 % mehr»*

$$
k_t = 1.4 \cdot \min\left[\max\left[1.5;\ 1.5 + 0.5 \cdot \frac{\epsilon - 0.15}{2 - 0.15}\right];\ 2\right]
$$

*In der Herleitung: «So vielmal die Höhe der Stütze»*

$$
k_t = \min\left[\max\left[1.5;\ 1.5 + 0.5 \cdot \frac{\epsilon - 0.15}{2 - 0.15}\right];\ 2\right]
$$

*In der Herleitung: «So vielmal die Höhe der Stütze»*

$$
k_t = 2
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\epsilon$ | – | – | [[Bezogene Ausmitte einer Stütze im Köcher]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  k_t &= 1.4 \cdot \min\left[\max\left[1.5;\ 1.5 + 0.5 \cdot \frac{\epsilon - 0.15}{2 - 0.15}\right];\ 2\right] \\
  &= 1.4 \cdot \min\left[\max\left[1.5;\ 1.5 + 0.5 \cdot \frac{0.625 - 0.15}{2 - 0.15}\right];\ 2\right] \\
  &= 2.28
\end{aligned}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  k_t &= \min\left[\max\left[1.5;\ 1.5 + 0.5 \cdot \frac{\epsilon - 0.15}{2 - 0.15}\right];\ 2\right] \\
  &= \min\left[\max\left[1.5;\ 1.5 + 0.5 \cdot \frac{0.625 - 0.15}{2 - 0.15}\right];\ 2\right] \\
  &= 1.628
\end{aligned}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
k_t = 2
$$

## Gebraucht von

- [[Mindesttiefe einer Stütze im Köcher]]

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#Einbindetiefe.fall|Einbindetiefe.fall]]

## Themen

- [[Tiefe der Stütze im Köcher]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Je mehr das Moment gegenüber der Normalkraft überwiegt, desto tiefer muss die
Stütze stecken. Bis zu einer Ausmitte von 0.15 · h reicht das Anderthalbfache
ihrer Höhe, ab 2 · h braucht es das Doppelte; dazwischen verläuft der Beiwert
gerade. Glatte Flächen übertragen im Verguss keinen Schub, darum steckt die
Stütze dort 40 % tiefer.
