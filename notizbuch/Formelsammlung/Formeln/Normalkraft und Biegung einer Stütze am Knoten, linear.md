---
erzeugt: d0d16ad8e606
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.6.1, (44)"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.6.1, (44)

*In der Herleitung: «N und M zusammen, linear»*

$$
\eta = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{y,Ed}}{M_{y,Rd}} + \frac{M_{z,Ed}}{M_{z,Rd}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $N_{Rd}$ | – | kN | [[Normalkraftwiderstand einer Stütze am Knoten]] |
| $M_{y,Ed}$ | – | kNm | Zwischenwert |
| $M_{y,Rd}$ | – | kNm | [[Biegewiderstand einer Stütze am Knoten]] |
| $M_{z,Ed}$ | – | kNm | Zwischenwert |
| $M_{z,Rd}$ | – | kNm | [[Biegewiderstand einer Stütze am Knoten]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\eta = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{y,Ed}}{M_{y,Rd}} + \frac{M_{z,Ed}}{M_{z,Rd}} = \frac{781.2\,\mathrm{kN}}{3584.7\,\mathrm{kN}} + \frac{15.9\,\mathrm{kNm}}{356.2\,\mathrm{kNm}} + \frac{0.1\,\mathrm{kNm}}{168.5\,\mathrm{kNm}} = 0.263
$$

## Im Code

- [[opencivil.verbindungen.nachweise_stahlknoten#Knotenstuetze|Knotenstuetze._vergleich]]

## Themen

- [[Stütze am Knoten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Anteile aus Normalkraft und Biegung zusammengezählt. Das liegt auf der
sicheren Seite und gilt immer, auch wenn sich die Stütze um beide Achsen biegt.
