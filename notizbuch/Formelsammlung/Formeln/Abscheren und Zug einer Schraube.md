---
erzeugt: 0afd7efed2aa
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.2.2.6, (78)"
---
> [!info] Normstelle
> SIA 263:2013, 6.2.2.6, (78)

*In der Herleitung: «Abscheren und Zug zusammen»*

$$
\eta = \sqrt{\left(\frac{F_{v,Ed}}{F_{v,Rd}}\right)^{2} + \left(\frac{F_{t,Ed}}{F_{t,Rd}}\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{v,Ed}$ | – | kN | Zwischenwert |
| $F_{v,Rd}$ | – | kN | [[Scherwiderstand einer Schraube]] |
| $F_{t,Ed}$ | – | kN | Zwischenwert |
| $F_{t,Rd}$ | – | kN | [[Zugwiderstand einer Schraube]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\eta = \sqrt{\left(\frac{F_{v,Ed}}{F_{v,Rd}}\right)^{2} + \left(\frac{F_{t,Ed}}{F_{t,Rd}}\right)^{2}} = \sqrt{\left(\frac{70\,\mathrm{kN}}{94.1\,\mathrm{kN}}\right)^{2} + \left(\frac{14\,\mathrm{kN}}{141.1\,\mathrm{kN}}\right)^{2}} = 0.751
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freieschraube|Freieschraube._schreiben]]

## Themen

- [[Schrauben]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Schraube, die zugleich geschert und gezogen wird, trägt von beidem weniger.
Trägt man die zwei Ausnützungen auf zwei Achsen auf, liegen die Versuche
ungefähr auf einem Viertelkreis: die Quadrate dürfen zusammen nicht mehr als
eins geben.
