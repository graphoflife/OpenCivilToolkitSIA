---
erzeugt: 62568790c3b6
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.3"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.3

*In der Herleitung: «Biegewiderstand um die starke Achse»*

$$
M_{y,Rd} = W_{pl,y} \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $W_{pl,y}$ | – | cm³ | Zwischenwert |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{y,Rd} = W_{pl,y} \cdot f_{yd} = 430\,\mathrm{cm}^{3} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 145.3\,\mathrm{kNm}
$$

## Gebraucht von

- [[Biegewiderstand einer Stütze neben einer Normalkraft]]
- [[Normalkraft und Biegung einer Stütze am Knoten, linear]]

## Im Code

- [[opencivil.verbindungen.nachweise_stahlknoten#Knotenstuetze|Knotenstuetze._vergleich]]

## Themen

- [[Stütze am Knoten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

In den Klassen 1 und 2 fliesst der ganze Querschnitt, in Klasse 3 nur der Rand.
Danach richtet sich, welches Widerstandsmoment zählt.
