---
erzeugt: 9d678269b80a
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.6.2.5"
---
> [!info] Normstelle
> SIA 263:2013, 6.6.2.5

*In der Herleitung: «Was der gezogene Flansch für das Moment behält»*

$$
H_{Z,o,M} = H_{Z,o,Rd} + \frac{N_{Ed}}{2}
$$

*In der Herleitung: «Was der gedrückte Flansch für das Moment behält»*

$$
H_{D,u,M} = H_{D,u,Rd} - \frac{N_{Ed}}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $H_{Z,o,Rd}$ | – | kN | Zwischenwert |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $H_{D,u,Rd}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
H_{Z,o,M} = H_{Z,o,Rd} + \frac{N_{Ed}}{2} = 542.6\,\mathrm{kN} + \frac{30\,\mathrm{kN}}{2} = 557.6\,\mathrm{kN}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
H_{D,u,M} = H_{D,u,Rd} - \frac{N_{Ed}}{2} = 542.6\,\mathrm{kN} - \frac{30\,\mathrm{kN}}{2} = 527.6\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_knoten#Knotenmoment.am_knoten|Knotenmoment.am_knoten]]

## Themen

- [[Biegung im Knoten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Normalkraft geht je zur Hälfte durch die Flansche. Zug nimmt dem gezogenen
Flansch etwas weg und entlastet den gedrückten, Druck umgekehrt. Was übrig
bleibt, steht für das Moment zur Verfügung.
