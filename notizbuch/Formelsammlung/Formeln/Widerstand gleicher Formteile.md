---
erzeugt: 537b102ca6c7
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Alle Teile zusammen»*

$$
R_{auf,d,ges} = 2 \cdot R_{auf,d}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $R_{auf,d}$ | Widerstand eines Winkels gegen Abheben | kN | [[Bemessungswert eines Widerstands aus dem Datenblatt]], Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
R_{auf,d,ges} = 2 \cdot R_{auf,d} = 2 \cdot 3.53\,\mathrm{kN} = 7.06\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_formteil#Formteiltrag.am_formteil|Formteiltrag.am_formteil]]

## Themen

- [[Formteil nach Datenblatt]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Mehrere gleiche Teile an derselben Stelle, hier zwei Winkel einander gegenüber,
tragen zusammen so viel wie jedes für sich. Das gilt, wenn die Kraft in ihrer
Mitte wirkt und jedes gleich viel bekommt.

Nennt das Datenblatt den Wert schon für ein Paar, gibt man die Hälfte ein.
