---
erzeugt: 8f45a01ebf2b
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Fliessmoment des Stegs je Länge, neben der Längsspannung»*

$$
m_{Rd} = \frac{\left(t_w\right)^{2} \cdot f_{yd}}{4} \cdot \left(1 - \left(\eta_{x,1}\right)^{2}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_w$ | – | mm | Zwischenwert |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |
| $\eta_{x,1}$ | – | – | [[Bezogene Längsspannung einer Stütze]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  m_{Rd} &= \frac{\left(t_w\right)^{2} \cdot f_{yd,\text{S355}}}{4} \cdot \left(1 - \left(\eta_{x,1}\right)^{2}\right) \\
  &= \frac{\left(10\,\mathrm{mm}\right)^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2}}{4} \cdot \left(1 - \left(0.318\right)^{2}\right) \\
  &= 7.6\,\mathrm{kN}
\end{aligned}
$$

## Gebraucht von

- [[Steg mit Fliesslinien um ein Blech]]

## Im Code

- [[opencivil.verbindungen.nachweise_einleitung#Stegbiegung._zug|Stegbiegung._zug]]

## Themen

- [[Biegung des Stegs]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Streifen des Stegs, auf Biegung ganz im Fliessen, trägt t² · f/4 je Länge.
Eine Längsspannung braucht einen Teil des Blechs für sich; der Rest ist 1 − n²,
wie bei einem Rechteck unter Normalkraft und Biegung.
