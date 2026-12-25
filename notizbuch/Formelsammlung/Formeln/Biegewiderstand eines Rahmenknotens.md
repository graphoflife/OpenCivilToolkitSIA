---
erzeugt: 81b98bee0bca
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.6.2.3"
---
> [!info] Normstelle
> SIA 263:2013, 6.6.2.3

*In der Herleitung: «Biegewiderstand des Knotens»*

$$
M_{Rd} = H_{Rd} \cdot z + M_{w,Rd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $H_{Rd}$ | – | kN | [[Massgebende Flanschkraft]] |
| $z$ | – | mm | Zwischenwert |
| $M_{w,Rd}$ | – | kNm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{Rd} = H_{Rd} \cdot z + M_{w,Rd} = 199.8\,\mathrm{kN} \cdot 289.3\,\mathrm{mm} + 33.5\,\mathrm{kNm} = 91.3\,\mathrm{kNm}
$$

## Gebraucht von

- [[Erfüllungsgrad]]

## Im Code

- [[opencivil.verbindungen.nachweise_knoten#Knotenmoment.am_knoten|Knotenmoment.am_knoten]]

## Themen

- [[Biegung im Knoten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwei Anteile: die Flansche als Kräftepaar mit dem Hebelarm z, und der Steg
elastisch. Die Kraft in den Flanschen begrenzt der schwächere, siehe
[[Massgebende Flanschkraft]]. Den plastischen Widerstand des Trägers erreicht
die Summe nie, weil der Steg nur elastisch zählt.
