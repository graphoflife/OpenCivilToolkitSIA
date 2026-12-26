---
erzeugt: f249088a17e7
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.2.1, (38)"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.2.1, (38)

*In der Herleitung: «Winkel: der volle Querschnitt fliesst»*

$$
N_{Rd,s,pl} = \frac{A_{s} \cdot f_y}{\gamma_{M1}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_{s}$ | – | mm² | Zwischenwert |
| $f_y$ | Streckgrenze | N/mm² | Vorgabe |
| $\gamma_{M1}$ | Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
N_{Rd,s,pl} = \frac{A_{s} \cdot f_y}{\gamma_{M1}} = \frac{1227\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 414.8\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise#Lochriss.riss|Lochriss.riss]]
- [[opencivil.verbindungen.nachweise_rohr#RohrAmSchlitz|RohrAmSchlitz._voll]]

## Themen

- [[Riss durch die Löcher]]
- [[Rohr am Schlitz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Neben den Löchern trägt der ganze Querschnitt, aber nur bis er fliesst: sonst
würde der Stab immer länger. Am Loch selbst darf der Stahl fliessen, dort
entscheidet der Bruch, siehe [[Zug im Nettoquerschnitt]].
