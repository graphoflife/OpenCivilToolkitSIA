---
erzeugt: 45abe2ef579e
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.1.1.8"
---
> [!info] Normstelle
> SIA 265:2012, 6.1.1.8

*In der Herleitung: «Höhe, die unter dem Einschnitt bleibt»*

$$
h_{net} = h - t_v
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h$ | Höhe des Gurts | mm | Vorgabe |
| $t_v$ | Tiefe des Einschnitts | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
h_{net} = h - t_v = 200\,\mathrm{mm} - 40\,\mathrm{mm} = 160\,\mathrm{mm}
$$

## Gebraucht von

- [[Widerstandsmoment im Rest eines Gurts]]
- [[Zugwiderstand im Rest eines Gurts]]

## Im Code

- [[opencivil.verbindungen.nachweise_versatz#Versatzgurt._rest|Versatzgurt._rest]]

## Themen

- [[Gurt am Versatz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Durch die Höhe des Einschnitts geht kein Zug mehr. Beim doppelten Versatz zählt
der tiefere der beiden Einschnitte.
