---
erzeugt: 382e2d594b6c
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Ihre Breite: im Knoten breitet sie sich 1 : 2 aus»*

$$
b_S = \min\left[b;\ b_P + 2 \cdot \left(h - d\right)\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | Breite der Konsole | mm | Vorgabe |
| $b_P$ | Breite der Lagerplatte, quer zur Konsole | mm | Vorgabe |
| $h$ | Höhe der Konsole an der Stütze | mm | Vorgabe |
| $d$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  b_S &= \min\left[b;\ b_P + 2 \cdot \left(h - d\right)\right] \\
  &= \min\left[300\,\mathrm{mm};\ 200\,\mathrm{mm} + 2 \cdot \left(400\,\mathrm{mm} - 358\,\mathrm{mm}\right)\right] \\
  &= 284\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Druckwiderstand der Strebe eines Stabwerks]]

## Im Code

- [[opencivil.verbindungen.nachweise_stabwerk#Strebe.im_stabwerk|Strebe.im_stabwerk]]

## Themen

- [[Schräge Strebe]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Quer zur Konsole ist die Strebe oben so breit wie die Lagerplatte. Bis zum
unteren Rand des Knotens breitet sie sich auf beiden Seiten aus, im Verhältnis 1
: 2, höchstens bis zum Rand der Konsole.
