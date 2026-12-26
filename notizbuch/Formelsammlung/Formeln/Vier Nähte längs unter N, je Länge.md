---
erzeugt: 0f6194a9700e
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.3.2.1"
---
> [!info] Normstelle
> SIA 263:2013, 6.3.2.1

*In der Herleitung: «Je Naht, auf ihrer ganzen Länge gleich»*

$$
F_{Ed} = \frac{N_{Ed}}{4 \cdot l_S}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $l_S$ | Länge jeder der vier Nähte am Rohr | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{Ed} = \frac{N_{Ed}}{4 \cdot l_S} = \frac{320\,\mathrm{kN}}{4 \cdot 160\,\mathrm{mm}} = 500\,\mathrm{N}/\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_rohr#Rohrnaht.fall|Rohrnaht.fall]]

## Themen

- [[Nähte am Rohr]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwei Nähte auf jeder Seite des Blechs teilen sich die Kraft gleichmässig, auf
ihrer ganzen Länge.
