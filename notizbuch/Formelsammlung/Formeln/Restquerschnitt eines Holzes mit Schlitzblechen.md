---
erzeugt: 36db3748f1bb
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.1.1.8"
---
> [!info] Normstelle
> SIA 265:2012, 6.1.1.8

*In der Herleitung: «Restquerschnitt, ohne Schlitze und Löcher»*

$$
A_{net} = \Sigma t \cdot \left(h - n_1 \cdot d\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\Sigma t$ | – | mm | Zwischenwert |
| $h$ | Höhe des Holzes | mm | Vorgabe |
| $n_1$ | Reihen übereinander | – | Vorgabe |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
A_{net} = \Sigma t \cdot \left(h - n_1 \cdot d\right) = 150\,\mathrm{mm} \cdot \left(240\,\mathrm{mm} - 3 \cdot 12\,\mathrm{mm}\right) = 30600\,\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Biegewiderstand einer Lasche quer]]
- [[Normalkraftwiderstand eines Restquerschnitts aus Holz]]
- [[Schubwiderstand eines Restquerschnitts aus Holz]]

## Im Code

- [[opencivil.verbindungen.nachweise_holz#HolzImAnschluss._querschnitt|HolzImAnschluss._querschnitt]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

$\Sigma t$ ist die Breite des Holzes ohne die Schlitze. Abgezogen wird in der
Höhe jede Reihe Stabdübel einmal. Der Schlitz geht über die ganze Höhe, auch wo
das Blech niedriger ist.
