---
erzeugt: 92363c5fa0cd
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 5.2.3, Figur 2"
---
> [!info] Normstelle
> SIA 261:2020, 5.2.3, Figur 2

*In der Herleitung: «Dachformbeiwert: Dach links»*

$$
\mu_{1,1} = 0.8 \cdot \min\left[\max\left(\frac{60 - \alpha_1}{30};\ 0\right);\ 1\right] \quad \left(\alpha_1\ \text{in}\ {}^{\circ}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\alpha_1$ | – | ° | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  \mu_{1,1} &= 0.8 \cdot \min\left[\max\left(\frac{60 - \alpha_1}{30};\ 0\right);\ 1\right] \\
  &= 0.8 \cdot \min\left[\max\left(\frac{60 - 20}{30};\ 0\right);\ 1\right] \\
  &= 0.8 \quad \left(\alpha_1\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

## Gebraucht von

- [[Schneelast auf dem Dach]]

## Im Code

- [[opencivil.einwirkungen.herleitung#_dach|_dach]]

## Themen

- [[Schnee und Wind]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

$\mu_1$ sagt, welcher Teil der Last auf dem Gelände auf dem Dach liegt.
Bis 30° sind es 0.8, darüber gleitet immer mehr Schnee ab, und von 60° an
bleibt keiner liegen; dazwischen nimmt der Beiwert geradlinig ab (SIA
261:2020, 5.2.3, Figur 2). Bei 45° ist er 0.4, die Hälfte.

Das setzt voraus, dass der Schnee abgleiten kann. Hält ihn ein Schneefang
oder eine Brüstung, bleibt es bei jeder Neigung bei 0.8 (5.3.4). Jede Seite
eines Satteldachs hat ihren eigenen Beiwert, ein Pultdach zählt wie eine
Seite davon (5.3.2). Für grosse, fast waagrechte Dächer gilt
[[Dachformbeiwert grosser flacher Dächer]].
