---
erzeugt: 3b40bb7848b1
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Widerstandsmoment des Restquerschnitts»*

$$
W_{net} = \frac{b_2 \cdot \left(h_{net}\right)^{2}}{6}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_2$ | Breite des Gurts | mm | Vorgabe |
| $h_{net}$ | – | mm | [[Resthöhe unter einem Versatz]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
W_{net} = \frac{b_2 \cdot \left(h_{net}\right)^{2}}{6} = \frac{140\,\mathrm{mm} \cdot \left(160\,\mathrm{mm}\right)^{2}}{6} = 597.3\,\mathrm{cm}^{3}
$$

## Gebraucht von

- [[Biegewiderstand eines Restquerschnitts aus Holz]]

## Im Code

- [[opencivil.verbindungen.nachweise_versatz#Versatzgurt._rest|Versatzgurt._rest]]

## Themen

- [[Gurt am Versatz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Widerstandsmoment eines Rechtecks. Die Höhe zählt im Quadrat: ein Fünftel
weniger Höhe kostet gut ein Drittel.
