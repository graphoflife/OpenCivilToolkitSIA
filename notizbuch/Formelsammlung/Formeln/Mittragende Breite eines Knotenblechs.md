---
erzeugt: ea5a6c35d3fc
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Breite, die im Knotenblech an der hintersten Schraube trägt»*

$$
b_{eff} = 2 \cdot \min\left(\left(n - 1\right) \cdot p_1 \cdot \tan 30^{\circ};\ c\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $n$ | Schrauben hintereinander | – | Vorgabe |
| $p_1$ | Abstand der Schrauben längs des Stabs | mm | Vorgabe |
| $c$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  b_{eff} &= 2 \cdot \min\left(\left(n - 1\right) \cdot p_1 \cdot \tan 30^{\circ};\ c\right) \\
  &= 2 \cdot \min\left(\left(3 - 1\right) \cdot 60\,\mathrm{mm} \cdot \tan 30^{\circ};\ 69\,\mathrm{mm}\right) \\
  &= 138\,\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.knotenblech#Knotenblech.form_schreiben|Knotenblech.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Jede Schraube gibt ihren Teil der Kraft ab, und er breitet sich im Blech nach
beiden Seiten unter 30° aus. An der hintersten Schraube, der an der Naht, ist
alles im Blech; so breit, wie sich die Kraft der vordersten bis dorthin
ausgebreitet hat, zählt das Blech. Weiter als bis zu seinem näheren Rand
geht es nicht. Mehr Schrauben oder ein grösserer Abstand machen den Streifen
breiter.
