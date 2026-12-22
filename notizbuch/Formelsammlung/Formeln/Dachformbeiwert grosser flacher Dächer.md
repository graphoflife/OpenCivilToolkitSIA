---
erzeugt: ea63e974a228
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 5.3.5, Figur 4"
---
> [!info] Normstelle
> SIA 261:2020, 5.3.5, Figur 4

*In der Herleitung: «Dachformbeiwert: Dach»*

$$
\mu_1 = 0.8 + 0.2 \cdot \min\left[\frac{\max(b;\ d) - 20}{5};\ 1\right] \quad \left(b\ \text{in}\ \mathrm{m},\ d\ \text{in}\ \mathrm{m}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | Breite des Gebäudes längs des Firsts | m | Vorgabe |
| $d$ | Tiefe des Gebäudes quer zum First | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  \mu_1 &= 0.8 + 0.2 \cdot \min\left[\frac{\max(b;\ d) - 20}{5};\ 1\right] \\
  &= 0.8 + 0.2 \cdot \min\left[\frac{\max(30;\ 24) - 20}{5};\ 1\right] \\
  &= 1 \quad \left(b\ \text{in}\ \mathrm{m},\ d\ \text{in}\ \mathrm{m}\right)
\end{aligned}
$$

## Im Code

- [[opencivil.einwirkungen.herleitung#_dach|_dach]]

## Themen

- [[Schnee und Wind]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Auf einem kleinen Dach bläst der Wind einen Teil des Schnees über den Rand;
darum liegt dort weniger als auf dem Gelände. In der Mitte eines grossen
Dachs gelingt ihm das nicht mehr. Ist ein fast waagrechtes Dach, unter etwa
10°, in beiden Richtungen länger als 20 m, steigt der Beiwert mit der
längeren Seite von 0.8 bei 20 m auf 1.0 bei 25 m und bleibt dort (SIA
261:2020, 5.3.5, Figur 4).

Ein Dach von 40 × 20 m ist also noch nicht gross, eines von 22.5 × 21 m
hat 0.9.
