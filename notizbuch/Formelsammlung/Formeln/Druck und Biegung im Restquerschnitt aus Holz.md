---
erzeugt: 64e53de45a9d
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 4.2.4.2, (22)"
---
> [!info] Normstelle
> SIA 265:2012, 4.2.4.2, (22)

*In der Herleitung: «Druck und Biegung zusammen»*

$$
\eta_{net} = \left(\frac{N_{Ed}}{N_{Rd}}\right)^{2} + \frac{M_{Ed}}{M_{Rd}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $N_{Rd}$ | – | kN | [[Normalkraftwiderstand eines Restquerschnitts aus Holz]] |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $M_{Rd}$ | – | kNm | [[Biegewiderstand eines Restquerschnitts aus Holz]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\eta_{net} = \left(\frac{N_{Ed}}{N_{Rd}}\right)^{2} + \frac{M_{Ed}}{M_{Rd}} = \left(\frac{200\,\mathrm{kN}}{1364.2\,\mathrm{kN}}\right)^{2} + \frac{25\,\mathrm{kNm}}{132.19\,\mathrm{kNm}} = 0.211
$$

## Im Code

- [[opencivil.verbindungen.nachweise_holz#HolzImAnschluss._normalspannung|HolzImAnschluss._normalspannung]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Unter Druck darf das Holz am Rand etwas stauchen, bevor es bricht: der Anteil
der Normalkraft zählt darum im Quadrat. Unter Zug gibt es diese Reserve nicht,
dort zählen beide Anteile einfach zusammen
([[Ausnützung, linear zusammengezählt]]).
