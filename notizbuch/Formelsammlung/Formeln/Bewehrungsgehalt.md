---
erzeugt: da51ff6c65e7
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.4.3.2.5, (104)"
---
> [!info] Normstelle
> SIA 262:2025, 4.4.3.2.5, (104)

*In der Herleitung: «Bewehrungsgehalt unten»*

$$
\rho_{u} = \frac{A_{s,2,x}}{b \cdot d_{2,x}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_{s,2,x}$ | – | mm² | [[Bewehrung der Lage]] |
| $b$ | Betrachtete Breite (x) | mm | Vorgabe |
| $d_{2,x}$ | – | mm | [[Statische Höhe]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\rho_{u} = \frac{A_{s,2,x}}{b \cdot d_{2,x}} = \frac{2450\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 243.1\,\mathrm{mm}} = 0.01008
$$

## Gebraucht von

- [[Vergrösserungsfaktor der gerissenen Platte]]

## Im Code

- [[opencivil.nachweis.verformung#Vergroesserungsfaktor._bewehrungsgehalte|Vergroesserungsfaktor._bewehrungsgehalte]]

## Themen

- [[Verformung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Bewehrung im Verhältnis zur Betonfläche bis zur statischen Höhe,
$\rho = A_s / (b \cdot d)$ – eine dimensionslose Zahl, gewöhnlich zwischen
0.2 % und 1.5 %. Sie sagt, wie stark der gerissene Querschnitt ist, und geht
so in den [[Vergrösserungsfaktor der Durchbiegung]] ein, als $\rho$ der
gezogenen Seite. Die Gegenseite zählt dort als
[[Bewehrungsgehalt der Gegenseite]], mit demselben $d$.
