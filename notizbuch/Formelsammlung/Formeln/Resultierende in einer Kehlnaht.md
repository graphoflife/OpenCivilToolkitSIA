---
erzeugt: 240d215c1e8c
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.3.2.1"
---
> [!info] Normstelle
> SIA 263:2013, 6.3.2.1

*In der Herleitung: «Resultierende je Länge»*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $q_{x,Ed}$ | – | N/mm | [[Naht unter N und M, je Länge]] |
| $q_{z,Ed}$ | – | N/mm | [[Naht unter V, je Länge]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(375\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(250\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 451\,\mathrm{N}/\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise#Kehlnaht.fall|Kehlnaht.fall]]
- [[opencivil.verbindungen.nachweise_einspannung#Einspannnaht|Einspannnaht._stuetze]]
- [[opencivil.verbindungen.nachweise_fuss#Fussnaht|Fussnaht._stuetze]]

## Themen

- [[Kehlnaht]]
- [[Kehlnähte am Fuss]]
- [[Kehlnaht am Steg]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Weil der Widerstand der Naht nicht von der Richtung abhängt, zählt nur die
Grösse der Kraft je Länge. Am äussersten Punkt der Naht ist sie am grössten.
