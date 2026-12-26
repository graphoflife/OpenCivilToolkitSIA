---
erzeugt: be7714521671
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.2.1, (38)"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.2.1, (38)

*In der Herleitung: «Normalkraftwiderstand»*

$$
N_{Rd} = A \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A$ | – | mm² | Zwischenwert |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
N_{Rd} = A \cdot f_{yd} = 5386\,\mathrm{mm}^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 1821\,\mathrm{kN}
$$

## Gebraucht von

- [[Bezogene Normalkraft einer Stütze am Knoten]]
- [[Normalkraft und Biegung einer Stütze am Knoten, linear]]

## Im Code

- [[opencivil.verbindungen.nachweise_stahlknoten#Knotenstuetze|Knotenstuetze._vergleich]]

## Themen

- [[Stütze am Knoten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die ganze Fläche bis zur Fliessgrenze. Ob die Stütze vorher knickt, ist eine
andere Frage: hier zählt nur der Querschnitt am Knoten.
