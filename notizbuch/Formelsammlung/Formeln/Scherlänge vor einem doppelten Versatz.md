---
erzeugt: a14bb47afe75
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Länge, auf der das Vorholz abschert»*

$$
a = a_v + \frac{d}{2 \cdot \sin \beta} + t_2 \cdot \tan \beta
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a_v$ | Vorholz des Gurts, von seinem Ende bis zum Einschnitt | mm | Vorgabe |
| $d$ | Höhe der Strebe, quer zu ihrer Achse | mm | Vorgabe |
| $\beta$ | Winkel zwischen Strebe und Gurt | ° | Vorgabe |
| $t_2$ | Tiefe des hinteren Einschnitts | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  a &= a_v + \frac{d}{2 \cdot \sin \beta} + t_2 \cdot \tan \beta \\
  &= 250\,\mathrm{mm} + \frac{160\,\mathrm{mm}}{2 \cdot \sin 45{}^{\circ}} + 45\,\mathrm{mm} \cdot \tan 45{}^{\circ} \\
  &= 408\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Widerstand des Vorholzes eines Versatzes]]

## Im Code

- [[opencivil.verbindungen.nachweise_versatz#Versatzgurt|Versatzgurt._vorholz]]

## Themen

- [[Gurt am Versatz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Hier zählt die Spitze des hinteren, tieferen Einschnitts. Sie liegt die halbe
Länge der Strebe weiter hinten: das ist der eigentliche Gewinn des doppelten
Versatzes.
