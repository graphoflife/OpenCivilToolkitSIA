---
erzeugt: 18a04ee6bd04
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Am stärker belasteten Flansch zusammen»*

$$
F_{f,Ed} = q_{N,Ed} + q_{M,Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $q_{N,Ed}$ | – | N/mm | [[Normalkraft je Länge einer Naht ringsum]] |
| $q_{M,Ed}$ | – | N/mm | [[Moment in den Nähten der Flansche]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{f,Ed} = q_{N,Ed} + q_{M,Ed} = 261\,\mathrm{N}/\mathrm{mm} + 609\,\mathrm{N}/\mathrm{mm} = 870\,\mathrm{N}/\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_einspannung#Einspannnaht|Einspannnaht._stuetze]]

## Themen

- [[Kehlnähte am Fuss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Auf der Druckseite wirken Normalkraft und Moment in dieselbe Richtung; an diesem
Flansch ist die Naht am stärksten belastet. Die Querkraft halten die Nähte am
Steg.
